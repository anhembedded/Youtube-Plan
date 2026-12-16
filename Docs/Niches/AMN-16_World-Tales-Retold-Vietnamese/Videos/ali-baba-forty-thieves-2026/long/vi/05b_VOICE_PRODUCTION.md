# 05b — Hồ sơ Sản xuất Giọng đọc (Voice Production Dossier — Bản dài 16:9 · Rev 2.6 — Single-Stream Narrator Craft, Meme & Sound Pass)

- **Video:** Ali Baba và bốn mươi tên cướp (`ali-baba-forty-thieves-2026`)
- **Định dạng:** Bản dài 16:9 (`Profile B: Long 16:9`)
- **Ngôn ngữ:** Tiếng Việt
- **Ngách:** AMN-16_World-Tales-Retold-Vietnamese
- **Ngày lập:** 2026-12-16
- **Trạng thái:** 🟡 Draft — Rev 2.6 Meme & Cultural Relevance + Acting/Sound Pass (chờ nghe lại take bị đổi; không kế thừa PASS từ scratch Rev 2.3)
- **Phiên bản kịch bản đối chiếu:** [05_SCRIPT.md](05_SCRIPT.md) (`v2.6 Rev 2.6`, đồng bộ lời sau strip tag `1:1` mọi `T-ID` `T001..T173`)

---

## 1. Phương án & Cấu hình Giọng đọc (Voice Settings & Delivery)

### Phương án Giọng đọc (Cần owner chốt trước khi thu hàng loạt):
- [ ] **Phương án `K1` (1 giọng kể trọn — đề xuất thử trước cho Rev 2.6):** Toàn bộ kịch bản chỉ có `6` câu thoại ngắn nằm gọn trong lời kể (`"— Đã đến lúc chưa?"` ở Cảnh 1 & 7, `"— Vừng ơi, mở ra!"`, `"— Vừng ơi, đóng lại!"`, `"— Lúa mạch ơi, mở ra!"`, `"— Chưa."`); dùng một giọng kể người lớn thống nhất để giữ mạch kể liền và cá tính; không mặc định nhiều giọng hoặc minh họa kiểu thiếu nhi.
- [ ] **Phương án `K2` (tách riêng 6 câu thoại ngắn):** Giọng `Narrator` cho phần dẫn + biến tấu nhẹ cho `Morgiana` (`Cảnh 7`), `Chief` (`Cảnh 3`), `Cassim` (`Cảnh 5`) và giọng ẩn trong chum (`Cảnh 1 & 7`).
- [ ] Giọng đọc người thật / Owner tự thu hoặc giọng nhân bản cục bộ (`D-225`: `giongHaiNgoai`).

### Thông số Kỹ thuật (Theo Rev 2.6 & `Production-Standard v1.2`):
| Thông số | Giá trị cấu hình | Tác dụng cảm xúc & Giới hạn |
| :--- | :--- | :--- |
| **Định danh giọng (Voice Name / ID)** | **Đã khóa người kể chính (Owner 2026-12-16):** `Trọng Nhân - Warm & Deep Storyteller` (`suTVCcP9E3x5q1uX2iMu`) · (`Tung Anh` `cKxI7IOUsPeiDfNgV1cE` từng đối chứng `SC-03`, không chọn làm giọng chính) | Giọng trưởng thành, hóm hỉnh có chừng mực, sắc thái narrator khác câu thoại; không đọc đều. |
| **Model & Ngôn ngữ** | `eleven_v4` (`language_code="vi"`), Request Stitching (`previous_text`/`next_text` trong cảnh), `mp3_44100_192` → WAV `44.1 kHz` mono 16-bit | 1 luồng duy nhất trong `§4` kèm Audio Tags trực tiếp; rút `CLEAN` tự động bằng `strip_voice_tags.py --markdown` cho phụ đề/fallback. |
| **Tốc độ đọc (Speed / WPM)** | Giả định ban đầu: `140–150` tiếng/phút. **Đo thật Scratch Rev 2.3 (`127` câu):** Trọng Nhân `194,0` tiếng/phút (`463,28s` / `1.498` tiếng) → ngoại suy Rev 2.6 `173` câu ≈ `10.99` phút raw VO (chưa đo take mới); Tung Anh `SC-03`: `205,1` tiếng/phút | Khóa nhịp theo bản nghe thật; không ép tốc độ hay kéo dài vô cớ. |
| **Thông số giọng** | `stability=0.42`, `similarity_boost=0.78` (`eleven_v4` không dùng `style`/`speed`) | Hạ stability từ `0.55` xuống `0.42` để tăng độ biến hóa mà không lố. |
| **Tập Audio Tags đã duyệt (`15` thẻ)** | `[chuckles]`, `[confident]`, `[confused]`, `[conversational]`, `[curious]`, `[dryly]`, `[excited]`, `[measured]`, `[mischievously]`, `[sad]`, `[sarcastic]`, `[sober]`, `[surprised]`, `[thoughtful]`, `[warmly]` | **0** thẻ thuộc `BANNED_TAGS` (`[whispers]`→`[measured]`/`[sober]`, `[serious]`→`[sober]`/`[measured]`, `[sighs]`→`[dryly]`, `[annoyed]`→`[conversational]`); `67/173` câu gắn tag Rev 2.6; Scribe STT `0` tag đọc thành chữ là kết quả mẫu Rev 2.3, phải test lại take đổi. |
| **Phụ đề & Nhạc nền** | Phụ đề chữ trơn dễ đọc (cấm hộp nền đen mờ gây sọc dọc); không phủ nhạc liên tục, chừa khoảng trống cho manh mối và `Cảnh 8` (điệu múa trống) | `K1` dùng 1 kiểu phụ đề trơn nhất quán; `K2` đổi màu nhẹ ở 6 câu thoại ngắn. |

### 1b. Bản Mô tả Đạo diễn Giọng & Bối cảnh Âm thanh (`AI Voice & Audio Direction Brief`)
> Kể như một người bạn mê truyện đang giải thích và bình luận, có ý kiến riêng: chêm một câu cà khịa nhẹ khi Cassim tham, một liên tưởng khi kho có mật khẩu, một câu đồng cảm với việc bếp núc. Lời bình nói gần người nghe, như chợt nảy ý chứ không “biểu diễn câu đùa”: deadpan nhẹ ở punchline, một nhịp thở, rồi trở về câu chuyện. Từ meme đọc tự nhiên như tiếng Việt đời thường; không gằn giọng, không nhấn mọi từ hot. Giữ giọng ấm khi giới thiệu Morgiana, dừng hài hoàn toàn trước khi Cassim chết (`T078`), khi kể tang lễ/giải phóng nô lệ (`[NO-HUMOR ZONE]`). Đoạn ghi công ngắn cuối bài, chân thành, không đọc như giảng bài.

---

## 2. Từ điển Phiên âm & Xử lý Phát âm (`Pronunciation Glossary`)

*(Giữ nguyên tên Latin và năm bằng chữ trong TTS, không nhúng IPA vào payload; kiểm nghe kỹ các tên mới trên scratch/full take.)*

| Từ ngữ gốc | Dạng đọc TTS | Hướng dẫn đọc & `/IPA/` | Mốc kiểm nghe (`T-ID`) |
| :--- | :--- | :--- | :--- |
| Ali Baba | `Ali Baba` | `a-li ba-ba` | Xuyên suốt `SC-01..09`: đọc rõ, không dính âm. |
| Cassim | `Cassim` | `ca-xim` (`/ˈkæsɪm/`) | `SC-02, 04, 05`: thống nhất ngữ điệu. |
| Morgiana | `Morgiana` | `mo-gi-a-na` (`/mɔːrˈdʒɑːnə/`) | `SC-05..09`: kiểm kỹ không đọc thành `"móc-gi-a-na"`. |
| Baba Mustapha | `Baba Mustapha` | `ba-ba mút-ta-pha` | `SC-05, 06`: ngắt nhẹ giữa `Baba` và `Mustapha`. |
| Cogia Houssain | `Cogia Houssain` | `cô-gia hút-xên` (dạng Pháp của Galland) | `SC-08` (`T135`): tên mới Rev 2, bắt buộc nghe kiểm take thật. |
| Abdalla | `Abdalla` | `áp-đa-la` | `SC-08` (`T149`): tên mới Rev 2, không nuốt âm `d`. |
| Antoine Galland / Galland | `Antoine Galland` / `Galland` | `ăng-toan ga-lăng` (`/ɑ̃.twan ɡa.lɑ̃/`) | `SC-09` (`T169`). |
| Hanna Diyab / Diyab | `Hanna Diyab` / `Diyab` | `han-na đi-áp` (`/ˈhænə diˈjɑːb/`) | `SC-09` (`T169`). |
| Aleppo / Paris | `Aleppo` / `Paris` | `a-lép-pô` / `pa-ri` | `SC-09` (`T169`). |
| server / cabin | `server` / `cabin` | Đọc như giao tiếp Việt quen dùng; không đánh vần | `T074, T146`; nếu khó nghe, đề xuất sửa cả `05` và `05b` đồng thời. |

