# Subframe bổ sung nhịp 4–5s — *Lão Hạc* (`AMN-16`, `long/vi`)

> **Trạng thái: OWNER ĐÃ DUYỆT DOCS + 59 HÌNH EDIT/NEW (2026-12-30) — take ghi tại `06_COMIC_PAGE_DIRECTION.md` §5.1 (tổng 371 take). 211 VIDKIT_REFRAME dựng dần theo cảnh, bắt đầu SC01.**

## 1. Hiện trạng và mục tiêu

- Phim **3829.5s** (~63.8 phút), **312** hình gen đã duyệt, **624** nhịp hiện có gồm reframe/hold = **6.14s/nhịp**; tính riêng hình gen là 12.3s/hình.
- Chuẩn owner 4–5s/hình cần 766–958 nhịp toàn phim. Docs này chọn mức **≤4,5s/nhịp theo từng cảnh** (làm tròn lên từng cảnh) để không cảnh nào bị kéo dài: **894 nhịp**, trung bình **4.28s/nhịp**, bổ sung **270 nhịp**.
- Phân loại nhịp bổ sung: **211 `VIDKIT_REFRAME`** (0 gen, cắt cận từ take sẵn có), **47 `EDIT_FROM_KF`** (góc mới nhẹ bám master, gen sau khi owner duyệt), **12 `NEW_IMG`** (chỉ cảnh cao trào/thật thiếu góc).
- Thời lượng trong bảng chi tiết là thời lượng đề xuất sau khi retime đều trong cảnh, bám T-lines của nhịp gốc được tách; khi có voice thật phải retime theo `durations.json`, không đổi thứ tự beat.

## 2. Nguyên tắc thêm nhịp

- Ưu tiên `VIDKIT_REFRAME` cắt cận từ take owner-approved: đổi cỡ cảnh/focal để refresh hình, không gen lại mặt, không phá continuity trang phục/đạo cụ/grade/cast.
- `EDIT_FROM_KF` chỉ khi crop từ take cũ không đủ góc phản ứng mà vẫn giữ nguyên phòng/mặt/ánh sáng của master; `NEW_IMG` chỉ ở cảnh cao trào hoặc thiếu góc thật, ghi rõ lý do trong bảng.
- Mọi nhịp bổ sung giữ 4 lớp FG/MG/BG + occlusion của take gốc: crop không được cắt mất lớp tiền cảnh thành khung phẳng, không phóng impasto quá trần zoom mặt ≤1.06, macro vật chứng ≤1.12, quiet-hold ≤1.04.
- Camera một đường liên tục trong cảnh: focal/zoom/pan của nhịp sau bắt đầu đúng điểm nhịp trước kết thúc, `easing: through`, không reset về vị trí đầu ở mối nối, không clamp zoom vượt cap của move.
- Giữ `[NO-HUMOR ZONE]` SC50–94 + Epilogue, cast/grade theo script thắng subframe generic, Cậu Vàng vắng từ SC50-KF03 trở đi, không thêm nhân vật/đạo cụ/chữ trong hình.
- Mã nhịp mới dùng hậu tố `c/d/e…` trên KF gốc, không trùng mã `a` (hình gen) và `b` (reframe/hold hiện có); cột Take nguồn chỉ rõ hình bám theo.

## 3. Bảng tổng từng cảnh

