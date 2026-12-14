# vidkit — Thiết kế mô-đun `timeline`

**Trạng thái:** v0.6 (EPIC-041C, 2026-12-04: `project` nối đường timeline, `VK-166` đến `VK-169` ở mức `B`; chi tiết nối ở [project.md](project.md) §14); v0.5 (cài đặt EPIC-041B và EPIC-041D: mô-đun thuần `timeline`); v0.3, đã sửa theo rà soát độc lập vòng 1 và vòng 2 (§10); hết hai vòng rà, điểm sửa của v0.3 do người viết đối chiếu mã, rà lại cùng mã ở `EPIC-041F`. **Đặc tả:** [SPEC](../SPEC.md) `VK-162..VK-169`. **Kiến trúc:** [SAD](../SAD.md) §4. **Thuật ngữ:** [Vocabulary §4](../../../../Docs/VOCABULARY/README.md#4-thuật-ngữ-bộ-công-cụ-dựng-video-vidkit). **Quyết định:** [D-211](../../../../Docs/Decisions/D-211_vidkit-timeline-source-of-truth.md), [D-212](../../../../Docs/Decisions/D-212_voice-split-per-line-for-all-niches.md), [D-213](../../../../Docs/Decisions/D-213_accept-pro013-timeline-epic.md), [PRO-013](../../../../Tasks/proposal/PRO-013.md).

## At a glance
- **Vấn đề:** thời gian của video nằm ngoài tệp cảnh (giọng dài, `.srt`, mốc `say`); khung hình viết bằng pixel; không thấy cái gì chạy song song (PRO-013 PRB-1..PRB-3).
- **Mục tiêu:** một tệp `timeline.json` cho mỗi lần dựng (`VP-nnn`, một ngôn ngữ) là gốc thời gian duy nhất: các track, mỗi clip có giây bắt đầu và độ dài rõ; khung `0..1`, `focus`, `zoom`; mỗi câu một tệp âm thanh; phụ đề sinh từ chữ của clip thoại.
- **Cách làm:** mô-đun thuần `timeline` đọc dữ liệu đã nạp, tính giây của mọi clip, kiểm lỗi hình học, rồi **biên dịch xuống dữ liệu thuần** (bộ giá trị, `dict`). `project` đổi dữ liệu đó sang mô hình cảnh hiện có (`SceneFileSpec`, `SceneSpan`, `Cue`, `SoundCue`), đo tệp, ghép giọng, viết phụ đề, rồi dùng lại bộ dựng cảnh, bộ trộn, lint.
- **Không làm:** thay bộ vẽ, hiệu ứng, lint hiện có, mix; giao diện; chuyển video cũ (D-211); mốc `say` và dò mốc lời trên đường mới (D-212).
- **Xong khi:** `VK-162..VK-169` có test có tên và đạt; bản dài EN Pilot 01 dựng từ `timeline.json` (EPIC-041E).

## 1. Trách nhiệm và ranh giới
- **`timeline` (mới, thuần):** kiểu giá trị của tệp; tính giây (số hoặc tham chiếu `after`/`with`); kiểm hình học (`TL-01..TL-14`); biên dịch xuống dữ liệu cảnh cấp thấp (`cameras` tỷ lệ, `layers` kèm độ dời giờ của clip) và danh sách âm thanh, phụ đề dạng bộ giá trị; bảng "timeline đã tính ra". Không vào ra tệp, không gọi ffmpeg, không nhập `project`, `audio`, `scene`.
- **`project` (đổi):** nạp `timeline.json`; đo độ dài tệp âm thanh (`MediaProbe`) và cỡ ảnh (`ImageSource` có sẵn); kiểm mọi tệp với sổ tài sản (`VK-20`); ghép track `voice` thành `build/timeline_voice.wav`; viết `build/timeline_subtitles.srt`; đổi dữ liệu biên dịch sang `SceneFileSpec`, `SceneSpan`, `Cue`, `SoundCue`; gọi bộ dựng cảnh và bộ trộn hiện có; chọn đường dựng theo `project.json`; lệnh `video-timeline`.
- **Đổi nhỏ ở mô hình cảnh (EPIC-041B):** `SceneSpec.join` (chuyển cảnh **vào** cảnh này) và `ProjectSceneBuilder.build_scene` dùng danh sách chuyển cảnh theo từng cặp cảnh thay cho một `join` chung (§4.4). Đường `scenes.json` giữ hành vi: không ghi `join` ở cảnh thì dùng `join` của tệp hoặc của gói như hôm nay.
- **Giữ nguyên:** `core`, `fx`, `comic`, `render`, `media`, `qa` (lint chạy trên cảnh đã biên dịch), `audio` (đọc `.srt` sinh ra, tách dòng phụ đề, trộn, đo `LUFS`).
- **Ngoài phạm vi đường mới:** `say`, `shots` (`intent`), `legacy_segments`, căn cảnh theo lời (`WordSceneAligner`), ước lượng phụ đề từ kịch bản, `phrases`/`$lang`. Chúng phục vụ `scenes.json` và được gỡ ở EPIC-041G.

## 2. Hợp đồng công khai
Tên kiểu mang tiền tố `Edit` để không trùng hiệu ứng `timeline` (FX-15, `Timeline`, `TimelineLayerSpec`) và `VoiceTimeline`; tên mô-đun giữ `timeline` (Vocabulary §4).

### 2.1 Kiểu dữ liệu (`timeline/models/`, `@dataclass(frozen=True)`, bảng dùng `MappingProxyType` hoặc bộ cặp)
| Kiểu | Trường chính | Bất biến |
| :--- | :--- | :--- |
| `EditTime` | `seconds: float \| None`, `clip: str \| None`, `edge: "start" \| "end"`, `plus: float = 0` | đúng một trong `seconds` và `clip`; `seconds ≥ 0` |
| `EditFrame` | `box: (x0, y0, x1, y1) \| None` tỷ lệ của ảnh, `focus: str \| None`, `zoom: float \| None`, `anchor: "center" \| "left" \| "right" \| "top" \| "bottom" \| None` (cài đặt: khóa không ghi là `None` để `move` thừa kế từ `frame`; bộ vừa khung dùng `zoom` 1 và `anchor` `center` khi cả hai đều không ghi; `inherit(base)` gộp) | `0 ≤ x0 < x1 ≤ 1`, `0 ≤ y0 < y1 ≤ 1`; `zoom ≥ 1`; `box` và `focus` không cùng lúc |
| `EditClip` | `id`, `kind` (của track), `start: EditTime \| None`, `end: EditTime \| None`, `duration: float \| "end" \| None`, `picture`, `frame`, `move`, `layer` (bộ cặp khóa của một lớp `scenes.json`, có `fx`, giữ nguyên), `audio`/`sound`, `text`, `subtitle: bool`, `source`, `gain_db`, `below_voice_db`, `fade_in`, `fade_out`, `loop`, `transition`, `pointer` | `id` duy nhất trong tệp; không cùng lúc `end` và `duration`; khóa bắt buộc theo `kind` (`TL-11`) |
| `EditTrack` | `name`, `kind: "video" \| "overlay" \| "voice" \| "sfx" \| "bgm"`, `clips` | thứ tự track là thứ tự chồng hình |
| `EditPicture` | `id` (`VA-nn`), `file` (đường dẫn tương đối với tệp timeline), `subjects: ((tên, box tỷ lệ), ...)`, `tone` (như `picture_tones`) | `box` tỷ lệ như `EditFrame` |
| `EditTimeline` | `schema`, `pictures`, `clips_table` (video nguồn, như `clips` cũ), `motions`, `loudness`, `tracks` | đúng một track `video` (có ít nhất một clip) và nhiều nhất một track `voice` |
| `EditDefaults` | `join_fx`, `join_seconds`, `transitions` (tên → `(fx, seconds)`), `curve` (`smooth` hoặc `linear`), `bed_below_db: (min, max)`, `bed_default_db` | kiểu giá trị của `timeline`; `project` điền từ gói ngách, nên `timeline` không nhập gói |
| `PlacedClip` | `clip`, `start`, `end` (giây video) | `0 ≤ start < end` |
| `EditIssue` | `code` (`TL-nn`), `message`, `pointer`, `fix` | mọi lỗi có `pointer` và `fix` |
| `CompiledEdit` | `scenes: tuple[dict]` (một cảnh dạng khóa `scenes.json` cho mỗi clip track `video`), `times: tuple[tuple[(int, float, float), ...]]` (mỗi cảnh: chỉ số lớp, độ dời, độ dài), `spans: tuple[(tên, start, end)]`, `voice: tuple[(file, start, seconds, gain_db)]`, `sounds: tuple[(file, start, seconds, kind, level_db, fade_in, fade_out, loop)]`, `lines: tuple[(start, end, text)]`, `seconds`, `table: tuple[PlacedClip]` | chỉ kiểu Python thuần; cảnh và dòng sắp theo giây |

### 2.2 Cổng do mô-đun này khai báo (`timeline/contracts/`, `abc.ABC`)
- `KeyCatalogue.unknown(fx: str, layer: Mapping) -> tuple[str, ...]` — khóa lạ của một lớp theo danh mục `VK-98`; `project` cài bằng danh mục `scene_keys` có sẵn.
- `EditParser.parse(data: Mapping, file: str, keys: KeyCatalogue) -> EditTimeline` — kiểm khóa cấp tệp, track, clip theo giản đồ; kiểm khóa trong `layer` của clip theo danh mục khóa `VK-98` của hiệu ứng đó (`keys` là cổng tra cứu do `project` tiêm, vì danh mục nằm ở `project/models`); báo `TimelineError` có `pointer`, `fix`, gợi ý khóa gần đúng.
- `EditResolver.resolve(spec, lengths: Mapping[str, float]) -> tuple[PlacedClip, ...]` — `lengths` là độ dài tệp âm thanh theo id clip, do `project` đo.
- `EditChecker.check(spec, placed, lengths, picture_sizes, defaults: EditDefaults) -> tuple[EditIssue, ...]` — luật §4.3 (cài đặt EPIC-041D: `GeometryEditChecker(fitter, frame_size)` nhận cỡ khung video ở hàm dựng để `TL-07` đo được hộp sau khi phủ, nên chữ ký `check` giữ nguyên; `TL-05` và `TL-09` do bộ giải ném, `EditIssue.of(lỗi)` đưa vào cùng danh sách; danh sách sắp theo `pointer`, `code`); không luật nào bật tắt theo ngách (đúng sai của tệp, không phải gu kênh); `defaults` cho khoảng mức nhạc và độ dài chuyển cảnh.
- `FrameFitter.fit(frame: EditFrame, picture_size, frame_size, subjects) -> (x, y, w)` — cổng thứ sáu (cài đặt EPIC-041B): khung tỷ lệ thành tâm và bề rộng khung cắt, đều là tỷ lệ của ảnh; `RatioFrameFitter` cài; `SceneEditCompiler` nhận nó qua hàm dựng.
- `EditCompiler.compile(spec, placed, picture_sizes: Mapping[str, (w, h)], frame_size: (w, h), defaults: EditDefaults) -> CompiledEdit` — `picture_sizes` là cỡ điểm ảnh từng ảnh sau `tone` (cắt), do `project` đo; `defaults` là mặc định của gói (chuyển cảnh, đường cong, mức âm thanh); không hằng số kênh trong mã (quy tắc mã §9).

### 2.3 Lớp mô-đun cung cấp (`timeline/impl/`)
`JsonEditParser`, `GraphEditResolver`, `GeometryEditChecker` (EPIC-041D), `SceneEditCompiler`, `RatioFrameFitter` (khung tỷ lệ → hộp điểm ảnh, §4.5), `EditTable` (cài ở EPIC-041D, cài cổng thứ bảy `EditTableWriter`: `rows`, `text`, `data`; bảng đã tính ra, dạng chữ và JSON). Cài ở EPIC-041B: `json_edit_parser.py` (+ `edit_readers.py`), `graph_edit_resolver.py`, `ratio_frame_fitter.py`, `scene_edit_compiler.py` (+ `edit_sound_lines.py`); bảng khóa nằm ở `models/edit_keys.py` và giản đồ lặp lại đúng tập khóa đó (test hai chiều).

## 3. Phụ thuộc
- `timeline` nhập `core` (`VidkitError`). Thuần: thêm vào `PURE` của `test_dependencies.py`. Không nhập `scene`, `fx`, `intent`, `audio`, `project`.
- `project` nhập `timeline` (gốc lắp ghép duy nhất), cài cổng `KeyCatalogue` bằng danh mục `scene_keys` có sẵn. `SAD.md` §4: `project --> timeline --> core`.

```mermaid
flowchart LR
    J["timeline.json"] --> P["project: nạp tệp"]
    P --> D["project: đo tệp âm thanh, cỡ ảnh, kiểm sổ tài sản"]
    P --> TP["timeline: EditParser"]
    TP --> TR["timeline: EditResolver"]
    D --> TR
    TR --> TC["timeline: EditChecker"]
    TC --> TX["timeline: EditCompiler"]
    TX --> S["project: SceneFileSpec, SceneSpan"]
    TX --> V["project: ghép track voice"]
    TX --> C["project: tách dòng, viết phụ đề sinh ra"]
    S --> B["bộ dựng cảnh hiện có"]
    V --> M["bộ trộn hiện có, -14 LUFS"]
    C --> B
    B --> R["video-frame, video-scene, video-build, lint"]
    M --> R
```

## 4. Hành vi và thuật toán

### 4.1 Tệp và quy ước (giản đồ: [timeline.schema.json](../schema/timeline.schema.json))
- **Giây:** `start`, `end`, `duration` của clip là giây video. Mọi giờ **bên trong** `layer` của một clip (`span`, `at`, `until`, khóa `t` của `keys`, `emphasis`, `marks`, …) là giây **tính từ đầu clip**, như khung hóa trong một clip của phần mềm dựng phim; `"end"` là cuối clip. Trình biên dịch không viết lại các khóa này mà ghi độ dời của clip cho lớp (§4.6).
- **Tham chiếu, một cặp cách viết:** số giây; `{"after": id, "plus": s}` = cuối clip `id` + `s`; `{"with": id, "plus": s}` = đầu clip `id` + `s`. Đúng một trong `after` và `with`; `plus` mặc định 0, được âm. Dùng cho cả `start` và `end` (hình giữ đến hết câu `T05`: `"end": {"after": "T05", "plus": 0.3}`).
- **Track `video`:** clip nối liền nhau; bỏ `start` nghĩa là ngay sau clip trước; clip đầu bắt đầu ở 0 (`TL-10`). **Độ dài video = cuối clip cuối của track `video`**; không có `tail` (kéo dài clip cuối nếu cần giữ hình).
- **Track khác:** `start` bắt buộc. Clip âm thanh bỏ `end`/`duration` thì lấy độ dài tệp. `duration: "end"` = đến hết video.
- **Quy ước bám lời (PRO-013 §2.2):** thứ gì phải khớp một câu thoại ghi `start`/`end` bằng tham chiếu tới clip thoại đó; chỉ thứ không bám lời mới ghi số. Thu lại giọng thì clip bám lời tự dời.
- **Hình nền:** clip `video` ghi **đúng một** trong `picture` (ảnh + `frame`, `move`) và `layer` (một lớp bất kỳ viết như trong `scenes.json`, ví dụ `{"fx": "comic-motion", "picture": "MF-04", …}`). Khóa của lớp nằm trong `layer`, không trộn với khóa của clip, nên `id`, `text`, `source`, `span` của lớp không đụng khóa cùng tên của clip. `source` của clip là dòng nguồn (CH-9), như `source` của cảnh cũ.
- **Overlay:** clip `overlay` có `layer`, `start` và một trong `end`, `duration`; chồng theo thứ tự track; nằm trọn trong một clip `video` (`TL-06`); overlay kết thúc ở điểm cắt thì tắt ngay ở điểm cắt, không chạy vào chuyển cảnh; `source` được ghi khi lớp hiện ảnh của bên thứ ba.
- **Âm thanh:** `voice` (`audio`, `text`, `subtitle`, `gain_db` lệch so với mức đo của câu, mặc định 0); `sfx` (`sound`: `SFX-nn` hoặc tệp; `gain_db` lệch so với mức SFX của gói; `fade_in`, `fade_out`); `bgm` (`sound`, `below_voice_db` trong khoảng `bed_below_db` của gói, mặc định `bed_default_db`; `fade_in`, `fade_out`; `loop`; bắt buộc `end` hoặc `duration` vì có thể lặp, thường `"duration": "end"`). Track `bgm` dùng cho mọi nền dưới giọng: nhạc và tiếng không khí (mưa, quán café).
- **Phụ đề:** mỗi clip `voice` có `text` và `subtitle` khác `false` cho chữ phụ đề trong `start..end` của clip, tách dòng bằng `CaptionSplitter` có sẵn như hôm nay; kiểu chữ, chỗ đặt lấy từ gói.
- **Chuyển cảnh:** `transition` trên clip `video` là chuyển **vào** clip này (tên chuyển cảnh của gói, VK-126, hoặc `{"fx", "seconds"}`); không ghi thì dùng `join` của gói; clip đầu không có `transition` (`TL-13`).
- **Chỉ một track `voice`**, để phụ đề không chồng nhau; thoại hai người vẫn nằm trên một track (mỗi câu một clip).

### 4.2 Giải thời gian (`GraphEditResolver`)
Đồ thị: mỗi clip phụ thuộc clip mà `start`/`end` tham chiếu, và clip trước trên track `video` khi bỏ `start`. Sắp topo; id lạ hoặc vòng là `TL-05` (kèm chuỗi id, gợi ý id gần đúng). `duration` số → `start + duration`; âm thanh không ghi → độ dài tệp; `"end"` giải sau cùng, khi đã có cuối video. Cuối video chỉ tính từ track `video`, nên nhạc và SFX không kéo dài video.

### 4.3 Luật kiểm (`TL-nn`, mọi luật là lỗi chặn dựng)
| Mã | Luật | `fix` gợi ý |
| :--- | :--- | :--- |
| `TL-01` | Hai clip chồng nhau trên cùng một track `voice` | dời `start` clip sau hoặc dùng `{"after": id}` |
| `TL-02` | Khoảng trống giữa hai clip track `video` | kéo dài clip trước hoặc bỏ `start` để nối liền |
| `TL-03` | Clip vượt cuối video | rút `duration` hoặc dùng `"end"` |
| `TL-04` | Clip âm thanh dài hơn tệp nguồn | bỏ `duration`, hoặc `loop` (nhạc) |
| `TL-05` | Tham chiếu tới id không có, hoặc vòng | sửa id (gợi ý gần đúng) hoặc bỏ một tham chiếu của vòng |
| `TL-06` | Clip `overlay` vắt qua hai clip `video` | tách overlay, hoặc kéo dài clip `video` |
| `TL-07` | `frame`/`move` sai: ngoài `0..1`, `zoom < 1`, `focus` không có trong `pictures`, hộp sau khi phủ khung vượt ảnh | sửa hộp, giảm `zoom` hoặc thêm chủ thể |
| `TL-08` | Hai clip track `video` chồng nhau | dời `start` hoặc bỏ `start` để nối liền |
| `TL-09` | Giây âm, `duration ≤ 0`, `end ≤ start` | sửa số; thường do `plus` âm quá lớn |
| `TL-10` | Clip đầu track `video` không bắt đầu ở 0 | bỏ `start` hoặc ghi `0` |
| `TL-11` | Thiếu khóa bắt buộc theo track; clip `video` ghi cả `picture` lẫn `layer` (hoặc không ghi cái nào); hơn một track `video` hoặc `voice` | thêm khóa còn thiếu, giữ một trong hai, gộp track |
| `TL-12` | `below_voice_db` ngoài khoảng `bed_below_db` của gói; `bgm` thiếu cả `end` lẫn `duration` | đưa về trong khoảng; ghi `end` hoặc `"duration": "end"` |
| `TL-13` | `transition` trên clip đầu; chuyển cảnh vào cộng chuyển cảnh ra dài hơn clip (hôm nay `SequentialScene` báo lỗi không có `pointer`) | bỏ `transition`, rút `seconds`, hoặc kéo dài clip |
| `TL-14` | Đường cong của camera tỷ lệ không phải `smooth` hoặc `linear` (`curve` với đơn vị tỷ lệ chưa có, VK-150) | dùng `smooth` hoặc `linear` |

Mỗi luật có một test unit tên `test_vk165_tl<nn>_…`. Giản đồ bắt phần lớn lỗi khóa khi soạn trong trình soạn thảo; bộ đọc vẫn tự kiểm mọi luật, kể cả phần giản đồ không diễn tả được (`x0 < x1`, số track, giây).

### 4.4 Biên dịch (`SceneEditCompiler`)
1. Mỗi clip `video` thành một cảnh `SC-<id>`: độ dài `end - start`; `spans` = `(SC-<id>, start, end)`; các khoảng nối liền (`TL-02`, `TL-08`).
2. **Chuyển cảnh:** cảnh có `join` = chuyển vào nó (`transition` hoặc `join` gói). Ngữ nghĩa giữ như `SequentialScene` hôm nay: ranh giới khoảng là điểm cắt; cảnh trước được vẽ tiếp `seconds` giây sau điểm cắt để hòa vào cảnh sau (camera giữ khóa cuối). Không giây nào của timeline bị dời. Test module: bảng `table` bằng ô (`slot`) thật của `SequentialScene` từng khung.
3. Lớp nền: clip `picture` → camera tỷ lệ (`units: "ratio"`, VK-150; khóa `t=0` từ `frame`, khóa `t=duration` từ `move`; `through` = số giây của chuyển cảnh ra, để chuyển động chạy tiếp trong đoạn hòa thay vì đứng hình) + lớp ảnh; clip `layer` → lớp đó. **Lớp nền không ghi `span`**: mặc định của bộ dựng (`span_of`, `factory_helpers.py`) đã phủ cả đoạn chạy tiếp vào chuyển cảnh; ghi `[0, duration]` sẽ tắt lớp trong đoạn hòa.
4. Overlay: vào cảnh chứa nó với độ dời `offset = start - cảnh.start` và độ dài `end - start` (§4.6); nếu `layer` không ghi `span` thì `span` là `[0, end - start]` giây của clip.
5. `source` của clip `video` → `source` của cảnh.
6. Âm thanh: `voice` → `(tệp, start, seconds, gain_db)`; `sfx`, `bgm` → `(tệp, start, seconds, kind, level_db, fade…)`. Mức tính ở `project` bằng bộ lập mức có sẵn (`ProjectAudioPlanner`: SFX theo mức trung bình của giọng và `sfx_gain_db`; nhạc bằng `BelowVoiceBedPlanner(*pack.bed_below_db)`), rồi các lint âm thanh có sẵn chạy như hôm nay.
7. Phụ đề: `lines` = `(start, end, text)` từng clip thoại; `project` tách dòng bằng `CaptionSplitter` rồi tạo `Cue`.
8. `table`: bảng clip đã tính ra, cho `video-timeline` và `video-frame --info`.

### 4.5 Khung tỷ lệ (`RatioFrameFitter`)
- Khung đầu ra có tỷ lệ `W:H` của video. `box` là vùng của ảnh (tỷ lệ theo cỡ ảnh đo được). Hộp được nới thành tỷ lệ `W:H` quanh tâm của nó (**phủ**, không viền đen), rồi dời vào trong ảnh nếu lòi ra; nếu vẫn lớn hơn ảnh là `TL-07`.
- Không `box`, `zoom: 1`: hộp `W:H` lớn nhất nằm trong ảnh, đặt theo `anchor`. `focus`: tâm là tâm hộp chủ thể; hộp = hộp lớn nhất chia `zoom`, dời vào trong ảnh.
- `move` là khung cuối clip; khóa nào không ghi thì lấy từ `frame`. Đường cong lấy từ gói (`defaults.curve`), chỉ `smooth` hoặc `linear` (`TL-14`).
- `subjects` tỷ lệ được `project` đổi sang điểm ảnh của ảnh cho lint chủ thể (`LINT-SUBJECT`, VK-108).

### 4.6 Giờ của lớp tính từ đầu clip (độ dời của clip)
- Mọi giờ trong lớp được bộ dựng đổi sang giây cảnh qua `scope.at` (`SceneScope`, cổng `MomentResolver`). Trình biên dịch trả kèm mỗi cảnh một bảng `times` (chỉ số lớp → `(offset, length)`), nằm ngoài khóa của lớp; `ProjectSceneBuilder` dựng lớp đó với `ClipMomentResolver(offset, length)` (`project/impl/`): số `x` → `offset + x`, `"end"` → `offset + length`. Không viết lại khóa nào, nên giờ lồng trong danh sách và đối tượng (`keys`, `emphasis`, `marks`, `bursts`, `time_map`, `group.layers`, `target_span`, …) đều theo clip mà không cần gõ kiểu từng khóa.
- Không thêm khóa mới vào `scenes.json`: bảng `times` đi theo `SceneSpec` qua một trường không phải khóa tệp (như `origin`).
- **Kiểm ở B (bắt buộc, trước khi code):** liệt kê mọi nhà máy lớp (`*_factories.py`, `comic`) đọc giờ **không** qua `scope.at`; mỗi chỗ hoặc chuyển sang `scope.at`, hoặc ghi lý do không phải giờ của cảnh (ví dụ FX-17 `from` là giây của tệp nguồn, không dời). Test module: overlay bắt đầu giữa cảnh có `span`, khóa camera `t`, `emphasis.at` hiện đúng giây; `qa` lint đọc `span` đã đổi sang giây cảnh.

### 4.7 Nối vào `project`
- `project.json`: `inputs.timeline` thay cho `script`, `voice`, `subtitles`; có `timeline` thì **bắt buộc** `inputs.register` (sổ tài sản `VA-nn`, VK-20, D-113): mọi ảnh, video nguồn, tệp thoại và âm thanh không phải `SFX-nn` phải có trong sổ với nguồn và giấy phép. Có `timeline` → `TimelineVideoBuilder` (cài cổng `VideoBuilder` có sẵn); không có → đường cũ đến EPIC-041G.
- `TimelineVideoBuilder.build(project) -> BuiltVideo`: nạp → đo (`MediaProbe` cho âm thanh, `ImageSource` cho cỡ ảnh) → kiểm sổ tài sản → giải → kiểm (`TL-nn` dừng dựng) → biên dịch → ghép track `voice` thành `build/timeline_voice.wav` (`SoundMixer`, không chuẩn hóa; **lưu theo băm** của danh sách tệp, giây, mức: đầu vào không đổi thì không ghép lại) → `build/timeline_subtitles.srt` (`SrtWriter`) → `SceneFileReader.read_data(dict, file)` (hàm công khai mới) → `ProjectSceneBuilder.build_scene(spec, project, spans, NumericMomentResolver, cues)` → `SoundCue` của giọng (một tệp) + SFX + nhạc → `BuiltVideo`. Mọi lệnh đi qua `compose_video` (`video-build`, `video-make`, `video-frame`, `video-scene`, `video-storyboard`, `video-review`, `video-sound`, `video-motion`, `video-bench`) dùng được.
- `NumericMomentResolver` (`project/impl/`): chỉ nhận số và `"end"`; `{"say": ...}` báo lỗi, `fix`: "ghi giây tính từ đầu clip".
- **Bản kê dựng (`json_build_manifest.py`):** băm `timeline.json`, mọi tệp thoại, ảnh, âm thanh nó trỏ tới; không băm tệp sinh ra trong `build/`.
- **Bộ kiểm dự án (`file_project_checker.py`, `file_next_step_advisor.py`):** đường timeline không đòi `script`, `voice`, `subtitles`; kiểm tệp thoại từng câu tồn tại; bỏ qua tệp sinh ra trong `build/`.
- Lệnh `video-timeline <dự án> [--json]`: in bảng §4.4 bước 8 và các `TL-nn`; không dựng hình (VK-169).

- **Điều chỉnh khi cài (EPIC-041C):** (1) đo âm thanh bằng `FfprobeAudioProbe` (lớp mới của `media`, `MediaProbe` không đòi luồng hình) vì `FfprobeProbe` từ chối tệp chỉ có tiếng; (2) phần phân tích (đọc, kiểm sổ, đo, giải, kiểm) tách thành `TimelineAnalyst` để `video-timeline` liệt kê hết lỗi mà không dựng cảnh; (3) tên chuyển cảnh trong gói: gói chưa có bảng tên, nên `project` đưa duy nhất tên `default` (= `join` của gói) cho `EditDefaults.transitions`, còn clip có thể ghi `[fx, giây]`; (4) sổ tài sản: `BGM-nn` phải có hàng trong sổ (khác `SFX-nn` dùng chung), ảnh, video nguồn và tệp thoại phải có tệp trong sổ; (5) `video-make` bỏ bước phụ đề của đường cũ.

Với dự án timeline, `particle_presets` trong `Docs/Niches/<niche>/pack.json` đi qua trình đọc gói vào bước resolve lớp hạt (VK-133). Preset dựng sẵn như `dust` giữ cấu hình mặc định khi không được ghi đè. Regression test `test_vk133_timeline_reads_niche_preset_without_changing_builtin` dựng một lớp cho mỗi nguồn trong cùng timeline.

**Bảng của gói (VK-177, 2026-12-14).** `looks`, `easings` và `defaults` của `pack.json` cũng đi qua đường đó: `NichePack` giữ ba bảng (JSON, mặc định rỗng), `JsonNichePackLoader` đọc chúng, `timeline_wiring` đưa cả bốn bảng (`particle_presets`, `looks`, `easings`, `defaults`) cho `SceneFileReader`, và `read_data` đặt chúng vào khóa `pack` của dữ liệu đã biên dịch (`pack_tables.with_pack_tables`, bản sao có danh sách thay cho bộ) trước khi `expand_intent_scenes` chạy `resolve_looks`, `resolve_easings`, `resolve_particle_presets` và `resolve_pack_defaults` như `scenes.json` từng làm. Một tên không có trong bảng báo lỗi kèm tên đúng gần nhất, hoặc chỉ về `looks` của `pack.json` ngách. Test: `test_vk177_pack_tables_timeline.py` (module), `test_vk177_pack_tables_integration.py` (tích hợp), `test_vk177_a_pack_may_carry_looks_easings_and_defaults` (bộ nạp gói).

**Giờ của `keys` (2026-12-14).** `keys[].t` của một lớp đi qua `scope.at` như `span` và `emphasis.at`, nên tính từ đầu clip chứa lớp (một overlay bắt đầu ở giây 0,6 của cảnh có khóa đầu `t: 0` ở giây cảnh 0,6); trước đó `_key_motion` đọc `t` thẳng là giây cảnh, trái §4.1 và §4.6. Test: `test_regression_layer_keys_count_from_the_clip_start` (module), `test_epic044c_occlusion_json.py` (tích hợp, khóa của clip vào viết lại từ `0` đến `0,4`). Timeline viết khi `keys` còn tính từ đầu cảnh cần dời khóa trừ đi giây bắt đầu của clip so với cảnh chứa nó. Hai timeline của Pilot 01 viết theo cách cũ (`timeline.outro-v235.json`, `timeline.outro-lineup-voice-v224.json`) đã được dời ngày 2026-12-14; 96 khung mỗi dự án (VP-043, VP-033 voice, 0 đến 24 s, bước 0,25 s, thang 0,25) giống từng byte với bản dựng bằng mã cũ trên tệp cũ.

### 4.8 Mang sang và bỏ (từ `scenes.json`)
| Khóa cũ | Ở `timeline.json` |
| :--- | :--- |
| `pictures`, `picture_tones`, `subjects` | `pictures` (đối tượng theo `VA-nn`) với `file`, `tone`, `subjects` tỷ lệ |
| `clips` (video nguồn), `motions` | bảng cùng tên ở cấp tệp, giữ khóa |
| `loudness`, `sound_levels`, `voice_mean_db`, `music_below_db` | `loudness` ở cấp tệp (mặc định gói); mức đo lấy bằng bộ lập mức như hôm nay; `music_below_db` → `below_voice_db` của clip `bgm` |
| `title` của cảnh | clip `overlay` với hiệu ứng tiêu đề |
| `subtitles: false` của cảnh | `subtitle: false` của clip `voice` |
| `subtitle` (ghi đè kiểu theo cảnh) | bỏ; dùng gói. Làm lại khi một video thật cần |
| `phrases`, `$lang`, `say`, `shots`, `include`, `pack`, `registry`, `look`, `tail` | bỏ (một tệp cho một ngôn ngữ; `look` là tên trong `looks` của `pack.json` ngách (VK-177); giữ hình thì kéo dài clip cuối) |

Một ngôn ngữ một tệp: `VK-38` (cùng dòng thời gian cho hai ngôn ngữ) không áp dụng cho đường timeline, vì khoảng nghỉ theo storyboard và độ dài câu của mỗi ngôn ngữ khác nhau (D-212); bản ngôn ngữ thứ hai chép tệp rồi sửa `audio`, `text`.

## 5. Lỗi
`TimelineError(VidkitError)` ở `timeline/models/`; mọi lỗi nêu tệp, `pointer` JSON (`/tracks/2/clips/4/start`) và `fix`. Khóa lạ: gợi ý gần đúng (`difflib`). Đường dẫn ảnh, âm thanh viết tương đối với thư mục chứa `timeline.json` (như `scenes.json`, VK-34 dấu `/`).

## 6. Kế hoạch test
| Mức | Kiểm gì | Ví dụ |
| :--- | :--- | :--- |
| Unit | `EditTime`, `EditFrame` (bất biến); giải tham chiếu và vòng; từng luật `TL-01..TL-14`; `RatioFrameFitter` (phủ, dời vào ảnh, `focus`, `zoom`, `move` thừa kế); `ClipMomentResolver` | `test_vk163_after_and_with_resolve_from_measured_lengths`, `test_vk165_tl05_cycle_names_the_chain`, `test_vk164_box_is_grown_to_the_frame_ratio_inside_the_picture` |
| Module | `timeline` qua API công khai: tệp mẫu → `CompiledEdit` khớp cảnh, dòng, âm thanh; overlay giữa cảnh có khóa `t`, `until`; `project` với `MediaProbe` giả: `TimelineVideoBuilder` ra `BuiltVideo` đúng giây; bảng `table` bằng ô của `SequentialScene`; thiếu `register` hoặc tệp ngoài sổ là lỗi | `test_vk166_compile_matches_expected_scenes`, `test_vk166_overlay_inner_times_are_clip_relative`, `test_vk166_per_scene_join_matches_rendered_slots`, `test_vk168_timeline_requires_register` |
| Integration | ffmpeg thật: 3 tệp thoại tổng hợp + 2 ảnh vẽ, dựng 6 s; độ dài video, `.srt` sinh ra, `LUFS`; dựng lần hai không ghép lại giọng | `test_vk167_timeline_project_builds_and_probes` |
| Regression | Mỗi lỗi sửa sau này một test; bản dài EN Pilot 01 (EPIC-041E) | — |

Kiểm kiến trúc: `timeline` thuần; tệp ≤ 400 dòng, hàm ≤ 40 dòng; giản đồ và bộ đọc cùng tập khóa (hai chiều); nhà máy lớp đọc giờ qua `scope.at` (§4.6).

## 7. Phủ yêu cầu
| `VK` | Phủ bởi | Test có tên (sẽ viết ở) |
| :--- | :--- | :--- |
| VK-162 tệp, khóa, giản đồ, đường dẫn | `JsonEditParser`, `timeline.schema.json` | `tests/unit/timeline/test_vk162_parse.py`, `tests/module/timeline/test_vk166_compile.py` (`test_vk162_*`) (B, xong) |
| VK-163 giải thời gian | `GraphEditResolver` | `tests/unit/timeline/test_vk163_resolve.py` (B, xong) |
| VK-164 khung tỷ lệ, `focus`, `zoom`, `move` | `RatioFrameFitter` | `tests/unit/timeline/test_vk164_frame.py` (B, xong) |
| VK-165 luật `TL-01..TL-14` | `GeometryEditChecker` (`edit_rules_time.py`, `edit_rules_shape.py`) | `tests/unit/timeline/test_vk165_rules.py`: 30 test `test_vk165_tl<nn>_*`, mỗi luật một trường hợp đạt và một trường hợp lỗi (D, xong); nháp Pilot 01 (75 clip) và ví dụ cho `0` lỗi: `tests/module/timeline/test_pilot01_draft.py` |
| VK-166 biên dịch xuống cảnh, chuyển cảnh từng cặp, giờ theo clip | `SceneEditCompiler` (`ClipMomentResolver` ở EPIC-041C) | `tests/module/timeline/test_vk166_compile.py` (B, xong; bảng `times` có, nối `ClipMomentResolver` vào bộ dựng ở C) |
| VK-167 giọng ghép, phụ đề sinh ra, mức âm thanh | `TimelineVideoBuilder` | `test_vk167_voice_track_joins_lines_at_their_start`, `test_vk167_subtitles_come_from_line_text`, `test_vk167_timeline_project_builds_and_probes` (C) |
| VK-168 chọn đường dựng, bắt buộc sổ tài sản | `JsonProjectLoader`, `compose_video` | `test_vk168_*` (B) |
| VK-169 bảng timeline đã tính ra | `EditTable`, `video-timeline` | `tests/unit/timeline/test_vk169_table.py` (`test_vk169_table_lists_every_clip_with_seconds`, `test_vk169_json_output_matches_text`; D, xong); lệnh `video-timeline` ở C, nên VK-169 giữ `S` đến lúc đó |

## 8. Chuyển từ mã hiện nay (kiểm kê AC1 của EPIC-041A)
`grep` ngày 2026-12-04 (`Cue|cues|subtitle|.srt|"say"|voice`) cho `142` tệp; bổ sung sau rà soát vòng 1. Phân loại theo vai trò thời gian:

| Nhóm | Tệp (đường dẫn dưới `vidkit/`) | Ở đường timeline |
| :--- | :--- | :--- |
| Gốc thời gian từ giọng và kịch bản | `audio/impl/word_scene_aligner.py`, `markdown_script_voice_reader.py`, `markdown_scene_sections.py`, `pause_voice_timeline.py`, `clip_voice_timeline.py`, `pause_sentence_timer.py`, `longest_pause_sentence_timer.py`, `voice_subtitle_maker.py`, `estimated_subtitle_reader.py`, `wav_scene_voice_joiner.py`, `wav_voice_retimer.py`, `markdown_pause_mark_reader.py`; `project/impl/speech_moment_resolver.py`, `voice_cli.py`, `video_pacing_cli.py` + `audio/impl/cue_pacing_analyst.py`; `intent/impl/default_intent_expander.py` (`say` trong `shots`) | Không dùng; gỡ hay giữ quyết ở EPIC-041G |
| Giữ vì đường mới dùng | `audio/impl/srt_reader.py` (đọc `.srt` sinh ra), `abbreviation_splitter.py`, `char_share_caption_splitter.py` (tách dòng phụ đề từng clip) | Giữ |
| Dùng giờ đã có ở hạ nguồn | `fx/impl/subtitle_layer.py`, `audio/impl/srt_writer.py`, `delivery_cue_clipper.py`, `music_bed_planner.py`, `project/impl/build_delivery_files.py`, `review_target_resolver.py`, `envelope_motion.py`, `scene_sound_report.py`, `frame_inspector.py`, `footage_remap.py`, `motion_bridge.py`, `media/impl/ffmpeg_sound_mixer.py`, `ffmpeg_ducker.py`, `ffmpeg_subtitle_extractor.py`, `subtitle_args.py`, `qa/impl/cue_report.py`, `text_overlap_rule.py`, `meter_video_checks.py`, `delivery_checks.py` | Giữ nguyên; nhận cue và tệp giọng sinh ra |
| Đường dựng phải rẽ nhánh | `project/impl/scene_build_helpers.py` (còn lại của `project_video_builder.py`, đã bỏ ở EPIC-041G), `project_audio_planner.py`, `project_scene_builder.py` (`join` từng cặp), `video_build_cli.py` (`compose_video`), `json_project_loader.py`, `models/video_project.py`, `models/scene_model.py` (`SceneSpec.join`), `file_project_checker.py`, `file_next_step_advisor.py`, `json_build_manifest.py`, `scene_file_reader.py` (`read_data`), `factory_helpers.py` (đọc `scope.at`), `video_storyboard_cli.py` (`--estimate`), `video_frame_cli.py`, `video_scene_cli.py`, `video_make_cli.py` (đọc `script`, `voice` của dự án) | Đổi ở EPIC-041B, C (§4.4, §4.7); `--estimate` không cần vì giây đã nằm trong tệp |
| Không liên quan thời gian | các tệp còn lại trong `fx/`, `core/`, `comic/`, `scene/`, `assets/`, phần lớn `project/models/`, `project/impl/*_factories.py`, `qa/impl/subject_rule.py`, `map_content_rule.py` | Không đổi |

Bộ vẽ không đổi nên ảnh golden hiện có không đổi; `join` từng cặp giữ đúng hành vi cũ khi không cảnh nào ghi `join` (test hồi quy ở B).

## 9. Điều còn mở và tiếp theo
- Ngưỡng so bản dài EN Pilot 01 (EPIC-041E): cùng thứ tự câu và hình; `LUFS` tích hợp trong `±0,5 LU` so với `-14`; độ dài **không** so cứng với bản cũ vì khoảng nghỉ nay do storyboard quyết (D-212); ghi độ dài mới và lý do chênh.
- Tách tệp (`include`): để sau, chỉ làm khi một tệp thật quá dài để sửa tay.
- Chưa kiểm được ở thiết kế, kiểm ở B/C: khóa bộ đệm cảnh có ổn khi giây bắt đầu của cảnh dời (`SceneScope.sound_start`); bộ hạ nhạc (`ffmpeg_ducker`) chạy đúng với một tệp giọng đã ghép; độ chính xác độ dài MP3 qua `ffprobe` khi cộng 31 câu (sai số tích lũy nhỏ hơn một khung?).
- `VK-162..VK-169` để mức `S` đến khi cài; task nào cài một dòng thì đổi sang `B` trong cùng commit, để kiểm truy vết đòi test.
- **Kiểm §4.6 (nhà máy lớp đọc giờ không qua `scope.at`) chuyển sang EPIC-041C**: B chỉ trả bảng `times`; việc liệt kê và sửa các nhà máy chỉ cần khi `ClipMomentResolver` được nối vào `ProjectSceneBuilder` (C), nên làm ở đó, trước khi nối.
- **Biết và để lại (rà soát độc lập EPIC-041F, 2026-12-04):** (a) `loop` của clip `bgm` chưa có tác dụng: nền luôn lặp (`MusicBedPlanner`); (b) nền không kết thúc ở cảnh cuối chạy thêm `fade_out` giây quá `end` của clip (như `scenes.json`); (c) `TimelineVideoBuilder` nhận `ProjectSceneBuilder` cụ thể vì cần `subtitle_setup` mà cổng `SceneGraphBuilder` chưa khai; đưa vào cổng khi có người dùng thứ hai; (d) `sound` chỉ nhận đuôi `.mp3`; tệp khác lỗi `not found`.
- **Đã làm (EPIC-041G, 2026-12-05):** gỡ đường `scenes.json` khỏi lệnh dựng (D-213); phần còn lại ghi ở SPEC, mục "Gỡ đường `scenes.json`".

## 10. Nhật ký rà soát độc lập
**Vòng 1 (2026-12-04, v0.1).** Người rà: một tác tử mới, chỉ đọc SPEC, SAD, quy tắc mã, hợp đồng và thiết kế này; độc lập về ngữ cảnh, không độc lập về họ mô hình (quy tắc mã §7.2). Kết quả: 4 chặn, 9 cần sửa, 6 nhỏ. Cả 4 điểm chặn đã đối chiếu mã trước khi sửa.

| Mã | Phát hiện | Sửa ở v0.2 |
| :--- | :--- | :--- |
| B-1 | Biên dịch khung tỷ lệ cần cỡ ảnh; chưa định nghĩa phủ hay chứa, đặt theo `anchor` | `picture_sizes`, `frame_size` vào `compile`; §4.5 |
| B-2 | `build_scene` dùng một `join` chung (`project_scene_builder.py` dòng 94-104); chưa định nghĩa ngữ nghĩa giờ của chuyển cảnh | `SceneSpec.join`, `join` từng cặp; ngữ nghĩa giữ như `SequentialScene` (§4.4 bước 2); test ô dựng |
| B-3 | Giờ bên trong lớp overlay là giây cảnh, không phải giây clip | (v0.2; thay ở v0.3, xem vòng 2 B-1) `ClipTimeShifter` theo kiểu `moment`/`span` của `VK-98` (§4.6); test overlay giữa cảnh |
| B-4 | Không kiểm sổ tài sản trên đường mới | `inputs.register` bắt buộc, kiểm mọi tệp (§4.7, VK-168) |
| N-1 | Thiếu dòng nguồn (CH-9) | `source` trên clip `video`, `overlay` |
| N-2 | Mức âm thanh tuyệt đối bỏ qua bộ lập mức và lint | Mức lệch so với giọng, dùng bộ lập mức và khoảng `bed_below_db` (`TL-12`) |
| N-3 | Nhạc, SFX có thể kéo dài video | Độ dài video chỉ từ track `video`; `bgm` bắt buộc `end` hoặc `duration` |
| N-4 | Thiếu luật giây âm, clip đầu không ở 0, khóa bắt buộc theo track, `picture` vs `fx` | `TL-09..TL-11`; giản đồ `if/then` theo track; tham chiếu đúng một khóa |
| N-5 | Chưa có test có tên cho từng VK và từng luật | §4.3, §7 cột test |
| N-6 | Bộ kiểm dự án, bản kê dựng, ghép giọng mỗi lần | §4.7 (băm đầu vào, bỏ qua tệp sinh ra) |
| N-7 | Phụ đề một dòng mỗi clip, bỏ tách dòng | `CaptionSplitter` từng clip; giữ `srt_reader`, bộ tách |
| N-8 | Chưa nói khóa nào mang sang, khóa nào bỏ; `VK-38` | §4.8 |
| N-9 | Kiểm kê thiếu tệp | §8 bổ sung 8 tệp |
| M-1 | `timeline` không được tạo kiểu của `project` | `CompiledEdit` chỉ kiểu thuần; `project` đổi kiểu |
| M-2 | Tên kiểu trùng hiệu ứng `timeline` | Tiền tố `Edit*` |
| M-3 | Hai cặp cách viết tham chiếu | Chỉ `after`/`with`; trường `clip` thay `anchor` |
| M-4 | `move` một phần và đường cong | Thừa kế từ `frame`; đường cong của gói hợp đơn vị tỷ lệ |
| M-5 | Khóa trong `body` không được kiểm | `EditParser` kiểm theo danh mục `VK-98` qua cổng `KeyCatalogue` |
| M-6 | Đường dẫn tương đối với đâu | Tương đối với tệp timeline (§5) |

**Vòng 2 (2026-12-04, v0.2).** Người rà: một tác tử mới khác, cùng giới hạn độc lập như vòng 1; kiểm ví dụ bằng `jsonschema` 4.26 và 14 bản biến thể. Kết quả: 3 chặn, 7 cần sửa, 3 nhỏ; sửa ở v0.3, người viết đối chiếu mã (`scene/models/slots.py` `PlacedLayer.offset`, `factory_helpers.py` `span_of`, `project_scene_builder.py` dòng 244-245, `scene_keys.py` `through`). Hết hai vòng (quy tắc mã §7): điểm sửa v0.3 chưa được người khác rà, sẽ rà cùng mã ở `EPIC-041F`.

| Mã | Phát hiện | Sửa ở v0.3 |
| :--- | :--- | :--- |
| B-1 | Dời giờ theo danh mục khóa không làm được: danh mục phẳng, nhiều khóa giờ gõ `list`/`object`; luật theo tên bắt nhầm FX-17 `from`, FX-22 `at` | Bỏ viết lại khóa; độ dời qua `ClipMomentResolver` và `clip_time` (§4.6); kiểm ở B các nhà máy đọc giờ không qua `scope.at` |
| B-2 | `span [0, duration]` trên lớp nền tắt lớp trong đoạn hòa | Lớp nền không ghi `span` (§4.4 bước 3) |
| B-3 | Giản đồ cấm `picture` + `fx`, trong khi `comic-motion` cần `picture`; khóa lớp đụng khóa clip | Khóa lớp nằm trong `layer` (§4.1, giản đồ, ví dụ) |
| N-1 | `curve` chưa dùng được với tỷ lệ | `TL-14`, chỉ `smooth`/`linear` |
| N-2 | Khóa camera `through` | `through` = giây chuyển cảnh ra (§4.4 bước 3) |
| N-3 | Không luật cho độ dài chuyển cảnh, chuyển cảnh ở clip đầu | `TL-13` |
| N-4 | Kẽ hở giản đồ | overlay bắt buộc `end`/`duration`; `unevaluatedProperties: false`; một track `video`, một track `voice`; `transition` đóng khóa; `bgm` cần `end` hoặc `duration` (sửa lại sau khi soạn Pilot 01: nhạc nằm giữa hai tham chiếu cần `end`); `source` chỉ ở `video`, `overlay`; bộ đọc tự kiểm phần giản đồ không diễn tả được |
| N-5 | `SAD.md` còn tên v0.1 | Sửa |
| N-6 | Kiểu `defaults`, `levels` chưa định nghĩa | `EditDefaults` ở `timeline/models` |
| N-7 | Hai track `voice` cho phụ đề chồng | Chỉ một track `voice` (`TL-11`) |
| m-1 | `VK-162..169` còn `S` | Đổi `B` khi cài (§9) |
| m-2 | Thiếu tên test cho VK-167, VK-169 | §7 |
| m-3 | `fix` của `TL-09` | Nhắc `plus` âm |
