# EPIC-041C — Nối `timeline` vào `project`: dựng từ `timeline.json`, ghép giọng, phụ đề sinh ra, SFX và nền, lệnh `video-timeline`

**Status:** ✅ Done (2026-12-04)
**Task type:** Execution
**Reasoning demand:** High — đổi gốc lắp ghép và đường dựng mà đường `scenes.json` vẫn phải chạy y như cũ
**Readiness:** Ready — thiết kế v0.3 §4.4, §4.6, §4.7, §4.8 khóa cách nối; phụ thuộc EPIC-041B, EPIC-041D
**Source:** Owner, chat 2026-12-04 ([D-211](../../../../Docs/Decisions/D-211_vidkit-timeline-source-of-truth.md), [D-212](../../../../Docs/Decisions/D-212_voice-split-per-line-for-all-niches.md), [D-213](../../../../Docs/Decisions/D-213_accept-pro013-timeline-epic.md))
**Risk:** 🔴 — sửa `ProjectSceneBuilder` sai thì mọi video cũ dựng khác; giọng ghép lệch thì phụ đề lệch
**Size:** L — khoảng 10 tệp `project`, test module và một test tích hợp ffmpeg
**Epic:** [EPIC-041](../README.md)
**Gate:** De-risk
**Depends on:** EPIC-041B, EPIC-041D

---

## 1. Context and problem

### 1.1 Context
Mô-đun thuần `timeline` (EPIC-041B, D) ra `CompiledEdit` gồm dữ liệu cảnh, giây giọng, âm thanh, dòng phụ đề. Task này nối nó vào `project` để mọi lệnh đi qua `compose_video` dựng được video từ `timeline.json` ([timeline.md](../../../../tools/vidkit/docs/modules/timeline.md) §4.7), với thay đổi nhỏ ở bộ dựng cảnh: chuyển cảnh từng cặp và giờ của lớp theo clip (§4.4, §4.6).

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | `project` chỉ dựng từ kịch bản, giọng dài, `.srt` | Không lệnh nào đọc được `timeline.json` (PRO-013 PRB-1) | CR-4 |
| PRB-2 | `build_scene` dùng một `join` chung; giờ của lớp là giây cảnh | Chuyển cảnh và lớp chồng sai giây (rà soát vòng 1 B-2, vòng 2 B-1) | CR-5 |
| PRB-3 | Phụ đề, mức âm thanh, sổ tài sản đến từ đường cũ | Video mới thiếu phụ đề, sai mức, dùng tệp chưa rõ giấy phép (vòng 1 B-4, N-2, N-7) | CR-4 |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `tools/vidkit/docs/modules/timeline.md` | §1, §4.1, §4.4, §4.6, §4.7, §4.8, §6, §7, §8 hàng "Đường dựng phải rẽ nhánh" | Authoritative | v0.3, 2026-12-04 |
| `tools/vidkit/docs/SPEC.md` | dòng VK-20, VK-166, VK-167, VK-168, VK-169 | Authoritative | 2026-12-04 |
| `.agents/rules/vidkit-code-rules.md` | §1, §1b, §1c, §2 (một gốc lắp ghép `project`), §3, §4, §5, §9, §10.4 | Authoritative | hiện hành |
| `tools/vidkit/vidkit/timeline/__init__.py` | API công khai (sau EPIC-041B, D) | Authoritative | commit đóng EPIC-041D |
| `tools/vidkit/vidkit/project/impl/project_scene_builder.py` | `ProjectSceneBuilder.build_scene` (dòng 75), `_join` (dòng 133), `_camera` (dòng 214) | Authoritative | `main` 2026-12-04 |
| `tools/vidkit/vidkit/project/models/scene_model.py` | `JoinSpec`, `SceneSpec`, `SceneFileSpec` (dòng 302-370) | Authoritative | `main` 2026-12-04 |
| `tools/vidkit/vidkit/project/impl/scene_file_reader.py` | `SceneFileReader.read` (dòng 69) | Authoritative | `main` 2026-12-04 |
| `tools/vidkit/vidkit/project/impl/video_build_cli.py` | `compose_video` (dòng 115), `load_pack` (dòng 174) | Authoritative | `main` 2026-12-04 |
| `tools/vidkit/vidkit/project/impl/json_project_loader.py`, `models/video_project.py` | `JsonProjectLoader.load` (dòng 43), `VideoProject` | Authoritative | `main` 2026-12-04 |
| `tools/vidkit/vidkit/project/impl/project_audio_planner.py` | `ProjectAudioPlanner.plan_sounds` (dòng 27), mức SFX (dòng 62), `BelowVoiceBedPlanner` (dòng 84) | Reference | `main` 2026-12-04 |
| `tools/vidkit/vidkit/project/impl/project_video_builder.py` | `ProjectVideoBuilder.build` (dòng 131), `BuiltVideo` (`models/video_build.py`) | Reference | `main` 2026-12-04 |
| `tools/vidkit/vidkit/project/impl/json_build_manifest.py`, `file_project_checker.py`, `file_next_step_advisor.py`, `cli.py` (dòng 79-83) | toàn tệp | Authoritative | `main` 2026-12-04 |
| Cổng có sẵn: `qa/contracts/checks.py` `MediaProbe`, `niche/contracts/image_source.py` `ImageSource`, `core/contracts/sound_mixer.py` `SoundMixer`, `audio/contracts/voice.py` `CaptionSplitter.split` (dòng 84), `audio/impl/srt_writer.py` `SrtWriter`, `assets/contracts/register.py` `AssetRegister` | chữ ký phương thức | Reference | `main` 2026-12-04 |

