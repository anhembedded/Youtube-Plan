# 05b — Hồ sơ Sản xuất Giọng đọc · Làm Đĩ (Single-Stream · Audio Tags)

- **Video:** Làm Đĩ (`lam-di-vu-trong-phung`), bản dài 16:9, tiếng Việt
- **Ngày cập nhật:** 2026-12-22 (đạo diễn lại toàn bộ theo phân tích cảnh, skill direct-voice-acting mới)
- **Trạng thái:** 🟡 Rev 4 đạo diễn lại SC-01..64, chờ owner duyệt. **Chưa sinh âm thanh full batch**; chi tiền tạo giọng cần owner duyệt.
- **Kịch bản đối chiếu:** [05_SCRIPT.md](05_SCRIPT.md) Rev 3, đồng bộ 1:1 mọi `T-ID` (`T001–T232`)
- **Nhật ký meme:** chưa làm (chờ Owner xác nhận miễn trừ `MF-nn` tại `HG-1`)

---

## 1. Cấu hình giọng

- **Kiểu kể:** K2, nhiều giọng, mỗi vai một giọng khóa cho cả tập (rules/01 §4).
- **Model:** `eleven_v4`, `language_code="vi"`, mỗi câu một tệp (D-212).
- **Phương thức sinh audio:** `Scratch A/B / Audition (≤ 10 take)` → MCP `creative_generate_speech` (giảm `50%` launch discount). `Spike SC-01..07 (33 câu)` / `Full batch (232 câu)` → **Python REST API + Request Stitching** (`previous_text`/`next_text` cùng vai/cùng cảnh) bằng [`.github/scripts/gen_elevenlabs_tts.py`](../../../../../../../.github/scripts/gen_elevenlabs_tts.py) với `--voice-map` [voices.json](voices.json) (mặc định xuất `mp3_44100_192`; nếu dùng `.wav` trong `§4` thì khai `--output-format` hoặc chuyển đổi `ffmpeg` sang PCM khi dựng).
- **Thông số đề xuất:** `stability=0.42`, `similarity_boost=0.78`; không gửi `style`, `speed`, SSML.
- **Audio Tags còn giữ: dryly, sober, measured, warmly. Tag minh họa cảm xúc bề mặt đã gỡ theo đạo diễn lại.
- **Voice ID:** đã chốt `4` vai cho spike `SC-01..07` (`2026-12-22`, lưu tại [voices.json](voices.json); **`NGƯỜI DẪN` chuyển sang `Minh Khoi – Natural Storyteller`** vì `Trọng Nhân` nghe quá chuyên nghiệp/mất tự nhiên); `8` vai còn lại chờ Owner chọn sau khi duyệt spike.

| Vai | Chất giọng cần tìm | Màu phụ đề | Voice ID |
| :--- | :--- | :--- | :--- |
| NGƯỜI DẪN | nam trẻ Bắc tự nhiên, kể như bạn thân, đúng tuổi bạn Quý (`128` câu) | trắng, nhấn vàng | `dav7nvaxqXX8sgyuguxt` |
| HUYỀN | nữ, trong trẻo ở đầu, khàn mệt về cuối (`49` câu) | hồng | `SlIbvAdjmZF2ISXRI3SJ` |
| QUÝ | nam, ngập ngừng (`7` câu) | xanh dương | `iR5k1BKfxyFKNJ628A79` |
| LƯU | nam trẻ, chân thành, nói nhỏ nhẹ (`6` câu) | xanh lá | Chưa chốt |
| KIM | nam, tự mãn, lạnh khi giận (`11` câu) | cam | Chưa chốt |
| TÂN | nam, ngọt, trơn tru (`7` câu) | tím | Chưa chốt |
| CHA HUYỀN | nam trung niên, gia trưởng (`5` câu) | nâu | Chưa chốt |
| MẸ HUYỀN | nữ trung niên, lễ giáo (`4` câu) | xám | `W1EobEchs73BviCXuqmA` |
| BÀ CHỦ | nữ, thực dụng, đanh mà ngọt (`5` câu) | đỏ | Chưa chốt |
| BẠN GÁI | nữ tân thời, lanh (`4` câu) | xanh ngọc | Chưa chốt |
| KHÁCH | vai phụ (nam trung niên, đạo mạo/rộn ràng) · `T103, T186, T187` | xám nhạt | Chưa chốt |
| NGƯỜI HẦU | vai phụ (nhỏ nhẹ, rụt rè) · `T136, T147, T169` | xám nhạt | Chưa chốt |

*(Tên giọng đã chốt cho spike `SC-01..07`: `NGƯỜI DẪN` = `Minh Khoi – Natural Storyteller`, `HUYỀN` = `Ngọc Huyền - Warm & Expressive Voice`, `QUÝ` = `Hoàng Sơn - Nhẹ nhàng & Ấm áp`, `MẸ HUYỀN` = `Ms Quin - ceo beauty pro`.)*

### 1b. Chỉ đạo tổng thể
Người dẫn là bạn học cũ của Quý: hóm, khô, thương người, giải nghĩa bối cảnh `1930` tự nhiên như đang kể cho bạn nghe chứ không giảng bài. Cười nảy ra từ tình huống giả đạo đức. **`T011` (`SC-03`)** là cú **phá bức tường thứ 4** (ngắt nhạc/tạp âm, giọng *close-mic dry*, *freeze frame*). Cảnh `20, 21, 42, 45, 56` là vùng không đùa (`[NO-HUMOR ZONE]`): giọng thẳng và chậm, không gắn thẻ cười. Nhạc không át lời.

---

## 2. Phát âm
- `Huyền`, `Quý`, `Lưu`, `Kim`, `Tân`: tên người, đọc đúng thanh điệu; nghe kiểm `Tân` ở cảnh `26` để không lẫn với “tân thời”.
- `Vũ Trọng Phụng`: đọc đủ ba tiếng, nghe kiểm ở `T009` và `T232`.
- `Sài Gòn`, `Hà Nội`, `Pháp`: địa danh chuẩn tiếng Việt.
- `Ai`: là đại từ, không đọc như “AI”.
- **Quy định phiên âm ngoại ngữ (`Owner chốt 2026-12-22`, `eleven_v4` VI):** không nhúng IPA `"/.../"` (`"/pa.ʁi/"` bị lỗi); mọi từ tiếng Anh, từ mượn và từ viết tắt ngoại ngữ trong TTS tiếng Việt **luôn dùng phiên âm tiếng Việt**:
  - `CV` (`T085`) → TTS **`xi-vi`** (đã nghe `1×` PASS với `Trọng Nhân`) → phụ đề `.srt` hiển thị **`CV`**.
  - `Paris` (`T041`) → TTS **`Pa-ri`** → phụ đề `.srt` hiển thị **`Paris`**.
  - `vest` (`T017`, `T085`) → TTS **`vét`** → phụ đề `.srt` hiển thị **`vest`**.
- **Kết quả nghe `1×` Scratch A/B cũ (`2026-12-22`, Rev 2):** `[dryly]`, `[thoughtful]`, `[warmly]`, `[chuckles]`, `[mischievously]`, `[sarcastic]` **PASS** bằng tai Owner — chỉ tham chiếu màu giọng, **không kế thừa `PASS`** cho `Rev 3`. Bộ `33` take spike `SC-01..07` hiện đã sinh bằng `4` giọng chốt tại [voices.json](voices.json) (`Minh Khoi – Natural Storyteller`, `Ngọc Huyền`, `Hoàng Sơn`, `Ms Quin`).

---

## 3. Ngắt nghỉ và chỉ đạo theo chặng
Khoảng nghỉ nằm ở `timeline.json`, không nằm trong tệp giọng. Mặc định `0,45 s` giữa câu, `0,85 s` cuối cảnh; riêng các điểm lắng then chốt: `T002` (`0,6 s`), `T010` (`0,6 s`, trước phá tường thứ 4), `T011` (`0,85 s`, sau phá tường thứ 4), `T094` (`1,4 s`), `T096` (`1,6 s`), `T142` (`1,2 s`), `T184` (`1,6 s`), `T217` (`1,5 s`).
- **Ước lượng thời lượng toàn tập (`AA-23`, quy đổi theo tốc độ đo thật spike `SC-01..07`):** `4.229` tiếng, `134,6` s nghỉ; đo thật `Minh Khôi` (`228,3` tiếng/phút) → **`~20,8` phút** (ở mốc kế hoạch `145` tiếng/phút là **`~31,4` phút**). Riêng spike `SC-01..07` (`T001–T033`) đã đo thật **`258,91 s` = `4:18,91`** (`240,56 s` VO + `18,35 s` nghỉ).

- **Mở khung (cảnh 01–02):** định vị Hà Nội `1930`, `Quý`, `"tôi"`, tác giả Vũ Trọng Phụng (`1936/1939`); gấp rồi hẫng; không spoil; L-cut chuyển sang hồi tưởng ở `T010`.
- **Chặng 1 (03–09):** phá bức tường thứ 4 ở `T011` (`[measured]`, *close-mic*); ấm và trêu nhẹ Quý (`T014–T015`); giàu hình/âm thanh ở `SC-04..08` (kim khâu khựng, tiếng then cửa lạch cạch, hơi trà nóng, đũa chùng xuống).
- **Chặng 2 (10–21):** tươi ở `10–12`, ấm chân thành ở `13–14`, âu lo ở `17–18`; ngắt đùa bằng `[sober]` ở `T082`; **`[NO-HUMOR ZONE]` ở `20–21`**.
- **Chặng 3 (22–41):** mỉa khô với Kim và Tân; dồn ở cảnh `32`; nghiêm từ cảnh `33`; rõ hành trình vào Sài Gòn (`39–41`).
- **Chặng 4 và kết (42–64):** **`[NO-HUMOR ZONE]` ở `42, 45, 56`**; châm biếm chỉ nhắm khách đạo đức giả ở `46`; nối rõ chuyển về Hà Nội (`47`); `52–59` chậm; mở khóa `T220` echo `T010`; `62–64` ấm, rõ.

### 3a. Bảng 5 yếu tố diễn xuất (`SC-01..07` Spike — `rules/03_STYLE_GUIDE.md §1`)

| Cụm | Acting Intent | Emotional State | Narrator Attitude | Cadence & Pauses | Emotional Transition |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `SC-01` (`T001–T004`) | Gài cú sững mở màn gặp lại Huyền | Gấp rồi hẫng | Điềm tĩnh, nghiêm | Nhịp nhanh `T001–T002`, lặng `0,6 s` trước `T003`, `[sober]` ở `T004` | Vui dạo phố → hẫng lạnh khi nhận ra Nàng Thơ |
| `SC-02` (`T005–T009`) | Đặt câu hỏi gốc & giới thiệu tác phẩm | Bàng hoàng / mệt | Tôn trọng nhân vật | Nhịp đối đáp vừa, rõ chữ `Vũ Trọng Phụng` ở `T009` | Căng thẳng phòng đèn đỏ → lắng mở cuốn vở |
| `SC-03` (`T010–T016`) | Phá tường thứ 4 (`T011`) + gài Quý si mê hình bóng | Ấm, tinh nghịch rồi chùng | Bạn thân cà khịa nhẹ | `T010` `[measured]` + `0,6 s` → `T011` *close-mic* + `0,85 s` → `T014–T015` tươi → `T016` trầm | Hiện tại → dừng thời gian → lớp học → cut đồng hồ quả lắc |
| `SC-04` (`T017–T020`) | Tả gia đình hai mặt & *Âu hóa nửa mùa* | Tò mò pha chua | Châm biếm khô (`deadpan`) | Đều, nhấn nhẹ `T017`/`T019`/`T020` `[dryly]` | Tĩnh lặng lớp học → nặng nề nhà ông phán |
| `SC-05` (`T021–T027`) | Khắc họa câu hỏi bị gạt qua bàn tay mẹ | Thật thà / nén lặng | Đồng cảm mẹ & con | Ngắt rõ trước `T023` (kim khựng), gọn sắc ở `T024`/`T026`, `T027` khô | Nắng êm → gắt đột ngột → lạnh sau cánh cửa buồng |
| `SC-06` (`T028–T030`) | Trêu “hội đồng bạn học” đoán mò | Tinh nghịch, hơi bối rối | Cà khịa nhẹ (`[dryly]`) | Nhanh hơn `SC-05`, **`T030` dùng `[dryly]` tránh rò tiếng cười** | Căng thẳng gia đình → xì xào sân trường → chùng về tối |
| `SC-07` (`T031–T033`) | Gợi nỗi thao thức cấm đoán (an toàn trước `SC-10`) | Trầm, nặng lòng | Bảo vệ, kiềm chế | Chậm, rõ; **`T031` khóa `[sober]`**, `T033` `[thoughtful]` | Cấm đùa hoàn toàn; giữ tuyệt đối không gợi dục |

---

## 4. Kịch bản giọng theo cảnh

### `SC-01` — Mở khung — gặp lại · `T001–T004`
- **Diễn xuất:** Vào ngay, rõ bối cảnh Hà Nội 1930, gấp rồi hẫng ở chữ “Huyền”.
- **Âm thanh / nhịp cảnh:** tiếng phố đêm xa; lặng 0,6 s trước T003.

**`T001`** (`NGƯỜI DẪN`) -> `voice/T001_narrator_sc01.wav`
```text
Hà Nội những năm một chín ba mươi, thời Pháp thuộc. Đêm ấy trời lạnh, Quý — cậu bạn học cũ hay làm thơ của tôi — cứ nằng nặc rủ tôi đi cho biết cái xóm đèn đỏ mà người tử tế chỉ dám đi ngang.
```

**`T002`** (`NGƯỜI DẪN`) -> `voice/T002_narrator_sc01.wav`
```text
Cánh cửa gỗ vừa hé mở. Cái mũ trên tay Quý rơi thẳng xuống nền gạch.
```

**`T003`** (`QUÝ`) -> `voice/T003_quy_sc01.wav`
```text
Huyền?
```

**`T004`** (`NGƯỜI DẪN`) -> `voice/T004_narrator_sc01.wav`
```text
[sober] Người đứng dưới ánh đèn đỏ trước mặt chúng tôi là Huyền — con gái ông phán, Nàng Thơ của cả trường năm nào.
```

### `SC-02` — Thẻ câu hỏi · `T005–T009`
- **Diễn xuất:** Quý sững; Huyền sắc mà mệt; người dẫn đặt tên tác phẩm tự nhiên, gọn.
- **Âm thanh / nhịp cảnh:** nhạc nền hạ thấp khi Huyền nói.

**`T005`** (`QUÝ`) -> `voice/T005_quy_sc02.wav`
```text
Là em thật sao? Sao em lại ở chỗ này?
```

**`T006`** (`HUYỀN`) -> `voice/T006_huyen_sc02.wav`
```text
[dryly] Phấn son dày thế này mà anh còn nhận ra. Ngày xưa anh nhìn em kỹ quá đấy.
```

**`T007`** (`QUÝ`) -> `voice/T007_quy_sc02.wav`
```text
Ai đã đẩy em ra nông nỗi này?
```

**`T008`** (`NGƯỜI DẪN`) -> `voice/T008_narrator_sc02.wav`
```text
Quý hỏi như thể chỉ có một thủ phạm. Huyền không đáp. Cô quay vào trong, đặt lên bàn một cuốn vở học trò đã sờn gáy.
```

**`T009`** (`NGƯỜI DẪN`) -> `voice/T009_narrator_sc02.wav`
```text
Cả câu chuyện đời cô nằm trong đó — cũng chính là cuốn tiểu thuyết Làm Đĩ mà nhà văn Vũ Trọng Phụng đăng báo năm một chín ba sáu, in sách năm một chín ba chín.
```

### `SC-03` — Nàng Thơ trường học · `T010–T016`
- **Diễn xuất:** Ấm, hoài niệm, hơi trêu Quý; không tiết lộ kết cục. (`T010`: **L-cut** từ cuối cảnh 02, giọng Huyền đè lên hình lớp học. `T011`: **Phá bức tường thứ 4** — cắt nhạc/tạp âm `1930`, đóng băng khung hình + hạ màu nhẹ, giọng gần khô *close-mic*, hiện thẻ `Một nửa sự thật ≠ Sự thật`; sang `T012` thả tiếng lật trang vở + trả màu. Cuối `T016`: **cut đối lập âm thanh** — tiếng trống tan trường tắt, thay bằng tiếng đồng hồ quả lắc nặng trịch mở `Cảnh 04`.)
- **Âm thanh / nhịp cảnh:** T010 L-cut; T011 hard mute nhạc/tạp âm 1930, close-mic dry (phá tường thứ 4), nghỉ 0,6 s trước & 0,85 s sau; T012 thả tiếng lật trang + trống trường; cuối T016 cut sang tiếng đồng hồ quả lắc nhà ông phán.

**`T010`** (`HUYỀN`) -> `voice/T010_huyen_sc03.wav`
```text
[measured] Muốn biết vì sao, thì đọc từ đầu. Đừng cắt lấy đoạn giữa rồi kết tội em.
```

**`T011`** (`NGƯỜI DẪN`) -> `voice/T011_narrator_sc03.wav`
```text
[measured] Này, dừng lại một chút — bạn có thấy câu đó quen không? Bây giờ cũng thế thôi: một nửa sự thật chỉ đủ để ta yên tâm phán xét, chứ chưa bao giờ là sự thật.
```

