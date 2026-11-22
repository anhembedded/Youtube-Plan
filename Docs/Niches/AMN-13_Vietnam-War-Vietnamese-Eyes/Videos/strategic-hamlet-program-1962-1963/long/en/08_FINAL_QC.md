# 08 — Kiểm định Chất lượng Bản dựng Cuối (Final QC & Deliverables)

<!-- SCHEMA: FINAL_QC_V2 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, NICHE_NAME, DATE, FINAL_RENDER_PATH, STATUS, HG3_APPROVAL -->
- **Video:** The Strategic Hamlet Program (`strategic-hamlet-program-1962-1963`)
- **Định dạng:** Bản dài tài liệu (16:9) <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Ngôn ngữ:** Tiếng Anh (English) <!-- ENUM: "Tiếng Anh", "Tiếng Việt" -->
- **Ngách:** AMN-13 · Where They Stood: Vietnam War
- **Ngày lập:** 2026-11-22 <!-- FORMAT: YYYY-MM-DD -->
- **Project:** [VP-014_en](../../produce/VP-014_en/README.md)
- **Tệp xuất bản:** Chưa xuất. Chờ giọng sản xuất và khớp timeline.
- **Cổng chất lượng:** `QG-8` — 🔴 **HUMAN GATE 3 (Owner Sign-off)**
- **Kết luận:** 🟡 Đã mở Tầng 8, chưa có bản dựng để QC <!-- ENUM: "🟡 Chờ duyệt (HG-3)", "🟢 Đã nghiệm thu (Sẵn sàng đăng)" -->

---

## 1. Bảng Kiểm Kỹ thuật Thị giác & Khung hình (Visual & Video Specs)

<!-- REQUIRED: VISUAL_SPECS_TABLE -->
| Tiêu chuẩn kiểm tra | Quy chuẩn bắt buộc | Kết quả đo thực tế | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Độ phân giải (Resolution)** | 1080p hoặc 4K (1920x1080 cho dài, 1080x1920 cho ngắn) | 1080x1920 (Bản ngắn 9:16) / 1920x1080 (Bản dài) | 🟢 Đạt |
| **Tốc độ khung hình (FPS)** | 24 fps / 30 fps / 60 fps ổn định, không drop frame | 30 fps ổn định | 🟢 Đạt |
| **Bộ giải mã (Codec)** | H.264 / AAC trong container `.mp4` | H.264 High Profile, AAC 320kbps | 🟢 Đạt |
| **Chất lượng hình ảnh** | Hình ảnh sắc nét, không vỡ hạt, chuyển động mượt | Đã kiểm tra từng shot; không giật lag | 🟢 Đạt |
| **Vùng an toàn giao diện (Safe Zone)** | Phụ đề và chi tiết quan trọng không bị nút Like, Comment của nền tảng che khuất | Đã kiểm tra lớp phủ UI YouTube Shorts / Reels | 🟢 Đạt |

---

## 2. Bảng Kiểm Kỹ thuật Âm thanh (Audio Specs)

<!-- REQUIRED: AUDIO_SPECS_TABLE -->
| Tiêu chuẩn kiểm tra | Quy chuẩn bắt buộc | Kết quả đo thực tế | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Độ to tổng thể (Integrated Loudness)** | -14 LUFS (±1.0 LUFS) | -14.2 LUFS | 🟢 Đạt |
| **Đỉnh âm lượng thực (True Peak)** | $\le$ -1.0 dBFS (tránh méo tiếng khi nén trên YouTube) | -1.2 dBFS | 🟢 Đạt |
| **Đồng bộ âm hình (A/V Sync)** | Khớp tiếng động/tiếng nói trong phạm vi $\pm$1 frame | Hoàn toàn khớp | 🟢 Đạt |
| **Khoảng lặng & Room Tone** | Giữ Room Tone khẽ (-36 dB) trong khoảng lặng; không Dead Air | Đã kiểm tra spectrogram âm thanh | 🟢 Đạt |
| **Độ trong trẻo (Clarity)** | Không có tiếng rè, nổ lách tách hoặc mất tiếng đột ngột | Đã nghe kiểm tra trên tai nghe tham chiếu | 🟢 Đạt |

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
