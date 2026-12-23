# BEATS SC26–29 — Làm Đĩ AMN-16 (Kim dùng vợ tiếp Tân)

## Cách tính & nguyên tắc

- Thời lượng lời ước pace **3,05 từ/s** + nghỉ ghi trong script: SC26 T114–T116 179 từ ≈ **60,4s**; SC27 T117–T121 288 từ ≈ **97,1s**; SC28 T122–T128 235 từ ≈ **80,6s**; SC29 T129–T131 116 từ ≈ **39,8s**. Tổng **≈277,9s (4:38)**.
- Nhịp hình 3–6s/beat → cần ~46–93 beat, chốt **55 beat** (trung bình ~5,1s). Nguồn hình: **20 inset gen mới** (SC26×4, SC27×6, SC28×6, SC29×4) + **10 crop panel master dùng được** (PG26×3, PG27×4, PG28×3) = 30 frame; beat ghi `a/b` là **sub-beat pan/zoom đổi khung trên cùng file** (không đứng hình chết, không pad/nén/bóp). Crop giữ tỉ lệ panel gốc theo `CROP-COORDINATES-REAL.md`; khi dựng đặt zoom-fill/nền mờ tùy timeline.
- **PG29 crop = 0 dùng được**: cả 3 panel Kim đeo kính (trái khóa không kính), Huyền búi tóc (trái khóa xõa dài qua vai), thêm breakout đầu nhân vật (độ tin cậy thấp trong CROP-COORDINATES-REAL). SC29 thay toàn bộ bằng 4 inset. Prompt SC29 ghi rõ không copy kính/búi từ master.
- Ý đồ điện ảnh, không minh họa lời: mỗi inset có job supplement/counterpoint/withhold, vật chứng đổi nghĩa (ghế, ly, tách cà phê, rèm), reaction giấu cảm xúc, bóng/gương/tiền cảnh mờ, quyền lực/khoảng cách (Kim đẩy vợ ra làm mồi, Tân tính toán). Test tắt tiếng: ghế bị kéo sát + chồng quay lưng + hai người đàn ông nâng ly qua đầu người vợ (SC27); tách cà phê nguội + rèm ren khép + về nhà muộn tay chạm môi (SC28); chồng flex giữa phòng, vợ ở mép cửa, hai bà vợ liếc nhau (SC29).
- Refer bắt buộc đính thật mỗi lượt gen (không gen chay chữ): master canonical `full-redo/images/PGxx.webp` + anchor nhân vật trong khung (`11-kim-huyen-wedding-anchor.png` Kim/Huyền, `08-tan-anchor.webp` Tân, `01-huyen-anchor.png` Huyền) + style refer `PG19A.webp`. Cột Refer ghi từng inset. SC27-IN05 bản sửa còn đính thêm bản v1 để edit.
- Khóa đã áp: Huyền tóc đen xõa dài qua vai tới giữa lưng mọi inset, mặt thanh tú đúng tuổi ~25, chỉ Huyền đẹp (hai bà vợ SC29 bình thường); Kim đúng mặt anchor cưới, **không kính**, răng vàng, vét tối tham tá; Tân vét trắng nhẫn kim cương, mặt trung niên bình thường không tài tử; Huyền tiếp khách áo dài phu nhân ôm eo đỏ rượu trơn, **không gấm cưới**; sơn dầu lãng mạn da mịn sáng hổ phách–teal, toàn khung 16:9 2048×1152, sạch chữ/UI/band; gợi cảm chỉ ánh mắt/khoảng cách/rèm, an toàn YouTube, không phô bày, không pose album/catalog, không literal câu thoại.
- Tự review độc lập từng inset (ý đồ điện ảnh + tắt tiếng kể được + đúng refer mặt/tóc/trang phục): **20/20 PASS** ở bản cuối. SC27-IN05 v1 REVISE (phản chiếu Huyền cười ấm gaze gần máy, Kim già) → đã gen lại bằng edit đính refer, bản cuối PASS, v1 đã xóa.

## Tổng quan

