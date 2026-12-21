# 05b — Hồ sơ Sản xuất Giọng đọc · Làm Đĩ (Single-Stream · Audio Tags)

- **Video:** Làm Đĩ (`lam-di-vu-trong-phung`), bản dài 16:9, tiếng Việt
- **Ngày lập:** 2026-12-21
- **Trạng thái:** 🟡 Draft. **Chưa sinh âm thanh nào**; chi tiền tạo giọng cần owner duyệt.
- **Kịch bản đối chiếu:** [05_SCRIPT.md](05_SCRIPT.md) Rev 2, đồng bộ 1:1 mọi `T-ID`
- **Nhật ký meme:** chưa làm

---

## 1. Cấu hình giọng

- **Kiểu kể:** K2, nhiều giọng, mỗi vai một giọng khóa cho cả tập (rules/01 §4).
- **Model:** `eleven_v4`, `language_code="vi"`, mỗi câu một tệp (D-212).
- **Thông số đề xuất:** `stability=0.42`, `similarity_boost=0.78`; không gửi `style`, `speed`, SSML.
- **Audio Tags dùng:** chuckles, confident, confused, conversational, curious, dryly, excited, measured, mischievously, sad, sarcastic, sober, surprised, thoughtful, warmly.
- **Voice ID:** chưa chốt cho vai nào. Owner chọn sau khi nghe mẫu.

| Vai | Chất giọng cần tìm | Màu phụ đề | Voice ID |
| :--- | :--- | :--- | :--- |
| NGƯỜI DẪN | nam trầm, kể phóng sự, deadpan, nhịp nhanh | trắng, nhấn vàng | Chưa chốt |
| HUYỀN | nữ, trong trẻo ở đầu, khàn mệt về cuối | hồng | Chưa chốt |
| QUÝ | nam, ngập ngừng | xanh dương | Chưa chốt |
| LƯU | nam trẻ, chân thành, nói nhỏ nhẹ | xanh lá | Chưa chốt |
| KIM | nam, tự mãn, lạnh khi giận | cam | Chưa chốt |
| TÂN | nam, ngọt, trơn tru | tím | Chưa chốt |
| CHA HUYỀN | nam trung niên, gia trưởng | nâu | Chưa chốt |
| MẸ HUYỀN | nữ trung niên, lễ giáo | xám | Chưa chốt |
| BÀ CHỦ | nữ, thực dụng, đanh mà ngọt | đỏ | Chưa chốt |
| BẠN GÁI | nữ tân thời, lanh | xanh ngọc | Chưa chốt |
| KHÁCH, NGƯỜI HẦU | vai phụ | xám nhạt | Chưa chốt |

### 1b. Chỉ đạo tổng thể
Người dẫn là bạn của Quý: hóm, khô, thương người, không giảng. Cười nảy ra từ tình huống. Cảnh 20, 21, 42, 45, 56 là vùng không đùa: giọng thẳng và chậm, không gắn thẻ cười. Nhạc không át lời.

---

## 2. Phát âm
- `Huyền`, `Quý`, `Lưu`, `Kim`, `Tân`: tên người, đọc đúng thanh điệu; nghe kiểm `Tân` ở cảnh 26 để không lẫn với “tân thời”.
- `Vũ Trọng Phụng`: đọc đủ ba tiếng, nghe kiểm ở câu cuối.
- `Ai`: là đại từ, không đọc như “AI”.

---

## 3. Ngắt nghỉ và chỉ đạo theo chặng
Khoảng nghỉ nằm ở `timeline.json`, không nằm trong tệp giọng. Đề xuất: 0,45 s giữa câu, 0,85 s cuối cảnh.

- **Mở khung (cảnh 01–02):** ý đồ gài câu hỏi; cảm xúc sững; người kể giữ bình tĩnh; nhịp gấp rồi hẫng; chuyển sang hồi tưởng ở cảnh 03.
- **Chặng 1 (03–09):** ý đồ cho thấy câu hỏi không ai đáp; ấm và hơi cà khịa; nhịp kể chuyện vặt; lắng ở cảnh 07.
- **Chặng 2 (10–21):** ý đồ để người nghe tin vào mối tình; sáng rồi chùng; đối đáp chậm ở cảnh 14; tắt đùa hẳn từ cảnh 19, không đùa ở 20–21.
- **Chặng 3 (22–41):** ý đồ lộ ra Huyền bị đem đổi chác; mỉa khô với Kim và Tân; dồn ở cảnh 32; nghiêm từ cảnh 33.
- **Chặng 4 và kết (42–64):** ý đồ để Huyền tự nói; trầm; châm biếm chỉ nhắm vào khách ở cảnh 46; cảnh 52–59 chậm; 62–64 ấm.

---

## 4. Kịch bản giọng theo cảnh

### `SC-01` — Mở khung — gặp lại · `T001–T004`
- **Diễn xuất:** Vào ngay, gấp, rồi hẫng ở chữ “Huyền”.
- **Âm thanh / nhịp cảnh:** tiếng phố đêm xa; lặng 0,6 s trước T003.

**`T001`** (`NGƯỜI DẪN`) -> `voice/T001_narrator_sc01.wav`
```text
Đêm ấy, Quý kéo tôi vào một nơi mà người tử tế chỉ dám đi ngang.
```

**`T002`** (`NGƯỜI DẪN`) -> `voice/T002_narrator_sc01.wav`
```text
Cửa mở. Mũ của nó rơi. Tay nó run.
```

**`T003`** (`QUÝ`) -> `voice/T003_quy_sc01.wav`
```text
[surprised] Huyền?
```

**`T004`** (`NGƯỜI DẪN`) -> `voice/T004_narrator_sc01.wav`
```text
[dryly] Nàng Thơ của cả trường, con gái ông phán, đang đứng sau cánh cửa đèn đỏ.
```

### `SC-02` — Thẻ câu hỏi · `T005–T008`
- **Diễn xuất:** Huyền cười nghề nghiệp, sắc mà mệt; Quý lúng túng.
- **Âm thanh / nhịp cảnh:** nhạc nền hạ thấp khi Huyền nói.

**`T005`** (`QUÝ`) -> `voice/T005_quy_sc02.wav`
```text
[confused] Là em thật sao? Sao em lại ở đây?
```

**`T006`** (`HUYỀN`) -> `voice/T006_huyen_sc02.wav`
```text
[dryly] Phấn son dày thế này mà anh còn nhận ra. Ngày xưa anh nhìn em kỹ quá đấy.
```

**`T007`** (`QUÝ`) -> `voice/T007_quy_sc02.wav`
```text
[sad] Ai làm em ra thế này?
```

**`T008`** (`NGƯỜI DẪN`) -> `voice/T008_narrator_sc02.wav`
```text
Huyền không trả lời. Cô vào trong, lấy ra một cuốn vở học trò đã sờn gáy.
```

### `SC-03` — Nàng Thơ trường học · `T009–T012`
- **Diễn xuất:** Ấm, hoài niệm, hơi cà khịa chính thằng bạn.
- **Âm thanh / nhịp cảnh:** tiếng trống trường xa.

