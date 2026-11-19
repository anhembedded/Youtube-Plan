# Rà soát độc lập thiết kế & mã nguồn — EPIC-016H (D-070)

- **Ngày rà soát:** 2026-11-19
- **Người rà soát:** Agent độc lập (`f7712012-cb63-4222-9f46-803bc919250f`, `research` subagent)
- **Phạm vi:** `tools/vidkit/` (`EPIC-016H`: bộ đệm nội dung tĩnh, làm mờ theo vùng, `Layer.static_spans`, `clear_cache()`)

## Phát hiện & xử lý

| Mức độ | Phát hiện | Trạng thái |
| :--- | :--- | :--- |
| Blocker | `PanelCardPainter._render_static_body` vẽ `rule` trực tiếp lên buffer gây sai alpha 63/255 và lệch thứ tự `panel -> ring -> text` khi có `pulse` | **Đã sửa** (`_rule_patch` + cache tuple `(panel_patch, item_patches, box)` giữ đúng thứ tự và 0 điểm ảnh khác biệt) |
| Blocker | `MapPlate` còn sót 4 dòng `def draw(...)` thừa ở dòng 270–273 | **Đã sửa** (xóa 4 dòng thừa) |
| Blocker | `test_cropped_panel_blur_matches_full_frame_pixel_for_pixel` dùng `ImageChops.difference(...).getbbox()` trên ảnh `alpha=255` | **Đã sửa** (đổi sang `tobytes()`) |
| To Fix | `SubtitleLayer._render` (`limit=12`) và `_word` (`limit=2`) dùng chung `self._cache` | **Đã sửa** (tách `self._word_cache`, xóa cả hai trong `clear_cache()`) |
| To Fix | `SubtitleLayer.static_spans` chưa kiểm tra cue chồng thời gian | **Đã sửa** (trả về `()` nếu có hai cue chồng nhau) |
| To Fix | `TimedLayer` chưa ủy quyền `static_spans` | **Đã sửa** (bổ sung `@property def static_spans` trong `timed_layer.py`) |
| To Fix | Thiếu test `tobytes()` cho `MapJourney`, `MiniMap(view=...)`, `SubtitleLayer(highlight=True, clear_cache)` | **Đã sửa** (bổ sung đầy đủ trong `test_epic016h_caching.py`) |

## Kết luận
Sau khi khắc phục toàn bộ 3 Blocker và 4 To Fix, `test_epic016h_caching` + `test_layer_contract` pass 10/10 và `check_docs.py --full` xanh.
