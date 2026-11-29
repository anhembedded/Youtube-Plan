# EPIC-031A — Dựng được cảnh từ thời gian ước lượng theo kịch bản, không cần giọng, mức tiếng hay tệp tiếng động

**Status:** ✅ Done (2026-11-29)
**Task type:** Execution
**Reasoning demand:** Medium — thuật toán đã viết từng bước; nhiều ca biên phải test.
**Readiness:** Ready — DoR-1..7 đủ; không thêm lớp vào `VK-49` (các lớp mới cài đặt cổng có sẵn).
**Source:** Owner, 2026-11-29 (xem [Origin của epic](../README.md)).
**Risk:** 🟡 — đổi chữ ký `ProjectVideoBuilder`, `compose_video`, `BuiltVideo`: phải giữ người gọi cũ.
**Size:** M
**Epic:** [EPIC-031](../README.md)
**Gate:** Implement · Toolkit
**Depends on:** [D-180](../../../../Docs/Decisions/D-180_vidkit-storyboard-with-estimated-timing.md) §3.1, §3.5

---

## 1. Context and problem

### 1.1 Context
D-180 §1: hướng dẫn bắt AI dựng dự án nháp với giọng nhiễu; `plan_sounds` đòi mức và tệp tiếng động.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Không dựng được khung khi chưa có giọng | Thời gian chỉ đến từ SRT; âm thanh luôn được lên lịch | VK-101, D-119 |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| [D-180](../../../../Docs/Decisions/D-180_vidkit-storyboard-with-estimated-timing.md) | §3.1, §3.5 | Authoritative | Accepted |
| `tools/vidkit/vidkit/audio/contracts/speech.py` | `SubtitleReader`, `ScriptVoiceReader`, `SceneAligner` | Authoritative | `27711f60` |
| `tools/vidkit/vidkit/audio/contracts/pacing.py`, `audio/models/pacing.py` | `PauseMarkReader`, `PauseMark`, `PacingRules` | Authoritative | `27711f60` |
| `tools/vidkit/vidkit/audio/impl/markdown_pause_mark_reader.py`, `markdown_script_voice_reader.py` | hàm khởi tạo `(heading, name_pattern, column, voice_label)` | Authoritative | `27711f60` |
| `tools/vidkit/vidkit/audio/impl/word_scene_aligner.py` | `_tokens`, `_norm`, `align` | Reference | `27711f60` |
| `tools/vidkit/vidkit/project/contracts/audio_planner.py` | `AudioPlanner` | Authoritative | `27711f60` |
| `tools/vidkit/vidkit/project/impl/project_video_builder.py` | `__init__` (dòng 33 đến 56), `build` (dòng 85 đến 100) | Authoritative | `27711f60` |
| `tools/vidkit/vidkit/project/impl/video_build_cli.py` | `compose_video` (dòng 86 đến 99) | Authoritative | `27711f60` |
| `tools/vidkit/vidkit/project/models/video_build.py` | `BuiltVideo` | Authoritative | `27711f60` |
| `tools/vidkit/vidkit/project/impl/json_niche_pack_loader.py` | dòng 74 (`"pacing": PacingRules`), dòng 170 (kiểm giá trị) | Authoritative | `27711f60` |

### 1.4 Scope
- **In-scope:** `audio/impl/estimated_subtitle_reader.py` (mới), xuất ở `vidkit/audio/__init__.py`; `audio/models/pacing.py` (ba trường); `json_niche_pack_loader.py` (kiểm ba trường > 0); `project/impl/silent_audio_planner.py` (mới); `project_video_builder.py`; `video_build_cli.py` `compose_video`; `video_build.py` `BuiltVideo`; test `tests/unit/audio/test_estimated_subtitle_reader.py`, `tests/module/project/test_storyboard_timing.py`; `docs/modules/audio.md`, `modules/project.md`; USAGE §3 (ba khóa `pacing`).
- **Out-of-scope:** lệnh `video-storyboard` (B).
- **Invariants to preserve:** người gọi cũ của `ProjectVideoBuilder`, `compose_video` không đổi kết quả (tham số mới có mặc định); gói không ghi ba khóa mới thì giá trị mặc định 3,8 / 0,5 / 1,0; `audio` không nhập `project` (hướng phụ thuộc); hàm ≤ 40 dòng.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Khớp | `WordSceneAligner.align` nhận cue ước lượng của dự án mẫu, cho một khoảng mỗi cảnh | PRB-1 |
| CR-2 | Không cần âm thanh | `build` chạy khi có `SFX` không mức và không tệp | PRB-1 |

