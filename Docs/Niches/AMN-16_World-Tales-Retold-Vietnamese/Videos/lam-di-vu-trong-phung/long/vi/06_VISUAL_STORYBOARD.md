# 06 — Visual Storyboard · Làm Đĩ (AMN-16, bản dài 16:9)

- **Đồng bộ với:** [05_SCRIPT.md](05_SCRIPT.md) — 64 cảnh, 236 câu (`T001–T232` + `T135.1`, `T135.2`, `T142.1`, `T180.1`); [05b_VOICE_PRODUCTION.md](05b_VOICE_PRODUCTION.md) đã đồng bộ 1:1 T-ID.
- **Phương pháp:** đạo diễn ngược theo `write-storyboard` + `direct-2d-animation` — phân tích cảnh trước layout: câu hỏi kịch tính, muốn/giấu, dịch chuyển nhận thức, điểm chuyển cảm xúc, cấm lặp thoại; rồi chọn chiến lược supplement / counterpoint / withhold. Hình làm phần thoại không nói (show don't tell), không minh họa thoại, không một câu một ô.
- **Trạng thái:** storyboard đồng bộ kịch bản, chờ owner duyệt. Chưa gen ảnh/giọng theo bản này, chưa push.
- **Hierarchy nguồn sự thật (sửa D1 review 06):** [06_COMIC_PAGE_DIRECTION.md](06_COMIC_PAGE_DIRECTION.md) **69 trang / 187 grid là nguồn gen/vidkit duy nhất** cho master `PG##`, crop panel và reveal cue. File 06 này là **tham chiếu ý đồ/đạo diễn** (157 panel ý đồ), **không** dùng để gen master, cắt crop hay khóa reveal; panel nào lệch comic thì **comic thắng**. [06b_AUDIO_DESIGN.md](06b_AUDIO_DESIGN.md) là nguồn sự thật duy nhất cho tiếng, neo cue theo grid comic.

## Khóa chung toàn phim

### Master và khung hình
- Master **16:9**, sơn dầu lãng mạn Hà Nội những năm 1930 thời Pháp thuộc: hổ phách ấm đối xanh teal, impasto rõ, nhà ống cửa chớp, đường ray tàu điện, đèn dầu/đèn điện cùng tồn tại (Âu hóa nửa mùa hiện bằng ánh sáng, không bằng chữ).
- **Master sạch tuyệt đối:** không text/chữ/số đọc được, không bong bóng thoại, không UI, không watermark, không biển hiệu, không logo, không tên kênh. Mọi chữ (thẻ câu hỏi, credits, chú thích) là overlay ngoài master ở khâu dựng, không nướng vào hình.
- **Chừa 15% đáy khung cho phụ đề:** không đặt mặt, tay quan trọng hay vật chứng vào dải đáy; panel cảm xúc lớn nhất (★) luôn nằm trên dải này.
- **Tỉ lệ người 7–7,5 đầu, cùng một thang trong khung:** không ai to/nhỏ bất thường vì bố cục; vị thế xã hội nói bằng vị trí, ánh sáng, khoảng cách — không bằng kích thước cơ thể.
- Production Approach mặc định **A (Complete Artwork)**: mỗi establishing slide và mỗi trang grid **của comic (69 trang/187 grid)** là một master hoàn chỉnh, vidkit chỉ hold/pan/crop panel theo comic; **B (+ Dynamic Overlay)** chỉ cho thẻ câu hỏi/credits/chú thích chữ ngoài master. Không tách nhân vật thành sticker.
- Mỗi panel gen/crop là crop của đúng một master trang comic; panel ý đồ trong file này không tự thành asset. panel chuyển động nguyên khối, nội dung trong panel tĩnh. Tọa độ crop đo trên master thật khi gen, không khóa số trong bản này.

### Nhịp trang và grid
- **Mỗi chuyển cảnh mở bằng establishing slide toàn cảnh 2–4 giây** (ghi rõ từng cảnh), rồi mới vào trang grid. Hook chuyển chương (cảnh 10, 22, 42) giữ bằng ngưỡng cửa/pháo/ánh mắt, không thẻ tên chương.
- **Grid theo chuyển cảm xúc, không theo câu thoại:** số panel = số việc kịch tính (thiết lập, chuyển, phản ứng, vật chứng, giấu, giữ). Panel cảm xúc lớn nhất đánh dấu **★**. Nhiều câu thoại dùng chung một panel khi cảm xúc chưa chuyển; một câu dài (cảnh 45, 54, 57, 58, 60) có thể giữ một panel lớn suốt câu.
- Reveal panel theo cue T-ID của comic; bảng khớp kịch bản cuối file này chỉ đối chiếu ý đồ, lệch thì theo comic; giữ panel qua câu sau khi cảm xúc chưa đổi, không cắt theo dấu chấm câu.

### Huyền và trang phục 5 giai đoạn
- Huyền **luôn đẹp, phẩm giá, mắt khô mặc định** ở mọi giai đoạn; buồn/mệt ở ánh mắt, khoảng lặng, vật chứng — không khóc lóc sướt mướt, không tàn tạ. Chỉ cảnh 21 mắt sưng tang tóc và cảnh 51 mắt ướt nhẹ là ngoại lệ có chủ đích.
**Bảng trang phục duy nhất (dùng chung 06 + comic; lệch nhau thì bảng này thắng):**

| Giai đoạn | Cảnh | Trang phục Huyền |
|---|---|---|
| GĐ1 học trò | SC-03–09 | Áo dài trắng học trò, tóc dài, trong trẻo tuyệt đối; SC-09 dòng nữ tân thời áo hồng là người khác, Huyền vẫn áo trắng |
| Chuyển tiếp | SC-10–11 | Áo dài trắng ngắn dần theo năm tháng, **guốc mộc**, chưa son đỏ, chưa áo ôm eo, chưa giày cao gót |
| GĐ2 tân thời | SC-12–21 | Áo dài hồng ôm eo vừa phải, son đỏ, giày cao gót **từ SC-12**; SC-21 vải gấm đỏ rượu là vật chứng đo áo, Huyền chưa mặc áo cưới |
| GĐ3 lấy chồng | SC-22–24 | Áo gấm đỏ rượu lấy chồng |
| GĐ3 phu nhân | SC-25–32 | Áo dài phu nhân ôm eo sang, tông đỏ rượu/tối, son đỏ; không mặc lại nguyên bộ áo cưới gấm SC-22–24 |
| GĐ4 con sen/đi đường | SC-33–43 | Áo nâu, tóc búi gọn; SC-43 áo dài mới/son chỉ đặt trên bàn, chưa mặc |
| GĐ5 đèn đỏ | SC-01–02, SC-44–58 | Áo dài đèn đỏ ôm eo vừa phải, son đỏ, gầy đẹp, phẩm giá; SC-44 áo mới được đẩy tới trong đối đáp, mặc từ cuối SC-44/SC-45. **Không dùng áo xanh đen** trừ khi owner chốt riêng cho đoạn tiều tụy |
- Vật chứng áo trắng trở lại cảnh 51, 61. **Trong trẻo tuyệt đối, không gợi dục** ở toàn bộ vùng học trò 03–09 và chuyển tiếp 10–11 (Huyền chưa đổi áo).
- Nhân vật neo giữ nguyên nhận diện: Quý vest đen mũ phớt; người kể/Tôi nhà văn đồ be sổ tay; cha Huyền/Ông Phán khăn xếp đen chống gậy; mẹ Huyền áo đen cam chịu; vợ bé áo dài kem hoa hồng phấn cầm quạt gấp. Không tự đổi mặt/trang phục/props nhận diện.

### Vùng an toàn nội dung
- **Gợi cảm tinh tế tiểu thuyết người lớn, an toàn YouTube** ở cảnh trưởng thành 01, 02, 12, 14–16, 25–30, 44–48 (SC-09 gợi cảm chỉ ở dòng nữ tân thời người khác; SC-10–11 Huyền áo trắng/guốc mộc, chưa gợi cảm; SC-43 áo mới trên bàn chưa mặc): áo ôm eo, son đỏ, ánh đèn trên da, tay trên bàn, rèm ren, gương — phẩm giá, không gợi dục literal, không khỏa thân, không hành động tính dục.
- **Học trò 03–09 và chuyển tiếp 10–11 trong trẻo:** không gợi dục dưới mọi hình thức; tò mò tuổi mới lớn chỉ bằng bóng, vách, trang vở trắng, khoảng trống.
- **Vùng không đùa/không sexy: cảnh 20, 21, 42, 45, 56.** Không hài, không gợi cảm, không lãng mạn hóa tự kết liễu (20: giấu tuyệt đối hành động/thi thể), không cười trên tang tóc.
- Cảnh 49 là **mệt mỏi, không bệnh**: gầy xanh xao mắt sâu, nhịp đêm–sáng lặp; không ho, không giường bệnh.

### Vật chứng nối cảnh (motif xuyên phim)
Cuốn vở sờn gáy (02→16→30→51–64) · sách sờn gáy của Lưu (10→13–21) · cột điện (12→51) · guốc mộc (10–11, để lại ngoài tiệm may cuối 11) · rèm (10→27→28→41→58) · nhẫn kim cương (37, định giá) · sổ nợ (43→61) · áo dài trắng (03–11→51→61) · mũ phớt của Quý (01→54–57) · kim khâu/kéo cắt chỉ (05→62). Mỗi vật chứng xuất hiện lại phải đổi nghĩa, không trang trí lặp.

### Cập nhật đợt đồng bộ này
- Cảnh **34** viết lại theo hướng nhẫn nhục chờ tha thứ: bát canh người hầu, nhận ra Kim giận vì mất mặt (T147–T149).
- Cảnh **44** thêm **T180.1**: bà chủ trả lời thay mẹ câu hỏi cảnh 05 — bóng mẹ khâu áo mờ hậu cảnh, không minh họa literal.
- Cảnh **49** bỏ bệnh thành mệt mỏi (T195–T197).
- Cảnh **63** bỏ tên kênh: không logo/thương hiệu trong master (T230–T231).
- T135.1/T135.2 (nhân quả tai tiếng, cảnh 31) và T142.1 (bình luận đời, đóng băng gương, cảnh 32) đã có panel/cue riêng.

---

## Cảnh 01 — Mở khung — gặp lại (T001, T002, T003, T004)

- **Phân tích (đạo diễn ngược):** Câu hỏi kịch tính: người sau cánh cửa đèn đỏ có phải Huyền không, và ai mới là kẻ bị xét xử? Quý muốn xác nhận, giấu nỗi sợ đúng là cô; Huyền muốn giành quyền kể trước khi bị kết tội. Dịch chuyển: tò mò phố đêm → hẫng. Điểm chuyển: mũ rơi, rồi mặt Huyền lộ cuối cảnh. Cấm lặp: thoại đã nói Hà Nội 1930/đèn đỏ — hình không biển hiệu, không chữ.
- **Chiến lược hình:** Withhold: giấu mặt Huyền tới cuối T004; supplement bằng mũ rơi (vật chứng) thay lời sững sờ.
- **Establishing slide:** Toàn cảnh phố đêm sau mưa, dãy nhà ống, một cửa gỗ hé vệt sáng đỏ, hai bóng đàn ông nhỏ mép khung — 3s.
- **Grid 2 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T001, T002]: ★ Cửa hé, vệt sáng đỏ cắt nền gạch ướt, hai người quay lưng; bóng dáng Huyền trong khung cửa chỉ thấy dáng áo dài ôm eo, tay vịn cửa, mặt trong tối (giai đoạn 5: đèn đỏ ôm eo, son đỏ, gầy đẹp, mắt khô).
  - G2 [T003, T004]: Vật chứng cận: mũ phớt rơi trên gạch ướt, Quý trần đầu ở mép ô; giữ qua tiếng gọi, zoom chậm trong G1 lộ mặt Huyền đẹp phẩm giá, mắt khô thẳng.
- **Mute test:** Tắt tiếng vẫn đọc được: hai người đàn ông đứng trước cửa đèn đỏ, mũ rơi, người đàn bà trong cửa nhìn thẳng — gặp lại và hẫng, chưa cần biết tên.
- **Chuyển cảnh / vật chứng nối:** Vệt sáng đỏ thu hẹp thành ánh đèn trong phòng cảnh 02; mũ phớt nằm lại làm vật chứng nối tới cảnh 54–57.

## Cảnh 02 — Thẻ câu hỏi (T005, T006, T007, T008, T009)

- **Phân tích (đạo diễn ngược):** Câu hỏi: ai đẩy Huyền tới đây — một thủ phạm hay cả hệ thống? Quý muốn một cái tên để trách; Huyền giấu toàn bộ quá khứ, chỉ trao cuốn vở. Dịch chuyển: phán xét → lắng nghe. Điểm chuyển: vở đặt xuống bàn. Cấm lặp: không minh họa phấn son dày hay cảnh sa ngã.
- **Chiến lược hình:** Counterpoint: Quý hỏi dồn, Huyền điềm tĩnh; supplement: cuốn vở sờn gáy trả lời thay cô.
- **Establishing slide:** Toàn cảnh phòng đèn đỏ mờ, bàn gỗ, khoảng trống lớn giữa Huyền và hai người đàn ông — 2s.
- **Grid 3 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T005, T006]: ★ Cận Huyền giai đoạn 5, mắt khô, nụ cười sắc rất nhẹ, không né ánh nhìn.
  - G2 [T007]: Phản ứng Quý sững, tay đưa nửa chừng rồi hạ xuống; người kể đứng sau, im.
  - G3 [T008, T009]: Vật chứng: cuốn vở học trò sờn gáy trên bàn, tay Huyền rút khỏi bìa, để nó tự nói.
- **Mute test:** Tắt tiếng: người đàn bà không trả lời câu hỏi, chỉ đặt cuốn vở xuống — quyền kể chuyển sang cô.
- **Chuyển cảnh / vật chứng nối:** Bìa vở lấp khung, lật trang sang lớp học cảnh 03; T010 L-cut đè lên trang giấy.

## Cảnh 03 — Nàng Thơ trường học (T010, T011, T012, T013, T014, T015, T016)

- **Phân tích (đạo diễn ngược):** Câu hỏi: hình ảnh 'Nàng Thơ' đẹp tới đâu và phẳng tới đâu? Quý muốn giữ mộng, giấu hèn nhát không dám đưa thơ; Huyền (giọng vở) muốn khán giả đọc từ đầu. Dịch chuyển: ngưỡng mộ → nhận ra đó là cái bóng người khác dựng. Điểm chuyển: phá tường thứ tư T011, chùng ở T016. Cấm lặp: không thi sĩ, trái tim, chữ thơ. HỌC TRÒ TRONG TRẺO TUYỆT ĐỐI.
- **Chiến lược hình:** Counterpoint: lớp học đóng băng khi người dẫn phá tường; supplement: Quý ôm vở thơ không đưa.
- **Establishing slide:** Toàn cảnh lớp học sáng, dãy bàn gỗ, cửa sổ cao, Huyền áo trắng học trò ở điểm sáng — 3s, T010 đè lên.
- **Grid 3 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T010, T011]: ★ Lớp đóng băng, Huyền áo dài trắng ngẩng lên trong trẻo, bạn nam bàn sau quay đầu; hạ màu nhẹ suốt T011.
  - G2 [T012, T013]: Cận Huyền áo trắng, mắt khô, gọn gàng không vết xước; hậu cảnh bạn học mờ.
  - G3 [T014, T015, T016]: Quý học trò ôm vở thơ vào ngực, không đưa ra; camera lùi, Quý nhỏ dần trong khung.
