import http.server
import json
import pathlib
import sys

from state import latest, read, versions, write

root = pathlib.Path(sys.argv[1]).resolve()
page = pathlib.Path(__file__).with_name("review.html")
actions = {"approve", "refine", "discard", "pause", "continue", "cancel"}
modes = {"all", "step", "task"}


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


def valid_workflow(wf):
    return isinstance(wf, dict) and isinstance(wf.get("tasks"), list) and len(wf["tasks"]) > 0 and all(
        isinstance(t, dict) and isinstance(t.get("id"), str) and isinstance(t.get("step"), int) for t in wf["tasks"]
    )


def valid_decision(d):
    return isinstance(d, dict) and d.get("action") in actions and d.get("mode", "all") in modes and isinstance(d.get("feedback", ""), str)


class Handler(http.server.BaseHTTPRequestHandler):
    def send(self, code, body, kind="application/json"):
        data = body if isinstance(body, bytes) else json.dumps(body).encode()
        self.send_response(code)
        self.send_header("Content-Type", kind)
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(data)

    def allowed(self):
        port = self.server.server_address[1]
        hosts = {f"127.0.0.1:{port}", f"localhost:{port}"}
        origin = self.headers.get("Origin")
        if self.headers.get("Host") in hosts and (origin is None or origin.removeprefix("http://") in hosts):
            return True
        self.send(403, {"error": "forbidden host or origin"})
        return False

    def body(self):
        size = int(self.headers.get("Content-Length") or 0)
        if size > 1 << 20:
            return None
        try:
            return json.loads(self.rfile.read(size))
        except ValueError:
            return None

    def do_GET(self):
        if not self.allowed():
            return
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
        if not self.allowed():
            return
        if self.path != "/workflow":
            return self.send(404, {"error": "not found"})
        s = state()
        if s["run"]:
            return self.send(409, {"error": "this version already ran, refine it into a new version"})
        wf = self.body()
        if not valid_workflow(wf):
            return self.send(400, {"error": "a workflow needs a list of tasks, each with a string id and an integer step"})
        write(root / f"v{s['version']}.json", wf)
        self.send(200, {"ok": True})

    def do_POST(self):
        if not self.allowed():
            return
        if self.path != "/decide":
            return self.send(404, {"error": "not found"})
        d = self.body()
        if not valid_decision(d):
            return self.send(400, {"error": f"action must be one of {sorted(actions)}, and mode one of {sorted(modes)}"})
        write(root / "decision.json", d)
        self.send(200, {"ok": True})

    def log_message(self, *args):
        pass


server = http.server.ThreadingHTTPServer(("127.0.0.1", int(sys.argv[2]) if len(sys.argv) > 2 else 0), Handler)
print(f"http://127.0.0.1:{server.server_address[1]}", flush=True)
server.serve_forever()
