# D-191 — `vidkit`: kiểm video nhanh bằng dữ liệu và tờ ghép (đọc khung, lint bố cục, dải khung, so trước sau, âm thanh dạng chữ, kiểm môi trường, ước lượng thời gian)

**Scope:** [EPIC-034](../../Tasks/epics/EPIC-034_vidkit-fast-inspection/README.md)
**Date:** 2026-11-30
**Status:** Accepted (thiết kế; chờ rà độc lập [EPIC-034B](../../Tasks/epics/EPIC-034_vidkit-fast-inspection/incomplete/EPIC-034B_review-design.md))
**Decided by:** Trợ lý, trong phạm vi owner duyệt ([SRC-530](../README.md#7-source-register)) và bộ công cụ đã duyệt ở [D-067](D-067_video-toolkit-vidkit-python.md). Bảy giá trị mới: owner duyệt [Q-045](../README.md#5-open-question-register) ngày 2026-11-30 (SRC-532).
**Answers:** EPIC-034A

| Label | Meaning |
| :--- | :--- |
| ✅ Fact | đã xác nhận từ nguồn có tên, kèm ngày kiểm |
| 🤖 Assistant decision | trong phạm vi đã duyệt: trợ lý quyết, ghi lại và báo owner |
| ❓ Open | chặn bước đã nêu tới khi có câu trả lời |

## 1. Context

✅ Fact (mã `main` `25e4c695`, đọc 2026-11-30): những gì đã có cho từng tính năng.

| # | Tính năng | Đã có | Còn thiếu |
| :-: | :--- | :--- | :--- |
| 1 | Đọc khung bằng dữ liệu | `Layer.bounds(t, ctx, size)` (nét mực của lớp, có ở lớp chữ, phụ đề, thẻ, footage, kính lúp, bản đồ...); `text_rects` / `label_rects` của lớp bản đồ; `qa.timeline.items` (mỗi lớp kèm tên cảnh và thời gian) | Không lệnh nào in các thứ này; lớp không biết mình đến từ chỗ nào trong `scenes.json` |
| 2 | Lint bố cục | `LINT-OVERLAP` (`TextOverlapRule`): chữ đè chữ, chữ đè dải phụ đề, nhãn bản đồ, kính lúp; `Layer.protected_regions(t)` có trong hợp đồng nhưng chưa lớp nào cài | Hình chính, vùng an toàn, tương phản, ký tự thiếu trong phông |
| 3 | Dải khung, tờ ghép | `video-frame --at` (mỗi khung một PNG đủ khổ); `GridSheetMaker` (tờ lưới, nhãn giây, trang 12 ô) nhưng chỉ lấy khung từ tệp video | Bước thời gian, theo cảnh, thu nhỏ, tờ từ khung vẽ thẳng |
| 4 | So trước sau | `--scenes <tệp>` (D-180) | Vẽ hai bản cùng lúc, số đo khác nhau |
| 5 | Âm thanh dạng chữ | `AudioPlanner.plan_sounds` (cue có tệp, giây, mức), `SoundMixer.mix` trong `video-build`, `FfmpegMeter` (độ to cả tệp, khoảng lặng), `LINT-SFX-*` | Số đo theo cảnh, không cần dựng hình |
| 6 | Kiểm môi trường | `EncoderChooser` (thử bộ mã hóa phần cứng), `RemotionMotionRenderer` (báo lỗi khi đã chạy) | Kiểm trước; `video-check` không xét `motions` |
| 7 | Ước lượng thời gian | `video-bench` (mili giây mỗi khung), dòng `phase ...: x s` của `video-build` | Ước lượng trước khi dựng; lưu số đo các lần dựng |

✅ Fact (đo 2026-11-30, máy Windows của owner): `video-frame` 3 khung dự án mẫu 1,2 giây; 2 khung 1920×1080 của `VP-021_en` 3,7 giây; `VP-022_en` hỏng sau 5,6 giây vì thiếu `tools/vidkit/remotion/node_modules` trong một worktree, `video-check` vẫn báo `complete`.

✅ Fact (WCAG 2.2 SC 1.4.3 và định nghĩa *contrast ratio*, nguồn W3C, [SRC-531](../README.md#7-source-register), đọc 2026-11-30): chữ thường cần tương phản ít nhất 4.5:1, chữ lớn 3:1; tỉ số là `(L1 + 0.05) / (L2 + 0.05)` với `L1` là độ sáng tương đối của màu sáng hơn. Ngưỡng này viết cho trang web, không riêng cho video.

## 2. Options

| Tính năng | Phương án | Lợi | Giá và rủi ro |
| :-: | :--- | :--- | :--- |
| 1 | A. Lệnh mới `video-inspect` | Tên rõ | Lệnh thứ hai vẽ cùng khung; phải lặp mọi cờ chọn giây |
| 1 | **B. Cờ `--info` (và `--no-image`) của `video-frame`** | Một lệnh; dùng chung cờ chọn giây của tính năng 3 | `video-frame` nhiều cờ hơn |
| 2 | A. Một luật lớn "bố cục" | Một mã | Không tắt riêng từng phần; ngưỡng lẫn nhau |
| 2 | **B. Bốn luật nhỏ, mỗi luật một mã, cùng chạy trong lint** | Bật, tắt, chỉnh ngưỡng riêng (D-076) | Bốn lớp |
| 3 | A. Lệnh mới `video-sheet` | Tách bạch | Trùng `video-frame` |
| 3 | **B. Cờ của `video-frame`; tờ dùng lại `GridSheetMaker` qua một phương thức ghép khung có sẵn** | Một chỗ vẽ, một chỗ ghép | Đổi hợp đồng `SheetMaker` |
| 4 | A. So với một commit Git | Không cần chép tệp | Dự án tách `include` có nhiều tệp; lệnh phải gọi Git |
| 4 | **B. `--compare <tệp cảnh cũ>`** | Như `--scenes`; chạy được không cần Git | Người dùng tự lấy bản cũ ra một thư mục |
| 5 | A. Chỉ đọc kế hoạch trộn | Rất nhanh | Không có độ to thật |
| 5 | **B. Lệnh `video-sound`: trộn (không dựng hình) rồi đo từng cảnh, kèm bảng cue của kế hoạch** | Số đo thật, nhanh hơn dựng nhiều | Thêm một lần trộn |
| 6 | **A. Lệnh `video-doctor` cho máy; `video-check` báo theo nhu cầu của dự án** | Một lệnh cho máy; dự án biết thiếu gì | Hai chỗ, dùng chung một lớp kiểm |
| 6 | B. Chỉ `video-check` | Một lệnh | Không kiểm được máy khi chưa có dự án |
| 7 | A. Chỉ từ `video-bench` | Không cần lịch sử | Phải chạy bench, chậm; không tính mã hóa và Remotion |
| 7 | **B. Lịch sử các lần dựng; lần đầu thì vẽ thử vài khung** | Chính xác dần; lần đầu vẫn có số | Thêm một tệp trong `build/` |

## 3. Decision

🤖 Chọn các phương án in đậm. Các số `VK-106` đến `VK-112` mới trong `tools/vidkit/docs/SPEC.md` (mốc `S` cho tới khi task cài đặt chuyển thành `B`).

### 3.1 Chọn giây, thu nhỏ, tờ ghép (tính năng 3, `VK-106`, EPIC-034D)
- `video-frame` nhận thêm, loại trừ nhau với `--at`: `--from A --to B` kèm `--every S` hoặc `--count N`; `--scene SC-n [SC-m ...]` (mặc định ba khung: khung đầu, giữa, cuối của cảnh; với `--count N` thì N khung đều trong cảnh); `--join SC-n` (N khung, mặc định 6, đều qua chuyển cảnh từ `SC-n` sang cảnh sau, lấy từ `Scene.joins()`). Giây ngoài video là lỗi như hiện nay.
- `--scale F` (`0 < F <= 1`): ảnh ra thu nhỏ theo `F`, cạnh làm tròn chẵn.
- `--sheet`: ghi tờ thay cho từng PNG: `build/frames/sheet_01.png`... Ô rộng bằng khung nhân `F`, số cột mặc định 4 (khung dọc) hay 3 (khung ngang); nhãn ô là giây và tên cảnh (`12.5s SC-3`). `--join` mặc định ghi tờ một hàng.
- Trần `--max-frames` mặc định 60: giới hạn của công cụ để một lệnh nhầm không vẽ hàng nghìn khung; vượt trần là `VidkitError` có `fix`. Đây là số của công cụ, không phải luật kênh (D-076).
- Hợp đồng `qa.SheetMaker` thêm phương thức trừu tượng `tile(frames: Sequence[tuple[str, Image]], out: Path) -> Sheets` (ghép ảnh đã có, nhãn là chuỗi); `GridSheetMaker.make` gọi `tile` sau khi lấy khung từ tệp video, nên tờ của `video-review` giữ nguyên từng byte (test so byte).
- `--json`: mỗi ảnh hay tờ có `outputs` kind `frame` hay `sheet`.

### 3.2 Dữ liệu của khung (tính năng 1, `VK-107`, EPIC-034E)
- `video-frame --info` thêm vào khung JSON khóa `frames`: một phần tử cho mỗi giây đã chọn:
  `{"second", "scene", "beat", "image", "layers": [{"fx", "kind", "text", "box", "pointer"}], "subtitle": {"text", "box", "burned"} | null}`.
  `box` là `[x0, y0, x1, y1]` điểm ảnh của khung (từ `Layer.bounds`, và các nhãn của lớp bản đồ từ `text_rects` / `label_rects`), `null` khi lớp không biết; `image` là đường dẫn PNG hay `null`. `--no-image` bỏ việc vẽ (chỉ dữ liệu). Chế độ chữ in một dòng cho mỗi lớp.
- **Gốc của lớp:** bộ dựng cảnh (`ProjectSceneBuilder`) ghi cho mỗi lớp nó tạo một `LayerOrigin(file, pointer, scene, beat)`: `file` là tệp cảnh chứa nó (dự án tách `include` có nhiều tệp), `pointer` là JSON Pointer (RFC 6901) trong tệp đó, ví dụ `/scenes/3/layers/2`. Bảng `origins` (khóa là `id` của lớp) đi cùng kết quả dựng. Lớp phụ đề và lớp do công cụ thêm có `pointer` `null`.
- Hàm lấy hộp mực của lớp bản đồ đang nằm riêng trong `TextOverlapRule._map_rects` được tách thành hàm dùng chung của `qa` (`ink_rects(layer, t, ctx, size)`), để lint và `--info` cho cùng một hộp.
- Mục tiêu: dưới 5 giây cho `--info --no-image` hai giây trên `VP-021_en`.

### 3.3 Lint bố cục (tính năng 2, `VK-108`, EPIC-034F)
Bốn luật, mỗi luật một mã, chạy trong `video-build --lint-only` và lint của `video-make`. Mọi phát hiện có `scene`, `second`, `pointer` (từ `LayerOrigin`) và `fix`.

| Mã | Bắt | Bật khi | Ngưỡng và nguồn |
| :--- | :--- | :--- | :--- |
| `LINT-SUBJECT` | Mực chữ đè vùng hình chính | Tệp cảnh có khóa mới `subjects`: `{"VA-01": [[x0, y0, x1, y1], ...]}`, điểm ảnh của ảnh gốc như khóa camera | Không ngưỡng: vùng do người viết cảnh khai; giao nhau là phát hiện |
| `LINT-SAFE-AREA` | Mực chữ (trừ phụ đề, đã có dải riêng) ra ngoài vùng an toàn | `pack.json` có `lint.safe_area` `{"top", "bottom", "left", "right"}` (điểm ảnh của khung tham chiếu `Theme`) | Không có mặc định: YouTube không công bố vùng an toàn của Shorts trong trang trợ giúp; owner đo trên ảnh chụp màn hình rồi ghi vào gói |
| `LINT-CONTRAST` | Tương phản giữa màu chữ và nền ngay quanh nét thấp hơn ngưỡng | `pack.json` có `lint.contrast` `{"min": số}` | Gợi ý 4.5 (WCAG chữ thường, SRC-531); WCAG viết cho trang web, nên đây là điểm bắt đầu cho owner chỉnh |
| `LINT-GLYPH` | Ký tự không có trong phông được gán cho vai trò của nó (Pillow in ô `.notdef`; trình duyệt của Remotion đổi sang phông khác) | Luôn bật, mức `warning` | Không ngưỡng: lỗi của dữ liệu, không phải luật kênh |

- `LINT-SUBJECT`: `Layer.protected_regions(t)` đổi thành `protected_regions(t, size)` (chỉ `TimedLayer` đang chuyển tiếp nó). `ImageLayer` (ảnh vừa khung) và lớp ảnh dùng camera (`FX-02` và các lớp ảnh khác có khóa `camera`) trả vùng `subjects` của ảnh mình, đổi sang điểm ảnh của khung (camera: `Camera.transform_at(t)`; ảnh vừa khung: tỉ lệ và tâm như `ImageLayer.draw`). Thời điểm kiểm như `LINT-OVERLAP` (mỗi `step` giây và lúc chữ hiện).
- `LINT-CONTRAST`: tại mỗi giây đã kiểm của lớp chữ, vẽ khung đủ, lấy mặt nạ mực của lớp chữ (`TextRenderer.render` trả alpha), nới mặt nạ thêm bề dày viền của kiểu chữ; nền là trung vị độ sáng tương đối của các điểm ảnh trong một vành rộng `ring` điểm ảnh quanh vùng đã nới; tỉ số tính giữa màu chữ và nền đó theo công thức WCAG. Lớp chữ nằm trên thẻ có nền riêng (thẻ, chú thích có tấm nền) so với màu tấm nền. Đây là ước lượng; luật ở mức `warning`.
- `LINT-GLYPH`: chữ của lớp chữ, thẻ, phụ đề và `props` chữ của `motions`; mỗi ký tự không phải khoảng trắng được so với phông của vai trò của nó (`FontSource.load_role`). Ký tự thiếu là ký tự mà bitmap của nó trùng bitmap của một ký tự chắc chắn không có (U+10FFFD, vùng dùng riêng). Không thêm gói (chỉ Pillow).
- Mã mới vào `scene_keys` (`subjects`) và giản đồ JSON (`video-describe --write-docs`); bảng mã lỗi ở USAGE §6.

### 3.4 So trước sau (tính năng 4, `VK-109`, EPIC-034G)
- `video-frame --compare <tệp cảnh cũ>` (dùng chung mọi cờ chọn giây; không dùng cùng `--scenes`): vẽ cùng các giây từ tệp cảnh cũ và tệp cảnh của dự án (hay `--scenes`), ghi tờ hai cột `cũ | mới`, nhãn mỗi hàng là giây và số đo.
- Số đo mỗi khung: `mean` (trung bình độ lệch tuyệt đối 0..255 trên ba kênh) và `changed` (tỉ lệ điểm ảnh lệch hơn 8 mức ở một kênh nào đó; 8 là mức bỏ qua nhiễu nén của công cụ, ghi ở USAGE). Có trong `frames[].diff` của `--json`.
- Hai khung giống hệt cho `mean` 0, `changed` 0. Giây có trong một bản mà ngoài bản kia là lỗi có `fix`.
- Lấy bản cũ: USAGE hướng dẫn `git show <commit>:<đường dẫn> > tệp` cho dự án một tệp, `git worktree add` cho dự án tách `include`.

### 3.5 Âm thanh dạng chữ (tính năng 5, `VK-110`, EPIC-034H)
- Lệnh mới `video-sound <dự án> [--scenes <tệp>] [--json]`: dựng cảnh (không vẽ khung), lập kế hoạch âm thanh, trộn ba lần bằng `SoundMixer.mix` vào `build/sound/`: đủ, chỉ cue giọng, chỉ cue nhạc (nhạc nền và nhạc cảnh; tiếng động để cho `LINT-SFX-*`). Không đụng video, manifest hay bản rà.
- Đo từng cảnh bằng phương thức mới `MediaMeter.levels_between(path, start, end)` (độ to tích hợp LUFS và đỉnh dBTP của đoạn), khoảng lặng bằng `MediaMeter.silence` trên tệp đủ, chia theo cảnh.
- Khung JSON thêm khóa `sound`: `{"scenes": [{"scene", "start", "end", "lufs", "peak_dbtp", "voice_lufs", "music_lufs", "voice_over_music_db", "silences": [[s, e]], "cues": [{"file", "kind", "start", "end", "gain_db"}]}], "whole": {"lufs", "peak_dbtp"}}`. Chế độ chữ in một bảng theo cảnh.
- Phát hiện, chỉ dùng ngưỡng gói đã có: `SOUND-UNDER` khi `voice_over_music_db` của một cảnh có cả giọng và nhạc nhỏ hơn cận dưới của `bed_below_db` trong gói (mặc định 26 dB); khoảng lặng trong cảnh có giọng dài hơn `silence_seconds` (mức dưới `silence_noise_db`) của hồ sơ rà `review` thành `SOUND-SILENCE`, như hàng `AU-4`. Lint `LINT-SFX-*` chạy kèm như ở `video-build`.

### 3.6 Kiểm môi trường (tính năng 6, `VK-111`, EPIC-034C)
- Lớp kiểm `EnvironmentProbe` (trừu tượng ở `project/contracts`, cài ở `project/impl`) trả các hàng `CheckRow` (`ENV-1`...): Python; Pillow và `raqm` (`PIL.features.check`); ffmpeg và ffprobe (phiên bản); OpenCV (tùy chọn); Node.js; `tools/vidkit/remotion/node_modules`, `components.json` và `render_bridge.mjs`; bộ mã hóa phần cứng (qua `EncoderChooser`); với `--project`: tệp phông của gói. Hàng thiếu thứ bắt buộc là `FLAG` kèm cách sửa; thiếu thứ tùy chọn là `INFO`.
- Lệnh mới `video-doctor [--project <dự án>] [--json]`, thoát 1 khi có `FLAG`.
- `video-check`: dự án có khóa `motions` mà phần Remotion chưa sẵn thì có phát hiện `CHECK-MOTION-DEPS` (`error`, kèm `fix` "chạy `npm install` trong `tools/vidkit/remotion`"); dự án ở trạng thái `complete` chỉ khi không có phát hiện này.

### 3.7 Ước lượng thời gian (tính năng 7, `VK-112`, EPIC-034I)
- Sau mỗi lần dựng xong, `video-build` thêm một dòng vào `build/run-times.jsonl` (Git bỏ qua): `{"quality", "workers", "encoder", "frames", "size", "phases": {"compose", "lint", "motion", "audio_mix", "render", "check"}}` theo giây đã đo.
- Trước khi dựng, `video-build` (và `video-make`) in `estimate: khoảng N s` và ghi khóa `estimate` `{"seconds", "method", "basis"}` vào khung JSON:
  - có lần dựng trước cùng `quality` và `encoder`: thời gian từng pha của lần gần nhất nhân tỉ lệ số khung, chia tỉ lệ số tiến trình cho pha vẽ (`method: "history"`);
  - chưa có: vẽ thử 3 khung đều trong video trên một tiến trình, lấy trung bình nhân số khung chia số tiến trình, cộng thời gian trộn và Remotion ước bằng số khung của `motions` nhân thời gian một khung Remotion đo được ở lần thử (`method: "sample"`).
- `--estimate-only`: in ước lượng rồi thoát 0, không ghi gì.
- Đích: với `history`, sai số dưới 30% trên hai dự án thật ở hai mức chất lượng (đo ở EPIC-034I). 30% là đích của thiết kế này, không phải số đo; `sample` chỉ ghi sai số đo được.

### 3.8 Giá trị mới
Bảy lớp dữ liệu đông cứng (frozen dataclass) cần vào danh sách ngoại lệ `VK-49` (D-072): `project.LayerOrigin`, `project.LayerInfo`, `project.FrameInfo`, `project.SceneSound`, `project.RunEstimate`, `project.SoundOptions`, `project.DoctorOptions` (câu hỏi Q-045). Trường mới của lớp đã có: `FrameOptions` (các cờ ở §3.1, §3.2, §3.4), `qa.Finding.pointer` (mặc định `None`). Owner đã duyệt (SRC-532).

### 3.9 Thiết kế cũ phải sửa
| Tài liệu | Mục | Sửa | Ai làm |
| :--- | :--- | :--- | :--- |
| [D-179](D-179_vidkit-json-output-envelope.md) | §3.1 khung, §3.2 `record_finding` | Thêm khóa `frames`, `sound`, `estimate`; phát hiện có `pointer`; `Reporter` thêm `record_data(key, value)` không trừu tượng | Task này (ghi ở D-179 §4); mã ở D, E, H, I |
| `tools/vidkit/docs/CONTRACTS.md` | giản đồ khung | Các khóa mới | D, E, H, I |
| `.agents/skills/use-vidkit/SKILL.md` | §2 bước 2, 3, 7; §3 "Look before you hand over" | Kiểm hộp bằng `--info` và `--sheet`; phương án dùng `--compare`; đầu phiên chạy `video-doctor`; trước khi giao đọc `video-sound` và lint bố cục | J |
| `.agents/skills/use-vidkit/references/scene-design.md` | khai cảnh | Khóa `subjects`; kiểm bằng `--info` | J |
| `.agents/skills/write-storyboard/SKILL.md` | §5 kiểm | Tờ `--scene ... --sheet` cho từng cảnh; `LINT-SUBJECT`, `LINT-GLYPH` không còn phát hiện | J |
| `.agents/skills/review-video/SKILL.md` | §2 các bước | Đọc `video-sound`; lấy khung nghi vấn bằng `--info` | J |
| `.agents/skills/validate-production/SKILL.md` | bước 2a và §4 | `video-doctor` trước; mã lint mới; `--estimate-only` để chọn mức chất lượng; `video-sound` trước bản cuối | J |
| `.agents/skills/develop-vidkit/SKILL.md` | §3 kiểm | Thay đổi hình được kiểm bằng `video-frame --compare` trên dự án thật | J |
| `Docs/Documentary-System/common/workflows/P2_directing-and-creation/WORKFLOW_06_VISUAL_AND_SOUND.md` | bước kiểm hình và âm thanh | Tờ ghép theo cảnh; bảng `video-sound` | J |
| `Docs/Documentary-System/common/workflows/P3_production-and-qc/WORKFLOW_08_PRODUCTION_VALIDATION.md` | bước kiểm kỹ thuật | `video-doctor`, lint bố cục, `video-sound` | J |
| `tools/vidkit/docs/TUTORIAL.md` | lần chạy đầu | Bắt đầu bằng `video-doctor` | J |
| [D-119](D-119_vidkit-storyboard-preview-gate-before-full-render.md), [D-180](D-180_vidkit-storyboard-with-estimated-timing.md) | cổng storyboard | Không đổi: tờ của `video-frame` là công cụ kiểm, không thay tờ owner duyệt | — |

### 3.10 Ca test bắt buộc
- 3.1: dải theo bước và theo số khung; `--scene` đầu giữa cuối; `--join`; vượt trần; tờ của `video-review` không đổi byte.
- 3.2: hộp của lớp chữ khớp vùng điểm ảnh khác nền trên khung vẽ thật (sai số tối đa 2 điểm ảnh); `pointer` đúng với dự án một tệp và dự án tách `include`; `--no-image` không ghi PNG.
- 3.3: mỗi luật một ca dương, một ca âm; `LINT-SAFE-AREA` và `LINT-CONTRAST` không chạy khi gói không khai; `LINT-GLYPH` với ký tự có dấu tiếng Việt trong một phông thiếu dấu.
- 3.4: hai tệp giống nhau cho 0; đổi một hộp camera cho `changed` > 0 chỉ ở các giây của cảnh đó.
- 3.5: tổng ba lần trộn khớp số đo `video-review` `AU-` trên cùng dự án trong 1 LU; cảnh không có giọng hay không có nhạc không có `SOUND-UNDER`.
- 3.6: thiếu `node_modules` (thư mục tạm) cho `FLAG` và `CHECK-MOTION-DEPS`; đủ thì không.
- 3.7: lịch sử giả cho đúng phép nhân tỉ lệ; `--estimate-only` không ghi tệp nào.
- Mọi lệnh và cờ mới: test khung `--json` (D-179) và chữ không đổi khi không có cờ mới.

## 3a. Kiểm theo nguyên tắc dự án

| Nguyên tắc | Passes? | Evidence |
| :--- | :--- | :--- |
| 1 Evidence over assertion | ✅ | §1 đọc mã và đo ngày 2026-11-30; ngưỡng tương phản có nguồn (SRC-531); vùng an toàn không có số mặc định; 30% ghi là đích |
| 2 One source of truth | ✅ | Một lệnh vẽ khung; hộp mực dùng chung giữa lint và `--info`; ngưỡng âm thanh lấy từ gói |
| 6 Smallest end-to-end first | ✅ | Không thêm gói, công cụ hay dịch vụ |
| 8 Human gates never bypassed | ✅ | Giá trị mới chờ Q-045; cổng storyboard của owner giữ nguyên |
| 12 Remake, never copy | không đụng | Không đụng nội dung |
| Reversible | ✅ | Cờ và lệnh mới; luật mới bật qua gói hay dữ liệu |

## 4. Consequences
- SPEC có `VK-106` đến `VK-112` (mốc `S`; task cài đặt chuyển thành `B` cùng commit với test). USAGE §2, §6 và hướng dẫn `use-vidkit` đổi cùng commit với từng lệnh.
- D-179 ghi phần thêm khóa ở §4 của nó.
- Khó hơn: `video-frame` có nhiều cờ; nhóm cờ loại trừ nhau phải được `argparse` kiểm.

## 5. Open questions
| ID | Question | Blocks | Asked on |
| :--- | :--- | :--- | :--- |
| Q-045 | Thêm bảy lớp dữ liệu đông cứng ở §3.8 vào danh sách ngoại lệ `VK-49`? ✅ Owner duyệt 2026-11-30 (SRC-532); task cài đặt thêm từng lớp vào `DATA_ALLOWLIST` cùng commit với lớp đó | EPIC-034C, E, F, G, H, I | 2026-11-30 |

## 6. Review log
Chưa rà. Rà độc lập ở EPIC-034B.
