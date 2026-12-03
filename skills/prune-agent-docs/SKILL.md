---
name: prune-agent-docs
description: Audit unstructured agent-facing text in a repo (AGENTS.md, skills, rules, architecture and spec docs), replace enforceable rules with code, types, lints, and tests, and prove remaining text with a blinded ablation eval. Use when the user types `/prune-agent-docs` or asks to prune and test agent instructions in a repo.
disable-model-invocation: true
---

# Prune agent-facing text

`/prune-agent-docs` replaces agent-facing prose with executable checks and proves what text earns its context window. Never replace a failure mode with new prose when a type, lint, or test can catch it.

## 1. Inventory

Find every unstructured agent-facing text file in the repo: `AGENTS.md`, `CLAUDE.md`, local skills, editor or agent rules, and architecture or spec Markdown docs. Record each file's path and byte size.

Read every claim in those files and sort each one into one of three buckets:

- **Restates code or types.** Delete it.
- **Mechanically enforceable.** Convert it into a linter rule, compiler check, typed API, or test, then delete the prose.
- **Irreducible judgment call.** Mark it as a candidate to keep, only if concise and proven in step 3.

Present the inventory table (file, bytes, bucket counts) before deleting judgment-call files the user may want to inspect.

## 2. Prune and enforce

1. Implement the automated checks first: add types, lint rules, CI checks, or tests for every mechanically enforceable claim.
2. Run the project's test and lint suite and confirm the new checks fail on a violation and pass on clean code.
3. Delete all claims that restate code or types and all claims now covered by automated checks.
4. Shrink root instructions to only what automated checks cannot catch.

## 3. Run a blinded ablation eval

Before keeping any remaining instructions, skills, or docs, test whether they improve real output.

1. Pick 1 or 2 representative real tasks from the repo, each with an objective rubric and automated probe or stress tests.
2. Pre-register a prune rule before running any trial. Default rule: drop the larger text set unless its median score beats the smaller set by at least 2 points.
3. Prepare three clean commits or isolated worktrees that differ only in the agent-facing text under test:
	- `A`: full current instructions and skills
	- `B`: domain-only instructions
	- `C`: minimal root instructions only (zero skills and zero extra docs)
4. Run 3 fresh isolated replicates per condition (9 runs per task). Each replicate starts with a clean context and no memory of other runs.
5. Audit every replicate transcript for leaks. Record which instruction files and skills the agent actually opened versus files that only sat in the system prompt or went unread. Flag any cross-condition leak and re-run that replicate.
6. Grade blinded outputs only. Strip branch names, commit SHAs, condition labels, and agent notes so only the git diff and built artifacts remain. Score every replicate with automated probe tests and a separate judge model against the pre-registered rubric.

## 4. Report and cut

1. Show the scorecard across `A`, `B`, and `C` (per-replicate scores, medians, and probe pass rates).
2. List every doc, rule, and skill that was never opened across replicates.
3. Summarize where extra text helped and where it hurt, citing concrete diffs or test failures.
4. Apply the pre-registered prune rule and delete every doc, rule, or skill that fails it.
5. Convert any recurring failure mode found during the eval into a test, type, or lint check instead of adding new prose.
6. Re-run the repo's full check suite and report the byte reduction (before and after).
