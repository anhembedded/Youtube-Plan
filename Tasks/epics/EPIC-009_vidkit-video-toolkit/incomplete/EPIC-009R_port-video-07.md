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
Bắt đầu 2026-11-12. **Đã có (D-079, D-080, D-081):** dự án `VP-001_en` và `VP-002_vi` ở `produce/` của video 07; **video 07 đã dựng lại bằng vidkit** (72,5 s, 1080 × 1920, 8 cảnh theo kịch bản và giọng, mười bốn hiệu ứng, phụ đề, giọng và tiếng động; 119 ms mỗi khung, 4 phút 53 giây cả lệnh; lint sạch, kiểm tệp khớp); báo cáo khả thi ở `produce/VP-001_en/Feasibility.md` (đã làm được, phải làm tay, bảy chỗ còn thiếu). Mới trong kit: `audio` (đọc SRT, đọc lời trong kịch bản, gióng cảnh theo từng từ), lớp phụ đề FX-14, lệnh `video-build`, bộ dựng cảnh từ dữ liệu có sổ đăng ký hiệu ứng, dòng nguồn tự thu nhỏ, quy tắc chồng chữ không tính hai cảnh đang dissolve. **Việc kế tiếp:** owner xem video; sửa bảy chỗ của báo cáo theo thứ tự owner chọn (tiêu đề tràn khung, thẻ che phụ đề, khung chia đôi cùng tỉ lệ, mốc thời gian, lệnh dựng một khung); rà soát độc lập nhóm P, Q, R (D-070); chín lỗi cũ thành test hồi quy còn lại khi `qa` đầy đủ (EPIC-009T); ghi Notes, đóng task.
