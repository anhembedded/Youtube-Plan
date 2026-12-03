# CED-01 — Contract asset, scene và phép thử đầu tiên

**Version:** 0.2 — 2026-11-29
**Status:** Design updated after `D-184` and `EPIC-029..031` completion (`b12b1851`); ready for independent review (`EPIC-032D`).
**Authority:** D-181/D-182/D-183/[D-184](../../../../Decisions/D-184_ced01-master-look-disclosure-and-phase2-handoff.md). Engine vẫn là Hybrid vidkit + Remotion VK-91.

## At a glance

Dùng `project.json` + `scenes.json` hiện có (giữ nguyên bảng storyboard 10 cột và thang `L0–L4`, không thêm `M0–M4`). Các lớp native tiếp tục trong `scenes[].layers` theo thứ tự dưới→trên. Cảnh illustration nhiều plane dùng `pan-and-tilt-reveal` nhiều camera/`transparent: true` (đã chạy thực tế ở `VP-025_vi`, §8) hoặc `motions` + `footage-clip` qua bridge hiện có; chỉ thêm component hữu hạn nếu gặp gap thật. Không tạo animation engine, registry hoặc YAML timeline thứ hai.

**Mục tiêu Phase 2 (`D-184`):** Làm lại đúng cảnh thử không lời 12 giây tại `VP-025_vi` (cổng/bốt gác thấp dựa `VA-24b`, bối cảnh đồng bằng Nam Bộ chuẩn `CED-01`, độ phân giải gốc `>= 1920×1080` + overscan, tách tệp cảnh qua `include`, và nhãn disclosure nhỏ gọn cố định `0.0s → cuối cảnh` không hộp xám/không fade). Đây là technical & aesthetic scene proof, không phải bản final của cả tập.

**Gate cần giải quyết:** Blueprint đang approved ở `long/03_DIRECTOR_BLUEPRINT.md` ghi Track EN archive-only. `long/vi/05_SCRIPT.md` còn Draft ngày 25/11; không thể dùng phê duyệt EN như ký sẵn hướng CED VI. Trước F/I cần bind phạm vi creative/treatment của variant VI đúng human gate hiện có, không đổi bản EN.

## 1. Problem and criteria

| ID | Problem | Failure mode | Trace |
| :--- | :--- | :--- | :--- |
| PRB-1 | Motion/asset metadata chưa có mapping đủ chính xác | Ý đồ đúng nhưng scene input không thực thi | O2, AC3 |
| PRB-2 | Component spike chuyên cảnh và kiểm props còn mỏng | Thêm dữ liệu tùy ý rồi tưởng renderer đã hiểu | C5, O3 |
| PRB-3 | Trial có thể vượt quyền/gate hoặc gây hàm ý sự kiện | Vẽ một bố cục như tư liệu chính xác khi chỉ là minh họa | C5, R-33 |

| ID | Criterion | Check | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Một nguồn dữ liệu thực thi | Native scene/motion bridge giữ vai trò; không duplicated timing | PRB-1 |
| CR-2 | Input hữu hạn, định nghĩa được reject cases | Unknown keys, sai ảnh/alpha/time/profile/operation phải có test | PRB-2 |
| CR-3 | Trial trung thực và có thể tái lập | Asset/version/config/lệnh/export evidence; chưa đạt gate không ghi final | PRB-3 |

## 2. Asset records — extend existing lineage, not a second registry

Giữ VA ID và pictures/asset mappings hiện hành. Thông tin editorial/readiness nằm dossier và layer-plan sidecar được storyboard cột 5/7/8 dẫn. Runtime chỉ nhận thông tin cần để dựng; không tạo bản sao claim ledger trong component.

| Field group | Required data | Where | Actual verification |
| :--- | :--- | :--- | :--- |
| Identity | VA ID, path, hash, version, master/reference IDs | Dossier + existing asset manifest | File/hash thực; không path minh họa như file có sẵn |
| Evidence | T8/khác, claim_refs, role, grounding, forbidden implications, disclosure | Dossier / shot plan | Review nội dung và scene context |
| Rights/readiness | Rights state, produced/QA/planned status, fallback condition | Dossier / dependency table | Không đánh đồng có file với cleared |
| Geometry | Canvas/native dimensions, anchor/pivot normalized, role/order, required alpha | Asset manifest | Decode ảnh và kích thước/alpha thực |
| Coverage | Required source regions, hidden background restoration, overscan envelope | Layer plan | Kiểm extrema và video; tỷ lệ overscan không thay kiểm |
| Reuse | Global/niche/episode scope, period/view/light/identity limitations, parent lineage | Existing asset manifest | Reuse đúng nghĩa, không ngụ ý cùng địa điểm/sự kiện |

