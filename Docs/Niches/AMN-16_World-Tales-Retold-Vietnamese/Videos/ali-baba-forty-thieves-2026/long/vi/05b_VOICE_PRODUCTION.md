# 05b — Hồ sơ Sản xuất Giọng đọc (Voice Production Dossier — Bản dài 16:9 · Rev 2.3 — Audio Tag Pass)

- **Video:** Ali Baba và bốn mươi tên cướp (`ali-baba-forty-thieves-2026`)
- **Định dạng:** Bản dài 16:9 (`Profile B: Long 16:9`)
- **Ngôn ngữ:** Tiếng Việt
- **Ngách:** AMN-16_World-Tales-Retold-Vietnamese
- **Ngày lập:** 2026-12-16
- **Trạng thái:** 🟡 Draft — Audio Tag Pass (giữ nguyên lời Rev 2.2 `2026-12-16`; chờ owner chốt `K1` hay `K2` cho 6 câu thoại ngắn & thu scratch VO)
- **Phiên bản kịch bản đối chiếu:** [05_SCRIPT.md](05_SCRIPT.md) (`v2.2 Rev 2.2`, giữ nguyên toàn bộ lời và 182 ID; Rev 2.3 chỉ bổ sung lớp Audio Tags)

---

## 1. Phương án & Cấu hình Giọng đọc (Voice Settings & Delivery)

### Phương án Giọng đọc (Cần owner chốt trước khi thu hàng loạt):
- [ ] **Phương án `K1` (1 giọng kể trọn — đề xuất thử trước cho Rev 2.2):** Toàn bộ kịch bản chỉ có `6` câu thoại ngắn nằm gọn trong lời kể (`"— Đã đến lúc chưa?"` ở Cảnh 1 & 7, `"— Vừng ơi, mở ra!"`, `"— Vừng ơi, đóng lại!"`, `"— Lúa mạch ơi, mở ra!"`, `"— Chưa."`); dùng một giọng kể người lớn thống nhất sẽ tự nhiên, giữ mạch kể liền và cá tính; không mặc định nhiều giọng hoặc minh họa là dành cho trẻ em.
- [ ] **Phương án `K2` (tách riêng 6 câu thoại ngắn):** Giọng `Narrator` cho phần dẫn + đổi giọng/biến tấu nhẹ cho `Morgiana` (`Cảnh 7`), `Chief` (`Cảnh 3`), `Cassim` (`Cảnh 5`) và giọng ẩn trong chum (`Cảnh 1 & 7`).
- [ ] Giọng đọc người thật / Owner tự thu hoặc giọng nhân bản cục bộ (`D-225`: `giongHaiNgoai`).

### Thông số Kỹ thuật (Theo Rev 2.3 Audio Tag Pass & `Production-Standard v1.1`):
| Thông số | Giá trị cấu hình | Tác dụng cảm xúc & Phong cách |
| :--- | :--- | :--- |
| **Định danh giọng (Voice Name / ID)** | Đang thử nghiệm Scratch A/B (chưa khóa): `Trọng Nhân - Warm & Deep Storyteller` (`suTVCcP9E3x5q1uX2iMu`, chính) & `Tung Anh - Narration & Entertainment` (`cKxI7IOUsPeiDfNgV1cE`, đối chứng `SC-03`) | Giọng trưởng thành, tếu táo khi hợp lý, như người bạn kể chuyện có ý kiến riêng; sắc thái narrator khác câu thoại; không đọc đều. |
| **Engine / Model & Ngôn ngữ** | Thử nghiệm `eleven_v4` (`language_code="vi"`), chế độ **`EXPRESSIVE_TAGGED` (§4b)** qua `mp3_44100_192` → WAV `44.1 kHz` mono 16-bit, bật Request Stitching (`previous_text`/`next_text` trong cảnh). Giữ T001..T182. | `EXPRESSIVE_TAGGED` đã test qua Scribe STT (`0` tag bị đọc thành chữ); `§4` giữ chữ sạch theo `D-212` làm nguồn đối chiếu. |
| **Tốc độ đọc (Speed / WPM)** | Giả định ban đầu: `140–150` tiếng/phút (`14.4–15.5` phút). **Đo thật Scratch Rev 2.3 (127 câu):** Trọng Nhân `194,0` tiếng/phút (`463,28s` / `1.498` tiếng) → ngoại suy full `182` câu ≈ `11,16` phút raw VO; Tung Anh `SC-03`: `205,1` tiếng/phút | Khóa nhịp theo bản nghe thật; không ép tốc độ hay kéo dài vô cớ. |
| **Stability / Similarity / Style** | Đang thử Scratch Rev 2.3: `stability=0.42`, `similarity_boost=0.78` (`eleven_v4` không dùng `style`/`speed`) | Hạ stability từ `0.55` (Rev 2.1) xuống `0.42` để tăng độ hóm hỉnh, biến hóa mà không lố. |
| **Sắc thái biểu cảm & Phụ đề** | Kể chuyện với góc nhìn cá nhân, meme Việt tự nhiên, hóm hỉnh, có hồi hộp/kỳ ảo và biết nghiêm túc; phụ đề sạch chữ dễ đọc trên TV/điện thoại (không hộp nền đen mờ gây sọc dọc theo `Production-Standard §7.2`). | Nếu dùng `K1` một giọng, giữ một kiểu phụ đề trơn nhất quán; nếu dùng `K2`, đổi màu nhẹ ở 6 câu thoại ngắn. |
| **Âm thanh nền & Khoảng lặng** | Ưu tiên hơi thở, tiếng động không gian (vó ngựa, cửa đá, đồng tiền, trống, thì thầm); **không phủ nhạc liên tục**, chừa khoảng trống cho khoảnh khắc nhận ra manh mối (Rev 2 §2). | Tạo nhịp thở nghe và tương phản với `Cảnh 8` (điệu múa trống). |

### 1b. Bản Mô tả Đạo diễn Giọng & Bối cảnh Âm thanh (`AI Voice & Audio Direction Brief`)
> Kể như một người bạn mê truyện đang giải thích và bình luận, có ý kiến riêng: không sợ chêm một câu cà khịa khi Cassim tham, một liên tưởng khi kho có mật khẩu, một câu đồng cảm với công việc bếp núc. Lời bình nói gần người nghe, như chợt nảy ý chứ không “biểu diễn câu đùa”: deadpan nhẹ ở punchline, một nhịp thở, rồi ngay lập tức trở về câu chuyện. Từ meme phải được đọc tự nhiên như tiếng Việt đời thường; không gằn giọng, không nhấn mọi từ hot. Giữ giọng ấm khi giới thiệu Morgiana, dừng hài trước khi Cassim chết, khi kể tang lễ/giải phóng nô lệ và cảnh chết. Đoạn nguồn cần rõ ràng, chân thành; có thể tự hỏi, không đọc như giảng bài.

---

## 2. Từ điển Phiên âm & Xử lý Phát âm (Pronunciation Glossary)

*(Hướng dẫn phát âm chỉ là tham chiếu gần đúng; giữ nguyên tên Latin và năm bằng chữ trong TTS, không nhúng IPA/phiên âm vào payload; chọn một cách đọc nhất quán sau scratch VO.)*

| Từ ngữ gốc | Dạng đọc TTS | Hướng dẫn đọc & `/IPA/` cho người | Lưu ý kiểm nghe (`§1` / `§3b` / Tầng 8) |
| :--- | :--- | :--- | :--- |
| Ali Baba | `Ali Baba` | `a-li ba-ba` | Xuyên suốt `Cảnh 1–9`: đọc rõ ràng, không dính âm. |
| Cassim | `Cassim` | `ca-xim` (`/ˈkæsɪm/`) | `Cảnh 2, 4, 5`: giữ thống nhất ngữ điệu. |
| Morgiana | `Morgiana` | `mo-gi-a-na` (`/mɔːrˈdʒɑːnə/`) | `Cảnh 5, 6, 7, 8, 9`: xuất hiện rất nhiều, kiểm kỹ không đọc thành `"móc-gi-a-na"`. |
| Baba Mustapha | `Baba Mustapha` | `ba-ba mút-ta-pha` | `Cảnh 5, 6`: ngắt nhẹ giữa `Baba` và `Mustapha`. |
| Cogia Houssain | `Cogia Houssain` | `cô-gia hút-xên` (theo dạng tiếng Pháp của Galland) | `Cảnh 8`: tên mới ở Rev 2, bắt buộc nghe kiểm trên take thật. |
| Abdalla | `Abdalla` | `áp-đa-la` | `Cảnh 8`: tên mới ở Rev 2, nghe kiểm không bị nuốt âm `d`. |
| Antoine Galland / Galland | `Antoine Galland` / `Galland` | `ăng-toan ga-lăng` (`/ɑ̃.twan ɡa.lɑ̃/`) | `Cảnh 9`. |
| Hanna Diyab / Diyab | `Hanna Diyab` / `Diyab` | `han-na đi-áp` (`/ˈhænə diˈjɑːb/`) | `Cảnh 9`. |
| Aleppo / Paris | `Aleppo` / `Paris` | `a-lép-pô` / `pa-ri` | `Cảnh 9`. |
| Bodleian | `Bodleian` | `bốt-li-ân` (`/ˈbɒdliən/` hoặc `/bɒdˈliːən/`) | `Cảnh 9`: thuật ngữ thư viện dễ đọc sai nhất bài — cần nghe kiểm kỹ. |
| Muhsin Mahdi | `Muhsin Mahdi` | `mút-xin ma-đi` | `Cảnh 9`. |
| Năm 1709 / 1717 / 1910 | `một nghìn bảy trăm lẻ chín` / `một nghìn bảy trăm mười bảy` / `một nghìn chín trăm mười` | Đọc trọn bằng chữ | Cảnh 9: T169, T171, T173, T175. |
| Oxford | `Oxford` | Đọc gần đúng theo tên tiếng Anh, thử trên giọng đã chọn | Cảnh 9 T173; cùng đoạn với Bodleian. |
| flex / team / skin / plot twist / vote | `flex` / `team` / `skin` / `plot twist` / `vote` | Đọc như giao tiếp tiếng Việt quen dùng; không đánh vần, không nhấn kiểu quảng cáo | T094, T133, T144, T168, T182; nếu engine phát âm khó hiểu, đề xuất sửa cả 05/05b đồng thời, không tự đổi một bên. |

---

## 3. Quy ước Điểm dừng, Nhịp thở & Chia lớp Timeline (`D-212`)

- **Chuẩn gửi model & Tag Allowlist (Owner yêu cầu Audio Tags, 2026-12-16):** Giữ nguyên lời sạch trong §3b/§4 để đối chiếu, phụ đề và engine không hỗ trợ tag; thêm §4b EXPRESSIVE_TAGGED có **tag diễn xuất ngay trong payload TTS**. Không đồng nhất “0 tag nội bộ” với “0 tag diễn xuất”. Kết hợp profile giọng K1/K2 với khả năng model; không mặc định đổi engine. 
- **Allowlist đề xuất cho EXPRESSIVE_TAGGED:** `[chuckles]`, `[confident]`, `[confused]`, `[conversational]`, `[curious]`, `[dryly]`, `[excited]`, `[measured]`, `[mischievously]`, `[sad]`, `[sarcastic]`, `[sober]`, `[surprised]`, `[thoughtful]`, `[warmly]`. *(Đã loại bỏ toàn bộ `BANNED_TAGS` của `.github/scripts/strip_voice_tags.py` [`D-006`]: thay `[whispers]` → `[measured]`/`[sober]`, `[serious]` → `[sober]`/`[measured]`, `[sighs]` → `[dryly]`, `[annoyed]` → `[conversational]` để giữ giọng tự nhiên, không kịch hóa quá trớn.)* Chỉ các thẻ đã duyệt mới đưa vào payload; không có mã nguồn E, ID, hướng dẫn dựng, markdown hay SSML. D-212/validator repo hiện ghi `--allow=""` trên khối `§4` (`strip_voice_tags.py --markdown --check --allow=""` đạt `0` tag).
- **Phân lớp âm thanh:** Tag giọng và phản ứng bằng giọng (thì thầm, cười khẽ, thở dài…) nằm trong TTS. Tiếng vó ngựa, cửa đá, đồng tiền, trống, nhạc/BGM, khoảng lặng đo chính xác và SFX khác nằm ngoài TTS, phối ở timeline theo cue từng cảnh. Không nhét [music], [door creaks] hay mã SFX vào lời VO. Không lặp pause trong tag và timeline.
- **Tách khoảng lặng ngoài tệp thu (`video-retime` / `timeline.json`):**
  - `Cảnh 1`: Chừa khoảng lặng `~1,0–1,5 s` ngay sau câu `"— Đã đến lúc chưa?"` và một nhịp sau T006; T007 bật nhẹ chất người kể rồi nối T008 (Rev 2 §2).
  - `Cảnh 3`: Chừa khoảng lặng ngắn lúc cửa đá đóng/mở; T038–T040 đọc liền như trò chuyện, T043 deadpan.
  - `Cảnh 5`: T068–T075 là running joke; dừng chất đùa trước T078; dồn im lặng sau mật khẩu sai (`"— Lúa mạch ơi, mở ra!"` → `"Không có gì xảy ra."`).
  - `Cảnh 7`: Tái sử dụng bố cục mở đầu với khoảng dừng ngắn sau `"— Đã đến lúc chưa?"` và `"— Chưa."`.
  - `Cảnh 8`: Dừng nhạc đột ngột ở `"Bất chợt, tiếng trống ngừng lại."`, giữ khoảng lặng trước `"Tên thủ lĩnh ngã xuống."`.
  - `Cảnh 9`: Chừa `~1,0–1,5 s` trước câu hỏi kết T182 và cửa sổ cuối cho màn nguồn/ghi công (`Production-Standard §8`).

---

### 3a. Kiểm diễn xuất và tính liên tục (Rev 2.2)

- **Không đổi kiến trúc D-212:** 182 ID / 182 file, 6 ID thoại. Cue đạo diễn ở ngoài khối text; Audio Tag được chèn trực tiếp vào payload §4b khi chọn EXPRESSIVE_TAGGED. Tệp đã đổi lời/cue cần tạo lại thích hợp sau duyệt, không giả định audio cũ khớp.
- **Khuyến nghị thử K1 trước, chưa chốt:** một giọng kể, biến hóa nhẹ trong 6 câu thoại. K2 là đối chứng khi cần tách vai; cùng một giọng của người trong chum ở T005 và T117, thủ lĩnh ở T029/T035, Cassim T069, Morgiana T122. Không lựa engine/ID/tune thay Owner.
- **Context-first:** đọc/nghe test theo cụm beat hoặc cả cảnh, không xem từng câu là một lời độc lập. Khi engine hỗ trợ context thì cấp câu trước/sau qua cơ chế riêng, không đưa cue dài, tên vai hay thẻ nội bộ vào payload. Chỉ đưa Audio Tags đã duyệt của profile tagged. Nếu cần, thu liền cụm có kiểm soát rồi cắt theo ID theo quy chuẩn; phải bảo toàn lời và số tệp, không tự đổi rule repo. Kiểm cuối câu không rơi giọng đều; nối tự nhiên T063–T064, T071–T075, T100–T103, T118–T122, T153–T157.
- **Scratch A/B:** Cảnh 1 T001–T012 (hook); Cảnh 3 T036–T045 (khóa/mật khẩu); Cảnh 4 T046–T064 (kế toán, hóng chuyện); Cảnh 5 T065–T082 (nhịp Cassim); Cảnh 7 T110–T134 (callback); Cảnh 8 T135–T159 (muối, đổi skin, trống, quan điểm); Cảnh 9 T165–T182 (phát âm/nguồn và kết). Thu cả cụm ở K1, thử K2 cùng đoạn thoại; nghe nối trong bối cảnh trước khi Owner chốt.
- **QC độ duyên:** nghe trong cụm kể, hỏi câu đùa có thêm góc nhìn hay chỉ thêm từ meme. Không tự thêm tiếng cười hoặc hiệu ứng meme; đánh dấu câu gây khựng, lặp hoặc sai thời điểm để chỉnh. Cụm T068–075 khai triển running joke, T078 chuyển nghiêm phải nghe rõ khác biệt.
- **QC audio sau thu:** nghe đúng từ/ngôi, tên, chuyển vai, ngữ điệu, khoảng ngắt, đồng âm T005/T117, không đọc ra chữ tag/cue, không click/pop ở nối câu; đo từng tệp thật rồi xây timeline. Không khóa tốc độ đọc cứng theo ước tính.

---

## 3b. Danh mục Một tệp mỗi câu (câu gốc CLEAN, T001..T182)

