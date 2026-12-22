# AGENT 1/10 — KHÓA SCRIPT LÃO HẠC BẢN 15 PHÚT (check chéo tuần tự)

- Ngày/giờ đọc rule + khóa: 2026-12-23 ~04:26 Asia/Saigon
- Phạm vi duy nhất: đọc rule liên quan + khóa danh sách câu thoại. KHÔNG sinh giọng, KHÔNG sửa script gốc.
- Script nguồn (không ghi đè): `~/workspace/your_files/Lao-Hac/05-brief-script-v3-15-phut.md`
- File máy đọc bàn giao Agent 2: `~/workspace/your_files/Lao-Hac/giong-15-phut/lines.json`
  (mảng 145 objects `{scene, speaker, text, note}`, 34.311 byte,
  SHA-256 `4b2e59886be58037fe954c8ee1e1f23a59d6f3aa8d119af2f0193bcbd7773144`)

## Rule đã đọc (bằng chứng cổng 0/1)
| File | Nội dung áp dụng |
|---|---|
| `~/workspace/your_files/Muc-luc-rule-goc.md` | Điều khoản bám toàn bộ rule gốc, 7 cổng cứng; cổng 1: 56–72 cảnh, hook giây đầu, cảnh khóa ≥3 lượt thoại, quét nhạy cảm 0 từ gốc mới được thu giọng; RED-03 meme chỉ lời người kể, RED-04 NO-HUMOR ZONE |
| `~/workspace/your_files/Checklist-bam-rule-mau.md` | Mẫu tick kèm bằng chứng; chưa quét nhạy cảm = không thu giọng |
| `~/workspace/your_files/Tu-thay-the-nhay-cam.md` (bảng rule 08, 3.344 dòng) | Danh sách từ gốc quét (mục dưới) + nguyên tắc thay ngay ở kịch bản, bi kịch tu từ tôn trọng, không mô tả cách gây hại |
| `~/workspace/your_files/Lao-Hac/04-meme-genz-bo-sung-v3.md` | Meme chỉ lời dẫn ông giáo cảnh 01–32, cắt hẳn từ cảnh 45 |
| Script v3 phần đầu + CHECKLIST BÁM RULE v3 cuối file | Mục tiêu ~15 phút gồm show meme 12,6s; trạng thái script ghi CHỜ OWNER DUYỆT LẠI TRƯỚC GIỌNG/GHÉP |

## Số đo khóa (đếm máy, đối chiếu chéo 2 cách)
- Cảnh: **64/64** (01–64, không thiếu cảnh nào; đếm heading `### Cảnh` = 64).
- Câu thoại: **145 câu** — khớp cả 2 cách đếm: parse theo cảnh = 145 và grep độc lập
  dòng thoại trong script (trừ `- Hình:`/`- Nhạc:`) = 145.
- Tổng từ (token cách nhau bởi dấu cách, text sạch): **3.386 từ**; **14.779 ký tự**;
  trung bình 23,4 từ/câu; 1–6 câu/cảnh.
- Phân vai (câu / từ):
  - Ông giáo (dẫn): 63 / 1.966
  - Ông giáo (thoại): 27 / 324
  - Ông giáo (dẫn, trên nhạc) — show meme: 1 / 30
  - Ông giáo (dẫn, rất nhẹ) — credits cảnh 64: 1 / 24
  - Lão Hạc: 43 / 864
  - Binh Tư: 5 / 96
  - Vợ ông giáo: 3 / 48
  - Hàng xóm: 2 / 34
- Cảnh khóa [KHÓA] ≥3 lượt thoại: 19/19 đạt (cảnh 05,06,07,08,13,15,20,24,26,30,34,40,42,44,45,46,47,50,55; mỗi cảnh 4–6 câu).
- Hook cảnh 01 có tiếng ngay câu đầu, không thẻ tiêu đề câm: đạt.
- Text sạch: đã bỏ toàn bộ 33 thẻ `[MEME]` và mọi chỉ dẫn hình/nhạc khỏi `text`
  (kiểm máy: 0 ký tự `[`/`]` còn trong text, 0 câu rỗng); vị trí meme ghi ở `note`.

## Đoạn show meme sau cảnh 27
- Trong `lines.json` là phần tử thứ 62/145, `scene: "27-show-meme"` (nằm đúng giữa
  câu cuối cảnh 27 và câu đầu cảnh 28), speaker `Ông giáo (dẫn, trên nhạc)`.
- Text sạch: "Và đây là Cậu Vàng, idol chính thức của xóm tôi: vibe chủ tịch, an ninh
  vườn, cờ xanh di động. Đẳng cấp này, thầy giáo như tôi xin thua." (30 từ, 136 ký tự)
- Note khóa: đoạn show meme 12,6s, lời dẫn trên nhạc synth 124 BPM duck dưới lời,
  tắt hẳn khi vào cảnh 28. Ước giọng câu này ~7,4s ở nhịp hài 18,5 ký tự/s —
  phần còn lại của cửa sổ 12,6s là nhạc/hiệu ứng mở–kết đoạn, Agent dựng nhạc phải
  giữ tổng đoạn đúng 12,6s, không kéo giọng chậm lại để lấp.

