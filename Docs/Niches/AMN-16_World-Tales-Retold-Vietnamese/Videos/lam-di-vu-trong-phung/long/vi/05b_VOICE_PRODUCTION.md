# 05b — Hồ sơ Sản xuất Giọng đọc · Làm Đĩ (Single-Stream · Audio Tags)

- **Video:** Làm Đĩ (`lam-di-vu-trong-phung`), bản dài 16:9, tiếng Việt
- **Ngày cập nhật:** 2026-12-23 (đồng bộ lại toàn bộ theo script owner duyệt cảnh 22–64, skill `direct-voice-acting`)
- **Trạng thái:** 🟡 Rev 5 đồng bộ SC-01..64, chờ owner duyệt 05B. **Chưa gen giọng, chưa push**; Tier C credit và real-ear gate pending.
- **Kịch bản đối chiếu:** [05_SCRIPT.md](05_SCRIPT.md), 64 cảnh, **236 câu** (`T001–T232` + `T135.1`, `T135.2`, `T142.1`, `T180.1`), đồng bộ 1:1 T-ID.
- **Thay đổi đợt này:** hài tỉnh bơ người dẫn, gợi cảm tinh tế cảnh trưởng thành, T135.1/T135.2 nhân quả tai tiếng, T142.1 bình luận đời, T180.1 bà chủ trả lời thay mẹ, cảnh 34 viết lại, cảnh 49 bỏ bệnh thành mệt mỏi, bỏ tên kênh cảnh 63.

---

## 1. Cấu hình giọng

- **Kiểu kể:** K2, nhiều giọng, mỗi vai một giọng khóa cho cả tập.
- **Model:** `eleven_v4`, `language_code="vi"`, mỗi câu một tệp, khoảng nghỉ nằm ở timeline ngoài TTS.
- **Phương thức:** Scratch A/B ≤10 take nghe trước; full batch dùng Python REST + Request Stitching cùng vai/cùng cảnh, `--dry-run` trước. Chưa chạy vì chưa duyệt credit.
- **Thông số đề xuất:** `stability=0.42`, `similarity_boost=0.78`; không gửi `style`, `speed`, SSML.
- **Audio Tags còn giữ:** `dryly`, `sober`, `measured`, `warmly`. Cấm tag minh họa cảm xúc bề mặt sad/excited/curious và mọi tag cười trong vùng không đùa.
- **Voice ID (đã chốt Scratch A/B 2026-12-23):** Owner đã nghe `1×` và **duyệt 9 vai chính** trong [voices.json](voices.json) (đổi `BÀ CHỦ` sang `Linh - Calm Northern Vietnamese`). Còn 3 vai phụ (`BẠN GÁI`, `KHÁCH`, `NGƯỜI HẦU`) chưa chốt trước khi gen full batch.

| Vai | Số câu | Chất giọng | Voice ID |
|---|---:|---|---|
| NGƯỜI DẪN | 131 | nam trẻ Bắc tự nhiên, kể như bạn thân, hài tỉnh bơ, bình luận đời | `qLk6yIwQI3GT5JfYLzBU` (`Ngoc Ngan - Vietnamese Storyteller` — **đã duyệt 2026-12-23**) |
| HUYỀN | 49 | trong trẻo đầu, sắc lạnh giữa, khàn mệt cuối, vẫn đẹp phẩm giá | `oSjzh2xOXJATIHKQka9H` (`Momo - warm, natural, storytelling` — **đã duyệt 2026-12-23**, `vi-southern`) |
| QUÝ | 7 | ngập ngừng, si tình hình bóng, cuối nghẹn | `iR5k1BKfxyFKNJ628A79` (`Hoang Son - Warm & Soft` — **đã duyệt 2026-12-23**) |
| KIM | 11 | tự mãn khoe vợ, lạnh sĩ diện khi giận | `VkftF4RyfVI5yIYa6wFa` (`Huy Bùi` — **đã duyệt 2026-12-23**, `vi-northern`, middle-aged) |
| TÂN | 7 | ngọt trơn tru, lạnh dần khi thoái thác | `K7ewtjKRNtwwt3lKQ6M0` (`Tony Hoang AI` — **đã duyệt 2026-12-23**, `vi-northern`) |
| LƯU | 6 | trẻ chân thành, nói nhỏ, biết nghe | `Lsc171NcFs5XTSQSs65p` (`Anh Dũng` — **đã duyệt 2026-12-23**, `vi-northern`, young) |
| BÀ CHỦ | 6 | ngọt mà đanh, đời, tỉnh bơ ra giá | `uvbatWHVYbcsrr3H6hIy` (`Linh - Calm Northern Vietnamese` — **đã chốt 2026-12-23**, `vi-northern`, middle-aged) |
| CHA HUYỀN | 5 | gia trưởng, phán quyết | `Vp4b9bJAJtQ0y5rS5UUQ` (`Trong Nguyen - Natural, Deep, Clear` — **đã duyệt 2026-12-23**, `vi-northern`, middle-aged) |
| MẸ HUYỀN | 4 | lễ giáo, cam chịu, gắt vì sợ | `W1EobEchs73BviCXuqmA` (`Ms Quin - Soft, Clear` — **đã duyệt 2026-12-23**) |
| BẠN GÁI | 4 | tân thời lanh, cuối xa lánh lạnh | `pz0gj8dO9QMrQeD0KDR2` (`Lan Anh - Northern Vietnamese Female` — **đã duyệt 2026-12-23**, `vi-northern`) |
| KHÁCH | 3 | rộn ràng/đạo mạo giả | `cKxI7IOUsPeiDfNgV1cE` (`Tung Anh - Narration & Entertainment` — **đã duyệt 2026-12-23**, `vi-standard`) |
| NGƯỜI HẦU | 3 | nhỏ nhẹ rụt rè | `ecOmaY6YYMyfn8pJK8S2` (`Hong Ngan - Soft Northern Vietnamese` — **đã duyệt 2026-12-23**, `vi-northern`) |

### 1b. Chỉ đạo tổng thể — đạo diễn ngược
Không minh họa nhãn cảm xúc. Mỗi cảnh phân tích ở §6: câu hỏi kịch tính, muốn/giấu, dịch chuyển nhận thức, điểm chuyển, cấm lặp điều thoại đã nói. Giọng chọn supplement (bổ sung điều hình/thoại chưa nói), counterpoint (phẳng ngược bề mặt đau), hoặc withhold (giấu, để lặng/vật chứng làm việc). Tiết chế mặc định, câu đau đọc bình thản, im lặng có thời lượng và mục đích. Hài nằm ở người dẫn tỉnh bơ và tình huống giả đạo đức, không cười trên Huyền, học trò, thương vong. Vùng không đùa: cảnh 20, 21, 42, 45, 56; thêm cảnh 7 học trò tuyệt đối không gợi dục, cảnh 15–16 ám chỉ văn học.

---

## 2. Phát âm
- Tên người `Huyền`, `Quý`, `Lưu`, `Kim`, `Tân` đọc đúng thanh; kiểm `Tân` cảnh 26 không lẫn `tân thời`.
- `Vũ Trọng Phụng` đọc đủ ba tiếng, kiểm T009/T232. `Sài Gòn`, `Hà Nội`, `Pháp`, `Pa-ri` chuẩn.
- Ngoại ngữ/meme trong TTS dùng phiên âm Việt, phụ đề giữ dạng gốc khi cần: `Paris`→TTS `Pa-ri`; `CV`→TTS `xi-vi`; `vest`→TTS `vét` (script đã viết `vét`, riêng T113 `vest cắt` chuẩn hóa TTS thành `vét cắt`). `flex`, `simp`, `manifest`, `red flag`, `ok`, `dịch cabin`, `nhiệm vụ hệ thống` đọc tự nhiên như Gen Z Việt, không nhấn Anh hóa.
- Cấm inline IPA trong TTS tiếng Việt.
- Scratch cũ PASS chỉ tham chiếu màu giọng, không kế thừa PASS cho Rev 5.

---

## 3. Ngắt nghỉ và thời lượng
Khoảng nghỉ theo script, nằm ở timeline: mặc định 0,45s, cuối cảnh 0,85s; điểm lắng T002 0,6s, T010 0,6s, T011 0,85s, T094/T096 dài, T142 1,2s, T184 1,6s, T217 1,5s. Tổng 8862 tiếng, tổng nghỉ khai báo 136.3s. Thời lượng thật chỉ biết khi đo take; không tuyên bố sounds good khi chưa nghe.

---

## 4. Kịch bản giọng theo cảnh
TTS text khớp script canonical; tag chỉ ở đầu câu khi đổi cách diễn. Câu không tag là lựa chọn withhold/prose tự mang giọng.

### `SC-01` — Mở khung — gặp lại · `T001–T004`
- **Đạo diễn giọng:** Vào thẳng, khô, mắt thẳng trong giọng; lặng trước T003 để mũ rơi làm việc.
- **Cấm lặp:** Thoại đã nói nghịch lý; giọng không thêm bi lụy.
**`T001`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T001_narrator_sc01.wav`
```text
Đừng kết tội em khi chưa đọc hết. Đó là câu đầu tiên Huyền nói với chúng tôi, trong căn phòng đèn đỏ, áo dài ôm eo, son đỏ, ánh mắt khô và thẳng đến mức Quý đánh rơi cả chiếc mũ.
```
**`T002`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,6 s) -> `voice/T002_narrator_sc01.wav`
```text
[measured] Đây là cuốn vở một cô gái nhà lành viết trong nhà đèn đỏ. Đọc hết, bạn sẽ phải chọn: lỗi ở cô ấy, hay ở tất cả những người từng dạy cô ấy phải ngoan?
```
**`T003`** (`QUÝ` · THOẠI · 3/3 · nghỉ 0,45 s) -> `voice/T003_quy_sc01.wav`
```text
Huyền?
```
**`T004`** (`NGƯỜI DẪN` · DẪN · 2/3 · nghỉ 0,85 s) -> `voice/T004_narrator_sc01.wav`
```text
[sober] Người đứng dưới ánh đèn đỏ là Huyền — con gái ông phán, Nàng Thơ của cả trường năm nào. Hà Nội những năm một chín ba mươi, thời Pháp thuộc.
```

### `SC-02` — Thẻ câu hỏi · `T005–T009`
- **Đạo diễn giọng:** Đối đáp ngắn, người dẫn hạ nhịp ở T009.
- **Cấm lặp:** Không diễn mệt bằng thở dài; tên tác phẩm đọc như dữ kiện.
**`T005`** (`QUÝ` · THOẠI · 2/3 · nghỉ 0,45 s) -> `voice/T005_quy_sc02.wav`
```text
Là em thật sao? Sao em lại ở chỗ này?
```
**`T006`** (`HUYỀN` · THOẠI · 2/3 · nghỉ 0,45 s) -> `voice/T006_huyen_sc02.wav`
```text
Phấn son dày thế này mà anh còn nhận ra. Anh nhìn em kỹ thế, ngày xưa cũng vậy.
```
**`T007`** (`QUÝ` · THOẠI · 2/3 · nghỉ 0,45 s) -> `voice/T007_quy_sc02.wav`
```text
Ai đã đẩy em ra nông nỗi này?
```
**`T008`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T008_narrator_sc02.wav`
```text
Quý hỏi như thể chỉ có một thủ phạm. Huyền không đáp. Cô quay vào trong, đặt lên bàn một cuốn vở học trò đã sờn gáy.
```
**`T009`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,85 s) -> `voice/T009_narrator_sc02.wav`
```text
Cả câu chuyện đời cô nằm trong đó — cũng chính là cuốn tiểu thuyết Làm Đĩ mà nhà văn Vũ Trọng Phụng đăng báo năm một chín ba sáu, in sách năm một chín ba chín.
```

### `SC-03` — Nàng Thơ trường học · `T010–T016`
- **Đạo diễn giọng:** Ấm, trêu Quý tỉnh bơ; T011 close-mic khô, T012 hứa bà chủ trả lời thay mẹ.
- **Cấm lặp:** Hài ở người dẫn, không cười vào Huyền học trò.
**`T010`** (`HUYỀN` · THOẠI · 1/3 · nghỉ 0,6 s) -> `voice/T010_huyen_sc03.wav`
```text
[measured] Muốn biết vì sao, thì đọc từ đầu. Đừng cắt lấy đoạn giữa rồi kết tội em.
```
**`T011`** (`NGƯỜI DẪN` · DẪN · 2/3 · nghỉ 0,85 s) -> `voice/T011_narrator_sc03.wav`
```text
[measured] Này, dừng lại một chút — bạn có thấy câu đó quen không? Bây giờ cũng thế thôi: một nửa sự thật chỉ đủ để ta yên tâm phán xét, chứ chưa bao giờ là sự thật.
```
**`T012`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T012_narrator_sc03.wav`
```text
[measured] Câu hỏi mẹ không trả lời năm ấy, mười năm sau bà chủ nhà đèn đỏ sẽ trả lời thay. Nhưng trước hết, lật trang đầu tiên: Huyền của những năm áo dài trắng đi học.
```
**`T013`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T013_narrator_sc03.wav`
```text
[dryly] Cả lớp năm ấy có một quy luật ngầm: Huyền cứ ngẩng lên là mấy ông bàn sau tự động biến thành thi sĩ. Simp từ thời chưa có chữ simp.
```
**`T014`** (`QUÝ` · THOẠI · 3/3 · nghỉ 0,45 s) -> `voice/T014_quy_sc03.wav`
```text
Mày thấy không, tao mới làm tặng cô ấy bài thơ tám khổ.
```
**`T015`** (`NGƯỜI DẪN` · DẪN · 2/3 · nghỉ 0,45 s) -> `voice/T015_narrator_sc03.wav`
```text
[dryly] Bài thơ tám khổ đó Quý cất kỹ tới tận cuối năm, không dám đưa. Nó bảo đấy là manifest. Manifest kiểu gì mà người ta còn chưa biết mình tồn tại.
```
**`T016`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,85 s) -> `voice/T016_narrator_sc03.wav`
```text
Cả trường giữ hình ảnh Huyền y như thế: gọn gàng, sạch sẽ, không một vết xước. Cho tới khi cô tan học và bước chân về nhà.
```

### `SC-04` — Nhà ông phán · `T017–T020`
- **Đạo diễn giọng:** Deadpan nhẹ, nhấn vật chứng hơn tính từ.
- **Cấm lặp:** Không giảng thuật ngữ; để chi tiết tự tố.
**`T017`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T017_narrator_sc04.wav`
```text
Mở cửa nhà ra, thứ đầu tiên đập vào mắt không phải sự bình yên — mà là bộ vét thẳng tắp như thước kẻ của cha cô.
```
**`T018`** (`NGƯỜI DẪN` · DẪN · 2/3 · nghỉ 0,45 s) -> `voice/T018_narrator_sc04.wav`
```text
Ông là ông phán, viên chức người Việt làm giấy tờ cho sở Pháp, lương cao, đi đâu cũng chỉn chu từ cổ áo tới gót giày.
```
**`T019`** (`NGƯỜI DẪN` · DẪN · 2/3 · nghỉ 0,45 s) -> `voice/T019_narrator_sc04.wav`
```text
Chỉ có điều thời ấy, đàn ông có tiền vẫn được cưới thêm vợ lẽ công khai. Nên trong chính ngôi nhà này có tới hai người đàn bà: mẹ Huyền là vợ cả giữ lễ giáo, còn bà hai là vợ bé được ông cưng như khách quý.
```
**`T020`** (`NGƯỜI DẪN` · DẪN · 2/3 · nghỉ 0,85 s) -> `voice/T020_narrator_sc04.wav`
```text
Người ta gọi đó là cảnh Âu hóa nửa mùa — ngoài cổng sáng đèn điện, đồ Tây, nhưng sau cánh cửa vẫn nguyên nếp gia trưởng cũ. Lớn lên giữa hai mặt ấy, Huyền bắt đầu thắc mắc, và người đầu tiên cô hỏi là mẹ.
```

### `SC-05` — Câu hỏi bị gạt · `T021–T027`
- **Đạo diễn giọng:** Huyền trong trẻo; mẹ nén, câu gạt cụt và lạnh.
- **Cấm lặp:** Không diễn mẹ ác; sợ nằm trong tay, không trong quát.
**`T021`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T021_narrator_sc05.wav`
```text
Chiều hôm ấy, nắng nghiêng qua khung cửa gỗ. Mẹ Huyền ngồi cúi đầu khâu áo, mũi kim đều tăm tắp. Huyền ngồi cạnh mẹ, ngập ngừng rồi buột miệng hỏi đúng điều cả nhà luôn né tránh.
```
**`T022`** (`HUYỀN` · THOẠI · 2/3 · nghỉ 0,45 s) -> `voice/T022_huyen_sc05.wav`
```text
Mẹ ơi, sao cha có hai vợ, còn mẹ chỉ có một chồng?
```
**`T023`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T023_narrator_sc05.wav`
```text
Mũi kim trên tay bà khựng hẳn lại. Bà vẫn cúi gằm, không ngẩng lên nhìn con.
```
**`T024`** (`MẸ HUYỀN` · THOẠI · 3/3 · nghỉ 0,45 s) -> `voice/T024_me_sc05.wav`
```text
Con gái con đứa! Hỏi những chuyện ấy làm gì?
```
**`T025`** (`HUYỀN` · THOẠI · 1/3 · nghỉ 0,45 s) -> `voice/T025_huyen_sc05.wav`
```text
Con chỉ muốn biết thôi. Thế mẹ có buồn không ạ?
```
**`T026`** (`MẸ HUYỀN` · THOẠI · 1/3 · nghỉ 0,45 s) -> `voice/T026_me_sc05.wav`
```text
Bao giờ lấy chồng khắc rõ. Vào buồng học bài!
```
**`T027`** (`NGƯỜI DẪN` · DẪN · 2/3 · nghỉ 0,85 s) -> `voice/T027_narrator_sc05.wav`
```text
Cánh cửa buồng vừa khép, ngoài phòng khách chỉ còn tiếng kéo cắt chỉ kêu tách một tiếng rồi im bặt. Khắc rõ — nghĩa là cứ đợi tới lúc đó rồi tự hiểu. Không hỏi được ở nhà, sáng hôm sau Huyền mang nguyên câu hỏi ấy ra sân trường.
```

### `SC-06` — Bạn bè bàn tán · `T028–T030`
- **Đạo diễn giọng:** Nhanh, rì rầm; punchline phẳng, không cười hộ khán giả.
- **Cấm lặp:** Hài không biến tò mò thành gợi dục.
**`T028`** (`NGƯỜI DẪN` · DẪN · 2/3 · nghỉ 0,45 s) -> `voice/T028_narrator_sc06.wav`
```text
Sân trường giờ ra chơi, dưới tán bàng râm nắng, mấy cô bạn chụm đầu vào nhau như đang giữ một bí mật động trời. Ở chỗ người lớn im lặng, hội đồng bạn học lập tức lên tiếng.
```
**`T029`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T029_narrator_sc06.wav`
```text
Đứa thì che miệng cười khúc khích, đứa thì hạ giọng thì thầm chuyện cưới xin, chuyện phòng trong phòng ngoài, chuyện vì sao đàn ông cứ hay nhìn lén đàn bà — đứa nào cũng đỏ ửng tai mà kể chắc như đinh đóng cột.
```
**`T030`** (`NGƯỜI DẪN` · DẪN · 2/3 · nghỉ 0,85 s) -> `voice/T030_narrator_sc06.wav`
```text
[dryly] Trong đó, số đứa biết thật là không đứa nào. Huyền ngồi nghe, cười theo bạn, mà trong lòng càng rối. Người lớn thì im lặng, bạn bè thì nói bừa, còn sự thật thì không ai dạy. Chiều ấy bước về nhà, cô mang theo những câu hỏi không có tên, nặng hơn cả cặp sách.
```

### `SC-07` — Cấm đoán càng tò mò · `T031–T033`
- **Đạo diễn giọng:** Chậm, sober; khoảng lặng sau then cửa là diễn xuất.
- **Cấm lặp:** Tuyệt đối không gợi dục học trò, không thì thầm tình dục.
**`T031`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T031_narrator_sc07.wav`
```text
[sober] Đêm xuống, ngọn đèn dầu chao bóng lên bức vách gỗ, bóng Huyền dài ra rồi co lại theo từng nhịp lửa. Ngoài hiên côn trùng rỉ rả. Sâu trong dãy buồng bên cạnh, tiếng cười khẽ bỗng tắt, then cửa cài lại, rồi cả dãy nhà im lặng một cách cố ý.
```
**`T032`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T032_narrator_sc07.wav`
```text
Huyền ngồi ép sát trang vở, gò má nóng ran, tim đập nhanh mà chẳng hiểu vì sao. Cô lật hết sách trên giá. Sách dạy diện tích hình thang, chép thuộc sử cũ. Còn câu hỏi trong đầu cô thì sách nào cũng giả vờ không thấy, đúng kiểu seen không rep.
```
**`T033`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,85 s) -> `voice/T033_narrator_sc07.wav`
```text
Cấm đoán không làm lòng người ngủ yên; nó chỉ khiến cô bé nằm thao thức nghe từng tiếng động khẽ qua vách nhà, rồi sáng ra lặng lẽ mang ánh mắt dò xét xuống bàn ăn.
```

