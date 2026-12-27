# 06 — Visual Storyboard · *Làm Đĩ* (`AMN-16`, bản dài `16:9`)

> **Đồng bộ 1:1 với bản khóa `2026-12-27`:**
> - Kịch bản gốc: [05_SCRIPT.md](05_SCRIPT.md) (`21` cảnh `SC-01..SC-20` gồm `SC-03.01 Nhà nứt` + `Epilogue 43,1 s`, **`790` `T-ID`**, **`117` block `[HÌNH/ÂM]`**).
> - Hồ sơ giọng đọc: [05b_VOICE_PRODUCTION.md](05b_VOICE_PRODUCTION.md) (`13` vai `K2`, `790` câu, `stability=0.50`, `NGƯỜI DẪN 90%`).
> - Đạo diễn khung hình (**nguồn sự thật duy nhất cho keyframes, packet & camera job**): [06_COMIC_PAGE_DIRECTION.md](06_COMIC_PAGE_DIRECTION.md) (**`166` keyframes chính + `10` mốc Epilogue**).
> - Thiết kế âm thanh: [06b_AUDIO_DESIGN.md](06b_AUDIO_DESIGN.md) (`4` lớp + `AV Matrix` từng cảnh + kho `BGM/SFX` thật + `Epilogue` `BGM-38`/`SFX-80..85`).
>
> *Bản `2026-12-23` cũ (`64` cảnh / `236` câu / `157` panel giấy kem) đã được thay thế hoàn toàn.*

## 0. Khóa thể hiện & Production Approach (`A / B / C`)

- **Treatment mặc định:** **Cinematic Full-Bleed `16:9`** (tranh sơn dầu toàn khung, da/tay mịn matte, impasto chỉ vải/gỗ/nền; không viền giấy kem, không dải phụ đề đáy — phụ đề là overlay hậu kỳ). Chuẩn canonical duy nhất: tài liệu `cinematic-presentation.md` (`VP-906`, khóa `2026-12-24/25`) và [RETRO-IMAGE-DIRECTION.md](RETRO-IMAGE-DIRECTION.md).
- **Production Approach theo cảnh/shot:**
  - **`A` (Complete Artwork — mặc định):** `16:9` full-bleed trọn khung; Vidkit chỉ chạy camera job (`establishing-push`, `profile-drift`, `quiet-hold`, `pull-back`, `memory-pull`, `macro-push` chỉ vật chứng) + grade địa điểm + grain `≤ 0.015`.
  - **`B` (+ Dynamic Overlay):** dùng riêng cho màn đen tựa **`LÀM ĐĨ`** (`SC-01-KF02`), chú thích **`ÔNG PHÁN (1930s)`** (`SC-02-KF05`), dòng ghi nguồn cuối **`SC-20-KF05`**, và chữ serif nghiêng góc dưới trái của **`Epilogue` (`43,1 s`)**.
  - **`C` (Layered / Hero 2.5D):** **chỉ áp dụng có chọn lọc** cho `5` chân dung Epilogue (tách nền bối cảnh thời kỳ + 2 lớp parallax ngược hướng + tiền cảnh mờ) và các hero shot được duyệt mask/halo riêng trước build (`~8` hero shot, báo rõ số giây thật khi audit timeline).
- **Visual Purpose chuẩn:** `HOOK` · `ESTABLISH` · `CHARACTER` · `TURN` · `EVIDENCE` · `WITHHOLD` · `COUNTERPOINT` · `PAYOFF` · `BOOKEND`.
- **Kiểm soát asset:** ảnh nhị phân lưu theo bundle/Drive dự án (không commit ảnh nhị phân nặng vào repo); mọi `KF` đánh dấu `planned / assemble` cho tới khi kiểm khớp manifest MD5 trên máy dựng. Thời lượng có `*` là ước lượng tạm, sẽ retime chính xác theo `durations.json` thật.

## 1. Bảng ánh xạ tổng thể (`21` cảnh + `Epilogue` · `790` `T-ID` ↔ `166` KF ↔ `06b` Cue)

| Cảnh | Dải `T-ID` | Câu | Dải `KF` (`06_COMIC_PAGE_DIRECTION`) | Số KF | Mã âm thanh (`06b`) | BGM chính | Approach |
| :--- | :--- | ---: | :--- | ---: | :--- | :--- | :--- |
| `SC-01` | `T001–T012.01` | 40 | `SC-01-KF01..SC-01-KF12` | **12** | `ASC-01-*` | `BGM-35` | A + B (chữ overlay sạch) |
| `SC-02` | `T012.902–T025.02` | 29 | `SC-02-KF01..SC-02-KF10` | **10** | `ASC-02-*` | `BGM-36` | A + B (chữ overlay sạch) |
| `SC-03` | `T025.902–T035.03` | 26 | `SC-03-KF01..SC-03-KF08` | **8** | `ASC-03-*` | `BGM-37` | A |
| `SC-03.01` | `T035.902–T042` | 15 | `SC-03_01-KF01..SC-03_01-KF06` | **6** | `ASC-03_01-*` | `BGM-37` | A |
| `SC-04` | `T042.902–T054` | 23 | `SC-04-KF01..SC-04-KF06` | **6** | `ASC-04-*` | `BGM-36` | A |
| `SC-05` | `T054.902–T084` | 41 | `SC-05-KF01..SC-05-KF07` | **7** | `ASC-05-*` | `BGM-45` | A |
| `SC-06` | `T084.902–T112.01` | 46 | `SC-06-KF01..SC-06-KF09` | **9** | `ASC-06-*` | `BGM-37`, `BGM-44` | A |
| `SC-07` | `T112.902–T132.02` | 28 | `SC-07-KF01..SC-07-KF05` | **5** | `ASC-07-*` | `BGM-45` | A |
| `SC-08` | `T132.03–T153.03` | 64 | `SC-08-KF01..SC-08-KF14` | **14** | `ASC-08-*` | `BGM-37`, `BGM-45` | A |
| `SC-09` | `T153.902–T181.03` | 41 | `SC-09-KF01..SC-09-KF06` | **6** | `ASC-09-*` | `BGM-43` | A |
| `SC-10` | `T180.902–T211.02` | 80 | `SC-10-KF01..SC-10-KF12` | **12** | `ASC-10-*` | `BGM-37`, `BGM-44` | A |
| `SC-11` | `T211.902–T220.03.901` | 79 | `SC-11-KF01..SC-11-KF10` | **10** | `ASC-11-*` | `BGM-45` | A |
| `SC-12` | `T222.01.901–T241.06.03` | 42 | `SC-12-KF01..SC-12-KF08` | **8** | `ASC-12-*` | `BGM-45` | A |
| `SC-13` | `T242–T247.05.03` | 86 | `SC-13-KF01..SC-13-KF12` | **12** | `ASC-13-*` | `BGM-45` | A |
| `SC-14` | `T248–T252.09` | 47 | `SC-14-KF01..SC-14-KF09` | **9** | `ASC-14-*` | `BGM-45` | A |
| `SC-15` | `T260–T260.34` | 35 | `SC-15-KF01..SC-15-KF09` | **9** | `ASC-15-*` | `BGM-45` | A |
| `SC-16` | `T300.901–T306.05` | 17 | `SC-16-KF01..SC-16-KF05` | **5** | `ASC-16-*` | *(tắt nhạc)* | A |
| `SC-17` | `T320–T327.01` | 12 | `SC-17-KF01..SC-17-KF04` | **4** | `ASC-17-*` | *(tắt nhạc)* | A |
| `SC-18` | `T332.901–T335.02` | 11 | `SC-18-KF01..SC-18-KF04` | **4** | `ASC-18-*` | *(tắt nhạc)* | A |
| `SC-19` | `T340–T343.15.901` | 16 | `SC-19-KF01..SC-19-KF05` | **5** | `ASC-19-*` | `BGM-45` | A |
| `SC-20` | `T346–T348.02` | 12 | `SC-20-KF01..SC-20-KF05` | **5** | `ASC-20-*` | `BGM-45`, `BGM-38` | A + B (chữ overlay sạch) |
| **`EPILOGUE`** | *(không lời)* | 0 | `END-01..END-10` | **10** | `A_END-*` | `BGM-38` (`43,1 s`) | **C** (5 chân dung parallax) + **B** (chữ) |
| **TỔNG** | **`790` `T-ID`** | **790** | **`166` KF + `10` END** | **166+10** | **100% có mã `06b`** | — | **100% map 1:1** |

## 2. Chi tiết Storyboard từng cảnh (`SC-01..SC-20`)

### `SC-01` — Mở khung — gặp lại (`T001–T012.01` · `40` câu · `12` KF)

| Shot / KF | Neo `T-ID` | Giữ | Purpose | Approach | Camera / Focal / Transition | Nội dung & Ý đồ (`06_COMIC_PAGE_DIRECTION`) | Cue `06b` |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- | :--- |
| `SC-01-KF01` | `OPEN` | 4 s | `HOOK` | `A` | **MS/WS** · `establishing-push` · neo: Mắt Huyền sau cửa hé · *fade-black 0.7s* | Mở thẳng trong phòng đèn đỏ. Cửa mở, ánh đỏ tràn vào; Huyền áo dài ôm eo, son đỏ, tóc đen dài xõa, mắt khô nhìn thẳng. Cuốn nhật ký trên bàn. Quý đứng chết lặng, chiếc mũ rơi xuống sàn **... | `ASC-01-01` |
| `SC-01-KF02` | `T004.01` | 3 s | `TURN` | `B` | **CU** · `quiet-hold` · neo: Mắt Huyền → màn đen · *dissolve 0.45s* | Giữ cận mặt Huyền một nhịp, rồi hình tối dần thành màn đen. Chỉ còn tiếng hát xa tắt dần và room tone. Trên nền đen hiện rất nhỏ: LÀM ĐĨ. Giữ đen đủ lâu để khán giả hiểu phim bắt đầu từ đ... | `ASC-01-02` |
| `SC-01-KF03` | `T004.01` | 3 s | `TURN` | `A` | **WS** · `establishing-push` · neo: Mâm cơm và dáng Quý · *dissolve 0.55s (J-cut chén đũa)* | Một giờ trước. Nhà người kể buổi tối, mâm cơm vừa dọn, Quý ngồi trước chén nước nóng **Đạo diễn:** Đèn nhà ấm áp lệch nhiệt hoàn toàn với phòng đèn đỏ; đặt khoảng trống giữa hai người bạn... | `ASC-01-03` |
| `SC-01-KF04` | `T007.01` | 3 s | `TURN` | `A` | **WS** · `establishing-push` · neo: Cổng gỗ & bóng hai người · *dissolve 0.55s* | Phố đèn đỏ ban đêm, hai người dừng trước cổng, nhạc và tiếng hát vọng ra từ trong nhà; người kể gõ cửa, Quý đứng lùi lại nửa bước **Đạo diễn:** Hai người nhỏ dưới mái phố ẩm, Quý lùi nửa ... | `ASC-01-04` |
| `SC-01-KF05` | `T009.026.901` | 6 s | `TURN` | `A` | **MS** · `profile-drift` · neo: Ba chiếc ly → cánh cửa khép · *dissolve 0.35s* | Phòng nhỏ ánh đỏ, khói thuốc lơ lửng, rèm cửa lay nhẹ. Quý đặt mũ lên gối, hai tay giữ chặt vành mũ; người kể rót rượu nhưng chưa uống. Camera lia chậm qua ba chiếc ly và chiếc ghế trống ... | `ASC-01-05` |
| `SC-01-KF06` | `T009.026.901` | 6 s | `WITHHOLD` | `A` | **MS → CU** · `establishing-push` · neo: Bóng gạch → tay cửa → mắt Huyền · *dissolve 0.45s* | Cửa mở chậm. Bóng người con gái đổ dài trên nền gạch, rồi tà áo dài đỏ sẫm, bàn tay giữ mép cửa, cuối cùng mới đến khuôn mặt: tóc đen dài xõa, son đỏ, mắt khô mà mệt. Cô nhìn thẳng vào Qu... | `ASC-01-06` |
| `SC-01-KF07` | `T009.04.901` | 3 s | `TURN` | `A` | **CU** · `quiet-hold` · neo: Nửa mặt sáng / khóe môi · *dissolve 0.35s* | Cận mặt cô gái dưới ánh đỏ, một bên mặt sáng, một bên chìm trong bóng. Cô nhìn Quý một lúc, khóe môi nhếch lên thành một nụ cười rất mệt **Đạo diễn:** Chiaroscuro hổ phách-đỏ tách hai nửa... | `ASC-01-07` |
| `SC-01-KF08` | `T010.901` | 3 s | `PAYOFF` | `A` | **MS** · `pull-back` · neo: Khoảng cách giữa Quý và mũ rơi · *dissolve 0.35s* | Quý cúi xuống chiếc mũ dưới sàn, rồi lại ngẩng lên. Anh bước nửa bước về phía cô rồi dừng lại, hai tay buông thõng **Đạo diễn:** Góc hơi thấp, mũ nằm giữa khoảng gạch ngăn đôi hai người —... | `ASC-01-08` |
| `SC-01-KF09` | `T010.01` | 4 s | `TURN` | `A` | **MS** · `profile-drift` · neo: Rèm cửa lay & mũ dưới sàn · *dissolve 0.45s* | Cô không đáp ngay. Nụ cười tắt dần. Cô quay vào trong, bóng áo dài đỏ khuất sau rèm cửa; chỉ còn Quý đứng giữa phòng và chiếc mũ nằm dưới sàn **Đạo diễn:** Bóng áo dài khuất sau rèm, khun... | `ASC-01-09` |
| `SC-01-KF10` | `T011.901` | 4 s | `TURN` | `A` | **MS** · `profile-drift` · neo: Tay Huyền rời bìa nhật ký · *dissolve 0.35s* | Cô trở ra, ngồi xuống chiếc ghế trống, đặt cuốn nhật ký sờn gáy lên bàn trước mặt người kể. Tay cô rời bìa sách rất chậm. Quý vẫn đứng, nhìn cuốn nhật ký rồi nhìn cô **Đạo diễn:** Vật chứ... | `ASC-01-10` |
| `SC-01-KF11` | `T011.01` | 3 s | `TURN` | `A` | **MS** · `quiet-hold` · neo: Ánh nhìn Huyền qua quyển vở · *dissolve 0.35s* | Huyền nhìn thẳng vào người kể, rồi quay sang Quý. Không ai trả lời. Cuốn nhật ký nằm giữa bàn, dưới ánh đèn đỏ **Đạo diễn:** Ba điểm mắt tạo tam giác tĩnh; không ai cử động, để ánh đèn đỏ... | `ASC-01-11` |
| `SC-01-KF12` | `T012` | 4 s | `EVIDENCE` | `A` | **CU** · `macro-push` · neo: Sợi chỉ gáy & trang đầu · *dissolve 0.55s (J-cut trống trường)* | Cận bìa nhật ký sờn, sợi chỉ buộc gáy và bàn tay người kể mở trang đầu. Màu sắc trở lại theo tiếng lật trang vở; trang giấy trắng hòa thành sân trường, tiếng trống trường vào J-cut **Đạo ... | `ASC-01-12` |

