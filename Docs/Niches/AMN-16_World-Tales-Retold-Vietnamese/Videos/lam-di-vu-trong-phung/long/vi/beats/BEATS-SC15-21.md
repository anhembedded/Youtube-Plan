# BEATS SC15–21 — Làm Đĩ AMN-16 (pilot SC08–21, phần SC15–21)

- Chỉ hình + panel crop, **chưa dựng timeline** (voice SC08+ chưa có).
- Crop: panel thật theo `CROP-COORDINATES-REAL.md` trên master canonical `full-redo/images/PG15.webp…PG21.webp` (SC19 = PG19A + PG19B). Tên `PGxx-CR#.webp`.
- Inset: `SCxx-IN##.webp`, toàn khung 16:9 2048×1152, sơn dầu lãng mạn da mịn sáng hổ phách–teal, sạch chữ/UI/band/panel border. **Mọi lần gen đều đính refer**: master canonical của trang + anchor nhân vật (`01` Huyền / `04` Cha / `05` Mẹ / `06` Bà hai / `09-luu-anchor-owner.png` Lưu, tùy cảnh) + style refer `PG19A.webp`.
- Khóa đã áp: Huyền tròn 20, thanh tú yêu kiều, tóc đen dài qua vai xõa, chỉ Huyền đẹp (nữ phụ plain/già hơn); ở nhà + bữa cơm SC19 mặc **áo cánh** ngà + quần đen; Lưu đúng anchor owner (áo dài the đen dài, quần trắng, gile sờn, ôm sách sờn); SC15 đêm mưa chỉ bóng/vở trắng/tay chạm cổ tay — không ôm hôn literal, không gợi dục; SC20–21 vùng không đùa: phòng trống/vật chứng/bóng/cửa khép, không mặt khóc trực diện, không sexy, không hiện phương thức/thi thể.
- Đã tự kiểm contact sheet từng inset; gen lại 3 bản fail: `SC18-IN03` + `SC18-IN04` (Lưu chưa rõ áo dài the đen/gile) và `SC19-IN01` (tay áo Huyền ra hồng → áo cánh ngà). Bản trong `assets/` là bản đã thay.

## ⚠️ Nhịp beat vs độ dài voice thật (đọc trước khi dựng)

Giây gợi ý dưới đây giữ đúng nhịp yêu cầu (SC15–19: 3–6s/beat; SC20–21: 8–12s/beat lặng), nhưng **voice thật dài hơn tổng beat gợi ý ở mọi cảnh** (ước tính 2,6 từ/giây + nghỉ ghi trong script). Khi có voice, mỗi beat phải hold/zoom-pan chậm trong khung (đặc biệt crop panel dọc) hoặc bổ sung sub-beat zoom vùng — không cắt nhanh cho khớp số giây gợi ý.

| Cảnh | T-ID | Số từ | Ước tính voice | Số beat | Tổng giây gợi ý | Hold thực tế TB/beat |
|---|---|---:|---:|---:|---:|---:|
| SC15 | T069–T070 | 268 | ~104s | 9 | 48s | ~11,6s |
| SC16 | T071–T073 | 159 | ~63s | 8 | 41s | ~7,9s |
| SC17 | T074–T076 | 135 | ~54s | 8 | 39s | ~6,7s |
| SC18 | T077–T082 | 156 | ~63s | 9 | 48s | ~7,0s |
| SC19 | T083–T092 | 301 | ~121s | 11 | 63s | ~11,0s |
| SC20 | T093–T096 | 250 | ~100s | 5 | 58s | ~20,0s |
| SC21 | T097–T100 | 195 | ~77s | 6 | 64s | ~12,9s |

Riêng T070 một mình 221 từ (~85s) và SC20 (~100s/5 beat) là hai chỗ lệch nhịp lớn nhất — cần quyết khi dựng: zoom chậm nhiều lớp trong beat, hay gen thêm inset. Chưa tự gen vượt khung 8–12 / 4–6 beat được giao.

