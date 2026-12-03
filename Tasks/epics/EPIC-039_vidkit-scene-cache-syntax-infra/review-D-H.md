# Rà độc lập EPIC-039 D đến H (vidkit: đệm cảnh, tên hiệu ứng, mốc lời, bộ làm méo OpenCV, chuyển cảnh `shots`)

**Người rà:** một phiên Claude mới (cùng họ mô hình với tác giả, Sonnet 5.5). Độc lập về ngữ cảnh, không độc lập về mô hình: các lỗi mù chung của họ mô hình này có thể vẫn lọt. Quyết định cuối thuộc owner.
**Đã đọc:** SPEC VK-145..155, SAD, vidkit-code-rules, D-205, các task D..H và mã được giao kèm test. **Đã chạy:** vài đoạn Python nhỏ để tái hiện lỗi (ghi ở từng mục) và `video-scenes-migrate` chỉ báo cáo trên VP-025_vi. Không chạy bộ test đầy đủ, không sửa tệp nào khác.

## Tóm tắt (đếm)
- **Chặn (blocking): 2**
- **Cần sửa (needs fixing): 10**
- **Nhỏ (minor): 9**

Kết luận ngắn: thiết kế khóa đệm (đệm theo cảnh, khóa gồm độ dài khung, `Join` và muối) đúng hướng và các phép thử khung-khớp-khung đã có. Chỗ hở nằm ở **những đầu vào được SPEC liệt kê nhưng mã không băm** (dữ liệu bản đồ, thư mục), gây khung cũ lọt vào bản cuối mà không báo. Hai lỗi đó nên chặn việc nâng VK-145 lên B và việc bật `--scene-cache` mặc định. Phần OpenCV có lỗi hình thật (viền xám) mà bộ test cố ý không đo.

---

## 1. Chặn

### B1. Dữ liệu bản đồ không nằm trong dấu vân tay: sửa tệp `.geojson` vẫn trả đoạn bản đồ cũ
- **Chỗ:** `vidkit/scene/impl/reflective_fingerprinter.py:55-56, 65-74` cùng `vidkit/fx/impl/map_plate.py:226` (`self._map_source.features(...)` đọc ở lúc vẽ), `vidkit/assets/impl/cached_natural_earth_source.py` (`_search_dirs`, `_cache_dir`), nối từ `vidkit/project/impl/video_build_cli.py:78-89` (`_map_source`).
- **Vì sao:** lớp bản đồ giữ một đối tượng nguồn (`CachedNaturalEarthSource`) và tên tập dữ liệu (chuỗi `str`), rồi mới đọc `.geojson` khi vẽ khung. `ReflectiveFingerprinter` chỉ thấy các `Path` của thư mục tìm kiếm, mà thư mục thì chỉ băm theo tên (dòng 74). Nội dung tệp địa lý không bao giờ vào khóa. SPEC VK-145 ghi rõ "dữ liệu bản đồ" là một thành phần của dấu vân tay, và dòng SPEC đang ở mức B.
- **Kịch bản hỏng:** owner sửa đường biên trong `<dự án>/country.geojson` (hoặc thay tệp trong `tools/vidkit/cache/natural_earth/`), chạy `video-build --scene-cache on`. Khóa của SC-3 không đổi, đoạn 288 khung bản đồ (531 MiB) trúng, bản cuối giữ biên cũ. Không cảnh báo. `--verify-scene-cache` có bắt được nhưng chỉ khi owner nhớ chạy nó.
- **Cách sửa gợi ý:** cho `MapSource` một cổng nhỏ trả "các tệp đã dùng" (hoặc băm tên tập dữ liệu thành đường dẫn đã giải rồi băm tệp đó), để fingerprinter băm byte của tệp đã giải được. Thêm test: đổi byte của tệp `.geojson` thì khóa đổi.

