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

## Rà soát độc lập commit `a7704148` — 2026-11-21

**Kết quả lượt 1 — cần sửa và rà soát lại.** Có 5 lỗi chặn và 4 mục cần sửa. Phạm vi gồm ba nhóm trong `a7704148d89e423a982a14336b00e9ef7b82b669`, đối chiếu với [storyboard AMN-13 long/en §3.3](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/long/en/06_VISUAL_STORYBOARD.md#33-điều-khung-xem-trước-2026-11-21-cho-thấy-và-cách-xử-lý), hàng shot liên quan, [SPEC](../SPEC.md), [USAGE](../USAGE.md) và [thiết kế FX](../modules/fx.md). Đây là lượt đọc ở phiên Codex riêng với mã, tài liệu và ảnh trong kho. Chưa xác minh được tính độc lập về mô hình hay có xác nhận của owner cho commit này. [D-070](../../../../Docs/Decisions/D-070_vidkit-independent-review-cadence.md)

### Bằng chứng về các lượt trước

- `ae7c5e3a` thêm biên bản ở trên, có ID người rà soát và phạm vi EPIC-018A–E ngày 2026-11-19. Phạm vi gồm phiên bản đầu của bản đồ tối, clip nhỏ, FX-24 và FX-25. Các mở rộng trong `a7704148` ra đời sau biên bản này.
- `ae57fde2` là rà soát độc lập QG-7 của gói tiền sản xuất và cho kết quả REVISE. `791d87a9` ghi owner duyệt HG-2 và miễn lượt kiểm lại QG-7. Cả hai đều đứng trước khung xem trước `ce343f7c`, mục §3.3 ở `9fba8688` và thay đổi mã `a7704148`.
- Lịch sử Git cục bộ, thư mục `docs/reviews`, hồ sơ EPIC-018 và lượt bàn giao từ chat nguồn chưa cho thấy biên bản độc lập có phạm vi `a7704148` trước lượt này. Lần kiểm tra `origin/main` trước khi đẩy biên bản xác nhận đầu nhánh là `a7704148`. Phạm vi tra cứu giới hạn ở các hồ sơ thấy được trong phiên.

### Đối chiếu ba nhóm

| Nhóm | Đã kiểm chứng | Còn thiếu hoặc chưa xác nhận |
| :--- | :--- | :--- |
| Hai cột và vị trí chữ, §3.3 A/D (VK-16, VK-58, VK-69, VK-74) | 4 ảnh demo cho thấy chia ảnh trái/phải, dấu FX-24 nằm trong cột của ảnh, hai thẻ cạnh nhau, FX-22 gần tàu và dòng nguồn có thể dời xuống. Test xác nhận cách đọc các khóa cảnh, mốc của dấu và đặt dòng nguồn trong các mẫu ngắn. | Có thể mất nguồn cột phải hoặc chữ tràn mép. Demo chia cột dùng hai ảnh tàu, còn S51 cần hai trang thật, hai chữ mục tiêu, hai dòng nguồn và phụ đề. [Ảnh và cách dựng demo](../../demos/fx/gaps/README.md) |
| Bản đồ và hải đồ, §3.3 B (VK-72) | Đã xem 10 ảnh. Ba mốc của cú hạ đi đúng chiều; demo riêng có hai cung, hai đường bay, hai vùng sáng; viền vát, phát quang và độ nghiêng xuất hiện ở demo dạng tấm. Khung 4b cho thấy tên lớn hơn và trục được nâng. Chế độ `night` và `dim` đổi tông trên hải đồ giả. | S01 mất độ nghiêng khi tràn khung; S74 thiếu khác màu và hiện lần lượt. Ở 4b ký hiệu cạnh Đà Nẵng sát chữ `km` của thước; chưa đo khả năng đọc trên điện thoại khi bật phụ đề. Demo hải đồ chưa kiểm độ rõ của chú giải hoặc vùng che được duyệt trên VA-20b/VA-27. Demo cú hạ và tuyến chưa có nhãn `Schematic` như shot thật. [Ảnh và mã demo](../../demos/map_gaps) |
| Chuyển động và ánh sáng, §3.3 C (VK-81) | Đã xem 8 ảnh demo và chạy test theo mốc thời gian. Night grade hạ sáng, giảm màu và làm tông lạnh. Sonar lan và mờ dần trên nền/thẻ mà không cần camera. Demo chớp có nhãn minh họa; lưới hiển thị 59 ô, 6 ô sáng. Có chữ mờ bỏ khung, vòng FX-24 theo tọa độ khung, kính lúp trên thẻ và con trỏ FX-15. | Dòng nguồn có thể bị grade che, chớp có thể mất nhãn đúng nghĩa, FX-28 có cấu hình gây lỗi dựng và con trỏ chưa chạy ngang như S42. Vòng S33 chỉ được chứng minh trên radar giả, còn clip nguồn thiếu chấm cần khoanh theo [ghi chú preview](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/long/en/preview/README.md). [Ảnh demo](../../demos/fx/gap_frames) |

### Lỗi chặn

| Mã | Phát hiện và bằng chứng | Điều kiện kiểm lại |
| :--- | :--- | :--- |
| A-1 | **Mất hoặc gán sai nguồn của hai ảnh/trang (S51, VK-16).** `sources: ["National Archives \| RG 38", "NSA · page 207"]` cho hai dòng `National Archives` và `RG 38`. Hàm ghép rồi tách bằng `" \| "`, sau đó `zip` lấy hai mảnh đầu. Test hiện tại chỉ dùng hai dòng đơn giản. [Mã dòng nguồn](../../vidkit/project/impl/entry_source_lines.py) [Test nối khóa](../../tests/module/project/test_column_layout_keys.py) | Giữ hai nguồn dưới dạng hai giá trị đến lúc vẽ và kiểm lint. Dựng lại ca có dấu phân cách thuộc chính tên nguồn. |
| B-1 | **S01 chưa dựng được cú hạ toàn khung với kính nghiêng theo phương án C.** `fill: true` cưỡng bức tắt `tilt`; ở 1, 6 và 11 giây, ba khung chuyển động khác nhau nhưng `tilt: true` và `false` giống từng byte ở cả ba mốc, thử ở 480×270. Ảnh 1a–1c vẽ phẳng; ảnh 3 có nghiêng trên tấm nhỏ. Test đang xác nhận giới hạn này. Storyboard §2b chọn khoảng 5° và còn yêu cầu vệt quét, hạt bụi; demo chưa cho thấy hai lớp đó. [Mã MapPlate](../../vidkit/fx/impl/map_plate.py) [Test bản đồ kính](../../tests/module/fx/test_map_plate_glass.py) | Dựng đầu, giữa và cuối S01 từ cấu hình cảnh với vùng hình phủ đủ và độ nghiêng nhìn thấy, có nhãn `Schematic` và giữ ràng buộc về nhãn trận và giờ Mỹ trong storyboard. |
| C-1 | **FX-26 có thể làm mất dòng nguồn bắt buộc (S29, VK-16).** Với FX-01 có `source: "NHHC"` theo mục và theo sau là FX-26 `darken: 1` (giá trị hợp lệ), trình ghép sinh thứ tự `image`, `source_line`, `overlay`. Ở giây 2, RGB vùng chữ từ `(20–234, 20–234, 20–234)` về toàn 0 trên khung 320×180, nhưng `SourceLineRule` trả 0 lỗi. Đặt nguồn cấp cảnh tránh trường hợp này với ảnh đơn. [Thứ tự lớp](../../vidkit/project/impl/project_scene_builder.py) [NightGrade](../../vidkit/fx/impl/night_grade.py) [Kiểm tra nguồn](../../vidkit/qa/impl/source_line_rule.py) | Thử qua cấu hình cảnh với cả nguồn cấp mục và cấp cảnh. Đo ảnh đã đổi màu và chữ nguồn vẫn đọc được. |
| C-2 | **FX-25 có thể vẽ chớp chân trời mà thiếu lời báo đây là minh họa (S35, S36).** `label: null` qua factory thành chuỗi `"None"`. Kiểm tra trong hiệu ứng chỉ đòi chuỗi khác rỗng, dù mặc định và storyboard có lời báo rõ. Test kiểm chuỗi rỗng và mặc định nhưng bỏ qua `null`. [Factory](../../vidkit/project/impl/layer_factories.py) [ArtilleryFlash](../../vidkit/fx/impl/artillery_flash.py) [Test VK-81](../../tests/unit/fx/test_gap_effects.py) | Bảo toàn lời báo khi dịch hoặc đặt nhãn tùy chỉnh. Test cấu hình mặc định, `null`, nhãn sai kiểu và các khung lúc chớp lẫn giữa hai chớp. |
| C-3 | **Ví dụ FX-24 làm đỏ tầng mô-đun (VK-40).** `DocumentHighlight(None, [HighlightMark((0, 0, 100, 30))], …)` dùng hộp pixel khi bỏ camera. Quy tắc mới yêu cầu tọa độ từ 0 tới 1 và ném `VidkitError`. Tái hiện trong kiểm tra ví dụ công khai của vidkit và khi chạy doctest riêng trên các mô-đun đổi. [Ví dụ FX-24](../../vidkit/fx/impl/document_highlight.py) [Kiểm tra VK-40](../../tests/module/architecture/test_classes.py) | Ví dụ chạy đúng với hộp theo phần khung hoặc camera hợp lệ. Chạy lại bộ kiểm tra công khai và cả bốn tầng. |

### Cần sửa

| Mã | Phát hiện và bằng chứng | Điều kiện kiểm lại |
| :--- | :--- | :--- |
| A-2 | **Chữ và nét trang trí vẫn có thể tràn vùng quy định.** Ở 1920×1080 với font test, nguồn dài `National Archives and Records Administration · Record Group 38 · Deck Log Collection · August 1964 · National Archives Catalog` đặt ở `left` có biên đo x = −448 đến 1408 px (cột kết thúc tại 960 px). FX-22 tên `A`, `align: "center"`, `at: [0, 0.4]` có nét ngang bắt đầu x = 190 px, ngoài lề an toàn x ≈ 213 px. Dòng nguồn ngừng co ở 60% cỡ ban đầu; FX-22 tính lề từ độ rộng chữ mà bỏ bề rộng nét ngang. [SourceLineLayer](../../vidkit/fx/impl/source_line_layer.py) [ObjectCaption](../../vidkit/fx/impl/object_caption.py) | Dùng nguồn dài và tên ngắn ở hai mép. Kiểm cả chữ lẫn nét ở khung 16:9 và bản thu nhỏ. |
| B-2 | **Hai vùng S74 cùng màu, cùng xuất hiện.** `norm_zones` chỉ giữ tọa độ, bán kính và nhãn; thử thêm `colour` và `start` thì hai khóa bị bỏ. Khi vẽ, mọi vùng dùng cùng màu và cùng độ hiện của bản đồ. Demo `2_two_arcs_flights_zones.jpg` thể hiện hai vùng đồng màu ở một mốc. S74 yêu cầu vàng đất và xanh thép bật lần lượt. [Mã vùng sáng](../../vidkit/fx/impl/map_tracks.py) [Mã MapPlate](../../vidkit/fx/impl/map_plate.py) | Khung trước, giữa và sau hai cue cho thấy từng vùng đúng màu và đúng nhãn S74. |
| C-4 | **Con trỏ FX-15 chưa đáp ứng hướng của S42.** `cursor` hoạt động trên lớp `Timeline` dọc, cùng x và thay đổi y. Factory đi thẳng sang `RulerTimeline` khi chọn `style: "ruler"`, bỏ qua `cursor`. Ảnh demo và test đều kiểm đường dọc; bảng shot yêu cầu trái sang phải. [Timeline](../../vidkit/fx/impl/timeline.py) [Factory FX-15](../../vidkit/project/impl/layer_factories.py) [Demo FX-15](../../demos/fx/gap_frames/FX-15_timeline-cursor.png) | Đo ba mốc x tăng dần và thứ tự sáng của ba mốc S42 qua cấu hình cảnh. |
| C-5 | **FX-28 nhận cấu hình rồi lỗi khi dựng.** Hai mục cảnh `{"fx":"FX-28","grow":0}` và `{"fx":"FX-28","gap":1.2}` dựng ở giây 2 lần lượt ném `ZeroDivisionError` và `ValueError` từ hộp đảo chiều. Cấu hình 59/6 mặc định vẫn đạt. [CellGrid](../../vidkit/fx/impl/cell_grid.py) [Factory FX-28](../../vidkit/project/impl/gap_factories.py) | Từ chối đầu vào ngoài miền ở bước đọc/dựng cảnh, kèm lỗi có tên cảnh. Thử `grow=0` theo nghĩa được tài liệu quy định và `gap>=1`. |

### Tài liệu, kết quả kiểm thử và giới hạn

- **Nhỏ.** [Danh mục FX §4](../fx/README.md#4-bản-đồ-fx-08-cú-hạ-nhiều-tuyến-vùng-sáng-kính-chiến-thuật-chữ-đọc-được-trên-điện-thoại-tông-ảnh-hải-đồ-2026-11-21-epic-018h) gán phần bản đồ cho EPIC-018H, trong khi [task EPIC-018H](../../../../Tasks/epics/EPIC-018_war-documentary-vidkit-effects/incomplete/EPIC-018H_text-card-opacity-and-emphasis.md) có phạm vi độ mờ và nhấn chữ của Short. Cần gắn đúng nguồn yêu cầu trước khi dùng nhãn task làm bằng chứng hoàn thành.
- Trên Windows, Python 3.12.10, Pillow 13.0.0 (thiếu RAQM) và ffmpeg 9.0.2, `python tools/vidkit/run_tests.py` chạy 282 test đơn vị đạt, rồi dừng sau 585 test mô-đun (1 lỗi VK-40). Đã chạy riêng 43 test tích hợp đạt và 104 test tập trung cho ba nhóm đạt. Bộ test tập trung bao gồm kiểm thử khóa cảnh, hiệu ứng, bố cục và hồi quy dòng nguồn trên trang. Các ca tái hiện ở trên thử thêm dữ liệu và tổ hợp lớp ngoài bộ 104 test.
- Chạy riêng 44 test hồi quy, có 17 sai khác ảnh vàng. Cùng 17 phép so này đã sai ở commit cha `9fba8688` khi chạy với cùng môi trường và phông trong kho. Ba ảnh vàng mới FX-26/27/28 đạt trên máy này. [Ghi chú môi trường ảnh vàng](../../tests/regression/golden/GOLDEN.md)
- Liên kết và bảng của mục này đạt. Kiểm tra tài liệu toàn kho (`python .github/scripts/check_docs.py --skip-tests`) báo 5 tham chiếu tới `.agents/HANDOVER.md` đang thiếu trong thư mục làm việc khi kiểm. Tệp đó vẫn có tại commit được rà soát.
- Ảnh demo là các khung rời, phần lớn lấy từ lớp riêng ở một thời điểm. Tại commit này chưa có dự án dựng long/en với `scenes.json`, giọng và phụ đề thật. Chưa xác nhận khung điện thoại, đường bay và các lớp chạy cùng nhau, nhịp đồng bộ giọng, hay bản cắt để owner nghiệm thu. Các phát hiện trên vẫn mở để sửa và kiểm lại.
