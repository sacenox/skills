---
name: critic
description: Pull read-only cross-family second opinions via OpenCode Go DeepSeek V4.1 Flash using the bundled critic CLI. Use on complex milestones, seam-heavy systems, architectural forks, or risky diffs when multiple cheap, focused critique lenses beat burning scarce high-tier quotas.
---

# Cross-family critic

Run read-only second opinions from another model family (`opencode-go/deepseek-v4.1-flash` by default) through the bundled `critic` CLI backed by `@opencode/sdk`. Critics inspect the workspace directly with read-only tools and never edit files.

## When to call it

- Before landing a complex milestone, risky refactor, or seam-heavy change (IPC, persistence, concurrency, auth, parsers, state machines).
- When choosing between plausible architectures or checking whether an implementation drifted from the spec.
- Skip it for trivial edits, typos, or mechanical renames.

## How to invoke it

`critic` is linked into `~/.local/bin/critic` (and lives at `~/.agents/skills/critic/scripts/critic`). It requires `OPENCODE_API_KEY` in the environment.

Prefer one call with multiple narrow `--lens` flags over one broad "review everything" prompt. Multiple lenses fan out in parallel inside a single embedded OpenCode host:

```sh
critic --dir /path/to/repo \
  --lens "boundary seams, protocol contracts, and mismatched assumptions" \
  --lens "failure modes, error paths, resource leaks, and race conditions" \
  --lens "spec drift and unnecessary complexity" \
  --file src/server.ts --file src/client.ts \
  "Review the uncommitted changes in git diff against docs/spec.md."
```

Useful options:

- `--dir <path>`: target repo or workspace directory (defaults to cwd).
- `--lens <text>`: repeatable focused review lens; each lens runs as an independent parallel session.
- `--file <path>`: repeatable starting file path for the critic to read first.
- `--prompt-file <path>` or piped stdin: pass a longer brief or plan.
- `--model <provider/id>` or `$CRITIC_MODEL`: override model (default `opencode-go/deepseek-v4.1-flash`; `opencode-go/deepseek-v4-pro` is also available).
- `--effort <level>` or `$CRITIC_EFFORT`: `low`, `high` (default), `max`, or `none`.
- `--max-steps <n>` or `$CRITIC_MAX_STEPS`: cap tool steps per lens (default `12`).
- `--json`: machine-readable output with per-lens text, tool counts, tokens, and timing.
- `--verbose`: stream progress to stderr while keeping stdout clean.

## Filtering findings

- Critics advise; they never lead or hold veto power.
- Check every reported file path, line number, and claim in the real codebase before acting on it.
- Discard false positives and style nitpicks; keep concrete bugs, broken invariants, and real design risks, and review the remaining findings with the user.