- **Mute test:** Tắt tiếng: cô gái áo trắng được cả lớp nhìn, cậu bạn ôm thơ không dám đưa — mộng một phía, trong trẻo.
- **Chuyển cảnh / vật chứng nối:** Tiếng trống tan trường tắt; cut sang đồng hồ quả lắc nhà ông phán cảnh 04. Áo dài trắng thành vật chứng trở lại cảnh 51.

## Cảnh 04 — Nhà ông phán (T017, T018, T019, T020)

- **Phân tích (đạo diễn ngược):** Câu hỏi: ngôi nhà này Âu hóa hay gia trưởng? Cha muốn trưng vẻ Tây, giấu nếp cũ; mẹ và vợ bé là bằng chứng sống; Huyền ở mép khung quan sát. Dịch chuyển: nhà giàu sang → nhà hai mặt. Điểm chuyển: Huyền nửa sáng nửa tối cuối cảnh. Cấm lặp: thoại giải thích ông phán/Âu hóa nửa mùa — không thẻ chữ trong master.
- **Chiến lược hình:** Supplement: bố cục ba người ba vị thế nói thay giải thích; counterpoint đèn điện sáng vs bóng tối sau cửa.
- **Establishing slide:** Toàn cảnh phòng khách nhà ông phán: đèn điện, đồng hồ quả lắc, bàn trà, cửa chớp — 3s.
- **Grid 3 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T017, T018]: ★ Cha khăn xếp đen chống gậy, đứng thẳng giữa phòng như thước kẻ, đồ Tây bóng loáng.
  - G2 [T019]: Đối chiếu: mẹ áo đen cúi đầu bên mâm trầu một phía, vợ bé áo dài kem hoa hồng phấn cầm quạt gấp ngồi gần cha phía kia; cùng thang người.
  - G3 [T020]: Huyền thiếu nữ áo trắng ở mép cửa, nửa sáng nửa tối, nhìn vào nhà mình như người ngoài.
- **Mute test:** Tắt tiếng: một nhà, hai người đàn bà hai vị thế, cô gái đứng mép cửa — hai mặt hiện rõ không cần lời.
- **Chuyển cảnh / vật chứng nối:** Ánh mắt Huyền dẫn sang bàn khâu của mẹ cảnh 05.

## Cảnh 05 — Câu hỏi bị gạt (T021, T022, T023, T024, T025, T026, T027)

- **Phân tích (đạo diễn ngược):** Câu hỏi: vì sao cha hai vợ, mẹ một chồng — và vì sao không ai được hỏi? Huyền muốn một câu trả lời; mẹ giấu nỗi buồn của chính mình sau lễ giáo. Dịch chuyển: tò mò trẻ con → cánh cửa bị đóng. Điểm chuyển: kim khựng T023. Cấm lặp: không mẹ khóc, không Huyền tủi thân; kéo cắt chỉ thay lời đáp.
- **Chiến lược hình:** Withhold: giấu mặt mẹ khi né tránh; supplement: mũi kim khựng và kéo cắt chỉ là hai câu trả lời thật.
- **Establishing slide:** Toàn cảnh nắng nghiêng qua khung cửa gỗ, bàn khâu, hai mẹ con cùng thang — 3s.
- **Grid 3 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T021, T022]: ★ Mẹ áo đen khâu áo mũi kim đều, Huyền áo trắng ngồi cạnh ngập ngừng hỏi.
  - G2 [T023]: Vật chứng cận: tay mẹ, kim khựng giữa mũi khâu, chỉ căng; mặt mẹ ngoài khung.
  - G3 [T024, T025, T026, T027]: Cận mẹ cúi gằm né tránh, mắt xuống vải; Huyền nhỏ dần ở hậu cảnh, cửa buồng khép cuối cảnh.
- **Mute test:** Tắt tiếng: con hỏi, kim dừng, mẹ không ngẩng lên, cửa khép — câu hỏi bị nuốt mất.
- **Chuyển cảnh / vật chứng nối:** Tiếng kéo cắt chỉ tách một tiếng, im, rồi sân trường sáng cảnh 06. Câu hỏi này được bà chủ trả lời thay ở cảnh 44 (T180.1).

## Cảnh 06 — Bạn bè bàn tán (T028, T029, T030)

- **Phân tích (đạo diễn ngược):** Câu hỏi: người lớn im lặng thì ai dạy sự thật? Bạn bè muốn tỏ ra biết, giấu là không đứa nào biết thật; Huyền ngoài vòng là điểm đau. Dịch chuyển: cười đùa → rối. Điểm chuyển: Huyền cười theo mà mắt không cười. Cấm lặp: không bong bóng thì thầm, không minh họa nội dung bàn tán. HỌC TRÒ TRONG TRẺO.
- **Chiến lược hình:** Counterpoint: vòng bạn chụm đầu ồn ào vs khoảng trống quanh Huyền.
- **Establishing slide:** Toàn cảnh sân trường dưới tán bàng, nắng râm, nhóm nữ sinh áo trắng — 2s.
- **Grid 2 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T028, T029]: ★ Vòng bạn chụm đầu, tay che miệng, mắt liếc nhau, tai ửng hồng.
  - G2 [T030]: Huyền tiền cảnh ngoài vòng, sách ôm trước ngực, khoảng trống rõ giữa cô và nhóm.
- **Mute test:** Tắt tiếng: một nhóm thì thầm, một cô gái đứng ngoài — tin đồn thay giáo dục.
- **Chuyển cảnh / vật chứng nối:** Nắng sân trường tắt dần thành đèn dầu phòng nhỏ cảnh 07.

## Cảnh 07 — Cấm đoán càng tò mò (T031, T032, T033)

- **Phân tích (đạo diễn ngược):** Câu hỏi: cấm đoán có làm lòng người ngủ yên? Huyền muốn gọi tên cảm giác, sách không cho chữ; nhà giấu mọi thứ sau vách. Dịch chuyển: thao thức → dò xét. Điểm chuyển: lật hết sách vẫn trắng. Cấm lặp/cấm gợi dục literal: không phòng bên, chỉ bóng và vách. HỌC TRÒ TRONG TRẺO.
- **Chiến lược hình:** Withhold: giấu hẳn buồng bên; supplement: bóng Huyền dài trên vách và trang vở trắng.
- **Establishing slide:** Toàn cảnh phòng nhỏ đêm, đèn dầu, vách gỗ, giá sách — 3s.
- **Grid 2 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T031]: ★ Huyền áo trắng bên đèn dầu, bóng lớn trên vách, mắt khô nhìn vào khoảng tối.
  - G2 [T032, T033]: Vật chứng: tay trên trang vở trắng, chồng sách giáo khoa khép kín bên cạnh.
- **Mute test:** Tắt tiếng: cô gái thức bên đèn, sách khép, trang trắng — câu hỏi không có sách nào trả lời.
- **Chuyển cảnh / vật chứng nối:** Ngọn đèn dầu chao; match cut sang hơi trà bữa sáng cảnh 08.

## Cảnh 08 — Hai mặt trong nhà (T034, T035, T036, T037, T038, T039)

- **Phân tích (đạo diễn ngược):** Câu hỏi: cùng một người cha, sao hai giọng? Cha muốn giữ lễ cho con gái, giấu thiên vị vợ bé; Huyền hỏi logic và bị bịt bằng hai chữ. Dịch chuyển: bữa sáng ấm → lạnh. Điểm chuyển: 'Ăn đi' T037. Cấm lặp: không cha quát; sức nặng ở đũa chùng, mắt cúi. HỌC TRÒ TRONG TRẺO.
- **Chiến lược hình:** Counterpoint: gắp miếng ngon cho vợ bé vs giọng thép với con; supplement phản ứng toàn bàn.
- **Establishing slide:** Toàn cảnh bàn ăn sáng, mành tre, hơi trà, cha đầu bàn — 3s.
- **Grid 3 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T034, T035]: ★ Cha dịu dàng gắp miếng ngon cho vợ bé áo kem hoa hồng; mẹ áo đen đối diện cúi mặt.
  - G2 [T036]: Cận Huyền áo trắng hỏi thẳng, điềm tĩnh, mắt khô.
  - G3 [T037, T038, T039]: Toàn bàn sau câu trả lời: đũa chùng, vợ bé che miệng cười, mẹ cúi sát chén, không ai nhìn Huyền.
- **Mute test:** Tắt tiếng: cha chiều một người, con gái hỏi, cả bàn cúi xuống — hai mặt trong một bữa ăn.
- **Chuyển cảnh / vật chứng nối:** Cổng nhà mở ra phố sáng cảnh 09; Huyền thôi hỏi người lớn từ đây.

## Cảnh 09 — Lễ giáo và tân thời va nhau (T040, T041, T042)

- **Phân tích (đạo diễn ngược):** Câu hỏi: phố đổi mới nhanh hơn giáo dục con gái thì ai giữ cô? Khán giả dịch chuyển choáng ngợp tân thời → lo cho Huyền. Điểm chuyển: T042, Huyền đứng yên giữa dòng người. Cấm lặp: thoại liệt kê áo dài/giày/son/cà phê — hình không catalogue từng món. Gợi cảm tinh tế ở dòng nữ tân thời trưởng thành, Huyền vẫn áo trắng trong trẻo.
- **Chiến lược hình:** Counterpoint: dòng tân thời chuyển động vs Huyền đứng yên ngược dòng.
- **Establishing slide:** Toàn cảnh phố Hà Nội: đường ray tàu điện, nhà ống cửa chớp xanh, người qua lại — 3s.
- **Grid 3 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T040]: ★ Dòng nữ tân thời áo hồng ôm eo, giày cao gót đi qua; Huyền áo trắng đứng yên mép khung.
  - G2 [T041]: Vật chứng: tạp chí thời trang nhàu góc trên tay một cô gái, trang ảnh không chữ đọc được.
  - G3 [T042]: Cận Huyền nhìn theo dòng người, tay giữ chặt quai túi, mắt khô.
- **Mute test:** Tắt tiếng: phố đã đổi, cô gái áo trắng chưa được dạy cách tự giữ mình — nguy cơ hiện hình.
- **Chuyển cảnh / vật chứng nối:** Dòng người cuốn qua khung; Huyền bước theo ở cảnh 10, rèm cửa nhà thành ngưỡng.

## Cảnh 10 — Chặng 2 — Ra đời (T043, T044)

- **Phân tích (đạo diễn ngược):** Câu hỏi: bước qua cổng nhà là tự do hay mất chỗ dựa? Huyền tròn 20, muốn ra phố; nhà muốn giữ sau rèm. Hai câu ngắn, hình gánh thời gian trôi. Điểm chuyển: chân qua ngưỡng cổng. Cấm lặp: không thẻ chữ chặng trong master. Hook chuyển chương giữ bằng ngưỡng cửa, không thẻ tên.
- **Chiến lược hình:** Supplement: nửa bóng nhà/nửa nắng phố trên cùng một dáng người; withhold mặt người đàn ông cầm sách tới cảnh 13.
- **Establishing slide:** Toàn cảnh cổng sắt nhà ông phán mở ra phố sáng — 3s, giữ lâu hơn thường lệ.
- **Grid 2 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T043]: ★ Huyền 20 tuổi áo dài trắng ngắn dần, guốc mộc, chưa son/ôm eo, đứng trong cổng, nửa trong bóng nhà nửa ngoài nắng.
  - G2 [T044]: Bước chân guốc mộc qua ngưỡng cổng, tà áo trắng; xa phía trước bóng người đàn ông kẹp sách sờn gáy, chưa rõ mặt.
- **Mute test:** Tắt tiếng: cô gái bước qua cổng từ bóng tối ra nắng — ra đời.
- **Chuyển cảnh / vật chứng nối:** Bước chân nối vào quán cà phê cảnh 11; sách sờn gáy hẹn gặp cảnh 13.

## Cảnh 11 — Bạn gái tân thời (T045, T046, T047, T048, T049, T050, T051, T052)

- **Phân tích (đạo diễn ngược):** Câu hỏi: ai kéo Huyền qua ngưỡng — bạn gái hay chính cô? Bạn gái muốn rủ đi khiêu vũ, giấu là phố cũng có luật của nó; Huyền muốn đi, giấu sợ mẹ. Điểm chuyển: nhìn giày rồi gật đầu. Cấm lặp: không vẽ khiêu vũ khi thoại mới rủ. Gợi cảm tinh tế chỉ ở bạn gái tân thời trưởng thành; Huyền áo trắng ngắn dần, guốc mộc, chưa đổi áo.
- **Chiến lược hình:** Supplement: giày cao gót vs guốc mộc dưới bàn là toàn bộ xung đột; counterpoint bạn nghiêng người rủ vs Huyền ngồi thẳng.
- **Establishing slide:** Toàn cảnh quán cà phê sáng, bàn tròn, hai cô gái — 2s.
- **Grid 3 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T045, T046, T047, T048]: ★ Bạn gái tóc uốn môi đỏ nghiêng người rủ rê; Huyền áo trắng ngồi thẳng giữ khoảng cách.
  - G2 [T049, T050]: Cận Huyền ngập ngừng, tay xoay tách cà phê.
  - G3 [T051, T052]: Vật chứng dưới bàn: giày cao gót của bạn cạnh guốc mộc của Huyền; cuối cảnh guốc mộc nhấc lên bước đi, để lại ngoài cửa tiệm may.
- **Mute test:** Tắt tiếng: hai đôi giày, một lựa chọn — guốc mộc bị để lại.
- **Chuyển cảnh / vật chứng nối:** Guốc mộc ngoài cửa tiệm may nối cảnh 12; vật chứng trở lại khi Huyền sa cơ.

## Cảnh 12 — Đổi áo, đổi đời (T053, T054, T055, T056)

- **Phân tích (đạo diễn ngược):** Câu hỏi: đổi áo có đổi đời? Huyền lần đầu thấy mình tự do trong gương; Quý vẫn yêu hình bóng và đứng sai chỗ sau cột điện. Điểm chuyển: trêu nhẹ T055 rồi cửa nhà hé sáng báo Lưu. Cấm lặp: không montage son phấn. Gợi cảm tinh tế trưởng thành: áo ôm eo, son đỏ, phẩm giá.
- **Chiến lược hình:** Counterpoint: Huyền bước qua phố không nhìn vs Quý nửa người sau cột điện; supplement gương tiệm may.
- **Establishing slide:** Toàn cảnh tiệm may, gương lớn, vải hồng, rèm khép rồi mở — 2s.
- **Grid 3 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T053]: ★ Huyền áo dài hồng ôm eo trước gương, đẹp điềm tĩnh, tay chạm nhẹ cổ áo, mắt khô.
  - G2 [T054, T055]: Quý vest đen mũ phớt sau cột điện ngoài phố, chỉ lộ nửa người.
  - G3 [T056]: Huyền bước qua phố, Quý nhỏ hậu cảnh; cửa nhà cô xa hé sáng.
