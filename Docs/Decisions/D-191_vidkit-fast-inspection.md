# D-191 — `vidkit`: kiểm video nhanh bằng dữ liệu và tờ ghép (đọc khung, lint bố cục, dải khung, so trước sau, âm thanh dạng chữ, kiểm môi trường, ước lượng thời gian)

**Scope:** [EPIC-034](../../Tasks/epics/EPIC-034_vidkit-fast-inspection/README.md)
**Date:** 2026-11-30
**Status:** Accepted, bản 1.3: rà vòng 3 đạt, 11 lỗi nhỏ đã sửa (§6; rà ở [EPIC-034B](../../Tasks/epics/EPIC-034_vidkit-fast-inspection/completed/EPIC-034B_review-design.md))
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
| 5 | Âm thanh dạng chữ | `AudioPlanner.plan_sounds` (cue có tệp, giây, mức; `SoundCue` không mang loại giọng, nhạc hay tiếng động), `SoundMixer.mix` trong `video-build`, `FfmpegMeter` (độ to cả tệp, khoảng lặng), `LINT-SFX-*` | Số đo theo cảnh, không cần dựng hình |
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

🤖 Chọn các phương án in đậm. Các số `VK-106` đến `VK-112` mới trong `tools/vidkit/docs/SPEC.md` (mốc `S` cho tới khi task cài đặt chuyển thành `B`). Bản 1.3 sau rà vòng 3 (§6).

### 3.0 Thứ tự làm và tệp chung
Các task sửa chung nhiều tệp mã (`project/models/options.py`, `video_build_cli.py`, `video_make_cli.py`, `video_project_cli.py`, `video_scene_cli.py`, `tests/module/architecture/test_classes.py`) và tài liệu (`SPEC.md`, USAGE, `use-vidkit/SKILL.md`, `CONTRACTS.md`, `modules/*.md`, Vocabulary §4). Vì vậy chạy **một chuỗi, lần lượt**: D → E → F → G → C → H → I, rồi J. D đứng đầu vì nó thêm `Reporter.record_data` (§3.2a) mà E, H, I cần. Mỗi hợp đồng liệt kê các tệp chung nó sửa.

### 3.1 Chọn giây, thu nhỏ, tờ ghép (tính năng 3, `VK-106`, EPIC-034D)
- `video-frame` nhận thêm, loại trừ nhau với `--at`: `--from A --to B` kèm `--every S` hoặc `--count N`; `--scene SC-n [SC-m ...]`; `--join SC-n`. Giây ngoài `[0, độ dài)` là lỗi như hiện nay.
  - `--scene`: giới hạn cảnh lấy từ thuộc tính `SequentialScene.slots` (cảnh rỗng không có lớp vẫn có khe); mặc định ba khung: `start`, giữa, và `end − 1/fps` của cảnh (khung cuối luôn nằm trong video, kể cả cảnh cuối); với `--count N` thì N khung đều trong `[start, end − 1/fps]`.
  - `--join SC-n`: chỗ nối giữa `SC-n` và cảnh sau, ở giây ranh giới hai cảnh tính từ `SequentialScene.slots`. Có chuyển cảnh (`Join.frames > 0`): N khung (mặc định 6) đều qua vùng chồng `frames / fps`; cắt thẳng (`Join.frames == 0`): N khung đều trong `[ranh giới − 0.5, ranh giới + 0.5)` giây, kẹp vào video. `SC-n` là cảnh cuối thì lỗi có `fix`.
- `--scale F` (`0 < F <= 1`): ảnh ra thu nhỏ theo `F`, cạnh làm tròn chẵn. Khung vẫn vẽ đủ khổ rồi mới thu.
- `--sheet`: ghi tờ thay cho từng PNG: `build/frames/sheet_01.png`... Ô rộng bằng khung nhân `F`, cột mặc định 4 (khung dọc) hay 3 (khung ngang), nhãn ô là giây và tên cảnh (`12.5s SC-3`). `--join` mặc định ghi tờ một hàng.
- Trần `--max-frames` mặc định 60: giới hạn của công cụ để một lệnh gõ nhầm không vẽ hàng nghìn khung; vượt trần là `VidkitError` có `fix`. Đây là số của công cụ, không phải luật kênh (D-076).
- Hợp đồng `qa.SheetMaker` thêm phương thức trừu tượng `tile(frames: Sequence[tuple[str, Image]], out: Path) -> Sheets`; `GridSheetMaker.make` lấy khung từ tệp video rồi gọi `tile` với nhãn `f"{t:.1f}s"`, nên tờ của `video-review` giữ nguyên từng byte (test so byte).
- `--json`: mỗi ảnh hay tờ có `outputs` kind `frame` hay `sheet`.
- Thời gian, **đích** (không phải số đo): tờ 20 khung trên `VP-021_en` dưới 40 giây. Cơ sở: `video-frame` đo 1,85 giây một khung đủ khổ trên một tiến trình (3,7 giây cho 2 khung, 2026-11-30); D đo thật và ghi số.

