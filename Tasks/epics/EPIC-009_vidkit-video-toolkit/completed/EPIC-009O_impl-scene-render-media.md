# EPIC-009O — Cài đặt `scene`, `media` và `render` theo thiết kế

**Status:** ✅ Done (2026-11-12)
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
- [x] 0. **Thiết kế viết cùng lúc (D-075):** `tools/vidkit/docs/modules/<mô-đun>.md` của scene, media, render được viết hoặc cập nhật trong cùng commit với mã, có sơ đồ Mermaid đã kiểm cú pháp (lớp trừu tượng và cài đặt; luồng chính), mục chuyển từ mã cũ và nhật ký rà soát; đối chiếu hợp đồng chung CONTRACTS.
- [x] 1. Chi tiết viết khi tới lượt, sau thiết kế của mô-đun đó. Gồm: `Layer`, `Scene`, `FnLayer`, `Sequence`, sổ đăng ký, bộ test hợp đồng; bộ cài ffmpeg; dựng một khung và dựng cảnh ra tệp. Đo cách đẩy khung (ống hay tệp tạm) và ghi vào D-nnn nếu cần. (Chi tiết viết khi tới lượt, sau thiết kế của mô-đun đó.) Phục vụ R-14, R-19 và C1 qua D-067.
- [x] 2. Rà soát độc lập cho nhóm task M, N, O: một lượt đọc và chạy riêng, không phải người viết mã, kiểm mã theo thiết kế đã duyệt, quy tắc mã và bốn tầng test; phát hiện chặn đã sửa; kết quả ghi ở mục Notes của task này (D-070).


## 4. Approach
Làm theo thiết kế đã duyệt, test trước, bốn tầng, mỗi hợp đồng một bộ ca kiểm; theo quy tắc mã.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/scene/, media/, render/` | mã và test |
| `Tasks/epics/EPIC-009_vidkit-video-toolkit/` | bảng, Gantt, nhật ký cập nhật |

## 6. Verification
Mỗi tiêu chí ở mục 3 được kiểm bằng cách đọc tài liệu đối chiếu SPEC (và chạy `check_docs.py`). Chưa làm: Not done.

## 6. Verification (kết quả)
`python3 tools/vidkit/run_tests.py` trên Linux: 60 đơn vị, 120 mô-đun, 13 tích hợp, 5 hồi quy, đều xanh; `check_docs.py` xanh. Cài `scene` (lịch cảnh, `SequentialScene`, `DissolveLayer`, `FnLayer`, siêu dữ liệu `Layer`), `media` (hồ sơ chất lượng với mức, âm thanh và khóa hình theo tham số; bộ dựng lệnh thuần; cắt ở độ dài video), `render` (một khung, một đoạn, tiến độ, ms mỗi khung, dựng song song với cửa sổ bộ nhớ, `Stopwatch`, `RenderError`), cùng D-076 (không giả định cứng, test quét) và D-077 (gói ngách, cài ở EPIC-009V); số tiến trình mặc định là số nhân trừ một. Thiết kế: `scene.md` v0.3, `media.md` v0.1, `render.md` v0.1, mỗi tệp có sơ đồ Mermaid đã kiểm. Chưa chạy trên Windows (owner chạy lại ở EPIC-009L).

## Notes (written when done)
- **Rà soát độc lập (nhóm M, N, O, D-070):** tác nhân mới, cùng loại mô hình, ngữ cảnh riêng; thử đột biến thật. Không chặn; 4 mục cần sửa, một số nhỏ. **Đã sửa:** (1) `-shortest` cắt im lặng video 3 s còn 1 s khi âm thanh ngắn hơn: nay cắt ở độ dài video, có hai test hồi quy (kèm test xóa tệp khi nguồn khung lỗi sau khi ffmpeg đã bắt đầu); (2) mức H.264, tốc độ bit âm thanh và khoảng cách khóa hình thành tham số của hồ sơ (`-g` theo fps); (3) các đột biến sống sót nay đều bị bắt (làm tròn thời gian, `-sc_threshold`, `-g`, đường dẫn Windows kiểm bằng `PureWindowsPath`, cửa sổ `2 × workers`, hủy việc đang chờ, dòng tiến độ cuối khung, thông báo cảnh ngắn hơn một khung); (5) lỗi trong tiến trình con và tiến trình bị giết thành `RenderError` nêu cảnh và khung; `frames()` kiểm ngay khi gọi. Tài liệu `scene.md` sửa ba chỗ không đúng mã (`Part` không là kiểu riêng, `known` là `and`, `span` còn là bộ đôi). Mỗi đột biến được chạy lại sau khi sửa: cả năm bị test bắt.
- **Chưa sửa (nhỏ, ghi lại):** luật "không chồng ba cảnh" chặt hơn cần thiết (`trước + sau <= khe`, thực tế chỉ cần từng phía vừa khe); không kiểm độ dài khe so với độ dài cảnh; `encode` không kiểm mỗi khung đủ `rộng × cao × 3` byte và đọc stderr sau khi ghi xong (có thể kẹt nếu ffmpeg báo lỗi hơn 64 KiB, khó xảy ra ở `-loglevel error`); `Reporter.warn` trong tiến trình con in ra màn hình của nó, không về `Reporter` của bên gọi; bộ nhớ của cửa sổ song song khoảng 700 MB với 7 tiến trình ở khổ 1080 × 1920 (đã nêu trong render.md); giá trị mặc định của lệnh demo (`30 fps`, `2 s`, hồ sơ `skeleton`) nằm ở gốc ghép nối, ghi chú trong mã (gói ngách sẽ thay ở EPIC-009V).
- Đây là một lượt rà soát cùng loại mô hình: chưa phải kiểm tra độc lập thật; owner duyệt ở EPIC-009L.
