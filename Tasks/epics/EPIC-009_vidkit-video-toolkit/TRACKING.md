# EPIC-009 — Tracking

- **Epic:** [README](README.md)
- **Status:** 🟡 In progress
- **Target completion:** None — không có deadline ([Clarify §5.1](../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md), C4)
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)

```mermaid
gantt
    title EPIC-009 - vidkit
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m

    section Skeleton
    EPIC-009X Thiet ke skeleton :done, x, 2026-11-11, 1d
    EPIC-009Y Dung skeleton :done, y, after x, 3d
    EPIC-009Z Xem skeleton cung owner :done, z, after y, 1d
    Owner xem skeleton :milestone, m0, after z, 0d

    section Thiet ke
    EPIC-009A Hop dong chung :done, a, after z, 1d
    EPIC-009B Thiet ke core :done, b, after a, 1d
    EPIC-009C Thiet ke scene :done, c, after a, 1d
    EPIC-009D Thiet ke fx (cancelled) :d, after b c, 2d
    EPIC-009E Thiet ke media (cancelled) :e, after a, 1d
    EPIC-009F Thiet ke assets (cancelled) :f, after a, 1d
    EPIC-009G Thiet ke audio (cancelled) :g, after a e, 1d
    EPIC-009H Thiet ke render (cancelled) :h, after a c e, 1d
    EPIC-009I Thiet ke qa (cancelled) :i, after a c, 1d
    EPIC-009J Thiet ke niche (cancelled) :j, after a c d, 1d
    EPIC-009K Thiet ke project (cancelled) :k, after a e f g h i, 1d
    EPIC-009L Ra soat cheo :done, l, after r, 1d

    section Cai dat
    EPIC-009M Khung test day du :done, m, after z, 2d
    EPIC-009N Cai dat core :done, n, after m b, 3d
    EPIC-009O Cai dat scene media render :done, o, after m c n, 3d
    EPIC-009P Cai dat fx :done, p, after n o, 4d
    EPIC-009Q assets va qa toi thieu :done, q, after n, 2d
    EPIC-009R Chuyen video 07 :done, r, after p q, 3d
    EPIC-009S Cai dat audio :done, s, after r, 3d
    EPIC-009T Cai dat qa day du :done, t, after r, 2d
    EPIC-009U Cai dat project :done, u, after s t, 3d
    EPIC-009V niche va tinh huong mau :done, v, after u, 4d
    EPIC-009W Chuyen video 06 va tai lieu :w, after v, 4d
    Epic xong :milestone, m1, after w, 0d
```