### 3.2 Dữ liệu của khung (tính năng 1, `VK-107`, EPIC-034E)
- `video-frame --info` thêm vào khung JSON khóa `frames`: một phần tử cho mỗi giây đã chọn:
  `{"second", "scene", "image", "layers": [{"fx", "kind", "text", "box", "pointer"}], "subtitle": {"text", "box", "burned"} | null}`.
  `box` là `[x0, y0, x1, y1]` điểm ảnh của khung (từ `Layer.bounds`; nhãn của lớp bản đồ từ `qa.ink_rects`), `null` khi lớp không biết. `image` là đường dẫn PNG hay `null`. `subtitle.box` là `null` khi phụ đề không in vào hình (Long, D-186). `--no-image` bỏ việc vẽ. Chế độ chữ in một dòng cho mỗi lớp. Không có trường `beat`: dự án tách thư mục theo beat dùng tên cảnh làm tên thư mục (D-188), nên `scene` đã là beat.
- **Gốc của lớp (`LayerOrigin(file, pointer, scene)`):**
  - `resolve_includes` (`project/impl/scene_includes.py`) trả thêm, cho mỗi cảnh, chỉ số và dạng của nó trong tệp chứa nó (tệp chính: phần tử của `scenes`; tệp `include` là danh sách: phần tử của danh sách; tệp `include` là một đối tượng: chính đối tượng).
  - `SceneSpec` (`project/models/scene_model.py`) thêm trường `origin: tuple[str, str, bool] | None`: đường dẫn **tuyệt đối** của tệp, JSON Pointer RFC 6901 của cảnh, và cờ "lớp chỉ được tới" (sai khi cảnh dùng `$lang` cho cả cảnh hay cho `layers`, vì bản dịch được chọn trước khi đọc). `SceneFileReader.read` (`scene_file_reader.py`) điền, thay vì bỏ đi như hôm nay; bộ đọc không biết thư mục dự án. `ProjectVideoBuilder.build` đổi đường dẫn sang dạng tính từ `project.folder`; tệp nằm ngoài dự án (`--scenes`) giữ đường dẫn tuyệt đối viết bằng `/`.
  - Pointer của cảnh theo dạng tệp: `/scenes/<i>` (tệp chính), `/<i>` (tệp `include` là danh sách), rỗng (tệp `include` là đối tượng); pointer của lớp thêm `/layers/<j>`. Cờ "lớp chỉ được tới" sai thì pointer chỉ tới cảnh, không tới lớp (ngày 2026-11-30, 0 trong 24 tệp cảnh dùng `$lang` như vậy).
  - Một dạng duy nhất ở mọi chỗ (`--info`, phát hiện lint): `"<tệp tính từ thư mục dự án>#<pointer>"`, ví dụ `scenes/SC-3/scene.json#/layers/2`.
  - `SceneGraphBuilder.build_scene` nhận thêm tham số tùy chọn `origins: dict[int, LayerOrigin] | None = None`; `ProjectSceneBuilder` ghi vào đó với khóa `id()` của chính đối tượng lớp nó tạo. `ProjectVideoBuilder.build` (`project_video_builder.py`, người gọi duy nhất) giữ bảng và đưa vào kết quả dựng: `BuiltVideo` (`project/models/video_build.py`) thêm trường `origins`. `compose_video` (`video_build_cli.py`) trả kết quả đó cho `video-frame` và cho `lint_rules` (§3.3).
  - Lớp sinh từ khóa khác của cảnh cũng có pointer: tiêu đề cảnh (`TextLayer` từ khóa `title`) là `<pointer cảnh>/title`; dòng nguồn (`entry_source_lines`) lấy pointer của mục sinh ra nó. Chỉ lớp phụ đề và lớp không sinh từ tệp cảnh có `pointer` `null`. `TimedLayer` chỉ dùng trong `video-bench`, nên `id()` ở `video-frame` và lint là của lớp gốc; test giữ điều đó.
- Hàm lấy hộp mực của lớp bản đồ trong `TextOverlapRule._map_rects` tách thành `qa.ink_rects(layer, t, ctx, size)` dùng chung; lint và `--info` cho cùng một hộp.
- Mục tiêu: `--info --no-image` hai giây trên `VP-021_en` dưới 5 giây.

### 3.2a Ghi khóa mới vào khung JSON (EPIC-034D)
- `core.Reporter` thêm phương thức không trừu tượng `record_data(key: str, value) -> None`, mặc định không làm gì; `JsonReporter` ghi `key` vào khung. Khóa trùng khóa của khung (`vidkit`, `command`, `status`, `exit_code`, `error`, `findings`, `rows`, `outputs`, `messages`) là `ValueError`.
- `record_finding` thêm tham số `pointer=None`; `JsonReporter` ghi `pointer` cho mọi phát hiện (`null` khi không có). Chữ in cho người (không `--json`) giữ nguyên từng byte; khung JSON của các lệnh cũ có thêm khóa `pointer` trong mỗi phát hiện, đúng quy tắc chỉ thêm trường của D-179 §3.1.

