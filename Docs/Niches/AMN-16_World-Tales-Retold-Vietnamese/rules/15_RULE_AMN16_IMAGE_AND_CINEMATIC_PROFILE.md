# 15 — AMN-16 Image & Cinematic Presentation Profile (`VP-906`, `BP-05`, `BP-06`)

> **Nguồn sự thật riêng của ngách `AMN-16` (*World Tales Retold in Vietnamese*).** Tài liệu này chỉ chứa quy chuẩn thẩm mỹ & điện ảnh chung của **cả ngách `AMN-16`**. Mọi khóa nhân vật, thời đại, đạo cụ và bối cảnh cụ thể của từng tác phẩm **phải** nằm tại thư mục tập phim `Videos/<video>/long/vi/`, **không** ghi cứng vào đây.

## 1. Thứ tự ưu tiên riêng của `AMN-16` khi tạo & kiểm hình

| Ưu tiên | Nguồn chuẩn | Khóa gì |
| :---: | :--- | :--- |
| **1** | Chỉ đạo mới nhất của Owner trong chat | Phạm vi ủy quyền tạo hình / quyết định ghi đè của chủ dự án |
| **2** | `.agents/rules/image-generation.md` | Cổng ủy quyền, packet nhân vật, giải phẫu `7–7.5` đầu, tỉ lệ, mắt khô, đạo cụ |
| **3** | `.agents/skills/visual-director/references/cinematic-presentation.md` | Chuẩn trình bày **Cinematic Full-Bleed** (**không chừa dải phụ đề đáy** — phụ đề là overlay hậu kỳ), da mịn matte, zoom/grain caps |
| **4** | [12_RULE_PROMPT_HINH_Y_DO_DIEN_ANH.md](12_RULE_PROMPT_HINH_Y_DO_DIEN_ANH.md) | 3 lớp hình điện ảnh, cấm minh họa literal lời thoại, chống đối xứng |
| **5** | [05_RULE_HINH_ANH_TINH_COMIC_PANEL.md](05_RULE_HINH_ANH_TINH_COMIC_PANEL.md) | Ảnh nguồn sạch toàn khung *(mọi ghi chú cũ về dải phụ đề đáy bị thay bởi hàng 3)* |
| **6** | Hồ sơ tập phim (`Videos/<video>/long/vi/`: `06_COMIC_PAGE_DIRECTION.md`, `subframes/`, `assets/anchors/README.md`) | Anchor 3 lớp, khóa nhân vật/thời đại/đạo cụ, costume matrix theo từng cảnh, `[NO-HUMOR ZONE]`, `MASTER_KF`/`SUB` |

## 2. Mỹ thuật & khóa nhận diện đặc thù `AMN-16`

- **Chất liệu chuẩn (`VP-906`, `BP-06`):** sơn dầu lãng mạn, **da và tay mịn, sáng, matte tự nhiên**; impasto chỉ ở vải, rèm, gỗ, tường, mưa, nền. Cấm glossy/doll, cấm beauty-filter nhựa, cấm anime/airbrush. Da sần/đắp vữa = gen lại nguồn với đủ `3` ref (ảnh gốc + anchor đúng nhân vật + style mặt mịn **`BP-06`** `Channel/visual-references/samples/style-ref-*.jpg`), cấm vá bằng filter/blur/renderer.
- **Khóa nhân vật, tuổi, trang phục & thời đại riêng từng tác phẩm:** đọc trực tiếp từ `Videos/<video>/assets/anchors/README.md` và `06_COMIC_PAGE_DIRECTION.md §1a–§1b` của **chính tập phim đang chạy** (tuyệt đối không mượn nhân vật, màu áo hay niên đại từ tập khác). Mọi tuyến phụ giữ nét `plain`, không lấn tuyến chính; mắt khô mặc định trừ khi kịch bản tập phim gọi khóc.
- **Bảng mẫu mỹ thuật kênh (`BP-06`) & đối chiếu bố cục `7` trụ điện ảnh (`BP-05`):** [Channel/visual-references/README.md](../Channel/visual-references/README.md).
- **Chuẩn kiểm tra `AMN-16` tại Layer 7/8 (`2026-12-31`, `SC-09 v2`):** xem `cinematic-presentation.md §2.1, §3, §5 & §8` (7 trụ điện ảnh, Anti-Stage Gate, trần zoom `1.14 / 1.04 / 1.06 / 1.20`, gom nhóm cùng file PNG chia dải zoom 1 chiều chống đứng hình/`pull-back` ngược, **hard cut thật 1 frame `Join(0)`**, phối nhịp `dissolve 0.35s ≤ 85%`, **3 trục chiều sâu**: đổi `grade` theo từng không gian/thời gian + `flicker` nguồn thật + hạt mềm `blur_px ≥ 6, strength ≤ 0.55`, `0` mưa procedural, và **`DM&E` `stem-v2`** — Pocket EQ + xuất stem đo theo từng đoạn + worldized LPF sau cửa kín + WAV limiter `−1.8 dBTP`).