**`T012`** (`NGƯỜI DẪN`) -> `voice/T012_narrator_sc03.wav`
```text
Lật trang đầu tiên, chúng tôi gặp lại Huyền của những năm còn mặc áo dài trắng đi học.
```

**`T013`** (`NGƯỜI DẪN`) -> `voice/T013_narrator_sc03.wav`
```text
Cả lớp năm ấy có một quy luật ngầm: Huyền cứ ngẩng lên là mấy ông bàn sau tự động biến thành thi sĩ.
```

**`T014`** (`QUÝ`) -> `voice/T014_quy_sc03.wav`
```text
Mày thấy không, tao mới làm tặng cô ấy bài thơ tám khổ.
```

**`T015`** (`NGƯỜI DẪN`) -> `voice/T015_narrator_sc03.wav`
```text
Bài thơ đó Quý cất kỹ tới tận cuối năm. Nó không dám đưa — sợ đưa rồi vỡ mộng, thà ngồi ngắm từ xa còn đẹp hơn.
```

**`T016`** (`NGƯỜI DẪN`) -> `voice/T016_narrator_sc03.wav`
```text
Cả trường giữ hình ảnh Huyền y như thế: gọn gàng, sạch sẽ, không một vết xước. Cho tới khi cô tan học và bước chân về nhà.
```

### `SC-04` — Nhà ông phán · `T017–T020`
- **Diễn xuất:** Tả nhà rõ bối cảnh thời Pháp thuộc, deadpan nhẹ. *(Ghi chú hình `06`: không dừng giọng phá tường thứ 4 lần nữa; hiện `2` thẻ chú thích góc màn hình ngắn `2–3 s` không át sub — `Ông phán (1930s)` ở `T018` và `Âu hóa nửa mùa` ở `T020`.)*
- **Âm thanh / nhịp cảnh:** đồng hồ quả lắc đều; 2 thẻ chú thích góc ngắn ở T018 (Ông phán) & T020 (Âu hóa nửa mùa).

**`T017`** (`NGƯỜI DẪN`) -> `voice/T017_narrator_sc04.wav`
```text
[dryly] Mở cửa nhà ra, thứ đầu tiên đập vào mắt không phải sự bình yên — mà là bộ vét thẳng tắp như thước kẻ của cha cô.
```

**`T018`** (`NGƯỜI DẪN`) -> `voice/T018_narrator_sc04.wav`
```text
Ông là ông phán, viên chức người Việt làm giấy tờ cho sở Pháp, lương cao, đi đâu cũng chỉn chu từ cổ áo tới gót giày.
```

**`T019`** (`NGƯỜI DẪN`) -> `voice/T019_narrator_sc04.wav`
```text
[dryly] Chỉ có điều thời ấy, đàn ông có tiền vẫn được cưới thêm vợ lẽ công khai. Nên trong chính ngôi nhà này có tới hai người đàn bà: mẹ Huyền là vợ cả giữ lễ giáo, còn bà hai là vợ bé được ông cưng như khách quý.
```

**`T020`** (`NGƯỜI DẪN`) -> `voice/T020_narrator_sc04.wav`
```text
[dryly] Người ta gọi đó là cảnh Âu hóa nửa mùa — ngoài cổng sáng đèn điện, đồ Tây, nhưng sau cánh cửa vẫn nguyên nếp gia trưởng cũ. Lớn lên giữa hai mặt ấy, Huyền bắt đầu thắc mắc, và người đầu tiên cô hỏi là mẹ.
```

### `SC-05` — Câu hỏi bị gạt · `T021–T027`
- **Diễn xuất:** Huyền hỏi thật thà; mẹ nén lặng qua động tác tay rồi gạt phắt. *(Ghi chú hình/âm `06`: panel `3` nhịp — kim khâu đều → kim khựng hẳn ở `T023` → cửa buồng khép & tiếng kéo cắt chỉ kêu tách ở `T027`.)*
- **Âm thanh / nhịp cảnh:** tiếng kim khâu đều → ngắt đúng T023 → cửa buồng khép & tiếng kéo cắt chỉ kêu tách ở T027.

**`T021`** (`NGƯỜI DẪN`) -> `voice/T021_narrator_sc05.wav`
```text
Chiều hôm ấy, nắng nghiêng qua khung cửa gỗ. Mẹ Huyền ngồi cúi đầu khâu áo, mũi kim đều tăm tắp. Huyền ngồi cạnh mẹ, ngập ngừng rồi buột miệng hỏi đúng điều cả nhà luôn né tránh.
```

**`T022`** (`HUYỀN`) -> `voice/T022_huyen_sc05.wav`
```text
Mẹ ơi, sao cha có hai vợ, còn mẹ chỉ có một chồng?
```

**`T023`** (`NGƯỜI DẪN`) -> `voice/T023_narrator_sc05.wav`
```text
[measured] Mũi kim trên tay bà khựng hẳn lại. Bà vẫn cúi gằm, không ngẩng lên nhìn con.
```

**`T024`** (`MẸ HUYỀN`) -> `voice/T024_me_sc05.wav`
```text
Con gái con đứa! Hỏi những chuyện ấy làm gì?
```

**`T025`** (`HUYỀN`) -> `voice/T025_huyen_sc05.wav`
```text
Con chỉ muốn biết thôi. Thế mẹ có buồn không ạ?
```

**`T026`** (`MẸ HUYỀN`) -> `voice/T026_me_sc05.wav`
```text
Bao giờ lấy chồng khắc rõ. Vào buồng học bài!
```

**`T027`** (`NGƯỜI DẪN`) -> `voice/T027_narrator_sc05.wav`
```text
[dryly] Cánh cửa buồng vừa khép, ngoài phòng khách chỉ còn tiếng kéo cắt chỉ kêu tách một tiếng rồi im bặt. Khắc rõ — nghĩa là cứ đợi tới lúc đó rồi tự hiểu. Không hỏi được ở nhà, sáng hôm sau Huyền mang nguyên câu hỏi ấy ra sân trường.
```

### `SC-06` — Bạn bè bàn tán · `T028–T030`
- **Diễn xuất:** Nhịp nhanh, tinh nghịch, hơi trêu cái “hội đồng” học trò. *(Ghi chú âm/hình `06`: tiếng trống ra chơi → tiếng rì rào thì thầm, bàn tay che miệng cười, gương mặt ửng hồng.)*
- **Âm thanh / nhịp cảnh:** tiếng trống ra chơi → tiếng rì rào thì thầm, cười khúc khích dưới tán bàng.

**`T028`** (`NGƯỜI DẪN`) -> `voice/T028_narrator_sc06.wav`
```text
Sân trường giờ ra chơi, dưới tán bàng râm nắng, mấy cô bạn chụm đầu vào nhau như đang giữ một bí mật động trời. Ở chỗ người lớn im lặng, hội đồng bạn học lập tức lên tiếng.
```

**`T029`** (`NGƯỜI DẪN`) -> `voice/T029_narrator_sc06.wav`
```text
Đứa thì che miệng cười khúc khích, đứa thì hạ giọng thì thầm chuyện cưới xin, chuyện phòng trong phòng ngoài, chuyện vì sao đàn ông cứ hay nhìn lén đàn bà — đứa nào cũng đỏ ửng tai mà kể chắc như đinh đóng cột.
```

**`T030`** (`NGƯỜI DẪN`) -> `voice/T030_narrator_sc06.wav`
```text
[dryly] Trong đó, số đứa biết thật là không đứa nào. Thế nên chiều ấy bước về nhà, lòng Huyền vẫn nặng trĩu những câu hỏi không có tên.
```

### `SC-07` — Cấm đoán càng tò mò · `T031–T033`
- **Diễn xuất:** Chậm, thương cô bé, không đùa. *(Ghi chú âm/hình `06`: đêm tĩnh, tiếng dế, ngọn đèn dầu chao bóng; vách gỗ phòng bên có tiếng thì thầm và tiếng then cửa lạch cạch rất khẽ — gợi bằng không khí, không gợi dục trực diện.)*
- **Âm thanh / nhịp cảnh:** đêm tĩnh, tiếng côn trùng; vách gỗ phòng bên có tiếng cười khẽ và tiếng then cửa lạch cạch (chỉ gợi âm thanh).

**`T031`** (`NGƯỜI DẪN`) -> `voice/T031_narrator_sc07.wav`
```text
[sober] Đêm xuống, ngọn đèn dầu trên bàn chao bóng lên bức vách gỗ. Ngoài hiên có tiếng côn trùng rỉ rả, còn sâu trong dãy buồng bên cạnh, thỉnh thoảng vọng ra tiếng cười khẽ và tiếng cánh cửa cài then lạch cạch.
```

**`T032`** (`NGƯỜI DẪN`) -> `voice/T032_narrator_sc07.wav`
```text
Huyền ngồi ép sát trang vở, gò má nóng ran mà chẳng hiểu vì sao. Cô lật hết sách giáo khoa trên giá — sách dạy tính diện tích hình thang, chép thuộc sử cũ, còn nỗi rạo rực kỳ lạ đang cựa quậy trong ngực thì không một trang nào gọi tên.
```

**`T033`** (`NGƯỜI DẪN`) -> `voice/T033_narrator_sc07.wav`
```text
Cấm đoán không làm lòng người ngủ yên; nó chỉ khiến cô bé nằm thao thức nghe từng tiếng động khẽ qua vách nhà, rồi sáng ra lặng lẽ mang ánh mắt dò xét xuống bàn ăn.
```

### `SC-08` — Hai mặt trong nhà · `T034–T039`
- **Diễn xuất:** Cha nghiêm, đều; người dẫn điềm tĩnh, ngắn. *(Ghi chú âm/hình `06`: tiếng chén sứ, hơi trà nóng bốc lên giữa cha và bà hai; tiếng đũa chùng hẳn xuống đúng sau `T037`.)*
- **Âm thanh / nhịp cảnh:** tiếng chén sứ, hơi trà nóng; tiếng đũa chùng hẳn xuống đúng sau T037.

**`T034`** (`NGƯỜI DẪN`) -> `voice/T034_narrator_sc08.wav`
```text
Bữa sáng sớm, ánh nắng lùa qua mành tre. Hơi trà nóng còn bay lơ lửng giữa bàn, ông phán vừa dịu dàng gắp miếng ngon cho bà hai — ánh mắt mềm hẳn đi — rồi quay sang con gái, giọng bỗng cứng như thép.
```

**`T035`** (`CHA HUYỀN`) -> `voice/T035_cha_sc08.wav`
```text
Đàn bà con gái quý nhất là biết giữ lễ, biết nhường nhịn.
```

**`T036`** (`HUYỀN`) -> `voice/T036_huyen_sc08.wav`
```text
Thưa cha, thế đàn ông thì quý nhất là gì ạ?
```

**`T037`** (`CHA HUYỀN`) -> `voice/T037_cha_sc08.wav`
```text
Ăn đi.
```

**`T038`** (`NGƯỜI DẪN`) -> `voice/T038_narrator_sc08.wav`
```text
[dryly] Tiếng đũa chạm bát bỗng chùng hẳn xuống. Bà hai khẽ che miệng cười, mẹ Huyền cúi sát vào chén cơm, không một ai ngẩng lên nhìn mắt cô.
```

**`T039`** (`NGƯỜI DẪN`) -> `voice/T039_narrator_sc08.wav`
```text
Từ bữa sáng ấy, Huyền không còn hỏi người lớn nữa — đúng lúc ngoài cánh cổng kia, cả thành phố bắt đầu rộn lên những thanh âm mới lạ của thời tân thời.
```

### `SC-09` — Lễ giáo và tân thời va nhau · `T040–T042`
- **Diễn xuất:** Nhịp dồn như phố xá Hà Nội đầu thập niên 1930.
- **Âm thanh / nhịp cảnh:** tiếng phố, máy may.

**`T040`** (`NGƯỜI DẪN`) -> `voice/T040_narrator_sc09.wav`
```text
Làn sóng tân thời ập tới Hà Nội: áo dài ôm eo, giày cao gót, son đỏ, quán cà phê, phòng khiêu vũ.
```

**`T041`** (`NGƯỜI DẪN`) -> `voice/T041_narrator_sc09.wav`
```text
Tạp chí thời trang từ Pa-ri truyền tay nhau trong phố, giở đến nhàu cả góc.
```

**`T042`** (`NGƯỜI DẪN`) -> `voice/T042_narrator_sc09.wav`
```text
[measured] Phố xá thì đã đổi mới, nhưng những cô gái như Huyền vẫn bước ra đường mà chưa từng được dạy cách tự giữ mình.
```

### `SC-10` — Chặng 2 — Ra đời · `T043–T044`
- **Diễn xuất:** Đọc thẻ chương rõ ràng, không đùa.
- **Âm thanh / nhịp cảnh:** một nhịp chuông xe kéo.

**`T043`** (`NGƯỜI DẪN`) -> `voice/T043_narrator_sc10.wav`
```text
[measured] Vài năm sau, Huyền tròn hai mươi tuổi, thôi không còn ngồi trong nhà sau bức rèm nữa.
```

**`T044`** (`NGƯỜI DẪN`) -> `voice/T044_narrator_sc10.wav`
```text
Chặng hai của cuốn vở bắt đầu từ lần đầu cô được phép bước chân ra phố.
```

### `SC-11` — Bạn gái tân thời · `T045–T052`
- **Diễn xuất:** Bạn gái lanh, cười giòn; Huyền vừa tò mò vừa rụt rè.
- **Âm thanh / nhịp cảnh:** tiếng thìa khuấy.

**`T045`** (`NGƯỜI DẪN`) -> `voice/T045_narrator_sc11.wav`
```text
Người kéo cô hòa vào nhịp phố ấy là cô bạn học cũ, tính tình bạo dạn và thích ăn diện.
```

**`T046`** (`BẠN GÁI`) -> `voice/T046_bangai_sc11.wav`
```text
Huyền ơi, thời nay khác rồi! Đi khiêu vũ với tớ.
```

**`T047`** (`HUYỀN`) -> `voice/T047_huyen_sc11.wav`
```text
Mẹ tớ mà biết thì sao?
```

**`T048`** (`BẠN GÁI`) -> `voice/T048_bangai_sc11.wav`
```text
Thì đừng để biết. Cậu định ngồi nhà đến lúc thành bà cụ non à?
```

**`T049`** (`HUYỀN`) -> `voice/T049_huyen_sc11.wav`
```text
Tớ không biết nhảy.
```

**`T050`** (`BẠN GÁI`) -> `voice/T050_bangai_sc11.wav`
```text
Ai sinh ra đã biết. Cứ đi đã.
```

**`T051`** (`NGƯỜI DẪN`) -> `voice/T051_narrator_sc11.wav`
```text
Huyền nhìn đôi giày cao gót của bạn, rồi nhìn xuống đôi guốc mộc của mình.
```

**`T052`** (`NGƯỜI DẪN`) -> `voice/T052_narrator_sc11.wav`
```text
Chiều hôm ấy, cô gật đầu bước vào tiệm may.
```

### `SC-12` — Đổi áo, đổi đời · `T053–T056`
- **Diễn xuất:** Vui, sáng, chen một nhịp trêu nhẹ Quý.
- **Âm thanh / nhịp cảnh:** nhạc khiêu vũ rất nhỏ.

**`T053`** (`NGƯỜI DẪN`) -> `voice/T053_narrator_sc12.wav`
```text
Áo dài may mới, tóc uốn gọn, chút son nhẹ trên môi. Huyền soi gương và lần đầu thấy mình tự do.
```

**`T054`** (`QUÝ`) -> `voice/T054_quy_sc12.wav`
```text
Cô ấy vừa đi qua mà không nhìn tao.
```

**`T055`** (`NGƯỜI DẪN`) -> `voice/T055_narrator_sc12.wav`
```text
Quý ạ, mày đứng sau cái cột điện.
```

**`T056`** (`NGƯỜI DẪN`) -> `voice/T056_narrator_sc12.wav`
```text
Trong lúc Quý còn đứng làm thơ ngoài phố, thì người khiến Huyền rung động thật lại bước vào ngay chính phòng khách nhà cô.
```

### `SC-13` — Lưu xuất hiện · `T057–T061`
- **Diễn xuất:** Kể hiền, rõ xuất thân khác biệt giữa Lưu và nhà ông phán.
- **Âm thanh / nhịp cảnh:** tiếng cổng mở.

**`T057`** (`NGƯỜI DẪN`) -> `voice/T057_narrator_sc13.wav`
```text
Anh trai Huyền dẫn về nhà một người anh họ xa, tên là Lưu, xin ở nhờ ít bữa để ôn thi.
```

**`T058`** (`NGƯỜI DẪN`) -> `voice/T058_narrator_sc13.wav`
```text
[warmly] Lưu hiền lành, giữ nếp nhà nho cũ — mặc cái áo the mỏng màu sẫm, tay lúc nào cũng kẹp sách, nghèo nhưng ăn nói tử tế.
```

**`T059`** (`LƯU`) -> `voice/T059_luu_sc13.wav`
```text
Chào cô. Tôi chỉ ngồi đợi anh ấy một lát thôi.
```

**`T060`** (`NGƯỜI DẪN`) -> `voice/T060_narrator_sc13.wav`
```text
[dryly] Một lát ấy kéo sang tuần sau, rồi hết cả mùa hè.
```

**`T061`** (`NGƯỜI DẪN`) -> `voice/T061_narrator_sc13.wav`
```text
Trong một ngôi nhà giàu chuộng bề ngoài, Lưu là người duy nhất chịu ngồi nghe Huyền nói hết câu.
```

