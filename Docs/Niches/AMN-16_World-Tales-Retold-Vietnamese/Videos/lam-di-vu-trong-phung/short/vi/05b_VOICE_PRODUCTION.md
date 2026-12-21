# 05b — Hồ sơ Sản xuất Giọng đọc · Làm Đĩ · Short

- **Ngày lập:** 2026-12-22
- **Trạng thái:** 🟡 Draft, chưa sinh âm thanh
- **Kịch bản đối chiếu:** [05_SCRIPT.md](05_SCRIPT.md), đồng bộ 1:1 mọi `T-ID`

## 1. Cách gen trên ElevenLabs

1. Model `eleven_v4`, ngôn ngữ tiếng Việt, `stability` 0.42, `similarity_boost` 0.78. Không đặt style, speed; không chèn SSML.
2. Mỗi khối chữ dưới đây là **một lần gen, một tệp**. Dán nguyên khối, kể cả thẻ trong ngoặc vuông; thẻ là chỉ dẫn diễn, máy không đọc thành lời.
3. Lưu đúng tên ghi ở mỗi khối, vào thư mục `short/vi/voice/`.
4. Gen thử trước 4 câu `T01`, `T06`, `T07`, `T17` để chọn giọng, rồi mới gen đủ 22 câu. Mỗi vai giữ một giọng.
5. Nghe lại: câu nào đọc thẻ thành chữ, sai thanh điệu hoặc phẳng thì gen lại đúng câu đó.

## 2. Giọng và phát âm

| Vai | Chất giọng cần chọn | Số câu |
| :--- | :--- | :--- |
| NGƯỜI DẪN | nam trầm, kể chuyện ấm, deadpan. Ứng viên: Trọng Nhân (`suTVCcP9E3x5q1uX2iMu`), giọng đã khóa cho Ali Baba | 11 |
| HUYỀN | nữ trẻ, chuyển được từ trong sang khàn mệt | 5 |
| QUÝ | nam trẻ, ngập ngừng (1 câu) | 1 |
| MẸ HUYỀN | nữ trung niên, lễ giáo | 1 |
| CHA HUYỀN | nam trung niên, gia trưởng | 2 |
| KIM | nam trẻ, tự mãn, lạnh | 2 |

Voice ID các vai chưa chốt: chọn xong ghi vào bảng trên. Phát âm: `Tân` là tên người, không đọc lẫn với “tân thời”; `Huyền`, `Quý`, `Kim` đúng thanh điệu.

## 3. Ngắt nghỉ
Khoảng nghỉ đặt ở `timeline.json`, không nhúng vào tệp giọng: 0,3 s giữa câu, 0,6 s cuối nhịp.

## 4. Kịch bản giọng theo nhịp

### `B01` — Cánh cửa đèn đỏ
- **Chỉ dẫn giọng AI / Diễn xuất:** Vào ngay, hạ giọng ở “đứng chết lặng”; chữ “Huyền” hẫng.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** phố đêm xa; lặng 0,4 s trước “Huyền?”.

**`T01`** (`NGƯỜI DẪN`) -> `voice/T01_narrator_b01.wav`
```text
Đêm ấy, thằng bạn tôi đứng chết lặng trước một cánh cửa đèn đỏ.
```

**`T02`** (`QUÝ`) -> `voice/T02_quy_b01.wav`
```text
[surprised] Huyền?
```

**`T03`** (`NGƯỜI DẪN`) -> `voice/T03_narrator_b01.wav`
```text
[dryly] Nàng Thơ của cả trường, con gái ông phán, giờ đứng ở phía bên kia cánh cửa.
```

### `B02` — Nàng Thơ
- **Chỉ dẫn giọng AI / Diễn xuất:** Ấm, chậm lại nửa nhịp.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** tiếng trống trường xa.

**`T04`** (`NGƯỜI DẪN`) -> `voice/T04_narrator_b02.wav`
```text
Hồi ấy cô mặc áo dài trắng, còn thằng Quý thì chép thơ đầy vở.
```

### `B03` — Câu hỏi bị gạt
- **Chỉ dẫn giọng AI / Diễn xuất:** Huyền hỏi như hỏi bài; mẹ giật mình rồi nạt; người dẫn deadpan.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** chén đặt mạnh trước câu của mẹ.

