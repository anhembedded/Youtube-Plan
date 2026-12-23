# BEATS SC30–33 — Làm Đĩ AMN-16 (Tân/quà/thư/đối đầu/xuống bếp)

- Assets: `assets/` cùng thư mục. Inset gen mới `SC30-IN01…SC33-IN04.webp` (20 tấm, 2048×1152, 16:9 toàn khung, sạch chữ/UI/band). Crop panel thật `PG30-CR# / PG31A-CR# / PG32A-CR# / PG32B-CR# / PG33-CR#` cắt từ master canonical `full-redo/images/PG30, PG31A, PG32A, PG32B, PG33.webp` theo `CROP-COORDINATES-REAL.md`, giữ tỉ lệ panel gốc, **không pad/nén/bóp**; crop dọc/hẹp khi dựng đặt zoom-fill hoặc nền mờ tùy bước timeline.
- **Loại crop PG31B toàn trang**: master vẽ Huyền áo gấm đỏ vàng khóc xé thư/gấp thư bỏ túi/giày nữ trên gạch hoa — sai vai (script: Kim giật/xé/gấp thư T137–T138), mặt khóc trực diện, gấm cưới. Không dùng panel nào của PG31B; phần Kim đọc thư do inset SC31-IN05/06/07 gánh. PG33-G4 (cửa hẹp) cũng loại, thay bằng SC33-IN02 16:9.
- Hai crop chỉnh tay tránh panel inset chồng: `PG31A-CR1` cắt phần trên của G1 `[1.12, 2.00, 55.71, 65.50]` (tránh G4 chồng góc dưới); `PG32A-CR1` sub-crop `[34, 0, 100, 56.42]` (gương + thư + bóng Kim, tránh G2 chồng góc dưới-trái). PG33 crop trim khung tối quanh trang.
- **Refer bắt buộc mỗi lượt gen** (đính ảnh thật, không gen chay chữ): master canonical của trang + anchor nhân vật trong khung + style master trang. Ký hiệu trong bảng: `01` = `hanoi-1930s-character-anchors/01-huyen-anchor.png`, `07` = `07-kim-anchor.webp`, `08` = `08-tan-anchor.webp`, `11` = `11-kim-huyen-wedding-anchor.png`. Anchor 11 có Kim đeo kính và Huyền gấm cưới — mọi prompt đều ghi override: **Kim không kính, không gấm cưới**.
- Khóa đã áp cho inset: Huyền thanh tú đúng tuổi ~25, tóc đen dài qua vai (xõa sóng SC30–32, đuôi ngựa thấp dài SC33, không búi/ngắn), chỉ Huyền đẹp, nữ phụ/người hầu bình thường; tiếp khách/ra phố áo dài phu nhân trơn đỏ rượu (SC30, flashback SC31), ở nhà/xuống bếp **áo cánh ngắn tới hông + quần rõ** (SC32 áo cánh mận, SC33 áo cánh nâu); Kim vest sọc sẫm, râu mỏng, không kính; Tân chỉ lộ tay vét trắng + nhẫn kim cương, không lộ mặt (withhold, mặt bình thường không thành hero); sơn dầu lãng mạn da mịn sáng hổ phách–teal; thư/phong bì/giấy **trống hoàn toàn**, không giả chữ đọc được; không pose album/catalog, không literal câu thoại, không mặt khóc trực diện.
- Nhịp: pace **3,05 từ/s** + nghỉ ghi trong script. SC30: 124 từ ≈ 40,7s + nghỉ 1,35 ≈ **42s**. SC31: 248 từ ≈ 81,3s + nghỉ 3,1 ≈ **84s**. SC32: 267 từ ≈ 87,5s + nghỉ 4,3 ≈ **92s** (riêng T142.1 128 từ ≈ 42s). SC33: 129 từ ≈ 42,3s + nghỉ 1,3 ≈ **44s**. Tổng nhóm **768 từ ≈ 262s (~4:22)**, **43 beat** (39 hình riêng + 4 zoom-sub-beat trên cùng file), **20 inset + 19 crop**. Beat thường 3–7s; ngoại lệ duy nhất là hold T142.1 (xem SC32).

## Tổng quan

