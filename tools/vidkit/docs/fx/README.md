# vidkit — Danh mục hiệu ứng (FX)

**Thuật ngữ:** [Vocabulary §4](../../../../Docs/VOCABULARY/README.md#4-thuật-ngữ-bộ-công-cụ-dựng-video-vidkit). **Hợp đồng:** [`Effect`](../modules/core.md), [fx.md](../modules/README.md). Quyết định: [D-078](../../../../Docs/Decisions/D-078_vidkit-fx-catalog.md).

## At a glance
- **Việc:** danh mục duy nhất của mọi hiệu ứng trong bộ công cụ: mỗi hiệu ứng có mã `FX-nn` vĩnh viễn (không dùng lại, không đánh số lại), một lớp, và một hàng ở bảng dưới.
- **Không làm:** nêu quy tắc của kênh hay ngách (ví dụ "cảnh nào phải có hiệu ứng nào", CH-15 của AMN-8): đó là bộ quy tắc của gói ngách (D-076, D-077).
- **Giới hạn:** bảng là đăng ký, có thể rộng hơn năm cột (quy tắc tài liệu 14). Test `test_effect_index.py` bắt máy việc bảng và mã lệch nhau.
- **Xong khi:** mọi hiệu ứng ở trạng thái "đã cài" có lớp, ví dụ chạy được, ảnh vàng (VK-13) và test; hiệu ứng "dự kiến" chưa có lớp.
- **Chờ:** owner xem clip mẫu của các hiệu ứng mới (đã cài đủ FX-01 đến FX-18) ở EPIC-009P.
- **Tiếp theo:** thêm hiệu ứng mới khi cần (một hàng mới, một class, một ảnh vàng) theo thứ tự bảng.

Clip demo của từng hiệu ứng (có tiếng động): [demos/fx](../../demos/fx/README.md). Từ điển khóa tự động sinh của từng hiệu ứng và `scenes.json`: [KEYS.md](KEYS.md) (`python -m vidkit video-describe`).

## 1. Danh mục
Cột "Loại": `motion` (đưa hệ số phóng theo thời gian cho lớp ảnh), `layer` (một lớp vẽ trên cảnh), `transition` (trộn hai khung). "Động": hiệu ứng có chuyển động theo thời gian hay không (VK-15). "Mã CH-15" chỉ để tra chéo sang danh mục hiệu ứng của kênh AMN-8, không phải ràng buộc.

| ID | Tên | Lớp | Loại | Động | Trạng thái | Mã CH-15 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| FX-01 | Micro push | `MicroPush` | motion | có | đã cài | FX-01 |
| FX-02 | Pan and tilt reveal | `PanTiltReveal` | layer | có | đã cài | FX-02 |
| FX-03 | Spotlight | `Spotlight` | layer | có | đã cài | FX-03 |
| FX-04 | Scale bracket | `ScaleBracket` | layer | có | đã cài | FX-04 |
| FX-05 | Loupe inset | `Loupe` | layer | có | đã cài | FX-05 |
| FX-06 | Split compare | `SplitCompare` | layer | có | đã cài | FX-06 |
| FX-07 | Info card | `InfoCard` | layer | có | đã cài | FX-07 |
| FX-08 | Map journey | `MapJourney` | layer | có | đã cài | FX-08 |
| FX-09 | Question card | `QuestionCard` | layer | có | đã cài | FX-09 |
| FX-10 | Two-layer card | `TwoLayerCard` | layer | có | đã cài | FX-10 |
| FX-11 | Crossfade | `Crossfade` | transition | có | đã cài | — |
| FX-12 | Soft open | `SoftOpen` | transition | có | đã cài | — |
| FX-13 | Wipe | `Wipe` | transition | có | đã cài | — |
| FX-14 | Subtitles | `SubtitleLayer` | layer | có | đã cài | — |
| FX-15 | Timeline | `Timeline` | layer | có | đã cài | — |
| FX-16 | Detail grid | `DetailGrid` | layer | có | đã cài | — |
| FX-17 | Footage clip | `FootageLayer` | layer | có | đã cài | — |
| FX-18 | Moving tracks | `TrackAnimation` | overlay | có | đã cài | — |
| FX-19 | Source tag | `SourceTag` | layer | có | đã cài | — |
| FX-20 | Dateline | `Dateline` | layer | có | đã cài | — |
| FX-21 | End card | `EndCard` | layer | có | đã cài | — |
| FX-22 | Object caption | `ObjectCaption` | layer | có | đã cài | — |
| FX-23 | Mini map | `MiniMap` | layer | có | đã cài | — |
| FX-24 | Document highlight | `DocumentHighlight` | overlay | có | đã cài | — |
| FX-25 | Artillery flash | `ArtilleryFlash` | overlay | có | đã cài | — |
| FX-26 | Night grade | `NightGrade` | overlay | có | đã cài | — |
| FX-27 | Sonar rings | `SonarRings` | overlay | có | đã cài | — |
| FX-28 | Cell grid | `CellGrid` | overlay | có | đã cài | — |
| FX-29 | Editorial title | `EditorialTitle` | overlay | có | đã cài | — |

Ghi chú (VK-81): FX-26 đến FX-28 và các khóa mới của FX-05, FX-07/09/10, FX-15, FX-24, FX-25 vá bảy chỗ thiếu thấy khi xem trước AMN-13 bản dài tiếng Anh: `panel: false` (thẻ chỉ chữ), FX-05 trên khung hình (không cần ảnh), FX-24 `ring` và không cần camera, FX-15 `cursor`, FX-25 `horizon` (nhãn minh họa bắt buộc). Cách dùng ở [USAGE](../USAGE.md); khung mẫu ở [demos/fx/gap_frames](../../demos/fx/gap_frames).

Ghi chú: tên và số thứ tự của FX-01 đến FX-10 giữ trùng danh mục của kênh AMN-8 để tra chéo cho dễ, nhưng bộ công cụ chỉ cài phần **kỹ thuật chung** của mỗi hiệu ứng (ví dụ thẻ có chữ và bản đồ có tuyến); nội dung riêng của kênh (chữ trong thẻ, quy tắc "bản đồ không vẽ biên giới", VK-17) là dữ liệu hay quy tắc của gói ngách.

## 2. Thêm một hiệu ứng mới
1. Chọn ID kế tiếp (số lớn nhất trong bảng cộng một) và thêm một hàng, trạng thái "dự kiến".
2. Viết lớp: kế thừa lớp cổng của nó (`Motion`, `Layer` hay `Transition`) và `Effect`; khai báo `fx_id` và `title`; docstring có ví dụ chạy được; mọi giả định là tham số có mặc định (D-076); vị trí và cỡ tính theo `Theme` (không số 1080, 1920).
3. Đăng ký tên vào sổ đăng ký hiệu ứng khi `project` ghép (VK-14); không sửa `core` hay `scene`.
4. Thêm ảnh vàng (VK-13) và test; hợp đồng chung chạy tự động lên lớp mới.
5. Đổi hàng thành "đã cài" và điền tên lớp: test bảng-so-với-mã sẽ đỏ cho đến khi khớp.

## 3. Bố cục hai cột, chú thích đặt cạnh vật và dòng nguồn đặt riêng (2026-11-21)
Không có hàng mới trong bảng ở mục 1: đây là khóa mới của các hiệu ứng đã cài, thêm để đóng các lỗ hổng bố cục của video AMN-13 `gulf-of-tonkin-1964` (bản dài tiếng Anh, nhóm A và D). Khóa viết trong `scenes.json` được ghi ở [USAGE](../USAGE.md).

| Hiệu ứng | Khóa mới | Việc |
| :--- | :--- | :--- |
| FX-06 Split compare | `layout` (`"rows"` \| `"columns"`), `marks`, `sources` | hai ảnh cạnh nhau (trái và phải) với vạch chia dọc; nhấn FX-24 (gạch chân, tô sáng, khung) trong nửa của từng ảnh; mỗi ảnh một dòng nguồn riêng |
| FX-07, FX-09, FX-10 thẻ | `column` | thẻ nằm trong một cột của khung, hai thẻ đứng cạnh nhau, chữ giữ cỡ của thẻ toàn khung (`ColumnCardPainter`) |
| FX-22 Object caption | `at`, `align`, `size`, `style`, `edge`, `tracking`, `accent`, `text_colour`, `rule_opacity`, `scrim`, `drift_px` | chú thích đặt cạnh vật thể; `style: "literary"` (PRO-026) dùng nhãn hồi nhỏ giãn chữ + đường kẻ mảnh mờ + câu chủ đề in nghiêng có chân trên chuyển tối góc mềm (`ObjectCaption._draw_literary`) |
| FX-29 Editorial title | `style`, `mode`, `tracking`, `sub_tracking`, `accent`, `text_colour`, `rule_opacity`, `letterbox_rules`, `scrim`, `background`, `drift_px` | `style: "literary"` (PRO-026) bỏ 2 đường viền ngang letterbox và vầng xám giữa khung; hỗ trợ `mode: "title"` và `mode: "quote"` (`EditorialTitle._draw_literary`) |
| Dòng nguồn (FX-19 và `SourceLineLayer`) | `source_y`, `source_column` của mục và của cảnh | đặt dòng nguồn thấp hơn hay trong một cột, để không đè dòng chữ đầu của trang tài liệu |

Demo: một khung nhỏ cho mỗi khóa trong [demos/fx/gaps](../../demos/fx/gaps/README.md).

## 4. Bản đồ FX-08: cú hạ, nhiều tuyến, vùng sáng, kính chiến thuật, chữ đọc được trên điện thoại, tông ảnh hải đồ (2026-11-21)
Khóa mới của tấm bản đồ `MapPlate` (FX-08, VK-72), thêm để đóng các lỗ hổng bản đồ của video AMN-13 `gulf-of-tonkin-1964` bản dài tiếng Anh (nhóm B, mục 3.3 của storyboard); cách ghi từng khóa ở `docs/USAGE.md` mục FX-08.

| Lỗ hổng | Khóa | Việc |
| :--- | :--- | :--- |
| Cú hạ từ khung Đông Nam Á xuống Vịnh Bắc Bộ (S01) | `fill`, `descend_from` | bản đồ tràn cả khung 16:9, cửa sổ co từ rộng xuống `window` theo tỉ lệ đều (`descend_window`); tên địa danh hiện dần khi gần tới |
| Nhiều tuyến và hai vùng sáng (S45, S58, S74) | `tracks`, `zones` | cung cong, đường bay nhiều điểm, nhãn từng tuyến đặt cạnh tuyến; vùng sáng có tâm sáng nhất, nhãn, màu riêng và mốc hiện tùy chọn; tuyến vẽ dần theo `route_span` |
| Kính chiến thuật (S01) | `look: "glass"` hoặc `Theme.map_style: "glass"`, `tilt` | `GlassMapStyle`: than `#0F1216`, tuyến ngà `#E0D4BA`, quầng và viền vát đồng `#D6A84E`, nghiêng 5 độ cả ở khung phủ kín; chỉ cho bản đồ không nhãn trận do vidkit vẽ |
| Vellum mực cổ (VK-90) | `look: "vellum"` hoặc `Theme.map_style: "vellum"` | `VellumMapStyle`: đất vellum `[243, 226, 196]` kèm vân nổi địa hình, biển xám ô-liu `[168, 163, 150]` kèm bóng đổ bờ biển, vùng `zones` vẽ hổ phách bán trong suốt phẳng (`zone_fill_alpha`) |
| Chữ đọc được trên điện thoại, thước tỉ lệ và nhãn trục trên vùng phụ đề | `label_scale`, `subtitle_top` | nhân cỡ tên và nhãn tuyến; hộp bản đồ, nhãn trục và thước tỉ lệ nằm trên mép `subtitle_top` |
| Hải đồ in nền trắng sáng trong khung nền than (S12, S14, S23, S30) | `picture_tones` (đầu `scenes.json`) | `ChartTone`: `night` (mực in thành ngà trên nền than, từng điểm ảnh giữ nguyên), `dim` (nhân độ sáng), `crop` (cắt), `cover` (che nhãn in không thuộc bằng chứng; danh sách che được ghi, không đổi lặng lẽ) |

Xác định mục đích của bản đồ trước khi chọn FX. Dùng đặc tả và TECH-REQUEST khi cần cách thể hiện mới. Chọn cách thể hiện theo [WORKFLOW_06](../../../../Docs/Documentary-System/common/workflows/P2_directing-and-creation/WORKFLOW_06_VISUAL_AND_SOUND.md). Với bản đồ tĩnh, tiêu đề có ý nghĩa cùng nhãn vị trí hoặc dòng giải thích có thể cung cấp đủ định hướng. Thêm nguồn, ngày, chú giải hay chỉ dấu bất định khi cần. Chỉ thêm tuyến động, vùng hiện dần hoặc cú máy khi giúp hiểu hoặc khi ngách yêu cầu. Lint tấm trống sàng lọc cấu hình. Kiểm đọc hiểu trên bản dựng ở chế độ tắt tiếng.

Luật toàn vẹn lịch sử: toạ độ và chữ của hải đồ lịch sử không bị đổi; `night` và `dim` chỉ đổi màu, `crop` và `cover` là lựa chọn của chủ kênh cho từng ảnh; bản đồ sơ đồ vẫn ghi `Schematic`; kính chiến thuật không bao giờ phủ lên hải đồ có nhãn in.

Demo: một khung cho mỗi mục trong [demos/map_gaps](../../demos/map_gaps) (`render_map_gaps.py` dựng lại). Ảnh vàng của hai bản đồ mẫu không đổi: các lỗi so khớp ảnh vàng trên máy này có từ trước thay đổi (kiểm bằng bản HEAD, phông và Pillow của máy).

## 5. Tên dùng trong `fx` và các lớp không có mã `FX-nn`
`"fx"` của một lớp nhận tên hay mã (VK-149); bảng tên nằm ở `vidkit/project/models/fx_names.py`. Tên của 29 hiệu ứng có mã: `FX-01` micro-push; `FX-02` pan-and-tilt-reveal; `FX-03` spotlight; `FX-04` scale-bracket; `FX-05` loupe-inset; `FX-06` split-compare; `FX-07` info-card; `FX-08` map-journey; `FX-09` question-card; `FX-10` two-layer-card; `FX-11` crossfade; `FX-12` soft-open; `FX-13` wipe; `FX-14` subtitles; `FX-15` timeline; `FX-16` detail-grid; `FX-17` footage-clip; `FX-18` moving-tracks; `FX-19` source-tag; `FX-20` dateline; `FX-21` end-card; `FX-22` object-caption; `FX-23` mini-map; `FX-24` document-highlight; `FX-25` artillery-flash; `FX-26` night-grade; `FX-27` sonar-rings; `FX-28` cell-grid; `FX-29` editorial-title.

Các lớp không có mã `FX-nn` (khóa của từng lớp ở [KEYS.md](KEYS.md)):

| Tên | Việc | Yêu cầu |
| :--- | :--- | :--- |
| `adjust` | lớp điều chỉnh màu: `brightness`, `contrast`, `saturation`, `blur`, `tint`, `tint_amount`, `strength` (`look` tên chỉ khi gói khai `looks`), trong một `span` | VK-129 |
| `effect` | hiệu ứng ánh sáng và chất liệu (`film-grain`, `glow`, vignette...) trên các lớp bên dưới | VK-132, VK-137 |
| `particles` | hạt bụi, tàn lửa, tuyết, mưa theo `preset`, `count`, `seed`, `region` | VK-133 |
| `warp` | biến dạng lưới: `bend` hoặc `wave` | VK-136 |
| `group` | nhóm lớp con dùng chung `enter`, `exit`, `keys` | VK-142 |
| `null` | lớp không vẽ, dùng làm cha (`parent`) hay gắn vật bám `track` | VK-143 |
| `comic-panel` | khung truyện đa giác (`kind`: `inset`, `diagonal_split`, ...) với `placement`, `focal`, `zoom`, `enter_*`, `exit_*`, `split_keys` | VK-156, VK-175, VK-176 |
| `comic-motion` | ảnh nền khung truyện với chuyển động nhẹ `motion_kind`: `static` (cũng dùng cho tấm tiền cảnh có alpha), `breath`, `bob`, `slide_in`, `parallax` | VK-156, VK-157 |
| `comic-bubble` | bóng thoại: 6 kiểu vẽ vector và kiểu `extracted_overlay` dùng PNG giấy | VK-158 |
| `comic-sfx` | chữ tượng thanh (`text`, `anchor_ratio`, `tilt_deg`, `scale`, `burst_style`) | VK-158 |
| `comic-manpu` | biểu tượng cảm xúc manga (ví dụ `sweat`) neo theo đầu nhân vật, đơn vị `U` | VK-159 |
| `comic-fx` | nét hiệu ứng `kind`: `speed_lines`, `radial_focus_lines`, `gloom_lines`, `directional_lines`, `impact_burst`, `impact_frame`, `color_shift`, `deadpan_hold` | VK-159, VK-171 |
| `cinematic-fullbleed` | ảnh tĩnh toàn khung điện ảnh: `picture`, `focal`/`focal_from`/`focal_to` (reframe trong một master), `camera` {`move`: establishing-push/profile-drift/pan/memory-pull/pull-back/macro-push/quiet-hold/ending-hold, `zoom_from`, `zoom_to`, `pan_x`, `pan_y`, `easing`: smooth/linear/through}, `foreground` (none/warm-bokeh/candle-bokeh/dust/sun-dust/rain/mist/red-glow), `particle_options`, `light_options`, `depth_stack`, `flicker`, `grade` (amber-teal/warm-home/redlight-teal/rain-teal/wedding-amber/wedding-night/dawn/none; grade theo địa điểm gần trung tính, saturation/brightness khóa trong lớp), `grain`, `vignette`, `letterbox_ratio`. Khóa da mịn trong lớp: zoom mặt/cảnh thường trần 1.14 (quiet 1.04, ending 1.06, macro vật chứng 1.20), grain trần 0.015 (giá trị legacy >1 kiểu ffmpeg noise bị cap), grade gần trung tính, không sharpen/clarity | VP-906 |
| `title-typography` | chữ mở đầu lower-third serif (`title`, `subtitle`), fade theo đồng hồ overlay, chạy qua nhiều beat được | VP-906 |
| `chapter-typography` | thẻ chương lower-third serif (`kicker`, `title`), fade theo đồng hồ overlay, chạy qua nhiều beat được | VP-906 |

Transition timeline viết bằng chữ: `dissolve`/`crossfade` = FX-11, `fade-black` = FX-12 với `floor` đen, `soft-open` = FX-12. Overlay (title/chapter) chạy qua cut được: compiler cắt theo từng video clip và giữ `span_offset`/`total_seconds` để fade không khởi động lại ở cut; overlay hở trên gap không hình vẫn là TL-06.

Âm thanh timeline: voice clip khai `gain_db` từng câu (chuẩn hóa vai diễn ngang người dẫn theo LUFS đo được); BGM khai `below_voice_db` và mixer sidechain-duck nhạc dưới voice (~6 dB khi có thoại, threshold −30 dB, ratio 3, attack 25 ms, release 400 ms) nên nhạc nâng được ở khoảng lặng/ending mà không át lời.

`cinematic-fullbleed` hỗ trợ `particle_options` bật chế độ hạt lặp liền mép, dịch dưới pixel. Các khóa gồm `count`, `seed`, `radius_px` `[min,max]`, `blur_px`, `speed` `[x,y]`, `strength` từ 0 đến 1 và `exclude` gồm các hộp `[left,top,right,bottom]` theo tỷ lệ khung. Kích thước và vận tốc quy chiếu 720p. Preset thêm `mist` và `red-glow` cần khai báo `particle_options`. Không khai báo object này giữ hành vi cũ.
