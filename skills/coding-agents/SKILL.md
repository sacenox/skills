---
name: coding-agents
description: The invariants xonecas holds for the coding agents and agent tools they build. Use when you design or change an agent loop, a provider layer, model tools, session storage, interrupts, a TUI or headless front end for an agent, skills loading, or subagents.
---

# Build a coding agent

The user has built this many times: mini-coder in TypeScript, mini-coding-agent in Zig, tiny-c-agent in C, potatoz, termite, shoot, orc, and the rat family. These are the decisions that kept surviving. The project's design doc wins where it differs.

Above all, the agent is minimal and transparent, and the user stays in control.

## The loop

- No loop limits. No turn cap, tool-call cap, token budget, or timeout imposed by the agent. The user's interrupt is the limit.
- No hidden work. The loop adds no reminders, hidden blocks, or meta-messages between steps.
- Provider errors surface as they are, never masked or summarized.
- A failed request is a rolled-back transaction. It never enters the context or the log, so the user retries by resending the turn unchanged.
- The default is no compaction and no automatic retries. A design that wants them says so, and records what it keeps, for example raw events kept in storage while the prompt is compacted.

## Interrupts

- **Esc** pauses politely at the next step boundary.
- **Esc** again while pausing, or **Ctrl+C**, cancels the turn. That aborts the request, kills each tool's process group, kills child agents from the bottom up, and records an aborted result.
- **Ctrl+C** on an idle input clears the draft. **Ctrl+D** on an empty draft exits.
- Completed side effects are never undone.
- A steering message sent during a turn waits in a queue, and joins the conversation at the next step boundary.

## Context

- The model sees the configured system prompt, plus the resource files the user opted into: `AGENTS.md` files and the skill index.
- Keep the prompt cache-friendly. Put stable content first, and keep tool schemas deterministic.
- Skills follow the Agent Skills spec. Index each skill by name and description, load the body on request, and load it once per session.
- Reasoning text can be stored, but it is not sent back to the provider.

## Tools

Keep few tools, and pick one of two designs:

- **Three tools:** `read`, `edit`, and `bash`.
- **One code tool:** `execute(script)` or `code(script)`, which runs JavaScript in QuickJS. It binds the file, shell, skill, todo, ask, task, and MCP calls. Never add `read`, `edit`, or `bash` beside it.

Tool arguments are untrusted. Validate them once, at the boundary. Generate the description the model sees from the binding table, because a binding the model can't see is a bug. Return the applied diff from an edit.

## Permissions

None. No sandbox and no permission layer. Tools run with the user's permissions. Isolation is the environment's job: `nono`, a container, a VM, or a remote box.

## Providers

- Providers are data. Implement each wire protocol once, such as `openai-completions`, `openai-responses`, `anthropic-messages`, and Google's. Each model names its protocol, base URL, and headers. The code has no branches for a specific provider.
- Generate the model catalog from models.dev with a script, and trim it to the models that the available keys reach.
- Record token counts, cache hits, and cost for every turn.
- Start with one curated model, and widen the list only by the user's decision.

## Sessions

- A session is an append-only log, fsynced on write. Never rewrite or delete a committed line. A failed write stops the turn.
- JSONL with one message per line is the default. SQLite is for trees of sessions, such as forks and subagents, or for large volume. Store each request and tool call as an intent and a resolution, and close open intents after a crash.
- The provider request is a fold over the log.

## Front ends

- The agent core never imports a front end. A TUI, a headless mode, and a server are projections of one event stream. They own no agent, provider, or tool logic.
- A headless mode is a well-behaved Unix tool, and its output is a plain log.
- A TUI follows the terminal rules in the **design** skill: scrollback first, a live region, and counted event markers.
- Diagnostics stay local. No telemetry.

## Config

The order of precedence is `--flag`, then `$VAR`, then a config key under XDG paths. Prefer global config. Add project-local config only when the design asks for it.

## Subagents

Subagents go one level deep, through `task()`. Define each one as a Markdown file in `.agents/agents/<name>.md`. Frontmatter sets the model and the effort, and the body is its system prompt. A subagent has no `task()` of its own. Parallel subagents work in separate git worktrees.

## Verify

Run against the real provider with the cheapest model that exercises the path, in a real kitty window, through the **verification** skill. No mock providers and no replay files.
