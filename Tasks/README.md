# Tasks — Bảng theo dõi công việc (The Board)

Toàn bộ công việc của dự án YouTube Plan: các proposal chờ phê duyệt, các Epic và các Standalone Task. Mỗi dòng đại diện cho một hạng mục; chi tiết xem tại file liên kết. Cập nhật đồng bộ trong cùng commit với công việc được thực hiện.

Quy định tổ chức công việc (cấu trúc thư mục, quy tắc đặt ID, quy trình ra quyết định): xem [PRO-001](proposal/PRO-001.md). Toàn bộ tài liệu dự án (Charter, Gates, Risks, Decisions) được lập chỉ mục tại [Docs/README.md](../Docs/README.md).

## Proposals

| Id | Proposal | Status | Decided |
| :--- | :--- | :--- | :--- |
| [PRO-001](proposal/PRO-001.md) | Thống nhất quy trình quản lý dự án cho repository này | ✅ Accepted | 2026-10-29 |
| [PRO-002](proposal/PRO-002.md) | Một hệ vận hành dự án cho mô hình trợ lý thực thi, owner định hướng và giám sát | ✅ Accepted | 2026-11-04 |
| [PRO-003](proposal/PRO-003.md) | Bản sắc hình ảnh riêng của kênh Objects of Asia trong bộ công cụ dựng video | ✅ Accepted | 2026-11-15 |
| [PRO-004](proposal/PRO-004.md) | Đánh giá và đề xuất bản sắc hình ảnh cho ngách AMN-13 (Where They Stood) | ✅ Accepted (trừ câu 4) | 2026-11-15 |
| [PRO-005](proposal/PRO-005.md) | Cải thiện bộ công cụ vidkit sau lần dựng video dài đầu tiên (9 mục, hai đợt) | 🟡 Proposed | 2026-11-18 |
| [PRO-006](proposal/PRO-006.md) | Ba cải tiến vidkit cho phim tài liệu chiến tranh dài: bản đồ nền tối, clip nhỏ ở góc khung, gạch chân và làm nổi bật trên tài liệu | ✅ Accepted | 2026-11-19 |
| [PRO-007](proposal/PRO-007.md) | Pipeline animation cho sơ đồ và thẻ thông tin (HTML5/SVG/GSAP hoặc Remotion ghép vào `vidkit`), không dùng nền trơn | ✅ Accepted (Phương án A: [D-155](../Docs/Decisions/D-155_pro007-html5-svg-gsap-playwright-motion-overlay.md); mở rộng bởi [PRO-009](proposal/PRO-009.md)) | 2026-11-24 |
| [PRO-008](proposal/PRO-008.md) | Bản đồ hành chính VNCH 1963–1964 có địa phận Long An, Sài Gòn và các tỉnh liên quan cho AMN-13 | ✅ Accepted (Phương án 2) | 2026-11-27 |
| [PRO-009](proposal/PRO-009.md) | Bổ sung Remotion Motion Graphics Engine làm hạ tầng đồ họa động trong `vidkit` qua cầu nối PNG Sequence RGBA (Phase 1A trước) | ✅ Conditionally Accepted ([D-171](../Docs/Decisions/D-171_pro009-remotion-supplementary-motion-engine.md)) | 2026-11-28 |
| [PRO-010](proposal/PRO-010.md) | Quyết việc tách kênh tiếng Việt cho AMN-8 bằng số đo của bản Việt đã có | ✅ Accepted (Phương án C: [D-172](../Docs/Decisions/D-172_amn8-separate-vietnamese-channel-doc-co-vat.md)) | 2026-11-28 |
| [PRO-011](proposal/PRO-011.md) | AMN-8 Visual Asset Pack (`BG-01..08`, `ORN-01..08`), 8 màu/phông `Cinzel` EN + Remotion Templates (`Hero`, `A1–A3`, `B1–B3`, `C1–C3`) & nâng cấp WebGL `WEBFX-01..03` | ✅ Accepted ([D-174](../Docs/Decisions/D-174_amn8-pro011-asset-pack-remotion-webgl-fx.md)) | 2026-11-28 |
| [PRO-012](proposal/PRO-012.md) | Phương pháp sản xuất CED-01 nhiều layer, tích hợp workflow và kiểm định bằng scene/pilot | ✅ Accepted (OPT-B, D-182) | 2026-11-29 |

