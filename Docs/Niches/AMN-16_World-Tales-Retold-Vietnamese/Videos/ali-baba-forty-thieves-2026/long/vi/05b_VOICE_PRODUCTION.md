# 05b — Hồ sơ Sản xuất Giọng đọc (Voice Production Dossier — Bản dài 16:9 · Rev 2.3 Single-Stream)

- **Video:** Ali Baba và bốn mươi tên cướp (`ali-baba-forty-thieves-2026`)
- **Định dạng:** Bản dài 16:9 (`Profile B: Long 16:9`)
- **Ngôn ngữ:** Tiếng Việt
- **Ngách:** AMN-16_World-Tales-Retold-Vietnamese
- **Ngày lập:** 2026-12-16
- **Trạng thái:** 🟡 Draft — Single-Stream Audio Tag Pass (giữ nguyên lời Rev 2.2 `2026-12-16`; chờ owner nghe Scratch A/B để chốt Voice ID & `K1`/`K2`)
- **Phiên bản kịch bản đối chiếu:** [05_SCRIPT.md](05_SCRIPT.md) (`v2.2 Rev 2.2`, đồng bộ `1:1` mọi `T-ID` `T001..T182`)

---

## 1. Phương án & Cấu hình Giọng đọc (Voice Settings & Delivery)

### Phương án Giọng đọc (Cần owner chốt trước khi thu hàng loạt):
- [ ] **Phương án `K1` (1 giọng kể trọn — đề xuất thử trước cho Rev 2.2):** Toàn bộ kịch bản chỉ có `6` câu thoại ngắn nằm gọn trong lời kể (`"— Đã đến lúc chưa?"` ở Cảnh 1 & 7, `"— Vừng ơi, mở ra!"`, `"— Vừng ơi, đóng lại!"`, `"— Lúa mạch ơi, mở ra!"`, `"— Chưa."`); dùng một giọng kể người lớn thống nhất để giữ mạch kể liền và cá tính; không mặc định nhiều giọng hoặc minh họa kiểu thiếu nhi.
- [ ] **Phương án `K2` (tách riêng 6 câu thoại ngắn):** Giọng `Narrator` cho phần dẫn + biến tấu nhẹ cho `Morgiana` (`Cảnh 7`), `Chief` (`Cảnh 3`), `Cassim` (`Cảnh 5`) và giọng ẩn trong chum (`Cảnh 1 & 7`).
- [ ] Giọng đọc người thật / Owner tự thu hoặc giọng nhân bản cục bộ (`D-225`: `giongHaiNgoai`).

### Thông số Kỹ thuật (Theo Rev 2.3 & `Production-Standard v1.2`):
| Thông số | Giá trị cấu hình | Tác dụng cảm xúc & Giới hạn |
| :--- | :--- | :--- |
| **Định danh giọng (Voice Name / ID)** | Đang thử Scratch A/B (chưa khóa): `Trọng Nhân - Warm & Deep Storyteller` (`suTVCcP9E3x5q1uX2iMu`, chính) & `Tung Anh - Narration & Entertainment` (`cKxI7IOUsPeiDfNgV1cE`, đối chứng `SC-03`) | Giọng trưởng thành, hóm hỉnh có chừng mực, sắc thái narrator khác câu thoại; không đọc đều. |
| **Model & Ngôn ngữ** | `eleven_v4` (`language_code="vi"`), Request Stitching (`previous_text`/`next_text` trong cảnh), `mp3_44100_192` → WAV `44.1 kHz` mono 16-bit | 1 luồng duy nhất trong `§4` kèm Audio Tags trực tiếp; rút `CLEAN` tự động bằng `strip_voice_tags.py --markdown` cho phụ đề/fallback. |
| **Tốc độ đọc (Speed / WPM)** | Giả định ban đầu: `140–150` tiếng/phút. **Đo thật Scratch Rev 2.3 (`127` câu):** Trọng Nhân `194,0` tiếng/phút (`463,28s` / `1.498` tiếng) → ngoại suy full `182` câu ≈ `11,16` phút raw VO; Tung Anh `SC-03`: `205,1` tiếng/phút | Khóa nhịp theo bản nghe thật; không ép tốc độ hay kéo dài vô cớ. |
| **Thông số giọng** | `stability=0.42`, `similarity_boost=0.78` (`eleven_v4` không dùng `style`/`speed`) | Hạ stability từ `0.55` xuống `0.42` để tăng độ biến hóa mà không lố. |
| **Tập Audio Tags đã duyệt (`15` thẻ)** | `[chuckles]`, `[confident]`, `[confused]`, `[conversational]`, `[curious]`, `[dryly]`, `[excited]`, `[measured]`, `[mischievously]`, `[sad]`, `[sarcastic]`, `[sober]`, `[surprised]`, `[thoughtful]`, `[warmly]` | **0** thẻ thuộc `BANNED_TAGS` (`[whispers]`→`[measured]`/`[sober]`, `[serious]`→`[sober]`/`[measured]`, `[sighs]`→`[dryly]`, `[annoyed]`→`[conversational]`); `65/182` câu gắn tag; đã sàng Scribe STT `0` tag đọc thành chữ. |
| **Phụ đề & Nhạc nền** | Phụ đề chữ trơn dễ đọc (cấm hộp nền đen mờ gây sọc dọc); không phủ nhạc liên tục, chừa khoảng trống cho manh mối và `Cảnh 8` (điệu múa trống) | `K1` dùng 1 kiểu phụ đề trơn nhất quán; `K2` đổi màu nhẹ ở 6 câu thoại ngắn. |

