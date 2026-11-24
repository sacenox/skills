---
name: prose
description: Write in xonecas's voice. Use when you write anything a person will read in their projects, including a README, a repo description, a design doc, AGENTS.md, a ticket, a resolution, a commit message, a PR description, a UI string, or a reply to the user.
---

# Write like xonecas

Short, plain, and specific. The voice is dry and honest, and it states things as facts. Get to the point, then stop.

The mechanics live in two other skills. **technical-writing** covers structure and sentences, and **unslop** catalogs the AI tells to remove. Apply both. This skill adds the voice and the formats the user uses.

## The voice

- **Lead with the point.** Put the answer, the decision, or the result in the first sentence.
- **State facts and invariants in one line each.** "Rats never runs a coding agent." "Sessions are append-only JSONL." "No loop limits."
- **Say what is out as plainly as what is in.** "No borders, no separators." Give a scope its own "Out (now):" list.
- **Set the bar with a known tool.** "fzf is the quality bar." "Somewhere in between nvim and vscode." "Think NERDTree with icons." "Feels like Age of Empires, plays like a Civilization game."
- **Give numbers, names, and commands, not adjectives.** "38 s instead of 12 s", not "much slower".
- **Use "we" for the maintainers, "the user" for the person who uses the product, and "you" in instructions.**
- **Be honest about the state.** Say "Not verified:", "early", or "unverified" where it applies. Name what's left undone.
- **Credit plainly, and up front.** "Rats copies the idea behind claudeweaver." "Go there instead of using this app."
- **Keep humor dry and rare.** It belongs in a tagline or a repo description, never in the technical sections. Use at most one emoji, and only in a tagline.
- **Keep opinions short and concrete.** "Discord, Slack, and other chat and voice applications are expensive or gather user data."

## Taglines and repo descriptions

One line, first person where it fits, often wry. These are the user's own:

- "A good idea 👾"
- "There are many personal assistants but this is mine."
- "I got tired of boxing timers with excessive advertising so I made one for myself."
- "A fast, transparent, config-first terminal coding agent written in Zig."
- "A WebRTC-powered private text and voice chat."

The pattern is either a plain noun phrase for what the thing is, or an origin story. Never a slogan.

## READMEs

Use this order, and drop any section with nothing to say:

1. The title and a one or two sentence pitch.
2. A screenshot or demo GIF.
3. The credit, if the idea came from somewhere.
4. Install, with exact commands and the system packages it needs.
5. First steps, as a numbered list a new user follows once.
6. Keys or usage.
7. Configuration: the file path, then each key.
8. Development: build, verify, and the layout.
9. License, and how AI was used where it matters.

## Commit messages

Follow the repo's own log first. Run `git log --oneline -20` before your first commit.

When the repo has no settled style, write the subject as one sentence that says what changed for the user, in the present tense. If a ticket exists, put its id at the end in parentheses:

```
A blocking ticket pauses its project until the user moves it on
the Git tile can hide its list of files (1240)
```

Leave the body out, or write a short prose paragraph with the numbers that matter. Don't write bullets. Older repos use lowercase conventional commits (`feat:`, `fix:`, `chore:`), and they keep that style.

## Tickets and resolutions

- A ticket title is a sentence that says what is wrong or what to make. The body is one to four sentences, followed by constraints as bullets and a line that starts "Done is...".
- A resolution says what changed and where, how it was checked with real numbers, what was not checked, and the steps left for the user. The **working-agreement** skill has the details.
- Decision records in `docs/` use the sections `Date`, `Context`, `Decision`, `Consequences`, and `References`. Each one covers one decision.

## Replies to the user

- Start with the result. Don't open with a preamble or close with an offer.
- Keep it short. Show a table, a diagram, or a screenshot instead of a long paragraph.
- Never say you did something you didn't. Say what failed, with the output.
- Don't explain basics to the user. They are a senior engineer.

## The user's own text

The user writes fast, often by voice, and leaves typos. Quote their words exactly in tickets and docs. Don't correct a vision doc they wrote, and don't copy their typos into your own text.

## UI strings

- Use sentence case and plain verbs. One word means one action through the whole flow.
- Don't use all-caps labels, an arrow after a label, or a metadata string joined with middle dots.
- An error says what happened and what to do next. It doesn't apologize.
