# 05b — Hồ sơ Sản xuất Giọng đọc `AMN-16` (Bản ngắn 9:16 · v2.1 Single-Stream)

- **Video:** Ai đã đưa Aladdin vào Nghìn lẻ một đêm? (`aladdin-hanna-diyab-2026`)
- **Định dạng:** Bản ngắn 9:16 (`Profile A: Short 9:16`)
- **Ngôn ngữ:** Tiếng Việt
- **Ngách:** `AMN-16_World-Tales-Retold-Vietnamese`
- **Ngày lập:** 2026-12-16
- **Trạng thái:** 🟡 Draft — `v2.1 Single-Stream` (giữ VP-036_vi v1.0; chờ Owner chốt voice & nghiệm thu v2.1 (chưa đo audio))
- **Phiên bản kịch bản đối chiếu:** [05_SCRIPT.md](05_SCRIPT.md) (`v2.1`, đồng bộ `1:1` mọi `T-ID` `T01..T28`)

---

## 1. Phương án & Cấu hình Giọng đọc (Khóa theo Quyết định của Owner)

> **Quy tắc khóa cấu hình:** Bản dựng cũ `VP-036_vi` (`v1.0`, `88,10 s`) đang dùng giọng local `giongHaiNgoai` ([D-225](../../../../../../Decisions/D-225_amn16-aladdin-video-voice-owner-clone-local.md)). Nếu Owner duyệt dựng bản `v2.1` (`432` tiếng, mục tiêu `120–150 s` `PB-11`), cần Owner chốt giữa: (a) thu lại bằng `giongHaiNgoai` (không dùng Audio Tags — rút bản `CLEAN` từ `§4`), hoặc (b) thử giọng `Eleven v4` (như `Trọng Nhân` hoặc `Trung`) với Audio Tags trong `§4`.

| Thông số | Giá trị cấu hình | Vai trò diễn xuất & Giới hạn |
| :--- | :--- | :--- |
| **Kiểu kể (`Style-Menu`)** | `K1` (1 giọng kể người lớn xuyên suốt) | Mạch kể lịch sử văn học liền mạch, không giọng thiếu nhi (`PB-1`, `R-48`). |
| **Voice Name / ID** | *Lịch sử `v1.0`:* `giongHaiNgoai` (`9a265c41`, local [D-225](../../../../../../Decisions/D-225_amn16-aladdin-video-voice-owner-clone-local.md)) · *Đề xuất nếu chuyển TTS diễn xuất `v2.1`:* `Trung` ([D-224](../../../../../../Decisions/D-224_amn16-aladdin-video-voice-trung-no-music-be-vietnam-pro.md)) hoặc `Trọng Nhân` (`suTVCcP9E3x5q1uX2iMu` — **chưa khóa, chờ Owner**) | Giọng trưởng thành, rành mạch, tỉnh bơ ở câu nhận xét, ấm và nghiêm ở đoạn chứng cứ/giả thuyết. |
| **Model & Ngôn ngữ** | `VoiceStudio local` (rút `CLEAN` từ `§4` bằng `strip_voice_tags.py --markdown`) hoặc `eleven_v4` (`language_code="vi"`, Audio Tags trong `§4` + Request Stitching) | 1 luồng duy nhất trong `§4` (`D-237`). |
| **Tốc độ & Thời lượng** | Lịch sử v1.0: 260,7 tiếng/phút, 73,65s raw / 88,10s timeline. Ngoại suy v2.1 (432 tiếng): 133.6s raw tại 194 tiếng/phút, +~13s đệm ≈ 146.6s. Nếu local giữ 260,7 tiếng/phút, ≈ 112s toàn bài. | Không khóa timeline hoặc sửa tốc độ/voice khi chưa nghe scratch thật. |
| **Tập Audio Tags (nếu dùng `eleven_v4`)** | Chỉ dùng trong tập 15 thẻ đã duyệt của AMN-16; bản này: [conversational], [curious], [dryly], [measured], [sober], [surprised], [thoughtful], [warmly] | 0 tag ngoài allowlist; 18/28 ID (64,3%) được gắn tag. Kết quả STT lịch sử không đảm bảo bản mới. |