### `SC-14` — Gần gũi · `T062–T068`
- **Diễn xuất:** Hai người trẻ nói thật, ngập ngừng, không sến.
- **Âm thanh / nhịp cảnh:** dế đêm, rất khẽ.

**`T062`** (`NGƯỜI DẪN`) -> `voice/T062_narrator_sc14.wav`
```text
Ban đầu họ chỉ bàn chuyện sách vở dưới ngọn đèn dầu. Dần dần, câu chuyện rẽ sang nỗi sợ lớn nhất của Huyền.
```

**`T063`** (`LƯU`) -> `voice/T063_luu_sc14.wav`
```text
Nếu nhà bắt cô lấy một người cô không thương thì sao?
```

**`T064`** (`HUYỀN`) -> `voice/T064_huyen_sc14.wav`
```text
Tôi trốn. Đi thật xa.
```

**`T065`** (`LƯU`) -> `voice/T065_luu_sc14.wav`
```text
Tôi không có ô tô, không có nhà lầu. Cha cô đời nào chịu.
```

**`T066`** (`HUYỀN`) -> `voice/T066_huyen_sc14.wav`
```text
Thế anh có gì?
```

**`T067`** (`LƯU`) -> `voice/T067_luu_sc14.wav`
```text
Có một điều chắc: tôi không đem cô đổi lấy điều gì.
```

**`T068`** (`HUYỀN`) -> `voice/T068_huyen_sc14.wav`
```text
Vậy là hơn ô tô rồi.
```

### `SC-15` — Đêm không ngủ · `T069–T070`
- **Diễn xuất:** Rất chậm, tiết chế. Không đùa.
- **Âm thanh / nhịp cảnh:** mưa; hạ hết nhạc.

**`T069`** (`NGƯỜI DẪN`) -> `voice/T069_narrator_sc15.wav`
```text
Họ tưởng tình cảm chân thành là đủ để bước qua mọi rào cản.
```

**`T070`** (`NGƯỜI DẪN`) -> `voice/T070_narrator_sc15.wav`
```text
Cho đến một đêm mưa, cả nhà đi vắng. Hai người ở lại bên nhau quá muộn, và giữa sự thiếu hiểu biết lẫn những cấm đoán dồn nén bao lâu, ranh giới cuối cùng đã bị bước qua.
```

### `SC-16` — Vượt ranh giới · `T071–T073`
- **Diễn xuất:** Điềm tĩnh, tôn trọng nhân vật.
- **Âm thanh / nhịp cảnh:** lặng 1,0 s trước câu đầu cảnh.

**`T071`** (`NGƯỜI DẪN`) -> `voice/T071_narrator_sc16.wav`
```text
Trong cuốn vở, Huyền cũng bỏ trống nửa trang cho đêm ấy. Chuyện của hai người, cô không viết chi tiết, và tôi cũng không kể thêm.
```

**`T072`** (`NGƯỜI DẪN`) -> `voice/T072_narrator_sc16.wav`
```text
Chỉ biết rằng sáng hôm sau, ánh nắng chiếu qua khe cửa không còn vô tư như trước nữa.
```

**`T073`** (`HUYỀN`) -> `voice/T073_huyen_sc16.wav`
```text
Anh Lưu này, nhà mà biết thì hỏng hết. Mình phải tính chuyện thật thôi.
```

### `SC-17` — Giấu giếm · `T074–T076`
- **Diễn xuất:** Căng, câu ngắn.
- **Âm thanh / nhịp cảnh:** tiếng guốc ngoài hành lang.

**`T074`** (`NGƯỜI DẪN`) -> `voice/T074_narrator_sc17.wav`
```text
Từ hôm đó là những bức thư gấp vội trong sách, những buổi hẹn ở góc phố, và tiếng tim đập mạnh mỗi khi nghe tiếng guốc mẹ ngoài hành lang.
```

**`T075`** (`MẸ HUYỀN`) -> `voice/T075_me_sc17.wav`
```text
Sách gì mà con đọc mãi một trang thế?
```

**`T076`** (`HUYỀN`) -> `voice/T076_huyen_sc17.wav`
```text
Dạ, trang này khó ạ.
```

### `SC-18` — Bàn trốn · `T077–T082`
- **Diễn xuất:** Hạ giọng bàn việc, rõ chữ, có chút hy vọng ngây thơ.
- **Âm thanh / nhịp cảnh:** còi tàu xa.

**`T077`** (`NGƯỜI DẪN`) -> `voice/T077_narrator_sc18.wav`
```text
Sợ sớm muộn cũng lộ chuyện, Huyền gom hết tiền dành dụm mang ra gặp Lưu.
```

**`T078`** (`HUYỀN`) -> `voice/T078_huyen_sc18.wav`
```text
Em đếm rồi. Đủ hai vé tàu, và ăn được một tháng.
```

**`T079`** (`LƯU`) -> `voice/T079_luu_sc18.wav`
```text
Em ăn một tháng, hay cả hai đứa ăn một tháng?
```

**`T080`** (`HUYỀN`) -> `voice/T080_huyen_sc18.wav`
```text
Cả hai, nếu anh ăn ít.
```

**`T081`** (`LƯU`) -> `voice/T081_luu_sc18.wav`
```text
Vậy thứ Bảy, chuyến sớm nhất.
```

**`T082`** (`NGƯỜI DẪN`) -> `voice/T082_narrator_sc18.wav`
```text
[sober] Kế hoạch của hai người trẻ giản dị đến tội. Nhưng chưa đợi tới thứ Bảy, thứ Năm đã có chuyện.
```

### `SC-19` — Tin định hôn · `T083–T092`
- **Diễn xuất:** Cao trào đầu tiên. Cha gắt; Huyền nghẹn rồi bật.
- **Âm thanh / nhịp cảnh:** lặng 0,8 s sau câu hỏi của Huyền về mẹ.

**`T083`** (`NGƯỜI DẪN`) -> `voice/T083_narrator_sc19.wav`
```text
[measured] Tối thứ Năm, ông phán gọi cả nhà ra phòng khách, tuyên bố một việc mà ông đã tự quyết xong từ trước.
```

**`T084`** (`CHA HUYỀN`) -> `voice/T084_cha_sc19.wav`
```text
Cuối tháng này, con về làm dâu nhà cậu Kim.
```

**`T085`** (`NGƯỜI DẪN`) -> `voice/T085_narrator_sc19.wav`
```text
[dryly] Cậu Kim là con nhà giàu khét tiếng ăn chơi — vét Tây, đồng hồ vàng, ô tô riêng. Trong mắt ông phán, chừng ấy thứ gom lại thành một cái xi-vi biết đi quá hoàn hảo.
```

**`T086`** (`HUYỀN`) -> `voice/T086_huyen_sc19.wav`
```text
Cha, con chưa gặp người ta quá hai lần.
```

**`T087`** (`CHA HUYỀN`) -> `voice/T087_cha_sc19.wav`
```text
Nhà người ta giàu sang, có ô tô. Mày còn kén chọn cái gì?
```

**`T088`** (`HUYỀN`) -> `voice/T088_huyen_sc19.wav`
```text
Nhưng con không thương anh ấy.
```

**`T089`** (`CHA HUYỀN`) -> `voice/T089_cha_sc19.wav`
```text
[dryly] Lấy nhau rồi khắc thương. Mẹ mày ngày xưa cũng thế, có sao đâu.
```

**`T090`** (`HUYỀN`) -> `voice/T090_huyen_sc19.wav`
```text
Mẹ con có sao không, cha đã hỏi mẹ chưa?
```

**`T091`** (`NGƯỜI DẪN`) -> `voice/T091_narrator_sc19.wav`
```text
[sober] Cả nhà im phăng phắc. Bà mẹ cúi xuống, gấp đi gấp lại một góc khăn.
```

**`T092`** (`NGƯỜI DẪN`) -> `voice/T092_narrator_sc19.wav`
```text
Im lặng không lay chuyển được ông phán. Ngay đêm ấy, chuyện Huyền sắp lấy nhà giàu đã lan đến tận phòng trọ của Lưu.
```

### `SC-20` — Lưu tuyệt vọng · `T093–T096`
- **Diễn xuất:** [NO-HUMOR] Chậm, thẳng, rõ nhân quả, không tô vẽ.
- **Âm thanh / nhịp cảnh:** không nhạc; lặng 1,4 s sau tin dữ, 1,6 s cuối cảnh.

**`T093`** (`NGƯỜI DẪN`) -> `voice/T093_narrator_sc20.wav`
```text
[sober] Lưu nghe người nhà báo tin đính hôn trước, tưởng mọi đường đã tắt, tưởng Huyền bị ép gả thật rồi. Anh chỉ để lại mấy dòng tuyệt mệnh ngắn ngủi.
```

**`T094`** (`NGƯỜI DẪN`) -> `voice/T094_narrator_sc20.wav`
```text
Chiều hôm sau, người nhà báo tin: Lưu đã tự kết liễu đời mình.
```

**`T095`** (`NGƯỜI DẪN`) -> `voice/T095_narrator_sc20.wav`
```text
Còn lá thư Huyền viết vội ngay trong đêm, giục anh giữ hẹn sáng thứ Bảy, mãi sáng hôm sau mới tới nơi — nằm ngay trên bàn, chưa kịp bóc.
```

**`T096`** (`NGƯỜI DẪN`) -> `voice/T096_narrator_sc20.wav`
```text
Xin đừng ai lãng mạn hóa cái chết của một người trẻ. Anh ra đi vì tuyệt vọng, vì nghèo, và vì cả hai cánh cửa đều bị người lớn khép lại cùng lúc.
```

### `SC-21` — Tang tóc lặng · `T097–T100`
- **Diễn xuất:** [NO-HUMOR] Đều, lạnh.
- **Âm thanh / nhịp cảnh:** tiếng kéo cắt vải.

**`T097`** (`NGƯỜI DẪN`) -> `voice/T097_narrator_sc21.wav`
```text
[sober] Huyền khóc đến khản đặc cả giọng. Vậy mà ngay ngoài phòng khách, thợ may vẫn trải vải đo áo cưới.
```

**`T098`** (`MẸ HUYỀN`) -> `voice/T098_me_sc21.wav`
```text
Nín đi con. Họ hàng người ta đang nhìn.
```

**`T099`** (`HUYỀN`) -> `voice/T099_huyen_sc21.wav`
```text
Vâng. Con nín.
```

**`T100`** (`NGƯỜI DẪN`) -> `voice/T100_narrator_sc21.wav`
```text
Cô nín thật — rồi ngồi im cho người ta chuẩn bị đám cưới thay mình.
```

### `SC-22` — Chặng 3 — Lấy chồng · `T101–T102`
- **Diễn xuất:** Đọc thẻ chương, rõ ràng.
- **Âm thanh / nhịp cảnh:** một hồi pháo ngắn.

**`T101`** (`NGƯỜI DẪN`) -> `voice/T101_narrator_sc22.wav`
```text
[measured] Cuối tháng, đúng ngày ông phán chọn, xe hoa đỗ trước cổng.
```

**`T102`** (`NGƯỜI DẪN`) -> `voice/T102_narrator_sc22.wav`
```text
Chặng ba của cuốn vở mở ra: Huyền bước sang nhà chồng.
```

### `SC-23` — Đám cưới nhà giàu · `T103–T106`
- **Diễn xuất:** Khách rộn ràng đối lập Huyền trống rỗng.
- **Âm thanh / nhịp cảnh:** tiếng chúc tụng.

**`T103`** (`KHÁCH`) -> `voice/T103_khach_sc23.wav`
```text
Đẹp đôi quá! Cô dâu xinh, chú rể tân thời!
```

**`T104`** (`KIM`) -> `voice/T104_kim_sc23.wav`
```text
Cảm ơn các bác. Nhà em là phải chọn người đẹp nhất.
```

**`T105`** (`NGƯỜI DẪN`) -> `voice/T105_narrator_sc23.wav`
```text
[dryly] Kim cười tươi như vừa rước được món đồ ưng nhất chợ.
```

**`T106`** (`NGƯỜI DẪN`) -> `voice/T106_narrator_sc23.wav`
```text
Còn cô dâu suốt buổi tiệc chỉ nhìn đúng một chỗ trên mặt đất.
```

### `SC-24` — Ở riêng như bà hoàng · `T107–T110`
- **Diễn xuất:** Mỉa nhẹ kiểu “tự do” do chồng ban.
- **Âm thanh / nhịp cảnh:** tiếng quạt máy.

**`T107`** (`KIM`) -> `voice/T107_kim_sc24.wav`
```text
Ở riêng cho tự do. Có người hầu cả rồi, em chẳng phải động tay việc gì.
```

**`T108`** (`HUYỀN`) -> `voice/T108_huyen_sc24.wav`
```text
Thế em làm gì cả ngày?
```

**`T109`** (`KIM`) -> `voice/T109_kim_sc24.wav`
```text
Làm đẹp. Tối đi tiếp khách với anh.
```

**`T110`** (`NGƯỜI DẪN`) -> `voice/T110_narrator_sc24.wav`
```text
Và tối nào, căn phòng khách nhà Kim cũng sáng đèn như mở hội.
```

### `SC-25` — Kim sùng Âu hóa · `T111–T113`
- **Diễn xuất:** Kim khoe; người dẫn chua nhẹ.
- **Âm thanh / nhịp cảnh:** nhạc khiêu vũ.

**`T111`** (`KIM`) -> `voice/T111_kim_sc25.wav`
```text
Giới thiệu các anh, vợ tôi. Nhảy khéo, nói chuyện cũng khéo.
```

**`T112`** (`NGƯỜI DẪN`) -> `voice/T112_narrator_sc25.wav`
```text
[dryly] Anh ta giới thiệu vợ theo đúng thứ tự người ta giới thiệu ô tô: dáng trước, máy sau.
```

**`T113`** (`NGƯỜI DẪN`) -> `voice/T113_narrator_sc25.wav`
```text
Nhưng giữa đám khách mời ồn ào ấy, có một người khiến Kim bỗng hạ giọng cung kính hẳn đi.
```

### `SC-26` — Tân xuất hiện · `T114–T116`
- **Diễn xuất:** Giới thiệu rõ vai trò của Tân và lý do Kim phải nịnh.
- **Âm thanh / nhịp cảnh:** nhạc hạ một nhịp.

**`T114`** (`NGƯỜI DẪN`) -> `voice/T114_narrator_sc26.wav`
```text
Đó là ông Tân — một tay doanh nhân giàu có, nổi tiếng hào hoa. Kim đang kẹt vốn, rất cần mối làm ăn lớn qua tay ông ta.
```

**`T115`** (`TÂN`) -> `voice/T115_tan_sc26.wav`
```text
Lâu nay nghe tiếng bà Kim, giờ mới được gặp. Người ta kể vẫn còn thiếu.
```

**`T116`** (`NGƯỜI DẪN`) -> `voice/T116_narrator_sc26.wav`
```text
Miệng ngọt như mía lùi, còn đôi mắt thì đang nhẩm xem mối này lời hay lỗ.
```

### `SC-27` — Chồng đưa vợ ra giao thiệp · `T117–T121`
- **Diễn xuất:** Kim tính toán, tỉnh bơ.
- **Âm thanh / nhịp cảnh:** tiếng ly chạm.

**`T117`** (`KIM`) -> `voice/T117_kim_sc27.wav`
```text
Em tiếp ông Tân cho chu đáo. Mối làm ăn này anh cần lắm.
```

**`T118`** (`HUYỀN`) -> `voice/T118_huyen_sc27.wav`
```text
Chu đáo là thế nào, anh?
```

**`T119`** (`KIM`) -> `voice/T119_kim_sc27.wav`
```text
[dryly] Cười nhiều vào. Đừng để khách buồn.
```

**`T120`** (`NGƯỜI DẪN`) -> `voice/T120_narrator_sc27.wav`
```text
Đích thân chồng cô kéo ghế, đẩy cô ngồi cạnh ông Tân.
```

**`T121`** (`NGƯỜI DẪN`) -> `voice/T121_narrator_sc27.wav`
```text
Kim tưởng mình khôn ngoan đang đi một nước cờ. Anh ta không ngờ ông Tân còn sành chơi hơn cả mình.
```

### `SC-28` — Vụng trộm bắt đầu · `T122–T128`
- **Diễn xuất:** Tân trơn tru; Huyền nửa tin nửa ngờ rồi mềm lòng.
- **Âm thanh / nhịp cảnh:** phố ngoài cửa kính.

**`T122`** (`NGƯỜI DẪN`) -> `voice/T122_narrator_sc28.wav`
```text
Ít tuần sau, những buổi tiếp khách ở nhà Kim biến thành những buổi hẹn riêng ngoài quán cà phê.
```

**`T123`** (`TÂN`) -> `voice/T123_tan_sc28.wav`
```text
Ở cạnh tôi, em mới đúng là em. Anh ấy chỉ biết đem em ra khoe.
```

**`T124`** (`HUYỀN`) -> `voice/T124_huyen_sc28.wav`
```text
Câu này ông nói với mấy người rồi?
```

**`T125`** (`TÂN`) -> `voice/T125_tan_sc28.wav`
```text
Trời đất, em là người đầu tiên!
```

**`T126`** (`HUYỀN`) -> `voice/T126_huyen_sc28.wav`
```text
[dryly] Đầu tiên trong tuần này?
```

**`T127`** (`TÂN`) -> `voice/T127_tan_sc28.wav`
```text
Đầu tiên mà tôi nói thật lòng. Tin tôi đi.
```

