---
name: code
description: xonecas's engineering rules for code in any language. Use when you write, refactor, or review code in their projects, and when you choose a dependency, a file layout, a name, error handling, configuration, or storage.
---

# Write less code

> Bugs, cyclomatic complexity, time complexity, and memory complexity all grow with the number of lines of code.
> Less code, less complexity, fewer bugs.

The repo's `AGENTS.md`, `CLAUDE.md`, or `GEMINI.md` wins where it differs from this skill, except on comments, which have no exceptions. For per-language habits, read [references/languages.md](references/languages.md).

## Build only what is needed

- Write the least code that meets the spec. A feature needs a named need. Don't add something because it might be useful.
- Don't add modules, abstractions, traits, or options for later. Add them when the second use arrives.
- No backups, compatibility layers, shims, feature flags for the old path, or workarounds unless the user asks. Replace the old code and delete it.
- Copy first. If one of the user's projects already solved the problem, port it and then own it. Don't re-derive it.
- Run cleanup passes: remove duplication, unused dependencies, and dead code. On a cleanup pass, ask how to delete 40 to 50% of the code while keeping the exact same behavior. Reject cosmetic rewrites that only push complexity into a neighboring file. A clean pass with zero edits is a good result.

## Give each file one concern

- One concern per file. Group files by feature.
- Name a file for the thing it holds: `tickets.rs`, `session.zig`, `combat.go`, `editor.ts`. Never `utils`, `helpers`, `common`, or `misc`.
- Put code in the module that already owns its concern.
- Use one name for one thing, everywhere: in code, flags, docs, and UI. Consistent names make `grep` find every use.
- A core library never imports a front end. A TUI, a GUI, a headless mode, and a server are projections of one event stream. They own no domain logic.
- The recurring shape is a `protocol` package for wire and storage types, a daemon that does the work, and thin clients. The daemon listens on a Unix socket, and `--stdio` bridges to it over `ssh`.

## Write no comments

No comments, ever. Comments drift from the code they describe, and nobody maintains them.

- This covers code, doc comments, file headers, scripts, Makefiles, and config files.
- Make names and structure carry the meaning. If code needs a comment to be understood, rename it or restructure it.
- The reason for a decision goes in the commit message or a decision record in `docs/`, never in the code.
- When you touch a file that has comments, remove them.

## Treat dependencies as a cost

- Ask before you add a dependency.
- Inspect a third-party dependency, package, or skill before installing or running it. Check its source, its license, and that it contains no shady code.
- Reach for the standard library and the system's programs first: `git`, `ssh`, `curl`, `sqlite3`, and `qemu`. "The pieces that usually break are the ones we do not write."
- Write a small thing by hand when that is less than the dependency. The projects hand-write a Myers diff, an SSE parser, argument parsing, and a Markdown renderer.
- Pin exact versions, pin git dependencies to a revision, and pin the toolchain. Turn off default features you don't use.
- Be a good consumer of an SDK or API. Respect its terms, with "no sketchy stuff around subscription usage".

## Guard the boundary, then trust the types

- Trace the real data flow before you design anything.
- Validate untrusted input once, at the narrowest boundary. Inside that boundary, keep the code plain-typed and free of re-checks.
- Give a validated value its own type, so the compiler rejects the raw one. A `PhoneNumber` is not a `string`. Use a newtype, or a branded type in TypeScript.
- Model state as a tagged union with one variant per valid state. Never a bag of flags and optional fields that can hold a combination the program can't be in.
- Derive a type from its source and don't restate it. Take the row type from the query and the argument type from the function, so a change at the source reaches every use.
- Prefer declarative replacement over incremental mutation. When one owner holds the full state, set the whole value so retries are safe and half-applied states cannot exist. When concurrent writers contribute, send idempotent events.
- Keep independent axes independent. Use one composable call shape with named options instead of sibling wrappers per combination or a trailing list of booleans.
- Surface errors as they are. Never mask, swallow, or summarize a provider error or a failed write. A persistence failure stops the operation.
- An error message says what happened and what to do next, and names the thing that failed.

## Make every behaviour configurable

- Every user-facing behaviour that can vary comes from config, with a sane default.
- The order of precedence is `--flag`, then `$VAR`, then a key in the config file.
- Use XDG paths: `$XDG_CONFIG_HOME/<tool>`, `$XDG_STATE_HOME`, and `$XDG_RUNTIME_DIR` for sockets.
- Secrets come from the environment only, never from a flag or a config file.
- Express variation as data, not code branches. Providers are data, themes are data, and model catalogs are data. Generate tables like these with a script in `tools/`, and note the command that regenerates them.

## Keep state in plain files

- Start with plain files: JSON, JSONL, Markdown with frontmatter, and TSV.
- Logs are append-only. Write one record per line, fsync on write, and never rewrite or delete a committed line.
- Move to SQLite when the queries or the volume need it. Use WAL mode, a `busy_timeout`, and plain SQL. No ORM.

## Behave like a Unix tool

- When output is not a TTY, print a plain log with no escape sequences and no live region.
- Logs never go to stdout.
- Respect `NO_COLOR`, the terminal size, and exit codes.
- Make the headless mode scriptable first. Interactive mode is a projection of it.

## Make it fast and small

- Performance is a feature. Measure it from the first commit and with every change after.
- Keep memory low and startup fast. Ship a single binary where the language allows it.
- Large data never costs responsiveness. Virtualize long lists, and repaint only what changed.

## Hold production quality

"We are the maintainers of this codebase, treat it with care and attention to detail." This is not a toy.

- Keep code formatted and lint-clean, with warnings as errors.
- When auditing code, try to disprove each finding against real guards and tests before reporting it.
- `scripts/verify`, or the repo's equivalent, is the gate for every change.
- Then prove the change with the **verification** skill.
