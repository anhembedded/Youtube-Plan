# CED-01 — Contract asset, scene và phép thử đầu tiên

**Version:** 0.1 — 2026-11-29
**Status:** Design proposal; chưa là schema/capability đã chạy. EPIC-032D dùng đầu ra C và [audit](CED-01_Production-Method-Audit.md).
**Authority:** D-181/D-182/D-183. Engine vẫn là Hybrid vidkit + Remotion VK-91.

## At a glance

Dùng `project.json` + `scenes.json` hiện có. Các lớp native tiếp tục trong `scenes[].layers` theo thứ tự dưới→trên. Cảnh illustration nhiều plane dùng `motions` và FX-17 qua bridge hiện có; chỉ thêm component hữu hạn nếu cần cho treatment được chốt. Không tạo animation engine, registry hoặc YAML timeline thứ hai.

**Trial đề xuất:** Một cảnh không lời 12 giây, camera push chậm nhìn qua fence vào watchtower/rural landscape, có hai hoặc ba plane thật và sound minh họa. Đây là technical preview của treatment, không phải bản final hoặc khẳng định một sự kiện ở Long An đã được quay lại. Chưa tạo ảnh/MP4.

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
| Asset locations | scenes.json pictures; motions[id].assets | Key→file trong project.images; hash vào bridge/cache | Có cơ chế |
| Native archive/data | scenes[].layers và fx catalogue | Archive/evidence/map giữ native FX và provenance | Có cơ chế |
| Illustration composition | motions[id].component/alpha/seconds/props | Bridge payload theo resolve_project_motions; FX-17 plays motion id | Có cơ chế chung, chưa có component CED tổng quát |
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

## 6. Trial asset/motion brief to lock before F

Một master wide 16:9 nhìn qua fence vào tower/rural setting; không người/xe hành động, không hàm ý kiểm tra/đột kích. Master là tranh T8, không phục dựng đúng một ngôi làng được định danh. Period detail phải dựa reference trong dossier; không tạo địa danh/date giả trên tranh.

Motion economy: background/main landscape+tower có thể gộp; fence foreground độc lập để tạo parallax; chỉ tách sky/distant plane nếu depth motion cần và recomposition vẫn đạt. Không yêu cầu 6 layer theo số lượng vật thể. Camera chậm, displacement đủ thấy depth nhưng không lộ nền; config endpoints khóa sau master chọn. Sound là ambience minh họa đã có quyền, không gunfire/footstep implied event. Nhãn “Minh họa nghệ thuật” được dựng riêng.

File đích sau khi đủ điều kiện: video folder AMN-13 trong worktree wip/amn13, `long/vi/preview/ced01-scene/` và project VP mới được cấp từ index lúc thực hiện. Master/plates/cutouts giữ dưới 50 MiB mỗi file. Chưa cấp asset/VP ID giả như đã tồn tại.

## 6.1 Candidate test envelope — đề xuất, chưa khóa production

- **Narrative anchor:** F-04 của `who-controlled-the-village/02_SOURCE_DOSSIER.md`, nguồn SRC-444, đoạn 4–6: báo cáo nêu thiếu quân và chính sách cấm lực lượng chính quy di chuyển sau tối. Tranh không được tự chứng minh bố trí ấp hay hoạt động diễn ra tại một địa điểm cụ thể.
- **Shot kỹ thuật:** 12.0 giây, 1920×1080, 24 fps (288 khung); không lời, không người, không hành động; bờ rào tiền cảnh tách khỏi mặt đất/chòi canh; nền trời chỉ tách khi cần. Đây là thông số thử đề xuất, không phải timing đã chốt theo narration VI.
- **Camera envelope đề xuất:** push 1.00→1.04, fence lệch ngang tối đa 2% chiều rộng khung; kiểm đầu, giữa, cuối và toàn video. Ghi lại thông số sau khi master và khả năng engine được khóa.
- **Source/reference:** dossier có VA-17/18, VA-24 là tư liệu bối cảnh; phải kiểm file gốc, quyền và phạm vi ảnh từng VA trước khi dùng làm reference. Không gán chúng là hình của ấp cụ thể khi record không chứng minh. Master và các PNG layer chưa tồn tại.
- **Đối chiếu master:** khi ghép tại frame gốc phải giữ vị trí tiêu điểm, đường chân trời, tỷ lệ và hướng sáng; kiểm pixel/biên thủ công trên composite, alpha trên nền sáng/tối, vùng lộ khi camera di chuyển và xem video thật. Sai khác có chủ ý phải ghi rõ.
- **Âm thanh:** ambience minh họa từ stock có quyền, chọn mã sau kiểm; không bước chân, súng hoặc âm thanh hàm ý một sự kiện chưa được chứng minh. Nhãn T8 dựng riêng.

