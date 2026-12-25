# EPIC-056C — Sửa `VK-DEPTH-06/08` (đồng bộ docs/schema/hướng dẫn & chuẩn `blur_px` 720p)

**Status:** 🔵 Backlog  
**Task type:** Execution  
**Reasoning demand:** Medium  
**Readiness:** Blocked — Chờ [EPIC-056A](EPIC-056A_semantics-and-profile-design.md), [EPIC-056B](EPIC-056B_depth-clock-anchor-coverage-roles.md).  
**Risk:** 🟡  
**Size:** M  
**Epic:** [EPIC-056](../README.md)  
**Depends on:** [EPIC-056A](EPIC-056A_semantics-and-profile-design.md), [EPIC-056B](EPIC-056B_depth-clock-anchor-coverage-roles.md)

## 3. Acceptance criteria

- [ ] 1. Đồng bộ `tools/vidkit/docs/USAGE.md`, `KEYS.md`, `scene.schema.json`/`scenes.schema.json` (đủ thuộc tính/enum/range của `depth_stack[]`), ví dụ mẫu, và `.agents/skills/use-vidkit/SKILL.md`; `blur_px` chuẩn hóa theo `720p` kèm test bất biến giữa `480p`/`720p`/`1080p`.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python -m unittest tests.module.project.test_scene_key_catalogue tests.module.project.test_cinematic_depth` | Xanh toàn bộ; docs/schema khớp code. | Not done | Not done |

- **Independent review:** Chờ rà độc lập khi có đầu ra.
