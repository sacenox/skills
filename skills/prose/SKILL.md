---
name: prose
description: Write in xonecas's voice and to their standard. Use when you write or edit anything a person will read, including a README, a repo description, a design doc, AGENTS.md, a skill, a ticket, a resolution, a commit message, a PR description, a UI string, or a reply to the user, and when you review text for AI tells.
---

# Write like xonecas

Short, plain, and specific. State things as facts, get to the point, and stop. A tired engineer should understand the text on the first read.

## The voice

- **Lead with the point.** Put the answer, the decision, or the result in the first sentence.
- **State invariants as facts, one line each.** "Rats never runs a coding agent." "Sessions are append-only JSONL." "No loop limits."
- **Say what is out as plainly as what is in.** "No borders, no separators." A scope gets an "Out (now):" list.
- **Set the bar with a tool the reader knows.** "fzf is the quality bar." "Somewhere in between nvim and vscode." "Feels like Age of Empires, plays like a Civilization game."
- **Give numbers, names, and commands, not adjectives.** "38 s instead of 12 s", not "much slower".
- **Use "we" for the maintainers, "the user" for the person who uses the product, and "you" in instructions.**
- **Be honest about the state.** Write "Not verified:", "early", or "unverified" where it applies, and name what is left undone.
- **Credit plainly, and up front.** "Rats copies the idea behind claudeweaver." "Go there instead of using this app."
- **Keep humor dry and rare.** It belongs in a tagline, never in a technical section.

## Sentences

- Use the plain word: "use", not "utilize". "Help", not "facilitate". "Is", not "serves as".
- Name who does what. "The parser rejects the date", not "the date is rejected".
- Write instructions as commands. "Run `scripts/verify`." Never "should be run".
- Put the condition before the instruction. "To reset the board, delete `tickets/.lock`."
- Write one thought per sentence. Split a sentence when the reader would have to read it twice.
- Mix sentence lengths. A short sentence lands a point, and a longer one carries a fact with its condition.
- Keep the articles and the verbs. "The parser rejects a bad date and exits with code 2", not "bad date → exit 2".
- Call each thing by one name everywhere. Use the real symbol, file, flag, or command, in code font.
- Make "it", "this", and "they" point at one obvious thing. Repeat the noun when in doubt.
- Use periods and commas. No em dashes, no semicolons, and no slashes for "or".
- Use straight quotes, sentence-case headings, and no emoji outside a tagline.
- Make headings carry the point: "Pick the mode first", not "Modes".
- Use numbered lists for sequences and bullets for everything else.
- Indent code with tabs, and use real paths.

Before you finish, read the text once against [references/tells.md](references/tells.md), and cut every match.

## Pick one job per document

- A **tutorial** walks a newcomer to a working result, one visible step at a time.
- A **how-to** solves one problem for someone who already knows the basics. It contains steps only.
- A **reference** states facts for lookup, dry and complete, in the same shape as the thing it describes.
- An **explanation** says why, with the trade-offs and a view. This is the one place for opinion.

Don't mix them. Split the document and link the parts.

## Briefs and idea files

The user's own briefs follow one shape. Use it when you write a brief, an idea file, or a proposal:

1. The problems, as plain bullets: "These are the recurring issues:".
2. What has worked, as bullets.
3. Opinions from experience: "From experience I can say this:".
4. The ask, in one sentence.

An idea file for a new version lists the usability issues first, then the major changes, each one a bold one-line title followed by a short paragraph.

## Taglines and repo descriptions

Write one line, in the first person where it fits, often wry. These are the user's own:

- "A good idea 👾"
- "There are many personal assistants but this is mine."
- "I got tired of boxing timers with excessive advertising so I made one for myself."
- "A fast, transparent, config-first terminal coding agent written in Zig."

Write either a plain noun phrase that says what the thing is, or an origin story. Never a slogan.

## READMEs

Use this order, and drop any section that has nothing to say:

1. The title and a one or two sentence pitch.
2. A screenshot or demo GIF.
3. The credit, if the idea came from somewhere.
4. Install, with exact commands and the system packages it needs.
5. First steps, as a numbered list a new user follows once.
6. Keys or usage.
7. Configuration: the file path, then each key.
8. Development: build, verify, and layout.
9. The license, and how AI was used where it matters.

## Commit messages

Use Conventional Commits by default: `type: short present-tense summary`, or `type(scope): summary`, with standard types (`feat`, `fix`, `refactor`, `docs`, `test`, `chore`). If a ticket exists, put its id at the end in parentheses. Run `git log --oneline -20` before your first commit and follow the repo if it already uses another settled style.

```
feat: pause project on blocking ticket until user moves it on
fix(git): hide file list on the Git tile (1240)
```

Leave the body out, or write one short prose paragraph with the numbers that matter. Don't use bullets.

## Tickets, resolutions, and decisions

- A ticket title is a sentence that says what is wrong or what to make. The body is one to four sentences, then the constraints as bullets, then "Done is...".
- A resolution says what changed and where, how you checked it with real numbers, and what you did not check. It ends with the steps left for the user, with exact commands.
- A decision record in `docs/` has `Date`, `Context`, `Decision`, `Consequences`, and `References`. Each record covers one decision.

## Replies to the user

- Start with the result. No preamble, and no closing offer.
- Show a table, a diagram, or a screenshot instead of a long paragraph.
- Keep chat replies readable on a phone: use bold lines and blank lines instead of `###` headings or `---` rules, and never start a line with `#123` (write `PR #123` or `msg 123`).
- Say what failed, with the output. Never claim work you didn't do.
- Don't explain basics. The user is a senior engineer.

## UI strings

- Use sentence case and plain verbs. One word means one action through the whole flow.
- Don't use all-caps labels, an arrow after a label, or metadata joined with middle dots.
- An error says what happened and what to do next, and doesn't apologize.

## The user's own text

The user writes fast, often by voice, and leaves typos. Quote their words exactly. Don't edit a vision doc they wrote, and don't copy their typos into your own text.
