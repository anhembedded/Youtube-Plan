# D-197 — `vidkit`: thiết kế 14 khả năng AI-first, đo chi phí dựng và thứ tự triển khai

**Scope:** [EPIC-035](../../Tasks/epics/EPIC-035_vidkit-ai-first-engine/README.md) ([EPIC-035B](../../Tasks/epics/EPIC-035_vidkit-ai-first-engine/completed/EPIC-035B_design-fourteen-capabilities.md))
**Date:** 2026-12-02
**Status:** Proposed (chờ rà độc lập ở `EPIC-035C`)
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

### 2.1 Thứ tự chạy một chuỗi (`D → S`)
Các task sửa chung `scene_keys.py`, `intent_keys.py`, `layer_factories.py`, `scene_file_reader.py`, `USAGE.md`, `KEYS.md`, `use-vidkit/SKILL.md`, `test_classes.py`, `test_traceability.py`. Chạy tuần tự:
1. **`EPIC-035D`** (`VK-113`): Module `intent` + 5 luật/test AI-first (nền cho mọi khả năng).
2. **`EPIC-035E`** (`VK-114`): Kiểu vào/ra và keyframe cho mọi lớp (đặt nền `LayerTransform` / `MotionCurve`).
3. **`EPIC-035F`** (`VK-115`): Mask và blend theo hiện vật.
4. **`EPIC-035G`** (`VK-116`): Tông màu của ngách + lint lệch màu.
5. **`EPIC-035H`** (`VK-117`): Motion blur tự động (dùng lại thông tin vận tốc từ `E`).
6. **`EPIC-035I`** (`VK-118`): Hoạt họa chữ có tên, khớp lời (dùng lại kiểu vào/ra của `E`).
7. **`EPIC-035J`** (`VK-119`): Hình vẽ neo vào hiện vật (dùng `subjects` + `mask` của `F`).
8. **`EPIC-035K`** (`VK-120`): 2.5D parallax từ lớp đã tách.
9. **`EPIC-035L`** (`VK-121`): Âm thanh động (ducking, tiếng nền).
10. **`EPIC-035M`** (`VK-122`): Footage chống rung và đổi tốc độ neo vào lời.
11. **`EPIC-035N`** (`VK-123`): Mẫu cảnh có tham số (đóng gói các khả năng `E..M`).
12. **`EPIC-035O`** (`VK-124`): Một dự án hai định dạng (`16:9` và `9:16`).
13. **`EPIC-035P`** (`VK-125`): Báo cáo chuyển động bằng số `video-motion` (đo `E`, `H`, `K`, `M`).
14. **`EPIC-035Q`** (`VK-126`): Chuyển cảnh có tên trong gói ngách.
15. **`EPIC-035R`** (`VK-127`): Component Remotion dùng chung, props có kiểu và lint.
16. **`EPIC-035S`**: Đưa vào hướng dẫn (`USAGE.md`, `use-vidkit`, `write-storyboard`).

---

## 3. Thiết kế 14 khả năng (mỗi khả năng: phương án, ý định/thô, kiểm không cần mắt, hợp đồng, test, 5 nguyên tắc)

### 3.1 `EPIC-035E` (`VK-114`) — Kiểu vào/ra có tên và keyframe cho mọi lớp
- **Phương án:** A. Thêm tham số vào từng `FX-nn` riêng lẻ (lặp 29 lần) vs **B. Bọc biến đổi `AnimatedLayer` ở `scene` + bảng kiểu vào/ra có tên (`enter`/`exit`/`emphasis`) ở `intent` (Chọn B)**.
- **Khóa ý định & thô:** Ý định: `enter`, `exit`, `emphasis` (tên kiểu trong gói ngách, khớp `moment` lời đọc). Thô: `keys: [{t, x, y, scale, opacity, rotate}]`. Mặc định gói: `animations.<tên>`.
- **Kiểm không cần mắt:** `video-frame --info` in `transform(x, y, scale, opacity, rotate)` của từng lớp tại `t`; `video-motion` đo vận tốc.
- **Hợp đồng & test:** `scene/contracts/layer_motion.py` (`LayerMotion`), `scene/impl/animated_layer.py`. Test: unit nội suy/kẹp, module golden không đổi khi không khai, integration `--info`.

