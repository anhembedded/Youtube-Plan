# vidkit — Thiết kế walking skeleton (M0)

**Trạng thái:** v0.4: v0.3 đã qua hai lượt rà soát độc lập (§10, không có lượt ba); v0.4 thêm §4b theo D-072 (lớp trừu tượng mặc định, bố cục thư mục, 400 dòng), chưa rà soát lại phần này. **Quyết định:** [D-071](../../../Docs/Decisions/D-071_vidkit-walking-skeleton-first.md). **Task:** EPIC-009X. **Đặc tả:** [SPEC](SPEC.md). **Kiến trúc:** [SAD](SAD.md). **Quy tắc mã:** [vidkit-code-rules](../../../.agents/rules/vidkit-code-rules.md).

## At a glance
- **Vấn đề:** thiết kế mười mô-đun trên giấy có thể sai ở chỗ giao nhau (cổng, kiểu dùng chung, cách đẩy khung vào ffmpeg) mà chỉ lộ ra khi chạy.
- **Mục tiêu:** một lát cắt mỏng nhất chạy xuyên cả mười mô-đun: một lệnh dựng clip 2 giây từ một ảnh, ra `.mp4`, manifest và kết quả kiểm; có test ở cả bốn tầng.
- **Không làm:** cảnh thứ hai, chuyển cảnh, phụ đề, giọng, tiếng động, bản đồ, dựng song song, hiệu ứng khác ngoài `micro-push`, tệp hồ sơ JSON, chuyển video 07 (xem §8).
- **Giới hạn:** chỉ Pillow và ffmpeg (D-067); Python chuẩn cho test (`unittest`); chạy được trên Linux ở môi trường dựng, Windows do owner kiểm.
- **Xong khi:** các điều kiện đo được ở §6 đều đạt.
- **Chờ:** rà soát độc lập (D-070), rồi EPIC-009Y dựng.
- **Tiếp theo:** EPIC-009Y.

## 1. Kịch bản của lát cắt
Lệnh, chạy từ thư mục `tools/vidkit/` (gói nằm ở `tools/vidkit/vidkit/`, có `__main__.py`): `python -m vidkit build --image <ảnh> --caption "<chữ>" --source "<dòng nguồn>" --out <thư mục>`. Không có tệp cảnh hay hồ sơ JSON (VK-39 để sau); tham số đi thẳng từ dòng lệnh vào `niche`.

Clip dựng ra: 1080 × 1920, 30 fps, 2,0 giây (60 khung), một cảnh, gồm các lớp xếp từ dưới lên:

| Z | Lớp | Nội dung | Yêu cầu |
| :--- | :--- | :--- | :--- |
| 1 | Ảnh | Ảnh vừa khung kiểu "chứa trọn" (contain), canh giữa; khoảng đệm quanh ảnh mang màu nền của ảnh; đẩy chậm `micro-push`: tỉ lệ phóng tăng 0,03 mỗi giây (dưới trần 0,04 mỗi giây của CH-15, hiểu dz là tỉ lệ phóng mỗi giây), tức 1,00 đến 1,06 sau 2 giây; tiêu điểm là tâm ảnh, quy tắc `FOCUS_Y` của CH-15 chưa áp dụng | VK-04, VK-07, `micro-push` |
| 2 | Dòng nguồn | Chữ nhỏ cố định ở trên cùng; nội dung bằng trường `source` của lớp ảnh | VK-16 |
| 3 | Chữ | Một dòng chữ có viền ở vị trí tiêu đề (`TITLE_CY` = 400 trong `render_lib.py`), tránh dải phụ đề để không vi phạm lint VK-08 về sau; hiện dần trong 0,3 giây | VK-05 |

Âm thanh: một track im lặng 2,0 giây. Đầu ra: `<out>/skeleton.mp4`, `<out>/vidkit-manifest.json`, và một dòng kết quả kiểm in ra màn hình.

Mọi con số ở bảng (dz, 0,3 giây) là giá trị ví dụ cho lát cắt; các task mô-đun (B đến K) chốt giá trị chính thức.

