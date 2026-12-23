# BEATS SC40–41 — Làm Đĩ AMN-16 (pilot SC34–43, phần SC40–41)

- Script: `full-redo/05_SCRIPT.md` Cảnh 40 (T164–T166) + Cảnh 41 (T167–T170). Chỉ hình + crop, chưa dựng timeline.
- Ý đồ điện ảnh: **không minh họa lời** — mỗi inset một job thị giác (vật chứng đổi nghĩa, khoảng cách, nắng/bóng, rèm thành tường), tắt tiếng vẫn kể được; cấm pose album/catalog, cấm literal thoại.
- Inset: `SC40-IN01..05`, `SC41-IN01..07`, toàn khung 2048×1152 WebP trong `assets/`. **Mọi lượt gen đều đính refer thật**: master canonical của trang (`PG40.webp`/`PG41.webp`) + anchor Huyền `01-huyen-anchor.png` + style refer `PG19A.webp`; riêng `SC41-IN07` (cả v1 lẫn v2) đính thêm anchor Tân `08-tan-anchor.webp` chỉ cho bàn tay/tay áo vest sau rèm, không lộ mặt.
- Khóa đã áp: Huyền ~23–25, tóc đen xõa dài qua vai, thanh tú, chỉ Huyền đẹp; áo nâu bạc màu con sen, **không đeo trang sức** (vòng/kiềng chỉ là vật trong hộp/khăn/đĩa cân), giày mòn; chủ tiệm/người hầu bình thường; Sài Gòn nắng gắt ↔ bóng râm teal; sơn dầu da mịn sáng hổ phách–teal; sạch chữ/UI/biển hiệu/band; tiền/vé không chữ đọc được.
- Crop: PIL từ master canonical 2048×1152 theo tọa độ % thật trong `CROP-COORDINATES-REAL.md`, **không pad/nén/bóp tỉ lệ** — kích thước giữ nguyên panel thật:
  - `PG40-CR1.webp` = PG40 G1 `[0.00, 0.00, 49.80, 36.63]` → 1020×422 (hộp nữ trang)
  - `PG40-CR2.webp` = PG40 G3 `[0.00, 37.93, 67.09, 71.01]` → 1374×381 (cân + tiền)
  - `PG40-CR3.webp` = PG40 G4 `[67.82, 37.93, 100.00, 100.00]` → 659×715 (Huyền profile, tay ôm ngực)
  - `PG41-CR1.webp` = PG41 G1 `[0.00, 0.00, 51.42, 46.88]` → 1053×540 (ga tàu)
  - `PG41-CR2.webp` = PG41 G4 `[0.00, 49.48, 37.50, 100.00]` → 768×582 (cửa xanh + người hầu)
  - `PG41-CR3.webp` = PG41 G5 `[38.92, 49.39, 100.00, 100.00]` → 1251×583 (toàn cảnh phố + rèm gác hai)
- Review độc lập từng inset theo job + refer (mặt/tóc/trang phục/không trang sức/không literal/không album): vòng 1 **9 PASS, 3 REVISE** → gen lại `-v2` cùng refer, cả 3 đạt PASS; file canonical `SC40-IN03.webp` / `SC41-IN03.webp` / `SC41-IN07.webp` trong `assets/` là bản v2 (bản `-v2` giữ cạnh để đối chiếu, bản v1 fail đã bị ghi đè).

## SC40 — Bán nữ trang (T164–T166) · 3 crop + 5 inset = 8 beat