**`T128`** (`NGƯỜI DẪN`) -> `voice/T128_narrator_sc28.wav`
```text
Huyền biết câu đó nghe quen. Nhưng từ ngày Lưu mất, đã lâu lắm rồi mới có người hỏi cô buồn chuyện gì.
```

### `SC-29` — Kim khen vợ tân thời · `T129–T131`
- **Diễn xuất:** Deadpan, để khán giả tự cười.
- **Âm thanh / nhịp cảnh:** tiếng cười khách.

**`T129`** (`KIM`) -> `voice/T129_kim_sc29.wav`
```text
Vợ tôi tân thời lắm, giao thiệp rộng lắm!
```

**`T130`** (`NGƯỜI DẪN`) -> `voice/T130_narrator_sc29.wav`
```text
[dryly] Rộng thật.
```

**`T131`** (`NGƯỜI DẪN`) -> `voice/T131_narrator_sc29.wav`
```text
Rộng đến mức cả phố bắt đầu xì xào trước cả khi Kim kịp nhận ra.
```

### `SC-30` — Say men tự do · `T132–T134`
- **Diễn xuất:** Nhịp say rồi hụt.
- **Âm thanh / nhịp cảnh:** nhạc dâng rồi tắt trước câu tự hỏi.

**`T132`** (`NGƯỜI DẪN`) -> `voice/T132_narrator_sc30.wav`
```text
Cô nhận quà, nhận hẹn, và học cách nói dối ngày một trơn tru.
```

**`T133`** (`HUYỀN`) -> `voice/T133_huyen_sc30.wav`
```text
Mình đang trả thù anh ấy, hay đang tự lừa mình?
```

**`T134`** (`NGƯỜI DẪN`) -> `voice/T134_narrator_sc30.wav`
```text
Cô viết câu ấy vào lề cuốn vở rồi gạch đi. Chưa kịp tự trả lời, thì chuyện đã vỡ lở.
```

### `SC-31` — Dấu hiệu bị phát hiện · `T135–T138`
- **Diễn xuất:** Căng dần, giải thích rõ vì sao thư tới tay Kim.
- **Âm thanh / nhịp cảnh:** tiếng ngăn kéo.

**`T135`** (`NGƯỜI DẪN`) -> `voice/T135_narrator_sc31.wav`
```text
[measured] Vì sợ tai tiếng làm hỏng việc làm ăn, Kim đã dặn sẵn gia nhân: hễ có thư lạ gửi bà, phải trình cho ông trước.
```

**`T136`** (`NGƯỜI HẦU`) -> `voice/T136_nguoihau_sc31.wav`
```text
Thưa ông, sáng nay có người đưa lá thư này cho bà.
```

**`T137`** (`KIM`) -> `voice/T137_kim_sc31.wav`
```text
Đưa đây.
```

**`T138`** (`NGƯỜI DẪN`) -> `voice/T138_narrator_sc31.wav`
```text
Kim đọc một lượt. Đọc lại lần nữa. Rồi gấp làm tư, bỏ vào túi áo, đi thẳng xuống phòng khách.
```

### `SC-32` — Kim bắt gặp · `T139–T144`
- **Diễn xuất:** Đỉnh cao trào. Kim sĩ diện; Huyền bùng.
- **Âm thanh / nhịp cảnh:** không nhạc; lặng 1,2 s sau T142.

**`T139`** (`KIM`) -> `voice/T139_kim_sc32.wav`
```text
Cô làm nhục tôi trước cả cái đất Hà Nội này!
```

**`T140`** (`HUYỀN`) -> `voice/T140_huyen_sc32.wav`
```text
Ai bảo tôi ngồi cạnh ông ta? Ai bảo tôi phải cười?
```

**`T141`** (`KIM`) -> `voice/T141_kim_sc32.wav`
```text
[measured] Tôi bảo cô tiếp khách. Tôi không bảo cô yêu khách.
```

**`T142`** (`HUYỀN`) -> `voice/T142_huyen_sc32.wav`
```text
Anh dặn kỹ quá. Chỉ quên hỏi vợ anh có phải là người không.
```

**`T143`** (`KIM`) -> `voice/T143_kim_sc32.wav`
```text
Từ mai cô xuống bếp. Cái nhà này không còn bà chủ nào hết.
```

**`T144`** (`HUYỀN`) -> `voice/T144_huyen_sc32.wav`
```text
Bà chủ? Tôi chỉ là món đồ anh đem khoe. Đồ hỏng thì anh cất xuống bếp.
```

### `SC-33` — Giáng xuống con sen · `T145–T146`
- **Diễn xuất:** Tương phản mạnh, không đùa trên nỗi đau.
- **Âm thanh / nhịp cảnh:** tiếng chổi tre.

**`T145`** (`NGƯỜI DẪN`) -> `voice/T145_narrator_sc33.wav`
```text
Người đàn bà từng mặc áo dài lụa đi khiêu vũ, sáng hôm sau mặc áo nâu cầm chổi, làm chẳng khác nào con sen — tức người ở trong nhà.
```

**`T146`** (`NGƯỜI DẪN`) -> `voice/T146_narrator_sc33.wav`
```text
Kim không dám đuổi cô đi, sợ thiên hạ đàm tiếu. Còn Huyền cũng không còn đường về nhà mẹ đẻ: cha mẹ cô sợ mang tiếng xấu với họ hàng, đã sớm nhắn không cho cô bước qua cổng.
```

### `SC-34` — Nhẫn nhục chờ tha thứ · `T147–T149`
- **Diễn xuất:** Đều như ngày tháng dài dằng dặc.
- **Âm thanh / nhịp cảnh:** tiếng bát chạm.

**`T147`** (`NGƯỜI HẦU`) -> `voice/T147_nguoihau_sc34.wav`
```text
Bà ơi, con để phần bà ít canh nóng nhé?
```

**`T148`** (`HUYỀN`) -> `voice/T148_huyen_sc34.wav`
```text
Đừng. Ông ấy thấy thì em mất việc.
```

**`T149`** (`NGƯỜI DẪN`) -> `voice/T149_narrator_sc34.wav`
```text
Bị dồn vào xó bếp nhiều tuần không thấy chồng đổi ý, Huyền đánh liều bám vào người duy nhất còn hứa hẹn với mình.
```

### `SC-35` — Tìm Tân cầu cứu · `T150–T152`
- **Diễn xuất:** Run, bám víu.
- **Âm thanh / nhịp cảnh:** tiếng gõ cửa.

**`T150`** (`NGƯỜI DẪN`) -> `voice/T150_narrator_sc35.wav`
```text
Một buổi chiều, cô lẻn ra khỏi bếp, gõ đúng cánh cửa nhà ông Tân.
```

**`T151`** (`HUYỀN`) -> `voice/T151_huyen_sc35.wav`
```text
Anh Tân, nhà tôi biết hết rồi. Anh đưa em đi.
```

**`T152`** (`HUYỀN`) -> `voice/T152_huyen_sc35.wav`
```text
Anh từng bảo chưa gặp ai như em mà.
```

### `SC-36` — Tân thoái thác · `T153–T156`
- **Diễn xuất:** Tân lạnh dần; Huyền sững rồi sắc.
- **Âm thanh / nhịp cảnh:** đồng hồ.

**`T153`** (`TÂN`) -> `voice/T153_tan_sc36.wav`
```text
Chuyện này khó lắm em. Anh sắp có chuyến đi Pháp, còn gia đình, còn danh dự nữa.
```

**`T154`** (`HUYỀN`) -> `voice/T154_huyen_sc36.wav`
```text
Lúc anh thề, danh dự của anh đi đâu?
```

**`T155`** (`TÂN`) -> `voice/T155_tan_sc36.wav`
```text
Thật ra anh nói em đừng giận — bên ngoài anh cũng còn dăm bảy cô. Mình vui với nhau là chính.
```

**`T156`** (`TÂN`) -> `voice/T156_tan_sc36.wav`
```text
Đừng làm khó nhau. Anh lo cho em một khoản này coi như xong chuyện.
```

### `SC-37` — Hai nhẫn kim cương · `T157–T158`
- **Diễn xuất:** Lặng trước, rồi trầm.
- **Âm thanh / nhịp cảnh:** lặng 1,0 s; tiếng nhẫn chạm gỗ.

**`T157`** (`NGƯỜI DẪN`) -> `voice/T157_narrator_sc37.wav`
```text
[measured] Hắn đặt lên bàn hai chiếc nhẫn kim cương kèm tờ giấy tiễn, nhẹ tay như người ta thanh toán một bữa ăn.
```

**`T158`** (`NGƯỜI DẪN`) -> `voice/T158_narrator_sc37.wav`
```text
Huyền nhìn hai chiếc nhẫn rất lâu — rồi đẩy thẳng chúng ngược về phía hắn.
```

### `SC-38` — Từ chối và bỏ về · `T159–T161`
- **Diễn xuất:** Kiêu hãnh, rõ chữ; rồi người dẫn hạ giọng.
- **Âm thanh / nhịp cảnh:** mưa to.

**`T159`** (`HUYỀN`) -> `voice/T159_huyen_sc38.wav`
```text
Anh cất đi. Em mất nhiều thứ rồi, nhưng không nhận tiền bố thí để anh đi yên thân đâu.
```

**`T160`** (`NGƯỜI DẪN`) -> `voice/T160_narrator_sc38.wav`
```text
Cô bước ra giữa cơn mưa đêm, trong túi còn đúng mấy hào.
```

**`T161`** (`NGƯỜI DẪN`) -> `voice/T161_narrator_sc38.wav`
```text
Không nơi nào để đi, đêm ấy cô lại phải lê bước về đúng ngôi nhà vừa nhốt mình dưới bếp.
```

### `SC-39` — Xó bếp dài ngày · `T162–T163`
- **Diễn xuất:** Mệt, chậm, rồi bật lên quyết tâm.
- **Âm thanh / nhịp cảnh:** nước nhỏ giọt.

**`T162`** (`NGƯỜI DẪN`) -> `voice/T162_narrator_sc39.wav`
```text
Cửa trước đã khóa, cô vòng vào bằng cửa bếp. Vài hôm sau, cô nghe tin ông Tân đã thu xếp vào Sài Gòn để kịp chuyến tàu sang Pháp.
```

**`T163`** (`HUYỀN`) -> `voice/T163_huyen_sc39.wav`
```text
[measured] Không thể để hắn phủi tay nhẹ thế được. Mình phải vào tận nơi bắt hắn nhìn mặt mình một lần nữa.
```

### `SC-40` — Bán nữ trang · `T164–T166`
- **Diễn xuất:** Quyết liệt, thực tế.
- **Âm thanh / nhịp cảnh:** cân vàng.

**`T164`** (`NGƯỜI DẪN`) -> `voice/T164_narrator_sc40.wav`
```text
Đồ của hồi môn — tức nữ trang cha mẹ trao cho ngày cưới — nay chỉ còn lại một đôi vòng và cái kiềng đeo cổ.
```

**`T165`** (`HUYỀN`) -> `voice/T165_huyen_sc40.wav`
```text
Ông cân giúp tôi. Tôi bán cả.
```

**`T166`** (`NGƯỜI DẪN`) -> `voice/T166_narrator_sc40.wav`
```text
Chỗ vàng bạc cuối cùng ấy đổi được một xấp tiền, vừa đủ tấm vé tàu vào thẳng Sài Gòn.
```

### `SC-41` — Đường tìm người · `T167–T170`
- **Diễn xuất:** Nhịp hành trình cạn dần.
- **Âm thanh / nhịp cảnh:** bánh xe lửa.

**`T167`** (`NGƯỜI DẪN`) -> `voice/T167_narrator_sc41.wav`
```text
Đặt chân đến đất Sài Gòn xa lạ, cô hỏi qua nhà ga, qua mấy dãy nhà trọ, tiền trong túi vơi đi từng ngày. Mãi mới lần ra được căn nhà ông Tân đang ở tạm.
```

**`T168`** (`HUYỀN`) -> `voice/T168_huyen_sc41.wav`
```text
Nhắn với ông Tân là có người từ Hà Nội vào đợi.
```

**`T169`** (`NGƯỜI HẦU`) -> `voice/T169_nguoihau_sc41.wav`
```text
[measured] Ông chủ đi vắng ạ.
```

**`T170`** (`NGƯỜI DẪN`) -> `voice/T170_narrator_sc41.wav`
```text
Trên khung cửa sổ gác hai, có bàn tay vừa vội vàng kéo sập tấm rèm lại.
```

### `SC-42` — Chặng 4 — Trụy lạc · `T171–T172`
- **Diễn xuất:** [NO-HUMOR] Nặng, ngắt rõ.
- **Âm thanh / nhịp cảnh:** lặng 0,8 s trước câu.

**`T171`** (`NGƯỜI DẪN`) -> `voice/T171_narrator_sc42.wav`
```text
[sober] Chặng bốn bắt đầu từ buổi tối hôm ấy. Không người thân ở Sài Gòn, không tiền mua vé về Bắc, cha mẹ ở quê thì đã đoạn tuyệt.
```

**`T172`** (`NGƯỜI DẪN`) -> `voice/T172_narrator_sc42.wav`
```text
Hết sạch chỗ trú chân, cô lang thang ngoài phố đêm thì gặp một người đàn bà chủ nhà trọ.
```

### `SC-43` — Không còn đường lui · `T173–T178`
- **Diễn xuất:** Bà chủ ngọt mà đanh; giới thiệu rõ bà trước khi thoại.
- **Âm thanh / nhịp cảnh:** tiếng quạt giấy.

**`T173`** (`NGƯỜI DẪN`) -> `voice/T173_narrator_sc43.wav`
```text
Bà chủ ấy quen nhìn người cùng đường. Bà đón Huyền vào, dọn cơm nóng tận tay.
```

**`T174`** (`BÀ CHỦ`) -> `voice/T174_bachu_sc43.wav`
```text
[warmly] Cháu đói thì ăn đi đã. Tiền nong tính sau.
```

**`T175`** (`NGƯỜI DẪN`) -> `voice/T175_narrator_sc43.wav`
```text
[dryly] Đúng ba hôm sau, tiền nong được tính thật — cả tiền ăn, tiền ở lẫn tiền thuốc men.
```

**`T176`** (`BÀ CHỦ`) -> `voice/T176_bachu_sc43.wav`
```text
Giờ cô lấy gì trả tôi? Thôi, ở lại đây làm. Cơm, áo, giường nằm có cả — đời này ai chẳng bán một thứ gì.
```

**`T177`** (`BÀ CHỦ`) -> `voice/T177_bachu_sc43.wav`
```text
[dryly] Người ta bán chữ, bán hàng. Mình bán nụ cười. Khác nhau mỗi cái biển hiệu.
```

**`T178`** (`NGƯỜI DẪN`) -> `voice/T178_narrator_sc43.wav`
```text
Bà ta chẳng cần lớn tiếng dọa nạt. Chỉ cần một món nợ không trả nổi là đủ khóa cửa.
```

### `SC-44` — Vào làng chơi · `T179–T183`
- **Diễn xuất:** Huyền cười đắng, tỉnh táo.
- **Âm thanh / nhịp cảnh:** tiếng ngòi bút.

**`T179`** (`HUYỀN`) -> `voice/T179_huyen_sc44.wav`
```text
[dryly] Cha tôi gả tôi, chồng tôi dùng tôi, người tình trả giá tôi. Giờ đến bà.
```

**`T180`** (`BÀ CHỦ`) -> `voice/T180_bachu_sc44.wav`
```text
Ở đây ít ra cô biết rõ giá của mình.
```

**`T181`** (`HUYỀN`) -> `voice/T181_huyen_sc44.wav`
```text
Bà ghi sổ đi. Đừng ghi tên thật.
```

**`T182`** (`NGƯỜI DẪN`) -> `voice/T182_narrator_sc44.wav`
```text
Bà chủ chấm mực, viết một cái tên khác. Từ nét bút ấy, cô con gái ông phán chính thức bước vào làng chơi.
```

**`T183`** (`NGƯỜI DẪN`) -> `voice/T183_narrator_sc44.wav`
```text
Câu nói của bà chủ đau nhất ở chỗ nó đúng một nửa — ngoài kia, người ta dùng cô mà còn chẳng cần sòng phẳng.
```

### `SC-45` — Đêm đầu tiên · `T184`
- **Diễn xuất:** [NO-HUMOR] Rất chậm.
- **Âm thanh / nhịp cảnh:** không nhạc; lặng 1,6 s cuối cảnh.

**`T184`** (`NGƯỜI DẪN`) -> `voice/T184_narrator_sc45.wav`
```text
[sober] Đêm đầu tiên sau cánh cửa đèn đỏ, cô mở trang sau của cuốn vở học trò cũ, viết vỏn vẹn một dòng: hôm nay tôi không soi gương.
```

### `SC-46` — Khách đủ hạng · `T185–T189`
- **Diễn xuất:** Châm biếm khách, nhịp dồn.
- **Âm thanh / nhịp cảnh:** tiếng chén, cười khàn.

**`T185`** (`NGƯỜI DẪN`) -> `voice/T185_narrator_sc46.wav`
```text
Từ đó, khách tìm tới đủ hạng: có ông ban ngày giảng luân lý, có ông làm thơ ca ngợi sự trinh tiết.
```

**`T186`** (`KHÁCH`) -> `voice/T186_khach_sc46.wav`
```text
Cái nhà này thật là nỗi nhục của phong hóa!
```

