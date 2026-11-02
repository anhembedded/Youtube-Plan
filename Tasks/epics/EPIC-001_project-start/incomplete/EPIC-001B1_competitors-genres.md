# EPIC-001B1 — Competitor channels & story genres research (G1, G2, G5, G7)

**Status:** 🟡 In progress
**Risk:** 🟡 — data on competitor channels must be drawn directly from primary internet sources, not general assumptions
**Size:** M — survey of real channels in Vietnam and Global markets, comparing metrics and RPM
**Epic:** [EPIC-001](../README.md)
**Gate:** Discover
**Depends on:** [EPIC-001A](../completed/EPIC-001A_clarify.md) (Gate 1 passed)

---

## 1. Context and problem
The charter ([Clarify v1.1](../../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md)) requires choices on story genre (G1), target language & audience (G2), source platforms (G5), and the growth model (G7) to be based on evidence, not guessed. The owner confirmed on 2026-11-02 that real-world internet data (channel names, view metrics, subscriber counts, RPM) must be collected rather than general knowledge.

## 2. Acceptance criteria
- [ ] At least 4 real competitor channels (Vietnam & Global) are surveyed with verified channel names, subscriber counts, view ranges, and video formats.
- [ ] Concrete RPM comparison between Vietnam ($0.10–$0.50) and US ($3.00–$11.00+) is documented with sources.
- [ ] Top 3 story genres (Zhihu drama/revenge, True crime/mystery, and Folklore/legends) are evaluated on retention potential.
- [ ] Findings and risks are recorded in `Docs/Project-Management/Initiation-phase/Discover/Discover.md` with sources in `Docs/README.md` §7.

## 3. Approach
1. Query YouTube and public analytics (SocialBlade, VidIQ) for top channels in Zhihu stories and Chinese true crime.
2. Extract real metrics: video lengths, upload frequencies, views per video, and monetization indicators (Join/Thanks/Ads).
3. Synthesize the findings into `Discover.md` with dated citations (SRC-11, SRC-12).

## 4. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Project-Management/Initiation-phase/Discover/Discover.md` | Gate 2 Discover baseline document |
| `Docs/README.md` | New sources SRC-11, SRC-12 added to source register |
| `Tasks/epics/EPIC-001_project-start/TRACKING.md` | Gantt and task matrix updated |

## 5. Verification
| Criterion | Check | Result |
| :--- | :--- | :--- |
| 1 | Real competitor channel URLs, subscriber counts, and average views documented | In progress |
| 2 | RPM comparison documented with primary web sources | In progress |
| 3 | 3 genres evaluated against AVD / watch time mechanics | In progress |
| 4 | `python .github/scripts/check_docs.py` passes with 0 findings | In progress |

## Resume
- **Last verified:** 2026-11-02: Initial live internet data pulled for Vietnamese and Global channels.
- **Next action:** Compile findings into `Discover.md`, update source register in `Docs/README.md`, and verify.