### B2. Thư mục (chuỗi PNG của `clips`, thư mục Remotion do người dùng đặt) chỉ băm theo tên
- **Chỗ:** `reflective_fingerprinter.py:65-74` (`_file_text` trả `path.as_posix()` cho thư mục); test cố định hành vi này ở `tests/unit/scene/test_reflective_fingerprinter.py:42-52`; `vidkit/project/impl/project_scene_builder.py:116-119` cho phép `clips` là thư mục có `bridge-manifest.json`.
- **Kịch bản hỏng:** owner dựng lại chuỗi PNG vào cùng thư mục `images/clip-VA-12/` (số khung và tên không đổi), rồi dựng với đệm bật. Khóa không đổi, khung cũ trúng. Thư mục do `ContentAddressedMotionCache` tạo thì tên là băm nội dung nên an toàn; thư mục người dùng tự đặt thì không.
- **Ghi chú:** tác giả đã ghi lệch này ở D-205 §3.1 và Notes của D, nhưng ghi lại không làm nó an toàn: SPEC VK-145 vẫn ghi "byte của ... clip ... Remotion" ở mức B. Hoặc băm danh sách (tên, cỡ, mtime) của thư mục và `bridge-manifest.json`, hoặc hạ VK-145 xuống một phần và khóa thư mục thành "không băm được, tắt đệm cảnh" (đúng nguyên tắc "không đoán" của D-205).

---

## 2. Cần sửa

### N1. Sau một lần `--verify-scene-cache` báo lệch, đoạn lỗi vẫn nằm trong kho
- **Chỗ:** `vidkit/render/impl/cached_scene_renderer.py:220-226` (`_compare` ném `RenderError` mà không xóa hay ghi đè khóa); thông báo ở dòng 225 chỉ bảo "build with --scene-cache off".
- **Kịch bản:** verify tìm ra khóa thiếu một đầu vào, build dừng. Lần sau owner chạy không verify (hoặc quên): `contains(key)` vẫn đúng, đoạn sai lại được đọc. Phải xóa khóa đó (hoặc ghi đè bằng khung vừa vẽ) trước khi ném lỗi, hoặc ít nhất in lệnh `--clear-scene-cache` trong `fix`.

### N2. Mô-đun `scene` làm việc với hệ tệp, trái code rules §2.4 và §2.2
- **Chỗ:** `reflective_fingerprinter.py:65-74` gọi `path.is_file()` và `path.stat()` trong `scene/impl`.
- **Vì sao:** quy tắc nói `core`, `scene`, `fx` là thuần (không vào ra tệp) và logic không được với tới hệ tệp, phải qua cổng tiêm vào. Test kiến trúc không bắt được. Cách sửa: một cổng `FileStamp` (hoặc `FileStatReader`) khai ở `scene/contracts`, bộ cài `os.stat` ở `assets` hoặc `media`, tiêm qua constructor; bản giả cho unit test (cũng bỏ được việc test phải ghi tệp thật).

### N3. SPEC VK-145 nói "giây làm tròn trước khi băm" nhưng mã băm số thực nguyên bản; và không có test nào đổi từng thành phần trên cảnh dựng thật
- **Chỗ:** `reflective_fingerprinter.py:49-50` (`struct.pack("<d", o)`, không làm tròn). Test: `tests/unit/scene/test_reflective_fingerprinter.py` chỉ dùng đối tượng `Holder`; `tests/integration/project/test_vk149_names_integration.py:25-29` kiểm `comment` qua báo cáo `video-frame`, không qua dấu vân tay.
- **Kịch bản:** lời cảnh 1 đổi nên `span.start` của cảnh 2 đổi ở chữ số thứ 16; nếu cảnh 2 giữ mốc cục bộ dưới dạng `cue.start - span.start` thì khóa đổi, cảnh 2 bị vẽ lại không cần (an toàn nhưng mất mục tiêu "đổi lời cảnh khác thì không đổi", và F-AC3 còn chưa đo trên bản dựng thật, đúng như Resume nói). Ngược lại không có test nào chứng minh "đổi `comment` thì dấu vân tay không đổi" hay "đổi từng thành phần thì đổi" như cột Test của SPEC. Cần: làm tròn giây (giá trị và đơn vị ghi cạnh hằng) và một test dựng `SequentialScene` thật từ thư mục nhỏ, so khóa trước và sau từng thay đổi.

