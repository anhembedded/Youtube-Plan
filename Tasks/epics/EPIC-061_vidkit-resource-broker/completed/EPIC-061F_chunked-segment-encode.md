# EPIC-061F — Chunked / Segment Encode with Lossless Concat

**Status:** 🔵 Planned
**Task type:** Execution
**Reasoning demand:** High — clean frame-boundary splitting, seamless GOP/PTS continuity, final audio/SRT mux, and resume safety
**Readiness:** Blocked — depends on `EPIC-061C`
**Source:** `TASK-046` proof (2026-12-31): single-shot 57-min FFmpeg encode hits `ENOMEM (-12)` across `h264_qsv`, `libx264`, and `ffv1` on a 7.71 GB RAM laptop.
**Risk:** 🔴 — PTS/keyframe seams across concatenated MKV segments and subtitle/audio sync.
**Size:** M — segment encoder wrapper + `concat -c copy` final mux + tests.
**Epic:** [README.md](../README.md)
**Depends on:** [EPIC-061C](EPIC-061C_wire-domain-consumers-to-broker.md)

---

## 1. Context and problem
Even with bounded Python memory (`EPIC-060`) and `ResourceBroker` (`061B–C`), a single long-lived FFmpeg process encoding 34,177 frames (`57 min`) + `656 MB` WAV + `1,223` SRT cues hits `ENOMEM (-12)` on 8 GB laptops. Splitting video-only encoding into bounded segments (e.g. `300 s` on 8 GB, `600 s` on 16 GB, `None` on 32 GB+) guarantees FFmpeg releases 100% of its memory between segments.

## 2. Acceptance criteria
- [ ] 1. `Allocation` includes `segment_seconds: float | None` (`300.0` on 8 GB, `600.0` on 16 GB, `None` on 32 GB+).
- [ ] 2. Video-only segments encode sequentially with fresh FFmpeg processes aligned to GOP/frame boundaries, keeping completed segments resumable on disk.
- [ ] 3. Final mux stitches segments via `ffmpeg -f concat -safe 0 -i list.txt -i audio -i subs.srt -c:v copy -c:a aac -c:s srt` (preserving BT.709, stream dispositions, and `-default_mode passthrough`).
- [ ] 4. Unit/integration test proves frame count, duration, and audio/SRT presence match single-shot encode cleanly.

## 3. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1–4 | Targeted media/encode unit tests + `ffprobe` check on concatenated MKV | Exact frame count & duration, zero re-encode on concat | Not done | Not done |

- **Independent review:** Required after implementation.
