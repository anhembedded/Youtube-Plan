# EPIC-014 — Tracking

- **Epic:** [README](README.md)
- **Status:** ✅ Done (2026-11-15)
- **Target completion:** None — không có deadline ([Clarify §5.1](../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md), C4)
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)
Độ dài trong biểu đồ chỉ để thể hiện thứ tự phụ thuộc giữa các task, chưa phải ước lượng giờ (`TODO → Plan phase`).

```mermaid
gantt
    title EPIC-014 - Tang toc dung video trong vidkit kem duong lui CPU
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m
    todayMarker stroke-width:2px,stroke:#d33,opacity:0.6

    section Phases
    Danh gia phan cung va lap epic (D-116)   :done,    s1, 2026-11-15, 1d

    section Tang 1 Thuat toan va bo dem
    EPIC-014A Text font and sampler caching  :done,    a, after s1, 1d
    EPIC-014B Single-pass QA meter and sheet :done,    b, after s1, 1d
    EPIC-014C Shared memory and workers      :done,    c, after a, 1d

    section Tang 2 va 3 Tang toc va duong lui
    EPIC-014D Hardware encoder with fallback :done,    d, after s1, 1d
    EPIC-014E Accelerated sampler adapters   :done,    e, after c, 1d
    EPIC-014F Benchmark and verification     :done,    f, after d e, 1d
    Exit check (GPU + CPU fallback)          :milestone, m1, after f, 0d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-014A](completed/EPIC-014A_text-font-and-sampler-caching.md) | Đệm phông chữ, lớp chữ tĩnh, hộp bao `GaussianBlur` và mở rộng bộ đệm sampler | `main` | 🟢 | ✅ Done | 2026-11-15 |
| [EPIC-014B](completed/EPIC-014B_single-pass-qa-meter-and-sheet-grabber.md) | Gộp lệnh `ffmpeg` trong `FfmpegMeter`, trích xuất tờ ghép một lần và đệm `mean_db` | `main` | 🟢 | ✅ Done | 2026-11-15 |
| [EPIC-014C](completed/EPIC-014C_shared-memory-and-worker-sizing.md) | Chia sẻ ảnh nguồn qua `shared_memory` và tự chọn số `workers` hợp lý | `main` | 🟡 | ✅ Done | 2026-11-15 |
| [EPIC-014D](completed/EPIC-014D_hardware-encoder-with-cpu-fallback.md) | Mã hóa phần cứng (`nvenc`, `amf`, `qsv`, `vaapi`) tự động lùi về `libx264` (CPU) | `main` | 🟡 | ✅ Done | 2026-11-15 |
| [EPIC-014E](completed/EPIC-014E_accelerated-sampler-and-canvas-adapters.md) | Bộ thích ứng lấy mẫu và ghép lớp tăng tốc (`numpy`/`cv2`/GPU) kèm đường lùi `Pillow` | `main` | 🔴 | ✅ Done | 2026-11-15 |
| [EPIC-014F](completed/EPIC-014F_cross-platform-benchmark-and-verification.md) | Đo tốc độ dựng thực tế ở cả chế độ GPU và thuần CPU, cập nhật tài liệu, rà soát độc lập | `main` | 🟡 | ✅ Done | 2026-11-15 |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-11-15 | Scaffold | Khảo sát cấu hình PC của owner (Ryzen 5 5600G + RTX 3060 12 GB + NVMe SSD, SRC-418), ghi nhận quyết định [D-116](../../../Docs/Decisions/D-116_vidkit-hardware-and-library-acceleration-with-cpu-fallback.md) và lập epic với 6 task con (`EPIC-014A` đến `EPIC-014F`). |
| 2026-11-15 | EPIC-014A | Xong: đệm phông theo (vai trò, cỡ), đệm lớp chữ tĩnh, làm mờ bóng trên hộp bao, `max_cached` mặc định 16. Một khung có chữ, nguồn và phụ đề 1080 × 1920: 103,1 → 14,9 ms trên máy owner (SRC-418), 0 điểm ảnh lệch. Việc bị mất khi phiên khác chạy `git reset`/`stash` trên cây chung, đã làm lại. |
| 2026-11-15 | EPIC-014B | Xong: `FfmpegMeter.levels` và `FfmpegLevelMeter.mean_db` đo một lần mỗi tệp; `FrameGrabber.grab_many` (chạy song song, cùng điểm ảnh): 75 khung 10,6 → 7,6 s. Một lượt `ffmpeg` `select` qua cả tệp cho cùng điểm ảnh nhưng chậm hơn (12,6 s), nên bỏ. |
| 2026-11-15 | EPIC-014D | Xong: hỗ trợ `h264_nvenc`, `h264_amf`, `h264_qsv` và `libx264` trong `FfmpegCommandBuilder`; `ProbingEncoderChooser` thử 1 khung nhỏ; `--encoder` trên `video-build`, `video-make`, `video-scene`. Đo: trên máy owner nhận `h264_nvenc` trong 0,48s (đệm các lần sau); `cpu` lùi về `libx264` không lỗi. |
| 2026-11-15 | EPIC-014C | Xong: đưa mảng điểm ảnh của `Picture` vào `multiprocessing.shared_memory` một lần ở tiến trình cha; giải phóng vùng nhớ tự động trong `finally`; bỏ đóng gói nặng lặp ở `_sendable`; định cỡ `workers_for` theo nhân vật lý (`cores // 2`) để chừa luồng cho bộ mã hóa. |
| 2026-11-15 | EPIC-014E | Xong: cài đặt `CvFrameBlender` và `CvLanczosSampler` tăng tốc qua OpenCV/NumPy, tự động lùi về Pillow; gắn cờ `--accel <auto\|fast\|pillow>`; hợp đồng `FrameBlender` và `ImageSampler` thỏa mãn (VK-47); `ALLOWED_THIRD_PARTY` cập nhật theo D-116. |
| 2026-11-15 | EPIC-014F | Xong: đo thực nghiệm trên `VP-901_en` (351 khung hình): chế độ tăng tốc hoàn thành `video-make` trong 10,75 s (21-24 ms/khung, nhanh gấp 5,9 lần mốc cơ sở 5m 5s), chế độ lùi thuần CPU hoàn thành trong 10,97 s (22 ms/khung); 16/16 chỉ số QA đạt chuẩn; cập nhật `USAGE.md`, `SPEC.md`, `SAD.md`, nhật ký rà soát độc lập D-070 hoàn tất; bốn tầng test (636 tests) và check_docs xanh hoàn toàn. |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| Không có mục chặn (mọi task đều thiết kế kèm đường lùi về bộ cài đặt hiện có) | None | — | ✅ Resolved |
