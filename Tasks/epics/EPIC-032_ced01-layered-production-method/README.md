# EPIC-032 — Phương pháp sản xuất CED-01 nhiều layer được kiểm định bằng pilot

- **Status:** ✅ Done (2026-11-29, `10/10` · `CONDITIONAL PASS`). [TASK-019](../../backlog/TASK-019_ced01-pilot-who-controlled-the-village.md) theo dõi phần kiểm định và quyết định khóa chuẩn.
- **Origin:** [PRO-012](../../proposal/PRO-012.md), kế hoạch theo yêu cầu Owner ngày 2026-11-29 (SRC-523).
- **North star:** [CED-01](../../../Docs/Project-Management/Initiation-phase/Discover/Frameworks/CED-01_Cinematic-Editorial-2D.md) và charter đề xuất [PRO-012 §2](../../proposal/PRO-012.md).
- **Phases:** Charter: written — PRO-012 Accepted theo D-182 · Discover: đề xuất audit nội bộ ở A, không nghiên cứu chọn ngách/engine mới · De-risk: scene 10–15 giây rồi đoạn 60–90 giây ở F–J, chưa thực hiện · Decisions: kế thừa D-175/D-181; thay đổi định nghĩa/acceptance được B trình Owner trước khi áp dụng.
- **Tracking:** [TRACKING.md](TRACKING.md).
- **Dependencies:** [TASK-019](../../backlog/TASK-019_ced01-pilot-who-controlled-the-village.md), [EPIC-027](../EPIC-027_motion-comic-spike-village-in-motion/README.md), [D-175](../../../Docs/Decisions/D-175_amn13-vi-hybrid-vidkit-remotion-motion-comic.md), [D-181](../../../Docs/Decisions/D-181_ced01-cinematic-editorial-2d-and-pilot-target.md).

## At a glance

**Mục tiêu chính:** Biến CED-01 thành một cách sản xuất có thể làm theo và lặp lại: shot → master frame → layer nhất quán → composite → motion/sound → MP4, được kiểm định bằng sản phẩm thật. Viết xong tài liệu chưa đạt mục tiêu.

**Mức đề xuất:** Phương pháp/craft sâu; tích hợp chọn lọc vào governance và hướng dẫn thực thi; chỉ phát triển engine cho gap cản pilot; kết thúc ở đoạn 60–90 giây, chưa bao gồm toàn tập. Chi tiết acceptance và trade-off chỉ ở PRO-012.

**Gate:** AMN-13 ở Gate 3 De-risk ([D-092](../../../Docs/Decisions/D-092_amn13-gate2-pass-to-derisk.md)); điều kiện dự án AC3 của Clarify cần video trọn vẹn và nhật ký trong C2/C3, nên epic này chỉ cung cấp bằng chứng một phần cho Gate 3. Không tự nghiệm thu ngách hay chứng minh kiếm tiền.

## 1. Decisions already made

1. [D-181](../../../Docs/Decisions/D-181_ced01-cinematic-editorial-2d-and-pilot-target.md): CED-01, skeletal-free, pilot trên *Who Controlled the Village?*, EN vẫn thuần tư liệu. Không coi policy đã accepted đồng nghĩa palette và pipeline đã Locked.
2. [D-175](../../../Docs/Decisions/D-175_amn13-vi-hybrid-vidkit-remotion-motion-comic.md): Hybrid vidkit + Remotion; kế thừa spike, không mở lại lựa chọn engine.
3. [D-182](../../../Docs/Decisions/D-182_ced01-production-method-epic-scope.md) duyệt phạm vi OPT-B; Q-039 đóng. T8/profile/fps cụ thể chờ Q-040; không duyệt lại epic.

## 2. Goals — measurable

| Metric | Today — evidence available 2026-11-29 | When the epic is done under OPT-B |
| :--- | :--- | :--- |
| Cách làm có thể thực hiện | CED-01 proposed, TASK-019 chờ pipeline; EPIC-027 có spike cũ, chưa audit tương đương | EPIC-032 AC1 đến EPIC-032 AC4, EPIC-032 AC6 có đầu ra và verification |
| Scene mới đúng phương pháp | Chưa thực hiện trong epic | 1 scene 10–15 giây nhiều layer, sound, xem video và review (EPIC-032 AC5) |
| Chuỗi cảnh theo kịch bản thật | Chưa thực hiện trong epic | 5 mẫu chuẩn + 2 motion tests của TASK-019 và moving preview 60–90 giây (EPIC-032 AC7) |
| Công sức/chi phí và readiness | Chưa đo cho method mới | Nhật ký đo và verdict độc lập, full-film còn chưa thử (EPIC-032 AC8) |

