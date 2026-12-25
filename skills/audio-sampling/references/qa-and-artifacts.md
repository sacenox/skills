# Objective audio QA and artifact diagnosis

## Blood Silent Critic metrics (`pkg/audio/verify/{qa,critic}.blood`)

Use `analyze_qa` / `analyze_qa_loop` (`QaReport`) and `analyze_critic` (`CriticReport`) to verify mixes without human ears.

| Metric | Source | What it catches | Target / red flag |
| --- | --- | --- | --- |
| `integrated_lufs` / `max_momentary_lufs` | `QaReport` | Delivery loudness (BS.1770-4) | `-16` to `-14 LUFS` for web/film; VO near `-16 LUFS` |
| `true_peak_dbtp` / `clipped_samples` | `QaReport` | Inter-sample 4x oversampled clipping | `<= -1.0` to `-1.5 dBTP`; `0` clipped samples |
| `crest_factor_db` / `lra_lu` | `QaReport` | Over-compression or excessive dynamic range | Watch collapsing crest factor on percussion or dialogue |
| `sub_db`, `low_db`, `mid_db`, `high_db` | `QaReport` | Spectral tilt (8192-pt / 5.86 Hz Welch FFT) | Flags mud, hollow mids, or shrill highs |
| `sub_side_db` / `stereo_correlation` | `QaReport` | `< 120 Hz` stereo side energy & phase collapse | Keep sub mono; correlation `< 0` signals mono cancellation |
| `dc_offset` | `QaReport` | Asymmetric waveshaping or bad sample trims | Must stay near `0.0`; high-pass at `20-30 Hz` if drifting |
| `click_count` / `max_step` | `QaReport` | Sample discontinuities (`step > 0.42` vs moving slope RMS) | Must equal `0` |
| `seam_delta` / `seam_ok` | `QaReport` | Cyclic loop-wrap jump between end and start | `seam_ok == true` for every loopable bed |
| `sub_spread_db` | `CriticReport` | Max minus min per-bar `20-50 Hz` energy | High spread reveals bass notes dropping out or swelling per bar |
| `bar_env_corr` | `CriticReport` | 24-band spectral envelope correlation one bar later | `~1` for tight repeating loops; low values flag unintended drift |
| `sharp_transients` | `CriticReport` | `> 15 dB` 1 ms level jumps over prior 10 ms | Confirms drums/foley retained snap |
| `attack_loss_db` | `CriticReport` | First-20 ms attack drop vs 200 ms body after processing | Flags limiters or compressors crushing sampled transients |

## Symptom-to-root-cause artifact table

Characterize the symptom before touching DSP or sample code:

| Artifact | Diagnostic question | Common root cause | Fix |
| --- | --- | --- | --- |
| **Clicks / pops at note edges** | Lands on note-on, note-off, or choke? | Non-zero start/end slice or instant voice kill | Add `3 ms` raised-cosine edge fade (`Track.sample`), `5 ms` `SfzOffMode.Fast` choke, or attack `>= 1-3 ms` |
| **Clicks on loop wrap** | Repeats at exact loop period? | Phase or amplitude mismatch at `loop_end -> loop_start` | Zero-crossing trim + equal-power `loop_crossfade`; verify `seam_ok` |
| **Zipper noise** | Appears only during parameter moves? | Stepped gain/cutoff/CC updates per block instead of per sample | Smooth CC/gain (`8 ms` pole like `SFZ_CC1_SMOOTH_MS`) or interpolate per sample |
| **Aliasing (metallic mirror tones)** | Pitch-dependent harshness when pitching up? | Linear/nearest sample interpolation or un-oversampled saturation | Use `sinc_stereo_bandlimited` / `PolyphaseResampler` and `2x`/`4x` oversampled saturators |
| **Formant / chipmunk collapse** | Acoustic sample sounds artificial past `±4` semitones? | Single sample stretched across too wide a key range | Multisample every `3-4` semitones in SFZ or switch to TD-PSOLA / phase-vocoder |
| **Machine-gunning** | Repeated hits sound robotic? | Identical sample triggered back-to-back | Add `3-4` round-robin takes (`seq_length`/`seq_position`) + subtle timing/velocity humanization |
| **Mono phase collapse** | Sound thins or vanishes when summed to mono? | Out-of-phase stereo widening or delayed L/R duplicate | Check `stereo_correlation` and `sub_side_db`; fold `< 120 Hz` to mono |
| **Smears / lost punch** | Drums sound flat after mastering? | Limiter/compressor crushing first `20 ms` (`attack_loss_db`) | Lengthen compressor attack, layer dry transient, or lower limiter drive |
| **Silent fade / stuck release** | Voice never frees or stalls quiet? | Envelope increment below `f32` ulp floor (`1e-7`) or denormals | Clamp min step above `1e-7` and snap below `-100 dB` (`1e-5`) to idle |
| **Late-feeling foley** | Sound feels sluggish behind picture? | Triggered on file start instead of acoustic peak | Align by `Buffer.onset_ns` / `foley_sync` (`measure_transient_offset_s`) |
