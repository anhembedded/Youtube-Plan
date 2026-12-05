# vidkit — Tài liệu kiến trúc (SAD)

**Trạng thái:** v0.3: các mốc 0 đến 4 đã cài (mười mô-đun, `video-make` dựng video 07); owner duyệt cùng bộ thiết kế (EPIC-009L, 2026-11-12). **Đặc tả:** [SPEC.md](SPEC.md) (v0.3). **Quy tắc mã:** [vidkit-code-rules](../../../.agents/rules/vidkit-code-rules.md). **Quyết định:** [D-068](../../../Docs/Decisions/D-068_vidkit-architecture-layered-scene-graph.md).

## At a glance
- **Vấn đề:** cảnh hiện nay là hàm đóng chỉ dựng được, không nhìn vào trong được; trạng thái dùng chung làm khung hình không thuần; mọi thứ nằm trong một tệp `render_lib.py` (756 dòng) và các `segments.py` rời.
- **Giải pháp:** mười hai mô-đun xếp tầng, phụ thuộc một chiều. Cảnh là danh sách lớp có siêu dữ liệu (khoảng thời gian, hộp bao, có chuyển động không, dòng nguồn) để kiểm lỗi mà không dựng. Hiệu ứng, chuyển cảnh, ngách và tình huống mẫu là phần cắm thêm được.
- **Không làm:** giao diện đồ họa, tạo AI (SPEC §5).
- **Giới hạn:** Python, Pillow, ffmpeg; Windows và Linux. Hỗ trợ tăng tốc phần cứng GPU (NVENC/AMF/QSV) và thư viện tùy chọn (OpenCV, NumPy) kèm cơ chế tự động lùi về CPU/Pillow (D-116).
- **Xong khi:** mốc 1 chạy video 07 qua kiến trúc này, hình trùng bản 2026-11-11 (VK-30).
- **Chờ:** owner xem và duyệt hướng này.
- **Tiếp theo:** mốc 5 (EPIC-009W): chuyển video 06, gỡ `render_lib.py` khi owner quyết (D-083).

## 0. Kiểu kiến trúc (tên gọi)
Kiến trúc là **phân tầng nghiêm ngặt trong một modular monolith**, kết hợp **Ports and Adapters (Hexagonal)** qua tiêm phụ thuộc với **Composition Root** ở `project` (D-069), một **Scene Graph** theo mẫu Composite cho cảnh (D-068), và **Plugin/Registry** theo nguyên tắc Open/Closed cho hiệu ứng, chuyển cảnh, ngách. Phần dựng video ở `project` là một **pipeline** sáu bước (D-056). Không chọn microservice hay ECS: một người dùng, một tiến trình.

## 1. Mục tiêu chất lượng
Lấy từ đặc tả; mỗi dòng nói thiết kế đáp ứng bằng cách nào.

| Thuộc tính | Yêu cầu | Thiết kế đáp ứng bằng |
| :--- | :--- | :--- |
| Đúng và lặp lại được | VK-01, 04, 05, 12 | Khung là hàm thuần của `t` và `ctx`; phép biến đổi affine số thực; lớp trong suốt ghép riêng; ảnh vàng |
| Kiểm được sớm | VK-15, 16, 28 | Siêu dữ liệu của lớp cho phép lint trước khi dựng |
| Mở rộng được | VK-14, 36, 37 | Đăng ký hiệu ứng, chuyển cảnh, hồ sơ ngách, tình huống mẫu; không sửa lõi |
| Chạy mọi nơi | VK-18, 34 | Mọi lệnh ffmpeg và đường dẫn qua `media`; font tìm từ thư mục repo |
| Chuyển dần được | VK-30 | `FnLayer` bọc hàm cũ; `render_lib.py` giữ đến mốc 5 |
| AI viết ý định, kiểm không cần mắt (D-196) | `EPIC-035` | Mô-đun `intent` dịch ý định + gói ngách thành lớp cấp thấp kèm báo cáo `ExpansionReport`; mọi khả năng xuất dữ liệu cho `--info`/lint/`video-motion` |

