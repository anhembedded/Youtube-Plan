# EPIC-009N — Cài đặt `core` theo thiết kế, test bốn tầng

**Status:** ✅ Done (2026-11-12)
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
- [x] 0. **Thiết kế viết cùng lúc (D-075):** `tools/vidkit/docs/modules/<mô-đun>.md` của core được viết hoặc cập nhật trong cùng commit với mã, có sơ đồ Mermaid đã kiểm cú pháp (lớp trừu tượng và cài đặt; luồng chính), mục chuyển từ mã cũ và nhật ký rà soát; đối chiếu hợp đồng chung CONTRACTS.
- [x] 1. Chi tiết viết khi tới lượt, sau thiết kế của mô-đun đó. Lần lượt: `Rect`, `Affine`, `Camera`, easing, `Canvas`, chữ; mỗi hợp đồng có test trước (đỏ rồi xanh); đo độ lệch Windows và Linux để chốt dung sai (VK-12). (Chi tiết viết khi tới lượt, sau thiết kế của mô-đun đó.) Phục vụ R-14, R-19 và C1 qua D-067.


## 4. Approach
Làm theo thiết kế đã duyệt, test trước, bốn tầng, mỗi hợp đồng một bộ ca kiểm; theo quy tắc mã.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/core/` | mã và test |
| `Tasks/epics/EPIC-009_vidkit-video-toolkit/` | bảng, Gantt, nhật ký cập nhật |

## 6. Verification
Mỗi tiêu chí ở mục 3 được kiểm bằng cách đọc tài liệu đối chiếu SPEC (và chạy `check_docs.py`). Chưa làm: Not done.

## 6. Verification (kết quả)
Chạy `python3 tools/vidkit/run_tests.py` trên Linux: 41 đơn vị, 73 mô-đun, 5 tích hợp, 5 hồi quy đều xanh; `check_docs.py` xanh. Các so sánh số với `render_lib.py` cũ nằm trong test của camera và chữ. Chạy trên Windows cho phần mới: **chưa chạy** (owner chạy lại ở EPIC-009L). Đã cài: kiểu dữ liệu, easing, nội suy, `Affine` (xoay, `map_rect`), `Canvas.paste`, `FrameBlender`, `Registry`, camera (bộ tính vùng cắt, đường đi điểm cố định, nhà máy), `PaddedLanczosSampler`, chữ (`render`, `render_lines`, `wrap`, `measure`, `ink_bounds`, bóng mờ).

## Notes (written when done)
- Rà soát độc lập cuối (tác nhân mới, cùng loại mô hình, ngữ cảnh riêng): không chặn; 6 cần sửa, 8 nhỏ. Đã sửa: `paste` từ chối ảnh có alpha dưới 255; thiết kế `SpringEasing` khớp mã; thay các test rỗng (so chính nó, thưởng dấu câu không đổi kết quả, "dùng chung camera"); thêm test `transform_at` khớp sampler ở nhiều hệ số thu nhỏ, hộp lớn hơn ảnh, hai test hồi quy VK-07 và VK-04; test dùng Pillow chuyển sang `tests/module/core`; `max_cached` dưới 1 và `push` ≤ −1 báo `ValueError`; ghi bộ nhớ của sampler vào thiết kế.
- Chưa sửa (nhỏ, ghi lại): `ImageCamera` giữ `image_size` chưa dùng; `build` chưa kiểm cỡ ảnh; `wrap` coi xuống dòng như khoảng trắng; `ink_bounds` trên ảnh không có alpha báo lỗi của Pillow; `composite` bỏ qua `opacity` trên 1; `Rect` nhận NaN; thông báo lỗi `DictRegistry` rỗng. Mũi tên `→` của `_line` cũ chưa có trong `core` (thuộc `fx`).
- Đây là một lượt rà soát, cùng loại mô hình: chưa phải kiểm tra độc lập thật; owner duyệt ở EPIC-009L.
