# EPIC-060C — Targeted audio streaming redesign

**Status:** 🔵 Planned
**Task type:** Execution
**Reasoning demand:** High — modulo looping WAV, accurate windowed FFmpeg decode, and fade alignment
**Readiness:** Ready — scope locked from independent review (2026-12-31) and owner approval
**Source:** Owner: *"ok lập epic đi . epic có task bạn chạy test để kiểm chứng luôn nhé"* (2026-12-31).
**Risk:** 🔴 — FFmpeg seek accuracy on compressed formats (MP3) and chunk-seam continuity.
**Size:** M — 2–3 production files in `vidkit/media/`.
**Epic:** [README.md](../README.md)
**Depends on:** [EPIC-060B](../completed/EPIC-060B_windowed-wav-decode-fast-path.md)

---

## 1. Context and problem

### 1.1 Context
`EPIC-060B` fixed non-looping 16-bit PCM WAV windowing, but independent review found 3 remaining multi-GB `MemoryError` paths for 57-minute videos on 7.7 GB RAM laptops: looping WAV (`np.tile`), FFmpeg pipe fallback (`capture_output=True`), and `chunk_seconds=300` × `max_workers=8` (~1.03 GB+ baseline buffer RAM).

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Looping WAV cue allocates ~1.31 GB per chunk | `cue_decoder.py:64` returns `None` when `cue.loop=True`, triggering full `np.tile()` | 7.7 GB RAM |
| PRB-2 | FFmpeg fallback allocates ~2.62 GB per active long cue | `capture_output=True` decodes entire MP3/M4A/speed/rate-mismatched file with no windowing | 7.7 GB RAM |
| PRB-3 | Default chunk × worker buffers consume ~1.03 GB+ | `chunk_seconds=300.0` (115.2 MB) × `max_workers=min(8, cpu_count)` | 7.7 GB RAM |
| PRB-4 | Minor defects from `060B` review | Dead `1.0 - np.zeros(...)` in fade-in; truncated odd-byte WAV raises `ValueError` outside `try/except`; `window is None` reads past `cue.seconds` | Correctness |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| `tools/vidkit/vidkit/media/contracts/cue_decoder.py` | `CueDecoder.decode_window` | Authoritative | 34 lines |
| `tools/vidkit/vidkit/media/impl/cue_decoder.py` | `_apply_fades_and_gain`, `_read_wav_slice`, `_try_decode_wav_fast`, `StandardCueDecoder` | Authoritative | 180 lines |
| `tools/vidkit/vidkit/media/impl/stem_accumulator_mixer.py` | `StemAccumulatorMixer.__init__`, `_accumulate_chunk` | Authoritative | 268 lines |

### 1.4 Scope
- **In-scope:** Windowed modulo read for looping WAV; bounded windowed FFmpeg decode (`subprocess.run` with FFmpeg `atrim=start=...:end=...` so FFmpeg discards out-of-window frames before `pipe:1`); lower default `chunk_seconds=30.0` and `max_workers` cap `4`; fix PRB-4 minors.
- **Out-of-scope:** `BoundedPictureCache`, `image_store.py`, `cinematic_factory.py`, `VP-907_vi` assets.
- **Invariants to preserve:** `<= 400` lines/file, `<= 40` lines/function, existing `CueDecoder` abstract methods unchanged, mono `-3.01 dB` equal-power upmix preserved, deterministic `pool.map()` accumulation order.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Looping WAV windowing | Reads only `[w0, w1)` modulo `span_len` (no full `np.tile`) | PRB-1 |
| CR-2 | Windowed FFmpeg fallback | Uses bounded windowing with no full-duration stdout buffer | PRB-2 |
| CR-3 | Default chunk budget | `chunk_seconds=30.0` (11.5 MB/chunk) and `max_workers <= 4` | PRB-3 |
| CR-4 | Minor cleanups | Clean `np.zeros`, truncated WAV handled, `window is None` respects `cue.seconds` | PRB-4 |

