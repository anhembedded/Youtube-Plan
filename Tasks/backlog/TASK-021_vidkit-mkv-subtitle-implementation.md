# TASK-021 — Vidkit dựng ra MKV, phụ đề đúng theo Long và Short

**Status:** 🟡 In progress
**Task type:** Execution
**Reasoning demand:** Medium — cách làm đã khóa, nhưng đụng nhiều lệnh và test.
**Readiness:** Ready — đủ bảy cổng DoR; hợp đồng đạt rà độc lập lần 3 (2026-11-29, ghi ở TASK-020).
**Priority:** P1
**Board:** Cài đặt D-186: mọi đầu ra `.mkv` có track phụ đề, Long không in chữ, kiểm DL và VO
**Source:** Owner yêu cầu MKV và phụ đề (D-185, 2026-11-29); thiết kế ở TASK-020.
**Risk:** 🟡 — hỏng đường dựng video, mất track hoặc in chữ đôi.
**Size:** L — khoảng 45 tệp mã, test và tài liệu.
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
| `tools/vidkit/vidkit/` | Đúng các tệp và symbol ở §4.2 | Authoritative | `bf8938bc` |
| `tools/vidkit/tests/` | `fakes/doubles.py`, `module/architecture/test_classes.py`, `fixtures/epic016d_baseline.json`, tệp ở bảng ca kiểm, test gãy | Authoritative | `bf8938bc` |
| `tools/vidkit/docs/` | `SPEC.md` VK-59, VK-85; `CONTRACTS.md`; `USAGE.md`; `TUTORIAL.md`; `SAD.md`; `modules/` | Authoritative | `bf8938bc` |
| `tools/vidkit/demos/fx/demo_vfx_showcase.py`, `tools/vidkit/examples/sample-video/` | `OUT_VIDEO`; `prepare.py` và dự án `VP-901_en` | Authoritative | `bf8938bc` |
| `.github/scripts/check_docs.py` | Mục 7d, 7e, phép kiểm bảng tư liệu (khoảng dòng 250 đến 330) | Authoritative | `bf8938bc` |
| `.agents/skills/publish-video/scripts/prepublish.py`, `.agents/skills/review-video/scripts/probe.py`, `.agents/skills/review-video/references/rubric.md` | Chọn bản dựng, PP-4, PP-10; đọc luồng, TE-7, TE-9 | Authoritative | `bf8938bc` |
| `.agents/templates/publish-pack.md`, `.agents/skills/validate-production/SKILL.md`, `Docs/Documentary-System/common/gates/QUALITY_GATES_QG0_TO_QG8.md`, `Docs/Documentary-System/common/workflows/P3_production-and-qc/README.md` | Dòng ghi `.mp4` hoặc đổi tên SRT | Authoritative | `bf8938bc` |

### 1.4 Scope
- **In-scope:** tệp ở §4.2; `__init__.py` của `core`, `audio`, `media`, `qa`, `project` để xuất tên mới; `tools/vidkit/tests/`; `tools/vidkit/docs/`.
- **Out-of-scope:** bản dẫn xuất cho nền tảng không nhận MKV; ASR; đổi tên hay dựng lại video đã nghiệm thu; Remotion (chữ `subtitle` ở đó là tiêu đề đồ họa); script dựng riêng trong thư mục từng video.
- **Invariants to preserve:** codec, hồ sơ chất lượng, âm lượng, dung sai độ dài không đổi; khung hình Short giống từng điểm ảnh, golden không đổi; chữ ký `Encoder.encode`, `Renderer.render`, `CommandBuilder.build`, `FactsChecker.check` không đổi; tham số mới của hàm khởi tạo có mặc định; mỗi tệp tối đa 400 dòng, mỗi hàm tối đa 40 dòng; hành vi mới là lớp `abc.ABC` ở `contracts/` và lớp cài ở `impl/`; `models/` chỉ thêm ba giá trị của D-187 vào `DATA_ALLOWLIST`; `qa` chỉ import `core`, `scene`; import qua gốc mô-đun, chỉ `project` ghép adapter; lớp và hàm công khai có docstring kèm ví dụ chạy được; `final/*.mp4` cũ vẫn hợp lệ.

