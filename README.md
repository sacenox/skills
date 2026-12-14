# skills

How I work, written down for coding agents. Agent skills that follow the [Agent Skills](https://agentskills.io/specification) spec, built from my repos, tickets, and commit history.

| Skill | Use it when |
| --- | --- |
| [working-agreement](skills/working-agreement/SKILL.md) | Any task: decisions, design docs, working style, git, and personal software |
| [critic](skills/critic/SKILL.md) | Cross-family read-only second opinions via OpenCode Go DeepSeek V4.1 Flash (`critic` CLI) |
| [verification](skills/verification/SKILL.md) | Before calling anything done: the real binary, real provider, real window, and data isolation |
| [code](skills/code/SKILL.md) | Writing or reviewing code: less code, one concern per file, config first, no comments |
| [design](skills/design/SKILL.md) | Any UI: developer tools, TUIs, web apps, games, and how to propose a direction |
| [gamedev](skills/gamedev/SKILL.md) | Game development: Godot 4 + Blender pipeline, pure sim, and game verification |
| [prune-agent-docs](skills/prune-agent-docs/SKILL.md) | `/prune-agent-docs`: audit agent-facing docs and skills, turn enforceable rules into code and tests, and prune the rest with a blinded ablation eval |

## Install

Link the skills into `~/.agents/skills`, and point Claude Code's skills folder at it:

```sh
mkdir -p ~/.agents/skills ~/.claude ~/.local/bin
ln -s "$PWD"/skills/* ~/.agents/skills/
ln -s ~/.agents/skills ~/.claude/skills
npm --prefix skills/critic/scripts ci
ln -s "$PWD"/skills/critic/scripts/critic ~/.local/bin/critic
```

Edits apply live.

## From skills.sh

Skills I use from other authors, installed with the [skills](https://skills.sh) CLI:

| Skill | Source | Use it when |
| --- | --- | --- |
| agent-browser | [vercel-labs/agent-browser](https://github.com/vercel-labs/agent-browser) | Driving a real Chrome from the shell: open pages, click, fill forms, take screenshots |

```sh
npx skills add vercel-labs/agent-browser -g
```

Add a row and a line here when I start using another one.

## Maintain

Each skill is one `skills/<name>/SKILL.md`, with `name` equal to the folder name and a `description` that says when to use it. Keep a skill under 500 lines, and move detail into `references/`.

`scripts/check` validates the frontmatter, the length, the links, and the absence of em dashes. Run it before every commit.

When an agent gets something wrong twice, add the rule to the skill that owns it, with my words if I wrote any.
