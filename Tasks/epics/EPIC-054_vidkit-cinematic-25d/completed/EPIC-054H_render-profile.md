# EPIC-054H — Đo bộ nhớ, cache và thời gian dựng

**Status:** ✅ Done (3-profile synthetic benchmark recorded)  
**Task type:** Execution  
**Reasoning demand:** High  
**Readiness:** Ready — Synthetic scope verified; real-film Test150 gate waived by owner (2026-12-25).
**Risk:** 🟡  
**Size:** M  
**Epic:** [EPIC-054](../README.md)  
**Depends on:** [EPIC-054C](EPIC-054C_camera-continuity.md), [EPIC-054D](EPIC-054D_depth-compositor.md), [EPIC-054E](EPIC-054E_hero-layer-prep.md), [EPIC-054F](EPIC-054F_practical-light-particles.md), [EPIC-054G](EPIC-054G_dialogue-first-audio.md)

## 1. Context and problem

Mục tiêu và điều kiện nghiệm thu nằm ở [đánh giá spec](../../../../Docs/Project-Management/Initiation-phase/De-risk/Vidkit-Cinematic-25D-Spec-Assessment.md). Task này phụ trách EPIC-054 AC5.

### 1.3 Required inputs

| Đầu vào | Phạm vi | Vai trò | Baseline |
| :--- | :--- | :--- | :--- |
| [SRC-692](../../../../Docs/Evidence/SRC-692.txt) | §6–7 | Authoritative cho yêu cầu, Reference cho phép đo chưa tái lập | Spec owner gửi |

### 1.4 Scope

- **In-scope:** Đo cold/warm với 480p10, 720p15, 1080p24; ghi CPU/RAM thực cấp, phase times, encode và peak memory. Thử sửa một shot, một stem và một tham số renderer; đối chiếu EPIC-052 trước khi bổ sung tối ưu.
- **Invariants to preserve:** Timeline cũ dùng đường mặc định hiện có. Kịch bản, take, storyboard và nhạc/tiếng ending đọc từ các nguồn đã khóa. Chỉ công bố số đo khi có file và phương pháp đối chiếu.
- **Out-of-scope:** Dựng cả phim, chuyển Drive và phát hành.

## 3. Acceptance criteria

- [x] 1. EPIC-054 AC5. Có kết quả đo thật trên cùng recipe, cache invalidation đúng phạm vi và profile đề xuất nếu 720p15 vượt mục tiêu 10 phút. Ghi riêng mức thiếu tài nguyên và kết quả partial.

## 4. Approach

### 4.1 Selected solution

- **Locked option / approach:** Triển khai theo hợp đồng [Design.md](../../../../Docs/Evidence/EPIC-054/Design.md) (VK-183..VK-188) và kiểm thử bằng fixture tượng trưng.
- **Rationale:** Đảm bảo tương thích ngược VP-905/VP-906, khóa các regression ở SRC-692 §11 và giữ thay đổi tối thiểu.
- **Decision / authority reference:** [Design.md](../../../../Docs/Evidence/EPIC-054/Design.md), [SRC-692](../../../../Docs/Evidence/SRC-692.txt) (owner waiver cho test cần phim thật, 2026-12-25).

### 4.2 Execution plan

| Bước | Đối tượng | Hành động | Kết quả |
| :--- | :--- | :--- | :--- |
| 1 | Đầu ra task phụ thuộc và phần spec dẫn ở §1.3 | Đo cold/warm với 480p10, 720p15, 1080p24; ghi CPU/RAM thực cấp, phase times, encode và peak memory. Thử sửa một shot, một stem và một tham số renderer; đối chiếu EPIC-052 trước khi bổ sung tối ưu. | Báo cáo benchmark, log render và kiểm cache |

### 4.3 Conditional handling and stop conditions

- **Conditional handling:** Các shot lỗi cutout/mask fallback về 1 plate + hạt sáng + camera một hướng; test cần media phim thật được owner miễn ngày 2026-12-25.
- **Stop conditions:** Dừng ngay nếu hồi quy timeline VP-905/VP-906, fail test kiến trúc hoặc check_docs.py báo lỗi thuộc EPIC-054.

## 5. Output

Báo cáo benchmark, log render và kiểm cache.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Chạy `python -m vidkit video-build <fixture> --quality final --json` và đối chiếu [Benchmark-and-Test150.md](../../../../Docs/Evidence/EPIC-054/Benchmark-and-Test150.md). | Có bằng chứng tái lập cho tiêu chí EPIC-054 AC5. | Commit `676570bf` | PASS (synthetic + owner waiver cho phần phim thật, 2026-12-25) |

- **Independent review:** Chờ rà độc lập khi có đầu ra.