- **Mute test:** Tắt tiếng: cô gái mới trong gương đi qua, chàng trai trốn sau cột điện — tự do một phía, mộng một phía.
- **Chuyển cảnh / vật chứng nối:** Cột điện thành vật chứng nhớ ở cảnh 51; cửa nhà mở, Lưu bước vào cảnh 13.

## Cảnh 13 — Lưu xuất hiện (T057, T058, T059, T060, T061)

- **Phân tích (đạo diễn ngược):** Câu hỏi: người nghèo tử tế có chỗ trong nhà chuộng bề ngoài? Lưu muốn ở nhờ, giấu tình cảm; cha coi anh như món đồ không giá; Huyền được nghe hết câu lần đầu. Điểm chuyển: khoảng cách hai đầu bàn thu hẹp. Cấm lặp: không Lưu nghèo thảm, phẩm giá giữ nguyên.
- **Chiến lược hình:** Supplement: sách sờn gáy kẹp tay đối đồ Tây bóng loáng; counterpoint cha nhìn khinh vs Huyền nhìn lâu.
- **Establishing slide:** Toàn cảnh phòng khách nhà ông phán, Lưu áo the sẫm kẹp sách đứng ở ngưỡng cửa — 3s.
- **Grid 3 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T057, T058]: ★ Lưu ở cửa, Huyền quay đầu nhìn; cha và đồ Tây hậu cảnh.
  - G2 [T059]: Cận Lưu hiền, sách sờn gáy kẹp tay, mắt thẳng lễ phép.
  - G3 [T060, T061]: Hai người hai đầu bàn trà, khoảng cách thu hẹp dần qua cắt nhỏ trong cùng ô; mảnh giấy kẹp trang sách.
- **Mute test:** Tắt tiếng: người đàn ông cầm sách cũ được cô gái lắng nghe — lần đầu cô không bị lấp lời.
- **Chuyển cảnh / vật chứng nối:** Ánh đèn phòng khách thu thành đèn dầu bàn sách cảnh 14; sách sờn gáy đi suốt mạch Lưu.

## Cảnh 14 — Gần gũi (T062, T063, T064, T065, T066, T067, T068)

- **Phân tích (đạo diễn ngược):** Câu hỏi: tình yêu không ô tô không nhà lầu có đủ? Huyền muốn trốn cùng Lưu; Lưu muốn hứa điều duy nhất anh có, giấu sợ không lo nổi. Điểm chuyển: T067 'không đem cô đổi lấy điều gì'. Cấm lặp: không ô tô, nhà lầu, trái tim. Gợi cảm tinh tế: gần gũi bằng bóng và khoảng cách, không chạm literal.
- **Chiến lược hình:** Supplement: hai bóng trên vách gần hơn hai người; sách mở giữa bàn như biên giới dần biến mất.
- **Establishing slide:** Toàn cảnh bàn sách đèn dầu, hai bóng nghiêng về nhau, sách mở — 3s.
- **Grid 3 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T062, T063, T064]: ★ Hai người hai phía đèn, sách sờn gáy giữa bàn.
  - G2 [T065, T066]: Cận Lưu thẳng thắn, tay đặt phẳng trên bàn.
  - G3 [T067, T068]: Cận Huyền nghe, mắt khô, nụ cười rất nhẹ; đèn ấm một phía mặt.
- **Mute test:** Tắt tiếng: hai người qua một cuốn sách nói thật — gần gũi không cần chạm.
- **Chuyển cảnh / vật chứng nối:** Ngọn đèn dầu tắt dần; mưa đêm hành lang cảnh 15.

## Cảnh 15 — Đêm không ngủ (T069, T070)

- **Phân tích (đạo diễn ngược):** Câu hỏi: chân thành có đủ bước qua cấm đoán khi chưa ai dạy cô tự giữ mình? Hình giấu toàn bộ, chỉ hành lang và cửa. Điểm chuyển: bóng chân dừng rồi biến mất sau cửa. Cấm gợi dục literal, cấm minh họa mưa dâng tiếng. Gợi cảm tinh tế bằng vắng mặt.
- **Chiến lược hình:** Withhold tuyệt đối: không người, không phòng trong; supplement vệt sáng dưới cửa.
- **Establishing slide:** Toàn cảnh hành lang tối, cửa sổ mưa mờ, vệt sáng dưới cửa buồng — 4s.
- **Grid 2 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T069]: ★ Hành lang trống, hai tách trà nguội trên bàn nhỏ, đèn dầu xa.
  - G2 [T070]: Cận vệt sáng dưới cửa khép; bóng chân dừng rất lâu rồi biến mất, cửa vẫn khép trong khung.
- **Mute test:** Tắt tiếng: hành lang trống, vệt sáng, bóng chân biến mất — ranh giới bước qua ngoài khung.
- **Chuyển cảnh / vật chứng nối:** Vệt sáng thành nắng sớm qua khe cửa cảnh 16.

## Cảnh 16 — Vượt ranh giới (T071, T072, T073)

- **Phân tích (đạo diễn ngược):** Câu hỏi: sau cánh cửa không quay lại được, bước tiếp thế nào? Cuốn vở bỏ trống nửa trang là đạo đức người kể; Huyền chuyển từ mơ sang tính chuyện thật. Điểm chuyển: T073 quyết định. Cấm lặp: không vẽ đêm qua, không nước mắt. Gợi cảm tinh tế: nắng trên vai, tóc rối nhẹ, phẩm giá.
- **Chiến lược hình:** Withhold: nửa trang trắng thay mọi chi tiết; supplement sách sờn gáy nằm nghiêng trên bàn.
- **Establishing slide:** Toàn cảnh phòng sáng sớm, nắng qua khe cửa, bàn viết — 3s.
- **Grid 3 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T071]: ★ Vật chứng: cuốn vở mở, nửa trang trắng trống, bút đặt ngang.
  - G2 [T072]: Huyền áo hồng ngồi bên cửa sổ, điềm tĩnh nhìn nắng, mắt khô.
  - G3 [T073]: Cận Huyền quay sang Lưu ngoài khung, ánh mắt quyết định.
- **Mute test:** Tắt tiếng: trang trắng, nắng sớm, ánh mắt quyết — chuyện đã xảy ra và cô chọn bước tiếp.
- **Chuyển cảnh / vật chứng nối:** Trang trắng lấp khung, sang thư gấp trong sách cảnh 17.

## Cảnh 17 — Giấu giếm (T074, T075, T076)

- **Phân tích (đạo diễn ngược):** Câu hỏi: yêu nhau như ăn trộm hạnh phúc của chính mình thì giữ được bao lâu? Huyền/Lưu muốn giấu; mẹ muốn kiểm soát, giấu là bà cũng từng bị giấu. Điểm chuyển: mẹ hỏi đúng trang sách. Cấm lặp: không thư tình chữ đọc được.
- **Chiến lược hình:** Supplement: thư kẹp trang sách, tiếng guốc ngoài hành lang thành bóng mẹ qua khe cửa; counterpoint mặt đỏ vs lời nói dối trơn tru.
- **Establishing slide:** Toàn cảnh phòng Huyền, bàn sách, hành lang ngoài cửa — 2s.
- **Grid 2 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T074]: ★ Huyền đọc sách sờn gáy, thư gấp kẹp giữa trang; bóng mẹ lướt qua khe cửa.
  - G2 [T075, T076]: Mẹ đứng cửa, tay đưa ra đòi sách; Huyền ôm sách vào ngực, cười gượng.
- **Mute test:** Tắt tiếng: thư trong sách, mẹ ở cửa, con ôm chặt sách — giấu giếm hiện hình.
- **Chuyển cảnh / vật chứng nối:** Bóng mẹ qua cửa nối đêm thao thức bàn trốn cảnh 18.

## Cảnh 18 — Bàn trốn (T077, T078, T079, T080, T081, T082)

- **Phân tích (đạo diễn ngược):** Câu hỏi: hai vé tàu và một tháng ăn có thắng nổi lễ giáo? Huyền muốn trốn thứ Bảy; Lưu muốn đi cùng, giấu lo tiền không đủ. Điểm chuyển: chốt chuyến sớm nhất, rồi T082 'thứ Năm đã có chuyện'. Cấm lặp: không vẽ tàu chạy, không đếm tiền minh họa từng đồng.
- **Chiến lược hình:** Supplement: xấp tiền nhỏ và hai vé tàu (không chữ/số đọc được) trên bàn; counterpoint kế hoạch giản dị vs bóng nhà lớn sau lưng.
- **Establishing slide:** Toàn cảnh góc phòng chiều, bàn nhỏ, tiền dành dụm và vòng tay đã bán — 2s.
- **Grid 3 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T077, T078]: ★ Huyền đếm tiền, hai vé tàu đặt cạnh nhau trên bàn, Lưu ngồi đối diện.
  - G2 [T079, T080, T081]: Hai người cười nhẹ qua bàn, tay gần nhau chưa chạm; ánh sáng ấm.
  - G3 [T082]: Cận hai vé tàu, bóng cửa nhà đổ dài che nửa bàn.
- **Mute test:** Tắt tiếng: hai vé tàu, hai người trẻ cười — kế hoạch nhỏ trước bóng nhà lớn.
- **Chuyển cảnh / vật chứng nối:** Bóng cửa đổ dài thành bàn cơm im lặng cảnh 19.

## Cảnh 19 — Tin định hôn (T083, T084, T085, T086, T087, T088, T089, T090, T091, T092)

- **Phân tích (đạo diễn ngược):** Câu hỏi: con gái có quyền không thương chồng sắp cưới? Cha muốn gả lấy tiếng giàu, giấu là bán con; Huyền muốn được hỏi; mẹ giấu đồng cảm sau khăn gấp. Điểm chuyển: T090 'cha đã hỏi mẹ chưa' và im lặng toàn bàn. Cấm lặp: không cha quát liên tục; sức nặng ở chén trà đặt xuống, tay đập bàn một lần.
- **Chiến lược hình:** Counterpoint: cha đầu bàn cao vs Huyền nhỏ cuối bàn; supplement mẹ gấp góc khăn thay lời.
- **Establishing slide:** Toàn cảnh bàn cơm tối nhà ông phán, cha đầu bàn, mẹ cúi mặt, vợ bé phe phẩy quạt — 3s.
- **Grid 4 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T083, T084]: ★ Bàn cơm im lặng khác thường, Huyền cầm đũa không gắp; cha đặt chén trà xuống.
  - G2 [T085]: Kim trong khung tưởng tượng hậu cảnh mờ: vét Tây, đồng hồ vàng, ô tô — như món hàng cha chọn, Huyền quay lưng.
  - G3 [T086, T087, T088, T089, T090]: Huyền đứng dậy đối mặt cha, mắt khô thẳng; mẹ cúi gấp khăn.
  - G4 [T091, T092]: Toàn bàn im phăng phắc sau câu hỏi; cha đập tay xuống bàn chốt việc, hai vé tàu trong túi Huyền bị bóng che.
- **Mute test:** Tắt tiếng: cha tuyên bố, con gái hỏi lại, cả nhà im — kế hoạch thứ Bảy vỡ tối thứ Năm.
- **Chuyển cảnh / vật chứng nối:** Im lặng bàn cơm cắt sang phòng trọ đèn dầu cạn cảnh 20. VÙNG KHÔNG ĐÙA bắt đầu.

## Cảnh 20 — Lưu tuyệt vọng (T093, T094, T095, T096)

- **Phân tích (đạo diễn ngược):** VÙNG KHÔNG ĐÙA/KHÔNG SEXY. Câu hỏi: ai khép cả hai cánh cửa cùng lúc? Lưu muốn giữ hẹn, giấu tuyệt vọng; tin đính hôn tới trước, thư Huyền tới muộn. Điểm chuyển: thư chưa bóc trên bàn. Cấm lặp/cấm lãng mạn hóa: không vẽ hành động tự kết liễu, không thi thể, không thơ mộng hóa cái chết.
- **Chiến lược hình:** Withhold tuyệt đối hành động; supplement sách mở trang cũ và thư chưa bóc là hai vật chứng đối nhau.
- **Establishing slide:** Toàn cảnh phòng trọ chật, đèn dầu cháy cạn, sách sờn gáy trên bàn — 4s.
- **Grid 4 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T093]: ★ Lưu ngồi rất lâu trước bàn, lưng quay về camera, đèn dầu thấp dần; mặt giấu trong tối.
  - G2 [T094]: Phòng trọ trống, sách vẫn mở trang cũ, ghế trống, mùi dầu đèn như anh vừa bước ra.
  - G3 [T095]: Vật chứng cận: lá thư Huyền chưa bóc nằm trên bàn cạnh sách mở.
  - G4 [T096]: Khung trống giữ lâu: đèn tắt, chỉ vệt sáng cửa sổ trên thư và sách.
- **Mute test:** Tắt tiếng: phòng trống, sách mở, thư chưa bóc — chậm một đêm, không cần thấy gì thêm.
- **Chuyển cảnh / vật chứng nối:** Thư chưa bóc mờ dần thành vải gấm đỏ rượu trải đo áo cưới cảnh 21.

## Cảnh 21 — Tang tóc lặng (T097, T098, T099, T100)

- **Phân tích (đạo diễn ngược):** VÙNG KHÔNG ĐÙA/KHÔNG SEXY. Câu hỏi: tang tóc có được phép lộ ra trước họ hàng? Huyền muốn khóc; mẹ muốn giữ thể diện, giấu thương con sau câu 'nín đi'. Điểm chuyển: cô nín thật, giơ tay cho thợ đo như búp bê. Cấm lặp: không khóc lóc thảm, không cười trên tang.
- **Chiến lược hình:** Counterpoint: phòng trong ôm sách Lưu vs phòng khách thợ may trải gấm; supplement kéo cắt vải đều đều.
- **Establishing slide:** Toàn cảnh hai không gian nối cửa: Huyền trong buồng, thợ may ngoài phòng khách — 3s.
- **Grid 3 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T097]: ★ Huyền ôm sách sờn gáy của Lưu, mắt sưng nhưng phẩm giá; ngoài cửa vải gấm đỏ rượu trải dài.
  - G2 [T098]: Mẹ đứng cửa buồng, tay đưa nửa chừng rồi rụt lại, mắt nhìn ra họ hàng.
  - G3 [T099, T100]: Huyền mặt lạnh dần, nước mắt khô, giơ tay cho thợ may đo áo cưới gấm đỏ rượu như búp bê biết nghe lời.
- **Mute test:** Tắt tiếng: cô gái ôm sách cũ, thợ may đo áo cưới — tang tóc bị lễ cưới nuốt.
- **Chuyển cảnh / vật chứng nối:** Vải gấm đỏ rượu lấp khung thành pháo cưới cảnh 22; sách Lưu ở lại phía sau cửa.

