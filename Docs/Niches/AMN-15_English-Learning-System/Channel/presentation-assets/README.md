# `ZUP-01` Presentation Asset Library (`AMN-15`)

> **Mục tiêu (`Complete Artwork First — Selective Asset Separation`):** Kho **tài nguyên tùy chọn và có chọn lọc (*Optional & Selective Asset Inventory*)** giúp `vidkit` điều khiển những thành phần thực sự cần chuyển động, tách lớp che phủ hoặc đổi chữ động — **không** dùng để phân rã các trang tĩnh hay trang Booklet thành mảnh rời lắp ghép thủ công.
> **Chuẩn chất liệu:** [BP-14](../visual-references/samples/ref-08_rooftop-want-some-company.jpg) (*Rio & Libby rooftop*), `2` sprite test `9/10` (`gemma_tactile_listening.png`, `cap_tactile_listening.png`), và [BP-53](../visual-references/samples/ui-ref-01_organic-scrapbook-summary.jpg) / [BP-54](../visual-references/samples/ui-ref-02_4-template-organic-sheet.jpg).
> **Bảng kiểm Pilot 01 đã tách (`27` assets):** [contact-sheet-pilot01.png](contact-sheet-pilot01.png) · **Hợp đồng máy đọc:** [manifest.json](manifest.json).

## 1. Phân tầng Tài nguyên (`Ưu tiên rõ mục đích` vs `Bổ trợ tùy chọn`)

* **Nhóm ưu tiên có mục đích điều khiển rõ ràng:** Character sprites (`Mode B`), Environment backgrounds, Foreground occlusion layers (`cafe_table_foreground.png`), Dynamic speech/dialogue surfaces (`pl01_dialogue_strip.png`), Brand mastheads (`08_brand_identity/`), Comic motion effects (`vidkit.comic`), Dynamic highlights, và Typography system ([Resources/Fonts](../../../../../Resources/Fonts/README.md): `Kalam Bold`, `Caveat`, `Nunito Sans`, `Fraunces`).
* **Nhóm bổ trợ tùy chọn (không bắt buộc ghép vào mọi màn hình):** Giấy xé (`01_paper_surfaces/`), khung Polaroid / thẻ lịch / washi tape (`02_scrapbook_components/`), icon (`04_illustrated_icons/`), họa tiết nhân vật (`05_character_kits/`). Chỉ dùng khi màn hình chọn `Approach B` hoặc `Approach C` trong [Shared-Presentation-Design-System.md §9](../Shared-Presentation-Design-System.md#9-rà-soát-phương-thức-sản-xuất-approach-abc-cho-wave-1--wave-2).

| Mã nhóm | Thư mục | Nội dung | Trạng thái `Pilot 01` |
| :--- | :--- | :--- | :--- |
| `01` | `01_paper_surfaces/` | Giấy xé ngang/trung bình (`paper_cream_strip_wide/medium.png`) | Đã tách (`2` file) |
| `02` | `02_scrapbook_components/` | Khung `Polaroid` rỗng lòng (`polaroid_frame_blank.png`), thẻ lịch `Before/After` | Đã tách (`3` file) |
| `03` | `03_typography_lettering/` | Bộ `4` font chính thức tại [Resources/Fonts](../../../../../Resources/Fonts/README.md) (`Kalam Bold`, `Caveat`, `Nunito Sans`, `Fraunces`) | Đã tải & kiểm chứng |
| `04` | `04_illustrated_icons/` | `8` sticker/icon nét mực tay (*calendar, umbrella, popcorn, coffee, signpost, laptop, headphones, notebook*) | Đã tách (`8` file) |
| `05` | `05_character_kits/` | Bộ họa tiết `gemma/` (`5` file) & `cap/` (`5` file) — chỉ mở rộng `4` nhân vật còn lại khi có tập dùng | Đã tách (`10` file) |
| `06` | `06_comic_dialogue/` | Thanh thoại giấy xé `PL-01` (`pl01_dialogue_strip.png`) | Đã tách (`1` file) |
| `07` | `07_foreground_compositing/` | Lớp bàn café tiền cảnh `PL-01` (`cafe_table_foreground.png`) | Đã tách (`1` file) |
| `08` | `08_brand_identity/` | *The Corner Notebook* & *The Corner Stories* (`2` file) | Đã tách (`2` file) |

## 2. Quy tắc Kỹ thuật cho Mọi Asset
1. **Không nướng chữ động vào ảnh:** Asset trang trí không chứa chữ học tập động (`phrase`, `meaning_en`, `Episode nn`). Chữ cố định chỉ cho phép ở `08_brand_identity`.
2. **Nền trong suốt sạch (`RGBA`):** Ảnh gen từ ChatGPT trên nền trắng `#FFFFFF` phải chạy qua `vidkit video-cutout` + defringe và kiểm bằng **contact sheet** trước khi đưa vào `manifest.json`.
3. **Metadata bắt buộc trong `manifest.json`:** Mỗi asset khai báo `resize_policy` (`contain` | `stretch` | `nine_slice`), `anchor` (`center` | `top_center` | `bottom_center` | ...), và `safe_text_area` (`[x0, y0, x1, y1]` chuẩn hóa `0..1`) khi chứa chữ code.