## 2. Evaluation criteria (CR-1, CR-2...)

| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đầu ra đúng chính sách (từ TASK-020) | Probe, trích track và trình phát | PRB-1 |
| CR-2 | Bằng chứng QC đúng phạm vi (từ TASK-020) | DL tách khỏi VO | PRB-2 |

## 3. Acceptance criteria
- [x] 1. Mọi lệnh tạo video của vidkit ra Matroska thật; đầu ra có cue lời có đúng một track UTF-8 theo D-186 §3; không lời, hoặc clip cảnh không có cue, có 0 track (O2, AC3).
- [ ] 2. Khung Long không có chữ phụ đề; khung Short như cũ; `--audio-only` không làm mất track và từ chối đúng các ca D-186 §3 (AC3).
- [x] 3. Bản rà (`rows`) có DL-1 đến DL-5 và VO-1, DL-4, DL-5, VO-1 không bao giờ tự PASS; manifest ghi `output.container`, `output.subtitle` và, như hiện nay, mã các dòng FLAG, REVIEW (C5, R-8).
- [x] 4. `check_docs.py`, `prepublish.py` và `probe.py` nhận cả `.mkv` và `.mp4` cũ; MKV đúng không bị FLAG ở `TE-7`, `TE-9` (AC3).
- [ ] 5. Một bản mẫu Long và một bản mẫu Short được mở bằng trình phát thật, ghi tên trình phát, phiên bản, tắt và bật track (AC3).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** D-186 §3 (ghép track trong lệnh mã hóa; định dạng suy từ `composition`; `delivery.speech`).
- **Rationale:** một lần ghi tệp, không đổi hợp đồng dựng khung; đã thử cờ ffmpeg.
- **Decision / authority reference:** D-185, D-186.

### 4.2 Execution plan

| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `docs/SPEC.md`, `docs/CONTRACTS.md` | Thêm `VK-102` (đóng gói, track, cue), `VK-103` (in theo định dạng, `--audio-only`), `VK-104` (DL, VO, manifest), số đã dùng thì lấy kế tiếp; sửa chữ `.mp4`, `+faststart` ở VK-59, VK-85 và CONTRACTS | SPEC khớp D-186 |
| 2 | `core/models/types.py`; `tests/module/architecture/test_classes.py` `DATA_ALLOWLIST` | Giá trị `SubtitleTrack(path, language, title, default)`, `SubtitleStreamFacts(codec, language, default, forced)`, `DeliveryPlan(speech, burned, track_default, language, title)`; `MediaFacts` thêm `container: str = ""`, `subtitles: tuple = ()`; ghi ba tên kèm D-187 | Test kiến trúc xanh |
| 3 | `project/contracts/delivery.py` `DeliveryPolicy`; `project/impl/composition_delivery_policy.py` | `plan(project) -> DeliveryPlan`, `srt_name(name, suffix, plan) -> str`; `VidkitError` có `fix` cho khung vuông, ngôn ngữ lạ khi có lời | Đúng D-186 |
| 4 | `project/models/video_project.py`, `project/impl/json_project_loader.py`, `file_project_checker.py` `FileProjectChecker` | `VideoProject.speech: bool = True` (trường cuối); đọc `delivery.speech`, không phải bool là lỗi; `FileProjectChecker(register, policy: DeliveryPolicy hoặc None = None)`, `None` nghĩa là `CompositionDeliveryPolicy()`; lỗi của `plan` thành finding `PROJECT-DELIVERY` | `video-check`, `video-next`, `video-make` báo lỗi mà không đổi nơi ghép |
| 5 | `audio/contracts/speech.py` `CueClipper`, `SubtitleWriter.write`; `audio/impl/delivery_cue_clipper.py`, `srt_writer.py` | `clip(cues, start, length) -> list[Cue]` theo dòng "Cue giao" của D-186 (lỗi `AudioError`); `write(cues, path, keep_lines=False)` | `video-subtitles` ghi như cũ |
| 6 | `media/impl/ffmpeg_command_builder.py` | `FfmpegCommandBuilder(codec="libx264", subtitle=None)`; `-map` rõ; `-c:s srt`; metadata `language`, `title`; `-disposition:v:0 default`, `-disposition:a:0 default`, `-disposition:s:0 default` hoặc `0`; `-default_mode passthrough`; `-t` khi có tiếng hoặc track; bỏ `-movflags` | Test lệnh thuần |
| 7 | `media/contracts/remuxer.py`, `media/impl/ffmpeg_remuxer.py` | `remux_audio(video_in, audio_in, video_out, seconds, subtitle=None)`; map hình, tiếng mới, SRT mới; cùng `-c:s srt`, metadata, cả ba `-disposition` và `-default_mode passthrough` như bước 6; `-t seconds`; không `-shortest` | Cue cuối còn, cờ đúng |
| 8 | `qa/contracts/checks.py` `SubtitleExtractor`; `media/impl/ffmpeg_subtitle_extractor.py` `FfmpegSubtitleExtractor` | `extract(video) -> list[SubtitleLine]` (trích `0:s:0` vào thư mục tạm, đọc bằng `SrtReader`); lỗi `MediaError` | Trích đúng mốc, dấu |
| 9 | `media/impl/ffprobe_probe.py`, `ffmpeg_info_probe.py` | Điền `container`, `subtitles`; `duration` theo dòng "Độ dài" của D-186 | Hai probe cùng kết quả ở 15, 30, 60 fps |
| 10 | `project/impl/project_scene_builder.py` `ProjectSceneBuilder`; `project_video_builder.py` `ProjectVideoBuilder.build`; `project/models/video_build.py` `BuiltVideo` | Tham số cuối `delivery_policy: DeliveryPolicy hoặc None = None` (`None` là bản thật); `build_scene` gọi `plan(project)`, chỉ thêm `SubtitleLayer` khi `plan.burned` và cảnh bật; phương thức công khai `ProjectSceneBuilder.subtitle_setup(spec, project) -> tuple` (chỉ ở lớp cài, không thêm vào hợp đồng `SceneGraphBuilder`) gồm `(scene, burned, size, bottom, edge, highlight)`; `build` điền `BuiltVideo.subtitle_setup: tuple = ()`. `compose_video` và hàm khởi tạo `ProjectVideoBuilder` không đổi | Long không lớp phụ đề; khung vuông lỗi ở `video-build`, `video-scene`, `video-frame`, `video-storyboard`, `bench` |
| 11 | `project/contracts/delivery_record.py` `DeliveryRecord`; `project/impl/json_delivery_record.py` `JsonDeliveryRecord` | `fingerprint(plan, setup, cues) -> str`, `read(path) -> str or None`, `write(path, fingerprint)` | Đúng dòng `--audio-only` |
| 12 | `project/impl/encoder_choice.py` `make_encoder`; `video_build_cli.py` `StandardBuildCommand`, `add_build_arguments` | `make_encoder(..., subtitle=None)`; tham số mới `delivery_policy`, `cue_clipper`, `delivery_record`, `delivery_checks`, đều `None` là bản thật; tên `.mkv`; clipper trả rỗng khi có lời thì `AudioError`; `--audio-only` so dấu vân tay trước khi ghi; SRT tạm `.<tên>.tmp.srt`; sau dựng hoặc remux thành công mới đổi tên SRT rồi `DeliveryRecord.write`, sau đó DL; ghi `outputs` `subtitles`; sửa help `--audio-only` | Từ chối thì bản cũ không đổi |
| 13 | `video_scene_cli.py` `StandardSceneCommand` | Tham số mới `delivery_policy`, `cue_clipper`, `srt_reader`, `srt_writer`, `None` là bản thật; mỗi cảnh: `clip` theo đoạn, `make_encoder` với track của đoạn, xóa SRT tạm; clipper trả rỗng thì 0 track và báo, không lỗi; `.mkv` | Mốc từ 0 |
| 14 | `qa/contracts/checks.py` `DeliveryChecker`; `qa/impl/delivery_checks.py` `DeliveryChecks(extractor)` | `rows(path, facts, plan=None, expected=None) -> list[CheckRow]` theo bảng DL, VO; `video-build` `_check_output` dùng DL-1 đến DL-3 | FLAG thì mã 1 |
| 15 | `project/models/options.py` `ReviewOptions`, `MakeOptions.to_review_options(video, out=None, plan=None, srt=None)`; `project/contracts/review.py` `ReviewTargetResolver`; `project/impl/review_target_resolver.py` `ProjectReviewTargetResolver(policy=None)`; `video_review_cli.py` | `ReviewOptions` thêm `plan: DeliveryPlan hoặc None = None`, `project: Path hoặc None = None`; `resolve(options) -> ReviewOptions`: không `project` thì giữ nguyên; có thì nạp bằng `JsonProjectLoader` (gốc `options.repo` hoặc `find_repo_root`), điền `plan`, suffix là phần tên tệp sau `project.name` (rỗng, `_preview`, `_draft`, khác là lỗi), `srt` mặc định `output / srt_name`, `--srt` được ưu tiên, không lời thì `None`; `StandardReviewCommand(reviewer, reporter, resolver=None)` gọi `resolve` trước; `StandardVideoReviewer(..., delivery_checks=None)`: `expected` cho DL-3 là cue đọc từ `options.srt` | `video-review` đúng: không `--project`, có lời, không lời |
| 16 | `video_make_cli.py` `add_make_arguments`, `StandardMakeCommand`, `_run_step2`, `_review_and_record`, `_run_steps4_5`, `run_video_make`; `command_wiring.py` `build_command`, `reviewer`, `review_command`; `project/contracts/manifest.py`; `json_build_manifest.py` | `StandardMakeCommand(..., delivery_policy=None)`; truyền `plan`, SRT giao vào bước rà và manifest; `_review_and_record` dùng `CompositionDeliveryPolicy()`; `_run_step2` không xóa manifest khi `audio_only`; `_run_step3` so sha256 của video trước và sau khi dựng, nếu `audio_only` thất bại mà video đã đổi thì xóa manifest; `write(..., sampler=None, delivery: DeliveryPlan hoặc None = None, srt: Path hoặc None = None)` luôn ghi `output.container`, có `delivery` thì ghi `output.subtitle` (`speech`, `burned`, `default` = `track_default`, `language`, `srt_file` = tên tệp, `srt_sha256_12`; hai khóa cuối `null` khi không `srt`); sửa help `--audio-only` | Manifest cũ vẫn đọc được; từ chối thì manifest còn |
| 17 | `standard_fx_demo_suite.py`, `contracts/fx_demos.py`, `standard_clip_builder.py`, `cli.py` (help `--out`), `render/impl/standard_benchmark_runner.py`, `demos/fx/demo_vfx_showcase.py` | `.mkv`, không track | Không còn đầu ra `.mp4` |
| 18 | `.agents/skills/review-video/scripts/probe.py`, `references/rubric.md` | Matroska: `TE-9` là INFO N/A; `TE-7` đọc thẻ `DURATION`, kể cả nhánh không có ffprobe (đọc dòng `DURATION` của banner); không có thẻ thì INFO; MP4 như cũ | MKV mẫu không FLAG `TE-7`, `TE-9` |
| 19 | `.github/scripts/check_docs.py` mục 7d, 7e (cả hai glob và thông báo), phép kiểm bảng tư liệu; `prepublish.py`; `.agents/templates/publish-pack.md`; `.agents/skills/validate-production/SKILL.md`; `Docs/Documentary-System/common/gates/QUALITY_GATES_QG0_TO_QG8.md`; `Docs/Documentary-System/common/workflows/P3_production-and-qc/README.md` | Nhận `.mkv` và `.mp4` cũ ở mọi glob và regex (PP-10 gồm cả hai đuôi); loại preview, draft, clip cảnh; PP-4 nhận SRT `_CC_youtube`; kit tự đặt tên SRT | `final/x.mkv` bị 7e chặn |
| 20 | `docs/USAGE.md`, `TUTORIAL.md`, `SAD.md`, `modules/` | Cập nhật | Tài liệu khớp mã |
| 21 | Hai bản chép `<tmp>/short`, `<tmp>/long` của `tools/vidkit/examples/sample-video` | Từ gốc repo, đặt `PYTHONPATH=tools/vidkit`; `python <bản chép>/prepare.py`; gọi `<P>` là `<bản chép>/Docs/Niches/DEMO_Sample/Videos/hello-object-2026/produce/VP-901_en`; Short giữ 540×960, bản Long đổi `composition` trong `<P>/project.json` thành 960×540; `python -m vidkit video-subtitles <P> --repo <bản chép>`; `python -m vidkit video-make <P> --quality sample --repo <bản chép>` | Hai `.mkv` trong `<P>/build` |