| Mã | Cảnh | Vai đọc (`K1` / `K2`) | Lời | Tệp dự kiến | Chỉ dẫn sắc thái (Delivery Cue) |
| :---: | :---: | :---: | :--- | :--- | :--- |
| `T001` | `SC-01` | Narrator | Một người buôn dầu gõ cửa xin ngủ nhờ. | `voice/T001_narrator_sc01.wav` | Nhanh vừa, bí ẩn; tựa một cảnh đã xảy ra, không lê thê |
| `T002` | `SC-01` | Narrator | Chủ nhà mở cửa, cho đoàn la chở ba mươi tám chiếc chum vào sân. | `voice/T002_narrator_sc01.wav` | Nhanh vừa, bí ẩn; tựa một cảnh đã xảy ra, không lê thê |
| `T003` | `SC-01` | Narrator | Đêm xuống, một cô gái ra sân lấy dầu. | `voice/T003_narrator_sc01.wav` | Nhanh vừa, bí ẩn; tựa một cảnh đã xảy ra, không lê thê |
| `T004` | `SC-01` | Narrator | Từ chiếc chum gần nhất, bỗng có tiếng người thì thầm: | `voice/T004_narrator_sc01.wav` | Nhanh vừa, bí ẩn; tựa một cảnh đã xảy ra, không lê thê |
| `T005` | `SC-01` | Narrator / Giọng trong chum | Đã đến lúc chưa? | `voice/T005_thoai_sc01.wav` | Thì thầm gần và gấp; nối âm sắc với T117 |
| `T006` | `SC-01` | Narrator | Cô đứng sững. | `voice/T006_narrator_sc01.wav` | Ngạc nhiên bị nén; không ngắt thứ tự phản ứng |
| `T007` | `SC-01` | Narrator | Chum dầu mà biết nói thì chuyến này hơi sai sai rồi. | `voice/T007_narrator_sc01.wav` | Narrator aside — hơi ngạc nhiên, nói như chợt bình luận; nhẹ, không gào |
| `T008` | `SC-01` | Narrator | Ali Baba không biết mình vừa đón ai vào nhà. | `voice/T008_narrator_sc01.wav` | Ngạc nhiên bị nén; không ngắt thứ tự phản ứng |
| `T009` | `SC-01` | Narrator | Vâng, đây chính là truyện có câu thần chú huyền thoại: Vừng ơi, mở ra! | `voice/T009_narrator_sc01.wav` | Hào hứng thân mật, nhấn câu thần chú quen thuộc |
| `T010` | `SC-01` | Narrator | Nhưng tin tôi đi, kho vàng chưa phải thứ rắc rối nhất trong truyện này. | `voice/T010_narrator_sc01.wav` | Giọng mời gọi, hơi nháy mắt bằng ngữ điệu |
| `T011` | `SC-01` | Narrator | Đến cuối, ta còn lật lại hồ sơ xem ai đã kể câu chuyện ấy. | `voice/T011_narrator_sc01.wav` | Trò chuyện, hứa lớp khám phá chứ không dạy lịch sử |
| `T012` | `SC-01` | Narrator | Hãy trở về một thành phố ở Ba Tư, nơi có hai anh em. | `voice/T012_narrator_sc01.wav` | Ấm và rõ lời hứa; chuyển sang giọng kể cổ |
| `T013` | `SC-02` | Narrator | Cha mất, Cassim và Ali Baba chia nhau một gia sản không đáng là bao. | `voice/T013_narrator_sc02.wav` | Bình thản, đối lập hai số phận qua chi tiết |
| `T014` | `SC-02` | Narrator | Gia sản chia đều, còn vận may thì hình như chia hơi thiên vị. | `voice/T014_narrator_sc02.wav` | Deadpan nhẹ ở vận may chia thiên vị; không lên lớp |
| `T015` | `SC-02` | Narrator | Cassim cưới một góa phụ giàu có, tiếp quản việc buôn bán, có cửa hàng và người phục dịch. | `voice/T015_narrator_sc02.wav` | Bình thản, đối lập hai số phận qua chi tiết |
| `T016` | `SC-02` | Narrator | Ali Baba cưới một người phụ nữ cũng nghèo như mình. | `voice/T016_narrator_sc02.wav` | Bình thản, đối lập hai số phận qua chi tiết |
| `T017` | `SC-02` | Narrator | Anh có ba con lừa, sống bằng nghề đốn củi. | `voice/T017_narrator_sc02.wav` | Bình thản, đối lập hai số phận qua chi tiết |
| `T018` | `SC-02` | Narrator | Một người sáng ra đếm tiền. | `voice/T018_narrator_sc02.wav` | Nói thẳng, vừa đủ tạo cặp đối lập với T019 |
| `T019` | `SC-02` | Narrator | Người kia sáng ra đếm xem hôm nay chặt được bao nhiêu bó củi. | `voice/T019_narrator_sc02.wav` | Ngắt rất nhẹ trước bó củi; kiểu kể hóm hỉnh |
| `T020` | `SC-02` | Narrator | Từ ngày giàu lên, Cassim hầu như chẳng còn coi Ali Baba là em mình. | `voice/T020_narrator_sc02.wav` | Bình thản, đối lập hai số phận qua chi tiết |
| `T021` | `SC-02` | Narrator | Thế mà hôm nay Ali Baba sắp có màn đổi đời khiến hội đi làm thuê nghe xong chỉ biết ao ước. | `voice/T021_narrator_sc02.wav` | Giọng cà khịa gần gũi với người đi làm; không la |
| `T022` | `SC-02` | Narrator | Hôm ấy, khi đang gom củi, anh nghe tiếng vó ngựa dồn dập. | `voice/T022_narrator_sc02.wav` | Nâng nhẹ sức tò mò; câu sau kéo sang Cảnh 3 |
| `T023` | `SC-03` | Narrator | Sợ bị phát hiện, Ali Baba trèo lên một cây lớn, nấp sau tán lá. | `voice/T023_narrator_sc03.wav` | Thấp giọng, quan sát từ tán cây; tăng sự chờ đợi |
| `T024` | `SC-03` | Narrator | Đoàn kỵ sĩ dừng lại gần đó. | `voice/T024_narrator_sc03.wav` | Thấp giọng, quan sát từ tán cây; tăng sự chờ đợi |
| `T025` | `SC-03` | Narrator | Anh đếm được bốn mươi người, một quân số đủ để anh quyết định không thắc mắc thành tiếng. | `voice/T025_narrator_sc03.wav` | Đếm thật, rồi aside hóm hỉnh; nhỏ giọng vì đang nấp |
| `T026` | `SC-03` | Narrator | Túi nào túi nấy nặng trịch, mà điểm hẹn lại là một vách núi. | `voice/T026_narrator_sc03.wav` | Thấp giọng, quan sát từ tán cây; tăng sự chờ đợi |
| `T027` | `SC-03` | Narrator | Họ buộc ngựa rồi tiến về phía vách núi. | `voice/T027_narrator_sc03.wav` | Thấp giọng, quan sát từ tán cây; tăng sự chờ đợi |
| `T028` | `SC-03` | Narrator | Người dẫn đầu vạch bụi cây trước vách đá và cất tiếng: | `voice/T028_narrator_sc03.wav` | Thấp giọng, quan sát từ tán cây; tăng sự chờ đợi |
| `T029` | `SC-03` | Narrator / Thủ lĩnh | Vừng ơi, mở ra! | `voice/T029_thoai_sc03.wav` | Thần chú rõ, bình thản mà có uy |
| `T030` | `SC-03` | Narrator | Một cánh cửa mở ra giữa vách đá. | `voice/T030_narrator_sc03.wav` | Ngạc nhiên rồi nén nhịp; để cửa đá có khoảng thở |
| `T031` | `SC-03` | Narrator | Từng người biến mất vào trong. | `voice/T031_narrator_sc03.wav` | Ngạc nhiên rồi nén nhịp; để cửa đá có khoảng thở |
| `T032` | `SC-03` | Narrator | Đóng lại cái là vách núi trông như chưa từng có cửa. | `voice/T032_narrator_sc03.wav` | Ngạc nhiên rồi nén nhịp; để cửa đá có khoảng thở |
| `T033` | `SC-03` | Narrator | Ali Baba nín thở chờ đến khi họ trở ra. | `voice/T033_narrator_sc03.wav` | Ngạc nhiên rồi nén nhịp; để cửa đá có khoảng thở |
| `T034` | `SC-03` | Narrator | Tên thủ lĩnh nói: | `voice/T034_narrator_sc03.wav` | Ngạc nhiên rồi nén nhịp; để cửa đá có khoảng thở |
| `T035` | `SC-03` | Narrator / Thủ lĩnh | Vừng ơi, đóng lại! | `voice/T035_thoai_sc03.wav` | Cùng âm sắc giọng thủ lĩnh với T029; chắc, gọn |
| `T036` | `SC-03` | Narrator | Tiếng vó ngựa xa dần. | `voice/T036_narrator_sc03.wav` | Từ dè chừng sang tò mò; T039–040 nối ý, không gào |
| `T037` | `SC-03` | Narrator | Ali Baba trèo xuống. | `voice/T037_narrator_sc03.wav` | Từ dè chừng sang tò mò; T039–040 nối ý, không gào |
| `T038` | `SC-03` | Narrator | Mật khẩu thì nghe được rồi, nhưng cái hang có xác thực hai lớp không nhỉ? | `voice/T038_narrator_sc03.wav` | Tò mò thực sự, chuyển sang câu hỏi bảo mật rất đời thường |
| `T039` | `SC-03` | Narrator | Anh thử lặp lại câu thần chú. | `voice/T039_narrator_sc03.wav` | Từ dè chừng sang tò mò; T039–040 nối ý, không gào |
| `T040` | `SC-03` | Narrator | Cửa mở thật; tôi chấm năm sao trải nghiệm người dùng, một sao bảo mật. | `voice/T040_narrator_sc03.wav` | Deadpan nhận xét hệ thống bảo mật sau khi cửa mở; quay lại kỳ ảo |
| `T041` | `SC-03` | Narrator | Ánh sáng lọt qua một lỗ thông bên trên, soi những đống vàng bạc, những cuộn vải quý, những túi tiền mà băng cướp tích cóp qua nhiều năm. | `voice/T041_narrator_sc03.wav` | Thích thú trước kho báu; nụ cười nhẹ ở chi tiết lưng lừa |
| `T042` | `SC-03` | Narrator | Anh lấy vừa sức ba con lừa, phủ củi lên vàng rồi đóng cửa hang. | `voice/T042_narrator_sc03.wav` | Thích thú trước kho báu; nụ cười nhẹ ở chi tiết lưng lừa |
| `T043` | `SC-03` | Narrator | Sáng đi đốn củi, chiều đã có tiền nghỉ hưu sớm; riêng ba con lừa thì hôm ấy tăng ca. | `voice/T043_narrator_sc03.wav` | Punchline người đi làm và ba con lừa tăng ca; hạ giọng ở cuối |
| `T044` | `SC-03` | Narrator | Thứ hời nhất không phải mấy túi vàng, mà là mật khẩu của cả kho. | `voice/T044_narrator_sc03.wav` | Hạ cười, gài mật khẩu quý hơn vàng |
| `T045` | `SC-03` | Narrator | Anh chỉ không ngờ một đồng tiền duy nhất sắp làm lộ cả hai. | `voice/T045_narrator_sc03.wav` | Mỉa mai kín, gài đồng tiền sang cảnh sau |
| `T046` | `SC-04` | Narrator | Ali Baba đóng cửa, trút vàng xuống trước mặt vợ. | `voice/T046_narrator_sc04.wav` | Đời thường, duyên nhẹ; nhấn đối lập đếm/đong |
| `T047` | `SC-04` | Narrator | Hai người bắt đầu đếm. | `voice/T047_narrator_sc04.wav` | Đời thường, duyên nhẹ; nhấn đối lập đếm/đong |
| `T048` | `SC-04` | Narrator | Cứ đếm thủ công kiểu này chắc phải mở hẳn một phòng kế toán. | `voice/T048_narrator_sc04.wav` | Aside kế toán, mỉa mai nhẹ; nối ý câu đếm vàng |
| `T049` | `SC-04` | Narrator | Anh muốn chôn tiền cho kín. | `voice/T049_narrator_sc04.wav` | Đời thường, duyên nhẹ; nhấn đối lập đếm/đong |
| `T050` | `SC-04` | Narrator | Còn vợ anh muốn biết số dư tài khoản nhà mình lên tới đâu rồi. | `voice/T050_narrator_sc04.wav` | Giọng bình vui về số dư, không làm giọng bà vợ lố |
| `T051` | `SC-04` | Narrator | Bà sang nhà Cassim mượn một cái đấu, thứ dùng để đong thóc gạo. | `voice/T051_narrator_sc04.wav` | Đời thường, duyên nhẹ; nhấn đối lập đếm/đong |
| `T052` | `SC-04` | Narrator | Nghe vậy, chị dâu bật ngay chế độ hóng chuyện. | `voice/T052_narrator_sc04.wav` | Hóm hỉnh như thấy bạn mình hóng chuyện, chỉ nhấn nhẹ |
| `T053` | `SC-04` | Narrator | Nhà nghèo ấy có thứ gì nhiều đến mức phải mượn đấu? | `voice/T053_narrator_sc04.wav` | Đời thường, duyên nhẹ; nhấn đối lập đếm/đong |
| `T054` | `SC-04` | Narrator | Bà bôi một lớp mỡ dưới đáy đấu rồi mới đưa cho em dâu. | `voice/T054_narrator_sc04.wav` | Kín đáo, nhỏ giọng; để hình ảnh làm reveal |
| `T055` | `SC-04` | Narrator | Đến lúc nhận lại cái đấu, chị dâu lật đáy lên và thấy: | `voice/T055_narrator_sc04.wav` | Kín đáo, nhỏ giọng; để hình ảnh làm reveal |
| `T056` | `SC-04` | Narrator | Một đồng tiền vàng. | `voice/T056_narrator_sc04.wav` | Reveal — một đồng vàng, dừng ngắn |
| `T057` | `SC-04` | Narrator | Giấu vàng kín như bưng, cuối cùng bí mật lại bay màu vì đúng một đồng. | `voice/T057_narrator_sc04.wav` | Deadpan bí mật bay màu; nhấn một đồng, không thêm tiếng cười |
| `T058` | `SC-04` | Narrator | Sáng hôm sau, Cassim tìm đến nhà em. | `voice/T058_narrator_sc04.wav` | Từ trớ trêu sang đối đầu; không caricature Cassim |
| `T059` | `SC-04` | Narrator | Đến nước này, ông anh đem luôn chuyện tố cáo ra dọa em mình. | `voice/T059_narrator_sc04.wav` | Trở về căng thẳng thật; tránh hài |
| `T060` | `SC-04` | Narrator | Ali Baba đành kể chuyện hang đá, mật khẩu, rồi đề nghị chia sẻ kho báu. | `voice/T060_narrator_sc04.wav` | Từ trớ trêu sang đối đầu; không caricature Cassim |
| `T061` | `SC-04` | Narrator | Nhưng Cassim không muốn được chia tiền, ông muốn có luôn quyền truy cập kho vàng. | `voice/T061_narrator_sc04.wav` | Aside quyền truy cập, nối callback bảo mật |
| `T062` | `SC-04` | Narrator | Ông chuẩn bị hẳn mười con la kéo rương lớn, xác định chơi một chuyến tất tay. | `voice/T062_narrator_sc04.wav` | Tinh nghịch nhưng gọn, nhấn tất tay |
| `T063` | `SC-04` | Narrator | Khâu vận chuyển đã xong. | `voice/T063_narrator_sc04.wav` | Nhịp như tổng kết một kế hoạch rất chuyên nghiệp |
| `T064` | `SC-04` | Narrator | Chỉ cần nhớ một thứ bé tí: tên hạt vừng. | `voice/T064_narrator_sc04.wav` | Hạt vừng là setup; nói gọn, không ngắt quá lâu |
| `T065` | `SC-05` | Narrator | Cassim tìm thấy vách đá, đọc mật khẩu. | `voice/T065_narrator_sc05.wav` | Tự tin, hào hứng rồi chững lại |
| `T066` | `SC-05` | Narrator | Cửa mở rồi khép lại sau lưng ông. | `voice/T066_narrator_sc05.wav` | Tự tin, hào hứng rồi chững lại |
| `T067` | `SC-05` | Narrator | Ông kéo những bao vàng lớn ra gần cửa, tính xem còn nhét thêm được bao nhiêu. | `voice/T067_narrator_sc05.wav` | Tự tin, hào hứng rồi chững lại |
| `T068` | `SC-05` | Narrator | Đầy đủ cả rồi, giờ chỉ việc đăng xuất. | `voice/T068_narrator_sc05.wav` | Deadpan đăng xuất; rất tự nhiên, không kéo dài |
| `T069` | `SC-05` | Narrator / Cassim | Lúa mạch ơi, mở ra! | `voice/T069_thoai_sc05.wav` | Cassim gọi đầy tự tin; sau thoại chờ một nhịp |
| `T070` | `SC-05` | Narrator | Không có gì xảy ra. | `voice/T070_narrator_sc05.wav` | Khựng thật, không meme âm thanh |
| `T071` | `SC-05` | Narrator | Cassim thử lại. | `voice/T071_narrator_sc05.wav` | Bối rối |
| `T072` | `SC-05` | Narrator | Lúa mì. | `voice/T072_narrator_sc05.wav` | Thử một đáp án khác như tự nhiên |
| `T073` | `SC-05` | Narrator | Rồi cả một danh sách ngũ cốc. | `voice/T073_narrator_sc05.wav` | Nói nhanh nhẹ, không cường điệu |
| `T074` | `SC-05` | Narrator | Một pha tự hủy chỉ vì không qua nổi bài kiểm tra một câu. | `voice/T074_narrator_sc05.wav` | Narrator aside — tiếc và hơi bật cười vì nghịch lý |
| `T075` | `SC-05` | Narrator | Khổ nỗi, cái hang này lại không có nút quên mật khẩu. | `voice/T075_narrator_sc05.wav` | Chốt callback mật khẩu, giọng khô, không hype |
| `T076` | `SC-05` | Narrator | Mới phút trước ông còn lo không đủ rương. | `voice/T076_narrator_sc05.wav` | Nhịp giảm, chuẩn bị cảm giác bế tắc |
| `T077` | `SC-05` | Narrator | Giờ thì cả hang vàng chẳng giúp ông nhớ nổi một từ. | `voice/T077_narrator_sc05.wav` | Hạ giọng, câu này không còn là đùa |
| `T078` | `SC-05` | Narrator | Rồi có tiếng động phía sau vách đá. | `voice/T078_narrator_sc05.wav` | Dừng hài hoàn toàn, nói nhỏ căng |
| `T079` | `SC-05` | Narrator | Băng cướp đã trở về. | `voice/T079_narrator_sc05.wav` | Căng, không bồi joke |
| `T080` | `SC-05` | Narrator | Tối hôm đó, Cassim không về nhà. | `voice/T080_narrator_sc05.wav` | Mất mát, đọc trầm |
| `T081` | `SC-05` | Narrator | Vợ ông chờ mãi, cuối cùng nhờ Ali Baba đi tìm. | `voice/T081_narrator_sc05.wav` | Lo lắng thật |
| `T082` | `SC-05` | Narrator | Người em đến hang và phát hiện Cassim đã bị giết. | `voice/T082_narrator_sc05.wav` | Tiết chế và nghiêm |
| `T083` | `SC-05` | Narrator | Ali Baba đưa thi thể anh trai về thành. | `voice/T083_narrator_sc05.wav` | Trầm, thông cảm; Morgiana xuất hiện rõ vai trò |
| `T084` | `SC-05` | Narrator | Nhưng nếu hàng xóm biết Cassim chết thế nào, người ta sẽ đặt câu hỏi. | `voice/T084_narrator_sc05.wav` | Trầm, thông cảm; Morgiana xuất hiện rõ vai trò |
| `T085` | `SC-05` | Narrator | Những câu hỏi ấy có thể dẫn thẳng về hang kho báu. | `voice/T085_narrator_sc05.wav` | Trầm, thông cảm; Morgiana xuất hiện rõ vai trò |
| `T086` | `SC-05` | Narrator | Ali Baba nhờ đến Morgiana, một cô gái đang sống trong thân phận nô lệ tại nhà Cassim. | `voice/T086_narrator_sc05.wav` | Trầm, thông cảm; Morgiana xuất hiện rõ vai trò |
| `T087` | `SC-05` | Narrator | Cô bí mật nhờ người thợ giày Baba Mustapha chuẩn bị thi thể và thu xếp để hàng xóm tưởng Cassim qua đời vì bệnh. | `voice/T087_narrator_sc05.wav` | Trầm, thông cảm; Morgiana xuất hiện rõ vai trò |
| `T088` | `SC-05` | Narrator | Một đám tang diễn ra trước mắt cả khu phố mà không ai biết chuyện trong rừng. | `voice/T088_narrator_sc05.wav` | Trầm, thông cảm; Morgiana xuất hiện rõ vai trò |
| `T089` | `SC-05` | Narrator | Theo bản truyện xưa, Ali Baba sau đó cưới góa phụ của anh trai và chuyển đến nhà Cassim. | `voice/T089_narrator_sc05.wav` | Trầm, thông cảm; Morgiana xuất hiện rõ vai trò |
| `T090` | `SC-05` | Narrator | Tưởng mọi chuyện đã khép lại. | `voice/T090_narrator_sc05.wav` | Nhẹ đi rồi tăng căng thẳng; nhấn bí mật chưa chấm dứt |
| `T091` | `SC-05` | Narrator | Nhưng khi băng cướp quay về hang, thi thể Cassim đã biến mất. | `voice/T091_narrator_sc05.wav` | Nhẹ đi rồi tăng căng thẳng; nhấn bí mật chưa chấm dứt |
| `T092` | `SC-05` | Narrator | Chúng biết còn một người nữa giữ bí mật. | `voice/T092_narrator_sc05.wav` | Nhẹ đi rồi tăng căng thẳng; nhấn bí mật chưa chấm dứt |
| `T093` | `SC-06` | Narrator | Một tên cướp vào thành dò hỏi. | `voice/T093_narrator_sc06.wav` | Tò mò, quan sát, không nói trước mẹo, liền mạch |
| `T094` | `SC-06` | Narrator | Hắn gặp người thợ giày Baba Mustapha, người đang khá hào hứng flex tay nghề khác thường của mình. | `voice/T094_narrator_sc06.wav` | Hóm hỉnh về tật khoe tay nghề, không nhắc cái chết kiểu hài |
| `T095` | `SC-06` | Narrator | Được trả tiền, người thợ dẫn hắn lần lại đường đến nhà; hắn đánh một dấu phấn lên cửa. | `voice/T095_narrator_sc06.wav` | Tò mò, quan sát, không nói trước mẹo, liền mạch |
| `T096` | `SC-06` | Narrator | Morgiana bước ra ngoài và trông thấy dấu phấn. | `voice/T096_narrator_sc06.wav` | Tò mò, quan sát, không nói trước mẹo, liền mạch |
| `T097` | `SC-06` | Narrator | Cô không biết ai để lại, càng không biết để làm gì. | `voice/T097_narrator_sc06.wav` | Tò mò, quan sát, không nói trước mẹo, liền mạch |
| `T098` | `SC-06` | Narrator | Nói thật, ai tự nhiên thấy cửa nhà mình có dấu lạ mà chẳng hơi rén? | `voice/T098_narrator_sc06.wav` | Xưng như người kể đặt mình vào tình huống; câu hỏi đời thường |
| `T099` | `SC-06` | Narrator | Morgiana lấy phấn, đi dọc khu phố. | `voice/T099_narrator_sc06.wav` | Dí dỏm kín; nhịp chỉ cửa tăng dần; dừng ngay trước reveal cả phố |
| `T100` | `SC-06` | Narrator | Khi dẫn thủ lĩnh tới, tên cướp chỉ tay về phía một cánh cửa. | `voice/T100_narrator_sc06.wav` | Tự tin lúc đầu; tăng nhịp qua T101–102 |
| `T101` | `SC-06` | Narrator | Rồi nhìn sang cánh thứ hai. | `voice/T101_narrator_sc06.wav` | Do dự, nhìn sang cửa khác |
| `T102` | `SC-06` | Narrator | Ơ, cánh bên kia cũng có. | `voice/T102_narrator_sc06.wav` | Ơ nhỏ, ngạc nhiên, narrator tái hiện tình huống |
| `T103` | `SC-06` | Narrator | Cả dãy cửa đều có dấu giống nhau; Morgiana vừa cho cả khu phố mặc đồng phục. | `voice/T103_narrator_sc06.wav` | Punchline cả phố giống đồng phục; giữ nhịp khô |
| `T104` | `SC-06` | Narrator | Tên do thám bị giết vì thất bại. | `voice/T104_narrator_sc06.wav` | Tắt hài, mô tả kết cục gián tiếp |
| `T105` | `SC-06` | Narrator | Một tên khác thử đánh dấu bằng màu khác. | `voice/T105_narrator_sc06.wav` | Trở lại nguy hiểm; không hài ở cái chết, chốt mở cửa |
| `T106` | `SC-06` | Narrator | Morgiana nhìn thấy và cho cả phố đổi màu theo. | `voice/T106_narrator_sc06.wav` | Mỉa mai kín ở chi tiết cả phố đổi màu |
| `T107` | `SC-06` | Narrator | Lần thứ hai cũng thất bại, kẻ do thám thứ hai mất mạng. | `voice/T107_narrator_sc06.wav` | Trở lại cảnh nghiêm, không châm chọc cái chết |
| `T108` | `SC-06` | Narrator | Lần thứ ba, thủ lĩnh đích thân tìm đến rồi ghi nhớ ngôi nhà. | `voice/T108_narrator_sc06.wav` | Trở lại nguy hiểm; không hài ở cái chết, chốt mở cửa |
| `T109` | `SC-06` | Narrator | Lần này, chính Ali Baba còn mở cửa mời hắn vào cơ. | `voice/T109_narrator_sc06.wav` | Mỉa mai nhẹ rồi chốt suspense |
| `T110` | `SC-07` | Narrator | Trở lại với vị khách và đoàn la ở đầu câu chuyện. | `voice/T110_narrator_sc07.wav` | Trở lại hook nhưng mở rộng bối cảnh; nhỏ dần theo đèn tắt |
| `T111` | `SC-07` | Narrator | Ali Baba nhiệt tình đón vào, cho xếp hàng hóa ngoài sân. | `voice/T111_narrator_sc07.wav` | Trở lại hook nhưng mở rộng bối cảnh; nhỏ dần theo đèn tắt |
| `T112` | `SC-07` | Narrator | Khách dùng bữa, rồi những người trong nhà lần lượt đi nghỉ. | `voice/T112_narrator_sc07.wav` | Trở lại hook nhưng mở rộng bối cảnh; nhỏ dần theo đèn tắt |
| `T113` | `SC-07` | Narrator | Trong bếp, Morgiana vẫn còn việc phải làm. | `voice/T113_narrator_sc07.wav` | Trở lại hook nhưng mở rộng bối cảnh; nhỏ dần theo đèn tắt |
| `T114` | `SC-07` | Narrator | Ngọn đèn tắt mà dầu trong nhà cũng đã cạn. | `voice/T114_narrator_sc07.wav` | Trở lại hook nhưng mở rộng bối cảnh; nhỏ dần theo đèn tắt |
| `T115` | `SC-07` | Narrator | Morgiana mang bình xuống sân lấy thêm dầu. | `voice/T115_narrator_sc07.wav` | Trở lại hook nhưng mở rộng bối cảnh; nhỏ dần theo đèn tắt |
| `T116` | `SC-07` | Narrator | Từ chiếc chum gần nhất, tiếng thì thầm lại vang lên: | `voice/T116_narrator_sc07.wav` | Trở lại hook nhưng mở rộng bối cảnh; nhỏ dần theo đèn tắt |
| `T117` | `SC-07` | Narrator / Giọng trong chum | Đã đến lúc chưa? | `voice/T117_thoai_sc07.wav` | Thì thầm đúng âm sắc T005, tái hiện cùng tình huống |
| `T118` | `SC-07` | Narrator | Morgiana đứng sững. | `voice/T118_narrator_sc07.wav` | Bất ngờ nhưng kiểm soát, nối câu thành phản ứng |
| `T119` | `SC-07` | Narrator | Cô hiểu kẻ trong chum đã nhận nhầm mình. | `voice/T119_narrator_sc07.wav` | Bất ngờ nhưng kiểm soát, nối câu thành phản ứng |
| `T120` | `SC-07` | Narrator | Hắn đang chờ hiệu lệnh của đồng bọn. | `voice/T120_narrator_sc07.wav` | Bất ngờ nhưng kiểm soát, nối câu thành phản ứng |
| `T121` | `SC-07` | Narrator | Cô trả lời thật khẽ: | `voice/T121_narrator_sc07.wav` | Bất ngờ nhưng kiểm soát, nối câu thành phản ứng |
| `T122` | `SC-07` | Narrator / Morgiana | Chưa. | `voice/T122_thoai_sc07.wav` | Khẽ, giả vẻ bình tĩnh như người ra lệnh; ngắn |
| `T123` | `SC-07` | Narrator | Từ chiếc chum kế bên lại một giọng nói. | `voice/T123_narrator_sc07.wav` | Đi từ một giọng đến nhiều giọng; reveal 37 chum và thân phận khách |
| `T124` | `SC-07` | Narrator | Rồi những giọng khác. | `voice/T124_narrator_sc07.wav` | Đi từ một giọng đến nhiều giọng; reveal 37 chum và thân phận khách |
| `T125` | `SC-07` | Narrator | Một chum dầu, ba mươi bảy chum có người, đúng là đơn hàng chẳng ai muốn nhận. | `voice/T125_narrator_sc07.wav` | Reveal rõ số lượng, aside đơn hàng; không cười quá đà |
| `T126` | `SC-07` | Narrator | Ali Baba vừa mời cả trùm cuối vào ngủ chung mái nhà. | `voice/T126_narrator_sc07.wav` | Trùm cuối — giọng ngạc nhiên pha lo; chuyển nghiêm ngay |
| `T127` | `SC-07` | Narrator | Morgiana dùng dầu nóng chống lại những kẻ đang ẩn náu. | `voice/T127_narrator_sc07.wav` | Nghiêm, tiết chế, không hài |
| `T128` | `SC-07` | Narrator | Cả ba mươi bảy tên cướp đều chết. | `voice/T128_narrator_sc07.wav` | Nói trung tính, không khoái trá |
| `T129` | `SC-07` | Narrator | Không còn ai đáp lại, thủ lĩnh biết kế hoạch đã thất bại và bỏ trốn. | `voice/T129_narrator_sc07.wav` | Căng vừa, rõ việc thủ lĩnh trốn |
| `T130` | `SC-07` | Narrator | Sáng hôm sau, Morgiana kể lại với Ali Baba những gì xảy ra trong lúc anh ngủ. | `voice/T130_narrator_sc07.wav` | Nhẹ nhõm rồi khép bằng nguy cơ chưa hết |
| `T131` | `SC-07` | Narrator | Anh cứ tưởng mình chỉ đón một thương nhân qua đường. | `voice/T131_narrator_sc07.wav` | Nhẹ nhõm rồi khép bằng nguy cơ chưa hết |
| `T132` | `SC-07` | Narrator | Để đền đáp, Ali Baba trả tự do cho cô. | `voice/T132_narrator_sc07.wav` | Trang trọng, ghi nhận tự do, không pha meme |
| `T133` | `SC-07` | Narrator | Tới đây mới thấy ai là người thực sự gánh team trong cái nhà này. | `voice/T133_narrator_sc07.wav` | Lời bình sau khi hậu quả đã được kể; gánh team tự nhiên |
| `T134` | `SC-07` | Narrator | Tiếc là trùm cuối vẫn chưa chịu bỏ cuộc. | `voice/T134_narrator_sc07.wav` | Hạ giọng, trùm cuối chưa bỏ cuộc; không game hóa bạo lực |
| `T135` | `SC-08` | Narrator | Trong thành xuất hiện một người buôn vải lấy tên Cogia Houssain. | `voice/T135_narrator_sc08.wav` | Ấm, tự nhiên như bạn làm ăn; lạ nhẹ ở không ăn muối |
| `T136` | `SC-08` | Narrator | Ông ta tỏ ra hào phóng, chẳng mấy chốc đã kết thân với con trai Ali Baba. | `voice/T136_narrator_sc08.wav` | Ấm, tự nhiên như bạn làm ăn; lạ nhẹ ở không ăn muối |
| `T137` | `SC-08` | Narrator | Một hôm, Ali Baba mời người bạn mới đến dùng bữa. | `voice/T137_narrator_sc08.wav` | Ấm, tự nhiên như bạn làm ăn; lạ nhẹ ở không ăn muối |
| `T138` | `SC-08` | Narrator | Vị khách chỉ có một yêu cầu hơi lạ: tuyệt đối không ăn món có muối. | `voice/T138_narrator_sc08.wav` | Ấm, tự nhiên như bạn làm ăn; lạ nhẹ ở không ăn muối |
| `T139` | `SC-08` | Narrator | Ali Baba nhiệt tình chiều khách. | `voice/T139_narrator_sc08.wav` | Duyên nhẹ của việc nấu lại; chuyển sang tò mò |
| `T140` | `SC-08` | Narrator | Anh bảo Morgiana nấu lại vài món. | `voice/T140_narrator_sc08.wav` | Duyên nhẹ của việc nấu lại; chuyển sang tò mò |
| `T141` | `SC-08` | Narrator | Bữa tối đã gần dọn xong, vậy mà phút chót lại phát sinh yêu cầu đổi thực đơn. | `voice/T141_narrator_sc08.wav` | Nhịp đời thường, bất tiện thêm việc bếp |
| `T142` | `SC-08` | Narrator | Ai từng nấu cơm cho cả nhà chắc hiểu vì sao cô muốn ra xem mặt vị khách này. | `voice/T142_narrator_sc08.wav` | Đồng cảm vui với người nấu; không giễu nhân vật |
| `T143` | `SC-08` | Narrator | Và khi bưng thức ăn lên, cô nhận ra khuôn mặt quen thuộc. | `voice/T143_narrator_sc08.wav` | Nhận diện dần; hạ giọng ở chi tiết dao |
| `T144` | `SC-08` | Narrator | Hóa ra người buôn dầu đã đổi skin thành người buôn vải. | `voice/T144_narrator_sc08.wav` | Nhận mặt rồi deadpan đổi skin, không khoe từ trend |
| `T145` | `SC-08` | Narrator | Trong thế giới của câu chuyện, cùng ăn muối với chủ nhà là dấu hiệu của sự ràng buộc giữa chủ và khách. | `voice/T145_narrator_sc08.wav` | Nhận diện dần; hạ giọng ở chi tiết dao |
| `T146` | `SC-08` | Narrator | Đến đây, chuyện kiêng muối không còn là chuyện khẩu vị nữa. | `voice/T146_narrator_sc08.wav` | Giảm đùa, nhấn không phải khẩu vị |
| `T147` | `SC-08` | Narrator | Cô còn thấy một con dao giấu dưới áo hắn. | `voice/T147_narrator_sc08.wav` | Nhận diện dần; hạ giọng ở chi tiết dao |
| `T148` | `SC-08` | Narrator | Hai cha con Ali Baba vẫn vui vẻ tiếp khách, không biết người trước mặt mình là ai. | `voice/T148_narrator_sc08.wav` | Giữ nhịp bữa tối và trống; không báo trước đòn kết |
| `T149` | `SC-08` | Narrator | Trong bếp, Morgiana và một người phục dịch tên Abdalla chuẩn bị màn biểu diễn. | `voice/T149_narrator_sc08.wav` | Giữ nhịp bữa tối và trống; không báo trước đòn kết |
| `T150` | `SC-08` | Narrator | Tiếng nhạc nổi lên. | `voice/T150_narrator_sc08.wav` | Giữ nhịp bữa tối và trống; không báo trước đòn kết |
| `T151` | `SC-08` | Narrator | Morgiana cầm dao múa theo nhịp trống. | `voice/T151_narrator_sc08.wav` | Giữ nhịp bữa tối và trống; không báo trước đòn kết |
| `T152` | `SC-08` | Narrator | Vị khách tưởng đây chỉ là một phần của cuộc vui. | `voice/T152_narrator_sc08.wav` | Giữ nhịp bữa tối và trống; không báo trước đòn kết |
| `T153` | `SC-08` | Narrator | Bất chợt, tiếng trống ngừng lại. | `voice/T153_narrator_sc08.wav` | Dừng, rất gọn; để trống âm thanh |
| `T154` | `SC-08` | Narrator | Tên thủ lĩnh ngã xuống. | `voice/T154_narrator_sc08.wav` | Trầm, tiết chế, không joke |
| `T155` | `SC-08` | Narrator | Ali Baba hoảng hốt. | `voice/T155_narrator_sc08.wav` | Trống dừng, ngắn, kinh ngạc; nối giải thích qua phản ứng |
| `T156` | `SC-08` | Narrator | Anh tưởng Morgiana vừa giết một vị khách vô tội. | `voice/T156_narrator_sc08.wav` | Trống dừng, ngắn, kinh ngạc; nối giải thích qua phản ứng |
| `T157` | `SC-08` | Narrator | Chỉ khi cô cho thấy con dao giấu dưới áo hắn và nhắc lại đêm ở sân nhà, anh mới hiểu. | `voice/T157_narrator_sc08.wav` | Trống dừng, ngắn, kinh ngạc; nối giải thích qua phản ứng |
| `T158` | `SC-08` | Narrator | Ali Baba khá có duyên với kho vàng, nhưng khoản chọn khách thì theo tôi đúng là cần xem lại. | `voice/T158_narrator_sc08.wav` | Góc nhìn narrator về chọn khách; chỉ nói sau khi thân phận thật rõ |
| `T159` | `SC-08` | Narrator | Hai lần đều là Morgiana nhìn ra vấn đề trước mọi người. | `voice/T159_narrator_sc08.wav` | Xác nhận vai trò Morgiana ấm và thật; không tung hô bạo lực |
| `T160` | `SC-08` | Narrator | Theo bản truyện xưa, con trai Ali Baba đồng ý lấy Morgiana. | `voice/T160_narrator_sc08.wav` | Lắng; phản chiếu hai lần mở cửa, hậu truyện rõ ràng |
| `T161` | `SC-08` | Narrator | Một năm sau, Ali Baba mới dám trở lại hang. | `voice/T161_narrator_sc08.wav` | Lắng; phản chiếu hai lần mở cửa, hậu truyện rõ ràng |
| `T162` | `SC-08` | Narrator | Kho báu vẫn còn, và bí mật được truyền cho con cháu. | `voice/T162_narrator_sc08.wav` | Lắng; phản chiếu hai lần mở cửa, hậu truyện rõ ràng |
| `T163` | `SC-08` | Narrator | Nếu chỉ quan tâm kho vàng thì đây là một cái kết có hậu rồi. | `voice/T163_narrator_sc08.wav` | Lắng, bình luận cái kết có hậu nếu chỉ nhìn kho vàng |
| `T164` | `SC-08` | Narrator | Nhưng tôi còn một thắc mắc: tại sao truyện lại mang tên Ali Baba? | `voice/T164_narrator_sc08.wav` | Tự hỏi có lý do; mở mạch đi tìm nguồn |
| `T165` | `SC-09` | Narrator | Các bạn thử tính xem, ai đã cứu cả gia đình này? | `voice/T165_narrator_sc09.wav` | Rủ người nghe tự cộng, giọng cuộc trò chuyện |
| `T166` | `SC-09` | Narrator | Ali Baba tìm được hang, còn Morgiana xử lý gần hết những rắc rối kéo theo. | `voice/T166_narrator_sc09.wav` | Rõ hai vế đối lập, hóm hỉnh vừa đủ |
| `T167` | `SC-09` | Narrator | Nếu đây là bài tập nhóm, Morgiana làm gần hết bài còn Ali Baba được đứng tên đầu tiên. | `voice/T167_narrator_sc09.wav` | Nhận định cá nhân qua ví von bài tập nhóm; giữ chất deadpan |
| `T168` | `SC-09` | Narrator | Và plot twist thú vị là tên cô từng nằm ngay trong nhan đề câu chuyện. | `voice/T168_narrator_sc09.wav` | Hào hứng thật vì phát hiện nhan đề; plot twist đọc liền tự nhiên |
| `T169` | `SC-09` | Narrator | Ngày hai mươi bảy tháng năm, năm một nghìn bảy trăm lẻ chín, tại Paris, Antoine Galland ghi lại câu chuyện do Hanna Diyab, một người trẻ từ Aleppo, kể. | `voice/T169_narrator_sc09.wav` | Rõ tên, năm, địa danh; trầm mà không đọc như niên biểu |
| `T170` | `SC-09` | Narrator | Phần mở đầu nhan đề ấy nói về sự nhanh trí của Morgiana. | `voice/T170_narrator_sc09.wav` | Rõ tên, năm, địa danh; trầm mà không đọc như niên biểu |
| `T171` | `SC-09` | Narrator | Năm một nghìn bảy trăm mười bảy, truyện xuất hiện trong tập mười một của bộ Nghìn lẻ một đêm bằng tiếng Pháp của Galland. | `voice/T171_narrator_sc09.wav` | Rõ tên, năm, địa danh; trầm mà không đọc như niên biểu |
| `T172` | `SC-09` | Narrator | Chưa có bản thảo tiếng Ả Rập nào chứa trọn truyện được xác nhận là có trước lần kể này. | `voice/T172_narrator_sc09.wav` | Rõ tên, năm, địa danh; trầm mà không đọc như niên biểu |
| `T173` | `SC-09` | Narrator | Năm một nghìn chín trăm mười, giới nghiên cứu công bố một bản tiếng Ả Rập từ thư viện Bodleian ở Oxford. | `voice/T173_narrator_sc09.wav` | Rõ tên, năm, địa danh; trầm mà không đọc như niên biểu |
| `T174` | `SC-09` | Narrator | Thoạt đầu người ta hy vọng đó là nguồn độc lập, nhưng Muhsin Mahdi về sau cho rằng nó dựa trên bản tiếng Pháp. | `voice/T174_narrator_sc09.wav` | Rõ tên, năm, địa danh; trầm mà không đọc như niên biểu |
| `T175` | `SC-09` | Narrator | Nhưng chưa tìm thấy bằng chứng không có nghĩa truyện chưa từng tồn tại. | `voice/T175_narrator_sc09.wav` | Nghiêm, nói rõ giới hạn chứng cứ |
| `T176` | `SC-09` | Narrator | Năm ấy chỉ là mốc sớm nhất hiện có ghi chép về lần kể. | `voice/T176_narrator_sc09.wav` | Khách quan, không dài giọng |
| `T177` | `SC-09` | Narrator | Diyab có thể đã nghe một câu chuyện có trước mình. | `voice/T177_narrator_sc09.wav` | Điềm tĩnh, phân biệt bằng chứng và giả thuyết; liền mạch |
| `T178` | `SC-09` | Narrator | Ông cũng có thể đã góp thêm những chi tiết của riêng mình. | `voice/T178_narrator_sc09.wav` | Điềm tĩnh, phân biệt bằng chứng và giả thuyết; liền mạch |
| `T179` | `SC-09` | Narrator | Còn Galland chuyển lời kể đó thành văn bản tiếng Pháp. | `voice/T179_narrator_sc09.wav` | Điềm tĩnh, phân biệt bằng chứng và giả thuyết; liền mạch |
| `T180` | `SC-09` | Narrator | Đến nay ta vẫn chưa tách được công lao của từng người. | `voice/T180_narrator_sc09.wav` | Ghi nhận giới hạn, không phán chắc |
| `T181` | `SC-09` | Narrator | Với tôi, đã nhắc tới Galland thì Hanna Diyab cũng xứng đáng có tên trong phần ghi công. | `voice/T181_narrator_sc09.wav` | Chân thành, có ý kiến riêng |
| `T182` | `SC-09` | Narrator | Nếu được đặt lại tên truyện, bạn vote cho Ali Baba hay Morgiana? | `voice/T182_narrator_sc09.wav` | Thân mật, mời vote như hỏi ý kiến bạn, không CTA gào |

