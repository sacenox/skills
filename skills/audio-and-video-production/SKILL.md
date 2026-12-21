---
name: audio-and-video-production
description: End-to-end process for producing scored videos, animated shorts, stop-motion pieces, or motion demos using mastered audio, multi-anchor keyframes, AI video models (OpenRouter), optional coarse 3D blocking, and local ffmpeg finishing. Use when planning, generating, auditing, or assembling any audio/video project.
---

# Audio and Video Production

Build scored videos through constrained generation pipelines instead of raw text-to-video prompts or high-effort full 3D rendering. Lock timing, identity, and composition before spending video credits, test models cheaply, mix models by shot type, and finish locally in `ffmpeg`.

## Cost and Tool Guardrails

- Reserve paid video API credits (such as `OPENROUTER_API_KEY`) strictly for video generation. Use built-in/subscription image generation (`image-generator` / Nano Banana) for character sheets, style frames, and hero keyframes.
- Before making any paid video call, query live catalog pricing (`GET /api/v1/videos/models`), compute per-clip and full-runtime estimates (including a 1.5x to 2x reroll reserve), and confirm the budget with me.
- When a mastered soundtrack exists, disable model audio synthesis (`generate_audio: false` where supported) to cut video generation cost up to 50%.
- Save API response metadata and usage JSON beside every generated clip so spend is always auditable to the cent.

## Phase 0: Audio and Timing Spine

- Lock the soundtrack, tempo, and beat grid first so every edit lands on a musical bar or phrase boundary (for example, 120 BPM = 2.0 s per bar).
- Size shots to short native model durations (typically 4 s or 6 s) that avoid diffusion drift and align to integer bars.
- Store the shot list (`shot_plan.json` or equivalent) in the repo as the single source of truth for timestamps, durations, conditioning mode, visual references, and prompts.

## Phase 1: Reference Bible and Multi-Anchor Keyframes

Fix identity, style, geography, and framing in still images before generating any video.

1. **Build character and style references first:** Create turnaround sheets, wardrobe or age progressions, and a lighting/material north star so every shot pulls from the same puppet or character bible.
2. **Anchor every shot keyframe with multiple visual inputs:** Combine the style north star, character sheet, real subject/location photos, and (when helpful) a coarse framing reference rather than relying on text prompts alone.
3. **Use First-Last Frame (FLF) pairs for major state changes:** For reveals or big transitions (such as a door opening into bright light or a major pose/lighting shift), generate pixel-matched start and end keyframes.
4. **Audit a single storyboard contact sheet before animating:** Check all keyframes side-by-side and fix defects while they are still stills:
   - Material or style drift across cuts (water, skin, lighting, or lens feel shifting between adjacent shots).
   - Low-poly or placeholder leakage copied from rough 3D blocking frames.
   - Background geography or perspective mistakes (such as landmarks or bridges aligned wrong relative to shorelines).
   - Hard framing rules (such as rear-only or waist-down constraints).
   - Screen-direction continuity across cuts (flip a keyframe horizontally before animating if travel direction reverses across an edit).

## Phase 2: Coarse 3D Blocking (Only Where It Earns Its Keep)

- Do not sculpt detailed characters, hair/fur, textures, or huge environments in Blender when generative models can paint them.
- Use Blender only for fast timing animatics, rough graybox silhouettes, depth passes, or complex camera trajectories where layout would otherwise drift.
- Pick the lightest conditioning lever per shot:
  - Compact, focused shots: Image-to-Video (I2V) or First-Last Frame (FLF).
  - Complex camera orbits or multi-character choreography: coarse 3D blocking pass + visual references.
- Verify API input constraints before attempting Video-to-Video (V2V): OpenRouter accepts local base64 data URLs for `frame_images`, but requires public `https://` URLs for `video_url` in `input_references`. Check precedence rules before combining `frame_images` and `input_references`.

## Phase 3: Controlled 2-Shot Model Bake-Off

Never commit full runtime budget to one model blind.

1. Pick 2 contrasting shots from the approved keyframes: one delicate acting or strict-framing shot, and one kinetic tracking or multi-beat action shot.
2. Run 3 to 4 candidate models on those 2 shots and score every clip on observable checks:
   - **Frame-scrub stability:** Character markings, anatomy, textures, and landmarks hold steady from start to end without melting.
   - **Constraint and prompt obedience:** Watch for negative-prompt traps (writing "never show face" often fails when a model turns a character to stage interaction; fix with tighter pose-locking models or FLF anchors).
   - **Value:** Native resolution, cost per second, and queue latency.
3. **Mix models by shot type** instead of forcing one model across the whole film. Starting heuristics (re-verify as models evolve):
   - Delicate human/animal contact, strict initial-pose respect, and FLF transitions: `minimax/hailuo-3` (2K; min 5 s, trim in assembly; always strip its generated audio).
   - Expressive multi-beat animal/character acting and strong prompt following at low cost: `alibaba/wan-3.0` (720p/1080p, flexible durations).
   - Crisp wide kinetic landscape and lateral tracking: `google/veo-3.1-fast` (1080p, `generate_audio: false`).

## Phase 4: Batch Generation and Per-Shot QA

- Check each model's parameter quirks before launching a batch (duration enums, whether `generate_audio: false` is accepted, resolution limits).
- Generate independent shots in parallel and log usage/cost metadata alongside each `.mp4`.
- Watch every generated clip end-to-end before assembly. Reroll only shots that fail stability, framing rules, or story beats.

## Phase 5: Local Finishing, Cadence, and Mastering (`ffmpeg`)

- Strip all model-generated audio tracks (`-an`) and mux strictly against the mastered soundtrack.
- Normalize resolution, SAR, and frame rate per shot, trim to exact bar durations, and concatenate cleanly on beat boundaries.
- Use cadence as a free post-production lever: render both **native 24 fps** (premium cinematic feel) and **12 fps stepped "on twos"** (`fps=12,fps=24` with subtle grain for tactile stop-motion or punchy web sharing) so I can compare them.
- Apply fades, minimal title cards, and lightweight web-share encodes (`720p` H.264 `-movflags +faststart`) locally, remove temporary concat segments, and watch the full assembled master end-to-end to verify audio sync, cuts, and titles before reporting done.
