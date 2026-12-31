# EPIC-060B — Windowed non-looping WAV decode fast path

**Status:** ✅ Done (2026-12-31)
**Task type:** Execution
**Reasoning demand:** Medium — windowed fade math must match full decode sample-for-sample
**Source:** Owner pasted `VP-907_vi` audio mix `MemoryError` report in `cue_decoder.py:46` via `stem_accumulator_mixer.py:99` (2026-12-31).
**Risk:** 🟡 — float/fade alignment across chunk boundaries.
**Size:** S — 3 production files, 1 regression test.
**Epic:** [README.md](../README.md)
**Depends on:** None

---

## 1. Context and problem
`_write_stem()` iterates in `[f0, f1]` chunks, but `_accumulate_chunk()` called `self._decoder.decode()` on the entire 57-minute `timeline_voice.wav` every chunk (plus a redundant `arr.copy()`), spiking RAM past 3 GB per chunk on a 7.7 GB laptop.

## 2. Acceptance criteria
- [x] 1. Add default `CueDecoder.decode_window(cue, rate, offset_frame, end_frame)` without breaking existing subclasses.
- [x] 2. `_read_wav_slice()` seeks and reads only `[w0, w1)` for non-looping 16-bit PCM WAV; fades and gain are computed window-aware without `arr.copy()`.
- [x] 3. `_accumulate_chunk()` calls `decode_window()` with deterministic `pool.map()` ordering.
- [x] 4. Regression test `test_regression_cue_decoder_windowed_wav_read` passes and is registered in `KNOWN_DEFECTS`.

## 3. Output
| File | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/media/contracts/cue_decoder.py` | Add `decode_window()` default method (34 lines, max fn 8). |
| `tools/vidkit/vidkit/media/impl/cue_decoder.py` | Add `_read_wav_slice()` and window-aware `_apply_fades_and_gain()` (180 lines, max fn 24). |
| `tools/vidkit/vidkit/media/impl/stem_accumulator_mixer.py` | Switch `_accumulate_chunk()` to `decode_window()` (268 lines, max fn 33). |
| `tools/vidkit/tests/unit/media/test_stem_accumulator_mixer.py` | Add `test_regression_cue_decoder_windowed_wav_read`. |
| `tools/vidkit/tests/module/architecture/test_traceability.py` | Register defect in `KNOWN_DEFECTS`. |

## 4. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1–4 | `$env:OPENBLAS_NUM_THREADS="1"; $env:PYTHONPATH="tools\vidkit"; python -m unittest tests.unit.media.test_stem_accumulator_mixer tests.module.architecture.test_traceability` | All pass | `Ran 8 tests in 2.804s — OK` (2026-12-31) | Pass |

- **Independent review:** Completed (`Independent Audio Fix & Redesign Reviewer`, 2026-12-31). Recommended targeted redesign for looping WAV, FFmpeg fallback & chunk budget → scoped as `EPIC-060C`.