**`T05`** (`NGƯỜI DẪN`) -> `voice/T05_narrator_b03.wav`
```text
Cho đến hôm cô hỏi mẹ đúng cái câu cả nhà tránh.
```

**`T06`** (`HUYỀN`) -> `voice/T06_huyen_b03.wav`
```text
[curious] Mẹ ơi, sao cha có hai vợ, còn mẹ chỉ có một chồng?
```

**`T07`** (`MẸ HUYỀN`) -> `voice/T07_me_b03.wav`
```text
[surprised] Con gái con đứa! Bao giờ lấy chồng khắc rõ!
```

**`T08`** (`NGƯỜI DẪN`) -> `voice/T08_narrator_b03.wav`
```text
Lấy chồng khắc rõ. Câu trả lời dùng được cho mọi câu hỏi, trừ câu hỏi đang hỏi.
```

### `B04` — Gả
- **Chỉ dẫn giọng AI / Diễn xuất:** Cha đều và chắc; Huyền nhỏ; người dẫn chua.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** nhạc hạ; lặng 0,6 s sau câu của Huyền.

**`T09`** (`NGƯỜI DẪN`) -> `voice/T09_narrator_b04.wav`
```text
Vài năm sau, câu trả lời đến thật.
```

**`T10`** (`CHA HUYỀN`) -> `voice/T10_cha_b04.wav`
```text
Cuối tháng này, con về làm dâu nhà cậu Kim.
```

**`T11`** (`HUYỀN`) -> `voice/T11_huyen_b04.wav`
```text
Nhưng con không thương anh ấy.
```

**`T12`** (`CHA HUYỀN`) -> `voice/T12_cha_b04.wav`
```text
[dryly] Lấy nhau rồi khắc thương.
```

**`T13`** (`NGƯỜI DẪN`) -> `voice/T13_narrator_b04.wav`
```text
[sarcastic] Lại khắc. Nhà này cái gì cũng để đến sau rồi khắc.
```

### `B05` — Mồi câu
- **Chỉ dẫn giọng AI / Diễn xuất:** Kim tỉnh bơ; Huyền ngơ; câu cuối thẳng, không đùa.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** tiếng ly chạm; tắt nhạc trước câu cuối.

**`T14`** (`KIM`) -> `voice/T14_kim_b05.wav`
```text
Em tiếp ông Tân cho chu đáo. Mối làm ăn này anh cần.
```

**`T15`** (`HUYỀN`) -> `voice/T15_huyen_b05.wav`
```text
[confused] Chu đáo là thế nào, anh?
```

**`T16`** (`KIM`) -> `voice/T16_kim_b05.wav`
```text
Cười nhiều vào.
```

**`T17`** (`NGƯỜI DẪN`) -> `voice/T17_narrator_b05.wav`
```text
[sober] Người đẩy cô ngồi cạnh người đàn ông ấy là chồng cô.
```

### `B06` — Xó bếp
- **Chỉ dẫn giọng AI / Diễn xuất:** Chậm, không tô vẽ.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** chổi tre, lặng.

**`T18`** (`NGƯỜI DẪN`) -> `voice/T18_narrator_b06.wav`
```text
Rồi đến ngày cái nhà ấy không còn chỗ cho cô, ngoài xó bếp.
```

### `B07` — Cuốn vở
- **Chỉ dẫn giọng AI / Diễn xuất:** Huyền khàn, dứt khoát; người dẫn hỏi thật rồi mời.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** nhạc chủ đề trở lại rất mỏng.

**`T19`** (`HUYỀN`) -> `voice/T19_huyen_b07.wav`
```text
Anh cầm lấy cuốn vở này.
```

**`T20`** (`HUYỀN`) -> `voice/T20_huyen_b07.wav`
```text
[confident] Chỉ xin kể cho đúng: tôi không sinh ra đã thế này.
```

**`T21`** (`NGƯỜI DẪN`) -> `voice/T21_narrator_b07.wav`
```text
Vậy ai đã đẩy cô xuống? Nghe hết rồi hãy phán.
```

**`T22`** (`NGƯỜI DẪN`) -> `voice/T22_narrator_b07.wav`
```text
Theo dõi kênh Thế Giới Truyện Cổ Tích để nghe cuốn vở của Huyền.
```

## 5. Kiểm sau khi gen
- Đồng bộ chữ: `check_voice_sync.py` (đã chạy khi commit).
- Nghe và đo thời lượng thật từng tệp: chưa làm.