### 3.3 Lint bố cục (tính năng 2, `VK-108`, EPIC-034F)
Bốn luật, mỗi luật một mã, chạy trong `video-build --lint-only` và lint của `video-make`. Phát hiện có `scene`, `second`, `pointer` và `fix`.
- **Đưa `pointer` vào `qa`:** `qa` không được nhập `project`, nên `lint_rules` (ở `project`) nhận `BuiltVideo.origins` và truyền cho từng luật mới một `Mapping[int, str]` (khóa `id()` của lớp, giá trị dạng `"<tệp>#<pointer>"` của §3.2) qua hàm khởi tạo; `qa.Finding` thêm trường `pointer: str | None = None` và `fix: str | None = None` (hôm nay `Finding` không có `fix`). Các chỗ gọi `record_finding` với phát hiện lint chuyển tiếp `pointer` và `fix`: `video_build_cli.py` (dòng 241), `video_make_cli.py` (dòng 201), `video_project_cli.py` (dòng 89), `video_scene_cli.py` (dòng 139).

| Mã | Bắt | Bật khi | Ngưỡng và nguồn |
| :--- | :--- | :--- | :--- |
| `LINT-SUBJECT` | Mực chữ đè vùng hình chính | Tệp cảnh có khóa mới `subjects`: `{"VA-01": [[x0, y0, x1, y1], ...]}`, chỉ nhận điểm ảnh (khóa camera nhận cả phần trăm, `subjects` thì không), cùng hệ tọa độ với khóa camera (điểm ảnh của ảnh sau khi cắt bằng `picture_tones`, vì camera dựng trên ảnh đã cắt) | Không ngưỡng: vùng do người viết cảnh khai |
| `LINT-SAFE-AREA` | Mực chữ (trừ phụ đề, đã có dải riêng) nằm trong vùng giao diện nền tảng che | `pack.json` có `lint.safe_area` `{"top", "bottom", "left", "right"}` (điểm ảnh của khung tham chiếu `Theme`) | Không có mặc định: YouTube không công bố vùng này trong trang trợ giúp; owner đo trên ảnh chụp màn hình |
| `LINT-CONTRAST` | Chữ khó đọc trên nền | `pack.json` có `lint.contrast` `{"min": số}` | Gợi ý 4.5 (WCAG chữ thường, SRC-531); WCAG viết cho trang web, nên chỉ là điểm bắt đầu |
| `LINT-GLYPH` | Ký tự không có trong phông | Luôn bật, mức `warning` | Không ngưỡng: lỗi của dữ liệu |

- `LINT-SAFE-AREA` khác lề `safe_left`, `safe_right` của `Theme`: lề `Theme` là chỗ công cụ đặt chữ (bố cục); `lint.safe_area` là vùng nút và chú thích của ứng dụng nền tảng che lên video. Hai số không thay nhau.
- `LINT-SUBJECT`: `Layer.protected_regions(t)` đổi thành `protected_regions(t, size)` (hôm nay chỉ `TimedLayer` chuyển tiếp nó; `tools/vidkit/docs/modules/scene.md` dòng 112 và `tools/vidkit/docs/CONTRACTS.md` dòng 217 sửa cùng commit). Đường đi của dữ liệu: `SceneFileReader.read` đọc `subjects` (`scene_file_reader.py`, nơi duy nhất dựng `SceneFileSpec`) → `SceneFileSpec.subjects` → `SceneScope` (dựng ở hai chỗ trong `project_scene_builder.py`, cả hai truyền `subjects`) (`project/models/video_build.py`) → các nhà máy lớp ảnh trong `layer_factories.py` (`ImageLayer` và `FX-02` `PanTiltReveal`) → lớp nhận vùng qua hàm khởi tạo. Lớp đổi vùng sang điểm ảnh khung qua `Camera.transform_at(t)` (lớp có camera) hay tỉ lệ và tâm như `ImageLayer.draw` (ảnh vừa khung). Không cần trừ phần cắt vì vùng đã ở hệ tọa độ sau khi cắt. Thời điểm kiểm như `LINT-OVERLAP`.
- `LINT-CONTRAST`, một thời điểm cho mỗi lớp chữ (giữa khoảng hiện của nó):
  - Chỉ xét lớp chỉ có nét chữ: `Layer` thêm thuộc tính không trừu tượng `glyph_only` (mặc định `False`; `TextLayer`, `SubtitleLayer`, `EditorialTitle` trả `True`). Thẻ, `mini_map`, `timeline`, `ruler_timeline` có tấm nền riêng nên không xét.
  - Vẽ riêng lớp chữ lên khung trong suốt (`Layer.draw` trên canvas trong suốt): lấy mặt nạ, màu chữ (màu đục nhiều nhất ở lõi mặt nạ) và màu viền (màu ở mép mặt nạ, nếu viền dày từ 2 × (bề rộng khung ÷ `Theme.reference_width`) điểm ảnh).
  - Vẽ khung đủ ở thời điểm đó; nền là trung vị độ sáng tương đối của các điểm ảnh trong vành rộng `ring` điểm ảnh quanh mặt nạ; `ring` = 6 × (bề rộng khung ÷ `Theme.reference_width`), tham số của luật.
  - Đạt khi `C(chữ, nền) >= min`, hoặc có viền và `C(chữ, viền) >= min` (viền tách chữ khỏi nền). `C` là tỉ số WCAG.
  - Bỏ qua thời điểm có lớp chuyển động (Remotion) đang hiện, vì lint chạy trước pha dựng chuyển động; số lớp bỏ qua in ở `messages`.
  - Mức `warning`. Đích thời gian: thêm dưới 30 giây vào `--lint-only` của `VP-021_en` (F đo).