Sidecar layer plan là thông tin thiết kế/bằng chứng, không phải timeline engine thứ hai: scene start/end và camera keys vẫn lấy từ cấu hình dựng. Asset sửa phải đổi hash/version và invalidation đúng những preview chịu tác động.

## 3. Mapping to current engine

| Intent | Current entry / symbol | Mapping | Status |
| :--- | :--- | :--- | :--- |
| Frame rate/size/language | project.json composition/lang | 1920×1080, fps24 cho CED VI | Có code/spike, chưa chạy lại CED |
| Asset locations & per-beat split | scenes.json pictures/include; motions[id].assets | Key→file trong project.images; từng cảnh có thể tách thành `scenes/<tên_cảnh>.json` (ví dụ `scenes/SC-1.json` qua `video-scenes-split` hoặc `scenes/S001/scene.json`) nhờ `include` (`VK-99`, EPIC-029F) | Đã có & test (`b12b1851`) |
| Native archive/data | scenes[].layers và fx catalogue | Archive/evidence/map giữ native FX và provenance | Có cơ chế |
| Illustration composition | motions[id].component/alpha/seconds/props | Bridge payload theo resolve_project_motions; `footage-clip` plays motion id | Có cơ chế chung, chưa có component CED tổng quát |
| Native layer order | SCENE_KEYS.layers | Thứ tự list là z-order | Có contract |
| Camera/beat timing | cameras keys; moment resolver; motion seconds | Time scene-relative; fps24 project và bridge thống nhất | Có cơ chế; D/F phải khóa basis thực |
| Sound | scene sfx/music và voice/timed holds hiện có | Audio ở vidkit mixer, component không tự mix | Có cơ chế |
| Profile/evidence enforcement | Dossier + approved component + validation | Không chèn key mới top-level rồi giả engine hỗ trợ | Cần phần kiểm hữu hạn nếu chọn component mới |

Không dùng ví dụ YAML trong attachment làm schema runtime. Không thêm `visual_realization_profile` ở top-level scenes nếu catalogue chưa có; profile/editorial metadata được bind ở hồ sơ và component props có validator riêng, hoặc có thay đổi catalogue được thiết kế/phê duyệt đúng nơi khi cần.

## 4. Bounded rendering treatment proposed for E

**Gap có bằng chứng:** VillageMotionSpikeProps chứa riêng bgVillage/jeep/walkFrames và component hardcode path/timing. Để tác giả mô tả scene mới bằng data mà không viết lại camera/compositing mỗi shot, đề xuất một component nội bộ Remotion `CinematicLayerScene` có đúng các operation cần cho trial. Đây là extension trong engine đã duyệt, không chọn công cụ mới.

**Scope đầu tiên:** ordered image planes; x/y/width; uniform scale, rotation, opacity; camera push/pan; per-plane translation for parallax; optional whole-image state swap; sRGB/straight alpha. Không bone, articulated hierarchy, IK, mesh deform hoặc parent-joint relation. Arbitrary masks/procedural FX không phải yêu cầu triển khai đầu tiên; dùng asset overlay/FX đã có nếu phù hợp. Nếu shot thật cần operation ngoài scope, quay lại D bằng TECH-REQUEST/fallback.

**Không khóa implementation trước creative treatment:** E phải xác nhận trial thực sự cần component mới sau khi F brief/reference/motion intent được bind. Nếu native camera/layers đã đáp ứng cùng kết quả, ưu tiên cấu hình có sẵn và ghi evidence thay vì code. Không sửa Python engine hoặc các module EPIC-029/030/031 chỉ vì thuận tiện.

### 4.1 Proposed component props — not yet executable