**`T187`** (`KHÁCH`) -> `voice/T187_khach_sc46.wav`
```text
Cho thêm ấm trà.
```

**`T188`** (`NGƯỜI DẪN`) -> `voice/T188_narrator_sc46.wav`
```text
[dryly] Nói cho dễ hiểu: ông ta vừa chê chỗ này làm hỏng đạo đức xã hội xong, đã ngồi lại tới tận hai giờ sáng — về sau cùng.
```

**`T189`** (`NGƯỜI DẪN`) -> `voice/T189_narrator_sc46.wav`
```text
Ban đêm họ gặp nhau ở đây, và ai cũng giả vờ không nhận ra ai. Tiện thật.
```

### `SC-47` — Sành sỏi dần · `T190–T192`
- **Diễn xuất:** Mệt, đều; cầu nối chuyển ngược về Hà Nội.
- **Âm thanh / nhịp cảnh:** nắp hộp phấn; chuyển nền âm ga tàu ngắn ở cuối cảnh.

**`T190`** (`BÀ CHỦ`) -> `voice/T190_bachu_sc47.wav`
```text
Cười lên. Mắt cũng phải cười.
```

**`T191`** (`HUYỀN`) -> `voice/T191_huyen_sc47.wav`
```text
Cười thế này được chưa ạ?
```

**`T192`** (`NGƯỜI DẪN`) -> `voice/T192_narrator_sc47.wav`
```text
Được đến mức chính cô cũng không phân biệt nổi đâu là giả. Nửa năm sau, món nợ của Huyền bị sang tay cho một nhà đèn đỏ lớn ngoài Hà Nội — cô lại quay về đúng thành phố cũ, chỉ khác cái tên.
```

### `SC-48` — Tiền và tủi nhục · `T193–T194`
- **Diễn xuất:** Đều, chua.
- **Âm thanh / nhịp cảnh:** tiếng tiền giấy.

**`T193`** (`HUYỀN`) -> `voice/T193_huyen_sc48.wav`
```text
Trả bà chủ, trả tiền áo, trả tiền phấn. Còn lại ba đồng.
```

**`T194`** (`NGƯỜI DẪN`) -> `voice/T194_narrator_sc48.wav`
```text
Nợ cũ vừa vơi đi một đồng thì bà chủ đã biên thêm món mới vào sổ.
```

### `SC-49` — Bệnh và sợ hãi · `T195–T197`
- **Diễn xuất:** Nhỏ, thương.
- **Âm thanh / nhịp cảnh:** ho khan.

**`T195`** (`NGƯỜI DẪN`) -> `voice/T195_narrator_sc49.wav`
```text
Rồi cô đổ bệnh. Thầy thuốc bắt mạch xong, kê đơn, nhưng không nhìn thẳng vào mắt cô.
```

**`T196`** (`HUYỀN`) -> `voice/T196_huyen_sc49.wav`
```text
Còn chữa được không, thưa thầy?
```

**`T197`** (`NGƯỜI DẪN`) -> `voice/T197_narrator_sc49.wav`
```text
Ông bảo còn, nếu được nghỉ. Về tới nhà, bà chủ hỏi lại một câu: nghỉ thì ai trả nợ.
```

### `SC-50` — Bạn cũ xa lánh · `T198–T201`
- **Diễn xuất:** Lạnh, ngắn.
- **Âm thanh / nhịp cảnh:** phố ban ngày.

**`T198`** (`NGƯỜI DẪN`) -> `voice/T198_narrator_sc50.wav`
```text
Một chiều đi mua thuốc ngoài phố Hà Nội, cô bất ngờ chạm mặt cô bạn thân từng rủ mình đi khiêu vũ năm nào.
```

**`T199`** (`BẠN GÁI`) -> `voice/T199_bangai_sc50.wav`
```text
Huyền? Không, chắc tôi nhầm người.
```

**`T200`** (`HUYỀN`) -> `voice/T200_huyen_sc50.wav`
```text
Vâng. Chị nhầm.
```

**`T201`** (`NGƯỜI DẪN`) -> `voice/T201_narrator_sc50.wav`
```text
Cô bạn kéo tay chồng rảo bước thật nhanh, như sợ mang tiếng với người đi đường.
```

### `SC-51` — Nhớ Nàng Thơ · `T202–T203`
- **Diễn xuất:** Đau, tự cười.
- **Âm thanh / nhịp cảnh:** trống trường vang xa rồi tắt.

**`T202`** (`NGƯỜI DẪN`) -> `voice/T202_narrator_sc51.wav`
```text
Trở về căn phòng nhỏ, mở đáy rương ra, vẫn còn chiếc áo dài trắng thời đi học đã ngả màu vàng.
```

**`T203`** (`HUYỀN`) -> `voice/T203_huyen_sc51.wav`
```text
Mặc không vừa nữa. Vứt thì không nỡ.
```

### `SC-52` — Cuốn vở bắt đầu · `T204–T205`
- **Diễn xuất:** Chậm, sáng lên một ý chí.
- **Âm thanh / nhịp cảnh:** mưa nhỏ, ngòi bút.

**`T204`** (`NGƯỜI DẪN`) -> `voice/T204_narrator_sc52.wav`
```text
Cũng trong đêm mưa ấy, Huyền gạt sang một bên mấy dòng rời rạc cũ, lật những trang giấy còn trắng tinh ở đầu cuốn vở để viết lại trọn đời mình theo đúng thứ tự.
```

**`T205`** (`HUYỀN`) -> `voice/T205_huyen_sc52.wav`
```text
Tôi tên là Huyền. Tôi viết tên thật, lần này thôi.
```

### `SC-53` — Viết để cảnh tỉnh · `T206–T209`
- **Diễn xuất:** Đọc chữ viết, miệng không nhép.
- **Âm thanh / nhịp cảnh:** giọng gần, khô, không vang.

**`T206`** (`HUYỀN`) -> `voice/T206_huyen_sc53.wav`
```text
Nếu có cô gái nào đọc đến đây, xin cứ hỏi. Hỏi cho đến khi có người trả lời.
```

**`T207`** (`HUYỀN`) -> `voice/T207_huyen_sc53.wav`
```text
Nếu có bậc cha mẹ nào đọc đến đây, xin nghe con mình nói hết một câu.
```

**`T208`** (`NGƯỜI DẪN`) -> `voice/T208_narrator_sc53.wav`
```text
Cô viết liền mười bảy đêm dưới ngọn đèn dầu leo lét. Đêm nào bà chủ cũng ghi thêm tiền dầu vào sổ.
```

**`T209`** (`NGƯỜI DẪN`) -> `voice/T209_narrator_sc53.wav`
```text
Đúng là mọi thứ đều tính thành nợ — trừ sự thật mà cô giữ được trên từng trang giấy.
```

### `SC-54` — Quay lại khung mở · `T210`
- **Diễn xuất:** Trở lại đêm mở khung, trầm.
- **Âm thanh / nhịp cảnh:** lặng 0,6 s.

**`T210`** (`NGƯỜI DẪN`) -> `voice/T210_narrator_sc54.wav`
```text
Và đó là cuốn vở mà đêm ấy, trong căn phòng đèn đỏ, Huyền đặt thẳng vào tay tôi. Tay cô run, nhưng mắt thì khô ráo.
```

### `SC-55` — Lời Huyền gửi lại · `T211–T213`
- **Diễn xuất:** Khàn, dứt khoát.
- **Âm thanh / nhịp cảnh:** nhạc rất mỏng.

**`T211`** (`HUYỀN`) -> `voice/T211_huyen_sc55.wav`
```text
[measured] Anh cầm lấy. Đừng thương hại tôi, thương hại thì ai cho cũng được.
```

**`T212`** (`HUYỀN`) -> `voice/T212_huyen_sc55.wav`
```text
Chỉ xin kể cho đúng: tôi không sinh ra đã thế này.
```

**`T213`** (`HUYỀN`) -> `voice/T213_huyen_sc55.wav`
```text
Kể cả những chỗ tôi sai. Đừng sửa giúp tôi.
```

### `SC-56` — Quý lặng người · `T214–T216`
- **Diễn xuất:** [NO-HUMOR] Nghẹn rồi buông.
- **Âm thanh / nhịp cảnh:** không nhạc.

**`T214`** (`QUÝ`) -> `voice/T214_quy_sc56.wav`
```text
Ngày xưa anh chỉ biết yêu một Nàng Thơ trong thơ của anh.
```

**`T215`** (`QUÝ`) -> `voice/T215_quy_sc56.wav`
```text
Anh chưa một lần hỏi em đang nghĩ gì.
```

**`T216`** (`HUYỀN`) -> `voice/T216_huyen_sc56.wav`
```text
Hôm nay anh hỏi được rồi đấy. Muộn thôi.
```

### `SC-57` — Người kể khép vở · `T217`
- **Diễn xuất:** Lặng, nặng.
- **Âm thanh / nhịp cảnh:** tiếng gấp bìa; lặng 1,5 s.

**`T217`** (`NGƯỜI DẪN`) -> `voice/T217_narrator_sc57.wav`
```text
Quý đứng lặng, chẳng buồn nhặt chiếc mũ dưới đất. Tôi ôm cuốn vở bằng cả hai tay, rồi hai đứa lẳng lặng bước ra.
```

### `SC-58` — Đêm mưa phố vắng · `T218`
- **Diễn xuất:** Chậm, hình ảnh cuối về Huyền.
- **Âm thanh / nhịp cảnh:** mưa, cửa gỗ.

**`T218`** (`NGƯỜI DẪN`) -> `voice/T218_narrator_sc58.wav`
```text
Cánh cửa gỗ khép lại sau lưng chúng tôi. Ánh đèn đỏ vẫn hắt ra mặt đường ướt — Huyền ở lại bên trong.
```

### `SC-59` — Trang vở cuối · `T219–T220`
- **Diễn xuất:** Đọc chậm, vang nhẹ lời dặn cuối cùng.
- **Âm thanh / nhịp cảnh:** lật trang cuối; lặp âm sắc khô như T010 để mở khóa bookend.

**`T219`** (`NGƯỜI DẪN`) -> `voice/T219_narrator_sc59.wav`
```text
Về đến nhà, tôi mở tới dòng chữ cuối cùng Huyền để lại ở bìa sau.
```

**`T220`** (`HUYỀN`) -> `voice/T220_huyen_sc59.wav`
```text
[measured] Kể từ đầu. Đừng cắt lấy đoạn giữa rồi kết tội tôi.
```

### `SC-60` — Bình minh Hà Nội · `T221`
- **Diễn xuất:** Sáng, chua nhẹ.
- **Âm thanh / nhịp cảnh:** tiếng rao, xe kéo.

**`T221`** (`NGƯỜI DẪN`) -> `voice/T221_narrator_sc60.wav`
```text
Ngoài phố trời vừa hửng sáng. Xe kéo lại chạy, hàng phở lại mở, bao người lương thiện lại bắt đầu một ngày sạch sẽ và bận rộn — như thể đêm qua chẳng có chuyện gì.
```

### `SC-61` — Thẻ đúc kết · `T222–T226`
- **Diễn xuất:** Liệt kê có ngắt, không kết tội.
- **Âm thanh / nhịp cảnh:** bốn nhịp trống nhẹ.

**`T222`** (`NGƯỜI DẪN`) -> `voice/T222_narrator_sc61.wav`
```text
Bốn chặng đời trong cuốn vở khép lại thành một vòng khép kín: một đứa trẻ hỏi mà không ai đáp, một thiếu nữ ra phố không ai dặn.
```

**`T223`** (`NGƯỜI DẪN`) -> `voice/T223_narrator_sc61.wav`
```text
Một người vợ bị chồng đẩy ra tiếp khách, rồi một người đàn bà bị khóa chân bằng cuốn sổ nợ.
```

**`T224`** (`NGƯỜI DẪN`) -> `voice/T224_narrator_sc61.wav`
```text
Vậy lỗi ở ai? Ở Huyền — người đã tò mò, đã yêu, đã vụng trộm, đã không chịu ngồi im trong lồng?
```

**`T225`** (`NGƯỜI DẪN`) -> `voice/T225_narrator_sc61.wav`
```text
Ở cha mẹ giấu giếm rồi ép gả? Ở Kim đem vợ làm mồi, Tân mua tình bằng nhẫn, bà chủ giữ người bằng nợ?
```

**`T226`** (`NGƯỜI DẪN`) -> `voice/T226_narrator_sc61.wav`
```text
Hay ở cả một xã hội Âu hóa nửa mùa — miệng hô tự do, tay vẫn giữ nguyên xiềng xích?
```

### `SC-62` — Hỏi khán giả · `T227–T229`
- **Diễn xuất:** Hỏi thật, chờ câu trả lời.
- **Âm thanh / nhịp cảnh:** lặng 1,0 s sau câu hỏi.

**`T227`** (`NGƯỜI DẪN`) -> `voice/T227_narrator_sc62.wav`
```text
Tôi không giảng đạo. Vũ Trọng Phụng cũng không. Tôi chỉ hỏi bạn một câu.
```

**`T228`** (`NGƯỜI DẪN`) -> `voice/T228_narrator_sc62.wav`
```text
Theo bạn, chỉ cần một người trong câu chuyện này làm khác đi, thì đó là ai — và ở khoảnh khắc nào?
```

**`T229`** (`NGƯỜI DẪN`) -> `voice/T229_narrator_sc62.wav`
```text
Viết cho tôi ở phần bình luận. Kể cả khi bạn nghĩ lỗi có một phần của Huyền.
```

### `SC-63` — Tease series · `T230–T231`
- **Diễn xuất:** Ấm, mời, không lấn bi kịch.
- **Âm thanh / nhịp cảnh:** nhạc chủ đề nhẹ.

**`T230`** (`NGƯỜI DẪN`) -> `voice/T230_narrator_sc63.wav`
```text
[warmly] Hẹn gặp bạn ở tác phẩm văn học Việt tiếp theo, trên kênh Thế Giới Truyện Cổ Tích.
```

**`T231`** (`NGƯỜI DẪN`) -> `voice/T231_narrator_sc63.wav`
```text
Nơi những số phận cũ được kể lại cho đúng, không tô hồng, không kết tội vội.
```

### `SC-64` — Credits · `T232`
- **Diễn xuất:** Trung tính, rõ.
- **Âm thanh / nhịp cảnh:** nhạc tắt dần.

**`T232`** (`NGƯỜI DẪN`) -> `voice/T232_narrator_sc64.wav`
```text
Kể lại theo tiểu thuyết Làm Đĩ của nhà văn Vũ Trọng Phụng — đăng dài kỳ năm một chín ba sáu, in sách năm một chín ba chín.
```

---

## 5. Voice Quality Gate

| Kiểm mục | Phương pháp | Kết quả | Ghi chú |
| :--- | :--- | :--- | :--- |
| Đồng bộ `05` ↔ `05b` & thẻ | `check_voice_sync.py`, `strip_voice_tags.py` | **PASS** (`2026-12-22`) | `[SINGLE_STREAM] §3b=0, §4=232, §4b=0, tagged=102 (44.0%)` |
| Hàng rào diễn xuất (`Common` + `AMN-16`) | `check_voice_acting.py --profile amn16` | **OK (`0` fail, `0` warn)** (`2026-12-22`) | `VA-C01`: `12/12` vai · `VA-C06`: sạch `SC-20, 21, 42, 45, 56` · `VA-C07`: `5` nhóm tag (`T003`, `T004`, `T007`, `T016`, `T030` — đều nằm trong spike `SC-01..07`) |
| An toàn nội dung (`EDSA`) | `check_script_safety.py --lang vi` | **OK (`0` fail, `0` warn)** (`2026-12-22`) | `INFO SS-04`: `T094` (`self_harm`), `T009/T182/T232` (`sexual_adult`) — `SC-06..08` sạch `0` cảnh báo |
| Đọc nhầm thẻ và tên riêng | Scribe STT / Whisper local | Chưa chạy | Chạy sàng sau khi chốt `Voice ID` & gen take spike |
| Nghe thử `Scratch A/B` (`4` giọng spike) | Owner nghe `1×` (`10` `.mp3` local tại `voice/audition/`) | **PASS (`2026-12-22`)** | `Minh Khôi`, `Ngọc Huyền`, `Hoàng Sơn`, `Ms Quin` đều đạt; đã gen đủ **`33/33` `.mp3` `SC-01..07`** tại `long/vi/voice/` ([spike_sc01_07_durations.json](voice/spike_sc01_07_durations.json)) |
| Thời lượng và chi phí thật | `gen_elevenlabs_tts.py` + `ffprobe` (`SC-01..07`) | **Đã đo `33/33` file `.mp3` spike** (`2026-12-22`) | `SC-01..07`: **`240,56 s` VO + `18,35 s` nghỉ = `258,91 s` (`4,32` phút)** · tốc độ đo thật **`Minh Khôi` = `228,3` tiếng/phút** → dự phóng full `232` câu **`~20,8` phút** |

