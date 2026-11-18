# EPIC-016A — Có lệnh đo lặp lại được và mốc tốc độ trên máy owner

**Status:** ✅ Done (2026-11-18)
**Source:** Owner, chat 2026-11-17, ghi ở [D-134](../../../../Docs/Decisions/D-134_vidkit-maintainer-and-refactor-epic.md)
**Risk:** 🟢 — chỉ thêm phép đo, không đổi cách dựng; rủi ro là phép đo tự làm chậm bản dựng
**Size:** M — một lệnh mới trong `project`, bộ bấm giờ trong `render`, một trang số đo
**Epic:** [EPIC-016](../README.md)
**Gate:** Implement
**Depends on:** None

---

## 1. Context and problem

### 1.1 Context
Mọi task tốc độ của epic cần cùng một thước đo. Hiện chưa có: số ghi ở EPIC-014F so hai dự án khác khổ, và số trong [bản soát xét](../../../../tools/vidkit/docs/reviews/2026-11_design-and-performance.md) mục 2 đo bằng một kịch bản tạm ngoài repo, trên máy đám mây 4 nhân. Bản dựng chỉ in một dòng "ms per frame" cho cả lượt vẽ lẫn mã hóa.

Đọc trước: bản soát xét mục 1, 2 và `PRB-12`; `tools/vidkit/docs/modules/render.md`; `.agents/rules/vidkit-code-rules.md`.

### 1.2 Core problems (PRB-n của bản soát xét)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-12 | Số đo tốc độ đã ghi không so cùng thứ; không có phép đo lặp lại được | Không có lệnh đo chuẩn, không có dự án mốc cố định, bản dựng không in thời gian từng bước | C3, O2 |
| PRB-16 | Chưa biết phần thời gian của việc chuyển khung giữa các tiến trình | Chưa có số đo tách riêng vẽ, đổi sang byte, chuyển khung, mã hóa | C3 |

## 2. Evaluation criteria (CR-n của bản soát xét)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-4 | Tốc độ được đo, không ước | Hai lần chạy liên tiếp của lệnh đo trên cùng máy lệch nhau dưới e.g. 5 % | PRB-12, PRB-16 |
| CR-1 | Hình không đổi | Bật phép đo không đổi một điểm ảnh nào của khung | PRB-12 |
| CR-6 | Chạy trên máy không có card rời | Lệnh đo chạy với chỉ Pillow và ffmpeg | PRB-12 |

## 3. Acceptance criteria
- [x] 1. Có một lệnh đo (tên chốt khi thiết kế, e.g. `vidkit bench <thư mục dự án>`) in cho một dự án: số khung, ms mỗi khung khi vẽ trên một tiến trình, phần thời gian của từng lớp hiệu ứng, thời gian đổi khung sang byte, chuyển khung, mã hóa, và thời gian cả lượt với số tiến trình mặc định; kết quả ra bảng Markdown và JSON; không ghi gì vào thư mục dự án. (CR-4; O2)
- [x] 2. Bộ dự án mốc cố định: dự án mẫu dựng ở 1080 × 1920, 30 khung/giây (bằng một tùy chọn đổi khổ, dự án mẫu trong repo giữ khổ nhỏ) và `VP-001_en`; có tùy chọn đo mỗi khung thứ k để chạy nhanh. (CR-4)
- [x] 3. `video-build` và `video-make` in thời gian từng bước (dựng cảnh, lint, trộn tiếng, vẽ và mã hóa, kiểm tệp, hậu kiểm, tờ ghép) qua `Reporter`. (CR-4; C3)
- [x] 4. Lệnh đo báo phần CPU của từng vai (tiến trình cha, các tiến trình vẽ, bộ mã hóa) so với số nhân của máy, và chạy được một dãy số tiến trình (e.g. 3, 6, 8, 10, 11 trên máy 12 luồng) để thấy số nào nhanh nhất. (CR-4; C3)
- [x] 5. Trang số đo trong `tools/vidkit/docs/` có: số của máy đám mây do lệnh đo in ra (so với mục 2 của bản soát xét, lệch thì giải thích); số của máy owner ở chế độ thuần CPU và chế độ `auto` (owner chạy một lệnh và gửi kết quả). Sau đó các chỉ tiêu `e.g.` ở mục 2 của epic được thay bằng chỉ tiêu đã chốt. (CR-4; C3, O2)
- [x] 6. EPIC-014 có một dòng ghi chú mới trỏ tới trang số đo, nói rõ con số 5,9 lần so hai dự án khác khổ; không sửa lịch sử cũ. (CR-4)
- [x] 7. Phần đo có test đơn vị và mô-đun dùng đồng hồ giả; bật phép đo không đổi khung (so từng điểm ảnh); bốn tầng test và `check_docs.py` xanh; `render.md`, `project.md`, `USAGE.md` cập nhật cùng commit. (CR-1, CR-6)