## SC15 — Đêm không ngủ (T069–T070) · 2 crop + 7 inset = 9 beat

| # | File | Loại | Nội dung | Cue | Giây gợi ý |
|---|---|---|---|---|---:|
| 1 | `SC15-IN01.webp` | inset | Mưa mái ngói/hiên, đèn dầu sau chớp cửa, sân ướt — không người | T069 đầu | 4 |
| 2 | `PG15-CR1.webp` | crop | Hành lang trống, trà nguội, Huyền xa cửa tay chạm khung | T069 cuối–T070 đầu | 6 |
| 3 | `SC15-IN02.webp` | inset | Huyền áo cánh nhỏ một mình ngoài cửa phòng sách, vệt sáng dưới cửa | T070 | 5 |
| 4 | `SC15-IN03.webp` | inset | Cận tay áo cánh chạm khung cửa rồi ngập ngừng | T070 | 4 |
| 5 | `SC15-IN04.webp` | inset | Lưu mở cửa ôm sách, Huyền cách một bước, ngưỡng sáng ở giữa, không chạm | T070 | 6 |
| 6 | `SC15-IN06.webp` | inset | Cận hai bàn tay: tay Lưu khẽ gần cổ tay Huyền, cô không rụt | T070 | 5 |
| 7 | `SC15-IN05.webp` | inset | Chỉ bóng hai người trên vách, gần mà chưa nhập — ám chỉ thuần | T070 | 6 |
| 8 | `PG15-CR2.webp` | crop | Vệt sáng dưới cửa khép + bóng nhập một trên vách | T070 | 6 |
| 9 | `SC15-IN07.webp` | inset | Vở mở trang trắng tinh, bút đặt xuống không viết, đèn thấp, mưa ngoài chớp | T070 cuối | 6 |

## SC16 — Vượt ranh giới (T071–T073) · 3 crop + 5 inset = 8 beat

| # | File | Loại | Nội dung | Cue | Giây gợi ý |
|---|---|---|---|---|---:|
| 1 | `SC16-IN01.webp` | inset | Nắng sớm qua khe chớp lên bàn, sách sờn nằm nghiêng, không người | T071–T072 | 5 |
| 2 | `PG16-CR1.webp` | crop | Huyền bên vở mở hai trang trắng, bút đặt ngang | T071 | 6 |
| 3 | `SC16-IN03.webp` | inset | Cận tay áo cánh khép vở trắng | T071 cuối | 4 |
| 4 | `SC16-IN02.webp` | inset | Huyền áo cánh soi gương nhỏ, tóc xõa hơi rối, mặt điềm tĩnh giữ phẩm giá | T072 | 6 |
| 5 | `PG16-CR2.webp` | crop | Huyền ngẩng nhìn nắng ngoài cửa sổ | T072 | 5 |
| 6 | `SC16-IN04.webp` | inset | Huyền áo cánh profile bên cửa sổ, phố sau mưa, quyết tâm lặng | T072 cuối | 5 |
| 7 | `PG16-CR3.webp` | crop | Cận Huyền quay sang ngoài khung, ánh mắt quyết định | T073 đầu | 4 |
| 8 | `SC16-IN05.webp` | inset | Huyền nói với Lưu đứng xa ôm sách, nắng ở giữa, không chạm | T073 | 6 |

## SC17 — Giấu giếm (T074–T076) · 3 crop + 5 inset = 8 beat

