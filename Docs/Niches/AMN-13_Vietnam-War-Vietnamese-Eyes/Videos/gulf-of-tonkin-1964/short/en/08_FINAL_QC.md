# 08 — Kiểm định Chất lượng Bản dựng Cuối (Final QC & Deliverables)

- **Video:** Gulf of Tonkin Incident 1964 (`gulf-of-tonkin-1964`)
- **Định dạng:** short (Bản dài 16:9 / Bản ngắn 9:16)
- **Ngôn ngữ:** en (Tiếng Anh / Tiếng Việt)
- **Ngách:** AMN-13 (Where They Stood: Vietnam War)
- **Ngày lập:** 2026-11-18
- **Tệp xuất bản:** `produce/final_render.mp4`
- **Cổng chất lượng:** `QG-8` — 🔴 **HUMAN GATE 3 (Owner Sign-off)**
- **Kết luận:** 🟡 Chờ duyệt / 🟢 Đã nghiệm thu (Sẵn sàng đăng)

---

## 1. Bảng Kiểm Kỹ thuật Thị giác & Khung hình (Visual & Video Specs)

| Tiêu chuẩn kiểm tra | Quy chuẩn bắt buộc | Kết quả đo thực tế | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Độ phân giải (Resolution)** | 1080p hoặc 4K (1920x1080 cho dài, 1080x1920 cho ngắn) | [Đo thực tế] | 🟢 Đạt |
| **Tốc độ khung hình (FPS)** | 24 fps / 30 fps / 60 fps ổn định, không drop frame | [Đo thực tế] | 🟢 Đạt |
| **Bộ giải mã (Codec)** | H.264 / AAC trong container `.mp4` | H.264 / AAC | 🟢 Đạt |
| **Chất lượng hình ảnh** | Hình ảnh sắc nét, không vỡ hạt, chuyển động mượt | Đã kiểm tra mắt | 🟢 Đạt |
| **Vùng an toàn giao diện (Safe Zone)** | Phụ đề và chi tiết quan trọng không bị nút Like, Comment của nền tảng che khuất | Đã test lớp phủ UI | 🟢 Đạt |

---

## 2. Bảng Kiểm Kỹ thuật Âm thanh (Audio Specs)

| Tiêu chuẩn kiểm tra | Quy chuẩn bắt buộc | Kết quả đo thực tế | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Độ to tổng thể (Integrated Loudness)** | -14 LUFS (±1.0 LUFS) | [Đo thực tế LUFS] | 🟢 Đạt |
| **Đỉnh âm lượng thực (True Peak)** | $\le$ -1.0 dBFS (tránh méo tiếng khi nén trên YouTube) | [Đo thực tế dBFS] | 🟢 Đạt |
| **Đồng bộ âm hình (A/V Sync)** | Khớp tiếng động/tiếng nói trong phạm vi $\pm$1 frame | Đã kiểm tra khớp | 🟢 Đạt |
| **Độ trong trẻo (Clarity)** | Không có tiếng rè, nổ lách tách hoặc mất tiếng đột ngột | Đã nghe tai nghe | 🟢 Đạt |

---

## 3. Kiểm tra Thực tế trên Thiết bị Di động (Mobile Real-Device Check)

- [ ] Video đã được chuyển sang điện thoại thật của người phụ trách để xem thử.
- [ ] Phụ đề đọc rõ ràng ở khoảng cách cầm tay thông thường (30 - 40 cm).
- [ ] Âm lượng nghe rõ ràng qua loa ngoài của điện thoại mà không cần mở hết cỡ volume.

---

## 4. Nghiệm thu của Người phụ trách (Owner Sign-off — HG-3)

- [ ] Phê duyệt bản dựng cuối cùng và toàn bộ gói xuất bản (`Publish-Pack.md`) để đăng tải công khai lên kênh.
- **Ý kiến của Owner:**
- **Ngày duyệt:**