### 1b. Bản Mô tả Đạo diễn Giọng & Bối cảnh Âm thanh (`AI Voice & Audio Direction Brief`)
> Kể như một người bạn mê truyện đang giải thích và bình luận, có ý kiến riêng: chêm một câu cà khịa nhẹ khi Cassim tham, một liên tưởng khi kho có mật khẩu, một câu đồng cảm với việc bếp núc. Lời bình nói gần người nghe, như chợt nảy ý chứ không “biểu diễn câu đùa”: deadpan nhẹ ở punchline, một nhịp thở, rồi trở về câu chuyện. Từ meme đọc tự nhiên như tiếng Việt đời thường; không gằn giọng, không nhấn mọi từ hot. Giữ giọng ấm khi giới thiệu Morgiana, dừng hài hoàn toàn trước khi Cassim chết (`T078`), khi kể tang lễ/giải phóng nô lệ (`[NO-HUMOR ZONE]`). Đoạn nguồn cuối bài đọc rõ ràng, chân thành, không đọc như giảng bài.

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
| Antoine Galland / Galland | `Antoine Galland` / `Galland` | `ăng-toan ga-lăng` (`/ɑ̃.twan ɡa.lɑ̃/`) | `SC-09` (`T169, T171, T179, T181`). |
| Hanna Diyab / Diyab | `Hanna Diyab` / `Diyab` | `han-na đi-áp` (`/ˈhænə diˈjɑːb/`) | `SC-09` (`T169, T177, T181`). |
| Aleppo / Paris | `Aleppo` / `Paris` | `a-lép-pô` / `pa-ri` | `SC-09` (`T169`). |
| Bodleian | `Bodleian` | `bốt-li-ân` (`/ˈbɒdliən/` hoặc `/bɒdˈliːən/`) | `SC-09` (`T173`): thuật ngữ thư viện dễ đọc sai nhất bài — kiểm kỹ. |
| Muhsin Mahdi | `Muhsin Mahdi` | `mút-xin ma-đi` | `SC-09` (`T174`). |
| Năm 1709 / 1717 / 1910 | `một nghìn bảy trăm lẻ chín` / `một nghìn bảy trăm mười bảy` / `một nghìn chín trăm mười` | Đọc trọn bằng chữ | `SC-09` (`T169, T171, T173, T175`). |
| Oxford | `Oxford` | Đọc gần đúng theo tiếng Anh, thử trên giọng đã chọn | `SC-09` (`T173`), cùng đoạn với Bodleian. |
| flex / team / skin / plot twist / vote | `flex` / `team` / `skin` / `plot twist` / `vote` | Đọc như giao tiếp Việt quen dùng; không đánh vần | `T094, T133, T144, T168, T182`; nếu khó nghe, đề xuất sửa cả `05` và `05b` đồng thời. |

---

## 3. Quy ước Ngắt nghỉ & Chỉ đạo Diễn xuất theo Cụm Beat