### 1b. Bản Mô tả Đạo diễn Giọng & Bối cảnh Âm thanh (AI Voice & Audio Direction Brief)
> Người bạn mê khám phá văn học: tò mò, hài tỉnh bơ ở trớ trêu nghề dịch (T05–06), thiếu ghi công (T12), địa chỉ truyện (T16), kèo không thành (T23). Tách rõ câu bình khỏi dữ kiện; không giễu tôn giáo, không gán động cơ cho người thật. Giọng ấm ở hậu vận (T24–28), callback ánh sáng. T18 phát hiện du ký, T19–22 là phép đối chiếu đời thực và truyện, chốt giả thuyết. Không nhạc nền theo D-224, không laugh track, không SFX meme; sound cues chỉ ngoài TTS.

---

## 2. Từ điển Phiên âm & Xử lý Phát âm (`Pronunciation Glossary`)

*(Giữ nguyên tên riêng Latin trong văn bản TTS; số năm viết thành chữ tiếng Việt; kiểm nghe kỹ từng tên trên audio thật `v2.1`.)*

| Từ ngữ gốc | Dạng đọc TTS | Hướng dẫn đọc & `/IPA/` | Mốc kiểm nghe (`T-ID`) |
| :--- | :--- | :--- | :--- |
| Aladdin | `Aladdin` | `a-la-đin` (`/əˈlædɪn/`) | `T01–04, T10, T13, T19–20, T27–28` |
| Antoine Galland / Galland | `Antoine Galland` / `Galland` | `ăng-toan ga-lăng` (`/ɑ̃.twan ɡa.lɑ̃/`) | `T02, T04, T10, T15, T28` |
| Hanna Diyab / Diyab | `Hanna Diyab` / `Diyab` | `han-na đi-áp` (`/ˈhænə diˈjɑːb/`) | `T08, T10, T13, T17–18, T20, T24, T27–28` |
| Aleppo / Paris | `Aleppo` / `Paris` | `a-lép-pô` / `pa-ri` | `T07, T17, T24–25` |
| Paul Lucas / Lucas | `Paul Lucas` / `Lucas` | `pôn lu-ca` (`/pɔl ly.ka/`) | `T09, T21, T23` |
| Ali Baba | `Ali Baba` | `a-li ba-ba` | `T10` |
| Sultan | `Sultan` | `xun-tan` (`/ˈsʌltən/`) | `T16` (kiểm nghe kỹ) |
| Jérôme Lentin | `Jérôme Lentin` | `giê-rôm lăng-tanh` (`/ʒe.ʁom lɑ̃.tɛ̃/`) | `T18` (bắt buộc kiểm take thật) |
| Vatican | `Vatican` | `va-ti-căng` (`/ˈvætɪkən/`) | `T18` (kiểm take thật) |
| Paulo Lemos Horta | `Paulo Lemos Horta` | `pao-lô lê-mốt ho-ta` | `T19` |
| Versailles | `Versailles` | `véc-xây` (`/vɛʁ.saj/`) | `T21` (tránh đọc `"vơ-sai-lờ"`) |
| deadline / content / credit | `deadline` / `content` / `credit` | Đọc gọn như giao tiếp Việt, không đánh vần; nghe kiểm TTS | `T06, T12` |
| Năm 1709 / 1712 / 1993 | Đọc trọn bằng chữ | `một nghìn bảy trăm lẻ chín` / `một nghìn bảy trăm mười hai` / `một nghìn chín trăm chín mươi ba` | `T07, T11, T18` |

---

## 3. Quy ước Ngắt nghỉ & Chỉ đạo Diễn xuất theo Cụm Beat

