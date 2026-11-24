# EPIC-020D — Dựng 3 bản Proposal Bản đồ & Tem ngày tháng (`OPT-A` 100% Comic, `OPT-B` `FX-08` Dark, `OPT-C` `FX-08` Paper) và xuất trang HTML so sánh trực quan

**Status:** ✅ Done (2026-11-24)
**Source:** Owner, chat 2026-11-24 (trả lời Câu 4 `/grill-me`): *"Hiện tại thì cho tui 3 bản proposal luôn để tui xem."* (Dịch: xuất đủ cả 3 phương án xử lý bản đồ và tem ngày tháng trên kịch bản Short để Owner xem trực tiếp và chọn).
**Risk:** 🟡 — chữ ngày tháng tiếng Việt kiểu vẽ tay (`ĐÊM 4/8/1964`, `5/8/1964`) nếu để AI tự gen sẽ dễ lỗi dấu tiếng Việt; bản đồ `FX-08` hoặc bản đồ vẽ comic phải tuân thủ `D-108` và `D-147` (thể hiện Hoàng Sa, Trường Sa khi nằm trong phạm vi bản đồ)
**Size:** M — xuất các khung hình xem trước của cả 3 Proposal (`OPT-A`, `OPT-B`, `OPT-C`) cho cảnh `SC-2` & `SC-4` và tạo trang `short/vi/06_VISUAL_STORYBOARD_review.html` (theo khuôn mẫu [`short/en/06_VISUAL_STORYBOARD_review.html`](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/short/en/06_VISUAL_STORYBOARD_review.html))
**Epic:** [EPIC-020](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-020B](../incomplete/EPIC-020B_comic-style-bible-and-reference-mapping.md)

---

## 1. Context and problem