- **Quy tắc 1 luồng (`D-212` + `D-237`):** `§4` giữ 182 câu kèm Audio Tags trực tiếp để review; không dùng `<break>`, `[pause]`, `BANNED_TAGS` hoặc mã nguồn `[E-nn]` trong ```` ```text ````. Tham chiếu chi tiết tại [`rules/03_STYLE_GUIDE.md`](../../../../rules/03_STYLE_GUIDE.md).
- **Khoảng lặng tách ngoài file âm thanh (`video-retime` / `timeline.json`):**
  - `SC-01`: Chừa `~1,0–1,5 s` ngay sau `"— Đã đến lúc chưa?"` (`T005`) và một nhịp sau `T006`.
  - `SC-03`: Chừa khoảng lặng ngắn lúc cửa đá đóng/mở; `T038–T040` đọc liền như trò chuyện, `T043` deadpan.
  - `SC-05`: `T068–T075` là running joke; dồn im lặng sau mật khẩu sai (`T069 -> T070`); ngắt hẳn hài từ `T078`.
  - `SC-07`: Tái sử dụng bố cục mở đầu với khoảng dừng ngắn sau `"— Đã đến lúc chưa?"` (`T117`) và `"— Chưa."` (`T122`).
  - `SC-08`: Dừng nhạc đột ngột ở `T153`, giữ khoảng lặng trước `"Tên thủ lĩnh ngã xuống."` (`T154`).
  - `SC-09`: Chừa `~1,0–1,5 s` trước câu hỏi kết `T182` và cửa sổ cuối cho màn nguồn/ghi công (`Production-Standard §8`).

### 3a. Chỉ đạo Diễn xuất Từng Cụm Beat (5 Yếu tố)

| Cảnh | Dải `T-ID` | Ý đồ diễn xuất | Trạng thái cảm xúc | Thái độ người kể | Ngữ điệu, nhịp & ngắt nghỉ | Chuyển tông / `[NO-HUMOR ZONE]` |
| :---: | :---: | :--- | :--- | :--- | :--- | :--- |
| `SC-01` | `T001–T012` | Gài hook bí ẩn chum dầu rồi nháy mắt mở lời hứa truyện + nguồn gốc | Hồi hộp → hóm hỉnh → mời gọi | Bạn kể tinh ý, biết bật aside | `T001–004` nhanh vừa; `T005` thì thầm gần; `T007` deadpan nhẹ | `T012` chuyển sang giọng kể cổ ấm rõ |
| `SC-02` | `T013–T022` | Đối lập hai anh em qua chi tiết thường ngày cho người đi làm đồng cảm | Bình thản → cà khịa nhẹ → tò mò | Mỉa mai duyên ở vận may thiên vị | `T018–019` đối cặp gọn; `T021` gần gũi không la; `T022` kéo sang `SC-03` | — |
| `SC-03` | `T023–T045` | Tạo không khí nấp cây kỳ ảo, tung running joke bảo mật/tăng ca | Căng nấp → kinh ngạc → hóm hỉnh | Bình luận viên trải nghiệm hang đá | `T023–028` thấp giọng; `T029/035` uy; `T038–040` liền ý; `T043` punchline hạ cuối | `T044–045` hạ cười gài manh mối đồng tiền |
| `SC-04` | `T046–T064` | Đời thường vợ chồng đếm/đong → bẫy đồng vàng → đối đầu & setup hạt vừng | Duyên nhẹ → kín đáo → căng thẳng | Deadpan chuyện kế toán/hóng chuyện | Dừng nhẹ trước reveal `T056`; `T061–062` nối callback bảo mật; `T064` gọn | `T059` căng thật, không biếm họa Cassim |
| `SC-05` | `T065–T092` | Đẩy running joke quên mật khẩu lên đỉnh rồi cắt đột ngột sang bi kịch | Tự tin → bối rối → trầm nghiêm | Đùa khô tình huống rồi nghiêm hẳn | `T068–075` leo thang ngũ cốc; `T077` hạ hẳn giọng | **Từ `T078` `[NO-HUMOR ZONE]`:** cái chết & tang lễ Cassim, thân phận nô lệ Morgiana |
| `SC-06` | `T093–T109` | Đấu trí vui qua mẹo biến dấu phấn thành đồng phục cả phố | Tò mò → dí dỏm → nguy hiểm | Kể trinh thám có duyên, giữ nhịp căng | `T100–103` tăng nhịp rồi chốt punchline khô | `T104`, `T107` tắt hài hoàn toàn khi do thám bị giết |
| `SC-07` | `T110–T134` | Lặp lại hook `T005` từ góc nhìn Morgiana, bật reveal 37 chum & triệt hạ gọn | Lén lút → bất ngờ → nghiêm trọng → ấm | Tỉnh táo kiểm soát tình hình | `T117` đồng âm `T005`; `T122` khẽ lạnh; `T125–126` aside gọn | `T127–132` `[NO-HUMOR ZONE]` dầu nóng, cái chết & trả tự do; `T133` nhận xét sau khi an toàn |
| `SC-08` | `T135–T164` | Bữa tối đời thường đổi thực đơn → nhận diện thủ lĩnh qua kiêng muối & dao | Thân thiện → châm nhẹ → căng tột độ → lắng | Đồng cảm người nấu, thẳng thắn nhận định | `T141–144` đời thường; `T147` hạ giọng; `T153` dừng đột ngột | `T154–157` `[NO-HUMOR ZONE]` trống ngừng/đổ máu; `T158` bình luận sau khi đã hiểu rõ |
| `SC-09` | `T165–T182` | Trả lời công trạng Morgiana, lật hồ sơ nguồn Galland–Diyab, CTA thân mật | Trò chuyện → hào hứng → điềm tĩnh | Khách quan giữa chứng cứ và giả thuyết | `T167` deadpan; `T168` nhấn plot twist nhan đề; `T169–174` rõ tên/năm | `T175–180` giữ ranh giới bằng chứng; `T181–182` chân thành, mời vote |

---

## 4. Kịch bản Giọng đọc theo Cảnh (`D-212` · Single Source + Audio Tags)

*(1 luồng duy nhất dạng section & subsection để review trực tiếp cùng Audio Tags; rút bản `CLEAN` tự động qua `strip_voice_tags.py --markdown` khi làm phụ đề hoặc fallback model không hỗ trợ tag. Chỉ giữ ghi chú `*(...)*` ở câu có lưu ý diễn xuất riêng ngoài `§3a`.)*

### `SC-01` (`00:00–01:01` · `132` tiếng · dự kiến / chờ scratch VO) — Vị khách đến vào buổi tối · `T001–T012`
- **Diễn xuất:** Bí ẩn, T007 bật nhẹ phản ứng meme của người kể rồi tiếp tục mạch; không đọc thành quảng cáo.
- **Âm thanh / nhịp cảnh:** Gieo bí ẩn qua bước chân và tiếng trong chum; T007 nói như phản ứng thật với cảnh, hơi deadpan, rồi nối T008. Không làm sound effect át lời.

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

**`T005`** (`Narrator / Giọng trong chum`) -> `voice/T005_thoai_sc01.wav` *(`Thì thầm gần và gấp; nối âm sắc với T117`)*
```text
[measured] Đã đến lúc chưa?
```

**`T006`** (`Narrator`) -> `voice/T006_narrator_sc01.wav` *(`Ngạc nhiên bị nén; không ngắt thứ tự phản ứng`)*
```text
Cô đứng sững.
```

**`T007`** (`Narrator`) -> `voice/T007_narrator_sc01.wav` *(`Narrator aside — hơi ngạc nhiên, nói như chợt bình luận; nhẹ, không gào`)*
```text
[mischievously] Chum dầu mà biết nói thì chuyến này hơi sai sai rồi.
```

**`T008`** (`Narrator`) -> `voice/T008_narrator_sc01.wav` *(`Ngạc nhiên bị nén; không ngắt thứ tự phản ứng`)*
```text
Ali Baba không biết mình vừa đón ai vào nhà.
```

**`T009`** (`Narrator`) -> `voice/T009_narrator_sc01.wav` *(`Hào hứng thân mật, nhấn câu thần chú quen thuộc`)*
```text
[excited] Vâng, đây chính là truyện có câu thần chú huyền thoại: Vừng ơi, mở ra!
```

**`T010`** (`Narrator`) -> `voice/T010_narrator_sc01.wav` *(`Giọng mời gọi, hơi nháy mắt bằng ngữ điệu`)*
```text
[mischievously] Nhưng tin tôi đi, kho vàng chưa phải thứ rắc rối nhất trong truyện này.
```

**`T011`** (`Narrator`) -> `voice/T011_narrator_sc01.wav` *(`Trò chuyện, hứa lớp khám phá chứ không dạy lịch sử`)*
```text
Đến cuối, ta còn lật lại hồ sơ xem ai đã kể câu chuyện ấy.
```

**`T012`** (`Narrator`) -> `voice/T012_narrator_sc01.wav` *(`Ấm và rõ lời hứa; chuyển sang giọng kể cổ`)*
```text
Hãy trở về một thành phố ở Ba Tư, nơi có hai anh em.
```

### `SC-02` (`01:01–02:02` · `139` tiếng · dự kiến / chờ scratch VO) — Hai anh em, hai số phận · `T013–T022`
- **Diễn xuất:** Tương phản hai anh em bằng sự trớ trêu thường ngày; gần gũi người đi làm.
- **Âm thanh / nhịp cảnh:** Nhịp đời thường; T014, T018–019 và T021 có nụ cười trong giọng. Nhạc/sound vẫn thuộc thế giới truyện, vó ngựa kéo cảnh 3.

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

**`T021`** (`Narrator`) -> `voice/T021_narrator_sc02.wav` *(`Giọng cà khịa gần gũi với người đi làm; không la`)*
```text
[mischievously] Thế mà hôm nay Ali Baba sắp có màn đổi đời khiến hội đi làm thuê nghe xong chỉ biết ao ước.
```

**`T022`** (`Narrator`) -> `voice/T022_narrator_sc02.wav` *(`Nâng nhẹ sức tò mò; câu sau kéo sang Cảnh 3`)*
```text
Hôm ấy, khi đang gom củi, anh nghe tiếng vó ngựa dồn dập.
```

### `SC-03` (`02:02–03:58` · `264` tiếng · dự kiến / chờ scratch VO) — Thứ đáng giá hơn cả vàng · `T023–T045`
- **Diễn xuất:** Kỳ ảo kết hợp running joke bảo mật, khóa/mật khẩu; giữ chất vật lý cửa đá và kỳ thú kho báu.
- **Âm thanh / nhịp cảnh:** Cửa đá và khoảng lặng; T038–T040 chuyển từ hồi hộp sang bình luận bảo mật. T043 nói đùa như chuyện công sở, trở lại lời kể T044–045.

**`T023`** (`Narrator`) -> `voice/T023_narrator_sc03.wav` *(`Thấp giọng, quan sát từ tán cây; tăng sự chờ đợi`)*
```text
Sợ bị phát hiện, Ali Baba trèo lên một cây lớn, nấp sau tán lá.
```

**`T024`** (`Narrator`) -> `voice/T024_narrator_sc03.wav`
```text
Đoàn kỵ sĩ dừng lại gần đó.
```

**`T025`** (`Narrator`) -> `voice/T025_narrator_sc03.wav` *(`Đếm thật, rồi aside hóm hỉnh; nhỏ giọng vì đang nấp`)*
```text
[mischievously] Anh đếm được bốn mươi người, một quân số đủ để anh quyết định không thắc mắc thành tiếng.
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

