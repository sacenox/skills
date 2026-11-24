---
name: new-project
description: Start or restructure a project the way xonecas sets them up. Use when you bootstrap a new repo, write or trim an AGENTS.md or CLAUDE.md, add a design doc or a decision record, set up verify scripts, or pin a toolchain.
---

# Start a project

A project starts with the user's vision doc, and grows one verified step at a time.

## The vision doc is the user's

The user writes `<project>.md`, as in `cast.md`, `shoot.md`, or `minimal-termite.md`. It says what the thing is, how it should feel, the invariants, the tech, and references to other tools. It is the source of truth, and agents never edit it.

If the user asks for a longer design, write `DESIGN.md` or `SPEC.md` beside the vision doc, from the user's words only, one question at a time. Every change to the design needs the user's decision.

The chain of truth is the user, then the design doc, then the vision doc, then the code. Keep it to one chain. A second design doc that agents wrote is drift, and it goes.

Spikes come early and teach what the API needs. Keep them while they help, but they never overrule the vision doc.

## AGENTS.md stays short

Write `AGENTS.md`, and make `CLAUDE.md` a symlink to it, or the reverse. Often one or two lines are enough: the vision doc is the source of truth, and here is how to build and verify. Every line costs context in every session. "If a fact can be learned by reading the code, it does not belong here."

```markdown
# <project>

<One or two sentences: what it is, and its parts.> `<project>.md` holds the user's vision. Read it first, and never edit it.

## Guardrails

- <Invariant, stated as a fact.>
- Ask before adding a dependency.
- Do not add comments.
- Do not add scope. If that blocks, stop and report.

## Verification

- `scripts/verify` runs the format, lint, and test gates.
- <How to prove the change in the real product: the window, the script, the provider, and the model.>
- <The names of the environment variables that hold the keys. Never their values.>

## Git

- <The commit style, and whether a remote exists.>
```

- A rule that a tool enforces can go in a table with two columns, the rule and what enforces it. A rule with nothing to enforce it is a request.
- The file describes the repo only. It makes no claims about the machine.
- Don't copy rules from a skill into it. Link the skill.

## Decision records

Put accepted decisions in `docs/<topic>.md`. Each file covers one decision:

```markdown
# <Decision as a title>

Date: YYYY-MM-DD

## Context
## Decision
## Consequences
## References
```

Measure before you decide, and put the measurement in Context. For example: "`ssh localhost 'sleep 60'` left no `sleep` process two seconds after the client was killed."

## Scaffolding

- Pin the toolchain from day one with `rust-toolchain.toml`, the minimum Zig version, or the `go` line.
- Add `scripts/verify` before the first feature. It runs the format, lint with warnings as errors, and the tests.
- Add a smoke script that sends one real request through the real binary.
- Measure performance from the first commit. Write the benchmark before you have something to optimize.
- If the project uses tickets, keep them in `tickets/` as Markdown, worked with the `rats` skill.
- Add a secrets hook that refuses commits containing keys, and set `git config core.hooksPath scripts/hooks`.
- Run `git init` with no remote. The user adds one when the project is ready.
- The README says how to build, how to run, and the URL to open. Nothing more until there is a product to describe.
- Clone, build, install. A new user runs one command for each, with nothing to fix by hand.

## Port before you write

Most new projects descend from an earlier one, such as mini-coding-agent, orc, shoot, rats, or termite. Copy what already works into the new repo, and own it from then on. Don't edit the source project. Don't carry over its scope.

## Grow in proven steps

Work in small steps that can each be proven. Each step ends working in the real product, and is checked with the **verification** skill before the next one starts.
