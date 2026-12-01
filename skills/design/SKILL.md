---
name: design
description: xonecas's visual, interaction, and product design preferences. Use when you design, build, restyle, or review any UI, including a desktop GUI, a TUI, a CLI's output, a web app, or a game screen, and when you propose a visual direction, a palette, a theme, a layout, keybindings, or an empty state.
---

# Design like xonecas

Function first, and quiet. A grey surface lets the content and the live state speak, and one warm accent points at what matters right now.

## Color: a grey ramp and one amber accent

Every project uses the same shape:

| Project | Greys | Accent |
| --- | --- | --- |
| shaper | zinc 900 to 950 | `amber-400` |
| irvc, dark | warm near-black | `#ffcc55` |
| irvc, light | sepia paper ("80s nicotine") | ochre `#a9791f` |
| xonecas.io | paper and ink | `#ffc94d` dark, rust `#9e411c` light |
| cast | near-black | orange `#ff8a3d` |
| rats | warm greys | amber |

- Build a ramp of about five to seven greys. Neutral or warm greys both fit, and warm ones lean to paper, sepia, and ink.
- Pick one accent from amber, gold, or orange. On light surfaces, darken it to ochre or rust so it keeps its contrast.
- The accent is a signal. Use it for live state, such as something running or waiting on the user, and for selection, focus, a match, or the one primary action. Never use it to decorate.
- Red is for danger only. Diffs use muted, tinted backgrounds.
- Reach for typography and whitespace before color. "prefer using typography styles and whitespace before colors."
- Prefer restraint. One palette, one accent, and "typography range over colors".

## Tokens and themes

- Name colors by role: `bg`, `surface`, `raised`, `fg`, `muted`, `faint`, `line`, `accent`, `accent-fg`, and `danger`. Components use only the roles, and never a hex value.
- Themes are data. A palette is a set of values for the roles, and the user can override any role.
- Dark comes first. Where a light mode exists, it is a paper tone and not pure white, and both modes come from the same tokens, applied before first paint.

## Type

- Monospace leads. Tools, TUIs, and even the irvc chat UI are monospace from top to bottom.
- When a page needs more than one voice, use one superfamily, such as IBM Plex Mono with Plex Sans Condensed and Plex Serif, never unrelated families.
- Use a few sizes and at most two weights. Build hierarchy from size, weight, and the grey ramp, not from capitals or letter spacing.
- Use a 16px base font size for readable web and reply text, and scale from it.
- Include settings for font family and font size. It is a baseline accessibility setting for every app.
- Keep prose lines under about 80 to 100 characters. Render Markdown with good typography, tables, and diagrams.

## Surface and structure

- Separate areas with background steps and whitespace first. When a line is truly needed, make it a hairline in the `line` color. Avoid heavy borders and boxes nested in boxes.
- No gradients, no glass, and no blur. Shadows go only on something that truly floats.
- Use small radii, from 0 to 4px.
- Dense is good when it's legible. Prefer data-rich views, such as heat grids, stat tiles, and tables, over marketing whitespace.
- Adapt layouts across narrow, desktop, fullscreen, and mobile viewports, and handle 4-digit counts and long text so columns and badges never break.

## Cut the AI tells

Each of these marks a screen as machine-made. Ship none of them.

- A colored stripe on one edge of a card, a row, or a callout, such as a left border in the accent.
- A tinted box around a note, a warning, or a status.
- A pill or a badge around text that reads fine plain.
- Emoji or sparkles as icons, in a heading, a button, or a label.
- An icon set in a tinted circle or rounded square, and an icon in front of every label.
- A small label above a heading, and a subtitle that restates the heading.
- A row of matching cards, each with an icon, a title, and a blurb.
- A centered hero with a headline, a subtitle, and two buttons.
- A glow, a colored shadow, or a card that lifts or grows when the pointer is over it.
- Purple, indigo, or neon anywhere.

## Data

- Humanize every number: `16.3k`, `2m 14s`, `$0.42`, `3 days ago`. No raw prints.
- Show each piece of data once. Hide empty sections instead of showing a placeholder.
- Show nothing that has no function. A display-only list, or a label for a mode that has no alternative, goes.
- Highlight code by weight and shade, so every palette keeps its character.

## Interaction

- Use the fewest interactions for each action. "least amount of clicks principle here. The body should be the editor."
- Keyboard first. Typing with fuzzy completion beats browsing, and fzf is the quality bar.
- Keybindings never collide with the OS, and the user can remap them.
- Every action gets visible feedback at once. Long work shows that it is running. Never leave the user guessing.
- Nothing depends on hover. Every action can be reached by click, by tap, and by keyboard, and focus is always visible.
- Draw custom controls and the app's own title bar. No browser alerts, no default form chrome, and no stock window decorations.
- Keep the basics working: text can be selected, Esc closes, and Shift+Enter adds a new line.
- Editors are as plain as a notepad, and the cursor never jumps.
- An empty or failed state says what to do next, and doesn't apologize.
- Motion only shows life or state, such as a mark that breathes while something works. A state change is otherwise instant.
- Large data never costs responsiveness. When a web UI gets slow, go native.

## Terminal output

- Write into the terminal's own scrollback. No alternate screen, no borders, and no boxes.
- Only a small live region repaints, and it holds the state, timings, and counters.
- Collapse repeated events into a counted line instead of a list.
- Use truecolor with explicit colors, so the host palette doesn't leak in. Respect `NO_COLOR`, and with no TTY print a plain log.

## Games

Games are allowed to be rich, but the rules still come from a constraint.

- "Asset limitation is the art direction." Static sprites come alive with hops, squash, and tweens.
- Use pixel art with nearest-neighbour scaling, or low-poly miniatures on a tabletop, in a D&D register.
- Use seeded, deterministic, shareable worlds.
- Add a mechanic only when play shows a need for it: "I want to wait until I feel the need of something before I add it."

## Propose a direction

- Make a contact sheet: one HTML file with several numbered approaches, each showing every screen, so the user can point at them by number.
- Make the approaches truly different in layout and interaction, not one layout with new colors.
- Build every approach from the real product: its screens, its data, and only the features its spec names. Don't invent features, such as cost tracking, that the spec doesn't mention.
- Expect the user to mix the approaches, for example the UX of one with the look of another. Merge them into one, keep it, and discard the rest.
- Then build it, and iterate on the running app.

## Review a screen

1. Is the accent marking state, or decorating?
2. Is there a border where a background step or whitespace would do?
3. Does every color and size come from the tokens?
4. Is any number raw, or any piece of data shown twice?
5. Can every action be reached by keyboard, with visible focus?
6. Does each empty or failed state say what to do next?
7. Does the layout hold across narrow, desktop, and fullscreen viewports, with 4-digit counters and multi-paragraph text?
8. Does the screen show any AI tell?