| # | File | Loại | Nội dung | Cue | Giây gợi ý |
|---|---|---|---|---|---:|
| 1 | `SC17-IN01.webp` | inset | Cận phong thư trắng kẹp giữa trang sách, ngón tay đẩy sâu vào | T074 | 4 |
| 2 | `PG17-CR1.webp` | crop | Huyền bên bàn học, sách mở một trang, tay giữ mép trang | T074 | 6 |
| 3 | `SC17-IN02.webp` | inset | Huyền–Lưu hai đầu hành lang dài chỉ dám nhìn, khoảng trống ở giữa | T074 | 5 |
| 4 | `SC17-IN03.webp` | inset | Cận guốc + gấu áo đen của mẹ dừng ngoài cửa, vệt sáng dưới cửa | T074 cuối | 4 |
| 5 | `SC17-IN04.webp` | inset | Huyền áo cánh giả vờ đọc, mặt ửng, tay nắm sách quá chặt | T074–T075 | 5 |
| 6 | `PG17-CR2.webp` | crop | Mẹ áo đen đứng ở cửa không bước vào | T075 | 5 |
| 7 | `PG17-CR3.webp` | crop | Cận tay Huyền che phong thư trên trang sách | T076 | 5 |
| 8 | `SC17-IN05.webp` | inset | Mẹ đi rồi: Huyền tựa cửa ôm sách, nhắm mắt thở ra | T076 cuối | 5 |

## SC18 — Bàn trốn (T077–T082) · 3 crop + 6 inset = 9 beat

| # | File | Loại | Nội dung | Cue | Giây gợi ý |
|---|---|---|---|---|---:|
| 1 | `SC18-IN01.webp` | inset | Cận tay đếm tiền ít ỏi trên khăn ren (tiền mờ, không số đọc được) | T077 | 5 |
| 2 | `SC18-IN02.webp` | inset | Vòng bạc cũ trên khăn ren cạnh mấy đồng xu | T077 | 4 |
| 3 | `PG18-CR1.webp` | crop | Huyền mở khăn tiền, tay run mắt sáng | T077–T078 | 6 |
| 4 | `SC18-IN03.webp` | inset | Phố chiều: Huyền áo dài hồng cầm gói khăn nói kế hoạch, Lưu áo dài the đen + gile ôm sách nghe | T078 | 6 |
| 5 | `SC18-IN04.webp` | inset | Lưu nhìn gói khăn tiền, cười khô nửa tin nửa lo, Huyền profile tiền cảnh | T079–T080 | 5 |
| 6 | `PG18-CR2.webp` | crop | Hai mặt gần nhau cười ngắn | T079–T081 | 5 |
| 7 | `SC18-IN05.webp` | inset | Ga tàu bình minh trong tưởng tượng, hai người nhỏ nhìn tàu xa, không biển chữ | T081–T082 | 6 |
| 8 | `PG18-CR3.webp` | crop | Giấy trắng + tiền trên bàn, mép khung tối | T082 | 5 |
| 9 | `SC18-IN06.webp` | inset | Hai vé tàu trắng trơn + gói khăn, bóng cửa khép bò qua — thứ Năm sắp tới | T082 cuối | 6 |

## SC19 — Tin định hôn (T083–T092) · 6 crop (PG19A×3 + PG19B×3) + 5 inset = 11 beat

| # | File | Loại | Nội dung | Cue | Giây gợi ý |
|---|---|---|---|---|---:|
| 1 | `SC19-IN01.webp` | inset | Cận đũa Huyền áo cánh khựng trên bát cơm, tay cha đặt chén trà xuống | T083 | 5 |
| 2 | `PG19A-CR1.webp` | crop | Cả nhà quanh bàn cơm, cha đầu bàn, mẹ cúi, bà hai quạt | T083 | 6 |
| 3 | `SC19-IN02.webp` | inset | Cha tuyên bố, Huyền **áo cánh** mép bàn chết lặng, mẹ cúi, bà hai áo kem hoa cầm quạt | T084 | 6 |
| 4 | `SC19-IN03.webp` | inset | Vật chứng Kim không người: chìa khóa, đồng hồ vàng mặt trơn, ly rượu trên bàn phụ | T085 | 6 |
| 5 | `PG19A-CR2.webp` | crop | Cận Huyền cầm đũa khựng nghe | T086, T088 | 5 |
| 6 | `PG19A-CR3.webp` | crop | Qua vai Huyền: cha đối đáp không nhìn con, mẹ cúi cạnh | T087, T089 | 5 |
| 7 | `SC19-IN04.webp` | inset | Huyền áo cánh đứng đối đáp tay nắm gấu áo, cha–mẹ ngồi sau | T088–T090 đầu | 6 |
| 8 | `PG19B-CR1.webp` | crop | Cận Huyền hỏi ngược nhìn mẹ, mẹ quay lưng tiền cảnh | T090 | 6 |
| 9 | `PG19B-CR2.webp` | crop | Cận tay mẹ gấp đi gấp lại góc khăn, mặt ngoài khung | T091 | 6 |
| 10 | `PG19B-CR3.webp` | crop | Huyền chết lặng cầm giấy hẹn, cha đập bàn hậu cảnh | T092 | 6 |
| 11 | `SC19-IN05.webp` | inset | Đêm: bóng người gõ cửa phòng trọ Lưu, Lưu quay lưng xa trong vệt đèn — tin đã lan tới | T092 cuối | 6 |

