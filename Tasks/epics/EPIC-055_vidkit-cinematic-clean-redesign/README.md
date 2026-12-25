# EPIC-055 — Vidkit Cinematic Clean Redesign (hậu EPIC-054)

- **Status:** 🔵 Planned (0/6)
- **Origin:** Kết luận rà kiến trúc hậu [EPIC-054](../EPIC-054_vidkit-cinematic-25d/README.md) (owner chốt mở epic redesign ngày `2026-12-25`, thay vì tiếp tục chắp vá).
- **North star:** [Design.md của EPIC-054](../../../Docs/Evidence/EPIC-054/Design.md), [Benchmark-and-Test150.md](../../../Docs/Evidence/EPIC-054/Benchmark-and-Test150.md), [SRC-692](../../../Docs/Evidence/SRC-692.txt)
- **Phases:** Charter skipped (phạm vi kế thừa trực tiếp từ kết quả review kỹ thuật `EPIC-054` và owner chỉ đạo trong chat `2026-12-25`). Discover skipped (bốn điểm chắp vá đã tái lập trực tiếp trong code). De-risk skipped (không thêm công cụ/provider mới, chỉ tái cấu trúc nội bộ giữ tương thích ngược). Tracking: [TRACKING.md](TRACKING.md).
- **Dependencies:** Hoàn tất [EPIC-054](../EPIC-054_vidkit-cinematic-25d/README.md) (`b116f3d2`, `9a9f1bb5`); `EPIC-052` (tận dụng phần cứng máy owner) nếu cần profiler sâu.

## 1. Mục tiêu

Loại bỏ 4 điểm chắp vá phát sinh từ `EPIC-054` bằng kiến trúc sạch, giữ nguyên 100% tương thích ngược với `VP-905`/`VP-906` và toàn bộ schema `depth_stack` / `camera.continuity` / `particle_options` / `light_options` / `video-sound --stems`.

## 2. Mục tiêu đo được

| Mục | Hôm nay (hậu EPIC-054) | Đích sau EPIC-055 |
| :--- | :--- | :--- |
| Alpha / Depth | Bypass `ImageSampler.sample()` đục bằng `warp_in` + `.resolve()` rời; vẫn sample `master` thừa khi có `depth_stack` | Một `PlateCache` / `sample_rgba()` duy nhất trả `RGBa` premultiplied; 0 lần sample `master` thừa |
| Camera & Continuity | `crop_at`, `depth_phase`, `camera_seconds`, `check_cinematic_continuity`, `continuity_report` tách rời; `macro-push 1.12` lệch tâm bão hòa | Một `CameraState(t)` duy nhất cho renderer + depth + validator + plot; `strict \| report` rõ ràng |
| Hạt & Halation | 2 đường vẽ hạt song song (`_build_foreground_sprite` cũ vs `particle_tile`); `practical_light()` blur full-frame | 1 đường hạt duy nhất (`particle_tile` default calibrated); `practical_light()` chạy ở `1/4 resolution`; `1080p` tăng tốc đo được |
| Audio Mastering | `loudnorm` 1-pass động + vá `alimiter`; `StandardSoundCommand.run()` chạm trần `40/40` dòng | 2-pass linear `loudnorm` (stem cộng khớp master), sidechain cấu hình theo `NichePack`, tách `DialogueQC` (aggregate dialogue-gated LUFS + mono fold-down) |

## 3. Child tasks

| Id | Kết quả và phân loại | Phụ thuộc | Rủi ro | Trạng thái |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-055A](incomplete/EPIC-055A_redesign-contracts.md) | Chốt thiết kế `PlateCache`, `CameraState`, `ParticlePipeline`, `AudioTwoPass` · Design · High | — | 🔴 | 🔵 Backlog · Ready |
| [EPIC-055B](incomplete/EPIC-055B_plate-cache-rgba-sampler.md) | Triển khai `PlateCache` / `sample_rgba()` & bỏ sample `master` thừa · Execution · High | A | 🔴 | 🔵 Backlog · Blocked |
| [EPIC-055C](incomplete/EPIC-055C_unified-camera-state.md) | Gom `CameraState(t)` cho renderer, depth và validator `strict \| report` · Execution · High | A, B | 🔴 | 🔵 Backlog · Blocked |
| [EPIC-055D](incomplete/EPIC-055D_particle-pipeline-quarter-halation.md) | Thống nhất 1 đường hạt `particle_tile` & halation `1/4 resolution` · Execution · Medium | A, B | 🟡 | 🔵 Backlog · Blocked |
| [EPIC-055E](incomplete/EPIC-055E_audio-twopass-dialogue-qc.md) | Audio 2-pass linear `loudnorm`, sidechain `NichePack` & module `DialogueQC` · Execution · High | A | 🔴 | 🔵 Backlog · Blocked |
| [EPIC-055F](incomplete/EPIC-055F_redesign-pattern-review.md) | Đánh giá lại toàn bộ code change của epic (cần redesign / design pattern thêm không) · Review · High | B, C, D, E | 🟡 | 🔵 Backlog · Blocked |

## 4. Phase exit criteria

| Mốc | Điều kiện qua | Bằng chứng |
| :--- | :--- | :--- |
| Thiết kế | Khóa hợp đồng 4 mảng trong `Docs/Evidence/EPIC-055/` | `EPIC-055A` Done |
| Refactor & Regression | Toàn bộ test `vidkit` (gồm `test_classes.py`, `test_scene_key_catalogue.py`, legacy `VP-906_vi`) xanh; benchmark trước–sau ghi số thật | Báo cáo test & benchmark trước–sau |
| Đánh giá kiến trúc cuối epic | Hoàn tất `EPIC-055F` rà toàn bộ diff xem còn nợ kỹ thuật hay pattern cần xử lý | Biên bản keep / refactor / follow-up |

## 5. Giới hạn (Out-of-scope)

- Không làm GPU composite (`PyTorch/CUDA`, `CuPy`, `OpenCV CUDA`).
- Không thay đổi media, kịch bản hay dựng phim thật *Làm Đĩ*.
- Không push/merge khi chưa có chỉ đạo owner.
