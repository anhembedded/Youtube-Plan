# VP-001 — dự án dựng video `dong-son-short-sword-2026`, bản tiếng Anh

**Thuật ngữ:** [Vocabulary §4](../../../../../../VOCABULARY/README.md#4-thuật-ngữ-bộ-công-cụ-dựng-video-vidkit). **Quyết định:** [D-079](../../../../../../Decisions/D-079_vidkit-video-project-in-video-folder.md), [D-080](../../../../../../Decisions/D-080_vidkit-produce-folder-and-project-ids.md). **Mục lục dự án:** [Videos/README.md](../../../README.md). **Bộ công cụ:** [tools/vidkit](../../../../../../../tools/vidkit/docs/README.md).

## At a glance
- **Việc:** dự án dựng số `VP-001` của video 07 (bản tiếng Anh): `project.json` khai báo đầu vào (kịch bản có sổ tài sản, giọng, phụ đề, ảnh, tiếng động), khổ khung và nơi ra `build/` ngay trong thư mục này; bản tiếng Việt là [VP-002](../VP-002_vi/README.md).
- **Không làm:** dự án này chưa dựng được video (cảnh chưa chuyển sang vidkit); bản dựng đang dùng vẫn là `build-manifest.json` ở thư mục cha của video, từ `render_lib.py` cũ.
- **Giới hạn:** `legacy_segments` trỏ tới `segments.py` cũ (cầu nối `FnLayer` của EPIC-009R); `build/` không đưa vào repo.
- **Xong khi:** EPIC-009R: video 07 dựng qua vidkit, hình khớp bản 2026-11-11 từng khung (VK-30).
- **Chờ:** EPIC-009R (chuyển cảnh), EPIC-009S (âm thanh và phụ đề).
- **Tiếp theo:** chuyển từng cảnh theo bảng ở mục 2.

## 1. Kiểm dự án
```bash
cd tools/vidkit
python3 -m vidkit video-check "../../Docs/Niches/AMN-8_Museum-Object-Stories/Videos/dong-son-short-sword-2026/produce/VP-001_en"
```
Truyền thư mục dự án để kiểm một dự án, hoặc thư mục video để kiểm mọi dự án trong `produce/`. Lệnh đọc `project.json`, kiểm mọi đầu vào có tồn tại và đối chiếu sổ tài sản trong mục 7 của kịch bản với các tệp ảnh. Kết quả hiện nay: đầy đủ.

## 2. Tiến độ chuyển cảnh (EPIC-009R)
Cảnh cũ nằm trong `.agents/skills/produce-video/examples/amn8-07/segments.py` (hàm `sc1` đến `sc8`, thời lượng giây theo bản dựng 2026-11-11).

| Cảnh | Hàm cũ, giây | Hiệu ứng theo kịch bản | Trạng thái chuyển |
| :--- | :--- | :--- | :--- |
| SC-1 | `sc1`, 8 | FX-01, FX-02, FX-03 | chưa chuyển |
| SC-2 | `sc2`, 12 | FX-02, FX-03, FX-05 | chưa chuyển |
| SC-3 | `sc3`, 14 | FX-01, FX-06, FX-07 | chưa chuyển |
| SC-4 | `sc4`, 13 | FX-08, FX-01, FX-07 | chưa chuyển |
| SC-5 | `sc5`, 14 | FX-01, FX-02, FX-07 | chưa chuyển |
| SC-6 | `sc6`, 11 | FX-01, FX-07 | chưa chuyển |
| SC-7 | `sc7`, 14 | FX-06, FX-04, FX-01, FX-09 | chưa chuyển |
| SC-8 | `sc8`, 12 | FX-01, FX-10 | chưa chuyển |

Mỗi hàng đổi sang "đã chuyển" chỉ khi cảnh dựng qua vidkit khớp bản cũ trong dung sai đo được (VK-30), kèm số liệu ở `Results.md` của video.