### `SC-08` — Hai mặt trong nhà · `T034–T039`
- **Đạo diễn giọng:** Cha phẳng như phán quyết; lặng cho đũa chùng.
- **Cấm lặp:** Thoại đã nói lễ/nhường; cha không giảng đạo.
**`T034`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T034_narrator_sc08.wav`
```text
Bữa sáng sớm, ánh nắng lùa qua mành tre. Hơi trà nóng còn bay lơ lửng giữa bàn, ông phán vừa dịu dàng gắp miếng ngon cho bà hai — ánh mắt mềm hẳn đi — rồi quay sang con gái, giọng bỗng cứng như thép.
```
**`T035`** (`CHA HUYỀN` · THOẠI · 2/3 · nghỉ 0,45 s) -> `voice/T035_cha_sc08.wav`
```text
Đàn bà con gái quý nhất là biết giữ lễ, biết nhường nhịn.
```
**`T036`** (`HUYỀN` · THOẠI · 2/3 · nghỉ 0,45 s) -> `voice/T036_huyen_sc08.wav`
```text
Thưa cha, thế đàn ông thì quý nhất là gì ạ?
```
**`T037`** (`CHA HUYỀN` · THOẠI · 1/3 · nghỉ 0,45 s) -> `voice/T037_cha_sc08.wav`
```text
Ăn đi.
```
**`T038`** (`NGƯỜI DẪN` · DẪN · 2/3 · nghỉ 0,45 s) -> `voice/T038_narrator_sc08.wav`
```text
Huyền hỏi đúng một câu, cả nhà chuyển sang chế độ máy bay. Cha thì cổ điển, tôn trọng. Mẹ thì cúi sát vào chén cơm như cơm hôm nay ngon lắm. Bà hai che miệng cười, ngồi hóng drama. Còn Huyền, hỏi một câu mà bị cả nhà cho ra đảo.
```
**`T039`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,85 s) -> `voice/T039_narrator_sc08.wav`
```text
Từ bữa sáng ấy, Huyền không còn hỏi người lớn nữa — đúng lúc ngoài cánh cổng kia, cả thành phố bắt đầu rộn lên những thanh âm mới lạ của thời tân thời.
```

### `SC-09` — Lễ giáo và tân thời va nhau · `T040–T042`
- **Đạo diễn giọng:** Nhịp phố dồn rồi chùng ở câu cuối.
- **Cấm lặp:** Không đọc như quảng cáo thời trang.
**`T040`** (`NGƯỜI DẪN` · DẪN · 3/3 · nghỉ 0,45 s) -> `voice/T040_narrator_sc09.wav`
```text
Làn sóng tân thời ập tới Hà Nội như một cơn sốt đẹp: áo dài ôm lấy eo thon, tà áo lướt qua mắt cá, giày cao gót gõ nhịp trên vỉa hè, son đỏ, nước hoa thoảng qua quán cà phê, nhạc khiêu vũ tràn ra cửa kính. Lần đầu đàn bà được phép đẹp một cách công khai, và đàn ông Hà Nội bỗng học được cách ngoái đầu.
```
**`T041`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T041_narrator_sc09.wav`
```text
Tạp chí thời trang từ Pa-ri truyền tay nhau trong phố, giở đến nhàu cả góc. Trang nào cũng có một người đàn bà nhìn thẳng vào máy ảnh, như thể nàng biết mình đẹp và không xin phép ai.
```
**`T042`** (`NGƯỜI DẪN` · DẪN · 2/3 · nghỉ 0,85 s) -> `voice/T042_narrator_sc09.wav`
```text
Phố xá thì đã đổi mới, tiệm may mọc lên, phòng khiêu vũ sáng đèn, mà những cô gái như Huyền vẫn bước ra đường với một cái đầu đầy cấm đoán và một trái tim chưa từng được dạy cách tự giữ mình. Tân thời cho cô đôi giày cao gót, lễ giáo không cho cô bản đồ.
```

### `SC-10` — Chặng 2 — Ra đời · `T043–T044`
- **Đạo diễn giọng:** Measured, thẻ chương rõ; hài ra đảo khô, không phá vùng nghiêm.
- **Cấm lặp:** Không spoil Lưu; hook giữ bằng nhân quả.
**`T043`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T043_narrator_sc10.wav`
```text
Tạp chí Pa-ri nhàu dần, mùa này qua mùa khác, tà áo trắng của Huyền ngắn dần theo năm tháng, tóc dài hơn, mắt sâu hơn, câu hỏi năm nào vẫn chưa có ai trả lời. Đến một buổi sáng, cô gái sau bức rèm đã tròn hai mươi tuổi. Cô đứng trước gương, tự hỏi mình là ai ngoài hai chữ gái ngoan. Và bức rèm không còn giữ nổi cô nữa.
```
**`T044`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,85 s) -> `voice/T044_narrator_sc10.wav`
```text
[measured] Lần đầu bước chân ra phố, cô gặp một người đàn ông tay kẹp cuốn sách sờn gáy, biết lắng nghe. Ở nhà, hỏi một câu bị cho ra đảo. Ngoài phố, nói hết câu có người gật đầu. Lễ giáo dạy cô im lặng hai mươi năm, một người chịu nghe là đủ làm cô mất tất cả.
```

### `SC-11` — Bạn gái tân thời · `T045–T052`
- **Đạo diễn giọng:** Bạn gái lanh; Huyền rụt rè thật, người dẫn supplement nội tâm.
- **Cấm lặp:** Không diễn Huyền hư; đây là tự chủ đầu tiên.
**`T045`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T045_narrator_sc11.wav`
```text
Người kéo cô hòa vào nhịp phố ấy là cô bạn học cũ, nay đã thành một người đàn bà tân thời hẳn hoi: tóc uốn, môi đỏ, giày cao gót gõ nhịp tự tin, cười giòn như thể cả phố này là của mình. Huyền đứng cạnh bạn mà thấy mình như bức thư chưa bóc.
```
**`T046`** (`BẠN GÁI` · THOẠI · 3/3 · nghỉ 0,45 s) -> `voice/T046_ban-gai_sc11.wav`
```text
Huyền ơi, thời nay khác rồi! Đi khiêu vũ với tớ.
```
**`T047`** (`HUYỀN` · THOẠI · 2/3 · nghỉ 0,45 s) -> `voice/T047_huyen_sc11.wav`
```text
Mẹ tớ mà biết thì sao?
```
**`T048`** (`BẠN GÁI` · THOẠI · 2/3 · nghỉ 0,45 s) -> `voice/T048_ban-gai_sc11.wav`
```text
Thì đừng để biết. Cậu định ngồi nhà đến lúc thành bà cụ non à?
```
**`T049`** (`HUYỀN` · THOẠI · 1/3 · nghỉ 0,45 s) -> `voice/T049_huyen_sc11.wav`
```text
Tớ không biết nhảy.
```
**`T050`** (`BẠN GÁI` · THOẠI · 1/3 · nghỉ 0,45 s) -> `voice/T050_ban-gai_sc11.wav`
```text
Ai sinh ra đã biết. Cứ đi đã.
```
**`T051`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T051_narrator_sc11.wav`
```text
Huyền nhìn đôi giày cao gót của bạn, rồi nhìn xuống đôi guốc mộc của mình. Trong đầu cô, giọng mẹ và tiếng nhạc khiêu vũ giành nhau. Một bên là gái ngoan nhà người ta, một bên là sống cho mình một lần.
```
**`T052`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,85 s) -> `voice/T052_narrator_sc11.wav`
```text
Chiều hôm ấy, lần đầu tiên trong đời, Huyền chọn sống cho mình. Cô gật đầu, bước vào tiệm may, để lại đôi guốc mộc ngoài cửa như để lại một phần đời cũ.
```

### `SC-12` — Đổi áo, đổi đời · `T053–T056`
- **Đạo diễn giọng:** Sáng, vui; punchline cột điện tỉnh bơ, câu chốt Lưu chậm lại.
- **Cấm lặp:** Hài Quý không cười vào Huyền.
**`T053`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T053_narrator_sc12.wav`
```text
Trong tiệm may, tấm rèm khép lại rất lâu. Khi nó mở ra, Huyền bước tới trước gương trong chiếc áo dài mới ôm lấy eo thon, tà áo lướt nhẹ qua mắt cá, tóc uốn gọn ôm lấy cổ, son đỏ làm môi cô như vừa được đánh thức. Cô xoay nhẹ một vòng, ngắm mình từ vai xuống gót giày cao gót, và lần đầu thấy mình đẹp theo cách của chính mình. Ngoài phố, đàn ông ngoái đầu. Trong gương, Huyền mỉm cười. Chiều ấy cô bước ra phố trong bộ áo mới, đi ngang qua Quý đang đứng ngẩn ngơ ngoài phố.
```
**`T054`** (`QUÝ` · THOẠI · 2/3 · nghỉ 0,45 s) -> `voice/T054_quy_sc12.wav`
```text
Cô ấy vừa đi qua mà không nhìn tao.
```
**`T055`** (`NGƯỜI DẪN` · DẪN · 2/3 · nghỉ 0,45 s) -> `voice/T055_narrator_sc12.wav`
```text
[dryly] Quý ạ, mày đứng sau cái cột điện, nửa người khuất sau cột thì ai mà thấy. Simp thì cũng phải đứng chỗ người ta nhìn thấy chứ.
```
**`T056`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,85 s) -> `voice/T056_narrator_sc12.wav`
```text
Quý còn đứng ngoài phố làm thơ về một người không nhìn thấy mình, thơ tám khổ, tình một phía, bền bỉ như lễ giáo. Còn Huyền, tối ấy về nhà, vừa bước vào phòng khách đã thấy một người đàn ông lạ ngồi đợi, tay kẹp cuốn sách, ngẩng lên nhìn cô. Thơ của Quý thì còn lâu mới thắng nổi một cái ngẩng đầu đúng lúc.
```

### `SC-13` — Lưu xuất hiện · `T057–T061`
- **Đạo diễn giọng:** Ấm, đều; trà nhạt/chát đọc như đời thường.
- **Cấm lặp:** Không sến; sách sờn gáy là vật chứng, không cần nhấn lãng mạn.
**`T057`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T057_narrator_sc13.wav`
```text
Cuốn sách trên tay anh ta đã sờn gáy, áo the mỏng màu sẫm, giày vải cũ. Giữa phòng khách nhà ông phán toàn đồ Tây bóng loáng, Lưu ngồi như một câu chữ Nho lạc vào tờ báo tân thời. Anh họ xa của Huyền, xin ở nhờ ít bữa ôn thi.
```
**`T058`** (`NGƯỜI DẪN` · DẪN · 2/3 · nghỉ 0,45 s) -> `voice/T058_narrator_sc13.wav`
```text
Anh nghèo, nhà nho cũ, ăn nói nhỏ nhẹ. Cha Huyền nhìn anh như nhìn một món đồ không có giá. Huyền nhìn anh như lần đầu thấy một người không cần khoe gì cả.
```
**`T059`** (`LƯU` · THOẠI · 1/3 · nghỉ 0,45 s) -> `voice/T059_luu_sc13.wav`
```text
Chào cô. Tôi ngồi đợi anh ấy một lát thôi, cô cứ tự nhiên.
```
**`T060`** (`NGƯỜI DẪN` · DẪN · 2/3 · nghỉ 0,45 s) -> `voice/T060_narrator_sc13.wav`
```text
[warmly] Một lát ấy kéo sang buổi chiều. Rồi tuần sau anh lại tới, vẫn cuốn sách sờn gáy ấy, vẫn ngồi đúng chiếc ghế ấy. Anh cho cô mượn sách, cô trả sách kèm một mảnh giấy kẹp giữa trang. Cô pha trà, anh uống cạn, lần nào cũng khen ngon dù trà khi nhạt khi chát. Hết cả mùa hè, chiếc ghế như đã thành của anh, và Huyền bắt đầu mong tiếng guốc ngoài sân.
```
**`T061`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,85 s) -> `voice/T061_narrator_sc13.wav`
```text
[measured] Trong ngôi nhà giàu chuộng bề ngoài ấy, ai cũng vội phán xét. Chỉ có Lưu không vội. Anh để cô nói, để cô im, để cô tự tìm chữ. Lần đầu tiên, sự im lặng của Huyền không bị ai lấp mất.
```

### `SC-14` — Gần gũi · `T062–T068`
- **Đạo diễn giọng:** Ngập ngừng thật; câu chốt Huyền nhẹ, không tuyên ngôn.
- **Cấm lặp:** Người dẫn nghị luận đời nay không lấn thoại hai người.
**`T062`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T062_narrator_sc14.wav`
```text
Ban đầu họ chỉ bàn chuyện sách vở dưới ngọn đèn dầu, hai cái bóng trên vách ngồi gần nhau hơn hai người. Dần dần, câu chuyện rẽ sang nỗi sợ lớn nhất của Huyền.
```
**`T063`** (`LƯU` · THOẠI · 1/3 · nghỉ 0,45 s) -> `voice/T063_luu_sc14.wav`
```text
Cô sợ nhất điều gì? Nếu nhà bắt cô lấy một người cô không thương thì sao?
```
**`T064`** (`HUYỀN` · THOẠI · 2/3 · nghỉ 0,45 s) -> `voice/T064_huyen_sc14.wav`
```text
Tôi trốn. Đi thật xa. Anh có đi cùng tôi không?
```
**`T065`** (`LƯU` · THOẠI · 1/3 · nghỉ 0,45 s) -> `voice/T065_luu_sc14.wav`
```text
Tôi muốn đi cùng cô. Nhưng tôi không có ô tô, không có nhà lầu. Cha cô đời nào chịu gả con gái cho một thằng nghèo.
```
**`T066`** (`HUYỀN` · THOẠI · 2/3 · nghỉ 0,45 s) -> `voice/T066_huyen_sc14.wav`
```text
Em không hỏi cha em. Em hỏi anh. Thế anh có gì?
```
**`T067`** (`LƯU` · THOẠI · 1/3 · nghỉ 0,45 s) -> `voice/T067_luu_sc14.wav`
```text
Có một điều chắc: tôi thương cô, không phải thương cái nhà này, không phải thương của hồi môn. Tôi không đem cô đổi lấy điều gì.
```
**`T068`** (`HUYỀN` · THOẠI · 1/3 · nghỉ 0,85 s) -> `voice/T068_huyen_sc14.wav`
```text
Vậy là hơn ô tô rồi.
```

### `SC-15` — Đêm không ngủ · `T069–T070`
- **Đạo diễn giọng:** Rất chậm, tiết chế; mưa và lặng supplement, câu cuối phẳng.
- **Cấm lặp:** Không gợi dục trực diện, không thở gấp minh họa.
**`T069`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T069_narrator_sc15.wav`
```text
Này, bạn nghe có quen không? Thời nay người ta cũng vậy thôi, hỏi nhà đâu, xe đâu, lương bao nhiêu, hỏi xong mới nhớ chưa hỏi có thương nhau không. Còn họ, họ tưởng tình cảm chân thành là đủ để bước qua mọi rào cản.
```
**`T070`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,85 s) -> `voice/T070_narrator_sc15.wav`
```text
Một đêm mưa, cả nhà đi vắng. Mưa gõ lên mái ngói như ai gõ cửa không ngừng, hành lang tối chỉ còn ánh đèn dầu hắt ra từ phòng sách, vàng và run. Huyền đứng ngoài cửa rất lâu, áo dài mỏng thấm hơi lạnh, tay chạm vào khung cửa rồi lại rụt về. Bên trong, tiếng lật sách bỗng dừng. Lưu cũng không ngủ được. Anh mở cửa, hai người đứng nhìn nhau qua ngưỡng cửa, khoảng cách chỉ một bước chân mà như cả lễ giáo đứng giữa. Họ nói những câu không đầu không cuối, càng nói càng nhỏ. Tay Lưu khẽ chạm vào cổ tay Huyền, chỗ mạch đập nhanh đến mức anh cảm nhận được. Cô không rụt lại. Hơi ấm từ bàn tay anh lan chậm, đối lập với hơi lạnh mưa ngoài hiên. Huyền ngẩng lên, môi son còn nguyên từ buổi chiều, ánh đèn dầu lướt trên cổ cô, trên đường cong eo thon dưới lớp áo mỏng. Lưu nhìn cô như nhìn một trang sách mình không dám lật, mà cũng không nỡ gấp lại. Ngoài kia mưa lớn hơn, đèn cháy thấp dần, bóng hai người trên vách chậm rãi nhập làm một. Rồi trong cuốn vở của Huyền, chỗ ấy bỏ trống. Không một chữ nào được ghi tiếp.
```

### `SC-16` — Vượt ranh giới · `T071–T073`
- **Đạo diễn giọng:** Điềm tĩnh; nắng trong giọng chỉ ấm nhẹ.
- **Cấm lặp:** Không đọc như thắng lợi hay sa ngã.
**`T071`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T071_narrator_sc16.wav`
```text
Trong cuốn vở, Huyền bỏ trống nửa trang cho đêm ấy. Nửa trang trắng, không một chữ. Chuyện của hai người, cô không viết chi tiết, và tôi cũng không kể thêm. Có những đêm, sự im lặng là cách kể trung thực nhất.
```
**`T072`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T072_narrator_sc16.wav`
```text
Chỉ biết sáng hôm sau, mưa tạnh, ánh nắng chiếu qua khe cửa lên vai Huyền, lên mái tóc còn rối, lên cuốn sách sờn gáy nằm nghiêng trên bàn. Cô soi gương, vẫn gương mặt ấy, vẫn đôi mắt ấy, mà như có một cánh cửa trong lòng đã khép lại sau lưng, và một cánh cửa khác vừa mở ra trước mặt. Nắng vẫn như mọi ngày, chỉ có cô gái nhìn nắng là không còn là cô gái hôm qua nữa.
```
**`T073`** (`HUYỀN` · THOẠI · 1/3 · nghỉ 0,85 s) -> `voice/T073_huyen_sc16.wav`
```text
Anh Lưu này, đêm qua em đã bước qua một cánh cửa không quay lại được nữa. Giờ mình phải tìm cách bước tiếp cùng nhau, trước khi nhà em biết.
```

### `SC-17` — Giấu giếm · `T074–T076`
- **Đạo diễn giọng:** Căng câu ngắn; đoạn bạn bè tỉnh bơ rồi hạ giọng ở câu cuối.
- **Cấm lặp:** Hài người dẫn dừng trước hậu quả hỏng đời.
**`T074`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T074_narrator_sc17.wav`
```text
Từ hôm đó, họ yêu nhau như ăn trộm hạnh phúc của chính mình. Thư tình kẹp giữa trang sách, hẹn nhau chỉ dám đứng xa nhìn, nghe tiếng guốc mẹ ngoài hành lang là tim Huyền như trống trận. Yêu mà phải nín thở, sớm muộn cũng ngạt. Bạn nhớ hồi đi học yêu lén không? Giấu thư trong ngăn bàn, nghe tiếng dép mẹ là úp mặt vào sách giả vờ học bài ấy. Huyền cũng vậy thôi. Chỉ khác là mình bị phát hiện thì bị mắng, còn cô ấy bị phát hiện là hỏng cả một đời.
```
**`T075`** (`MẸ HUYỀN` · THOẠI · 2/3 · nghỉ 0,45 s) -> `voice/T075_me_sc17.wav`
```text
Sách gì mà con đọc mãi một trang, mặt đỏ cả lên thế? Đưa mẹ xem nào.
```
**`T076`** (`HUYỀN` · THOẠI · 1/3 · nghỉ 0,85 s) -> `voice/T076_huyen_sc17.wav`
```text
Dạ, trang này khó ạ. Con đọc mãi chưa hiểu. Mẹ đừng lo, con tự đọc được.
```

