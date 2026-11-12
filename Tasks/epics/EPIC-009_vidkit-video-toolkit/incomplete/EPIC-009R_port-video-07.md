# EPIC-009R — Mốc 1: dựng lại video 07 bằng vidkit (thử tính khả thi), đo tốc độ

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
- [ ] 1. **Dựng lại video 07 bằng vidkit (D-081)** từ dự án `VP-001`: cảnh khai báo bằng dữ liệu, hiệu ứng FX mới, phụ đề, giọng và tiếng động đúng chỗ; qua lint (VK-28) và kiểm tệp; chín lỗi đã biết thành test hồi quy (VK-48); đo thời gian dựng, ghi vào Results của video; **báo cáo khả thi** (đã làm được, phải làm tay, còn thiếu) trong Notes. Phục vụ R-14, R-19, C1 qua D-067, D-081.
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
Bắt đầu 2026-11-12. **Đã có:** dự án `VP-001_en` và `VP-002_vi` ở `produce/` của video 07 (D-079, D-080), khai báo đầy đủ; **owner đổi tiêu chí ngày 2026-11-12 (D-081): dựng lại video bằng vidkit để thử tính khả thi, không khớp khung bản cũ**; SPEC VK-30 và mốc 1 đổi theo. **Kế hoạch, làm theo thứ tự:** (1) đọc phụ đề SRT thành các cue và tìm mốc theo lời (`audio`); (2) khai báo cảnh bằng dữ liệu trong `produce/VP-001_en/` (`scenes.json`) và bộ dựng cảnh từ dữ liệu dùng sổ đăng ký hiệu ứng (VK-14); (3) lớp chữ phụ đề (hiệu ứng mới trong danh mục FX); (4) dựng cả video: khung, trộn giọng và tiếng động, mã hóa; (5) lint, kiểm tệp, đo thời gian; (6) báo cáo khả thi, rà soát độc lập (D-070), đóng task.
