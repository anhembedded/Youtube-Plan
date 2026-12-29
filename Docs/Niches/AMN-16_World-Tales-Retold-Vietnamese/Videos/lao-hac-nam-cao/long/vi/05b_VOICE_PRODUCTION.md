# 05b — Hồ sơ Sản xuất Giọng đọc `AMN-16` · *Lão Hạc* (Nam Cao, `long/vi`)

- **Video:** *Lão Hạc* — Nam Cao (`lao-hac-nam-cao`)
- **Định dạng:** `Profile B: Long 16:9` (`94` cảnh + `Epilogue` không lời)
- **Ngôn ngữ:** Tiếng Việt
- **Ngách:** `AMN-16_World-Tales-Retold-Vietnamese`
- **Ngày lập:** `2026-12-29` *(chuyển từ `LH-VI-SCRIPT-51` & bảng khóa `LH-17`)*
- **Trạng thái:** 🟡 Draft — **Chờ chủ dự án duyệt chọn giọng & chi phí trước khi sinh giọng** *(KHÔNG gọi API / KHÔNG tốn credit)*
- **Kịch bản đối chiếu:** [`05_SCRIPT.md`](05_SCRIPT.md) (`94` cảnh. **`402` `T-ID`**. `12.869` từ — đồng bộ `1:1`. mã trống lịch sử: `T009. T014. T020. T035`)
- **Cổng an toàn:** Không nhúng IPA `"/.../"` trong lời đọc tiếng Việt; `0` thẻ thuộc `BANNED_TAGS`. **NO-HUMOR ZONE**: `SC01, SC50, SC51, SC52, SC53, SC54, SC55, SC56, SC57, SC58, SC59, SC60, SC61, SC62, SC63, SC64, SC65, SC66, SC67, SC68, SC69, SC70, SC71, SC72, SC73, SC74, SC75, SC76, SC77, SC78, SC79, SC80, SC81, SC82, SC83, SC84, SC85, SC86, SC87, SC88, SC89, SC90, SC91, SC92, SC93, SC94` (`0` tag hài/cười/mỉa).

---

## 1. Phương án & Cấu hình Giọng đọc (Tạm dự kiến — Chờ chủ dự án duyệt)

> **Lưu ý nguồn cũ:** Các bản `LH-26` dùng `VieNeu` và `LH-JA-260/EN-261` dùng `edge-tts` **không** được dùng làm chuẩn sản xuất cuối cho `AMN-16` (theo chuẩn giọng kênh: bắt buộc `eleven_v4` và chủ dự án duyệt trước khi tốn credit). Bảng dưới giữ lại thông tin cast tham khảo từ `LH-17` để chủ dự án chốt lại trên `eleven_v4`.

| Thông số | Giá trị cấu hình | Vai trò diễn xuất & Giới hạn |
| :--- | :--- | :--- |
| **Kiểu kể (`Style-Menu`)** | **`K2` (đa giọng phân vai)** *(hoặc `K1` 1 giọng kể nếu chủ dự án chọn tiết kiệm chi phí)* | `9` vai có thoại; lưu ý `LH-VI-SCRIPT-51` còn `107` đoạn trích ngắn nằm trong `NGƯỜI DẪN` — chốt tách hay giữ khi `Scratch A/B` |
| **Model & Ngôn ngữ** | `eleven_v4` · `language_code="vi"` · Request Stitching *(Branch A ElevenLabs / Branch B `vibi.pro` — chờ chủ dự án chốt)* | **1 luồng duy nhất tại `§4`**; rút chữ sạch qua `strip_voice_tags.py --markdown`; không chèn IPA `"/.../"` |
| **Phương thức sinh audio** | `Scratch A/B (≤ 10 take)` → mẫu `~5 phút (~1.000 tiếng)` → Full batch `.github/scripts/gen_elevenlabs_tts.py` | Mặc định `--dry-run`, chỉ `--execute` sau khi chủ dự án duyệt chi phí; khóa thời lượng bằng `durations.json` đo thật |
| **Thông số giọng dự kiến** | `stability=0.45 · similarity_boost=0.78` *(chờ chốt sau nghe mẫu)* | Đủ biến hóa cho đoạn `Mode A` ấm/tự giễu (`SC02–SC48`) và phẳng trầm lắng ở `[NO-HUMOR ZONE]` (`SC50–SC94`) |
| **Tập Audio Tags cho phép** | `chuckles, conversational, curious, dryly, excited, measured, mischievously, sad, sober, surprised, thoughtful, warmly` | **`0` thẻ `BANNED_TAGS`** (`inhales deeply, sighs, annoyed, serious, firmly, quietly, whisper, whispers, whispering, softly, hushed`); **0 thẻ hài trong `SC01` & `SC50–SC94`** |
| **Âm lượng & nhịp nghỉ** | Loudness cuối `~−14 LUFS`; **không** chèn `<break>` / `[pause]` trong lời đọc | Khoảng nghỉ giữ ngoài file giọng đúng theo `05_SCRIPT.md` |

### 1a. Bảng phân vai (`9` vai nói — tham chiếu `LH-17` / `LH-NEO-00`)

| Vai | Tên nhân vật | Số dòng `T` | Tham chiếu `LH-17` cũ | Trạng thái trên `eleven_v4` | Định hướng màu giọng |
| :--- | :--- | ---: | :--- | :--- | :--- |
| Narrator | `NGƯỜI DẪN` | 305 | `NGƯỜI DẪN — ông giáo (GM-1230)` | Cần map sang `Voice ID` ElevenLabs *(chờ Owner)* | Ấm, điềm tĩnh, tự giễu duyên ở `SC02–SC48`; trầm phẳng không gồng từ `SC50` |
| LaoHac | `LÃO HẠC` | 46 | `Lão Hạc (224)` | Cần map sang `Voice ID` ElevenLabs *(chờ Owner)* | Nam già miền Bắc mộc mạc, hiền ấm, chậm, nén đau (không rung giả) |
| VoOngGiao | `VỢ ÔNG GIÁO` | 18 | `Vợ ông giáo (128)` | Cần map sang `Voice ID` ElevenLabs *(chờ Owner)* | Nữ trung niên thực tế, gọn câu, cứng miệng mà thương người |
| BinhTu | `BINH TƯ` | 13 | `Binh Tư (245)` | Cần map sang `Voice ID` ElevenLabs *(chờ Owner)* | Nam nông dân thật thà, hơi cộc đầu truyện, vỡ òa ân hận ở `SC86` |
| NguoiBanCa | `NGƯỜI BÁN CÁ` | 6 | `Người bán cá (229)` | Cần map sang `Voice ID` ElevenLabs *(chờ Owner)* | Nam bán cá chợ quê (`chú`, **cấm** gọi `cô`), tươi tỉnh nhanh nhẹn |
| HocTro | `HỌC TRÒ` | 5 | `Học trò (238)` | Cần map sang `Voice ID` ElevenLabs *(chờ Owner)* | Bé trai học trò làng, trong trẻo, hỏi tự nhiên |
| NguoiGaVuon | `NGƯỜI GẠ MUA VƯỜN` | 4 | `Người gạ mua vườn (nam, chờ cast)` | **Chưa cast** *(chờ Owner)* | Nam trung niên nói ngọt khôn khéo kiểu môi giới đất |
| HangXom | `HÀNG XÓM` | 3 | `Hàng xóm (nam đại diện, chờ cast)` | **Chưa cast** *(chờ Owner)* | Nam dân làng, tò mò đầu ngõ |
| NguoiMuaCho | `NGƯỜI MUA CẬU VÀNG` | 2 | `Người mua Cậu Vàng (nam, chờ cast)` | **Chưa cast** *(chờ Owner)* | Nam khách mua chó, nói bình thường thản nhiên (làm cảnh đau hơn) |

### 1b. Chỉ đạo Giọng đọc & Âm thanh Tổng thể (`AI Voice & Audio Direction Brief`)

> `NGƯỜI DẪN` là ông giáo hàng xóm — kể như người trong cuộc ngồi nhớ lại một người đã mất, không đọc kiểu phát thanh viên cũng không diễn sân khấu. Nửa đầu (`SC02–SC48`) giữ ấm, nhẹ nhàng, có nét cười tự giễu khi ông giáo thua lý trước cậu Vàng và vợ. Từ `SC49` hạ nhịp; từ `SC50` đến hết `SC94` (`[NO-HUMOR ZONE]`) đọc bình thản, sạch sẽ, không rung giọng giả, không gồng bi lụy — để chính chữ và khoảng nghỉ tự cắt vào người nghe. Không nhạc lấn lời; không hiệu ứng cười giả.

---

## 2. Từ điển Phiên âm & Xử lý Phát âm (`Pronunciation Glossary`)

| Từ ngữ gốc | Dạng đọc TTS | Hướng dẫn đọc & lưu ý | Mốc kiểm nghe (`T-ID`) |
| :--- | :--- | :--- | :--- |
| `Lão Hạc` | `Lão Hạc` | Rõ thanh ngã `Lão`, nặng gọn `Hạc` | `T002, T007, T395` |
| `Cậu Vàng` | `Cậu Vàng` | Không nhấn giễu sau `SC49` | `T007, T216, T402` |
| `Binh Tư` | `Binh Tư` | Thanh ngang, dứt gọn | `T001, T332, T337` |
| `ba mươi đồng` | `ba mươi đồng` | Giữ trọn số chữ theo kịch bản, không đổi thành chữ số | `T302, T303, T305, T307, T310, T313` |
| `năm đồng` | `năm đồng` | Không đọc nuốt âm `n/l` | `T223, T230` |
| `ba sào` | `ba sào` | Rõ phụ âm `s` / phân biệt vùng miền nhất quán theo giọng đã chọn | `T388` |
| `bột đắng` | `bột đắng` | Đọc phẳng, không kịch hóa rùng rợn | `T004, T337` |
| `Nam Cao · 1943` | `Nam Cao · một chín bốn ba` | Chỉ dùng ở thẻ/giới thiệu nếu bổ sung; **không** nêu năm sinh | `Epilogue` |

---

## 3. Quy ước Ngắt nghỉ & Chỉ đạo Diễn xuất theo Cụm Beat

- **1 luồng duy nhất (`§4`):** Mỗi `T-ID` là 1 khối ```` ```text ```` khớp nguyên văn lời thoại `05_SCRIPT.md`, gắn tối đa `1` Audio Tag `eleven_v4` ở đầu câu khi thật sự cần sắc thái. Bản gốc `[[...]]` tiếng Việt từ `LH-VI-SCRIPT-51` được giữ trong ghi chú `*(`gốc: ...`)*` để truy vết.
- **Khoảng lặng tách ngoài file âm thanh:** Không chèn `<break>` / `[pause]` / `ngắt 0,2s` vào nội dung TTS. Các dấu nghỉ lớn (`1,20–2,20 s`) đặt tại `timeline.json` đúng bảng `05_SCRIPT.md`.
- **Rà soát `107` đoạn thoại trích lồng trong `NGƯỜI DẪN`:** Ghi chú `Sửa giọng` từ `LH-VI-SCRIPT-51` được bảo lưu ở từng cụm dưới đây để chủ dự án chọn khi dựng: **(A)** giữ nguyên `1` file `NGƯỜI DẪN` (tiết kiệm, liền mạch như tự sự ông giáo), hoặc **(B)** tách hậu tố `.a/.b` gán sang giọng nhân vật tương ứng (chỉ tách sau khi chủ dự án duyệt `K2` & chi phí; lưu ý Request Stitching không nối mượt giữa `2` `voice_id` khác nhau).

### 3a. Chỉ đạo Diễn xuất Từng Cụm Beat (`5` Yếu tố Bắt buộc)

| Cụm / Cảnh | Dải `T-ID` | Ý đồ diễn xuất | Trạng thái cảm xúc | Thái độ người kể | Ngữ điệu, nhịp & ngắt nghỉ | Điểm chuyển / `[NO-HUMOR ZONE]` |
| :--- | :---: | :--- | :--- | :--- | :--- | :--- |
| `SC01` | `T001–T005` | Hook tin dữ ngay giây đầu | Gấp → sững lặng | Người chứng bàng hoàng | Binh Tư gấp; câu cuối `T005` chậm rơi xuống | **`[NO-HUMOR ZONE]`** mở đầu |
| `SC02–SC10` | `T006–T049` | Mở tính cách lão, Cậu Vàng, vợ ông giáo, lớp học, chợ cá | Ấm, duyên, tự giễu nhẹ | Người bạn kể hóm hỉnh | Nhịp thoại gọn `0,45 s`, nhấn nhẹ cuối câu tự trào | `Mode A` — cấm đùa lên phận con đi xa |
| `SC11–SC24` | `T050–T115` | Kể chuyện con trai, đám cưới hụt, lời hứa giữ vườn & tiền | Ấm pha lo âu kín | Tôn trọng, bắt đầu lắng | `SC12` chậm xuống; `SC17–SC21` mở nhẹ hài làng xóm | Chạm `SC12` giữ tiết chế |
| `SC25–SC39` | `T116–T177` | Đói kém, lão ốm, bát cháo chia đôi, gạ mua vườn | Lo lắng → nén chịu | Thương nhưng bất lực | Chậm dần, khoảng nghỉ dài hơn giữa câu | Không tag cười/đùa khi lão ốm |
| `SC40–SC48` | `T178–T214` | Cậu gầy không bỏ đi, chăm kỹ như sắp chia tay, chữ `mai` | Bất an dồn nén | Ân hận ngầm | Nhịp đều nặng dần tới `T214` | Rút sạch yếu tố hài |
| `SC49` | `T215–T219` | Gọi cậu về ăn — cú phản bội không muốn làm | Vỡ nhẹ, chững lại | Sững sờ, né nhìn | Đọc chậm, giữ lặng trước `T219` | **ĐỆM CHUYỂN GIỌNG** |
| `SC50–SC68` | `T220–T300` | Cậu bị đưa đi, đêm khóc, mọi câu đùa hết hạn, từ chối tiền | Đau nén, gầy mòn | Phẳng, nghiêm, nâng niu | Tốc độ giảm, nghỉ cuối cảnh `1,50–2,20 s` | **`[NO-HUMOR ZONE]`** (`0` tag hài) |
| `SC69–SC76` | `T301–T331` | Gửi `30` đồng & giấy vườn, quét sân sạch, lời chào cuối | Thanh thản lạ thường | Linh cảm nhưng không kịp | Mộc mạc, không báo trước kiểu bi lụy | **`[NO-HUMOR ZONE]`** |
| `SC77–SC84` | `T332–T365` | Xin bột đắng, đèn tắt sớm, sáng hôm sau cửa mở | Căng lặng → lạnh buốt | Tự trách chậm rãi | `T337–T341` đọc phẳng, `SC84` nghỉ dài `2,20 s` | **`[NO-HUMOR ZONE]`** |
| `SC85–SC94` | `T366–T406` | Hậu sự, Binh Tư khóc, giấy vườn chờ người về, câu hỏi cuối | Lắng sâu, mở ra yên | Chân thành, không giảng đạo | Đều, ấm rất nhẹ ở `SC93–SC94`, thả vào Epilogue | **`[NO-HUMOR ZONE]`** tới hết tập |

---

## 4. Kịch bản Giọng đọc theo Cảnh (`D-212` · Single Source + `eleven_v4` Audio Tags)

*(Mỗi câu là một khối ```` ```text ```` gắn đúng đường dẫn `voice/<T-ID>_<slug>_sc<NN>.wav`. Lời thoại giữ nguyên văn 100% `05_SCRIPT.md`; `0` thẻ `BANNED_TAGS`; `0` IPA.)*

### `SC01` (`152` tiếng) — `Cụ Hạc không còn nữa rồi` · `T001–T005` · `[NO-HUMOR ZONE]`
- **Diễn xuất:** Hook giật: tin dữ đến ngay giây đầu, rồi mới quay lại ngày còn cười được với nhau.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `chén trà chạm bàn gỗ, cổng tre/cửa gỗ kẽo kẹt` · giữ nhịp lặng room tone nhẹ, cấm hiệu ứng/nhạc vui

**`T001`** (`Narrator`) -> `voice/T001_Narrator_sc01.wav` *(`gốc: [kể] [gấp dần]`)*
```text
[sober] Sáng hôm ấy, tôi đang cầm chén trà còn nóng thì cổng nhà bỗng bị đập dồn dập. Tôi còn chưa kịp hỏi ai đấy thì Binh Tư đã xông vào rồi, mặt tái mét, cứ như người vừa nhìn thấy điều không nên nhìn vậy.
```

**`T002`** (`BinhTu`) -> `voice/T002_BinhTu_sc01.wav` *(`gốc: [gấp] [nghẹn]`)*
```text
[sad] Ông giáo ơi! Cụ Hạc... cụ Hạc không còn nữa rồi ông ạ!
```

**`T003`** (`Narrator`) -> `voice/T003_Narrator_sc01.wav` *(`gốc: [dồn] [lên]`)*
```text
[sober] Chén trà trên tay tôi chao đi. Tôi hỏi dồn: đêm qua cụ còn sang nhà tôi cơ mà, còn ngồi nói chuyện hẳn hoi, sao sáng nay lại đã thành ra thế này chứ?
```

**`T004`** (`BinhTu`) -> `voice/T004_BinhTu_sc01.wav` *(`gốc: [chùng] [ngắt 0,2s tại dấu …]`)*
```text
[sober] Cụ xin gói bột đắng của tôi... rồi cụ ăn mất rồi.
```

**`T005`** (`Narrator`) -> `voice/T005_Narrator_sc01.wav` *(`gốc: [chậm] [xuống]`)*
```text
Cả sân im phăng phắc. Tôi vốn là thầy giáo cả làng, quen giảng giải mọi điều, vậy mà lúc ấy lại không nói nổi một chữ nào. Trà thì còn nóng, còn người hàng xóm thì đã thành người của buổi sáng hôm qua rồi.
```

### `SC02` (`201` tiếng) — `Cậu nghe thấy đấy` · `T006–T011`
- **Diễn xuất:** Giới thiệu tác phẩm/tác giả sớm (VO-011) sau hook; hài tình huống: thầy giáo bị cậu chó nhìn cho quê.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T007 tách đoạn trích sau “Lão Hạc ngẩng lên, khẽ nói:” sang giọng Lão Hạc 224. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `tiếng chân/đuôi chó trên sân đất`

**`T006`** (`Narrator`) -> `voice/T006_Narrator_sc02.wav` *(`gốc: [kể] [ấm dần]`)*
```text
[warmly] Muốn hiểu vì sao một ông lão hiền lành như thế lại chọn cách ra đi dữ dội đến vậy, thì phải quay lại cái ngày tôi còn cười lão. Hôm ấy nắng ấm, sân nhà lão vàng như mật, còn tôi thì buột miệng trêu một câu rất vô tâm.
```

**`T007`** (`Narrator`) -> `voice/T007_Narrator_sc02.wav` *(`gốc: [tự giễu]`)*
```text
[dryly] Tôi bảo: cậu gì mà cậu, chó thôi mà. Lão Hạc ngẩng lên, khẽ nói: ông giáo gọi thế thì cậu nghe thấy đấy, cậu buồn đấy ông ạ.
```

**`T008`** (`Narrator`) -> `voice/T008_Narrator_sc02.wav` *(`gốc: [cười trong giọng] [ngắt 0,2s trước punchline]`)*
```text
[chuckles] Tôi bật cười, hỏi lại: cậu buồn thật à, hay là cụ buồn thay cho cậu thế? Lão đáp tỉnh bơ một câu mà tôi còn nhớ mãi.
```

**`T010`** (`Narrator`) -> `voice/T010_Narrator_sc02.wav` *(`gốc: [quê] [cười trong giọng]`)*
```text
[dryly] Cậu Vàng ngước mắt nhìn tôi, đúng cái kiểu: thầy giáo mà ăn nói thế à, hết cứu rồi. Tôi im luôn. Bị một cậu chó nhìn cho quê như thế, đấy là lần đầu tiên trong đời dạy học của tôi.
```

**`T011`** (`Narrator`) -> `voice/T011_Narrator_sc02.wav` *(`gốc: [kể] [xuống cuối]`)*
```text
Đó là Lão Hạc của Nam Cao, còn tôi thì là ông giáo hàng xóm của lão. Nhà tôi sát vách, sáng nào cũng nghe cậu Vàng sủa chào mặt trời. Vậy mà điều quan trọng nhất về lão thì tôi lại biết sau cùng, biết khi đã quá muộn rồi.
```

### `SC03` (`131` tiếng) — `Hai suất, sòng phẳng` · `T012–T015`
- **Diễn xuất:** Setup hài hai suất cơm; punchline “sòng phẳng”, reaction ông giáo không có suất.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T013 tách đoạn trích sau “Lão bảo:” sang giọng Lão Hạc 224 (+1 đoạn trích nữa trong cùng VO, tách lần lượt đúng người nói). Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `bát sứ, đũa chạm nhẹ, chõng tre cọt kẹt nhẹ, tiếng chân/đuôi chó trên sân đất`

**`T012`** (`Narrator`) -> `voice/T012_Narrator_sc03.wav` *(`gốc: [kể] [cười nhẹ]`)*
```text
[chuckles] Nhà lão có hai suất cơm, sòng phẳng đến mức tôi phải bật cười. Hai cái bát đặt cạnh nhau trên chõng, một bát thì có đầu cá, còn một bát thì chỉ có muối vừng thôi. Nhìn thôi đã thấy ai mới là nhân vật chính trong nhà này rồi.
```

**`T013`** (`Narrator`) -> `voice/T013_Narrator_sc03.wav` *(`gốc: [hỏi–đáp trong lời dẫn]`)*
```text
Tôi hỏi: sao cậu lại được phần ngon hơn cụ thế? Lão bảo: cậu thì trông nhà cả ngày, còn lão thì chỉ đi làm thuê thôi. Tôi hỏi tiếp: thế cụ làm gì cả ngày ạ? Lão nói: tôi thì trông cậu, phân công rõ ràng mà.
```

**`T015`** (`Narrator`) -> `voice/T015_Narrator_sc03.wav` *(`gốc: [cười trong giọng] [xuống]`)*
```text
[chuckles] Cậu ngước nhìn tôi như hỏi: thế ông giáo có suất không? Không đâu. Ở nhà lão, khách quý đến mấy cũng không chen được vào biên chế hai miệng ăn đâu.
```

### `SC04` (`105` tiếng) — `Phải phép với ai` · `T016–T018`
- **Diễn xuất:** Giải nghĩa chữ “cậu”: hài nhẹ chuyển sang cảm động, gieo động cơ con trai vắng mặt.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T016 tách đoạn trích sau “Lão bảo:” sang giọng Lão Hạc 224; T017 tách đoạn trích sau “Lão đáp:” sang giọng Lão Hạc 224. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `tiếng chân/đuôi chó trên sân đất`

**`T016`** (`Narrator`) -> `voice/T016_Narrator_sc04.wav` *(`gốc: [thắc mắc]`)*
```text
[curious] Tôi vẫn thắc mắc vì sao lão lại gọi con chó là Cậu Vàng, trịnh trọng như gọi một người trong họ vậy. Lão bảo: nó là của con trai lão để lại, nên gọi cậu cho phải phép.
```

**`T017`** (`Narrator`) -> `voice/T017_Narrator_sc04.wav` *(`gốc: [tỉnh bơ]`)*
```text
[dryly] Tôi hỏi: phép với ai ạ? Lão đáp: với cậu chứ còn ai nữa, tỉnh bơ như chuyện hiển nhiên vậy. Tôi gật theo ngay, sợ mình lại thất lễ với cậu.
```

**`T018`** (`Narrator`) -> `voice/T018_Narrator_sc04.wav` *(`gốc: [chậm] [ấm] [xuống]`)*
```text
Sau này tôi mới hiểu, chữ cậu lão gọi không phải để đùa đâu. Đó là cách một người cha gọi phần còn lại của con mình, cho căn nhà đỡ trống mà thôi.
```

### `SC05` (`126` tiếng) — `Mặt ông hứa rồi` · `T019–T022`
- **Diễn xuất:** Hài vợ chồng: setup khuyên/hứa, pause trước punchline “mặt ông thì… hứa rồi chứ còn gì nữa”, giữ đủ từ nối thì…thì/nhưng/đâu/chứ.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T019 tách đoạn trích sau “Bà hỏi:” sang giọng Vợ ông giáo 128; T021 tách đoạn trích sau “Vợ tôi bảo:” sang giọng Vợ ông giáo 128; T022 tách đoạn trích sau “Vợ hỏi:” sang giọng Vợ ông giáo 128. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `bước chân trên nền đất và gió qua rào`

**`T019`** (`Narrator`) -> `voice/T019_Narrator_sc05.wav` *(`gốc: [kể] [tự giễu]`)*
```text
[dryly] Ở nhà tôi thì lại khác. Vợ tôi chỉ cần nhìn mặt là biết tôi sắp sang nhà lão, và ngân sách nhà sắp thủng một lỗ vì lòng thương rồi. Bà hỏi: ông lại sang nhà lão Hạc đấy à? Tôi chống chế: tôi sang khuyên lão thôi mà.
```

**`T021`** (`Narrator`) -> `voice/T021_Narrator_sc05.wav` *(`gốc: [cười trong giọng]`)*
```text
[chuckles] Tôi kêu: mặt tôi viết chữ à? Vợ tôi bảo: viết còn rõ hơn cả chữ ông dạy trên bảng ấy chứ. Ở nhà, người chấm bài cho tôi là vợ tôi, mà bà chấm thì gắt hơn cả tôi chấm học trò.
```

**`T022`** (`Narrator`) -> `voice/T022_Narrator_sc05.wav` *(`gốc: [ấm] [cười nhẹ]`)*
```text
[chuckles] Vợ hỏi: thế mai ông có sang nữa không? Tôi đáp: sang chứ, mặt tôi hứa rồi mà. Bà chẳng cần xem sổ sách đâu, chỉ xem mặt tôi thôi là đủ rồi.
```

