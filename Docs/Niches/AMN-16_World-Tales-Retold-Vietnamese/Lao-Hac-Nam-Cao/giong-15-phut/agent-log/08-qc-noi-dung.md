# AGENT 8/10 — QC NỘI DUNG ĐỘC LẬP MP3 LÃO HẠC 15 PHÚT

- Ngày/giờ: 2026-12-23 ~04:50 Asia/Saigon.
- Phạm vi: QC nội dung độc lập, **không sửa file gốc** (chỉ ghi log này).
  Check chéo log Agent 7 (`07-qc-ky-thuat.md`) + script v3
  (`../../05-brief-script-v3-15-phut.md`) + `lines-voice.json` +
  `timing.json`, đối chiếu tiêu chí owner nhấn lại: **hài phải hài cho
  đỉnh, meme GenZ mạnh nửa đầu, bi chảy nước mắt cuối, cắt meme từ
  cảnh 45**.
- Phương pháp: đếm/parse máy độc lập toàn bộ 145 câu (không lấy mẫu),
  đối chiếu verbatim với script v3, thống kê meme/biểu cảm/speed/pitch/
  gain/CAPS/nhịp ký tự-giây theo dải cảnh, quét nhạy cảm, kiểm cảnh
  khóa/cao trào và vị trí show-meme trên timing.
- **Giới hạn bắt buộc ghi rõ: Agent 8 chưa nghe bằng tai người.** Mọi
  kết luận dưới đây là về nội dung trên giấy + thông số gán giọng +
  timing. Không kết luận được hài có "đỉnh" khi nghe thật, bi có chảy
  nước mắt khi nghe thật, phát âm/luyến láy/độ tự nhiên của TTS, hay
  nhạc show-meme có át giọng theo cảm nhận tai. Phần đó chờ owner nghe
  duyệt MP3.

## 1. Check chéo Agent 7 — khớp, không mâu thuẫn nội dung
- SHA-256 MP3 đo lại `ab7bf4d74596ff872960511a2e2c316dee1c45e8b871b62df3d96d6d35e5298b`,
  21.970.532 byte — khớp Agent 7/meta; đúng file Agent 7 đã QC kỹ thuật
  ĐẠT (15:15,37; −14,00 LUFS; decode 0 lỗi).
- Cửa sổ show-meme Agent 7 nêu (364,084–376,684 s, giọng vào 365,284 s,
  cảnh 28 bắt đầu 376,684 s) khớp timing đo lại ở mục 5 dưới.
- VO-143 cảnh 62 Agent 7 lấy làm đoạn cao trào bi (876,640–886,989 s)
  khớp timing; nội dung câu đó đúng là câu cảm thán cao trào (mục 6).
- Agent 7 ghi rõ chưa QC nội dung/hài/meme/bi và chuyển cho QC nội dung
  + owner — log này là bước đó; không có số nào của Agent 7 bị bác.

## 2. Thứ tự 64 cảnh / 145 câu khớp script v3 — ĐẠT 145/145
- Parse độc lập script v3: 64 heading cảnh (01–64, không thiếu/trùng)
  + 1 đoạn show-meme sau cảnh 27; 145 dòng thoại.
- Đối chiếu từng câu: scene + speaker + text (đã bỏ thẻ `[MEME]`)
  khớp verbatim script v3 **145/145**, 0 lệch, 0 câu rỗng.
- `lines-voice.json` (SHA-256 `6d68c44a…e5a`) và `timing.json`
  (SHA-256 `70075fab…c92`): mã VO-001..VO-145 liên tục đúng thứ tự,
  onset tăng dần 145/145, các trường scene/speaker/expr/speed/pitch/
  text/tts_text khớp nhau 145/145 (0 lệch).
