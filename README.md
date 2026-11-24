# skills

How I work, written down for coding agents. Agent skills that follow the [Agent Skills](https://agentskills.io/specification) spec, built from my repos, tickets, and commit history.

| Skill | Use it when |
| --- | --- |
| [working-agreement](skills/working-agreement/SKILL.md) | Any task: scope, decisions, blocking, live data, credentials, reporting, git |
| [verification](skills/verification/SKILL.md) | Before calling anything done: the real binary, the real provider, a real window |
| [code](skills/code/SKILL.md) | Writing or reviewing code: less code, one concern per file, config first, no comments |
| [design](skills/design/SKILL.md) | Any UI: developer tools, TUIs, web apps, games, and how to propose a direction |
| [prose](skills/prose/SKILL.md) | Anything a person reads: READMEs, docs, tickets, commits, replies, UI strings |
| [technical-writing](skills/technical-writing/SKILL.md) | The sentence and structure rules that prose builds on |
| [unslop](skills/unslop/SKILL.md) | The catalog of AI tells to cut from any text |
| [new-project](skills/new-project/SKILL.md) | Bootstrapping a repo: vision doc, AGENTS.md, decision records, verify scripts |
| [coding-agents](skills/coding-agents/SKILL.md) | Building agent loops, providers, tools, sessions, and their front ends |

## Install

Link the skills into Claude Code, and into `~/.agents/skills` for other agents:

```sh
mkdir -p ~/.claude/skills ~/.agents/skills
ln -s "$PWD"/skills/* ~/.claude/skills/
ln -s "$PWD"/skills/* ~/.agents/skills/
```

Edits apply live. `ln` refuses a skill that already exists, such as `technical-writing` and `unslop`, so remove the old copy first.

## Maintain

Each skill is one `skills/<name>/SKILL.md`, with `name` equal to the folder name and a `description` that says when to use it. Keep a skill under 500 lines, and move detail into `references/`.

`scripts/check` validates the frontmatter, the length, the links, and the absence of em dashes. Run it before every commit.

When an agent gets something wrong twice, add the rule to the skill that owns it, with my words if I wrote any.
