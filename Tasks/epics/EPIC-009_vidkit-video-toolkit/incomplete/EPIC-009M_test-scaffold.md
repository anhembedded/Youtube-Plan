# EPIC-009M — Dựng khung test bốn tầng, đối tượng giả và các test kiến trúc

**Status:** 🔵 Backlog
**Source:** Owner, chat 2026-11-11: *"bạn tạo epic đã, chia từng task rồi mới làm, phải design từng module nha, các hợp đồng với từng module nữa"*
**Risk:** 🟡 — đổi mã làm hình hay âm thanh lệch bản đang dùng; chặn bằng ảnh vàng và test hồi quy
**Size:** M — mã, test bốn tầng và đo; chi tiết sau khi duyệt thiết kế
**Epic:** [EPIC-009](../README.md)
**Gate:** Implement
**Depends on:** EPIC-009Z

---

## 1. Context and problem

### 1.1 Context
Chi tiết viết khi tới lượt, sau thiết kế của mô-đun đó. Gồm: thư mục `unit`, `module`, `integration`, `regression`, `fakes`; test quét `import` (VK-43, VK-44); test mọi `VK-nn` có test (VK-46); test công khai có docstring (VK-40); guard chạy bốn tầng (VK-41); chốt giới hạn kích thước hàm và tệp, phiên bản Python tối thiểu. Nguồn: [SPEC](../../../../tools/vidkit/docs/SPEC.md), [SAD](../../../../tools/vidkit/docs/SAD.md), [quy tắc mã](../../../../.agents/rules/vidkit-code-rules.md), D-067, D-068, D-069.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Mã hiện nay chưa đạt chuẩn mô-đun, tiêm phụ thuộc và test bốn tầng của D-069 | Trạng thái chung, hàm đóng và thiếu test | R-14, C1, D-069 |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Yêu cầu phục vụ được phủ | Mỗi VK-40, VK-41, VK-43, VK-44, VK-45, VK-46, VK-47, VK-48 có hợp đồng và ca kiểm có tên | PRB-1 |
| CR-2 | Test bốn tầng | Có kế hoạch hoặc có test chạy ở cả bốn tầng, hoặc ghi lý do không áp dụng | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. Chi tiết viết khi tới lượt, sau thiết kế của mô-đun đó. Gồm: thư mục `unit`, `module`, `integration`, `regression`, `fakes`; test quét `import` (VK-43, VK-44); test mọi `VK-nn` có test (VK-46); test công khai có docstring (VK-40); guard chạy bốn tầng (VK-41); chốt giới hạn kích thước hàm và tệp, phiên bản Python tối thiểu. (Chi tiết viết khi tới lượt, sau thiết kế của mô-đun đó.) Phục vụ R-14, R-19 và C1 qua D-067.


## 4. Approach
Hoàn thiện khung test sau skeleton: skeleton chỉ có vài ca ở mỗi tầng; task này thêm test traceability, hợp đồng và danh sách hồi quy.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/tests/, tools/vidkit/pyproject.toml hoặc tệp tương đương` | mã và test |
| `Tasks/epics/EPIC-009_vidkit-video-toolkit/` | bảng, Gantt, nhật ký cập nhật |

## 6. Verification
Mỗi tiêu chí ở mục 3 được kiểm bằng cách đọc tài liệu đối chiếu SPEC (và chạy `check_docs.py`). Chưa làm: Not done.
