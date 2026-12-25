---
name: audio-sampling
description: Decide when to synthesize, trigger one-shot samples, layer hybrid transients, granulate, or drive an SFZ multisampler for music, foley, and film audio. Use when building audio in Blood (`pkg/audio`), scoring video for Baku (`ba edit`) or `ffmpeg-skill`, diagnosing audio artifacts, or running objective Silent Critic audio QA.
---

# Audio sampling and production

Pick the simplest sound-generation method that holds timbral realism, rhythmic precision, and mix control. Never guess audio quality from code or prompts alone; verify every bounce with objective meters and artifact checks.

## 1. Choose synthesis vs sampling

Match the source method to what the sound must do (exact Blood `pkg/audio` APIs in [blood-audio-and-sfz.md](references/blood-audio-and-sfz.md)):

| Need | Method | Blood / local path | Why |
| --- | --- | --- | --- |
| Cohesive UI cues, electronic timbres, risers, drones, modal metal/wood/glass strikes | **Pure synthesis / physical modeling** | `pkg/audio/dsp/synth/*`, `pkg/audio/sfx/{synth,modal,foley,cinema_sfx,velvet}` | Parametric pitch/duration, shared instrument family across repeated UI cues, zero external WAV assets. |
| Organic single impacts, mechanical foley, short stings within `±3` to `5` semitones | **One-shot buffer sampler** | `pkg/audio/sfx/sampler` (`Track.sample`, `Track.sample_hit`) + `core/foley_sync` | Preserves real-world micro-transients; aligns acoustic onset (`onset_ns`) to the exact frame or beat. |
| Punchy drums, cinematic impacts, hardware foley needing both realism and tuning | **Hybrid transient + synthesized body** | `Rack.braun_kit`, `Rack.hardware_foley`, `Track.add_cinema_impact_with` | Grafts a short sampled acoustic attack (`5` to `40 ms`) onto a tunable synthesized modal, analog, or sub body. |
| Time-stretched pads, reverse swells, frozen resonances, texture beds | **Granular or phase-vocoder sampling** | `pkg/audio/sfx/grains` (`GrainScan`, `Track.grains`), `dsp/speech/vocoder` (TD-PSOLA, STFT) | Decouples read-head speed from pitch (`from_s -> to_s`), avoids loop seams and chipmunk formant shift. |
| Acoustic instruments spanning `> 1` octave, expressive velocity, rapid repeated hits | **Polyphonic SFZ multisampler** | `pkg/audio/sample/{sfz,voice}` (`SfzDef`, `SfzBank`, `SfzPlayer`) | Key zones stop formant collapse, velocity layers shift timbre, round-robins prevent machine-gunning, choke groups handle exclusions. |
| Unique spoken voice, complex real-world ambience, signature stings beyond local banks | **Cloud / AI audio generation** | External TTS / SFX generator | Covers complex semantic audio; inspect every returned clip before placing because generated risers and stings frequently mistime cuts or clip tails. |

## 2. Sampler design and non-obvious rules

