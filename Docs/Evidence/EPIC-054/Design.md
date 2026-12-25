# EPIC-054B — Hợp đồng renderer, QA và mix (Vidkit Cinematic 2.5D)

> **Phạm vi kiểm thử:** Theo chỉ đạo owner, kiểm thử công cụ dùng fixture tượng trưng (`make_layers.py`, `VP-901_fixture-*`, `VP-902_synthetic-test150`). Các mục liên quan phim thật *Làm Đĩ* được tách rõ ở §7.

## 1. Chỉ mục năng lực (`VK` Index — tiếp nối sau `VK-182`)

| Mã VK | Năng lực | Module / CLI | Bug liên quan |
| :--- | :--- | :--- | :--- |
| `VK-183` | `depth_stack` opt-in & compositing RGBA straight-alpha (bypass `ImageSampler.sample()` đục) | `cinematic_depth.py`, `cinematic_factory.py`, `cinematic_fullbleed.py` | `BUG-25D-01` |
| `VK-184` | `camera.easing: linear` & validator `camera.continuity` theo transform thực tế | `cinematic_fullbleed.py`, `cinematic_continuity.py` | `BUG-CAM-01` |
| `VK-185` | Particle tile tuần hoàn subpixel (`particle_options`, `particle_between`) & `practical_light` | `cinematic_particles.py`, `cinematic_options.py` | `BUG-FX-01` |
| `VK-186` | `video-cutout --manual-mask` & `--background-fill` (`blur-fill`, `opencv-inpaint`, `clone-mirror`) | `aligned_cutout.py`, `background_fill.py`, `video_cutout_cli.py` | — |
| `VK-187` | Multi-cue sidechain ducking, `video-sound --stems`, đo cửa sổ thoại & true peak | `ffmpeg_sound_mixer.py`, `video_sound_cli.py`, `scene_sound_report.py` | `BUG-AUD-01` |
| `VK-188` | Cache rehash trên Windows khi byte đổi cùng kích thước và `mtime` khôi phục | `local_file_fingerprint_reader.py` | — |

## 2. Hợp đồng kỹ thuật theo mảng

| Mảng | Hợp đồng triển khai & giới hạn cứng |
| :--- | :--- |
| **Schema opt-in & tương thích ngược** | Timeline không khai `depth_stack`, `camera.easing`, `camera.continuity`, `particle_options`, `light_options`, `particle_between` giữ nguyên đường dựng mặc định của `VP-905`/`VP-906`. Validation sub-key thực thi tại `CinematicFullbleedFactory` và `cinematic_options.py` (không chỉ dựa JSON Schema). |
| **Master identity & clock** | `master_id` lấy từ tên `picture` của layer (`cinematic_factory.py`); hai clip kề nhau cùng nhóm `camera.continuity` dùng chung `master_id` và nối bằng `transition: cut`. Khi `camera.easing: linear` và không khai `span`, `camera_seconds = scope.slot_seconds or scope.seconds` và `span = (0, scope.render_seconds)`. |
| **Camera continuity (`BUG-CAM-01`)** | Ngưỡng validator: `|Δscale| / |Δfocal| ≤ 0.001`, `|Δvelocity| ≤ 0.005 / s`, kiểm đồng nhất số lượng & độ lệch `depth_offsets` ở biên (`≤ width × 0.001`). Cấm đảo dấu zoom/pan không khai `intentional_reverse`. |
| **Depth stack & thứ tự vẽ (`BUG-25D-01`)** | `depth_stack` nhận `≥ 2` layer theo thứ tự `background` (bắt buộc đục, `opacity=1`, `blend=normal`) → `subject` (RGBA) → `foreground` (RGBA). `parallax_px` chuẩn hóa theo `720p`, cap `|parallax_px| ≤ 24`; `blur_px ∈ [0, 24]`; `opacity ∈ [0, 1]`; `blend ∈ {"normal","screen"}`. `composite_depth` dùng `warp_in` trực tiếp trên `picture.image` RGBA (bypass `ImageSampler.sample()`). Thứ tự vẽ cố định: `base` → `bg` (clamp vào biên ảnh) → `subject` → `particle_between` (nếu `"subject-foreground"`) → `fg` → `grade/flicker` → `practical_light` → `foreground` (nếu `"top"`) → `vignette` → `grain` (cap `0.015`) → `letterbox` (cap `0.0704`). |
| **Hạt & đèn (`BUG-FX-01`)** | Preset: `none`, `warm-bokeh`, `candle-bokeh`, `dust`, `sun-dust`, `rain`, `mist`, `red-glow` (`mist`/`red-glow` bắt buộc `particle_options`). Tile 3×3 lặp tuần hoàn, dịch subpixel, seed xác định. |
| **Audio dialogue-first (`BUG-AUD-01`)** | Mọi cue giọng đưa vào một sidechain dài bằng toàn bộ bản mix (đệm im lặng sau cue cuối). `video-sound --stems` xuất BGM sau duck, thoại và SFX trước gain master. Cửa sổ thoại đo bằng silence-split `-45 dB / 0.25 s` trên voice stem. Đích: integrated `≈ −14 LUFS`, true peak `≤ −1,0 dBTP` đo độc lập bằng `ebur128` trên file mux. Nguồn nhạc chỉ dùng tài sản repo có phép (`BGM-39`, `SFX-75..85` cho ending). |
| **Cache & hiệu năng** | Blur `depth_stack` tính trước render theo `(picture, blur_px)`. Windows rehash nội dung file trong `LocalFileFingerprintReader` để bắt sửa byte cùng size/mtime. |

