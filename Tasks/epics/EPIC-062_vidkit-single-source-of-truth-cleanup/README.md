# EPIC-062 — VidKit Single Source of Truth Cleanup (FFmpeg / ffprobe Flags)

- **Status:** ✅ Done (2026-12-31) (`2/2` — `062A`, `062B` Done; review `PASS WITH MINOR`)
- **Origin:** Owner review (2026-12-31): *"tạo epic, viết regression test sau đó giải quyết hết cho tui, có review nhé"* after noticing `-loglevel warning` duplicated across 2 files.
- **North star:** Constitution Invariant 2 (*One source of truth*) across `tools/vidkit/vidkit/media/impl/`.
- **Phases:** Charter: skipped · Discover: skipped (audit already complete) · De-risk: skipped · Decisions: skipped · Tracking: written (`TRACKING.md`).
- **Tracking:** [TRACKING.md](TRACKING.md)
- **Dependencies:** Follows [EPIC-061](../EPIC-061_vidkit-resource-broker/README.md).

## 1. Child tasks
| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-062A](completed/EPIC-062A_single-source-ffmpeg-flags.md) | Regression test + migrate all 15 `media/impl/` files to `ffmpeg_args.py` (`Execution` · Reasoning: `Medium`) | None | 🟢 | ✅ Done (2026-12-31) |
| [EPIC-062B](completed/EPIC-062B_independent-review.md) | Independent review of `EPIC-062` diff (`Review` · Reasoning: `Medium`) | EPIC-062A | 🟢 | ✅ Done (2026-12-31 — `PASS WITH MINOR`) |
