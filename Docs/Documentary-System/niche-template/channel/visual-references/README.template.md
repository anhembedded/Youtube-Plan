# Tham Chiếu Thiết Kế Hình Ảnh Chuẩn Ngách `{{NICHE_ID}}` (`BP-01` – `BP-nn`)

- **Ngách:** `{{NICHE_ID}}` — {{NICHE_TITLE}}
- **Ngày khởi tạo:** {{DATE}}
- **Vai trò:** Nguồn sự thật trực quan bắt buộc cho Tầng 6 (`06_VISUAL_STORYBOARD.md`), Tầng 7 (`review-preproduction`), Tầng 8 (`scenes.json` / `vidkit`) và kiểm định thành phẩm (`review-video`). Mọi ảnh tham chiếu đặt trong `samples/` và phải dưới `50 MiB/tệp` (`D-028`).

---

## 1. Bảng Định Tuyến Chọn Chuẩn cho AI (`IF -> USE -> NEVER`)

Cập nhật ngay sau mỗi vòng Pilot (`De-risk`) khi Owner duyệt mẫu khung hình mới:

| Tình huống cảnh (`IF`) | Mẫu & Cấu hình bắt buộc (`USE`) | Điều cấm (`NEVER`) |
| :--- | :--- | :--- |
| Khung mở đầu / giới thiệu chủ thể chính | `[Điền BP-01 sau Pilot 01]` | Không để chữ đè tâm điểm nhìn chính; không crop mất chi tiết quan trọng |
| Khung đối chiếu / so sánh hai thành phần | `[Điền BP-02 sau Pilot 01]` | Không ghép sống hai nền lệch màu; không dùng khung viền hộp thừa |
| Sơ đồ / Bản đồ / Đồ họa động | `[Điền BP-03 + đường dẫn JSON mẫu]` | Không xuất clip trung gian làm răng cưa chữ/nét mảnh; kiểm va chạm nhãn trước khi render |

---

## 2. Danh mục Ảnh Chuẩn & Chống Lặp Lỗi (`BP-01` – `BP-nn`)

| Mã | Tệp mẫu & JSON | Áp dụng cho | Tiêu chuẩn bắt buộc | Trạng thái |
| :--- | :--- | :--- | :--- | :--- |
| **`BP-01`** | `samples/...` *(chờ Pilot 01)* | Khung hình chuẩn #1 của ngách | Mô tả bố cục, nền, phông chữ, vùng đặt phụ đề và thông số ánh sáng đã được Owner duyệt | 📝 Chờ Pilot |

### Lỗi thị giác cấm lặp lại (`Anti-Patterns`)
- Ghi tại đây mọi ảnh chụp khung lỗi từng gặp khi dựng thử cùng nguyên nhân và cơ chế chặn (`vN -> vN+1`).

---

## 3. Thông Số Chữ, Phông & Vùng An Toàn (`16:9` · `9:16`)

Đồng bộ với `../../rules/03_STYLE_GUIDE.md` và `../../pack.json`:

| Định dạng & Ngôn ngữ | Vai trò chữ (`pack.json`) | Thông số bắt buộc trong `scenes.json` | Ghi chú thực địa |
| :--- | :--- | :--- | :--- |
| **`16:9` (`1920×1080`)** | `display` / `serif` / `sans` theo `pack.json` | Kiểm hệ số `reference_width` (ví dụ `source_size: 14`, `subtitle.size: 20`, `bottom: 0.89`) | Khóa bằng khung mẫu trước khi render toàn video |
| **`9:16` (`1080×1920`)** | Phông rõ dấu trên điện thoại | Tránh UI nền tảng (`top >= 15%`, `bottom >= 20–28%`, `right >= 15%`) | Kiểm thử trực tiếp trên khung dọc |

---

## 4. Tự Kiểm Của AI Trước Khi Dựng Video (Pre-Render Check)

1. `[ ]` Đã đối chiếu toàn bộ bố cục trong `06_VISUAL_STORYBOARD.md` và `scenes.json` với bảng định tuyến §1.
2. `[ ]` Đã kiểm tra kích thước chữ `16:9` / `9:16`, vùng an toàn phụ đề và `source_size` theo §3.
3. `[ ]` Không vi phạm danh mục Anti-Patterns §2 và mọi tệp trong `samples/` đều dưới `50 MiB` (`D-028`).
4. `[ ]` Đã chạy `--lint-only` và kiểm ảnh tĩnh mẫu trước khi chạy render đầy đủ.
