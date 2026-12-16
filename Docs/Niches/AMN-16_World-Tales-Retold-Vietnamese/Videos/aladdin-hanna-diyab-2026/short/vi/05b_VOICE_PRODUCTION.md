# 05b — Hồ sơ Sản xuất Giọng đọc `AMN-16` (Bản ngắn 9:16 · v2.0 Single-Stream)

- **Video:** Aladdin không có trong bản gốc, và người kể bị lãng quên (`aladdin-hanna-diyab-2026`)
- **Định dạng:** Bản ngắn 9:16 (`Profile A: Short 9:16`)
- **Ngôn ngữ:** Tiếng Việt
- **Ngách:** `AMN-16_World-Tales-Retold-Vietnamese`
- **Ngày lập:** 2026-12-16
- **Trạng thái:** 🟡 Draft — `v2.0 Single-Stream` (giữ mốc lịch sử `VP-036_vi` `v1.0`; chờ Owner chốt giọng & quyết định có dựng lại `v2.0` đạt `120–150 s` không)
- **Phiên bản kịch bản đối chiếu:** [05_SCRIPT.md](05_SCRIPT.md) (`v2.0`, đồng bộ `1:1` mọi `T-ID` `T01..T28`)

---

## 1. Phương án & Cấu hình Giọng đọc (Khóa theo Quyết định của Owner)

> **Quy tắc khóa cấu hình:** Bản dựng cũ `VP-036_vi` (`v1.0`, `88,10 s`) đang dùng giọng local `giongHaiNgoai` ([D-225](../../../../../../Decisions/D-225_amn16-aladdin-video-voice-owner-clone-local.md)). Nếu Owner duyệt dựng bản `v2.0` (`428` tiếng để đạt `120–150 s` `PB-11`), cần Owner chốt giữa: (a) thu lại bằng `giongHaiNgoai` (không dùng Audio Tags — rút bản `CLEAN` từ `§4`), hoặc (b) thử giọng `Eleven v4` (như `Trọng Nhân` hoặc `Trung`) với Audio Tags trong `§4`.

| Thông số | Giá trị cấu hình | Vai trò diễn xuất & Giới hạn |
| :--- | :--- | :--- |
| **Kiểu kể (`Style-Menu`)** | `K1` (1 giọng kể người lớn xuyên suốt) | Mạch kể lịch sử văn học liền mạch, không giọng thiếu nhi (`PB-1`, `R-48`). |
| **Voice Name / ID** | *Lịch sử `v1.0`:* `giongHaiNgoai` (`9a265c41`, local [D-225](../../../../../../Decisions/D-225_amn16-aladdin-video-voice-owner-clone-local.md)) · *Đề xuất nếu chuyển TTS diễn xuất `v2.0`:* `Trung` ([D-224](../../../../../../Decisions/D-224_amn16-aladdin-video-voice-trung-no-music-be-vietnam-pro.md)) hoặc `Trọng Nhân` (`suTVCcP9E3x5q1uX2iMu` — **chưa khóa, chờ Owner**) | Giọng trưởng thành, rành mạch, tỉnh bơ ở câu nhận xét, ấm và nghiêm ở đoạn chứng cứ/giả thuyết. |
| **Model & Ngôn ngữ** | `VoiceStudio local` (rút `CLEAN` từ `§4` bằng `strip_voice_tags.py --markdown`) hoặc `eleven_v4` (`language_code="vi"`, Audio Tags trong `§4` + Request Stitching) | 1 luồng duy nhất trong `§4` (`D-237`). |
| **Tốc độ & Thời lượng** | *Đo thật `v1.0` (`giongHaiNgoai`, 320 tiếng):* `260,7` tiếng/phút thô (`73,65 s` raw / `88,10 s` timeline). *Ngoại suy `v2.0` (428 tiếng):* `~132,4 s` raw ở `194` tiếng/phút (`~145 s` gồm nghỉ) hoặc `~120–130 s` ở nhịp nhanh hơn. | Khóa timeline theo thời lượng đo thật sau khi có audio `v2.0`. |
| **Tập Audio Tags (nếu dùng `eleven_v4`)** | Dùng trong tập 15 thẻ đã qua STT của `AMN-16`: `[conversational]`, `[curious]`, `[dryly]`, `[measured]`, `[mischievously]`, `[sober]`, `[surprised]`, `[thoughtful]`, `[warmly]` | **0** thẻ thuộc `BANNED_TAGS`; không gắn tag tràn lan (`12/28` câu = `42,9%`). |

