# AMN-16 — `image-qa` (Điểm vào duy nhất)

> **Quy tắc:** Điểm vào duy nhất cho vòng kiểm tra độc lập ảnh AI đã tạo của ngách `AMN-16` (*World Tales Retold in Vietnamese*) trước khi đưa vào `timeline.json` hoặc Drive chính.

- **Chuẩn đối chiếu bắt buộc:**
  - Khóa mỹ thuật & 5 điều CẤM cứng (`VP-906`, `BP-05`): [15_RULE_AMN16_IMAGE_AND_CINEMATIC_PROFILE.md](15_RULE_AMN16_IMAGE_AND_CINEMATIC_PROFILE.md).
  - **Mẫu đối chiếu mỹ thuật kênh (`BP-06` → `DEF-8`) & bố cục (`BP-05` → `DEF-7` / Anti-Stage Gate):**
    - **`BP-06` → `DEF-8`** (chất sơn dầu, ánh sáng & da/tay mịn matte): `Channel/visual-references/samples/style-ref-redlight-interior-male-mood.jpg`, `style-ref-rainy-hanoi-night-tramway.jpg`, `style-ref-golden-hanoi-courtyard-daylight.jpg`.
    - **`BP-05` → `DEF-7` / Anti-Stage Gate** (góc máy, chiều sâu Z & `DO`/`DON'T` bố cục): `Channel/visual-references/samples/bp05-do-02-nested-frames-zdepth-departure.jpg`, `bp05-do-01-ots-glass-reflection-shoes.jpg`. Chỉ mục đầy đủ tại [Channel/visual-references/README.md](../Channel/visual-references/README.md).
  - **Anchor đối chiếu duy nhất của tập phim:** **`Videos/<video>/assets/anchors/README.md`** (master sheets + bảng `4K` `boards/` đã cắt solo; **cấm** đối chiếu theo bộ `01..12*` cũ đã xóa).
  - Khóa nhân vật & trang phục theo từng cảnh: lấy trực tiếp từ `06_COMIC_PAGE_DIRECTION.md §1a–§1b` của tập đang làm (không nhớ mang máng).
- **Lỗi đặc thù `AMN-16` phải soi kỹ (`DEF-1..DEF-8`):**
  1. **`DEF-8` Da sần / đắp vữa (`Critical/Major`):** soi `100%` mặt, cổ, tay — sơn dầu lãng mạn `AMN-16` bắt buộc **da/tay mịn matte**, impasto chỉ ở vải/rèm/gỗ/tường/nền. Da sần = **`REGEN_3REF`** (cấm vá bằng filter/blur trong bộ dựng).
  2. **`DEF-1` Sai tuổi & nét nhân vật:** *Làm Đĩ* ví dụ — Huyền *vừa yếu đuối vừa thách thức* (đối chiếu `huyen-5-stages-board.png` / `refs-huyen-owner/`), tóc đen dài qua vai đúng tuổi cảnh (gồm chặng `~19–20t` chưa tân thời, không già/tiều tụy quá mức); Kim `~38–42` không ria/không kính; Tân `~32–36` mặt thường; ông phán `~50` vét thẳng (cấm dáng `~70` khăn đóng chống gậy).
  3. **`DEF-2` Trang phục ngữ cảnh & thời đại `1930s`:** ở nhà áo cánh/bà ba, **cấm** áo dài ra phố lọt vào cảnh ngủ/vừa thức dậy/làm bếp nếu không có lý do; bà ấm áo đen (cấm áo đỏ Huyền); cấm đồ hiện đại (khóa kéo nhựa, đồng hồ điện tử, kính râm hiện đại).
  4. **`DEF-5` & `DEF-6` Gương, vật lý tóc/vải & đạo cụ cặp:** kiểm tóc bay/ướt/khô tự nhiên không xuyên vai, áo/khăn đúng trọng lực & hướng gió; đôi giày, khuyên tai, nhẫn, mũ phớt, sổ nợ, quyển nhật ký — đồng màu/hình trái–phải và liên tục giữa các cảnh (mũ đã rơi không còn trên đầu).
  5. **`DEF-3` & `DEF-7` Tỷ lệ, tay/pose, ánh nhìn & Anti-Stage Gate (`BP-05`):** tỷ lệ người `~7–7.5` đầu, bàn tay/cầm nắm tự nhiên, tư thế không cứng đơ như catalog; ánh nhìn tương tác thật; có góc máy POV, tiền cảnh che, chiều sâu Z và đường dẫn mắt (`A→B→C`); chặn ngay dàn hàng ngang `≥ 3` người cùng trục X, nhà cắt đôi (*cutaway*), sáng đều phẳng, chữ/số/UI/watermark.
- **Quyết định cuối:** mọi ảnh `Critical` hoặc `Major` đều chặn chưa cho vào `timeline.json`; báo lỗi trung thực theo bảng từng file và chuyển lại bước sửa nguồn (hoặc duyệt chốt thẩm mỹ cuối cùng bởi chủ kênh).
