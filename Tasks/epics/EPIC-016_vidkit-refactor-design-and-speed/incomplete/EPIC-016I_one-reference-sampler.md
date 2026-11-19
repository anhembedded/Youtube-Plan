# EPIC-016I — Một hình chuẩn trên mọi máy, lấy mẫu ảnh rẻ hơn, phim tư liệu không làm bẩn bộ đệm

**Status:** 🟡 In progress
**Source:** Owner, chat 2026-11-17, ghi ở [D-134](../../../../Docs/Decisions/D-134_vidkit-maintainer-and-refactor-epic.md)
**Risk:** 🔴 — quyết định ở đây định điểm ảnh của video giao; chọn sai là hình khác nhau giữa các lần dựng mà không ai biết
**Size:** M — hai bộ lấy mẫu của `core`, chỗ chọn ở `project`, `FootageLayer`, khung so sánh cho owner
**Epic:** [EPIC-016](../README.md)
**Gate:** Implement
**Depends on:** [EPIC-016A](../completed/EPIC-016A_benchmark-command-and-baseline.md) (đo trên máy owner, nơi có OpenCV và card rời)

---

## 1. Context and problem

### 1.1 Context
Lấy mẫu ảnh (cắt, phóng, thu một bức ảnh vào khung) chiếm 49 % thời gian vẽ ở dự án mẫu và 81 % ở video 07. Có hai bộ lấy mẫu: bộ Pillow (LANCZOS, ảnh vàng dựng bằng nó) và bộ OpenCV. Với `--accel auto`, máy nào cài OpenCV thì dùng bộ OpenCV, mà bộ này mặc định nội suy bậc ba dù tên là Lanczos. Hệ quả: cùng một dự án cho điểm ảnh khác nhau trên hai máy, và chưa ai quyết đường nào là hình chuẩn của video giao. Riêng `FootageLayer` tạo một `Picture` mới ở mỗi khung nên đẩy các bản chuẩn bị sẵn của ảnh tĩnh ra khỏi bộ đệm.

Đọc trước: [bản soát xét](../../../../tools/vidkit/docs/reviews/2026-11_design-and-performance.md) `PRB-10`, `PRB-13`, `PRB-15`; `modules/core.md`; [D-116](../../../../Docs/Decisions/D-116_vidkit-hardware-and-library-acceleration-with-cpu-fallback.md); task EPIC-014E.

### 1.2 Core problems (PRB-n của bản soát xét)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-10 | Hình phụ thuộc vào máy dựng | Bộ lấy mẫu được chọn theo gói có cài hay không, và hai bộ cho điểm ảnh khác nhau | O2, AC3 |
| PRB-13 | Lấy mẫu ảnh chiếm phần lớn thời gian vẽ | Mỗi khung lấy mẫu lại cả vùng nhìn bằng bộ lọc đắt nhất | C3 |
| PRB-15 | Phim tư liệu làm bẩn bộ đệm của bộ lấy mẫu | Khóa bộ đệm theo danh tính của `Picture`, mà mỗi khung phim là một `Picture` mới | C3 |

## 2. Evaluation criteria (CR-n của bản soát xét)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Hình không đổi khi không chủ ý | Bản cuối (`--quality final`) cho cùng điểm ảnh trên máy có và không có OpenCV; mọi thay đổi hình chuẩn có owner xem khung và đồng ý | PRB-10 |
| CR-4 | Tốc độ được đo | ms mỗi lần vẽ của `PanTiltReveal`, `SplitCompare`, `ImageLayer` trên máy owner, trước và sau, cho từng bộ lấy mẫu; hôm nay 56 đến 172 ms trên máy đám mây | PRB-13, PRB-15 |
| CR-6 | Chạy trên máy không có card rời | Đường chuẩn không cần gói tùy chọn nào | PRB-10 |

## 3. Acceptance criteria
- [ ] 1. Có số đo trên máy owner: ms mỗi khung và độ lệch điểm ảnh giữa bộ Pillow và bộ OpenCV (bậc ba và Lanczos 4) trên các khung mốc; có khung so sánh cắt ở 100 % và 400 % để owner xem. (CR-4; C3)
- [ ] 2. Owner chọn hình chuẩn của video giao sau khi xem khung so sánh (mục 4); quyết định được ghi thành một bản ghi quyết định mới. (CR-1; O2)
- [ ] 3. Sau quyết định: bản cuối luôn dùng bộ lấy mẫu chuẩn, bất kể máy cài gì; đường nhanh chỉ dùng khi được gọi rõ; bản dựng in ra và bản kê ghi bộ lấy mẫu đã dùng; tên lớp nói đúng phép nội suy nó dùng. Có test fail nếu bản cuối chọn bộ không chuẩn. (CR-1; AC3)
- [x] 4. Đường Pillow rẻ hơn mà không đổi điểm ảnh: thử từng bước (cắt vùng cần trước khi thu phóng, bỏ lượt đổi RGB sang RGBA thừa, các bước khác tìm được khi đo) và chỉ giữ bước cho 0 điểm ảnh khác; số trước và sau ghi trong Notes. (CR-4, CR-1; C3)
- [x] 5. `FootageLayer` không thêm mục mới vào bộ đệm ở mỗi khung và không đổi RGB sang RGBA rồi lại sang RGB; đo trên một dự án có FX-17 (`VP-005_vi` nếu đủ đầu vào, nếu không thì bản trình diễn của `fx-demos`). (CR-4; C3)
- [ ] 6. Bốn tầng test và `check_docs.py` xanh; `modules/core.md`, `modules/fx.md`, `USAGE.md` cập nhật; rà soát độc lập (D-070). (CR-6)

