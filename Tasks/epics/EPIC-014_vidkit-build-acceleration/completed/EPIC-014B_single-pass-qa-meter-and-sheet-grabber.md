# EPIC-014B — Gộp các lượt chạy `ffmpeg` trong `FfmpegMeter`, trích xuất tờ ghép một lần trong `FfmpegFrameGrabber` và đệm mức âm `mean_db`

**Status:** ✅ Done (2026-11-15)
**Source:** Owner, chat 2026-11-15: *"ok, Viết epic nhé, và phải đảm bảo, vidkit vẫn có thể chạy triên linux và máy win ko có card rới nhé, có giải quyết dc ko nào?"* (SRC-418)
**Risk:** 🟢 — giữ nguyên các bộ lọc đo chuẩn của `ffmpeg` và kết quả kiểm tra `AU-n`, `VI-n`, `MO-n`, chỉ gộp số lần khởi tạo tiến trình
**Size:** M — mã trong `media`, `qa`, `project` cùng test bốn tầng và cập nhật tài liệu mô-đun
**Epic:** [EPIC-014](../README.md)
**Gate:** Implement
**Depends on:** None

---

## 1. Context and problem

### 1.1 Context
Khi chạy `video-make` hoặc `video-review` trên một video ~75 giây:
1. `FfmpegMeter` (`tools/vidkit/vidkit/media/impl/ffmpeg_meter.py`) hiện mở **5 tiến trình `ffmpeg` riêng biệt**, giải mã lại toàn bộ tệp `.mp4` từ đầu đến cuối năm lần cho `signalstats` (`luma`), `ebur128` (`levels`), `silencedetect` (`silence`), `blackdetect` (`black`) và `freezedetect` (`freeze`).
2. Ngay sau đó ở bước 5 của `video-make` (`tools/vidkit/vidkit/project/impl/video_make_cli.py` dòng 93), lệnh lại gọi `meter.levels(video)` thêm **lần thứ 6** để ghi vào `build-manifest.json`, dù bước 4 vừa đo xong chính tệp đó.
3. `GridSheetMaker` (`tools/vidkit/vidkit/qa/impl/grid_sheet_maker.py`) gọi `FfmpegFrameGrabber.grab` trong vòng lặp cho từng giây lấy mẫu: một video 75 giây phải khởi tạo tiến trình `ffmpeg.exe` **75 lần liên tiếp** trên Windows.
4. Ở bước chuẩn bị âm thanh (`ProjectVideoBuilder._sounds`), nếu nhiều cảnh dùng chung một tệp nhạc nền hoặc hiệu ứng âm thanh mà không ghi sẵn mức âm, `FfmpegLevelMeter.mean_db` đo lại cùng một tệp nhiều lần.

Đọc trước: [D-116](../../../../Docs/Decisions/D-116_vidkit-hardware-and-library-acceleration-with-cpu-fallback.md), `tools/vidkit/docs/modules/media.md`, `tools/vidkit/docs/modules/qa.md`, `.agents/rules/vidkit-code-rules.md`, `.agents/skills/develop-vidkit/SKILL.md`.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Tệp video đầu ra bị giải mã lặp lại sáu lần liên tiếp ở bước hậu kiểm và ghi bản kê | Mỗi phép đo gọi một tiến trình riêng và kết quả độ lớn âm không được truyền từ bước kiểm sang bước ghi bản kê | C3, O3, D-116 |
| PRB-2 | Tạo tờ ghép từng giây khởi tạo hàng chục tiến trình con nối tiếp nhau | Hợp đồng lấy khung chỉ lấy từng thời điểm đơn lẻ thay vì lấy theo danh sách thời điểm trong một lần chạy | C3, O3, D-116 |
| PRB-3 | Cùng một tệp nhạc nền hoặc tiếng động bị đo lại độ lớn trung bình ở từng cảnh | Bộ đo mức âm không giữ lại kết quả đã đo theo đường dẫn tệp | C3, O3, D-116 |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Giữ nguyên mọi kết quả kiểm tra `AU-n`, `VI-n`, `MO-n`, `TX-n` và hình tờ ghép | Các bài test của `qa`, `media` và `project` cho ra cùng bảng kết quả và số trang tờ ghép như trước | PRB-1, PRB-2, PRB-3 |
| CR-2 | Giảm số lần gọi tiến trình ngoài ở bước hậu kiểm | Không gọi lặp `meter.levels` ở `video-make`; lấy khung tờ ghép theo lô; mỗi tệp âm thanh chỉ đo `mean_db` tối đa một lần mỗi lần dựng | PRB-1, PRB-2, PRB-3 |

## 3. Acceptance criteria
- [x] 1. `video-make` dùng lại kết quả độ lớn âm đã đo ở bước kiểm tra (hoặc một lượt đo gộp của `MediaMeter`) thay vì chạy lại `ebur128` lần thứ hai khi ghi `build-manifest.json` (VK-26, VK-31). (C3, O3, D-116)
- [x] 2. `FrameGrabber` / `FfmpegFrameGrabber` và `GridSheetMaker` hỗ trợ lấy danh sách khung hình theo lô (hoặc gộp lệnh khi các mốc thời gian cách đều) để không phải khởi tạo tiến trình `ffmpeg` riêng cho từng giây của video, đồng thời vẫn giữ nguyên phương thức `grab(path, second, width)` cho các lệnh lấy khung lẻ (VK-27, VK-47). (C3, O3, D-116)
- [x] 3. `FfmpegLevelMeter.mean_db(path)` đệm kết quả theo đường dẫn và thời điểm sửa đổi tệp (`mtime_ns`, `st_size`) trong thể hiện của nó để một tệp nhạc dùng ở nhiều cảnh chỉ cần đo một lần (VK-23, VK-64). (C3, O3, D-116)
- [x] 4. Bốn tầng test của `tools/vidkit/run_tests.py` và `python3 .github/scripts/check_docs.py` chạy xanh trên cả Linux và Windows không cần card đồ họa rời; cập nhật `media.md`, `qa.md`, `project.md` cùng commit. (C3, O3, D-116)

## 4. Approach
Mở rộng hợp đồng và bộ cài đặt trong `media` và `qa` theo đúng quy tắc trừu tượng mặc định (`D-072`): giữ tương thích ngược với các đối tượng giả (`tests/fakes/`) để mọi test hiện có tiếp tục xanh, đồng thời thêm phương thức đọc gộp có cài đặt mặc định trên lớp trừu tượng và ghi đè tối ưu ở `FfmpegMeter` / `FfmpegFrameGrabber`.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/media/impl/ffmpeg_meter.py`, `ffmpeg_frame_grabber.py`, `ffmpeg_audio.py` | Gộp lượt đo, lấy khung theo lô và đệm `mean_db` |
| `tools/vidkit/vidkit/qa/`, `tools/vidkit/vidkit/project/impl/video_make_cli.py` | Dùng lượt đo/lấy khung gộp và truyền lại `Levels` cho bản kê |
| `tools/vidkit/tests/`, `tools/vidkit/docs/modules/` | Test bốn tầng và tài liệu thiết kế |

## 6. Verification
Chạy `python3 tools/vidkit/run_tests.py` và `python3 .github/scripts/check_docs.py`; kiểm tra số lần gọi tiến trình trong test mô-đun/tích hợp. Done 2026-11-15: guard xanh. Đo: 75 khung tờ ghép 10,6 → 7,6 s (chạy song song, cùng điểm ảnh). Một lượt `select` qua cả tệp cho cùng điểm ảnh nhưng 12,6 s, nên bỏ; `levels` và `mean_db` đo một lần mỗi tệp.

## Resume
Xong.