### `SC06` (`94` tiếng) — `Ai trông cụ` · `T023–T024`
- **Diễn xuất:** Callback phân công: cậu trông lão, nỗi buồn cũng có người trực ca; hài tinh tế, ấm.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T023 tách đoạn trích sau “Lão cười:” sang giọng Lão Hạc 224. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `tiếng chân/đuôi chó trên sân đất`

**`T023`** (`Narrator`) -> `voice/T023_Narrator_sc06.wav` *(`gốc: [ấm] [liệt kê có nhịp]`)*
```text
Có lần tôi hỏi: cụ trông cậu Vàng, thế ai trông cụ ạ? Lão cười: cậu trông tôi chứ còn ai nữa. Tôi buồn thì cậu nằm cạnh, tôi vui thì cậu chạy quanh sân, tôi ốm thì cậu nằm im, nhà cần yên thì cậu biết ngay.
```

**`T024`** (`Narrator`) -> `voice/T024_Narrator_sc06.wav` *(`gốc: [tự giễu] [xuống nhẹ]`)*
```text
[dryly] Nghe lão phân công, tôi bỗng thấy nhà mình mới là nơi thiếu tổ chức. Ở nhà lão, đến nỗi buồn cũng có người trực ca cơ mà. Còn nhà tôi thì một người phân công, một người nghe, mà người nghe ấy lại là tôi.
```

### `SC07` (`153` tiếng) — `Cậu thuộc bài hơn cả lớp` · `T025–T028`
- **Diễn xuất:** Hài lớp học, sân khấu học trò: đứa hay hỏi là bé trai, thoại giao tiếp trực tiếp với thầy.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T026 cắt phần trích câu hỏi khỏi giọng người dẫn (chỉ giữ khung “…Đứa hay hỏi nhất lớp hỏi:”), học trò 238 đọc một lần ở T027, không đọc trùng. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `lớp học làng buổi sáng, tiếng gió tán đa và sân nắng ngoài cửa sổ` · FOLEY `tiếng chân/đuôi chó trên sân đất`

**`T025`** (`Narrator`) -> `voice/T025_Narrator_sc07.wav` *(`gốc: [kể] [nhanh nhẹ]`)*
```text
Lớp học của tôi nằm sát sân nhà lão, nên cậu Vàng thành bạn học bất đắc dĩ của cả lớp. Tôi giảng bài, trẻ con nghe được nửa câu, còn nửa câu còn lại thì chúng ngó sang sân, nơi cậu nằm phơi nắng, tai vểnh lên như đang nghe giảng thật vậy.
```

**`T026`** (`Narrator`) -> `voice/T026_Narrator_sc07.wav` *(`gốc: [nghiêm giả]`)*
```text
[dryly] Tôi hỏi cả lớp: ai thuộc bài rồi nào? Cả lớp im. Chỉ có cậu sủa một tiếng, rõ ràng nhất. Đứa hay hỏi nhất lớp hỏi: cậu có phải học bài không thầy?
```

**`T027`** (`HocTro`) -> `voice/T027_HocTro_sc07.wav` *(`gốc: [hồn nhiên] [lên cuối]`)*
```text
[curious] Cậu có phải học bài không hả thầy?
```

**`T028`** (`Narrator`) -> `voice/T028_Narrator_sc07.wav` *(`gốc: [cười trong giọng] [tự giễu]`)*
```text
[chuckles] Tôi đáp: cậu thuộc rồi, các em lo học đi. Sức hút của thầy giáo mà thua một cậu chó nằm ngủ thì đúng là toang, không cần cãi nữa. Cả lớp học bài, cậu thì học cách nằm yên, ấy thế mà đứa được thầy khen hôm ấy lại là đứa không cầm bút cơ đấy.
```

### `SC08` (`221` tiếng) — `Đầu cá và lời mặc cả` · `T029–T039`
- **Diễn xuất:** Sân khấu người bán cá nam: hỏi–đáp giao tiếp thật, tươi tỉnh chợ sớm, lão gọi “chú” cấm “cô”; callback gói lá chuối/hai miệng ăn.
- **Âm thanh / nhịp cảnh:** AMB `chợ quê sáng sớm xa, tiếng người rì rào không rõ lời` · FOLEY `tiếng chân/đuôi chó trên sân đất`

**`T029`** (`Narrator`) -> `voice/T029_Narrator_sc08.wav` *(`gốc: [kể] [chậm]`)*
```text
Chợ sớm hôm ấy, lão đếm tiền trong lòng bàn tay, đếm đi rồi lại đếm lại. Người bán cá nhìn lão, rồi nhìn cậu Vàng ngồi ngoan bên sạp, cười mà hỏi.
```

**`T030`** (`NguoiBanCa`) -> `voice/T030_NguoiBanCa_sc08.wav` *(`gốc: [tươi tỉnh] [rôm rả] [lên]`)*
```text
[warmly] Cụ Hạc đấy à! Cụ lấy đầu cá này không ạ? Hôm nay tôi để rẻ cho cụ đấy nhé!
```

**`T031`** (`LaoHac`) -> `voice/T031_LaoHac_sc08.wav` *(`gốc: [chậm] [ngắt 0,2s tại dấu …]`)*
```text
[measured] Ừ... để tôi đếm lại đã nhé. Bấy nhiêu này... đã đủ chưa hả chú?
```

**`T032`** (`NguoiBanCa`) -> `voice/T032_NguoiBanCa_sc08.wav` *(`gốc: [tươi tỉnh] [nhanh]`)*
```text
[warmly] Đủ rồi cụ ạ, đủ rồi! Mà cụ mua cho cậu, hay là mua cho cụ thế ạ?
```

**`T033`** (`LaoHac`) -> `voice/T033_LaoHac_sc08.wav` *(`gốc: [hiền] [ấm]`)*
```text
[warmly] Mua cho cả nhà mà. Nhà tôi có hai miệng ăn cơ mà.
```

**`T034`** (`NguoiBanCa`) -> `voice/T034_NguoiBanCa_sc08.wav` *(`gốc: [tươi tỉnh] [trêu nhẹ]`)*
```text
[warmly] Hai miệng ăn mà chỉ có một đầu cá thôi à? Thế thì chia sao hả cụ?
```

**`T036`** (`NguoiBanCa`) -> `voice/T036_NguoiBanCa_sc08.wav` *(`gốc: [tươi tỉnh] [dặn dò]`)*
```text
[warmly] Thế thì để tôi gói kỹ vào lá chuối cho cậu nhé! Cụ cầm chắc tay vào, mang về kẻo cậu ở nhà chờ lâu đấy!
```

**`T037`** (`LaoHac`) -> `voice/T037_LaoHac_sc08.wav` *(`gốc: [ấm] [cười nhẹ]`)*
```text
[warmly] Ừ, cảm ơn chú nhé. Cậu mà thấy gói lá chuối thì mừng lắm đấy.
```

**`T038`** (`Narrator`) -> `voice/T038_Narrator_sc08.wav` *(`gốc: [kể] [chậm]`)*
```text
Người bán buộc sợi lạt thật chặt, gói kỹ như gói quà cưới vậy, rồi mới đưa tận tay cho lão.
```

**`T039`** (`Narrator`) -> `voice/T039_Narrator_sc08.wav` *(`gốc: [chậm] [xuống] [ngắt lặng sau câu cuối]`)*
```text
Hai miệng ăn, một người một cậu, nghe thì như chuyện đùa vậy thôi. Chỉ có lão mới biết đó là cách lão giữ mình không cô độc. Ở chợ nghèo, sự tử tế thường được buộc bằng một sợi lạt rất chặt.
```

### `SC09` (`166` tiếng) — `Bát canh của nhà bên kia` · `T040–T044`
- **Diễn xuất:** Callback “mặt hứa rồi”: vợ cứng miệng mà mềm tay, gieo lòng tốt của nhà ông giáo.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T041 tách đoạn trích sau “Bà đáp tỉnh bơ:” sang giọng Vợ ông giáo 128. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `cổng tre/cửa gỗ kẽo kẹt, bát sứ, đũa chạm nhẹ, tiếng than/củi lách tách khẽ`

**`T040`** (`Narrator`) -> `voice/T040_Narrator_sc09.wav` *(`gốc: [kể]`)*
```text
Tối hôm ấy, vợ tôi nấu canh rồi múc riêng ra một bát, để ngay ngắn trên mâm. Tôi còn chưa kịp nói gì thì bà đã bảo: bát ấy là của nhà bên kia đấy, ông đừng có giả vờ không biết nhé.
```

**`T041`** (`Narrator`) -> `voice/T041_Narrator_sc09.wav` *(`gốc: [tự giễu]`)*
```text
[dryly] Tôi hỏi: sao bà biết tôi định sang nhà lão thế? Bà đáp tỉnh bơ: mặt ông lại hứa rồi chứ còn gì nữa, giấu ai được đâu.
```

**`T042`** (`VoOngGiao`) -> `voice/T042_VoOngGiao_sc09.wav` *(`gốc: [tỉnh bơ]`)*
```text
[dryly] Ông sang thì sang đi, nhưng bưng cho khéo vào nhé. Đổ ra đường là tôi không nấu lại đâu đấy.
```

**`T043`** (`Narrator`) -> `voice/T043_Narrator_sc09.wav` *(`gốc: [cười trong giọng]`)*
```text
[chuckles] Hóa ra người hứa giúp đâu chỉ có mình tôi. Vợ tôi thì miệng cứng như đá, vậy mà tay vẫn múc thêm canh, còn gắp thêm mấy miếng rau non nữa cơ.
```

**`T044`** (`Narrator`) -> `voice/T044_Narrator_sc09.wav` *(`gốc: [ấm]`)*
```text
Bát canh ấy chưa sang đến nhà lão, nhưng lòng vợ tôi thì đã sang trước rồi. Ở nhà tôi, ngân sách có thủng thì thủng, chứ bát canh của nhà bên kia thì chưa bao giờ bị cắt đâu.
```

### `SC10` (`162` tiếng) — `Chỗ của cậu, không ai giành` · `T045–T049`
- **Diễn xuất:** Hài trật tự bữa cơm: cậu là chủ nhà, khách là thầy giáo; ấm áp trước khi đời lão thắt lại.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T046 tách đoạn trích sau “Lão đáp:” sang giọng Lão Hạc 224. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `cổng tre/cửa gỗ kẽo kẹt, bát sứ, đũa chạm nhẹ, chõng tre cọt kẹt nhẹ`

**`T045`** (`Narrator`) -> `voice/T045_Narrator_sc10.wav` *(`gốc: [kể]`)*
```text
Có hôm lão mời tôi ở lại ăn cơm, bảo là ăn với tôi và cậu cho vui. Tôi ngồi xuống chõng thì cậu Vàng cũng ngồi đúng chỗ của cậu, thẳng lưng, nghiêm trang như chủ nhà tiếp khách vậy.
```

**`T046`** (`Narrator`) -> `voice/T046_Narrator_sc10.wav` *(`gốc: [cười trong giọng]`)*
```text
[chuckles] Tôi hỏi: tôi ngồi đây có phạm phép của cậu không ạ? Lão đáp: ông là khách, còn cậu là chủ nhà, không sao đâu ông giáo ạ.
```

**`T047`** (`LaoHac`) -> `voice/T047_LaoHac_sc10.wav` *(`gốc: [hiền]`)*
```text
[warmly] Ông cứ ăn đi nhé. Cậu nó không giành chỗ của khách đâu, nó chỉ giữ chỗ của nó thôi.
```

**`T048`** (`Narrator`) -> `voice/T048_Narrator_sc10.wav` *(`gốc: [cười nhẹ]`)*
```text
[chuckles] Không ai giành chỗ của ai, trật tự còn hơn lớp học của tôi nữa cơ. Lão gắp rau cho tôi trước, rồi mới gắp phần cho cậu, chậm rãi mà công bằng, như sợ ai trong nhà phải tủi thân vậy.
```

**`T049`** (`Narrator`) -> `voice/T049_Narrator_sc10.wav` *(`gốc: [xuống nhẹ]`)*
```text
Bữa cơm nghèo hôm ấy tôi nhớ mãi, không phải vì món gì ngon đâu. Tôi nhớ vì trong bữa cơm ấy, không một miệng ăn nào bị bỏ quên cả.
```

### `SC11` (`190` tiếng) — `Con cụ đâu, sao bặt thư` · `T050–T055`
- **Diễn xuất:** Mở động cơ chính: con trai bặt thư, vườn và cậu là của con để lại; hook giữ vườn/giữ tiền.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T052 tách đoạn trích sau “Lão bảo:” sang giọng Lão Hạc 224; T053 tách đoạn trích sau “Lão đáp:” sang giọng Lão Hạc 224; T055 tách đoạn trích sau “Lão đáp:” sang giọng Lão Hạc 224. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `cổng tre/cửa gỗ kẽo kẹt, tiếng chân/đuôi chó trên sân đất`

**`T050`** (`Narrator`) -> `voice/T050_Narrator_sc11.wav` *(`gốc: [kể]`)*
```text
Tôi hỏi khẽ: con cụ đi xa lâu chưa, dạo này có thư về không ạ? Lão nhìn ra cổng một lúc rồi mới đáp, giọng trầm hẳn xuống.
```

**`T051`** (`LaoHac`) -> `voice/T051_LaoHac_sc11.wav` *(`gốc: [trầm]`)*
```text
[sober] Nó đi đồn điền cao su cũng năm sáu năm rồi ông ạ. Trước thì còn có thư, nó xin ở lại làm thêm một hạn nữa.
```

**`T052`** (`Narrator`) -> `voice/T052_Narrator_sc11.wav` *(`gốc: [kể]`)*
```text
Tôi hỏi tiếp: thế còn bây giờ thì sao hả cụ? Lão bảo: khoảng một năm nay thì bặt giấy má hẳn rồi, nên tôi lo lắm, đêm nào cũng lo.
```

**`T053`** (`Narrator`) -> `voice/T053_Narrator_sc11.wav` *(`gốc: [chậm]`)*
```text
Tôi hỏi: cụ lo nó ốm, hay lo nó quên nhà quên cha? Lão đáp: lo cả hai ông ạ, lo cái nào cũng không ngủ được đâu.
```

**`T054`** (`LaoHac`) -> `voice/T054_LaoHac_sc11.wav` *(`gốc: [chậm]`)*
```text
[measured] Cậu Vàng là của nó để lại, vườn ba sào cũng là của nó. Tôi thì chỉ giữ cả hai thôi, chờ ngày nó quay về mà nhận lại.
```

**`T055`** (`Narrator`) -> `voice/T055_Narrator_sc11.wav` *(`gốc: [xuống]`)*
```text
Tôi hỏi: nếu nó không về thì sao hả cụ? Lão đáp: thì tôi chờ đến khi không chờ được nữa chứ biết làm sao. Cánh cổng trống mỗi sáng, với lão, là một lá thư không chữ mà lão vẫn đọc bằng mắt mỗi ngày.
```

### `SC12` (`184` tiếng) — `Đám cưới hụt` · `T056–T060`
- **Diễn xuất:** Hồi tưởng nguyên nhân con trai bỏ đi; cô gái không thoại, không bịa số phận.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T057 tách đoạn trích sau “Lão bảo:” sang giọng Lão Hạc 224. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `tiếng than/củi lách tách khẽ, tiếng vải sột soạt nhẹ`

**`T056`** (`Narrator`) -> `voice/T056_Narrator_sc12.wav` *(`gốc: [kể]`)*
```text
Lão kể rằng con trai lão thương một cô gái trong làng, nhưng nhà gái thách cưới nặng quá. Nó muốn bán vườn lấy tiền cưới vợ, còn lão thì ngăn lại, vì vườn là của để dành cho chính nó sau này.
```

**`T057`** (`Narrator`) -> `voice/T057_Narrator_sc12.wav` *(`gốc: [chậm]`)*
```text
Tôi hỏi: sao cụ không bán đi, cưới vợ chẳng phải việc lớn lắm sao? Lão bảo: bán vườn rồi thì lấy gì mà sống, cưới xong hai đứa lại trắng tay à ông giáo?
```

**`T058`** (`Narrator`) -> `voice/T058_Narrator_sc12.wav` *(`gốc: [chậm]`)*
```text
Hôm ấy, cô gái bên bếp lặng lẽ gói chiếc khăn lại, đặt xuống rồi không ngẩng lên nữa. Chàng trai nhìn gói khăn rất lâu, lâu đến mức tôi nghe kể mà cũng thấy nặng trong ngực.
```

**`T059`** (`Narrator`) -> `voice/T059_Narrator_sc12.wav` *(`gốc: [xuống]`)*
```text
Rồi nó giận cha, bỏ làng đi đồn điền cao su từ ngày ấy. Cô gái sau này ra sao thì lão không kể, còn tôi thì cũng không dám hỏi thêm đâu.
```

**`T060`** (`Narrator`) -> `voice/T060_Narrator_sc12.wav` *(`gốc: [nghẹn nhẹ]`)*
```text
[sad] Một đám cưới hụt, vậy mà đổi lấy mấy năm chờ đợi của một người cha. Gói khăn đặt xuống nhẹ lắm, thế mà mấy năm sau, cả nhà lão vẫn chưa nhấc lên nổi.
```

### `SC13` (`164` tiếng) — `Tiền của con, không đụng vào` · `T061–T065`
- **Diễn xuất:** Khóa nguyên tắc giữ tiền: lời khuyên vô tâm của ông giáo đối đầu lời hứa của lão.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T063 tách đoạn trích sau “Lão đáp:” sang giọng Lão Hạc 224. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `cổng tre/cửa gỗ kẽo kẹt, đồng xu/túi vải đặt nhẹ, giấy cũ sột soạt`

**`T061`** (`Narrator`) -> `voice/T061_Narrator_sc13.wav` *(`gốc: [kể]`)*
```text
Tôi hỏi: giữ vườn, giữ tiền cho đứa con bặt tin như thế, thì cụ sống bằng gì hả cụ? Rồi tôi khuyên rất nhanh, rất vô tâm: cụ giữ tiền làm gì cho khổ, cứ tiêu đi cho khỏe người đã chứ.
```

**`T062`** (`LaoHac`) -> `voice/T062_LaoHac_sc13.wav` *(`gốc: [chậm]`)*
```text
[measured] Không được đâu ông giáo ạ. Tiền ấy là của nó, tôi chỉ giữ hộ thôi, sao tôi tiêu của nó cho đặng.
```

**`T063`** (`Narrator`) -> `voice/T063_Narrator_sc13.wav` *(`gốc: [kể]`)*
```text
Tôi hỏi: nó về lúc nào còn chưa biết cơ mà, cụ giữ mãi thế sao được? Lão đáp: nó về còn phải cưới vợ, dựng nhà, lo tương lai nữa chứ ông.
```

**`T064`** (`LaoHac`) -> `voice/T064_LaoHac_sc13.wav` *(`gốc: [chậm]`)*
```text
[measured] Tôi sống bằng tay tôi thôi. Tay còn làm được thì tôi còn tự lo được, ông yên tâm nhé.
```

**`T065`** (`Narrator`) -> `voice/T065_Narrator_sc13.wav` *(`gốc: [tự giễu]`)*
```text
[dryly] Tôi gật gù cho qua chuyện, vì lúc ấy tôi nghĩ lão gàn. Mãi sau này tôi mới hiểu, câu khuyên của tôi nghe hợp lý lắm, nhưng là hợp lý theo kiểu người chưa từng phải giữ hộ tương lai cho ai bao giờ.
```

### `SC14` (`149` tiếng) — `Vườn của con, tôi trông hộ` · `T066–T070`
- **Diễn xuất:** Vườn xanh đối lập người gầy: lão tự nhận mình chỉ là người trông hộ.
- **Âm thanh / nhịp cảnh:** AMB `vườn quê ban ngày, gió lay lá cây và chim xa` · FOLEY `cổng tre/cửa gỗ kẽo kẹt, giấy cũ sột soạt, tiếng cuốc đất nhẹ/nước tưới rau`

**`T066`** (`Narrator`) -> `voice/T066_Narrator_sc14.wav` *(`gốc: [kể]`)*
```text
Ai khen vườn đẹp thì lão cũng cười mà bảo: vườn của con tôi đấy, tôi chỉ trông hộ thôi. Tôi hỏi: trông hộ mà sao cụ chăm kỹ hơn vườn của mình thế?
```

**`T067`** (`LaoHac`) -> `voice/T067_LaoHac_sc14.wav` *(`gốc: [ấm]`)*
```text
[warmly] Của nó nên càng phải chăm kỹ hơn ông ạ. Nó về mà thấy vườn hoang thì nó buồn, tôi không đành đâu.
```

**`T068`** (`Narrator`) -> `voice/T068_Narrator_sc14.wav` *(`gốc: [kể]`)*
```text
Luống rau thì thẳng, bờ cỏ thì sạch, cây nào cũng được lão chăm đến nơi đến chốn. Tôi hỏi: cụ mệt không, nghỉ tay một lúc đi đã?
```

**`T069`** (`LaoHac`) -> `voice/T069_LaoHac_sc14.wav` *(`gốc: [chậm]`)*
```text
[measured] Nghỉ thì cỏ nó lên mất ông ạ. Tôi làm chậm thôi, nhưng ngày nào cũng làm, thế là vườn nó xanh.
```

**`T070`** (`Narrator`) -> `voice/T070_Narrator_sc14.wav` *(`gốc: [xuống]`)*
```text
Ba sào vườn xanh tốt dần lên, còn người trông vườn thì gầy đi từng mùa. Lúc ấy tôi còn nghĩ lão gàn, vậy mà cả làng đều biết: trông hộ mà chăm hơn của mình, chỉ có lão Hạc thôi.
```

### `SC15` (`145` tiếng) — `Gói cá trong lá chuối` · `T071–T075`
- **Diễn xuất:** Hài ấm mùa gặt: lương của cậu trả bằng cơm; callback gói lá chuối cảnh 08.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T072 tách đoạn trích sau “Người ta trêu:” sang giọng Hàng xóm (chờ cast nam) (+1 đoạn trích nữa trong cùng VO, tách lần lượt đúng người nói); T073 tách đoạn trích sau “Lão đáp tỉnh bơ:” sang giọng Lão Hạc 224. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `bát sứ, đũa chạm nhẹ`

**`T071`** (`Narrator`) -> `voice/T071_Narrator_sc15.wav` *(`gốc: [kể]`)*
```text
Mùa gặt, chủ ruộng đãi thợ bữa cơm có cá kho. Lão ăn một nửa, còn một nửa thì gói vào lá chuối, cất kỹ trong tay nải như cất của quý vậy.
```

**`T072`** (`Narrator`) -> `voice/T072_Narrator_sc15.wav` *(`gốc: [cười trong giọng]`)*
```text
[chuckles] Người ta trêu: cụ để dành cho ai mà kỹ thế hả cụ? Lão cười: để dành cho cậu ở nhà chứ ai, cậu trông nhà cả ngày cơ mà.
```

**`T073`** (`Narrator`) -> `voice/T073_Narrator_sc15.wav` *(`gốc: [cười trong giọng]`)*
```text
[chuckles] Tôi hỏi: cậu trông nhà thế có lương không hả cụ? Lão đáp tỉnh bơ: lương trả bằng cơm ông ạ, không thiếu một bữa nào đâu.
```

**`T074`** (`LaoHac`) -> `voice/T074_LaoHac_sc15.wav` *(`gốc: [tỉnh bơ]`)*
```text
[dryly] Cậu nó làm việc của cậu, tôi làm việc của tôi. Thế là sòng phẳng rồi, ông giáo nhỉ?
```

**`T075`** (`Narrator`) -> `voice/T075_Narrator_sc15.wav` *(`gốc: [ấm]`)*
```text
Cả sân cười, tôi cũng cười theo mà chưa hiểu gì cả. Lá chuối xanh, đầu cá nhỏ, cậu Vàng chờ ở cổng: hạnh phúc của nhà lão, gói lại chỉ vừa một bàn tay thôi.
```

### `SC16` (`128` tiếng) — `Đêm trăng, hai người bạn già` · `T076–T079`
- **Diễn xuất:** Truyền cảm: lão kể chuyện con cho cậu nghe, cậu là người nghe thay con.
- **Âm thanh / nhịp cảnh:** AMB `đêm làng Bắc Bộ tĩnh, tiếng dế ngoài vườn tre và gió nhẹ` · FOLEY `cổng tre/cửa gỗ kẽo kẹt, tiếng chân/đuôi chó trên sân đất`

**`T076`** (`Narrator`) -> `voice/T076_Narrator_sc16.wav` *(`gốc: [kể chậm]`)*
```text
Đêm trăng sáng, lão ngồi ngoài sân kể chuyện cho cậu nghe. Chuyện con trai hồi nhỏ, chuyện vườn ba sào, rồi chuyện mai mốt cưới vợ cho nó, kể chậm rãi như kể cho một người bạn già vậy.
```

**`T077`** (`Narrator`) -> `voice/T077_Narrator_sc16.wav` *(`gốc: [ấm]`)*
```text
Cậu nằm nghe, tai vểnh lên, mắt nhìn lão không chớp. Tôi nghe qua hàng rào mà không dám lên tiếng, sợ làm vỡ buổi trò chuyện của hai người bạn già ấy.
```

**`T078`** (`LaoHac`) -> `voice/T078_LaoHac_sc16.wav` *(`gốc: [thủ thỉ]`)*
```text
[warmly] Mai mốt nó về, cậu còn nhớ nó không hả cậu? Cậu phải ngoan nhé, đừng sủa nó đấy.
```

**`T079`** (`Narrator`) -> `voice/T079_Narrator_sc16.wav` *(`gốc: [ấm]`)*
```text
Cậu vẫy đuôi, thế là lão cười như vừa được trả lời thật vậy. Đêm trăng, một người một cậu ngồi cạnh nhau, không ai nói gì nhiều mà như đã kể hết chuyện đời rồi.
```

### `SC17` (`145` tiếng) — `Mượn cậu trông nhà` · `T080–T084`
- **Diễn xuất:** Sân khấu hàng xóm: cậu có vị thế trong xóm, đi làm cũng phải thưa chủ.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T080 tách đoạn trích sau “Hàng xóm sang nhờ:” sang giọng Hàng xóm (chờ cast nam); T082 tách đoạn trích sau “Lão đáp:” sang giọng Lão Hạc 224; T084 tách đoạn trích sau “Lão bảo:” sang giọng Lão Hạc 224. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `cổng tre/cửa gỗ kẽo kẹt, tiếng chân/đuôi chó trên sân đất`