## 2. Ràng buộc
- Mặc định chạy được với chỉ Pillow và ffmpeg trên mọi môi trường (Windows và Linux, CI headless). Theo D-116 (2026-11-15, EPIC-014), cho phép sử dụng các thư viện tăng tốc tùy chọn (OpenCV `cv2`, `numpy`) và bộ mã hóa phần cứng GPU (`h264_nvenc`, `h264_amf`, `h264_qsv`) kèm bộ nhớ dùng chung IPC (`multiprocessing.shared_memory`), với yêu cầu bắt buộc phải có đường lùi tự động (CPU fallback) về `Pillow` và `libx264` khi môi trường không hỗ trợ. Theo [D-171](../../../Docs/Decisions/D-171_pro009-remotion-supplementary-motion-engine.md) ([PRO-009](../../../Tasks/proposal/PRO-009.md), 2026-11-28), các cảnh khai mục `motions` được kết xuất thành chuỗi PNG không suy hao qua cổng `MotionRenderer` (`RemotionMotionRenderer` gọi Node.js/Remotion cục bộ ngoại tuyến) và ghép qua `footage-clip`; các dự án không khai `motions` không cần Node.js. Theo [D-177](../../../Docs/Decisions/D-177_vidkit-artifact-cutout-design.md), lệnh `video-cutout` dùng nhóm gói tùy chọn `[matting]` (`rembg`, `onnxruntime`, `pymatting`, `numpy`) sau cổng của `assets`; không cài `rembg` và `pymatting` thì mọi lệnh khác vẫn chạy (`numpy` còn được `FX` tiêu đề nhập trực tiếp, có từ trước `D-177`).
- Mọi tệp trong repo dưới 50 MiB (D-028); bản dựng `.mkv` (và `.mp4` cũ) không nằm trong Git (D-056).
- Bản đồ theo D-022; dòng nguồn trên mọi ảnh theo CH-9 mục 7.

## 3. Bối cảnh
Người dùng là trợ lý dựng video theo yêu cầu của owner; owner xem file và đăng bài. Vào: kịch bản (`S2_*.md`), giọng, ảnh, tiếng động, hồ sơ ngách. Ra: tệp `.mkv` kèm track phụ đề (không vào Git), manifest, tờ ghép từng giây, báo cáo kiểm. Công cụ ngoài mà bộ công cụ gọi là `ffmpeg`/`ffprobe` (âm thanh, mã hóa, cắt tệp video), cùng tùy chọn `node`/Remotion nội bộ (`tools/vidkit/remotion/`, `VK-91`, `VK-92`) khi cảnh khai mục `motions`.

## 4. Khối xây dựng

```mermaid
flowchart TB
  project["project<br/>CLI, quy trình, manifest"]
  intent["intent<br/>dịch ý định -> lớp + ExpansionReport"]
  timeline["timeline<br/>timeline.json -> giây, lỗi TL-nn, cảnh đã biên dịch (PURE)"]
  niche["niche<br/>hồ sơ ngách, tình huống mẫu"]
  qa["qa<br/>lint, probe, tờ ghép"]
  render["render<br/>khung, mã hóa, song song"]
  audio["audio<br/>cắt nghỉ, trộn, phụ đề"]
  fx["fx<br/>FX-01 đến FX-29, chuyển cảnh"]
  comic["comic<br/>MasterFrame, tách lớp, thoại, manpu (PURE)"]
  scene["scene<br/>Scene, Layer, Sequence, Timeline"]
  assets["assets<br/>font, ảnh, bản đồ, sổ VA, bundle"]
  core["core<br/>hình học, thời gian, ghép lớp, chữ"]
  media["media<br/>ffmpeg và ffprobe"]
  project --> intent
  project --> timeline
  timeline --> core
  project --> comic
  project --> niche
  project --> qa
  project --> render
  project --> audio
  project --> assets
  project --> media
  intent --> core
  intent --> scene
  intent --> fx
  intent --> comic
  niche --> fx
  niche --> scene
  comic --> scene
  comic --> core
  fx --> scene
  qa --> scene
  qa --> comic
  render --> scene
  assets --> niche
  assets --> comic
  media --> render
  media --> qa
  media --> audio
  scene --> core
```