### `SC-18` — Bàn trốn · `T077–T082`
- **Đạo diễn giọng:** Hạ giọng bàn việc; hy vọng ngây thơ trong nhịp, không nhạc sướt.
- **Cấm lặp:** Hài ăn ít không biến nghèo thành trò cười.
**`T077`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T077_narrator_sc18.wav`
```text
Giấu mãi không được. Đêm nào Huyền cũng nằm nghe tiếng guốc mẹ ngoài hành lang, sợ một ngày cánh cửa phòng mình bị mở tung. Một buổi chiều, cô gom hết tiền dành dụm, tiền mừng tuổi, tiền bán chiếc vòng bạc cũ, gói trong khăn tay mang ra gặp Lưu. Tay cô run vì sợ, mà mắt thì sáng vì lần đầu thấy một lối thoát.
```
**`T078`** (`HUYỀN` · THOẠI · 3/3 · nghỉ 0,45 s) -> `voice/T078_huyen_sc18.wav`
```text
Em đếm đi đếm lại rồi. Đủ hai vé tàu vào Nam, thuê một gian phòng nhỏ, và ăn được một tháng. Anh dạy học, em may vá, mình sống được.
```
**`T079`** (`LƯU` · THOẠI · 2/3 · nghỉ 0,45 s) -> `voice/T079_luu_sc18.wav`
```text
Em ăn một tháng, hay cả hai đứa ăn một tháng?
```
**`T080`** (`HUYỀN` · THOẠI · 2/3 · nghỉ 0,45 s) -> `voice/T080_huyen_sc18.wav`
```text
Cả hai, nếu anh ăn ít.
```
**`T081`** (`LƯU` · THOẠI · 1/3 · nghỉ 0,45 s) -> `voice/T081_luu_sc18.wav`
```text
Vậy thứ Bảy, chuyến sớm nhất.
```
**`T082`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,85 s) -> `voice/T082_narrator_sc18.wav`
```text
Kế hoạch của hai người trẻ giản dị đến tội, giản dị như thể đời chỉ cần tình yêu và hai vé tàu. Nhưng chưa đợi tới thứ Bảy, thứ Năm đã có chuyện.
```

### `SC-19` — Tin định hôn · `T083–T092`
- **Đạo diễn giọng:** Cha gắt có kiểm soát; người dẫn dryly ở xi-vi, mẹ im lặng supplement.
- **Cấm lặp:** Trào phúng nhắm cha/Kim, không nhắm Huyền.
**`T083`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T083_narrator_sc19.wav`
```text
Tối thứ Năm, bữa cơm nhà ông phán bỗng im lặng khác thường. Cha ngồi đầu bàn, mẹ cúi mặt, bà hai phe phẩy quạt. Huyền linh cảm có chuyện, tay cầm đũa mà không gắp nổi. Ông phán đặt chén trà xuống, gọi cả nhà ra phòng khách, tuyên bố một việc ông đã tự quyết xong từ trước.
```
**`T084`** (`CHA HUYỀN` · THOẠI · 2/3 · nghỉ 0,45 s) -> `voice/T084_cha_sc19.wav`
```text
Cuối tháng này, con về làm dâu nhà cậu Kim.
```
**`T085`** (`NGƯỜI DẪN` · DẪN · 2/3 · nghỉ 0,45 s) -> `voice/T085_narrator_sc19.wav`
```text
[dryly] Cậu Kim là tham tá, con nhà giàu khét tiếng ăn chơi, vét Tây, đồng hồ vàng, ô tô riêng, mặt bóng vì rượu và tự mãn, cười khoe răng vàng. Trong mắt ông phán, chừng ấy thứ gom lại thành một cái xi-vi biết đi quá hoàn hảo. Trong mắt Huyền, đó là một người lạ sắp thành chồng. Thời nay gọi là xem xi-vi rồi chốt, không cần phỏng vấn. Thời ấy còn tệ hơn, xi-vi do cha duyệt.
```
**`T086`** (`HUYỀN` · THOẠI · 3/3 · nghỉ 0,45 s) -> `voice/T086_huyen_sc19.wav`
```text
Cha, con chưa gặp người ta quá hai lần.
```
**`T087`** (`CHA HUYỀN` · THOẠI · 1/3 · nghỉ 0,45 s) -> `voice/T087_cha_sc19.wav`
```text
Nhà người ta giàu sang, có ô tô. Mày còn kén chọn cái gì?
```
**`T088`** (`HUYỀN` · THOẠI · 2/3 · nghỉ 0,45 s) -> `voice/T088_huyen_sc19.wav`
```text
Nhưng con không thương anh ấy.
```
**`T089`** (`CHA HUYỀN` · THOẠI · 2/3 · nghỉ 0,45 s) -> `voice/T089_cha_sc19.wav`
```text
Lấy nhau rồi khắc thương. Mẹ mày ngày xưa cũng thế, có sao đâu.
```
**`T090`** (`HUYỀN` · THOẠI · 1/3 · nghỉ 0,45 s) -> `voice/T090_huyen_sc19.wav`
```text
Mẹ con có sao không, cha đã hỏi mẹ chưa?
```
**`T091`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T091_narrator_sc19.wav`
```text
Cả nhà im phăng phắc. Bà mẹ cúi xuống, gấp đi gấp lại một góc khăn. Bà hiểu con gái hỏi đúng, mà cả đời bà chưa từng dám hỏi câu ấy. Im lặng không phải là đồng ý mà là thói quen chịu đựng.
```
**`T092`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,85 s) -> `voice/T092_narrator_sc19.wav`
```text
Im lặng không lay chuyển được ông phán. Ông đập tay xuống bàn, chốt một câu: việc đã định, không bàn nữa. Huyền đứng chết lặng, kế hoạch thứ Bảy vỡ ngay tối thứ Năm. Ngay đêm ấy, chuyện cô sắp lấy nhà giàu đã lan đến tận phòng trọ của Lưu.
```

### `SC-20` — Lưu tuyệt vọng · `T093–T096`
- **Đạo diễn giọng:** Sober, phẳng, chậm; lặng dài sau T096.
- **Cấm lặp:** Cấm hài, cấm khóc/run, cấm chi tiết phương thức.
**`T093`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T093_narrator_sc20.wav`
```text
[sober] Đêm ấy, trong phòng trọ chật, ngọn đèn dầu cháy cạn dần bên cuốn sách sờn gáy. Lưu nghe người nhà báo tin đính hôn trước, tưởng mọi đường đã tắt, tưởng Huyền bị ép gả thật rồi. Anh ngồi rất lâu trước trang giấy trắng, nhớ lại tiếng Huyền cười, nhớ gói tiền trong khăn tay, nhớ câu cả hai nếu anh ăn ít. Anh tự hỏi mình có gì để giữ cô lại, ngoài một cuốn sách sờn gáy và hai bàn tay trắng. Rồi anh chỉ để lại mấy dòng tuyệt mệnh ngắn ngủi.
```
**`T094`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 1,4 s) -> `voice/T094_narrator_sc20.wav`
```text
[sober] Chiều hôm sau, người nhà báo tin: Lưu đã tự kết liễu đời mình. Phòng trọ vẫn nguyên mùi dầu đèn, cuốn sách vẫn mở ở trang cũ, như anh chỉ vừa bước ra ngoài một lát.
```
**`T095`** (`NGƯỜI DẪN` · DẪN · 2/3 · nghỉ 0,45 s) -> `voice/T095_narrator_sc20.wav`
```text
[sober] Còn lá thư Huyền viết vội ngay trong đêm, giục anh giữ hẹn sáng thứ Bảy, mãi sáng hôm sau mới tới nơi, nằm ngay trên bàn chưa kịp bóc. Chỉ chậm một đêm. Đời người đôi khi chỉ chậm một đêm là không còn đường quay lại.
```
**`T096`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 1,6 s) -> `voice/T096_narrator_sc20.wav`
```text
[sober] Xin đừng ai lãng mạn hóa sự ra đi của một người trẻ. Lưu không ra đi vì tình yêu đẹp, anh ra đi vì tuyệt vọng, vì nghèo, vì người lớn khép cả hai cánh cửa cùng lúc mà không để lại một khe sáng nào. Nếu đêm ấy có một người chịu nghe anh nói hết câu, như anh từng nghe Huyền, có lẽ đã khác.
```

### `SC-21` — Tang tóc lặng · `T097–T100`
- **Đạo diễn giọng:** Lạnh, đều; kéo cắt vải supplement, giọng không run.
- **Cấm lặp:** Cấm hài, cấm sướt mướt.
**`T097`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T097_narrator_sc21.wav`
```text
[sober] Huyền khóc đến khản đặc cả giọng, mắt sưng, tay ôm cuốn sách Lưu để lại. Vậy mà ngay ngoài phòng khách, thợ may vẫn trải vải gấm đỏ rượu đo áo cưới, tiếng kéo cắt vải đều đều như không có ai vừa ra đi. Hoa cưới đã đặt đầy phòng khách, mùi hoa ngọt đến ngạt, Huyền ngồi giữa hoa mà như ngồi giữa một đám tang không ai thừa nhận.
```
**`T098`** (`MẸ HUYỀN` · THOẠI · 2/3 · nghỉ 0,45 s) -> `voice/T098_me_sc21.wav`
```text
Nín đi con. Họ hàng người ta đang nhìn, người ta cười cho. Chuyện đã rồi, khóc cũng không đổi được gì.
```
**`T099`** (`HUYỀN` · THOẠI · 1/3 · nghỉ 0,45 s) -> `voice/T099_huyen_sc21.wav`
```text
Vâng. Con nín. Con nín cho họ hàng nhìn, cho cha mẹ yên tâm, cho đám cưới được trọn vẹn. Chỉ có con là không trọn vẹn nữa thôi.
```
**`T100`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,85 s) -> `voice/T100_narrator_sc21.wav`
```text
[sober] Cô nín thật, nước mắt khô dần, mặt lạnh dần. Rồi cô ngồi im, giơ tay cho thợ may đo áo cưới, như một con búp bê biết nghe lời. Trong lòng cô, một phần đã ra đi cùng Lưu, phần còn lại học cách im lặng. Người ta đo áo cho cô, mà không ai đo nỗi đau của cô. Lễ giáo chỉ cần cô ngoan, không cần cô sống.
```

### `SC-22` — Chặng 3 — Lấy chồng · `T101–T102`
- **Đạo diễn giọng:** Pháo/trống trong nhịp câu dài; câu hook measured, lặng cuối cảnh.
- **Cấm lặp:** Không đọc thẻ như tuyên bố rỗng.
**`T101`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T101_narrator_sc22.wav`
```text
Cuối tháng, đúng ngày ông phán chọn, pháo nổ giòn ngoài cổng, trống chiêng rộn cả phố, xe hoa bóng loáng đỗ trước sân gạch. Nhà ông phán mở tiệc lớn, khách ra vào như hội, ai cũng khen ông khéo gả con vào chỗ giàu sang. Chỉ có cô dâu trong áo gấm đỏ rượu đứng lặng sau rèm, nghe tiếng pháo mà như nghe tiếng cửa nhà mình khép lại.
```
**`T102`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,85 s) -> `voice/T102_narrator_sc22.wav`
```text
Đám cưới này không có chú rể. Chỉ có người mua, và món hàng đẹp nhất chợ hôm ấy. Bạn nghe có quen không? Cưới xin mà người ta bàn tiền, bàn nhà, bàn xe, chỉ không bàn xem cô dâu có muốn hay không.
```

### `SC-23` — Đám cưới nhà giàu · `T103–T106`
- **Đạo diễn giọng:** Khách rộn, Kim tự mãn; T105 dryly, T106 hạ xuống trống rỗng.
- **Cấm lặp:** Hài tỉnh bơ nhắm Kim, không cười cô dâu.
**`T103`** (`KHÁCH` · THOẠI · 3/3 · nghỉ 0,45 s) -> `voice/T103_khach_sc23.wav`
```text
Đẹp đôi quá! Cô dâu xinh như hoa, chú rể tân thời, ô tô riêng, nhất ông phán rồi còn gì!
```
**`T104`** (`KIM` · THOẠI · 2/3 · nghỉ 0,45 s) -> `voice/T104_kim_sc23.wav`
```text
Cảm ơn các bác. Nhà em kén lắm, phải chọn người đẹp nhất Hà Nội mới xứng. Các bác cứ uống, hôm nay nhà em bao hết.
```
**`T105`** (`NGƯỜI DẪN` · DẪN · 2/3 · nghỉ 0,45 s) -> `voice/T105_narrator_sc23.wav`
```text
[dryly] Kim cười tươi, răng vàng lóe dưới đèn, tay nâng ly rượu đi khắp bàn, khoe vợ như khoe chiếc ô tô mới. Ai khen cô dâu đẹp, anh ta gật đầu như người ta đang khen tài chọn hàng của mình. Flex vợ như flex xe, cổ điển, tôn trọng.
```
**`T106`** (`NGƯỜI DẪN` · DẪN · 2/3 · nghỉ 0,85 s) -> `voice/T106_narrator_sc23.wav`
```text
Còn cô dâu suốt buổi tiệc chỉ nhìn đúng một chỗ trên mặt đất, nơi tà áo gấm quét qua bụi. Tiếng cười, tiếng ly chạm, tiếng nhạc tân thời, tất cả như vọng từ một căn phòng khác. Huyền ngồi giữa đám cưới của chính mình mà như khách lạ, trong đầu chỉ còn cuốn sách sờn gáy và một cái tên không ai nhắc.
```

### `SC-24` — Ở riêng như bà hoàng · `T107–T110`
- **Đạo diễn giọng:** Kim khoe đều; người dẫn mỉa nhẹ, không chua quá.
- **Cấm lặp:** Giải thích tham tá không giảng bài.
**`T107`** (`KIM` · THOẠI · 1/3 · nghỉ 0,45 s) -> `voice/T107_kim_sc24.wav`
```text
Nhà mới đây, ở riêng cho tự do. Phòng khách đèn chùm, bàn trang điểm gương lớn, người hầu đã dọn sẵn. Em chẳng phải động tay việc gì, chỉ việc làm bà hoàng của anh.
```
**`T108`** (`HUYỀN` · THOẠI · 2/3 · nghỉ 0,45 s) -> `voice/T108_huyen_sc24.wav`
```text
Thế cả ngày em làm gì, ngồi nhìn gương à?
```
**`T109`** (`KIM` · THOẠI · 2/3 · nghỉ 0,45 s) -> `voice/T109_kim_sc24.wav`
```text
Làm đẹp chứ sao. Sáng uốn tóc, chiều thử áo, tối đi tiếp khách với anh. Vợ tham tá thì phải ra dáng phu nhân.
```
**`T110`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,85 s) -> `voice/T110_narrator_sc24.wav`
```text
Tham tá thời Pháp thuộc là công chức hành chính hạng trung, kiểu chuyên viên nhà nước thời nay, lương cao, có ô tô, có tiếng nói. Kim tự hào cái chức ấy như tự hào vợ đẹp vậy. Và tối nào, căn phòng khách nhà Kim cũng sáng đèn như mở hội, tiếng ly rượu vang chạm nhau, tiếng nhạc khiêu vũ tràn qua cửa sổ, mùi nước hoa và thuốc lá quyện thành một thứ tự do do chồng ban. Huyền đứng giữa hội mà thấy mình như món đồ trang trí đắt tiền nhất phòng.
```

### `SC-25` — Kim sùng Âu hóa · `T111–T113`
- **Đạo diễn giọng:** Kim khoe; người dẫn dryly, câu ok phẳng để khán giả tự cười.
- **Cấm lặp:** Gợi cảm ở ánh mắt khách, giọng Huyền không mời gọi.
**`T111`** (`KIM` · THOẠI · 3/3 · nghỉ 0,45 s) -> `voice/T111_kim_sc25.wav`
```text
Giới thiệu các anh, vợ tôi đây. Eo thon, da trắng, nhảy khéo, cười một cái là cả phòng phải nhìn. Các anh thấy vợ tôi có thua bà Tây nào không?
```
**`T112`** (`NGƯỜI DẪN` · DẪN · 2/3 · nghỉ 0,45 s) -> `voice/T112_narrator_sc25.wav`
```text
[dryly] Anh ta giới thiệu vợ theo đúng thứ tự người ta giới thiệu ô tô: dáng trước, máy sau. Huyền đứng cười trong chiếc áo dài ôm lấy eo thon, cổ áo hở vừa đủ để ánh đèn chùm lướt trên làn da trắng, môi đỏ, tóc uốn ôm lấy vai. Cả phòng đàn ông đều nhìn, có người quên cả nâng ly. Cô cầm ly rượu mà ngón tay lạnh ngắt. Được khen đẹp mà như bị đem ra đấu giá. Kim nói vậy thì cứ ok đi, cả phòng gật gù, không ai hỏi Huyền có ok không.
```
**`T113`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,85 s) -> `voice/T113_narrator_sc25.wav`
```text
Nhưng giữa đám khách ồn ào ấy, cửa bỗng mở, một người đàn ông bước vào, vét cắt khéo, giày bóng, ánh mắt chậm rãi quét khắp phòng rồi dừng lại ở Huyền lâu hơn mức lịch sự. Kim lập tức hạ giọng cung kính hẳn đi, như học trò gặp thầy.
```

### `SC-26` — Tân xuất hiện · `T114–T116`
- **Đạo diễn giọng:** Tân ngọt chậm; người dẫn dryly ở nịnh, rồi nghiêm ở cảm nhận Huyền.
- **Cấm lặp:** Hài nhắm Kim nịnh, không biến ánh mắt Tân thành lãng mạn sạch.
**`T114`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T114_narrator_sc26.wav`
```text
[dryly] Đó là ông Tân, doanh nhân giàu có, vét trắng, nhẫn kim cương lóe sáng, nổi tiếng hào hoa và hào phóng với đàn bà đẹp. Kim đang kẹt vốn, nợ chồng nợ, rất cần mối làm ăn lớn qua tay ông ta. Thế nên Kim nịnh Tân như nịnh thần tài. Tân chưa ngồi, Kim đã kéo ghế. Tân chưa nâng ly, Kim đã rót rượu. Cổ điển, tôn trọng.
```
**`T115`** (`TÂN` · THOẠI · 1/3 · nghỉ 0,45 s) -> `voice/T115_tan_sc26.wav`
```text
Lâu nay nghe tiếng bà Kim đẹp nhất Hà Nội, giờ mới được gặp. Người ta kể vẫn còn thiếu, thiếu cái thần thái này.
```
**`T116`** (`NGƯỜI DẪN` · DẪN · 2/3 · nghỉ 0,85 s) -> `voice/T116_narrator_sc26.wav`
```text
[dryly] Tân nói miệng ngọt như mía lùi, tay nâng ly rượu, đôi mắt dừng trên Huyền lâu hơn phép lịch sự, lướt từ môi đỏ xuống eo thon như đang nhẩm xem mối này lời hay lỗ. Kim đứng bên cạnh cười toe, vợ mình bị nhìn mà anh ta thấy tự hào. Nói vậy thì cứ ok đi. Huyền cảm nhận ánh mắt ấy trên da mình, vừa sợ vừa lạ lẫm một cảm giác được đàn ông thật sự khao khát.
```

### `SC-27` — Chồng đưa vợ ra giao thiệp · `T117–T121`
- **Đạo diễn giọng:** Kim tỉnh bơ tính toán; Huyền sắc lạnh; T120 dryly, T121 hạ nhịp.
- **Cấm lặp:** Không lặp nhiệm vụ bằng giọng giảng; hài dịch cabin khô.
**`T117`** (`KIM` · THOẠI · 1/3 · nghỉ 0,45 s) -> `voice/T117_kim_sc27.wav`
```text
Kim kéo Huyền ra sau tấm rèm, tay vẫn cầm ly rượu, giọng hạ xuống như bàn chuyện làm ăn. "Em tiếp ông Tân cho chu đáo vào. Ông ấy thích người đẹp biết chuyện. Mối này mà thành thì nhà mình phất, đừng làm anh mất mặt."
```
**`T118`** (`HUYỀN` · THOẠI · 2/3 · nghỉ 0,45 s) -> `voice/T118_huyen_sc27.wav`
```text
Huyền nhìn qua khe rèm. Ngoài kia, Tân đang nâng ly, mắt vẫn hướng về phía cô, chờ. "Chu đáo là thế nào hả anh? Rót rượu, mỉm cười, hay ngồi yên cho ông ấy ngắm?"
```
**`T119`** (`KIM` · THOẠI · 2/3 · nghỉ 0,45 s) -> `voice/T119_kim_sc27.wav`
```text
"Cả ba. Cười nhiều vào, ngồi sát một chút, ông ấy nói gì cũng gật đầu. Đừng để khách buồn. Vợ tham tá thì phải biết giao thiệp chứ."
```
**`T120`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T120_narrator_sc27.wav`
```text
[dryly] Dịch cabin cho dễ hiểu nhé: chồng cô vừa giao nhiệm vụ hệ thống, chỉ tiêu là một mối làm ăn, còn công cụ là nụ cười của vợ. Huyền nghe mà lòng lạnh dần, hóa ra trong mắt chồng, cô không phải vợ, cô là một khoản đầu tư. Rồi đích thân Kim kéo chiếc ghế, chân ghế rít một tiếng dài trên nền gạch hoa, đặt Huyền ngồi sát bên Tân đến mức tà áo dài chạm vào ống quần vét trắng. Ánh đèn chùm lướt trên cổ tay trắng của cô khi cô nâng ly, Tân nhìn không chớp mắt. Kim lùi lại một bước, hài lòng như vừa bày xong món đồ quý nhất lên bàn tiệc.
```
**`T121`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,85 s) -> `voice/T121_narrator_sc27.wav`
```text
Kim tưởng mình đang đi một nước cờ cao tay: lấy vợ làm cầu nối, tiền sẽ tự chảy về nhà. Anh ta không ngờ Tân chỉ mỉm cười, nâng ly cảm ơn như cảm ơn người phục vụ. Cờ này Kim tưởng mình cầm quân, hóa ra mình chỉ là người kéo ghế.
```