### `SC-02` — Câu hỏi không ai trả lời (`T012.902–T025.02` · `29` câu · `10` KF)

| Shot / KF | Neo `T-ID` | Giữ | Purpose | Approach | Camera / Focal / Transition | Nội dung & Ý đồ (`06_COMIC_PAGE_DIRECTION`) | Cue `06b` |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- | :--- |
| `SC-02-KF01` | `OPEN` | 4 s | `ESTABLISH` | `A` | **WS** · `establishing-push` · neo: Huyền áo trắng giữa sân nắng · *dissolve 0.55s* | Sân trường Hà Nội buổi sáng, nắng qua hàng cây, học trò áo trắng qua lại. Huyền mười sáu tuổi áo dài trắng, tóc đen dài xõa, cặp sách ôm trước ngực; lớp học lễ nghĩa qua cửa sổ **Đạo diễn... | `ASC-02-01` |
| `SC-02-KF02` | `T016` | 4 s | `TURN` | `A` | **MS** · `profile-drift` · neo: Bài thơ gạch sửa bàn sau · *dissolve 0.35s* | Lớp học Hà Nội những năm 1930, áo dài trắng, bàn gỗ, cửa sổ mở ra sân trường. Huyền ngẩng lên nhìn bảng; ở bàn sau, Quý và người kể còn trẻ vội cúi xuống vở. Cận bài thơ tám khổ viết dở, ... | `ASC-02-02` |
| `SC-02-KF03` | `T018` | 3 s | `TURN` | `A` | **MS** · `profile-drift` · neo: Tay úp vở & tóc Huyền · *dissolve 0.35s* | Quý trẻ chìa vở thơ cho người kể xem, rồi vội úp lại khi Huyền quay xuống. Huyền không hề biết, chỉ cúi xuống chép bài, tóc đen dài đổ qua vai áo trắng **Đạo diễn:** Cắt nhẹ tương phản: Q... | `ASC-02-03` |
| `SC-02-KF04` | `T019` | 4 s | `PAYOFF` | `A` | **WS** · `pull-back` · neo: Huyền rời sân trường nắng · *dissolve 0.55s* | Tan học, học trò áo trắng ùa ra sân, nắng chiều qua hàng cây. Huyền ôm cặp đi giữa sân trường, gọn gàng và sạch sẽ. Tiếng trống tan trường tắt dần, thay bằng tiếng đồng hồ quả lắc nặng tr... | `ASC-02-04` |
| `SC-02-KF05` | `T020.901` | 4 s | `TURN` | `B` | **WS** · `establishing-push` · neo: Cha đứng thẳng giữa đồ Tây · *dissolve 0.55s* | Huyền ôm cặp qua cổng nhà ông phán. Ngoài cổng có đèn điện, trong nhà đồ gỗ kiểu Tây, đồng hồ quả lắc, bàn ghế ngay ngắn. Cha Huyền đứng ở phòng khách, bộ vét thẳng tắp, cổ áo phẳng, giày... | `ASC-02-05` |
| `SC-02-KF06` | `T020.02` | 4 s | `TURN` | `A` | **MS** · `profile-drift` · neo: Cửa buồng khép → mẹ khâu áo · *dissolve 0.35s* | Lia chậm từ đèn điện ngoài cổng, bộ vét của cha, bàn ghế kiểu Tây, rồi dừng ở cánh cửa buồng khép và mẹ Huyền cúi đầu khâu áo **Đạo diễn:** Lia chậm từ biểu tượng quyền lực của cha xuống ... | `ASC-02-06` |
| `SC-02-KF07` | `T020.05` | 4 s | `TURN` | `A` | **MS** · `profile-drift` · neo: Mũi kim mẹ & ánh mắt Huyền · *dissolve 0.35s* | Một buổi chiều khác, nắng nghiêng qua khung cửa gỗ. Mẹ Huyền cúi đầu khâu áo, mũi kim đều tăm tắp. Huyền ngồi cạnh mẹ, cặp sách đặt dưới chân, ngập ngừng nhìn cánh cửa buồng rồi nhìn mẹ *... | `ASC-02-07` |
| `SC-02-KF08` | `T021.01` | 2,5 s | `EVIDENCE` | `A` | **CU** · `macro-push` · neo: Mũi kim khựng giữa vải · *dissolve 0.35s* | Mũi kim trên tay mẹ khựng hẳn lại. Bà vẫn cúi gằm, không ngẩng lên nhìn con. Đồng hồ quả lắc nghe rõ hơn trong khoảng lặng **Đạo diễn:** Macro vật chứng (zoom ≤ 1.12); không lia lên mặt m... | `ASC-02-08` |
| `SC-02-KF09` | `T023` | 2,5 s | `TURN` | `A` | **CU** · `quiet-hold` · neo: Bàn tay gấp áo quá ngay ngắn · *dissolve 0.35s* | Huyền vẫn ngồi yên, mắt nhìn mẹ. Mẹ gấp chiếc áo ngay ngắn hơn mức cần thiết, tay đặt lên mép bàn, không trả lời **Đạo diễn:** Với khoảng trống giữa hai người trên mép bàn, mẹ chọn kỷ luậ... | `ASC-02-09` |
| `SC-02-KF10` | `T024.901` | 4 s | `PAYOFF` | `A` | **MS** · `pull-back` · neo: Cánh cửa buồng khép · *dissolve 0.45s* | Huyền ôm cặp đi vào buồng. Cánh cửa buồng khép lại trước mặt cô. Ngoài phòng khách, mẹ cầm kéo cắt chỉ, tiếng kéo kêu tách một tiếng rồi im bặt. Đóng băng nhẹ khung hình cánh cửa buồng, h... | `ASC-02-10` |

### `SC-03` — Cái quần trắng (`T025.902–T035.03` · `26` câu · `8` KF)

| Shot / KF | Neo `T-ID` | Giữ | Purpose | Approach | Camera / Focal / Transition | Nội dung & Ý đồ (`06_COMIC_PAGE_DIRECTION`) | Cue `06b` |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- | :--- |
| `SC-03-KF01` | `OPEN` | 3 s | `ESTABLISH` | `A` | **WS** · `establishing-push` · neo: Quần trắng cắt ngang phòng tối · *dissolve 0.55s* | Phòng khách nhà ông phán buổi chiều, nắng nghiêng qua khung cửa, đồng hồ quả lắc. Cha ngồi đọc báo. Huyền ôm cặp từ ngoài sân bước vào, áo dài trắng, tóc đen dài đổ qua vai, quần trắng th... | `ASC-03-01` |
| `SC-03-KF02` | `T031` | 2 s | `TURN` | `A` | **MS** · `quiet-hold` · neo: Tay siết quai cặp · *dissolve 0.35s* | Huyền khựng lại giữa phòng khách, tay siết quai cặp, quay nhìn cha, chưa hiểu chuyện gì **Đạo diễn:** Góc ngang ngực, cắt hơi chật để thấy nhịp dừng sững giữa phòng khách rộng. | `ASC-03-02` |
| `SC-03-KF03` | `T031.02.901` | 2 s | `EVIDENCE` | `A` | **CU** · `macro-push` · neo: Tà áo dài trên quần trắng · *dissolve 0.35s* | Huyền cúi xuống nhìn mình, rồi mới hiểu cha đang nói chiếc quần trắng **Đạo diễn:** Macro chi tiết vải trắng (vật chứng xung đột); cấm zoom hở hay cắt cơ thể lệch ý. | `ASC-03-03` |
| `SC-03-KF04` | `T034.01` | 4 s | `TURN` | `A` | **WS** · `quiet-hold` · neo: Huyền đứng nhỏ giữa cha & mẹ · *dissolve 0.35s* | Cả phòng khách lặng đi. Huyền đứng yên tay siết quai cặp, cha nhìn con gái, mẹ im lặng phía sau. Đóng băng nhẹ khung hình Huyền trong quần trắng, hạ màu, giọng người dẫn gần lại như nói r... | `ASC-03-04` |
| `SC-03-KF05` | `T034.03` | 3 s | `TURN` | `A` | **WS** · `profile-drift` · neo: Dòng người quần thâm vs tân thời · *dissolve 0.45s* | Montage Hà Nội 1930: con gái nhà lành quần thâm răng đen đi kín đáo qua phố, cắt sang thiếu nữ tân thời quần trắng răng trắng phấn son giày cao gót được đàn ông ngoái nhìn **Đạo diễn:** M... | `ASC-03-05` |
| `SC-03-KF06` | `T034.07.901` | 3 s | `TURN` | `A` | **MS** · `profile-drift` · neo: Bóng hàng xóm sau song cổng · *dissolve 0.35s* | Cận chiếc quần trắng dưới tà áo dài, rồi cận miệng cha mắng, mẹ lo lắng, hàng xóm xì xào sau cổng **Đạo diễn:** Khung trong khung: đôi mắt sau khe cổng nhìn vào tà quần trắng, biến cả phố... | `ASC-03-06` |
| `SC-03-KF07` | `T034.10` | 3 s | `TURN` | `A` | **CU** · `quiet-hold` · neo: Màn hình điện thoại mờ phản chiếu · *dissolve 0.45s* | Màn hình điện thoại hiện đại, ảnh một cô gái, bình luận đạo đức nhảy lên liên tục như hội đồng họp không ai mời **Đạo diễn:** Ẩn dụ hiện đại ngắn gọn: không chữ rác đọc được, chỉ nhịp bon... | `ASC-03-07` |
| `SC-03-KF08` | `T035.03` | 5 s | `PAYOFF` | `A` | **WS** · `pull-back` · neo: Huyền bước ra cổng chiều · *dissolve 0.55s* | Montage vài tháng sau: Huyền vẫn mặc quần trắng bước qua phòng khách nhiều lần, cha mẹ lườm nguýt rồi quay đi, họ hàng xì xào sau lưng. Cuối montage Huyền bước ra cổng trong nắng chiều, t... | `ASC-03-08` |

### `SC-03.01` — Nhà nứt (`T035.902–T042` · `15` câu · `6` KF)