**`T080`** (`Narrator`) -> `voice/T080_Narrator_sc17.wav` *(`gốc: [kể]`)*
```text
Hàng xóm sang nhờ: cụ cho cậu trông nhà hộ cháu một buổi được không ạ? Cậu nghe thế thì nhìn lão ngay, chờ lão gật đầu rồi mới đứng dậy, chứ không tự ý đi đâu.
```

**`T081`** (`LaoHac`) -> `voice/T081_LaoHac_sc17.wav` *(`gốc: [hiền]`)*
```text
[warmly] Sang trông nhà người ta thì phải ngoan nhé cậu. Trông cho kỹ vào, đừng để ai lấy mất thứ gì đấy.
```

**`T082`** (`Narrator`) -> `voice/T082_Narrator_sc17.wav` *(`gốc: [cười trong giọng]`)*
```text
[chuckles] Tôi hỏi: cậu đi làm thuê cũng phải xin phép nữa à cụ? Lão đáp: cậu có chủ cơ mà, đi đâu cũng phải thưa chứ ông giáo.
```

**`T083`** (`HangXom`) -> `voice/T083_HangXom_sc17.wav` *(`gốc: [lên]`)*
```text
[curious] Cụ ơi, mai cậu có sang trông nữa không ạ? Nhà cháu quen có cậu rồi, vắng cậu là không yên tâm đâu.
```

**`T084`** (`Narrator`) -> `voice/T084_Narrator_sc17.wav` *(`gốc: [cười trong giọng]`)*
```text
[chuckles] Lão bảo: phải hỏi cậu đã, cậu gật thì mới đi được. Tối cậu về, được thưởng miếng cá kho, đúng kiểu nhân viên an ninh nhận lương, cả xóm đều công nhận hẳn hoi.
```

### `SC18` (`170` tiếng) — `Binh Tư bị cậu xét duyệt` · `T085–T089`
- **Diễn xuất:** Giới thiệu Binh Tư và nếp sống đối nghịch; hài xét duyệt, gieo mầm cho cảnh 77–79.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T087 tách đoạn trích sau “Lão đáp nhạt:” sang giọng Lão Hạc 224 (+2 đoạn trích nữa trong cùng VO, tách lần lượt đúng người nói); T088 tách đoạn trích sau “Lão đáp:” sang giọng Lão Hạc 224. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `cổng tre/cửa gỗ kẽo kẹt, tiếng chân/đuôi chó trên sân đất`

**`T085`** (`Narrator`) -> `voice/T085_Narrator_sc18.wav` *(`gốc: [kể]`)*
```text
Binh Tư ở cuối xóm, người to khỏe, tiếng nói vang như chuông. Làng đồn anh ta hay lấy vặt của người ta, nên lão Hạc không ưa, còn cậu Vàng thì xét duyệt anh ta kỹ nhất xóm.
```

**`T086`** (`BinhTu`) -> `voice/T086_BinhTu_sc18.wav` *(`gốc: [lên]`)*
```text
[curious] Cậu nhà cụ xét duyệt khách kỹ thật đấy! Tôi đứng đây từ nãy mà cậu vẫn chưa cho qua cổng ông giáo ạ.
```

**`T087`** (`Narrator`) -> `voice/T087_Narrator_sc18.wav` *(`gốc: [kể]`)*
```text
Lão đáp nhạt: cậu trông nhà quen rồi, anh thông cảm nhé. Binh Tư hỏi: thế cụ không cho tôi vào à? Lão bảo: anh cứ vào, còn cậu sủa là việc của cậu cơ mà.
```

**`T088`** (`Narrator`) -> `voice/T088_Narrator_sc18.wav` *(`gốc: [chậm]`)*
```text
Sau tôi hỏi lão: sao cụ không ưa anh Binh Tư thế? Lão đáp: anh ta hay lấy vặt của người ta, tay chân không sạch, cậu sủa là cậu ngửi thấy điều không ngay đấy.
```

**`T089`** (`Narrator`) -> `voice/T089_Narrator_sc18.wav` *(`gốc: [cười nhẹ]`)*
```text
[chuckles] Hai người hai nếp sống, khó mà thân nhau được. Gặp cậu Vàng, người láu cá đến mấy cũng phải đi đứng cho đàng hoàng, không thì bị xét duyệt từ đầu đến chân ngay.
```

### `SC19` (`125` tiếng) — `Gà lạc và tiếng sủa cả xóm` · `T090–T093`
- **Diễn xuất:** Hàng xóm vừa kêu vừa khen: dư luận làng vô tâm chứ không ác.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T092 tách đoạn trích sau “Hàng xóm đáp:” sang giọng Hàng xóm (chờ cast nam). Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `cổng tre/cửa gỗ kẽo kẹt, tiếng chân/đuôi chó trên sân đất`

**`T090`** (`Narrator`) -> `voice/T090_Narrator_sc19.wav` *(`gốc: [kể]`)*
```text
Sáng ấy gà nhà ai lạc vào vườn, cậu Vàng sủa vang cả xóm. Lão chạy ra dỗ: thôi nào cậu, gà người ta lạc vào thôi mà, đừng làm cả xóm giật mình chứ.
```

**`T091`** (`HangXom`) -> `voice/T091_HangXom_sc19.wav` *(`gốc: [lên]`)*
```text
[curious] Cụ giữ cậu kỹ vào nhé, cả xóm giật mình hết cả rồi! Mà nói thật, cậu trông vườn giỏi thật đấy cụ ạ.
```

**`T092`** (`Narrator`) -> `voice/T092_Narrator_sc19.wav` *(`gốc: [cười trong giọng]`)*
```text
[chuckles] Tôi hỏi: giỏi thế sao các bác còn kêu? Hàng xóm đáp: kêu vì giật mình, còn khen vì yên tâm, hai việc khác nhau mà ông giáo.
```

**`T093`** (`Narrator`) -> `voice/T093_Narrator_sc19.wav` *(`gốc: [ấm]`)*
```text
Vừa phàn nàn vừa công nhận, nhân viên an ninh của xóm được cả xóm nể như thế đấy. Cậu không chỉ trông một nhà đâu, cậu trông luôn giấc ngủ của mấy nhà bên cạnh cơ mà.
```

### `SC20` (`165` tiếng) — `Đầu ngõ bàn tán` · `T094–T098`
- **Diễn xuất:** Dư luận làng + gieo mầm người gạ vườn; lão đi xuyên qua lời bàn tán.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T095 tách đoạn trích sau “Lão đáp:” sang giọng Lão Hạc 224. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `đường đất làng vắng buổi sớm/chiều, gió qua lũy tre` · FOLEY `tiếng chân/đuôi chó trên sân đất`

**`T094`** (`Narrator`) -> `voice/T094_Narrator_sc20.wav` *(`gốc: [kể]`)*
```text
Đầu ngõ, người làng bàn tán: thương cậu hơn người, giữ tiền cho đứa con xa tít, không biết còn hay mất ra sao mà giữ làm gì. Lão đi qua nghe hết, vậy mà không cãi một câu, chỉ dắt cậu đi thẳng.
```

**`T095`** (`Narrator`) -> `voice/T095_Narrator_sc20.wav` *(`gốc: [kể]`)*
```text
Tôi hỏi khẽ: cụ không giận à? Lão đáp: giận thì cậu buồn theo sau, thôi ông giáo ạ, giận làm gì cho mệt.
```

**`T096`** (`Narrator`) -> `voice/T096_Narrator_sc20.wav` *(`gốc: [kể]`)*
```text
Cuối đám bàn tán, người gạ mua vườn đứng nghe từ nãy, mắt cứ nhìn về phía vườn nhà lão. Hắn hỏi nhỏ một câu mà lúc ấy không ai để ý.
```

**`T097`** (`NguoiGaVuon`) -> `voice/T097_NguoiGaVuon_sc20.wav` *(`gốc: [khẽ]`)*
```text
[measured] Vườn nhà cụ ấy mấy sào nhỉ các bác? Đất ấy mà bán đi thì cũng được khối tiền đấy chứ.
```

**`T098`** (`Narrator`) -> `voice/T098_Narrator_sc20.wav` *(`gốc: [xuống]`)*
```text
Không ai trả lời hắn cả. Lão dắt cậu đi thẳng, không ngoái lại lần nào. Đầu ngõ người ta bàn tán nhanh hơn gió, chỉ có lão là chậm, chậm đến mức không nghe thấy mình đã thành câu chuyện của cả làng.
```

### `SC21` (`111` tiếng) — `Tôi cũng từng cười` · `T099–T102`
- **Diễn xuất:** Ông giáo tự soi: người dạy học trò đừng trêu bạn khác mình lại cười lão.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T099 tách đoạn trích sau “Vợ tôi hỏi:” sang giọng Vợ ông giáo 128. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `cổng tre/cửa gỗ kẽo kẹt`

**`T099`** (`Narrator`) -> `voice/T099_Narrator_sc21.wav` *(`gốc: [kể]`)*
```text
Vợ tôi hỏi: ông cười lão như thế, ông đã hiểu lão chưa? Tôi đáp: tôi cười trong bụng thôi, có nói ra đâu mà bà lo.
```

**`T100`** (`VoOngGiao`) -> `voice/T100_VoOngGiao_sc21.wav` *(`gốc: [khẽ]`)*
```text
[measured] Học trò trêu bạn khác mình thì ông mắng ngay. Vậy mà về nhà, ông lại cười lão khác mình, ông thấy có được không?
```

**`T101`** (`Narrator`) -> `voice/T101_Narrator_sc21.wav` *(`gốc: [xuống]`)*
```text
Tôi im luôn, câu ấy tôi không trả lời được đâu. Tôi cũng từng cười lão, cười rất duyên, rất thầy giáo nữa cơ.
```

**`T102`** (`Narrator`) -> `voice/T102_Narrator_sc21.wav` *(`gốc: [tự giễu]`)*
```text
[dryly] Sau này nhớ lại, cái duyên ấy mới là thứ làm tôi xấu hổ nhất. Người ta khác mình một chút là mình cười, vậy mà mình lại tưởng mình hiểu đời hơn người ta.
```

### `SC22` (`161` tiếng) — `Chải lông, dặn cậu đón chủ` · `T103–T107`
- **Diễn xuất:** Tưởng tượng ngày con về và đám cưới chỉ là mơ của lão, nói rõ là tưởng tượng.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T105 tách đoạn trích sau “Lão bảo:” sang giọng Lão Hạc 224. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `cổng tre/cửa gỗ kẽo kẹt, tiếng chân/đuôi chó trên sân đất`

**`T103`** (`Narrator`) -> `voice/T103_Narrator_sc22.wav` *(`gốc: [kể chậm]`)*
```text
Chiều nào lão cũng chải lông, bắt rận cho cậu, chải kỹ như chải cho một đứa trẻ. Cậu ngửa bụng lim dim như khách quý, còn lão thì thủ thỉ dặn dò đủ điều.
```

**`T104`** (`LaoHac`) -> `voice/T104_LaoHac_sc22.wav` *(`gốc: [thủ thỉ]`)*
```text
[warmly] Mai mốt con tôi về, cậu phải ngoan nhé. Đừng sủa nó, nó là chủ của cậu đấy, cậu nhớ chưa?
```

**`T105`** (`Narrator`) -> `voice/T105_Narrator_sc22.wav` *(`gốc: [ấm]`)*
```text
Lão bảo: nó về thì nhà mình đông vui, tôi cưới vợ cho nó, rồi có cháu bế, cậu trông cháu, phân công rõ ràng. Trong tưởng tượng của lão, cổng mở ra, bóng con trai đứng xa xa ngoài ngõ.
```

**`T106`** (`Narrator`) -> `voice/T106_Narrator_sc22.wav` *(`gốc: [chậm]`)*
```text
Bên bếp, cô gái năm ấy lại gói khăn, lần này thì ngẩng lên cười. Nhưng tưởng tượng đẹp đến đâu thì sân nhà lão vẫn chỉ có lão và cậu thôi, không có ai khác đâu.
```

**`T107`** (`Narrator`) -> `voice/T107_Narrator_sc22.wav` *(`gốc: [xuống]`)*
```text
Tôi từng nghĩ lão gàn. Giờ nghĩ lại, tôi chỉ thấy một người cha đang tự ru mình bằng những điều chưa biết có đến hay không.
```

### `SC23` (`124` tiếng) — `Ngày giỗ, cậu không sủa` · `T108–T111`
- **Diễn xuất:** Nỗi vắng trong nhà lão: vợ mất, con đi xa, may còn cậu.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T109 tách đoạn trích sau “Lão đáp:” sang giọng Lão Hạc 224; T110 tách đoạn trích sau “Lão bảo:” sang giọng Lão Hạc 224. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `gian nhà lá nhỏ sáng trong ngày giỗ, tiếng gió nhẹ ngoài cửa` · FOLEY `bát sứ, đũa chạm nhẹ, tiếng chân/đuôi chó trên sân đất`

**`T108`** (`Narrator`) -> `voice/T108_Narrator_sc23.wav` *(`gốc: [kể chậm]`)*
```text
Ngày giỗ vợ, lão làm mâm cơm đơn sơ, thắp nén hương rồi ngồi lặng rất lâu. Cậu Vàng nằm dưới hiên, hôm ấy không sủa một tiếng nào, như cũng biết nhà đang có người vắng mặt vậy.
```

**`T109`** (`Narrator`) -> `voice/T109_Narrator_sc23.wav` *(`gốc: [khẽ]`)*
```text
Tôi sang thắp hương, hỏi khẽ: cụ nhớ bà lắm à? Lão đáp: nhớ chứ ông giáo, nhà vắng từ ngày bà ấy đi cơ mà.
```

**`T110`** (`Narrator`) -> `voice/T110_Narrator_sc23.wav` *(`gốc: [kể]`)*
```text
Tôi hỏi: rồi con cụ đi nữa, nhà càng vắng thêm phải không ạ? Lão bảo: may mà còn cậu, cậu giữ nhà, giữ cả tôi nữa đấy.
```

**`T111`** (`Narrator`) -> `voice/T111_Narrator_sc23.wav` *(`gốc: [xuống]`)*
```text
Có những nỗi nhớ, hỏi thêm chỉ làm người ta đau thêm thôi. Hôm ấy tôi ngồi cạnh lão một lúc, không khuyên gì cả, chỉ ngồi yên như cậu vậy.
```

### `SC24` (`126` tiếng) — `Ngóng thư đầu ngõ` · `T112–T115`
- **Diễn xuất:** Chữ “mai” gieo mầm: thư không đến, lão vẫn chờ sang ngày khác.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T112 tách đoạn trích sau “Lão hỏi người đưa thư:” sang giọng Lão Hạc 224; T113 tách đoạn trích sau “Lão cười trừ:” sang giọng Lão Hạc 224; T114 tách đoạn trích sau “Lão đáp:” sang giọng Lão Hạc 224. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `đêm làng Bắc Bộ tĩnh, tiếng dế ngoài vườn tre và gió nhẹ` · FOLEY `bát sứ, đũa chạm nhẹ, tiếng chân/đuôi chó trên sân đất`

**`T112`** (`Narrator`) -> `voice/T112_Narrator_sc24.wav` *(`gốc: [kể]`)*
```text
Lão hỏi người đưa thư: hôm nay có thư của con tôi không hả chú? Người đưa thư lắc đầu rồi đi tiếp sang nhà khác, còn lão thì vẫn ngồi lại đầu ngõ với cậu.
```

**`T113`** (`Narrator`) -> `voice/T113_Narrator_sc24.wav` *(`gốc: [ấm]`)*
```text
Cậu ngồi cạnh lão, cũng ngóng theo con đường, tai vểnh lên như đang chờ thật vậy. Lão cười trừ: chắc thư lạc đường thôi, mai nó đến ấy mà.
```

**`T114`** (`Narrator`) -> `voice/T114_Narrator_sc24.wav` *(`gốc: [kể]`)*
```text
Tôi hỏi: mai nào hả cụ, mai nào thì thư đến? Lão đáp: mai nào cũng được ông giáo ạ, miễn là nó đến thôi.
```

**`T115`** (`Narrator`) -> `voice/T115_Narrator_sc24.wav` *(`gốc: [xuống]`)*
```text
Một năm bặt tin, chữ mai ấy nặng dần lên từng ngày. Ngóng thư đầu ngõ, lão nhìn con đường dài hơn nhìn bát cơm, mà đường thì vẫn trống, còn cơm thì nguội dần.
```

### `SC25` (`119` tiếng) — `Vợ tôi nhìn xa hơn tôi` · `T116–T119`
- **Diễn xuất:** Vợ thấy trước điều sắp gãy: túng đến mức phải chọn; hook hồi sau.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T118 tách đoạn trích sau “Bà đáp:” sang giọng Vợ ông giáo 128; T119 tách đoạn trích sau “Bà bảo:” sang giọng Vợ ông giáo 128. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `cổng tre/cửa gỗ kẽo kẹt, bát sứ, đũa chạm nhẹ`

**`T116`** (`Narrator`) -> `voice/T116_Narrator_sc25.wav` *(`gốc: [kể]`)*
```text
Tối về tôi kể vợ nghe chuyện cậu Vàng cả xóm đều nể. Vợ tôi cười một lúc, rồi bỗng trầm xuống, hỏi một câu làm tôi khựng lại.
```

**`T117`** (`VoOngGiao`) -> `voice/T117_VoOngGiao_sc25.wav` *(`gốc: [lo]`)*
```text
[sober] Nhà lão túng dần như thế, ông không thấy sao? Cậu giỏi thế thì lão càng không nỡ xa cậu đâu, ông ạ.
```

**`T118`** (`Narrator`) -> `voice/T118_Narrator_sc25.wav` *(`gốc: [kể]`)*
```text
Tôi hỏi: xa gì, lão với cậu ở với nhau mãi cơ mà? Bà đáp: túng đến mức phải chọn đấy ông, không phải cứ thương là giữ được đâu.
```

**`T119`** (`Narrator`) -> `voice/T119_Narrator_sc25.wav` *(`gốc: [kể]`)*
```text
Tôi hỏi: túng đến mức nào hả bà? Bà bảo: ông chờ mà xem, đừng cười lão nữa. Tôi im luôn, vì vợ tôi nhìn xa hơn tôi nhiều, xa đến mức tôi không dám nhìn theo.
```

### `SC26` (`115` tiếng) — `Mái dột, cậu sợ bẩn` · `T120–T123`
- **Diễn xuất:** Mưa dầm, vườn ngập: lão lo vườn và cậu trước lo mình.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T122 tách đoạn trích sau “Lão đáp:” sang giọng Lão Hạc 224. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `mưa quê gõ mái lá/rạ, giọt rơi hiên đất` · FOLEY `tiếng chân/đuôi chó trên sân đất`

**`T120`** (`Narrator`) -> `voice/T120_Narrator_sc26.wav` *(`gốc: [kể]`)*
```text
Mưa dầm mấy ngày, vườn ngập, đường làng lầy lội. Lão đội nón rách ra khơi rãnh nước cho luống rau, còn cậu Vàng thì đứng dưới hiên nhìn, không dám xuống bùn đâu.
```

**`T121`** (`LaoHac`) -> `voice/T121_LaoHac_sc26.wav` *(`gốc: [cười hiền]`)*
```text
[warmly] Cậu sợ bẩn, còn tôi thì sợ vườn hỏng. Mỗi người sợ một thứ, thế là huề nhé cậu.
```

**`T122`** (`Narrator`) -> `voice/T122_Narrator_sc26.wav` *(`gốc: [kể]`)*
```text
Tôi hỏi: cụ ướt hết rồi, vào nhà đi đã chứ? Lão đáp: vườn của con tôi, hỏng một luống tôi cũng xót lắm ông giáo ạ.
```

**`T123`** (`Narrator`) -> `voice/T123_Narrator_sc26.wav` *(`gốc: [xuống nhẹ]`)*
```text
Mái nhà dột, lão lấy chậu hứng nước, vậy mà vẫn lo vườn trước, lo cậu ướt trước khi lo mình lạnh. Thứ tự ưu tiên trong nhà ấy, chưa bao giờ thay đổi cả.
```

### `SC27` (`129` tiếng) — `Việc thuê thưa dần` · `T124–T127`
- **Diễn xuất:** Kinh tế thắt lại: không ai gọi việc, suất cậu vẫn không bị cắt.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T125 tách đoạn trích sau “Lão cười hiền:” sang giọng Lão Hạc 224. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `bước chân trên nền đất và gió qua rào`

**`T124`** (`Narrator`) -> `voice/T124_Narrator_sc27.wav` *(`gốc: [kể]`)*
```text
Mùa màng thất bát, việc thuê thưa dần theo mưa nắng. Lão chờ cả buổi đầu làng mà chẳng ai gọi, người ta đi qua chỉ gật đầu chào rồi đi tiếp thôi.
```

**`T125`** (`Narrator`) -> `voice/T125_Narrator_sc27.wav` *(`gốc: [kể]`)*
```text
Tôi hỏi: hôm nay không có việc à cụ? Lão cười hiền: không việc thì về trông cậu, cậu lại trông tôi, phân công rõ ràng mà ông giáo.
```

**`T126`** (`Narrator`) -> `voice/T126_Narrator_sc27.wav` *(`gốc: [ấm]`)*
```text
Về nhà, lão vẫn xới hai suất cơm như mọi ngày, không bớt đi suất nào cả. Suất của cậu Vàng thì không bao giờ bị cắt, dù việc thuê có thưa đến đâu đi nữa.
```

**`T127`** (`Narrator`) -> `voice/T127_Narrator_sc27.wav` *(`gốc: [xuống]`)*
```text
Việc thuê thưa dần, tiếng gọi lão ngoài ngõ cũng thưa theo. Chỉ có hai suất cơm trong nhà lão là vẫn đủ, đủ một cách bướng bỉnh đến xót lòng.
```

### `SC28` (`124` tiếng) — `Gạo đáy thùng` · `T128–T131`
- **Diễn xuất:** Nhà ông giáo cũng túng: lời khuyên suông đối đầu bát cháo thật.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T129 tách đoạn trích sau “Vợ tôi đáp ngay:” sang giọng Vợ ông giáo 128. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `tiếng than/củi lách tách khẽ`

**`T128`** (`Narrator`) -> `voice/T128_Narrator_sc28.wav` *(`gốc: [kể]`)*
```text
Nhà tôi cũng túng, gạo chỉ còn ở đáy thùng thôi. Vợ tôi vét gạo nấu cháo loãng cho hai vợ chồng, tiếng muỗng cạo nghe khô khốc đến khó chịu.
```

**`T129`** (`Narrator`) -> `voice/T129_Narrator_sc28.wav` *(`gốc: [kể]`)*
```text
Tôi nói: mai tôi sang khuyên lão tiêu bớt tiền dành dụm đi, giữ mãi thế khổ lắm. Vợ tôi đáp ngay: ông khuyên người ta, thế nhà mình đã lo xong chưa hả ông?
```

**`T130`** (`VoOngGiao`) -> `voice/T130_VoOngGiao_sc28.wav` *(`gốc: [tỉnh bơ]`)*
```text
[dryly] Ông sang thì mang bát cháo sang nhé. Đừng mang lời khuyên suông, lời khuyên không ăn được đâu ông ạ.
```

**`T131`** (`Narrator`) -> `voice/T131_Narrator_sc28.wav` *(`gốc: [xuống]`)*
```text
Câu hỏi ấy theo tôi sang tận nhà lão, theo cả vào giấc ngủ. Gạo chạm đáy thùng rồi mà lão vẫn chia phần cho cậu trước, như một thói quen không được phép nghèo theo vậy.
```

### `SC29` (`139` tiếng) — `Lời khuyên vô tâm` · `T132–T135`
- **Diễn xuất:** Ông giáo khuyên tiêu tiền của con, lão đáp một câu làm ông im cả tối.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T134 tách đoạn trích sau “Lão bảo:” sang giọng Lão Hạc 224; T135 tách đoạn trích sau “Vợ hỏi:” sang giọng Vợ ông giáo 128. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `chõng tre cọt kẹt nhẹ, tiếng chân/đuôi chó trên sân đất`

**`T132`** (`Narrator`) -> `voice/T132_Narrator_sc29.wav` *(`gốc: [kể]`)*
```text
Tôi sang nhà lão, nói một hơi: cụ cứ tiêu tiền của con đi, con cụ về thấy cụ khỏe là mừng rồi, tiền bạc tính sau cũng được cơ mà. Tôi nói nhanh lắm, nhanh như sợ lão kịp từ chối vậy.
```

**`T133`** (`Narrator`) -> `voice/T133_Narrator_sc29.wav` *(`gốc: [chậm]`)*
```text
Lão không cãi, chỉ vuốt đầu cậu Vàng chậm rãi. Rồi lão đáp khẽ: ông giáo nói nghe dễ lắm.
```

**`T134`** (`Narrator`) -> `voice/T134_Narrator_sc29.wav` *(`gốc: [kể]`)*
```text
Tôi hỏi: dễ ở chỗ nào hả cụ? Lão bảo: dễ vì tiền ấy không phải của ông, nên ông nói mới nhẹ như thế.
```

**`T135`** (`Narrator`) -> `voice/T135_Narrator_sc29.wav` *(`gốc: [xuống]`)*
```text
Tôi về nhà, câu ấy vướng trong đầu cả tối không gỡ ra được. Vợ hỏi: lão nói gì mà ông im thế? Tôi đáp: lão nói tiền không phải của tôi, bà ạ. Lời khuyên của tôi lúc ấy đúng hết, chỉ thiếu mỗi cái hiểu người đối diện thôi.
```

### `SC30` (`119` tiếng) — `Tiền ấy là lời hứa` · `T136–T139`
- **Diễn xuất:** Vợ giải nghĩa tiền của con là lời hứa, bắt tiêu là bắt thất hứa.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T136 tách đoạn trích sau “Vợ hỏi:” sang giọng Vợ ông giáo 128; T138 tách đoạn trích sau “Bà đáp:” sang giọng Vợ ông giáo 128. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `bước chân trên nền đất và gió qua rào`

