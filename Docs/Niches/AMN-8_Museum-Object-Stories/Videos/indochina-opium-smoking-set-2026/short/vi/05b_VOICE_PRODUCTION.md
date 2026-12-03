# 05b — Hồ sơ Sản xuất Giọng đọc (Voice Production Dossier)

- **Video:** Bộ Bàn đèn Thuốc phiện Đông Dương (`indochina-opium-smoking-set-2026`)
- **Định dạng:** Bản ngắn 9:16 (TikTok tiếng Việt ưu tiên theo [D-048](../../../../../../Decisions/D-048_amn8-vietnamese-track-tiktok.md))
- **Ngôn ngữ:** Tiếng Việt
- **Ngách:** AMN-8 — Museum Object Stories (Objects of Asia)
- **Ngày lập:** 2026-11-25
- **Trạng thái:** 🟢 Sẵn sàng cho QG-6 (Owner chọn giọng AI `VD-04` theo [D-006](../../../../../../Decisions/D-006_use-elevenlabs-starter-for-pilot.md), [D-048](../../../../../../Decisions/D-048_amn8-vietnamese-track-tiktok.md))

---

## 1. Phương án & Cấu hình Giọng đọc (Voice Settings & Delivery)

### Phương án Giọng đọc (Owner đã chọn `VD-04`):
- [x] Giọng đọc AI (ElevenLabs `eleven_v3` / `eleven_v4` tiếng Việt — khai báo AI trên thẻ `end-card` và nhãn nền tảng theo `CH-5`, `CH-9`, `VD-04`).
- [ ] Giọng đọc người thật / Owner tự thu (không áp dụng cho tập này theo lựa chọn ngày 2026-11-25).

### Thông số Kỹ thuật (Theo ngoại lệ giọng [`VD-03`](../../DECISIONS.md)):
| Thông số | Giá trị cấu hình | Tác dụng cảm xúc & Phong cách |
| :--- | :--- | :--- |
| **Định danh giọng (Voice Name / ID)** | `ElevenLabs eleven_v3 / eleven_v4` (giọng nam/nữ tiếng Việt trung – trầm hợp `VD-03`; test khi chạy audio dry-run) | Giọng trung – trầm, chắc nhịp, có độ tỉnh táo và sắc lạnh |
| **Tốc độ đọc (Speed / Target WPM)** | `~165–170` âm tiết/phút (`Profile A: Short 9:16` nhịp gọn sắc) | Gãy gọn, sắc nét, khớp khung `~120 s` (`2:00`) |
| **Sắc thái biểu cảm (`VD-03`)** | Sắc lạnh, có độ ngạo nghễ tỉnh táo, châm biếm bằng sự thật; không lên gân kiểu đọc diễn văn | Giữ nhịp trò chuyện khiêu khích nhẹ trên TikTok mà vẫn chuẩn mực tài liệu |
| **Xử lý âm thanh thô** | Lọc ồn, De-ess, EQ cắt trầm `<80 Hz`, xuất `-14 LUFS` (`True Peak <= -1.0 dBTP`) | Sạch, rõ chữ trên loa điện thoại |

---

## 2. Từ điển Phiên âm & Xử lý Phát âm (Pronunciation Glossary)