## 3. Child tasks, ordered by risk and dependency

| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-032A](completed/EPIC-032A_audit-existing-system.md) | Audit cơ sở đã có và phần thiếu có bằng chứng (`Research` · Reasoning: `High` · Size: `M`) | None | 🟡 | ✅ Done (2026-11-29) |
| [EPIC-032B](completed/EPIC-032B_visual-integrity-and-profile-design.md) | Thiết kế phân loại minh họa và ràng buộc profile nhất quán (`Design` · Reasoning: `High` · Size: `M`) | A | 🔴 | ✅ Done (2026-11-29) |
| [EPIC-032C](completed/EPIC-032C_asset-method-and-playbook-design.md) | Phương pháp làm asset và playbook có thao tác, QA và fallback (`Design` · Reasoning: `High` · Size: `L`) | A, B | 🟡 | ✅ Done (2026-11-29) |
| [EPIC-032D](completed/EPIC-032D_asset-scene-contract-design.md) | Contract từ shot và layer plan đến cấu hình dựng hiện có (`Design` · Reasoning: `High` · Size: `M`) | B, C | 🔴 | ✅ Done (2026-11-29) |
| [EPIC-032E](completed/EPIC-032E_implement-required-capabilities.md) | Khả năng tối thiểu cho scene thử được xác minh (`Execution` · Reasoning: `Medium` · Size: `M`) | D | 🔴 | ✅ Done (2026-11-29) |
| [EPIC-032F](completed/EPIC-032F_produce-one-layered-scene.md) | Một cảnh CED-01 nhiều layer 10–15 giây có âm thanh (`Execution` · Reasoning: `High` · Size: `M`) | B, C, D, E | 🔴 | ✅ Done (2026-11-29) |
| [EPIC-032G](completed/EPIC-032G_review-scene-and-cost.md) | Scene thử có review độc lập và verdict về cách làm (`Review` · Reasoning: `High` · Size: `S`) | F | 🟡 | ✅ Done (2026-11-29 · PASS) |
| [EPIC-032H](completed/EPIC-032H_integrate-workflows-and-guidance.md) | Workflow và hướng dẫn thực thi dùng cùng phương pháp đã thử (`Execution` · Reasoning: `Medium` · Size: `L`) | B, C, D, G | 🔴 | ✅ Done (2026-11-29 · PASS) |
| [EPIC-032I](completed/EPIC-032I_pilot-through-task019.md) | TASK-019 có mẫu chuẩn và moving preview 60–90 giây (`Execution` · Reasoning: `High` · Size: `L`) | G, H; prerequisites TASK-019 | 🔴 | ✅ Done (2026-11-29 · `68s` + `4/5`, `S03` `429`) |
| [EPIC-032J](completed/EPIC-032J_review-production-readiness.md) | Verdict readiness có bằng chứng và giới hạn rõ (`Review` · Reasoning: `High` · Size: `M`) | I | 🟡 | ✅ Done (2026-11-29 · `CONDITIONAL PASS`) |

B–D xử lý các rủi ro quyết định trước E–I; chưa mở nhiều nhánh sản xuất song song. Research/Design được phép đề xuất lựa chọn; Execution chỉ Ready sau khi giải pháp, symbol nguồn và phép kiểm đã khóa.

## 4. Phase exit criteria

| Phase | Required outcome | Evidence required to close |
| :--- | :--- | :--- |
| 1. Audit và thiết kế — A–D | Phạm vi, quy định, cách tạo asset và mapping thực thi rõ | Audit, đề xuất cụ thể, lựa chọn Owner cần thiết, bằng chứng bàn giao pipeline theo D-181 và contract đủ đầu vào; chỉ là design ready |
| 2. Chứng minh một cảnh — E–G | Scene khớp master qua toàn motion; đo công sức và review | Asset/config/MP4 10–15 giây, sample/negative checks và review độc lập; không đạt thì quay task gây lỗi |
| 3. Tích hợp và pilot — H–J | Cách làm dùng được qua chuỗi cảnh và bàn giao | Workflow/guide thống nhất, mẫu TASK-019, moving preview 60–90 giây và nhật ký/verdict giới hạn đúng evidence |

**Ai làm:** Người thực thi phụ trách audit/design/asset/code/render và đo; reviewer độc lập kiểm sản phẩm; Owner chọn scope, quyết định thay đổi quy định và giữ các HG hiện có. Không thêm human gate mới; các phase exit trên là mốc công việc, không phải Layer 9.