- **Pitch-shift ceiling:** Repitch a single recorded sample by at most `±3` to `5` semitones. Beyond that range, formant and transient shifts betray the pitch stretch; switch to multisampling spaced every `3` to `4` semitones (`lokey`/`hikey`/`pitch_keycenter`) or TD-PSOLA / phase-vocoder shifting.
- **Stop the machine-gun effect:** Rotate `3` to `4` round-robin takes (`seq_length`/`seq_position` or `lorand`/`hirand`) on consecutive percussion hits, footsteps, or mechanical clicks. Never trigger one identical sample back-to-back on an audible grid.
- **Velocity layers over linear volume:** Real instruments change harmonic brightness with strike force. Map separate velocity zones with equal-power crossfades (`xf_velcurve = Power`, `xfin_lovel..xfout_hivel`) instead of scaling a fortissimo take down linearly. Use `8 ms` smoothed CC1 expression crossfades for sustained winds and strings.
- **Transient onset alignment:** Recorded foley carries silent lead-in before the physical strike. Measure true onset (`Buffer.onset_ns` or `measure_transient_offset_s` + `schedule_delay_ms`) and schedule the hit so the transient peak lands on the target cut or beat.
- **Choke groups and edge fades:** Bind mutually exclusive articulations (closed hi-hat choking open hi-hat, dampened strings) via `group` and `off_by` with `SfzOffMode.Fast` (`5 ms` linear fade) rather than hard-cutting samples. Apply `3 ms` raised-cosine edge fades on one-shots and equal-power loop crossfades (`LoopContinuous` / `LoopSustain`) on sustained loops.
- **Host-edge I/O split:** Parse SFZ text into `SfzDef`, reject path traversal (`rejected_paths == 0`), decode each deduplicated `sample_paths` WAV/FLAC once at the host boundary into `SfzBank`, and run pure zero-allocation DSP inside `SfzPlayer` or `Track`.
- **Gain floor and mono low end:** Calibrate subtle cues against mastering targets (`FoleyLevel`: `Hero 0.30`, `Accent 0.22`, `Tactile 0.16`, `Shimmer 0.12`, `Bed 0.08`). Cues below `0.08` vanish once mastered to `-16.5 LUFS`. Fold `< 120 Hz` energy to mono (`LR8` mono-bass) and keep continuous room air (`Score.room_air`) underneath dry edits so cuts never drop into dead digital silence.

## 3. Film scoring and spotting workflow

1. **Voiceover sets the clock:** Generate or lock voiceover and word timestamps first. Cut picture, captions, and sound effects to real speech rather than squeezing speech onto a music grid.
2. **Spot before generating:** Build a spotting table with stable cue IDs (`M01`, `S01`), timecodes, dramatic job, sync points, and *deliberate silence* (wall-to-wall music kills contrast). Leave `6` to `12` frame edit handles on stings and `1` to `2 s` pre/post-roll on music beds when picture still moves.
3. **Reuse one cue family:** Synthesize small interface actions from one coherent family and reuse one sound across repeated actions. Reserve generated or multisampled hero assets for focal story beats.
4. **Mix, duck, and deliver stems:** Level dialogue near `-16 LUFS`, park music beds `~3 dB` under voice, duck another `~2 dB` under speech and transitions, and keep SFX cues peaking `~2 dB` under voice. Bounce separate stems (`Score.bounce_stems` or `ba edit stem set`) and master to `-16` or `-14 LUFS` with `-1.5` to `-1.0 dBTP` true-peak ceiling. Inside Baku films use `ba edit`; outside Baku use `ffmpeg-skill`.

## 4. Silent Critic QA and artifact diagnosis

Agents lack ears; gate every bounce on objective measurements before handing off (metric definitions and symptom-to-fix table in [qa-and-artifacts.md](references/qa-and-artifacts.md)):

- **Run `QaReport`** (`analyze_qa` / `analyze_qa_loop`, or `ba edit inspect --audio --mix --meter`): verify BS.1770-4 integrated/momentary LUFS, 4x true peak (`dBTP`), LRA, crest factor, 8192-pt Welch FFT band balance, `< 120 Hz` `sub_side_db`, Pearson stereo correlation, DC offset, `click_count == 0`, `clipped_samples == 0`, and loop `seam_ok`.
- **Run `CriticReport`** (`analyze_critic`): inspect `sub_spread_db` (20-50 Hz per-bar dropout/swell), `bar_env_corr` (24-band bar-to-bar spectral correlation), `sharp_transients` (`> 15 dB` 1 ms jump over 10 ms), and `attack_loss_db` (first-20 ms transient loss after limiting).
- **Characterize before tweaking:** Match clicks, zipper noise, aliasing, DC offset, mono collapse, or smeared transients to their root cause in [qa-and-artifacts.md](references/qa-and-artifacts.md) and fix that single stage.
