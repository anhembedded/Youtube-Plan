# EPIC-009N — Cài đặt `core` theo thiết kế, test bốn tầng

**Status:** 🟡 In progress
**Source:** Owner, chat 2026-11-11: *"bạn tạo epic đã, chia từng task rồi mới làm, phải design từng module nha, các hợp đồng với từng module nữa"*
**Risk:** 🟡 — đổi mã làm hình hay âm thanh lệch bản đang dùng; chặn bằng ảnh vàng và test hồi quy
**Size:** L — mã, test bốn tầng và đo; chi tiết sau khi duyệt thiết kế
**Epic:** [EPIC-009](../README.md)
**Gate:** Implement
**Depends on:** EPIC-009M, EPIC-009B

---

## 1. Context and problem

### 1.1 Context
Chi tiết viết khi tới lượt, sau thiết kế của mô-đun đó. Lần lượt: `Rect`, `Affine`, `Camera`, easing, `Canvas`, chữ; mỗi hợp đồng có test trước (đỏ rồi xanh); đo độ lệch Windows và Linux để chốt dung sai (VK-12). Nguồn: [SPEC](../../../../tools/vidkit/docs/SPEC.md), [SAD](../../../../tools/vidkit/docs/SAD.md), [quy tắc mã](../../../../.agents/rules/vidkit-code-rules.md), D-067, D-068, D-069.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Mã hiện nay chưa đạt chuẩn mô-đun, tiêm phụ thuộc và test bốn tầng của D-069 | Trạng thái chung, hàm đóng và thiếu test | R-14, C1, D-069 |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Yêu cầu phục vụ được phủ | Mỗi VK-04, VK-05, VK-06, VK-07, VK-09, VK-12 có hợp đồng và ca kiểm có tên | PRB-1 |
| CR-2 | Test bốn tầng | Có kế hoạch hoặc có test chạy ở cả bốn tầng, hoặc ghi lý do không áp dụng | PRB-1 |

## 3. Acceptance criteria
- [ ] 0. **Thiết kế viết cùng lúc (D-075):** `tools/vidkit/docs/modules/<mô-đun>.md` của core được viết hoặc cập nhật trong cùng commit với mã, có sơ đồ Mermaid đã kiểm cú pháp (lớp trừu tượng và cài đặt; luồng chính), mục chuyển từ mã cũ và nhật ký rà soát; đối chiếu hợp đồng chung CONTRACTS.
- [ ] 1. Chi tiết viết khi tới lượt, sau thiết kế của mô-đun đó. Lần lượt: `Rect`, `Affine`, `Camera`, easing, `Canvas`, chữ; mỗi hợp đồng có test trước (đỏ rồi xanh); đo độ lệch Windows và Linux để chốt dung sai (VK-12). (Chi tiết viết khi tới lượt, sau thiết kế của mô-đun đó.) Phục vụ R-14, R-19 và C1 qua D-067.


## 4. Approach
Làm theo thiết kế đã duyệt, test trước, bốn tầng, mỗi hợp đồng một bộ ca kiểm; theo quy tắc mã.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/core/` | mã và test |
| `Tasks/epics/EPIC-009_vidkit-video-toolkit/` | bảng, Gantt, nhật ký cập nhật |

## 6. Verification
Mỗi tiêu chí ở mục 3 được kiểm bằng cách đọc tài liệu đối chiếu SPEC (và chạy `check_docs.py`). Chưa làm: Not done.

## Resume
Bắt đầu 2026-11-12 (D-075: mã và thiết kế `modules/core.md` cùng lúc; quy trình `develop-vidkit`). Thứ tự: kiểu dữ liệu (`Span`, `Rect`, camera, chữ), easing và nội suy, `Affine` (xoay, `map_rect`), `Canvas.paste`, `FrameBlender`, `Registry`, camera (`FocusCropPlanner`, `FixedPointCropPath`, `ImageCamera`, `PlannedCameraFactory`), `PaddedLanczosSampler`, chữ (`TextStyle`, `wrap`, `measure`, `render_lines`). Mỗi nhóm: test đỏ, mã, bốn tầng xanh, cập nhật `core.md`. Nhóm đã xong: kiểu dữ liệu, easing và nội suy, `Affine`, `Canvas.paste`, `FrameBlender`, `Registry`, camera (có kiểm so với `render_lib.py` cũ; khóa trùng thời gian giữ hành vi cũ), `PaddedLanczosSampler` (bốn tầng xanh: 48 đơn vị, 51 mô-đun, 5 tích hợp, 3 hồi quy). Chữ cũng xong (`render`, `render_lines`, `wrap`, `measure`, `ink_bounds`, bóng mờ, test tất định VK-12; lớp `fx` đã dùng `TextStyle`; test Pillow nằm ở `tests/module/core`; `core.md` đã cập nhật; 46 đơn vị, 64 mô-đun, 5 tích hợp, 3 hồi quy xanh). Còn lại: rà soát độc lập `core` (tác nhân mới, tối đa hai vòng), ghi Notes, đóng task, cập nhật bảng.
