---
name: verification
description: xonecas's preferences for verifying changes in the real product before shipping or calling work done.
---

# Verify in the real product

Unit tests are for pure local logic (parsers, folds). For integration, UI, and end-to-end behavior, prefer verifying the real product over mocks, fixture endpoints, replay files, fake terminals, pseudo-ttys, or stand-in agents.

## How to verify each surface (when changed)

| Surface | Preference |
| --- | --- |
| CLI, headless | Run in a real shell; check exit code and clean piped stdout. |
| TUI | Drive a real `kitty` window via a unique control socket (`kitty --override allow_remote_control=yes --listen-on unix:$SOCK`, confirm with `kitty @ --to unix:$SOCK ls`, tear down only your own PID/socket/window) so real key protocols (`Esc`, `Ctrl+C`, `Ctrl+D`) are exercised. |
| Desktop GUI | Run in a real desktop window and inspect screenshots or recordings visually. |
| Web | Use `agent-browser` or a real desktop browser; after a deploy, check the real external HTTPS URL with clean cookies. |
| Game, interactive | Prefer blind playtests by a cheap model (without source code) over scripted happy-path harnesses when judging balance and feel. |
| Daemon, server | Drive the real wire against a throwaway home. |

When a change calls a real LLM provider, use the cheapest fast flash-tier model that exercises the path.

## Protect live data

- Point test runs at a throwaway `HOME` and `XDG_RUNTIME_DIR` (keep the real `HOME` for build caches like `cargo` and the real `XAUTHORITY` for X), never at my live store, repo `tickets/`, or installed daemon.
- Don't use a throwaway target when I explicitly asked to build or install the real artifact in place.
- If a check needs my login, run it in a throwaway folder and delete its transcripts afterwards.

## When to go deeper

Reserve heavy checks for milestones, releases, or performance-sensitive changes rather than every small edit:

- Verify a release build from a clean fresh-user start (empty throwaway state) and skim logs for hidden errors or retries.
- Measure real data volumes (not synthetic stubs) and report real numbers (startup, memory, frame time, event count) when performance is part of the change.

## Scripts and reporting

- Save repeated checks in `scripts/` or `tools/` so they run in one fast command; scripts test only our product.
- End verification summaries concisely with `Checked:` and `Not checked:`, leading with anything important you could not verify (such as missing access, packages, or desktop session).