## 2. Kiểu dùng chung tối thiểu
Chỉ những gì lát cắt cần. EPIC-009A sẽ mở rộng và chốt chính thức sau khi skeleton chạy (tên và trường có thể đổi).

| Kiểu | Gồm | Quy ước |
| :--- | :--- | :--- |
| `Frame` | ảnh RGBA của Pillow, 1080 × 1920 | Alpha thẳng (không nhân trước), sRGB 8 bit, gốc ở góc trên trái, y hướng xuống |
| `Composition` | rộng, cao, fps, số giây | Khung `i` ứng với `t = i / fps`; số khung của cảnh bằng làm tròn của `giây × fps` |
| `Affine` | sáu hệ số số thực, chỉ dịch và co giãn | Không làm tròn giữa các khung (VK-04) |
| `Picture` | ảnh RGBA và màu nền (RGB) | Do cổng `ImageSource` trả về; khai báo ở `core` để `assets` tạo ra được mà không nhập `niche`; không mang chuỗi nguồn (chuỗi nguồn do `niche` gắn vào lớp ảnh từ tham số `--source`) |
| `Theme` | bảng màu, tên font, vùng an toàn | Kiểu giá trị thuần khai báo ở `core`; `niche` chuyển `NicheProfile` thành `Theme` |
| `Ctx` | `Theme` và các cổng khai báo ở `core` (`FontSource`, `Reporter`) | Nằm ở `core` và `core` tự dựng được; do `project` tạo từ hồ sơ ngách (đã chuyển thành `Theme`) cộng các cổng đã tiêm; cổng của mô-đun khác (`Encoder`, `ImageSource`, `MediaProbe`) đi qua hàm khởi tạo, không qua `Ctx`; bất biến sau khi tạo (VK-44) |
| `VidkitError` | thông điệp, tệp, cảnh, giây, cách sửa | Gốc của mọi lỗi (VK-42) |

## 3. Từng mô-đun: phần thật và phần giả
"Thật" là mã chạy trong lát cắt và có test; "giả" là điều lát cắt không cần, để task nâng cấp làm.

| Mô-đun | Thật trong skeleton | Giả hoặc chưa làm | Nâng cấp ở |
| :--- | :--- | :--- | :--- |
| `core` | `Affine` (dịch, co giãn, tự lấy trung bình khối khi thu nhỏ từ 2 lần trở lên), ghép lớp RGBA không để lỗ, chữ vẽ trên lớp trong suốt, cổng `FontSource` và `Reporter` | Camera nhiều khóa, lò xo, xoay, vùng an toàn đầy đủ | EPIC-009B |
| `scene` | `Composition`; giao diện `Layer` chỉ với `kind` (`image`, `text` hoặc `source_line`), `span` (khoảng thời gian), `source` (chuỗi nguồn của lớp ảnh), `text` (chuỗi của lớp dòng nguồn) và `draw(canvas, t, ctx)`; `Scene.frame(t, ctx)` | `bounds`, `moving`, `min_luma`, sổ đăng ký hiệu ứng, `Sequence`, `Transition`, `FnLayer`, mốc theo phụ đề | EPIC-009C |
| `fx` | `micro-push` (đẩy chậm), lớp ảnh, lớp chữ, lớp dòng nguồn | `pan-and-tilt-reveal` đến `two-layer-card`, chuyển cảnh | EPIC-009D |
| `assets` | Tìm font Be Vietnam Pro từ thư mục repo (VK-18); nạp ảnh, đo màu nền ảnh (tạm: trung bình bốn góc), từ chối tệp trên 50 MiB (VK-19) | Bản đồ, sổ `VA-nn`, `SFX-nn`, `BGM-nn` | EPIC-009F |
| `audio` | Tạo track im lặng 2,0 giây (tệp WAV, thư viện chuẩn `wave`; chưa dùng `media`, nên mũi tên `audio` đến `media` của SAD chưa được chạy thử) | Cắt nghỉ, trộn, chuẩn hóa, phụ đề | EPIC-009G |
| `media` | Bộ mã hóa ffmpeg nhận chuỗi khung và tệp âm thanh, ghi `.mp4`; đo thông tin tệp bằng ffprobe; tìm ffmpeg, đường dẫn đa hệ điều hành | Đo âm lượng, cắt, nối, trích khung | EPIC-009E |
| `render` | Dựng khung `i` của một cảnh; làm phẳng RGBA thành RGB rồi đưa cho cổng `Encoder` (như `convert('RGB')` của `render_lib.encode`); dựng cảnh ra tệp, tuần tự | Dựng song song, mức nháp, bộ nhớ đệm | EPIC-009H |
| `qa` | Lint (VK-16): mọi lớp có `kind` là `image` phải có `source` không rỗng và một lớp `source_line` cùng chuỗi (`text` bằng `source`) với `span` bao trọn `span` của nó, nếu không thì báo lỗi kèm cảnh (lớp ảnh có `source` rỗng cũng bị báo); kiểm sự thật của tệp: khổ, fps, thời lượng | Đứng yên, chồng chữ, khung đen, tờ ghép, các dòng `VI-1`, `VI-2`... | EPIC-009I |
| `niche` | `NicheProfile` (màu, tên font, vùng an toàn) cùng phép chuyển thành `Theme`; một tình huống mẫu "hiện vật đơn" nhận `Picture` qua `ImageSource` và chuỗi nguồn từ tham số, trả về `Scene` | Bốn tình huống còn lại, hồ sơ AMN-8 đầy đủ, hai ngôn ngữ | EPIC-009J |
| `project` | Gốc ghép nối: nhập lớp cụ thể và tiêm vào cổng; lệnh `build`; manifest tối thiểu (số phiên bản giản đồ, thời điểm, SHA-256 12 ký tự của byte tệp `.mp4`, thời lượng; băm `.mp4` không dùng để kiểm tất định vì bộ mã hóa có thể cho byte khác giữa các lần chạy) | Sáu bước D-056, kiểm bản cũ | EPIC-009K |