**`T033`** (`Narrator`) -> `voice/T033_narrator_sc03.wav`
```text
Ali Baba nín thở chờ đến khi họ trở ra.
```

**`T034`** (`Narrator`) -> `voice/T034_narrator_sc03.wav`
```text
Tên thủ lĩnh nói:
```

**`T035`** (`Narrator / Thủ lĩnh`) -> `voice/T035_thoai_sc03.wav` *(`Cùng âm sắc giọng thủ lĩnh với T029; chắc, gọn`)*
```text
[confident] Vừng ơi, đóng lại!
```

**`T036`** (`Narrator`) -> `voice/T036_narrator_sc03.wav` *(`Từ dè chừng sang tò mò; T039–040 nối ý, không gào`)*
```text
Tiếng vó ngựa xa dần.
```

**`T037`** (`Narrator`) -> `voice/T037_narrator_sc03.wav`
```text
Ali Baba trèo xuống.
```

**`T038`** (`Narrator`) -> `voice/T038_narrator_sc03.wav` *(`Tò mò thực sự, chuyển sang câu hỏi bảo mật rất đời thường`)*
```text
[curious] Mật khẩu thì nghe được rồi, nhưng cái hang có xác thực hai lớp không nhỉ?
```

**`T039`** (`Narrator`) -> `voice/T039_narrator_sc03.wav` *(`Từ dè chừng sang tò mò; T039–040 nối ý, không gào`)*
```text
Anh thử lặp lại câu thần chú.
```

**`T040`** (`Narrator`) -> `voice/T040_narrator_sc03.wav` *(`Deadpan nhận xét hệ thống bảo mật sau khi cửa mở; quay lại kỳ ảo`)*
```text
[sarcastic] Cửa mở thật; tôi chấm năm sao trải nghiệm người dùng, một sao bảo mật.
```

**`T041`** (`Narrator`) -> `voice/T041_narrator_sc03.wav` *(`Thích thú trước kho báu; nụ cười nhẹ ở chi tiết lưng lừa`)*
```text
[excited] Ánh sáng lọt qua một lỗ thông bên trên, soi những đống vàng bạc, những cuộn vải quý, những túi tiền mà băng cướp tích cóp qua nhiều năm.
```

**`T042`** (`Narrator`) -> `voice/T042_narrator_sc03.wav`
```text
Anh lấy vừa sức ba con lừa, phủ củi lên vàng rồi đóng cửa hang.
```

