# EPIC-060E — Final independent redesign and pattern review

**Status:** 🔵 Planned
**Task type:** Review
**Reasoning demand:** High — fresh audit of full `EPIC-060` diff and memory invariants
**Readiness:** Blocked — depends on `EPIC-060D`
**Source:** Mandatory closing review task per `epic-planner` §6.
**Risk:** 🟡 — ensures no hidden full-file decode or leak remains.
**Size:** S — read-only independent review.
**Epic:** [README.md](../README.md)
**Depends on:** [EPIC-060D](EPIC-060D_verification-and-memory-tests.md)

---

## 1. Context and problem
Independent fresh-context review of the complete `EPIC-060` diff (`image_store.py`, `cinematic_factory.py`, `contracts/cue_decoder.py`, `impl/cue_decoder.py`, `impl/stem_accumulator_mixer.py`, and all new regression tests) returning a `Keep` / `Refactor` / `Follow-up` verdict.

## 2. Acceptance criteria
- [ ] 1. Fresh reviewer verifies no remaining unbounded full-file decode or strong-reference pin in the touched paths.
- [ ] 2. Fresh reviewer verifies `.agents/rules/vidkit-code-rules.md` compliance (`<= 400` lines/file, `<= 40` lines/fn, `KNOWN_DEFECTS`, contracts).
- [ ] 3. Verdict logged in `README.md` / `TRACKING.md`.

## 3. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1–3 | Independent `research` subagent review | `Keep` / `PASS` (or follow-ups logged) | Not done | Not done |

- **Independent review:** Self-hosted via fresh reviewer subagent.