| Shot / KF | Neo `T-ID` | Giữ | Purpose | Approach | Camera / Focal / Transition | Nội dung & Ý đồ (`06_COMIC_PAGE_DIRECTION`) | Cue `06b` |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- | :--- |
| `SC-03_01-KF01` | `OPEN` | 8 s | `ESTABLISH` | `A` | **WS** · `establishing-push` · neo: Phố Hàng Gai qua các mùa · *dissolve 0.55s* | Montage thời gian trôi: Huyền quần trắng bước qua cổng nhà nhiều lần, mùa nắng sang mùa mưa; hiệu thợ may, tiệm chụp ảnh, rửa phim, đàn ca, chợ phiên, bạn nhà giàu tân thời cười nói. Áo H... | `ASC-03_01-01` |
| `SC-03_01-KF02` | `T036.01` | 4 s | `TURN` | `A` | **MS** · `profile-drift` · neo: Huyền ngẩng đầu qua xì xào · *dissolve 0.35s* | Họ hàng, hàng xóm xì xào sau cổng khi Huyền áo màu son phấn đi qua. Huyền nghe thấy, khựng nửa nhịp, rồi ngẩng đầu bước tiếp, tóc đen dài uốn sóng đổ qua vai **Đạo diễn:** Hàng xóm mờ tiề... | `ASC-03_01-02` |
| `SC-03_01-KF03` | `T037` | 8 s | `TURN` | `A` | **WS** · `establishing-push` · neo: 3h sáng cha say vs bàn ngày thẳng · *dissolve 0.55s* | Montage nhà nứt: đồng hồ quả lắc chỉ ba giờ đêm, cha say khướt được xe kéo đưa về cổng; mẹ chờ bên mâm cơm nguội, khóc lặng, người sút dần, mặt hốc hác. Ban ngày nhà vẫn yên vui, bàn ghế ... | `ASC-03_01-03` |
| `SC-03_01-KF04` | `T038.01` | 6 s | `TURN` | `A` | **WS** · `profile-drift` · neo: Bà Hai quạt gấp ở ngưỡng cửa · *dissolve 0.45s* | Cha đưa một người đàn bà trẻ áo dài kem hoa hồng phấn cầm quạt gấp vào nhà, bụng đã lùm lùm. Mẹ đứng ở ngưỡng cửa, tay giữ mép áo. Huyền nhìn cha, rồi nhìn người đàn bà mới. Không ai giới... | `ASC-03_01-04` |
| `SC-03_01-KF05` | `T039` | 6 s | `PAYOFF` | `A` | **WS** · `pull-back` · neo: Mẹ dắt con rời sân / quạt sau kính · *dissolve 0.55s* | Mẹ thu xếp tay nải, dắt mấy đứa con nhỏ ra cổng về quê ở riêng. Huyền đứng trong sân nhìn theo, áo màu son phấn, tay buông thõng. Bà hai đứng sau cửa sổ nhìn ra, quạt gấp phe phẩy rất chậ... | `ASC-03_01-05` |
| `SC-03_01-KF06` | `T041` | 4 s | `TURN` | `A` | **MS** · `profile-drift` · neo: Đôi giày cao gót trong tủ kính · *dissolve 0.45s* | Chiều xuống, Huyền đứng trước tủ kính tiệm may phố Hàng Gai, đôi giày cao gót đen bên trong phản chiếu khuôn mặt cô. Bạn tân thời đứng cạnh, cười giục. Huyền nhìn đôi giày rất lâu **Đạo d... | `ASC-03_01-06` |

### `SC-04` — Người anh họ (`T042.902–T054` · `23` câu · `6` KF)

| Shot / KF | Neo `T-ID` | Giữ | Purpose | Approach | Camera / Focal / Transition | Nội dung & Ý đồ (`06_COMIC_PAGE_DIRECTION`) | Cue `06b` |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- | :--- |
| `SC-04-KF01` | `OPEN` | 5 s | `ESTABLISH` | `A` | **WS** · `establishing-push` · neo: Lưu ôm sách bước qua cổng · *dissolve 0.55s* | Cổng nhà ông phán buổi chiều, Lưu khoảng hai mươi bốn tuổi áo dài the đen sờn, quần trắng, ôm sách cũ bước vào sân. Anh ruột Huyền ra đón, hai người vào phòng học. Huyền áo màu son phấn đ... | `ASC-04-01` |
| `SC-04-KF02` | `T044` | 6 s | `TURN` | `A` | **WS** · `profile-drift` · neo: Đèn dầu phòng học vs phố sáng · *dissolve 0.45s* | Montage hai đời sống trong một nhà: phòng học đèn dầu, Lưu và anh ruột Huyền cặm cụi sách vở; ngoài phố, bạn tân thời của Huyền áo quần bóng bẩy, cười nói, chim gái, rủ đi chụp ảnh đàn ca... | `ASC-04-02` |
| `SC-04-KF03` | `T046.01` | 5 s | `TURN` | `A` | **MS** · `profile-drift` · neo: Lưu sa sầm trong hành lang tối · *dissolve 0.35s* | Huyền đi chơi về khuya, áo màu son phấn, bạn cười ngoài cổng. Lưu đứng trong hành lang ôm sách, mặt sa sầm, nhìn cô rồi quay vào phòng học. Huyền khựng lại, khó chịu **Đạo diễn:** Khung c... | `ASC-04-03` |
| `SC-04-KF04` | `T048.901` | 3 s | `PAYOFF` | `A` | **MS** · `pull-back` · neo: Cửa phòng học khép khẽ · *dissolve 0.35s* | Lưu sững lại, cúi xuống cuốn sách, không đáp. Huyền đi qua, tà áo màu lướt qua hành lang. Cửa phòng học khép khẽ **Đạo diễn:** Huyền bước khuất chiều sâu hành lang, bỏ lại cánh cửa đóng im. | `ASC-04-04` |
| `SC-04-KF05` | `T050.01` | 5 s | `EVIDENCE` | `A` | **CU** · `macro-push` · neo: Phong bì lạ trong hộp gương lược · *dissolve 0.45s* | Buổi trưa nhà vắng, Huyền ngồi trước gương lược chải tóc đen dài uốn sóng. Trong hộp gương lược có một phong bì lạ. Cô cầm lên, nhìn quanh hành lang vắng, rồi mở ra. Bên trong là thư đánh... | `ASC-04-05` |
| `SC-04-KF06` | `T052.01.901` | 4 s | `TURN` | `A` | **CU** · `quiet-hold` · neo: Bóng Lưu dừng sau khe cửa · *dissolve 0.35s* | Cận lá thư đánh máy trong tay Huyền, gương phản chiếu khuôn mặt cô đang nhíu mày. Ngoài hành lang, bóng Lưu ôm sách đi qua rồi dừng lại rất khẽ sau cửa **Đạo diễn:** Gương phản chiếu mày ... | `ASC-04-06` |

### `SC-05` — Lá thư trong hộp lược (`T054.902–T084` · `41` câu · `7` KF)

| Shot / KF | Neo `T-ID` | Giữ | Purpose | Approach | Camera / Focal / Transition | Nội dung & Ý đồ (`06_COMIC_PAGE_DIRECTION`) | Cue `06b` |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- | :--- |
| `SC-05-KF01` | `OPEN` | 5 s | `ESTABLISH` | `A` | **WS** · `establishing-push` · neo: Lá thư giữa bàn trưa vắng · *dissolve 0.55s* | Buổi trưa nhà vắng, nắng nghiêng qua khung cửa phòng học. Lưu ôm trán trước quyển toán pháp, sách cũ xếp cạnh bàn. Huyền rón rén bước vào, đặt lá thư giữa bàn rồi ngồi xuống đối diện. Lưu... | `ASC-05-01` |
| `SC-05-KF02` | `T070` | 3 s | `TURN` | `A` | **MS** · `profile-drift` · neo: Tay Lưu nắm mép sách toán pháp · *dissolve 0.35s* | Cận Lưu ấp úng, tay nắm mép quyển toán pháp. Huyền ngồi đối diện, nghiêm mặt chờ. Lá thư nằm giữa hai người trên bàn **Đạo diễn:** Cắt chéo qua lá thư đặt tiền cảnh; mặt Lưu mờ thấp hơn k... | `ASC-05-02` |
| `SC-05-KF03` | `T074` | 4 s | `TURN` | `A` | **CU** · `profile-drift` · neo: Ánh mắt đỏ nghẹn & nụ mỉa tắt · *dissolve 0.35s* | Lưu cúi đầu hổ thẹn hồi lâu, rồi ngẩng lên nhìn thẳng Huyền, mắt đỏ, nghẹn ngào. Huyền khựng lại, nụ mai mỉa tắt dần **Đạo diễn:** Đổi quyền lực: Huyền khựng lại khi nhận ra sự thật không... | `ASC-05-03` |
| `SC-05-KF04` | `T077` | 3 s | `TURN` | `A` | **CU** · `quiet-hold` · neo: Tay Huyền siết mép bàn · *dissolve 0.35s* | Cận Huyền nghẹn cổ, mắt ướt, tay nắm mép bàn, muốn can ngăn Lưu đừng nói thêm mà không thốt nên lời. Lưu vẫn hậm hực kể lể đối diện, lá thư giữa bàn **Đạo diễn:** Mắt ướt tiết chế, lấy bà... | `ASC-05-04` |
| `SC-05-KF05` | `T078` | 5 s | `COUNTERPOINT` | `A` | **MS** · `pull-back` · neo: Lưu gục mặt cạnh toán pháp · *dissolve 0.45s* | Lưu khóc xì xụt, gục mặt xuống bàn cạnh lá thư và quyển toán pháp. Huyền run tay, mắt ướt, ngồi bất động đối diện. Nắng trưa vẫn nghiêng qua khung cửa, ve kêu ngoài sân như không biết gì ... | `ASC-05-05` |
| `SC-05-KF06` | `T081.02` | 4 s | `PAYOFF` | `A` | **MS** · `pull-back` · neo: Huyền dừng ba bước không quay · *dissolve 0.45s* | Lưu đứng hẳn lên, nghiêm nghị, mặt còn nước mắt. Huyền thẫn thờ đứng dậy, đi ba bước rồi dừng lại, không quay mặt, như đợi anh nói thêm. Hành lang vắng, cửa phòng học mở **Đạo diễn:** Hàn... | `ASC-05-06` |
| `SC-05-KF07` | `T083.13` | 6 s | `TURN` | `A` | **WS** · `profile-drift` · neo: Hành lang tránh mặt qua ngày · *dissolve 0.55s* | Montage nhiều ngày sau tỏ tình: Huyền buồn bã ngồi một mình, bạn rủ đi chơi cô lắc đầu; hành lang nhà, Huyền và Lưu tránh mặt nhau, một người vừa tới cửa phòng học người kia quay đi; đồng... | `ASC-05-07` |

### `SC-06` — Càng tránh càng đuổi (`T084.902–T112.01` · `46` câu · `9` KF)