**`T043`** (`Narrator`) -> `voice/T043_narrator_sc03.wav` *(`Punchline người đi làm và ba con lừa tăng ca; hạ giọng ở cuối`)*
```text
Sáng đi đốn củi, chiều đã có tiền nghỉ hưu sớm; riêng ba con lừa thì hôm ấy tăng ca. [chuckles]
```

**`T044`** (`Narrator`) -> `voice/T044_narrator_sc03.wav` *(`Hạ cười, gài mật khẩu quý hơn vàng`)*
```text
[thoughtful] Thứ hời nhất không phải mấy túi vàng, mà là mật khẩu của cả kho.
```

**`T045`** (`Narrator`) -> `voice/T045_narrator_sc03.wav` *(`Mỉa mai kín, gài đồng tiền sang cảnh sau`)*
```text
Anh chỉ không ngờ một đồng tiền duy nhất sắp làm lộ cả hai.
```

### `SC-04` (`03:58–05:35` · `219` tiếng · dự kiến / chờ scratch VO) — Món đồ mượn của người chị dâu · `T046–T064`
- **Diễn xuất:** Deadpan ở chuyện kế toán, hóng chuyện và một đồng tiền; khâu vận chuyển gài mật khẩu.
- **Âm thanh / nhịp cảnh:** Đồng tiền chạm nhau, dụng cụ đong; T048, T050, T052 nói vui; im nhẹ trước reveal T056 rồi chốt T057 deadpan. T061–064 gài joke mật khẩu.

**`T046`** (`Narrator`) -> `voice/T046_narrator_sc04.wav` *(`Đời thường, duyên nhẹ; nhấn đối lập đếm/đong`)*
```text
Ali Baba đóng cửa, trút vàng xuống trước mặt vợ.
```

**`T047`** (`Narrator`) -> `voice/T047_narrator_sc04.wav`
```text
Hai người bắt đầu đếm.
```

**`T048`** (`Narrator`) -> `voice/T048_narrator_sc04.wav` *(`Aside kế toán, mỉa mai nhẹ; nối ý câu đếm vàng`)*
```text
[mischievously] Cứ đếm thủ công kiểu này chắc phải mở hẳn một phòng kế toán.
```

**`T049`** (`Narrator`) -> `voice/T049_narrator_sc04.wav` *(`Đời thường, duyên nhẹ; nhấn đối lập đếm/đong`)*
```text
Anh muốn chôn tiền cho kín.
```

**`T050`** (`Narrator`) -> `voice/T050_narrator_sc04.wav` *(`Giọng bình vui về số dư, không làm giọng bà vợ lố`)*
```text
[mischievously] Còn vợ anh muốn biết số dư tài khoản nhà mình lên tới đâu rồi.
```

**`T051`** (`Narrator`) -> `voice/T051_narrator_sc04.wav` *(`Đời thường, duyên nhẹ; nhấn đối lập đếm/đong`)*
```text
Bà sang nhà Cassim mượn một cái đấu, thứ dùng để đong thóc gạo.
```

**`T052`** (`Narrator`) -> `voice/T052_narrator_sc04.wav` *(`Hóm hỉnh như thấy bạn mình hóng chuyện, chỉ nhấn nhẹ`)*
```text
[mischievously] Nghe vậy, chị dâu bật ngay chế độ hóng chuyện.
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

**`T057`** (`Narrator`) -> `voice/T057_narrator_sc04.wav` *(`Deadpan bí mật bay màu; nhấn một đồng, không thêm tiếng cười`)*
```text
[sarcastic] Giấu vàng kín như bưng, cuối cùng bí mật lại bay màu vì đúng một đồng.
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

**`T063`** (`Narrator`) -> `voice/T063_narrator_sc04.wav` *(`Nhịp như tổng kết một kế hoạch rất chuyên nghiệp`)*
```text
Khâu vận chuyển đã xong.
```

**`T064`** (`Narrator`) -> `voice/T064_narrator_sc04.wav` *(`Hạt vừng là setup; nói gọn, không ngắt quá lâu`)*
```text
[mischievously] Chỉ cần nhớ một thứ bé tí: tên hạt vừng.
```

### `SC-05` (`05:35–07:46` · `296` tiếng · dự kiến / chờ scratch VO) — Một từ biến mất · `T065–T092`
- **Diễn xuất:** Mật khẩu sai gây hài vì tình thế; không có nút lấy lại, sau đó ngừng đùa, chuyển mất mát; Morgiana xuất hiện đúng mức trang trọng.
- **Âm thanh / nhịp cảnh:** Đọc T068 bình thản; T069–075 leo thang ngũ cốc và câu lấy lại mật khẩu. Sau T077 tắt hẳn giọng đùa, tiếng vó ngựa và khoảng lặng. Tang lễ trang trọng.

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

**`T074`** (`Narrator`) -> `voice/T074_narrator_sc05.wav` *(`Narrator aside — tiếc và hơi bật cười vì nghịch lý`)*
```text
[sarcastic] Một pha tự hủy chỉ vì không qua nổi bài kiểm tra một câu.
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

**`T078`** (`Narrator`) -> `voice/T078_narrator_sc05.wav` *(`Dừng hài hoàn toàn, nói nhỏ căng`)*
```text
[sober] Rồi có tiếng động phía sau vách đá.
```

**`T079`** (`Narrator`) -> `voice/T079_narrator_sc05.wav` *(`Căng, không bồi joke`)*
```text
Băng cướp đã trở về.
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

