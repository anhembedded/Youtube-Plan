# 15 — AMN-16 Image & Cinematic Presentation Profile (`VP-906`, `BP-05`, `BP-06`)

> **Nguồn sự thật riêng của ngách `AMN-16` (*World Tales Retold in Vietnamese*).** Tài liệu này tách toàn bộ quy tắc đặc thù của `AMN-16` / *Làm Đĩ* ra khỏi bộ quy trình dùng chung. Mọi công đoạn chỉ đọc tài liệu này theo ngách đang chạy, **không** ghi cứng nội dung này vào quy trình toàn cục.

## 1. Thứ tự ưu tiên riêng của `AMN-16` khi tạo & kiểm hình

| Ưu tiên | Nguồn chuẩn | Khóa gì |
| :---: | :--- | :--- |
| **1** | Chỉ đạo mới nhất của Owner trong chat | Phạm vi ủy quyền tạo hình / quyết định ghi đè của chủ dự án |
| **2** | `.agents/rules/image-generation.md` | Cổng ủy quyền, packet nhân vật, giải phẫu `7–7.5` đầu, tỉ lệ, mắt khô, đạo cụ |
| **3** | `.agents/skills/visual-director/references/cinematic-presentation.md` | Chuẩn trình bày **Cinematic Full-Bleed** (**không chừa dải phụ đề đáy** — phụ đề là overlay hậu kỳ), da mịn matte, zoom/grain caps |
| **4** | [12_RULE_PROMPT_HINH_Y_DO_DIEN_ANH.md](12_RULE_PROMPT_HINH_Y_DO_DIEN_ANH.md) | 3 lớp hình điện ảnh, cấm minh họa literal lời thoại, chống đối xứng |
| **5** | [05_RULE_HINH_ANH_TINH_COMIC_PANEL.md](05_RULE_HINH_ANH_TINH_COMIC_PANEL.md) | Ảnh nguồn sạch toàn khung *(mọi ghi chú cũ về dải phụ đề đáy bị thay bởi hàng 3)* |
| **6** | Hồ sơ tập phim (vd *Làm Đĩ*: `06_COMIC_PAGE_DIRECTION.md`, `RETRO-IMAGE-DIRECTION.md`, `subframes/`) | Anchor 3 lớp, costume matrix theo từng cảnh, `[NO-HUMOR ZONE]`, `MASTER_KF`/`SUB` |

## 2. Mỹ thuật & khóa nhận diện đặc thù `AMN-16`

- **Chất liệu chuẩn (`VP-906`, `BP-06`):** sơn dầu lãng mạn, **da và tay mịn, sáng, matte tự nhiên**; impasto chỉ ở vải, rèm, gỗ, tường, mưa, nền. Cấm glossy/doll, cấm beauty-filter nhựa, cấm anime/airbrush. Da sần/đắp vữa = gen lại nguồn với đủ `3` ref (ảnh gốc + anchor đúng nhân vật + style mặt mịn **`BP-06`** `Channel/visual-references/samples/style-ref-*.jpg`), cấm vá bằng filter/blur/renderer.
- **Ví dụ khóa nhân vật của *Làm Đĩ* (xem nguồn chuẩn duy nhất tại `Videos/<video>/assets/anchors/README.md`, không tự áp sang truyện khác):**
  - **Huyền:** *vừa yếu đuối vừa thách thức* (`huyen-5-stages-board.png` + `refs-huyen-owner/`), tóc đen dài qua vai mọi giai đoạn, đúng tuổi cảnh (gồm cả chặng **`~19–20t` chưa tân thời**), mắt khô mặc định (chỉ ướt đúng beat script gọi).
  - **Kim:** trung niên `~38–42`, **không ria, không kính**, mặt bóng rượu, răng hơi vàng (`kim.png`).
  - **Tân:** trung niên `~32–36`, **mặt thường** (vẻ hào hoa đến từ vét trắng, nhẫn kim cương tay trái, thái độ — lưu ý ứng viên `tan.png` hiện tại còn hơi bảnh).
  - **Ông phán (Cha Huyền):** `~50` tuổi, vét thẳng tắp khi đi làm/phòng khách (`ong-phan-cha.png`, cấm dáng `~70` khăn đóng chống gậy).
  - **Bà ấm:** áo bà ba lụa **đen** (cấm áo đỏ của Huyền).