### N4. OpenCV: thu nhỏ từ 2 lần trở lên lấy trung bình màu **trước** khi nhân alpha, làm viền xám
- **Chỗ:** `vidkit/core/impl/cv_image_warper.py:163, 167-169` (`cv2.resize(arr RGBA, INTER_AREA)` rồi mới `RGBA2mRGBA` ở dòng 172). Pillow nhân alpha trước (`image.convert("RGBa")` rồi `reduce`) ở `affine.py:87-91`.
- **Tái hiện (đã chạy):** hình vuông trắng đục `(21,21,79,79)` trên nền trong suốt đen, thu 0,5. Pixel viền, Pillow: `[255,255,255,128]`; OpenCV: `[128,128,128,128]`. Chữ trắng, thẻ và dòng nguồn trên nền trong suốt sẽ có viền xám khi thu nhỏ, và `final` luôn dùng OpenCV (SPEC VK-155, Q-054). Bộ test chỉ đo "phần ruột đục" (`test_image_warper.py:48-51`, chính test nói "the alpha edge ... is not in the interior"), nên không thấy. Sửa: `cvtColor(RGBA2mRGBA)` trước `cv2.resize`.

### N5. OpenCV: kích thước không chia hết cho hệ số thu thì mất phần dư và lệch tỉ lệ
- **Chỗ:** `cv_image_warper.py:168` dùng `shape // factor` (làm tròn xuống) rồi giả định đúng `factor` ở `Affine.scale(factor)`; `Image.reduce` của Pillow làm tròn lên và lấy trung bình khối cuối.
- **Tái hiện (đã chạy):** ảnh đục 97x65, `Affine.scale(0.33)` ra khung 40x30: hàng cuối cùng Pillow đục 255, OpenCV 0 (cột 31, hàng 21), tức mất 2 điểm ảnh nguồn ở mép phải và dưới và kéo giãn nhẹ. Đây cũng là lý do hợp lý để mốc test "third" phải nới tới 2,0 so với 0,1 của "half". Sửa: đệm ảnh lên bội số của `factor` (lặp mép hoặc alpha 0 sau khi nhân alpha) hoặc `ceil` rồi tính lại.

### N6. `infer_pack_and_registry` chỉ nhận mã `FX-07`, `FX-19` hoặc tên cũ `card`, `credit-line`; không nhận tên mới
- **Chỗ:** `vidkit/project/impl/video_scenes_migrate_cli.py:56-61` (so với `("FX-19", "credit-line")`, `("FX-07", "card")`), trong khi `reverse_scene_migrator.py` đã dùng `canonical_fx`. Tên chuẩn sau EPIC-039E là `info-card`, `source-tag`.
- **Tái hiện (đã chạy):** cảnh có `{"fx": "info-card"}` và `{"fx": "source-tag"}` cho `({}, {'pictures': {}, 'credits': {}})`, còn dùng `FX-07`, `FX-19` cho `pack.card` và `pack.credit` đúng. Hậu quả: sau khi 232 tệp tài liệu và cảnh mới viết bằng tên, lệnh chuyển luôn trả "a card needs one card and pack.card" và báo cáo 0 cảnh chuyển được. Sửa bằng `canonical_fx`, thêm test với tên.

