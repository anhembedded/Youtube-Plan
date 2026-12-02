# vidkit — Cách dùng (cho người và cho AI làm video)

**Dành cho:** ai cần làm hoặc dựng lại một video bằng bộ công cụ, không cần sửa mã. Muốn sửa mã: xem [skill `develop-vidkit`](../../../.agents/skills/develop-vidkit/SKILL.md) và [SAD](SAD.md). Thuật ngữ: [Vocabulary §4](../../../Docs/VOCABULARY/README.md#4-thuật-ngữ-bộ-công-cụ-dựng-video-vidkit).

> Mới bắt đầu? Làm theo [TUTORIAL](TUTORIAL.md) với dự án mẫu trước.

## At a glance
- **Việc:** từ kịch bản, giọng, phụ đề, ảnh và tiếng động của một video, một lệnh `video-make` kiểm đầu vào, làm phụ đề nếu cũ, dựng video, kiểm chất lượng và ghi manifest.
- **Cần có:** Python 3.12 trở lên, Pillow, OpenCV + NumPy (bắt buộc cho `--quality final`, D-146), ffmpeg và ffprobe trên PATH, font Be Vietnam Pro trong `Docs/Resources/Fonts` (hoặc font của ngách).
- **Đã kiểm:** Windows của owner (RTX 3060, RAM 15,37 GiB, ngày 2026-11-29 tại [EPIC-025C](../../../Tasks/epics/EPIC-025_vidkit-preview-profile-and-gpu-pipeline/completed/EPIC-025C_benchmark-and-review-pipeline.md)), Linux, và CI GitHub (chỉ Pillow + ffmpeg, sau EPIC-028A).
- **Giới hạn:** `scenes.json` viết tay (mở rộng qua `video-describe` và tách tệp ở EPIC-029); chữ trên hình của bản tiếng Việt phải tự cung cấp qua `$lang`; có bộ nhớ đệm chuyển động (`build/motion_cache`) và hồ sơ `--quality preview` (480p @ 10 fps): dựng `VP-022_en` (490,1 s) mất `270,5 s` đệm lạnh và `57,1 s` đệm ấm (Windows, RTX 3060, 2026-11-29, [EPIC-025C](../../../Tasks/epics/EPIC-025_vidkit-preview-profile-and-gpu-pipeline/completed/EPIC-025C_benchmark-and-review-pipeline.md)).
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
| `video-doctor [--project <dự án>] [--repo <gốc>] [--json]` | kiểm máy này có đủ thứ vidkit cần: Python, Pillow và `raqm`, ffmpeg, ffprobe, OpenCV (tùy chọn), Node.js, `node_modules`, `components.json` và `render_bridge.mjs` của Remotion, bộ mã hóa H.264, kèm phông của gói ngách khi có `--project`; mỗi hàng `ENV-n` là `PASS` (kèm phiên bản), `FLAG` (thiếu thứ bắt buộc, cách sửa nằm trong hàng) hay `INFO` (thiếu thứ tùy chọn: OpenCV, và Node.js với `node_modules` của Remotion vì chỉ dự án có `motions` cần, D-193); thoát 1 khi có `FLAG` (VK-111); chạy ngoài repo (không `--repo`) vẫn kiểm máy, các hàng tệp Remotion (`ENV-8` đến `ENV-10`) là `INFO` "unknown" (TASK-024) | đầu phiên làm việc, trước khi dựng; hàng `ENV-3` thiếu `raqm` là lý do ảnh vàng hỏng và chữ có dấu xếp khác |
| `video-check <video\|dự án>` | đầu vào, sổ tài sản `VA-nn`, gói ngách, manifest còn khớp không | báo `MANIFEST-STALE` khi giọng, phụ đề, kịch bản, `scenes.json` hay `project.json` đổi sau lần dựng |
| `video-frame <dự án> (--at 12.5 40 \| --from A --to B (--every S \| --count N) \| --scene SC-n... \| --join SC-n) [--scale F] [--sheet] [--info [--no-image]] [--compare <tệp cảnh cũ>] [--max-frames 60] [--accel <auto|fast|pillow>] [--scenes <tệp>] [--json]` | vẽ vài khung ra PNG, không dựng cả video: theo giây, theo khoảng và bước, theo cảnh (mặc định 3 khung: đầu, giữa, cuối) hay qua chỗ nối hai cảnh (chuyển cảnh hay cắt thẳng ±0,5 giây); `--scale` thu nhỏ; `--sheet` ghi một tờ ghép `build/frames/sheet_01.png` có nhãn giây và cảnh trên từng ô (`outputs` kind `sheet`); vượt `--max-frames` là lỗi (VK-106); hai cách chọn giây cùng lúc là lỗi của dòng lệnh (thoát 2); `--to` không có `--from`, `--every` không có `--from`, hay `--count` đi với `--at` là lỗi kèm cách sửa, không bị bỏ qua (TASK-024); `--info` thêm khóa JSON `frames` (mỗi giây: cảnh, các lớp đang hiện với `fx`, loại, chữ, hộp `[x0, y0, x1, y1]` điểm ảnh và `pointer` dạng `scenes.json#/scenes/0/layers/2` tới chỗ viết trong tệp cảnh, nhãn của bản đồ, phụ đề với `burned`); hộp phụ đề là mực chữ, bóng đổ rộng thêm tới 3 điểm ảnh; `--no-image` chỉ lấy dữ liệu, không ghi PNG (VK-107); `--compare <tệp cảnh cũ>` vẽ cùng các giây từ tệp cảnh cũ và từ tệp của dự án (dùng chung mọi cờ chọn giây; không dùng cùng `--scenes` hay `--sheet`), ghi một tờ hai cột `cũ | mới` (nhãn `12.5s SC-3 old`, `12.5s SC-3 new diff 3.2`; mỗi trang 8 hàng, giây nhiều thì nhiều trang) và thêm `frames[].diff` `{mean, changed}` (độ lệch tuyệt đối trung bình 0 đến 255 trên ba kênh, tỉ lệ điểm ảnh khác nhau ở bất kỳ kênh nào, ngưỡng 0; hai bản giống nhau cho 0; đo sau khi thu nhỏ theo `--scale`, nên số phụ thuộc `--scale`; cảnh ở cả hai cột lấy tên từ bản mới); giây ngoài độ dài bản cũ là lỗi. Lấy bản cũ: dự án một tệp `git show <commit>:<đường dẫn>/scenes.json > cu.json`; dự án tách `include` thì `git worktree add <thư mục> <commit>` rồi `--compare <thư mục>/.../scenes.json` (VK-109) | để chỉnh hộp camera, nhanh; xem cả đoạn bằng một ảnh |
| `video-scene <dự án> SC-2 [SC-5 ...] [--json]` | dựng **riêng các cảnh đã chọn** ra clip ngắn có tiếng, `build/scenes/<tên dự án>_SC-n.mkv` (khoảng 1 phút cho cảnh 20 giây, so với 6 đến 8 phút cả video) | để owner xem cảnh vừa đổi trước khi dựng cả video; không đụng tới video đầy đủ, `build-manifest.json` hay bản rà soát; chất lượng nháp (`--quality final` để dựng đẹp); tên cảnh viết như trong kịch bản |
| `video-subtitles <dự án> [--force] [--accept] [--clips thư mục] [--longest-pauses SC-n ...] [--json]` | làm SRT từ giọng và kịch bản khi tệp cũ hơn. Với `--clips` (giọng ghép bằng `video-join-voice`): mỗi cảnh được căn riêng trong chỗ clip của nó, nên khoảng nghỉ giữa câu (sau dấu phẩy) không làm lệch các cảnh sau; cần cùng `--scene-gap`, `--before-last`, `--lead`, `--end` với lúc ghép, nếu độ dài giọng không khớp thì dừng. `--longest-pauses` cho cảnh mà ghi chú báo sai vì giọng cũng nghỉ ở dấu phẩy: kết câu là các khoảng nghỉ dài nhất của cảnh | có ghi chú "nghe lại" thì không ghi cho tới khi `--accept` |
| `video-next <dự án hay thư mục video>` | **Bắt đầu từ đây.** In giai đoạn hiện tại của từng dự án và việc kế tiếp (kèm lệnh `RUN:` khi có công cụ làm, hoặc việc của người: viết, thu giọng, nghe) | chỉ đọc, không sửa tệp |
| `video-sound <dự án> [--scenes <tệp>] [--under-margin <dB>] [--json]` | dựng cảnh không vẽ, trộn âm thanh ba lần vào `build/sound/` (`<tên>_all.wav` chuẩn hóa như `video-build`; `_voice.wav` và `_music.wav` không chuẩn hóa, để giữ chênh lệch thật) rồi in một bảng theo cảnh: độ to (LUFS) và đỉnh mẫu của tệp đủ, mức trung bình của giọng và nhạc, hiệu hai mức (`voice_over_music_db`), các khoảng lặng, các cue nghe được; JSON khóa `sound` `{scenes: [{scene, start, end, lufs, peak_dbfs, voice_mean_db, music_mean_db, voice_over_music_db, silences, cues: [{file, kind, start, end, gain_db}]}], whole: {lufs, peak_dbfs}}`. Một cue không có `seconds` và không lặp kết thúc khi tệp của nó hết (độ dài hỏi ffprobe), nên một tiếng động ngắn chỉ hiện ở cảnh nó thật sự phát; cue lặp hay không đo được độ dài thì chạy đến hết video. Loại của cue theo tệp (giọng là `project.voice`; nhạc là `project.music` hay tệp `<id>_...` của một mục `music`; tiếng động là tệp `<id>_...` của một mục `sfx`), không theo thư mục. Không đụng video, manifest hay bản rà. `SOUND-UNDER` (cảnh có giọng và nhạc mà giọng chỉ hơn nhạc dưới cận dưới của `bed_below_db` trừ biên `--under-margin`, mặc định 6 dB) và `SOUND-SILENCE` (khoảng lặng ≥ `silence_seconds` của hồ sơ rà trong cảnh có giọng) là cảnh báo, thoát 0 (VK-110) | trước khi dựng bản cuối, để kiểm âm thanh khi không nghe được; `lufs` cả video lệch hàng `AU-1` của `video-review` dưới 1 LU (đo trên `VP-021_en`: 0,2 LU, nhưng so với bản dựng ngày 2026-11-27 trộn từ tệp cảnh cũ hơn, không cùng đầu vào) |
| `video-pacing <dự án> [--json]` (VK-65) | nhịp của giọng so với dấu nhịp trong kịch bản: bảng từng cảnh (giây, số hơi thở, hơi thở mỗi phút, đoạn nói liền dài nhất) và các dòng `FLAG` `PACE-SHORT`, `PACE-LONG`, `PACE-RUN`, `PACE-MARK`; thoát 1 khi có phát hiện | chạy sau `video-subtitles` khi đã có giọng; dấu nhịp ghi trong ô lời của kịch bản (`[nghỉ ngắn]`, `[nghỉ vừa]`, `[nghỉ dài]`, `[lặng]`, đặt sau chữ cuối của câu); số giây từng loại và giới hạn nằm ở `pacing` của `pack.json` (giá trị thử, chỉnh bằng tai); không sửa tệp nào |
| `video-join-voice <dự án> [--clips thư mục]` | ghép các clip giọng theo cảnh (`SC-1.mp3`, `SC-2.mp3`...: một tệp cho mỗi cảnh của kịch bản) thành một tệp giọng WAV của video (mặc định cạnh tệp giọng của dự án, đuôi `.wav`); khoảng nghỉ giữa cảnh theo gói ngách | sau đó đặt `inputs.voice` của dự án vào tệp WAV và chạy `video-subtitles`; clip không bị cắt hay sửa |
| `video-retime <dự án> [--drop 15,16] [--sentence-gap ...]` | cắt giọng theo câu, nối lại với khoảng nghỉ chọn được | ra WAV, đầu vào không đổi; làm phụ đề lại sau đó |
| `video-build <dự án> [--lint-only] [--quality preview\|sample\|final] [--audio-only] [--estimate-only] [--json]` | dựng cảnh, lint, trộn, dựng, kiểm tệp; trước khi vẽ in `estimate: about N s (history)` (hay `estimate: none yet` khi chưa có lần dựng nào cùng mức, bộ mã hóa và cỡ khung) và ghi khóa JSON `estimate` `{seconds, method, parts}` (`seconds` là `null` khi `method` là `none`); trong lúc vẽ, sau 5% số khung, mỗi dòng tiến độ thêm `about N s left` theo tốc độ đo thật (D-195); sau khi dựng xong thêm một dòng vào `<đầu ra của dự án>/run-times.jsonl` (`quality`, `workers`, `encoder` thật, `frames`, `size`, `phases` đúng tên các dòng `phase ...`) | `--estimate-only` in ước lượng rồi thoát 0, không dựng chuyển động và không ghi tệp nào (cả `video-make --estimate-only`: chỉ kiểm đầu vào rồi ước lượng, không làm phụ đề, rà hay manifest). `history`: lần dựng gần nhất cùng `quality`, `encoder` và cỡ khung, mỗi pha nhân tỉ lệ số khung (`render and encode` còn nhân tỉ lệ số tiến trình); không còn ước lượng bằng khung vẽ thử: nó lệch đến vài lần (TASK-024, D-195) (VK-112). Dùng để chọn mức chất lượng trước khi chạy lâu; số ước lượng không phải số đo. `--lint-only` nhanh (khoảng 30 giây); `--audio-only` trộn lại âm thanh và remux giữ nguyên luồng H.264 của bản `.mkv` đã có (VK-85); bị từ chối khi phần phụ đề trong hình đã đổi (VK-104) |
| `video-cutout <ảnh hoặc thư mục>... --out <thư mục> [--model birefnet-general] [--erode PX] [--no-defringe] [--crop-margin PX] [--contact-sheet tệp] [--background R,G,B] [--force] [--json]` (VK-93) | tách nền hiện vật bảo tàng ra `<tên>-cutout.png` (RGBA), kèm `cutout-report.json` và tờ đối chiếu `contact-sheet.png` | cần nhóm tùy chọn: `python -m pip install "rembg[cpu]" pymatting numpy`; lần đầu `rembg` tải model (khoảng 1 GB) vào thư mục đệm của người dùng, không vào Git. **Xem từng hàng của tờ đối chiếu** trước khi đưa ảnh vào `scenes.json`; pixel đục giữ nguyên ảnh gốc, không có điểm ảnh nào được tạo thêm trên hiện vật. Chỉ nhận ảnh 8 bit không trong suốt (16 bit, CMYK bị từ chối); đầu ra 8 bit. Ảnh xám ra PNG xám có kênh alpha (`LA`), giữ hồ sơ màu. **Giới hạn đã thấy (2026-11-29), không có cảnh báo tự động:** chốt và thanh đỡ mảnh có thể còn lại (VA-18), mép vỡ răng cưa có thể bị làm trơn vì mặt nạ của model chỉ 1024 điểm ảnh (VA-09). Cần nhiều RAM: đỉnh đo khoảng 19 GiB bộ nhớ cấp phát (7,4 GiB working set) trên máy 15,4 GiB |
| `video-bench <dự án> [--profile-only] [--sweep-workers 1,2,4...] [--every-k K] [--override-size WxH] [--override-fps FPS]` (VK-79) | đo tốc độ chuẩn hóa lặp lại được: ms/khung trên 1 tiến trình, thời gian từng lớp hiệu ứng, chuyển đổi byte RGB, và co giãn đa tiến trình | xuất bảng Markdown hoặc JSON; không ghi vào thư mục dự án (lệnh tắt: `bench`) |
| `video-review <video.mkv> [--project <dự án>] [--srt f] [--niche N] [--json]` | bảng kiểm `AU-`, `VI-`, `MO-`, `TX-`, `DL-` và tờ ghép từng giây | `--project` thêm `DL-2` đến `DL-5` và `VO-1`; không có thì chỉ `DL-1` (VK-105) |
| `video-scenes-split <dự án> [--dir scenes] [--layout flat\|folders] [--force] [--repo <gốc>] [--json]` (VK-99, VK-102) | tách `scenes.json` thành một tệp mỗi cảnh dưới `<dir>/` và thay bằng `include`; `--layout folders` ghi `<dir>/<cảnh>/scene.json` (mỗi beat một thư mục) | giữ nguyên khóa khác, không sửa nội dung cảnh |
| `video-describe [MỤC] [--write-docs] [--repo <gốc>] [--json]` (VK-98) | in bảng khóa của một mục (`top`, `scene`, `layer`, ...) hay hiệu ứng (`FX-01`, ...) từ `scene_keys`; `--write-docs` sinh lại hai giản đồ JSON và `fx/KEYS.md` | nguồn sự thật duy nhất về khóa của `scenes.json` |
| `video-storyboard <dự án> [--estimate] [--rate 3.8] [--per-scene 1] [--scenes <tệp>] [--out <thư mục>] [--only SC-n ...] [--previews] [--repo <gốc>] [--json]` (VK-101, VK-102) | dựng tờ khung từng cảnh (`build/storyboard/` hoặc `build/storyboard_estimated/`) không cần giọng, phụ đề hay tệp tiếng động; không đụng manifest hay đầu vào | tờ ước lượng có dải `ESTIMATED TIMING`, chỉ để duyệt bố cục (D-119), không duyệt nhịp; `--only` chỉ vẽ cảnh đã nêu; `--previews` ghi `preview.png` (khung giữa của beat, Git bỏ qua) cạnh mỗi `scene.json` của dự án tách `--layout folders` (không dùng cùng `--scenes`; dự án ngôn ngữ thứ hai dùng chung tệp cảnh ghi đè `preview.png` của cùng thư mục beat); có `--only` thì tờ ghi vào thư mục đuôi `_only` |
| `video-make <dự án> [--audio-only] [--json]` | cả năm bước ở mục 1 | `--audio-only` chỉ trộn lại âm thanh, remux bản `.mkv` đã có, chạy `video-review` và cập nhật manifest (VK-85) |
| `fx-demos` | dựng clip mẫu từng hiệu ứng có tiếng động | xem [danh mục hiệu ứng](fx/README.md) |
| `--json` (VK-100) | in đúng một đối tượng JSON chung (`vidkit: 1`) ra stdout thay cho chữ (D-179), dành cho AI | mã thoát giữ nguyên; lỗi cú pháp `argparse` (mã 2) xảy ra trước khi lệnh chạy nên không có khung JSON |
| `--workers N` | số tiến trình dựng | mặc định số nhân trừ một |
| `--encoder <auto\|cpu\|nvenc\|amf\|qsv>` | chọn bộ mã hóa H.264 (EPIC-014D, D-116) | mặc định `auto`: thử mã hóa 1 khung nhỏ phần cứng khả dụng (`nvenc`, `amf`, `qsv`), an toàn tự lùi về `libx264` (CPU) trên Linux hoặc máy không có card rời; `--encoder cpu` ép chạy CPU đối chiếu ảnh vàng |
| `--accel <auto\|fast\|pillow>` | chọn bộ tăng tốc đồ họa (EPIC-014E, EPIC-016I, D-116, D-146) | mặc định `auto`: dùng bộ lấy mẫu chuẩn `CvCubicSampler` (`cv2.INTER_CUBIC`) và trộn ảnh OpenCV nếu có thư viện; ở `--quality final`, luôn bắt buộc dùng `CvCubicSampler` (báo lỗi nếu thiếu `opencv-python`) bất kể `--accel`; ở `--quality sample`, `--accel pillow` ép chạy thuần Pillow và `auto` tự lùi về Pillow nếu thiếu OpenCV |
| `--quality <preview\|sample\|final>` (VK-94) | `preview`: cạnh ngắn 480, 10 fps, tệp hậu tố `_preview`, **không ghi và không xóa `build-manifest.json`, không làm lại phụ đề đã có**; `sample` (mặc định); `final` | `preview` dùng để xem mạch truyện và nhịp, không dùng để duyệt chữ nhỏ hay chất lượng hình; không dùng chung với `--draft-scale` |
| `--gl <auto\|angle\|swangle\|...\|null>` (VK-96) | backend GL của Remotion | `auto`: `angle` cho `preview` trên Windows và macOS, còn lại `null`. `--gl angle` nhanh hơn ở cảnh Three.js nhưng đổi nhẹ điểm ảnh; lỗi thì tự thử lại với `null` |
| `--motion-cache-gb <GiB>` (VK-95) | trần của `build/motion_cache` sau mỗi lần dựng (mặc định 20) | chỉ `video-build` cả video ở `sample` hoặc `final` dọn (qua `video-make` cũng vậy); chuỗi đang dùng và chuỗi dùng trong một giờ gần nhất được giữ nên đệm có thể tạm vượt trần; thư mục khung đơn `_stills` không tính; `video-bench` không dùng pha chuyển động |
| `--draft-scale <SCALE>` | dựng bản nháp khổ nhỏ (`0 < SCALE <= 1.0`, EPIC-016J) | mặc định `1.0` (đủ khổ); dùng `--draft-scale 0.5` khi cần xem nhanh nhịp và bố cục cắt dựng (chiều rộng/cao luôn làm tròn chẵn). Tệp ra có hậu tố `_draft` (`<tên>_draft.mkv`, `sheets_draft/`), **không ghi `build-manifest.json`** nên `video-next` không coi là đã dựng xong; không dùng chung với `--quality final`. Lưu ý: ở khổ nhỏ hơn, chữ rất nhỏ hoặc chi tiết mảnh có thể mềm hơn bản 1080 × 1920, nên vẫn cần kiểm cuối ở khổ đủ (`1.0`) |

### Đầu ra và phụ đề (VK-103 đến VK-105, D-186)

Mọi video công cụ tạo ra là `.mkv`. Định dạng suy từ `composition`; khung vuông là lỗi.

| Dự án | Chữ trên hình | Track trong `.mkv` | SRT giao trong `build/` |
| :--- | :--- | :--- | :--- |
| Ngang (Long) | Không in, kể cả khi cảnh có `"subtitles": true` | Một, bật sẵn | `<name><suffix>.srt` |
| Dọc (Short) | In theo khóa cảnh `subtitles` | Một, tắt sẵn | `<name><suffix>_CC_youtube.srt` |
| `"delivery": {"speech": false}` | Không | Không | Không |

Chỉ `lang` `en` và `vi` có mã track. Chữ phụ đề không được chứa `<`, `{\`, `\N`, `\n`, `\h`. `DL-4`, `DL-5` cần người mở bằng trình phát; `VO-1` (giọng so kịch bản) công cụ không kiểm.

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
**`project.json`** (giản đồ 1): `id` (`VP-nnn`, bắt đầu tên thư mục), `name`, `niche`, `lang`, `composition` (`width`, `height`, `fps`), `inputs` (`script`, `voice`, `subtitles`, `images`, `sounds`, tùy chọn `register`, `scenes`, `legacy_segments`), `output`, tùy chọn `delivery` (`{"speech": false}`). Đường dẫn tính từ tệp, viết bằng `/`; `repo:` tính từ gốc repo. Số `VP` dùng một lần cho cả repo và được ghi trong `Videos/README.md` của ngách.

**`pack.json`** (gói ngách, giản đồ 1): chỉ ghi điều ngách quyết, phần còn lại lấy mặc định. Các mục: `font_family`, `fonts` (khai phông theo vai trò: `sans`, `sans_bold`, `serif`, `serif_semibold`, `serif_italic`, `display`, VK-68, D-174), `theme`, `lint` (`still_seconds`, `luma_floor`, `source_line`, `text_overlap`, `aspect_ratio`, `map_content`, `footage_fit`, `safe_area` (`{"top", "bottom", "left", "right"}` điểm ảnh của khung tham chiếu: vùng nền tảng che, bật `LINT-SAFE-AREA`; không có mặc định, owner đo), `contrast` (`{"min": số}`, bật `LINT-CONTRAST`; gợi ý 4,5 theo WCAG, chỉ là điểm bắt đầu), `sound_max_offset_db`; quy chuẩn ngách mặc định tắt theo D-076), `review` (ngưỡng kiểm video), `sheet_step`, `subtitles` (`size`, `bottom`, `edge`, `highlight`, giới hạn một phụ đề), `script` (`heading`, `name_pattern`, `column`, `dropped`), `pacing` (`syllables_per_second`, `lead`, `scene_gap`, cùng các ngưỡng nhịp, D-180), `voice` (`noise_db`, `min_pause`, `abbreviations`, `plan`), `join`, `assets.max_image_bytes`, `map` (`forbidden_layers`, `forbidden_names`, `declare_for`), `loudness`, `bed_below_db`, `bed_default_db` (nhạc mặc định dưới giọng, dB), `sfx_gain_db` (cộng vào mọi hiệu ứng âm thanh, dB), `focus_height`, `comment` để ghi nguồn các số. Khóa không ai đọc là lỗi. Ví dụ: `Docs/Niches/AMN-8_Museum-Object-Stories/pack.json`. Thêm ngách mới = thêm một thư mục và một `pack.json`, không sửa mã.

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
  "subjects": {"VA-20b": [[480, 120, 900, 620]]},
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
- **Chậm, đứng hình, chạy ngược, neo thời gian cho footage (VK-134):** trên lớp FX-17 thêm `"freeze": 0.5` (giữ một khung từ giây 0,5 của lớp), `"reverse": true` (chạy ngược đoạn đã mở) hoặc `"time_map": [[0, 0], [2, 1.5], [3, 2]]` (cặp [giây của lớp, giây của clip], tăng dần; trước điểm đầu giữ khung đầu, sau điểm cuối đi tiếp theo tốc độ đoạn cuối). `speed` vẫn dùng như cũ; chỉ khai một trong ba khóa. `video-frame --info` ghi bảng ánh xạ, giây clip và số khung đang hiện. Chạy ngược dùng đoạn clip đã tách khung nên không tốn thêm bộ nhớ ngoài đoạn đã mở.
- **Hạt bụi, tàn lửa, tuyết, mưa (VK-133):** lớp `{"fx": "particles", "preset": "snow", "count": 120, "seed": 7, "region": [0, 0, 1, 0.6]}`; cùng `seed` cho cùng hình. Loại hạt mặc định: `dust`, `embers`, `snow`, `rain`; thêm hay thay loại ở `pack.particle_presets` (`size`, `vx`, `vy`, `sway`, `colour`, `alpha`, `shape` là `dot` hoặc `streak`, `flicker`, `count`). Tối đa 500 hạt (bản xem trước 854 px chỉ vẽ 100 hạt đầu); `--info` in loại, số hạt và hạt giống. Đo ở 1080x1920: 100 đến 500 hạt khoảng 7 ms, ở 480x854 khoảng 0,6 ms.
- **Hiệu ứng ánh sáng và chất liệu (VK-132):** lớp `{"fx": "effect", "effects": ["film-grain", {"name": "glow", "radius": 10}], "strength": 1.0}` chạy các hiệu ứng theo thứ tự lên mọi thứ vẽ bên dưới nó: `glow`, `film-grain` (hạt giống cố định `seed`), `vignette`, `light-sweep` (dải sáng quét qua trong khoảng của lớp), `chromatic-offset`. Tên sai được gợi ý tên gần nhất, số ngoài khoảng nêu khoảng đúng; `--info` in từng hiệu ứng với số của nó. Đo trên khung 1080x1920 (máy thử): glow khoảng 28 ms, grain 12 ms, vignette 6 ms, light-sweep 13 ms, chromatic 7 ms; mặc định tắt.
- **Vẽ dần một đường (VK-131):** mỗi dấu trong `marks` của FX-24 (`kind` là `underline` hoặc `box`) nhận `trim: [đầu, cuối]` (0 đến 1, phần độ dài hiện ra) và `write_on: 0.8` (giây, vẽ từ đầu tới `trim` theo `ease`). `video-frame --info` ghi độ dài đường (px) và phần đã vẽ ở thời điểm `t`. Lỗi `trim` nằm ngoài 0..1 nói cách sửa.
- **Easing có tên cho khóa lớp (VK-130):** mỗi khóa trong `keys` nhận `"ease"`: `linear`, `smooth`, `spring`, `hold`, `{in,out,in_out}_{quad,cubic,quart,quint,expo,back,elastic,bounce}` hoặc `bezier(x1,y1,x2,y2)` (x trong 0..1); đặt tên riêng trong `pack.easings`. Tên sai được gợi ý tên gần nhất; `video-frame --info` ghi tên lớp easing, `video-motion` báo đỉnh tốc độ.
- **Quỹ đạo cong (`"ease": "curve"`, VK-77):** một đường cong trơn qua mọi khóa, vận tốc liên tục nên không dừng và không gãy góc ở khóa; dùng cho cú lia dài đổi hướng nhẹ (đi theo một con đường). Với cú lia nối nhiều cảnh thêm `"through": 0.6` (giây của đoạn nối) để camera đi tiếp qua đoạn nối, nếu không ảnh đang tan ra đứng khựng nửa giây rồi chạy lại, người xem thấy giật ở mỗi chỗ đổi cảnh.
- **Khóa camera** (`cameras`): `x` và `y` là **tâm** của phần nhìn, `w` là bề rộng phần nhìn, đều bằng điểm ảnh của ảnh gốc; không phải góc trên trái (một khóa ghi sai thành góc trên trái làm camera nhìn lệch một nửa khung). Ảnh toàn cảnh có `x` = nửa bề rộng ảnh, `y` = nửa chiều cao ảnh, `w` = bề rộng ảnh; camera không đi ra ngoài ảnh theo chiều dọc khi phần nhìn thấp hơn ảnh.
- **Thời điểm** (`at`, `span`, `t`): số giây của cảnh, `"end"` (hết cảnh) hay `{"say": "cụm trong lời", "plus": giây}` (lúc cụm được đọc). Độ dài cảnh lấy từ giọng, không viết tay.
- **Tiếng động nối vòng và nhạc theo cảnh (VK-64, VK-86):** một mục `sfx` có thể thêm `until` (thời điểm kết thúc, như `at`), hay `seconds` (phát bấy lâu), `loop` (`true`: lặp tệp cho đủ thời gian) và `fade` (giây mờ vào ra, một số hay `[vào, ra]`); không có `until` hay `seconds` thì phát tới hết tệp như cũ. Một cảnh có `music` `{"id": "BGM-09", "below_db": 28, "fade": 1.5, "from": 0, "until": "end"}` phát tệp `BGM-09_*.mp3` trong `music_dir` (khóa `inputs.music_dir` của `project.json`) suốt cảnh, nối vòng, mờ vào ở đầu và mờ ra trong những giây đầu của cảnh sau (hai cảnh có nhạc chuyển chéo); thêm `"continue": true` ở cảnh sau để nối tiếp bài nhạc đang phát mà không khởi động lại từ đầu, hoặc đặt `"until": {"scene": "SC-n", "at": "end"}` để kéo dài một cue qua nhiều cảnh (VK-86); cảnh không có `music` hay có `false` không có nhạc riêng; nhạc nền chung `inputs.music` vẫn chạy nếu có. Tệp nhạc theo cảnh chưa nằm trong bản kê dựng. Phần mờ ra của nhạc kéo dài thêm `fade` giây sau `until` (chuyển chéo với cảnh sau), trừ cảnh cuối của video: nhạc ở đó mờ ra ngay trong cảnh. `fade` của tiếng động chỉ có nghĩa khi có `until` hay `seconds`; thiếu thì lỗi. Các mục trong danh sách `music` của một cảnh không được chồng nhau (mục sau bắt đầu sau khi mục trước kết thúc; phần mờ ra được chạy tiếp). Tiếng động không `loop` mà tệp ngắn hơn `seconds` thì phát hết tệp rồi im, không mờ ra: dùng `loop` hoặc `seconds` đúng độ dài tệp.
- **Sa bàn động (FX-18, VK-66; D-115):** khi một cảnh có sơ đồ đường đi hay bản đồ mà lời nói tới tàu, máy bay hay ngư lôi chuyển động, đừng vẽ lại sơ đồ: giữ ảnh gốc làm lớp FX-02 và đặt FX-18 cùng `camera` lên trên. Camera phóng to và trượt theo diễn biến bằng các khóa của FX-02 (ví dụ 1.25 lần so với vừa khung, đi từ đầu tới cuối sơ đồ); mỗi tàu là một `trail`, mỗi ngư lôi một `shot`; thêm `snap` cho các điểm đo bằng mắt để đường chạy nằm trên nét in của sơ đồ, không thành hai đường song song. Phần động là hình dựng lại: ghi rõ trên hình (`source`, ví dụ "dựng lại, hình minh họa trên sơ đồ ..."); vị trí lấy từ sơ đồ, thời gian chạy là chọn cho dễ xem trừ khi nguồn cho giờ phút. Ví dụ: `{"fx": "FX-18", "camera": "c1", "picture": "VA-20", "tracks": [{"points": [[225, 600], [520, 805], [760, 940]], "start": 2.0, "until": 11.0, "colour": [200, 40, 30], "snap": 0.012}, {"points": [[775, 948], [950, 1082]], "start": 11.8, "until": 14.0, "kind": "shot", "colour": [214, 150, 20]}]}`.
- **`source_size`** (cấp tệp cảnh, VK-15): cỡ chữ gốc của dòng nguồn, tính bằng điểm của khung tham chiếu (mặc định 30); chữ dài vẫn tự co lại cho vừa (tối đa còn 60 %). Khung dọc cần lớn hơn (phụ đề cỡ 85 tương ứng 48 px thật; nguồn bằng 80 % phụ đề là khoảng 68).
- **`sound_levels`**: `[độ_lệch_dB, mức_trung_bình_tệp]` hoặc chỉ độ lệch (kit tự đo tệp); `voice_mean_db` bỏ trống thì kit đo tệp giọng.
- **Tách cảnh ra tệp (VK-99):** một mục trong `scenes` có thể là `{"include": "scenes/SC-1.json"}` (tệp con chứa một cảnh hoặc danh sách cảnh; đường dẫn tương đối bằng `/` nằm trong thư mục của tệp chính, không `..`, không lồng `include`, không đặt trong `$lang`). Dùng `video-scenes-split <dự án>` để tách tự động.
- **Mỗi cảnh tự có** dòng nguồn (`source`), tiêu đề (`title`: `text`, `at`, `until`, và `size` cỡ chữ cơ sở, 64 mặc định; chữ không hộp, nhỏ hơn thì ít che hình) và phụ đề (`subtitles: false` để tắt; `subtitle: {...}` ghi đè kiểu của gói cho cảnh đó).
- **`layers`**: mỗi mục có `fx` là mã hiệu ứng, kèm các khóa của hiệu ứng đó và tùy chọn `span: [từ, đến]`. Bảng đầy đủ mọi khóa của tệp, cảnh, camera, tiếng động, nhạc nền và `FX-01`..`FX-29` được sinh tự động tại [từ điển khóa `KEYS.md`](fx/KEYS.md) (hoặc chạy `python -m vidkit video-describe <mục|FX-nn>`). Trình soạn thảo hỗ trợ tự động hoàn thành khi đặt `"$schema": "../../../../tools/vidkit/docs/schema/scenes.schema.json"` (hoặc `scene.schema.json` cho tệp cảnh tách lẻ).

  **Ghi chú chi tiết một số hiệu ứng & mẹo dựng:**
  - **FX-05 (`picture`, `camera` bỏ trống, VK-81):** kính lúp phóng to khung hình đang hiện (ví dụ thẻ gõ máy vẽ trước nó); `box` là phần khung `[x0, y0, x1, y1]` từ 0 đến 1 và `to_box` trượt suốt `span`. Đặt mục này sau lớp cần phóng.
  - **FX-06 (`marks`, `sources`, `layout`):** `layout: "columns"` đặt hai ảnh trái/phải với nhãn đo ở trên; `marks` vẽ danh sách nhấn FX-24 trên từng ảnh sau khi hai nửa vào chỗ; `sources` là hai chuỗi nguồn cho nửa trái và nửa phải (lint chấp nhận `"A | B"`).
  - **FX-07/09/10 (`panel: false`, `emphasis`, `column`):** `panel: false` vẽ chữ không khung; `emphasis` đổi màu cụm chữ đúng lúc nói; `column: "left" | "right" | [x0, x1]` đặt thẻ gọn trong cột.
  - **FX-08 (`style: "plate"` / `window`):** hỗ trợ `border_policy` (`"none"` cho AMN-8, `"dashed"` cho AMN-13), `places` (`tier`: `major`/`minor`/`sea`), `zoom_from`/`descend_from`, `tracks` (`arc`/`line`/`curve`), `regions` + `region_datasets`, `look` (`"paper"`, `"dark"`, `"glass"`, `"vellum"`), `subtitle_top` (giữ bản đồ trên mép phụ đề), `label_scale` (≥ 1.5 cho điện thoại).
  - **FX-17 (`motions`, VK-91, VK-92):** `motions` (`{"VA-M1": {"component": "HistoricalMap", "alpha": "opaque"|"straight_rgba", "props": {...}}}`) kết xuất chuỗi PNG kèm `bridge-manifest.json` trong `build/motion_cache/`. **Best practice `HistoricalMap`:** (1) tránh `source_y` vào thanh tua đáy YouTube (`0.89..1.00`), ưu tiên `source_y: 0.042`, `source_column: [0.39, 0.81]`, giữ đáy `legendBox` ở `y1 ≤ 0.85`; (2) nâng `labelOffset` vượt cung `r_network` với trạm 3–4 dòng, đặt `tone: "sea"` trên biển tối; (3) đồng bộ `endAt` giữa `r_main`/`r_network`, gán `motifProgressRange` vào đoạn trống; (4) thêm `"fade": [0.35, 0]` khi cắt từ cảnh tối sang vellum sáng; (5) truyền `reliefAsset`/`reliefBounds` nếu ngoài Á–Âu.
  - **FX-19 (`panel`, `edge`, D-184):** mặc định `panel: true, edge: 0.3`; đặt `"panel": false, "badge": "", "edge": 0.0` cho dòng chú thích T8 nhỏ gọn cố định từ `0.0s` đến hết cảnh mà không có hộp nền và không mờ ở đầu/cuối cảnh.
  - **FX-24 (không cần `camera`, VK-81):** bỏ trống `camera` thì `box` tính theo phần khung hình `0..1`; `kind: "ring"` vẽ vòng elip có vòng vọng mỗi 1,4 giây.
  - **FX-25 (`horizon`, VK-81):** `horizon` đổi quầng toàn khung thành chớp nhỏ thấp tại `spots`, bắt buộc `label` là `Illustration of gunfire flashes, not footage` hoặc `Minh họa chớp pháo, không phải tư liệu` (đặt FX-26 trước FX-25).
  - **FX-26 / FX-28:** đặt FX-26 ngay sau ảnh cần chỉnh đêm; với FX-28, vị trí ô sáng không mang nghĩa (chỉ đếm) và cần ghi rõ trên chữ của cảnh.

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
| `SOUND-UNDER`, `SOUND-SILENCE` | `video-sound`: nhạc nằm quá gần giọng trong một cảnh (hiệu hai mức trung bình dưới cận dưới của `bed_below_db` trừ biên), hay một khoảng lặng trong cảnh có giọng. Lưu ý: cận dưới `bed_below_db` của hai gói thật (AMN-8, AMN-13) là -10 dB, nên ngưỡng là -16 dB và luật hầu như không bắt cảnh nào trên các dự án đó; số này là việc của gói. Biên mặc định 6 dB lấy từ `VP-021_en` (2026-12-01): hiệu giọng trừ nhạc của 15 cảnh nằm từ -2,0 đến 7,8 dB quanh mức 4 dB mà mục `music` xin, lệch lớn nhất 6,0 dB, vì mức trung bình theo cảnh dao động theo mật độ lời | chỉnh `music_below_db` hay `below_db` của cảnh; khép khoảng lặng; cảnh báo |
| `CHECK-MOTION-DEPS` | `video-check`: tệp cảnh có khóa `motions` mà phần Remotion chưa chạy được (thiếu Node.js, `node_modules`, `components.json` hay `render_bridge.mjs`) | chạy `npm install` trong `tools/vidkit/remotion` (hay cài Node.js); `video-doctor` liệt kê từng thứ thiếu; lỗi |
| `LINT-SUBJECT` | chữ đè lên hộp `subjects` của ảnh (hộp là điểm ảnh của ảnh sau khi cắt bằng `picture_tones`, cùng hệ với khóa camera; không nhận phần trăm) | dời chữ (`y`, `x`) khỏi hộp, hoặc sửa hộp; lỗi |
| `LINT-SAFE-AREA` | chữ (trừ phụ đề) chạm vùng `lint.safe_area` mà nền tảng che; khác lề `safe_left`, `safe_right` của `Theme` là chỗ công cụ đặt chữ | dời chữ vào trong vùng an toàn; chỉ chạy khi gói khai; lỗi |
| `LINT-CONTRAST` | chữ trên nền có tỉ số tương phản dưới `lint.contrast.min` (chữ thuần nét: tiêu đề, phụ đề; một thời điểm mỗi lớp; chữ có viền tách khỏi nền thì đạt; bỏ qua lúc có lớp chuyển động) | đổi màu chữ, thêm viền hay tấm nền, hoặc dời sang chỗ nền yên hơn; chỉ chạy khi gói khai; cảnh báo |
| `LINT-GLYPH` | ký tự không có ở **mọi** phông của dự án (cả chữ trong `props` của `motions`) nên sẽ hiện thành ô trống | đổi phông (`fonts` của gói) hay đổi chữ; luôn bật, cảnh báo. Giới hạn: ký tự có ở một phông nhưng thiếu ở đúng phông lớp đang dùng thì luật không bắt (lớp không cho biết phông của nó), nên vẫn cần `video-frame --info` và mắt người |
| hàng `REVIEW` của `video-review` | cần người xem | mở tờ ghép và nghe thử |
| cảnh viết bằng `shots` (`pack`, `registry`) | `scenes.json` dùng ý định (`D-196`, `VK-113`); `video-frame --info --json` trả thêm `intent_expansion` cho từng lớp sinh ra; lỗi nêu `pointer` và `fix` | kiểm tra báo cáo `intent_expansion` hoặc chỉnh khóa trong `shots` |
| `video-motion <dự án> [--scene ...] [--json]` | báo cáo chuyển động bằng số (`max_speed_px_s`, `still_seconds`, `pan_px`, `blur_active`) theo `D-197`, `VK-125` | kiểm tra cảnh đứng yên hoặc bật/tắt `enter`/`exit`/`keys`/`parallax` |
| `enter`, `exit`, `emphasis`, `keys`, `mask`, `blend`, `look`, `id`, `parent`, `parent_offset` | các khóa AI-first dùng chung cho mọi lớp và tông màu ngách (`VK-114..116`); `id` đặt tên lớp, `parent` cho lớp đi theo lớp cha khai trước, `{"fx": "null"}` là lớp không vẽ chỉ để làm cha (`VK-128`) | khai báo trực tiếp trong lớp hoặc gói ngách |