- `LINT-GLYPH`:
  - `FontSource` thêm phương thức không trừu tượng `faces() -> tuple[ImageFont, ...]` (mặc định `(load(48), load(48, bold=True))`; `RoleFontSource` thêm phông các vai trò). Lớp chữ dùng `load(px, bold)`, còn thẻ, `object_caption` và lớp bản đồ dùng `load_role`; lớp không cho biết phông nó dùng.
  - Vì vậy luật báo một ký tự khi nó thiếu ở **mọi** phông của `faces()`: không báo nhầm khi chỉ một phông vai trò thiếu dấu. Giới hạn ghi ở USAGE §6: ký tự có trong một phông nhưng thiếu trong đúng phông lớp đang dùng thì luật không bắt; `--info` và mắt người vẫn cần.
  - Ký tự thiếu: bitmap của nó (`font.getmask`) trùng bitmap của U+10FFFD (vùng dùng riêng, chắc chắn không có). Phông không phải `FreeTypeFont`, hoặc ô `.notdef` rỗng, thì luật không kiểm được phông đó và ghi một dòng `messages` thay vì phát hiện.
  - Chữ của lớp chữ, thẻ, phụ đề và `props` chữ của `motions`; bỏ khoảng trắng. Lớp chuyển động có `text` rỗng, nên chữ của `motions` đi riêng: `ProjectVideoBuilder` gom các chuỗi chữ trong `props` của `spec.motions` vào trường mới `BuiltVideo.motion_texts` (kèm mã `VA-`), `lint_rules` truyền cho luật qua hàm khởi tạo như bảng gốc lớp.
- Khóa `subjects` vào `scene_keys` và giản đồ JSON (`video-describe --write-docs`); bảng mã ở USAGE §6.

### 3.4 So trước sau (tính năng 4, `VK-109`, EPIC-034G)
- `video-frame --compare <tệp cảnh cũ>` dùng chung mọi cờ chọn giây; không dùng cùng `--scenes`. Vẽ cùng các giây từ tệp cảnh cũ và tệp cảnh của dự án, ghi tờ hai cột `cũ | mới`, nhãn hàng là giây và số đo.
- Số đo mỗi khung: `mean` (trung bình độ lệch tuyệt đối 0..255 trên ba kênh) và `changed` (tỉ lệ điểm ảnh khác nhau ở bất kỳ kênh nào, ngưỡng 0). Hai ảnh do cùng công cụ vẽ trên cùng máy, không qua nén, nên khung không đổi cho 0.
- `frames[]` khi có `--compare`: `{"second", "scene", "image", "diff": {"mean", "changed"}}`, cộng các trường của §3.2 nếu có thêm `--info` (lấy từ bản mới).
- Giây nằm ngoài độ dài của một trong hai bản là lỗi có `fix` (hai bản có thể dài khác nhau).
- Lấy bản cũ: USAGE hướng dẫn `git show <commit>:<đường dẫn> > tệp` cho dự án một tệp, `git worktree add` cho dự án tách `include`.