## 3. Đánh giá phương án mask thủ công vs tự động

| Phương án | Dependency & RAM | Ưu điểm | Hạn chế | Khuyến nghị |
| :--- | :--- | :--- | :--- | :--- |
| `--manual-mask` (PNG grayscale) | Pillow có sẵn, gần `0 MB` RAM phụ | Deterministic 100%, không cần AI model ~1 GB, chạy tốt trên VM `6 GB` | Cần người/tool ngoài chuẩn bị mask | **Ưu tiên cho fixture và shot hero khó** |
| `rembg` (`birefnet-general`) | Gói `[matting]` tùy chọn (~`7.4 GiB` WS trên máy lớn) | Tự động cho nhiều shot | Dễ OOM trên VM `6 GB`, không commit model vào git | **Chỉ dùng trên PC đủ RAM hoặc fallback model nhẹ** |
| Background fill | `blur-fill` (Pillow), `opencv-inpaint` (`opencv-python`), `clone-mirror` (Pillow) | Chọn theo biên độ parallax | `blur-fill` lộ bóng ma nếu parallax lớn | Ghi rõ phương pháp vào `layer-report.json` |

## 4. Chính sách fallback

1. **Per-shot cutout fail:** fallback riêng shot đó về ngữ pháp `VP-906` (1 plate + hạt sáng + camera một hướng) và ghi rõ trong báo cáo (`SRC-692 §9`).
2. **Thiếu `[matting]` hoặc thiếu RAM:** báo lệnh cài rõ ràng, không làm lỗi các lệnh `vidkit` khác; ưu tiên `--manual-mask` hoặc model nhẹ hơn.
3. **Thiếu GPU encoder:** fallback về `libx264` không đổi màu/alpha âm thầm.

## 5. Ma trận fixture & lệnh xác minh (`054C`–`054I`)

| Task | Fixture / Test | Lệnh kiểm |
| :--- | :--- | :--- |
| `054C` | `test_cinematic_camera.py`, `test_cinematic_fullbleed.py` | `python -m unittest tests.module.project.test_cinematic_camera tests.unit.fx.test_cinematic_fullbleed` |
| `054D` | `test_cinematic_depth.py` (unit & module, gồm `test_bug_25d_01_*`) | `python -m unittest tests.unit.fx.test_cinematic_depth tests.module.project.test_cinematic_depth` |
| `054E` | `make_layers.py`, `test_aligned_cutout.py`, `test_background_fill.py`, `test_video_cutout.py` | `python -m unittest tests.unit.assets.test_aligned_cutout tests.unit.assets.test_background_fill tests.module.project.test_video_cutout` |
| `054F` | `test_cinematic_particles.py`, contact sheet 480p/720p | `python -m unittest tests.unit.fx.test_cinematic_particles` |
| `054G` | `test_video_sound.py`, `test_sound_mixer.py`, `test_audio_tools.py` | `python -m unittest tests.module.project.test_video_sound tests.unit.media.test_sound_mixer tests.integration.test_audio_tools` |
| Regression | `test_cinematic_timeline.py`, `test_vk165_rules.py`, `test_scene_key_catalogue.py`, `test_layer_contract.py`, `test_no_hard_assumptions.py` | `python -m unittest ...` |

## 6. Dependency, giới hạn phạm vi & lựa chọn còn mở

- **Dependencies:** `Pillow` (bắt buộc), `ffmpeg`/`ffprobe` (bắt buộc), `opencv-python` / `[motion]` (tùy chọn cho `opencv-inpaint`), `[matting]`/`rembg` (tùy chọn), liên quan cấu hình máy của `EPIC-052`.
- **Ngoài phạm vi:** không render cả phim `70:20`, không chuyển Drive, không gọi AI inpaint dịch vụ ngoài khi chưa có owner phê duyệt, không push/merge khi chưa được owner duyệt.
- **Lựa chọn còn mở & người quyết định:**

| Mục còn mở | Quyền quyết định |
| :--- | :--- |
| Nhận dạng nhóm `camera.continuity` tự động & chuẩn motion plot | Kỹ thuật nội bộ (`EPIC-054C`) |
| Chi tiết tách bus `ambience`/`foley`/`diegetic` riêng | Kỹ thuật nội bộ (`EPIC-054G`) |
| Nghiệm thu nghe thật trên loa điện thoại & duyệt `Test150` phim thật | Owner (`Nathan Tran`) |
| Dùng AI inpaint từ xa hoặc cấp lại media Drive / patch `TEST150` gốc | Owner (`Nathan Tran`) |
