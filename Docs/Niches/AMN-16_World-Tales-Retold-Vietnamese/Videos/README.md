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