## 3. Kim chỉ nam thẩm mỹ ("Pro North-Stars") & 5 điều CẤM cứng

- **Định vị ngách:** *Điện ảnh sơn dầu văn học Việt Nam* — ánh sáng có chiều sâu và chia phe rõ, bố cục kể tâm lý/quyền lực thay vì minh họa chữ.
- **Chuẩn tham chiếu (chỉ lấy ngôn ngữ ánh sáng/góc máy/chất liệu, không sao chép pose):**
  - Mẫu đối chiếu nội bộ đã duyệt: **`BP-06`** (phong cách mỹ thuật kênh) & **`BP-05`** (đặt cạnh nhau bản đạt vs. bản lỗi sân khấu phẳng) tại [Channel/visual-references/README.md](../Channel/visual-references/README.md).
  - Tinh thần thị giác: khung cửa/lớp che chiều sâu kiểu phim điện ảnh nghệ thuật Đông Á + chân dung sơn dầu lãng mạn da mịn matte + hiện thực trang phục/đồ dùng đúng thời đại và văn hóa của **tác phẩm đang làm**.
- **5 điều CẤM cứng (gặp 1 lỗi là phải sửa mô tả hoặc tạo lại ảnh nguồn):**
  1. **Cấm sân khấu phẳng:** dàn hàng ngang `≥ 3` người cùng mặt phẳng trục X, sáng đều phẳng không chia phe, hoặc nhà cắt đôi kiểu hộp búp bê (*cutaway*).
  2. **Cấm da sần/nhựa:** mặt/tay impasto đắp vữa, mặt búp bê glossy, hoặc filter làm mịn giả.
  3. **Cấm minh họa câu chữ / ảnh catalog:** nhân vật xếp hàng cười trực diện, pose album cưới, khóc lố mặc định.
  4. **Cấm sai trang phục ngữ cảnh, ghi áo mơ hồ hoặc thiếu tạo hình nghi lễ:** cấm mặc lễ phục/trang phục ra phố vào cảnh ngủ, vừa thức dậy, làm bếp hoặc ở nhà không lý do; **cấm** ghi nhãn chung chung không màu/kiểu cụ thể (`"áo màu nhạt"`, `"áo thường"`, `"tông sẫm"`, `"A/B"`) và phải tách trang phục khi cảnh qua nhiều ngày/buổi/trong nhà ↔ ra phố; với **dịp đặc biệt/nghi lễ** (cưới, tang, dạ tiệc, tòa…) bắt buộc khóa đủ `6` lớp **`tóc · đội/cài đầu · trang sức · trang điểm · giày · phụ kiện`** đúng văn hóa/thời đại (anchor không khóa cứng kiểu tóc mặc định).
  5. **Cấm chừa dải phụ đề đáy** hoặc chèn chữ/số/UI/watermark trực tiếp trong tranh nguồn (`16:9` full-bleed sạch).
- **3 chốt duyệt nhanh của chủ kênh (không cần chuyên môn đạo diễn):**
  1. *Mỗi ngách 1 lần:* chọn `3–5` khung thích nhất và `2–3` khung ghét nhất lưu tại `Channel/visual-references/`.
  2. *Mỗi video 1 lần:* duyệt lô pilot `5–8` khung đại diện trước khi tạo hàng loạt.
  3. *Test tắt tiếng:* lướt khung không chữ/không tiếng — kiểm tra có nhìn ra ngay *ai nắm quyền, điều gì thay đổi, và điều gì đang được giấu* hay không.

## 4. Áp dụng với các ngách khác
- Quy chuẩn này **chỉ** áp dụng cho `AMN-16`. Khi chạy ngách khác (tài liệu lịch sử `AMN-13`, học tiếng Anh `AMN-15`, kể chuyện bảo tàng `AMN-8`), quy trình đọc `rules/` và `Channel/visual-references/README.md` của ngách đó.
