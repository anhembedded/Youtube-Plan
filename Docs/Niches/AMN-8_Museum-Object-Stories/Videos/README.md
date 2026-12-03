# AMN-8 — Videos và dự án video

**Thuật ngữ:** [Vocabulary §4](../../../VOCABULARY/README.md#4-thuật-ngữ-bộ-công-cụ-dựng-video-vidkit). **Quyết định:** [D-080](../../../Decisions/D-080_vidkit-produce-folder-and-project-ids.md).

## At a glance
- **Việc:** mục lục các video của ngách AMN-8 và các dự án dựng (video project) của chúng; mỗi dự án có mã `VP-nnn` vĩnh viễn, không dùng lại, một dãy số chung cho cả repo.
- **Không làm:** chép nội dung kịch bản hay kết quả (nằm trong thư mục từng video).
- **Giới hạn:** chỉ video 07 (đã dựng bằng vidkit) và video 06 (đã khai, chưa dựng được: thiếu giọng cho kịch bản 0.5.0 và bản đồ hợp D-022) có dự án vidkit; test `test_project_ids_are_unique_in_the_whole_repo_start_their_folder_and_are_listed_in_the_niche_index` bắt dự án thiếu mã, trùng mã hay chưa vào mục lục này.
- **Xong khi:** mọi dự án của ngách có hàng ở bảng dưới.
- **Chờ:** chuyển các video khác sang vidkit (EPIC-009W và sau đó).
- **Tiếp theo:** số tiếp theo là `VP-023`.

## 1. Dự án video
Thư mục `produce/` nằm trong thư mục của mỗi video; mỗi dự án là một thư mục con `produce/VP-nnn_<tên>/` có `project.json` và `README.md` (tiến độ chuyển cảnh). Một video có nhiều dự án khi có nhiều bản (ngôn ngữ, bản thử).

| ID | Video | Bản | Thư mục dự án | Trạng thái |
| :--- | :--- | :--- | :--- | :--- |
| VP-001 | `dong-son-short-sword-2026` (video 07) | tiếng Anh | [`dong-son-short-sword-2026/produce/VP-001_en/`](dong-son-short-sword-2026/produce/VP-001_en/README.md) | đã dựng bằng vidkit (EPIC-009R, 2026-11-12) |
| VP-002 | `dong-son-short-sword-2026` (video 07) | tiếng Việt | [`dong-son-short-sword-2026/produce/VP-002_vi/`](dong-son-short-sword-2026/produce/VP-002_vi/project.json) | đã dựng bằng vidkit, chung cảnh với VP-001 (VK-38) |
| VP-003 | `crowned-buddha-altarpiece-2026` (video 06) | tiếng Anh | [`crowned-buddha-altarpiece-2026/produce/VP-003_en/`](crowned-buddha-altarpiece-2026/produce/VP-003_en/README.md) | cảnh đã khai, chưa dựng được: thiếu giọng cho kịch bản 0.5.0 và bản đồ hợp D-022 |
| VP-004 | `crowned-buddha-altarpiece-2026` (video 06) | tiếng Việt | [`crowned-buddha-altarpiece-2026/produce/VP-004_vi/`](crowned-buddha-altarpiece-2026/produce/VP-004_vi/README.md) | như VP-003 |
| VP-006 | `southern-tour-scrolls-2026` | vi | [`southern-tour-scrolls-2026/produce/VP-006_vi/`](southern-tour-scrolls-2026/produce/VP-006_vi/README.md) | Short tiếng Việt đã dựng và kiểm ngày 2026-11-16 ([Results.md](southern-tour-scrolls-2026/Results.md)), chờ owner nghiệm thu điện thoại; bản tiếng Anh: VP-008 |
| VP-007 | `vietnamese-double-sword-2026` | vi | [`vietnamese-double-sword-2026/produce/VP-007_vi/`](vietnamese-double-sword-2026/produce/VP-007_vi/README.md) | script viết lại 2026-11-16, chờ giọng mới để dựng (bản dựng cũ bỏ) |
| VP-008 | `southern-tour-scrolls-2026` | en | [`southern-tour-scrolls-2026/produce/VP-008_en/`](southern-tour-scrolls-2026/produce/VP-008_en/README.md) | Short tiếng Anh dựng bản nháp 2026-11-17 (167,3 s) từ giọng của owner, chờ owner nghe và nghiệm thu điện thoại |
| VP-009 | `southern-tour-scrolls-2026` | vi | [`southern-tour-scrolls-2026/produce/VP-009_vi/`](southern-tour-scrolls-2026/produce/VP-009_vi/README.md) | video dài 16:9 (32 cảnh): `scenes.json` viết xong, `video-check` và lint sạch với giọng giả; chờ giọng thật rồi dựng bản nháp không nhạc, không SFX |
| VP-010 | `southern-tour-scrolls-2026` | en | [`southern-tour-scrolls-2026/produce/VP-010_en/`](southern-tour-scrolls-2026/produce/VP-010_en/README.md) | video dài 16:9 tiếng Anh (32 cảnh, cùng đường camera với VP-009), bản xem trước không giọng; chờ giọng thật |
| VP-015 | `queen-trinh-thi-ngoc-truc-2026` | bản ngắn (9:16) tiếng Việt | [`queen-trinh-thi-ngoc-truc-2026/produce/VP-015_vi/`](queen-trinh-thi-ngoc-truc-2026/produce/VP-015_vi/README.md) | đã dựng `v6 --quality final` & hoàn tất gói TikTok ngày 2026-11-23 (`151,83 s`, `-14,4 LUFS`, `sha256: 05916b09cb70`, `31 cuts`, kèm 9 ảnh `D-133` + `cover_9x16.jpg`), [sẵn sàng đăng TikTok](queen-trinh-thi-ngoc-truc-2026/short/vi/publish/Publish-Pack.md) |
| VP-018 | `tlingit-warrior-dagger-2026` | bản ngắn (9:16) tiếng Anh | [`tlingit-warrior-dagger-2026/produce/VP-018_en/`](tlingit-warrior-dagger-2026/produce/VP-018_en/README.md) | đã dựng `--quality final` ngày 2026-11-25 (`107,07 s`, `25,74 MiB`, `-14,1 LUFS`, `-1,9 dBTP`, `sha256: 3e43c56f4bca`, `c2pa = 0`, theo `D-156`), chờ owner nghiệm thu điện thoại (`HG-3`) *(thử nghiệm nội bộ `VD-02`)* |
| VP-019 | `tlingit-warrior-dagger-2026` | bản ngắn (9:16) tiếng Việt | [`tlingit-warrior-dagger-2026/produce/VP-019_vi/`](tlingit-warrior-dagger-2026/produce/VP-019_vi/README.md) | đã dựng `--quality final` ngày 2026-11-25 (`111,80 s`, `40,07 MiB`, `-14,4 LUFS`, `-1,3 dBTP`, `sha256: a423b27c1345`, `c2pa = 0`, theo `D-156` & `D-084`), chờ owner nghiệm thu điện thoại (`HG-3`) *(thử nghiệm nội bộ `VD-02`)* |
| VP-020 | `indochina-opium-smoking-set-2026` | bản ngắn (9:16) tiếng Việt | [`indochina-opium-smoking-set-2026/produce/VP-020_vi/`](indochina-opium-smoking-set-2026/produce/VP-020_vi/README.md) | đã dựng `--quality final` ngày 2026-11-26 (`98,60 s`, `37,95 MiB`, `-14,3 LUFS`, `-1,2 dBTP`, `sha256: 91ac8ebad4ac`, `c2pa = 0`, theo `D-156`), chờ owner nghiệm thu điện thoại (`HG-3`) |
| VP-022 | `silk-road-persia-tang-nara-2026` | bản dài (16:9) tiếng Anh | [`silk-road-persia-tang-nara-2026/produce/VP-022_en/`](silk-road-persia-tang-nara-2026/produce/VP-022_en/README.md) | đã dựng bản nháp `540p` (`_draft.mp4`, `92.52 MiB`, `490.07 s`) với `7` clip bản đồ động `footage-clip` phong cách vellum cổ + vùng hổ phách (`VA-19a_sc2.mp4`..`VA-19e_sc21.mp4`), `13` nền mở rộng AI, chuẩn `BP-01`, bộ template dark-slate/archival ledger (`VA-29a..j`, `VA-20*`/`21*`/`22*`), nhạc `BGM-20` & chữ sub `~35.6 px`, chờ owner duyệt trước khi `--quality final` (`HG-3`) |