Mũi tên là "nhập" (import) ở mức mã, theo D-072: cổng là lớp trừu tượng nên bộ cài đặt phải nhập mô-đun khai báo cổng của nó (`assets` nhập `niche` để cài `ImageSource` và nhập `comic` để cài `CharacterBundleSource`; `media` nhập `render`, `qa` và `audio` để cài `Encoder`, `MediaProbe`, `MediaMeter` và các cổng giọng), còn mô-đun khai báo không bao giờ nhập bộ cài đặt. Ngoài các mũi tên vẽ, mọi mô-đun được nhập `core` (kiểu, lỗi, cổng dùng chung như `Reporter`). Chỉ `project` (gốc ghép nối) nhập `media`, `assets`, `audio` để nối chúng vào. Mô-đun khác chỉ nhập qua gói gốc của mô-đun. Test quét các câu `import` và fail khi vi phạm (VK-43, VK-44, VK-50).

| Mô-đun | Trách nhiệm | Nội dung chính | Dùng | Chuyển từ mã hiện nay |
| :--- | :--- | :--- | :--- | :--- |
| `core` | Toán và vẽ, kiểu dùng chung, không biết gì về video | `Composition`, `Span`, `Rect`, `Registry`, `Affine`, `Camera` (khóa thời gian), easing và nội suy có kẹp, `Canvas` ghép lớp RGBA, chữ (xuống dòng, viền, lớp trong suốt), vùng an toàn, cổng tài nguyên `MapSource` | Pillow | `cam`, `move`, `wide`, `ease`, `lerp`, `text`, `put`, `fade` của `render_lib.py` |
| `scene` | Mô hình dòng thời gian | `Scene`, `Layer` (giao diện), `FnLayer`, `SequentialScene` (chuỗi cảnh, `Join`), `Transition` (giao diện), `DissolveLayer`, `Scheduler`, `SceneError`; dấu vân tay của cảnh: cổng `SceneFingerprinter` (cài `ReflectiveFingerprinter`) và cổng `FileFingerprintReader` (bộ đọc tệp do `media` cài, VK-145) | `core` | `SEGMENTS`, `crossfade`, `orient` |
| `fx` | Hiệu ứng và chuyển cảnh | `micro-push` đến `editorial-title` (`crossfade` ở `scene`), thẻ nguồn `source-tag`, định vị `dateline` (VK-70), thẻ kết hồ sơ `end-card` (VK-73), chú thích hiện vật `object-caption` (VK-74), mini map `mini-map` (VK-75); thước thời gian `RulerTimeline` mở rộng `timeline` (VK-71); tấm bản đồ nhãn bảo tàng `MapPlate` mở rộng `map-journey` (VK-72; nhiều tuyến, vùng sáng, cú hạ, kính chiến thuật, EPIC-018H), tông ảnh hải đồ `ChartTone`; vẽ thẻ qua `CardPainter` (`PanelCardPainter`, `LabelCardPainter`, VK-69), thẻ chữ có độ mờ và nhấn cụm chữ (VK-80); chuyển cảnh chéo, mở mềm, quét | `scene`, `core` | `spot`, `loupe`, `caliper`, `_split`, `_route`, `card_in`, `_open` trong `segments.py` |
| `comic` | Hoạt họa truyện tranh động *Master-Frame-First* (`D-207`, `EPIC-040`) | Khung đa giác (`FullBleed`, `DiagonalSplit`, `InsetPanel`, `PanelBreaking`), tách lớp `MasterFrame` + bù nền (`LayerDecomposer`) & chuyển động `2.5D`, bong bóng thoại & `ComicSfxText`, neo `Manpu` theo đầu `U`, hiệu ứng chữ ký & cổng `CharacterBundleSource` (`VK-156..161`) | `scene`, `core` (`PURE`) | Mới cho `EPIC-040` |
| `assets` | Nạp và quản tài nguyên | font đa vai trò (`RoleFontSource`, VK-18, VK-68), ảnh (màu nền, cỡ), dữ liệu bản đồ (`CachedNaturalEarthSource`, VK-72), sổ `VA-nn`, `SFX-nn`, `BGM-nn`, bộ đọc `Character Bundle` (`FileCharacterBundleSource`, `VK-160`) | `core`, `niche` (`ImageSource`), `comic` (`CharacterBundleSource`) | `maps.py`, nạp ảnh, tìm `FONTS` |
| `audio` | Giọng, tiếng động, phụ đề | cắt và nối khoảng nghỉ, mức nhạc nền, SRT, phụ đề từ giọng và gióng câu (khai báo cổng cho `media` cài) | `core` | `retime_voice.py`, `make_srt.py`, `mix_sfx`, `parse_srt`, `align` |
| `media` | Chỗ duy nhất gọi ffmpeg và ffprobe | chạy lệnh, đường dẫn đa hệ điều hành, đo thời lượng và âm lượng; cài các cổng của `render`, `qa` và `audio` | `core`, `render`, `qa`, `audio` | các lệnh `subprocess` rải rác |
| `render` | Biến cảnh thành tệp | dựng khung `t`, mã hóa (cổng `Encoder`), dựng song song theo dãy khung liên tiếp, mức nháp và cuối, bộ nhớ đệm theo cảnh (cổng `SegmentStore` và `SegmentWriter`, cổng `RangeFrameSource` cho nguồn khung theo dãy, `CachedSceneRenderer`; bộ lưu FFV1 `Ffv1SegmentStore` do `media` cài; VK-145 đến VK-148) | `core`, `scene` | `encode`, `run`, `Clip`, `jobs` |
| `qa` | Kiểm chất lượng | lint tĩnh trên đồ thị lớp; kiểm trên video (`VI-1`, `VI-2`, `MO-8`, `MO-10`, `AU-1`, `AU-4`, `TX-*`); tờ ghép từng giây (khai báo cổng đo cho `media` cài) | `core`, `scene`, `comic` | `probe.py`, `report`, `test_orient_rules` |
| `niche` | Dữ liệu ngách, tình huống mẫu & bộ sinh template `AMN-15` | hồ sơ (màu, font), hàm "dữ liệu thành cảnh" (VK-17, 36, 38): hiện vật đơn, so sánh, bản đồ, ảnh tư liệu, mốc thời gian; nạp `episode-learning.json` & dựng HTML/CSS/SVG cho `TPL-01..08`, `PL-01`, `BK-01..06` (VK-172..174) | `core`, `scene`, `fx` | `sc1` đến `sc8` của `segments.py` |
| `intent` | Dịch ý định thành lớp cấp thấp và báo cáo đã dịch gì (`ExpansionReport`) | `IntentExpander`, `FramingPolicy`, `IntentPack`, `VideoRegistry`, `IntentScene`, `intent_keys` | `core`, `scene`, `fx`, `comic` | Tách mới cho `EPIC-035` (không trộn vào `niche`) |
| `timeline` | Đọc `timeline.json`, tính giây mọi clip, kiểm `TL-nn`, biên dịch xuống mô hình cảnh, âm thanh và phụ đề (VK-162..VK-169, D-211) | `EditParser`, `EditResolver`, `EditChecker`, `EditCompiler`, `FrameFitter`, `RatioFrameFitter`, `GeometryEditChecker`, `EditTableWriter`, `EditTable` | `core` | Mới, `EPIC-041` (đọc, giải giây, khung, biên dịch ở B; luật `GeometryEditChecker` và bảng `EditTable` ở D) |
| `project` | Ghép thành quy trình | CLI, quy trình D-056 (`video-make`), manifest, gói ngách; **nhập mọi mô-đun** (gốc ghép nối) | tất cả | `build.py` |