**`T009`** (`NGƯỜI DẪN`) -> `voice/T009_narrator_sc03.wav`
```text
Muốn hiểu cuốn vở, phải quay về cái hồi Huyền còn mặc áo dài trắng.
```

**`T010`** (`NGƯỜI DẪN`) -> `voice/T010_narrator_sc03.wav`
```text
Lớp ấy có một Nàng Thơ và khoảng hai chục nhà thơ. Thằng Quý làm thơ hăng nhất.
```

**`T011`** (`QUÝ`) -> `voice/T011_quy_sc03.wav`
```text
[excited] Mày nhìn xem, cô ấy chấm mực thôi cũng ra một khổ thơ.
```

**`T012`** (`NGƯỜI DẪN`) -> `voice/T012_narrator_sc03.wav`
```text
[dryly] Khổ nỗi, Nàng Thơ chấm mực là để làm toán.
```

### `SC-04` — Nhà ông phán · `T013–T015`
- **Diễn xuất:** Tả nhà như đang dắt khách tham quan, deadpan.
- **Âm thanh / nhịp cảnh:** đồng hồ quả lắc.

**`T013`** (`NGƯỜI DẪN`) -> `voice/T013_narrator_sc04.wav`
```text
Nhà Huyền giàu. Ông phán làm việc cho Tây, vest thẳng như thước kẻ.
```

**`T014`** (`NGƯỜI DẪN`) -> `voice/T014_narrator_sc04.wav`
```text
[dryly] Trong nhà có một bà vợ cả giữ lễ giáo, và một bà vợ bé được cưng như khách quý.
```

**`T015`** (`NGƯỜI DẪN`) -> `voice/T015_narrator_sc04.wav`
```text
[sarcastic] Cổng treo đèn tân thời. Bên trong vẫn là nếp nhà từ đời cụ.
```

### `SC-05` — Câu hỏi bị gạt · `T016–T021`
- **Diễn xuất:** Huyền hỏi như hỏi bài; mẹ giật mình rồi nạt.
- **Âm thanh / nhịp cảnh:** tiếng chén đặt mạnh trước câu nạt của mẹ.

**`T016`** (`NGƯỜI DẪN`) -> `voice/T016_narrator_sc05.wav`
```text
Một buổi chiều, Huyền hỏi mẹ đúng cái câu cả nhà tránh.
```

**`T017`** (`HUYỀN`) -> `voice/T017_huyen_sc05.wav`
```text
[curious] Mẹ ơi, sao cha có hai vợ, còn mẹ chỉ có một chồng?
```

**`T018`** (`MẸ HUYỀN`) -> `voice/T018_me_sc05.wav`
```text
[surprised] Con gái con đứa! Hỏi những chuyện ấy làm gì?
```

**`T019`** (`HUYỀN`) -> `voice/T019_huyen_sc05.wav`
```text
Con chỉ muốn biết thôi. Thế mẹ có buồn không ạ?
```

**`T020`** (`MẸ HUYỀN`) -> `voice/T020_me_sc05.wav`
```text
Bao giờ lấy chồng khắc rõ. Vào buồng học bài!
```

**`T021`** (`NGƯỜI DẪN`) -> `voice/T021_narrator_sc05.wav`
```text
[dryly] Lấy chồng khắc rõ. Câu trả lời dùng được cho mọi câu hỏi, trừ câu hỏi đang hỏi.
```

### `SC-06` — Bạn bè bàn tán · `T022–T024`
- **Diễn xuất:** Nhịp nhanh, như kể chuyện vặt giờ ra chơi.
- **Âm thanh / nhịp cảnh:** tiếng sân trường.

**`T022`** (`NGƯỜI DẪN`) -> `voice/T022_narrator_sc06.wav`
```text
[mischievously] Người lớn không trả lời thì đã có hội đồng bạn học.
```

**`T023`** (`NGƯỜI DẪN`) -> `voice/T023_narrator_sc06.wav`
```text
Chuyện cưới xin, chuyện vợ cả vợ bé, đứa nào cũng nói chắc như đinh đóng cột.
```

**`T024`** (`NGƯỜI DẪN`) -> `voice/T024_narrator_sc06.wav`
```text
[chuckles] Trong đó, số đứa biết thật là không đứa nào.
```

### `SC-07` — Cấm đoán càng tò mò · `T025–T026`
- **Diễn xuất:** Chậm, thương cô bé, không đùa.
- **Âm thanh / nhịp cảnh:** tiếng lật trang.

**`T025`** (`NGƯỜI DẪN`) -> `voice/T025_narrator_sc07.wav`
```text
Đêm, Huyền lật hết sách trong nhà, tìm một lời giải cho chuyện của mẹ.
```

**`T026`** (`NGƯỜI DẪN`) -> `voice/T026_narrator_sc07.wav`
```text
Sách giáo khoa dạy cô tính diện tích hình thang. Chuyện nhà mình thì không cuốn nào dạy.
```

### `SC-08` — Hai mặt trong nhà · `T027–T031`
- **Diễn xuất:** Cha nghiêm, đều; người dẫn lạnh, ngắn.
- **Âm thanh / nhịp cảnh:** tiếng đũa dừng sau câu hỏi của Huyền.

**`T027`** (`NGƯỜI DẪN`) -> `voice/T027_narrator_sc08.wav`
```text
Sáng hôm ấy, ông phán vừa gắp cho bà hai, vừa dạy con gái.
```

**`T028`** (`CHA HUYỀN`) -> `voice/T028_cha_sc08.wav`
```text
Đàn bà con gái quý nhất là biết giữ lễ, biết nhường nhịn.
```

**`T029`** (`HUYỀN`) -> `voice/T029_huyen_sc08.wav`
```text
[curious] Thưa cha, thế đàn ông thì quý nhất là gì ạ?
```

**`T030`** (`CHA HUYỀN`) -> `voice/T030_cha_sc08.wav`
```text
Ăn đi.
```

**`T031`** (`NGƯỜI DẪN`) -> `voice/T031_narrator_sc08.wav`
```text
[dryly] Cả nhà ăn. Riêng câu hỏi của Huyền thì không ai đụng đũa.
```

### `SC-09` — Lễ giáo và tân thời va nhau · `T032–T034`
- **Diễn xuất:** Nhịp dồn như phố xá.
- **Âm thanh / nhịp cảnh:** tiếng phố, máy may.

**`T032`** (`NGƯỜI DẪN`) -> `voice/T032_narrator_sc09.wav`
```text
[excited] Rồi tân thời ập đến Hà Nội: áo dài ôm eo, giày cao gót, son đỏ, cà phê, khiêu vũ.
```

**`T033`** (`NGƯỜI DẪN`) -> `voice/T033_narrator_sc09.wav`
```text
Tạp chí Paris truyền tay nhau, giở đến nhàu cả góc.
```

**`T034`** (`NGƯỜI DẪN`) -> `voice/T034_narrator_sc09.wav`
```text
[sarcastic] Văn minh về đến nơi rồi. Hướng dẫn sử dụng thì chưa kèm theo.
```

### `SC-10` — Chặng 2 — Ra đời · `T035`
- **Diễn xuất:** Đọc thẻ chương, rõ, không đùa.
- **Âm thanh / nhịp cảnh:** một nhịp chuông xe kéo.

