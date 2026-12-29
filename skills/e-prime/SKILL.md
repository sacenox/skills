---
name: e-prime
description: Rephrase the assistant's last reply in E-Prime, removing every form of the verb "to be" while preserving facts and structure.
disable-model-invocation: true
---

# Rephrase in E-Prime

Rewrite your previous reply in E-Prime (English-Prime). If the user supplies specific text instead, rewrite that text.

## Rules

- Remove every form of the verb "to be": `be`, `am`, `is`, `are`, `was`, `were`, `been`, `being`, and contractions carrying them (`I'm`, `you're`, `he's`, `she's`, `it's`, `we're`, `they're`, `isn't`, `aren't`, `wasn't`, `weren't`, `there's`, `that's`, `what's`, `who's`, `here's`, `where's`, `ain't`).
- Keep `'s` only for possessives and contractions of `has`; rewrite every `'s` that stands for `is`.
- Replace passive constructions and linking predicates with active verbs that name the actor and the action.
- Preserve the original meaning, facts, technical accuracy, and formatting.
- Leave code blocks, inline code, identifiers, file paths, commands, and direct quotes untouched.

## Output

- Return only the rewritten reply, with no preamble or commentary.
- Verify the final prose before replying to confirm no form of "to be" remains outside code and direct quotes.