### `SC-06` (`07:46–09:13` · `198` tiếng · dự kiến / chờ scratch VO) — Một con phố toàn những dấu giống nhau · `T093–T109`
- **Diễn xuất:** Đấu trí vui qua cách cô biến dấu thành đồng phục cả phố; không joke tại sự trừng phạt.
- **Âm thanh / nhịp cảnh:** Nhịp phấn và bước chân; T098 phản ứng đời thường, T100–103 cho thấy trò đánh dấu phản tác dụng; không cười hoặc meme lúc tên do thám chết. T106 một nhịp vui ngắn.

**`T093`** (`Narrator`) -> `voice/T093_narrator_sc06.wav` *(`Tò mò, quan sát, không nói trước mẹo, liền mạch`)*
```text
Một tên cướp vào thành dò hỏi.
```

**`T094`** (`Narrator`) -> `voice/T094_narrator_sc06.wav` *(`Hóm hỉnh về tật khoe tay nghề, không nhắc cái chết kiểu hài`)*
```text
[mischievously] Hắn gặp người thợ giày Baba Mustapha, người đang khá hào hứng flex tay nghề khác thường của mình.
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

**`T099`** (`Narrator`) -> `voice/T099_narrator_sc06.wav` *(`Dí dỏm kín; nhịp chỉ cửa tăng dần; dừng ngay trước reveal cả phố`)*
```text
Morgiana lấy phấn, đi dọc khu phố.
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

**`T106`** (`Narrator`) -> `voice/T106_narrator_sc06.wav` *(`Mỉa mai kín ở chi tiết cả phố đổi màu`)*
```text
Morgiana nhìn thấy và cho cả phố đổi màu theo.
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

### `SC-07` (`09:13–11:01` · `242` tiếng · dự kiến / chờ scratch VO) — Tiếng người trong chiếc chum · `T110–T134`
- **Diễn xuất:** Tiếng trong chum, thái độ narrator trước đơn hàng lạ và trùm cuối; kể kết cục không đặc tả, nhận xét gánh team sau khi an toàn.
- **Âm thanh / nhịp cảnh:** Góc nhìn Morgiana và tiếng trong chum, đồng màu âm T005/T117; T125–126 lời bình ngắn, sau đó giữ nghiêm ở kết cục. T133–134 là câu nhận xét sau khi an toàn, chốt mối nguy.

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

**`T115`** (`Narrator`) -> `voice/T115_narrator_sc07.wav`
```text
Morgiana mang bình xuống sân lấy thêm dầu.
```

**`T116`** (`Narrator`) -> `voice/T116_narrator_sc07.wav`
```text
Từ chiếc chum gần nhất, tiếng thì thầm lại vang lên:
```

**`T117`** (`Narrator / Giọng trong chum`) -> `voice/T117_thoai_sc07.wav` *(`Thì thầm đúng âm sắc T005, tái hiện cùng tình huống`)*
```text
[measured] Đã đến lúc chưa?
```

**`T118`** (`Narrator`) -> `voice/T118_narrator_sc07.wav` *(`Bất ngờ nhưng kiểm soát, nối câu thành phản ứng`)*
```text
[surprised] Morgiana đứng sững.
```

**`T119`** (`Narrator`) -> `voice/T119_narrator_sc07.wav`
```text
Cô hiểu kẻ trong chum đã nhận nhầm mình.
```

**`T120`** (`Narrator`) -> `voice/T120_narrator_sc07.wav`
```text
Hắn đang chờ hiệu lệnh của đồng bọn.
```

**`T121`** (`Narrator`) -> `voice/T121_narrator_sc07.wav`
```text
Cô trả lời thật khẽ:
```

**`T122`** (`Narrator / Morgiana`) -> `voice/T122_thoai_sc07.wav` *(`Khẽ, giả vẻ bình tĩnh như người ra lệnh; ngắn`)*
```text
[measured] Chưa.
```

**`T123`** (`Narrator`) -> `voice/T123_narrator_sc07.wav` *(`Đi từ một giọng đến nhiều giọng; reveal 37 chum và thân phận khách`)*
```text
Từ chiếc chum kế bên lại một giọng nói.
```

**`T124`** (`Narrator`) -> `voice/T124_narrator_sc07.wav`
```text
Rồi những giọng khác.
```

**`T125`** (`Narrator`) -> `voice/T125_narrator_sc07.wav` *(`Reveal rõ số lượng, aside đơn hàng; không cười quá đà`)*
```text
[surprised] Một chum dầu, ba mươi bảy chum có người, đúng là đơn hàng chẳng ai muốn nhận.
```

**`T126`** (`Narrator`) -> `voice/T126_narrator_sc07.wav` *(`Trùm cuối — giọng ngạc nhiên pha lo; chuyển nghiêm ngay`)*
```text
[mischievously] Ali Baba vừa mời cả trùm cuối vào ngủ chung mái nhà.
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

**`T133`** (`Narrator`) -> `voice/T133_narrator_sc07.wav` *(`Lời bình sau khi hậu quả đã được kể; gánh team tự nhiên`)*
```text
[mischievously] Tới đây mới thấy ai là người thực sự gánh team trong cái nhà này.
```

**`T134`** (`Narrator`) -> `voice/T134_narrator_sc07.wav` *(`Hạ giọng, trùm cuối chưa bỏ cuộc; không game hóa bạo lực`)*
```text
[sober] Tiếc là trùm cuối vẫn chưa chịu bỏ cuộc.
```

### `SC-08` (`11:01–13:42` · `372` tiếng · dự kiến / chờ scratch VO) — Vị khách không ăn muối · `T135–T164`
- **Diễn xuất:** Đời thường bếp núc và đổi skin → manh mối muối → căng → hậu truyện, lời bình chọn khách đặt sau reveal.
- **Âm thanh / nhịp cảnh:** Bữa tối bình thường, T141–142 đồng cảm người nấu; T144 châm nhẹ chuyện đổi diện mạo rồi chuyển nghiêm với muối/dao. Trống dừng ở T153; tránh hiệu ứng hài ở cái chết. T158 bình luận lúc đã hiểu rõ, không pha trò trên thi thể.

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