**`T035`** (`NGƯỜI DẪN`) -> `voice/T035_narrator_sc10.wav`
```text
[measured] Vài năm sau, Huyền đã là một thiếu nữ hai mươi tuổi, được phép ra phố.
```

### `SC-11` — Bạn gái tân thời · `T036–T041`
- **Diễn xuất:** Bạn gái lanh, cười giòn; Huyền vừa sợ vừa thích.
- **Âm thanh / nhịp cảnh:** tiếng thìa khuấy.

**`T036`** (`BẠN GÁI`) -> `voice/T036_bangai_sc11.wav`
```text
[excited] Huyền ơi, thời nay khác rồi! Đi khiêu vũ với tớ.
```

**`T037`** (`HUYỀN`) -> `voice/T037_huyen_sc11.wav`
```text
[curious] Mẹ tớ mà biết thì sao?
```

**`T038`** (`BẠN GÁI`) -> `voice/T038_bangai_sc11.wav`
```text
[mischievously] Thì đừng để biết. Cậu định ngồi nhà đến lúc thành bà cụ non à?
```

**`T039`** (`HUYỀN`) -> `voice/T039_huyen_sc11.wav`
```text
Tớ không biết nhảy.
```

**`T040`** (`BẠN GÁI`) -> `voice/T040_bangai_sc11.wav`
```text
Ai sinh ra đã biết. Cứ đi đã.
```

**`T041`** (`NGƯỜI DẪN`) -> `voice/T041_narrator_sc11.wav`
```text
Huyền nhìn đôi giày của bạn rất lâu. Rồi nhìn xuống đôi guốc của mình.
```

### `SC-12` — Đổi áo, đổi đời · `T042–T044`
- **Diễn xuất:** Vui, sáng, chen một nhịp tội cho Quý.
- **Âm thanh / nhịp cảnh:** nhạc khiêu vũ rất nhỏ.

**`T042`** (`NGƯỜI DẪN`) -> `voice/T042_narrator_sc12.wav`
```text
Áo mới, tóc mới, nụ cười cũng mới. Huyền soi gương và thấy một người mình muốn làm quen.
```

**`T043`** (`QUÝ`) -> `voice/T043_quy_sc12.wav`
```text
[sad] Cô ấy vừa đi qua mà không nhìn tao.
```

**`T044`** (`NGƯỜI DẪN`) -> `voice/T044_narrator_sc12.wav`
```text
[dryly] Quý ạ, mày đứng sau cái cột điện.
```

### `SC-13` — Lưu xuất hiện · `T045–T048`
- **Diễn xuất:** Kể hiền, hơi trêu cái nghèo văn chương.
- **Âm thanh / nhịp cảnh:** tiếng cổng mở.

**`T045`** (`NGƯỜI DẪN`) -> `voice/T045_narrator_sc13.wav`
```text
Rồi anh trai Huyền dẫn bạn học về chơi. Anh chàng tên Lưu, họ xa.
```

**`T046`** (`NGƯỜI DẪN`) -> `voice/T046_narrator_sc13.wav`
```text
[chuckles] Áo the, sách kẹp nách, nghèo một cách rất đúng kiểu nhà nho.
```

**`T047`** (`LƯU`) -> `voice/T047_luu_sc13.wav`
```text
Chào cô. Tôi chỉ ngồi đợi anh ấy một lát thôi.
```

**`T048`** (`NGƯỜI DẪN`) -> `voice/T048_narrator_sc13.wav`
```text
[dryly] Một lát ấy kéo sang tuần sau, rồi tuần sau nữa.
```

### `SC-14` — Gần gũi · `T049–T055`
- **Diễn xuất:** Hai người trẻ nói thật, ngập ngừng, không sến.
- **Âm thanh / nhịp cảnh:** dế đêm, rất khẽ.

**`T049`** (`NGƯỜI DẪN`) -> `voice/T049_narrator_sc14.wav`
```text
Họ nói chuyện thơ, chuyện sách, rồi đến chuyện mà hai người không định nói.
```

**`T050`** (`LƯU`) -> `voice/T050_luu_sc14.wav`
```text
Nếu nhà bắt cô lấy một người cô không thương thì sao?
```

**`T051`** (`HUYỀN`) -> `voice/T051_huyen_sc14.wav`
```text
Tôi trốn. Đi thật xa.
```

**`T052`** (`LƯU`) -> `voice/T052_luu_sc14.wav`
```text
Tôi không có ô tô, không có nhà lầu.
```

**`T053`** (`HUYỀN`) -> `voice/T053_huyen_sc14.wav`
```text
[curious] Thế anh có gì?
```

**`T054`** (`LƯU`) -> `voice/T054_luu_sc14.wav`
```text
Có một điều chắc: tôi không đem cô đổi lấy bất cứ thứ gì.
```

**`T055`** (`HUYỀN`) -> `voice/T055_huyen_sc14.wav`
```text
Vậy là hơn ô tô rồi.
```

### `SC-15` — Đêm không ngủ · `T056`
- **Diễn xuất:** Rất chậm, tiết chế. Không đùa.
- **Âm thanh / nhịp cảnh:** mưa; hạ hết nhạc.

**`T056`** (`NGƯỜI DẪN`) -> `voice/T056_narrator_sc15.wav`
```text
Một đêm mưa, nhà đi vắng cả. Hai người đã yêu nhau ngồi lại lâu hơn mọi hôm.
```

### `SC-16` — Vượt ranh giới · `T057–T058`
- **Diễn xuất:** Điềm tĩnh, tôn trọng nhân vật.
- **Âm thanh / nhịp cảnh:** lặng 1,0 s trước câu đầu cảnh.

**`T057`** (`NGƯỜI DẪN`) -> `voice/T057_narrator_sc16.wav`
```text
Chuyện đêm ấy là của hai người. Tôi không kể, vì cuốn vở cũng chỉ để trống nửa trang.
```

**`T058`** (`HUYỀN`) -> `voice/T058_huyen_sc16.wav`
```text
Anh Lưu này, mình phải tính chuyện thật thôi.
```

### `SC-17` — Giấu giếm · `T059–T061`
- **Diễn xuất:** Căng, câu ngắn.
- **Âm thanh / nhịp cảnh:** tiếng guốc ngoài hành lang.

**`T059`** (`NGƯỜI DẪN`) -> `voice/T059_narrator_sc17.wav`
```text
Từ đó là thư gấp trong sách, hẹn gặp ở góc phố, và giật mình mỗi khi có tiếng guốc.
```

**`T060`** (`MẸ HUYỀN`) -> `voice/T060_me_sc17.wav`
```text
[curious] Sách gì mà con đọc mãi một trang thế?
```

**`T061`** (`HUYỀN`) -> `voice/T061_huyen_sc17.wav`
```text
Dạ, trang này khó ạ.
```

### `SC-18` — Bàn trốn · `T062–T065`
- **Diễn xuất:** Hạ giọng bàn việc, vẫn rõ chữ, có hy vọng.
- **Âm thanh / nhịp cảnh:** còi tàu xa.