| Shot / KF | Neo `T-ID` | Giữ | Purpose | Approach | Camera / Focal / Transition | Nội dung & Ý đồ (`06_COMIC_PAGE_DIRECTION`) | Cue `06b` |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- | :--- |
| `SC-06-KF01` | `OPEN` | 6 s | `ESTABLISH` | `A` | **WS** · `establishing-push` · neo: Huyền lắc đầu bên cửa sổ · *dissolve 0.55s* | Montage nhiều ngày trong nhà ông phán: Huyền buồn bã ngồi một mình bên cửa sổ, bạn ngoài cổng rủ đi chơi cô lắc đầu; hành lang, Huyền và Lưu tránh mặt nhau, một người vừa tới cửa phòng họ... | `ASC-06-01` |
| `SC-06-KF02` | `T093.02` | 6 s | `TURN` | `A` | **WS** · `establishing-push` · neo: Phòng trọ chật & đĩa kèn · *dissolve 0.55s* | Phòng trọ học sinh con giai buổi chiều, tranh mỹ nhân khỏa thân Tây phương và tài tử chiếu bóng treo tường, bàn ghế kê quanh, giữa phòng trống làm sàn nhảy. Paul Sanh âu phục thơm nước ho... | `ASC-06-02` |
| `SC-06-KF03` | `T096.04` | 5 s | `TURN` | `A` | **MS** · `profile-drift` · neo: Ba cặp xoay vòng quanh bàn trà · *dissolve 0.35s* | Cả bọn tranh luận khiêu vũ, Paul Sanh vặn đĩa kèn, ba cặp nhảy theo giáo sư khiêu vũ. Ngân và Huyền ngồi ngắm. Ngân đỏ mặt thú thật đã lén học nhảy đầm **Đạo diễn:** Huyền và Ngân ngồi rì... | `ASC-06-03` |
| `SC-06-KF04` | `T098.01` | 6 s | `TURN` | `A` | **MS** · `profile-drift` · neo: Huyền gục mặt giấu đỏ bừng · *dissolve 0.35s* | Huyền nhảy với Ngân luống cuống chạm giày, đứng im, Ngân cười rũ rượi. Giáo sư khiêu vũ kính cẩn giơ tay mời Huyền, một tay cầm tay cô, cánh tay kia ôm ngang lưng, mắt nhìn trần nghiêm ng... | `ASC-06-04` |
| `SC-06-KF05` | `T101.01` | 4 s | `PAYOFF` | `A` | **MS** · `pull-back` · neo: Giáo sư thở mệt / Huyền cứng người · *dissolve 0.35s* | Giáo sư nắm chặt tay Huyền, ôm khít lưng, môi mấp máy như xin hôn, mắt đờ đẫn. Huyền rùng mình đứng đờ người, anh buông ra ngồi xuống ghế thở ỳ ạch. Huyền ngồi cạnh Ngân, mặt đỏ bừng mãi ... | `ASC-06-05` |
| `SC-06-KF06` | `T105.06` | 3 s | `EVIDENCE` | `A` | **CU** · `macro-push` · neo: Tập ảnh rơi trên bàn (khuất nội dung) · *dissolve 0.45s* | Buổi chiều hôm sau, nắng nghiêng qua gác vắng, cặp sách anh cả mở trên bàn, tập ảnh giấy rơi tung tóe, Huyền ngồi bên cửa sổ mặt nóng **Đạo diễn:** Góc thấp nghiêng chỉ thấy lưng giấy và ... | `ASC-06-06` |
| `SC-06-KF07` | `T105.10` | 5 s | `TURN` | `A` | **MS** · `quiet-hold` · neo: Huyền trùm chăn trên gác chiều tối · *dissolve 0.45s* | Huyền chập ảnh lại cất vào sách nhét cặp, ra hiên sau ngồi, rồi lên giường trùm chăn như người ốm. Trong chăn tối, mí mắt nhắm mà hình ảnh vẫn chiếu, cô cắn ngón tay, úp mặt xuống gối, th... | `ASC-06-07` |
| `SC-06-KF08` | `T108` | 6 s | `TURN` | `A` | **WS** · `establishing-push` · neo: Hành lang 3h sáng & vách xanh · *dissolve 0.55s* | Đêm khuya, đồng hồ điểm ba giờ. Huyền tỉnh dậy trên giường, một tay tê như nghìn mũi kim châm. Qua vách gỗ sơn xanh phòng cha và vợ bé, tiếng hôn, hơi thở, giường lò xo rung lắc rắc. Huyề... | `ASC-06-08` |
| `SC-06-KF09` | `T110.01` | 4 s | `TURN` | `A` | **MS** · `quiet-hold` · neo: Ghế mây bên cửa trăng khựng lại · *dissolve 0.35s* | Tiếng bước chân từ gác trên đi xuống, dừng ngoài cửa phòng học. Huyền ngồi ghế mây bên cửa sổ trăng khựng lại, không dám quay đầu **Đạo diễn:** Ánh trăng lạnh cắt ngang vai Huyền khi tiến... | `ASC-06-09` |

### `SC-07` — Đêm trăng, những câu hỏi (`T112.902–T132.02` · `28` câu · `5` KF)

| Shot / KF | Neo `T-ID` | Giữ | Purpose | Approach | Camera / Focal / Transition | Nội dung & Ý đồ (`06_COMIC_PAGE_DIRECTION`) | Cue `06b` |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- | :--- |
| `SC-07-KF01` | `OPEN` | 5 s | `ESTABLISH` | `A` | **WS** · `establishing-push` · neo: Trăng đổ giữa Lưu ngoài ngưỡng · *dissolve 0.55s* | Phòng học đêm trăng, Huyền ngồi ghế mây bên cửa sổ, Lưu đứng ngoài ngưỡng cửa, sách cũ ôm trước ngực, trăng đổ qua sân gạch **Đạo diễn:** Cánh cửa và khoảng sân trăng phân cách hai người;... | `ASC-07-01` |
| `SC-07-KF02` | `T124.02` | 5 s | `TURN` | `A` | **MS** · `profile-drift` · neo: Hai chiếc ghế cách một dải trăng · *dissolve 0.45s* | Lưu thoáng ngạc nhiên, đặt sách xuống bàn rồi kéo ghế ngồi đối diện Huyền, giữ khoảng cách vừa phải, Huyền nhìn anh khẽ mỉm cười, ánh trăng trải dài giữa hai chiếc ghế **Đạo diễn:** Góc n... | `ASC-07-02` |
| `SC-07-KF03` | `T124.02` | 4 s | `TURN` | `A` | **CU** · `quiet-hold` · neo: Nụ cười khẽ của Huyền dưới trăng · *dissolve 0.35s* | Lưu ngồi đối diện Huyền, ánh trăng giữa hai ghế, Huyền khẽ mỉm cười **Đạo diễn:** Đổi góc cận 3/4 ngược sáng với `KF02` (không lặp khung); mắt sáng và bình tĩnh. | `ASC-07-03` |
| `SC-07-KF04` | `T124.03` | 8 s | `WITHHOLD` | `A` | **MS → WS** · `pull-back` · neo: Đôi tay chạm → cửa phòng khép · *dissolve 0.45s* | Lưu ngồi đối diện Huyền, ánh trăng giữa hai ghế, Huyền nhìn anh lâu, tay cô đặt lên tay anh trên đầu gối, anh khựng lại rồi nắm lấy, hai người đứng dậy chậm, sách trên bàn khép lại, cửa p... | `ASC-07-04` |
| `SC-07-KF05` | `T129.901` | 6 s | `TURN` | `A` | **MS** · `quiet-hold` · neo: Huyền ôm bụng dưới nhìn nắng sáng · *dissolve 0.55s* | Sáng hôm sau, Huyền ngồi bên giường gác, áo xộc xệch, tay ôm bụng dưới, mặt tái, nhìn vệt nắng qua cửa sổ, Lưu đứng ngoài cửa không dám vào **Đạo diễn:** Sáng lạnh tương phản đêm trăng; L... | `ASC-07-05` |

### `SC-08` — Ba hôm trước ngày cưới (`T132.03–T153.03` · `64` câu · `14` KF)

| Shot / KF | Neo `T-ID` | Giữ | Purpose | Approach | Camera / Focal / Transition | Nội dung & Ý đồ (`06_COMIC_PAGE_DIRECTION`) | Cue `06b` |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- | :--- |
| `SC-08-KF01` | `OPEN` | 4 s | `ESTABLISH` | `A` | **WS** · `establishing-push` · neo: Ghế mây trống & khăn tiền mở · *dissolve 0.55s* | Trăng phòng học mờ dần thành nắng sáng, ghế mây trống, sách trên bàn, khăn tiền mở ra **Đạo diễn:** Mặt trăng mờ chuyển nắng sáng lạnh; dấu vết đêm qua chỉ còn vật chứng trên bàn. | `ASC-08-01` |
| `SC-08-KF02` | `T132.03` | 6 s | `TURN` | `A` | **MS** · `profile-drift` · neo: Lưu viết thư / Huyền ôm khăn tiền · *dissolve 0.35s* | Sáng sau đêm trăng, phòng học, Lưu viết thư vào Nam Kỳ xin việc dạy học, Huyền ngồi đối diện ôm khăn tiền, sách sờn gáy, nắng cửa sổ **Đạo diễn:** Khung ấm nhưng chật; bức thư Nam Kỳ là l... | `ASC-08-02` |
| `SC-08-KF03` | `T133.03` | 5 s | `TURN` | `A` | **WS** · `profile-drift` · neo: Hộp thư trống qua nhiều ngày · *dissolve 0.45s* | Montage vài ngày chờ thư, hộp thư trống, Huyền nhìn cổng, Lưu phòng học lật sách không yên, lịch cưới Kim tiến gần, thợ may đo vải xa **Đạo diễn:** Cắt nối ba nhịp: cổng → hộp thư trống →... | `ASC-08-03` |
| `SC-08-KF04` | `T133.05` | 5 s | `TURN` | `A` | **WS** · `establishing-push` · neo: Bữa cơm tối đông mà lạnh · *dissolve 0.55s* | Bữa cơm tối, cha đầu bàn, mẹ vừa về quê cúi mặt, bà hai phe quạt, Huyền đứng dậy, Lưu hành lang ôm sách **Đạo diễn:** Cha đầu bàn, mẹ cúi, bà Hai quạt; Huyền đứng bật lên phá trục ngang. | `ASC-08-04` |
| `SC-08-KF05` | `T137.04` | 4 s | `TURN` | `A` | **MS** · `profile-drift` · neo: Ánh nhìn mẹ cúi chén cơm · *dissolve 0.35s* | Huyền nhìn mẹ, mẹ cúi chén cơm, bà hai phe quạt, Lưu hành lang khựng **Đạo diễn:** Huyền chờ một câu bênh vực; mẹ lảng tránh xuống bát cơm. | `ASC-08-05` |
| `SC-08-KF06` | `T139` | 4 s | `TURN` | `A` | **MS** · `quiet-hold` · neo: Chén trà nảy trên bàn gỗ · *dissolve 0.35s* | Cha đập bàn, chén trà nảy, mẹ nắm tay áo Huyền, Lưu bước tới rồi dừng **Đạo diễn:** Bàn tay cha đập bàn chiếm góc dưới; Lưu dừng hẳn sau khung cửa. | `ASC-08-06` |
| `SC-08-KF07` | `T143` | 8 s | `TURN` | `A` | **WS** · `profile-drift` · neo: Cửa then cài / sính lễ / lịch xé · *dissolve 0.45s* | Montage ngày cưới tiến gần, Huyền bị nhốt phòng, thợ may đo áo gấm, sính lễ Kim đưa vào sân, Lưu chờ thư Nam Kỳ hộp thư trống, lịch xé từng ngày **Đạo diễn:** Montage ép thời gian siết ch... | `ASC-08-07` |
| `SC-08-KF08` | `T147` | 6 s | `WITHHOLD` | `A` | **WS** · `quiet-hold` · neo: Đèn dầu thấp & sách mở đêm Lưu · *dissolve 0.55s* | Đêm, đèn dầu thấp, sách sờn gáy mở trang cũ, Lưu ngồi lặng, không tả phương thức, không hình trực diện **Đạo diễn:** **`[NO-HUMOR ZONE]`:** withhold tuyệt đối, không hình phương thức tự t... | `ASC-08-08` |
| `SC-08-KF09` | `T147` | 5 s | `PAYOFF` | `A` | **MS** · `pull-back` · neo: Lưu ôm đầu cạnh thư chưa tới · *dissolve 0.45s* | Lưu đêm, ngồi một mình, thư Nam Kỳ chưa đến, sách mở không đọc, tay ôm đầu **Đạo diễn:** Cận trung từ góc cao thấy sự nhỏ bé cô độc (đổi cỡ rõ với `KF08`). | `ASC-08-09` |
| `SC-08-KF10` | `T148` | 6 s | `TURN` | `A` | **MS** · `quiet-hold` · neo: Sách Lưu mở trên ghế trống · *dissolve 0.55s* | Sáng hôm sau tin dữ về nhà, sách Lưu mở trang cũ trên bàn học, ghế trống **Đạo diễn:** Sáng lạnh vô hồn: vật chứng im lặng báo tin dữ thay lời tả xác người. | `ASC-08-10` |
| `SC-08-KF11` | `T148` | 4 s | `TURN` | `A` | **MS** · `quiet-hold` · neo: Tay mẹ giơ lên rồi hạ trước cửa · *dissolve 0.45s* | Mẹ dừng trước cửa phòng Huyền, tay giơ lên rồi hạ xuống, Huyền sau khe cửa nín thở **Đạo diễn:** Bản lề cửa ngăn đôi mẹ ngoài/Huyền nín thở trong; khoảng cách đau nhất gia đình. | `ASC-08-11` |
| `SC-08-KF12` | `T149` | 6 s | `TURN` | `A` | **MS** · `quiet-hold` · neo: Huyền trượt ngồi sau cửa cạnh gấm đỏ · *dissolve 0.45s* | Huyền sau cửa cài then trượt ngồi xuống sàn, tay bịt miệng, vai rung không thành tiếng, áo cưới gấm đỏ rượu treo gần đó, sách Lưu trên bàn học xa qua khe cửa **Đạo diễn:** Áo cưới gấm đỏ ... | `ASC-08-12` |
| `SC-08-KF13` | `T150.025` | 6 s | `COUNTERPOINT` | `A` | **WS** · `pull-back` · neo: Huyền nhỏ giữa hoa cưới & thước dây · *dissolve 0.55s* | Phòng khách thợ may trải gấm đỏ rượu, hoa cưới đầy bàn, Huyền ngồi giữa hoa, thước dây vòng eo **Đạo diễn:** Counterpoint tàn nhẫn: hoa rực quanh khuôn mặt đông cứng của người để tang. | `ASC-08-13` |
| `SC-08-KF14` | `T152.03` | 5 s | `EVIDENCE` | `A` | **CU** · `macro-push` · neo: Thước dây siết gấm / giày cạnh khăn · *dissolve 0.45s* | Thước dây siết vải gấm, Huyền giơ tay đo ôm sách trắng khớp, giày cao gót góc phòng cạnh khăn tiền, ô tô Kim bóp còi ngoài cổng **Đạo diễn:** Vật chứng ép lễ hôn nhân khóa chặt cạnh ký ức... | `ASC-08-14` |