### 1.4 Scope
- **In-scope:** `SceneSpec.join` (chuyển cảnh vào) và trường `times` không phải khóa tệp (như `origin`); `build_scene` dùng danh sách chuyển cảnh từng cặp; `ClipMomentResolver` và dựng lớp có `times` bằng nó; `SceneFileReader.read_data(data, file, lang)`; `NumericMomentResolver`; `KeyCatalogue` cài bằng `scene_keys`; `EditDefaults` điền từ gói; `JsonProjectLoader` nhận `inputs.timeline` (bắt buộc `inputs.register`, không đòi `script`, `voice`, `subtitles`); `TimelineVideoBuilder` (cài `VideoBuilder`); ghép giọng `build/timeline_voice.wav` lưu theo băm; `build/timeline_subtitles.srt` qua `CaptionSplitter` + `SrtWriter`; mức SFX và nền theo §4.1, §4.4 bước 6; `compose_video` chọn đường theo `project.inputs`; `json_build_manifest.py`, `file_project_checker.py`, `file_next_step_advisor.py` theo §4.7; lệnh `video-timeline <dự án> [--json]` (bảng `EditTable`, lỗi `TL-nn`); kiểm nhà máy lớp đọc giờ không qua `scope.at` (§4.6) và sửa; `docs/USAGE.md` mục lệnh và `inputs.timeline`; dòng trong `.agents/skills/use-vidkit/SKILL.md`; VK-166, 167, 168, 169 đổi `B`.
- **Out-of-scope:** dựng Pilot 01 thật (EPIC-041E); sửa kỹ năng khác và rà mã (EPIC-041F); gỡ đường `scenes.json` (EPIC-041G); `video-storyboard --estimate` trên đường mới (báo lỗi rõ: không cần).
- **Invariants to preserve:** đường `scenes.json` cho cùng khung, cùng âm thanh như trước (goldens, regression, `test_all_projects_compose` xanh không cập nhật golden); không cảnh nào ghi `join` thì danh sách chuyển cảnh bằng `join` cũ cho mọi cặp; `project` là gốc lắp ghép duy nhất, chỉ nó nhập adapter cụ thể; tiêm qua hàm dựng, không trạng thái cấp mô-đun; tệp ≤ 400 dòng, hàm ≤ 40 dòng; lỗi `VidkitError` có `pointer`, `fix`; không đọc `.srt`, kịch bản để tính giờ trên đường mới; mix `-14 LUFS` và lint âm thanh có sẵn chạy như cũ; mọi tệp ảnh, video nguồn, thoại, âm thanh không phải `SFX-nn` của kho dự án có trong sổ tài sản; không gói mới; lệnh, cờ, mã lint mới vào `USAGE.md` và `use-vidkit/SKILL.md` cùng commit.

