# AMN-16 — `image-producer` (Điểm vào duy nhất)

> **Quy tắc:** Điểm vào duy nhất cho việc chuẩn bị mô tả tạo ảnh, lô pilot/batch được chủ kênh ủy quyền, và kiểm tra chất lượng đầu ra của `AMN-16`.

- **Chuẩn mỹ thuật & thứ tự ưu tiên:** [15_RULE_AMN16_IMAGE_AND_CINEMATIC_PROFILE.md](15_RULE_AMN16_IMAGE_AND_CINEMATIC_PROFILE.md) (da/tay mịn matte tự nhiên; impasto chỉ ở vải, rèm, gỗ, tường, nền; da sần = tạo lại từ đủ `3` ảnh tham chiếu, cấm vá bằng filter/blur).
- **Khóa ảnh nguồn sạch toàn khung:** `16:9` full-bleed sạch, **không** chữ/số/bong bóng/UI/watermark, **không** chừa dải phụ đề đáy *(phần dải phụ đề đáy cũ trong [05_RULE_HINH_ANH_TINH_COMIC_PANEL.md](05_RULE_HINH_ANH_TINH_COMIC_PANEL.md) đã hết hiệu lực)*.
- **Anchor & kiểm tra ngữ cảnh:** nguồn anchor chuẩn duy nhất của từng tập phim nằm tại **`Videos/<video>/assets/anchors/README.md`** (master sheets + bảng **`4K` `boards/`** đã cắt solo sạch người lạ; tối đa **`3–4` ảnh ref/lượt**, **cấm** trỏ về tên cũ `01..12*` đã xóa). Lấy bảng trang phục từng cảnh và khóa `face/hair identity ONLY — DO NOT copy anchor outfit` từ `06_COMIC_PAGE_DIRECTION.md §1a–§1b`.
- **Ví dụ khóa nhân vật (mẫu *Làm Đĩ*, không áp máy móc sang truyện khác):** Huyền *vừa yếu đuối vừa thách thức*, tóc đen dài qua vai đúng tuổi cảnh (gồm cả chặng **`~19–20t` chưa tân thời**), mắt khô mặc định, khóa mặt từ `huyen-5-stages-board.png` / `refs-huyen-owner/`; Kim `~38–42` không ria/không kính (`kim.png`); Tân `~32–36` mặt thường vét trắng nhẫn tay trái; ông phán `~50` vét thẳng (`ong-phan-cha.png`, cấm khăn xếp/gậy); bà ấm áo bà ba đen.
- **Đối chiếu đạt/lỗi bố cục (`BP-05`):** [Channel/visual-references/README.md](../Channel/visual-references/README.md).
- **Tra cứu ý đồ chi tiết (khi cần):** [12_RULE_PROMPT_HINH_Y_DO_DIEN_ANH.md](12_RULE_PROMPT_HINH_Y_DO_DIEN_ANH.md).