### `SC-09` — Cô dâu để tang (`T153.902–T181.03` · `41` câu · `6` KF)

| Shot / KF | Neo `T-ID` | Giữ | Purpose | Approach | Camera / Focal / Transition | Nội dung & Ý đồ (`06_COMIC_PAGE_DIRECTION`) | Cue `06b` |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- | :--- |
| `SC-09-KF01` | `OPEN` | 6 s | `ESTABLISH` | `A` | **WS** · `establishing-push` · neo: Xe hoa & mắt trống giữa đám khách · *dissolve 0.55s* | Xe hoa dừng trước nhà Kim, pháo nổ, khách cười nói, Huyền áo gấm đỏ rượu tóc đen dài xõa bước xuống, mặt đẹp mà mắt trống, Kim nắm cổ tay cô giữa khách **Đạo diễn:** Tiền cảnh ly/hoa cưới... | `ASC-09-01` |
| `SC-09-KF02` | `T161.01` | 6 s | `TURN` | `A` | **MS** · `profile-drift` · neo: Huyền tháo trang sức trước gương · *dissolve 0.55s* | Đêm tân hôn, Huyền ngồi trước gương tháo trang sức, áo gấm đỏ rượu nới cổ, tóc xõa **Đạo diễn:** Đèn ngủ ấm vàng tối, từng món vàng đặt rời xuống bàn như cởi lớp diễn. | `ASC-09-02` |
| `SC-09-KF03` | `T176` | 5 s | `TURN` | `A` | **MS** · `quiet-hold` · neo: Phản chiếu gương Kim tự hào · *dissolve 0.35s* | Huyền đứng sững trước gương; Kim nói rất tự hào như vừa khoe một đức tính **Đạo diễn:** Huyền bất động trong gương; Kim lọt nửa vai khoe khoang đầy tương phản. | `ASC-09-03` |
| `SC-09-KF04` | `T177.06` | 5 s | `TURN` | `A` | **CU** · `profile-drift` · neo: Bàn tay Kim đặt vai Huyền · *dissolve 0.35s* | Kim bước lại sau lưng Huyền, đặt tay lên vai cô, cúi gần tai; Huyền cứng người trước gương **Đạo diễn:** Khung chật trước gương khiến Huyền cứng đờ vai; tránh mọi góc gợi dục. | `ASC-09-04` |
| `SC-09-KF05` | `T179.05` | 6 s | `PAYOFF` | `A` | **MS** · `pull-back` · neo: Kim quay lưng / Huyền siết mép bàn · *dissolve 0.45s* | Kim áo ngủ lụa quay lưng ngáy đều; Huyền áo ngủ mỏng tóc rối nhẹ, son phai một nửa, tay nắm chặt mép bàn trang điểm **Đạo diễn:** Ánh đèn ngủ yếu vạch ranh giới giữa chiếc giường vô tư và... | `ASC-09-05` |
| `SC-09-KF06` | `T181.03` | 5 s | `TURN` | `A` | **WS** · `establishing-push` · neo: Sáng dọn ly tiệc & còi xe ngoài cổng · *dissolve 0.55s (J-cut còi ô tô)* | Sáng nhà Kim, người hầu dọn ly tiệc cưới, Huyền áo dài ôm eo tóc uốn sóng chỉnh tóc, Kim vét xám chuẩn bị ra phố; còi ô tô ngoài cổng **Đạo diễn:** Đám cưới tan thành vỏ ly lộn xộn; mở cầ... | `ASC-09-06` |

### `SC-10` — Tiếp đãi mặn mà hơn nữa (`T180.902–T211.02` · `80` câu · `12` KF)

| Shot / KF | Neo `T-ID` | Giữ | Purpose | Approach | Camera / Focal / Transition | Nội dung & Ý đồ (`06_COMIC_PAGE_DIRECTION`) | Cue `06b` |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- | :--- |
| `SC-10-KF01` | `OPEN` | 6 s | `ESTABLISH` | `A` | **WS** · `establishing-push` · neo: Trường đua nắng & tam giác Kim–Huyền–Tân · *dissolve 0.55s* | Trường đua cá ngựa Hà Nội nắng gắt, Kim vét xám cười toe, Huyền áo dài ôm eo tóc uốn sóng son đỏ, Tân vét trắng đứng cạnh ô tô bóng loáng **Đạo diễn:** Nắng gắt phô trương, Tân đứng cạnh ... | `ASC-10-01` |
| `SC-10-KF02` | `T184` | 5 s | `TURN` | `A` | **MS** · `profile-drift` · neo: Kim vỗ vai Tân / ánh mắt Tân dừng · *dissolve 0.35s* | Kim vét xám cười lớn vỗ vai Tân vét trắng; Tân nhìn Huyền áo dài ôm eo lâu hơn phép lịch sự, mắt dừng lại trên mặt cô **Đạo diễn:** Ba ánh mắt lệch nhau: Kim cười nhìn ra trước, Tân ghim ... | `ASC-10-02` |
| `SC-10-KF03` | `T185.02` | 6 s | `TURN` | `A` | **MS** · `profile-drift` · neo: Tóc bay trong ô tô → tách chè sen · *dissolve 0.45s* | Ô tô Tân phóng nhanh phố Hà Nội, Huyền áo dài ôm eo ngồi sau nắm chặt tay vịn tóc bay, Kim vét xám cười khoái chí; rồi phòng khách nhà Kim Huyền pha chè sen đưa Tân **Đạo diễn:** Nối nhịp... | `ASC-10-03` |
| `SC-10-KF04` | `T189.02` | 3–5 s* | `TURN` | `A` | **MS** · `quiet-hold` · neo: Trần nhà đêm / Kim ngáy quay lưng · *dissolve 0.45s* | Phòng ngủ tối, Kim ngáy quay lưng, Huyền mở mắt nhìn trần nhà, tay nắm chặt mép chăn **Đạo diễn:** Huyền nằm mở mắt, bàn tay nắm chặt mép chăn — lặp motif đêm tân hôn nặng hơn. | `ASC-10-04` |
| `SC-10-KF05` | `T191.02` | 3–5 s* | `BOOKEND` | `A` | **MS** · `quiet-hold` · neo: Tủ gương mở / Tân đứng sững ngưỡng cửa · *dissolve 0.55s* | Nhà Kim sáng chủ nhật, tủ gương mở, Huyền quay lưng phía cửa áo cánh mỏng tóc xõa, Tân đứng sững ở ngưỡng cửa mũ cầm trong tay **Đạo diễn:** Sáng chủ nhật tĩnh, khung qua gương — Huyền kí... | `ASC-10-05` |
| `SC-10-KF06` | `T194` | 5 s | `PAYOFF` | `A` | **MS** · `pull-back` · neo: Tân lùi cửa / Huyền khoác áo quay lại · *dissolve 0.35s* | Tân vét trắng lùi ra cửa mắt vẫn không rời Huyền áo dài ôm eo khoác chậm lên vai, quay lại son đỏ mắt sáng **Đạo diễn:** Khoảng cách mới không còn thuần xã giao; ánh mắt cô sáng khác hẳn ... | `ASC-10-06` |
| `SC-10-KF07` | `T195` | 3–5 s* | `TURN` | `A` | **WS** · `profile-drift` · neo: Bàn ăn tối / đũa dừng giữa chừng · *dissolve 0.45s* | Bàn ăn nhà Kim buổi tối, Kim vừa ăn vừa lầu nhầu, Huyền đối diện đũa dừng giữa chừng **Đạo diễn:** Kim cắm mặt lầu nhầu không nhìn vợ; sự vô tâm đặt đúng trục giữa bàn. | `ASC-10-07` |
| `SC-10-KF08` | `T200` | 5 s | `TURN` | `A` | **CU** · `quiet-hold` · neo: Chén cơm giấu nụ cười rất nhỏ · *dissolve 0.35s* | Huyền áo dài ôm eo cúi xuống chén cơm giấu nụ cười rất nhỏ, Kim vét xám vẫn ăn không thấy vợ **Đạo diễn:** Nụ cười kín đáo chỉ đủ làm người xem lo ngại trước màn tiếp theo. | `ASC-10-08` |
| `SC-10-KF09` | `T201.24` | 8 s | `TURN` | `A` | **WS** · `establishing-push` · neo: Montage phòng khách tiệc nối tiệc · *dissolve 0.55s* | Montage nhiều buổi chiều phòng khách nhà Kim, Tân vét trắng đến ăn cơm mời tiệc, Huyền áo dài ôm eo tiếp thân mật, Kim vét xám cười hài lòng hôn kêu lên má vợ **Đạo diễn:** Kim liên tục h... | `ASC-10-09` |
| `SC-10-KF10` | `T205.01` | 3–5 s* | `BOOKEND` | `A` | **CU** · `quiet-hold` · neo: Cái bắt tay giữ lâu một nhịp · *dissolve 0.35s* | Tân bắt tay Huyền cáo lui, giữ tay cô lâu hơn phép lịch sự, Huyền không rút lại mắt nhìn xuống mũi giày **Đạo diễn:** Vật chứng phi ngôn ngữ: bàn tay Huyền không rút lại, mắt nhìn mũi giày. | `ASC-10-10` |
| `SC-10-KF11` | `T206.04` | 3–5 s* | `TURN` | `A` | **MS** · `profile-drift` · neo: Chìa khóa ô tô xoay trong tay Tân · *dissolve 0.45s* | Phòng khách nhà Kim một buổi chiều, Tân đứng cạnh ghế, Kim rót rượu, Huyền áo dài ôm eo ngồi nghe, ô tô Tân đỗ ngoài cổng **Đạo diễn:** Kim rót rượu mù quáng ở trung cảnh, chìa khóa của T... | `ASC-10-11` |
| `SC-10-KF12` | `T211.02` | 3–5 s* | `PAYOFF` | `A` | **MS** · `pull-back` · neo: Ba ánh mắt trước tiếng nổ máy · *dissolve 0.55s (J-cut đường Lạng Sơn)* | Huyền nhìn Kim rồi nhìn Tân, Kim cười tự hào, ô tô ngoài cổng nổ máy J-cut sang đường Lạng Sơn **Đạo diễn:** Kim cười tự hào, Huyền nhìn giữa hai người đàn ông khi xe ngoài cổng rung lên. | `ASC-10-12` |

### `SC-11` — Picnic đồi cỏ và chiếc xe bên cánh đồng (`T211.902–T220.03.901` · `79` câu · `10` KF)