### 3.5 Âm thanh dạng chữ (tính năng 5, `VK-110`, EPIC-034H)
- Lệnh mới `video-sound <dự án> [--scenes <tệp>] [--json]`: dựng cảnh (không vẽ khung), lập kế hoạch âm thanh, trộn vào `<output>/sound/`. Không đụng video, manifest hay bản rà.
- **Loại của cue:** `SoundCue` không mang loại, và không đổi. `video-sound` phân loại theo tệp cảnh, như cách `ProjectAudioPlanner` chọn tệp: bằng `project.voice` là giọng; bằng `project.music`, hoặc tên tệp bắt đầu bằng `"<m.id>_"` của một mục `music` trong cảnh, là nhạc; tên bắt đầu bằng `"<sfx.id>_"` của một mục `sfx` là tiếng động. Không theo thư mục: `VP-021_en`, `VP-014_en`, `VP-016_en` để nhạc và tiếng động chung một thư mục (`sounds` bằng `music_dir`).
- **Ba lần trộn:** tệp đủ dùng `built.loudness` (như `video-build`); tệp chỉ giọng và tệp chỉ nhạc trộn **không** chuẩn hóa độ to (`loudness=None`), để giữ chênh lệch thật giữa hai bên.
- **Đo:** `qa.MediaMeter` thêm hai phương thức trừu tượng: `levels_between(path, start, end) -> Levels` (ebur128 của đoạn) và `mean_between(path, start, end) -> float | None` (`volumedetect` của đoạn, cùng loại số `mean_db` mà bộ lập kế hoạch nhạc nền dùng). Cài ở `FfmpegMeter`, giả ở `tests/fakes/`.
- Khóa `sound`: `{"scenes": [{"scene", "start", "end", "lufs", "peak_dbfs", "voice_mean_db", "music_mean_db", "voice_over_music_db", "silences": [[s, e]], "cues": [{"file", "kind", "start", "end", "gain_db"}]}], "whole": {"lufs", "peak_dbfs"}}`. `lufs` và `peak_dbfs` đo trên tệp đủ; `peak_dbfs` là đỉnh mẫu (`Levels.peak`), không phải đỉnh thật. Chế độ chữ in một bảng theo cảnh.
- **Phát hiện** (mức `warning`; `video-sound` thoát 0 trừ khi lỗi):
  - `SOUND-UNDER`: cảnh có giọng (`voice_mean_db` cao hơn `silence_noise_db` của hồ sơ rà; `volumedetect` trả khoảng −91 dB khi im) và có nhạc, mà `voice_over_music_db` (hiệu hai `mean_db`, cùng đơn vị với `bed_below_db`) nhỏ hơn cận dưới của `bed_below_db` trong gói trừ một biên `under_margin_db`. Biên là tham số của lệnh; giá trị mặc định do EPIC-034H đặt từ độ dao động đo được giữa các cảnh của `VP-021_en` và ghi nguồn ở USAGE, vì mức trung bình theo cảnh dao động vài dB.
  - `SOUND-SILENCE`: khoảng lặng trong cảnh có giọng dài hơn `silence_seconds` (mức dưới `silence_noise_db`) của hồ sơ rà, như hàng `AU-4`.
- Lint `LINT-SFX-*` chạy kèm như ở `video-build`.

### 3.6 Kiểm môi trường (tính năng 6, `VK-111`, EPIC-034C)
- Lớp `EnvironmentProbe` (trừu tượng ở `project/contracts/environment.py`, cài ở `project/impl/environment_probe.py`; tiến trình con chạy qua một lớp được tiêm) trả các hàng `CheckRow` `ENV-1`...: Python; Pillow và `raqm` (`PIL.features.check`); ffmpeg và ffprobe; OpenCV (tùy chọn); Node.js; `tools/vidkit/remotion/node_modules`, `components.json`, `scripts/render_bridge.mjs`; bộ mã hóa phần cứng (qua `EncoderChooser`); với `--project`: tệp phông của gói. Thiếu thứ bắt buộc là `FLAG` kèm cách sửa; thiếu thứ tùy chọn là `INFO`.
- Lệnh mới `video-doctor [--project <dự án>] [--json]`; thoát 1 khi có `FLAG`, 0 khi chỉ có `PASS` và `INFO`.
- `video-check`: tệp cảnh có khóa `motions` mà phần Remotion chưa sẵn thì có phát hiện `CHECK-MOTION-DEPS` (`error`, `fix` "chạy `npm install` trong `tools/vidkit/remotion`").

### 3.7 Ước lượng thời gian (tính năng 7, `VK-112`, EPIC-034I)
- Sau mỗi lần dựng xong, `video-build` thêm một dòng vào `<project.output>/run-times.jsonl`: `{"quality", "workers", "encoder", "frames", "size", "phases"}`. `encoder` là bộ mã hóa đã chọn thật (không ghi `auto`). `phases` dùng đúng tên các dòng `phase ...` đang in: `scene build`, `lint`, `motion render`, `audio mix`, `render and encode`, `file probe checks`, `quality checks`, `contact sheets` (pha nào không chạy thì không có).
- Trước khi dựng, `video-build` (và `video-make`) in `estimate: khoảng N s` và ghi khóa `estimate` `{"seconds", "method", "parts"}`:
  - **`history`** (có lần dựng trước cùng `quality` và `encoder`): mỗi pha của lần gần nhất nhân tỉ lệ số khung; pha `render and encode` chia thêm tỉ lệ số tiến trình.
  - **`sample`** (chưa có lịch sử): vẽ trong bộ nhớ 3 khung không có lớp chuyển động, đều trong video, trên một tiến trình; `render and encode` ≈ trung bình × số khung ÷ số tiến trình. `motion render`, `audio mix` và phần mã hóa không ước được khi chưa có lịch sử: ghi trong `parts` là `null` và in "chưa biết".
