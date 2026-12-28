# LH-VI-DOC-46 — Thiết kế lại inset + layout phóng lớn + kiểm sửa giọng nhân vật (2026-12-28)

> Đi kèm kịch bản **LH-VI-SCRIPT-46** + cue máy đọc `LH-VI-DOC-46-inset-layout-giong-cues.json`. Trạng thái: chờ owner duyệt; chưa gen/dựng/đăng/push.

## 1. Vì sao inset cũ không phù hợp

- Bản 35 gắn cứng 1 inset/cảnh; video test 44 hiện inset 4,5s từ đầu cảnh: inset đến trước khi thoại nhắc tới nó, đứng lâu thành tranh phụ treo, tắt không theo câu đinh — sai dòng, sai nhịp.
- Inset cũ 24–27% rộng ngang, nội dung thường là cảnh rộng thu nhỏ: trên điện thoại nhỏ, không đọc được chi tiết, lại lặp tranh chính.
- Vị trí cố định góc dưới bất kể mặt/Cậu Vàng/eyeline ở đâu: có cảnh che thân Cậu Vàng (badge dọc SC06 bản 44), có cảnh inset nằm ngược hướng nhân vật đang nhìn.

## 2. Inset mới: đúng dòng / đúng vị trí / không lâu

| Hạng mục | Cũ (35/44) | Mới (46) |
|---|---|---|
| Số cue | 94 (1/cảnh) | 97 cue/94 cảnh, cảnh dài 2 nhịp ngắn |
| Kích hoạt | Đầu cảnh/setup | Đúng VO + cụm từ khóa nguyên văn trong dòng đó |
| Thời lượng | 4,5s treo | 1,4–2,8s, trung bình 2,26s, tắt trước câu đinh |
| Loại | Inset/badge lẫn | Chi tiết 35, motif 28, phản ứng 25, ký ức 5, chia khung 3, badge 1 |
| Nội dung ô | Cảnh rộng thu nhỏ | Cận, chủ thể >70% ô, thêm 1 thông tin mới |
| Badge | Hiện cùng cảnh | Chỉ bật sau câu đinh 1,4s như dấu chấm |

Luật cứng: cấm lặp tranh chính, cấm lặp chữ phụ đề, cấm badge trước punchline, cấm manpu/hài từ SC78, slowmotion chỉ SC34/SC49, chia khung ghép hình chỉ SC06/SC33/SC58 theo vật thật.

Mẫu SC01–08 (để duyệt trước khi nhân toàn tập):

| Cảnh | Cue | Kích hoạt | Giữ |
|---|---|---|---|
| SC01 | Cận chén trà chao + badge sau câu đinh | VO-003 “Chén trà trên tay tôi chao đi” / VO-002 “cụ Hạc không còn nữa rồi” | 2,0s / 1,4s |
| SC02 | Panel cậu vểnh tai | VO-007 “cậu nghe thấy đấy” | 1,6s |
| SC03 | Cận hai bát đầu cá/muối vừng | VO-012 “một bát thì có đầu cá” | 2,2s |
| SC04 | Khoảng trống cạnh lão | VO-018 “phần còn lại của con mình” | 2,4s |
| SC05 | Panel vợ nhướng mày | VO-020 “cái mặt ông thì” | 1,4s |
| SC06 | Chia khung nan rào | VO-023 “cậu trông tôi chứ còn ai nữa” | 2,2s |
| SC07 | Panel cậu sủa/lớp lén nhìn | VO-026 “Chỉ có cậu sủa một tiếng” | 1,8s |
| SC08 | Cận đếm xu, rồi cận gói lá chuối | VO-031 “để tôi đếm lại đã nhé” / VO-036 “gói kỹ vào lá chuối” | 2,0s / 2,2s |

## 3. Layout phóng lớn

| Lớp | Ngang 1920×1080 | Dọc 1080×1920 |
|---|---|---|
| Inset chi tiết/motif/ký ức | 640×480 (33% rộng), góc dưới phía trống, lề/đáy 48px | 620×465 (57% rộng), trái lề 36px, đáy 78% cao |
| Panel phản ứng | 560×420 | 560×420, trái, đáy 78% |
| Badge | 720×160 | 760×170 |
| Karaoke | Chữ 56px, hộp ~76px, cụm 4–6 từ, nền đen bo hẹp ôm chữ, vùng trên dưới header | Chữ 54px, hộp ~74px, cụm 4–5 từ |
| Header | 36px góc trái trên | 36px góc trái trên |
| Vùng trống tranh chính | Dưới một phía 38% rộng × 48% cao cho inset; chủ thể/mặt/Cậu 62% còn lại; đầu dưới 26%; 20% trên trống cho sub | Chủ thể lệch phải/trên; trống trái-dưới cho inset; né cột nút phải + caption đáy 17% |

Viền inset trắng 8px, bo góc 20px, bóng nhẹ. Vào trượt theo eyeline + phóng 94%→100% 0,3s; ra thu 96% + mờ 0,3s (từ SC78: 0,5s chậm). Không che mặt/Cậu Vàng/karaoke trong mọi cue — tranh chính gen lại theo vùng trống này khi owner duyệt mẫu, không dùng lại bố cục cũ rồi ép inset lớn lên.

## 4. Giọng nhân vật: lỗi tìm thấy + cách sửa

Rà máy 406 VO + manifest/segment MP3-26:

- **Lẫn vai (lỗi chính):** 99/305 VO người dẫn chứa 106 đoạn thoại trực tiếp của nhân vật khác (lão 66, vợ 22, học trò 6, Binh Tư 6, hàng xóm 3, gạ vườn 1, người mua 1, bán cá 1) nhưng đọc bằng giọng ông giáo; chỉ 101 VO có giọng nhân vật riêng. Nghe sẽ thấy vợ/lão/học trò lúc giọng mình lúc giọng ông giáo.
- **Đọc trùng:** VO-026 người dẫn đọc câu hỏi của học trò, VO-027 học trò đọc lại y nguyên.
- **Chưa cast:** hàng xóm (3 VO riêng + 3 đoạn trích), người mua (2+1), người gạ vườn (4+1) chưa có giọng — gen toàn tập lúc này sẽ phải bịa/dùng trùng giọng.
- **Âm lượng lệch:** segment mẫu −21,6…−18,9 LUFS; bán cá to hơn người dẫn ~1,5 LUFS do gain +0,8, lão bị gain −0,5. Tốc độ đo thật: người dẫn 3,39 từ/s, lão 3,39, vợ 3,95 (1 mẫu), bán cá 3,23 dù tempo 1,10.

Sửa trong bản 46: tách mọi đoạn trích sang đúng giọng người nói (bảng 99 VO ở cuối kịch bản), cắt trùng VO-026/027, bỏ gain riêng + normalize từng segment ±0,5 LUFS rồi mới nối (~−14 LUFS toàn file), VO dẫn >12s tách theo câu khi gen, cast mẫu 3 vai nam còn thiếu cho owner duyệt trước khi gen toàn tập. Chưa QC tai người — mẫu SC01–08 gen lại theo luật này để owner nghe duyệt trước.

## 5. Bước tiếp đề xuất

Owner duyệt bản 46 → làm mẫu SC01–08: hình bố cục vùng trống lớn + inset cue 46 + giọng tách vai, ngang+dọc, gửi xem/nghe → duyệt mẫu mới gen toàn tập. Chưa đăng.