## Epics

| Id | Epic | Status | Next |
| :--- | :--- | :--- | :--- |
| [EPIC-001](epics/EPIC-001_project-start/README.md) | Khởi động dự án: Gates 1 đến 4 | ⏸️ Gate 1 duyệt lại (Clarify 2.x); Gate 2 và 3 nay tính theo từng ngách; De-risk của AMN-1 dừng (D-011) | Gate 4 (Plan) sau De-risk của AMN-8 (trước) và AMN-9 (sau), D-017 |
| [EPIC-002](epics/EPIC-002_discover-chinese-history/README.md) | Discover ngách Lịch sử Trung Quốc kể lại (AMN-4) | ⏸️ Tạm dừng: số đo cho thấy ngách đông | Chờ quyết định của owner |
| [EPIC-003](epics/EPIC-003_discover-vietnamese-legends-sleep/README.md) | Discover ngách Truyền thuyết và truyện cổ Việt Nam để nghe trước khi ngủ (AMN-5) | ⏸️ Tạm dừng: giới hạn hai ngách cùng làm (PRO-002), ưu tiên AMN-8, AMN-9 (D-013) | Owner quyết có mở lại không |
| [EPIC-004](epics/EPIC-004_discover-museum-object-stories/README.md) | Discover ngách Câu chuyện một hiện vật bảo tàng (AMN-8) | ✅ Discover xong; Gate 2 đã duyệt (2026-11-04) | De-risk ở EPIC-006 (D-017) |
| [EPIC-005](epics/EPIC-005_project-operating-system/README.md) | Hệ vận hành dự án (PRO-002) | 🟡 R0 đến R4 xong | R5 chạy thử trên Discover AMN-9, sau De-risk AMN-8 (D-017) |
| [EPIC-006](epics/EPIC-006_derisk-museum-object-stories/README.md) | De-risk AMN-8: video thử đầu tiên | 🟡 In progress (video 01 đã đăng YouTube, TikTok) | EPIC-006E: đăng Reels, đọc KPI sau e.g. 7 ngày; EPIC-006J: video thử 02 có ghi giờ (D-032); rồi EPIC-006F: Gate 3 |
| [EPIC-007](epics/EPIC-007_discover-software-engineering-thinking/README.md) | Discover ngách Tư duy kỹ sư phần mềm thời AI (AMN-11) | ✅ Discover xong; Gate 2 PASS có điều kiện (2026-11-10, D-041) | — |
| [EPIC-008](epics/EPIC-008_derisk-software-engineering-thinking/README.md) | De-risk AMN-11: kiểm giả định trước khi sản xuất nhiều | ⏸ Tạm dừng (D-085, 2026-11-13) | Trước khi tạm dừng: EPIC-008A: owner duyệt ngưỡng KPI, tiêu chí dừng, lúc tạo kênh; EPIC-008B có thể bắt đầu |
| [EPIC-010](epics/EPIC-010_discover-vietnam-viral-news/README.md) | Discover ngách Tin lan truyền ở Việt Nam kể lại bằng tiếng Anh, chỉ Shorts (AMN-12) | ✅ Discover xong | Giữ ở Discover (D-087); Q-024 (chạm AC1) còn mở |
| [EPIC-011](epics/EPIC-011_discover-vietnam-war-vietnamese-eyes/README.md) | Discover ngách Chiến tranh Việt Nam từ góc nhìn người Việt, thị trường Mỹ (AMN-13) | ✅ Done | Gate 2 PASS có điều kiện (D-092); De-risk ở EPIC-012 |
| [EPIC-012](epics/EPIC-012_derisk-vietnam-war-vietnamese-eyes/README.md) | De-risk AMN-13: kiểm giả định trước khi sản xuất nhiều | 🟡 In progress | EPIC-012A: spike nguồn hình và nguồn kiểm chứng (A25); các bước sau là hàng thô |
| [EPIC-013](epics/EPIC-013_vidkit-niche-visual-identity/README.md) | Bản sắc hình ảnh riêng của từng ngách trong bộ công cụ dựng video (PRO-003, PRO-004) | 🟡 In progress | Đã xong EPIC-013A, B, C, D, E, F; dừng ở F theo chỉ đạo (G/H thuộc về phiên ngách); EPIC-013H đang làm: gói AMN-13 đã ghi giá trị, mười hai khung thử chờ owner xem |
| [EPIC-014](epics/EPIC-014_vidkit-build-acceleration/README.md) | Tăng tốc dựng video trong `vidkit` (bộ nhớ đệm, thư viện tăng tốc, mã hóa GPU) kèm đường lùi thuần CPU cho Linux và máy Windows không có card rời (D-116) | ✅ Done (2026-11-15) | Xong toàn bộ 6 task con (A đến F); tăng tốc 5,9 lần |
| [EPIC-015](epics/EPIC-015_video-instructions-cleanup/README.md) | Hướng dẫn làm video của trợ lý nhất quán, gọn, mỗi quy tắc một chỗ (sửa lỗi, mâu thuẫn, tách hướng dẫn, chuẩn hóa Video-Workflow) | 🟢 Done | 8/8 task con hoàn thành; Video-Workflow 3.0 và quy trình 3 cụm (D-129) |
| [EPIC-016](epics/EPIC-016_vidkit-refactor-design-and-speed/README.md) | Tái cấu trúc `vidkit`: sửa lỗi, làm chắc thiết kế và tăng tốc dựng ở khổ thật, hình không đổi (D-134) | 🟡 In progress (8/14 task con; A–H xong) | Đã xong EPIC-016A (lệnh đo), B (sửa 3 lỗi), C (nơi nối dây), D (mô hình tệp cảnh), E (mảnh ảnh ImagePatch), F (dựng song song trong hợp đồng), G (hợp đồng Layer, `CanvasFactory`, chiến lược `CardStyle`), H (đệm nội dung tĩnh & làm mờ theo vùng); chuẩn bị làm EPIC-016I |
| [EPIC-017](epics/EPIC-017_8-layer-documentary-directing-system/README.md) | Hệ thống sản xuất phim tài liệu 3 quy trình × 8 tầng, xây sạch trên thư mục `propose/` kèm mẫu và kịch bản khởi tạo video trước khi chuyển ngách `AMN-8`, `AMN-13` (D-141) | 🟢 Done (2026-11-18) | Hoàn thành toàn bộ 6 task con (EPIC-017A đến 17F); hệ thống chính thức tại Docs/Documentary-System/; chuyển đổi sạch AMN-8, AMN-13 |
| [EPIC-018](epics/EPIC-018_war-documentary-vidkit-effects/README.md) | Ba cải tiến vidkit cho phim tài liệu chiến tranh dài: bản đồ nền tối, clip nhỏ ở góc khung, gạch chân và làm nổi bật tài liệu, chớp sáng nhịp pháo (PRO-006) | ✅ Done (2026-11-19; 5/5 task con A–E xong) | Chờ owner duyệt 7 khung thử `PRO006_*.jpg` tại `theme-trial/` |
| [EPIC-019](epics/EPIC-019_documentary-layer-procedures/README.md) | Mỗi trong 8 tầng của hệ thống phim tài liệu có một kỹ năng riêng, bỏ `produce-video`; Owner duyệt từng kỹ năng | 🟡 In progress | Hoàn thiện nốt các kỹ năng tầng còn lại |
| [EPIC-020](epics/EPIC-020_vietnamese-comic-visual-spike/README.md) | Spike chuyển thể Short "Two Readings, One Report" (`gulf-of-tonkin-1964`) sang tiếng Việt theo phong cách đồ họa 2D Comic (Ligne-Claire) dựa trên tư liệu thật (3 phương án `OPT-A/B/C` mỗi bước) | 🟡 In progress (3/5 task xong; `.mp4` Spike đã dựng) | Chờ Owner xem `06_VISUAL_STORYBOARD_review.html` & `VP-017_vi/build/gulf-of-tonkin-1964.mp4` |
| [EPIC-021](epics/EPIC-021_vidkit-ep2-retrospective-and-motion-pipeline/README.md) | Cải tiến `vidkit`, chuẩn hóa quy chuẩn Tập 3+ `AMN-13` & thí điểm đồ họa động `PRO-007` sau hậu kiểm Tập 2 (`VP-016_en`) | ✅ Done (`6/6` task xong: `EPIC-021A..F`) | `EPIC-021` hoàn tất (`D-154`, `D-155`; clip thí điểm `S13`/`S33` tại `tools/motion-overlay/out/`) |
| [EPIC-022](epics/EPIC-022_discover-everything-explained/README.md) | Discover ngách giải thích cơ chế *Everything Explained* / `ConMeoBietBoi` (`AMN-14`) | ✅ Done (Gate 2 PASS, `D-158`) | De-risk chuyển sang [EPIC-023](epics/EPIC-023_derisk-everything-explained/README.md) |
| [EPIC-023](epics/EPIC-023_derisk-everything-explained/README.md) | De-risk AMN-14 qua Pilot 01 TOPIC-09 | 🟡 In progress (EPIC-023B) | 01 v0.8 / 03 v0.6 Guided Discovery đã rà, chờ Owner HG-1 (D-192, TASK-023) |
| [EPIC-024](epics/EPIC-024_vidkit-artifact-ai-matting/README.md) | Bộ công cụ tách nền hiện vật bảo tàng bằng AI cục bộ (`BiRefNet + pymatting`) trong `vidkit` | ✅ Done (2026-11-29) | Xong; các điểm còn mở owner đã chấp nhận (SRC-520), ghi ở cuối README của epic |
| [EPIC-025](epics/EPIC-025_vidkit-preview-profile-and-gpu-pipeline/README.md) | Hồ sơ `--quality preview` (`480p @ 10 fps`), tối ưu GPU/RAM (`motion_cache` pre-warm, `gl="angle"`) & nâng cấp `vidkit` từ `VP-022_en` | ✅ Done (2026-11-29) | Xong; các điểm còn mở owner đã chấp nhận (SRC-520), ghi ở cuối README của epic |
| [EPIC-026](epics/EPIC-026_vidkit-qc-and-handoff/README.md) | QC theo ngách, chỉ dẫn bàn giao và bảo toàn bản dựng tốt trong Vidkit | 🔵 Planned (0/6, A Ready) | EPIC-026A chốt hợp đồng trạng thái và bằng chứng QC |
| [EPIC-027](epics/EPIC-027_motion-comic-spike-village-in-motion/README.md) | Technical & Artistic Spike Motion Comic lập trình bằng code (`SPIKE-01 — A Village in Motion`, `AMN-13 VI`) | ✅ Done (2026-11-29; `5/5` task con `A–E` xong) | Chốt mô hình Hybrid `vidkit` + Remotion (`VK-91`) tại [D-175](../Docs/Decisions/D-175_amn13-vi-hybrid-vidkit-remotion-motion-comic.md), chưa gắn Godot vào lõi `vidkit` |
| [EPIC-028](epics/EPIC-028_vidkit-ci-and-open-points/README.md) | CI của `main` xanh lại; đóng điểm còn mở của EPIC-024, EPIC-025 | ✅ Done (2026-11-29; 6/6) | Xong A–F (`check_docs` 0 broken link, `EditorialTitle` lùi Pillow, ảnh xám giữ ICC `LA`, test hợp đồng `MotionCache` & matting, `PRB-1..17`, đo RAM theo pha) |
| [EPIC-029](epics/EPIC-029_vidkit-scene-file-authoring/README.md) | AI viết `scenes.json` chắc tay: danh mục khóa, giản đồ JSON, `video-describe`, mỗi cảnh một tệp | ✅ Done (2026-11-29; 8/8) | D-178, `VK-98`, `VK-99` |
| [EPIC-030](epics/EPIC-030_vidkit-json-output/README.md) | AI đọc kết quả mọi lệnh `vidkit` bằng JSON (`--json`) | ✅ Done (2026-11-29; 4/4) | D-179, `VK-100` |
| [EPIC-031](epics/EPIC-031_vidkit-storyboard-without-voice/README.md) | Storyboard không cần giọng; ảnh phương án bằng `--scenes` | ✅ Done (2026-11-29; 4/4) | D-180, `VK-101` |
| [EPIC-009](epics/EPIC-009_vidkit-video-toolkit/README.md) | Bộ công cụ dựng video `vidkit`: walking skeleton trước, rồi từng mô-đun | 🔵 Planned (26 task: X-Y-Z skeleton, A đến L thiết kế, M đến W cài đặt) | EPIC-009X: thiết kế lát cắt walking skeleton |
| [EPIC-032](epics/EPIC-032_ced01-layered-production-method/README.md) | Phương pháp sản xuất CED-01: master frame → layers → motion/sound → bản dựng, kiểm định trước khi mở rộng | ✅ Done (2026-11-29; `10/10` · `CONDITIONAL PASS`) | `68.0 s` slice `B05–B06` đạt (`0` `FLAG`); **HOLD** khóa `CED-01 v1.0` & toàn tập đến khi Owner quyết định khóa chuẩn và đủ điều kiện HG-2. S03 đã bổ sung, pilot đủ 5/5 mẫu |
| [EPIC-033](epics/EPIC-033_vidkit-per-beat-build/README.md) | Mỗi beat một thư mục có `preview.png`; sửa beat nào thì lần dựng sau chỉ vẽ lại beat đó | ✅ Done (2026-11-29; A, B xong; C đến H hủy) | Xong; đệm khung theo beat chỉ làm tiếp nếu owner muốn một thiết kế khác |
| [EPIC-034](epics/EPIC-034_vidkit-fast-inspection/README.md) | Kiểm video nhanh bằng dữ liệu và tờ ghép: đọc khung, lint bố cục, dải khung, so trước sau, âm thanh dạng chữ, kiểm môi trường, ước lượng thời gian | ✅ Done (2026-12-02; 11/11, A đến K) | Xong: bảy tính năng, rà độc lập hai vòng đạt, bốn mức test sạch; còn lỗi nhỏ ghi ở [README epic §4a](epics/EPIC-034_vidkit-fast-inspection/README.md), không chặn |
| [EPIC-035](epics/EPIC-035_vidkit-ai-first-engine/README.md) | `vidkit` thành engine AI-first: một triết lý chung cho mọi module, module `intent` dịch ý định thành lớp, và 14 khả năng còn thiếu so với app dựng (keyframe mọi lớp, màu, motion blur, 2.5D, âm thanh động, hai định dạng…) | ✅ Done (2026-12-02, 21/21) | Hoàn tất `VK-113..127` (`D-196`, `D-197`), `VP-021_en` `651 → 90,6` dòng/phút (`-86,1%`) |
| [EPIC-036](epics/EPIC-036_vidkit-compositing-and-motion/README.md) | `vidkit` có đủ khả năng của app dựng kiểu After Effects: lớp cha, bám chuyển động, adjustment layer, easing, hiệu ứng ánh sáng, particle, puppet warp, time remap, trim path, camera 3D, chuyển động theo âm thanh, ghép 16 bit, xuất alpha | ✅ Done (23/23) | Đã đóng ([D-201](../Docs/Decisions/D-201_epic-036-closing-approvals.md)) |
| [EPIC-037](epics/EPIC-037_discover-english-learning-system/README.md) | Discover ngách Hệ thống học tiếng Anh tự nhiên & lặp lại ngắt quãng (`AMN-15`) | ✅ Done (2026-12-02, Gate 2 PASS `D-204`) | De-risk hẹp chuyển sang [EPIC-038](epics/EPIC-038_derisk-english-learning-system/README.md) |
| [EPIC-038](epics/EPIC-038_derisk-english-learning-system/README.md) | De-risk hẹp `AMN-15` (`SL-04` *Meaning Through Experience*, `No Vietnamese Narration`): Spike giọng EN (`Jessica` + `Mark`), *Character Bible* `ZUP-01` & Pilot 01 | 🟡 In progress (`EPIC-038A`, giữ khóa sản xuất) | Đã lưu `M-01 v0.2`, `Character Bible v0.2` & `19` ảnh `BP-01..BP-19`; chờ owner chốt bước tiếp |
| [EPIC-039](epics/EPIC-039_vidkit-scene-cache-syntax-infra/README.md) | `vidkit` dựng lại chỉ cảnh đã đổi, cú pháp cảnh dễ cho AI viết, lớp nền tốt hơn ở chỗ chậm | 🟡 In progress (4/9) | A, B, C, D xong; E, F, H làm một phần (xem Resume của từng việc); G chưa làm |