## 5. Giao diện của các khái niệm chính
Đây là hợp đồng, không phải mã. Tên có thể đổi khi viết `core`.

- **`Layer`:** `span` (kiểu `Span` của `core`), `bounds(t)` (kiểu `Rect` của `core`, hộp chiếm màn hình, để lint chồng chữ), `moving` (có chuyển động hay không, để lint đứng yên), `source` (dòng nguồn, bắt buộc với lớp ảnh), `min_luma` (độ sáng thấp nhất khi mở mềm), `draw(canvas, t, ctx)`. Hợp đồng chi tiết ở [CONTRACTS](CONTRACTS.md) §5; skeleton mới có `kind`, `span`, `source`, `text`, `draw`.
- **`AnimatedLayer` + `ComposedMotion` (D-200, VK-141):** một lớp có một biến đổi duy nhất; `ComposedMotion` cộng vị trí và góc, nhân tỉ lệ và độ mờ của các nguồn theo thứ tự keys, react, track; lớp con theo biến đổi đã ghép của cha. Lớp vẽ trên tờ trong suốt, cắt một mảnh quanh tâm hộp (hợp của hộp và vùng có mực), co giãn và xoay quanh tâm đó rồi ghép lại; điểm neo cố định ở tâm hộp, không có trường neo riêng.
- **`GroupLayer` (VK-142):** vẽ các lớp con lên một tờ trong suốt rồi ghép một lần; bộ lọc (`adjust`, `effect`, `warp`) bên trong chỉ thấy tờ này. `Canvas.replace(image)` ghi lại cả bề mặt kể cả alpha để các bộ lọc giữ alpha.
- **`Scene`:** thời lượng, danh sách lớp theo thứ tự z, `frame(t, ctx)` trả ảnh RGBA. Không giữ trạng thái giữa các lần gọi.
- **`ctx`:** nơi duy nhất chứa trạng thái của một lần dựng (`Theme`, nguồn phông, bộ báo cáo, bộ vẽ chữ; không có bộ thu lỗi lint vì lint là tĩnh, không có bộ nhớ ảnh vì cài đặt `ImageSource` tự giữ; khác bản nháp đầu của SAD có chủ ý, xem CONTRACTS §3), truyền rõ vào từng khung; thay `_PROT`, `_CTX`, `VIOLATIONS` toàn cục.
- **`Theme`:** giá trị bất biến trong `core` mang diện mạo trực quan của ngách: màu nền, chữ, viền, nhấn, vị trí an toàn (`title_y`, `source_y`, `safe_*`), các màu giấy và mực (`paper`, `ink`, `accent_deep`, `patina`, `rule`, `rule_weight`), màu phụ đề riêng biệt (`subtitle_text`, `subtitle_stroke`), kiểu thẻ (`card_style`: `panel` / `label`), bo tròn (`corner_radius`), độ mờ (`panel_opacity`), xung nhịp (`pulse`), giãn chữ (`caps_tracking`) và bốn màu nguồn (`source_testimony`, `source_record`, `source_photo`, `source_today`); mọi thuộc tính đều co giãn theo tỉ lệ khung tham chiếu (D-076, VK-67).
- **`FnLayer`:** bọc hàm cũ `f(t)`; lint chỉ biết khoảng thời gian nên đánh dấu "mờ" và không bảo đảm gì về chồng chữ hay đứng yên. Dùng để chuyển video 07 ở mốc 1; thay bằng lớp thật dần đến mốc 4.
- **`Transition`:** `blend(a, b, t)` trên hai ảnh; đăng ký theo tên.
- **`MapSource`:** cổng trừu tượng ở `core` cung cấp đối tượng địa lý vector (`features(dataset)`) cho hiệu ứng bản đồ; `CachedNaturalEarthSource` ở `assets` cài đặt bộ đệm đĩa với tải trực tuyến, `FakeMapSource` dùng cho kiểm thử offline (VK-72).
- **Đăng ký:** `Registry` là lớp trừu tượng ở `core`, mỗi loại (hiệu ứng, chuyển cảnh, quy tắc lint) có một thể hiện do `project` tạo và truyền vào; đăng ký tường minh bằng lời gọi ở `project`, không tự dò tệp (đơn giản, dễ test, giống nhau trên mọi hệ điều hành); thêm một hiệu ứng là một lớp trong `fx` cộng một dòng đăng ký ở `project`.

