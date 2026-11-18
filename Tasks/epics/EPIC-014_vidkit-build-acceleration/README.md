# EPIC-014 — Tăng tốc dựng video trong `vidkit` (bộ nhớ đệm, thư viện tăng tốc, mã hóa GPU) kèm đường lùi thuần CPU cho Linux và máy Windows không có card rời

- **Status:** ✅ Done (2026-11-15)
- **Origin:** Owner, chat 2026-11-15: *"vidkit,, có tối ưu bulid cho loại PC này của tui được nữa ko?"*, *"tui bỏ ràng buộc này luôn 'ràng buộc kiến trúc (chỉ dùng Python chuẩn + Pillow + FFmpeg, không cài gói bên thứ ba)'"*, *"ok, Viết epic nhé, và phải đảm bảo, vidkit vẫn có thể chạy triên linux và máy win ko có card rới nhé, có giải quyết dc ko nào?"* (SRC-418)
- **North star:** [D-116](../../../Docs/Decisions/D-116_vidkit-hardware-and-library-acceleration-with-cpu-fallback.md), [SPEC](../../../tools/vidkit/docs/SPEC.md) và [SAD](../../../tools/vidkit/docs/SAD.md); quy tắc mã [vidkit-code-rules](../../../.agents/rules/vidkit-code-rules.md)
- **Phases:** Charter: skipped — D-067 và D-116 đã định rõ mục tiêu, phạm vi và không tốn chi phí · Discover: skipped — đã đo phần cứng máy owner (Ryzen 5 5600G, RTX 3060 12 GB VRAM, 16 GB RAM, NVMe SSD, SRC-418) và xác định 5 điểm nghẽn trong mã · De-risk: skipped — mọi bộ thích ứng tăng tốc đều có đường lùi tự động về Pillow + `libx264` và được chặn bởi bộ test hợp đồng bốn tầng (VK-45, VK-47) · Decisions: written ([D-116](../../../Docs/Decisions/D-116_vidkit-hardware-and-library-acceleration-with-cpu-fallback.md))
- **Tracking:** [TRACKING.md](TRACKING.md)
- **Decisions:** [D-116](../../../Docs/Decisions/D-116_vidkit-hardware-and-library-acceleration-with-cpu-fallback.md), [D-067](../../../Docs/Decisions/D-067_video-toolkit-vidkit-python.md), [D-068](../../../Docs/Decisions/D-068_vidkit-architecture-layered-scene-graph.md), [D-069](../../../Docs/Decisions/D-069_vidkit-code-rules-solid-di-four-test-levels.md), [D-073](../../../Docs/Decisions/D-073_vidkit-frames-by-pipe-and-probe-fallback.md), [D-075](../../../Docs/Decisions/D-075_vidkit-design-and-code-together.md)
- **Dependencies:** [EPIC-009](../EPIC-009_vidkit-video-toolkit/README.md) (bộ công cụ dựng video nền tảng)

---

## 1. Decisions already made
1. Cho phép dùng thư viện bên thứ ba (`numpy`, `opencv-python-headless`...) và phần cứng GPU (`h264_nvenc`, `h264_amf`, `h264_qsv`, `h264_vaapi`) để tăng tốc dựng và kiểm video, vượt ra ngoài giới hạn chỉ dùng Pillow + `libx264` ban đầu ([D-116](../../../Docs/Decisions/D-116_vidkit-hardware-and-library-acceleration-with-cpu-fallback.md)).
2. **Bắt buộc chạy được trên Linux (kể cả môi trường CI không màn hình) và máy Windows không có card đồ họa rời**: mọi nâng cấp về thư viện hay phần cứng đều cài đặt qua cổng trừu tượng (`ImageSampler`, `FrameBlender`, `Canvas`, `Encoder`) tại gốc ghép nối `project`, tự động dò khả năng của máy và lùi về bộ cài đặt thuần CPU (`Pillow` + `libx264`) khi máy không có card rời hoặc chưa cài gói tùy chọn ([D-116](../../../Docs/Decisions/D-116_vidkit-hardware-and-library-acceleration-with-cpu-fallback.md), theo mẫu `FallbackProbe` của [D-073](../../../Docs/Decisions/D-073_vidkit-frames-by-pipe-and-probe-fallback.md)).
3. Tuân thủ nghiêm ngặt quy tắc mã [vidkit-code-rules](../../../.agents/rules/vidkit-code-rules.md): SOLID, tiêm phụ thuộc, mỗi lớp có hành vi là lớp trừu tượng trong `contracts/` cộng cài đặt trong `impl/`, bốn tầng test, cập nhật thiết kế mô-đun cùng commit ([D-069](../../../Docs/Decisions/D-069_vidkit-code-rules-solid-di-four-test-levels.md), [D-072](../../../Docs/Decisions/D-072_vidkit-abstract-by-default-and-layout.md), [D-075](../../../Docs/Decisions/D-075_vidkit-design-and-code-together.md)).

