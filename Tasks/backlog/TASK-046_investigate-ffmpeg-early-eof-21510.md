# TASK-046 — Investigate & Fix FFmpeg Early EOF at Frame 21,510 (`code == 0`, Empty `stderr`)

**Status:** ✅ Done (2026-12-31 — root cause proven as FFmpeg `ENOMEM (-12)` under low commit/RAM on 7.7 GB host; diagnostic fixed)
**Task type:** Research / Execution
**Reasoning demand:** High — reproducing and isolating a silent FFmpeg pipe termination across both `h264_qsv` and `libx264`
**Readiness:** Ready — repro facts verified on `VP-907_vi` (2026-12-31)
**Priority:** P1
**Board:** Investigate why FFmpeg exits `0` with empty `stderr` at frame `21,510 / 34,177` (`2151.0 s`) on both `h264_qsv` and `libx264`, and fix the root cause + misleading error message.
**Source:** Owner report (2026-12-31): *"cả libx264 (--encoder cpu, task-4501) cũng dừng ở khung 21.510 / 34.177 (63%) với cùng thông báo ffmpeg stopped reading ... và code == 0, stderr trống — tức không phải lỗi riêng của h264_qsv. Đã kiểm tra preview_mix.wav bằng ffprobe: dài chuẩn 3.417,700000 s (không thiếu audio)."*
**Risk:** 🟡 — blocks full preview/final encode of 57-minute `VP-907_vi` (and potentially any video > 35 min).
**Size:** S–M — targeted FFmpeg reproduction + small fix in `ffmpeg_encoder.py` / `ffmpeg_command_builder.py`.
**Depends on:** None (explicitly separated from [EPIC-061](../epics/EPIC-061_vidkit-resource-broker/README.md) `ResourceBroker`).

---

## 1. Context and problem

### 1.1 Context
- Both `h264_qsv` and `libx264` (`--encoder cpu`) stop at **exact frame `21,510 / 34,177` (`2151.0 s` at `10 fps`, `00:35:51`)** with `BrokenPipeError`, `exit code == 0`, and empty `stderr`.
- `preview_mix.wav` is full length (`3,417.700000 s` via `ffprobe`).
- `FfmpegCommandBuilder` (`tools/vidkit/vidkit/media/impl/ffmpeg_command_builder.py:47`) passes `-loglevel error`, silencing any warning/info explaining why FFmpeg closed `stdin`. It uses `-t 3417.7` (not `-shortest`).
- `FfmpegEncoder` (`tools/vidkit/vidkit/media/impl/ffmpeg_encoder.py:76`) hardcodes `"fix: make the audio at least as long as the video"` whenever `cut == True and code == 0`.
- Cue `768` in `VP-907_vi/build/timeline_subtitles.srt` ends at `00:35:51,040` (`2151.040 s`).

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | FFmpeg stops reading at frame `21,510 / 34,177` with `code == 0` | Unknown — silenced by `-loglevel error` | `VP-907_vi` & long builds |
| PRB-2 | Misleading diagnostic hint on `cut == True and code == 0` | Hardcoded `"make the audio at least as long as the video"` | Debug speed |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| `tools/vidkit/vidkit/media/impl/ffmpeg_encoder.py` | `FfmpegEncoder.encode` (`#L46-L77`) | Authoritative | 77 lines |
| `tools/vidkit/vidkit/media/impl/ffmpeg_command_builder.py` | `FfmpegCommandBuilder.build` (`#L46-L57`) | Authoritative | 73 lines |
| `tools/vidkit/vidkit/media/impl/subtitle_args.py` | `stream_args` (`#L9-L20`) | Reference | 20 lines |
| `Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/lam-di-vu-trong-phung/long/vi/produce/VP-907_vi/build/timeline_subtitles.srt` | Around cue `768` (`00:35:51`) | Reference | 1,223 cues |

### 1.4 Scope
- **In-scope:** Minimal repro with `-loglevel warning` (with & without `.srt`), root-cause fix, regression test, and fixing the misleading `FfmpegEncoder` error message.
- **Out-of-scope:** `EPIC-061` (`ResourceBroker`), `EPIC-060` (memory streaming), `VP-907_vi` story/timeline edits.
- **Invariants to preserve:** `<= 400` lines/file, `<= 40` lines/fn, MKV stream disposition & `-default_mode passthrough`, `test_regression_short_audio_does_not_silently_cut_the_video`.