Cảnh là ứng viên thử kỹ thuật. Không được đánh dấu E/F Ready cho tới khi ghi evidence bàn giao theo D-181, reference và asset thực được chọn, kiểm track VI và contract chính xác; không biến các thông số đề xuất này thành kết quả đã đo.

## 7. Handoff and blockers

**Điều kiện D-181:** Ghi bằng chứng bàn giao pipeline Tầng 5 → 6 và các đầu vào đã khóa trước mở E/F. SRC-523 là đề bài đã nhận; D-182/D-183 chốt phạm vi và định nghĩa. Chỉ ghi đầy đủ khi asset, reference và cấu hình thực đã có.

**Design/implementation boundary:** Mapping và giới hạn đã rõ; E chưa Ready khi creative brief chưa bind và chưa có exact schema/test baseline. Không gọi việc chưa chọn renderer treatment là “capability missing”.

**Creative dependency tìm được:** Bản VI 05_SCRIPT hiện Draft, shared Blueprint đang EN. Trước mở I cần xác định scope revalidation của hướng VI CED ở HG-1; script VI theo bản EN F+ cần kiểm lại. Trước F, trial visual brief phải đúng hướng đã duyệt hoặc được ghi rõ là technical sample không phải pre-production pass của cả phim. Không dùng approval epic hoặc D-183 để ký sẵn gate nội dung.

**Next:** Review độc lập C/D; khóa visual pilot brief/variant theo gate hiện hữu; rồi làm Ready contract E/F với exact symbols/assets/timing đã chốt. Chưa có generation/render hoặc final build từ tài liệu này.

## 8. Actual trial — 2026-11-29

Theo yêu cầu Owner tiếp tục và dựng thử, đã lưu phần kế hoạch ở commit `03e87499` và fast-forward worktree `wip/amn13` từ main. Trial artifacts nằm tại `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/who-controlled-the-village/long/vi/preview/ced01-scene/` của worktree, dự án tạo bằng video-new: `produce/VP-025_vi`.

Reference thực: VA-24b từ `the-fence-around-the-village/assets/clips/VA-24b_NARA_652988_hamlet-gate-watchtower.mp4`, khung 6 và 14 giây. Đã xem reference: chi tiết là cổng/chốt thấp và hàng rào, không xác minh được tháp cao. Vì vậy master dùng guard shelter thấp; minh họa khái quát, không gán chính xác cho một ấp Long An.

Ba generation call thành công: master; inpaint clean background; extract foreground RGBA. Native 1672×941, cùng canvas; alpha foreground 0..255. Assets không tự là chứng cứ. Không phát sinh dịch vụ/model/paid plan mới; chi phí generation chưa đo.

**Mapping đã chạy:** `scenes.SC-1.cameras.bg` và `.fg` gắn pictures; hai `FX-02`, lớp fg `transparent:true`, cùng span `[0,end]`. Camera bg x836→848, y470.5, w1600→1540; fg x836→820, y470.5, w1600→1510; keys t0→12 giây. Nhạc BGM-19; silence/SRT là timing anchor, không có lời dẫn. Native source label FX-19 có text “Minh họa nghệ thuật · Thử nghiệm CED-01”.

`video-build --quality sample --workers 2 --json` hoàn tất 57.24 giây; ffprobe xác nhận 1920×1080, 24 fps, 288 khung, 12.0 giây, có audio; 2,237,383 bytes. Dùng native vidkit hiện có, chưa cần CinematicLayerScene mới. Đề xuất component §4 chỉ giữ làm phương án nếu scene khác chứng minh gap.

**Giới hạn:** Native source thấp hơn 1080p, output sample có upscale; chưa được coi đạt final resolution. Đã xem một khung giữa, chưa review toàn motion hoặc nghe mix. Master/layer registration cần review tiếp. C/D và E/F không tự hoàn thành chỉ vì build thành công.

**Next:** Review độc lập contract và actual sample; khóa contract E/F từ file cấu hình thực. Giữ mọi tiêu chí chưa được kiểm là chưa đạt.
