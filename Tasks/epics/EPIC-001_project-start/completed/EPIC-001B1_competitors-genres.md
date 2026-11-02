# EPIC-001B1 — Competitor channels & story genres research (G1, G2, G5, G7)

**Status:** ✅ Done (2026-11-02)
**Risk:** 🟡 — data on competitor channels must be drawn directly from primary internet sources, not general assumptions
**Size:** M — survey of real channels in Vietnam and Global markets, comparing metrics and RPM
**Epic:** [EPIC-001](../README.md)
**Gate:** Discover
**Depends on:** [EPIC-001A](EPIC-001A_clarify.md) (Gate 1 passed)

---

## 1. Context and problem
The charter ([Clarify v1.1](../../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md)) requires choices on story genre (G1), target language & audience (G2), source platforms (G5), and the growth model (G7) to be based on evidence, not guessed. The owner confirmed on 2026-11-02 that real-world internet data (channel names, view metrics, subscriber counts, RPM) must be collected rather than general knowledge.

## 2. Acceptance criteria
- [x] At least 4 real competitor channels (Vietnam & Global) are surveyed with verified channel names, subscriber counts, view ranges, and video formats.
- [x] Concrete RPM comparison between Vietnam ($0.10–$0.50) and US ($3.00–$11.00+) is documented with sources.
- [x] Top 3 story genres (Zhihu drama/revenge, True crime/mystery, and Folklore/legends) are evaluated on retention potential.
- [x] Findings and risks are recorded in `Docs/Project-Management/Initiation-phase/Discover/Discover.md` with sources in `Docs/README.md` §7.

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
| 1 | Real competitor channel URLs, subscriber counts, and average views documented | Done 2026-11-02: Tra Án, Giải Mã Kỳ Án, M档案, Rotten Mango in Discover §3 |
| 2 | RPM comparison documented with primary web sources | Done 2026-11-02: Discover §1.1, SRC-12 |
| 3 | 3 genres evaluated against AVD / watch time mechanics | Done 2026-11-02: Discover §1.2, §4 |
| 4 | `python .github/scripts/check_docs.py` passes with 0 findings | Done 2026-11-02: verified |

## Notes (written when done)
Real data from live YouTube channels was collected and documented in `Discover.md` v0.2:
- **Key findings:**
  1. *RPM comparison:* Vietnam RPM is $0.10–$0.50 ($100–$500 per 1M views) vs US RPM of $3.00–$11.00+ ($3,000–$11,000 per 1M views). To reach a $1,000/mo income milestone, a Vietnamese channel needs 2M–10M views/month, whereas a US channel needs only 100K–300K views/month (SRC-12).
  2. *Top genres:* True Crime / Criminal Cases (Tra Án, Giải Mã Kỳ Án) deliver the highest AVD (40–60 min videos, 50K–250K views/video). Zhihu Revenge Drama delivers the highest comment engagement and viral distribution.
  3. *5-stage production flow:* Documented technical specifications for solo creator operation (1,500–2,500 word scripts, 30s hook requirement, -15dB to -20dB BGM level below voice, high-contrast karaoke subtitles).
