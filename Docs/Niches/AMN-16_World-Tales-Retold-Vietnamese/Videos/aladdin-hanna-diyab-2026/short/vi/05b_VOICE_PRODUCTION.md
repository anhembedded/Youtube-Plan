# 05b — Hồ sơ Sản xuất Giọng đọc (Voice Production Dossier — Bản ngắn 9:16)

- **Video:** Aladdin không có trong bản gốc, và người kể bị lãng quên (`aladdin-hanna-diyab-2026`)
- **Định dạng:** Bản ngắn 9:16 (`Profile A: Short 9:16`)
- **Ngôn ngữ:** Tiếng Việt
- **Ngách:** AMN-16_World-Tales-Retold-Vietnamese
- **Ngày lập:** 2026-12-16
- **Trạng thái:** 🟡 Draft (chuyển từ [S1](../../S1_aladdin-hanna-diyab.md) & [Voice-Lines.md](../../Voice-Lines.md) sang chuẩn Tầng 5 để owner review)
- **Phiên bản kịch bản đối chiếu:** [05_SCRIPT.md](05_SCRIPT.md) (`v1.0 Draft`, đồng bộ `1:1` với `22` câu `T01..T22`)

---

## 1. Phương án & Cấu hình Giọng đọc (Voice Settings & Delivery)

### Phương án Giọng đọc:
- [x] Giọng đọc AI (bản dựng hiện có `VP-036_vi` dùng giọng **`giongHaiNgoai`** mã `9a265c41` trong VoiceStudio chạy cục bộ trên máy owner theo [D-225](../../../../../../Decisions/D-225_amn16-aladdin-video-voice-owner-clone-local.md); phương án thay thế là `ElevenLabs v4` giọng `Trung` theo [D-224](../../../../../../Decisions/D-224_amn16-aladdin-video-voice-trung-no-music-be-vietnam-pro.md)).
- [ ] Giọng đọc người thật / Owner tự thu trực tiếp (không qua nhân bản AI).

### Thông số Kỹ thuật (Theo `D-224` & `D-225`):
| Thông số | Giá trị cấu hình | Tác dụng cảm xúc & Phong cách |
| :--- | :--- | :--- |
| **Định danh giọng (Voice Name / ID)** | Hiện hành (`D-225`): `giongHaiNgoai` (`9a265c41`, VoiceStudio local) · Dự phòng (`D-224`): `Trung – Soft, Smooth and Narrative` | Giọng người lớn, trầm, chậm vừa; không dùng chất giọng kể chuyện thiếu nhi (`PB-1`, `R-48`). *(Lưu ý: `D-225` chưa lưu mẫu gốc & giấy phép bằng văn bản.)* |
| **Engine / Model & Ngôn ngữ** | VoiceStudio local (`D-225`) / hoặc `Eleven v4` nếu chuyển sang `Trung` (`D-224`, dùng chữ sạch `0` tag theo `D-212`, không dùng `<break>` SSML) | Ổn định theo từng câu (`22` tệp riêng `VA-06_L1.wav`..`VA-27_L22.wav`). |
| **Tốc độ đọc (Speed / WPM)** | Đo thật trên `giongHaiNgoai`: `~260,7` tiếng/phút thô (`73,65 s` / `320` tiếng) | Hơi nhanh so với dự toán `144` tiếng/phút (`125–145 s`); kiểm lại sau khi owner review. |
| **Stability / Similarity / Style** | Không ghi thông số VoiceStudio trong `D-225`; nếu chuyển ElevenLabs `Trung` cần đo & khóa thông số | Giữ đồng nhất màu giọng giữa 22 tệp rời (`D-212`). |
| **Sắc thái biểu cảm** | Kể chuyện lịch sử điềm tĩnh, rành mạch, giữ độ tò mò ở câu hỏi và khách quan ở giả thuyết | Tránh phô trương hoặc nhấn nhá kiểu truyện cổ tích thiếu nhi. |
| **Xử lý âm thanh thô** | Chuẩn `vidkit`: đã chuẩn hóa `VP-036_vi` về `-13,9 LUFS` ([Versions.md](../../Versions.md)) | Sạch tiếng; bản đầu không nhạc nền ([D-224](../../../../../../Decisions/D-224_amn16-aladdin-video-voice-trung-no-music-be-vietnam-pro.md)). |

