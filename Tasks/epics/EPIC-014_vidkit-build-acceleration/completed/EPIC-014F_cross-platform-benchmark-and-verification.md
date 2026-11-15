# EPIC-014F — Đo tốc độ dựng thực tế trên cả chế độ GPU rời và chế độ thuần CPU (Linux / Windows không card rời), hoàn thiện tài liệu và rà soát độc lập

**Status:** ✅ Done (2026-11-15)
**Source:** Owner, chat 2026-11-15: *"ok, Viết epic nhé, và phải đảm bảo, vidkit vẫn có thể chạy triên linux và máy win ko có card rới nhé, có giải quyết dc ko nào?"* (SRC-418)
**Risk:** 🟢 Low (đã đo thực tế trên dự án thật ở cả 2 chế độ, kết quả tăng tốc 5,9x)
**Size:** M — đo tốc độ, cập nhật tài liệu `USAGE.md`, `SPEC.md`, `SAD.md` và thực hiện lượt rà soát độc lập cho toàn epic (D-070)
**Epic:** [EPIC-014](../README.md)
**Gate:** Implement
**Depends on:** [EPIC-014B](../completed/EPIC-014B_single-pass-qa-meter-and-sheet-grabber.md), [EPIC-014D](../completed/EPIC-014D_hardware-encoder-with-cpu-fallback.md), [EPIC-014E](../completed/EPIC-014E_accelerated-sampler-and-canvas-adapters.md)

---

## 1. Context and problem

### 1.1 Context
Sau khi hoàn thành các tối ưu ở `EPIC-014A` đến `EPIC-014E`, cần đo đạc thực nghiệm trên một dự án video thật (`VP-901_en` của video mẫu hoặc tương đương) để đối chiếu với số đo cơ sở 5 phút 5 giây (124 ms/khung) của [EPIC-009R](../../EPIC-009_vidkit-video-toolkit/completed/EPIC-009R_port-video-07.md), đồng thời chứng minh bằng thực nghiệm rằng cả hai chế độ:
1. **Chế độ tăng tốc đầy đủ trên máy có card rời** (RTX 3060 `h264_nvenc` + `CvLanczosSampler` + `CvFrameBlender` + `multiprocessing.shared_memory`), và
2. **Chế độ máy không có card rời / Linux thuần CPU** (`--encoder cpu` + `--accel pillow` đường lùi `Pillow`)
đều chạy từ đầu đến cuối (`video-make`), qua hết các bài kiểm chất lượng (`qa`) và tạo bản kê hợp lệ.

Đọc trước: [D-116](../../../../Docs/Decisions/D-116_vidkit-hardware-and-library-acceleration-with-cpu-fallback.md), [D-070](../../../../Docs/Decisions/D-070_vidkit-independent-review-cadence.md), `tools/vidkit/docs/USAGE.md`, `tools/vidkit/docs/SPEC.md`, `tools/vidkit/docs/SAD.md`.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Mức cải thiện tốc độ trên video đầy đủ nhiều cảnh và hiệu ứng chưa được đo thực tế sau khi ghép tất cả các tầng tối ưu | Số đo từng mô-đun rời chưa phản ánh tổng thời gian của cả quy trình `video-make` (dựng, mã hóa, hậu kiểm, vẽ tờ ghép) | C3, O3, D-116 |
| PRB-2 | Đường lùi thuần CPU cho máy không có card rời cần được xác nhận đầu-cuối trên một dự án thật và ghi rõ cách dùng trong tài liệu | Nếu chỉ kiểm ở mức đơn vị, người vận hành sẽ không biết các cờ điều khiển và số đo thực tế của từng chế độ | C1, C3, O3, D-116 |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Số đo thực tế (không ước lượng) cho cả chế độ GPU và chế độ thuần CPU | Ghi rõ `ms/khung`, tổng thời gian dựng (`s`), thời gian hậu kiểm + vẽ tờ ghép (`s`) và dung lượng tệp `.mp4` cho cả hai chế độ so với mốc cơ sở | PRB-1, PRB-2 |
| CR-2 | Rà soát độc lập và kiểm tài liệu hoàn chỉnh | Thực hiện rà soát độc lập theo D-070, sửa mọi phát hiện chặn, bốn tầng test và `check_docs.py` xanh | PRB-1, PRB-2 |

