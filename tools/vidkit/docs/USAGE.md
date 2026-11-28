# vidkit — Cách dùng (cho người và cho AI làm video)

**Dành cho:** ai cần làm hoặc dựng lại một video bằng bộ công cụ, không cần sửa mã. Muốn sửa mã: xem [skill `develop-vidkit`](../../../.agents/skills/develop-vidkit/SKILL.md) và [SAD](SAD.md). Thuật ngữ: [Vocabulary §4](../../../Docs/VOCABULARY/README.md#4-thuật-ngữ-bộ-công-cụ-dựng-video-vidkit).

> Mới bắt đầu? Làm theo [TUTORIAL](TUTORIAL.md) với dự án mẫu trước.

## At a glance
- **Việc:** từ kịch bản, giọng, phụ đề, ảnh và tiếng động của một video, một lệnh `video-make` kiểm đầu vào, làm phụ đề nếu cũ, dựng video, kiểm chất lượng và ghi manifest.
- **Cần có:** Python 3.12 trở lên, Pillow, OpenCV + NumPy (bắt buộc cho `--quality final`, D-146), ffmpeg và ffprobe trên PATH, font Be Vietnam Pro trong `Docs/Resources/Fonts` (hoặc font của ngách).
- **Đã kiểm:** Linux, một video (video 07, hai ngôn ngữ). Windows và CI chưa chạy.
- **Giới hạn:** `scenes.json` viết tay (chưa có công cụ sinh); chữ trên hình của bản tiếng Việt phải tự cung cấp qua `$lang`; chưa có bộ nhớ đệm nên mỗi lần dựng 72 giây mất khoảng 5 đến 6 phút (4 nhân).
- **Tiếp theo:** thêm bước nào cần thì ghi ở [SPEC](SPEC.md).

## 1. Chạy một video
**Lệnh ngắn từ gốc repo:** `./vidkit <lệnh> ...` (Linux, macOS) hoặc `vidkit <lệnh> ...` (Windows, tệp `vidkit.cmd`) thay cho `python3 -m vidkit` chạy từ `tools/vidkit`; ví dụ `./vidkit video-make <thư mục dự án>`. `./vidkit --help` liệt kê lệnh, `./vidkit <lệnh> --help` liệt kê tuỳ chọn của lệnh đó.

Từ EPIC-016C, mọi lệnh được thiết kế hướng đối tượng (OOP command class) nhận phụ thuộc qua hàm khởi tạo và tham số qua kiểu tùy chọn bất biến (`*Options`), kết nối qua một điểm nối dây duy nhất `CommandWiring` (composition root), bảo đảm tính tương thích ngược 100% với các tùy chọn dòng lệnh và kịch bản hiện có.

Từ EPIC-016D, tệp cảnh `scenes.json` có mô hình kiểu giá trị bất biến (`SceneFileSpec`, `SceneSpec`, các lớp spec hiệu ứng có kiểu) và được đọc qua bộ đọc kiểm tra một lượt `SceneFileReader`. Mọi lỗi cú pháp/thiếu khóa được báo cùng lúc kèm vị trí và cách sửa (VK-42), các khóa gõ sai được cảnh báo với gợi ý tên đúng gần nhất (`did you mean '...'?`). `ProjectVideoBuilder` được tách bạch giữa dựng hình học (`ProjectSceneBuilder`) và lập lịch âm thanh (`ProjectAudioPlanner`), giữ nguyên 100% kết quả dựng hình và âm thanh của mọi dự án.

Video mới: bắt đầu bằng `python3 -m vidkit video-new <thư mục video>` (mục 2) rồi viết các đầu vào nó nêu.

Chạy từ `tools/vidkit` (thêm `--repo <gốc repo>` nếu thư mục video không nằm trong repo Git):
```bash
python3 -m vidkit video-check  <thư mục video>                 # đầu vào đủ chưa, manifest còn khớp không
python3 -m vidkit video-make   <thư mục video>/produce/VP-001_en   # cả quy trình
```
`video-make` làm: (1) kiểm đầu vào và sổ tài sản, (2) làm lại phụ đề nếu cũ, (3) dựng cảnh, lint, trộn tiếng, dựng khung, kiểm tệp, (4) kiểm video và vẽ tờ ghép, (5) ghi `build-manifest.json`. Dừng ở bước hỏng đầu tiên. Thoát 1 khi có hàng kiểm `FLAG`. Video nằm ở `build/` (Git bỏ qua), manifest cạnh `project.json` (trong Git).

## 2. Các lệnh
| Lệnh | Việc | Ghi chú |
| :--- | :--- | :--- |
| `video-new <thư mục video> [--lang vi] [--like <dự án>]` | **tạo nhanh dự án**: thư mục `produce/VP-nnn_<ngôn ngữ>/` với `project.json`, `scenes.json` rỗng và `README.md`, số `VP` kế tiếp, hàng trong `Videos/README.md` của ngách | `--like` dùng chung `scenes.json` của dự án đã có (bản ngôn ngữ thứ hai); `--size 1080x1920 --fps 30`; `--script/--voice/--subtitles` khi tên tệp không theo quy ước |
| `video-check <video\|dự án>` | đầu vào, sổ tài sản `VA-nn`, gói ngách, manifest còn khớp không | báo `MANIFEST-STALE` khi giọng, phụ đề, kịch bản, `scenes.json` hay `project.json` đổi sau lần dựng |
| `video-frame <dự án> --at 12.5 40 [--accel <auto|fast|pillow>]` | vẽ vài khung (giây của video) ra PNG, không dựng cả video | để chỉnh hộp camera, nhanh |
| `video-scene <dự án> SC-2 [SC-5 ...]` | dựng **riêng các cảnh đã chọn** ra clip ngắn có tiếng, `build/scenes/<tên dự án>_SC-n.mp4` (khoảng 1 phút cho cảnh 20 giây, so với 6 đến 8 phút cả video) | để owner xem cảnh vừa đổi trước khi dựng cả video; không đụng tới video đầy đủ, `build-manifest.json` hay bản rà soát; chất lượng nháp (`--quality final` để dựng đẹp); tên cảnh viết như trong kịch bản |
| `video-subtitles <dự án> [--force] [--accept] [--clips thư mục] [--longest-pauses SC-n ...]` | làm SRT từ giọng và kịch bản khi tệp cũ hơn. Với `--clips` (giọng ghép bằng `video-join-voice`): mỗi cảnh được căn riêng trong chỗ clip của nó, nên khoảng nghỉ giữa câu (sau dấu phẩy) không làm lệch các cảnh sau; cần cùng `--scene-gap`, `--before-last`, `--lead`, `--end` với lúc ghép, nếu độ dài giọng không khớp thì dừng. `--longest-pauses` cho cảnh mà ghi chú báo sai vì giọng cũng nghỉ ở dấu phẩy: kết câu là các khoảng nghỉ dài nhất của cảnh | có ghi chú "nghe lại" thì không ghi cho tới khi `--accept` |
| `video-next <dự án hay thư mục video>` | **Bắt đầu từ đây.** In giai đoạn hiện tại của từng dự án và việc kế tiếp (kèm lệnh `RUN:` khi có công cụ làm, hoặc việc của người: viết, thu giọng, nghe) | chỉ đọc, không sửa tệp |
| `video-pacing <dự án>` (VK-65) | nhịp của giọng so với dấu nhịp trong kịch bản: bảng từng cảnh (giây, số hơi thở, hơi thở mỗi phút, đoạn nói liền dài nhất) và các dòng `FLAG` `PACE-SHORT`, `PACE-LONG`, `PACE-RUN`, `PACE-MARK`; thoát 1 khi có phát hiện | chạy sau `video-subtitles` khi đã có giọng; dấu nhịp ghi trong ô lời của kịch bản (`[nghỉ ngắn]`, `[nghỉ vừa]`, `[nghỉ dài]`, `[lặng]`, đặt sau chữ cuối của câu); số giây từng loại và giới hạn nằm ở `pacing` của `pack.json` (giá trị thử, chỉnh bằng tai); không sửa tệp nào |
| `video-join-voice <dự án> [--clips thư mục]` | ghép các clip giọng theo cảnh (`SC-1.mp3`, `SC-2.mp3`...: một tệp cho mỗi cảnh của kịch bản) thành một tệp giọng WAV của video (mặc định cạnh tệp giọng của dự án, đuôi `.wav`); khoảng nghỉ giữa cảnh theo gói ngách | sau đó đặt `inputs.voice` của dự án vào tệp WAV và chạy `video-subtitles`; clip không bị cắt hay sửa |
| `video-retime <dự án> [--drop 15,16] [--sentence-gap ...]` | cắt giọng theo câu, nối lại với khoảng nghỉ chọn được | ra WAV, đầu vào không đổi; làm phụ đề lại sau đó |
| `video-build <dự án> [--lint-only] [--quality preview\|sample\|final] [--audio-only]` | dựng cảnh, lint, trộn, dựng, kiểm tệp | `--lint-only` nhanh (khoảng 30 giây); `--audio-only` trộn lại âm thanh và remux giữ nguyên luồng H.264 hiện có (`< 30 s`) (VK-85) |
| `video-cutout <ảnh hoặc thư mục>... --out <thư mục> [--model birefnet-general] [--erode PX] [--no-defringe] [--crop-margin PX] [--contact-sheet tệp] [--background R,G,B] [--force]` (VK-93) | tách nền hiện vật bảo tàng ra `<tên>-cutout.png` (RGBA), kèm `cutout-report.json` và tờ đối chiếu `contact-sheet.png` | cần nhóm tùy chọn: `python -m pip install "rembg[cpu]" pymatting numpy`; lần đầu `rembg` tải model (khoảng 1 GB) vào thư mục đệm của người dùng, không vào Git. **Xem từng hàng của tờ đối chiếu** trước khi đưa ảnh vào `scenes.json`; pixel đục giữ nguyên ảnh gốc, không có điểm ảnh nào được tạo thêm trên hiện vật |
| `video-bench <dự án> [--profile-only] [--sweep-workers 1,2,4...] [--every-k K] [--override-size WxH] [--override-fps FPS]` (VK-79) | đo tốc độ chuẩn hóa lặp lại được: ms/khung trên 1 tiến trình, thời gian từng lớp hiệu ứng, chuyển đổi byte RGB, và co giãn đa tiến trình | xuất bảng Markdown hoặc JSON; không ghi vào thư mục dự án (lệnh tắt: `bench`) |
| `video-review <video.mp4> [--srt f] [--niche N]` | bảng kiểm `AU-`, `VI-`, `MO-`, `TX-` và tờ ghép từng giây | thay `probe.py` |
| `video-make <dự án> [--audio-only]` | cả năm bước ở mục 1 | `--audio-only` chỉ trộn lại âm thanh, remux MP4 cũ, chạy `video-review` và cập nhật manifest (VK-85) |
| `fx-demos` | dựng clip mẫu từng hiệu ứng có tiếng động | xem [danh mục hiệu ứng](fx/README.md) |
| `--workers N` | số tiến trình dựng | mặc định số nhân trừ một |
| `--encoder <auto\|cpu\|nvenc\|amf\|qsv>` | chọn bộ mã hóa H.264 (EPIC-014D, D-116) | mặc định `auto`: thử mã hóa 1 khung nhỏ phần cứng khả dụng (`nvenc`, `amf`, `qsv`), an toàn tự lùi về `libx264` (CPU) trên Linux hoặc máy không có card rời; `--encoder cpu` ép chạy CPU đối chiếu ảnh vàng |
| `--accel <auto\|fast\|pillow>` | chọn bộ tăng tốc đồ họa (EPIC-014E, EPIC-016I, D-116, D-146) | mặc định `auto`: dùng bộ lấy mẫu chuẩn `CvCubicSampler` (`cv2.INTER_CUBIC`) và trộn ảnh OpenCV nếu có thư viện; ở `--quality final`, luôn bắt buộc dùng `CvCubicSampler` (báo lỗi nếu thiếu `opencv-python`) bất kể `--accel`; ở `--quality sample`, `--accel pillow` ép chạy thuần Pillow và `auto` tự lùi về Pillow nếu thiếu OpenCV |
| `--quality <preview\|sample\|final>` (VK-94) | `preview`: cạnh ngắn 480, 10 fps, tệp hậu tố `_preview`, **không ghi và không xóa `build-manifest.json`**; `sample` (mặc định); `final` | `preview` dùng để xem mạch truyện và nhịp, không dùng để duyệt chữ nhỏ hay chất lượng hình; không dùng chung với `--draft-scale` |
| `--gl <auto\|angle\|swangle\|...\|null>` (VK-96) | backend GL của Remotion | `auto`: `angle` cho `preview` trên Windows và macOS, còn lại `null`. `--gl angle` nhanh hơn ở cảnh Three.js nhưng đổi nhẹ điểm ảnh; lỗi thì tự thử lại với `null` |
| `--motion-cache-gb <GiB>` (VK-95) | trần của `build/motion_cache` sau mỗi lần dựng (mặc định 20) | chuỗi lần dựng đang dùng luôn được giữ; mọi chuỗi chuyển động được dựng ở pha `motion render` trước khi vẽ khung |
| `--draft-scale <SCALE>` | dựng bản nháp khổ nhỏ (`0 < SCALE <= 1.0`, EPIC-016J) | mặc định `1.0` (đủ khổ); dùng `--draft-scale 0.5` khi cần xem nhanh nhịp và bố cục cắt dựng (chiều rộng/cao luôn làm tròn chẵn). Tệp ra có hậu tố `_draft` (`<tên>_draft.mp4`, `sheets_draft/`), **không ghi `build-manifest.json`** nên `video-next` không coi là đã dựng xong; không dùng chung với `--quality final`. Lưu ý: ở khổ nhỏ hơn, chữ rất nhỏ hoặc chi tiết mảnh có thể mềm hơn bản 1080 × 1920, nên vẫn cần kiểm cuối ở khổ đủ (`1.0`) |

## 3. Một video gồm gì
```
Docs/Niches/<ngách>/pack.json                 gói ngách (diện mạo và quy tắc của ngách)
Docs/Niches/<ngách>/Videos/<chủ đề>-<năm>/
    script.md (hay S2_*.md)                   kịch bản: bảng cảnh, sổ tài sản VA-nn
    voice.mp3, subtitles.srt, images/         giọng, phụ đề, ảnh
    produce/VP-001_en/project.json            một lần dựng, một ngôn ngữ (D-080)
    produce/VP-001_en/scenes.json             các cảnh khai bằng dữ liệu
    produce/VP-001_en/build/                  video, tờ ghép (không vào Git)
    produce/VP-001_en/build-manifest.json     mã băm đầu vào, số đo đầu ra (vào Git)
```
**`project.json`** (giản đồ 1): `id` (`VP-nnn`, bắt đầu tên thư mục), `name`, `niche`, `lang`, `composition` (`width`, `height`, `fps`), `inputs` (`script`, `voice`, `subtitles`, `images`, `sounds`, tùy chọn `register`, `scenes`, `legacy_segments`), `output`. Đường dẫn tính từ tệp, viết bằng `/`; `repo:` tính từ gốc repo. Số `VP` dùng một lần cho cả repo và được ghi trong `Videos/README.md` của ngách.

**`pack.json`** (gói ngách, giản đồ 1): chỉ ghi điều ngách quyết, phần còn lại lấy mặc định. Các mục: `font_family`, `fonts` (khai phông theo vai trò: `sans`, `sans_bold`, `serif`, `serif_semibold`, `serif_italic`, `display`, VK-68, D-174), `theme`, `lint` (`still_seconds`, `luma_floor`, `source_line`, `text_overlap`, `aspect_ratio`, `map_content`, `footage_fit`, `sound_max_offset_db`; quy chuẩn ngách mặc định tắt theo D-076), `review` (ngưỡng kiểm video), `sheet_step`, `subtitles` (`size`, `bottom`, `edge`, `highlight`, giới hạn một phụ đề), `script` (`heading`, `name_pattern`, `column`, `dropped`), `voice` (`noise_db`, `min_pause`, `abbreviations`, `plan`), `join`, `assets.max_image_bytes`, `map` (`forbidden_layers`, `forbidden_names`, `declare_for`), `loudness`, `bed_below_db`, `bed_default_db` (nhạc mặc định dưới giọng, dB), `sfx_gain_db` (cộng vào mọi hiệu ứng âm thanh, dB), `focus_height`, `comment` để ghi nguồn các số. Khóa không ai đọc là lỗi. Ví dụ: `Docs/Niches/AMN-8_Museum-Object-Stories/pack.json`. Thêm ngách mới = thêm một thư mục và một `pack.json`, không sửa mã.

Bảng thuộc tính của khối `theme` trong `pack.json` (VK-67):
| Thuộc tính | Kiểu | Mặc định | Ý nghĩa & nguồn giá trị |
| :--- | :--- | :--- | :--- |
| `background` | RGB `[r, g, b]` | `[18, 22, 26]` | Màu nền cơ bản của khung và thẻ panel |
| `text` | RGB `[r, g, b]` | `[255, 255, 255]` | Màu chữ chính của thẻ và đồ họa |
| `stroke` | RGB `[r, g, b]` | `[20, 20, 20]` | Viền chữ của thẻ và đồ họa |
| `accent` | RGB `[r, g, b]` | `[222, 180, 90]` | Màu nhấn chủ đạo (vàng đồng / vàng sáng) |
| `title_y` | int | `400` | Vị trí y của tiêu đề trên khung tham chiếu 1080 |
| `source_y` | int | `90` | Vị trí y của dòng nguồn |
| `safe_left` | int | `120` | Cạnh trái vùng an toàn trên khung 1080 |
| `safe_right` | int | `960` | Cạnh phải vùng an toàn trên khung 1080 |
| `reference_width` | int | `1080` | Chiều rộng tham chiếu để co giãn bố cục |
| `reference_height` | int | `1920` | Chiều cao tham chiếu để co giãn bố cục |
| `paper` | RGB `[r, g, b]` | `[243, 240, 233]` | Màu nền giấy nhãn bảo tàng (PRO-003, D-111) |
| `ink` | RGB `[r, g, b]` | `[31, 31, 33]` | Màu chữ đen in trên nhãn bảo tàng |
| `accent_deep` | RGB `[r, g, b]` | `[150, 122, 52]` | Màu đồng tối, dùng cho chữ nhãn nhỏ |
| `patina` | RGB `[r, g, b]` | `[104, 114, 98]` | Màu vệt gỉ đồng cho nét phụ |
| `rule` | RGB `[r, g, b]` | `[120, 120, 118]` | Màu đường kẻ ngăn trên nhãn |
| `rule_weight` | int | `1` | Độ dày đường kẻ tính theo khung tham chiếu |
| `subtitle_text` | RGB `[r, g, b]` | `[255, 255, 255]` | Màu chữ phụ đề (tách riêng khỏi `text` của thẻ) |
| `subtitle_stroke` | RGB `[r, g, b]` | `[20, 20, 20]` | Màu viền chữ phụ đề |
| `card_style` | str | `"panel"` | Kiểu vẽ thẻ: `"panel"` (`PanelCardPainter`: bo góc, mờ, xung nhịp), `"label"` (`LabelCardPainter`: nhãn bảo tàng phẳng, VK-69), hoặc `"editorial"` (`EditorialCardPainter`: nền chữ nhật mờ không viền, vạch đồng trên đầu, tiêu đề serif) |
| `map_style` | str | `"paper"` | Kiểu màu bản đồ `MapPlate` (FX-08): `"paper"` (`PaperMapStyle`: nền giấy sáng), `"dark"` (`DarkMapStyle`: nền tối chiến sự, PRO-006), `"glass"` (`GlassMapStyle`: kính chiến thuật, EPIC-018H) hoặc `"vellum"` (`VellumMapStyle`: vellum mực cổ + địa hình nổi + vùng hổ phách, VK-90); một mục FX-08 có thể đặt `look` riêng |
| `corner_radius` | int | `28` | Bán kính bo góc thẻ panel (`0` cho nhãn phẳng) |
| `panel_opacity` | float | `0.84` | Độ đục nền thẻ panel (`1.0` cho nhãn phẳng) |
| `pulse` | bool | `true` | Vòng xung nhịp quanh thẻ panel (`false` cho nhãn phẳng) |
| `caps_tracking` | float | `0.12` | Giãn chữ cho chữ in hoa nhãn nhỏ |
| `source_testimony` | RGB `[r, g, b]` | `[36, 59, 85]` | Màu thẻ nguồn LỜI KỂ (PRO-004, D-112) |
| `source_record` | RGB `[r, g, b]` | `[140, 74, 47]` | Màu thẻ nguồn HỒ SƠ |
| `source_photo` | RGB `[r, g, b]` | `[70, 68, 62]` | Màu thẻ nguồn ẢNH |
| `source_today` | RGB `[r, g, b]` | `[84, 102, 86]` | Màu thẻ nguồn NGÀY NAY |

Bảng vai trò phông chữ trong mục `fonts` của `pack.json` (VK-68):
| Vai trò (`FONT_ROLES`) | Ý nghĩa & ví dụ tệp | Mặc định khi không khai |
| :--- | :--- | :--- |
| `sans` | Chữ không chân thường (phụ đề, nhãn phụ): `BeVietnamPro-Regular.ttf` | `<font_family>-Regular.ttf` |
| `sans_bold` | Chữ không chân đậm (tiêu đề phụ, số liệu nổi): `BeVietnamPro-Bold.ttf` | `<font_family>-Bold.ttf` |
| `serif` | Chữ có chân thường (chú thích nhãn bảo tàng): `SourceSerif4-Regular.ttf` | `<font_family>-Regular.ttf` |
| `serif_semibold` | Chữ có chân bán đậm (tiêu đề nhãn bảo tàng): `SourceSerif4-Semibold.ttf` | `<font_family>-Bold.ttf` |
| `serif_italic` | Chữ có chân nghiêng (tên tác phẩm, từ Hán-Việt): `SourceSerif4-It.ttf` | `<font_family>-Regular.ttf` |

## 4. `scenes.json`
Ví dụ đầy đủ: `produce/VP-001_en/scenes.json` của video 07. Khung:
```json
{
  "lang": "en",
  "tail": 4.0,
  "pictures": {"VA-01": "tên-tệp.jpg"},
  "picture_tones": {"VA-20b": {"mode": "night", "crop": [0, 0, 1, 0.9], "cover": [[0.4, 0.4, 0.6, 0.5]]}},
  "clips": {"VA-41": "../clips/VA-41_ten-phim.mp4"},
  "voice_mean_db": -18.9,
  "sound_levels": {"SFX-04": -14},
  "loudness": {"lufs": -14, "true_peak_db": -1.5},
  "join": {"fx": "FX-11", "seconds": 0.5},
  "phrases": {"vi": {"Look at the handle": "nhìn vào chuôi"}},
  "scenes": [
    {"name": "SC-1", "source": "Image: ...",
     "cameras": {"main": {"picture": "VA-01", "keys": [{"t": 0, "x": 100, "y": 200, "w": 800}, {"t": "end", "x": 300, "y": 200, "w": 600}]}},
     "title": {"text": "LOOK AT THE HANDLE", "at": {"say": "Look at the handle"}},
     "layers": [{"fx": "FX-02", "camera": "main", "picture": "VA-01"}],
     "sfx": [{"id": "SFX-04", "at": {"say": "Look at the handle"}}],
     "music": {"id": "BGM-09", "below_db": 28, "fade": 1.5}}
  ]
}
```
- **Lia đều** (`"ease": "linear"` ở cấp camera, VK-76): mặc định camera nối các khóa bằng chuyển động mượt dừng lại ở từng khóa, hợp cho một cú đẩy ngắn nhưng làm cú lia dài nhiều khóa bị giật; thêm `"ease": "linear"` để đi một tốc độ đều qua mọi khóa.
- **Quỹ đạo cong (`"ease": "curve"`, VK-77):** một đường cong trơn qua mọi khóa, vận tốc liên tục nên không dừng và không gãy góc ở khóa; dùng cho cú lia dài đổi hướng nhẹ (đi theo một con đường). Với cú lia nối nhiều cảnh thêm `"through": 0.6` (giây của đoạn nối) để camera đi tiếp qua đoạn nối, nếu không ảnh đang tan ra đứng khựng nửa giây rồi chạy lại, người xem thấy giật ở mỗi chỗ đổi cảnh.
- **Khóa camera** (`cameras`): `x` và `y` là **tâm** của phần nhìn, `w` là bề rộng phần nhìn, đều bằng điểm ảnh của ảnh gốc; không phải góc trên trái (một khóa ghi sai thành góc trên trái làm camera nhìn lệch một nửa khung). Ảnh toàn cảnh có `x` = nửa bề rộng ảnh, `y` = nửa chiều cao ảnh, `w` = bề rộng ảnh; camera không đi ra ngoài ảnh theo chiều dọc khi phần nhìn thấp hơn ảnh.
- **Thời điểm** (`at`, `span`, `t`): số giây của cảnh, `"end"` (hết cảnh) hay `{"say": "cụm trong lời", "plus": giây}` (lúc cụm được đọc). Độ dài cảnh lấy từ giọng, không viết tay.
- **Tiếng động nối vòng và nhạc theo cảnh (VK-64, VK-86):** một mục `sfx` có thể thêm `until` (thời điểm kết thúc, như `at`), hay `seconds` (phát bấy lâu), `loop` (`true`: lặp tệp cho đủ thời gian) và `fade` (giây mờ vào ra, một số hay `[vào, ra]`); không có `until` hay `seconds` thì phát tới hết tệp như cũ. Một cảnh có `music` `{"id": "BGM-09", "below_db": 28, "fade": 1.5, "from": 0, "until": "end"}` phát tệp `BGM-09_*.mp3` trong `music_dir` (khóa `inputs.music_dir` của `project.json`) suốt cảnh, nối vòng, mờ vào ở đầu và mờ ra trong những giây đầu của cảnh sau (hai cảnh có nhạc chuyển chéo); thêm `"continue": true` ở cảnh sau để nối tiếp bài nhạc đang phát mà không khởi động lại từ đầu, hoặc đặt `"until": {"scene": "SC-n", "at": "end"}` để kéo dài một cue qua nhiều cảnh (VK-86); cảnh không có `music` hay có `false` không có nhạc riêng; nhạc nền chung `inputs.music` vẫn chạy nếu có. Tệp nhạc theo cảnh chưa nằm trong bản kê dựng. Phần mờ ra của nhạc kéo dài thêm `fade` giây sau `until` (chuyển chéo với cảnh sau), trừ cảnh cuối của video: nhạc ở đó mờ ra ngay trong cảnh. `fade` của tiếng động chỉ có nghĩa khi có `until` hay `seconds`; thiếu thì lỗi. Các mục trong danh sách `music` của một cảnh không được chồng nhau (mục sau bắt đầu sau khi mục trước kết thúc; phần mờ ra được chạy tiếp). Tiếng động không `loop` mà tệp ngắn hơn `seconds` thì phát hết tệp rồi im, không mờ ra: dùng `loop` hoặc `seconds` đúng độ dài tệp.
- **Sa bàn động (FX-18, VK-66; D-115):** khi một cảnh có sơ đồ đường đi hay bản đồ mà lời nói tới tàu, máy bay hay ngư lôi chuyển động, đừng vẽ lại sơ đồ: giữ ảnh gốc làm lớp FX-02 và đặt FX-18 cùng `camera` lên trên. Camera phóng to và trượt theo diễn biến bằng các khóa của FX-02 (ví dụ 1.25 lần so với vừa khung, đi từ đầu tới cuối sơ đồ); mỗi tàu là một `trail`, mỗi ngư lôi một `shot`; thêm `snap` cho các điểm đo bằng mắt để đường chạy nằm trên nét in của sơ đồ, không thành hai đường song song. Phần động là hình dựng lại: ghi rõ trên hình (`source`, ví dụ "dựng lại, hình minh họa trên sơ đồ ..."); vị trí lấy từ sơ đồ, thời gian chạy là chọn cho dễ xem trừ khi nguồn cho giờ phút. Ví dụ: `{"fx": "FX-18", "camera": "c1", "picture": "VA-20", "tracks": [{"points": [[225, 600], [520, 805], [760, 940]], "start": 2.0, "until": 11.0, "colour": [200, 40, 30], "snap": 0.012}, {"points": [[775, 948], [950, 1082]], "start": 11.8, "until": 14.0, "kind": "shot", "colour": [214, 150, 20]}]}`.
- **`source_size`** (cấp tệp cảnh, VK-15): cỡ chữ gốc của dòng nguồn, tính bằng điểm của khung tham chiếu (mặc định 30); chữ dài vẫn tự co lại cho vừa (tối đa còn 60 %). Khung dọc cần lớn hơn (phụ đề cỡ 85 tương ứng 48 px thật; nguồn bằng 80 % phụ đề là khoảng 68).
- **`sound_levels`**: `[độ_lệch_dB, mức_trung_bình_tệp]` hoặc chỉ độ lệch (kit tự đo tệp); `voice_mean_db` bỏ trống thì kit đo tệp giọng.
- **Mỗi cảnh tự có** dòng nguồn (`source`), tiêu đề (`title`: `text`, `at`, `until`, và `size` cỡ chữ cơ sở, 64 mặc định; chữ không hộp, nhỏ hơn thì ít che hình) và phụ đề (`subtitles: false` để tắt; `subtitle: {...}` ghi đè kiểu của gói cho cảnh đó).
- **`layers`**: mỗi mục có `fx` là mã hiệu ứng, kèm các khóa của hiệu ứng đó và tùy chọn `span: [từ, đến]`:

| Mã | Khóa |
| :--- | :--- |
| FX-01 | `picture`, `dz`, `transparent` (`true`: giữ kênh alpha RGBA để ghép đè lên lớp dưới như `FX-17`, không tô nền `backdrop`, VK-87) |
| FX-02 | `camera`, `picture`, `backdrop` (`[r, g, b]`, màu quanh ảnh khi camera nhìn ra ngoài mép; mặc định màu góc của ảnh, VK-66), `transparent` (`true`: giữ kênh alpha RGBA để ghép đè lên lớp dưới, VK-87) |
| FX-03 | `camera`, `box`, `span`, `dim` (độ tối của phần còn lại, mặc định 0.6; 0.35 là nhẹ) |
| FX-04 | `camera`, `box`, `label` |
| FX-05 | `picture`, `camera`, `box`; tùy chọn `size` (0,46 phần chiều rộng khung), `anchor` (`[0.68, 0.76]`), `zoom_in`, `edge`, `room`. **Không có `picture` và `camera`** (VK-81): kính lúp phóng to cái khung hình đang hiện, ví dụ thẻ gõ máy vẽ trước nó; `box` là phần khung `[x0, y0, x1, y1]` từ 0 đến 1 và `to_box` (tùy chọn) cho vùng khoanh trượt từ `box` sang `to_box` suốt `span`. Đặt mục này sau lớp cần phóng |
| FX-06 | `pictures`, `boxes`, `real_widths`, `labels`, `span`, `slide` (giây trượt vào, 0.6), `push`, `margin`, `label_gap` (120: nhãn cách đường chia ít nhất bấy nhiêu điểm ảnh tham chiếu; 0 là kiểu đầu), `reveal_under` (true: lúc trượt vào thấy lớp bên dưới; false là kiểu đầu, nền xám), `fade_out` (giây, 0: khung chia đôi tan dần vào lớp bên dưới ở cuối `span`); `layout` (`"rows"` mặc định: ảnh trên và ảnh dưới; `"columns"`: ảnh một bên trái, ảnh hai bên phải, vạch chia dọc, nhãn đo vẽ phía trên vật trong nửa của nó), `marks` (danh sách nhấn FX-24 trong khung chia: mỗi mục `{"on": 0 hoặc 1 (ảnh nào), "box": [x0, y0, x1, y1] (điểm ảnh của ảnh đó), "start": giây hoặc {"say": ...}, "until", "kind": "underline" \| "highlight" \| "box", "grow", "colour"}`; vẽ sau khi hai nửa vào chỗ, cắt theo nửa của nó), `sources` (hai chuỗi nguồn, nửa trái và nửa phải: mỗi chuỗi một dòng nguồn riêng giữa nửa của nó; lint chấp nhận nguồn `"A | B"` khi có cả hai dòng) |
| FX-07, FX-09, FX-10 | `panel` (`false`: chỉ chữ, không khung giấy, không vòng nhịp, VK-81; dùng cho chữ số mờ trên nền đen), `lines`, `span`, `y` (tâm thẻ, phần của chiều cao: FX-07 0.26, FX-09 0.62, FX-10 0.5), `size` (cỡ chữ: 54, 66, 60), `opacity` (0 đến 1, mặc định 1: độ mờ cả thẻ), độ mờ từng dòng `{"text": "...", "style": "body", "opacity": 0.4}`, `emphasis` (VK-80: `[{"text": "TWO COMRADES", "at": {"say": "two comrades"}}]`, `at` là giây hoặc cụm lời; từ lúc đó cụm đổi màu nhấn và hết mờ, cụm phải có trong chữ của thẻ); `column` (`"left"`, `"right"`, `"full"` hoặc `[trái, phải]` là phần chiều ngang khung: thẻ nằm giữa cột đó, chữ tự xuống dòng trong cột và giữ cỡ chữ như thẻ toàn khung; hai thẻ `left` và `right` đứng cạnh nhau, mỗi thẻ có `source` riêng với `source_column`) |
| FX-08 | `camera`, `points`, `draw_seconds` (kiểu hành trình camera cũ); hoặc kiểu tấm nhãn bản đồ (`style: "plate"` hoặc `window`, VK-72): `window` (`[lon0, lon1, lat0, lat1]`), `border_policy` (`"none"` cho AMN-8, `"dashed"` cho AMN-13, D-108), `places` (danh sách `{"name", "note", "lon", "lat", "side", "tier"}`; `tier`: `major` mặc định, `minor`, `sea` cho tên biển không chấm; `note` là dòng nghiêng nhỏ dưới tên địa danh trên kiểu `vellum`), `route` (danh sách `[lon, lat]`), `rivers`, `fig`, `title`, `subtitle`, `footer`, `source`, `graticule`, `scale_bar`, `map_box`, `route_label` (chú giải của đường nối, ví dụ `"TUYẾN ĐƯỜNG TRUYỀN"`), `push` (kéo gần với số dương, kéo ra với số âm lớn hơn −1; dùng −0.1 để kéo ra cùng các vùng sáng), `zoom_from` (`[lon0, lon1, lat0, lat1]`: trên kiểu tối tự động dựng bản đồ Master 3K có bóng đổ địa hình + đường đồng mức thềm lục địa và kéo camera tràn khung từ `zoom_from` ra `window` kèm tia sáng sao chổi `FX-18` và tiêu đề HUD trên màn hình), `route_span` (`[start, until]` giây hoặc mốc `say` để vẽ dần đường nối/tia sáng), `relief` (`true` mặc định), `fill` (`true`: bản đồ tràn cả khung 16:9, không tấm viền, nhãn trục nằm trong mép trên và trái), `descend_from` (`[lon0, lon1, lat0, lat1]` rộng: cú hạ từ khung rộng, ví dụ Đông Nam Á, xuống `window` trong `span`; tên địa danh hiện dần khi gần tới), `tracks` (danh sách `{"points": [[lon, lat], ...], "kind": "arc"\|"line"\|"curve", "style": "default"\|"gold"\|"dark"\|"dashed", "label", "bend"}`: `arc` hai điểm cung cong, `line` đường gấp khúc, `curve` đường cong trơn Catmull-Rom; `gold`/`dark`/`dashed` tô kiểu vellum cổ), `legend` (danh sách `{"style": "gold"\|"dark"\|"dashed"\|"sphere", "label"}` vẽ hộp chú giải góc dưới phải trên kiểu `vellum`), `zones` (danh sách `{"lon", "lat", "radius_km", "label", "colour", "start", "until"}`: màu RGB và hai mốc giây hoặc `say` tùy chọn; dùng `push` âm khi cần kéo ra cùng vùng sáng), `regions` (danh sách đa giác hành chính `{"name", "rings"` hoặc `"points", "colour", "border_colour", "border_width", "fill_alpha", "dashed", "label", "label_lon", "label_lat", "start", "until"}`, VK-89), `region_datasets` (danh sách tên tệp `.geojson` cục bộ trong thư mục dự án hoặc `tools/vidkit/cache/natural_earth/`, VK-89), `region_styles` (từ điển `{"*": {...}, "<Tên tỉnh>": {...}}` ghi đè màu/nhãn theo tên vùng), `region_name_prop` (tên thuộc tính GeoJSON lấy tên vùng, mặc định `"name"`), `land_dataset` (tệp GeoJSON đường bờ biển nền, mặc định `"ne_50m_land.geojson"`; dùng `"vn_seasia_10m_land.geojson"` cho độ phân giải `10m` đồng bộ tỉnh), `border_dataset` (tệp GeoJSON biên giới quốc gia nền, mặc định `"ne_50m_admin_0_boundary_lines_land.geojson"`; dùng `"vn_seasia_10m_borders.geojson"` đồng bộ GADM/NE 10m), `look` (`"paper"`, `"dark"`, `"glass"`, `"vellum"`: `"glass"` cho kính chiến thuật; `"vellum"` cho vellum mực cổ `[243, 226, 196]` + biển xám ô-liu `[168, 163, 150]` + vân nổi địa hình + vùng hổ phách), `tilt` (`false` tắt nghiêng của kính; bản đồ `fill` phủ kín cả khi nghiêng; kính quét sáng và có bụi nhẹ trong cú hạ), `label_scale` (1.0; nhân cỡ tên địa danh, nhãn tuyến, nhãn trục và thước tỉ lệ tới 1.25: dùng 1.5 trở lên cho điện thoại), `subtitle_top` (ví dụ `0.76`, phần chiều cao khung: hộp bản đồ, nhãn trục và thước tỉ lệ nằm trên mép này, phụ đề mặc định kết thúc ở 0.84; bỏ khóa này thì bố cục cũ), `border_colour` (`[r, g, b]`, màu nét biên giới `border_policy: "dashed"`, VK-87), `border_width` (độ dày nét biên giới, VK-87) |
| FX-15 | `entries`, `figure`, `span`, `cursor` (`[bắt đầu, hết]` giây hoặc `{"say": ...}`: con trỏ sáng chạy dọc đường từ mốc đầu tới mốc cuối, mốc chưa tới thì mờ, tới thì sáng, VK-81) với `orientation: "horizontal"` để chạy trái sang phải, mặc định dọc; hoặc kiểu thước không dùng `cursor` hay `orientation` (`style: "ruler"` hoặc `start_year`, VK-71): `start_year`, `end_year`, `title`, `fig`, `subtitle`, `footer`, `events` (mỗi sự kiện `{"year", "label", "note", "level", "side"}`), `dimensions` (`{"start", "end", "label"}`), `silences` (`{"start", "end", "label"}`), `break` (`{"after", "resume"}`), `major_step`, `minor_step`, `y`, `span` |
| FX-16 | `pictures` (ảnh trên, ảnh dưới), `focus` (hộp của ảnh trên), `cells` (mỗi ô `{"box", "label", "at", "margin"}`: `at` là giây hay cụm lời), `columns` (2), `split` (0,5: phần chiều cao cho ảnh trên), `slide` (0,4), `push`, `margin`, `span`, `since` (giây tính chuyển động đẩy của ảnh trên, mặc định đầu `span`: đặt 0 khi nối sau một FX-06 để ảnh trên không nhảy lại cỡ ban đầu) |
| FX-17 (đoạn phim & chuỗi đồ họa PNG, VK-63, VK-91) | `clip` (VA ID trong `clips` hoặc trong bảng `motions` ở đầu `scenes.json`), `from` (giây trong clip, mặc định 0), `span` (độ dài đoạn phát, nhân `speed`), `speed` (1), `fit` (`cover` hay `contain`), `focus` (`[x, y]`, 0 đến 1, mặc định giữa), `push` (đẩy chậm mỗi giây), `grain` (hạt phim 0 đến 1), `vignette` (tối bốn góc 0 đến 1), `fade` (giây mờ vào ra, một số hay `[vào, ra]`), `seed`, `transparent` (`true`: giữ kênh alpha thẳng `RGBA` từ chuỗi PNG để ghép đè lên lớp nền dưới, VK-91), `map` (`{"layers": [...], "names": [...]}` cho bản đồ động kiểm `MapPolicy`), tùy chọn `rect` (`[x0, y0, x1, y1]` tỉ lệ `0..1` để hiện clip thu nhỏ ở góc khung) và `border` (`true` mặc định, viền mảnh màu nhấn); clip `.mp4` được cắt một lần vào `build/footage/`, còn mục `motions` (`{"VA-M1": {"component": "HistoricalMap", "alpha": "opaque"\|"straight_rgba", "props": {...}}}`) được kết xuất thành chuỗi PNG không suy hao kèm `bridge-manifest.json` trong `build/motion_cache/` (VK-91, VK-92). **Best practice khi khai `HistoricalMap`:** (1) tránh đặt `source_y` vào thanh tua đáy YouTube (`0.89..1.00`), ưu tiên khoảng trống đỉnh giữa (`source_y: 0.042`, `source_column: [0.39, 0.81]`) và giữ đáy `legendBox` ở `y1 ≤ 0.85`; (2) nâng `labelOffset` vượt trên cung nhánh `r_network` với các trạm 3–4 dòng, đặt `tone: "sea"` cho trạm nằm trên mặt biển tối (`KYUSHU`); (3) đồng bộ `endAt` giữa `r_main`/`r_network`, gán `motifProgressRange` gọn vào đúng đoạn biển/sa mạc trống; (4) thêm `"fade": [0.35, 0]` (chồng `span` lớp nền trước +`0.35 s`) khi cắt từ cảnh tối sang bản đồ vellum sáng; (5) truyền `reliefAsset`/`reliefBounds` trong `props` nếu bản đồ nằm ngoài vùng Á–Âu (`ne_50m_sr_eurasia.png`) |
| FX-18 (đường đi trên sa bàn, VK-66) | `camera` (camera của cảnh, như FX-02), `picture` (chỉ cần khi có `snap`), `tracks`: mỗi đường có `points` (`[[x, y], ...]` điểm ảnh của ảnh), `start`, `until` (giây hay `{"say": "..."}`), `kind` (`trail` tàu, đường dài dần và giữ lại; `shot` ngư lôi, đoạn sáng ngắn chạy rồi mờ), `colour` (`[r, g, b]`, mặc định màu nhấn của gói), `width` (5), `head` (bán kính chấm đầu, 8; 0 là không chấm), `linger` (giây mờ sau khi tới nơi, 2, chỉ cho `shot`), `tail` (phần chiều dài đoạn sáng sau đầu, 0.35), `snap` (phần chiều rộng ảnh, ví dụ 0.012: đặt điểm lên đúng nét in của ảnh, kể cả nét đứt); đặt sau lớp FX-02 của cùng camera |
| FX-19 (thẻ nguồn, VK-70) | `category` (`testimony`, `record`, `photo`, `today`), `text` (chi tiết nguồn), `country` (nước xuất xứ), `badge` (nhãn loại nguồn, mặc định theo category), `y` (0.08), `x` (vùng an toàn trái), `size` (36, CR-2 đảm bảo cỡ chữ tối thiểu) |
| FX-20 (dòng định vị, VK-70) | `text` (địa danh và thời gian), `align` (`center` hoặc `left`), `y` (0.12), `x`, `size` (42, CR-2 đảm bảo cỡ chữ tối thiểu) |
| FX-22 (chú thích hiện vật, VK-74) | `name`; tùy chọn `lines` (các dòng bên dưới tên: bảo tàng và thành phố, số hiệu, nguồn ảnh), `span`, `top` (0.105, phần chiều cao khung của vạch trên cùng); chữ trơn ở lề trái, không hộp; đặt cạnh vật thể: `at` (`[x, y]`, phần chiều ngang và dọc khung: điểm mà `align` chọn mép của khối chữ đặt vào), `align` (`"left"` mặc định, `"right"`, `"center"`), `size` (cỡ chữ tên trên khung tham chiếu, 72; dòng dưới 60% cỡ đó; tính theo bề ngang khung nên điện thoại đọc được); khối chữ được đẩy vào trong vùng an toàn trái và phải và cách mép trên và dưới 4% chiều cao; không có `at` thì giữ kiểu góc trái cũ |
| FX-23 (mini map, VK-75) | `camera` (camera của cảnh, như FX-02) hoặc `view` (`[x0, x1]` điểm ảnh: khung cố định đánh dấu một đoạn, không cần camera), `picture` (ảnh dài cần thu nhỏ); tùy chọn `labels` (hai tên: đầu trái, đầu phải của dải), `span` (nơi mini map hiện; bên ngoài là tắt), `width` (0,8, phần chiều rộng khung), `top` (0,078, phần chiều cao khung của mép trên dải), `align` (`"center"` mặc định, `"left"`, `"right"` để đặt sát lề an toàn); khung vàng đi theo camera |
| FX-24 (gạch chân & tô sáng tài liệu, PRO-006) | `camera` (camera của cảnh; **bỏ trống** thì `box` của mỗi dấu là phần khung hình `[x0, y0, x1, y1]` từ 0 đến 1, dùng cho clip hay thẻ không có ảnh để chỉ, VK-81; `kind: "ring"` là vòng elip khoanh `box` kèm vòng vọng lan ra mỗi 1,4 giây), `marks` (danh sách đánh dấu, mỗi mục có `box`: `[x0, y0, x1, y1]`, `start` giây hoặc `{"say": "..."}`, tùy chọn `until`, `kind`: `"underline"` \| `"highlight"` \| `"box"`, `grow`: 0,35, `colour`), tùy chọn `dim` (0..1 làm tối nền ngoài), `edge` (0,3) |
| FX-25 (chớp sáng nhịp pháo, PRO-006) | `bursts` (danh sách giây hoặc `{"say": "..."}` cho từng đợt nổ), tùy chọn `peak` (0,55), `decay` (0,45 giây), `center` (`[0.5, 0.45]`), `colour`, `edge` (0,1); **chớp trên chân trời** (VK-81): `horizon` (phần chiều cao khung, ví dụ 0,6) đổi quầng toàn khung thành chớp nhỏ thấp tại `spots` (phần chiều rộng, mặc định năm điểm), mỗi đợt nổ thắp `salvo` điểm kế nhau (2), `size` (0,07 phần chiều rộng), `label` (mặc định `Illustration of gunfire flashes, not footage`, vẽ suốt khoảng chiếu; hoặc `Minh họa chớp pháo, không phải tư liệu`; chỉ hai câu trên được hỗ trợ, `null` và giá trị khác báo lỗi. Đặt FX-26 trước FX-25) |
| FX-26 (chỉnh màu đêm, VK-81) | `span`; tùy chọn `darken` (0,55: độ tối), `desaturate` (0,75: bớt màu), `tint` (`[120, 160, 255]`), `tint_strength` (0,35), `edge` (0,5). Đặt ngay sau ảnh cần chỉnh và trước thẻ, dòng định vị hoặc minh họa. Dòng nguồn tự sinh của ảnh ngay trước FX-26 được vẽ trên ảnh đã chỉnh |
| FX-27 (vòng sonar, VK-81) | `span`; tùy chọn `center` (`[0.5, 0.5]`), `rings` (3), `period` (2,6 giây một vòng), `max_radius` (0,4 phần chiều rộng khung), `colour`, `peak` (0,7), `width` (5), `edge`. Không cần ảnh hay camera: đặt trên thẻ chữ hay nền tối |
| FX-28 (lưới ô, VK-81) | `total` (số ô, 59), `lit` (số ô sáng, rải đều, hoặc danh sách số thứ tự ô tính từ 0), `first` (giây ô đầu sáng, 1,0; hay `{"say": ...}`), `step` (0,7 giây giữa hai ô), `box` (`[0.1, 0.16, 0.9, 0.74]` phần khung), `colour`, `gap` (0 ≤ gap < 1), `grow` (giây, 0 là sáng ngay), `edge`. Vị trí ô sáng không mang nghĩa (chỉ đếm): ghi điều đó ở dòng chữ của cảnh |
| FX-29 (tiêu đề điện ảnh) | `title` (chuỗi tiêu đề chính), `eyebrow` (nhãn tập phía trên), `subtitle` (phụ đề phía dưới), `x`, `y`, `size`, `edge` (màn hình tựa 2.39:1 có letterbox, viền đồng mảnh và chữ serif căn giữa) |
| FX-21 (thẻ kết hồ sơ, VK-73) | `title`; tùy chọn `eyebrow`, `subtitle`, `fields` (danh sách `[nhãn, giá trị]`), `museum`, `credit`, `promise` (dòng cam kết của kênh), `follow` (chữ trên thanh Follow), `bottom` (0.93, phần chiều cao khung của đáy thanh); chữ ≥ 40 px dọc, ≥ 32 px ngang |
| FX-14 (phụ đề) | tự thêm theo kiểu phụ đề; `highlight` tô từ đang nói |

  **Dòng nguồn đặt riêng (VK-16).** Mục nào cũng có thể kèm `source_y` (phần chiều cao khung, đặt dòng `source` của mục ở đó thay vì `source_y` của giao diện: dùng cho trang tài liệu có dòng chữ đầu sát mép trên) và `source_column` (`"left"`, `"right"` hoặc `[trái, phải]`: dòng nguồn nằm giữa cột đó, thu nhỏ rồi xuống dòng nếu cần). Cảnh có thể kèm `source_y` và `source_column` cho dòng `source` của cả cảnh.

  Một mục có thể kèm `"map": {"layers": [...], "names": [...]}` ghi điều bản đồ vẽ, để gói ngách kiểm chính sách bản đồ; nếu gói đặt `map.declare_for` (ví dụ `["FX-08"]`), hiệu ứng đó bắt buộc khai báo, quên là lỗi `MAP-UNDECLARED`.
- **`$lang` dùng cho mọi giá trị**, không chỉ chữ: danh sách, con số và cả mốc thời gian của một khóa camera hay của một ô (video 06: thứ tự lời khác nhau giữa tiếng Anh và tiếng Việt nên ô và khóa camera của SC-2, SC-5 có mốc riêng cho từng ngôn ngữ; `map.layers` cũng khác nhau, D-084). Dấu gạch dài (— hay –) tách từ khi tìm cụm lời.
- **Hai ngôn ngữ một dòng thời gian:** dự án thứ hai đặt `inputs.scenes` trỏ vào tệp này; chữ khác nhau viết `{"$lang": {"en": ..., "vi": ...}}`; `lang` ghi ngôn ngữ các cụm `say` đang viết; cụm `say` đổi sang tiếng của giọng qua `phrases.<ngôn ngữ>` (thiếu cụm là lỗi nêu cảnh).
- **Thẻ che hình:** hạ `size` (35 đến 40) và đặt `y` vào vùng ít chi tiết (chân đế, nền), tránh vùng phụ đề (khoảng 0.8 của chiều cao) và dòng nguồn (0.05). Một thẻ nhiều đoạn viết nhiều dòng, `"---"` là đường kẻ, dùng được nhiều lần.
- **Khóa camera theo lời phải đúng thứ tự (VK-62):** hai cụm đọc cách nhau chưa đến một giây thì `plus` âm của cụm sau dễ rơi trước `plus` dương của cụm trước; kit báo lỗi nêu cả hai khóa thay vì sắp xếp lại. Cho camera đứng lại ở một chi tiết cho tới khi từ đó đọc xong rồi mới sang chi tiết kế (`plus` của khóa rời đi lớn hơn).
- **Credit của từng ảnh và nền (VK-16):** một mục lớp có `source` thì dòng nguồn của khoảng đó là chữ ấy (thay cho `source` của cảnh, có thể để trống); FX-01 có thêm `backdrop` (`[r, g, b]`, màu quanh ảnh) và `max_zoom` (đẩy chậm dừng ở mức này, tránh cảnh dài cứ phóng mãi).
- **Hiện chi tiết theo lời (VK-58):** trong một cảnh, mỗi chi tiết là một lớp có `span` theo cụm lời (`{"say": ..., "plus": ...}`): một dãy lớp FX-06 đổi hộp `boxes`, hoặc một camera `main` có khóa theo cụm kèm FX-03 rọi từng chi tiết. Lớp FX-06 nào cũng trượt vào lại từ đầu (`slide`); muốn đổi nhẹ thì dùng camera và FX-03.
- Hộp camera và hộp hiệu ứng tính bằng điểm ảnh của ảnh gốc. Chỉnh bằng `video-frame --at ...` rồi dựng cả video.

## 5. Lỗi thường gặp
| Thấy | Nghĩa là | Làm |
| :--- | :--- | :--- |
| `the niche X has no pack` | ngách chưa có `pack.json` | tạo `Docs/Niches/X_<tên>/pack.json` |
| `found N pauses for M sentences` | giọng đọc liền, ít khoảng nghỉ hơn câu | hạ `--min` hay nâng `--noise`, hoặc nghe lại giọng |
| lỗi nêu tên cảnh và khóa | `scenes.json` thiếu khóa, tên ảnh, camera hay tiếng động sai | sửa theo lời nhắc `fix:` |
| `MANIFEST-STALE` | đầu vào đổi sau lần dựng | `video-make` lại |
| `LINT-STILL`, `LINT-SOURCE-LINE`... | quy tắc lint của ngách bắt | thêm chuyển động, dòng nguồn... hoặc ghi lý do rồi chỉnh gói |
| hàng `REVIEW` của `video-review` | cần người xem | mở tờ ghép và nghe thử |