### 1b. Bản Mô tả Đạo diễn Giọng & Bối cảnh Âm thanh (`AI Voice & Audio Direction Brief`)
> Đọc như một người kể chuyện lịch sử trưởng thành đang chia sẻ một phát hiện bất ngờ về nguồn gốc văn học cho người lớn nghe. Giữ nhịp điềm tĩnh, nhấn nhẹ ở câu mở nghịch lý (`T01`) và tách rạch ròi giữa dữ kiện đã ghi (`T05–T10`, `T13–T14`) với phần giả thuyết chưa chứng minh (`T16–T18`). Tuyệt đối tránh giọng nũng nịu, lên xuống quá đà kiểu kể chuyện cho trẻ em; không nhạc nền ở bản thử đầu (`D-224`).

---

## 2. Từ điển Phiên âm & Xử lý Phát âm (Pronunciation Glossary)

*(Trong văn bản TTS giữ nguyên tên riêng Latin theo `Voice-Lines.md`, còn số liệu lịch sử đã viết thành chữ tiếng Việt. Cần nghe kiểm trên tệp thật `VA-06..VA-27` vì chưa có bản ghi kiểm phát âm chính thức.)*

| Từ ngữ gốc | Dạng đọc TTS | Hướng dẫn đọc & `/IPA/` cho người | Lưu ý kiểm nghe (`§1` / `§3b` / Tầng 8) |
| :--- | :--- | :--- | :--- |
| Aladdin | `Aladdin` | `a-la-đin` (`/əˈlædɪn/` hoặc quen miệng tiếng Việt) | Kiểm `T01`, `T08`, `T16` không nuốt âm cuối. |
| *Nghìn lẻ một đêm* | `Nghìn lẻ một đêm` | Đọc tự nhiên, ngắt nhẹ sau cụm | `T01`. |
| Antoine Galland | `Antoine Galland` | `ăng-toan ga-lăng` (`/ɑ̃.twan ɡa.lɑ̃/`) | Kiểm `T03`, `T08`, `T09`, `T13`: giọng Việt dễ đọc thành `"ga-lan"`; nghe lại take `VA-08`, `VA-13`, `VA-14`, `VA-18`. |
| Hanna Diyab | `Hanna Diyab` | `han-na đi-áp` (`/ˈhænə diˈjɑːb/`) | Kiểm `T06`, `T08`, `T10`, `T11`, `T14`, `T15`, `T16`, `T19`: nhất quán giữa các tệp. |
| Aleppo | `Aleppo` | `a-lép-pô` (`/əˈlɛpoʊ/`) | Kiểm `T05`, `T15`, `T17`, `T19`. |
| Paul Lucas | `Paul Lucas` | `pôn lu-ca` (`/pɔl ly.ka/`) | Kiểm `T07`: tránh đọc kiểu tiếng Anh `"pôl lu-cớt"` lệch bối cảnh Pháp nếu không thống nhất. |
| Ali Baba | `Ali Baba` | `a-li ba-ba` | Kiểm `T08`. |
| Versailles | `Versailles` | `véc-xây` (`/vɛʁ.saj/`) | Kiểm `T17` (`VA-22`): rất dễ bị đọc sai thành `"vơ-sai-lờ"`. |
| Paulo Lemos Horta | `Paulo Lemos Horta` | `pao-lô lê-mốt ho-ta` | Kiểm `T18` (`VA-23`): rà trôi chảy cụm 3 từ. |
| 25/3/1709 / đầu 1710s | `hai mươi lăm tháng Ba năm một nghìn bảy trăm lẻ chín` / `đầu những năm một nghìn bảy trăm mười` | Đọc trọn số tiếng Việt đã triển khai | `T05`, `T09`. |

---

## 3. Quy ước Điểm dừng, Nhịp thở & Chia lớp Timeline (`D-212`)

