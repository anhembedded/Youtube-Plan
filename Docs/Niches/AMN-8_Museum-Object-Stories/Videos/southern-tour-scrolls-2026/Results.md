**Status:** Draft

# Kết quả — Video 08 của AMN-8, Short "Cuộn Nam tuần" (`produce/VP-006_vi`)

| Field | Value |
| :--- | :--- |
| Hiện vật chính | *Nam tuần đồ*, cuộn ba của Khang Hy, The Metropolitan Museum of Art, mã `1979.5a–d` |
| Bản kịch bản | [S3_short_script_vi.md](S3_short_script_vi.md) bản 0.3 (kịch bản của owner, 12 cảnh) |
| Ai điền | Owner báo số phút sau mỗi khâu của mình; trợ lý ghi ngay. Thời gian máy chạy trợ lý ghi riêng |
| Next step | Owner xem bản dựng chất lượng final trên điện thoại (cổng nghiệm thu), rồi đăng |

Chỉ ghi số đo thật; ước tính ghi rõ là ước tính.

## 1. Giờ làm từng khâu của owner (`KPI-7`)
| Khâu | Ngày | Phút | Ghi chú |
| :--- | :--- | :--- | :--- |
| Đọc to và duyệt kịch bản Short | | | Owner chưa báo số phút |
| Thu giọng (12 clip theo cảnh) | | | Owner chưa báo số phút |
| Xem bản dựng, góp ý (nhiều vòng trong ngày 2026-11-16) | 2026-11-16 | | Owner chưa báo số phút |
| Nghiệm thu trên điện thoại | | | |
| Đăng | | | |
| **Tổng** | | | |

## 2. Kiểm bản dựng (`review-video`, tự kiểm có ghi số đo, D-127)
Phiên bản đã kiểm: `produce/VP-006_vi/build/southern-tour-scrolls-2026-vi.mp4`, 176,4 giây, 1080 × 1920, dựng chất lượng nháp (`--quality sample`).

| Phiên bản | SHA-256 (12) | Ngày | Kết luận | Chặn / Cao / Thấp | Tóm tắt |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Bản dựng 2026-11-16, nhạc 22 dB dưới giọng (D-132); số đo: −14,7 LUFS, đỉnh −1,3 dBTP | `e0da96bd7d35` | 2026-11-16 | Sẵn sàng cho owner xem điện thoại | `0 / 0 / 0` | Chỉ đổi mức nhạc và đích đỉnh thật; các mục khác như dòng dưới |
| Bản dựng 2026-11-16 (sau sửa dòng nguồn SC-9, SC-10) | `5968b3b486c5` | 2026-11-16 | Sẵn sàng cho owner xem điện thoại, sau khi dựng lại chất lượng final | `0 / 1 / 3` | Số đo đạt; sửa hai dòng nguồn sai; giọng đọc ghi "AI" đã được owner xác nhận |

Số đo (probe, mọi khung hình): loudness −14,6 LUFS và đỉnh −1,0 dBTP đạt; không khoảng lặng từ 0,8 giây trong lời đọc; không khung đen; không hình đứng từ 1,5 giây (đoạn đứng yên dài nhất 1 giây); lọc chớp sáng đạt; âm và hình dài bằng nhau (176,40 giây); 38,7 MiB (dưới 50 MiB, D-028); không dấu C2PA.

**Đã sửa trong lần kiểm này (cao)**
- Dòng nguồn SC-10 ghi `1984.16a–c` trong lúc hình là cuộn `1979.5a–d` của Khang Hy (IM-6, IM-7): đã ghi cả hai mã.
- Dòng nguồn SC-9 chưa nói nền hộp được mở rộng thêm (AX-8): đã ghi "nền mở rộng" ([D-126](../../../../Decisions/D-126_amn8-extend-backdrop-of-small-pictures.md)).

**Đã xác nhận (cao)**
- Thẻ kết ghi "Giọng đọc: AI": owner xác nhận giọng của 12 clip là giọng tổng hợp (chat 2026-11-16), giữ nguyên dòng này (PO-1, D-048, D-127); `Publish-Pack.md` đã ghi "Giọng đọc AI".

**Độ dài:** 176,4 giây, owner giữ nguyên ([D-131](../../../../Decisions/D-131_amn8-short-nam-tuan-keeps-2m56.md)); owner đã dựng bản final.

**Thấp**
- Dòng nguồn SC-1 viết tiếng Anh, các cảnh sau tiếng Việt (RE-9).
- TX-1: 10 cue nguồn đọc nhanh hơn 20 ký tự mỗi giây, cao nhất cue 37 (26,6); chưa có giới hạn đã kiểm cho tiếng Việt, owner đọc trên điện thoại.
- MO-7: từ giây 13 đến 65 chỉ có cảnh lia, chưa có hiện vật hay chữ mới; owner đã chọn cú lia liền mạch.

**Chưa kiểm được:** âm thanh (tên riêng, độ rõ trên loa điện thoại, mức nhạc: AU-7, AU-8); chữ bị giao diện ứng dụng che (TX-7, xem trên điện thoại); chuyển động như video, vì trợ lý chỉ đọc khung hình và số đo; `segments.py check` (kiểm chữ đè mặt) chưa chạy, nhưng lint của vidkit (chữ chồng chữ, dòng nguồn) đạt. Bản xem chưa dựng chất lượng final: chất lượng nháp làm nét nhỏ của tranh nén mạnh (PSNR 32,5 dB so với 36,3 dB ở chất lượng final trên giây 46 đến 48).

## 3. Sau khi đăng
| Việc | Giá trị |
| :--- | :--- |
| Link YouTube Shorts | |
| Link TikTok (bản tiếng Việt, D-048) | |
| Link Facebook Reels | |
| Giờ đăng | |
