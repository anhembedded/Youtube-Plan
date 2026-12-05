# EPIC-042D — Cài đặt `PRO-014` (`DiagonalSplit` động, `PanelExpansion`, `4` manga FX) trong `vidkit.comic` & `timeline.json`

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** High — Mở rộng `vidkit.comic` thuần Python, giữ nguyên `SAD §4`, `DATA_ALLOWLIST` và `4` tầng test
**Readiness:** Draft — Chờ SPEC `EPIC-042B` và phê duyệt `DATA_ALLOWLIST` (nếu có lớp dữ liệu mới)
**Source:** Owner (`2026-12-05`, [PRO-014](../../../proposal/PRO-014.md), [D-214](../../../../Docs/Decisions/D-214_accept-pro014-to-pro017-amn15-complete-pilot01-ecosystem.md))
**Risk:** 🟡 — Cần giữ tương thích ngược với cảnh `Spike S-2` và `100%` test `vidkit` hiện có
**Size:** M — Mở rộng `diagonal_split.py`, `signature_fx.py`, `intent/` và `timeline/` + test `4` tầng
**Epic:** [EPIC-042](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-042B](../completed/EPIC-042B_design-episode-learning-contract-and-pro014-motion-spec.md)

---

## 1. Context and problem
### 1.1 Context
Thực thi `Workstream A` ([PRO-014](../../../proposal/PRO-014.md)): nâng cấp `DiagonalSplitLayer` hỗ trợ keyframe trượt/mở rộng toàn màn hình (`PanelExpansion`), nâng cấp `SpeedLinesLayer` thành `radial_focus_lines` có fade/taper tập trung vật thể, và bổ sung `vertical_gloom_lines`, `directional_speed_lines`, `impact_burst` vào `comic-fx` + trình biên dịch `timeline.json`.

## 2. Evaluation criteria
*Draft — sẽ hoàn thiện đầy đủ DoR (`1.3–1.4`, `2`, `4–6`) khi `EPIC-042B` khóa SPEC `VK-170+` và chuyển task sang `Ready`.*

## 3. Acceptance criteria
- [ ] 1. `DiagonalSplitLayer` hỗ trợ chuyển động `(split_top_x, split_bottom_x)` theo `t` từ `timeline.json` (dựng được chuỗi *Diagonal Panel Reveal → Panel Expansion*; `VK-156`, `D-211`, `D-214`).
- [ ] 2. `comic-fx` hỗ trợ đủ `4` biến thể nét cảm xúc manga (`radial_focus_lines`, `vertical_gloom_lines`, `directional_speed_lines`, `impact_burst`) với `opacity`/fade và tuân thủ `LINT-COMIC-SPLIT-ATTENTION` (`VK-159`, `VK-161`, `R-44`).
- [ ] 3. Chạy `python run_tests.py` (`4` tầng + kiến trúc) đạt `100%` xanh; kiểm tra mẫu `MF-01 → MF-01B` khớp audio thật `T01a`/`T01b` (`A40`, `D-214`).