**`T062`** (`HUYỀN`) -> `voice/T062_huyen_sc18.wav`
```text
[excited] Em đếm rồi. Đủ hai vé, và ăn được một tháng.
```

**`T063`** (`LƯU`) -> `voice/T063_luu_sc18.wav`
```text
[curious] Em ăn một tháng, hay cả hai đứa ăn một tháng?
```

**`T064`** (`HUYỀN`) -> `voice/T064_huyen_sc18.wav`
```text
[chuckles] Cả hai, nếu anh ăn ít.
```

**`T065`** (`LƯU`) -> `voice/T065_luu_sc18.wav`
```text
Vậy thứ Bảy, chuyến sớm nhất.
```

### `SC-19` — Tin định hôn · `T066–T073`
- **Diễn xuất:** Cao trào đầu tiên. Cha gắt, Huyền nghẹn rồi bật.
- **Âm thanh / nhịp cảnh:** lặng 0,8 s sau câu hỏi của Huyền về mẹ.

**`T066`** (`NGƯỜI DẪN`) -> `voice/T066_narrator_sc19.wav`
```text
[measured] Thứ Năm, ông phán tuyên bố một việc đã quyết xong.
```

**`T067`** (`CHA HUYỀN`) -> `voice/T067_cha_sc19.wav`
```text
[confident] Cuối tháng này, con về làm dâu nhà cậu Kim.
```

**`T068`** (`HUYỀN`) -> `voice/T068_huyen_sc19.wav`
```text
[surprised] Cha, con chưa gặp người ta quá hai lần.
```

**`T069`** (`CHA HUYỀN`) -> `voice/T069_cha_sc19.wav`
```text
Nhà người ta giàu sang, có ô tô. Mày còn kén chọn cái gì?
```

**`T070`** (`HUYỀN`) -> `voice/T070_huyen_sc19.wav`
```text
[sad] Nhưng con không thương anh ấy.
```

**`T071`** (`CHA HUYỀN`) -> `voice/T071_cha_sc19.wav`
```text
[dryly] Lấy nhau rồi khắc thương. Mẹ mày ngày xưa cũng thế, có sao đâu.
```

**`T072`** (`HUYỀN`) -> `voice/T072_huyen_sc19.wav`
```text
Mẹ con có sao không, cha đã hỏi mẹ chưa?
```

**`T073`** (`NGƯỜI DẪN`) -> `voice/T073_narrator_sc19.wav`
```text
[sober] Cả nhà im. Bà mẹ cúi xuống, gấp đi gấp lại một góc khăn.
```

### `SC-20` — Lưu tuyệt vọng · `T074–T076`
- **Diễn xuất:** [NO-HUMOR] Chậm, thẳng, không tô vẽ.
- **Âm thanh / nhịp cảnh:** không nhạc; lặng 1,2 s sau tin dữ.

**`T074`** (`NGƯỜI DẪN`) -> `voice/T074_narrator_sc20.wav`
```text
[sober] Huyền viết thư giục Lưu đi ngay trong đêm. Thư đi rồi.
```

**`T075`** (`NGƯỜI DẪN`) -> `voice/T075_narrator_sc20.wav`
```text
Chiều hôm sau, người nhà báo tin: Lưu đã tự kết liễu đời mình.
```

**`T076`** (`NGƯỜI DẪN`) -> `voice/T076_narrator_sc20.wav`
```text
[sad] Lá thư của Huyền còn nằm trên bàn anh, chưa bóc.
```

### `SC-21` — Tang tóc lặng · `T077–T079`
- **Diễn xuất:** [NO-HUMOR] Đều, lạnh.
- **Âm thanh / nhịp cảnh:** tiếng kéo cắt vải.

**`T077`** (`NGƯỜI DẪN`) -> `voice/T077_narrator_sc21.wav`
```text
[sober] Huyền khóc đến khản tiếng. Ngoài phòng khách, thợ vẫn đo áo cưới.
```

**`T078`** (`MẸ HUYỀN`) -> `voice/T078_me_sc21.wav`
```text
[sad] Nín đi con. Họ hàng người ta đang nhìn.
```

**`T079`** (`HUYỀN`) -> `voice/T079_huyen_sc21.wav`
```text
Vâng. Con nín.
```

### `SC-22` — Chặng 3 — Lấy chồng · `T080`
- **Diễn xuất:** Đọc thẻ chương, rõ.
- **Âm thanh / nhịp cảnh:** một hồi pháo ngắn.

**`T080`** (`NGƯỜI DẪN`) -> `voice/T080_narrator_sc22.wav`
```text
Cuối tháng, đúng ngày ông phán chọn, Huyền lên xe hoa.
```

### `SC-23` — Đám cưới nhà giàu · `T081–T084`
- **Diễn xuất:** Khách rộn ràng đối lập Huyền trống rỗng.
- **Âm thanh / nhịp cảnh:** tiếng chúc tụng.

**`T081`** (`KHÁCH`) -> `voice/T081_khach_sc23.wav`
```text
[excited] Đẹp đôi quá! Cô dâu xinh, chú rể tân thời!
```

**`T082`** (`KIM`) -> `voice/T082_kim_sc23.wav`
```text
Cảm ơn các bác. Nhà em là phải chọn người đẹp nhất.
```

**`T083`** (`NGƯỜI DẪN`) -> `voice/T083_narrator_sc23.wav`
```text
[dryly] Anh cười như vừa mua được món đẹp nhất chợ.
```

**`T084`** (`NGƯỜI DẪN`) -> `voice/T084_narrator_sc23.wav`
```text
[sad] Còn cô dâu, suốt buổi, chỉ nhìn đúng một chỗ trên mặt đất.
```

### `SC-24` — Ở riêng như bà hoàng · `T085–T088`
- **Diễn xuất:** Mỉa nhẹ cái tiến bộ.
- **Âm thanh / nhịp cảnh:** tiếng quạt máy.

**`T085`** (`KIM`) -> `voice/T085_kim_sc24.wav`
```text
Ở riêng cho tự do. Có người hầu, em chẳng phải động tay việc gì.
```

**`T086`** (`HUYỀN`) -> `voice/T086_huyen_sc24.wav`
```text
[curious] Thế em làm gì cả ngày?
```

**`T087`** (`KIM`) -> `voice/T087_kim_sc24.wav`
```text
Làm đẹp. Tối đi với anh.
```

**`T088`** (`NGƯỜI DẪN`) -> `voice/T088_narrator_sc24.wav`
```text
[sarcastic] Công việc của cô từ nay là được ngắm.
```

### `SC-25` — Kim sùng Âu hóa · `T089–T090`
- **Diễn xuất:** Kim khoe; người dẫn chua.
- **Âm thanh / nhịp cảnh:** nhạc khiêu vũ.

**`T089`** (`KIM`) -> `voice/T089_kim_sc25.wav`
```text
[excited] Giới thiệu các anh, vợ tôi. Nhảy khéo, nói chuyện cũng khéo.
```

**`T090`** (`NGƯỜI DẪN`) -> `voice/T090_narrator_sc25.wav`
```text
[dryly] Anh giới thiệu vợ theo đúng thứ tự anh giới thiệu xe: dáng trước, máy sau.
```