- **Single-Stream (D-212 + D-237):** §4 là nguồn TTS duy nhất; local giongHaiNgoai dùng CLEAN từ strip_voice_tags.py --markdown; engine có hỗ trợ tag dùng payload tagged. Không nhúng <break>, [pause], BANNED_TAGS, mã F/H/I hoặc sound cues vào block text.
- **Sound Descriptors & Anti-Fake-SFX:** không nhạc nền (D-224), không laugh track/âm meme. Giữ Foley hiếm, nhỏ, chỉ khi có hình tương ứng; không che lời. Khoảng lặng tách ngoài WAV/timeline.json, budget ~13s cả khoảng giữa ID/beat và màn nguồn 2,5s; timecode §4 ngoại suy, chưa đo. Gợi ý 0,2–0,4s giữa ID, 0,4–0,6s chuyển beat hoặc cue đặc biệt; không cộng trùng các khoảng nghỉ.
- **Meme & Cultural Relevance:** 05 §1b ghi MF-01/02; nghiên cứu nguồn công khai sau khi tìm group Facebook bị chặn. Không đưa slang tràn lan; dùng deadpan T05–06/T12/T16, ấm ở T24/T26–27.
- **Voice Quality:** khi local không hỗ trợ tag vẫn cần thực hiện ý đồ diễn xuất bằng nhịp câu, context stitching nếu có và mix, không xem strip tag là bỏ diễn xuất. Nếu không tự nhiên, đề xuất chỉnh câu cùng 05/05b, không tự đổi engine/giọng.

### 3a. Chỉ đạo Diễn xuất Từng Cụm Beat (5 Yếu tố)

| Beat | Dải T-ID | Ý đồ | Cảm xúc / thái độ | Nhịp & chuyển tông |
| :---: | :---: | :--- | :--- | :--- |
| B01 | T01–T03 | Nghịch lý có giới hạn, khơi tò mò chứ không khẳng định Aladdin hoàn toàn vắng mặt trong bộ truyện. | bất ngờ, tỉnh bơ → khách quan | Cue theo T-ID trong §4. |
| B02 | T04–T06 | Sự cố xuất bản dẫn tới cuộc đi tìm truyện mới, hài theo ngôn ngữ công việc. | trớ trêu, hài khô | Cue theo T-ID trong §4. |
| B03 | T07–T09 | Giới thiệu đúng nhân vật, giữ mốc tháng và nơi gặp, không biến ngày chưa thống nhất thành dữ kiện cố định. | thân mật, tôn trọng | Cue theo T-ID trong §4. |
| B04 | T10–T12 | Công lao người kể đối lập việc không được ghi công trong sách; không suy diễn Galland cố ý xóa tên. | châm biếm kín | Cue theo T-ID trong §4. |
| B05 | T13–T17 | Chuyển sang câu đố nguồn gốc và sự pha trộn địa lý, không biến hai ghi chép thành mâu thuẫn giả. | tò mò, công tâm | Cue theo T-ID trong §4. |
| B06 | T18–T22 | Du ký là chứng cứ có thật; sự tương đồng đời Diyab và truyện là giả thuyết cần phân biệt. | bất ngờ → nghiêm | Cue theo T-ID trong §4. |
| B07 | T23–T25 | Lời hứa không thành, Diyab tự xây dựng hậu vận; callback thần đèn không trêu nỗi khó khăn. | đồng cảm, ấm | Cue theo T-ID trong §4. |
| B08 | T26–T27 | Trả payoff thông qua ẩn dụ người cầm đèn và người đưa truyện ra ánh sáng. | lắng, chân thành | Cue theo T-ID trong §4. |
| B09 | T28–T28 | Câu hỏi về ghi công gắn trực tiếp với chủ đề, không biến nguồn gốc chưa rõ thành bình chọn tác giả duy nhất. | gợi mở | Cue theo T-ID trong §4. |

---

## 4. Kịch bản Giọng đọc theo Beat (`D-212` · Single Source + Audio Tags)

*(1 luồng duy nhất dạng section & subsection; giữ tên file dự kiến `voice/T01_narrator_b01.wav`..`voice/T28_narrator_b09.wav` cho đợt dựng `v2.1` để không đè nhầm `VA-06..27.wav` của `VP-036_vi` `v1.0`. Kiểm bằng `check_voice_sync.py <05b> --script <05> --max-tag-ratio 0.85`.)*