### N7. `canonical_fx` trả giá trị không phải chuỗi nguyên trạng, nhưng nơi dùng kết quả làm khóa từ điển thì vỡ
- **Chỗ:** `vidkit/project/impl/fx_names.py:15-19` và `intent_wiring.py:103` (`per_fx.get(canonical_fx(layer.get("fx")))`).
- **Tái hiện (đã chạy):** `resolve_pack_defaults([{"layers":[{"fx":["x"]}]}], {"fx":{"micro-push":{"a":1}}})` ném `TypeError: unhashable type: 'list'` thay vì để các lần kiểm sau báo chẩn đoán có `pointer` và `fix`. Docstring ("so the usual checks still speak") không đúng ở đường này. Sửa: bọc bằng `isinstance(value, str)` trước khi tra.
- **Cùng chỗ (`intent_wiring.py:101`):** `pack.defaults.fx` có cả `"micro-push"` và `"FX-01"` thì từ điển gộp giữ khóa sau và âm thầm bỏ khóa trước (đã chạy: chỉ còn `b`, mất `a`). Cần gộp hai bảng hoặc báo lỗi trùng tên-mã.
- **Cùng nhóm, biên chữ hoa:** `canonical_fx` phân biệt hoa thường (`"Micro-Push"` không nhận), còn `scene_schema.py:233` so `name.upper()`, nên `video-describe Micro-Push` chạy nhưng tệp cảnh viết `"Micro-Push"` thì không. Chọn một quy ước và nói rõ trong USAGE.

### N8. SAD chưa ghi các cổng mới (code rules §6, bản đồ mô-đun)
- **Chỗ:** `tools/vidkit/docs/SAD.md:78-84`. Hàng `scene` không có `SceneFingerprinter`/`ReflectiveFingerprinter`; hàng `render` còn ghi "(sau) bộ nhớ đệm" và không có `SegmentStore`, `RangeFrameSource`, `CachedSceneRenderer`; hàng `core` không có `ImageWarper` và OpenCV; `media` không có `Ffv1SegmentStore`. Quy tắc §6 buộc SAD đổi trong cùng commit.

### N9. SPEC VK-151 ở mức B nhưng thiếu `pointer`
- **Chỗ:** SPEC dòng VK-151 ("neo không giải được là lỗi có `pointer` và `fix`") so với `vidkit/audio/impl/word_scene_aligner.py:123-124` (`AudioError` chỉ có `scene` và `fix`). Resume của F ghi đúng "AC2 một phần", nhưng SPEC vẫn nói B. Code rules §10.4 đòi `pointer` cho mọi chẩn đoán. Hoặc làm nốt, hoặc hạ dòng SPEC thành "một phần" như VK-150.

### N10. Lời "bớt 8%" của H dựa trên một lần đo mỗi bên
- **Chỗ:** Resume của EPIC-039H: 144,7 s so với mốc 157 s; 157 − 144,7 = 12,3 s, tức 7,8% (con số 8% khớp phép tính). Nhưng cả hai là một lần chạy trên hộp đám mây, mốc 157 s lấy từ phiên khác (EPIC-039A/D), x264 nhiều luồng không tất định như D tự ghi. Chưa có độ lệch giữa các lần chạy, nên khó nói 8% khác nhiễu. Cần ít nhất hai lần mỗi bên cùng phiên, hoặc đổi câu thành "một lần đo, chưa có độ lệch". (Phần so với 26% của S1 thì lập luận hợp lý: lớp trong suốt qua `warp` chỉ là một phần bước vẽ.)

---

## 3. Nhỏ