## Cảnh 22 — Chặng 3 — Lấy chồng (T101, T102)

- **Phân tích (đạo diễn ngược):** Câu hỏi: đám cưới không chú rể thì ai là người mua? Cha muốn tiếng khéo gả; Huyền giấu tang trong áo gấm. Hook chuyển chương: pháo và xe hoa đối mặt cô dâu không nhìn ai. Điểm chuyển: T102 'món hàng đẹp nhất chợ'. Cấm lặp: không thẻ chữ chặng.
- **Chiến lược hình:** Counterpoint: cổng pháo rộn vs Huyền tĩnh lặng giữa khung; supplement xe hoa bóng loáng như món hàng.
- **Establishing slide:** Toàn cảnh cổng nhà ông phán pháo nổ, xe hoa đỗ sân gạch, khách ra vào — 3s.
- **Grid 2 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T101]: ★ Huyền áo gấm đỏ rượu lấy chồng đứng giữa sân tiệc, mắt khô nhìn xuống, pháo và khách mờ quanh.
  - G2 [T102]: Xe hoa và quà cưới tiền cảnh; Huyền nhỏ sau lớp khách chúc tụng.
- **Mute test:** Tắt tiếng: cưới linh đình, cô dâu đứng một mình giữa đám đông — mua bán đội lốt hôn lễ.
- **Chuyển cảnh / vật chứng nối:** Pháo giấy rơi thành ly rượu tiệc cưới cảnh 23.

## Cảnh 23 — Đám cưới nhà giàu (T103, T104, T105, T106)

- **Phân tích (đạo diễn ngược):** Câu hỏi: được khen đẹp có phải được tôn trọng? Kim muốn khoe vợ như ô tô mới, giấu mặc cảm cần chứng minh; Huyền muốn biến mất khỏi buổi tiệc. Điểm chuyển: cô chỉ nhìn một chỗ trên mặt đất. Cấm lặp: không flex minh họa chữ, không khách cười phóng đại.
- **Chiến lược hình:** Counterpoint: Kim nâng ly khắp bàn vs Huyền bất động; supplement tà áo gấm quét bụi làm điểm nhìn duy nhất của cô.
- **Establishing slide:** Toàn cảnh tiệc cưới nhà giàu, đèn chùm, bàn tiệc dài — 3s.
- **Grid 2 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T103, T104]: ★ Kim răng vàng nâng ly đi khắp bàn, tay chỉ về phía vợ như giới thiệu món đồ; khách vỗ tay.
  - G2 [T105, T106]: Huyền áo gấm đỏ rượu ngồi giữa tiệc, mắt khô nhìn đúng một chỗ trên mặt đất nơi tà áo quét bụi.
- **Mute test:** Tắt tiếng: chồng khoe, vợ nhìn xuống đất — đám cưới của người mua.
- **Chuyển cảnh / vật chứng nối:** Ánh đèn chùm tiệc thành đèn chùm nhà mới cảnh 24.

## Cảnh 24 — Ở riêng như bà hoàng (T107, T108, T109, T110)

- **Phân tích (đạo diễn ngược):** Câu hỏi: làm bà hoàng cả ngày thì làm gì? Kim muốn vợ đẹp để trưng; Huyền muốn một đời sống thật, giấu chán chường sau câu hỏi gương. Điểm chuyển: 'ngồi nhìn gương à'. Cấm lặp: không catalogue nội thất giàu sang.
- **Chiến lược hình:** Supplement: gương trang điểm lớn phản chiếu Huyền nhỏ trong phòng rộng; counterpoint nhà mới sáng vs cô ngồi yên.
- **Establishing slide:** Toàn cảnh nhà mới ở riêng: phòng khách đèn chùm, bàn trang điểm gương lớn — 2s.
- **Grid 2 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T107, T108]: ★ Kim dang tay giới thiệu nhà mới; Huyền áo gấm đỏ rượu (GĐ3 SC-22–24) đứng giữa phòng rộng, nhỏ hơn không gian.
  - G2 [T109, T110]: Huyền trước gương lớn, Kim hậu cảnh chỉnh cổ áo mình; người hầu mờ xa.
- **Mute test:** Tắt tiếng: nhà đẹp, gương lớn, người vợ ngồi yên — lồng son hiện hình.
- **Chuyển cảnh / vật chứng nối:** Gương trang điểm nối phòng khách tiếp khách cảnh 25.

## Cảnh 25 — Kim sùng Âu hóa (T111, T112, T113)

- **Phân tích (đạo diễn ngược):** Câu hỏi: giới thiệu vợ hay giới thiệu ô tô? Kim muốn khách ngưỡng mộ tài chọn vợ; Huyền cười đúng vai, giấu lạnh dần. Điểm chuyển: cửa mở, Tân bước vào nhìn lâu hơn lịch sự. Gợi cảm tinh tế trưởng thành: áo ôm eo, cổ hở vừa đủ, đèn chùm trên da, phẩm giá mắt khô. Cấm lặp: không khách thèm thuồng literal.
- **Chiến lược hình:** Counterpoint: Kim giới thiệu dáng vợ vs ánh mắt Tân dừng lại; supplement cửa mở sau lưng Huyền.
- **Establishing slide:** Toàn cảnh phòng khách nhà Kim sáng đèn chùm, khách nâng ly — 2s.
- **Grid 2 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T111, T112]: ★ Huyền áo dài phu nhân ôm eo sang tông đỏ rượu/tối (GĐ3 SC-25–32) đứng cười điềm tĩnh giữa khách; Kim tay chỉ giới thiệu như trưng bày.
  - G2 [T113]: Cửa mở hậu cảnh: Tân vest cắt khéo bước vào, ánh mắt dừng ở Huyền; Kim hạ giọng cung kính.
- **Mute test:** Tắt tiếng: chồng trưng vợ, người đàn ông lạ nhìn lâu — mối nguy bước vào cửa.
- **Chuyển cảnh / vật chứng nối:** Ánh mắt Tân nối cận cảnh giới thiệu cảnh 26.

## Cảnh 26 — Tân xuất hiện (T114, T115, T116)

- **Phân tích (đạo diễn ngược):** Câu hỏi: Tân nhìn Huyền như người hay như mối lời lỗ? Kim kẹt vốn cần mối làm ăn, giấu là đang đặt vợ lên bàn cân; Tân muốn chinh phục, giấu tính toán sau lời ngọt. Điểm chuyển: Kim cười toe khi vợ bị ngắm. Gợi cảm tinh tế: môi đỏ eo thon qua ánh mắt người khác, Huyền phẩm giá.
- **Chiến lược hình:** Supplement: nhẫn kim cương của Tân lóe sáng đối ly rượu Kim nâng; counterpoint lời khen vs mắt nhẩm tính.
- **Establishing slide:** Toàn cảnh phòng khách, ba người tạo tam giác: Kim—Huyền—Tân — 2s.
- **Grid 2 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T114, T115]: ★ Tân vét trắng nhẫn kim cương nâng ly khen; Huyền áo ôm eo đứng thẳng, mắt khô.
  - G2 [T116]: Kim cười toe bên cạnh, tay xoa; ánh mắt Tân lướt chậm, Huyền quay mặt nhẹ né.
- **Mute test:** Tắt tiếng: tam giác chồng—vợ—khách giàu, chồng cười khi vợ bị định giá.
- **Chuyển cảnh / vật chứng nối:** Tam giác thu hẹp sau tấm rèm cảnh 27; rèm thành vật chứng xuyên mạch.

## Cảnh 27 — Chồng đưa vợ ra giao thiệp (T117, T118, T119, T120, T121)

- **Phân tích (đạo diễn ngược):** Câu hỏi: 'tiếp khách chu đáo' nghĩa là gì khi chồng ra lệnh? Kim muốn mối làm ăn, giấu là dùng vợ làm công cụ; Huyền muốn nghe chồng nói thật một lần. Điểm chuyển: 'cả ba' T119. Gợi cảm tinh tế: khe rèm, ánh mắt chờ ngoài kia. Cấm lặp: không vẽ cờ vua literal minh họa nước cờ.
- **Chiến lược hình:** Supplement: rèm chia khung — vợ chồng sau rèm, Tân chờ ngoài khe sáng; counterpoint giọng bàn làm ăn vs câu hỏi của vợ.
- **Establishing slide:** Toàn cảnh phòng khách, tấm rèm lớn chia đôi khung, Tân nâng ly phía sáng — 3s.
- **Grid 3 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T117, T118]: ★ Sau rèm: Kim cầm ly rượu hạ giọng dặn; Huyền nhìn qua khe rèm ra phía Tân.
  - G2 [T119, T120]: Cận Huyền quay lại đối mặt Kim, mắt khô sắc; Kim tránh mắt, nhìn ly rượu.
  - G3 [T121]: Qua khe rèm: Tân mỉm cười nâng ly cảm ơn; bóng Kim nhỏ dần sau rèm.
- **Mute test:** Tắt tiếng: chồng dặn vợ sau rèm, khách chờ ngoài sáng — vợ thành cầu nối làm ăn.
- **Chuyển cảnh / vật chứng nối:** Khe rèm ren nối quán cà phê góc khuất cảnh 28.

## Cảnh 28 — Vụng trộm bắt đầu (T122, T123, T124, T125, T126, T127, T128)

- **Phân tích (đạo diễn ngược):** Câu hỏi: được nhìn như một người đàn bà có phải tình yêu? Tân muốn chiếm hữu bằng lời ngọt, giấu là đã nói với nhiều người; Huyền biết red flag mà lòng mềm vì lâu không ai hỏi cô buồn. Điểm chuyển: tay không rụt lại. Gợi cảm tinh tế trưởng thành: ngón tay lướt mu bàn tay, hơi thở gần tai, môi đỏ cong — phẩm giá, không literal.
- **Chiến lược hình:** Supplement: tách cà phê nguội dần và tay trên bàn là toàn bộ gần gũi; counterpoint lời thề vs nụ cười biết tỏng của Huyền.
- **Establishing slide:** Toàn cảnh quán cà phê góc khuất sau rèm ren, bàn nhỏ hai người — 3s.
- **Grid 3 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T122, T123]: ★ Hai người sau rèm ren, tách cà phê nguội, ngón tay Tân lướt nhẹ mu bàn tay Huyền trên bàn.
  - G2 [T124, T125, T126]: Cận Huyền môi đỏ khẽ cong, mắt khô sắc, không rụt tay.
  - G3 [T127, T128]: Tân ghé sát, Huyền nghiêng mặt nghe; khoảng cách thu hẹp, rèm ren mờ tiền cảnh.
- **Mute test:** Tắt tiếng: tay không rụt, cà phê nguội — vụng trộm bắt đầu bằng được lắng nghe.
- **Chuyển cảnh / vật chứng nối:** Rèm ren khép lại thành phòng khách sáng đèn cảnh 29.

## Cảnh 29 — Kim khen vợ tân thời (T129, T130, T131)

- **Phân tích (đạo diễn ngược):** Câu hỏi: Kim flex vợ tân thời tới đâu thì tự phơi mình? Kim muốn tự hào giao thiệp rộng; mấy bà vợ góc phòng biết tin đồn trước chồng. Điểm chuyển: liếc nhau của các bà vợ. Cấm lặp: không lịch hẹn minh họa, không chữ tin đồn.
- **Chiến lược hình:** Counterpoint: Kim nâng ly cười lớn vs góc phòng môi mím liếc nhau; Huyền vắng mặt là điểm đau.
- **Establishing slide:** Toàn cảnh phòng khách nhà Kim sáng đèn, ly vang chạm nhau — 2s.
- **Grid 2 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T129, T130]: ★ Kim nâng ly răng vàng tự hào giữa bạn bè; ghế Huyền trống bên cạnh.
  - G2 [T131]: Góc phòng: mấy bà vợ liếc nhau môi mím; Kim hậu cảnh vẫn cười không biết.
- **Mute test:** Tắt tiếng: chồng khoe, vợ vắng, người ngoài đã biết — tin đồn đi trước chủ nhà.
- **Chuyển cảnh / vật chứng nối:** Ghế trống nối gương tháo vòng ngọc đêm cảnh 30.

## Cảnh 30 — Say men tự do (T132, T133, T134)

- **Phân tích (đạo diễn ngược):** Câu hỏi: trả thù chồng hay tự lừa mình? Huyền nhận quà và hẹn hò, muốn tự do, giấu là đang trượt; vòng ngọc tháo trước gương là lúc thật nhất. Điểm chuyển: câu hỏi viết vào lề vở rồi gạch rách giấy. Gợi cảm tinh tế: áo ôm eo môi son giữa đêm hội, ánh mắt đàn ông ngoái theo — phẩm giá.
- **Chiến lược hình:** Counterpoint: đêm hội sáng vs gương đêm một mình; supplement lề vở và nét gạch rách giấy nối cuốn vở.
- **Establishing slide:** Toàn cảnh đêm hội mờ sáng, Huyền bước qua dòng khách — 2s.
- **Grid 2 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T132]: ★ Huyền áo ôm eo môi son đỏ bước giữa đêm hội, ánh mắt ngoái theo; vòng ngọc trên tay.
  - G2 [T133, T134]: Trước gương tháo vòng ngọc, một mình; lề cuốn vở và nét bút gạch mạnh rách giấy.
- **Mute test:** Tắt tiếng: vòng ngọc tháo xuống, câu hỏi gạch rách giấy — tự do hay tự lừa chưa có đáp án.
- **Chuyển cảnh / vật chứng nối:** Tiếng ô tô phanh ngoài cổng cắt sang phòng khách sáng hôm sau cảnh 31.

## Cảnh 31 — Dấu hiệu bị phát hiện (T135, T135.1, T135.2, T136, T137, T138)

- **Phân tích (đạo diễn ngược):** Câu hỏi: tai tiếng rỉ ra từ đâu trước khi vỡ? Kim sợ hỏng làm ăn nên dặn gia nhân canh thư, giấu là chính anh đẩy vợ ra; Huyền về muộn mùi nước hoa lạ. Điểm chuyển: phong bì thư đưa vào. Cấm lặp: không minh họa từng tin đồn bằng bong bóng; nhân quả T135.1/T135.2 bằng vật chứng nhỏ.
- **Chiến lược hình:** Supplement chuỗi vật chứng: ly chưa rửa, ghế xô lệch, áo thoang thoảng nước hoa, phong bì; withhold nội dung thư.
- **Establishing slide:** Toàn cảnh phòng khách sáng hôm sau, ly vang chưa rửa, ghế xô lệch, Kim một mình gõ bàn — 3s.
- **Grid 4 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T135]: ★ Kim ngồi một mình tay gõ nhịp mặt bàn, phòng khách tàn cuộc.
  - G2 [T135.1, T135.2]: Hồi tưởng mờ: quán cà phê người ta nhắc tên rồi cười; Huyền về muộn qua cổng, son đậm, Kim nhìn theo từ cửa sổ.
  - G3 [T136, T137]: Người hầu cầm phong bì bước vào run run; Kim giật lấy xé phong bì, mặt đỏ rồi tái.
  - G4 [T138]: Kim gấp thư làm tư bỏ túi áo, đứng dậy đi thẳng, giày nện nền gạch hoa.
