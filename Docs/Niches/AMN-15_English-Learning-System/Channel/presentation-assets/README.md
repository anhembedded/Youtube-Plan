# `ZUP-01` Presentation Asset Library (`AMN-15`)

> **Mục tiêu:** Cung cấp các khối lắp ghép mỹ thuật hữu cơ (*Tactile Ink & Print*) để `vidkit` & HTML/Chromium ghép chữ, bố cục, hoạt họa và kiểm lỗi — thay thế hoàn toàn các hộp chữ nhật cứng kiểu slide doanh nghiệp.
> **Chuẩn chất liệu:** [BP-14](../visual-references/samples/ref-08_rooftop-want-some-company.jpg) (*Rio & Libby rooftop*), `2` sprite test `9/10` (`gemma_tactile_listening.png`, `cap_tactile_listening.png`), và [BP-53](../visual-references/samples/ui-ref-01_organic-scrapbook-summary.jpg) / [BP-54](../visual-references/samples/ui-ref-02_4-template-organic-sheet.jpg).
> **Hợp đồng dữ liệu máy đọc:** [manifest.json](manifest.json).

## 1. Tám Nhóm Tài sản Bắt buộc (`8 Categories`)

| Mã nhóm | Thư mục | Nội dung | Phạm vi `Pilot 01` |
| :--- | :--- | :--- | :--- |
| `01` | `01_paper_surfaces/` | Giấy nền lì `#F3E9D9`, giấy kẻ ô vuông *Cap*, giấy xé ngang/dọc, dải giấy tiêu đề | Bắt buộc |
| `02` | `02_scrapbook_components/` | Băng dính `washi tape`, ghim giấy, khung `Polaroid` rỗng, gáy sổ lò xo, thẻ lịch vẽ tay | Bắt buộc |
| `03` | `03_typography_lettering/` | Bộ `4` font chính thức tại [Resources/Fonts](../../../../../Resources/Fonts/README.md) (`Kalam Bold`, `Caveat`, `Nunito Sans`, `Fraunces`) | Đã tải & kiểm chứng |
| `04` | `04_illustrated_icons/` | Sticker/icon nét mực tay (*calendar, umbrella, popcorn, coffee, signpost, laptop, headphones, notebook*) | Bắt buộc |
| `05` | `05_character_kits/` | Bộ họa tiết riêng theo nhân vật (**ưu tiên `gemma/` & `cap/`** cho `Pilot 01`; `4` nhân vật còn lại làm sau) | `Gemma + Cap` |
| `06` | `06_comic_dialogue/` | Bong bóng thoại hữu cơ, thanh thoại giấy xé `PL-01`, vệt bút dạ & gạch chân nét mực | Bắt buộc |
| `07` | `07_foreground_compositing/` | Lớp tiền cảnh che phủ (*Foreground Café Table Occlusion*: bàn gỗ, 2 tách cà phê, bình hoa) | Bắt buộc (`PL-01`) |
| `08` | `08_brand_identity/` | Chữ vẽ tay cố định thương hiệu (*The Corner Notebook*, *The Corner Stories*) sạch nền alpha | Bắt buộc |

## 2. Quy tắc Kỹ thuật cho Mọi Asset
1. **Không nướng chữ động vào ảnh:** Asset trang trí không chứa chữ học tập động (`phrase`, `meaning_en`, `Episode nn`). Chữ cố định chỉ cho phép ở `08_brand_identity`.
2. **Nền trong suốt sạch (`RGBA`):** Ảnh gen từ ChatGPT trên nền trắng `#FFFFFF` phải chạy qua `vidkit video-cutout` + defringe và kiểm bằng **contact sheet** trước khi đưa vào `manifest.json`.
3. **Metadata bắt buộc trong `manifest.json`:** Mỗi asset khai báo `resize_policy` (`contain` | `stretch` | `nine_slice`), `anchor` (`center` | `top_center` | `bottom_center` | ...), và `safe_text_area` (`[x0, y0, x1, y1]` chuẩn hóa `0..1`) khi chứa chữ code.