### `B01` (`~0:00–0:14` · `40` tiếng) — Phát hiện: Aladdin không có trong bản thảo gốc · `T01–T03`
- **Diễn xuất:** Nghịch lý có giới hạn, khơi tò mò chứ không khẳng định Aladdin hoàn toàn vắng mặt trong bộ truyện.
- **Âm thanh / nhịp beat:** Vào lời ở 0,15 s; T01 đọc rõ và nhanh vừa, chừa 0,25 s; T02 deadpan, không SFX meme; nếu có chuyển trang, chỉ tiếng giấy rất nhẹ sau lời. T03 giữ giọng rõ phạm vi chứng cứ.

**`T01`** (`Narrator`) -> `voice/T01_narrator_b01.wav` *(`Bật nghịch lý ngay; rõ Aladdin, không gào.`)*
```text
[surprised] Aladdin không có trong bản thảo cổ.
```

**`T02`** (`Narrator`) -> `voice/T02_narrator_b01.wav` *(`Như mở sách tra thật; tỉnh bơ, nhấn mỏi tay nhẹ, không giả kể trải nghiệm kiểm nguồn tận tay.`)*
```text
[dryly] Trong bản thảo Nghìn lẻ một đêm mà Galland dùng, lật tìm Aladdin mỏi tay cũng không thấy.
```

**`T03`** (`Narrator`) -> `voice/T03_narrator_b01.wav` *(`Chốt phạm vi chứng cứ; không ám chỉ truyện không hề tồn tại trước đó.`)*
```text
Đến nay, chưa tìm được bản chép tay Aladdin nào trước bản in tiếng Pháp.
```

### `B02` (`~0:14–0:31` · `49` tiếng) — Antoine Galland hết truyện để dịch · `T04–T06`
- **Diễn xuất:** Sự cố xuất bản dẫn tới cuộc đi tìm truyện mới, hài theo ngôn ngữ công việc.
- **Âm thanh / nhịp beat:** Không nhạc nền theo D-224; T05 ngắt 0,20 s trước Khê rồi; T06 nói như tổng kết deadline, nhấn vế không qua tay người dịch. Một tiếng lật trang thật khẽ lúc đổi hình, không tiếng thông báo điện thoại.

**`T04`** (`Narrator`) -> `voice/T04_narrator_b02.wav` *(`Giới thiệu Galland rõ, kéo sang chuyện xuất bản.`)*
```text
Người đưa Aladdin vào bộ truyện là học giả Pháp Antoine Galland.
```

**`T05`** (`Narrator`) -> `voice/T05_narrator_b02.wav` *(`Nói như đồng cảm deadline, chừa một nhịp rất ngắn trước Khê rồi.`)*
```text
[conversational] Ông dịch hết truyện trong bản thảo, độc giả vẫn muốn đọc tiếp. Khê rồi.
```

**`T06`** (`Narrator`) -> `voice/T06_narrator_b02.wav` *(`Ngữ điệu như báo cáo công việc; không kéo dài deadline hay cười giả.`)*
```text
[dryly] Nhà xuất bản tự chèn truyện Thổ Nhĩ Kỳ vào tập tám. Một pha xử lý deadline không qua tay người dịch.
```

### `B03` (`~0:31–0:45` · `42` tiếng) — Cuộc gặp tại Paris (tháng 3/1709) · `T07–T09`
- **Diễn xuất:** Giới thiệu đúng nhân vật, giữ mốc tháng và nơi gặp, không biến ngày chưa thống nhất thành dữ kiện cố định.
- **Âm thanh / nhịp beat:** T07–09 không đệm hài; chừa 0,30 s trước tên Hanna Diyab. Nếu có cut đường phố, nền không gian thưa, tránh tiếng đám đông che tên.

**`T07`** (`Narrator`) -> `voice/T07_narrator_b03.wav` *(`Kể rõ mốc tháng, không khẳng định ngày gặp lần đầu.`)*
```text
Tháng Ba năm một nghìn bảy trăm lẻ chín, ông gặp một chàng trai từ Aleppo tại Paris.
```

**`T08`** (`Narrator`) -> `voice/T08_narrator_b03.wav` *(`Chừa khoảng cho tên ở giữa; tôn trọng người kể trẻ.`)*
```text
[warmly] Tên anh là Hanna Diyab. Mới khoảng hai mươi tuổi.
```