## 6. Chạy: dựng một khung và lint trước khi dựng

```mermaid
sequenceDiagram
  participant P as project
  participant R as render
  participant S as Scene
  participant L as Layer
  participant C as core.Canvas
  P->>R: dựng cảnh 3, các khung 0 đến N
  loop mỗi khung t = i / fps
    R->>S: frame(t, ctx)
    loop từng lớp theo thứ tự z
      S->>L: active(t)?
      L->>C: draw(canvas, t, ctx)
    end
    S-->>R: ảnh RGBA
    R->>R: ghi khung vào bộ mã hóa
  end
  R-->>P: tệp cảnh, số đo
```

Lint (`qa`) không đi qua vòng này: nó đọc `span`, `bounds`, `moving`, `source`, `min_luma` của từng lớp theo `t` mẫu và trả lỗi trong vài giây, trước khi `render` chạy. Dựng song song là chia theo cảnh, mỗi cảnh một tiến trình, vì khung là hàm thuần (như `jobs` hiện nay).

## 7. Quyết định thiết kế
| Mã | Chọn | Bỏ | Lý do |
| :--- | :--- | :--- | :--- |
| AD-1 | Đồ thị lớp có siêu dữ liệu, thêm lối thoát `FnLayer` | Closure thuần; bộ lọc ffmpeg | D-068: lint tĩnh, ảnh vàng, dưới điểm ảnh chủ động |
| AD-2 | Phụ thuộc một chiều, test kiểm bằng quét `import` | Tin vào kỷ luật | Mô-đun chia được và thay được; đúng bất biến "cơ chế hơn trí nhớ" |
| AD-3 | Khung là ảnh RGBA của Pillow | Mảng số lớn | Giữ đúng công cụ hiện có; không thêm gói |
| AD-4 | Ffmpeg chỉ qua `media`; khung vào ffmpeg qua ống `rawvideo`; đo tệp bằng `ffprobe`, lùi về `ffmpeg -i` khi thiếu (D-073) | Gọi rải rác; tệp tạm | Một chỗ sửa lỗi đường dẫn Windows (VK-34); chạy trên máy chỉ có `ffmpeg` |
| AD-5 | Dựng song song theo dãy khung liên tiếp, tiến trình riêng | Chia khung trong cảnh | Đã chạy được; chỉ chia nhỏ hơn nếu đo thấy cần |
| AD-6 | Đăng ký tường minh, sổ đăng ký theo thể hiện do `project` tạo | Tự dò mô-đun; sổ đăng ký toàn cục | Dễ test, không phụ thuộc hệ điều hành, không trạng thái cấp mô-đun (VK-44) |
| AD-7 | Hồ sơ ngách là dữ liệu JSON có số phiên bản giản đồ | Mã Python cho từng ngách | Đổi ngách không sửa mã (VK-36) |
| AD-10 | Trừu tượng là mặc định: mọi lớp có hành vi là lớp trừu tượng trong `contracts/` cộng cài đặt trong `impl/`; kiểu giá trị và lỗi ở `models/`; mỗi tệp tối đa 400 dòng; gốc mô-đun chỉ có `__init__.py`; nhập giữa mô-đun chỉ qua gói gốc | Lớp cụ thể dùng trực tiếp; thư mục trộn nhiều cấp | D-072 (owner): chưa biết sẽ mở rộng tới đâu |
| AD-11 | Lõi không biết ngách hay kênh (D-076); mọi thứ riêng của ngách là một gói ngách cắm vào được qua `Registry`, chọn bởi `project` theo tên (D-077) | Giả định cứng trong lõi; một gói chung cho mọi ngách | Đổi hay thêm ngách không đụng lõi |
| AD-8 | Mỗi mô-đun công khai qua `__all__`, tên nội bộ bắt đầu bằng `_` | Mọi thứ công khai | Biết cái gì được giữ ổn định |
| AD-9 | Cổng là lớp trừu tượng (`abc.ABC`, D-072) do mô-đun cần nó khai báo; lớp cụ thể tiêm qua hàm khởi tạo; gốc ghép nối duy nhất là `project` | Nhập lớp cụ thể khắp nơi, biến toàn cục | D-069: thay bộ vẽ hay bộ mã hóa mà không sửa mô-đun khác; test dùng đối tượng giả (VK-44) |

