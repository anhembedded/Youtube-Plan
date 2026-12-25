# EPIC-055D — Thống nhất 1 đường hạt `particle_tile` và halation `1/4 resolution`

**Status:** ✅ Done (2026-12-25)  
**Task type:** Execution  
**Reasoning demand:** Medium  
**Readiness:** Ready — Contracts locked in EPIC-055A.
**Risk:** 🟡  
**Size:** M  
**Epic:** [EPIC-055](../README.md)  
**Depends on:** [EPIC-055A](EPIC-055A_redesign-contracts.md), [EPIC-055B](EPIC-055B_plate-cache-rgba-sampler.md)

## 1. Context and problem

Bỏ đường vẽ hạt song song `_build_foreground_sprite` cũ (chỉ giữ opt-in nếu cần đối chiếu `VP-906`), chuyển toàn bộ preset mặc định sang `particle_tile` đã calibrate, hạ `practical_light()` xuống `1/4 resolution` rồi upscale, và thống nhất thứ tự `grade → light → particles`.


### 1.3 Required inputs

| Đầu vào | Phạm vi | Vai trò | Baseline |
| :--- | :--- | :--- | :--- |
| `Docs/Evidence/EPIC-055/Contracts.md` | §3 `ParticlePipeline` | Authoritative | `dfe8ae94` |

### 1.4 Scope

- **In-scope:** Thực hiện đúng phạm vi đã khóa trong [Contracts.md](../../../../Docs/Evidence/EPIC-055/Contracts.md).
- **Invariants to preserve:** Giữ idkit.fx PURE, hàm <= 40 dòng, file <= 400 dòng, tương thích ngược VP-905/VP-906.
- **Out-of-scope:** Không GPU backend, không sửa media phim thật.

## 3. Acceptance criteria

- [ ] 1. Một đường hạt duy nhất cho mọi preset mặc định; `practical_light()` chạy ở `1/4 resolution` kèm contact sheet sau encode `480p CRF28` / `720p CRF23` và số đo ms/frame `1080p` trước–sau.

## 4. Approach

### 4.1 Selected solution

- **Locked option / approach:** Triển khai theo [Contracts.md](../../../../Docs/Evidence/EPIC-055/Contracts.md).
- **Rationale:** Đảm bảo seam mở rộng, dễ đổi hạ tầng, giảm chắp vá.
- **Decision / authority reference:** [Contracts.md](../../../../Docs/Evidence/EPIC-055/Contracts.md) (EPIC-055A).

### 4.2 Execution plan

| Bước | Đối tượng | Hành động | Kết quả |
| :--- | :--- | :--- | :--- |
| 1 | `tools/vidkit/vidkit/fx/impl/cinematic_particles.py`, `cinematic_fullbleed.py` | Áp contract và kiểm test | Xanh toàn bộ |

### 4.3 Conditional handling and stop conditions

- **Conditional handling:** Lỗi vượt phạm vi chuyển sang follow-up ghi trong Pattern-Review.md.
- **Stop conditions:** Dừng nếu fail 	est_classes.py, 	est_dependencies.py hoặc hồi quy VP-906.

## 5. Output

`tools/vidkit/vidkit/fx/impl/cinematic_particles.py`, `cinematic_fullbleed.py`.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python -m unittest tests.unit.fx.test_cinematic_particles tests.module.architecture.test_classes` | Xanh toàn bộ, hạt nhìn thấy rõ sau encode, giảm chi phí halation. | Commit `HEAD` + [Pattern-Review.md](../../../../Docs/Evidence/EPIC-055/Pattern-Review.md) | PASS (69/69 test xanh) |

- **Independent review:** Chờ rà độc lập khi có đầu ra.