## 2. Evaluation criteria
Dùng CR-1..CR-5 của [PRO-013](../../../proposal/PRO-013.md) §2.1.

## 3. Acceptance criteria
- [x] 1. `project.json` có `inputs.timeline` + `inputs.register` thì `compose_video` dựng từ timeline; thiếu `register` hoặc tệp ngoài sổ là lỗi có `fix`; đường cũ không đổi (`test_vk168_timeline_requires_register`, `test_vk168_compose_picks_the_timeline_path`) (VK-168, VK-20, CR-4).
- [x] 2. Chuyển cảnh từng cặp: bảng `table` bằng ô thật của `SequentialScene` từng khung; không ghi `join` thì giống hệt hôm nay (`test_vk166_per_scene_join_matches_rendered_slots`, test hồi quy đường cũ) (VK-166, CR-5).
- [x] 3. Overlay bắt đầu giữa cảnh có `span`, khóa `t`, `emphasis.at` hiện đúng giây; danh sách nhà máy đọc giờ không qua `scope.at` ghi trong Notes, mỗi chỗ đã chuyển hoặc có lý do (`test_vk166_overlay_inner_times_are_clip_relative`) (VK-166, CR-5).
- [x] 4. Giọng ghép đúng `start` từng câu, không ghép lại khi đầu vào không đổi; phụ đề sinh từ `text`, tách dòng như hôm nay, `subtitle: false` không có dòng; SFX và nền đúng mức theo gói (`test_vk167_voice_track_joins_lines_at_their_start`, `test_vk167_subtitles_come_from_line_text`) (VK-167, D-212, CR-4).
- [x] 5. Tích hợp ffmpeg thật: 3 câu tổng hợp + 2 ảnh vẽ, dựng 6 s; độ dài video, `.srt` sinh ra, `LUFS` trong `±0,5 LU` của gói (`test_vk167_timeline_project_builds_and_probes`) (VK-167).
- [x] 6. `video-timeline <dự án> [--json]` in bảng và lỗi `TL-nn`, mã thoát 1 khi có lỗi, không dựng hình; `USAGE.md`, `use-vidkit/SKILL.md` có lệnh (VK-169, CR-1).
- [x] 7. Bốn mức test xanh (`run_tests.py --full`), kiểm kiến trúc xanh; VK-166..169 mức `B` (code rules §3.3, §6).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** `timeline.md` v0.3 §4.7: `TimelineVideoBuilder` cài cổng `VideoBuilder` có sẵn, dùng lại `ProjectSceneBuilder`, bộ trộn, lint; chuyển cảnh từng cặp ở `SceneSpec.join`; giờ của lớp theo clip qua `ClipMomentResolver`.
- **Rationale:** một gốc thời gian (CR-4), dùng lại bộ vẽ và mix (CR-5), đường cũ giữ nguyên đến EPIC-041G (D-211, D-213).
- **Decision / authority reference:** D-211, D-212, D-213; `timeline.md` v0.3 §10.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `tests/regression/`, `tests/module/project/` | Chạy `run_tests.py --full` trước khi sửa, ghi số test | Mốc xanh để so |
| 2 | `models/scene_model.py`, `impl/project_scene_builder.py` | `SceneSpec.join`, `times`; `build_scene` lập danh sách chuyển cảnh từng cặp; `_join` nhận cảnh | tiêu chí 2; mọi test cũ xanh |
| 3 | `project/impl/clip_moment_resolver.py`, `numeric_moment_resolver.py`, `project_scene_builder.py` | Lớp có `times` dựng với `ClipMomentResolver`; rà mọi `*_factories.py`, `comic` đọc giờ không qua `scope.at` | tiêu chí 3 |
| 4 | `impl/scene_file_reader.py` | `read_data(data, file, lang)`; `read` gọi nó | Đường cũ không đổi |
| 5 | `impl/scene_key_catalogue.py` (cài `KeyCatalogue`), `impl/edit_defaults_reader.py` | Từ `scene_keys` và gói | Parser kiểm khóa `layer` |
| 6 | `impl/json_project_loader.py`, `models/video_project.py` | `inputs.timeline`, bắt buộc `register` | tiêu chí 1 |
| 7 | `impl/timeline_video_builder.py`, `impl/timeline_voice_joiner.py`, `impl/timeline_subtitles.py` | Luồng §4.7: đo, kiểm sổ, giải, kiểm, biên dịch, ghép giọng theo băm, viết `.srt`, dựng cảnh, `SoundCue` | tiêu chí 4 |
| 8 | `impl/video_build_cli.py` `compose_video` | Chọn builder theo `inputs` | tiêu chí 1 |
| 9 | `json_build_manifest.py`, `file_project_checker.py`, `file_next_step_advisor.py` | Băm `timeline.json` và tệp nó trỏ; không đòi `script`, `voice`, `subtitles`; bỏ qua `build/` | Lệnh `video-check` đúng |
| 10 | `impl/video_timeline_cli.py`, `impl/cli.py` | Lệnh `video-timeline` | tiêu chí 6 |
| 11 | `tests/integration/test_timeline_project.py` | Dự án tạo lúc chạy: 3 câu tổng hợp, 2 ảnh vẽ, sổ tài sản | tiêu chí 5 |
| 12 | `docs/USAGE.md`, `.agents/skills/use-vidkit/SKILL.md`, `docs/SPEC.md`, `docs/modules/timeline.md`, `docs/modules/project.md` | Lệnh, khóa `inputs`, mức `B`, tên test | tiêu chí 6 và 7 |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** một nhà máy lớp đọc giờ thô mà chuyển sang `scope.at` làm đổi golden: giữ hành vi cũ khi lớp không có `times`, ghi vào Notes. `project_scene_builder.py` vượt 400 dòng: tách phần chuyển cảnh sang lớp riêng sau một cổng trong `project/contracts/`. Ghép MP3 lệch quá một khung: ghi số đo vào Notes và chuyển sang EPIC-041E kiểm trên Pilot 01.
- **Stop conditions:** đường `scenes.json` đổi khung hay âm thanh (golden hoặc regression đỏ) mà không giữ được; cần đổi kiểu của `timeline` (B, D); cần gói mới hay hạ ngưỡng `LUFS`; cần đổi lint có sẵn: dừng, `Blocked`, trả về thiết kế.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/project/**` | Đường dựng timeline, chuyển cảnh từng cặp, giờ theo clip, lệnh mới |
| `tools/vidkit/tests/module/project/`, `tests/integration/`, `tests/fakes/` | Test |
| `tools/vidkit/docs/USAGE.md`, `docs/SPEC.md`, `docs/modules/timeline.md`, `docs/modules/project.md`, `.agents/skills/use-vidkit/SKILL.md` | Tài liệu |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `cd tools/vidkit && python3 -m unittest tests.module.project.test_vk167_timeline_audio tests.integration.test_timeline_project` (`test_vk168_timeline_requires_register`, `test_vk168_compose_picks_the_timeline_path`) | OK | 2 + 4 test | OK; thiếu `register` là lỗi có `fix`, tệp ngoài sổ là lỗi `not in the asset register`, `compose_video` dựng `SC-V1`, `SC-V2` |
| 2 | `python3 -m unittest tests.module.project.test_vk166_clip_time` và `python3 -m unittest discover -s tests/regression -t .` | OK, golden không đổi | 4 test; 61 test hồi quy | OK; `joins` `[5, 10]` khung, cảnh con dài `slot + join sau`; đường cũ `[3, 3]`; golden không đổi |
| 3 | `python3 -m unittest tests.module.project.test_vk166_clip_time` (`test_vk166_overlay_inner_times_are_clip_relative`) | OK | `span` `(2.5, 5.0)`, `emphasis` `3.0` | OK; khảo sát nhà máy ở Notes |
| 4 | `python3 -m unittest tests.module.project.test_vk167_timeline_audio` | OK | 6 test | OK; giọng ghép đúng `start`, không ghép lại khi băm không đổi, phụ đề trong từng câu |
| 5 | `python3 -m unittest tests.integration.test_timeline_project` | OK, có số độ dài và `LUFS` | video 6 s (±0,2 s), `.srt` 3 dòng, `LUFS` `-14 ±0,5` | OK (4 test, 14 s) |
| 6 | `python3 -m unittest tests.integration.test_timeline_project` (`test_vk169_...`), `docs/USAGE.md`, `.agents/skills/use-vidkit/SKILL.md` | OK | bảng, `--json` khóa `timeline`, `TL-02` mã thoát 1 | OK |
| 7 | `cd tools/vidkit && python3 run_tests.py --full`, rồi `python3 .github/scripts/check_docs.py` | OK cả bốn mức | xem Notes | OK (xem Notes cho số test) |

- **Independent review:** rà mã EPIC-041F (B, C, D chung một lần, quy tắc mã §7).

## Notes (written when done)
- **Kết quả:** `inputs.timeline` + `inputs.register` dựng được video thật. `python3 run_tests.py --full` xanh cả bốn mức (mã thoát 0): `module/project` 406 test, `integration` 150 test, `regression` 61 test, `module/architecture` 26 test, `unit/timeline` 62 và `module/timeline` 13; `check_docs.py` OK. Chạy tay thêm `video-make`, `video-next`, `video-check` trên dự án timeline: manifest ghi, `video-check` đủ, `video-next` đòi duyệt. `VK-166..169` đổi `S` → `B` (tên test ở SPEC). Đường `scenes.json` giữ nguyên: golden và regression không đổi.
- **Môi trường:** lần chạy nền đầu tiên có 2 lỗi ở `test_motion_wiring` do container thiếu OpenCV (chất lượng `final` đòi `cv2`); không liên quan đến thay đổi (cùng lỗi khi stash). Cài `opencv-python-headless` vào môi trường chạy (không thêm vào repo) thì hai test xanh. Sau đó lộ ra hai stub test thiếu trường `timeline` (`test_motion_wiring`, `test_render_profile`), đã thêm `timeline=False`.
- **Điểm lệch so với hợp đồng, ghi rõ:** (1) đo âm thanh bằng lớp mới `FfprobeAudioProbe` ở `media` vì `FfprobeProbe` từ chối tệp không có luồng hình; (2) tách `TimelineAnalyst` (phân tích, trả lỗi thành danh sách) khỏi `TimelineVideoBuilder` để `video-timeline` liệt kê hết lỗi mà không dựng cảnh; thêm các cổng `VoiceJoiner`, `CaptionPlanner`, `PictureSizer`, `TimelineAnalyst` (quy tắc mã §1b); (3) `SceneReader.read_data(data, file, reporter)` thêm làm phương thức trừu tượng, không có tham số `lang` vì dữ liệu biên dịch không có `$lang`; (4) gói chưa có bảng tên chuyển cảnh, nên `EditDefaults.transitions` chỉ có tên `default` (= `join` của gói); (5) `BGM-nn` phải có hàng trong sổ, `SFX-nn` dùng chung thì không; (6) `video-make` bỏ bước phụ đề của đường cũ khi là dự án timeline; (7) `_toned` chuyển thành hàm `toned_picture` (giữ `ProjectSceneBuilder._toned` cho test cũ), `_parse_subjects` chuyển sang `scene_subjects.py` để `scene_file_reader.py` còn dưới 400 dòng; (8) cùng một `SFX-nn` dùng hai mức trong một timeline là lỗi (bảng `sound_levels` chỉ có một mức cho mỗi mã).
- **Khảo sát nhà máy lớp đọc giờ không qua `scope.at` (§4.6):** không còn chỗ nào đọc giờ cảnh thô; mọi `span`, `at`, `until`, `start` của `marks`, `bursts`, `target_span`, `emphasis` đều qua `scope.at`. Ba nhóm khóa giữ nguyên vì không phải giờ của cảnh: FX-17 `from` (giây của tệp nguồn), số trong `time_map` (giây từ đầu lớp) và các độ dài (`linger`, `tail`, `fade_out`, `write_on`, `grow`). Không đổi golden nào.
- **Đo được:** video 6 s (±0,2 s), `.srt` 3 dòng, `LUFS` trong ±0,5 LU của gói (-14); giọng ghép không ghép lại khi đầu vào không đổi (`mtime` giữ nguyên). Độ lệch của ghép MP3 (mốc 1 khung) chưa đo: đầu vào thử là WAV tổng hợp; chuyển sang EPIC-041E kiểm trên giọng thật của Pilot 01.
- Rà soát độc lập: gộp vào EPIC-041F (B, C, D chung một lần).
