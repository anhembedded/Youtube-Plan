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
- **Phương thức sinh audio:** `Scratch A/B (≤ 10 take)` → MCP `creative_generate_speech` (đã test `2026-12-22`, flow `Q2XVzYS5jrMydhY4NCl6`). `Full batch (242 câu)` → **Python REST API + Request Stitching** (`previous_text`/`next_text` cùng vai/cùng cảnh) bằng [`.github/scripts/gen_elevenlabs_tts.py`](../../../../../../../.github/scripts/gen_elevenlabs_tts.py) (mặc định `--dry-run`, chỉ `--execute` sau khi Owner chốt Voice ID & duyệt `Tier C`).
- **Thông số đề xuất:** `stability=0.42`, `similarity_boost=0.78`; không gửi `style`, `speed`, SSML.
- **Audio Tags dùng:** chuckles, confident, confused, curious, dryly, excited, measured, mischievously, sad, sarcastic, sober, surprised, thoughtful, warmly.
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
| KHÁCH | vai phụ (nam trung niên, đạo mạo/rộn ràng) · `T111, T198, T199` | xám nhạt | Chưa chốt |
| NGƯỜI HẦU | vai phụ (nhỏ nhẹ, rụt rè) · `T147, T159, T182` | xám nhạt | Chưa chốt |

### 1b. Chỉ đạo tổng thể
Người dẫn là bạn của Quý: hóm, khô, thương người, có chính kiến và nói thẳng. Cười nảy ra từ tình huống. Cảnh 20, 21, 42, 45, 56 là vùng không đùa: giọng thẳng và chậm, không gắn thẻ cười. Nhạc không át lời.

---

## 2. Phát âm
- `Huyền`, `Quý`, `Lưu`, `Kim`, `Tân`: tên người, đọc đúng thanh điệu; nghe kiểm `Tân` ở cảnh 26 để không lẫn với “tân thời”.
- `Vũ Trọng Phụng`: đọc đủ ba tiếng, nghe kiểm ở câu cuối.
- `Ai`: là đại từ, không đọc như “AI”.
- **Quy định phiên âm ngoại ngữ (`Owner chốt 2026-12-22`, `eleven_v4` VI):** không nhúng IPA `"/.../"` (`"/pa.ʁi/"` bị lỗi); mọi từ tiếng Anh, từ mượn và từ viết tắt ngoại ngữ trong TTS tiếng Việt **luôn dùng phiên âm tiếng Việt** (khi xuất phụ đề `.srt` có thể đổi lại dạng chữ hiển thị chuẩn):
  - `CV` (`T091`) → **`xi-vi`** (đã nghe `1×` PASS với `Trọng Nhân`).
  - `Paris` (`T044`) → **`Pa-ri`**.
  - `vest` (`T019`, `T091`) → **`vét`**.
- **Kết quả nghe `1×` Scratch A/B (`2026-12-22`, `Trọng Nhân`, flow `Q2XVzYS5jrMydhY4NCl6`):** `[dryly]`, `[thoughtful]`, `[warmly]`, `[chuckles]` (`T032`), `[mischievously]` (`T058`), `[sarcastic]` (`T197`) **PASS** bằng tai Owner. (`T015`, `T164` vẫn chờ chọn Voice ID nữ vai `HUYỀN`.)

---

## 3. Ngắt nghỉ và chỉ đạo theo chặng
Khoảng nghỉ nằm ở `timeline.json`, không nằm trong tệp giọng. Mặc định `0,45 s` giữa câu, `0,85 s` cuối cảnh; riêng các điểm lắng then chốt mở rộng theo `05_SCRIPT.md`: `T002` (`0,6 s`), `T100` (`1,4 s`), `T103` (`1,6 s`), `T154` (`1,2 s`), `T196` (`1,6 s`), `T228` (`1,5 s`).
- **Ước lượng thời lượng (`AA-23`, tạm tính — chưa đo take `lam-di`):** tham chiếu tốc độ đo thật `Trọng Nhân` (`ali-baba` `194` tiếng/phút) → ~`15,8` phút VO thuần + ~`2,3` phút nghỉ ≈ **`18,1` phút** (ở mốc kế hoạch `145` tiếng/phút là ~`23,5` phút).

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