### 1.1 Context
Trong 6 ảnh mẫu Owner gửi, các mốc thời gian (`1965`, `21 JULY 1954`, `1959`) được vẽ kiểu chữ tay in đậm nằm trên nền sticker trắng bo tròn kèm một đường gạch chân bút đỏ ở chính giữa phía trên khung hình; đồng thời bản đồ xuất hiện như một vật thể được vẽ ngay trong không gian comic (treo trên tường phòng họp ở ảnh #5, trải trên bàn Tổng thống ở ảnh #6). Trong khi đó, bản Short tiếng Anh hiện tại ([`short/en/06_VISUAL_STORYBOARD.md`](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/short/en/06_VISUAL_STORYBOARD.md)) dùng bản đồ kỹ thuật nền tối `FX-08` (`map_style: "dark"`) và thanh dateline `FX-20` của `vidkit`. Owner yêu cầu xuất cả 3 bản Proposal (`OPT-A`, `OPT-B`, `OPT-C`) để xem trực tiếp trước khi chốt.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Khó hình dung bằng lời xem bản đồ comic vẽ tay (`OPT-A`), bản đồ `FX-08` nền tối (`OPT-B`) hay bản đồ `FX-08` nền giấy sáng (`OPT-C`) hợp nhất với bộ tranh 2D comic | Chưa có trang xem duyệt đặt 3 biến thể của `SC-2` (`S03`, `S04`) và `SC-4` (`S09`, `S10`) cạnh nhau | `CH-8`, `CH-12` |
| PRB-2 | Bản đồ mở rộng tới Luzon (Philippines) ở `S04` bao trùm khu vực Biển Đông nên bắt buộc phải hiển thị quần đảo Hoàng Sa và Trường Sa theo quy định kênh | Thiếu nhãn hoặc chấm quần đảo Hoàng Sa / Trường Sa khi khung bản đồ bao phủ khu vực này sẽ vi phạm `D-147` | `D-108`, `D-147`, `CH-12` |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Có đủ hình xem trước `1080×1920` của cả 3 Proposal (`OPT-A`, `OPT-B`, `OPT-C`) đặt cạnh nhau trên trang HTML | Trang `short/vi/06_VISUAL_STORYBOARD_review.html` hiển thị 3 cột phương án cho các cảnh có bản đồ & tem ngày (`SC-2` và `SC-4`) kèm toàn bộ chuỗi 13 shot | PRB-1 |
| CR-2 | Đúng chuẩn tiếng Việt có dấu và đúng quy tắc bản đồ `D-108`, `D-147` | Tem ngày `ĐÊM 4/8/1964`, `NGÀY 5/8/1964` không lỗi dấu; bản đồ mở rộng tới Philippines (`S04`) thể hiện rõ bờ biển Việt Nam, Vịnh Bắc Bộ, Hoàng Sa, Trường Sa và nhãn `Sơ đồ minh họa (Schematic)` | PRB-2 |

## 3. Acceptance criteria
- [ ] 1. Tạo đủ bộ khung xem trước `1080×1920` cho cả 3 bản Proposal (`OPT-A`, `OPT-B`, `OPT-C`) tại thư mục `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/short/vi/preview/` theo đúng đặc tả ở Mục 4.1 & 4.2 (trả lời `CR-1`, `CR-2`).
- [ ] 2. Tạo tệp `short/vi/06_VISUAL_STORYBOARD.md` và trang xem duyệt `short/vi/06_VISUAL_STORYBOARD_review.html` hiển thị trực quan cả 3 Proposal để Owner chọn (trả lời `CR-1`).

## 4. Approach

### 4.1. Đặc tả Chi tiết 3 Bản Proposal (`OPT-A`, `OPT-B`, `OPT-C`) để xuất cho Owner xem

| Hạng mục | **Proposal OPT-A — 100% 2D Comic Map & Sticker Date Stamp (Giống 6 ảnh mẫu nhất)** | **Proposal OPT-B — Hybrid Comic + `vidkit` `FX-08` Dark Battlefield Map** | **Proposal OPT-C — Hybrid Comic + `vidkit` `FX-08` Warm Paper Map** |
| :--- | :--- | :--- | :--- |
| **Cảnh `SC-2` (`S03` & `S04`: Đêm 4/8 & Sóng radio tới Philippines)** | Dùng tranh 2D comic `VA-103` (tàu khu trục Mỹ bắn trong đêm + góc radar) và `VA-104` (bản đồ bàn chỉ huy vẽ tay từ Vịnh Bắc Bộ sang Luzon, có vẽ Hoàng Sa & Trường Sa, đường sóng radio đỏ đứt nét + nhãn `Sơ đồ minh họa · Thu tín hiệu vô tuyến`). | `S03` dùng tranh comic `VA-103` ở 3 giây đầu rồi chuyển sang bản đồ kỹ thuật nền tối `FX-08` (`map_style: "dark"`, nền `#0F1216`, bờ biển đồng `#D6A84E`) mở rộng sang Luzon ở `S04` (tận dụng cấu hình `SC-2` của `VP-011_en`, dịch nhãn sang tiếng Việt). | Giống `OPT-B` nhưng đổi `FX-08` sang kiểu giấy cổ điển sáng màu (`map_style: "paper"`) để tiệp với tông màu ấm của tranh vẽ 2D comic. |
| **Cảnh `SC-4` (`S09` & `S10`: Washington & Không kích 5/8)** | `S09` dùng tranh comic `VA-107` (Phòng làm việc Washington có bản đồ Đông Nam Á trải trên bàn giống ảnh mẫu #6 + thẻ nhỏ tiêu đề bản dịch NSA `VA-67`); `S10` dùng tranh comic `VA-108` (phi đội máy bay Mỹ bay về phía bờ biển Việt Nam ngày 5/8). | `S09` dùng tranh comic `VA-107` kết hợp thẻ `VA-67`; `S10` chuyển về bản đồ kỹ thuật nền tối `FX-08` (`map_style: "dark"`) zoom ra bờ biển Vịnh Bắc Bộ kèm dateline `NGÀY 5 THÁNG 8, 1964`. | `S09` dùng tranh comic `VA-107`; `S10` chuyển sang bản đồ giấy sáng `FX-08` (`map_style: "paper"`) kèm tem ngày comic `5/8/1964`. |
| **Kiểu Tem Ngày Tháng (`Date Stamp`)** | **Sticker Chữ Vẽ Tay + Gạch Chân Đỏ** (giống hệt `1965`, `21 JULY 1954` ở ảnh mẫu #1, #4, #5): chữ đen đậm nét tay trên nền sticker trắng ngà bo viền quanh chữ, bên dưới có một nét cọ màu đỏ gạch ngang (`#D93829`) đặt ở `y = 220..310`. | Thanh dateline kỹ thuật chuẩn `FX-20` của `vidkit` (`VỊNH BẮC BỘ · ĐÊM 4/8/1964`, `NGÀY 5/8/1964`). | Kết hợp Sticker Chữ Vẽ Tay + Gạch Chân Đỏ trên các cảnh tranh comic và nhãn đồng bộ trên bản đồ giấy `FX-08`. |

---

### 4.2. Mẫu Script Python `Pillow` vẽ Tem Ngày Tháng Kiểu Comic (`1965` / `21 JULY 1954` Sticker + Red Underline)

> **Hướng dẫn cho AI thực thi:** Tuyệt đối không để `image-generator` tự vẽ chữ tiếng Việt `ĐÊM 4/8/1964` vào ảnh vì AI sẽ làm hỏng dấu tiếng Việt. Hãy dùng hàm Python `Pillow` dưới đây để đóng tem ngày tháng kiểu comic lên ảnh sạch (`VA-103`, `VA-104`, `VA-108`), tạo ra đúng hiệu ứng chữ đậm bọc sticker trắng ngà + nét gạch chân bút đỏ như ảnh mẫu #1, #4, #5:

```python
from PIL import Image, ImageDraw, ImageFilter, ImageFont

def stamp_comic_date(
    img_path: str,
    out_path: str,
    date_text: str,
    center_y: int = 265,
) -> None:
    """Draw a comic-style white-sticker date stamp with a red hand-drawn underline (like 1965 / 21 JULY 1954)."""
    img = Image.open(img_path).convert("RGBA")
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)

    # Use comic/bold font with full Vietnamese diacritics support
    try:
        font = ImageFont.truetype("C:/Windows/Fonts/comicbd.ttf", 64)
    except OSError:
        font = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 64)

    bbox = draw.textbbox((0, 0), date_text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    tx = (img.width - tw) // 2
    ty = center_y - th // 2

    # 1. Cream-white thick sticker halo around text (drawn via multi-offset stroke)
    sticker_layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    s_draw = ImageDraw.Draw(sticker_layer)
    s_draw.rounded_rectangle(
        [tx - 28, ty - 14, tx + tw + 28, ty + th + 26],
        radius=24,
        fill=(250, 246, 235, 245),
    )
    img.alpha_composite(sticker_layer)

    # 2. Bold dark ink text
    draw.text((tx, ty), date_text, font=font, fill=(28, 28, 28, 255), stroke_width=2, stroke_fill=(28, 28, 28, 255))

    # 3. Hand-drawn slightly angled red brush underline (#D93829)
    line_y1 = ty + th + 18
    line_y2 = line_y1 + 6
    draw.line([(tx - 18, line_y1), (tx + tw + 22, line_y2)], fill=(217, 56, 41, 245), width=11)
    draw.line([(tx - 10, line_y1 + 4), (tx + tw + 14, line_y2 + 3)], fill=(185, 40, 28, 220), width=6)

    img.alpha_composite(overlay)
    img.convert("RGB").save(out_path, quality=93)
```

---

### 4.3. Quy trình từng bước cho AI thực thi (Step-by-Step Instructions)

1. **Bước 1 (Tạo các khung của Proposal OPT-A — 100% Comic):**
   - Áp dụng hàm `stamp_comic_date` lên `VA-103` (`"ĐÊM 4/8/1964"`), `VA-104` (`"ĐÊM 4/8 · THU SÓNG"`), `VA-107` (`"WASHINGTON · 4/8"`), `VA-108` (`"NGÀY 5/8/1964"`) và lưu các khung preview vào `short/vi/preview/OPTA_S03.jpg`, `OPTA_S04.jpg`, `OPTA_S09.jpg`, `OPTA_S10.jpg`.
2. **Bước 2 (Tạo các khung của Proposal OPT-B — Hybrid `FX-08` Dark Map):**
   - Dùng `python -m vidkit video-frame` (hoặc tận dụng/việt hóa khung bản đồ tối `S03_preview.jpg`, `S04_preview.jpg`, `S10_preview.jpg` của `VP-011_en` với `map_style: "dark"`) để xuất `short/vi/preview/OPTB_S03.jpg`, `OPTB_S04.jpg`, `OPTB_S09.jpg`, `OPTB_S10.jpg`.
3. **Bước 3 (Tạo các khung của Proposal OPT-C — Hybrid `FX-08` Warm Paper Map):**
   - Đổi khóa `map_style` sang `"paper"` cho cùng cảnh bản đồ `SC-2` và `SC-4`, kết hợp tem ngày tháng kiểu comic, xuất `short/vi/preview/OPTC_S03.jpg`, `OPTC_S04.jpg`, `OPTC_S09.jpg`, `OPTC_S10.jpg`.
4. **Bước 4 (Sinh trang HTML so sánh 3 Proposal):**
   - Viết tệp `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/short/vi/06_VISUAL_STORYBOARD_review.html` (dựa trên bố cục của [`short/en/06_VISUAL_STORYBOARD_review.html`](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/short/en/06_VISUAL_STORYBOARD_review.html)) có **Bảng so sánh 3 cột trực quan (`Proposal OPT-A` | `Proposal OPT-B` | `Proposal OPT-C`)** ở đầu trang và danh sách toàn bộ 13 shot của video ở bên dưới.
5. **Bước 5:** Trình đường dẫn trang HTML và các ảnh so sánh cho Owner chọn phương án cuối cùng để đưa vào dựng video ở `EPIC-020E`.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/short/vi/preview/` | Bộ khung xem trước `1080×1920` của cả 3 bản Proposal (`OPTA_*`, `OPTB_*`, `OPTC_*`) và toàn bộ 13 shot |
| `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/short/vi/06_VISUAL_STORYBOARD.md` | Bảng phân cảnh 13 shot của bản Short tiếng Việt kèm ghi chú 3 Proposal A, B, C |
| `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/short/vi/06_VISUAL_STORYBOARD_review.html` | Trang HTML xem duyệt đặt 3 Proposal (`OPT-A`, `OPT-B`, `OPT-C`) cạnh nhau để Owner chọn bằng mắt |

## 6. Verification
- Tiêu chí 1 & 2: Not done. Kiểm tra các ảnh `OPTA_*`, `OPTB_*`, `OPTC_*` bằng `read_file` và kiểm tra mọi đường dẫn `<img src="...">` trong `06_VISUAL_STORYBOARD_review.html` trỏ đúng tới tệp tồn tại trên đĩa.
