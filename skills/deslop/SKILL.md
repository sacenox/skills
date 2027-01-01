---
name: deslop
description: Identify and remove AI slop across code diffs, tests, READMEs, docs, GitHub issues, PR descriptions, UIs, artifacts, and agent skills or prompts. Use before pushing, opening a PR or issue, publishing docs or public pages, or whenever asked to deslop, tighten, or audit output for LLM bloat, factual drift, or generic AI defaults. Do not use to override a project's visual design system (use `design`) or rewrite prose in E-Prime (use `e-prime`).
---

# Deslop

Slop is superficially competent output that passes a quick glance while shifting cognitive, review, or maintenance cost onto the reader. It shows up as unnecessary code, defensive wrappers, hollow tests, inflated prose, stale stats, generic UI patina, and noisy PR or issue drafts.

Do not read all `references/*.md` upfront. Load only the reference file that matches the surface you are working on.

## Workflow

1. Scope the target and its rules. Identify the surfaces in scope (code/tests, prose/docs/GitHub, visuals/UI, or prompts/skills) and read the repository's own `CONTRIBUTING.md`, `AGENTS.md`, and PR or issue templates first. In third-party repositories, follow their rules over personal preferences.
2. Prefer fresh eyes for high-stakes passes. For upstream PRs, public releases, or large diffs, run the deslop pass in a fresh context (or on a second model) that did not write the draft.
3. Load only the matching reference guide from [Surface Guides](#surface-guides) and audit the actual diff, files, or rendered output.
4. Verify every factual claim against reality. Check versions, file sizes, test counts, benchmarks, file paths, commands, and screenshots against the live repo and build. Fix or delete anything unverified.
5. Cut before rewording. Delete redundant wrappers, filler paragraphs, draft metadata, and obvious narration first, then tighten what remains without changing intended behavior. If asked for an audit only, report concrete `file:line` findings without editing files.

## Quick Pattern Map

| Slop tell | What to do instead |
| :--- | :--- |
| Narration comments, redundant `try/catch`, `as any` casts, single-use wrappers | Delete them; handle real errors at boundaries and keep the smallest direct implementation |
| Silent fallbacks or workarounds for third-party bugs | Remove the workaround; fix the real owner or file a concise upstream issue |
| Tests that only assert "did not throw" or mock away the contract | Write a test that fails when the fix is reverted and exercises real behavior |
| Negative parallelism ("Not just X; it's Y"), em-dash sprawl, bold-lead bullet walls, hype buzzwords | Use plain paragraphs, direct verbs, short lists without bold lead-ins, and concrete facts |
| Pitch-only README with stale stats, badge walls, or giant symbol tables | Open with what it is in plain English, state status and limitations, verify live numbers, link `docs/` |
| Upstream issues with "Suggested Fix" / "Fork fix" noise, or PRs stuffed with SHAs and unrequested checks | Match the repo template (1 to 2 sentences per heading); give repro, cause, and verified evidence only |
| AI concept art posing as product screenshots, or dark-SaaS neon/glass/pill chrome | Lead with real captures inspected at high resolution; follow `design` for UI craft |
| Motivational prompt fluff ("think carefully", "verify twice") or bloated repo-summary skills | Replace with concrete constraints, "Never reach for X -> Use Y" rules, and runnable checks |

## Pre-Push and Pre-PR Gate

Run this pass over every changed file before pushing or opening a PR or issue:

- Diff stays strictly scoped to the task, with dead helpers, unused imports, and collateral refactors removed.
- Comments follow the repository's rule (zero comments in xonecas's own repos outside required shebangs or compiler directives).
- Every quoted version, count, size, path, and command matches the current build and repo.
- Prose has zero em dashes (U+2014), zero bold-lead bullet walls, zero contrast-rhetoric crutches, and zero hype buzzwords.
- Public docs include honest limitations or non-goals and lead with real screenshots, never concept art.
- Issue and PR bodies answer only what the repository's template asks, with draft metadata stripped.
- All local checks and tests pass after cleanup; report what was cut in a brief list without padding.

## Boundaries

Deslopping removes noise and dishonest polish, not substance. Do not strip real architectural rationale, edge-case handling at untrusted boundaries, or the user's own vision and design docs. Removing AI tells only reaches neutral; preserve the author's voice rather than sterilizing everything into flat boilerplate.

## Surface Guides

| Surface | Load when auditing or cleaning |
| :--- | :--- |
| [references/code-and-tests.md](references/code-and-tests.md) | Code diffs, abstractions, error handling, comments, dependencies, tests |
| [references/prose-docs-github.md](references/prose-docs-github.md) | READMEs, docs, PR descriptions, GitHub issues, skills, prompts, replies |
| [references/visuals-and-ui.md](references/visuals-and-ui.md) | Screenshots, games, web pages, SEO metadata, artifacts, UI layout |