| Từ ngữ gốc trong kịch bản | Cách viết / Đọc chuẩn tiếng Việt | Chuẩn quốc tế / Ý nghĩa | Ghi chú & Ngữ cảnh |
| :--- | :--- | :--- | :--- |
| `Chantal Descours-Gatin` | `San-tan Đê-cua Ga-tanh` (kiểm phát âm ở `audio_dry_run`) | `/ʃɑ̃.tal de.kuʁ ga.tɛ̃/` | Sử gia tác giả *Quand l'opium finançait la colonisation en Indochine* (`1992`, `F-06`) |
| `Philippe Le Failler` | `Phi-líp Lơ Phai-dơ` (hoặc `Phi-líp Lơ Phây-ơ` tùy giọng TTS; kiểm ở `audio_dry_run`) | `/fi.lip lə fa.je/` | Sử gia tác giả *Monopole et prohibition de l'opium en Indochine* (`2001`, `F-06`, `I-01`) |
| `Paris` | `Pa-ri` (kiểm phát âm ở `audio_dry_run`; giữ viết `Paris` trong bản đọc nếu TTS đọc tự nhiên đúng) | `/pa.ʁi/` | Thủ đô chính quốc Pháp (`F-07`) |
| `công quản` | `công quản` (nhấn rõ thanh hỏi, tránh nghe nhầm `"công quán"`) | Cơ quan độc quyền thuộc địa (*Régie*) | Thuật ngữ hành chính thời Pháp thuộc (`F-05`) |
| `môn bài` | `môn bài` | Giấy phép kinh doanh/bán lẻ có đóng thuế | Tránh đọc lướt thành `"một bài"` (`F-05`) |
| `Đông Dương` | `Đông Dương` | Liên bang Đông Dương thuộc Pháp | Địa danh lịch sử (`F-05`, `F-06`) |
| `Ấn Độ`, `Vân Nam` | `Ấn Độ`, `Vân Nam` | Nguồn nhập nguyên liệu thô | Phát âm chuẩn địa danh (`F-05`) |
| `1898`, `1916`, `1945` | `một nghìn tám trăm chín mươi tám`, `một nghìn chín trăm mười sáu`, `một nghìn chín trăm bốn mươi lăm` | Số năm đọc tròn chữ (`PM-17`) | Đã viết thành chữ trong bản chép TTS dưới đây |
| `20%–25%`, `30%` | `một phần tư`, `ba mươi phần trăm` | Tỷ trọng ngân sách (`F-06`) | Đã viết thành chữ trong bản chép TTS |

---

## 3. Quy ước Điểm dừng, Nhịp thở & Chia lớp Timeline (`SRC-153`, [`GUIDE_VOICEOVER_WRITING.md` §4.3](../../../../../../Documentary-System/common/guides/GUIDE_VOICEOVER_WRITING.md))

- **Chuẩn gửi Eleven v4 / Eleven v3 *(KHÔNG dùng SSML `<break>` và KHÔNG ghi `[pause x.xs]` có số giây trong text gửi AI)*:**
  - Dùng dấu `,`, `.`, `—` tự nhiên và ngắt đoạn giữa các beat.
  - Dùng thẻ Audio Tag ngoặc vuông `[ ]` hợp lệ chuẩn Eleven v3/v4 (`[calm, dry, slightly provocative]`, `[wry, steady]`, `[steady, clear]`, `[observant, slightly sarcastic]`, `[dry, pointed]`, `[steady, matter-of-fact]`, `[observant, sharp]`, `[cold, sarcastic]`, `[dry, candid]`, `[steady, informative]`, `[low, steady]`, `[quietly, candid]`, `[quietly, cold]`, `[low, somber]`, `[calm, curious]`, `[short pause]`) để giữ đúng sắc thái `VD-03` (sắc lạnh, tỉnh táo, châm biếm nhẹ từ sự thật). Không dùng các thẻ bị cấm về hơi thở hoặc cảm xúc giả (đã kiểm bằng `.github/scripts/strip_voice_tags.py`). Nếu giọng AI tiếng Việt đọc thành tiếng hoặc bị gượng ở thẻ nào khi chạy thử mẫu, Owner gỡ thẻ `[…]` đó và giữ lại văn bản sạch + dấu câu tự nhiên.
- **Chuẩn Khoảng lặng chính xác cho Tầng 8 (`video-retime`):**
  - `[Ghi chú dựng — Khoảng lặng 1 (duy nhất theo Profile A)]: Chèn/giữ đúng 1.0 s Room Tone (-36 dBFS) sau câu cuối của Beat B08 ("Bên dưới là một cỗ máy thu ngân.") trước khi vào B09.`
  - `[Ghi chú dựng — Thẻ kết `end-card`]: Sau câu hỏi cuối ở B09 ("Có chi tiết nào trông quen hệt đồ bày tủ nhà xưa không?"), giữ 3.5 s thẻ hồ sơ im lặng không lời đọc và không SFX theo D-156.`

---

## 4. Bản chép Sạch cho Thu âm / Tạo giọng AI (Clean TTS Copy — Không mã `[F/I/H/U]`, kèm Audio Tags Eleven v3/v4)