---

## 4. Khối TTS CLEAN theo Cảnh (fallback / văn bản chuẩn, T001..T182)

### `SC-01` (`00:00–01:01` · `132` tiếng · dự kiến / chờ scratch VO) — Vị khách đến vào buổi tối
- **Chỉ dẫn giọng AI / Diễn xuất:** Bí ẩn, T007 bật nhẹ phản ứng meme của người kể rồi tiếp tục mạch; không đọc thành quảng cáo.
- **Âm thanh nền đi kèm:** Gieo bí ẩn qua bước chân và tiếng trong chum; T007 nói như phản ứng thật với cảnh, hơi deadpan, rồi nối T008. Không làm sound effect át lời.

**`T001`** (Narrator) -> `voice/T001_narrator_sc01.wav` *(`Nhanh vừa, bí ẩn; tựa một cảnh đã xảy ra, không lê thê`)*
```text
Một người buôn dầu gõ cửa xin ngủ nhờ.
```

**`T002`** (Narrator) -> `voice/T002_narrator_sc01.wav` *(`Nhanh vừa, bí ẩn; tựa một cảnh đã xảy ra, không lê thê`)*
```text
Chủ nhà mở cửa, cho đoàn la chở ba mươi tám chiếc chum vào sân.
```

**`T003`** (Narrator) -> `voice/T003_narrator_sc01.wav` *(`Nhanh vừa, bí ẩn; tựa một cảnh đã xảy ra, không lê thê`)*
```text
Đêm xuống, một cô gái ra sân lấy dầu.
```

