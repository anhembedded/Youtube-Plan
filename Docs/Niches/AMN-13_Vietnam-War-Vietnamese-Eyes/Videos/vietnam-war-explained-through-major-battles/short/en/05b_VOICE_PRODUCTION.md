# 05b — Hồ sơ Sản xuất Giọng đọc (Voice Production Dossier)

- **Video:** The Vietnam War Explained Through Its Major Battles (`vietnam-war-explained-through-major-battles`)
- **Định dạng:** Bản ngắn Shorts/Reels (9:16) (Bản dài 16:9 / Bản ngắn 9:16)
- **Ngôn ngữ:** Tiếng Anh (English) (Tiếng Anh / Tiếng Việt)
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-12
- **Trạng thái:** 🟡 Draft / 🟢 Pass
- **Phiên bản kịch bản đối chiếu:** [Phiên bản `05_SCRIPT.md` đã dùng để chuẩn bị lời đọc]

---

## 1. Phương án & Cấu hình Giọng đọc (Voice Settings & Delivery)

### Phương án Giọng đọc:
- [ ] Giọng đọc AI (Theo nhà cung cấp đã được duyệt trong danh mục công cụ của dự án).
- [ ] Giọng đọc người thật / Owner tự thu (theo quyết định D-127).

### Thông số Kỹ thuật:
| Thông số | Giá trị cấu hình | Tác dụng cảm xúc & Phong cách |
| :--- | :--- | :--- |
| **Định danh giọng (Voice Name / ID)** | [Tên giọng đọc] | [Giọng kể đã duyệt] |
| **Engine / Model và ngôn ngữ** | [Tên, phiên bản, ngôn ngữ hoặc giọng người] | [Nguồn xác nhận cú pháp khi dùng TTS] |
| **Tốc độ đọc (Speed)** | [Ví dụ: 0.95 - 1.0] | Theo nhịp nghe và giọng kể đã duyệt |
| **Sắc thái biểu cảm** | [Theo Blueprint] | [Tác dụng mong muốn] |
| **Xử lý âm thanh thô** | Lọc ồn, De-ess, EQ cắt trầm <80Hz | Đảm bảo âm thanh sạch trước khi đưa vào bộ trộn |

---

## 2. Từ điển Phiên âm & Xử lý Phát âm (Pronunciation Glossary)

Rà tên, địa danh, số, mã và thuật ngữ dễ nhầm. Ghi cách đọc cho các trường hợp có rủi ro. Chỉ dùng cú pháp máy đã xác nhận hỗ trợ trong đúng model và ngôn ngữ. Kiểm trên âm thanh khi có bản thu.

| Từ ngữ gốc | Hướng dẫn đọc cho người | Cú pháp máy đã xác minh (nếu dùng) | Cơ sở và trạng thái nghe |
| :--- | :--- | :--- | :--- |
| [Tên, số, mã hoặc thuật ngữ] | [Cách đọc, trọng âm hoặc IPA chú giải] | [Cú pháp, model và nguồn xác nhận, hoặc không dùng] | [Cơ sở chọn và vị trí cần nghe lại] |

---

## 3. Quy ước Điểm dừng, Nhịp thở & Chia lớp Timeline (`SRC-153`, [`GUIDE_VOICEOVER_WRITING.md` §4.3](../../../../../../Documentary-System/common/guides/GUIDE_VOICEOVER_WRITING.md))

- **Chuẩn gửi model đã cấu hình:** Chỉ dùng cú pháp đã xác minh. Ghi các khoảng lặng đo chính xác ngoài khối chữ.
  - Dấu phẩy `,` / gạch ngang `—`: Ngắt nhịp ngắn giữa các vế câu (`—` sắc hơn `,`; độ dài theo ngữ cảnh giọng, không phải đồng hồ giây cứng).
  - Dấu chấm `.`: Ngắt trọn câu trần thuật.
  - Dấu ba chấm `…` / xuống dòng đôi: Tăng độ ngân, tạo khoảng thở chuyển ý.
  - Thẻ diễn xuất chỉ dùng khi model hỗ trợ và ngách cho phép. Kiểm tra sạch thẻ cấm bằng `.github/scripts/strip_voice_tags.py`.
- **Chuẩn Khoảng lặng chính xác cho Tầng 8 (`video-retime`):** Khoảng lặng đo theo giây theo Bản đồ khoảng lặng đã duyệt ghi thành chú thích cho khâu dựng **ngoài** phần text TTS, tách chính xác bằng `vidkit video-retime` hoặc chia clip thu âm:
  - `[Ghi chú dựng — Khoảng lặng 1]: Chèn/giữ [X.Xs] sau Beat [Bnn].`

---

**Bản chép tạo giọng:** Ghi một khối `text` theo từng beat có lời. Khối chỉ chứa lời khớp bản đang duyệt trong `05` và chỉ dẫn diễn xuất được phép. Chuẩn hóa khi so sánh theo `AA-22`. Đặt ghi chú `video-retime` bên ngoài và bỏ khối chữ cho beat chỉ có hình.

## 3b. Một tệp mỗi câu (D-212)

- Mỗi câu thoại hoặc lời dẫn có một mã câu ổn định (`T01`, `R01`) và xuất thành **một tệp âm thanh** đặt tên theo mã đó (`T01_<người>_<ý>.mp3`).
- Khoảng nghỉ giữa các câu **không** nhúng vào tệp: ghi bằng giây ở storyboard và đặt bằng `start` trên track `voice` của `timeline.json`.
- Bảng mã câu: `| Mã | Người nói | Lời | Tệp |`. Video làm trước D-212 giữ một tệp giọng liền (D-211).

## 4. Thời lượng & Trạng thái Nghe

| Hạng mục | Kết quả / trạng thái | Minh chứng |
| :--- | :--- | :--- |
| Thời lượng tính | [Tạm tính theo `05` và `AA-23`] | [Phiên bản, số đơn vị, tốc độ và cửa sổ beat] |
| Giọng thử | [Chưa đo / số giây đo] | [Giọng, model, tệp và đoạn đo nếu có] |
| Giọng đúng cấu hình | [Chưa đo / số giây đo] | [Giọng, model, tệp và đoạn đo nếu có] |
| Nghe kiểm tra | [Chưa nghe / người nghe và kết quả] | [Tệp hoặc take đã nghe và các điểm về phát âm, độ rõ, nhịp, diễn xuất] |

**Bàn giao phụ thuộc được phép:** [Hạng mục, tầng chịu trách nhiệm, kết quả cần xác minh và cách xử lý nếu không đạt. Giữ các cổng Owner hiện hành.]
