import argparse
import base64
import json
import mimetypes
import os
import pathlib
import sys
import urllib.error
import urllib.request

api = "https://openrouter.ai/api/v1"


def call(path, body=None):
    req = urllib.request.Request(api + path, json.dumps(body).encode() if body else None)
    key = os.environ.get("OPENROUTER_API_KEY") or sys.exit("OPENROUTER_API_KEY is not set")
    req.add_header("Authorization", "Bearer " + key)
    req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=600) as res:
            data = json.load(res)
    except urllib.error.HTTPError as e:
        sys.exit(f"openrouter {path}: HTTP {e.code}: {e.read().decode()}")
    if "error" in data:
        sys.exit(f"openrouter {path}: {json.dumps(data['error'])}")
    if "usage" in data:
        print(f"cost ${data['usage'].get('cost', 0):.6f}", file=sys.stderr)
    return data


def prompt(words):
    text = " ".join(words) or sys.stdin.read()
    return text.strip() or sys.exit("empty prompt: pass it as arguments or on stdin")


def data_url(file):
    kind = mimetypes.guess_type(file)[0] or sys.exit(f"{file}: unknown image type")
    return f"data:{kind};base64,{base64.b64encode(pathlib.Path(file).read_bytes()).decode()}"


def values(p):
    return {"enum": lambda: "=" + ",".join(p["values"]), "range": lambda: f"={p['min']}-{p['max']}"}.get(p["type"], str)()


def models(a):
    if a.kind == "image":
        for m in call("/images/models")["data"]:
            if a.filter in m["id"]:
                params = " ".join(k + values(p) for k, p in sorted(m["supported_parameters"].items()))
                print(f"{m['id']}\t{','.join(m['architecture']['input_modalities'])}\t{params}")
        return
    for m in call("/models?output_modalities=text")["data"]:
        if a.filter in m["id"]:
            p = m["pricing"]
            per_m = [f"{float(p[k]) * 1e6:g}" for k in ("prompt", "completion")]
            print(f"{m['id']}\t{m['context_length']}\t${per_m[0]}/${per_m[1]} per M")


def ask(a):
    content = [{"type": "text", "text": prompt(a.prompt)}]
    content += [{"type": "image_url", "image_url": {"url": data_url(f)}} for f in a.ref]
    messages = [{"role": "system", "content": a.system}] if a.system else []
    body = {"model": a.model, "messages": messages + [{"role": "user", "content": content}]}
    print(call("/chat/completions", body | json.loads(a.json))["choices"][0]["message"]["content"])


def image(a):
    body = {"model": a.model, "prompt": prompt(a.prompt)}
    if a.ref:
        body["input_references"] = [{"type": "image_url", "image_url": {"url": data_url(f)}} for f in a.ref]
    out = pathlib.Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    items = call("/images", body | json.loads(a.json))["data"]
    for i, d in enumerate(items):
        ext = mimetypes.guess_extension(d.get("media_type", "image/png")) or ".png"
        path = out.with_name(out.name + (f"-{i + 1}" if len(items) > 1 else "") + ext)
        path.write_bytes(base64.b64decode(d["b64_json"]))
        print(path)


cli = argparse.ArgumentParser(prog="openrouter.py")
sub = cli.add_subparsers(required=True)
m = sub.add_parser("models", help="list models: id, context, $ per M tokens in/out; image: id, inputs, params")
m.add_argument("kind", choices=["text", "image"])
m.add_argument("filter", nargs="?", default="")
m.set_defaults(run=models)
for name, run in (("ask", ask), ("image", image)):
    p = sub.add_parser(name)
    p.add_argument("model")
    if name == "image":
        p.add_argument("out", help="output path without extension")
    else:
        p.add_argument("--system", default="")
    p.add_argument("--ref", action="append", default=[], help="input image file, repeatable")
    p.add_argument("--json", default="{}", help="extra request body fields as a JSON object")
    p.add_argument("prompt", nargs="*", help="prompt words, or stdin when absent")
    p.set_defaults(run=run)
args = cli.parse_args()
args.run(args)
