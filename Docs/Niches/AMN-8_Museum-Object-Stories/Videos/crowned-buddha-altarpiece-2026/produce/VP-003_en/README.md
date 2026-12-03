# VP-003 — dự án dựng video `crowned-buddha-altarpiece-2026`, bản tiếng Anh

**Thuật ngữ:** [Vocabulary §4](../../../../../../VOCABULARY/README.md#4-thuật-ngữ-bộ-công-cụ-dựng-video-vidkit). **Quyết định:** [D-080](../../../../../../Decisions/D-080_vidkit-produce-folder-and-project-ids.md), [D-081](../../../../../../Decisions/D-081_vidkit-rebuild-video-07-for-feasibility.md). **Mục lục dự án:** [Videos/README.md](../../../README.md). **Cách dùng:** [USAGE](../../../../../../../tools/vidkit/docs/USAGE.md).

## At a glance
- **Việc:** dự án dựng số `VP-003` của video 06 (bản tiếng Anh) theo kịch bản **0.5.0**: `scenes.json` khai tám cảnh bằng dữ liệu; bản tiếng Việt là [VP-004](../VP-004_vi/README.md), dùng chung `scenes.json` này.
- **Trạng thái:** **chưa dựng được**: các đầu vào còn thiếu hay lệch (mục dưới).
- **Chờ:** (1) giọng và phụ đề cho kịch bản 0.5.0 (hiện `clips/VA-07_voice.mp3` là giọng của bản 0.4.3); (2) bản đồ `VA-03` hợp D-022; (3) hàng `VA-02` của sổ tài sản.
- **Giới hạn:** `scenes.json` được viết theo ảnh và kịch bản, chưa thử với giọng thật: các hộp camera đọc từ ảnh, mốc thời gian đặt theo cụm lời (`say`), cụm trong thẻ SC-5 dùng độ lệch giây phải chỉnh sau khi có giọng.
- **Bản đồ `VA-03` hiện vẽ đường ranh giới giữa các nước và nhãn CAMBODIA, VIETNAM**, trái D-022 (không đường biên quốc gia); `scenes.json` khai đúng điều bản đồ vẽ (`country_borders`) nên gói ngách AMN-8 từ chối dựng SC-6 (`MAP-LAYER`) cho tới khi có bản đồ mới chỉ có đường bờ biển; kịch bản 0.5.0 cũng đổi điểm đến thành vùng TP. Hồ Chí Minh (bản đồ cũ đánh dấu Biên Hòa).
- **Sổ tài sản:** `video-check` báo `VA-02` (đồ họa thước đo, nay là `scale-bracket` của vidkit) không có tệp; hàng này nên ghi "bỏ" hoặc nêu tệp.
- **Tiếp theo:** khi có giọng và bản đồ mới: `video-subtitles`, chỉnh mốc và hộp bằng `video-frame`, rồi `video-make`.

## 1. Kiểm và dựng
```bash
cd tools/vidkit
python3 -m vidkit video-check "../../Docs/Niches/AMN-8_Museum-Object-Stories/Videos/crowned-buddha-altarpiece-2026/produce/VP-003_en"
python3 -m vidkit video-make  "../../Docs/Niches/AMN-8_Museum-Object-Stories/Videos/crowned-buddha-altarpiece-2026/produce/VP-003_en"
```