## 8. Việc xuyên suốt
- **Tất định:** không số ngẫu nhiên không gieo hạt; thứ tự dựng không ảnh hưởng kết quả (VK-01, 12).
- **Lỗi:** mỗi lỗi nêu tệp, cảnh, giây (VK-42).
- **Đường dẫn:** ghi `/` trong mọi tệp lưu; mở tệp bằng `pathlib`; không dùng cú pháp của một shell (VK-34).
- **Chạy test:** `unittest` có sẵn, bốn tầng `unit`, `module`, `integration`, `regression`; runner tách khỏi kiểm tài liệu, chạy test theo mô-đun hoặc đủ bốn tầng (VK-41, VK-45; D-208).

## 9. Rủi ro
| Rủi ro | Mức | Cách giảm |
| :--- | :--- | :--- |
| Thiết kế đồ thị lớp thành quá tay | Trung bình | Giữ `Layer` mỏng; `FnLayer` cho mã cũ; mốc 1 phải chuyển video 07 mà không đổi hình rồi mới thêm |
| Ảnh vàng lệch giữa Windows và Linux (font, làm mịn) | Trung bình | Đo độ lệch thật ở mốc 1 rồi chốt dung sai (VK-12, 29) |
| Chuyển đổi làm đổi hình ngầm | Cao | VK-30: so từng giây với bản dựng 2026-11-11 |
| Dựng song song chậm hơn dựng tuần tự trên máy owner | Thấp | Đo ở mốc 1; không đặt mục tiêu tốc độ trước khi đo |