**Thời gian và nguồn lực:** Chưa cam kết deadline hay chi phí; C2 chưa có ngân sách tổng, C3 là tổng 35 giờ/tuần toàn kênh. Chỉ dùng hạ tầng đã duyệt; sau audit khóa phép thử và chỉ mở contract đủ đầu vào. Scene/pilot tối đa hai vòng sửa trước verdict, không lặp generation vô hạn (PRO-012 §4).

## 5. Out of scope

Toàn tập, rollout, engine mới, paid plan mới, publish và sửa việc dở của epic khác. Full-film readiness vẫn chưa được chứng minh khi đóng epic này; sau pilot mới lên kế hoạch toàn tập theo verdict.

## 6. Boundaries with existing work

| Work | Relationship | Boundary |
| :--- | :--- | :--- |
| TASK-019 | I thực hiện trong phạm vi điều phối epic | Giữ 5 mẫu/2 motion tests và nơi nghiệm thu ở TASK-019; không giao hai nhóm cùng tạo asset |
| EPIC-027 | Kế thừa asset derivation, bridge và benchmark | Không chạy lại toàn spike hay mở lại so Godot |
| EPIC-024/025/028 | Tách alpha, preview, GPU và điểm hạ tầng | Dẫn capability/bug về nơi đang sở hữu; chỉ đưa gap trực tiếp cản pilot vào E sau thiết kế |
| EPIC-029/030/031 | Schema/catalogue, JSON CLI, storyboard không giọng | Dùng contract sẵn nếu có; không viết implementation song song, không mặc định phải chờ mọi task hoàn tất |
| TASK-018 / EPIC-019 | Workflow Layer 6 và hướng dẫn theo tầng | H sửa có chọn lọc theo audit; không viết lại toàn bộ hệ thống |

## 7. Planning verification — 2026-11-29

- Kiểm riêng 16 tệp kế hoạch/chỉ mục: link, ID, cấu trúc hợp đồng và phân lớp tài liệu không có finding; 10 child đều Draft, khớp README/Gantt/matrix.
- Gantt đúng nội dung TRACKING đã được Mermaid CLI 11.17.0 parse/render thành SVG mới, mã thoát 0; lịch chỉ là sơ đồ phụ thuộc.
- Review độc lập trong ngữ cảnh riêng đã đọc toàn bộ 10 child và các quyết định gốc; đã sửa nhầm trace AC và truyền điều kiện bàn giao D-181 trước E/F. Verdict: đủ để Owner review scope, không còn finding trong bản nháp.
- Đã chạy status_page và check_docs toàn repo. Kiểm toàn repo chưa xanh vì các liên kết/hợp đồng ở AMN-8, EPIC-026/027/029/030/031 và thay đổi toolkit đang dở ngoài phạm vi kế hoạch; không sửa đè công việc đó. Baseline trước thay đổi kế hoạch cũng đã lỗi; không gọi đây là nghiệm thu sạch toàn repo. Không chạy lại test toolkit ở lượt kiểm docs cuối vì epic chỉ thêm kế hoạch.
- Máy này python3 là alias Microsoft Store không chạy được; dùng python cho cùng các script. Chưa commit/push, chưa thực thi bất kỳ task con nào.

## Notes (newest first)
- **2026-11-29** — Đã commit/push kế hoạch `03e87499`, tiếp tục bằng chứng `db10ce46` trên main; worktree cập nhật và có sample VP-025_vi 12 giây (`cd838257`), review độc lập `57d39cea`. Hai plane native có bằng chứng; F/G chưa nghiệm thu, còn resolution/disclosure/motion/audio.

- **2026-11-29** — D-182 duyệt OPT-B; A audit và B thiết kế đã review độc lập Pass. Nguồn SRC-524, Q-040 chờ chọn T8/profile/fps trước áp dụng.

- **2026-11-29** — Soạn kế hoạch để Owner xem trước; 10 child Draft, chưa có execution, generation hoặc render; PRO-012/Q-039 còn pending.

**Next:** Tiếp tục [TASK-019](../../backlog/TASK-019_ced01-pilot-who-controlled-the-village.md) theo các điều kiện trong [kết luận EPIC-032J](completed/EPIC-032J_review-production-readiness.md#7-kiểm-lại-sau-khi-bổ-sung-s03-2026-11-29). Owner quyết định khóa CED-01 v1.0. Sau khi đạt điều kiện HG-2, lập kế hoạch sản xuất toàn tập.
