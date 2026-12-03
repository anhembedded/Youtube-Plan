# CED-01 — Audit phương pháp, khả năng dựng và điểm bàn giao

**Version:** 0.1 — 2026-11-29
**Status:** Audit nội bộ; chưa phải chuẩn sản xuất đã khóa. Phạm vi theo D-182 / EPIC-032A.

## At a glance

**Kết luận:** Có thể kế thừa engine Hybrid và Master Scene First. Không có bằng chứng cần xây engine mới. Phần cần đầu tư là phương pháp tạo asset CED-01 có thể lặp lại, contract của một shot nhiều layer, kiểm định profile và đồng bộ taxonomy/disclosure. Một spike cũ chưa chứng minh mỹ thuật mới hoặc chi phí làm cả tập.

**Đã kiểm trực tiếp (SRC-524):** Code/contract liên quan, MP4 spike cũ có thật `1920×1080`, `24/1 fps`, `30.000000 s`, có audio; 17 asset trong manifest đều có file, 15 file có alpha biến thiên thật. Không chạy render/generation mới và không dùng alpha extrema để kết luận mép cắt đẹp.

**Chưa làm:** T8 chưa ban hành, chưa có scene/pilot CED-01 mới; chưa xác nhận tính sẵn sàng toàn tập. Next: B thiết kế chính xác các thay đổi cần Owner quyết, C phương pháp/craft, D mapping thực thi.

## 1. Evidence and boundaries

Nguồn đọc và số đo: [SRC-524 — baseline, hashes, metadata và alpha](../../../../Evidence/SRC-524.txt). Danh mục có SHA256 của 33 tệp chính tại thời điểm audit, HEAD và trạng thái working tree; các thay đổi EPIC-029/030/031 đang được làm đồng thời nên phải đọc lại source trước khi triển khai. Số đo mới chỉ thuộc metadata/alpha của **spike cũ**, không phải benchmark CED-01.

Quyết định ràng buộc: [D-181_ced01-cinematic-editorial-2d-and-pilot-target.md](../../../../Decisions/D-181_ced01-cinematic-editorial-2d-and-pilot-target.md), [D-175_amn13-vi-hybrid-vidkit-remotion-motion-comic.md](../../../../Decisions/D-175_amn13-vi-hybrid-vidkit-remotion-motion-comic.md), [D-182_ced01-production-method-epic-scope.md](../../../../Decisions/D-182_ced01-production-method-epic-scope.md). Đề bài do Owner gửi: SRC-523; các ví dụ layer/schema, B01–B03/62.8 giây chưa phải file hoặc timing VI đã chốt.

| ID | Problem | Failure mode | Trace |
| :--- | :--- | :--- | :--- |
| PRB-1 | Khả năng kỹ thuật và kinh nghiệm đã có chưa được tách khỏi nhu cầu mới | Dựng lại hạ tầng hoặc gọi một mẫu cũ là bằng chứng của chuẩn mới | O3, AC4 |
| PRB-2 | Tranh mới không có loại được mô tả nhất quán trong chuỗi bằng chứng | Dùng T2/T5 vượt định nghĩa hoặc T8 bị bỏ qua trên trang review | C5, R-8, R-33 |
| PRB-3 | Ghép và chuyển động có thể làm lộ thiếu asset hoặc sai ý nghĩa | Khen từng PNG mà không xem composite, motion, âm thanh | O2, AC3, R-18, R-35 |

| ID | Criterion | Observable check | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Kết luận đúng mức bằng chứng | Tách policy, source inspected, prior artifact, test chưa chạy và unknown | PRB-1 |
| CR-2 | Có owner và phép kiểm cho từng gap | Mỗi hàng capability chỉ ra task nhận và verification cần có | PRB-2, PRB-3 |
| CR-3 | Không mở rộng vượt scope | Không đổi code/live rule trong audit; giữ EN archive-only, 8 tầng/5 role/10 trường | PRB-1, PRB-2 |

## 2. Capability inventory

Các kết luận bên dưới là **Fact từ source/metadata trong SRC-524** hoặc đánh dấu Unknown; “có code” không đồng nghĩa đã thử mọi treatment.

