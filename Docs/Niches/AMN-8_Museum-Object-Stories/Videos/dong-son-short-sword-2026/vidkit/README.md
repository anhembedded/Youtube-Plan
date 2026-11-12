# Dự án vidkit của video `dong-son-short-sword-2026` (bản tiếng Anh)

**Thuật ngữ:** [Vocabulary §4](../../../../../VOCABULARY/README.md#4-thuật-ngữ-bộ-công-cụ-dựng-video-vidkit). **Quyết định:** [D-079](../../../../../Decisions/D-079_vidkit-video-project-in-video-folder.md). **Bộ công cụ:** [tools/vidkit](../../../../../../tools/vidkit/docs/README.md).

## At a glance
- **Việc:** mọi thứ để dựng video 07 bằng vidkit nằm trong thư mục này và thư mục cha của video, để kiểm soát ở một chỗ: `project.json` khai báo đầu vào (kịch bản có sổ tài sản, giọng, phụ đề, ảnh, tiếng động), khổ khung và nơi ra; bản tiếng Việt có dự án riêng ở [`../vi/vidkit/`](../vi/vidkit/project.json).
- **Không làm:** dự án này chưa dựng được video (cảnh chưa chuyển sang vidkit); bản dựng đang dùng vẫn là `build-manifest.json` ở thư mục cha, từ `render_lib.py` cũ.
- **Giới hạn:** `legacy_segments` trỏ tới `segments.py` cũ (cầu nối FnLayer của EPIC-009R); đầu ra đi vào `../build/vidkit/` (thư mục `build` không đưa vào repo).
- **Xong khi:** EPIC-009R: video 07 dựng qua vidkit, hình khớp bản 2026-11-11 từng khung (VK-30).
- **Chờ:** EPIC-009R (chuyển cảnh), EPIC-009S (âm thanh và phụ đề).
- **Tiếp theo:** chuyển từng cảnh theo bảng ở mục 2.

## 1. Kiểm dự án
```bash
cd tools/vidkit
python3 -m vidkit video-check "../../Docs/Niches/AMN-8_Museum-Object-Stories/Videos/dong-son-short-sword-2026"
```
Lệnh đọc `vidkit/project.json`, kiểm mọi đầu vào có tồn tại và đối chiếu sổ tài sản trong mục 7 của kịch bản với các tệp ảnh (ID khớp, nguồn và giấy phép đã ghi). Kết quả hiện nay: đầy đủ, cả bản tiếng Anh và bản tiếng Việt (bản tiếng Việt dùng lại sổ tài sản của bản gốc: khóa `register`).

## 2. Tiến độ chuyển cảnh (EPIC-009R)
Cảnh cũ nằm trong `.agents/skills/produce-video/examples/amn8-07/segments.py` (hàm `sc1` đến `sc8`, thời lượng giây theo bản dựng 2026-11-11).

| Cảnh | Hàm cũ, giây | Hiệu ứng theo kịch bản | Trạng thái chuyển |
| :--- | :--- | :--- | :--- |
| SC-1 | `sc1`, 8 | FX-01, FX-02 | chưa chuyển |
| SC-2 | `sc2`, 12 | FX-06 | chưa chuyển |
| SC-3 | `sc3`, 14 | FX-04, FX-01 | chưa chuyển |
| SC-4 | `sc4`, 13 | FX-03 | chưa chuyển |
| SC-5 | `sc5`, 14 | FX-02 | chưa chuyển |
| SC-6 | `sc6`, 11 | FX-01, FX-07 | chưa chuyển |
| SC-7 | `sc7`, 14 | FX-08, FX-02 | chưa chuyển |
| SC-8 | `sc8`, 12 | FX-01, FX-09, FX-10 | chưa chuyển |

Mỗi hàng đổi sang "đã chuyển" chỉ khi cảnh dựng qua vidkit khớp bản cũ trong dung sai đo được (VK-30), kèm số liệu ở `Results.md` của video.
