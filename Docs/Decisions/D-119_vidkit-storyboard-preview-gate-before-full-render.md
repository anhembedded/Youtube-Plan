# D-119 — Quy trình dựng: Thêm cổng duyệt Storyboard tĩnh (`video-frame`) trước khi thu giọng và render toàn bộ video

**Scope:** Quy trình sản xuất video toàn dự án (AMN-8, AMN-13) và bộ công cụ vidkit
**Date:** 2026-11-15
**Status:** Accepted
**Decided by:** The owner, chat 2026-11-15: *"Sau bước 5 thì bạn dựng cho tui storybook, rồi mới bước 6, hay phải có biowcs 6 mới dượng dc story bôk ta? ... OKi làm đi nhé, update quy trình nhé."*

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner quyết định bổ sung cổng duyệt Storyboard tĩnh trước khi render toàn bộ video |

## 1. Context
- Trong quy trình sản xuất video trước đây (D-026, produce-video steps 5–9), sau khi kịch bản và tài nguyên ảnh được chuẩn bị, hệ thống thường đi thẳng tới khâu tạo giọng đọc (`.srt`), lập `scenes.json` và render toàn bộ video (`video-make`).
- Việc render toàn bộ video (đặc biệt các video dài 2 phút đến 15 phút) tốn nhiều phút xử lý đồ họa của máy tính và tốn thời gian kiểm tra lại của owner nếu góc máy Ken Burns, tỷ lệ phóng đại (loupe), vị trí thước đo HUD hoặc phụ đề chưa ưng ý.
- Khi owner hỏi về việc dựng Storyboard / Storybook sau bước chuẩn bị tài nguyên (Bước 5), hai bên thống nhất chuẩn hóa một cổng duyệt thị giác tĩnh (Storyboard Preview Gate) ngay khi có `scenes.json` sơ bộ mà chưa cần file giọng đọc hay render cả video.

## 2. Decision
🟢 **Phân tách và chuẩn hóa Bước dựng mẫu thành 2 chặng:**

### 2.1. Bước 6a — Soạn `scenes.json` & Xuất Storyboard tĩnh (`video-frame`):
- Ngay sau Bước 5 (tài nguyên ảnh đã tải đủ vào `images/` và thẻ bảo tàng đã sẵn sàng):
  1. Khởi tạo dự án `produce/VP-nnn_<lang>/` bằng lệnh `vidkit video-new`.
  2. Soạn thảo file cấu hình phân cảnh `scenes.json` xác định góc camera, vùng crop ảnh, hiệu ứng thị giác (`FX-01`..`FX-10`), thước đo, kính lúp phóng đại, và văn bản phụ đề/tiêu đề cho từng cảnh.
  3. Dùng lệnh **`python -m vidkit video-frame <project> --at ...`** để xuất ra **bộ ảnh Storyboard / Contact Sheet tĩnh (mỗi cảnh 1 khung hình độ phân giải 1080×1920)** đại diện cho toàn bộ các cảnh trong kịch bản.
  4. Trình bộ Storyboard cho owner duyệt trước:
     - Góc máy cận cảnh chi tiết (không bị lệch, không che mất điểm đắt giá của hiện vật).
     - Bố cục chữ phụ đề, thẻ nhãn, thước đo caliper HUD (`CS-007`, `AX-12`).
     - Tỷ lệ màu sắc và các lớp đồ họa.

### 2.2. Bước 6b — Thu giọng, Khớp phụ đề & Render video chuyển động (`video-make`):
- Chỉ sau khi owner duyệt bộ Storyboard ở Bước 6a:
  1. Thu/tạo file giọng đọc AI thật (`voice.mp3`).
  2. Đồng bộ phụ đề chuẩn mili-giây bằng `video-subtitles` / `make_srt.py`.
  3. Bấm lệnh `video-make` để render toàn bộ video chuyển động hoàn chỉnh.
  4. Chạy kiểm toán video độc lập và bàn giao owner kiểm trên điện thoại.

## 3. Consequences
- Giảm thiểu tối đa việc phải render lại toàn bộ video khi cần chỉnh sửa góc máy hoặc vị trí chữ.
- Cập nhật quy trình tại:
  - `Docs/Niches/AMN-8_Museum-Object-Stories/Workflow/Video-Workflow.md` (Bước 5).
  - `.agents/skills/produce-video/SKILL.md` (Bước 6).
  - `.agents/skills/use-vidkit/SKILL.md` (Bước 2 & 3).
  - [Docs/README.md](../README.md) bảng Decisions.
