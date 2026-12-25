# Motion and transition catalog

Parameters and craft rules distilled for velocity-matched transitions and in-scene choreography. Apply alongside the Vector Law and The Current in `SKILL.md`.

## Named techniques

| Technique | Scope | Axis | Use for |
| --- | --- | --- | --- |
| **Zoom-Through** | Within-scene text swap | `Z` push (growing) | Pushing deeper into the same thought (headlines, short phrases) |
| **Inverse Zoom-Through** | Arrival or payoff beat | `Z` pull (shrinking) | Landing a payoff line, major reveal, or held end-state |
| **Cut the Curve** | Between scenes (default) | `X` or `Y` | Ordinary scene boundaries riding the film's current |
| **Waterfall Cut** | Text-to-text seam | `X` per-word | Word-level handoff between kinetic typography beats |
| **Rack-Focus Blur-Cut** | Same-surface state swap | `X`, `Y`, or `Z` | Rare visible flourish (at most once per ~8s; never default) |
| **Waterfall Entry** | In-scene arrival (no seam) | `Y` from below | Title cards, segment openers, list intros |
| **Nudge Curve** | In-scene group slide (no seam) | `X` or `Y` | Repositioning a composed group to make room |

Limit inter-scene transitions to 2 or 3 repeated types per film (defaulting to Cut the Curve). Shared-element morphs do not consume that budget.

## Z scale-sign and blur rules

Match `d(scale)/dt` sign across the cut and inside the incoming scene's first `~0.5s`:

| Z vector | Exit scale | Swap state | Entry scale | Variant |
| --- | --- | --- | --- | --- |
| Push (forward) | `1 -> 1.2` | hard swap at peak blur | `0.75 -> 1` | Zoom-Through |
| Pull (backward) | `1 -> 0.8` | hard swap at peak blur | `1.25 -> 1` | Inverse Zoom-Through |

Size-scaled blur (apply to the wrapper, never children, and never combine blur and opacity inside one tween on a single element):

- **Text-scale subjects:** `10px` peak blur (`20px` smears letterforms into a glitch).
- **Full-frame surfaces:** `18` to `20px` peak blur (lighter blur reads as a render hiccup).
- Match peak blur and opacity identically on both sides of the swap frame. Keep outgoing opacity on its own linear tween (`1 -> 0.15` over `~0.2s` with `power3.in` scale; incoming enters `0.15 -> 1` over `~0.5s` with `expo.out`).

## Cut the Curve mechanics

- **Partial travel:** move `~12%` of frame width (`~230px` at 1920px), never full off-screen slides.
- **Mirrored eases:** exit `power4.in` (`0.2` to `0.4s`), entry `power4.out` (entry duration at least equal to exit). Align the cut on the exact frame grid (`n / fps`).
- **Early fade trick:** finish exit opacity across the first `25%` to `30%` of travel (`0.18` to `0.3s`), timing the last fading element to die right at the cut; ignite entry around `0.35` opacity mid-path.
- **Opaque stage ground:** paint the root stage container with an opaque background so the summed-opacity `< 1` window never flashes white.

## Waterfall Cut vs Waterfall Entry

Do not mix seam rules with arrival rules:

- **Waterfall Cut (seam, `X` axis):** words peel out on `0.34s power4.in` with `0.022s` reading-order stagger and `0.18s` early fade; incoming words ignite at `0.35` opacity on `0.3s power4.out` with shrinking gaps (`0.05s x 0.84` decay per word).
- **Waterfall Entry (in-scene arrival, `Y` axis from below):** binary `0 -> 1` visibility at start (never fade), `power4.out` or `expo.out` (never `.inOut`), overlapping by `1` to `2` frames rather than queuing. Scale travel by visual weight:
  - Anchor/heavy elements: `60` to `80px`, `0.16` to `0.20s`, `0` to `2f` gap.
  - Normal words: `40` to `50px`, `0.13` to `0.16s`, `1f` overlap.
  - Light words/punctuation: `30` to `48px`, `0.10` to `0.13s`, `1` to `2f` overlap.

## Rack-Focus Blur-Cut

Unlike other cuts, outgoing stays fully opaque until the swap frame; soft `power2.in` / `power2.out` optics with subtle `~1.06` lens-breathing scale hide a hard cut at peak blur (`8` to `12px`, max `18px`). Wrap `<video>` elements before blurring.

## Nudge Curve (three-phase group slide)

Avoid single `.inOut` eases, which smack into a stop. Chain three phases on one axis:

1. **Ramp-in (`power3.in`):** `~10%` distance over `~20%` time (registers motion without jolt).
2. **Burst (`linear`):** `~65%` distance over `~18%` time (purposeful speed; reveal new content during this window).
3. **Tail (`power4.out`):** `~25%` distance over `~62%` time (tail duration at least `3x` ramp-in time; extend time, not distance, if it still smacks).

## Timing intents and bans

- Single element entry: at most `~800ms`; build longer arcs through stagger, not slow eases.
- Total stagger: at most `500ms`; tighten per-item delay past 8 elements.
- Standard exit duration: `~75%` of entry (Cut the Curve inverts this to longer entry).
- Ban `bounce.out`, `elastic.out`, and unique ease/duration pairs per sibling element. Entry overshoot `back.out(1.4-1.7)` works when restrained.
- Enforce zero-overlap on hard seams: hide incoming clips until the exact cut frame (`start == cut_time`) so no pre-cut ghost frame leaks.
