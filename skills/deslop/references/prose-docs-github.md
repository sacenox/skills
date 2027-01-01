# Prose, Docs, GitHub, and Prompts

Plain, direct engineering prose beats polished marketing copy. Readers scan for structural LLM habits, not just buzzwords.

## Prose and Structural Tells

Cut or rewrite these patterns on sight:

- Negative parallelism and contrast crutches ("It's not just X; it's Y", "Traditional tools do X; this flips the stack to Y").
- Bold-lead bullet walls (`- **Concept Label:** multi-clause pitch`). Use short paragraphs, `###` headings, or plain bullets without bold prefixes.
- Em-dash sprawl (U+2014). Use periods, commas, or parentheses, and keep em dashes at zero in skills and repo docs.
- Rule-of-three padding (stacking three adjectives or three balanced clauses by habit) and significance inflation ("pivotal", "testament to", "game-changer").
- Throat-clearing openers ("In today's fast-paced...", "Let's dive in"), hedging ("it is worth noting", "some argue"), rhetorical transition questions, sentences that repeat their heading, and parentheticals carrying a second full sentence.
- Hype and AI-default lexicon: `artisanal`, `handcrafted`, `snappy`, `seamless`, `pillars`, `high-impact`, `verbatim`, `flagship`, `comprehensive`, `blazing-fast`, `production-ready`, `revolutionary`, `cutting-edge`, `next-gen`, `delve`, `tapestry`, `beacon`, `navigate`, `landscape`, `unlock`.

## READMEs and Project Docs

- Open with what the project is, what language or target it uses, and what it does in plain English before any philosophy.
- Keep `README.md` short (around 150 lines or less for most repos). Move deep API lists, symbol matrices, and shipped changelog history into `docs/` or `CHANGELOG.md`.
- Include an honest `Status & Limitations` or `Non-Goals` section stating maturity, platform ceilings, and what the project deliberately omits.
- Cut low-signal badge walls (`shields.io` rows stating static trivia or empty community hubs). Keep at most 1 or 2 factual badges, or none.
- Verify every quoted version, file size, test count, and benchmark against the current build. Pair any benchmark number with exact hardware, environment, and a repro command.
- Keep one home per fact so numbers and rules do not drift across files.

## GitHub Issues and PR Descriptions

- Read `CONTRIBUTING.md` and `.github/pull_request_template.md` first and follow every heading and length rule (often 1 to 2 sentences per section).
- Strip draft-only noise from PR bodies: base and head SHAs, local branch names, changed-file lists, diff line counts, horizontal rules, and unrequested evidence ("dogfooded daily", lint counts when not asked).
- In upstream bug reports, include only environment, repro steps, observed vs expected behavior, and concise root cause or code refs. Never add "Suggested Fix" or "Fork fix" sections or tell maintainers how to fix their repo; if referencing a fork or commit, link it once without narrating the patch.
- State verification results plainly, including OS, exact test counts, and any pre-existing unrelated failures without wordy excuses.

## Skills, Prompts, and Assistant Replies

- Strip motivational prompt fluff ("think carefully", "verify twice", "write clean modular code"). It wastes thinking tokens without improving accuracy.
- Keep skills concise and procedural: sharp "Never reach for X -> Use Y" tables, exact commands, and verifiable gates instead of generic repo essays.
- In replies, answer directly without flattery, hand-waving, repeating what the user already stated, or tacking on unsolicited follow-up offers.

## Before and After

| Before | After |
| :--- | :--- |
| Traditional 3D engines hide state inside editors; Gota flips the stack so every subsystem lives in plain, deterministic, inspectable Blood code. | Gota keeps scenes, state, and UI in plain Blood code so they can be diffed and tested without a GUI editor. |
| `- **Offline device:** If you start a thread targeting an offline device, it queues automatically.` | If the target device is offline, the thread waits and starts when it comes back. |
| Includes `## Suggested Fix` and `## Fork Fix` bullets repeating a linked commit on an upstream issue. | Links the commit once under observed cause and lets maintainers read the code. |
| PR body lists base SHA, head SHA, 3 changed files, `+66/-17`, `mise lint (0 warnings)`, and "dogfooded daily". | Answers the 4 template headings in 1 to 2 direct sentences each with the failing-before-fix test and exact `mise test` result. |