- **Mute test:** Tắt tiếng: phòng tàn cuộc, thư tới tay chồng — giọt nước tràn ly.
- **Chuyển cảnh / vật chứng nối:** Bước chân Kim nối cửa phòng trang điểm bật mở cảnh 32.

## Cảnh 32 — Kim bắt gặp (T139, T140, T141, T142, T142.1, T143, T144)

- **Phân tích (đạo diễn ngược):** Câu hỏi: ai bảo tôi ngồi cạnh ông ta, ai bảo tôi phải cười? Kim muốn trừng phạt mất mặt, giấu là mình ra lệnh tiếp khách; Huyền muốn chồng thừa nhận cô là người. Điểm chuyển: T142 'quên hỏi vợ anh có phải là người không', T142.1 người dẫn bình luận đời. Gợi cảm tinh tế: Huyền trước gương chải tóc, phẩm giá đối đầu. Cấm lặp: không bạo lực literal, không quát phóng đại.
- **Chiến lược hình:** Counterpoint: thư ném xuống bàn trang điểm vs Huyền bình thản qua gương; supplement gương chia hai mặt vợ chồng.
- **Establishing slide:** Toàn cảnh phòng trang điểm, gương lớn, cửa bật mở — 3s.
- **Grid 4 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T139, T140]: ★ Huyền trước gương chải tóc; Kim ném thư xuống bàn trang điểm, bóng anh lớn trong gương.
  - G2 [T141, T142]: Hai người đối mặt qua gương: Kim gằn, Huyền mắt không chớp.
  - G3 [T142.1]: Đóng băng nhẹ khung gương, hạ màu: người dẫn bình luận, hai bóng bất động.
  - G4 [T143, T144]: Kim chỉ tay về phía cầu thang xuống bếp; Huyền cười đau hơn khóc, đứng thẳng.
- **Mute test:** Tắt tiếng: thư trên bàn trang điểm, vợ đối mặt chồng qua gương — món đồ hỏng bị cất xuống bếp.
- **Chuyển cảnh / vật chứng nối:** Cầu thang xuống bếp nối sân quét chổi cảnh 33; gương ở lại phía trên.

## Cảnh 33 — Giáng xuống con sen (T145, T146)

- **Phân tích (đạo diễn ngược):** Câu hỏi: giáng xuống con sen có xóa được bà chủ? Kim không dám đuổi vì sợ đàm tiếu, giấu hèn sau cười tiếp khách; Huyền không đường về nhà mẹ đẻ. Điểm chuyển: xó bếp tối, cổng nhà mẹ đóng. Cấm lặp: không lao động khổ sai phóng đại; áo nâu và tay phồng rộp đủ nói. Trang phục giai đoạn 4 bắt đầu: áo nâu xó bếp.
- **Chiến lược hình:** Counterpoint: phòng khách khách khứa sáng trên lầu vs xó bếp tối dưới; supplement chổi và sân gạch.
- **Establishing slide:** Toàn cảnh sân nhà Kim sáng sớm, Huyền áo nâu cầm chổi, phòng khách sáng đèn phía trên — 3s.
- **Grid 2 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T145]: ★ Huyền áo nâu quét sân, tay phồng rộp nước lạnh; khách qua lại hậu cảnh không nhìn cô.
  - G2 [T146]: Xó bếp tối, Huyền ngồi co ro; xa ngoài cổng nhà mẹ đẻ đóng kín trong hồi tưởng mờ.
- **Mute test:** Tắt tiếng: bà chủ cũ quét sân dưới phòng khách sáng — giáng cấp hiện hình.
- **Chuyển cảnh / vật chứng nối:** Xó bếp giữ nguyên sang nhiều tuần chờ tha thứ cảnh 34.

## Cảnh 34 — Nhẫn nhục chờ tha thứ (T147, T148, T149)

- **Phân tích (đạo diễn ngược):** CẬP NHẬT: nhẫn nhục chờ tha thứ. Câu hỏi: chờ một câu tha thứ từ người chỉ giận vì mất mặt thì chờ tới bao giờ? Huyền muốn Kim nguôi giận, giấu là đã biết không có tha thứ; người hầu muốn giúp, sợ mất việc. Điểm chuyển: T149 nhận ra chồng giận vì mất mặt, không phải mất vợ — từ chờ sang nghĩ đến Tân. Cấm lặp: không khóc lóc, không Kim quát; nhạc khiêu vũ vọng xuống thay quyền lực.
- **Chiến lược hình:** Counterpoint: bếp tối dưới vs nhạc và ánh sáng phòng khách trên; supplement bát canh nóng người hầu lén để phần — lòng tốt nhỏ duy nhất.
- **Establishing slide:** Toàn cảnh xó bếp nhiều tuần: sáng quét sân, trưa rửa bát, tối nghe nhạc vọng xuống — 3s, thời gian trôi bằng ánh sáng đổi.
- **Grid 3 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T147]: ★ Huyền áo nâu trong xó bếp, người hầu lén đặt bát canh nóng ở mép bàn, mắt nhìn lên cầu thang sợ bị thấy.
  - G2 [T148]: Huyền lắc đầu đẩy nhẹ bát canh về phía người hầu, bảo vệ em; mắt khô.
  - G3 [T149]: Huyền một mình nghe nhạc vọng xuống, ngẩng lên phía phòng khách sáng rồi cúi xuống; ánh mắt đổi từ chờ sang quyết tìm Tân.
- **Mute test:** Tắt tiếng: bát canh bị từ chối để bảo vệ người hầu, nhạc trên lầu, ánh mắt ngẩng rồi quyết — chờ tha thứ kết thúc.
- **Chuyển cảnh / vật chứng nối:** Ánh mắt quyết nối bước chân lẻn ra phố cảnh 35; áo nâu còn mùi khói.

## Cảnh 35 — Tìm Tân cầu cứu (T150, T151, T152)

- **Phân tích (đạo diễn ngược):** Câu hỏi: người từng thề 'em là người đầu tiên' có đưa em đi? Huyền bám tay áo Tân cầu cứu, giấu sợ bị từ chối; Tân chưa lộ mặt thật. Điểm chuyển: gõ ba tiếng rồi chờ. Cấm lặp: không hồi tưởng hẹn hò ngọt minh họa lời nhắc.
- **Chiến lược hình:** Supplement: tay run gõ cửa và tay áo vét trắng bị bám; withhold phản ứng Tân tới cảnh 36.
- **Establishing slide:** Toàn cảnh phố chiều, cửa nhà Tân, Huyền áo nâu đứng trước cửa — 2s.
- **Grid 2 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T150]: ★ Huyền áo nâu lẻn dọc phố, gõ cửa ba tiếng, đứng chờ tim đập.
  - G2 [T151, T152]: Cửa mở, Tân vét trắng; Huyền bám tay áo hắn, mắt khô khẩn thiết.
- **Mute test:** Tắt tiếng: cô gái áo nâu bám tay áo người đàn ông vét trắng — cầu cứu cuối cùng.
- **Chuyển cảnh / vật chứng nối:** Tay áo bị gỡ ra mở cảnh 36.

## Cảnh 36 — Tân thoái thác (T153, T154, T155, T156)

- **Phân tích (đạo diễn ngược):** Câu hỏi: danh dự của Tân đi đâu lúc anh thề? Tân muốn thoát êm, giấu là còn dăm bảy cô; Huyền muốn một câu thật. Điểm chuyển: T155 tỉnh bơ thừa nhận. Cấm lặp: không Tân cười đểu phóng đại; lạnh dần đủ đau.
- **Chiến lược hình:** Counterpoint: Huyền tiến một bước, Tân lùi một bước; supplement khoảng cách cửa mở rộng dần.
- **Establishing slide:** Toàn cảnh ngưỡng cửa nhà Tân, hai người hai phía khung cửa — 2s.
- **Grid 2 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T153, T154]: ★ Tân gỡ tay Huyền, lùi một bước vào trong nhà sáng; Huyền ở ngoài ngưỡng.
  - G2 [T155, T156]: Cận Tân nhún vai tỉnh bơ; Huyền sững, mắt sắc lên.
- **Mute test:** Tắt tiếng: tay bị gỡ, người đàn ông lùi vào nhà — lời thề hết hạn.
- **Chuyển cảnh / vật chứng nối:** Khoảng cách cửa nối bàn đặt nhẫn cảnh 37.

## Cảnh 37 — Hai nhẫn kim cương (T157, T158)

- **Phân tích (đạo diễn ngược):** Câu hỏi: tình yêu được thanh toán bằng hai nhẫn kim cương? Tân muốn trả giá cho xong; Huyền nhớ 'người đầu tiên' rồi đẩy nhẫn ngược lại, tay không run. Điểm chuyển: đẩy nhẫn. Cấm lặp: không hồi tưởng rèm ren ngọt; nhẫn lóe sáng lạnh là đủ. Vật chứng nhẫn nối cha/chồng/bà chủ định giá.
- **Chiến lược hình:** Supplement: hai nhẫn kim cương trên bàn giữa hai người như biên lai; counterpoint tay Tân nhẹ nhàng vs tay Huyền đẩy thẳng.
- **Establishing slide:** Toàn cảnh bàn trong nhà Tân, đèn chiếu hai nhẫn — 2s.
- **Grid 2 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T157]: ★ Hai nhẫn kim cương và tờ giấy tiễn trên bàn, đẹp lạnh lùng; tay Tân rút về.
  - G2 [T158]: Huyền nhìn nhẫn rất lâu rồi đẩy thẳng ngược về phía Tân, tay không run, mắt khô.
- **Mute test:** Tắt tiếng: nhẫn bị đẩy trả — cô từ chối bị thanh toán.
- **Chuyển cảnh / vật chứng nối:** Nhẫn lóe sáng tắt thành mưa đêm phố vắng cảnh 38.

## Cảnh 38 — Từ chối và bỏ về (T159, T160, T161)

- **Phân tích (đạo diễn ngược):** Câu hỏi: không nhận tiền bố thí thì đi đâu trong mưa? Huyền giữ phẩm giá, túi còn mấy hào; phố vắng đèn vàng. Điểm chuyển: lê bước về đúng nhà nhốt mình dưới bếp. Cấm lặp: không mưa khóc thay người; áo nâu ướt sũng, mắt khô.
- **Chiến lược hình:** Counterpoint: từ chối dứt khoát trong nhà vs lang thang ngoài mưa; supplement đèn đường vàng vọt.
- **Establishing slide:** Toàn cảnh phố đêm mưa, đèn đường vàng, Huyền áo nâu nhỏ giữa khung — 3s.
- **Grid 3 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T159]: ★ Huyền đứng thẳng đối mặt Tân lần cuối, nhẫn ở lại trên bàn sau lưng.
  - G2 [T160]: Huyền bước giữa mưa đêm áo nâu ướt sũng, phố vắng.
  - G3 [T161]: Xa: cổng nhà Kim, Huyền lê bước về phía cửa bếp tối.
- **Mute test:** Tắt tiếng: từ chối nhẫn, đi trong mưa, quay về nhà bếp — phẩm giá không có chỗ trú.
- **Chuyển cảnh / vật chứng nối:** Cửa bếp tối mở cảnh 39.

## Cảnh 39 — Xó bếp dài ngày (T162, T163)

- **Phân tích (đạo diễn ngược):** Câu hỏi: gương mặt vẫn đẹp mà đời đã khép thì còn gì? Huyền nghe tin Tân vào Sài Gòn; nhìn gương mờ thấy mình gầy buồn, mắt sâu. Điểm chuyển: thì thầm với bóng mình, quyết chưa nói ra. Cấm lặp: không bệnh tật, không tàn tạ; đẹp gầy phẩm giá.
- **Chiến lược hình:** Supplement: bếp lửa tàn và gương mờ; counterpoint tin đi xa vs cô co ro cửa bếp.
- **Establishing slide:** Toàn cảnh xó bếp đêm, bếp lửa tàn, cửa trước khóa — 3s.
- **Grid 2 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T162]: ★ Huyền áo ướt ngồi co ro bên bếp lửa tàn; người hầu thì thầm tin ở cửa.
  - G2 [T163]: Cận Huyền trước gương mờ, mặt vẫn đẹp gầy hơn, mắt sâu khô, thì thầm với bóng mình.
- **Mute test:** Tắt tiếng: bếp tàn, gương mờ, ánh mắt quyết ngầm — đường tìm người sắp mở.
- **Chuyển cảnh / vật chứng nối:** Gương mờ nối hộp gỗ hồi môn cảnh 40.

## Cảnh 40 — Bán nữ trang (T164, T165, T166)

- **Phân tích (đạo diễn ngược):** Câu hỏi: bán của hồi môn cuối cùng để mua một tấm vé có đáng? Huyền gói vòng và kiềng, đếm tiền hai lần; cha mẹ trao ngày cưới nay thành vé tàu. Điểm chuyển: 'Tôi bán cả'. Cấm lặp: không cân vàng minh họa số; leng keng và gói khăn đủ.
- **Chiến lược hình:** Supplement: hộp gỗ nhỏ, đôi vòng, cái kiềng — vật chứng hồi môn; counterpoint nặng trĩu trên tay vs xấp tiền mỏng.
- **Establishing slide:** Toàn cảnh phòng bếp sáng, hộp gỗ mở trên bàn — 2s.
- **Grid 3 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T164]: ★ Huyền mở hộp gỗ, cầm đôi vòng và kiềng nặng trĩu, gói vào khăn tay.
  - G2 [T165]: Tiệm vàng: gói khăn đặt lên quầy, cân leng keng mờ hậu cảnh; Huyền đứng thẳng.
  - G3 [T166]: Huyền đếm tiền hai lần, cất kỹ vào ngực áo, bước ra phố.
- **Mute test:** Tắt tiếng: hồi môn đổi thành vé tàu — của cha mẹ trao thành đường thoát cuối.
- **Chuyển cảnh / vật chứng nối:** Bước ra phố nối tàu vào Sài Gòn cảnh 41.

## Cảnh 41 — Đường tìm người (T167, T168, T169, T170)

- **Phân tích (đạo diễn ngược):** Câu hỏi: ngàn dặm tìm người, một tấm rèm có thành bức tường? Huyền hỏi khắp Sài Gòn, tiền vơi, giày mòn; Tân giấu sau rèm gác hai. Điểm chuyển: bàn tay kéo sập rèm. Cấm lặp: không montage du lịch Sài Gòn; nắng gắt và áo nâu bạc màu đủ. Trang phục giai đoạn 4: áo nâu Sài Gòn.
- **Chiến lược hình:** Withhold mặt Tân: chỉ bàn tay kéo rèm; supplement rèm vật chứng từ cảnh 27–28 quay lại thành từ chối.
- **Establishing slide:** Toàn cảnh Sài Gòn nắng gắt, nhà ga và dãy nhà trọ, Huyền áo nâu nhỏ giữa phố đông — 3s.
- **Grid 3 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T167]: ★ Huyền áo nâu bạc màu hỏi đường qua nhà trọ, giày mòn gót, người qua ngoái nhìn.
  - G2 [T168, T169]: Cửa nhà Tân Sài Gòn: Huyền gõ cửa khản giọng; người hầu hé cửa liếc từ đầu đến chân.
  - G3 [T170]: Ngẩng lên khung cửa sổ gác hai: bàn tay vội kéo sập tấm rèm lại; Huyền đứng yên dưới nắng.
