# EPIC-042F — Đồng bộ `Pilot 01` (`04/05/06/episode-learning.json/timeline.json`) & dựng `3` bản nháp `Pilot 01`

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** High — Đồng bộ kịch bản, storyboard, dữ liệu học tập và render đủ `3` sản phẩm của `Pilot 01` theo audio thực tế
**Readiness:** Draft — Chờ `EPIC-042D` và `EPIC-042E`
**Source:** Owner (`2026-12-05`, [PRO-015 v2.0](../../../proposal/PRO-015.md) §6 Bước 7–8, [PRO-016](../../../proposal/PRO-016.md), [PRO-017](../../../proposal/PRO-017.md))
**Risk:** 🔴 — Có thể cần thu bổ sung vài cue voice ngắn hoặc tạo thêm asset theo nguyên tắc *Reuse-first, not reuse-only*
**Size:** L — Nâng cấp hồ sơ `Pilot 01` (`04 v1.3`, `05 v2.2`, `06 v2.3`), điền `episode-learning.json`, và dựng `3` rough cuts
**Epic:** [EPIC-042](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-042D](../completed/EPIC-042D_implement-pro014-comic-panel-grammar-in-vidkit.md), [EPIC-042E](../completed/EPIC-042E_implement-presentation-booklet-and-passive-listening-templates.md)

---

## 1. Context and problem
### 1.1 Context
Áp dụng toàn bộ hệ thống đã dựng ở `EPIC-042D` và `EPIC-042E` lên `pilot01-weekend-plans` (`long/en`): đồng bộ `04`, `05`, `06`, `episode-learning.json`, `timeline.json` theo audio thực tế và xuất bản nháp đủ `3` sản phẩm.

### 1.2 Scope
Đồng bộ hồ sơ và dựng `3` rough cuts cho `Pilot 01`.

## 2. Evaluation criteria
*Draft — sẽ hoàn thiện đầy đủ DoR (`1.3–1.4`, `2`, `4–6`) khi `EPIC-042D` và `EPIC-042E` hoàn tất.*

## 3. Acceptance criteria
- [ ] 1. `04_STORY_ARCHITECTURE.md` (`v1.3`), `05_SCRIPT.md` (`v2.2`), `06_VISUAL_STORYBOARD.md` (`v2.3`), `episode-learning.json` và `timeline.json` đồng bộ `100%` với audio thực tế (`D-211`, `D-214`, `C1`).
- [ ] 2. Render được **Main Animated Video** (`Pilot 01` đủ `8` phần tích hợp `PRO-014` + `TPL-01..08`), đạt `0` lỗi `SplitAttentionRule` và đạt `AU-1..AU-5` (`A40`, `R-43`, `R-44`).
- [ ] 3. Xuất được **Companion Booklet** (`PNG` + `PDF` + trang HTML mẫu) và **Passive Listening Companion** (`PL-01`, `~2–3` phút, đạt `AU-1..AU-5`; `D-214`, `CH-2`).
