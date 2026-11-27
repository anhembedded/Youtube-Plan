# 05b — Hồ sơ Sản xuất Giọng đọc (Voice Production Dossier · Tiếng Việt — `Track VI`)

- **Video:** Tập 3 · *Ai thực sự kiểm soát ngôi làng?* (`who-controlled-the-village`)
- **Định dạng:** Bản dài `16:9` (`Profile B: Long 16:9`, thời lượng tự nhiên theo nội dung — `D-163`)
- **Track & Giọng điệu:** `Track VI (Channel-vi/)` · `Domestic-VN` · `VOICE_PERSONA: Restrained, Grounded & Dignified`
- **Ngôn ngữ:** Tiếng Việt (Vietnamese)
- **Ngách:** AMN-13 · Where They Stood: Vietnam War
- **Ngày lập:** 2026-11-25
- **Trạng thái:** 🟡 Draft

---

## 1. Phương án & Cấu hình Giọng đọc (Voice Settings & Delivery)

### Phương án Giọng đọc
- [ ] Giọng đọc AI tiếng Việt (do Owner tự chọn/sinh sau khi duyệt lời).
- [ ] Giọng đọc người thật / Owner tự thu (theo D-127).

### Thông số Kỹ thuật
| Thông số | Giá trị cấu hình | Tác dụng cảm xúc & Phong cách |
| :--- | :--- | :--- |
| **Định danh giọng (`Voice Name / ID`)** | [Tên giọng đọc] | Điềm tĩnh, rõ dấu tiếng Việt, giàu sức nặng hồ sơ |
| **Tốc độ đọc (`WPM / Speed`)** | `120–145 WPM` *(hoặc mốc ngách `140–150 WPM`)* | Khớp `Profile B: Long 16:9` |
| **Sắc thái biểu cảm** | `Restrained, Grounded & Dignified` | Tự nhiên, không bi lụy hay hô hào |
| **Xử lý âm thanh thô** | Lọc ồn, De-ess, EQ cắt trầm `< 80 Hz` | Đảm bảo sạch tiếng khi phối với `BGM` của bản EN |

---

## 2. Từ điển Phiên âm & Đọc Số (`Pronunciation Glossary` — `100%` tên riêng/Hán-Việt)

| Từ ngữ gốc trong kịch bản | Cách viết phiên âm cho AI / Người đọc | Chuẩn quốc tế / Nghĩa | Ghi chú & Ngữ cảnh |
| :--- | :--- | :--- | :--- |
| [Tên riêng nước ngoài / Từ viết tắt / Số viết bằng chữ] | [Phiên âm đọc chuẩn] | `/.../` | [Bối cảnh] |

---

## 3. Quy ước Điểm dừng, Nhịp thở & Chia lớp Timeline (`SRC-153`, [`GUIDE_VOICEOVER_WRITING.md` §4.3](../../../../../../Documentary-System/common/guides/GUIDE_VOICEOVER_WRITING.md))

- **Chuẩn gửi Eleven v4 / v3 *(Cấm SSML `<break>` và cấm `[pause x.xs]` trong text gửi AI)*:**
  - Dùng dấu câu tự nhiên (`—`, `…`), xuống dòng đôi và Audio Tags hợp lệ (`[short pause]`, `[long pause]`, `[pause]`, `[thoughtfully]`, `[quietly]`). Kiểm sạch bằng `.github/scripts/strip_voice_tags.py`.
- **Chuẩn Khoảng lặng `video-retime` (`Profile B: Long 16:9`, `1.0–2.5 s`, giữ Room Tone `-36 dB`):**
  - `[Ghi chú dựng — Khoảng lặng 1]: Chèn/giữ [1.0–2.5 s] sau Beat [Bnn].`

---

**Bản chép tạo giọng AI:** [Chép từng beat từ `vi/05_SCRIPT.md`, đã viết chữ cho mọi con số, xóa sạch `[F-n]`/`[I-n]` và đặt ghi chú `video-retime` ở dòng riêng ngoài khối TTS.]

## 4. Kiểm tra Bản thu Thử (`Audio Dry Run Checklist`)
- [ ] Đã xuất tệp đọc thử kiểm tra toàn bộ kịch bản tiếng Việt.
- [ ] Không nuốt dấu thanh hoặc đọc sai tên nước ngoài trong §2.
- [ ] Cao độ và âm lượng đồng đều, không rít (`sibilance`) hay nổ âm (`plosives`).