**`T136`** (`Narrator`) -> `voice/T136_Narrator_sc30.wav` *(`gốc: [kể]`)*
```text
Vợ hỏi: ông khuyên lão tiêu tiền của con thật à? Tôi gật đầu, bà lắc đầu ngay: tiền ấy là lời hứa của lão đấy ông ạ, không phải tiền tiêu đâu.
```

**`T137`** (`VoOngGiao`) -> `voice/T137_VoOngGiao_sc30.wav` *(`gốc: [chậm]`)*
```text
[measured] Bắt lão tiêu là bắt lão thất hứa với con. Khổ mà giữ được lời hứa thì lão còn chỗ bấu víu, ông hiểu không?
```

**`T138`** (`Narrator`) -> `voice/T138_Narrator_sc30.wav` *(`gốc: [kể]`)*
```text
Tôi cãi yếu ớt: nhưng lão khổ quá bà ạ. Bà đáp: mất chỗ bấu víu thì lão ngã mất, ông đừng đẩy lão nữa nhé.
```

**`T139`** (`Narrator`) -> `voice/T139_Narrator_sc30.wav` *(`gốc: [chậm]`)*
```text
Tiền ấy không phải tiền đâu. Đó là lời hứa lão tự ký với con mình, mỗi ngày đói là một lần lão không xé bỏ chữ ký ấy, dù đói đến đâu đi nữa.
```

### `SC31` (`133` tiếng) — `Lão ốm, cậu giữ yên` · `T140–T143`
- **Diễn xuất:** Lão ốm sốt, cậu nằm im giữ yên cả nhà; hài tắt dần thành lo.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `cổng tre/cửa gỗ kẽo kẹt, chõng tre cọt kẹt nhẹ, tiếng chân/đuôi chó trên sân đất`

**`T140`** (`Narrator`) -> `voice/T140_Narrator_sc31.wav` *(`gốc: [kể]`)*
```text
Rồi lão ốm, sốt mấy ngày liền, người gầy rộc đi. Tôi đẩy cửa vào, hỏi: cậu sao thế, hôm nay không sủa à? Cậu dưới chõng nhìn tôi như xét duyệt, rồi lại nằm xuống, tai cụp hẳn.
```

**`T141`** (`Narrator`) -> `voice/T141_Narrator_sc31.wav` *(`gốc: [khẽ]`)*
```text
Tôi sờ trán lão, hỏi: cụ sốt từ bao giờ thế hả cụ? Lão yếu quá, chỉ lắc đầu không nói nổi, còn cậu thì nằm im không vẫy đuôi nữa.
```

**`T142`** (`Narrator`) -> `voice/T142_Narrator_sc31.wav` *(`gốc: [xuống nhẹ]`)*
```text
Phân công mới trong nhà lão là thế này: cậu giữ yên, còn lão giữ sức. Nhà yên đến mức nghe rõ tiếng gió qua hàng rào, yên một cách đáng lo lắm.
```

**`T143`** (`Narrator`) -> `voice/T143_Narrator_sc31.wav` *(`gốc: [chậm]`)*
```text
Lão ốm, cậu nằm im giữ yên cả căn nhà. Tôi đứng ở cửa nhìn vào mà không dám bước mạnh, sợ tiếng chân mình cũng làm lão mệt thêm.
```

### `SC32` (`128` tiếng) — `Bát cháo sang thăm` · `T144–T147`
- **Diễn xuất:** Bát cháo vợ nấu, tay lão run mà câu “tự lo được” không run; hook bậc thang.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T146 tách đoạn trích sau “Lão đáp:” sang giọng Lão Hạc 224. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `cổng tre/cửa gỗ kẽo kẹt, bát sứ, đũa chạm nhẹ, chõng tre cọt kẹt nhẹ`

**`T144`** (`Narrator`) -> `voice/T144_Narrator_sc32.wav` *(`gốc: [kể]`)*
```text
Tôi bưng cháo sang thăm, hỏi: cụ ốm sao không nhắn tôi một tiếng? Ăn ít cháo cho nóng đi cụ, cháo vợ tôi nấu đấy, bà dặn tôi đi khéo kẻo đổ.
```

**`T145`** (`LaoHac`) -> `voice/T145_LaoHac_sc32.wav` *(`gốc: [yếu]`)*
```text
[sad] Ốm xoàng thôi ông giáo ạ, tôi không dám làm phiền ông bà đâu. Nhà ông cũng chẳng dư dả gì cơ mà.
```

**`T146`** (`Narrator`) -> `voice/T146_Narrator_sc32.wav` *(`gốc: [ấm]`)*
```text
Tôi bảo: cụ cứ ăn đi, thiếu thì sang lấy thêm nhé, đừng ngại. Lão đáp: tôi tự lo được, ông yên tâm đi.
```

**`T147`** (`Narrator`) -> `voice/T147_Narrator_sc32.wav` *(`gốc: [chậm]`)*
```text
Tay lão run, bát cháo sóng sánh mãi không yên. Vậy mà giọng nói tự lo được thì không run chút nào, cứng đến mức tôi nghe mà lạnh cả người. Tiền thì vơi, người thì ốm, tôi tự hỏi lão sẽ cắt suất của ai trước đây.
```

### `SC33` (`136` tiếng) — `Thuốc đắng, cơm cho cậu trước` · `T148–T151`
- **Diễn xuất:** Hàng xóm mang thuốc; người ốm lo cơm cậu trước khi lo thuốc mình.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T151 tách đoạn trích sau “Lão đáp:” sang giọng Lão Hạc 224. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `cổng tre/cửa gỗ kẽo kẹt, bát sứ, đũa chạm nhẹ, tiếng than/củi lách tách khẽ`

**`T148`** (`Narrator`) -> `voice/T148_Narrator_sc33.wav` *(`gốc: [kể]`)*
```text
Hàng xóm mang thuốc lá sang, dặn: cụ sắc uống cho khỏe nhé, cậu còn chờ cụ xới cơm, cụ ốm lâu cậu buồn đấy. Người từng bàn tán đầu ngõ, nay lại mang thuốc sang, lòng tốt của làng vụng về mà thật.
```

**`T149`** (`Narrator`) -> `voice/T149_Narrator_sc33.wav` *(`gốc: [chậm]`)*
```text
Lão sắc thuốc, mùi đắng lan khắp gian nhà nhỏ. Cậu nằm cạnh bếp hắt hơi vì mùi thuốc, lão cười yếu ớt mà trêu cậu.
```

**`T150`** (`LaoHac`) -> `voice/T150_LaoHac_sc33.wav` *(`gốc: [hiền]`)*
```text
[warmly] Cậu cũng ốm theo tôi à? Thôi nằm yên đi nhé, tôi sắc xong rồi xới cơm cho cậu ngay đây.
```

**`T151`** (`Narrator`) -> `voice/T151_Narrator_sc33.wav` *(`gốc: [kể]`)*
```text
Tôi hỏi: cụ uống thuốc chưa hả cụ? Lão đáp: uống rồi ông ạ, giờ xới cơm cho cậu trước đã. Người ốm thì lo cho cậu ăn, còn cậu thì lo cho người ốm ngủ yên, phân công vẫn rõ ràng như ngày nào.
```

### `SC34` (`131` tiếng) — `Bát cháo chia đôi` · `T152–T155`
- **Diễn xuất:** Đỉnh ấm bi: nửa bát cho cậu, mọi câu đùa tự tắt.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T153 tách đoạn trích sau “Lão đáp:” sang giọng Lão Hạc 224. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `cổng tre/cửa gỗ kẽo kẹt, bát sứ, đũa chạm nhẹ, chõng tre cọt kẹt nhẹ`

**`T152`** (`Narrator`) -> `voice/T152_Narrator_sc34.wav` *(`gốc: [chậm]`)*
```text
Bát cháo ấy, lão ăn một nửa, còn một nửa thì cho cậu Vàng. Lão trút chậm lắm, như sợ phần của cậu vơi đi một thìa vậy.
```

**`T153`** (`Narrator`) -> `voice/T153_Narrator_sc34.wav` *(`gốc: [lo]`)*
```text
[sober] Tôi hỏi: cụ ăn nửa bát thế này thì lấy sức đâu mà khỏe hả cụ? Lão đáp: cậu ăn nửa thì cậu mới trông nhà được ông ạ, cậu đói thì nhà ai trông.
```

**`T154`** (`Narrator`) -> `voice/T154_Narrator_sc34.wav` *(`gốc: [ấm]`)*
```text
Cậu ăn chậm, thỉnh thoảng lại ngước lên nhìn lão, như kiểm tra xem lão có ăn phần của mình không. Mọi câu đùa trong đầu tôi tự tắt hết, tắt không cần ai bảo cả.
```

**`T155`** (`Narrator`) -> `voice/T155_Narrator_sc34.wav` *(`gốc: [nghẹn nhẹ]`)*
```text
[sad] Hai suất sòng phẳng, đến lúc ốm vẫn sòng phẳng như thế đấy. Bát cháo chia đôi, phần nào cũng ít, nhưng cách lão chia thì chưa bao giờ ít đi đâu.
```

### `SC35` (`134` tiếng) — `Bán vườn đi mà dưỡng bệnh` · `T156–T160`
- **Diễn xuất:** Người gạ vườn lẫn trong đoàn thăm bệnh gợi bán vườn lần một.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T158 tách đoạn trích sau “Lão lắc đầu ngay:” sang giọng Lão Hạc 224; T160 tách đoạn trích sau “Lão đáp:” sang giọng Lão Hạc 224. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `vườn quê ban ngày, gió lay lá cây và chim xa` · FOLEY `bước chân trên nền đất và gió qua rào`

**`T156`** (`Narrator`) -> `voice/T156_Narrator_sc35.wav` *(`gốc: [kể]`)*
```text
Hàng xóm sang thăm, người mang củ khoai, người mang mớ rau. Vậy mà cuối hiên, người gạ vườn cũng đứng đó, tay không, rồi buông một câu nghe rất thực tế.
```

**`T157`** (`NguoiGaVuon`) -> `voice/T157_NguoiGaVuon_sc35.wav` *(`gốc: [lên]`)*
```text
[curious] Cụ bán bớt vườn đi mà dưỡng bệnh chứ. Giữ vườn làm gì, sức khỏe mới là quan trọng, cụ nhỉ?
```

**`T158`** (`Narrator`) -> `voice/T158_Narrator_sc35.wav` *(`gốc: [chậm]`)*
```text
Hàng xóm nhìn nhau, không ai nói thêm câu nào. Lão lắc đầu ngay: vườn của con tôi, không bán được đâu anh ạ.
```

**`T159`** (`NguoiGaVuon`) -> `voice/T159_NguoiGaVuon_sc35.wav` *(`gốc: [lên]`)*
```text
[curious] Con cụ có về đâu mà giữ hả cụ? Nó đi mấy năm rồi, thư cũng bặt luôn rồi còn gì nữa.
```

**`T160`** (`Narrator`) -> `voice/T160_Narrator_sc35.wav` *(`gốc: [xuống]`)*
```text
Lão đáp: nó về hay không thì vườn vẫn là của nó, anh ạ. Mọi người về hết, bệnh ở lại, mà lời hứa cũng ở lại, ở lại dai hơn cả bệnh nữa cơ.
```

### `SC36` (`132` tiếng) — `Người gạ mua vườn` · `T161–T165`
- **Diễn xuất:** Gạ lần hai giá cao hơn, lão đóng cổng: bán vườn là bán chỗ con quay về.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T161 tách đoạn trích sau “Hắn bảo:” sang giọng Người gạ vườn (chờ cast nam). Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `vườn quê ban ngày, gió lay lá cây và chim xa` · FOLEY `cổng tre/cửa gỗ kẽo kẹt, tiếng chân/đuôi chó trên sân đất`

**`T161`** (`Narrator`) -> `voice/T161_Narrator_sc36.wav` *(`gốc: [kể]`)*
```text
Có người gạ mua vườn, nói ngọt như môi giới. Hắn bảo: bán vườn đi sống nhàn, tuổi cụ còn lo gì nữa, tôi trả cao hơn hôm qua, cụ nghĩ lại đi nhé.
```

**`T162`** (`LaoHac`) -> `voice/T162_LaoHac_sc36.wav` *(`gốc: [chậm]`)*
```text
[measured] Bán vườn rồi thì con tôi về ở đâu hả anh? Anh nói tôi nghe xem nào.
```

**`T163`** (`NguoiGaVuon`) -> `voice/T163_NguoiGaVuon_sc36.wav` *(`gốc: [nhanh]`)*
```text
[conversational] Lúc ấy tính sau cụ ạ, cụ cứ sướng trước đã chứ. Tiền cầm trong tay mới chắc, vườn để đó có ăn được đâu.
```

**`T164`** (`LaoHac`) -> `voice/T164_LaoHac_sc36.wav` *(`gốc: [chậm]`)*
```text
[measured] Bán vườn là bán chỗ con tôi quay về đấy anh ạ. Tôi không bán đâu, anh về đi nhé.
```

**`T165`** (`Narrator`) -> `voice/T165_Narrator_sc36.wav` *(`gốc: [xuống nhẹ]`)*
```text
Cậu Vàng đứng cạnh lão, cùng nhìn ra cổng, không sủa một tiếng nào. Người gạ về tay không, cổng nhà lão đóng lại yên tĩnh, yên như đóng một cánh cửa trong lòng mình vậy.
```

### `SC37` (`138` tiếng) — `Từng đồng một` · `T166–T169`
- **Diễn xuất:** Tiền dành dụm của lão vơi dần, tiền của con ở riêng không ai chạm.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T167 tách đoạn trích sau “Lão đáp:” sang giọng Lão Hạc 224. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `đồng xu/túi vải đặt nhẹ, tiếng chân/đuôi chó trên sân đất`

**`T166`** (`Narrator`) -> `voice/T166_Narrator_sc37.wav` *(`gốc: [kể]`)*
```text
Ốm nằm là không có tiền công, mà thứ gì cũng phải chi cả: thuốc men, gạo muối, dầu đèn, đồng nào cũng phải tính. Lão ăn vào tiền dành dụm của mình, từng đồng một, chậm rãi đến xót lòng.
```

**`T167`** (`Narrator`) -> `voice/T167_Narrator_sc37.wav` *(`gốc: [khẽ]`)*
```text
Tôi hỏi: tiền dành dụm còn nhiều không hả cụ? Lão đáp: còn đủ tính ông ạ, ông đừng lo cho tôi nhé.
```

**`T168`** (`Narrator`) -> `voice/T168_Narrator_sc37.wav` *(`gốc: [chậm]`)*
```text
Mỗi đồng tiêu đi, lão lặng rất lâu, lặng như vừa tiễn một ngày sống của mình ra khỏi nhà. Còn tiền của con thì ở riêng một góc, không ai được chạm vào, kể cả chính lão.
```

**`T169`** (`Narrator`) -> `voice/T169_Narrator_sc37.wav` *(`gốc: [xuống]`)*
```text
Từng đồng một, lão gom như gom từng ngày còn lại. Tôi nhìn túi tiền vơi dần mà không dám hỏi thêm, vì hỏi nữa chỉ làm lão phải nói dối cho tôi yên tâm thôi.
```

### `SC38` (`137` tiếng) — `Đêm đếm xu` · `T170–T173`
- **Diễn xuất:** Đêm quyết định thầm lặng: lão tính cả việc không muốn làm nhất.
- **Âm thanh / nhịp cảnh:** AMB `đêm làng Bắc Bộ tĩnh, tiếng dế ngoài vườn tre và gió nhẹ` · FOLEY `cổng tre/cửa gỗ kẽo kẹt, đồng xu/túi vải đặt nhẹ, tiếng chân/đuôi chó trên sân đất`

**`T170`** (`Narrator`) -> `voice/T170_Narrator_sc38.wav` *(`gốc: [chậm]`)*
```text
Đêm ấy lão đếm xu dưới đèn dầu, tiếng xu chạm nhau khẽ lắm. Lão tính tiền ăn, tính tiền của con, rồi tính cả việc không muốn làm nhất, tính đi tính lại đến khuya.
```

**`T171`** (`Narrator`) -> `voice/T171_Narrator_sc38.wav` *(`gốc: [rất chậm]`)*
```text
[measured] Cậu Vàng ngủ dưới chân lão, chẳng biết gì cả, thỉnh thoảng còn vẫy đuôi trong mơ. Đếm xong, lão ngồi lặng, tay đặt lên đầu cậu rất lâu.
```

**`T172`** (`Narrator`) -> `voice/T172_Narrator_sc38.wav` *(`gốc: [kể]`)*
```text
Còn tôi thì ngủ say tới sáng, không biết đêm ấy lão đã quyết điều gì. Đêm tính toán ấy, lão quyết một điều mà tôi không ngờ tới, quyết trong im lặng như mọi việc lão vẫn làm.
```

**`T173`** (`Narrator`) -> `voice/T173_Narrator_sc38.wav` *(`gốc: [xuống]`)*
```text
Tiếng kim loại nhỏ xíu mà nghe như tiếng thời gian gõ cửa vậy. Lão đếm tiền, còn tôi nghĩ lão đang đếm sức mình, đếm xem còn đủ bao nhiêu ngày nữa.
```

### `SC39` (`144` tiếng) — `Sợ nhất ăn hết tiền của con` · `T174–T177`
- **Diễn xuất:** Lão nói rõ nỗi sợ và úp mở “cách khác, không phiền ai”; hook treo.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T175 tách đoạn trích sau “Lão đáp:” sang giọng Lão Hạc 224; T176 tách đoạn trích sau “Lão bảo:” sang giọng Lão Hạc 224; T177 tách đoạn trích sau “Lão đáp:” sang giọng Lão Hạc 224. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `đồng xu/túi vải đặt nhẹ, chõng tre cọt kẹt nhẹ, tiếng chân/đuôi chó trên sân đất`

**`T174`** (`LaoHac`) -> `voice/T174_LaoHac_sc39.wav` *(`gốc: [chậm]`)*
```text
[measured] Tôi sợ nhất là ăn hết tiền của con ông giáo ạ. Tiền của nó, tôi chỉ giữ hộ thôi, không phải của tôi đâu.
```

**`T175`** (`Narrator`) -> `voice/T175_Narrator_sc39.wav` *(`gốc: [kể]`)*
```text
Tôi an ủi rất chung chung: con cụ về thấy cụ khỏe là mừng rồi, tiền bạc có là bao đâu ạ. Lão đáp: nó về mà vườn mất, tiền hết, thì tôi không muốn thế đâu.
```

**`T176`** (`Narrator`) -> `voice/T176_Narrator_sc39.wav` *(`gốc: [lo]`)*
```text
[sober] Tôi hỏi: thế cụ định thế nào hả cụ? Lão bảo: tôi tính cách khác rồi, để không phiền ai cả, ông yên tâm nhé.
```

**`T177`** (`Narrator`) -> `voice/T177_Narrator_sc39.wav` *(`gốc: [kể]`)*
```text
Tôi gật đầu, tưởng lão nghĩ ra cách làm thuê mới nào đó. Tôi hỏi: cách ấy có cần tôi giúp không ạ? Lão đáp: không đâu, việc của tôi thì tôi tự lo. Điều lão sợ nhất không phải đói, lão sợ một ngày mình yếu lòng mà ăn hết phần tương lai của con thôi.
```

### `SC40` (`120` tiếng) — `Áo thừa của vợ tôi` · `T178–T181`
- **Diễn xuất:** Giúp người tự trọng phải khéo: vợ sửa áo cũ, nói là áo thừa.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T180 tách đoạn trích sau “Bà đáp:” sang giọng Vợ ông giáo 128. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `tiếng vải sột soạt nhẹ`

**`T178`** (`Narrator`) -> `voice/T178_Narrator_sc40.wav` *(`gốc: [kể]`)*
```text
Vợ tôi lấy áo cũ của tôi, sửa lại cho lão Hạc, may dưới đèn dầu rất kỹ. Tôi hỏi: lão có nhận không, lão tự trọng lắm đấy bà ạ.
```

**`T179`** (`VoOngGiao`) -> `voice/T179_VoOngGiao_sc40.wav` *(`gốc: [khẽ]`)*
```text
[measured] Ông cứ nói là áo thừa thôi, lão sẽ nhận. Giúp người tự trọng thì phải khéo ông ạ, nói thẳng là người ta không nhận đâu.
```

**`T180`** (`Narrator`) -> `voice/T180_Narrator_sc40.wav` *(`gốc: [kể]`)*
```text
Tôi hỏi: nói dối thế có sao không hả bà? Bà đáp: dối để người ta đỡ tủi thì không sao đâu, ông cứ mang sang đi nhé.
```

**`T181`** (`Narrator`) -> `voice/T181_Narrator_sc40.wav` *(`gốc: [xuống nhẹ]`)*
```text
Kim chỉ dưới đèn dầu, vợ tôi may từng mũi một. Tôi học bài học ấy từ vợ mình, học muộn lắm, muộn đến mức sau này nhớ lại vẫn thấy mình vụng về.
```

### `SC41` (`123` tiếng) — `Bình thản đáng sợ` · `T182–T185`
- **Diễn xuất:** Lão bình thản úp mở cách khác; ông giáo lo mà không moi được lời nào.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T183 tách đoạn trích sau “Lão đáp:” sang giọng Lão Hạc 224; T185 tách đoạn trích sau “Lão đáp:” sang giọng Lão Hạc 224. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `chén trà chạm bàn gỗ, chõng tre cọt kẹt nhẹ`

**`T182`** (`LaoHac`) -> `voice/T182_LaoHac_sc41.wav` *(`gốc: [chậm]`)*
```text
[measured] Tôi phải tính cách khác ông giáo ạ. Để tiền của con còn nguyên, mà không phiền ai cả, thế mới yên lòng được.
```

**`T183`** (`Narrator`) -> `voice/T183_Narrator_sc41.wav` *(`gốc: [lo]`)*
```text
[sober] Tôi hỏi: cách gì thế, cụ nói tôi nghe với được không? Lão đáp: chưa đến lúc đâu, ông yên tâm đi nhé.
```

**`T184`** (`Narrator`) -> `voice/T184_Narrator_sc41.wav` *(`gốc: [gượng]`)*
```text
[measured] Tôi cười gượng: cụ yên tâm, còn tôi yên tâm sao được hả cụ? Lão rót nước mời tôi, tay không run chút nào, bình thản đến đáng sợ.
```

**`T185`** (`Narrator`) -> `voice/T185_Narrator_sc41.wav` *(`gốc: [khẽ]`)*
```text
Tôi hỏi dồn: cụ giấu tôi chuyện gì phải không, cụ lặng thế tôi lo lắm đấy? Lão đáp: ông lo cho tôi, tôi biết mà, cảm ơn ông nhiều nhé. Bình thản của người đã quyết một điều gì đó, mà không ai được biết cả.
```

### `SC42` (`125` tiếng) — `Cậu gầy, không bỏ đi` · `T186–T189`
- **Diễn xuất:** Cậu gầy theo lão mà không bỏ sang nhà khác; trung thành làm lão đau hơn đói.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T187 tách đoạn trích sau “Lão đáp:” sang giọng Lão Hạc 224. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `cổng tre/cửa gỗ kẽo kẹt, bát sứ, đũa chạm nhẹ, tiếng chân/đuôi chó trên sân đất`

**`T186`** (`Narrator`) -> `voice/T186_Narrator_sc42.wav` *(`gốc: [kể]`)*
```text
Cậu gầy theo lão, cá kho thành chuyện xưa rồi. Lông cậu bớt óng, bước chân chậm hơn trước, vậy mà cậu không bỏ đi nhà khác xin ăn đâu.
```

**`T187`** (`Narrator`) -> `voice/T187_Narrator_sc42.wav` *(`gốc: [khẽ]`)*
```text
Tôi hỏi: nhà túng đến thế mà sao cậu vẫn không đi hả cụ? Lão đáp: cậu ở đây từ ngày con tôi đi cơ mà, cậu không đi đâu cả đâu ông ạ.
```

**`T188`** (`LaoHac`) -> `voice/T188_LaoHac_sc42.wav` *(`gốc: [chậm]`)*
```text
[measured] Nhà túng đến đâu thì cậu vẫn ở. Cậu ở với tôi, tôi ở với cậu, thế thôi ông giáo ạ.
```

**`T189`** (`Narrator`) -> `voice/T189_Narrator_sc42.wav` *(`gốc: [xuống]`)*
```text
Trung thành của cậu làm lão đau lòng hơn cả cơn đói nữa. Ở lại bên một người nghèo, đó là lựa chọn trung thành nhất mà cậu có thể làm, và lão biết rõ điều ấy hơn ai hết.
```

### `SC43` (`106` tiếng) — `Trẻ con hỏi cậu` · `T190–T193`
- **Diễn xuất:** Học trò hỏi cậu, câu hỏi trong veo chạm đúng chỗ đau.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T191 tách đoạn trích sau “Một đứa lại hỏi:” sang giọng Học trò 238; T192 tách đoạn trích sau “Đứa hay hỏi lại hỏi tiếp:” sang giọng Học trò 238. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `lớp học làng buổi sáng, tiếng gió tán đa và sân nắng ngoài cửa sổ` · FOLEY `cổng tre/cửa gỗ kẽo kẹt, tiếng chân/đuôi chó trên sân đất`

**`T190`** (`HocTro`) -> `voice/T190_HocTro_sc43.wav` *(`gốc: [lên]`)*
```text
[curious] Thầy ơi, sao cậu Vàng không sang lớp nữa hả thầy? Mấy hôm nay con không thấy cậu nằm phơi nắng nữa đâu.
```

**`T191`** (`Narrator`) -> `voice/T191_Narrator_sc43.wav` *(`gốc: [khẽ]`)*
```text
Tôi đáp: cậu mệt rồi, để cậu nghỉ ngơi nhé các em. Một đứa lại hỏi: cậu có ốm như lão Hạc không hả thầy?
```