> **B01 (`0:00 – 0:15`):**
> [calm, dry, slightly provocative] Người ta hay né món này khi nhắc về lịch sử. Chỉ vì trên khay là chén sứ trắng, còn vắt ngang lại là ống thuốc phiện. [wry, steady] Nhưng cứ né đi, bạn sẽ bỏ lỡ một vụ làm ăn hợp pháp.

> **B02 (`0:15 – 0:24`):**
> [steady, clear] Kèm đèn thủy tinh và tiêm nạo. Cả bộ này từng là một phần của hệ thống kinh doanh có phép thời Pháp thuộc.

> **B03 (`0:24 – 0:39`):**
> [observant, slightly sarcastic] Đừng tưởng các cụ xưa lén lút. Trước thời Pháp, vua Minh Mạng cấm gắt món này.
> Vậy mà trong bức ảnh màu chụp ở Hà Nội hơn trăm năm trước, ngọn đèn ấy vẫn cháy nghênh ngang.
> [short pause]
> [dry, pointed] Ngay cạnh ấm trà.

> **B04 (`0:39 – 0:54`):**
> [steady, matter-of-fact] Từ năm một nghìn tám trăm chín mươi tám, chính quyền lập chế độ công quản độc quyền. Nguyên liệu được thu mua từ Ấn Độ và Vân Nam. Đưa về Sài Gòn chế biến, rồi phân phối qua các tiệm có giấy phép.

> **B05 (`0:54 – 1:09`):**
> [observant, sharp] Nhìn sang nước Pháp cùng lúc ấy. Giữa năm một nghìn chín trăm mười sáu, chính quốc cấm thẳng tay. Tàng trữ bị phạt, tụ tập hút bị bắt. [cold, sarcastic] Đạo đức ở Paris là một chuyện. Quầy bán ở Đông Dương lại là chuyện khác.

> **B06 (`1:09 – 1:24`):**
> [dry, candid] Câu trả lời thường chẳng phức tạp lắm. [matter-of-fact] Là tiền. [steady, informative] Theo sử gia San-tan Đê-cua Ga-tanh, thuốc phiện từng gánh khoảng một phần tư ngân sách chung Đông Dương. Đầu thế kỷ hai mươi, có lúc vượt ba mươi phần trăm.

> **B07 (`1:24 – 1:36`):**
> [low, steady] Tuyên ngôn Độc lập năm một nghìn chín trăm bốn mươi lăm gọi thẳng đây là thứ làm suy nhược nòi giống. [quietly, candid] Nhưng bộ bàn đèn này không kể nhiều về người hút.

> **B08 (`1:36 – 1:49`):**
> [quietly, cold] Mà cũng chẳng cần biết tên họ. Khi chính quyền thực dân thu thuế từ cơn nghiện, vẻ thanh nhã trên khay chỉ là vỏ bọc.
> [short pause]
> [low, somber] Bên dưới là một cỗ máy thu ngân.

*(Ghi chú dựng `vidkit` — KHÔNG đưa vào TTS: chạy `video-retime` giữ **Khoảng lặng 1 = `1.0 s`** chỉ có Room Tone `-36 dBFS` tại cuối `B08`.)*

> **B09 (`1:49 – 2:00`):**
> [calm, curious] Nhìn kỹ từng món trên khay này. Có chi tiết nào trông quen hệt đồ bày tủ nhà xưa không?

*(Ghi chú dựng `vidkit` — KHÔNG đưa vào TTS: nối tiếp `3.5 s` thẻ hồ sơ `end-card` im lặng, không lời đọc, không SFX theo `D-156`.)*

---

## 5. Kiểm tra Bản thu Thử (Audio Dry Run Checklist)
- [x] Chủ sở hữu (`Nathan Tran`) đã chọn Mở đầu `1B` và phương án **Giọng đọc AI** (`VD-04`, 2026-11-25).
- [ ] Xuất tệp giọng AI (`ElevenLabs`) sau `HG-2` để kiểm tra phát âm tên `San-tan Đê-cua Ga-tanh`, `Paris` và nhịp `~165–170` âm tiết/phút.
- [ ] Không bị nuốt âm hoặc vấp nhịp ở các câu chốt ngắn `S`.
- [ ] Tệp giọng sẵn sàng phối thử cùng `BGM` trầm lạnh và `SFX` ở bước dựng.
