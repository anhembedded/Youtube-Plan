# EPIC-058 — VidKit Rich Logging & Progress

- **Status:** ✅ Done (2026-12-30)
- **Origin:** Owner request (2026-12-30): *"Option B: thêm thẳng rich>=13.7 vào dependencies chính (luôn cài mặc định). Vậy tạo epic design và implement hệ thống log nhé."*
- **Phases:** Charter skipped (owner approved scope directly in chat); Design written ([Logging-Design.md](../../../Docs/Evidence/EPIC-058/Logging-Design.md)); Tracking written ([TRACKING.md](TRACKING.md)).

## Outcome
Every `vidkit` build and long-running phase (`scene build`, `lint`, `audio mix`, `motion render`, `render and encode`, `file probe checks`) emits timestamped, colored output on TTY via `rich`, falls back cleanly to timestamped plain text on non-TTY/`NO_COLOR`, and streams real FFmpeg `-progress` updates during audio mixing.

## Child Tasks

| ID | Title | Type | Readiness | Status |
| :--- | :--- | :--- | :--- | :--- |
| [EPIC-058A](completed/EPIC-058A_design.md) | Design `Reporter` contract, `RichConsoleReporter`, FFmpeg progress seam | Design | Done | ✅ Done (2026-12-30) |
| [EPIC-058B](completed/EPIC-058B_reporter-and-rich.md) | Extend `Reporter`, add `RichConsoleReporter`, timestamps in `ConsoleReporter`/`JsonReporter` | Execution | Done | ✅ Done (2026-12-30) |
| [EPIC-058C](completed/EPIC-058C_phase-and-progress-wiring.md) | Wire `phase_start`/`phase_end`, `cached_mix` log, FFmpeg `-progress`, `FrameSceneRenderer` | Execution | Done | ✅ Done (2026-12-30) |
| [EPIC-058D](completed/EPIC-058D_stray-prints-and-docs.md) | Clean stray `print()` calls and update `tools/vidkit/docs/USAGE.md` | Execution | Done | ✅ Done (2026-12-30) |
| [EPIC-058E](completed/EPIC-058E_tests.md) | Add unit/integration tests and verify suite | Execution | Done | ✅ Done (2026-12-30) |
| [EPIC-058F](completed/EPIC-058F_redesign-pattern-review.md) | Final independent redesign & pattern review (`Refactor` → fixed, 55/55 OK) | Review | Done | ✅ Done (2026-12-30) |
