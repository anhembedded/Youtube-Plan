# 05b — Hồ sơ Sản xuất Giọng đọc · Làm Đĩ · Short

- **Ngày lập:** 2026-12-22
- **Trạng thái:** 🟡 Draft, chưa sinh âm thanh
- **Kịch bản đối chiếu:** [05_SCRIPT.md](05_SCRIPT.md), đồng bộ 1:1 mọi `T-ID`

## 1. Cách gen trên ElevenLabs

1. Model `eleven_v4`, ngôn ngữ tiếng Việt, `stability` 0.42, `similarity_boost` 0.78. Không đặt style, speed; không chèn SSML.
2. Mỗi khối chữ dưới đây là **một lần gen, một tệp**. Dán nguyên khối, kể cả thẻ trong ngoặc vuông; thẻ là chỉ dẫn diễn, máy không đọc thành lời.
3. Lưu đúng tên ghi ở mỗi khối, vào thư mục `short/vi/voice/`.
4. Gen thử trước `T01`, `T07`, `T09` (ba vai) để chọn giọng, rồi mới gen đủ 10 câu. Mỗi vai giữ một giọng.
5. Nghe lại: câu nào đọc thẻ thành chữ, sai thanh điệu hoặc phẳng thì gen lại đúng câu đó.

## 2. Giọng và phát âm

| Vai | Chất giọng cần chọn | Số câu |
| :--- | :--- | :--- |
| NGƯỜI DẪN | nam trầm, kể nhanh tự nhiên, deadpan. Ứng viên: Trọng Nhân (`suTVCcP9E3x5q1uX2iMu`) | 8 |
| HUYỀN | nữ trẻ, trong | 1 |
| MẸ HUYỀN | nữ trung niên, lễ giáo; không trùng giọng Huyền | 1 |

Voice ID các vai chưa chốt: chọn xong ghi vào bảng trên. Phát âm: `Ai` ở `T03` là đại từ, không đọc như “AI”; `Huyền`, `Quý` đúng thanh điệu.

## 3. Ngắt nghỉ
Khoảng nghỉ đặt ở `timeline.json`, không nhúng vào tệp giọng. Người dẫn nói nhanh tự nhiên, không chèn lặng thừa (chốt v10).

## 4. Kịch bản giọng theo nhịp

### `B01` — Mở: cánh cửa
- **Chỉ dẫn giọng AI / Diễn xuất:** Gọi tên như nhận ra; hạ giọng ở “nhà thổ”; câu hỏi treo.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** nhạc nền mỏng, vào sau câu đầu.

**`T01`** (`NGƯỜI DẪN`) -> `voice/T01_narrator_b01.wav`
```text
[excited] Huyền! Nàng Thơ áo dài trắng, con nhà ông phán!
```

**`T02`** (`NGƯỜI DẪN`) -> `voice/T02_narrator_b01.wav`
```text
[surprised] Mười năm sau… cô ở sau cánh cửa nhà thổ!
```

**`T03`** (`NGƯỜI DẪN`) -> `voice/T03_narrator_b01.wav`
```text
[curious] Ai đã đẩy cô xuống dốc? Quý chỉ là người chứng!
```

### `B02` — Cuốn vở
- **Chỉ dẫn giọng AI / Diễn xuất:** Bình thản, rõ; đọc thẻ chặng gọn.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** tiếng lật trang trước T04.

**`T04`** (`NGƯỜI DẪN`) -> `voice/T04_narrator_b02.wav`
```text
Tôi, bạn của Quý, mở cuốn vở của Huyền…
```

**`T05`** (`NGƯỜI DẪN`) -> `voice/T05_narrator_b02.wav`
```text
Chặng một: tuổi dậy thì. Bắt đầu từ nhà Huyền.
```

### `B03` — Nhà Huyền
- **Chỉ dẫn giọng AI / Diễn xuất:** Người dẫn deadpan; Huyền hỏi thật như hỏi bài.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** đồng hồ quả lắc; nhạc hạ khi Huyền hỏi.

**`T06`** (`NGƯỜI DẪN`) -> `voice/T06_narrator_b03.wav`
```text
[dryly] Nhà Huyền giàu. Cha làm cho Tây, vest thẳng như thước kẻ.
```

**`T07`** (`HUYỀN`) -> `voice/T07_huyen_b03.wav`
```text
[curious] Mẹ ơi, sao cha có hai vợ, còn mẹ chỉ có một chồng?
```

**`T08`** (`NGƯỜI DẪN`) -> `voice/T08_narrator_b03.wav`
```text
Hai vợ ấy là vợ cả, mẹ Huyền, lễ giáo nghiêm; và vợ bé, được chiều như khách quý.
```

### `B04` — Bị gạt
- **Chỉ dẫn giọng AI / Diễn xuất:** Mẹ giật mình rồi nạt; người dẫn chốt khô.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** chén đặt mạnh trước T09; nhạc tắt dần cuối T10.

**`T09`** (`MẸ HUYỀN`) -> `voice/T09_me_b04.wav`
```text
[surprised] Con gái con đứa! Hỏi những chuyện ấy làm gì? Bao giờ lấy chồng, khắc rõ!
```

**`T10`** (`NGƯỜI DẪN`) -> `voice/T10_narrator_b04.wav`
```text
[sarcastic] Lấy chồng sẽ rõ — đừng hỏi, cứ nhắm mắt bước vào!
```

## 5. Kiểm sau khi gen
- Đồng bộ chữ: `check_voice_sync.py` (đã chạy khi commit).
- Nghe và đo thời lượng thật từng tệp: chưa làm.
- Đường tiếng cũ của `VP-098` trộn sẵn giọng và nhạc; thay giọng thì cần thêm một tệp nhạc riêng.