- **Chuẩn gửi model & Tag Allowlist:** Sử dụng `100%` chữ sạch `0` thẻ `[...]` trong cả `§3b` và `§4` (`--allow=""`). Không dùng `<break>` SSML hay `[nghỉ ngắn]` / `[nghỉ vừa]` bên trong văn bản TTS (khắc phục so với `S1 §2`).
- **Khoảng lặng tách ngoài tệp thu (`VP-036_vi/timeline.json`):** Tổng khoảng nghỉ đang ghép trên timeline là `14,45 s` (cộng `73,65 s` WAV = `88,10 s` tổng thời lượng video):
  - `T01`: bắt đầu tại `0.20 s` (`start: 0.2`).
  - `T02`: sau `T01` cộng `0.60 s` *(S1: nghỉ ngắn)*.
  - `T03`: sau `T02` cộng `0.85 s` *(đầu cảnh SC-2)*.
  - `T04`: sau `T03` cộng `0.35 s` *(câu liền)*.
  - `T05`: sau `T04` cộng `0.85 s` *(đầu cảnh SC-3)*.
  - `T06`: sau `T05` cộng `0.60 s` *(nghỉ ngắn)*.
  - `T07`: sau `T06` cộng `0.35 s` *(câu liền)*.
  - `T08`: sau `T07` cộng `0.85 s` *(đầu cảnh SC-4)*.
  - `T09`: sau `T08` cộng `0.60 s` *(nghỉ ngắn)*.
  - `T10`: sau `T09` cộng `0.35 s` *(câu liền)*.
  - `T11`: sau `T10` cộng `0.85 s` *(đầu cảnh SC-5)*.
  - `T12`: sau `T11` cộng `1.00 s` *(nghỉ vừa sau câu hỏi)*.
  - `T13`, `T14`, `T15`: mỗi câu cách câu trước `0.35 s`.
  - `T16`: sau `T15` cộng `0.85 s` *(đầu cảnh SC-6)*.
  - `T17`: sau `T16` cộng `0.60 s` *(nghỉ ngắn)*.
  - `T18`: sau `T17` cộng `1.00 s` *(nghỉ vừa trước chốt giả thuyết)*.
  - `T19`: sau `T18` cộng `0.85 s` *(đầu cảnh SC-7)*.
  - `T20`: sau `T19` cộng `0.35 s` *(câu liền)*.
  - `T21`: sau `T20` cộng `0.85 s` *(đầu cảnh SC-8)*.
  - `T22`: sau `T21` cộng `0.85 s` *(đầu cảnh SC-9)*; giữ thêm khoảng `~0,79 s` cuối hình trên tổng `88,10 s`.

---

## 3b. Danh mục Một tệp mỗi câu (`D-212` — Chữ sạch `0` tag, `T01..T22`)

