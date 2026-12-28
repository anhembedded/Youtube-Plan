# 15 — AMN-16 Image & Cinematic Presentation Profile (`VP-906`, `BP-05`)

> **Nguồn sự thật riêng của ngách `AMN-16` (*World Tales Retold in Vietnamese*).** Tài liệu này tách toàn bộ quy tắc đặc thù của `AMN-16` / *Làm Đĩ* ra khỏi bộ quy trình dùng chung. Mọi công đoạn chỉ đọc tài liệu này theo ngách đang chạy, **không** ghi cứng nội dung này vào quy trình toàn cục.

## 1. Thứ tự ưu tiên riêng của `AMN-16` khi tạo & kiểm hình

| Ưu tiên | Nguồn chuẩn | Khóa gì |
| :---: | :--- | :--- |
| **1** | Chỉ đạo mới nhất của Owner trong chat | Phạm vi ủy quyền tạo hình / quyết định ghi đè của chủ dự án |
| **2** | `.agents/rules/image-generation.md` | Cổng ủy quyền, packet nhân vật, giải phẫu `7–7.5` đầu, tỉ lệ, mắt khô, đạo cụ |
| **3** | `.agents/skills/direct-2d-animation/references/cinematic-presentation.md` | Chuẩn trình bày **Cinematic Full-Bleed** (**không chừa dải phụ đề đáy** — phụ đề là overlay hậu kỳ), da mịn matte, zoom/grain caps |
| **4** | [12_RULE_PROMPT_HINH_Y_DO_DIEN_ANH.md](12_RULE_PROMPT_HINH_Y_DO_DIEN_ANH.md) | 3 lớp hình điện ảnh, cấm minh họa literal lời thoại, chống đối xứng |
| **5** | [05_RULE_HINH_ANH_TINH_COMIC_PANEL.md](05_RULE_HINH_ANH_TINH_COMIC_PANEL.md) | Ảnh nguồn sạch toàn khung *(mọi ghi chú cũ về dải phụ đề đáy bị thay bởi hàng 3)* |
| **6** | Hồ sơ tập phim (vd *Làm Đĩ*: `06_COMIC_PAGE_DIRECTION.md`, `RETRO-IMAGE-DIRECTION.md`, `subframes/`) | Anchor 3 lớp, costume matrix theo từng cảnh, `[NO-HUMOR ZONE]`, `MASTER_KF`/`SUB` |

## 2. Mỹ thuật & khóa nhận diện đặc thù `AMN-16`

- **Chất liệu chuẩn (`VP-906`):** sơn dầu lãng mạn, **da và tay mịn, sáng, matte tự nhiên**; impasto chỉ ở vải, rèm, gỗ, tường, mưa, nền. Cấm glossy/doll, cấm beauty-filter nhựa, cấm anime/airbrush. Da sần/đắp vữa = gen lại nguồn với đủ `3` ref (ảnh gốc + anchor đúng nhân vật + style mặt mịn đã duyệt), cấm vá bằng filter/blur/renderer.
- **Ví dụ khóa nhân vật của *Làm Đĩ* (không tự áp sang truyện khác):**
  - **Huyền:** tóc đen dài qua vai mọi giai đoạn, đẹp thanh tú phẩm giá đúng tuổi cảnh, mắt khô mặc định (chỉ ướt đúng beat script gọi).
  - **Kim:** trung niên `~38–42`, **không ria, không kính**, mặt bóng rượu, răng hơi vàng.
  - **Tân:** trung niên `~32–36`, **mặt thường** (vẻ hào hoa đến từ vét trắng, nhẫn kim cương, thái độ).
  - **Ông phán (Cha Huyền):** `~50` tuổi, vét thẳng tắp khi đi làm/phòng khách (cấm dáng `~70` khăn đóng chống gậy).
  - **Bà ấm:** áo bà ba lụa **đen** (cấm áo đỏ của Huyền).
- **Bảng đối chiếu bố cục & 7 trụ điện ảnh (`BP-05`):** [Channel/visual-references/README.md](../Channel/visual-references/README.md).
- **Chuẩn kiểm tra `AMN-16` tại Layer 7/8:** xem `cinematic-presentation.md §2.1 & §8` (7 trụ điện ảnh, Anti-Stage Gate, `face ≤ 1.06`, `macro ≤ 1.12`, `grain ≤ 0.015`, `0` mưa procedural, grade địa điểm gần trung tính).

## 3. Áp dụng với các ngách khác
- Quy chuẩn này **chỉ** áp dụng cho `AMN-16`. Khi chạy ngách khác (tài liệu lịch sử `AMN-13`, học tiếng Anh `AMN-15`, kể chuyện bảo tàng `AMN-8`), quy trình đọc `rules/` và `Channel/visual-references/README.md` của ngách đó.
