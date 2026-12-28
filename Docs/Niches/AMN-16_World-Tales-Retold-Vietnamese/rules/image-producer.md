# AMN-16 — `image-producer` (Điểm vào duy nhất)

> **Quy tắc:** Điểm vào duy nhất cho việc chuẩn bị mô tả tạo ảnh, lô pilot/batch được chủ kênh ủy quyền, và kiểm tra chất lượng đầu ra của `AMN-16`.

- **Chuẩn mỹ thuật & thứ tự ưu tiên:** [15_RULE_AMN16_IMAGE_AND_CINEMATIC_PROFILE.md](15_RULE_AMN16_IMAGE_AND_CINEMATIC_PROFILE.md) (da/tay mịn matte tự nhiên; impasto chỉ ở vải, rèm, gỗ, tường, nền; da sần = tạo lại từ đủ `3` ảnh tham chiếu, cấm vá bằng filter/blur).
- **Khóa ảnh nguồn sạch toàn khung:** `16:9` full-bleed sạch, **không** chữ/số/bong bóng/UI/watermark, **không** chừa dải phụ đề đáy *(phần dải phụ đề đáy cũ trong [05_RULE_HINH_ANH_TINH_COMIC_PANEL.md](05_RULE_HINH_ANH_TINH_COMIC_PANEL.md) đã hết hiệu lực)*.
- **Anchor & kiểm tra ngữ cảnh:** nguồn anchor chuẩn duy nhất của từng tập phim nằm tại **`Videos/<video>/assets/anchors/README.md`** (master sheets + bảng **`4K` `boards/`** đã cắt solo sạch người lạ; tối đa **`3–4` ảnh ref/lượt**, **cấm** trỏ về tên cũ `01..12*` đã xóa). Lấy bảng trang phục từng cảnh và khóa `face/hair identity ONLY — DO NOT copy anchor outfit` từ `06_COMIC_PAGE_DIRECTION.md §1a–§1b`.
- **Ví dụ khóa nhân vật (mẫu *Làm Đĩ*, không áp máy móc sang truyện khác):** Huyền *vừa yếu đuối vừa thách thức*, tóc đen dài qua vai đúng tuổi cảnh (gồm cả chặng **`~19–20t` chưa tân thời**), mắt khô mặc định, khóa mặt từ `huyen-5-stages-board.png` / `refs-huyen-owner/`; Kim `~38–42` không ria/không kính (`kim.png`); Tân `~32–36` mặt thường vét trắng nhẫn tay trái; ông phán `~50` vét thẳng (`ong-phan-cha.png`, cấm khăn xếp/gậy); bà ấm áo bà ba đen.
- **Ảnh `STYLE REF` mặc định bắt buộc đính ở Part (1):**
  - `Channel/visual-references/samples/bp05-do-02-nested-frames-zdepth-departure.jpg` *(bảng màu, không khí & cọ nền)*
  - `Channel/visual-references/samples/bp05-do-01-ots-glass-reflection-shoes.jpg` *(da/mặt mịn matte & ánh sáng phản chiếu)*
  - *Tùy chọn theo mood (`BP-06`, chỉ lấy phong cách vẽ/ánh sáng/bảng màu, KHÔNG dùng làm anchor nhân vật, giữ tổng ref `≤ 4` ảnh/lượt):* `style-ref-redlight-interior-male-mood.jpg` *(nội thất đèn đỏ ấm & cọ sơn dầu)* · `style-ref-rainy-hanoi-night-tramway.jpg` *(đêm mưa vàng–xanh lạnh)* · `style-ref-golden-hanoi-courtyard-daylight.jpg` *(nắng vàng ngoại cảnh ngày)* · `ref-06`/`ref-07` *(đèn đỏ `16:9` trong tập Làm Đĩ)*.
  - **Cấm** đính `bp05-dont-*` làm mẫu đẹp; chỉ lấy chất liệu/bảng màu/ánh sáng — **không** copy mặt/áo/bố cục của mẫu.
- **`Master Style Block` (copy thẳng vào Part (1) của mọi prompt `AMN-16`):**
  ```text
  Classical romantic Vietnamese literary oil painting (Indochina fine-art sensibility): smooth, luminous, natural matte painted skin on faces, neck, and hands; rich visible painterly brushwork ONLY on hair edges, fabric folds, wood, walls, foliage, and background; warm muted literary palette (amber-ochre, slate-teal, deep crimson/jade accents); directional soft natural key light with realistic contact shadows. NO crusty impasto stucco on skin, NO glossy plastic/doll sheen, NO anime/chibi eyes, NO digital studio photography look, NO cream comic-book paper, NO text/labels/UI/watermarks.
  ```
- **Đối chiếu đạt/lỗi bố cục (`BP-05`):** [Channel/visual-references/README.md](../Channel/visual-references/README.md).
- **Tra cứu ý đồ chi tiết (khi cần):** [12_RULE_PROMPT_HINH_Y_DO_DIEN_ANH.md](12_RULE_PROMPT_HINH_Y_DO_DIEN_ANH.md).
