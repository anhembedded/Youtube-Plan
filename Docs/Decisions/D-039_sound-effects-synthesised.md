# D-039 — AMN-8: tiếng động tự tạo bằng công cụ dựng của kênh; chưa dùng nhạc nền

**Scope:** AMN-8, video thử 02 trở đi
**Date:** 2026-11-07
**Status:** Accepted
**Decided by:** The owner: *"duyet"* (chat, 2026-11-07, SRC-247), trả lời bốn phương án âm thanh dưới đây, trong đó trợ lý đề xuất phương án 1. Trước đó owner thấy video "đơn điệu" và muốn thử hiệu ứng và tiếng động (SRC-244), rồi đồng ý đề xuất ban đầu (SRC-246).

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner quyết; có câu trích |

## 1. Context
Video 02 chỉ có giọng đọc trên hình. Đề xuất ban đầu (SRC-246) là nhạc nền rất nhỏ và tiếng động từ Thư viện âm thanh YouTube, nếu điều khoản cho phép. Trang chính thức của thư viện (SRC-245) nói nhạc và tiếng động "copyright-safe" và dùng được trong video kiếm tiền trên YouTube, nhưng không nói gì về dùng ngoài YouTube. Chiến lược kiểm chứng đăng cùng một video lên TikTok, YouTube Shorts và Facebook Reels (D-012).

## 2. Options
| Option | Benefit | Cost and risk |
| :--- | :--- | :--- |
| 1. Tiếng động tự tạo bằng công cụ dựng của kênh (tiếng gió khi zoom, nốt chuông khi rọi sáng, tiếng sóng nhỏ ở cảnh tàu) | Một file cho ba nền tảng; không chất liệu bên thứ ba; không tốn tiền | Không có nhạc nền; âm thanh đơn giản |
| 2. Nhạc Thư viện YouTube chỉ ở bản YouTube | Nhạc tốt, đúng điều khoản trên YouTube | Hai file khác nhau; khó so số liệu giữa các nền tảng; thêm việc cho owner |
| 3. Tiếng động ElevenLabs Sound Effects | Chất lượng tốt hơn | Tốn credit và phút của owner; chưa kiểm điều khoản thương mại |
| 4. Thư viện YouTube cho cả ba nền tảng | Nhanh | Trang chính thức không cho phép rõ ràng ngoài YouTube |

## 3. Decision
🟢 Phương án 1 kết hợp Phương án 3 dùng chung (cập nhật 2026-11-07):
- **Cập nhật sau khi nghe bản dựng thử:** Âm thanh tổng hợp bằng hàm toán học (`_synth`) nghe quá điện tử, nên owner quyết định tạo **một bộ tiếng động chuẩn dùng chung cho cả kênh** trên giao diện web **ElevenLabs Sound Effects**, lưu tại thư mục chính thức [`Docs/Niches/AMN-8_Museum-Object-Stories/Channel/SFX/`](../Niches/AMN-8_Museum-Object-Stories/Channel/SFX/README.md) (`CH-11`, mã `SFX-01` đến `SFX-05`). Tạo 1 lần duy nhất để dùng lại cho mọi video mà không tốn thêm credit hay phút của owner ở các video sau.
- Công cụ dựng (`render_lib.py`) ưu tiên đọc file âm thanh thật từ `Channel/SFX/` (và giữ hàm `_synth` làm dự phòng tự động khi file chưa tải về). Mức tiếng động đặt theo độ lớn của giọng đọc: tiếng gió (`SFX-01`) thấp hơn khoảng 17 dB, nốt chuông (`SFX-02`) khoảng 15 dB, tiếng sóng (`SFX-03`) khoảng 27 dB; giọng đọc luôn rõ. Chưa dùng nhạc nền trong loạt thử.

## 4. Consequences
- Video 02 khác video 01 thêm ở âm thanh và rọi sáng; ghi ở Results §2a của video 02, số liệu hai video không so được cho riêng một thay đổi.
- Ảnh hưởng (mã): PB-28, AX-3, AX-6, KPI-2, D-012, D-028, EPIC-006J.