**`T004`** (Narrator) -> `voice/T004_narrator_sc01.wav` *(`Nhanh vừa, bí ẩn; tựa một cảnh đã xảy ra, không lê thê`)*
```text
Từ chiếc chum gần nhất, bỗng có tiếng người thì thầm:
```

**`T005`** (Thoại ngắn — K1 Narrator / K2 Giọng trong chum) -> `voice/T005_thoai_sc01.wav` *(`Thì thầm gần và gấp; nối âm sắc với T117`)*
```text
Đã đến lúc chưa?
```

**`T006`** (Narrator) -> `voice/T006_narrator_sc01.wav` *(`Ngạc nhiên bị nén; không ngắt thứ tự phản ứng`)*
```text
Cô đứng sững.
```

**`T007`** (Narrator) -> `voice/T007_narrator_sc01.wav` *(`Narrator aside — hơi ngạc nhiên, nói như chợt bình luận; nhẹ, không gào`)*
```text
Chum dầu mà biết nói thì chuyến này hơi sai sai rồi.
```

**`T008`** (Narrator) -> `voice/T008_narrator_sc01.wav` *(`Ngạc nhiên bị nén; không ngắt thứ tự phản ứng`)*
```text
Ali Baba không biết mình vừa đón ai vào nhà.
```

**`T009`** (Narrator) -> `voice/T009_narrator_sc01.wav` *(`Hào hứng thân mật, nhấn câu thần chú quen thuộc`)*
```text
Vâng, đây chính là truyện có câu thần chú huyền thoại: Vừng ơi, mở ra!
```

**`T010`** (Narrator) -> `voice/T010_narrator_sc01.wav` *(`Giọng mời gọi, hơi nháy mắt bằng ngữ điệu`)*
```text
Nhưng tin tôi đi, kho vàng chưa phải thứ rắc rối nhất trong truyện này.
```

**`T011`** (Narrator) -> `voice/T011_narrator_sc01.wav` *(`Trò chuyện, hứa lớp khám phá chứ không dạy lịch sử`)*
```text
Đến cuối, ta còn lật lại hồ sơ xem ai đã kể câu chuyện ấy.
```

**`T012`** (Narrator) -> `voice/T012_narrator_sc01.wav` *(`Ấm và rõ lời hứa; chuyển sang giọng kể cổ`)*
```text
Hãy trở về một thành phố ở Ba Tư, nơi có hai anh em.
```

### `SC-02` (`01:01–02:02` · `139` tiếng · dự kiến / chờ scratch VO) — Hai anh em, hai số phận
- **Chỉ dẫn giọng AI / Diễn xuất:** Tương phản hai anh em bằng sự trớ trêu thường ngày; gần gũi người đi làm.
- **Âm thanh nền đi kèm:** Nhịp đời thường; T014, T018–019 và T021 có nụ cười trong giọng. Nhạc/sound vẫn thuộc thế giới truyện, vó ngựa kéo cảnh 3.

**`T013`** (Narrator) -> `voice/T013_narrator_sc02.wav` *(`Bình thản, đối lập hai số phận qua chi tiết`)*
```text
Cha mất, Cassim và Ali Baba chia nhau một gia sản không đáng là bao.
```

**`T014`** (Narrator) -> `voice/T014_narrator_sc02.wav` *(`Deadpan nhẹ ở vận may chia thiên vị; không lên lớp`)*
```text
Gia sản chia đều, còn vận may thì hình như chia hơi thiên vị.
```

**`T015`** (Narrator) -> `voice/T015_narrator_sc02.wav` *(`Bình thản, đối lập hai số phận qua chi tiết`)*
```text
Cassim cưới một góa phụ giàu có, tiếp quản việc buôn bán, có cửa hàng và người phục dịch.
```

**`T016`** (Narrator) -> `voice/T016_narrator_sc02.wav` *(`Bình thản, đối lập hai số phận qua chi tiết`)*
```text
Ali Baba cưới một người phụ nữ cũng nghèo như mình.
```

**`T017`** (Narrator) -> `voice/T017_narrator_sc02.wav` *(`Bình thản, đối lập hai số phận qua chi tiết`)*
```text
Anh có ba con lừa, sống bằng nghề đốn củi.
```

**`T018`** (Narrator) -> `voice/T018_narrator_sc02.wav` *(`Nói thẳng, vừa đủ tạo cặp đối lập với T019`)*
```text
Một người sáng ra đếm tiền.
```

**`T019`** (Narrator) -> `voice/T019_narrator_sc02.wav` *(`Ngắt rất nhẹ trước bó củi; kiểu kể hóm hỉnh`)*
```text
Người kia sáng ra đếm xem hôm nay chặt được bao nhiêu bó củi.
```

**`T020`** (Narrator) -> `voice/T020_narrator_sc02.wav` *(`Bình thản, đối lập hai số phận qua chi tiết`)*
```text
Từ ngày giàu lên, Cassim hầu như chẳng còn coi Ali Baba là em mình.
```

**`T021`** (Narrator) -> `voice/T021_narrator_sc02.wav` *(`Giọng cà khịa gần gũi với người đi làm; không la`)*
```text
Thế mà hôm nay Ali Baba sắp có màn đổi đời khiến hội đi làm thuê nghe xong chỉ biết ao ước.
```

**`T022`** (Narrator) -> `voice/T022_narrator_sc02.wav` *(`Nâng nhẹ sức tò mò; câu sau kéo sang Cảnh 3`)*
```text
Hôm ấy, khi đang gom củi, anh nghe tiếng vó ngựa dồn dập.
```

