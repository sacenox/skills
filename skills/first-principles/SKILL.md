---
name: first-principles
description: Break through an apparent tool, API, or library limit by reasoning from first principles instead of settling for a workaround. Use when docs, an error, or an assumption says something cannot be done and a clean solution sits beneath the blocking layer.
---

# First principles

Adapted from Kit Langton's `first-principles` skill at `https://skills.kitlangton.com`.

A "can't" is a hypothesis, not a fact. Before accepting a limitation, find the layer where it lives, then decide from evidence whether to work within it, go under it, or replace that layer.

## 1. State the limitation precisely

Write one line: what we want, what blocks it, and who said it is blocked (docs, an error, an agent's assumption, or folklore). Done when the blocker is a specific claim someone can check.

## 2. Research both ends of the timeline

Check three angles, using parallel research subagents when the scope warrants it:

- **Primary sources:** the actual source code, papers (recent and old), specs, and release notes.
- **Prior art:** how other projects solved it, and what users report in issues.
- **The mechanism:** trace the data path to the exact line where the limitation is enforced.

Done when you can point to the file and line, paper section, or spec clause where the limit lives, or prove it does not exist.

## 3. Find the seam

Ask, in order:

1. Is the limit real, or only in the wrapper or API surface we use?
2. Is there a lower layer we control (decoder loop, raw buffers, protocol, build step) where the goal is easy?
3. Would a small purpose-built implementation beat the general one? Name what ours would do differently and the size of a first version.

Done when you have 2 or 3 candidate approaches, including at least one that goes under or replaces the blocking layer.

## 4. Plan from evidence

Synthesize a phased plan with a **measurable gate**: an eval, benchmark, or test that decides go or no-go. Start with a short spike that proves or kills the riskiest assumption.

Done when the plan names the gate, the spike, and the evidence behind the recommendation.

## 5. Recommend

Tell the user the limitation, where it lives, the recommended approach and its evidence, and the gate. Build the spike when the change is in your lane, and bring anything outward or costly to the user first.
