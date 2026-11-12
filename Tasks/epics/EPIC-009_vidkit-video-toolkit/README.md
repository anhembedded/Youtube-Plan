# EPIC-009 — Bộ công cụ dựng video `vidkit`: walking skeleton trước, rồi từng mô-đun

- **Status:** 🟡 In progress (M0 skeleton xong: X, Y, Z; EPIC-009A, B, C, M, N, O, P, Q, L, R, S, T, U, V xong; EPIC-009W đang làm (chờ giọng và bản đồ của video 06))
- **Origin:** Owner, chat 2026-11-11: *"phải xây một framework chỉnh chu luôn, có các module, các use case, tiện ích... vì sau này sẽ dùng nhiều, có thể cho các ngách khác"* (D-067); *"bạn tạo epic đã, chia từng task rồi mới làm, phải design từng module nha, các hợp đồng với từng module nữa"*; *"tui muốn build walking skeleton trước sau đó mới đi sau từng module"* (D-071)
- **North star:** [SPEC](../../../tools/vidkit/docs/SPEC.md) (48 yêu cầu `VK-nn`, v0.3) và [SAD](../../../tools/vidkit/docs/SAD.md); quy tắc mã [vidkit-code-rules](../../../.agents/rules/vidkit-code-rules.md)
- **Phases:** Charter: skipped — D-067 cùng SPEC đã nêu phạm vi và tiêu chí · Discover: skipped — SPEC §2 đã đối chiếu năm công cụ khác (SRC-333 đến SRC-337) · De-risk: skipped — không có tiền hay công cụ trả phí; các giả định (tốc độ, dung sai giữa hai hệ điều hành) được đo bằng task thường ở EPIC-009Y và EPIC-009R · Decisions: written (D-067 đến D-075)
- **Tracking:** [TRACKING.md](TRACKING.md)
- **Decisions:** [D-075](../../../Docs/Decisions/D-075_vidkit-design-and-code-together.md) thiết kế và mã viết cùng lúc; [D-071](../../../Docs/Decisions/D-071_vidkit-walking-skeleton-first.md) walking skeleton trước; [D-070](../../../Docs/Decisions/D-070_vidkit-independent-review-cadence.md) nhịp rà soát độc lập; [D-069](../../../Docs/Decisions/D-069_vidkit-code-rules-solid-di-four-test-levels.md) quy tắc mã và bốn tầng test; [D-068](../../../Docs/Decisions/D-068_vidkit-architecture-layered-scene-graph.md) kiến trúc; [D-067](../../../Docs/Decisions/D-067_video-toolkit-vidkit-python.md) công cụ Python
- **Dependencies:** [EPIC-006](../EPIC-006_derisk-museum-object-stories/README.md) (video 07 là nguồn chuyển đổi và là bản vàng); không phụ thuộc việc owner đăng video

---

## 1. Decisions already made
1. Python, đặt ở `tools/vidkit/` (D-067).
2. Phân tầng nghiêm ngặt, Ports and Adapters, Scene Graph, Plugin/Registry; mười mô-đun (D-068, SAD §0 và §4).
3. SOLID, tiêm phụ thuộc, bốn tầng test, mỗi lỗi để lại một test hồi quy (D-069).
4. Rà soát độc lập: mỗi thiết kế một lượt, cài đặt ba task một lượt (D-070).
5. **Walking skeleton trước (mốc M0), rồi mới đi từng mô-đun**: hợp đồng chung, rồi mỗi mô-đun thiết kế, cài đặt sâu, rà soát (D-071).

## 2. Goals — measurable
| Metric | Today (measured 2026-11-11) | When the epic is done |
| :--- | :-: | :-: |
| Walking skeleton: một lệnh dựng clip 2 giây qua mười mô-đun | chưa có | chạy, ffprobe đúng khổ, fps, thời lượng (M0) |
| Mô-đun có thiết kế và hợp đồng đã rà soát | 0 trên 10 (có SAD, chưa có hợp đồng) | 10 trên 10 |
| Yêu cầu `VK-nn` mức B và N có test nêu tên | 0 trên 48 | tất cả (VK-46 kiểm bằng test) |
| Tầng test có test chạy được | 0 trên 4 | 4 trên 4, guard chạy cả bốn (VK-41, VK-45) |
| Khung hình video 07 khớp bản dựng 2026-11-11 | chưa chuyển | khớp từng giây trong dung sai đo ở mốc 1 (VK-30) |
| Video dựng bằng vidkit | 0 | 2 (video 07 và 06), `render_lib.py` gỡ được |

