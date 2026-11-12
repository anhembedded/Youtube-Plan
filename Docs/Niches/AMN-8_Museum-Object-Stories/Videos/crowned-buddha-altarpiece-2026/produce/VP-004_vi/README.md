# VP-004 — dự án dựng video `crowned-buddha-altarpiece-2026`, bản tiếng Việt

**Thuật ngữ:** [Vocabulary §4](../../../../../../VOCABULARY/README.md#4-thuật-ngữ-bộ-công-cụ-dựng-video-vidkit). **Quyết định:** [D-080](../../../../../../Decisions/D-080_vidkit-produce-folder-and-project-ids.md), [D-081](../../../../../../Decisions/D-081_vidkit-rebuild-video-07-for-feasibility.md). **Mục lục dự án:** [Videos/README.md](../../../README.md). **Cách dùng:** [USAGE](../../../../../../../tools/vidkit/docs/USAGE.md).

## At a glance
- **Việc:** dự án dựng số `VP-004`: bản tiếng Việt của video 06, cùng dòng thời gian với [VP-003](../VP-003_en/README.md) (dùng chung `scenes.json`); chữ trên hình lấy từ kịch bản Việt qua `{"$lang": ...}`, cụm `say` qua `phrases.vi`.
- **Trạng thái:** chưa dựng được, cùng lý do VP-003 (giọng Việt cho bản 0.5.0, bản đồ).
- **Giới hạn:** như VP-003.
- **Tiếp theo:** theo VP-003.

## 1. Kiểm và dựng
```bash
cd tools/vidkit
python3 -m vidkit video-check "../../Docs/Niches/AMN-8_Museum-Object-Stories/Videos/crowned-buddha-altarpiece-2026/produce/VP-004_vi"
python3 -m vidkit video-make  "../../Docs/Niches/AMN-8_Museum-Object-Stories/Videos/crowned-buddha-altarpiece-2026/produce/VP-004_vi"
```