**`T141`** (`Narrator`) -> `voice/T141_narrator_sc08.wav` *(`Nhịp đời thường, bất tiện thêm việc bếp`)*
```text
[conversational] Bữa tối đã gần dọn xong, vậy mà phút chót lại phát sinh yêu cầu đổi thực đơn.
```

**`T142`** (`Narrator`) -> `voice/T142_narrator_sc08.wav` *(`Đồng cảm vui với người nấu; không giễu nhân vật`)*
```text
[mischievously] Ai từng nấu cơm cho cả nhà chắc hiểu vì sao cô muốn ra xem mặt vị khách này.
```

**`T143`** (`Narrator`) -> `voice/T143_narrator_sc08.wav` *(`Nhận diện dần; hạ giọng ở chi tiết dao`)*
```text
Và khi bưng thức ăn lên, cô nhận ra khuôn mặt quen thuộc.
```

**`T144`** (`Narrator`) -> `voice/T144_narrator_sc08.wav` *(`Nhận mặt rồi deadpan đổi skin, không khoe từ trend`)*
```text
[mischievously] Hóa ra người buôn dầu đã đổi skin thành người buôn vải.
```

**`T145`** (`Narrator`) -> `voice/T145_narrator_sc08.wav` *(`Nhận diện dần; hạ giọng ở chi tiết dao`)*
```text
[thoughtful] Trong thế giới của câu chuyện, cùng ăn muối với chủ nhà là dấu hiệu của sự ràng buộc giữa chủ và khách.
```

**`T146`** (`Narrator`) -> `voice/T146_narrator_sc08.wav` *(`Giảm đùa, nhấn không phải khẩu vị`)*
```text
Đến đây, chuyện kiêng muối không còn là chuyện khẩu vị nữa.
```

**`T147`** (`Narrator`) -> `voice/T147_narrator_sc08.wav` *(`Nhận diện dần; hạ giọng ở chi tiết dao`)*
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

**`T152`** (`Narrator`) -> `voice/T152_narrator_sc08.wav`
```text
Vị khách tưởng đây chỉ là một phần của cuộc vui.
```

**`T153`** (`Narrator`) -> `voice/T153_narrator_sc08.wav` *(`Dừng, rất gọn; để trống âm thanh`)*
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