### 1b. Bản Mô tả Đạo diễn Giọng & Bối cảnh Âm thanh (`AI Voice & Audio Direction Brief`)
> Đọc như một người bạn mê lịch sử văn học đang kể lại một phát hiện thú vị cho người lớn nghe: điềm tĩnh, rành mạch, không nũng nịu kiểu truyện cổ tích thiếu nhi. Điểm nhấn đến từ sự tỉnh bơ (*deadpan*) trước những chi tiết bất ngờ của hồ sơ lịch sử (Galland bị nhà xuất bản chèn truyện phải đi tìm mối mới, tên Diyab biến mất khỏi bìa sách, truyện đặt ở Trung Quốc nhưng vua gọi Sultan). Tách rạch ròi dữ kiện có ngày tháng (`T07`, `T11`, `T18`) với giả thuyết chưa chứng minh (`T22`). Không dùng nhạc nền vui hoặc *laugh track* (`D-224`).

---

## 2. Từ điển Phiên âm & Xử lý Phát âm (`Pronunciation Glossary`)

*(Giữ nguyên tên riêng Latin trong văn bản TTS; số năm viết thành chữ tiếng Việt; kiểm nghe kỹ từng tên trên audio thật `v2.0`.)*

| Từ ngữ gốc | Dạng đọc TTS | Hướng dẫn đọc & `/IPA/` | Mốc kiểm nghe (`T-ID`) |
| :--- | :--- | :--- | :--- |
| Aladdin | `Aladdin` | `a-la-đin` (`/əˈlædɪn/`) | `T01, T04, T10, T19` |
| Antoine Galland / Galland | `Antoine Galland` / `Galland` | `ăng-toan ga-lăng` (`/ɑ̃.twan ɡa.lɑ̃/`) | `T04, T06, T10, T11, T15` |
| Hanna Diyab / Diyab | `Hanna Diyab` / `Diyab` | `han-na đi-áp` (`/ˈhænə diˈjɑːb/`) | `T08, T10, T13, T15, T17, T18, T20, T24` |
| Aleppo / Paris | `Aleppo` / `Paris` | `a-lép-pô` / `pa-ri` | `T07, T17, T20, T24` |
| Paul Lucas / Lucas | `Paul Lucas` / `Lucas` | `pôn lu-ca` (`/pɔl ly.ka/`) | `T09, T21, T23` |
| Ali Baba | `Ali Baba` | `a-li ba-ba` | `T10` |
| Sultan | `Sultan` | `xun-tan` (`/ˈsʌltən/`) | `T16` (từ mới `v2.0` — kiểm nghe kỹ) |
| Jérôme Lentin | `Jérôme Lentin` | `giê-rôm lăng-tanh` (`/ʒe.ʁom lɑ̃.tɛ̃/`) | `T18` (tên mới `v2.0` — bắt buộc kiểm take thật) |
| Vatican | `Vatican` | `va-ti-căng` (`/ˈvætɪkən/`) | `T18` (tên mới `v2.0`) |
| Paulo Lemos Horta | `Paulo Lemos Horta` | `pao-lô lê-mốt ho-ta` | `T19` |
| Versailles | `Versailles` | `véc-xây` (`/vɛʁ.saj/`) | `T21` (tránh đọc `"vơ-sai-lờ"`) |
| Louis Mười Bốn | `Louis Mười Bốn` | `lu-i mười bốn` | `T21` |
| Năm 1709 / 1710s / 1993 | Đọc trọn bằng chữ | `một nghìn bảy trăm lẻ chín` / `đầu những năm một nghìn bảy trăm mười` / `một nghìn chín trăm chín mươi ba` | `T07, T11, T18` |

---

## 3. Quy ước Ngắt nghỉ & Chỉ đạo Diễn xuất theo Cụm Beat

