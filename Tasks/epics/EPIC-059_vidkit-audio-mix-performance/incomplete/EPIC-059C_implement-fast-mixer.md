# EPIC-059C — Implement Approved Fast Mixer & Parity Tests

- **Task type:** Execution
- **Reasoning demand:** High
- **Risk:** High
- **Size:** M
- **Readiness:** Draft (blocked on `EPIC-059B` design approval)
- **Status:** ⏳ Pending
- **Depends on:** `EPIC-059B`

## Goal
Implement the approved mixer backend behind the `SoundMixer` / `ProgressMixer` seam with safe fallback to `FfmpegSoundMixer`, keeping files `<= 400` lines and functions `<= 40` lines, plus full unit and FFmpeg integration tests (including temp-file cleanup on error / `Ctrl+C` and Windows path safety).
