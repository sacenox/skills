# Plan contract and video QA rubric

## Minimal `plan.json` contract

Preflight every multi-shot plan before generating video: confirm positive finite `duration_seconds`, unique reference IDs, contiguous shot windows `[start, end]` covering `0` to `duration_seconds` without gaps or overlaps, sequential shot IDs, and every shot referencing only declared IDs.

```json
{
  "duration_seconds": 12,
  "references": [
    {"id": "Image1", "role": "identity", "inherit": ["face", "wardrobe"], "do_not_inherit": ["pose", "background"]},
    {"id": "Image2", "role": "storyboard", "inherit": ["framing", "order", "staging"], "do_not_inherit": ["timestamps"]}
  ],
  "shots": [
    {
      "id": 1,
      "start": 0,
      "end": 3,
      "action": "approach the door",
      "camera": "wide exterior, slow push",
      "audio": "footsteps on gravel",
      "entry_state": "outside, envelope in right hand",
      "exit_state": "at threshold, envelope in right hand",
      "references": ["Image1", "Image2"]
    },
    {
      "id": 2,
      "start": 3,
      "end": 6,
      "action": "open the door and step inside",
      "camera": "medium threshold, screen-left to screen-right",
      "audio": "latch click, door creak",
      "entry_state": "at threshold, envelope in right hand",
      "exit_state": "inside hallway, envelope in right hand",
      "references": ["Image1", "Image2"]
    }
  ]
}
```

Use `"audio": "silent"` when the brief calls for silence.

## `run-manifest.json` fields

Record one entry per generation run and derived post-process pass:

- `run_id`, `date`, `model`, `provider`
- `duration_seconds`, `aspect_ratio`, `resolution`, `seed`
- `inputs`: list of `{id, path, sha256, role}`
- `task_id`, `raw_output_path`, `raw_output_sha256`, `cost_usd`
- `derived_edits`: list of `{output_path, source_sha256, operation, time_offset_s}`

## Seven-dimension video QA rubric

Inspect the rendered video (and contact-sheet frames), never only prompt text or a single poster. Score each applicable dimension:

- `2`: passes the brief.
- `1`: mostly works with a visible flaw.
- `0`: fails the requested behavior.
- `N/A`: brief excludes this dimension.

| Dimension | Observable check |
| --- | --- |
| **Shot sequence** | Every required beat lands once, in order, within its planned share of runtime. |
| **Identity and product lock** | Face, wardrobe, geometry, colors, and logos remain stable across cuts. |
| **State handoff** | Props, hands, positions, doors, lighting, and weather change only via visible or plausible actions. |
| **Motion and physics** | Main action finishes cleanly; limbs and objects never teleport, merge, or change count. |
| **Spatial continuity** | Camera cuts preserve persistent set layout, subject side of thresholds, hinge/handle placement, and travel direction. |
| **Audio** | Dialogue, ambience, and SFX align with visible action; lip sync holds when requested. |
| **Output hygiene** | Duration, aspect ratio, resolution, framing, subtitles, and absence of watermarks or stray text match the brief. |

For every `0` or `1`, write four fields in `qa.md`:

1. Exact timestamp (`mm:ss.ff`).
2. Frame or visual observation.
3. Likely controlling input (reference image, storyboard panel, shot prompt, or post-process step).
4. One bounded repair to test under the same model and settings.