- **M1. fps không nguyên.** `ffv1_segment_store.py:315` truyền `-r str(composition.fps)`; với 29,97 hoặc 23,976 dấu thời gian matroska làm tròn ms. Mất hoặc lặp khung sẽ báo lỗi "fewer than N frames" chứ không im lặng, nhưng hãy thêm `-fps_mode passthrough` ở đọc và ghi, và một test ở 29,97.
- **M2. Hai bản dựng cùng lúc trên một thư mục dự án.** `.part` cùng tên theo khóa (`ffv1_segment_store.py:88`), hai người ghi chồng nhau; thêm pid vào tên `.part`. Ngoài ra `_files()` (dòng 342) có thể gặp `FileNotFoundError` khi tệp bị bên kia xóa giữa `glob` và `stat`.
- **M3. `--scene-cache-gb` âm hoặc 0.** `cached_scene_renderer.py:200` coi `max < 0` là không giới hạn; 0 xóa hết sau mỗi lần. Kiểm tại `argparse`.
- **M4. `prune` chỉ chạy khi trình mã hóa đọc cạn bộ sinh** (`cached_scene_renderer.py:200-203`, sau vòng `for`). Nếu bộ mã hóa dừng sớm (hoặc dùng `islice`), kho vượt trần. Bọc `try/finally` hoặc để `project` gọi `prune` sau `render`.
- **M5. `cached_renderer` im lặng trả `inner` khi nó không phải `RangeFrameSource`** (`scene_cache_wiring.py:78-79`). Owner bật `--scene-cache on` mà không có thông báo nào nếu người dựng khác được chọn. Nên báo một dòng `reporter.info`.
- **M6. `ReverseSceneMigrator.migrate` bắt `Exception` rộng** (`reverse_scene_migrator.py:273-274`) nên một `KeyError` trần thành lý do vô nghĩa. Đã gặp thật: chạy lệnh trên VP-025_vi cho `SC-4: the intent layer refused it: 'country'` (một `KeyError`). Trái code rules §10.4 (cần pointer và fix). Bắt đúng `VidkitError` và `KeyError` rồi dịch thành "thiếu `country` trong pack.credit".
- **M7. `NAME_CLASH` viết tay** (`models/fx_names.py:39`), test (`tests/unit/project/test_fx_names.py:20`) so với chính danh sách đó chứ không với các từ `fx` thực của sổ đăng ký. Hiện khớp (đã đối chiếu `FX_KEYS`: `null, group, adjust, effect, warp, particles`), nhưng từ mới thêm sẽ va mà test vẫn xanh. Lấy danh sách từ `FX_KEYS` các mã không phải `FX-nn`.
- **M8. `WordSceneAligner.time_of`:** (a) cụm lặp trong cảnh luôn trúng lần xuất hiện đầu, không có cách chọn lần thứ n (`word_scene_aligner.py:122`); (b) `bisect_left(..., span.start - 1e-9)` có thể rơi vào từ cuối của cảnh trước nếu có cue độ dài 0 (hai từ cùng giây); (c) cụm chỉ gồm dấu câu (`_norm` ra chuỗi rỗng) khớp với bất kỳ token dấu câu nào. Hiếm, nhưng nên có một test cho (a).
- **M9. OpenCV: bán thân biên và lượng tử.** Ảnh đục dịch phân số có điểm ảnh biên bán trong suốt với OpenCV (đã chạy: alpha 184 và 71, Pillow 255 và 0) do `BORDER_CONSTANT`; và `warpAffine` bicubic lượng tử tọa độ về 1/32 điểm ảnh, đáng đo bằng một test kiểu VK-04 (bước dưới điểm ảnh) trên bộ làm méo. H đã ghi "viền alpha chưa đo"; đây là kết quả đo sơ bộ. Cũng nên ghi trong `CvImageWarper` rằng khi thiếu `cv2` nó rơi về Pillow nhưng tên lớp vẫn là `CvImageWarper` trong muối (muối có `cv2 none` nên vẫn an toàn).

---

## 4. Đối chiếu lời trong Resume/Notes với mã (mục 4 của yêu cầu)