Ca kiểm bắt buộc (mỗi test ghi `VK-102`, `VK-103` hoặc `VK-104` trong docstring):

| Tệp test mới hoặc sửa | Ca và kỳ vọng |
| :--- | :--- |
| `tests/unit/project/test_delivery_policy.py` | Long, Short, vuông (lỗi), ngôn ngữ lạ, không lời, `eng` và `vie`, tên SRT theo định dạng và suffix |
| `tests/unit/audio/test_delivery_cue_clipper.py` | Không thứ tự, chồng lấn vượt cuối, ngoài đoạn, dài 0 ms, rỗng, ký tự đánh dấu (lỗi), giữ ngắt dòng |
| `tests/unit/media/test_command.py`, `test_ffmpeg_remuxer.py` | Cờ của bước 6, 7; không `-movflags`, không `-shortest` |
| `tests/module/project/test_video_project.py` | `video-check`: khung vuông, ngôn ngữ lạ khi có lời ra `PROJECT-DELIVERY`; `delivery.speech` không phải bool là lỗi |
| `tests/module/project/test_video_make.py` | `--audio-only` bị từ chối qua `video-make`: video, SRT, hồ sơ, manifest không đổi; remux xong rồi kiểm lỗi: manifest bị xóa |
| `tests/module/project/test_review_target.py` | `ProjectReviewTargetResolver`: suffix rỗng, `_preview`, `_draft`, suffix khác là lỗi; `--srt` được ưu tiên; không lời; không `--project` chỉ ra DL-1 |
| `tests/unit/qa/test_delivery_checks.py` | PASS và FLAG của DL-1, DL-2 (ngôn ngữ, default, forced=1, thừa track), DL-3; DL-4, DL-5, VO-1 không PASS; không lời |
| `tests/module/project/test_delivery_outputs.py` | Tên `.mkv` từng lệnh; preview, draft, sample đúng cờ; không lời 0 track và SRT cũ bị xóa; Long sạch ở frame và storyboard, nhãn nguồn và ngày còn; cảnh tắt in vẫn đủ cue; mọi cue ngoài đoạn |
| `tests/module/project/test_audio_only_and_cross_scene_music.py` | Chỉ có `.mp4`; thiếu hồ sơ; đổi mốc; đổi `speech`; đổi kiểu cảnh; Short đổi chữ (từ chối, tệp không đổi); Long đổi chữ (đạt) |
| `tests/module/project/test_manifest.py` | `output.container`, `output.subtitle`; manifest cũ |
| `tests/integration/test_mkv_delivery.py` | ffmpeg thật: hai probe, hai cờ, dấu tiếng Việt, 60 fps đúng độ dài, `color_space` bt709 và `color_range` tv, remux giữ cue cuối, clip cảnh từ 0 |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** test cũ gãy vì `.mp4`, `+faststart`, phụ đề trên khung Long, hay chữ ký đổi ở §4.2 (gồm `tests/fakes/doubles.py`, `_FakeRemuxer`, `tests/fixtures/epic016d_baseline.json`: bỏ `SubtitleLayer` của dự án ngang) thì sửa theo D-186 và liệt kê trong Notes. Bản chép Long bị lint chặn thì chỉ chỉnh `scenes.json` của bản chép.
- **Stop conditions:** độ dài MKV lệch quá một khung ở hồ sơ đang dùng; ffmpeg của CI không nhận `-default_mode`; trình phát hiện track Short dù default=0; cần sửa golden; tệp ngoài phạm vi phải đổi.

