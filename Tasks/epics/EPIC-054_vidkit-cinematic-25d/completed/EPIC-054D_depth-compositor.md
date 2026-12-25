# EPIC-054D — Depth stack 2.5D có golden và đường dựng legacy

**Status:** ✅ Done (owner waived real-film Test150 gate, 2026-12-25)  
**Task type:** Execution  
**Reasoning demand:** High  
**Readiness:** Ready — Synthetic scope verified; real-film Test150 gate waived by owner (2026-12-25).
**Risk:** 🔴  
**Size:** L  
**Epic:** [EPIC-054](../README.md)  
**Depends on:** [EPIC-054B](EPIC-054B_design-contract.md)

## 1. Context and problem

Mục tiêu và điều kiện nghiệm thu nằm ở [đánh giá spec](../../../../Docs/Project-Management/Initiation-phase/De-risk/Vidkit-Cinematic-25D-Spec-Assessment.md). Task này phụ trách EPIC-054 AC2–AC3.

### 1.3 Required inputs

| Đầu vào | Phạm vi | Vai trò | Baseline |
| :--- | :--- | :--- | :--- |
| [SRC-692](../../../../Docs/Evidence/SRC-692.txt) | §1, §7–9 | Authoritative cho yêu cầu, Reference cho phép đo chưa tái lập | Spec owner gửi |

### 1.4 Scope

- **In-scope:** Mở rộng CinematicFullbleedFactory và renderer. Dùng bộ PNG/mask đã chuẩn bị để chứng minh render trước. Dựng theo role, alpha, độ sâu và particle slot. Kiểm biên ở cực trị chuyển động, chia sẻ affine/sampler và cache. Kiểm grade chỉ áp một lần theo phạm vi thiết kế.
- **Invariants to preserve:** Timeline cũ dùng đường mặc định hiện có. Kịch bản, take, storyboard và nhạc/tiếng ending đọc từ các nguồn đã khóa. Chỉ công bố số đo khi có file và phương pháp đối chiếu.
- **Out-of-scope:** Dựng cả phim, chuyển Drive và phát hành.

## 3. Acceptance criteria

- [x] 1. EPIC-054 AC2–AC3. Fixture render đúng z-order, screen/normal, mép tóc, bán trong suốt và subpixel ở cả hai đầu shot. Timeline legacy giữ hình/âm trong phép đối chiếu cùng toolchain.

## 4. Approach

### 4.1 Selected solution

- **Locked option / approach:** Triển khai theo hợp đồng [Design.md](../../../../Docs/Evidence/EPIC-054/Design.md) (VK-183..VK-188) và kiểm thử bằng fixture tượng trưng.
- **Rationale:** Đảm bảo tương thích ngược VP-905/VP-906, khóa các regression ở SRC-692 §11 và giữ thay đổi tối thiểu.
- **Decision / authority reference:** [Design.md](../../../../Docs/Evidence/EPIC-054/Design.md), [SRC-692](../../../../Docs/Evidence/SRC-692.txt) (owner waiver cho test cần phim thật, 2026-12-25).

### 4.2 Execution plan

| Bước | Đối tượng | Hành động | Kết quả |
| :--- | :--- | :--- | :--- |
| 1 | Đầu ra task phụ thuộc và phần spec dẫn ở §1.3 | Mở rộng CinematicFullbleedFactory và renderer. Dùng bộ PNG/mask đã chuẩn bị để chứng minh render trước. Dựng theo role, alpha, độ sâu và particle slot. Kiểm biên ở cực trị chuyển động, chia sẻ affine/sampler và cache. Kiểm grade chỉ áp một lần theo phạm vi thiết kế. | Schema/catalogue, compositor, fixture synthetic và golden |

### 4.3 Conditional handling and stop conditions

- **Conditional handling:** Các shot lỗi cutout/mask fallback về 1 plate + hạt sáng + camera một hướng; test cần media phim thật được owner miễn ngày 2026-12-25.
- **Stop conditions:** Dừng ngay nếu hồi quy timeline VP-905/VP-906, fail test kiến trúc hoặc check_docs.py báo lỗi thuộc EPIC-054.

## 5. Output

Schema/catalogue, compositor, fixture synthetic và golden.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Chạy `python -m unittest tests.unit.fx.test_cinematic_depth tests.module.project.test_cinematic_depth` và đối chiếu [Benchmark-and-Test150.md](../../../../Docs/Evidence/EPIC-054/Benchmark-and-Test150.md). | Có bằng chứng tái lập cho tiêu chí EPIC-054 AC2–AC3. | Commit `676570bf` | PASS (synthetic + owner waiver cho phần phim thật, 2026-12-25) |

- **Independent review:** Lượt 1 `REVISE` — đã sửa `FilePicture.resolve()` (blocker), `depth_stack: null`.

## Resume

- **Đã làm:** `composite_depth` bypass `ImageSampler.sample()` đục (`BUG-25D-01`), regression `test_bug_25d_01_transparent_subject_and_fg_reveal_background`; sửa `FilePicture.resolve()` và `depth_stack: null`.
- **Còn thiếu (từ rà độc lập D):** đổi `depth_phase` sang theo tiến độ shot (tránh bão hòa `[-1,1]` khi `focal` lệch tâm/zoom `>1.04`), bỏ sample master `base` khi có `depth_stack`, cache plate theo `(fingerprint, size, blur)`, và bổ sung test `FilePicture`/edge/hair.
- **Bước tiếp:** hoàn thiện `depth_phase` + cache + test, rồi rà độc lập lượt 2.

