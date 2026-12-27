# LH-VI-QC-43 — Checklist Lão Hạc ngách 15+16: layout / inset / chuyển cảnh

- Mã: `LH-VI-QC-43`
- Ngày: 2026-12-28
- Áp cho: video test SC01–08 và toàn tập 94 cảnh, ngang 1920×1080 + dọc 1080×1920
- Nguồn chốt: LH-VI-SCRIPT-35 (94 cảnh/406 VO, 94 inset, 94 FX), LH-VI-HINH-34, LH-VI-INSET-35, LH-VI-DOC-37 chuyển cảnh/slowmotion, LH-VI-DOC-41 sub bo hẹp, LH-VI-DOC-42 hình theo layout, LH-MP3-26, neo 12 nhân vật
- Cách dùng: tick `[x]` chỉ khi có bằng chứng (frame/timecode/file). Chưa kiểm = `[ ]`. Một mục FAIL ở cổng cứng = không giao/đăng, sửa rồi QC lại.

## 0. Cổng cứng trước khi dựng

- [ ] Đọc mục lục rule + rule liên quan ngách 15+16, ghi log đã đọc
- [ ] Kịch bản đúng LH-VI-SCRIPT-35, thoại 406 VO không tự đổi
- [ ] Hình bám neo 12 nhân vật làm gốc: lão khăn đen áo nâu; ông giáo áo dài đen quần trắng, không khăn xếp/kính/ria lạ; vợ khăn đen; Binh Tư tóc rối áo rách; bán cá nam khăn đen gọi “chú”; học trò áo xanh; người mua/gạ/hàng xóm nam khăn đen; Cậu Vàng chó vàng
- [ ] Giới tính + xưng hô đúng bảng đầu script, không gọi bán cá là “cô”
- [ ] Mẫu duyệt trước khi nhân toàn tập; chưa duyệt mẫu thì không gen/dựng hàng loạt
- [ ] Quét từ nhạy cảm trước sinh giọng; hàm ý “gói bột đắng/không còn nữa”, không mở gói khăn SC78/79
- [ ] Mã PA2 mọi file mới; manifest + quét mã trước giao; không file trùng/trùng MD5

## 1. Layout — không che mặt, không che Cậu Vàng

- [ ] Tranh full-frame, không card/nền mờ, không chữ “Minh họa do AI vẽ” trên khung
- [ ] 20% trên khung là trời/tường/lá mờ yên, không mặt/đầu — vùng đặt sub
- [ ] Một góc dưới trống nền đất/sân ~30% rộng — vùng đặt inset/badge; chủ thể dồn 2/3 còn lại
- [ ] Mặt mọi nhân vật là vùng cấm tuyệt đối (đệm 4% khung) cho sub/inset/badge/header
- [ ] Cậu Vàng hiện đủ đầu–thân–đuôi, không bị inset/badge/sub che (lỗi SC08 đã sửa: cậu cạnh lão giữa khung)
- [ ] Header “LÃO HẠC • NAM CAO” góc trái trên, nhỏ, không che mặt/sub
- [ ] Ngang: inset ≤24–27% rộng, góc dưới đối diện mặt; badge ≤34% rộng góc dưới, nền badge cắt trong suốt, không viền trắng lộ
- [ ] Dọc: inset ≤40% rộng bên trái, đáy ~73,5% chiều cao; badge ≤62% căn giữa cùng mức đáy; né cột nút TikTok bên phải + caption đáy 17%
- [ ] Zoom/pan không đẩy mặt/Cậu Vàng vào vùng sub/inset
- [ ] Credits cuối thẻ tĩnh 2 cột ≥4 giây, khai AI + đúng giọng tổng hợp

## 2. Phụ đề karaoke từng từ — không dồn cục

- [ ] Karaoke 1 dòng, cụm 4–7 từ, không hộp 2 dòng hiện cả câu
- [ ] Nền đen bo hẹp ôm sát chữ: đệm ngang 0,28×cỡ chữ, đệm dọc 0,08×cỡ chữ, bo góc nhỏ; hộp dài/ngắn theo cụm thật
- [ ] Cao hộp ngang 55–63px/1080, dọc 52–59px/1920
- [ ] Từ đang đọc vàng, còn lại trắng; đổi cụm theo timing thật từng VO, không ước lượng lệch nghe thấy
- [ ] Sub vùng trên dưới header, lệch phía vùng trống từng cảnh, không che mặt/Cậu Vàng
- [ ] Dấu tiếng Việt đầy đủ; không chữ AI trên khung

## 3. Inset/badge ngách 15 — đúng ý đồ, đúng vị trí, không đứng lâu

- [ ] Đủ 94/94 inset/badge, mỗi cảnh 1 cái riêng, vẽ riêng bám neo, không cắt tranh chính/bảng neo
- [ ] Đúng ý đồ điện ảnh: cỡ/góc máy, tiền–trung–hậu cảnh, blocking/eyeline, motif callback (hai bát cơm 03→56→88→93; gói lá chuối 08→15→46→59; túi tiền/giấy vườn; than hồng 63→64→87; lớp học; cổng đóng/mở)
- [ ] Đúng vị trí: góc dưới đối diện mặt, chừa vùng sub trên, dọc né UI TikTok
- [ ] Hiện đúng dòng thoại, tắt trước câu đinh/punchline — chống chia mắt (split-attention)
- [ ] Không đứng lâu: inset chỉ ở nhịp setup/reaction, không treo suốt cảnh; ô phản ứng 0,3–0,5s sau câu đinh
- [ ] Ô inset/badge viền rõ, trượt vào như ô truyện tranh; chia khung ghép hình theo vật thật (nan rào SC06, thuốc/cơm SC33, hai túi tiền SC58)
- [ ] Dấu cảm xúc/chữ tiếng động chỉ nửa đầu, tắt trước câu đinh
- [ ] Hài/badge vui giảm sau SC50, cắt hẳn từ SC78 — chỉ inset trầm + FX chậm
- [ ] Badge chữ đúng nguyên văn: SC01 “Cụ Hạc không còn nữa rồi”, SC06 “Phân công rõ ràng”

