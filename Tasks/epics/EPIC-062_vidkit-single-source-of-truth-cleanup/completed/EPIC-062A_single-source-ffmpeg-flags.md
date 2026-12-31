# EPIC-062A — Centralize FFmpeg and ffprobe Base Flags in `ffmpeg_args.py`

**Status:** 🟡 In progress
**Task type:** Execution
**Reasoning demand:** Medium — clean mechanical refactor across 13 files preserving exact behavior
**Readiness:** Ready
**Epic:** [README.md](../README.md)
**Depends on:** None

## Acceptance criteria
- [ ] 1. Regression/architecture test `test_ffmpeg_single_source.py` fails before cleanup and passes after.
- [ ] 2. All 13 `vidkit/media/impl/*.py` files use `ffmpeg_base_args` / `ffprobe_base_args` / `audio_codec_args` from `ffmpeg_args.py`.
- [ ] 3. `ffmpeg_remuxer.py` removes hardcoded `"-b:a", "192k"`.
- [ ] 4. All targeted media + architecture tests pass.
