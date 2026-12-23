# AMN-16 — Videos và dự án video

**Thuật ngữ:** [Vocabulary §4](../../../VOCABULARY/README.md#4-thuật-ngữ-bộ-công-cụ-dựng-video-vidkit). **Quyết định:** [D-080](../../../Decisions/D-080_vidkit-produce-folder-and-project-ids.md).

## At a glance
- **Việc:** mục lục các video của ngách AMN-16 và các dự án dựng; mỗi dự án có mã `VP-nnn` vĩnh viễn, một dãy số chung cho cả repo.
- **Không làm:** chép nội dung kịch bản hay kết quả (nằm trong thư mục từng video).
- **Xong khi:** mọi dự án của ngách có hàng ở bảng dưới (test `test_project_ids_are_unique_in_the_whole_repo_start_their_folder_and_are_listed_in_the_niche_index` kiểm).

## 1. Dự án video
| ID | Video | Bản | Thư mục dự án | Trạng thái |
| :--- | :--- | :--- | :--- | :--- |
| VP-035 | `aladdin-hanna-diyab-2026` | bản ngắn (9:16) tiếng Việt | [`aladdin-hanna-diyab-2026/produce/VP-035_vi/`](aladdin-hanna-diyab-2026/produce/VP-035_vi/project.json) | đã dựng `--quality final` ngày 2026-12-15 (88,1 s, giọng nhân bản của owner theo [D-225](../../../Decisions/D-225_amn16-aladdin-video-voice-owner-clone-local.md), hình AI vẽ tái hiện theo [D-226](../../../Decisions/D-226_amn16-aladdin-video-ai-reenactment-images.md)); owner đã duyệt bản dựng, chờ đăng ([Publish-Pack](aladdin-hanna-diyab-2026/Publish-Pack.md)) |
| VP-036 | `aladdin-hanna-diyab-2026` | bản ngắn (9:16) tiếng Việt, bố cục B | [`aladdin-hanna-diyab-2026/produce/VP-036_vi/`](aladdin-hanna-diyab-2026/produce/VP-036_vi/project.json) | đã dựng `--quality final` ngày 2026-12-15 (88,1 s): bản thử với hình chuyển động và chữ trơn theo AMN-8; so với VP-035 ở [Versions](aladdin-hanna-diyab-2026/Versions.md); chờ owner xem |
| VP-098 | `lam-di-vu-trong-phung` | đoạn test ngang (16:9, 720p) tiếng Việt | [`lam-di-vu-trong-phung/produce/VP-098_vi/`](lam-di-vu-trong-phung/produce/VP-098_vi/project.json) | dựng lại test v11 ngày 2026-12-21 từ khung sạch và đường tiếng của bản đó (35,5 s); chờ owner xem |
| VP-048 | `lam-di-vu-trong-phung` | bản preview `SC-01..07` Rev 5 (16:9, tiếng Việt) | [`lam-di-vu-trong-phung/produce/VP-048_vi/`](lam-di-vu-trong-phung/produce/VP-048_vi/project.json) | đang dựng preview từ `PG01–PG07`, `voice/rev5/` (`T001–T033`) và `SFX` Hà Nội `1930` (`2026-12-23`) |
| VP-046 | `ali-baba-forty-thieves-2026` | bản ngắn (9:16) Story Narrative Trailer tiếng Việt (`v3.0`) | [`ali-baba-forty-thieves-2026/produce/VP-046_vi/`](ali-baba-forty-thieves-2026/produce/VP-046_vi/project.json) | đã lập khung sản xuất Tầng 6 theo ngữ pháp *Motion-Comic* (`02_SOURCE_DOSSIER.md`, `06_VISUAL_STORYBOARD.md` `18` nhịp + `ACTING_SHEET` + `Split`/`Inset`, `06b_AUDIO_DESIGN.md`, `18/18` layout preview + trang duyệt HTML); chờ Owner chọn Voice ID và tạo `3` tờ ảnh ([Image Brief](ali-baba-forty-thieves-2026/short/vi/Image-Prompts-Trailer-Motion-Comic.md)) trước khi chạy TTS và dựng video |
