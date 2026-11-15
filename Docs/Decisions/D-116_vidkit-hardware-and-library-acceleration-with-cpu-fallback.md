# D-116 — vidkit: cho phép tăng tốc dựng video bằng thư viện bên thứ ba và bộ mã hóa phần cứng GPU, bắt buộc giữ đường lùi thuần CPU cho Linux và máy Windows không có card rời

**Scope:** `tools/vidkit/` (mô-đun `core`, `render`, `media`, `qa`, `project`); [EPIC-014](../../Tasks/epics/EPIC-014_vidkit-build-acceleration/README.md)
**Date:** 2026-11-15
**Status:** Accepted
**Decided by:** The owner, chat 2026-11-15: *"vidkit,, có tối ưu bulid cho loại PC này của tui được nữa ko?"*, *"tui bỏ ràng buộc này luôn 'ràng buộc kiến trúc (chỉ dùng Python chuẩn + Pillow + FFmpeg, không cài gói bên thứ ba)'"*, *"ok, Viết epic nhé, và phải đảm bảo, vidkit vẫn có thể chạy triên linux và máy win ko có card rới nhé, có giải quyết dc ko nào?"* (SRC-418)
**Supersedes / superseded by (optional):** Mở rộng phần ràng buộc gói bên thứ ba của [D-067](D-067_video-toolkit-vidkit-python.md) §3 mục 1 và [SAD](../../tools/vidkit/docs/SAD.md) §2

| Label | Meaning |
| :--- | :--- |
| ✅ Fact | đã đo hoặc kiểm tra trên máy |
| 🟢 Owner decision | owner quyết; trích lời |
| 🟡 Assumption | điều chưa đo trên video thật, sẽ đo trong EPIC-014 |

## 1. Context
1. **Phần cứng máy owner (✅ Fact, SRC-418, đo ngày 2026-11-15):** CPU AMD Ryzen 5 5600G (6 nhân vật lý / 12 luồng xử lý), GPU rời NVIDIA GeForce RTX 3060 (12 GB VRAM, driver 616.92) kèm iGPU AMD Radeon Graphics, RAM 16 GB (15,37 GB khả dụng), ổ cứng NVMe SSD Kingston 512 GB, hệ điều hành Windows, Python 3.12.10 (đã cài sẵn `numpy 2.5.4`, `pillow 13.0.0`), FFmpeg 9.0.2 (có đủ `libx264`, `h264_nvenc`, `h264_amf`, `h264_qsv`, `h264_vaapi`).
2. **Điểm nghẽn hiện tại (✅ Fact):** Một lần dựng video ngắn (~72,5 giây) mất khoảng 5 đến 8 phút ([EPIC-009R](../../Tasks/epics/EPIC-009_vidkit-video-toolkit/completed/EPIC-009R_port-video-07.md)), còn video dài 8 đến 15 phút ([D-114](D-114_amn8-video-durations-shorts-2min-long-8-to-15min.md), [D-088](D-088_amn13-start-shorts-long-form-main.md)) sẽ mất hàng chục phút mỗi lần dựng vì:
   - Các lớp chữ (`SourceLineLayer`, `TextLayer`, `SubtitleLayer`) và thẻ (`PanelCardPainter`) vẽ lại ảnh RGBA toàn khung `1080 × 1920`, chạy `GaussianBlur` trên toàn khung và đọc lại tệp font ở mọi khung hình.
   - Trên Windows (`spawn`), `ParallelSceneRenderer` đóng gói (`pickle`) toàn bộ đối tượng `Picture` độ phân giải cao gửi sang 11 tiến trình con.
   - Bước hậu kiểm (`FfmpegMeter`, `FfmpegFrameGrabber`) gọi tiến trình `ffmpeg` rời rạc hàng chục lần cho một video.
   - Card đồ họa RTX 3060 (12 GB VRAM) bị bỏ không hoàn toàn vì `FfmpegCommandBuilder` khóa cứng `-c:v libx264` trên CPU và bộ lấy mẫu chỉ dùng Pillow đơn luồng.
3. **Ràng buộc đa nền tảng của owner (🟢 Owner decision, SRC-418):** Owner gỡ bỏ giới hạn "chỉ dùng Python chuẩn + Pillow + FFmpeg", cho phép dùng thư viện bên thứ ba và phần cứng GPU để tối ưu tốc độ dựng, nhưng **bắt buộc `vidkit` vẫn phải chạy trơn tru trên Linux (kể cả máy chủ CI không màn hình) và trên máy Windows không có card đồ họa rời**.

