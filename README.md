# skills

How I work, written down for coding agents. Agent skills that follow the [Agent Skills](https://agentskills.io/specification) spec, built from my repos, tickets, and commit history.

Each folder in [skills](skills) is one skill. The `description` at the top of its `SKILL.md` says when to use it.

## Install

Link the skills into `~/.agents/skills`, and into `~/.claude/skills` for Claude Code:

```sh
mkdir -p ~/.agents/skills ~/.claude/skills
ln -sfn "$PWD"/skills/* ~/.agents/skills/
ln -sfn "$PWD"/skills/* ~/.claude/skills/
```

Edits apply live. Run it again after adding a skill.

The global rules live in my [dotfiles](https://github.com/sacenox/dotfiles).

## Other authors

Skills from other authors come from the [skills](https://skills.sh) CLI or each project's published skill payload:

```sh
npx skills add <owner>/<repo> -g
npx ffmpeg-skill --claude --codex
```

Installed alongside this repo:

- `ffmpeg-skill` from [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill)
- `blood` from [anomalyco/blood](https://github.com/anomalyco/blood) (`skills/blood`)
- `baku` and `baku-blood-hotload` from [anomalyco/baku](https://github.com/anomalyco/baku) (`.opencode/skills/`)

## Maintain

Each skill is one `skills/<name>/SKILL.md`, with `name` equal to the folder name and a `description` that says when to use it. Keep a skill under 500 lines, and move detail into `references/`.

`scripts/check` validates the frontmatter, the length, the links, and the absence of em dashes. Run it before every commit.

When an agent gets something wrong twice, add the rule to the skill that owns it, with my words if I wrote any.