## 4. Cổng được nối trong lát cắt
Mỗi cổng do mô-đun cần nó khai báo (quy tắc mã §2). `project` là nơi duy nhất nhập lớp cụ thể.

| Cổng | Khai báo ở | Bên dùng | Lớp cụ thể | Lớp giả cho test |
| :--- | :--- | :--- | :--- | :--- |
| `FontSource` | `core` | chữ (`core`) | `assets`: tìm font từ thư mục repo | font trong bộ nhớ |
| `ImageSource` | `niche` | tình huống "hiện vật đơn" | `assets`: nạp ảnh, đo màu nền | ảnh tổng hợp |
| `Encoder` | `render` | dựng cảnh ra tệp | `media`: ffmpeg | bộ thu khung trong bộ nhớ |
| `MediaProbe` | `qa` | kiểm sự thật của tệp | `media`: ffprobe | số liệu cố định |
| `Reporter` | `core` (cổng dùng chung, theo quy tắc mã §2.1) | `render`, `qa`, `project` | `project`: in ra màn hình | bộ thu thông điệp |
| `Clock` | `project` | manifest | thời gian hệ thống | giờ cố định (chỉ để test manifest có giờ cố định; không phải cổng giữa các mô-đun) |

Track im lặng không cần cổng: `audio` ghi một tệp WAV, `project` đưa đường dẫn tệp cho `Encoder`, nên `render` không phải nhập `audio`.

Quy tắc nhập (test kiểm ở §5): cạnh được phép là các mũi tên của SAD §4, cộng hai cạnh ngầm mà SAD §4 sẽ ghi thêm trong cùng commit: mọi mô-đun được nhập `core` (kiểu, lỗi, cổng dùng chung) và `niche` được nhập `scene` (nó dựng `Scene`). Từ mô-đun được nhập chỉ lấy kiểu và cổng (quy tắc mã §2.3); chỉ `project` và test được nhập `media`, `assets` và `audio` (các lớp cụ thể). Test dùng đúng tập cạnh này, không dùng bao đóng bắc cầu.

## 4b. Lớp trừu tượng và bố cục (D-072)
Mỗi mô-đun có `contracts/` (lớp trừu tượng), `models/` (kiểu giá trị, lỗi), `impl/` (cài đặt); gốc mô-đun chỉ có `__init__.py`; mỗi tệp tối đa 400 dòng. Cổng là lớp trừu tượng `abc.ABC`, không còn `Protocol`. Lớp trừu tượng và cài đặt trong lát cắt:

