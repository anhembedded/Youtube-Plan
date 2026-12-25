# EPIC-055A — Hợp đồng thiết kế tái cấu trúc `vidkit` Cinematic (hậu EPIC-054)

> **Baseline:** commit `9a9f1bb5` (`EPIC-054` `10/10` Done + nới `foreground` parallax `≤ 36 px @ 720p` + `scale_from`/`scale_to`).  
> **Ràng buộc bắt buộc đã kiểm (`test_dependencies.py`, `test_classes.py`, `test_scene_key_catalogue.py`):**
> - `vidkit.fx` là `PURE` (chỉ import `core`, `scene`; **không** import `media`, `project`).
> - Hàm `≤ 40` dòng, file `≤ 400` dòng (`cinematic_fullbleed.py` hiện **`399/400`** → bắt buộc tách module/helper).
> - Không dùng `dict`/`list`/call ở mức module (dùng `tuple` như `ZOOM_CAPS` hoặc trả từ hàm).
> - Không thêm `@dataclass` mới vào `models/` nếu chưa được duyệt vào `DATA_ALLOWLIST` (ưu tiên `tuple`/`NamedTuple` hoặc hàm thuần trong `impl/`).
> - Giữ nguyên tương thích ngược `VP-905`/`VP-906`, toàn bộ khóa JSON schema, và `MediaMeter` (không thêm `@abstractmethod` mới làm gãy `FakeMeter`).

---

## 0. Nguyên tắc mở rộng & thay thế hạ tầng (Design Seams)

Mỗi hợp đồng dưới đây được thiết kế theo giả định tính năng sẽ **mở rộng**, **đổi hạ tầng** (ví dụ CPU → OpenCV/GPU, `ffmpeg` → backend khác, thêm preset/máy mới) và cần **bảo trì lâu dài** mà không phá caller hiện hành:
- **`PlateCache` / `resolve_plate()`:** tách lớp cung cấp plate (in-process dict hôm nay → LRU/shared-memory/GPU texture sau này) khỏi logic `composite_depth`.
- **`CameraState`:** dùng hàm thuần trả tuple/NamedTuple bất biến; đổi easing/path solver mới (spline, keyframe) không phải sửa compositor hay validator.
- **`ParticlePipeline`:** preset đi qua `default_particle_options(kind)` (Strategy/table-driven); thêm loại hạt mới hoặc thay engine vẽ chỉ cần bổ sung entry/implementation.
- **`AudioTwoPass` & `DialogueQC`:** tách bước đo pass 1, áp gain tuyến tính, và kiểm thoại/mono thành hàm/module độc lập — đổi filter/limiter hay thêm bus mới (`ambience`/`foley`) không làm phình `StandardSoundCommand.run()`.

---

## 1. `PlateCache` / `sample_rgba()` (`EPIC-055B`)

| Thành phần | Hợp đồng |
| :--- | :--- |
| Sở hữu module | `vidkit.fx.impl.cinematic_depth` (pure, dùng `warp_in` giữ `CvImageWarper` tại chất lượng `final`) — **không** import `LocalFileFingerprintReader` hay `FilePicture` vào `fx` |
| Định danh cache | Caller truyền `key = (id(picture), picture.size, blur_px)` cục bộ trong render process (không pickle ảnh raster trong `ParallelSceneRenderer`); khi cần fingerprint file thật, `vidkit.project` đã tính qua `LocalFileFingerprintReader` |
| Contract màu / alpha | `ImageWarper.warp()` giữ thẳng **straight `RGBA`** (`Image.alpha_composite` chỉ nhận `RGBA`, cấm truyền `RGBa`). Blur vẫn dùng `convert("RGBa").filter(...).convert("RGBA")` 1 lần duy nhất |
| Bỏ sample `master` thừa | Trong `CinematicFullbleed.draw()`, khi `self._depth` không rỗng, khởi tạo nền bằng `Image.new("RGB", canvas.size, (0, 0, 0))` — **0 lần** gọi `self._sampler.sample(self._picture, ...)` |
| Lazy load (`VP-905`) | Chỉ resolve plate tại thời điểm cần (hoặc giữ lazy-safe wrapper) và bắt buộc qua `resolve()` cho `PictureReference` |

**Lệnh xác minh `055B`:** `python -m unittest tests.unit.fx.test_cinematic_depth tests.module.project.test_cinematic_depth tests.module.architecture.test_classes tests.module.architecture.test_dependencies`

---

## 2. `CameraState` thống nhất (`EPIC-055C`)

| Thành phần | Hợp đồng |
| :--- | :--- |
| Dạng dữ liệu | Hàm thuần `camera_state_at(t)` trả `NamedTuple` hoặc `tuple` (không thêm `@dataclass` mới vào `models/`): `(time, progress, zoom, crop, focal_x, focal_y, depth_progress, master_id)` |
| Công thức `depth_progress` | Dẫn xuất từ **chênh `zoom`/`pan` chưa clamp so với trạng thái trung tính** (độc lập với `focal - 0.5`), đảm bảo **không** reset tại biên nối `camera.continuity` (`1.04→1.05` sang `1.05→1.06`) và **không** bão hòa khi `macro-push 1.12` lệch tâm |
| `focal_x`, `focal_y` | Đồng nhất với tâm crop đã render (`_transform()`) để validator và motion plot khớp 100% pixel thật |
| Validator mode | `strict` (chỉ raise `VidkitError` cho cặp khai báo `camera.continuity`); `report` (quét **mọi** scene gồm scene 0 cho `_mid_clip_reversals` và mọi cặp cùng `master_id`, **không** phá `VP-906_vi`) |
| Unwrap | Một helper `unwrap_camera(layer)` dùng chung đi theo chuỗi `_inner` |
| Backward compat | Giữ `depth_phase(crop, size, source_size)` và `check_cinematic_continuity(video)` làm wrapper mỏng |