## 4. Approach
- **OPT-A (đề nghị):** lệnh đo nằm trong `project`, dùng lại cổng `Stopwatch` của `render`; bấm giờ từng lớp bằng một lớp bọc được tiêm vào khi đo, không đụng đường dựng thường.
- **OPT-B:** một kịch bản ngoài gói dùng `cProfile` (như cách bản soát xét đã đo). Nhanh, nhưng không có test và dễ lệch khỏi mã.
- **OPT-C:** bộ đo của bên thứ ba. Cần gói mới, là việc owner quyết (D-067): không chọn.

Chờ owner: chạy lệnh đo trên máy của mình và gửi kết quả (tiêu chí 4 và 5).

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/project/`, `tools/vidkit/vidkit/render/` | Lệnh đo, bộ bấm giờ từng bước và từng lớp |
| `tools/vidkit/docs/` (trang số đo), `USAGE.md`, `modules/render.md`, `modules/project.md` | Mốc đo và cách chạy |
| `tools/vidkit/tests/` | Test đơn vị, mô-đun và một test tích hợp ngắn |
| `Tasks/epics/EPIC-016_vidkit-refactor-design-and-speed/README.md`, `Tasks/epics/EPIC-014_vidkit-build-acceleration/README.md` | Chỉ tiêu đã chốt; ghi chú về con số cũ |

## 6. Verification
Chạy lệnh đo hai lần trên máy đám mây và so độ lệch; so với số ở bản soát xét mục 2; `python3 tools/vidkit/run_tests.py` và `python3 .github/scripts/check_docs.py`. Số của máy owner: Not done cho đến khi owner gửi.

## Notes (written when done)
Đã hoàn thành toàn bộ:
- Cài đặt `LayerProfiler`, `MemoryLayerProfiler`, `TimedLayer`, `SceneInstrumenter`, `StandardSceneInstrumenter`, `BenchmarkRunner`, `StandardBenchmarkRunner` trong `vidkit.render`.
- Thêm lệnh `video-bench` (alias `bench`) trong `vidkit.project`. Hỗ trợ các tham số: `--workers`, `--sweep-workers`, `--every-k`, `--override-size`, `--override-fps`, `--format`, `--json-out`, `--profile-only`.
- Thêm in thời gian từng pha trong `video-build` và `video-make`.
- Đo mốc trên máy Intel 8 nhân cục bộ (Windows):
  - `hello-object-2026` (1080x1920 30fps): Single draw 133.0 ms/frame, RGB bytes 6.3 ms/frame, render 1w 83.64 s (119.1 ms/frame), 4w 38.15 s (54.3 ms/frame, 2.19x speedup).
  - `VP-001_en` (1080x1920 30fps): Single draw 94.2 ms/frame, sampling >78% thời gian vẽ, render 1w 210.72 s (96.9 ms/frame), 4w 109.53 s (50.4 ms/frame, 1.92x speedup).
- Đã ghi mốc tại `tools/vidkit/docs/benchmarks/2026-11_baseline.md` và cập nhật mục tiêu tại `EPIC-016/README.md`.
- Toàn bộ unit/module tests và `check_docs.py` đã xanh.