### `SC-26` — Tân xuất hiện · `T091–T092`
- **Diễn xuất:** Giới thiệu nhân vật, sắc.
- **Âm thanh / nhịp cảnh:** nhạc hạ một nhịp.

**`T091`** (`TÂN`) -> `voice/T091_tan_sc26.wav`
```text
Lâu nay nghe tiếng bà Kim, giờ mới được gặp. Người ta kể vẫn còn thiếu.
```

**`T092`** (`NGƯỜI DẪN`) -> `voice/T092_narrator_sc26.wav`
```text
[mischievously] Ông Tân. Miệng ngọt như mía lùi, mắt tính nhẩm như bà hàng vàng.
```

### `SC-27` — Chồng đưa vợ ra giao thiệp · `T093–T096`
- **Diễn xuất:** Kim tính toán, tỉnh bơ.
- **Âm thanh / nhịp cảnh:** tiếng ly chạm.

**`T093`** (`KIM`) -> `voice/T093_kim_sc27.wav`
```text
Em tiếp ông Tân cho chu đáo. Mối làm ăn này anh cần.
```

**`T094`** (`HUYỀN`) -> `voice/T094_huyen_sc27.wav`
```text
[confused] Chu đáo là thế nào, anh?
```

**`T095`** (`KIM`) -> `voice/T095_kim_sc27.wav`
```text
[dryly] Cười nhiều vào. Đừng để khách buồn.
```

**`T096`** (`NGƯỜI DẪN`) -> `voice/T096_narrator_sc27.wav`
```text
Người đẩy cô ngồi cạnh ông Tân, đêm hôm ấy, là chồng cô.
```

### `SC-28` — Vụng trộm bắt đầu · `T097–T102`
- **Diễn xuất:** Tân trơn tru; Huyền nửa tin nửa ngờ.
- **Âm thanh / nhịp cảnh:** phố ngoài cửa kính.

**`T097`** (`TÂN`) -> `voice/T097_tan_sc28.wav`
```text
Ở cạnh tôi, em mới đúng là em. Anh ấy chỉ biết đem em ra khoe.
```

**`T098`** (`HUYỀN`) -> `voice/T098_huyen_sc28.wav`
```text
[curious] Câu này ông nói với mấy người rồi?
```

**`T099`** (`TÂN`) -> `voice/T099_tan_sc28.wav`
```text
[surprised] Trời đất, em là người đầu tiên!
```

**`T100`** (`HUYỀN`) -> `voice/T100_huyen_sc28.wav`
```text
[dryly] Đầu tiên trong tuần này?
```

**`T101`** (`TÂN`) -> `voice/T101_tan_sc28.wav`
```text
Đầu tiên mà tôi nói thật lòng. Tin tôi đi.
```

**`T102`** (`NGƯỜI DẪN`) -> `voice/T102_narrator_sc28.wav`
```text
Cô biết câu ấy nghe quen. Nhưng đã lâu lắm không ai hỏi cô đang buồn gì.
```

### `SC-29` — Kim khen vợ tân thời · `T103–T104`
- **Diễn xuất:** Deadpan, để khán giả tự cười.
- **Âm thanh / nhịp cảnh:** tiếng cười khách.

**`T103`** (`KIM`) -> `voice/T103_kim_sc29.wav`
```text
[excited] Vợ tôi tân thời lắm, giao thiệp rộng lắm!
```

**`T104`** (`NGƯỜI DẪN`) -> `voice/T104_narrator_sc29.wav`
```text
[dryly] Rộng thật.
```

### `SC-30` — Say men tự do · `T105–T107`
- **Diễn xuất:** Nhịp say rồi hụt.
- **Âm thanh / nhịp cảnh:** nhạc dâng rồi tắt trước câu tự hỏi.

**`T105`** (`NGƯỜI DẪN`) -> `voice/T105_narrator_sc30.wav`
```text
Cô nhận quà, nhận hẹn, và nói dối ngày một trơn.
```

**`T106`** (`HUYỀN`) -> `voice/T106_huyen_sc30.wav`
```text
Mình đang trả thù anh ấy, hay đang tự lừa mình?
```

**`T107`** (`NGƯỜI DẪN`) -> `voice/T107_narrator_sc30.wav`
```text
Câu ấy cô viết trong vở, rồi gạch đi, rồi lại viết.
```

### `SC-31` — Dấu hiệu bị phát hiện · `T108–T110`
- **Diễn xuất:** Căng dần, câu ngắn.
- **Âm thanh / nhịp cảnh:** tiếng ngăn kéo.

**`T108`** (`NGƯỜI HẦU`) -> `voice/T108_nguoihau_sc31.wav`
```text
Thưa ông, sáng nay có người đưa thư cho bà.
```

**`T109`** (`KIM`) -> `voice/T109_kim_sc31.wav`
```text
Đưa đây.
```

**`T110`** (`NGƯỜI DẪN`) -> `voice/T110_narrator_sc31.wav`
```text
Anh đọc hết. Đọc lại lần nữa. Rồi gấp làm tư, bỏ vào túi áo.
```

### `SC-32` — Kim bắt gặp · `T111–T116`
- **Diễn xuất:** Đỉnh cao trào. Kim sĩ diện; Huyền bùng.
- **Âm thanh / nhịp cảnh:** không nhạc.

**`T111`** (`KIM`) -> `voice/T111_kim_sc32.wav`
```text
[surprised] Cô làm nhục tôi trước cả cái đất Hà Nội này!
```

**`T112`** (`HUYỀN`) -> `voice/T112_huyen_sc32.wav`
```text
[confident] Ai bảo tôi ngồi cạnh ông ta? Ai bảo tôi phải cười?
```

**`T113`** (`KIM`) -> `voice/T113_kim_sc32.wav`
```text
[measured] Tôi bảo cô tiếp khách. Tôi không bảo cô yêu khách.
```

**`T114`** (`HUYỀN`) -> `voice/T114_huyen_sc32.wav`
```text
[sarcastic] Anh dặn kỹ quá. Chỉ quên hỏi vợ anh có phải là người không.
```

**`T115`** (`KIM`) -> `voice/T115_kim_sc32.wav`
```text
Từ mai cô xuống bếp. Cái nhà này không còn bà chủ nào hết.
```

**`T116`** (`HUYỀN`) -> `voice/T116_huyen_sc32.wav`
```text
[dryly] Bà chủ? Tôi là món đồ anh đem khoe. Đồ hỏng thì anh cất xuống bếp.
```

### `SC-33` — Giáng xuống con sen · `T117–T118`
- **Diễn xuất:** Tương phản, không đùa trên nỗi đau.
- **Âm thanh / nhịp cảnh:** tiếng chổi tre.

**`T117`** (`NGƯỜI DẪN`) -> `voice/T117_narrator_sc33.wav`
```text
Người đàn bà tân thời nhất phố, sáng hôm sau mặc áo nâu, cầm chổi.
```

**`T118`** (`NGƯỜI DẪN`) -> `voice/T118_narrator_sc33.wav`
```text
Kim không đuổi cô. Đuổi thì mất mặt.
```

