# EPIC-009O — Cài đặt `scene`, `media` và `render` theo thiết kế

**Status:** 🟡 In progress
**Source:** Owner, chat 2026-11-11: *"bạn tạo epic đã, chia từng task rồi mới làm, phải design từng module nha, các hợp đồng với từng module nữa"*
**Risk:** 🟡 — đổi mã làm hình hay âm thanh lệch bản đang dùng; chặn bằng ảnh vàng và test hồi quy
**Size:** L — mã, test bốn tầng và đo; chi tiết sau khi duyệt thiết kế
**Epic:** [EPIC-009](../README.md)
**Gate:** Implement
**Depends on:** EPIC-009M, EPIC-009C, EPIC-009N

---

## 1. Context and problem

### 1.1 Context
Chi tiết viết khi tới lượt, sau thiết kế của mô-đun đó. Gồm: `Layer`, `Scene`, `FnLayer`, `Sequence`, sổ đăng ký, bộ test hợp đồng; bộ cài ffmpeg; dựng một khung và dựng cảnh ra tệp. Đo cách đẩy khung (ống hay tệp tạm) và ghi vào D-nnn nếu cần. Nguồn: [SPEC](../../../../tools/vidkit/docs/SPEC.md), [SAD](../../../../tools/vidkit/docs/SAD.md), [quy tắc mã](../../../../.agents/rules/vidkit-code-rules.md), D-067, D-068, D-069.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Mã hiện nay chưa đạt chuẩn mô-đun, tiêm phụ thuộc và test bốn tầng của D-069 | Trạng thái chung, hàm đóng và thiếu test | R-14, C1, D-069 |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Yêu cầu phục vụ được phủ | Mỗi VK-01, VK-02, VK-03, VK-10, VK-11, VK-34, VK-47 có hợp đồng và ca kiểm có tên | PRB-1 |
| CR-2 | Test bốn tầng | Có kế hoạch hoặc có test chạy ở cả bốn tầng, hoặc ghi lý do không áp dụng | PRB-1 |

## 3. Acceptance criteria
- [ ] 0. **Thiết kế viết cùng lúc (D-075):** `tools/vidkit/docs/modules/<mô-đun>.md` của scene, media, render được viết hoặc cập nhật trong cùng commit với mã, có sơ đồ Mermaid đã kiểm cú pháp (lớp trừu tượng và cài đặt; luồng chính), mục chuyển từ mã cũ và nhật ký rà soát; đối chiếu hợp đồng chung CONTRACTS.
- [ ] 1. Chi tiết viết khi tới lượt, sau thiết kế của mô-đun đó. Gồm: `Layer`, `Scene`, `FnLayer`, `Sequence`, sổ đăng ký, bộ test hợp đồng; bộ cài ffmpeg; dựng một khung và dựng cảnh ra tệp. Đo cách đẩy khung (ống hay tệp tạm) và ghi vào D-nnn nếu cần. (Chi tiết viết khi tới lượt, sau thiết kế của mô-đun đó.) Phục vụ R-14, R-19 và C1 qua D-067.
- [ ] 2. Rà soát độc lập cho nhóm task M, N, O: một lượt đọc và chạy riêng, không phải người viết mã, kiểm mã theo thiết kế đã duyệt, quy tắc mã và bốn tầng test; phát hiện chặn đã sửa; kết quả ghi ở mục Notes của task này (D-070).


## 4. Approach
Làm theo thiết kế đã duyệt, test trước, bốn tầng, mỗi hợp đồng một bộ ca kiểm; theo quy tắc mã.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/scene/, media/, render/` | mã và test |
| `Tasks/epics/EPIC-009_vidkit-video-toolkit/` | bảng, Gantt, nhật ký cập nhật |

## 6. Verification
Mỗi tiêu chí ở mục 3 được kiểm bằng cách đọc tài liệu đối chiếu SPEC (và chạy `check_docs.py`). Chưa làm: Not done.

## Resume
Bắt đầu 2026-11-12. **Nhóm 1 (`scene`) và nhóm 2 (`media`) xong và đã đẩy.** `scene`: lịch cảnh, `SequentialScene`, `DissolveLayer`, `FnLayer`, siêu dữ liệu `Layer`, `modules/scene.md` v0.3. `media`: `EncodeProfile` (sample, final), `CommandBuilder` và `FfmpegCommandBuilder` (thuần, đường dẫn `/`), `FfmpegEncoder` nhận hồ sơ và bộ dựng lệnh; `modules/media.md` v0.1 có hai sơ đồ Mermaid đã kiểm; đo ống `rawvideo` (khung giống hệt, một máy: 0,87 s cho 90 khung 1080 × 1920, ống không phải nút cổ chai, số với nội dung thật chờ EPIC-009R). Bốn tầng xanh: 59 đơn vị, 99 mô-đun, 7 tích hợp, 5 hồi quy; `check_docs.py` xanh. VK-10 và VK-32 ra khỏi `PENDING` (VK-32 mới phủ phần mức chất lượng; tiến độ và dựng song song còn thiếu, nằm ở `render`). **Từ D-076 và D-077:** lõi không có giả định của kênh (test `test_no_hard_assumptions.py`, bố cục chữ theo khổ tham chiếu của `Theme`, ảnh nạp không có trần mặc định, lệnh demo nhận `--width --height --fps`); giả định của ngách sẽ nằm trong gói ngách (EPIC-009V). **Việc kế tiếp:** nhóm 3 `render` (`modules/render.md` mới: dựng một khung VK-02, dựng cảnh ra tệp, tiến độ và song song VK-32, kiểm 50 MiB ở đâu), các test còn thiếu của `scene` (`Registry` VK-14, ca tích hợp hai cảnh có `Join`, khung vàng `Crossfade`), `EncoderContract` khi có cài đặt thứ hai, rà soát độc lập cho M, N, O (D-070), Notes, đóng task.