| Mã (`L-ID`) | Beat | Người nói | Lời | Tệp | Chỉ dẫn sắc thái (Delivery Cue) |
| :---: | :---: | :---: | :--- | :--- | :--- |
| `T01` (`L1`) | `B01` | Narrator | Aladdin không có trong Nghìn lẻ một đêm. | `voice/VA-06_L1.wav` | Mở khẳng định dứt khoát, nhấn nhẹ "không có" |
| `T02` (`L2`) | `B01` | Narrator | Chưa ai tìm thấy một bản thảo nào của truyện này có trước bản in của người dịch người Pháp. | `voice/VA-07_L2.wav` | Rành mạch, nối giải thích cho câu mở |
| `T03` (`L3`) | `B02` | Narrator | Người đưa nó vào sách là Antoine Galland, học giả người Pháp. | `voice/VA-08_L3.wav` | Điểm tĩnh, giới thiệu nhân vật lịch sử |
| `T04` (`L4`) | `B02` | Narrator | Ông dịch bộ truyện từ một bản thảo Ả Rập còn dở dang, và đến một lúc, ông hết truyện để dịch. | `voice/VA-09_L4.wav` | Kể mạch tự nhiên, nhấn nhẹ nút thắt "hết truyện" |
| `T05` (`L5`) | `B03` | Narrator | Ngày hai mươi lăm tháng Ba năm một nghìn bảy trăm lẻ chín, ở Paris, ông gặp một thanh niên khoảng hai mươi tuổi từ Aleppo. | `voice/VA-10_L5.wav` | Rõ mốc ngày, không đọc dồn |
| `T06` (`L6`) | `B03` | Narrator | Tên anh là Hanna Diyab. | `voice/VA-11_L6.wav` | Chậm rãi, làm rõ tên riêng |
| `T07` (`L7`) | `B03` | Narrator | Anh đi cùng nhà du hành người Pháp Paul Lucas, làm bạn đồng hành và thông dịch. | `voice/VA-12_L7.wav` | Đều, cung cấp vai trò bối cảnh |
| `T08` (`L8`) | `B04` | Narrator | Qua những buổi gặp riêng, Diyab kể cho Galland nhiều truyện, trong đó có Aladdin và Ali Baba. | `voice/VA-13_L8.wav` | Nhịp kể liên tục, nhấn hai tên truyện quen |
| `T09` (`L9`) | `B04` | Narrator | Galland in chúng vào đầu những năm một nghìn bảy trăm mười. | `voice/VA-14_L9.wav` | Rõ mốc thời gian |
| `T10` (`L10`) | `B04` | Narrator | Tên Diyab không có trong sách. | `voice/VA-15_L10.wav` | Ngắn gọn, tạo độ chênh lặng lẽ |
| `T11` (`L11`) | `B05` | Narrator | Diyab lấy câu chuyện từ đâu? | `voice/VA-16_L11.wav` | Câu hỏi tò mò, mở khoảng lặng sau câu |
| `T12` (`L12`) | `B05` | Narrator | Các học giả chưa biết. | `voice/VA-17_L12.wav` | Thẳng thắn, dứt khoát |
| `T13` (`L13`) | `B05` | Narrator | Theo nhật ký của Galland, ông nghe Diyab kể. | `voice/VA-18_L13.wav` | Khách quan, tách vế nguồn 1 |
| `T14` (`L14`) | `B05` | Narrator | Một nguồn khác ghi rằng Diyab đưa cho ông một bản thảo. | `voice/VA-19_L14.wav` | Khách quan, tách vế nguồn 2 |
| `T15` (`L15`) | `B05` | Narrator | Có thể Diyab ghép truyện từ những người kể ở Aleppo và dọc đường đi Paris, và cũng có thể ông tìm được một bản thảo nay đã mất. | `voice/VA-20_L15.wav` | Suy ngẫm có chừng mực |
| `T16` (`L16`) | `B06` | Narrator | Một giả thuyết gần đây cho rằng Aladdin mang trải nghiệm của chính Diyab. | `voice/VA-21_L16.wav` | Mở giả thuyết, giữ khoảng cách học thuật |
| `T17` (`L17`) | `B06` | Narrator | Một chàng trai nghèo ở Aleppo, bị đuổi khỏi nghề buôn vải, rồi đứng trước sự xa hoa của Versailles. | `voice/VA-22_L17.wav` | Gợi tương phản hình ảnh hai thế giới |
| `T18` (`L18`) | `B06` | Narrator | Đó là giả thuyết của học giả Paulo Lemos Horta, chưa phải điều đã được chứng minh. | `voice/VA-23_L18.wav` | Chốt giới hạn chứng cứ rõ ràng |
| `T19` (`L19`) | `B07` | Narrator | Diyab sau đó trở về Aleppo. | `voice/VA-24_L19.wav` | Hạ nhịp nhẹ, kết thúc quãng Paris |
| `T20` (`L20`) | `B07` | Narrator | Một cuộc điều tra dân số cho thấy ông có một trong những ngôi nhà lớn của thành phố. | `voice/VA-25_L20.wav` | Bình thản, khép lại tiểu sử |
| `T21` (`L21`) | `B08` | Narrator | Lần sau nghe một câu chuyện quen, thử hỏi ai là người kể đầu tiên, và vì sao tên họ không còn. | `voice/VA-26_L21.wav` | Gửi thông điệp suy ngẫm trực tiếp tới người nghe |
| `T22` (`L22`) | `B09` | Narrator | Có câu chuyện nào bạn thuộc nằm lòng, mà không biết ai kể đầu tiên? | `voice/VA-27_L22.wav` | Câu hỏi mở kết thúc, không thúc giục tương tác |