**`T09`** (`Narrator`) -> `voice/T09_narrator_b03.wav` *(`Giới thiệu vai trò tự nhiên.`)*
```text
Anh theo nhà du hành Paul Lucas, vừa đồng hành vừa làm thông dịch.
```

### `B04` (`~0:45–1:00` · `43` tiếng) — Diyab kể truyện, sách in không ghi công · `T10–T12`
- **Diễn xuất:** Công lao người kể đối lập việc không được ghi công trong sách; không suy diễn Galland cố ý xóa tên.
- **Âm thanh / nhịp beat:** T10–11 rõ thông tin; T12 chừa 0,25 s trước câu Content có, credit thì không, đọc [dryly] bằng voice trần. Không tiếng lỗi, chuông hay laughter; giữ nhịp sang câu hỏi T13.

**`T10`** (`Narrator`) -> `voice/T10_narrator_b04.wav` *(`Nhịp đến sự bất ngờ, không đọc như danh sách.`)*
```text
Diyab kể cho Galland nhiều truyện, trong đó có cả Aladdin và Ali Baba.
```

**`T11`** (`Narrator`) -> `voice/T11_narrator_b04.wav` *(`Nêu mốc in đầu tiên của nhóm truyện; không gom thời điểm in Ali Baba thành năm 1712.`)*
```text
Từ năm một nghìn bảy trăm mười hai, những truyện ấy lần lượt được in.
```

**`T12`** (`Narrator`) -> `voice/T12_narrator_b04.wav` *(`Nói như nhận xét một bài đăng hiện đại; giữa hai câu ngắt nhẹ, không gán Galland cố tình xóa tên.`)*
```text
[dryly] Người kể lại không được ghi công trong sách. Content có, credit thì không.
```

### `B05` (`~1:00–1:25` · `76` tiếng) — Dấu vết kể miệng và chữ viết & Bối cảnh Trung Quốc (`F-12`) · `T13–T17`
- **Diễn xuất:** Chuyển sang câu đố nguồn gốc và sự pha trộn địa lý, không biến hai ghi chép thành mâu thuẫn giả.
- **Âm thanh / nhịp beat:** T13 chừa 0,55–0,65 s lấy câu hỏi; T14–15 rành mạch, T16 [dryly] ở địa chỉ và Sultan như nhận xét văn học, không giễu văn hóa. T17 hạ tông ở có thể. Không nhạc kịch tính.

**`T13`** (`Narrator`) -> `voice/T13_narrator_b05.wav` *(`Mở vòng tò mò thứ hai; chừa khoảng lặng.`)*
```text
[curious] Nhưng Diyab lấy Aladdin từ đâu?
```

**`T14`** (`Narrator`) -> `voice/T14_narrator_b05.wav` *(`Nói thẳng mức độ bất định, không tạo vẻ huyền bí giả.`)*
```text
[measured] Đây mới là phần khó: chính giới nghiên cứu cũng chưa biết.
```

**`T15`** (`Narrator`) -> `voice/T15_narrator_b05.wav` *(`Đọc như đối chiếu hồ sơ, rõ cả kể miệng lẫn viết tay.`)*
```text
Nhật ký Galland nhắc cả lời kể miệng lẫn bản viết tay. Bản ấy chưa được tìm thấy.
```

**`T16`** (`Narrator`) -> `voice/T16_narrator_b05.wav` *(`Tò mò tỉnh bơ ở sự pha trộn địa lý văn học, không giễu tôn giáo hay coi xã hội Hồi giáo ở Trung Quốc là bất khả.`)*
```text
[dryly] Truyện ghi địa chỉ Trung Quốc. Mở trang ra lại gặp Sultan và cả một xã hội theo phong tục Hồi giáo.
```

**`T17`** (`Narrator`) -> `voice/T17_narrator_b05.wav` *(`Nhấn có thể, không chốt đáp án.`)*
```text
[thoughtful] Diyab có thể gom truyện trên đường sang Paris, hoặc truyền lại một bản thảo nay đã mất.
```

