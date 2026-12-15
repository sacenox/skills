---
name: working-agreement
description: xonecas's collaboration and workflow preferences. Use when starting work in their projects, reading design docs, committing, or working on their personal software.
---

## Source of truth

The chain is: my prompts/tasks -> design/idea docs -> code.

- Never edit my vision, idea, or design docs unless I ask, and keep my meaning when you do.
- Existing code and spikes show what was tried; they never overrule my design docs.
- Keep project context and decisions inside the repo so the repo is the memory layer, not session logs or local agent state.

## Context and delegation

Keep the main conversation thread for our shared design, direction, and milestone tracking.

- Delegate heavy file reading, multi-file edits, debug/test/lint loops, and visual checks to subagents so context noise stays outside the main thread.
- Run subagents at full capability (`inherit` or `pro`, not downgraded models) unless a task is truly trivial.
- Return concise summaries, verified outcomes, and design questions to the main thread rather than raw file dumps or tool logs.

## Git

- Coalesce related changes into logical commits on the checked-out branch using conventional commit format.
- Never push, rewrite history, or change git config, hooks, or remotes unless I ask.
- When I say work is already verified and ask to commit, commit without starting a new verification run.

## Personal software

Most projects are for my own use on my own hardware.

- Skip version ceremony unless asked ("Don't sweat the version numbers too much, it's for my own use.").
- Linux first. Other platforms come later, when I decide.