## 10. Lộ trình theo mô-đun
| Mốc | Mô-đun làm | Cách chuyển video 07 |
| :--- | :--- | :--- |
| M0 | Walking skeleton: lát cắt mỏng chạy xuyên cả mười mô-đun (D-071, EPIC-009X đến Z) | Chưa chuyển; chỉ dựng một clip ngắn từ một ảnh |
| M1 | `core`, `scene`, `fx`, `media`; `assets` và `qa` phần tối thiểu | Mỗi `scN` bọc bằng `FnLayer` hoặc lớp thật; hình không đổi |
| M2 | `audio`, `qa` đầy đủ | Thay `retime_voice.py`, `make_srt.py`, `probe.py` |
| M3 | `project` | Thay `build.py`; manifest giản đồ 1 |
| M4 | `niche`, tình huống mẫu | `sc1` đến `sc8` thành năm tình huống mẫu và hồ sơ AMN-8 |
| M5 | chuyển video 06, tài liệu | Gỡ `render_lib.py` |

## 11. Phủ yêu cầu
Mô-đun sở hữu từng yêu cầu của [SPEC](SPEC.md): `core` VK-01, 03 đến 07, 09, 12, 67, 91 (`MotionRenderer`, `MotionCache`, `validate_bridge_manifest`); `scene` VK-10; `fx` VK-11, 13 đến 15, 60, 63, 66, 69, 70, 71, 91 (`FootageLayer` `RGBA` & `text_rects`); `assets` VK-16 (dòng nguồn qua sổ tài nguyên), 18 đến 20, 68; `audio` VK-21 đến 25, 64, 65; `media` VK-34, 91, 92 (`SequenceFootageClip`, `ContentAddressedMotionCache`, `LazyMotionFootageClip`, `RemotionMotionRenderer`); `render` VK-02, 32, 33; `qa` VK-08, 26 đến 29, 42, 91 (`TextOverlapRule` vs `subtitles` & `layout_boxes`); `niche` VK-17 (chính sách bản đồ), 36 đến 39, 172 đến 174 (`EpisodeLearningLoader`, `PresentationBuilder`, `BookletBuilder`); `project` VK-30, 31, 35, 51, 52, 91 (`motions` & kiểm sớm), 173, 174 (`ChromeHtmlRenderer`, `PillowPdfBookletWriter`, `video-presentation`); chung VK-40, 41, 43 đến 48 (quy tắc mã và test, xem [vidkit-code-rules](../../../.agents/rules/vidkit-code-rules.md); VK-40 kiểm bằng `test_public_api_has_docstring_with_example_and_all_examples_run`, VK-41 và VK-45 bằng `test_scaffold.py`, VK-46 bằng `test_traceability.py`).

## 12. Chờ và tiếp theo
- **Chờ:** owner xem SAD; nếu muốn đổi hướng (ví dụ quay lại phương án A cho nhanh), nói để tôi ghi quyết định mới thay D-068.
- **Tiếp theo:** mốc 5 (EPIC-009W).
