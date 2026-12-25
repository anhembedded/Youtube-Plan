# EPIC-055D — Thống nhất 1 đường hạt `particle_tile` và halation `1/4 resolution`

**Status:** 🔵 Backlog  
**Task type:** Execution  
**Reasoning demand:** Medium  
**Readiness:** Blocked — Chờ [EPIC-055A](../completed/EPIC-055A_redesign-contracts.md), [EPIC-055B](EPIC-055B_plate-cache-rgba-sampler.md).  
**Risk:** 🟡  
**Size:** M  
**Epic:** [EPIC-055](../README.md)  
**Depends on:** [EPIC-055A](../completed/EPIC-055A_redesign-contracts.md), [EPIC-055B](EPIC-055B_plate-cache-rgba-sampler.md)

## 1. Context and problem

Bỏ đường vẽ hạt song song `_build_foreground_sprite` cũ (chỉ giữ opt-in nếu cần đối chiếu `VP-906`), chuyển toàn bộ preset mặc định sang `particle_tile` đã calibrate, hạ `practical_light()` xuống `1/4 resolution` rồi upscale, và thống nhất thứ tự `grade → light → particles`.

## 3. Acceptance criteria

- [ ] 1. Một đường hạt duy nhất cho mọi preset mặc định; `practical_light()` chạy ở `1/4 resolution` kèm contact sheet sau encode `480p CRF28` / `720p CRF23` và số đo ms/frame `1080p` trước–sau.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Chạy `test_cinematic_particles`, render contact sheet 480p/720p và so benchmark `1080p`. | Xanh toàn bộ, hạt nhìn thấy rõ sau encode, giảm chi phí halation. | Not done | Not done |

- **Independent review:** Chờ rà độc lập khi có đầu ra.
