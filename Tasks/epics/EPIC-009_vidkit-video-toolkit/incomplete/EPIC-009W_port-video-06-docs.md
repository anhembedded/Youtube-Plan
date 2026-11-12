# EPIC-009W — Mốc 5: chuyển video 06, hoàn thiện tài liệu, gỡ `render_lib.py`

**Status:** 🟡 In progress
**Source:** Owner, chat 2026-11-11: *"bạn tạo epic đã, chia từng task rồi mới làm, phải design từng module nha, các hợp đồng với từng module nữa"*
**Risk:** 🔴 — đổi mã làm hình hay âm thanh lệch bản đang dùng; chặn bằng ảnh vàng và test hồi quy
**Size:** L — mã, test bốn tầng và đo; chi tiết sau khi duyệt thiết kế
**Epic:** [EPIC-009](../README.md)
**Gate:** Implement
**Depends on:** EPIC-009V

---

## 1. Context and problem

### 1.1 Context
Chi tiết viết khi tới lượt, sau thiết kế của mô-đun đó. Video 06 dựng lại bằng vidkit, hình không đổi; tài liệu sử dụng; cập nhật hướng dẫn dựng video `produce-video`; gỡ `render_lib.py` khi không còn ai gọi. Nguồn: [SPEC](../../../../tools/vidkit/docs/SPEC.md), [SAD](../../../../tools/vidkit/docs/SAD.md), [quy tắc mã](../../../../.agents/rules/vidkit-code-rules.md), D-067, D-068, D-069.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Mã hiện nay chưa đạt chuẩn mô-đun, tiêm phụ thuộc và test bốn tầng của D-069 | Trạng thái chung, hàm đóng và thiếu test | R-14, C1, D-069 |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Yêu cầu phục vụ được phủ | Mỗi Toàn bộ yêu cầu mức B có hợp đồng và ca kiểm có tên | PRB-1 |
| CR-2 | Test bốn tầng | Có kế hoạch hoặc có test chạy ở cả bốn tầng, hoặc ghi lý do không áp dụng | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. Chi tiết viết khi tới lượt, sau thiết kế của mô-đun đó. Video 06 dựng lại bằng vidkit, hình không đổi; tài liệu sử dụng; cập nhật hướng dẫn dựng video `produce-video`; gỡ `render_lib.py` khi không còn ai gọi. (Chi tiết viết khi tới lượt, sau thiết kế của mô-đun đó.) Phục vụ R-14, R-19 và C1 qua D-067.
- [ ] 2. Rà soát độc lập cho nhóm task V, W (khép mốc 5): một lượt đọc và chạy riêng, không phải người viết mã, kiểm mã theo thiết kế đã duyệt, quy tắc mã và bốn tầng test; phát hiện chặn đã sửa; kết quả ghi ở mục Notes của task này (D-070).


## 4. Approach
Làm theo thiết kế đã duyệt, test trước, bốn tầng, mỗi hợp đồng một bộ ca kiểm; theo quy tắc mã.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/, .agents/skills/produce-video/` | mã và test |
| `Tasks/epics/EPIC-009_vidkit-video-toolkit/` | bảng, Gantt, nhật ký cập nhật |

## 6. Verification
Mỗi tiêu chí ở mục 3 được kiểm bằng cách đọc tài liệu đối chiếu SPEC (và chạy `check_docs.py`). Chưa làm: Not done.

## Resume
Bắt đầu 2026-11-12 (sau khi owner duyệt EPIC-009L). **Đã có:** hai dự án video 06 `VP-003_en` và `VP-004_vi` (`produce/` của `crowned-buddha-altarpiece-2026`): `project.json`, `README.md`, `scenes.json` tám cảnh khai theo kịch bản 0.5.0 (hộp camera đọc từ ảnh, chữ Việt qua `$lang` lấy từ kịch bản Việt, `phrases.vi`), có trong `Videos/README.md`; kiểm trên bản sao tạm với giọng tổng hợp (không vào repo): lint sạch ở cả hai ngôn ngữ, mọi cụm `say` tìm thấy, bảng khung xem được. Tài liệu: `USAGE.md`, hướng dẫn dựng video `produce-video` trỏ tới `video-make`, README các dự án video 07 cập nhật, [D-083](../../../../Docs/Decisions/D-083_vidkit-retire-render-lib.md) đề xuất cách gỡ `render_lib.py` (chờ owner). **Chặn, cần owner:** (1) giọng và phụ đề cho kịch bản 0.5.0 (hiện `clips/VA-07_voice.mp3` là của bản 0.4.3) và bản Việt; (2) bản đồ `VA-03`: ảnh hiện vẽ đường ranh giới giữa các nước và nhãn CAMBODIA, VIETNAM, trái D-022; gói ngách AMN-8 từ chối dựng SC-6 (`MAP-LAYER`) cho tới khi có bản đồ chỉ có đường bờ biển (kịch bản mới cũng đổi điểm đến thành vùng TP. Hồ Chí Minh); (3) hàng `VA-02` của sổ tài sản (đồ họa thước, nay là FX-04) không có tệp: ghi "bỏ" hoặc nêu tệp; (4) D-083. **Việc kế tiếp sau khi có giọng và bản đồ:** `video-subtitles`, chỉnh mốc thẻ SC-5 (độ lệch giây đặt thử) và hộp bằng `video-frame`, `video-make` cả hai bản, rồi sửa guard và gỡ công cụ cũ theo D-083; rà soát độc lập nhóm V, W; ghi Notes, đóng task.