**`T192`** (`Narrator`) -> `voice/T192_Narrator_sc43.wav` *(`gốc: [chậm]`)*
```text
Tôi nhìn sang sân lão, không trả lời được ngay. Đứa hay hỏi lại hỏi tiếp: thầy mang cá cho cậu chưa hả thầy?
```

**`T193`** (`Narrator`) -> `voice/T193_Narrator_sc43.wav` *(`gốc: [xuống]`)*
```text
Tôi bảo: thầy mang rồi, các em học bài đi nhé. Câu hỏi của trẻ con trong veo lắm, vậy mà chạm đúng chỗ người lớn đang cố né, né mãi không được đâu.
```

### `SC44` (`117` tiếng) — `Vợ tôi gói khoai, dặn để ý` · `T194–T197`
- **Diễn xuất:** Vợ dặn đừng hẹn mai; ông giáo cười xòa, câu dặn ám mãi về sau.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T194 tách đoạn trích sau “Bà dặn:” sang giọng Vợ ông giáo 128; T195 tách đoạn trích sau “Bà đáp:” sang giọng Vợ ông giáo 128. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `tiếng than/củi lách tách khẽ`

**`T194`** (`Narrator`) -> `voice/T194_Narrator_sc44.wav` *(`gốc: [kể]`)*
```text
Vợ gói mấy củ khoai, bảo tôi mang sang nhà lão. Bà dặn: dạo này lão Hạc lặng lắm đấy ông, ông để ý nhé, đừng có lơ là.
```

**`T195`** (`Narrator`) -> `voice/T195_Narrator_sc44.wav` *(`gốc: [kể]`)*
```text
Tôi hỏi: lặng là sao, lão vẫn chào tôi mỗi sáng cơ mà? Bà đáp: người quyết điều gì lớn thì thường lặng trước ông ạ, lặng khác hẳn ngày thường.
```

**`T196`** (`VoOngGiao`) -> `voice/T196_VoOngGiao_sc44.wav` *(`gốc: [chậm]`)*
```text
[measured] Tôi thì không biết đâu, nhưng ông sang đi nhé, đừng hẹn mai nữa. Mai mãi rồi có ngày không kịp đâu ông.
```

**`T197`** (`Narrator`) -> `voice/T197_Narrator_sc44.wav` *(`gốc: [xuống]`)*
```text
Tôi cười xòa cho qua chuyện, bảo mai tôi sang sớm. Câu dặn ấy sau này ám tôi mãi, ám mỗi lần tôi nghe ai nói chữ mai một cách nhẹ nhàng như thế.
```

### `SC45` (`159` tiếng) — `Chăm kỹ như sắp chia tay` · `T198–T202`
- **Diễn xuất:** Lão tắm chải cậu kỹ bất thường; người mua ghé cổng gieo suspense.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T199 tách đoạn trích sau “Lão đáp:” sang giọng Lão Hạc 224. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `cổng tre/cửa gỗ kẽo kẹt, tiếng chân/đuôi chó trên sân đất`

**`T198`** (`Narrator`) -> `voice/T198_Narrator_sc45.wav` *(`gốc: [kể chậm]`)*
```text
Sáng hôm sau, lão chải lông cho cậu kỹ hơn mọi ngày: tắm rửa, chải chuốt, vuốt ve từng chỗ lông rối. Cậu vẫy đuôi, tưởng ngày hội sắp đến thật vậy.
```

**`T199`** (`Narrator`) -> `voice/T199_Narrator_sc45.wav` *(`gốc: [kể]`)*
```text
Tôi hỏi: hôm nay cụ chăm cậu kỹ thế hả cụ? Lão đáp: cậu đẹp thì ai cũng thương cậu ông ạ, thương cậu là tốt cho cậu mà.
```

**`T200`** (`Narrator`) -> `voice/T200_Narrator_sc45.wav` *(`gốc: [xuống]`)*
```text
Người ta chỉ chăm kỹ như thế khi sắp chia tay thôi, tôi nghĩ thế mà không dám nói ra. Chiều ấy, người mua ghé cổng, đứng nhìn cậu rất lâu, lâu đến mức tôi thấy bất an.
```

**`T201`** (`NguoiMuaCho`) -> `voice/T201_NguoiMuaCho_sc45.wav` *(`gốc: [chậm]`)*
```text
[measured] Nhà tôi sân rộng lắm cụ ạ, cậu về ở sẽ được ăn no, cụ yên tâm nhé. Tôi nuôi cậu tử tế, không để cậu đói đâu.
```

**`T202`** (`Narrator`) -> `voice/T202_Narrator_sc45.wav` *(`gốc: [chậm]`)*
```text
Lão gật đầu, tay vẫn vuốt lông cậu, không nói gì cả. Tôi đứng bên hàng rào nhìn sang, lòng ngờ ngợ không yên, mà chẳng biết ngờ điều gì mới đúng.
```

### `SC46` (`138` tiếng) — `Bữa cá ngon bất thường` · `T203–T206`
- **Diễn xuất:** Bán cá lần hai: bữa cá ngon là lời tạm biệt đội lốt bữa cơm.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T206 tách đoạn trích sau “Lão đáp:” sang giọng Lão Hạc 224. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `bát sứ, đũa chạm nhẹ, tiếng than/củi lách tách khẽ, tiếng chân/đuôi chó trên sân đất`

**`T203`** (`Narrator`) -> `voice/T203_Narrator_sc46.wav` *(`gốc: [kể]`)*
```text
Sáng ấy lão ra chợ, người bán cá hỏi: hôm nay cậu được ăn sang à cụ? Lão cười, người bán gói cá vào lá chuối, buộc kỹ như mọi khi, còn dặn cầm chắc tay kẻo rơi.
```

**`T204`** (`NguoiBanCa`) -> `voice/T204_NguoiBanCa_sc46.wav` *(`gốc: [tươi tỉnh]`)*
```text
[warmly] Cụ cầm chắc nhé, mang về cho cậu ăn nóng mới ngon. Cậu chờ ở nhà lâu rồi đấy cụ ạ.
```

**`T205`** (`Narrator`) -> `voice/T205_Narrator_sc46.wav` *(`gốc: [chậm]`)*
```text
Trưa ấy lão nấu bữa có cá, ngon hơn mọi ngày hẳn. Phần ngon lão gắp hết cho cậu, còn mình thì ăn cơm trắng thôi, ăn chậm rãi nhìn cậu ăn ngon lành, đuôi vẫy không ngừng.
```

**`T206`** (`Narrator`) -> `voice/T206_Narrator_sc46.wav` *(`gốc: [lo]`)*
```text
[sober] Tôi hỏi: sao mắt cụ đỏ thế hả cụ? Lão đáp: khói bếp cay ông giáo ạ, cay lắm. Khói bếp không cay đến thế đâu, tôi biết, vậy mà không hỏi nữa, vì hỏi nữa lão cũng chỉ cười thôi.
```

### `SC47` (`117` tiếng) — `Dặn cậu phải ngoan` · `T207–T210`
- **Diễn xuất:** Lão dặn cậu như dặn con trước ngày xa nhà; không badge, không hài.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `cổng tre/cửa gỗ kẽo kẹt, tiếng chân/đuôi chó trên sân đất`

**`T207`** (`LaoHac`) -> `voice/T207_LaoHac_sc47.wav` *(`gốc: [nghẹn nhẹ]`)*
```text
[sad] Hôm nay người ta đến nhà đưa cậu đi đấy. Cậu phải ngoan nhé, nghe lời người ta thì người ta mới thương cậu.
```

**`T208`** (`LaoHac`) -> `voice/T208_LaoHac_sc47.wav` *(`gốc: [chậm]`)*
```text
[measured] Tôi thì già rồi, nên không lo cho cậu được nữa đâu cậu ạ. Đừng giận tôi nhé, cậu Vàng, đừng giận tôi.
```

**`T209`** (`Narrator`) -> `voice/T209_Narrator_sc47.wav` *(`gốc: [chậm]`)*
```text
Cậu vẫy đuôi, liếm tay lão, tin tuyệt đối không một chút nghi ngờ. Mỗi câu dặn là một lần lão tự đau lòng, đau mà vẫn phải dặn cho hết, vì không dặn thì cậu biết nghe ai.
```

**`T210`** (`Narrator`) -> `voice/T210_Narrator_sc47.wav` *(`gốc: [nghẹn]`)*
```text
[sad] Lão dặn cậu phải ngoan, giọng như dặn con trước ngày xa nhà vậy. Cậu nghe, đuôi vẫy chậm dần, còn tôi đứng ngoài hàng rào mà không dám bước vào.
```

### `SC48` (`120` tiếng) — `Chữ mai của tôi` · `T211–T214`
- **Diễn xuất:** Ông giáo hẹn mai vì bận chấm bài; chữ mai đắt giá nhất đời ông.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T212 tách đoạn trích sau “Bà hỏi:” sang giọng Vợ ông giáo 128. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `cổng tre/cửa gỗ kẽo kẹt`

**`T211`** (`Narrator`) -> `voice/T211_Narrator_sc48.wav` *(`gốc: [kể]`)*
```text
Hôm ấy tôi bận chấm bài, chồng vở cao như núi trước mặt. Vợ nhắc: ông sang nhà lão Hạc xem sao đi, dạo này tôi lo lắm đấy.
```

**`T212`** (`Narrator`) -> `voice/T212_Narrator_sc48.wav` *(`gốc: [kể]`)*
```text
Tôi đáp: mai tôi sang bà ạ, hôm nay bận quá, chấm chưa xong đâu. Bà hỏi: mai là mai nào hả ông, ông nói rõ xem nào?
```

**`T213`** (`Narrator`) -> `voice/T213_Narrator_sc48.wav` *(`gốc: [kể]`)*
```text
Tôi bảo: mai thật mà, bà yên tâm đi nhé. Vợ tôi im lặng, không nói thêm câu nào nữa, im một cách làm tôi phải nhớ mãi.
```

**`T214`** (`Narrator`) -> `voice/T214_Narrator_sc48.wav` *(`gốc: [xuống]`)*
```text
Chữ mai của tôi hôm ấy nhẹ như gió vậy. Tôi đâu biết có những cái mai không bao giờ đến nữa, và chữ mai ấy tôi sẽ phải trả bằng ân hận cả đời.
```

### `SC49` (`146` tiếng) — `Người mua đến nhà, gọi cậu về ăn` · `T215–T219` · `[ĐỆM CHUYỂN]`
- **Diễn xuất:** Cao trào: cậu tin lão chạy về; sự bình thường của người mua làm cảnh đau hơn.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T215 tách đoạn trích sau “Người mua bảo:” sang giọng Người mua (chờ cast nam). Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `bát sứ, đũa chạm nhẹ, đồng xu/túi vải đặt nhẹ, tiếng chân/đuôi chó trên sân đất`

**`T215`** (`Narrator`) -> `voice/T215_Narrator_sc49.wav` *(`gốc: [kể]`)*
```text
Người mua đến tận nhà, cậu thấy người lạ thì chạy ra vườn, không dám lại gần. Người mua bảo: cụ gọi nó về đi, nó chỉ nghe cụ thôi, tôi gọi nó không về đâu.
```

**`T216`** (`LaoHac`) -> `voice/T216_LaoHac_sc49.wav` *(`gốc: [nghẹn nhẹ]`)*
```text
[sad] Cậu về ăn cơm, về đây với tôi nào cậu. Về đây, tôi cho cậu ăn ngon nhé.
```

**`T217`** (`Narrator`) -> `voice/T217_Narrator_sc49.wav` *(`gốc: [ấm]`)*
```text
[warmly] Cậu nghe tiếng lão thì chạy về ngay, đuôi vẫy mừng rỡ. Cậu tin lão tuyệt đối, không một chút nghi ngờ nào, tin như cả đời cậu vẫn tin vậy.
```

**`T218`** (`NguoiMuaCho`) -> `voice/T218_NguoiMuaCho_sc49.wav` *(`gốc: [chậm]`)*
```text
[measured] Về nhà tôi, cậu sẽ được ăn no, sân rộng tha hồ chạy cụ ạ. Cụ giữ nó lại nhé, đừng để nó chạy nữa.
```

**`T219`** (`Narrator`) -> `voice/T219_Narrator_sc49.wav` *(`gốc: [chậm]`)*
```text
Lão nghe câu ấy thì mặt cúi xuống, tay run run giữ cậu lại. Tiếng gọi về ăn ấy, lão phải trả giá bằng cả đời ân hận, vì chính lão là người gọi cậu về.
```

### `SC50` (`133` tiếng) — `Cậu bị đưa đi` · `T220–T223` · `[NO-HUMOR ZONE]`
- **Diễn xuất:** Cậu bị đưa khỏi cổng, sân trống; từ đây hài giảm mạnh, chỉ còn ấm và xuống.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `cổng tre/cửa gỗ kẽo kẹt, bát sứ, đũa chạm nhẹ, đồng xu/túi vải đặt nhẹ` · giữ nhịp lặng room tone nhẹ, cấm hiệu ứng/nhạc vui

**`T220`** (`Narrator`) -> `voice/T220_Narrator_sc50.wav` *(`gốc: [chậm]`)*
```text
Người ta đưa cậu đi ngay trong sân nhà lão. Cậu kêu lên, nhìn lão như không hiểu chuyện gì đang xảy ra với mình vậy.
```

**`T221`** (`Narrator`) -> `voice/T221_Narrator_sc50.wav` *(`gốc: [nghẹn]`)*
```text
[sad] Lão đứng lặng người, tay buông thõng bên người, không gọi với theo một tiếng nào. Cậu bị đưa đi khỏi cổng, tiếng kêu xa dần, xa dần rồi mất hẳn.
```

**`T222`** (`Narrator`) -> `voice/T222_Narrator_sc50.wav` *(`gốc: [chậm]`)*
```text
Sân nhà lão trống từ giây phút ấy, trống đến mức nghe rõ tiếng gió qua hàng rào. Bát của cậu vẫn ở góc hiên, chờ bữa trưa như mọi ngày, mà bữa trưa ấy không còn ai ăn nữa.
```

**`T223`** (`Narrator`) -> `voice/T223_Narrator_sc50.wav` *(`gốc: [xuống]`)*
```text
Năm đồng tiền bán cậu nằm trên bàn, lão không chạm vào. Khoảng trống cậu để lại không lấp được bằng bất cứ thứ gì, nhất là không lấp được bằng năm đồng tiền ấy đâu.
```

### `SC51` (`124` tiếng) — `Lão sang nhà tôi khóc` · `T224–T227` · `[NO-HUMOR ZONE]`
- **Diễn xuất:** Lão thú nhận đã bán cậu và đã lừa cậu; khóc như cha đẩy con ra cửa.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T227 tách đoạn trích sau “Lão đáp:” sang giọng Lão Hạc 224. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `đêm làng Bắc Bộ tĩnh, tiếng dế ngoài vườn tre và gió nhẹ` · FOLEY `chõng tre cọt kẹt nhẹ` · giữ nhịp lặng room tone nhẹ, cấm hiệu ứng/nhạc vui

**`T224`** (`Narrator`) -> `voice/T224_Narrator_sc51.wav` *(`gốc: [chậm]`)*
```text
Tối ấy lão sang nhà tôi, sụp xuống chõng, hai tay bấu chặt mép chõng. Lão nói mà giọng nghẹn lại, nói mãi mới thành câu được.
```

**`T225`** (`LaoHac`) -> `voice/T225_LaoHac_sc51.wav` *(`gốc: [nghẹn]`)*
```text
[sad] Ông giáo ơi... tôi bán cậu Vàng rồi. Người ta đưa cậu đi rồi ông ạ, đưa đi mất rồi.
```

**`T226`** (`Narrator`) -> `voice/T226_Narrator_sc51.wav` *(`gốc: [hoảng]`)*
```text
[measured] Tôi sững người: cụ bán thật à, sao cụ không nói với tôi một tiếng? Lão nức nở: cậu tin tôi lắm, cứ vẫy đuôi tưởng được gọi về ăn ngon cơ mà.
```

**`T227`** (`Narrator`) -> `voice/T227_Narrator_sc51.wav` *(`gốc: [đau]`)*
```text
[sad] Tôi hỏi khẽ: cụ gọi cậu về ăn thật à? Lão đáp: tôi gọi, cậu chạy về ngay, thế là tôi đã lừa cậu rồi ông giáo ạ. Lão khóc như một người cha vừa tự tay đẩy con mình ra khỏi cửa vậy.
```

### `SC52` (`124` tiếng) — `Tin tôi như tin một người cha` · `T228–T231` · `[NO-HUMOR ZONE]`
- **Diễn xuất:** Sửa chủ thể đúng: cậu tin lão như tin một người cha, vậy mà lão đưa cậu đi.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T230 tách đoạn trích sau “Lão đáp:” sang giọng Lão Hạc 224. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `đêm làng Bắc Bộ tĩnh, tiếng dế ngoài vườn tre và gió nhẹ` · FOLEY `chõng tre cọt kẹt nhẹ, tiếng vải sột soạt nhẹ` · giữ nhịp lặng room tone nhẹ, cấm hiệu ứng/nhạc vui

**`T228`** (`Narrator`) -> `voice/T228_Narrator_sc52.wav` *(`gốc: [nhỏ]`)*
```text
Tôi dỗ vụng về: cụ đừng khóc nữa, hoàn cảnh nó thế, cụ đâu còn cách nào khác đâu ạ. Lão lắc đầu, khóc càng dữ hơn, vai rung lên từng hồi.
```

**`T229`** (`LaoHac`) -> `voice/T229_LaoHac_sc52.wav` *(`gốc: [nghẹn]`)*
```text
[sad] Cậu tin tôi như tin một người cha vậy mà... vậy mà tôi lại tự tay đưa cậu đi, không còn đường về nữa ông giáo ạ.
```

**`T230`** (`Narrator`) -> `voice/T230_Narrator_sc52.wav` *(`gốc: [khẽ]`)*
```text
Tôi hỏi: cụ bán cậu được bao nhiêu hả cụ? Lão đáp: năm đồng thôi, tôi để riêng ra, không ăn một đồng nào đâu, ông tin tôi nhé.
```

**`T231`** (`Narrator`) -> `voice/T231_Narrator_sc52.wav` *(`gốc: [xuống]`)*
```text
Lão khóc như đứa trẻ, còn tôi thì chẳng biết an ủi bằng câu gì cho phải. Niềm tin của cậu đặt lên vai lão nặng lắm, nặng hơn mọi lời dặn dò trên đời này.
```

### `SC53` (`128` tiếng) — `Chỉ cậu Vàng là của tôi` · `T232–T235` · `[NO-HUMOR ZONE]`
- **Diễn xuất:** Lão giải thích lựa chọn: vườn của con, tiền của con, chỉ cậu là của lão.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T234 tách đoạn trích sau “Lão bảo:” sang giọng Lão Hạc 224. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `đêm làng Bắc Bộ tĩnh, tiếng dế ngoài vườn tre và gió nhẹ` · FOLEY `chén trà chạm bàn gỗ, cổng tre/cửa gỗ kẽo kẹt`

**`T232`** (`Narrator`) -> `voice/T232_Narrator_sc53.wav` *(`gốc: [nhỏ]`)*
```text
Tôi nói: cụ đâu còn cách nào khác đâu ạ, cụ đừng tự trách nữa. Lão đáp chậm rãi, như đã nghĩ câu này rất lâu rồi mới nói ra được.
```

**`T233`** (`LaoHac`) -> `voice/T233_LaoHac_sc53.wav` *(`gốc: [chậm]`)*
```text
[measured] Ăn vào tiền của con thì tôi không đành. Phiền hàng xóm thì tôi không muốn, bán vườn thì tôi không nỡ ông ạ.
```

**`T234`** (`Narrator`) -> `voice/T234_Narrator_sc53.wav` *(`gốc: [khẽ]`)*
```text
Tôi hỏi: thế còn gì là của cụ nữa hả cụ? Lão bảo: chỉ cậu Vàng là của tôi thôi, bán cậu đi thì tiền của con còn nguyên, vườn của con còn nguyên.
```

**`T235`** (`Narrator`) -> `voice/T235_Narrator_sc53.wav` *(`gốc: [xuống]`)*
```text
Vườn của con, tiền của con, chỉ cậu và chính lão là của lão thôi. Câu ấy nghe như lão vừa mất phần duy nhất thuộc về mình, mất một cách tự nguyện mà đau đến không nói nổi.
```

### `SC54` (`117` tiếng) — `Đêm khóc bên hàng rào` · `T236–T239` · `[NO-HUMOR ZONE]`
- **Diễn xuất:** Ông giáo nghe khóc qua rào mà không sang, sợ lão xấu hổ; chữ mai lại hẹn.
- **Âm thanh / nhịp cảnh:** AMB `đêm làng Bắc Bộ tĩnh, tiếng dế ngoài vườn tre và gió nhẹ` · FOLEY `cổng tre/cửa gỗ kẽo kẹt` · giữ nhịp lặng room tone nhẹ, cấm hiệu ứng/nhạc vui

**`T236`** (`Narrator`) -> `voice/T236_Narrator_sc54.wav` *(`gốc: [kể chậm]`)*
```text
Đêm ấy tôi nghe tiếng khóc khẽ qua hàng rào. Lão ngồi sân nhà mình, khóc một mình trong tối, khóc nhỏ lắm mà tôi nghe rõ từng nhịp một.
```

**`T237`** (`Narrator`) -> `voice/T237_Narrator_sc54.wav` *(`gốc: [khẽ]`)*
```text
Tôi định sang, rồi lại đứng lại bên nan tre. Sợ sang lúc này làm lão xấu hổ, sợ lão phải nuốt nước mắt vào để tiếp khách nữa thì khổ.
```

**`T238`** (`VoOngGiao`) -> `voice/T238_VoOngGiao_sc54.wav` *(`gốc: [khẽ]`)*
```text
[measured] Ông không sang à? Lão khóc một mình ngoài sân kia kìa, ông nghe thấy không?
```

**`T239`** (`Narrator`) -> `voice/T239_Narrator_sc54.wav` *(`gốc: [xuống]`)*
```text
Tôi đáp: để cụ yên một lúc bà ạ, mai tôi sang sớm. Người ta khóc một mình đôi khi cần được yên, vậy mà chữ mai của tôi đêm ấy nghe xa lắm, xa hơn cả hàng rào này.
```

### `SC55` (`127` tiếng) — `Mọi câu đùa hết hạn` · `T240–T243` · `[NO-HUMOR ZONE]`
- **Diễn xuất:** Ông giáo tự thu hồi mọi câu đùa về cậu; năm đồng để riêng gieo câu hỏi treo.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `chén trà chạm bàn gỗ, chõng tre cọt kẹt nhẹ`

**`T240`** (`Narrator`) -> `voice/T240_Narrator_sc55.wav` *(`gốc: [chậm]`)*
```text
Tôi tự hỏi: năm đồng để riêng ấy, lão định làm gì vậy? Tôi định đùa một câu cho nhẹ không khí, nhìn chõng trống lại nuốt xuống, nuốt cả câu đùa vào trong.
```

**`T241`** (`VoOngGiao`) -> `voice/T241_VoOngGiao_sc55.wav` *(`gốc: [khẽ]`)*
```text
[measured] Sao ông im thế, không cười nữa à? Mọi hôm ông sang nhà lão về là kể chuyện cậu mãi cơ mà.
```

**`T242`** (`Narrator`) -> `voice/T242_Narrator_sc55.wav` *(`gốc: [xuống]`)*
```text
Tôi đáp: cười nữa thì tôi thấy mình tệ lắm bà ạ. Mọi câu đùa của tôi về cậu, từ hôm ấy hết hạn rồi, tôi tự thu hồi chúng trong im lặng.
```

**`T243`** (`Narrator`) -> `voice/T243_Narrator_sc55.wav` *(`gốc: [chậm]`)*
```text
Tôi xách ấm nước sang, ngồi cạnh lão đến tối, không nói gì nhiều cả. Đôi khi ngồi yên cạnh một người cũng là cách an ủi duy nhất còn làm được, dù biết là chưa đủ đâu.
```

### `SC56` (`127` tiếng) — `Một bát nhỏ, chỗ đối diện trống` · `T244–T247` · `[NO-HUMOR ZONE]`
- **Diễn xuất:** Bữa cơm hai suất thành một suất, sòng phẳng thành cô độc.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T245 tách đoạn trích sau “Lão đáp:” sang giọng Lão Hạc 224. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `bát sứ, đũa chạm nhẹ`

**`T244`** (`Narrator`) -> `voice/T244_Narrator_sc56.wav` *(`gốc: [chậm]`)*
```text
Lão ăn một mình, một bát nhỏ, ăn rất chậm. Không ai vẫy đuôi chờ cá kho nữa, không ai ngồi đúng chỗ của mình nữa, bữa cơm yên đến khó chịu.
```

**`T245`** (`Narrator`) -> `voice/T245_Narrator_sc56.wav` *(`gốc: [khẽ]`)*
```text
Tôi hỏi: cụ ăn thêm bát nữa không ạ, ăn ít thế sao đủ sức? Lão đáp: một bát là đủ rồi ông ạ, suất kia không còn ai ăn nữa đâu.
```

**`T246`** (`Narrator`) -> `voice/T246_Narrator_sc56.wav` *(`gốc: [nghẹn nhẹ]`)*
```text
[sad] Bữa cơm hai suất thành một suất, sòng phẳng thành cô độc như thế đấy. Tôi nhìn qua hàng rào, bát cơm nhà mình cũng nghẹn lại, nuốt mãi không trôi.
```

**`T247`** (`Narrator`) -> `voice/T247_Narrator_sc56.wav` *(`gốc: [xuống]`)*
```text
Một bát nhỏ, chỗ đối diện trống. Bữa cơm của lão từ nay thiếu một miệng ăn, mà thừa ra một khoảng lặng rất dài, dài hơn cả bữa cơm nữa cơ.
```

### `SC57` (`120` tiếng) — `Vườn vẫn xanh, người xiêu dần` · `T248–T251` · `[NO-HUMOR ZONE]`
- **Diễn xuất:** Lão yếu vẫn nhổ cỏ giữ vườn xanh; cây không biết chủ đang yếu đi.
- **Âm thanh / nhịp cảnh:** AMB `vườn quê ban ngày, gió lay lá cây và chim xa` · FOLEY `cổng tre/cửa gỗ kẽo kẹt`