## SC20 — Lưu tuyệt vọng (T093–T096) · [NO-HUMOR] 2 crop + 3 inset = 5 beat lặng

Không người trực diện, không phương thức/thi thể, không lãng mạn hóa. Toàn bộ là phòng trống/vật chứng/cửa khép.

| # | File | Loại | Nội dung | Cue | Giây gợi ý |
|---|---|---|---|---|---:|
| 1 | `SC20-IN01.webp` | inset | Phòng trọ trống: ghế đẩy ra, bàn đèn sắp cạn, áo đen treo tường bất động | T093 | 12 |
| 2 | `PG20-CR1.webp` | crop | Bàn đèn, giấy, sách trong phòng không người | T093–T094 | 12 |
| 3 | `SC20-IN02.webp` | inset | Sách sờn mở trang cũ + tờ giấy úp mặt xuống, đèn cháy thấp | T094 | 10 |
| 4 | `PG20-CR2.webp` | crop | Thư chưa bóc trên bàn tối, đèn tắt dần | T095 | 12 |
| 5 | `SC20-IN03.webp` | inset | Sáng hôm sau: cửa phòng trọ khép, không còn vệt sáng, thư trắng chưa bóc tiền cảnh | T095–T096 | 12 |

## SC21 — Tang tóc lặng (T097–T100) · [NO-HUMOR] 3 crop + 3 inset = 6 beat lặng

Không mặt khóc trực diện, không đùa, không sexy; đau qua tay ôm sách/vải cưới/kéo cắt/tay giơ đo.

| # | File | Loại | Nội dung | Cue | Giây gợi ý |
|---|---|---|---|---|---:|
| 1 | `PG21-CR1.webp` | crop | Vải gấm đỏ rượu + kéo chiếm tiền cảnh, Huyền nhỏ quay lưng bên cửa sổ ôm sách | T097 | 12 |
| 2 | `SC21-IN01.webp` | inset | Cận tay áo cánh ôm chặt cuốn sách của Lưu cạnh hoa cưới, không mặt | T097 | 10 |
| 3 | `SC21-IN02.webp` | inset | Cận tay thợ may cắt vải gấm đỏ rượu đều đều, thước không số | T097–T098 | 10 |
| 4 | `PG21-CR2.webp` | crop | Tay mẹ bên cửa, họ hàng mờ ngoài sáng — sợ người ta nhìn | T098 | 10 |
| 5 | `PG21-CR3.webp` | crop | Huyền giơ vải cho thợ, mặt profile xa nhỏ | T099 | 10 |
| 6 | `SC21-IN03.webp` | inset | Sau lưng Huyền áo cánh giơ tay cho thợ đo, mẹ mờ ở cửa nhìn ra — búp bê biết nghe lời | T099–T100 | 12 |

## Minor còn lại (không chặn pilot, ghi để owner quyết)

