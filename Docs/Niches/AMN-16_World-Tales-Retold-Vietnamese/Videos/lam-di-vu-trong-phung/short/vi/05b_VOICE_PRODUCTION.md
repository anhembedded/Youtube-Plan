# 05b — Hồ sơ Sản xuất Giọng đọc · Làm Đĩ · Short

- **Ngày lập:** 2026-12-22
- **Trạng thái:** 🟡 Đã sinh 10 câu (2026-12-22), chờ owner nghe duyệt. Flow ElevenLabs `hTpSkgUhNJOYVtUqTz2K`, 324 credit, mỗi câu một take
- **Kịch bản đối chiếu:** [05_SCRIPT.md](05_SCRIPT.md), đồng bộ 1:1 mọi `T-ID`
- **Theo:** [diễn xuất giọng của kênh](../../../../Channel/Voice-Acting-and-Sound-Direction.md), [chuẩn giọng cảm xúc](../../../../Channel/Voice-Emotion-Standard.md), [rules/03](../../../../rules/03_STYLE_GUIDE.md)

## 1. Cách gen trên ElevenLabs

1. Model `eleven_v4`, ngôn ngữ tiếng Việt, `similarity_boost` 0.78, `stability` 0.42. Câu nào nghe phẳng thì gen lại riêng câu đó với `stability` 0.35.
2. Không đặt `style`, `speed`; không chèn SSML. `eleven_v4` không nhận tốc độ và cao độ, nên cảm xúc đi bằng thẻ, chữ IN HOA và dấu câu.
3. Mỗi khối chữ ở mục 4 là **một lần gen, một tệp**. Dán nguyên khối, giữ cả thẻ, chữ hoa, dấu “…” và “—”. Chữ hoa là từ cần nhấn, không phải hét.
4. Lưu đúng tên ghi ở mỗi khối, vào `short/vi/voice/`.
5. Gen thử `T03`, `T07`, `T09` trước để chọn giọng ba vai, rồi mới gen đủ 10 câu. Mỗi vai giữ một giọng.

## 2. Giọng và phát âm

| Vai | Chất giọng cần chọn | Số câu |
| :--- | :--- | :--- |
| NGƯỜI DẪN | **Dam - Narrator** (owner chọn 2026-12-22) | 8 |
| HUYỀN | **Trinh - Warm, Friendly, Southern Female** (owner chọn) | 1 |
| MẸ HUYỀN | **Huong - Calm, Soft, Friendly** (owner chọn) | 1 |

Voice ID: Dam `0goNmsdkNU7fdX3pmaeV` (giọng miền Nam), Trinh `wNIlvivdKWrH2EYecesx` (miền Nam), Huong `IYYlalNyqpU6NoT06HMv` (miền Bắc).

- `Ai` ở `T03` là đại từ: giữ viết thường “Ai”, **không viết hoa cả từ** vì máy sẽ đọc thành “AI”.
- `Huyền`, `Quý`: đúng thanh điệu. `khắc rõ` ở `T09`: không đọc lẫn “khác rõ”.

## 3. Chỉ đạo diễn xuất theo nhịp

Khoảng nghỉ giữa các câu đặt ở `timeline.json`. Người dẫn nói nhanh tự nhiên, không chèn lặng thừa, không rung giọng (chốt v10).

### `B01` — Mở: cánh cửa (`T01–T03`)
- **Ý đồ:** người kể nhớ lại cô gái ở lớp học, rồi nói trầm về nơi cô đến mười năm sau, rồi treo câu hỏi.
- **Cảm xúc:** ấm khi nhớ, rồi trầm, rồi tò mò.
- **Thái độ người kể:** bạn kể chuyện biết trước nhưng chưa nói.
- **Ngữ điệu và nghỉ:** vào ngay, không lấy đà; ngắt trước “nhà thổ” và trước “xuống dốc”.
- **Điểm chuyển:** cuối `T03` hạ giọng ở “người chứng”, mở sang kể.

### `B02` — Cuốn vở (`T04–T05`)
- **Ý đồ:** cho biết ai kể và kể từ đâu.
- **Cảm xúc:** bình thản, hơi trầm.
- **Thái độ người kể:** người mở sổ, không bình phẩm.
- **Ngữ điệu và nghỉ:** `T04` chậm hơn mở đầu, để lửng ở cuối; `T05` gọn, rõ như đọc đầu chương.
- **Điểm chuyển:** sau `T05` chuyển sang giọng hóm.

### `B03` — Nhà Huyền (`T06–T08`)
- **Ý đồ:** cái nhà giàu mà câu hỏi đơn giản nhất không ai đáp.
- **Cảm xúc:** hóm khô; Huyền ngây thật.
- **Thái độ người kể:** tỉnh bơ, nháy mắt với người xem.
- **Ngữ điệu và nghỉ:** ngắt một nhịp trước “như thước kẻ”; `T08` đọc rõ từng người để sơ đồ hiện theo.
- **Điểm chuyển:** `T07` đổi hẳn sang giọng con trẻ; `T08` trở lại người dẫn.

### `B04` — Bị gạt (`T09–T10`)
- **Ý đồ:** người lớn đóng cửa câu hỏi.
- **Cảm xúc:** mẹ giật mình rồi nạt; người dẫn chua.
- **Thái độ người kể:** mỉa nhẹ, không giảng.
- **Ngữ điệu và nghỉ:** mẹ vọt cao ở nửa đầu, dằn ở “khắc rõ”; `T10` chậm lại, ngắt trước “bước vào”.
- **Điểm chuyển:** câu chốt, không cười.

