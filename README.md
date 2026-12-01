# skills

How I work, written down for coding agents. Agent skills that follow the [Agent Skills](https://agentskills.io/specification) spec, built from my repos, tickets, and commit history.

| Skill | Use it when |
| --- | --- |
| [working-agreement](skills/working-agreement/SKILL.md) | Any task: scope, decisions, blocking, live data, credentials, reporting, git |
| [verification](skills/verification/SKILL.md) | Before calling anything done: the real binary, the real provider, a real window |
| [code](skills/code/SKILL.md) | Writing or reviewing code: less code, one concern per file, config first, no comments |
| [design](skills/design/SKILL.md) | Any UI: developer tools, TUIs, web apps, games, and how to propose a direction |
| [prose](skills/prose/SKILL.md) | Anything a person reads: the voice, the sentence rules, the tells to cut, and the formats for READMEs, commits, tickets, and replies |
| [linux-computer-use](skills/linux-computer-use/SKILL.md) | Driving a real desktop window on KDE Wayland or XFCE X11: keys, clicks, screenshots, kitty, sound |
| [cast](skills/cast/SKILL.md) | `/cast <prompt>`: plan the prompt as a workflow, review it in a local page, run it with subagents |
| [openrouter](skills/openrouter/SKILL.md) | Images, image edits, and one-shot prompts to other model families through OpenRouter |

## Install

Link the skills into `~/.agents/skills`, and point Claude Code's skills folder at it:

```sh
mkdir -p ~/.agents/skills ~/.claude
ln -s "$PWD"/skills/* ~/.agents/skills/
ln -s ~/.agents/skills ~/.claude/skills
```

Edits apply live. `prose` replaces `technical-writing` and `unslop`, so remove those from `~/.agents/skills` first.

## From skills.sh

Skills I use from other authors, installed with the [skills](https://skills.sh) CLI:

| Skill | Source | Use it when |
| --- | --- | --- |
| agent-browser | [vercel-labs/agent-browser](https://github.com/vercel-labs/agent-browser) | Driving a real Chrome from the shell: open pages, click, fill forms, take screenshots |
| claudeweaver | [statico/claudeweaver](https://github.com/statico/claudeweaver) | A local kanban board over Markdown tickets, with a dev overlay that turns a Shift-click on the running app into a ticket |
| effect-client-wrapper | [RhysSullivan/skills](https://github.com/RhysSullivan/skills) | Wrapping a Promise-based SDK client, such as Stripe or Resend, in an Effect service with tagged errors and tracing spans |
| how-to-earn-a-billion-dollars | [RhysSullivan/skills](https://github.com/RhysSullivan/skills) | Generating or judging startup ideas with Paul Graham's framework: growth rate times how long the growth lasts |
| no-ui-flash | [RhysSullivan/skills](https://github.com/RhysSullivan/skills) | A web app paints the wrong UI before client data resolves, such as a skeleton before a login redirect or a light theme before dark |
| write-better-error-messages | [RhysSullivan/skills](https://github.com/RhysSullivan/skills) | Writing or reviewing error messages: what happened, what was not affected, and what to do next |

```sh
npx skills add vercel-labs/agent-browser -g
npx skills add statico/claudeweaver -g
npx skills add RhysSullivan/skills -g --skill effect-client-wrapper how-to-earn-a-billion-dollars no-ui-flash write-better-error-messages
```

Add a row and a line here when I start using another one.

## Maintain

Each skill is one `skills/<name>/SKILL.md`, with `name` equal to the folder name and a `description` that says when to use it. Keep a skill under 500 lines, and move detail into `references/`.

`scripts/check` validates the frontmatter, the length, the links, and the absence of em dashes. Run it before every commit.

When an agent gets something wrong twice, add the rule to the skill that owns it, with my words if I wrote any.