## 4. Chuyển cảnh + slowmotion — thấy được, có lý do

- [ ] Đủ 94 FX riêng từng cảnh theo DOC-37, không cảnh nào đứng hình trơ không chuyển
- [ ] Loại FX tiếng người rõ: mờ chồng, cắt khớp hình, ô truyện trượt vào, chia khung ghép hình, đứng hình phản ứng, phóng/thu chậm, lia máy, lật trang, khép vòng tròn, tối dần, hòa hình, slowmotion
- [ ] Phóng/thu/lia có lý do trong thoại; giữ hướng nhìn/hướng đi, không đảo trục
- [ ] Cắt khớp đạo cụ motif; tiếng đi trước hình 0,1–0,2s cảnh thường; câu đinh/bi giữ lặng sau câu
- [ ] Thời lượng: hài 0,3–0,45s; thường 0,5–0,6s; bi từ SC50 0,8s; từ SC78 1,0s; vào/ra chậm dần
- [ ] Whip-pan/lia nhanh chỉ đoạn hài; lật trang chỉ hồi tưởng SC12/22/48; khép vòng tròn chỉ trăng/đèn/than/cửa sáng SC16/38/64/84
- [ ] Slowmotion đúng 2 chỗ, không thêm bừa: SC34 dòng cháo chia đôi (lia dọc + phóng 1,00→1,08 + hòa inset, 1,2s); SC49 Cậu Vàng quay đầu (phóng chậm vào mắt, lia ngược dây dắt về lão, đứng hình 0,4s)
- [ ] Ảnh tĩnh slowmotion giả lập phóng rất chậm + hòa hai lớp + giữ lặng, không kéo dài thoại/duration VO
- [ ] Nhịp chậm dần theo hồi; từ SC78 cắt hẳn hiệu ứng vui
- [ ] Đây chỉ là hiệu ứng truyện tranh, không chuyển kịch bản thành truyện tranh

## 5. Giọng + nhịp

- [ ] Mỗi nhân vật một giọng LH-17; ông giáo GM-1230 giữ y nguyên; bán cá tươi tỉnh
- [ ] Thẻ diễn vào TTS: ngắt đúng điểm 0,2s, nhấn/lên/xuống/cười trong giọng/nghẹn; không phẳng/gây ngủ, không kéo chậm cả câu
- [ ] Đo duration thật từng VO, khóa hình/sub/karaoke/inset/FX theo duration
- [ ] Loudness ~-14 LUFS, thì thầm rõ, hô không vỡ, nối không tách-tạch
- [ ] Hook nói giây đầu, không thẻ tiêu đề im lặng; giới thiệu tác phẩm cảnh 02
- [ ] Nhạc tự tạo chìm dưới giọng nếu có, không lấp punchline/bi

## 6. Hình ảnh QC từng cảnh

- [ ] Ngang 94/94 2560×1440 nguồn, dọc 94/94 1080×1920 full-frame riêng, không cắt ngang
- [ ] Đếm người đúng script, không người/mặt lạ thừa, rà nền/cửa/gương
- [ ] Ý đồ điện ảnh, không minh họa nguyên văn thoại, không lặp bố cục
- [ ] Sai neo/che mặt/che Cậu Vàng = gen lại nguyên bức, so cũ/mới ghi nhãn

## 7. Video + đóng gói

- [ ] Test ghi rõ test/720p nếu là test; final 1920×1080 + 1080×1920, 30fps, H.264 High/yuv420p/tv, faststart
- [ ] Decode-scan sạch; trích frame đầu/giữa/cao trào/cuối/credits kiểm mắt
- [ ] QC độc lập ≥2 vòng, sửa lỗi 3–6 vòng; checklist tick kèm bằng chứng gửi kèm video
- [ ] Manifest byte/SHA-256, cây thư mục chuẩn 36, Drive + GitHub document (không media lên GitHub), branch→PR→merge, báo check xanh/đỏ
- [ ] Chưa đăng khi owner chưa duyệt final; setup đăng đầy đủ, không trẻ em, khai AI, thumbnail riêng ngang/dọc

## Bảng chấm nhanh từng cảnh (điền khi QC)

| Cảnh | Mặt/Cậu Vàng không che | Sub bo hẹp từng từ | Inset đúng dòng/vị trí/không lâu | FX thấy được | Neo khớp | Kết luận |
|---|---|---|---|---|---|---|
| SC01 | [ ] | [ ] | [ ] | [ ] | [ ] | |
| SC03 | [ ] | [ ] | [ ] | [ ] | [ ] | |
| SC06 | [ ] | [ ] | [ ] | [ ] | [ ] | |
| SC08 | [ ] | [ ] | [ ] | [ ] | [ ] | |
| SC34 slowmotion | [ ] | [ ] | [ ] | [ ] | [ ] | |
| SC49 slowmotion | [ ] | [ ] | [ ] | [ ] | [ ] | |
| SC78–94 bi | [ ] | [ ] | [ ] | [ ] | [ ] | |

**Kết luận QC:** [ ] PASS giao owner duyệt  [ ] FAIL — sửa mục: ______