- `profileId`: CED-01; `profileVersion`: baseline được chốt.
- `canvas`: lấy width/height của bridge, không nguồn dimension thứ hai.
- `camera`: ordered finite keyframes `{time, x, y, scale}` theo giây scene, tính frame từ fps của bridge; easing hữu hạn linear/smooth.
- `planes`: ordered list `{id, assetKey, x, y, width, opacity, rotation, scale, motionKeys}`; units tọa độ trên canvas tham chiếu 1920×1080, normalize rõ trong component. Mỗi motionKey có time và transform/opacity hữu hạn; không arbitrary CSS/script.
- `stateFrames`: tùy chọn danh sách full-pose assetKey cùng canvas/pivot và mốc đổi. Không key body-part/skeleton hoặc mesh.
- `safeTextBoxes`: chỉ khi component thực sự vẽ text và có kiểm boxes; trial giữ disclosure/text trên native overlay để giảm scope.

Tên field và exact type sẽ được E khóa trong schema component khi giải pháp được chọn; dữ liệu editorial/rights không dùng làm runtime proof. Không có props mẫu được gắn nhãn là đã chạy.

## 5. Technical checks and negative cases

| Case | Expected behavior | Evidence required |
| :--- | :--- | :--- |
| Native RGBA planes + camera/parallax | Composite theo order và giữ alpha/quality qua path | Render 12 giây, start/end/extrema frames và xem video |
| Wrong profile, unknown op/key, nonfinite values, invalid time ordering, empty plane list | Reject trước render; không bỏ key âm thầm | Unit test validator thuần Node |
| Missing assetKey/file hoặc alpha mode sai | Actionable failure; không render ảnh trống như đạt | Bridge/preflight error và sample |
| 24fps config, request hoặc output lệch | Fail consistency | ffprobe + frame count/request |
| Forbidden skeletal payload | Reject keys; code component không chứa phép rig/deform | Test + code review độc lập, không boolean-only |
| Same config/assets | Tính toán cùng frame cho cùng t; cache key thay khi input thay | Determinism tests và cache contract sẵn |
| Plane leaves coverage | Fail preview acceptance hoặc ghi fallback cần duyệt | Extrema masks/visual inspection, không chỉ presence check |
| Texture/edges degrade | Không nghiệm thu dù validation pass | Video inspect và compare composite/master |

**Commands dự kiến sau khi E khóa đường code:** `node --test tools/vidkit/remotion/tests/cinematic-layer-scene.test.mjs`; `npm --prefix tools/vidkit/remotion run typecheck`; test bridge hiện có phù hợp và actual render qua vidkit. Đây là tên test mới dự kiến, chưa tồn tại/chưa chạy. DoR của E phải chỉ rõ source symbols, các file mới và actual commands trước Ready.

## 6. Trial asset/motion brief to lock for F (`D-184`)

Một master wide 16:9 bối cảnh **đồng bằng Nam Bộ phẳng (không đồi núi anime)** nhìn qua hàng rào tre tiền cảnh vào cổng/bốt gác thấp (theo `VA-24b`); không người/xe hành động, không hàm ý kiểm tra/đột kích. Master là tranh T8 bám chuẩn 9 màu & chất liệu báo chí `CED-01`, **ưu tiên truyền trực tiếp tham chiếu vật thật `VA-24b` khi tạo hình**, không phục dựng đúng một ngôi làng được định danh và không tạo địa danh/date giả trên tranh.

Motion economy: background/main landscape + bốt gác thấp có thể gộp; fence + bụi tre foreground độc lập để tạo parallax; chỉ tách sky/distant plane nếu depth motion cần và recomposition vẫn đạt. Không yêu cầu 6 layer theo số lượng vật thể. Camera chậm, displacement đủ thấy depth nhưng không lộ nền; config endpoints khóa sau master chọn. Sound là ambience minh họa đã có quyền, không gunfire/footstep implied event. Nhãn “Minh họa nghệ thuật” được dựng riêng bằng `source-tag` không hộp/không fade (`E`).

File đích: worktree `wip/amn13`, thư mục video `who-controlled-the-village/long/vi/preview/ced01-scene/` và dự án `who-controlled-the-village/produce/VP-025_vi/`. Master/plates/cutouts giữ dưới 50 MiB mỗi file và độ phân giải gốc `>= 1920×1080` (+ overscan).

## 6.1 Trial envelope — sau VP-025_vi & D-184

