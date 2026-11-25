# 05b — Hồ sơ Sản xuất Giọng đọc (Voice Production Dossier · English)

- **Video:** Tập 3 · *Who Controlled the Village?* (`who-controlled-the-village`)
- **Định dạng:** Bản dài `16:9` (`Profile B: Long 16:9`, `8–10 phút`)
- **Track & Giọng điệu:** `Track EN (Channel/)` · `VOICE_PERSONA: Restrained, Grounded & Dignified` (có nhịp kịch tính dựa trên hồ sơ theo [D-151](../../../../../../Decisions/D-151_amn13-editorial-philosophy-option-a-and-dramatic-voice.md))
- **Ngôn ngữ:** Tiếng Anh (English)
- **Ngách:** AMN-13 · Where They Stood: Vietnam War
- **Ngày lập:** 2026-11-25
- **Trạng thái:** 🟡 Draft

---

## 1. Phương án & Cấu hình Giọng đọc (Voice Settings & Delivery)

### Phương án Giọng đọc
- [ ] Giọng đọc AI (theo lựa chọn của Owner; tham chiếu *Chuck Miller* đo thực tế `~148–150 WPM`).
- [ ] Giọng đọc người thật / Owner tự thu (theo D-127).

### Thông số Kỹ thuật
| Thông số | Giá trị cấu hình | Tác dụng cảm xúc & Phong cách |
| :--- | :--- | :--- |
| **Định danh giọng (`Voice Name / ID`)** | [Tên giọng đọc] | Đĩnh đạc, cuốn hút, dựa trên hồ sơ (`VOICE_PERSONA`) |
| **Tốc độ đọc (`WPM / Speed`)** | `130–155 WPM` *(mốc đo `~148–150 WPM`)* | Khớp `Profile B: Long 16:9` |
| **Sắc thái biểu cảm** | `Restrained, Grounded & Dignified` | Căng thẳng từ sự thật hồ sơ, không bi lụy hay lên gân |
| **Xử lý âm thanh thô** | Lọc ồn, De-ess, EQ cắt trầm `< 80 Hz` | Đảm bảo sạch tiếng khi phối với `BGM` |

---

## 2. Từ điển Phiên âm & Xử lý Phát âm (`Pronunciation Glossary` — `100%` danh từ riêng)

| Từ ngữ gốc trong kịch bản | Cách viết phiên âm cho AI / Người đọc | Chuẩn quốc tế (`/IPA/`) | Ghi chú & Ngữ cảnh |
| :--- | :--- | :--- | :--- |
| [Tên riêng / Địa danh / Từ viết tắt] | [Phiên âm đọc chuẩn] | `/.../` | [Bối cảnh] |

---

## 3. Quy ước Điểm dừng, Nhịp thở & Chia lớp Timeline (`SRC-153`, [`GUIDE_VOICEOVER_WRITING.md` §4.3](../../../../../../Documentary-System/common/guides/GUIDE_VOICEOVER_WRITING.md))

- **Chuẩn gửi Eleven v4 / v3 *(Cấm SSML `<break>` và cấm `[pause x.xs]` trong text gửi AI)*:**
  - Dùng dấu phẩy `,`, gạch ngang `—`, dấu ba chấm `…`, xuống dòng đôi và Audio Tags hợp lệ (`[short pause]`, `[long pause]`, `[pause]`, `[thoughtfully]`, `[quietly]`). Kiểm sạch bằng `.github/scripts/strip_voice_tags.py`.
- **Chuẩn Khoảng lặng `video-retime` (`Profile B: Long 16:9`, `1.0–2.5 s`, giữ Room Tone `-36 dB`):**
  - `[Ghi chú dựng — Khoảng lặng 1]: Chèn/giữ [1.0–2.5 s] sau Beat [Bnn].`

---

**Bản chép tạo giọng AI:** [Chép từng beat từ `05_SCRIPT.md`, đã xóa sạch toàn bộ `[F-n]`/`[I-n]`/`[H-n]`/`[U-n]` và đặt ghi chú `video-retime` ở dòng riêng ngoài khối TTS.]

## 4. Kiểm tra Bản thu Thử (`Audio Dry Run Checklist`)
- [ ] Đã xuất tệp đọc thử kiểm tra toàn bộ kịch bản.
- [ ] Phát âm chuẩn 100% tên riêng Việt Nam và thuật ngữ trong §2.
- [ ] Cao độ và âm lượng đồng đều, không rít (`sibilance`) hay nổ âm (`plosives`).
- [ ] Sẵn sàng phục vụ dựng thử `60–90 s` Moving Preview tại `QG-6` và thẩm tra `QG-7`.