### 5a. Danh sách Re-render / Kiểm lại *(cập nhật `2026-12-22` — sau review độc lập `V-01..V-10`)*
- **Trạng thái kho audio bản dài:** chưa chạy batch `232` câu (`0` take full batch để kế thừa `PASS`).
- **Voice ID đã chốt cho spike `SC-01..07` (`4/12` vai, lưu ở [voices.json](voices.json)):** `NGƯỜI DẪN` (`Minh Khoi – Natural Storyteller`), `HUYỀN` (`Ngọc Huyền`), `QUÝ` (`Hoàng Sơn`), `MẸ HUYỀN` (`Ms Quin`); `8` vai còn lại chưa chốt. *(Đã loại `Trọng Nhân` ngày `2026-12-22` vì giọng quá chuyên nghiệp/mất tự nhiên.)*
- **Sửa theo review độc lập (`V-01..V-10`):** `T004` (`[sober]`), `T010` (`[measured]` khớp bookend `T220`), `T020` (`[dryly]`), `T030` (`[dryly]`), `T031` (`[sober]`), `T033` (`[thoughtful]`), `T169` (`[measured]`), bổ sung `§3a` bảng `5` yếu tố (`SC-01..07`), ghi rõ cặp `TTS → Subtitle` ở `§2`, tách `voices.json` cho `--voice-map`.
- **Hồ sơ thiếu trước Layer 6 / Full Render:** chưa có `long/vi/06_VISUAL_STORYBOARD.md`, `long/vi/06b_AUDIO_DESIGN.md`.


---

## 6. Đạo diễn lại theo phân tích cảnh (SC-08..64)

# 05B đạo diễn lại — Cảnh 08–21 (T034–T100)

Nguyên tắc: đạo diễn cảnh, không minh họa nhãn cảm xúc của thoại. Tiết chế mặc định, câu đau đọc phẳng, im lặng có thời lượng và mục đích, tag chỉ khi đổi cách diễn. Chưa gen giọng, chờ owner duyệt credit (Tier C). Take cũ ngoài danh sách gen lại thì giữ.

## SC-08 Hai mặt trong nhà (T034–T039)
- Câu hỏi: lễ giáo áp lên ai, ai được miễn. Muốn/giấu: cha muốn uy quyền, giấu thiên vị; Huyền muốn công bằng, giấu sợ. Dịch chuyển: khán giả thấy câu hỏi đúng bị dập bằng hai chữ. Điểm chuyển: T037 "Ăn đi." Cấm lặp: thoại đã nói lễ/nhường, giọng cha không giảng đạo, người dẫn không chua thêm.
- Giọng: T034 bổ sung, kể đều, mềm ở bà hai rồi cứng lại đúng nhịp câu. T035 phẳng như phán quyết, không tag. T036 trong trẻo, thật thà, bỏ [curious] thừa. Lặng 0,8s trước T037; T037 cụt, thấp, không quát. Lặng 1,0s sau T037 cho tiếng đũa chùng. T038 khô, T039 chậm dần.
- Gen lại: T036 (bỏ tò mò diễn), T037 (cụt và lạnh hơn).

## SC-09 Tân thời va lễ giáo (T040–T042)
- Câu hỏi: phố đổi mới, cô gái có được đổi mới theo không. Muốn/giấu: thành phố phô trương, giấu khoảng trống giáo dục giới tính. Điểm chuyển: T042. Cấm lặp: danh sách tân thời đã đủ màu, giọng không reo hò. Dịch chuyển: khán giả từ say màu tân thời sang thấy khoảng trống không ai dạy.
- Giọng: T040 nhanh, sáng, bỏ [excited] gào; T041 nhẹ; lặng 0,6s trước T042, T042 phẳng, chậm, phản biện nhịp phố.
- Gen lại: T040, T042.

## SC-10 Ra đời (T043–T044)
- Câu hỏi: bước ra phố là tự do hay phơi bày. Dịch chuyển: Huyền từ sau rèm ra không gian công cộng. Cấm lặp: không đọc như thẻ chương trang trọng.
- Giọng: đều, ấm vừa, lặng 0,85s cuối cảnh như cánh cổng mở.
- Gen lại: không.

## SC-11 Bạn gái tân thời (T045–T052)
- Câu hỏi: ai dạy cô gái sống trong thời mới. Muốn/giấu: bạn gái muốn kéo Huyền ra, giấu rủi ro; Huyền muốn đi, giấu sợ mẹ. Điểm chuyển: T051 nhìn guốc mộc. Cấm lặp: không diễn rụt rè bằng run giọng. Dịch chuyển: Huyền từ được rủ rê sang tự quyết bước ra.
- Giọng: T046 giòn, nhanh; T047 nhỏ nhưng rõ; T048 trêu khô; T049 phẳng thật thà; T050 gọn; lặng 0,7s ở T051; T052 quyết định đọc chậm.
- Gen lại: T047 (bỏ [curious]), T051–T052 nếu take cũ nhanh.

## SC-12 Đổi áo đổi đời (T053–T056)
- Câu hỏi: tự do nhìn thấy trong gương có thật không. Muốn/giấu: Huyền muốn được nhìn như người lớn; Quý muốn được thấy, giấu mình sau cột điện. Điểm chuyển: T056 người thật bước vào nhà. Cấm lặp: son áo đã nói đẹp, giọng không xuýt xoa. Dịch chuyển: từ đẹp trong gương sang bị nhìn ngoài đời.
- Giọng: T053 sáng, tiết chế; T054 hụt hơi nhẹ, bỏ [sad] sướt; T055 trêu khô một nhịp; T056 chậm, giấu thông tin tới cuối câu.
- Gen lại: T054.

## SC-13 Lưu xuất hiện (T057–T061)
- Câu hỏi: người nghèo tử tế có chỗ trong nhà giàu chuộng bề ngoài không. Muốn/giấu: Lưu muốn ở nhờ và giữ lễ, giấu tình cảm; Huyền muốn được nghe hết câu. Điểm chuyển: T061. Cấm lặp: không tô Lưu thành thánh bằng giọng ấm quá. Dịch chuyển: Lưu từ người ở nhờ thành người đầu tiên nghe Huyền hết câu.
- Giọng: T057–T058 kể hiền, bỏ [warmly] đậm; T059 lễ phép, ngắn; T060 khô hài nhẹ; lặng 0,6s trước T061, đọc phẳng mà nặng.
- Gen lại: T058, T061.

## SC-14 Gần gũi (T062–T068)
- Câu hỏi: tình yêu không tài sản có đủ làm chỗ dựa không. Muốn/giấu: cả hai muốn trốn khỏi hôn nhân sắp đặt, giấu sợ nghèo và sợ cha. Điểm chuyển: T067 lời hứa không đổi chác. Cấm lặp: không sến, không thì thầm gợi tình. Dịch chuyển: từ gần gũi sang lời hứa có điều kiện kinh tế.
- Giọng: đối đáp chậm, rõ, khoảng lặng 0,6s trước T064 và T067. T064 quyết nhưng nhỏ; T066 hỏi thẳng, bỏ [curious]; T067 phẳng, chắc; T068 mỉm cười trong giọng, không cười thành tiếng.
- Gen lại: T066, T068.

## SC-15 Đêm không ngủ (T069–T070)
- Câu hỏi: thiếu hiểu biết và cấm đoán đẩy người trẻ tới đâu. Dịch chuyển: từ hy vọng sang bước qua ranh giới. Cấm lặp: không gợi dục, không nhạc/giọng run.
- Giọng: rất chậm, phẳng, lặng 1,2s giữa hai câu; T070 hạ dần cuối câu.
- Gen lại: T070 nếu take cũ kịch tính.

## SC-16 Vượt ranh giới (T071–T073)
- Câu hỏi: sau đêm ấy, ai chịu trách nhiệm. Muốn/giấu: Huyền muốn tính chuyện thật, giấu hoảng; người dẫn giấu chi tiết theo đúng cuốn vở. Điểm chuyển: T073 Huyền chủ động. Cấm lặp: không kể thêm điều script đã từ chối kể. Dịch chuyển: Huyền từ bị cuốn theo sang chủ động tính chuyện thật.
- Giọng: T071 tôn trọng, khô; T072 nhẹ; T073 rõ, thực tế, không khóc.
- Gen lại: không.

## SC-17 Giấu giếm (T074–T076)
- Câu hỏi: bí mật sống được bao lâu trong nhà có người mẹ quan sát. Muốn/giấu: Huyền giấu thư; mẹ giấu nghi ngờ sau câu hỏi sách. Điểm chuyển: T076 câu đáp quá ngoan. Cấm lặp: không diễn tim đập bằng giọng gấp. Dịch chuyển: bí mật từ thư giấu sang câu đáp quá ngoan tự tố cáo.
- Giọng: T074 nhanh vừa rồi chậm ở tiếng guốc; T075 bình thường đến đáng sợ, bỏ [curious]; lặng 0,7s; T076 ngoan, phẳng.
- Gen lại: T075.

## SC-18 Bàn trốn (T077–T082)
- Câu hỏi: kế hoạch ngây thơ có thắng được nhà giàu không. Muốn/giấu: hai người muốn trốn, giấu sợ tiền không đủ. Điểm chuyển: T082 thứ Năm. Cấm lặp: không reo vui ở tiền vé tàu. Dịch chuyển: kế hoạch trốn từ hy vọng sang hạn chót lạnh.
- Giọng: T078 rõ, tự hào nhỏ, bỏ [excited]; T079–T080 hài khô, bỏ [chuckles] thành tiếng; T081 chắc; lặng 0,8s trước T082, T082 phẳng, lạnh dần.
- Gen lại: T078, T080, T082.

## SC-19 Tin định hôn (T083–T092)
- Câu hỏi: con gái là người hay món hàng đổi lấy ô tô. Muốn/giấu: cha muốn mối giàu, giấu rằng chưa hỏi vợ; Huyền muốn được thương, giấu chuyện Lưu. Điểm chuyển: T090 hỏi ngược về mẹ. Cấm lặp: không quát tháo liên tục, không khóc lóc. Dịch chuyển: hôn nhân từ tin vui nhà giàu sang món hàng đổi ô tô.
- Giọng: T084 phán quyết phẳng, bỏ [confident] khoe; T085 châm biếm khô; T086 rõ, không [surprised] diễn; T087 gắt ngắn; T088 nhỏ, thẳng, bỏ [sad]; T089 đều như lẽ thường; lặng 0,9s trước T090, T090 trong, chậm; lặng 1,2s sau T090; T091–T092 khô, lạnh.
- Gen lại: T084, T086, T088, T090.

## SC-20 Lưu tuyệt vọng (T093–T096) [NO-HUMOR]
- Câu hỏi: ai khép hai cánh cửa cùng lúc. Dịch chuyển: từ kế hoạch trốn sang mất mát không cứu được. Điểm chuyển: T094 tin chết, T095 lá thư chưa bóc. Cấm lặp: không lãng mạn hóa, không tag buồn, không nhạc dâng.
- Giọng: thẳng, chậm, phẳng. Lặng 1,4s sau T094, 1,6s sau T096 đúng script. T095 bỏ [sad], đọc như vật chứng. T096 rõ từng mệnh đề, không giảng đạo.
- Gen lại: T094, T095, T096.

## SC-21 Tang tóc lặng (T097–T100) [NO-HUMOR]
- Câu hỏi: nỗi đau có được phép hiện diện trong nhà này không. Muốn/giấu: mẹ muốn giữ thể diện, giấu thương con; Huyền giấu khóc sau câu vâng. Điểm chuyển: T099 "Con nín." Cấm lặp: không diễn khóc, hình và lặng gánh. Dịch chuyển: đau buồn từ được khóc sang bị cấm hiện diện.
- Giọng: T097 lạnh, đều, bỏ [sober] thừa nếu take đã phẳng; T098 nhỏ, nén, bỏ [sad]; lặng 0,9s; T099 ngoan đến rỗng; lặng 1,2s; T100 phẳng như kết án.
- Gen lại: T098, T099, T100.

## Danh sách gen lại chờ duyệt credit
T036, T037, T040, T042, T047, T054, T058, T061, T066, T068, T075, T078, T080, T082, T084, T086, T088, T090, T094, T095, T096, T098, T099, T100. Cộng câu kề theo Request Stitching khi gen. Ưu tiên scratch A/B: T037, T067 giữ, T090, T094, T099.


## Neighbor stitching cụ thể (gen lại kèm câu kề, không thừa hưởng PASS cũ)
| Take gen lại | Neighbor trước | Neighbor sau |
|---|---|---|
| T036 | T035 | T037 |
| T037 | T036 | T038 |
| T040 | T039 | T041 |
| T042 | T041 | T043 |
| T047 | T046 | T048 |
| T051 (điều kiện) | T050 | T052 |
| T052 (điều kiện) | T051 | T053 |
| T054 | T053 | T055 |
| T058 | T057 | T059 |
| T061 | T060 | T062 |
| T066 | T065 | T067 |
| T068 | T067 | T069 |
| T070 (điều kiện) | T069 | T071 |
| T075 | T074 | T076 |
| T078 | T077 | T079 |
| T080 | T079 | T081 |
| T082 | T081 | T083 |
| T084 | T083 | T085 |
| T086 | T085 | T087 |
| T088 | T087 | T089 |
| T090 | T089 | T091 |
| T094 | T093 | T095 |
| T095 | T094 | T096 |
| T096 | T095 | T097 |
| T098 | T097 | T099 |
| T099 | T098 | T100 |
| T100 | T099 | T101 |

## Tiêu chí nghe quyết định gen hay giữ (chốt trước Tier C)
Nghe take cũ 1× ở tốc độ thật, không nhìn tag. Gen lại nếu một trong các dấu hiệu sau có mặt: (1) cảm xúc bề mặt nghe rõ hơn nội dung câu, ví dụ buồn/run/reo át chữ; (2) câu đau có khóc, nấc, thở gấp hoặc nhấn kịch; (3) câu hỏi trong trẻo bị diễn tò mò/ngây thơ quá mức; (4) nhịp nhanh hơn câu kề trên 15% làm mất khoảng lặng đã chỉ đạo; (5) tag bị đọc thành tiếng hoặc nuốt chữ. Giữ nếu phẳng, rõ chữ, đúng nhịp kề và im lặng sau câu còn đất. Áp dụng cho take điều kiện T051, T052, T070 và mọi take ngoài danh sách khi nghe scratch. Kết quả nghe ghi PASS/REGEN từng T-ID trước khi xin duyệt credit; chưa nghe thì chưa chốt phạm vi.
# 05B đạo diễn lại — Cảnh 22–35 (T101–T152)

Nguyên tắc: đạo diễn cảnh, không minh họa nhãn cảm xúc của thoại. Tiết chế mặc định, câu đau đọc phẳng, im lặng có thời lượng và mục đích, tag chỉ khi đổi cách diễn. Không gen giọng trong tài liệu này; danh sách T-ID cần gen lại ở cuối, chờ owner duyệt credit (Tier C).

## SC-22 Chặng 3 — Lấy chồng (T101–T102)
- Phân tích: câu hỏi kịch tính là Huyền bước vào đời mới hay bước vào cái lồng mới. Muốn/giấu: nhà muốn xong việc gả; Huyền giấu trống rỗng sau nghi lễ. Dịch chuyển: khán giả từ thương cảm sang dự cảm. Cấm lặp: thoại đã nói ngày cưới và bước sang nhà chồng, giọng không diễn vui cưới.
- Giọng: T101 người dẫn phẳng, rõ, như đọc biên bản; lặng 0,6s; T102 chậm hơn, hạ cuối câu, không nhấn "chặng ba" kiểu trailer.
- Tag: bỏ `[measured]` thừa, để trống cả hai.
- Tiếng đi kèm: pháo ngắn xa, tắt trước T102.

## SC-23 Đám cưới nhà giàu (T103–T106)
- Phân tích: đám cưới là phiên chợ, cô dâu là món hàng đẹp nhất. Kim muốn khoe; Huyền giấu bằng im lặng tuyệt đối, cô không có thoại. Điểm chuyển ở T106. Dịch chuyển: khán giả từ dự cảm sang thấy rõ hôn nhân là giao dịch. Cấm lặp: thoại đã tả tiệc cưới, hình/giọng không diễn vui cưới, chỉ im lặng của Huyền.
- Giọng: T103 khách ồn ào vừa đủ, không hét; T104 Kim tự mãn trơn tru; T105 người dẫn khô; lặng 0,7s trước T106, đọc phẳng, chậm, để hình gánh nỗi trống.
- Tag: bỏ `[excited]`, `[sad]`; giữ `[dryly]` duy nhất ở T105.
- Im lặng của Huyền là diễn xuất chính của cảnh.

## SC-24 Ở riêng như bà hoàng (T107–T110)
- Phân tích: tự do được ban phát là hình thức giam lỏng sang trọng. Kim muốn vợ thành vật trang trí; Huyền hỏi thật vì chưa hiểu vai của mình. Dịch chuyển: từ tưởng Huyền được tự do sang hiểu tự do ban phát là giam lỏng. Cấm lặp: thoại đã nói ở riêng như bà hoàng, không vẽ xa hoa minh họa thêm.
- Giọng: T107 Kim ban ơn nhẹ nhàng; T108 Huyền trong trẻo, hỏi thật, không tò mò kiểu trẻ con; T109 Kim đáp cụt, hiển nhiên; T110 người dẫn phẳng, "sáng đèn như mở hội" không mỉa thêm.
- Tag: bỏ `[curious]` T108. Lặng 0,6s sau T109 để câu trả lời tự lộ sự trống rỗng.

