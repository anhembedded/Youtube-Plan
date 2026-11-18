# 05b — Hồ sơ Sản xuất Giọng đọc AI (Voice Production Dossier)

- **Video:** {{VIDEO_TITLE}} (`{{VIDEO_SLUG}}`)
- **Định dạng:** {{FORMAT}} (Bản dài 16:9 / Bản ngắn 9:16)
- **Ngôn ngữ:** {{LANG}} (Tiếng Anh / Tiếng Việt)
- **Ngách:** {{NICHE_NAME}}
- **Ngày lập:** {{DATE}}
- **Trạng thái:** 🟡 Draft / 🟢 Pass

---

## 1. Cấu hình Giọng đọc AI (Voice Engine Settings)

| Thông số | Giá trị cấu hình | Mục đích / Tác dụng cảm xúc |
| :--- | :--- | :--- |
| **Nhà cung cấp (Provider)** | [ElevenLabs / Gemini TTS / Azure Speech] | Nhà cung cấp giọng đọc |
| **Tên giọng (Voice ID / Name)** | [Tên giọng đọc] | Giọng trầm ấm, điềm đạm, mang tính chiêm nghiệm |
| **Độ ổn định (Stability)** | [Ví dụ: 0.55] | Đảm bảo tính nhất quán nhưng vẫn có biến thiên cảm xúc |
| **Độ tương đồng (Clarity / Similarity)** | [Ví dụ: 0.75] | Giữ độ nét của âm thanh |
| **Tốc độ đọc (Speed)** | [Ví dụ: 0.95] | Hơi chậm một chút để tạo độ nặng lịch sử và suy tư |

---

## 2. Từ điển Phiên âm & Xử lý Phát âm (Pronunciation Glossary)

Bảng chuẩn hóa các từ dễ bị đọc sai (tên riêng Hán-Việt, địa danh, tên nước ngoài, thuật ngữ chuyên ngành):

| Từ ngữ gốc trong kịch bản | Cách viết phiên âm cho AI đọc | Chuẩn quốc tế (IPA / Hán-Việt) | Ghi chú & Ngữ cảnh |
| :--- | :--- | :--- | :--- |
| [Ví dụ: Đồng Dương] | Đồng Dương | D-ong D-uong | Di chỉ khảo cổ học Champa |
| [Ví dụ: Guimet] | Ghi-mê | [ɡi.mɛ] | Bảo tàng quốc gia nghệ thuật châu Á Guimet |
| [Ví dụ: Avalokiteshvara] | A-va-lô-ki-tê-sva-ra | Quan Thế Âm Bồ Tát | Danh xưng tiếng Phạn |

---

## 3. Quy ước Điểm dừng & Nhịp thở (Pause & Breath Markers)

- Dấu phẩy `,` : Nghỉ nhẹ 0.2 - 0.3s giữa các vế câu.
- Dấu chấm `.` : Nghỉ dứt khoát 0.5 - 0.7s giữa các câu trần thuật.
- Dấu ba chấm `...` hoặc thẻ nghỉ `[pause 1.2s]`: Khoảng lặng kịch tính trước khi lật mở dữ kiện bất ngờ.
- Xuống dòng đôi: Chuyển đoạn tư duy, nghỉ 1.0 - 1.5s để người nghe kịp thẩm thấu.

---

## 4. Kiểm tra Chất lượng Bản thu Thử (Audio Dry Run Checklist)
- [ ] Không bị nuốt âm hoặc phát âm sai bất kỳ danh từ riêng nào trong từ điển.
- [ ] Cao độ và âm lượng giọng đọc đồng đều, không bị rít (sibilance) hay nổ âm (plosives).
- [ ] Nhịp điệu tự nhiên như người kể chuyện thực thụ, không mang cảm giác robot vô hồn.