## 5. Output

| File or place | Change |
| :--- | :--- |
| `tools/vidkit/` | Mã, test, tài liệu theo §4.2 |
| `.github/scripts/check_docs.py`, `.agents/skills/publish-video/scripts/prepublish.py`, `.agents/templates/publish-pack.md` | Nhận `.mkv` |

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python tools/vidkit/run_tests.py` | Xanh bốn tầng, gồm `test_mkv_delivery`; máy thiếu libraqm đặt `VIDKIT_SKIP_REGRESSION=1` và ghi rõ golden chưa kiểm | 2026-11-30, Windows, sau khi sửa theo rà mã: unit 334, module 750, integration 59 OK; regression 46 test, 16 lỗi giống hệt bản trước thay đổi (`e4b9ef94`, `raqm=False`); golden chưa kiểm | Pass, trừ golden |
| 2 | `python tools/vidkit/run_tests.py` trên máy có libraqm hoặc CI, không bỏ tầng regression | `test_delivery_outputs` xanh, golden không đổi | 2026-11-30: `test_delivery_outputs` xanh trong tầng module; regression chưa chạy | Not done |
| 3 | `PYTHONPATH=tools/vidkit python -m vidkit video-make <P> --quality sample --repo <bản chép> --json` cho Short và Long | `rows` có DL-1 đến DL-5, VO-1 đúng bảng D-186; manifest có `output.subtitle` | 2026-11-30, bản chép ở `build/task021/` (không vào Git): cả Short và Long có DL-1 đến DL-3 PASS, DL-4, DL-5, VO-1 REVIEW; manifest có `output.container` và `output.subtitle` | Pass |
| 4 | `python .github/scripts/check_docs.py --full`; tạo tạm `final/x.mkv` trong một thư mục video của ngách đang De-risk, có `Pilot-Brief.md` hoặc `01_EDITORIAL_DIRECTION.md`, không thuộc `FINAL_IN_REPO_ALLOWED`, rồi chạy lại, sau đó xóa; `python .agents/skills/review-video/scripts/probe.py <P>/build/<mkv>`; chép mkv vào `<thư mục video của bản chép>/final/` rồi `python .agents/skills/publish-video/scripts/prepublish.py <thư mục đó>` (không `--cut`) | Lần đầu 0 lỗi mới; lần hai có lỗi 7e; `TE-7`, `TE-9` không FLAG; PP-1 nêu đúng tệp `.mkv` | 2026-11-30: `check_docs.py --full` OK 1249 tệp; `final/x.mkv` tạm ở `crowned-buddha-altarpiece-2026` bị 7e chặn rồi đã xóa; `probe.py` trên hai bản mẫu: TE-7 PASS, TE-9 INFO; `prepublish.py` không `--cut`: PP-1 nêu đúng `.mkv` | Pass |
| 5 | `ffprobe -v error -show_streams -of json <P>/build/<mkv>`; owner mở hai tệp, ghi trình phát, phiên bản, tắt và bật track | Cờ đúng; quan sát của owner có ngày | 2026-11-30: `ffprobe`: Short phụ đề default=0, Long default=1, forced=0, `eng`; xem một khung: Short có chữ in, Long không. Owner chưa mở bằng trình phát | Not done |

- **Independent review:** Pending fresh reviewer context (D-070): lần 1 (2026-11-30) không đạt, đã sửa, bản sửa chưa được rà lại.

## Notes
2026-11-30, khác so với §4.2 (cần người rà xét):

| Điểm | Thực tế | Lý do |
| :--- | :--- | :--- |
| Mã yêu cầu | `VK-103`, `VK-104`, `VK-105` | `VK-102` đã được EPIC-033 dùng (bước 1 cho phép lấy số kế) |
| Tệp mới ngoài kế hoạch | `project/contracts/delivery_files.py`, `impl/build_delivery_files.py`, `media/impl/subtitle_args.py` | Gom việc tệp giao để giữ giới hạn 40 dòng mỗi hàm; encoder và remuxer dùng chung cờ |
| `command_wiring.py` | Chỉ `review_command` truyền bộ giải; `build_command`, `reviewer` dùng mặc định bản thật | Mặc định tương đương |
| Test cũ đã sửa theo §4.3 | Test lệnh encoder, remux, audio-only, draft, motion, render profile, video-make và pipeline, fx demos, JSON, banner, `video-scene`, build clip, dự án mẫu; `epic016d_baseline.json` bỏ lớp phụ đề của `VP-010_en` | Đuôi `.mkv`, chữ ký, Long không in chữ |
| Chưa kiểm | `test_epic016d_baseline` bỏ qua dự án thiếu giọng ở máy này, gồm `VP-010_en` | Tệp giọng không có trong bản chép |
| Dự án mẫu | Phải tạo thư mục `sounds` trước khi dựng; bản Long bỏ `info-card`, `two-layer-card`, `timeline` trong bản chép vì lint chồng chữ | §4.3 |
| Ngoài phạm vi, chưa làm | Thuật ngữ mới (kế hoạch giao, SRT giao, hồ sơ giao) chưa vào [Vocabulary](../../Docs/VOCABULARY/README.md) | §1.4 không gồm tệp đó |

## Rà mã lần 1 (2026-11-30, ngữ cảnh rà mới, chỉ đọc, commit `0d1e4d90`): không đạt

| Phát hiện | Xử lý |
| :--- | :--- |
| Chặn: một test hồi quy không phải golden bị hỏng vì `DL-1`, bị che do bỏ cả tầng regression | Đã sửa test; đã chạy cả tầng regression |
| Lớn: ghi SRT thất bại sau khi dựng để lại hồ sơ cũ, `--audio-only` nhận chữ in cũ | Hồ sơ bị xóa trước khi video bị ghi đè; có test hồi quy |
| Lớn: tiếng mới thành công rồi bước rà lỗi để lại manifest cũ | Manifest bị xóa ngay khi video đổi (chặt hơn bước 16) |
| Lớn: bốn đột biến mã sống sót qua test | Thêm test ở mức lệnh; năm đột biến thử lại đều bị bắt |
| Nhỏ: hàng DL ghi hai lần; đổi khung hình vẫn được nhận; thiếu SRT giao thì `video-review --project` dừng; hợp đồng `DeliveryFiles` thiếu thuộc tính; chữ cũ trong tài liệu vidkit | Đã sửa; thiếu SRT thì `DL-3` là `REVIEW` |

Còn mở, chưa sửa:

| Điểm | Vì sao |
| :--- | :--- |
| `video-review` trên `.mp4` cũ không `--project` cho `DL-1` `FLAG`, thoát 1 | Đúng chữ D-186; đổi là sửa thiết kế, owner quyết |
| Đổi phông hay màu của gói ngách không bị `--audio-only` phát hiện | Dấu vân tay D-186 không gồm chúng |
| Chữ `.mp4` ở `Docs/Documentary-System/README.md`, `TRACKING.template.md`, `.agents/templates/workflow.md`, `.agents/rules/vidkit-code-rules.md`; thuật ngữ mới chưa vào Vocabulary | Ngoài phạm vi §1.4 |
| `TE-4` của `probe.py` FLAG bản mẫu trên ffmpeg 9.0.2 (primaries, transfer không đọc được) | Người rà thấy ở cả MP4 và MKV; không do thay đổi này |

Người rà chưa kiểm: golden, CI Linux và ffmpeg cũ, trình phát thật, mã hóa phần cứng.

## Resume
Kết quả đã kiểm: bước 1 đến 21 đã làm, rà mã lần 1 không đạt và đã sửa; §6 hàng 1, 3, 4 đạt (golden chưa kiểm); mã gốc `0d1e4d90` đã lên `main` cùng lần push `7ca2cb14` của một phiên khác (2026-11-30, trước khi rà, còn test hồi quy hỏng); bản sửa `91686a20` đã lên `main` (owner bảo push, 2026-11-30); kết quả CI chưa đọc được. Còn thiếu: rà lại bản sửa (D-070), tiêu chí 2 (golden trên máy có libraqm hoặc CI), tiêu chí 5 (owner mở hai `.mkv` trong `build/task021/`). Vướng: chờ owner. Việc kế tiếp: đọc kết quả CI của `main` (golden), rà lại bản sửa khi owner đồng ý.
