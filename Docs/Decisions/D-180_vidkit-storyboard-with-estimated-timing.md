# D-180 — `vidkit`: lệnh `video-storyboard` dựng tờ khung từng cảnh khi chưa có giọng (thời gian ước lượng từ kịch bản), và `--scenes` để vẽ phương án mà không chép dự án

**Scope:** [EPIC-031](../../Tasks/epics/EPIC-031_vidkit-storyboard-without-voice/README.md)
**Date:** 2026-11-29
**Status:** Accepted
**Decided by:** Trợ lý, trong phạm vi bộ công cụ đã duyệt ở [D-067](D-067_video-toolkit-vidkit-python.md) và cổng storyboard [D-119](D-119_vidkit-storyboard-preview-gate-before-full-render.md). Lớp `project.StoryboardOptions` thêm vào danh sách ngoại lệ `VK-49` cần owner duyệt (Q-038); owner đã duyệt (SRC-522).

| Label | Meaning |
| :--- | :--- |
| ✅ Fact | đã xác nhận từ nguồn có tên, kèm ngày kiểm |
| 🤖 Assistant decision | trong phạm vi đã duyệt: trợ lý quyết, ghi lại và báo owner |
| ⚠️ Estimate | số ước lượng, không phải số đo |

## 1. Context
- ✅ Fact: hướng dẫn `use-vidkit` (`.agents/skills/use-vidkit/SKILL.md`) bước 3 bắt AI dựng storyboard trước khi có giọng bằng tay: chép dự án vào thư mục nháp `VP-900_x` với đường dẫn tuyệt đối, tự ước lượng SRT (3,8 âm tiết mỗi giây cộng các khoảng nghỉ ghi trong kịch bản), tạo giọng giả bằng tiếng nhiễu (`ffmpeg -f lavfi -i anoisesrc`) vì tệp câm bị từ chối, và khai mọi `SFX` trong `sound_levels`. Bước 7 lặp lại cách chép đó để vẽ phương án cho owner. Việc này có ở mọi video và mỗi lần rà.
- ✅ Fact (mã `27711f60`): `ProjectVideoBuilder` nhận thời gian qua cổng `audio.SubtitleReader` (`SrtReader`). `ProjectVideoBuilder.build` luôn gọi `ProjectAudioPlanner.plan_sounds` (`project_video_builder.py` dòng 98), và hàm đó báo lỗi khi thiếu máy đo, khi một `SFX` không có mức trong `sound_levels`, khi thiếu tệp tiếng động hay nhạc, và khi `LINT-SFX-SYNC` (`project_audio_planner.py` dòng 37 đến 42, 53 đến 57, 69 đến 76, 146 đến 150). Cổng `project.AudioPlanner` (`plan_sounds`, `plan_loudness`) đã có. Hai cổng `SubtitleReader` và `AudioPlanner` là chỗ nối sạch để thay bằng bản ước lượng và bản im lặng.
- ✅ Fact: `audio.MarkdownPauseMarkReader` đã đọc dấu nhịp `[nghỉ ngắn]`, `[nghỉ vừa]`, `[nghỉ dài]`, `[lặng]` của kịch bản; `audio.PacingRules` của gói ngách cho số giây từng loại (mặc định `short` 0,3 đến 0,8; `medium` 0,8 đến 1,6; `long` 1,6 đến 3,5; `silence` 2,5 đến 8,0).
- ⚠️ Estimate: tốc độ 3,8 âm tiết mỗi giây là con số hướng dẫn đang dùng, chưa đo trên giọng thật; nó chỉ để xếp khung, không để duyệt nhịp.

## 2. Options
| Option | Benefit | Cost and risk |
| :--- | :--- | :--- |
| A. Giữ cách chép tay | Không đổi mã | Lặp ở mọi video; dễ sai đường dẫn; tệp nhiễu có thể lọt vào repo |
| B. Lệnh tạo dự án nháp tự động (chép + SRT + nhiễu) | Ít đổi mã dựng | Vẫn tạo tệp giả; vẫn chép |
| **C. Cổng `SubtitleReader` ước lượng và máy đo cố định, tiêm vào cùng đường dựng của `video-frame`; lệnh `video-storyboard` vẽ tờ khung; `--scenes` thay tệp cảnh khi vẽ** | Không tệp giả, không chép; cùng mã vẽ khung với bản thật | Thêm một lệnh và hai lớp nhỏ |

## 3. Decision
🤖 Chọn **C** (`VK-101`).

