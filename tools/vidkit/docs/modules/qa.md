# vidkit — Thiết kế mô-đun `qa`

**Trạng thái:** v0.1 (tài liệu sống theo D-075), viết cùng mã ở EPIC-009Q (phần lint tĩnh và kiểm tệp tối thiểu; kiểm video đầy đủ và tờ ghép từng giây ở EPIC-009T); chưa qua rà soát độc lập (D-070). **Thuật ngữ:** [Vocabulary §4](../../../../Docs/VOCABULARY/README.md#4-thuật-ngữ-bộ-công-cụ-dựng-video-vidkit). **Kiến trúc:** [SAD](../SAD.md) §4. **Quy tắc mã:** `.agents/rules/vidkit-code-rules.md`. **Hợp đồng chung:** [CONTRACTS](../CONTRACTS.md).

## At a glance
- **Việc của mô-đun:** kiểm chất lượng: lint tĩnh trên đồ thị lớp của một cảnh, không cần dựng (chống đứng yên, dòng nguồn, chữ chồng nhau và chồng dải phụ đề, sàn độ sáng của chuyển cảnh, lớp "mờ"), và kiểm tệp đã dựng (`ProbeFactsChecker`).
- **Không làm:** quyết định quy tắc nào bật cho kênh nào (`project` ghép theo gói ngách, D-076, D-077); dựng khung; chạy ffmpeg (cổng `MediaMeter`, `FrameGrabber` do `qa` khai báo, `media` cài).
- **Phụ thuộc:** `core` và `scene` qua gói gốc, thư viện chuẩn. `media` nhập `qa` để cài `MediaProbe`.
- **Yêu cầu phục vụ:** VK-08, VK-15, VK-16, VK-26, VK-27, VK-28, VK-42, VK-84; D-076.
- **Giới hạn:** mỗi quy tắc dùng siêu dữ liệu mà lớp tự khai (`moving`, `known`, `bounds`, `min_luma`), nên lớp khai sai thì quy tắc sai; chữ trong thẻ (`InfoCard`...) chưa khai `bounds` nên chưa vào kiểm chồng chữ; ngưỡng là tham số, chưa đo.
- **Xong khi:** mỗi lỗi của video 07 trong VK-28 có một dòng thời gian mẫu bị bắt (đã có bốn: đứng yên, thiếu nguồn, chồng chữ, sàn sáng) và lint chạy trong vài giây.
- **Chờ:** rà soát độc lập của nhóm Q; owner xem ở EPIC-009L.
- **Tiếp theo:** gói ngách bật các quy tắc kèm ngưỡng của kênh và `ReviewProfile` của kênh (EPIC-009V). Kiểm video và tờ ghép đã có ở mục 12.

## 1. Trách nhiệm và ranh giới
| Thuộc `qa` | Không thuộc `qa`, nhận bởi |
| :--- | :--- |
| `LintRule`, `Linter`, các quy tắc lint, `Finding` | Quyết bật quy tắc nào và ngưỡng: `project`, gói ngách |
| `FactsChecker`, `MediaProbe` (cổng) | Chạy ffprobe: `media` |
| Dòng thời gian phẳng của cảnh (`items`): mọi lớp kèm tên cảnh và giây của video (`LayerKind`, `Span`, EPIC-016G) | Mô hình thời gian: `scene` |

## 2. Sơ đồ
```mermaid
classDiagram
  class LintRule { <<abstract>> code check(scene) }
  class Linter { <<abstract>> run(scene) }
  LintRule <|-- SourceLineRule
  LintRule <|-- StillnessRule
  LintRule <|-- TextOverlapRule
  LintRule <|-- TransitionFloorRule
  LintRule <|-- FootageFitRule
  LintRule <|-- UnknownLayerRule
  Linter <|-- RuleLinter
  RuleLinter o-- LintRule
  LintRule ..> Finding
```

```mermaid
flowchart LR
  S["Scene.placed_layers + joins"] --> T["items: lớp, tên cảnh, giây video"]
  T --> A["StillnessRule: khoảng không lớp nào chuyển động"]
  T --> B["SourceLineRule: ảnh có dòng nguồn cùng cảnh phủ hết"]
  T --> C["TextOverlapRule: bounds của chữ giao nhau hay chạm dải phụ đề"]
  S --> D["TransitionFloorRule: min_luma của chuyển cảnh"]
  T --> E["UnknownLayerRule: lớp known = False"]
  T --> F["FootageFitRule: `footage-clip` đúng fit của gói"]
  A --> F["Finding: mã, thông điệp, cảnh, giây"]
  B --> F
  C --> F
  D --> F
  E --> F
```

## 3. Hợp đồng công khai
| Tên | Ký hiệu | Hợp đồng | Lỗi |
| :--- | :--- | :--- | :--- |
| `Finding` | `code`, `message`, `scene`, `second`, `severity`, `file` | một phát hiện; `second` là **giây của video** (không phải giây trong cảnh); `severity` là `error` hoặc `warning` | — |
| `LintRule` (cổng) | `code`, `check(scene)` | trả các `Finding` (rỗng khi qua), không dựng khung, không đọc tệp | — |
| `Linter` (cổng), `RuleLinter(rules)` | `run(scene)` | chạy mọi quy tắc theo thứ tự, nối các phát hiện | — |
| `StillnessRule(max_seconds, ignore_from=None)` | `check` | báo mỗi khoảng dài hơn `max_seconds` (khoảng đúng bằng ngưỡng không bị báo, dung sai 1e-6 giây cho sai số số thực; khoảng bị cắt ở độ dài video; lớp có khoảng hiện rỗng không tính là chuyển động) không lớp nào đang hiện **khai** chuyển động; lớp `known = False` tính như đang chuyển động (và bị `UnknownLayerRule` cảnh báo); không báo sau `ignore_from` (thẻ cuối chủ ý đứng yên) | `ValueError` khi `max_seconds <= 0` |
| `SourceLineRule` | `check` | mỗi lớp ảnh phải có `source` khác rỗng và một lớp `source_line` cùng cảnh, cùng chữ, phủ hết khoảng hiện của ảnh; thấy cả lớp trong cảnh nối tiếp | — |
| `TimelineRule(ABC)`, `TimelineRules(ABC)`, `RuleSetTimelineRules`, `TimelineView`, `PictureShot`, `OverlayShot`, `JoinUse`, `BedShot`, `OriginDwellRule(giây, chỉ_khung_dọc, mức)`, `DoubleCropRule(mất_tối_thiểu, zoom_cảnh_báo, zoom_lỗi, mức)`, `OverlayMotionRule(mức)`, `CameraMixRule(tỉ_lệ, mức)`, `JoinMixRule(mức)`, `BedRangeRule(thấp, cao, mức)` | quy tắc đọc `TimelineView` (clip, lớp phủ, chỗ nối, nhạc nền đã giải ra giây, nguồn gốc `VA`/`VF`, `pointer`) thay vì `Scene`: `LINT-DWELL`, `LINT-DOUBLE-CROP`, `LINT-TEXT-MOTION`, `LINT-CAMERA-MIX`, `LINT-JOIN-MIX`, `LINT-BED-DB` (VK-178, [thiết kế](../DESIGN_BP08_DRAFT1FPS.md) §3); `qa` không nhập `timeline`, `project` dựng `TimelineView` | `Finding` có `pointer` và `fix` |
| `SubjectRule(ctx, pointers, step=0.25)`, `SafeAreaRule(ctx, area, pointers, step=0.25)`, `ContrastRule(ctx, minimum, pointers, ring=6, probes=12)`, `GlyphRule(ctx, motion_texts, pointers)` | `LINT-SUBJECT` (chữ đè vùng `subjects`), `LINT-SAFE-AREA` (chữ vào dải nền tảng che), `LINT-CONTRAST` (một thời điểm mỗi lớp `glyph_only`: vẽ lớp trên nền đen và nền trắng lấy nét chữ, màu chữ, viền, nền là trung vị độ sáng trong vành `ring`; đạt khi tỉ số WCAG ≥ min hoặc có viền đạt; bỏ qua lúc có lớp chuyển động), `LINT-GLYPH` (ký tự thiếu ở mọi phông của `faces()`); `pointers` là `id(lớp) -> "<tệp>#<pointer>"`; mỗi `Finding` có `pointer`, `fix` (VK-108) | `ValueError` khi giới hạn sai |
| `SafeStrips(ABC)` → `ReferenceSafeStrips(reference_width)` | `strips(size, area) -> [(side, Rect)]` | cổng chung của `SafeAreaRule` và lớp vẽ `--safe-zone` (VK-182): đổi các dải `top`/`bottom`/`left`/`right` (điểm ảnh khung tham chiếu) thành hình chữ nhật của khung đang xét theo `rộng / reference_width`, bỏ dải bằng 0, thứ tự `top, bottom, left, right`; `SafeAreaRule` nhận nó qua tham số `strips` | `ValueError` khi `reference_width <= 0` |
| `ink_rects(layer, local_t, ctx, size)`, `items(scene)` | hàm chung: hộp mực của lớp bản đồ (`TextOverlapRule` và `video-frame --info` dùng cùng hàm, VK-107); mọi lớp với giây của video (`qa.Item`) | — |
| `TextOverlapRule(ctx, step=0.25, band=None)` | `check` | mỗi `step` giây **và tại lúc mỗi chữ xuất hiện** (nên chữ ngắn không bị sót), `bounds` của các lớp chữ, nhãn/thẻ bản đồ `MapPlate.label_rects` (`VK-88`, D-154), hộp `FootageLayer.text_rects` (`layout_boxes`, VK-91 — kiểm cả va chạm với phụ đề `subtitles` và `band`), và dòng nguồn đang hiện không được giao nhau; mỗi cặp báo một lần ở **giây lấy mẫu đầu tiên thấy chồng** | `ValueError` khi `step <= 0` |
| `TransitionFloorRule(floor)` | `check` | mỗi `Join` **có chồng khung (`frames` ≥ 1)** mà chuyển cảnh khai `min_luma` dưới `floor` là một phát hiện (kênh giữ trên 26 của 255; độ sáng tính theo trọng số 0,299/0,587/0,114; cắt cứng thì không có chuyển cảnh để kiểm; **chuỗi lồng trong chuỗi chưa được duyệt**, chỉ các `Join` của cảnh ngoài; khung tối nhất thực tế của một chuyển cảnh N khung sáng hơn sàn vì không có khung nào đúng `u = 0,5`, nên quy tắc thận trọng) | — |
| `UnknownLayerRule` | `check` | mỗi lớp `known = False` là một cảnh báo | — |
| `FootageFitRule(required_fit='contain')` | `check` | kiểm từng lớp `footage-clip` dùng đúng chế độ `fit` của gói ngách; lệch chế độ trả `Finding` mức `warning` để tương thích gói cũ | — |
| `MapContentRule(min_seconds=3.0)` | `check` | Báo lỗi tấm `map-journey` trống theo ngưỡng hiện có. Bản đồ định vị có tiêu đề và nhãn vị trí hoặc dòng giải thích không cần chuyển động hay thẻ lặp. Quy tắc không kiểm độ rõ hay diễn giải. | — |
| `FactsChecker`, `ProbeFactsChecker` | `check(path, composition)` | khổ, fps, thời lượng sai quá một khung, số luồng | lỗi của `MediaProbe` |
| `StoryboardSheet` (cổng), `PillowStoryboardSheet(per_page=24, thumb_width=360, columns=None)` (D-180, VK-101) | `make(frames, out, banner)` | vẽ tờ `storyboard_01.png`... (tối đa 24 khung/trang, 6 cột dọc hoặc 4 cột ngang, nhãn dưới khung, dải đỏ đầu trang khi có `banner`) | `ValueError` |

## 4. Phụ thuộc
Nhập `core` (`Composition`, `Ctx`, `Rect`, `MediaFacts`) và `scene` (`Scene`, `Layer`); không đọc tệp. Quy tắc cần `Ctx` (kiểm chồng chữ, vì mực chữ phụ thuộc font) nhận qua hàm khởi tạo. **Mọi quy tắc của kênh là quy tắc bật được** (D-076): `project` hay gói ngách chọn tập quy tắc và ngưỡng; không quy tắc nào được lõi gọi.

## 5. Hành vi chính
1. **Giây của video.** `items` đổi giây trong cảnh sang giây của video bằng độ lệch khung của cảnh (CONTRACTS §1.1), nên phát hiện ở cảnh thứ hai nêu giây trong video.
2. **Siêu dữ liệu tự khai.** Quy tắc đứng yên chỉ biết lớp nào chuyển động vì lớp tự khai (`ImageLayer` khai theo `Motion`, lớp phủ khai theo hình của chính nó). Lớp bọc hàm cũ không khai được nên bị cảnh báo.
3. **Chuyển cảnh.** Sàn độ sáng nằm ở chuyển cảnh (`SoftOpen.min_luma` tính từ màu sàn), không phải ở việc dựng khung: kiểm tĩnh, không cần dựng.
4. **Cái chưa phủ:** chữ trong thẻ chưa khai `bounds`, nên thẻ có thể chồng chữ mà lint chưa thấy; khoảng đứng yên trong lúc chuyển cảnh chồng (`Join`) chưa được tính là chuyển động.

## 6. Lỗi
Quy tắc không ném lỗi nghiệp vụ: chúng trả `Finding`. `LintFailed` và `CheckFailed` do `project` ném khi có phát hiện mức `error`.

## 7. Kế hoạch test
| Tầng | Ca kiểm | Yêu cầu |
| :--- | :--- | :--- |
| Module | `test_a_still_picture_longer_than_the_limit_is_reported_with_scene_and_second`, `test_moving_pictures_and_a_raised_limit_are_clean`, `test_an_end_card_after_ignore_from_may_stand_still`, `test_stillness_is_found_inside_a_sequence_at_the_video_second` (đã có) | VK-15, VK-28 |
| Module | `test_an_image_without_a_source_line_is_reported_in_a_sequence_too`, `test_a_source_line_of_the_next_scene_does_not_cover_the_picture` (đã có) | VK-16 |
| Module | `test_two_texts_on_top_of_each_other_are_reported_once_with_the_second`, `test_a_text_over_the_subtitle_band_is_reported` (đã có) | VK-08, VK-28 |
| Module | `test_a_soft_open_floor_below_the_limit_is_reported`, `test_a_legacy_layer_is_a_warning_not_an_error`, `test_the_linter_joins_the_findings_of_all_rules` (đã có) | VK-28 |
| Module | `TestFootageFitRule` (`test_lint_rules.py`), nối dây `lint_rules` (`test_niche_pack.py`) | VK-84 |
| Module | `TestMapContentRule`, gồm `test_regression_static_orientation_map_has_context` và ca chấm ghim rời rạc (D-169) | VK-28 |
| Module | các ca kiểm tệp của skeleton (`test_qa.py`) (đã có) | VK-42 |

Kiểm đột biến: sau rà soát độc lập, 38 đột biến được thử; những cái sống sót ban đầu (làm tròn thời gian của cảnh, điều kiện `<` ở cuối khoảng hiện, dải phụ đề, trọng số độ sáng, biên của sàn, hàng ngắn trong sổ, ranh giới của mã) đều đã có test riêng và bị bắt. Chỉ còn một đột biến tương đương: bỏ vế "cùng cảnh" của quy tắc nguồn (hai cảnh không chồng nhau về thời gian; vế đó bảo vệ phần chồng của `Join`).

## 8. Phủ yêu cầu
| Yêu cầu | Hợp đồng | Test |
| :--- | :--- | :--- |
| VK-08 | `TextOverlapRule` | hai ca chồng chữ |
| VK-15 | `StillnessRule`, siêu dữ liệu `moving` | bốn ca đứng yên |
| VK-16 | `SourceLineRule` | hai ca nguồn |
| VK-28 | cả bộ quy tắc, `RuleLinter` | `test_the_linter_joins_the_findings_of_all_rules` và các ca trên |
| VK-84 | `FootageFitRule` | `TestFootageFitRule` (`test_lint_rules.py`), `lint_rules` (`test_niche_pack.py`) |
| VK-91 | `TextOverlapRule` vs `subtitles` & `layout_boxes`, `MapContentRule` | `test_text_overlap_rule_catches_fx14_subtitles_band_and_dateline_against_layout_boxes` (`test_footage_rgba_and_boxes.py`) |

## 9. Chuyển từ mã hiện nay
| Mã hiện nay | Đích trong `qa` | Giữ, tránh |
| :--- | :--- | :--- |
| `test_orient_rules`, `orient`, `_CTX['transition']` (kiểm chuyển camera AX-12) | chưa chuyển: dùng `Layer.transitions`, `plane` (EPIC-009T) | không trạng thái chung |
| `LINT-MAP-EMPTY` | Chấp nhận tiêu đề kèm nhãn vị trí/dòng giải thích trong bản đồ tĩnh (D-169) | Giữ mã, ngưỡng và phép kiểm tấm trống |
| kiểm `VI-1`, `VI-2`, `MO-8`, `MO-10`, `AU-*`, `TX-*` trong `probe.py` | EPIC-009T (kiểm video) | giữ nguyên mã ID kiểm (VK-26) |

## 10. Điều còn mở
| Câu hỏi | Quyết ở | Ghi chú |
| :--- | :--- | :--- |
| Thẻ chữ khai `bounds` để vào kiểm chồng chữ | EPIC-009T | cần cỡ thẻ từ `CardPainter` |
| Duyệt chuỗi lồng chuỗi cho quy tắc sàn sáng; tính chính xác khoảng chồng chữ (hiện chỉ lấy mẫu) | EPIC-009T | ghi từ rà soát 2026-11-12 |
| Tính khoảng chuyển cảnh chồng là chuyển động | EPIC-009T | |
| Ngưỡng 2,5 đến 3 giây và 26 của 255 | gói ngách (EPIC-009V) | giá trị của kênh, chưa đo ở đây |

## 11. Nhật ký rà soát độc lập
| Ngày | Người rà soát | Phát hiện | Kết luận |
| :--- | :--- | :--- | :--- |
| 2026-11-12 | Agent mới, cùng loại mô hình, ngữ cảnh riêng; 38 đột biến | Không chặn; 10 cần sửa và nhiều đột biến sống sót; đã sửa: sổ tài sản bỏ sót hàng (hàng ngắn, ID viết thường hay in đậm, tiêu đề phụ, khối mã), tiền tố ID (VA-1 và VA-10), từ "bỏ" chỉ tính ở đầu ô tài sản, giấy phép không cần tệp so không phân biệt hoa thường, đường dẫn có dấu cách, ID trùng, tệp ngoài thư mục; chữ ngắn không bị sót khi lấy mẫu, đứng yên đúng bằng ngưỡng và sai số số thực, lớp rỗng không tách khoảng đứng yên, khoảng bị cắt ở độ dài video, cắt cứng không bị báo sàn sáng; test mới cho mọi đột biến sống sót | Một lượt; owner xem ở EPIC-009L |
| 2026-11-27 | Agent riêng, D-169 | Vòng 1: thiếu khai báo VK-48, tên rỗng qua lint, thiếu ca subtitle. Đã sửa. Vòng 2: 50 test và 11 đối chiếu, không còn phát hiện. | Đạt trong phạm vi MapContentRule. |

## 12. Kiểm video đã dựng và tờ ghép (EPIC-009T; VK-26, VK-27)
**Việc:** thay `probe.py`: đo tệp video và ghi bảng kiểm với đúng mã ID của rubric `review-video`, rồi dựng tờ ghép từng giây.

```mermaid
classDiagram
  class MediaMeter { <<abstract>> levels levels_between mean_between black freeze silence luma }
  class FrameGrabber { <<abstract>> grab(path, second, width) / grab_many(path, seconds, width) }
  class VideoChecks { <<abstract>> rows(path, seconds, fps, cues) }
  class SheetMaker { <<abstract>> make(path, times, out) / tile(frames, out) }
  VideoChecks <|-- MeterVideoChecks
  SheetMaker <|-- GridSheetMaker
  MeterVideoChecks o-- MediaMeter
  GridSheetMaker o-- FrameGrabber
  MeterVideoChecks ..> ReviewProfile
  MeterVideoChecks ..> CheckRow
```

| Tên | Hợp đồng | Lỗi |
| :--- | :--- | :--- |
| `ReviewProfile` | mọi ngưỡng của rubric (−14 LUFS ± 1, đỉnh −1,0 dBTP, nghỉ 0,8 giây, đen 0,1 giây, đứng yên 1,5 giây, nhịp cắt, 20 ký tự mỗi giây, 42 ký tự, 2 dòng, cue 0,8 giây); mỗi ngưỡng ghi hàng rubric của nó; là giá trị của kênh nên gói ngách đưa bản riêng (D-076) | `ValueError` khi dung sai âm hay thời gian không dương |
| `MeterVideoChecks(meter, profile)` | `rows(path, seconds, fps, cues)`: `AU-1` đến `AU-5`, `VI-1` đến `VI-3`, `MO-0`, `MO-8` đến `MO-10`, và `TX-1` đến `TX-4` khi có cue; mỗi hàng `PASS`, `FLAG`, `REVIEW` hay `INFO`; các khung được đọc một lần cho cả hàng chớp sáng lẫn hàng chuyển động; đo không được thì `FLAG`, không bao giờ `PASS` | `MediaError` từ máy đo |
| `GridSheetMaker(grabber, tile=270, columns=4, per_sheet=12)` | một khung mỗi giây (lấy cả trang qua `grab_many`, EPIC-014B), ô 270 điểm ảnh, nhãn giây màu vàng trên nền xám đậm, trang `sheet_01.png`...; video 73 giây ra 7 trang (VK-27) | `ValueError` khi cỡ dưới 1 |
| `GridSheetMaker.tile(frames, out)` | ghép các khung đã có, mỗi khung một nhãn chữ (`12.5s SC-3`); `make` lấy khung từ tệp rồi gọi `tile` với nhãn `f"{t:.1f}s"`, nên tờ của `video-review` giữ nguyên byte (VK-106); độ rộng ô là thuộc tính `tile_width` | — |
| `FfmpegMeter`, `FfmpegFrameGrabber` (trong `media`) | cài hai cổng bằng ffmpeg | `MediaError` nêu tệp |
| Lệnh `video-review` (trong `project`) | in bảng Markdown và đường dẫn các trang; thoát 1 khi có hàng `FLAG`, hàng `REVIEW` cần người xem | |

**Đã so với `probe.py` (VK-26):** trên video 07 dựng lại và trên một clip tổng hợp có đoạn đen, đoạn đứng hình và đoạn lặng, mọi mã ID hai bên đều cùng kết luận (test tích hợp chạy cả hai). Khác biệt duy nhất là cách in danh sách rỗng (`none`, không phải `[]`) và số khoảng thời gian.

**Giới hạn:** không có hàng `TE-n` (khổ, mã hóa, màu, dung lượng): `ProbeFactsChecker` kiểm khổ, fps, độ dài và số luồng, còn mã hóa, thẻ màu và `moov` chưa chuyển; cắt và đổi tốc độ cho từng cue (VK-25) nằm ở `SoundCue` của `core` và bộ trộn của `media`; tờ ghép chưa thêm khung sau mỗi điểm cắt, khung đầu 10 giây chỉ lấy mỗi giây khi `--step 1` và chưa có bảng phân cảnh theo từng cue (`probe.py` có cả hai); sàn sáng ở chuyển cảnh vẫn là kiểm tĩnh.

## 11. Nhật ký rà soát độc lập
| Ngày | Người rà soát | Phát hiện chặn / cần sửa / nhỏ | Kết luận |
| :--- | :--- | :--- | :--- |
| 2026-11-15 | Rà soát độc lập EPIC-014B (D-070, D-116): bộ đo một lượt có bộ nhớ đệm và trích xuất khung hình song song | 0 chặn, 1 cần sửa: `FfmpegMeter` lưu đệm `(path, size, mtime_ns)` tránh đo lại tệp không đổi; `FrameGrabber.grab_many` chạy song song đa luồng giảm thời gian vẽ tờ ghép từ ~4 s xuống ~1,2 s | Đạt; bốn tầng test và test hợp đồng xanh hoàn toàn |

## 13. Nhãn bản đồ động (VK-97)
`TextOverlapRule` cảnh báo (`warning`) khi hộp `stop_*` của một `footage-clip` chạm `title_cartouche`, `compass_scale` hoặc `legend_box` của cùng lớp.

## 14. Hàng giao video (VK-105, [D-186](../../../../Docs/Decisions/D-186_vidkit-mkv-subtitle-delivery-design.md))

`DeliveryChecker` / `DeliveryChecks(extractor)`: `DL-1` container, `DL-2` track (Long có 1 SubRip track `default=1`; Short burn-in bắt buộc **0** track nhúng trong `.mkv` để tránh chữ đôi, có track nhúng sẽ `FLAG`), `DL-3` track trùng SRT giao (Long kiểm khớp; Short burn-in trả `INFO` trỏ `_CC_youtube.srt`); `DL-4`, `DL-5`, `VO-1` luôn cần người (`REVIEW`), không lời thì `INFO`. `video-build` chạy `DL-1` đến `DL-3` và thoát 1 khi `FLAG`. `DL-3` không chứng minh giọng đọc đúng.
