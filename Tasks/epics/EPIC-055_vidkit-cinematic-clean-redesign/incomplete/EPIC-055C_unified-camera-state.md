# EPIC-055C — Gom `CameraState(t)` thống nhất cho renderer, depth và validator

**Status:** 🔵 Backlog  
**Task type:** Execution  
**Reasoning demand:** High  
**Readiness:** Blocked — Chờ [EPIC-055A](../completed/EPIC-055A_redesign-contracts.md), [EPIC-055B](EPIC-055B_plate-cache-rgba-sampler.md).  
**Risk:** 🔴  
**Size:** M  
**Epic:** [EPIC-055](../README.md)  
**Depends on:** [EPIC-055A](../completed/EPIC-055A_redesign-contracts.md), [EPIC-055B](EPIC-055B_plate-cache-rgba-sampler.md)

## 1. Context and problem

Hiện `crop_at`, `depth_phase`, `camera_seconds` và `continuity` bị phân tán; `depth_phase` bão hòa khi `macro-push 1.12` lệch tâm cực mạnh. Gom về một `CameraState(t)` duy nhất dùng chung cho render, parallax, per-layer scale, validator `strict | report` và xuất dữ liệu motion plot.

## 3. Acceptance criteria

- [ ] 1. `CameraState(t)` là nguồn sự thật duy nhất; không còn bão hòa parallax ở `macro-push 1.12` lệch tâm; `VP-906_vi` dựng bình thường ở chế độ legacy và xuất đầy đủ `continuity_report()`.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Chạy `test_cinematic_camera`, `test_cinematic_fullbleed`, `test_cinematic_depth` và `test_classes.py`. | Xanh toàn bộ; 0 hồi quy `VP-906_vi`. | Not done | Not done |

- **Independent review:** Chờ rà độc lập khi có đầu ra.