- **Mute test:** Tắt tiếng: gõ cửa, rèm sập xuống — người cần tìm ở ngay trên đầu mà không gặp.
- **Chuyển cảnh / vật chứng nối:** Rèm sập thành phố đêm Sài Gòn cảnh 42. VÙNG KHÔNG ĐÙA/KHÔNG SEXY.

## Cảnh 42 — Chặng 4 — Trụy lạc (T171, T172)

- **Phân tích (đạo diễn ngược):** VÙNG KHÔNG ĐÙA/KHÔNG SEXY. Hook chuyển chương. Câu hỏi: hết tiền, hết chỗ trú, không mặt mũi về Bắc thì đi đâu? Huyền lang thang phố đêm đói mỏi; bà chủ nhà trọ nhìn cô tính toán. Điểm chuyển: ánh mắt bà chủ dừng lại. Cấm lặp: không gợi cảm phố đêm, không lãng mạn sa cơ.
- **Chiến lược hình:** Counterpoint: phố đèn vàng đông vs Huyền một mình; supplement mái hiên và ánh mắt tính toán giới thiệu bà chủ trước thoại.
- **Establishing slide:** Toàn cảnh phố Sài Gòn đêm đường ướt đèn vàng, xe kéo xa — 4s.
- **Grid 2 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T171]: ★ Huyền áo nâu lang thang phố đêm, bụng đói chân mỏi, ôm túi nhỏ.
  - G2 [T172]: Dưới mái hiên: bà chủ nhà trọ đứng nhìn Huyền từ đầu đến chân, chậm rãi tính toán; Huyền ngẩng lên.
- **Mute test:** Tắt tiếng: cô gái hết đường gặp ánh mắt tính toán dưới mái hiên — chặng mới mở bằng một cái nhìn.
- **Chuyển cảnh / vật chứng nối:** Ánh mắt bà chủ nối mâm cơm nóng cảnh 43.

## Cảnh 43 — Không còn đường lui (T173, T174, T175, T176, T177, T178)

- **Phân tích (đạo diễn ngược):** Câu hỏi: cơm nóng và 'tiền nong tính sau' giá bao nhiêu? Bà chủ quen nhìn người cùng đường, giấu sổ nợ sau giọng ngọt; Huyền đói nên ăn. Điểm chuyển: sổ tay ghi từng hào, tay lạnh ngắt. Gợi cảm tinh tế chỉ ở bộ áo dài mới đặt trước mặt cuối cảnh, không mặc gợi dục. Cấm lặp: không bà chủ ác độc phóng đại; ngọt rồi đanh đủ.
- **Chiến lược hình:** Supplement: mâm cơm bốc khói đối cuốn sổ nợ; counterpoint giọng ngọt vs nét bút ghi nợ.
- **Establishing slide:** Toàn cảnh nhà trọ bà chủ, bàn cơm nóng, mưa ngoài mái tôn — 3s.
- **Grid 3 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T173, T174]: ★ Bà chủ dọn cơm nóng tận tay, Huyền áo nâu ngồi ăn dè dặt.
  - G2 [T175]: Ba hôm sau: sổ tay bà chủ ghi rõ từng hào (không số đọc được), Huyền nhìn tay lạnh ngắt.
  - G3 [T176, T177, T178]: Bà chủ khép sổ giọng đanh; đặt trước mặt Huyền bộ áo dài mới thơm mùi vải và hộp phấn.
- **Mute test:** Tắt tiếng: cơm nóng thành sổ nợ, áo mới đặt trước mặt — cửa khóa bằng nợ.
- **Chuyển cảnh / vật chứng nối:** Áo dài mới nối đối đáp định giá cảnh 44; sổ nợ thành vật chứng chính.

## Cảnh 44 — Vào làng chơi (T179, T180, T180.1, T181, T182, T183)

- **Phân tích (đạo diễn ngược):** CẬP NHẬT T180.1: bà chủ trả lời thay mẹ. Câu hỏi: đàn bà sinh ra đã có giá, ai là người ra giá? Huyền kể cha gả lấy tiếng, chồng dùng lấy mối, người tình trả nhẫn; bà chủ nói ở đây ít ra biết rõ giá, và trả lời câu hỏi cảnh 05 mẹ không dám đáp. Điểm chuyển: T180.1 rồi T181 'đừng ghi tên thật'. Gợi cảm tinh tế trưởng thành: áo dài mới trên bàn, Huyền chưa mặc, phẩm giá mắt khô. Cấm lặp: không minh họa từng người đàn ông; sổ nợ và nét bút đủ.
- **Chiến lược hình:** Counterpoint: Huyền cười đắng kể giá đời mình vs bà chủ tỉnh bơ mở sổ; supplement nét mực loang viết tên khác, không chữ đọc được.
- **Establishing slide:** Toàn cảnh phòng bà chủ, bàn, sổ nợ mở, áo dài mới gấp bên cạnh — 3s.
- **Grid 5 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T179]: ★ Huyền áo nâu nhìn áo dài mới, ngẩng lên cười đắng đối mặt bà chủ.
  - G2 [T180]: Bà chủ mở sổ nợ tỉnh bơ; Huyền nghe, mắt khô không né.
  - G3 [T180.1]: Cận bà chủ nhìn thẳng Huyền, giọng đời; hậu cảnh mờ bóng mẹ khâu áo cảnh 05 như ký ức bị gọi tên.
  - G4 [T181, T182]: Huyền im lặng rồi nói rõ từng chữ; bà chủ chấm mực viết tên khác, mực đen loang giấy trắng.
  - G5 [T183]: Sổ nợ khép lại, áo dài mới được đẩy về phía Huyền; cô đặt tay lên vải, chưa cầm lên.
- **Mute test:** Tắt tiếng: sổ nợ, tên mới viết xuống, áo mới đẩy tới — con gái ông phán bước vào làng chơi bằng một nét bút.
- **Chuyển cảnh / vật chứng nối:** Nét mực loang thành gương đêm đầu tiên cảnh 45. VÙNG KHÔNG ĐÙA/KHÔNG SEXY.

## Cảnh 45 — Đêm đầu tiên (T184)

- **Phân tích (đạo diễn ngược):** VÙNG KHÔNG ĐÙA/KHÔNG SEXY. Một câu dài, hình gánh toàn bộ. Câu hỏi: nhìn vào gương đêm đầu, cô còn nhận ra mình? Huyền mặc áo dài mới ôm eo son đỏ tóc uốn, không dám nhìn thẳng mắt mình; nhạc và ly chạm ngoài phòng khách. Điểm chuyển: mắt tránh gương. Cấm gợi dục literal, cấm khách, cấm phòng trong; gợi cảm chỉ là trang phục trưởng thành và phẩm giá, nỗi đau ở ánh mắt tránh né.
- **Chiến lược hình:** Withhold toàn bộ ngoài cánh cửa; supplement gương và tay vịn bàn trang điểm.
- **Establishing slide:** Toàn cảnh phòng nhỏ đèn đỏ mờ, gương, cửa khép nghe nhạc xa — 4s.
- **Grid 1 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T184]: ★ Huyền giai đoạn 5 áo dài ôm eo son đỏ gầy đẹp đứng trước gương, mắt khô tránh nhìn thẳng vào mắt mình, tay vịn bàn; cửa khép hậu cảnh, không khách, không ai khác.
- **Mute test:** Tắt tiếng: người đàn bà đẹp trước gương không dám nhìn mình — đêm đầu không cần thấy thêm.
- **Chuyển cảnh / vật chứng nối:** Mắt tránh gương nối phòng khách khách đủ hạng cảnh 46; từ đây cô học nhìn thẳng.

## Cảnh 46 — Khách đủ hạng (T185, T186, T187, T188, T189)

- **Phân tích (đạo diễn ngược):** Câu hỏi: ai giảng luân lý ban ngày, ai ngồi tới hai giờ sáng? Khách đủ hạng giả vờ không nhận ra nhau; Huyền đẹp buồn mê hoặc là trung tâm bị nhìn. Điểm chuyển: 'cho thêm ấm trà' sau câu chê phong hóa. Gợi cảm tinh tế trưởng thành: eo thon da trắng ánh mắt buồn, phẩm giá; châm biếm ở khách, không ở Huyền.
- **Chiến lược hình:** Counterpoint: lời đạo mạo vs hành động ngồi lại; supplement ấm trà và đồng hồ đêm khuya không số.
- **Establishing slide:** Toàn cảnh phòng khách đèn đỏ, khách đủ hạng nâng ly, Huyền giữa khung — 3s.
- **Grid 3 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T185]: ★ Huyền áo ôm eo son đỏ đứng giữa phòng khách, khách ngoái nhìn; cô mắt khô điềm tĩnh.
  - G2 [T186, T187]: Ông khách đạo mạo nâng ly chê phong hóa, rồi liếc Huyền hạ giọng gọi trà.
  - G3 [T188, T189]: Phòng khách khuya dần, khách vẫn ngồi; Huyền rót trà, khoảng cách giữ nguyên.
- **Mute test:** Tắt tiếng: khách chê đạo đức rồi ngồi lại khuya — giả tạo hiện hình, Huyền giữ phẩm giá.
- **Chuyển cảnh / vật chứng nối:** Ấm trà nối gương bà chủ chỉnh cổ áo cảnh 47.

## Cảnh 47 — Sành sỏi dần (T190, T191, T192)

- **Phân tích (đạo diễn ngược):** Câu hỏi: cười bằng mắt theo lệnh thì còn là mình? Bà chủ dạy nghề, chỉnh cổ áo hở vừa đủ; Huyền cười trong gương không phân biệt giả thật. Điểm chuyển: nợ sang tay về Hà Nội. Gợi cảm tinh tế trưởng thành: cổ áo, môi đỏ, mắt long lanh theo lệnh — phẩm giá, không literal.
- **Chiến lược hình:** Supplement: gương hai lớp — bà chủ sau lưng, Huyền trong gương; counterpoint nụ cười đẹp vs mắt trống dần.
- **Establishing slide:** Toàn cảnh phòng trang điểm đèn đỏ, gương lớn — 2s.
- **Grid 3 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T190]: ★ Bà chủ đứng sau lưng Huyền trước gương chỉnh cổ áo; Huyền áo ôm eo son đỏ.
  - G2 [T191]: Cận Huyền mỉm cười trong gương môi đỏ cong, mắt long lanh đúng lệnh.
  - G3 [T192]: Sổ nợ sang tay, tàu/phố Hà Nội mờ hậu cảnh; Huyền quay về thành phố cũ, tên khác.
- **Mute test:** Tắt tiếng: nụ cười được chỉnh trong gương, sổ nợ sang tay — sành sỏi là mất dần mình.
- **Chuyển cảnh / vật chứng nối:** Gương trang điểm nối đếm tiền đêm cảnh 48.

## Cảnh 48 — Tiền và tủi nhục (T193, T194)

- **Phân tích (đạo diễn ngược):** Câu hỏi: trả hết các khoản còn lại ba đồng, nợ có dừng? Bà chủ biên thêm món mới mỗi khi nợ vơi. Điểm chuyển: sổ nợ mở lại. Gợi cảm tinh tế: áo trễ vai phấn son còn nguyên trước gương đếm tiền, phẩm giá mệt. Cấm lặp: không tiền xu minh họa số.
- **Chiến lược hình:** Supplement: ba đồng còn lại cạnh sổ nợ dày; counterpoint đếm tiền vs nét bút biên thêm.
- **Establishing slide:** Toàn cảnh phòng nhỏ đêm, gương, bàn đếm tiền — 2s.
- **Grid 2 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T193]: ★ Huyền trước gương đếm tiền, phấn son còn nguyên, ba đồng tách riêng.
  - G2 [T194]: Sổ nợ mở, nét bút bà chủ biên thêm dòng mới (không chữ/số); Huyền nhìn, tay dừng.
- **Mute test:** Tắt tiếng: tiền đếm xong, sổ lại thêm dòng — vòng xoáy không điểm dừng.
- **Chuyển cảnh / vật chứng nối:** Sổ nợ khép nối sáng mệt mỏi cảnh 49.

## Cảnh 49 — Mệt mỏi (T195, T196, T197)

- **Phân tích (đạo diễn ngược):** CẬP NHẬT: mệt mỏi, KHÔNG bệnh. Câu hỏi: còn cười được bao lâu nữa khi đêm thức tới hai giờ, sáng trang điểm tiếp khách? Huyền gầy xanh xao mắt sâu nhưng vẫn đẹp phẩm giá; bà chủ chỉ nói mệt nghỉ một hôm nợ vẫn tính. Điểm chuyển: gấp khăn đứng dậy không nói. Cấm lặp/cấm bệnh tật: không ho, không giường bệnh, không tàn tạ; mệt ở nhịp lặp ngày đêm.
- **Chiến lược hình:** Counterpoint: đêm đèn đỏ vs sáng gương trang điểm lặp lại; supplement khăn gấp và sổ nợ chờ.
- **Establishing slide:** Toàn cảnh phòng nhỏ sáng sớm sau đêm dài, gương và hộp phấn — 3s.
- **Grid 3 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T195]: ★ Huyền gầy đẹp da trắng xanh xao mắt sâu, ngồi trước gương sáng, phấn son chưa tô.
  - G2 [T196]: Cận Huyền thì thầm với gương, mắt khô mệt, môi chưa son.
  - G3 [T197]: Bà chủ đi qua liếc nhìn; Huyền gấp khăn đứng dậy, cầm hộp phấn, không nói.
- **Mute test:** Tắt tiếng: sáng gương, câu hỏi thầm, đứng dậy đi làm — mệt mỏi không lối nghỉ.
- **Chuyển cảnh / vật chứng nối:** Hộp phấn nối phố Hà Nội nắng vàng cảnh 50.

## Cảnh 50 — Bạn cũ xa lánh (T198, T199, T200, T201)

- **Phân tích (đạo diễn ngược):** Câu hỏi: bạn thân năm nào có nhận ra mình giữa phố? Bạn gái nay áo gấm vòng ngọc, sợ mang tiếng, quay đi; Huyền cười buồn đẹp nói 'chị nhầm'. Điểm chuyển: bạn kéo chồng rảo bước. Gợi cảm tinh tế: Huyền đèn đỏ ôm eo giữa phố ngày, phẩm giá. Cấm lặp: không người đi đường chỉ trỏ phóng đại.
- **Chiến lược hình:** Counterpoint: bạn áo gấm sáng vs Huyền đứng lại giữa phố; supplement vòng ngọc bạn đối túi nhỏ Huyền ôm.
- **Establishing slide:** Toàn cảnh phố Hà Nội chiều nắng vàng, người qua lại — 3s.
- **Grid 3 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T198, T199]: ★ Huyền chạm mặt bạn gái cũ áo gấm vòng ngọc tay trong tay chồng; hai người sững lại.
  - G2 [T200]: Cận Huyền mỉm cười buồn đẹp mắt khô: 'Vâng, chị nhầm.'
  - G3 [T201]: Bạn kéo chồng rảo bước xa dần; Huyền đứng lại giữa phố ôm túi nhỏ nhìn theo.