---

## 4. Khối TTS Từng Câu theo Beat (`D-212` · `T01..T22` · `0` tag)

### `B01` / `SC-1` (`S1: 0:00–0:12` · `28` tiếng · `6,32 s` WAV thô)
- **Chỉ dẫn giọng AI / Diễn xuất:** Vào thẳng phát hiện nghịch lý, không dạo đầu; giữ tông điềm tĩnh nhưng sắc nét ở câu đầu.
- **Âm thanh nền đi kèm:** Không nhạc (`D-224`); `0,20 s` im lặng trước `T01`, `0,60 s` trước `T02`.

**`T01`** -> `voice/VA-06_L1.wav` *(`1,89 s` đo thật · Nhấn khẳng định mở đầu)*
```text
Aladdin không có trong Nghìn lẻ một đêm.
```

**`T02`** -> `voice/VA-07_L2.wav` *(`4,43 s` đo thật · Giải thích rành mạch)*
```text
Chưa ai tìm thấy một bản thảo nào của truyện này có trước bản in của người dịch người Pháp.
```

### `B02` / `SC-2` (`S1: 0:12–0:26` · `34` tiếng · `7,40 s` WAV thô)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giới thiệu Galland tự nhiên, làm rõ nút thắt "hết truyện để dịch".
- **Âm thanh nền đi kèm:** Không nhạc; `0,85 s` trước `T03`, `0,35 s` trước `T04`.

**`T03`** -> `voice/VA-08_L3.wav` *(`3,01 s` đo thật · Giới thiệu nhân vật)*
```text
Người đưa nó vào sách là Antoine Galland, học giả người Pháp.
```

**`T04`** -> `voice/VA-09_L4.wav` *(`4,40 s` đo thật · Kể nối tiếp)*
```text
Ông dịch bộ truyện từ một bản thảo Ả Rập còn dở dang, và đến một lúc, ông hết truyện để dịch.
```

### `B03` / `SC-3` (`S1: 0:26–0:46` · `48` tiếng · `11,22 s` WAV thô)
- **Chỉ dẫn giọng AI / Diễn xuất:** Tách rõ ngày tháng và hai tên riêng `Hanna Diyab`, `Paul Lucas`.
- **Âm thanh nền đi kèm:** Không nhạc; `0,85 s` trước `T05`, `0,60 s` trước `T06`, `0,35 s` trước `T07`.

**`T05`** -> `voice/VA-10_L5.wav` *(`6,03 s` đo thật · Rõ mốc thời gian & địa điểm)*
```text
Ngày hai mươi lăm tháng Ba năm một nghìn bảy trăm lẻ chín, ở Paris, ông gặp một thanh niên khoảng hai mươi tuổi từ Aleppo.
```

**`T06`** -> `voice/VA-11_L6.wav` *(`1,48 s` đo thật · Chậm rãi, gọi tên)*
```text
Tên anh là Hanna Diyab.
```

**`T07`** -> `voice/VA-12_L7.wav` *(`3,71 s` đo thật · Bổ sung vai trò)*
```text
Anh đi cùng nhà du hành người Pháp Paul Lucas, làm bạn đồng hành và thông dịch.
```

### `B04` / `SC-4` (`S1: 0:46–1:01` · `36` tiếng · `9,14 s` WAV thô)
- **Chỉ dẫn giọng AI / Diễn xuất:** Chuyển nhẹ từ chuyện kể riêng sang bản in không có tên tác giả kể.
- **Âm thanh nền đi kèm:** Không nhạc; `0,85 s` trước `T08`, `0,60 s` trước `T09`, `0,35 s` trước `T10`.

