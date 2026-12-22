# AGENT 2/10 — CHECK CHÉO AGENT 1 + GÁN GIỌNG/BIỂU CẢM LÃO HẠC 15 PHÚT

- Ngày/giờ: 2026-12-23 ~04:30 Asia/Saigon. Owner đã lệnh tạo MP3 (duyệt đi tiếp) —
  điều kiện treo "owner duyệt script v3" trong log Agent 1 coi như đã gỡ.
- Phạm vi: check chéo Agent 1 + gán voice/expr/speed/pitch/gain/tts_text từng câu.
  KHÔNG sinh giọng.
- Đầu vào: `agent-log/01-script-lock.md`, `lines.json`,
  `~/workspace/your_files/Lao-Hac/05-brief-script-v3-15-phut.md`,
  chuẩn giọng/thẻ của bản toàn tập `giong-toan-tap/build_giong_toan_tap.py`
  (bảng VOICE + EXPR tuple speed/pitch/gain/target_cps + CAPS nhấn cụm khóa).
- Đầu ra: `~/workspace/your_files/Lao-Hac/giong-15-phut/lines-voice.json`
  (145 objects, 83.326 byte, SHA-256
  `6d68c44ac36e9d03bdd4272d3e1a7287928f419664d9b19b67389468d0563e5a`;
  fields: code VO-001..145, scene, speaker, voice, expr, speed, pitch, gain,
  target_cps, text, tts_text, note — giữ nguyên thứ tự/scene chuỗi "27-show-meme"
  ở VO-062).

## 1. Check chéo Agent 1 — ĐẠT cả 5 mục (đo máy độc lập)
| Mục | Agent 1 khai | Agent 2 đo lại | Kết quả |
|---|---|---|---|
| Câu/cảnh | 145 câu, 64 cảnh | 145 câu; scene số đủ 1–64 không thiếu, 1–6 câu/cảnh, thứ tự không giảm; show-meme đúng vị trí 62/145 | ĐẠT |
| Text khớp script v3 | khóa từ script v3 | 145/145 text xuất hiện verbatim trong script v3 (chuẩn hóa khoảng trắng, bỏ [MEME]); 0 câu rỗng, 0 ký tự [ ] trong text | ĐẠT |
| Từ/ký tự | 3.386 từ, 14.779 ký tự | 3.386 từ, 14.779 ký tự; SHA-256 lines.json khớp log Agent 1 | ĐẠT |
| Meme/NO-HUMOR | 33 meme cảnh 01–32, cắt từ 45 | 33 câu note MEME, scene 1–32 (gồm show-meme), 32 dẫn + 1 dẫn trên nhạc, 0 meme cảnh ≥33, 0 meme cảnh ≥45 | ĐẠT |
| Quét nhạy cảm rule 08 | 0 hit | Quét lại 42 từ/cụm gốc (khớp nguyên từ) trên 145 text: 0 hit; quét tiếp trên tts_text sau CAPS: 0 hit | ĐẠT |

## 2. Giọng ghim từng vai (đúng bản toàn tập, không đổi)
| Vai | Voice | Số câu |
|---|---|---|
| Ông giáo (dẫn + thoại + trên nhạc + rất nhẹ) | avocado_v2:vd2_smoky_teacup | 92 (63+27+1+1) |
| Lão Hạc | avocado_v2:magnus | 43 |
| Binh Tư | avocado_v2:hubert | 5 |
| Vợ ông giáo | avocado_v2:myrtle | 3 |
| Hàng xóm | avocado_v2:ronan | 2 |

## 3. Thẻ biểu cảm + speed/pitch/gain theo dải cảnh
28 thẻ expr (kế thừa tuple bản toàn tập; thêm 5 thẻ: show meme trên nhạc 142/1.15/5,
trấn an hứa chắc, trầm ân hận trấn an Binh Tư, vợ vô tâm buột miệng, Binh Tư cảnh báo,
cao trào bi cảnh 62 — đều trong dải thông số cũ). Toàn tập: speed 124–142,
pitch 0.86–1.15, gain 5 dB (108 câu) / 6 dB (37 câu: lão Hạc nghẹn/yếu/dặn + cao trào bi,
để thì thầm vẫn rõ).
- Cảnh 01 hook 142/1.14/5 (4/5); dẫn hài meme 01–27: 140/1.12/5, chùng dần ở
  09–10/18–20/22–24: 136/1.05/5, xịt keo cảnh 21: 132/1.00/5.