## 3. Child tasks, ordered by dependency
Ba giai đoạn: **Skeleton (X, Y, Z)** trước hết; rồi **thiết kế** (A hợp đồng chung, B đến K mười mô-đun, L rà soát chéo); rồi **cài đặt sâu** (M đến W) theo từng mô-đun, chi tiết hóa khi tới lượt. Rủi ro 🔴 là hai task chuyển video (hình có thể đổi).

| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-009X](completed/EPIC-009X_skeleton-design.md) | Thiết kế walking skeleton: lát cắt mỏng nhất chạy xuyên mười mô-đun | None | 🟡 | ✅ Done (2026-11-11) |
| [EPIC-009Y](completed/EPIC-009Y_skeleton-build.md) | Dựng walking skeleton: lát cắt chạy được, test bốn tầng xanh | EPIC-009X | 🟡 | ✅ Done (2026-11-11) |
| [EPIC-009Z](completed/EPIC-009Z_skeleton-demo.md) | Xem skeleton cùng owner và quyết định đi tiếp từng mô-đun | EPIC-009Y | 🟢 | ✅ Done (2026-11-12) |
| [EPIC-009A](completed/EPIC-009A_contracts.md) | Hợp đồng chung của vidkit: kiểu dùng chung, mô hình thời gian, ngữ cảnh `ctx`, mô hình lỗi, quy ước cổng và sổ đăng ký | EPIC-009Z | 🟡 | ✅ Done (2026-11-12) |
| [EPIC-009B](completed/EPIC-009B_design-core.md) | Thiết kế mô-đun `core`: hình học, camera, nội suy, ghép lớp, chữ | EPIC-009A | 🟡 | ✅ Done (2026-11-12) |
| [EPIC-009C](completed/EPIC-009C_design-scene.md) | Thiết kế mô-đun `scene`: cảnh, lớp, cảnh lồng, chuyển cảnh, sổ đăng ký | EPIC-009A | 🟡 | ✅ Done (2026-11-12) |
| [EPIC-009D](cancelled/EPIC-009D_design-fx.md) | Thiết kế mô-đun `fx`: mười hiệu ứng FX-01 đến FX-10 và các chuyển cảnh | EPIC-009B, EPIC-009C | 🟡 | ❌ Cancelled (gộp, D-075) |
| [EPIC-009E](cancelled/EPIC-009E_design-media.md) | Thiết kế mô-đun `media`: cổng gọi ffmpeg và ffprobe | EPIC-009A | 🟢 | ❌ Cancelled (gộp, D-075) |
| [EPIC-009F](cancelled/EPIC-009F_design-assets.md) | Thiết kế mô-đun `assets`: font, ảnh, bản đồ, sổ tài nguyên | EPIC-009A | 🟡 | ❌ Cancelled (gộp, D-075) |
| [EPIC-009G](cancelled/EPIC-009G_design-audio.md) | Thiết kế mô-đun `audio`: cắt nghỉ, trộn, chuẩn hóa, phụ đề | EPIC-009A, EPIC-009E | 🟡 | ❌ Cancelled (gộp, D-075) |
| [EPIC-009H](cancelled/EPIC-009H_design-render.md) | Thiết kế mô-đun `render`: dựng khung, mã hóa, song song, mức chất lượng | EPIC-009A, EPIC-009C, EPIC-009E | 🟡 | ❌ Cancelled (gộp, D-075) |
| [EPIC-009I](cancelled/EPIC-009I_design-qa.md) | Thiết kế mô-đun `qa`: lint tĩnh, kiểm video, tờ ghép từng giây | EPIC-009A, EPIC-009C | 🟡 | ❌ Cancelled (gộp, D-075) |
| [EPIC-009J](cancelled/EPIC-009J_design-niche.md) | Thiết kế mô-đun `niche`: hồ sơ ngách và năm tình huống mẫu | EPIC-009A, EPIC-009C, EPIC-009D | 🟡 | ❌ Cancelled (gộp, D-075) |
| [EPIC-009K](cancelled/EPIC-009K_design-project.md) | Thiết kế mô-đun `project`: gốc ghép nối, CLI, quy trình, manifest | EPIC-009A, EPIC-009E, EPIC-009F, EPIC-009G, EPIC-009H, EPIC-009I | 🟡 | ❌ Cancelled (gộp, D-075) |
| [EPIC-009L](completed/EPIC-009L_design-review.md) | Rà soát chéo thiết kế mười mô-đun và xin owner duyệt | EPIC-009R | 🟡 | ✅ Done (2026-11-12) |
| [EPIC-009M](completed/EPIC-009M_test-scaffold.md) | Dựng khung test bốn tầng, đối tượng giả và các test kiến trúc | EPIC-009Z | 🟡 | ✅ Done (2026-11-12) |
| [EPIC-009N](completed/EPIC-009N_impl-core.md) | Cài đặt `core` theo thiết kế, test bốn tầng | EPIC-009M, EPIC-009B | 🟡 | ✅ Done (2026-11-12) |
| [EPIC-009O](completed/EPIC-009O_impl-scene-render-media.md) | Cài đặt `scene`, `media` và `render` theo thiết kế | EPIC-009M, EPIC-009C, EPIC-009N | 🟡 | ✅ Done (2026-11-12) |
| [EPIC-009P](completed/EPIC-009P_impl-fx.md) | Cài đặt `fx`: FX-01 đến FX-10 và các chuyển cảnh, mỗi cái có ảnh vàng | EPIC-009N, EPIC-009O | 🟡 | ✅ Done (2026-11-12) |
| [EPIC-009Q](completed/EPIC-009Q_impl-assets-qa-min.md) | Cài đặt phần tối thiểu của `assets` và `qa` cho mốc 1 | EPIC-009N | 🟡 | ✅ Done (2026-11-12) |
| [EPIC-009R](completed/EPIC-009R_port-video-07.md) | Mốc 1: chuyển video 07 sang vidkit, hình không đổi, đo tốc độ | EPIC-009P, EPIC-009Q | 🔴 | ✅ Done (2026-11-12) |
| [EPIC-009S](completed/EPIC-009S_impl-audio.md) | Mốc 2a: cài đặt `audio` (cắt nghỉ, trộn, chuẩn hóa, phụ đề) | EPIC-009R | 🟡 | ✅ Done (2026-11-12) |
| [EPIC-009T](completed/EPIC-009T_impl-qa-full.md) | Mốc 2b: cài đặt `qa` đầy đủ (dòng kiểm video, tờ ghép, lint) | EPIC-009R | 🟡 | ✅ Done (2026-11-12) |
| [EPIC-009U](completed/EPIC-009U_impl-project.md) | Mốc 3: cài đặt `project`, gốc ghép nối, CLI, manifest, sổ tài nguyên | EPIC-009S, EPIC-009T | 🟡 | ✅ Done (2026-11-12) |
| [EPIC-009V](completed/EPIC-009V_impl-niche-usecases.md) | Mốc 4: cài đặt `niche` và năm tình huống mẫu, bản đồ | EPIC-009U | 🟡 | ✅ Done (2026-11-12) |
| [EPIC-009W](incomplete/EPIC-009W_port-video-06-docs.md) | Mốc 5: chuyển video 06, hoàn thiện tài liệu, gỡ `render_lib.py` | EPIC-009V | 🔴 | 🟡 In progress |

