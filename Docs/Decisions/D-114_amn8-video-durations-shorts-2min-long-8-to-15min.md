# D-114 — AMN-8: Chuẩn hóa thời lượng video — Shorts trung bình 2 phút, Video dài 8 đến 15 phút

**Scope:** AMN-8 (Objects of Asia) và định hướng sản xuất nội dung video toàn dự án
**Date:** 2026-11-15
**Status:** Accepted
**Decided by:** The owner, chat 2026-11-15: *"short trung bình 2 phút nhé, Video dài thì 8 đến 15 phút"*

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner quyết định chuẩn hóa thời lượng định dạng nội dung cho kênh |

## 1. Context
- Ban đầu, các kịch bản Shorts của AMN-8 được giới hạn trong khoảng 60–75 giây (theo quy chuẩn Shorts truyền thống dưới 60s để đảm bảo nhịp lướt nhanh).
- Từ cuối năm 2024, nền tảng YouTube Shorts đã chính thức mở rộng giới hạn video ngắn lên đến 3 phút (180 giây).
- Qua các video thử nghiệm ban đầu (từ video 01 đến video 08), thời lượng 60–75 giây bộc lộ nhiều điểm nghẽn:
  1. **Nén thông tin quá mức:** Người viết phải cắt gọt tối đa để ép vào 60s, khiến nhịp đọc bị dồn dập, mất đi chất điềm đạm, trò chuyện ấm áp (*Warm Conversational*, `CH-8`, [D-034](D-034_channel-tone-warm-conversational.md), [D-055](D-055_amn8-voice-first-narration-and-owner-read-aloud.md)).
  2. **Thiếu không gian cho tư liệu gợi hình & B-roll:** Khung tư liệu 3 tầng ([D-113](D-113_amn8-contextual-broll-and-copyright-guardrails.md)) với tranh khắc dân tộc học, bối cảnh lịch sử rất khó phát huy trọn vẹn nếu clip chỉ có 60 giây.
  3. **Video dài chưa có chuẩn cụ thể:** Kế hoạch video dài trước đây (D-012, D-104) dao động hoặc chưa xác định ngưỡng tối ưu về mặt thuật toán và phân phối doanh thu.

## 2. Decision
🟢 Thiết lập khung thời lượng chuẩn hóa cho hai định dạng sản xuất của AMN-8:

### 2.1. Shorts (Khung dọc 9:16) — Trung bình 2 phút (khoảng 110–130 giây)
- **Thời lượng mục tiêu:** Dao động linh hoạt trong khoảng 110 đến 130 giây (trung bình 2 phút, tối đa không quá 3 phút theo quy định của YouTube Shorts).
- **Cấu trúc nhịp điệu:**
  - Lời thoại từ 220 đến 260 từ (tiếng Việt) và 200 đến 240 từ (tiếng Anh).
  - Tốc độ đọc đĩnh đạc (~110–125 từ/phút), có khoảng nghỉ thở tự nhiên (`[short pause]`, 0.5–1.0s) giữa các ý chính ([D-105](D-105_vidkit-pacing-marks-and-report.md)).
  - Đủ không gian triển khai trọn vẹn: Nghịch lý thị giác đầu video (`AX-1`) -> Khám phá giải phẫu chi tiết vật liệu (`AX-4`) -> Cơ chế khớp nối độc đáo -> Đối chiếu thực chiến vs nghi lễ (`AX-6`) -> Ứng dụng võ học & yếu tố bất ngờ kèm B-roll Oger 1908 ([D-113](D-113_amn8-contextual-broll-and-copyright-guardrails.md)) -> Câu hỏi gợi mở triết lý sinh tồn & Thẻ bảo tàng minh bạch (`AX-8`, `AX-10`).

### 2.2. Video Dài (Khung ngang 16:9) — *(Cập nhật 2026-11-27 theo [D-163](D-163_remove-long-form-duration-cap-natural-runtime.md): Bỏ trần 8–15 phút, giữ thời lượng tự nhiên theo nội dung)*
- **Thời lượng mục tiêu:** Không áp khung phút cứng; chiều sâu nội dung & bằng chứng tự quyết định độ dài (`1920×1080`, `30fps`). *(Ghi chú gốc 2026-11-15 là `8–15 phút`; phần giới hạn thời lượng Video Dài đã được [D-163](D-163_remove-long-form-duration-cap-natural-runtime.md) gỡ bỏ ngày 2026-11-27; chuẩn Shorts `9:16` ~2 phút ở §2.1 vẫn giữ nguyên).*
- **Ý nghĩa kinh tế & thuật toán:**
  - Mốc tối thiểu 8 phút của YouTube chỉ là ngưỡng tham khảo kỹ thuật để bật **Quảng cáo giữa video (Mid-roll ads)** khi kênh đủ điều kiện tham gia YouTube Partner Program (YPP, `Clarify 2.0`, `D-012`) — không ép cắt hay độn nội dung để đạt khung phút cố định.
  - Đạt độ sâu của một bộ phim tài liệu văn hóa / bảo tàng ngắn chuyên sâu, giữ chân người xem yêu thích lịch sử thực thụ (Audience Retention & Watch Time).
- **Cấu trúc nhiều hồi (Multi-Act Narrative):**
  - **Act 1 — Khởi đầu & Nghịch lý (The Visual Paradox & First Glimpse):** 1:30 – 2:00.
  - **Act 2 — Giải phẫu Kiệt tác (Anatomy of Craftsmanship & Metallurgy):** 2:30 – 3:30.
  - **Act 3 — Bối cảnh Lịch sử & Văn hóa Triều đình (Court Decorum vs Martial Reality):** 2:30 – 3:30.
  - **Act 4 — Nghệ thuật Ẩn mình & Đôi bàn tay Thợ thủ công (The Art of Concealment & Guilds):** 2:00 – 3:00.
  - **Act 5 — Võ học Cổ truyền, Hành trình Di sản & Suy ngẫm (Martial Culture & Museum Legacy):** 1:30 – 2:30.

## 3. Consequences
- **Áp dụng ngay cho Video 09 (`vietnamese-double-sword-2026`):**
  1. Mở rộng kịch bản Shorts song ngữ từ 72 giây lên ~2 phút (~120 giây) theo cấu trúc chi tiết, đĩnh đạc và giàu chất điện ảnh hơn.
  2. Xây dựng đề cương chi tiết kịch bản Video Dài 16:9 (8–15 phút) phục vụ sản xuất bản ngang.
- **Cập nhật tài liệu kênh:**
  - Cập nhật [Editorial-and-Trust.md](../Niches/AMN-8_Museum-Object-Stories/Channel/Editorial-and-Trust.md) (`CH-8`).
  - Cập nhật [Docs/README.md](../README.md) bảng Decisions.