| # | File | Loại | Job điện ảnh (một dòng) | Cue | Giây gợi ý | Verdict |
|---|---|---|---|---|---:|---|
| 1 | `PG40-CR1.webp` | crop | Hộp hồi môn mở, vàng còn nằm trong nhung đỏ — vật chứng trước khi đổi nghĩa | T164 đầu | 5 | — (master) |
| 2 | `SC40-IN01.webp` | inset | Hộp gần rỗng, vệt lõm trên nhung nơi vòng/kiềng từng nằm; tay Huyền nâng gói khăn ra sáng, mặt profile mờ nhìn xuống hộp — quá khứ chỉ còn dấu lõm | T164 | 5 | **PASS** — đúng mặt/tóc xõa/áo nâu, không trang sức đeo, không literal |
| 3 | `SC40-IN02.webp` | inset | Qua vai chủ tiệm mờ: Huyền nhỏ sau quầy kính, gói khăn chưa mở nằm giữa hai người như biên giới chưa ai bước qua, tủ vàng cháy sau lưng làm áo nâu tối hơn | T165 trước thoại | 5 | **PASS** — khoảng cách giao dịch kể thay câu "tôi bán cả"; minor: ngón tay trên quầy hơi dính nét |
| 4 | `PG40-CR2.webp` | crop | Đĩa cân + xấp tiền + tay chủ tiệm trên mặt quầy gỗ | T165–T166 | 4 | — (master) |
| 5 | `SC40-IN03.webp` (= `-v2`) | inset | Cân vàng lệch chưa yên: đôi vòng trên khăn ở một đĩa, quả cân + tay già ở đĩa kia, Huyền profile thật phía sau nhìn kim cân — cân một đời, không cân vàng | T165 | 6 | **PASS sau REVISE** — v1 fail: phản chiếu mặt thành đầu búp bê nhỏ trong đĩa cân; v2 bỏ phản chiếu, Huyền người thật sau cân. Minor: chỉ thấy đôi vòng, thiếu kiềng |
| 6 | `SC40-IN04.webp` | inset | Đếm lại xấp tiền mỏng lần hai, bên cạnh khăn tay mở phẳng rỗng còn nếp gói — hồi môn thành giấy, khăn trống giữ hình cái giá phải trả | T166 | 5 | **PASS** — tiền không chữ đọc được (chân dung mờ trên tờ tiền); profile/tóc/áo đúng refer |
| 7 | `PG40-CR3.webp` | crop | Huyền profile cúi, tay ôm ngực áo nơi cất tiền | T166 | 4 | — (master; xem Minor) |
| 8 | `SC40-IN05.webp` | inset | Từ trong tiệm tối nhìn ra: Huyền bước từ bóng teal vào vệt nắng phố, bóng dài đổ ngược vào tiệm, không ngoái lại tủ vàng — rời quá khứ, mang cái giá theo người | T166 cuối, cầu sang SC41 | 5 | **PASS** — minor: tay ép ngực áo chưa thật rõ, đọc qua bóng/nắng là chính |

## SC41 — Đường tìm người (T167–T170) · 3 crop + 7 inset = 10 beat