## 4. Phase exit criteria
| Phase | Required outcome | Evidence required to close |
| :--- | :--- | :--- |
| Skeleton (M0: X đến Z) | Lệnh dựng clip 2 giây chạy xuyên mười mô-đun; bốn tầng test xanh; owner đã xem | Tệp `.mp4`, ffprobe, kết quả bốn tầng, số đo; lời owner quyết đi tiếp. Not done |
| Thiết kế (A đến L) | Hợp đồng chung và mười thiết kế mô-đun, đủ chín mục, mỗi thiết kế có nhật ký rà soát độc lập | `tools/vidkit/docs/modules/README.md`, nhật ký mục 10 mỗi thiết kế; owner xem ở L. Not done |
| Mốc 1 (M đến R) | Video 07 chạy qua vidkit, hình khớp bản 2026-11-11 | Test hồi quy VK-30 xanh; số đo thời gian dựng trong Results của video 07. Not done |
| Mốc 2 đến 4 (S đến V) | Âm thanh, kiểm chất lượng, quy trình, ngách | Kết quả khớp công cụ cũ trên video 07; ví dụ và test cho năm tình huống. Not done |
| Mốc 5 (W) | Video 06 dựng bằng vidkit, `render_lib.py` gỡ | Hình khớp, không còn ai gọi `render_lib.py`. Not done |

## 5. Out of scope
Giao diện đồ họa, tạo AI, đăng bài, thêm gói bên thứ ba và framework đồ họa khác (SPEC §5; mỗi cái là quyết định riêng của owner), C++ (D-067 §3 mục 5), việc chọn niche và làm video mới (thuộc EPIC-006).