### `B06` (`~1:25–1:54` · `90` tiếng) — Du ký Vatican (`F-11`) & Giả thuyết Horta (`H-1`) · `T18–T22`
- **Diễn xuất:** Du ký là chứng cứ có thật; sự tương đồng đời Diyab và truyện là giả thuyết cần phân biệt.
- **Âm thanh / nhịp beat:** T18 sáng giọng, tránh effect bùng nổ; T19–21 tăng tò mò nhẹ ở phép đối chiếu tiệm vải và Versailles, chỉ Foley giấy nếu khung có tư liệu. Trước T22 chừa 0,35 s, [sober] nói rõ giới hạn giả thuyết.

**`T18`** (`Narrator`) -> `voice/T18_narrator_b06.wav` *(`Bật bất ngờ ở phát hiện mới; rõ năm và tên, không gào.`)*
```text
[surprised] Năm một nghìn chín trăm chín mươi ba, Jérôme Lentin nhận diện du ký Diyab tại thư viện Vatican.
```

**`T19`** (`Narrator`) -> `voice/T19_narrator_b06.wav` *(`Đặt giả thuyết từ đầu, kể như cùng khán giả đối chiếu.`)*
```text
[curious] Học giả Paulo Lemos Horta đặt giả thuyết: Aladdin có mượn một phần đời người kể?
```

**`T20`** (`Narrator`) -> `voice/T20_narrator_b06.wav` *(`Đối lập hai vế vừa đủ; không kết luận.`)*
```text
Trong truyện, Aladdin được hứa cho một tiệm vải. Ngoài đời, Diyab từng mất chỗ học việc ở một nhà buôn vải.
```

**`T21`** (`Narrator`) -> `voice/T21_narrator_b06.wav` *(`Nói như một liên tưởng từ dữ kiện; giữ giọng tò mò, không xác nhận là nguyên mẫu.`)*
```text
Rồi anh cùng Lucas vào cung điện Versailles, khiến ta liên tưởng tới cung điện trong truyện.
```

**`T22`** (`Narrator`) -> `voice/T22_narrator_b06.wav` *(`Chuyển tông rõ, hai câu dứt khoát.`)*
```text
[sober] Nhưng giống nhau chưa có nghĩa là cùng một người. Đó vẫn chỉ là giả thuyết.
```

### `B07` (`~1:54–2:11` · `51` tiếng) — Lời hứa của Lucas không thành & Diyab về Aleppo · `T23–T25`
- **Diễn xuất:** Lời hứa không thành, Diyab tự xây dựng hậu vận; callback thần đèn không trêu nỗi khó khăn.
- **Âm thanh / nhịp beat:** T23 chốt kèo không thành, T24 ấm và chậm vừa ở câu Không có thần đèn nào xuất hiện; T25 chân thành. Không dùng fail SFX, nhạc chiến thắng hay tiếng cười.

**`T23`** (`Narrator`) -> `voice/T23_narrator_b07.wav` *(`Khẩu ngữ nhẹ, không gán Lucas quên hay cố tình lừa.`)*
```text
[conversational] Lucas hứa xin cho anh một chân ở thư viện hoàng gia. Kèo ấy không thành.
```

**`T24`** (`Narrator`) -> `voice/T24_narrator_b07.wav` *(`Callback thần đèn như một ẩn dụ; ấm và trân trọng, không cười.`)*
```text
[warmly] Không có thần đèn nào xuất hiện. Diyab trở về Aleppo và làm lại từ đầu.
```

**`T25`** (`Narrator`) -> `voice/T25_narrator_b07.wav` *(`Ghi nhận hậu vận, không phóng đại hay suy luận giàu lên nhờ truyện.`)*
```text
Điều tra dân số sau này ghi nhận ông có một trong những ngôi nhà khá lớn ở Aleppo.
```

### `B08` (`~2:11–2:20` · `27` tiếng) — Ý mang theo (`PB-10`) · `T26–T27`
- **Diễn xuất:** Trả payoff thông qua ẩn dụ người cầm đèn và người đưa truyện ra ánh sáng.
- **Âm thanh / nhịp beat:** T26 lắng, đọc như suy nghĩ vừa chợt thấy; T27 để tên Hanna Diyab rơi rõ, không kéo bi lụy. Khoảng lặng 0,35–0,45 s sang câu hỏi.

