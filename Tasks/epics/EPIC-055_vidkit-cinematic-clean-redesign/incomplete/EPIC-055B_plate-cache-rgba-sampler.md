# EPIC-055B — Triển khai `PlateCache` / `sample_rgba()` và bỏ sample `master` thừa

**Status:** 🔵 Backlog  
**Task type:** Execution  
**Reasoning demand:** High  
**Readiness:** Blocked — Chờ [EPIC-055A](../completed/EPIC-055A_redesign-contracts.md).  
**Risk:** 🔴  
**Size:** M  
**Epic:** [EPIC-055](../README.md)  
**Depends on:** [EPIC-055A](../completed/EPIC-055A_redesign-contracts.md)

## 1. Context and problem

Loại bỏ đường vòng `warp_in` + `.resolve()` rời ở `composite_depth` / `cinematic_factory`, cache plate đã resize/blur theo `(fingerprint, size, blur_px)` ở dạng `RGBa` premultiplied, và bỏ hoàn toàn `self._sampler.sample(self._picture, ...)` khi `self._depth` không rỗng.

## 3. Acceptance criteria

- [ ] 1. Không còn `convert("RGBA")` sau khi alpha bị flatten; `FilePicture` và `Picture` dùng chung 1 đường `PlateCache`/`sample_rgba()`; có unit test chứng minh 0 lần gọi `self._sampler.sample()` khi có `depth_stack` và cache hit lặp frame.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Chạy unit/module test depth + `test_classes.py` + đo ms/frame trước–sau. | Xanh toàn bộ, giảm rõ cấp phát trung gian mỗi frame. | Not done | Not done |

- **Independent review:** Chờ rà độc lập khi có đầu ra.
