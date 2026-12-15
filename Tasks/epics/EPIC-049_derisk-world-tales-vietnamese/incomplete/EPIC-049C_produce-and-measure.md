# EPIC-049C — Dựng, đăng và đo video thử của AMN-16

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** Medium
**Readiness:** Draft — chờ 049B và duyệt của owner cho kênh, giọng, đăng
**Source:** [D-223](../../../../Docs/Decisions/D-223_amn16-gate2-pass-narrow-derisk-pause-amn8.md)
**Risk:** 🔴
**Size:** M
**Epic:** [EPIC-049](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-049B](EPIC-049B_pilot-brief-and-script.md)

---

## 1. Context and problem
Dựng bằng `vidkit` (hướng dẫn `tools/vidkit/docs/USAGE.md`), đăng Shorts và Reels sau khi owner duyệt, đo `KPI-1..KPI-7`, RPM thật, trạng thái nhãn.

## 3. Acceptance criteria
- [ ] 1. (`C7`) Video dựng xong, owner duyệt trước khi đăng.
- [ ] 2. (`KPI-1` đến `KPI-7`, `A48`, `A50`) Số đo ghi lại bằng số thật.
- [ ] 3. (`A45`, `A46`, `A47`) Trạng thái nhãn, kết quả xét duyệt và RPM thật ghi lại; mỗi giả định kiểm hoặc bác.
- [ ] 4. `check_docs.py` đạt 0 lỗi.