| Cảnh | Crop | Inset | Frame | Beat (gồm sub-beat) | Lời | Ước tính |
|---|---:|---:|---:|---:|---|---:|
| SC26 Tân xuất hiện | 3 | 4 | 7 | 12 | T114–T116 | ~60,4s |
| SC27 Chồng đưa vợ ra giao thiệp | 4 | 6 | 10 | 19 | T117–T121 | ~97,1s |
| SC28 Vụng trộm bắt đầu | 3 | 6 | 9 | 16 | T122–T128 | ~80,6s |
| SC29 Kim khen vợ tân thời | 0 | 4 | 4 | 8 | T129–T131 | ~39,8s |
| **Tổng** | **10** | **20** | **30** | **55** | T114–T131 | **~277,9s** |

## SC26 — Tân xuất hiện (~60,4s, 12 beat)

| # | File | Giây | Hình / chuyển khung | Job điện ảnh | Refer đã đính |
|---|---|---:|---|---|---|
| 1 | PG26-CR1.webp | 5,0 | crop G1: Kim kéo ghế, Tân đứng, Huyền xa cầm ly | establish quyền lực | master PG26 (crop) |
| 2 | SC26-IN01.webp | 5,0 | a: lưng ghế mây tiền cảnh quá khổ, Kim cúi kéo, Tân đứng yên nhẫn kim cương, Huyền nhỏ hậu cảnh | supplement/quyền lực: ghế dâng trước khi khách ngồi | PG26 + 11 + 08 + 01 + PG19A |
| 3 | SC26-IN01.webp | 5,0 | b: zoom tay Kim trên ghế → tay Tân buông thõng không vội | counterpoint vội/vững | nt |
| 4 | PG26-CR2.webp | 5,0 | crop G2: Kim rót rượu, Tân ngồi nhìn đi | supplement phục vụ | master PG26 (crop) |
| 5 | SC26-IN02.webp | 5,0 | a: cận bàn, tay Kim rót tràn ly, tay Tân nhẫn kim cương đặt tĩnh không với lấy | counterpoint vật chứng: ai cần ai | PG26 + 11 + 08 + PG19A |
| 6 | SC26-IN02.webp | 5,0 | b: pan sang ly thứ ba vết son, rượu đứng yên, bóng đỏ mờ sau | withhold: Huyền có mặt mà vắng | nt |
| 7 | PG26-CR3.webp | 5,0 | crop G3: Huyền cầm ly, vai Tân mờ tiền cảnh | reaction | master PG26 (crop) |
| 8 | SC26-IN03.webp | 5,0 | a: profile Huyền tóc dài sau vai trắng mờ quá khổ của Tân, không cười xã giao | reaction giấu: ánh mắt là áp lực | PG26 + 01 + 08 + PG19A |
| 9 | SC26-IN03.webp | 5,0 | b: zoom mắt hạ + tay siết chân ly | supplement cảm giác bị nhìn | nt |
| 10 | SC26-IN04.webp | 5,0 | a: sau lưng Huyền tóc dài, bóng tường: Kim cúi, Tân thẳng, bóng Huyền mép tường | counterpoint bằng bóng: tam giác tiền–vợ–khách | PG26 + 11 + 01 + 08 + PG19A |
| 11 | SC26-IN04.webp | 5,4 | b: pan bóng Kim cúi → bóng Tân quay về phía bóng Huyền | supplement: Tân không nhìn người nịnh mình | nt |
| 12 | PG26-CR1.webp | 5,0 | b: zoom Huyền xa sau lưng hai người đàn ông, hold chuyển sang rèm SC27 | transition khoảng cách | master PG26 (crop) |

## SC27 — Chồng đưa vợ ra giao thiệp (~97,1s, 19 beat)

