# 08 — Kiểm định Chất lượng Bản dựng Cuối (Final QC & Deliverables)

<!-- SCHEMA: FINAL_QC_V2 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, NICHE_NAME, DATE, FINAL_RENDER_PATH, STATUS, HG3_APPROVAL -->
- **Video:** The Strategic Hamlet Program (`strategic-hamlet-program-1962-1963`)
- **Định dạng:** Bản dài tài liệu (16:9) <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Ngôn ngữ:** Tiếng Anh (English) <!-- ENUM: "Tiếng Anh", "Tiếng Việt" -->
- **Ngách:** AMN-13 · Where They Stood: Vietnam War
- **Ngày lập:** 2026-11-22 <!-- FORMAT: YYYY-MM-DD -->
- **Project:** [VP-014_en](../../produce/VP-014_en/README.md)
- **Tệp xuất bản:** Chờ bản 1080p. Đã có MP4 bản cắt thô 8:22.73 trong thư mục build của project.
- **Cổng chất lượng:** `QG-8` — 🔴 **HUMAN GATE 3 (Owner Sign-off)**
- **Kết luận:** 🟡 Đã có bản cắt thô, chờ QC bản phát hành <!-- ENUM: "🟡 Chờ duyệt (HG-3)", "🟢 Đã nghiệm thu (Sẵn sàng đăng)" -->

---

## 1. Bảng Kiểm Kỹ thuật Thị giác & Khung hình (Visual & Video Specs)

<!-- REQUIRED: VISUAL_SPECS_TABLE -->
| Tiêu chuẩn kiểm tra | Quy chuẩn bắt buộc | Kết quả đo thực tế | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Độ phân giải (Resolution)** | 1080p hoặc 4K (1920x1080 cho dài, 1080x1920 cho ngắn) | 672 × 378 ở bản thô | 🟡 Chờ bản 1080p |
| **Tốc độ khung hình (FPS)** | 24 fps / 30 fps / 60 fps ổn định, không drop frame | 30 fps ở bản thô | 🟡 Chờ bản cuối |
| **Bộ giải mã (Codec)** | H.264 / AAC trong container `.mp4` | H.264/AAC trong MP4 bản thô | 🟡 Chờ bản cuối |
| **Chất lượng hình ảnh** | Hình ảnh sắc nét, không vỡ hạt, chuyển động mượt | Vidkit gắn cờ sáu chuyển cảnh gần đen và bốn đoạn giữ hình; đã xem ảnh mẫu | 🟡 Cần xem bản dựng |
| **Vùng an toàn giao diện (Safe Zone)** | Phụ đề và chi tiết quan trọng không bị nút Like, Comment của nền tảng che khuất | Chờ kiểm trên giao diện YouTube 16:9 | 🟡 Chờ kiểm |

---

## 2. Bảng Kiểm Kỹ thuật Âm thanh (Audio Specs)

<!-- REQUIRED: AUDIO_SPECS_TABLE -->
| Tiêu chuẩn kiểm tra | Quy chuẩn bắt buộc | Kết quả đo thực tế | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Độ to tổng thể (Integrated Loudness)** | -14 LUFS (±1.0 LUFS) | −14.5 LUFS ở bản thô | 🟡 Chờ đo bản cuối |
| **Đỉnh âm lượng thực (True Peak)** | $\le$ -1.0 dBFS (tránh méo tiếng khi nén trên YouTube) | −1.0 dBTP ở bản thô | 🟡 Chờ đo bản cuối |
| **Đồng bộ âm hình (A/V Sync)** | Khớp tiếng động/tiếng nói trong phạm vi $\pm$1 frame | Đã canh theo mốc giọng và phụ đề; cần kiểm khi xem | 🟡 Chờ kiểm |
| **Khoảng lặng & Room Tone** | Giữ Room Tone khẽ (-36 dB) trong khoảng lặng; không Dead Air | Vidkit ghi nhận không có khoảng lặng ngoài ngưỡng trong phần lời | 🟡 Chờ nghe |
| **Độ trong trẻo (Clarity)** | Không có tiếng rè, nổ lách tách hoặc mất tiếng đột ngột | Chờ nghe bản phối đầy đủ | 🟡 Chờ nghe |

---

## 3. Kiểm tra Thực tế trên Thiết bị Di động (Mobile Real-Device Check)

<!-- REQUIRED: MOBILE_CHECKLIST -->
- [ ] Video đã được chuyển sang điện thoại thật của người phụ trách để xem thử trong điều kiện thực tế.
- [ ] Phụ đề đọc rõ ràng ở khoảng cách cầm tay thông thường (30 - 40 cm).
- [ ] Âm lượng nghe rõ ràng qua loa ngoài của điện thoại mà không cần mở hết cỡ volume.
- [ ] Không có chi tiết đồ họa nào bị che khuất bởi giao diện ứng dụng.

---

## 4. Kiểm tra Đạo đức Giữ chân & Gói Xuất bản (`Publish-Pack.md`)

<!-- REQUIRED: PUBLISH_PACK_AUDIT -->
- [ ] Đạo đức giữ chân `[PLAT-RETENTION]`: Tiêu đề và hook trung thực, không giật gân, không bóp méo dữ kiện lịch sử để câu view.
- [ ] Phần mô tả (Description) chứa đầy đủ danh mục nguồn học thuật và tư liệu gốc (`SRC-xx`).
- [ ] Bình luận ghim (Pinned comment) bảo vệ quyền tác giả và tri ân các kho lưu trữ theo D-053.
- [ ] Ảnh bìa (Thumbnail) chuẩn nhận diện thương hiệu, hình ảnh trung thực, kích thích tò mò lành mạnh.

---

## 5. Nghiệm thu của Người phụ trách (Owner Sign-off — 🔴 HG-3)

<!-- REQUIRED: OWNER_HG3_BLOCK -->
- [ ] Phê duyệt bản dựng cuối cùng và toàn bộ gói xuất bản (`Publish-Pack.md`) để đăng tải công khai lên kênh.
- **Ý kiến chỉ đạo của Owner:** [Ghi nhận nghiệm thu phát hành]
- **Ngày duyệt:** [YYYY-MM-DD]
- **Chữ ký Owner:** [Nathan Tran]
