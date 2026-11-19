# Rà soát độc lập thiết kế & mã nguồn — EPIC-018 (D-070)

- **Ngày rà soát:** 2026-11-19
- **Người rà soát:** Agent độc lập (`0cd2d1eb-8867-42b2-a8df-e8cdc6c2056f`, `research` subagent)
- **Phạm vi:** `EPIC-018A..E` (`Theme.map_style`, `MapStyle`, `FootageLayer` inset `rect`, `DocumentHighlight` `FX-24`, `ArtilleryFlash` `FX-25`, tài liệu và khung thử `PRO006_*.jpg`)

## Phát hiện & xử lý

| Mức độ | Phát hiện | Trạng thái |
| :--- | :--- | :--- |
| Blocker | `BL-1`: `test_fx_goldens.py` thiếu ảnh vàng `FX-24.png`, `FX-25.png` | **Đã sửa** (bổ sung `FX-24`, `FX-25` vào `fx_scenes.py`, tạo `golden/fx/FX-24.png` & `FX-25.png`, ghi lý do tại `GOLDEN.md`) |
| Blocker | `BL-2`: 6 khung thử `PRO006_*.jpg` ban đầu dùng nền giả, thiếu `NaturalEarth` và font `BeVietnamPro` | **Đã sửa** (dựng lại bằng `CachedNaturalEarthSource`, `FileFontSource`, ảnh thật `VA-01`, `VA-05a`, `VA-05b`, `VA-18`, thêm khung đối chiếu `PRO006_S08_compare_fx05.jpg`, kiểm tra bằng mắt) |
| To Fix | `TF-1`: `USAGE.md`, `artillery_flash.py` và unit test dùng khóa `{"phrase": ...}` thay vì `{"say": ...}` | **Đã sửa** (đổi sang `{"say": "..."}` đồng bộ với `SpeechMomentResolver`) |
| To Fix | `TF-2`: `modules/fx.md` thiếu `rect/border/bounds` ở `FootageLayer`, `style=None` ở `MapPlate` và `classDiagram` | **Đã sửa** (cập nhật bảng §3 và sơ đồ §2) |
| To Fix | `TF-3`: `amn_fx_demo_specs.py` thiếu demo `FX-24`, `FX-25` | **Đã sửa** (thêm `_doc_highlight` và `_artillery_flash`) |
| To Fix | `TF-4`: `Docs/VOCABULARY/README.md` §4 thiếu `MapStyle`, `FX-24`, `FX-25` | **Đã sửa** (đã bổ sung) |
| To Fix | `TF-5`: `FootageLayer.kind` cần trả `LayerKind.OVERLAY` khi `rect` khác `None` và `source == ""` | **Đã sửa** (chuyển `kind` thành `@property` trong `footage_layer.py`) |
| To Fix | `TF-6`: Thiếu test cho `FootageLayer.bounds()`, `SceneFileReader` không warning với `FX-17` inset, `dim > 0` và error path ở `FX-24` | **Đã sửa** (bổ sung đầy đủ trong `test_footage_inset.py` và `test_document_highlight.py`) |
| Minor | `MN-1`: `layer_factories.py` thiếu `DocumentHighlightFactory`, `ArtilleryFlashFactory` trong `__all__` | **Đã sửa** |

## Kết luận
Sau khi khắc phục toàn bộ 2 Blocker, 6 To Fix và Minor liên quan, `unit`, `module` (`test_classes`, `test_effect_index`, `test_layer_contract`), `integration` và `check_docs.py --full` đều xanh.