| Lời nói | Kiểm | Kết quả |
| :--- | :--- | :--- |
| D: lạnh 210 s, ấm 83 s, sửa một cảnh 119 s so với 157 s | 134%, 53%, 76% | Khớp với phép tính. Lời "ước 45%, đo 76%" và điểm hòa vốn "từ lần sửa thứ hai" (+53 s rồi −38 s mỗi lần) đúng số học; chỉ một mẫu mỗi mức |
| D: "không lệch khi verify" | `_compare` so sha256 từng khung, `--verify` vẽ cả 5 cảnh | Mã làm đúng việc đó. Nhưng chứng minh yếu ở chỗ B1, B2 (chỉ chứng minh khi dữ liệu không đổi giữa hai lần) |
| E AC2 bị chặn (một hệ đơn vị) | `KeySpec.unit` có, lệnh chuyển và lint chưa có | Khớp. SPEC VK-150 ghi "S (một phần)" nhất quán |
| E: `FX-nn` đổi sang tên ở 232 tệp | Không đọc từng tệp | Không kiểm; lưu ý N6 cho thấy mã còn một nơi dùng tên cũ |
| F AC2 một phần | `AudioError(scene, fix)` không có `pointer` | Khớp với Resume; SPEC thì chưa phản ánh (N9) |
| F AC3 một phần | Test chỉ ở mức giải mốc (`test_speech.py:212`), không có bản dựng thật | Khớp; lời "cảnh `react` vẫn dựng lại khi lời đổi" đúng với mã (băm cả nguồn âm) |
| G: 0 trên 5 cảnh, 269 → 269 khóa | Đã chạy `video-scenes-migrate` chỉ báo cáo trên VP-025_vi | **Khớp chính xác.** Lý do từng cảnh đúng như Resume (SC-1, 2, 5 khóa camera; SC-3 `FX-08`; SC-4 thiếu `country`, xem M6); không dùng `--write`, không có thay đổi tệp |
| H: bớt 8%, không phải 26% | 144,7/157 = 92,2% | Số học khớp (7,8%); xem N10 về nhiễu. PSNR 48,9 dB và thấp nhất 41,8 dB: không kiểm lại; lưu ý các cảnh mất hàng cuối ở N5 sẽ không hiện ở PSNR trung bình |
| H: "sai khác thu đúng một nửa dưới 0,1" | Kiểm bằng ví dụ: viền khớp tuyệt đối khi biên rơi đúng khối | Đúng ở ví dụ căn khối; sai khi biên không căn khối (N4) |

## 5. Kiểm theo thứ tự yêu cầu

1. **Hợp đồng và VK-nn có test:** VK-147, VK-148, VK-146, VK-149, VK-151, VK-153, VK-154, VK-155 đều có test có tên (`tests/module/render/test_cached_renderer.py`, `tests/integration/test_scene_cache.py`, `test_fx_names_table.py`, `test_speech.py`, `test_reverse_scene_migrator.py`, `test_pack_fx_defaults.py`, `test_image_warper.py`). VK-145 có test cho `Holder` chứ không cho cảnh thật (N3); `SceneFingerprinter.fingerprint` hợp đồng nói "SceneError" nhưng không có test hợp đồng cho mọi bộ cài. Hợp đồng `ImageWarper` có `check_samples`.
2. **Hướng phụ thuộc và trừu tượng mặc định:** các cổng đều là `abc.ABC` ở `contracts/`, bộ cài ở `impl/`, nối ở `project` (đúng §1b, §2.3). `media` nhập `render` để cài `SegmentStore` đúng D-072 và SAD dòng 68. Vi phạm duy nhất tìm được là N2 (hệ tệp trong `scene`). Hàm tự do `scene_cache_salt`, `cached_renderer` ở `project/impl` là trợ giúp không trạng thái, chấp nhận được nhưng `scene_cache_salt` đã gần "hai việc" (băm ngữ cảnh và gọi `ffmpeg -version`).
3. **Rủi ro đệm cũ:** xem B1, B2, N1, N3. Phần đã kiểm là đúng: khóa gồm `slot.frames`, đối tượng cảnh (độ dài khung con đã gồm phần `Join` đuôi, `project_scene_builder.py:~85`, nên `Join` vào cảnh k bắt được độ dài cảnh k−1 qua `fingerprint(scenes[k-1])`), `joins[k-1]`, `easing`, muối (thư viện, ffmpeg, chất lượng, tên lớp lấy mẫu, trộn, chữ, làm méo, theme, tệp phông). `.part` rồi `os.replace` nên không để lại đoạn nửa vời. Băm tập hợp và từ điển sắp theo `repr` nên chỉ gây trượt chứ không gây khung cũ khi `repr` có địa chỉ.
4. **Lời Resume so với mã:** bảng ở mục 4.
5. **OpenCV và `canonical_fx`:** quy ước nửa điểm ảnh (`inv.c + 0.5*(inv.a + inv.b - 1)`) đúng (đã đối chiếu với `affine.py:94`: Pillow dùng tâm điểm ảnh với bicubic dịch 0,5). Lỗi nằm ở N4, N5, M9. Biên của `canonical_fx` ở N7.

