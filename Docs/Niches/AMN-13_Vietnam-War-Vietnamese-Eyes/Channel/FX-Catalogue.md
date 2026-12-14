# Danh mục Hiệu ứng & Màn hình Dùng chung Riêng của Ngách AMN-13

- **Ngách áp dụng:** `AMN-13` — *Where They Stood: Vietnam War* (chỉ dùng cho các video của ngách AMN-13; không làm thay đổi phong cách `label` của `AMN-8` hay các ngách khác).
- **Cấu hình cấp ngách:** [`../pack.json`](../pack.json) (`"card_style": "editorial"`, `"map_style": "dark"`).
- **Quy chuẩn nền:** [`../rules/03_STYLE_GUIDE.md`](../rules/03_STYLE_GUIDE.md) · [`Best-Practice-Visuals/README.md`](Best-Practice-Visuals/README.md) (`BP-01..BP-05`, [D-217](../../../Decisions/D-217_amn13-dark-cinematic-baseline-and-anti-container-principles.md)) · [`Editorial-and-Trust.md`](Editorial-and-Trust.md) · [`tools/vidkit/docs/fx/README.md`](../../../../tools/vidkit/docs/fx/README.md).

---

## 1. Bảng Hiệu ứng & Preset Dùng chung Toàn Kênh (`AMN-13`)

| Mã / Thuộc tính | Tên & Vai trò | Thiết kế thị giác & Âm thanh | Khai báo mẫu trong `scenes.json` |
| :--- | :--- | :--- | :--- |
| **`editorial-title`** (`EditorialTitle`) | **Màn hình mở tập điện ảnh 2.39:1** *(Proposal B — Cinema Letterbox)* | Hai dải letterbox `2.39:1` (`#0A0C10`, `~98px` ở 1080p) kèm đường viền đồng mảnh phía trong, scrim tối tỏa tròn nhẹ giữa khung; nhãn tập màu đồng căn giữa (`WHERE THEY STOOD · EPISODE I`) + gạch đồng ngang, tiêu đề serif `SourceSerif4-Semibold` căn giữa, gạch đồng ngắn và phụ đề xám nhạt. Đi kèm **`SFX-12` (`hit_low`)** ở đầu cảnh mở; `source-tag` đặt trong dải letterbox trên (`y: 0.025`). | `{"fx": "editorial-title", "eyebrow": "WHERE THEY STOOD  ·  EPISODE I", "title": "THE STRATEGIC HAMLET PROGRAM", "subtitle": "1962 – 1963  |  Defense · Local Government · Services", "x": 0.5, "y": 0.5, "size": 70, "span": [0.0, {"say": "..."}]}` |
| **`card_style: "editorial"`** (`EditorialCardPainter`) cho `info-card`, `question-card`, `two-layer-card` | **HUD thông tin chữ nhật mờ không viền** *(Zero-Border Rectangular Scrim)* | Kế thừa tự động từ `pack.json` của AMN-13: bỏ hoàn toàn viền cam và góc bo tròn; dùng **nền chữ nhật tối bán trong suốt** (`rgba(14,17,22,195)`) + vạch đồng `2px` sát mép trên + căn trái font `SourceSerif4` (tiêu đề) & `BeVietnamPro` (nội dung). Đặt `y >= 0.18` khi đi cùng nhãn `source-tag` ở góc trên trái. | `{"fx": "info-card", "column": [0.52, 0.97], "y": 0.18, "size": 29, "lines": [...]}` |
| **`map-journey`** (`MapPlate` · `CH-12`) | **Bản đồ động tự hiểu khi tắt tiếng** | Bắt buộc có animation (`descend_from` hoặc `push`, `tracks`, `zones` sáng) + thẻ `info-card` nêu rõ ý giải thích khi tắt tiếng; đặt `micro-push` `VA-00` làm lớp nền lót khi `map-journey` mở đầu cảnh để tránh rớt đen. | `{"fx": "map-journey", "look": "dark", "descend_from": [...], "window": [...], "zones": [...], "tracks": [...]}` |
| **`source-tag`** (`SourceTag` · `LabelCardStyle`) | **Nhãn xuất xứ tư liệu** | Nền phẳng tối + dải mã loại nguồn (`ARCHIVAL PHOTO`, `ARCHIVAL FILM`, `PENTAGON PAPERS`), đặt góc trên trái (`x: 0.04, y: 0.036`) tách khỏi HUD bên phải. | `{"fx": "source-tag", "category": "photo", "badge": "ARCHIVAL FILM", "text": "...", "x": 0.04, "y": 0.036, "size": 26}` |

---

## 2. Quy tắc dùng lại khi dựng các tập tiếp theo của AMN-13

1. **Mở tập (`SC-3` hoặc cảnh giới thiệu tên tập):** Luôn dùng `editorial-title` trên nền ảnh/phim hiện trường gốc toàn khung + cue **`SFX-12`** (`hit_low`) tại `at: 0.0`; không dùng hộp bo tròn `info-card` làm màn hình tựa tập.
2. **Thẻ thông tin, bố cục không hộp & câu hỏi (`info-card`, `question-card`, unified canvas):** Không đóng hộp hiện vật đơn lẻ khi không có nhu cầu phân biệt nguồn/so sánh; ưu tiên canvas thống nhất + *Subject First* theo [`Best-Practice-Visuals/README.md`](Best-Practice-Visuals/README.md) (`BP-05`, [D-217](../../../Decisions/D-217_amn13-dark-cinematic-baseline-and-anti-container-principles.md)). Với HUD chữ/câu hỏi nổi, giữ `"card_style": "editorial"` trong `pack.json` của AMN-13 để các tập mới tự động nhận lớp chữ sạch không viền hộp.
3. **Bản đồ (`map-journey`):** Mọi bản đồ đều phải kiểm 2 điều kiện của [`CH-12`](Editorial-and-Trust.md#17-ch-12--bản-đồ-lịch-sử--tác-chiến-chuẩn-hóa-d-022-d-108): **đọc hiểu được khi tắt tiếng** và **có animation rõ ràng**.
4. **Phim tài liệu gốc (`footage-clip`):** Luôn đặt `"fit": "contain"` để giữ nguyên tỷ lệ gốc (4:3 / ~3:4) trên nền tối, **không crop** ép sang 16:9.
