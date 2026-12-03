# Handover — EPIC-039 closed (2026-12-03)

EPIC-039 (vidkit: per-scene cache, scene syntax, infrastructure) is done: tasks A to I are in `Tasks/epics/EPIC-039_vidkit-scene-cache-syntax-infra/completed/`.

- The scene cache stays **off by default**. It carries the class-code digest in its salt; an unreadable or mismatching segment is deleted; `prune` runs even when the encoder stops early; `--scene-cache-gb` must be above 0.
- Measured targets not reached: editing one of five scenes costs 76% of a whole build (example target under 30%); OpenCV warp saves 13% of a whole final build (target 26%, owner accepted, D-210).
- Real new-voice rebuild (F AC3): a 2 s longer scene 1 redrew only SC-1; one earlier try that redrew all five scenes (map dataset not yet local) was not reproduced.
- Open review items (not blocking): see `review-D-H.md` section 6: N10 (single-run noise of the H baseline), M8 (repeated phrase always matches the first occurrence) and M9 (OpenCV border pixels are semi-transparent for fractional shifts).
- Environment: optional OpenCV lives in `/tmp/epic39-python` (`PYTHONPATH`); use `TMPDIR=/dev/shm` for tests. Two `test_motion_wiring` tests need OpenCV.
- Delivery: this session pushed to branch `claude/vibrant-cannon-57e6j4`, not `main`; no pull request was opened.