**`T26`** (`Narrator`) -> `voice/T26_narrator_b08.wav` *(`Chậm tự nhiên, giọng thật, callback ánh sáng.`)*
```text
[thoughtful] Ta nhớ mãi người cầm đèn, nhưng ít khi nhớ người đưa câu chuyện ra ánh sáng.
```

**`T27`** (`Narrator`) -> `voice/T27_narrator_b08.wav` *(`Nhắc tên rõ, tôn trọng cả vai trò của Galland; không gọi Diyab người đầu tiên trong lịch sử.`)*
```text
[warmly] Với Aladdin, người ấy có một cái tên: Hanna Diyab.
```

### `B09` (`~2:20–2:27` · `14` tiếng) — Câu hỏi kết (`PB-9`) · `T28`
- **Diễn xuất:** Câu hỏi về ghi công gắn trực tiếp với chủ đề, không biến nguồn gốc chưa rõ thành bình chọn tác giả duy nhất.
- **Âm thanh / nhịp beat:** T28 gợi mở tự nhiên; sau lời giữ 2,5 s màn nguồn/ghi công không có nhạc. Tổng khoảng đệm là budget ~13 s, khóa lại theo audio.

**`T28`** (`Narrator`) -> `voice/T28_narrator_b09.wav` *(`Hỏi mở về ghi công, không ép lựa chọn hay tương tác.`)*
```text
[curious] Nếu đề tên trên bìa Aladdin, bạn sẽ ghi Galland, Diyab, hay cả hai?
```

---

## 5. Voice Quality Gate & Nhật ký Nghe Thực tế (AA-23)

| Hạng mục | Kết quả / trạng thái | Minh chứng |
| :--- | :--- | :--- |
| Đồng bộ 05 ↔ 05b v2.1 | Local Python: **28/28 ID, 18/28 tagged, 0 tag ngoài allowlist**, lời sạch khớp, 28 file tên không đổi. 28 ID đổi lời, 28 payload đổi. | Đã chạy `check_voice_sync.py` (`OK · [SINGLE_STREAM] §3b=0, §4=28, §4b=0, tagged=18 (64.3%)`) và `strip_voice_tags.py --markdown --check` (`0` tag cấm/ngoài allowlist). |
| Thời lượng | Lịch sử v1.0 VP-036_vi: 320 tiếng, 73,65s raw / 88,10s timeline local. v2.0: 428 tiếng, chưa thu. v2.1: 432 tiếng, ngoại suy 133.6s raw tại 194 tiếng/phút, +~13s = 146.6s; không phải VO thật. | 05 §1; đo lại sau chốt giọng. |
| Nghe kiểm tra & Voice Quality Gate | v2.1 chưa thu. Owner quyết định giữ bản dựng v1.0 hay dựng mới; chưa chốt engine/voice, không tự ý dùng credit. | Owner nghiệm thu; QG-5 còn mở. |

### 5a. Danh sách Re-render / Tác động nếu nâng cấp từ VP-036_vi (v1.0) lên v2.1
- Nếu giữ VP-036_vi 88,10s, không gen hay ghi đè audio; kiểm điện thoại và nguồn.
- Nếu duyệt v2.1, tạo **toàn bộ 28 take mới** T01..T28 theo tên §4; nghe đặc biệt T01–T06 (hook/khê/deadline), T07–T12 (tên, credit), T13–T22 (Sultan, Lentin, Horta, Versailles), T23–T28 (callback/câu hỏi). Kiểm đọc tag thành chữ, sự tự nhiên của slang, nhịp nghỉ và màn nguồn.
- Đồng bộ visual B01 caption giới hạn bản thảo, B03 tháng 3/1709 không khóa ngày gặp đầu, B04 không ghi công, B06 đối chiếu tiệm vải/Versailles, caption H-1, IL-7/IL-8 khổ dọc; sửa publish title sau Owner duyệt. 
- Không tự đổi cấu hình giongHaiNgoai/Eleven/voice đã duyệt; nếu local quá nhanh hoặc thời lượng lệch 120–150s, đo lại trước khi quyết định nhịp/nội dung. 