- **Mute test:** Tắt tiếng: bạn cũ quay đi, Huyền nhận mình là người lạ — xa lánh hoàn tất.
- **Chuyển cảnh / vật chứng nối:** Bóng bạn xa dần nối đáy rương áo trắng cảnh 51.

## Cảnh 51 — Nhớ Nàng Thơ (T202, T203)

- **Phân tích (đạo diễn ngược):** Câu hỏi: áo dài trắng còn giữ thì Nàng Thơ còn không? Huyền mở đáy rương, áp áo ngả vàng thơm long não vào ngực; nhớ lớp học, cột điện, sách sờn gáy. Điểm chuyển: 'mặc không vừa nữa, vứt thì không nỡ', mắt ướt nhưng phẩm giá. Cấm lặp: không hồi tưởng ngọt dài; vật chứng áo trắng gánh ký ức.
- **Chiến lược hình:** Supplement chuỗi vật chứng trong một khung: áo trắng, bóng cột điện và sách mờ hậu cảnh; counterpoint áo học trò vs dáng đèn đỏ hiện tại.
- **Establishing slide:** Toàn cảnh phòng nhỏ, rương mở, áo trắng gấp đáy rương — 3s.
- **Grid 2 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T202]: ★ Huyền giai đoạn 5 quỳ bên rương, áp áo dài trắng ngả vàng vào ngực, mắt khô rồi ướt nhẹ.
  - G2 [T203]: Cận áo trắng trên tay và nụ cười tự trào của Huyền; cột điện/sách chỉ là bóng mờ xa.
- **Mute test:** Tắt tiếng: áo trắng cũ áp vào ngực người đàn bà đèn đỏ — Nàng Thơ không mặc vừa nữa.
- **Chuyển cảnh / vật chứng nối:** Áo trắng gấp lại nối đèn dầu viết vở cảnh 52; cuốn vở thành vật chứng chính cuối phim.

## Cảnh 52 — Cuốn vở bắt đầu (T204, T205)

- **Phân tích (đạo diễn ngược):** Câu hỏi: viết tên thật lần này để làm gì khi ngoài kia không ai gọi nữa? Huyền lật trang trắng đầu vở viết lại đời mình theo thứ tự, gạt dòng rời rạc cũ. Điểm chuyển: dòng đầu tiên chữ rõ không run. Cấm lặp: không chữ đọc được trong master; nét bút và trang trắng đủ.
- **Chiến lược hình:** Supplement: trang trắng đầu vở đối dòng rời rạc cũ bị gạt sang; counterpoint mưa mái tôn vs ngòi bút yên.
- **Establishing slide:** Toàn cảnh phòng nhỏ đêm mưa, đèn dầu leo lét, bàn viết — 3s.
- **Grid 2 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T204]: ★ Huyền bên đèn dầu lật trang trắng tinh đầu cuốn vở sờn gáy, dòng cũ gạt sang một bên.
  - G2 [T205]: Cận tay viết dòng đầu tiên, chữ thành nét mực không đọc được, tay không run; mặt Huyền điềm tĩnh hậu cảnh.
- **Mute test:** Tắt tiếng: trang trắng, nét bút đầu tiên không run — cô tự viết lại đời mình.
- **Chuyển cảnh / vật chứng nối:** Nét bút nối mười bảy đêm viết cảnh 53.

## Cảnh 53 — Viết để cảnh tỉnh (T206, T207, T208, T209)

- **Phân tích (đạo diễn ngược):** Câu hỏi: cuốn vở cảnh tỉnh ai — cô gái, cha mẹ, hay cả hai? Huyền viết 'cứ hỏi' và 'nghe con nói hết một câu'; bà chủ ghi tiền dầu vào sổ. Điểm chuyển: sự thật không ai mua/xóa được. Cấm lặp: không minh họa cô gái/cha mẹ đọc vở; đèn dầu và sổ nợ đối nhau.
- **Chiến lược hình:** Counterpoint: trang giấy sự thật vs sổ nợ tiền dầu; supplement mười bảy đêm bằng đèn dầu thấp dần.
- **Establishing slide:** Toàn cảnh bàn viết đêm, đèn dầu, cuốn vở dày dần — 3s.
- **Grid 3 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T206, T207]: ★ Huyền viết dưới đèn dầu, mắt khô quyết, trang vở đầy nét mực không chữ.
  - G2 [T208]: Đèn dầu thấp dần qua nhiều đêm; sổ nợ bà chủ thêm dòng tiền dầu ở mép khung.
  - G3 [T209]: Cuốn vở khép lại trên bàn, tay Huyền đặt lên bìa sờn gáy; đèn vẫn cháy.
- **Mute test:** Tắt tiếng: viết đêm này qua đêm khác, sổ nợ vẫn ghi — sự thật giữ được trên giấy.
- **Chuyển cảnh / vật chứng nối:** Vở khép nối trao vở khung mở cảnh 54.

## Cảnh 54 — Quay lại khung mở (T210)

- **Phân tích (đạo diễn ngược):** Câu hỏi: cuốn vở trao tay người kể có đổi được cách đời nhìn cô? Quay lại khung mở: Huyền áo ôm eo son đỏ mắt khô thẳng, tay run mắt không khóc; Quý mũ cầm tay. Điểm chuyển: vở đổi chủ. Cấm lặp: không lặp nguyên bố cục cảnh 01; gần hơn, ấm hơn, đã hiểu.
- **Chiến lược hình:** Supplement: vở trao tay cận; counterpoint tay run vs mắt khô.
- **Establishing slide:** Toàn cảnh phòng đèn đỏ như cảnh 01–02 nhưng camera gần hơn, ba người quanh bàn — 3s.
- **Grid 1 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T210]: ★ Huyền đặt cuốn vở sờn gáy thẳng vào tay người kể; Quý bên cạnh mũ cầm trong tay, không nói.
- **Mute test:** Tắt tiếng: vở trao tay, mũ cầm tay — câu chuyện đổi người giữ.
- **Chuyển cảnh / vật chứng nối:** Tay trao vở nối lời gửi lại cảnh 55.

## Cảnh 55 — Lời Huyền gửi lại (T211, T212, T213)

- **Phân tích (đạo diễn ngược):** Câu hỏi: đừng thương hại, chỉ kể cho đúng — người kể có làm được? Huyền muốn sự thật kể cả chỗ mình sai, giấu sợ bị sửa thành ngoan lần nữa. Điểm chuyển: 'sửa giúp là lại dạy tôi phải ngoan'. Cấm lặp: không nước mắt, không ôm an ủi.
- **Chiến lược hình:** Counterpoint: giọng khàn dứt khoát vs tay người kể ôm vở; supplement ánh mắt thẳng vào camera nhẹ phá tường.
- **Establishing slide:** Toàn cảnh phòng đèn đỏ, Huyền đối diện người kể, Quý mép khung — 2s.
- **Grid 2 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T211, T212]: ★ Cận Huyền giai đoạn 5 nhìn thẳng người kể, mắt khô, son đỏ, phẩm giá.
  - G2 [T213]: Huyền lắc đầu rất nhẹ, tay chặn cuốn vở như chặn sửa chữa; người kể gật đầu.
- **Mute test:** Tắt tiếng: ánh mắt thẳng, tay chặn vở — kể đúng, đừng sửa giúp.
- **Chuyển cảnh / vật chứng nối:** Ánh mắt Huyền chuyển sang Quý cảnh 56. VÙNG KHÔNG ĐÙA/KHÔNG SEXY.

## Cảnh 56 — Quý lặng người (T214, T215, T216)

- **Phân tích (đạo diễn ngược):** VÙNG KHÔNG ĐÙA/KHÔNG SEXY. Câu hỏi: yêu Nàng Thơ trong thơ có phải yêu Huyền? Quý thú nhận chưa từng hỏi cô nghĩ gì; Huyền dịu lại: muộn còn hơn không bao giờ. Điểm chuyển: ánh mắt dịu. Cấm lặp: không thơ tám khổ minh họa, không ôm hôn hòa giải rẻ.
- **Chiến lược hình:** Counterpoint: Quý cúi đầu mũ trong tay vs Huyền ngẩng thẳng; supplement khoảng cách hai người thu hẹp bằng ánh mắt, không chạm.
- **Establishing slide:** Toàn cảnh phòng đèn đỏ, Quý và Huyền hai phía bàn, vở ở giữa phía người kể — 3s.
- **Grid 2 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T214, T215]: ★ Quý cúi đầu giọng nghẹn, mũ cầm tay, không dám nhìn thẳng.
  - G2 [T216]: Huyền nhìn Quý, ánh mắt dịu lại một chút, mắt khô, nụ cười rất nhẹ buồn.
- **Mute test:** Tắt tiếng: chàng trai cúi đầu, người đàn bà dịu mắt — lời xin lỗi muộn được nhận, không xóa được gì.
- **Chuyển cảnh / vật chứng nối:** Quý lặng nối người kể khép vở ra về cảnh 57; mũ ở lại dưới đất.

## Cảnh 57 — Người kể khép vở (T217)

- **Phân tích (đạo diễn ngược):** Câu hỏi: ôm cuốn vở nặng như một đời người rồi đi đâu? Quý không nhặt mũ; hai người lẳng lặng bước ra. Điểm chuyển: im lặng thay lời tạm biệt. Cấm lặp: không ngoái nhìn dài melodrama.
- **Chiến lược hình:** Supplement: mũ phớt dưới đất vật chứng bỏ lại; counterpoint vở ôm hai tay vs tay trống của Quý.
- **Establishing slide:** Toàn cảnh phòng đèn đỏ, cửa mở ra phố đêm — 2s.
- **Grid 1 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T217]: ★ Người kể ôm vở bằng hai tay, Quý đứng lặng mũ dưới đất; hai người bước ra, Huyền ở lại hậu cảnh thẳng dáng.
- **Mute test:** Tắt tiếng: vở được ôm đi, mũ bỏ lại — người kể mang theo đời cô.
- **Chuyển cảnh / vật chứng nối:** Cửa gỗ khép nối đêm mưa phố vắng cảnh 58.

## Cảnh 58 — Đêm mưa phố vắng (T218)

- **Phân tích (đạo diễn ngược):** Câu hỏi: Huyền ở lại bên trong với cái tên không ai gọi nữa thì sao? Đèn đỏ hắt mặt đường ướt, mưa đều, then cài khô khốc. Điểm chuyển: cửa khép hẳn. Cấm lặp: không Huyền khóc sau cửa; bóng dáng thẳng sau rèm đủ.
- **Chiến lược hình:** Withhold mặt Huyền: chỉ bóng sau rèm/cửa; supplement vệt đèn đỏ trên đường ướt nối cảnh 01.
- **Establishing slide:** Toàn cảnh phố đêm mưa, cửa gỗ khép, đèn đỏ hắt đường ướt — 4s.
- **Grid 1 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T218]: ★ Cửa gỗ khép sau lưng hai người; bóng Huyền thẳng sau rèm sáng đỏ, không cử động.
- **Mute test:** Tắt tiếng: cửa khép, đèn đỏ, bóng người ở lại — cô không được cứu, chỉ được kể đúng.
- **Chuyển cảnh / vật chứng nối:** Vệt đèn đỏ mờ thành đèn dầu nhà người kể cảnh 59.

## Cảnh 59 — Trang vở cuối (T219, T220)

- **Phân tích (đạo diễn ngược):** Câu hỏi: dòng cuối bìa sau dặn gì người đọc? 'Kể từ đầu, đừng cắt đoạn giữa' echo T010. Điểm chuyển: mực nhòe một góc. Cấm lặp: không chữ đọc được; nét mực nghiêng và tay người kể dừng lại đủ.
- **Chiến lược hình:** Supplement: bìa sau vở và mực nhòe; counterpoint nhà người kể yên vs đời Huyền vừa đọc.
- **Establishing slide:** Toàn cảnh nhà người kể đêm, đèn dầu, bàn viết — 2s.
- **Grid 1 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T219, T220]: ★ Người kể mở tới bìa sau cuốn vở sờn gáy, dòng mực nghiêng nhòe một góc, tay dừng rất lâu.
- **Mute test:** Tắt tiếng: dòng cuối, tay dừng — lời dặn echo mở đầu.
- **Chuyển cảnh / vật chứng nối:** Đèn dầu tắt dần thành bình minh cảnh 60.

## Cảnh 60 — Bình minh Hà Nội (T221)

- **Phân tích (đạo diễn ngược):** Câu hỏi: bình minh Hà Nội sạch sẽ bận rộn có xóa được đêm qua? Phố hửng sáng, sương hồ, xe kéo, hàng phở; hai người đi ngược dòng lương thiện. Điểm chuyển: đi ngược dòng. Cấm lặp: không bình minh hy vọng rẻ; sáng mà lạnh.
- **Chiến lược hình:** Counterpoint: dòng người lương thiện xuôi phố vs hai người đi ngược ôm vở; supplement sương hồ và khói phở.
- **Establishing slide:** Toàn cảnh Hà Nội bình minh, mặt hồ sương mỏng, phố bắt đầu đông — 4s.
- **Grid 1 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T221]: ★ Hai người ôm vở đi ngược dòng phố sáng; hàng phở bốc khói, xe kéo lóc cóc hậu cảnh.
- **Mute test:** Tắt tiếng: phố sáng bận rộn, hai người đi ngược — đêm qua không bị xóa.
- **Chuyển cảnh / vật chứng nối:** Dòng phố sáng mờ thành bốn vật chứng đúc kết cảnh 61.

## Cảnh 61 — Thẻ đúc kết (T222, T223, T224, T225, T226)

- **Phân tích (đạo diễn ngược):** Câu hỏi: vậy lỗi ở ai? Bốn chặng khép vòng tròn: trẻ hỏi không ai đáp, gái ngoan không ai dạy sống, vợ bị đẩy tiếp khách, đàn bà khóa bằng sổ nợ. Điểm chuyển: câu hỏi để lại cho bạn, echo 'đừng kết tội'. Cấm lặp: không thẻ chữ đúc kết trong master; bốn vật chứng nói thay.
- **Chiến lược hình:** Supplement bốn vật chứng nối cảnh: trang vở trắng, áo dài trắng, rèm, sổ nợ — mỗi chặng một vật, không chữ.
- **Establishing slide:** Toàn cảnh bàn người kể, cuốn vở mở, ánh sáng sớm — 3s.
- **Grid 3 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T222, T223]: ★ Bốn vật chứng quanh cuốn vở: trang trắng, áo trắng gấp, mảnh rèm, sổ nợ khép.
  - G2 [T224, T225]: Camera chậm qua từng vật chứng; bóng Huyền các giai đoạn mờ xa, mắt khô phẩm giá.
  - G3 [T226]: Cuốn vở khép lại, tay người kể đặt lên bìa; ánh sáng sớm giữ khung.
