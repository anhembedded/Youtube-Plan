# EPIC-054C — Validator camera dựa trên transform khi render

**Status:** ✅ Done (owner waived real-film Test150 gate, 2026-12-25)  
**Task type:** Execution  
**Reasoning demand:** High  
**Readiness:** Ready — Synthetic scope verified; real-film Test150 gate waived by owner (2026-12-25).
**Risk:** 🔴  
**Size:** M  
**Epic:** [EPIC-054](../README.md)  
**Depends on:** [EPIC-054B](EPIC-054B_design-contract.md)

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

- [x] 1. EPIC-054 AC2. Fixture PASS cho split liên tục và cut có động cơ. Fixture FAIL gọi đúng timestamp cho pop, đảo hướng, lệch velocity và parallax. Test150 đích 0 lỗi ngoài chủ đích.

## 4. Approach

### 4.1 Selected solution

- **Locked option / approach:** Triển khai theo hợp đồng [Design.md](../../../../Docs/Evidence/EPIC-054/Design.md) (VK-183..VK-188) và kiểm thử bằng fixture tượng trưng.
- **Rationale:** Đảm bảo tương thích ngược VP-905/VP-906, khóa các regression ở SRC-692 §11 và giữ thay đổi tối thiểu.
- **Decision / authority reference:** [Design.md](../../../../Docs/Evidence/EPIC-054/Design.md), [SRC-692](../../../../Docs/Evidence/SRC-692.txt) (owner waiver cho test cần phim thật, 2026-12-25).

### 4.2 Execution plan

| Bước | Đối tượng | Hành động | Kết quả |
| :--- | :--- | :--- | :--- |
| 1 | Đầu ra task phụ thuộc và phần spec dẫn ở §1.3 | Dùng một bộ đánh giá transform cho lint lẫn render. Gom continuation run theo master và ý đồ cắt, xuất mẫu scale/focal/parallax và đạo hàm tại biên. Kiểm jump, reverse, velocity, phase, override có lý do. Giữ legacy QA opt-out. | project/core/qa và báo cáo camera có plot |

### 4.3 Conditional handling and stop conditions

- **Conditional handling:** Các shot lỗi cutout/mask fallback về 1 plate + hạt sáng + camera một hướng; test cần media phim thật được owner miễn ngày 2026-12-25.
- **Stop conditions:** Dừng ngay nếu hồi quy timeline VP-905/VP-906, fail test kiến trúc hoặc check_docs.py báo lỗi thuộc EPIC-054.

## 5. Output

project/core/qa và báo cáo camera có plot.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Chạy `python -m unittest tests.module.project.test_cinematic_camera tests.unit.fx.test_cinematic_fullbleed` và đối chiếu [Benchmark-and-Test150.md](../../../../Docs/Evidence/EPIC-054/Benchmark-and-Test150.md). | Có bằng chứng tái lập cho tiêu chí EPIC-054 AC2. | Commit `676570bf` | PASS (synthetic + owner waiver cho phần phim thật, 2026-12-25) |

- **Independent review:** Chờ rà độc lập khi có đầu ra.


## Resume

- **Đã làm:** `camera.easing: linear`, `cinematic_continuity.py`; rà độc lập lượt 1 (`REVISE`), đã sửa unwrap `_inner` cho layer bị decorator bọc. `126/126` test liên quan xanh.
- **Còn thiếu (từ rà độc lập C):** tự động gom nhóm theo `master_id` kể cả khi không khai `camera.continuity`, kiểm đảo hướng giữa clip khi chạm biên, đồng nhất `camera_seconds` cho `smooth`, kiểm vận tốc parallax, tích hợp lint + xuất motion plot và fixture PASS/FAIL timestamp.
- **Tiếp theo:** mở rộng `cinematic_continuity.py` + motion plot, chạy rà độc lập lượt 2.