**`T08`** -> `voice/VA-13_L8.wav` *(`4,60 s` đo thật · Nhịp kể đều)*
```text
Qua những buổi gặp riêng, Diyab kể cho Galland nhiều truyện, trong đó có Aladdin và Ali Baba.
```

**`T09`** -> `voice/VA-14_L9.wav` *(`2,86 s` đo thật · Rõ thập niên)*
```text
Galland in chúng vào đầu những năm một nghìn bảy trăm mười.
```

**`T10`** -> `voice/VA-15_L10.wav` *(`1,67 s` đo thật · Ngắn, lắng nhẹ)*
```text
Tên Diyab không có trong sách.
```

### `B05` / `SC-5` (`S1: 1:01–1:30` · `61` tiếng · `13,88 s` WAV thô)
- **Chỉ dẫn giọng AI / Diễn xuất:** Đặt câu hỏi rõ ràng, chừa `1,0 s` nghỉ trước khi trả lời; tách hai nguồn đối lập trung thực.
- **Âm thanh nền đi kèm:** Không nhạc; `0,85 s` trước `T11`, `1,00 s` trước `T12`, `0,35 s` trước `T13`, `T14`, `T15`.

**`T11`** -> `voice/VA-16_L11.wav` *(`1,54 s` đo thật · Câu hỏi mở)*
```text
Diyab lấy câu chuyện từ đâu?
```

**`T12`** -> `voice/VA-17_L12.wav` *(`1,55 s` đo thật · Thẳng thắn)*
```text
Các học giả chưa biết.
```

**`T13`** -> `voice/VA-18_L13.wav` *(`2,06 s` đo thật · Dẫn nguồn 1)*
```text
Theo nhật ký của Galland, ông nghe Diyab kể.
```

**`T14`** -> `voice/VA-19_L14.wav` *(`2,60 s` đo thật · Dẫn nguồn 2)*
```text
Một nguồn khác ghi rằng Diyab đưa cho ông một bản thảo.
```

**`T15`** -> `voice/VA-20_L15.wav` *(`6,12 s` đo thật · Suy luận mở)*
```text
Có thể Diyab ghép truyện từ những người kể ở Aleppo và dọc đường đi Paris, và cũng có thể ông tìm được một bản thảo nay đã mất.
```

### `B06` / `SC-6` (`S1: 1:30–1:55` · `51` tiếng · `12,38 s` WAV thô)
- **Chỉ dẫn giọng AI / Diễn xuất:** Giữ ngữ điệu suy xét ở giả thuyết; đọc chuẩn `Versailles` và `Paulo Lemos Horta`.
- **Âm thanh nền đi kèm:** Không nhạc; `0,85 s` trước `T16`, `0,60 s` trước `T17`, `1,00 s` trước `T18`.

**`T16`** -> `voice/VA-21_L16.wav` *(`3,60 s` đo thật · Mở giả thuyết)*
```text
Một giả thuyết gần đây cho rằng Aladdin mang trải nghiệm của chính Diyab.
```

**`T17`** -> `voice/VA-22_L17.wav` *(`4,84 s` đo thật · Gợi tương phản)*
```text
Một chàng trai nghèo ở Aleppo, bị đuổi khỏi nghề buôn vải, rồi đứng trước sự xa hoa của Versailles.
```

**`T18`** -> `voice/VA-23_L18.wav` *(`3,94 s` đo thật · Giới hạn chứng cứ)*
```text
Đó là giả thuyết của học giả Paulo Lemos Horta, chưa phải điều đã được chứng minh.
```

### `B07` / `SC-7` (`S1: 1:55–2:05` · `25` tiếng · `5,76 s` WAV thô)
- **Chỉ dẫn giọng AI / Diễn xuất:** Chuyển nhẹ sang kết cục đời thực tại Aleppo.
- **Âm thanh nền đi kèm:** Không nhạc; `0,85 s` trước `T19`, `0,35 s` trước `T20`.

**`T19`** -> `voice/VA-24_L19.wav` *(`1,69 s` đo thật · Hạ nhịp)*
```text
Diyab sau đó trở về Aleppo.
```