| Shot / KF | Neo `T-ID` | Giữ | Purpose | Approach | Camera / Focal / Transition | Nội dung & Ý đồ (`06_COMIC_PAGE_DIRECTION`) | Cue `06b` |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- | :--- |
| `SC-11-KF01` | `OPEN` | 8 s | `ESTABLISH` | `A` | **WS** · `establishing-push` · neo: Ô tô đường Lạng Sơn & picnic đồi cỏ · *dissolve 0.55s* | Ô tô Tân trên đường Lạng Sơn, bà Hội áo dài nâu ngủ gật cạnh Huyền áo dài lụa xanh ngọc ôm eo tóc uốn sóng son đỏ, Tân vét trắng lái xe; picnic đồi cỏ Tam Thanh khăn trải cỏ, đồ hộp, chai... | `ASC-11-01` |
| `SC-11-KF02` | `T212.006` | 4 s* | `TURN` | `A` | **MS** · `profile-drift` · neo: Khăn choàng vai bà Hội · *dissolve 0.35s* | [+] Đường núi quanh co, bà Hội ngủ gật tựa kính; tiền cảnh vô lăng Tân lọt mép phải, ánh mắt Huyền nhìn lướt gương chiếu hậu. | `ASC-11-02` |
| `SC-11-KF03` | `T213.002.04` | 4 s* | `TURN` | `A` | **MS** · `quiet-hold` · neo: Bàn tay Huyền giữ tóc / mắt xa · *dissolve 0.35s* | [+] Bên phiến đá nhìn xuống thung lũng mờ nắng; Tân đứng sát lệch nửa bước không nhìn cảnh — chỉ nhìn nghiêng Huyền. | `ASC-11-03` |
| `SC-11-KF04` | `T213.02.03` | 3–5 s* | `PAYOFF` | `A` | **WS** · `pull-back` · neo: Bóng hai người trên đá / bà Hội xa · *dissolve 0.45s* | Bóng hai người trên hòn đá, bà Hội vẫn ngủ xa dưới gốc cây, ô tô đỗ bên đường thuộc địa **Đạo diễn:** Tỉ lệ xa cho thấy sự vắng mặt của người giữ cửa; tuyệt đối không đặc tả nụ hôn lộ. | `ASC-11-04` |
| `SC-11-KF05` | `T215.02.01` | 3,5 s* | `WITHHOLD` | `A` | **CU** · `profile-drift` · neo: Ánh mắt chạm trong gương chiếu hậu · *dissolve 0.35s* | [+] Chiều xuống xe về Hà Nội; mặt Huyền yên lặng sau cửa kính, tia nhìn Tân cắt trong gương xe (withhold bà Hội vô tư hậu cảnh). | `ASC-11-05` |
| `SC-11-KF06` | `T215.02.04` | 3–5 s* | `WITHHOLD` | `A` | **MS** · `quiet-hold` · neo: Xe đỗ dưới cây gạo / kính hơi nước · *dissolve 0.55s* | Montage nhiều đêm ô tô đỗ bên vệ đường thuộc địa cách Hà Nội năm cây số, cánh đồng mênh mông, cây gạo đứng lặng dưới trăng, trong xe đèn nhỏ xanh mờ, cửa kính phủ hơi nước, bóng hai người... | `ASC-11-06` |
| `SC-11-KF07` | `T216.002` | 4 s* | `EVIDENCE` | `A` | **CU** · `macro-push` · neo: Vệt son đỏ trên ve áo vét trắng · *dissolve 0.45s* | [+] Macro vật chứng (zoom ≤ 1.12) dưới đèn xanh xe yếu: dấu son in trên vải trắng nói hết mà không cần hình ảnh thân mật trực diện. | `ASC-11-07` |
| `SC-11-KF08` | `T219.01.03` | 4 s* | `TURN` | `A` | **MS** · `quiet-hold` · neo: Hai bóng lặng sau kính mờ · *dissolve 0.45s* | [+] Lời hứa 'đi Pháp' không ngày tháng: khung ngoài kính xe mờ hơi nước, bóng Huyền nghiêng chờ, bóng Tân thẳng lưng tách nhẹ. | `ASC-11-08` |
| `SC-11-KF09` | `T219.02.05` | 5 s | `TURN` | `A` | **MS** · `profile-drift` · neo: Đèn xanh tắt / son phai bên kính · *dissolve 0.45s* | Ánh đèn xanh trong xe tắt. Huyền ngồi bên cửa kính, mái tóc hơi rối, màu son phai. Tân khởi động xe. Chiếc ô tô rời cây gạo, chạy về phía Hà Nội **Đạo diễn:** Ánh xám rạng sáng chiếu vào ... | `ASC-11-09` |
| `SC-11-KF10` | `T220.03.901` | 3–5 s* | `PAYOFF` | `A` | **WS** · `pull-back` · neo: Cổng nhà Kim đóng / xe khuất xa · *dissolve 0.55s* | Cổng nhà Kim đóng kín, ô tô Tân khuất dần trên con đường vắng, trời sáng dần **Đạo diễn:** Hai thế giới khép kín trở lại: ngôi nhà không biết gì, con đường trống dần sáng. | `ASC-11-10` |

### `SC-12` — Người chồng đã biết (`T222.01.901–T241.06.03` · `42` câu · `8` KF)

| Shot / KF | Neo `T-ID` | Giữ | Purpose | Approach | Camera / Focal / Transition | Nội dung & Ý đồ (`06_COMIC_PAGE_DIRECTION`) | Cue `06b` |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- | :--- |
| `SC-12-KF01` | `OPEN` | 6 s | `ESTABLISH` | `A` | **WS** · `establishing-push` · neo: Phòng khách vắng / Kim khoanh tay · *dissolve 0.55s* | Phòng khách nhà Kim buổi chiều vắng người hầu, Kim vét xám khoanh tay đứng nghiêm, Huyền áo dài đứng đối diện **Đạo diễn:** **`[NO-HUMOR ZONE]`:** vắng toàn bộ người hầu; khoảng gạch rộng... | `ASC-12-01` |
| `SC-12-KF02` | `T230.005` | 4,5 s* | `TURN` | `A` | **MS** · `profile-drift` · neo: Mặt Huyền tái trong bóng đứng Kim · *dissolve 0.35s* | [+] Kim đứng cao một chút nghiêng bóng qua mặt bàn, đếm từng giờ/địa điểm (Paul Bert, Hàng Đậu); Huyền nhỏ lại bên ghế. | `ASC-12-02` |
| `SC-12-KF03` | `T232` | 3,5 s* | `TURN` | `A` | **CU** · `quiet-hold` · neo: Đôi mắt thẳng cuối cùng của Huyền · *dissolve 0.35s* | [+] Góc thấp nhẹ giữ phẩm giá khi Huyền phản đòn bằng chính sự thật Kim kéo ghế; không gào, môi mím lạnh. | `ASC-12-03` |
| `SC-12-KF04` | `T233` | 3–5 s* | `WITHHOLD` | `A` | **MS** · `profile-drift` · neo: Huyền tái trên giường / Kim viết chì · *dissolve 0.45s* | Phòng ngủ nhà Kim, Huyền nằm trên giường mặt tái, Kim ngồi cạnh viết bút chì trên giấy kê bìa sách **Đạo diễn:** Withhold cảnh đánh: cắt thẳng sang hậu quả lạnh ngắt và tiếng bút chì sắc. | `ASC-12-04` |
| `SC-12-KF05` | `T236` | 4,5 s* | `PAYOFF` | `A` | **WS** · `pull-back` · neo: Huyền quỳ xuống giữa phòng lớn · *dissolve 0.45s* | [+] Góc hơi cao tạo cảm giác áp chế, giữ xa không soi mặt méo khóc; ánh sáng lạnh chia ngang sàn gạch. | `ASC-12-05` |
| `SC-12-KF06` | `T237.01.02` | 3–5 s* | `TURN` | `A` | **MS** · `profile-drift` · neo: Đẩy tờ giấy viết chì qua bàn · *dissolve 0.45s* | Kim ngồi bàn chỉ ghế đối diện, đẩy tờ giấy viết chì về phía Huyền, Huyền khép nép ngồi xuống **Đạo diễn:** Kim ngồi thế trên chỉ ghế đối diện; tờ giấy trắng trở thành bản án. | `ASC-12-06` |
| `SC-12-KF07` | `T241.05.03` | 5 s* | `EVIDENCE` | `A` | **CU** · `macro-push` · neo: Bàn tay run chép giấy & điểm chỉ · *dissolve 0.45s* | [+] Macro vật chứng (zoom ≤ 1.12): ngòi bút chì viết giấy trắng kê bìa sách, dấu tay điểm chỉ cạnh chữ ký (không chữ đọc được). | `ASC-12-07` |
| `SC-12-KF08` | `T241.05.05` | 3–5 s* | `PAYOFF` | `A` | **WS** · `pull-back` · neo: Kim bước ra / cửa phòng khép · *dissolve 0.55s* | Kim cất giấy vào túi áo bước ra, Huyền nằm trùm chăn trên giường, cửa phòng khép **Đạo diễn:** Huyền trùm chăn bé nhỏ góc giường, cửa đóng khóa 10 ngày câm lặng. | `ASC-12-08` |

### `SC-13` — Người tình không muốn cưới (`T242–T247.05.03` · `86` câu · `12` KF)

| Shot / KF | Neo `T-ID` | Giữ | Purpose | Approach | Camera / Focal / Transition | Nội dung & Ý đồ (`06_COMIC_PAGE_DIRECTION`) | Cue `06b` |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- | :--- |
| `SC-13-KF01` | `OPEN` | 6 s | `ESTABLISH` | `A` | **WS** · `establishing-push` · neo: Xó bếp đêm & bát cơm cùng người hầu · *dissolve 0.55s* | Xó bếp nhà Kim, Huyền ăn cơm cùng vú già thằng xe, giường riêng, Kim về khuya đập cửa **Đạo diễn:** Đổi hẳn ánh sáng tối hẹp so với phòng khách cũ; Huyền áo nâu tóc búi chờ cửa 4h sáng. | `ASC-13-01` |
| `SC-13-KF02` | `T242.01.02` | 4,5 s* | `PAYOFF` | `A` | **WS** · `pull-back` · neo: Huyền bước vội khỏi cổng nhà cha · *dissolve 0.45s* | [+] Cha quay lưng lườm sau hiên, mẹ khuất trong tối, người chị đứng rìa bếp — Huyền rời đi như người trốn. | `ASC-13-02` |
| `SC-13-KF03` | `T242.025` | 6 s | `TURN` | `A` | **WS** · `establishing-push` · neo: Biệt thự Tân & violon cột cẩm thạch · *dissolve 0.55s* | Biệt thự Tân buổi xế chiều, xe hơi trong nhà chứa xe, hoa hồng hàng rào, đèn điện khe cửa, Tân tựa cột cẩm thạch kéo violon **Đạo diễn:** Tương phản cay đắng: đá cẩm thạch sáng và tiếng đ... | `ASC-13-03` |
| `SC-13-KF04` | `T242.04` | 4 s* | `TURN` | `A` | **MS** · `profile-drift` · neo: Huyền ngồi bếp chờ 4h sáng · *dissolve 0.35s* | [+] Đèn dầu lạc nhỏ cạnh chậu thau nước rửa mặt và đôi guốc Kim vứt lệch; bóng dài hắt tường bếp ám khói. | `ASC-13-04` |
| `SC-13-KF05` | `T242.07.03` | 4 s* | `TURN` | `A` | **MS** · `profile-drift` · neo: Cột cẩm thạch chia đôi Tân và Huyền · *dissolve 0.35s* | [+] Khung kiến trúc sang trọng tách hai người: Tân vẫn đứng gần cây đàn thoải mái, Huyền cứng người như khách lạ. | `ASC-13-05` |
| `SC-13-KF06` | `T244.03` | 4,5 s* | `EVIDENCE` | `A` | **CU** · `macro-push` · neo: Hai nhẫn kim cương trong lòng bàn tay · *dissolve 0.45s* | [+] Macro vật chứng (zoom ≤ 1.12): hai mặt nhẫn sáng lạnh cạnh hóa đơn nhận thực — biểu tượng mua đứt tình cảm. | `ASC-13-06` |
| `SC-13-KF07` | `T245.01` | 5 s | `TURN` | `A` | **MS** · `profile-drift` · neo: Tờ nhật trình xé nát dưới đèn dầu · *dissolve 0.45s* | Phòng xó bếp đèn dầu, Huyền mở tờ nhật trình thấy ảnh Tân thi sắc đẹp Sài Gòn, xé nát tờ báo **Đạo diễn:** Huyền áo nâu trong xó bếp đọc tin Tân dự thi sắc đẹp Sài Gòn — xé vụn không cần ... | `ASC-13-07` |
| `SC-13-KF08` | `T245.01` | 4 s* | `PAYOFF` | `A` | **MS** · `pull-back` · neo: Nhẫn rơi nền gạch / Huyền không ngoảnh · *dissolve 0.45s* | [+] Tân đứng sau khung cửa cẩm thạch mờ, hai mảnh giấy xé và đôi nhẫn lăn lấp lánh tiền cảnh; lưng Huyền thẳng ra cửa. | `ASC-13-08` |
| `SC-13-KF09` | `T247.01.03` | 4 s* | `TURN` | `A` | **CU** · `quiet-hold` · neo: Lá thư để lại trên bàn nhà Kim · *dissolve 0.45s* | [+] Phòng ngủ vắng, lá thư gấp gọn nằm cạnh bình hoa héo — câu từ biệt nhẹ tênh 'coi như đã chết'. | `ASC-13-09` |
| `SC-13-KF10` | `T247.02.03` | 4 s* | `EVIDENCE` | `A` | **CU** · `macro-push` · neo: Va ly nhỏ: áo trắng, giày mòn, vở · *dissolve 0.45s* | [+] Vật chứng mở/đóng toàn phim xếp gọn trong va ly cũ; khóa sự liên tục của Huyền trước khi lên tàu. | `ASC-13-10` |
| `SC-13-KF11` | `T247.02.08` | 3–5 s* | `PAYOFF` | `A` | **MS** · `pull-back` · neo: Huyền co ro toa hạng tư rời ga · *dissolve 0.55s (J-cut Sài Gòn mưa)* | Tàu tốc hành đi Nam rời ga, Huyền ôm va ly nhỏ cạnh cửa sổ toa hạng tư, Hà Nội lùi sau **Đạo diễn:** Áo măng tô, va ly nhỏ cạnh chân; cả sân ga ôm nhau tiễn, riêng ô cửa sổ Huyền trống kh... | `ASC-13-11` |
| `SC-13-KF12` | `T247.05.03` | 4,5 s* | `TURN` | `A` | **WS** · `establishing-push` · neo: Huyền nhỏ giữa ga Sài Gòn xa lạ · *dissolve 0.55s* | [+] Dòng người Nam Bộ đông đặc lướt mờ tiền cảnh; Huyền cầm va ly nhỏ đứng sững trước phố rộng không biển chỉ đường. | `ASC-13-12` |