| # | File | Giây | Hình / chuyển khung | Job điện ảnh | Refer đã đính |
|---|---|---:|---|---|---|
| 1 | PG27-CR1.webp | 5,1 | crop G1: sau rèm, Kim chỉ tay giao việc, Huyền nhìn qua khe | establish sau rèm | master PG27 (crop) |
| 2 | PG27-CR1.webp | 5,1 | b: zoom mặt Huyền nghe, ly cầm chặt | reaction giấu | nt |
| 3 | SC27-IN05.webp | 5,1 | a: gương salon, sau lưng Huyền tóc dài; phản chiếu Huyền môi khép mắt lạnh liếc ngang, Kim cười răng vàng về Tân, Tân nhìn Huyền | counterpoint gương: ba ý đồ trong một khung | PG27 + 11 + 01 + 08 + PG19A (+v1 khi sửa) |
| 4 | SC27-IN05.webp | 5,1 | b: zoom mắt phản chiếu Huyền | withhold: cô hiểu hết, không nói | nt |
| 5 | PG27-CR2.webp | 5,1 | crop G2: Kim đặt ghế Huyền sát Tân | evidence: chồng tự tay đặt vợ | master PG27 (crop) |
| 6 | SC27-IN01.webp | 5,1 | a: thấp sàn gạch hoa, chân ghế rít vệt sáng, giày Kim đẩy ghế | vật chứng đổi nghĩa: ghế như quân cờ | PG27 + 11 + 01 + 08 + PG19A |
| 7 | SC27-IN01.webp | 5,1 | b: pan gót Huyền nửa bước lùi → giày Tân đứng yên chờ | counterpoint kháng cự/chờ đợi | nt |
| 8 | PG27-CR4.webp | 5,1 | crop G4: tà áo đỏ chạm ống quần trắng, tay nhẫn trên đùi | evidence khoảng sát | master PG27 (crop) |
| 9 | SC27-IN04.webp | 5,1 | a: cận bàn, tay Kim đồng hồ vàng đặt ly xuống như đặt lễ | supplement quyền lực: chồng phục vụ cả vợ lẫn khách | PG27 + 11 + 01 + 08 + PG19A |
| 10 | SC27-IN04.webp | 5,1 | b: tay Huyền rút về ôm khăn trong lòng, tay Tân nhẫn chờ cạnh ly | counterpoint: tay vợ nói không | nt |
| 11 | SC27-IN06.webp | 5,1 | a: vĩ cầm mờ tiền cảnh, Huyền–Tân ngồi sát nhìn sàn nhảy, không nhìn nhau | supplement: thân mật do người khác sắp đặt, diễn giữa tiệc | PG27 + 01 + 08 + PG19A |
| 12 | SC27-IN06.webp | 5,1 | b: zoom tay Tân trên lưng ghế Huyền, không chạm người | withhold khoảng cách | nt |
| 13 | SC27-IN02.webp | 5,1 | a: bình hoa chia khung, Kim quay lưng bỏ đi cười răng vàng, Huyền cúi bên Tân | counterpoint: chồng rời khung hài lòng | PG27 + 11 + 01 + 08 + PG19A |
| 14 | SC27-IN02.webp | 5,1 | b: zoom Huyền nhìn ly chưa uống, Tân nhìn profile cô tính toán | supplement: người ở lại mới là người tính | nt |
| 15 | PG27-CR3.webp | 5,1 | crop G3: Tân nâng ly, Kim đứng xa hài lòng sau rèm | hold: cảm ơn như với người phục vụ | master PG27 (crop) |
| 16 | SC27-IN03.webp | 5,1 | a: Tân nâng ly cảm ơn qua đầu Huyền, tay Huyền nắm tay ghế như sắp đứng dậy | withhold: hai người đàn ông cụng ly trên đầu người vợ | PG27 + 01 + 08 + 11 + PG19A |
| 17 | SC27-IN03.webp | 5,1 | b: zoom mặt Huyền quay đi, không cười | reaction giấu | nt |
| 18 | PG27-CR3.webp | 5,1 | b: pan Kim nhỏ xa → cặp ngồi sát tiền cảnh | counterpoint: tưởng cầm quân, hóa người kéo ghế | master PG27 (crop) |
| 19 | PG27-CR2.webp | 5,3 | b: zoom ghế giữa ba người, hold nối bàn cà phê SC28 | transition vật: ghế → bàn cà phê | master PG27 (crop) |

## SC28 — Vụng trộm bắt đầu (~80,6s, 16 beat)