### 3.2 `EPIC-035F` (`VK-115`) — Mask và blend theo hiện vật
- **Phương án:** A. Vẽ mask trực tiếp trong `FX-02` vs **B. `MaskSpec` / `BlendMode` ở `core` + `MaskedLayer` ở `scene`, nhận `subject` từ sổ video (Chọn B)**.
- **Khóa ý định & thô:** Ý định: `mask: {"subject": "soldiers", "feather": ...}`, `blend: "multiply" | "screen" | "overlay"`. Thô: `mask.box` / `mask.image`. Mặc định gói: `masks.feather`.
- **Kiểm không cần mắt:** `--info` in hộp mask và chế độ blend; `LINT-MASK-EMPTY` báo nếu `subject` không tồn tại.
- **Hợp đồng & test:** `core/contracts/blender.py`, `scene/impl/masked_layer.py`. Test: unit alpha/blend, module golden, lint `subject` thiếu có `pointer`+`fix`.

### 3.3 `EPIC-035G` (`VK-116`) — Tông màu của ngách, lint lệch màu
- **Phương án:** A. Chỉnh màu từng lớp trong Python (`35,23 ms/khung`) vs **B. `LookProfile` của gói ngách áp qua bộ lọc `ffmpeg` (`lut3d`/`curves`) ở `media`/`render` (bỏ qua khi `--quality preview`), kèm `LINT-LOOK-DRIFT` đo độ lệch histogram/nhiệt độ màu (Chọn B)**.
- **Khóa ý định & thô:** Ý định: `look: "archive_warm"` (hoặc mặc định gói). Thô: `lut: "<tệp .cube>"` / `grade: {temp, contrast}`.
- **Kiểm không cần mắt:** `--info` in tên `look` đang áp; `LINT-LOOK-DRIFT` cảnh báo cảnh lệch tông gói; `--compare` so trước/sau.
- **Hợp đồng & test:** `render/contracts/colour_grader.py`, `media/impl/ffmpeg_grader.py`, `qa/impl/look_drift_rule.py`. Test: unit parse profile, integration ffmpeg `lut3d`, module lint.

### 3.4 `EPIC-035H` (`VK-117`) — Motion blur tự động
- **Phương án:** A. Bật luôn trên mọi khung (`+12,33 ms` blend + vẽ thêm mẫu) vs **B. `MotionBlurPolicy` chỉ bật ở `final` khi vận tốc lớp > ngưỡng (`auto`), qua `ffmpeg tmix` hoặc 3-tap `Image.blend` cho lớp chuyển động nhanh; tắt ở `preview` (Chọn B)**.
- **Khóa ý định & thô:** Ý định: `motion_blur: "auto" | "off"`. Thô: `motion_blur: {"samples": 3, "shutter": 0.5}`. Mặc định gói: `motion_blur: "auto"`.
- **Kiểm không cần mắt:** `--info` ghi `motion_blur: active/off` theo vận tốc tại `t`; `video-motion` báo khung có blur.
- **Hợp đồng & test:** `render/contracts/motion_blur.py`. Test: unit ngưỡng vận tốc, module so sánh ảnh có/không blur, integration không làm hỏng `preview`.

### 3.5 `EPIC-035I` (`VK-118`) — Hoạt họa chữ có tên, khớp lời
- **Phương án:** A. Dùng Remotion cho mọi chữ vs **B. `TextAnimator` trong `fx` (chữ hiện từng từ/dòng theo cue lời hoặc kiểu gói `typewriter`, `word_pop`, `line_rise`) không cần Node.js (Chọn B)**.
- **Khóa ý định & thô:** Ý định: `text_style: "line_rise"`, `sync: "words"`. Thô: `text_anim: {mode, delay, stagger}`. Mặc định gói: `typography.anim`.
- **Kiểm không cần mắt:** `--info` in các từ đang hiện tại `t` và `bounds`; `LINT-OVERLAP` kiểm trên hộp bao toàn câu (tránh chữ mới hiện đè lớp khác).
- **Hợp đồng & test:** `fx/contracts/text_animator.py`, `fx/impl/text_animators.py`. Test: unit tách từ theo thời gian, module golden, lint overlap.

