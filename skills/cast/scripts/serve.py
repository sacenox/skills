import http.server
import json
import pathlib
import sys

from state import latest, read, versions

root = pathlib.Path(sys.argv[1]).resolve()
page = pathlib.Path(__file__).with_name("review.html")


def state():
    v = latest(root)
    prompt = root / "prompt.md"
    return {
        "name": root.name,
        "prompt": prompt.read_text() if prompt.is_file() else "",
        "version": v,
        "versions": versions(root),
        "workflow": read(root / f"v{v}.json"),
        "run": read(root / f"run-v{v}" / "run.json"),
        "decision": read(root / "decision.json"),
    }


class Handler(http.server.BaseHTTPRequestHandler):
    def send(self, code, body, kind="application/json"):
        data = body if isinstance(body, bytes) else json.dumps(body).encode()
        self.send_response(code)
        self.send_header("Content-Type", kind)
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def body(self):
        return json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"null")

    def do_GET(self):
        if self.path == "/":
            return self.send(200, page.read_bytes(), "text/html; charset=utf-8")
        if self.path == "/state":
            return self.send(200, state())
        file = (root / self.path.removeprefix("/files/")).resolve()
        if self.path.startswith("/files/") and file.is_relative_to(root) and file.is_file():
            kind = "image/png" if file.suffix == ".png" else "text/plain; charset=utf-8"
            return self.send(200, file.read_bytes(), kind)
        self.send(404, {"error": "not found"})

    def do_PUT(self):
        s = state()
        if self.path != "/workflow" or s["run"]:
            return self.send(409, {"error": "this version already ran, refine it into a new version"})
        (root / f"v{s['version']}.json").write_text(json.dumps(self.body(), indent=2))
        self.send(200, {"ok": True})

    def do_POST(self):
        if self.path != "/decide":
            return self.send(404, {"error": "not found"})
        (root / "decision.json").write_text(json.dumps(self.body()))
        self.send(200, {"ok": True})

    def log_message(self, *args):
        pass


server = http.server.ThreadingHTTPServer(("127.0.0.1", int(sys.argv[2]) if len(sys.argv) > 2 else 0), Handler)
print(f"http://127.0.0.1:{server.server_address[1]}", flush=True)
server.serve_forever()
