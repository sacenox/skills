---
name: video-production
description: Plan, direct, generate, render, animate, and review multi-shot videos, 3D/VFX shots, motion graphics, and image-to-video pipelines. Use when choosing between Baku/Blood 3D rendering, OpenRouter video generation, agy keyframes, or ffmpeg-skill finishing, or when designing storyboards, reference sheets, scene transitions, shot lists, or video QA reviews.
---

# Video production

Treat video work as a traceable pipeline with explicit motion grammar, deterministic 3D/VFX execution where possible, and pixel-level QA. Never call an unrun prompt, unrendered script, or unchecked storyboard a finished video.

## 1. Pick the rendering track

Choose the right tool per shot before authoring assets:

- **3D, VFX, physics, product heroes, optical cameras, volumetric lighting:** Author in **Blood** (`use baku;`) and execute via **Baku** (`ba run`, skill `baku` + `baku-blood-hotload` + `blood`). Gives deterministic geometry, GPU Cycles with OIDN, MPM snow / APIC-FLIP fluid / smoke / cloth / rigid sims, exact spatial queries, warm-session delta edits, and atomic rollback.
- **Generative live-action, stylized plates, concept/character stills, image-to-video:** Generate identity sheets, keyframes, and storyboard grids via **`agy`**, then render clips via **OpenRouter** video models.
- **Hybrid shots:** Block exact camera framing, hero geometry, or lighting in **Baku** (`--views`, exact lens/DoF), then feed those deterministic renders as layout references into `agy` or OpenRouter, or composite plates in finishing.
- **Assembly, contact sheets, audio mastering, and delivery:**
  - Inside a **Baku** production: use **`ba edit`** (`conform`, `build`, `sheet`, `stem set`, `master --lufs -16 --true-peak -1.5`, `inspect`, `verify`).
  - Outside Baku (raw footage, generative clips, captions, reframing, silence removal, platform exports): use **`ffmpeg-skill`**, offloading heavy NVENC encoding to `homepc`.

## 2. Production state machine

Track every multi-shot project in one folder through five states:

`planned` -> `assets-ready` -> `submitted` -> `generated` -> `reviewed`

Write only the artifacts the chosen route needs (schemas in [qa-and-plan.md](references/qa-and-plan.md)):

- `brief.md`: story or subject, viewer, duration, aspect ratio, look, must-have beats, audio, budget, and open questions.
- `reference-map.md`: stable asset IDs (`Image1`, `Image2`, ...), source paths, what each asset controls (`inherit`), and what it must not control (`do-not-inherit`).
- `plan.json`: total duration, reference IDs, and ordered shots with `start`, `end`, one visible action, framing, `entry_state`, `exit_state`, and `audio`.
- `storyboard.png` (or Baku `--views` / `s.beats` contact sheet): visual plan verified against `plan.json` before spending paid video generation or full-quality sequence renders.
- `run-manifest.json`: model or engine version, date, duration, aspect ratio, resolution, seed, input hashes, task or session ID, raw output path, and every derived edit with source hash and time offset. Never store secrets.
- `qa.md`: per-dimension rubric scores, failure timestamps, controlling input, and bounded repair plan.

Before any paid video API call (such as OpenRouter), check live `pricing_skus`, present model, resolution, duration, audio, clip count, and USD total, and wait for approval. Keep raw generated or rendered outputs untouched; log every post-process pass as a derived artifact.

## 3. 3D and VFX workflow (Baku and Blood)

Use the fast, measurement-driven loop when authoring 3D or VFX shots in Baku:

1. **4-step warm loop:** Author `.blood` (`use baku;`) -> render fast preview or `--views four_angles --rulers` sheet -> inspect pixels, `s.lint()`, and spatial metrics -> apply surgical delta `.blood` edits against `--session NAME` (zero full-scene reload, persistent GPU worker, atomic rollback on compile or runtime error).
2. **Wait with `job.wait`:** Launch sequence renders in the background and wait once with `job.wait`; never sleep-poll status in a loop.
3. **Place by measurement, not typed coordinates:** Measure object bounds, frame cameras with `camera.fit` and `camera.project` (project mesh parts, not armature bounds), and check intersections with `spatial.clearance` and `scene.overlaps` before rendering.
4. **Separate look from place:** Build scenes from orthogonal generic blocks (object lights + key/fill balance, surface layers, local atmosphere), never monolithic mood presets. Give new look dials an identity default (`0`) and leave emissive and accent story props ungraded.
5. **Light the action, not the room:** Place a pale practical key where the story happens and save colored light for walls so prop contrast holds. Drive color mood through lights (warm practical against cool low fill), never a frame-wide grade that lifts black levels and crushes chroma. Call `.hide_from_camera()` on area and rim lights crossing the frame.
6. **Legibility, samples, and stepping:** Judge in-world text and UI at strip size (`~7px` cap height minimum; `~10px` where `5/S`, `8/B`, or `1/I` carries meaning). Fix sample counts and animation stepping (`frame_step` on 2s or 3s) up front; cure noise with cleaner lighting or less haze instead of blindly raising samples.
7. **Snapshot and diff:** Run `snapshot.save` before risky edits; verify visual and geometric deltas via `ba image diff` (2D perceptual heatmap) and `spatial.visual_diff` (3D BVH diff), and confirm unchanged shots preserve identical outputs.