### `SC-03` (`02:02–03:58` · `264` tiếng · dự kiến / chờ scratch VO) — Thứ đáng giá hơn cả vàng
- **Chỉ dẫn giọng AI / Diễn xuất:** Kỳ ảo kết hợp running joke bảo mật, khóa/mật khẩu; giữ chất vật lý cửa đá và kỳ thú kho báu.
- **Âm thanh nền đi kèm:** Cửa đá và khoảng lặng; T038–T040 chuyển từ hồi hộp sang bình luận bảo mật. T043 nói đùa như chuyện công sở, trở lại lời kể T044–045.

**`T023`** (Narrator) -> `voice/T023_narrator_sc03.wav` *(`Thấp giọng, quan sát từ tán cây; tăng sự chờ đợi`)*
```text
Sợ bị phát hiện, Ali Baba trèo lên một cây lớn, nấp sau tán lá.
```

**`T024`** (Narrator) -> `voice/T024_narrator_sc03.wav` *(`Thấp giọng, quan sát từ tán cây; tăng sự chờ đợi`)*
```text
Đoàn kỵ sĩ dừng lại gần đó.
```

**`T025`** (Narrator) -> `voice/T025_narrator_sc03.wav` *(`Đếm thật, rồi aside hóm hỉnh; nhỏ giọng vì đang nấp`)*
```text
Anh đếm được bốn mươi người, một quân số đủ để anh quyết định không thắc mắc thành tiếng.
```

**`T026`** (Narrator) -> `voice/T026_narrator_sc03.wav` *(`Thấp giọng, quan sát từ tán cây; tăng sự chờ đợi`)*
```text
Túi nào túi nấy nặng trịch, mà điểm hẹn lại là một vách núi.
```

**`T027`** (Narrator) -> `voice/T027_narrator_sc03.wav` *(`Thấp giọng, quan sát từ tán cây; tăng sự chờ đợi`)*
```text
Họ buộc ngựa rồi tiến về phía vách núi.
```

**`T028`** (Narrator) -> `voice/T028_narrator_sc03.wav` *(`Thấp giọng, quan sát từ tán cây; tăng sự chờ đợi`)*
```text
Người dẫn đầu vạch bụi cây trước vách đá và cất tiếng:
```

**`T029`** (Thoại ngắn — K1 Narrator / K2 Thủ lĩnh) -> `voice/T029_thoai_sc03.wav` *(`Thần chú rõ, bình thản mà có uy`)*
```text
Vừng ơi, mở ra!
```

**`T030`** (Narrator) -> `voice/T030_narrator_sc03.wav` *(`Ngạc nhiên rồi nén nhịp; để cửa đá có khoảng thở`)*
```text
Một cánh cửa mở ra giữa vách đá.
```

**`T031`** (Narrator) -> `voice/T031_narrator_sc03.wav` *(`Ngạc nhiên rồi nén nhịp; để cửa đá có khoảng thở`)*
```text
Từng người biến mất vào trong.
```

**`T032`** (Narrator) -> `voice/T032_narrator_sc03.wav` *(`Ngạc nhiên rồi nén nhịp; để cửa đá có khoảng thở`)*
```text
Đóng lại cái là vách núi trông như chưa từng có cửa.
```

**`T033`** (Narrator) -> `voice/T033_narrator_sc03.wav` *(`Ngạc nhiên rồi nén nhịp; để cửa đá có khoảng thở`)*
```text
Ali Baba nín thở chờ đến khi họ trở ra.
```

**`T034`** (Narrator) -> `voice/T034_narrator_sc03.wav` *(`Ngạc nhiên rồi nén nhịp; để cửa đá có khoảng thở`)*
```text
Tên thủ lĩnh nói:
```

**`T035`** (Thoại ngắn — K1 Narrator / K2 Thủ lĩnh) -> `voice/T035_thoai_sc03.wav` *(`Cùng âm sắc giọng thủ lĩnh với T029; chắc, gọn`)*
```text
Vừng ơi, đóng lại!
```

**`T036`** (Narrator) -> `voice/T036_narrator_sc03.wav` *(`Từ dè chừng sang tò mò; T039–040 nối ý, không gào`)*
```text
Tiếng vó ngựa xa dần.
```

**`T037`** (Narrator) -> `voice/T037_narrator_sc03.wav` *(`Từ dè chừng sang tò mò; T039–040 nối ý, không gào`)*
```text
Ali Baba trèo xuống.
```

**`T038`** (Narrator) -> `voice/T038_narrator_sc03.wav` *(`Tò mò thực sự, chuyển sang câu hỏi bảo mật rất đời thường`)*
```text
Mật khẩu thì nghe được rồi, nhưng cái hang có xác thực hai lớp không nhỉ?
```

**`T039`** (Narrator) -> `voice/T039_narrator_sc03.wav` *(`Từ dè chừng sang tò mò; T039–040 nối ý, không gào`)*
```text
Anh thử lặp lại câu thần chú.
```

**`T040`** (Narrator) -> `voice/T040_narrator_sc03.wav` *(`Deadpan nhận xét hệ thống bảo mật sau khi cửa mở; quay lại kỳ ảo`)*
```text
Cửa mở thật; tôi chấm năm sao trải nghiệm người dùng, một sao bảo mật.
```

**`T041`** (Narrator) -> `voice/T041_narrator_sc03.wav` *(`Thích thú trước kho báu; nụ cười nhẹ ở chi tiết lưng lừa`)*
```text
Ánh sáng lọt qua một lỗ thông bên trên, soi những đống vàng bạc, những cuộn vải quý, những túi tiền mà băng cướp tích cóp qua nhiều năm.
```

**`T042`** (Narrator) -> `voice/T042_narrator_sc03.wav` *(`Thích thú trước kho báu; nụ cười nhẹ ở chi tiết lưng lừa`)*
```text
Anh lấy vừa sức ba con lừa, phủ củi lên vàng rồi đóng cửa hang.
```

**`T043`** (Narrator) -> `voice/T043_narrator_sc03.wav` *(`Punchline người đi làm và ba con lừa tăng ca; hạ giọng ở cuối`)*
```text
Sáng đi đốn củi, chiều đã có tiền nghỉ hưu sớm; riêng ba con lừa thì hôm ấy tăng ca.
```

**`T044`** (Narrator) -> `voice/T044_narrator_sc03.wav` *(`Hạ cười, gài mật khẩu quý hơn vàng`)*
```text
Thứ hời nhất không phải mấy túi vàng, mà là mật khẩu của cả kho.
```

**`T045`** (Narrator) -> `voice/T045_narrator_sc03.wav` *(`Mỉa mai kín, gài đồng tiền sang cảnh sau`)*
```text
Anh chỉ không ngờ một đồng tiền duy nhất sắp làm lộ cả hai.
```

### `SC-04` (`03:58–05:35` · `219` tiếng · dự kiến / chờ scratch VO) — Món đồ mượn của người chị dâu
- **Chỉ dẫn giọng AI / Diễn xuất:** Deadpan ở chuyện kế toán, hóng chuyện và một đồng tiền; khâu vận chuyển gài mật khẩu.
- **Âm thanh nền đi kèm:** Đồng tiền chạm nhau, dụng cụ đong; T048, T050, T052 nói vui; im nhẹ trước reveal T056 rồi chốt T057 deadpan. T061–064 gài joke mật khẩu.

**`T046`** (Narrator) -> `voice/T046_narrator_sc04.wav` *(`Đời thường, duyên nhẹ; nhấn đối lập đếm/đong`)*
```text
Ali Baba đóng cửa, trút vàng xuống trước mặt vợ.
```

**`T047`** (Narrator) -> `voice/T047_narrator_sc04.wav` *(`Đời thường, duyên nhẹ; nhấn đối lập đếm/đong`)*
```text
Hai người bắt đầu đếm.
```

**`T048`** (Narrator) -> `voice/T048_narrator_sc04.wav` *(`Aside kế toán, mỉa mai nhẹ; nối ý câu đếm vàng`)*
```text
Cứ đếm thủ công kiểu này chắc phải mở hẳn một phòng kế toán.
```

**`T049`** (Narrator) -> `voice/T049_narrator_sc04.wav` *(`Đời thường, duyên nhẹ; nhấn đối lập đếm/đong`)*
```text
Anh muốn chôn tiền cho kín.
```

**`T050`** (Narrator) -> `voice/T050_narrator_sc04.wav` *(`Giọng bình vui về số dư, không làm giọng bà vợ lố`)*
```text
Còn vợ anh muốn biết số dư tài khoản nhà mình lên tới đâu rồi.
```

**`T051`** (Narrator) -> `voice/T051_narrator_sc04.wav` *(`Đời thường, duyên nhẹ; nhấn đối lập đếm/đong`)*
```text
Bà sang nhà Cassim mượn một cái đấu, thứ dùng để đong thóc gạo.
```

**`T052`** (Narrator) -> `voice/T052_narrator_sc04.wav` *(`Hóm hỉnh như thấy bạn mình hóng chuyện, chỉ nhấn nhẹ`)*
```text
Nghe vậy, chị dâu bật ngay chế độ hóng chuyện.
```

**`T053`** (Narrator) -> `voice/T053_narrator_sc04.wav` *(`Đời thường, duyên nhẹ; nhấn đối lập đếm/đong`)*
```text
Nhà nghèo ấy có thứ gì nhiều đến mức phải mượn đấu?
```

**`T054`** (Narrator) -> `voice/T054_narrator_sc04.wav` *(`Kín đáo, nhỏ giọng; để hình ảnh làm reveal`)*
```text
Bà bôi một lớp mỡ dưới đáy đấu rồi mới đưa cho em dâu.
```

**`T055`** (Narrator) -> `voice/T055_narrator_sc04.wav` *(`Kín đáo, nhỏ giọng; để hình ảnh làm reveal`)*
```text
Đến lúc nhận lại cái đấu, chị dâu lật đáy lên và thấy:
```

**`T056`** (Narrator) -> `voice/T056_narrator_sc04.wav` *(`Reveal — một đồng vàng, dừng ngắn`)*
```text
Một đồng tiền vàng.
```

**`T057`** (Narrator) -> `voice/T057_narrator_sc04.wav` *(`Deadpan bí mật bay màu; nhấn một đồng, không thêm tiếng cười`)*
```text
Giấu vàng kín như bưng, cuối cùng bí mật lại bay màu vì đúng một đồng.
```

**`T058`** (Narrator) -> `voice/T058_narrator_sc04.wav` *(`Từ trớ trêu sang đối đầu; không caricature Cassim`)*
```text
Sáng hôm sau, Cassim tìm đến nhà em.
```

**`T059`** (Narrator) -> `voice/T059_narrator_sc04.wav` *(`Trở về căng thẳng thật; tránh hài`)*
```text
Đến nước này, ông anh đem luôn chuyện tố cáo ra dọa em mình.
```

**`T060`** (Narrator) -> `voice/T060_narrator_sc04.wav` *(`Từ trớ trêu sang đối đầu; không caricature Cassim`)*
```text
Ali Baba đành kể chuyện hang đá, mật khẩu, rồi đề nghị chia sẻ kho báu.
```

**`T061`** (Narrator) -> `voice/T061_narrator_sc04.wav` *(`Aside quyền truy cập, nối callback bảo mật`)*
```text
Nhưng Cassim không muốn được chia tiền, ông muốn có luôn quyền truy cập kho vàng.
```

**`T062`** (Narrator) -> `voice/T062_narrator_sc04.wav` *(`Tinh nghịch nhưng gọn, nhấn tất tay`)*
```text
Ông chuẩn bị hẳn mười con la kéo rương lớn, xác định chơi một chuyến tất tay.
```

**`T063`** (Narrator) -> `voice/T063_narrator_sc04.wav` *(`Nhịp như tổng kết một kế hoạch rất chuyên nghiệp`)*
```text
Khâu vận chuyển đã xong.
```

**`T064`** (Narrator) -> `voice/T064_narrator_sc04.wav` *(`Hạt vừng là setup; nói gọn, không ngắt quá lâu`)*
```text
Chỉ cần nhớ một thứ bé tí: tên hạt vừng.
```

### `SC-05` (`05:35–07:46` · `296` tiếng · dự kiến / chờ scratch VO) — Một từ biến mất
- **Chỉ dẫn giọng AI / Diễn xuất:** Mật khẩu sai gây hài vì tình thế; không có nút lấy lại, sau đó ngừng đùa, chuyển mất mát; Morgiana xuất hiện đúng mức trang trọng.
- **Âm thanh nền đi kèm:** Đọc T068 bình thản; T069–075 leo thang ngũ cốc và câu lấy lại mật khẩu. Sau T077 tắt hẳn giọng đùa, tiếng vó ngựa và khoảng lặng. Tang lễ trang trọng.

**`T065`** (Narrator) -> `voice/T065_narrator_sc05.wav` *(`Tự tin, hào hứng rồi chững lại`)*
```text
Cassim tìm thấy vách đá, đọc mật khẩu.
```

**`T066`** (Narrator) -> `voice/T066_narrator_sc05.wav` *(`Tự tin, hào hứng rồi chững lại`)*
```text
Cửa mở rồi khép lại sau lưng ông.
```

**`T067`** (Narrator) -> `voice/T067_narrator_sc05.wav` *(`Tự tin, hào hứng rồi chững lại`)*
```text
Ông kéo những bao vàng lớn ra gần cửa, tính xem còn nhét thêm được bao nhiêu.
```

**`T068`** (Narrator) -> `voice/T068_narrator_sc05.wav` *(`Deadpan đăng xuất; rất tự nhiên, không kéo dài`)*
```text
Đầy đủ cả rồi, giờ chỉ việc đăng xuất.
```

**`T069`** (Thoại ngắn — K1 Narrator / K2 Cassim) -> `voice/T069_thoai_sc05.wav` *(`Cassim gọi đầy tự tin; sau thoại chờ một nhịp`)*
```text
Lúa mạch ơi, mở ra!
```

**`T070`** (Narrator) -> `voice/T070_narrator_sc05.wav` *(`Khựng thật, không meme âm thanh`)*
```text
Không có gì xảy ra.
```

**`T071`** (Narrator) -> `voice/T071_narrator_sc05.wav` *(`Bối rối`)*
```text
Cassim thử lại.
```

**`T072`** (Narrator) -> `voice/T072_narrator_sc05.wav` *(`Thử một đáp án khác như tự nhiên`)*
```text
Lúa mì.
```

**`T073`** (Narrator) -> `voice/T073_narrator_sc05.wav` *(`Nói nhanh nhẹ, không cường điệu`)*
```text
Rồi cả một danh sách ngũ cốc.
```

**`T074`** (Narrator) -> `voice/T074_narrator_sc05.wav` *(`Narrator aside — tiếc và hơi bật cười vì nghịch lý`)*
```text
Một pha tự hủy chỉ vì không qua nổi bài kiểm tra một câu.
```

**`T075`** (Narrator) -> `voice/T075_narrator_sc05.wav` *(`Chốt callback mật khẩu, giọng khô, không hype`)*
```text
Khổ nỗi, cái hang này lại không có nút quên mật khẩu.
```

**`T076`** (Narrator) -> `voice/T076_narrator_sc05.wav` *(`Nhịp giảm, chuẩn bị cảm giác bế tắc`)*
```text
Mới phút trước ông còn lo không đủ rương.
```

**`T077`** (Narrator) -> `voice/T077_narrator_sc05.wav` *(`Hạ giọng, câu này không còn là đùa`)*
```text
Giờ thì cả hang vàng chẳng giúp ông nhớ nổi một từ.
```

**`T078`** (Narrator) -> `voice/T078_narrator_sc05.wav` *(`Dừng hài hoàn toàn, nói nhỏ căng`)*
```text
Rồi có tiếng động phía sau vách đá.
```

**`T079`** (Narrator) -> `voice/T079_narrator_sc05.wav` *(`Căng, không bồi joke`)*
```text
Băng cướp đã trở về.
```

**`T080`** (Narrator) -> `voice/T080_narrator_sc05.wav` *(`Mất mát, đọc trầm`)*
```text
Tối hôm đó, Cassim không về nhà.
```

**`T081`** (Narrator) -> `voice/T081_narrator_sc05.wav` *(`Lo lắng thật`)*
```text
Vợ ông chờ mãi, cuối cùng nhờ Ali Baba đi tìm.
```

**`T082`** (Narrator) -> `voice/T082_narrator_sc05.wav` *(`Tiết chế và nghiêm`)*
```text
Người em đến hang và phát hiện Cassim đã bị giết.
```

**`T083`** (Narrator) -> `voice/T083_narrator_sc05.wav` *(`Trầm, thông cảm; Morgiana xuất hiện rõ vai trò`)*
```text
Ali Baba đưa thi thể anh trai về thành.
```

**`T084`** (Narrator) -> `voice/T084_narrator_sc05.wav` *(`Trầm, thông cảm; Morgiana xuất hiện rõ vai trò`)*
```text
Nhưng nếu hàng xóm biết Cassim chết thế nào, người ta sẽ đặt câu hỏi.
```

