# Visuals, UI, Artifacts, and Public Pages

Visual slop is caught in seconds. Inspect rendered pixels directly before calling visual work done.

## Truthful Media and Inspection

- Lead READMEs, release notes, and public pages with real screenshots or captures from the running app or game. Never lead with AI concept art or offline mockups; keep concept plates in `docs/concepts/` or a collapsed `<details>` block.
- Inspect every generated screenshot or render at high resolution before asking for review. Check figure-ground contrast, text legibility, alpha edges, clipping, and optical alignment of text, margins, and padding.
- Never claim a visual change passed based on code inspection or build success alone.

## UI and Artifact Patina

Defer full visual system rules (palettes, tokens, fonts, layout, interaction) to the `design` skill. When deslopping an existing UI, web page, or interactive artifact, cut:

- Generic dark-SaaS defaults: purple, indigo, or neon glow gradients, glassmorphism blur cards, glowing top edges, and single-sided accent bars (`border-left` callouts).
- Chrome clutter: pill badges around plain text, emoji or sparkle icons as chrome, eyebrow labels or subtitles that repeat the heading, matching icon-title-blurb card grids, and hover-lifting cards.
- Dashboard verbosity: long explanatory paragraphs, duplicated KPIs, placeholder empty states, and status text walls. Compress repetitive detail into counts, rollups, or compact tables.

## Games and Procedural Art

- Avoid visual sameness across projects (repeating one dark-stone or red-white-black default palette).
- Break up obvious procedural repetition (for example, identical decals stamped at the same rotation and scale across a floor) with variation in rotation, mirroring, scale, and placement.
- Match HUD typography and framing to the world style instead of bolting generic web chrome onto stylized art.

## Public Web Craft and Authentic SEO

When shipping a public web page or open-source repo, fix the missing craft signals that make projects look auto-generated:

- Ship a descriptive `<title>`, `<meta name="description">`, `<link rel="canonical">`, OpenGraph and Twitter Card tags backed by a real capture (`og.jpg`), `favicon.svg` and `favicon.ico`, `<noscript>` fallback, and `robots.txt`.
- Build social preview cards (`1280x640`) around real product or gameplay captures and plain typography instead of dark-slate pill templates.
- Ship an explicit `LICENSE` file and crisp, factual repository metadata (description, homepage, topics) with zero hype words.
