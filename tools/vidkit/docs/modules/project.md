# vidkit — Thiết kế mô-đun `project`

**Trạng thái:** v0.2 (tài liệu sống theo D-075), viết cùng mã ở EPIC-009U; một lượt rà soát cùng loại mô hình (D-070). **Thuật ngữ:** [Vocabulary §4](../../../../Docs/VOCABULARY/README.md#4-thuật-ngữ-bộ-công-cụ-dựng-video-vidkit). **Kiến trúc:** [SAD](../SAD.md) §4. **Quy tắc mã:** `.agents/rules/vidkit-code-rules.md`.

## At a glance
- **Việc của mô-đun:** gốc ghép nối (composition root): chỉ `project` nhập các bộ cài đặt cụ thể và nối chúng. Đọc dự án video (`project.json`), kiểm đầu vào và sổ tài sản (VK-20), dựng cảnh từ dữ liệu (`scenes.json`), và các lệnh: `video-new`, `video-check`, `video-frame`, `video-subtitles`, `video-retime`, `video-build`, `video-review`, **`video-make`** (cả quy trình một lệnh), **`video-bench`** (đo tốc độ chuẩn hóa, VK-79) và `fx-demos`. **Manifest bản dựng giản đồ 1** (VK-31).
- **Không làm:** quy tắc riêng của kênh (ngưỡng lint, hồ sơ rà soát, vùng an toàn): vào gói ngách (EPIC-009V, D-077); logic dựng hình, âm thanh hay đo: ở các mô-đun khác.
- **Phụ thuộc:** mọi mô-đun khác (là gốc ghép nối).
- **Yêu cầu phục vụ:** VK-20, VK-30, VK-31, VK-34, VK-42, VK-44, VK-52; D-056, D-076, D-080, D-081.
- **Giới hạn:** manifest khóa cả tệp kịch bản (D-056 chỉ khóa phần lời đọc), nên sửa mục nhật ký của kịch bản cũng làm manifest cũ; `video-make` chạy năm bước một lệnh nhưng mỗi bước vẫn là lệnh riêng gọi lại được; manifest khóa theo mã băm đầu vào, không khóa mã nguồn của công cụ (chưa ghi phiên bản `vidkit`); manifest của kit nằm cạnh `project.json` (trong Git) và chưa thay manifest cũ của quy trình `build.py` mà guard `check_docs.py` đọc; chưa có bộ nhớ đệm (VK-33) và chưa xuất dòng thời gian cho người dựng thuê ngoài (VK-35), cả hai chỉ làm khi có lý do đo được; giá trị của kênh (`STILL_SECONDS`, `LUMA_FLOOR`, `ReviewProfile`, `NicheProfile("...", "BeVietnamPro")`) còn là hằng của lệnh cho tới EPIC-009V.
- **Xong khi:** một lệnh dựng được video 07 từ dự án `VP-001` và ghi manifest đúng giản đồ; manifest viết trên Windows đọc được trên Linux; đổi giọng, phụ đề hay kịch bản thì `video-check` báo cũ (đã có).
- **Chờ:** rà soát độc lập của nhóm U; owner xem ở EPIC-009L.
- **Tiếp theo:** gói ngách (EPIC-009V), chuyển guard sang đọc manifest của kit khi owner muốn bỏ `build.py`.

## 1. Trách nhiệm và ranh giới
| Thuộc `project` | Không thuộc `project`, nhận bởi |
| :--- | :--- |
| Đọc `project.json`, đường dẫn viết bằng `/` và `repo:` | Quy tắc đặt tên và đánh số dự án (D-080): tài liệu, `video-check` kiểm |
| Nối bộ cài đặt cụ thể (`FfmpegMeter`, `FfmpegSoundMixer`, `ImageStore`...) vào các cổng | Định nghĩa cổng: mô-đun cần cổng đó |
| Quy trình `video-make` và manifest | Việc đo, dựng, trộn: các mô-đun làm việc đó |

## 2. Sơ đồ
```mermaid
flowchart TD
  P["project.json + timeline.json"] --> C["1. video-check: đầu vào, sổ tài sản"]
  C --> S["2. phụ đề: bước dựng tự viết từ chữ của các câu thoại"]
  S --> B["3. video-build: dựng cảnh, lint, trộn tiếng, dựng khung, kiểm tệp"]
  B --> R["4. video-review: bảng kiểm, tờ ghép"]
  R --> M["5. build-manifest.json: mã băm đầu vào, số đo đầu ra"]
  M -.->|đổi giọng, phụ đề, kịch bản| X["video-check báo MANIFEST-STALE"]
```

```mermaid
classDiagram
  class BuildManifest { <<abstract>> write(project, video, facts, levels, rows) check(project) }
  class ProjectChecker { <<abstract>> check(project) }
  class ProjectLoader { <<abstract>> load find }
  class VideoBuilder { <<abstract>> build(project) }
  BuildManifest <|-- JsonBuildManifest
  ProjectChecker <|-- FileProjectChecker
  ProjectLoader <|-- JsonProjectLoader
  VideoBuilder <|-- TimelineVideoBuilder
  JsonBuildManifest o-- Clock
  TimelineVideoBuilder o-- LevelMeter
```

## 3. Hợp đồng công khai (phần mới ở EPIC-009U)
| Tên | Ký hiệu | Hợp đồng | Lỗi |
| :--- | :--- | :--- | :--- |
| `BuildManifest` (cổng) | `write`, `check` | `write` ghi `build-manifest.json` cạnh `project.json`; `check` báo bản dựng cũ so với đầu vào, giản đồ lạ hay tệp hỏng; không có manifest thì không có phát hiện | `Finding` (`MANIFEST-STALE`, `MANIFEST-SCHEMA`, `MANIFEST-INVALID`) |
| `JsonBuildManifest(repo_root, clock)` | | giản đồ 1: dự án, thời gian, đầu vào (`script`, `voice`, `subtitles`, `scenes`, `project`) mỗi cái một đường dẫn từ gốc repo viết bằng `/` và 12 ký tự băm SHA-256; đầu ra (tên tệp, `kept_in_repo` sai, cỡ, độ dài, LUFS, đỉnh, băm); `sampler` (tên lớp bộ lấy mẫu đã dùng, EPIC-016I); số `FLAG` và `REVIEW`. Tệp văn bản băm sau khi đổi `\\r\\n` thành `\\n` nên checkout Windows không làm manifest cũ giả. So mã băm, không so giờ: đúng trên mọi máy. Đường dẫn có `\\` đọc như `/` | |
| `TimelineVideoBuilder(..., meter)` (từ EPIC-041G là bộ dựng duy nhất; bộ dựng `scenes.json` cũ chỉ còn trong `tests/fakes/scene_file_builder.py`) | `build(project)` | thêm: `voice_mean_db` bỏ trống thì đo tệp giọng; `sound_levels` chỉ ghi độ lệch thì đo tệp tiếng động; bảng đầy đủ không cần máy đo | `VidkitError` nêu tệp và cảnh khi cần đo mà không có máy đo |
| Lệnh `video-make` | `run_video_make(args, workers)` | năm bước, dừng ở bước đầu tiên hỏng; thoát 1 khi bước hỏng hay có hàng kiểm `FLAG` | |
| `NextStepAdvisor` (cổng), `FileNextStepAdvisor(checker, manifests, reader)`, `NextStep` | `advise(project)`: giai đoạn đầu tiên chưa xong và việc kế tiếp (lệnh `video-next`, VK-55); không sửa tệp | `VidkitError` khi kịch bản không đọc được được báo thành bước, không ném |
| `add_encoder_argument(parser)`, `make_encoder(args, profile, chooser)` | | thêm tuỳ chọn `--encoder` (`auto`, `cpu`, `nvenc`, `amf`, `qsv`) cho các lệnh dựng (`video-build`, `video-make`, `video-scene`); `make_encoder` chuyển qua `EncoderChooser` để chọn bộ mã hóa phần cứng hoặc lùi về CPU (EPIC-014D, D-116) | |
| `add_acceleration_argument(parser)`, `make_sampler(accel, quality)`, `make_blender(accel)` | | thêm tuỳ chọn `--accel` (`auto`, `fast`, `pillow`) cho các lệnh dựng (`video-build`, `video-make`, `video-scene`); `--quality final` luôn dùng bộ lấy mẫu chuẩn `CvCubicSampler` (`cv2.INTER_CUBIC`, D-146) và ném `VidkitError` nếu thiếu `cv2`; bản nháp (`sample`) chọn `CvCubicSampler` hoặc `PaddedLanczosSampler` (EPIC-014E, EPIC-016I, D-116, D-146) | |
| `workers_for(cores, requested=None)` | | tính số worker mặc định hợp lý theo nhân vật lý và chừa luồng cho bộ mã hóa: `cores - 1` khi `cores <= 4`, `cores // 2` khi nhiều luồng SMT; `--workers` ghi đè (EPIC-014C, D-116) | |
| Lệnh `video-check` | | thêm kiểm manifest | |
| Sổ tài sản (VK-20) | | kịch bản và sổ nằm trong thư mục dự án `produce/VP-nnn/` được phép: tệp trong sổ viết theo vị trí của kịch bản (ví dụ `../../images/…`) và phải nằm trong thư mục video hai cấp trên thư mục dự án; test `test_vk_20_the_script_may_live_in_the_project_folder_with_its_register` | |
| Lệnh `video-bench` (VK-79) | `run_video_bench(args, workers)` | đo tốc độ chuẩn hóa lặp lại được: vẽ khung trên 1 tiến trình, phân rã theo lớp hiệu ứng, chuyển đổi byte RGB, và co giãn đa tiến trình (lệnh tắt: `bench`) | |
| `CommandFactory` (cổng), `CommandWiring` | `build_command()`, `make_command()`, ... | Gốc ghép nối duy nhất khởi tạo adapter một lần và tiêm vào các đối tượng lệnh OOP (EPIC-016C) | |
| 14 Lệnh OOP (`BuildCommand`, `MakeCommand`...) | `run(options)`: `int` | Các lớp lệnh nhận cộng sự qua `__init__` và tham số qua frozen dataclass `*Options` (EPIC-016C) | |
| `VideoReviewer` (cổng), `StandardVideoReviewer` | `review(project, profile)` | Tách logic rà soát khỏi CLI, trả về `ReviewResult(exit_code, findings, has_flags)` (EPIC-016C) | |
| `find_repo_root(path: Path)` | `repo_root.py` | Hàm công khai tìm gốc kho lưu trữ, thay thế các hàm riêng `_repo_root` nhập chéo tệp (EPIC-016C) | |
| `available_cores()`, `renderer()`, `workers_for()` | `runtime.py` | Tiện ích runtime tách khỏi CLI, giải quyết phụ thuộc vòng (EPIC-016C) | |
| `JsonReporter`, `add_json_argument`, `make_reporter`, `run_with_json` | `json_reporter.py`, `output_mode.py` | Thu thập `messages`, `findings`, `rows`, `outputs`, `error` và chuyển hướng fd 1 sang stderr để in đúng một đối tượng JSON (`vidkit: 1`, D-179, VK-100) | |
| `SilentAudioPlanner`, `script_readers`, `compose_video(subtitles=, audio_planner=)` | `silent_audio_planner.py`, `video_build_cli.py` | Lên lịch âm thanh im lặng và tiêm `SubtitleReader`/`AudioPlanner` cho dựng storyboard không cần giọng (D-180, VK-101) | |
| `SceneReader` (cổng), `SceneFileReader` | `read(path, lang, reporter)` | Đọc và kiểm tra giản đồ `scenes.json` một lượt (single-pass), báo mọi lỗi cùng lúc (VK-42), cảnh báo khóa gõ sai với gợi ý `difflib`, phiên bản giản đồ tùy chọn mặc định 1 (EPIC-016D, CR-5) | `VidkitError` gom mọi lỗi kèm tệp, cảnh, khóa và cách sửa |
| `SceneGraphBuilder` (cổng), `ProjectSceneBuilder` | `build_scene(spec, project, spans, resolver, cues, origins=None, picture_sizes=None)` (ghi `id(lớp) -> LayerOrigin` cho lớp sinh từ tệp cảnh: lớp `/layers/<j>`, tiêu đề `/title`, dòng nguồn của cảnh `/source`; cảnh dùng `$lang` cho cả cảnh hay `layers` chỉ tới cảnh) | Dựng cây cảnh hình học `SequentialScene`, camera, chuyển cảnh và các lớp hiệu ứng. Timeline truyền kích thước đã đo để tạo tham chiếu tệp cho các lớp (EPIC-016D, VK-168) | `VidkitError` |
| `AudioPlanner` (cổng), `ProjectAudioPlanner` | `plan_sounds(spec, project, spans, resolver, file)`, `plan_loudness(spec)` | Lập danh sách `SoundCue` (giọng, nhạc nền, nhạc cảnh, SFX) và tính loudness; hỗ trợ `until` theo cảnh (`{"scene": "SC-n", "at": ...}`) và `continue: true` không reset đầu track (`VK-86`, D-154) | `VidkitError` |
| `MediaRemuxer` (cổng ở `media`), `FfmpegRemuxer` | `remux_audio(video_in, audio_in, video_out, seconds, subtitle=None)` | Giữ luồng hình `-c:v copy` của `.mkv` đã có khi chạy `--audio-only`, thay tiếng và track (`VK-85`, `VK-104`) | `VidkitError` khi thiếu `.mkv`, thiếu hay lệch hồ sơ giao, lệch thời lượng |
| `RunEstimator` (cổng), `StandardRunEstimator`; `RunHistory` (cổng), `JsonlRunHistory`; `RunEstimate` | `estimate(built, quality, encoder, workers, history)` trả `RunEstimate` `{seconds, method, parts}`: `history` nhân từng pha của lần dựng gần nhất cùng `quality`, `encoder`, cỡ khung với tỉ lệ số khung (`render and encode` thêm tỉ lệ số tiến trình); không có lần dựng khớp thì `method` là `none`, `seconds` là `None` (D-195; thời gian còn lại do `FrameSceneRenderer` in trong lúc vẽ). `JsonlRunHistory(<output>/run-times.jsonl)`: `latest`, `append`. `video-build` chọn bộ mã hóa thật (`choose_codec`) trước khi ước lượng, ghi khóa `estimate` qua `Reporter.record_data`, thêm một dòng sổ sau khi dựng; `--estimate-only` thoát trước pha trộn âm (VK-112) | Không vẽ khung nào để ước lượng (D-195: ba cách lấy mẫu đều lệch đến vài lần, TASK-024) |
| `video_sound_cli.py`, `scene_sound_report.py`, `SceneSound`, `SoundOptions` | `video-sound`: dựng cảnh (không vẽ), `classify` cue theo tệp, trộn ba lần qua `SoundMixer` (đủ có `built.loudness`, giọng và nhạc `loudness=None`) vào `<output>/sound/`, `measure_scenes` đo từng cảnh qua `MediaMeter.levels_between`, `mean_between` và `silence`, `sound_findings` ra `SOUND-UNDER`, `SOUND-SILENCE`; ghi khóa `sound` qua `Reporter.record_data` (VK-110) | `VidkitError` khi một cue không phải giọng, nhạc hay tiếng động của tệp cảnh |
| `EnvironmentProbe` (cổng), `SystemEnvironmentProbe`; `ToolRunner` (cổng), `SubprocessToolRunner`; `video_doctor_cli.py` | `rows(project=None)` trả `ENV-1`...`ENV-12` (`ENV-12`: phông của gói, chỉ với dự án) và `motion_ready()`; công cụ ngoài chạy qua `ToolRunner`, `PIL.features`, hàm đọc mô-đun và bộ chọn mã hóa đều tiêm được nên test thay bằng giả; `StandardCheckCommand` đọc `motions` từ tệp cảnh (JSON, không dựng) và gọi `motion_ready()` để báo `CHECK-MOTION-DEPS` (VK-111) | `VidkitError` khi không đọc được dự án; hàng `FLAG` không phải lỗi mà là kết quả |
| `frame_inspector.frame_info`, `LayerOrigin`, `LayerInfo`, `FrameInfo` (`models/frame_info.py`) | `video-frame --info`: `FrameInfo` mỗi giây từ `BuiltVideo.origins`, `qa.items` và `qa.ink_rects` (VK-107); `SceneSpec.origin` (tệp tuyệt đối, pointer, cờ `$lang`; không tính vào so sánh) do `SceneFileReader` điền từ `resolve_includes`; `ProjectVideoBuilder` đổi tệp sang dạng tính từ thư mục dự án (`relative_origins`) | `ValueError` không; lỗi cờ là `VidkitError` có `fix` |
| Mô hình tệp cảnh (`SceneFileSpec`, `SceneSpec`...) | `models/scene_model.py` | Các kiểu giá trị bất biến đại diện cho toàn bộ tệp cảnh, thay thế 136 chỗ đọc `dict` thô; 17 họ hiệu ứng có lớp tùy chọn có kiểu (`PushLayerSpec`, `PanLayerSpec`...) và giá trị mặc định tập trung (EPIC-016D, CR-5) | |

## 4. Phụ thuộc
Tất cả mô-đun qua gói gốc. Không mô-đun nào nhập `project` (kiểm tự động).

## 5. Hành vi chính
1. **Khóa theo đầu vào, không theo video.** Video không nằm trong Git (D-056) và hai máy dựng ra hai tệp khác byte (phiên bản ffmpeg khác nhau), nên manifest ghi mã băm của đầu vào và số đo của đầu ra; mã băm của video chỉ để nhận biết bản đã kiểm.
2. **Một lệnh, nhiều bước tách được.** `video-make` gọi đúng các hàm của `video-check`, `video-build` và `video-review`, nên mỗi bước chạy riêng được và có test riêng.
3. **Đo thay bảng tay.** Mức giọng và tiếng động có thể bỏ khỏi `scenes.json`: cổng `LevelMeter` đo.

## 6. Lỗi
Lỗi là `VidkitError` hay con của nó, nêu tệp, cảnh, giây và cách sửa; lệnh in `ERROR: ...` ra stderr và thoát 1.

## 7. Kế hoạch test
| Tầng | Ca |
| :--- | :--- |
| Đơn vị | (các phần thuần ở `core`, `scene`, `audio`) |
| Mô-đun | manifest: nội dung, mã băm đổi thì cũ (từng đầu vào), đầu dòng Windows, đường dẫn có `\\`, giản đồ lạ, tệp hỏng; `video-check` báo manifest cũ; trình dựng đo mức khi bỏ trống, lỗi khi thiếu máy đo; lỗi `scenes.json`; lệnh giọng |
| Tích hợp | `video-build --lint-only` và `video-frame` trên `VP-001`; id dự án duy nhất; chạy tay `video-make` trên `VP-001` (5 phút, ghi ở EPIC-009U, Notes); `TestAllProjectsCompose` dựng cảnh và lint mọi dự án `produce/VP-*` trong repo (EPIC-016B) |
| Hồi quy | (các lỗi cũ của video 07 ở `tests/regression`) |

## 8. Phủ yêu cầu
| Yêu cầu | Ca |
| :--- | :--- |
| VK-20 | `video-check` và sổ tài sản (EPIC-009Q) |
| VK-30 | `TestProjectVideoBuilder`, `TestMeasuredLevels`, tích hợp trên `VP-001` |
| VK-55 | `TestVideoNext` |
| VK-57 | `TestMusicBed` |
| VK-56 | `TestCardStyles` (module `fx`) |
| VK-58 | `TestLayerTuningKeys` |
| VK-59 | `TestVideoScene`, `TestTrackCutter` (module); `TestSceneSlice` (unit, `scene`); `TestVideoSceneCommand` (tích hợp trên `VP-001`) |
| VK-60 | `TestDetailGrid` (module `fx`); `TestLayerTuningKeys` (khóa của `detail-grid` trong `scenes.json`); ảnh vàng ``detail-grid`.png` |
| VK-61 | `TestCaptionsAndPauses` (unit, `audio`); `TestPausesInsideSentences` (module, `audio`); `test_regression_a_caption_does_not_show_during_the_pause_before_its_words` |
| VK-62 | `test_regression_camera_keys_that_come_out_of_time_order_are_an_error_not_a_back_and_forth` |
| VK-63 | `TestFootageFactory`, `TestFootageInTheBuild` (module `project`: khóa của `footage-clip`, `clips` của `scenes.json`, lỗi span dài hơn clip, thiếu clip, thiếu tệp); `FootageFactory` trong `layer_factories.py`; `SceneScope` có `clips`, `footage`, `fps`; thư mục đệm `build/footage/` của dự án |
| VK-66 | `TestTrackFactory` (module `project`: khóa của mục `moving-tracks` và của từng đường, mốc `say`, `snap` đặt điểm lên nét đứt, thiếu khóa nêu cảnh, `snap` không có ảnh, đã đăng ký); `TrackFactory` trong `layer_factories.py` |
| VK-64 | `TestSceneMusicAndLoopedEffects` (module `project`: nhạc từng cảnh, `from`, `until`, `fade`, lỗi, tiếng động nối vòng); `TestTimedCues` (unit `media`); `TestTimedCueMix` (tích hợp, ffmpeg thật); `_scene_music`, `_sfx_cue` trong `project_video_builder.py`; `VideoProject.music_dir` |
| VK-65 | `TestPauseMarkReader`, `TestCuePacing` (unit `audio`); `TestVideoPacing` (module `project`: dấu và khoảng hở của phụ đề, báo cáo in); `test_a_pack_may_set_the_pacing_rules_and_the_defaults_hold_without_them`; lệnh `video-pacing` ở `video_pacing_cli.py`; `NichePack.pacing` |
| VK-53 | `TestScaffolder`, `TestVideoNewCommand` |
| VK-31 | `TestBuildManifest`, `TestManifestEdges`, `TestVideoCheckManifest` (manifest); `TestVideoMake` (thứ tự các bước, dừng ở bước hỏng, hàng `FLAG`, phụ đề được manifest bảo chứng không làm lại; dựng và đo được thay bằng giả, bản chạy thật là lần chạy tay trên `VP-001`) |
| VK-52 | tích hợp: dự án video 07 đủ, id duy nhất và có trong mục lục |
| VK-91, VK-92 | `resolve_project_motions`, `serialize_pack_tokens`, `LazyMotionFootageClip`, `video-frame` `still_only` | `TestMotionBridgeInProjectBuild` (`test_motion_bridge.py`), `test_remotion_historical_map.py` |

## 9. Chuyển từ mã hiện nay
| Mã cũ | Nay | Ghi chú |
| :--- | :--- | :--- |
| `build.py` (sáu bước, D-056) | `video-make` | năm lệnh con; lint và dựng là một lệnh |
| manifest của `build.py` (`build-manifest.json` ở thư mục video) | `JsonBuildManifest` (cạnh `project.json`) | hai manifest cùng tồn tại tới khi owner chuyển guard |
| `prepublish.py`, guard 7d, 7e | chưa chuyển | guard vẫn đọc manifest cũ |

## 10. Điều còn mở
| Câu hỏi | Quyết ở | Ghi chú |
| :--- | :--- | :--- |
| Guard `check_docs.py` đọc manifest của kit | owner | khi bỏ `build.py` |
| Ghi phiên bản `vidkit` và commit vào manifest | khi cần | để biết bản dựng từ mã nào |
| Bộ nhớ đệm theo cảnh (VK-33), xuất dòng thời gian (VK-35) | khi đo thấy cần | mốc S |

## 11. Nhật ký rà soát độc lập
| Ngày | Người rà soát | Phát hiện | Kết luận |
| :--- | :--- | :--- | :--- |
| 2026-11-12 | Agent mới, cùng loại mô hình, ngữ cảnh riêng; 11 đột biến (10 bị bắt) | Không chặn; 4 cần sửa, 8 nhỏ; đã sửa: thiếu test cho `video-make`, manifest sai hình dạng làm `check` đổ, phụ đề đã duyệt có thể bị làm lại sau checkout mới, mã băm đầu ra chưa có test, đầu vào thiếu hay ngoài repo, manifest cũ còn lại khi dựng lại hỏng, `FLAG` thành cảnh báo | Một lượt, cùng loại mô hình |
| 2026-11-13 | Agent mới, cùng loại mô hình, ngữ cảnh riêng (D-082); nhóm V, W của mốc 5; 12 đột biến (6 bị bắt, 6 không) | Không chặn; yếu ở VK-57 (bản kê và kiểm tệp nhạc không test), VK-55 ("không sửa tệp" chỉ là lời), VK-59 (đoạn tiếng) | Đã sửa VK-57 và VK-59; VK-55 để mở (nhỏ); xem EPIC-009W, Notes |

## 12. Hồ sơ dựng, pha chuyển động và `video-cutout` (VK-93 đến VK-96, [D-176](../../../../Docs/Decisions/D-176_vidkit-preview-motion-phase-and-gl.md))
- `models/render_profile.py`: `RenderProfile`, `MotionSettings`; `impl/render_adapters.py`: `render_profile`, `scaled_project`, `encode_profile`, `resolve_gl`.
- `contracts/motion_preparer.py`: `MotionPreparer.prepare(built, max_bytes, windows)`; cài đặt `SequentialMotionPreparer` đọc `Layer.footage_clips()` và gọi `FootageClip.prepare()`.
- `video-build`: lint, trộn âm, pha chuyển động, dựng khung; chỉ bản đầy đủ `sample`/`final` truyền trần đệm cho `prepare`. `video-scene` chỉ chuẩn bị các cảnh được chọn và không dọn. `video-make` ở `preview` hoặc nháp không chạy bước phụ đề khi tệp đã có.
- Test thêm: `tests/module/project/test_motion_wiring.py`, `tests/integration/test_sample_project.py` (dựng `preview` thật, bản chính không đổi).
- `impl/video_cutout_cli.py`: `StandardCutoutCommand(ArtifactMatter, CutoutSheet, Reporter)`.

```mermaid
sequenceDiagram
    participant B as video-build
    participant P as MotionPreparer
    participant C as MotionCache
    participant R as render workers
    B->>B: build scenes and lint
    B->>P: prepare(built, max bytes)
    loop each footage clip, one at a time
        P->>C: resolve_sequence (through FootageClip.prepare)
    end
    P->>C: prune(max bytes, pinned folders)
    B->>R: draw frames from cached sequences
```

## 13. Giao MKV và phụ đề (VK-104, VK-105, [D-186](../../../../Docs/Decisions/D-186_vidkit-mkv-subtitle-delivery-design.md))

| Hợp đồng | Lớp cài | Việc |
| :--- | :--- | :--- |
| `DeliveryPolicy` | `CompositionDeliveryPolicy` | Suy `DeliveryPlan` và tên SRT giao từ dự án |
| `DeliveryRecord` | `JsonDeliveryRecord` | Dấu vân tay phần phụ đề của một bản dựng, `<name><suffix>.delivery.json` |
| `DeliveryFiles` | `BuildDeliveryFiles` | Một đối tượng cho một bản dựng: `prepare`, `check_audio_only`, `open`, `commit`, `discard`; SRT chỉ được đặt tên chính thức sau khi video xong; hồ sơ giao bị xóa trước khi video cũ bị ghi đè và ghi lại sau cùng |
| `ReviewTargetResolver` | `ProjectReviewTargetResolver` | `video-review --project`: tìm kế hoạch và SRT giao theo hậu tố tên tệp |

`ProjectSceneBuilder` tắt lớp phụ đề khi `plan.burned` là sai, nên `video-build`, `video-scene`, `video-frame`, `video-storyboard` và `bench` cho cùng khung hình; `subtitle_setup` đưa kiểu chữ từng cảnh vào dấu vân tay. Từ bản sửa 2026-12-17 (D-185 tu chỉnh), khi `plan.burned` là đúng (Short burn-in), `BuildDeliveryFiles.open()` và `VideoSceneCommand._track_of` vẫn xuất tệp rời `<name><suffix>_CC_youtube.srt` nhưng trả `None` để không nhúng track SubRip vào `.mkv` (tránh trình phát Windows Media Player tự bật thêm lớp phụ đề chồng lên chữ burn-in). Test: `tests/module/project/test_delivery_outputs.py`, `test_review_target.py`, `tests/integration/test_mkv_delivery.py`.

### Mốc lời không tìm thấy (VK-151)

Lỗi ở `span` nêu tệp gốc và JSON Pointer tới đầu mốc khi xác định được; cảnh sinh từ `shots`, template, selector ngôn ngữ hay mặc định FX dùng vị trí cảnh làm dự phòng. Các lệnh JSON truyền pointer này trong `error`.

### Đơn vị camera (VK-150)

`CameraSpec.units` mặc định `px` cho cảnh cũ; `ratio` đổi `x`, `y`, `w` từ tỉ lệ kích thước ảnh sau crop sang pixel trước khi lập crop camera. Tọa độ phải hữu hạn; bề rộng dương và tối đa bốn lần bề rộng ảnh, kể cả sau `through`. Test so khung trên dự án mẫu với pixel và tỉ lệ. Công cụ chuyển và lint vẫn chưa xong.

Camera `units: ratio` hiện dùng `smooth` hoặc `linear`; `curve` và `shots.picture.move` với ratio được từ chối cho đến khi kiểm soát được độ vượt biên khi nội suy và chuyển đơn vị.

## 14. Đường dựng từ `timeline.json` (VK-166 đến VK-169, [D-211](../../../../Docs/Decisions/D-211_vidkit-timeline-source-of-truth.md), EPIC-041C)
Thiết kế đầy đủ ở [timeline.md](timeline.md) §4.7; phần này ghi cách `project` nối và các lớp thêm.

| Lớp (`project/impl/`) | Cài | Việc |
| :--- | :--- | :--- |
| `TimelineVideoBuilder` | `VideoBuilder` | phân tích, biên dịch, ghép giọng, ghi phụ đề, đọc dữ liệu cảnh, dựng cảnh và âm thanh bằng `ProjectSceneBuilder`, `ProjectAudioPlanner` có sẵn |
| `StandardTimelineAnalyst` | `TimelineAnalyst` | đọc `timeline.json`, kiểm sổ tài sản, đo tệp âm thanh (`FfprobeAudioProbe`) và ảnh (`ImagePictureSizer`), giải giờ, kiểm `TL-nn`; trả lỗi thành danh sách (cho `video-timeline`) |
| `OriginResolver` → `RegisterOriginResolver` | `OriginResolver` | tìm `VA-nn`/`VF-nn` của một tấm `PL-*` từ hàng sổ tài sản rồi tên tệp (VK-178) |
| `TimelineViewBuilder` → `StandardTimelineViewBuilder` | `TimelineViewBuilder` | đổi `EditTimeline` + `placed` + kích thước ảnh sang `TimelineView` của `qa`: tấm, nguồn gốc, zoom, mất do cắt, lớp phủ, chỗ nối, nhạc (VK-178) |
| `TimelineLinter` → `StandardTimelineLinter` | `TimelineLinter` | chạy các luật `BP-08` mà gói ngách bật trên `BuiltVideo.plan` (kết quả `analyse` đã có, không phân tích lại); nhận vào `StandardBuildCommand` qua hàm tạo (`timeline_linter`); `timeline_rules(lint)` chọn luật theo khóa `lint.*` (VK-178) |
| `ZoneProvider` → `PackZoneProvider` | `ZoneProvider` | đọc `lint.safe_zone` (thiếu thì `lint.safe_area`) của gói ngách thành `(x, y, rộng, cao)` điểm ảnh của khung đang dựng, theo hướng khung (`portrait` khi cao hơn rộng); `StandardBuildCommand` gọi sau `scaled_project` rồi chuyển qua `_render_or_remux` tới `make_encoder(zones=...)`; thiếu khóa hoặc thiếu hướng là `VidkitError` có `fix` (VK-182) |
| `HashedVoiceJoiner` | `VoiceJoiner` | ghép các câu thoại thành `build/timeline_voice.wav`, lưu theo băm tệp, giây, mức |
| `SplitterCaptionPlanner` | `CaptionPlanner` | tách `text` từng câu thành phụ đề bằng bộ tách của kịch bản |
| `NumericMomentResolver`, `ClipMomentResolver` | `MomentResolver` | giờ là số hoặc `"end"`; giờ của lớp tính từ đầu clip (độ dời) |
| `SceneKeyCatalogue` | `KeyCatalogue` | khóa lạ của một lớp theo bảng khóa của `scenes.json` |
| `ImagePictureSizer` | `PictureSizer` | đọc kích thước nguồn rồi áp dụng đúng phép làm tròn theo crop của `ChartTone`; giữ kiểm tra cú pháp của `picture_tones` (VK-164) |
| `FilePicture` | `PictureReference` | đường dẫn, kích thước sau crop, tông và màu nền ghi đè nếu có; camera lấy kích thước trước khi giải mã; khóa đệm cảnh tính từ tệp và các tham số ảnh |
| `BoundedPictureCache` | `PictureCache` | mỗi tiến trình giữ tối đa 96 MiB pixel RGBA theo thứ tự dùng gần nhất, hoặc giữ riêng một ảnh đang dùng lớn hơn trần. Khi gửi cây cảnh sang worker, bộ đệm được tạo rỗng tại đích (VK-168) |
| `pack_tables.with_pack_tables` (hàm trợ giúp của `SceneFileReader`) | — | đặt `particle_presets`, `looks`, `easings`, `defaults` của `NichePack` vào khóa `pack` của dữ liệu timeline đã biên dịch, bản sao dạng JSON (VK-177) |

- `compose_video` chọn `timeline_builder(...)` khi `VideoProject.timeline` là đúng; mọi lệnh khác không đổi. `SceneSpec.join` và `SceneSpec.times` không phải khóa tệp; `ProjectSceneBuilder` lập chuyển cảnh từng cặp (cảnh không ghi `join` dùng `join` của tệp, rồi của gói) và dựng lớp có `times` bằng `ClipMomentResolver`.
- Với timeline hiện có, không cần đổi JSON, ảnh, phụ đề hay âm thanh. Worker tự giải mã ảnh mà lớp cần. Các `Picture` đã tạo trong bộ nhớ vẫn dùng đường vận chuyển hiện có. Mức 96 MiB chỉ tính kho ảnh giải mã của từng tiến trình. Sampler, lớp dựng, vùng đệm khung trả về và bộ mã hóa có bộ nhớ riêng.
- Tệp nguồn phải ổn định trong một lượt dựng. Kiểm lại phiên bản tệp khi giải mã hoặc tính khóa bộ đệm cảnh. Ảnh có header đọc được nhưng payload hỏng báo lỗi lúc giải mã lần đầu. Hiệu ứng cần pixel để xác định chuyển động (ví dụ dò đường trên ảnh) vẫn có thể giải mã lúc dựng cây cảnh.
- `test_timeline_picture_loading` đối chiếu khung tuần tự với khung từ worker dùng `spawn` khi camera di chuyển trên ảnh có alpha, tông và crop. Test cũng kiểm thay ảnh giữa lượt dựng, kích thước đã đo và sức chứa bộ đệm. `test_size_reads_dimensions_without_decoding_pixels` kiểm đường đọc kích thước riêng của `ImageStore`.
- Kiểm trên Windows với VP-905, timeline 1.005 clip. Lấy 144 khung 1920 × 1080 ở tám dải thời gian. Khung RGB của 1 và 4 tiến trình trùng từng byte. Đỉnh bộ nhớ riêng của nhóm tiến trình lấy mẫu mỗi 50 ms lần lượt là 465 MiB và 2.329 MiB. Phép đo chỉ gồm chuẩn bị cảnh và dựng mẫu, không dùng để dự đoán đỉnh bộ nhớ khi mã hóa toàn phim.
- Rà soát độc lập bằng ngữ cảnh riêng cùng loại mô hình (D-070) phát hiện rủi ro khóa đệm khi nguồn bị thay, ảnh quá trần bị giải mã lặp và vùng che làm tròn thành rỗng. Đã xử lý và rà lại. Tờ khung 4 fps ở chỗ nối `SC-SC64-B03` → `SC-END-B01` cho thấy chuyển cảnh chuyển dần đúng, viền khung ra khỏi hình khi chồng mờ kết thúc, mặt và tiêu đề không bị cắt.
- `video-make` bỏ bước phụ đề (bản dựng tự sinh); `json_build_manifest.py` băm `timeline.json` và các tệp nó trỏ tới, không băm tệp trong `build/`; `FileProjectChecker` và `FileNextStepAdvisor` không đòi `script`, `voice`, `subtitles`.
- Mức SFX và nhạc: clip `sfx` và `bgm` được xếp vào cảnh chứa giây bắt đầu (`SfxSpec`, `SceneMusicSpec` với `until` `{"scene", "at"}`), rồi `ProjectAudioPlanner` đặt mức như hôm nay; cùng một hiệu ứng dùng hai mức là lỗi có `fix`.
- Khảo sát nhà máy lớp đọc giờ không qua `scope.at` (EPIC-041C): không còn chỗ nào đọc giờ cảnh thô. (Rà soát 2026-12-14 tìm ra một chỗ sót: `_key_motion` của `intent_wiring` đọc `keys[].t` thô; nay đi qua `scope.at`, test `test_regression_layer_keys_count_from_the_clip_start`.) Ba khóa giữ nguyên vì không phải giờ của cảnh: FX-17 `from` (giây của tệp nguồn), số trong `time_map` (giây từ đầu lớp) và các độ dài (`linger`, `tail`, `fade_out`, `write_on`, `grow`).