| Cảnh | Tên cảnh | Thời lượng (s) | Hình gen | Nhịp hiện có | s/nhịp hiện tại | Thiếu để ≤5s | Nhịp bổ sung | Nhịp sau | s/nhịp sau |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| SC01 | Cụ Hạc không còn nữa rồi | 45.2 | 4 | 8 | 5.65 | 2 | 3 | 11 | 4.11 |
| SC02 | Cậu nghe thấy đấy | 59.8 | 5 | 10 | 5.98 | 2 | 4 | 14 | 4.27 |
| SC03 | Hai suất, sòng phẳng | 39.0 | 3 | 6 | 6.50 | 2 | 3 | 9 | 4.33 |
| SC04 | Phải phép với ai | 31.2 | 3 | 6 | 5.20 | 1 | 1 | 7 | 4.46 |
| SC05 | Mặt ông hứa rồi | 37.5 | 3 | 6 | 6.25 | 2 | 3 | 9 | 4.17 |
| SC06 | Ai trông cụ | 28.0 | 2 | 4 | 7.00 | 2 | 3 | 7 | 4.00 |
| SC07 | Cậu thuộc bài hơn cả lớp | 45.5 | 4 | 8 | 5.69 | 2 | 3 | 11 | 4.14 |
| SC08 | Đầu cá và lời mặc cả | 65.8 | 5 | 10 | 6.58 | 4 | 5 | 15 | 4.39 |
| SC09 | Bát canh của nhà bên kia | 49.4 | 4 | 8 | 6.17 | 2 | 3 | 11 | 4.49 |
| SC10 | Chỗ của cậu, không ai giành | 48.2 | 4 | 8 | 6.03 | 2 | 3 | 11 | 4.38 |
| SC11 | Con cụ đâu, sao bặt thư | 56.5 | 5 | 10 | 5.65 | 2 | 3 | 13 | 4.35 |
| SC12 | Đám cưới hụt | 54.8 | 4 | 8 | 6.85 | 3 | 5 | 13 | 4.22 |
| SC13 | Tiền của con, không đụng vào | 48.8 | 4 | 8 | 6.10 | 2 | 3 | 11 | 4.44 |
| SC14 | Vườn của con, tôi trông hộ | 44.3 | 4 | 8 | 5.54 | 1 | 2 | 10 | 4.43 |
| SC15 | Gói cá trong lá chuối | 43.1 | 4 | 8 | 5.39 | 1 | 2 | 10 | 4.31 |
| SC16 | Đêm trăng, hai người bạn già | 38.1 | 3 | 6 | 6.35 | 2 | 3 | 9 | 4.23 |
| SC17 | Mượn cậu trông nhà | 43.1 | 4 | 8 | 5.39 | 1 | 2 | 10 | 4.31 |
| SC18 | Binh Tư bị cậu xét duyệt | 50.6 | 4 | 8 | 6.33 | 3 | 4 | 12 | 4.22 |
| SC19 | Gà lạc và tiếng sủa cả xóm | 37.2 | 3 | 6 | 6.20 | 2 | 3 | 9 | 4.13 |
| SC20 | Đầu ngõ bàn tán | 49.1 | 4 | 8 | 6.14 | 2 | 3 | 11 | 4.46 |
| SC21 | Tôi cũng từng cười | 33.0 | 3 | 6 | 5.50 | 1 | 2 | 8 | 4.12 |
| SC22 | Chải lông, dặn cậu đón chủ | 47.9 | 4 | 8 | 5.99 | 2 | 3 | 11 | 4.35 |
| SC23 | Ngày giỗ, cậu không sủa | 36.9 | 3 | 6 | 6.15 | 2 | 3 | 9 | 4.10 |
| SC24 | Ngóng thư đầu ngõ | 37.5 | 3 | 6 | 6.25 | 2 | 3 | 9 | 4.17 |
| SC25 | Vợ tôi nhìn xa hơn tôi | 35.4 | 3 | 6 | 5.90 | 2 | 2 | 8 | 4.42 |
| SC26 | Mái dột, cậu sợ bẩn | 34.2 | 3 | 6 | 5.70 | 1 | 2 | 8 | 4.28 |
| SC27 | Việc thuê thưa dần | 38.4 | 3 | 6 | 6.40 | 2 | 3 | 9 | 4.27 |
| SC28 | Gạo đáy thùng | 36.9 | 3 | 6 | 6.15 | 2 | 3 | 9 | 4.10 |
| SC29 | Lời khuyên vô tâm | 41.4 | 3 | 6 | 6.90 | 3 | 4 | 10 | 4.14 |
| SC30 | Tiền ấy là lời hứa | 35.4 | 3 | 6 | 5.90 | 2 | 2 | 8 | 4.42 |
| SC31 | Lão ốm, cậu giữ yên | 39.6 | 3 | 6 | 6.60 | 2 | 3 | 9 | 4.40 |
| SC32 | Bát cháo sang thăm | 38.1 | 3 | 6 | 6.35 | 2 | 3 | 9 | 4.23 |
| SC33 | Thuốc đắng, cơm cho cậu trước | 40.5 | 3 | 6 | 6.75 | 3 | 3 | 9 | 4.50 |
| SC34 | Bát cháo chia đôi | 39.0 | 3 | 6 | 6.50 | 2 | 3 | 9 | 4.33 |
| SC35 | Bán vườn đi mà dưỡng bệnh | 39.9 | 3 | 6 | 6.65 | 2 | 3 | 9 | 4.43 |
| SC36 | Người gạ mua vườn | 39.3 | 3 | 6 | 6.55 | 2 | 3 | 9 | 4.37 |
| SC37 | Từng đồng một | 41.1 | 3 | 6 | 6.85 | 3 | 4 | 10 | 4.11 |
| SC38 | Đêm đếm xu | 40.8 | 3 | 6 | 6.80 | 3 | 4 | 10 | 4.08 |
| SC39 | Sợ nhất ăn hết tiền của con | 42.8 | 4 | 8 | 5.35 | 1 | 2 | 10 | 4.28 |
| SC40 | Áo thừa của vợ tôi | 35.7 | 3 | 6 | 5.95 | 2 | 2 | 8 | 4.46 |
| SC41 | Bình thản đáng sợ | 36.6 | 3 | 6 | 6.10 | 2 | 3 | 9 | 4.07 |
| SC42 | Cậu gầy, không bỏ đi | 37.2 | 3 | 6 | 6.20 | 2 | 3 | 9 | 4.13 |
| SC43 | Trẻ con hỏi cậu | 31.5 | 3 | 6 | 5.25 | 1 | 1 | 7 | 4.50 |
| SC44 | Vợ tôi gói khoai, dặn để ý | 34.8 | 3 | 6 | 5.80 | 1 | 2 | 8 | 4.35 |
| SC45 | Chăm kỹ như sắp chia tay | 47.3 | 4 | 8 | 5.91 | 2 | 3 | 11 | 4.30 |
| SC46 | Bữa cá ngon bất thường | 41.1 | 3 | 6 | 6.85 | 3 | 4 | 10 | 4.11 |
| SC47 | Dặn cậu phải ngoan | 34.8 | 3 | 6 | 5.80 | 1 | 2 | 8 | 4.35 |
| SC48 | Chữ mai của tôi | 35.7 | 3 | 6 | 5.95 | 2 | 2 | 8 | 4.46 |
| SC49 | Người mua đến nhà, gọi cậu về ăn | 43.4 | 4 | 8 | 5.42 | 1 | 2 | 10 | 4.34 |
| SC50 | Cậu bị đưa đi | 39.6 | 3 | 6 | 6.60 | 2 | 3 | 9 | 4.40 |
| SC51 | Lão sang nhà tôi khóc | 36.9 | 3 | 6 | 6.15 | 2 | 3 | 9 | 4.10 |
| SC52 | Tin tôi như tin một người cha | 36.9 | 3 | 6 | 6.15 | 2 | 3 | 9 | 4.10 |
| SC53 | Chỉ cậu Vàng là của tôi | 38.1 | 3 | 6 | 6.35 | 2 | 3 | 9 | 4.23 |
| SC54 | Đêm khóc bên hàng rào | 34.8 | 3 | 6 | 5.80 | 1 | 2 | 8 | 4.35 |
| SC55 | Mọi câu đùa hết hạn | 37.8 | 3 | 6 | 6.30 | 2 | 3 | 9 | 4.20 |
| SC56 | Một bát nhỏ, chỗ đối diện trống | 37.8 | 3 | 6 | 6.30 | 2 | 3 | 9 | 4.20 |
| SC57 | Vườn vẫn xanh, người xiêu dần | 35.7 | 3 | 6 | 5.95 | 2 | 2 | 8 | 4.46 |
| SC58 | Yên lòng, khoản để riêng | 41.4 | 3 | 6 | 6.90 | 3 | 4 | 10 | 4.14 |
| SC59 | Chợ phiên thiếu bóng cậu | 44.9 | 4 | 8 | 5.61 | 1 | 2 | 10 | 4.49 |
| SC60 | Trẻ con để dành cá | 35.1 | 3 | 6 | 5.85 | 2 | 2 | 8 | 4.39 |
| SC61 | Ăn dè sẻn, chia phần để dành | 37.2 | 3 | 6 | 6.20 | 2 | 3 | 9 | 4.13 |
| SC62 | Yếu dần, không ai gọi việc | 36.0 | 3 | 6 | 6.00 | 2 | 2 | 8 | 4.50 |
| SC63 | Xin lửa | 47.9 | 4 | 8 | 5.99 | 2 | 3 | 11 | 4.35 |
| SC64 | Than hồng trong mảnh sành | 47.3 | 4 | 8 | 5.91 | 2 | 3 | 11 | 4.30 |
| SC65 | Mang khoai sang chuộc lỗi | 41.7 | 3 | 6 | 6.95 | 3 | 4 | 10 | 4.17 |
| SC66 | Lớp thiếu tiếng sủa, đêm gió | 36.3 | 3 | 6 | 6.05 | 2 | 3 | 9 | 4.03 |
| SC67 | Binh Tư sang hỏi cậu đâu | 40.8 | 3 | 6 | 6.80 | 3 | 4 | 10 | 4.08 |
| SC68 | Tôi đưa tiền, lão chặn tay | 45.8 | 4 | 8 | 5.72 | 2 | 3 | 11 | 4.16 |
| SC69 | Gửi ba mươi đồng và giấy vườn | 48.8 | 4 | 8 | 6.10 | 2 | 3 | 11 | 4.44 |
| SC70 | Dặn hai việc | 39.3 | 3 | 6 | 6.55 | 2 | 3 | 9 | 4.37 |
| SC71 | Ba mươi đồng lo hậu sự | 40.5 | 3 | 6 | 6.75 | 3 | 3 | 9 | 4.50 |
| SC72 | Quét sân sạch sẽ lạ thường | 30.9 | 3 | 6 | 5.15 | 1 | 1 | 7 | 4.41 |
| SC73 | Lá thư bặt tin một năm | 35.1 | 3 | 6 | 5.85 | 2 | 2 | 8 | 4.39 |
| SC74 | Bữa cơm vợ chồng tôi | 35.1 | 3 | 6 | 5.85 | 2 | 2 | 8 | 4.39 |
| SC75 | Lời chào cuối qua hàng rào | 40.2 | 3 | 6 | 6.70 | 3 | 3 | 9 | 4.47 |
| SC76 | Bóng lão về phía cuối xóm | 39.3 | 3 | 6 | 6.55 | 2 | 3 | 9 | 4.37 |
| SC77 | Ngưỡng cửa nhà Binh Tư | 43.7 | 4 | 8 | 5.46 | 1 | 2 | 10 | 4.37 |
| SC78 | Xin ít bột đắng | 38.4 | 3 | 6 | 6.40 | 2 | 3 | 9 | 4.27 |
| SC79 | Lời dặn của Binh Tư | 33.6 | 3 | 6 | 5.60 | 1 | 2 | 8 | 4.20 |
| SC80 | Ghé nhìn vườn lần cuối | 39.9 | 3 | 6 | 6.65 | 2 | 3 | 9 | 4.43 |
| SC81 | Đèn tắt sớm, tôi không gõ | 42.0 | 3 | 6 | 7.00 | 3 | 4 | 10 | 4.20 |
| SC82 | Đêm trằn trọc, chữ mai | 36.6 | 3 | 6 | 6.10 | 2 | 3 | 9 | 4.07 |
| SC83 | Sáng hôm sau, cổng vẫn đóng | 36.6 | 3 | 6 | 6.10 | 2 | 3 | 9 | 4.07 |
| SC84 | Cánh cửa mở ra | 42.3 | 3 | 6 | 7.05 | 3 | 4 | 10 | 4.23 |
| SC85 | Lo hậu sự đúng lời dặn | 48.2 | 4 | 8 | 6.03 | 2 | 3 | 11 | 4.38 |
| SC86 | Binh Tư khóc, không phải lỗi của anh | 39.0 | 3 | 6 | 6.50 | 2 | 3 | 9 | 4.33 |
| SC87 | Hiểu ra, và câu xin lửa | 44.9 | 4 | 8 | 5.61 | 1 | 2 | 10 | 4.49 |
| SC88 | Callback: suất cơm, phân công, yên lòng | 43.7 | 4 | 8 | 5.46 | 1 | 2 | 10 | 4.37 |
| SC89 | Đến lượt tôi trông hộ | 41.7 | 3 | 6 | 6.95 | 3 | 4 | 10 | 4.17 |
| SC90 | Giấy vườn, lá thư, lời hẹn | 41.7 | 3 | 6 | 6.95 | 3 | 4 | 10 | 4.17 |
| SC91 | Trẻ con hỏi lại | 34.2 | 3 | 6 | 5.70 | 1 | 2 | 8 | 4.28 |
| SC92 | Một người như thế ấy, hãy gõ cửa | 41.7 | 3 | 6 | 6.95 | 3 | 4 | 10 | 4.17 |
| SC93 | Sân vắng, hai suất vắng người | 41.7 | 3 | 6 | 6.95 | 3 | 4 | 10 | 4.17 |
| SC94 | Câu hỏi cho khán giả, credits | 47.0 | 4 | 8 | 5.88 | 2 | 3 | 11 | 4.27 |
| **TỔNG** | **94 cảnh** | **3829.5** | **312** | **624** | **6.14** | **189** | **270** | **894** | **4.28** |