- Ước lượng chạy sau khi `EncoderChooser` đã chọn bộ mã hóa thật (để so lịch sử theo `encoder`). Video mà mọi khung đều có lớp chuyển động: `sample` không vẽ được khung nào, `render and encode` là `null`.
- `--estimate-only`: in ước lượng rồi thoát 0; không dựng chuyển động, không ghi tệp nào (kể cả `motion_cache` và sổ thời gian).
- Đích: với `history`, sai số dưới 30% trên mỗi dự án trong hai dự án thật, mỗi dự án hai mức chất lượng (EPIC-034I đo). 30% là đích của thiết kế, không phải số đo; `sample` chỉ ghi sai số đo được.

### 3.8 Giá trị mới
Bảy lớp dữ liệu đông cứng vào danh sách ngoại lệ `VK-49` (D-072), owner duyệt Q-045 (SRC-532): `project.LayerOrigin`, `project.LayerInfo`, `project.FrameInfo`, `project.SceneSound`, `project.RunEstimate`, `project.SoundOptions`, `project.DoctorOptions`. Trường mới của lớp đã có: `FrameOptions` (các cờ ở §3.1, §3.2, §3.4), `qa.Finding.pointer` và `qa.Finding.fix`, `SceneSpec.origin`, `SceneFileSpec.subjects`, `SceneScope.subjects`, `BuiltVideo.origins`, `BuiltVideo.motion_texts`. Thay đổi hợp đồng: `Reporter.record_data` và `record_finding(pointer=)` (không trừu tượng), `SheetMaker.tile`, `Layer.protected_regions(t, size)`, `FontSource.faces` và `Layer.glyph_only` (không trừu tượng), `MediaMeter.levels_between`, `MediaMeter.mean_between` (doctest của `MediaMeter` liệt kê phương thức trừu tượng, sửa theo), `SceneGraphBuilder.build_scene(origins=)`, `resolve_includes` trả thêm chỉ số. Mỗi task thêm lớp của mình vào `DATA_ALLOWLIST` cùng commit với lớp đó.

### 3.9 Thiết kế cũ phải sửa
| Tài liệu | Mục | Sửa | Ai làm |
| :--- | :--- | :--- | :--- |
| [D-179](D-179_vidkit-json-output-envelope.md) | §3.1, §3.2 | Khóa `frames`, `sound`, `estimate`; `pointer` trong phát hiện; `record_data` | Task này (D-179 §4); mã ở D, E, H, I |
| `tools/vidkit/docs/CONTRACTS.md` | giản đồ khung; dòng 217 `protected_regions(t)` | Các khóa mới; chữ ký mới | D, E, H, I; F |
| `tools/vidkit/docs/modules/qa.md` | sơ đồ lớp `MediaMeter`, `SheetMaker` (dòng 131, 134); bảng `GridSheetMaker` (dòng 147) | `tile`, `levels_between`, `mean_between`, bốn luật mới | D, F, H |
| `tools/vidkit/docs/modules/scene.md` | dòng 112 `protected_regions(t)` | Chữ ký mới; bỏ câu "đã cài (EPIC-009O)" vì chỉ `TimedLayer` chuyển tiếp | F |
| `tools/vidkit/docs/modules/project.md` | lệnh, bộ dựng cảnh | `video-sound`, `video-doctor`, `--info`, `origins`, ước lượng | C, E, H, I |
| `tools/vidkit/docs/SAD.md` | hàng mô-đun | Nếu hàng của mô-đun đổi (quy tắc mã §6) | Task đổi mô-đun đó |
| `.agents/skills/use-vidkit/SKILL.md` | §2 bước 2, 3, 7; §3 "Look before you hand over" | Kiểm hộp bằng `--info` và `--sheet`; phương án dùng `--compare`; đầu phiên chạy `video-doctor`; trước khi giao đọc `video-sound` và lint bố cục | J (C đến I thêm dòng lệnh) |
| `.agents/skills/use-vidkit/references/scene-design.md` | khai cảnh | Khóa `subjects`; kiểm bằng `--info` | J |
| `.agents/skills/write-storyboard/SKILL.md` | §5 kiểm | Tờ `--scene ... --sheet` cho từng cảnh; `LINT-SUBJECT`, `LINT-GLYPH` không còn phát hiện | J |
| `.agents/skills/review-video/SKILL.md`, `.agents/skills/review-video/references/rubric.md` | §2 các bước; các mục âm thanh và tờ ghép | Đọc `video-sound`; lấy khung nghi vấn bằng `--info` | J |
| `.agents/skills/validate-production/SKILL.md` | bước 2a và §4 | `video-doctor` trước; mã lint mới; `--estimate-only` để chọn mức chất lượng; `video-sound` trước bản cuối | J |
| `.agents/skills/develop-vidkit/SKILL.md` | §3 kiểm | Thay đổi hình được kiểm bằng `video-frame --compare` trên dự án thật | J |
| `Docs/Documentary-System/common/workflows/P2_directing-and-creation/WORKFLOW_06_VISUAL_AND_SOUND.md` | kiểm hình và âm thanh | Tờ ghép theo cảnh; bảng `video-sound` | J |
| `Docs/Documentary-System/common/workflows/P3_production-and-qc/WORKFLOW_08_PRODUCTION_VALIDATION.md` | kiểm kỹ thuật | `video-doctor`, lint bố cục, `video-sound` | J |
| `Docs/Documentary-System/common/artifact-templates/08_FINAL_QC.template.md` | dòng 29, 75 (soát tờ ghép từng giây) | Thêm `video-sound`, lint bố cục, `--info` cho khung nghi vấn | J |
| `tools/vidkit/docs/TUTORIAL.md` | lần chạy đầu | Bắt đầu bằng `video-doctor` | J |
| [D-119](D-119_vidkit-storyboard-preview-gate-before-full-render.md), [D-180](D-180_vidkit-storyboard-with-estimated-timing.md) | cổng storyboard | Không đổi: tờ của `video-frame` là công cụ kiểm, không thay tờ owner duyệt | — |

