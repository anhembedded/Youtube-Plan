# vidkit — Thiết kế mô-đun `timeline`

**Trạng thái:** v0.1, bản thiết kế chờ rà soát độc lập (`EPIC-041A`). **Đặc tả:** [SPEC](../SPEC.md) `VK-162..VK-169`. **Kiến trúc:** [SAD](../SAD.md) §4. **Thuật ngữ:** [Vocabulary §4](../../../../Docs/VOCABULARY/README.md#4-thuật-ngữ-bộ-công-cụ-dựng-video-vidkit). **Quyết định:** [D-211](../../../../Docs/Decisions/D-211_vidkit-timeline-source-of-truth.md), [D-212](../../../../Docs/Decisions/D-212_voice-split-per-line-for-all-niches.md), [D-213](../../../../Docs/Decisions/D-213_accept-pro013-timeline-epic.md), [PRO-013](../../../../Tasks/proposal/PRO-013.md).

## At a glance
- **Vấn đề:** thời gian của video nằm ngoài tệp cảnh (giọng dài, `.srt`, mốc `say`); khung hình viết bằng pixel; không thấy cái gì chạy song song (PRO-013 PRB-1..PRB-3).
- **Mục tiêu:** một tệp `timeline.json` cho mỗi lần dựng (`VP-nnn`) là gốc thời gian duy nhất: các track, mỗi clip có giây bắt đầu và độ dài rõ; khung `0..1`, `focus`, `zoom`; mỗi câu một tệp âm thanh; phụ đề sinh từ chữ của clip thoại.
- **Cách làm:** mô-đun thuần `timeline` đọc dữ liệu đã nạp, tính giây của mọi clip, kiểm lỗi hình học, rồi **biên dịch xuống mô hình cảnh hiện có** (`SceneFileSpec`, `SceneSpan`, `Cue`, `SoundCue`). `project` nạp tệp, đo độ dài tệp âm thanh, ghép track thoại thành một tệp, viết phụ đề sinh ra, rồi dùng lại bộ dựng cảnh, bộ trộn, lint.
- **Không làm:** thay bộ vẽ, hiệu ứng, lint hiện có, mix; giao diện; chuyển video cũ (D-211); mốc `say` và dò mốc lời trên đường mới (D-212).
- **Xong khi:** `VK-162..VK-169` có test và đạt; bản dài EN Pilot 01 dựng từ `timeline.json` (EPIC-041E).

## 1. Trách nhiệm và ranh giới
- **`timeline` (mới, thuần):** kiểu giá trị của tệp; tính giây (`start`, `end`, tham chiếu `after`/`with`/`start_of`/`end_of`); kiểm hình học (chồng thoại, khoảng trống trên track hình, vượt cuối, clip dài hơn tệp nguồn, tham chiếu sai hoặc vòng); biên dịch xuống dữ liệu cảnh cấp thấp (`cameras`, `layers` theo khung tỷ lệ) và danh sách âm thanh, phụ đề; bảng "timeline đã tính ra". Không vào ra tệp, không gọi ffmpeg.
- **`project` (đổi):** nạp `timeline.json`; đo độ dài tệp âm thanh qua cổng `MediaProbe` có sẵn (khai ở `qa`, cài bằng ffprobe ở `media`); ghép track `voice` thành `build/timeline_voice.wav` bằng `SoundMixer` có sẵn; viết `build/timeline_subtitles.srt` bằng `SrtWriter` có sẵn; gọi bộ dựng cảnh và bộ trộn hiện có; chọn đường dựng theo `project.json`; lệnh `video-timeline`.
- **Giữ nguyên:** `core`, `scene`, `fx`, `comic`, `render`, `media`, `qa` (lint chạy trên cảnh đã biên dịch như hôm nay), `audio` (đọc `.srt` sinh ra, trộn, đo `LUFS`).
- **Ngoài phạm vi đường mới:** `say`, `shots` (`intent`), `legacy_segments`, căn cảnh theo lời (`WordSceneAligner`), ước lượng phụ đề từ kịch bản. Chúng phục vụ `scenes.json` và được gỡ ở EPIC-041G.

## 2. Hợp đồng công khai

### 2.1 Kiểu dữ liệu (`timeline/models/`, `@dataclass(frozen=True)`)
| Kiểu | Trường chính | Bất biến |
| :--- | :--- | :--- |
| `TimeRef` | `seconds: float \| None`, `anchor: str \| None` (id clip), `edge: "start" \| "end"`, `plus: float` | đúng một trong `seconds` và `anchor`; `seconds ≥ 0` |
| `FrameSpec` | `box: (x0, y0, x1, y1) \| None` tỷ lệ, `focus: str \| None`, `zoom: float = 1.0`, `anchor: "center" \| "left" \| "right" \| "top" \| "bottom"` | `0 ≤ x0 < x1 ≤ 1`, `0 ≤ y0 < y1 ≤ 1`; `zoom ≥ 1`; `box` và `focus` không cùng lúc |
| `ClipSpec` | `id`, `start: TimeRef \| None`, `end: TimeRef \| None`, `duration: float \| "end" \| None`, `kind` của track, `body: tuple` (khóa của lớp hoặc âm thanh, giữ nguyên), `text`, `gain_db`, `frame`, `move: FrameSpec \| None`, `transition`, `pointer` | `id` duy nhất trong tệp; không cùng lúc `end` và `duration` |
| `TrackSpec` | `name`, `kind: "video" \| "overlay" \| "voice" \| "sfx" \| "bgm"`, `clips` | thứ tự track là thứ tự chồng hình |
| `PictureEntry` | `id`, `file`, `subjects: ((tên, box tỷ lệ), ...)` | `box` tỷ lệ như `FrameSpec` |
| `TimelineSpec` | `schema`, `pictures`, `tracks`, `tail: float = 0` | đúng một track `video` có clip |
| `ResolvedClip` | `clip`, `start`, `end` (giây video) | `0 ≤ start < end` |
| `TimelineIssue` | `code` (`TL-nn`), `message`, `pointer`, `fix` | mọi lỗi có `pointer` và `fix` |
| `CompiledTimeline` | `scenes: tuple[dict]` (một cảnh cho mỗi clip của track `video`), `spans: tuple[(tên, start, end)]`, `voice: tuple[(file, start, gain_db)]`, `sounds: tuple[(file, start, seconds, gain_db, fade_in, fade_out)]`, `cues: tuple[(start, end, text)]`, `seconds`, `report: tuple[ResolvedClip]` | cảnh và cue sắp theo giây |

### 2.2 Cổng do mô-đun này khai báo (`timeline/contracts/`, `abc.ABC`)
- `TimelineParser.parse(data: dict, file: str) -> TimelineSpec` — kiểm khóa (mỗi khóa có kiểu trong bảng khóa `VK-98`), báo `TimelineError` có `pointer`, `fix`, gợi ý khóa gần đúng.
- `TimelineResolver.resolve(spec, durations: Mapping[str, float]) -> tuple[ResolvedClip, ...]` — `durations` là độ dài tệp âm thanh theo id clip, do `project` đo. Thứ tự giải tham chiếu theo đồ thị; vòng là lỗi `TL-05`.
- `TimelineChecker.check(spec, resolved, durations) -> tuple[TimelineIssue, ...]` — luật hình học §4.3; không có luật nào bật tắt theo ngách (đây là đúng sai của tệp, không phải gu của kênh).
- `TimelineCompiler.compile(spec, resolved, pack_defaults) -> CompiledTimeline` — `pack_defaults` là các mặc định đọc từ gói ngách (chuyển cảnh mặc định, mức SFX, mức nhạc so với giọng): không có hằng số của kênh trong mã (quy tắc mã §9).

### 2.3 Lớp và hàm mô-đun cung cấp (`timeline/impl/`)
`JsonTimelineParser`, `GraphTimelineResolver`, `GeometryTimelineChecker`, `SceneTimelineCompiler`, `TimelineTable` (bảng đã tính ra: id, track, `start`, `end`, độ dài tệp nguồn; dạng chữ và JSON).

## 3. Phụ thuộc
- `timeline` nhập `core` (`VidkitError`, `Span`). Thuần: thêm vào `PURE` của `test_dependencies.py`. Không nhập `scene`, `fx`, `intent`, `audio`.
- `project` nhập `timeline` (gốc lắp ghép duy nhất). `SAD.md` §4 thêm khối `timeline` với mũi tên `project --> timeline --> core`.

```mermaid
flowchart LR
    J["timeline.json"] --> P["project: nạp tệp"]
    P --> D["project: đo độ dài tệp âm thanh (MediaProbe)"]
    P --> TP["timeline: TimelineParser"]
    TP --> TR["timeline: TimelineResolver"]
    D --> TR
    TR --> TC["timeline: TimelineChecker"]
    TC --> TX["timeline: TimelineCompiler"]
    TX --> S["project: SceneFileSpec + SceneSpan"]
    TX --> V["project: ghép track voice thành một tệp"]
    TX --> C["project: viết phụ đề sinh ra"]
    S --> B["bộ dựng cảnh hiện có"]
    V --> M["bộ trộn hiện có, -14 LUFS"]
    C --> B
    B --> R["video-frame, video-scene, video-build, lint"]
    M --> R
```

## 4. Hành vi và thuật toán

### 4.1 Tệp và quy ước (giản đồ: [timeline.schema.json](../schema/timeline.schema.json))
- **Giây:** mọi số giây ở mức clip (`start`, `end`, `duration`) là giây của video. Khóa thời gian bên trong một lớp (khóa camera `t`, `target_span` của bong bóng, `time_map`) là giây **tính từ đầu clip**, như khung hóa trong một clip của phần mềm dựng phim.
- **`start`:** số giây; hoặc `{"after": id, "plus": s}` (= cuối clip `id` + `s`); `{"with": id, "plus": s}` (= đầu clip `id` + `s`); `{"start_of"|"end_of": id, "plus": s}` là dạng đầy đủ. Trên track `video`, bỏ `start` nghĩa là ngay sau clip trước của track đó; trên track khác, `start` là bắt buộc.
- **`end` / `duration`:** một trong hai; `duration` là số giây hoặc `"end"` (đến hết video). Clip âm thanh bỏ cả hai thì lấy độ dài tệp. `end` nhận tham chiếu như `start` (ví dụ hình giữ đến hết câu `T05`: `"end": {"end_of": "T05", "plus": 0.3}`).
- **Quy ước bám lời (PRO-013 §2.2):** thứ gì phải khớp một câu thoại ghi `start`/`end` bằng tham chiếu tới clip thoại đó; chỉ thứ không bám lời mới ghi số cố định. Thu lại giọng thì các clip bám lời tự dời.
- **Hình:** clip track `video` ghi `picture` + `frame` (+ `move`) thì biên dịch thành lớp ảnh có camera tỷ lệ (`units: "ratio"`, VK-150); ghi `fx` thì là lớp bất kỳ (ví dụ `comic-motion`), khóa giữ nguyên. `frame.box` là khung nhìn; `frame.focus` lấy hộp chủ thể của ảnh trong `pictures`, `zoom` thu khung quanh nó; `zoom: 1` là cả ảnh phủ khung. `move` là khung ở cuối clip, chuyển bằng đường cong mặc định của gói.
- **Overlay:** clip track `overlay` là một lớp (`fx` + khóa), vẽ chồng theo thứ tự track; phải nằm trọn trong một clip của track `video` (`TL-06`).
- **Âm thanh:** `voice` (`audio`, `text`, `gain_db`), `sfx` (`sound`: mã `SFX-nn` hoặc tệp), `bgm` (`sound`, `gain_db`, `fade_in`, `fade_out`, `loop`). Mức mặc định lấy từ gói ngách (`sfx_gain_db`, nhạc dưới giọng `bed_below_db`).
- **Phụ đề:** mỗi clip `voice` có `text` cho một dòng phụ đề `start..end` của clip; clip không có `text` không có phụ đề. Cách ngắt dòng, cỡ chữ, chỗ đặt lấy từ gói như hôm nay.
- **Chuyển cảnh:** `transition` trên clip track `video` là chuyển từ clip trước sang clip này (tên chuyển cảnh của gói như `shots`, VK-126, hoặc `{"fx", "seconds"}`); không ghi thì dùng `join` mặc định của gói.

### 4.2 Giải thời gian (`GraphTimelineResolver`)
Dựng đồ thị: mỗi clip phụ thuộc clip mà `start`/`end` tham chiếu, và clip trước trên track `video` khi bỏ `start`. Sắp topo; vòng là `TL-05` kèm chuỗi id. Độ dài: `duration` số → `start + duration`; `"end"` → giải sau cùng bằng cuối video; âm thanh không ghi → độ dài tệp. Cuối video = `max(end)` của mọi clip không phải `"end"` + `tail`.

### 4.3 Luật kiểm (`TL-nn`, mọi luật là lỗi chặn dựng)
| Mã | Luật | `fix` gợi ý |
| :--- | :--- | :--- |
| `TL-01` | Hai clip chồng nhau trên cùng một track `voice` | dời `start` của clip sau hoặc dùng `{"after": id}` |
| `TL-02` | Khoảng trống trên track `video` (khung đen) | kéo dài clip trước hoặc bỏ `start` để nối liền |
| `TL-03` | Clip vượt cuối video | rút `duration` hoặc dùng `"end"` |
| `TL-04` | `duration` của clip âm thanh dài hơn tệp nguồn | bỏ `duration` hoặc thêm `loop` (nhạc) |
| `TL-05` | Tham chiếu tới id không có, hoặc vòng tham chiếu | sửa id (gợi ý id gần đúng) hoặc bỏ một tham chiếu của vòng |
| `TL-06` | Clip `overlay` nằm vắt qua hai clip `video` | tách overlay thành hai, hoặc kéo dài clip `video` |
| `TL-07` | `frame` sai (ngoài `0..1`, `zoom < 1`, `focus` không có trong `pictures`) | sửa hộp hoặc thêm chủ thể vào `pictures` |
| `TL-08` | Hai clip trên cùng track `video` chồng nhau mà không có `transition` | thêm `transition` hoặc dời `start` |

### 4.4 Biên dịch (`SceneTimelineCompiler`)
1. Mỗi clip track `video` thành một cảnh `SC-<id>`: độ dài = `end - start`; `SceneSpan(SC-<id>, start, end)`.
2. Lớp nền: clip `picture` → camera tỷ lệ (khóa `t=0` từ `frame`, khóa `t=duration` từ `move` nếu có) + lớp ảnh; clip `fx` → lớp đó với `span` `[0, duration]`.
3. Overlay: mỗi clip vào cảnh chứa nó, `span` = `[start - scene.start, end - scene.start]`, khóa giữ nguyên.
4. `join` giữa hai cảnh từ `transition`.
5. Âm thanh: `voice` → danh sách `(tệp, start, gain_db)`; `sfx`, `bgm` → `SoundCue` theo `start`, `seconds`, `gain_db`, fade.
6. Phụ đề: mỗi clip `voice` có `text` → `Cue(start, end, text)`.
7. `report`: bảng clip đã tính ra, dùng cho `video-timeline` và `video-frame --info`.

### 4.5 Nối vào `project`
- `project.json`: `inputs.timeline` (đường dẫn) thay cho `script`, `voice`, `subtitles`; có `timeline` thì đường dựng là `TimelineVideoBuilder` (cài cổng `VideoBuilder` có sẵn), không có thì là đường cũ đến khi EPIC-041G gỡ. `voice` và `subtitles` của `VideoProject` trỏ tới tệp sinh ra trong `build/`.
- `TimelineVideoBuilder.build(project) -> BuiltVideo`: nạp → đo độ dài (`MediaProbe`) → giải → kiểm (lỗi `TL-nn` dừng dựng) → biên dịch → ghép track `voice` thành `build/timeline_voice.wav` (`SoundMixer`, không chuẩn hóa) → viết `build/timeline_subtitles.srt` (`SrtWriter`) → `SceneFileReader` đọc dữ liệu cảnh đã biên dịch (hàm công khai mới nhận `dict`) → `ProjectSceneBuilder.build_scene(spec, project, spans, NumericMomentResolver, cues)` → `SoundCue` của giọng (một tệp đã ghép) + SFX + nhạc → `BuiltVideo` như hôm nay. Mọi lệnh đi qua `compose_video` (`video-build`, `video-make`, `video-frame`, `video-scene`, `video-storyboard`, `video-review`, `video-sound`, `video-motion`, `video-bench`) dùng được ngay.
- `NumericMomentResolver` (`project/impl/`): chỉ nhận số và `"end"`; `{"say": ...}` báo lỗi `fix`: "ghi giây tính từ đầu clip".
- Lệnh `video-timeline <dự án> [--json]`: in bảng §4.4 bước 7 và các `TL-nn`; không dựng hình (VK-169).

## 5. Lỗi
`TimelineError(VidkitError)` ở `timeline/models/`; mọi lỗi nêu tệp, `pointer` JSON (`/tracks/2/clips/4/start`) và `fix`. Khóa lạ: gợi ý khóa gần đúng (`difflib`), như `SceneFileReader`.

## 6. Kế hoạch test
| Mức | Kiểm gì | Ví dụ |
| :--- | :--- | :--- |
| Unit | `TimeRef`, `FrameSpec` (bất biến), giải tham chiếu và vòng, từng luật `TL-01..TL-08`, khung tỷ lệ → camera | `test_vk163_after_and_with_resolve_from_measured_lengths`, `test_vk165_tl05_cycle_names_the_chain` |
| Module | `timeline` qua API công khai: tệp mẫu Pilot 01 (rút gọn) → `CompiledTimeline` khớp từng cảnh, cue, âm thanh; `project` với `MediaProbe` giả: `TimelineVideoBuilder` ra `BuiltVideo` đúng giây | `test_vk166_compile_matches_expected_scenes` |
| Integration | ffmpeg thật: tạo 3 tệp thoại tổng hợp + 2 ảnh vẽ, dựng 6 s; độ dài video, `.srt` sinh ra, `LUFS` | `test_vk167_timeline_project_builds_and_probes` |
| Regression | Mỗi lỗi sửa sau này một test; bản dài EN Pilot 01 so độ dài và `LUFS` ở EPIC-041E | — |
Kiểm kiến trúc: `timeline` thuần; tệp ≤ 400 dòng, hàm ≤ 40 dòng; bảng khóa hai chiều với giản đồ.

## 7. Phủ yêu cầu
| `VK` | Phủ bởi |
| :--- | :--- |
| VK-162 tệp, khóa, giản đồ | `JsonTimelineParser`, `timeline.schema.json` |
| VK-163 giải thời gian | `GraphTimelineResolver` |
| VK-164 khung tỷ lệ, `focus`, `zoom`, `move` | `SceneTimelineCompiler` |
| VK-165 luật `TL-01..TL-08` | `GeometryTimelineChecker` |
| VK-166 biên dịch xuống cảnh | `SceneTimelineCompiler` |
| VK-167 giọng ghép, phụ đề sinh ra, mix | `TimelineVideoBuilder` |
| VK-168 chọn đường dựng theo `project.json` | `JsonProjectLoader`, `compose_video` |
| VK-169 bảng timeline đã tính ra | `TimelineTable`, `video-timeline` |

## 8. Chuyển từ mã hiện nay (kiểm kê AC1 của EPIC-041A)
`grep` ngày 2026-12-04 (`Cue|cues|subtitle|.srt|"say"|voice`) cho `142` tệp. Phân loại theo vai trò thời gian:

| Nhóm | Tệp (đường dẫn dưới `vidkit/`) | Ở đường timeline |
| :--- | :--- | :--- |
| Gốc thời gian từ giọng và kịch bản | `audio/impl/srt_reader.py` (đọc `.srt` gốc), `word_scene_aligner.py`, `markdown_script_voice_reader.py`, `markdown_scene_sections.py`, `pause_voice_timeline.py`, `clip_voice_timeline.py`, `pause_sentence_timer.py`, `longest_pause_sentence_timer.py`, `voice_subtitle_maker.py`, `estimated_subtitle_reader.py`, `wav_scene_voice_joiner.py`, `wav_voice_retimer.py`, `markdown_pause_mark_reader.py`, `abbreviation_splitter.py`, `char_share_caption_splitter.py`; `project/impl/speech_moment_resolver.py`, `voice_cli.py`, `video_pacing_cli.py` + `audio/impl/cue_pacing_analyst.py` | Không dùng; thay bằng `timeline` (giải giây, cue sinh ra). Gỡ hay giữ quyết ở EPIC-041G (giữ `srt_reader` vì đọc `.srt` sinh ra) |
| Dùng giờ đã có (cue, tệp giọng) ở hạ nguồn | `fx/impl/subtitle_layer.py`, `audio/impl/srt_writer.py`, `delivery_cue_clipper.py`, `project/impl/build_delivery_files.py`, `review_target_resolver.py`, `envelope_motion.py`, `scene_sound_report.py`, `frame_inspector.py`, `media/impl/ffmpeg_sound_mixer.py`, `ffmpeg_ducker.py`, `ffmpeg_subtitle_extractor.py`, `subtitle_args.py`, `qa/impl/cue_report.py`, `text_overlap_rule.py`, `meter_video_checks.py`, `delivery_checks.py`, `audio/impl/music_bed_planner.py` | Giữ nguyên; nhận cue và tệp giọng sinh ra |
| Đường dựng phải rẽ nhánh | `project/impl/project_video_builder.py` (gọi aligner), `project_audio_planner.py` (giọng ở giây 0, SFX theo `say`), `project_scene_builder.py` (nhận `spans`, `cues`), `video_build_cli.py` (`compose_video`), `json_project_loader.py` (bắt buộc `script`, `voice`, `subtitles`), `models/video_project.py`, `file_project_checker.py`, `json_build_manifest.py` (băm đầu vào), `scene_file_reader.py` (cần hàm nhận `dict`), `video_storyboard_cli.py` (`--estimate` từ kịch bản) | Đổi ở EPIC-041B, C (§4.5); `--estimate` không cần trên đường mới vì giây đã nằm trong tệp |
| Không liên quan thời gian (chữ `subtitle`/`voice` chỉ là vùng an toàn, tên trường, gói) | các tệp còn lại trong `fx/`, `core/`, `comic/`, `scene/`, `intent/`, `assets/`, phần lớn `project/models/`, `project/impl/*_factories.py`, `qa/impl/subject_rule.py`, `map_content_rule.py` | Không đổi |

Không có số đo thời gian dựng nào bị đổi; bộ vẽ không đổi nên ảnh golden hiện có không đổi.

## 9. Điều còn mở và tiếp theo
- Ngưỡng so bản dài EN Pilot 01 (EPIC-041E): cùng thứ tự câu và hình; `LUFS` tích hợp trong `±0,5 LU` so với `-14`; độ dài **không** so cứng với bản cũ vì khoảng nghỉ nay do storyboard quyết (D-212); ghi độ dài mới và lý do chênh.
- Tách tệp: video dài có thể tách `timeline.json` theo đoạn (`include`, như `scenes.json` VK-99): để sau, chỉ làm khi một tệp thật quá dài để sửa tay.
- **Tên gọi (cần rà soát xem xét):** tên mô-đun `timeline` trùng chữ với hiệu ứng `timeline` (FX-15, lớp `Timeline`, `TimelineFactory`, `TimelineLayerSpec`) và `VoiceTimeline`; Vocabulary đã ghi cách phân biệt. Nếu rà soát thấy dễ nhầm, đổi tên kiểu (ví dụ `TimelineSpec` thành `EditTimelineSpec`) trước EPIC-041B.
- Tiếp theo: rà soát độc lập (§10), rồi viết hợp đồng `Ready` cho EPIC-041B, C, D.

## 10. Nhật ký rà soát độc lập
- Chưa rà.
