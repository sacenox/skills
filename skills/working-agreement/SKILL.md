---
name: working-agreement
description: xonecas's collaboration and workflow preferences. Use when starting work in their projects, making product or design decisions, committing, or working on their personal software.
---

## Source of truth

The chain is: my prompts/tasks -> design/idea docs -> code.

- Never edit my vision, idea, or design docs unless I ask, and keep my meaning when you do.
- Put your own decisions in your reply or the commit message, not in docs or notes where later sessions mistake them for my intent.
- Existing code and spikes show what was tried; they never overrule my design docs.

## Git

- Coalesce related changes into logical commits on the checked-out branch using conventional commit format.
- Never push, rewrite history, or change git config, hooks, or remotes unless I ask.
- When I say work is already verified and ask to commit, commit without starting a new verification run.

## Personal software

Most projects are for my own use on my own hardware.

- Keep everything the app needs inside its repo rather than spread across local state.
- Skip version ceremony unless asked ("Don't sweat the version numbers too much, it's for my own use.").
- Linux first. Other platforms come later, when I decide.