1. **Crop master lệch khóa áo cánh**: PG16/PG17/PG19A/PG19B/PG21 crop Huyền mặc áo dài hồng (master canonical cũ), trong khi inset ở nhà/bữa cơm là áo cánh ngà theo khóa nhiệm vụ. Xen kẽ crop–inset sẽ thấy đổi trang phục. Muốn liền mạch phải gen lại master/crop các trang này theo áo cánh — chưa tự làm vì ngoài phạm vi được giao.
2. **PG18-CR2** Lưu trong crop trông trẻ và mặc vest kiểu Tây hơn anchor owner; inset SC18-IN03/IN04 đã sửa đúng áo dài the đen + gile + ôm sách (IN04 ngồi nên gấu áo dài/quần trắng không lộ rõ).
3. **PG21-CR3** tóc Huyền buộc đuôi ngựa trong crop (khóa: xõa dài qua vai); beat 5 mặt nhỏ/xa nên ít lộ, inset SC21-IN03 đã xõa dài đúng khóa.
4. **SC19-IN03** chìa khóa ra dáng chìa cổ hơn chìa ô tô 1930s; đọc như vật chứng giàu (đồng hồ vàng + ly rượu) vẫn rõ, không chữ/số.
5. **SC17-IN03** quần dưới gấu áo đen của mẹ sáng màu; chỉ thấy chân/guốc, không mặt.
6. Tiền/vé/thư/vở/đồng hồ/thước trong inset đều trắng trơn hoặc mờ — không chữ/số đọc được ở độ phân giải kiểm tra.
7. Lệch nhịp beat–voice như bảng đầu file: cần quyết zoom/hold hay gen thêm khi có voice, nhất là T070 và SC20.

## Đợt 2 — inset ý đồ điện ảnh (gen 2026-12-23, khóa 3–6s/beat; SC20 giữ 8–12s)

Nguyên tắc owner: gen theo **ý đồ điện ảnh**, không minh họa literal lời thoại; supplement/counterpoint/withhold, vật chứng đổi nghĩa, bóng/gương/tiền cảnh, tắt tiếng vẫn kể được. SC15 chỉ ám chỉ bóng/vật, không ôm hôn/thân thể gợi dục. SC20 không phương thức/thi thể/lãng mạn hóa. Refer: master trang + anchor + style PG19A; Lưu anchor owner, Huyền tóc dài tròn 20.

