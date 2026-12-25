# EPIC-056B — Sửa `VK-DEPTH-01..05` & `VK-QC-01` (1 đồng hồ, `scale_anchor`, clamp `tx`/`ty`, role order, depth report)

**Status:** 🔵 Backlog  
**Task type:** Execution  
**Reasoning demand:** High  
**Readiness:** Blocked — Chờ [EPIC-056A](EPIC-056A_semantics-and-profile-design.md).  
**Risk:** 🔴  
**Size:** L  
**Epic:** [EPIC-056](../README.md)  
**Depends on:** [EPIC-056A](EPIC-056A_semantics-and-profile-design.md)

## 3. Acceptance criteria

- [ ] 1. `parallax_px` đi đúng quãng dịch @ 720p theo cùng đồng hồ `u` với `scale`; hỗ trợ `scale_anchor` per-layer; clamp & kiểm phủ biên cả `tx`/`ty`; khóa thứ tự role `background+ → subject+ → foreground*`; xuất machine-readable depth report kèm cảnh báo coverage `< 4 px` và drift `> 2 px @ 720p`.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python -m unittest tests.unit.fx.test_cinematic_depth tests.module.project.test_cinematic_depth tests.module.project.test_cinematic_camera` | Xanh toàn bộ, đủ test zoom-only, pan-only, off-centre anchor, `scale=0.85`/`pan_y`, role order. | Not done | Not done |

- **Independent review:** Chờ rà độc lập khi có đầu ra.