- **Narrative anchor:** F-04 của `who-controlled-the-village/02_SOURCE_DOSSIER.md`, nguồn SRC-444, đoạn 4–6: báo cáo nêu thiếu quân và chính sách cấm lực lượng chính quy di chuyển sau tối. Tranh không được tự chứng minh bố trí ấp hay hoạt động diễn ra tại một địa điểm cụ thể.
- **Shot kỹ thuật:** 12.0 giây, 1920×1080, 24 fps (288 khung); không lời, không người, không hành động; bờ rào tiền cảnh tách khỏi mặt đất/cổng gác thấp (`VA-24b`). Timing silence/SRT vẫn chỉ là neo kỹ thuật 12s chưa ghép thoại.
- **Camera envelope:** push chậm (ví dụ w1920→1820 trên bản native `>= 1920×1080` + overscan), foreground dịch chuyển ngang vừa đủ parallax (≤ 2% chiều rộng khung); kiểm đầu, giữa, cuối và toàn video.
- **Source/reference:** đã kiểm `VA-24b` (`6s`, `14s`) là cổng/chốt thấp và hàng rào, không có tháp canh cao (`§8`). Dùng trực tiếp khung `VA-24b` làm ảnh tham chiếu vật thật theo `D-184`. Bản thử đầu `VP-025_vi` (`1672×941`) còn anime & thấp hơn 1080p nên F sẽ tạo lại bộ master/plates đạt chuẩn.
- **Đối chiếu master:** khi ghép tại frame gốc phải giữ vị trí tiêu điểm, đường chân trời, tỷ lệ và hướng sáng; kiểm pixel/biên thủ công trên composite, alpha trên nền sáng/tối, vùng lộ khi camera di chuyển và xem video thật. Sai khác có chủ ý phải ghi rõ.
- **Âm thanh:** ambience minh họa (`BGM-19` hoặc ambience stock có quyền); không bước chân, súng hoặc âm thanh hàm ý sự kiện chưa được chứng minh. Nhãn T8 dùng dòng chú thích nhỏ gọn cố định `0.0s → end`.

## 7. Handoff and locked DoR for E and F (`D-184`)

**Điều kiện D-181 & Bàn giao Phase 2 ([D-184](../../../../Decisions/D-184_ced01-master-look-disclosure-and-phase2-handoff.md)):** Owner đã mở khóa `E/F/G` dùng playbook `C` và bộ `vidkit` hiện có (`include` `VK-99`, `video-storyboard --scenes` `VK-101`, `--json` `VK-100`). Thực nghiệm `VP-025_vi` cho thấy native `pan-and-tilt-reveal` + `transparent: true` + dual `cameras` đã dựng được 2-plane parallax (`1920×1080 @ 24 fps`), **không cần thêm `CinematicLayerScene` trong Phase 2**. Hai khóa DoR cụ thể cho `E` và `F`:
1. **Khóa kỹ thuật cho `EPIC-032E` (Disclosure T8 gọn cố định, `D-184`):**
   - Kiểm tra code cho thấy `source-tag` (`SourceTag` trong `tools/vidkit/vidkit/fx/impl/source_tag.py`) đang cố định `edge=0.3` (mờ ở `0.0s` và `11.9s`) và luôn vẽ hộp nền khi `theme.panel_opacity > 0`; trong khi `info-card` cũng cố định `edge=0.45`, còn `scene.source` (`SourceLineLayer`) không đáp ứng `AiDisclosureRule` (`tools/vidkit/vidkit/qa/impl/ai_disclosure_rule.py` bắt buộc `source-tag` cho ảnh AI).
   - **Giải pháp khóa cho `E`:** mở rộng `source-tag` theo đúng mẫu ``info-card`/09/10` bằng hai tham số tùy chọn giữ tương thích ngược 100%: `panel: bool = True` (khi `False`, vẽ dòng chữ gọn có viền không hộp nền) và `edge: float = 0.3` (khi `0.0`, `amount(t) == 1.0` suốt `0.0s → end`, không fade). Cập nhật chính xác các symbol: `tools/vidkit/vidkit/fx/impl/source_tag.py` (`SourceTag`), `tools/vidkit/vidkit/project/models/caption_layer_specs.py` (`SourceTagLayerSpec`), `tools/vidkit/vidkit/project/impl/caption_factories.py` (`SourceTagFactory`), `tools/vidkit/vidkit/project/models/fx_keys_rich.py` (`source-tag`), sinh lại `tools/vidkit/docs/fx/KEYS.md` và `tools/vidkit/docs/schema/*.schema.json`.
   - **Lệnh kiểm cho `E`:** `python -m unittest tests.unit.fx.test_source_tag_dateline tests.module.fx.test_source_tag_dateline tests.module.qa.test_lint_rules tests.module.project.test_scene_key_catalogue tests.module.project.test_scene_schema tests.module.architecture.test_classes tests.module.architecture.test_dependencies -v` (kiểm `source-tag` `panel=False, edge=0.0` giữ đục 100% tại `t=0.0` và `t=end`, không vẽ hộp nền, vẫn qua `AiDisclosureRule`).