| Cảnh | Crop dùng | Inset mới | Beat | Lời | Ước lượng |
|---|---:|---:|---:|---|---:|
| SC30 Say men tự do | 3 | 4 | 7 | T132–T134 | ~42s |
| SC31 Dấu hiệu bị phát hiện | 5 | 7 | 14 (gồm 2 zoom-sub) | T135–T138 | ~84s |
| SC32 Kim bắt gặp | 7 | 5 | 14 (gồm 2 zoom-sub/hold) | T139–T144 | ~92s |
| SC33 Giáng xuống con sen | 4 | 4 | 8 | T145–T146 | ~44s |
| **Tổng** | **19** | **20** | **43** | T132–T146 | **~262s** |

## SC30 — Say men tự do (~42s, 7 beat)

Mute test: quà chưa dám chạm → một mình giữa sàn nhảy đầy mắt đàn ông → mặt gương bị vệt đèn cắt, tay siết mép bàn → dòng chữ bị gạch → vệt đèn pha qua cổng. Tắt tiếng vẫn thấy hào nhoáng biến thành tự vấn rồi tai họa tới cửa.

| # | File | Giây | Cue | Job điện ảnh (không minh họa lời) | Refer đã đính |
|---|---|---:|---|---|---|
| 1 | SC30-IN01.webp | 6 | T132 đầu | **Withhold/vật chứng đổi nghĩa**: chỉ hai bàn tay sau rèm ren mờ — tay Tân vét trắng nhẫn kim cương dâng hộp vòng ngọc, tay Huyền lơ lửng chưa chạm. Quà là cái bẫy chưa đóng, không catalogue nữ trang, không mặt người tình. | PG30 + 01 + 08 |
| 2 | PG30-CR1.webp | 7 (pan) | T132 giữa | Crop master: Huyền bên hộp trang sức, bóng hai người đàn ông đội mũ ngoài cửa sổ — ánh mắt đàn ông chỉ là bóng. | — (crop PG30 G1) |
| 3 | SC30-IN02.webp | 6 | T132 cuối | **Counterpoint**: Huyền áo dài đỏ rượu trơn, tóc dài xõa, đứng một mình trong vệt sáng sàn nhảy, đầu đàn ông mờ quay theo ở rìa khung; cô nhìn về cửa teal xa, bóng dài cô độc trên sàn. Được khao khát mà vẫn một mình. | PG30 + 01 |
| 4 | PG30-CR2.webp | 4 | T133 đầu | Crop master: mặt trong gương tháo vòng ngọc. | — (crop PG30 G2) |
| 5 | SC30-IN03.webp | 4 | T133 cuối | **Withhold/reaction giấu**: qua vai, gương chỉ còn nửa mặt, nửa kia bị vệt đèn xóa; mắt khô nhìn xuyên qua chính mình, vòng ngọc còn trên cổ tay tiền cảnh, tay kia siết mép bàn. Không khóc, không thì thầm kịch. | PG30 + 01 |
| 6 | PG30-CR3.webp | 7 | T134 đầu–giữa | Crop master: ngòi bút gạch mạnh lề vở, giấy rách, vòng ngọc đặt cạnh. | — (crop PG30 G3) |
| 7 | SC30-IN04.webp | 7,5 | T134 cuối | **Withhold/transition bằng sáng**: vệt đèn pha chém qua song cổng đóng lên sân ướt và hoa sứ rơi; không xe, không mặt Kim, chỉ mép tà áo đỏ + đuôi tóc dài ở rìa phải lùi khỏi cổng. Tai họa kể bằng ánh sáng. | PG30 + 01 |

## SC31 — Dấu hiệu bị phát hiện (~84s, 14 beat)

Mute test: bàn tiệc dài trống, chồng nhỏ ở đầu xa → lưng người cười ở quán cà phê, Kim lặng sau → vết son trên tách, tay khựng trước khăn tay → ngón tay chỉ phong bì trống, người hầu cúi đầu → thư trình tay, mặt sau tờ giấy trắng che nửa mặt Kim → gấp tư bỏ túi → giày nện gạch hoa, bóng đi trước. Nghi ngờ tích tụ thành cơ chế canh thư rồi bằng chứng tới tay chồng, nội dung thư và mặt Tân luôn bị giấu.