**`T248`** (`Narrator`) -> `voice/T248_Narrator_sc57.wav` *(`gốc: [lo]`)*
```text
[sober] Tôi kéo tay lão: cụ yếu thế này, nghỉ một hôm đi đã chứ? Lão gạt tay tôi ra, cúi xuống nhổ cỏ tiếp, bảo vườn của con phải xanh mới được.
```

**`T249`** (`LaoHac`) -> `voice/T249_LaoHac_sc57.wav` *(`gốc: [chậm]`)*
```text
[measured] Để con tôi về, nó thấy cha giữ lời hứa đến cùng ông ạ. Vườn xanh thì nó mới yên tâm dựng nghiệp được chứ.
```

**`T250`** (`Narrator`) -> `voice/T250_Narrator_sc57.wav` *(`gốc: [lo]`)*
```text
[sober] Tôi hỏi: cụ ngã ngoài vườn thì ai biết hả cụ? Lão không đáp, cứ tưới tiếp, người xiêu đi mà vườn vẫn xanh rực quanh lão.
```

**`T251`** (`Narrator`) -> `voice/T251_Narrator_sc57.wav` *(`gốc: [xuống]`)*
```text
Tôi đứng nhìn mà không kéo lão vào được. Vườn vẫn xanh, người xiêu dần, cây cối không biết chủ mình đang yếu đi từng ngày, chỉ có tôi biết mà không làm gì được thôi.
```

### `SC58` (`139` tiếng) — `Yên lòng, khoản để riêng` · `T252–T255` · `[NO-HUMOR ZONE]`
- **Diễn xuất:** Năm đồng cộng tiền dành dụm thành khoản để riêng; yên lòng làm người bên cạnh bất an.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T252 tách đoạn trích sau “Lão lắc đầu:” sang giọng Lão Hạc 224; T253 tách đoạn trích sau “Lão đáp:” sang giọng Lão Hạc 224; T255 tách đoạn trích sau “Lão bảo:” sang giọng Lão Hạc 224. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `cổng tre/cửa gỗ kẽo kẹt, đồng xu/túi vải đặt nhẹ`

**`T252`** (`Narrator`) -> `voice/T252_Narrator_sc58.wav` *(`gốc: [kể]`)*
```text
Tôi hỏi: tiền bán cậu, cụ ăn dần chứ hả cụ? Lão lắc đầu: năm đồng ấy tôi để riêng ra, cộng với tiền dành dụm của tôi nữa là đủ một khoản rồi ông ạ.
```

**`T253`** (`Narrator`) -> `voice/T253_Narrator_sc58.wav` *(`gốc: [kể]`)*
```text
Tôi hỏi: khoản ấy để làm gì thế hả cụ? Lão đáp: khoản ấy tôi có việc dùng, không ăn vào được đâu, miễn việc ấy chu toàn là thế yên lòng rồi.
```

**`T254`** (`Narrator`) -> `voice/T254_Narrator_sc58.wav` *(`gốc: [chậm]`)*
```text
Yên lòng, lại câu ấy nữa. Tôi nghe mà chưa hiểu, vậy mà lại gật đầu như hiểu rồi, gật đầu cho lão yên tâm còn mình thì bất an thêm.
```

**`T255`** (`Narrator`) -> `voice/T255_Narrator_sc58.wav` *(`gốc: [xuống]`)*
```text
Tôi hỏi: việc ấy bao giờ cụ mới nói rõ cho tôi nghe? Lão bảo: đến lúc thì ông sẽ biết thôi. Yên lòng của lão là thứ yên lòng làm người bên cạnh không yên chút nào cả.
```

### `SC59` (`151` tiếng) — `Chợ phiên thiếu bóng cậu` · `T256–T260` · `[NO-HUMOR ZONE]`
- **Diễn xuất:** Callback bán cá lần ba: gói thêm miếng cá mà không biết gói cho ai.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T256 tách đoạn trích sau “Người bán cá nhìn quanh rồi hỏi:” sang giọng Người bán cá 229; T260 tách đoạn trích sau “Lão đáp:” sang giọng Lão Hạc 224. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `chợ quê sáng sớm xa, tiếng người rì rào không rõ lời` · FOLEY `bước chân trên nền đất và gió qua rào`

**`T256`** (`Narrator`) -> `voice/T256_Narrator_sc59.wav` *(`gốc: [kể chậm]`)*
```text
Chợ phiên sau đó, lão đi chợ một mình. Người bán cá nhìn quanh rồi hỏi: cậu Vàng đâu rồi cụ, hôm nay cậu không đi theo cụ à?
```

**`T257`** (`LaoHac`) -> `voice/T257_LaoHac_sc59.wav` *(`gốc: [xuống]`)*
```text
[sober] Cậu đi xa rồi chú ạ. Đi xa lắm, không về nữa đâu, chú đừng chờ cậu nữa nhé.
```

**`T258`** (`Narrator`) -> `voice/T258_Narrator_sc59.wav` *(`gốc: [chậm]`)*
```text
Người bán im lặng một lúc, rồi gói thêm miếng cá nhỏ vào lá chuối, buộc kỹ như mọi khi, buộc kỹ hơn cả mọi khi nữa cơ. Lão cảm ơn, cầm gói cá về mà không biết cho ai ăn.
```

**`T259`** (`NguoiBanCa`) -> `voice/T259_NguoiBanCa_sc59.wav` *(`gốc: [khẽ]`)*
```text
[measured] Cụ lấy thêm cá không ạ? Tôi để rẻ cho cụ như mọi khi đấy, cụ đừng ngại nhé.
```

**`T260`** (`Narrator`) -> `voice/T260_Narrator_sc59.wav` *(`gốc: [xuống]`)*
```text
Lão đáp: thôi chú ạ, một mình tôi ăn ít lắm. Thói quen mua cho cậu, tay lão chưa quên được, còn người bán cá thì gói thêm mà không biết gói cho ai, gói cho một thói quen đã mất chủ rồi.
```

### `SC60` (`118` tiếng) — `Trẻ con để dành cá` · `T261–T264` · `[NO-HUMOR ZONE]`
- **Diễn xuất:** Học trò mang cá cho cậu, lòng tốt trẻ con không biết cậu đã đi xa.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T263 tách đoạn trích sau “Lão đáp:” sang giọng Lão Hạc 224; T264 tách đoạn trích sau “Một đứa hỏi:” sang giọng Học trò 238 (+1 đoạn trích nữa trong cùng VO, tách lần lượt đúng người nói). Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `cổng tre/cửa gỗ kẽo kẹt`

**`T261`** (`Narrator`) -> `voice/T261_Narrator_sc60.wav` *(`gốc: [kể]`)*
```text
Trẻ con lớp tôi để dành miếng cá, mang sang nhà lão. Đứa hay hỏi nhất lớp cầm gói cá bằng hai tay, nói rất nghiêm trang như trao một món quà lớn vậy.
```

**`T262`** (`HocTro`) -> `voice/T262_HocTro_sc60.wav` *(`gốc: [lên khẽ]`)*
```text
[curious] Cho cậu Vàng ăn nhé cụ. Con để dành từ bữa trưa đấy, cậu ăn ngon lắm cụ ạ.
```

**`T263`** (`Narrator`) -> `voice/T263_Narrator_sc60.wav` *(`gốc: [chậm]`)*
```text
Lão nhận gói cá, tay run, mắt đỏ hoe. Lão đáp: cụ cảm ơn các cháu nhiều nhé, cậu đi xa rồi, xa lắm các cháu ạ.
```

**`T264`** (`Narrator`) -> `voice/T264_Narrator_sc60.wav` *(`gốc: [chậm]`)*
```text
Một đứa hỏi: cậu đi xa bao lâu hả cụ? Lão bảo: lâu lắm, các cháu ngoan nhé, học bài giỏi nhé. Trẻ con đứng lặng trước cổng, không đứa nào cười nữa, lặng như người lớn vậy.
```

### `SC61` (`125` tiếng) — `Ăn dè sẻn, chia phần để dành` · `T265–T268` · `[NO-HUMOR ZONE]`
- **Diễn xuất:** Lão ăn ít chia phần, như thu xếp hành lý cho chuyến đi xa.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T266 tách đoạn trích sau “Lão cười mệt:” sang giọng Lão Hạc 224. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `bát sứ, đũa chạm nhẹ, tiếng than/củi lách tách khẽ`

**`T265`** (`Narrator`) -> `voice/T265_Narrator_sc61.wav` *(`gốc: [lo]`)*
```text
[sober] Tôi mang khoai sang, bảo: cụ ăn thêm đi, ăn dè sẻn thế này tôi lo lắm đấy. Lão cảm ơn rối rít, rồi chia phần để dành ra, không ăn hết trong một bữa đâu.
```

**`T266`** (`Narrator`) -> `voice/T266_Narrator_sc61.wav` *(`gốc: [lo]`)*
```text
Tôi nói: cụ ăn cho lại sức đi chứ, để dành làm gì hả cụ? Lão cười mệt: ăn ít cũng không sao đâu ông ạ, tôi già rồi mà.
```

**`T267`** (`LaoHac`) -> `voice/T267_LaoHac_sc61.wav` *(`gốc: [chậm]`)*
```text
[measured] Ăn đủ sống là được rồi ông giáo ạ. Ăn nhiều cũng không khỏe hơn được đâu, ông đừng lo nhé.
```

**`T268`** (`Narrator`) -> `voice/T268_Narrator_sc61.wav` *(`gốc: [chậm]`)*
```text
Lão ăn dè sẻn, chia phần để dành như một người đang thu xếp hành lý cho chuyến đi xa vậy. Lúc ấy tôi chỉ thấy lão tiết kiệm, sau này mới hiểu lão đang thu xếp thật.
```

### `SC62` (`121` tiếng) — `Yếu dần, không ai gọi việc` · `T269–T272` · `[NO-HUMOR ZONE]`
- **Diễn xuất:** Lão vịn vách đi dọc hiên, cổng làng không ai gọi; làng quên một con người.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `cổng tre/cửa gỗ kẽo kẹt`

**`T269`** (`Narrator`) -> `voice/T269_Narrator_sc62.wav` *(`gốc: [chậm]`)*
```text
Lão vịn vách đi dọc hiên, cổng làng không ai gọi việc nữa. Tôi hỏi: cụ cần gì cứ nói với tôi nhé, đừng ngại gì cả đâu ạ.
```

**`T270`** (`LaoHac`) -> `voice/T270_LaoHac_sc62.wav` *(`gốc: [chậm]`)*
```text
[measured] Tôi không cần gì đâu ông giáo ạ, ông đừng lo cho tôi nữa nhé. Tôi tự lo được mà.
```

**`T271`** (`Narrator`) -> `voice/T271_Narrator_sc62.wav` *(`gốc: [xuống]`)*
```text
Nhà tôi giúp được bát cháo, củ khoai là cùng thôi, giúp hơn nữa cũng không có mà giúp. Lão nhận ít, cảm ơn nhiều, không bao giờ đòi hỏi thêm một câu nào.
```

**`T272`** (`Narrator`) -> `voice/T272_Narrator_sc62.wav` *(`gốc: [xuống]`)*
```text
Lão yếu dần, không ai gọi việc nữa. Tôi nhìn bóng lão dài trên sân mà nghĩ, người ta yếu đi không chỉ vì bệnh đâu, người ta yếu đi vì không còn ai cần mình nữa cơ.
```

### `SC63` (`161` tiếng) — `Xin lửa` · `T273–T277` · `[NO-HUMOR ZONE]`
- **Diễn xuất:** Câu lỡ lời của vợ: lão xin lửa, bị chạm tự trọng, rút lui từ đây.
- **Âm thanh / nhịp cảnh:** AMB `đêm làng Bắc Bộ tĩnh, tiếng dế ngoài vườn tre và gió nhẹ` · FOLEY `cổng tre/cửa gỗ kẽo kẹt, tiếng than/củi lách tách khẽ`

**`T273`** (`Narrator`) -> `voice/T273_Narrator_sc63.wav` *(`gốc: [kể]`)*
```text
Một câu lỡ lời, lão sẽ rút lui đến đâu, lúc ấy tôi chưa biết. Lão sang xin lửa, đứng khép nép ở cửa: ông giáo cho tôi ít lửa nhé, bếp nhà tôi tắt rồi, không nhóm lại được nữa.
```

**`T274`** (`VoOngGiao`) -> `voice/T274_VoOngGiao_sc63.wav` *(`gốc: [gằn nhẹ]`)*
```text
[measured] Cụ sang xin lửa hoài thế này, nhà cháu cũng chẳng dư dả đâu cụ ạ. Cụ thông cảm cho nhà cháu nhé.
```

**`T275`** (`Narrator`) -> `voice/T275_Narrator_sc63.wav` *(`gốc: [nhỏ]`)*
```text
Tôi vội nói: lấy cho cụ ít lửa đi bà, nói thế cụ buồn đấy. Nhưng câu nói đã ra khỏi miệng rồi, rút lại sao được nữa, nhất là với một người tự trọng như lão.
```

**`T276`** (`LaoHac`) -> `voice/T276_LaoHac_sc63.wav` *(`gốc: [chậm]`)*
```text
[measured] Tôi xin lỗi, làm phiền ông bà quá rồi. Từ mai tôi không sang nữa đâu, ông yên tâm nhé, tôi tự lo được mà.
```

**`T277`** (`Narrator`) -> `voice/T277_Narrator_sc63.wav` *(`gốc: [xuống]`)*
```text
Lão cúi đầu đi ra cổng, nhỏ dần trong tối. Tôi đưa lửa cho lão mà không biết mình đang đưa thứ gì, và câu lỡ lời ấy sẽ đẩy lão đi xa đến đâu.
```

### `SC64` (`159` tiếng) — `Than hồng trong mảnh sành` · `T278–T282` · `[NO-HUMOR ZONE]`
- **Diễn xuất:** Vợ ân hận ngay tối ấy: lão không giận, lão chỉ không sang nữa.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T279 tách đoạn trích sau “Bà nói khẽ:” sang giọng Vợ ông giáo 128; T280 tách đoạn trích sau “Bà lắc đầu:” sang giọng Vợ ông giáo 128. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `đêm làng Bắc Bộ tĩnh, tiếng dế ngoài vườn tre và gió nhẹ` · FOLEY `cổng tre/cửa gỗ kẽo kẹt, tiếng than/củi lách tách khẽ`

**`T278`** (`Narrator`) -> `voice/T278_Narrator_sc64.wav` *(`gốc: [chậm]`)*
```text
Lão cầm mảnh sành có than hồng, đi chậm ra cổng. Tôi gọi theo: cụ ơi, để tôi tiễn cụ về nhà nhé? Lão xua tay, cúi đầu đi thẳng, không ngoái lại lần nào cả.
```

**`T279`** (`Narrator`) -> `voice/T279_Narrator_sc64.wav` *(`gốc: [kể chậm]`)*
```text
Tối ấy vợ tôi ngồi im rất lâu bên bếp. Bà nói khẽ: tôi lỡ lời với lão Hạc rồi ông ạ, lỡ một câu mà không rút lại được nữa.
```

**`T280`** (`Narrator`) -> `voice/T280_Narrator_sc64.wav` *(`gốc: [khẽ]`)*
```text
Tôi đáp: mai bà sang xin lỗi cụ là được mà, lão hiền lắm. Bà lắc đầu: lão không giận đâu, lão chỉ không sang nữa thôi, thế mới đáng lo ông ạ.
```

**`T281`** (`VoOngGiao`) -> `voice/T281_VoOngGiao_sc64.wav` *(`gốc: [nghẹn nhẹ]`)*
```text
[sad] Lão không giận thì tôi càng ân hận. Mai tôi sang xin lỗi, lão có tiếp tôi không hả ông?
```

**`T282`** (`Narrator`) -> `voice/T282_Narrator_sc64.wav` *(`gốc: [chậm]`)*
```text
Tôi bảo: cứ sang đi bà, lão không giận đâu mà. Than hồng trong mảnh sành đỏ rực, nhỏ thôi, vậy mà đủ làm tôi nhớ mãi mỗi khi trời lạnh, nhớ cả câu nói lỡ hôm ấy nữa.
```

### `SC65` (`140` tiếng) — `Mang khoai sang chuộc lỗi` · `T283–T286` · `[NO-HUMOR ZONE]`
- **Diễn xuất:** Vợ chồng mang khoai gạo sang xin lỗi, lão tha thứ mà vẫn giữ khoảng cách.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T283 tách đoạn trích sau “Vợ tôi nói khẽ:” sang giọng Vợ ông giáo 128; T285 tách đoạn trích sau “Lão đáp:” sang giọng Lão Hạc 224. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `cổng tre/cửa gỗ kẽo kẹt`

**`T283`** (`Narrator`) -> `voice/T283_Narrator_sc65.wav` *(`gốc: [kể]`)*
```text
Hôm sau vợ chồng tôi mang khoai, ít gạo sang nhà lão. Vợ tôi nói khẽ: cụ cho cháu xin lỗi chuyện hôm qua nhé, cháu lỡ lời, cụ đừng để bụng ạ.
```

**`T284`** (`LaoHac`) -> `voice/T284_LaoHac_sc65.wav` *(`gốc: [hiền]`)*
```text
[warmly] Có gì đâu mà xin lỗi, tôi già rồi hay quên lắm. Ông bà tốt với tôi thế này, tôi cảm ơn còn không hết nữa cơ.
```

**`T285`** (`Narrator`) -> `voice/T285_Narrator_sc65.wav` *(`gốc: [khẽ]`)*
```text
Tôi hỏi: cụ còn giận nhà tôi không hả cụ? Lão đáp: giận gì đâu ông, ông bà tốt với tôi lắm mà. Lão nhận khoai, rồi chia phần để dành như mọi khi, chia rất ngay ngắn.
```

**`T286`** (`Narrator`) -> `voice/T286_Narrator_sc65.wav` *(`gốc: [xuống]`)*
```text
Tôi tự hứa sẽ để ý đến lão hơn, hứa rất thật lòng hôm ấy. Vậy mà lời hứa ấy tôi giữ được rất ít ngày, ít đến mức sau này nghĩ lại, tôi không dám tự tha thứ cho mình đâu.
```

### `SC66` (`122` tiếng) — `Lớp thiếu tiếng sủa, đêm gió` · `T287–T290` · `[NO-HUMOR ZONE]`
- **Diễn xuất:** Lớp yên là dấu hiệu mất mát; đêm gió không tiếng sủa đáp lại.
- **Âm thanh / nhịp cảnh:** AMB `lớp học làng buổi sáng, tiếng gió tán đa và sân nắng ngoài cửa sổ` · FOLEY `cổng tre/cửa gỗ kẽo kẹt`

**`T287`** (`HocTro`) -> `voice/T287_HocTro_sc66.wav` *(`gốc: [lên khẽ]`)*
```text
[curious] Thầy ơi, bao giờ cậu Vàng về hả thầy? Lớp mình dạo này yên quá, con không quen đâu thầy ạ.
```

**`T288`** (`Narrator`) -> `voice/T288_Narrator_sc66.wav` *(`gốc: [kể]`)*
```text
Lớp học dạo này yên hơn hẳn, trẻ con không ngó sang sân nữa. Tôi đáp: cậu đi xa rồi, các em học bài đi nhé, ngoan nào.
```

**`T289`** (`Narrator`) -> `voice/T289_Narrator_sc66.wav` *(`gốc: [kể chậm]`)*
```text
Đêm gió lớn, nhà lão tối om, không một ngọn đèn. Ngày trước gió đến là cậu sủa đáp lại ngay, sủa vang cả xóm, còn giờ gió đi qua, sân vắng lặng thinh.
```

**`T290`** (`Narrator`) -> `voice/T290_Narrator_sc66.wav` *(`gốc: [xuống]`)*
```text
Tôi muốn sang ngồi cùng lão một lúc, vậy mà chân cứ chần chừ mãi không bước. Thiếu một tiếng sủa thôi mà cả xóm như thiếu một người gác đêm, thiếu một cách lặng lẽ đến khó chịu.
```

### `SC67` (`137` tiếng) — `Binh Tư sang hỏi cậu đâu` · `T291–T295` · `[NO-HUMOR ZONE]`
- **Diễn xuất:** Binh Tư hỏi tự nhiên chạm vết thương; gieo quan hệ để cảnh 77 lão sang nhà anh ta.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T295 tách đoạn trích sau “Binh Tư hỏi:” sang giọng Binh Tư 245 (+1 đoạn trích nữa trong cùng VO, tách lần lượt đúng người nói). Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `chén trà chạm bàn gỗ`

**`T291`** (`Narrator`) -> `voice/T291_Narrator_sc67.wav` *(`gốc: [kể]`)*
```text
Binh Tư sang chơi, nhìn quanh sân rồi hỏi rất tự nhiên: cậu Vàng đâu cụ, sao sân vắng thế này? Câu hỏi tự nhiên ấy chạm đúng vết thương chưa kịp khép của lão.
```

**`T292`** (`LaoHac`) -> `voice/T292_LaoHac_sc67.wav` *(`gốc: [xuống]`)*
```text
[sober] Tôi bán cậu rồi anh ạ. Bán rồi, cậu đi xa rồi, sân mới vắng thế này đấy.
```

**`T293`** (`BinhTu`) -> `voice/T293_BinhTu_sc67.wav` *(`gốc: [ngạc nhiên]`)*
```text
[surprised] Cụ thương cậu thế mà cũng bán à? Tôi tưởng cụ với cậu ở với nhau mãi chứ, ai ngờ đâu.
```

**`T294`** (`LaoHac`) -> `voice/T294_LaoHac_sc67.wav` *(`gốc: [chậm]`)*
```text
[measured] Thương nên mới phải bán anh ạ. Tôi tự lo được, anh yên tâm nhé, đừng lo cho tôi làm gì.
```

**`T295`** (`Narrator`) -> `voice/T295_Narrator_sc67.wav` *(`gốc: [chậm]`)*
```text
Binh Tư hỏi: cụ cần gì cứ gọi tôi nhé, đừng ngại đấy. Lão đáp: cảm ơn anh, tôi nhớ rồi. Hai người từng khó thân nhau, vậy mà hôm ấy Binh Tư là người hỏi thăm lão thật lòng nhất xóm.
```

### `SC68` (`154` tiếng) — `Tôi đưa tiền, lão chặn tay` · `T296–T300` · `[NO-HUMOR ZONE]`
- **Diễn xuất:** Tiền giúp bị chặn lại: lão chặn lòng thương hại, ông giáo lạnh người.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T296 tách đoạn trích sau “Lão xua tay ngay:” sang giọng Lão Hạc 224. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `cổng tre/cửa gỗ kẽo kẹt, đồng xu/túi vải đặt nhẹ`

**`T296`** (`Narrator`) -> `voice/T296_Narrator_sc68.wav` *(`gốc: [ấm]`)*
```text
Tôi ngỏ ý: cụ nhận ít tiền này đi, ăn cho lại sức nhé, tôi gửi cụ thôi mà. Lão xua tay ngay: ông tốt với tôi, tôi ghi lòng lắm, nhưng tiền này tôi không nhận đâu.
```

**`T297`** (`LaoHac`) -> `voice/T297_LaoHac_sc68.wav` *(`gốc: [chậm]`)*
```text
[measured] Thêm một món nợ nữa thì tôi biết lấy gì mà trả hả ông? Tôi tự lo được, ông yên tâm đi nhé.
```

**`T298`** (`Narrator`) -> `voice/T298_Narrator_sc68.wav` *(`gốc: [xuống]`)*
```text
Lại câu tự lo được ấy nữa. Tôi lạnh cả người, lạnh từ bàn tay bị chặn lại lan lên tận ngực, vì tôi hiểu lão đã quyết xong điều gì đó rồi.
```

**`T299`** (`VoOngGiao`) -> `voice/T299_VoOngGiao_sc68.wav` *(`gốc: [lo]`)*
```text
[sober] Lão Hạc sao rồi hả ông? Ông sang lâu thế mà về mặt tái đi vậy, có chuyện gì không?
```

**`T300`** (`Narrator`) -> `voice/T300_Narrator_sc68.wav` *(`gốc: [chậm]`)*
```text
Tôi đáp chậm: lão đã quyết xong điều gì đó rồi bà ạ, quyết từ lâu rồi ấy. Bà hỏi quyết điều gì, tôi bảo tôi chưa biết, chỉ thấy lạnh người thôi, lạnh một cách không giải thích được.
```

### `SC69` (`164` tiếng) — `Gửi ba mươi đồng và giấy vườn` · `T301–T305` · `[NO-HUMOR ZONE]`
- **Diễn xuất:** Lão gửi tiền và giấy vườn, gửi cả phần đời còn lại vào tay hàng xóm.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `cổng tre/cửa gỗ kẽo kẹt, đồng xu/túi vải đặt nhẹ, giấy cũ sột soạt`

**`T301`** (`LaoHac`) -> `voice/T301_LaoHac_sc69.wav` *(`gốc: [trang trọng]`)*
```text
[sober] Ông giáo, tôi nhờ ông một việc quan trọng nhé. Việc này tôi chỉ dám nhờ ông thôi, ông giúp tôi được không?
```

**`T302`** (`Narrator`) -> `voice/T302_Narrator_sc69.wav` *(`gốc: [ấm]`)*
```text
Tôi đáp: cụ cứ nói đi, tôi giúp ngay, cụ đừng ngại gì cả đâu ạ. Lão đặt lên bàn ba mươi đồng và giấy vườn ba sào, đặt ngay ngắn như đặt một lời hứa vậy.
```

**`T303`** (`Narrator`) -> `voice/T303_Narrator_sc69.wav` *(`gốc: [kể chậm]`)*
```text
Ba mươi đồng ấy gồm tiền dành dụm của lão và năm đồng bán cậu. Tôi hỏi: sao cụ gửi hết cho tôi thế hả cụ, cụ giữ mà tiêu chứ?
```