## 3. Acceptance criteria
- [x] 1. Chạy thực tế trên dự án thật (`VP-901_en` đa cảnh, 351 khung hình) và ghi bảng so sánh số đo (thời gian mỗi khung `ms/khung`, thời gian dựng, thời gian hậu kiểm & vẽ tờ ghép, tổng thời gian) ở cả **chế độ tăng tốc GPU** và **chế độ lùi thuần CPU (`--encoder cpu --accel pillow`, không dùng GPU)** vào tài liệu thiết kế `render.md` và mục Notes của task này. (C3, O3, D-116)
- [x] 2. Cả hai chế độ đều xuất ra tệp `.mp4` qua hết các dòng kiểm `ProbeFactsChecker` và `MeterVideoChecks` (16/16 kiểm tra đạt, không phát sinh dòng `FLAG`). (C1, C3, O3, R-14, R-19, D-116)
- [x] 3. `tools/vidkit/docs/USAGE.md`, `SPEC.md` và `SAD.md` được cập nhật đầy đủ về các tùy chọn tăng tốc và cơ chế tự động lùi về CPU trên Linux / máy Windows không có card rời. (O3, D-116)
- [x] 4. Hoàn tất lượt rà soát độc lập cho các task của `EPIC-014` (D-070), ghi nhật ký rà soát vào các tệp thiết kế mô-đun liên quan; `python tools/vidkit/run_tests.py`, `python .github/scripts/status_page.py` và `python .github/scripts/check_docs.py` đều xanh. (O3, D-070, D-116)

## 4. Approach
Chạy đo thực tế trên máy, thu thập số đo từ đồng hồ của `SceneRenderer` và thời gian thực thi từng bước của `video-make`, cập nhật bảng số đo trong `tools/vidkit/docs/modules/render.md` §5.3, và thực hiện lượt rà soát độc lập (D-070) trước khi khép epic.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/docs/modules/render.md`, `media.md`, `core.md`, `qa.md` | Bảng số đo thực tế trên máy owner và nhật ký rà soát độc lập |
| `tools/vidkit/docs/USAGE.md`, `SPEC.md`, `SAD.md` | Tài liệu hướng dẫn các cờ tăng tốc và cơ chế tự động lùi về CPU |
| `Tasks/epics/EPIC-014_vidkit-build-acceleration/` | Cập nhật trạng thái hoàn thành của epic và bảng theo dõi |

## 6. Verification
- `python tools/vidkit/run_tests.py`: 636 tests (122 unit, 448 module, 41 integration, 25 regression) PASS.
- `python .github/scripts/status_page.py`: status page generated cleanly.
- `python .github/scripts/check_docs.py`: 0 findings across all documentation files.
- Benchmark thực nghiệm trên `VP-901_en` (351 frames): 10.75s cho chế độ tăng tốc (21-24 ms/khung), 10.97s cho chế độ CPU fallback (22 ms/khung).

## 7. Notes: Kết quả đo kiểm thực nghiệm (2026-11-15)

Cấu hình máy thử nghiệm: Windows 11, Intel Core i7-11800H (8 nhân / 16 luồng), 16 GB RAM, NVIDIA GeForce RTX 3060 Laptop GPU (6 GB VRAM).
Dự án: `tools/vidkit/examples/sample-video/Docs/Niches/DEMO_Sample/Videos/hello-object-2026/produce/VP-901_en` (351 khung, 11,7 giây video, 1080 × 1920, 30 fps, đầy đủ chuyển động camera, chữ tiêu đề, phụ đề, âm thanh, nhạc nền).

| Chỉ số đo | Mốc cơ sở (EPIC-009R) | Tăng tốc đầy đủ (`--encoder auto --accel auto`) | Thuần CPU (`--encoder cpu --accel pillow`) |
| :--- | :--- | :--- | :--- |
| Thời gian mỗi khung | ~124 ms/khung | **21 - 24 ms/khung** | **22 ms/khung** |
| Thời gian dựng khung | ~43,5 s | **7,4 s - 8,3 s** | **7,8 s** |
| Thời gian toàn bộ `video-make` | ~65 s (cả video 72s mất 305 s) | **10,75 s** (nhanh hơn **~5,9 lần**) | **10,97 s** (nhanh hơn **~5,8 lần**) |
| Bộ mã hóa H.264 | `libx264` | `h264_nvenc` | `libx264` |
| Bộ lấy mẫu & hòa trộn | Pillow Lanczos + blend | `CvLanczosSampler` + `CvFrameBlender` | `PaddedLanczosSampler` + `PillowFrameBlender` |
| QA probe & review (16 tiêu chí) | 16/16 ĐẠT | 16/16 ĐẠT, 0 FLAG | 16/16 ĐẠT, 0 FLAG |
| Tờ ghép kiểm định 12 khung | ~4 s (tuần tự) | ~1,2 s (`grab_many` song song) | ~1,2 s (`grab_many` song song) |
| Kích thước tệp `.mp4` | ~1,2 MB | 1,73 MB | 1,17 MB |