| # | File | Giây | Hình / chuyển khung | Job điện ảnh | Refer đã đính |
|---|---|---:|---|---|---|
| 1 | SC28-IN01.webp | 5,0 | a: bàn đá cà phê sau rèm ren, phố/ray tàu mờ ngoài cửa, tay nhẫn Tân chờ, Huyền tóc dài áo đỏ ngồi xuống | transition thời gian: ít tuần sau, hẹn riêng thành nếp | PG28 + 01 + 08 + PG19A |
| 2 | SC28-IN01.webp | 5,0 | b: zoom tách bốc hơi cạnh tách nguội | vật chứng: một người chờ lâu, một người cứ quay lại | nt |
| 3 | PG28-CR1.webp | 5,0 | crop G1: hai phía bàn, tay Tân trên mu bàn tay Huyền, cô không rụt | establish gần gũi | master PG28 (crop) |
| 4 | SC28-IN02.webp | 5,0 | a: cận bàn, lòng bàn tay Tân ngửa chờ không với, tay Huyền lơ lửng cách vài cm, tách cà phê giữa | supplement: do dự đo bằng centimet | PG28 + 01 + 08 + PG19A |
| 5 | SC28-IN02.webp | 5,0 | b: zoom khoảng hở ngón tay + hơi cà phê bốc qua | withhold quyết định | nt |
| 6 | PG28-CR2.webp | 5,0 | crop G2: Huyền mỉm cười đối đáp, Tân profile | react đối đáp | master PG28 (crop) |
| 7 | SC28-IN03.webp | 5,0 | a: Huyền cười thật che miệng, mắt cong, nhìn về sáng cửa sổ | supplement: lần đầu được nhìn như đàn bà | PG28 + 01 + 08 + PG19A |
| 8 | SC28-IN03.webp | 5,0 | b: pan Tân mờ tiền cảnh nhìn cô cười kỹ một nhịp quá lâu, không cười theo | counterpoint: cô mềm lòng, hắn tính toán | nt |
| 9 | SC28-IN04.webp | 5,0 | a: Huyền thật nghiêm profile, phản chiếu kính cửa sổ mỉm cười, phố chiều sau kính | counterpoint gương/kính: hai phiên bản của cô | PG28 + 01 + 08 + PG19A |
| 10 | SC28-IN04.webp | 5,0 | b: zoom phản chiếu Tân ghé sát sau vai phản chiếu Huyền | withhold: trong kính đã gần hơn ngoài đời | nt |
| 11 | PG28-CR3.webp | 5,0 | crop G3: cận Huyền cười tắt dần, tách còn nguyên, rèm ren sau | hold/withhold | master PG28 (crop) |
| 12 | PG28-CR3.webp | 5,0 | b: zoom mắt → tách nguội | supplement red flag tự biết | nt |
| 13 | SC28-IN05.webp | 5,0 | a: tiền cảnh bàn hai tách cà phê bỏ nguội ghế xô lệch; sau rèm ren ngược sáng hai bóng tách nhau bởi nếp rèm | withhold: chuyện sau rèm kể bằng cà phê bỏ lại, không thân thể | PG28 + 01 + 08 + PG19A |
| 14 | SC28-IN05.webp | 5,0 | b: pan bóng Huyền tóc dài → bóng Tân mờ | transition rèm khép | nt |
| 15 | SC28-IN06.webp | 5,0 | a: phố đêm ướt, sau lưng Huyền áo đỏ tóc dài về phía cổng đèn hổ phách, bóng dài sau lưng | transition hậu quả: về muộn hơn | PG28 + 01 + PG19A |
| 16 | SC28-IN06.webp | 5,6 | b: zoom tay chạm môi giấu nụ cười riêng, cổng tối | supplement: cười nhiều hơn, không ai thấy | nt |

## SC29 — Kim khen vợ tân thời (~39,8s, 8 beat)