- **Quy tắc 1 luồng (`D-212` + `D-237`):** `§4` là nguồn chữ duy nhất dạng section/subsection có Audio Tags; khi dùng giọng local (`giongHaiNgoai`) không hỗ trợ tag, tách bản sạch tự động qua `strip_voice_tags.py <05b> --markdown`. Không nhúng `<break>`, `[pause]` hay `BANNED_TAGS` vào ```` ```text ````.
- **Sound Descriptors & Anti-Fake-SFX:** Không dùng nhạc nền vui (`D-224`), không *laugh track*, không SFX bản quyền; khoảng lặng tách ngoài file WAV tại `timeline.json`: vào lời ngay `0,15 s`, `0,35–0,45 s` giữa các câu cùng beat, `0,75 s` đầu beat mới, `0,85 s` sau câu hỏi `T13`, và `~2,5–3 s` cuối cho màn nguồn (`§8`).

### 3a. Chỉ đạo Diễn xuất Từng Cụm Beat (5 Yếu tố)

| Beat | Dải `T-ID` | Ý đồ diễn xuất | Trạng thái cảm xúc | Thái độ người kể | Ngữ điệu, nhịp & ngắt nghỉ | Chuyển tông / Ranh giới chứng cứ |
| :---: | :---: | :--- | :--- | :--- | :--- | :--- |
| `B01` | `T01–T03` | Mở nghịch lý ngay giây đầu, giữ tò mò bằng nhận xét tỉnh bơ | Sắc nét → *deadpan* → khách quan | Tự tin, không gào câu hook | `T01` dứt khoát; `T02` như đang lật sách tìm thật; `T03` rành mạch | Nối mượt sang `B02` |
| `B02` | `T04–T06` | Giải thích nguyên nhân Galland hết truyện và bị thúc ép | Bình tĩnh → hóm hỉnh nhẹ | Châm nhẹ chuyện nhà xuất bản "nhét bài" | `T05` nhấn `"hết sạch truyện"`; `T06` bật nhẹ ở `"tức tốc"` | Không biến Galland thành vai hài lố |
| `B03` | `T07–T09` | Chốt mốc lịch sử Paris 25/3/1709 và giới thiệu Diyab rõ ràng | Điềm tĩnh, rõ ràng | Tôn trọng nhân vật lịch sử | Đọc rõ năm tháng (`T07`), dừng `0,45 s` trước tên `Hanna Diyab` (`T08`) | — |
| `B04` | `T10–T12` | Gài độ tương phản giữa công sức kể và trang bìa mất tên | Mạch lạc → châm biếm kín | Đứng về phía sự công bằng cho người kể | `T10–11` đều nhịp; dừng `0,45 s` trước `T12` | Hạ nhẹ ở `"biến mất hoàn toàn"` |
| `B05` | `T13–T17` | Đặt dấu hỏi nguồn gốc + chi tiết Trung Quốc "lệch pha" (`F-12`) | Tò mò → thích thú nhẹ → suy xét | Đặt vấn đề công tâm giữa hai nguồn | `0,85 s` sau `T13`; `T16` nhấn nhẹ `"Sultan"` / `"Hồi giáo"` | Giữ rõ khoảng trống chưa có chứng cứ (`T14, T17`) |
| `B06` | `T18–T22` | Bật bất ngờ cuốn du ký Vatican 1993 (`F-11`) rồi chốt ranh giới giả thuyết | Bất ngờ → đồng cảm → nghiêm túc | Khách quan tuyệt đối ở `[H-1]` | `T18` sáng rõ; `T20–21` gợi đối lập Aleppo vs Versailles | **`T22` hạ tông rành mạch:** nhấn `"chưa phải điều đã được chứng minh"` |
| `B07` | `T23–T25` | Chuyện Lucas quên lời hứa & kết cục tự lập ấm áp ở Aleppo | Thản nhiên → ấm áp | Đồng cảm nhẹ với Diyab | `T23` giữ nhịp khô không bi lụy; `T24–25` ấm dần | — |
| `B08–B09` | `T26–T28` | Gửi ý mang theo và câu hỏi mở không ép tương tác | Lắng sâu, gợi mở | Bạn đồng hành hỏi chuyện | Đọc chậm lại tự nhiên; giữ `~2,5–3 s` đuôi cho màn nguồn | Chừa khung màn cuối `Production-Standard §8` |

---

## 4. Kịch bản Giọng đọc theo Beat (`D-212` · Single Source + Audio Tags)

*(1 luồng duy nhất dạng section & subsection; giữ tên file dự kiến `voice/T01_narrator_b01.wav`..`voice/T28_narrator_b09.wav` cho đợt dựng `v2.0` để không đè nhầm `VA-06..27.wav` của `VP-036_vi` `v1.0`. Kiểm bằng `check_voice_sync.py <05b> --script <05> --max-tag-ratio 0.85`.)*

### `B01` (`~0:00–0:15` · `43` tiếng) — Phát hiện: Aladdin không có trong bản thảo gốc · `T01–T03`
- **Diễn xuất:** Vào thẳng nghịch lý ở `0,15 s`, giữ tông điềm tĩnh và *deadpan* nhẹ ở `T02`.
- **Âm thanh / nhịp beat:** Không nhạc (`D-224`); nghỉ `0,45 s` sau `T01`, `0,40 s` sau `T02`.

**`T01`** (`Narrator`) -> `voice/T01_narrator_b01.wav` *(`Mở dứt khoát, nhấn "không có"`)*
```text
[measured] Aladdin không có trong Nghìn lẻ một đêm.
```

**`T02`** (`Narrator`) -> `voice/T02_narrator_b01.wav` *(`Deadpan như tự mở sách tra cứu`)*
```text
[dryly] Mở bản thảo Ả Rập gốc ra tìm từ đầu tới cuối, cũng không thấy tên anh đâu.
```

**`T03`** (`Narrator`) -> `voice/T03_narrator_b01.wav`
```text
Chưa ai tìm được bản chép tay nào của truyện này có trước bản in tiếng Pháp.
```

### `B02` (`~0:15–0:32` · `50` tiếng) — Antoine Galland hết truyện để dịch · `T04–T06`
- **Diễn xuất:** Giải thích rành mạch, bật nhẹ sự bất đắc dĩ ở `T06`.
- **Âm thanh / nhịp beat:** Nghỉ `0,75 s` trước `T04`; tiếng lật giấy cực nhẹ chuyển khung nếu có.

**`T04`** (`Narrator`) -> `voice/T04_narrator_b02.wav`
```text
Người đưa Aladdin vào sách là học giả Pháp Antoine Galland.
```

**`T05`** (`Narrator`) -> `voice/T05_narrator_b02.wav`
```text
Ông dịch từ một bản thảo Ả Rập còn dở dang, rồi tới lúc hết sạch truyện.
```

**`T06`** (`Narrator`) -> `voice/T06_narrator_b02.wav` *(`Nhấn nhẹ tình huống bị nhà xuất bản thúc`)*
```text
[mischievously] Nhà xuất bản liền tự nhét truyện Thổ Nhĩ Kỳ vào tập tám, khiến ông tức tốc đi săn thêm chuyện mới.
```

### `B03` (`~0:32–0:47` · `44` tiếng) — Cuộc gặp ở Paris (25/3/1709) · `T07–T09`
- **Diễn xuất:** Rõ mốc ngày, tách tên `Hanna Diyab` rõ ràng.
- **Âm thanh / nhịp beat:** Nghỉ `0,75 s` trước `T07`, `0,45 s` trước `T08`.

**`T07`** (`Narrator`) -> `voice/T07_narrator_b03.wav`
```text
Tháng Ba năm một nghìn bảy trăm lẻ chín, ở Paris, ông gặp một chàng trai khoảng hai mươi tuổi từ Aleppo.
```

**`T08`** (`Narrator`) -> `voice/T08_narrator_b03.wav` *(`Chậm vừa, làm rõ tên riêng`)*
```text
Tên anh là Hanna Diyab.
```

**`T09`** (`Narrator`) -> `voice/T09_narrator_b03.wav`
```text
Anh đi cùng nhà du hành Paul Lucas, vừa làm bạn đồng hành vừa làm thông dịch.
```

### `B04` (`~0:47–1:01` · `42` tiếng) — Diyab kể truyện, Galland in không ghi tên · `T10–T12`
- **Diễn xuất:** Mạch kể đều sang `T11`, rồi hạ giọng khô ở `T12`.
- **Âm thanh / nhịp beat:** Nghỉ `0,75 s` trước `T10`, `0,45 s` trước `T12`.

**`T10`** (`Narrator`) -> `voice/T10_narrator_b04.wav`
```text
Qua những buổi gặp riêng, Diyab kể cho Galland nhiều truyện, gồm cả Aladdin lẫn Ali Baba.
```

**`T11`** (`Narrator`) -> `voice/T11_narrator_b04.wav`
```text
Đầu những năm một nghìn bảy trăm mười, Galland in chúng thành sách.
```

**`T12`** (`Narrator`) -> `voice/T12_narrator_b04.wav` *(`Châm nhẹ, gọn`)*
```text
[dryly] Nhưng tên người kể thì biến mất hoàn toàn khỏi trang bìa.
```

### `B05` (`~1:01–1:28` · `78` tiếng) — Hai cách kể trong nguồn & Bối cảnh Trung Quốc (`F-12`) · `T13–T17`
- **Diễn xuất:** Đặt câu hỏi mở `T13`, đối chiếu trung thực hai nguồn, nhấn nét lạ của bối cảnh Trung Quốc ở `T16`.
- **Âm thanh / nhịp beat:** Nghỉ `0,75 s` trước `T13`, `0,85 s` sau `T13`.

**`T13`** (`Narrator`) -> `voice/T13_narrator_b05.wav`
```text
[curious] Vậy Diyab lấy câu chuyện này từ đâu?
```

**`T14`** (`Narrator`) -> `voice/T14_narrator_b05.wav`
```text
Các học giả vẫn chưa biết.
```

**`T15`** (`Narrator`) -> `voice/T15_narrator_b05.wav`
```text
Nhật ký của Galland ghi ông nghe kể miệng, nhưng nguồn khác lại bảo Diyab đưa cho ông một bản thảo.
```

**`T16`** (`Narrator`) -> `voice/T16_narrator_b05.wav` *(`Tò mò vui ở chi tiết lệch pha`)*
```text
[mischievously] Thú vị hơn, truyện mở đầu ở Trung Quốc, nhưng vua lại gọi là Sultan và sinh hoạt theo phong tục Hồi giáo.
```

**`T17`** (`Narrator`) -> `voice/T17_narrator_b05.wav`
```text
Có thể Diyab ghép truyện dọc đường tới Paris, hoặc từng tìm thấy một bản thảo cổ nay đã mất.
```

### `B06` (`~1:28–1:56` · `84` tiếng) — Du ký Vatican (`F-11`) & Giả thuyết Horta (`H-1`) · `T18–T22`
- **Diễn xuất:** Bất ngờ rõ ở phát hiện Vatican (`T18`), tương phản nhẹ ở `T20–T21`, rành mạch ở `T22`.
- **Âm thanh / nhịp beat:** Nghỉ `0,75 s` trước `T18`; dừng `0,50 s` trước `T22`.

**`T18`** (`Narrator`) -> `voice/T18_narrator_b06.wav` *(`Bất ngờ sáng rõ, nhấn tên Jérôme Lentin & Vatican`)*
```text
[surprised] Năm một nghìn chín trăm chín mươi ba, nhà sử học Jérôme Lentin tìm thấy cuốn du ký của chính Diyab tại thư viện Vatican.
```

**`T19`** (`Narrator`) -> `voice/T19_narrator_b06.wav`
```text
[thoughtful] Từ đó, học giả Paulo Lemos Horta đặt giả thuyết rằng Aladdin mang trải nghiệm của chính người kể.
```

**`T20`** (`Narrator`) -> `voice/T20_narrator_b06.wav`
```text
Thời trẻ, Diyab từng bị đuổi khỏi nghề buôn vải ở Aleppo.
```

**`T21`** (`Narrator`) -> `voice/T21_narrator_b06.wav`
```text
Rồi ông theo Lucas bước vào cung điện Versailles lộng lẫy của vua Pháp.
```

**`T22`** (`Narrator`) -> `voice/T22_narrator_b06.wav` *(`Chốt giới hạn chứng cứ dứt khoát`)*
```text
[sober] Tuy nhiên, đây mới là giả thuyết, chưa phải điều đã được chứng minh.
```

### `B07` (`~1:56–2:11` · `45` tiếng) — Lucas quên lời hứa & Diyab về Aleppo · `T23–T25`
- **Diễn xuất:** Tỉnh táo ở `T23`, ấm áp tự hào nhẹ ở `T24–T25`.
- **Âm thanh / nhịp beat:** Nghỉ `0,75 s` trước `T23`.

**`T23`** (`Narrator`) -> `voice/T23_narrator_b07.wav`
```text
Lucas từng hứa xin cho ông một vị trí ở thư viện hoàng gia, rồi lại quên mất.
```

**`T24`** (`Narrator`) -> `voice/T24_narrator_b07.wav`
```text
[warmly] Diyab quay về Aleppo, làm lại từ đầu.
```

**`T25`** (`Narrator`) -> `voice/T25_narrator_b07.wav`
```text
Điều tra dân số sau này cho thấy ông có một trong những ngôi nhà lớn nhất thành phố.
```

### `B08` (`~2:11–2:20` · `26` tiếng) — Ý mang theo (`PB-10`) · `T26–T27`
- **Diễn xuất:** Lắng xuống, nói trực tiếp với người xem.
- **Âm thanh / nhịp beat:** Nghỉ `0,75 s` trước `T26`.

**`T26`** (`Narrator`) -> `voice/T26_narrator_b08.wav`
```text
[thoughtful] Lần sau nghe một câu chuyện quen, thử hỏi ai là người kể đầu tiên.
```

**`T27`** (`Narrator`) -> `voice/T27_narrator_b08.wav`
```text
Và vì sao tên họ lại không nằm trên bìa sách.
```

### `B09` (`~2:20–2:25` · `16` tiếng) — Câu hỏi kết (`PB-9`) · `T28`
- **Diễn xuất:** Nhẹ nhàng, gợi mở, không lên giọng kêu gọi tương tác.
- **Âm thanh / nhịp beat:** Nghỉ `0,75 s` trước `T28`; giữ `~2,5–3 s` cuối cho màn nguồn (`§8`).

**`T28`** (`Narrator`) -> `voice/T28_narrator_b09.wav`
```text
[curious] Có câu chuyện nào bạn thuộc nằm lòng, mà chưa biết ai kể đầu tiên không?
```

---

## 5. Voice Quality Gate & Nhật ký Nghe Thực tế (`AA-23`)

| Hạng mục | Kết quả / trạng thái | Minh chứng |
| :--- | :--- | :--- |
| Đồng bộ `05` ↔ `05b` (`v2.0`) | `check_voice_sync.py` mode `SINGLE_STREAM` (`28/28` ID, `12/28` tagged = `42,9%`, `0` `BANNED_TAGS`) | `strip_voice_tags.py` + `check_voice_sync.py` |
| Thời lượng `v1.0` vs. Ngoại suy `v2.0` | `v1.0` (`VP-036_vi`, `320` tiếng): `73,65 s` raw / `88,10 s` timeline (`giongHaiNgoai`). `v2.0` (`428` tiếng): ngoại suy `~132,4 s` raw (`~145 s` gồm nghỉ ở `194` tiếng/phút) — cần đo audio thật. | [Versions.md](../../Versions.md) & `05_SCRIPT.md §1` |
| Nghe kiểm tra & `Voice Quality Gate` | Bản `v1.0` (`VP-036_vi`) đã được Owner duyệt hình/giọng sơ bộ nhưng chưa qua chuẩn `v2.0` (`120–150 s`); bản **`v2.0` chưa thu audio**, chờ Owner chốt giữ `v1.0` hay duyệt dựng `v2.0`. | [EPIC-049C](../../../../../../../Tasks/epics/EPIC-049_derisk-world-tales-vietnamese/incomplete/EPIC-049C_produce-and-measure.md) |

### 5a. Danh sách Re-render / Tác động nếu nâng cấp từ `VP-036_vi` (`v1.0`) lên `v2.0`
- Nếu Owner chọn **giữ `VP-036_vi` (`88,10 s`)** để test đăng nhanh `EPIC-049C`: không gen mới audio; chỉ bổ sung kiểm điện thoại và màn cuối `§8` nếu cần dựng lại.
- Nếu Owner chọn **nâng cấp lên `v2.0` (`120–150 s`, `PB-11`)**: toàn bộ `28` câu `T01..T28` (`voice/T01_narrator_b01.wav`..`T28_narrator_b09.wav`) cần tạo mới và nghe kiểm tên riêng (`Jérôme Lentin`, `Vatican`, `Sultan`, `Versailles`, `Galland`, `Diyab`), đồng thời bổ sung hình `F-11` du ký Vatican + nâng cấp `IL-7`/`IL-8` khổ dọc `9:16` ở Tầng 6–8.
