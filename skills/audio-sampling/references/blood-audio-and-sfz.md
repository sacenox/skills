# Blood `pkg/audio` and SFZ quick reference

Pure-Blood zero-allocation audio stack (`anomalyco/blood/pkg/audio`, paired with `pkg/flac` and `pkg/timeline`).

## Stack layers

| Layer | Package | Owns |
| --- | --- | --- |
| 1 | `pkg/audio` (`core/`, `dsp/`, `sample/`, `verify/`) | Buffers, polyphase Blackman-sinc resampling, WAV I/O, oscillators, ZDF filters, convolution, SFZ parser/player, LUFS/FFT/critic QA |
| 2 | `pkg/audio/sfx` | Pure-buffer procedural SFX, modal strikes, one-shot sampler, granular scan, calibrated `FoleyLevel` cues (zero `Fs`) |
| 3 | `pkg/audio/score` | Declarative `Score` DSL, `Rack` presets, stem and seamless-loop bounces |
| 4 | Baku `ba edit` / `ffmpeg-skill` | Video conform, contact sheets, multi-stem ducking, mastering, platform delivery |

## Sampling and synthesis primitives

- **SFZ multisampler (`pkg/audio/sample/{sfz,voice}.blood`):**
  - `SfzDef`: parses `<control>`, `<global>`, `<master>`, `<group>`, `<region>` cascading inheritance, `#define`, MIDI note names (`c4 = 60`), normalized relative `sample_paths` (strict path-traversal rejection via `rejected_paths`).
  - `SfzRegion`: `lokey`/`hikey`/`pitch_keycenter`/`tune`/`pitch_keytrack`, `lovel`/`hivel`/`amp_veltrack`, `xf_velcurve`/`xf_cccurve` (`Power` vs `Gain`), `xfin_*`/`xfout_*`, `seq_length`/`seq_position` & `lorand`/`hirand` round-robins, `loop_mode` (`NoLoop`, `OneShot`, `LoopContinuous`, `LoopSustain`) + `loop_start`/`loop_end`/`loop_crossfade`, DAHDSR (`ampeg_delay..release`), `cutoff`/`resonance` (`CytomicSvf`), `group`/`off_by`/`off_mode` (`Fast` 5 ms / `Normal`).
  - `SfzBank.new(def, samples)` -> `SfzPlayer` (64 default / 256 max voices, quietest-releasing / oldest-voice stealing, `8 ms` CC1 smoothing, `QUANTUM`-frame rendering, unity integer-position fast path).
- **One-shot sampler (`pkg/audio/sfx/sampler.blood`):**
  - `Track.sample` / `Track.sample_hit`: nanosecond offsets, `audio.sinc_stereo_bandlimited` pitch shift, equal-power panning, `3 ms` raised-cosine edge fades.
  - Pair with `core/foley_sync.blood` (`Buffer.onset_ns`, `measure_transient_offset_s`, `schedule_delay_ms`) to land acoustic peaks on exact cuts or beats.
- **Granular and vocoder (`pkg/audio/sfx/grains.blood`, `dsp/speech/vocoder.blood`):**
  - `GrainScan` (`from_s`, `to_s`, `duration_s`, `level_db`, `pitch_st`, `glide_st`, `grain_ms = 94.0`, `scatter_ms = 26.0`, `spread_cents = 13.0`, `pan`, `width = 0.56`) via `Track.grains` (4-overlap Hann windows at 25% hop over `sinc8_stereo`, tapered train edges).
  - Pitch/time DSP: `YinDetector`, TD-PSOLA `psola_shift`, phase-locked STFT `phase_vocoder_stretch` / `phase_vocoder_pitch_shift`.
- **Hybrid studio racks (`pkg/audio/score/rack.blood`) and calibrated foley (`sfx/foley.blood`):**
  - `Rack` 6 macros (`tight`, `warm`, `grit`, `room`, `punch`, `bright` in `0.0..=1.0`): `Rack.braun_kit()` (hybrid acoustic transient + analog/modal shell), `Rack.warm_analog_sub()` (`< 120 Hz` mono + 2x tape saturation), `Rack.glass_fm_pluck()`, `Rack.hardware_foley()` (sampled mechanical transients + 16-mode modal body).
  - `FoleyLevel`: `Hero (0.30)`, `Accent (0.22)`, `Tactile (0.16)`, `Shimmer (0.12)`, `Bed (0.08 = FOLEY_MIN_GAIN)`.
- **Score bounces (`pkg/audio/score/{score,bounce}.blood`):**
  - `Score.new(groove, key, dur_ns)` with step strings (`"x..x.."`), velocity ladders (`"9..6.."`), `sidechain_pump_db`, `room_air`, `master_target`, `Score.bounce_stems`, `bounce_loop`, `master_loop`.
- **Baku `ba edit` audio loop:**
  - `ba edit stem set` / `remove`, `ba edit master --lufs -16 --true-peak -1.5`, `ba edit conform --images ... --audio mix.wav --lufs -16`, `ba edit inspect --audio --mix --meter`, `ba edit verify --stems`.
