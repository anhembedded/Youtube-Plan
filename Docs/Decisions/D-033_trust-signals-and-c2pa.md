# D-033 — AMN-8: năm dấu hiệu tin cậy trong mọi video từ video 02; C2PA của file giọng xử lý như video 01

**Scope:** AMN-8, mọi video từ video thử 02 ([Dấu hiệu tin cậy](../Niches/AMN-8_Museum-Object-Stories/Research/Trust-Signals.md))
**Date:** 2026-11-07
**Status:** Accepted
**Decided by:** The owner: *"duyệt Mình đề xuất làm cả 5,, dyệt A."* (chat, 2026-11-07, SRC-227). Dịch: duyệt làm cả 5 đề xuất; duyệt phương án A cho C2PA.

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner quyết; có câu trích |

## 1. Context
Owner muốn người xem biết nội dung đã xác thực và hình là thật. Giọng đọc là AI, nên không được nói "không dùng AI". File giọng ElevenLabs có chữ ký C2PA (SRC-226); YouTube tự gắn nhãn không gỡ được khi file có C2PA (SRC-224).

## 2. Options
Năm đề xuất và ba phương án C2PA ở [Trust-Signals §2, §3](../Niches/AMN-8_Museum-Object-Stories/Research/Trust-Signals.md).

## 3. Decision
- 🟢 Làm cả 5: (1) thẻ hiện vật 3 giây cuối theo dạng ghi nguồn của bảo tàng; (2) dòng "Real museum photograph · The Cleveland Museum of Art" ở góc trên 2 đến 3 giây đầu, thẻ cuối có "Narration: AI voice"; (3) khối minh bạch đầu mô tả; (4) bình luận ghim có nguồn và đường báo lỗi; (5) trang giới thiệu kênh "How we make these videos". (1) đến (3) vào kiểu dựng chung từ video 02.
- 🟢 C2PA phương án A: dựng lại bằng ffmpeg như video 01; kênh tự khai báo bằng chữ (D-031). Xét lại phương án C ở Plan.

## 4. Consequences
- D-031 giữ; câu khai báo trong mô tả viết đầy đủ hơn theo (3).
- Video 02: kịch bản S-2 §5, §8 và nghiệm thu thêm các mục trên; owner đăng (4) và dán (5).
- Ảnh hưởng (mã): D-031, D-018, PB-7, PB-11, PB-21, R-6, C5 d, O1.
