# EPIC-054H — Đo bộ nhớ, cache và thời gian dựng

**Status:** 🔵 Backlog  
**Task type:** Execution  
**Reasoning demand:** High  
**Readiness:** Blocked — Chờ kết quả phụ thuộc và khóa đầu vào trước khi giao thực thi.  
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

- [ ] 1. EPIC-054 AC5. Có kết quả đo thật trên cùng recipe, cache invalidation đúng phạm vi và profile đề xuất nếu 720p15 vượt mục tiêu 10 phút. Ghi riêng mức thiếu tài nguyên và kết quả partial.

## 4. Approach

### 4.1 Selected solution

Phương án dự kiến theo phạm vi trên. Khóa thiết kế, file/symbol, test command và nhánh xử lý ngoại lệ sau khi phụ thuộc hoàn tất.

### 4.2 Execution plan

| Bước | Đối tượng | Hành động | Kết quả |
| :--- | :--- | :--- | :--- |
| 1 | Đầu ra task phụ thuộc và phần spec dẫn ở §1.3 | Đo cold/warm với 480p10, 720p15, 1080p24; ghi CPU/RAM thực cấp, phase times, encode và peak memory. Thử sửa một shot, một stem và một tham số renderer; đối chiếu EPIC-052 trước khi bổ sung tối ưu. | Báo cáo benchmark, log render và kiểm cache |

### 4.3 Conditional handling and stop conditions

Khi thiếu nguồn chuẩn, tách phần phép thử synthetic có thể làm khỏi tiêu chí video thật còn mở. Báo lỗi thiết kế và cập nhật hợp đồng trước khi đổi cách triển khai.

## 5. Output

Báo cáo benchmark, log render và kiểm cache.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đối chiếu tiêu chí §3 với bộ phép thử và file/hash đã chốt bởi nhiệm vụ upstream. | Có bằng chứng tái lập cho tiêu chí EPIC-054 AC5. | Not done | Not done |

- **Independent review:** Chờ rà độc lập khi có đầu ra.