**`T158`** (`Narrator`) -> `voice/T158_narrator_sc08.wav` *(`Góc nhìn narrator về chọn khách; chỉ nói sau khi thân phận thật rõ`)*
```text
[sarcastic] Ali Baba khá có duyên với kho vàng, nhưng khoản chọn khách thì theo tôi đúng là cần xem lại.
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

**`T163`** (`Narrator`) -> `voice/T163_narrator_sc08.wav` *(`Lắng, bình luận cái kết có hậu nếu chỉ nhìn kho vàng`)*
```text
Nếu chỉ quan tâm kho vàng thì đây là một cái kết có hậu rồi.
```

**`T164`** (`Narrator`) -> `voice/T164_narrator_sc08.wav` *(`Tự hỏi có lý do; mở mạch đi tìm nguồn`)*
```text
[curious] Nhưng tôi còn một thắc mắc: tại sao truyện lại mang tên Ali Baba?
```

### `SC-09` (`13:42–15:51` · `303` tiếng · dự kiến / chờ scratch VO) — Người đứng ngoài tên truyện · `T165–T182`
- **Diễn xuất:** Trò chuyện có nhận định về vai trò Morgiana, bất ngờ nhan đề, nguồn lịch sử giới hạn đúng; CTA thân mật.
- **Âm thanh / nhịp cảnh:** Giảm nhạc, giọng tự sự chuyện nhân vật rồi điềm tĩnh về chứng cứ. T168 nhấn plot twist về nhan đề, không gào; T181–182 chân thành và gợi trao đổi.

**`T165`** (`Narrator`) -> `voice/T165_narrator_sc09.wav` *(`Rủ người nghe tự cộng, giọng cuộc trò chuyện`)*
```text
[curious] Các bạn thử tính xem, ai đã cứu cả gia đình này?
```

**`T166`** (`Narrator`) -> `voice/T166_narrator_sc09.wav` *(`Rõ hai vế đối lập, hóm hỉnh vừa đủ`)*
```text
Ali Baba tìm được hang, còn Morgiana xử lý gần hết những rắc rối kéo theo.
```

**`T167`** (`Narrator`) -> `voice/T167_narrator_sc09.wav` *(`Nhận định cá nhân qua ví von bài tập nhóm; giữ chất deadpan`)*
```text
[mischievously] Nếu đây là bài tập nhóm, Morgiana làm gần hết bài còn Ali Baba được đứng tên đầu tiên.
```

**`T168`** (`Narrator`) -> `voice/T168_narrator_sc09.wav` *(`Hào hứng thật vì phát hiện nhan đề; plot twist đọc liền tự nhiên`)*
```text
[excited] Và plot twist thú vị là tên cô từng nằm ngay trong nhan đề câu chuyện.
```

**`T169`** (`Narrator`) -> `voice/T169_narrator_sc09.wav` *(`Rõ tên, năm, địa danh; trầm mà không đọc như niên biểu`)*
```text
Ngày hai mươi bảy tháng năm, năm một nghìn bảy trăm lẻ chín, tại Paris, Antoine Galland ghi lại câu chuyện do Hanna Diyab, một người trẻ từ Aleppo, kể.
```

**`T170`** (`Narrator`) -> `voice/T170_narrator_sc09.wav`
```text
Phần mở đầu nhan đề ấy nói về sự nhanh trí của Morgiana.
```

**`T171`** (`Narrator`) -> `voice/T171_narrator_sc09.wav`
```text
Năm một nghìn bảy trăm mười bảy, truyện xuất hiện trong tập mười một của bộ Nghìn lẻ một đêm bằng tiếng Pháp của Galland.
```

**`T172`** (`Narrator`) -> `voice/T172_narrator_sc09.wav`
```text
[thoughtful] Chưa có bản thảo tiếng Ả Rập nào chứa trọn truyện được xác nhận là có trước lần kể này.
```

**`T173`** (`Narrator`) -> `voice/T173_narrator_sc09.wav`
```text
Năm một nghìn chín trăm mười, giới nghiên cứu công bố một bản tiếng Ả Rập từ thư viện Bodleian ở Oxford.
```

**`T174`** (`Narrator`) -> `voice/T174_narrator_sc09.wav`
```text
Thoạt đầu người ta hy vọng đó là nguồn độc lập, nhưng Muhsin Mahdi về sau cho rằng nó dựa trên bản tiếng Pháp.
```

**`T175`** (`Narrator`) -> `voice/T175_narrator_sc09.wav` *(`Nghiêm, nói rõ giới hạn chứng cứ`)*
```text
[thoughtful] Nhưng chưa tìm thấy bằng chứng không có nghĩa truyện chưa từng tồn tại.
```

**`T176`** (`Narrator`) -> `voice/T176_narrator_sc09.wav` *(`Khách quan, không dài giọng`)*
```text
Năm ấy chỉ là mốc sớm nhất hiện có ghi chép về lần kể.
```

**`T177`** (`Narrator`) -> `voice/T177_narrator_sc09.wav` *(`Điềm tĩnh, phân biệt bằng chứng và giả thuyết; liền mạch`)*
```text
Diyab có thể đã nghe một câu chuyện có trước mình.
```

**`T178`** (`Narrator`) -> `voice/T178_narrator_sc09.wav`
```text
Ông cũng có thể đã góp thêm những chi tiết của riêng mình.
```

**`T179`** (`Narrator`) -> `voice/T179_narrator_sc09.wav`
```text
Còn Galland chuyển lời kể đó thành văn bản tiếng Pháp.
```

**`T180`** (`Narrator`) -> `voice/T180_narrator_sc09.wav` *(`Ghi nhận giới hạn, không phán chắc`)*
```text
Đến nay ta vẫn chưa tách được công lao của từng người.
```

**`T181`** (`Narrator`) -> `voice/T181_narrator_sc09.wav` *(`Chân thành, có ý kiến riêng`)*
```text
[warmly] Với tôi, đã nhắc tới Galland thì Hanna Diyab cũng xứng đáng có tên trong phần ghi công.
```

**`T182`** (`Narrator`) -> `voice/T182_narrator_sc09.wav` *(`Thân mật, mời vote như hỏi ý kiến bạn, không CTA gào`)*
```text
[curious] Nếu được đặt lại tên truyện, bạn vote cho Ali Baba hay Morgiana?
```
---

## 5. Voice Quality Gate & Nhật ký Nghe Thực tế (`AA-23`)

| Hạng mục | Kết quả / trạng thái | Minh chứng |
| :--- | :--- | :--- |
| Đồng bộ `05` ↔ `05b` & Tag | `check_voice_sync.py` mode `SINGLE_STREAM` (`182/182` ID, `65/182` tagged = `35,7%`, `0` `BANNED_TAGS`) | `strip_voice_tags.py` + `check_voice_sync.py` |
| Thời lượng tính vs. Đo thật | Văn bản: `2.165` tiếng (`9.666` ký tự sạch). Đo thật `127/182` câu Scratch Rev 2.3 (`Trọng Nhân`, `eleven_v4`, `stability=0.42`): **`463,28s` raw (`194,0` tiếng/phút)** → ngoại suy full `182` câu ≈ **`669,6s` (`11,16` phút raw VO)**; đối chứng `Tung Anh` `SC-03`: `40,96s` / `140` tiếng (`205,1` tiếng/phút). | `long/vi/voice/` (`127` WAV, `38,98 MiB`) |
| Giọng thử (`Scratch A/B`) | **Đã gen `127/182` câu trong `long/vi/voice/`** (`SC-01, 03(T036..045), 04, 05, 07, 08, 09` giọng `Trọng Nhân`). Còn **`55` câu chưa gen** (`T013..035`, `T083..109`, `T160..164`) chờ Owner chốt giọng. Chi phí đợt Rev 2.3 + STT: `3.710` credits (còn `101.535 / 131.000` credits). | `HANDOVER.md` (1a) |
| Sàng đọc nhầm tag (Scribe STT) | **Đã test `scribe_v2` trên mẫu 15 thẻ tag** (`T005, T007, T009, T038, T040, T041, T043, T044, T056, T071, T075, T078, T082, T122, T132, T141`): `0` tag bị đọc thành chữ tiếng Anh (lưu ý `T007` STT nghe `"Chân dầu"` thay `"Chum dầu"`). | `scribe_v2` (`language_code="vi"`) |
| Nghe thử & `Voice Quality Gate` | **Chờ Owner nghe kiểm `1×`** 7 cảnh có sẵn (`long/vi/voice/`) + so `SC-03` (`Trọng Nhân` vs `Tung Anh`) để chốt Voice ID & `K1`/`K2`; lưu ý lập `02_SOURCE_DOSSIER.md` (`E-01..E-05`) & nhật ký `MF-nn` trước khi chấm `QG-5 PASS`. | Chờ Owner nghiệm thu |
