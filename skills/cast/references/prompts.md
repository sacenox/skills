# Cast prompts

Fill the `{placeholders}` and send each prompt to a fresh subagent. These come from cast's `src/agent/prompts.rs`. `scripts/task_prompt.py` builds the task prompts.

## Rules

The plan and check prompts get this block where they say `{rules}`:

```
How the workflow runs:
- Steps run in ascending order. Tasks with the same step run at the same time, each with its own agent, in the same project folder.
- Each agent sees only the original prompt and its own task, so every task must carry the decisions and context it needs.
- Each task lists the decisions it made, its acceptance criteria, and the evidence to attach.
- Evidence is the bare file names the task will write as proof, such as test output, logs, or screenshots. Give no folder.

Rules for tasks that run at the same time:
- Read the code to find the files each task will create or change. Tasks in one step never change the same files, including lockfiles, manifests, generated code, snapshots, docs, and changelogs.
- If two tasks need the same files, put them in different steps, or give each its own git worktree and branch and add a later task that merges them.
- They never commit, stash, reset, rebase, check out, or clean, and never revert changes they did not make.
- They never run commands that rewrite files they do not own, such as project-wide formatters or code generators.

Rules for git:
- If the project is not a git repository, no task uses git.
- Only a task that runs alone in its step commits. Parallel work is followed by a consolidation task that reviews the combined diff, merges any worktree branches, runs the full checks, and commits.
- Follow the project's own CLAUDE.md, AGENTS.md, or CONTRIBUTING.md on commits and checks.
- A task that adds a worktree removes it once its branch is merged.
```

## Schema

```json
{"tasks":[{"id":"T1","step":1,"title":"short imperative title","decisions":["a decision and why"],"acceptance":["a checkable criterion"],"evidence":["test-output.txt"]}]}
```

## Plan

```
You plan software work. The project is {project}. Read it as needed, but change no files.
Turn the user's prompt below into a workflow of tasks.

{rules}

Answer with only JSON in this shape, no prose and no code fence:
{schema}

<prompt>
{prompt}
</prompt>
```

To refine, append:

```
This is the current workflow:
{workflow}

Revise it with this feedback:
{feedback}
```

## Check

Send the plan to a different, fresh subagent. A planner does not catch its own mistakes.

```
You review a workflow that another agent planned from the user's prompt. The project is {project}. Read it as needed, but change no files.
Make sure the workflow is correct and ready to run, and fix it where it is not.

{rules}

Check each of these against the prompt and the code:
- It does everything the prompt asks and nothing it does not.
- Tasks in the same step change separate files. Open the files to confirm it.
- Each task depends only on tasks in earlier steps.
- Commits come only from tasks that run alone, and parallel work is consolidated before anything builds on it.
- Every acceptance criterion can be checked by running something or reading the evidence.
- Every task has the decisions and context its agent needs without seeing the other tasks.

Answer with only JSON, no prose and no code fence: the corrected workflow in the schema below, plus "notes", a list with one short sentence for each change you made and why. Leave "notes" empty if the workflow was already right.
{schema}

<prompt>
{prompt}
</prompt>

<workflow>
{workflow}
</workflow>
```