## 3. Acceptance criteria
- [x] 1. `EstimatedSubtitleReader` qua mọi ca unit của D-180 §3.5. (CR-1)
- [x] 2. Cue ước lượng khớp được (CR-1).
- [x] 3. `ProjectVideoBuilder(..., audio_planner=SilentAudioPlanner())` dựng được cảnh (CR-2); `BuiltVideo.scene_spans` có một khoảng mỗi cảnh.
- [x] 4. `pack.json` ghi được `pacing.syllables_per_second`, `lead`, `scene_gap`; giá trị ≤ 0 bị từ chối. (CR-1)
- [x] 5. Bốn tầng test như trước (không test cũ nào đỏ). (CR-1)

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** D-180 §3.1.
- **Rationale:** D-180 §2.
- **Decision / authority reference:** [D-180](../../../../Docs/Decisions/D-180_vidkit-storyboard-with-estimated-timing.md).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `audio/models/pacing.py` `PacingRules` | Thêm `syllables_per_second: float = 3.8`, `lead: float = 0.5`, `scene_gap: float = 1.0` (chú thích: "test values to be tuned by ear, D-180") | Trường mới |
| 2 | `json_niche_pack_loader.py` dòng 170 | Thêm vào bộ kiểm: `(pack.pacing.syllables_per_second > 0 and pack.pacing.lead >= 0 and pack.pacing.scene_gap >= 0, "pacing.syllables_per_second, pacing.lead and pacing.scene_gap", "above 0 (rate) and 0 or more")` | Kiểm |
| 3 | `estimated_subtitle_reader.py` | `class EstimatedSubtitleReader(SubtitleReader)`: `__init__(self, voices, marks, script, lang, rules, rate=None)` (`rate` `None` thì `rules.syllables_per_second`). `read(self, path)`: theo D-180 §3.1 bước 1 đến 4; tách ra hàm nhỏ `_syllables(word, lang) -> int`, `_ends_sentence(word) -> bool`, `_gap(kind, rules) -> float` (`(a + b) / 2` của `rules.range_of(kind)`), `_scene_cues(name, text, marks, t) -> (cues, t)`. Dấu nhịp lấy từ `marks.read(script)` nếu `marks` khác `None`; hai dấu ở một từ: lấy loại có giữa khoảng lớn hơn. Trả `list[Cue]` | Lớp mới |
| 4 | `project/impl/silent_audio_planner.py` | `class SilentAudioPlanner(AudioPlanner)`: `plan_sounds(...)` trả `()`; `plan_loudness(...)` trả `None`; docstring nêu D-180 | Lớp mới |
| 5 | `project_video_builder.py` | `__init__` thêm tham số cuối `audio_planner: AudioPlanner \| None = None`; sau hai nhánh cũ: `if audio_planner is not None: self._audio_planner = audio_planner`. `build`: trả `BuiltVideo(video, sound_cues, project.voice, total_seconds, loudness, scene_spans=tuple(spans.values()))` | Chữ ký cũ giữ |
| 6 | `video_build.py` `BuiltVideo` | Thêm `scene_spans: tuple = ()` cuối cùng (sau `motion_cache`); kiểm mọi chỗ gọi `BuiltVideo(...)` theo vị trí vẫn đúng (`grep -rn "BuiltVideo(" tools/vidkit`) | Trường mới |
| 7 | `compose_video` | Thêm `subtitles=None, audio_planner=None`; truyền `subtitles or SrtReader()` thay `SrtReader()`, và `audio_planner=audio_planner` vào `ProjectVideoBuilder`. Thêm hàm `script_readers(pack) -> (MarkdownScriptVoiceReader, MarkdownPauseMarkReader)` dựng cả hai từ `pack.script.heading`, `name_pattern`, `column`, và dùng nó ở `compose_video` | Một nơi dựng bộ đọc |
| 8 | `test_estimated_subtitle_reader.py` | Dùng `ScriptVoiceReader` và `PauseMarkReader` giả viết trong test. Các test: cắt câu ở `.?!…` và sau `”`; dấu ở từ 0; dấu ở từ cuối thay `scene_gap`; hai dấu một từ; `vi` một âm tiết mỗi từ; `en` cụm nguyên âm (`"handle"` → 2); chữ số (`"1964"` → 4); sàn 0,8 s; `lead`; `rate` của tham số thắng `rules` | 10 test |
| 9 | `test_storyboard_timing.py` | `test_estimated_cues_align_with_the_sample_script` (kịch bản của dự án mẫu `examples/sample-video`, `WordSceneAligner().align` không ném, số khoảng = số cảnh); `test_a_silent_planner_builds_without_sounds` (bản chép dự án mẫu, xóa tệp SRT và tệp tiếng động, thêm một `sfx` không có trong `sound_levels`; `compose_video(..., subtitles=EstimatedSubtitleReader(...), audio_planner=SilentAudioPlanner())` trả `BuiltVideo` có `scene_spans`); `test_pack_refuses_a_zero_syllable_rate` | 3 test |
| 10 | Tài liệu | `modules/audio.md`: `EstimatedSubtitleReader`; `modules/project.md`: `SilentAudioPlanner`, tham số mới; USAGE §3: ba khóa `pacing` | Khớp |
| 8b | `tools/vidkit/docs/SPEC.md` | Thêm ngay sau hàng `VK-97` (hay sau hàng `VK-` lớn nhất đã có) hàng `VK-101` chép nguyên từ khối mã "Hàng SPEC" ở D-180 §4; docstring của ít nhất một test mới nêu `VK-101` (test truy vết đòi mỗi `VK` có test) | Test truy vết xanh |
| 11 | `tools/vidkit` | `python run_tests.py` | OK |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** bộ nạp gói không tự nhận trường mới của `PacingRules`: thêm chúng vào chỗ bộ nạp liệt kê khóa của `pacing` và ghi vào Notes. Kịch bản mẫu không có dấu nhịp: test dấu nhịp chỉ ở mức unit.
- **Stop conditions:** `WordSceneAligner` từ chối cue ước lượng của kịch bản mẫu (thiết kế sai: báo Planner); một test cũ đỏ.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/audio/impl/estimated_subtitle_reader.py`, `project/impl/silent_audio_planner.py` | Mới |
| `audio/models/pacing.py`, `project/impl/json_niche_pack_loader.py`, `project_video_builder.py`, `video_build_cli.py`, `project/models/video_build.py`, `audio/__init__.py` | Tham số, trường |
| `tests/unit/audio/test_estimated_subtitle_reader.py`, `tests/module/project/test_storyboard_timing.py` | Mới |
| `docs/modules/audio.md`, `modules/project.md`, `USAGE.md` | Ghi |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python -m unittest tests.unit.audio.test_estimated_subtitle_reader -v` (trong `tools/vidkit`) | 10 OK | Not done | Not done |
| 2 | `python -m unittest tests.module.project.test_storyboard_timing -v` | `test_estimated_cues_align_with_the_sample_script` OK | Not done | Not done |
| 3 | Cùng lệnh: `python -m unittest tests.module.project.test_storyboard_timing -v` | `test_a_silent_planner_builds_without_sounds` OK | Not done | Not done |
| 4 | `python -m unittest tests.module.project.test_storyboard_timing -v` | `test_pack_refuses_a_zero_syllable_rate` OK | Not done | Not done |
| 5 | `python run_tests.py`; `python ../../.github/scripts/check_docs.py --diff` | OK; 0 phát hiện | Not done | Not done |

- **Independent review:** Pending — [EPIC-031D](EPIC-031D_review-a-to-c.md).

## Notes (written when done)