| Capability | Evidence / exact scope | Verdict | Next owner / proof needed |
| :--- | :--- | :--- | :--- |
| Realization profile và skeletal-free | CED-01 §0/8; D-181 §3.1 | Policy đã accepted; mỹ thuật sản xuất còn proposed | B giữ policy, không tạo bộ cấm khung xương thứ hai |
| Master-first, reference và anchor | Art Bible spike §3; assets_manifest.json | Đã có phương pháp tiền thân, không phải khoảng trống hoàn toàn | C mở rộng thành extract/inpaint/outpaint/regenerate và route reuse, thử bằng F |
| Nhiều layer, z-order, opacity, transform | `VillageMotionSpike.tsx`, DOM order, các nhóm world/foreground, opacity, CSS transform | Có source và prior MP4 | E/F kiểm lại scene CED-01; không xây compositor thứ hai |
| Camera và parallax | `VillageMotionSpike` camera tại khoảng 111–124, background/sky/foreground có hệ số khác nhau | Có implementation riêng cho cảnh làng, không phải scene schema tổng quát | D xác định phần cần dữ liệu hóa; E chỉ mở rộng khi thực sự cản scene |
| Whole-pose swap | `VillageMotionSpike` activeWalkIdx và `walkFrames.slice(0,4)` | Có 4 pose swap; timing/path cố định trong code | Không bê yêu cầu walk-cycle thành mặc định cho CED; pose nguyên vẹn khi cần |
| Procedural light/smoke/dust | GroundShadow/Smoke/Dust và lamp group trong component | Có code chuyên cảnh | C recipe hóa phần cần, E/F thử tính tương thích phong cách mới |
| Mask và occlusion | CSS maskImage của sky; fence đặt sau actor; thứ tự DOM | Có ví dụ mask/occlusion cụ thể | Chưa chứng minh arbitrary mask contract; D khóa hỗ trợ cần dùng |
| RGBA bridge | `motion_bridge.resolve_project_motions`, alpha opaque/straight_rgba; `footage-clip` transparent | Có contract và code | E/F kiểm transparency/composite, không dùng boolean để thay actual alpha |
| Generic scene input hiện có | `scene_keys.TOP_KEYS/SCENE_KEYS`, `SceneFileReader.read` | Có pictures/clips/motions/cameras/layers, lớp từ dưới lên trên | D ưu tiên mapping vào các chỗ này, không YAML trung gian mới |
| Props cho minh họa | `VillageMotionSpikeProps` (schema.ts 164–184) là bgVillage/jeep/walkFrames; JS validateBridgeInput chỉ validateBasicBridge và map-specific | Chưa có contract CED tổng quát trong các symbol đã đọc | D thiết kế scope hữu hạn; không tuyên bố generic layered renderer đã có |
| Profile/provenance và skeletal enforcement | Allowed motion keys hiện tại chỉ component/alpha/seconds/props/assets | Chưa có enforcement CED trong các điểm đã kiểm | B/D định nghĩa; E kiểm dữ liệu và code approved. `skeletal_animation:false` tự nó không chứng minh |
| Tách nền | video-cutout CLI, CutoutSettings/CutoutReport/Cutout, EPIC-024 | Có công cụ/model/report | Không mặc định model hợp mọi tranh hoặc mọi nền; F xem mép thật |
| Inpaint/outpaint/regenerate | Không nằm trong CLI asset contract đã đọc; đề bài mô tả phương pháp | Chưa xác minh cách thực hiện/cost cho CED-01 | C chỉ rõ thao tác và đầu vào/reference; F ghi artifact/lượt gen/sửa |
| Alpha/anchor registry | Manifest spike chứa role/size/alpha/anchor, có file thật | 17/17 file; 15 file alpha không đục hoàn toàn | D kế thừa field có ích, thêm role/reuse/provenance/coverage theo nhu cầu |
| Preview chưa có voice | `StandardStoryboardCommand.run`, SilentAudioPlanner (EPIC-031) | Có source đang làm trong working tree; README epic ghi Done | Không gọi ảnh storyboard không tiếng là moving preview có sound; D/E đọc lại baseline trước dùng |
| Catalogue/schema/includes | scene_keys, scene_schema, check_keys, resolve_includes (EPIC-029) | Có code và danh mục đang thay đổi | D/E dùng contract hiện có, phối hợp thay vì làm song song |
| Sound/timing | WORKFLOW-05/06/08, project/scenes của VP-901_vi | Có 4 lớp audio, silence, relative anchors và mixing | VI timing/lời chưa được đo/chốt cho slice; F/I ghi basis |
| Readiness mới | TASK-019, CED-01 §14 | Chưa có 5 mẫu/2 motion tests của chuẩn mới trong epic này | F rồi I, J; không lấy spike 30 giây để đóng TASK-019 |

## 3. Governance and parser impact

