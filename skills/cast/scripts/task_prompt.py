import pathlib
import sys

from state import run_dir, workflow

if len(sys.argv) != 4:
    sys.exit("usage: task_prompt.py DIR ID PROJECT")
root, tid, project = pathlib.Path(sys.argv[1]).resolve(), sys.argv[2], sys.argv[3]
wf = workflow(root)
task = next(t for t in wf["tasks"] if t["id"] == tid)
others = [t for t in wf["tasks"] if t["step"] == task["step"] and t["id"] != tid]


def bullets(xs):
    return "".join(f"- {x}\n" for x in xs)


parallel = f"""
These tasks run at the same time as yours, each with its own agent, in the same folder:
{bullets(f"{t['id']}: {t['title']}" for t in others)}Change only the files your task needs. Do not commit, stash, reset, rebase, check out, or clean. Do not revert changes you did not make, and do not run project-wide formatters or generators. If your task says to use a git worktree, work only inside it.
You share the desktop with the other agents. Find your windows by the PID you started, never close or type into a window you did not open, and give agent-browser a --session of your own.
""" if others else ""

print(f"""You run task {tid} of a workflow in {project}, the user's project.
Original prompt:
<prompt>
{(root / "prompt.md").read_text().strip()}
</prompt>

Task {tid}: {task["title"]}
Decisions already made:
{bullets(task["decisions"])}Acceptance criteria:
{bullets(task["acceptance"])}Evidence to attach:
{bullets(task["evidence"])}{parallel}
Do the work. Save every piece of evidence into {run_dir(root) / tid}/ and create it first.
Finish with a short summary of what changed and how you met each acceptance criterion.
Step {task["step"]} of {len({t["step"] for t in wf["tasks"]})}.""")
