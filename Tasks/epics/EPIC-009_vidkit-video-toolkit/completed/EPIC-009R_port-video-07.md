# EPIC-009R — Mốc 1: dựng lại video 07 bằng vidkit (thử tính khả thi), đo tốc độ

**Status:** ✅ Done (2026-11-12)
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
- [x] 1. **Dựng lại video 07 bằng vidkit (D-081)** từ dự án `VP-001`: cảnh khai báo bằng dữ liệu, hiệu ứng FX mới, phụ đề, giọng và tiếng động đúng chỗ; qua lint (VK-28) và kiểm tệp; chín lỗi đã biết thành test hồi quy (VK-48); đo thời gian dựng, ghi vào Results của video; **báo cáo khả thi** (đã làm được, phải làm tay, còn thiếu) trong Notes. Phục vụ R-14, R-19, C1 qua D-067, D-081.
- [x] 2. Rà soát độc lập cho nhóm task P, Q, R (khép mốc 1): một lượt đọc và chạy riêng, không phải người viết mã, kiểm mã theo thiết kế đã duyệt, quy tắc mã và bốn tầng test; phát hiện chặn đã sửa; kết quả ghi ở mục Notes của task này (D-070).


## 4. Approach
Làm theo thiết kế đã duyệt, test trước, bốn tầng, mỗi hợp đồng một bộ ca kiểm; theo quy tắc mã.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/tests/regression/, Docs/Niches/AMN-8_Museum-Object-Stories/Videos/dong-son-short-sword-2026/` | mã và test |
| `Tasks/epics/EPIC-009_vidkit-video-toolkit/` | bảng, Gantt, nhật ký cập nhật |

## 6. Verification
Mỗi tiêu chí ở mục 3 được kiểm bằng cách đọc tài liệu đối chiếu SPEC (và chạy `check_docs.py`). Chưa làm: Not done.

## 6. Verification (kết quả)
Bốn tầng test xanh trên Linux (64 đơn vị, 222 mô-đun, 20 tích hợp, 9 hồi quy). Video 07 dựng lại bằng vidkit từ `VP-001_en`: 72,5 s, 1080 × 1920, 30 fps, tám cảnh theo giọng, mười lăm hiệu ứng (FX-01 đến FX-15), phụ đề, giọng và tiếng động; 124 ms mỗi khung (3 tiến trình, máy 4 nhân), cả lệnh 5 phút 5 giây; tệp 10,6 MB; độ lớn đo −14,0 LUFS; lint sạch, kiểm tệp khớp. Báo cáo khả thi: `Docs/Niches/AMN-8_Museum-Object-Stories/Videos/dong-son-short-sword-2026/produce/VP-001_en/Feasibility.md` (bảy chỗ thiếu đã sửa, hai chỗ sửa một phần). Owner đã xem video và chấp nhận (chat 2026-11-12). **Chưa kiểm:** Windows và CI chưa chạy lần nào; đỉnh thật của video chưa đo (chỉ đo trên tín hiệu thử); video chưa xem liền mạch bởi người ngoài.

## Notes (written when done)
- **Rà soát độc lập (D-070):** tác nhân mới, cùng loại mô hình, ngữ cảnh riêng, đột biến 20 dòng. **Ba chặn, đã sửa:** (1) lint hình đứng không bao giờ bắn khi có phụ đề vì `SubtitleLayer.moving` là `True` ("lint sạch" của video thật không chứng minh gì về hình đứng); nay `False` và có test hồi quy; (2) trình dựng video, bộ giải thời điểm, nhà máy lớp và `video-frame` chưa có test trực tiếp (đột biến mức tiếng động, độ lệch phụ đề và `plus` còn sống); nay có `test_video_builder.py` (thời điểm và mức tiếng động, phụ đề theo đồng hồ cảnh, `say`/`plus`/`end`) và test tích hợp `video-frame`; (3) lỗi trong `scenes.json` ném lỗi Python thô; nay mọi sai sót (JSON hỏng, thiếu khóa, tên ảnh, camera, tiếng động, cảnh không có trong kịch bản, sai thứ tự, giá trị ngoài miền) là `VidkitError` nêu tệp và cảnh, kèm cách sửa. **Cần sửa, đã sửa:** `SplitCompare` kiểm độ dài `real_widths` và `labels`; `Timeline` tính vùng chiếm theo khung, ngắt dòng và báo lỗi bằng `VidkitError`; mili giây của SRT đọc như phân số (`,5` là 0,5 s); ô kịch bản có `\|` và thẻ dính liền chữ; cảnh không có lời, tên cảnh trùng và lỗi lệch chữ nêu cảnh và giây; `video-frame` từ chối giây ngoài video và tên tệp đến mili giây; đường `repo:` không ra ngoài kho; thời điểm tiếng động âm là lỗi; `compose_video` không còn tham số thừa và lấy tên ngách từ dự án; giá trị mặc định ghi nguồn; hai thẻ kiểm yếu (BOM, vị trí dòng cuối phụ đề) làm chặt lại.
- **Sáu lỗi cũ có test hồi quy (VK-48):** thêm ba (đèn rọi lệch theo camera, khung gần đen ở chỗ nối cảnh, dòng nguồn bị phụ đề che). Ba lỗi còn lại (đoạn lặng sau khi cắt, phụ đề cũ, đường dẫn có gạch chéo ngược trong tệp kê) chưa có mã để viết test: theo dõi trong `KNOWN_DEFECTS` cho EPIC-009S và EPIC-009U.
- **Chưa làm, theo dõi:** VK-23 (nhạc nền dưới giọng, mã `SFX-nn`; mới có chuẩn hóa độ lớn) và VK-24 (làm lại phụ đề khi cũ hơn giọng; cần công cụ nhận dạng giọng, owner quyết định) ở EPIC-009S; vùng chiếm của vòng sáng FX-09 chưa tính vào `bounds`; lấy mẫu chồng chữ theo bước 0,25 s có thể bỏ sót phụ đề ngắn hơn bước; `STILL_SECONDS` và `LUMA_FLOOR` còn là hằng của lệnh cho tới khi gói ngách (EPIC-009V, D-077); mẫu `FocusCropPlanner` chưa có tham số trong dữ liệu.
- Một lượt rà soát cùng loại mô hình, chưa phải kiểm tra độc lập thật; lượt kiểm tra của owner ở EPIC-009L.