| Surface | Exact finding | Minimum change proposed | Owner |
| :--- | :--- | :--- | :--- |
| Layer 0 và template niche | RED-04/niche checklist chỉ T1–T6 được dùng; T7 cấm. VI có ngoại lệ tranh nhưng không định nghĩa T8 đồng bộ | B thiết kế phân loại, H cập nhật sau duyệt; không sửa Hiến pháp dự án | B/H |
| Layer 2 + dossier | RULE-02-VISUAL-CLASSES, procedure/QG2-CRIT và template Section 3 giới hạn T1–T6 | Thêm T8 rõ non-evidentiary, provenance/grounding/rights/readiness riêng | B/H |
| Layer 3 | Module 4 đã có visual identity/asset feasibility; ACTIVE_DIRECTING_PROFILE là Short/Long | Bind realization profile/version riêng, không chiếm format variable | B/H |
| Layer 4 + template | Procedure 3.8 chỉ nêu planned T4/T5; template Visual Anchor giới hạn T1–T6 | Đây là defect bàn giao cụ thể: mở rộng các biểu diễn được duyệt, giữ nguyên 8 cột/beat/evidence | B/H |
| Layer 5 | Đã tách calculated/proxy/configured timing và visual anchors | Không viết lại narration hoặc voice policy; dùng contract timing hiện hành | D/I |
| Layer 6 + template | 10 trường; cột 5/7/8 chứa content/motion/asset. Có dependency/fallback và moving preview | Bổ sung reference layer plan/profile; giữ 10 trường và escaped pipe | C/D/H |
| HTML parser | `.agents/skills/write-storyboard/scripts/storyboard_html.py::parse_shots` dùng vị trí 10 trường; dòng 261 nhận `T[1-7]-[A-Z-]+` | Cần hỗ trợ T8 khi đã duyệt; hiện T8 bị bỏ qua khi dựng badge, không phải validator đầy đủ | H |
| Craft và stock checks | craft_signals nhập parser HTML; check_stock chỉ kiểm mã FX/SFX/BGM/OUTRO tồn tại/declared-new | Không coi hai check này chứng minh alpha, rights hay T8. Tránh thêm logic trùng vào stock | H/E |
| Layer 7 + template | IDEA-LEVEL và 5 role có sẵn; rights audit T1–T6; 07_REVIEW_REPORT.template dòng59/94 lặp enum cũ | Mở rộng lens/completeness/illustration implication, không thêm role/gate | B/H |
| Layer 8 | Scene-first + fidelity đã có; QG8-CRIT-1 ghi 30 fps; template 08_FINAL_QC dòng 25 và 69 lặp 30 fps | Scoped profile fps cần xử lý với D-181 24 fps; thêm actual layer/motion QA | B/H |
| Hướng dẫn thực thi | build-evidence-ledger ghi T1–T6 ở diagram/step4; review-preproduction step3/4 ghi T1–T7/T1–T6 | Đồng bộ cùng taxonomy; hai Mermaid thay đổi phải render lại trước áp dụng | B/H |
| Gate index | QUALITY_GATES_QG0_TO_QG8 chủ yếu dẫn workflow; không thấy enum T1–T6 hoặc fps trực tiếp khi tìm | Kiểm tính khớp sau thay workflow, không tự nhân đôi checklist | H |
| Channel references | Best-Practice-Visuals là chuẩn EN; Channel-vi kế thừa CED-01 nhưng còn hướng dẫn Polaroid/comic compositor cũ | Giữ benchmark EN theo EN; xác nhận phần VI phù hợp profile mới trước áp dụng | C/H |

## 4. What the existing spike actually proves

**Fact mới (SRC-524):** ffprobe đọc được video/audio và 30 giây ở 24 fps của VP-901_vi. Đọc alpha của 17 asset gốc: 15 có vùng không đục hoàn toàn; không missing file. Có kiểm tra source chứ không xem lại toàn video và không nghiệm thu scene cũ bằng mắt trong task này.

**Bằng chứng lịch sử:** 04_SPIKE_EVALUATION ghi khoảng 62 phút cho pipeline, không tính giờ Owner gen 15 ảnh; 162.32 giây render và quota/attempt có ghi. Đây là kết quả được lưu của spike Ligne-Claire, không phải giờ lao động hiện tại, chi phí đầy đủ hoặc dự báo cho CED-01.

**Không được suy ra:** CED master hợp thẩm mỹ; không halo/checkerboard; nền kín qua toàn camera path; reuse đúng lịch sử; texture không flicker; xem toàn tập tốt; chi phí bền vững trong C3. Các điểm này cần F/G/I/J.

## 5. Pipeline handoff from the Owner and remaining inputs

SRC-523 chứa **đề bài pipeline đã nhận**: master frame → motion plan → decomposition → asset route/preparation → composite → motion/sound → QA → sequence. Vì vậy không cần yêu cầu Owner gửi lại một mô tả pipeline chung.