**`T304`** (`LaoHac`) -> `voice/T304_LaoHac_sc69.wav` *(`gốc: [chậm]`)*
```text
[measured] Tôi gửi ông giữ hộ nhé, ở nhà ông tôi yên lòng hơn. Gửi rồi tôi mới yên lòng được ông ạ, già rồi phải lo xa, phòng khi ốm đau mà.
```

**`T305`** (`Narrator`) -> `voice/T305_Narrator_sc69.wav` *(`gốc: [chậm]`)*
```text
Tôi hỏi: cụ ốm đau thì cứ nhắn tôi, sao phải gửi hết thế này? Lão chỉ cười hiền không đáp. Ba mươi đồng và giấy vườn, lão gửi như gửi cả phần đời còn lại vào tay hàng xóm vậy.
```

### `SC70` (`132` tiếng) — `Dặn hai việc` · `T306–T309` · `[NO-HUMOR ZONE]`
- **Diễn xuất:** Dặn giấy vườn trao con, ba mươi đồng giữ riêng; hook khoản tiền lo việc gì.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T307 tách đoạn trích sau “Lão nói tiếp:” sang giọng Lão Hạc 224; T308 tách đoạn trích sau “Lão đáp:” sang giọng Lão Hạc 224. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `cổng tre/cửa gỗ kẽo kẹt, giấy cũ sột soạt`

**`T306`** (`LaoHac`) -> `voice/T306_LaoHac_sc70.wav` *(`gốc: [chậm]`)*
```text
[measured] Giấy vườn ba sào này, con tôi về thì ông trao lại nhé. Ông nói với nó là cha giữ vườn nguyên vẹn, chờ nó về dựng nghiệp, ông nhớ nói rõ giúp tôi.
```

**`T307`** (`Narrator`) -> `voice/T307_Narrator_sc70.wav` *(`gốc: [chậm]`)*
```text
Tôi hứa: tôi sẽ nói rõ, cụ yên tâm đi nhé. Lão nói tiếp: còn ba mươi đồng này, ông giữ riêng giúp tôi, đừng lẫn với tiền nhà ông đấy.
```

**`T308`** (`Narrator`) -> `voice/T308_Narrator_sc70.wav` *(`gốc: [khẽ]`)*
```text
Tôi hỏi: giữ riêng để làm gì hả cụ, cụ nói rõ cho tôi nghe với? Lão đáp: việc ấy tôi nói rõ ngay bây giờ đây, ông nghe kỹ nhé.
```

**`T309`** (`Narrator`) -> `voice/T309_Narrator_sc70.wav` *(`gốc: [nghẹn nhẹ]`)*
```text
[sad] Tôi cất cả hai thứ vào hòm gỗ, khóa lại cẩn thận. Hòm gỗ nhẹ tênh, vậy mà tôi thấy nặng như đá, nặng vì tôi chưa biết mình đang giữ điều gì cho lão nữa.
```

### `SC71` (`136` tiếng) — `Ba mươi đồng lo hậu sự` · `T310–T313` · `[NO-HUMOR ZONE]`
- **Diễn xuất:** Lão dặn tiền lo việc cuối, đừng phiền hàng xóm; hàm ý, không mô tả cách thức.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T311 tách đoạn trích sau “Lão cười hiền:” sang giọng Lão Hạc 224; T312 tách đoạn trích sau “Lão đáp:” sang giọng Lão Hạc 224. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `cổng tre/cửa gỗ kẽo kẹt, đồng xu/túi vải đặt nhẹ`

**`T310`** (`LaoHac`) -> `voice/T310_LaoHac_sc71.wav` *(`gốc: [chậm]`)*
```text
[measured] Nếu tôi có mệnh hệ gì... thì ba mươi đồng ấy ông lo ma chay cho tôi nhé. Đừng phiền hàng xóm, thế là tôi yên lòng rồi ông ạ.
```

**`T311`** (`Narrator`) -> `voice/T311_Narrator_sc71.wav` *(`gốc: [hoảng nhẹ]`)*
```text
[surprised] Tôi giật mình: cụ nói gì lạ thế, đừng nghĩ quẩn nhé cụ, cụ còn phải chờ con về cơ mà. Lão cười hiền: tôi nói phòng xa thôi ông ạ, phòng xa cho yên lòng ấy mà.
```

**`T312`** (`Narrator`) -> `voice/T312_Narrator_sc71.wav` *(`gốc: [lo]`)*
```text
[sober] Tôi hỏi: cụ hứa giữ sức chờ con về chứ, cụ hứa với tôi đi? Lão đáp: tôi hứa, ông tốt quá, tôi không biết lấy gì đền đáp ông nữa.
```

**`T313`** (`Narrator`) -> `voice/T313_Narrator_sc71.wav` *(`gốc: [nghẹn]`)*
```text
[sad] Ba mươi đồng lo hậu sự, lão tính trước cả việc cuối cùng để không phiền ai. Đến phút cuối, lão vẫn sợ làm phiền người khác, sợ hơn cả nỗi sợ của chính mình nữa cơ.
```

### `SC72` (`104` tiếng) — `Quét sân sạch sẽ lạ thường` · `T314–T316` · `[NO-HUMOR ZONE]`
- **Diễn xuất:** Sân sạch như người chuẩn bị rời nhà, câu yên lòng làm lạnh gáy.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T314 tách đoạn trích sau “Lão cười:” sang giọng Lão Hạc 224. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `bát sứ, đũa chạm nhẹ, chổi tre quét sân đất, chõng tre cọt kẹt nhẹ`

**`T314`** (`Narrator`) -> `voice/T314_Narrator_sc72.wav` *(`gốc: [kể]`)*
```text
Tôi hỏi: cụ dọn nhà đón ai thế, sân sạch lạ thường vậy hả cụ? Lão cười: dọn cho sạch thôi ông ạ, ở cho yên lòng ấy mà.
```

**`T315`** (`Narrator`) -> `voice/T315_Narrator_sc72.wav` *(`gốc: [chậm]`)*
```text
Chõng xếp ngay ngắn, bát của cậu cất kỹ ở góc hiên, mọi thứ đâu vào đấy cả. Yên lòng, lại câu ấy nữa, tôi nghe mà lạnh gáy, lạnh dần theo từng ngày.
```

**`T316`** (`Narrator`) -> `voice/T316_Narrator_sc72.wav` *(`gốc: [xuống]`)*
```text
Sân quét sạch sẽ lạ thường, sạch như một người chuẩn bị rời nhà và không muốn để lại dấu vết buồn nào cho người ở lại. Lúc ấy tôi thấy lạ, vậy mà vẫn không hỏi cho ra lẽ được.
```

### `SC73` (`118` tiếng) — `Lá thư bặt tin một năm` · `T317–T319` · `[NO-HUMOR ZONE]`
- **Diễn xuất:** Hàng xóm có thư gửi con, nhà lão bặt thư; hai cánh cổng hai số phận.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `cổng tre/cửa gỗ kẽo kẹt, giấy cũ sột soạt`

**`T317`** (`HangXom`) -> `voice/T317_HangXom_sc73.wav` *(`gốc: [kể]`)*
```text
Ông giáo viết hộ tôi lá thư gửi con nhé. Tôi nói ông viết giúp, chữ tôi xấu lắm, con tôi đọc không nổi đâu ạ.
```

**`T318`** (`Narrator`) -> `voice/T318_Narrator_sc73.wav` *(`gốc: [ấm]`)*
```text
Viết xong, hàng xóm cảm ơn rối rít, cầm thư về như cầm của quý vậy. Cầm lá thư ấy, tôi lại nghĩ đến con lão Hạc, nghĩ đến lá thư nhà lão đã bặt tin khoảng một năm nay rồi.
```

**`T319`** (`Narrator`) -> `voice/T319_Narrator_sc73.wav` *(`gốc: [chậm]`)*
```text
Tôi viết sẵn một lá thư, để trong hòm cùng giấy vườn, viết những điều lão dặn và cả những điều lão không dặn nữa. Lá thư bặt tin một năm, lão vẫn chờ, chờ đợi là nghề duy nhất lão làm đến tận cuối mà không ai trả công cả.
```

### `SC74` (`118` tiếng) — `Bữa cơm vợ chồng tôi` · `T320–T323` · `[NO-HUMOR ZONE]`
- **Diễn xuất:** Vợ giục sang ở với lão, ông giáo lại hẹn mai; chữ mai lặp lại đáng sợ.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T321 tách đoạn trích sau “Vợ bảo:” sang giọng Vợ ông giáo 128; T322 tách đoạn trích sau “Bà hỏi ngay:” sang giọng Vợ ông giáo 128. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `cổng tre/cửa gỗ kẽo kẹt, bát sứ, đũa chạm nhẹ`

**`T320`** (`VoOngGiao`) -> `voice/T320_VoOngGiao_sc74.wav` *(`gốc: [khẽ]`)*
```text
[measured] Lão gửi tiền với giấy vườn thật à ông? Gửi hết cả như thế, tôi nghe mà lo quá ông ạ.
```

**`T321`** (`Narrator`) -> `voice/T321_Narrator_sc74.wav` *(`gốc: [chậm]`)*
```text
Tôi gật đầu: dặn kỹ như người sắp đi xa vậy bà ạ, dặn từng việc một không sót việc nào. Vợ bảo: ông sang ở với lão mấy hôm đi, đừng để lão một mình nữa nhé.
```

**`T322`** (`Narrator`) -> `voice/T322_Narrator_sc74.wav` *(`gốc: [xuống]`)*
```text
Tôi đáp: mai tôi sang bà ạ. Bà hỏi ngay: lại mai à ông, mai mãi thế này sao được?
```

**`T323`** (`Narrator`) -> `voice/T323_Narrator_sc74.wav` *(`gốc: [chậm]`)*
```text
Bữa cơm vợ chồng tôi hôm ấy ngon mà nuốt không trôi. Bên kia hàng rào, có người đang ăn những bữa cuối một mình, còn tôi thì vẫn hẹn mai, hẹn một cách nhẹ nhàng đến tàn nhẫn.
```

### `SC75` (`135` tiếng) — `Lời chào cuối qua hàng rào` · `T324–T327` · `[NO-HUMOR ZONE]`
- **Diễn xuất:** Lời chào bình thường đến đau lòng, ông giáo yên tâm giả tạo đi dạy.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T325 tách đoạn trích sau “Lão xua tay:” sang giọng Lão Hạc 224; T326 tách đoạn trích sau “Lão đáp:” sang giọng Lão Hạc 224. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `bước chân trên nền đất và gió qua rào`

**`T324`** (`LaoHac`) -> `voice/T324_LaoHac_sc75.wav` *(`gốc: [hiền]`)*
```text
[warmly] Ông giáo đi dạy sớm thế ạ? Sáng nay trời đẹp, ông đi dạy vui nhé, đừng lo cho tôi đâu.
```

**`T325`** (`Narrator`) -> `voice/T325_Narrator_sc75.wav` *(`gốc: [ấm]`)*
```text
Tôi đáp: cụ ăn sáng chưa, tôi mang khoai sang cho cụ nhé? Lão xua tay: tôi ăn rồi ông ạ, ông cứ đi dạy đi, chiều tôi bận chút việc, ông đừng sang nhé.
```

**`T326`** (`Narrator`) -> `voice/T326_Narrator_sc75.wav` *(`gốc: [kể]`)*
```text
Tôi hỏi: chiều tôi sang ngồi chơi một lúc được không ạ? Lão đáp: chiều nay thì thôi ông ạ, để hôm khác nhé. Tôi yên tâm đi dạy, yên tâm một cách giả tạo mà chính tôi cũng không biết.
```

**`T327`** (`Narrator`) -> `voice/T327_Narrator_sc75.wav` *(`gốc: [xuống]`)*
```text
Lời chào cuối qua hàng rào nghe bình thường đến đau lòng. Tôi đã đáp lại như mọi ngày, như không có gì sắp xảy ra cả, vậy mà đó là lần cuối tôi nghe lão chào tôi.
```

### `SC76` (`132` tiếng) — `Bóng lão về phía cuối xóm` · `T328–T331` · `[NO-HUMOR ZONE]`
- **Diễn xuất:** Trẻ con ngừng đọc nhìn bóng lão; ông giáo gọi với, lão không quay đầu.
- **Âm thanh / nhịp cảnh:** AMB `đường đất làng vắng buổi sớm/chiều, gió qua lũy tre` · FOLEY `cổng tre/cửa gỗ kẽo kẹt`

**`T328`** (`Narrator`) -> `voice/T328_Narrator_sc76.wav` *(`gốc: [chậm]`)*
```text
Trẻ con đang đọc bài bỗng ngừng lại, nhìn ra cổng làng. Tôi nhìn theo thì thấy bóng lão chống gậy đi về phía cuối xóm, đi chậm mà không dừng lại đâu.
```

**`T329`** (`Narrator`) -> `voice/T329_Narrator_sc76.wav` *(`gốc: [lên]`)*
```text
[measured] Tôi gọi với theo: cụ Hạc ơi, cụ đi đâu thế hả cụ? Lão chống gậy đi tiếp, không quay đầu lại, qua cổng nhà tôi cũng không ghé vào nữa.
```

**`T330`** (`Narrator`) -> `voice/T330_Narrator_sc76.wav` *(`gốc: [xuống]`)*
```text
Tôi hạ tay xuống, nhìn bóng lão khuất dần cuối xóm. Tiếng đọc bài trong lớp cũng lặng theo, lặng như cả lớp vừa tiễn một người đi xa vậy.
```

**`T331`** (`Narrator`) -> `voice/T331_Narrator_sc76.wav` *(`gốc: [nghẹn]`)*
```text
[sad] Bóng lão nhỏ dần trong chiều, tôi nhìn theo mà không gọi lại lần nữa. Đó là điều tôi ân hận nhất, ân hận vì đã để một bóng người đi khuất mà không chạy theo giữ lại.
```

### `SC77` (`147` tiếng) — `Ngưỡng cửa nhà Binh Tư` · `T332–T336` · `[NO-HUMOR ZONE]`
- **Diễn xuất:** Lão khép nép ngưỡng cửa nhà Binh Tư, bước qua là quyết định không quay lại.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T333 tách đoạn trích sau “Binh Tư kể:” sang giọng Binh Tư 245. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `cổng tre/cửa gỗ kẽo kẹt`

**`T332`** (`Narrator`) -> `voice/T332_Narrator_sc77.wav` *(`gốc: [kể chậm]`)*
```text
Chiều hôm sau, lão sang nhà Binh Tư. Tôi không có mặt hôm ấy đâu, Binh Tư kể lại sau này, kể từng chi tiết một mà giọng vẫn còn run.
```

**`T333`** (`Narrator`) -> `voice/T333_Narrator_sc77.wav` *(`gốc: [kể]`)*
```text
Binh Tư kể: cụ Hạc đứng ở cửa, khép nép lắm ông giáo ạ. Tôi mời vào nhà, cụ cứ đứng ngoài hiên thôi, không chịu bước vào đâu.
```

**`T334`** (`BinhTu`) -> `voice/T334_BinhTu_sc77.wav` *(`gốc: [lên]`)*
```text
[curious] Cụ sang có việc gì, cụ cứ nói đi ạ. Cụ vào nhà ngồi đã, sao cụ cứ đứng ngoài thế này?
```

**`T335`** (`LaoHac`) -> `voice/T335_LaoHac_sc77.wav` *(`gốc: [khép nép]`)*
```text
[measured] Tôi đứng đây nói cũng được anh ạ, không cần vào nhà đâu. Anh nghe tôi nói một việc này nhé.
```

**`T336`** (`Narrator`) -> `voice/T336_Narrator_sc77.wav` *(`gốc: [chậm]`)*
```text
Binh Tư ngạc nhiên lắm, cụ Hạc có bao giờ thế đâu, cụ nói nhỏ như sợ ai nghe thấy vậy. Bước qua ngưỡng cửa ấy là bước qua một quyết định không quay lại được nữa, mà lúc ấy không ai biết cả.
```

### `SC78` (`129` tiếng) — `Xin ít bột đắng` · `T337–T341` · `[NO-HUMOR ZONE]`
- **Diễn xuất:** Từ đây cắt hẳn hài/meme/badge vui; gói khăn kín chỉ hàm ý, không mở, không thấy bột.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T341 tách đoạn trích sau “Lão đáp:” sang giọng Lão Hạc 224. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `tiếng vải sột soạt nhẹ` · giữ nhịp lặng room tone nhẹ, cấm hiệu ứng/nhạc vui

**`T337`** (`LaoHac`) -> `voice/T337_LaoHac_sc78.wav` *(`gốc: [khép nép]`)*
```text
[measured] Anh Binh Tư, tôi xin ít bột đắng nhé. Chó lạ cứ phá vườn nhà tôi, tôi muốn trị nó anh ạ.
```

**`T338`** (`BinhTu`) -> `voice/T338_BinhTu_sc78.wav` *(`gốc: [lên]`)*
```text
[sober] Cụ mà cũng trị chó à? Cụ thương cậu Vàng thế cơ mà, sao nay cụ lại xin thứ này hả cụ?
```

**`T339`** (`LaoHac`) -> `voice/T339_LaoHac_sc78.wav` *(`gốc: [xuống]`)*
```text
Cậu Vàng thì tôi bán rồi, nên vườn chẳng còn ai trông nữa anh ạ. Chó lạ vào phá từ ngày cậu đi đấy.
```

**`T340`** (`BinhTu`) -> `voice/T340_BinhTu_sc78.wav` *(`gốc: [lo]`)*
```text
[sober] Cụ chắc chứ, thứ này mạnh lắm đấy cụ ạ. Vườn nhà cụ, chó lạ vào từ bao giờ thế hả cụ?
```

**`T341`** (`Narrator`) -> `voice/T341_Narrator_sc78.wav` *(`gốc: [chậm]`)*
```text
Lão đáp: tôi chắc rồi, anh cho tôi xin nhé. Câu nói ấy nghe không xuôi chút nào, Binh Tư kể lại thế, không xuôi vì lão thương chó như con, vậy mà bỗng xin bột đắng trị chó.
```

### `SC79` (`113` tiếng) — `Lời dặn của Binh Tư` · `T342–T345` · `[NO-HUMOR ZONE]`
- **Diễn xuất:** Binh Tư dặn cẩn thận mà không hiểu mình đang dặn điều gì.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T345 tách đoạn trích sau “Lão đáp:” sang giọng Lão Hạc 224. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `cổng tre/cửa gỗ kẽo kẹt, tiếng vải sột soạt nhẹ`

**`T342`** (`BinhTu`) -> `voice/T342_BinhTu_sc79.wav` *(`gốc: [lo]`)*
```text
[sober] Cụ cẩn thận nhé, thứ này mạnh lắm đấy. Cụ để xa trẻ con, đừng lẫn vào thức ăn, cụ nhớ chưa ạ?
```

**`T343`** (`LaoHac`) -> `voice/T343_LaoHac_sc79.wav` *(`gốc: [chậm]`)*
```text
[measured] Tôi biết rồi anh ạ, anh yên tâm đi nhé. Tôi cẩn thận lắm, anh đừng lo cho tôi làm gì.
```

**`T344`** (`BinhTu`) -> `voice/T344_BinhTu_sc79.wav` *(`gốc: [lo]`)*
```text
[sober] Cụ có chuyện gì giấu tôi không hả cụ? Cụ đổi ý thì mang trả tôi nhé, tôi nhận lại ngay, cụ đừng ngại đâu.
```

**`T345`** (`Narrator`) -> `voice/T345_Narrator_sc79.wav` *(`gốc: [kể]`)*
```text
Lão đáp: không có gì đâu, tôi không đổi ý đâu anh ạ. Binh Tư đưa gói khăn, lòng ngờ ngợ không yên, ngờ mà không giữ lão lại được, vì lão nói bình thản quá, bình thản đến mức không ai dám ngăn.
```

### `SC80` (`134` tiếng) — `Ghé nhìn vườn lần cuối` · `T346–T349` · `[NO-HUMOR ZONE]`
- **Diễn xuất:** Vườn nguyên vẹn là lời chào gửi người vắng mặt; lão gật đầu với vườn.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T348 tách đoạn trích sau “Binh Tư kể:” sang giọng Binh Tư 245 (+1 đoạn trích nữa trong cùng VO, tách lần lượt đúng người nói). Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `đường đất làng vắng buổi sớm/chiều, gió qua lũy tre` · FOLEY `cổng tre/cửa gỗ kẽo kẹt, tiếng vải sột soạt nhẹ`

**`T346`** (`Narrator`) -> `voice/T346_Narrator_sc80.wav` *(`gốc: [chậm]`)*
```text
Lão cầm gói khăn, đi chậm về nhà. Đến cổng vườn, lão dừng lại, ghé nhìn vườn rất lâu mà không bước vào, nhìn như nhìn mặt con mình vậy.
```

**`T347`** (`Narrator`) -> `voice/T347_Narrator_sc80.wav` *(`gốc: [chậm]`)*
```text
Mọi thứ nguyên vẹn như đã hứa với con: luống rau thẳng, bờ cỏ sạch, cổng vườn khép hờ. Lão gật đầu một mình, rồi quay vào nhà, không nói một lời nào cả.
```

**`T348`** (`Narrator`) -> `voice/T348_Narrator_sc80.wav` *(`gốc: [kể]`)*
```text
Binh Tư kể: cụ gật đầu với vườn, như chào ai vậy ông giáo ạ. Tôi hỏi: anh có gọi cụ lại không? Anh đáp: tôi gọi rồi, cụ không quay lại đâu.
```

**`T349`** (`Narrator`) -> `voice/T349_Narrator_sc80.wav` *(`gốc: [nghẹn]`)*
```text
[sad] Vườn xanh vì lời hứa, còn nhà vắng cũng vì lời hứa ấy. Lão nhìn vườn lần cuối, nhìn lâu như muốn ghi nhớ từng luống rau, để mang theo một hình ảnh nguyên vẹn mà đi.
```

### `SC81` (`141` tiếng) — `Đèn tắt sớm, tôi không gõ` · `T350–T353` · `[NO-HUMOR ZONE]`
- **Diễn xuất:** Cửa đóng đèn tắt, ông giáo đi qua không gõ; tôn trọng yên tĩnh thành ân hận.
- **Âm thanh / nhịp cảnh:** AMB `đêm làng Bắc Bộ tĩnh, tiếng dế ngoài vườn tre và gió nhẹ` · FOLEY `cổng tre/cửa gỗ kẽo kẹt` · giữ nhịp lặng room tone nhẹ, cấm hiệu ứng/nhạc vui

**`T350`** (`Narrator`) -> `voice/T350_Narrator_sc81.wav` *(`gốc: [rất chậm]`)*
```text
[measured] Đèn nhà lão tắt sớm hôm ấy, cửa đóng im ỉm. Tôi đi qua cánh cửa đóng ấy... mà không gõ, không gõ một tiếng nào cả.
```

**`T351`** (`Narrator`) -> `voice/T351_Narrator_sc81.wav` *(`gốc: [khẽ]`)*
```text
Tôi thì cứ nghĩ lão ngủ sớm cho lại sức, nên nghĩ thế rồi lại bước tiếp về nhà mình, mà không gõ cửa hỏi một câu. Cánh cửa ấy, tôi sẽ nhớ suốt đời, nhớ mỗi lần đi qua một cánh cửa đóng.
```

**`T352`** (`Narrator`) -> `voice/T352_Narrator_sc81.wav` *(`gốc: [chậm]`)*
```text
Binh Tư đêm ấy cũng trằn trọc, định sáng mai sang hỏi lại lão cho rõ. Vậy mà sáng ra thì mọi chuyện đã muộn rồi, muộn cho cả hai chúng tôi.
```

**`T353`** (`Narrator`) -> `voice/T353_Narrator_sc81.wav` *(`gốc: [xuống]`)*
```text
Tôi tôn trọng sự yên tĩnh của lão, vậy mà không biết đó là yên tĩnh cuối cùng. Có những lúc gõ cửa làm phiền người ta một chút, còn hơn đi qua rồi ân hận cả đời.
```

### `SC82` (`123` tiếng) — `Đêm trằn trọc, chữ mai` · `T354–T357` · `[NO-HUMOR ZONE]`
- **Diễn xuất:** Đêm cuối chữ mai đè nặng ngực, gió qua rào không tiếng sủa đáp.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T354 tách đoạn trích sau “Bà hỏi khẽ:” sang giọng Vợ ông giáo 128; T355 tách đoạn trích sau “Bà bảo:” sang giọng Vợ ông giáo 128. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `đêm làng Bắc Bộ tĩnh, tiếng dế ngoài vườn tre và gió nhẹ` · FOLEY `cổng tre/cửa gỗ kẽo kẹt` · giữ nhịp lặng room tone nhẹ, cấm hiệu ứng/nhạc vui

**`T354`** (`Narrator`) -> `voice/T354_Narrator_sc82.wav` *(`gốc: [kể chậm]`)*
```text
Đêm ấy tôi trằn trọc mãi không ngủ được, vợ tôi cũng thức giấc theo. Bà hỏi khẽ: ông lo chuyện lão Hạc à, sao ông cứ trở mình mãi thế?
```

**`T355`** (`Narrator`) -> `voice/T355_Narrator_sc82.wav` *(`gốc: [chậm]`)*
```text
Tôi đáp: mai tôi sang sớm bà ạ, ở với cụ cả ngày luôn nhé. Bà bảo: ừ, mai sang sớm nhé ông, đừng hẹn nữa đấy.
```

**`T356`** (`VoOngGiao`) -> `voice/T356_VoOngGiao_sc82.wav` *(`gốc: [khẽ]`)*
```text
[measured] Ông có sang gõ cửa lão không? Đèn nhà lão tắt sớm thế, tôi cũng thấy lo lo ông ạ.
```

**`T357`** (`Narrator`) -> `voice/T357_Narrator_sc82.wav` *(`gốc: [xuống]`)*
```text
Tôi đáp: mai sang sớm, giờ để cụ ngủ đã bà ạ. Chữ mai trong đêm ấy nghe xa lắm, nhỏ thôi mà đè lên ngực tôi nặng như đá, còn ngoài sân gió qua hàng rào, không một tiếng sủa nào đáp lại nữa.
```

