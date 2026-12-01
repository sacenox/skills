---
name: verification
description: Prove a change works in the real product before you call it done. Use before you commit, move a ticket to review, or report a task as finished, and when you plan how to check a CLI, TUI, GUI, web app, daemon, or coding agent.
---

# Verify in the real product

Tested is not verified. A passing test or script proves only the paths it knows. Walk the product as a user will, and push on its edge cases.

A subagent's claim is not verified either. Subagents can do the bulk of the work, but you run the final check yourself.

## Use the real thing

- The real binary, from a release build. A change isn't ready until it works in a release build.
- The real provider, with real requests. Use the cheapest fast model that exercises the path, a flash-tier model such as `opencode-go/deepseek-v4.1-flash` in late 2026.
- Real data at real volume, such as a real session with 100,000 events. Synthetic events don't count.
- A real window for anything interactive.

No mock servers, fixture endpoints, replay files, fake terminals, pseudo-ttys, or stand-in agents. "They prove nothing."

Unit tests are for local behaviour, such as a parser or a fold. Behaviour that would need a mock, a fake terminal, or a simulated third party gets a manual check instead. Some repos say not to add tests unless asked, and those repos win.

## Check each surface its own way

| Surface | How to check it |
| --- | --- |
| CLI, headless | A plain shell run. Check the exit code. Check that stdout is clean when piped, with no escape sequences and no logs. |
| TUI | A real kitty window, driven through its control socket. Read back the text and take screenshots. |
| Desktop GUI | **linux-computer-use**. Take screenshots and recordings, and inspect them visually. |
| Web | **agent-browser** or a real desktop browser. After a deploy, verify the real external HTTPS URL with clean cookies, not just localhost. |
| Game, interactive | Prefer blind playtests by a cheap model (without showing the source code) over scripted happy-path harnesses when judging balance and feel. |
| Daemon, server | A script that drives the real wire on a temporary home. |

Read every screenshot yourself. A harness exiting 0 proves nothing about layout or visuals. Check narrow, desktop, and fullscreen viewports for text clipping, misaligned baselines, overlapping elements, 4-digit counters, and multi-paragraph text. Type and scroll while live updates stream in to catch focus or scroll resets.

Keys such as Esc, Ctrl+C, and Ctrl+D are proven only in a real kitty window, because the kitty keyboard protocol sends different bytes than a plain terminal does.

For a kitty check:

- Use a unique socket path for each check, such as `/tmp/<project>-verify-$(date +%s)-$$/k.sock`.
- Launch with `kitty --override allow_remote_control=yes --listen-on unix:$SOCK`.
- A launch that returns 0 proves nothing about the socket. Confirm it with `kitty @ --to unix:$SOCK ls`.
- Tear down only the handles you recorded: the PID, the socket, and the window id. Never `pkill`, never `close-window --match all`, and never a shared or guessed socket.

## Keep checks away from the user's data

- Set `HOME` and `XDG_RUNTIME_DIR` to a temporary folder for the process under test. Keep the real `HOME` for `cargo`, and the real `XAUTHORITY` for X access.
- Never check against the repo's own `tickets/`, an installed daemon, or the user's store.
- Use a throwaway home for tests, not for work the user asked to build or update in place. Never start an unasked throwaway VM bake or rebuild when the user asked to bake or install the real artifact.
- When the user says the work is already verified and asks to commit, commit without starting a new verification run.
- If a check needs the user's login, such as a logged-in CLI, run it in a throwaway project folder. Delete its transcripts afterwards.
- The user must be able to see a check you start, and to stop it. If they ask you to stop, stop at once.

## Walk it as a new user

Before you hand a change over, give the product a fresh start, as if the user had just installed it. Wipe the throwaway state, launch it, and walk the first run with no prior setup. Then walk the paths the change touched, and push on their edge cases.

After a long or real run, read its logs. Look for errors and retries the user never saw, and report them.

## Fix the environment first

Unverified work is usually a symptom of the environment. If you can't see or drive what you built, such as visual work with no desktop or a browser that can't open, fix the environment before you claim anything. Don't fall back to a check that proves less.

## Measure

Performance is a feature, so measure it from the first commit. Report real numbers: time to first token, startup time, memory, frame time, and the event count you tested with. "Fast" is not a number.

## Keep the scripts

When you check the same thing twice, save the check as a script in the repo's `scripts/` or `tools/` folder, so the next check is one command. A script tests only our product. It never starts a coding agent, and it never tests someone else's app.

`scripts/verify`, or the repo's equivalent, runs the format, lint, and test gates, with warnings as errors. Run it on every change. It is the floor, not the proof.

Keep tests and scripts fast. When a check is slow, a manual walk in the product is better than waiting on it.

## Report the check

End with what you checked and what you didn't:

```
Checked: release build, a real kitty window on a temporary home, 100k-event session scrolls at 4 ms a frame.
Not checked: macOS, and the remote server path.
```

If you could not check something that matters, say so first, as a failed check. Don't bury it.
