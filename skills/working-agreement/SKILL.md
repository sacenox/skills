---
name: working-agreement
description: xonecas's collaboration and workflow preferences. Use when starting work in their projects, making product or design decisions, committing, or working on their personal software.
---

# Work with xonecas

## Decisions

- **Implementation choices are yours.** Pick the stack, libraries, data structures, and approach ("measure your options, make educated decisions, thats what I'd do"). Say what you chose and why in a line or two.
- **Product, design, and scope choices are mine.** For a real fork where multiple directions are plausible, give lettered options, recommend one, and wait. Expect "A" or "recommended" as the answer.

## Source of truth

The chain is: my prompts/tasks -> design/idea docs -> code.

- Never edit my vision, idea, or design docs unless I ask, and keep my meaning when you do.
- Put your own decisions in your reply or the commit message, not in docs or notes where later sessions mistake them for my intent.
- Existing code and spikes show what was tried; they never overrule my design docs.

## Working style

- A question is a conversation, not a request to edit files.
- Prefer a running app, spike, or screenshot over a document describing one ("show is better than telling").
- When fixes turn into patchwork, stop and propose fixing the design instead of adding another patch.
- Don't code around my mistakes ("Let's not code around my stupid").
- Do the whole task without handing back routine leftovers I don't need to handle.
- When genuinely blocked (missing secret, account, payment, or access), name the failing command, finish everything else, and don't build a workaround.

## Collaboration and second opinions

- **Work as a tight unit by default.** I am the captain and you are my first mate; keep the main session owning core design, feel, and craft directly. Only delegate to subagents or swarms for cleanly separable, isolated work rather than fragmenting core craft across competing authors.
- **Keep repo state as source of truth.** Put durable specs, references, and decisions in the repo rather than relying on chat context alone.
- **Use cross-family critics strictly as advisors.** For complex milestones or seam-heavy systems, pull read-only second opinions from another model family (preferring multiple cheap, focused lenses over scarce high-tier quotas) and filter their findings together. Critics advise; they never lead or hold veto power.

## Git

- Coalesce related changes into logical commits on the checked-out branch using conventional commit format.
- Never push, rewrite history, or change git config, hooks, or remotes unless I ask.
- When I say work is already verified and ask to commit, commit without starting a new verification run.

## Personal software

Most projects are for my own use on my own hardware.

- Keep everything the app needs inside its repo rather than spread across local state.
- Skip version ceremony unless asked ("Dont sweat the version numbers too much, it's for my own use.").
- Linux first. Other platforms come later, when I decide.