## Kiểm meme / NO-HUMOR ZONE
- `[MEME]` trong script: 33 lần, ở cảnh 01–27 (mỗi cảnh 1), show-meme, 28–32.
- 33/33 câu meme đều là lời dẫn ông giáo (32 dẫn thường + 1 dẫn trên nhạc) — đạt RED-03,
  không gán meme vào miệng lão Hạc/nhân vật khác.
- Cảnh 33–44: 0 meme (hài rút mạnh). **Cảnh 45–64: 0 meme** — đạt yêu cầu cắt hẳn từ cảnh 45.

## Quét từ nhạy cảm (rule 08) — 0 hit
- Quét trên toàn bộ 145 câu text sạch, khớp nguyên từ/cụm, danh sách từ gốc lấy từ
  heading bảng thay thế + checklist quét: tự tử, tự kết liễu, chết, giết, sát hại,
  ám sát, hành quyết, chém, đâm, bắn, treo cổ, đuối nước, thiêu, thuốc độc, chất độc,
  độc, máu, vết thương, xác chết, thi thể, tang lễ, địa ngục, hiếp, cưỡng bức,
  xâm phạm, làm đĩ, gái điếm, phá thai, khỏa thân, nghiện, ma túy, cờ bạc, trộm,
  cướp, lừa đảo, tham nhũng, buôn người, đánh đập, tra tấn, chém đầu, tự sát, quyên sinh.
- Kết quả: **0 từ gốc còn sót** → qua điều kiện "chưa quét = không thu giọng".
- Bằng chứng đã dùng tu từ thay thế đúng sắc thái bi: "ra đi mãi mãi" (cảnh 09),
  "bột đắng" ×3 (cảnh 50/55, không nêu tên chất/cách dùng), "tự khép lại câu chuyện
  đời mình" ×2 (cảnh 55/56), "lặng lẽ bước ra khỏi cuộc đời" (cảnh 54),
  "buông tay" (cảnh 40), "không còn đường về" (cảnh 34). Cảnh bi không meme.

## Ước thời lượng (hiệu chuẩn từ bản dài đã đo thật, không đoán mò)
- Hiệu chuẩn: bản dài cũ 5.418 từ / 23.529 ký tự, giọng đo thật 1.317,487s +
  khoảng lặng 98,55s = 1.416,037s (23:36) → nhịp 17,86 ký tự/s, lặng trung bình 0,43s/câu
  (nguồn: `giong-toan-tap/00-Checklist-giong-toan-tap.md`, log Agent 3 bản dài).
- Áp cho bản 15 phút (14.779 ký tự, 145 câu):
  - Nhịp hiệu chuẩn 17,86 ký tự/s + lặng 0,43s/câu: giọng ~827s + lặng ~62s ≈ **889s ≈ 14:49**.
  - Dải nhạy: nhịp 17,5–18,5 ký tự/s, lặng 0,35–0,50s/câu → **14:09–15:17**.
  - Cửa sổ show meme 12,6s đã chứa câu dẫn của nó; cộng thêm ~5s nhạc/hiệu ứng
    ngoài giọng trong đoạn đó → tổng thực tế quanh **14:55 ± ~30s**.
- Kết luận: mục tiêu khoảng 15 phút **khả thi ở nhịp đọc tự nhiên đã duyệt**,
  không cần đọc nhanh ép nhịp. Số thật phải đo lại từng câu ở cổng giọng (Agent sau).

## Điểm cần owner/Agent sau lưu ý (không tự quyết)
1. Đầu script v3 ghi "CHỜ OWNER DUYỆT LẠI TRƯỚC GIỌNG/GHÉP" và checklist v3 còn
   mục owner duyệt chưa tick. Agent 1 chỉ khóa danh sách câu; việc sinh giọng toàn tập
   vẫn cần owner duyệt script v3 (RED-06) — báo parent agent xác nhận trước khi Agent
   sinh giọng nhân toàn tập.
2. Kênh/ngôn ngữ theo script: YouTube Truyện Thế Giới VI (ngang) + TikTok Việt (dọc);
   không bịa tên kênh/nhà sản xuất; credits cảnh 64 chưa có tên nhà sản xuất.
3. `scene` của đoạn show meme là chuỗi `"27-show-meme"` (không phải số) để không lẫn
   cảnh 27; Agent sau parse phải xử lý cả scene số và scene chuỗi này, giữ nguyên thứ tự mảng.

## KẾT LUẬN AGENT 1: ĐẠT cổng khóa script
64 cảnh / 145 câu / 3.386 từ khóa đúng thứ tự trong `lines.json`; meme 01–32 chỉ lời
dẫn, cắt hẳn từ cảnh 45; quét nhạy cảm 0 hit; ước ~14:49–14:55. Chưa sinh giọng,
không sửa script gốc. Điều kiện còn treo duy nhất: owner duyệt script v3 trước khi
sinh giọng toàn tập (mục lưu ý 1).