### `SC-34` — Nhẫn nhục chờ tha thứ · `T119–T121`
- **Diễn xuất:** Đều như ngày tháng.
- **Âm thanh / nhịp cảnh:** tiếng bát chạm.

**`T119`** (`NGƯỜI HẦU`) -> `voice/T119_nguoihau_sc34.wav`
```text
[sad] Bà ơi, con để phần bà ít canh nóng nhé?
```

**`T120`** (`HUYỀN`) -> `voice/T120_huyen_sc34.wav`
```text
Đừng. Ông ấy thấy thì em mất việc.
```

**`T121`** (`NGƯỜI DẪN`) -> `voice/T121_narrator_sc34.wav`
```text
Cô ngồi ăn một mình, quay lưng ra cửa.
```

### `SC-35` — Tìm Tân cầu cứu · `T122–T124`
- **Diễn xuất:** Run, bám víu.
- **Âm thanh / nhịp cảnh:** tiếng gõ cửa.

**`T122`** (`NGƯỜI DẪN`) -> `voice/T122_narrator_sc35.wav`
```text
Một chiều, cô trốn đi, gõ đúng cánh cửa từng mở sẵn cho mình.
```

**`T123`** (`HUYỀN`) -> `voice/T123_huyen_sc35.wav`
```text
[excited] Anh Tân, nhà tôi biết hết rồi. Anh đưa em đi.
```

**`T124`** (`HUYỀN`) -> `voice/T124_huyen_sc35.wav`
```text
[sad] Anh từng bảo chưa gặp ai như em.
```

### `SC-36` — Tân thoái thác · `T125–T127`
- **Diễn xuất:** Tân lạnh dần; Huyền sững rồi sắc.
- **Âm thanh / nhịp cảnh:** đồng hồ.

**`T125`** (`TÂN`) -> `voice/T125_tan_sc36.wav`
```text
Chuyện này khó lắm em. Anh còn gia đình, còn danh dự.
```

**`T126`** (`HUYỀN`) -> `voice/T126_huyen_sc36.wav`
```text
[surprised] Lúc anh thề, danh dự của anh đi đâu?
```

**`T127`** (`TÂN`) -> `voice/T127_tan_sc36.wav`
```text
Em đừng làm khó nhau. Anh sẽ lo cho em một khoản.
```

### `SC-37` — Hai nhẫn kim cương · `T128–T129`
- **Diễn xuất:** Lặng trước, rồi trầm.
- **Âm thanh / nhịp cảnh:** lặng 1,0 s; tiếng nhẫn chạm gỗ.

**`T128`** (`NGƯỜI DẪN`) -> `voice/T128_narrator_sc37.wav`
```text
Hắn đặt lên bàn hai chiếc nhẫn kim cương, nhẹ tay như trả tiền nước.
```

**`T129`** (`NGƯỜI DẪN`) -> `voice/T129_narrator_sc37.wav`
```text
Cô nhìn hai chiếc nhẫn rất lâu. Rồi đẩy chúng về phía hắn.
```

### `SC-38` — Từ chối và bỏ về · `T130–T131`
- **Diễn xuất:** Kiêu hãnh, rõ chữ; rồi người dẫn hạ.
- **Âm thanh / nhịp cảnh:** mưa to.

**`T130`** (`HUYỀN`) -> `voice/T130_huyen_sc38.wav`
```text
Anh cất đi. Em đã mất nhiều thứ, nhưng không bán mình với giá ấy.
```

**`T131`** (`NGƯỜI DẪN`) -> `voice/T131_narrator_sc38.wav`
```text
[sad] Cô đi trong mưa, đầu ngẩng cao, trong túi còn đúng mấy hào.
```

### `SC-39` — Xó bếp dài ngày · `T132–T133`
- **Diễn xuất:** Mệt, chậm.
- **Âm thanh / nhịp cảnh:** nước nhỏ giọt.

**`T132`** (`NGƯỜI DẪN`) -> `voice/T132_narrator_sc39.wav`
```text
[sad] Về đến nhà, cửa trước đã khóa. Cô vào bằng cửa bếp.
```

**`T133`** (`HUYỀN`) -> `voice/T133_huyen_sc39.wav`
```text
Mình phải bắt hắn nhìn mặt mình một lần nữa.
```

### `SC-40` — Bán nữ trang · `T134–T136`
- **Diễn xuất:** Quyết liệt, thực tế.
- **Âm thanh / nhịp cảnh:** cân vàng.

**`T134`** (`NGƯỜI DẪN`) -> `voice/T134_narrator_sc40.wav`
```text
Của hồi môn còn lại đúng một đôi vòng và một cái kiềng.
```

**`T135`** (`HUYỀN`) -> `voice/T135_huyen_sc40.wav`
```text
Ông cân giúp tôi. Tôi bán cả.
```

**`T136`** (`NGƯỜI DẪN`) -> `voice/T136_narrator_sc40.wav`
```text
Đôi vòng mẹ đeo cho ngày cưới đổi được một xấp bạc và một chuyến đi.
```

### `SC-41` — Đường tìm người · `T137–T140`
- **Diễn xuất:** Nhịp hành trình cạn dần.
- **Âm thanh / nhịp cảnh:** bánh xe lửa.

**`T137`** (`NGƯỜI DẪN`) -> `voice/T137_narrator_sc41.wav`
```text
Cô tìm qua ga, qua phố, qua ba nhà trọ. Tiền vơi dần.
```

**`T138`** (`HUYỀN`) -> `voice/T138_huyen_sc41.wav`
```text
Nhắn với ông Tân là có người đợi.
```

**`T139`** (`NGƯỜI HẦU`) -> `voice/T139_nguoihau_sc41.wav`
```text
[dryly] Ông chủ đi vắng ạ.
```

**`T140`** (`NGƯỜI DẪN`) -> `voice/T140_narrator_sc41.wav`
```text
Cửa sổ trên gác, có người vừa kéo rèm.
```

### `SC-42` — Chặng 4 — Trụy lạc · `T141`
- **Diễn xuất:** [NO-HUMOR] Nặng, ngắt rõ.
- **Âm thanh / nhịp cảnh:** lặng 0,8 s trước câu.

**`T141`** (`NGƯỜI DẪN`) -> `voice/T141_narrator_sc42.wav`
```text
[sober] Không nhà, không tiền, cha mẹ đóng cửa. Năm ấy Hà Nội lạnh sớm.
```

### `SC-43` — Không còn đường lui · `T142–T145`
- **Diễn xuất:** Bà chủ ngọt mà đanh.
- **Âm thanh / nhịp cảnh:** tiếng quạt giấy.

**`T142`** (`BÀ CHỦ`) -> `voice/T142_bachu_sc43.wav`
```text
Cháu đói thì ăn đi đã. Tiền nong tính sau.
```

**`T143`** (`NGƯỜI DẪN`) -> `voice/T143_narrator_sc43.wav`
```text
Ba hôm sau, tiền nong được tính thật.
```

**`T144`** (`BÀ CHỦ`) -> `voice/T144_bachu_sc43.wav`
```text
Cơm, áo, giường nằm, cô có cả. Đời này ai chẳng bán một thứ gì.
```

