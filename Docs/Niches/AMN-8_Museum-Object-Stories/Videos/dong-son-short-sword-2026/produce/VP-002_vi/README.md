# VP-002 — dự án dựng video `dong-son-short-sword-2026`, bản tiếng Việt

**Thuật ngữ:** [Vocabulary §4](../../../../../../VOCABULARY/README.md#4-thuật-ngữ-bộ-công-cụ-dựng-video-vidkit). **Quyết định:** [D-080](../../../../../../Decisions/D-080_vidkit-produce-folder-and-project-ids.md), [D-081](../../../../../../Decisions/D-081_vidkit-rebuild-video-07-for-feasibility.md). **Mục lục dự án:** [Videos/README.md](../../../README.md). **Cách dùng:** [USAGE](../../../../../../../tools/vidkit/docs/USAGE.md).

## At a glance
- **Việc:** dự án dựng số `VP-002`: bản tiếng Việt của video 07, **cùng dòng thời gian** với [VP-001](../VP-001_en/README.md) (`inputs.scenes` trỏ vào `scenes.json` của VP-001); khác ở kịch bản, giọng và phụ đề tiếng Việt (thư mục `vi/`), chữ `{"$lang": ...}` và bảng `phrases.vi`.
- **Trạng thái:** **đã dựng bằng vidkit** (73,6 s, độ dài theo giọng Việt), VK-38.
- **Chờ:** owner xem.
- **Giới hạn:** chỉ thẻ câu hỏi ở SC-7 có chữ Việt (theo kịch bản Việt); các chữ khác trên hình dùng chữ của bản gốc.
- **Tiếp theo:** theo VP-001.

## 1. Kiểm và dựng
```bash
cd tools/vidkit
python3 -m vidkit video-check "../../Docs/Niches/AMN-8_Museum-Object-Stories/Videos/dong-son-short-sword-2026/produce/VP-002_vi"
python3 -m vidkit video-make  "../../Docs/Niches/AMN-8_Museum-Object-Stories/Videos/dong-son-short-sword-2026/produce/VP-002_vi"
```
