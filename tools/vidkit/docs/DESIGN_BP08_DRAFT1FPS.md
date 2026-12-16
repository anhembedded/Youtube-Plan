# vidkit — Thiết kế lint `BP-08`, cờ `--draft-fps` và lớp vùng an toàn gỡ lỗi

**Trạng thái:** v0.3 (2026-12-16, sửa theo rà soát độc lập vòng 1 và vòng 2, nhật ký ở §10; [EPIC-051A](../../../Tasks/epics/EPIC-051_post-ep06-vidkit-automation-and-effort-reduction/completed/EPIC-051A_design-vidkit-bp08-draftfps-safezone.md)); đã qua hai vòng rà soát độc lập (D-070), vòng 2 *PASS WITH FIXES* đã sửa ở v0.3. **Thuật ngữ:** [Vocabulary §4](../../../Docs/VOCABULARY/README.md#4-thuật-ngữ-bộ-công-cụ-dựng-video-vidkit). **Kiến trúc:** [SAD](SAD.md) §4. **Quy tắc mã:** [vidkit-code-rules](../../../.agents/rules/vidkit-code-rules.md). **Hợp đồng chung:** [CONTRACTS](CONTRACTS.md). **Nguồn yêu cầu:** [D-234](../../../Docs/Decisions/D-234_thumbnail-cover-ai-prompt-standards-and-ep06-system-epic.md), chuẩn `BP-08` ở [Best-Practice-Visuals](../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Channel/Best-Practice-Visuals/README.md).

## At a glance
- **Vấn đề:** ba lỗi lặp lại của `EP-06` chỉ nằm trong chữ của `BP-08`: (1) một ảnh gốc `VA-nn` bị giữ quá lâu hoặc bị cắt hai lần, chữ dính ảnh chạy camera, chuyển động lặp một kiểu; (2) kiểm khung `1080p` phải chọn giữa `480p @ 10 fps` mờ và `1080p @ 30 fps` mất 15 đến 30 phút; (3) không có lớp vẽ vùng an toàn để soi mép chữ trên bản nháp.
- **Chọn:** `OPT-A` = một cổng mới `TimelineRule` ở `qa` chạy trên dữ liệu `timeline.json` đã giải, nối vào `video-build` ngay sau khi dựng cảnh, dùng **kết quả `analyse` đã có** (không gọi `analyse` lần hai); mọi luật mới mặc định ở mức `warning`; cờ `--draft-fps N` đổi `RenderProfile`; lớp vùng an toàn vẽ bằng bộ lọc `drawbox` của ffmpeg khi mã hóa, bật bằng `--safe-zone`. **`bed_below_db` và `bed_default_db` không đổi** (§3.3).
- **Giao cho:** [EPIC-051B](../../../Tasks/epics/EPIC-051_post-ep06-vidkit-automation-and-effort-reduction/completed/EPIC-051B_implement-vidkit-bp08-lint-rules.md) (`VK-178`), [EPIC-051C](../../../Tasks/epics/EPIC-051_post-ep06-vidkit-automation-and-effort-reduction/incomplete/EPIC-051C_implement-draft-fps-1-and-safezone-overlay.md) (`VK-179`, `VK-182`). **Mã yêu cầu:** `VK-180` và `VK-181` đã được [EPIC-050C](../../../Tasks/epics/EPIC-050_video-process-fewer-approvals/completed/EPIC-050C_output-file-lock-check.md) và [EPIC-050B](../../../Tasks/epics/EPIC-050_video-process-fewer-approvals/completed/EPIC-050B_voice-leading-artifact-trim.md) giữ (đã `Done` nhưng `SPEC.md` và mã trên `main` chưa có hàng/lớp tương ứng; việc đó để Owner xử lý, không thuộc epic này), nên vùng an toàn dùng `VK-182`.
- **Không làm:** thấy chữ đã nướng vào tệp `.mp4` camera dựng sẵn (`PL-407..411`: `vidkit` không đọc điểm ảnh của tấm có sẵn); đổi hợp đồng `timeline.json` hay `pack.json` đã khóa (chỉ thêm khóa tùy chọn, mặc định tắt); dựng lại tập đã phát hành.
- **Giới hạn đã biết:** quy tắc chỉ thấy cái `timeline.json`, sổ tài sản và gói ngách khai. Hai video `EP-06` dựng camera trong tấm `PL-*` có sẵn, nên các quy tắc camera (`LINT-DOUBLE-CROP`, `LINT-CAMERA-MIX`) chưa bắt được gì ở chúng (xem §6, bảng phủ).
- **Xong khi:** mỗi `VK-178`, `VK-179`, `VK-182` có test có tên ở đúng tầng; `video-build --lint-only` bắt được cả sáu lỗi mẫu tổng hợp và báo `0` lỗi giả trên `timeline.json` của `VP-041_en` và `VP-042_en`; `video-build --quality sample --draft-fps 1` dựng `VP-041_en` có pha vẽ khung và mã hóa nhanh hơn ít nhất `10` lần bản `30 fps` cùng cỡ khung trên `VP-041_en`; tổng thời gian cũng được đo, kèm sàn cố định của pha dựng cảnh (đo, không ước).
- **Chờ:** rà soát độc lập của thiết kế này (D-070); Owner duyệt khi `EPIC-051B/C` nâng `Ready`.

## 1. Bản đồ mã hiện có (đã đọc ngày 2026-12-16, nhánh `main`)

| Việc | Nơi mã nằm | Điều quan sát được |
| :--- | :--- | :--- |
| Quy tắc lint chạy trên một `Scene` của cả video | `qa/impl/rule_linter.py` (`RuleLinter.run`), danh sách luật ở `project/impl/video_build_cli.py` hàm `lint_rules` | Luật thấy `Layer` (giây, `kind`, `moving`, `bounds`); **không** thấy mã `PL-*`, `VA-*` hay `zoom` đã khai; lint chạy **sau** `compose_video`: `32,2 s` dựng cảnh rồi `0,06 s` lint (đo một lần trên `VP-041_en`, `--lint-only`, lúc bộ test chạy song song; chưa lặp lại) |
| Bộ giải timeline | `project/impl/timeline_video_builder.py` `build` dòng 44: `self._analyst.analyse(project)` trả `(spec, _, sizes, placed, issues)`; hàm này nằm **bên trong** `TimelineVideoBuilder.build`, tức bên trong `compose_video` | `spec` (`EditTimeline`) và `placed` (giây của từng clip) có sẵn **trước** khi dựng cảnh; mục `issues` đã dừng bản dựng khi có lỗi `TL-nn` |
| Luật hình học `TL-01..TL-14` | `timeline/impl/geometry_edit_checker.py` + `edit_rules_shape.py`, `edit_rules_time.py` | Là chuyện đúng/sai của tệp, **không** bật tắt theo ngách (`GeometryEditChecker` docstring; quy tắc mã §9). Luật sở thích của kênh phải ở `qa`, bật bằng gói ngách (D-076) |
| Mức nhạc nền | `timeline/impl/edit_rules_shape.py` `bed_levels` (`TL-12`) và `project/impl/video_sound_cli.py` (`SOUND-UNDER` / `SOUND-QUIET`) | Cả hai đọc cùng một khóa `pack.bed_below_db`; gói `AMN-13` đặt `[-10, 26]`, rộng hơn chuẩn `8..15` của `BP-08` |
| Cài đặt lint của ngách | `project/models/niche_pack.py` `LintSettings`; kiểm giá trị ở `project/impl/json_niche_pack_loader.py` dòng 165–170 | Khóa mới phải là trường tùy chọn mặc định `None`/`False` (không đổi hành vi ngách khác) |
| Hồ sơ dựng | `project/models/render_profile.py` `RenderProfile(quality, scale, short_side, fps, suffix)`; `project/impl/render_adapters.py` `render_profile`, `scaled_project`, `add_draft_scale_argument` | `fps` đã có trong hồ sơ và `scaled_project` đã hạ `fps` bằng `min(profile.fps, project.fps)`; chỉ `preview` dùng nó (`PREVIEW_FPS = 10`) |
| Lệnh mã hóa | `media/impl/ffmpeg_command_builder.py` `build`: một chuỗi `-vf scale=...,format=yuv420p`; bộ dựng được tạo ở `project/impl/encoder_choice.py` `make_encoder` | Thêm `drawbox` vào đầu chuỗi `-vf` là thay đổi cục bộ; `Composition.frames = round(seconds * fps)` (`core/models/types.py:37-42`) và lỗi khi `< 1` khung |
| Sổ tài sản | `assets/impl/markdown_asset_register.py` → `AssetRecord(id, files, source, licence, dropped)` | Cột `Source` của `VP-041_en` ghi `VF-11 ...` cho `PL-401`; tên tệp của `VP-042_en` mang `vf11`, `vf01` (`PL-401_vf11-16x9.mp4`) |

Định dạng thật của hai `timeline.json` (đã đọc): `VP-041_en` có `11` clip `footage-clip` (`clip: PL-4xx`, `fit`, `rect`), `13` lớp `micro-push` ở track `overlay` (`picture: PL-5xx`, `dz`, `transparent`), `3` clip `bgm` (`below_voice_db` `9`, `15`, `8`); `VP-042_en` có `42` clip `footage-clip` và `1` `FX-01`, `49` lớp `micro-push`, chuyển cảnh `crossfade` `18` (`13` ở `0,35 s`, `5` ở `0,08 s`), `wipe` `15`, `soft-open` `9`. Video cũ hơn của ngách (`VP-044`, `VP-045`) viết clip và lớp phủ bằng `layer.picture` với `fx` `FX-01`. **Không clip nào dùng khóa `picture`/`frame`/`move` của lớp thông minh** (`EditClip.picture`).

## 2. Vấn đề, tiêu chí, phương án

### 2.1 Vấn đề (PRB-1..PRB-3 của EPIC-051A, thêm PRB-6)
| ID | Vấn đề | Lớp phát hiện khả thi |
| :--- | :--- | :--- |
| PRB-1 | Một `VA-nn` bị giữ `> 7,0 s` liên tiếp ở Short; cắt cover rồi zoom `>= 1.12x` (`MO-13`) | Dữ liệu timeline + sổ tài sản (tĩnh) |
| PRB-2 | Chữ/badge chung ảnh chạy camera; một họ chuyển động chiếm `> 45%`; `100%` một kiểu chuyển cảnh; nhạc nền ngoài `8..15 dB` | Dữ liệu timeline + gói ngách (tĩnh); mức đo thật bằng `video-sound` |
| PRB-3 | Không có dựng `1080p` nhanh để rà khung và chữ, không có lớp vẽ vùng an toàn | Hồ sơ dựng + bộ mã hóa |
| PRB-6 | Luật `BP-08` chạy muộn và chỉ có chữ trong tài liệu: lỗi chỉ lộ sau `32 s` dựng cảnh hoặc sau khi Owner nhìn video | Chỗ nối của lint trong `video-build` |

### 2.2 Tiêu chí (CR-1, CR-2 của EPIC-051A; thêm CR-5..CR-7)
| ID | Tiêu chí | Cách đo |
| :--- | :--- | :--- |
| CR-1 | Bắt mọi lỗi mẫu của `BP-08` mà timeline khai được, `0` lỗi giả trên `EP-06` | Test mô-đun với 6 timeline lỗi tổng hợp + test hồi quy trên `timeline.json` của `VP-041_en`, `VP-042_en` |
| CR-2 | Dựng kiểm khung `1080p` nhanh `>= 10x` so với `30 fps` cùng khổ | Đo giây thật `video-build` hai lượt trên `VP-041_en`, ghi vào Notes của `EPIC-051C` |
| CR-5 | Không thêm gói bên thứ ba, không đổi hợp đồng khóa | `pyproject.toml` và schema không đổi khóa bắt buộc |
| CR-6 | Không `analyse` lần hai; bước mới thêm `< 1 s` vào `video-build --lint-only` | Đếm lời gọi `analyse` bằng test; đo giây của bước mới |
| CR-7 | Tuân SOLID và bố cục (`vidkit-code-rules` §1, §1b, §1c): cổng trừu tượng, một mức mỗi thư mục, tệp `<= 400` dòng, hàm `<= 40` dòng | `tests/module/architecture` |

### 2.3 Phương án (SL, OPT)
| ID | Phương án | Đánh giá theo CR |
| :--- | :--- | :--- |
| SL-01 | Cổng `TimelineRule` mới ở `qa`, chạy trong `video-build` bằng kết quả `analyse` đã có, bật bằng `LintSettings` | CR-1 đạt (xem §6); CR-6 đạt (không `analyse` lần hai); CR-5 đạt; thêm 1 cổng + 5 luật nhỏ |
| SL-02 | Lệnh riêng `video-bp08` | CR-1 đạt nhưng **không chạy tự động** nên là kỷ luật nhớ, trái invariant 3 (cơ chế hơn trí nhớ); thêm lệnh phải ghi vào `USAGE.md` |
| SL-03 | Thêm luật `BP-08` vào `GeometryEditChecker` (`TL-15...`) | Trái quy tắc mã §9 (luật hình học không bật tắt theo ngách; sở thích kênh không ở lõi) |
| SL-04 | Mở rộng `Layer` để mọi lớp khai `plate`, `origin`, `camera_zoom`, rồi viết `LintRule` thường | Sửa hợp đồng `Layer` đã khóa ở `scene`, chạm mọi lớp (CR-5 sai); lint vẫn chạy sau dựng cảnh (CR-6 sai) |
| **OPT-A** | **SL-01 cho PRB-1, PRB-2, PRB-6; mức nhạc nền bằng khóa gói tư vấn mới `lint.bed_db_range` (không đụng `bed_below_db`); `--draft-fps` + `drawbox` cho PRB-3** | Chọn: nhỏ nhất đạt CR-1, CR-2, CR-6 |
| OPT-B | SL-02 + sửa `Layer` | Loại: nặng hơn, chạy sau dựng cảnh |

## 3. Thiết kế lint `BP-08` (`VK-178`)

### 3.1 Các phần và chỗ đặt (theo `vidkit-code-rules` §1b, §1c)
| Phần | Nơi đặt | Ghi chú |
| :--- | :--- | :--- |
| `TimelineRule(ABC)`: `code`, `check(view) -> list[Finding]` | `qa/contracts/timeline_rules.py` | Cổng do mô-đun cần nó khai (quy tắc §2.1) |
| `TimelineView`, `PictureShot`, `OverlayShot`, `JoinUse`, `BedShot` (dataclass `frozen`) | `qa/models/timeline_view.py` | Giá trị thuần: giây, `plate`, `origin`, `fit`, `zoom_in`, `crop_loss`, `dz`, `transparent`, `below_voice_db`, `pointer` |
| `OriginDwellRule`, `DoubleCropRule`, `OverlayMotionRule`, `CameraMixRule`, `JoinMixRule`, `BedRangeRule` | `qa/impl/`, mỗi luật một tệp | Không nhập `timeline` hay `project` |
| `TimelineRules(ABC)` + `RuleSetTimelineRules` (chạy các luật, giống `Linter`/`RuleLinter`) | `qa/contracts/`, `qa/impl/` | Cổng chạy tập luật |
| `OriginResolver(ABC)` + `RegisterOriginResolver` (§3.2) | `project/contracts/`, `project/impl/` | Cần sổ tài sản nên ở `project` |
| `TimelineViewBuilder(ABC)` + `StandardTimelineViewBuilder` | `project/contracts/`, `project/impl/` | Chỉ `project` nối `timeline`, `assets`, `qa` (nút ghép duy nhất, quy tắc §2.3) |
| Nối vào lệnh: `TimelineLinter(ABC)` (`findings(built, project, pack) -> list[Finding]`) + `StandardTimelineLinter` | `project/contracts/`, `project/impl/standard_timeline_linter.py` (tệp mới) | Vào `StandardBuildCommand` **qua hàm tạo** như tham số tùy chọn `timeline_linter` (cùng kiểu `delivery_checks`, quy tắc §2.2); `test_classes` đòi mọi lớp `impl` kế thừa một lớp trừu tượng |
| Tách `video_build_cli.py` (`396/400`) | **tệp mới** `project/impl/lint_rule_set.py` | Chuyển hàm `lint_rules` (dòng `139–176`, `38/40` dòng, **không thêm dòng**) sang tệp mới và nhập lại ở `video_build_cli` (tên `lint_rules` giữ, vì `8` test nhập từ đó). `__init__` của `StandardBuildCommand` đã `37/40` dòng: thêm tham số làm vượt `40` thì tách phần gán mặc định ra hàm riêng `_defaults`; đây là việc của `EPIC-051B`, có bước dừng ở §8 |
| Khóa lint của gói ngách | `project/models/niche_pack.py` `LintSettings` + kiểm giá trị ở `json_niche_pack_loader.py` | Trường tùy chọn, mặc định tắt. `_ranges` đã `33/40` dòng, các kiểm mới (`bp08_level`, thứ tự `bed_db_range`/`crop_zoom_*`, `zoom_in_share` trong `[0,1]`, khóa của `safe_zone`) vào hàm riêng `_lint_ranges` |
| Danh sách lớp chỉ-cụ-thể | `tests/module/architecture/test_classes.py` `DATA_ALLOWLIST` | Các dataclass `frozen` mới (`TimelineView`, `PictureShot`, `OverlayShot`, `JoinUse`, `BedShot` ở `qa`; thêm bất kỳ cái nào ở `project`) phải thêm vào danh sách; **quy tắc D-072 đòi Owner duyệt phần thêm này** nên `EPIC-051B` nêu danh sách và lý do khi nộp, và xuất lớp mới qua `qa/__init__.py` + `__all__` |
| Lệnh `analyse` chia sẻ | `project/models/video_build.py` `BuiltVideo` thêm trường `plan: object | None = None` | `TimelineVideoBuilder.build` gán `(spec, placed, sizes)` đã có vào `BuiltVideo` (không gọi lại `analyse`); `StandardTimelineLinter` đọc nó |

`qa` không nhập `timeline` (SAD §4: `qa` phụ thuộc `core`, `scene`, `comic`): `TimelineView` là dữ liệu của `qa`; `project` đổi `EditTimeline` + `placed` + sổ tài sản sang `TimelineView`.

### 3.2 Giải nguồn gốc và dữ liệu của từng clip
(Lưu ý: `VP-037..040` dùng cả `picture`/`frame`/`move` ở cấp clip; chỉ `VP-041/042/044/045` dùng thuần `footage-clip` + `micro-push`.)

**Mã tấm (`plate`)** của một clip `video` lấy từ lớp của nó: khóa `layer.clip` (`fx` = `footage-clip`) hoặc `layer.picture` (`fx` = `FX-01`/`micro-push`); clip có khóa cấp clip `picture` (đường thông minh) lấy từ đó. Lớp không có cả hai (nhóm, `adjust`, hiệu ứng `FX-nn` khác) **bị bỏ qua và tính vào số "không rõ"** in một dòng `info` khi dựng, không phải lỗi.

**Nguồn gốc (`origin`)**, dừng ở cái đầu tiên có kết quả:
1. dòng của `PL-nnn` trong sổ tài sản (`AssetRecord.source`): mã đầu tiên khớp `\b(VA|VF)-\d+\b` (`VP-041_en`: `PL-401` → `VF-11`; `PL-408..411` → `VA-24`, `VA-11`, `VA-12`, `VA-25`);
2. tên tệp của tấm: mã đầu tiên khớp `(?i)(?<![a-z])(va|vf)-?(\d+)` rồi chuẩn hóa `VA-nn`/`VF-nn` (`VP-042_en`: `PL-401_vf11-16x9.mp4` → `VF-11`);
3. không giải được (không có `VA`/`VF` ở sổ lẫn tên tệp, ví dụ tấm nền mờ tự làm `PL-400` của `VP-044` ghi nguồn `In-house`; `PL-407` của `VP-041_en`): `origin = None`, **không vào `LINT-DWELL`** (rà soát vòng 2: tấm nền chạy liền `23,6 s` ở `VP-044` là dương tính giả) và được đếm vào dòng `info` "không rõ". Mã clip như `VF-04b`, `BG-VF10` đi qua cùng hai biểu thức: chuẩn hóa về `VF-04`, `VF-10` (`VF` không tính, nên vô hại).

Đây là quy ước **đã có** trong sổ và tên tệp của `EP-06`; không thêm khóa vào `timeline.json`.

**Công thức dùng ở các luật** (clip `picture` cấp clip; `EditFrame.zoom` `None` coi là `1.0`):
- `zoom_end = (move.zoom hoặc frame.zoom hoặc 1.0)`, `zoom_start = (frame.zoom hoặc 1.0)`; zoom-in khi `zoom_end > zoom_start`.
- `crop_loss = 1 - min(ar_picture / ar_frame, ar_frame / ar_picture)` (phần diện tích ảnh bị cắt khi ép `cover` lên khung; `ar` = rộng/cao; tính từ `picture_sizes` đã có trong bộ giải).

### 3.3 Các luật và ngưỡng
Mọi ngưỡng là khóa của `LintSettings` trong `pack.json`; mặc định `None` = tắt (D-076). Mức mặc định của mọi luật mới là **`warning`**; khóa `bp08_level` (`"warning"` mặc định, hoặc `"error"`) nâng tất cả lên `error` khi Owner muốn chặn dựng. Lý do: các timeline cũ của `AMN-13` có điểm vi phạm (xem §3.5) và dựng lại không được bị chặn (Migration Policy của epic).

| Mã luật | Bắt gì | Áp cho | Khóa gói | Giá trị `AMN-13` |
| :--- | :--- | :--- | :--- | :--- |
| `LINT-DWELL` | Tổng giây các clip `video` liền kề (hai clip liên tiếp trên track `video` theo giây đã xếp `placed`, **khe hở giữa chúng ngắt dãy**; mỗi clip tính `end - start`) có cùng nguồn gốc **loại `VA`** (`origin` không `None`) `>` giới hạn (clip `VF-*` là phim sống, không tính) | Khung dọc (`height > width`) | `dwell_seconds`, `dwell_portrait_only` | `7.0`, `true` |
| `LINT-DOUBLE-CROP` | Clip `picture` có `crop_loss > crop_loss_min` **và** `zoom_end >= crop_zoom_error` (cũng `warning` khi `zoom_end` trong `[crop_zoom_warn, crop_zoom_error)`) | Clip `picture` | `crop_loss_min`, `crop_zoom_warn`, `crop_zoom_error` | `0.10`, `1.05`, `1.12` |
| `LINT-TEXT-MOTION` | Lớp `micro-push`/`FX-01` ở track `overlay` có `dz != 0` hoặc `transparent` khác `true`; **khóa vắng được đọc bằng mặc định của mã** (`dz = 0.03`, `transparent = False`, `fx_keys_core.py`) nên vắng khóa là vi phạm (chữ/badge không đứng yên trong lớp riêng). Lớp `overlay` thuộc loại khác (`footage-clip`, nhóm, `adjust`, `FX-19`, `FX-24`) **không bị kiểm** | Track `overlay` | `overlay_static` | `true` |
| `LINT-CAMERA-MIX` | Với `>= 5` clip `picture`: tỉ lệ zoom-in vượt `zoom_in_share` | Clip `picture` | `zoom_in_share` | `0.45` |
| `LINT-JOIN-MIX` | Với `>= 3` mối nối **có khai `transition`** giữa clip `video`: tất cả cùng một `fx`. Mối nối không khai `transition` (cắt cứng) không tính, nên `VP-037..039`, `VP-044`, `VP-045` (không clip nào khai) không bị cảnh báo | Track `video` | `join_mix` | `true` |
| `LINT-BED-DB` | `below_voice_db` đã khai của clip `bgm` ngoài khoảng tư vấn (không đo mức thật; mức thật do `video-sound`) | Track `bgm` | `bed_db_range` `[thấp, cao]` | `[8, 15]` |

**Mức nhạc nền: không đổi `bed_below_db` hay `bed_default_db`** (lỗi chặn B1 của rà soát). Khóa `bed_below_db` là **giới hạn cứng**: `json_niche_pack_loader.py` từ chối `bed_default_db` ngoài khoảng, `BelowVoiceBedPlanner` ném `AudioError` ngoài khoảng, và `TL-12` lỗi; gói `AMN-13` có `bed_default_db = 6.0`, ngoài `[8, 15]`, nên đổi khóa này làm hỏng mọi bản dựng của ngách. Vì vậy `BP-08` mục 5 được kiểm bằng khóa tư vấn riêng `lint.bed_db_range` (mức `warning`), không phải bằng khoảng cứng.

**Giới hạn đã biết của bản cài (rà soát độc lập của `EPIC-051B`):**
- `LINT-TEXT-MOTION` đọc khóa vắng bằng mặc định của mã (`dz 0,03`, `transparent` sai); bảng `defaults.fx.<tên>` của gói (VK-177) được áp sau ở bước đọc cảnh nên khung nhìn không thấy. Một ngách đặt `defaults.fx.micro-push.dz = 0` sẽ bị báo sai trên lớp phủ bỏ trống `dz`; `AMN-13` không đặt (`defaults` rỗng), nên hiện không ảnh hưởng. Khắc phục khi có ngách cần: viết `dz` tường minh ở lớp phủ.
- `LINT-JOIN-MIX` so tên chuyển cảnh của gói như một loại riêng (hai tên cùng trỏ một `FX-nn`, hay một tên và một đối tượng `{fx}`, bị tính khác nhau: bỏ sót, không báo sai). `AMN-13` không khai tên nào và mọi timeline dùng đối tượng `{fx, seconds}`.
- `LINT-DWELL`: một tấm ghép (sổ ghi "sơ đồ + `VA-07`") tính là `VA-07` vì mã `VA` đầu tiên thắng, nên ba tấm `PL-5xx` của `VP-040` cùng tính một lần giữ `16,7 s`; đây là dương tính theo luật, người dựng tự xét.
- Các hằng `5` clip (`LINT-CAMERA-MIX`) và `3` chỗ nối (`LINT-JOIN-MIX`) là tham số `few` của luật, mặc định theo thiết kế.

Hai diễn giải cần Owner biết:
- `BP-08` viết "không giữ `1 VA-nn` `> 7.0 s` liên tiếp (`> 15%`)". Thiết kế hiểu `15%` là phần trăm tương đương của `7,0 s` trên Short `46 s` và **chỉ dùng giới hạn giây**; `dwell_share` không thêm. Nếu Owner muốn luật theo phần trăm thì đó là đổi tiêu chí chấp nhận (Tier C).
- `CR-13` ghi "Single camera-move family > 45%". Thiết kế đo **họ zoom-in** theo khai báo của clip `picture`; `PAN`, `TILT` không vào luật này.

### 3.4 Thứ tự chạy, báo lỗi và các chế độ
`StandardBuildCommand.run`: `render_profile` → `compose_video` (gồm `analyse`, gán `BuiltVideo.plan`) → `linter.run` + `StandardTimelineLinter.findings(built, project, pack)` (hai danh sách ghép, in và `record_finding` như hiện nay) → có `error` thì dừng. `analyse` chỉ gọi một lần; test đếm lời gọi (CR-6). Hệ quả: lỗi `BP-08` hiện **sau** pha dựng cảnh như mọi lỗi lint khác (không nhanh hơn); chạy sớm hơn là việc sau, cần tách `analyse` khỏi `build`, không nằm trong phạm vi này.
- `--lint-only`: chạy đủ như trên rồi dừng (có kết quả `BP-08`).
- `--estimate-only`: dựng cảnh khô (`dry`); `BuiltVideo.plan` vẫn có; luật chạy như bình thường (cùng đường, không tốn thêm).
- `--audio-only`: chạy như bình thường (cảnh vẫn được dựng); lỗi `error` vẫn dừng như mọi lint.
- `--json`: mỗi `Finding` mang `pointer` = `<timeline.json>#/tracks/<i>/clips/<j>` và `fix` (quy tắc §10 mục 4).

### 3.5 Điểm vi phạm trên các timeline có sẵn của `AMN-13` (đo bằng mã ở `EPIC-051B`, 2026-12-16)
Đo bằng chuỗi thật (bộ phân tích cú pháp, bộ giải giờ, `StandardTimelineViewBuilder`, sáu luật) trên `timeline.json` và sổ tài sản thật; độ dài tệp giọng/nhạc được thay bằng `2 s` nên chỉ những clip có `start`/`end` tường minh là chính xác (mọi clip `video`, `overlay`, `bgm` của `AMN-13` đều có). `VP-037` và `VP-038` không còn `timeline.json` (đường `scenes.json` đã bỏ, D-213) nên không đo được; số của vòng rà soát đọc tay trước đây cho hai video đó không còn là bằng chứng.
| Video | Số cảnh báo (mã luật) |
| :--- | :--- |
| `VP-041_en`, `VP-042_en` (`EP-06`) | `0` (chuẩn của CR-1; test hồi quy giữ nguyên) |
| `VP-044_short_en` | `0` (`PL-400` là tấm nền tự làm, không tính; không khai `transition`) |
| `VP-045_en` | `6` `LINT-BED-DB` |
| `VP-039_en` | `8` `LINT-DWELL`, `15` `LINT-DOUBLE-CROP`, `1` `LINT-CAMERA-MIX`, `3` `LINT-BED-DB` |
| `VP-040_en` | `1` `LINT-DWELL` (`VA-07` `16,7 s`), `1` `LINT-BED-DB` (`17 dB`) |
Vì mặc định `warning`, những điểm này **không** chặn dựng lại; chúng là đúng thông tin mà `BP-08` muốn người dựng thấy.

## 4. Thiết kế `--draft-fps` (`VK-179`)
| Điểm | Quyết định |
| :--- | :--- |
| Cờ | `--draft-fps N` (số nguyên `1 <= N`; **`scaled_project(project, draft_scale=1.0, quality="sample", draft_fps=None)` ném `VidkitError` khi `N > project.fps`**: `render_profile` không biết `fps` của dự án nên chỉ ghi `N`; hiện `scaled_project` dùng `min()` lặng lẽ, giữ nguyên cho `preview`) ở `video-build`, `video-make`, `video-scene`, cạnh `--draft-scale` (`add_draft_fps_argument` ở `render_adapters.py`) |
| Chỗ phải đi dây | `project/models/options.py` (ba lớp tùy chọn: dòng ~`43`, `66`, `162`), `video_make_cli.py` (~`126`, `187`, `194`, `207`, `233`), `video_scene_cli.py` (~`146–147`), `video_build_cli.py` (`_cache_limit` ~`232`, `run` ~`274–275`), `render_profile`, `scaled_project` (tính lại hồ sơ bên trong) |
| Hồ sơ | `render_profile(quality, draft_scale, draft_fps=None, safe_zone=False)` (hai khóa mới); chỉ khi `quality == "sample"`; hậu tố: `_draft` (chỉ `--draft-scale`, như cũ), `_draft{N}fps`, `_draft_{N}fps` (cả hai), nối thêm `_zones` khi `safe_zone`; `delivers` luôn `False` khi hậu tố khác rỗng |
| Kết hợp | `--draft-fps` với `--quality preview` hay `final` là `VidkitError` có `fix` (như `--draft-scale`) |
| Khổ | **giữ `1080p`** (`scale = 1.0`): khác `preview` |
| Hạn chế đã biết ở `1 fps` | (1) `project_scene_builder.py` dựng chỗ nối bằng `Join(round(giây * fps))`: ở `1 fps` các chỗ nối `0,08 s`, `0,35 s`, `0,45 s` thành `0` khung, tức **cắt cứng**; bản `1 fps` **không dùng để xem chuyển cảnh** (dùng `--draft-scale`/`preview` cho việc đó); (2) một cảnh ngắn hơn `1/(2N)` s không dựng được vì khe của bộ lập lịch, không chỉ vì `Composition.frames`; `EPIC-051C` đo trên `VP-041_en` và `VP-042_en` và, nếu lỗi, in `fix` nêu cảnh đó; **cấm lặng lẽ nâng fps**; (3) các luật lint lấy mẫu theo khung (`StillnessRule`...) đọc cảnh đã dựng ở `fps` của bản nháp: `EPIC-051C` chạy lint ở `1 fps` trên `VP-041_en` và ghi luật nào đổi kết quả; (4) bước rà soát của `video-make` (bước 4) đọc tệp nháp nên cũng chịu cùng giới hạn |
| Đầu dò fps (phạm vi `EPIC-051C`) | Rà soát vòng 2: tệp `.mkv` `1 fps` báo `r_frame_rate=2/1` nhưng `avg_frame_rate=1/1` (ffmpeg `6.1.1`; `.mp4` báo `1/1`), nên `FACT-FPS` sẽ lỗi. Quyết định: `ffprobe_probe.py:42` **ưu tiên `avg_frame_rate`** khi hợp lệ (khác `0/0`), nếu không thì `r_frame_rate`; việc này nằm trong phạm vi `EPIC-051C`, kèm test hồi quy `test_regression_probe_fps_mkv_1fps` (docstring nêu `VK-179`) |
| Kiểm tệp ra | `ProbeFactsChecker` so với `composition` đã hạ fps **và** `DL-1..DL-3` (`_delivery_findings`, có thể làm `exit 1`) phải được chạy thật ở `1 fps` và ghi kết quả; nếu `DL-*` báo sai vì fps, bản `draft` bỏ các dòng đó và ghi lý do |
| Mục tiêu `10x` | Đo từng `phase` đã in (`scene build`, `motion render`, `audio mix`, frame + encode). Dựng cảnh có sàn cố định (đo `~32 s` trên `VP-041_en`, chưa lặp lại) nên mục tiêu `>= 10x` áp cho pha vẽ khung + mã hóa; tổng thời gian được ghi kèm |

### 4a. Số đo thật của `--draft-fps 1` (`EPIC-051C`, 2026-12-16)
Đo `video-build` trên `VP-041_en` (AMN-13, Short `1080x1920`, `30 fps`, `58,8 s`), `--quality sample`, máy `4` nhân, `CvCubicSampler`, `libx264`; bản `30 fps` chạy khi máy còn đang chạy thêm các bài test khác (Assumption: số của bản `30 fps` có thể cao hơn khi máy rảnh; một lần đo, chưa lặp lại).

| Pha | `30 fps` | `--draft-fps 1` | Tỉ lệ |
| :--- | :--- | :--- | :--- |
| Vẽ khung + mã hóa | `179,83 s` (`1764` khung) | `7,26 s` (`59` khung; lần đầu `7,34 s`) | `24,8x` (mục tiêu `>= 10x` đạt) |
| Dựng cảnh | `4,60 s` | `4,26 s` | không đổi (sàn cố định; lần đầu nguội `14,32 s`) |
| Trộn âm | `3,24 s` | `3,31 s` | không đổi |
| Tổng `video-build` | `188,13 s` | `15,27 s` (lần lặp, cột này lấy từ lần chạy `--safe-zone` có cache nóng; lần chạy đầu nguội `25,14 s`) | `12,3x` nóng; `7,5x` nguội |

Kết quả khác: lint chạy ở `1 fps` không thêm cảnh báo hay lỗi (`0` cả hai bản); `DL-1`, `DL-2`, `DL-3` `PASS` và tệp ra "khớp thành phần" (`FACT-FPS` đọc `1,0`); độ dài `59,0 s` so với `58,8 s` (lệch `0,2 s <= 0,5 s`); phụ đề giữ `24/24` cue; không có cảnh nào báo không dựng được ở `1 fps`. Giới hạn thấy khi rà soát: `video-review` ở `1 fps` báo `VI-1` (9 khoảng đen), `VI-2`, `VI-3`, `MO-8` sai vì mỗi khung kéo dài `1 s`; `video-make` nay bỏ `VI-1..3` khỏi mã thoát khi có `--draft-fps` (`_review_exit`). Chỉ tính **tổng** thì tỉ lệ là `12x`, vì các pha cố định (dựng cảnh, trộn âm, probe) chiếm `~7,6 s` trong `15,3 s`.

## 5. Thiết kế lớp vùng an toàn `--safe-zone` (`VK-182`)
| Phương án | Đánh giá |
| :--- | :--- |
| **SL-A (chọn):** bộ lọc `drawbox` của ffmpeg đặt **trước** `scale/format` trong chuỗi `-vf` của `FfmpegCommandBuilder`, bốn dải quy theo khổ khung | Không thêm loại `Scene`, không thêm `FX-nn`, không sửa golden; chỉ ở bản nháp |
| SL-B: lớp `Layer` vẽ dải ở đỉnh cảnh | Cần bọc `Scene` và đăng ký (đòi `FX-nn` + golden, D-078): nặng hơn |
| SL-C: chỉ `video-frame --safe-zone` | Không phủ cả đoạn video đang rà |

- **Nguồn số liệu:** khóa mới `lint.safe_zone` (cùng dạng `top/bottom/left/right` điểm ảnh của khung tham chiếu), **chỉ để vẽ**; nếu thiếu thì dùng `lint.safe_area`; nếu thiếu cả hai thì `VidkitError` + `fix`. Khai riêng để **không** bật `LINT-SAFE-AREA` (đã có) cho mọi bản dựng của ngách. **Theo hướng khung:** `lint.safe_zone` là `{"portrait": {top,bottom,left,right}, "landscape": {...}}` (hoặc dải phẳng dùng cho mọi hướng); `--safe-zone` chọn theo `height > width`. D-234 chỉ cho số `9:16` (`15%`/`26%`); với `16:9` D-234 chỉ nói "chừa thoáng góc dưới phải" **không có số**, nên `AMN-13` chỉ khai `portrait` và `--safe-zone` trên khung ngang là `VidkitError` có `fix` ("khai `lint.safe_zone.landscape`"), không đoán số. **Unknown — cần hỏi Owner** số góc nhãn thời lượng `16:9` (AC2 của `EPIC-051C` phần `16:9` chờ số này). **Đơn vị là điểm ảnh của khung tham chiếu** (`theme.reference_width`), được quy theo `k = rộng_khung / reference_width` như `SafeAreaRule`. `AMN-13` có `reference_width = 1920`, nên trên Short `1080x1920` (`k = 0,5625`) `D-234` (`top` `15%`, `bottom` `26%` của `1920`) là `top = 512`, `bottom = 887` (cho `288` và `499` điểm ảnh thật; lỗi rà soát vòng 2: viết `288`/`499` sẽ vẽ chỉ `162`/`281`). Test đơn vị khẳng định `ReferenceSafeStrips(reference_width=1920).strips(1080, 1920, {top:512,bottom:887}) == (288, 499)`.
- **Dùng chung phép quy đổi:** `SafeAreaRule._strips` là phương thức riêng và cần `Ctx`; thay bằng lớp `SafeStrips(ABC)` + `ReferenceSafeStrips` ở `qa` (xuất qua gốc mô-đun, thêm vào `__all__`), nhận `reference_width` và kích thước khung **tường minh** (không cần `Ctx`); `SafeAreaRule` và `project` cùng dùng; test cũ của `SafeAreaRule` giữ nguyên.
- **Đường tới bộ dựng lệnh:** `zones` biết theo lần chạy, không theo từng lời gọi, nên **truyền qua hàm tạo**: `FfmpegCommandBuilder(codec, subtitle, zones=())` do `encoder_choice.make_encoder(..., zones=())` tạo; cổng `CommandBuilder.build` **không đổi** (không gãy test gọi vị trí ở `tests/unit/media/test_command.py`). Dải tô `red@0.28` đặc, không viền.
- **Đường tới `make_encoder`:** `_render_or_remux` (`video_build_cli.py:242`) không có `pack`; `StandardBuildCommand.run` (có `pack`) tính `zones` sau `scaled_project` bằng lớp `ZoneProvider(ABC)` + `PackZoneProvider` (`project/contracts`, `project/impl`), kiểu `tuple[tuple[int, int, int, int], ...]` = hình chữ nhật `(x, y, rộng, cao)` **tính bằng điểm ảnh của khung ra** (sau `--draft-scale`), rồi truyền thành tham số mới của `_render_or_remux` tới `make_encoder`. Thiếu khóa `lint.safe_zone`/`lint.safe_area` thì `VidkitError` + `fix` trước khi dựng.
- Cờ `--safe-zone` ở `video-build`, `video-make`; hậu tố `_zones`; `delivers = False` ép cho mọi bản có dải, kể cả `final`.
- Phần mắt kiểm mép chữ ở `1080p` tại `t_start/t_mid/t_end` của `BP-08` mục 1 dùng `video-frame` (đã có) trên bản `--safe-zone`; không thêm lệnh.

## 6. Bảng phủ của `BP-08` (thành thật về cái máy thấy được)
| Ý của `BP-08` | Máy bắt được | Chưa bắt được |
| :--- | :--- | :--- |
| 1. Tách chữ đứng yên và hình chuyển động | `LINT-TEXT-MOTION` (lớp `micro-push`/`FX-01` ở `overlay`) | Chữ nướng sẵn trong tệp `.mp4` camera dựng sẵn; vẫn dùng khung `1080p` + `--safe-zone` để mắt kiểm |
| 2. Chống double-crop (`MO-13`) | `LINT-DOUBLE-CROP` trên clip `picture` có `frame`/`move` | Tấm camera dựng sẵn (`PL-407..411`, `PL-420..442`): không khai zoom |
| 3. Chống ngâm một ảnh gốc | `LINT-DWELL` (cùng `VA` liền kề, Short) | Ảnh gốc lặp **không liền kề**; khung tĩnh `> 4.5 s` (`lint.still_seconds` của `AMN-13` là `7.5`; đổi thành `4.5` chỉ cho Short là việc của Owner, ngoài phạm vi) |
| 4. Bản đồ `BP-06`, `VF-*` Video-First | Ngoài phạm vi lint tĩnh (đã có `MapContentRule`, `FootageFitRule`) | — |
| 5. Đa dạng camera/chuyển cảnh, nhạc nền | `LINT-CAMERA-MIX`, `LINT-JOIN-MIX`, `LINT-BED-DB` (khai báo); `video-sound` (mức đo thật, so với `bed_below_db` cứng) | Tỉ lệ zoom-in của tấm dựng sẵn; mức nhạc đo thật ngoài `8..15` nếu `bed_below_db` còn rộng |

"100% cảnh báo tự động" của mục tiêu epic **được đọc là 100% cảnh báo trong phạm vi khai báo của timeline**, không phải của điểm ảnh; câu này phải có trong báo cáo hoàn thành `EPIC-051B`.

## 7. Kế hoạch kiểm thử
| Yêu cầu | Tầng | Tệp (gương `tests/<tầng>/<mô-đun>/`) | Chứng minh |
| :--- | :--- | :--- | :--- |
| `VK-178` | Đơn vị | `tests/unit/qa/test_dwell_rule.py`, `test_double_crop_rule.py`, `test_overlay_motion_rule.py`, `test_camera_mix_rule.py`, `test_join_mix_rule.py`, `test_bed_range_rule.py` | Từng luật qua `TimelineView` giả: đúng ngưỡng không bắt, vượt thì bắt; khung ngang bỏ qua `LINT-DWELL`; `zoom` `None` coi là `1.0` |
| `VK-178` | Đơn vị | `tests/unit/project/test_origin_resolver.py` | `PL-401` → `VF-11` từ sổ; từ tên tệp; không giải được → chính nó; lớp không có `clip`/`picture` bị đếm "không rõ" |
| `VK-178` | Mô-đun | `tests/module/project/test_timeline_view_builder.py` | Dựng `TimelineView` từ `EditTimeline` + `placed` thật qua `JsonEditParser`; `pointer` đúng; chấp nhận cả `micro-push` và `FX-01`; test đếm đúng **một** lời gọi `analyse` |
| `VK-178` | Hồi quy | `tests/regression/test_regression_bp08_ep06_clean.py` | `timeline.json` + sổ của `VP-041_en`, `VP-042_en` (bản sao nhỏ ở `tests/regression/fixtures/`) cho `0` cảnh báo |
| `VK-178` | Hồi quy | `tests/regression/test_regression_bp08_defects.py` | Sáu lỗi `EP-06` mỗi lỗi một test `test_regression_<lỗi>` (quy tắc §4); kèm doctest có ví dụ chạy được cho mỗi lớp (VK-40) và một test `--json` có `pointer` + `fix` |
| `VK-179` | Đơn vị | `tests/unit/project/test_render_profile_draft_fps.py` | Hồ sơ, hậu tố, kết hợp cấm, `fps` không tăng, `N > fps` lỗi |
| `VK-179` | Tích hợp | `tests/integration/test_draft_fps.py` | Dựng `4 s` khổ `1080x1920` ở `1 fps` bằng ffmpeg thật: `4` khung, khổ đúng, âm thanh `4 s`; thiếu ffmpeg là lỗi |
| `VK-182` | Đơn vị | `tests/unit/media/test_command_zones.py`, `tests/unit/qa/test_safe_strips.py` | Chuỗi `-vf` có `drawbox` đúng số liệu; `SafeStrips` quy đổi đúng; build không có `zones` cho chuỗi cũ nguyên văn |
| `VK-182` | Tích hợp | `tests/integration/test_safe_zone.py` | Khung ra có điểm ảnh đỏ trong dải, không có ngoài dải |
| Cấu trúc | Mô-đun | `tests/module/architecture` (đã có) | Hướng nhập, kích cỡ tệp/hàm (`video_build_cli.py` không vượt `400`), danh sách lớp chỉ-cụ-thể |
SPEC: `EPIC-051B` thêm hàng `VK-178`, `EPIC-051C` thêm `VK-179`, `VK-182` (`M4 · B`, như `VK-177`) **cùng commit với test**, vì `test_traceability` fail với hàng `B` chưa có test.

## 8. Điều kiện dừng và nhánh có điều kiện (chuyển cho `EPIC-051B/C`)
- Dừng, báo Owner nếu: phải đổi hợp đồng bắt buộc của `timeline.json`/`pack.json` (chỉ thêm khóa tùy chọn); `analyse` bị gọi hai lần mà không tránh được; `ffmpeg` hiện có không dựng `1 fps` kèm âm thanh đúng thời lượng; `video_build_cli.py` vượt `400` dòng hoặc `__init__` vượt `40` dòng sau khi đã tách như §3.1; cần thêm lớp vào `DATA_ALLOWLIST` (chờ Owner duyệt); `ffprobe` báo fps khác nhau giữa các trường và quy tắc ưu tiên `avg_frame_rate` làm sai một tệp đã phát hành.
- Không đổi `bed_below_db`/`bed_default_db`; không chạm hợp đồng khóa nên không cần `D-nnn` mới.

## 9. Từ vựng mới (thêm vào Vocabulary §4 cùng task này)
`Quy tắc timeline (TimelineRule)` và `Góc nhìn timeline (TimelineView)` (khác mô-đun `timeline` và `Item` của `qa` vốn là dòng thời gian phẳng của một cảnh), `Nguồn gốc của tấm (origin)`, `Ngâm ảnh (LINT-DWELL)`, `LINT-DOUBLE-CROP`, `LINT-TEXT-MOTION`, `LINT-CAMERA-MIX`, `LINT-JOIN-MIX`, `LINT-BED-DB`, `Dựng nháp theo fps (--draft-fps)`, `Lớp vùng an toàn (--safe-zone, lint.safe_zone)`.

## 10. Nhật ký rà soát độc lập (D-070)
**Vòng 1 (2026-12-16, tác nhân ngữ cảnh mới, chỉ biết tài liệu, hợp đồng task, quy tắc mã và mã nguồn; độc lập về ngữ cảnh, không độc lập về mô hình):** kết luận *PASS WITH FIXES*, `3` chặn, `7` cần sửa, `5` nhỏ. Đã xử lý trong v0.2:
| Mục | Xử lý |
| :--- | :--- |
| B1 (thiết kế) `bed_below_db` là giới hạn cứng, `bed_default_db` `6.0` ngoài `[8,15]`, `4` video cũ ngoài khoảng | Bỏ phương án đổi khóa; thêm `lint.bed_db_range` tư vấn (§3.3) |
| B2 `video_build_cli.py` đã `396/400` dòng | Tệp mới `timeline_lint_wiring.py`, thêm lớp chạy luật (§3.1) |
| B3 `analyse` nằm trong `compose_video`, gọi hai lần là tốn | Dùng lại kết quả qua `BuiltVideo.plan`; bỏ tuyên bố "chạy trước dựng cảnh"; CR-6 viết lại (§3.4) |
| N1 `lint.safe_area` thiếu và sẽ bật `LINT-SAFE-AREA` | Khóa vẽ riêng `lint.safe_zone` (§5) |
| N2 `_strips` riêng tư | `SafeStrips` công khai (§5) |
| N3 `build(zones=...)` đổi cổng, bỏ sót `make_encoder` | Truyền qua hàm tạo (§5) |
| N4 danh sách đi dây `--draft-fps` | Liệt kê tệp và `safe_zone` trong `render_profile` (§4) |
| N5 `1 fps` | Ghi chuyển cảnh thành cắt cứng, `DL-1..3`, đo theo pha (§4) |
| N6 nguồn `plate`, bí danh `micro-push`/`FX-01`, công thức, `None`, lớp trừu tượng của resolver, `VA` hay `VF` | §3.1, §3.2, §3.3 |
| N7 cảnh báo giả trên video cũ | Mặc định `warning` + bảng dự kiến (§3.3, §3.5) |
| Nhỏ | Sửa số `crossfade`, phụ thuộc `comic`, từ vựng (§9) |

**Vòng 2 (2026-12-16, tác nhân ngữ cảnh mới):** *PASS WITH FIXES*, `1` chặn, `10` cần sửa, `5` nhỏ; mọi cam kết khác đã được đối chiếu với mã. Đã xử lý trong v0.3:
| Mục | Xử lý |
| :--- | :--- |
| Chặn: số vùng an toàn sai đơn vị (`288`/`499` vs `reference_width 1920`) | Đổi thành `512`/`887` điểm ảnh khung tham chiếu, test khẳng định `288`/`499` (§5) |
| `VK-180`, `VK-181` đã bị `EPIC-050B/C` giữ | Vùng an toàn dùng `VK-182`; báo Owner rằng `050B/C` `Done` mà `main` thiếu hàng SPEC và mã (§At a glance) |
| `.mkv` `1 fps` làm `FACT-FPS` lỗi | Đầu dò ưu tiên `avg_frame_rate`, trong phạm vi `EPIC-051C` (§4) |
| Bảng §3.5 sai (VP-044, VP-038, VP-040, JOIN-MIX) | Viết lại bảng; định nghĩa mối nối không khai `transition` (§3.3, §3.5) |
| `LINT-DWELL` mâu thuẫn về `PL-*` chưa giải | `origin = None` thì loại, đếm vào dòng `info` (§3.2) |
| `TimelineLintWiring` không có lớp trừu tượng; truyền vào `StandardBuildCommand` | `TimelineLinter(ABC)` + hàm tạo (§3.1) |
| `video_build_cli.py` vượt `400`; `__init__` `37/40` | Chuyển `lint_rules` sang `lint_rule_set.py`, `_defaults` (§3.1) |
| Đường tới `make_encoder(zones=)` | `ZoneProvider`, kiểu `zones`, tham số mới của `_render_or_remux` (§5) |
| `DATA_ALLOWLIST`, `__all__` | Liệt kê và yêu cầu Owner duyệt (§3.1) |
| `_ranges` `33/40` | `_lint_ranges` (§3.1) |
| `LINT-TEXT-MOTION` mặc định, `N > fps`, `StillnessRule` ở `1 fps`, "liền kề", mã clip, nhận định `picture/frame/move` | §3.3, §4, §3.2 |

Chưa có vòng 3: các sửa của v0.3 là bổ sung quy định, không đổi kiến trúc; `EPIC-051B/C` mỗi task có rà soát độc lập riêng và được yêu cầu đối chiếu lại các điểm này.

## 11. Bước tiếp theo
Nâng `EPIC-051B`, `EPIC-051C` lên `Ready` (điền DoR) → thi công, mỗi task một rà soát độc lập. Sau khi cài đặt, cập nhật [qa.md](modules/qa.md), [project.md](modules/project.md), [media.md](modules/media.md), [USAGE.md](USAGE.md) cùng commit của từng task.
