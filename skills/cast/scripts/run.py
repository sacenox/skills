import pathlib
import sys

from state import now, read, run_dir, workflow, write

usage = """usage:
	run.py DIR start MODE        create run.json, or resume it and fail the tasks that were cut off
	run.py DIR next              print the task ids to start now, one per line
	run.py DIR mark ID STATUS    set a status, read the summary from stdin when it ends the task
	run.py DIR continue MODE     queue failed and cancelled tasks again and set the mode
MODE is all, step, or task. STATUS is running, done, failed, or cancelled."""

root = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 2 else sys.exit(usage)
cmd, args = sys.argv[2], sys.argv[3:]
path = run_dir(root) / "run.json"
wf = workflow(root)
run = read(path)
steps = {t["id"]: t["step"] for t in wf["tasks"]}


def blank():
    return {"status": "queued", "started": None, "ended": None, "summary": "", "evidence": []}


if cmd == "start":
    run = run or {"tasks": {i: blank() for i in steps}}
    run["mode"] = args[0]
    for t in run["tasks"].values():
        if t["status"] == "running":
            t.update(status="failed", ended=now(), summary="interrupted: the run stopped while this task ran")
elif cmd == "next":
    tasks = run["tasks"]
    if any(t["status"] in ("running", "failed", "cancelled") for t in tasks.values()):
        sys.exit(0)
    left = [i for i in steps if tasks[i]["status"] != "done"]
    current = min((steps[i] for i in left), default=None)
    ready = [i for i in left if steps[i] == current]
    print("\n".join(ready[:1] if run["mode"] == "task" else ready))
    sys.exit(0)
elif cmd == "mark":
    task, status = run["tasks"][args[0]], args[1]
    task["status"] = status
    if status == "running":
        task.update(started=now(), ended=None, summary="", evidence=[])
    else:
        folder = run_dir(root) / args[0]
        task.update(ended=now(), summary=sys.stdin.read().strip(), evidence=sorted(f.name for f in folder.iterdir()) if folder.is_dir() else [])
elif cmd == "continue":
    run["mode"] = args[0]
    for t in run["tasks"].values():
        if t["status"] in ("failed", "cancelled"):
            t.update(blank())
else:
    sys.exit(usage)
write(path, run)
