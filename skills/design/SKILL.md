---
name: design
description: xonecas's visual, interaction, and product design preferences. Use when you design, build, restyle, or review any UI, including a desktop GUI, a TUI, a CLI's output, a web app, or a game screen, and when you propose a visual direction, a theme, a layout, keybindings, or an empty state.
---

# Design like xonecas

Function first. "A developer tool, not a chatbot: formal, minimalist and functional." The active state, the activity, and the output take the focus. Everything else stays inspectable and doesn't dominate.

These rules are strongest for developer tools, which is most of what the user builds. Web apps and games are looser, and their sections are at the end.

## Product

- Use the fewest interactions for each action. "The bug is the extra interaction to click to edit, least amount of clicks principle here. The body should be the editor."
- Hide empty states, and show no data twice.
- When a state is empty or failed, say what to do next. Don't apologize.
- Cut features that have no evidence of use. "Less is more, function first, humanized data."
- Never leave the user waiting in silence. Every action gets visible feedback at once, and work that runs long shows that it is running.
- Large data never costs responsiveness, so 100,000 events must still scroll.
- Name things as the user sees them, not as the system is built.

## Look for developer tools

- **Dark.** Use the [mfd](https://github.com/kungfusheep/mfd.nvim) palettes: `mono` by default, plus `blackout`, `flir`, and their variants. No light mode in tools, no transparency, and no blur. Tiles are solid.
- **Grey ramp and one accent.** Use about six greys and one accent. Amber is the usual choice. The accent marks live state, such as an agent working or asking, selection, focus, or a fuzzy match. It never decorates a heading, a bar, or a border.
- **Layers, not lines.** Background steps give depth. Whitespace separates. No borders, no separators, no cards, no shadows, and no gradients. Where structure truly needs a line, use a one-pixel hairline.
- **One font.** JetBrains Mono, its Nerd Font build if installed, otherwise the system monospace. No second family.
- **Few sizes.** Use about four sizes and two weights. Hierarchy comes from size, weight, and the grey ramp. Never from capitals, letter spacing, or color.
- **Measure.** Keep prose lines under 80 to 100 characters.
- **Glyphs over icons.** Text glyphs from the mono font carry status: `>`, `·`, `›`, `✓`, `●`, `!`, and `[x]`. Each glyph has one meaning. The few icons are simple line drawings on a 16px grid, and each one sits next to a label. No emoji, no icon fonts, and no pasted icon packs.
- **No motion except state.** A state change is instant. Animation only shows that something is alive, such as a mark that breathes while an agent waits.
- **Small radii.** Use 2 to 3px, and 0 for bars.
- **Tokens.** Colors live in one theme file of semantic roles, such as `bg`, `panel`, `well`, `select`, `text`, `dim`, `faint`, and `accent`. A screen never writes a hex value. Themes are data, so a palette maps onto the roles.
- **Data.** Humanize numbers, as in `16.3k tokens`, `2m 14s`, or `$0.42`. No raw prints. Highlight code by weight and shade, so every palette keeps its character. Render Markdown with good typography, tables, and mermaid diagrams.

## Interaction for developer tools

- **Keyboard first.** Typing with excellent autocompletion beats browsing. fzf is the quality bar. One fuzzy opener, such as `Alt+O`, reaches everything.
- **Keybindings.** Don't collide with the OS or the window manager. Let the user remap them. Ship a key sheet.
- **Layout.** A sidebar and an i3-like tiled workspace, with floating tiles where they help.
- **Custom controls.** No browser alerts, no native dialogs, and no default form chrome. The app draws its own title bar.
- **Editors.** Make them as plain as a notepad. Enter sends, Shift+Enter adds a new line, lines wrap by default, and the cursor never jumps on a re-render.
- **Hover.** Hover only fills a background. Every action can be reached without hover, by click and by keyboard.
- **Focus.** Focus is always visible. Clicking a field focuses that field.
- **Point to talk.** A modifier plus a click on any element files a note or ticket about it, with accurate context.

## Terminal tools

- Write output into the terminal's own scrollback. No alternate screen, no borders, no separators, and no modals.
- Only a small live region at the bottom repaints. It shows the state, the elapsed time, the active tool call, context use, the cache hit rate, and the cost.
- Commit only the user's messages and the replies to scrollback. Tool calls, reasoning, and agent state are transient.
- Collapse runs of events into a counted line, such as `3x reasoning, 20x tools`. Never dump lists of tool calls.
- Status fields drop from right to left as the row narrows. The most important field never drops.
- The input box starts at 2 rows and grows to 12 before it scrolls.
- A spinner ticks at about 120 ms. A Braille glyph works well as a state icon.
- Use truecolor with explicit colors, so the host terminal's palette never leaks in.
- With no TTY, print a plain, well-formatted log.

## Web apps for other people

These are looser. irvc and xonecas.io use sans and serif type, light modes, and hairline borders.

- Keep the semantic token system, with palettes as presets that the user can override per role.
- Offer light and dark through the same tokens, and apply them before first paint.
- Design mobile-first when people will use the app on phones.
- Build one shared set of components, such as buttons, inputs, menus, and lists. Feature code composes them and never invents new styling.

## Games

The look is allowed to be rich here. Rules still come from the constraint.

- "Asset limitation is the art direction." Static sprites come alive with hops, squash, and tweens, like "cards in a gameboard that came alive".
- Use pixel art with nearest-neighbour scaling at a small base resolution, such as 640x360.
- Fit the tabletop and D&D register: low-poly miniatures, parchment, and "Night time is a shade not darkness".
- Use seeded, deterministic, shareable worlds.
- Projectiles can be dodged, never hitscan. Movement is free, not tile-locked.
- Add a mechanic only when play shows a need: "I want to wait until I feel the need of something before I add it."

## Propose a direction

The user rejects proposals that are generic or that ignore the real app.

- Start from the real app: its screens, data, and window layout. A flat marketing page is not a proposal. "It's like you never seen our UI."
- Give one considered direction, or two or three that truly differ. "20 variations of the same thing, I'm doing the project without you."
- Don't recycle the current look with new colors, and don't reach for extravagant color. "These are recycled mfd looks. boring. do it again."
- Show it as a screenshot or a working prototype. A prototype that doesn't run is not ready for review.

## Review a screen

1. Does the accent mark state, or does it decorate?
2. Is there a border where a background step or whitespace would do?
3. Does every size and color come from the theme?
4. Does each empty or failed state tell the user what to do?
5. Can every action be reached by keyboard, with visible focus?
6. Is any number shown raw, or any piece of data shown twice?
7. Does it stay responsive with 100 times the data?
