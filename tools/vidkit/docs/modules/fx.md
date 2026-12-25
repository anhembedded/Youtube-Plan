# vidkit — Thiết kế mô-đun `fx`

**Trạng thái:** v0.1 (tài liệu sống theo D-075), viết cùng mã ở EPIC-009P; bản cài đặt đầu của mười bốn hiệu ứng trong `fx` (mười lăm trong danh mục, `Crossfade` `crossfade` ở `scene`) có clip mẫu và ảnh vàng; chưa qua rà soát độc lập. **Thuật ngữ:** [Vocabulary §4](../../../../Docs/VOCABULARY/README.md#4-thuật-ngữ-bộ-công-cụ-dựng-video-vidkit). **Kiến trúc:** [SAD](../SAD.md) §4. **Quy tắc mã:** `.agents/rules/vidkit-code-rules.md`. **Danh mục:** [fx/README.md](../fx/README.md). **Clip mẫu:** [demos/fx](../../demos/fx/README.md).

## At a glance
- **Việc của mô-đun:** các lớp hiệu ứng và chuyển cảnh trực quan, mỗi hiệu ứng một class có mã `FX-nn` (D-078): chuyển động của ảnh, lia camera, rọi sáng, thước đo, kính lúp, so sánh hai ảnh, ba loại thẻ, hành trình trên bản đồ, và hai chuyển cảnh (mở mềm, quét).
- **Không làm:** nội dung riêng của kênh (chữ trong thẻ, quy tắc "bản đồ không vẽ biên giới", trần tốc độ đẩy, nhãn nào đi với cảnh nào): là dữ liệu hay quy tắc của gói ngách (D-076, D-077). Không đọc tệp, không tạo camera hay bộ lấy mẫu (nhận qua hàm khởi tạo).
- **Phụ thuộc:** `core` và `scene` qua gói gốc, Pillow để vẽ hình; không nhập mô-đun nào khác.
- **Yêu cầu phục vụ:** VK-04, VK-05, VK-06, VK-11, VK-13, VK-14, VK-63, VK-66; D-076, D-078, D-101, D-115.
- **Giới hạn:** bản đầu: mỗi hiệu ứng làm phần kỹ thuật chung, chưa chỉnh mắt nhìn; sổ đăng ký hiệu ứng nằm ở `project` (`standard_layer_registry`, `standard_transition_registry`, một nhà máy cho mỗi `FX-nn`, EPIC-009P đến V); mỗi tệp tối đa 400 dòng, mỗi hàm 40 dòng.
- **Xong khi:** owner duyệt từng hiệu ứng qua clip mẫu; mọi hiệu ứng có ảnh vàng (đã có), test hợp đồng chung tự chạy (đã có), thiết kế qua rà soát độc lập.
- **Chờ:** nhận xét của owner; rà soát độc lập (D-070).
- **Tiếp theo:** sửa theo nhận xét; gói ngách mang quy tắc kênh (EPIC-009V).

## 1. Trách nhiệm và ranh giới
| Thuộc `fx` | Không thuộc `fx`, nhận bởi |
| :--- | :--- |
| `Overlay` (lớp hiệu ứng có `amount(t)`), `Motion`, `CardPainter` | Cổng `Effect`, `Camera`, `ImageSampler`, `TextRenderer`: `core`; `Layer`, `Transition`: `scene` |
| Chín lớp hiệu ứng phủ lên ảnh (FX-02 đến FX-10), `MicroPush` (FX-01) và hai chuyển cảnh (FX-12, FX-13), xem danh mục | `Crossfade` (FX-11): `scene`, vì cảnh cần chuyển cảnh cơ bản |
| Hình vẽ (mặt nạ, đường, thẻ) trên lớp trong suốt | Chọn hiệu ứng nào cho cảnh nào, nhãn, màu thương hiệu: gói ngách |

## 2. Sơ đồ
```mermaid
classDiagram
  class Effect { <<abstract, core>> fx_id title }
  class Layer { <<abstract, scene>> draw(canvas, t, ctx) }
  class Transition { <<abstract, scene>> blend(a, b, u) }
  class Overlay { <<abstract>> amount(t) }
  class CardPainter { <<abstract>> paint(canvas, ctx, lines, progress, amount, y, size, pulse) }
  class FootageClip { <<abstract, core>> frame(index) }
  class TrackSnapper { <<abstract>> snap(points, reach) }
  Effect <|-- Overlay
  Layer <|-- Overlay
  Overlay <|-- Spotlight
  Overlay <|-- ScaleBracket
  Overlay <|-- Loupe
  Overlay <|-- MapJourney
  Overlay <|-- PanTiltReveal
  Overlay <|-- SplitCompare
  Overlay <|-- FootageLayer
  Overlay <|-- DocumentHighlight
  DocumentHighlight --> HighlightMark
  Overlay <|-- ArtilleryFlash
  Overlay <|-- NightGrade
  Overlay <|-- SonarRings
  Overlay <|-- CellGrid
  PanelCardPainter <|-- BareCardPainter
  FootageLayer --> FootageClip
  Overlay <|-- TrackAnimation
  TrackAnimation --> Track
  TrackSnapper <|-- RidgeSnapper
  Overlay <|-- InfoCard
  InfoCard <|-- QuestionCard
  InfoCard <|-- TwoLayerCard
  Overlay <|-- SourceTag
  Overlay <|-- Dateline
  Overlay <|-- MiniMap
  MiniMap --> Camera
  Layer <|-- RulerTimeline
  Layer <|-- MapPlate
  MapPlate --> MapSource
  MapStyle <|-- PaperMapStyle
  MapStyle <|-- DarkMapStyle
  MapStyle <|-- VellumMapStyle
  MapPlate --> MapStyle
  CardPainter <|-- PanelCardPainter
  CardPainter <|-- LabelCardPainter
  CardPainter <|-- ColumnCardPainter
  ColumnCardPainter --> CardPainter
  ColumnCardPainter --> ColumnCanvas
  Canvas <|-- ColumnCanvas
  InfoCard --> CardPainter
  Effect <|-- Motion
  Motion <|-- MicroPush
  Transition <|-- SoftOpen
  Transition <|-- Wipe
  Effect <|-- SoftOpen
  Effect <|-- Wipe
```

```mermaid
flowchart LR
  C["Camera dùng chung (core): crop_at(t), transform_at(t)"] --> B["PanTiltReveal: vẽ ảnh qua camera"]
  C --> O["Spotlight, ScaleBracket, Loupe, MapJourney: đổi hộp ảnh sang khung bằng transform_at"]
  B --> F["khung"]
  O --> F
  T["TextRenderer, FontSource (ctx)"] --> K["InfoCard, QuestionCard, TwoLayerCard, ScaleBracket"]
  K --> F
```

## 3. Hợp đồng công khai
| Tên | Ký hiệu | Hợp đồng | Lỗi |
| :--- | :--- | :--- | :--- |
| `Overlay` | `amount(t)` 0..1; là `Layer` và `Effect` | `amount` bằng 0 ngoài `span`, tăng dần ở đầu và giảm dần ở cuối (**trừ `PanTiltReveal` và `SplitCompare`: hai lớp phủ cả khung, `amount` chỉ là 0 hoặc 1 theo `span`**); `moving` mặc định `False`, hiệu ứng chỉ khai `True` khi hình của chính nó đổi theo `t` (tránh nói dối với lint chống hình đứng) | — |
| `Motion` (cổng) | `scale_at(t)` | hệ số phóng của lớp ảnh theo thời gian từ khi lớp bắt đầu | — |
| `MicroPush(dz, max_dz=None)` `micro-push` | `scale_at` | `1 + dz·t`; không trần mặc định, kênh truyền `max_dz` (D-076) | `VidkitError` khi `abs(dz) > max_dz` |
| `PanTiltReveal(picture, camera, sampler, source, span)` `pan-and-tilt-reveal` | `draw` | vẽ cả khung từ `sampler.sample(picture, camera.crop_at(t))`; lớp dưới cùng; `kind = image`, có `source` | — |
| `Spotlight(camera, box, span, dim, pad, soft, edge)` `spotlight` | `draw` | tối khung ngoài `box` (điểm ảnh của ảnh) đi `dim`, hộp theo camera (VK-06); `pad`, `soft` tính trên khung tham chiếu của `Theme` | — |
| `ScaleBracket(camera, box, label, span, grow, edge, horizontal=True)` `scale-bracket` | `draw` | đường đo ngang dưới hộp (hoặc hai đường dọc hai bên), mọc trong `grow` giây, nhãn lớn ở cạnh | — |
| `Loupe(picture, camera, sampler, box, span, size, anchor, zoom_in, edge, room)` `loupe-inset` | `region()`, `ring(t)`, `draw` | vòng tròn lớn hiện **đúng** vùng tròn của ảnh (`region`: tâm hộp, bán kính đủ ôm hết hộp nhân `room`), vòng nhỏ ở khung chính khoanh **đúng** vùng đó (`ring(t)`, theo camera); đường nối hai vòng | — |
| `SplitCompare(picture_a, picture_b, focus_a, focus_b, sampler, source, span, slide, push, margin=1.7, real_widths=None, labels=None)` `split-compare` | `draw`, `crop`, `pixels_per_cm` | nửa trên và dưới, mỗi nửa một chi tiết cùng lề `margin` lần, trượt vào từ hai phía; lớp dưới cùng. **Có `real_widths` (cm của từng hộp) thì hai nửa cùng số điểm ảnh mỗi cm**, vật lớn hơn trông lớn hơn, `margin` áp cho vật lớn; **có `labels` thì vẽ một thước đo có chữ**: dưới vật nửa trên, trên vật nửa dưới (cùng hướng về đường chia, xa phụ đề) | `ValueError` khi độ rộng thực không dương; `layout="rows"\|"columns"` (VK-58: hai nửa cạnh nhau, vạch chia dọc, nhãn đo phía trên vật), `marks=[(on, HighlightMark)]` (nhấn `document-highlight` trong nửa của ảnh `on`, cắt theo nửa, vẽ sau khi hai nửa vào chỗ) |
| `SubtitleLayer(cues, span, size=48, bottom=0.84, edge=0.12, highlight=False)` `subtitles` | `draw`, `spoken_word`, `bounds` | mỗi cue (giây của cảnh) xuống dòng trong vùng an toàn, dòng cuối nằm ở `bottom` của khung, mờ vào ra `edge` giây; **không là chuyển động** (`moving` sai: chữ hiện không làm hình hết đứng yên); **có `highlight` thì từ đang nói vẽ lại bằng màu nhấn đúng chỗ của nó** (VK-24, D-082): thời gian từng từ chia theo ký tự (kèm dấu cách) của cue, không nhận dạng giọng, nên chỉ xấp xỉ | `ValueError` không có |
| `Timeline(entries, span, figure=None, x, top, bottom, grow, edge, panel)` `timeline` | `draw`, `bounds` | trục dọc có mốc và nhãn từng mốc, một con số lớn ở giữa; vẽ dần từ mốc đầu xuống mốc cuối trên nền mờ để chữ dễ đọc; khai `bounds` cho lint | xem mã |
| `RulerTimeline(span, start_year, end_year, title, fig, subtitle, footer, events, dimensions, silences, scale_break, major_step, minor_step, edge, y)` `timeline` (VK-71) | `draw`, `amount`, `bounds` | thước đo thời gian nằm ngang: vạch chia lớn và nhỏ, nhãn năm, đoạn đứt (scale break hai gạch chéo), vùng khoảng im lặng (gạch xiên), đường kích thước có hai đầu mũi tên, nhãn sự kiện xếp tầng; tự chọn qua `TimelineFactory` khi có `style: "ruler"` hoặc `start_year`; dòng chân trang (`footer`) nằm ở mép phải của tấm, và dời sang mép trái khi chú thích của một khoảng im lặng hay nhãn đường kích thước nằm đè lên nó (vị trí đầu tiên còn trống thắng) | `VidkitError` khi `end_year <= start_year` |
| `GridCell(box, label, at, margin=None)`; `DetailGrid(picture_a, focus_a, picture_b, cells, sampler, source, span, columns=2, split=0.5, slide=0.4, push=0.05, margin=1.7, since=None)` `detail-grid` (VK-60) | `draw`, `appear`, `rect` | nửa trên một ảnh, nửa dưới lưới ô chi tiết của ảnh thứ hai; mỗi ô là một `GridCell(box, label, at, margin)` (kiểu giá trị bất biến, ngoại lệ do owner đồng ý 2026-11-13), trống cho tới giây của nó, rồi hiện dần trong `slide` giây và ở lại; nhãn ở đáy ô; vẽ cả khung nên là lớp dưới cùng như `split-compare` | `VidkitError` khi không có ô, ít hơn một cột, `split` ngoài 0,1 đến 0,9, `slide` không dương, hộp không có kích thước, giây âm hay `margin` không dương |
| `FootageLayer(clip, sampler, source, span, speed=1.0, fit="cover", focus=(0.5, 0.5), push=0.0, grain=0.0, vignette=0.0, fade=(0.0, 0.0), seed=0, rect=None, border=True, transparent=False)` `footage-clip` (VK-63, VK-91) | `draw`, `amount`, `index`, `seconds_needed`, `bounds`, `text_rects` | phát `clip` (cổng `FootageClip` của `core`) từ khung đầu ở đầu `span`, `speed` giây clip cho mỗi giây cảnh; mặc định (`transparent=False`) dựng đục bằng `sampler.sample_uncached` (EPIC-016I); khi `transparent=True` (VK-91) biến đổi khung `RGBA` thẳng qua `Affine.warp` (lọc tiền nhân alpha) và ghép `canvas.composite` giữ nguyên nền dưới; `text_rects` xuất hộp bao `layout_boxes` của chuỗi đồ họa cho `TextOverlapRule`; khi truyền `rect=(x0, y0, x1, y1)` tỉ lệ `0..1` sẽ vẽ clip thu nhỏ ở góc khung kèm viền mảnh `border`; tiếng clip không có | `VidkitError` khi `speed` không dương, `fit` lạ, `focus`, `grain`, `vignette`, `rect` ngoài 0..1 hay `fade` dài hơn `span` |
| `ImageLayer(picture, span, source, motion=None, sampler=None, transparent=False)` `micro-push` (VK-04, VK-87, D-116, D-154) | `draw`, `amount` | ảnh vừa khung trên nền riêng của ảnh, kèm chuyển động `motion`; khi `transparent=True` giữ nguyên nền `Canvas` phía dưới và ghép `canvas.composite(...)` theo alpha thẳng lên `footage-clip`; mặc định `False` giữ nguyên 100% ảnh vàng | — |
| `TrackAnimation(camera, tracks, span, edge=0.4)` `moving-tracks` (VK-66) | `draw`, `amount` | vẽ mỗi `Track` lên ảnh nhìn qua `camera`: `trail` là đường dài dần từ điểm đầu tới điểm cuối giữa `start` và `until` sau một chấm và giữ lại, `shot` là đoạn sáng dài `tail` phần chiều dài chạy dọc đường, mờ dần `linger` giây sau `until`; vẽ lớn gấp đôi rồi thu nhỏ cho nét mịn; độ dày và chấm tính theo khung tham chiếu của gói; chỉ phụ thuộc `t`; lớp phủ không có dòng nguồn | `Track` sai (dưới hai điểm, `until` không sau `start`, `kind` lạ, `width` không dương, `tail` ngoài 0..1) là `VidkitError` nêu `moving-tracks` |
| `TrackSnapper` (cổng) và `RidgeSnapper(picture, work_width=1200, blur=4.0)` (VK-66) | `snap(points, reach)` | thu nhỏ ảnh về `work_width`, đảo tối sáng, làm nhòe để nét đứt thành một sống; mỗi điểm của đường (chia dày 4 điểm ảnh) dịch ngang vào sống tối nhất trong `reach` (phần chiều rộng ảnh), ưu tiên gần nhất; độ dịch được lấy trung bình dọc đường cho mượt; cùng đầu vào cho cùng kết quả | `reach` ngoài 0..0.1 hay dưới hai điểm là `VidkitError` nêu `moving-tracks` |
| `Track(points, start, until, kind="trail", colour=None, width=5.0, head=8.0, linger=2.0, tail=0.35)` (VK-66, kiểu giá trị) | — | một đường đi: điểm ảnh, thời gian, loại, màu (`None` là màu nhấn của gói), độ dày, bán kính chấm đầu, thời gian mờ, phần đuôi của đoạn sáng | kiểm ngay khi tạo |
| `InfoCard`, `QuestionCard`, `TwoLayerCard(lines, span, y, edge, painter, size, opacity=1.0, emphasis=())` `info-card`, 09, 10 (VK-80) | `draw`, `amount`, `static_spans` | thẻ có chữ ngắt dòng ở phân số chiều cao `y`; vẽ qua `CardPainter` được tiêm từ nơi nối dây (`PanelCardPainter` hoặc `LabelCardPainter`, không tự đọc `theme.card_style`, EPIC-016G); `QuestionCard` có vòng đập nhịp khi dùng panel | — — VK-80: `opacity` nhân vào độ hiện của cả thẻ; `CardLine.opacity` làm mờ chữ một dòng; `emphasis` là danh sách `(cụm, giây)`, tới giây đó thẻ đánh dấu cụm vào `CardLine.marks` và painter vẽ cụm màu nhấn, độ mờ đầy đủ qua `row_runs` (`impl/card_runs.py`); `static_spans` cắt ở từng giây nhấn |
| `SourceTag`, `Dateline(..., style)` `source-tag`, 20 | `draw` | nhãn nguồn và nhãn ngày giờ nhận `CardStyle` (`PanelCardStyle` / `LabelCardStyle`) được tiêm từ nơi nối dây (EPIC-016G); `SourceTag` nhân `min_f` và lề theo tỉ lệ `k = w / reference_width` (tránh phồng khi `--draft-scale`), và khi truyền `size < 28` tự chuyển chế độ gọn (`compact`: sàn tối thiểu `12 px` × `k`, lề gọn, nền kính mờ nhẹ và viền mảnh); trả `bounds() = None` và mảnh rỗng khi khung/reference_width ≤ 0 | `VidkitError` khi loại nguồn lạ, `size <= 0` hoặc `edge < 0` |
| `MapJourney(camera, points, span, draw_seconds, edge, curve=True)` `map-journey` | `draw` | tuyến sáng qua các điểm (đường cong Catmull-Rom đi qua đúng từng điểm), vẽ dần trong `draw_seconds`, chấm dừng ở từng điểm khi tuyến tới | `ValueError` khi dưới hai điểm |
| `MapPlate(span, window, map_source, places, route, rivers, border_policy, fig, title, subtitle, footer, source, map_box, edge, graticule, scale_bar, style=None, route_label="", push=0.0, zoom_from=None, route_span=None, relief=True, tracks=(), zones=(), fill=False, descend_from=None, label_scale=1.0, subtitle_top=None, tilt=True, border_colour=None, border_width=None, regions=(), region_datasets=(), region_styles=None, region_name_prop="name", land_dataset="ne_50m_land.geojson", border_dataset="ne_50m_admin_0_boundary_lines_land.geojson")` `map-journey` (VK-72, VK-88, VK-89) | `draw`, `amount`, `bounds`, `fitted_box(size)`, `label_rects(size, ctx)`, `window_at(t)`, `point_xy`, `slab` | tấm bản đồ nhãn bảo tàng: cửa sổ `window` được vẽ đúng hình thật (một độ kinh bằng `cos` vĩ độ giữa của một độ vĩ, không kéo giãn) trong hộp `fitted_box`, đất và biên giới cắt theo khung kẻ, tiêu đề và phụ đề ngắt dòng trong tấm, nhãn địa danh gần nhau được dời xuống (`label_rects`); đường bờ biển Natural Earth, vạch chia graticule, thanh tỉ lệ, tuyến đường đứt đoạn và địa danh có nhãn; `border_policy`: `none` hoặc `dashed` (tùy chọn `border_colour`/`border_width`, `VK-88`); **đa giác hành chính/tỉnh thành (`VK-89`, `PRO-008`)** qua `regions` (tọa độ trực tiếp) hoặc `region_datasets` (tệp GeoJSON Polygon/MultiPolygon kèm lỗ cắt bên trong như Đô thành lọt lòng tỉnh, đọc từ `MapSource` với `region_styles` theo tên thuộc tính `region_name_prop` và khóa `"*"`, hỗ trợ `start`/`until` bật `moving`, viền nét đứt/liền, nhãn theo `label_scale` và khai `region_label_rects` vào `text_rects` kiểm chồng HUD); mỗi địa danh có `tier` (`major` chấm đồng và chữ sáng, `minor` chấm nhỏ và chữ mờ hơn, `sea` không chấm, chữ giãn rộng); `route_label` ghi chú giải trên đường nối; `push` đẩy chậm vào tâm cửa sổ (lớp báo `moving`, không đóng băng); kiểu tối (`DarkMapStyle`, EPIC-018G) ở chế độ tấm tĩnh dùng nền biển chuyển sắc kèm quầng sáng tâm điểm, hào quang bờ biển (`GaussianBlur`), đất xám than phủ gạch chéo kỹ thuật mảnh, khung viền kép (double neatline), phân cấp 5 bậc địa danh/marker và đường truyền cong Bézier kèm sóng radar nguồn phát (`paint_clean_dark_chart`, `draw_animated_curved_route`); khi khai `zoom_from` (`[lon0, lon1, lat0, lat1]`) trên kiểu tối, tự động dựng bản đồ Master 3K (`3200 × 2400` trên nền `3360 × 6000`) có bóng đổ địa hình (hillshade) và đường đồng mức thềm lục địa (bathymetry), kéo camera tràn khung từ `zoom_from` ra `window` qua `PlannedCameraFactory` + `CvCubicSampler` (D-146), bắn tia sáng sao chổi `TrackAnimation` (`moving-tracks`: `trail` + `shot`) theo `route_span` và vẽ tiêu đề/chân trang/hộp `route_label` trên lớp màn hình (screen-space HUD) không bị cắt chữ (`draw_theater_frame`); không chặn khung quét qua Hoàng Sa/Trường Sa (D-147, gói ngách tự đặt giới hạn); tự chọn qua `JourneyFactory` khi có `style: "plate"` hoặc `window` | `VidkitError` khi `window` sai hoặc `border_policy` lạ hay dữ liệu vùng (`regions`/`colour`/`fill_alpha`/`span`) không hợp lệ |
| `ColumnCardPainter(inner, left, right)`, `ColumnCanvas(parent, x0, width)` (VK-58, VK-69) | `paint`, `box`; `composite`, `paste` | bọc một `CardPainter` để vẽ thẻ trong một cột của khung: `ColumnCanvas` là cái nhìn một dải dọc của canvas (cắt phần ra ngoài dải), `reference_width` của giao diện thu theo cùng tỉ lệ nên chữ giữ cỡ như thẻ toàn khung |
| `ObjectCaption(name, span, lines, edge, top)` `object-caption` (VK-74) | `draw`, `amount`, `bounds` | chú thích hiện vật chữ trơn ở lề trái: vạch vàng, tên chữ có chân, các dòng chữ không chân; dòng dài ngắt trong khung; vẽ một lần mỗi cỡ khung | `VidkitError` khi thiếu `name` hay `top` ngoài 0,02 đến 0,9; `at=(x, y)`, `align`, `size` (đặt cạnh vật thể trong vùng an toàn, cỡ chữ theo bề ngang khung; VK-74) |
| `MiniMap(camera, picture, span, labels, width, top, edge, view, align="center")` `mini-map` (VK-75) | `draw`, `amount`, `bounds`, `window` | bản thu nhỏ cả ảnh dài thành dải mỏng gần đỉnh khung (`align`: `"left"`, `"center"`, `"right"`), khung vàng đi theo `camera.crop_at(t)` (không lật), hai nhãn hai đầu; dải và nhãn vẽ một lần mỗi cỡ khung, khung vàng vẽ mỗi khung hình | `VidkitError` khi `width` ngoài 0,2 đến 1, `top` ngoài 0 đến 0,9, `align` lạ hay `labels` không đúng hai tên |
| `DocumentHighlight(camera, marks, span, dim, edge)` `document-highlight` (PRO-006) | `draw`, `amount` | gạch chân (`underline`), tô sáng bán trong suốt (`highlight`) hoặc đóng khung (`box`) từng vùng chữ trên tài liệu bám theo `camera` và mốc `HighlightMark(box, start, until, kind, grow, colour)` | `VidkitError` khi thiếu `marks`, `box` suy biến, `kind` lạ hoặc `until <= start` |
| `ArtilleryFlash(bursts, span, peak, decay, center, colour, edge)` `artillery-flash` (PRO-006) | `draw`, `amount`, `intensity` | chớp sáng tỏa tròn tại `center` theo danh sách thời điểm `bursts` và tắt dần bậc hai trong `decay` giây; mặt nạ gradient đệm theo khổ khung | `VidkitError` khi `bursts` rỗng, `peak` ngoài `(0, 1]` hoặc `decay <= 0` |
| `NightGrade(span, darken, desaturate, tint, tint_strength, edge)` `night-grade` (VK-81) | `draw`, `amount` | hạ sáng, giảm màu và phủ tông lạnh lên khung đã vẽ tới lớp này (đọc `canvas.image`, dán lại), mờ vào ra theo `edge` | `VidkitError` khi `darken`, `desaturate`, `tint_strength` ngoài 0..1 |
| `SonarRings(span, center, rings, period, max_radius, colour, peak, width, edge)` `sonar-rings` (VK-81) | `draw`, `amount`, `ring_state(t)` | các vòng lan từ `center` tới `max_radius` mỗi `period` giây và mờ dần, không cần ảnh | `VidkitError` khi `rings` dưới 1, `period` hay `max_radius` không dương, `peak` ngoài (0, 1] |
| `CellGrid(span, total, lit, first, step, box, colour, gap, grow, edge)` `cell-grid` (VK-81) | `draw`, `amount`, `cell_boxes(size)`, `lit_indexes`, `lit_count(t)` | lưới ô vuông lớn nhất vừa `total` ô trong `box`, `lit` ô lấp màu nhấn lần lượt | `VidkitError` khi `total` dưới 1, `lit` vượt `total` hay ô trùng, `step` không dương |
| `BareCardPainter` (`CardPainter`, VK-81) | `paint`, `box` | chữ thẻ cùng vai trò, cỡ, ngắt dòng như `PanelCardPainter` nhưng không khung, viền, vòng nhịp hay vạch; chọn bằng `panel=False` của `InfoCard` | — |
| (mở rộng VK-81) `ArtilleryFlash(..., horizon, spots, salvo, size, label)`, `Loupe(None, None, None, box, span, ..., to_box)`, `DocumentHighlight(None, marks, ...)` với `kind="ring"`, `Timeline(..., cursor)` | như trên | chớp nhỏ trên chân trời có nhãn minh họa bắt buộc; kính lúp trên khung đang hiện; dấu theo phần khung; con trỏ chạy dọc `Timeline` | `VidkitError` khi nhãn rỗng, hộp ngoài 0..1, con trỏ ngược |
| `MapStyle` (`PaperMapStyle`, `DarkMapStyle`, `GlassMapStyle`, `VellumMapStyle`) | `plate_fill`, `sea_fill`, `land_fill`, `coastline`, `ink`, `route`, `eyebrow`, và mặc định `tilt_degrees`, `bloom`, `bevel` (kính chiến thuật, EPIC-018H), `textured_relief`, `zone_fill_alpha`, `zone_colour` (vellum mực cổ, VK-90) | chiến lược màu cho `MapPlate` chọn một lần tại `standard_layer_registry` từ `Theme.map_style` (`"paper"`, `"dark"`, `"glass"` hoặc `"vellum"`). Kiểu có lưới tọa độ ghép lưới sau lớp đất và biển, trước lớp tuyến và nhãn. Test `test_regression_vk_72_grid_crosses_land_and_sea` và `test_map_plate_vellum.py`. | `VidkitError` khi `Theme.map_style` lạ |
| `ChartTone(mode, dim, crop, cover, glass, ink)` (`PictureTone`) (VK-72) | `apply(picture)`, `covered` | đổi tông ảnh hải đồ in nền trắng: `night` (mực in thành ngà trên nền than, từng điểm ảnh giữ), `dim`, `crop`, `cover`; dự án đọc từ `picture_tones` của `scenes.json` (`ProjectSceneBuilder`) | `VidkitError` khi chế độ, độ sáng hoặc hình chữ nhật sai |
| `map_view`, `map_tracks`, `map_regions`, `map_vellum`, `map_glass`, `map_axes`, `map_heading` (hàm trợ giúp của `MapPlate`) (VK-72, VK-89, VK-90) | `fill_window`, `descend_window`, `perspective_coeffs`; `norm_tracks`, `norm_zones`, `draw_track`, `draw_zone`; `norm_regions`, `norm_region_styles`, `geojson_regions`, `load_regions`, `draw_regions`; `paint_vellum_chart`; `finish_glass`; `draw_graticules`, `draw_scale_bar`; `draw_heading` | tính cửa sổ tràn khung và cú hạ, vẽ tuyến, vùng sáng, nền vellum nổi địa hình (`VK-90`) và đa giác địa phận hành chính từ GeoJSON/tham số, quầng, viền vát và nghiêng của kính, nhãn trục và thước tỉ lệ trên vùng phụ đề, tiêu đề | `VidkitError` khi tuyến dưới hai điểm, loại tuyến lạ, `radius_km` không dương hoặc đa giác/màu/độ mờ vùng sai |
| `EndCard(title, span, eyebrow, subtitle, fields, museum, credit, promise, follow, edge, bottom)` `end-card` (VK-73) | `draw`, `amount`, `bounds` | thẻ kết hồ sơ: nhãn giấy chân khung với đề mục, tên hiện vật, lưới trường, bảo tàng, ghi công, cam kết và thanh Follow nền mực; chữ ≥ 40 px dọc, ≥ 32 px ngang; tự co theo nội dung | `VidkitError` khi thiếu `title` hay `bottom` ngoài 0,3 đến 1 |
| `SoftOpen(blender, floor)` `soft-open`, `Wipe(softness)` `wipe` | `blend(a, b, u)` | `u = 0` đúng `a`, `u = 1` đúng `b`; mở mềm xuống mức sàn rồi lên khung sau (không bao giờ đen hơn sàn); quét từ trái sang phải với mép mềm | `ValueError` khi khác cỡ hay `softness` ngoài 0..1 |

**Giá trị mặc định:** các số mặc định của hiệu ứng (độ tối, bo góc, cỡ chữ thẻ, vị trí, nhịp vòng đập, mức sàn của mở mềm) là giá trị **chọn bằng mắt trên clip mẫu và được owner duyệt ngày 2026-11-12, chưa đo**; mọi cái đều là tham số hay nằm trong `Theme`, và giá trị riêng của một ngách đặt ở gói ngách (D-077). Các hằng số hình học nhỏ trong hàm vẽ (độ dài đầu mút thước, khoảng cách nhãn, lề thẻ) tính theo khung tham chiếu và chưa là tham số (ghi ở mục 10).

## 4. Phụ thuộc
Nhập `core` (`Effect`, `Camera`, `ImageSampler`, `Picture`, `Canvas`, `Ctx`, `Rect`, `TextStyle`, `Crop`, `FrameBlender`) và `scene` (`Layer`, `Transition`). Camera, bộ lấy mẫu, bộ trộn khung và bộ vẽ thẻ đều nhận qua hàm khởi tạo; `project` ghép (D-072). Tọa độ và cỡ tính theo khung thật so với khung tham chiếu của `Theme` (D-076): không có số khổ khung nào trong mã.

## 5. Hành vi chính
1. **Camera dùng chung (VK-06).** Mọi hiệu ứng bám ảnh nhận cùng một `Camera`: hộp trong tọa độ ảnh được đổi sang khung bằng `transform_at(t)`, nên vòng sáng, thước, vòng nhỏ của kính lúp và tuyến luôn đứng đúng chỗ khi máy quay di chuyển.
2. **Kính lúp (`loupe-inset`).** Vùng phóng là một hình tròn (không phải hộp chữ nhật) vì vòng tròn lớn cắt hình vuông lấy mẫu; nên vòng nhỏ ở khung chính phải là **cùng hình tròn đó** (tâm, bán kính tính bằng `transform_at`), nếu không hình trong hai vòng sẽ khác nhau (lỗi owner tìm ra 2026-11-12, test `test_loupe_ring_marks_exactly_what_the_big_circle_shows` so điểm ảnh).
3. **Chuyển cảnh.** Hai chuyển cảnh nhận `FrameBlender` hay tự vẽ mặt nạ, và đều đúng hai đầu (`u = 0`, `u = 1`).
4. **Nội dung tĩnh và làm mờ theo vùng (EPIC-014A, EPIC-016E, EPIC-016H).** `SourceLineLayer`, `TextLayer`, `SubtitleLayer`, `ObjectCaption`, `Timeline`, `RulerTimeline`, `MapPlate`, `EndCard`, `SourceTag`, `Dateline`, `PanelCardPainter` và `LabelCardPainter` giữ mảnh ảnh (`ImagePatch`, EPIC-016E) đã vẽ qua `cached_layer` với giới hạn bộ nhớ (`limit` 2..12) và dọn qua `clear_cache()`. `panel()` (quầng sáng thẻ) và `MapJourney` (quầng sáng tuyến) chỉ làm mờ `GaussianBlur` trên vùng bao quanh hình cộng lề `4 × bán kính` thay vì cả khung 2M điểm ảnh, giữ 0 điểm ảnh khác biệt. `Spotlight` đệm mặt nạ và bóng tối theo hộp camera, `Loupe` đệm mặt nạ tròn, `FootageLayer` đệm mặt nạ tối viền theo khổ khung. Mỗi lớp có phần tĩnh khai báo `static_spans` trên `Layer` để hợp đồng test hai khung bất kỳ trong khoảng đó bằng nhau từng điểm ảnh.
5. **Chuyển động và lint.** Hiệu ứng chỉ khai `moving` khi hình của chính nó đổi trong lúc hiện; thẻ thông tin và thẻ đóng đứng yên nên không khai.

6. **Chữ in hoa giãn chữ (`draw_spaced`, EPIC-013G).** Mọi ô chữ của một dòng đứng trên **một đường cơ sở**, tính từ ô bao của cả dòng (`getbbox(dòng, anchor="ls")`), chứ không vẽ từng ô từ đỉnh mực của chính nó; nếu không chữ hoa có dấu cao (Â, Ả, Ỏ) bị hạ xuống và dấu chấm của "FIG." bị nâng lên (lỗi thấy trên khung thử đầu tiên, `test_regression_letter_spaced_capitals_share_one_baseline`). `wrap_text` ngắt chữ ở dấu cách theo bề rộng cho tấm bản đồ.

## 6. Lỗi
**Các cảnh AMN-13.** `map-journey` phủ kín góc khi chiếu phối cảnh, thêm vệt quét và bụi vào cú hạ của kính. `zones` nhận màu RGB và cue riêng; dùng `push` âm để kéo ra cùng vùng sáng. `timeline` có hướng ngang bên cạnh hướng dọc. `artillery-flash` yêu cầu câu báo minh họa tiếng Anh hoặc tiếng Việt; `cell-grid` kiểm miền của `gap` và hỗ trợ `grow: 0`.

`VidkitError` (nêu hiệu ứng và cách sửa) cho tham số không dùng được: hộp không có kích thước, thời lượng chuyển động bằng 0, vượt giới hạn do bên gọi đặt (`MicroPush max_dz`); `ValueError` cho `MapJourney` dưới hai điểm, `Wipe softness` ngoài 0..1 và hai khung khác cỡ.

## 7. Kế hoạch test
| Tầng | Ca kiểm | Yêu cầu |
| :--- | :--- | :--- |
| Module | `test_every_layer_satisfies_the_contract` (mọi lớp hiệu ứng tự được kiểm), `test_index_and_code_agree`, `test_every_effect_class_has_a_valid_unique_id`, `test_index_ids_run_without_gaps_or_reuse` (đã có) | VK-47, D-078 |
| Module | `test_an_overlay_draws_nothing_outside_its_span_and_something_inside`, `test_an_overlay_moves_while_it_is_shown`, `test_effects_fade_in_and_out`, `test_spotlight_dims_outside_the_box_and_keeps_the_box_bright`, `test_loupe_ring_marks_exactly_what_the_big_circle_shows`, `test_scale_bracket_grows_along_the_object_and_sits_under_it`, `test_map_journey_*`, `test_split_compare_*`, `test_cards_*`, `test_soft_open_*`, `test_wipe_reveals_from_left_to_right` (đã có) | VK-05, VK-06, VK-11 |
| Module | `test_push_has_no_ceiling_unless_the_caller_sets_one`, `test_a_new_layer_can_be_added_without_editing_scene` (đã có) | D-076, VK-14 |
| Regression | `test_each_installed_effect_has_a_golden_frame_and_matches_it_exactly`: mười lăm ảnh vàng, mỗi cái kèm khung "không có hiệu ứng" để ảnh vàng thấy được hiệu ứng (đã có) | VK-13, VK-29 |
| Regression | `test_regression_letter_spaced_capitals_share_one_baseline`, `test_regression_ruler_caption_of_a_silence_never_sits_on_the_footer`, `test_regression_map_plate_in_a_landscape_frame_keeps_text_and_land_inside` (khung thử EPIC-013G) | VK-69, VK-70, VK-71, VK-72, VK-48 |

## 8. Phủ yêu cầu
| Yêu cầu | Hợp đồng | Test |
| :--- | :--- | :--- |
| VK-13 | mọi lớp trong bảng ở mục 3 | `test_each_installed_effect_has_a_golden_frame_and_matches_it_exactly` |
| VK-14 | `Effect`, danh mục | `test_a_new_layer_can_be_added_without_editing_scene`, `test_index_and_code_agree` |
| VK-11 | `SoftOpen`, `Wipe` (và `Crossfade` ở `scene`) | `test_soft_open_never_goes_darker_than_its_floor`, `test_soft_open_and_wipe_start_on_a_and_end_on_b` |
| VK-06 | camera dùng chung | `test_spotlight_dims_outside_the_box_and_keeps_the_box_bright`, `test_loupe_ring_marks_exactly_what_the_big_circle_shows` |
| VK-63 | `FootageLayer` | `TestFootageFrames`, `TestFootageFit`, `TestFootageLook`, `TestFootageErrors` (module `fx`); ảnh vàng ``footage-clip`.png`; `test_the_layer_plays_the_real_clip_in_a_frame_by_time` (tích hợp) |
| VK-71, VK-72 | `RulerTimeline` (footer), `MapPlate` (`fitted_box`, `label_rects`), `draw_spaced` | `test_regression_letter_spaced_capitals_share_one_baseline`, `test_regression_ruler_caption_of_a_silence_never_sits_on_the_footer`, `test_regression_map_plate_in_a_landscape_frame_keeps_text_and_land_inside`, `test_regression_a_western_longitude_is_labelled_west_on_a_paper_plate` |
| VK-75 | `MiniMap` (`window`, `bounds`), `MiniMapFactory` | `TestMiniMapUnit`, `TestMiniMapModule`, `TestMiniMapFactory`; `test_every_layer_satisfies_the_contract`; ảnh vàng ``mini-map`.png` |
| VK-66 | `TrackAnimation`, `RidgeSnapper`, `Track` | `TestTrail`, `TestShot`, `TestOverlay`, `TestTrackErrors`, `TestRidgeSnapper`, `TestCut` (module `fx`); `test_every_layer_satisfies_the_contract`; ảnh vàng ``moving-tracks`.png` |
| VK-91 | `FootageLayer(transparent=True, text_rects)` | `test_footage_rgba_and_boxes.py`, `test_transparent_footage_layer_satisfies_determinism_and_opaque_canvas` (`test_layer_contract.py`) |

## 9. Chuyển từ mã hiện nay
| Mã hiện nay (`render_lib.py`) | Đích trong `fx` | Giữ, tránh |
| :--- | :--- | :--- |
| `spot` (rọi sáng) | `Spotlight` | mặt nạ bo góc làm mờ, tính trên ảnh nhỏ rồi phóng (nhanh); hộp theo camera thay `_CTX['rect']` |
| `mark` (khoanh vùng), `move`/`path` (camera) | `Loupe`, `ScaleBracket`, `PanTiltReveal` dùng `Camera` của `core` | Không trạng thái chung |
| các hiệu ứng FX-04 đến FX-10 thiết kế trong danh mục kênh nhưng **chưa có mã cũ** | bản cài đặt mới ở đây | Mã mới, chưa có bản vàng của video 07 |

## 10. Điều còn mở
| Câu hỏi | Quyết ở | Ghi chú |
| :--- | :--- | :--- |
| Hiệu ứng nào giữ, sửa, bỏ; mức tiếng đi cùng | owner, xem clip mẫu | clip ở `demos/fx` |
| Nối hiệu ứng vào gói ngách và sổ đăng ký | EPIC-009V | VK-14 |
| Hiệu ứng thẻ có hỗ trợ chữ Việt dài (ngắt dòng, dấu) | EPIC-009V | test với chữ Việt thật |
| Hằng số hình học nhỏ trong hàm vẽ thành tham số; nhãn thước có thể tràn khung khi hộp sát mép; `Wipe` dựng dải bằng vòng lặp Python mỗi khung | sau khi owner chọn hiệu ứng giữ | ghi từ rà soát 2026-11-12 |
| Bản đồ không vẽ biên giới (VK-17) | EPIC-009V | là quy tắc của gói ngách |

## 11. Nhật ký rà soát độc lập
| Ngày | Người rà soát | Phát hiện | Kết luận |
| :--- | :--- | :--- | :--- |
| 2026-11-12 | Agent mới, cùng loại mô hình, ngữ cảnh riêng; đột biến bằng monkeypatch trong tiến trình | Không chặn; 4 cần sửa, 5 nhỏ. Đã sửa: chấm dừng cuối của `MapJourney` mất với 237 trên 600 bộ điểm ngẫu nhiên (số thực còn dư), tham số suy biến thành `VidkitError` có cách sửa, tệp `.wav` còn lại khi dựng lỗi (nay dùng thư mục tạm), vạch chia `SplitCompare` co theo khung (ảnh vàng `split-compare` đổi, ghi lý do), `SoftOpen` nhận danh sách, cỡ chữ thẻ thành tham số, ghi nguồn giá trị mặc định, ba đột biến sống sót (lề tối, thước, mức sàn) có test riêng, đếm lại bảng ở mục 1. Chưa sửa: ghi ở mục 10 | Một lượt, owner đã duyệt hình ở clip mẫu (2026-11-12) |
| 2026-11-13 | Agent mới, cùng loại mô hình, ngữ cảnh riêng (D-082); nhóm V, W của mốc 5; 12 đột biến (6 bị bắt, 6 không) | Không chặn; 1 cần sửa: khóa `since`, `slide`, `push` của `detail-grid` trong `scenes.json` không có test nối; 2 nhỏ: lỗi `CardLine` là `ValueError`, danh sách ảnh sai số lượng là `ValueError` | Đã sửa: test nối khóa, `CardLine` và số ảnh ném `VidkitError`; xem EPIC-009W, Notes |
| 2026-11-15 | Agent mới, cùng loại mô hình, ngữ cảnh riêng (quy tắc mã mục 7); VK-63 và VK-64; 26 đột biến (20 bị bắt, 6 sống sót) | Không chặn; 5 cần sửa, 9 nhỏ. Đã sửa: nhạc cảnh cuối mờ ra trong video, `fade` không có `seconds` bị từ chối, cắt clip vào thư mục tạm rồi đổi tên, SAR về 1, so sánh biên một khung, thời gian ffmpeg có độ chính xác mili giây, `sound_levels` không bắt buộc, kiểm `span` và `speed`; thêm test cho các đột biến sống sót (`until` và `seconds`, biên làm tròn, khóa đệm đổi theo tệp, `push` theo đầu span, `focus` trục x, 30 khung mỗi giây, thư mục cắt dở). Sửa thêm: các mục `music` chồng nhau bị từ chối; tệp ngắn hơn `seconds` mà không nối vòng ghi trong USAGE. Chưa làm: mặt nạ tối góc tạo lại mỗi khung (thử tối ưu làm đổi ảnh vàng, chưa đo lợi ích nên bỏ), mối nối nối vòng chưa nghe | Một lượt, cùng loại mô hình; chờ owner xem demo |

**2026-11-16, `mini-map` `MiniMap` và hai sửa của `SplitCompare` (VK-75, D-124).** Rà soát bằng một người đọc mới trong một phiên riêng (độc lập về ngữ cảnh, không độc lập về mô hình; chốt cuối là owner duyệt khung hình). Không có điểm chặn. Cần sửa và đã sửa: dải quá cao khi ảnh không dài (nay `VidkitError` có cách sửa), `labels` là chuỗi hai ký tự (nay bị từ chối), tên camera hay ảnh sai trong nhà máy (nay `VidkitError` nêu cảnh), thiếu test đăng ký `mini-map` (đã thêm). Còn lại, nhỏ, chưa làm: vẽ khung vàng trên vùng dải thay vì cả khung hình; cỡ chữ nhãn có mức sàn 30 và vài hằng số nhìn (3, 6, độ mờ vàng 70) chưa thành trường của `Theme`; `120` của `SplitCompare` chưa là tham số.

**2026-11-27, `source-tag` `SourceTag` chế độ gọn `compact` và chuẩn hóa `--draft-scale` (VK-70).** Rà soát độc lập bởi subagent `81505b83` theo `vidkit-code-rules.md` §7 (độc lập ngữ cảnh, không độc lập mô hình). Không có điểm chặn (`294` unit + `23` architecture + `178` fx + `55` qa PASS). Cần sửa và đã sửa: cập nhật `SPEC.md` VK-70 và `fx.md` bảng §3 đồng bộ sàn `min_f = 12` của chế độ `compact` (`size < 28`); thêm kiểm tra đầu vào `size <= 0`, `edge < 0` ném `VidkitError` và bảo vệ `bounds()`/`_paint_patch()` khi khung hay `reference_width <= 0`; sửa nghịch đảo lề ngang nhỏ nhất giữa `compact` (`max(2, ...)`) và thường (`max(4, ...)`); bổ sung kiểm tra qua API công khai (`draw`, `bounds`, `VidkitError`) trong `test_source_tag_dateline.py`. Còn lại, nhỏ: hằng số tỉ lệ `compact` ghi chú nguồn thực nghiệm; giữ nguyên `PanelCardStyle()` làm mặc định để tương thích test cũ.

## 12. FX-17 ở EPIC-025 (VK-95, VK-97)
- `FootageLayer.footage_clips()` trả đoạn khung của lớp để pha chuyển động chuẩn bị.
- Khung đục, đúng khổ, khung cắt trùng toàn khung được ghi thẳng (không lấy mẫu); test so byte `tests/module/fx/test_footage_fast_path.py`.

### Cinematic camera easing

`CinematicFullbleed` dùng `camera.easing` tùy chọn `smooth` (mặc định) hoặc `linear`. Cả zoom và pan dùng cùng đồng hồ và giới hạn camera đã có. Với `linear`, các đoạn cùng ảnh và cùng vận tốc có thể nối liên tục. Test `TestContinuousCamera` kiểm tra vận tốc và đầu vào sai.
