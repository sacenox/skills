---
name: design
description: xonecas's visual, interaction, atmosphere, and product design preferences across tools, spatial workspaces, showcase websites, and games
---

# Design like xonecas

Low noise, clear hierarchy, generous whitespace, and unmistakable contemporary craft. Restraint in chrome is never an excuse for a flat, dated, or lifeless interface. Keep information density calm while pushing the medium (crisp tonal depth, purposeful motion, spatial canvases, WebGL/Canvas, diegetic UI, or native rendering) where the project calls for it.

## Visual Direction and Materiality

- Favor grounded, tactile surfaces over sterile `#fff` light pages or generic blue-gray dark templates. Light modes sit on subtly toned paper, alabaster, or warm/cool stone; dark modes sit on deep charcoal, obsidian, or richly tinted dark surfaces with a 5 to 7 step surface ramp.
- Vary palettes and moods widely across projects (neutral, warm earth/ochre/rust, cool slate/ice/cobalt/teal, crisp high-contrast editorial). Do not repeat one template across unrelated apps.
- Pair each surface ramp with one deliberate accent strictly for signal (live state, selection, focus, active filter, or the single primary action), never scattered decoration. Red is for danger only; diffs use muted tints.
- Build hierarchy through scale, proportion, spacing, contrast, and subtle tonal elevation rather than heavy box borders or loud color fills.

## Match the Surface (Do Not Force Everything Into One Box)

Choose the visual and interaction register that fits what you are building:

### 1. Utility Tools, Editors, Chat, and TUIs

- Calm, focused chrome with crisp optical alignment, thin structural dividers where needed, and small radii (`2px` to `6px`).
- Keyboard first with fast fuzzy command completion (`fzf` is the quality bar) and remappable, non-colliding bindings.
- Shipped apps support dark and light modes, user-customizable font family and base size (`15px` or `16px` body, `14px` secondary floor), and theme tokens applied before first paint so nothing flashes.

### 2. Spatial Workbenches and Dashboards

- Dashboards are spatial workspaces, not flat static lists. Prefer an interactive canvas with floating or optionally tiled windows and panes per project or stream, where each window holds its own live context (tickets, PRs, logs, terminals, notes).
- Let sidebars collapse, splits resize by drag, windows snap into tile layouts or expand to full view, and navigation run through a fast command palette.
- Compress repetitive metadata into counts and clean status cues; never stack modals or bury real work under bloated KPI boxes.

### 3. Flagship Websites, Portfolios, and Creative Web

- Keep information density low and whitespace generous while pushing what the browser can do. A personal homepage or showcase should feel alive and contemporary, never like a static document.
- Use visible, high-craft interactive touches where they serve the mood: WebGL or Canvas shaders, expressive reveal transitions, tactile scroll and pointer responsiveness, real product captures, and playable inline previews.

### 4. Games and Interactive Art

- Commit to a distinct physical world and diegetic UI matched to the game's art direction instead of bolting generic web HUD chrome onto stylized visuals.
- Break up procedural repetition with variation in rotation, scale, weathering, and placement.

## Typography, Density, and Motion

- Name color tokens by role (`bg`, `surface`, `raised`, `fg`, `muted`, `faint`, `line`, `accent`, `accent-fg`, `danger`, `scrim`).
- UI and prose: geometric humanist sans in the style of **Figtree** (`https://github.com/erikdkennedy/figtree`). Code, diffs, hashes, timestamps, paths, and tabular numbers: **JetBrains Mono** or **IBM Plex Mono**. Do not default an entire app to monospace unless it is terminal-themed.
- Use a few sizes and at most two weights; avoid all-caps labels with wide letter-spacing hacks. Keep prose lines under 80 to 100 characters.
- Zero duplicated data, hide empty sections instead of showing placeholder boxes, and humanize numbers (`16.3k`, `2m 14s`, `$0.42`, `3 days ago`).
- Motion should feel responsive, tactile, and deliberate: crisp micro-interactions on state changes, and smooth, clearly visible reveals or spatial transitions (`250ms` to `600ms`) that never block interaction or feel sluggish. Always honor `prefers-reduced-motion: reduce`.

## Visual AI Tells to Always Avoid

These stay banned across every surface:

- Generic dark-SaaS patina: purple/indigo/neon defaults, glassmorphism blur cards, ambient glow boxes, and decorative rainbow gradients.
- Chrome clutter: single-sided accent borders (`border-left` callouts), nested wireframe boxes-inside-boxes, tinted pills around plain text, emoji/sparkle icons as chrome, eyebrow labels or subtitles repeating headings, centered heroes with two CTA buttons, matching icon-title-blurb card grids, and hover-lifting cards.
- Quiet means low visual noise, never invisible controls (no hover-only `opacity: 0` reveals; pair shortcuts with discoverable UI).
- Background updates and autosave echoes must never steal focus, reset scroll, or overwrite active input.

## Verification

- Always inspect rendered pixels at high resolution across desktop and mobile before calling visual work done. Check alignment, contrast, whitespace, and animation feel live in the browser or native window, never by code inspection alone.
- Go native when a web UI gets slow under large data.
