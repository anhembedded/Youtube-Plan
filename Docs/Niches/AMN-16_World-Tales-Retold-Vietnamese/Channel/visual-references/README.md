# Kho Tham chiếu Thị giác Chính thức (`AMN-16`: `visual-references/`)

- **Hồ sơ cha:** [`../README.md`](README.md) · **Quy chuẩn hình ảnh:** [`../../Workflow/Production-Standard.md §1`](../../Workflow/Production-Standard.md#1-hình-ảnh-tờ-ghép-8-cảnh) · [Quy tắc tờ ghép 8 cảnh](../../../../Resources/Images/README.md)

| Mã | Hạng mục / Bài học thị giác | Nguồn tham chiếu thực tế | Nguyên tắc khóa áp dụng cho video sau |
| :---: | :--- | :--- | :--- |
| **`BP-01`** | **Tờ ghép 8 cảnh sơn dầu người lớn (`2×4`)** | [`aladdin-hanna-diyab-2026/Image-Prompts.md`](../../Videos/aladdin-hanna-diyab-2026/Image-Prompts.md) · [`ali-baba-forty-thieves-2026/Image-Prompts-9-to-ghep.md`](../../Videos/ali-baba-forty-thieves-2026/Image-Prompts-9-to-ghep.md) · [`D-226`](../../../../Decisions/D-226_amn16-aladdin-video-ai-reenactment-images.md) | 1 tờ = `8` cảnh khác nhau đúng đoạn thoại; cắt riêng từng ô sắc nét (tránh phóng mờ từ ô nhỏ `512×384` trên khung dọc `9:16` như bài học `IL-7/IL-8` của Aladdin); tông sơn dầu trầm, không nét thiếu nhi, không chữ/logo trong tranh. |
| **`BP-02`** | **Chữ trơn `P1`, zoom một chiều & `Altered Content`** | [`aladdin-hanna-diyab-2026/Versions.md`](../../Videos/aladdin-hanna-diyab-2026/Versions.md) (`VP-036_vi` vs `VP-035_vi`) · [`D-228`](../../../../Decisions/D-228_amn16-production-standard.md) | Ưu tiên chữ trơn không hộp nền đen mờ (chống lỗi sọc dọc); tiêu đề chỉ ở hook không chồng phụ đề; zoom chậm một chiều `30fps`; ảnh AI ghi chú `"Minh họa do AI vẽ"`, ảnh bảo tàng giữ nguyên tỷ lệ & ghi bảo tàng/giấy phép. |

*(Mọi mẫu khung hình A/B hoặc tấm mẫu mới được Owner duyệt ở Tầng 6/8 phải được lưu vào `Channel/visual-references/samples/` `< 50 MiB` và ghi tiếp vào bảng `BP-nn` này.)*