- **Mute test:** Tắt tiếng: bốn vật chứng quanh cuốn vở khép lại — vòng tròn đời Huyền, câu hỏi còn mở.
- **Chuyển cảnh / vật chứng nối:** Vở khép nối thẻ câu hỏi khán giả cảnh 62 (overlay chữ ngoài master).

## Cảnh 62 — Hỏi khán giả (T227, T228, T229)

- **Phân tích (đạo diễn ngược):** Câu hỏi: chỉ một người làm khác đi thì ai, khoảnh khắc nào? Mẹ trả lời, cha không ép gả, Kim không kéo ghế, Huyền không qua cửa đêm mưa — bốn ngã rẽ. Điểm chuyển: mời bình luận, kể cả nghĩ lỗi một phần ở Huyền. Cấm lặp: không minh họa bốn ngã rẽ thành montage mới; bốn vật chứng nhỏ nhắc lại.
- **Chiến lược hình:** Supplement: bốn vật chứng ngã rẽ (kim khâu, cổng nhà, ghế/rèm, cửa đêm mưa) tĩnh quanh vở; overlay câu hỏi ngoài master nếu cần.
- **Establishing slide:** Toàn cảnh bàn vở sáng sớm, bốn vật chứng nhỏ — 3s.
- **Grid 2 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T227, T228]: ★ Cuốn vở giữa khung, bốn vật chứng ngã rẽ quanh: kim khâu, chìa khóa cổng, mảnh rèm, vệt sáng cửa.
  - G2 [T229]: Camera lùi, vở nhỏ dần, khoảng trống phía trước dành khán giả trả lời.
- **Mute test:** Tắt tiếng: vở và bốn ngã rẽ, khoảng trống chờ — câu hỏi trao khán giả.
- **Chuyển cảnh / vật chứng nối:** Khoảng trống nối phố series cảnh 63.

## Cảnh 63 — Tease series (T230, T231)

- **Phân tích (đạo diễn ngược):** CẬP NHẬT: bỏ tên kênh. Câu hỏi: hẹn tác phẩm văn học Việt tiếp theo bằng lời hứa gì? Kể lại cho đúng, không tô hồng, không kết tội vội. Điểm chuyển: ấm mời, không lấn bi kịch. Cấm lặp: KHÔNG tên kênh, không logo, không chữ trong master; overlay series ngoài master nếu owner duyệt.
- **Chiến lược hình:** Supplement: phố Hà Nội sáng và cuốn vở khép trên tay người kể bước đi; withhold mọi thương hiệu.
- **Establishing slide:** Toàn cảnh phố Hà Nội sáng, nhà ống cửa chớp, người kể ôm vở bước xa — 3s.
- **Grid 1 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T230, T231]: ★ Người kể ôm vở bước dọc phố sáng, Quý bên cạnh; không tên kênh, không logo, không chữ.
- **Mute test:** Tắt tiếng: hai người mang vở đi trong phố sáng — hẹn kể tiếp cho đúng.
- **Chuyển cảnh / vật chứng nối:** Phố sáng mờ thành nền credits cảnh 64.

## Cảnh 64 — Credits (T232)

- **Phân tích (đạo diễn ngược):** Câu hỏi: ghi công nguồn thế nào cho đúng? Kể lại theo Làm Đĩ Vũ Trọng Phụng 1936/1939, cảm ơn đọc hết cùng Huyền. Điểm chuyển: khép vòng vở. Cấm lặp: master không chữ; credits là overlay ngoài master.
- **Chiến lược hình:** Supplement: cuốn vở sờn gáy khép trên bàn, đèn dầu tắt, sáng sớm; overlay credits ngoài master.
- **Establishing slide:** Toàn cảnh bàn viết sáng sớm, cuốn vở khép, áo trắng gấp xa — 3s.
- **Grid 1 panel** (★ = panel cảm xúc lớn nhất):
  - G1 [T232]: ★ Cuốn vở sờn gáy khép giữa khung, tay người kể rút khỏi bìa; overlay credits ngoài master.
- **Mute test:** Tắt tiếng: vở khép, tay rút — câu chuyện đã được đọc hết.
- **Chuyển cảnh / vật chứng nối:** Kết phim; vật chứng vở khép vòng với cảnh 02.

---

## Bảng khớp kịch bản (script-match) — mọi T-ID, panel/cue

Bảng này sinh cơ học từ `05_SCRIPT.md` đối chiếu cue panel ở trên: 64/64 cảnh, 236/236 T-ID xuất hiện ít nhất một lần, đúng thứ tự, không trùng, không thiếu. Panel mở tại T-ID đầu của ô và giữ qua các T-ID còn lại trong ô.

| Cảnh | Panel | T-ID mở/giữ panel |
|---|---|---|
| 01 | G1 | T001, T002 |
| 01 | G2 | T003, T004 |
| 02 | G1 | T005, T006 |
| 02 | G2 | T007 |
| 02 | G3 | T008, T009 |
| 03 | G1 | T010, T011 |
| 03 | G2 | T012, T013 |
| 03 | G3 | T014, T015, T016 |
| 04 | G1 | T017, T018 |
| 04 | G2 | T019 |
| 04 | G3 | T020 |
| 05 | G1 | T021, T022 |
| 05 | G2 | T023 |
| 05 | G3 | T024, T025, T026, T027 |
| 06 | G1 | T028, T029 |
| 06 | G2 | T030 |
| 07 | G1 | T031 |
| 07 | G2 | T032, T033 |
| 08 | G1 | T034, T035 |
| 08 | G2 | T036 |
| 08 | G3 | T037, T038, T039 |
| 09 | G1 | T040 |
| 09 | G2 | T041 |
| 09 | G3 | T042 |
| 10 | G1 | T043 |
| 10 | G2 | T044 |
| 11 | G1 | T045, T046, T047, T048 |
| 11 | G2 | T049, T050 |
| 11 | G3 | T051, T052 |
| 12 | G1 | T053 |
| 12 | G2 | T054, T055 |
| 12 | G3 | T056 |
| 13 | G1 | T057, T058 |
| 13 | G2 | T059 |
| 13 | G3 | T060, T061 |
| 14 | G1 | T062, T063, T064 |
| 14 | G2 | T065, T066 |
| 14 | G3 | T067, T068 |
| 15 | G1 | T069 |
| 15 | G2 | T070 |
| 16 | G1 | T071 |
| 16 | G2 | T072 |
| 16 | G3 | T073 |
| 17 | G1 | T074 |
| 17 | G2 | T075, T076 |
| 18 | G1 | T077, T078 |
| 18 | G2 | T079, T080, T081 |
| 18 | G3 | T082 |
| 19 | G1 | T083, T084 |
| 19 | G2 | T085 |
| 19 | G3 | T086, T087, T088, T089, T090 |
| 19 | G4 | T091, T092 |
| 20 | G1 | T093 |
| 20 | G2 | T094 |
| 20 | G3 | T095 |
| 20 | G4 | T096 |
| 21 | G1 | T097 |
| 21 | G2 | T098 |
| 21 | G3 | T099, T100 |
| 22 | G1 | T101 |
| 22 | G2 | T102 |
| 23 | G1 | T103, T104 |
| 23 | G2 | T105, T106 |
| 24 | G1 | T107, T108 |
| 24 | G2 | T109, T110 |
| 25 | G1 | T111, T112 |
| 25 | G2 | T113 |
| 26 | G1 | T114, T115 |
| 26 | G2 | T116 |
| 27 | G1 | T117, T118 |
| 27 | G2 | T119, T120 |
| 27 | G3 | T121 |
| 28 | G1 | T122, T123 |
| 28 | G2 | T124, T125, T126 |
| 28 | G3 | T127, T128 |
| 29 | G1 | T129, T130 |
| 29 | G2 | T131 |
| 30 | G1 | T132 |
| 30 | G2 | T133, T134 |
| 31 | G1 | T135 |
| 31 | G2 | T135.1, T135.2 |
| 31 | G3 | T136, T137 |
| 31 | G4 | T138 |
| 32 | G1 | T139, T140 |
| 32 | G2 | T141, T142 |
| 32 | G3 | T142.1 |
| 32 | G4 | T143, T144 |
| 33 | G1 | T145 |
| 33 | G2 | T146 |
| 34 | G1 | T147 |
| 34 | G2 | T148 |
| 34 | G3 | T149 |
| 35 | G1 | T150 |
| 35 | G2 | T151, T152 |
| 36 | G1 | T153, T154 |
| 36 | G2 | T155, T156 |
| 37 | G1 | T157 |
| 37 | G2 | T158 |
| 38 | G1 | T159 |
| 38 | G2 | T160 |
| 38 | G3 | T161 |
| 39 | G1 | T162 |
| 39 | G2 | T163 |
| 40 | G1 | T164 |
| 40 | G2 | T165 |
| 40 | G3 | T166 |
| 41 | G1 | T167 |
| 41 | G2 | T168, T169 |
| 41 | G3 | T170 |
| 42 | G1 | T171 |
| 42 | G2 | T172 |
| 43 | G1 | T173, T174 |
| 43 | G2 | T175 |
| 43 | G3 | T176, T177, T178 |
| 44 | G1 | T179 |
| 44 | G2 | T180 |
| 44 | G3 | T180.1 |
| 44 | G4 | T181, T182 |
| 44 | G5 | T183 |
| 45 | G1 | T184 |
| 46 | G1 | T185 |
| 46 | G2 | T186, T187 |
| 46 | G3 | T188, T189 |
| 47 | G1 | T190 |
| 47 | G2 | T191 |
| 47 | G3 | T192 |
| 48 | G1 | T193 |
| 48 | G2 | T194 |
| 49 | G1 | T195 |
| 49 | G2 | T196 |
| 49 | G3 | T197 |
| 50 | G1 | T198, T199 |
| 50 | G2 | T200 |
| 50 | G3 | T201 |
| 51 | G1 | T202 |
| 51 | G2 | T203 |
| 52 | G1 | T204 |
| 52 | G2 | T205 |
| 53 | G1 | T206, T207 |
| 53 | G2 | T208 |
| 53 | G3 | T209 |
| 54 | G1 | T210 |
| 55 | G1 | T211, T212 |
| 55 | G2 | T213 |
| 56 | G1 | T214, T215 |
| 56 | G2 | T216 |
| 57 | G1 | T217 |
| 58 | G1 | T218 |
| 59 | G1 | T219, T220 |
| 60 | G1 | T221 |
| 61 | G1 | T222, T223 |
| 61 | G2 | T224, T225 |
| 61 | G3 | T226 |
| 62 | G1 | T227, T228 |
| 62 | G2 | T229 |
| 63 | G1 | T230, T231 |
| 64 | G1 | T232 |

## Kiểm chứng đồng bộ

- Số cảnh: **64/64** (Cảnh 01–64), mỗi cảnh có phân tích đạo diễn ngược, chiến lược supplement/counterpoint/withhold, establishing slide toàn cảnh 2–4s, grid theo chuyển cảm xúc với panel ★ lớn nhất, mute test, chuyển cảnh/vật chứng nối.
- Tổng panel ý đồ tham chiếu: **157 panel** cho 236 câu — không một câu một ô, **không dùng gen/crop**; nguồn gen duy nhất là comic 69 trang/187 grid.
- Bảng khớp kịch bản: **236/236 T-ID** (`T001–T232` + `T135.1`, `T135.2`, `T142.1`, `T180.1`) xuất hiện đúng một lần trong cue panel, đúng cảnh, đúng thứ tự kịch bản (kiểm cơ học khi sinh file, assert dừng nếu lệch).
- Cập nhật đã vào hình: cảnh 34 chờ tha thứ, cảnh 44 T180.1 bà chủ trả lời thay mẹ, cảnh 49 mệt mỏi không bệnh, cảnh 63 bỏ tên kênh.
- Khóa an toàn đã ghi từng vùng: gợi cảm tinh tế 01, 02, 09–12, 14–16, 25–30, 43–48; học trò 03–08 trong trẻo tuyệt đối; không đùa/không sexy 20, 21, 42, 45, 56.
- Chưa làm theo bản này: gen ảnh, gen giọng, animatic, push. Chờ owner duyệt storyboard (cổng HG-2 sau review độc lập).

> **Rule trang phục ngữ cảnh (owner 2026-12-23):** Ở nhà phụ nữ mặc áo cánh/bà ba quần lụa tóc vấn; áo dài chỉ ra phố, tiếp khách, lễ cưới, sân khấu đèn đỏ. Huyền tân thời ra phố áo dài ôm eo, ở nhà áo cánh trừ vừa đi phố về.

---

## Phụ lục — Đoạn kết / Epilogue sau Cảnh 64 (không tính vào 64 cảnh/236 câu)

Đặc tả đầy đủ: `05_SCRIPT.md` mục "Đoạn kết (Epilogue)" và
`produce/VP-905_vi/ENDING.md`. Tóm tắt khóa hình cho người dựng:

- 60s theo nhạc PC BGM-39, full-bleed, lật ngược hiện tại → phố đèn đỏ →
  lấy chồng → tân thời → áo trắng; insert vật chứng 2s xen giữa (nhật ký,
  sổ nợ, nhẫn + hoa héo, tay vịn ghế); áo trắng giữ 9,5s; giây 50 của nhạc
  chuyển màn đen 10s; chữ kết + credits trên đen.
- Năm chân dung VA-2009…2013 căn đồng bộ landmark mắt/cằm/đỉnh đầu về cùng
  đường mắt, cùng chiều cao đầu, cùng tâm mặt; push/pull neo điểm mắt, drift
  tối đa ±5px ở 854×480 (tỉ lệ theo chiều rộng khung khi render 1080p).
  Chỉ crop/scale/align, không gen lại mặt.
- Chân dung feather-blend trên bối cảnh cùng giai đoạn VA-2014…2018, parallax
  hai lớp ngược hướng, tiền cảnh mờ riêng từng thời kỳ, grain/vignette nhẹ,
  letterbox vào/ra mềm. Không panel giấy kem, không khung viền, không split.
- Chữ nguyên văn từng giai đoạn ở `05_SCRIPT.md`; serif nghiêng mảnh góc dưới
  trái vùng tối, không plate, không che mặt.
- Thẻ credits UI-922 của Cảnh 64 bị gỡ khỏi timeline khi gắn đoạn kết để
  credits chỉ xuất hiện một lần ở màn đen cuối.
- **Hệ trình bày toàn phim (owner chốt 2026-12-24): VP-906 điện ảnh** —
  full-bleed, camera theo job từng beat, tiền cảnh mờ/parallax theo địa
  điểm, flicker ánh sáng, grade hổ phách–teal/grain/vignette/letterbox,
  dissolve/fade-black, typography chương tối giản, phụ đề soft; vùng lặng
  SC20/21/42/45/56 quiet-hold. Hệ UI giấy kem/panel truyện tranh của VP-905
  là fallback. Storyboard này vẫn là ý đồ panel tham chiếu; presentation
  phát hành theo `produce/VP-906_vi/README-CINEMATIC-VP906.md`.