### 3.6 `EPIC-035J` (`VK-119`) — Hình vẽ neo vào hiện vật
- **Phương án:** A. Ghi tọa độ `x, y, w, h` cho mũi tên/vòng tròn vs **B. `AnchoredShapeLayer` trong `fx` neo vào `subject` (tự quy đổi từ tọa độ ảnh qua ma trận `Camera` tại `t`) (Chọn B)**.
- **Khóa ý định & thô:** Ý định: `callouts: [{"target": "soldiers", "shape": "circle" | "arrow", "label": "..."}]`. Thô: `box: [x0, y0, x1, y1]`. Mặc định gói: `callout_style`.
- **Kiểm không cần mắt:** `--info` in tọa độ màn hình đã quy đổi của callout tại `t`; `LINT-SUBJECT` kiểm `target` tồn tại.
- **Hợp đồng & test:** `fx/impl/anchored_shape.py`. Test: unit biến đổi tọa độ ảnh→màn hình theo `Camera`, module golden, lint `target` thiếu.

### 3.7 `EPIC-035K` (`VK-120`) — 2.5D parallax từ lớp đã tách
- **Phương án:** A. Thêm thư viện ước độ sâu AI (cần owner duyệt) vs **B. `ParallaxLayer` ở `fx` nhận 2–3 lớp ảnh đã tách (nền, trung cảnh, chủ thể từ `video-cutout` / PNG RGBA) với hệ số độ sâu `depth` (Chọn B)**.
- **Khóa ý định & thô:** Ý định: `parallax: {"layers": [{"picture": "VA-01_bg", "depth": 0.3}, {"picture": "VA-01_fg", "depth": 1.0}], "move": "drift"}`. Thô: `depth` từng lớp. Mặc định gói: `parallax.amplitude`.
- **Kiểm không cần mắt:** `--info` in độ dịch `(dx, dy)` từng lớp độ sâu tại `t`; `video-motion` báo tốc độ từng lớp.
- **Hợp đồng & test:** `fx/impl/parallax_layer.py`. Test: unit tỉ lệ dịch theo `depth`, module golden, kiểm chi phí `0%` khi không khai `parallax`.

### 3.8 `EPIC-035L` (`VK-121`) — Âm thanh động (tự hạ nhạc, tiếng nền)
- **Phương án:** A. Chỉ đặt `below_db` tĩnh vs **B. `AudioDucker` trong `audio` + bộ lọc `ffmpeg sidechaincompress` (tự hạ nhạc khi có cue giọng, giữ nguyên nền khi nghỉ) + tiếng nền liên tục `ambience` (Chọn B)**.
- **Khóa ý định & thô:** Ý định: `music: {"id": "BGM-01", "duck": "auto"}`, `ambience: "rain_soft"`. Thô: `duck: {threshold_db, ratio, attack_ms, release_ms}`. Mặc định gói: `audio.duck`.
- **Kiểm không cần mắt:** `video-sound` báo độ chênh `voice - music` theo cảnh (`AU-1`, `AU-4`) và mức hạ thực tế.
- **Hợp đồng & test:** `audio/contracts/ducker.py`, `media/impl/ffmpeg_ducker.py`. Test: unit kế hoạch ducking, integration `video-sound` đo LUFS.

### 3.9 `EPIC-035M` (`VK-122`) — Footage chống rung và đổi tốc độ neo vào lời
- **Phương án:** A. Xử lý video ngoài `vidkit` vs **B. `FootageProcessor` sau cổng `media` dùng `ffmpeg vidstabdetect`/`vidstabtransform` (chống rung) và `setpts`/`minterpolate` (đổi tốc độ khớp `until` của lời) (Chọn B)**.
- **Khóa ý định & thô:** Ý định: `clip: {"id": "CL-01", "stabilize": true, "fit_to_speech": true}`. Thô: `speed: 0.85`, `stabilize: {shakiness, smoothing}`. Mặc định gói: `clip.stabilize`.
- **Kiểm không cần mắt:** `--info` in `speed` tính được và trạng thái `stabilized`; `video-motion` báo tốc độ clip.
- **Hợp đồng & test:** `media/impl/ffmpeg_footage_filter.py`. Test: unit tính `speed` từ độ dài lời, integration trên clip 2s.

### 3.10 `EPIC-035N` (`VK-123`) — Mẫu cảnh có tham số
- **Phương án:** A. Copy-paste JSON cảnh (hiện nay) vs **B. `TemplateExpander` trong `intent` nhận `template: "<tên>"` + `params: {...}` từ thư mục mẫu của gói ngách (Chọn B)**.
- **Khóa ý định & thô:** Ý định: `{"name": "SC-4", "template": "archive_reveal", "params": {"picture": "VA-10", "quote": "..."}}`. Thô: viết `shots` hoặc `layers` đầy đủ.
- **Kiểm không cần mắt:** `ExpansionReport` + `--info` ghi rõ mẫu đã dùng và các lớp sinh ra; kiểm tham số thiếu có `pointer`+`fix`.
- **Hợp đồng & test:** `intent/contracts/template_expander.py`. Test: unit thay tham số, module đối chiếu cảnh sinh ra với cảnh viết tay.