### `SC-28` — Vụng trộm bắt đầu · `T122–T128`
- **Đạo diễn giọng:** Tân trơn tru; Huyền nửa tin, câu đầu tiên trong tuần sắc mà mềm.
- **Cấm lặp:** Không tả vụng trộm trực diện; kết mở bằng vật chứng tách cà phê.
**`T122`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T122_narrator_sc28.wav`
```text
Ít tuần sau, những buổi tiếp khách ở nhà Kim biến thành những buổi hẹn riêng ngoài quán cà phê, góc khuất sau tấm rèm ren, tách cà phê nguội dần mà hai người vẫn chưa muốn đứng dậy.
```
**`T123`** (`TÂN` · THOẠI · 1/3 · nghỉ 0,45 s) -> `voice/T123_tan_sc28.wav`
```text
"Ở cạnh tôi, em mới đúng là em. Anh ấy chỉ biết đem em ra khoe, còn tôi biết nhìn em." Tân nói khẽ, ngón tay lướt nhẹ qua mu bàn tay Huyền trên mặt bàn, chậm đến mức cô cảm nhận rõ từng nhịp tim mình.
```
**`T124`** (`HUYỀN` · THOẠI · 2/3 · nghỉ 0,45 s) -> `voice/T124_huyen_sc28.wav`
```text
Huyền không rụt tay, chỉ mỉm cười, môi đỏ khẽ cong. "Câu này ông nói với mấy người rồi?"
```
**`T125`** (`TÂN` · THOẠI · 3/3 · nghỉ 0,45 s) -> `voice/T125_tan_sc28.wav`
```text
"Trời đất, em là người đầu tiên!"
```
**`T126`** (`HUYỀN` · THOẠI · 2/3 · nghỉ 0,45 s) -> `voice/T126_huyen_sc28.wav`
```text
"Đầu tiên trong tuần này?"
```
**`T127`** (`TÂN` · THOẠI · 2/3 · nghỉ 0,45 s) -> `voice/T127_tan_sc28.wav`
```text
Tân cười, ghé sát hơn, hơi thở ấm phả bên tai cô. "Đầu tiên mà tôi nói thật lòng. Tin tôi đi."
```
**`T128`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,85 s) -> `voice/T128_narrator_sc28.wav`
```text
Huyền biết câu đó nghe quen, red flag to đùng mà vẫn thấy lòng mình mềm đi. Nhưng từ ngày Lưu mất, đã lâu lắm rồi mới có người hỏi cô buồn chuyện gì, nhìn cô như một người đàn bà chứ không phải một món đồ. Chiều hôm ấy, tách cà phê còn nguyên trên bàn, còn hai người thì biến mất sau tấm rèm ren. Chuyện gì xảy ra sau tấm rèm ấy, Huyền không ghi vào vở. Nhưng từ hôm đó, cô bắt đầu về nhà muộn hơn, và mỉm cười nhiều hơn.
```

### `SC-29` — Kim khen vợ tân thời · `T129–T131`
- **Đạo diễn giọng:** T129 tự hào; T130 dryly phẳng, T131 tin đồn nhanh hơn ô tô.
- **Cấm lặp:** Deadpan, không giải thích punchline.
**`T129`** (`KIM` · THOẠI · 3/3 · nghỉ 0,45 s) -> `voice/T129_kim_sc29.wav`
```text
Tối hôm ấy phòng khách nhà Kim lại sáng đèn, ly rượu vang chạm nhau leng keng, bạn bè cười nói rộn ràng. Kim nâng ly, răng vàng lóe sáng, giọng đầy tự hào: "Vợ tôi tân thời lắm, giao thiệp rộng lắm, các anh thấy có ai bằng vợ tôi không?"
```
**`T130`** (`NGƯỜI DẪN` · DẪN · 2/3 · nghỉ 0,45 s) -> `voice/T130_narrator_sc29.wav`
```text
[dryly] Rộng thật. Rộng đến mức lịch hẹn của Huyền còn kín hơn lịch tiếp khách của chồng.
```
**`T131`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,85 s) -> `voice/T131_narrator_sc29.wav`
```text
[dryly] Cả phòng cười, Kim cười theo, chỉ có mấy bà vợ ngồi góc phòng là liếc nhau, môi mím lại. Tin đồn đi nhanh hơn ô tô nhà Kim, cả phố bắt đầu xì xào trước cả khi Kim kịp nhận ra mình vừa flex cái gì.
```

### `SC-30` — Say men tự do · `T132–T134`
- **Đạo diễn giọng:** Nhịp say sáng rồi hụt; T133 nhỏ, T134 gấp mà rõ.
- **Cấm lặp:** Không đùa trên tự vấn; hài dừng ở flex cảnh trước.
**`T132`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T132_narrator_sc30.wav`
```text
Huyền nhận quà, nhận vòng ngọc, nhận những buổi hẹn sau rèm ren, và học cách nói dối ngày một trơn tru. Áo dài mới ôm eo, môi son đỏ, bước đi giữa đêm hội mà bao ánh mắt đàn ông ngoái theo. Cô thấy mình rực rỡ, thấy mình được khao khát, thấy mình cuối cùng cũng sống.
```
**`T133`** (`HUYỀN` · SUY NGHĨ · 1/3 · nghỉ 0,45 s) -> `voice/T133_huyen_sc30.wav`
```text
Đêm về, ngồi trước gương tháo vòng ngọc, cô bỗng hỏi mình: "Mình đang trả thù anh ấy, hay đang tự lừa mình?"
```
**`T134`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,85 s) -> `voice/T134_narrator_sc30.wav`
```text
Cô viết câu ấy vào lề cuốn vở rồi gạch đi, gạch mạnh đến rách giấy. Chưa kịp tự trả lời, thì ngoài cổng đã có tiếng ô tô phanh gấp, tiếng Kim quát tháo vọng vào sân. Chuyện vỡ lở rồi.
```

### `SC-31` — Dấu hiệu bị phát hiện · `T135–T138`
- **Đạo diễn giọng:** Căng dần; người hầu run nhẹ, Kim cụt, lặng trước đọc lại thư.
- **Cấm lặp:** Không nhảy cóc tai tiếng; T135.1/T135.2 là nhân quả, đọc như tích tụ.
**`T135`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T135_narrator_sc31.wav`
```text
Sáng hôm sau, phòng khách còn vương mùi rượu vang đêm trước, ly chưa kịp rửa, ghế còn xô lệch. Kim ngồi một mình, tay gõ nhịp lên mặt bàn. Vì sợ tai tiếng làm hỏng việc làm ăn, anh ta đã dặn sẵn gia nhân: hễ có thư lạ gửi bà, phải trình cho ông trước.
```
**`T135.1`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T135.1_narrator_sc31.wav`
```text
Mấy tuần trước đó, Kim đã nghe loáng thoáng ở quán cà phê người ta nhắc tên vợ mình rồi cười. Về nhà, anh ta để ý thấy Huyền hay về muộn, áo dài thoang thoảng mùi nước hoa lạ, môi son đậm hơn mọi ngày. Hỏi thì cô chỉ nói đi dạo phố. Kim không bắt được tận tay, nhưng lòng đã gợn sóng.
```
**`T135.2`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T135.2_narrator_sc31.wav`
```text
Thế nên anh ta mới dặn gia nhân canh chừng thư từ. Tai tiếng không tự nhiên mà có, nó rỉ ra từng giọt, từ những buổi về muộn, từ nụ cười của người ngoài phố, cho đến sáng hôm ấy thì giọt nước tràn ly.
```
**`T136`** (`NGƯỜI HẦU` · THOẠI · 1/3 · nghỉ 0,45 s) -> `voice/T136_nguoi-hau_sc31.wav`
```text
Người hầu bước vào, tay cầm phong bì, giọng run run: "Thưa ông, sáng nay có người đưa lá thư này cho bà."
```
**`T137`** (`KIM` · THOẠI · 1/3 · nghỉ 0,45 s) -> `voice/T137_kim_sc31.wav`
```text
"Đưa đây." Kim giật lấy, xé phong bì, mắt quét từng dòng chữ. Mặt anh ta đỏ dần, rồi tái đi, tay cầm thư run lên.
```
**`T138`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,85 s) -> `voice/T138_narrator_sc31.wav`
```text
Kim đọc một lượt. Đọc lại lần nữa. Rồi gấp làm tư, bỏ vào túi áo, đứng dậy đi thẳng xuống phòng khách, giày nện cộp cộp trên nền gạch hoa.
```

### `SC-32` — Kim bắt gặp · `T139–T144`
- **Đạo diễn giọng:** Kim quát có kiểm soát; Huyền lạnh; T142 measured lặng 1,2s, T142.1 như đàn ông từng trải nói với anh em.
- **Cấm lặp:** Câu đau phẳng; bình luận người dẫn không công kích đàn ông, nói đời.
**`T139`** (`KIM` · THOẠI · 3/3 · nghỉ 0,45 s) -> `voice/T139_kim_sc32.wav`
```text
Huyền đang ngồi trước gương chải tóc thì cửa bật mở. Kim ném lá thư xuống bàn trang điểm, quát: "Cô làm nhục tôi trước cả cái đất Hà Nội này!"
```
**`T140`** (`HUYỀN` · THOẠI · 2/3 · nghỉ 0,45 s) -> `voice/T140_huyen_sc32.wav`
```text
Huyền nhìn lá thư, rồi nhìn chồng qua gương, giọng bình thản đến lạnh người: "Ai bảo tôi ngồi cạnh ông ta? Ai bảo tôi phải cười?"
```
**`T141`** (`KIM` · THOẠI · 1/3 · nghỉ 0,45 s) -> `voice/T141_kim_sc32.wav`
```text
"Tôi bảo cô tiếp khách. Tôi không bảo cô yêu khách."
```
**`T142`** (`HUYỀN` · THOẠI · 2/3 · nghỉ 1,2 s) -> `voice/T142_huyen_sc32.wav`
```text
[measured] Huyền đứng dậy, quay lại đối mặt chồng, mắt không chớp: "Anh dặn kỹ quá. Chỉ quên hỏi vợ anh có phải là người không."
```
**`T142.1`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T142.1_narrator_sc32.wav`
```text
[measured] Anh em nghe này, phụ nữ là sinh vật của cảm xúc. Đàn ông mình hay nghĩ vợ ở nhà là của mình rồi, không cần hỏi han, không cần nhìn ngó. Nhưng ngoài kia, chỉ cần một thằng đàn ông khác chịu nghe cô ấy nói hết câu, chịu hỏi cô ấy buồn chuyện gì, nhìn cô ấy như một người đàn bà thật sự, thì trái tim cô ấy sẽ tự tìm về phía người ấy. Không phải vì cô ấy hư, mà vì ở nhà cô ấy đã bị đối xử như một món đồ quá lâu. Kim bảo vợ ngồi cạnh Tân, cười với Tân, mà lại cấm cô có cảm xúc. Đó là bảo một người đứng dưới mưa mà không được ướt.
```
**`T143`** (`KIM` · THOẠI · 2/3 · nghỉ 0,45 s) -> `voice/T143_kim_sc32.wav`
```text
Kim nghẹn họng, rồi gằn từng tiếng: "Từ mai cô xuống bếp. Cái nhà này không còn bà chủ nào hết."
```
**`T144`** (`HUYỀN` · THOẠI · 2/3 · nghỉ 0,85 s) -> `voice/T144_huyen_sc32.wav`
```text
Huyền cười, nụ cười đau hơn khóc: "Bà chủ? Tôi chỉ là món đồ anh đem khoe. Đồ hỏng thì anh cất xuống bếp."
```

### `SC-33` — Giáng xuống con sen · `T145–T146`
- **Đạo diễn giọng:** Sober, tương phản phòng khách/bếp bằng nhịp chậm.
- **Cấm lặp:** Không đùa trên nỗi đau, không khóc.
**`T145`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T145_narrator_sc33.wav`
```text
[sober] Người đàn bà từng mặc áo dài lụa đi khiêu vũ, sáng hôm sau mặc áo nâu cầm chổi quét sân, tay phồng rộp vì nước lạnh, làm chẳng khác nào con sen, tức người ở trong nhà. Khách khứa vẫn tới, Kim vẫn cười nói rộn ràng trên phòng khách, chỉ có Huyền là biến mất khỏi mọi bữa tiệc.
```
**`T146`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,85 s) -> `voice/T146_narrator_sc33.wav`
```text
[sober] Kim không dám đuổi cô đi, sợ thiên hạ đàm tiếu. Còn Huyền cũng không còn đường về nhà mẹ đẻ: cha mẹ cô sợ mang tiếng xấu với họ hàng, đã sớm nhắn không cho cô bước qua cổng. Cô ngồi trong xó bếp tối, nghe tiếng nhạc khiêu vũ vọng xuống từ phòng khách, mà thấy đời mình như chiếc ly vỡ, không ai buồn nhặt.
```

### `SC-34` — Nhẫn nhục chờ tha thứ · `T147–T149`
- **Đạo diễn giọng:** Đều dài ngày; canh nóng nhỏ, câu kết phẳng như tự hiểu.
- **Cấm lặp:** Không lặp cảnh 33; cảnh này là nhận thức, không chỉ khổ.
**`T147`** (`NGƯỜI HẦU` · THOẠI · 2/3 · nghỉ 0,45 s) -> `voice/T147_nguoi-hau_sc34.wav`
```text
Nhiều tuần liền, Huyền ở xó bếp, sáng quét sân, trưa rửa bát, tối nghe tiếng nhạc khiêu vũ vọng xuống từ phòng khách. Người hầu lén để phần canh nóng: "Bà ơi, con để phần bà ít canh nóng nhé?"
```
**`T148`** (`HUYỀN` · THOẠI · 1/3 · nghỉ 0,45 s) -> `voice/T148_huyen_sc34.wav`
```text
Huyền lắc đầu: "Đừng. Ông ấy thấy thì em mất việc."
```
**`T149`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,85 s) -> `voice/T149_narrator_sc34.wav`
```text
Cô chờ Kim nguôi giận, chờ một câu tha thứ, chờ đến khi nhận ra chồng mình không giận vì mất vợ, anh ta giận vì mất mặt. Mất mặt thì không tha thứ được. Thế nên cô mới nghĩ đến Tân, người duy nhất từng hứa hẹn với mình.
```

### `SC-35` — Tìm Tân cầu cứu · `T150–T152`
- **Đạo diễn giọng:** Run nhẹ, rõ chữ; câu nhắc lời hứa chậm.
- **Cấm lặp:** Không diễn run quá; bám víu nằm ở lặp lời hứa.
**`T150`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T150_narrator_sc35.wav`
```text
Một buổi chiều, Huyền lẻn ra khỏi bếp, áo nâu còn vương mùi khói, đi dọc phố đến gõ đúng cánh cửa nhà ông Tân. Tay cô run, gõ ba tiếng rồi đứng chờ, tim đập thình thịch.
```
**`T151`** (`HUYỀN` · THOẠI · 3/3 · nghỉ 0,45 s) -> `voice/T151_huyen_sc35.wav`
```text
Cửa mở, Tân đứng đó trong vét trắng. Huyền bám lấy tay áo hắn: "Anh Tân, nhà tôi biết hết rồi. Anh đưa em đi."
```
**`T152`** (`HUYỀN` · THOẠI · 2/3 · nghỉ 0,85 s) -> `voice/T152_huyen_sc35.wav`
```text
"Anh từng bảo chưa gặp ai như em mà. Anh bảo ở cạnh anh, em mới đúng là em mà."
```

### `SC-36` — Tân thoái thác · `T153–T156`
- **Đạo diễn giọng:** Tân lạnh dần tỉnh bơ; Huyền sững rồi sắc.
- **Cấm lặp:** Không quát; sắc lạnh hơn khóc.
**`T153`** (`TÂN` · THOẠI · 1/3 · nghỉ 0,45 s) -> `voice/T153_tan_sc36.wav`
```text
Tân gỡ tay cô ra, lùi một bước, giọng lạnh dần: "Chuyện này khó lắm em. Anh sắp có chuyến đi Pháp, còn gia đình, còn danh dự nữa."
```
**`T154`** (`HUYỀN` · THOẠI · 3/3 · nghỉ 0,45 s) -> `voice/T154_huyen_sc36.wav`
```text
Huyền sững lại, rồi mắt sắc lên: "Lúc anh thề, danh dự của anh đi đâu?"
```
**`T155`** (`TÂN` · THOẠI · 1/3 · nghỉ 0,45 s) -> `voice/T155_tan_sc36.wav`
```text
Tân nhún vai, tỉnh bơ: "Thật ra anh nói em đừng giận, bên ngoài anh cũng còn dăm bảy cô. Mình vui với nhau là chính."
```
**`T156`** (`TÂN` · THOẠI · 1/3 · nghỉ 0,85 s) -> `voice/T156_tan_sc36.wav`
```text
"Đừng làm khó nhau. Anh lo cho em một khoản này coi như xong chuyện."
```

### `SC-37` — Hai nhẫn kim cương · `T157–T158`
- **Đạo diễn giọng:** Lặng, trầm; kim cương lóe đọc lạnh.
- **Cấm lặp:** Im lặng trước hành động; không nhạc sướt.
**`T157`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T157_narrator_sc37.wav`
```text
Hắn đặt lên bàn hai chiếc nhẫn kim cương kèm tờ giấy tiễn, nhẹ tay như người ta thanh toán một bữa ăn. Kim cương lóe sáng dưới đèn, đẹp lạnh lùng.
```
**`T158`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,85 s) -> `voice/T158_narrator_sc37.wav`
```text
Huyền nhìn hai chiếc nhẫn rất lâu, nhớ những buổi chiều sau rèm ren, nhớ câu "em là người đầu tiên". Rồi cô đẩy thẳng chúng ngược về phía hắn, tay không run nữa.
```

### `SC-38` — Từ chối và bỏ về · `T159–T161`
- **Đạo diễn giọng:** Huyền rõ chữ; người dẫn hạ giọng rồi dryly ở câu đời.
- **Cấm lặp:** Trào phúng người dẫn sau kiêu hãnh, không cười Huyền.
**`T159`** (`HUYỀN` · THOẠI · 2/3 · nghỉ 0,45 s) -> `voice/T159_huyen_sc38.wav`
```text
"Anh cất đi. Em mất nhiều thứ rồi, nhưng không nhận tiền bố thí để anh đi yên thân đâu."
```
**`T160`** (`NGƯỜI DẪN` · DẪN · 2/3 · nghỉ 0,45 s) -> `voice/T160_narrator_sc38.wav`
```text
Cô bước ra giữa cơn mưa đêm, áo nâu ướt sũng, trong túi còn đúng mấy hào. Phố vắng, đèn đường vàng vọt, tiếng mưa gõ trên mái hiên.
```
**`T161`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,85 s) -> `voice/T161_narrator_sc38.wav`
```text
[dryly] Không nơi nào để đi, đêm ấy cô lại phải lê bước về đúng ngôi nhà vừa nhốt mình dưới bếp. Anh em thấy không, đàn ông hứa thì hay lắm, đến lúc phải chịu trách nhiệm thì ai cũng bận đi Pháp. Tân red flag to đùng, Huyền thấy mà vẫn đâm đầu, đúng là yêu vào thì ai cũng mù. Còn Kim ở nhà vẫn tưởng mình khôn, vợ mình bị người ta trả lại như món hàng lỗi, anh ta còn không biết.
```

### `SC-39` — Xó bếp dài ngày · `T162–T163`
- **Đạo diễn giọng:** Chậm rồi bật quyết tâm; câu gương văn học, không nông.
- **Cấm lặp:** Huyền không xấu đi; mệt nằm ở mắt sâu, không hốc hác diễn.
**`T162`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T162_narrator_sc39.wav`
```text
Cửa trước đã khóa, Huyền vòng vào bằng cửa bếp, áo ướt dính vào người, ngồi co ro bên bếp lửa tàn. Vài hôm sau, qua miệng người hầu, cô nghe tin ông Tân đã thu xếp vào Sài Gòn để kịp chuyến tàu sang Pháp. Hắn chạy nhanh thật, nhanh hơn cả lời hứa của hắn.
```
**`T163`** (`HUYỀN` · SUY NGHĨ · 1/3 · nghỉ 0,85 s) -> `voice/T163_huyen_sc39.wav`
```text
Huyền nhìn vào gương mờ, thấy gương mặt mình vẫn đẹp, chỉ gầy đi và buồn hơn, mắt sâu thẳm như hai giếng nước. Cô thì thầm với bóng mình trong gương: "Người ta có thể quên một lời hứa trong một đêm, nhưng người nghe thì mang nó đi suốt cả đời. Mình phải đi, không phải để níu hắn, mà để tự tay khép lại cánh cửa này."
```

