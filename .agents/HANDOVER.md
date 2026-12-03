# Handover — EPIC-039 (vidkit: per-scene cache, syntax, infrastructure)

Written 2026-12-03 by the outgoing assistant at the owner's request ("push current status so another AI continues"). Delete this file when the work is taken over and the Resume sections are current.

## State (all on `main`)
- **A, B, C, D done** (D-205; scene cache, default off; measured on VP-025_vi: warm 53%, one edited scene 76% of baseline, break-even after ~2 edit builds).
- **E, F, H partial**, **G partial**: each task file under `Tasks/epics/EPIC-039_vidkit-scene-cache-syntax-infra/incomplete/` has a `## Resume` with the exact open criteria. In short: E AC2 (one unit system) needs a Planner/owner decision; F AC2 lacks `pointer`, AC3 proven only at resolver level; H gives 8% speed-up (target 26%), owner phone check pending, blur untouched; G: `video-scenes-migrate` exists, VP-025_vi migrates 0 of 5 scenes until the `shots` vocabulary gains `ease`, multi-key cameras, optional `country`, span margins, `edge`/`panel`.
- **I (independent review + remeasure) not done.** A reviewer subagent was started and may not have written `Tasks/epics/EPIC-039_vidkit-scene-cache-syntax-infra/review-D-H.md`; if that file is missing, run the review again (fresh context, artifact paths only).

## Next actions, in order
1. Run `python3 tools/vidkit/run_tests.py`, `python3 .github/scripts/status_page.py`, `python3 .github/scripts/check_docs.py` (about 9 min); fix findings.
2. Do EPIC-039I: review, fix blocking findings, record in D-205 §7; decide default-on of the scene cache (evidence suggests keep off).
3. Ask the owner: extend the `shots` vocabulary (G)? unit system for E AC2? phone check for H?
4. Not enforced yet: a guard rule against `FX-nn` in docs (`.github/scripts/rename_fx_docs.py --check`); 35 range lines left for a person.

## Limits to disclose
Measurements are from a cloud container (indicative); reviews are same-model; G's proof is "expands back identical", not a frame hash.
