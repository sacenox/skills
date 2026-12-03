---
name: design
description: xonecas's visual, interaction, and product design preferences. Use when you design, build, restyle, or review any UI, including a desktop GUI, a TUI, a CLI's output, a web app, or a game screen, and when you propose a visual direction, a palette, a theme, a layout, keybindings, or an empty state.
---

# Design like xonecas

Function first, clear, and calm. Every element earns its place, whitespace gives content room to breathe, and one deliberate accent points at live state.

## Color and palettes

Design in principle around six palette variants so projects stay varied instead of cloning one look: dark and light versions of a **neutral**, **warm**, and **cold** palette. Pick the temperature that fits the product, or let the user switch across them.

- Build a five to seven step surface ramp for each mode. Light modes sit on a subtly toned paper or stone surface rather than pure `#fff`.
- Pair each palette with one deliberate accent tuned for contrast on both dark and light surfaces. Neutral palettes, warm palettes (amber, ochre, rust), and cold palettes (slate, ice, cobalt, teal) all fit when chosen for the product.
- The accent is a signal. Use it for live state (running, waiting on the user), selection, focus, a match, or the single primary action. Never use it to decorate.
- Red is for danger only. Diffs use muted, tinted backgrounds.
- Reach for typography and whitespace before color. "prefer using typography styles and whitespace before colors."
- Verify contrast of muted and faint text on raised and selected surfaces across every light and dark variant.

## Tokens and pre-paint boot

- Name colors by role: `bg`, `surface`, `raised`, `fg`, `muted`, `faint`, `line`, `accent`, `accent-fg`, `danger`, and `scrim`. Components use only role tokens, never raw hex, `#000`, or `#fff` in scrims, shadows, or embedded iframes.
- Themes are data. A palette is a map of role values, and the user can override any role.
- Ship both dark and light modes from the same tokens. Apply saved mode, palette, font family, and font size synchronously before first paint (an inline `<head>` script on web, or native window background before show) so nothing flashes the wrong theme or size.

## Type

- Preferred fonts: **Figtree** (`https://github.com/erikdkennedy/figtree`) for UI chrome and prose, and **JetBrains Mono** for code, diffs, terminal output, timestamps, hashes, and tabular numbers.
- Never default an entire app to monospace unless the project explicitly calls for a terminal register.
- Font family and font size customization are baseline accessibility settings in every app, not optional extras.
- Set body text to `15px` or `16px` with a `14px` floor for secondary labels. Derive control heights, paddings, and row sizes from `--base-size` so changing font size scales the whole UI cleanly.
- Use a few sizes and at most two weights. Build hierarchy from size, weight, whitespace, and contrast, not all-caps or letter spacing.
- Keep prose lines under 80 to 100 characters. Render Markdown with clean typography, scrollable tables, and diagrams.

## Whitespace, density, and signal

- Whitespace is not optional. Give views real breathing room (`16px` to `24px` outer padding, `32px` to `36px` control and row heights, uniform heights across sibling controls, and clear gaps between groups).
- Every element must earn its place, with zero duplicated data. Never repeat adjacent reply quotes, constant paths, parent IDs on every row, or empty sidebars.
- Compress repetitive detail into intelligent displays (counts, rollups, heat grids, tables) while surfacing critical features up front. If a user has to dig for a good feature, it is the same as that feature not existing.
- Hide empty sections instead of showing a placeholder, and drop display-only labels for modes that have no alternative.
- Humanize every number: `16.3k`, `2m 14s`, `$0.42`, `3 days ago`. Highlight code by weight and shade so every palette keeps its character.

## Borders, surfaces, and AI tells

- Clean structural borders are good: use `1px` `line`-colored hairlines to separate scrolling panes and toolbars, and full `1px` borders on active inputs or drop zones.
- No gradients, no glass, and no blur. Use small radii (`0` to `4px`), and put shadows only on elements that truly float.
- Cut every AI tell from shipped UI:
	- Highlighted single-sided borders (such as a `border-left` or `inset` accent stripe on a card, row, or callout).
	- Wireframe-like boxes nested inside boxes where whitespace or a background step separates the groups.
	- Tinted boxes around notes, warnings, or statuses, and pills or badges around text that reads fine plain.
	- Emoji or sparkles as icons, icons in tinted circles or squares, or an icon in front of every label.
	- A small label above a heading, a subtitle that restates the heading, a centered hero with two buttons, or a row of matching icon-title-blurb cards.
	- Glows, colored shadows, cards that lift or grow on hover, or purple, indigo, and neon defaults.