| # | File | Giây | Cue | Job điện ảnh | Refer đã đính |
|---|---|---:|---|---|---|
| 1 | SC31-IN01.webp | 8 (pan) | T135 đầu | **Supplement/quyền lực–cô độc**: tiền cảnh mờ ly chưa rửa, ghế đổ, hoa héo; Kim vest sọc nhỏ ở đầu xa bàn dài gõ nhịp nhìn ghế trống đối diện, gia nhân cúi đầu chờ ở cửa xa. Khoảng bàn trống là nhân vật. | PG31A + 11 + 07 |
| 2 | PG31A-CR1.webp | 6 | T135 giữa | Crop master (phần trên G1): Kim một mình bên ly rượu, dấu vết tiệc. | — (crop PG31A G1*) |
| 3 | PG31A-CR1.webp (zoom-sub) | 6 | T135 cuối | Zoom chậm vào tay gõ bàn/ly rượu trên cùng crop — nhịp gõ thành đồng hồ đếm tai tiếng, không cần hình mới. | — (zoom cùng file) |
| 4 | SC31-IN02.webp | 8 | T135.1 đầu | **Counterpoint flashback**: lưng ba người đàn ông bình thường ngửa đầu cười mờ tiền cảnh; Kim nét, nhỏ, tách hẳn phía sau, tách cà phê nguyên, hàm siết, không kính. Tin đồn đến trước bằng chứng; không Huyền trong khung. | PG31A + 11 + 07 |
| 5 | PG31A-CR3.webp | 7 | T135.1 giữa | Crop master: Huyền về muộn qua cửa đêm, son đậm, tay vịn cửa. | — (crop PG31A G3) |
| 6 | SC31-IN03.webp | 7 | T135.1 cuối | **Withhold/vật chứng**: cận tách trà vết son đỏ + khăn ren + lọ nước hoa không nhãn; tay Kim vest sọc khựng giữa không trung chưa chạm khăn; hậu cảnh mờ tà áo đỏ + tóc dài Huyền qua cửa teal đã đi. Không mặt ai, mùi kể bằng vật. | PG31A + 01 + 07 |
| 7 | PG31A-CR4.webp | 6 | T135.2 đầu | Crop master: Kim ngẩng nhìn cằm/môi son Huyền cắt khung — reaction bị cắt nửa, quyền lực đảo chiều trong một ánh nhìn. | — (crop PG31A G4) |
| 8 | SC31-IN04.webp | 6 | T135.2 giữa | **Supplement/quyền lực**: Kim cắt khung chỉ tay xuống phong bì trống trên khay; người hầu nữ già mặt bình thường cúi đầu hai tay nâng khay, sợ. Phong bì trống giữa ngón tay chủ và đầu người ở. | PG31A + 11 |
| 9 | PG31A-CR2.webp | 4 | T135.2 cuối | Crop master: gia nhân quay lưng bên cửa đóng — cơ chế canh thư đã đặt, transition sang sáng hôm sau. | — (crop PG31A G2) |
| 10 | PG31A-CR5.webp | 6 | T136 | Crop master: người hầu trình phong bì, Kim đưa tay nhận. | — (crop PG31A G5) |
| 11 | PG31A-CR5.webp (zoom-sub) | 3 | T136 cuối–T137 đầu | Zoom vào hai bàn tay và phong bì trắng trên cùng crop — vật chứng đổi chủ. | — (zoom cùng file) |
| 12 | SC31-IN05.webp | 6 | T137 | **Turn/withhold nội dung thư**: mặt sau tờ thư trắng che nửa dưới mặt Kim như mặt nạ, chỉ mắt trên mép giấy + hàm siết; tay kia vò phong bì rách. Không chữ, không quát, không kính. | PG31A + 11 + 07 |
| 13 | SC31-IN06.webp | 5 | T138 đầu | **Vật chứng đổi nghĩa**: cận tay Kim gấp thư trắng làm tư, miết nếp, nhẫn cưới, đưa về túi ngực vest sọc — bằng chứng thành vũ khí mang trên người. (Bản đầu có kính đặt trên bàn: REVISE, đã gen lại sạch kính.) | PG31A + 07 |
| 14 | SC31-IN07.webp | 6 | T138 cuối | **Transition bằng chuyển động/bóng**: máy thấp ngang sàn, giày đen Kim sải trên gạch hoa, tay nắm chặt rìa khung, bóng dài đổ trước về cửa sáng. Giận kể bằng bước chân, không mặt. | PG31A + 07 |

## SC32 — Kim bắt gặp (~92s, 14 beat)