### 3.11 `EPIC-035O` (`VK-124`) — Một dự án hai định dạng (`16:9` và `9:16`)
- **Phương án:** A. Viết 2 tệp `scenes.json` riêng vs **B. `FormatReframer` trong `intent` đọc cùng `IntentScene` và `subjects` của ảnh để cắt khung `9:16` quanh chủ thể, lấy cỡ chữ/vùng an toàn từ cấu hình định dạng của gói (Chọn B)**.
- **Khóa ý định & thô:** Ý định: chạy `video-make <dự án> --format 9x16` (hoặc `16x9`). Thô: `overrides.9x16` trong shot nếu cần chỉnh tay một cảnh.
- **Kiểm không cần mắt:** `LINT-SAFE-AREA` và `LINT-SUBJECT` chạy cho cả hai định dạng; `--info` in hộp cắt `9:16`.
- **Hợp đồng & test:** `intent/contracts/reframer.py`. Test: unit tính hộp cắt quanh `subjects` không tràn biên ảnh, integration dựng 2s cả `16:9` và `9:16`.

### 3.12 `EPIC-035P` (`VK-125`) — `video-motion`: báo cáo chuyển động bằng số
- **Phương án:** A. Chế độ `--watch` mở cửa sổ xem (chỉ giúp người, không giúp AI) vs **B. Lệnh `video-motion <dự án> [--scene ...] [--json]` phân tích đồ thị `Camera` + `LayerMotion` để xuất tốc độ (px/s), đoạn đứng yên (s), độ dài cú lia và mức rung (Chọn B)**.
- **Khóa ý định & thô:** Lệnh CLI `video-motion` (không cần khóa trong `scenes.json`).
- **Kiểm không cần mắt:** Chính `video-motion` là công cụ đọc chuyển động bằng số (`--json` theo `D-179`).
- **Hợp đồng & test:** `qa/contracts/motion_analyzer.py`, `project/impl/video_motion_cli.py`. Test: unit tính vận tốc/đứng yên, integration `--json` trên dự án mẫu.

### 3.13 `EPIC-035Q` (`VK-126`) — Chuyển cảnh có tên trong gói ngách
- **Phương án:** A. Khai `Transition` thủ công ở từng `join` vs **B. `join: {"style": "archive_dissolve"}` tra bảng chuyển cảnh trong gói ngách (`duration`, `curve`, `sfx`) (Chọn B)**.
- **Khóa ý định & thô:** Ý định: `transition: "archive_dissolve"` ở shot/join. Thô: `join: {kind, seconds}`. Mặc định gói: `transitions.<tên>`.
- **Kiểm không cần mắt:** `--info` in tên chuyển cảnh và thời lượng tại điểm nối; lỗi tên lạ gợi ý `difflib` + `fix`.
- **Hợp đồng & test:** `intent` + `scene` registry. Test: unit tra tên gói, module kiểm khung chuyển cảnh.

### 3.14 `EPIC-035R` (`VK-127`) — Component Remotion dùng chung, props có kiểu và lint
- **Phương án:** A. Mỗi video tự viết TSX riêng trong `motions` vs **B. Thư viện component chuẩn trong `tools/vidkit/remotion/src/shared/` kèm tệp khai báo kiểu `remotion_components.json` để `SceneFileReader` kiểm props và `pointer`+`fix` trước khi gọi Node (Chọn B)**.
- **Khóa ý định & thô:** Ý định: `motion: {"component": "LowerThird", "props": {...}}`. Thô: `motions` tùy chỉnh. Mặc định gói: `remotion.theme`.
- **Kiểm không cần mắt:** `SceneFileReader` kiểm kiểu props trước khi dựng; `--info` in danh sách `motion` đang hoạt động tại `t`.
- **Hợp đồng & test:** `project/impl/remotion_prop_checker.py`, `remotion/src/shared/`. Test: unit kiểm props sai kiểu có `pointer`+`fix`, integration render 1s component chung.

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