---

## 3. Quy ước Ngắt nghỉ & Chỉ đạo Diễn xuất theo Cụm Beat

- **Quy tắc 1 luồng (`D-212` + `D-237`):** `§4` giữ 173 câu kèm Audio Tags trực tiếp để review; không dùng `<break>`, `[pause]`, `BANNED_TAGS` hoặc mã nguồn `[E-nn]` trong ```` ```text ````. Tham chiếu chi tiết tại [`rules/03_STYLE_GUIDE.md`](../../../../rules/03_STYLE_GUIDE.md).
- **Khoảng lặng tách ngoài file âm thanh (`video-retime` / `timeline.json`):**
  - `SC-01`: Chừa `~1,0–1,5 s` ngay sau `"— Đã đến lúc chưa?"` (`T005`) và một nhịp sau `T006`.
  - `SC-03`: Chừa khoảng lặng ngắn lúc cửa đá đóng/mở; `T038–T040` đọc liền như trò chuyện, `T043` deadpan.
  - `SC-05`: `T068–T075` là running joke; dồn im lặng sau mật khẩu sai (`T069 -> T070`); ngắt hẳn hài từ `T078`.
  - `SC-07`: Tái sử dụng bố cục mở đầu với khoảng dừng ngắn sau `"— Đã đến lúc chưa?"` (`T117`) và `"— Chưa."` (`T122`).
  - `SC-08`: Dừng nhạc đột ngột ở `T153`, giữ khoảng lặng trước `"Tên thủ lĩnh ngã xuống."` (`T154`).
  - `SC-09`: Chừa `~1,0–1,5 s` trước câu hỏi kết `T173` và cửa sổ cuối cho màn nguồn/ghi công (`Production-Standard §8`).

### 3a. Chỉ đạo Diễn xuất Từng Cụm Beat (5 Yếu tố)

| Cảnh | Dải `T-ID` | Ý đồ diễn xuất | Trạng thái cảm xúc | Thái độ người kể | Ngữ điệu, nhịp & ngắt nghỉ | Chuyển tông / `[NO-HUMOR ZONE]` |
| :---: | :---: | :--- | :--- | :--- | :--- | :--- |
| `SC-01` | `T001–T012` | Gài hook bí ẩn chum dầu và hỏi vì sao khách buôn dầu xuất hiện | Hồi hộp → hóm hỉnh → mời gọi | Bạn kể tinh ý, biết bật aside | `T001–004` nhanh vừa; `T005` giọng gần, nén; `T007` deadpan nhẹ | `T012` chuyển sang giọng kể cổ ấm rõ |
| `SC-02` | `T013–T022` | Đối lập hai anh em qua chi tiết thường ngày cho người đi làm đồng cảm | Bình thản → cà khịa nhẹ → tò mò | Mỉa mai duyên ở vận may thiên vị | `T018–019` đối cặp gọn; `T021` gần gũi không la; `T022` kéo sang `SC-03` | — |
| `SC-03` | `T023–T045` | Tạo không khí nấp cây kỳ ảo, tung running joke bảo mật/tăng ca | Căng nấp → kinh ngạc → hóm hỉnh | Bình luận viên trải nghiệm hang đá | `T023–028` thấp giọng; `T029/035` uy; `T038–040` liền ý; `T043` punchline hạ cuối | `T044–045` hạ cười gài manh mối đồng tiền |
| `SC-04` | `T046–T064` | Đời thường vợ chồng đếm/đong → bẫy đồng vàng → đối đầu & setup hạt vừng | Duyên nhẹ → kín đáo → căng thẳng | Deadpan chuyện kế toán/hóng chuyện | Dừng nhẹ trước reveal `T056`; `T061–063` nối callback bảo mật và bá khí; `T064` gọn | `T059` căng thật, không biếm họa Cassim |
| `SC-05` | `T065–T092` | Đẩy running joke quên mật khẩu lên đỉnh rồi cắt đột ngột sang bi kịch | Tự tin → bối rối → trầm nghiêm | Đùa khô tình huống rồi nghiêm hẳn | `T068–075` leo thang ngũ cốc; `T077` hạ hẳn giọng | **Từ `T078` `[NO-HUMOR ZONE]`:** cái chết & tang lễ Cassim, thân phận nô lệ Morgiana |
| `SC-06` | `T093–T109` | Đấu trí vui qua mẹo biến dấu phấn thành đồng phục cả phố | Tò mò → dí dỏm → nguy hiểm | Kể trinh thám có duyên, giữ nhịp căng | `T100–103` tăng nhịp rồi chốt punchline khô; `T106` khen mẹo cũ | `T104`, `T107` tắt hài hoàn toàn khi do thám bị giết |
| `SC-07` | `T110–T134` | Lặp lại hook `T005` từ góc nhìn Morgiana, bật reveal 37 chum & triệt hạ gọn | Lén lút → bất ngờ → nghiêm trọng → ấm | Tỉnh táo kiểm soát tình hình | `T117` giữ màu giọng T005; `T122` khẽ lạnh; `T125–126` aside gọn | `T127–132` `[NO-HUMOR ZONE]` dầu nóng, cái chết & trả tự do; `T133` nhận xét sau khi an toàn |
| `SC-08` | `T135–T164` | Bữa tối đời thường đổi thực đơn → nhận diện thủ lĩnh qua kiêng muối & dao | Thân thiện → châm nhẹ → căng tột độ → lắng | Đồng cảm người nấu, thẳng thắn nhận định | `T141–144` đời thường; `T146–147` hạ giọng; `T153` dừng đột ngột | `T154–157` `[NO-HUMOR ZONE]` trống ngừng/đổ máu; `T158` bình luận sau khi đã hiểu rõ |
| `SC-09` | `T165–T173` | Trả lời công trạng Morgiana, payoff Morgiana, ghi công ngắn, CTA thân mật | Trò chuyện → hào hứng → điềm tĩnh | Ấm và có quan điểm; ghi công ngắn | `T167` deadpan; `T168` nhấn bất ngờ nhan đề; `T169` rõ tên/năm | `T170–173` trở lại nhân vật và hỏi nhẹ |


### 3b. Entertainment-first, meme, diễn xuất và âm thanh — Rev 2.6 (review pass)
- Direction: lấy mạch hành động, góc nhìn nhân vật, hài tình huống làm chính. Không mở lời hứa khảo cứu, rút đoạn nguồn từ T174..T182; phần lịch sử văn bản ở 05 §2d và mô tả. Trailer Cassim 60–90s có hồ sơ riêng, chốt voice cùng Long.
- Tham chiếu nhật ký MF-01..MF-06 trong 05 §1b: tìm nhóm FB/TikTok bị chặn, Threads không có bài nhóm kiểm chứng; tham khảo Tuổi Trẻ 14/12, Kênh14 10/12, Thời báo Văn học Nghệ thuật 16/12/2026. Không nhận đã kiểm group trực tiếp.
- Trọng tâm: hài tỉnh bơ theo tình tiết, narrator có nhận xét riêng; giảm slang cũ không giúp ý, giữ lời thoại nhân vật nguyên bản, không đùa ở các NO-HUMOR ZONE. 
- **Audio Tags** chỉ nằm trực tiếp trong block TTS, đúng 15 thẻ đã duyệt; dùng [dryly] cho punchline khô, [mischievously] khi châm nhẹ, [thoughtful] khi diễn giải, [warmly]/[sober] khi cần chuyển tông. Không tự bổ sung thẻ, không sửa engine/voice/stability/similarity.
- **Sound descriptors** nằm ở mục Âm thanh / nhịp cảnh theo T-ID (đồng bộ 05); âm môi trường, EQ nhẹ, nhạc, khoảng lặng là việc mix/timeline, không đẩy vào payload voice. Không dùng reaction SFX/viral sound có bản quyền, không thêm cười giả, không áp quota SFX. Khoảng lặng chỉ là đề xuất cần khóa theo take thật.
- 05 là lời gốc sạch; 05b duy trì duy nhất một luồng TTS có Audio Tag (§4); rút CLEAN bằng strip_voice_tags.py, không nhân bản danh mục TTS.

---

## 4. Kịch bản Giọng đọc theo Cảnh (`D-212` · Single Source + Audio Tags)

*(1 luồng duy nhất dạng section & subsection để review trực tiếp cùng Audio Tags; rút bản `CLEAN` tự động qua `strip_voice_tags.py --markdown` khi làm phụ đề hoặc fallback model không hỗ trợ tag. Chỉ giữ ghi chú `*(...)*` ở câu có lưu ý diễn xuất riêng ngoài `§3a`.)*

### `SC-01` (`00:00–00:48` · `135` tiếng · ngoại suy scratch / chưa đo take mới) — Vị khách đến vào buổi tối · `T001–T012`
- **Diễn xuất:** Bí ẩn, T007 bật nhẹ phản ứng meme của người kể rồi tiếp tục mạch; không đọc thành quảng cáo.
- **Âm thanh / nhịp cảnh:** T001–003: nền sân tối, tiếng gõ cửa và chân la xa; T004 giảm nền, T005 giọng gần và khép kín, im 1,0 s. T007 deadpan rất ngắn. T009–011 nhấn nghịch lý và câu hỏi về vị khách, không lời hứa khảo cứu; T012 cắt âm ban ngày.

**`T001`** (`Narrator`) -> `voice/T001_narrator_sc01.wav` *(`Nhanh vừa, bí ẩn; tựa một cảnh đã xảy ra, không lê thê`)*
```text
Một người buôn dầu gõ cửa xin ngủ nhờ.
```

**`T002`** (`Narrator`) -> `voice/T002_narrator_sc01.wav`
```text
Chủ nhà mở cửa, cho đoàn la chở ba mươi tám chiếc chum vào sân.
```

**`T003`** (`Narrator`) -> `voice/T003_narrator_sc01.wav`
```text
Đêm xuống, một cô gái ra sân lấy dầu.
```

**`T004`** (`Narrator`) -> `voice/T004_narrator_sc01.wav`
```text
Từ chiếc chum gần nhất, bỗng có tiếng người thì thầm:
```

**`T005`** (`Narrator / Giọng trong chum`) -> `voice/T005_thoai_sc01.wav` *(`Giọng thật khẽ, gần và nén; không kéo thì thầm giả. Đồng nhất sắc thái T117.`)*
```text
[measured] Đã đến lúc chưa?
```

**`T006`** (`Narrator`) -> `voice/T006_narrator_sc01.wav` *(`Ngạc nhiên bị nén; không ngắt thứ tự phản ứng`)*
```text
Cô đứng sững.
```

**`T007`** (`Narrator`) -> `voice/T007_narrator_sc01.wav` *(`Một câu khô, không cười, không cắt mất bí ẩn.`)*
```text
[dryly] Chum dầu biết nói. Tôi chưa gặp mặt hàng nào chăm tương tác với khách thế này.
```

**`T008`** (`Narrator`) -> `voice/T008_narrator_sc01.wav` *(`Ngạc nhiên bị nén; không ngắt thứ tự phản ứng`)*
```text
Ali Baba không biết mình vừa đón ai vào nhà.
```

**`T009`** (`Narrator`) -> `voice/T009_narrator_sc01.wav` *(`Nhận ra truyện quen, nhấn tên, không đọc intro quảng cáo.`)*
```text
[warmly] Đúng rồi, đây là Ali Baba và bốn mươi tên cướp.
```

**`T010`** (`Narrator`) -> `voice/T010_narrator_sc01.wav` *(`Gieo nghịch lý, hạ cuối và nối câu hỏi.`)*
```text
[thoughtful] Một câu thần chú mở được cửa kho vàng, nhưng chưa chắc đóng được mọi rắc rối.
```

**`T011`** (`Narrator`) -> `voice/T011_narrator_sc01.wav` *(`Hỏi từ tình huống cụ thể, không hứa bài khảo cứu.`)*
```text
[curious] Làm sao một người đốn củi lại rước vị khách kỳ quặc này vào nhà?
```

**`T012`** (`Narrator`) -> `voice/T012_narrator_sc01.wav` *(`Ấm và rõ lời hứa; chuyển sang giọng kể cổ`)*
```text
Hãy trở về một thành phố ở Ba Tư, nơi có hai anh em.
```

### `SC-02` (`00:48–01:33` · `136` tiếng · ngoại suy scratch / chưa đo take mới) — Hai anh em, hai số phận · `T013–T022`
- **Diễn xuất:** Tương phản hai anh em bằng sự trớ trêu thường ngày; gần gũi người đi làm.
- **Âm thanh / nhịp cảnh:** T013–020: âm thanh đời thường thưa, tiếng tiền/nhát củi theo hình nếu có; T021 rút nhạc một nhịp cho punchline nhiệm vụ hệ thống; T022 tiếng vó ngựa từ xa làm cầu âm sang cảnh 3. Không thêm âm game mặc định.

**`T013`** (`Narrator`) -> `voice/T013_narrator_sc02.wav` *(`Bình thản, đối lập hai số phận qua chi tiết`)*
```text
Cha mất, Cassim và Ali Baba chia nhau một gia sản không đáng là bao.
```

**`T014`** (`Narrator`) -> `voice/T014_narrator_sc02.wav` *(`Deadpan nhẹ ở vận may chia thiên vị; không lên lớp`)*
```text
[sarcastic] Gia sản chia đều, còn vận may thì hình như chia hơi thiên vị.
```

**`T015`** (`Narrator`) -> `voice/T015_narrator_sc02.wav` *(`Bình thản, đối lập hai số phận qua chi tiết`)*
```text
Cassim cưới một góa phụ giàu có, tiếp quản việc buôn bán, có cửa hàng và người phục dịch.
```

**`T016`** (`Narrator`) -> `voice/T016_narrator_sc02.wav`
```text
Ali Baba cưới một người phụ nữ cũng nghèo như mình.
```

**`T017`** (`Narrator`) -> `voice/T017_narrator_sc02.wav`
```text
Anh có ba con lừa, sống bằng nghề đốn củi.
```

**`T018`** (`Narrator`) -> `voice/T018_narrator_sc02.wav` *(`Nói thẳng, vừa đủ tạo cặp đối lập với T019`)*
```text
Một người sáng ra đếm tiền.
```

**`T019`** (`Narrator`) -> `voice/T019_narrator_sc02.wav` *(`Ngắt rất nhẹ trước bó củi; kiểu kể hóm hỉnh`)*
```text
[mischievously] Người kia sáng ra đếm xem hôm nay chặt được bao nhiêu bó củi.
```

**`T020`** (`Narrator`) -> `voice/T020_narrator_sc02.wav` *(`Bình thản, đối lập hai số phận qua chi tiết`)*
```text
Từ ngày giàu lên, Cassim hầu như chẳng còn coi Ali Baba là em mình.
```

**`T021`** (`Narrator`) -> `voice/T021_narrator_sc02.wav` *(`Setup nhiệm vụ đời thường, bật nhẹ ý phần thưởng; không báo trước kho vàng.`)*
```text
[mischievously] Nhiệm vụ hệ thống hôm ấy vẫn là đốn củi. Phần thưởng thì hơi vượt mô tả công việc.
```

**`T022`** (`Narrator`) -> `voice/T022_narrator_sc02.wav` *(`Nâng nhẹ sức tò mò; câu sau kéo sang Cảnh 3`)*
```text
Hôm ấy, khi đang gom củi, anh nghe tiếng vó ngựa dồn dập.
```

### `SC-03` (`01:33–03:09` · `289` tiếng · ngoại suy scratch / chưa đo take mới) — Thứ đáng giá hơn cả vàng · `T023–T045`
- **Diễn xuất:** Kỳ ảo kết hợp running joke bảo mật, khóa/mật khẩu; giữ chất vật lý cửa đá và kỳ thú kho báu.
- **Âm thanh / nhịp cảnh:** T023–028: gió lá, vó ngựa xa, hạ nền trước T029; T030 ma sát cửa đá; T033–037 giữ room tone và góc nhìn, không chen meme. T038–040 một câu bình bảo mật, giảm nền sau T040 để T041 vàng hiện ra; T043 deadpan rồi dẫn đồng tiền T045.

**`T023`** (`Narrator`) -> `voice/T023_narrator_sc03.wav` *(`Thấp giọng, quan sát từ tán cây; tăng sự chờ đợi`)*
```text
Sợ bị phát hiện, Ali Baba trèo lên một cây lớn, nấp sau tán lá.
```

**`T024`** (`Narrator`) -> `voice/T024_narrator_sc03.wav`
```text
Đoàn kỵ sĩ dừng lại gần đó.
```

**`T025`** (`Narrator`) -> `voice/T025_narrator_sc03.wav` *(`Nói tỉnh bơ như đúc kết, không cười lớn; giữ tiếng động ngoài rừng thấp.`)*
```text
[dryly] Đếm đến bốn mươi người, Ali Baba bỗng thấy làm người hướng nội cũng có lợi.
```

**`T026`** (`Narrator`) -> `voice/T026_narrator_sc03.wav` *(`Thấp giọng, quan sát từ tán cây; tăng sự chờ đợi`)*
```text
Túi nào túi nấy nặng trịch, mà điểm hẹn lại là một vách núi.
```

**`T027`** (`Narrator`) -> `voice/T027_narrator_sc03.wav`
```text
Họ buộc ngựa rồi tiến về phía vách núi.
```

**`T028`** (`Narrator`) -> `voice/T028_narrator_sc03.wav`
```text
Người dẫn đầu vạch bụi cây trước vách đá và cất tiếng:
```

**`T029`** (`Narrator / Thủ lĩnh`) -> `voice/T029_thoai_sc03.wav` *(`Thần chú rõ, bình thản mà có uy`)*
```text
[confident] Vừng ơi, mở ra!
```

**`T030`** (`Narrator`) -> `voice/T030_narrator_sc03.wav` *(`Ngạc nhiên rồi nén nhịp; để cửa đá có khoảng thở`)*
```text
Một cánh cửa mở ra giữa vách đá.
```

**`T031`** (`Narrator`) -> `voice/T031_narrator_sc03.wav`
```text
Từng người biến mất vào trong.
```

**`T032`** (`Narrator`) -> `voice/T032_narrator_sc03.wav`
```text
Đóng lại cái là vách núi trông như chưa từng có cửa.
```

**`T033`** (`Narrator`) -> `voice/T033_narrator_sc03.wav` *(`Giữ góc nhìn sau tán lá, kể chậm vừa, không joke.`)*
```text
Ali Baba vẫn nép trên tán cây. Một lúc sau, cánh cửa mở lần nữa, từng người lần lượt trở ra.
```

**`T034`** (`Narrator`) -> `voice/T034_narrator_sc03.wav` *(`Tạo setup cho câu thần chú thứ hai.`)*
```text
Trước khi rời đi, tên thủ lĩnh quay lại phía vách đá và nói:
```

**`T035`** (`Narrator / Thủ lĩnh`) -> `voice/T035_thoai_sc03.wav` *(`Cùng âm sắc giọng thủ lĩnh với T029; chắc, gọn`)*
```text
[confident] Vừng ơi, đóng lại!
```

**`T036`** (`Narrator`) -> `voice/T036_narrator_sc03.wav` *(`Từ dè chừng sang tò mò; T039–040 nối ý, không gào`)*
```text
Tiếng vó ngựa xa dần.
```

**`T037`** (`Narrator`) -> `voice/T037_narrator_sc03.wav` *(`Gần gũi với tò mò của nhân vật; không tiết lộ vàng trước reveal.`)*
```text
Ali Baba trèo xuống, bước đến sát vách đá. Nhìn từ bên ngoài, chẳng có gì giống một lối vào.
```

**`T038`** (`Narrator`) -> `voice/T038_narrator_sc03.wav` *(`Tò mò thực sự, chuyển sang câu hỏi bảo mật rất đời thường`)*
```text
[curious] Mật khẩu thì nghe được rồi, nhưng cái hang có xác thực hai lớp không nhỉ?
```

**`T039`** (`Narrator`) -> `voice/T039_narrator_sc03.wav` *(`Từ dè chừng sang tò mò; T039–040 nối ý, không gào`)*
```text
Anh thử lặp lại câu thần chú.
```

**`T040`** (`Narrator`) -> `voice/T040_narrator_sc03.wav` *(`Chốt gọn; nhường khoảng trống cho ánh sáng kho báu.`)*
```text
[dryly] Cửa mở thật. Năm sao trải nghiệm, một sao bảo mật.
```

**`T041`** (`Narrator`) -> `voice/T041_narrator_sc03.wav` *(`Bật kỳ ảo, đi chậm hơn ở reveal; nhường hình.`)*
```text
[surprised] Ánh sáng từ trên cao rọi xuống. Trước mắt anh là những đống vàng bạc, cuộn vải quý và túi tiền chất đầy hang.
```

**`T042`** (`Narrator`) -> `voice/T042_narrator_sc03.wav`
```text
Anh lấy vừa sức ba con lừa, phủ củi lên vàng rồi đóng cửa hang.
```

**`T043`** (`Narrator`) -> `voice/T043_narrator_sc03.wav` *(`Đọc deadpan; giữ cú chốt ba con lừa tăng ca, bỏ chuckle để tránh tạo tiếng cười máy.`)*
```text
[dryly] Sáng đi đốn củi, chiều đã có tiền nghỉ hưu sớm; riêng ba con lừa thì hôm ấy tăng ca.
```

**`T044`** (`Narrator`) -> `voice/T044_narrator_sc03.wav` *(`Hạ cười, gài mật khẩu quý hơn vàng`)*
```text
[thoughtful] Thứ hời nhất không phải mấy túi vàng, mà là mật khẩu của cả kho.
```

**`T045`** (`Narrator`) -> `voice/T045_narrator_sc03.wav` *(`Mỉa mai kín, gài đồng tiền sang cảnh sau`)*
```text
Anh chỉ không ngờ một đồng tiền duy nhất sắp làm lộ cả hai.
```

### `SC-04` (`03:09–04:30` · `241` tiếng · ngoại suy scratch / chưa đo take mới) — Món đồ mượn của người chị dâu · `T046–T064`
- **Diễn xuất:** Deadpan ở chuyện kế toán, hóng chuyện và một đồng tiền; khâu vận chuyển gài mật khẩu.
- **Âm thanh / nhịp cảnh:** T046–055: tiếng xu và đấu gỗ nhỏ; T048 một câu kế toán, T049–051 nối nhu cầu đong vàng. Im trước T056, T057 chốt ngắn ở voice trần; T063 bá khí không fanfare; T064 chuyển tò mò sang hang.

**`T046`** (`Narrator`) -> `voice/T046_narrator_sc04.wav` *(`Đời thường, duyên nhẹ; nhấn đối lập đếm/đong`)*
```text
Ali Baba đóng cửa, trút vàng xuống trước mặt vợ.
```

**`T047`** (`Narrator`) -> `voice/T047_narrator_sc04.wav`
```text
Hai người bắt đầu đếm.
```

**`T048`** (`Narrator`) -> `voice/T048_narrator_sc04.wav` *(`Châm nhẹ đời công sở; nói liền nửa sau, không kéo giọng.`)*
```text
[mischievously] Hai vợ chồng vừa thoát nghèo đã phải làm kế toán, mà không ai được trả lương.
```

**`T049`** (`Narrator`) -> `voice/T049_narrator_sc04.wav` *(`Đời thường, duyên nhẹ; nhấn đối lập đếm/đong`)*
```text
Anh muốn chôn tiền cho kín.
```

**`T050`** (`Narrator`) -> `voice/T050_narrator_sc04.wav` *(`Xác lập lý do mượn đấu; giảm joke dồn dập.`)*
```text
Vợ anh muốn đếm cho hết, nhưng số vàng nhiều đến mức đếm tay chẳng xuể.
```

**`T051`** (`Narrator`) -> `voice/T051_narrator_sc04.wav` *(`Đời thường, duyên nhẹ; nhấn đối lập đếm/đong`)*
```text
Bà sang nhà Cassim mượn một cái đấu, thứ dùng để đong thóc gạo.
```

**`T052`** (`Narrator`) -> `voice/T052_narrator_sc04.wav` *(`Nói thuật ngữ nghiêm chỉnh với thái độ hóng chuyện; sang câu T053 bằng tò mò.`)*
```text
[dryly] Chị dâu nghe xong lập tức chuyển từ cho mượn đồ sang thẩm định tài sản nhà bên.
```

**`T053`** (`Narrator`) -> `voice/T053_narrator_sc04.wav` *(`Đời thường, duyên nhẹ; nhấn đối lập đếm/đong`)*
```text
[curious] Nhà nghèo ấy có thứ gì nhiều đến mức phải mượn đấu?
```

**`T054`** (`Narrator`) -> `voice/T054_narrator_sc04.wav` *(`Kín đáo, nhỏ giọng; để hình ảnh làm reveal`)*
```text
Bà bôi một lớp mỡ dưới đáy đấu rồi mới đưa cho em dâu.
```

**`T055`** (`Narrator`) -> `voice/T055_narrator_sc04.wav`
```text
Đến lúc nhận lại cái đấu, chị dâu lật đáy lên và thấy:
```

**`T056`** (`Narrator`) -> `voice/T056_narrator_sc04.wav` *(`Reveal — một đồng vàng, dừng ngắn`)*
```text
[surprised] Một đồng tiền vàng.
```

**`T057`** (`Narrator`) -> `voice/T057_narrator_sc04.wav` *(`Callback hang đá, chốt như kết luận kỹ thuật; để đồng xu ngừng rung trước khi nói.`)*
```text
[dryly] Bí mật trị giá cả kho vàng, bị lộ vì đúng một đồng. Lỗi bảo mật ở khâu người dùng.
```

**`T058`** (`Narrator`) -> `voice/T058_narrator_sc04.wav` *(`Từ trớ trêu sang đối đầu; không caricature Cassim`)*
```text
Sáng hôm sau, Cassim tìm đến nhà em.
```

**`T059`** (`Narrator`) -> `voice/T059_narrator_sc04.wav` *(`Trở về căng thẳng thật; tránh hài`)*
```text
Đến nước này, ông anh đem luôn chuyện tố cáo ra dọa em mình.
```

**`T060`** (`Narrator`) -> `voice/T060_narrator_sc04.wav` *(`Từ trớ trêu sang đối đầu; không caricature Cassim`)*
```text
Ali Baba đành kể chuyện hang đá, mật khẩu, rồi đề nghị chia sẻ kho báu.
```

**`T061`** (`Narrator`) -> `voice/T061_narrator_sc04.wav` *(`Aside quyền truy cập, nối callback bảo mật`)*
```text
[sarcastic] Nhưng Cassim không muốn được chia tiền, ông muốn có luôn quyền truy cập kho vàng.
```

**`T062`** (`Narrator`) -> `voice/T062_narrator_sc04.wav` *(`Tinh nghịch nhưng gọn, nhấn tất tay`)*
```text
[mischievously] Ông chuẩn bị hẳn mười con la kéo rương lớn, xác định chơi một chuyến tất tay.
```

**`T063`** (`Narrator`) -> `voice/T063_narrator_sc04.wav` *(`Khen giả bộ, hơi nâng ở bá khí rồi T064 kéo về chi tiết nhỏ.`)*
```text
[mischievously] Nhìn ông anh chuẩn bị xuất phát, đúng là bá khí.
```

**`T064`** (`Narrator`) -> `voice/T064_narrator_sc04.wav` *(`Hạt vừng là setup; nói gọn, không ngắt quá lâu`)*
```text
[mischievously] Chỉ cần nhớ một thứ bé tí: tên hạt vừng.
```

### `SC-05` (`04:30–06:12` · `303` tiếng · ngoại suy scratch / chưa đo take mới) — Một từ biến mất · `T065–T092`
- **Diễn xuất:** Mật khẩu sai gây hài vì tình thế; không có nút lấy lại, sau đó ngừng đùa, chuyển mất mát; Morgiana xuất hiện đúng mức trang trọng.
- **Âm thanh / nhịp cảnh:** T065–069: room tone hang, tiếng đá rồi khô; T069→070 im 0,6–1,0 s; T074–075 chốt running joke, tắt chất hài từ T076. T078 tiếng vó ngựa vọng xa, T079 nghiêm; T080–092 tránh mọi cue hài, không đặc tả cái chết.

**`T065`** (`Narrator`) -> `voice/T065_narrator_sc05.wav` *(`Tự tin, hào hứng rồi chững lại`)*
```text
Cassim tìm thấy vách đá, đọc mật khẩu.
```

**`T066`** (`Narrator`) -> `voice/T066_narrator_sc05.wav`
```text
Cửa mở rồi khép lại sau lưng ông.
```

**`T067`** (`Narrator`) -> `voice/T067_narrator_sc05.wav`
```text
Ông kéo những bao vàng lớn ra gần cửa, tính xem còn nhét thêm được bao nhiêu.
```

**`T068`** (`Narrator`) -> `voice/T068_narrator_sc05.wav` *(`Deadpan đăng xuất; rất tự nhiên, không kéo dài`)*
```text
[mischievously] Đầy đủ cả rồi, giờ chỉ việc đăng xuất.
```

**`T069`** (`Narrator / Cassim`) -> `voice/T069_thoai_sc05.wav` *(`Cassim gọi đầy tự tin; sau thoại chờ một nhịp`)*
```text
[confident] Lúa mạch ơi, mở ra!
```

**`T070`** (`Narrator`) -> `voice/T070_narrator_sc05.wav` *(`Khựng thật, không meme âm thanh`)*
```text
[surprised] Không có gì xảy ra.
```

**`T071`** (`Narrator`) -> `voice/T071_narrator_sc05.wav` *(`Bối rối`)*
```text
[confused] Cassim thử lại.
```

**`T072`** (`Narrator`) -> `voice/T072_narrator_sc05.wav` *(`Thử một đáp án khác như tự nhiên`)*
```text
[confused] Lúa mì.
```

**`T073`** (`Narrator`) -> `voice/T073_narrator_sc05.wav` *(`Nói nhanh nhẹ, không cường điệu`)*
```text
Rồi cả một danh sách ngũ cốc.
```

**`T074`** (`Narrator`) -> `voice/T074_narrator_sc05.wav` *(`Nói như thông báo lỗi hệ thống, không robot hóa giọng; T075 chốt rồi hạ tông.`)*
```text
[dryly] Dữ liệu không khớp với server gốc. Truy cập bị từ chối.
```

**`T075`** (`Narrator`) -> `voice/T075_narrator_sc05.wav` *(`Chốt callback mật khẩu, giọng khô, không hype`)*
```text
[dryly] Khổ nỗi, cái hang này lại không có nút quên mật khẩu.
```

**`T076`** (`Narrator`) -> `voice/T076_narrator_sc05.wav` *(`Nhịp giảm, chuẩn bị cảm giác bế tắc`)*
```text
Mới phút trước ông còn lo không đủ rương.
```

**`T077`** (`Narrator`) -> `voice/T077_narrator_sc05.wav` *(`Hạ giọng, câu này không còn là đùa`)*
```text
[thoughtful] Giờ thì cả hang vàng chẳng giúp ông nhớ nổi một từ.
```

**`T078`** (`Narrator`) -> `voice/T078_narrator_sc05.wav` *(`Hạ tông thật, cho tiếng động đứng riêng một nhịp.`)*
```text
[sober] Rồi bên kia vách đá vọng lại tiếng vó ngựa.
```

**`T079`** (`Narrator`) -> `voice/T079_narrator_sc05.wav` *(`Giữ lạnh, không pha trò, không đặc tả bạo lực.`)*
```text
Băng cướp đã trở về. Cassim vẫn chưa tìm được đường ra.
```

**`T080`** (`Narrator`) -> `voice/T080_narrator_sc05.wav` *(`Mất mát, đọc trầm`)*
```text
Tối hôm đó, Cassim không về nhà.
```

**`T081`** (`Narrator`) -> `voice/T081_narrator_sc05.wav` *(`Lo lắng thật`)*
```text
Vợ ông chờ mãi, cuối cùng nhờ Ali Baba đi tìm.
```

**`T082`** (`Narrator`) -> `voice/T082_narrator_sc05.wav` *(`Tiết chế và nghiêm`)*
```text
[sad] Người em đến hang và phát hiện Cassim đã bị giết.
```

**`T083`** (`Narrator`) -> `voice/T083_narrator_sc05.wav` *(`Trầm, thông cảm; Morgiana xuất hiện rõ vai trò`)*
```text
Ali Baba đưa thi thể anh trai về thành.
```

**`T084`** (`Narrator`) -> `voice/T084_narrator_sc05.wav`
```text
Nhưng nếu hàng xóm biết Cassim chết thế nào, người ta sẽ đặt câu hỏi.
```

**`T085`** (`Narrator`) -> `voice/T085_narrator_sc05.wav`
```text
Những câu hỏi ấy có thể dẫn thẳng về hang kho báu.
```

**`T086`** (`Narrator`) -> `voice/T086_narrator_sc05.wav`
```text
Ali Baba nhờ đến Morgiana, một cô gái đang sống trong thân phận nô lệ tại nhà Cassim.
```

**`T087`** (`Narrator`) -> `voice/T087_narrator_sc05.wav`
```text
Cô bí mật nhờ người thợ giày Baba Mustapha chuẩn bị thi thể và thu xếp để hàng xóm tưởng Cassim qua đời vì bệnh.
```

**`T088`** (`Narrator`) -> `voice/T088_narrator_sc05.wav`
```text
Một đám tang diễn ra trước mắt cả khu phố mà không ai biết chuyện trong rừng.
```

**`T089`** (`Narrator`) -> `voice/T089_narrator_sc05.wav`
```text
Theo bản truyện xưa, Ali Baba sau đó cưới góa phụ của anh trai và chuyển đến nhà Cassim.
```

**`T090`** (`Narrator`) -> `voice/T090_narrator_sc05.wav` *(`Nhẹ đi rồi tăng căng thẳng; nhấn bí mật chưa chấm dứt`)*
```text
Tưởng mọi chuyện đã khép lại.
```

**`T091`** (`Narrator`) -> `voice/T091_narrator_sc05.wav`
```text
Nhưng khi băng cướp quay về hang, thi thể Cassim đã biến mất.
```

**`T092`** (`Narrator`) -> `voice/T092_narrator_sc05.wav`
```text
Chúng biết còn một người nữa giữ bí mật.
```

### `SC-06` (`06:12–07:23` · `211` tiếng · ngoại suy scratch / chưa đo take mới) — Một con phố toàn những dấu giống nhau · `T093–T109`
- **Diễn xuất:** Đấu trí vui qua cách cô biến dấu thành đồng phục cả phố; không joke tại sự trừng phạt.
- **Âm thanh / nhịp cảnh:** T096–103: phấn cọ gỗ từng dấu, ngắt 0,3–0,5 s trước T102; T103 giảm nền cho punchline. T106 nhịp nhẹ giữa hai câu; không nhạc chiến thắng. T104/T107 tuyệt đối tắt cue hài; T108–109 bước chân/hơi gió, chuyển suspense.

**`T093`** (`Narrator`) -> `voice/T093_narrator_sc06.wav` *(`Tò mò, quan sát, không nói trước mẹo, liền mạch`)*
```text
Một tên cướp vào thành dò hỏi.
```

**`T094`** (`Narrator`) -> `voice/T094_narrator_sc06.wav` *(`Nhấn nhẹ đối lập; không thêm giọng giễu ở những đoạn bi kịch.`)*
```text
[dryly] Hắn gặp người thợ giày Baba Mustapha, người có tay nghề tốt và kỹ năng giữ bí mật thì hơi khiêm tốn.
```

**`T095`** (`Narrator`) -> `voice/T095_narrator_sc06.wav` *(`Tò mò, quan sát, không nói trước mẹo, liền mạch`)*
```text
Được trả tiền, người thợ dẫn hắn lần lại đường đến nhà; hắn đánh một dấu phấn lên cửa.
```

**`T096`** (`Narrator`) -> `voice/T096_narrator_sc06.wav`
```text
Morgiana bước ra ngoài và trông thấy dấu phấn.
```

**`T097`** (`Narrator`) -> `voice/T097_narrator_sc06.wav`
```text
Cô không biết ai để lại, càng không biết để làm gì.
```

**`T098`** (`Narrator`) -> `voice/T098_narrator_sc06.wav` *(`Xưng như người kể đặt mình vào tình huống; câu hỏi đời thường`)*
```text
[curious] Nói thật, ai tự nhiên thấy cửa nhà mình có dấu lạ mà chẳng hơi rén?
```

**`T099`** (`Narrator`) -> `voice/T099_narrator_sc06.wav` *(`Cho hành động tự tạo câu hỏi, không giải thích trước reveal.`)*
```text
Morgiana cầm một viên phấn rồi bước sang những căn nhà bên cạnh.
```

**`T100`** (`Narrator`) -> `voice/T100_narrator_sc06.wav` *(`Tự tin lúc đầu; tăng nhịp qua T101–102`)*
```text
Khi dẫn thủ lĩnh tới, tên cướp chỉ tay về phía một cánh cửa.
```

**`T101`** (`Narrator`) -> `voice/T101_narrator_sc06.wav` *(`Do dự, nhìn sang cửa khác`)*
```text
Rồi nhìn sang cánh thứ hai.
```

**`T102`** (`Narrator`) -> `voice/T102_narrator_sc06.wav` *(`Ơ nhỏ, ngạc nhiên, narrator tái hiện tình huống`)*
```text
[surprised] Ơ, cánh bên kia cũng có.
```

**`T103`** (`Narrator`) -> `voice/T103_narrator_sc06.wav` *(`Punchline cả phố giống đồng phục; giữ nhịp khô`)*
```text
[mischievously] Cả dãy cửa đều có dấu giống nhau; Morgiana vừa cho cả khu phố mặc đồng phục.
```

**`T104`** (`Narrator`) -> `voice/T104_narrator_sc06.wav` *(`Tắt hài, mô tả kết cục gián tiếp`)*
```text
Tên do thám bị giết vì thất bại.
```

**`T105`** (`Narrator`) -> `voice/T105_narrator_sc06.wav` *(`Trở lại nguy hiểm; không hài ở cái chết, chốt mở cửa`)*
```text
Một tên khác thử đánh dấu bằng màu khác.
```

**`T106`** (`Narrator`) -> `voice/T106_narrator_sc06.wav` *(`Khen mưu trí, câu thứ hai ngắn tách nhẹ; T107 tắt toàn bộ chất đùa.`)*
```text
[mischievously] Morgiana nhìn thấy, lại cho cả phố đổi màu theo. Cổ điển, tôn trọng.
```

**`T107`** (`Narrator`) -> `voice/T107_narrator_sc06.wav` *(`Trở lại cảnh nghiêm, không châm chọc cái chết`)*
```text
Lần thứ hai cũng thất bại, kẻ do thám thứ hai mất mạng.
```

**`T108`** (`Narrator`) -> `voice/T108_narrator_sc06.wav` *(`Trở lại nguy hiểm; không hài ở cái chết, chốt mở cửa`)*
```text
Lần thứ ba, thủ lĩnh đích thân tìm đến rồi ghi nhớ ngôi nhà.
```

**`T109`** (`Narrator`) -> `voice/T109_narrator_sc06.wav` *(`Mỉa mai nhẹ rồi chốt suspense`)*
```text
[mischievously] Lần này, chính Ali Baba còn mở cửa mời hắn vào cơ.
```

### `SC-07` (`07:23–08:54` · `269` tiếng · ngoại suy scratch / chưa đo take mới) — Tiếng người trong chiếc chum · `T110–T134`
- **Diễn xuất:** Tiếng trong chum, thái độ narrator trước đơn hàng lạ và trùm cuối; kể kết cục không đặc tả, ghi nhận công lao Morgiana sau khi an toàn.
- **Âm thanh / nhịp cảnh:** T110–116: sân đêm yên, đèn tắt, tiếng chân và bình gốm nhẹ; T117 cùng âm sắc T005, T119–122 nén giọng, im sau Chưa. T123–124 kéo tiếng từ xa, T125 voice trần, không SFX chốt đơn. T127–132 tắt chất hài, T133 chân thành, T134 chuyển mối nguy.

**`T110`** (`Narrator`) -> `voice/T110_narrator_sc07.wav` *(`Trở lại hook nhưng mở rộng bối cảnh; nhỏ dần theo đèn tắt`)*
```text
Trở lại với vị khách và đoàn la ở đầu câu chuyện.
```

**`T111`** (`Narrator`) -> `voice/T111_narrator_sc07.wav`
```text
Ali Baba nhiệt tình đón vào, cho xếp hàng hóa ngoài sân.
```

**`T112`** (`Narrator`) -> `voice/T112_narrator_sc07.wav`
```text
Khách dùng bữa, rồi những người trong nhà lần lượt đi nghỉ.
```

**`T113`** (`Narrator`) -> `voice/T113_narrator_sc07.wav`
```text
Trong bếp, Morgiana vẫn còn việc phải làm.
```

**`T114`** (`Narrator`) -> `voice/T114_narrator_sc07.wav`
```text
Ngọn đèn tắt mà dầu trong nhà cũng đã cạn.
```

**`T115`** (`Narrator`) -> `voice/T115_narrator_sc07.wav` *(`Kể qua hành động của cô; nền sân yên.`)*
```text
Tay cầm bình, Morgiana đi dọc hàng chum trong bóng tối.
```

**`T116`** (`Narrator`) -> `voice/T116_narrator_sc07.wav`
```text
Từ chiếc chum gần nhất, tiếng thì thầm lại vang lên:
```

**`T117`** (`Narrator / Giọng trong chum`) -> `voice/T117_thoai_sc07.wav` *(`Đồng màu giọng T005; khoảng ngưng đặt ở timeline.`)*
```text
[measured] Đã đến lúc chưa?
```

**`T118`** (`Narrator`) -> `voice/T118_narrator_sc07.wav` *(`Bất ngờ nhưng kiểm soát, nối câu thành phản ứng`)*
```text
[surprised] Morgiana đứng sững.
```

**`T119`** (`Narrator`) -> `voice/T119_narrator_sc07.wav` *(`Tỉnh, nhịp gọn, nối stakes.`)*
```text
Cô hiểu kẻ trong chum đã nhận nhầm mình.
```

**`T120`** (`Narrator`) -> `voice/T120_narrator_sc07.wav` *(`Nêu stakes từ tình huống, không kéo dài; không tiết lộ đáp án.`)*
```text
Hắn đang chờ hiệu lệnh. Nếu trả lời sai, cô sẽ để lộ mình đã phát hiện ra bí mật.
```

**`T121`** (`Narrator`) -> `voice/T121_narrator_sc07.wav`
```text
Cô trả lời thật khẽ:
```

**`T122`** (`Narrator / Morgiana`) -> `voice/T122_thoai_sc07.wav` *(`Một chữ ngắn bình tĩnh, kìm sợ; không cười, không gằn.`)*
```text
[measured] Chưa.
```

**`T123`** (`Narrator`) -> `voice/T123_narrator_sc07.wav` *(`Nhịp thưa; cho khán giả tự đếm nguồn tiếng.`)*
```text
Cô đi tiếp. Từ chiếc chum bên cạnh lại có tiếng hỏi.
```

**`T124`** (`Narrator`) -> `voice/T124_narrator_sc07.wav` *(`Tăng căng một chút trước reveal.`)*
```text
Rồi tiếng hỏi vang lên từ những chiếc chum khác nữa.
```

**`T125`** (`Narrator`) -> `voice/T125_narrator_sc07.wav` *(`Đọc như chốt đơn đối soát, ghìm giọng, không thêm tiếng cười; giữ tính nguy hiểm.`)*
```text
[dryly] Một chum dầu, ba mươi bảy chum có người. Tỉ lệ hàng đúng mô tả: một trên ba mươi tám.
```

**`T126`** (`Narrator`) -> `voice/T126_narrator_sc07.wav` *(`Câu nhận xét ngắn trước đoạn nguy hiểm; tuyệt đối không thêm laugh track.`)*
```text
[dryly] Ali Baba vừa mời cả trùm cuối vào ngủ chung mái nhà.
```

**`T127`** (`Narrator`) -> `voice/T127_narrator_sc07.wav` *(`Nghiêm, tiết chế, không hài`)*
```text
Morgiana dùng dầu nóng chống lại những kẻ đang ẩn náu.
```

**`T128`** (`Narrator`) -> `voice/T128_narrator_sc07.wav` *(`Nói trung tính, không khoái trá`)*
```text
Cả ba mươi bảy tên cướp đều chết.
```

**`T129`** (`Narrator`) -> `voice/T129_narrator_sc07.wav` *(`Căng vừa, rõ việc thủ lĩnh trốn`)*
```text
Không còn ai đáp lại, thủ lĩnh biết kế hoạch đã thất bại và bỏ trốn.
```

**`T130`** (`Narrator`) -> `voice/T130_narrator_sc07.wav` *(`Nhẹ nhõm rồi khép bằng nguy cơ chưa hết`)*
```text
[thoughtful] Sáng hôm sau, Morgiana kể lại với Ali Baba những gì xảy ra trong lúc anh ngủ.
```

**`T131`** (`Narrator`) -> `voice/T131_narrator_sc07.wav`
```text
Anh cứ tưởng mình chỉ đón một thương nhân qua đường.
```

**`T132`** (`Narrator`) -> `voice/T132_narrator_sc07.wav` *(`Trang trọng, ghi nhận tự do, không pha meme`)*
```text
[warmly] Để đền đáp, Ali Baba trả tự do cho cô.
```

**`T133`** (`Narrator`) -> `voice/T133_narrator_sc07.wav` *(`Công nhận Morgiana chân thành, không dùng meme tại đoạn trả tự do.`)*
```text
[warmly] Tới đây mới thấy ai là người thực sự gánh cả gia đình này.
```

**`T134`** (`Narrator`) -> `voice/T134_narrator_sc07.wav` *(`Trở lại mối đe dọa, hạ giọng.`)*
```text
[sober] Tiếc là trùm cuối vẫn chưa chịu bỏ cuộc.
```

### `SC-08` (`08:54–11:02` · `391` tiếng · ngoại suy scratch / chưa đo take mới) — Vị khách không ăn muối · `T135–T164`
- **Diễn xuất:** Đời thường bếp núc và cà khịa đổi nghề → manh mối muối → căng → hậu truyện, lời bình chọn khách đặt sau reveal.
- **Âm thanh / nhịp cảnh:** T135–140 tiếng bàn ăn; T141–142 chỉ một lời bình bếp núc; T143 nhận diện vị khách, T144 joke ngắn rồi T145–147 hạ tông. T150–153 trống diegetic, tăng căng và ngừng khớp T153; im trước T154. T154–157 nghiêm, T158 bình luận sau reveal; T163–164 lắng để chuyển payoff.

**`T135`** (`Narrator`) -> `voice/T135_narrator_sc08.wav` *(`Ấm, tự nhiên như bạn làm ăn; lạ nhẹ ở không ăn muối`)*
```text
Trong thành xuất hiện một người buôn vải lấy tên Cogia Houssain.
```

**`T136`** (`Narrator`) -> `voice/T136_narrator_sc08.wav`
```text
Ông ta tỏ ra hào phóng, chẳng mấy chốc đã kết thân với con trai Ali Baba.
```

**`T137`** (`Narrator`) -> `voice/T137_narrator_sc08.wav`
```text
Một hôm, Ali Baba mời người bạn mới đến dùng bữa.
```

**`T138`** (`Narrator`) -> `voice/T138_narrator_sc08.wav`
```text
[curious] Vị khách chỉ có một yêu cầu hơi lạ: tuyệt đối không ăn món có muối.
```

**`T139`** (`Narrator`) -> `voice/T139_narrator_sc08.wav` *(`Duyên nhẹ của việc nấu lại; chuyển sang tò mò`)*
```text
Ali Baba nhiệt tình chiều khách.
```

**`T140`** (`Narrator`) -> `voice/T140_narrator_sc08.wav`
```text
Anh bảo Morgiana nấu lại vài món.
```

**`T141`** (`Narrator`) -> `voice/T141_narrator_sc08.wav` *(`Cho thấy tương phản hành động trước lời bình.`)*
```text
Morgiana phải quay lại bếp, trong khi hai cha con vẫn trò chuyện với khách.
```

**`T142`** (`Narrator`) -> `voice/T142_narrator_sc08.wav` *(`Đồng cảm vui với người nấu; không giễu nhân vật`)*
```text
[mischievously] Ai từng nấu cơm cho cả nhà chắc hiểu vì sao cô muốn ra xem mặt vị khách này.
```

**`T143`** (`Narrator`) -> `voice/T143_narrator_sc08.wav` *(`Sáng rõ nhận diện, callback cold open; không tiết lộ dao trước T147.`)*
```text
Vừa bưng món ăn lên, cô nhận ra người đã đến nhà với ba mươi tám chiếc chum.
```

**`T144`** (`Narrator`) -> `voice/T144_narrator_sc08.wav` *(`Nhận ra trước, châm nhẹ sau; chuyển ngay sang manh mối muối.`)*
```text
[mischievously] Hóa ra người buôn dầu giờ chuyển sang buôn vải. Cơ địa khó thất nghiệp thật.
```

**`T145`** (`Narrator`) -> `voice/T145_narrator_sc08.wav` *(`Nhận diện dần; hạ giọng ở chi tiết dao`)*
```text
[thoughtful] Trong thế giới của câu chuyện, cùng ăn muối với chủ nhà là dấu hiệu của sự ràng buộc giữa chủ và khách.
```

**`T146`** (`Narrator`) -> `voice/T146_narrator_sc08.wav` *(`Thấp giọng, giải nghĩa ý ngầm; nói tự nhiên, không biến manh mối thành punchline.`)*
```text
[thoughtful] Dịch cabin cho dễ hiểu: hắn muốn ngồi cùng bàn, chứ không muốn bị ràng buộc với chủ nhà.
```

**`T147`** (`Narrator`) -> `voice/T147_narrator_sc08.wav` *(`Tiết chế giọng khi nhận ra nguy hiểm.`)*
```text
[sober] Cô còn thấy một con dao giấu dưới áo hắn.
```

**`T148`** (`Narrator`) -> `voice/T148_narrator_sc08.wav` *(`Giữ nhịp bữa tối và trống; không báo trước đòn kết`)*
```text
Hai cha con Ali Baba vẫn vui vẻ tiếp khách, không biết người trước mặt mình là ai.
```

**`T149`** (`Narrator`) -> `voice/T149_narrator_sc08.wav`
```text
Trong bếp, Morgiana và một người phục dịch tên Abdalla chuẩn bị màn biểu diễn.
```

**`T150`** (`Narrator`) -> `voice/T150_narrator_sc08.wav`
```text
Tiếng nhạc nổi lên.
```

**`T151`** (`Narrator`) -> `voice/T151_narrator_sc08.wav`
```text
Morgiana cầm dao múa theo nhịp trống.
```

**`T152`** (`Narrator`) -> `voice/T152_narrator_sc08.wav` *(`Hồi hộp thật, trống giữ nhịp theo hình.`)*
```text
Vị khách vẫn ngồi đó, tưởng mình chỉ đang thưởng thức một màn mua vui.
```

**`T153`** (`Narrator`) -> `voice/T153_narrator_sc08.wav` *(`Nói chậm vừa, không tag pause; khoảng lặng tạo ở timeline.`)*
```text
[measured] Bất chợt, tiếng trống ngừng lại.
```

**`T154`** (`Narrator`) -> `voice/T154_narrator_sc08.wav` *(`Trầm, tiết chế, không joke`)*
```text
Tên thủ lĩnh ngã xuống.
```

**`T155`** (`Narrator`) -> `voice/T155_narrator_sc08.wav` *(`Trống dừng, ngắn, kinh ngạc; nối giải thích qua phản ứng`)*
```text
[surprised] Ali Baba hoảng hốt.
```

**`T156`** (`Narrator`) -> `voice/T156_narrator_sc08.wav`
```text
Anh tưởng Morgiana vừa giết một vị khách vô tội.
```

**`T157`** (`Narrator`) -> `voice/T157_narrator_sc08.wav`
```text
Chỉ khi cô cho thấy con dao giấu dưới áo hắn và nhắc lại đêm ở sân nhà, anh mới hiểu.
```

**`T158`** (`Narrator`) -> `voice/T158_narrator_sc08.wav` *(`Nhận xét sự thiếu cảnh giác của Ali Baba sau reveal, không chế giễu cái chết.`)*
```text
[dryly] Ali Baba quả có duyên với kho vàng. Riêng việc duyệt khách, theo tôi, nên giao cho Morgiana.
```

**`T159`** (`Narrator`) -> `voice/T159_narrator_sc08.wav` *(`Xác nhận vai trò Morgiana ấm và thật; không tung hô bạo lực`)*
```text
Hai lần đều là Morgiana nhìn ra vấn đề trước mọi người.
```

**`T160`** (`Narrator`) -> `voice/T160_narrator_sc08.wav` *(`Lắng; phản chiếu hai lần mở cửa, hậu truyện rõ ràng`)*
```text
Theo bản truyện xưa, con trai Ali Baba đồng ý lấy Morgiana.
```

**`T161`** (`Narrator`) -> `voice/T161_narrator_sc08.wav`
```text
Một năm sau, Ali Baba mới dám trở lại hang.
```

**`T162`** (`Narrator`) -> `voice/T162_narrator_sc08.wav`
```text
Kho báu vẫn còn, và bí mật được truyền cho con cháu.
```

**`T163`** (`Narrator`) -> `voice/T163_narrator_sc08.wav` *(`Payoff ý nghĩa từ hành động, không chuyển bài giảng.`)*
```text
[thoughtful] Vàng còn nguyên. Nhưng thứ giúp cả gia đình ấy bình yên lại chẳng nằm trong hang.
```

**`T164`** (`Narrator`) -> `voice/T164_narrator_sc08.wav` *(`Dẫn nhẹ sang Morgiana.`)*
```text
[curious] Nhìn lại từ đầu, có một người mà tôi nghĩ chúng ta đã suýt bỏ quên.
```

### `SC-09` (`11:02–11:55` · `158` tiếng · ngoại suy scratch / chưa đo take mới) — Người đứng ngoài tên truyện · `T165–T173`
- **Diễn xuất:** Payoff Morgiana; gợi lại chi tiết đã kể, ghi công văn học ngắn, trở về nhân vật.
- **Âm thanh / nhịp cảnh:** T165–167: hình callback đồng vàng, dấu phấn, chum; giọng ấm, chừa 0,3–0,5 s sau bài tập nhóm. T168–169: thông tin ghi công ngắn, không đổi tông thành tài liệu; có thể hiện chữ tên người kể. T170–172 trở lại hình Morgiana, T172 deadpan nhẹ. T173 hỏi tự nhiên; màn nguồn/ghi công không đọc tràn tiếng, chừa khoảng cuối.

**`T165`** (`Narrator`) -> `voice/T165_narrator_sc09.wav` *(`Hỏi chân thành; để hình câu chuyện trả lời.`)*
```text
[curious] Các bạn thử tính xem, ai đã cứu cả gia đình này?
```

**`T166`** (`Narrator`) -> `voice/T166_narrator_sc09.wav` *(`Đối chiếu qua hình đồng vàng, dấu phấn, chum và bàn ăn.`)*
```text
Ali Baba có mật khẩu của kho vàng. Morgiana thì nhìn ra những thứ anh bỏ sót.
```

**`T167`** (`Narrator`) -> `voice/T167_narrator_sc09.wav` *(`Deadpan, chừa nửa nhịp sau punchline.`)*
```text
[dryly] Nếu đây là bài tập nhóm, Morgiana làm gần hết bài còn Ali Baba được đứng tên đầu tiên.
```

**`T168`** (`Narrator`) -> `voice/T168_narrator_sc09.wav` *(`Thông tin ngắn, không dừng kể để giảng.`)*
```text
[surprised] Điều thú vị là ngay trong một ghi chép sớm về truyện, tài trí Morgiana đã nằm trong nhan đề.
```

**`T169`** (`Narrator`) -> `voice/T169_narrator_sc09.wav` *(`Nhắc người kể và người ghi lại; phát âm rõ tên.`)*
```text
Hanna Diyab kể câu chuyện ấy cho Antoine Galland ở Paris năm một nghìn bảy trăm lẻ chín.
```

**`T170`** (`Narrator`) -> `voice/T170_narrator_sc09.wav` *(`Nối về truyện, ấm áp.`)*
```text
[warmly] Họ xứng đáng được ghi công. Nhưng chi tiết khiến tôi nhớ nhất vẫn là cô gái ấy.
```

**`T171`** (`Narrator`) -> `voice/T171_narrator_sc09.wav` *(`Callback cảnh đầu; nhìn lại Morgiana, không dựng lại cảnh dài.`)*
```text
Chỉ vì đi lấy dầu vào một đêm, cô phát hiện bí mật mà cả nhà không ai hay biết.
```

**`T172`** (`Narrator`) -> `voice/T172_narrator_sc09.wav` *(`Giả định vui từ truyện, không thêm sự kiện; tắt hài sau câu.`)*
```text
[dryly] Nếu hôm ấy người ra lấy dầu là Ali Baba, tôi không chắc anh còn dịp mở kho vàng lần nữa.
```

**`T173`** (`Narrator`) -> `voice/T173_narrator_sc09.wav` *(`Hỏi nhẹ, kết; màn ghi công riêng, không CTA dài.`)*
```text
[curious] Nếu được đặt lại tên truyện, bạn sẽ chọn Ali Baba hay Morgiana?
```


















---

## 5. Voice Quality Gate & Nhật ký Nghe Thực tế (AA-23)
| Hạng mục | Kết quả / trạng thái | Minh chứng |
| :--- | :--- | :--- |
| Đồng bộ 05 ↔ 05b | Đã chạy `check_voice_sync.py` (`OK · [SINGLE_STREAM] §3b=0, §4=173, §4b=0, tagged=67 (38.7%), script_diff_count=0`) và `strip_voice_tags.py --markdown --check` (`0` tag cấm/ngoài allowlist). `T174–T182` ngừng dùng. | `check_voice_sync.py` + `strip_voice_tags.py` exit `0` |
| Thời lượng | 2133 tiếng; 194,0 tiếng/phút (mốc scratch Rev 2.3) → 659.7s raw + khoảng 55s = 11:55. Không kéo dài để đạt số phút. | Ngoại suy chưa đo mới. |
| Scratch lịch sử | Rev 2.3 báo cáo 127/182 WAV, 463,28s / 1.498 tiếng; Trọng Nhân và Tung Anh chưa khóa. Rev 2.5 thay lời/tags; không coi take cũ là bản hiện hành. | Đã xác nhận `127` WAV Rev 2.3 trên đĩa (`long/vi/voice/`); `25` trong đó thuộc danh sách `30` ID đổi ở Rev 2.6 cần re-render cùng các ID thiếu sau khi Owner chốt giọng. |
| Voice Quality | Chưa PASS. Nghe scratch từng cụm, kiểm joke, tag đọc thành chữ, khoảng lặng, cảnh hồi hộp và kết. | Owner duyệt giọng và audio thật. |

### 5a. Re-render
- 30 ID đổi payload so với Rev 2.5: T007, T009, T010, T011, T033, T034, T037, T040, T041, T050, T078, T079, T099, T115, T120, T123, T124, T141, T143, T152, T163, T164, T166, T167, T168, T169, T170, T171, T172, T173. T174..T182 nghỉ dùng; không ghi đè/tái sử dụng nhầm.
- Theo coverage Rev 2.3 từng báo cáo, 25 trong các ID trên từng có take: T007, T009, T010, T011, T037, T040, T041, T050, T078, T079, T115, T120, T123, T124, T141, T143, T152, T166, T167, T168, T169, T170, T171, T172, T173. Re-render các take sửa, đồng thời xử lý cả danh sách thay đổi từ Rev 2.3 → 2.5 và các ID chưa gen; chỉ reuse WAV nếu đúng payload (gồm tag) và cùng cấu hình/context. 
- Giữ Voice ID, engine, stability, similarity hiện hành; không tự gen voice hay chi credit. Trailer khớp giọng Long khi Owner chốt. Timecode ngoại suy, đo lại trước khóa storyboard.
