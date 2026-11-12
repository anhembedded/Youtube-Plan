# EPIC-009R — Mốc 1: chuyển video 07 sang vidkit, hình không đổi, đo tốc độ

**Status:** 🟡 In progress
**Source:** Owner, chat 2026-11-11: *"bạn tạo epic đã, chia từng task rồi mới làm, phải design từng module nha, các hợp đồng với từng module nữa"*
**Risk:** 🔴 — đổi mã làm hình hay âm thanh lệch bản đang dùng; chặn bằng ảnh vàng và test hồi quy
**Size:** L — mã, test bốn tầng và đo; chi tiết sau khi duyệt thiết kế
**Epic:** [EPIC-009](../README.md)
**Gate:** Implement
**Depends on:** EPIC-009P, EPIC-009Q

---

## 1. Context and problem

### 1.1 Context
Chi tiết viết khi tới lượt, sau thiết kế của mô-đun đó. Bọc `sc1` đến `sc8` bằng `FnLayer` hoặc lớp thật; so từng giây với bản dựng 2026-11-11 (VK-30); chín lỗi đã biết thành chín test hồi quy (VK-48); đo thời gian dựng, ghi vào Results; chốt dung sai. Nguồn: [SPEC](../../../../tools/vidkit/docs/SPEC.md), [SAD](../../../../tools/vidkit/docs/SAD.md), [quy tắc mã](../../../../.agents/rules/vidkit-code-rules.md), D-067, D-068, D-069.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Mã hiện nay chưa đạt chuẩn mô-đun, tiêm phụ thuộc và test bốn tầng của D-069 | Trạng thái chung, hàm đóng và thiếu test | R-14, C1, D-069 |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Yêu cầu phục vụ được phủ | Mỗi VK-30, VK-29, VK-12, VK-32, VK-48 có hợp đồng và ca kiểm có tên | PRB-1 |
| CR-2 | Test bốn tầng | Có kế hoạch hoặc có test chạy ở cả bốn tầng, hoặc ghi lý do không áp dụng | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. Chi tiết viết khi tới lượt, sau thiết kế của mô-đun đó. Bọc `sc1` đến `sc8` bằng `FnLayer` hoặc lớp thật; so từng giây với bản dựng 2026-11-11 (VK-30); chín lỗi đã biết thành chín test hồi quy (VK-48); đo thời gian dựng, ghi vào Results; chốt dung sai. (Chi tiết viết khi tới lượt, sau thiết kế của mô-đun đó.) Phục vụ R-14, R-19 và C1 qua D-067.
- [ ] 2. Rà soát độc lập cho nhóm task P, Q, R (khép mốc 1): một lượt đọc và chạy riêng, không phải người viết mã, kiểm mã theo thiết kế đã duyệt, quy tắc mã và bốn tầng test; phát hiện chặn đã sửa; kết quả ghi ở mục Notes của task này (D-070).


## 4. Approach
Làm theo thiết kế đã duyệt, test trước, bốn tầng, mỗi hợp đồng một bộ ca kiểm; theo quy tắc mã.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/tests/regression/, Docs/Niches/AMN-8_Museum-Object-Stories/Videos/dong-son-short-sword-2026/` | mã và test |
| `Tasks/epics/EPIC-009_vidkit-video-toolkit/` | bảng, Gantt, nhật ký cập nhật |

## 6. Verification
Mỗi tiêu chí ở mục 3 được kiểm bằng cách đọc tài liệu đối chiếu SPEC (và chạy `check_docs.py`). Chưa làm: Not done.

## Resume
Bắt đầu 2026-11-12. **Đã có (D-079, D-080):** thư mục `produce/` của video 07 có hai dự án đánh số: `produce/VP-001_en/` (bản gốc) và `produce/VP-002_vi/` (bản dịch), mỗi cái có `project.json`, `README.md`; VP-001 có bảng tiến độ chuyển cảnh (SC-1 đến SC-8 đều "chưa chuyển"); mục lục dự án ở `Videos/README.md`; lệnh `python -m vidkit video-check <thư mục dự án hay thư mục video>` kiểm đầu vào, sổ tài sản và mã, cả hai dự án đều "đầy đủ"; VK-52 trong SPEC. **Việc kế tiếp:** đọc `segments.py` cũ (349 dòng) và `render_lib.py` để chuyển từng cảnh (cầu nối `FnLayer` trước, rồi lớp thật của `fx`), dựng cảnh 1 qua vidkit, so khung với bản 2026-11-11 (VK-30, dung sai đo được), đo tốc độ, ghi `Results.md`; mỗi cảnh đạt thì đổi hàng trong `vidkit/README.md`.