- **Bảng mẫu mỹ thuật kênh (`BP-06`) & đối chiếu bố cục `7` trụ điện ảnh (`BP-05`):** [Channel/visual-references/README.md](../Channel/visual-references/README.md).
- **Chuẩn kiểm tra `AMN-16` tại Layer 7/8:** xem `cinematic-presentation.md §2.1 & §8` (7 trụ điện ảnh, Anti-Stage Gate, `face ≤ 1.06`, `macro ≤ 1.12`, `grain ≤ 0.015`, `0` mưa procedural, grade địa điểm gần trung tính).

## 3. Kim chỉ nam thẩm mỹ ("Pro North-Stars") & 5 điều CẤM cứng

- **Định vị ngách:** *Điện ảnh sơn dầu văn học Việt Nam* — ánh sáng có chiều sâu và chia phe rõ, bố cục kể tâm lý/quyền lực thay vì minh họa chữ.
- **Chuẩn tham chiếu (chỉ lấy ngôn ngữ ánh sáng/góc máy/chất liệu, không sao chép pose):**
  - Mẫu đối chiếu nội bộ đã duyệt: **`BP-06`** (phong cách mỹ thuật kênh) & **`BP-05`** (đặt cạnh nhau bản đạt vs. bản lỗi sân khấu phẳng) tại [Channel/visual-references/README.md](../Channel/visual-references/README.md).
  - Tinh thần thị giác: khung cửa/lớp che chiều sâu kiểu phim điện ảnh nghệ thuật Đông Á + chân dung sơn dầu lãng mạn da mịn matte + hiện thực trang phục/đồ dùng đúng thời đại (vd Hà Nội `1930s`).
- **5 điều CẤM cứng (gặp 1 lỗi là phải sửa mô tả hoặc tạo lại ảnh nguồn):**
  1. **Cấm sân khấu phẳng:** dàn hàng ngang `≥ 3` người cùng mặt phẳng trục X, sáng đều phẳng không chia phe, hoặc nhà cắt đôi kiểu hộp búp bê (*cutaway*).
  2. **Cấm da sần/nhựa:** mặt/tay impasto đắp vữa, mặt búp bê glossy, hoặc filter làm mịn giả.
  3. **Cấm minh họa câu chữ / ảnh catalog:** nhân vật xếp hàng cười trực diện, pose album cưới, khóc lố mặc định.
  4. **Cấm sai trang phục ngữ cảnh:** mặc lễ phục/áo dài ra phố vào cảnh ngủ, vừa thức dậy, làm bếp hoặc ở nhà — nếu giữ đồ cũ qua biến cố phải ghi rõ lý do.
  5. **Cấm chừa dải phụ đề đáy** hoặc chèn chữ/số/UI/watermark trực tiếp trong tranh nguồn (`16:9` full-bleed sạch).
- **3 chốt duyệt nhanh của chủ kênh (không cần chuyên môn đạo diễn):**
  1. *Mỗi ngách 1 lần:* chọn `3–5` khung thích nhất và `2–3` khung ghét nhất lưu tại `Channel/visual-references/`.
  2. *Mỗi video 1 lần:* duyệt lô pilot `5–8` khung đại diện trước khi tạo hàng loạt.
  3. *Test tắt tiếng:* lướt khung không chữ/không tiếng — kiểm tra có nhìn ra ngay *ai nắm quyền, điều gì thay đổi, và điều gì đang được giấu* hay không.

## 4. Áp dụng với các ngách khác
- Quy chuẩn này **chỉ** áp dụng cho `AMN-16`. Khi chạy ngách khác (tài liệu lịch sử `AMN-13`, học tiếng Anh `AMN-15`, kể chuyện bảo tàng `AMN-8`), quy trình đọc `rules/` và `Channel/visual-references/README.md` của ngách đó.
