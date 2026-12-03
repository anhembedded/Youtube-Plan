# Best-Practice Visuals — Quy chuẩn Trình bày Tư liệu & Đồ họa Điện ảnh (`AMN-13`)

- **Phạm vi:** Chuẩn hình ảnh chính thức cho toàn bộ video tiếng Anh ngách **`AMN-13` (*Where They Stood: Vietnam War*)** ở các cổng dàn cảnh, rà soát tiền kỳ và kiểm bản dựng ([03_STYLE_GUIDE.md](../../rules/03_STYLE_GUIDE.md#14-kể-chuyện-bằng-hình-bản-đồ-ch-12--kiểm-tra-chuyển-động-qg-6), [Editorial-and-Trust.md](../Editorial-and-Trust.md)).
- **Nguồn xác lập:** Kết luận trực tiếp từ nghiệm thu `HG-3` Tập 3 (`VP-021_en`, 2026-11-27) nhằm đóng chặt cơ chế phòng tái diễn lỗi.

---

## 1. Bốn Mẫu Chuẩn Đã Duyệt (`BP-01` đến `BP-04`)

| Mã mẫu | Tệp ảnh mẫu | Tình huống áp dụng | Quy chuẩn bắt buộc |
| :--- | :--- | :--- | :--- |
| **BP-01** | [`BP-01_archival-photo-fullbleed-zoom.png`](BP-01_archival-photo-fullbleed-zoom.png) | Cảnh mở đầu & ảnh tư liệu in (sách, báo, ảnh lưu trữ đơn) | Cắt sạch viền trắng trang sách; phóng rộng full-bleed `16:9` (hoặc nền mờ sáng rõ ≥ `35–42%`), kèm chuyển động `pan-and-tilt-reveal` zoom chậm vào chủ thể. **Không** đóng khung hộp nhỏ đứng im trên nền đen mờ. |
| **BP-02** | [`BP-02_fullscreen-photo-stat-overlay.png`](BP-02_fullscreen-photo-stat-overlay.png) | Ảnh tư liệu kèm con số / kết luận nổi bật | Phóng ảnh `full-bleed 16:9` kèm Ken Burns pan/zoom, phủ dải tối nhẹ góc đặt chữ và **đè thẻ số liệu gọn lên góc ảnh**. **Tuyệt đối không** ép nhỏ ảnh sang một bên để bỏ trống `50%` màn hình còn lại. |
| **BP-03** | [`BP-03_editorial-borderless-chart.png`](BP-03_editorial-borderless-chart.png) | Biểu đồ so sánh, thanh ngang tỷ lệ, thẻ KPI | Phong cách **Editorial Borderless**: bỏ hoàn toàn khung hộp chữ nhật tối lặp đi lặp lại kiểu PowerPoint. Chữ và thanh số liệu đặt trực tiếp trên lớp scrim gradient trong suốt (`"transparent": true`) **đè lên nền ảnh/phim lịch sử đang chuyển động `pan-and-tilt-reveal`**. |
| **BP-04** | [`BP-04_editorial-borderless-pillars.png`](BP-04_editorial-borderless-pillars.png) | Bảng 2–3 trụ cột phân tích, trích dẫn văn kiện, màn hình kết | Đánh số lớn `Source Serif 4` (`01 / 02 / 03`), đường kẻ `1px` mảnh, giãn chữ thoáng và **nền tư liệu động**. **100%** tiêu đề, nhãn góc (`source-tag`) và chữ trên hình khớp ngôn ngữ xuất bản (`en` không lẫn từ chưa dịch như *PHÁ LỎNG / TTLTQG II*). |

---

## 2. Danh sách Kiểm tra Bắt buộc (`DO / DON'T`) trước khi khóa `QG-6` / `QG-8`

| Lỗi hay lặp lại (`DON'T`) | Cách xử lý chuẩn (`DO`) |
| :--- | :--- |
| Ảnh gốc trang sách đóng khung nhỏ trên nền `#0F1216` đen kịt đứng im | Cắt bỏ lề trắng trang sách; cho ảnh full-bleed `16:9` + `pan-and-tilt-reveal` zoom/pan chậm và nền đủ sáng nhìn rõ chi tiết. |
| Bố cục chia đôi bất hợp lý (ảnh ép trái, nửa phải đen trống chỉ có 2 dòng chữ) | Dùng `BP-02`: ảnh tràn khung `16:9` + overlay thẻ số liệu đè gọn góc ảnh. |
| Đóng khung hộp `#12161C` giống PowerPoint slide lặp qua nhiều cảnh | Dùng `BP-03` / `BP-04`: đồ họa RGBA trong suốt (`"transparent": true`) + scrim gradient mượt đặt trên lớp ảnh tư liệu `pan-and-tilt-reveal` chuyển động bên dưới. |
| Sót chữ tiếng Việt hoặc viết tắt nội bộ (`PHÁ LỎNG`, `TTLTQG II`) trên bản `en` | Rà soát `100%` đồ họa PNG và `scenes.json`: chỉ giữ tên riêng/tác giả lịch sử bắt buộc kèm giải thích tiếng Anh đầy đủ. |