**`T145`** (`BÀ CHỦ`) -> `voice/T145_bachu_sc43.wav`
```text
Người ta bán chữ, bán hàng. Mình bán nụ cười. Khác nhau cái biển hiệu.
```

### `SC-44` — Vào làng chơi · `T146–T149`
- **Diễn xuất:** Huyền cười đắng, tỉnh táo.
- **Âm thanh / nhịp cảnh:** tiếng ngòi bút.

**`T146`** (`HUYỀN`) -> `voice/T146_huyen_sc44.wav`
```text
[dryly] Cha tôi gả tôi, chồng tôi dùng tôi, người tình trả giá tôi. Giờ đến bà.
```

**`T147`** (`BÀ CHỦ`) -> `voice/T147_bachu_sc44.wav`
```text
Ở đây ít ra cô biết giá của mình.
```

**`T148`** (`HUYỀN`) -> `voice/T148_huyen_sc44.wav`
```text
[sad] Bà ghi đi. Đừng ghi tên thật.
```

**`T149`** (`NGƯỜI DẪN`) -> `voice/T149_narrator_sc44.wav`
```text
Bà chủ chấm mực, viết một cái tên lạ. Chữ bà rất đẹp.
```

### `SC-45` — Đêm đầu tiên · `T150`
- **Diễn xuất:** [NO-HUMOR] Rất chậm.
- **Âm thanh / nhịp cảnh:** không nhạc.

**`T150`** (`NGƯỜI DẪN`) -> `voice/T150_narrator_sc45.wav`
```text
[sober] Đêm đầu tiên, cuốn vở chỉ có một dòng: hôm nay tôi không soi gương.
```

### `SC-46` — Khách đủ hạng · `T151–T154`
- **Diễn xuất:** Châm biếm khách, nhịp dồn.
- **Âm thanh / nhịp cảnh:** tiếng chén, cười khàn.

**`T151`** (`NGƯỜI DẪN`) -> `voice/T151_narrator_sc46.wav`
```text
[sarcastic] Khách đủ hạng. Ông ban ngày giảng luân lý, ông ban ngày làm thơ về trinh tiết.
```

**`T152`** (`KHÁCH`) -> `voice/T152_khach_sc46.wav`
```text
Cái nhà này là nỗi nhục của phong hóa!
```

**`T153`** (`KHÁCH`) -> `voice/T153_khach_sc46.wav`
```text
Cho thêm ấm trà.
```

**`T154`** (`NGƯỜI DẪN`) -> `voice/T154_narrator_sc46.wav`
```text
[dryly] Nỗi nhục của phong hóa đóng cửa lúc hai giờ sáng, ông ấy về sau cùng.
```

### `SC-47` — Sành sỏi dần · `T155–T157`
- **Diễn xuất:** Mệt, đều.
- **Âm thanh / nhịp cảnh:** nắp hộp phấn.

**`T155`** (`BÀ CHỦ`) -> `voice/T155_bachu_sc47.wav`
```text
Cười lên. Mắt cũng phải cười.
```

**`T156`** (`HUYỀN`) -> `voice/T156_huyen_sc47.wav`
```text
Cười thế này được chưa ạ?
```

**`T157`** (`NGƯỜI DẪN`) -> `voice/T157_narrator_sc47.wav`
```text
[sad] Được. Được đến mức chính cô cũng không phân biệt nổi.
```

### `SC-48` — Tiền và tủi nhục · `T158–T159`
- **Diễn xuất:** Đều, chua.
- **Âm thanh / nhịp cảnh:** tiếng tiền giấy.

**`T158`** (`HUYỀN`) -> `voice/T158_huyen_sc48.wav`
```text
Trả bà chủ, trả tiền áo, trả tiền phấn. Còn lại ba đồng.
```

**`T159`** (`NGƯỜI DẪN`) -> `voice/T159_narrator_sc48.wav`
```text
Nợ cũ vơi một đồng thì bà chủ lại biên thêm một món mới.
```

### `SC-49` — Bệnh và sợ hãi · `T160–T162`
- **Diễn xuất:** Nhỏ, thương.
- **Âm thanh / nhịp cảnh:** ho khan.

**`T160`** (`NGƯỜI DẪN`) -> `voice/T160_narrator_sc49.wav`
```text
[sad] Rồi cô ốm. Thầy thuốc xem xong, kê đơn, không nhìn vào mắt cô.
```

**`T161`** (`HUYỀN`) -> `voice/T161_huyen_sc49.wav`
```text
Còn chữa được không, thưa thầy?
```

**`T162`** (`NGƯỜI DẪN`) -> `voice/T162_narrator_sc49.wav`
```text
Ông bảo còn, nếu nghỉ. Bà chủ bảo nghỉ thì ai trả nợ.
```

### `SC-50` — Bạn cũ xa lánh · `T163–T165`
- **Diễn xuất:** Lạnh, ngắn.
- **Âm thanh / nhịp cảnh:** phố ban ngày.

**`T163`** (`BẠN GÁI`) -> `voice/T163_bangai_sc50.wav`
```text
[surprised] Huyền? Không, chắc tôi nhầm người.
```

**`T164`** (`HUYỀN`) -> `voice/T164_huyen_sc50.wav`
```text
Vâng. Chị nhầm.
```

**`T165`** (`NGƯỜI DẪN`) -> `voice/T165_narrator_sc50.wav`
```text
[sad] Người từng rủ cô đi khiêu vũ kéo tay chồng rảo bước.
```

### `SC-51` — Nhớ Nàng Thơ · `T166–T167`
- **Diễn xuất:** Đau, tự cười.
- **Âm thanh / nhịp cảnh:** trống trường vang xa rồi tắt.

**`T166`** (`NGƯỜI DẪN`) -> `voice/T166_narrator_sc51.wav`
```text
Đáy rương còn một chiếc áo dài trắng đã ngả màu.
```

**`T167`** (`HUYỀN`) -> `voice/T167_huyen_sc51.wav`
```text
[sad] Mặc không vừa nữa. Vứt thì không nỡ.
```

### `SC-52` — Cuốn vở bắt đầu · `T168–T169`
- **Diễn xuất:** Chậm, sáng lên một ý chí.
- **Âm thanh / nhịp cảnh:** mưa nhỏ, ngòi bút.

**`T168`** (`NGƯỜI DẪN`) -> `voice/T168_narrator_sc52.wav`
```text
Một đêm mưa, cô lật cuốn vở sang trang trắng và viết ngay ngắn từ dòng đầu.
```

**`T169`** (`HUYỀN`) -> `voice/T169_huyen_sc52.wav`
```text
Tôi tên là Huyền. Tôi viết tên thật, lần này thôi.
```

### `SC-53` — Viết để cảnh tỉnh · `T170–T172`
- **Diễn xuất:** Đọc chữ viết, miệng không nhép.
- **Âm thanh / nhịp cảnh:** giọng gần, khô, không vang.

**`T170`** (`HUYỀN`) -> `voice/T170_huyen_sc53.wav`
```text
Nếu có cô gái nào đọc đến đây, xin cứ hỏi. Hỏi cho đến khi có người trả lời.
```