### `SC-02` — Thẻ câu hỏi · `T005–T009`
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
Đừng hỏi ai. Hỏi xem có ai không góp một tay không.
```

**`T009`** (`NGƯỜI DẪN`) -> `voice/T009_narrator_sc02.wav`
```text
Huyền không trả lời. Cô vào trong, lấy ra một cuốn vở học trò đã sờn gáy.
```

### `SC-03` — Nàng Thơ trường học · `T010–T018`
- **Diễn xuất:** Ấm, hoài niệm, hơi cà khịa chính thằng bạn. (`T010`: **L-cut** từ cuối cảnh 02, giọng Huyền ở phòng nhà thổ đè lên hình lớp học.)
- **Âm thanh / nhịp cảnh:** tiếng trống trường xa.

**`T010`** (`HUYỀN`) -> `voice/T010_huyen_sc03.wav`
```text
Muốn kể thì kể từ đầu. Đừng cắt đoạn giữa rồi kết tội em.
```

**`T011`** (`NGƯỜI DẪN`) -> `voice/T011_narrator_sc03.wav`
```text
Muốn hiểu cuốn vở, phải quay về cái hồi Huyền còn mặc áo dài trắng.
```

**`T012`** (`NGƯỜI DẪN`) -> `voice/T012_narrator_sc03.wav`
```text
Lớp ấy có một Nàng Thơ và khoảng hai chục nhà thơ. Thằng Quý làm thơ hăng nhất.
```

**`T013`** (`QUÝ`) -> `voice/T013_quy_sc03.wav`
```text
[excited] Mày nhìn xem, cô ấy chấm mực thôi cũng ra một khổ thơ.
```

**`T014`** (`NGƯỜI DẪN`) -> `voice/T014_narrator_sc03.wav`
```text
[mischievously] Khổ nỗi, Nàng Thơ chấm mực là để làm toán.
```

**`T015`** (`HUYỀN`) -> `voice/T015_huyen_sc03.wav`
```text
Ngày xưa em tưởng đời mình sẽ giống tiểu thuyết. Hóa ra giống thật, chỉ là em đóng vai phụ bị viết cho tả tơi.
```

**`T016`** (`NGƯỜI DẪN`) -> `voice/T016_narrator_sc03.wav`
```text
Bốn chặng: một đứa trẻ bị bịt mắt. Một thiếu nữ bị thả vào chợ đời không bản đồ.
```

**`T017`** (`NGƯỜI DẪN`) -> `voice/T017_narrator_sc03.wav`
```text
Một người vợ bị chồng đem ra làm mồi câu. Một người đàn bà bị xã hội trả giá như món hàng.
```

**`T018`** (`NGƯỜI DẪN`) -> `voice/T018_narrator_sc03.wav`
```text
Nghe cho hết, rồi hãy phán.
```

### `SC-04` — Nhà ông phán · `T019–T022`
- **Diễn xuất:** Tả nhà như đang dắt khách tham quan, deadpan.
- **Âm thanh / nhịp cảnh:** đồng hồ quả lắc.

**`T019`** (`NGƯỜI DẪN`) -> `voice/T019_narrator_sc04.wav`
```text
Nhà Huyền giàu. Ông phán làm việc cho Tây, vét thẳng như thước kẻ.
```

**`T020`** (`NGƯỜI DẪN`) -> `voice/T020_narrator_sc04.wav`
```text
[dryly] Trong nhà có một bà vợ cả giữ lễ giáo, và một bà vợ bé được cưng như khách quý.
```

**`T021`** (`NGƯỜI DẪN`) -> `voice/T021_narrator_sc04.wav`
```text
[sarcastic] Cổng treo đèn tân thời. Bên trong vẫn là nếp nhà từ đời cụ.
```

**`T022`** (`NGƯỜI DẪN`) -> `voice/T022_narrator_sc04.wav`
```text
Cái nhà hai mặt ấy dạy Huyền bài học đầu tiên: đạo đức là thứ mặc ra đường, về nhà thì cởi.
```

### `SC-05` — Câu hỏi bị gạt · `T023–T029`
- **Diễn xuất:** Huyền hỏi như hỏi bài; mẹ giật mình rồi nạt.
- **Âm thanh / nhịp cảnh:** tiếng chén đặt mạnh trước câu nạt của mẹ.

**`T023`** (`NGƯỜI DẪN`) -> `voice/T023_narrator_sc05.wav`
```text
Một buổi chiều, Huyền hỏi mẹ đúng cái câu cả nhà tránh.
```

**`T024`** (`HUYỀN`) -> `voice/T024_huyen_sc05.wav`
```text
[curious] Mẹ ơi, sao cha có hai vợ, còn mẹ chỉ có một chồng?
```

**`T025`** (`MẸ HUYỀN`) -> `voice/T025_me_sc05.wav`
```text
[surprised] Con gái con đứa! Hỏi những chuyện ấy làm gì?
```

**`T026`** (`HUYỀN`) -> `voice/T026_huyen_sc05.wav`
```text
Con chỉ muốn biết thôi. Thế mẹ có buồn không ạ?
```

**`T027`** (`MẸ HUYỀN`) -> `voice/T027_me_sc05.wav`
```text
Bao giờ lấy chồng khắc rõ. Vào buồng học bài!
```

**`T028`** (`NGƯỜI DẪN`) -> `voice/T028_narrator_sc05.wav`
```text
[dryly] Lấy chồng khắc rõ. Câu trả lời dùng được cho mọi câu hỏi, trừ câu hỏi đang hỏi.
```

**`T029`** (`NGƯỜI DẪN`) -> `voice/T029_narrator_sc05.wav`
```text
Nghĩa là đừng hỏi, cứ nhắm mắt đi tới, ngã thì tự chịu.
```

### `SC-06` — Bạn bè bàn tán · `T030–T032`
- **Diễn xuất:** Nhịp nhanh, như kể chuyện vặt giờ ra chơi.
- **Âm thanh / nhịp cảnh:** tiếng sân trường.

**`T030`** (`NGƯỜI DẪN`) -> `voice/T030_narrator_sc06.wav`
```text
[mischievously] Người lớn không trả lời thì đã có hội đồng bạn học.
```

**`T031`** (`NGƯỜI DẪN`) -> `voice/T031_narrator_sc06.wav`
```text
Chuyện cưới xin, chuyện vợ cả vợ bé, đứa nào cũng nói chắc như đinh đóng cột.
```

**`T032`** (`NGƯỜI DẪN`) -> `voice/T032_narrator_sc06.wav`
```text
[chuckles] Trong đó, số đứa biết thật là không đứa nào.
```

### `SC-07` — Cấm đoán càng tò mò · `T033–T035`
- **Diễn xuất:** Chậm, thương cô bé, không đùa.
- **Âm thanh / nhịp cảnh:** tiếng lật trang.

**`T033`** (`NGƯỜI DẪN`) -> `voice/T033_narrator_sc07.wav`
```text
Đêm, Huyền lật hết sách trong nhà, tìm một lời giải cho chuyện của mẹ.
```

**`T034`** (`NGƯỜI DẪN`) -> `voice/T034_narrator_sc07.wav`
```text
Sách giáo khoa dạy cô tính diện tích hình thang. Chuyện nhà mình thì không cuốn nào dạy.
```

**`T035`** (`NGƯỜI DẪN`) -> `voice/T035_narrator_sc07.wav`
```text
[dryly] Cấm một đứa trẻ đừng hỏi là cách nhanh nhất để nó đi tìm câu trả lời ở chỗ khác.
```

### `SC-08` — Hai mặt trong nhà · `T036–T042`
- **Diễn xuất:** Cha nghiêm, đều; người dẫn lạnh, ngắn.
- **Âm thanh / nhịp cảnh:** tiếng đũa dừng sau câu hỏi của Huyền.

**`T036`** (`NGƯỜI DẪN`) -> `voice/T036_narrator_sc08.wav`
```text
Sáng hôm ấy, ông phán vừa gắp cho bà hai, vừa dạy con gái.
```

**`T037`** (`CHA HUYỀN`) -> `voice/T037_cha_sc08.wav`
```text
Đàn bà con gái quý nhất là biết giữ lễ, biết nhường nhịn.
```

**`T038`** (`HUYỀN`) -> `voice/T038_huyen_sc08.wav`
```text
[curious] Thưa cha, thế đàn ông thì quý nhất là gì ạ?
```

**`T039`** (`CHA HUYỀN`) -> `voice/T039_cha_sc08.wav`
```text
Ăn đi.
```

**`T040`** (`NGƯỜI DẪN`) -> `voice/T040_narrator_sc08.wav`
```text
[dryly] Cả nhà ăn. Riêng câu hỏi của Huyền thì không ai đụng đũa.
```

**`T041`** (`NGƯỜI DẪN`) -> `voice/T041_narrator_sc08.wav`
```text
Lần đầu tiên Huyền hiểu: người lớn không sống theo điều họ dạy. Họ dạy điều họ muốn người khác tin.
```

**`T042`** (`NGƯỜI DẪN`) -> `voice/T042_narrator_sc08.wav`
```text
Từ đó, cô không còn tin vào bất cứ lời dạy dỗ nào nữa.
```

### `SC-09` — Lễ giáo và tân thời va nhau · `T043–T045`
- **Diễn xuất:** Nhịp dồn như phố xá.
- **Âm thanh / nhịp cảnh:** tiếng phố, máy may.

**`T043`** (`NGƯỜI DẪN`) -> `voice/T043_narrator_sc09.wav`
```text
[excited] Rồi tân thời ập đến Hà Nội: áo dài ôm eo, giày cao gót, son đỏ, cà phê, khiêu vũ.
```

**`T044`** (`NGƯỜI DẪN`) -> `voice/T044_narrator_sc09.wav`
```text
Tạp chí Pa-ri truyền tay nhau, giở đến nhàu cả góc.
```

**`T045`** (`NGƯỜI DẪN`) -> `voice/T045_narrator_sc09.wav`
```text
[sarcastic] Văn minh về đến nơi rồi. Hướng dẫn sử dụng thì chưa kèm theo.
```

### `SC-10` — Chặng 2 — Ra đời · `T046–T047`
- **Diễn xuất:** Đọc thẻ chương, rõ, không đùa.
- **Âm thanh / nhịp cảnh:** một nhịp chuông xe kéo.

**`T046`** (`NGƯỜI DẪN`) -> `voice/T046_narrator_sc10.wav`
```text
[measured] Vài năm sau, Huyền đã là một thiếu nữ hai mươi tuổi, được phép ra phố.
```

**`T047`** (`NGƯỜI DẪN`) -> `voice/T047_narrator_sc10.wav`
```text
Chặng hai: một thiếu nữ bị thả vào chợ đời, không bản đồ, không ai dạy đường.
```

### `SC-11` — Bạn gái tân thời · `T048–T055`
- **Diễn xuất:** Bạn gái lanh, cười giòn; Huyền vừa sợ vừa thích.
- **Âm thanh / nhịp cảnh:** tiếng thìa khuấy.

**`T048`** (`BẠN GÁI`) -> `voice/T048_bangai_sc11.wav`
```text
[excited] Huyền ơi, thời nay khác rồi! Đi khiêu vũ với tớ.
```

**`T049`** (`HUYỀN`) -> `voice/T049_huyen_sc11.wav`
```text
[curious] Mẹ tớ mà biết thì sao?
```

**`T050`** (`BẠN GÁI`) -> `voice/T050_bangai_sc11.wav`
```text
[mischievously] Thì đừng để biết. Cậu định ngồi nhà đến lúc thành bà cụ non à?
```

**`T051`** (`HUYỀN`) -> `voice/T051_huyen_sc11.wav`
```text
Tớ không biết nhảy.
```

**`T052`** (`BẠN GÁI`) -> `voice/T052_bangai_sc11.wav`
```text
Ai sinh ra đã biết. Cứ đi đã.
```

**`T053`** (`NGƯỜI DẪN`) -> `voice/T053_narrator_sc11.wav`
```text
Huyền nhìn đôi giày của bạn rất lâu. Rồi nhìn xuống đôi guốc của mình.
```

**`T054`** (`NGƯỜI DẪN`) -> `voice/T054_narrator_sc11.wav`
```text
Câu hỏi ấy đúng một nửa, và nửa còn lại giết người.
```

**`T055`** (`NGƯỜI DẪN`) -> `voice/T055_narrator_sc11.wav`
```text
Tự do mà không hiểu biết chỉ là đổi lồng: lồng mới sơn son thếp vàng, cửa mở toang, nhưng ngoài cửa là vực.
```

### `SC-12` — Đổi áo, đổi đời · `T056–T060`
- **Diễn xuất:** Vui, sáng, chen một nhịp tội cho Quý.
- **Âm thanh / nhịp cảnh:** nhạc khiêu vũ rất nhỏ.

**`T056`** (`NGƯỜI DẪN`) -> `voice/T056_narrator_sc12.wav`
```text
Áo mới, tóc mới, nụ cười cũng mới. Huyền soi gương và thấy một người mình muốn làm quen.
```

**`T057`** (`QUÝ`) -> `voice/T057_quy_sc12.wav`
```text
[sad] Cô ấy vừa đi qua mà không nhìn tao.
```

**`T058`** (`NGƯỜI DẪN`) -> `voice/T058_narrator_sc12.wav`
```text
[mischievously] Quý ạ, mày đứng sau cái cột điện.
```

**`T059`** (`NGƯỜI DẪN`) -> `voice/T059_narrator_sc12.wav`
```text
Quý yêu Nàng Thơ trong tưởng tượng. Còn Huyền thật đang chạy theo thế giới ngoài cửa sổ.
```

**`T060`** (`NGƯỜI DẪN`) -> `voice/T060_narrator_sc12.wav`
```text
Và thế giới ấy không chờ ai học xong bài học vỡ lòng.
```

### `SC-13` — Lưu xuất hiện · `T061–T065`
- **Diễn xuất:** Kể hiền, hơi trêu cái nghèo văn chương.
- **Âm thanh / nhịp cảnh:** tiếng cổng mở.

**`T061`** (`NGƯỜI DẪN`) -> `voice/T061_narrator_sc13.wav`
```text
Rồi anh trai Huyền dẫn bạn học về chơi. Anh chàng tên Lưu, họ xa.
```

**`T062`** (`NGƯỜI DẪN`) -> `voice/T062_narrator_sc13.wav`
```text
[chuckles] Áo the, sách kẹp nách, nghèo một cách rất đúng kiểu nhà nho.
```

**`T063`** (`LƯU`) -> `voice/T063_luu_sc13.wav`
```text
Chào cô. Tôi chỉ ngồi đợi anh ấy một lát thôi.
```

**`T064`** (`NGƯỜI DẪN`) -> `voice/T064_narrator_sc13.wav`
```text
[dryly] Một lát ấy kéo sang tuần sau, rồi tuần sau nữa.
```

**`T065`** (`NGƯỜI DẪN`) -> `voice/T065_narrator_sc13.wav`
```text
Anh trai đưa Lưu về, vô tư như người mở cửa cho số phận vào uống trà.
```

### `SC-14` — Gần gũi · `T066–T073`
- **Diễn xuất:** Hai người trẻ nói thật, ngập ngừng, không sến.
- **Âm thanh / nhịp cảnh:** dế đêm, rất khẽ.

**`T066`** (`NGƯỜI DẪN`) -> `voice/T066_narrator_sc14.wav`
```text
Họ nói chuyện thơ, chuyện sách, rồi đến chuyện mà hai người không định nói.
```

**`T067`** (`NGƯỜI DẪN`) -> `voice/T067_narrator_sc14.wav`
```text
Chính vì nhỏ nên nguy hiểm: những lời thì thầm thường đi xa hơn lời hét.
```

**`T068`** (`LƯU`) -> `voice/T068_luu_sc14.wav`
```text
Nếu nhà bắt cô lấy một người cô không thương thì sao?
```

**`T069`** (`HUYỀN`) -> `voice/T069_huyen_sc14.wav`
```text
Tôi trốn. Đi thật xa.
```

**`T070`** (`LƯU`) -> `voice/T070_luu_sc14.wav`
```text
Tôi không có ô tô, không có nhà lầu.
```

**`T071`** (`HUYỀN`) -> `voice/T071_huyen_sc14.wav`
```text
[curious] Thế anh có gì?
```

**`T072`** (`LƯU`) -> `voice/T072_luu_sc14.wav`
```text
Có một điều chắc: tôi không đem cô đổi lấy điều gì.
```

**`T073`** (`HUYỀN`) -> `voice/T073_huyen_sc14.wav`
```text
Vậy là hơn ô tô rồi.
```

### `SC-15` — Đêm không ngủ · `T074–T076`
- **Diễn xuất:** Rất chậm, tiết chế. Không đùa.
- **Âm thanh / nhịp cảnh:** mưa; hạ hết nhạc.

**`T074`** (`NGƯỜI DẪN`) -> `voice/T074_narrator_sc15.wav`
```text
[dryly] Nghe lãng mạn chưa? Đời thật thì không.
```

**`T075`** (`NGƯỜI DẪN`) -> `voice/T075_narrator_sc15.wav`
```text
Một đêm mưa, nhà đi vắng cả. Hai người đã yêu nhau ngồi lại lâu hơn mọi hôm.
```

**`T076`** (`NGƯỜI DẪN`) -> `voice/T076_narrator_sc15.wav`
```text
Quá ít hiểu biết, và quá nhiều cấm đoán tích tụ.
```

### `SC-16` — Vượt ranh giới · `T077–T079`
- **Diễn xuất:** Điềm tĩnh, tôn trọng nhân vật.
- **Âm thanh / nhịp cảnh:** lặng 1,0 s trước câu đầu cảnh.

**`T077`** (`NGƯỜI DẪN`) -> `voice/T077_narrator_sc16.wav`
```text
Chuyện đêm ấy là của hai người. Tôi không kể, vì cuốn vở cũng chỉ để trống nửa trang.
```

**`T078`** (`NGƯỜI DẪN`) -> `voice/T078_narrator_sc16.wav`
```text
Truyện này không cần chi tiết để đau, và Huyền không nợ ai chi tiết cả.
```

**`T079`** (`HUYỀN`) -> `voice/T079_huyen_sc16.wav`
```text
Anh Lưu này, mình phải tính chuyện thật thôi.
```

### `SC-17` — Giấu giếm · `T080–T082`
- **Diễn xuất:** Căng, câu ngắn.
- **Âm thanh / nhịp cảnh:** tiếng guốc ngoài hành lang.

**`T080`** (`NGƯỜI DẪN`) -> `voice/T080_narrator_sc17.wav`
```text
Từ đó là thư gấp trong sách, hẹn gặp ở góc phố, và giật mình mỗi khi có tiếng guốc.
```

**`T081`** (`MẸ HUYỀN`) -> `voice/T081_me_sc17.wav`
```text
[curious] Sách gì mà con đọc mãi một trang thế?
```

**`T082`** (`HUYỀN`) -> `voice/T082_huyen_sc17.wav`
```text
Dạ, trang này khó ạ.
```

### `SC-18` — Bàn trốn · `T083–T088`
- **Diễn xuất:** Hạ giọng bàn việc, vẫn rõ chữ, có hy vọng.
- **Âm thanh / nhịp cảnh:** còi tàu xa.

**`T083`** (`HUYỀN`) -> `voice/T083_huyen_sc18.wav`
```text
[excited] Em đếm rồi. Đủ hai vé, và ăn được một tháng.
```

**`T084`** (`LƯU`) -> `voice/T084_luu_sc18.wav`
```text
[curious] Em ăn một tháng, hay cả hai đứa ăn một tháng?
```

**`T085`** (`HUYỀN`) -> `voice/T085_huyen_sc18.wav`
```text
[chuckles] Cả hai, nếu anh ăn ít.
```

**`T086`** (`LƯU`) -> `voice/T086_luu_sc18.wav`
```text
Vậy thứ Bảy, chuyến sớm nhất.
```

**`T087`** (`NGƯỜI DẪN`) -> `voice/T087_narrator_sc18.wav`
```text
[sad] Kế hoạch trẻ con đến tội. Nhưng tình cảm thì thật.
```

**`T088`** (`NGƯỜI DẪN`) -> `voice/T088_narrator_sc18.wav`
```text
Và trong truyện này, thứ thật nhất thường chết trước.
```

### `SC-19` — Tin định hôn · `T089–T098`
- **Diễn xuất:** Cao trào đầu tiên. Cha gắt, Huyền nghẹn rồi bật.
- **Âm thanh / nhịp cảnh:** lặng 0,8 s sau câu hỏi của Huyền về mẹ.

**`T089`** (`NGƯỜI DẪN`) -> `voice/T089_narrator_sc19.wav`
```text
[measured] Thứ Năm, ông phán tuyên bố một việc đã quyết xong.
```

**`T090`** (`CHA HUYỀN`) -> `voice/T090_cha_sc19.wav`
```text
[confident] Cuối tháng này, con về làm dâu nhà cậu Kim.
```

**`T091`** (`NGƯỜI DẪN`) -> `voice/T091_narrator_sc19.wav`
```text
[dryly] Cậu Kim nhà giàu, vét Tây, đồng hồ vàng, ô tô riêng. Nói chung là một cái xi-vi biết đi.
```

**`T092`** (`HUYỀN`) -> `voice/T092_huyen_sc19.wav`
```text
[surprised] Cha, con chưa gặp người ta quá hai lần.
```

**`T093`** (`CHA HUYỀN`) -> `voice/T093_cha_sc19.wav`
```text
Nhà người ta giàu sang, có ô tô. Mày còn kén chọn cái gì?
```

**`T094`** (`HUYỀN`) -> `voice/T094_huyen_sc19.wav`
```text
[sad] Nhưng con không thương anh ấy.
```

**`T095`** (`CHA HUYỀN`) -> `voice/T095_cha_sc19.wav`
```text
[dryly] Lấy nhau rồi khắc thương. Mẹ mày ngày xưa cũng thế, có sao đâu.
```

**`T096`** (`HUYỀN`) -> `voice/T096_huyen_sc19.wav`
```text
Mẹ con có sao không, cha đã hỏi mẹ chưa?
```

**`T097`** (`NGƯỜI DẪN`) -> `voice/T097_narrator_sc19.wav`
```text
[sober] Cả nhà im. Bà mẹ cúi xuống, gấp đi gấp lại một góc khăn.
```

**`T098`** (`NGƯỜI DẪN`) -> `voice/T098_narrator_sc19.wav`
```text
Nhưng im lặng không cứu được Huyền. Đám cưới vẫn định ngày.
```

### `SC-20` — Lưu tuyệt vọng · `T099–T103`
- **Diễn xuất:** [NO-HUMOR] Chậm, thẳng, không tô vẽ.
- **Âm thanh / nhịp cảnh:** không nhạc; lặng 1,2 s sau tin dữ.

**`T099`** (`NGƯỜI DẪN`) -> `voice/T099_narrator_sc20.wav`
```text
[sober] Huyền viết thư giục Lưu đi ngay trong đêm. Thư đi rồi.
```

**`T100`** (`NGƯỜI DẪN`) -> `voice/T100_narrator_sc20.wav`
```text
Chiều hôm sau, người nhà báo tin: Lưu đã tự kết liễu đời mình.
```

**`T101`** (`NGƯỜI DẪN`) -> `voice/T101_narrator_sc20.wav`
```text
[sad] Lá thư của Huyền còn nằm trên bàn anh, chưa bóc.
```

**`T102`** (`NGƯỜI DẪN`) -> `voice/T102_narrator_sc20.wav`
```text
Xin đừng ai lãng mạn hóa cái chết của một người trẻ.
```

**`T103`** (`NGƯỜI DẪN`) -> `voice/T103_narrator_sc20.wav`
```text
Lưu chết vì tuyệt vọng, vì nghèo, vì bị cả một trật tự xã hội chặn cửa.
```

### `SC-21` — Tang tóc lặng · `T104–T108`
- **Diễn xuất:** [NO-HUMOR] Đều, lạnh.
- **Âm thanh / nhịp cảnh:** tiếng kéo cắt vải.

**`T104`** (`NGƯỜI DẪN`) -> `voice/T104_narrator_sc21.wav`
```text
[sober] Huyền khóc đến khản tiếng. Ngoài phòng khách, thợ vẫn đo áo cưới.
```

**`T105`** (`MẸ HUYỀN`) -> `voice/T105_me_sc21.wav`
```text
[sad] Nín đi con. Họ hàng người ta đang nhìn.
```

**`T106`** (`HUYỀN`) -> `voice/T106_huyen_sc21.wav`
```text
Vâng. Con nín.
```

**`T107`** (`NGƯỜI DẪN`) -> `voice/T107_narrator_sc21.wav`
```text
Ngày nay gọi là ép hôn. Ngày ấy gọi là cha mẹ đặt đâu con ngồi đấy.
```

**`T108`** (`NGƯỜI DẪN`) -> `voice/T108_narrator_sc21.wav`
```text
Ngồi đâu cũng được, miễn là ngồi im.
```

### `SC-22` — Chặng 3 — Lấy chồng · `T109–T110`
- **Diễn xuất:** Đọc thẻ chương, rõ.
- **Âm thanh / nhịp cảnh:** một hồi pháo ngắn.

**`T109`** (`NGƯỜI DẪN`) -> `voice/T109_narrator_sc22.wav`
```text
Cuối tháng, đúng ngày ông phán chọn, Huyền lên xe hoa.
```

**`T110`** (`NGƯỜI DẪN`) -> `voice/T110_narrator_sc22.wav`
```text
Chặng ba: một người vợ bị chồng đem ra làm mồi câu.
```

### `SC-23` — Đám cưới nhà giàu · `T111–T114`
- **Diễn xuất:** Khách rộn ràng đối lập Huyền trống rỗng.
- **Âm thanh / nhịp cảnh:** tiếng chúc tụng.

**`T111`** (`KHÁCH`) -> `voice/T111_khach_sc23.wav`
```text
[excited] Đẹp đôi quá! Cô dâu xinh, chú rể tân thời!
```

**`T112`** (`KIM`) -> `voice/T112_kim_sc23.wav`
```text
Cảm ơn các bác. Nhà em là phải chọn người đẹp nhất.
```

**`T113`** (`NGƯỜI DẪN`) -> `voice/T113_narrator_sc23.wav`
```text
[dryly] Anh cười như vừa rước được món đồ ưng nhất chợ.
```

**`T114`** (`NGƯỜI DẪN`) -> `voice/T114_narrator_sc23.wav`
```text
[sad] Còn cô dâu, suốt buổi, chỉ nhìn đúng một chỗ trên mặt đất.
```

### `SC-24` — Ở riêng như bà hoàng · `T115–T119`
- **Diễn xuất:** Mỉa nhẹ cái tiến bộ.
- **Âm thanh / nhịp cảnh:** tiếng quạt máy.

**`T115`** (`KIM`) -> `voice/T115_kim_sc24.wav`
```text
Ở riêng cho tự do. Có người hầu, em chẳng phải động tay việc gì.
```

**`T116`** (`HUYỀN`) -> `voice/T116_huyen_sc24.wav`
```text
[curious] Thế em làm gì cả ngày?
```

**`T117`** (`KIM`) -> `voice/T117_kim_sc24.wav`
```text
Làm đẹp. Tối đi với anh.
```

**`T118`** (`NGƯỜI DẪN`) -> `voice/T118_narrator_sc24.wav`
```text
[sarcastic] Công việc của cô từ nay là được ngắm.
```

**`T119`** (`NGƯỜI DẪN`) -> `voice/T119_narrator_sc24.wav`
```text
Anh coi vợ là trang sức văn minh: càng nhiều người trầm trồ, chủ nhân càng hãnh diện.
```

### `SC-25` — Kim sùng Âu hóa · `T120–T122`
- **Diễn xuất:** Kim khoe; người dẫn chua.
- **Âm thanh / nhịp cảnh:** nhạc khiêu vũ.

**`T120`** (`KIM`) -> `voice/T120_kim_sc25.wav`
```text
[excited] Giới thiệu các anh, vợ tôi. Nhảy khéo, nói chuyện cũng khéo.
```

**`T121`** (`NGƯỜI DẪN`) -> `voice/T121_narrator_sc25.wav`
```text
[dryly] Anh giới thiệu vợ theo đúng thứ tự anh giới thiệu xe: dáng trước, máy sau.
```

**`T122`** (`NGƯỜI DẪN`) -> `voice/T122_narrator_sc25.wav`
```text
Huyền được tự do, nhưng là thứ tự do của con chim được sơn vàng rồi thả vào phòng khách cho thiên hạ ngắm.
```

### `SC-26` — Tân xuất hiện · `T123–T125`
- **Diễn xuất:** Giới thiệu nhân vật, sắc.
- **Âm thanh / nhịp cảnh:** nhạc hạ một nhịp.

**`T123`** (`TÂN`) -> `voice/T123_tan_sc26.wav`
```text
Lâu nay nghe tiếng bà Kim, giờ mới được gặp. Người ta kể vẫn còn thiếu.
```

**`T124`** (`NGƯỜI DẪN`) -> `voice/T124_narrator_sc26.wav`
```text
[mischievously] Ông Tân. Miệng ngọt như mía lùi, mắt tính nhẩm như bà hàng vàng.
```

**`T125`** (`NGƯỜI DẪN`) -> `voice/T125_narrator_sc26.wav`
```text
Ông nhìn phụ nữ như nhìn món hàng sắp ngã giá.
```

### `SC-27` — Chồng đưa vợ ra giao thiệp · `T126–T130`
- **Diễn xuất:** Kim tính toán, tỉnh bơ.
- **Âm thanh / nhịp cảnh:** tiếng ly chạm.

**`T126`** (`KIM`) -> `voice/T126_kim_sc27.wav`
```text
Em tiếp ông Tân cho chu đáo. Mối làm ăn này anh cần.
```

**`T127`** (`HUYỀN`) -> `voice/T127_huyen_sc27.wav`
```text
[confused] Chu đáo là thế nào, anh?
```

**`T128`** (`KIM`) -> `voice/T128_kim_sc27.wav`
```text
[dryly] Cười nhiều vào. Đừng để khách buồn.
```

**`T129`** (`NGƯỜI DẪN`) -> `voice/T129_narrator_sc27.wav`
```text
Người đẩy cô ngồi cạnh ông Tân, đêm hôm ấy, là chồng cô.
```

**`T130`** (`NGƯỜI DẪN`) -> `voice/T130_narrator_sc27.wav`
```text
Còn Huyền, người vợ bị đem ra làm mồi câu quan hệ, lại tưởng mình được yêu thật.
```

### `SC-28` — Vụng trộm bắt đầu · `T131–T138`
- **Diễn xuất:** Tân trơn tru; Huyền nửa tin nửa ngờ.
- **Âm thanh / nhịp cảnh:** phố ngoài cửa kính.

**`T131`** (`TÂN`) -> `voice/T131_tan_sc28.wav`
```text
Ở cạnh tôi, em mới đúng là em. Anh ấy chỉ biết đem em ra khoe.
```

**`T132`** (`HUYỀN`) -> `voice/T132_huyen_sc28.wav`
```text
[curious] Câu này ông nói với mấy người rồi?
```

**`T133`** (`TÂN`) -> `voice/T133_tan_sc28.wav`
```text
[surprised] Trời đất, em là người đầu tiên!
```

**`T134`** (`HUYỀN`) -> `voice/T134_huyen_sc28.wav`
```text
[dryly] Đầu tiên trong tuần này?
```

**`T135`** (`TÂN`) -> `voice/T135_tan_sc28.wav`
```text
Đầu tiên mà tôi nói thật lòng. Tin tôi đi.
```

**`T136`** (`NGƯỜI DẪN`) -> `voice/T136_narrator_sc28.wav`
```text
Cô biết câu ấy nghe quen. Nhưng đã lâu lắm không ai hỏi cô đang buồn gì.
```

**`T137`** (`NGƯỜI DẪN`) -> `voice/T137_narrator_sc28.wav`
```text
Lời thề của kẻ đào hoa rẻ hơn vé xem hát, mà Huyền thì đang khát được tin.
```

**`T138`** (`NGƯỜI DẪN`) -> `voice/T138_narrator_sc28.wav`
```text
Người khát nước lâu ngày, ai đưa ly nước cũng tưởng ân nhân, đâu biết trong ly có thuốc.
```

### `SC-29` — Kim khen vợ tân thời · `T139–T141`
- **Diễn xuất:** Deadpan, để khán giả tự cười.
- **Âm thanh / nhịp cảnh:** tiếng cười khách.

**`T139`** (`KIM`) -> `voice/T139_kim_sc29.wav`
```text
[excited] Vợ tôi tân thời lắm, giao thiệp rộng lắm!
```

**`T140`** (`NGƯỜI DẪN`) -> `voice/T140_narrator_sc29.wav`
```text
[dryly] Rộng thật.
```

**`T141`** (`NGƯỜI DẪN`) -> `voice/T141_narrator_sc29.wav`
```text
Rộng đến mức dẫn thẳng vào vòng tay người khác.
```

### `SC-30` — Say men tự do · `T142–T146`
- **Diễn xuất:** Nhịp say rồi hụt.
- **Âm thanh / nhịp cảnh:** nhạc dâng rồi tắt trước câu tự hỏi.

**`T142`** (`NGƯỜI DẪN`) -> `voice/T142_narrator_sc30.wav`
```text
Cô nhận quà, nhận hẹn, và nói dối ngày một trơn.
```

**`T143`** (`HUYỀN`) -> `voice/T143_huyen_sc30.wav`
```text
Mình đang trả thù anh ấy, hay đang tự lừa mình?
```

**`T144`** (`NGƯỜI DẪN`) -> `voice/T144_narrator_sc30.wav`
```text
Câu ấy cô viết trong vở, rồi gạch đi, rồi lại viết.
```

**`T145`** (`NGƯỜI DẪN`) -> `voice/T145_narrator_sc30.wav`
```text
[sarcastic] Xã hội ấy càng hô hào văn minh, càng buôn bán con người tinh vi hơn.
```

**`T146`** (`NGƯỜI DẪN`) -> `voice/T146_narrator_sc30.wav`
```text
Chỉ khác là hóa đơn được viết bằng lời hoa mỹ.
```

### `SC-31` — Dấu hiệu bị phát hiện · `T147–T149`
- **Diễn xuất:** Căng dần, câu ngắn.
- **Âm thanh / nhịp cảnh:** tiếng ngăn kéo.

**`T147`** (`NGƯỜI HẦU`) -> `voice/T147_nguoihau_sc31.wav`
```text
Thưa ông, sáng nay có người đưa thư cho bà.
```

**`T148`** (`KIM`) -> `voice/T148_kim_sc31.wav`
```text
Đưa đây.
```

**`T149`** (`NGƯỜI DẪN`) -> `voice/T149_narrator_sc31.wav`
```text
Anh đọc hết. Đọc lại lần nữa. Rồi gấp làm tư, bỏ vào túi áo.
```

### `SC-32` — Kim bắt gặp · `T150–T156`
- **Diễn xuất:** Đỉnh cao trào. Kim sĩ diện; Huyền bùng.
- **Âm thanh / nhịp cảnh:** không nhạc.

**`T150`** (`NGƯỜI DẪN`) -> `voice/T150_narrator_sc32.wav`
```text
[dryly] Đối chất nổ ra trong phòng khách sang trọng, nơi mọi thứ đều đắt tiền, trừ sự thật.
```

**`T151`** (`KIM`) -> `voice/T151_kim_sc32.wav`
```text
Cô làm nhục tôi trước cả cái đất Hà Nội này!
```

**`T152`** (`HUYỀN`) -> `voice/T152_huyen_sc32.wav`
```text
[confident] Ai bảo tôi ngồi cạnh ông ta? Ai bảo tôi phải cười?
```

**`T153`** (`KIM`) -> `voice/T153_kim_sc32.wav`
```text
[measured] Tôi bảo cô tiếp khách. Tôi không bảo cô yêu khách.
```

**`T154`** (`HUYỀN`) -> `voice/T154_huyen_sc32.wav`
```text
[sarcastic] Anh dặn kỹ quá. Chỉ quên hỏi vợ anh có phải là người không.
```

**`T155`** (`KIM`) -> `voice/T155_kim_sc32.wav`
```text
Từ mai cô xuống bếp. Cái nhà này không còn bà chủ nào hết.
```

**`T156`** (`HUYỀN`) -> `voice/T156_huyen_sc32.wav`
```text
Bà chủ? Tôi là món đồ anh đem khoe. Đồ hỏng thì anh cất xuống bếp.
```

### `SC-33` — Giáng xuống con sen · `T157–T158`
- **Diễn xuất:** Tương phản, không đùa trên nỗi đau.
- **Âm thanh / nhịp cảnh:** tiếng chổi tre.

**`T157`** (`NGƯỜI DẪN`) -> `voice/T157_narrator_sc33.wav`
```text
Người đàn bà tân thời nhất phố, sáng hôm sau mặc áo nâu, cầm chổi.
```

**`T158`** (`NGƯỜI DẪN`) -> `voice/T158_narrator_sc33.wav`
```text
Kim không đuổi cô. Đuổi thì mất mặt.
```

### `SC-34` — Nhẫn nhục chờ tha thứ · `T159–T162`
- **Diễn xuất:** Đều như ngày tháng.
- **Âm thanh / nhịp cảnh:** tiếng bát chạm.

**`T159`** (`NGƯỜI HẦU`) -> `voice/T159_nguoihau_sc34.wav`
```text
[sad] Bà ơi, con để phần bà ít canh nóng nhé?
```

**`T160`** (`HUYỀN`) -> `voice/T160_huyen_sc34.wav`
```text
Đừng. Ông ấy thấy thì em mất việc.
```

**`T161`** (`NGƯỜI DẪN`) -> `voice/T161_narrator_sc34.wav`
```text
Cô ngồi ăn một mình, quay lưng ra cửa.
```

**`T162`** (`NGƯỜI DẪN`) -> `voice/T162_narrator_sc34.wav`
```text
Trong nhà này, cô không có thân phận. Cô chỉ có giá, và giá đã rớt.
```

### `SC-35` — Tìm Tân cầu cứu · `T163–T165`
- **Diễn xuất:** Run, bám víu.
- **Âm thanh / nhịp cảnh:** tiếng gõ cửa.

**`T163`** (`NGƯỜI DẪN`) -> `voice/T163_narrator_sc35.wav`
```text
Một chiều, cô trốn đi, gõ đúng cánh cửa từng mở sẵn cho mình.
```

**`T164`** (`HUYỀN`) -> `voice/T164_huyen_sc35.wav`
```text
Anh Tân, nhà tôi biết hết rồi. Anh đưa em đi.
```

**`T165`** (`HUYỀN`) -> `voice/T165_huyen_sc35.wav`
```text
[sad] Anh từng bảo chưa gặp ai như em.
```

### `SC-36` — Tân thoái thác · `T166–T168`
- **Diễn xuất:** Tân lạnh dần; Huyền sững rồi sắc.
- **Âm thanh / nhịp cảnh:** đồng hồ.

**`T166`** (`TÂN`) -> `voice/T166_tan_sc36.wav`
```text
Chuyện này khó lắm em. Anh còn gia đình, còn danh dự.
```

**`T167`** (`HUYỀN`) -> `voice/T167_huyen_sc36.wav`
```text
[sarcastic] Lúc anh thề, danh dự của anh đi đâu?
```

**`T168`** (`TÂN`) -> `voice/T168_tan_sc36.wav`
```text
Em đừng làm khó nhau. Anh sẽ lo cho em một khoản.
```

### `SC-37` — Hai nhẫn kim cương · `T169–T171`
- **Diễn xuất:** Lặng trước, rồi trầm.
- **Âm thanh / nhịp cảnh:** lặng 1,0 s; tiếng nhẫn chạm gỗ.

**`T169`** (`NGƯỜI DẪN`) -> `voice/T169_narrator_sc37.wav`
```text
Hắn đặt lên bàn hai chiếc nhẫn kim cương, nhẹ tay như trả tiền nước.
```

**`T170`** (`NGƯỜI DẪN`) -> `voice/T170_narrator_sc37.wav`
```text
[sad] Tình yêu hóa thành hóa đơn, và hóa đơn còn được trả bằng trang sức cho sang.
```

**`T171`** (`NGƯỜI DẪN`) -> `voice/T171_narrator_sc37.wav`
```text
Cô nhìn hai chiếc nhẫn rất lâu. Rồi đẩy chúng về phía hắn.
```

### `SC-38` — Từ chối và bỏ về · `T172–T174`
- **Diễn xuất:** Kiêu hãnh, rõ chữ; rồi người dẫn hạ.
- **Âm thanh / nhịp cảnh:** mưa to.

**`T172`** (`HUYỀN`) -> `voice/T172_huyen_sc38.wav`
```text
Anh cất đi. Em đã mất nhiều thứ, nhưng không bán mình với giá ấy.
```

**`T173`** (`NGƯỜI DẪN`) -> `voice/T173_narrator_sc38.wav`
```text
[sad] Cô đi trong mưa, đầu ngẩng cao, trong túi còn đúng mấy hào.
```

**`T174`** (`NGƯỜI DẪN`) -> `voice/T174_narrator_sc38.wav`
```text
Kiêu hãnh đấy. Nhưng kiêu hãnh không nấu được cơm, không trả được tiền trọ, không làm xã hội bớt khinh.
```

### `SC-39` — Xó bếp dài ngày · `T175–T176`
- **Diễn xuất:** Mệt, chậm.
- **Âm thanh / nhịp cảnh:** nước nhỏ giọt.

**`T175`** (`NGƯỜI DẪN`) -> `voice/T175_narrator_sc39.wav`
```text
[sad] Về đến nhà, cửa trước đã khóa. Cô vào bằng cửa bếp.
```

**`T176`** (`HUYỀN`) -> `voice/T176_huyen_sc39.wav`
```text
Mình phải bắt hắn nhìn mặt mình một lần nữa.
```

### `SC-40` — Bán nữ trang · `T177–T179`
- **Diễn xuất:** Quyết liệt, thực tế.
- **Âm thanh / nhịp cảnh:** cân vàng.

**`T177`** (`NGƯỜI DẪN`) -> `voice/T177_narrator_sc40.wav`
```text
Của hồi môn còn lại đúng một đôi vòng và một cái kiềng.
```

**`T178`** (`HUYỀN`) -> `voice/T178_huyen_sc40.wav`
```text
Ông cân giúp tôi. Tôi bán cả.
```

**`T179`** (`NGƯỜI DẪN`) -> `voice/T179_narrator_sc40.wav`
```text
Đôi vòng mẹ đeo cho ngày cưới đổi được một xấp bạc và một chuyến đi.
```

### `SC-41` — Đường tìm người · `T180–T183`
- **Diễn xuất:** Nhịp hành trình cạn dần.
- **Âm thanh / nhịp cảnh:** bánh xe lửa.

**`T180`** (`NGƯỜI DẪN`) -> `voice/T180_narrator_sc41.wav`
```text
Cô tìm qua ga, qua phố, qua ba nhà trọ. Tiền vơi dần.
```

**`T181`** (`HUYỀN`) -> `voice/T181_huyen_sc41.wav`
```text
Nhắn với ông Tân là có người đợi.
```

**`T182`** (`NGƯỜI HẦU`) -> `voice/T182_nguoihau_sc41.wav`
```text
[dryly] Ông chủ đi vắng ạ.
```

**`T183`** (`NGƯỜI DẪN`) -> `voice/T183_narrator_sc41.wav`
```text
Cửa sổ trên gác, có người vừa kéo rèm.
```

### `SC-42` — Chặng 4 — Trụy lạc · `T184–T185`
- **Diễn xuất:** [NO-HUMOR] Nặng, ngắt rõ.
- **Âm thanh / nhịp cảnh:** lặng 0,8 s trước câu.

**`T184`** (`NGƯỜI DẪN`) -> `voice/T184_narrator_sc42.wav`
```text
[sober] Không nhà, không tiền, cha mẹ đóng cửa. Năm ấy Hà Nội lạnh sớm.
```

**`T185`** (`NGƯỜI DẪN`) -> `voice/T185_narrator_sc42.wav`
```text
Một người đàn bà như thế còn mấy con đường mở ra? Tôi đếm giúp: không đường nào cả.
```

### `SC-43` — Không còn đường lui · `T186–T190`
- **Diễn xuất:** Bà chủ ngọt mà đanh.
- **Âm thanh / nhịp cảnh:** tiếng quạt giấy.

**`T186`** (`BÀ CHỦ`) -> `voice/T186_bachu_sc43.wav`
```text
[warmly] Cháu đói thì ăn đi đã. Tiền nong tính sau.
```

**`T187`** (`NGƯỜI DẪN`) -> `voice/T187_narrator_sc43.wav`
```text
[dryly] Ba hôm sau, tiền nong được tính thật.
```

**`T188`** (`BÀ CHỦ`) -> `voice/T188_bachu_sc43.wav`
```text
Cơm, áo, giường nằm, cô có cả. Đời này ai chẳng bán một thứ gì.
```

**`T189`** (`BÀ CHỦ`) -> `voice/T189_bachu_sc43.wav`
```text
[dryly] Người ta bán chữ, bán hàng. Mình bán nụ cười. Khác nhau cái biển hiệu.
```

**`T190`** (`NGƯỜI DẪN`) -> `voice/T190_narrator_sc43.wav`
```text
Kẻ buôn người giỏi nhất không bao giờ dọa. Họ chỉ nói đúng điều con mồi muốn nghe.
```

### `SC-44` — Vào làng chơi · `T191–T195`
- **Diễn xuất:** Huyền cười đắng, tỉnh táo.
- **Âm thanh / nhịp cảnh:** tiếng ngòi bút.

**`T191`** (`HUYỀN`) -> `voice/T191_huyen_sc44.wav`
```text
[dryly] Cha tôi gả tôi, chồng tôi dùng tôi, người tình trả giá tôi. Giờ đến bà.
```

**`T192`** (`BÀ CHỦ`) -> `voice/T192_bachu_sc44.wav`
```text
Ở đây ít ra cô biết giá của mình.
```

**`T193`** (`HUYỀN`) -> `voice/T193_huyen_sc44.wav`
```text
[sad] Bà ghi đi. Đừng ghi tên thật.
```

**`T194`** (`NGƯỜI DẪN`) -> `voice/T194_narrator_sc44.wav`
```text
Bà chủ chấm mực, viết một cái tên lạ. Chữ bà rất đẹp.
```

**`T195`** (`NGƯỜI DẪN`) -> `voice/T195_narrator_sc44.wav`
```text
Câu của bà đau vì nó đúng một nửa, và nửa đúng ấy là bản cáo trạng của cả xã hội.
```

### `SC-45` — Đêm đầu tiên · `T196`
- **Diễn xuất:** [NO-HUMOR] Rất chậm.
- **Âm thanh / nhịp cảnh:** không nhạc.

**`T196`** (`NGƯỜI DẪN`) -> `voice/T196_narrator_sc45.wav`
```text
[sober] Đêm đầu tiên, cuốn vở chỉ có một dòng: hôm nay tôi không soi gương.
```

### `SC-46` — Khách đủ hạng · `T197–T201`
- **Diễn xuất:** Châm biếm khách, nhịp dồn.
- **Âm thanh / nhịp cảnh:** tiếng chén, cười khàn.

**`T197`** (`NGƯỜI DẪN`) -> `voice/T197_narrator_sc46.wav`
```text
[sarcastic] Khách đủ hạng. Ông ban ngày giảng luân lý, có ông làm thơ về trinh tiết.
```

**`T198`** (`KHÁCH`) -> `voice/T198_khach_sc46.wav`
```text
Cái nhà này là nỗi nhục của phong hóa!
```

**`T199`** (`KHÁCH`) -> `voice/T199_khach_sc46.wav`
```text
Cho thêm ấm trà.
```

**`T200`** (`NGƯỜI DẪN`) -> `voice/T200_narrator_sc46.wav`
```text
[dryly] “Nỗi nhục của phong hóa” ấy đóng cửa lúc hai giờ sáng, ông ấy về sau cùng.
```

**`T201`** (`NGƯỜI DẪN`) -> `voice/T201_narrator_sc46.wav`
```text
[sarcastic] Ban đêm họ gặp nhau ở đây, và không ai nhận ra ai. Tiện thật.
```

### `SC-47` — Sành sỏi dần · `T202–T204`
- **Diễn xuất:** Mệt, đều.
- **Âm thanh / nhịp cảnh:** nắp hộp phấn.

**`T202`** (`BÀ CHỦ`) -> `voice/T202_bachu_sc47.wav`
```text
Cười lên. Mắt cũng phải cười.
```

**`T203`** (`HUYỀN`) -> `voice/T203_huyen_sc47.wav`
```text
Cười thế này được chưa ạ?
```

**`T204`** (`NGƯỜI DẪN`) -> `voice/T204_narrator_sc47.wav`
```text
[sad] Được. Được đến mức chính cô cũng không phân biệt nổi.
```

### `SC-48` — Tiền và tủi nhục · `T205–T206`
- **Diễn xuất:** Đều, chua.
- **Âm thanh / nhịp cảnh:** tiếng tiền giấy.

**`T205`** (`HUYỀN`) -> `voice/T205_huyen_sc48.wav`
```text
Trả bà chủ, trả tiền áo, trả tiền phấn. Còn lại ba đồng.
```

**`T206`** (`NGƯỜI DẪN`) -> `voice/T206_narrator_sc48.wav`
```text
Nợ cũ vơi một đồng thì bà chủ lại biên thêm một món mới.
```

### `SC-49` — Bệnh và sợ hãi · `T207–T209`
- **Diễn xuất:** Nhỏ, thương.
- **Âm thanh / nhịp cảnh:** ho khan.

**`T207`** (`NGƯỜI DẪN`) -> `voice/T207_narrator_sc49.wav`
```text
[sad] Rồi cô ốm. Thầy thuốc xem xong, kê đơn, không nhìn vào mắt cô.
```

**`T208`** (`HUYỀN`) -> `voice/T208_huyen_sc49.wav`
```text
Còn chữa được không, thưa thầy?
```

**`T209`** (`NGƯỜI DẪN`) -> `voice/T209_narrator_sc49.wav`
```text
Ông bảo còn, nếu nghỉ. Bà chủ bảo nghỉ thì ai trả nợ.
```

### `SC-50` — Bạn cũ xa lánh · `T210–T212`
- **Diễn xuất:** Lạnh, ngắn.
- **Âm thanh / nhịp cảnh:** phố ban ngày.

**`T210`** (`BẠN GÁI`) -> `voice/T210_bangai_sc50.wav`
```text
[surprised] Huyền? Không, chắc tôi nhầm người.
```

**`T211`** (`HUYỀN`) -> `voice/T211_huyen_sc50.wav`
```text
Vâng. Chị nhầm.
```

**`T212`** (`NGƯỜI DẪN`) -> `voice/T212_narrator_sc50.wav`
```text
[sad] Người từng rủ cô đi khiêu vũ kéo tay chồng rảo bước.
```

### `SC-51` — Nhớ Nàng Thơ · `T213–T214`
- **Diễn xuất:** Đau, tự cười.
- **Âm thanh / nhịp cảnh:** trống trường vang xa rồi tắt.

**`T213`** (`NGƯỜI DẪN`) -> `voice/T213_narrator_sc51.wav`
```text
Đáy rương còn một chiếc áo dài trắng đã ngả màu.
```

**`T214`** (`HUYỀN`) -> `voice/T214_huyen_sc51.wav`
```text
[sad] Mặc không vừa nữa. Vứt thì không nỡ.
```

### `SC-52` — Cuốn vở bắt đầu · `T215–T216`
- **Diễn xuất:** Chậm, sáng lên một ý chí.
- **Âm thanh / nhịp cảnh:** mưa nhỏ, ngòi bút.

**`T215`** (`NGƯỜI DẪN`) -> `voice/T215_narrator_sc52.wav`
```text
Một đêm mưa, cô lật cuốn vở sang trang trắng và viết ngay ngắn từ dòng đầu.
```

**`T216`** (`HUYỀN`) -> `voice/T216_huyen_sc52.wav`
```text
Tôi tên là Huyền. Tôi viết tên thật, lần này thôi.
```

### `SC-53` — Viết để cảnh tỉnh · `T217–T220`
- **Diễn xuất:** Đọc chữ viết, miệng không nhép.
- **Âm thanh / nhịp cảnh:** giọng gần, khô, không vang.

**`T217`** (`HUYỀN`) -> `voice/T217_huyen_sc53.wav`
```text
Nếu có cô gái nào đọc đến đây, xin cứ hỏi. Hỏi cho đến khi có người trả lời.
```

**`T218`** (`HUYỀN`) -> `voice/T218_huyen_sc53.wav`
```text
[sad] Nếu có bậc cha mẹ nào đọc đến đây, xin nghe con mình nói hết một câu.
```

**`T219`** (`NGƯỜI DẪN`) -> `voice/T219_narrator_sc53.wav`
```text
Cô viết mười bảy đêm. Đêm nào bà chủ cũng tính thêm tiền dầu.
```

**`T220`** (`NGƯỜI DẪN`) -> `voice/T220_narrator_sc53.wav`
```text
[thoughtful] Đó là thứ duy nhất trong đời cô không ai mua được, không ai bán được: sự thật của chính cô.
```

### `SC-54` — Quay lại khung mở · `T221`
- **Diễn xuất:** Trở lại đêm mở khung, trầm.
- **Âm thanh / nhịp cảnh:** lặng 0,6 s.

**`T221`** (`NGƯỜI DẪN`) -> `voice/T221_narrator_sc54.wav`
```text
Đó là cuốn vở cô đặt vào tay tôi đêm ấy. Tay cô run, mắt thì ráo.
```

### `SC-55` — Lời Huyền gửi lại · `T222–T224`
- **Diễn xuất:** Khàn, dứt khoát.
- **Âm thanh / nhịp cảnh:** nhạc rất mỏng.

**`T222`** (`HUYỀN`) -> `voice/T222_huyen_sc55.wav`
```text
[measured] Anh cầm lấy. Đừng thương hại tôi, thương hại thì ai cho cũng được.
```

**`T223`** (`HUYỀN`) -> `voice/T223_huyen_sc55.wav`
```text
Chỉ xin kể cho đúng: tôi không sinh ra đã thế này.
```

**`T224`** (`HUYỀN`) -> `voice/T224_huyen_sc55.wav`
```text
Kể cả những chỗ tôi sai. Đừng sửa giúp tôi.
```

### `SC-56` — Quý lặng người · `T225–T227`
- **Diễn xuất:** [NO-HUMOR] Nghẹn rồi buông.
- **Âm thanh / nhịp cảnh:** không nhạc.

**`T225`** (`QUÝ`) -> `voice/T225_quy_sc56.wav`
```text
[sad] Ngày xưa anh chỉ biết yêu một Nàng Thơ trong thơ của anh.
```

**`T226`** (`QUÝ`) -> `voice/T226_quy_sc56.wav`
```text
Anh chưa một lần hỏi em đang nghĩ gì.
```

**`T227`** (`HUYỀN`) -> `voice/T227_huyen_sc56.wav`
```text
Hôm nay anh hỏi được rồi đấy. Muộn thôi.
```

### `SC-57` — Người kể khép vở · `T228`
- **Diễn xuất:** Lặng, nặng.
- **Âm thanh / nhịp cảnh:** tiếng gấp bìa.

**`T228`** (`NGƯỜI DẪN`) -> `voice/T228_narrator_sc57.wav`
```text
Quý không nhặt mũ. Tôi cầm cuốn vở bằng cả hai tay.
```

### `SC-58` — Đêm mưa phố vắng · `T229`
- **Diễn xuất:** Chậm, hình ảnh cuối về Huyền.
- **Âm thanh / nhịp cảnh:** mưa, cửa gỗ.

**`T229`** (`NGƯỜI DẪN`) -> `voice/T229_narrator_sc58.wav`
```text
[sad] Cửa khép lại sau lưng chúng tôi. Đèn đỏ vẫn sáng. Huyền ở lại bên trong.
```

### `SC-59` — Trang vở cuối · `T230`
- **Diễn xuất:** Đọc chậm.
- **Âm thanh / nhịp cảnh:** lật trang cuối.

**`T230`** (`HUYỀN`) -> `voice/T230_huyen_sc59.wav`
```text
Kể từ đầu. Đừng cắt lấy đoạn giữa rồi kết tội tôi.
```

### `SC-60` — Bình minh Hà Nội · `T231`
- **Diễn xuất:** Sáng, chua nhẹ.
- **Âm thanh / nhịp cảnh:** tiếng rao, xe kéo.

**`T231`** (`NGƯỜI DẪN`) -> `voice/T231_narrator_sc60.wav`
```text
Trời sáng. Xe kéo chạy, hàng phở mở, người lương thiện đi làm, sạch sẽ và bận rộn.
```

### `SC-61` — Thẻ đúc kết · `T232–T236`
- **Diễn xuất:** Liệt kê có ngắt, không kết tội.
- **Âm thanh / nhịp cảnh:** bốn nhịp trống nhẹ.

**`T232`** (`NGƯỜI DẪN`) -> `voice/T232_narrator_sc61.wav`
```text
Một đứa trẻ hỏi mà không ai đáp. Một thiếu nữ ra phố không ai dặn.
```

**`T233`** (`NGƯỜI DẪN`) -> `voice/T233_narrator_sc61.wav`
```text
Một người vợ bị chồng đem ra tiếp khách. Một người đàn bà bị ghi vào sổ nợ.
```

**`T234`** (`NGƯỜI DẪN`) -> `voice/T234_narrator_sc61.wav`
```text
[curious] Vậy lỗi ở ai? Ở Huyền, người đã tò mò, đã yêu, đã vụng trộm, đã không chịu ngồi im trong lồng?
```

**`T235`** (`NGƯỜI DẪN`) -> `voice/T235_narrator_sc61.wav`
```text
Ở cha mẹ giấu giếm rồi ép gả? Ở Kim đem vợ làm mồi, Tân mua tình bằng nhẫn, bà chủ mua người bằng cơm áo?
```

**`T236`** (`NGƯỜI DẪN`) -> `voice/T236_narrator_sc61.wav`
```text
Hay ở cả một xã hội Âu hóa nửa mùa: miệng hô tự do, tay giữ xiềng xích?
```

### `SC-62` — Hỏi khán giả · `T237–T239`
- **Diễn xuất:** Hỏi thật, chờ câu trả lời.
- **Âm thanh / nhịp cảnh:** lặng 1,0 s sau câu hỏi.

**`T237`** (`NGƯỜI DẪN`) -> `voice/T237_narrator_sc62.wav`
```text
Tôi không giảng đạo. Vũ Trọng Phụng cũng không. Tôi chỉ hỏi bạn một câu.
```

**`T238`** (`NGƯỜI DẪN`) -> `voice/T238_narrator_sc62.wav`
```text
[curious] Theo bạn, chỉ cần một người trong số họ làm khác đi, thì là ai, và khi nào?
```

**`T239`** (`NGƯỜI DẪN`) -> `voice/T239_narrator_sc62.wav`
```text
Viết cho tôi ở phần bình luận. Cả khi bạn nghĩ lỗi có phần của Huyền.
```

### `SC-63` — Tease series · `T240–T241`
- **Diễn xuất:** Ấm, mời, không lấn bi kịch.
- **Âm thanh / nhịp cảnh:** nhạc chủ đề nhẹ.

**`T240`** (`NGƯỜI DẪN`) -> `voice/T240_narrator_sc63.wav`
```text
[warmly] Hẹn gặp bạn ở tác phẩm văn học Việt tiếp theo, trên kênh Thế Giới Truyện Cổ Tích.
```

**`T241`** (`NGƯỜI DẪN`) -> `voice/T241_narrator_sc63.wav`
```text
Nơi những số phận cũ được kể lại cho đúng, không tô hồng, không kết tội vội.
```

### `SC-64` — Credits · `T242`
- **Diễn xuất:** Trung tính, rõ.
- **Âm thanh / nhịp cảnh:** nhạc tắt dần.

**`T242`** (`NGƯỜI DẪN`) -> `voice/T242_narrator_sc64.wav`
```text
Kể lại theo tiểu thuyết Làm Đĩ của Vũ Trọng Phụng.
```

---

## 5. Voice Quality Gate

| Kiểm mục | Phương pháp | Kết quả | Ghi chú |
| :--- | :--- | :--- | :--- |
| Đồng bộ `05` ↔ `05b` & thẻ | `check_voice_sync.py`, `strip_voice_tags.py` | **PASS** (`2026-12-22`) | `[SINGLE_STREAM] §3b=0, §4=242, §4b=0, tagged=95 (39.3%)` |
| Hàng rào diễn xuất (`Common` + `AMN-16`) | `check_voice_acting.py --profile amn16` | **0 fail, 1 warn** (`2026-12-22`) | `VA-C01`: `12/12` vai 1:1 · `VA-C06`: sạch `SC-20, 21, 42, 45, 56` · `VA-N16-03` (`SC-18` `T085→T087`, giữ độ rơi tương phản chủ đích) |
| Đọc nhầm thẻ và tên riêng | Scribe STT / Whisper local | Chưa chạy | Chạy sàng sau khi chốt `Voice ID` & gen take đại diện (`$0.20/giờ` batch Scribe hoặc Whisper local miễn phí) |
| Nghe thử `Scratch A/B` (`Trọng Nhân`) | Owner nghe `1×` (MCP flow `Q2XVzYS5jrMydhY4NCl6`) | **PASS từng phần** (`2026-12-22`) | `12` take (`455` credits): PASS `[dryly]`, `[thoughtful]`, `[warmly]`, `[chuckles]` (`T032`), `[mischievously]` (`T058`), `[sarcastic]` (`T197`), `xi-vi` (`T091`). Lỗi `"/pa.ʁi/"` (`T044_B`) → cấm IPA nội tuyến `VI`. Chưa test: `T043` (`[excited]`), `T099` (`[sober]`), và **`11` vai `K2` còn lại** (ưu tiên `HUYỀN` `50` câu) |
| `8` tiêu chí (`rules/03 §3`) | Nghe audio thật | Chờ đủ giọng `K2` | Chưa có audio full batch |
| Thời lượng và chi phí thật | Đo tệp `.mp3`/`.wav` qua `gen_elevenlabs_tts.py` | Chưa đo (`dry-run`: `14.166` ký tự) | Tạm tính `AA-23`: ~`18,1` phút (@`194` tiếng/phút `Trọng Nhân`) hoặc ~`23,5` phút (@`145` tiếng/phút) |

### 5a. Danh sách Re-render / Kiểm lại *(cập nhật `2026-12-22`)*
- **Trạng thái kho audio bản dài:** chưa chạy batch `242` câu (`0` take full batch để kế thừa `PASS`). Mọi chỉnh sửa dưới đây áp dụng trước khi gen chính thức bằng `gen_elevenlabs_tts.py`:
  - **Đổi lời / phiên âm (`05` ↔ `05b`):** `T015`, `T019` (`vét`), `T029`, `T035`, `T044` (`Pa-ri`), `T072`, `T091` (`vét`, `xi-vi`), `T113`, `T122`, `T197`, `T200`.
  - **Đổi Audio Tag diễn xuất:** `T014` (`[mischievously]`), `T058` (`[mischievously]`), `T091` (`[dryly]`), `T151` (bỏ `[surprised]`), `T164` (bỏ `[excited]`), `T167` (`[sarcastic]`), `T186` (`[warmly]`), `T187` (`[dryly]`), `T189` (`[dryly]`), `T201` (`[sarcastic]`), `T220` (`[thoughtful]`), `T222` (`[measured]`), `T240` (`[warmly]`).
  - **Hàng xóm Request Stitching (`scope=speaker`) cần lưu ý khi gen/vá:** `T012`, `T016`, `T020`, `T043`, `T045`, `T056`, `T059`, `T089`, `T097`, `T153`, `T188`, `T190`, `T200`, `T223`, `T241`.
- **Hồ sơ thiếu trước Layer 6 / Cổng 1:** chưa có `long/03_DIRECTOR_BLUEPRINT.md`, `long/vi/06_VISUAL_STORYBOARD.md`, `long/vi/06b_AUDIO_DESIGN.md`; `05b` hiện dùng ghi chú diễn xuất ngắn 1 dòng mỗi cảnh (chưa bung bảng `§3a` 5 yếu tố).
