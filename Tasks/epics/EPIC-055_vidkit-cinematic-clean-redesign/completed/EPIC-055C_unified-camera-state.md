# EPIC-055C — Gom `CameraState(t)` thống nhất cho renderer, depth và validator

**Status:** ✅ Done (2026-12-25)  
**Task type:** Execution  
**Reasoning demand:** High  
**Readiness:** Ready — Contracts locked in EPIC-055A.
**Risk:** 🔴  
**Size:** M  
**Epic:** [EPIC-055](../README.md)  
**Depends on:** [EPIC-055A](EPIC-055A_redesign-contracts.md), [EPIC-055B](EPIC-055B_plate-cache-rgba-sampler.md)

## 1. Context and problem

Hiện `crop_at`, `depth_phase`, `camera_seconds` và `continuity` bị phân tán; `depth_phase` bão hòa khi `macro-push 1.12` lệch tâm cực mạnh. Gom về một `CameraState(t)` duy nhất dùng chung cho render, parallax, per-layer scale, validator `strict | report` và xuất dữ liệu motion plot.


### 1.3 Required inputs

| Đầu vào | Phạm vi | Vai trò | Baseline |
| :--- | :--- | :--- | :--- |
| `Docs/Evidence/EPIC-055/Contracts.md` | §2 `CameraState` | Authoritative | `dfe8ae94` |

### 1.4 Scope

- **In-scope:** Thực hiện đúng phạm vi đã khóa trong [Contracts.md](../../../../Docs/Evidence/EPIC-055/Contracts.md).
- **Invariants to preserve:** Giữ idkit.fx PURE, hàm <= 40 dòng, file <= 400 dòng, tương thích ngược VP-905/VP-906.
- **Out-of-scope:** Không GPU backend, không sửa media phim thật.

## 3. Acceptance criteria

- [ ] 1. `CameraState(t)` là nguồn sự thật duy nhất; không còn bão hòa parallax ở `macro-push 1.12` lệch tâm; `VP-906_vi` dựng bình thường ở chế độ legacy và xuất đầy đủ `continuity_report()`.

## 4. Approach

### 4.1 Selected solution

- **Locked option / approach:** Triển khai theo [Contracts.md](../../../../Docs/Evidence/EPIC-055/Contracts.md).
- **Rationale:** Đảm bảo seam mở rộng, dễ đổi hạ tầng, giảm chắp vá.
- **Decision / authority reference:** [Contracts.md](../../../../Docs/Evidence/EPIC-055/Contracts.md) (EPIC-055A).

### 4.2 Execution plan

| Bước | Đối tượng | Hành động | Kết quả |
| :--- | :--- | :--- | :--- |
| 1 | `tools/vidkit/vidkit/fx/impl/cinematic_fullbleed.py`, `tests/module/project/test_cinematic_camera.py` | Áp contract và kiểm test | Xanh toàn bộ |

### 4.3 Conditional handling and stop conditions

- **Conditional handling:** Lỗi vượt phạm vi chuyển sang follow-up ghi trong Pattern-Review.md.
- **Stop conditions:** Dừng nếu fail 	est_classes.py, 	est_dependencies.py hoặc hồi quy VP-906.

## 5. Output

`tools/vidkit/vidkit/fx/impl/cinematic_fullbleed.py`, `tests/module/project/test_cinematic_camera.py`.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python -m unittest tests.module.project.test_cinematic_camera tests.unit.fx.test_cinematic_fullbleed tests.module.architecture.test_classes` | Xanh toàn bộ; 0 hồi quy `VP-906_vi`. | Commit `HEAD` + [Pattern-Review.md](../../../../Docs/Evidence/EPIC-055/Pattern-Review.md) | PASS (69/69 test xanh) |

- **Independent review:** Chờ rà độc lập khi có đầu ra.