Đề bài đó chưa phải **execution-ready handoff** của D-181: còn phải khóa reference/master được chọn, shot/motion/coverage, nguồn hình lịch sử và rights, ngữ liệu/voice basis VI, số lượt/chi phí được phép, contract thực thi và rule changes. A ghi nhận receipt; D chỉ gỡ prerequisite E/F khi các đầu vào cụ thể được ghi evidence. Không tự coi ảnh minh họa trong attachment đã có file dùng được.

| Input | Available | Remaining check / owner |
| :--- | :--- | :--- |
| CED style/palette/policy | CED-01 proposed + D-181 accepted philosophy | Scene/master và reference thực tế chưa chọn; F thử sau khi profile/brief đủ |
| Script nguồn | who-controlled-the-village/long/en/05_SCRIPT.md QG-5 Pass | VI đoạn được chọn phải chuyển thể/chốt; không đổi EN |
| Passage | B01–B03 được đề xuất | D/I chọn theo rủi ro, không khóa 62.8 giây thành timing VI |
| Illustration integrity | T8 candidate trong đề bài | B trình định nghĩa + negative cases; Owner quyết trước enactment |
| Frame rate | D-181/CED 24; workflow08 criterion 30 | B trình scoped precedence rõ ràng trước sửa enforcement |
| New-method cost/time | Chưa đo | F/I ghi riêng thao tác/chờ/generation/render và khoản Unknown |

## 6. Precise handoff B–D

| Task | Required inputs / exact scope | Deliverable | Stop / exit |
| :--- | :--- | :--- | :--- |
| B | D-181 §3, CED §0/8/10/12/14; workflow02 RULE-02-VISUAL-CLASSES; workflow06 RULE-06-VISUAL-INTEGRITY; workflow07 RED-LINES/IDEA-LEVEL; workflow08 QG8-CRIT-1; template08 dòng25/69; template07 dòng59/94; workflow04 procedure3.8/template04 Visual Anchor; niche RED-03/04; parser parse_shots + T[1-7] badge | Thiết kế T8/disclosure/provenance, profile binding, fps precedence và danh mục tác động | Không enforce T8 chưa duyệt; giữ độc lập các trạng thái rights/readiness |
| C | Art Bible spike §3; CED §1–11; SRC-523 phần master-first/routes/reuse; audit §2/4/5 | Hướng dẫn asset và playbook đủ thao tác, chống lệch master, QA/fallback/repair limit | Chỉ draft methodology cho tới có thử thật; không làm thư viện rộng |
| D | scene_keys TOP/SCENE/CAMERA; motion_bridge allowed keys + resolve_project_motions; schema.ts BridgeInputProps/VillageMotionSpikeProps; layoutMath validateBridgeInput; audit §2/3/5 | Mapping asset/scene → cấu hình hiện có; gap hữu hạn và contract E/F với phép kiểm | Không lấy generic TypeScript props làm validation; không tạo engine/format trung gian |

## 7. Options, recommendation and what would change it

| Option | Benefit | Cost / contrary evidence | Recommendation |
| :--- | :--- | :--- | :--- |
| SL-1 / OPT-A — reuse bridge + targeted methods/contracts | Ít churn; code và MP4 đã có | Component spike hardcode, chưa phải CED generic | Đề xuất trong phạm vi D-182 |
| SL-2 / OPT-B — chỉ dùng scene spike như template cho mọi shot | Nhanh ở một cảnh giống làng | Layout, assets, thời gian, màu đều chuyên cảnh | Chỉ tham khảo, không ép mọi shot theo cảnh cũ |
| SL-3 / OPT-C — dựng engine mới | Có thể mở rộng tự do | Chưa có gap chứng minh, vượt engine decision D-175 | Không mở trong epic |

Không cần khảo sát thuê ngoài hoặc dịch vụ AI mới để kết luận audit repo; lựa chọn đó chưa được giao và chưa có blocker cần thêm nhà cung cấp. Nếu D/F chứng minh bridge hiện có không thực hiện được treatment đã duyệt trong nguồn lực, ghi bằng chứng và trình lại lựa chọn cụ thể, không tự đổi engine.

## 8. Verification and next step

A có inventory, impact map và đầu vào B–D; mọi unknown nêu phép kiểm và nơi nhận. Review độc lập phải đối chiếu source với kết luận trước đóng task. Guard kỹ thuật không chứng minh craft hoặc independence.

**Next:** B thiết kế quy định/profile để Owner xem bản cụ thể; C/D chỉ mở khi dependency và contract được khóa. F/I mới kiểm phim, J mới đưa verdict readiness. Không qua Gate 3 ngách chỉ từ audit này.
