---
name: cast
description: Turn a prompt into a workflow of tasks, let the user review and edit it in a local web page, then run it with subagents, step by step, with parallel tasks in a step. Use when the user types `/cast <prompt>`, or asks to plan work as a workflow, review the plan, and run it with agents.
disable-model-invocation: true
---

# Cast a prompt into a workflow

`/cast <prompt>` plans the prompt as tasks in steps, checks the plan with a second agent, shows it in a review page, and runs the approved version with one subagent per task. The idea and the prompts come from the cast app in `~/s/repos/cast`.

You are the planner's client and the run's scheduler. Subagents plan, check, and do the tasks. You never do a task's work yourself, and you check every result yourself.

## The workflow

A workflow is a list of tasks. Each task has an `id`, a `step`, a `title`, the `decisions` it made, its `acceptance` criteria, and the `evidence` files it will write. Steps run in order. Tasks that share a step run at the same time.

The state lives outside the project, so cast never adds files to it:

```
${XDG_STATE_HOME:-~/.local/state}/cast/<project folder name>/<slug>/
	prompt.md         the user's prompt
	v1.json, v2.json  one file per version: {"tasks": [...], "notes": [...]}
	decision.json     the user's last click, until you read it
	run-v2/run.json   the run of v2
	run-v2/T1/        the evidence T1 wrote
```

The slug is the first line of the prompt in kebab case, at most 40 characters. Call this folder `$dir`.

## 1. Plan

1. Write the prompt to `$dir/prompt.md`. If the prompt names files, read them, so the planner gets the same context the user meant.
2. Send the plan prompt from [references/prompts.md](references/prompts.md) to a fresh subagent. Tell it to change no files.
3. Send its JSON and the prompt to a second fresh subagent with the check prompt. A planner does not catch its own mistakes.
4. Write the checked workflow to `$dir/v<N>.json`, with the checker's notes. If the check fails or returns bad JSON, keep the draft and put the reason in `notes`.
5. Normalize the steps before you write: sort by step, and number them 1, 2, 3 with no gaps.

## 2. Review

1. Start the server in the background, once per session, and read the URL it prints:

	```sh
	python3 -B <this skill>/scripts/serve.py "$dir"
	```

2. Give the user the URL. Open it with `xdg-open` only if they ask. The page shows the prompt, the steps as columns, and the selected task in a side panel. The user edits tasks in place, moves a task to an earlier or later step, runs it alone, adds or deletes tasks, and writes feedback. Every edit saves to the current version.
3. Wait for a click in the background. The command exits when the user decides, and its output is the decision:

	```sh
	until [ -f "$dir/decision.json" ]; do sleep 1; done; cat "$dir/decision.json"
	```

4. Read `$dir/v<N>.json` again, because the user may have changed it. Then delete `decision.json` and act on the `action`:

| Action | What you do |
| --- | --- |
| `refine` | Plan again with the refine prompt, the current version, and the `feedback`. Check it and write `v<N+1>.json`. Wait again. |
| `discard` | Delete `v<N>.json`. If an older version is left, wait again. Otherwise stop the server and ask the user to edit the prompt. |
| `approve` | Run the version in the given `mode`. |

## 3. Run

Three scripts keep the run state, so you never edit `run.json` by hand. `PROJECT` is the project folder.

```sh
python3 -B <this skill>/scripts/run.py "$dir" start MODE            # create run.json, or resume it
python3 -B <this skill>/scripts/run.py "$dir" next                  # the task ids to start now
python3 -B <this skill>/scripts/task_prompt.py "$dir" ID PROJECT    # the prompt for one task
python3 -B <this skill>/scripts/run.py "$dir" mark ID running
echo "SUMMARY" | python3 -B <this skill>/scripts/run.py "$dir" mark ID done
```

The page polls `run.json` every second and shows the progress. `start` on an existing run resumes it, and marks a task that was still `running` as failed, because it was cut off.

Repeat until every task is done:

1. Run `next`. It prints the queued tasks of the current step, or one of them in `task` mode. It prints nothing while a task is running, failed, or cancelled.
2. Mark each one `running`. Write each task prompt to `$dir/run-v<N>/<ID>.prompt`, and send all of them in one message, so they run in parallel. Tell each subagent to read its file and follow it, so you don't copy the prompt into the message.
3. When a subagent returns, read its summary and its evidence. Run the acceptance checks yourself. A subagent's claim is not proof. Mark the task `done` or `failed`, with your own one-line summary on stdin.
4. Look for `decision.json`. Act on it, and delete it.
5. When the batch is done, run `next` again in `all` mode. In `step` or `task` mode, or after a failure, start nothing new and wait for a decision as in step 2 of the review.

While tasks run, keep the decision wait from the review going in the background, so a Pause or Cancel click reaches you at once.

| Action | What you do |
| --- | --- |
| `pause` | Let the running tasks finish, start nothing new, and wait. |
| `continue` | Run `run.py "$dir" continue MODE`. It queues the failed and cancelled tasks again. Then go on. |
| `cancel` | Stop the running subagents, mark them `cancelled`, and wait. |

A failed task stops the run. Tell the user which criterion failed and why, in one or two sentences, and wait.

## 4. Finish

1. When every task is done, run the project's own checks, and walk the change in the real product with the **verification** skill. The run is not verified until you have done this.
2. Stop the server by the PID you started. Never `pkill`.
3. Report each task in one line, with its status and its evidence, then what you checked and what you didn't.

## Keep it honest

- Planner and checker subagents read the project but change nothing.
- Never edit a version that has a run. Refine it into a new version instead. The server refuses those edits.
- Never commit unless a task says to, and only from a task that runs alone in its step.
- Give the user the URL, the version, and the step that is running whenever they ask where things are.