- Show meme VO-062: 142/1.15/5 trên nhạc (giữ cửa sổ 12,6s, không kéo chậm giọng).
- Rút dần 28–32 dẫn 132→128; 33–44 dẫn 128–130/0.96–0.98 (buồn trầm/tự trào nhạt),
  lão Hạc nghẹn khóc cảnh 34: 126/0.86/6, yếu cam chịu 128/0.88/6.
  (Ngoại lệ thoại nhân vật: vợ ông giáo cảnh 42 vô tâm 138/1.02 — tính cách vai, không phải meme.)
- Bi trang trọng 45–62 dẫn 126/0.94/5 (KHÔNG meme), lão dặn dò chu toàn 126/0.87/6,
  lão xin bột đắng cảnh 50 khép nép cố bình thường 130/0.90/6, Binh Tư khóc ân hận
  126/0.90/6; cảnh 62 cao trào dồn nén 128/0.96/6; 63 ấm mời bình luận 130/1.00/5;
  64 credits rất nhẹ 124/0.95/5.
- Expr chứa "meme" (không tính thẻ KHÔNG meme): 18 câu, tất cả scene ≤32; cảnh ≥33: 0.

## 4. tts_text CAPS nhấn cụm khóa (luyến láy, hợp lệ)
- Chỉ đổi case: tts_text.lower() == text.lower() ở 145/145 câu (không thêm/bớt chữ,
  không thẻ ngoặc) — phụ đề dùng `text`, TTS đọc `tts_text`.
- Trần nhấn: dẫn hài ≤32 tối đa 3 cụm (hook/show 4), thoại nhân vật ngân sách 6 từ CAPS,
  33–44 tối đa 2 cụm/6 từ, ≥45 tối đa 1 cụm trang trọng/5 từ, cảnh 63–64 không CAPS.
  "Cậu Vàng" chỉ CAPS ở lời dẫn hài ≤32, không nhấn ở câu thủ thỉ/bi.
- Đo thật: cảnh 1–32 có 30/70 câu CAPS (159 từ, max 10/câu ở hook+show);
  33–44: 12/31 câu (48 từ, max 6); 45–64: 20/44 câu (57 từ, max 5).
  Cụm bi được nhấn chọn lọc: TIỀN CỦA CON (CÒN NGUYÊN), BƯỚC RA KHỎI CUỘC ĐỜI (VO-130),
  KHÉP LẠI CÂU CHUYỆN (VO-133/137), BỘT ĐẮNG, MỘT NGƯỜI NHƯ THẾ ẤY (VO-143).

## 5. Ước thời lượng theo target_cps đã gán
Tổng ký tự/target_cps từng câu = 838,0s giọng (13:58) chưa tính lặng;
cộng lặng ~0,43s/câu ≈ 62s → ~900s ≈ 15:00, khớp mục tiêu 15 phút ở nhịp tự nhiên.
Số thật Agent sinh giọng phải đo từng câu, không ép speed.

## KẾT LUẬN AGENT 2: ĐẠT
Check chéo Agent 1 đạt 5/5; 145/145 câu đã có voice ghim + expr + speed/pitch/gain +
target_cps + tts_text CAPS hợp lệ trong `lines-voice.json`; meme cắt hẳn từ cảnh 33
(chặt hơn yêu cầu 45), vùng bi trang trọng không meme; quét nhạy cảm 0 hit cả text
lẫn tts_text. Chưa sinh giọng — bàn giao Agent 3 sinh giọng theo file này
(lưu ý scene chuỗi "27-show-meme" ở VO-062, gain tính dB, pitch là hệ số rubberband).
