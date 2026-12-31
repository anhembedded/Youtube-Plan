# EPIC-060 — Bounded Memory Streaming for Long Videos (Images & Audio)

- **Status:** ✅ Done (2026-12-31) (`5/5` — `060A`..`060E` Done; `EPIC-060E` verdict `Keep`)
- **Origin:** Owner's report of `MemoryError` on `VP-907_vi` (646 scenes, 422 images 2048×1152, 57-minute `timeline_voice.wav`) on a 7.7 GB RAM laptop, and owner request: *"ok lập epic đi . epic có task bạn chạy test để kiểm chứng luôn nhé"* (2026-12-31).
- **North star:** `tools/vidkit/` reliability on 7.7 GB RAM Windows laptops for long-form (50–60 min) videos with 2.5D depth stacks and multi-stem audio.
- **Phases:** Charter: skipped — scoped directly from the 2026-12-31 `MemoryError` incidents · Discover: skipped — root causes verified in code and independent review · De-risk: skipped — no paid tool, platform or irreversible bet · Decisions: skipped — stays inside existing `PictureReference` and `CueDecoder` contracts · Tracking: written (`TRACKING.md`).
- **Tracking:** [TRACKING.md](TRACKING.md)
- **Dependencies:** None (follows [EPIC-059](../EPIC-059_vidkit-audio-mix-performance/README.md) `StemAccumulatorMixer` and [EPIC-057](../EPIC-057_vidkit-editor-intuition-redesign/README.md) `DepthPlate`).

---

## 1. Decisions already made
1. Picture-side `BoundedPictureCache` (96 MiB LRU) and `PictureReference` are sound — fix the caller (`cinematic_factory.py`) and redundant copy (`image_store.py`), do not redesign the picture cache.
2. Audio-side `CueDecoder` needs a targeted redesign so `decode_window()` honours bounded memory for **all** cue formats (non-looping WAV, looping WAV, and FFmpeg fallback), not only the non-looping 16-bit PCM fast path.

## 2. Goals — measurable
| Metric | Today (2026-12-31, before fix) | When the epic is done |
| :--- | :-: | :-: |
| Peak RAM per 300 s chunk of 57-min stereo 48 kHz WAV | ~3.3 GB (full decode + `.copy()` × 12 chunks) | ≤ 25 MB per chunk buffer (`chunk_seconds=30.0`, `11.5 MB/chunk`) |
| Looping 57-min WAV in `decode_window()` | ~1.31 GB (`np.tile` full duration per chunk) | ≤ 15 MB per chunk buffer (modulo frame read) |
| Windowed FFmpeg fallback (`.mp3` / `.m4a` / `speed != 1.0`) | ~2.62 GB (`capture_output=True` full stdout + `.copy()`) | Bounded to chunk window (`-ss` / `-t` or streaming read) |
| Depth plates pinned in RAM during `build_scene()` | All decoded RGBA plates pinned outside 96 MiB cache | 0 decoded RGBA bitmaps pinned in `DepthPlate` |
| `ImageStore.load()` peak RAM on RGBA PNG | 2× image size (`im.convert("RGBA")` copies) | 1× image size (`im.load()`) |

## 3. Child tasks, ordered by risk
| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-060A](completed/EPIC-060A_lazy-depth-plates-and-rgba-load.md) | Lazy depth plates & zero-copy RGBA load (`Execution` · Reasoning: `Low`) | None | 🟢 | ✅ Done (2026-12-31) |
| [EPIC-060B](completed/EPIC-060B_windowed-wav-decode-fast-path.md) | Windowed non-looping WAV decode in `CueDecoder` (`Execution` · Reasoning: `Medium`) | None | 🟡 | ✅ Done (2026-12-31) |
| [EPIC-060C](completed/EPIC-060C_audio-streaming-redesign.md) | Targeted audio streaming redesign: looping WAV, FFmpeg fallback, `chunk_seconds=30`, `max_workers<=4`, minor cleanups (`Execution` · Reasoning: `High`) | EPIC-060B | 🔴 | ✅ Done (2026-12-31) |
| [EPIC-060D](completed/EPIC-060D_verification-and-memory-tests.md) | Run full verification & `tracemalloc` bounded-memory tests (`Execution` · Reasoning: `Medium`) | EPIC-060C | 🟡 | ✅ Done (2026-12-31) |
| [EPIC-060E](completed/EPIC-060E_redesign-pattern-review.md) | Final independent redesign & pattern review (`Review` · Reasoning: `High`) | EPIC-060D | 🟡 | ✅ Done (2026-12-31) |

## 4. Phase exit criteria
| Phase | Required outcome | Evidence required to close |
| :--- | :--- | :--- |
| Picture memory fix | No eager RGBA pinning in `DepthPlate`, no redundant copy in `ImageStore.load()` | `test_regression_depth_plates_stay_lazy_and_avoid_rgba_copy` green + independent review `PASS WITH MINOR` (done) |
| Audio streaming redesign | Every cue type (`loop=False`, `loop=True`, MP3/M4A/speed/rate mismatch) decodes bounded windows cleanly | `EPIC-060C` merged + `EPIC-060D` unit/parity/`tracemalloc` suite green |
| Epic close | Independent reviewer signs off on full diff | `EPIC-060E` verdict `Keep` / `APPROVE` (or follow-ups logged) |

## 5. Out of scope
- Redesigning `BoundedPictureCache` or changing `project_scene_builder.py` image-loading architecture.
- Modifying `VP-907_vi` media assets or `timeline.json`.
- Fixing pre-existing unrelated `AMN-16` docs warnings or `.github/scripts/test_gen_elevenlabs_tts.py`.

## Notes (newest first)
- **2026-12-31** — Verified on real `VP-907_vi` (7.7 GB RAM laptop, `0.69 GB` free): `--lint-only` (646 scenes / 422 images 2048×1152) PASS `exit=0`, `py_peak=38.3 MB`, `rss_peak=237.4 MB`, `commit_peak=219.2 MB`; real 57-min `timeline_voice.wav` (`625.8 MB`, `3417.7 s`) mix completed in **`9.7 s`**, `py_peak=38.5 MB`, `rss_peak=79.9 MB`, `commit_peak=71.5 MB` (flat `62.6 MB` RSS across the full 57 min).
- **2026-12-31** — Scaffolded `EPIC-060` after independent review recommended targeted audio streaming redesign; logged `060A` and `060B` as Done (`31/31` + `8/8` tests green).
