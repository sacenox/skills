---
name: agents-md
description: Create or initialize an AGENTS.md for one of xonecas's own projects using sacenox/dotfiles/.agents/AGENTS.md as the starting template.
---

# Create a project AGENTS.md

Use `.agents/AGENTS.md` from `sacenox/dotfiles` as the starting point whenever creating an `AGENTS.md` for one of xonecas's own projects. Do not apply this template to third-party repositories or upstream forks unless explicitly asked.

## 1. Fetch the template

Read the latest template from `sacenox/dotfiles` (`.agents/AGENTS.md`):

- Local checkout (if present on this device): `dotfiles/.agents/AGENTS.md` (for example `~/s/repos/dotfiles/.agents/AGENTS.md`).
- GitHub raw URL: `https://raw.githubusercontent.com/sacenox/dotfiles/main/.agents/AGENTS.md`
- GitHub CLI (works for private repos too): `gh api repos/sacenox/dotfiles/contents/.agents/AGENTS.md -H "Accept: application/vnd.github.raw"`

If none of these sources can be read, stop and report the blocker rather than guessing or reconstructing the template from memory.

## 2. Adapt it to the project

Start from the fetched template and tailor it to the repository:

- Replace the template heading with the project name and a short overview of what the project does, its layout, and how to build, run, and verify it.
- Keep the template's core working rules intact (source of truth, trust, prose, minimal code, structure, no comments, types and errors, verification, git, third-party repos, effort).
- Trim only parts that clearly do not apply to this project (such as verification surfaces the project does not have).
- Add project-specific commands, constraints, and key file paths grounded in the actual codebase.
- If an `AGENTS.md` already exists, merge the template in while preserving existing project-specific decisions.

## 3. Keep it concise

Keep the resulting `AGENTS.md` direct and factual. Put rationale and deeper design docs in `docs/` instead of bloating `AGENTS.md`.