## SC-25 Kim sùng Âu hóa (T111–T113)
- Phân tích: vợ được giới thiệu như ô tô, và một người khách sắp đổi giá trị món hàng. Kim muốn địa vị; giấu sự lệ thuộc vốn. Dịch chuyển: từ khoe vợ sang thấy Kim lệ thuộc vốn của Tân. Cấm lặp: thoại đã ví vợ như ô tô, hình không chèn ô tô minh họa.
- Giọng: T111 Kim hồ hởi có kiểm soát, không phấn khích; T112 người dẫn deadpan, nhấn nhẹ "dáng trước, máy sau"; T113 hạ giọng, chậm, mở cửa cho Tân.
- Tag: bỏ `[excited]`; giữ `[dryly]` T112. Lặng 0,5s trước "có một người".

## SC-26 Tân xuất hiện (T114–T116)
- Phân tích: kẻ săn mồi bước vào bằng lời ngọt. Tân muốn Huyền và muốn Kim lệ thuộc; giấu tính toán sau hào hoa. Dịch chuyển: từ khách quý sang kẻ săn mồi. Cấm lặp: thoại đã khen, giọng/hình không tán tỉnh lộ thêm.
- Giọng: T114 người dẫn rõ thông tin, không giảng; T115 Tân ấm, chậm, mắt cười trong giọng, không tán tỉnh lộ; T116 người dẫn khô, "lời hay lỗ" đọc phẳng.
- Tag: bỏ `[mischievously]`. Lặng 0,6s sau T115 để lời khen treo trong không khí.

## SC-27 Chồng đưa vợ ra giao thiệp (T117–T121)
- Phân tích: chồng tự tay đẩy vợ vào bàn cờ. Kim muốn mối làm ăn; Huyền muốn hiểu giới hạn; Kim giấu bằng câu mơ hồ. Dịch chuyển: từ giao thiệp xã giao sang chồng đẩy vợ vào bàn cờ. Cấm lặp: thoại đã mơ hồ, không giải thích ẩn ý bằng hình.
- Giọng: T117 Kim tỉnh bơ như dặn việc nhà; T118 Huyền hỏi thẳng, chờ đáp án thật; lặng 0,8s trước T119, Kim né bằng câu cười; T120 người dẫn phẳng; T121 chậm, dự báo lạnh.
- Tag: bỏ `[confused]`, `[dryly]` ở T119 vì sự tỉnh bơ nằm ở nhịp lặng, không ở nhãn.

## SC-28 Vụng trộm bắt đầu (T122–T128)
- Phân tích: Huyền không ngã vì lời ngọt, cô ngã vì được hỏi han sau mất mát. Tân muốn chinh phục; Huyền giấu cô đơn sau câu đùa sắc. Dịch chuyển: từ được hỏi han sang ngã lòng. Cấm lặp: thoại đã đối đáp, không gợi dục literal, trọng tâm lắng nghe.
- Giọng: T122 người dẫn đều; T123 Tân gần, ấm; T124 Huyền sắc, mỉm cười trong giọng; T125 Tân diễn ngạc nhiên vừa đủ, không lố; T126 Huyền đùa khô; T127 Tân hạ giọng thật giả lẫn lộn; lặng 0,8s trước T128, người dẫn chậm, thương mà không sướt.
- Tag: bỏ `[curious]`, `[surprised]`, `[dryly]`; nhịp đối đáp tự mang hài.
- Không gợi dục: giọng gần nhưng sạch, trọng tâm là được lắng nghe.

## SC-29 Kim khen vợ tân thời (T129–T131)
- Phân tích: kẻ khoe hàng không biết hàng đã tự đi. Kim muốn tự hào; khán giả biết nhiều hơn nhân vật. Dịch chuyển: khán giả biết nhiều hơn Kim, tự hào thành châm biếm. Cấm lặp: thoại đã khen rộng, không thêm hình minh họa tự do.
- Giọng: T129 Kim lớn tiếng tự mãn vừa đủ; lặng 0,7s; T130 "Rộng thật" phẳng tuyệt đối, hai chữ như dấu chấm; T131 đều, lạnh dần.
- Tag: bỏ `[excited]`; giữ `[dryly]` T130, đây là chỗ tag thật sự đổi cách diễn.

## SC-30 Say men tự do (T132–T134)
- Phân tích: tự do vay mượn bắt đầu đòi lãi bằng tự vấn. Huyền muốn trả thù và muốn được yêu, hai thứ cô không phân biệt nổi. Dịch chuyển: từ say tự do sang tự vấn trả thù hay được yêu. Cấm lặp: thoại đã tự hỏi, nhạc không trả lời thay.
- Giọng: T132 người dẫn nhịp nhanh hơn một chút, trơn tru như lời nói dối; lặng 0,9s; T133 suy nghĩ gần, khô, không thì thầm kịch; T134 phẳng, "gạch đi" chậm.
- Tag: bỏ `[thoughtful]`. Nhạc tắt trước T133, im lặng là câu trả lời chưa có.

## SC-31 Dấu hiệu bị phát hiện (T135–T138)
- Phân tích: cái bẫy sĩ diện tự đóng. Kim muốn kiểm soát tai tiếng; người hầu sợ; lá thư là vật chứng. Dịch chuyển: từ nghi ngờ sang vật chứng lá thư. Cấm lặp: thoại đã nói dấu hiệu, không căng thẳng hóa bằng nhạc.
- Giọng: T135 người dẫn rõ, đều, không căng thẳng hóa; T136 người hầu nhỏ, sợ; lặng 0,6s; T137 "Đưa đây" cụt, lạnh, không quát; T138 chậm từng động tác, "đọc lại lần nữa" lặng 0,5s giữa.
- Tag: bỏ `[measured]`. Căng thẳng nằm ở nhịp chậm lại, không ở giọng run.

## SC-32 Kim bắt gặp (T139–T144)
- Phân tích: đỉnh của chặng, hai người cuối cùng nói thật về bản chất hôn nhân. Kim muốn sĩ diện; Huyền muốn được công nhận là người. Điểm chuyển T142. Dịch chuyển: từ bắt gặp sang hai người nói thật bản chất hôn nhân. Cấm lặp: thoại đã đối chất, không khóc, không nhạc, câu đau đọc phẳng.
- Giọng: T139 Kim bùng nhưng kiểm soát, sĩ diện hơn giận; T140 Huyền hỏi dồn, rõ, không hét; T141 Kim lạnh, rạch ròi như hợp đồng; lặng 0,8s trước T142, Huyền đọc phẳng, chậm, đây là câu đau nhất đọc bình thản nhất; lặng 1,2s sau T142 giữ nguyên; T143 Kim cụt, quyền lực lạnh; T144 Huyền khô, kết luận, không khóc.
- Tag: bỏ `[confident]`, `[measured]`, `[sarcastic]`. Không nhạc.
- Đây là cảnh mẫu tiết chế: càng ít nhãn cảm xúc càng đau.

## SC-33 Giáng xuống con sen (T145–T146)
- Phân tích: hình phạt là xóa địa vị, và mọi cánh cửa đều đóng vì sĩ diện. Không ai muốn cứu; ai cũng muốn tránh tiếng xấu. Dịch chuyển: từ vợ nhà giàu sang con sen, mọi cửa đóng. Cấm lặp: thoại đã nói giáng địa vị, không nhấn thương hại.
- Giọng: T145 người dẫn phẳng, rõ nghĩa "con sen" không nhấn thương hại; lặng 0,7s; T146 chậm, đều, hai cánh cửa đóng lần lượt.
- Tag: bỏ `[sad]`. Không đùa, không nhạc sướt; tiếng chổi tre đều.

## SC-34 Nhẫn nhục chờ tha thứ (T147–T149)
- Phân tích: lòng tốt nhỏ nhất cũng thành nguy hiểm trong nhà này. Người hầu muốn thương; Huyền bảo vệ người hầu bằng từ chối. Dịch chuyển: từ nhẫn nhục sang quyết định liều. Cấm lặp: thoại đã từ chối lòng tốt, không sướt mướt thêm.
- Giọng: T147 người hầu ấm, nhỏ; lặng 0,6s; T148 Huyền nhẹ, dứt khoát, thương người hơn thương mình; T149 người dẫn chậm, mở sang quyết định liều.
- Tag: bỏ `[sad]` T147. Ấm nằm ở âm lượng nhỏ, không ở nhãn buồn.

## SC-35 Tìm Tân cầu cứu (T150–T152)
- Phân tích: Huyền bám vào lời hứa của kẻ săn mồi vì không còn cửa nào khác. Cô muốn được đưa đi; giấu sợ hãi sau câu nhắc lời hứa. Dịch chuyển: từ cầu cứu sang bám lời hứa kẻ săn mồi. Cấm lặp: thoại đã nhắc lời hứa, im lặng chờ đáp là hình chính.
- Giọng: T150 người dẫn đều, tiếng gõ cửa sau câu; lặng 0,8s; T151 Huyền gấp nhưng giữ phẩm giá, không nức nở; lặng 0,7s không ai đáp; T152 nhỏ lại, nhắc lời hứa như đưa ra bằng chứng cuối cùng.
- Tag: bỏ `[sad]` T152. Run nằm ở khoảng lặng chờ đáp, không ở giọng khóc.
- Cắt sang SC-36 trên sự im lặng đó.

## T-ID cần gen lại (chờ owner duyệt credit)
Ưu tiên cao, tag minh họa cảm xúc bề mặt hoặc nhịp sai:
- T103, T106 (bỏ excited/sad, phẳng và lặng)
- T108, T111, T116, T118, T119
- T124, T125, T126 (đối đáp sắc, bỏ nhãn)
- T129, T133, T135, T137
- T140, T142, T144 (đỉnh cảnh 32, đọc phẳng)
- T146, T147, T151, T152

Giữ take hiện có nếu nghe đạt: T101, T102, T104, T105, T107, T109, T110, T112, T113, T114, T115, T117, T120, T121, T122, T123, T127, T128, T130, T131, T132, T134, T136, T138, T139, T141, T143, T145, T148, T149, T150.
Khi gen lại, liệt kê T-ID sửa cộng câu kề trong 05b §5a, không thừa hưởng PASS cũ. Real-ear gate: pending, chưa nghe take mới vì chưa gen.


## Neighbor stitching (§5a, liệt kê cụ thể)
Mỗi take gen lại kèm câu kề trước/sau cùng cảnh khi gen Request Stitching, không thừa hưởng PASS cũ:
T103(kề T104), T106(kề T105), T108(kề T107,T109), T111(kề T112), T116(kề T115), T118(kề T117,T119), T119(kề T118,T120), T124(kề T123,T125), T125(kề T124,T126), T126(kề T125,T127), T129(kề T130), T133(kề T132,T134), T135(kề T136), T137(kề T136,T138), T140(kề T139,T141), T142(kề T141,T143), T144(kề T143), T146(kề T145), T147(kề T148), T151(kề T150,T152), T152(kề T151).

## Tiêu chí nghe chốt danh sách giữ/gen lại
Take ghi "giữ nếu nghe đạt" chỉ giữ khi đạt cả bốn: không nghe ra nhãn cảm xúc bề mặt, nhịp lặng đúng thời lượng ghi, không nhanh hơn take kề quá rõ, đúng tông vai. Trượt một tiêu chí thì đưa vào danh sách gen lại trước khi xin duyệt credit, không để mục điều kiện treo. Nghe kiểm một lượt toàn bộ take giữ, ghi đạt/trượt từng T-ID.

## Phát âm khóa
Giữ nguyên glossary §2 của 05b cũ, cấm IPA trong TTS tiếng Việt, phiên âm Pa-ri/xi-vi/vét không sửa chữ khi gen lại.
# 05B đạo diễn lại — Cảnh 36–49 (T153–T197)

Nguyên tắc: đạo diễn cảnh, không minh họa nhãn cảm xúc. Tiết chế mặc định, câu đau đọc phẳng, im lặng là diễn xuất, tag chỉ khi đổi cách diễn. Không gen giọng ở bước này; danh sách gen lại chờ owner duyệt credit (Tier C).

## SC-36 Tân thoái thác (T153–T156)
- Phân tích: Tân muốn thoát êm, giấu hèn sau danh dự; Huyền muốn một lời thật. Chuyển ở T155 khi hắn tự thú dăm bảy cô. Cấm lặp: không diễn "lạnh lùng" bằng giọng ác.
- Dịch chuyển: khán giả từ hy vọng Tân khác đi sang thấy hắn cũng định giá Huyền như mọi người. Cấm lặp bổ sung: thoại đã tự thú, hình/giọng không thêm phán xét.
- Giọng: T153 lịch sự, tránh mắt bằng nhịp đều. Lặng 0,6s. T154 bỏ [sarcastic], hỏi phẳng, rõ từng chữ, đau nằm ở câu hỏi. T155 Tân nói nhanh hơn, nhẹ như chuyện thường. T156 cụt, thương lượng.
- Gen lại: T154.

## SC-37 Hai nhẫn kim cương (T157–T158)
- Phân tích: tình bị định giá; Huyền từ chối bằng hành động. Cấm lặp: không trầm buồn minh họa.
- Muốn/giấu: Tân muốn mua sự yên ổn; Huyền giấu đau sau hành động đẩy nhẫn. Dịch chuyển: từ tình cảm sang giao dịch bị từ chối. Cấm lặp bổ sung: không nhạc buồn, nhẫn và khoảng lặng nói thay.
- Giọng: lặng 1,0s trước T157, tiếng nhẫn chạm gỗ. T157 bỏ [measured], kể khô như biên bản thanh toán. Lặng 0,8s giữa hai câu. T158 chậm ở "rất lâu", chắc ở "đẩy thẳng".
- Gen lại: T157.

## SC-38 Từ chối và bỏ về (T159–T161)
- Phân tích: kiêu hãnh là thứ cuối cùng còn giữ được. Chuyển từ sắc sang cạn.
- Muốn/giấu: Huyền muốn giữ kiêu hãnh, giấu cạn kiệt. Dịch chuyển: từ sắc sảo sang trống rỗng. Cấm lặp: mưa đã nói buồn, giọng không khóc theo mưa.
- Giọng: T159 bỏ [confident], điềm tĩnh, không lên giọng. T160 bỏ [sad], phẳng, mưa gánh buồn. T161 nhỏ dần, lặng cuối 0,85s.
- Gen lại: T159, T160.

## SC-39 Xó bếp dài ngày (T162–T163)
- Phân tích: nhục chuyển thành quyết tâm truy đuổi một ánh nhìn.
- Muốn/giấu: Huyền muốn một ánh nhìn công nhận, giấu nhục. Dịch chuyển: từ chịu đựng sang truy đuổi. Cấm lặp: không hô quyết tâm, nhịp chắc dần là đủ.
- Giọng: T162 mệt, đều. T163 suy nghĩ gần, bỏ [measured], chắc dần, không hô khẩu hiệu.
- Gen lại: T163.

## SC-40 Bán nữ trang (T164–T166)
- Phân tích: hồi môn thành vé tàu; Huyền tự cắt đường lui.
- Muốn/giấu: Huyền muốn tự quyết, giấu sợ hãi. Dịch chuyển: từ bị động sang tự cắt đường lui. Cấm lặp: thoại đã nói bán nữ trang, không diễn tiếc của.
- Giọng: T164 giải nghĩa khô. Lặng ngắn. T165 ngắn, thực tế, không run. T166 phẳng.
- Gen lại: không, giữ take.

## SC-41 Đường tìm người (T167–T170)
- Phân tích: hy vọng cạn theo tiền; rèm kéo là câu trả lời.
- Muốn/giấu: Huyền muốn tìm lại người, giấu hy vọng đang cạn. Dịch chuyển: hy vọng thành rèm kéo. Cấm lặp: không kể lể hành trình bằng giọng mệt minh họa.
- Giọng: T167 nhịp hành trình đều rồi chậm. T168 giữ phẩm giá. T169 bỏ [measured], lễ phép máy móc. Lặng 0,6s trước T170, kể khẽ.
- Gen lại: T169.

## SC-42 Chặng 4 Trụy lạc (T171–T172) [NO-HUMOR ZONE]
- Phân tích: mọi đường về đóng; người lạ xuất hiện đúng lúc yếu nhất.
- Muốn/giấu: Huyền muốn một lối ra, giấu tuyệt vọng. Dịch chuyển: mọi đường về đóng, nguy cơ mới mở. Cấm lặp: không nhạc bi, không gợi may rủi.
- Giọng: lặng 0,8s trước T171. Giữ [sober] là tag duy nhất của cảnh, ngắt rõ từng mệnh đề mất mát. T172 phẳng, không gợi may rủi.
- Gen lại: không.

## SC-43 Không còn đường lui (T173–T178)
- Phân tích: lòng tốt là mồi của món nợ; bà chủ không cần dọa.
- Muốn/giấu: bà chủ muốn trói nợ, giấu bẫy sau lòng tốt; Huyền muốn được cưu mang. Dịch chuyển: ấm áp thành món nợ. Cấm lặp: không diễn bà chủ ác lộ liễu.
- Giọng: T173 kể ấm vừa đủ để khán giả cũng bị ru. T174 giữ [warmly] nhưng ngọt có tính toán. T175 bỏ [dryly], khô lạnh. T176 ngọt mà đanh, đều. T177 bỏ [dryly], nói như chân lý nghề. T178 phẳng, lặng cuối.
- Gen lại: T175, T177.

## SC-44 Vào làng chơi (T179–T183)
- Phân tích: Huyền gọi tên chuỗi mua bán đời mình và giữ lại cái tên thật.
- Muốn/giấu: Huyền muốn giữ tên thật, giấu thân phận mới. Dịch chuyển: từ nạn nhân sang người gọi tên hệ thống. Cấm lặp: không trầm ngâm minh họa ở T183.
- Giọng: T179 bỏ [dryly], liệt kê đều, mỗi mệnh đề một nhịp. T180 phẳng. T181 bỏ [sad], tỉnh táo, đây là quyết định. T182 kể chậm theo nét bút. T183 bỏ [thoughtful], khô.
- Gen lại: T179, T181, T183.