## Standalone tasks

| Id | Task | Priority | Status |
| :--- | :--- | :-: | :--- |
| [TASK-001](backlog/TASK-001_process-guard.md) | Mọi session đều tuân thủ quy trình; tự động phát hiện vi phạm quy tắc | P1 | ✅ Done (2026-10-30) |
| [TASK-002](backlog/TASK-002_screen-four-niche-directions.md) | Sàng lọc sơ bộ 4 hướng ngách bằng số đo YouTube | P1 | ✅ Done (2026-11-03) |
| [TASK-003](backlog/TASK-003_screen-vietnamese-directions.md) | Sàng lọc hai hướng Việt Nam; sổ mọi hướng ngách | P1 | ✅ Done (2026-11-03) |
| [TASK-004](backlog/TASK-004_screen-ai-era-approaches.md) | Sàng lọc 6 cách tiếp cận mới thời AI | P1 | ✅ Done (2026-11-03) |
| [TASK-005](backlog/TASK-005_screen-vietnam-war-sleep.md) | Sàng lọc hướng video ngủ về chiến tranh Việt Nam | P1 | ✅ Done (2026-11-03) |
| [TASK-006](backlog/TASK-006_demand-led-topics.md) | Tiêu chí theo nhu cầu và 6 chủ đề chưa có | P1 | ✅ Done (2026-11-03) |
| [TASK-007](backlog/TASK-007_work-before-after-ai.md) | Sàng lọc chủ đề nghề trước và sau AI | P1 | ✅ Done (2026-11-03) |
| [TASK-008](backlog/TASK-008_open-strategic-hamlet-video.md) | Tập 1 đã viết lại storyboard cả tập; chờ dựng đoạn giữa để review. | P2 | 🟡 In progress |
| [TASK-009](backlog/TASK-009_ai-narration-delivery-cues.md) | System prompt Tầng 5 dùng chung quy định sắc thái, nhịp nghỉ và bản chép cho giọng AI. | P2 | ✅ Done (2026-11-22) |
| [TASK-010](backlog/TASK-010_strategic-hamlet-episode-2-fence-around-village.md) | Đã dựng `VP-016_en` (`426.77 s`, `d2f4d2c675b2`) & đủ `Publish-Pack`; chờ Owner kiểm điện thoại (`HG-3`) và tải Private → Public. | P2 | 🟡 In progress |
| [TASK-011](backlog/TASK-011_p2-series-ledger-cost-and-analytics-feedback.md) | Mở rộng P2 cho hệ thống 3×8 sau pilot: `SERIES_CONTENT_LEDGER`, theo dõi chi phí sản xuất và vòng lặp Analytics về Tầng 0–1 (`D-161`). | P2 | 🔵 Backlog |
| [TASK-012](backlog/TASK-012_p2-evidence-reuse-dedup-and-effort-tracking.md) | Mở rộng P2 cho Tầng 2 sau pilot: tái sử dụng/khử trùng lặp nguồn liên tập, theo dõi effort nghiên cứu và kiểm toán truyền siêu dữ liệu hạ nguồn (`D-162`). | P2 | 🔵 Backlog |
| [TASK-013](backlog/TASK-013_layer3-creative-directing-upgrade.md) | Tầng 3 dùng bản sắc ngách, bằng chứng hình ảnh và hướng kể đã duyệt để giao việc cho Tầng 4–8. | P1 | ✅ Done (2026-11-27) |
| [TASK-014](backlog/TASK-014_layer4-story-architecture-upgrade.md) | Tầng 4 giữ nguyên tám cột, kiểm quan hệ bằng chứng và bàn giao ngân sách lời từng beat. | P1 | ✅ Done (2026-11-27) |
| [TASK-015](backlog/TASK-015_amn13-cinematic-creative-direction.md) | Ghi hướng điện ảnh của AMN-13 và chuyển công thức giữ chân thành mốc tham khảo. | P1 | ✅ Done (2026-11-27) |
| [TASK-016](backlog/TASK-016_amn13-cinematic-refinement-and-credibility.md) | Hướng AMN-13, bản final Tập 3 (`90e3caeb2012`) & kiểm MP4 cục bộ Tập 1–2 đã xong; còn chờ URL YouTube công bố của Tập 1–2. | P1 | 🟡 In progress |
| [TASK-017](backlog/TASK-017_layer5-scriptwriting-refinement.md) | Ba lượt viết theo giọng ngách, khớp bản lời và bàn giao timing theo tình trạng đo thực. | P1 | ✅ Done (2026-11-27) |
| [TASK-018](backlog/TASK-018_layer6-visual-and-sonic-craft.md) | Dùng mạch hình và âm theo ý đồ ngách, xác minh tài sản, preview và bàn giao. | P1 | ✅ Done (2026-11-27) |
| [TASK-019](backlog/TASK-019_ced01-pilot-who-controlled-the-village.md) | Kiểm định Pilot `CED-01` (`Cinematic Editorial 2D`, `16:9 @ 24 fps`, §14) trên *Who Controlled the Village?* (`long/vi/05_SCRIPT.md` `B05–B06`). | P1 | 🟡 In progress (`5/5` mẫu, hai motion test, QC02 trên `wip/amn13`; còn ảnh gốc 1080p và quyết định khóa CED-01) |
| [TASK-020](backlog/TASK-020_mkv-and-format-subtitle-output.md) | Thiết kế D-186 và hợp đồng TASK-021 đạt rà độc lập lần 3; chưa cài đặt mã | P1 | ✅ Done (2026-11-29) |
| [TASK-021](backlog/TASK-021_vidkit-mkv-subtitle-implementation.md) | Cài đặt D-186: mọi đầu ra `.mkv` có track phụ đề, Long không in chữ, kiểm DL và VO | P1 | 🟡 In progress — mã xong trên nhánh, chờ rà và owner |
| [TASK-022](backlog/TASK-022_amn14-edutainment-architecture.md) | Hai engine trong workflow hiện có; persona AMN-14 và Pilot 01 trình lại HG-1 | P1 | ✅ Done (2026-11-30) |
| [TASK-023](backlog/TASK-023_amn14-discovery-first.md) | Discovery-first toàn AMN-14; Pilot C Guided Discovery, 01 v0.8 / 03 v0.6 chờ HG-1 | P1 | ✅ Done (2026-11-30) |
| [TASK-024](backlog/TASK-024_vidkit-robustness-and-sample-estimate.md) | `vidkit` không treo (`spawn`), lỗi ngoài repo có thông báo, cờ thừa là lỗi; ước lượng chỉ từ lịch sử, lúc dựng in thời gian còn lại (D-195) | P2 | ✅ Done (2026-12-02) |
