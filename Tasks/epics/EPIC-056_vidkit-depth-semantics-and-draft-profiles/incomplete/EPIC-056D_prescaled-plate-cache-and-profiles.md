# EPIC-056D — Sửa `VK-PERF-01/02/03` (pre-scale plate cache + named profiles + draft preset)

**Status:** 🔵 Backlog  
**Task type:** Execution  
**Reasoning demand:** High  
**Readiness:** Blocked — Chờ [EPIC-056A](EPIC-056A_semantics-and-profile-design.md), [EPIC-056B](EPIC-056B_depth-clock-anchor-coverage-roles.md).  
**Risk:** 🔴  
**Size:** L  
**Epic:** [EPIC-056](../README.md)  
**Depends on:** [EPIC-056A](EPIC-056A_semantics-and-profile-design.md), [EPIC-056B](EPIC-056B_depth-clock-anchor-coverage-roles.md)

## 3. Acceptance criteria

- [ ] 1. Plate được pre-scale/cache theo `(hash, draft_scale, blur, role)`; thêm named profiles `smoke360p5`, `preview480p10`, `pilot720p15`, `final1080p24` (draft dùng `veryfast`/CRF tương ứng, final giữ nguyên); delivery JSON báo profile/size/fps/frames/ms-frame.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Chạy benchmark so sánh `480p`/`720p` trước–sau trên fixture. | Giảm rõ ms/frame ở draft, `final` không giảm chất lượng. | Not done | Not done |

- **Independent review:** Chờ rà độc lập khi có đầu ra.