2. **Khóa thực thi cho `EPIC-032F` (Làm lại cảnh thử `VP-025_vi` trên `wip/amn13`):**
   - Tạo lại `KF_gate_v002` + `BG_gate_clean_v002` + `FG_bamboo_v002` **độ phân giải gốc `>= 1920×1080` (+ overscan)**, **ưu tiên truyền ảnh tham chiếu `VA-24b` (`REF_VA24b_*.png`)**, bám đúng bảng màu/chất liệu `CED-01` và địa hình đồng bằng Nam Bộ phẳng.
   - Tách cảnh con bằng `include` (`scenes/SC-1.json`, `VK-99`), đặt `source-tag` với `"panel": false, "edge": 0.0`, dựng lại `CED01_gate_12s_sample.mp4` (`24 fps`), chạy `video-review --json` và kiểm các khung `0.0s`, `6.0s`, `12.0s` + toàn video/audio ở `G`.

**Creative dependency tìm được:** Bản VI 05_SCRIPT hiện Draft, shared Blueprint đang EN. Trước mở pilot dài I vẫn cần xác định scope revalidation của hướng VI CED ở HG-1; không dùng D-183/D-184 để ký sẵn `HG-2`/`HG-3`.

**Next:** Sau khi review độc lập `C/D` PASS, thực thi ngay `E` trên `main`, rồi `F` và `G` trên `wip/amn13`.

## 8. Actual trial baseline 1 — 2026-11-29 (technical proof trước `D-184`)

Theo yêu cầu Owner tiếp tục và dựng thử, đã lưu phần kế hoạch ở commit `03e87499` và fast-forward worktree `wip/amn13` từ main. Trial artifacts nằm tại `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/who-controlled-the-village/long/vi/preview/ced01-scene/` và dự án tạo bằng `video-new` tại `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/who-controlled-the-village/produce/VP-025_vi/`.

Reference thực: VA-24b từ `the-fence-around-the-village/assets/clips/VA-24b_NARA_652988_hamlet-gate-watchtower.mp4`, khung 6 và 14 giây. Đã xem reference: chi tiết là cổng/chốt thấp và hàng rào, không xác minh được tháp cao. Vì vậy master dùng guard shelter thấp; minh họa khái quát, không gán chính xác cho một ấp Long An.

Ba generation call thành công: master; inpaint clean background; extract foreground RGBA. Native 1672×941, cùng canvas; alpha foreground 0..255. Assets không tự là chứng cứ. Không phát sinh dịch vụ/model/paid plan mới; chi phí generation chưa đo.

**Mapping đã chạy:** `scenes.SC-1.cameras.bg` và `.fg` gắn pictures; hai `pan-and-tilt-reveal`, lớp fg `transparent:true`, cùng span `[0,end]`. Camera bg x836→848, y470.5, w1600→1540; fg x836→820, y470.5, w1600→1510; keys t0→12 giây. Nhạc BGM-19; silence/SRT là timing anchor, không có lời dẫn. Native source label `source-tag` có text “Minh họa nghệ thuật · Thử nghiệm CED-01”.

`video-build --quality sample --workers 2 --json` hoàn tất 57.24 giây; ffprobe xác nhận 1920×1080, 24 fps, 288 khung, 12.0 giây, có audio; 2,237,383 bytes. Dùng native vidkit hiện có, chưa cần CinematicLayerScene mới. Đề xuất component §4 chỉ giữ làm phương án nếu scene khác chứng minh gap.

**Giới hạn:** Native source thấp hơn 1080p, output sample có upscale; chưa được coi đạt final resolution. Đã xem một khung giữa, chưa review toàn motion hoặc nghe mix. Master/layer registration cần review tiếp. C/D và E/F không tự hoàn thành chỉ vì build thành công.

**Next:** Review độc lập contract và actual sample; khóa contract E/F từ file cấu hình thực. Giữ mọi tiêu chí chưa được kiểm là chưa đạt.