### 3.10 Ca test bắt buộc
- 3.1: cảnh rỗng (không có lớp) vẫn chọn được bằng `--scene`; dải theo bước và theo số khung; `--scene` đầu, giữa, cuối, kể cả khung cuối của cảnh cuối; `--join` qua chuyển cảnh và qua cắt thẳng; `--join` ở cảnh cuối là lỗi; vượt trần; tờ của `video-review` không đổi byte.
- 3.2: hộp của lớp chữ khớp vùng điểm ảnh khác nền trên khung vẽ thật (sai số tối đa 2 điểm ảnh: làm tròn tọa độ và khử răng cưa ở mép chữ); `pointer` (dạng `"<tệp>#<pointer>"`) với dự án một tệp, với tệp `include` là danh sách, với tệp `include` là đối tượng, và với cảnh đứng đầu một tệp `include`; `--no-image` không ghi PNG.
- 3.2a: `record_data` từ chối khóa của khung; chữ (không `--json`) của các lệnh cũ không đổi byte.
- 3.3: mỗi luật một ca dương, một ca âm; `LINT-SAFE-AREA`, `LINT-CONTRAST` không chạy khi gói không khai; `LINT-SUBJECT` với ảnh bị cắt bằng `picture_tones` (vùng khai theo hệ tọa độ sau khi cắt); `LINT-CONTRAST` bỏ qua thẻ có tấm nền; `LINT-CONTRAST` chữ trắng viền đen trên nền sáng là ca âm; `LINT-GLYPH` với chữ có dấu tiếng Việt trên phông thiếu dấu, và phông `.notdef` rỗng cho dòng `messages`.
- 3.4: hai tệp giống nhau cho 0; đổi một hộp camera chỉ đổi giây của cảnh đó; hai bản dài khác nhau và giây ngoài bản ngắn là lỗi.
- 3.5: tệp chỉ giọng và tệp chỉ nhạc không qua `loudnorm` (kiểm lệnh ffmpeg); `lufs` cả video khớp `AU-` của `video-review` trong 1 LU (đích; 1 LU là sai số làm tròn chấp nhận được giữa hai lần đo cùng bộ lọc ebur128 trên hai tệp trộn cùng kế hoạch); cảnh không giọng hay không nhạc không có `SOUND-UNDER`; phân loại cue theo tệp cảnh, kể cả dự án có `sounds` bằng `music_dir`; cảnh im không tính là có giọng.
- 3.6: thiếu `node_modules` (thư mục tạm) cho `FLAG` và `CHECK-MOTION-DEPS`; đủ thì không; chỉ có `INFO` thì thoát 0.
- 3.7: lịch sử giả cho đúng phép nhân; `--estimate-only` (kể cả dự án có `motions`) không ghi tệp nào; `encoder` ghi bộ mã hóa thật.
- Mọi lệnh và cờ mới: test khung `--json` (D-179); chữ không đổi khi không có cờ mới.

## 3a. Kiểm theo nguyên tắc dự án

| Nguyên tắc | Passes? | Evidence |
| :--- | :--- | :--- |
| 1 Evidence over assertion | ✅ | §1 đọc mã và đo ngày 2026-11-30; ngưỡng tương phản có nguồn (SRC-531); vùng an toàn không có số mặc định; 30%, 40 giây, 30 giây ghi là đích |
| 2 One source of truth | ✅ | Một lệnh vẽ khung; hộp mực dùng chung; ngưỡng âm thanh lấy từ gói và hồ sơ rà; vùng an toàn tách khỏi lề `Theme` có lý do |
| 6 Smallest end-to-end first | ✅ | Không thêm gói, công cụ hay dịch vụ |
| 8 Human gates never bypassed | ✅ | Giá trị mới owner đã duyệt (Q-045); cổng storyboard của owner giữ nguyên |
| 12 Remake, never copy | không đụng | Không đụng nội dung |
| Reversible | ✅ | Cờ và lệnh mới; luật mới bật qua gói hay dữ liệu |