Ngày và số ngày là ví dụ (e.g.), không phải cam kết; không có deadline (C4). Mỗi ngày tính cho một người làm; thời gian thật được đo ở EPIC-009Y và EPIC-009R.

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-009X](completed/EPIC-009X_skeleton-design.md) | Thiết kế walking skeleton: lát cắt mỏng nhất chạy xuyên mười mô-đun | chưa có nhánh | 🟡 | ✅ Merged | 2026-11-11 |
| [EPIC-009Y](completed/EPIC-009Y_skeleton-build.md) | Dựng walking skeleton: lát cắt chạy được, test bốn tầng xanh | chưa có nhánh | 🟡 | ✅ Merged | 2026-11-11 |
| [EPIC-009Z](completed/EPIC-009Z_skeleton-demo.md) | Xem skeleton cùng owner và quyết định đi tiếp từng mô-đun | chưa có nhánh | 🟢 | ✅ Merged | 2026-11-12 |
| [EPIC-009A](completed/EPIC-009A_contracts.md) | Hợp đồng chung của vidkit: kiểu dùng chung, mô hình thời gian, ngữ cảnh `ctx`, mô hình lỗi, quy ước cổng và sổ đăng ký | chưa có nhánh | 🟡 | ✅ Merged | 2026-11-12 |
| [EPIC-009B](completed/EPIC-009B_design-core.md) | Thiết kế mô-đun `core`: hình học, camera, nội suy, ghép lớp, chữ | chưa có nhánh | 🟡 | ✅ Merged | 2026-11-12 |
| [EPIC-009C](completed/EPIC-009C_design-scene.md) | Thiết kế mô-đun `scene`: cảnh, lớp, cảnh lồng, chuyển cảnh, sổ đăng ký | chưa có nhánh | 🟡 | ✅ Merged | 2026-11-12 |
| [EPIC-009D](cancelled/EPIC-009D_design-fx.md) | Thiết kế mô-đun `fx`: mười hiệu ứng FX-01 đến FX-10 và các chuyển cảnh | chưa có nhánh | 🟡 | ❌ Cancelled | e.g. xem Gantt |
| [EPIC-009E](cancelled/EPIC-009E_design-media.md) | Thiết kế mô-đun `media`: cổng gọi ffmpeg và ffprobe | chưa có nhánh | 🟢 | ❌ Cancelled | e.g. xem Gantt |
| [EPIC-009F](cancelled/EPIC-009F_design-assets.md) | Thiết kế mô-đun `assets`: font, ảnh, bản đồ, sổ tài nguyên | chưa có nhánh | 🟡 | ❌ Cancelled | e.g. xem Gantt |
| [EPIC-009G](cancelled/EPIC-009G_design-audio.md) | Thiết kế mô-đun `audio`: cắt nghỉ, trộn, chuẩn hóa, phụ đề | chưa có nhánh | 🟡 | ❌ Cancelled | e.g. xem Gantt |
| [EPIC-009H](cancelled/EPIC-009H_design-render.md) | Thiết kế mô-đun `render`: dựng khung, mã hóa, song song, mức chất lượng | chưa có nhánh | 🟡 | ❌ Cancelled | e.g. xem Gantt |
| [EPIC-009I](cancelled/EPIC-009I_design-qa.md) | Thiết kế mô-đun `qa`: lint tĩnh, kiểm video, tờ ghép từng giây | chưa có nhánh | 🟡 | ❌ Cancelled | e.g. xem Gantt |
| [EPIC-009J](cancelled/EPIC-009J_design-niche.md) | Thiết kế mô-đun `niche`: hồ sơ ngách và năm tình huống mẫu | chưa có nhánh | 🟡 | ❌ Cancelled | e.g. xem Gantt |
| [EPIC-009K](cancelled/EPIC-009K_design-project.md) | Thiết kế mô-đun `project`: gốc ghép nối, CLI, quy trình, manifest | chưa có nhánh | 🟡 | ❌ Cancelled | e.g. xem Gantt |
| [EPIC-009L](completed/EPIC-009L_design-review.md) | Rà soát chéo thiết kế mười mô-đun và xin owner duyệt | chưa có nhánh | 🟡 | ✅ Merged | 2026-11-12 |
| [EPIC-009M](completed/EPIC-009M_test-scaffold.md) | Dựng khung test bốn tầng, đối tượng giả và các test kiến trúc | chưa có nhánh | 🟡 | ✅ Merged | 2026-11-12 |
| [EPIC-009N](completed/EPIC-009N_impl-core.md) | Cài đặt `core` theo thiết kế, test bốn tầng | chưa có nhánh | 🟡 | ✅ Merged | 2026-11-12 |
| [EPIC-009O](completed/EPIC-009O_impl-scene-render-media.md) | Cài đặt `scene`, `media` và `render` theo thiết kế | chưa có nhánh | 🟡 | ✅ Merged | 2026-11-12 |
| [EPIC-009P](completed/EPIC-009P_impl-fx.md) | Cài đặt `fx`: FX-01 đến FX-10 và các chuyển cảnh, mỗi cái có ảnh vàng | chưa có nhánh | 🟡 | ✅ Merged | 2026-11-12 |
| [EPIC-009Q](completed/EPIC-009Q_impl-assets-qa-min.md) | Cài đặt phần tối thiểu của `assets` và `qa` cho mốc 1 | chưa có nhánh | 🟡 | ✅ Merged | 2026-11-12 |
| [EPIC-009R](completed/EPIC-009R_port-video-07.md) | Mốc 1: chuyển video 07 sang vidkit, hình không đổi, đo tốc độ | chưa có nhánh | 🔴 | ✅ Merged | 2026-11-12 |
| [EPIC-009S](completed/EPIC-009S_impl-audio.md) | Mốc 2a: cài đặt `audio` (cắt nghỉ, trộn, chuẩn hóa, phụ đề) | chưa có nhánh | 🟡 | ✅ Merged | 2026-11-12 |
| [EPIC-009T](completed/EPIC-009T_impl-qa-full.md) | Mốc 2b: cài đặt `qa` đầy đủ (dòng kiểm video, tờ ghép, lint) | chưa có nhánh | 🟡 | ✅ Merged | 2026-11-12 |
| [EPIC-009U](completed/EPIC-009U_impl-project.md) | Mốc 3: cài đặt `project`, gốc ghép nối, CLI, manifest, sổ tài nguyên | chưa có nhánh | 🟡 | ✅ Merged | 2026-11-12 |
| [EPIC-009V](completed/EPIC-009V_impl-niche-usecases.md) | Mốc 4: cài đặt `niche` và năm tình huống mẫu, bản đồ | chưa có nhánh | 🟡 | ✅ Merged | 2026-11-12 |
| [EPIC-009W](incomplete/EPIC-009W_port-video-06-docs.md) | Mốc 5: chuyển video 06, hoàn thiện tài liệu, gỡ `render_lib.py` | chưa có nhánh | 🔴 | 🟡 Active | e.g. xem Gantt |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-11-11 | Scaffold | Epic tạo, 23 task chia (A đến L thiết kế, M đến W cài đặt). |
| 2026-11-11 | EPIC-009X | Xong: SKELETON.md v0.3, hai lượt rà soát độc lập (lượt 3 không có do hết hai vòng). |
| 2026-11-12 | EPIC-009L | Xong: rà soát chéo mười thiết kế bằng một lượt đọc riêng, owner duyệt (chat 2026-11-12). EPIC-009W bắt đầu. |
| 2026-11-12 | EPIC-009V | Xong: gói ngách `pack.json`, chính sách bản đồ, năm tình huống mẫu, hai ngôn ngữ một dòng thời gian, phụ đề tô từ, `USAGE.md`; một lượt rà soát độc lập (bốn chặn đã sửa). |
| 2026-11-12 | EPIC-009U | Xong: manifest bản dựng (VK-31), `video-make` một lệnh dựng video 07 (6 phút 5 giây), đo mức tiếng động tự động; một lượt rà soát độc lập (không chặn). |
| 2026-11-12 | EPIC-009S, EPIC-009T | Xong: `audio` (giọng, phụ đề từ giọng, nhạc nền) và `qa` đầy đủ (kiểm video, tờ ghép); một lượt rà soát độc lập (một chặn đã sửa); phụ đề video 07 làm lại giống hệt tệp đã duyệt. |
| 2026-11-12 | EPIC-009R | Xong: video 07 dựng lại bằng vidkit (72,5 s, 124 ms mỗi khung, −14 LUFS), `timeline`, bảy chỗ thiếu đã sửa, một lượt rà soát độc lập (ba chặn đã sửa). |
| 2026-11-12 | EPIC-009Q | Xong: năm quy tắc lint, sổ tài sản, `assets.md` và `qa.md`, một lượt rà soát độc lập (đã sửa, 38 đột biến). |
| 2026-11-12 | EPIC-009P | Xong: 13 hiệu ứng, danh mục FX-nn, ảnh vàng, clip mẫu kèm tiếng động được owner duyệt, một lượt rà soát độc lập (đã sửa). |
| 2026-11-12 | EPIC-009O | Xong: `scene`, `media`, `render` cài cùng thiết kế, một lượt rà soát độc lập cho M, N, O (4 mục cần sửa đã sửa, mọi đột biến sống sót đã bị bắt). |
| 2026-11-12 | EPIC-009M | Xong: sổ truy vết VK-46 và VK-48, hợp đồng tự tìm cài đặt (VK-47), kiểm cấu trúc và hệ điều hành (VK-34, 41, 45). |
| 2026-11-12 | EPIC-009N | Xong: `core` cài đặt cùng `modules/core.md`, bốn tầng xanh, một lượt rà soát độc lập (6 cần sửa đã sửa). |
| 2026-11-12 | EPIC-009C | Xong: modules/scene.md v0.2, một lượt rà soát (D-075: thiết kế và mã rà soát cùng lúc từ đây). |
| 2026-11-12 | D-075 | Owner: thiết kế và mã viết cùng lúc; hủy EPIC-009D đến K (gộp vào task cài đặt). |
| 2026-11-12 | EPIC-009B | Xong: modules/core.md v0.3, hai lượt rà soát độc lập (không có lượt ba). |
| 2026-11-12 | EPIC-009A | Xong: CONTRACTS.md v0.3, hai lượt rà soát độc lập (không có lượt ba), D-074. |
| 2026-11-12 | EPIC-009Z | Xong: owner chạy bốn tầng xanh trên Windows, quyết đi tiếp ("Tiếp"); D-073. |
| 2026-11-11 | EPIC-009Y | Xong: skeleton chạy, bốn tầng test xanh, hai lượt rà soát mã (không có lượt ba), D-072 áp dụng. |
| 2026-11-11 | D-071 | Owner đổi thứ tự: walking skeleton trước; thêm EPIC-009X, Y, Z; A và M phụ thuộc Z. |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| Owner xem skeleton và quyết đi tiếp | EPIC-009A đến EPIC-009W | Owner, ở EPIC-009Z | ✅ Resolved (2026-11-12) |