### 3.1 Thời gian ước lượng
- Lớp `EstimatedSubtitleReader(SubtitleReader)` ở `tools/vidkit/vidkit/audio/impl/estimated_subtitle_reader.py`, khởi tạo với `voices: ScriptVoiceReader`, `marks: PauseMarkReader | None`, `script: Path`, `lang: str`, `rules: PacingRules`, `rate: float = 3.8`, `lead: float = 0.5`, `scene_gap: float = 1.0`. `read(path)` bỏ qua `path` và trả các `Cue` của cả kịch bản:
  1. `t = lead`. Với mỗi `(cảnh, lời)` theo thứ tự của `voices.read(script)`: tách từ bằng khoảng trắng.
  2. Một câu kết ở từ có ký tự cuối (sau khi bỏ `"”’)]`) thuộc `.?!…`. Một dấu nhịp sau từ thứ `n` của cảnh cũng cắt câu ở đó.
  3. Mỗi đoạn là một `Cue(t, t + d, " ".join(từ))`, `d = max(0.8, âm tiết / rate)`. Âm tiết: `lang == "vi"` thì mỗi từ một âm tiết; ngôn ngữ khác thì mỗi từ `max(1, số cụm nguyên âm [aeiouy]+)` sau khi viết thường; từ có chữ số thì đếm mỗi chữ số một âm tiết.
  4. Sau mỗi đoạn, `t` cộng khoảng nghỉ: dấu nhịp ở đó thì lấy giữa khoảng của loại đó trong `rules`; không có dấu thì giữa khoảng `short`; đoạn cuối của cảnh không có dấu thì `scene_gap`.
- `EstimatedSubtitleReader` dùng **chính** `MarkdownScriptVoiceReader` mà `compose_video` dựng từ `pack.script` (`heading`, `name_pattern`, `column`), và `MarkdownPauseMarkReader` dựng từ cùng các tham số đó, để từ của cue ước lượng khớp từng từ với `WordSceneAligner` (hai bên cùng tách bằng khoảng trắng và cùng chuẩn hóa ở `word_scene_aligner.py`).
- Số của kênh lấy từ gói ngách (code rules §9): `PacingRules` (`audio/models/pacing.py`) có thêm ba trường `syllables_per_second: float = 3.8`, `lead: float = 0.5`, `scene_gap: float = 1.0`; `pack.json` ghi được ở mục `pacing` cùng tên (bộ nạp gói đọc chúng như các khóa `pacing` khác). `--rate` của lệnh thắng gói. Không cần lớp mới cho danh sách `VK-49`.
- Lớp `SilentAudioPlanner(AudioPlanner)` ở `tools/vidkit/vidkit/project/impl/silent_audio_planner.py`: `plan_sounds(...)` trả `()`, `plan_loudness(...)` trả `None`; không đọc tệp nào. `ProjectVideoBuilder.__init__` nhận thêm tham số tên cuối `audio_planner: AudioPlanner | None = None`; có thì dùng thay cho `ProjectAudioPlanner(meter, pack_val)`.
- `compose_video(...)` (`video_build_cli.py`) nhận thêm `subtitles: SubtitleReader | None = None` và `audio_planner: AudioPlanner | None = None`; `None` giữ `SrtReader()` và `ProjectAudioPlanner` như cũ.
- `BuiltVideo` có thêm trường `scene_spans: tuple[SceneSpan, ...] = ()`, do `ProjectVideoBuilder.build` điền từ các khoảng cảnh nó đã tính.

### 3.2 Lệnh `video-storyboard`
`video-storyboard <dự án> [--estimate] [--rate 3.8] [--per-scene 1] [--scenes <tệp>] [--out <thư mục>] [--repo <gốc>] [--json]`
- Thời gian: `--estimate`, hay tệp phụ đề của dự án chưa có, thì dùng §3.1; ngược lại dùng SRT thật. Luôn dùng `SilentAudioPlanner` (không dựng tiếng), nên không cần tệp giọng, mức tiếng hay tệp tiếng động.
- Mỗi cảnh `--per-scene N` khung (1 đến 4) ở `start + (k + 0,5) × (end − start) / N`. Khung vẽ như `video-frame` (chuỗi chuyển động lấy ảnh tĩnh, `still_only`).
- Ra: thư mục mặc định `build/storyboard/` (thời gian thật) hay `build/storyboard_estimated/` (ước lượng); có `--scenes` thì thêm `_<tên tệp không đuôi>`. Trong đó: `frames/<cảnh>_<k>.png` và `storyboard_01.png`, `storyboard_02.png`... mỗi trang tối đa 24 khung.
- Tờ (số khung mỗi trang là bố cục của tờ, tham số khởi tạo `per_page=24`, không phải số của kênh): cổng `StoryboardSheet` ở `tools/vidkit/vidkit/qa/contracts/storyboard.py` (`make(frames: Sequence[tuple[Path, str]], out: Path, banner: str | None) -> tuple[Path, ...]`) và lớp `PillowStoryboardSheet`; nhãn dưới mỗi khung là `"<cảnh> · <giây> s"`; có thời gian ước lượng thì dải đầu trang ghi `ESTIMATED TIMING - not the voice (<rate> syllables/s)`.
- Không ghi, không xóa `build-manifest.json`, không đụng tệp đầu vào nào của dự án.