### `SC-14` — Đáy bể mò kim (`T248–T252.09` · `47` câu · `9` KF)

| Shot / KF | Neo `T-ID` | Giữ | Purpose | Approach | Camera / Focal / Transition | Nội dung & Ý đồ (`06_COMIC_PAGE_DIRECTION`) | Cue `06b` |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- | :--- |
| `SC-14-KF01` | `OPEN` | 3–5 s* | `ESTABLISH` | `A` | **WS** · `establishing-push` · neo: Sài Gòn → Angkor → Nam Vang ướt mưa · *dissolve 0.55s* | Montage đuổi theo Tân: Sài Gòn, Angkor, Nam Vang, quay về Sài Gòn; va ly nhỏ, túi tiền nhẹ dần; mưa Sài Gòn, phố đèn vàng **Đạo diễn:** **`[NO-HUMOR ZONE]`:** montage lạnh mệt, phản chiếu... | `ASC-14-01` |
| `SC-14-KF02` | `T248.005` | 4,5 s* | `TURN` | `A` | **MS** · `profile-drift` · neo: Cổng khách sạn Nam Vang đóng lại · *dissolve 0.45s* | [+] Dưới nắng ẩm khác hẳn Hà Nội, Huyền ôm va ly nhỏ nghe bồi lắc đầu; bóng hành lang sâu vô tận. | `ASC-14-02` |
| `SC-14-KF03` | `T248.01c` | 4 s* | `EVIDENCE` | `A` | **CU** · `macro-push` · neo: Vài đồng xu lẻ trong tay Huyền · *dissolve 0.35s* | [+] Macro vật chứng (zoom ≤ 1.12): túi vải rỗng đặt cạnh hai bữa ăn lẻ — chặn đứng giấc mơ sang Vọng Các. | `ASC-14-03` |
| `SC-14-KF04` | `T248.02d` | 4 s* | `TURN` | `A` | **WS** · `profile-drift` · neo: Ánh mắt xì xào từ quầy khách sạn · *dissolve 0.35s* | [+] Huyền ngồi góc sảnh tối, tiền cảnh lưng ông chủ và bồi quay đầu liếc nhìn — tòa án xã hội đổi nơi. | `ASC-14-04` |
| `SC-14-KF05` | `T249.05` | 4 s* | `TURN` | `A` | **MS** · `profile-drift` · neo: Chủ KS đứng chắn khung cửa phòng · *dissolve 0.35s* | [+] Người đàn ông Nam Bộ tươi cười giả vờ nắm chốt cửa, che mất lối ra sáng phía hành lang. | `ASC-14-05` |
| `SC-14-KF06` | `T250.01` | 5 s* | `WITHHOLD` | `A` | **WS** · `quiet-hold` · neo: Cửa phòng khách sạn khép tối (withhold) · *dissolve 0.45s* | [+] **Withhold tuyệt đối:** không hình khách Bạc Liêu hành động; chỉ cánh cửa gỗ khép, vệt đèn vàng hành lang ướt dưới khe. | `ASC-14-06` |
| `SC-14-KF07` | `T250.03` | 5 s* | `EVIDENCE` | `A` | **CU** · `macro-push` · neo: Tập giấy bạc nằm dưới mép gối · *dissolve 0.45s* | [+] Đối chiếu trực tiếp `SC-13`: lần trước ném trả kim cương, lần này bàn tay Huyền chạm mép tiền bất động không dám ném. | `ASC-14-07` |
| `SC-14-KF08` | `T251.04` | 4 s* | `TURN` | `A` | **MS** · `profile-drift` · neo: Bảng lịch xé / bóng cửa sổ Sài Gòn · *dissolve 0.45s* | [+] Một tháng Nam Kỳ nén qua góc phòng cố định, ánh sáng đổi sáng–tối, tập tiền dày lên rồi mỏng đi. | `ASC-14-08` |
| `SC-14-KF09` | `T252.09` | 5 s* | `TURN` | `A` | **CU** · `quiet-hold` · neo: Mắt khô lạnh ở lần thứ ba · *dissolve 0.55s* | [+] Huyền ngồi quay lưng về giường nhìn thẳng khoảng tối cửa sổ — không khóc nữa, biến đổi nặng hơn nước mắt. | `ASC-14-09` |

### `SC-15` — Về Bắc (`T260–T260.34` · `35` câu · `9` KF)

| Shot / KF | Neo `T-ID` | Giữ | Purpose | Approach | Camera / Focal / Transition | Nội dung & Ý đồ (`06_COMIC_PAGE_DIRECTION`) | Cue `06b` |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- | :--- |
| `SC-15-KF01` | `OPEN` | 3–5 s* | `ESTABLISH` | `A` | **WS** · `establishing-push` · neo: Tàu đêm về Bắc / Hà Nội hiện ra · *dissolve 0.55s* | Tàu về Bắc, Hà Nội hiện ra, Huyền mang va ly nhỏ trở về phố cũ. Hình ảnh chỉ minh họa lời kể **Đạo diễn:** Ghi đè câu 'minh họa lời kể' cũ: giữ không khí xa lạ giữa thành phố quen khi Huy... | `ASC-15-01` |
| `SC-15-KF02` | `T260.01` | 4 s* | `TURN` | `A` | **CU** · `quiet-hold` · neo: Tờ tin ngắn / bóng tàu biển xa · *dissolve 0.45s* | [+] Tân sang Pháp — chỉ một khoảng trời xám trên mặt nước hoặc tin báo gấp gọn; Huyền không hiện mặt bi lụy. | `ASC-15-02` |
| `SC-15-KF03` | `T260.04` | 4,5 s* | `TURN` | `A` | **MS** · `profile-drift` · neo: Huyền nép góc toa tàu đêm về Bắc · *dissolve 0.45s* | [+] Ngược hướng `SC-13`: đèn toa vàng yếu hắt bên mặt mệt mỏi, va ly nhỏ sát chân, đồng ruộng tối trôi ngoài kính. | `ASC-15-03` |
| `SC-15-KF04` | `T260.09` | 4,5 s* | `TURN` | `A` | **WS** · `establishing-push` · neo: Hà Nội đông đúc nhưng xa lạ · *dissolve 0.55s* | [+] Xe kéo và phố cũ lướt mờ tiền cảnh; Huyền đứng bất động giữa dòng người như người ngoại quốc về quê. | `ASC-15-04` |
| `SC-15-KF05` | `T260.14` | 4 s* | `TURN` | `A` | **WS** · `memory-pull` · neo: Ký ức cửa nhà chồng & xó bếp tối · *dissolve 0.55s* | [+] Hồi tưởng nhạt màu: hành lang nhà Kim lạnh im, ghế riêng dưới xó bếp, bóng chồng đi qua không nhìn. | `ASC-15-05` |
| `SC-15-KF06` | `T260.18` | 4 s* | `TURN` | `A` | **WS** · `memory-pull` · neo: Ký ức cổng nhà cha mẹ đóng kín · *dissolve 0.55s* | [+] Bức tường cổng quen thuộc nhìn từ ngoài phố, bàn tay cha mẹ khuất sau bóng râm không mở cửa. | `ASC-15-06` |
| `SC-15-KF07` | `T260.24` | 4,5 s* | `PAYOFF` | `A` | **MS** · `pull-back` · neo: Huyền đứng trước ngã ba chiều tối · *dissolve 0.45s* | [+] Không gõ cả hai cửa; bóng đèn phố vừa bật lên kéo bóng cô đổ dài về phía con phố đèn đỏ bên kia. | `ASC-15-07` |
| `SC-15-KF08` | `T260.26` | 4,5 s* | `TURN` | `A` | **WS** · `profile-drift` · neo: Bà ấm áo đen mở cửa phố đèn đỏ · *dissolve 0.55s* | [+] Bà chủ to béo **áo đen** đứng khung cửa ánh đỏ ấm giả tạo; Huyền bước vào mang theo va ly nhỏ. | `ASC-15-08` |
| `SC-15-KF09` | `T260.33` | 5 s* | `TURN` | `A` | **MS** · `quiet-hold` · neo: Khớp lại căn phòng đèn dầu héo hắt · *dissolve 0.7s* | [+] Cắt nối mượt từ dĩ vãng về hiện tại `SC-16`: hai chai bia cạn, quyển vở bên gối, đèn dầu chớp yếu. | `ASC-15-09` |

### `SC-16` — Quyển vở (`T300.901–T306.05` · `17` câu · `5` KF)

| Shot / KF | Neo `T-ID` | Giữ | Purpose | Approach | Camera / Focal / Transition | Nội dung & Ý đồ (`06_COMIC_PAGE_DIRECTION`) | Cue `06b` |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- | :--- |
| `SC-16-KF01` | `OPEN` | 3–5 s* | `ESTABLISH` | `A` | **WS** · `establishing-push` · neo: Phòng đèn đỏ khuya / hai chai bia cạn · *dissolve 0.55s* | Phòng đèn đỏ Hà Nội đêm khuya, Huyền bỏ quyển vở xuống cạnh gối, rót nước uống, hai chai bia cạn, đèn dầu héo hắt, Quý và người dẫn ngồi lặng **Đạo diễn:** **`[NO-HUMOR ZONE]`:** khép vòn... | `ASC-16-01` |
| `SC-16-KF02` | `T302.01` | 4,5 s* | `TURN` | `A` | **CU** · `quiet-hold` · neo: Bàn tay Tôi khép quyển vở lại · *dissolve 0.45s* | [+] Khoảng lặng sau câu chuyện: không ai nhìn ai, bìa vở sờn nằm giữa ba người như vật sống. | `ASC-16-02` |
| `SC-16-KF03` | `T303.01` | 4 s* | `TURN` | `A` | **MS** · `profile-drift` · neo: Khói thuốc lào & hai người lặng nghe · *dissolve 0.35s* | [+] Đèn dầu yếu cắt rõ gờ mặt người kể và vẻ sững im của Quý đối diện; Huyền lùi nhẹ vào bóng. | `ASC-16-03` |
| `SC-16-KF04` | `T306.025` | 5 s* | `EVIDENCE` | `A` | **CU** · `macro-push` · neo: Va ly nhỏ dưới gầm giường tối · *dissolve 0.45s* | [+] Ánh đèn hắt nhẹ hé áo trắng ngả màu, đôi giày mòn gót, khăn tay rỗng — bộ vật chứng đóng vòng cuộc đời. | `ASC-16-04` |
| `SC-16-KF05` | `T306.05` | 4,5 s* | `TURN` | `A` | **MS** · `quiet-hold` · neo: Quyển vở đặt giữa ba người tĩnh lặng · *dissolve 0.45s* | [+] Góc hơi cao nhìn xuống mặt bàn nhỏ: chỉ quyển vở và hai chai bia cạn giữa ánh sáng hẹp. | `ASC-16-05` |

### `SC-17` — Công bố (`T320–T327.01` · `12` câu · `4` KF)

