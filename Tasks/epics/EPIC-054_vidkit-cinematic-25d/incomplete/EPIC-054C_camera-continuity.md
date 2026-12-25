# EPIC-054C — Validator camera dựa trên transform khi render

**Status:** 🟡 In progress  
**Task type:** Execution  
**Reasoning demand:** High  
**Readiness:** Blocked — Chờ kết quả phụ thuộc và khóa đầu vào trước khi giao thực thi.  
**Risk:** 🔴  
**Size:** M  
**Epic:** [EPIC-054](../README.md)  
**Depends on:** [EPIC-054B](../completed/EPIC-054B_design-contract.md)

## 1. Context and problem

Mục tiêu và điều kiện nghiệm thu nằm ở [đánh giá spec](../../../../Docs/Project-Management/Initiation-phase/De-risk/Vidkit-Cinematic-25D-Spec-Assessment.md). Task này phụ trách EPIC-054 AC2.

### 1.3 Required inputs

| Đầu vào | Phạm vi | Vai trò | Baseline |
| :--- | :--- | :--- | :--- |
| [SRC-692](../../../../Docs/Evidence/SRC-692.txt) | §3, §7–9 | Authoritative cho yêu cầu, Reference cho phép đo chưa tái lập | Spec owner gửi |

### 1.4 Scope

- **In-scope:** Dùng một bộ đánh giá transform cho lint lẫn render. Gom continuation run theo master và ý đồ cắt, xuất mẫu scale/focal/parallax và đạo hàm tại biên. Kiểm jump, reverse, velocity, phase, override có lý do. Giữ legacy QA opt-out.
- **Invariants to preserve:** Timeline cũ dùng đường mặc định hiện có. Kịch bản, take, storyboard và nhạc/tiếng ending đọc từ các nguồn đã khóa. Chỉ công bố số đo khi có file và phương pháp đối chiếu.
- **Out-of-scope:** Dựng cả phim, chuyển Drive và phát hành.

## 3. Acceptance criteria

- [ ] 1. EPIC-054 AC2. Fixture PASS cho split liên tục và cut có động cơ. Fixture FAIL gọi đúng timestamp cho pop, đảo hướng, lệch velocity và parallax. Test150 đích 0 lỗi ngoài chủ đích.

## 4. Approach

### 4.1 Selected solution

Phương án dự kiến theo phạm vi trên. Khóa thiết kế, file/symbol, test command và nhánh xử lý ngoại lệ sau khi phụ thuộc hoàn tất.

### 4.2 Execution plan

| Bước | Đối tượng | Hành động | Kết quả |
| :--- | :--- | :--- | :--- |
| 1 | Đầu ra task phụ thuộc và phần spec dẫn ở §1.3 | Dùng một bộ đánh giá transform cho lint lẫn render. Gom continuation run theo master và ý đồ cắt, xuất mẫu scale/focal/parallax và đạo hàm tại biên. Kiểm jump, reverse, velocity, phase, override có lý do. Giữ legacy QA opt-out. | project/core/qa và báo cáo camera có plot |

### 4.3 Conditional handling and stop conditions

Khi thiếu nguồn chuẩn, tách phần phép thử synthetic có thể làm khỏi tiêu chí video thật còn mở. Báo lỗi thiết kế và cập nhật hợp đồng trước khi đổi cách triển khai.

## 5. Output

project/core/qa và báo cáo camera có plot.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đối chiếu tiêu chí §3 với bộ phép thử và file/hash đã chốt bởi nhiệm vụ upstream. | Có bằng chứng tái lập cho tiêu chí EPIC-054 AC2. | Not done | Not done |

- **Independent review:** Chờ rà độc lập khi có đầu ra.


## Resume

- **Đã làm:** `camera.easing: linear`, `cinematic_continuity.py`; rà độc lập lượt 1 (`REVISE`), đã sửa unwrap `_inner` cho layer bị decorator bọc. `126/126` test liên quan xanh.
- **Còn thiếu (từ rà độc lập C):** tự động gom nhóm theo `master_id` kể cả khi không khai `camera.continuity`, kiểm đảo hướng giữa clip khi chạm biên, đồng nhất `camera_seconds` cho `smooth`, kiểm vận tốc parallax, tích hợp lint + xuất motion plot và fixture PASS/FAIL timestamp.
- **Tiếp theo:** mở rộng `cinematic_continuity.py` + motion plot, chạy rà độc lập lượt 2.