| Mô-đun | Lớp trừu tượng (`contracts/`) | Cài đặt (`impl/`) | Kiểu giá trị và lỗi (`models/`) |
| :--- | :--- | :--- | :--- |
| `core` | `Transform`, `Canvas`, `TextRenderer`, `FontSource`, `Reporter` | `Affine`, `PillowCanvas`, `PillowTextRenderer` | `Composition`, `Picture`, `Theme`, `MediaFacts`, `Ctx`, `VidkitError` |
| `scene` | `Layer`, `Scene` | `LayeredScene` | không có |
| `fx` | `Motion` | `MicroPush`, `ImageLayer`, `TextLayer`, `SourceLineLayer` | không có |
| `assets` | không khai báo cổng riêng | `FileFontSource` (cài `FontSource`), `ImageStore` (cài `ImageSource` của `niche`) | `AssetError` và các lỗi con |
| `audio` | `TrackWriter` | `WaveTrackWriter` | không có |
| `media` | không khai báo cổng riêng | `FfmpegEncoder` (cài `Encoder`), `FfprobeProbe` (cài `MediaProbe`) | `MediaError` |
| `render` | `Encoder`, `SceneRenderer` | `FrameSceneRenderer` | không có |
| `qa` | `MediaProbe`, `LintRule`, `Linter` | `SourceLineRule`, `RuleLinter`, `FactsChecker` | `Finding`, `LintFailed` |
| `niche` | `ImageSource`, `UseCase` | `SingleObjectUseCase` | `NicheProfile`, `SingleObjectRequest` |
| `project` | `Clock`, `ManifestWriter`, `ClipBuilder` | `SystemClock`, `ConsoleReporter` (tệp riêng), `JsonManifestWriter`, `StandardClipBuilder` | `BuildRequest`, `Dependencies` |

Hai ca test mới ở tầng module (kiến trúc): `test_every_behaviour_class_is_abstract_with_implementation_and_exceptions_listed` (VK-49) và `test_layout_one_level_per_directory_and_400_lines` (VK-50). Các lớp trừu tượng nêu ở bảng thay các mục "cổng" ở §4; các mục §4 giữ nguyên vai trò, chỉ đổi dạng thành lớp trừu tượng. Vì cổng là lớp trừu tượng, `assets` nhập `niche` và `media` nhập `render`, `qa` để cài chúng (SAD §4 đã đổi chiều mũi tên). Khi dựng, `Theme` bỏ trường tên font (`FileFontSource` nhận họ font từ `NicheProfile`), `Ctx` thêm `TextRenderer`, `Layer.text` là chuỗi lớp hiển thị (rỗng với lớp ảnh).

## 4c. Thay đổi so với thiết kế khi dựng (EPIC-009Y)
Điều thiết kế chưa nêu hoặc nêu khác, đã sửa trong mã và ghi ở đây: `Rect` và `ease` bỏ khỏi skeleton (chưa có nơi dùng, để EPIC-009B); `Composition` từ chối kích thước lẻ hay không dương (lỗi có cách sửa); `Affine.warp` lấy trung bình khối trước khi thu nhỏ từ 2 lần (ảnh lớn hơn khung nhiều không bị nhấp nháy); `ImageStore` biến mọi lỗi đọc ảnh thành `AssetError` nêu tên tệp; `Finding` có trường `file`; bộ mã hóa dọn tệp dở khi nguồn khung lỗi; `ffprobe` lỗi dữ liệu thành `MediaError`; thư mục đầu ra có thêm `silence.wav` ngoài `skeleton.mp4` và manifest; chữ rộng hơn khung bị cắt mà chưa cảnh báo (VK-08 để EPIC-009I).
Ảnh vàng so từng byte trên cùng một máy (không dung sai), dựng từ chính `SingleObjectUseCase` mà lệnh `build` dùng, và test có kiểm khả năng phát hiện: bỏ chữ, bỏ dòng nguồn hoặc bỏ đẩy chậm đều làm khung khác. Khi rà soát vòng hai: `build` thất bại (mã thoát 1) khi tệp không khớp khung (`CheckFailed`); `Composition` từ chối độ dài dưới một khung; thư mục đầu ra chỉ được tạo sau khi ảnh đọc được; bộ mã hóa trả lỗi gốc của nguồn khung và không để tệp dở. Giới hạn đã biết: `Affine.warp` chọn cỡ khối từ căn bậc hai của định thức nên bản đồ bị kéo méo mạnh chỉ lọc gần đúng và độ nét đổi bậc khi tỉ lệ qua 1/2, 1/3 (EPIC-009B). Kiểm doctest (VK-40) hiện kiểm có ví dụ `>>>` ở mọi tên công khai và mọi ví dụ chạy được; chưa phân biệt ví dụ mô tả hành vi với ví dụ chỉ in tên thuộc tính, và nhiều ví dụ của lớp trừu tượng chỉ in `__abstractmethods__`. Phông chữ của `assets` nằm ở `Docs/Resources/Fonts` của repo, nên chép riêng `tools/vidkit/` ra ngoài repo thì các ví dụ của `assets` sẽ không chạy (VK-18 theo thiết kế).