### `SC-40` — Bán nữ trang · `T164–T166`
- **Đạo diễn giọng:** Tiếng cân supplement; Huyền cụt, đếm tiền hai lần nhịp rõ.
- **Cấm lặp:** Không bi lụy cân vàng; quyết liệt thực tế.
**`T164`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T164_narrator_sc40.wav`
```text
Sáng hôm sau, Huyền mở hộp gỗ nhỏ, đồ hồi môn cha mẹ trao ngày cưới nay chỉ còn một đôi vòng và cái kiềng đeo cổ. Cô cầm lên, nặng trĩu, rồi gói vào khăn tay, bước ra phố.
```
**`T165`** (`HUYỀN` · THOẠI · 2/3 · nghỉ 0,45 s) -> `voice/T165_huyen_sc40.wav`
```text
Trong tiệm vàng, tiếng cân leng keng, Huyền đặt gói khăn lên mặt quầy: "Ông cân giúp tôi. Tôi bán cả."
```
**`T166`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,85 s) -> `voice/T166_narrator_sc40.wav`
```text
Chỗ vàng bạc cuối cùng ấy đổi được một xấp tiền, vừa đủ tấm vé tàu vào thẳng Sài Gòn. Cô đếm tiền hai lần, rồi cất kỹ vào ngực áo.
```

### `SC-41` — Đường tìm người · `T167–T170`
- **Đạo diễn giọng:** Hành trình cạn dần; câu cuối measured, lặng sau rèm.
- **Cấm lặp:** Không công kích đàn ông; nói đời về lòng nguội.
**`T167`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T167_narrator_sc41.wav`
```text
Tàu vào Sài Gòn, nắng gắt, phố đông, Huyền hỏi qua nhà ga, qua mấy dãy nhà trọ, tiền trong túi vơi đi từng ngày, áo nâu bạc màu mà dáng vẫn thanh, giày mòn gót, người qua đường vẫn ngoái nhìn. Mãi mới lần ra được căn nhà ông Tân đang ở tạm, cửa sơn xanh, rèm cửa sổ gác hai khép hờ.
```
**`T168`** (`HUYỀN` · THOẠI · 1/3 · nghỉ 0,45 s) -> `voice/T168_huyen_sc41.wav`
```text
Cô gõ cửa, giọng khản đặc: "Nhắn với ông Tân là có người từ Hà Nội vào đợi."
```
**`T169`** (`NGƯỜI HẦU` · THOẠI · 2/3 · nghỉ 0,45 s) -> `voice/T169_nguoi-hau_sc41.wav`
```text
Người hầu hé cửa, liếc cô từ đầu đến chân: "Ông chủ đi vắng ạ."
```
**`T170`** (`NGƯỜI DẪN` · DẪN · 2/3 · nghỉ 0,85 s) -> `voice/T170_narrator_sc41.wav`
```text
Huyền ngẩng lên. Trên khung cửa sổ gác hai, có bàn tay vừa vội vàng kéo sập tấm rèm lại. Đời là vậy, khi người ta còn muốn, ngàn dặm cũng gần, khi lòng đã nguội, một tấm rèm cũng thành bức tường.
```

### `SC-42` — Chặng 4 — Trụy lạc · `T171–T172`
- **Đạo diễn giọng:** Sober, nặng ngắt rõ; xe kéo xa dần supplement.
- **Cấm lặp:** Cấm hài; không dùng hook tên bị xóa nhảy cóc.
**`T171`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T171_narrator_sc42.wav`
```text
[sober] Mấy ngày sau đêm mưa ấy, Huyền vẫn lang thang ở Sài Gòn, tiền cạn, không dám quay lại nhà Tân, cũng không còn mặt mũi về Bắc. Phố Sài Gòn về đêm đèn vàng hắt trên mặt đường ướt, tiếng xe kéo lóc cóc xa dần. Không người thân ở Sài Gòn, không tiền mua vé về Bắc, cha mẹ ở quê thì đã đoạn tuyệt. Huyền đứng giữa phố lạ, áo nâu mỏng, tay ôm chiếc túi vải rỗng, đẹp mà lạc lõng như một bông hoa rơi xuống vũng nước.
```
**`T172`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,85 s) -> `voice/T172_narrator_sc42.wav`
```text
[sober] Hết sạch chỗ trú chân, cô lang thang ngoài phố đêm, bụng đói cồn cào, chân mỏi rã rời, thì gặp một người đàn bà chủ nhà trọ đứng dưới mái hiên, mắt nhìn cô từ đầu đến chân, chậm rãi, tính toán.
```

### `SC-43` — Không còn đường lui · `T173–T178`
- **Đạo diễn giọng:** Giọng bà chủ ngọt đầu, đanh sau; áo mới/phấn son lặng, không chọn đi ở giả.
- **Cấm lặp:** Bà chủ ngọt mà đanh, không diễn ác lố.
**`T173`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T173_narrator_sc43.wav`
```text
Bà chủ ấy quen nhìn người cùng đường, nhất là những cô gái đẹp sa cơ. Bà đón Huyền vào, dọn cơm nóng tận tay, canh còn bốc khói, giọng ngọt như mía lùi.
```
**`T174`** (`BÀ CHỦ` · THOẠI · 1/3 · nghỉ 0,45 s) -> `voice/T174_ba-chu_sc43.wav`
```text
"Cháu đói thì ăn đi đã. Tiền nong tính sau."
```
**`T175`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T175_narrator_sc43.wav`
```text
Đúng ba hôm sau, tiền nong được tính thật, cả tiền ăn, tiền ở lẫn tiền thuốc men, ghi rõ từng hào trong cuốn sổ tay của bà chủ. Huyền nhìn con số mà tay lạnh ngắt.
```
**`T176`** (`BÀ CHỦ` · THOẠI · 2/3 · nghỉ 0,45 s) -> `voice/T176_ba-chu_sc43.wav`
```text
Bà chủ khép sổ, giọng đanh lại: "Giờ cô lấy gì trả tôi? Thôi, ở lại đây làm. Cơm, áo, giường nằm có cả, đời này ai chẳng bán một thứ gì."
```
**`T177`** (`BÀ CHỦ` · THOẠI · 1/3 · nghỉ 0,45 s) -> `voice/T177_ba-chu_sc43.wav`
```text
"Người ta bán chữ, bán hàng. Mình bán nụ cười. Khác nhau mỗi cái biển hiệu."
```
**`T178`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,85 s) -> `voice/T178_narrator_sc43.wav`
```text
Bà ta chẳng cần lớn tiếng dọa nạt. Chỉ cần một món nợ không trả nổi là đủ khóa cửa. Huyền ngồi lặng, nghe tiếng mưa gõ trên mái tôn. Bà chủ đặt trước mặt cô một bộ áo dài mới, thơm mùi vải, và một hộp phấn son. Cô nhìn bộ áo rất lâu. Ngoài kia mưa vẫn rơi, trong này đèn vẫn sáng. Bà chủ không giục, chỉ ngồi chờ, như người ta chờ một con cá tự cắn câu.
```

### `SC-44` — Vào làng chơi · `T179–T183`
- **Đạo diễn giọng:** Huyền cười đắng tỉnh táo; bà chủ tỉnh bơ đời; T183 measured.
- **Cấm lặp:** Câu bà chủ đúng một nửa phải rõ: ngoài kia giả vờ tình thương/lễ giáo.
**`T179`** (`HUYỀN` · THOẠI · 2/3 · nghỉ 0,45 s) -> `voice/T179_huyen_sc44.wav`
```text
Huyền nhìn bộ áo dài mới, rồi ngẩng lên, cười đắng: "Cha tôi gả tôi để lấy tiếng giàu. Chồng tôi dùng tôi để lấy mối làm ăn. Người tình trả giá tôi bằng hai chiếc nhẫn. Giờ đến bà, bà trả giá tôi bằng một món nợ."
```
**`T180`** (`BÀ CHỦ` · THOẠI · 1/3 · nghỉ 0,45 s) -> `voice/T180_ba-chu_sc44.wav`
```text
Bà chủ không giận, chỉ mở cuốn sổ nợ, giọng tỉnh bơ: "Ở đây ít ra cô biết rõ giá của mình. Ngoài kia, người ta dùng cô mà còn bắt cô cảm ơn."
```
**`T180.1`** (`BÀ CHỦ` · THOẠI · 1/3 · nghỉ 0,45 s) -> `voice/T180.1_ba-chu_sc44.wav`
```text
Bà chủ nhìn Huyền, giọng đời: "Mẹ cô ngày xưa không dám trả lời, để tôi trả lời thay. Đàn bà sinh ra đã có giá, khác nhau ở chỗ ai là người ra giá. Cha mẹ ra giá bằng lễ giáo, chồng ra giá bằng mối làm ăn, còn ở đây, cô tự ra giá cho mình."
```
**`T181`** (`HUYỀN` · THOẠI · 2/3 · nghỉ 0,45 s) -> `voice/T181_huyen_sc44.wav`
```text
Huyền im lặng một lúc, rồi nói rõ từng chữ: "Bà ghi sổ đi. Nhưng đừng ghi tên thật của tôi. Cái tên ấy, cha mẹ tôi đã xóa rồi."
```
**`T182`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T182_narrator_sc44.wav`
```text
Bà chủ chấm mực, viết một cái tên khác, nét bút chậm rãi, mực đen loang trên giấy trắng. Từ nét bút ấy, cô con gái ông phán chính thức bước vào làng chơi.
```
**`T183`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,85 s) -> `voice/T183_narrator_sc44.wav`
```text
[measured] Bà chủ nói đúng một nửa, và nửa đúng ấy mới đau. Ngoài kia, cha gả cô, chồng dùng cô, người tình trả giá cô, mà ai cũng nhân danh tình thương, lễ giáo, không ai chịu thừa nhận mình đang mua bán. Ở đây thì khác, giá ghi rõ trong sổ, nợ ghi rõ từng hào. Ít ra ở đây, người ta không giả vờ.
```

### `SC-45` — Đêm đầu tiên · `T184`
- **Đạo diễn giọng:** Sober rất chậm, lặng 1,6s; câu vở phẳng.
- **Cấm lặp:** Cấm hài, cấm gợi dục trực diện; gợi cảm chỉ trang phục/ánh mắt.
**`T184`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 1,6 s) -> `voice/T184_narrator_sc45.wav`
```text
[sober] Đêm đầu tiên sau cánh cửa đèn đỏ, Huyền mặc bộ áo dài mới ôm lấy eo thon, môi son đỏ, tóc uốn ôm vai, đứng trước gương mà không dám nhìn thẳng vào mắt mình. Tiếng nhạc vọng từ phòng khách, tiếng ly chạm, tiếng cười đàn ông. Cô mở trang sau của cuốn vở học trò cũ, viết vỏn vẹn một dòng: hôm nay tôi không soi gương.
```

### `SC-46` — Khách đủ hạng · `T185–T189`
- **Đạo diễn giọng:** Nhịp dồn; khách đạo mạo rồi hạ giọng, người dẫn dryly.
- **Cấm lặp:** Châm biếm khách, không châm biếm Huyền.
**`T185`** (`NGƯỜI DẪN` · DẪN · 2/3 · nghỉ 0,45 s) -> `voice/T185_narrator_sc46.wav`
```text
[dryly] Từ đó, khách tìm tới đủ hạng, ai cũng bị hút bởi vẻ đẹp của Huyền, eo thon, da trắng, ánh mắt buồn mà mê hoặc. Có ông ban ngày giảng luân lý, có ông làm thơ ca ngợi sự trinh tiết.
```
**`T186`** (`KHÁCH` · THOẠI · 2/3 · nghỉ 0,45 s) -> `voice/T186_khach_sc46.wav`
```text
Một ông khách nâng ly, giọng đạo mạo: "Cái nhà này thật là nỗi nhục của phong hóa!"
```
**`T187`** (`KHÁCH` · THOẠI · 1/3 · nghỉ 0,45 s) -> `voice/T187_khach_sc46.wav`
```text
Rồi ông ta liếc Huyền, hạ giọng: "Cho thêm ấm trà."
```
**`T188`** (`NGƯỜI DẪN` · DẪN · 2/3 · nghỉ 0,45 s) -> `voice/T188_narrator_sc46.wav`
```text
[dryly] Nói cho dễ hiểu, ông ta vừa chê chỗ này làm hỏng đạo đức xã hội xong, đã ngồi lại tới tận hai giờ sáng, về sau cùng.
```
**`T189`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,85 s) -> `voice/T189_narrator_sc46.wav`
```text
[dryly] Ban đêm họ gặp nhau ở đây, và ai cũng giả vờ không nhận ra ai. Tiện thật.
```

### `SC-47` — Sành sỏi dần · `T190–T192`
- **Đạo diễn giọng:** Bà chủ đanh; Huyền cười trong giọng mà rỗng, cầu nối rõ địa lý.
- **Cấm lặp:** Không diễn mời gọi; mệt đều là chính.
**`T190`** (`BÀ CHỦ` · THOẠI · 1/3 · nghỉ 0,45 s) -> `voice/T190_ba-chu_sc47.wav`
```text
Bà chủ đứng sau lưng Huyền trước gương, chỉnh lại cổ áo cho hở vừa đủ, giọng đanh: "Cười lên. Mắt cũng phải cười. Đàn ông trả tiền cho cái nhìn ấy đấy."
```
**`T191`** (`HUYỀN` · THOẠI · 1/3 · nghỉ 0,45 s) -> `voice/T191_huyen_sc47.wav`
```text
Huyền mỉm cười trong gương, môi đỏ cong lên, mắt long lanh: "Cười thế này được chưa ạ?"
```
**`T192`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,85 s) -> `voice/T192_narrator_sc47.wav`
```text
Được đến mức chính cô cũng không phân biệt nổi đâu là giả. Nửa năm sau, món nợ của Huyền bị sang tay cho một nhà đèn đỏ lớn ngoài Hà Nội, cô lại quay về đúng thành phố cũ, chỉ khác cái tên.
```

### `SC-48` — Tiền và tủi nhục · `T193–T194`
- **Đạo diễn giọng:** Đếm tiền nhịp khô; áo trễ vai/phấn son chỉ hình, giọng không gợi.
- **Cấm lặp:** Không chua quá; đều và mệt.
**`T193`** (`HUYỀN` · SUY NGHĨ · 1/3 · nghỉ 0,45 s) -> `voice/T193_huyen_sc48.wav`
```text
Đêm về, Huyền ngồi trước gương đếm tiền, áo dài trễ vai, phấn son còn nguyên: "Trả bà chủ, trả tiền áo, trả tiền phấn. Còn lại ba đồng."
```
**`T194`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,85 s) -> `voice/T194_narrator_sc48.wav`
```text
Nợ cũ vừa vơi đi một đồng thì bà chủ đã biên thêm món mới vào sổ. Vòng xoáy ấy không có điểm dừng.
```

### `SC-49` — Mệt mỏi · `T195–T197`
- **Đạo diễn giọng:** Nhỏ, thương; câu gương thì thầm, bà chủ phẳng.
- **Cấm lặp:** Bỏ bệnh; không diễn ốm, Huyền vẫn đẹp xanh xao.
**`T195`** (`NGƯỜI DẪN` · DẪN · 2/3 · nghỉ 0,45 s) -> `voice/T195_narrator_sc49.wav`
```text
Rồi Huyền mệt mỏi dần, người gầy đi, da vẫn trắng mà xanh xao, mắt sâu thẳm. Đêm nào cũng thức tới hai giờ sáng, sáng dậy lại trang điểm, cười, tiếp khách.
```
**`T196`** (`HUYỀN` · THOẠI · 2/3 · nghỉ 0,45 s) -> `voice/T196_huyen_sc49.wav`
```text
Một buổi sáng, cô nhìn mình trong gương, thì thầm: "Mình còn cười được bao lâu nữa?"
```
**`T197`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,85 s) -> `voice/T197_narrator_sc49.wav`
```text
Bà chủ đi qua, liếc nhìn, chỉ nói một câu: mệt thì nghỉ một hôm, nợ vẫn tính. Huyền gấp khăn, đứng dậy, không nói gì nữa.
```

### `SC-50` — Bạn cũ xa lánh · `T198–T201`
- **Đạo diễn giọng:** Bạn gái vội; Huyền mỉm cười buồn đẹp, người dẫn đời chậm.
- **Cấm lặp:** Câu đau phẳng nhất; không khóc.
**`T198`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T198_narrator_sc50.wav`
```text
Một chiều đi dạo ngoài phố Hà Nội, nắng vàng hắt trên mặt đường, Huyền bất ngờ chạm mặt cô bạn thân từng rủ mình đi khiêu vũ năm nào, nay đã có chồng, áo dài gấm, tay đeo vòng ngọc.
```
**`T199`** (`BẠN GÁI` · THOẠI · 3/3 · nghỉ 0,45 s) -> `voice/T199_ban-gai_sc50.wav`
```text
Cô bạn sững lại, mắt mở to, rồi vội quay đi: "Huyền? Không, chắc tôi nhầm người."
```
**`T200`** (`HUYỀN` · THOẠI · 1/3 · nghỉ 0,45 s) -> `voice/T200_huyen_sc50.wav`
```text
Huyền mỉm cười, nụ cười buồn mà đẹp: "Vâng. Chị nhầm."
```
**`T201`** (`NGƯỜI DẪN` · DẪN · 2/3 · nghỉ 0,85 s) -> `voice/T201_narrator_sc50.wav`
```text
Cô bạn kéo tay chồng rảo bước thật nhanh, như sợ mang tiếng với người đi đường. Huyền đứng lại giữa phố, tay ôm chiếc túi nhỏ, nhìn theo bóng bạn cũ xa dần. Đời là vậy, khi còn sáng, ai cũng muốn đứng gần, khi đã tối, ai cũng sợ bị lây bóng.
```

### `SC-51` — Nhớ Nàng Thơ · `T202–T203`
- **Đạo diễn giọng:** Áp áo vào ngực supplement; câu cuối nhẹ như tự trêu.
- **Cấm lặp:** Đau tự cười, không sướt.
**`T202`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T202_narrator_sc51.wav`
```text
Trở về căn phòng nhỏ, Huyền mở đáy rương ra, vẫn còn chiếc áo dài trắng thời đi học đã ngả màu vàng, thơm mùi long não. Cô áp áo vào ngực, nhớ lớp học, nhớ Quý đứng sau cột điện, nhớ Lưu tay kẹp sách sờn gáy.
```
**`T203`** (`HUYỀN` · THOẠI · 2/3 · nghỉ 0,85 s) -> `voice/T203_huyen_sc51.wav`
```text
Cô tự cười, mắt ướt: "Mặc không vừa nữa. Vứt thì không nỡ."
```

### `SC-52` — Cuốn vở bắt đầu · `T204–T205`
- **Đạo diễn giọng:** Chậm; T205 measured, chữ rõ không run.
- **Cấm lặp:** Không đọc như tuyên ngôn lớn; ý chí sáng lên nhỏ.
**`T204`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T204_narrator_sc52.wav`
```text
Đêm mưa ấy, Huyền ngồi bên đèn dầu leo lét, gạt sang một bên mấy dòng rời rạc cũ, lật những trang giấy còn trắng tinh ở đầu cuốn vở để viết lại trọn đời mình theo đúng thứ tự. Ngoài kia mưa gõ trên mái tôn, trong này ngòi bút run run trên giấy.
```
**`T205`** (`HUYỀN` · ĐỌC VỞ · 1/3 · nghỉ 0,85 s) -> `voice/T205_huyen_sc52.wav`
```text
[measured] Cô viết dòng đầu tiên, chữ rõ ràng, không run nữa: "Tôi tên là Huyền. Tôi viết tên thật, lần này thôi. Vì ngoài kia, không ai còn gọi tôi bằng cái tên ấy."
```

### `SC-53` — Viết để cảnh tỉnh · `T206–T209`
- **Đạo diễn giọng:** Giọng đọc vở gần, rõ; người dẫn supplement nợ dầu.
- **Cấm lặp:** Đọc vở miệng không nhép; sắc lạnh thức tỉnh, không giảng đạo.
**`T206`** (`HUYỀN` · ĐỌC VỞ · 1/3 · nghỉ 0,45 s) -> `voice/T206_huyen_sc53.wav`
```text
[measured] "Nếu có cô gái nào đọc đến đây, xin cứ hỏi. Hỏi cho đến khi có người trả lời. Đừng im lặng như tôi, im lặng là cách người ta dạy con gái tự chôn mình."
```
**`T207`** (`HUYỀN` · ĐỌC VỞ · 2/3 · nghỉ 0,45 s) -> `voice/T207_huyen_sc53.wav`
```text
[measured] "Nếu có bậc cha mẹ nào đọc đến đây, xin nghe con mình nói hết một câu. Chỉ một câu thôi, có khi cứu được cả một đời người."
```
**`T208`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T208_narrator_sc53.wav`
```text
Cô viết liền mười bảy đêm dưới ngọn đèn dầu leo lét, mắt mờ đi, tay mỏi rã rời. Đêm nào bà chủ cũng ghi thêm tiền dầu vào sổ.
```
**`T209`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,85 s) -> `voice/T209_narrator_sc53.wav`
```text
Đúng là mọi thứ đều tính thành nợ, trừ sự thật mà cô giữ được trên từng trang giấy. Sự thật ấy không ai mua được, cũng không ai xóa được.
```