| Shot / KF | Neo `T-ID` | Giữ | Purpose | Approach | Camera / Focal / Transition | Nội dung & Ý đồ (`06_COMIC_PAGE_DIRECTION`) | Cue `06b` |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- | :--- |
| `SC-17-KF01` | `OPEN` | 3–5 s* | `TURN` | `A` | **MS** · `profile-drift` · neo: Tôi cầm quyển vở / Huyền nhìn theo · *dissolve 0.45s* | Người dẫn cầm quyển vở sang chỗ mình nằm, Huyền nhìn theo, Quý cầm quyển vở ngắm nghía **Đạo diễn:** Quyền sở hữu câu chuyện đổi tay trong khung chật; Quý đứng rìa bóng. | `ASC-17-01` |
| `SC-17-KF02` | `T324.01` | 4 s* | `TURN` | `A` | **MS** · `profile-drift` · neo: Người kể giải thích lý do chỉ giữ chặng đầu · *dissolve 0.35s* | [+] Khung qua vai Huyền đang lắng nghe; ánh mắt cô từ dè chừng dần sáng ra khi hiểu ý định không mua vui. | `ASC-17-02` |
| `SC-17-KF03` | `T325` | 4 s* | `TURN` | `A` | **CU** · `quiet-hold` · neo: Ánh mắt Huyền buông nhẹ nỗi phiền · *dissolve 0.35s* | [+] Lần hiếm hoi khuôn mặt Huyền bớt phòng thủ: đẹp dịu, mắt khô thẳng, đặt tay buông khỏi gáy vở. | `ASC-17-03` |
| `SC-17-KF04` | `T327.01` | 5 s* | `TURN` | `A` | **CU** · `quiet-hold` · neo: Gương mặt Quý khác hẳn đầu đêm · *dissolve 0.45s* | [+] Đèn dầu hắt lạnh một bên mắt Quý — không còn si mê mơ màng, chỉ còn ánh nhìn xét nét đang nảy mầm. | `ASC-17-04` |

### `SC-18` — Quý bạc (`T332.901–T335.02` · `11` câu · `4` KF)

| Shot / KF | Neo `T-ID` | Giữ | Purpose | Approach | Camera / Focal / Transition | Nội dung & Ý đồ (`06_COMIC_PAGE_DIRECTION`) | Cue `06b` |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- | :--- |
| `SC-18-KF01` | `OPEN` | 3–5 s* | `ESTABLISH` | `A` | **WS** · `establishing-push` · neo: Phòng trống Huyền / mưa phùn 4h sáng · *dissolve 0.55s* | Huyền xuống nhà dưới sai pha nước, Quý và người dẫn còn lại, chuông đồng hồ bốn tiếng, mưa phùn gió bấc đêm khuya **Đạo diễn:** **`[NO-HUMOR ZONE]`:** Huyền vắng mặt hoàn toàn; chỉ hai ng... | `ASC-18-01` |
| `SC-18-KF02` | `T332.01` | 4,5 s* | `TURN` | `A` | **MS** · `quiet-hold` · neo: Chiếc ghế Huyền vừa rời đi trống không · *dissolve 0.45s* | [+] Bóng cửa sổ mưa phùn lạnh; hai chai bia và tàn đèn giữa bàn bên chiếc ghế trống làm vật chứng. | `ASC-18-02` |
| `SC-18-KF03` | `T334` | 4,5 s* | `TURN` | `A` | **CU** · `profile-drift` · neo: Mặt Quý khô khan nhìn xuống sàn · *dissolve 0.35s* | [+] Góc nghiêng tách Quý khỏi vùng sáng ấm đầu phim; vẻ lắc đầu nguội lạnh đối lập hoàn toàn `SC-01`. | `ASC-18-03` |
| `SC-18-KF04` | `T335.02` | 5 s* | `PAYOFF` | `A` | **CU** · `pull-back` · neo: Bàn tay phủi bụi chiếc mũ phớt đội lên · *dissolve 0.45s* | [+] Bookend mạnh nhất: mũ rơi ở `SC-01` nay được đội lại; túi áo che kín bài thơ 8 khổ đã chết. | `ASC-18-04` |

### `SC-19` — Nguyên văn (`T340–T343.15.901` · `16` câu · `5` KF)

| Shot / KF | Neo `T-ID` | Giữ | Purpose | Approach | Camera / Focal / Transition | Nội dung & Ý đồ (`06_COMIC_PAGE_DIRECTION`) | Cue `06b` |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- | :--- |
| `SC-19-KF01` | `OPEN` | 3–5 s* | `TURN` | `A` | **MS** · `quiet-hold` · neo: Quý đứng đắn hỏi / đèn dầu thấp · *dissolve 0.45s* | Quý đứng đắn hỏi, người dẫn cầm quyển vở, đèn dầu thấp **Đạo diễn:** **`[NO-HUMOR ZONE]`:** quyển vở khép giữa bàn, mặt Quý căng giữ vẻ đạo mạo. | `ASC-19-01` |
| `SC-19-KF02` | `T343.003` | 4 s* | `TURN` | `A` | **MS** · `profile-drift` · neo: Người kể đặt tay lên vở không nhắm mắt · *dissolve 0.35s* | [+] Ánh mắt thẳng vững của người kể đối lập dáng né tránh của Quý sau câu hỏi 'tả chân xác thịt'. | `ASC-19-02` |
| `SC-19-KF03` | `T343.005.01` | 3–5 s* | `TURN` | `A` | **WS** · `memory-pull` · neo: KS Sài Gòn → bóng phụ nữ trời rộng · *dissolve 0.7s* | Hình Huyền ngồi một mình bên cửa sổ khách sạn Sài Gòn. Chuyển chậm sang bóng một người phụ nữ đứng trước khoảng trời rộng, không thể hiện danh tính cụ thể **Đạo diễn:** Mở khoảng không th... | `ASC-19-03` |
| `SC-19-KF04` | `T343.13` | 5 s* | `TURN` | `A` | **WS** · `memory-pull` · neo: Huyền trong khung trời rộng (ẩn dụ bản lĩnh) · *dissolve 0.7s* | [+] Bóng phụ nữ đứng thẳng nhìn chân trời sáng sạch — tuyệt đối không vẽ diện mạo nhân vật hiện đại cụ thể. | `ASC-19-04` |
| `SC-19-KF05` | `T343.15.901` | 3–5 s* | `TURN` | `A` | **WS** · `quiet-hold` · neo: Bóng tan về KS sáng / rồi Hà Nội · *dissolve 0.7s* | Bóng người phụ nữ đứng trước khoảng trời rộng tan dần. Chuyển trở lại Huyền trong căn phòng khách sạn. Ngoài cửa sổ, Sài Gòn đã sáng **Đạo diễn:** Hạ nhịp từ tưởng tượng về căn phòng nhỏ ... | `ASC-19-05` |

### `SC-20` — Bình minh (`T346–T348.02` · `12` câu · `5` KF)

| Shot / KF | Neo `T-ID` | Giữ | Purpose | Approach | Camera / Focal / Transition | Nội dung & Ý đồ (`06_COMIC_PAGE_DIRECTION`) | Cue `06b` |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- | :--- |
| `SC-20-KF01` | `OPEN` | 3–5 s* | `ESTABLISH` | `A` | **WS** · `establishing-push` · neo: Bình minh Hà Nội / đèn đỏ đã tắt · *dissolve 0.55s* | Bình minh Hà Nội, phố thức dậy, ngôi nhà phố đèn đỏ tắt đèn, người dẫn cầm quyển vở nhìn xuống phố **Đạo diễn:** Đối lập sạch sẽ với cả đêm dài: xe kéo sớm, nhà đèn đỏ lặng ngắt, tôi ôm v... | `ASC-20-01` |
| `SC-20-KF02` | `T346.01.901` | 4,5 s* | `TURN` | `A` | **MS** · `profile-drift` · neo: Ánh đèn đỏ tắt trước cửa sổ sáng · *dissolve 0.45s* | [+] Mở rèm ra phố sớm: đối chiếu trực tiếp ánh đèn đỏ mở khung `SC-01`, nay nguội lạnh vô can. | `ASC-20-02` |
| `SC-20-KF03` | `T346.02` | 4 s* | `EVIDENCE` | `A` | **CU** · `macro-push` · neo: Quyển vở mỏng trên tay dưới nắng sớm · *dissolve 0.45s* | [+] Gáy vở sờn dưới ánh bình minh xanh trong — gói cả một đời người trong vật rất nhỏ. | `ASC-20-03` |
| `SC-20-KF04` | `T347.04` | 5 s* | `PAYOFF` | `A` | **WS** · `pull-back` · neo: Phố bình minh rộng dần, không ai phán xét · *dissolve 0.55s* | [+] Máy lùi chậm qua mái nhà cổ và người qua đường sớm; câu hỏi mở để lại trên khoảng không thoáng. | `ASC-20-04` |
| `SC-20-KF05` | `T348.02` | 4,5 s* | `BOOKEND` | `B` | **MS** · `quiet-hold` · neo: Màn tối dịu ghi nguồn / chờ Epilogue · *crossfade 0.8s → Epilogue* | [+] Giữ khung sạch tĩnh đọc câu bookend `T348.01` và ghi nguồn `T348.02`; **không đặt thẻ credits cũ `UI-922` ở đây**. | `ASC-20-05` |

## 3. Storyboard Đoạn kết (`Epilogue`, `43,1 s` — Lật ngược một khuôn mặt)

| Shot | Mốc | Purpose | Approach | Hình ảnh & Căn landmark | Camera / Chuyển cảnh | Chữ trên hình (nguyên văn) | Cue `06b` |
| :--- | :--- | :--- | :---: | :--- | :--- | :--- | :--- |
| `END-01` | `0,0–6,0s` | `BOOKEND` | `C+B` | **Hiện tại.** Huyền áo sẫm ôm nhật ký, nền phố bình minh, bụi sáng | `ending-hold` neo mắt; `crossfade 0,8s` từ `SC-20` | `HIỆN TẠI` / “Cuốn nhật ký còn ở đây.” | `A_END-01` |
| `END-02` | `6,0–7,5s` | `EVIDENCE` | `A` | Insert: tay đóng cuốn nhật ký | Pan chậm, `dissolve 0,55s` hai đầu | — | `A_END-02` |
| `END-03` | `7,5–13,5s` | `TURN` | `C+B` | **Phố đèn đỏ.** Cận áo đỏ, phố đèn lồng, bokeh đỏ, sáng nhấp nháy | Pull-back neo mắt | `PHỐ ĐÈN ĐỎ` / “Tên thật nằm trong sổ nợ.” | `A_END-03` |
| `END-04` | `13,5–15,0s` | `EVIDENCE` | `A` | Insert: sổ nợ | Pan ngược hướng `END-02` | — | `A_END-04` |
| `END-05` | `15,0–21,0s` | `TURN` | `C+B` | **Lấy chồng.** Áo gấm đỏ rượu, dây chuyền vàng, cổng cưới, bokeh nến | Push-in chậm, flicker nến nhẹ | `LẤY CHỒNG` / “Đám cưới không chú rể.” | `A_END-05` |
| `END-06` | `21,0–22,5s` | `EVIDENCE` | `A` | Insert: nhẫn cưới cạnh hoa héo | Tĩnh, zoom rất chậm (`≤ 1.04`) | — | `A_END-06` |
| `END-07` | `22,5–28,5s` | `TURN` | `C+B` | **Tân thời.** Áo hồng, nền phố mưa/quán, bokeh quán | Pull-back chậm | `TÂN THỜI` / “Người chịu nghe đã đến.” | `A_END-07` |
| `END-08` | `28,5–30,0s` | `EVIDENCE` | `A` | Insert: tay vịn ghế | Pan chậm | — | `A_END-08` |
| `END-09` | `30,0–37,5s` | `PAYOFF` | `C+B` | **Áo trắng.** Học trò ôm sách, sân trường nắng, vệt nắng lá (lâu nhất) | Push-in chậm nhất (`≤ 1.05`) | `ÁO TRẮNG` / “Câu hỏi mẹ không trả lời.” | `A_END-09` |
| `END-10` | `37,5–43,1s` | `BOOKEND` | `B` | Fade đen `1,4s` (`37,5–38,9s`) → màn đen tĩnh (`38,9–43,1s`) | Tĩnh tuyệt đối | “Đừng kết tội em khi chưa đọc hết.” → `LÀM ĐĨ · Vũ Trọng Phụng · 1936–1939` | `A_END-10` *(im `1 s` trước chữ)* |

## 4. Tự kiểm chứng & Bước tiếp theo

- **Khớp 100% chuỗi tài liệu:** `21/21` cảnh + `Epilogue` · `790/790` `T-ID` · `166` `KF` + `10` `END` · toàn bộ mã cue `A<sc>-nn` liên kết 1:1 tới [06b_AUDIO_DESIGN.md](06b_AUDIO_DESIGN.md).
- **Việc cần làm sau khi đủ asset & giọng:** (1) Retime theo `durations.json` thật; (2) Render preview khung từng `KF` & trang review HTML; (3) Chạy Timeline Realization Audit (`cinematic-presentation.md §8`) trước khi build bản preview dài.
