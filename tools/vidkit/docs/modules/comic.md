# vidkit — Thiết kế mô-đun `comic` (`VK-156..161`, `VK-170..171`, `VK-175..176`)

**Trạng thái:** `v0.5` — đã hoàn thành Đợt 1 (`VK-156..161`, `EPIC-040F`), bổ sung SPEC Đợt 2 `PRO-014` (`VK-170..171`) tại `EPIC-042B` (chờ rà soát SPEC & duyệt `SplitKeyframe` trước `EPIC-042D`). **Kiến trúc:** [SAD](../SAD.md) §4. **Quy tắc mã:** [vidkit-code-rules](../../../../.agents/rules/vidkit-code-rules.md). **Hợp đồng chung:** [CONTRACTS](../CONTRACTS.md). **Thuật ngữ:** [Vocabulary §4](../../../../Docs/VOCABULARY/README.md#4-thuật-ngữ-bộ-công-cụ-dựng-video-vidkit).

## At a glance
- **Việc của mô-đun:** Cung cấp các lớp thuần không I/O cho hoạt họa truyện tranh theo kiến trúc **Master-Frame-First & Layer Decomposition** ([D-207](../../../../Docs/Decisions/D-207_vidkit-comic-module-and-character-bundles.md)): cắt ô đa giác & vượt viền khung trên `MasterFrame` (`panels`), tách lớp chuyển động `2.5D` + bù nền (`layers`), bong bóng thoại bật đồng bộ & chữ `SFX` (`speech`), ký hiệu *manpu* neo theo đơn vị đầu `U` & hiệu ứng chữ ký (`fx`), cùng hợp đồng đọc `Character Bundle` không chứa hằng số kênh (`D-076`).
- **Không làm:** Đọc đĩa hay sinh ảnh (`assets` cài `FileCharacterBundleSource`), dịch khóa ý định cấp cao (`intent`), kiểm lỗi tĩnh (`qa` chạy `SplitAttentionRule`), lắp ghép CLI (`project`), hay lưu tên/màu/chiều cao riêng của `AMN-15`.
- **Phụ thuộc:** Chỉ nhập `core` và `scene` (thuộc tập thuần `PURE` của `SAD` §4). Cổng `CharacterBundleSource` do `assets` cài đặt; `intent`, `qa` và `project` nhập `comic` qua gói gốc `vidkit.comic`.
- **Yêu cầu phục vụ:** `VK-156`, `VK-157`, `VK-158`, `VK-159`, `VK-160`, `VK-161` (Đợt 1, mức `B`) và `VK-170`, `VK-171` (`PRO-014`, mức `S` ở pha thiết kế, nâng lên `B` ở `EPIC-042D`).
- **Xong khi:** Đủ bài kiểm `4` tầng (`unit, module, integration, regression`), `test_dependencies.py`, `test_classes.py`, `test_traceability.py`, `test_ai_first_capabilities.py` chạy xanh và dựng thành công cảnh mẫu `Spike S-2` (Đợt 1) cùng `MF-01 → MF-01B` (`PRO-014`).
- **Chờ:** Owner duyệt SPEC `VK-170..171` (`EPIC-042B`) và bổ sung `SplitKeyframe` vào `DATA_ALLOWLIST` (`13` lớp) trước khi mở `EPIC-042D`.
- **Tiếp theo:** Rà soát & duyệt `EPIC-042B`, sau đó triển khai mã nguồn tại `EPIC-042D`.

---

## 1. Trách nhiệm và ranh giới
Mô-đun `vidkit.comic` chịu trách nhiệm duy nhất về **ngữ pháp thị giác truyện tranh động trên nền `MasterFrame`**:
1. **Sở hữu:** Hình học khung truyện đa giác (`FullBleed`, `DiagonalSplit`, `InsetPanel`, `PanelBreaking`), thuật toán tách lớp từ `MasterFrame` kèm bù nền (`LayerDecomposer`) và chuyển động `2.5D`, dựng/bật bong bóng thoại & `ComicSfxText`, neo `Manpu` theo đơn vị đầu `U`, hiệu ứng chữ ký (`SpeedLines`, `ImpactFrame`, `ColorShift`, `DeadpanHold`), cùng hợp đồng dữ liệu `CharacterBundle` và siêu dữ liệu kiểm tĩnh.
2. **Từ chối:**
   - Không đọc/ghi JSON hay PNG từ ổ đĩa (`assets` đảm nhận qua `FileCharacterBundleSource`; mọi lớp vẽ trong `comic` chỉ nhận `Picture` đã nạp sẵn từ `ImageSource` tại `assets`/`project`, tuyệt đối không tự mở tệp từ đường dẫn).
   - Không chạy vòng kiểm lỗi `LintRule` (`qa` đọc siêu dữ liệu lớp do `comic` phát ra để kiểm `LINT-COMIC-SPLIT-ATTENTION`).
   - Không chứa hằng số kích thước, bảng màu hoặc tên nhân vật của bất kỳ ngách nào (`D-076`).
   - Không nhập `fx` để tránh lệ thuộc vòng/thừa giữa hai mô-đun anh em cùng tầng `scene`.

---

## 2. Hợp đồng công khai

### 2.1 Kiểu dữ liệu bất biến (`models/`, `@dataclass(frozen=True)` + đề xuất `DATA_ALLOWLIST` `VK-49`)
Tất cả kiểu giá trị đều đóng băng, chỉ giữ dữ liệu nguyên thủy/tuple tường minh (không lambda/closure; mọi đường dẫn tệp dùng **`pathlib.Path`** để `ReflectiveFingerprinter` `VK-145` băm chính xác cỡ tệp & mtime) và tuân thủ đơn vị trong `KeySpec.unit` (`VK-150`):

| Tên (`comic.<Class>`) | Trường chính | Bất biến | Đơn vị | Yêu cầu |
| :--- | :--- | :--- | :--- | :--- |
| `PolygonPoint` | `x: float`, `y: float` | Nằm trong vùng hợp lệ `[-0.25, 1.25]` cho phép trượt vào ngoài khung | Tỉ lệ khung `ratio` | `VK-156` |
| `PanelSpec` | `kind`, `polygon: tuple[PolygonPoint, ...]`, `border_width_ratio: float`, `border_colour: Colour`, `gutter_colour: Colour`, `enter_offset: tuple[float, float]`, `enter_seconds: float`, `split_keys: tuple[SplitKeyframe, ...]`, `placement`, `focal`, `zoom`, `enter_scale`, `exit_seconds`, `exit_offset`, `exit_scale` | `len(polygon) >= 3`; `border_width_ratio >= 0`; `enter_seconds >= 0`; `placement` canvas/panel; `focal` 0..1; `zoom >= 1`; scales > 0 | `ratio`, `second` | `VK-156`, `VK-170`, `VK-175`, `VK-176` |
| `SplitKeyframe` | `at: float`, `split_top_x: float`, `split_bottom_x: float`, `easing: str` | `at >= 0`; `0.0 <= split_top_x, split_bottom_x <= 1.0`; `easing in ("linear", "ease_in", "ease_out", "ease_in_out")` | `second`, `ratio` | `VK-170` |
| `LayerRegion` | `name: str`, `mask_path: Path \| None`, `polygon: tuple[PolygonPoint, ...] \| None`, `z_order: int`, `depth: float`, `motion_kind`, `amplitude_ratio: float`, `period_seconds: float`, `inpaint_radius_ratio: float` | Ít nhất một trong `mask_path` hoặc `polygon` khác `None`; `period_seconds > 0` khi `motion_kind` chuyển động | `ratio`, `second` | `VK-157` |
| `MasterFrameSpec` | `image_path: Path`, `regions: tuple[LayerRegion, ...]`, `push_zoom: tuple[float, float]`, `tilt_deg: float`, `shake_px_ratio: float` | `image_path` hợp lệ (`Path`); `push_zoom[0] > 0`, `push_zoom[1] > 0` | `ratio`, `degree` | `VK-156..157` |
| `SpeechBubbleSpec` | `style` (`normal`, `spiky_shout`, `dashed_whisper`, `cloud_thought`, `hesitation`, `deadpan_minimal`, `extracted_overlay`), `text: str`, `box_ratio: tuple[float, float, float, float]`, `tail_tip_ratio`, `target_phrase: str \| None`, `overlay_image_path: Path \| None`, `pop_seconds: float`, `text_box_ratio`, `font_role`, `hold_highlight: bool`, `max_font_ratio: float \| None` | Khi `style == "extracted_overlay"`, bắt buộc có `overlay_image_path`; ngược lại `text` khác rỗng; `box_ratio` có `x1 > x0, y1 > y0`; `0 < max_font_ratio <= 1` | `ratio`, `second` | `VK-158` |
| `SfxTextSpec` | `text: str`, `anchor_ratio: tuple[float, float]`, `tilt_deg: float`, `scale: float`, `burst_style` | `text` khác rỗng; `scale > 0` | `ratio`, `degree` | `VK-158` |
| `ManpuAnchorSpec` | `kind: str`, `asset_path: Path \| None`, `head_center_ratio: tuple[float, float]`, `head_height_u_ratio: float`, `offset_u: tuple[float, float]`, `size_u: float`, `pulse_hz: float` | `head_height_u_ratio > 0`; `size_u > 0`; `pulse_hz >= 0` | `ratio`, `head_u`, `Hz` | `VK-159` |
| `CharacterProfile` | `char_id: str`, `display_name: str`, `height_cm: float`, `heads_tall: float`, `footwear_cm: float`, `palette: tuple[tuple[str, Colour], ...]`, `voice_preset: str`, `ref_plate_paths: tuple[Path, ...]` | `height_cm > 0`; `heads_tall > 0`; `footwear_cm >= 0` | `cm`, `head_count` | `VK-160` |
| `SignatureFxPreset` | `name: str`, `kind`, `params: tuple[tuple[str, str \| int \| float \| bool], ...]` | `name` dạng kebab-case khác rỗng; giá trị thuần bất biến sâu | Khóa thuần | `VK-159..160` |
| `CharacterBundle` | `schema_version: str`, `profile: CharacterProfile`, `signature_fx: tuple[SignatureFxPreset, ...]`, `manpu_assets: tuple[tuple[str, Path], ...]` | `schema_version` hợp lệ; đủ `profile`; mọi đường dẫn là `Path` trỏ tới tệp tường minh | Chuẩn JSON | `VK-160` |
| `ComicMotionTag` | `role` (`comic_panel`, `comic_layer`, `comic_speech`, `comic_fx`, `deadpan_hold`), `disruptive: bool`, `target_phrase_span: Span \| None`, `min_silence_seconds: float` | `min_silence_seconds >= 0` | `second` | `VK-161` |
| `ComicError` | Lớp con của `VidkitError` (`file`, `scene`, `second`, `fix`) | Mọi lỗi người dùng ném kèm hướng khắc phục | — | `VK-42` |

> **Đề xuất phê duyệt `DATA_ALLOWLIST` (`VK-49`, `D-072`, trình Owner trước `EPIC-040C` / `EPIC-042D`):** gồm `12` lớp Đợt 1 (`11` frozen value classes + `ComicError`) và bổ sung `1` lớp frozen `SplitKeyframe` (`VK-170`, tổng `13` lớp; chờ Owner duyệt trước khi mở `EPIC-042D`).

### 2.2 Cổng trừu tượng do `comic` khai báo (`contracts/`, `abc.ABC` + `@abstractmethod` + ví dụ `>>>`)
Tuân thủ `CONTRACTS.md §5.1` (tuyệt đối không dùng `typing.Protocol`, không tiền tố `I`, không hậu tố `Base`/`Abstract`):

| Cổng | Kế thừa | Phương thức chính | Tiền & hậu điều kiện | Lỗi |
| :--- | :--- | :--- | :--- | :--- |
| `PanelFrameLayout` | `Layer` | `panel_polygon(t, size) -> tuple[tuple[float, float], ...]`, `bounds(t, ctx, size) -> Rect \| None`, `draw(canvas, t, ctx)` | Nhận `Picture` đã nạp sẵn hoặc chuỗi lớp con; ra bề mặt cắt đúng đa giác kèm viền/kênh alpha sạch | `ComicError` |
| `LayerDecomposer` | `abc.ABC` | `decompose(base: Picture, spec: MasterFrameSpec, masks: dict[str, Picture]) -> tuple[Picture, tuple[Picture, ...]]` | Vào `MasterFrame` (`Picture`) + mask (`Picture`); trả `(inpainted_bg_plate, fg_cutout_layers)`; tất định | `ComicError` |
| `MasterFrameMotion` | `Layer` | `comic_tag() -> ComicMotionTag`, `bounds(t, ctx, size) -> Rect \| None`, `draw(canvas, t, ctx)` | Nhận `Picture` đã tách/nạp sẵn; điều khiển camera/parallax/thở/rung `2.5D` giữ alpha sạch | `ComicError` |
| `ComicSpeechRenderer` | `Layer` | `comic_tag() -> ComicMotionTag`, `text` (qua `Layer.text`), `bounds(t, ctx, size) -> Rect \| None`, `draw(canvas, t, ctx)` | Trả nội dung thoại qua `Layer.text` và hộp bao thật `Rect \| None` cho `TextOverlapRule` & `SplitAttentionRule` | `ComicError` |
| `ComicFxEffect` | `Layer` | `comic_tag() -> ComicMotionTag`, `bounds(t, ctx, size) -> Rect \| None`, `draw(canvas, t, ctx)` | Đặt hiệu ứng `Manpu` (nhận `Picture` đã nạp nếu dùng ảnh), `SpeedLines`, `ImpactFrame`, `ColorShift`, `DeadpanHold` đúng vùng/nhịp | `ComicError` |
| `CharacterBundleSource` | `abc.ABC` | `load(character_id: str) -> CharacterBundle`, `list_ids() -> tuple[str, ...]` | `comic` chỉ gọi cổng; `assets` cài `FileCharacterBundleSource`; test dùng giả trong bộ nhớ | `ComicError` |

### 2.3 Nhóm lớp cài đặt (`impl/`)
- `impl/panels/`: `PolygonPanelLayout`, `DiagonalSplitLayer`, `InsetPanelLayer`, `PanelBreakingLayer` (`VK-156`)
- `impl/layers/`: `OpenCvLayerDecomposer` (mặc định khi có `cv2`, `D-116`), `PillowLayerDecomposer` (CPU fallback chuẩn Pillow `VK-157`), `MasterFrameMotionLayer`
- `impl/speech/`: `VectorSpeechBubbleLayer`, `ExtractedBubbleOverlayLayer`, `ComicSfxTextLayer` (`VK-158`)
- `impl/fx/`: `ManpuOverlayLayer`, `SpeedLinesLayer` (mở rộng thêm `radial_focus_lines`, `gloom_lines`, `directional_lines`, `impact_burst` tại `VK-171`), `ImpactFrameLayer`, `ColorShiftLayer`, `DeadpanHoldLayer` (`VK-159`, `VK-171`)

---

## 3. Phụ thuộc & Chiều nhập (`SAD §4`)

```mermaid
flowchart TB
  project["project (wiring root)"]
  intent["intent"]
  qa["qa"]
  assets["assets (disk I/O)"]
  comic["comic (PURE)"]
  scene["scene (PURE)"]
  core["core (PURE)"]
  project --> intent
  project --> qa
  project --> assets
  project --> comic
  intent --> comic
  qa --> comic
  assets --> comic
  comic --> scene
  comic --> core
  scene --> core
```

*(Lưu ý kiểm định sơ đồ: trình `mmdc` chưa chạy được trên máy Windows do chưa cài `Node.js`; bảng phụ thuộc tương đương bên dưới là bản chuẩn đối chiếu.)*

| Mô-đun | Được phép nhập | Vai trò |
| :--- | :--- | :--- |
| `comic` (`PURE`) | `core`, `scene` | Lớp truyện tranh thuần không I/O, khai báo `CharacterBundleSource` |
| `assets` | `core`, `niche`, `comic` | Cài đặt `FileCharacterBundleSource` đọc đĩa |
| `intent` | `core`, `scene`, `fx`, `comic` | Dịch từ khóa ý định truyện tranh (`VK-98`) |
| `qa` | `core`, `scene`, `comic` | Chạy `SplitAttentionRule` (`LINT-COMIC-SPLIT-ATTENTION`) |
| `project` | Toàn bộ trừ `project` | Gốc ghép nối registry và `bundle_source` |

- **Quy tắc nhập:** `comic` thêm vào tập `PURE` trong `tests/module/architecture/test_dependencies.py` (`ALLOWED["comic"] = {"core", "scene"}`).
- **Cập nhật cạnh khác:** `assets -> {"core", "niche", "comic"}` (cài `FileCharacterBundleSource`), `intent -> {"core", "scene", "fx", "comic"}` (mở rộng `shots` truyện tranh & danh mục khóa `VK-98`), `qa -> {"core", "scene", "comic"}` (`SplitAttentionRule`), `project` nhập `comic` để nối registry/CLI.

---

## 4. Hành vi, Công thức Toán học & Quy chuẩn Tương thích

### 4.1 Tách lớp `MasterFrame` & bù nền (`LayerDecomposer`, `VK-157`)
1. Với mỗi `LayerRegion`, dựng mặt nạ `uint8` từ `mask_path` (nếu có) hoặc raster hóa `polygon` trên lưới kích thước `base`.
2. Vùng nền lộ ra khi tiền cảnh dịch chuyển ±`amplitude_ratio` được bù trước bằng `cv2.inpaint(..., cv2.INPAINT_NS)` và làm mịn biên qua mặt nạ feather (khi không bật `cv2`, `PillowLayerDecomposer` lùi CPU bằng `ImageFilter.BoxBlur` lặp trên vùng mặt nạ theo `D-116`).
3. Mọi chuyển động (`breath`, `bob`, `slide_in`, `parallax`) tính hoàn toàn từ `(t - span.start)` dưới dạng hàm tuần hoàn có kẹp theo tỉ lệ khung hình (`0..1`), bảo đảm khung tại `t` cố định luôn tất định (`VK-01`).

### 4.2 Công thức Neo `Manpu` theo đơn vị đầu `U` (`ManpuOverlayLayer`, `VK-159`)
- Cho tâm đầu chuẩn hóa `head_center_ratio = (hx, hy)` và chiều cao một đầu tính theo chiều cao khung hình `hu = head_height_u_ratio`:
  - Độ dịch đứng: `dy = offset_u[1] * hu`
  - Độ dịch ngang (hiệu chỉnh theo tỉ lệ khung `aspect = W / H`): `dx = offset_u[0] * hu / aspect`
  - Tọa độ tâm `manpu` chuẩn hóa: `(hx + dx, hy + dy)`
  - Chiều cao `manpu`: `size_u * hu * H` (pixel).
- Khi cần quy chiếu tỷ lệ giải phẫu `BP-20` cho nhãn phụ trợ/kiểm tra từ `CharacterProfile`, đơn vị đầu gốc là `U_cm = height_cm / heads_tall` và tổng chiều cao mặc giày là `height_cm + footwear_cm`.

### 4.3 Luật `LINT-COMIC-SPLIT-ATTENTION` (`qa`, `VK-161`, bảo vệ `A38`, `R-44`, `CH-6`)
- `SplitAttentionRule` duyệt phẳng toàn bộ lớp của `Scene` (bao gồm lớp con trong `GroupLayer` theo hồi quy `D-200`).
- **Lỗi (`severity="error"`):** Nếu có lớp mang `role == "comic_fx"` với `disruptive == True` (`SpeedLines`, `ImpactFrame`, `ColorShift`, `ComicSfxText`) mà `layer.span` giao với khoảng `target_phrase_span` của bất kỳ `ComicSpeechRenderer` nào trong cùng cảnh (`s0 < s1`), phát `Finding` kèm `scene`, `second = overlap_start` và `fix` đề nghị dời hiệu ứng ra ngoài khoảng thoại tối thiểu `0.3s`.
- **Cảnh báo (`severity="warning"`):** Trong phạm vi `1` `Scene`, nếu có lớp mang `role == "deadpan_hold"` có `min_silence_seconds > 0` mà `layer.span.duration < min_silence_seconds` hoặc có bất kỳ `ComicSpeechRenderer` / `comic_fx (disruptive=True)` nào chồng lên `layer.span`, báo `Finding` nhắc giữ trọn khoảng lặng *deadpan* trên timeline (`CH-6`).

### 4.4 Tương thích `EPIC-039` (`VK-145` & `VK-150`)
- **Dấu vân tay cảnh (`VK-145`):** Không lớp nào trong `comic` lưu `lambda`, closure hay hàm cục bộ trên thuộc tính; mọi đường dẫn tệp trong `MasterFrameSpec`, `LayerRegion`, `SpeechBubbleSpec`, `ManpuAnchorSpec` và `CharacterBundle` dùng **`pathlib.Path`** tường minh để `ReflectiveFingerprinter` băm chính xác cỡ tệp & mtime (vì `ReflectiveFingerprinter._leaf` chỉ băm nội dung tệp cho `Path`, còn `str` chỉ băm chuỗi tên). Đồng thời, mọi lớp `comic` nhận `Picture` đã nạp sẵn từ `ImageSource` (`assets`/`project`), không tự mở tệp bên trong `comic`.
- **Đơn vị chuẩn (`VK-150`):** Toàn bộ trường tọa độ/kích thước mới trong `scene_keys` (`VK-98`) dùng `KeySpec.unit = "ratio"`, trường neo đầu dùng `KeySpec.unit = "head_u"`, thời lượng dùng `KeySpec.unit = "second"`.

### 4.5 Hoạt họa `DiagonalSplitLayer` (`split_keys`) & `4` Biến thể Manga FX (`PRO-014`, `VK-170..171`)
1. **Nội suy `DiagonalSplitLayer.split_keys` (`VK-170`):**
   - Tham số tùy chọn `split_keys: tuple[SplitKeyframe, ...] = ()` (giữ tương thích ngược 100% với `split_top_x` / `split_bottom_x` tĩnh khi `split_keys` rỗng).
   - Tại thời điểm `t`, tính `t_rel = t - span.start`. Nếu `t_rel <= split_keys[0].at`, trả `(split_keys[0].split_top_x, split_keys[0].split_bottom_x)`; nếu `t_rel >= split_keys[-1].at`, trả tọa độ keyframe cuối; ở giữa hai keyframe `k0, k1`, nội suy `u = clamp((t_rel - k0.at) / max(1e-6, k1.at - k0.at), 0.0, 1.0)` qua `easing` (`linear`, `ease_in`, `ease_out`, `ease_in_out`).
   - Khi cả `split_top_x(t)` và `split_bottom_x(t)` cùng ở biên `0.0` (Panel Expansion hoàn tất) hoặc `1.0` (trước khi trượt vào), không vẽ nét *gutter* thừa ở mép màn hình.
2. **Bốn biến thể nét cảm xúc manga trong `comic-fx` (`VK-171`):**
   - `radial_focus_lines`: tia hội tụ quanh `center_ratio` với `inner_radius_ratio`, `outer_radius_ratio`, `taper` (nét thuôn từ ngoài vào trong), `opacity`, `fade_in_seconds`, `fade_out_seconds`.
   - `gloom_lines`: các sọc dọc từ mép trên `region_ratio` rủ xuống kèm `drift_ratio` và fade theo `t_rel`.
   - `directional_lines`: các tia song song theo góc `angle_deg` (`scroll_speed_ratio`, `taper`, `opacity`).
   - `impact_burst`: vùng nổ trung tâm mật độ tia dày (`count` mặc định lớn hơn `speed_lines`, `inner_radius_ratio` nhỏ hơn, nét sắc/thuôn mạnh).
   - **Tương thích `SplitAttentionRule`:** giữ `speed_lines`, `directional_lines`, `impact_burst` mặc định `disruptive = True`; cho phép khóa `disruptive` (mặc định `False` với `radial_focus_lines` / `gloom_lines` nhẹ khi `opacity <= 0.35`, hoặc đặt tường minh trong JSON) để dùng nét nhấn nhẹ quanh vật thể như điện thoại ở `MF-01B` mà vẫn bảo vệ thoại khi đặt mạnh.

---

### 4.6 Hợp đồng inset theo hệ tọa độ panel và chuyển cảnh có động cơ (`EPIC-044`, `VK-175..176`)

**Ca tái hiện (044A, HEAD `82094a9`).** Ảnh thường 640x360 (lưới + chấm đỏ ở tâm), lớp `comic-panel` `kind: "inset"` polygon `[0.55,0.1]–[0.95,0.5]`, `enter_offset [0.2,0]`, `enter_seconds 0.5`. Kết quả ([khung 0,05 / 0,25 / 0,9 s](../../../Docs/Evidence/EPIC-044/044A_inset-canvas-crop-repro.png), tạo bằng [`044A_inset-repro-make.py`](../../../Docs/Evidence/EPIC-044/044A_inset-repro-make.py)): `_draw_polygon_panel` kéo cả ảnh ra cỡ canvas rồi mới cắt bằng mặt nạ, nên panel chỉ là lỗ nhìn vào ảnh đăng ký theo canvas: chủ thể ở tâm ảnh nằm ngoài panel (chấm đỏ chỉ hiện ở góc dưới trái lúc 0,9 s) và lưới trượt theo mặt nạ thay vì đi cùng panel. Đúng cơ chế mà các cue TR-20/TR-24 phải né bằng ảnh đã đăng ký sẵn theo canvas.

**Hợp đồng placement (`VK-175`, opt-in, mặc định không đổi).** Thêm khóa vào `comic-panel` `kind: "inset"`:

| Khóa | Kiểu, mặc định | Nghĩa |
| :--- | :--- | :--- |
| `placement` | `"canvas"` (mặc định) \| `"panel"` | `canvas`: hành vi cũ, từng điểm ảnh y như trước. `panel`: ảnh cắt theo khung bao của polygon tại thời điểm `t` |
| `focal` | `[fx, fy]` trong `[0,1]`, mặc định `[0.5,0.5]` | điểm của ảnh được giữ ở tâm khung bao panel (rồi kẹp để ảnh luôn phủ kín khung bao) |
| `zoom` | số `>= 1`, mặc định `1` | phóng to thêm trên cỡ phủ kín (cover) |

Với `placement: "panel"`: tỉ lệ ảnh không đổi (một hệ số cho cả hai chiều), ảnh luôn phủ kín khung bao, mặt nạ polygon và viền vẽ sau cùng nên vẫn trên cùng và không méo. Panel di chuyển hoặc đổi cỡ thì ảnh đi cùng nó, `focal` giữ nguyên vị trí tương đối trong panel. Lỗi (`ComicError` kèm `fix`): `placement` lạ, `focal` ngoài `[0,1]`, `zoom < 1`.

**Hợp đồng hình học mở/thu (`VK-176`, cộng thêm, mặc định không đổi).** Cùng `kind: "inset"`:

| Khóa | Kiểu, mặc định | Nghĩa |
| :--- | :--- | :--- |
| `enter_scale` | số `> 0`, mặc định `1` | hệ số cỡ polygon quanh trọng tâm lúc bắt đầu `enter_seconds` (mở từ nhỏ); về `1` theo `SmoothStep` |
| `exit_seconds` | số `>= 0`, mặc định `0` | đoạn cuối của `span` panel thu lại |
| `exit_offset` | `[dx, dy]`, mặc định `[0,0]` | độ lệch cuối theo phần khung (như `enter_offset`) |
| `exit_scale` | số `> 0`, mặc định `1` | hệ số cỡ cuối quanh trọng tâm |

Nội suy `SmoothStep` như lúc vào. `enter` và `exit` không được chồng nhau: khi có `exit_seconds`, `enter_seconds + exit_seconds` phải không quá độ dài lớp, và `exit_seconds` không quá độ dài lớp, nếu không `InsetPanelLayer` báo `ComicError` kèm `fix` (kiểm khi dựng lớp; `enter_seconds` một mình giữ như cũ). Các khóa `enter_scale` và `exit_*` chỉ có tác dụng ở `kind: "inset"`; `placement`, `focal`, `zoom` ở `inset` và `polygon`. Ở `placement: panel` ảnh chỉ được lấy mẫu cho phần panel nằm trong khung hình, nên panel rất lớn hoặc nằm ngoài khung không tốn thêm bộ nhớ. Kiểm bằng khung `video-frame --at` đầu/giữa/cuối và `video-frame --info` (hộp `bounds`).

**Tiêu chí rẽ nhánh cho C và D (cấu hình có sẵn trước, API mới sau).**
- *C, che hình có động cơ (cửa hoặc cột, TR-09, TR-23):* thử trước bằng cấu hình sẵn có: lớp ảnh tiền cảnh có alpha chạy qua điểm cắt bằng `keys` (VK-130) hoặc `comic-motion` `slide_in`, nền là cut cứng theo âm. Đạt khi (1) ở khung cắt tiền cảnh phủ kín vùng đổi hình (kiểm bằng `video-frame --join`), (2) điểm cắt lệch không quá 1 khung so với cue âm, (3) tiền cảnh không che mặt đang nói. Nếu đạt: bàn giao JSON mẫu và cách đăng ký matte, không thêm API. Nếu một giới hạn tái hiện được (không chồng lớp qua cảnh, mất alpha) và clip chứng minh B hơn cut: thêm API opt-in qua `comic-panel`. Nếu không có matte đúng trục hoặc B kém hơn cut: giữ cut, ghi matte cần bổ sung.
- *D, Recall mở đáp án (TR-32):* thử trước `comic-panel` `kind: "diagonal_split"` với `split_keys` (VK-170) làm paper peel 6–10 khung, hold đủ thời gian đọc. Đạt khi đáp án chỉ hiện sau cue, giữ nguyên chỗ đọc sau cuộc peel và không dịch chữ. Không đạt thì ghi giới hạn và thêm API opt-in; vẫn giữ nguyên `TPL-04`.

**Đã cài (044B, 2026-12-09).** `PanelSpec` có bảy trường mới; `InsetPanelLayer.panel_polygon` thêm scale và exit; `panel_content.fit_panel_content` cắt ảnh theo khung bao; `_draw_polygon_panel` chọn đường vẽ theo `placement`. Khung sau khi sửa: [`044B_inset-panel-placement-after.png`](../../../Docs/Evidence/EPIC-044/044B_inset-panel-placement-after.png) (chấm đỏ ở tâm panel ở 0,05 / 0,25 / 0,9 s, ô lưới vuông). Test: `tests/unit/comic/test_vk175_panel_local_placement.py`, `tests/integration/project/test_vk175_inset_placement_json.py`.

**Quyết định C và D (2026-12-09).** Cả hai đạt bằng cấu hình có sẵn, không thêm API: C dùng tấm `comic-motion` có alpha với `keys`, lớp phủ tách đôi tại chỗ cắt vì `TL-06` cấm lớp vắt qua cắt ([khung](../../../Docs/Evidence/EPIC-044/044C_slab-occlusion-0.6-1.4s.png)); D dùng `diagonal_split` với `split_keys` ([khung](../../../Docs/Evidence/EPIC-044/044D_recall-peel.png)). Công thức JSON ở `USAGE.md`. Giới hạn của C: cần matte thật cho từng cue (cột hoặc cửa đúng trục); chưa có matte thì giữ cut (cue Pilot chọn ở 044F).

**Ranh giới.** Mọi thứ trên thuộc `comic` (lớp) và `project` (nối JSON); `core`, `scene`, `fx` không đổi. Không đổi renderer, không thêm gói thư viện. Khóa mới đi vào danh mục khóa `fx_keys_comic.py` (`VK-98`).

## 5. Giản đồ `Character Bundle` (`Docs/Niches/<niche>/Channel/characters/<id>/`)
Mỗi thư mục nhân vật gồm đúng `3` tệp JSON tường minh + `1` thư mục ảnh tham chiếu:
1. `profile.json`: `schema_version`, `char_id`, `display_name`, `height_cm`, `heads_tall`, `footwear_cm`, `palette` (đối tượng `{tên_màu: [R, G, B]}`), `ref_plates` (mảng đường dẫn tương đối tới `ref_plates/*.png|jpg`).
2. `voice.json`: `provider` (vd `"elevenlabs"`), `voice_preset`, `acting_style`, `notes`.
3. `signature_fx.json`: danh sách preset hiệu ứng chữ ký mặc định (`name`, `kind`, `params`).
4. `ref_plates/`: ảnh tờ nhân vật / khung chuẩn giữ nhận diện khi sinh `MasterFrame` (mỗi tệp `< 50 MiB`, `D-028`).

---

## 6. Lỗi (`ComicError`, `VK-42`)
Mọi lỗi đầu vào ở `comic` hoặc `FileCharacterBundleSource` ném `ComicError` (kế thừa `VidkitError`), bắt buộc có: `message` mô tả sai phạm cụ thể + `file` + `scene` + `second` (nếu có) + `fix` chỉ dẫn cách sửa một dòng rõ ràng. Không ném `ValueError` thô cho lỗi cấu hình hay đường dẫn người dùng.

---

## 7. Kế hoạch Test `4` Tầng & Kiểm năng lực AI-First
| Tầng | Ca kiểm (`test_vk156..161_*`) | Giả lập cần | Yêu cầu |
| :--- | :--- | :--- | :--- |
| **Unit** | `test_vk156_panel_geometry`, `test_vk157_layer_decomposer_math`, `test_vk158_speech_bubble_bounds`, `test_vk159_manpu_head_u_anchor`, `test_vk160_bundle_schema_validation`, `test_vk161_split_attention_rule_unit` | Ảnh `Picture` tổng hợp nhỏ trong bộ nhớ, `InMemoryCharacterBundleSource` | `VK-156..161` |
| **Module** | Hợp đồng `LayerContract` cho mọi lớp mới, `LayerDecomposerContract` (`OpenCvLayerDecomposer`, `PillowLayerDecomposer`, fake), `CharacterBundleSourceContract` (`FileCharacterBundleSource`, `InMemoryCharacterBundleSource`), `test_dependencies.py` (`PURE`, cạnh `SAD §4`), `test_classes.py` (`DATA_ALLOWLIST`), `test_traceability.py`, `test_ai_first_capabilities.py` (kiểm hợp đồng `PanelFrameLayout`, `LayerDecomposer`, `CharacterBundleSource` + `FX_KEYS` + `docs/fx/KEYS.md` + `docs/schema/*.json` + `SplitAttentionRule.code == "LINT-COMIC-SPLIT-ATTENTION"`) | `FakeLayer`/ảnh mẫu | `VK-43..50`, `VK-113`, `VK-156..161` |
| **Integration** | `test_vk160_comic_scene_make_and_describe` (`video-make` / `video-frame --info --json` trên cảnh thử `2s` dùng `MasterFrame` + tách lớp + bong bóng thoại + `gemma`/`cap` bundle + kiểm lỗi `LINT-COMIC-SPLIT-ATTENTION`) | Thư mục dự án tạm với ảnh PNG & bundle mẫu | `VK-156..161`, `D-191`, `D-196` |
| **Regression** | `test_regression_comic_master_frame_preserves_alpha_and_fingerprint` (xác nhận tách lớp giữ nguyên alpha sạch + tương thích `ReflectiveFingerprinter` `VK-145`) | Golden / băm cảnh | `VK-145`, `VK-157` |

---

## 8. Phủ Yêu cầu (`SPEC.md`)
- `VK-156`: Bố cục khung truyện đa giác (`FullBleed`, `DiagonalSplit`, `InsetPanel`, `PanelBreaking`) trên `MasterFrame`.
- `VK-157`: Tách lớp `LayerDecomposer` (mặt nạ/đa giác + bù nền OpenCV có CPU fallback Pillow) & chuyển động `2.5D` nhẹ (`breath`, `bob`, `slide_in`, `parallax`).
- `VK-158`: Bong bóng thoại bật đồng bộ (`VectorSpeechBubbleLayer` `6` kiểu + `ExtractedBubbleOverlayLayer`) và chữ tượng thanh `ComicSfxTextLayer`. Với PNG giấy, `text_box_ratio` bật chữ do FX dựng, `font_role` chọn typography, `max_font_ratio` giữ đồng đều cỡ chữ tối đa qua các câu liên tiếp và `hold_highlight` giữ màu tô sáng `target_phrase` từ `target_span.start` đến hết bong bóng (nếu `False` thì tắt khi qua `target_span.end`). FX fit chữ **1 lần ở kích thước `1.0×`** lên giấy rồi mới scale theo `pop_seconds` để không giật cỡ chữ lúc pop-in, tách rõ lề kiểm viền giấy (`0.055`) khỏi `text_box_ratio` để không bóp quá nhỏ các hình hữu cơ. Regression `test_vk158_paper_fits_ink_inside_the_contour_through_pop`, `test_regression_extracted_bubble_pop_scales_rendered_text_without_refit`, `test_regression_extracted_bubble_hold_highlight_keeps_colour_to_end`, và `test_regression_extracted_bubble_clean_margin_and_max_font_ratio` phủ đủ hợp đồng và lỗi hồi quy.
- `VK-159`: Neo ký hiệu cảm xúc `ManpuOverlayLayer` theo đơn vị đầu `U` và hiệu ứng chữ ký (`SpeedLines`, `ImpactFrame`, `ColorShift`, `DeadpanHold`).
- `VK-160`: Cổng `CharacterBundleSource` (`comic`), bộ nạp đĩa `FileCharacterBundleSource` (`assets`), mở rộng `intent`/`VK-98` & nối dây `project`.
- `VK-161`: Luật kiểm tự động `SplitAttentionRule` (`LINT-COMIC-SPLIT-ATTENTION`) ở `qa` bảo vệ *Tách nhịp Nghe – Nhìn* (`A38`, `R-44`) và khoảng lặng *deadpan* (`CH-6`).
- `VK-170`: `DiagonalSplitLayer` động qua `split_keys` (`SplitKeyframe`) cho *Diagonal Panel Reveal* và *Panel Expansion* trên `timeline.json` (`PRO-014 OPT-B`).
- `VK-171`: Nâng cấp `comic-fx` với `4` biến thể manga (`radial_focus_lines`, `gloom_lines`, `directional_lines`, `impact_burst`) có `opacity`, fade và `taper` (`PRO-014 OPT-B`).

- **Nối dây `scenes.json` (`EPIC-040E` AC4):** `project/impl/comic_factories.py` đăng ký sáu từ lớp trong `standard_layer_registry`; khóa nằm ở `fx_keys_comic.py` (`FX_KEYS`), `KEYS.md` và schema được sinh lại; `intent` nhận `shots[].comic` (`SHOT_KEYS`), chuyển nguyên các lớp, `span` mặc định theo shot; gói ngách có `lint.split_attention` (`Docs/Niches/AMN-15_English-Learning-System/pack.json`).

---

## 9. Điều còn mở & Nhật ký rà soát độc lập (`EPIC-040B`)
- **Đã được Owner duyệt (`2026-12-05`, `EPIC-042B`):** Danh sách `12` lớp Đợt 1 + `1` lớp mới `SplitKeyframe` (`VK-170`, tổng `13` lớp) trong `DATA_ALLOWLIST` (`test_classes.py`, `D-072`) nêu ở §2.1 — sẵn sàng mở `EPIC-042D`.
- **Nhật ký rà soát (`EPIC-040B`, `2026-12-03`, ngữ cảnh độc lập `34a99e30`):**
  - *Phát hiện vòng 1 (`HOLD`):* `2` `Blocking` (`B-1`: dùng `Path` thay `str` để `ReflectiveFingerprinter` `VK-145` băm cỡ/mtime và làm rõ `comic` chỉ nhận `Picture` đã nạp; `B-2`: bổ sung đủ `6` cổng vào `CONTRACTS.md` §5.2–§5.3), `6` `Needs fixing` (`N-1`: thiếu `comic` ở bảng `SAD.md` §4 cho `qa`/`intent`; `N-2`: đồng bộ `DATA_ALLOWLIST` với `test_classes.py` dòng 94 tại `040C`; `N-3`: bỏ trùng lặp `impl/fx/` và tên sai khỏi `040E`; `N-4`: sửa flag `--only` / phạm vi `--module comic` trong `040B..D`; `N-5`: bỏ `text_content()` dùng `Layer.text` và sửa `bounds() -> Rect | None`; `N-6`: giới hạn kiểm `deadpan_hold` của `SplitAttentionRule` trong `1` `Scene`), và `3` `Minor` (`M-1`: `LayerDecomposerContract` & `CharacterBundleSourceContract`; `M-2`: thu hẹp `SignatureFxPreset.params` thành kiểu thuần bất biến; `M-3`: đồng bộ `KEYS.md` & `schema/*.json` khi mở rộng `FX_KEYS`).
  - *Kết quả xử lý (`2026-12-03`):* Đã sửa sạch toàn bộ `11/11` điểm (`B-1..B-2`, `N-1..N-6`, `M-1..M-3`); `0` lỗi chặn còn mở. *(Giới hạn độc lập theo `vidkit-code-rules.md` §7.2: rà soát độc lập về ngữ cảnh, cùng họ mô hình.)*
- **Rà soát độc lập Đợt 1 (`EPIC-040F`, `2026-12-03`):**
  - *Ngữ cảnh rà soát (`research`, conversation `99a162e1`):* `0 Blocking`, `2 Needs fixing` (`file_character_bundle_source.py` bắt `(KeyError, TypeError, IndexError, ValueError)` -> `ComicError`; `test_comic_contracts.py` phủ `check_samples` cho toàn bộ 4 ABC `Layer` + `PanelBreakingLayer`), `3 Minor` (`_polygon_bounds` gom trùng lặp `polygon_panel`/`inset_panel`, nhánh vẽ `dashed_whisper`/`cloud_thought`/`hesitation`, fallback `ManpuOverlayLayer` theo `kind`). *(Giới hạn độc lập theo `vidkit-code-rules.md` §7.2: rà soát độc lập về ngữ cảnh, cùng họ mô hình.)*
  - *Kết quả xử lý & đo hiệu năng `1080p`:* Đã sửa sạch `5/5` điểm; `unit/comic` (`11/11`), `module/comic` (`3/3`), `test_vk160_comic_scene_integration` (`1/1`) và kiến trúc `comic` xanh. Đo `1920×1080` trên cảnh `4` nhịp `Spike S-2` (`72` khung mẫu): **`45.57 ms/khung`** (`3.281 s` / `72` khung; ước `16.41 s` cho `360` khung `15s @ 24fps`, nhanh hơn **`4.87×`** so với mốc `222 ms/khung` của Remotion tại `D-175`).
