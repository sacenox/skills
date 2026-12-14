---
name: gamedev
description: xonecas's game development craft, Godot 4 + Blender pipeline, and game verification preferences. Use when starting, building, styling, modeling, or verifying games (especially Godot 4 + Blender projects).
---

# Make better games

Carry lessons forward as executable checks and scripts, not prose checklists. Keep project-specific Godot and Blender rules here rather than in general coding skills.

## Architecture and scope

- Start directly in the target engine (Godot 4 for 3D and desktop games) from commit 1. Do not prototype a full simulation in JS only to port and delete it.
- Keep core simulation pure (`RefCounted` in Godot with zero `Node`, `SceneTree`, render, or audio imports, enforced by a purity test) so deterministic replays and multi-seed balance sweeps run headless in seconds.
- Keep all gameplay UI inside the engine (`Control` and shared `.tres` `Theme`), never bolted-on web DOM chrome. Isolate dev tools in a toggleable in-engine drawer (`F3`) with a JSON `PLAYTEST_SNAPSHOT` dump, or behind a dev build tag verified absent from release builds.
- Prove and test core feel, hitboxes, aiming plane, movement, pathfinding, and fair telegraphs in graybox before building menus, intros, or bulk art, and pair art direction with a 2 to 3 option visual contact sheet.
- Keep genre references, concept art, and design specs in `docs/` inside the repo (never only in chat) so every session works from one source of truth, and make a clean git commit after each verified milestone.
- Keep `AGENTS.md`, `DESIGN.md`, and `export_presets.cfg` in sync in the same commit as any architectural pivot, and add `*.blend1`, generated web `.wasm`, and large reference images to `.gitignore` from commit 1.
- Vendor only engine-relevant skills per repo; never dump multi-engine skill packs.

## Blender to Godot pipeline

- Drive Blender headless from deterministic Python scripts (`blender --background --python ...`) with per-asset CLI target filtering, and convert Godot Y-up coordinates through one helper (`gpos(gx, gy, gz) -> (gx, -gz, gy)` with `export_yup=True`).
- Keep shared PBR textures once in `game/assets/textures/`. Never pack shared PNGs into every `.blend` and `.glb` under Godot's default `gltf/embedded_image_handling=1`, which duplicates every texture per model and bloats git. Remap material names to shared `.tres` materials via a Godot `EditorScenePostImport` script.
- When linking a roughness texture to Principled BSDF, multiply or remap it by the material's scalar `roughness` argument; linking an image socket directly discards `default_value`.
- Export named Blender `Empty` locators (`muzzle`, `light_*`, `vfx_*`, `pick_*`) and Godot collision suffixes (`-col`, `-colonly`, `-convcolonly`) instead of duplicating world-space `Vector3` coordinates in scripts or assembling articulated rigs from hardcoded primitive offsets.
- Render multi-angle headless Cycles (`CUDA`/`OPTIX`) turntable contact sheets directly from Blender and inspect `.glb` budgets, attributes, and sockets with `gltf-transform` before importing into Godot.

## Godot 4 pitfalls

- Use one `EditorScenePostImport` script to set `vertex_color_use_as_albedo = true` and `vertex_color_is_srgb = false` for linear glTF vertex colors, remap shared materials, and apply shadow/layer defaults once at `--import` time instead of patching materials at runtime.
- Always call `remove_child(n)` before `n.queue_free()` on same-frame rebuilds. Prefer scene-owned child `Timer` nodes over anonymous `create_timer` lambdas, and audit teardown symmetrically across restart, wipe, game over, and disconnect.
- Never mask mesh winding bugs with `CULL_DISABLED`; assert outward normals mathematically.
- Set `focus_mode = Control.FOCUS_NONE` on non-text buttons and sliders, guard hotkeys against `gui_get_focus_owner() is LineEdit`, set `MOUSE_FILTER_IGNORE` on passive HUD wrappers, and route 3D stage clicks through a dedicated hit layer scaled to the `SubViewport`.
- Use lightweight `.tscn` prefabs and shared `.tres` resources for articulated entities and themes instead of 100% imperative GDScript geometry/UI boilerplate, guarded by `check_godot_project.py`.
- In headless or sandboxed runs, point `XDG_CONFIG_HOME` and `XDG_CACHE_HOME` at a throwaway `/tmp` directory, pass real `.gd` paths (never bash process substitution `<(...)`), and never silence `godot --headless --import` errors with `|| true`.

## Verification (commit from Day 1)

- Maintain one fast `scripts/verify` gate: zero-comment check (including `art/` and shaders), `gdlint`, `check_godot_project.py`, `.glb` asset validation (`gltf-transform` or `uv run --with trimesh --with pygltflib`), `sox` WAV headroom and safe default `AudioServer` bus dB (`<= -9 dB`), zero primitive meshes (`BoxMesh`, `SphereMesh`, `TorusMesh`) in scene scripts once past graybox, clean `godot --headless --import`, headless `SceneTree` tests (explicit pass/fail counters, `await call(t) != true`, `quit(1 if failed > 0 else 0)`, never bare `assert()`), and a real-scene smoke boot grepping `SCRIPT ERROR|^ERROR:`.
- Keep engine-invariant tests (sim purity, spatial/physics seams, outward normals, save migration, coverage-gated rule fuzzing that fails if an event kind never fires) in a separate file from gameplay-feature tests so mechanic pivots never delete engine regressions.
- Add quantitative combat and physics feel tests covering point-blank and wall-hugging swept hits, height-matched colliders and aim plane, pathfinding and separation, i-frame rate limits, and telegraph dodgeability. Audit test code itself and ban unconditional fallback passes (like `assert(true)` when setup misses).
- Drive UI and 3D picking tests with real input (`Viewport.push_input()` or `agent-browser` clicks with no silent API fallbacks) across multiple target resolutions, asserting zero control/world-rect overlaps. Never test UI by calling `_unhandled_input()` directly.
- Never ship assertionless metric tests, synthetic flat fixtures that hide real-map failures, or smoke tests coupled to one hardcoded seed's win outcome. Run multi-seed real-world sweeps and assert that late-game tiers and mechanics are actually reached.
- Commit both static (`scripts/capture`) and motion (`scripts/capture_motion`) visual captures using silent offscreen Vulkan (`VK_ICD_FILENAMES=/usr/share/vulkan/icd.d/lvp_icd.json xvfb-run -a -s "-screen 0 1280x720x24" godot --display-driver x11 --rendering-driver vulkan`) producing full-window PNGs, an `.mp4` gameplay clip, and an annotated motion filmstrip, plus a Rec.709 luminance check (catching dark mud or white blowout) and a Blender turntable sheet (`scripts/render_sheet`). Always re-capture after fixes, open captured PNGs and `.mp4` clips with `read_file`, and write down concrete things checked or broken; stating "looks fine" is not a review.
- Gate persistence behind an env flag (e.g. `GAME_NO_PERSIST=1`) so automated runs never touch user saves or logs, and record real human playtests to `.local/telemetry.jsonl` to drive balance and bug fixes alongside blind cheap-model or combo stress playtests.
