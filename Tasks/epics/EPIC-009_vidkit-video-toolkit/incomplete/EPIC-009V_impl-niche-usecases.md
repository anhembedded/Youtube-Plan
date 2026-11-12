# EPIC-009V — Mốc 4: cài đặt `niche` và năm tình huống mẫu, bản đồ

**Status:** 🔵 Backlog
**Source:** Owner, chat 2026-11-11: *"bạn tạo epic đã, chia từng task rồi mới làm, phải design từng module nha, các hợp đồng với từng module nữa"*
**Risk:** 🟡 — đổi mã làm hình hay âm thanh lệch bản đang dùng; chặn bằng ảnh vàng và test hồi quy
**Size:** L — mã, test bốn tầng và đo; chi tiết sau khi duyệt thiết kế
**Epic:** [EPIC-009](../README.md)
**Gate:** Implement
**Depends on:** EPIC-009U

---

## 1. Context and problem

### 1.1 Context
Chi tiết viết khi tới lượt, sau thiết kế của mô-đun đó. Hồ sơ AMN-8 và năm tình huống có ví dụ chạy và test. Nguồn: [SPEC](../../../../tools/vidkit/docs/SPEC.md), [SAD](../../../../tools/vidkit/docs/SAD.md), [quy tắc mã](../../../../.agents/rules/vidkit-code-rules.md), D-067, D-068, D-069.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Mã hiện nay chưa đạt chuẩn mô-đun, tiêm phụ thuộc và test bốn tầng của D-069 | Trạng thái chung, hàm đóng và thiếu test | R-14, C1, D-069 |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Yêu cầu phục vụ được phủ | Mỗi VK-17, VK-36, VK-37, VK-38 có hợp đồng và ca kiểm có tên | PRB-1 |
| CR-2 | Test bốn tầng | Có kế hoạch hoặc có test chạy ở cả bốn tầng, hoặc ghi lý do không áp dụng | PRB-1 |

## 3. Acceptance criteria
- [ ] 00. **Gói ngách cắm vào được (D-077):** cơ chế đăng ký và chọn gói theo tên; gói AMN-8 chứa hồ sơ, trần 50 MiB, quy tắc dòng nguồn và chống hình đứng yên của kênh hiện nay; các ngoại lệ tương ứng trong `test_no_hard_assumptions.py` bị xóa; một gói giả thứ hai (khổ ngang, không có dòng nguồn) dựng được video mà không sửa mã nào có sẵn (test).
- [ ] 0. **Thiết kế viết cùng lúc (D-075):** `tools/vidkit/docs/modules/<mô-đun>.md` của niche được viết hoặc cập nhật trong cùng commit với mã, có sơ đồ Mermaid đã kiểm cú pháp (lớp trừu tượng và cài đặt; luồng chính), mục chuyển từ mã cũ và nhật ký rà soát; đối chiếu hợp đồng chung CONTRACTS.
- [ ] 1. Chi tiết viết khi tới lượt, sau thiết kế của mô-đun đó. Hồ sơ AMN-8 và năm tình huống có ví dụ chạy và test. (Chi tiết viết khi tới lượt, sau thiết kế của mô-đun đó.) Phục vụ R-14, R-19 và C1 qua D-067.


## 4. Approach
Làm theo thiết kế đã duyệt, test trước, bốn tầng, mỗi hợp đồng một bộ ca kiểm; theo quy tắc mã.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/niche/` | mã và test |
| `Tasks/epics/EPIC-009_vidkit-video-toolkit/` | bảng, Gantt, nhật ký cập nhật |

## 6. Verification
Mỗi tiêu chí ở mục 3 được kiểm bằng cách đọc tài liệu đối chiếu SPEC (và chạy `check_docs.py`). Chưa làm: Not done.
