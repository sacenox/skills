# skills

How I work, written down for coding agents. Agent skills that follow the [Agent Skills](https://agentskills.io/specification) spec, built from my repos, tickets, and commit history.

| Skill | Use it when |
| --- | --- |
| [working-agreement](skills/working-agreement/SKILL.md) | Any task: source of truth, git, third-party repos, and personal software |
| [verification](skills/verification/SKILL.md) | Before calling anything done: the real binary, real provider, real window, and data isolation |
| [code](skills/code/SKILL.md) | Writing or reviewing code: less code, one concern per file, no comments, types and errors |
| [design](skills/design/SKILL.md) | Any UI: developer tools, TUIs, CLIs, web apps, and visual or interaction craft |
| [sharpen](skills/sharpen/SKILL.md) | Deepening a rough prompt and learning the domain vocabulary behind it before acting |
| [delegate](skills/delegate/SKILL.md) | Offloading multi-step, parallel, or review-loop work to a disposable orchestrator to protect the main session's context |
| [audio-and-video-production](skills/audio-and-video-production/SKILL.md) | Producing scored videos, animated shorts, stop-motion pieces, or motion demos with mastered audio, multi-anchor keyframes, AI video models, optional 3D blocking, and ffmpeg |

## Install

Link the skills into `~/.agents/skills`:

```sh
mkdir -p ~/.agents/skills
ln -s "$PWD"/skills/* ~/.agents/skills/
```

Link the global rules in [.agents/AGENTS.md](.agents/AGENTS.md) for Claude Code and opencode:

```sh
ln -s "$PWD/.agents/AGENTS.md" ~/.claude/CLAUDE.md
ln -s "$PWD/.agents/AGENTS.md" ~/.config/opencode/AGENTS.md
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