### `SC-54` — Quay lại khung mở · `T210`
- **Đạo diễn giọng:** Sober trầm; mũ Quý lặng supplement.
- **Cấm lặp:** Không lặp hook bằng cảm xúc thừa.
**`T210`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,85 s) -> `voice/T210_narrator_sc54.wav`
```text
[sober] Và đó là cuốn vở mà đêm ấy, trong căn phòng đèn đỏ, Huyền đặt thẳng vào tay tôi. Áo dài ôm eo, son đỏ, ánh mắt khô và thẳng như lúc đầu. Tay cô run, nhưng mắt thì không khóc. Quý đứng bên cạnh, mũ cầm trong tay, không nói được câu nào.
```

### `SC-55` — Lời Huyền gửi lại · `T211–T213`
- **Đạo diễn giọng:** Measured; nhấn rẻ lắm và không ai, lặng cuối.
- **Cấm lặp:** Dứt khoát không khàn lố; câu đau phẳng.
**`T211`** (`HUYỀN` · THOẠI · 1/3 · nghỉ 0,45 s) -> `voice/T211_huyen_sc55.wav`
```text
[measured] Huyền nhìn thẳng vào tôi, giọng khàn mà dứt khoát: "Anh cầm lấy. Đừng thương hại tôi, thương hại thì ai cho cũng được, rẻ lắm."
```
**`T212`** (`HUYỀN` · THOẠI · 2/3 · nghỉ 0,45 s) -> `voice/T212_huyen_sc55.wav`
```text
[measured] "Chỉ xin kể cho đúng: tôi không sinh ra đã thế này. Không ai sinh ra đã thế này cả."
```
**`T213`** (`HUYỀN` · THOẠI · 1/3 · nghỉ 0,85 s) -> `voice/T213_huyen_sc55.wav`
```text
[measured] "Kể cả những chỗ tôi sai. Đừng sửa giúp tôi. Sửa giúp là lại một lần nữa người ta dạy tôi phải ngoan."
```

### `SC-56` — Quý lặng người · `T214–T216`
- **Đạo diễn giọng:** Sober; Quý thấp, Huyền dịu một chút warmly.
- **Cấm lặp:** Cấm hài; nghẹn rồi buông, không khóc.
**`T214`** (`QUÝ` · THOẠI · 2/3 · nghỉ 0,45 s) -> `voice/T214_quy_sc56.wav`
```text
[sober] Quý cúi đầu, giọng nghẹn: "Ngày xưa anh chỉ biết yêu một Nàng Thơ trong thơ của anh. Anh yêu cái bóng của em, không phải em."
```
**`T215`** (`QUÝ` · THOẠI · 2/3 · nghỉ 0,45 s) -> `voice/T215_quy_sc56.wav`
```text
[sober] "Anh chưa một lần hỏi em đang nghĩ gì. Anh làm thơ tám khổ, mà không hỏi nổi một câu."
```
**`T216`** (`HUYỀN` · THOẠI · 1/3 · nghỉ 0,85 s) -> `voice/T216_huyen_sc56.wav`
```text
[warmly] Huyền nhìn Quý, ánh mắt dịu lại một chút: "Hôm nay anh hỏi được rồi đấy. Muộn thôi. Muộn còn hơn không bao giờ, anh Quý ạ."
```

### `SC-57` — Người kể khép vở · `T217`
- **Đạo diễn giọng:** Lặng nặng, câu dài chậm, không nhạc sướt trong giọng.
- **Cấm lặp:** Im lặng 1,5s là diễn xuất.
**`T217`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 1,5 s) -> `voice/T217_narrator_sc57.wav`
```text
[sober] Quý đứng lặng, chẳng buồn nhặt chiếc mũ dưới đất. Tôi ôm cuốn vở bằng cả hai tay, nặng như ôm cả một đời người, rồi hai đứa lẳng lặng bước ra, không ai nói thêm câu nào.
```

### `SC-58` — Đêm mưa phố vắng · `T218`
- **Đạo diễn giọng:** Sober chậm; mưa supplement.
- **Cấm lặp:** Không kết tội bằng hình ảnh.
**`T218`** (`NGƯỜI DẪN` · DẪN · 2/3 · nghỉ 0,85 s) -> `voice/T218_narrator_sc58.wav`
```text
[sober] Cánh cửa gỗ khép lại sau lưng chúng tôi, tiếng then cài khô khốc. Ánh đèn đỏ vẫn hắt ra mặt đường ướt, mưa rơi đều đều. Huyền ở lại bên trong, với cuốn vở đã trao đi, và một cái tên không ai gọi nữa.
```

### `SC-59` — Trang vở cuối · `T219–T220`
- **Đạo diễn giọng:** Measured đọc vở; mực nhòe chỉ hình, giọng rõ.
- **Cấm lặp:** Cùng tông T010 nhưng chậm hơn, thức tỉnh.
**`T219`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T219_narrator_sc59.wav`
```text
Về đến nhà, đèn dầu thắp lên, tôi mở tới dòng chữ cuối cùng Huyền để lại ở bìa sau, chữ viết nghiêng, mực đã nhòe một góc.
```
**`T220`** (`HUYỀN` · ĐỌC VỞ · 1/3 · nghỉ 0,85 s) -> `voice/T220_huyen_sc59.wav`
```text
[measured] "Kể từ đầu. Đừng cắt lấy đoạn giữa rồi kết tội tôi. Ai cũng có một đoạn giữa không muốn ai nhìn, khác nhau ở chỗ có người được giấu, có người bị phơi ra."
```

### `SC-60` — Bình minh Hà Nội · `T221`
- **Đạo diễn giọng:** Sáng mà nặng; nhịp phố đều, câu cuối chùng.
- **Cấm lặp:** Chua nhẹ, không mỉa quá.
**`T221`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,85 s) -> `voice/T221_narrator_sc60.wav`
```text
Ngoài phố trời vừa hửng sáng, sương mỏng trên mặt hồ, xe kéo lại chạy lóc cóc, hàng phở bốc khói, bao người lương thiện lại bắt đầu một ngày sạch sẽ và bận rộn, như thể đêm qua chẳng có chuyện gì. Chỉ có tôi và Quý đi ngược dòng người, tay ôm cuốn vở, lòng nặng trĩu.
```

### `SC-61` — Thẻ đúc kết · `T222–T226`
- **Đạo diễn giọng:** Measured; câu hỏi treo, lặng sau mỗi lựa chọn.
- **Cấm lặp:** Liệt kê ngắt rõ; không trả lời thay khán giả.
**`T222`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T222_narrator_sc61.wav`
```text
[measured] Bốn chặng đời trong cuốn vở khép lại thành một vòng tròn: một đứa trẻ hỏi mà không ai đáp, một cô gái được dạy phải ngoan, mà không ai dạy cách sống.
```
**`T223`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T223_narrator_sc61.wav`
```text
Một người vợ bị chồng đẩy ra tiếp khách, rồi một người đàn bà bị khóa chân bằng cuốn sổ nợ.
```
**`T224`** (`NGƯỜI DẪN` · DẪN · 2/3 · nghỉ 0,45 s) -> `voice/T224_narrator_sc61.wav`
```text
Vậy lỗi ở ai? Ở Huyền, người đã tò mò, đã yêu, đã vụng trộm, đã không chịu ngồi im trong lồng?
```
**`T225`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T225_narrator_sc61.wav`
```text
Ở cha mẹ giấu giếm rồi ép gả? Ở Kim đem vợ làm mồi, Tân mua tình bằng nhẫn, bà chủ giữ người bằng nợ?
```
**`T226`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,85 s) -> `voice/T226_narrator_sc61.wav`
```text
[measured] Hay ở cả một xã hội Âu hóa nửa mùa, miệng hô tự do, tay vẫn giữ nguyên xiềng xích? Câu hỏi ấy, Huyền để lại cho bạn. Đừng vội trả lời, hãy nhớ câu đầu tiên cô nói: đừng kết tội khi chưa đọc hết.
```