**`T085`** (Narrator) -> `voice/T085_narrator_sc05.wav` *(`Trầm, thông cảm; Morgiana xuất hiện rõ vai trò`)*
```text
Những câu hỏi ấy có thể dẫn thẳng về hang kho báu.
```

**`T086`** (Narrator) -> `voice/T086_narrator_sc05.wav` *(`Trầm, thông cảm; Morgiana xuất hiện rõ vai trò`)*
```text
Ali Baba nhờ đến Morgiana, một cô gái đang sống trong thân phận nô lệ tại nhà Cassim.
```

**`T087`** (Narrator) -> `voice/T087_narrator_sc05.wav` *(`Trầm, thông cảm; Morgiana xuất hiện rõ vai trò`)*
```text
Cô bí mật nhờ người thợ giày Baba Mustapha chuẩn bị thi thể và thu xếp để hàng xóm tưởng Cassim qua đời vì bệnh.
```

**`T088`** (Narrator) -> `voice/T088_narrator_sc05.wav` *(`Trầm, thông cảm; Morgiana xuất hiện rõ vai trò`)*
```text
Một đám tang diễn ra trước mắt cả khu phố mà không ai biết chuyện trong rừng.
```

**`T089`** (Narrator) -> `voice/T089_narrator_sc05.wav` *(`Trầm, thông cảm; Morgiana xuất hiện rõ vai trò`)*
```text
Theo bản truyện xưa, Ali Baba sau đó cưới góa phụ của anh trai và chuyển đến nhà Cassim.
```

**`T090`** (Narrator) -> `voice/T090_narrator_sc05.wav` *(`Nhẹ đi rồi tăng căng thẳng; nhấn bí mật chưa chấm dứt`)*
```text
Tưởng mọi chuyện đã khép lại.
```

**`T091`** (Narrator) -> `voice/T091_narrator_sc05.wav` *(`Nhẹ đi rồi tăng căng thẳng; nhấn bí mật chưa chấm dứt`)*
```text
Nhưng khi băng cướp quay về hang, thi thể Cassim đã biến mất.
```

**`T092`** (Narrator) -> `voice/T092_narrator_sc05.wav` *(`Nhẹ đi rồi tăng căng thẳng; nhấn bí mật chưa chấm dứt`)*
```text
Chúng biết còn một người nữa giữ bí mật.
```

### `SC-06` (`07:46–09:13` · `198` tiếng · dự kiến / chờ scratch VO) — Một con phố toàn những dấu giống nhau
- **Chỉ dẫn giọng AI / Diễn xuất:** Đấu trí vui qua cách cô biến dấu thành đồng phục cả phố; không joke tại sự trừng phạt.
- **Âm thanh nền đi kèm:** Nhịp phấn và bước chân; T098 phản ứng đời thường, T100–103 cho thấy trò đánh dấu phản tác dụng; không cười hoặc meme lúc tên do thám chết. T106 một nhịp vui ngắn.

**`T093`** (Narrator) -> `voice/T093_narrator_sc06.wav` *(`Tò mò, quan sát, không nói trước mẹo, liền mạch`)*
```text
Một tên cướp vào thành dò hỏi.
```

**`T094`** (Narrator) -> `voice/T094_narrator_sc06.wav` *(`Hóm hỉnh về tật khoe tay nghề, không nhắc cái chết kiểu hài`)*
```text
Hắn gặp người thợ giày Baba Mustapha, người đang khá hào hứng flex tay nghề khác thường của mình.
```

**`T095`** (Narrator) -> `voice/T095_narrator_sc06.wav` *(`Tò mò, quan sát, không nói trước mẹo, liền mạch`)*
```text
Được trả tiền, người thợ dẫn hắn lần lại đường đến nhà; hắn đánh một dấu phấn lên cửa.
```

**`T096`** (Narrator) -> `voice/T096_narrator_sc06.wav` *(`Tò mò, quan sát, không nói trước mẹo, liền mạch`)*
```text
Morgiana bước ra ngoài và trông thấy dấu phấn.
```

**`T097`** (Narrator) -> `voice/T097_narrator_sc06.wav` *(`Tò mò, quan sát, không nói trước mẹo, liền mạch`)*
```text
Cô không biết ai để lại, càng không biết để làm gì.
```

**`T098`** (Narrator) -> `voice/T098_narrator_sc06.wav` *(`Xưng như người kể đặt mình vào tình huống; câu hỏi đời thường`)*
```text
Nói thật, ai tự nhiên thấy cửa nhà mình có dấu lạ mà chẳng hơi rén?
```

**`T099`** (Narrator) -> `voice/T099_narrator_sc06.wav` *(`Dí dỏm kín; nhịp chỉ cửa tăng dần; dừng ngay trước reveal cả phố`)*
```text
Morgiana lấy phấn, đi dọc khu phố.
```

**`T100`** (Narrator) -> `voice/T100_narrator_sc06.wav` *(`Tự tin lúc đầu; tăng nhịp qua T101–102`)*
```text
Khi dẫn thủ lĩnh tới, tên cướp chỉ tay về phía một cánh cửa.
```

**`T101`** (Narrator) -> `voice/T101_narrator_sc06.wav` *(`Do dự, nhìn sang cửa khác`)*
```text
Rồi nhìn sang cánh thứ hai.
```

**`T102`** (Narrator) -> `voice/T102_narrator_sc06.wav` *(`Ơ nhỏ, ngạc nhiên, narrator tái hiện tình huống`)*
```text
Ơ, cánh bên kia cũng có.
```

**`T103`** (Narrator) -> `voice/T103_narrator_sc06.wav` *(`Punchline cả phố giống đồng phục; giữ nhịp khô`)*
```text
Cả dãy cửa đều có dấu giống nhau; Morgiana vừa cho cả khu phố mặc đồng phục.
```

**`T104`** (Narrator) -> `voice/T104_narrator_sc06.wav` *(`Tắt hài, mô tả kết cục gián tiếp`)*
```text
Tên do thám bị giết vì thất bại.
```

**`T105`** (Narrator) -> `voice/T105_narrator_sc06.wav` *(`Trở lại nguy hiểm; không hài ở cái chết, chốt mở cửa`)*
```text
Một tên khác thử đánh dấu bằng màu khác.
```

**`T106`** (Narrator) -> `voice/T106_narrator_sc06.wav` *(`Mỉa mai kín ở chi tiết cả phố đổi màu`)*
```text
Morgiana nhìn thấy và cho cả phố đổi màu theo.
```

**`T107`** (Narrator) -> `voice/T107_narrator_sc06.wav` *(`Trở lại cảnh nghiêm, không châm chọc cái chết`)*
```text
Lần thứ hai cũng thất bại, kẻ do thám thứ hai mất mạng.
```

**`T108`** (Narrator) -> `voice/T108_narrator_sc06.wav` *(`Trở lại nguy hiểm; không hài ở cái chết, chốt mở cửa`)*
```text
Lần thứ ba, thủ lĩnh đích thân tìm đến rồi ghi nhớ ngôi nhà.
```

**`T109`** (Narrator) -> `voice/T109_narrator_sc06.wav` *(`Mỉa mai nhẹ rồi chốt suspense`)*
```text
Lần này, chính Ali Baba còn mở cửa mời hắn vào cơ.
```

### `SC-07` (`09:13–11:01` · `242` tiếng · dự kiến / chờ scratch VO) — Tiếng người trong chiếc chum
- **Chỉ dẫn giọng AI / Diễn xuất:** Tiếng trong chum, thái độ narrator trước đơn hàng lạ và trùm cuối; kể kết cục không đặc tả, nhận xét gánh team sau khi an toàn.
- **Âm thanh nền đi kèm:** Góc nhìn Morgiana và tiếng trong chum, đồng màu âm T005/T117; T125–126 lời bình ngắn, sau đó giữ nghiêm ở kết cục. T133–134 là câu nhận xét sau khi an toàn, chốt mối nguy.

**`T110`** (Narrator) -> `voice/T110_narrator_sc07.wav` *(`Trở lại hook nhưng mở rộng bối cảnh; nhỏ dần theo đèn tắt`)*
```text
Trở lại với vị khách và đoàn la ở đầu câu chuyện.
```

**`T111`** (Narrator) -> `voice/T111_narrator_sc07.wav` *(`Trở lại hook nhưng mở rộng bối cảnh; nhỏ dần theo đèn tắt`)*
```text
Ali Baba nhiệt tình đón vào, cho xếp hàng hóa ngoài sân.
```

**`T112`** (Narrator) -> `voice/T112_narrator_sc07.wav` *(`Trở lại hook nhưng mở rộng bối cảnh; nhỏ dần theo đèn tắt`)*
```text
Khách dùng bữa, rồi những người trong nhà lần lượt đi nghỉ.
```

**`T113`** (Narrator) -> `voice/T113_narrator_sc07.wav` *(`Trở lại hook nhưng mở rộng bối cảnh; nhỏ dần theo đèn tắt`)*
```text
Trong bếp, Morgiana vẫn còn việc phải làm.
```

**`T114`** (Narrator) -> `voice/T114_narrator_sc07.wav` *(`Trở lại hook nhưng mở rộng bối cảnh; nhỏ dần theo đèn tắt`)*
```text
Ngọn đèn tắt mà dầu trong nhà cũng đã cạn.
```

**`T115`** (Narrator) -> `voice/T115_narrator_sc07.wav` *(`Trở lại hook nhưng mở rộng bối cảnh; nhỏ dần theo đèn tắt`)*
```text
Morgiana mang bình xuống sân lấy thêm dầu.
```

**`T116`** (Narrator) -> `voice/T116_narrator_sc07.wav` *(`Trở lại hook nhưng mở rộng bối cảnh; nhỏ dần theo đèn tắt`)*
```text
Từ chiếc chum gần nhất, tiếng thì thầm lại vang lên:
```

**`T117`** (Thoại ngắn — K1 Narrator / K2 Giọng trong chum) -> `voice/T117_thoai_sc07.wav` *(`Thì thầm đúng âm sắc T005, tái hiện cùng tình huống`)*
```text
Đã đến lúc chưa?
```

**`T118`** (Narrator) -> `voice/T118_narrator_sc07.wav` *(`Bất ngờ nhưng kiểm soát, nối câu thành phản ứng`)*
```text
Morgiana đứng sững.
```

**`T119`** (Narrator) -> `voice/T119_narrator_sc07.wav` *(`Bất ngờ nhưng kiểm soát, nối câu thành phản ứng`)*
```text
Cô hiểu kẻ trong chum đã nhận nhầm mình.
```

**`T120`** (Narrator) -> `voice/T120_narrator_sc07.wav` *(`Bất ngờ nhưng kiểm soát, nối câu thành phản ứng`)*
```text
Hắn đang chờ hiệu lệnh của đồng bọn.
```

**`T121`** (Narrator) -> `voice/T121_narrator_sc07.wav` *(`Bất ngờ nhưng kiểm soát, nối câu thành phản ứng`)*
```text
Cô trả lời thật khẽ:
```

**`T122`** (Thoại ngắn — K1 Narrator / K2 Morgiana) -> `voice/T122_thoai_sc07.wav` *(`Khẽ, giả vẻ bình tĩnh như người ra lệnh; ngắn`)*
```text
Chưa.
```

**`T123`** (Narrator) -> `voice/T123_narrator_sc07.wav` *(`Đi từ một giọng đến nhiều giọng; reveal 37 chum và thân phận khách`)*
```text
Từ chiếc chum kế bên lại một giọng nói.
```

**`T124`** (Narrator) -> `voice/T124_narrator_sc07.wav` *(`Đi từ một giọng đến nhiều giọng; reveal 37 chum và thân phận khách`)*
```text
Rồi những giọng khác.
```

**`T125`** (Narrator) -> `voice/T125_narrator_sc07.wav` *(`Reveal rõ số lượng, aside đơn hàng; không cười quá đà`)*
```text
Một chum dầu, ba mươi bảy chum có người, đúng là đơn hàng chẳng ai muốn nhận.
```

**`T126`** (Narrator) -> `voice/T126_narrator_sc07.wav` *(`Trùm cuối — giọng ngạc nhiên pha lo; chuyển nghiêm ngay`)*
```text
Ali Baba vừa mời cả trùm cuối vào ngủ chung mái nhà.
```

**`T127`** (Narrator) -> `voice/T127_narrator_sc07.wav` *(`Nghiêm, tiết chế, không hài`)*
```text
Morgiana dùng dầu nóng chống lại những kẻ đang ẩn náu.
```

**`T128`** (Narrator) -> `voice/T128_narrator_sc07.wav` *(`Nói trung tính, không khoái trá`)*
```text
Cả ba mươi bảy tên cướp đều chết.
```

**`T129`** (Narrator) -> `voice/T129_narrator_sc07.wav` *(`Căng vừa, rõ việc thủ lĩnh trốn`)*
```text
Không còn ai đáp lại, thủ lĩnh biết kế hoạch đã thất bại và bỏ trốn.
```

**`T130`** (Narrator) -> `voice/T130_narrator_sc07.wav` *(`Nhẹ nhõm rồi khép bằng nguy cơ chưa hết`)*
```text
Sáng hôm sau, Morgiana kể lại với Ali Baba những gì xảy ra trong lúc anh ngủ.
```

**`T131`** (Narrator) -> `voice/T131_narrator_sc07.wav` *(`Nhẹ nhõm rồi khép bằng nguy cơ chưa hết`)*
```text
Anh cứ tưởng mình chỉ đón một thương nhân qua đường.
```

**`T132`** (Narrator) -> `voice/T132_narrator_sc07.wav` *(`Trang trọng, ghi nhận tự do, không pha meme`)*
```text
Để đền đáp, Ali Baba trả tự do cho cô.
```

**`T133`** (Narrator) -> `voice/T133_narrator_sc07.wav` *(`Lời bình sau khi hậu quả đã được kể; gánh team tự nhiên`)*
```text
Tới đây mới thấy ai là người thực sự gánh team trong cái nhà này.
```

**`T134`** (Narrator) -> `voice/T134_narrator_sc07.wav` *(`Hạ giọng, trùm cuối chưa bỏ cuộc; không game hóa bạo lực`)*
```text
Tiếc là trùm cuối vẫn chưa chịu bỏ cuộc.
```

### `SC-08` (`11:01–13:42` · `372` tiếng · dự kiến / chờ scratch VO) — Vị khách không ăn muối
- **Chỉ dẫn giọng AI / Diễn xuất:** Đời thường bếp núc và đổi skin → manh mối muối → căng → hậu truyện, lời bình chọn khách đặt sau reveal.
- **Âm thanh nền đi kèm:** Bữa tối bình thường, T141–142 đồng cảm người nấu; T144 châm nhẹ chuyện đổi diện mạo rồi chuyển nghiêm với muối/dao. Trống dừng ở T153; tránh hiệu ứng hài ở cái chết. T158 bình luận lúc đã hiểu rõ, không pha trò trên thi thể.

**`T135`** (Narrator) -> `voice/T135_narrator_sc08.wav` *(`Ấm, tự nhiên như bạn làm ăn; lạ nhẹ ở không ăn muối`)*
```text
Trong thành xuất hiện một người buôn vải lấy tên Cogia Houssain.
```

**`T136`** (Narrator) -> `voice/T136_narrator_sc08.wav` *(`Ấm, tự nhiên như bạn làm ăn; lạ nhẹ ở không ăn muối`)*
```text
Ông ta tỏ ra hào phóng, chẳng mấy chốc đã kết thân với con trai Ali Baba.
```

**`T137`** (Narrator) -> `voice/T137_narrator_sc08.wav` *(`Ấm, tự nhiên như bạn làm ăn; lạ nhẹ ở không ăn muối`)*
```text
Một hôm, Ali Baba mời người bạn mới đến dùng bữa.
```

**`T138`** (Narrator) -> `voice/T138_narrator_sc08.wav` *(`Ấm, tự nhiên như bạn làm ăn; lạ nhẹ ở không ăn muối`)*
```text
Vị khách chỉ có một yêu cầu hơi lạ: tuyệt đối không ăn món có muối.
```

**`T139`** (Narrator) -> `voice/T139_narrator_sc08.wav` *(`Duyên nhẹ của việc nấu lại; chuyển sang tò mò`)*
```text
Ali Baba nhiệt tình chiều khách.
```

**`T140`** (Narrator) -> `voice/T140_narrator_sc08.wav` *(`Duyên nhẹ của việc nấu lại; chuyển sang tò mò`)*
```text
Anh bảo Morgiana nấu lại vài món.
```

**`T141`** (Narrator) -> `voice/T141_narrator_sc08.wav` *(`Nhịp đời thường, bất tiện thêm việc bếp`)*
```text
Bữa tối đã gần dọn xong, vậy mà phút chót lại phát sinh yêu cầu đổi thực đơn.
```

**`T142`** (Narrator) -> `voice/T142_narrator_sc08.wav` *(`Đồng cảm vui với người nấu; không giễu nhân vật`)*
```text
Ai từng nấu cơm cho cả nhà chắc hiểu vì sao cô muốn ra xem mặt vị khách này.
```