## 2. Options
| Phương án | Được | Mất | Bằng chứng |
| :--- | :--- | :--- | :--- |
| A. Giữ nguyên chỉ dùng Pillow + `libx264` tuần tự theo khung như hiện tại | Không phải viết thêm mã hay cài thêm gói | Bỏ phí hoàn toàn RTX 3060 12 GB VRAM và tập lệnh SIMD; dựng video dài 10–15 phút (D-114) rất lâu | EPIC-009R (2026-11-12), SRC-418 |
| B. Chuyển cứng sang GPU (`nvenc` + thư viện GPU bắt buộc) | Rất nhanh trên máy có card NVIDIA | Hỏng ngay trên Linux CI hoặc máy Windows không có card rời; trái yêu cầu của owner | SRC-418 |
| **C. Tối ưu 3 tầng qua cổng trừu tượng (Ports & Adapters) kèm đường lùi tự động về CPU + Pillow + `libx264` (chọn)** | Tận dụng tối đa RTX 3060 và thư viện tăng tốc (`numpy`, `opencv-python-headless`...) trên máy mạnh; vẫn chạy nhanh hơn 2–3 lần và không lỗi trên Linux hay máy Windows không card rời | Cần thêm các lớp `impl/` mới, cơ chế tự dò tại gốc ghép nối (`project`) và bộ test hợp đồng (`VK-47`) cho cả hai nhánh | D-068, D-069, D-073 (`FallbackProbe`), SRC-418 |

## 3. Decision
🟢 Chọn **Phương án C**: lập [EPIC-014](../../Tasks/epics/EPIC-014_vidkit-build-acceleration/README.md) để tối ưu tốc độ dựng của `vidkit` theo kiến trúc **3 tầng có đường lùi tự động (Graceful Fallback)**:

1. **Tầng 1 — Tối ưu thuật toán, bộ nhớ đệm và gộp lệnh FFmpeg (chạy trên MỌI máy, không cần card rời hay gói ngoài):**
   - Đệm (cache) đối tượng font trong `FileFontSource`, đệm lớp chữ tĩnh (`SourceLineLayer`, `TextLayer`, câu `SubtitleLayer`) và chỉ chạy `GaussianBlur` trên hộp bao quanh chữ thay vì toàn khung hình.
   - Tăng bộ đệm của `PaddedLanczosSampler`, làm phẳng nền RGB một lần khi nạp ảnh, bỏ lần `pickle.dumps` thừa và chia sẻ mảng điểm ảnh giữa các tiến trình con qua `multiprocessing.shared_memory`.
   - Gộp các bộ lọc đo của `FfmpegMeter` vào một lần giải mã, bỏ lần đo `levels` bị lặp ở `video-make`, trích xuất khung hình tờ ghép (`GridSheetMaker`) trong một lệnh `ffmpeg`, và đệm mức âm `mean_db` theo đường dẫn tệp.
2. **Tầng 2 — Bộ thích ứng tăng tốc bằng thư viện bên thứ ba đa nền tảng (`numpy`, `opencv-python-headless`...):**
   - Cài đặt các lớp `impl/` tăng tốc cho các cổng của `core` (`ImageSampler`, `FrameBlender`, `Canvas`), chạy được trên cả Linux và Windows không có card rời nhờ tập lệnh SIMD đa luồng của CPU.
   - Nếu môi trường chưa cài thư viện tùy chọn hoặc người dùng chọn chế độ chuẩn, gốc ghép nối (`project`) **tự động lùi về các lớp `Pillow` hiện có** (`PaddedLanczosSampler`, `PillowFrameBlender`, `PillowCanvas`).
3. **Tầng 3 — Tăng tốc mã hóa và xử lý trên GPU kèm đường lùi tự động về CPU (`libx264`):**
   - `FfmpegEncoder` / `FfmpegCommandBuilder` hỗ trợ chọn bộ mã hóa (`--encoder auto|cpu|nvenc|amf|qsv|vaapi`, mặc định `auto` hoặc theo cấu hình): khi là `auto`, thử mã hóa thật một khung hình nhỏ (probe) để chọn bộ mã hóa phần cứng khả dụng (`h264_nvenc` trên máy có card NVIDIA, `h264_amf`/`h264_qsv`/`h264_vaapi` trên iGPU hoặc Linux) và **tự động lùi về `libx264` (CPU)** khi máy không có card rời, thiếu driver hoặc chạy trên Linux CI.
4. **Bảo toàn chất lượng và kiểm thử:**
   - Mọi bộ thích ứng mới đều phải đi qua cùng bộ test hợp đồng (`VK-47`) và giữ nguyên tính tất định (`VK-01`: cùng đầu vào và cùng bộ thích ứng luôn cho ra cùng khung hình). Đường lùi thuần CPU + Pillow giữ nguyên ảnh vàng hiện có (`VK-30`).

## 4. Consequences
- Lập [EPIC-014](../../Tasks/epics/EPIC-014_vidkit-build-acceleration/README.md) với 6 task con (`EPIC-014A` đến `EPIC-014F`).
- Cập nhật `tools/vidkit/docs/SPEC.md` §5 và `SAD.md` §2 khi triển khai để ghi nhận các thư viện tăng tốc tùy chọn và cơ chế tự động lùi về Pillow + `libx264`.
- Ảnh hưởng: C1, C3 (giảm thời gian máy chạy mỗi lần dựng video ngắn và video dài), O3, R-14, R-19, D-067, D-068, D-069, D-073, D-114.