### `SC-62` — Hỏi khán giả · `T227–T229`
- **Đạo diễn giọng:** Ấm, rõ; liệt kê khoảnh khắc như mở cửa cho khán giả.
- **Cấm lặp:** Hỏi thật, không giảng đạo; Vũ Trọng Phụng chỉ kể.
**`T227`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T227_narrator_sc62.wav`
```text
Tôi không giảng đạo. Vũ Trọng Phụng cũng không. Ông chỉ kể, rồi để người đọc tự thấy mình trong đó. Tôi chỉ hỏi bạn một câu.
```
**`T228`** (`NGƯỜI DẪN` · DẪN · 2/3 · nghỉ 0,45 s) -> `voice/T228_narrator_sc62.wav`
```text
[measured] Theo bạn, chỉ cần một người trong câu chuyện này làm khác đi, thì đó là ai, và ở khoảnh khắc nào? Mẹ Huyền trả lời câu hỏi năm ấy? Cha cô không ép gả? Kim không kéo ghế? Hay Huyền không bước qua cánh cửa đêm mưa?
```
**`T229`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,85 s) -> `voice/T229_narrator_sc62.wav`
```text
Viết cho tôi ở phần bình luận. Kể cả khi bạn nghĩ lỗi có một phần của Huyền. Chỉ xin đừng kết tội khi chưa đọc hết, như cô đã dặn.
```

### `SC-63` — Tease series · `T230–T231`
- **Đạo diễn giọng:** Warmly nhẹ, ngắn.
- **Cấm lặp:** Bỏ tên kênh theo owner; không bán hàng ồn.
**`T230`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,45 s) -> `voice/T230_narrator_sc63.wav`
```text
[warmly] Hẹn gặp bạn ở tác phẩm văn học Việt tiếp theo.
```
**`T231`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,85 s) -> `voice/T231_narrator_sc63.wav`
```text
[warmly] Nơi những số phận cũ được kể lại cho đúng, không tô hồng, không kết tội vội.
```

### `SC-64` — Credits · `T232`
- **Đạo diễn giọng:** Đều, rõ; lặng cuối đủ dài.
- **Cấm lặp:** Trung tính rõ tên tác giả/mốc năm.
**`T232`** (`NGƯỜI DẪN` · DẪN · 1/3 · nghỉ 0,85 s) -> `voice/T232_narrator_sc64.wav`
```text
Kể lại theo tiểu thuyết Làm Đĩ của nhà văn Vũ Trọng Phụng, đăng dài kỳ năm một chín ba sáu, in sách năm một chín ba chín. Cảm ơn bạn đã đọc hết cùng Huyền.
```

---

## 5. Voice Quality Gate

| Kiểm mục | Phương pháp | Kết quả | Ghi chú |
|---|---|---|---|
| Đồng bộ T-ID 05↔05b | kiểm cơ học parse script/05b | **PASS cơ học** | 64 cảnh, 236/236 T-ID, không trùng, không thiếu |
| Tag cấm | grep sad/excited/curious | **0** | Chỉ dryly/sober/measured/warmly chọn lọc |
| Vùng không đùa | rà cảnh 20,21,42,45,56 | **Sạch hài/tag cười** | Sober/flat/lặng |
| Scratch A/B | 11 take phân tầng §5b (`voice/scratch_rev5/`) | **PASS (2026-12-23)** | Owner duyệt hết; đổi `BÀ CHỦ` sang `Linh - Calm Northern Vietnamese` (`uvbatWHVYbcsrr3H6hIy`) |
| Real-ear | Owner nghe 1× | **PASS Scratch / Pending batch** | Đã nghe 11 take Scratch; chờ gen full batch sau khi tách lời dẫn xen + chốt 3 vai phụ |

### 5a. Danh sách Re-render / Kiểm lại (2026-12-23, Rev 5)
- **T-ID mới:** T135.1, T135.2, T142.1, T180.1.
- **T-ID lời đổi so với 05B cũ (184):** T001, T002, T004, T006, T012, T013, T015, T030, T031, T032, T038, T040, T041, T042, T043, T044, T045, T051, T052, T053, T055, T056, T057, T058, T059, T060, T061, T062, T063, T064, T065, T066, T067, T069, T070, T071, T072, T073, T074, T075, T076, T077, T078, T082, T083, T085, T091, T092, T093, T094, T095, T096, T097, T098, T099, T100, T101, T102, T103, T104, T105, T106, T107, T108, T109, T110, T111, T112, T113, T114, T115, T116, T117, T118, T119, T120, T121, T122, T123, T124, T125, T126, T127, T128, T129, T130, T131, T132, T133, T134, T135, T136, T137, T138, T139, T140, T141, T142, T143, T144, T145, T146, T147, T148, T149, T150, T151, T152, T153, T154, T155, T156, T157, T158, T159, T160, T161, T162, T163, T164, T165, T166, T167, T168, T169, T170, T171, T172, T173, T174, T175, T176, T177, T178, T179, T180, T181, T182, T183, T184, T185, T186, T187, T188, T190, T191, T192, T193, T194, T195, T196, T197, T198, T199, T200, T201, T202, T203, T204, T205, T206, T207, T208, T209, T210, T211, T212, T213, T214, T215, T216, T217, T218, T219, T220, T221, T222, T224, T226, T227, T228, T229, T230, T232.
- **Tổng cần gen/kiểm lại:** 188 câu đổi/mới. Không thừa hưởng PASS cũ.
- **Neighbor stitching kèm theo (23):** T003, T005, T007, T011, T014, T016, T029, T033, T037, T039, T046, T050, T054, T068, T079, T081, T084, T086, T090, T189, T223, T225, T231. Khi gen, mỗi câu đổi/mới kéo câu kề trước/sau trong thứ tự T-ID để Request Stitching cùng vai/cùng cảnh; câu kề khác vai chỉ dùng previous/next_text ngữ cảnh, không gen lại nếu take cũ đạt.
- **Ưu tiên nghe scratch:** T001 hook, T011 phá tường, T055 cột điện, T105 flex, T120 dịch cabin, T135.1/T135.2 nhân quả, T142/T142.1 cao trào, T180.1 bà chủ trả lời mẹ, T184 đêm đầu, T220 echo T010.

### 5b. Scratch A/B phân tầng (≤10 take chính + 1 bổ sung `BÀ CHỦ`, chờ duyệt credit)
*Đã sửa `D1` (`T184` về đúng vai `NGƯỜI DẪN`) và `D2` (phủ đủ 8 vai chính `K2` + 4 họ tag `dryly` / `sober` / `measured` / `warmly`). Tạm tính: `1.395` ký tự cho 10 take (`+76` ký tự nếu duyệt thêm `T177` cho `BÀ CHỦ`).*

| # | Vai | T-ID | Ký tự | Kiểm tra |
|---:|---|---|---:|---|
| 1 | NGƯỜI DẪN | T001 | 178 | hook khô, không bi lụy |
| 2 | NGƯỜI DẪN | T105 | 232 | `[dryly]` flex vợ/xe, hài tỉnh bơ |
| 3 | NGƯỜI DẪN | T184 | 323 | `[sober]` đêm đầu, lặng 1,6s *(đã sửa D1)* |
| 4 | NGƯỜI DẪN | T230 | 55 | `[warmly]` đóng tập |
| 5 | HUYỀN | T142 | 128 | `[measured]` phẳng, lặng 1,2s *(lưu ý có lời dẫn xen ở câu)* |
| 6 | QUÝ | T005 | 39 | thoại thật của Quý |
| 7 | KIM | T111 | 143 | tự mãn khoe vợ *(sạch lời dẫn xen)* |
| 8 | TÂN | T115 | 112 | ngọt trơn tru *(sạch lời dẫn xen)* |
| 9 | LƯU | T067 | 128 | trẻ chân thành, biết nghe *(sạch lời dẫn xen)* |
| 10 | CHA HUYỀN | T035 | 57 | gia trưởng phán quyết *(sạch lời dẫn xen)* |
| 11 | BÀ CHỦ | T177 | 76 | đời tỉnh bơ, sạch lời dẫn xen *(owner đã duyệt 11 take)* |

Tiêu chí đạt: không đọc tag thành tiếng, không khóc/run thừa, câu đau phẳng, hài tỉnh bơ nghe thấy được, lặng đúng, phát âm glossary đúng, vùng miền nhất quán. Lệch một tiêu chí thì sửa họ tag/vai đó trước batch.

> **Cảnh báo thêm trước khi gen batch (`chưa sửa script`):**
> - Nhiều câu `THOẠI` (`T117`, `T123`, `T127`, `T142`, `T153`, `T155`, `T176`, `T180`, `T180.1`, `T190`, `T200`) đang chứa lời dẫn truyện xen trong ngoặc kép — khi test `T142` chỉ đọc phần thoại; trước batch cần tách lời dẫn sang `NGƯỜI DẪN` để giọng nhân vật không tự đọc câu mô tả.

---

## 6. Phân tích cảnh và đạo diễn giọng SC-01..64

### SC-01 Mở khung — gặp lại (T001–T004)
- **Câu hỏi kịch tính:** Ai đứng sau đèn đỏ và vì sao khán giả chưa được phán xét?
- **Muốn/giấu:** Huyền muốn được đọc hết, giấu toàn bộ quá khứ sau cuốn vở; Quý muốn xác nhận, giấu sững sờ.
- **Dịch chuyển nhận thức:** Từ tò mò sang lời hứa chọn lỗi.
- **Điểm chuyển cảm xúc:** T001 câu cấm kết tội.
- **Cấm lặp:** Thoại đã nói nghịch lý; giọng không thêm bi lụy.
- **Giọng supplement/counterpoint/withhold:** Vào thẳng, khô, mắt thẳng trong giọng; lặng trước T003 để mũ rơi làm việc.

### SC-02 Thẻ câu hỏi (T005–T009)
- **Câu hỏi kịch tính:** Thủ phạm là một người hay cả hệ thống?
- **Muốn/giấu:** Quý muốn một đáp án gọn; Huyền muốn kể từ đầu, giấu đau sau sắc lạnh.
- **Dịch chuyển nhận thức:** Câu hỏi đơn lẻ vỡ thành câu hỏi xã hội.
- **Điểm chuyển cảm xúc:** T008 vở đặt xuống.
- **Cấm lặp:** Không diễn mệt bằng thở dài; tên tác phẩm đọc như dữ kiện.
- **Giọng supplement/counterpoint/withhold:** Đối đáp ngắn, người dẫn hạ nhịp ở T009.

### SC-03 Nàng Thơ trường học (T010–T016)
- **Câu hỏi kịch tính:** Cô gái ngoan ấy từng được nhìn thế nào?
- **Muốn/giấu:** Quý muốn được thấy; Huyền chưa biết mình bị biến thành Nàng Thơ.
- **Dịch chuyển nhận thức:** Khán giả hiểu hình bóng thay người thật.
- **Điểm chuyển cảm xúc:** T011 phá tường thứ tư.
- **Cấm lặp:** Hài ở người dẫn, không cười vào Huyền học trò.
- **Giọng supplement/counterpoint/withhold:** Ấm, trêu Quý tỉnh bơ; T011 close-mic khô, T012 hứa bà chủ trả lời thay mẹ.

### SC-04 Nhà ông phán (T017–T020)
- **Câu hỏi kịch tính:** Nhà lễ giáo vận hành bằng hai mặt nào?
- **Muốn/giấu:** Cha muốn uy, giấu thiên vị; mẹ muốn yên nhà, giấu cam chịu.
- **Dịch chuyển nhận thức:** Bề ngoài Âu hóa, bên trong phong kiến.
- **Điểm chuyển cảm xúc:** T020 Âu hóa nửa mùa.
- **Cấm lặp:** Không giảng thuật ngữ; để chi tiết tự tố.
- **Giọng supplement/counterpoint/withhold:** Deadpan nhẹ, nhấn vật chứng hơn tính từ.

### SC-05 Câu hỏi bị gạt (T021–T027)
- **Câu hỏi kịch tính:** Câu hỏi thật thà bị dập ra sao?
- **Muốn/giấu:** Huyền muốn biết; mẹ muốn bảo vệ con bằng im lặng, giấu sợ.
- **Dịch chuyển nhận thức:** Im lặng thành bài học đầu đời.
- **Điểm chuyển cảm xúc:** Kim khâu khựng trước lời gạt.
- **Cấm lặp:** Không diễn mẹ ác; sợ nằm trong tay, không trong quát.
- **Giọng supplement/counterpoint/withhold:** Huyền trong trẻo; mẹ nén, câu gạt cụt và lạnh.

### SC-06 Bạn bè bàn tán (T028–T030)
- **Câu hỏi kịch tính:** Không ai dạy thì trẻ học từ đâu?
- **Muốn/giấu:** Bạn bè muốn tỏ ra biết, giấu dốt; Huyền muốn sự thật.
- **Dịch chuyển nhận thức:** Tin đồn thay giáo dục.
- **Điểm chuyển cảm xúc:** T030 không đứa nào biết thật.
- **Cấm lặp:** Hài không biến tò mò thành gợi dục.
- **Giọng supplement/counterpoint/withhold:** Nhanh, rì rầm; punchline phẳng, không cười hộ khán giả.

### SC-07 Cấm đoán càng tò mò (T031–T033)
- **Câu hỏi kịch tính:** Cấm đoán nuôi tò mò thế nào?
- **Muốn/giấu:** Huyền muốn hiểu, giấu câu hỏi; người lớn giấu bằng then cửa.
- **Dịch chuyển nhận thức:** Im lặng cố ý thành ám ảnh.
- **Điểm chuyển cảm xúc:** Tiếng cười tắt, then cài.
- **Cấm lặp:** Tuyệt đối không gợi dục học trò, không thì thầm tình dục.
- **Giọng supplement/counterpoint/withhold:** Chậm, sober; khoảng lặng sau then cửa là diễn xuất.

### SC-08 Hai mặt trong nhà (T034–T039)
- **Câu hỏi kịch tính:** Lễ giáo áp lên ai, ai được miễn?
- **Muốn/giấu:** Cha muốn uy, giấu thiên vị; Huyền muốn công bằng, giấu sợ.
- **Dịch chuyển nhận thức:** Câu hỏi đúng bị dập bằng hai chữ.
- **Điểm chuyển cảm xúc:** T037 Ăn đi.
- **Cấm lặp:** Thoại đã nói lễ/nhường; cha không giảng đạo.
- **Giọng supplement/counterpoint/withhold:** Cha phẳng như phán quyết; lặng cho đũa chùng.

### SC-09 Lễ giáo và tân thời va nhau (T040–T042)
- **Câu hỏi kịch tính:** Tân thời cho tự do hay chỉ cho hình thức?
- **Muốn/giấu:** Huyền muốn đẹp và được nhìn; lễ giáo muốn giữ cô trong khuôn.
- **Dịch chuyển nhận thức:** Đẹp công khai nhưng không có bản đồ sống.
- **Điểm chuyển cảm xúc:** T042 giày cao gót/không bản đồ.
- **Cấm lặp:** Không đọc như quảng cáo thời trang.
- **Giọng supplement/counterpoint/withhold:** Nhịp phố dồn rồi chùng ở câu cuối.

### SC-10 Chặng 2 — Ra đời (T043–T044)
- **Câu hỏi kịch tính:** Ai nghe cô nói hết câu đầu tiên?
- **Muốn/giấu:** Huyền muốn là người, giấu đói được lắng nghe.
- **Dịch chuyển nhận thức:** Một người chịu nghe đủ phá hai mươi năm im lặng.
- **Điểm chuyển cảm xúc:** T044 người chịu nghe.
- **Cấm lặp:** Không spoil Lưu; hook giữ bằng nhân quả.
- **Giọng supplement/counterpoint/withhold:** Measured, thẻ chương rõ; hài ra đảo khô, không phá vùng nghiêm.

### SC-11 Bạn gái tân thời (T045–T052)
- **Câu hỏi kịch tính:** Sống cho mình bắt đầu bằng lựa chọn nào?
- **Muốn/giấu:** Bạn gái muốn kéo Huyền ra phố; Huyền muốn mà sợ mẹ.
- **Dịch chuyển nhận thức:** Guốc mộc bị để lại ngoài tiệm.
- **Điểm chuyển cảm xúc:** T052 chọn sống cho mình.
- **Cấm lặp:** Không diễn Huyền hư; đây là tự chủ đầu tiên.
- **Giọng supplement/counterpoint/withhold:** Bạn gái lanh; Huyền rụt rè thật, người dẫn supplement nội tâm.

### SC-12 Đổi áo, đổi đời (T053–T056)
- **Câu hỏi kịch tính:** Đổi áo có đổi được đời?
- **Muốn/giấu:** Huyền muốn thấy mình đẹp; Quý muốn được thấy mà đứng sai chỗ.
- **Dịch chuyển nhận thức:** Cô bước ra phố, Quý vẫn sau cột điện.
- **Điểm chuyển cảm xúc:** T055 cột điện; T056 ngẩng đầu đúng lúc.
- **Cấm lặp:** Hài Quý không cười vào Huyền.
- **Giọng supplement/counterpoint/withhold:** Sáng, vui; punchline cột điện tỉnh bơ, câu chốt Lưu chậm lại.

### SC-13 Lưu xuất hiện (T057–T061)
- **Câu hỏi kịch tính:** Vì sao Lưu khác mọi đàn ông trong nhà?
- **Muốn/giấu:** Lưu muốn nghe, giấu nghèo; Huyền muốn được im mà không bị lấp.
- **Dịch chuyển nhận thức:** Im lặng lần đầu được tôn trọng.
- **Điểm chuyển cảm xúc:** T061 im lặng không bị lấp.
- **Cấm lặp:** Không sến; sách sờn gáy là vật chứng, không cần nhấn lãng mạn.
- **Giọng supplement/counterpoint/withhold:** Ấm, đều; trà nhạt/chát đọc như đời thường.

### SC-14 Gần gũi (T062–T068)
- **Câu hỏi kịch tính:** Tình yêu có gì ngoài nhà và xe?
- **Muốn/giấu:** Huyền muốn trốn và được chọn; Lưu muốn đi mà giấu tự ti nghèo.
- **Dịch chuyển nhận thức:** Câu hỏi vật chất thua câu hỏi thương nhau.
- **Điểm chuyển cảm xúc:** T068 hơn ô tô.
- **Cấm lặp:** Người dẫn nghị luận đời nay không lấn thoại hai người.
- **Giọng supplement/counterpoint/withhold:** Ngập ngừng thật; câu chốt Huyền nhẹ, không tuyên ngôn.

### SC-15 Đêm không ngủ (T069–T070)
- **Câu hỏi kịch tính:** Ngưỡng cửa nào bị bước qua?
- **Muốn/giấu:** Cả hai muốn gần, giấu sợ lễ giáo.
- **Dịch chuyển nhận thức:** Bóng nhập một, vở bỏ trống.
- **Điểm chuyển cảm xúc:** T070 chỗ ấy bỏ trống.
- **Cấm lặp:** Không gợi dục trực diện, không thở gấp minh họa.
- **Giọng supplement/counterpoint/withhold:** Rất chậm, tiết chế; mưa và lặng supplement, câu cuối phẳng.

### SC-16 Vượt ranh giới (T071–T073)
- **Câu hỏi kịch tính:** Sáng hôm sau cô là ai?
- **Muốn/giấu:** Huyền muốn bước tiếp cùng Lưu, giấu hoảng.
- **Dịch chuyển nhận thức:** Nửa trang trắng thành trung thực nhất.
- **Điểm chuyển cảm xúc:** T073 thư bước tiếp.
- **Cấm lặp:** Không đọc như thắng lợi hay sa ngã.
- **Giọng supplement/counterpoint/withhold:** Điềm tĩnh; nắng trong giọng chỉ ấm nhẹ.

### SC-17 Giấu giếm (T074–T076)
- **Câu hỏi kịch tính:** Yêu lén dạy nói dối thế nào?
- **Muốn/giấu:** Huyền muốn giữ tình yêu, giấu mẹ; mẹ muốn kiểm soát.
- **Dịch chuyển nhận thức:** Thư kẹp sách thành đời sống hai mặt.
- **Điểm chuyển cảm xúc:** Người dẫn so yêu lén học đường.
- **Cấm lặp:** Hài người dẫn dừng trước hậu quả hỏng đời.
- **Giọng supplement/counterpoint/withhold:** Căng câu ngắn; đoạn bạn bè tỉnh bơ rồi hạ giọng ở câu cuối.

### SC-18 Bàn trốn (T077–T082)
- **Câu hỏi kịch tính:** Kế hoạch trốn mong manh ở đâu?
- **Muốn/giấu:** Hai người muốn hai vé tàu và đời giản dị, giấu sợ bị phát hiện.
- **Dịch chuyển nhận thức:** Hy vọng cụ thể làm mất mát đau hơn.
- **Điểm chuyển cảm xúc:** Thứ Bảy/thứ Năm.
- **Cấm lặp:** Hài ăn ít không biến nghèo thành trò cười.
- **Giọng supplement/counterpoint/withhold:** Hạ giọng bàn việc; hy vọng ngây thơ trong nhịp, không nhạc sướt.

### SC-19 Tin định hôn (T083–T092)
- **Câu hỏi kịch tính:** Cha bán con bằng xi-vi nào?
- **Muốn/giấu:** Cha muốn giàu sang, giấu coi con là món hàng; Huyền muốn từ chối.
- **Dịch chuyển nhận thức:** Kế hoạch thứ Bảy vỡ tối thứ Năm.
- **Điểm chuyển cảm xúc:** T092 việc đã định.
- **Cấm lặp:** Trào phúng nhắm cha/Kim, không nhắm Huyền.
- **Giọng supplement/counterpoint/withhold:** Cha gắt có kiểm soát; người dẫn dryly ở xi-vi, mẹ im lặng supplement.

### SC-20 Lưu tuyệt vọng (T093–T096)
- **Câu hỏi kịch tính:** Tuyệt vọng bị khép cửa ra sao? [NO-HUMOR]
- **Muốn/giấu:** Lưu muốn giữ Huyền, giấu tuyệt vọng; thư đến muộn một đêm.
- **Dịch chuyển nhận thức:** Không lãng mạn hóa ra đi.
- **Điểm chuyển cảm xúc:** T096 xin đừng lãng mạn hóa.
- **Cấm lặp:** Cấm hài, cấm khóc/run, cấm chi tiết phương thức.
- **Giọng supplement/counterpoint/withhold:** Sober, phẳng, chậm; lặng dài sau T096.

### SC-21 Tang tóc lặng (T097–T100)
- **Câu hỏi kịch tính:** Đám cưới bắt đầu bằng tang tóc nào? [NO-HUMOR]
- **Muốn/giấu:** Huyền muốn khóc cho Lưu, phải nín cho họ hàng; mẹ muốn yên chuyện.
- **Dịch chuyển nhận thức:** Nước mắt khô thành búp bê nghe lời.
- **Điểm chuyển cảm xúc:** Đo áo không đo nỗi đau.
- **Cấm lặp:** Cấm hài, cấm sướt mướt.
- **Giọng supplement/counterpoint/withhold:** Lạnh, đều; kéo cắt vải supplement, giọng không run.

### SC-22 Chặng 3 — Lấy chồng (T101–T102)
- **Câu hỏi kịch tính:** Đám cưới này ai mua, ai bị bán?
- **Muốn/giấu:** Khách muốn khen giàu; Huyền giấu trống rỗng sau rèm.
- **Dịch chuyển nhận thức:** Hook người mua/món hàng.
- **Điểm chuyển cảm xúc:** T102 người mua.
- **Cấm lặp:** Không đọc thẻ như tuyên bố rỗng.
- **Giọng supplement/counterpoint/withhold:** Pháo/trống trong nhịp câu dài; câu hook measured, lặng cuối cảnh.

### SC-23 Đám cưới nhà giàu (T103–T106)
- **Câu hỏi kịch tính:** Flex vợ khác flex xe ở đâu?
- **Muốn/giấu:** Kim muốn khoe chọn hàng giỏi; Huyền muốn biến mất giữa tiệc.
- **Dịch chuyển nhận thức:** Khách khen đẹp thành khen tài chọn hàng.
- **Điểm chuyển cảm xúc:** T105 flex vợ như flex xe.
- **Cấm lặp:** Hài tỉnh bơ nhắm Kim, không cười cô dâu.
- **Giọng supplement/counterpoint/withhold:** Khách rộn, Kim tự mãn; T105 dryly, T106 hạ xuống trống rỗng.

### SC-24 Ở riêng như bà hoàng (T107–T110)
- **Câu hỏi kịch tính:** Tự do do chồng ban là tự do gì?
- **Muốn/giấu:** Kim muốn vợ làm phu nhân trang trí; Huyền muốn việc thật để sống.
- **Dịch chuyển nhận thức:** Tham tá được giải nghĩa bằng đời nay.
- **Điểm chuyển cảm xúc:** T110 món đồ trang trí đắt nhất.
- **Cấm lặp:** Giải thích tham tá không giảng bài.
- **Giọng supplement/counterpoint/withhold:** Kim khoe đều; người dẫn mỉa nhẹ, không chua quá.

### SC-25 Kim sùng Âu hóa (T111–T113)
- **Câu hỏi kịch tính:** Được khen đẹp mà bị đấu giá thế nào?
- **Muốn/giấu:** Kim muốn chứng minh vợ không thua bà Tây; Huyền giấu lạnh tay.
- **Dịch chuyển nhận thức:** Cả phòng nhìn, không ai hỏi Huyền ok không.
- **Điểm chuyển cảm xúc:** T112 nói vậy thì cứ ok đi.
- **Cấm lặp:** Gợi cảm ở ánh mắt khách, giọng Huyền không mời gọi.
- **Giọng supplement/counterpoint/withhold:** Kim khoe; người dẫn dryly, câu ok phẳng để khán giả tự cười.

### SC-26 Tân xuất hiện (T114–T116)
- **Câu hỏi kịch tính:** Tân nhìn Huyền như người hay mối lời lỗ?
- **Muốn/giấu:** Kim muốn nịnh thần tài; Tân muốn chiếm hữu, giấu tính toán; Huyền sợ mà lạ lẫm được khao khát.
- **Dịch chuyển nhận thức:** Ghế kéo, rượu rót trước khi Tân ngồi.
- **Điểm chuyển cảm xúc:** T114 cổ điển tôn trọng.
- **Cấm lặp:** Hài nhắm Kim nịnh, không biến ánh mắt Tân thành lãng mạn sạch.
- **Giọng supplement/counterpoint/withhold:** Tân ngọt chậm; người dẫn dryly ở nịnh, rồi nghiêm ở cảm nhận Huyền.

### SC-27 Chồng đưa vợ ra giao thiệp (T117–T121)
- **Câu hỏi kịch tính:** Chồng giao nhiệm vụ hệ thống gì cho vợ?
- **Muốn/giấu:** Kim muốn mối làm ăn, giấu coi vợ là công cụ; Huyền hiểu hết, hỏi để nghe nói thẳng.
- **Dịch chuyển nhận thức:** Ghế rít, tà áo chạm vét trắng, Kim thành người kéo ghế.
- **Điểm chuyển cảm xúc:** T120 dịch cabin/nhiệm vụ hệ thống; T121 người kéo ghế.
- **Cấm lặp:** Không lặp nhiệm vụ bằng giọng giảng; hài dịch cabin khô.
- **Giọng supplement/counterpoint/withhold:** Kim tỉnh bơ tính toán; Huyền sắc lạnh; T120 dryly, T121 hạ nhịp.

### SC-28 Vụng trộm bắt đầu (T122–T128)
- **Câu hỏi kịch tính:** Red flag mà lòng vẫn mềm vì sao?
- **Muốn/giấu:** Tân muốn chinh phục bằng lời quen; Huyền muốn được hỏi buồn chuyện gì.
- **Dịch chuyển nhận thức:** Rèm ren khép, về muộn và mỉm cười nhiều hơn.
- **Điểm chuyển cảm xúc:** T128 sau tấm rèm.
- **Cấm lặp:** Không tả vụng trộm trực diện; kết mở bằng vật chứng tách cà phê.
- **Giọng supplement/counterpoint/withhold:** Tân trơn tru; Huyền nửa tin, câu đầu tiên trong tuần sắc mà mềm.

### SC-29 Kim khen vợ tân thời (T129–T131)
- **Câu hỏi kịch tính:** Giao thiệp rộng rộng tới đâu?
- **Muốn/giấu:** Kim muốn flex vợ tân thời; mấy bà vợ biết tin đồn.
- **Dịch chuyển nhận thức:** Lịch hẹn kín hơn lịch tiếp khách chồng.
- **Điểm chuyển cảm xúc:** T130 rộng thật.
- **Cấm lặp:** Deadpan, không giải thích punchline.
- **Giọng supplement/counterpoint/withhold:** T129 tự hào; T130 dryly phẳng, T131 tin đồn nhanh hơn ô tô.

### SC-30 Say men tự do (T132–T134)
- **Câu hỏi kịch tính:** Say tự do hay tự lừa mình?
- **Muốn/giấu:** Huyền muốn rực rỡ được khao khát, giấu hỏi trả thù hay tự lừa.
- **Dịch chuyển nhận thức:** Vòng ngọc tháo, câu hỏi gạch rách giấy, ô tô phanh gấp.
- **Điểm chuyển cảm xúc:** T134 chuyện vỡ lở.
- **Cấm lặp:** Không đùa trên tự vấn; hài dừng ở flex cảnh trước.
- **Giọng supplement/counterpoint/withhold:** Nhịp say sáng rồi hụt; T133 nhỏ, T134 gấp mà rõ.

### SC-31 Dấu hiệu bị phát hiện (T135–T138)
- **Câu hỏi kịch tính:** Tai tiếng rỉ ra từng giọt thế nào?
- **Muốn/giấu:** Kim muốn bắt tận tay, giấu ghen/sĩ diện; gia nhân sợ.
- **Dịch chuyển nhận thức:** Thư lạ trình ông trước, mặt đỏ rồi tái.
- **Điểm chuyển cảm xúc:** T135.2 giọt nước tràn ly; T138 giày nện gạch.
- **Cấm lặp:** Không nhảy cóc tai tiếng; T135.1/T135.2 là nhân quả, đọc như tích tụ.
- **Giọng supplement/counterpoint/withhold:** Căng dần; người hầu run nhẹ, Kim cụt, lặng trước đọc lại thư.

### SC-32 Kim bắt gặp (T139–T144)
- **Câu hỏi kịch tính:** Ai bảo cô ngồi cạnh ông ta?
- **Muốn/giấu:** Kim muốn giữ mặt, giấu mình đẩy vợ ra; Huyền muốn nói sự thật.
- **Dịch chuyển nhận thức:** Phụ nữ cảm xúc bị bảo đứng dưới mưa không được ướt.
- **Điểm chuyển cảm xúc:** T142 quên hỏi vợ có phải người không; T142.1 bình luận đời.
- **Cấm lặp:** Câu đau phẳng; bình luận người dẫn không công kích đàn ông, nói đời.
- **Giọng supplement/counterpoint/withhold:** Kim quát có kiểm soát; Huyền lạnh; T142 measured lặng 1,2s, T142.1 như đàn ông từng trải nói với anh em.

### SC-33 Giáng xuống con sen (T145–T146)
- **Câu hỏi kịch tính:** Món đồ hỏng bị cất xuống bếp ra sao?
- **Muốn/giấu:** Kim muốn trừng phạt mà sợ đàm tiếu; Huyền không còn đường về mẹ.
- **Dịch chuyển nhận thức:** Nhạc khiêu vũ vọng xuống xó bếp.
- **Điểm chuyển cảm xúc:** T146 ly vỡ không ai nhặt.
- **Cấm lặp:** Không đùa trên nỗi đau, không khóc.
- **Giọng supplement/counterpoint/withhold:** Sober, tương phản phòng khách/bếp bằng nhịp chậm.

### SC-34 Nhẫn nhục chờ tha thứ (T147–T149)
- **Câu hỏi kịch tính:** Chờ tha thứ chờ điều không thể nào?
- **Muốn/giấu:** Huyền muốn chồng nguôi, giấu hy vọng; người hầu muốn thương mà sợ mất việc.
- **Dịch chuyển nhận thức:** Kim giận mất mặt, không giận mất vợ.
- **Điểm chuyển cảm xúc:** T149 mất mặt thì không tha thứ được.
- **Cấm lặp:** Không lặp cảnh 33; cảnh này là nhận thức, không chỉ khổ.
- **Giọng supplement/counterpoint/withhold:** Đều dài ngày; canh nóng nhỏ, câu kết phẳng như tự hiểu.

### SC-35 Tìm Tân cầu cứu (T150–T152)
- **Câu hỏi kịch tính:** Bám víu vào lời hứa nào?
- **Muốn/giấu:** Huyền muốn Tân đưa đi; Tân chưa lộ mặt thật.
- **Dịch chuyển nhận thức:** Áo nâu mùi khói gõ cửa vét trắng.
- **Điểm chuyển cảm xúc:** T152 ở cạnh anh em mới đúng là em.
- **Cấm lặp:** Không diễn run quá; bám víu nằm ở lặp lời hứa.
- **Giọng supplement/counterpoint/withhold:** Run nhẹ, rõ chữ; câu nhắc lời hứa chậm.

### SC-36 Tân thoái thác (T153–T156)
- **Câu hỏi kịch tính:** Danh dự của Tân đi đâu lúc thề?
- **Muốn/giấu:** Tân muốn thoát, giấu dăm bảy cô; Huyền muốn hắn chịu trách nhiệm.
- **Dịch chuyển nhận thức:** Ngọt thành lạnh, vui là chính.
- **Điểm chuyển cảm xúc:** T154 danh dự đi đâu; T155 dăm bảy cô.
- **Cấm lặp:** Không quát; sắc lạnh hơn khóc.
- **Giọng supplement/counterpoint/withhold:** Tân lạnh dần tỉnh bơ; Huyền sững rồi sắc.

### SC-37 Hai nhẫn kim cương (T157–T158)
- **Câu hỏi kịch tính:** Hai nhẫn kim cương định giá tình yêu thế nào?
- **Muốn/giấu:** Tân muốn thanh toán; Huyền muốn giữ phẩm giá.
- **Dịch chuyển nhận thức:** Nhẫn đẩy ngược, tay không run nữa.
- **Điểm chuyển cảm xúc:** T158 đẩy nhẫn.
- **Cấm lặp:** Im lặng trước hành động; không nhạc sướt.
- **Giọng supplement/counterpoint/withhold:** Lặng, trầm; kim cương lóe đọc lạnh.

### SC-38 Từ chối và bỏ về (T159–T161)
- **Câu hỏi kịch tính:** Không nhận bố thí thì đi đâu?
- **Muốn/giấu:** Huyền muốn kiêu hãnh; mưa đêm và mấy hào nói sự thật.
- **Dịch chuyển nhận thức:** Trả lại nhà nhốt mình dưới bếp.
- **Điểm chuyển cảm xúc:** T161 ai cũng bận đi Pháp/red flag.
- **Cấm lặp:** Trào phúng người dẫn sau kiêu hãnh, không cười Huyền.
- **Giọng supplement/counterpoint/withhold:** Huyền rõ chữ; người dẫn hạ giọng rồi dryly ở câu đời.

### SC-39 Xó bếp dài ngày (T162–T163)
- **Câu hỏi kịch tính:** Khép cánh cửa này bằng cách nào?
- **Muốn/giấu:** Huyền muốn tự tay kết thúc, không níu Tân; gương vẫn đẹp chỉ buồn hơn.
- **Dịch chuyển nhận thức:** Lời hứa quên một đêm, người nghe mang cả đời.
- **Điểm chuyển cảm xúc:** T163 tự tay khép cửa.
- **Cấm lặp:** Huyền không xấu đi; mệt nằm ở mắt sâu, không hốc hác diễn.
- **Giọng supplement/counterpoint/withhold:** Chậm rồi bật quyết tâm; câu gương văn học, không nông.

### SC-40 Bán nữ trang (T164–T166)
- **Câu hỏi kịch tính:** Hồi môn cuối cùng đổi lấy gì?
- **Muốn/giấu:** Huyền muốn đi Sài Gòn, giấu đau khi bán vòng/kiềng.
- **Dịch chuyển nhận thức:** Xấp tiền vừa đủ vé tàu.
- **Điểm chuyển cảm xúc:** T165 bán cả.
- **Cấm lặp:** Không bi lụy cân vàng; quyết liệt thực tế.
- **Giọng supplement/counterpoint/withhold:** Tiếng cân supplement; Huyền cụt, đếm tiền hai lần nhịp rõ.

### SC-41 Đường tìm người (T167–T170)
- **Câu hỏi kịch tính:** Ngàn dặm gần, tấm rèm thành tường thế nào?
- **Muốn/giấu:** Huyền muốn gặp mặt lần nữa; Tân giấu sau rèm gác hai.
- **Dịch chuyển nhận thức:** Người hầu nói đi vắng, tay kéo rèm.
- **Điểm chuyển cảm xúc:** T170 rèm thành bức tường.
- **Cấm lặp:** Không công kích đàn ông; nói đời về lòng nguội.
- **Giọng supplement/counterpoint/withhold:** Hành trình cạn dần; câu cuối measured, lặng sau rèm.

### SC-42 Chặng 4 — Trụy lạc (T171–T172)
- **Câu hỏi kịch tính:** Không còn chỗ trú chân thì phố đêm nuốt người ra sao? [NO-HUMOR]
- **Muốn/giấu:** Huyền muốn sống sót, giấu lạc lõng; bà chủ tính toán.
- **Dịch chuyển nhận thức:** Mấy ngày lang thang sau nhà Tân, tiền cạn.
- **Điểm chuyển cảm xúc:** T171 bông hoa rơi vũng nước.
- **Cấm lặp:** Cấm hài; không dùng hook tên bị xóa nhảy cóc.
- **Giọng supplement/counterpoint/withhold:** Sober, nặng ngắt rõ; xe kéo xa dần supplement.

### SC-43 Không còn đường lui (T173–T178)
- **Câu hỏi kịch tính:** Món nợ khóa cửa không cần dọa nạt thế nào?
- **Muốn/giấu:** Bà chủ muốn giữ người đẹp sa cơ; Huyền muốn ăn và trú, giấu sợ.
- **Dịch chuyển nhận thức:** Cơm nóng ba hôm thành sổ nợ từng hào.
- **Điểm chuyển cảm xúc:** T178 cá tự cắn câu.
- **Cấm lặp:** Bà chủ ngọt mà đanh, không diễn ác lố.
- **Giọng supplement/counterpoint/withhold:** Giọng bà chủ ngọt đầu, đanh sau; áo mới/phấn son lặng, không chọn đi ở giả.

### SC-44 Vào làng chơi (T179–T183)
- **Câu hỏi kịch tính:** Ai ra giá cho đàn bà?
- **Muốn/giấu:** Huyền muốn giữ tên thật; bà chủ muốn ghi sổ và trả lời thay mẹ.
- **Dịch chuyển nhận thức:** Cha/chồng/người tình/bà chủ đều ra giá, ở đây ghi rõ sổ.
- **Điểm chuyển cảm xúc:** T180.1 mẹ không dám trả lời; T181 đừng ghi tên thật.
- **Cấm lặp:** Câu bà chủ đúng một nửa phải rõ: ngoài kia giả vờ tình thương/lễ giáo.
- **Giọng supplement/counterpoint/withhold:** Huyền cười đắng tỉnh táo; bà chủ tỉnh bơ đời; T183 measured.

### SC-45 Đêm đầu tiên (T184)
- **Câu hỏi kịch tính:** Đêm đầu tiên không soi gương nghĩa là gì? [NO-HUMOR]
- **Muốn/giấu:** Huyền muốn giữ một dòng thật trong vở, giấu không dám nhìn mình.
- **Dịch chuyển nhận thức:** Áo dài ôm eo/son đỏ đối lập mắt không dám thẳng.
- **Điểm chuyển cảm xúc:** T184 hôm nay tôi không soi gương.
- **Cấm lặp:** Cấm hài, cấm gợi dục trực diện; gợi cảm chỉ trang phục/ánh mắt.
- **Giọng supplement/counterpoint/withhold:** Sober rất chậm, lặng 1,6s; câu vở phẳng.

### SC-46 Khách đủ hạng (T185–T189)
- **Câu hỏi kịch tính:** Khách đạo đức giả tiện ở đâu?
- **Muốn/giấu:** Khách muốn vừa giảng luân lý vừa ở tới hai giờ sáng; Huyền bị nhìn như hàng đẹp.
- **Dịch chuyển nhận thức:** Ai cũng giả vờ không nhận ra ai.
- **Điểm chuyển cảm xúc:** T186 nỗi nhục phong hóa/T187 thêm trà.
- **Cấm lặp:** Châm biếm khách, không châm biếm Huyền.
- **Giọng supplement/counterpoint/withhold:** Nhịp dồn; khách đạo mạo rồi hạ giọng, người dẫn dryly.

### SC-47 Sành sỏi dần (T190–T192)
- **Câu hỏi kịch tính:** Cười giả thành nghề thế nào?
- **Muốn/giấu:** Bà chủ muốn mắt cũng cười để bán cái nhìn; Huyền học sành sỏi, giấu mệt.
- **Dịch chuyển nhận thức:** Nợ sang tay về Hà Nội, chỉ khác cái tên.
- **Điểm chuyển cảm xúc:** T191 cười thế này được chưa.
- **Cấm lặp:** Không diễn mời gọi; mệt đều là chính.
- **Giọng supplement/counterpoint/withhold:** Bà chủ đanh; Huyền cười trong giọng mà rỗng, cầu nối rõ địa lý.

### SC-48 Tiền và tủi nhục (T193–T194)
- **Câu hỏi kịch tính:** Ba đồng còn lại nói vòng xoáy nào?
- **Muốn/giấu:** Huyền muốn trả hết nợ; bà chủ biên món mới.
- **Dịch chuyển nhận thức:** Nợ vơi một đồng, sổ thêm món mới.
- **Điểm chuyển cảm xúc:** T194 vòng xoáy không điểm dừng.
- **Cấm lặp:** Không chua quá; đều và mệt.
- **Giọng supplement/counterpoint/withhold:** Đếm tiền nhịp khô; áo trễ vai/phấn son chỉ hình, giọng không gợi.

### SC-49 Mệt mỏi (T195–T197)
- **Câu hỏi kịch tính:** Mệt mỏi bào mòn nụ cười thế nào?
- **Muốn/giấu:** Huyền muốn nghỉ; bà chủ muốn nợ vẫn tính.
- **Dịch chuyển nhận thức:** Không bệnh, chỉ thức hai giờ sáng và trang điểm lại.
- **Điểm chuyển cảm xúc:** T196 còn cười được bao lâu.
- **Cấm lặp:** Bỏ bệnh; không diễn ốm, Huyền vẫn đẹp xanh xao.
- **Giọng supplement/counterpoint/withhold:** Nhỏ, thương; câu gương thì thầm, bà chủ phẳng.

### SC-50 Bạn cũ xa lánh (T198–T201)
- **Câu hỏi kịch tính:** Bạn cũ sợ lây bóng tối ra sao?
- **Muốn/giấu:** Bạn gái muốn giữ tiếng; Huyền muốn được nhận ra mà phải nhận nhầm.
- **Dịch chuyển nhận thức:** Áo gấm/vòng ngọc rảo bước, Huyền ôm túi đứng lại.
- **Điểm chuyển cảm xúc:** T200 Vâng chị nhầm.
- **Cấm lặp:** Câu đau phẳng nhất; không khóc.
- **Giọng supplement/counterpoint/withhold:** Bạn gái vội; Huyền mỉm cười buồn đẹp, người dẫn đời chậm.

### SC-51 Nhớ Nàng Thơ (T202–T203)
- **Câu hỏi kịch tính:** Áo dài trắng còn vừa với ai?
- **Muốn/giấu:** Huyền muốn giữ Nàng Thơ; thực tại không mặc vừa nữa.
- **Dịch chuyển nhận thức:** Quý cột điện và Lưu sách sờn gáy cùng trở lại.
- **Điểm chuyển cảm xúc:** T203 mặc không vừa, vứt không nỡ.
- **Cấm lặp:** Đau tự cười, không sướt.
- **Giọng supplement/counterpoint/withhold:** Áp áo vào ngực supplement; câu cuối nhẹ như tự trêu.

### SC-52 Cuốn vở bắt đầu (T204–T205)
- **Câu hỏi kịch tính:** Viết tên thật lần này thôi vì sao?
- **Muốn/giấu:** Huyền muốn kể đúng thứ tự, giấu run tay.
- **Dịch chuyển nhận thức:** Đèn dầu/mưa, trang trắng đầu vở.
- **Điểm chuyển cảm xúc:** T205 tôi tên là Huyền.
- **Cấm lặp:** Không đọc như tuyên ngôn lớn; ý chí sáng lên nhỏ.
- **Giọng supplement/counterpoint/withhold:** Chậm; T205 measured, chữ rõ không run.

### SC-53 Viết để cảnh tỉnh (T206–T209)
- **Câu hỏi kịch tính:** Viết để ai thức tỉnh?
- **Muốn/giấu:** Huyền muốn cô gái hỏi, cha mẹ nghe hết một câu.
- **Dịch chuyển nhận thức:** Mười bảy đêm, tiền dầu ghi sổ, sự thật không ai xóa.
- **Điểm chuyển cảm xúc:** T206 im lặng tự chôn mình; T207 một câu cứu đời.
- **Cấm lặp:** Đọc vở miệng không nhép; sắc lạnh thức tỉnh, không giảng đạo.
- **Giọng supplement/counterpoint/withhold:** Giọng đọc vở gần, rõ; người dẫn supplement nợ dầu.

### SC-54 Quay lại khung mở (T210)
- **Câu hỏi kịch tính:** Vở trao tay khép vòng mở thế nào?
- **Muốn/giấu:** Huyền muốn kể đúng; Quý không nói được.
- **Dịch chuyển nhận thức:** Áo dài/son đỏ/mắt khô như cảnh 1.
- **Điểm chuyển cảm xúc:** T210 tay run mắt không khóc.
- **Cấm lặp:** Không lặp hook bằng cảm xúc thừa.
- **Giọng supplement/counterpoint/withhold:** Sober trầm; mũ Quý lặng supplement.

### SC-55 Lời Huyền gửi lại (T211–T213)
- **Câu hỏi kịch tính:** Đừng thương hại, đừng sửa giúp nghĩa là gì?
- **Muốn/giấu:** Huyền muốn sự thật nguyên vẹn, giấu khàn mệt.
- **Dịch chuyển nhận thức:** Không ai sinh ra đã thế này; sửa giúp là dạy ngoan lần nữa.
- **Điểm chuyển cảm xúc:** T213 sửa giúp.
- **Cấm lặp:** Dứt khoát không khàn lố; câu đau phẳng.
- **Giọng supplement/counterpoint/withhold:** Measured; nhấn rẻ lắm và không ai, lặng cuối.

### SC-56 Quý lặng người (T214–T216)
- **Câu hỏi kịch tính:** Quý yêu bóng hay yêu người? [NO-HUMOR]
- **Muốn/giấu:** Quý muốn xin lỗi, giấu muộn màng; Huyền muốn được hỏi thật.
- **Dịch chuyển nhận thức:** Thơ tám khổ không hỏi nổi một câu.
- **Điểm chuyển cảm xúc:** T216 muộn còn hơn không bao giờ.
- **Cấm lặp:** Cấm hài; nghẹn rồi buông, không khóc.
- **Giọng supplement/counterpoint/withhold:** Sober; Quý thấp, Huyền dịu một chút warmly.

### SC-57 Người kể khép vở (T217)
- **Câu hỏi kịch tính:** Cuốn vở nặng thế nào?
- **Muốn/giấu:** Người kể muốn giữ đời Huyền; Quý muốn ở lại mà phải bước ra.
- **Dịch chuyển nhận thức:** Mũ dưới đất không nhặt.
- **Điểm chuyển cảm xúc:** T217 ôm cả một đời người.
- **Cấm lặp:** Im lặng 1,5s là diễn xuất.
- **Giọng supplement/counterpoint/withhold:** Lặng nặng, câu dài chậm, không nhạc sướt trong giọng.

### SC-58 Đêm mưa phố vắng (T218)
- **Câu hỏi kịch tính:** Cửa đèn đỏ khép lại ai ở trong?
- **Muốn/giấu:** Huyền ở lại với tên không ai gọi; hai người bạn ra phố mưa.
- **Dịch chuyển nhận thức:** Then cài khô, đèn đỏ hắt đường ướt.
- **Điểm chuyển cảm xúc:** T218 tên không ai gọi nữa.
- **Cấm lặp:** Không kết tội bằng hình ảnh.
- **Giọng supplement/counterpoint/withhold:** Sober chậm; mưa supplement.

### SC-59 Trang vở cuối (T219–T220)
- **Câu hỏi kịch tính:** Đoạn giữa của ai được giấu, ai bị phơi?
- **Muốn/giấu:** Huyền dặn kể từ đầu; người kể đọc bìa sau.
- **Dịch chuyển nhận thức:** Echo T010 đừng cắt đoạn giữa.
- **Điểm chuyển cảm xúc:** T220 ai cũng có đoạn giữa.
- **Cấm lặp:** Cùng tông T010 nhưng chậm hơn, thức tỉnh.
- **Giọng supplement/counterpoint/withhold:** Measured đọc vở; mực nhòe chỉ hình, giọng rõ.

### SC-60 Bình minh Hà Nội (T221)
- **Câu hỏi kịch tính:** Bình minh lương thiện quên đêm qua thế nào?
- **Muốn/giấu:** Phố muốn ngày sạch sẽ; tôi và Quý đi ngược dòng.
- **Dịch chuyển nhận thức:** Sương hồ, xe kéo, phở khói đối lập vở nặng.
- **Điểm chuyển cảm xúc:** T221 như thể đêm qua chẳng có chuyện gì.
- **Cấm lặp:** Chua nhẹ, không mỉa quá.
- **Giọng supplement/counterpoint/withhold:** Sáng mà nặng; nhịp phố đều, câu cuối chùng.

### SC-61 Thẻ đúc kết (T222–T226)
- **Câu hỏi kịch tính:** Lỗi ở ai sau bốn chặng?
- **Muốn/giấu:** Người dẫn muốn khán giả tự chọn, không kết tội.
- **Dịch chuyển nhận thức:** Đứa trẻ hỏi không đáp, cô gái dạy ngoan không dạy sống, vợ bị đẩy, đàn bà sổ nợ.
- **Điểm chuyển cảm xúc:** T226 đừng kết tội khi chưa đọc hết.
- **Cấm lặp:** Liệt kê ngắt rõ; không trả lời thay khán giả.
- **Giọng supplement/counterpoint/withhold:** Measured; câu hỏi treo, lặng sau mỗi lựa chọn.

### SC-62 Hỏi khán giả (T227–T229)
- **Câu hỏi kịch tính:** Một người làm khác đi ở khoảnh khắc nào?
- **Muốn/giấu:** Người dẫn muốn bình luận thật, kể cả lỗi một phần Huyền.
- **Dịch chuyển nhận thức:** Mẹ trả lời, cha không ép, Kim không kéo ghế, Huyền không qua cửa mưa.
- **Điểm chuyển cảm xúc:** T228 bốn khoảnh khắc.
- **Cấm lặp:** Hỏi thật, không giảng đạo; Vũ Trọng Phụng chỉ kể.
- **Giọng supplement/counterpoint/withhold:** Ấm, rõ; liệt kê khoảnh khắc như mở cửa cho khán giả.

### SC-63 Tease series (T230–T231)
- **Câu hỏi kịch tính:** Mời series mà không lấn bi kịch thế nào?
- **Muốn/giấu:** Người dẫn muốn hẹn tác phẩm tiếp, giữ dư âm Huyền.
- **Dịch chuyển nhận thức:** Không tô hồng, không kết tội vội.
- **Điểm chuyển cảm xúc:** T231 kể lại cho đúng.
- **Cấm lặp:** Bỏ tên kênh theo owner; không bán hàng ồn.
- **Giọng supplement/counterpoint/withhold:** Warmly nhẹ, ngắn.

### SC-64 Credits (T232)
- **Câu hỏi kịch tính:** Credits khép bằng sự thật xuất bản nào?
- **Muốn/giấu:** Người dẫn muốn cảm ơn đọc hết cùng Huyền.
- **Dịch chuyển nhận thức:** Làm Đĩ 1936/1939.
- **Điểm chuyển cảm xúc:** T232 cảm ơn đọc hết.
- **Cấm lặp:** Trung tính rõ tên tác giả/mốc năm.
- **Giọng supplement/counterpoint/withhold:** Đều, rõ; lặng cuối đủ dài.

---
**Handoff:** 05B Rev 5 chờ owner duyệt. Chưa gen giọng, chưa push, Tier C credit pending, real-ear pending.