### 3.3 Vẽ phương án: `--scenes`
`video-frame` và `video-storyboard` nhận `--scenes <tệp>`: dựng như dự án nhưng đọc tệp cảnh đó thay cho `inputs.scenes` (`dataclasses.replace(project, scenes=...)`). Tệp có thể nằm ở thư mục nháp; ảnh, tiếng và kịch bản vẫn của dự án. Bước 7 của hướng dẫn dùng cách này thay cho dự án nháp.

### 3.4 Không thay đổi
`video-frame` không có `--scenes` và mọi lệnh dựng giữ nguyên đầu ra từng byte.

### 3.5 Test
- Unit (`EstimatedSubtitleReader`): cắt câu ở `.?!…` kể cả sau dấu ngoặc kép; dấu nhịp ở từ 0, ở từ cuối, hai dấu ở cùng một từ (lấy dấu dài hơn); âm tiết `vi` và `en`; từ có chữ số; sàn 0,8 s; `scene_gap`; `lead`.
- Module: `WordSceneAligner.align` nhận các cue ước lượng của một kịch bản mẫu (dự án mẫu `examples/sample-video`) và cho một khoảng cho mỗi cảnh; `SilentAudioPlanner` cho `ProjectVideoBuilder.build` chạy khi `scenes.json` có `SFX` không có mức và tệp tiếng động không có.
- Integration: `video-storyboard` trên dự án mẫu không có SRT: tạo đúng số khung và trang (thử 25 khung cho ra 2 trang), dải "ESTIMATED TIMING" có mặt, `build-manifest.json` không đổi byte và không tệp đầu vào nào đổi; `video-frame` không `--scenes` cho khung giống hệt trước; `video-frame --scenes` đọc tệp đã nêu.

## 3a. Kiểm theo nguyên tắc dự án
| Nguyên tắc | Passes? | Evidence |
| :--- | :--- | :--- |
| 1 Evidence over assertion | ✅ | Tờ ghi rõ thời gian ước lượng; 3,8 ghi là ước lượng |
| 2 One source of truth | ✅ | Cùng mã vẽ khung với bản thật; hướng dẫn trỏ vào lệnh |
| 3 Mechanism over memory | ✅ | Bước tay của hướng dẫn thành lệnh |
| 6 Smallest end-to-end first | ✅ | Không thêm gói |
| 8 Human gates never bypassed | ✅ | Owner vẫn duyệt tờ storyboard (D-119) |
| 12 Remake, never copy | không đụng | |
| Reversible | ✅ | Lệnh mới; gỡ được |

## 4. Consequences
- `SPEC.md` có `VK-101`; `USAGE.md` §2, `CONTRACTS.md`, `modules/audio.md`, `modules/qa.md` và hướng dẫn `use-vidkit` bước 3 và 7 đổi trong task triển khai.
- Tờ ước lượng không phải bằng chứng về nhịp hay độ dài cảnh.


Hàng SPEC (task triển khai thêm vào `tools/vidkit/docs/SPEC.md` cùng commit với test của nó):
```text
| VK-101 | `video-storyboard` dựng tờ khung từng cảnh khi chưa có giọng: thời gian ước lượng từ kịch bản (`pacing` của gói), không lên lịch âm thanh, tờ ghi `ESTIMATED TIMING`, không đụng manifest hay đầu vào; `--scenes` ở `video-frame` và `video-storyboard` đọc tệp cảnh khác | D-180, D-119 | Test: dự án mẫu không SRT, giọng, tiếng động cho ra tờ; đầu vào và manifest không đổi byte; khung không `--scenes` giống hệt | M4 · B |
```

## 5. Open questions
Không có ngoài Q-038.

## 6. Review log (code rules §7, rà thiết kế)
- **2026-11-29, vòng 1** (phiên có ngữ cảnh riêng, cùng loại model): FAIL. Chặn: lệnh vẫn chạy `plan_sounds`, nên vẫn cần mức `SFX` và tệp tiếng động; `FixedLevelMeter` không đủ. Cần sửa: phải dùng cùng bộ đọc kịch bản theo gói; chưa có test. Nhỏ: tốc độ, `lead`, `scene_gap` phải lấy từ gói. Đã sửa: `SilentAudioPlanner` thay `FixedLevelMeter` (§3.1), bộ đọc theo `pack.script` (§3.1), số trong `PacingRules` (§3.1), §3.5 test. Chưa rà lại.