**`T20`** -> `voice/VA-25_L20.wav` *(`4,06 s` đo thật · Bình thản)*
```text
Một cuộc điều tra dân số cho thấy ông có một trong những ngôi nhà lớn của thành phố.
```

### `B08` / `SC-8` (`S1: 2:05–2:14` · `22` tiếng · `4,42 s` WAV thô)
- **Chỉ dẫn giọng AI / Diễn xuất:** Chậm vừa, hướng trực tiếp về trải nghiệm nghe truyện của người xem.
- **Âm thanh nền đi kèm:** Không nhạc; `0,85 s` trước `T21`.

**`T21`** -> `voice/VA-26_L21.wav` *(`4,42 s` đo thật · Ý mang theo)*
```text
Lần sau nghe một câu chuyện quen, thử hỏi ai là người kể đầu tiên, và vì sao tên họ không còn.
```

### `B09` / `SC-9` (`S1: 2:14–2:20` · `15` tiếng · `3,14 s` WAV thô)
- **Chỉ dẫn giọng AI / Diễn xuất:** Khép bằng câu hỏi nhẹ, gợi mở, không lên giọng kiểu kêu gọi tương tác.
- **Âm thanh nền đi kèm:** Không nhạc; `0,85 s` trước `T22`.

**`T22`** -> `voice/VA-27_L22.wav` *(`3,14 s` đo thật · Câu hỏi kết)*
```text
Có câu chuyện nào bạn thuộc nằm lòng, mà không biết ai kể đầu tiên?
```

---

## 5. Thời lượng & Trạng thái Nghe (`AA-23`)

| Hạng mục | Kết quả / trạng thái | Minh chứng |
| :--- | :--- | :--- |
| Thời lượng tính | `125–145 s` (ước tính ban đầu ở `S1`, tốc độ `2,4` tiếng/giây + nghỉ) | [S1_aladdin-hanna-diyab.md](../../S1_aladdin-hanna-diyab.md) (`320` tiếng) |
| Giọng thử | Đã dùng bản thử trên máy owner ngày `2026-12-15` (`88,1 s` tổng dựng `VP-035_vi` ban đầu) | [EPIC-049C Resume](../../../../../../../Tasks/epics/EPIC-049_derisk-world-tales-vietnamese/incomplete/EPIC-049C_produce-and-measure.md#resume) |
| Giọng đúng cấu hình | `73,65 s` thoại thô (`22` tệp `.wav` `giongHaiNgoai`, [D-225](../../../../../../Decisions/D-225_amn16-aladdin-video-voice-owner-clone-local.md)); tổng dựng `VP-036_vi` là `88,10 s` (`-13,9 LUFS`) | Đo trực tiếp từ `voice/VA-06..27.wav` & [Versions.md](../../Versions.md) |
| Nghe kiểm tra | Owner xác nhận giọng `giongHaiNgoai` dùng được ([D-225](../../../../../../Decisions/D-225_amn16-aladdin-video-voice-owner-clone-local.md)); bản B `VP-036_vi` chọn để đăng nhưng chưa ghi lại biên bản nghe trên điện thoại và chưa kiểm riêng từng tên riêng (`§2`) | [Versions.md](../../Versions.md), [EPIC-049C](../../../../../../../Tasks/epics/EPIC-049_derisk-world-tales-vietnamese/incomplete/EPIC-049C_produce-and-measure.md) |

**Bàn giao phụ thuộc được phép:**
- Nếu owner quyết định giữ lời hiện tại: chỉ cần kiểm điện thoại bản `VP-036_vi` (và quyết định có tạo lại `IL-7`, `IL-8` khổ dọc không), xác nhận điều khoản công cụ ảnh, chọn kênh đăng.
- Nếu owner muốn sửa kịch bản từ bước Tầng 5 này (ví dụ kéo thời lượng lên `120–150 s` theo `PB-11` hoặc điều chỉnh giọng kể): sửa `05_SCRIPT.md` trước, đồng bộ sang `05b_VOICE_PRODUCTION.md`, rồi gen lại các câu thay đổi (`D-212`).