**`T143`** (Narrator) -> `voice/T143_narrator_sc08.wav` *(`Nhận diện dần; hạ giọng ở chi tiết dao`)*
```text
Và khi bưng thức ăn lên, cô nhận ra khuôn mặt quen thuộc.
```

**`T144`** (Narrator) -> `voice/T144_narrator_sc08.wav` *(`Nhận mặt rồi deadpan đổi skin, không khoe từ trend`)*
```text
Hóa ra người buôn dầu đã đổi skin thành người buôn vải.
```

**`T145`** (Narrator) -> `voice/T145_narrator_sc08.wav` *(`Nhận diện dần; hạ giọng ở chi tiết dao`)*
```text
Trong thế giới của câu chuyện, cùng ăn muối với chủ nhà là dấu hiệu của sự ràng buộc giữa chủ và khách.
```

**`T146`** (Narrator) -> `voice/T146_narrator_sc08.wav` *(`Giảm đùa, nhấn không phải khẩu vị`)*
```text
Đến đây, chuyện kiêng muối không còn là chuyện khẩu vị nữa.
```

**`T147`** (Narrator) -> `voice/T147_narrator_sc08.wav` *(`Nhận diện dần; hạ giọng ở chi tiết dao`)*
```text
Cô còn thấy một con dao giấu dưới áo hắn.
```

**`T148`** (Narrator) -> `voice/T148_narrator_sc08.wav` *(`Giữ nhịp bữa tối và trống; không báo trước đòn kết`)*
```text
Hai cha con Ali Baba vẫn vui vẻ tiếp khách, không biết người trước mặt mình là ai.
```

**`T149`** (Narrator) -> `voice/T149_narrator_sc08.wav` *(`Giữ nhịp bữa tối và trống; không báo trước đòn kết`)*
```text
Trong bếp, Morgiana và một người phục dịch tên Abdalla chuẩn bị màn biểu diễn.
```

**`T150`** (Narrator) -> `voice/T150_narrator_sc08.wav` *(`Giữ nhịp bữa tối và trống; không báo trước đòn kết`)*
```text
Tiếng nhạc nổi lên.
```

**`T151`** (Narrator) -> `voice/T151_narrator_sc08.wav` *(`Giữ nhịp bữa tối và trống; không báo trước đòn kết`)*
```text
Morgiana cầm dao múa theo nhịp trống.
```

**`T152`** (Narrator) -> `voice/T152_narrator_sc08.wav` *(`Giữ nhịp bữa tối và trống; không báo trước đòn kết`)*
```text
Vị khách tưởng đây chỉ là một phần của cuộc vui.
```

**`T153`** (Narrator) -> `voice/T153_narrator_sc08.wav` *(`Dừng, rất gọn; để trống âm thanh`)*
```text
Bất chợt, tiếng trống ngừng lại.
```

**`T154`** (Narrator) -> `voice/T154_narrator_sc08.wav` *(`Trầm, tiết chế, không joke`)*
```text
Tên thủ lĩnh ngã xuống.
```

**`T155`** (Narrator) -> `voice/T155_narrator_sc08.wav` *(`Trống dừng, ngắn, kinh ngạc; nối giải thích qua phản ứng`)*
```text
Ali Baba hoảng hốt.
```

**`T156`** (Narrator) -> `voice/T156_narrator_sc08.wav` *(`Trống dừng, ngắn, kinh ngạc; nối giải thích qua phản ứng`)*
```text
Anh tưởng Morgiana vừa giết một vị khách vô tội.
```

**`T157`** (Narrator) -> `voice/T157_narrator_sc08.wav` *(`Trống dừng, ngắn, kinh ngạc; nối giải thích qua phản ứng`)*
```text
Chỉ khi cô cho thấy con dao giấu dưới áo hắn và nhắc lại đêm ở sân nhà, anh mới hiểu.
```

**`T158`** (Narrator) -> `voice/T158_narrator_sc08.wav` *(`Góc nhìn narrator về chọn khách; chỉ nói sau khi thân phận thật rõ`)*
```text
Ali Baba khá có duyên với kho vàng, nhưng khoản chọn khách thì theo tôi đúng là cần xem lại.
```

**`T159`** (Narrator) -> `voice/T159_narrator_sc08.wav` *(`Xác nhận vai trò Morgiana ấm và thật; không tung hô bạo lực`)*
```text
Hai lần đều là Morgiana nhìn ra vấn đề trước mọi người.
```

**`T160`** (Narrator) -> `voice/T160_narrator_sc08.wav` *(`Lắng; phản chiếu hai lần mở cửa, hậu truyện rõ ràng`)*
```text
Theo bản truyện xưa, con trai Ali Baba đồng ý lấy Morgiana.
```

**`T161`** (Narrator) -> `voice/T161_narrator_sc08.wav` *(`Lắng; phản chiếu hai lần mở cửa, hậu truyện rõ ràng`)*
```text
Một năm sau, Ali Baba mới dám trở lại hang.
```

**`T162`** (Narrator) -> `voice/T162_narrator_sc08.wav` *(`Lắng; phản chiếu hai lần mở cửa, hậu truyện rõ ràng`)*
```text
Kho báu vẫn còn, và bí mật được truyền cho con cháu.
```

**`T163`** (Narrator) -> `voice/T163_narrator_sc08.wav` *(`Lắng, bình luận cái kết có hậu nếu chỉ nhìn kho vàng`)*
```text
Nếu chỉ quan tâm kho vàng thì đây là một cái kết có hậu rồi.
```

**`T164`** (Narrator) -> `voice/T164_narrator_sc08.wav` *(`Tự hỏi có lý do; mở mạch đi tìm nguồn`)*
```text
Nhưng tôi còn một thắc mắc: tại sao truyện lại mang tên Ali Baba?
```

### `SC-09` (`13:42–15:51` · `303` tiếng · dự kiến / chờ scratch VO) — Người đứng ngoài tên truyện
- **Chỉ dẫn giọng AI / Diễn xuất:** Trò chuyện có nhận định về vai trò Morgiana, bất ngờ nhan đề, nguồn lịch sử giới hạn đúng; CTA thân mật.
- **Âm thanh nền đi kèm:** Giảm nhạc, giọng tự sự chuyện nhân vật rồi điềm tĩnh về chứng cứ. T168 nhấn plot twist về nhan đề, không gào; T181–182 chân thành và gợi trao đổi.

**`T165`** (Narrator) -> `voice/T165_narrator_sc09.wav` *(`Rủ người nghe tự cộng, giọng cuộc trò chuyện`)*
```text
Các bạn thử tính xem, ai đã cứu cả gia đình này?
```

**`T166`** (Narrator) -> `voice/T166_narrator_sc09.wav` *(`Rõ hai vế đối lập, hóm hỉnh vừa đủ`)*
```text
Ali Baba tìm được hang, còn Morgiana xử lý gần hết những rắc rối kéo theo.
```

**`T167`** (Narrator) -> `voice/T167_narrator_sc09.wav` *(`Nhận định cá nhân qua ví von bài tập nhóm; giữ chất deadpan`)*
```text
Nếu đây là bài tập nhóm, Morgiana làm gần hết bài còn Ali Baba được đứng tên đầu tiên.
```

**`T168`** (Narrator) -> `voice/T168_narrator_sc09.wav` *(`Hào hứng thật vì phát hiện nhan đề; plot twist đọc liền tự nhiên`)*
```text
Và plot twist thú vị là tên cô từng nằm ngay trong nhan đề câu chuyện.
```

**`T169`** (Narrator) -> `voice/T169_narrator_sc09.wav` *(`Rõ tên, năm, địa danh; trầm mà không đọc như niên biểu`)*
```text
Ngày hai mươi bảy tháng năm, năm một nghìn bảy trăm lẻ chín, tại Paris, Antoine Galland ghi lại câu chuyện do Hanna Diyab, một người trẻ từ Aleppo, kể.
```

**`T170`** (Narrator) -> `voice/T170_narrator_sc09.wav` *(`Rõ tên, năm, địa danh; trầm mà không đọc như niên biểu`)*
```text
Phần mở đầu nhan đề ấy nói về sự nhanh trí của Morgiana.
```

**`T171`** (Narrator) -> `voice/T171_narrator_sc09.wav` *(`Rõ tên, năm, địa danh; trầm mà không đọc như niên biểu`)*
```text
Năm một nghìn bảy trăm mười bảy, truyện xuất hiện trong tập mười một của bộ Nghìn lẻ một đêm bằng tiếng Pháp của Galland.
```

**`T172`** (Narrator) -> `voice/T172_narrator_sc09.wav` *(`Rõ tên, năm, địa danh; trầm mà không đọc như niên biểu`)*
```text
Chưa có bản thảo tiếng Ả Rập nào chứa trọn truyện được xác nhận là có trước lần kể này.
```

**`T173`** (Narrator) -> `voice/T173_narrator_sc09.wav` *(`Rõ tên, năm, địa danh; trầm mà không đọc như niên biểu`)*
```text
Năm một nghìn chín trăm mười, giới nghiên cứu công bố một bản tiếng Ả Rập từ thư viện Bodleian ở Oxford.
```

**`T174`** (Narrator) -> `voice/T174_narrator_sc09.wav` *(`Rõ tên, năm, địa danh; trầm mà không đọc như niên biểu`)*
```text
Thoạt đầu người ta hy vọng đó là nguồn độc lập, nhưng Muhsin Mahdi về sau cho rằng nó dựa trên bản tiếng Pháp.
```

**`T175`** (Narrator) -> `voice/T175_narrator_sc09.wav` *(`Nghiêm, nói rõ giới hạn chứng cứ`)*
```text
Nhưng chưa tìm thấy bằng chứng không có nghĩa truyện chưa từng tồn tại.
```

**`T176`** (Narrator) -> `voice/T176_narrator_sc09.wav` *(`Khách quan, không dài giọng`)*
```text
Năm ấy chỉ là mốc sớm nhất hiện có ghi chép về lần kể.
```

**`T177`** (Narrator) -> `voice/T177_narrator_sc09.wav` *(`Điềm tĩnh, phân biệt bằng chứng và giả thuyết; liền mạch`)*
```text
Diyab có thể đã nghe một câu chuyện có trước mình.
```

**`T178`** (Narrator) -> `voice/T178_narrator_sc09.wav` *(`Điềm tĩnh, phân biệt bằng chứng và giả thuyết; liền mạch`)*
```text
Ông cũng có thể đã góp thêm những chi tiết của riêng mình.
```

**`T179`** (Narrator) -> `voice/T179_narrator_sc09.wav` *(`Điềm tĩnh, phân biệt bằng chứng và giả thuyết; liền mạch`)*
```text
Còn Galland chuyển lời kể đó thành văn bản tiếng Pháp.
```

**`T180`** (Narrator) -> `voice/T180_narrator_sc09.wav` *(`Ghi nhận giới hạn, không phán chắc`)*
```text
Đến nay ta vẫn chưa tách được công lao của từng người.
```

**`T181`** (Narrator) -> `voice/T181_narrator_sc09.wav` *(`Chân thành, có ý kiến riêng`)*
```text
Với tôi, đã nhắc tới Galland thì Hanna Diyab cũng xứng đáng có tên trong phần ghi công.
```

**`T182`** (Narrator) -> `voice/T182_narrator_sc09.wav` *(`Thân mật, mời vote như hỏi ý kiến bạn, không CTA gào`)*
```text
Nếu được đặt lại tên truyện, bạn vote cho Ali Baba hay Morgiana?
```

## 4b. Khối TTS EXPRESSIVE_TAGGED — Audio Tags diễn xuất trực tiếp (Rev 2.3)

**Profile đề xuất:** dùng lớp này cho model có hỗ trợ Audio Tags, ví dụ Eleven v3 / Eleven v4; chưa xác nhận engine thực tế. Từng payload dưới đây là lời có thể gửi trực tiếp cho model tương thích (chỉ lấy cột PAYLOAD; không gửi mã Txxx, header TSV, dấu code fence, hoặc mô tả cue). Không đưa hai profile vào cùng một job. Giữ nguyên tên file từ §3b; tạo lại các take được gắn tag sau khi nghe A/B.

- **Độ phủ:** 65/182 ID có Audio Tag, các ID còn lại giữ tự nhiên để không kịch hóa toàn bài.
- **Rule:** một tag có mục đích mỗi ID; một số dòng dài/đối thoại giữ ngữ cảnh liền; khi tag bị đọc thành chữ hoặc gây overacting, bỏ hoặc chỉnh trên cả manifest/allowlist sau nghe. Không thêm tag cho mọi câu.
- **A/B bắt buộc:** T005/T117/T122 (thì thầm cùng ngữ cảnh), T038–T043 (mật khẩu/bảo mật/cười khẽ), T056–T057 (reveal/đùa), T068–T078 (Cassim, đổi hẳn hài → nghiêm), T098–T103 (dấu phấn), T144/T158/T167 (meme/nhận định), T169–T182 (nguồn). Tính thời lượng có cả hơi thở/chuckle thật.
- **Nguồn khả năng model:** https://elevenlabs.io/docs/help-center/product/core-capabilities/text-to-speech/how-do-audio-tags-work-with-eleven-v3-and-v4 ; https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices — Audio Tags là chỉ dẫn cho model tương thích, kết quả tùy model/voice/context, chưa tạo audio.

### Tagged payload — SC-01 (T001–T012)

```tsv
ID	PAYLOAD
T001	Một người buôn dầu gõ cửa xin ngủ nhờ.
T002	Chủ nhà mở cửa, cho đoàn la chở ba mươi tám chiếc chum vào sân.
T003	Đêm xuống, một cô gái ra sân lấy dầu.
T004	Từ chiếc chum gần nhất, bỗng có tiếng người thì thầm:
T005	[measured] Đã đến lúc chưa?
T006	Cô đứng sững.
T007	[mischievously] Chum dầu mà biết nói thì chuyến này hơi sai sai rồi.
T008	Ali Baba không biết mình vừa đón ai vào nhà.
T009	[excited] Vâng, đây chính là truyện có câu thần chú huyền thoại: Vừng ơi, mở ra!
T010	[mischievously] Nhưng tin tôi đi, kho vàng chưa phải thứ rắc rối nhất trong truyện này.
T011	Đến cuối, ta còn lật lại hồ sơ xem ai đã kể câu chuyện ấy.
T012	Hãy trở về một thành phố ở Ba Tư, nơi có hai anh em.
```

### Tagged payload — SC-02 (T013–T022)

```tsv
ID	PAYLOAD
T013	Cha mất, Cassim và Ali Baba chia nhau một gia sản không đáng là bao.
T014	[sarcastic] Gia sản chia đều, còn vận may thì hình như chia hơi thiên vị.
T015	Cassim cưới một góa phụ giàu có, tiếp quản việc buôn bán, có cửa hàng và người phục dịch.
T016	Ali Baba cưới một người phụ nữ cũng nghèo như mình.
T017	Anh có ba con lừa, sống bằng nghề đốn củi.
T018	Một người sáng ra đếm tiền.
T019	[mischievously] Người kia sáng ra đếm xem hôm nay chặt được bao nhiêu bó củi.
T020	Từ ngày giàu lên, Cassim hầu như chẳng còn coi Ali Baba là em mình.
T021	[mischievously] Thế mà hôm nay Ali Baba sắp có màn đổi đời khiến hội đi làm thuê nghe xong chỉ biết ao ước.
T022	Hôm ấy, khi đang gom củi, anh nghe tiếng vó ngựa dồn dập.
```

### Tagged payload — SC-03 (T023–T045)

```tsv
ID	PAYLOAD
T023	Sợ bị phát hiện, Ali Baba trèo lên một cây lớn, nấp sau tán lá.
T024	Đoàn kỵ sĩ dừng lại gần đó.
T025	[mischievously] Anh đếm được bốn mươi người, một quân số đủ để anh quyết định không thắc mắc thành tiếng.
T026	Túi nào túi nấy nặng trịch, mà điểm hẹn lại là một vách núi.
T027	Họ buộc ngựa rồi tiến về phía vách núi.
T028	Người dẫn đầu vạch bụi cây trước vách đá và cất tiếng:
T029	[confident] Vừng ơi, mở ra!
T030	Một cánh cửa mở ra giữa vách đá.
T031	Từng người biến mất vào trong.
T032	Đóng lại cái là vách núi trông như chưa từng có cửa.
T033	Ali Baba nín thở chờ đến khi họ trở ra.
T034	Tên thủ lĩnh nói:
T035	[confident] Vừng ơi, đóng lại!
T036	Tiếng vó ngựa xa dần.
T037	Ali Baba trèo xuống.
T038	[curious] Mật khẩu thì nghe được rồi, nhưng cái hang có xác thực hai lớp không nhỉ?
T039	Anh thử lặp lại câu thần chú.
T040	[sarcastic] Cửa mở thật; tôi chấm năm sao trải nghiệm người dùng, một sao bảo mật.
T041	[excited] Ánh sáng lọt qua một lỗ thông bên trên, soi những đống vàng bạc, những cuộn vải quý, những túi tiền mà băng cướp tích cóp qua nhiều năm.
T042	Anh lấy vừa sức ba con lừa, phủ củi lên vàng rồi đóng cửa hang.
T043	Sáng đi đốn củi, chiều đã có tiền nghỉ hưu sớm; riêng ba con lừa thì hôm ấy tăng ca. [chuckles]
T044	[thoughtful] Thứ hời nhất không phải mấy túi vàng, mà là mật khẩu của cả kho.
T045	Anh chỉ không ngờ một đồng tiền duy nhất sắp làm lộ cả hai.
```