---

## 6. Xử lý các phát hiện (EPIC-039I, 2026-12-03)

**Giới hạn của rà soát:** ba người rà là phiên Claude mới, độc lập về ngữ cảnh, không độc lập về mô hình (cùng họ Sonnet 5.5). Bước kiểm người thật là phê duyệt của owner ở cuối epic.

### 6.1 Hai lỗi chặn của đợt rà thứ hai (đệm cảnh) — đã sửa, có test hồi quy
| Lỗi | Sửa | Test |
| :--- | :--- | :--- |
| Mã lớp vẽ không nằm trong khóa đệm: `__version__` là hằng số, sửa `draw()` vẫn trúng đoạn cũ | `source_digest` băm mọi `.py` của gói, đưa vào muối (`scene_cache_wiring.py`) | `test_regression_vk147_editing_a_layer_changes_the_digest` |
| Đoạn lưu không đọc được không bị xóa, mọi lần dựng sau lỗi lại | `_read_or_drop` xóa khóa và báo `RenderError` có `fix`; `_compare` bắt `VidkitError` | `test_regression_unreadable_segment_is_deleted_and_the_next_build_draws_it` |

### 6.2 Lỗi cần sửa của E — đã sửa, có test hồi quy
- `mixed_camera_units` sập với `units` không băm được; nay bỏ qua giá trị sai kiểu (bộ đọc tự báo lỗi `units`) và cảnh báo nêu tên camera đang ở pixel.
- `convert_cameras` cho NaN qua phép thử vòng tròn (`err > tol` sai với NaN); nay dùng `not err <= tol`.
- `video-scenes-units` sập với `picture_tones.crop` lạ hoặc ảnh không đọc được; nay giữ pixel và nói lý do.
- Test: `test_regression_unhashable_units_does_not_crash_the_lint`, `..._mixed_lint_names_the_pixel_camera`, `..._nan_key_is_kept_in_pixels`, `..._odd_crop_keeps_pixels`.

### 6.3 Các mục của nhật ký đầu (B1, B2, N1 đến N10, M1 đến M9)
Chưa đối chiếu lại từng mục trong đợt này; tác giả không ghi "đã sửa" cho mục nào chưa kiểm. Đã đọc lại mã hiện tại và thấy: bộ làm méo OpenCV nhân alpha trước khi thu nhỏ và làm tròn lên khi chia khối (N4, N5 khớp lỗi đã sửa); `canonical_fx` trả nguyên giá trị không phải chuỗi (N7 phần không băm được); lệnh `video-scenes-migrate` đã bị bỏ (D-209) nên N6, M6 hết hiệu lực. Đã thấy sửa trong mã: B1 (`MapPlate.__scene_cache_fingerprint__` băm dữ liệu bản đồ) và B2 (`LocalFileFingerprintReader` băm nội dung thư mục). Cũng đã kiểm: N1 (`_compare` xóa đoạn lệch), N3 (SPEC VK-145 không còn nói làm tròn) và N9 (SPEC VK-151 sửa cho khớp mã) xong. Đợt sau cùng (cùng ngày) đã xử lý: N2 (bộ băm chỉ qua cổng đọc tệp, không gọi hệ tệp), N8 (SAD ghi các cổng mới), M1 (đã thử ghi và đọc lại 29,97, 23,976 và 24 khung/giây: khung khớp từng byte, không phải lỗi), M2 (tên `.part` có pid), M3 (`--scene-cache-gb` phải trên 0), M4 (`prune` chạy cả khi bộ mã hóa dừng sớm), M5 (báo khi đệm được yêu cầu mà không dùng được), M7 (test so `NAME_CLASH` với sổ đăng ký). Các mục còn lại **còn mở**: N10 (nhiễu của mốc 157 s, chỉ một lần đo), M8 (cụm lặp luôn trúng lần đầu) và M9 (điểm ảnh biên bán trong suốt của OpenCV khi dịch phân số), ghi ở task I để owner quyết thứ tự.
