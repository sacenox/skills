---
name: design
description: xonecas's visual, interaction, and product design preferences for desktop GUIs, TUIs, CLIs, web apps, and games.
---

# Design like xonecas

Function first, clear, and calm. Every element earns its place, whitespace gives content room to breathe, and one deliberate accent points at live state. Apply the full theme, font-customization, and pane controls to shipped apps, not quick spikes or single-purpose tools.

## Color and tokens

- Vary projects across neutral, warm (amber, ochre, rust), and cold (slate, ice, cobalt, teal) palettes, each with dark and light modes and a 5 to 7 step surface ramp. Light modes sit on subtly toned paper or stone surfaces, not pure `#fff`.
- Pair each palette with one deliberate accent strictly for signal (live state, selection, focus, match, or the single primary action), never decoration. Red is for danger only; diffs use muted tints.
- Prefer typography and whitespace over color.
- Name colors by role (`bg`, `surface`, `raised`, `fg`, `muted`, `faint`, `line`, `accent`, `accent-fg`, `danger`, `scrim`), keep themes as user-overridable data, and apply saved mode/theme/font settings before first paint so nothing flashes.

## Typography and density

- Preferred fonts: **Figtree** (`https://github.com/erikdkennedy/figtree`) for UI chrome and prose, and **JetBrains Mono** for code, diffs, terminal output, timestamps, hashes, and tabular numbers. Don't default a whole app to monospace unless it is terminal-themed.
- In shipped apps, make font family and base font size user-customizable (`15px` or `16px` body, `14px` secondary floor) so the UI scales cleanly.
- Use a few sizes and at most two weights; avoid all-caps labels and letter-spacing hacks. Keep prose lines under 80 to 100 characters.
- Give views real whitespace, zero duplicated data, and hide empty sections instead of showing placeholders. Compress repetitive detail into counts, rollups, or tables, and humanize numbers (`16.3k`, `2m 14s`, `$0.42`, `3 days ago`).

## Borders and visual AI tells to avoid

- Use `1px` `line` hairlines structurally, small radii (`0` to `4px`), no gradients, glass, or blur, and shadows only on truly floating elements.
- Avoid single-sided accent borders (`border-left` callouts), nested wireframe boxes, tinted boxes or pills around plain text, emoji/sparkles/icons-in-circles as chrome, eyebrow labels or subtitles repeating headings, centered heroes with two buttons, matching icon-title-blurb card grids, hover-lifting cards, glows, and purple/indigo/neon defaults.

## Interaction and layout

- Quiet means low visual noise, never invisible affordances (no hover-only `opacity: 0` reveals; pair shortcuts with discoverable UI).
- Fewest clicks ("The body should be the editor"). Keyboard first with fuzzy completion (`fzf` is the quality bar) and remappable, non-colliding bindings.
- Never stack overlays. In shipped apps, let sidebars collapse, splits resize by drag, and detail/diff/thread panes expand to full view.
- Background updates and autosave echoes must never steal focus, reset scroll, or overwrite active input.
- State changes are instant; motion only signals live work. Go native when a web UI gets slow under large data.

## Terminal output

- Write into the terminal's own scrollback: no alternate screen, no borders, no boxes.
- Repaint only a small live region and collapse repeated events into counted lines.
- Use explicit truecolor so the host palette does not leak in.

## Games

- "Asset limitation is the art direction." Bring static sprites alive with hops, squash, and tweens.
- Pixel art with nearest-neighbour scaling, or low-poly tabletop miniatures in a D&D register.
- Seeded, deterministic, shareable worlds; add mechanics only when play proves the need.

## Proposing a direction

- When exploring a new visual direction, make one local HTML contact sheet with numbered, genuinely distinct approaches (layout, palette temperature, interaction) built from the real product so I can pick or mix parts.