### `SC83` (`123` tiếng) — `Sáng hôm sau, cổng vẫn đóng` · `T358–T361` · `[NO-HUMOR ZONE]`
- **Diễn xuất:** Callback buổi sáng cảnh 01: người làng trước cổng đóng, không ai bàn tán nữa.
- **Âm thanh / nhịp cảnh:** AMB `đường đất làng vắng buổi sớm/chiều, gió qua lũy tre` · FOLEY `cổng tre/cửa gỗ kẽo kẹt` · giữ nhịp lặng room tone nhẹ, cấm hiệu ứng/nhạc vui

**`T358`** (`Narrator`) -> `voice/T358_Narrator_sc83.wav` *(`gốc: [nhanh dần]`)*
```text
[measured] Sáng hôm sau, người làng xôn xao trước cổng nhà lão. Gọi mãi không ai thưa, cổng vẫn đóng im, đóng một cách khác hẳn mọi ngày, đóng đến mức ai cũng sợ.
```

**`T359`** (`Narrator`) -> `voice/T359_Narrator_sc83.wav` *(`gốc: [hoảng]`)*
```text
[sober] Tôi chạy sang, hỏi dồn: lão Hạc đâu, lão làm sao rồi hả các bác? Binh Tư cũng chạy đến, mặt tái đi, nói mà giọng nghẹn lại.
```

**`T360`** (`BinhTu`) -> `voice/T360_BinhTu_sc83.wav` *(`gốc: [nghẹn]`)*
```text
[sad] Tối qua cụ còn sang nhà tôi cơ mà... cụ còn đứng ở cửa nhà tôi nói chuyện hẳn hoi ông giáo ạ.
```

**`T361`** (`Narrator`) -> `voice/T361_Narrator_sc83.wav` *(`gốc: [chậm]`)*
```text
Không ai nói thành lời điều mọi người đang sợ cả. Cánh cổng trong câu chuyện mở đầu, chính là lúc này đây, cánh cổng đóng hôm ấy không còn là cổng nữa, nó là một câu trả lời.
```

### `SC84` (`142` tiếng) — `Cánh cửa mở ra` · `T362–T365` · `[NO-HUMOR ZONE]`
- **Diễn xuất:** Máy dừng ngưỡng cửa, không vào trong, không trực diện; hàm ý trọn vẹn.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `cổng tre/cửa gỗ kẽo kẹt` · giữ nhịp lặng room tone nhẹ, cấm hiệu ứng/nhạc vui

**`T362`** (`Narrator`) -> `voice/T362_Narrator_sc84.wav` *(`gốc: [rất chậm]`)*
```text
[measured] Cánh cửa mở ra. Bên trong tối và lặng, lặng đến mức tôi không dám bước vào ngay, chỉ đứng ở ngưỡng cửa mà gọi khẽ một tiếng cụ Hạc.
```

**`T363`** (`Narrator`) -> `voice/T363_Narrator_sc84.wav` *(`gốc: [nghẹn]`)*
```text
[sad] Tôi không kể thêm điều gì trong nhà ấy đâu. Lão đã lặng lẽ bước ra khỏi cuộc đời, không phiền ai, không đụng vào tiền của con, đúng như lão đã sắp xếp từ lâu rồi.
```

**`T364`** (`Narrator`) -> `voice/T364_Narrator_sc84.wav` *(`gốc: [chậm]`)*
```text
Yên lòng của lão, thành nỗi đau của người ở lại như thế đấy. Tôi đứng ở ngưỡng cửa rất lâu, gọi thêm một tiếng nữa, vậy mà không ai thưa, lần này không ai thưa thật rồi.
```

**`T365`** (`Narrator`) -> `voice/T365_Narrator_sc84.wav` *(`gốc: [nghẹn]`)*
```text
[sad] Cánh cửa mở ra, và mọi điều tôi không dám nghĩ đều đã ở đó, lặng lẽ chờ tôi hiểu. Tôi hiểu ra thì đã muộn, muộn cho một lời gõ cửa từ đêm hôm trước rồi.
```

### `SC85` (`162` tiếng) — `Lo hậu sự đúng lời dặn` · `T366–T369` · `[NO-HUMOR ZONE]`
- **Diễn xuất:** Người từng bàn tán nay lặng lẽ lo việc; không ai cười nữa.
- **Âm thanh / nhịp cảnh:** AMB `sân và gian nhà gỗ yên tĩnh ngày lo hậu sự, gió nhẹ qua lũy tre` · FOLEY `đồng xu/túi vải đặt nhẹ, giấy cũ sột soạt, chổi tre quét sân đất` · giữ nhịp lặng room tone nhẹ, cấm hiệu ứng/nhạc vui

**`T366`** (`Narrator`) -> `voice/T366_Narrator_sc85.wav` *(`gốc: [kể chậm]`)*
```text
Người làng lặng lẽ lo hậu sự cho lão, lo đúng như lời lão dặn, không phiền ai thêm một đồng nào ngoài khoản lão để riêng. Vợ tôi khóc khẽ: ba mươi đồng lo hậu sự đúng dặn rồi ông ạ, đúng từng đồng một.
```

**`T367`** (`Narrator`) -> `voice/T367_Narrator_sc85.wav` *(`gốc: [chậm]`)*
```text
Người từng bàn tán đầu ngõ, nay lặng lẽ quét sân nhà lão, quét rất kỹ, không ai bàn tán, không ai cười nữa cả. Giấy vườn vẫn nguyên, chỉ người giữ lời hứa là không còn nữa thôi.
```

**`T368`** (`Narrator`) -> `voice/T368_Narrator_sc85.wav` *(`gốc: [chậm]`)*
```text
Lão nằm lại ven làng, mộ đơn sơ, cỏ xanh. Từ mộ nhìn ra thấy vườn nhà lão xanh xa xa, xanh như lão vẫn đang trông hộ vậy, trông hộ đến tận khi không còn nữa.
```

**`T369`** (`Narrator`) -> `voice/T369_Narrator_sc85.wav` *(`gốc: [xuống]`)*
```text
Cả xóm lặng lẽ làm phần việc cuối cho một người cả đời sợ phiền người khác. Việc cuối ấy lão cũng đã lo sẵn rồi, lo đến mức người ở lại chỉ còn biết khóc mà làm theo thôi.
```

### `SC86` (`131` tiếng) — `Binh Tư khóc, không phải lỗi của anh` · `T370–T373` · `[NO-HUMOR ZONE]`
- **Diễn xuất:** Binh Tư tự trách, ông giáo nói câu an ủi cũng là nói cho chính mình.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T371 tách đoạn trích sau “Binh Tư đáp:” sang giọng Binh Tư 245. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `bước chân trên nền đất và gió qua rào` · giữ nhịp lặng room tone nhẹ, cấm hiệu ứng/nhạc vui

**`T370`** (`BinhTu`) -> `voice/T370_BinhTu_sc86.wav` *(`gốc: [nghẹn]`)*
```text
[sad] Hôm qua cụ Hạc xin tôi gói bột đắng ông giáo ạ. Cụ nói trị chó phá vườn, tôi đã ngờ ngợ rồi, vậy mà tôi vẫn đưa, tôi ân hận quá.
```

**`T371`** (`Narrator`) -> `voice/T371_Narrator_sc86.wav` *(`gốc: [đau]`)*
```text
[sad] Tôi hỏi: anh đưa thật à? Binh Tư đáp: cụ thương cậu Vàng thế, tôi đâu có ngờ được điều này đâu ông, ai mà ngờ nổi chứ.
```

**`T372`** (`Narrator`) -> `voice/T372_Narrator_sc86.wav` *(`gốc: [chậm]`)*
```text
Tôi bảo: không phải lỗi của anh đâu, cụ quyết từ lâu rồi, từ ngày bán cậu Vàng cơ. Ra đi cũng lo không phiền ai, cụ tính hết cả rồi anh ạ.
```

**`T373`** (`Narrator`) -> `voice/T373_Narrator_sc86.wav` *(`gốc: [xuống]`)*
```text
Binh Tư khóc, tôi nói không phải lỗi của anh. Câu ấy tôi nói cho anh, mà cũng là nói cho chính mình nữa, nói cho người đã đi qua cửa đóng mà không gõ đêm hôm trước.
```

### `SC87` (`151` tiếng) — `Hiểu ra, và câu xin lửa` · `T374–T378` · `[NO-HUMOR ZONE]`
- **Diễn xuất:** Hiểu ra mọi dấu hiệu quá muộn; vợ nấu cháo rồi nhớ ra đặt xuống khóc.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `bát sứ, đũa chạm nhẹ, giấy cũ sột soạt, tiếng than/củi lách tách khẽ` · giữ nhịp lặng room tone nhẹ, cấm hiệu ứng/nhạc vui

**`T374`** (`BinhTu`) -> `voice/T374_BinhTu_sc87.wav` *(`gốc: [khẽ]`)*
```text
[measured] Cụ quyết từ bao giờ hả ông? Tự lo được, yên lòng, cụ nói mãi những câu ấy, tôi nghe mãi mà không hiểu gì cả.
```

**`T375`** (`Narrator`) -> `voice/T375_Narrator_sc87.wav` *(`gốc: [chậm]`)*
```text
Tôi đáp: từ ngày bán cậu cơ anh ạ, để tiền của con còn nguyên vẹn. Tôi cũng nghe mãi, vậy mà hiểu ra quá muộn, muộn như anh vậy thôi.
```

**`T376`** (`Narrator`) -> `voice/T376_Narrator_sc87.wav` *(`gốc: [kể chậm]`)*
```text
Vợ tôi nấu cháo, định mang sang nhà lão như mọi khi. Rồi nhớ ra, bà đặt bát cháo xuống, khóc lặng lẽ bên bếp, khóc không thành tiếng.
```

**`T377`** (`VoOngGiao`) -> `voice/T377_VoOngGiao_sc87.wav` *(`gốc: [nghẹn]`)*
```text
[sad] Câu xin lửa hôm ấy, tôi ân hận mãi ông ạ. Giá tôi đừng nói câu ấy, lão đã còn sang nhà mình, còn ngồi đây với mình rồi.
```

**`T378`** (`Narrator`) -> `voice/T378_Narrator_sc87.wav` *(`gốc: [khẽ]`)*
```text
Tôi đáp: lão không giận bà đâu, lão thương mọi người mà. Có những điều chỉ hiểu được khi đã không còn kịp nữa, hiểu ra rồi thì chỉ còn biết đứng lặng rất lâu thôi.
```

### `SC88` (`147` tiếng) — `Callback: suất cơm, phân công, yên lòng` · `T379–T382` · `[NO-HUMOR ZONE]`
- **Diễn xuất:** Mọi câu đùa ngày trước quay lại đảo nghĩa, không còn ai cười.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `bát sứ, đũa chạm nhẹ, chõng tre cọt kẹt nhẹ`

**`T379`** (`VoOngGiao`) -> `voice/T379_VoOngGiao_sc88.wav` *(`gốc: [khẽ]`)*
```text
[measured] Ông nhớ nhất điều gì ở lão Hạc hả ông? Nhớ câu nào của lão nhất, ông kể tôi nghe với nhé.
```

**`T380`** (`Narrator`) -> `voice/T380_Narrator_sc88.wav` *(`gốc: [ấm]`)*
```text
Tôi đáp: suất cơm sòng phẳng, phân công rõ ràng, những câu ngày ấy nghe là cười được ngay. Ngày ấy thì phân công là chuyện cười, còn sau này thì phân công lại thành lời hứa, tôi giữ vườn, Binh Tư giữ cổng, mỗi người một việc.
```

**`T381`** (`Narrator`) -> `voice/T381_Narrator_sc88.wav` *(`gốc: [chậm]`)*
```text
Ngày ấy yên lòng là câu nói thường thôi. Sau này yên lòng là lời lão để lại trước khi đi, để lại cho người ở lại nghe mà đau mãi không thôi.
```

**`T382`** (`Narrator`) -> `voice/T382_Narrator_sc88.wav` *(`gốc: [nghẹn]`)*
```text
[sad] Lão không gàn đâu bà ạ. Lão thương con, thương cậu Vàng, thương đến mức tự mình gánh hết, không để ai gánh thay một phần nào cả. Mọi câu nói đùa ngày trước quay lại, lần này không còn ai cười nữa rồi.
```

### `SC89` (`140` tiếng) — `Đến lượt tôi trông hộ` · `T383–T386` · `[NO-HUMOR ZONE]`
- **Diễn xuất:** Ông giáo và Binh Tư chăm vườn; người gạ vườn đi qua không gạ nữa.
- **Âm thanh / nhịp cảnh:** AMB `vườn quê ban ngày, gió lay lá cây và chim xa` · FOLEY `cổng tre/cửa gỗ kẽo kẹt, tiếng cuốc đất nhẹ/nước tưới rau`

**`T383`** (`BinhTu`) -> `voice/T383_BinhTu_sc89.wav` *(`gốc: [khẽ]`)*
```text
[measured] Vườn này giữ đến bao giờ hả ông, con cụ có về không? Giữ mãi thế này, ông có mệt không, ông nói tôi nghe với nhé.
```

**`T384`** (`Narrator`) -> `voice/T384_Narrator_sc89.wav` *(`gốc: [chậm]`)*
```text
Tôi đáp: giữ đến khi con cụ về, hoặc đến khi tôi không còn sức nữa anh ạ. Tôi và Binh Tư thay nhau chăm vườn nhà lão, cuốc đất, tưới rau, giữ luống thẳng như lão từng giữ vậy.
```

**`T385`** (`Narrator`) -> `voice/T385_Narrator_sc89.wav` *(`gốc: [kể]`)*
```text
Mỗi lần ra vườn, tôi lại nhớ câu trông hộ thôi của lão. Giờ đến lượt tôi trông hộ rồi, trông hộ lời hứa của lão, chờ con lão về mà nhận lại vườn.
```

**`T386`** (`Narrator`) -> `voice/T386_Narrator_sc89.wav` *(`gốc: [chậm]`)*
```text
Người gạ vườn đi qua cổng, nhìn vườn xanh, gật đầu chào tôi rồi đi tiếp. Hắn không gạ mua nữa đâu, vườn này không còn là món hàng nữa, nó là một lời hứa đang chờ người về.
```

### `SC90` (`140` tiếng) — `Giấy vườn, lá thư, lời hẹn` · `T387–T390` · `[NO-HUMOR ZONE]`
- **Diễn xuất:** Giấy vườn và lá thư chờ người về, cánh cổng chưa được phép đóng.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `cổng tre/cửa gỗ kẽo kẹt, giấy cũ sột soạt`

**`T387`** (`VoOngGiao`) -> `voice/T387_VoOngGiao_sc90.wav` *(`gốc: [khẽ]`)*
```text
[measured] Con lão về, ông nói gì với anh ta hả ông? Ông tính nói câu đầu tiên là câu gì, ông nghĩ chưa?
```

**`T388`** (`Narrator`) -> `voice/T388_Narrator_sc90.wav` *(`gốc: [nghẹn nhẹ]`)*
```text
[sad] Tôi đáp: tôi sẽ nói cha anh thương anh lắm, cha chỉ chờ anh về thôi. Giấy vườn ba sào tôi vẫn giữ nguyên trong hòm gỗ, không thiếu một tờ nào đâu bà ạ.
```

**`T389`** (`Narrator`) -> `voice/T389_Narrator_sc90.wav` *(`gốc: [chậm]`)*
```text
Lá thư tôi viết sẵn kể chuyện cậu Vàng, tiền còn nguyên, vườn vẫn xanh, kể hết những điều cha anh ấy đã giữ. Nếu tôi không còn nữa thì lá thư sẽ nói thay tôi, nói rõ ràng từng việc một.
```

**`T390`** (`Narrator`) -> `voice/T390_Narrator_sc90.wav` *(`gốc: [xuống]`)*
```text
Nếu anh ta về, anh ta sẽ thấy vườn xanh, giấy vườn nguyên vẹn như cha mình đã hứa. Đó là lời hẹn tôi giữ thay lão Hạc, giữ như giữ một cánh cổng chưa được phép đóng lại vậy.
```

### `SC91` (`115` tiếng) — `Trẻ con hỏi lại` · `T391–T394` · `[NO-HUMOR ZONE]`
- **Diễn xuất:** Đứa hay hỏi thuộc bài thật, sân bên kia vắng; lời tiễn biệt trong veo.
- **Lưu ý tách trích (`LH-VI-SCRIPT-51`):** T392 tách đoạn trích sau “Đứa ấy hỏi tiếp:” sang giọng Học trò 238; T393 tách đoạn trích sau “Một đứa khác hỏi khẽ:” sang giọng Học trò 238. Người dẫn GM-1230 chỉ đọc phần khung dẫn, nối lặng 0,2s giữa các segment.
- **Âm thanh / nhịp cảnh:** AMB `lớp học làng buổi sáng, tiếng gió tán đa và sân nắng ngoài cửa sổ` · FOLEY `cổng tre/cửa gỗ kẽo kẹt`

**`T391`** (`HocTro`) -> `voice/T391_HocTro_sc91.wav` *(`gốc: [lên khẽ]`)*
```text
[curious] Thầy ơi, con thuộc bài rồi đấy ạ. Mà lão Hạc đi đâu rồi hả thầy, sao con không thấy lão nữa?
```

**`T392`** (`Narrator`) -> `voice/T392_Narrator_sc91.wav` *(`gốc: [khẽ]`)*
```text
Tôi đáp: lão đi xa rồi, các em ngoan nhé, học bài giỏi nhé. Đứa ấy hỏi tiếp: cậu Vàng có đi theo lão không hả thầy?
```

**`T393`** (`Narrator`) -> `voice/T393_Narrator_sc91.wav` *(`gốc: [chậm]`)*
```text
Tôi im một lúc lâu, rồi gật đầu, gật đầu mà không nói thêm được câu nào. Một đứa khác hỏi khẽ: thầy có nhớ cậu không ạ?
```

**`T394`** (`Narrator`) -> `voice/T394_Narrator_sc91.wav` *(`gốc: [khẽ]`)*
```text
Tôi đáp: nhớ chứ, cả lớp mình nhớ cậu mà, nhớ lắm chứ. Câu hỏi trong veo ấy là lời tiễn biệt đẹp nhất dành cho cậu, đẹp hơn mọi lời người lớn chúng tôi nói với nhau.
```

### `SC92` (`140` tiếng) — `Một người như thế ấy, hãy gõ cửa` · `T395–T398` · `[NO-HUMOR ZONE]`
- **Diễn xuất:** Đỉnh tự trách và lời hứa gõ cửa; không giảng đạo lý dài, để hành động nói.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `cổng tre/cửa gỗ kẽo kẹt`

**`T395`** (`Narrator`) -> `voice/T395_Narrator_sc92.wav` *(`gốc: [nghẹn]`)*
```text
[sad] Tôi bật nói với vợ: một người như thế ấy... một người như thế ấy! Cả đời giữ vườn, giữ tiền cho con, thương cậu như con, vậy mà chúng tôi gọi lão là gàn, gọi một cách nhẹ nhàng đến vô tâm.
```

**`T396`** (`Narrator`) -> `voice/T396_Narrator_sc92.wav` *(`gốc: [chậm]`)*
```text
Tôi đã cười lão, đã đi qua cửa đóng mà không gõ. Đã thương lão rồi, nhưng thương chưa đủ sớm, thương muộn thì thương mấy cũng thành ân hận thôi bà ạ.
```

**`T397`** (`VoOngGiao`) -> `voice/T397_VoOngGiao_sc92.wav` *(`gốc: [khẽ]`)*
```text
[measured] Mai ông còn đi qua cửa đóng nữa không? Ông hứa với tôi đi, hứa rõ ràng một câu nhé ông.
```

**`T398`** (`Narrator`) -> `voice/T398_Narrator_sc92.wav` *(`gốc: [chậm]`)*
```text
Tôi đáp: không đâu, tôi sẽ gõ cửa, ở lại hỏi cho rõ ràng mới thôi. Một người như thế ấy, nếu còn ở quanh ta, xin hãy gõ cửa sớm hơn nhé, đừng chờ đến khi cổng đóng mới hiểu lòng người.
```

### `SC93` (`140` tiếng) — `Sân vắng, hai suất vắng người` · `T399–T402` · `[NO-HUMOR ZONE]`
- **Diễn xuất:** Sân nắng chiều, hai suất vắng người; ông giáo không gọi cậu là chó nữa.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `bát sứ, đũa chạm nhẹ` · giữ nhịp lặng room tone nhẹ, cấm hiệu ứng/nhạc vui

**`T399`** (`Narrator`) -> `voice/T399_Narrator_sc93.wav` *(`gốc: [nghẹn]`)*
```text
[sad] Chiều nay tôi lại đứng bên hàng rào, nhìn sang sân lão. Tôi chào trong lòng: cụ Hạc ơi, tôi nhớ cụ lắm, nhớ cả cậu Vàng nữa cụ ạ.
```

**`T400`** (`Narrator`) -> `voice/T400_Narrator_sc93.wav` *(`gốc: [kể chậm]`)*
```text
Nắng vẫn vàng, vườn vẫn xanh, nhà vẫn vắng như thế đấy. Không tiếng sủa, không tiếng lão dỗ cậu ăn cơm nữa, chỉ còn gió qua hàng rào thôi.
```

**`T401`** (`Narrator`) -> `voice/T401_Narrator_sc93.wav` *(`gốc: [ấm]`)*
```text
[warmly] Tôi nhớ hai suất cơm sòng phẳng ngày nào, nhớ câu cậu buồn trước, tôi buồn theo sau của lão. Giờ cả hai suất đều vắng người ăn rồi, vắng một cách yên tĩnh đến đau lòng.
```

**`T402`** (`Narrator`) -> `voice/T402_Narrator_sc93.wav` *(`gốc: [nghẹn nhẹ]`)*
```text
[sad] Cậu Vàng ơi, ông giáo không gọi cậu là chó nữa đâu nhé. Cậu là cậu, là người nhà của lão, là phần còn lại của một người con đi xa, ông giáo hiểu rồi, hiểu muộn nhưng hiểu thật rồi cậu ạ.
```

### `SC94` (`158` tiếng) — `Câu hỏi cho khán giả, credits` · `T403–T406` · `[NO-HUMOR ZONE]`
- **Diễn xuất:** Hỏi khán giả, mời bình luận/theo dõi kênh Truyện Thế Giới; credits tĩnh hai cột khai AI và dàn giọng.
- **Âm thanh / nhịp cảnh:** AMB `sân đất/nhà lá Bắc Bộ yên tĩnh ban ngày, gió nhẹ qua hàng rào tre` · FOLEY `bước chân trên nền đất và gió qua rào`

**`T403`** (`Narrator`) -> `voice/T403_Narrator_sc94.wav` *(`gốc: [chậm]`)*
```text
Bạn từng cười một người, rồi mới biết họ đang gánh một nỗi đau không nói thành lời chưa? Theo bạn, lão bán cậu Vàng là đúng hay sai, và nếu là ông giáo, bạn có nhận ra để ngăn lão lại không?
```

**`T404`** (`Narrator`) -> `voice/T404_Narrator_sc94.wav` *(`gốc: [chậm]`)*
```text
Bạn sẽ gõ cánh cửa đóng ấy, hay đi qua như tôi đã đi qua? Hãy để lại suy nghĩ của bạn ở phần bình luận nhé, tôi đọc hết, đọc chậm rãi từng dòng một.
```

**`T405`** (`Narrator`) -> `voice/T405_Narrator_sc94.wav` *(`gốc: [ấm]`)*
```text
[warmly] Và theo dõi Truyện Thế Giới nhé, để nghe tiếp những câu chuyện như thế này. Còn bạn, có ai quanh mình đang lặng lẽ giữ một lời hứa như lão không, hãy kể tôi nghe trước khi mọi cánh cổng khép lại nhé.
```

**`T406`** (`Narrator`) -> `voice/T406_Narrator_sc94.wav` *(`gốc: [rất nhẹ]`)*
```text
[measured] Cảm ơn bạn đã ở lại đến cuối câu chuyện. Hẹn gặp bạn ở câu chuyện tiếp theo, hẹn gặp ở một cánh cổng khác, nơi chúng ta sẽ gõ cửa sớm hơn một chút.
```

---

## 5. Voice Quality Gate & Nhật ký Nghe Thực tế (`Scratch A/B` → Full Batch)

| Kiểm mục | Phương pháp | Kết quả / Trạng thái | Ghi chú thực tế |
| :--- | :--- | :--- | :--- |
| Đồng bộ `05` ↔ `05b` & Diễn xuất | `check_voice_acting.py --profile amn16 --audition-ids ...` | `PASS` *(đã kiểm máy)* | `402` `T-ID`, tỷ lệ gắn tag: `162/402` (`40.3%`), `0` `BANNED_TAGS` |
| Sàng đọc nhầm tag & từ mượn | Scribe STT (`scribe_v2`) trên mẫu `Scratch A/B` | Chưa chạy | Chờ chủ dự án duyệt chọn giọng & chi phí |
| Nghe thử `Scratch A/B` (`--audition-ids`) | `T001,T002,T003,T006,T007,T008,T016,T030,T031,T042,T083,T097,T163,T201,T226,T293,T311,T338,T362` *(phủ đủ `9/9` vai, `5/5` họ tag & vùng chuyển giọng `SC49/51/78/84`)* | Chờ chủ dự án duyệt | Chưa sinh audio |
| `8` tiêu chí Voice Quality Gate (`rules/03`) | Đánh giá trên audio thật | Chờ audio thật | Cấm dùng kết quả máy thay tai nghe |
| Tổng thời lượng & `durations.json` | Đo `.wav` thật sau full batch | Chưa đo | Hiện dùng ước lượng `~64,0 phút` (`3,35` từ/s) |

### 5a. Danh sách Re-render / Kiểm lại
- **Trạng thái hiện tại:** Bản `05b` mới khởi tạo đồng bộ `1:1` từ `05_SCRIPT.md` (`LH-VI-SCRIPT-51`). Chưa có take `eleven_v4` nào được sinh → toàn bộ `402` câu ở trạng thái chờ chủ dự án duyệt chọn giọng & chi phí.
