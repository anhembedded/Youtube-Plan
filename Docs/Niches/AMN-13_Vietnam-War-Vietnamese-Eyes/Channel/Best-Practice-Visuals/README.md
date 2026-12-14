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
| Đóng khung hộp `#12161C` hoặc biến cảnh chữ/bản đồ thành nền giấy kem đặc giống PowerPoint slide lặp qua nhiều cảnh | Dùng **`BP-03` / `BP-04` + Dark Tactical Map (`Natural Earth ne_50m`)**: mọi đồ họa RGBA trong suốt (`"transparent": true`) + scrim gradient mượt đặt **trực tiếp trên lớp video lưu trữ `VF-*` thật đang chuyển động làm tối (`~24–38%`)** (gắn nhãn `VIDEO CONTEXT`), bản đồ dùng nền biển đêm `#0E151E` + bờ vàng `#D2A354` + thẻ tối bán trong suốt (kể cả Short `9:16`). |
| Sót chữ tiếng Việt hoặc viết tắt nội bộ (`PHÁ LỎNG`, `TTLTQG II`) trên bản `en` | Rà soát `100%` đồ họa PNG và `scenes.json`: chỉ giữ tên riêng/tác giả lịch sử bắt buộc kèm giải thích tiếng Anh đầy đủ. |
| Dùng *skeletal animation* (rigging người/chi/uốn súng) hoặc tạo *2.5D depth-warp* gãy phối cảnh trên ảnh tĩnh (`SRC-586`) | Cấm *skeletal animation*; giữ chuyển động máy quay sạch (`pan-and-tilt-reveal`), chuyển cảnh dứt khoát và đồ họa phân tích rõ nét. |
| Ép đồng nhất ánh sáng/màu gỗ-kim loại hoặc để nền tĩnh đen/kem chết sau khung chữ & ảnh | Tôn trọng ánh sáng thật của tư liệu chính; dùng **nền video chuyển động thật (`VF-*` làm tối mượt)** làm nền hậu cảnh cho cả Long `16:9` và Short `9:16` để giữ mạch điện ảnh liên tục, dùng phụ đề không hộp viền tô sáng từ khóa `#D98852`. |
| Xếp vũ khí chênh lệch tỷ lệ (súng lục cạnh xe tăng/máy bay) như thể cùng nằm trên một mặt bàn thật | Trình bày tường minh dưới dạng **editorial montage / comparison grid** hoặc ghi rõ thước đo quy mô tương đối. |
| Phóng to ảnh tháo rã linh kiện hoặc tem/sơ đồ hướng dẫn vận hành (`VA-06`, `VA-31`, `VA-42/43`) | Chỉ dùng góc toàn cảnh/ngoại hình lịch sử phi thao tác (`[BAN-06]`); loại khỏi bộ hình các ảnh tháo rã hay bảng chỉ dẫn chi tiết kỹ thuật tác chiến. |
| Lấy ảnh khác thế hệ minh họa nhầm mẫu (`M16A1` cho `AR-15 1962`, `Huey` cho `H-21/Cobra`), dựng bảng so số liệu tranh luận `3` cột, hoặc nhồi `Selected Sources` + `End Screen` chung `1` khung (`SRC-588`) | Khớp chính xác mẫu/niên đại thật (`tên riêng` chỉ hiện khi narrator gọi tên); đưa đối chiếu thống kê phức tạp về `Research Notes`; tách riêng `10 s` `Selected Sources` $\rightarrow$ `15 s` `End Screen` native. |
| Lặp công thức *"pan/zoom + pill bo góc + side-blur"* qua các cửa sổ `12–21 s`, cắt 1 ảnh tĩnh thành `5–6+` shot ngắn lặp lại ở Short `9:16`, hoặc chèn `SFX` máy móc (`shutter`/`tick`/`hit-low` trên ảnh/dữ kiện/biến cố) | Áp dụng **Master-Frame-First** qua **4 ngôn ngữ thị giác** (*Full-frame Archive · Cinematic Exhibition · Editorial Dossier · Honest Comparison*), chỉ dùng **FX** phục vụ bố cục; nghe thử (`audition`) toàn bộ nhạc/SFX kho và chỉ gắn SFX có lý do kể chuyện. |
| Dừng ở *Level 1–2* (dựng một Master Frame đẹp, dồn hết chữ/dữ kiện lên ngay frame `0` rồi chỉ `pan/zoom` nhẹ suốt `12–18 s`), hoặc dùng ảnh sai trọng tâm hiện vật (vd `CH-54` đang lắp khoang để minh họa "bụng rỗng") | Biên đạo **Motion Storyboard (`Level 3–4`: Initial $\rightarrow$ Development $\rightarrow$ Discovery $\rightarrow$ Final $\rightarrow$ Transition)** trước khi chọn FX: tách bản đồ/biểu đồ theo *Progressive Reveal / Data Development* (`0–3s Establish -> Focus -> Context -> Discovery`), đối chiếu bằng *Sequential Comparison*, mở tỷ lệ bằng *Spatial Reveal*, giữ *Motivated Stillness* ở khoảnh khắc nhân văn, và tìm thêm tư liệu sạch nếu ảnh cũ chưa lộ rõ điểm thiết kế cần kể. Nghiệm thu trực tiếp bằng moving preview. |
