# EPIC-056E — Thêm lệnh gộp `video-depth-prep` (`VK-DEPTH-07`)

**Status:** 🔵 Backlog  
**Task type:** Execution  
**Reasoning demand:** Medium  
**Readiness:** Blocked — Chờ [EPIC-056A](EPIC-056A_semantics-and-profile-design.md), [EPIC-056B](EPIC-056B_depth-clock-anchor-coverage-roles.md).  
**Risk:** 🟡  
**Size:** M  
**Epic:** [EPIC-056](../README.md)  
**Depends on:** [EPIC-056A](EPIC-056A_semantics-and-profile-design.md), [EPIC-056B](EPIC-056B_depth-clock-anchor-coverage-roles.md)

## 3. Acceptance criteria

- [ ] 1. Lệnh `video-depth-prep <master> --out <dir>` xuất đủ `bg`/`subject`/`fg` PNG, `mask`, `layer-sheet` (nền tối + checker), `report.json` (coverage, alpha extrema, cảnh báo ghost/fringe) và đoạn JSON `depth_stack` gợi ý.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python -m unittest tests.module.project.test_video_cutout` + chạy thử trên fixture. | Xuất đủ gói hợp lệ nạp thẳng vào `CinematicFullbleedFactory`. | Not done | Not done |

- **Independent review:** Chờ rà độc lập khi có đầu ra.
