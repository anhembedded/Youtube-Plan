# D-073 — `vidkit`: đẩy khung vào ffmpeg qua ống; đo tệp bằng ffprobe, tự lùi về `ffmpeg -i` khi thiếu ffprobe

**Scope:** mô-đun `media` và `qa` của `vidkit` (EPIC-009Z, câu hỏi mở của SAD)
**Date:** 2026-11-11
**Status:** Accepted (mức B: trợ lý chọn và ghi; owner có thể đổi)
**Decided by:** Trợ lý, từ kết quả chạy walking skeleton trên Linux và trên Windows của owner (chạy bốn tầng test và lệnh `build`, 2026-11-11)

| Label | Meaning |
| :--- | :--- |
| 🟡 Trợ lý quyết, owner xem lại | chọn cách làm trong phạm vi đã duyệt; không đổi phạm vi, tiền hay công cụ |

## 1. Context
SAD để mở hai câu hỏi cho skeleton trả lời bằng chạy thật: (a) đẩy khung vào ffmpeg qua ống hay qua tệp tạm; (b) cách đo thông tin tệp. Máy Windows của owner có `ffmpeg` nhưng không có `ffprobe` trên PATH, nên bước đo tệp lỗi ở lần chạy đầu.

## 2. Options
| Option | Điểm mạnh | Điểm yếu |
| :--- | :--- | :--- |
| A. Khung qua ống `rawvideo`; chỉ dùng `ffprobe` | Đơn giản | Hỏng trên máy thiếu `ffprobe` (đã xảy ra) |
| B. Khung qua ống; `ffprobe` trước, lùi về đọc `ffmpeg -i` khi thiếu | Chạy trên cả máy chỉ có `ffmpeg`; không thêm công cụ | Phải giữ bộ đọc banner của `ffmpeg -i` |
| C. Khung ghi PNG tạm rồi ffmpeg đọc | Dễ gỡ lỗi | Chậm hơn và tốn đĩa; chưa có lý do đo được |

## 3. Decision
🟡 Phương án B.
1. **Khung qua ống `rawvideo`** (đã chạy trên Linux và Windows, 60 khung); không làm tệp tạm.
2. **Đo tệp:** `FallbackProbe` thử `FfprobeProbe`; chỉ khi báo `ToolNotFound` mới dùng `FfmpegInfoProbe`. Đây là hai cài đặt của cùng cổng `MediaProbe`, nên không đổi mô-đun nào khác.
3. Cùng cách lùi với `probe.py` của bộ kiểm video hiện có, vốn đã có đường lui này.

## 4. Consequences
- SPEC thêm `VK-51`; SAD §9 đóng câu hỏi mở "ống hay tệp tạm"; SKELETON ghi kết quả chạy.
- Ảnh hưởng (mã): R-14, R-19, C1, D-071, D-072.