## SC-45 Đêm đầu tiên (T184) [NO-HUMOR ZONE]
- Phân tích: cô không soi gương vì sợ gặp chính mình.
- Muốn/giấu: Huyền muốn không gặp chính mình. Dịch chuyển: từ quyết định tỉnh táo sang sợ hãi lặng. Cấm lặp: không gương vỡ, không khóc, lặng 1,6s là điểm nhấn.
- Giọng: không nhạc. T184 giữ [sober], rất chậm, ngắt trước "hôm nay tôi không soi gương". Lặng 1,6s cuối cảnh bắt buộc.
- Gen lại: không.

## SC-46 Khách đủ hạng (T185–T189)
- Phân tích: đạo đức giả của khách, châm biếm chỉ nhắm khách.
- Muốn/giấu: khách muốn đạo đức ban ngày và thú vui ban đêm, giấu giả tạo. Dịch chuyển: cười chuyển thành khinh. Cấm lặp: châm biếm không nhắm Huyền, không tag sarcastic.
- Giọng: T185 bỏ [sarcastic], kể như liệt kê khách quen. T186 hô to đạo đức. Lặng 0,5s. T187 nhỏ, thản nhiên, tương phản là tiếng cười. T188 giữ [dryly]. T189 bỏ [sarcastic], "Tiện thật" buông phẳng.
- Gen lại: T185, T189.

## SC-47 Sành sỏi dần (T190–T192)
- Phân tích: nụ cười nghề nuốt mất mặt thật; nợ sang tay đưa cô về Hà Nội.
- Muốn/giấu: Huyền muốn sống sót bằng nghề, giấu mặt thật. Dịch chuyển: nụ cười nghề thành mặt nạ, nợ đưa về Hà Nội. Cấm lặp: không buồn minh họa khi chuyển cảnh.
- Giọng: T190 mệnh lệnh ngắn. T191 cười trong giọng mà mắt không cười, lễ phép máy móc. T192 bỏ [sad], đều, mệt; nửa sau chuyển nhịp hành trình.
- Gen lại: T192.

## SC-48 Tiền và tủi nhục (T193–T194)
- Phân tích: sổ nợ là cái lồng không khóa.
- Muốn/giấu: bà chủ muốn sổ nợ trói người; Huyền muốn biết mình còn nợ bao nhiêu đời. Dịch chuyển: tiền thành cái lồng. Cấm lặp: số tiền đọc như sổ sách, không nhấn tủi nhục.
- Giọng: T193 đếm đều như sổ sách, "Còn lại ba đồng" phẳng. T194 khô, lặng cuối.
- Gen lại: không.

## SC-49 Bệnh và sợ hãi (T195–T197)
- Phân tích: thân thể cũng không được nghỉ vì nợ.
- Muốn/giấu: Huyền muốn được nghỉ và chữa bệnh, giấu sợ; bà chủ muốn giữ người làm. Dịch chuyển: bệnh thành thêm một khoản nợ. Cấm lặp: không run giọng minh họa sợ hãi.
- Giọng: T195 bỏ [sad], nhỏ, rõ. T196 hỏi thật, không run, hy vọng mỏng. Lặng 0,6s. T197 phẳng, câu cuối của bà chủ đọc khô như sổ nợ.
- Gen lại: T195.

## Tổng hợp gen lại (chờ Tier C)
T154, T157, T159, T160, T163, T169, T175, T177, T179, T181, T183, T185, T189, T192, T195 (15 take) + hàng xóm stitching khi gen. Lý do chung: bỏ tag minh họa cảm xúc ([sad], [sarcastic], [confident], [measured], [dryly] thừa), đọc phẳng để hình và im lặng gánh. Giữ nguyên các take còn lại. Real-ear status: pending.

## Neighbor stitching cụ thể (§5a)
Mỗi take gen lại kèm câu kề trước và sau trong cùng cảnh để stitching, không thừa hưởng PASS cũ:
T154 (T153, T155), T157 (T156, T158), T159 (T158, T160), T160 (T159, T161), T163 (T162, T164), T169 (T168, T170), T175 (T174, T176), T177 (T176, T178), T179 (T178, T180), T181 (T180, T182), T183 (T182, T184), T185 (T184, T186), T189 (T188, T190), T192 (T191, T193), T195 (T194, T196).

## Tiêu chí nghe chốt phạm vi credit
- Take gen lại chỉ chốt khi nghe take cũ xác nhận một trong ba lỗi: tag minh họa cảm xúc nghe rõ (buồn/sarcastic/confident/measured), nhịp nhanh hơn nhịp cảnh, hoặc nhấn chữ làm lộ ý thoại đã nói.
- Take giữ nguyên chỉ giữ khi nghe đạt cả ba: tiết chế, đúng nhịp cảnh, không lấn khoảng lặng đã ghi.
- Scratch A/B trước batch: T154 (Huyền phẳng), T157 (kể khô), T175 (bà chủ khô lạnh), T184 [sober] giữ, T174 [warmly] giữ, T188 [dryly] giữ. Họ tag giữ lại nghe thừa thì bỏ và cộng vào danh sách gen.
- Phát âm: giữ nguyên glossary §2 của 05b cũ, cấm IPA; đợt này không có từ phiên âm mới, không sửa chữ khi gen.
# 05B đạo diễn lại — Cảnh 50–64 (T198–T232)

Nguyên tắc: đạo diễn cảnh, không minh họa nhãn cảm xúc của thoại. Tiết chế là mặc định, câu đau đọc phẳng, im lặng là lựa chọn diễn xuất có thời lượng. Tag chỉ ở điểm chuyển cách diễn, không gắn theo cảm xúc bề mặt. Không gen giọng trong tài liệu này, chờ owner duyệt credit (Tier C).

## SC-50 Bạn cũ xa lánh (T198–T201)
- Dịch chuyển: khán giả thấy xã hội chối Huyền ngay cả khi nhận ra cô.
- Phân tích: câu hỏi là ai còn nhận Huyền là người. Bạn gái muốn chối quen để giữ sạch tiếng, giấu nhận ra thật. Huyền giấu đau bằng đồng ý với lời chối. Cấm lặp: thoại đã nói nhầm người, giọng không diễn sốc hay khóc.
- Nhịp: T198 kể khô, nhanh như chuyện thường. T199 bật tên rồi tự rút lại, nửa câu sau lạnh và vội, bỏ tag [surprised] thừa. Lặng 0,6s. T200 "Vâng. Chị nhầm." phẳng, lịch sự, đó là nhát cắt. T201 khô, bỏ [sad], để hình bước chân nhanh gánh.
- Gen lại: T199, T201.

## SC-51 Nhớ Nàng Thơ (T202–T203)
- Dịch chuyển: khán giả từ thương hại sang thấy Huyền tự giữ phẩm giá bằng vật chứng. Cấm lặp: thoại đã nói áo trắng, giọng không diễn tiếc nuối, hình không cần hồi tưởng lớp học.
- Phân tích: áo trắng là bằng chứng một đời khác không mặc vừa nữa. Huyền muốn giữ, giấu tiếc nuối sau câu thực tế.
- Nhịp: T202 chậm, tả vật. T203 tự cười rất nhẹ trong giọng, không [sad], lặng 1s sau câu.
- Gen lại: T203.

## SC-52 Cuốn vở bắt đầu (T204–T205)
- Dịch chuyển: khán giả thôi chờ người khác giải thích Huyền, bắt đầu nghe chính cô. Cấm lặp: thoại đã nói viết đúng thứ tự, giọng không diễn cảm hứng văn chương.
- Phân tích: từ bị kể thành tự kể. Huyền muốn lấy lại quyền đặt tên mình.
- Nhịp: T204 bỏ [thoughtful], kể đều, sáng dần ở "đúng thứ tự". T205 đọc vở, rõ từng chữ, không run, lặng sau "lần này thôi" 1s.
- Gen lại: T204.

## SC-53 Viết để cảnh tỉnh (T206–T209)
- Dịch chuyển: câu hỏi bị gạt ở SC-05 nay có người nghe là khán giả. Cấm lặp: thoại đã dặn hỏi và nghe, giọng không giảng đạo thêm.
- Phân tích: lời viết gửi người chưa gặp, nối thẳng về câu hỏi bị gạt ở SC-05. Huyền muốn người sau được nghe, giấu tuyệt vọng sau lời dặn bình tĩnh.
- Nhịp: T206-207 đọc vở, ấm, không [sad], nhấn "hỏi" và "nghe hết một câu". T208 kể khô chuyện tiền dầu, deadpan. T209 bỏ [thoughtful], phẳng, câu kết luận tự nặng.
- Gen lại: T207, T209.

## SC-54 Quay lại khung mở (T210)
- Dịch chuyển: khán giả nối cuốn vở SC-02 với người viết. Cấm lặp: thoại đã tả tay run mắt khô, giọng không run theo.
- Phân tích: vòng tròn khép, khán giả hiểu cuốn vở ở SC-02 từ đâu tới. Tay run mắt khô là toàn bộ nhân vật.
- Nhịp: một câu dài, chậm, không tag, ngắt rõ trước "Tay cô run", lặng 1s cuối.
- Gen lại: không. Tiêu chí giữ: nghe take cũ, nếu có run giọng hoặc nhấn bi kịch thì đưa vào scratch, không tự gen.

## SC-55 Lời Huyền gửi lại (T211–T213)
- Dịch chuyển: khán giả bỏ vai người thương hại, nhận vai người phải kể đúng. Cấm lặp: thoại đã từ chối thương hại, giọng không cầu xin.
- Phân tích: Huyền từ chối thương hại, đòi sự thật. Muốn được kể đúng, giấu sợ bị sửa thành nạn nhân sạch.
- Nhịp: T211 giữ [measured], dứt khoát không khàn khóc. T212 chậm, nhấn "không sinh ra". T213 ngắn, cứng, lặng dài 1,2s sau.
- Gen lại: không.

## SC-56 Quý lặng người (T214–T216) [NO-HUMOR ZONE]
- Dịch chuyển: Quý từ người yêu si tình thành người phải tự xét mình. Cấm lặp: thoại đã nói muộn, giọng không khóc thay Quý.
- Phân tích: Quý nhận ra mình yêu hình bóng, chưa từng hỏi con người. Huyền không tha thứ cũng không kết tội, chỉ ghi nhận muộn.
- Nhịp: T214 bỏ [sad], nói như tự thú, chậm. T215 nhỏ lại, câu đau nhất đọc phẳng nhất. Lặng 0,8s. T216 nhẹ, gần như mỉm cười buồn, "Muộn thôi" buông xuống.
- Gen lại: T214.

## SC-57 Người kể khép vở (T217)
- Dịch chuyển: mũ rơi đổi nghĩa từ cú sốc thành bằng chứng. Cấm lặp: thoại đã khép vở, giọng không diễn kết luận bi tráng.
- Phân tích: mũ rơi từ SC-01 không ai nhặt, vật chứng đổi nghĩa thành sự thật không ai đỡ nổi.
- Nhịp: một câu, rất chậm, không tag, lặng 1,5s sau như kịch bản đã ghi.
- Gen lại: không.

## SC-58 Đêm mưa phố vắng (T218)
- Dịch chuyển: khán giả ra ngoài cùng người kể, Huyền ở lại trong hệ thống. Cấm lặp: thoại đã chia trong ngoài, giọng không tả mưa buồn.
- Phân tích: cửa khép, Huyền ở lại bên trong, người kể mang vở ra ngoài. Chia hai thế giới.
- Nhịp: khô, chậm, nhấn "ở lại bên trong", không nhạc sướt mướt trong giọng.
- Gen lại: không.

## SC-59 Trang vở cuối (T219–T220)
- Dịch chuyển: điều kiện ở T010 thành lời dặn khán giả mang về. Cấm lặp: thoại đã echo, giọng không nhấn mạnh thêm bằng cảm xúc.
- Phân tích: echo T010, điều kiện đọc từ đầu nay thành lời dặn cuối. Khán giả đã đi hết vòng nên câu nặng hơn lần đầu.
- Nhịp: T219 kể gần, riêng tư. T220 đọc vở, cùng cách diễn T010 nhưng chậm hơn, lặng 1,2s sau.
- Gen lại: T220, chốt gen để echo đúng tông T010 chậm hơn.

## SC-60 Bình minh Hà Nội (T221)
- Dịch chuyển: bi kịch cá nhân đặt cạnh sự vô can của thành phố. Cấm lặp: thoại đã nói sạch sẽ bận rộn, giọng không mỉa quá tay.
- Phân tích: thành phố sạch sẽ buổi sáng đối lập đêm qua, xã hội tự rửa tay.
- Nhịp: sáng, chua nhẹ, deadpan ở "sạch sẽ và bận rộn", không giảng đạo.
- Gen lại: không.

## SC-61 Thẻ đúc kết (T222–T226)
- Dịch chuyển: câu hỏi lỗi ở ai chuyển từ một thủ phạm sang cả hệ thống. Cấm lặp: thoại đã liệt kê bốn chặng, giọng không tổng kết bi phẫn.
- Phân tích: bốn chặng khép vòng, câu hỏi lỗi ở ai mở ra thay vì kết tội một người.
- Nhịp: T222-223 liệt kê đều, ngắt rõ từng chặng. T224-226 hỏi thật, tăng dần nhưng không hét, mỗi câu hỏi lặng 0,6s. Không tag cảm xúc.
- Gen lại: không. Tiêu chí giữ: bốn câu hỏi tăng dần nhưng không hét, không bi phẫn; take nào hét thì vào scratch.

## SC-62 Hỏi khán giả (T227–T229)
- Dịch chuyển: khán giả thành người phải trả lời. Cấm lặp: thoại đã hỏi trực tiếp, giọng không năn nỉ tương tác.
- Phân tích: trao câu hỏi cho khán giả, phá tường thứ tư lần cuối bằng sự tôn trọng.
- Nhịp: T227 khô, thẳng. T228 chậm, nhấn "một người" và "khoảnh khắc nào", lặng 1s như chờ trả lời thật. T229 ấm, mở, không năn nỉ bình luận.
- Gen lại: không.

## SC-63 Tease series (T230–T231)
- Dịch chuyển: từ một đời người sang lời hứa series. Cấm lặp: thoại đã mời, giọng không quảng cáo ồn ào.
- Phân tích: mời sang tác phẩm sau mà không lấn bi kịch vừa khép.
- Nhịp: ấm, vừa, T231 chậm và chắc như lời hứa của kênh.
- Gen lại: không.

## SC-64 Credits (T232)
- Dịch chuyển: từ cảm xúc về sự thật xuất bản. Cấm lặp: thoại đã ghi nguồn, giọng trung tính.
- Phân tích: ghi nguồn rõ ràng, khép tác phẩm bằng sự thật xuất bản.
- Nhịp: trung tính, rõ tên Vũ Trọng Phụng và hai mốc 1936, 1939.
- Gen lại: không.

## Danh sách gen lại chốt (chờ duyệt credit)
T199, T201, T203, T204, T207, T209, T214, T220. Không còn mục điều kiện.

Neighbor stitching cụ thể: T199 kèm T198/T200; T201 kèm T200/T202; T203 kèm T202/T204; T204 kèm T203/T205; T207 kèm T206/T208; T209 kèm T208/T210; T214 kèm T213/T215; T220 kèm T219/T221.

Tiêu chí nghe scratch trước batch: câu đau phẳng, không khóc/run; tag còn giữ [measured] T211 phải dứt khoát không khàn; T220 cùng tông T010 nhưng chậm hơn; vùng SC-56 không hài, không nhạc sướt mướt trong giọng. Take đạt cả bốn tiêu chí mới gen batch.

Phát âm: giữ nguyên glossary 05b cũ, cấm IPA, không đụng T041 Pa-ri và T085 xi-vi/vét.
# 05B Scratch A/B phân tầng và glossary

## Scratch A/B (≤10 take, nghe trước batch)
| Vai | T-ID | Họ tag/kiểm tra |
|---|---|---|
| Người dẫn | T037 | phẳng, lặng sau |
| Người dẫn | T142 | phẳng nhất, lặng 1,2s, không nhạc |
| Huyền | T200 | "Vâng. Chị nhầm." phẳng |
| Huyền | T006 | mỉm cười sắc, không khóc |
| Quý | T003 | bật ra ngắn |
| Quý | T215 | tiết chế cuối |
| Mẹ | T024 | gắt vì sợ |
| Người dẫn | T105 | [dryly] giữ lại |
| Người dẫn | T130 | [dryly] giữ lại |
| Huyền | T220 | echo T010 chậm hơn |

Tiêu chí đạt: không tag đọc thành tiếng, không khóc/run thừa, câu đau phẳng, lặng đúng độ dài, phát âm đúng glossary. Lệch một tiêu chí thì gen lại cả họ tag đó.

## Glossary phát âm khóa
- Paris → TTS `Pa-ri`, phụ đề `Paris`
- CV → TTS `xi-vi`, phụ đề `CV`
- vest → TTS `vét`, phụ đề `vest`
- Vũ Trọng Phụng đọc đủ ba tiếng, kiểm ở T009 và T232
- Không inline IPA trong TTS tiếng Việt