### Kết quả chạy trên Windows của owner (Python 3.12) và sửa
Owner chạy `run_tests.py` và `build` trên Windows: unit 10 ca và module 39 ca xanh; integration lỗi vì máy chỉ có `ffmpeg` mà không có `ffprobe` trên PATH (render đủ 60 khung, rồi dừng ở bước đo tệp); kèm cảnh báo `ResourceWarning` (pipe stderr của ffmpeg chưa đóng). Đã sửa: thêm `FfmpegInfoProbe` (đọc `ffmpeg -i`) và `FallbackProbe` (thử `ffprobe`, chỉ khi thiếu công cụ mới dùng `ffmpeg -i`), lỗi `ToolNotFound`; bộ mã hóa đóng pipe stderr; trên Linux đã thử với PATH chỉ có `ffmpeg` và bật `-W error::ResourceWarning`: `build` chạy đúng. Owner chạy lại trên Windows sau khi sửa (Python 3.12): unit 10, module 42, integration 5, regression 3 đều xanh; `build` trên Windows in `check: OK, the file matches the composition` và ghi `out\skeleton.mp4`. VK-34 có bằng chứng ở cả bốn tầng cho skeleton. Quyết định ở D-073.

## 5. Kế hoạch test của lát cắt
Bốn thư mục trong `tools/vidkit/tests/` (quy tắc mã §3). Tên ca kiểm là tên dự kiến.

