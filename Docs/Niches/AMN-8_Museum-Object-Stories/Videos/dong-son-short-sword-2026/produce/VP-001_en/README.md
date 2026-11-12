# VP-001 — dự án dựng video `dong-son-short-sword-2026`, bản tiếng Anh

**Thuật ngữ:** [Vocabulary §4](../../../../../../VOCABULARY/README.md#4-thuật-ngữ-bộ-công-cụ-dựng-video-vidkit). **Quyết định:** [D-080](../../../../../../Decisions/D-080_vidkit-produce-folder-and-project-ids.md), [D-081](../../../../../../Decisions/D-081_vidkit-rebuild-video-07-for-feasibility.md). **Mục lục dự án:** [Videos/README.md](../../../README.md). **Cách dùng:** [USAGE](../../../../../../../tools/vidkit/docs/USAGE.md).

## At a glance
- **Việc:** dự án dựng số `VP-001` của video 07 (bản tiếng Anh): `project.json` khai báo đầu vào; `scenes.json` khai tám cảnh bằng dữ liệu; kết quả dựng ở `build/` (không vào Git), `build-manifest.json` cạnh `project.json`.
- **Trạng thái:** **đã dựng bằng vidkit** (72,5 s, 1080 × 1920, 30 fps, −14,0 LUFS), báo cáo khả thi ở [Feasibility.md](Feasibility.md); bản tiếng Việt là [VP-002](../VP-002_vi/README.md), dùng chung `scenes.json` này.
- **Chờ:** owner xem video và kịch bản được viết lại (D-081).
- **Giới hạn:** `legacy_segments` còn trỏ tới `segments.py` cũ (chỉ để tham chiếu, không còn dùng để dựng); bốn đoạn hình đứng 1,7 đến 2,3 giây và năm khoảng lặng trong lời do `video-review` báo cần người xem.
- **Tiếp theo:** khi kịch bản được viết lại, khai lại cảnh trong `scenes.json` và chạy `video-make`.

## 1. Kiểm và dựng
```bash
cd tools/vidkit
python3 -m vidkit video-check "../../Docs/Niches/AMN-8_Museum-Object-Stories/Videos/dong-son-short-sword-2026/produce/VP-001_en"
python3 -m vidkit video-make  "../../Docs/Niches/AMN-8_Museum-Object-Stories/Videos/dong-son-short-sword-2026/produce/VP-001_en"
```