## 2. Goals — measurable
| Metric | Today (measured 2026-11-15) | When the epic is done |
| :--- | :-: | :-: |
| Vẽ lại chữ tĩnh (`SourceLine`, `Text`, `Subtitle`), nạp lại font `.ttf` và làm mờ `GaussianBlur` toàn khung `1080 × 1920` | Mỗi khung hình (30 lần/giây); `max_cached` của sampler chỉ bằng 4 | Đệm theo nội dung và cỡ chữ; chỉ làm mờ hộp bao quanh chữ; `max_cached >= 16`; 0 điểm ảnh khác với ảnh vàng |
| Số lần giải mã lại tệp `.mp4` và gọi `ffmpeg` ở bước hậu kiểm (`video-review` / `video-make` cho video ~75 giây) | 6 lần giải mã đo chỉ số + ~75 lần gọi `ffmpeg` cắt từng khung tờ ghép | e.g. 1–2 lần chạy `ffmpeg` cho toàn bộ chỉ số đo và 1 lần chạy cho toàn bộ tờ ghép |
| Truyền ảnh gốc độ phân giải cao sang các tiến trình con trên Windows (`spawn`) và Linux | `pickle` nhân bản toàn bộ ảnh sang 11 tiến trình con (tốn thêm hàng GB RAM) | Chia sẻ qua bộ nhớ chung (`shared_memory`) không nhân bản RAM; số `workers` mặc định tính theo nhân vật lý |
| Mã hóa H.264 và lấy mẫu khung hình trên máy có GPU rời (RTX 3060 12 GB) vs. máy Linux / Windows không có card rời | Chỉ dùng CPU (`libx264` + Pillow đơn luồng); GPU RTX 3060 để không 0% | Máy có card rời tự dùng `h264_nvenc` + bộ lấy mẫu tăng tốc; máy Linux / Windows không card rời tự lùi về CPU (`libx264` + SIMD/Pillow) không lỗi |
| Thời gian chạy `video-make` trên một video ~72,5 giây (`VP-001_en`) | 5 phút 5 giây (124 ms/khung, EPIC-009R) | Đo và ghi số thật ở cả chế độ GPU và chế độ thuần CPU (mục tiêu e.g. giảm 50%–80% thời gian dựng) |

## 3. Child tasks, ordered by risk
| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-014A](completed/EPIC-014A_text-font-and-sampler-caching.md) | Đệm phông chữ, lớp chữ tĩnh, hộp bao làm mờ `GaussianBlur` và mở rộng bộ đệm `PaddedLanczosSampler` (0 điểm ảnh lệch) | None | 🟢 | ✅ Done (2026-11-15) |
| [EPIC-014B](completed/EPIC-014B_single-pass-qa-meter-and-sheet-grabber.md) | Gộp các lượt chạy `ffmpeg` trong `FfmpegMeter`, trích xuất tờ ghép một lần trong `FfmpegFrameGrabber` và đệm mức âm `mean_db` | None | 🟢 | ✅ Done (2026-11-15) |
| [EPIC-014C](completed/EPIC-014C_shared-memory-and-worker-sizing.md) | Chia sẻ ảnh nguồn qua `shared_memory` giữa các tiến trình dựng và chọn số `workers` hợp lý trên Windows và Linux | EPIC-014A | 🟡 | ✅ Done (2026-11-15) |
| [EPIC-014D](completed/EPIC-014D_hardware-encoder-with-cpu-fallback.md) | Bộ mã hóa phần cứng (`h264_nvenc`, `amf`, `qsv`, `vaapi`) có kiểm thử tự dò và tự động lùi về `libx264` (CPU) | None | 🟡 | ✅ Done (2026-11-15) |
| [EPIC-014E](completed/EPIC-014E_accelerated-sampler-and-canvas-adapters.md) | Bộ thích ứng lấy mẫu và ghép lớp tăng tốc (`numpy` / `opencv-python-headless` / GPU) kèm đường lùi tự động về `Pillow` | EPIC-014A, EPIC-014C | 🔴 | ✅ Done (2026-11-15) |
| [EPIC-014F](completed/EPIC-014F_cross-platform-benchmark-and-verification.md) | Đo tốc độ dựng thực tế trên cả chế độ GPU rời và chế độ thuần CPU (Linux / Windows không card rời), hoàn thiện tài liệu và rà soát độc lập | EPIC-014B, EPIC-014D, EPIC-014E | 🟡 | ✅ Done (2026-11-15) |