Mute test: thư rơi trên bàn trang điểm, vợ chỉ còn trong gương, chồng là bóng ở mép gương → ghế trống nét giữa khung, hai vợ chồng nhỏ hai rìa quay lưng nhau → hold dài hai người đóng băng, vệt sáng chia sàn → tay Huyền siết lưng ghế, chân Kim bỏ đi mờ hậu cảnh → lưng áo cánh mận đi từ phòng hổ phách vào cửa bếp teal tối, ghế trống và thư ở lại trong sáng ấm.

**Hold T142.1 (~42s lời)**: theo comic direction — giữ nguyên hai người + ghế trống, máy đẩy rất chậm, **không** minh họa mưa ướt literal, không người thứ ba, không cắt vụn minh họa. Vì vậy 4 sub-beat hold dưới đây dài ~10s/sub-beat (pan/push-in trên cùng bố cục phòng), là ngoại lệ có chủ ý so nhịp 3–6s; muốn cứng 3–6s tuyệt đối thì phải chấp nhận cắt thêm hình, trái direction hiện tại.

| # | File | Giây | Cue | Job điện ảnh | Refer đã đính |
|---|---|---:|---|---|---|
| 1 | SC32-IN01.webp | 5 | T139 đầu | **Power/withhold**: thư trắng vừa rơi nét tiền cảnh cạnh lược rơi; Huyền chỉ hiện trong gương, mắt khô nhìn thư; Kim chỉ là bóng mờ ở mép gương. Vật chứng đứng giữa vợ trong gương và chồng ngoài gương. | PG32A + 01 + 11 |
| 2 | PG32A-CR1.webp | 6 | T139 cuối–T140 | Crop master (sub-crop gương): Huyền chải tóc, Kim đứng sau trong gương, thư gấp trên bàn. | — (crop PG32A G1*) |
| 3 | SC32-IN02.webp | 4 | T141 | **Counterpoint/khoảng cách**: ghế trống nét giữa khung, thư trắng trên mặt ghế; Huyền áo cánh mận + quần nhỏ bên cửa sổ, Kim vest nhỏ phía đối diện, cả hai quay đi. Ghế từng đặt vợ cạnh khách nay chia hai vợ chồng. (Bản đầu áo dài mận tới sàn: REVISE, đã gen lại áo cánh + quần.) | PG32A + 01 + 11 |
| 4 | PG32A-CR2.webp | 5 | T141 cuối–T142 đầu | Crop master: hai người đối diện qua ghế trống. | — (crop PG32A G2) |
| 5 | PG32A-CR3.webp | 6 | T142 + lặng 1,2s | Crop master: cận profile Huyền mắt không chớp, vai Kim mờ tiền cảnh. | — (crop PG32A G3) |
| 6 | PG32A-CR4.webp | 10 (hold/pan) | T142.1 phần 1 | Hold: toàn cảnh hai người xa nhau, ghế trống giữa, thư trên bàn tiền cảnh; pan rất chậm. | — (crop PG32A G4) |
| 7 | SC32-IN03.webp | 10 (hold/push-in) | T142.1 phần 2 | **Withhold/hold**: Huyền áo cánh mận + quần bất động bên cửa sổ, Kim bất động bên bàn trang điểm cúi đầu, ghế trống + thư bắt vệt sáng lạnh, vệt sáng chia đôi sàn giữa hai người. Không mưa, không người thứ ba. (Đã gen lại áo cánh + quần như IN02.) | PG32A + 01 + 11 |
| 8 | PG32A-CR3.webp (zoom-sub) | 10 (hold) | T142.1 phần 3 | Zoom cực chậm trên profile Huyền cùng crop beat 5 — cảm xúc đóng băng trong lúc lời giảng dài, hình không giảng theo. | — (zoom cùng file) |
| 9 | SC32-IN02.webp (zoom-sub) | 10 (hold) | T142.1 phần 4 | Push-in vào ghế trống + thư trắng trên ghế cùng file beat 3, hai vợ chồng mờ hai rìa — kết hold bằng vật chứng, không bằng mặt khóc. | — (zoom cùng file) |
| 10 | PG32B-CR1.webp | 6 | T143 | Crop master: Kim quay lưng chỉ tay về cửa bếp tối, Huyền nhỏ cạnh cửa, ghế trống giữa. | — (crop PG32B G1) |
| 11 | SC32-IN04.webp | 5 | T144 đầu | **Reaction giấu**: cận tay Huyền siết lưng ghế trống đến trắng khớp, tay áo cánh mận + tóc dài rơi vào khung, mặt ngoài khung; hậu cảnh mờ chân Kim vest bỏ đi. Đau ở bàn tay, không ở mặt khóc. | PG32B + 01 + 07 |
| 12 | PG32B-CR2.webp | 5 | T144 giữa | Crop master dọc: profile Huyền cười đau, mắt ướt nhưng không khóc thành tiếng. | — (crop PG32B G2) |
| 13 | SC32-IN05.webp | 6 | T144 cuối | **Transition bằng màu**: sau lưng Huyền áo cánh mận + quần, tóc dài xõa, đi thẳng về cửa bếp teal tối; tiền cảnh hổ phách bỏ lại ghế trống + thư trên bàn. Cô bước qua biên giới hai màu phòng. | PG32B + 01 |
| 14 | PG32B-CR3.webp | 4 (hold) | T144 giữ cuối | Crop master dọc: thư gấp tư trên bàn tiền cảnh, hai người đã tách hai phía mờ hậu cảnh. | — (crop PG32B G3) |