## 4. Chi tiết nhịp bổ sung

Mỗi dòng là một nhịp đề xuất. `Focal` là đường focal ngang đề xuất nối tiếp trong cảnh (điểm vào = điểm ra của nhịp bổ sung trước cùng cảnh; khi dựng phải nối với nhịp gốc kề trước/sau, không nhảy về 0.50). Lý do chung: tách nhịp gốc dài nhất trong cảnh để đưa cảnh về ≤4,5s/nhịp mà không đổi beat thoại.

### SC01 — Cụ Hạc không còn nữa rồi (45.2s, 8 → 11 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC01-KF03c | SC01-KF03a | NEW_IMG | T003–T005 | 4.1 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.50→0.58 | Cao trào/thiếu góc thật, cần hình mới sau khi owner duyệt docs |
| SC01-KF04c | SC01-KF04a | VIDKIT_REFRAME | T005–T005 | 4.1 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.58→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC01-KF01c | SC01-KF01a | VIDKIT_REFRAME | T001–T001 | 4.1 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.42→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC02 — Cậu nghe thấy đấy (59.8s, 10 → 14 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC02-KF05c | SC02-KF05a | VIDKIT_REFRAME | T011–T011 | 4.3 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC02-KF01c | SC02-KF01a | VIDKIT_REFRAME | T006–T006 | 4.3 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.58→0.50 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC02-KF02c | SC02-KF02a | VIDKIT_REFRAME | T006–T007 | 4.3 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC02-KF04c | SC02-KF04a | VIDKIT_REFRAME | T010–T011 | 4.3 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.42→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC03 — Hai suất, sòng phẳng (39.0s, 6 → 9 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC03-KF01c | SC03-KF01a | VIDKIT_REFRAME | T012–T012 | 4.3 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC03-KF02c | SC03-KF02a | VIDKIT_REFRAME | T012–T013 | 4.3 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.42→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC03-KF03c | SC03-KF03a | EDIT_FROM_KF | T013–T015 | 4.3 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.58→0.50 | Cảnh ít hình gen, cần góc phản ứng nhẹ bám master |
### SC04 — Phải phép với ai (31.2s, 6 → 7 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC04-KF02c | SC04-KF02a | VIDKIT_REFRAME | T016–T017 | 4.5 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC05 — Mặt ông hứa rồi (37.5s, 6 → 9 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC05-KF03c | SC05-KF03a | VIDKIT_REFRAME | T021–T022 | 4.2 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC05-KF01c | SC05-KF01a | VIDKIT_REFRAME | T019–T019 | 4.2 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.58→0.50 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC05-KF02c | SC05-KF02a | EDIT_FROM_KF | T019–T021 | 4.2 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.50→0.42 | Cảnh ít hình gen, cần góc phản ứng nhẹ bám master |
### SC06 — Ai trông cụ (28.0s, 4 → 7 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC06-KF01c | SC06-KF01a | VIDKIT_REFRAME | T023–T023 | 4.0 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.50→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC06-KF02c | SC06-KF02a | VIDKIT_REFRAME | T024–T024 | 4.0 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.42→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC06-KF01d | SC06-KF01a | EDIT_FROM_KF | T023–T023 | 4.0 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.58→0.50 | Cảnh ít hình gen, cần góc phản ứng nhẹ bám master |
### SC07 — Cậu thuộc bài hơn cả lớp (45.5s, 8 → 11 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC07-KF01c | SC07-KF01a | VIDKIT_REFRAME | T025–T025 | 4.1 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC07-KF03c | SC07-KF03a | VIDKIT_REFRAME | T026–T028 | 4.1 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.58→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC07-KF04c | SC07-KF04a | VIDKIT_REFRAME | T028–T028 | 4.1 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.42→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC08 — Đầu cá và lời mặc cả (65.8s, 10 → 15 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC08-KF03c | SC08-KF03a | VIDKIT_REFRAME | T033–T036 | 4.4 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC08-KF04c | SC08-KF04a | VIDKIT_REFRAME | T036–T038 | 4.4 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.58→0.50 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC08-KF01c | SC08-KF01a | VIDKIT_REFRAME | T029–T030 | 4.4 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.50→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC08-KF05c | SC08-KF05a | VIDKIT_REFRAME | T039–T039 | 4.4 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.42→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC08-KF02c | SC08-KF02a | VIDKIT_REFRAME | T030–T032 | 4.4 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.58→0.50 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC09 — Bát canh của nhà bên kia (49.4s, 8 → 11 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC09-KF01c | SC09-KF01a | VIDKIT_REFRAME | T040–T040 | 4.5 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC09-KF03c | SC09-KF03a | VIDKIT_REFRAME | T042–T043 | 4.5 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.42→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC09-KF04c | SC09-KF04a | VIDKIT_REFRAME | T044–T044 | 4.5 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.58→0.50 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC10 — Chỗ của cậu, không ai giành (48.2s, 8 → 11 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC10-KF01c | SC10-KF01a | VIDKIT_REFRAME | T045–T045 | 4.4 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC10-KF02c | SC10-KF02a | VIDKIT_REFRAME | T046–T047 | 4.4 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.58→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC10-KF03c | SC10-KF03a | VIDKIT_REFRAME | T047–T048 | 4.4 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.42→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC11 — Con cụ đâu, sao bặt thư (56.5s, 10 → 13 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC11-KF02c | SC11-KF02a | VIDKIT_REFRAME | T051–T052 | 4.3 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC11-KF04c | SC11-KF04a | VIDKIT_REFRAME | T054–T055 | 4.3 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.58→0.50 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC11-KF01c | SC11-KF01a | VIDKIT_REFRAME | T050–T051 | 4.3 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC12 — Đám cưới hụt (54.8s, 8 → 13 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC12-KF03c | SC12-KF03a | NEW_IMG | T058–T059 | 4.2 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.50→0.42 | Cao trào/thiếu góc thật, cần hình mới sau khi owner duyệt docs |
| SC12-KF02c | SC12-KF02a | VIDKIT_REFRAME | T057–T058 | 4.2 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.42→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC12-KF04c | SC12-KF04a | VIDKIT_REFRAME | T059–T060 | 4.2 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.58→0.50 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC12-KF01c | SC12-KF01a | VIDKIT_REFRAME | T056–T056 | 4.2 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.50→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC12-KF03d | SC12-KF03a | VIDKIT_REFRAME | T058–T059 | 4.2 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.42→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC13 — Tiền của con, không đụng vào (48.8s, 8 → 11 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC13-KF01c | SC13-KF01a | VIDKIT_REFRAME | T061–T061 | 4.4 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC13-KF03c | SC13-KF03a | VIDKIT_REFRAME | T063–T065 | 4.4 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.58→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC13-KF02c | SC13-KF02a | VIDKIT_REFRAME | T062–T063 | 4.4 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.42→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC14 — Vườn của con, tôi trông hộ (44.3s, 8 → 10 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC14-KF02c | SC14-KF02a | VIDKIT_REFRAME | T067–T068 | 4.4 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC14-KF03c | SC14-KF03a | VIDKIT_REFRAME | T068–T070 | 4.4 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.58→0.50 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC15 — Gói cá trong lá chuối (43.1s, 8 → 10 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC15-KF02c | SC15-KF02a | VIDKIT_REFRAME | T072–T073 | 4.3 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.50→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC15-KF01c | SC15-KF01a | VIDKIT_REFRAME | T071–T072 | 4.3 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.42→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC16 — Đêm trăng, hai người bạn già (38.1s, 6 → 9 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC16-KF02c | SC16-KF02a | VIDKIT_REFRAME | T077–T078 | 4.2 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC16-KF03c | SC16-KF03a | VIDKIT_REFRAME | T078–T079 | 4.2 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.58→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC16-KF01c | SC16-KF01a | EDIT_FROM_KF | T076–T076 | 4.2 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.42→0.58 | Cảnh ít hình gen, cần góc phản ứng nhẹ bám master |
### SC17 — Mượn cậu trông nhà (43.1s, 8 → 10 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC17-KF03c | SC17-KF03a | VIDKIT_REFRAME | T082–T083 | 4.3 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC17-KF01c | SC17-KF01a | VIDKIT_REFRAME | T080–T080 | 4.3 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.58→0.50 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC18 — Binh Tư bị cậu xét duyệt (50.6s, 8 → 12 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC18-KF02c | SC18-KF02a | VIDKIT_REFRAME | T086–T087 | 4.2 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC18-KF04c | SC18-KF04a | VIDKIT_REFRAME | T088–T089 | 4.2 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.42→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC18-KF03c | SC18-KF03a | VIDKIT_REFRAME | T087–T088 | 4.2 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.58→0.50 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC18-KF01c | SC18-KF01a | VIDKIT_REFRAME | T085–T085 | 4.2 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.50→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC19 — Gà lạc và tiếng sủa cả xóm (37.2s, 6 → 9 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC19-KF03c | SC19-KF03a | VIDKIT_REFRAME | T092–T093 | 4.1 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC19-KF01c | SC19-KF01a | VIDKIT_REFRAME | T090–T091 | 4.1 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.58→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC19-KF02c | SC19-KF02a | EDIT_FROM_KF | T091–T092 | 4.1 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.42→0.58 | Cảnh ít hình gen, cần góc phản ứng nhẹ bám master |
### SC20 — Đầu ngõ bàn tán (49.1s, 8 → 11 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC20-KF04c | SC20-KF04a | VIDKIT_REFRAME | T098–T098 | 4.5 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC20-KF02c | SC20-KF02a | VIDKIT_REFRAME | T094–T096 | 4.5 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.58→0.50 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC20-KF03c | SC20-KF03a | VIDKIT_REFRAME | T096–T097 | 4.5 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.50→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC21 — Tôi cũng từng cười (33.0s, 6 → 8 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC21-KF02c | SC21-KF02a | VIDKIT_REFRAME | T100–T101 | 4.1 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.50→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC21-KF01c | SC21-KF01a | VIDKIT_REFRAME | T099–T100 | 4.1 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.42→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC22 — Chải lông, dặn cậu đón chủ (47.9s, 8 → 11 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC22-KF02c | SC22-KF02a | VIDKIT_REFRAME | T104–T105 | 4.4 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC22-KF04c | SC22-KF04a | VIDKIT_REFRAME | T106–T107 | 4.4 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.58→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC22-KF01c | SC22-KF01a | VIDKIT_REFRAME | T103–T104 | 4.4 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.42→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC23 — Ngày giỗ, cậu không sủa (36.9s, 6 → 9 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC23-KF03c | SC23-KF03a | VIDKIT_REFRAME | T110–T111 | 4.1 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC23-KF02c | SC23-KF02a | VIDKIT_REFRAME | T109–T110 | 4.1 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.58→0.50 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC23-KF01c | SC23-KF01a | EDIT_FROM_KF | T108–T108 | 4.1 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.50→0.42 | Cảnh ít hình gen, cần góc phản ứng nhẹ bám master |
### SC24 — Ngóng thư đầu ngõ (37.5s, 6 → 9 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC24-KF01c | SC24-KF01a | VIDKIT_REFRAME | T112–T113 | 4.2 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC24-KF02c | SC24-KF02a | VIDKIT_REFRAME | T113–T114 | 4.2 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.42→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC24-KF03c | SC24-KF03a | EDIT_FROM_KF | T114–T115 | 4.2 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.58→0.50 | Cảnh ít hình gen, cần góc phản ứng nhẹ bám master |
### SC25 — Vợ tôi nhìn xa hơn tôi (35.4s, 6 → 8 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC25-KF02c | SC25-KF02a | VIDKIT_REFRAME | T117–T118 | 4.4 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC25-KF01c | SC25-KF01a | VIDKIT_REFRAME | T116–T117 | 4.4 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.58→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC26 — Mái dột, cậu sợ bẩn (34.2s, 6 → 8 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC26-KF02c | SC26-KF02a | VIDKIT_REFRAME | T121–T122 | 4.3 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC26-KF01c | SC26-KF01a | VIDKIT_REFRAME | T120–T121 | 4.3 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.58→0.50 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC27 — Việc thuê thưa dần (38.4s, 6 → 9 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC27-KF01c | SC27-KF01a | VIDKIT_REFRAME | T124–T125 | 4.3 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.50→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC27-KF02c | SC27-KF02a | VIDKIT_REFRAME | T125–T126 | 4.3 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.42→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC27-KF03c | SC27-KF03a | EDIT_FROM_KF | T126–T127 | 4.3 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.58→0.50 | Cảnh ít hình gen, cần góc phản ứng nhẹ bám master |
### SC28 — Gạo đáy thùng (36.9s, 6 → 9 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC28-KF03c | SC28-KF03a | VIDKIT_REFRAME | T130–T131 | 4.1 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC28-KF01c | SC28-KF01a | VIDKIT_REFRAME | T128–T129 | 4.1 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.58→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC28-KF02c | SC28-KF02a | EDIT_FROM_KF | T129–T130 | 4.1 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.42→0.58 | Cảnh ít hình gen, cần góc phản ứng nhẹ bám master |
### SC29 — Lời khuyên vô tâm (41.4s, 6 → 10 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC29-KF03c | SC29-KF03a | VIDKIT_REFRAME | T135–T135 | 4.1 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC29-KF01c | SC29-KF01a | VIDKIT_REFRAME | T132–T133 | 4.1 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.58→0.50 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC29-KF02c | SC29-KF02a | EDIT_FROM_KF | T133–T135 | 4.1 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.50→0.42 | Cảnh ít hình gen, cần góc phản ứng nhẹ bám master |
| SC29-KF03d | SC29-KF03a | VIDKIT_REFRAME | T135–T135 | 4.1 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.42→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC30 — Tiền ấy là lời hứa (35.4s, 6 → 8 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC30-KF01c | SC30-KF01a | VIDKIT_REFRAME | T136–T137 | 4.4 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.50→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC30-KF03c | SC30-KF03a | VIDKIT_REFRAME | T138–T139 | 4.4 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.42→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC31 — Lão ốm, cậu giữ yên (39.6s, 6 → 9 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC31-KF03c | SC31-KF03a | VIDKIT_REFRAME | T142–T143 | 4.4 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC31-KF01c | SC31-KF01a | VIDKIT_REFRAME | T140–T141 | 4.4 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.58→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC31-KF02c | SC31-KF02a | EDIT_FROM_KF | T141–T142 | 4.4 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.42→0.58 | Cảnh ít hình gen, cần góc phản ứng nhẹ bám master |
### SC32 — Bát cháo sang thăm (38.1s, 6 → 9 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC32-KF03c | SC32-KF03a | VIDKIT_REFRAME | T147–T147 | 4.2 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC32-KF02c | SC32-KF02a | VIDKIT_REFRAME | T145–T147 | 4.2 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.58→0.50 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC32-KF01c | SC32-KF01a | EDIT_FROM_KF | T144–T145 | 4.2 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.42 | Cảnh ít hình gen, cần góc phản ứng nhẹ bám master |
### SC33 — Thuốc đắng, cơm cho cậu trước (40.5s, 6 → 9 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC33-KF02c | SC33-KF02a | VIDKIT_REFRAME | T149–T150 | 4.5 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC33-KF03c | SC33-KF03a | VIDKIT_REFRAME | T151–T151 | 4.5 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.42→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC33-KF01c | SC33-KF01a | EDIT_FROM_KF | T148–T148 | 4.5 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.58→0.50 | Cảnh ít hình gen, cần góc phản ứng nhẹ bám master |
### SC34 — Bát cháo chia đôi (39.0s, 6 → 9 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC34-KF03c | SC34-KF03a | VIDKIT_REFRAME | T154–T155 | 4.3 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC34-KF01c | SC34-KF01a | VIDKIT_REFRAME | T152–T153 | 4.3 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.58→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC34-KF02c | SC34-KF02a | EDIT_FROM_KF | T153–T154 | 4.3 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.42→0.58 | Cảnh ít hình gen, cần góc phản ứng nhẹ bám master |
### SC35 — Bán vườn đi mà dưỡng bệnh (39.9s, 6 → 9 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC35-KF02c | SC35-KF02a | VIDKIT_REFRAME | T157–T159 | 4.4 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC35-KF01c | SC35-KF01a | VIDKIT_REFRAME | T156–T157 | 4.4 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.58→0.50 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC35-KF03c | SC35-KF03a | EDIT_FROM_KF | T159–T160 | 4.4 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.50→0.42 | Cảnh ít hình gen, cần góc phản ứng nhẹ bám master |
### SC36 — Người gạ mua vườn (39.3s, 6 → 9 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC36-KF01c | SC36-KF01a | VIDKIT_REFRAME | T161–T162 | 4.4 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.50→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC36-KF03c | SC36-KF03a | VIDKIT_REFRAME | T164–T165 | 4.4 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.42→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC36-KF02c | SC36-KF02a | EDIT_FROM_KF | T162–T164 | 4.4 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.58→0.50 | Cảnh ít hình gen, cần góc phản ứng nhẹ bám master |
### SC37 — Từng đồng một (41.1s, 6 → 10 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC37-KF02c | SC37-KF02a | NEW_IMG | T167–T168 | 4.1 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.50→0.58 | Cao trào/thiếu góc thật, cần hình mới sau khi owner duyệt docs |
| SC37-KF03c | SC37-KF03a | VIDKIT_REFRAME | T168–T169 | 4.1 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.58→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC37-KF01c | SC37-KF01a | EDIT_FROM_KF | T166–T167 | 4.1 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.42→0.58 | Cảnh ít hình gen, cần góc phản ứng nhẹ bám master |
| SC37-KF02d | SC37-KF02a | VIDKIT_REFRAME | T167–T168 | 4.1 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.58→0.50 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC38 — Đêm đếm xu (40.8s, 6 → 10 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC38-KF02c | SC38-KF02a | VIDKIT_REFRAME | T171–T172 | 4.1 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC38-KF01c | SC38-KF01a | VIDKIT_REFRAME | T170–T171 | 4.1 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.58→0.50 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC38-KF03c | SC38-KF03a | EDIT_FROM_KF | T172–T173 | 4.1 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.50→0.42 | Cảnh ít hình gen, cần góc phản ứng nhẹ bám master |
| SC38-KF02d | SC38-KF02a | VIDKIT_REFRAME | T171–T172 | 4.1 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.42→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC39 — Sợ nhất ăn hết tiền của con (42.8s, 8 → 10 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC39-KF01c | SC39-KF01a | VIDKIT_REFRAME | T174–T175 | 4.3 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC39-KF02c | SC39-KF02a | VIDKIT_REFRAME | T175–T176 | 4.3 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.42→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC40 — Áo thừa của vợ tôi (35.7s, 6 → 8 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC40-KF01c | SC40-KF01a | VIDKIT_REFRAME | T178–T179 | 4.5 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC40-KF03c | SC40-KF03a | VIDKIT_REFRAME | T180–T181 | 4.5 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.58→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC41 — Bình thản đáng sợ (36.6s, 6 → 9 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC41-KF03c | SC41-KF03a | VIDKIT_REFRAME | T185–T185 | 4.1 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC41-KF01c | SC41-KF01a | VIDKIT_REFRAME | T182–T183 | 4.1 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.58→0.50 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC41-KF02c | SC41-KF02a | EDIT_FROM_KF | T183–T185 | 4.1 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.42 | Cảnh ít hình gen, cần góc phản ứng nhẹ bám master |
### SC42 — Cậu gầy, không bỏ đi (37.2s, 6 → 9 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC42-KF01c | SC42-KF01a | VIDKIT_REFRAME | T186–T187 | 4.1 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.50→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC42-KF02c | SC42-KF02a | VIDKIT_REFRAME | T187–T188 | 4.1 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.42→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC42-KF03c | SC42-KF03a | EDIT_FROM_KF | T189–T189 | 4.1 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.58→0.50 | Cảnh ít hình gen, cần góc phản ứng nhẹ bám master |
### SC43 — Trẻ con hỏi cậu (31.5s, 6 → 7 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC43-KF02c | SC43-KF02a | VIDKIT_REFRAME | T191–T192 | 4.5 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC44 — Vợ tôi gói khoai, dặn để ý (34.8s, 6 → 8 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC44-KF01c | SC44-KF01a | VIDKIT_REFRAME | T194–T195 | 4.3 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC44-KF02c | SC44-KF02a | VIDKIT_REFRAME | T195–T196 | 4.3 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.58→0.50 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC45 — Chăm kỹ như sắp chia tay (47.3s, 8 → 11 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC45-KF01c | SC45-KF01a | VIDKIT_REFRAME | T198–T199 | 4.3 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.50→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC45-KF03c | SC45-KF03a | VIDKIT_REFRAME | T200–T201 | 4.3 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.42→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC45-KF02c | SC45-KF02a | VIDKIT_REFRAME | T199–T200 | 4.3 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.58→0.50 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC46 — Bữa cá ngon bất thường (41.1s, 6 → 10 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC46-KF01c | SC46-KF01a | VIDKIT_REFRAME | T203–T204 | 4.1 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC46-KF03c | SC46-KF03a | VIDKIT_REFRAME | T205–T206 | 4.1 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.58→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC46-KF02c | SC46-KF02a | EDIT_FROM_KF | T204–T205 | 4.1 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.42→0.58 | Cảnh ít hình gen, cần góc phản ứng nhẹ bám master |
| SC46-KF01d | SC46-KF01a | VIDKIT_REFRAME | T203–T204 | 4.1 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.58→0.50 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC47 — Dặn cậu phải ngoan (34.8s, 6 → 8 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC47-KF02c | SC47-KF02a | VIDKIT_REFRAME | T208–T209 | 4.3 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC47-KF03c | SC47-KF03a | VIDKIT_REFRAME | T209–T210 | 4.3 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.58→0.50 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC48 — Chữ mai của tôi (35.7s, 6 → 8 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC48-KF03c | SC48-KF03a | VIDKIT_REFRAME | T213–T214 | 4.5 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC48-KF02c | SC48-KF02a | VIDKIT_REFRAME | T212–T213 | 4.5 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.42→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC49 — Người mua đến nhà, gọi cậu về ăn (43.4s, 8 → 10 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC49-KF03c | SC49-KF03a | NEW_IMG | T217–T218 | 4.3 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.58 | Cao trào/thiếu góc thật, cần hình mới sau khi owner duyệt docs |
| SC49-KF01c | SC49-KF01a | VIDKIT_REFRAME | T215–T215 | 4.3 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.58→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC50 — Cậu bị đưa đi (39.6s, 6 → 9 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC50-KF02c | SC50-KF02a | NEW_IMG | T221–T222 | 4.4 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.50→0.58 | Cao trào/thiếu góc thật, cần hình mới sau khi owner duyệt docs |
| SC50-KF03c | SC50-KF03a | VIDKIT_REFRAME | T222–T223 | 4.4 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.58→0.50 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC50-KF01c | SC50-KF01a | EDIT_FROM_KF | T220–T221 | 4.4 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.50→0.42 | Cảnh ít hình gen, cần góc phản ứng nhẹ bám master |
### SC51 — Lão sang nhà tôi khóc (36.9s, 6 → 9 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC51-KF01c | SC51-KF01a | VIDKIT_REFRAME | T224–T225 | 4.1 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.50→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC51-KF03c | SC51-KF03a | VIDKIT_REFRAME | T227–T227 | 4.1 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.42→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC51-KF02c | SC51-KF02a | EDIT_FROM_KF | T225–T227 | 4.1 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.58→0.50 | Cảnh ít hình gen, cần góc phản ứng nhẹ bám master |
### SC52 — Tin tôi như tin một người cha (36.9s, 6 → 9 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC52-KF01c | SC52-KF01a | VIDKIT_REFRAME | T228–T229 | 4.1 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC52-KF02c | SC52-KF02a | VIDKIT_REFRAME | T229–T230 | 4.1 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.58→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC52-KF03c | SC52-KF03a | EDIT_FROM_KF | T230–T231 | 4.1 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.42→0.58 | Cảnh ít hình gen, cần góc phản ứng nhẹ bám master |
### SC53 — Chỉ cậu Vàng là của tôi (38.1s, 6 → 9 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC53-KF02c | SC53-KF02a | VIDKIT_REFRAME | T233–T234 | 4.2 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC53-KF03c | SC53-KF03a | VIDKIT_REFRAME | T234–T235 | 4.2 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.58→0.50 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC53-KF01c | SC53-KF01a | EDIT_FROM_KF | T232–T233 | 4.2 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.50→0.42 | Cảnh ít hình gen, cần góc phản ứng nhẹ bám master |
### SC54 — Đêm khóc bên hàng rào (34.8s, 6 → 8 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC54-KF01c | SC54-KF01a | VIDKIT_REFRAME | T236–T237 | 4.3 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC54-KF02c | SC54-KF02a | VIDKIT_REFRAME | T237–T239 | 4.3 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.42→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC55 — Mọi câu đùa hết hạn (37.8s, 6 → 9 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC55-KF03c | SC55-KF03a | VIDKIT_REFRAME | T242–T243 | 4.2 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC55-KF01c | SC55-KF01a | VIDKIT_REFRAME | T240–T241 | 4.2 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.58→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC55-KF02c | SC55-KF02a | EDIT_FROM_KF | T241–T242 | 4.2 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.42→0.58 | Cảnh ít hình gen, cần góc phản ứng nhẹ bám master |
### SC56 — Một bát nhỏ, chỗ đối diện trống (37.8s, 6 → 9 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC56-KF02c | SC56-KF02a | VIDKIT_REFRAME | T245–T246 | 4.2 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC56-KF03c | SC56-KF03a | VIDKIT_REFRAME | T246–T247 | 4.2 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.58→0.50 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC56-KF01c | SC56-KF01a | EDIT_FROM_KF | T244–T245 | 4.2 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.42 | Cảnh ít hình gen, cần góc phản ứng nhẹ bám master |
### SC57 — Vườn vẫn xanh, người xiêu dần (35.7s, 6 → 8 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC57-KF03c | SC57-KF03a | VIDKIT_REFRAME | T250–T251 | 4.5 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.50→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC57-KF02c | SC57-KF02a | VIDKIT_REFRAME | T249–T250 | 4.5 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.42→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC58 — Yên lòng, khoản để riêng (41.4s, 6 → 10 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC58-KF02c | SC58-KF02a | VIDKIT_REFRAME | T253–T254 | 4.1 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC58-KF01c | SC58-KF01a | VIDKIT_REFRAME | T252–T253 | 4.1 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.58→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC58-KF03c | SC58-KF03a | EDIT_FROM_KF | T254–T255 | 4.1 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.42→0.58 | Cảnh ít hình gen, cần góc phản ứng nhẹ bám master |
| SC58-KF02d | SC58-KF02a | VIDKIT_REFRAME | T253–T254 | 4.1 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.58→0.50 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC59 — Chợ phiên thiếu bóng cậu (44.9s, 8 → 10 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC59-KF02c | SC59-KF02a | VIDKIT_REFRAME | T257–T258 | 4.5 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC59-KF04c | SC59-KF04a | VIDKIT_REFRAME | T260–T260 | 4.5 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.58→0.50 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC60 — Trẻ con để dành cá (35.1s, 6 → 8 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC60-KF01c | SC60-KF01a | VIDKIT_REFRAME | T261–T262 | 4.4 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.50→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC60-KF02c | SC60-KF02a | VIDKIT_REFRAME | T262–T263 | 4.4 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.42→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC61 — Ăn dè sẻn, chia phần để dành (37.2s, 6 → 9 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC61-KF02c | SC61-KF02a | VIDKIT_REFRAME | T266–T267 | 4.1 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC61-KF03c | SC61-KF03a | VIDKIT_REFRAME | T267–T268 | 4.1 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.58→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC61-KF01c | SC61-KF01a | EDIT_FROM_KF | T265–T266 | 4.1 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.42→0.58 | Cảnh ít hình gen, cần góc phản ứng nhẹ bám master |
### SC62 — Yếu dần, không ai gọi việc (36.0s, 6 → 8 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC62-KF01c | SC62-KF01a | VIDKIT_REFRAME | T269–T270 | 4.5 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC62-KF02c | SC62-KF02a | VIDKIT_REFRAME | T270–T271 | 4.5 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.58→0.50 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC63 — Xin lửa (47.9s, 8 → 11 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC63-KF03c | SC63-KF03a | NEW_IMG | T275–T276 | 4.4 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.42 | Cao trào/thiếu góc thật, cần hình mới sau khi owner duyệt docs |
| SC63-KF01c | SC63-KF01a | VIDKIT_REFRAME | T273–T273 | 4.4 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.42→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC63-KF04c | SC63-KF04a | VIDKIT_REFRAME | T276–T277 | 4.4 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.58→0.50 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC64 — Than hồng trong mảnh sành (47.3s, 8 → 11 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC64-KF02c | SC64-KF02a | VIDKIT_REFRAME | T279–T280 | 4.3 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC64-KF03c | SC64-KF03a | VIDKIT_REFRAME | T280–T281 | 4.3 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.58→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC64-KF04c | SC64-KF04a | VIDKIT_REFRAME | T282–T282 | 4.3 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.42→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC65 — Mang khoai sang chuộc lỗi (41.7s, 6 → 10 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC65-KF02c | SC65-KF02a | VIDKIT_REFRAME | T284–T285 | 4.2 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC65-KF03c | SC65-KF03a | VIDKIT_REFRAME | T285–T286 | 4.2 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.58→0.50 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC65-KF01c | SC65-KF01a | EDIT_FROM_KF | T283–T284 | 4.2 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.50→0.42 | Cảnh ít hình gen, cần góc phản ứng nhẹ bám master |
| SC65-KF02d | SC65-KF02a | VIDKIT_REFRAME | T284–T285 | 4.2 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.42→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC66 — Lớp thiếu tiếng sủa, đêm gió (36.3s, 6 → 9 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC66-KF02c | SC66-KF02a | VIDKIT_REFRAME | T288–T289 | 4.0 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.50→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC66-KF01c | SC66-KF01a | VIDKIT_REFRAME | T287–T288 | 4.0 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.42→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC66-KF03c | SC66-KF03a | EDIT_FROM_KF | T290–T290 | 4.0 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.58→0.50 | Cảnh ít hình gen, cần góc phản ứng nhẹ bám master |
### SC67 — Binh Tư sang hỏi cậu đâu (40.8s, 6 → 10 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC67-KF03c | SC67-KF03a | VIDKIT_REFRAME | T294–T295 | 4.1 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC67-KF01c | SC67-KF01a | VIDKIT_REFRAME | T291–T292 | 4.1 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.58→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC67-KF02c | SC67-KF02a | EDIT_FROM_KF | T292–T294 | 4.1 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.42→0.58 | Cảnh ít hình gen, cần góc phản ứng nhẹ bám master |
| SC67-KF03d | SC67-KF03a | VIDKIT_REFRAME | T294–T295 | 4.1 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.58→0.50 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC68 — Tôi đưa tiền, lão chặn tay (45.8s, 8 → 11 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC68-KF02c | SC68-KF02a | VIDKIT_REFRAME | T297–T298 | 4.2 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC68-KF01c | SC68-KF01a | VIDKIT_REFRAME | T296–T296 | 4.2 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.58→0.50 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC68-KF03c | SC68-KF03a | VIDKIT_REFRAME | T298–T300 | 4.2 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.50→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC69 — Gửi ba mươi đồng và giấy vườn (48.8s, 8 → 11 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC69-KF04c | SC69-KF04a | NEW_IMG | T304–T305 | 4.4 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.42 | Cao trào/thiếu góc thật, cần hình mới sau khi owner duyệt docs |
| SC69-KF03c | SC69-KF03a | VIDKIT_REFRAME | T303–T304 | 4.4 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.42→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC69-KF01c | SC69-KF01a | VIDKIT_REFRAME | T301–T302 | 4.4 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.58→0.50 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC70 — Dặn hai việc (39.3s, 6 → 9 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC70-KF02c | SC70-KF02a | VIDKIT_REFRAME | T307–T308 | 4.4 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC70-KF01c | SC70-KF01a | VIDKIT_REFRAME | T306–T307 | 4.4 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.58→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC70-KF03c | SC70-KF03a | EDIT_FROM_KF | T308–T309 | 4.4 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.42→0.58 | Cảnh ít hình gen, cần góc phản ứng nhẹ bám master |
### SC71 — Ba mươi đồng lo hậu sự (40.5s, 6 → 9 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC71-KF02c | SC71-KF02a | VIDKIT_REFRAME | T311–T312 | 4.5 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC71-KF03c | SC71-KF03a | VIDKIT_REFRAME | T312–T313 | 4.5 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.58→0.50 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC71-KF01c | SC71-KF01a | EDIT_FROM_KF | T310–T311 | 4.5 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.42 | Cảnh ít hình gen, cần góc phản ứng nhẹ bám master |
### SC72 — Quét sân sạch sẽ lạ thường (30.9s, 6 → 7 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC72-KF02c | SC72-KF02a | VIDKIT_REFRAME | T315–T316 | 4.4 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.50→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC73 — Lá thư bặt tin một năm (35.1s, 6 → 8 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC73-KF01c | SC73-KF01a | VIDKIT_REFRAME | T317–T318 | 4.4 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC73-KF03c | SC73-KF03a | VIDKIT_REFRAME | T319–T319 | 4.4 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.58→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC74 — Bữa cơm vợ chồng tôi (35.1s, 6 → 8 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC74-KF01c | SC74-KF01a | VIDKIT_REFRAME | T320–T321 | 4.4 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC74-KF03c | SC74-KF03a | VIDKIT_REFRAME | T323–T323 | 4.4 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.58→0.50 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC75 — Lời chào cuối qua hàng rào (40.2s, 6 → 9 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC75-KF01c | SC75-KF01a | VIDKIT_REFRAME | T324–T325 | 4.5 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.50→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC75-KF02c | SC75-KF02a | VIDKIT_REFRAME | T325–T326 | 4.5 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.42→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC75-KF03c | SC75-KF03a | EDIT_FROM_KF | T326–T327 | 4.5 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.58→0.50 | Cảnh ít hình gen, cần góc phản ứng nhẹ bám master |
### SC76 — Bóng lão về phía cuối xóm (39.3s, 6 → 9 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC76-KF01c | SC76-KF01a | VIDKIT_REFRAME | T328–T329 | 4.4 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC76-KF02c | SC76-KF02a | VIDKIT_REFRAME | T329–T330 | 4.4 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.58→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC76-KF03c | SC76-KF03a | EDIT_FROM_KF | T330–T331 | 4.4 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.42→0.58 | Cảnh ít hình gen, cần góc phản ứng nhẹ bám master |
### SC77 — Ngưỡng cửa nhà Binh Tư (43.7s, 8 → 10 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC77-KF01c | SC77-KF01a | NEW_IMG | T332–T333 | 4.4 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.50→0.58 | Cao trào/thiếu góc thật, cần hình mới sau khi owner duyệt docs |
| SC77-KF04c | SC77-KF04a | VIDKIT_REFRAME | T336–T336 | 4.4 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.58→0.50 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC78 — Xin ít bột đắng (38.4s, 6 → 9 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC78-KF02c | SC78-KF02a | VIDKIT_REFRAME | T339–T340 | 4.3 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC78-KF01c | SC78-KF01a | VIDKIT_REFRAME | T337–T338 | 4.3 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.42→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC78-KF03c | SC78-KF03a | EDIT_FROM_KF | T341–T341 | 4.3 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.58→0.50 | Cảnh ít hình gen, cần góc phản ứng nhẹ bám master |
### SC79 — Lời dặn của Binh Tư (33.6s, 6 → 8 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC79-KF02c | SC79-KF02a | VIDKIT_REFRAME | T343–T345 | 4.2 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC79-KF03c | SC79-KF03a | VIDKIT_REFRAME | T345–T345 | 4.2 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.58→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC80 — Ghé nhìn vườn lần cuối (39.9s, 6 → 9 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC80-KF03c | SC80-KF03a | VIDKIT_REFRAME | T348–T349 | 4.4 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC80-KF01c | SC80-KF01a | VIDKIT_REFRAME | T346–T347 | 4.4 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.58→0.50 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC80-KF02c | SC80-KF02a | EDIT_FROM_KF | T347–T348 | 4.4 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.50→0.42 | Cảnh ít hình gen, cần góc phản ứng nhẹ bám master |
### SC81 — Đèn tắt sớm, tôi không gõ (42.0s, 6 → 10 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC81-KF02c | SC81-KF02a | VIDKIT_REFRAME | T351–T352 | 4.2 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.50→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC81-KF01c | SC81-KF01a | VIDKIT_REFRAME | T350–T351 | 4.2 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.42→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC81-KF03c | SC81-KF03a | EDIT_FROM_KF | T352–T353 | 4.2 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.58→0.50 | Cảnh ít hình gen, cần góc phản ứng nhẹ bám master |
| SC81-KF02d | SC81-KF02a | VIDKIT_REFRAME | T351–T352 | 4.2 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC82 — Đêm trằn trọc, chữ mai (36.6s, 6 → 9 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC82-KF02c | SC82-KF02a | VIDKIT_REFRAME | T355–T357 | 4.1 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC82-KF03c | SC82-KF03a | VIDKIT_REFRAME | T357–T357 | 4.1 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.58→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC82-KF01c | SC82-KF01a | EDIT_FROM_KF | T354–T355 | 4.1 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.42→0.58 | Cảnh ít hình gen, cần góc phản ứng nhẹ bám master |
### SC83 — Sáng hôm sau, cổng vẫn đóng (36.6s, 6 → 9 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC83-KF02c | SC83-KF02a | VIDKIT_REFRAME | T359–T360 | 4.1 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC83-KF01c | SC83-KF01a | VIDKIT_REFRAME | T358–T359 | 4.1 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.58→0.50 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC83-KF03c | SC83-KF03a | EDIT_FROM_KF | T361–T361 | 4.1 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.50→0.42 | Cảnh ít hình gen, cần góc phản ứng nhẹ bám master |
### SC84 — Cánh cửa mở ra (42.3s, 6 → 10 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC84-KF01c | SC84-KF01a | NEW_IMG | T362–T363 | 4.2 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.42 | Cao trào/thiếu góc thật, cần hình mới sau khi owner duyệt docs |
| SC84-KF03c | SC84-KF03a | VIDKIT_REFRAME | T364–T365 | 4.2 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.42→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC84-KF02c | SC84-KF02a | EDIT_FROM_KF | T363–T364 | 4.2 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.58→0.50 | Cảnh ít hình gen, cần góc phản ứng nhẹ bám master |
| SC84-KF01d | SC84-KF01a | VIDKIT_REFRAME | T362–T363 | 4.2 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.50→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC85 — Lo hậu sự đúng lời dặn (48.2s, 8 → 11 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC85-KF02c | SC85-KF02a | NEW_IMG | T366–T367 | 4.4 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.50→0.58 | Cao trào/thiếu góc thật, cần hình mới sau khi owner duyệt docs |
| SC85-KF04c | SC85-KF04a | VIDKIT_REFRAME | T369–T369 | 4.4 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.58→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC85-KF01c | SC85-KF01a | VIDKIT_REFRAME | T366–T366 | 4.4 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.42→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC86 — Binh Tư khóc, không phải lỗi của anh (39.0s, 6 → 9 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC86-KF01c | SC86-KF01a | VIDKIT_REFRAME | T370–T371 | 4.3 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC86-KF03c | SC86-KF03a | VIDKIT_REFRAME | T372–T373 | 4.3 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.58→0.50 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC86-KF02c | SC86-KF02a | EDIT_FROM_KF | T371–T372 | 4.3 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.42 | Cảnh ít hình gen, cần góc phản ứng nhẹ bám master |
### SC87 — Hiểu ra, và câu xin lửa (44.9s, 8 → 10 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC87-KF02c | SC87-KF02a | VIDKIT_REFRAME | T375–T376 | 4.5 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.50→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC87-KF03c | SC87-KF03a | VIDKIT_REFRAME | T376–T377 | 4.5 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.42→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC88 — Callback: suất cơm, phân công, yên lòng (43.7s, 8 → 10 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC88-KF03c | SC88-KF03a | VIDKIT_REFRAME | T381–T382 | 4.4 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC88-KF02c | SC88-KF02a | VIDKIT_REFRAME | T380–T380 | 4.4 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.58→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC89 — Đến lượt tôi trông hộ (41.7s, 6 → 10 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC89-KF02c | SC89-KF02a | VIDKIT_REFRAME | T384–T385 | 4.2 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC89-KF03c | SC89-KF03a | VIDKIT_REFRAME | T385–T386 | 4.2 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.58→0.50 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC89-KF01c | SC89-KF01a | EDIT_FROM_KF | T383–T384 | 4.2 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.50→0.42 | Cảnh ít hình gen, cần góc phản ứng nhẹ bám master |
| SC89-KF02d | SC89-KF02a | VIDKIT_REFRAME | T384–T385 | 4.2 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.42→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC90 — Giấy vườn, lá thư, lời hẹn (41.7s, 6 → 10 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC90-KF01c | SC90-KF01a | NEW_IMG | T387–T388 | 4.2 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.50→0.42 | Cao trào/thiếu góc thật, cần hình mới sau khi owner duyệt docs |
| SC90-KF02c | SC90-KF02a | VIDKIT_REFRAME | T388–T389 | 4.2 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.42→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC90-KF03c | SC90-KF03a | EDIT_FROM_KF | T389–T390 | 4.2 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.58→0.50 | Cảnh ít hình gen, cần góc phản ứng nhẹ bám master |
| SC90-KF01d | SC90-KF01a | VIDKIT_REFRAME | T387–T388 | 4.2 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC91 — Trẻ con hỏi lại (34.2s, 6 → 8 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC91-KF01c | SC91-KF01a | VIDKIT_REFRAME | T391–T392 | 4.3 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC91-KF03c | SC91-KF03a | VIDKIT_REFRAME | T394–T394 | 4.3 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.58→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC92 — Một người như thế ấy, hãy gõ cửa (41.7s, 6 → 10 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC92-KF03c | SC92-KF03a | VIDKIT_REFRAME | T397–T398 | 4.2 | OTS/reaction crop: crop lệch vai/tiền cảnh mờ sang phản ứng người nghe, giữ khoảng trống hướng nhìn | quiet-hold ≤1.04, easing through, nối velocity qua mối nối | 0.50→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC92-KF02c | SC92-KF02a | VIDKIT_REFRAME | T396–T397 | 4.2 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.58→0.50 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC92-KF01c | SC92-KF01a | EDIT_FROM_KF | T395–T395 | 4.2 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.42 | Cảnh ít hình gen, cần góc phản ứng nhẹ bám master |
| SC92-KF03d | SC92-KF03a | VIDKIT_REFRAME | T397–T398 | 4.2 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.42→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC93 — Sân vắng, hai suất vắng người (41.7s, 6 → 10 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC93-KF03c | SC93-KF03a | VIDKIT_REFRAME | T401–T402 | 4.2 | Wide pull-back bối cảnh: mở lại toàn cảnh từ crop trước, lộ lớp xa sương, chủ thể nhỏ lại đúng withhold | pull-back ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC93-KF01c | SC93-KF01a | VIDKIT_REFRAME | T399–T400 | 4.2 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.42→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC93-KF02c | SC93-KF02a | EDIT_FROM_KF | T400–T401 | 4.2 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.58→0.50 | Cảnh ít hình gen, cần góc phản ứng nhẹ bám master |
| SC93-KF03d | SC93-KF03a | VIDKIT_REFRAME | T401–T402 | 4.2 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.50→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
### SC94 — Câu hỏi cho khán giả, credits (47.0s, 8 → 11 nhịp)

| Mã nhịp mới | Take nguồn | Loại | T-lines bám | Thời lượng đề xuất (s) | Crop / cỡ cảnh | Camera move | Focal vào→ra | Lý do |
|---|---|---|---|---:|---|---|---|---|
| SC94-KF01c | SC94-KF01a | NEW_IMG | T403–T403 | 4.3 | Chi tiết FG occlusion: đẩy nhẹ qua lớp tiền cảnh mờ (cột/rào/lá/vai) vào trung cảnh, không che mặt | establishing-push ≤1.06, easing through, nối velocity qua mối nối | 0.50→0.58 | Cao trào/thiếu góc thật, cần hình mới sau khi owner duyệt docs |
| SC94-KF03c | SC94-KF03a | VIDKIT_REFRAME | T405–T405 | 4.3 | MCU chủ thể chính: crop cận mặt/thân chủ thể chính, giữ tiền cảnh mờ ở mép khung, eyeline không đổi trục | profile-drift ≤1.05, easing through, nối velocity qua mối nối | 0.58→0.42 | 0 gen, refresh cỡ cảnh từ take đã duyệt |
| SC94-KF04c | SC94-KF04a | VIDKIT_REFRAME | T405–T406 | 4.3 | Insert tay/đạo cụ chứng cứ: crop cận tay hoặc đạo cụ đang có sẵn trong take, không thêm vật mới, giữ vật lý thao tác | macro-push ≤1.12, easing through, nối velocity qua mối nối | 0.42→0.58 | 0 gen, refresh cỡ cảnh từ take đã duyệt |

## 5. Verify

- Tổng nhịp trước **624**, bổ sung **270**, sau **894**; giây/nhịp sau **4.28s**, nằm trong chuẩn 4–5s.
- Phân loại: `VIDKIT_REFRAME` 211, `EDIT_FROM_KF` 47, `NEW_IMG` 12.
- File này chỉ là docs chờ owner duyệt. Chưa gen hình, chưa dựng video, chưa commit/push.
