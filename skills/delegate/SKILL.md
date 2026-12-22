---
name: delegate
description: Offload multi-step, parallel, or review-loop execution to a disposable orchestrator session so the main session's context stays clean for design and decisions. Use for parallel fan-out, multi-task implementation plans, review-fix loops, or cross-harness runs. Do NOT use for single-file edits, quick fixes, or tight interactive exploration.
---

# Delegated orchestration

Keep this session clean for goals, design decisions, and conversation with the user. Push all orchestration noise (slicing, worker dispatch, retries, merge glue, review-fix loops, and external harness output) into a single disposable orchestrator session.

## Guard: when NOT to use

Do the work directly (or with one plain subagent) when:
- the task touches 1 to 2 files or finishes cleanly in a few tool calls;
- the work needs tight, turn-by-turn back-and-forth with the user;
- requirements are still vague (settle scope and design here first).

Only pay the extra hop when orchestration itself would pollute this session's context.

## Step 1: Pin the brief before handing off

Settle these before spawning the orchestrator (ask the user only for genuine product or architecture ambiguity):

- **Goal:** concrete outcome, not a vague verb.
- **Sources of truth:** exact paths to design docs, specs, or plans (never paraphrase what a file already states).
- **Done check:** exact command(s) or observable check that proves completion.
- **Boundaries:** off-limits files or areas, target branch, git baseline (`HEAD` SHA), and whether external harnesses are allowed for this run.

Write the brief to a file so the orchestrator and workers read requirements verbatim instead of playing a two-hop telephone game. Use an existing plan or task doc in the repo when one exists; otherwise write a scratch brief and pass its path.

If the orchestrator will fan out parallel writers into git worktrees, make sure the baseline state is committed first so every worktree branches from a clean commit.

## Step 2: Spawn ONE disposable orchestrator

Launch a single child session or subagent with:
1. The path to [orchestrator-contract.md](references/orchestrator-contract.md) (read and follow verbatim).
2. The path to the brief file.
3. The allowed worker surfaces for this run (native subagents, plus any external harnesses explicitly allowed).
4. Git baseline (`branch`, `HEAD` SHA) and repo rules (never push; never edit design docs unless the brief asks).

Wait passively for the orchestrator's return. Do **not** poll intermediate logs, read worker files, or micromanage steps from this session.

## Step 3: Receive the distilled outcome

When the orchestrator returns:
- Share the concise summary: status (`DONE` / `PARTIAL` / `BLOCKED`), commits and files touched, verification evidence, and independent review verdict.
- Surface only real decisions, blockers, or notable side-findings (`Noticed / Follow-ups`). Never paste raw worker transcripts here.
- If `BLOCKED` on a product or architecture decision, settle it with the user here, update the brief or design doc, and launch a fresh orchestrator with the ruling.
