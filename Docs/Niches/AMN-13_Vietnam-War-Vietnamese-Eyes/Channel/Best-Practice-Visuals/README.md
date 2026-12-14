# Best-Practice Visuals — Quy chuẩn Trình bày Tư liệu & Đồ họa Điện ảnh (`AMN-13`)

- **Phạm vi:** Chuẩn hình ảnh chính thức cho toàn bộ video tiếng Anh ngách **`AMN-13` (*Where They Stood: Vietnam War*)** ở các cổng dàn cảnh, rà soát tiền kỳ và kiểm bản dựng ([03_STYLE_GUIDE.md](../../rules/03_STYLE_GUIDE.md#14-kể-chuyện-bằng-hình-bản-đồ-ch-12--kiểm-tra-chuyển-động-qg-6), [Editorial-and-Trust.md](../Editorial-and-Trust.md)).
- **Nguồn xác lập:** Kết luận trực tiếp từ nghiệm thu `HG-3` Tập 3 (`VP-021_en`, 2026-11-27) và Quyết định Mỹ thuật [D-217](../../../../Decisions/D-217_amn13-dark-cinematic-baseline-and-anti-container-principles.md) (`2026-12-14`, [`SRC-592`](../../Sources.md)).

---

## 1. Năm Mẫu Chuẩn Đã Duyệt (`BP-01` đến `BP-05`)

| Mã mẫu | Tệp ảnh mẫu | Tình huống áp dụng | Quy chuẩn bắt buộc |
| :--- | :--- | :--- | :--- |
| **BP-01** | [`BP-01_archival-photo-fullbleed-zoom.png`](BP-01_archival-photo-fullbleed-zoom.png) | Cảnh mở đầu & ảnh tư liệu in (sách, báo, ảnh lưu trữ đơn) | Cắt sạch viền trắng trang sách; phóng rộng full-bleed `16:9` (hoặc nền mờ sáng rõ ≥ `35–42%`), kèm chuyển động `pan-and-tilt-reveal` zoom chậm vào chủ thể. **Không** đóng khung hộp nhỏ đứng im trên nền đen mờ. |
| **BP-02** | [`BP-02_fullscreen-photo-stat-overlay.png`](BP-02_fullscreen-photo-stat-overlay.png) | Ảnh tư liệu kèm con số / kết luận nổi bật | Phóng ảnh `full-bleed 16:9` kèm Ken Burns pan/zoom, phủ dải tối nhẹ góc đặt chữ và **đè thẻ số liệu gọn lên góc ảnh**. **Tuyệt đối không** ép nhỏ ảnh sang một bên để bỏ trống `50%` màn hình còn lại. |
| **BP-03** | [`BP-03_editorial-borderless-chart.png`](BP-03_editorial-borderless-chart.png) | Biểu đồ so sánh, thanh ngang tỷ lệ, thẻ KPI | Phong cách **Editorial Borderless**: bỏ hoàn toàn khung hộp chữ nhật tối lặp đi lặp lại kiểu PowerPoint. Chữ và thanh số liệu đặt trực tiếp trên lớp scrim gradient trong suốt (`"transparent": true`) **đè lên nền ảnh/phim lịch sử đang chuyển động `pan-and-tilt-reveal`**. |
| **BP-04** | [`BP-04_editorial-borderless-pillars.png`](BP-04_editorial-borderless-pillars.png) | Bảng 2–3 trụ cột phân tích, trích dẫn văn kiện, màn hình kết | Đánh số lớn `Source Serif 4` (`01 / 02 / 03`), đường kẻ `1px` mảnh, giãn chữ thoáng và **nền tư liệu động**. **100%** tiêu đề, nhãn góc (`source-tag`) và chữ trên hình khớp ngôn ngữ xuất bản (`en` không lẫn từ chưa dịch như *PHÁ LỎNG / TTLTQG II*). |
| **BP-05** | [`BP-05_unified-canvas-anti-container-schematic.png`](BP-05_unified-canvas-anti-container-schematic.png) | So sánh khí tài / hiện vật đơn lẻ hoặc theo cặp trên nền **Dark Cinematic** (`D-217`) | **Anti-Container Unified Canvas** *(sơ đồ minh họa bố cục)*: `1` tiêu đề + `1` đường kẻ vàng đồng mảnh + các cutout chủ thể lớn đặt trực tiếp lên nền phim lưu trữ phủ tối `75%` + chú thích gọn ngay dưới mỗi chủ thể. **Không** nhốt hiện vật vào hộp chữ nhật hay tách `2–3` khối card kiểu dashboard. |

---

## 2. Danh sách Kiểm tra Bắt buộc (`DO / DON'T`) trước khi khóa `QG-6` / `QG-8`

| Lỗi hay lặp lại (`DON'T`) | Cách xử lý chuẩn (`DO`) |
| :--- | :--- |
| Ảnh gốc trang sách đóng khung nhỏ trên nền `#0F1216` đen kịt đứng im | Cắt bỏ lề trắng trang sách; cho ảnh full-bleed `16:9` + `pan-and-tilt-reveal` zoom/pan chậm và nền đủ sáng nhìn rõ chi tiết. |
| Bố cục chia đôi bất hợp lý (ảnh ép trái, nửa phải đen trống chỉ có 2 dòng chữ) | Dùng `BP-02`: ảnh tràn khung `16:9` + overlay thẻ số liệu đè gọn góc ảnh. |
| Đóng khung hộp `#12161C` giống PowerPoint slide lặp qua nhiều cảnh | Dùng `BP-03` / `BP-04`: đồ họa RGBA trong suốt (`"transparent": true`) + scrim gradient mượt đặt trên lớp ảnh tư liệu `pan-and-tilt-reveal` chuyển động bên dưới (hoặc biến thể nền giấy *Field Guide* ở Trụ cột 01). |
| Sót chữ tiếng Việt hoặc viết tắt nội bộ (`PHÁ LỎNG`, `TTLTQG II`) trên bản `en` | Rà soát `100%` đồ họa PNG và `scenes.json`: chỉ giữ tên riêng/tác giả lịch sử bắt buộc kèm giải thích tiếng Anh đầy đủ. |
| Dùng *skeletal animation* (rigging người/chi/uốn súng) hoặc tạo *2.5D depth-warp* gãy phối cảnh trên ảnh tĩnh (`SRC-586`) | Cấm *skeletal animation*; giữ chuyển động máy quay sạch (`pan-and-tilt-reveal`), chuyển cảnh dứt khoát và đồ họa phân tích rõ nét. |
| Ép đồng nhất ánh sáng/màu gỗ-kim loại hoặc biến mọi khung thành slide `#0F1216` tối | Tôn trọng ánh sáng thật và chất liệu của từng ảnh hiện vật; dùng nền giấy triển lãm ấm (`Field Guide`) khi phù hợp nhịp chương. |
| Xếp vũ khí chênh lệch tỷ lệ (súng lục cạnh xe tăng/máy bay) như thể cùng nằm trên một mặt bàn thật | Trình bày tường minh dưới dạng **editorial montage / comparison grid** hoặc ghi rõ thước đo quy mô tương đối. |
| Phóng to ảnh tháo rã linh kiện hoặc tem/sơ đồ hướng dẫn vận hành (`VA-06`, `VA-31`, `VA-42/43`) | Chỉ dùng góc toàn cảnh/ngoại hình lịch sử phi thao tác (`[BAN-06]`); loại khỏi bộ hình các ảnh tháo rã hay bảng chỉ dẫn chi tiết kỹ thuật tác chiến. |
| Lấy ảnh khác thế hệ minh họa nhầm mẫu (`M16A1` cho `AR-15 1962`, `Huey` cho `H-21/Cobra`), dựng bảng so số liệu tranh luận `3` cột, hoặc nhồi `Selected Sources` + `End Screen` chung `1` khung (`SRC-588`) | Khớp chính xác mẫu/niên đại thật (`tên riêng` chỉ hiện khi narrator gọi tên); đưa đối chiếu thống kê phức tạp về `Research Notes`; tách riêng `10 s` `Selected Sources` $\rightarrow$ `15 s` `End Screen` native. |
| **Container Addiction (`D-217`):** Đóng hộp chữ nhật trang trí quanh `1` hiện vật đơn (`SKS`), tách `2–3` card rời (`Wood & Alloy`, `UH-1 vs AH-1G`) hoặc nhồi chữ quá nhỏ trên `Selected Sources` | **Subject First & Unified Canvas (`BP-05`):** Bỏ hộp trang trí vô chức năng, đặt cutout chủ thể lớn trực tiếp trên nền tối `75%`; chỉ giữ hộp cho văn kiện gốc (`Tracing the Source`) hoặc sơ đồ quan hệ; mở lớp theo nhịp `Observe -> Investigate -> Discover -> Reflect` và xen kẽ `6` ngôn ngữ trải nghiệm. |