| Tầng | Ca kiểm | Đối tượng giả cần | Yêu cầu |
| :--- | :--- | :--- | :--- |
| Unit | `test_affine_translate_keeps_float_position` (không làm tròn giữa các khung) | không | VK-04 |
| Unit | `test_core_text_alpha_leaves_no_hole` (chữ có độ trong suốt ghép lên nền đục, alpha còn 255 mọi nơi) | `FontSource` giả trả về font mặc định của Pillow | VK-05 |
| Unit | `test_composition_frame_count_and_time` (60 khung, `t = i / fps`) | không | VK-03 |
| Unit | `test_vidkit_error_carries_context` (tệp, cảnh, giây, cách sửa) | không | VK-42 |
| Module `assets` | `test_missing_font_error_names_searched_paths` | thư mục tạm | VK-18, VK-42 |
| Module `scene` | `test_scene_frame_is_pure_function_of_t` (gọi `frame` theo hai thứ tự, cùng byte; khung riêng bằng khung trong chuỗi) | lớp giả | VK-01 |
| Module `scene` | `test_layer_contract_for_every_layer_kind` (bộ test hợp đồng của `Layer` chạy trên lớp ảnh, chữ và dòng nguồn: `span` hợp lệ, `draw` không đổi trạng thái chung, `kind` khớp trường bắt buộc) | không | VK-47 (một phần) |
| Module `fx` | `test_push_scale_grows_linearly_with_time` (tỉ lệ phóng 1,00 đến 1,06 theo `t`, không làm tròn) | ảnh tổng hợp | `micro-push`, VK-04 |
| Module `fx` | `test_composition_change_reaches_every_real_layer` (đổi khổ thành 540 × 960, các lớp ảnh, chữ và dòng nguồn thật đều theo) | ảnh và font giả | VK-03 |
| Module `fx` | `test_image_padding_uses_backdrop_colour` (khoảng đệm bằng màu nền của `Picture`) | `Picture` giả | VK-07 |
| Module `render` | `test_two_renders_give_identical_frames` (băm từng khung; chỉ kiểm tất định trên cùng một máy, chưa phải bằng chứng VK-12 giữa Windows và Linux) | `Scene` giả và `Encoder` giả ghi lại khung | VK-12 (một phần) |
| Module `assets` | `test_font_found_from_other_working_directory` | không | VK-18 |
| Module `assets` | `test_image_backdrop_colour_measured` (bốn góc của ảnh tổng hợp) | ảnh tổng hợp | VK-07 |
| Module `assets` | `test_image_over_50mib_rejected_with_file_in_error` (tệp tổng hợp lớn hơn 50 MiB; lỗi nêu tên tệp) | thư mục tạm | VK-19, VK-42 |
| Module `qa` | `test_lint_flags_image_without_matching_source_line` (thiếu dòng nguồn, khác chuỗi, `span` không bao trọn, hoặc lớp ảnh có `source` rỗng; lỗi nêu cảnh và giây) | cảnh giả | VK-16, VK-42 |
| Module `qa` | `test_file_facts_check_flags_wrong_size_fps_duration` | `MediaProbe` giả với số cố định | VK-03 |
| Module `audio` | `test_silent_track_has_requested_duration` | không | chuẩn bị cho VK-21 đến VK-25 (chưa có yêu cầu mức B ở M0) |
| Module `project` | `test_manifest_content_with_fixed_clock` (số phiên bản giản đồ, thời điểm, thời lượng, SHA-256 12 ký tự đúng khuôn) và `test_build_prints_one_check_line` | `Clock`, `Reporter`, `Encoder` giả | VK-31 (một phần) |
| Module (kiến trúc) | `test_import_direction_has_no_cycle_or_backward_edge`, `test_concrete_adapters_imported_only_by_project` và `test_no_module_level_mutable_state` (đọc mã nguồn, không cần ffmpeg) | không | VK-43, VK-44 |
| Module (kiến trúc) | `test_public_api_has_docstring_with_runnable_example` (quét lớp và hàm công khai; mỗi docstring có ví dụ `>>>` và chạy được bằng `doctest` của thư viện chuẩn) | không | VK-40 |
| Integration | `test_build_command_produces_expected_clip` (chạy `build` thật qua gốc ghép nối: `ffprobe` cho 1080 × 1920, 30 fps, 2,0 giây sai không quá một khung, một luồng hình và một luồng tiếng; manifest đúng nội dung) | ảnh tổng hợp; ffmpeg thật | VK-03, VK-31 (một phần) |
| Regression | `test_regression_translucent_text_leaves_no_hole` (chữ có độ trong suốt một phần làm lỗ đục nền ở video 07 `dong-son-short-sword-2026`, mốc thời gian "2,000+", D-067 §1; đầu vào khác ca unit) | font giả | VK-05, VK-48 |
| Regression | `test_regression_font_found_from_other_working_directory` (dựng trên Windows của owner không thấy Be Vietnam Pro, SPEC VK-18) | không | VK-18, VK-48 |
| Regression | `test_regression_golden_mid_and_last_frame` (khung 45 và khung 59 so với ảnh vàng; đây là "đầu ra cũ không đổi", không phải một lỗi đã sửa; không dùng khung 0 vì lúc đó chữ còn trong suốt và tỉ lệ phóng là 1,00 nên khung chỉ là ảnh đệm) | ảnh tổng hợp | VK-29 |