## 4. Approach
Việc owner quyết (tiêu chí 2), sau khi có khung so sánh:
- **OPT-A (đề nghị):** Pillow LANCZOS là hình chuẩn duy nhất của bản cuối; bộ OpenCV chỉ dùng cho bản nháp. Hình giống nhau trên mọi máy, ảnh vàng giữ nguyên; bản cuối không nhanh hơn nhờ OpenCV.
- **OPT-B:** OpenCV Lanczos 4 là hình chuẩn. Nhanh hơn ở bản cuối, nhưng OpenCV thành gói bắt buộc (trái đường lùi của D-116) và mọi ảnh vàng phải dựng lại.
- **OPT-C:** giữ như hiện nay (`auto`). Không tốn công, nhưng hình tiếp tục phụ thuộc máy.

Phần không cần chờ owner: tiêu chí 1, 4 và 5.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/core/impl/` (hai bộ lấy mẫu), `project/impl/render_adapters.py` | Chọn bộ lấy mẫu theo chất lượng; tên lớp đúng; bước rẻ hơn |
| `tools/vidkit/vidkit/fx/impl/footage_layer.py` | Không làm bẩn bộ đệm |
| `Docs/Decisions/` | Bản ghi quyết định về hình chuẩn (owner) |
| `tools/vidkit/tests/`, `tools/vidkit/docs/` | Test, thiết kế, số đo |

## 6. Verification
Khung so sánh và bảng số từ máy owner; test "bản cuối dùng bộ chuẩn"; ảnh vàng không sửa (với OPT-A); lệnh đo của EPIC-016A trước và sau; `python3 tools/vidkit/run_tests.py`; `python3 .github/scripts/check_docs.py`. Not done.

## Notes (written when done)
- **Tiêu chí 4 (2026-11-19):** Bỏ `.convert("RGBA")` thừa trong `PaddedLanczosSampler._sample_with` (trả `ImagePatch(..., opaque=True)` chế độ `"RGB"`, cập nhật `ImagePatch.getpixel` để vẫn trả 4-tuple `(r, g, b, 255)` cho ảnh RGB đục). Đo microbenchmark trên `S1_motion-canvas-editor.jpg` (`1600 × 1000` → `1080 × 1920`, `N = 50`): giảm từ **62.10 ms/lần gọi** xuống **40.97 ms/lần gọi** (tiết kiệm ~21.14 ms/lần gọi, **0 bytes sai khác** khi chuyển sang RGBA). Pillow `resize(box=...)` đã tự cắt trong C nên giữ nguyên `box=`.
- **Tiêu chí 5 (2026-11-19):** Thêm `ImageSampler.sample_uncached` (mặc định ủy cho `sample`; `PaddedLanczosSampler` và `CvLanczosSampler` truyền `cache=False`), `FootageLayer.draw` gọi `sample_uncached` và giữ nguyên khung `"RGB"` (hoặc `"RGBA"`) không qua `RGB -> RGBA -> RGB`. Kiểm chứng 30 khung `1080p → 1080×1920`: `ImageSampler._cache` không tăng thêm mục nào (`cache_len` giữ nguyên 2).
- **Ghi chú môi trường:** Máy Windows hiện tại chưa cài `cv2`/`numpy` (`has_opencv() == False`), nên bảng so sánh OpenCV (Tiêu chí 1) và quyết định của owner (Tiêu chí 2) đang chờ chạy trên máy có `opencv-python`.

## Resume
- **Last verified:** Tiêu chí 4 & 5 hoàn tất; `modules/core.md`, `modules/fx.md`, `docs/benchmarks/2026-11_baseline.md` đã cập nhật; unit/module/integration tests đã xanh (`210` unit, `524` module, `42` integration).
- **Unchecked criteria:** Tiêu chí 1 (đo OpenCV cubic vs Lanczos 4 & xuất khung cắt 100%/400%), Tiêu chí 2 (quyết định của owner + Decision Record), Tiêu chí 3 (khóa `--quality final` dùng bộ lấy mẫu chuẩn + đổi tên lớp đúng nội suy + ghi manifest), Tiêu chí 6 (rà soát độc lập đầy đủ sau khi xong Tiêu chí 1–3).
- **Blocker:** Cần máy có `opencv-python` (`has_opencv() == True`) để đo & xuất khung so sánh Tiêu chí 1, và quyết định của owner cho Tiêu chí 2 (`OPT-A` Pillow LANCZOS vs `OPT-B` OpenCV Lanczos 4).
- **Next action:** Sau khi owner quyết định Tiêu chí 2 (hoặc cung cấp kết quả đo trên máy có OpenCV cho Tiêu chí 1), ghi Decision Record trong `Docs/Decisions/`, hoàn thành Tiêu chí 3 (`render_adapters.py`, đổi tên `CvLanczosSampler` / cập nhật manifest), chạy `run_tests.py` + `check_docs.py --full` + kiểm tra độc lập (D-070) để đóng task.