## Notes (newest first)
- **2026-11-12** — EPIC-009L xong (owner duyệt thiết kế); EPIC-009W bắt đầu: dự án video 06 đã khai, chờ giọng và bản đồ.
- **2026-11-12** — EPIC-009V xong: gói ngách, tình huống mẫu, hai ngôn ngữ. Việc kế tiếp: EPIC-009L (owner duyệt thiết kế), EPIC-009W (video 06).
- **2026-11-12** — EPIC-009U xong: manifest, `video-make` một lệnh. Việc kế tiếp: EPIC-009V (gói ngách), L (owner duyệt), W (video 06).
- **2026-11-12** — EPIC-009S và T xong: giọng và phụ đề, kiểm video và tờ ghép. Việc kế tiếp: EPIC-009U (`project`) và V (gói ngách).
- **2026-11-12** — EPIC-009R xong: video 07 dựng lại bằng vidkit, báo cáo khả thi, rà soát độc lập. Việc kế tiếp: EPIC-009S (audio) và T (qa đầy đủ).
- **2026-11-12** — EPIC-009Q xong: lint bật được, sổ tài sản, hai thiết kế. Việc kế tiếp: EPIC-009R (chuyển video 07, VK-30).
- **2026-11-12** — EPIC-009P xong: 13 hiệu ứng có mã FX-nn, danh mục, ảnh vàng, clip mẫu được owner duyệt. Việc kế tiếp: EPIC-009Q (`assets`, `qa` tối thiểu).
- **2026-11-12** — EPIC-009O xong: `scene`, `media`, `render` cài cùng thiết kế, đo tốc độ thật, D-076 và D-077. Việc kế tiếp: EPIC-009P (`fx`).
- **2026-11-12** — EPIC-009M xong: khung test đầy đủ (truy vết VK-46, lỗi đã biết VK-48, hợp đồng tự tìm cài đặt). Việc kế tiếp: EPIC-009O.
- **2026-11-12** — EPIC-009N xong: `core` (camera, sampler, chữ) có test bốn tầng và một lượt rà soát. Việc kế tiếp: EPIC-009M rồi EPIC-009O.
- **2026-11-12** — EPIC-009C xong: `modules/scene.md` v0.2; thêm Vocabulary §4 và mục lục tài liệu vidkit. Việc kế tiếp: EPIC-009N code `core` cùng thiết kế.
- **2026-11-12** — Owner đổi cách làm (D-075, *"vừa code vừa vẽ design luôn"*): thiết kế và mã viết cùng lúc; hủy EPIC-009D đến K (gộp vào task cài đặt); EPIC-009L thành rà soát chéo sau mốc 1; mỗi thiết kế mô-đun có sơ đồ Mermaid.
- **2026-11-12** — EPIC-009B xong: `modules/core.md` v0.3 sau hai lượt rà soát độc lập (không có lượt ba); CONTRACTS và D-074 cập nhật. Việc kế tiếp: EPIC-009C thiết kế `scene`.
- **2026-11-12** — EPIC-009A xong: `CONTRACTS.md` v0.3 sau hai lượt rà soát độc lập (không có lượt ba), D-074. Việc kế tiếp: EPIC-009B thiết kế `core`.
- **2026-11-12** — EPIC-009Z xong: owner chạy bốn tầng xanh trên Windows và quyết đi tiếp (*"Tiếp"*); M0 skeleton hoàn tất. Việc kế tiếp: EPIC-009A hợp đồng chung.
- **2026-11-11** — EPIC-009Y xong: walking skeleton chạy, bốn tầng test xanh, hai lượt rà soát mã; D-072 (lớp trừu tượng mặc định, 400 dòng, một cấp mỗi thư mục) áp dụng. Chưa kiểm Windows và CI.
- **2026-11-11** — EPIC-009X xong: `SKELETON.md` v0.3 sau hai lượt rà soát độc lập; quy tắc mã §2.1 và §2.3, SAD §4 và SPEC M0 chỉnh theo.
- **2026-11-11** — Owner đổi thứ tự: walking skeleton trước, rồi từng mô-đun (D-071); thêm EPIC-009X, Y, Z; A và M phụ thuộc Z; L không còn chặn cài đặt.
- **2026-11-11** — Epic tạo ra từ yêu cầu của owner; 23 task chia (A đến L thiết kế, M đến W cài đặt).
