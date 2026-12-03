# Handover — EPIC-039 (2026-12-03)

Owner requested direct commit/push to `main` and handoff to another AI. Continue EPIC-039; do not mark it complete until its acceptance criteria and independent review are satisfied. Read each unfinished task's `## Resume` and `review-D-H.md` first.

## Verified state

- A–D are done; scene cache remains **off by default**. Review findings B1/B2 received byte-based fingerprints and regression coverage; other EPIC-039I findings, review and remeasurement remain open. The old cloud benchmark is indicative, not a new measurement.
- E is partial: owner approved camera coordinates relative to the picture and frame-relative text/cards. `units: ratio` is implemented (`902e16b6`), preserving legacy pixel cameras. Ratio `curve` and named moves are temporarily refused; the conversion command and mixed-unit lint are still missing. Picture ratios use dimensions **after** `picture_tones.crop`.
- F is partial: missing spoken phrases in authored layer spans report the source file and precise span pointer where possible (`0f292a0b`); generated/localized sources fall back to scene root. A real new-voice rebuild and full AC2/AC3 verification are still needed.
- G is partial: `video-scenes-migrate` conservatively refuses localized data, templates, pack defaults and unsafe includes (`cdaf584b`). Multi-key cameras, layered pictures, credits and cards have been added (`a0a478b0`, `565d8627`, `d0196290`). VP-025_vi report on a temporary copy: 4/5 scenes migrate, 269 → 217 keys. Sampled every second at native resolution in ranges 0–21 s and 36–67 s: 54 frames with zero differences. No production scene files were modified. SC-3 map remains; other active videos and full migration checks are unfinished.
- G latest work fixes typed `shots` expansion/transition/template errors to report the source scene file and valid scene-root JSON pointer, rejects empty or malformed shot structures, and reports missing pack defaults. Exact shot-key pointers are still unfinished. The target `tests.integration.test_video_frame_info` includes real CLI cases for an included file. See the commit accompanying this handoff for the final changes and review.
- H is partial: owner viewed the provided still comparisons and said they looked the same. Four slow-scene measurements and motion review remain; original 144.7 s vs 157 s was one cloud run (8%, target 26%). OpenCV blur was not approved.
- I remains open/Draft pending D–H: update the full three-tier findings log, repair remaining issues and remeasure; keep cache default off until the decision is justified. The independent reviewers in this session had separate context but used the same model.

## Next actions

1. Continue G: design map intent support (SC-3 `descend_from`, track spans and actual existing map fields), demonstrate exact expansion and full-resolution per-second comparisons. Address exact pointers for localized/included `shots`; preserve the conservative migration safeguards until full preprocessing equivalence is proven. Complete TUTORIAL and remaining active-video acceptance criteria.
2. Complete E: design and implement pixel-to-ratio conversion with `--check` and mixed-unit lint; verify after crop, preserve old files and render frames before/after. Do not loosen the ratio safeguards without evidence.
3. Complete F real voice change verification and outstanding pointer cases; finish H four-scene measurements; then I independent review and target table.
4. Regenerate `Docs/Status.md`, run `python3 .github/scripts/check_docs.py` and the appropriate Vidkit test levels; global tasks commit/push directly to main (D-173). Do not change niche production files outside the correct niche worktree.

## Environment

Python has Pillow and ffmpeg. The optional OpenCV used in this session was installed under `/tmp/epic39-python`; set `PYTHONPATH=/tmp/epic39-python` when available. A sandbox-created `/tmp/.git` can make repository-discovery tests fail; `TMPDIR=/dev/shm` avoids it. Last pre-handoff module runs: 41 unit/project, 2 unit/intent, 399 module/project, 4 module/intent passed; latest targeted integration/module/architecture run is recorded in the handoff commit. `/tmp` media comparisons are temporary and not tracked.

## Update 2026-12-03 (later session) — read this first
- G: owner dropped `video-scenes-migrate` (D-209); command, reverse migrator and its tests are deleted. `shots` keys kept: `map.span/descend_from/trace`, `picture.backdrop/source`. `video-scenes-units` (camera px→ratio, `--check`) is done for scene `cameras` (VK-150); backup suffix `.before-units`. Remaining G: TUTORIAL in `shots`, exact `shots` pointers for `$lang`/include data. Earlier bullets about migration above are obsolete.
- H: closed by owner (D-210, accepted -13% whole final build; no PERSPECTIVE or blur change). Remaining: EPIC-039I review.
- E: AC2 done (units command + mixed-unit lint, 22 identical frames on a VP-025_vi temp copy).
- `tests.module.project.test_motion_wiring` (2 errors) fail only because OpenCV (cv2) is not installed here (`--quality final` needs it); not a code defect. G: exact `shots` pointers done; G waits only for the EPIC-039I review.