- Mỗi cảnh 1–6 câu; tổng 3.386 từ. Hook cảnh 01 có lời ngay từ câu
  đầu (bán cậu Vàng/khóc như mất con → "sai bét… thiếu gia bốn chân…
  tự check var"), không thẻ tiêu đề câm.

## 3. Meme theo dải cảnh — ĐẠT, cắt sớm hơn yêu cầu
Đếm thẻ `[MEME]` trong script v3 và note tương ứng trong lines-voice:

| Dải | Câu | Từ | Thẻ [MEME] | Câu meme / tổng câu |
|---|---|---|---|---|
| Cảnh 01–32 (gồm show-meme) | 70 | 1.610 | **33** | 33/70 (47%) |
| Cảnh 33–44 (rút hài) | 31 | 692 | **0** | 0/31 |
| Cảnh 45–64 (cắt hẳn) | 44 | 1.084 | **0** | 0/44 |

- Phân bổ 33 meme: cảnh 01–27 mỗi cảnh đúng 1 (27), show-meme 1,
  cảnh 28–32 mỗi cảnh 1 (5). Tức **mọi cảnh nửa đầu đều có meme**,
  không cảnh nào bị bỏ trống; trên timeline meme phủ 0–426,988 s
  (7:07 đầu của 15:15, ~47% thời lượng) — đúng "mạnh nửa đầu".
- 33/33 câu meme là lời dẫn ông giáo (32 dẫn thường + 1 dẫn trên nhạc
  show-meme); 0 meme gán vào miệng lão Hạc/nhân vật khác, không đùa
  trên nỗi đau lão Hạc.
- Cảnh 33–44 đã 0 meme (chặt hơn yêu cầu "rút mạnh", và sớm hơn mốc
  cắt 45 owner chốt); cảnh 45–64 0 meme, 0 nhạc vui — đạt yêu cầu cắt
  hẳn từ cảnh 45 với biên an toàn 12 cảnh.
- Kiểm phụ trợ từ vựng GenZ (danh mục 30 cụm tự lập từ chính văn bản:
  check var, nghèo bền vững, ví mỏng ý kiến dày, hệ thống an sinh,
  thiếu gia bốn chân, vibe, cổ đông/cổ phần, giám đốc tài chính chốt
  sổ, load được, check-in ké, hồ sơ… trả lời tin nhắn, spa hạng sang,
  thả tim, nhóm hóng biến, gắn nhãn/dán tem, cắt giảm biên chế, xét
  duyệt khách, xịt keo, môi giới bất động sản, cờ xanh di động, nhân
  viên an ninh, idol, vibe chủ tịch…): **34 lượt xuất hiện ở cảnh
  01–32, 0 ở 33–44, 0 ở 45–64**. Meme là meme thật trong lời, không
  chỉ là thẻ ghi chú.
- Sắc thái rút dần trong chính nửa đầu (đúng thiết kế, không phải lỗi):
  cảnh 21 "xịt keo… không cười nổi nữa", 22–24 chùng dần, 28–31 "hài
  mỏng dần, báo trước chia tay", cảnh 32 thẻ meme nhưng nội dung đã là
  pivot bi ("trở về một mình, tay cầm sợi dây dắt trống không", expr
  buồn trầm 2/5). Đỉnh hài tập trung cảnh 01–20 + 25–27 + show-meme.

## 4. Biểu cảm / speed / pitch / gain theo dải — ĐẠT, dốc đúng chiều
Lời dẫn ông giáo (trục meme/bi chính):

| Dải dẫn | Số câu dẫn | Speed (tb / dải) | Pitch (tb / dải) | Expr chủ đạo |
|---|---|---|---|---|
| 01–32 | 33 | 137,5 (128–142) | 1,083 (0,96–1,15) | 17× "dẫn hài duyên meme GenZ" 140/1,12 (3/5); hook 01 + show-meme 142/1,14–1,15 (4/5); 7× chùng dần 136/1,05; 1× xịt keo 132/1,00; 5× hài mỏng dần 132/1,02; 1× buồn trầm cảnh 32 |
| 33–44 | 12 | 128,3 (128–130) | 0,963 (0,96–0,98) | 10× "buồn, trầm, câu ngắn, khoảng lặng" 2/5; 2× tự trào nhạt, không đùa trên nỗi đau |
| 45–64 | 20 | 126,2 (124–130) | 0,944 (0,94–1,00) | 17× "trang trọng, buồn sâu, chậm, KHÔNG meme" 126/0,94 (2/5, cảnh 45–61); cao trào 62 nâng 128/0,96; 63 ấm mời bình luận 130/1,00; 64 credits rất nhẹ 124/0,95 |

Toàn bộ vai (kiểm cả thoại nhân vật):
- Speed trung bình: 136,1 (01–32) → 129,4 (33–44) → 127,7 (45–64);
  pitch trung bình: 1,017 → 0,945 → 0,932. Dốc giảm đều, không đảo chiều.
- Nhịp đọc thật trên timing (ký tự/giây, trọng số theo duration):
  18,17 → 17,40 → 17,16 — nửa bi đọc chậm hơn thật, không chỉ ghi thẻ.
- Gain 6 dB (câu nghẹn/yếu/bi, để thì thầm vẫn rõ): 12/70 câu ở
  01–32 → 10/31 ở 33–44 → 15/44 ở 45–64; lão Hạc nghẹn khóc cảnh 34
  126/0,86/6 (pitch thấp nhất toàn tập), dặn dò 45–47 126/0,87/6,
  Binh Tư khóc ân hận 126/0,90/6 — đúng chỗ cần nghẹn.
- Ngoại lệ có lý do tính cách, không phải meme lọt vùng bi: vợ ông
  giáo cảnh 42 vô tâm buột miệng 138/1,02 (câu làm lão rút lui — nhanh/
  cao là cố ý); ông giáo thoại nghi ngờ cảnh 45/47 và Binh Tư cảnh 50
  ở 134/0,97 — vẫn dưới mức dẫn hài 140–142 và pitch <1,0.
- CAPS nhấn luyến láy trong tts_text: 30/70 câu (159 từ, tối đa
  10/câu ở hook+show) ở 01–32 → 12/31 (48 từ, tối đa 6) ở 33–44 →
  21/44 (62 từ, tối đa 5) ở 45–64, chỉ nhấn cụm trang trọng (TIỀN CỦA
  CON, KHÔNG THIẾU MỘT ĐỒNG, BƯỚC RA KHỎI CUỘC ĐỜI, MỘT NGƯỜI NHƯ THẾ
  ẤY…), cảnh 63–64 không CAPS. (Ghi chú nhỏ: log Agent 2 ghi dải cuối
  20 câu/57 từ; đếm lại ra 21/62 — chênh đúng cụm 5 từ cảnh 62; vẫn
  trong trần tối đa 5 từ/câu, không ảnh hưởng kết luận.)
- Quan sát để owner nghe kiểm chứng (không phải lỗi số liệu): expr meme
  đa số ở mức 3/5, chỉ hook + show-meme 4/5, không câu nào 5/5 — "hài
  cho đỉnh" vì thế phụ thuộc diễn giọng thật của TTS hơn là thẻ; và
  17 câu dẫn cảnh 45–61 đồng nhất 126/0,94 — đúng trang trọng nhưng
  nếu giọng đọc phẳng sẽ đều/buồn ngủ. Hai điểm này chỉ tai người
  phán được.

## 5. Show-meme sau cảnh 27 — ĐẠT vị trí/cửa sổ
- VO-062, phần tử 62/145, scene `27-show-meme`, nằm đúng giữa câu cuối
  cảnh 27 (VO-061, kết 364,084 s) và câu đầu cảnh 28 (VO-063, bắt đầu
  376,684 s). Cửa sổ 364,084–376,684 = đúng **12,6 s**; giọng
  365,284–372,518 (7,234 s, nguyên tốc 142/1,15, expr 4/5 "quảng cáo
  cường điệu vui, nhấn idol/vibe chủ tịch"), nhạc mở 1,20 s + nhạc kết
  4,166 s, tắt hẳn khi vào cảnh 28 — khớp Agent 5/7.
- Lời show-meme đúng chất đỉnh hài nửa đầu: "idol chính thức… vibe chủ
  tịch, an ninh vườn, cờ xanh di động… thầy giáo như tôi xin thua".
- Giới hạn: MP3 chỉ có giọng + nhạc; 18 ảnh meme/hiệu ứng hình không
  kiểm được từ file này, thuộc khâu ghép video.

## 6. Cảnh khóa / cao trào còn đủ — ĐẠT
- 19/19 cảnh [KHÓA] trong script v3 (05, 06, 07, 08, 13, 15, 20, 24,
  26, 30, 34, 40, 42, 44, 45, 46, 47, 50, 55) đều còn nguyên, mỗi cảnh
  4–6 câu (≥3 lượt thoại theo rule), không cảnh khóa nào bị rút mất.
- Chuỗi cao trào bi kiểm theo nội dung từng cảnh, đủ và đúng thứ tự:
  dặn cậu Vàng "đừng giận tôi nhé" (30) → dây dắt trống không (32) →
  khóc kể "tôi bán cậu Vàng rồi… tin tôi như tin một người cha" (34,
  6 câu) → "chỉ còn cậu Vàng và chính lão là của lão" (35) → tiền bán
  cậu "không đụng một đồng" (40) → từ chối tiền, "tự lo được" (44) →
  gửi tiền + giấy vườn (45, 6 câu) → dặn nếu con về "không thiếu một
  đồng… cha nó thương nó lắm" (46) → dặn nếu con không về "lo liệu chu
  toàn, không phiền ai" (47, 6 câu) → xin gói bột đắng (50, 6 câu) →
  cửa mở, "lặng lẽ bước ra khỏi cuộc đời" (54) → Binh Tư khóc kể lại
  (55, 6 câu) → hiểu ra toàn bộ động cơ (56) → hồi tưởng tiếng cười
  (57) → "Một người như thế ấy… vậy mà chúng tôi gọi lão là gàn" (62)
  → câu hỏi khán giả đúng/sai + mời theo dõi (63) → credits nhẹ (64).
  Không mắt xích nào của bi kịch bị cắt khi rút xuống 15 phút; các cảnh
  khung (làng quê 03, đồn điền 10, lời hứa 59) còn đủ.
- Quan sát: cảnh 63 CTA khá dài ngay sau cao trào 62 có thể hạ cảm xúc
  khi nghe — nhưng đúng script v3/rule phễu đã khóa, không tự ý sửa;
  owner nghe rồi quyết nếu muốn rút.

## 7. Quét nhạy cảm — 0 hit
- Quét lại độc lập 42 từ/cụm gốc rule 08 (khớp nguyên từ/cụm: tự tử,
  tự kết liễu, chết, giết, sát hại, ám sát, hành quyết, chém, đâm, bắn,
  treo cổ, đuối nước, thiêu, thuốc độc, chất độc, độc, máu, vết
  thương, xác chết, thi thể, tang lễ, địa ngục, hiếp, cưỡng bức, xâm
  phạm, làm đĩ, gái điếm, phá thai, khỏa thân, nghiện, ma túy, cờ bạc,
  trộm, cướp, lừa đảo, tham nhũng, buôn người, đánh đập, tra tấn, chém
  đầu, tự sát, quyên sinh) trên cả `text` lẫn `tts_text` 145 câu:
  **0 hit**.
- Tu từ thay thế đúng sắc thái bi, không nêu tên chất/cách gây hại:
  "bột đắng" (50/55), "tự khép lại câu chuyện đời mình" (55/56),
  "lặng lẽ bước ra khỏi cuộc đời" (54), "ra đi mãi mãi" (09), "buông
  tay" (40), "không còn đường về" (34).
- Quét bổ sung từ tục và tên thật/tên tài khoản trong 145 câu: 0 hit.

## KẾT LUẬN AGENT 8: ĐẠT (nội dung trên giấy + thông số + timing)
64 cảnh/145 câu khớp verbatim script v3 và đúng thứ tự trên timing;
meme 33 thẻ phủ mọi cảnh 01–32 (34 lượt từ vựng GenZ, chỉ lời dẫn ông
giáo, show-meme 12,6 s đúng sau cảnh 27 ở đỉnh 142/1,15), rút hẳn từ
cảnh 33 (0 meme 33–44) và cắt tuyệt đối từ cảnh 45 (0 meme 45–64) —
vượt yêu cầu owner; biểu cảm/speed/pitch/nhịp đọc/gain dốc đúng chiều
hài → trầm → bi trang trọng, cao trào 62 được nâng riêng; 19/19 cảnh
khóa và toàn bộ chuỗi cao trào bi còn đủ; quét nhạy cảm 0 hit; khớp
mọi số Agent 7. **Chưa nghe tai người nên chưa kết luận hài "đỉnh" hay
bi "chảy nước mắt" khi nghe thật** — hai điểm owner cần nghe phán:
(1) meme mức thẻ 3/5 có diễn đủ đỉnh không, (2) 17 câu dẫn bi đồng
nhất 126/0,94 có phẳng/buồn ngủ không, kèm phát âm/luyến láy và nhạc
show-meme. Sẵn sàng chuyển Agent 9/10 + owner nghe duyệt MP3; không
sửa file gốc nào trong bước này.
