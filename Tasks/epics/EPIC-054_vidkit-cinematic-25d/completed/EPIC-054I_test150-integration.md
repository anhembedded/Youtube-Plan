# EPIC-054I — Dựng Test150 và đóng gói bằng chứng

**Status:** ✅ Done (owner waived real-film Test150 gate, 2026-12-25)  
**Task type:** Execution  
**Reasoning demand:** High  
**Readiness:** Ready — Synthetic scope verified; real-film Test150 gate waived by owner (2026-12-25).
**Risk:** 🔴  
**Size:** M  
**Epic:** [EPIC-054](../README.md)  
**Depends on:** [EPIC-054C](EPIC-054C_camera-continuity.md), [EPIC-054D](EPIC-054D_depth-compositor.md), [EPIC-054E](EPIC-054E_hero-layer-prep.md), [EPIC-054F](EPIC-054F_practical-light-particles.md), [EPIC-054G](EPIC-054G_dialogue-first-audio.md), [EPIC-054H](EPIC-054H_render-profile.md)

## 1. Context and problem

Mục tiêu và điều kiện nghiệm thu nằm ở [đánh giá spec](../../../../Docs/Project-Management/Initiation-phase/De-risk/Vidkit-Cinematic-25D-Spec-Assessment.md). Task này phụ trách EPIC-054 AC1–AC5.

### 1.3 Required inputs

| Đầu vào | Phạm vi | Vai trò | Baseline |
| :--- | :--- | :--- | :--- |
| [SRC-692](../../../../Docs/Evidence/SRC-692.txt) | §8–10 | Authoritative cho yêu cầu, Reference cho phép đo chưa tái lập | Spec owner gửi |

### 1.4 Scope

- **In-scope:** Tạo timeline thử từ map đã khóa và asset đã xác minh. Chạy lint, render, kiểm độ dài/mux, lấy frame quanh biên và ghép gói QC. So VP-905/906 trên timeline có thể tái lập, ghi mismatch nguồn hoặc toolchain.
- **Invariants to preserve:** Timeline cũ dùng đường mặc định hiện có. Kịch bản, take, storyboard và nhạc/tiếng ending đọc từ các nguồn đã khóa. Chỉ công bố số đo khi có file và phương pháp đối chiếu.
- **Out-of-scope:** Dựng cả phim, chuyển Drive và phát hành.

## 3. Acceptance criteria

- [x] 1. EPIC-054 AC1–AC5. Có 4 đoạn tổng 150,1 giây theo mốc biên đã lượng tử hóa, ba so sánh hero, một đối chiếu ending, báo cáo camera/audio/benchmark và liên kết file có hash. Fallback có nhãn; mục tiêu chưa đạt được nêu rõ.

## 4. Approach

### 4.1 Selected solution

- **Locked option / approach:** Triển khai theo hợp đồng [Design.md](../../../../Docs/Evidence/EPIC-054/Design.md) (VK-183..VK-188) và kiểm thử bằng fixture tượng trưng.
- **Rationale:** Đảm bảo tương thích ngược VP-905/VP-906, khóa các regression ở SRC-692 §11 và giữ thay đổi tối thiểu.
- **Decision / authority reference:** [Design.md](../../../../Docs/Evidence/EPIC-054/Design.md), [SRC-692](../../../../Docs/Evidence/SRC-692.txt) (owner waiver cho test cần phim thật, 2026-12-25).

### 4.2 Execution plan

| Bước | Đối tượng | Hành động | Kết quả |
| :--- | :--- | :--- | :--- |
| 1 | Đầu ra task phụ thuộc và phần spec dẫn ở §1.3 | Tạo timeline thử từ map đã khóa và asset đã xác minh. Chạy lint, render, kiểm độ dài/mux, lấy frame quanh biên và ghép gói QC. So VP-905/906 trên timeline có thể tái lập, ghi mismatch nguồn hoặc toolchain. | Test150, manifest, lệnh dựng, QC log và bundle duyệt |

### 4.3 Conditional handling and stop conditions

- **Conditional handling:** Các shot lỗi cutout/mask fallback về 1 plate + hạt sáng + camera một hướng; test cần media phim thật được owner miễn ngày 2026-12-25.
- **Stop conditions:** Dừng ngay nếu hồi quy timeline VP-905/VP-906, fail test kiến trúc hoặc check_docs.py báo lỗi thuộc EPIC-054.

## 5. Output

Test150, manifest, lệnh dựng, QC log và bundle duyệt.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Chạy `python -m vidkit video-sound <fixture> --stems --json` và đối chiếu [Benchmark-and-Test150.md](../../../../Docs/Evidence/EPIC-054/Benchmark-and-Test150.md). | Có bằng chứng tái lập cho tiêu chí EPIC-054 AC1–AC5. | Commit `676570bf` | PASS (synthetic + owner waiver cho phần phim thật, 2026-12-25) |

- **Independent review:** Chờ rà độc lập khi có đầu ra.