| File | Chèn sau beat cũ | Job điện ảnh |
|---|---|---|
| SC15-IN08 | B01 | Nén thời gian: giọt mưa từ hiên rơi cắt vệt đèn dầu phản chiếu sân ướt, không người — đêm dài kể bằng giọt nước. |
| SC15-IN09 | B02 | Khoảng cách: hành lang dài, cửa phòng sách nhỏ sáng ở cuối, bóng Huyền trên vách dài hơn người — lễ giáo là chiều dài hành lang. |
| SC15-IN10 | B04 | Withhold/reaction giấu: cận then cửa và khe sáng, ngón tay Huyền rút khỏi khung để lại vệt ẩm trên gỗ — do dự ở đầu ngón tay. |
| SC15-IN11 | B04 | Withhold phía Lưu: trang sách dừng lật giữa chừng, bóng bàn tay bất động trên trang, không thấy mặt — người trong phòng cũng không ngủ. |
| SC15-IN12 | B05 | Ngưỡng cửa từ thấp: guốc Huyền và giày vải Lưu hai phía vệt sáng dưới cửa, không thân thể — một bước chân là cả ranh giới. |
| SC15-IN13 | B06 | Gương nước: chậu nước mưa hiên nhà phản chiếu đèn run và hai bóng mờ không rõ nét — cảm xúc chỉ còn là phản chiếu. |
| SC15-IN14 | B07 | Vật chứng thời gian: bấc đèn dầu cháy thấp nghiêng theo gió cửa khép, mép hai bóng trên vách vừa chạm nhau — ám chỉ thuần. |
| SC15-IN15 | B08 | Sau đêm mưa, không người: áo dài vắt trên ghế còn thấm lạnh cạnh vở trắng, giọt mưa cuối ngoài hiên — chuyện đã xảy ra kể bằng vật còn lại. |
| SC16-IN06 | B02 | Withhold cực cận: nửa trang vở trắng chiếm khung, bóng cây bút đổ lên giấy mà không chạm — im lặng là nội dung. |
| SC16-IN07 | B04 | Gương chia đôi: chỉ nửa mặt Huyền tóc rối trong gương mờ hơi, nửa khung kia là phố nắng sau mưa — người cũ/người mới cùng một khung. |
| SC16-IN08 | B07 | Transition vật: sách sờn nằm nghiêng bóng dài trên bàn, chân Huyền bước qua vệt nắng ngưỡng cửa, Lưu vắng mặt — bước tiếp kể bằng bước chân. |
| SC17-IN06 | B03 | Quyền lực bóng: bóng mẹ dài phủ kín cửa phòng Huyền, trong khe cửa chỉ thấy tay Huyền giữ chặt cuốn sách — giám sát kể bằng bóng. |
| SC17-IN07 | B06 | Vật chứng nguy hiểm: phong thư kẹp giữa trang sách bị bóng guốc mẹ che tối, ngón tay Huyền rút vội khỏi mép trang. |
| SC18-IN07 | B02 | Vật chứng mất mát: khăn tay mở, vệt sáng tròn nơi vòng bạc từng nằm, mấy đồng tiền ít ỏi bên cạnh — tự do mua bằng thứ đã bán. |
| SC18-IN08 | B07 | Hy vọng ngoài khung: bóng bánh sắt/ray tàu mờ lướt qua cửa sổ, tiền cảnh gói khăn và hai tách trà nguội — tương lai chỉ là bóng đi qua. |
| SC19-IN06 | B01 | Mở cao trào bằng vật: chén trà cha đặt xuống tạo vòng sóng, đũa Huyền bất động ở mép khung — phán quyết bắt đầu từ mặt bàn. |
| SC19-IN07 | B02 | Counterpoint vắng mặt: chiếc ghế trống cạnh Huyền bị bóng cha đầu bàn phủ lên — người cô thương không có chỗ trong căn phòng này. |
| SC19-IN08 | B04 | Vật chứng Kim méo mó: đồng hồ vàng/chìa khóa phản chiếu mặt Huyền biến dạng trong kính tủ — giàu sang nhìn cô như món đồ. |
| SC19-IN09 | B05 | Quyền lực khung: lưng cha tiền cảnh lớn đầu bàn, Huyền nhỏ cuối bàn bị khung cửa đóng khung — đối đáp không cân sức. |
| SC19-IN10 | B08 | Reaction giấu của mẹ: dưới gầm bàn tay mẹ siết góc khăn, mặt ngoài khung, quạt bà hai mờ phía trên — câu trả lời nằm dưới bàn. |
| SC19-IN11 | B08 | Supplement: quạt bà hai dừng giữa chừng, bóng nan quạt cắt ngang mặt Huyền xa — cả nhà nín thở trong một cái quạt. |
| SC19-IN12 | B10 | Vật chứng phán quyết: giấy hẹn trắng trên bàn, tay Huyền không chạm tới, bóng bàn tay cha đổ lên giấy — tương lai bị đóng dấu bằng bóng. |
| SC19-IN13 | B11 | Transition đêm/withhold: cửa phòng trọ Lưu xa cuối hẻm, vệt đèn tắt dần, bóng người báo tin rời khỏi khung — tin dữ đi trước hình. |
| SC20-IN04 | B01 | Lặng/vắng mặt: ghế trống đẩy lệch cạnh bàn, sách mở, áo đen treo bóng dài trên vách — người vừa rời khung vĩnh viễn. |
| SC20-IN05 | B03 | Vật chứng đến muộn: thư chưa bóc tiền cảnh nét, cửa khép hậu cảnh vệt sáng mỏng đang tắt — chậm một đêm kể bằng độ nét. |
| SC20-IN06 | B04 | Sáng hôm sau không lãng mạn hóa: đèn dầu cạn còn khói mảnh, chén trà nguội, phòng trống nắng xám — hậu quả trơ trụi. |
