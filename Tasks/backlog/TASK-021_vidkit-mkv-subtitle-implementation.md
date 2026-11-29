# TASK-021 — Vidkit dựng ra MKV, phụ đề đúng theo Long và Short

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** Medium — cách làm đã khóa, nhưng đụng nhiều lệnh và test.
**Readiness:** Draft — chờ rà độc lập D-186.
**Priority:** P1
**Board:** Cài đặt D-186: mọi đầu ra `.mkv` có track phụ đề, Long không in chữ, kiểm DL và VO
**Source:** Owner yêu cầu MKV và phụ đề (D-185, 2026-11-29); thiết kế ở TASK-020.
**Risk:** 🟡 — hỏng đường dựng video, mất track hoặc in chữ đôi.
**Size:** L — khoảng 20 tệp mã, test và tài liệu.
**Gate:** De-risk
**Depends on:** [D-186](../../Docs/Decisions/D-186_vidkit-mkv-subtitle-delivery-design.md) đã rà; [EPIC-028](../epics/EPIC-028_vidkit-ci-and-open-points/README.md) đã ở `main` (`05f290ab`); [TASK-020](TASK-020_mkv-and-format-subtitle-output.md).

---

## 1. Context and problem

### 1.1 Context
Công cụ còn ra `.mp4` và in phụ đề lên mọi định dạng. Hiện trạng và phép thử: D-186 §1.

### 1.2 Core problems (PRB-1, PRB-2...)

| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Đầu ra và cách hiện phụ đề chưa theo D-185 (từ TASK-020) | Đổi tên mà không đổi đóng gói; Long vẫn in chữ | O2, AC3 |
| PRB-2 | Kiểm phụ đề dễ bị hiểu là đã kiểm giọng (từ TASK-020) | SRT đúng, giọng sai vẫn qua | C5, R-8 |

### 1.3 Required inputs

| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Decisions/D-186_vidkit-mkv-subtitle-delivery-design.md` | §1, §3 | Authoritative | Bản đã rà độc lập |
| `Docs/Documentary-System/common/workflows/P3_production-and-qc/WORKFLOW_08_PRODUCTION_VALIDATION.md` | `RULE-08-CONTAINER-SUBTITLES` | Authoritative | D-185 |
| `.agents/rules/vidkit-code-rules.md` | Toàn tệp | Authoritative | Bản ở `main` lúc bắt đầu |
| `.agents/skills/develop-vidkit/SKILL.md` | Toàn tệp | Reference | Như trên |
| `tools/vidkit/vidkit/` | Các tệp ghi ở §4.2 | Authoritative | `05f290ab` (D-186 đọc ở `1f70d3df`) |

### 1.4 Scope
- **In-scope:** tệp ở §4.2; test dưới `tools/vidkit/tests/`; `tools/vidkit/docs/` (SPEC, CONTRACTS, USAGE, TUTORIAL, SAD, `modules/`); `.github/scripts/check_docs.py` mục 7d; `.agents/skills/publish-video/scripts/prepublish.py`; `.agents/templates/publish-pack.md` dòng tệp video cuối.
- **Out-of-scope:** bản dẫn xuất cho nền tảng không nhận MKV; ASR; đổi tên hay dựng lại video đã nghiệm thu; Remotion (chữ `subtitle` ở đó là tiêu đề đồ họa).
- **Invariants to preserve:** codec, hồ sơ chất lượng, âm lượng không đổi; khung hình Short giống từng điểm ảnh, golden không đổi; `FfmpegEncoder.encode` và `Renderer` giữ chữ ký; không `--json` thì mã thoát giữ nghĩa cũ; mỗi tệp mã tối đa 400 dòng; hành vi mới là lớp trừu tượng ở `contracts/` và lớp cài ở `impl/`, giá trị ở `models/`; import qua gốc mô-đun, chỉ `project` ghép adapter; mỗi lớp và hàm công khai có docstring kèm ví dụ chạy được; `final/*.mp4` cũ vẫn hợp lệ.

## 2. Evaluation criteria (CR-1, CR-2...)

| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đầu ra đúng chính sách (từ TASK-020) | Probe, trích track và trình phát | PRB-1 |
| CR-2 | Bằng chứng QC đúng phạm vi (từ TASK-020) | DL tách khỏi VO | PRB-2 |

## 3. Acceptance criteria
- [ ] 1. Mọi lệnh tạo video của vidkit ra Matroska thật; bản có lời có đúng một track UTF-8 theo D-186 §3, không lời có 0 track (O2, AC3).
- [ ] 2. Khung Long không có chữ phụ đề; khung Short như cũ; `--audio-only` không làm mất track và từ chối đúng các ca D-186 §3 (AC3).
- [ ] 3. Bản rà và manifest có DL-1 đến DL-4 và VO-1; VO-1 không bao giờ tự PASS (C5, R-8).
- [ ] 4. `check_docs.py` và `prepublish.py` nhận cả `.mkv` và `.mp4` cũ (AC3).
- [ ] 5. Một bản mẫu Long và một bản mẫu Short được mở bằng trình phát thật, ghi tên trình phát, phiên bản, tắt và bật track (AC3).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** D-186 §3 (ghép track trong lệnh mã hóa; định dạng suy từ `composition`; `delivery.speech`).
- **Rationale:** một lần ghi tệp, không đổi hợp đồng dựng khung; đã thử cờ ffmpeg.
- **Decision / authority reference:** D-185, D-186.

### 4.2 Execution plan

| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `docs/SPEC.md` | Thêm `VK-102` (đóng gói và track), `VK-103` (in theo định dạng), `VK-104` (DL, VO, manifest); nếu số đã dùng thì lấy số kế tiếp | Mỗi yêu cầu nêu D-186 |
| 2 | `core/models/types.py` | `SubtitleTrack(path, language, title, default)`; `SubtitleStreamFacts(codec, language, default, forced)`; `MediaFacts` thêm `container=""`, `subtitles=()` có mặc định | Mã cũ vẫn dựng được |
| 3 | `project/models/delivery.py`, `video_project.py`, `impl/json_project_loader.py` | `DeliveryPolicy.of(project)`; `VideoProject.speech`; đọc `delivery.speech` (phải là bool) | Ca vuông và ngôn ngữ lạ báo lỗi có `fix` |
| 4 | `audio/contracts`, `audio/impl/delivery_cues.py`, `srt_writer.py` | Cắt và dời cue; ghi giữ ngắt dòng khi viết SRT giao | Test cue vượt cuối, cue ngoài đoạn |
| 5 | `media/impl/ffmpeg_command_builder.py` | Nhận `SubtitleTrack` ở hàm khởi tạo; `-map` rõ; `-c:s srt`; metadata; `-disposition:v:0 default`, `-disposition:a:0 default`, `-disposition:s:0 default` hoặc `0`; `-default_mode passthrough`; `-t`; bỏ `-movflags` | Test lệnh thuần |
| 6 | `media/contracts/remuxer.py`, `impl/ffmpeg_remuxer.py`; mới `subtitle extractor` | `remux_audio(video_in, audio_in, video_out, seconds, subtitle=None)`, không `-shortest`; trích `0:s:0` ra SRT | Track còn nguyên sau remux |
| 7 | `media/impl/ffprobe_probe.py`, `ffmpeg_info_probe.py` | Đọc container, codec, ngôn ngữ, default, forced của phụ đề | Hai probe cho cùng kết quả |
| 8 | `project/impl/project_scene_builder.py` `_frame_layers` | Chỉ thêm `SubtitleLayer` khi chính sách in và cảnh bật | Long không lớp phụ đề ở mọi lệnh |
| 9 | `project/impl/encoder_choice.py`, `video_build_cli.py`, `video_scene_cli.py`, `command_wiring.py`, `video_make_cli.py` (cả help `--audio-only`) | Tên `.mkv`; SRT giao; mỗi clip cảnh một encoder; không lời thì xóa SRT giao cũ cùng suffix; so track trước khi remux | Ca `--audio-only` của D-186 |
| 10 | `standard_fx_demo_suite.py`, `standard_clip_builder.py`, `render/impl/standard_benchmark_runner.py`, `contracts/fx_demos.py` | Đổi sang `.mkv`, không track | Không còn `.mp4` đầu ra trong `vidkit/` |
| 11 | `qa/impl/probe_facts_checker.py`, `meter_video_checks.py`, `video_review_cli.py`, `models/options.py` | Kiểm container và track; dòng DL, VO; `video-make` truyền kỳ vọng và SRT giao; `video-review` thêm `--project` | Dòng đúng bảng D-186 |
| 12 | `json_build_manifest.py` | Thêm `output.container`, `output.subtitle` | Manifest cũ vẫn đọc được |
| 13 | `check_docs.py`, `prepublish.py`, `publish-pack.md` | Nhận `.mkv`; loại preview, draft, clip cảnh ở cả hai đuôi | `.mkv` bị cấm trong Git như `.mp4` mới |
| 14 | `docs/` của vidkit | Cập nhật CONTRACTS, USAGE, TUTORIAL, SAD, `modules/` | Tài liệu khớp mã |
| 15 | Hai bản mẫu | Dựng `--quality preview` một dự án Long, một Short; kiểm bằng ffprobe và trình phát | Bằng chứng ở §6 |

Ca kiểm bắt buộc:

| Tầng | Ca |
| :--- | :--- |
| Unit | Chính sách Long, Short, vuông, không lời, ngôn ngữ; cắt cue; lệnh builder và remux |
| Module | Lớp phụ đề theo định dạng; SRT giao; tên đầu ra từng lệnh; `--audio-only` (chỉ có `.mp4`, mốc đổi, Short đổi chữ, Long đổi chữ, không lời); DL, VO; manifest |
| Integration | ffmpeg thật: container, hai cờ, dấu tiếng Việt, độ dài, thẻ màu BT.709, remux giữ track, clip cảnh có mốc từ 0 |
| Regression | Cue vượt cuối không kéo dài video; remux không mất cue; golden không đổi |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** test cũ khẳng định `.mp4`, `+faststart`, hoặc phụ đề in trên khung Long thì sửa theo D-186 và liệt kê trong Notes.
- **Stop conditions:** độ dài MKV lệch quá một khung ở hồ sơ đang dùng; ffmpeg của CI không nhận `-default_mode`; trình phát hiện track Short dù default=0; cần sửa golden; tệp ngoài phạm vi phải đổi.

## 5. Output

| File or place | Change |
| :--- | :--- |
| `tools/vidkit/` | Mã, test, tài liệu theo §4.2 |
| `.github/scripts/check_docs.py`, `.agents/skills/publish-video/scripts/prepublish.py`, `.agents/templates/publish-pack.md` | Nhận `.mkv` |

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `cd tools/vidkit && python run_tests.py` | Xanh bốn tầng, gồm ca Integration | Not done | Not done |
| 2 | `cd tools/vidkit && python run_tests.py` và so khung Long, Short | Đúng bảng ca kiểm; golden không đổi | Not done | Not done |
| 3 | `python -m vidkit video-make <folder> --quality preview --json` | Có DL-1 đến DL-4, VO-1 là REVIEW | Not done | Not done |
| 4 | `python .github/scripts/check_docs.py` | 0 lỗi; `prepublish.py` tìm thấy bản `.mkv` | Not done | Not done |
| 5 | `ffprobe -v error -show_streams -of json <file.mkv>` và mở bằng trình phát | Cờ đúng; ghi trình phát và quan sát | Not done | Not done |

- **Independent review:** Pending fresh reviewer context (D-070).

## Resume
Chưa bắt đầu. Mở khi D-186 được rà đạt; đối chiếu §4.2 với thay đổi của EPIC-028 (`05f290ab`) rồi đặt `Ready`.