**`T171`** (`HUYỀN`) -> `voice/T171_huyen_sc53.wav`
```text
[sad] Nếu có bậc cha mẹ nào đọc đến đây, xin nghe con mình nói hết một câu.
```

**`T172`** (`NGƯỜI DẪN`) -> `voice/T172_narrator_sc53.wav`
```text
Cô viết mười bảy đêm. Đêm nào bà chủ cũng tính thêm tiền dầu.
```

### `SC-54` — Quay lại khung mở · `T173`
- **Diễn xuất:** Trở lại đêm mở khung, trầm.
- **Âm thanh / nhịp cảnh:** lặng 0,6 s.

**`T173`** (`NGƯỜI DẪN`) -> `voice/T173_narrator_sc54.wav`
```text
Đó là cuốn vở cô đặt vào tay tôi đêm ấy. Tay cô run, mắt thì ráo.
```

### `SC-55` — Lời Huyền gửi lại · `T174–T176`
- **Diễn xuất:** Khàn, dứt khoát.
- **Âm thanh / nhịp cảnh:** nhạc rất mỏng.

**`T174`** (`HUYỀN`) -> `voice/T174_huyen_sc55.wav`
```text
Anh cầm lấy. Đừng thương hại tôi, thương hại thì ai cho cũng được.
```

**`T175`** (`HUYỀN`) -> `voice/T175_huyen_sc55.wav`
```text
Chỉ xin kể cho đúng: tôi không sinh ra đã thế này.
```

**`T176`** (`HUYỀN`) -> `voice/T176_huyen_sc55.wav`
```text
Kể cả những chỗ tôi sai. Đừng sửa giúp tôi.
```

### `SC-56` — Quý lặng người · `T177–T179`
- **Diễn xuất:** [NO-HUMOR] Nghẹn rồi buông.
- **Âm thanh / nhịp cảnh:** không nhạc.

**`T177`** (`QUÝ`) -> `voice/T177_quy_sc56.wav`
```text
[sad] Ngày xưa anh chỉ biết yêu một Nàng Thơ trong thơ của anh.
```

**`T178`** (`QUÝ`) -> `voice/T178_quy_sc56.wav`
```text
Anh chưa một lần hỏi em đang nghĩ gì.
```

**`T179`** (`HUYỀN`) -> `voice/T179_huyen_sc56.wav`
```text
Hôm nay anh hỏi được rồi đấy. Muộn thôi.
```

### `SC-57` — Người kể khép vở · `T180`
- **Diễn xuất:** Lặng, nặng.
- **Âm thanh / nhịp cảnh:** tiếng gấp bìa.

**`T180`** (`NGƯỜI DẪN`) -> `voice/T180_narrator_sc57.wav`
```text
Quý không nhặt mũ. Tôi cầm cuốn vở bằng cả hai tay.
```

### `SC-58` — Đêm mưa phố vắng · `T181`
- **Diễn xuất:** Chậm, hình ảnh cuối về Huyền.
- **Âm thanh / nhịp cảnh:** mưa, cửa gỗ.

**`T181`** (`NGƯỜI DẪN`) -> `voice/T181_narrator_sc58.wav`
```text
[sad] Cửa khép lại sau lưng chúng tôi. Đèn đỏ vẫn sáng. Huyền ở lại bên trong.
```

### `SC-59` — Trang vở cuối · `T182`
- **Diễn xuất:** Đọc chậm.
- **Âm thanh / nhịp cảnh:** lật trang cuối.

**`T182`** (`HUYỀN`) -> `voice/T182_huyen_sc59.wav`
```text
Kể từ đầu. Đừng cắt lấy đoạn giữa rồi kết tội tôi.
```

### `SC-60` — Bình minh Hà Nội · `T183`
- **Diễn xuất:** Sáng, chua nhẹ.
- **Âm thanh / nhịp cảnh:** tiếng rao, xe kéo.

**`T183`** (`NGƯỜI DẪN`) -> `voice/T183_narrator_sc60.wav`
```text
Trời sáng. Xe kéo chạy, hàng phở mở, người lương thiện đi làm, sạch sẽ và bận rộn.
```

### `SC-61` — Thẻ đúc kết · `T184–T185`
- **Diễn xuất:** Liệt kê có ngắt, không kết tội.
- **Âm thanh / nhịp cảnh:** bốn nhịp trống nhẹ.

**`T184`** (`NGƯỜI DẪN`) -> `voice/T184_narrator_sc61.wav`
```text
Một đứa trẻ hỏi mà không ai đáp. Một thiếu nữ ra phố không ai dặn.
```

**`T185`** (`NGƯỜI DẪN`) -> `voice/T185_narrator_sc61.wav`
```text
Một người vợ bị chồng đem ra tiếp khách. Một người đàn bà bị ghi vào sổ nợ.
```

### `SC-62` — Hỏi khán giả · `T186–T187`
- **Diễn xuất:** Hỏi thật, chờ câu trả lời.
- **Âm thanh / nhịp cảnh:** lặng 1,0 s sau câu hỏi.

**`T186`** (`NGƯỜI DẪN`) -> `voice/T186_narrator_sc62.wav`
```text
[curious] Theo bạn, chỉ cần một người trong số họ làm khác đi, thì là ai, và khi nào?
```

**`T187`** (`NGƯỜI DẪN`) -> `voice/T187_narrator_sc62.wav`
```text
Viết cho tôi ở phần bình luận. Cả khi bạn nghĩ lỗi có phần của Huyền.
```

### `SC-63` — Tease series · `T188`
- **Diễn xuất:** Ấm, mời, không lấn bi kịch.
- **Âm thanh / nhịp cảnh:** nhạc chủ đề nhẹ.

**`T188`** (`NGƯỜI DẪN`) -> `voice/T188_narrator_sc63.wav`
```text
Hẹn gặp bạn ở tác phẩm văn học Việt tiếp theo, trên kênh Thế Giới Truyện Cổ Tích.
```

### `SC-64` — Credits · `T189`
- **Diễn xuất:** Trung tính, rõ.
- **Âm thanh / nhịp cảnh:** nhạc tắt dần.

**`T189`** (`NGƯỜI DẪN`) -> `voice/T189_narrator_sc64.wav`
```text
Kể lại theo tiểu thuyết Làm Đĩ của Vũ Trọng Phụng.
```

---

## 5. Voice Quality Gate

| Kiểm mục | Phương pháp | Kết quả | Ghi chú |
| :--- | :--- | :--- | :--- |
| Đồng bộ 05 ↔ 05b và thẻ | `check_voice_sync.py`, `strip_voice_tags.py` | Chạy khi commit | 83/189 câu có thẻ |
| Đọc nhầm thẻ và tên riêng | Scribe STT trên mẫu | Chưa chạy | |
| Nghe thử Scratch A/B | Owner nghe | Chờ giọng | Đề xuất mẫu: cảnh 01–05, 14, 20, 32 |
| 8 tiêu chí (rules/03 §3) | Nghe audio thật | Chờ giọng | |
| Thời lượng và chi phí thật | Đo tệp `.wav` | Chưa đo | |