Ảnh vàng đặt ở `tests/regression/golden/`; lúc dựng skeleton tạo ảnh vàng đầu tiên và ghi lý do trong `GOLDEN.md` (VK-29). Dung sai chưa đặt: skeleton so từng byte trên cùng một hệ điều hành; độ lệch giữa Windows và Linux chưa đo (để EPIC-009Z và EPIC-009R). Các test kiến trúc nằm ở tầng module vì đọc mã nguồn nhưng không cần ffmpeg; tầng integration chỉ có ca dựng thật bằng ffmpeg. Thiếu ffmpeg thì ca integration phải fail, không bỏ qua (quy tắc mã §3 mục 7).

## 6. "Skeleton xong" bằng số đo
EPIC-009Y chỉ đóng khi tất cả cùng đúng, mỗi điều có bằng chứng:
1. Lệnh `build` trả mã 0 và tạo `skeleton.mp4` cùng `vidkit-manifest.json`.
2. `ffprobe`: 1080 × 1920, 30 fps, 2,0 giây sai không quá 1/30 giây, một luồng hình và một luồng tiếng.
3. Bốn lệnh `python -m unittest discover` (một cho mỗi thư mục tầng) đều xanh; số ca kiểm mỗi tầng được ghi.
4. Các test kiến trúc (§5: hướng phụ thuộc, lớp cụ thể chỉ nhập ở `project`, không trạng thái cấp mô-đun) xanh; test docstring cùng ví dụ chạy được xanh.
5. Dựng hai lần cho cùng băm khung (tất định trên cùng máy).
6. `check_docs.py` qua và guard chạy bốn tầng (EPIC-009Y làm phần chạy test trong guard; khung test đầy đủ ở EPIC-009M). Thiếu ffmpeg thì tầng integration fail, trừ khi đặt `VIDKIT_SKIP_MEDIA=1` và khi đó guard in ra là chưa chạy.
7. Số đo được ghi ở Notes của EPIC-009Y: thời gian dựng clip, kích thước tệp, thời gian chạy từng tầng test.
8. Không thêm gói ngoài Pillow và ffmpeg.

**Chưa kiểm Windows.** Môi trường dựng là Linux; chạy trên máy Windows của owner là việc của owner ở EPIC-009Z, và trạng thái ghi là "chưa kiểm" cho tới khi có kết quả (VK-34).

## 7. Điều skeleton phải trả lời bằng chạy thật
Các câu hỏi thiết kế còn mở, được trả lời bằng số đo hoặc kết quả chạy rồi ghi ở EPIC-009Z (và `D-nnn` nếu chọn giữa hai phương án):
| Câu hỏi | Phương án | Cách trả lời |
| :--- | :--- | :--- |
| Đẩy khung vào ffmpeg qua ống hay tệp tạm (câu hỏi mở của SAD §0 và D-068 mục 4; đã trả lời: ống, D-073) | Mã hiện nay (`render_lib.encode`) đã đẩy `rawvideo` qua ống; vấn đề là giữ cách đó sau cổng `Encoder` | Skeleton cài đặt `Encoder` bằng ống; ghi thời gian dựng 60 khung; nếu ống lỗi trên Windows thì đổi |
| Ranh giới `core` và `scene` | Ghép lớp ở `core` còn `Layer` ở `scene`, hay gộp | Đọc xem `fx` có phải nhập thứ không nên nhập |
| Màu nền của ảnh | Trung bình bốn góc, hay trung vị viền, hay khai báo tay | Thử trên ảnh của video 07 và ảnh tổng hợp; so với màu owner đã chọn cho video 07 (`SW.bg` = 143, 140, 142 trong `.agents/skills/produce-video/examples/amn8-07/segments.py`) |
| Quy ước alpha khi ghép lớp | Alpha thẳng hay nhân trước | Test chữ không lỗ (VK-05) và khung vàng |
| Tốc độ phép biến đổi affine của Pillow cho 60 khung | Pillow thuần hay chia nhỏ | Đo thời gian dựng clip |
| Hình dạng cổng `Encoder` (mở, ghi từng khung RGB, đóng, lỗi ffmpeg dịch thành `VidkitError`) và ai cấp nền đục để `convert('RGB')` an toàn | `render` làm phẳng lên màu nền khung, hay lớp ảnh luôn phủ đục | Chốt khi dựng EPIC-009Y; ghi ở EPIC-009Z |
| Phiên bản Python tối thiểu | Bản thấp nhất mã chạy được | Kiểm khi dựng; ghi vào siêu dữ liệu gói |