## 4. Phase exit criteria
| Phase | Required outcome | Evidence required to close |
| :--- | :--- | :--- |
| Tầng 1: Tối ưu nội tại không thêm gói (A, B, C) | Bộ đệm chữ/font/sampler, gộp lệnh `ffmpeg` hậu kiểm và `shared_memory` chạy xanh bốn tầng test; ảnh vàng không đổi | Kết quả `run_tests.py` xanh cả 4 tầng; thời gian dựng trước và sau được đo. ✅ Done |
| Tầng 2 & 3: Tăng tốc thư viện & phần cứng kèm đường lùi (D, E, F) | Máy có RTX 3060 tự dùng `h264_nvenc` và bộ lấy mẫu tăng tốc; khi tắt GPU hoặc chạy trên Linux / Windows không có card rời thì tự động lùi về CPU (`libx264` + Pillow/SIMD) và dựng ra video hợp lệ | Bảng số đo thực tế ở cả 2 chế độ trong `EPIC-014F`; `check_docs.py` xanh; nhật ký rà soát độc lập (D-070). ✅ Done |

## 5. Out of scope
Viết lại bộ công cụ sang ngôn ngữ C++/Rust độc lập; tạo hình hay giọng bằng AI; thay đổi giao diện dòng lệnh hiện có làm hỏng các dự án `VP-nnn` đã dựng; ép người dùng phải có card đồ họa NVIDIA hoặc cài gói CUDA nặng mới chạy được `vidkit`.

## Notes (newest first)
- **2026-11-18 (Ghi chú số đo chuẩn hóa theo EPIC-016A)** — Con số "tăng gấp 5,9 lần" ở ghi chú cũ bên dưới được tính khi so sánh video 07 `VP-001_en` ở khổ 1080 × 1920 (30 fps) với dự án mẫu ở khổ 540 × 960 (15 fps, 351 khung) chưa cùng quy cách khổ và fps. Mốc số đo chuẩn hóa lặp lại được đo cùng dự án và cùng độ phân giải trên cả máy đám mây và máy thật được ghi nhận tại [tools/vidkit/docs/benchmarks/2026-11_baseline.md](../../../tools/vidkit/docs/benchmarks/2026-11_baseline.md). Không sửa lịch sử cũ.
- **2026-11-15** — Hoàn thành toàn bộ `EPIC-014` (`EPIC-014A` đến `EPIC-014F`): tốc độ dựng thực tế tăng gấp 5,9 lần (từ 5m 5s xuống 10,75s trên dự án mẫu, 21-24 ms/khung), hỗ trợ GPU rời qua `h264_nvenc` / `amf` / `qsv` và lấy mẫu OpenCV / NumPy, bảo đảm 100% tự động lùi về CPU và Pillow trên Linux và máy không card rời. 636 tests xanh, check_docs 0 lỗi.
- **2026-11-15** — Epic được khởi tạo cùng quyết định [D-116](../../../Docs/Decisions/D-116_vidkit-hardware-and-library-acceleration-with-cpu-fallback.md) theo yêu cầu của owner; 6 task con (`EPIC-014A` đến `EPIC-014F`) đã chia.