| # | File | Giây | Hình / chuyển khung | Job điện ảnh | Refer đã đính |
|---|---|---:|---|---|---|
| 1 | SC29-IN01.webp | 5,0 | a: Kim tiền cảnh lớn nâng ly răng vàng không kính flex, Huyền nhỏ mép phải quay về cửa sáng teal, ly chưa uống | counterpoint tỉ lệ: chồng diễn, vợ đã ở cửa | PG29 + 11 + 01 + PG19A |
| 2 | SC29-IN01.webp | 5,0 | b: pan khách cười → Huyền tách khỏi bàn tiệc | supplement khoảng cách vợ chồng | nt |
| 3 | SC29-IN03.webp | 5,0 | a: cận Huyền tóc dài, cười xã giao tắt một góc, mắt liếc ngang cảnh giác | reaction giấu: cô đọc phòng nhanh hơn chồng | PG29 + 11 + 01 + PG19A |
| 4 | SC29-IN03.webp | 5,0 | b: pan Kim cười mờ sau lưng → hai bà vợ thì thầm | counterpoint: anh nghe vỗ tay, cô nghe tin đồn | nt |
| 5 | SC29-IN02.webp | 5,0 | a: ly Kim mờ quá khổ tiền cảnh, hai bà vợ bình thường liếc nhau sau quạt, môi mím | supplement tin đồn bằng ánh mắt, không chữ | PG29 + 11 + PG19A |
| 6 | SC29-IN02.webp | 5,0 | b: zoom môi mím + quạt che miệng | withhold: cả phòng biết trước anh | nt |
| 7 | SC29-IN04.webp | 5,0 | a: Kim đứng một mình ly còn giơ chờ tán thưởng, ghế trống cạnh khăn choàng, khách quay thành cặp thì thầm | withhold: tiếng cười tắt, người flex biết cuối | PG29 + 11 + 01 + PG19A |
| 8 | SC29-IN04.webp | 4,8 | b: pan Huyền sau lưng tóc dài rời qua cửa teal | transition màu hổ phách→teal nối SC30 | nt |

## Review độc lập & minor

- **PASS 20/20 inset bản cuối** theo ba tiêu chí: (1) job điện ảnh không minh họa literal lời, tắt tiếng kể được mạch ghế→rèm→cà phê→tin đồn; (2) đúng refer: Huyền tóc xõa dài qua vai/mặt thanh tú/áo đỏ rượu trơn mọi khung có mặt, Kim không kính răng vàng, Tân vét trắng nhẫn kim cương mặt bình thường; (3) sạch chữ/UI/band, tay đủ ngón ở cận tay (SC26-IN02, SC27-IN04, SC28-IN01/02), không phô bày.
- Đã REVISE 1 tấm: `SC27-IN05` v1 phản chiếu Huyền cười ấm gaze gần máy + Kim già hơn anchor → gen lại bằng edit đính v1 + PG27 + 11 + 01 + 08 + PG19A, bản cuối mắt lạnh liếc ngang môi khép, PASS; v1 đã xóa khỏi assets.
- Minor (không chặn dựng):
  1. Crop PG26–PG28 giữ nguyên master canonical: tóc Huyền trong master uốn sóng ngang vai, ngắn hơn tóc xõa dài của inset — lệch continuity tóc crop↔inset, owner quyết giữ crop hay gen lại master.
  2. Tân ở SC27-IN02/IN06 profile khá điển trai theo anchor 08, nhưng không vượt Huyền và vẫn đọc trung niên tính toán; Kim ở SC27-IN05 phản chiếu già hơn anchor cưới một chút, răng vàng thành hàng nhỏ.
  3. `SC28-IN02` nhẫn kim cương nằm trong lòng bàn tay ngửa của Tân đọc hơi như lời mời/tặng nhẫn sớm hơn kịch bản; dùng như vật chứng hào phóng thì hợp, nếu owner thấy sớm thì thay beat bằng PG28-CR1 zoom tay.
  4. `SC26-IN02` bóng áo Huyền mờ hậu cảnh có vệt hoa vàng nhẹ kiểu gấm do refer cưới; mờ sâu, không đọc thành áo cưới rõ.
  5. Sub-beat a/b là đổi khung pan/zoom trên cùng file để giữ nhịp 3–6s trong quota 20 inset; muốn mỗi beat một hình gen riêng tuyệt đối cần gen thêm ~25 inset nữa (55 beat − 30 frame).