## 8. Ngoài phạm vi skeleton
Cảnh thứ hai và cảnh lồng cảnh, chuyển cảnh, phụ đề và giọng đọc, tiếng động và nhạc nền, bản đồ, `pan-and-tilt-reveal` đến `two-layer-card`, dựng song song, mức nháp, bộ nhớ đệm, tệp hồ sơ JSON, bốn tình huống mẫu khác, bốn dòng kiểm video của `qa`, và chuyển video 07 (EPIC-009R). Mỗi thứ thuộc task ở bảng §3; skeleton không làm sẵn.

## 9. Phủ yêu cầu của lát cắt
Phần mỏng của các yêu cầu sau chạy trong skeleton; phần còn lại nằm ở task mô-đun. VK-01, VK-03, VK-04, VK-05, VK-07 phần lõi; VK-12 một phần (cùng máy, chưa Windows so Linux); VK-16; VK-18, VK-19 (không gồm phần giữ ảnh đã nạp trong bộ nhớ đệm); VK-29 (ảnh vàng đầu tiên); VK-31 (manifest tối thiểu); VK-40; VK-42; VK-43, VK-44; VK-45 (cấu trúc bốn thư mục và test); VK-47 (một phần: hợp đồng của `Layer`); VK-48 (hai ca hồi quy đầu tiên). VK-34: không chạy được ở M0, chỉ chuẩn bị đường dẫn và lệnh không phụ thuộc hệ điều hành. VK-41 và VK-46 hoàn thiện ở EPIC-009M. SPEC §4 dòng M0 được mở rộng theo danh sách này trong cùng commit.

## 10. Nhật ký rà soát độc lập
| Ngày | Người rà soát | Phát hiện chặn / cần sửa / nhỏ | Kết luận |
| :--- | :--- | :--- | :--- |
| 2026-11-11 | Lượt 1: agent mới, ngữ cảnh riêng, cùng loại mô hình với người viết | 2 chặn, 12 cần sửa, 7 nhỏ; đã sửa trong v0.2: `Ctx` và `Picture` ở `core`, `Reporter` là cổng dùng chung ở `core` (kèm sửa quy tắc mã §2.1 và §2.3), lệnh `build` khớp tiêu chí, ca test đặt lại tầng, bỏ hai ca hồi quy không phải lỗi thật và thêm ca font, ảnh vàng đổi sang khung 45 và 59, thêm ca VK-19, VK-40, VK-03, quy tắc lint nguồn viết rõ, chữ chuyển sang vị trí tiêu đề, vị trí gói và trích dẫn SAD sửa | Sửa rồi rà soát lại (lượt 2) |
| 2026-11-11 | Lượt 2: agent mới khác, cùng loại mô hình | 1 chặn, 9 cần sửa, 6 nhỏ; đã sửa trong v0.3: `Theme` ở `core` để `Ctx` tự dựng được, `Picture` không còn chuỗi nguồn, `Layer` có `kind`, `text`, `draw` và lint bắt lớp ảnh có `source` rỗng, tập cạnh nhập viết rõ (mũi tên SAD cộng hai cạnh ngầm), thêm ca manifest, kiểm sự thật tệp, in kết quả, lỗi font nêu đường dẫn, lỗi mang tệp và giây, trạng thái cấp mô-đun, doctest chạy được, đổi tầng các ca, bỏ ngày và phần trăm tôi tự nghĩ ra, hợp đồng `Layer` làm ca VK-47 đầu tiên | Hết hai vòng nên không có lượt ba: kết luận "Sửa xong, chưa được xác nhận độc lập lần ba"; EPIC-009Y dựng bằng mã thật là phép kiểm tiếp theo, và owner xem ở EPIC-009Z |

## 11. Chờ và tiếp theo
- **Chờ:** rà soát độc lập; không cần owner duyệt riêng, owner xem kết quả ở EPIC-009Z.
- **Tiếp theo:** EPIC-009Y dựng đúng lát cắt này; điều cần đổi trong lúc dựng thì sửa tài liệu này và ghi lý do.