## SC33 — Giáng xuống con sen (~44s, 8 beat)

Mute test: ly tiệc chưa rửa + áo đỏ vắt ghế mờ tiền cảnh, người quét bếp nhỏ phía sau → tay cầm chổi → bóng cặp khiêu vũ sau cửa đóng, cô ngồi trong tối → áo cũ treo, người mờ sau → khay rượu đi qua không nhìn vào → cổng đóng → vệt sáng tiệc dừng ngay trước chân trần và chổi. Mọi cửa đều khép mà không cần một mặt khóc.

| # | File | Giây | Cue | Job điện ảnh | Refer đã đính |
|---|---|---:|---|---|---|
| 1 | SC33-IN01.webp | 5 | T145 đầu | **Counterpoint hai đời một khung**: tiền cảnh ấm mờ khay ly rượu chưa rửa + áo dài đỏ cũ vắt lưng ghế; hậu cảnh teal Huyền áo cánh nâu + quần, đuôi ngựa dài, quét bếp nhỏ xa, khe sáng dưới cửa đóng. Khoảng cách tiền–hậu cảnh là sự giáng cấp. | PG33 + 01 |
| 2 | PG33-CR1.webp | 6 | T145 | Crop master: Huyền áo nâu quét bếp, hơi bếp, sáng cửa sổ lưới. | — (crop PG33 G1) |
| 3 | PG33-CR3.webp | 5 | T145 giữa | Crop master: cận hai tay cầm chổi trên đá — lao động kể ở bàn tay. | — (crop PG33 G3) |
| 4 | SC33-IN02.webp | 6 | T145 cuối | **Withhold**: cửa phòng khách đóng kín, chỉ bóng mờ các cặp khiêu vũ lướt sau ô kính sáng và khe sáng chân cửa; Huyền áo cánh nâu ngồi thấp trong tối bếp, đuôi ngựa dài, chổi dựng cạnh, mặt trong bóng. Tiệc tồn tại bằng bóng, cửa không mở. | PG33 + 01 |
| 5 | PG33-CR2.webp | 5 | T146 đầu | Crop master: áo treo tiền cảnh nét, Huyền mờ hậu cảnh — đời cũ treo trước mặt, người bị đẩy ra sau. | — (crop PG33 G2) |
| 6 | SC33-IN03.webp | 6 | T146 | **Supplement/bị xóa khỏi nhà**: người hầu già mặt bình thường quay lưng bưng khay ly rượu đầy đi thẳng qua cửa bếp, mắt nhìn thẳng không nhìn vào; Huyền áo cánh nâu dừng chổi trong bóng bếp nhìn khay đi qua, không cười, không giao mắt. (Bản đầu người hầu trẻ xinh ngang Huyền + hai người nhìn nhau: REVISE, đã gen lại.) | PG33 + 01 |
| 7 | PG33-CR5.webp | 5 | T146 | Crop master: cổng sắt, nhà sáng đèn, bóng người nhỏ — đường về nhà mẹ đẻ khép. | — (crop PG33 G5) |
| 8 | SC33-IN04.webp | 5 (hold) | T146 cuối | **Withhold/hold**: Huyền ngồi sàn xó bếp ôm bát cơm nguội không ăn, áo cánh nâu + quần, tóc dài xõa qua vai, mắt khô nhìn khoảng không; vệt sáng tiệc từ cửa đóng vươn qua đá và dừng ngay trước chân trần + chổi nằm chéo. Không ly vỡ literal, không khóc. | PG33 + 01 |