### Tagged payload — SC-04 (T046–T064)

```tsv
ID	PAYLOAD
T046	Ali Baba đóng cửa, trút vàng xuống trước mặt vợ.
T047	Hai người bắt đầu đếm.
T048	[mischievously] Cứ đếm thủ công kiểu này chắc phải mở hẳn một phòng kế toán.
T049	Anh muốn chôn tiền cho kín.
T050	[mischievously] Còn vợ anh muốn biết số dư tài khoản nhà mình lên tới đâu rồi.
T051	Bà sang nhà Cassim mượn một cái đấu, thứ dùng để đong thóc gạo.
T052	[mischievously] Nghe vậy, chị dâu bật ngay chế độ hóng chuyện.
T053	[curious] Nhà nghèo ấy có thứ gì nhiều đến mức phải mượn đấu?
T054	Bà bôi một lớp mỡ dưới đáy đấu rồi mới đưa cho em dâu.
T055	Đến lúc nhận lại cái đấu, chị dâu lật đáy lên và thấy:
T056	[surprised] Một đồng tiền vàng.
T057	[sarcastic] Giấu vàng kín như bưng, cuối cùng bí mật lại bay màu vì đúng một đồng.
T058	Sáng hôm sau, Cassim tìm đến nhà em.
T059	Đến nước này, ông anh đem luôn chuyện tố cáo ra dọa em mình.
T060	Ali Baba đành kể chuyện hang đá, mật khẩu, rồi đề nghị chia sẻ kho báu.
T061	[sarcastic] Nhưng Cassim không muốn được chia tiền, ông muốn có luôn quyền truy cập kho vàng.
T062	[mischievously] Ông chuẩn bị hẳn mười con la kéo rương lớn, xác định chơi một chuyến tất tay.
T063	Khâu vận chuyển đã xong.
T064	[mischievously] Chỉ cần nhớ một thứ bé tí: tên hạt vừng.
```

### Tagged payload — SC-05 (T065–T092)

```tsv
ID	PAYLOAD
T065	Cassim tìm thấy vách đá, đọc mật khẩu.
T066	Cửa mở rồi khép lại sau lưng ông.
T067	Ông kéo những bao vàng lớn ra gần cửa, tính xem còn nhét thêm được bao nhiêu.
T068	[mischievously] Đầy đủ cả rồi, giờ chỉ việc đăng xuất.
T069	[confident] Lúa mạch ơi, mở ra!
T070	[surprised] Không có gì xảy ra.
T071	[confused] Cassim thử lại.
T072	[confused] Lúa mì.
T073	Rồi cả một danh sách ngũ cốc.
T074	[sarcastic] Một pha tự hủy chỉ vì không qua nổi bài kiểm tra một câu.
T075	[dryly] Khổ nỗi, cái hang này lại không có nút quên mật khẩu.
T076	Mới phút trước ông còn lo không đủ rương.
T077	[thoughtful] Giờ thì cả hang vàng chẳng giúp ông nhớ nổi một từ.
T078	[sober] Rồi có tiếng động phía sau vách đá.
T079	Băng cướp đã trở về.
T080	Tối hôm đó, Cassim không về nhà.
T081	Vợ ông chờ mãi, cuối cùng nhờ Ali Baba đi tìm.
T082	[sad] Người em đến hang và phát hiện Cassim đã bị giết.
T083	Ali Baba đưa thi thể anh trai về thành.
T084	Nhưng nếu hàng xóm biết Cassim chết thế nào, người ta sẽ đặt câu hỏi.
T085	Những câu hỏi ấy có thể dẫn thẳng về hang kho báu.
T086	Ali Baba nhờ đến Morgiana, một cô gái đang sống trong thân phận nô lệ tại nhà Cassim.
T087	Cô bí mật nhờ người thợ giày Baba Mustapha chuẩn bị thi thể và thu xếp để hàng xóm tưởng Cassim qua đời vì bệnh.
T088	Một đám tang diễn ra trước mắt cả khu phố mà không ai biết chuyện trong rừng.
T089	Theo bản truyện xưa, Ali Baba sau đó cưới góa phụ của anh trai và chuyển đến nhà Cassim.
T090	Tưởng mọi chuyện đã khép lại.
T091	Nhưng khi băng cướp quay về hang, thi thể Cassim đã biến mất.
T092	Chúng biết còn một người nữa giữ bí mật.
```

### Tagged payload — SC-06 (T093–T109)

```tsv
ID	PAYLOAD
T093	Một tên cướp vào thành dò hỏi.
T094	[mischievously] Hắn gặp người thợ giày Baba Mustapha, người đang khá hào hứng flex tay nghề khác thường của mình.
T095	Được trả tiền, người thợ dẫn hắn lần lại đường đến nhà; hắn đánh một dấu phấn lên cửa.
T096	Morgiana bước ra ngoài và trông thấy dấu phấn.
T097	Cô không biết ai để lại, càng không biết để làm gì.
T098	[curious] Nói thật, ai tự nhiên thấy cửa nhà mình có dấu lạ mà chẳng hơi rén?
T099	Morgiana lấy phấn, đi dọc khu phố.
T100	Khi dẫn thủ lĩnh tới, tên cướp chỉ tay về phía một cánh cửa.
T101	Rồi nhìn sang cánh thứ hai.
T102	[surprised] Ơ, cánh bên kia cũng có.
T103	[mischievously] Cả dãy cửa đều có dấu giống nhau; Morgiana vừa cho cả khu phố mặc đồng phục.
T104	Tên do thám bị giết vì thất bại.
T105	Một tên khác thử đánh dấu bằng màu khác.
T106	Morgiana nhìn thấy và cho cả phố đổi màu theo.
T107	Lần thứ hai cũng thất bại, kẻ do thám thứ hai mất mạng.
T108	Lần thứ ba, thủ lĩnh đích thân tìm đến rồi ghi nhớ ngôi nhà.
T109	[mischievously] Lần này, chính Ali Baba còn mở cửa mời hắn vào cơ.
```

### Tagged payload — SC-07 (T110–T134)

```tsv
ID	PAYLOAD
T110	Trở lại với vị khách và đoàn la ở đầu câu chuyện.
T111	Ali Baba nhiệt tình đón vào, cho xếp hàng hóa ngoài sân.
T112	Khách dùng bữa, rồi những người trong nhà lần lượt đi nghỉ.
T113	Trong bếp, Morgiana vẫn còn việc phải làm.
T114	Ngọn đèn tắt mà dầu trong nhà cũng đã cạn.
T115	Morgiana mang bình xuống sân lấy thêm dầu.
T116	Từ chiếc chum gần nhất, tiếng thì thầm lại vang lên:
T117	[measured] Đã đến lúc chưa?
T118	[surprised] Morgiana đứng sững.
T119	Cô hiểu kẻ trong chum đã nhận nhầm mình.
T120	Hắn đang chờ hiệu lệnh của đồng bọn.
T121	Cô trả lời thật khẽ:
T122	[measured] Chưa.
T123	Từ chiếc chum kế bên lại một giọng nói.
T124	Rồi những giọng khác.
T125	[surprised] Một chum dầu, ba mươi bảy chum có người, đúng là đơn hàng chẳng ai muốn nhận.
T126	[mischievously] Ali Baba vừa mời cả trùm cuối vào ngủ chung mái nhà.
T127	Morgiana dùng dầu nóng chống lại những kẻ đang ẩn náu.
T128	Cả ba mươi bảy tên cướp đều chết.
T129	Không còn ai đáp lại, thủ lĩnh biết kế hoạch đã thất bại và bỏ trốn.
T130	[thoughtful] Sáng hôm sau, Morgiana kể lại với Ali Baba những gì xảy ra trong lúc anh ngủ.
T131	Anh cứ tưởng mình chỉ đón một thương nhân qua đường.
T132	[warmly] Để đền đáp, Ali Baba trả tự do cho cô.
T133	[mischievously] Tới đây mới thấy ai là người thực sự gánh team trong cái nhà này.
T134	[sober] Tiếc là trùm cuối vẫn chưa chịu bỏ cuộc.
```

### Tagged payload — SC-08 (T135–T164)

```tsv
ID	PAYLOAD
T135	Trong thành xuất hiện một người buôn vải lấy tên Cogia Houssain.
T136	Ông ta tỏ ra hào phóng, chẳng mấy chốc đã kết thân với con trai Ali Baba.
T137	Một hôm, Ali Baba mời người bạn mới đến dùng bữa.
T138	[curious] Vị khách chỉ có một yêu cầu hơi lạ: tuyệt đối không ăn món có muối.
T139	Ali Baba nhiệt tình chiều khách.
T140	Anh bảo Morgiana nấu lại vài món.
T141	[conversational] Bữa tối đã gần dọn xong, vậy mà phút chót lại phát sinh yêu cầu đổi thực đơn.
T142	[mischievously] Ai từng nấu cơm cho cả nhà chắc hiểu vì sao cô muốn ra xem mặt vị khách này.
T143	Và khi bưng thức ăn lên, cô nhận ra khuôn mặt quen thuộc.
T144	[mischievously] Hóa ra người buôn dầu đã đổi skin thành người buôn vải.
T145	[thoughtful] Trong thế giới của câu chuyện, cùng ăn muối với chủ nhà là dấu hiệu của sự ràng buộc giữa chủ và khách.
T146	Đến đây, chuyện kiêng muối không còn là chuyện khẩu vị nữa.
T147	[sober] Cô còn thấy một con dao giấu dưới áo hắn.
T148	Hai cha con Ali Baba vẫn vui vẻ tiếp khách, không biết người trước mặt mình là ai.
T149	Trong bếp, Morgiana và một người phục dịch tên Abdalla chuẩn bị màn biểu diễn.
T150	Tiếng nhạc nổi lên.
T151	Morgiana cầm dao múa theo nhịp trống.
T152	Vị khách tưởng đây chỉ là một phần của cuộc vui.
T153	[measured] Bất chợt, tiếng trống ngừng lại.
T154	Tên thủ lĩnh ngã xuống.
T155	[surprised] Ali Baba hoảng hốt.
T156	Anh tưởng Morgiana vừa giết một vị khách vô tội.
T157	Chỉ khi cô cho thấy con dao giấu dưới áo hắn và nhắc lại đêm ở sân nhà, anh mới hiểu.
T158	[sarcastic] Ali Baba khá có duyên với kho vàng, nhưng khoản chọn khách thì theo tôi đúng là cần xem lại.
T159	Hai lần đều là Morgiana nhìn ra vấn đề trước mọi người.
T160	Theo bản truyện xưa, con trai Ali Baba đồng ý lấy Morgiana.
T161	Một năm sau, Ali Baba mới dám trở lại hang.
T162	Kho báu vẫn còn, và bí mật được truyền cho con cháu.
T163	Nếu chỉ quan tâm kho vàng thì đây là một cái kết có hậu rồi.
T164	[curious] Nhưng tôi còn một thắc mắc: tại sao truyện lại mang tên Ali Baba?
```

### Tagged payload — SC-09 (T165–T182)

```tsv
ID	PAYLOAD
T165	[curious] Các bạn thử tính xem, ai đã cứu cả gia đình này?
T166	Ali Baba tìm được hang, còn Morgiana xử lý gần hết những rắc rối kéo theo.
T167	[mischievously] Nếu đây là bài tập nhóm, Morgiana làm gần hết bài còn Ali Baba được đứng tên đầu tiên.
T168	[excited] Và plot twist thú vị là tên cô từng nằm ngay trong nhan đề câu chuyện.
T169	Ngày hai mươi bảy tháng năm, năm một nghìn bảy trăm lẻ chín, tại Paris, Antoine Galland ghi lại câu chuyện do Hanna Diyab, một người trẻ từ Aleppo, kể.
T170	Phần mở đầu nhan đề ấy nói về sự nhanh trí của Morgiana.
T171	Năm một nghìn bảy trăm mười bảy, truyện xuất hiện trong tập mười một của bộ Nghìn lẻ một đêm bằng tiếng Pháp của Galland.
T172	[thoughtful] Chưa có bản thảo tiếng Ả Rập nào chứa trọn truyện được xác nhận là có trước lần kể này.
T173	Năm một nghìn chín trăm mười, giới nghiên cứu công bố một bản tiếng Ả Rập từ thư viện Bodleian ở Oxford.
T174	Thoạt đầu người ta hy vọng đó là nguồn độc lập, nhưng Muhsin Mahdi về sau cho rằng nó dựa trên bản tiếng Pháp.
T175	[thoughtful] Nhưng chưa tìm thấy bằng chứng không có nghĩa truyện chưa từng tồn tại.
T176	Năm ấy chỉ là mốc sớm nhất hiện có ghi chép về lần kể.
T177	Diyab có thể đã nghe một câu chuyện có trước mình.
T178	Ông cũng có thể đã góp thêm những chi tiết của riêng mình.
T179	Còn Galland chuyển lời kể đó thành văn bản tiếng Pháp.
T180	Đến nay ta vẫn chưa tách được công lao của từng người.
T181	[warmly] Với tôi, đã nhắc tới Galland thì Hanna Diyab cũng xứng đáng có tên trong phần ghi công.
T182	[curious] Nếu được đặt lại tên truyện, bạn vote cho Ali Baba hay Morgiana?
```

---

## 5. Thời lượng & Trạng thái Nghe (`AA-23`)

| Hạng mục | Kết quả / trạng thái | Minh chứng |
| :--- | :--- | :--- |
| Thời lượng tính vs. Đo thật | Văn bản: `2.165` tiếng (`9.666` ký tự sạch). Đo thật `127/182` câu Scratch Rev 2.3 (`Trọng Nhân`, `eleven_v4`, `stability=0.42`): **`463,28s` raw (`194,0` tiếng/phút)** → ngoại suy full `182` câu ≈ **`669,6s` (`11,16` phút raw VO)**; đối chứng `Tung Anh` `SC-03`: `40,96s` / `140` tiếng (`205,1` tiếng/phút). | `build_scratch_previews.py` + `gen_rev23_scratch.py` |
| Giọng thử (scratch VO) | **Đã tạo xong Scratch A/B Rev 2.3 (`127/182` câu trong `long/vi/voice/`, `38,98 MiB`)** cho `Trọng Nhân` (`eleven_v4`, `EXPRESSIVE_TAGGED`) + **8 file preview MP3** tại `build/scratch-preview/` (`SC-01, 03, 04, 05, 07, 08, 09` Trọng Nhân + `SC-03` đối chứng `Tung Anh`). Còn `55` câu ngoài tập Scratch chờ duyệt giọng xong mới gen. Chi phí ElevenLabs đợt Rev 2.3 + STT: `3.710` credits (còn `101.535 / 131.000` credits). | `§3a` & `build/scratch-preview/` |
| Giọng đúng cấu hình (Rev 2.3) | **Chưa chốt** (`55` câu chưa gen; chờ Owner nghe duyệt Scratch A/B Rev 2.3 & chốt `Trọng Nhân` hay `Tung Anh`, `K1`/`K2`) | — |
| Kiểm văn bản | 182 CLEAN + 182 EXPRESSIVE_TAGGED trên cùng ID, 65 ID có Audio Tags (`0` thẻ trúng `BANNED_TAGS`); `strip_voice_tags.py --allow=""` (`0` tag trên `§4`), `check_docs.py` (`0` lỗi) | Đã chạy validator repo sau khi thay 9 thẻ cấm |
| Nghe kiểm tra | **Đã kiểm Scribe STT (`scribe_v2`) trên mẫu 15 thẻ tag** (`T005, T007, T009, T038, T040, T041, T043, T044, T056, T071, T075, T078, T082, T122, T132, T141`): `0` tag bị đọc thành chữ tiếng Anh (riêng `T007` STT nghe `"Chân dầu"` thay `"Chum dầu"` — nhờ Owner nghe kỹ trong `SC-01`). **Chờ Owner nghe 8 file preview MP3** để đánh giá độ hóm hỉnh, nhịp, tên riêng và chuyển nghiêm. | Preview MP3 + STT `scribe_v2` |

**Bàn giao:** nguồn lời là 05 Rev 2.2, chỉ thêm profile diễn xuất Rev 2.3. Chọn EXPRESSIVE_TAGGED cho engine tương thích sau preflight allowlist, hoặc CLEAN fallback nếu không hỗ trợ. Nghe A/B trước khi Owner chốt giọng; không tự thay Voice ID / engine / stability / speed. Lưu nguồn E-01..E-05 và các tầng upstream theo quy chuẩn; không đánh QG-5 PASS khi chưa đo VO và chưa có hồ sơ nguồn.