## 3. Acceptance criteria
- [ ] 1. `cue_decoder.py` handles `cue.loop=True` inside windowed WAV read using modulo slicing (`<= 40` lines/fn).
- [ ] 2. `StandardCueDecoder.decode_window()` decodes non-fast-path cues (MP3, mismatched rate, `speed != 1.0`) with bounded FFmpeg windowing (`-ss` / `-t` or accurate trim) and applies window-aware fades/gain.
- [ ] 3. `StemAccumulatorMixer` defaults to `chunk_seconds=30.0` and `max_workers = max_workers or min(4, os.cpu_count() or 2)`.
- [ ] 4. Minor cleanups fixed (`np.zeros`, odd-byte truncated WAV guarded, `window is None` caps read to `out_len`).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Extend `_read_wav_slice()` for modulo looping WAV, add `_decode_ffmpeg_window()` using `subprocess.run` with FFmpeg `atrim=start=...:end=...` (for non-fast-path cues: MP3, mismatched rate, `speed != 1.0`, looping non-WAV) so FFmpeg discards out-of-window frames before `pipe:1`, and lower `StemAccumulatorMixer` defaults (`chunk_seconds=30.0`, `max_workers <= 4`).
- **Rationale:** Honours `CueDecoder.decode_window()` contract for every format without adding new dependencies.
- **Decision / authority reference:** Owner approval (2026-12-31) + `Independent Audio Fix & Redesign Reviewer` verdict.

### 4.2 Execution plan
| Step | Target file | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `tools/vidkit/vidkit/media/impl/cue_decoder.py` | Clean `_apply_fades_and_gain` (`np.zeros`), guard truncated odd-byte WAV, cap `window is None` read to `out_len`. | PRB-4 closed. |
| 2 | `tools/vidkit/vidkit/media/impl/cue_decoder.py` | Support modulo looping WAV inside `_read_wav_slice()` / `_try_decode_wav_fast()`. | PRB-1 closed. |
| 3 | `tools/vidkit/vidkit/media/impl/cue_decoder.py` | Add bounded `_decode_ffmpeg_window()` called by `StandardCueDecoder.decode_window()`. | PRB-2 closed. |
| 4 | `tools/vidkit/vidkit/media/impl/stem_accumulator_mixer.py` | Lower default `chunk_seconds=30.0` and `max_workers` cap to `4`. | PRB-3 closed. |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** For `speed != 1.0` or `loop=True` non-WAV cues, fall back to accurate post-decode trim using `atrim=start=...:end=...` so FFmpeg itself discards frames before `pipe:1` (never buffers full output in Python).
- **Stop conditions:** Any function exceeding 40 lines or file exceeding 400 lines; parity regression against `FfmpegSoundMixer`.

## 5. Output
| File | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/media/impl/cue_decoder.py` | Modulo loop WAV + bounded FFmpeg window + PRB-4 fixes |
| `tools/vidkit/vidkit/media/impl/stem_accumulator_mixer.py` | `chunk_seconds=30.0`, `max_workers` cap `4` |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `$env:OPENBLAS_NUM_THREADS="1"; $env:PYTHONPATH="tools\vidkit"; python -m unittest tests.unit.media.test_stem_accumulator_mixer` | Looping WAV windowed read matches modulo frame slice with `<= 40` lines/fn | Not done | Not done |
| 2 | `$env:OPENBLAS_NUM_THREADS="1"; $env:PYTHONPATH="tools\vidkit"; python -m unittest tests.unit.media.test_stem_accumulator_mixer` | Non-fast-path cue decodes only `[w0, w1)` via FFmpeg `atrim` | Not done | Not done |
| 3 | `$env:OPENBLAS_NUM_THREADS="1"; $env:PYTHONPATH="tools\vidkit"; python -c "from vidkit.media import StemAccumulatorMixer; m = StemAccumulatorMixer(); assert m._chunk_seconds == 30.0 and m._workers <= 4"` | Defaults are `30.0` s and `<= 4` workers | Not done | Not done |
| 4 | `$env:OPENBLAS_NUM_THREADS="1"; $env:PYTHONPATH="tools\vidkit"; python -m unittest tests.unit.media.test_stem_accumulator_mixer tests.module.architecture.test_traceability` | All pass, PRB-4 minors resolved | Not done | Not done |

- **Independent review:** Pending `EPIC-060E`.