| # | File | Loại | Job điện ảnh (một dòng) | Cue | Giây gợi ý | Verdict |
|---|---|---|---|---|---:|---|
| 1 | `PG41-CR1.webp` | crop | Ga Sài Gòn nắng xiên, Huyền ôm gói vải giữa đám đông | T167 đầu | 5 | — (master) |
| 2 | `SC41-IN01.webp` | inset | Huyền đứng yên nhỏ giữa dòng người chảy ngược xuôi ở ga, tay nắm vé giấy trắng trơn, mắt quét tìm một gương mặt không có ở đó — đến nơi mà không ai đón | T167 | 5 | **PASS** — vé không chữ, đám đông plain, không pose album |
| 3 | `SC41-IN02.webp` | inset | Mép bóng râm teal: người qua đường đã quay lưng bước đi, tay chỉ mơ hồ xuống phố; Huyền ở lại trong bóng, bóng cô vươn ra nắng — thành phố không dừng lại vì cô | T167 | 5 | **PASS** — câu hỏi đã thất bại trước khi nghe thoại |
| 4 | `SC41-IN03.webp` (= `-v2`) | inset | Cận thấp trong phòng trọ: giày vải bệt mòn vẹt, túi vải lộn trái xẹp rỗng, đúng 3 đồng xu + 1 tờ tiền mỏng trên ghế — tiền vơi kể bằng vật, không bằng lời | T167 | 5 | **PASS sau REVISE** — v1 fail: giày có gót, túi còn phồng, tiền vơi không đọc được; v2 giày bệt mòn + túi rỗng + 3 xu rõ. Minor: cổ chân trần |
| 5 | `SC41-IN04.webp` | inset | Toàn cảnh phố nhà trọ cửa chớp khép lặp lại, Huyền nhỏ đi xa vào nắng trưa trắng, bóng ngắn dưới chân, gói vải xẹp — hành trình cạn dần qua nắng/bóng và cửa khép | T167 cuối | 6 | **PASS** — tỉ lệ người/phố kể thời gian đã trôi |
| 6 | `SC41-IN05.webp` | inset | Trước cửa sơn xanh: tay giơ lên khựng cách cửa vài cm chưa gõ, bóng Huyền đổ lớn lên chính cánh cửa, rèm gác hai mờ phía trên — hy vọng treo trước ngưỡng | T168 trước thoại | 5 | **PASS** — không minh họa câu nhắn, chỉ khoảnh khắc chưa gõ |
| 7 | `PG41-CR2.webp` | crop | Cửa xanh hé, người hầu đứng trong bóng nhìn Huyền ngoài nắng | T168–T169 | 4 | — (master) |
| 8 | `SC41-IN06.webp` | inset | Khe cửa hẹp: nửa mặt người hầu plain trong tối teal, tay giữ mép cửa không cho mở thêm; Huyền profile ngoài nắng ngẩng nhìn vào khe — hai thế giới cách nhau mười phân | T169 | 5 | **PASS** — người hầu bình thường, Huyền đẹp duy nhất, tóc xõa dài, không trang sức |
| 9 | `SC41-IN07.webp` (= `-v2`) | inset | **Đỉnh**: góc thấp dọc mặt tiền nhà cao, cửa sổ gác hai chiếm khung, bàn tay áo vest đen (Tân, không mặt) đang giật rèm ren kéo sập thành mặt phẳng tối; Huyền rất nhỏ dưới phố nắng gắt ngẩng lên — một tấm rèm thành bức tường, khoảng cách dọc là chủ thể | T170 | 8–10 hold | **PASS sau REVISE** — v1 fail: góc cao nhìn xuống, rèm chưa sập, tay không đọc được, bóng người trong cửa sổ; v2 tay nắm rèm rõ, Huyền nhỏ dưới nắng, không lộ mặt Tân. Minor: tilt chéo mạnh, rèm đang kéo chưa sập hẳn |
| 10 | `PG41-CR3.webp` | crop | Toàn cảnh lạnh sau đỉnh: phố dài, Huyền nhỏ dưới nhà, rèm gác hai đã khép — hold lặng cho câu kết T170 | T170 cuối | 6 | — (master) |

## Minor còn lại (không chặn pilot, ghi để owner quyết)

- `PG40-CR3` (master canonical): Huyền vẫn đeo bông tai + dây chuyền mảnh — trái khóa "bỏ trang sức" của inset; crop giữ nguyên master, owner quyết dùng hay thay bằng hold `SC40-IN04/IN05`.
- `PG40-CR1` (master): tay đàn ông mở hộp và nữ trang nhiều hơn script (script: một đôi vòng + một kiềng).
- `SC40-IN03` v2 thiếu kiềng trên đĩa cân (chỉ đôi vòng); `SC40-IN04` tờ tiền có chân dung mờ (không chữ/số đọc được); `SC40-IN05` tay ép ngực áo chưa rõ.
- `SC41-IN03` v2 cổ chân trần dưới gấu quần; `SC41-IN07` v2 tilt chéo mạnh và rèm ở trạng thái đang kéo (chưa sập phẳng) — nếu owner muốn rèm sập hẳn thành tường phẳng thì gen v3 riêng tấm này.
- Ba file `-v2` giữ cạnh bản canonical (canonical đã là v2) để đối chiếu vòng review; khi dựng timeline chỉ dùng tên canonical không hậu tố.