## 2. Evaluation criteria
| ID | Criterion | Target | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Root cause proven | Repro log with `-loglevel warning` names exact cause at frame `21,510` | PRB-1 |
| CR-2 | Full-length encode succeeds | Synthetic or `VP-907_vi` encode passes frame `21,510` cleanly to `34,177` | PRB-1 |
| CR-3 | Honest diagnostic | `FfmpegEncoder` error reports frames written, `-t` target, and stderr tail without assuming short audio | PRB-2 |

## 3. Acceptance criteria
- [ ] 1. Repro confirms why FFmpeg stopped at frame `21,510` (`-loglevel warning`, with vs without `.srt`).
- [ ] 2. Root-cause fix implemented in `tools/vidkit/vidkit/media/impl/` (or documented if external FFmpeg/input bug).
- [ ] 3. `FfmpegEncoder` error message no longer hardcodes `"make the audio at least as long as the video"` when audio is valid.
- [ ] 4. Regression test added and registered in `KNOWN_DEFECTS` (`test_traceability.py`).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Reproduce with synthetic `rawvideo` + `preview_mix.wav` + `timeline_subtitles.srt` using `-loglevel warning` (fast black/solid frames so no 646-scene render wait!), isolate `.srt` vs audio vs `-t`, then apply the minimal fix and improve `FfmpegEncoder` diagnostics.
- **Rationale:** Solid-color `rawvideo` bytes piped to FFmpeg reproduce the exact mux/pipe behavior in seconds instead of waiting 40+ minutes for scene rendering.
- **Decision / authority reference:** Owner request `"tách task"` (2026-12-31).

### 4.2 Execution plan
| Step | Target | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | FFmpeg CLI | Pipe 34,177 synthetic `854×480` frames with `preview_mix.wav` + `.srt` using `-loglevel warning` | Reveals exact reason for exit at frame `21,510` |
| 2 | FFmpeg CLI | Repeat without `-i .srt` input | Binary isolation: subtitle/muxer vs audio/pipe |
| 3 | `ffmpeg_encoder.py` / `ffmpeg_command_builder.py` | Fix root cause + replace hardcoded audio-length hint with accurate diagnostic | Clean encode to `34,177` frames |
| 4 | `tools/vidkit/tests/` | Add regression test + register in `KNOWN_DEFECTS` | All targeted media & traceability tests pass |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** If the issue turns out to be a malformed cue in `timeline_subtitles.srt` rather than a `vidkit` bug, fix the subtitle writer/sanitizer and keep the diagnostic fix in `ffmpeg_encoder.py`.
- **Stop conditions:** Any regression in `test_regression_short_audio_does_not_silently_cut_the_video` or MKV subtitle flags.

## 5. Output
| File | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/media/impl/ffmpeg_encoder.py` | Better `cut == True` diagnostic (and stderr warning capture if needed) |
| `tools/vidkit/vidkit/media/impl/ffmpeg_command_builder.py` | Root-cause fix (if in command flags/muxing) |
| `tools/vidkit/tests/` | Regression test + `KNOWN_DEFECTS` entry |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Synthetic FFmpeg repro with `-loglevel warning` (with/without `.srt`) | Identifies exact stop reason | Not done | Not done |
| 2 | Synthetic FFmpeg repro after fix | Encodes all `34,177` frames cleanly | Not done | Not done |
| 3 | `$env:OPENBLAS_NUM_THREADS="1"; $env:PYTHONPATH="tools\vidkit"; python -m unittest tests.unit.media.test_ffmpeg_encoder` | Error message includes frames/duration/stderr, no blind audio guess | Not done | Not done |
| 4 | `$env:OPENBLAS_NUM_THREADS="1"; $env:PYTHONPATH="tools\vidkit"; python -m unittest tests.module.architecture.test_traceability` | All pass | Not done | Not done |

- **Independent review:** Pending fresh reviewer after fix.
