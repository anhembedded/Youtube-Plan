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
Bắt đầu 2026-11-12. **Ba nhóm cài đặt xong và đã đẩy:** `scene` (lịch cảnh, `SequentialScene`, `DissolveLayer`, `FnLayer`, siêu dữ liệu `Layer`), `media` (hồ sơ chất lượng, bộ dựng lệnh thuần), `render` (`frame`, `frames`, tiến độ và ms mỗi khung, `ParallelSceneRenderer`, `Stopwatch`, `RenderError`); thiết kế `scene.md` v0.3, `media.md` v0.1, `render.md` v0.1 (sơ đồ Mermaid đã kiểm). Từ D-076 và D-077: lõi không có giả định của kênh (test `test_no_hard_assumptions.py`); giả định ngách sẽ là gói ngách (EPIC-009V). Bốn tầng xanh: 59 đơn vị, 109 mô-đun, 9 tích hợp, 5 hồi quy; `check_docs.py` xanh. VK-02 ra khỏi `PENDING`. **Số đo thật (4 nhân, một cảnh đơn, ảnh 3400 × 4800, 1080 × 1920):** 274 ms mỗi khung tuần tự, 88 ms với bốn tiến trình (nhanh gấp 3,1); ngoại suy video 10 phút khoảng 82 phút tuần tự hay 26 phút bốn tiến trình (chưa đo, một máy, cảnh đơn giản). Số tiến trình dựng mặc định là số nhân trừ một (owner, 2026-11-12; `workers_for`, cờ `--workers` ghi đè; 4 test). **Các test còn thiếu đã làm (2026-11-12):** VK-14 (`Registry`), tích hợp hai cảnh có `Join`, `SceneContract`, hợp đồng của `SceneRenderer` và `Encoder` (VK-47, tự tìm cài đặt); khung vàng `Crossfade` thay bằng giá trị chính xác (scene.md 7b). **Việc còn lại để đóng EPIC-009O:** rà soát độc lập cho M, N, O (D-070), sửa theo rà soát, ghi Notes, đóng task. Phần VK-32 còn thiếu: không còn (tiến độ, song song, hai mức chất lượng đã có test).