## Tự review độc lập (ý đồ điện ảnh + refer nhân vật)

Đã soi từng inset ở kích thước đầy đủ theo 4 tiêu chí: (1) tắt tiếng kể được, không minh họa literal câu thoại; (2) job supplement/counterpoint/withhold rõ, vật chứng đổi nghĩa (quà/vòng/thư/ghế/chổi), reaction giấu, bóng/gương/tiền cảnh mờ, quyền lực/khoảng cách; (3) đúng refer trong khung — mặt/tóc dài/trang phục ngữ cảnh, Kim không kính, Tân không lộ mặt, chỉ Huyền đẹp; (4) sạch chữ/UI/band, thư trống, không pose album/catalog, không mặt khóc trực diện.

- **PASS 20/20 sau gen lại.** 4 lượt REVISE đã gen lại kèm refer tới PASS: `SC31-IN06` (kính đặt trên bàn → sạch kính), `SC32-IN02` + `SC32-IN03` (áo dài mận tới sàn → áo cánh ngắn + quần rõ), `SC33-IN03` (người hầu trẻ xinh + giao mắt + Huyền hơi cười → người hầu già bình thường quay lưng đi thẳng, Huyền không cười trong bóng).
- Không inset nào tóc ngắn/búi, không gấm cưới mặc trên người, không chữ đọc được (thư/phong bì trắng trống; báo/lọ trong SC31-IN03/IN05 chỉ vệt in mờ không đọc thành chữ), tay đủ ngón ở các cận tay (SC30-IN01/03, SC31-IN03/04/06, SC32-IN04).
- Tân chỉ xuất hiện đúng một lần và chỉ là tay vét trắng + nhẫn kim cương (SC30-IN01) — vắng mặt mà quà ở lại, đúng direction SC30; flashback SC31 không lộ Tân.

## Minor còn lại (không chặn dựng, owner quyết giữ/bỏ)

1. **Crop master lệch khóa inset** (giữ nguyên canonical, không sửa): PG30 Huyền tóc búi + áo đỏ; PG31A Kim trẻ tóc rối áo tối không vest/không râu (CR1/CR4/CR5), Huyền CR3 áo đỏ đậm vân như gấm + tóc búi; PG32A/B Huyền áo dài mận dài trong khi inset SC32 là áo cánh mận + quần theo khóa ở nhà — continuity trang phục nhảy giữa crop và inset, nhưng màu mận nối nhau; PG32 Kim không râu rõ như inset; PG33 Huyền tóc búi + áo nâu dài, CR3 tay đỏ phồng hơi mạnh, CR5 bóng người ở phía trong cổng (dùng ngắn, đọc như nhìn/tưởng tượng từ ngoài cổng đóng).
2. Người hầu không nhất quán một người: crop PG31A là gia nhân nam (CR2/CR5), inset SC31-IN04 là người hầu nữ già, SC33-IN03 người hầu già khác — đọc như nhà nhiều gia nhân; nếu owner muốn một người hầu duy nhất xuyên cảnh thì cần gen lại inset theo một anchor người hầu cố định.
3. `SC30-IN03` vòng ngọc còn đeo trên cổ tay tiền cảnh, chưa tháo dở như ý đồ gốc; vẫn kể được nhờ nửa mặt gương + tay siết bàn, và beat trước PG30-CR2 đã có động tác tháo vòng.
4. `SC33-IN01` áo đỏ cũ vắt ghế có vân nhẹ kiểu gấm — là vật chứng áo đời trước, không mặc trên người; nếu owner muốn trơn tuyệt đối thì đây là tấm cần gen lại.
5. `PG30-CR3` lề vở có vệt chữ viết tay mờ kiểu texture bản thảo + vệt gạch mạnh; không đọc thành câu, đúng ý đồ gạch bỏ, nhưng không trống như thư ở inset.
6. Crop giữ tỉ lệ gốc nên nhiều tấm dọc/hẹp (PG32B-CR2 466×1152, PG32B-CR3 545×1152, PG30-CR1 gần vuông 1099×1109) — cách lấp khung 16:9 (zoom-fill/nền mờ) để bước timeline quyết, không pad/nén ở bước này.
7. Hold T142.1: 4 sub-beat ~10s theo direction giữ nguyên bố cục, không cắt minh họa. Đây là chỗ duy nhất vượt nhịp 3–6s; đổi lại không có hình mưa literal/người thứ ba phá cảnh đối đầu.
