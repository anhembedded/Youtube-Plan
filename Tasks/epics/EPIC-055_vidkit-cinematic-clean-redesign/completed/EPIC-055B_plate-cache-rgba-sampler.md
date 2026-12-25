# EPIC-055B — Triển khai `PlateCache` / `sample_rgba()` và bỏ sample `master` thừa

**Status:** ✅ Done (2026-12-25)  
**Task type:** Execution  
**Reasoning demand:** High  
**Readiness:** Ready — Contracts locked in EPIC-055A.
**Risk:** 🔴  
**Size:** M  
**Epic:** [EPIC-055](../README.md)  
**Depends on:** [EPIC-055A](EPIC-055A_redesign-contracts.md)

## 1. Context and problem

Loại bỏ đường vòng `warp_in` + `.resolve()` rời ở `composite_depth` / `cinematic_factory`, cache plate đã resize/blur theo `(fingerprint, size, blur_px)` ở dạng `RGBa` premultiplied, và bỏ hoàn toàn `self._sampler.sample(self._picture, ...)` khi `self._depth` không rỗng.


### 1.3 Required inputs

| Đầu vào | Phạm vi | Vai trò | Baseline |
| :--- | :--- | :--- | :--- |
| `Docs/Evidence/EPIC-055/Contracts.md` | §1 `PlateCache` | Authoritative | `dfe8ae94` |

### 1.4 Scope

- **In-scope:** Thực hiện đúng phạm vi đã khóa trong [Contracts.md](../../../../Docs/Evidence/EPIC-055/Contracts.md).
- **Invariants to preserve:** Giữ idkit.fx PURE, hàm <= 40 dòng, file <= 400 dòng, tương thích ngược VP-905/VP-906.
- **Out-of-scope:** Không GPU backend, không sửa media phim thật.

## 3. Acceptance criteria

- [ ] 1. Không còn `convert("RGBA")` sau khi alpha bị flatten; `FilePicture` và `Picture` dùng chung 1 đường `PlateCache`/`sample_rgba()`; có unit test chứng minh 0 lần gọi `self._sampler.sample()` khi có `depth_stack` và cache hit lặp frame.

## 4. Approach

### 4.1 Selected solution

- **Locked option / approach:** Triển khai theo [Contracts.md](../../../../Docs/Evidence/EPIC-055/Contracts.md).
- **Rationale:** Đảm bảo seam mở rộng, dễ đổi hạ tầng, giảm chắp vá.
- **Decision / authority reference:** [Contracts.md](../../../../Docs/Evidence/EPIC-055/Contracts.md) (EPIC-055A).

### 4.2 Execution plan

| Bước | Đối tượng | Hành động | Kết quả |
| :--- | :--- | :--- | :--- |
| 1 | `tools/vidkit/vidkit/fx/impl/cinematic_depth.py`, `cinematic_fullbleed.py` | Áp contract và kiểm test | Xanh toàn bộ |

### 4.3 Conditional handling and stop conditions

- **Conditional handling:** Lỗi vượt phạm vi chuyển sang follow-up ghi trong Pattern-Review.md.
- **Stop conditions:** Dừng nếu fail 	est_classes.py, 	est_dependencies.py hoặc hồi quy VP-906.

## 5. Output

`tools/vidkit/vidkit/fx/impl/cinematic_depth.py`, `cinematic_fullbleed.py`.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python -m unittest tests.unit.fx.test_cinematic_depth tests.module.project.test_cinematic_depth tests.module.architecture.test_classes` | Xanh toàn bộ, giảm rõ cấp phát trung gian mỗi frame. | Commit `HEAD` + [Pattern-Review.md](../../../../Docs/Evidence/EPIC-055/Pattern-Review.md) | PASS (69/69 test xanh) |

- **Independent review:** Chờ rà độc lập khi có đầu ra.
