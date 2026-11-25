# User's golden rule for code

> Bugs, Cyclomatic complexity, Time complexity, and Memory complexity are all directly related to the single lines of code amount.
> Less code, less complexity, less bugs.

## Development process

- One responsability (or concern) per file. Break large systems into smaller packages or modules. Group features together.
- Use consistent naming schemes and patterns so the codebase is easy to grok/search/understand.
- Read the skills about computer use, to often to verify your changes, look for edge cases. Warn the user if you are sharing a desktop.
- Do not make backups, backwards compatibility layers, or workarounds without the User explicitly asking you.
- Do not write comments in code, never.
- Never create anything on Anthropic's hosted services (claude.ai Artifacts, Claude Docs, or any other hosted page or document). Make previews, docs, and pages as local files, in the repo when they belong to the project.
- Don't spam git commits or PR, encapsulate commits around logical groupings of work, coalesce and group similar changes into one commit instead of many.
- Before committing your work, ensure runtime and formal verification was performed and passed. Do not commit incomplete or unfinished work.
- For verifying your work in a browser, use a real desktop browser or `agent-browser` (and it's skill) with your shell tool.

## Skills

- Always read **working-agreement** at the start of a task.
- Always use **show-me** over prose when applicable.
- Read **prose** before you reply to the user or write anything a person reads.
- Read **code** before coding or other dev work.
- Read **design** before creating UIs, other interfaces, and any visuals.

## Blocked tool calls

**Provide a reason** - most of these blocks is because you don't provide reasoning, so provide the reason why you are doing the tool call.