## 4. Kịch bản giọng theo nhịp

### `B01` — Mở: cánh cửa
- **Chỉ dẫn giọng AI / Diễn xuất:** xem mục 3, `B01`.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** nhạc nền mỏng, vào sau câu đầu.

**`T01`** (`NGƯỜI DẪN`) -> `voice/T01_narrator_b01.wav` *(hồi tưởng, ấm · 2/3 · ngắt sau “trắng”)*
```text
[warmly] Huyền! Nàng Thơ áo dài trắng… con nhà ông phán.
```

**`T02`** (`NGƯỜI DẪN`) -> `voice/T02_narrator_b01.wav` *(trầm, biết trước · 2/3 · ngắt trước “nhà thổ”)*
```text
[sober] Mười năm sau… cô ở sau cánh cửa… nhà thổ.
```

**`T03`** (`NGƯỜI DẪN`) -> `voice/T03_narrator_b01.wav` *(treo câu hỏi · 2/3 · nhấn “xuống dốc” · hạ ở nửa sau)*
```text
[curious] Ai đã đẩy cô… XUỐNG DỐC? [sober] Quý chỉ là người chứng.
```

### `B02` — Cuốn vở
- **Chỉ dẫn giọng AI / Diễn xuất:** xem mục 3, `B02`.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** tiếng lật trang trước `T04`.

**`T04`** (`NGƯỜI DẪN`) -> `voice/T04_narrator_b02.wav` *(trầm, chậm hơn · 1/3 · nhấn “cuốn vở” · để lửng)*
```text
Tôi — bạn của Quý — mở CUỐN VỞ của Huyền…
```

**`T05`** (`NGƯỜI DẪN`) -> `voice/T05_narrator_b02.wav` *(đọc đầu chương · 1/3 · nhấn “tuổi dậy thì” · ngắt sau “một”)*
```text
Chặng một: tuổi dậy thì. Bắt đầu từ nhà Huyền.
```

### `B03` — Nhà Huyền
- **Chỉ dẫn giọng AI / Diễn xuất:** xem mục 3, `B03`.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** đồng hồ quả lắc; nhạc hạ khi Huyền hỏi.

**`T06`** (`NGƯỜI DẪN`) -> `voice/T06_narrator_b03.wav` *(tỉnh bơ · 2/3 · nhấn “giàu” · ngắt trước “như thước kẻ”)*
```text
[dryly] Nhà Huyền GIÀU. Cha làm cho Tây, vest thẳng… như thước kẻ.
```

**`T07`** (`HUYỀN`) -> `voice/T07_huyen_b03.wav` *(hỏi thật · 2/3 · nhấn “hai”, “một” · ngắt sau “Mẹ ơi”)*
```text
[curious] Mẹ ơi… sao cha có hai vợ, còn mẹ chỉ có một chồng?
```

**`T08`** (`NGƯỜI DẪN`) -> `voice/T08_narrator_b03.wav` *(giới thiệu rồi mỉa · 2/3 · nhấn “vợ cả”, “vợ bé” · ngắt trước “và”)*
```text
[conversational] Hai vợ ấy là VỢ CẢ, mẹ Huyền, lễ giáo nghiêm; [dryly] và… VỢ BÉ, được chiều như khách quý.
```

### `B04` — Bị gạt
- **Chỉ dẫn giọng AI / Diễn xuất:** xem mục 3, `B04`.
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** chén đặt mạnh trước `T09`; nhạc tắt dần cuối `T10`.

**`T09`** (`MẸ HUYỀN`) -> `voice/T09_me_b04.wav` *(giật mình rồi nạt · 3/3 · nhấn “con gái”, “khắc rõ” · ngắt trước “khắc rõ”)*
```text
[surprised] Con gái con đứa! Hỏi những chuyện ấy làm gì? [confident] Bao giờ lấy chồng… KHẮC RÕ!
```

**`T10`** (`NGƯỜI DẪN`) -> `voice/T10_narrator_b04.wav` *(mỉa chua, chậm · 2/3 · nhấn “đừng hỏi” · ngắt trước “bước vào”)*
```text
[dryly] Lấy chồng sẽ rõ — đừng hỏi, cứ nhắm mắt… bước vào.
```

## 5a. Cần gen lại (lời chỉ đạo đã đổi theo QC 2026-12-22)

`T01`, `T02`, `T05`, `T07`, `T09`, `T10`. Tệp trong `voice/` còn là take theo chỉ đạo cũ. Gen thử trước: `T01`, `T02`, `T09`.

## 5. Kiểm sau khi gen

Nghe từng tệp. Gen lại đúng câu nào dính một trong các lỗi sau:

- Đọc thẻ trong ngoặc vuông thành chữ.
- Sai thanh điệu, hoặc đọc “Ai” thành “AI”.
- Phẳng một giọng, hoặc kéo chậm cả câu để giả cảm xúc.
- Chữ in hoa biến thành hét.
- Ba giọng nghe giống nhau, nhất là Huyền và mẹ.

Khi dựng, trợ lý làm tiếp: cân âm lượng từng dòng, khử tiếng tách ở đầu và cuối đoạn, đo thời lượng thật rồi khóa lại timeline `VP-098`. Đường tiếng cũ trộn sẵn giọng và nhạc, nên thay giọng thì cần thêm một tệp nhạc riêng.