## Panels, overlays, and resilient layouts

- Never stack overlays (no popover inside popover, no modal on top of a drawer). Rework the existing overlay to fit new requirements, or prefer inline expansion and a single docked pane.
- Use screen space intelligently with user controls: every sidebar collapses, every split boundary between panes resizes by drag (persisted within safe bounds), and detail, thread, diff, or board panes support expanding to full view.
- Route `Escape` strictly to the topmost open layer and consume the event so it never closes a pane or cancels a run behind it. Block portal click-through to underlying items, and always restore focus to the opener on close.
- Put `min-width: 0` on flex and grid children. Bound dynamic lists, dropdowns, and tall content blocks with `max-height` and scroll, keep filterable pickers at a fixed height so anchors never jump as results narrow, and wrap wide tables and code blocks in horizontal scroll containers.
- Verify layouts across narrow (`390px`), split (`760px`), desktop (`1440px`), `20px` font size, and stress data (40+ items, 5+ column tables, 4-digit counts, tall multi-block posts).

## Interaction and live state

- Quiet means low visual noise, never invisible affordances. Never hide actions behind `opacity: 0` hover-only reveals, explain why disabled actions are unavailable, and pair every keyboard shortcut with a discoverable UI entry point.
- Use the fewest interactions for each action. "least amount of clicks principle here. The body should be the editor."
- Keyboard first. Typing with fuzzy completion beats browsing, and `fzf` is the quality bar. Keybindings never collide with the OS and can be remapped.
- Background updates, poll timers, and autosave echoes must never steal focus, reset scroll, or overwrite active editor input. Never bind bare single-letter shortcuts where typing can occur.
- Every action gives immediate feedback, and long work shows progress. Empty and failed states say what to do next and never apologize.
- Draw custom controls and chrome where appropriate (no browser `alert` dialogs). Keep basics working: selectable text, `Escape` closes, `Shift+Enter` adds a newline, opened documents start at the top, and switched chat streams land reliably at the bottom.
- Motion only signals live state (such as a breathing mark while work runs). State changes are otherwise instant. When a web UI gets slow under large data, go native.

## Terminal output

- Write into the terminal's own scrollback. No alternate screen, no borders, and no boxes.
- Only a small live region repaints, holding state, timings, and counters. Collapse repeated events into a counted line instead of a list.
- Use truecolor with explicit colors so the host palette does not leak in. Respect `NO_COLOR`, and print a plain log without a TTY.

## Games

Games can be rich, with rules grounded in constraint.

- "Asset limitation is the art direction." Static sprites come alive with hops, squash, and tweens.
- Use pixel art with nearest-neighbour scaling, or low-poly miniatures on a tabletop, in a D&D register.
- Use seeded, deterministic, shareable worlds, and add a mechanic only when play proves the need: "I want to wait until I feel the need of something before I add it."

## Propose a direction

- Make a contact sheet: one local HTML file with numbered approaches covering every screen so the user can pick by number.
- Make approaches truly different in layout, palette temperature, and interaction, not one layout recolored.
- Build every approach from the real product and its spec. Expect the user to mix parts across approaches, merge the pick, discard the rest, and iterate on the running app.

## Review a screen

1. Does the palette fit the project across dark and light modes, with contrast verified on raised and selected surfaces?
2. Are font family and font size user-customizable, and does the layout hold at `20px` font size and `390px` width?
3. Does every element earn its place with real whitespace and zero duplicated data?
4. Are useful features discoverable without hovering or guessing hidden shortcuts?
5. Can panels and sidebars collapse, resize, or expand to full view, with zero stacked overlays and clean `Escape` and focus return?
6. Do background updates leave active editor text, focus, and scroll untouched?
7. Is every color token-driven, with zero AI-tell borders or decorative chrome?
