# D-197 — `vidkit`: thiết kế 14 khả năng AI-first, đo chi phí dựng và thứ tự triển khai

**Scope:** [EPIC-035](../../Tasks/epics/EPIC-035_vidkit-ai-first-engine/README.md) ([EPIC-035B](../../Tasks/epics/EPIC-035_vidkit-ai-first-engine/completed/EPIC-035B_design-fourteen-capabilities.md))
**Date:** 2026-12-02
**Status:** Accepted (rà độc lập `EPIC-035C` Vòng 2 `PASS`, 2026-12-02)
**Decided by:** Trợ lý, trong phạm vi owner duyệt ([SRC-533](../README.md#7-source-register)) và triết lý AI-first tại [D-196](D-196_vidkit-ai-first-philosophy-and-intent-module.md). Không thêm gói bên thứ ba.
**Answers:** EPIC-035B

| Label | Meaning |
| :--- | :--- |
| ✅ Fact | đã xác nhận từ nguồn có tên hoặc đo thực tế, kèm ngày |
| 🔵 Proposed | thiết kế đề xuất cho 14 khả năng, chờ rà ở `EPIC-035C` |

---

## 1. Mục tiêu, chi phí đo thực tế & đích chung

### 1.1 Đo chi phí dựng thực tế (1920×1080, 30 khung, máy Windows của owner, 2026-12-02)

✅ Fact (đo trực tiếp bằng Python 3 + Pillow + NumPy trên `1920×1080` RGBA, trung bình 30 khung; so với mốc dựng `1080p` thực tế `~116 ms/khung` của `VP-022_en` ghi ở `EPIC-025`):

| Phép đo | Thời gian đo (`ms/khung`) | Tỉ lệ so với ghép cơ bản (`5,07 ms`) | Tỉ lệ ước so với khung `VP-022_en` (`116 ms`) | Kết luận thiết kế (`CR-2`) |
| :--- | :-: | :-: | :-: | :--- |
| Ghép `alpha_composite` cơ bản 1080p | `5,07` | mốc | — | — |
| **Motion blur** (trộn 3 khung Pillow `Image.blend`) | `12,33` | `+243%` | `+10,6%` | **Tắt mặc định ở `preview`**, chỉ bật ở `final` hoặc khi vận tốc lớp vượt ngưỡng (`auto`), `0%` khi không chuyển động. |
| **2.5D Parallax** (2 lớp `AFFINE` + ghép) | `119,67` | `+2.261%` | `+103%` | Chỉ chạy trên cảnh có khai `parallax`; `0%` trên cảnh thường. |
| **Chỉnh màu** (`Pillow Color3DLUT 17³`) | `35,23` | `+695%` | `+30,4%` | Nên áp qua bộ lọc `ffmpeg` (`lut3d`/`curves`) ở bước mã hóa cho toàn video (tránh `35 ms/khung` trong Python) hoặc chỉ chạy khi gói bật `look`. |

### 1.2 Đích số dòng mỗi phút (`EPIC-035` §2)
- Hôm nay (`VP-021_en`, 2026-12-02): `5.790` dòng / `533,6 s` = **`651 dòng/phút`**.
- **Đích:** **`<= 260 dòng/phút`** (giảm ít nhất **60%** trên một video dựng lại bằng ý định, đo ở `EPIC-035T`).

---

## 2. Thứ tự triển khai, tệp chung và mã `VK-nnn`

### 2.1 Thứ tự chạy một chuỗi (`D → S`) và quy tắc nâng `S → B`
- Các task sửa chung `scene_keys.py`, `intent_keys.py`, `layer_factories.py`, `scene_file_reader.py`, `USAGE.md`, `KEYS.md`, `use-vidkit/SKILL.md`, `test_classes.py`, `test_traceability.py`.
- `VK-113..127` được giữ ở mức `S` trong `SPEC.md` suốt pha thiết kế để `test_traceability.py` (`VK-46`) không đỏ sớm; **mỗi task `EPIC-035D..R` nâng mã `VK-nnn` của mình từ `S` lên `B` trong cùng commit với cài đặt và test mang tên `test_vkNNN_*`**.
- **Cổng trung gian giữ sạch hướng phụ thuộc (`D-072`, `VK-43`):**
  - `core` thêm `@dataclass(frozen=True)` `MotionSample(t: float, x: float, y: float, speed_px_s: float, blur_active: bool)` (đơn vị: giây, px, px/s).
  - `scene.Layer` thêm phương thức tùy chọn `motion_samples(self, times: tuple[float, ...], ctx: object) -> tuple[MotionSample, ...]` (mặc định trả rỗng). `qa` chỉ nhập `core` và `scene`, **không bao giờ** nhập `fx`, `render`, `assets` hay `media`.
  - `scene/contracts/layer_motion.py` giữ `MotionCurve` và `EasingPreset` dùng chung cho cả `intent` (`enter`/`exit`/`emphasis`) và `fx` (`TextAnimator`), nên `fx` không nhập `intent`.

Thứ tự chạy tuần tự:
1. **`EPIC-035D`** (`VK-113`): Module `intent` + 5 luật/test AI-first + `VidkitError.pointer` (nền cho mọi khả năng).
2. **`EPIC-035E`** (`VK-114`): Kiểu vào/ra và keyframe cho mọi lớp (đặt nền `LayerMotion` / `AnimatedLayer`).
3. **`EPIC-035F`** (`VK-115`): Mask và blend theo hiện vật.
4. **`EPIC-035G`** (`VK-116`): Tông màu của ngách + lint lệch màu.
5. **`EPIC-035H`** (`VK-117`): Motion blur tự động (dùng lại thông tin vận tốc từ `E`).
6. **`EPIC-035I`** (`VK-118`): Hoạt họa chữ có tên, khớp lời (dùng lại `MotionCurve` của `E`).
7. **`EPIC-035J`** (`VK-119`): Hình vẽ neo vào hiện vật (dùng `subjects` + `mask` của `F`).
8. **`EPIC-035K`** (`VK-120`): 2.5D parallax từ lớp đã tách.
9. **`EPIC-035L`** (`VK-121`): Âm thanh động (ducking, tiếng nền).
10. **`EPIC-035M`** (`VK-122`): Footage chống rung và đổi tốc độ neo vào lời.
11. **`EPIC-035N`** (`VK-123`): Mẫu cảnh có tham số (đóng gói các khả năng `E..M`).
12. **`EPIC-035O`** (`VK-124`): Một dự án hai định dạng (`16:9` và `9:16`).
13. **`EPIC-035P`** (`VK-125`): Báo cáo chuyển động bằng số `video-motion` (đọc `Layer.motion_samples` của `E`, `H`, `K`, `M`).
14. **`EPIC-035Q`** (`VK-126`): Chuyển cảnh có tên trong gói ngách.
15. **`EPIC-035R`** (`VK-127`): Component Remotion dùng chung, props có kiểu và lint.
16. **`EPIC-035S`**: Đưa vào hướng dẫn (`USAGE.md`, `use-vidkit`, `write-storyboard`).

---

## 3. Thiết kế 14 khả năng (mỗi khả năng: phương án, ý định/thô, kiểm không cần mắt, hợp đồng, test 4 mức, bảo toàn ảnh vàng)

### 3.1 `EPIC-035E` (`VK-114`) — Kiểu vào/ra có tên và keyframe cho mọi lớp
- **Phương án:** A. Thêm tham số vào từng `FX-nn` riêng lẻ (lặp 29 lần) vs **B. Bọc biến đổi `AnimatedLayer` ở `scene` + bảng kiểu vào/ra có tên (`enter`/`exit`/`emphasis`) ở `intent` (Chọn B)**.
- **Khóa ý định & thô:** Ý định: `enter`, `exit`, `emphasis` (tên kiểu trong gói ngách, neo vào `until`/mốc lời). Thô: `keys: [{t, x, y, scale, opacity, rotate}]` (`t` giây, `x, y` px, `scale` hệ số, `opacity` `[0..1]`, `rotate` độ). Mặc định gói: `animations.<tên>`.
- **Kiểm không cần mắt:** `video-frame --info` in `transform(x, y, scale, opacity, rotate)` tại `t`; `Layer.motion_samples` xuất vận tốc cho `video-motion`.
- **Hợp đồng:** `scene/contracts/layer_motion.py` (`LayerMotion(abc.ABC): sample(t: float, span: Span) -> LayerTransform`), `scene/impl/animated_layer.py`. Tiền/hậu điều kiện: `span.start <= span.end`; ngoài `span` trả opacity 0 hoặc kẹp biên theo chế độ; sai tên kiểu ném `VidkitError` có `pointer`+`fix`.
- **Test 4 mức (`test_vk114_*`):** Unit nội suy/kẹp; Module `AnimatedLayer` + `--info`; Integration dựng clip 2s; Regression ảnh vàng cũ giữ nguyên 100% khi không khai `enter`/`keys`.

### 3.2 `EPIC-035F` (`VK-115`) — Mask và blend theo hiện vật
- **Phương án:** A. Vẽ mask trực tiếp trong `FX-02` vs **B. `Blender`/`MaskSpec` ở `core` + `MaskedLayer` ở `scene`, nhận `subject` từ sổ video hoặc `Picture` đã nạp sẵn bởi `project`/`assets` (Chọn B)**.
- **Khóa ý định & thô:** Ý định: `mask: {"subject": "soldiers", "feather": ...}`, `blend: "multiply" | "screen" | "overlay"`. Thô: `mask.box` (px) hoặc `mask.picture` (`assets` nạp sẵn thành `Picture`, `scene` **không** đọc tệp). Mặc định gói: `masks.feather` (px).
- **Kiểm không cần mắt:** `--info` in hộp mask (px) và chế độ blend; `LINT-MASK-EMPTY` báo nếu `subject` không tồn tại.
- **Hợp đồng:** `core/contracts/blender.py` (`Blender(abc.ABC): blend(base: Image, top: Image, mode: str, mask: Image | None) -> Image`), `scene/impl/masked_layer.py`. Tiền/hậu điều kiện: kích thước `mask` khớp lớp; `feather >= 0`; thiếu `subject` báo `LINT-MASK-EMPTY` có `pointer`+`fix`.
- **Test 4 mức (`test_vk115_*`):** Unit alpha/blend; Module `MaskedLayer` + lint; Integration clip 2s; Regression ảnh vàng không đổi khi không dùng mask.

### 3.3 `EPIC-035G` (`VK-116`) — Tông màu của ngách, lint lệch màu
- **Phương án:** A. Chỉnh màu từng lớp trong Python (`35,23 ms/khung`) vs **B. `ColourGrader(abc.ABC)` ở `render/contracts/` cài bằng `ffmpeg` (`lut3d`/`curves`) ở `media/impl/ffmpeg_grader.py` (bỏ qua khi `--quality preview`), kèm `LookDriftRule` ở `qa/impl/look_drift_rule.py` đọc trực tiếp `Scene.frame(t, ctx)` (không nhập `assets`/`media`) (Chọn B)**.
- **Khóa ý định & thô:** Ý định: `look: "archive_warm"` (hoặc mặc định gói). Thô: `lut: "<tệp .cube>"` / `grade: {temp, contrast}`.
- **Kiểm không cần mắt:** `--info` in tên `look` đang áp; `LINT-LOOK-DRIFT` đo độ lệch nhiệt độ màu/histogram trên `Scene.frame(t, ctx)` so với ngưỡng gói; `--compare` so trước/sau.
- **Hợp đồng:** `render/contracts/colour_grader.py` (`grade_video(src: Path, dst: Path, profile: LookProfile) -> None`), `media/impl/ffmpeg_grader.py`, `qa/impl/look_drift_rule.py`. Sai đường dẫn LUT ném `VidkitError` có `pointer`+`fix`.
- **Test 4 mức (`test_vk116_*`):** Unit parse `LookProfile`; Module `LookDriftRule` ca dương/âm; Integration `ffmpeg lut3d`; Regression ảnh vàng giữ nguyên khi `look` tắt / `preview`.

### 3.4 `EPIC-035H` (`VK-117`) — Motion blur tự động
- **Phương án:** A. Bật toàn khung qua `ffmpeg tmix` vs **B. Chốt cơ chế `MotionBlurPolicy(abc.ABC)` ở `render/contracts/motion_blur.py` + `MotionBlurRenderer` ở `render/impl/motion_blur_renderer.py`: thực hiện 3-tap `Image.blend` trên từng khung của lớp chuyển động nhanh, chỉ bật ở `final` khi `MotionSample.speed_px_s > threshold_px_s`; tắt ở `preview` (Chọn B)**.
- **Khóa ý định & thô:** Ý định: `motion_blur: "auto" | "off"`. Thô: `motion_blur: {"samples": 3, "shutter": 0.5, "threshold_px_s": 120.0}`. Mặc định gói: `motion_blur: "auto"`.
- **Kiểm không cần mắt:** `--info` ghi `motion_blur: active/off`; `Layer.motion_samples` xuất `blur_active` cho `video-motion`.
- **Hợp đồng:** `render/contracts/motion_blur.py` (`should_blur(speed_px_s: float, quality: str) -> bool`, đơn vị `px/s`), `render/impl/motion_blur_renderer.py`. `samples >= 1`, `0 < shutter <= 1.0`.
- **Test 4 mức (`test_vk117_*`):** Unit ngưỡng vận tốc; Module so ảnh có/không blur; Integration `preview` không đổi; Regression ảnh vàng tĩnh giữ nguyên 100%.

### 3.5 `EPIC-035I` (`VK-118`) — Hoạt họa chữ có tên, khớp lời
- **Phương án:** A. Dùng Remotion cho mọi chữ vs **B. `TextAnimator(abc.ABC)` trong `fx/contracts/text_animator.py` dùng chung `MotionCurve` của `scene` (`typewriter`, `word_pop`, `line_rise`), không cần Node.js và `fx` không nhập `intent` (Chọn B)**.
- **Khóa ý định & thô:** Ý định: `text_style: "line_rise"`, `sync: "words"`. Thô: `text_anim: {mode, delay_s, stagger_s}`. Mặc định gói: `typography.anim`.
- **Kiểm không cần mắt:** `--info` in các từ đang hiện tại `t` và `bounds`; `LINT-OVERLAP` kiểm trên hộp bao toàn câu.
- **Hợp đồng:** `fx/contracts/text_animator.py`, `fx/impl/text_animators.py`. Tiền điều kiện: `delay_s >= 0`, `stagger_s >= 0`; style lạ ném `VidkitError` có `pointer`+`fix`.
- **Test 4 mức (`test_vk118_*`):** Unit tách từ theo thời gian; Module golden & lint overlap; Integration clip 2s; Regression `FX-07` cũ không đổi.

### 3.6 `EPIC-035J` (`VK-119`) — Hình vẽ neo vào hiện vật
- **Phương án:** A. Ghi tọa độ `x, y, w, h` cho mũi tên/vòng tròn vs **B. `AnchoredShapeLayer` trong `fx/impl/anchored_shape.py` (sau `ShapeAnchor(abc.ABC)` ở `fx/contracts/`) neo vào `callouts[].target` từ `subjects` và quy đổi tọa độ ảnh qua `Camera` tại `t` (Chọn B)**.
- **Khóa ý định & thô:** Ý định: `callouts: [{"target": "soldiers", "shape": "circle" | "arrow", "label": "..."}]`. Thô: `box: [x0, y0, x1, y1]` (px). Mặc định gói: `callout_style`.
- **Kiểm không cần mắt:** `--info` in tọa độ màn hình (px) đã quy đổi tại `t`; `LINT-SUBJECT` kiểm `target` tồn tại.
- **Hợp đồng:** `fx/contracts/shape_anchor.py`, `fx/impl/anchored_shape.py`. Tiền điều kiện: `target` thuộc `subjects` của ảnh; thiếu báo `LINT-SUBJECT` có `pointer`+`fix`.
- **Test 4 mức (`test_vk119_*`):** Unit biến đổi tọa độ ảnh→màn hình; Module golden & lint; Integration clip 2s; Regression không ảnh hưởng `FX-03`/`FX-04`.

### 3.7 `EPIC-035K` (`VK-120`) — 2.5D parallax từ lớp đã tách
- **Phương án:** A. Thêm thư viện ước độ sâu AI (cần owner duyệt) vs **B. `ParallaxLayer` ở `fx/impl/parallax_layer.py` (sau `ParallaxPolicy(abc.ABC)` ở `fx/contracts/`) nhận 2–3 `Picture` đã tách với hệ số độ sâu không thứ nguyên `depth` (`0.0..2.0`, `1.0` là mặt phẳng tiêu chuẩn) và xuất `Layer.motion_samples` cho `qa` (Chọn B)**.
- **Khóa ý định & thô:** Ý định: `parallax: {"layers": [{"picture": "VA-01_bg", "depth": 0.3}, {"picture": "VA-01_fg", "depth": 1.0}], "move": "drift"}`. Thô: `depth` từng lớp. Mặc định gói: `parallax.amplitude_px`.
- **Kiểm không cần mắt:** `--info` in độ dịch `(dx, dy)` (px) từng lớp tại `t`; `video-motion` đọc `Layer.motion_samples` (không nhập `fx`).
- **Hợp đồng:** `fx/contracts/parallax_policy.py`, `fx/impl/parallax_layer.py`. `depth >= 0`, ít nhất 2 lớp; sai ném `VidkitError` có `pointer`+`fix`.
- **Test 4 mức (`test_vk120_*`):** Unit tỉ lệ dịch theo `depth`; Module golden & `motion_samples`; Integration clip 2s; Regression `0%` chi phí và 0 đổi ảnh vàng khi không khai `parallax`.

### 3.8 `EPIC-035L` (`VK-121`) — Âm thanh động (tự hạ nhạc, tiếng nền)
- **Phương án:** A. Chỉ đặt `below_db` tĩnh vs **B. `AudioDucker(abc.ABC)` ở `audio/contracts/ducker.py` + `FfmpegDucker` ở `media/impl/ffmpeg_ducker.py` (`sidechaincompress`) + tiếng nền `ambience` (Chọn B)**.
- **Khóa ý định & thô:** Ý định: `music: {"id": "BGM-01", "duck": "auto"}`, `ambience: "rain_soft"`. Thô: `duck: {threshold_db, ratio, attack_ms, release_ms}` (đơn vị dB, tỉ số, ms). Mặc định gói: `audio.duck`.
- **Kiểm không cần mắt:** `video-sound` báo độ chênh `voice - music` theo cảnh (`AU-1`, `AU-4`) và mức hạ thực tế.
- **Hợp đồng:** `audio/contracts/ducker.py`, `media/impl/ffmpeg_ducker.py`. `attack_ms > 0`, `release_ms > 0`, `ratio >= 1.0`; thiếu tệp ném `VidkitError` có `pointer`+`fix`.
- **Test 4 mức (`test_vk121_*`):** Unit kế hoạch ducking; Module fake `Media`; Integration `video-sound` đo LUFS; Regression cảnh không khai `duck: auto` giữ nguyên đường trộn cũ.

### 3.9 `EPIC-035M` (`VK-122`) — Footage chống rung và đổi tốc độ neo vào lời
- **Phương án:** A. Xử lý video ngoài `vidkit` vs **B. Khai báo cổng `FootageFilter(abc.ABC)` ở `render/contracts/footage_filter.py`, cài đặt bởi `FfmpegFootageFilter` ở `media/impl/ffmpeg_footage_filter.py` (`vidstabdetect`/`vidstabtransform`, lùi về `deshake` nếu bản `ffmpeg` thiếu `libvidstab`, và `setpts`/`minterpolate`), kèm kiểm tra `ENV-VIDSTAB` ở `video-doctor` (`VK-111`) (Chọn B)**.
- **Khóa ý định & thô:** Ý định: `clip: {"id": "CL-01", "stabilize": true, "fit_to_speech": true}`. Thô: `speed: 0.85` (hệ số > 0), `stabilize: {shakiness, smoothing}`. Mặc định gói: `clip.stabilize`.
- **Kiểm không cần mắt:** `--info` in `speed` tính được và trạng thái `stabilized`; `Layer.motion_samples` báo tốc độ clip cho `video-motion`.
- **Hợp đồng:** `render/contracts/footage_filter.py`, `media/impl/ffmpeg_footage_filter.py`. `speed > 0`; clip quá ngắn không khớp `fit_to_speech` ném `VidkitError` có `pointer`+`fix`.
- **Test 4 mức (`test_vk122_*`):** Unit tính `speed` từ độ dài lời; Module fake `FootageFilter`; Integration clip 2s & `video-doctor`; Regression `FX-17` cũ giữ nguyên.

### 3.10 `EPIC-035N` (`VK-123`) — Mẫu cảnh có tham số
- **Phương án:** A. Copy-paste JSON cảnh (hiện nay) vs **B. `TemplateExpander(abc.ABC)` trong `intent/contracts/template_expander.py` nhận `IntentScene` + `templates: dict[str, dict]` đã được `project` nạp sẵn qua `assets` (giữ `intent` thuần, không I/O) (Chọn B)**.
- **Khóa ý định & thô:** Ý định: `{"name": "SC-4", "template": "archive_reveal", "params": {"picture": "VA-10", "quote": "..."}}`. Thô: viết `shots` hoặc `layers` đầy đủ.
- **Kiểm không cần mắt:** `ExpansionReport` + `--info` ghi rõ mẫu đã dùng và các lớp sinh ra; thiếu `param` ném `VidkitError` có `pointer`+`fix`.
- **Hợp đồng:** `intent/contracts/template_expander.py`, `intent/impl/default_template_expander.py`. Không I/O trong `intent`.
- **Test 4 mức (`test_vk123_*`):** Unit thay tham số & lỗi thiếu `param`; Module đối chiếu cảnh sinh ra với cảnh tay; Integration `--info`; Regression cảnh không dùng `template` không đổi.

### 3.11 `EPIC-035O` (`VK-124`) — Một dự án hai định dạng (`16:9` và `9:16`)
- **Phương án:** A. Viết 2 tệp `scenes.json` riêng vs **B. `FormatReframer(abc.ABC)` trong `intent/contracts/reframer.py` đọc `IntentScene` và `subjects` (px) để cắt khung `9:16` quanh chủ thể, lấy cỡ chữ/vùng an toàn từ cấu hình định dạng của gói (Chọn B)**.
- **Khóa ý định & thô:** Ý định: `video-make <dự án> --format 9x16` (hoặc `16x9`). Thô: `overrides.9x16` trong shot nếu chỉnh tay một cảnh.
- **Kiểm không cần mắt:** `LINT-SAFE-AREA` và `LINT-SUBJECT` chạy cho cả hai định dạng; `--info` in hộp cắt `9:16` (px).
- **Hợp đồng:** `intent/contracts/reframer.py`, `intent/impl/subject_reframer.py`. Hộp cắt luôn nằm trong `[0..pic_w, 0..pic_h]`; thiếu `subjects` báo `Diagnostic` có `pointer`+`fix`.
- **Test 4 mức (`test_vk124_*`):** Unit tính hộp cắt không tràn biên; Module lint 2 định dạng; Integration dựng 2s cả `16:9` và `9:16`; Regression `16:9` mặc định không đổi.

### 3.12 `EPIC-035P` (`VK-125`) — `video-motion`: báo cáo chuyển động bằng số
- **Phương án:** A. Chế độ `--watch` mở cửa sổ xem (chỉ giúp người) vs **B. Lệnh `video-motion <dự án> [--scene ...] [--json]` dùng `MotionAnalyzer(abc.ABC)` ở `qa/contracts/motion_analyzer.py` chỉ đọc `Scene` + `Layer.motion_samples` (thuần `core`+`scene`), xuất tốc độ (px/s), đoạn đứng yên (s), độ dài cú lia (px) và trạng thái `blur_active` (Chọn B)**.
- **Khóa ý định & thô:** Lệnh CLI `video-motion`.
- **Kiểm không cần mắt & JSON (`D-179`):** Khung `--json` (`vidkit: 1`) thêm khóa `"motion": {"scenes": [{"name": str, "max_speed_px_s": float, "still_seconds": float, "pan_px": float, "blur_active": bool}]}` (và cập nhật `CONTRACTS.md`).
- **Hợp đồng:** `qa/contracts/motion_analyzer.py`, `qa/impl/default_motion_analyzer.py`, `project/impl/video_motion_cli.py`. Cảnh không tồn tại ném `VidkitError` có `pointer`+`fix`.
- **Test 4 mức (`test_vk125_*`):** Unit tính vận tốc/đứng yên; Module `qa` không nhập `fx`/`render`; Integration `video-motion --json`; Regression `video-check`/`video-build` không đổi.

### 3.13 `EPIC-035Q` (`VK-126`) — Chuyển cảnh có tên trong gói ngách
- **Phương án:** A. Khai `Transition` thủ công ở từng `join` vs **B. Khóa ý định thống nhất: `transition: "archive_dissolve"` trên shot và `join: {"style": "archive_dissolve"}` ở đầu tệp đều tra bảng `transitions.<tên>` trong gói ngách (`duration_s`, `curve`, `sfx`) qua `intent` (Chọn B)**.
- **Khóa ý định & thô:** Ý định: `transition: "<tên>"` (shot) / `join.style: "<tên>"` (tệp). Thô: `join: {kind, seconds}`. Mặc định gói: `transitions.<tên>`.
- **Kiểm không cần mắt:** `--info` in tên chuyển cảnh và thời lượng tại điểm nối; tên lạ ném `VidkitError` có `pointer`, gợi ý `difflib` + `fix`.
- **Hợp đồng:** `intent` mở rộng `IntentPack.transitions`, `scene` registry. `duration_s >= 0`.
- **Test 4 mức (`test_vk126_*`):** Unit tra tên gói & gợi ý `difflib`; Module khung chuyển cảnh; Integration `--info`; Regression `join` cũ giữ nguyên.

### 3.14 `EPIC-035R` (`VK-127`) — Component Remotion dùng chung, props có kiểu và lint
- **Phương án:** A. Mỗi video tự viết TSX riêng trong `motions` vs **B. Thư viện component chuẩn trong `tools/vidkit/remotion/src/shared/` kèm `remotion_components.json`, kiểm định qua cổng `RemotionPropChecker(abc.ABC)` ở `project/contracts/remotion_prop_checker.py` cài bởi `JsonSchemaRemotionPropChecker` ở `project/impl/remotion_prop_checker.py` (Chọn B)**.
- **Khóa ý định & thô:** Ý định: `motion: {"component": "LowerThird", "props": {...}}`. Thô: `motions` tùy chỉnh. Mặc định gói: `remotion.theme`.
- **Kiểm không cần mắt:** `SceneFileReader` gọi `RemotionPropChecker` kiểm kiểu props trước khi gọi Node; `--info` in danh sách `motion` đang hoạt động tại `t`.
- **Hợp đồng:** `project/contracts/remotion_prop_checker.py`, `project/impl/remotion_prop_checker.py`, `remotion/src/shared/`. Props sai kiểu hoặc thiếu ném `VidkitError` có `pointer`+`fix`.
- **Test 4 mức (`test_vk127_*`):** Unit kiểm props sai kiểu có `pointer`+`fix`; Module kiểm lược đồ `remotion_components.json`; Integration render 1s component chung; Regression `motions` cũ giữ nguyên.

---

## 4. Bảng kiểm 5 nguyên tắc AI-first cho cả 14 khả năng (`CR-1`)

| Task | `VK-nnn` | 1. Ý định trước | 2. Mặc định gói | 3. Kiểm không cần mắt | 4. Lỗi có `pointer`+`fix` | 5. Thay đổi nhỏ |
| :--- | :-: | :--- | :--- | :--- | :--- | :--- |
| `E` | `VK-114` | `enter`/`exit`/`emphasis` | `animations.*` | `--info` transform + `video-motion` | `intent_keys` + `Diagnostic` | 1 dòng trên shot |
| `F` | `VK-115` | `mask.subject`, `blend` | `masks.feather` | `--info` + `LINT-MASK-EMPTY` | `pointer`+`fix` khi thiếu subject | Đổi `subject` 1 dòng |
| `G` | `VK-116` | `look` tên gói | `look` mặc định kênh | `--info` + `LINT-LOOK-DRIFT` + `--compare` | `Diagnostic` khi `look` lạ | Đổi 1 khóa ở gói |
| `H` | `VK-117` | `motion_blur: auto` | `motion_blur` gói | `--info` + `video-motion` | Kiểm kiểu `intent_keys` | Bật/tắt 1 khóa |
| `I` | `VK-118` | `text_style`, `sync` | `typography.anim` | `--info` từ hiện + `LINT-OVERLAP` | `Diagnostic` style lạ | 1 khóa trên shot |
| `J` | `VK-119` | `callouts[].target` | `callout_style` | `--info` hộp đã quy đổi + `LINT-SUBJECT` | `pointer`+`fix` khi `target` thiếu | 1 mục trong `callouts` |
| `K` | `VK-120` | `parallax.layers` | `parallax.amplitude` | `--info` `(dx, dy)` + `video-motion` | Kiểm `picture`/`depth` | 1 dòng mỗi lớp |
| `L` | `VK-121` | `duck: auto`, `ambience` | `audio.duck` | `video-sound` LUFS/cảnh | `VidkitError` khi thiếu file | 1 khóa trên `music` |
| `M` | `VK-122` | `stabilize`, `fit_to_speech` | `clip.stabilize` | `--info` speed + `video-motion` | `VidkitError` nếu clip không khớp | 1 khóa trên `clip` |
| `N` | `VK-123` | `template` + `params` | Thư mục mẫu của gói | `ExpansionReport` + `--info` | `pointer`+`fix` thiếu `param` | 1 khối `params` |
| `O` | `VK-124` | `--format 9x16\|16x9` | Vùng an toàn theo format | `LINT-SAFE-AREA` + `--info` | `Diagnostic` khi thiếu `subjects` | 1 cờ CLI, 0 sửa cảnh |
| `P` | `VK-125` | CLI `video-motion` | Ngưỡng đứng yên gói | Chính lệnh xuất số + `--json` | `VidkitError` cảnh không tồn tại | Chạy 1 lệnh |
| `Q` | `VK-126` | `transition` có tên | `transitions.*` | `--info` điểm nối | `difflib` + `fix` tên lạ | 1 khóa trên shot |
| `R` | `VK-127` | `component` + `props` | `remotion.theme` | Kiểm props + `--info` | `pointer`+`fix` sai kiểu prop | Đổi `props` 1 dòng |
