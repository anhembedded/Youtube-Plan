# 05b — Hồ sơ Sản xuất Giọng đọc (Voice Production Dossier)

- **Video:** How Persian Art Hid Inside Tang China & Nara Japan (`silk-road-persia-tang-nara-2026`)
- **Định dạng:** Bản dài tài liệu (16:9) (Bản dài 16:9 / Bản ngắn 9:16)
- **Ngôn ngữ:** Tiếng Anh (English) (Tiếng Anh / Tiếng Việt)
- **Ngách:** AMN-8_Museum-Object-Stories
- **Ngày lập:** 2026-11-26
- **Trạng thái:** 🟡 Draft / 🟢 Pass

---

## 1. Phương án & Cấu hình Giọng đọc (Voice Settings & Delivery)

### Phương án Giọng đọc:
- [ ] Giọng đọc AI (Theo nhà cung cấp đã được duyệt trong danh mục công cụ của dự án).
- [ ] Giọng đọc người thật / Owner tự thu (theo quyết định D-127).

### Thông số Kỹ thuật:
| Thông số | Giá trị cấu hình | Tác dụng cảm xúc & Phong cách |
| :--- | :--- | :--- |
| **Định danh giọng (Voice Name / ID)** | [Tên giọng đọc] | Giọng trầm ấm, điềm đạm, mang tính chiêm nghiệm |
| **Tốc độ đọc (Speed)** | [Ví dụ: 0.95 - 1.0] | Vừa phải, giữ độ nặng tri thức, phù hợp WPM ngách |
| **Sắc thái biểu cảm** | [Điềm đạm / Kịch tính nhẹ] | Giữ tính khách quan của phim tài liệu, không kịch nghệ hóa |
| **Xử lý âm thanh thô** | Lọc ồn, De-ess, EQ cắt trầm <80Hz | Đảm bảo âm thanh sạch trước khi đưa vào bộ trộn |

---

## 2. Từ điển Phiên âm & Xử lý Phát âm (Pronunciation Glossary)

Bảng chuẩn hóa các từ dễ bị đọc sai (tên riêng, địa danh, tên nước ngoài, từ viết tắt, thuật ngữ chuyên ngành):

| Từ ngữ gốc trong kịch bản | Cách viết phiên âm cho AI/Người đọc | Chuẩn quốc tế / Ý nghĩa | Ghi chú & Ngữ cảnh |
| :--- | :--- | :--- | :--- |
| [Tên riêng nước ngoài 1] | [Phiên âm đọc chuẩn] | [Phiên âm IPA] | Nhân vật / Địa danh |
| [Thuật ngữ chuyên ngành] | [Cách đọc tự nhiên] | [Khái niệm] | Thuật ngữ khoa học / Lịch sử |
| [Từ viết tắt cơ quan] | [Đọc từng chữ / Đọc liền từ] | [Tên đầy đủ] | Cơ quan / Tổ chức |

---

## 3. Quy ước Điểm dừng, Nhịp thở & Chia lớp Timeline (`SRC-153`, [`GUIDE_VOICEOVER_WRITING.md` §4.3](../../../../../../Documentary-System/common/guides/GUIDE_VOICEOVER_WRITING.md))

- **Chuẩn gửi Eleven v4 / Eleven v3 *(KHÔNG dùng SSML `<break>` và KHÔNG ghi `[pause x.xs]` có số giây trong text gửi AI)*:**
  - Dấu phẩy `,` / gạch ngang `—`: Ngắt nhịp ngắn giữa các vế câu (`—` sắc hơn `,`; độ dài theo ngữ cảnh giọng, không phải đồng hồ giây cứng).
  - Dấu chấm `.`: Ngắt trọn câu trần thuật.
  - Dấu ba chấm `…` / xuống dòng đôi: Tăng độ ngân, tạo khoảng thở chuyển ý.
  - Thẻ Audio Tag hợp lệ (nếu bật thẻ cho ngách): `[short pause]`, `[long pause]`, `[pause]`, `[thoughtfully]`, `[quietly]`... Kiểm tra sạch thẻ cấm bằng `.github/scripts/strip_voice_tags.py`.
- **Chuẩn Khoảng lặng chính xác cho Tầng 8 (`video-retime`):** Mọi khoảng lặng đo theo giây của Bản đồ khoảng lặng (`>= 0.8s`, giữ Room Tone `-36 dBFS`) ghi thành chú thích cho khâu dựng **ngoài** phần text TTS, tách chính xác bằng `vidkit video-retime` hoặc chia clip thu âm:
  - `[Ghi chú dựng — Khoảng lặng 1]: Chèn/giữ [X.Xs] sau Beat [Bnn].`

---

**Bản chép tạo giọng AI:** [Chép theo từng beat: dùng dấu câu và chỉ dẫn/Audio Tag Eleven v4/v3 hợp lệ theo RULE-05-AI-DELIVERY (không SSML `<break>`, không `[pause x.xs]`, không mã chứng cứ nội bộ và chữ trên hình); ghi chú `video-retime` đặt ở dòng riêng ngoài khối chữ đọc.]

## 4. Kiểm tra Bản thu Thử (Audio Dry Run Checklist)
- [ ] Đã xuất tệp âm thanh đọc thử (`audio_dry_run.mp3`) để kiểm tra toàn bộ kịch bản.
- [ ] Không bị nuốt âm hoặc phát âm sai bất kỳ danh từ riêng nào trong từ điển phiên âm.
- [ ] Cao độ và âm lượng giọng đọc đồng đều, không bị rít (sibilance) hay nổ âm (plosives).
- [ ] Tệp đọc thử sẵn sàng để phối âm nháp cùng BGM phục vụ thẩm tra tại Tầng 7 và trình duyệt `HG-2`.