## 4. Consequences
- SPEC có `VK-106` đến `VK-112` (mốc `S`; task cài đặt chuyển thành `B` cùng commit với test). USAGE §2, §6 và hướng dẫn `use-vidkit` đổi cùng commit với từng lệnh.
- D-179 ghi phần thêm khóa ở §4 của nó.
- Khó hơn: `video-frame` có nhiều cờ; nhóm cờ loại trừ nhau phải được `argparse` kiểm. Các task phải chạy theo chuỗi ở §3.0.

## 5. Open questions
| ID | Question | Blocks | Asked on |
| :--- | :--- | :--- | :--- |
| Q-045 | Thêm bảy lớp dữ liệu đông cứng ở §3.8 vào danh sách ngoại lệ `VK-49`? ✅ Owner duyệt 2026-11-30 (SRC-532); task cài đặt thêm từng lớp vào `DATA_ALLOWLIST` cùng commit với lớp đó | EPIC-034C, E, F, G, H, I | 2026-11-30 |

## 6. Review log
- **2026-11-30, vòng 1** (EPIC-034B; phiên có ngữ cảnh riêng, chỉ đọc, cùng loại model): FAIL, 2 lỗi chặn, 9 lỗi lớn, 13 lỗi nhỏ. Chặn: cue không mang loại (sửa §3.5: phân loại theo đường dẫn); các task song song sửa chung tệp và cần `record_data` trước (sửa §3.0, §3.2a). Lớn: trộn phụ bị chuẩn hóa độ to và đơn vị so với `bed_below_db` (§3.5); gốc lớp chưa đủ cụ thể (§3.2); `qa` không lấy được `pointer` (§3.3); `LINT-GLYPH`, `LINT-CONTRAST` cần dữ liệu lớp không có, cách đo tương phản báo nhầm và tốn thời gian (§3.3); ngưỡng 8 mức không có nguồn (§3.4, đổi thành 0); `sample` ghi tệp và thiếu định nghĩa (§3.7); bảng §3.9 thiếu tài liệu mô-đun, mẫu QC và thang rà; thiếu đích thời gian tờ 20 khung (§3.1). Nhỏ: đã sửa ở §3.1 đến §3.7, §3.10. Chưa rà lại phần sửa.
- **2026-11-30, vòng 2** (EPIC-034B; phiên mới, chỉ đọc): FAIL, 1 lỗi chặn, 4 lỗi lớn, 7 lỗi nhỏ. Đã xác nhận sửa xong: trộn phụ và đơn vị, ngưỡng so ảnh, ước lượng `sample`, bảng §3.9, đích thời gian. Chặn: phân loại cue theo thư mục sai ở `VP-021_en` (nhạc và tiếng động chung thư mục), sửa §3.5 theo tệp cảnh. Lớn: hai chuỗi vẫn chung tệp mã (§3.0 đổi thành một chuỗi); gốc lớp không tới được bộ dựng và lint (§3.2: `SceneSpec.origin`, `BuiltVideo.origins`); pointer sai trong tệp `include` và hai dạng khác nhau (§3.2: một dạng, theo dạng tệp); `subjects` thiếu đường đi dữ liệu và mâu thuẫn hệ tọa độ, `LINT-CONTRAST` đo nhầm tấm nền của thẻ (§3.3). Nhỏ: phông theo vai trò (báo khi thiếu ở mọi phông, ghi giới hạn), `Finding.fix`, `CONTRACTS.md` dòng 217, `ring` và viền theo khổ khung, lệnh kiểm cần `prepare.py` và dự án có nhạc, `SOUND-UNDER` cần ngưỡng giọng và biên, cảnh rỗng và các ca biên của ước lượng: đã sửa ở §3.1 đến §3.10. **Đã hết hai vòng rà (quy tắc `develop-vidkit`); phần sửa của vòng 2 chưa được rà.**
- **2026-11-30, vòng 3** (EPIC-034B; phiên mới, chỉ đọc, phạm vi phần sửa của vòng 2; owner cho chạy thêm vòng này): **PASS**, không lỗi chặn, không lỗi lớn; mọi phát hiện của vòng 2 xác nhận đã sửa trên mã. 11 lỗi nhỏ đã sửa trong bản 1.3: đường dẫn tệp gốc tính ở `ProjectVideoBuilder` (bộ đọc không biết thư mục dự án); pointer cho tiêu đề và dòng nguồn; cờ `$lang`; chữ của `motions` đi qua `BuiltVideo.motion_texts`; `slots` là thuộc tính; `subjects` chỉ nhận điểm ảnh; và sửa chữ trong hợp đồng (thiếu tệp ở F, lệnh kiểm trần khung của D, số phiên bản, cách phân loại ở H, câu tệp chung ở E và F, phương tiện của `VP-021_en` chỉ có ở thư mục làm việc chính). Phần sửa sau vòng 3 là lỗi nhỏ, không rà lại.
