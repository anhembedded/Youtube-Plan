# Dữ liệu meme 2010–2026 — nguồn và cách chọn lọc

## File dữ liệu

- `Cau-noi-meme-toan-bo-2010-2026.csv` — do **chủ kênh cung cấp** (2026-12-18),
  1,858 dòng dữ liệu + 1 dòng tiêu đề, 1,507,882 byte,
  SHA-256 `509be43a822c5c8e643993e1d50f8f465ba73a60dc9d62652ba4a3a9d21dc6b6`.
- Cột: `STT chung, Phần, Tiêu đề mục gốc, Mục nhỏ, Câu meme, Năm / thời kỳ,
  Nguồn gốc, Ý nghĩa / cách dùng, Mức chắc chắn, Chi tiết đầy đủ theo bảng gốc`.
- Đây là dữ liệu tổng hợp tham khảo, không phải nguồn học thuật: mỗi dòng tự
  ghi mức chắc chắn; dòng “Trung bình/Chưa kiểm chứng” không được dẫn như sự
  thật chắc chắn trên video/mô tả. Khi cần nêu năm/nguồn gốc trên hình, kiểm
  chứng lại và không ghi ngày tháng chưa có nguồn.

## Cấu trúc 17 phần

| Phần | Số dòng |
|---|---|
| Phần 1: Meme mạng Việt Nam 2010–2016 | 100 |
| Phần 2: Meme mạng Việt Nam 2017–2026 | 146 |
| Phần 3: Lồng tiếng HTV7/TVB/hoạt hình | 70 |
| Phần 4: Game, streamer, esports | 137 |
| Phần 5: Phim Việt, truyền hình, show giải trí | 100 |
| Phần 6: TikTok và tiếng lóng Gen Z | 135 |
| Phần 7: Quốc tế du nhập, quảng cáo, nhạc chế | 135 |
| Phần 8: HTV7/TVB bổ sung, VOZ, Facebook page | 139 |
| Phần 9: Nước ngoài tiếng Anh/toàn cầu | 110 |
| Phần 10: Trung Quốc | 111 |
| Phần 11: Hàn Quốc, Nhật Bản/anime, nước khác | 85 |
| Phần 12: Bóng đá, thể thao | 91 |
| Phần 13: Doanh nhân, tài chính, chứng khoán, crypto, bất động sản | 140 |
| Phần 14: Xã hội, sự kiện viral, Covid | 80 |
| Phần 15: Văn học chế, thơ chế, ca dao biến tấu | 78 |
| Phần 16: Công nghệ, AI, điện thoại, xe cộ | 70 |
| Phần 17: Phương ngữ, ẩm thực, tâm linh, gia đình | 131 |

## Cách chọn meme cho một tập

1. Chọn lọc, không nhồi: mỗi tập chỉ vài câu (Ali Baba V7: 5 câu), đặt đúng
   đoạn truyện mà câu meme “nói hộ” đúng tâm trạng nhân vật lúc đó.
2. Ưu tiên câu khán giả nhận ra ngay, nghĩa rõ không cần giải thích, hợp
   giọng người dẫn duyên dáng/hài; tránh câu xúc phạm, định kiến, chính trị,
   thương hiệu/quảng cáo còn quyền, và câu gắn người thật còn sống theo cách
   gây hại.
3. Meme nằm chủ yếu ở lời người dẫn; nhân vật không nhép miệng câu meme trừ
   khi chủ kênh duyệt riêng (vd Cassim liệt kê món ăn khi quên mật khẩu).
4. Không chèn đùa vào đoạn cần nghiêm/rùng rợn (vd trong dầu sôi, đe dọa
   giết ở cao trào) — đặt trước hoặc sau để giữ nhịp.
5. Mỗi tập một chất riêng: meme tập trước chỉ gợi mức duyên, không thành
   khuôn lặp lại nguyên câu/ nguyên cách đặt cho tập sau.
6. Kỹ thuật chèn: clip im lặng riêng, một lớp tiếng, giữ thoại gốc —
   theo `../../Workflow/donghua/Rule-chong-de-tieng-lip-sync.md`.

## 5 câu đã dùng ở Ali Baba V7 (đối chiếu trong CSV)

| STT | Câu meme | Năm/thời kỳ trong CSV | Nguồn gốc ghi trong CSV |
|---|---|---|---|
| 18 | “Yêu không có tiền thì cạp đất mà ăn à?” | 2012, nóng lại 2013 | Phát ngôn phỏng vấn của Ngọc Trinh; vào đề thi Văn Hải Phòng 2013 |
| 127 | Tiền nhiều để làm gì? | 2019 | Đặng Lê Nguyên Vũ tại tòa ly hôn 20/2/2019 |
| 13 | “Không hoãn cái sự sung sướng đó lại” | Meme ~2013; gốc phim *Đất và người* (trước 2010) | Nhân vật Quềnh do NSƯT Hán Văn Tình đóng |
| 135 | Toang rồi ông giáo ạ | 2019 | 1977 Vlog parody văn học |
| 181 | Ét ô ét | 2022 | Bà Toạn Vlogs TikTok (“SOS”) |

Câu lồng nguyên văn và vị trí đặt: `../../Videos/ali-baba-forty-thieves-2026/donghua/05-Meme-5-va-CHIEF-01-Vao-hang.md`.