## 4. Generative video and reference authority

Pick the lightest control structure that enforces the brief:

- **Single continuous shot:** timed action beat sheet plus camera and audio plan.
- **Multi-shot exact sequence:** `plan.json` plus a numbered storyboard grid or per-shot keyframes.
- **Identity or product lock:** master character or product reference sheet paired with an explicit `inherit / do-not-inherit` map.
- **Longer than one clip:** prefer native extension when exposed; otherwise hand off via the prior clip or extracted last frame and inspect the join.

### Reference-authority separation

Assign every reference image a non-overlapping role so inputs never fight:

- **Identity reference (`Image1`):** controls face, wardrobe, product geometry, colors, and logos. State explicitly: do not copy poses, framing, or backgrounds from this sheet.
- **Storyboard or layout reference (`Image2`):** controls panel order, framing, locations, actions, and staging.

### Two-stage storyboard-grid-to-video protocol

1. **Generate one contact sheet first** (via `agy` or an image model): specify a single-page grid, exact aspect ratio, panel count, and drawing style. Lock runtime arithmetic in both header and footer at `1.5` to `3` seconds per panel (`8 shots x 1.5s = 12 seconds`).
2. **Write every panel as active motion:** pair a shot size with an action already underway (never a static portrait, or the output plays as a slideshow).
3. **Exclude baked artifacts:** explicitly ban timestamps, subtitles, watermarks, and extra characters (`No timestamps` stops timecodes from rendering as artwork).
4. **Inspect before video spend:** compare every rendered panel against `plan.json` entry and exit states. A panel putting a subject on the wrong side of a doorway overrides a correct text prompt.
5. **Drive video generation with hard sequence rules:** name `Image1` and `Image2` with their authority split, then state short rules: follow panels `1` to `N` in order, one shot per panel, target seconds per shot, zero skipped or invented beats, consistent lighting and set, no subtitles or watermarks.

## 5. Continuity and motion doctrine

### Generative cut continuity

Match outgoing `exit_state` to incoming `entry_state` at every cut in `plan.json`. Across thresholds or prop interactions, lock subject side, camera side (180-degree line), prop contact point, and direction of travel or swing.

### The Vector Law (programmatic motion and editorial cuts)

How Scene A exits dictates how Scene B enters. Author a seam ledger before building timelines (exact parameters and named moves in [motion-catalog.md](references/motion-catalog.md)):

1. **Axis:** `X` stays `X`, `Y` stays `Y`, `Z` stays `Z`. Never trade axes across a cut.
2. **Direction and Z scale-sign:** never mirror across a cut. On `Z`, match the sign of `d(scale)/dt`: forward push grows on both sides (`1 -> 1.2`, then `0.75 -> 1`); backward pull shrinks on both sides (`1 -> 0.8`, then `1.25 -> 1`). Never answer a receding exit with a grow-from-small entrance.
3. **Speed:** match exit final velocity to entry initial velocity via mirrored eases (`power4.in` into `power4.out` over matched distance and duration, entering at least 50% along the notional path).
4. **Phase:** cut mid-motion on both sides. Settling to rest before a cut or starting from rest after one creates a dead beat.

### The Current, carriers, and performance

- **The Current:** pick one dominant travel direction (default leftward) for ordinary beats. Reserve upward (elevation/reveal), Z-forward (zoom-through deeper), Z-backward (inverse-zoom payoff), and scale-burst for semantic beats. Never ping-pong consecutive cuts without a visible cause (click, impact, bounce) or chapter break.
- **Carriers and causal motion:** hand a concrete visual carrier across the cut at matched position and velocity instead of crossfading. Ignite reactions on the exact causing frame; scale rebound speed to implied mass.
- **Ban idle wobble:** never fill holds with idle breathing, floating, drifting, or glow-pulsing loops. Give every phase between entry and exit an active route: *staged reveals*, *camera with intent*, *sequenced UI life*, *animated sequences*, or *cursor-led action*.
- **Stillness before climax:** place a `0.3` to `0.75s` pause between a major action and its payoff.
- **Seam render hygiene:** paint an opaque root stage background behind transitions whose summed opacity dips below `1` (white-flash guard). Swap zoom-through texts on one frame at peak blur so two texts never overlap.
- **Audio sets the clock:** time scenes to real voiceover timestamps; any audio re-timing re-opens adjacent seams for re-verification.

## 6. Inspection, QA, and targeted repair

Verify real rendered pixels after every visual change:

- **Inspect pixels:** view rendered contact sheets (`ba edit sheet`, `s.beats`, or `ffmpeg-skill` `look.py --tiles 3x2`) directly. Never report a pass from prompt text, lint output, or exit codes alone.
- **Score with the rubric:** grade all seven dimensions in [qa-and-plan.md](references/qa-and-plan.md) (`2` pass, `1` visible flaw, `0` fail).
- **Repair narrowly:** for every `0` or `1`, record exact timestamp, observable flaw, controlling input, and one bounded fix. Edit only that delta script, reference image, storyboard panel, or shot prompt, then retest under identical model and settings.