**Lệnh xác minh `055C`:** `python -m unittest tests.module.project.test_cinematic_camera tests.unit.fx.test_cinematic_fullbleed tests.module.architecture.test_classes tests.module.architecture.test_dependencies`

---

## 3. `ParticlePipeline` & Halation `1/4 resolution` (`EPIC-055D`)

| Quy tắc | Chi tiết |
| :--- | :--- |
| Module-level presets | `DEFAULT_PARTICLE_PRESETS` khai dạng **nested `tuple`** hoặc trả từ hàm `default_particle_options(kind)` (tuân `test_no_module_level_state_or_instances`), phủ toàn bộ `FOREGROUNDS` (`warm-bokeh`, `candle-bokeh`, `dust`, `sun-dust`, `rain`, `mist`, `red-glow`) |
| Một đường mặc định | Mọi preset mặc định đi qua `particle_tile` (`RGBa` blur) + `particle_frame` (subpixel `BICUBIC` guard biên `≥ 2 px`). `mist`/`red-glow` có default riêng, không crash khi thiếu `particle_options` |
| Legacy opt-in | `_build_foreground_sprite` cũ chuyển thành tham số Python-only `legacy_particles: bool = False` trên `CinematicFullbleed.__init__` (không thêm khóa JSON để không động `scene_keys.py`) |
| Tách file | Tách helper khỏi `cinematic_fullbleed.py` (đang `399/400` dòng) để đảm bảo còn dư biên bảo trì |
| Halation `1/4 resolution` | `practical_light()` downscale RGB + mask xuống `(max(1, w // 4), max(1, h // 4))`, blur `radius / 4`, upscale bilinear rồi `screen` lên khung gốc |
| Thứ tự composite | `depth composite` (có `particle_between` nếu khai) → `grade/flicker` → `practical_light` → `top foreground` → `vignette` → `grain` → `letterbox` |

**Lệnh xác minh `055D`:** `python -m unittest tests.unit.fx.test_cinematic_particles tests.unit.fx.test_cinematic_fullbleed tests.module.architecture.test_classes tests.module.architecture.test_dependencies`

---

## 4. `AudioTwoPass` & `DialogueQC` (`EPIC-055E`)

| Thành phần | Hợp đồng |
| :--- | :--- |
| Pass 1 / Pass 2 `loudnorm` | Giữ `FfmpegSoundMixer.command(..., loudness)` **100% tương thích ngược** khi không có pass-1 stats. Thêm hàm đo pass 1 lấy `input_i, input_tp, input_lra, input_thresh, target_offset` rồi dựng pass 2 với `linear=true` |
| Chống overshoot thật (true peak) | Chạy `alimiter=limit=...:level=disabled` **trước** `aresample={rate}` (tại `192 kHz` oversampled) để chặn **inter-sample true peak** `≤ -1.0 dBTP` trên cả xung `0 dBFS` |
| Stem parity & bảo toàn `_voice.wav` | **Không ghi đè** `{name}_voice.wav` / `{name}_music.wav` chưa chuẩn hóa (để `measure_scenes()` và `test_video_sound.py` giữ nguyên). Xuất stem đã áp gain tuyến tính (`target_lufs - input_i` dB) sang tên riêng (`{name}_voice-norm.wav`, `{name}_bgm-ducked-norm.wav`, `{name}_sfx-norm.wav`); nếu `input_tp + gain > target_TP` thì ghi rõ `linear_mode: false` |
| Sidechain cấu hình được | Tham số `threshold` dùng đơn vị **biên độ tuyến tính** (mặc định `0.03`, khớp `test_sound_mixer.py`), truyền qua hàm/tuple để tránh `@dataclass` mới |
| Module `DialogueQC` riêng | Đặt hàm thuần trong `vidkit.project.impl.dialogue_qc` (không thêm `@abstractmethod` vào `MediaMeter` để không gãy `FakeMeter`): tính **aggregate dialogue-gated LUFS**, `voice_over_bgm_db`, `voice_over_sfx_db`, `SOUND-PEAK` (`> -1.0 dBTP`), và **mono fold-down** |
| Giới hạn dòng | `StandardSoundCommand.run()` phải `≤ 35` dòng sau khi tách `dialogue_qc` |

**Lệnh xác minh `055E`:** `python -m unittest tests.unit.media.test_sound_mixer tests.module.project.test_video_sound tests.integration.test_audio_tools tests.module.architecture.test_classes tests.module.architecture.test_dependencies`

---

## 5. Ma trận mở khóa `055B..055F`

| Task | Đầu ra chính | Phụ thuộc |
| :--- | :--- | :--- |
| `EPIC-055B` | `PlateCache` (in-process, straight `RGBA`) + 0 sample `master` thừa | `055A` |
| `EPIC-055C` | `camera_state_at(t)` + validator `strict \| report` | `055A`, `055B` |
| `EPIC-055D` | `default_particle_options(kind)` + `practical_light()` `1/4 res` | `055A`, `055B` |
| `EPIC-055E` | 2-pass linear `loudnorm` (`192 kHz` `alimiter`) + `dialogue_qc` | `055A` |
| `EPIC-055F` | Review độc lập toàn bộ `git diff` (`Keep` / `Refactor` / `Follow-up`) | `055B..055E` |
