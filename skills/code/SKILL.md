---
name: code
description: xonecas's engineering and code style preferences across languages. Use when writing, structuring, or refactoring code in their projects, or choosing dependencies, error handling, configuration, or storage.
---

# Write less code

> Less code, less complexity, fewer bugs.

A repo's own `AGENTS.md`, `CLAUDE.md`, or `GEMINI.md` overrides this skill where it differs, except on comments.

## Minimal code and dependencies

- Write the least code that meets the spec. Add abstractions, traits, or options when the second use arrives, not before.
- No backups, compatibility layers, migrations for old data, shims, feature flags for old paths, or workarounds unless I ask. Replace and delete the old code.
- If one of my other projects already solved the problem, port it and own it instead of re-deriving it.
- Prefer the standard library and system tools (`git`, `ssh`, `curl`, `sqlite3`, `qemu`) over third-party dependencies. Pin exact versions and toolchains, and turn off unused default features.

## Structure and naming

- One concern per file, grouped by feature, named for what it holds (`tickets.rs`, `session.zig`, `combat.go`, `editor.ts`). Avoid `utils`, `helpers`, `common`, and `misc`.
- Use one name for one thing across code, flags, docs, and UI so `grep` finds every use.
- Core libraries never import a front end. TUIs, GUIs, servers, and headless modes are projections of one event stream and own no domain logic.
- Preferred daemon shape: a `protocol` package for wire and storage types, a daemon on a Unix socket, and thin clients (`--stdio` bridges over `ssh`).

## No comments

- No comments in code, doc comments, file headers, scripts, Makefiles, or config files.
- Let names and structure carry the meaning; put rationale in commit messages or `docs/` decision records.
- Remove existing comments in files you touch.

## Types and errors

- Give validated values their own type (newtype or branded type) and model state as a tagged union with one variant per valid state, not a bag of flags and optional fields.
- Prefer declarative full-state replacement (or idempotent events when concurrent writers contribute) over incremental mutation.
- Prefer one composable call shape with named options over sibling wrappers per combination or trailing booleans.
- Surface raw errors without swallowing or summarizing them; persistence failures stop the operation. Error messages say what happened, name what failed, and say what to do next without apologizing.

## Configuration and storage

- Make variable user-facing behavior configurable with sane defaults. Precedence: `--flag`, then `$VAR`, then config file.
- Use XDG paths (`$XDG_CONFIG_HOME/<tool>`, `$XDG_STATE_HOME`, `$XDG_RUNTIME_DIR`). Keep secrets in environment variables only, never in flags or config files.
- Express variation (providers, themes, model catalogs) as data rather than code branches; generate tables from scripts in `tools/`.
- Start with plain files (JSON, append-only fsync'd JSONL, Markdown with frontmatter, TSV). Move to SQLite (WAL mode, `busy_timeout`, plain SQL, no ORM) when queries or volume need it.

## Unix behavior and performance

- Make headless mode scriptable first; interactive mode projects it.
- When not a TTY, print plain logs with no escape sequences or live regions. Keep logs off stdout, and respect `NO_COLOR`, terminal size, and exit codes.
- Keep memory low and startup fast, ship a single binary where the language allows, and virtualize long lists.
