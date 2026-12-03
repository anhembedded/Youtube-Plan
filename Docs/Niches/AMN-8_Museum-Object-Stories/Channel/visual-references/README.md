# Tham Chiếu Thiết Kế Hình Ảnh Chuẩn Kênh (`BP-01` – `BP-10`)

Thư mục này là **nguồn sự thật trực quan bắt buộc** của ngách `AMN-8` ([D-174](../../../../Decisions/D-174_amn8-pro011-asset-pack-remotion-webgl-fx.md), [Channel/README.md](../README.md)) cho Tầng 6 (`06_VISUAL_STORYBOARD.md`), Tầng 7 (`review-preproduction`), Tầng 8 (`scenes.json` / `vidkit`) và kiểm định thành phẩm (`review-video`). Mọi mẫu sử dụng kho tài sản [`Channel/visual-assets/`](../visual-assets/README.md) (`< 50 MiB/tệp`, `D-028`).

---

## 1. Bảng Định Tuyến Chọn Chuẩn cho AI (`IF -> USE -> NEVER`)

Đọc bảng này trước khi vẽ, tách nền hoặc khai `scenes.json`:

| Tình huống cảnh (`IF`) | Mẫu & Cấu hình bắt buộc (`USE`) | Điều cấm (`NEVER`) |
| :--- | :--- | :--- |
| Ảnh bảo tàng gốc cần giữ nguyên bối cảnh/ánh sáng thật (lấp viền đen thành `16:9` hoặc ghép đôi `50/50`) | **`BP-01`** (đơn) hoặc **`BP-02` / `BP-03`** (split full-bleed `960×1080`): mở rộng nền bằng AI `image-generator` giữ 100% cổ vật | Không crop cụt đầu/chân/vành; không blur nhòe mép giả; không đóng khung hộp kiểu 1 quanh mỗi ảnh split; không sửa chi tiết cổ vật |
| Cảnh dùng sân khấu bảo tàng chuẩn (`BG-01..08`, `ORN-01..08`, ánh sáng `WEBFX-01..03`) trong `ArtifactHeroShowcase` hoặc `TwoObjectComparison` | **`BP-06..09`** + [`BP-06_to_09_scene-templates.json`](samples/BP-06_to_09_scene-templates.json); tách nền ảnh gốc bằng **`BiRefNet` + `pymatting`** (`BP-10`) | Không dùng flood-fill tay (gây sót hốc quai/bóng kính/bệ vải `BP-04` #5); không dùng AI tạo ảnh vẽ lại hiện vật |
| Đặt cutout trong suốt (`RGBA`) vào `ArchivalPairedPlates` nền chàm tối `BG-03` (`variant: "B3"`) | Bắt buộc **`"frameStyle": "cutout"`** (`ArchivalPairedPlates v1.2.0`, mẫu [`settled_SC-10`](samples/PRO-011_poc/settled_SC-10_VA-31q_sc10_harpist_angles.png)) | Không giữ nền giấy mặc định `#BDB49E` phía sau cutout trên nền tối (`SC-10`) |
| Ảnh tư liệu khổ ngang (`W > H`) đặt vào cột trái/phải của `ArchivalPairedPlates` | Bắt buộc **`"aspect": "wide"`** trên nhánh `left` hoặc `right` tương ứng | Không để khung dọc mặc định tạo 2 dải trống trên/dưới quá cao (`SC-20`) |
| Cảnh bản đồ lịch sử (`HistoricalMap v1.1.0`) | **`BP-05`** + [`BP-05_scene-template.json`](samples/BP-05_remotion-historical-map/BP-05_scene-template.json): render trực tiếp trong `motions`, nét `dark >= 3.35 px`, `dashed >= 3.25 px` + halo, `legendBox y1 <= 0.835`, `source_y: 0.042` | Cấm render bản đồ ra `.mp4` trung gian rồi zoom lại; cấm để `source_y` ở đáy `0.89..1.00` bị thanh tua YouTube che; kiểm trạm gần `title_cartouche` (`SC-21`) |
| Bảng tổng hợp hồ sơ hoặc thẻ kết `end-card` | Toàn màn hình `1920×1080` nền tối đồng bộ hoặc thẻ kết chuẩn `end-card` | Cấm đóng khung tờ giấy trắng/kem giữa viền đen (`BP-04` #4) |

---

## 2. Danh mục Ảnh Chuẩn & Chống Lặp Lỗi (`BP-01` – `BP-10`)

| Mã | Tệp & Mẫu JSON | Áp dụng cho | Tiêu chuẩn bắt buộc |
| :--- | :--- | :--- | :--- |
| **`BP-01`** | [BP-01_16x9-opening-outpaint-hero.png](BP-01_16x9-opening-outpaint-hero.png) | **Mở đầu 16:9 & khung giới thiệu hiện vật đơn giữ nguyên bối cảnh thật** | 1. **Không crop cụt đầu/chân/vành cổ vật** — dùng `image-generator` chỉ nối dài nền studio/bàn, giữ 100% vết rạn, men gốm gốc; **cấm Gaussian blur kéo mép**.<br>2. Bố cục Khung 1 cân đối: cổ vật sạch bên phải (hoặc nửa dưới), nhãn `Source Serif 4` bên trái không đè vật.<br>3. `source_size: 14` (`~25 px`), phụ đề `size: 20` (`~35.6 px`, `bottom: 0.89`). *(Nếu dùng sân khấu `BG-01` + cutout `WEBFX`, chuyển sang `BP-06`.)* |
| **`BP-02`** | [BP-02_16x9-split-outpaint-clean-header.png](BP-02_16x9-split-outpaint-clean-header.png) | **Đối chiếu 50/50 full-bleed (giữ nền thật từng ảnh)** | 1. **Tuyệt đối không đóng khung hộp** quanh từng nửa (`960×1080` tràn viền), mở rộng nền liên tục bằng `image-generator`.<br>2. Thanh chia giữa vàng kim mảnh (`GILT`), top/bottom scrim dịu.<br>3. Nhãn `Source Serif 4` + `eyebrow` vàng kim, **không dùng thước `\|---\|`** khi không đo thực; phụ đề `~35.6 px` + nguồn nhỏ ở chân mỗi nửa. |
| **`BP-03`** | [BP-03_16x9-split-archival-plates-outpaint.png](BP-03_16x9-split-archival-plates-outpaint.png) | **Đối chiếu 50/50 full-bleed khi 2 ảnh lệch tông nền rõ rệt** (`Met 54.169` ↔ `Met 51.93`) | 1. Giữ bố cục tràn viền `960×1080` mỗi nửa, tuyệt đối không đóng hộp.<br>2. Mở rộng đủ bệ đứng/mặt bàn (như toàn bộ bệ vải lanh `Met 51.93`) và kéo mượt dải sáng để không tạo dải đen `#000`. |
| **`BP-04`** | [BP-04_16x9-forbidden-antipatterns.png](BP-04_16x9-forbidden-antipatterns.png) | **Cảnh báo Anti-Patterns (Cấm lặp lại)** | 5 lỗi chặn ngay ở Tầng 6–8:<br>1. Crop cụt đầu/cằm + phụ đề quá cỡ (`~85 px`) che mặt.<br>2. Tem vuông nhỏ + thước `\|---\|` giả + chữ tràn viền.<br>3. Hai nửa split lệch hẳn nền ghép sống `#000`.<br>4. Đóng khung trang giấy kem/trắng giữa viền đen (`"như 1 trang hình ảnh"`).<br>5. Tách nền cutout sót phông xám trong hốc quai/chân (`VA-08`, `VA-05`) — **giải pháp bắt buộc xem `BP-10` (`BiRefNet + pymatting` / `EPIC-024`)**. |
| **`BP-05`** | [EN 16:9](samples/BP-05_remotion-historical-map/BP-05_16x9-remotion-historical-map-en.png) · [VI 16:9](samples/BP-05_remotion-historical-map/BP-05_16x9-remotion-historical-map-vi.png) · [So sánh `v2→v3`](samples/BP-05_remotion-historical-map/BP-05_antipattern-v2-vs-v3.png) · [JSON mẫu](samples/BP-05_remotion-historical-map/BP-05_scene-template.json) | **Bản đồ lịch sử động Remotion (`HistoricalMap v1.1.0`, `footage-clip` + `motions`)** | 1. **Không đặt `source_y` ở đáy (`0.89..1.00`)**: bị thanh tua YouTube nuốt; đặt `source_y: 0.042`, `source_column: [0.39, 0.81]`, đáy `legendBox y1 <= 0.835`.<br>2. **Thoát đụng chữ:** nâng `labelOffset` các trạm 3–4 dòng khỏi cung `r_network`; bật `"tone": "sea"` trên biển tối (`KYUSHU`); đặt watermark vùng/biển ở khoảng nước/bình nguyên thoáng.<br>3. **Ánh sáng & chuyển cảnh:** đồng bộ `endAt`, gán `motifProgressRange`, dùng `"fade": [0.35, 0.0]` khi cắt từ cảnh tối sang vellum sáng. |
| **`BP-06..09`** | [Asset Pack](../visual-assets/README.md) · [JSON mẫu](samples/BP-06_to_09_scene-templates.json) · [Hero `SC-1`](samples/PRO-011_poc/poc_1_sc1_hero.png) · [`C1` So sánh `SC-7`](samples/PRO-011_poc/poc_2_sc7_comparison_c1.png) · [`B1` Tư liệu `SC-19`](samples/PRO-011_poc/poc_3_sc19_archival_b1.png) · [`A3` Niên đại `SC-19`](samples/PRO-011_poc/poc_4_sc19_timeline_a3.png) · Bản chốt `VP-022_en`: [`SC-2`](samples/PRO-011_poc/settled_SC-2_VA-31j_sc2_comp.png) · [`SC-14`](samples/PRO-011_poc/settled_SC-14_VA-31l_sc14_plinth.png) · [`SC-16`](samples/PRO-011_poc/settled_SC-16_VA-31m_sc16_parchment.png) · [`SC-19a`](samples/PRO-011_poc/settled_SC-19_VA-31c_sc19_shosoin.png) · [`SC-19b`](samples/PRO-011_poc/settled_SC-19_VA-31d_sc19_kugo.png) | **4 Remotion template sân khấu (`ArtifactHeroShowcase`, `TwoObjectComparison C1–C3`, `ArchivalPairedPlates B1–B3`, `TimelineEventCard A1–A3`) + `WEBFX-01..03`** *(Đã duyệt `D-174`)* | Dùng chung [`Channel/visual-assets/`](../visual-assets/README.md) (`BG-01..08`, `ORN-01..08`), bảng 8 sắc tố (`#0D0F12`..`#7A1F1F`), phông `Cinzel` (`EN`) / `Source Serif 4 + Be Vietnam Pro` (`VI`):<br>1. `B1` tư liệu giữ `objectFit: contain` để không cắt chi tiết mảnh.<br>2. `C1/C3` đặt cutout sạch dưới spotlight ấm + bóng tiếp đất.<br>3. Chia 3 Theme (`Dark Museum`, `Parchment`, `Architectural/Plinth`) theo nhịp truyện. |
| **`BP-10`** | [`SC-10 cutout`](samples/PRO-011_poc/settled_SC-10_VA-31q_sc10_harpist_angles.png) · [Hero + sub `SC-1`](samples/PRO-011_poc/final_sc1_sub.png) · [Comparison + sub `SC-7`](samples/PRO-011_poc/final_sc7_sub.png) · [JSON mẫu](samples/BP-06_to_09_scene-templates.json) | **4 bài học & giải pháp thực chiến từ `VP-022_en` (`D-174` mục 6–7)** | 1. **Tách nền AI cục bộ (`BiRefNet` + `pymatting`):** Chỉ tạo alpha mask + khử viền, giữ nguyên 100% pixel `RGB` gốc vùng `alpha == 255` để loại bệ vải (`VA-30n`), bóng kính (`VA-30f`, `VA-30b`) và hốc quai kín (`VA-30b`, `VA-30g`).<br>2. **Khớp nền & tỷ lệ (`ArchivalPairedPlates v1.2.0`):** Cutout trên `BG-03` (`SC-10`) dùng `frameStyle: "cutout"`; ảnh ngang (`VA-30q`, `SC-20`) dùng `aspect: "wide"`.<br>3. **Bản đồ vector `HistoricalMap v1.1.0`:** Render trực tiếp SVG `viewBox` zoom (`shapeRendering="geometricPrecision"`), `dark >= 3.35 px`, `dashed >= 3.25 px` + halo; cấm `.mp4` trung gian.<br>4. **Chống đè chữ bản đồ (`SC-4/15/17/21`):** Đáy `legendBox` ở `y1 = 0.835`, chỉnh `labelOffset`/`window` tránh góc `title_cartouche` (đang khóa lint tự động ở `EPIC-025`). |

---

## 3. Thông Số Chữ, Phông & Vùng An Toàn (`EN` · `VI` · `16:9` · `9:16`)

Vì `Theme.reference_width = 1080` trong `tools/vidkit` nhân hệ số `1.778×` khi xuất khung `1920×1080`:

| Định dạng & Kênh | Vai trò chữ (`pack.json`) | Thông số bắt buộc trong `scenes.json` | Kích thước hiển thị thực tế |
| :--- | :--- | :--- | :--- |
| **`16:9` EN (`Objects of Asia`)** | `display: Cinzel[wght].ttf` (`D-174`) · `serif: Source Serif 4` · `sans: Be Vietnam Pro` | `"source_size": 14`, `"subtitle": { "size": 20, "bottom": 0.89 }` | Phụ đề **`~35.6 px`** tại `y ≈ 89%`; dòng nguồn **`~25 px`** |
| **`16:9` VI (`Đọc Cổ Vật`, `D-172`)** | `display: Source Serif 4` + `sans: Be Vietnam Pro` *(tránh `Cinzel` thiếu dấu tiếng Việt chuẩn, `D-174`)* | `"source_size": 14`, `"subtitle": { "size": 20, "bottom": 0.89 }` | Phụ đề **`~35.6 px`**, đủ dấu Unicode; sẽ bổ sung ảnh mẫu sau tập đầu `VP-022_vi` |
| **`9:16` Shorts (`1080×1920`, `D-029`, `03_STYLE_GUIDE.md`)** | `serif: Source Serif 4` · `sans: Be Vietnam Pro` | Phụ đề `size = 48`, đáy **`y = 1460`**, tâm điểm hiện vật `y = 860` | Chừa lề UI Shorts: `top >= 12%`, `bottom >= 28%`, `right >= 15%` |

---

## 4. Tự Kiểm Của AI Trước Khi Dựng Bản `1080p` (Pre-Render Check)

1. `[ ]` Cutout cổ vật tách từ ảnh thật đã sạch bệ trưng bày, bóng kính và lỗ quai/tay kín (`BP-10` #1), không dùng AI tạo ảnh sửa chi tiết hiện vật.
2. `[ ]` Mọi cutout đặt vào `ArchivalPairedPlates` nền tối đều có `"frameStyle": "cutout"`; ảnh ngang đều có `"aspect": "wide"`.
3. `[ ]` Toàn bộ bản đồ dùng trực tiếp Remotion `HistoricalMap v1.1.0` trong `motions` (không file `.mp4` trung gian), `legendBox y1 <= 0.835`, `source_y: 0.042`, không trạm nào chạm `title_cartouche`.
4. `[ ]` `scenes.json` `16:9` đã khai báo `"source_size": 14` và `"subtitle": { "size": 20, "bottom": 0.89 }` (không để mặc định `48` thành `~85 px`).
5. `[ ]` Mọi file asset dùng thêm đều nằm dưới `50 MiB` (`D-028`) và đã có dòng chứng từ nguồn `CC0` / `PD` (`D-113`).
6. `[ ]` Đã chạy `video-build --lint-only` và kiểm khung mẫu tĩnh trước khi dựng toàn bộ video.
