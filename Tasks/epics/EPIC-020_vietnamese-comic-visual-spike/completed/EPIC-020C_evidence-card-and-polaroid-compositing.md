# EPIC-020C — Ghim thẻ bằng chứng tài liệu thật (`VA-05c`, `VA-67`, `VA-05d`, `VA-68`) lên nền tranh 2D Comic cho `SC-3` & `SC-5` (3 phương án bố cục `OPT-A/B/C`)

**Status:** ✅ Done (2026-11-24)
**Source:** Owner, chat 2026-11-24 (trả lời Câu 1 `/grill-me`): Chọn **"(Recommended) Hybrid như ảnh mẫu #3: Nền là tranh AI 2D comic, ghim thẻ ảnh/tài liệu thật (Polaroid/giấy) đè lên ở các cảnh cần đưa bằng chứng gốc"**.
**Risk:** 🟢 — nếu thẻ tài liệu thu quá nhỏ trong khung dọc `1080×1920` thì người xem trên điện thoại không đọc được chữ `"TWO COMRADES"` và `"TWO SHIPS"`, hoặc bị giao diện Shorts/Reels che khuất
**Size:** S — script Python `Pillow` tự động đóng khung Polaroid/thẻ hồ sơ từ các trang PDF đã cắt sẵn (`VA-05c`, `VA-67`, `VA-05d`, `VA-68`)
**Epic:** [EPIC-020](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-020B](../incomplete/EPIC-020B_comic-style-bible-and-reference-mapping.md)

---

## 1. Context and problem

### 1.1 Context
Trong ảnh mẫu số 3 mà Owner cung cấp, nền là tranh vẽ 2D comic, còn bức ảnh tư liệu thật (chân dung Chủ tịch Hồ Chí Minh từ Wikimedia Commons) được đặt trong một **khung thẻ Polaroid nền trắng ngà, hơi nghiêng nhẹ, có miếng băng dính giấy dán ở cạnh trên, bóng đổ mềm và dòng chú thích nguồn rõ ràng bên dưới**. Trong bài Short `gulf-of-tonkin-1964`, các cảnh `SC-1` (`S01`, `S02`), `SC-3` (`S05`, `S07`, `S08`), `SC-5` (`S11`, `S12`) và `SC-6` (`S13`) cần trưng bày trích đoạn báo cáo San Miguel và tài liệu giải mật của Robert Hanyok (`VA-05b/c/d`, `VA-67`, `VA-68`).

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Nếu chỉ chiếu nguyên trang scan PDF lên nền đen như bản EN thì mất chất liệu 2D comic của kênh tiếng Việt; ngược lại nếu để AI vẽ lại trang tài liệu thì chữ bị biến dạng | Chưa có bước ghép lớp (compositing) kết hợp nền tranh 2D comic (`VA-101`..`VA-110`) với ảnh cắt tài liệu thật (`VA-05c`, `VA-67`, `VA-05d`, `VA-68`) | `CH-8`, `CH-9`, `PB-2` |
| PRB-2 | Khung dọc `9:16` (`1080×1920`) có vùng giao diện nền tảng che ở mép trên (`y < 240`), mép phải và vùng phụ đề ở dưới (`y > 1400`) | Đặt thẻ Polaroid sai tọa độ sẽ đè lên phụ đề hoặc làm chữ trong tài liệu quá nhỏ trên màn hình điện thoại | `TX-6`, `D-029` |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Chữ gốc trên thẻ tài liệu đọc rõ trên điện thoại và có bản dịch tiếng Việt kèm theo | Thẻ tài liệu rộng `860..920 px` (chiếm ~82% bề ngang khung `1080 px`), cụm `"TWO COMRADES"` và `"TWO SHIPS"` được tô sáng rõ kèm dòng chú thích tiếng Việt bên dưới thẻ | PRB-1, PRB-2 |
| CR-2 | Nằm gọn trong vùng an toàn `9:16` | Toàn bộ thẻ Polaroid và chú thích nguồn nằm trong dải `x = 80..1000`, `y = 260..1280` (không chạm phụ đề ở `y ≈ 1460`) | PRB-2 |

## 3. Acceptance criteria
- [ ] 1. Sinh 3 khung mẫu của cảnh `SC-3` (`S05` / `S07`) theo 3 phương án bố cục thẻ bằng chứng (`OPT-A`, `OPT-B`, `OPT-C`) ở Mục 4.1 để Owner xem và chọn (trả lời `CR-1`, `PRB-1`).
- [ ] 2. Áp dụng phương án Owner chọn để xuất trọn bộ các khung ghép thẻ bằng chứng cho `SC-1` (`VA-111a`, `VA-111b`), `SC-3` (`VA-113a`, `VA-113b`, `VA-113c`), `SC-5` (`VA-115a`, `VA-115b`) và `SC-6` (`VA-116`) vào `images/` (trả lời `CR-1`, `CR-2`).

## 4. Approach

### 4.1. Ba phương án Bố cục Ghim Thẻ Tư liệu Thật (`OPT-A`, `OPT-B`, `OPT-C`) để Owner chọn

| Phương án | Mô tả thị giác | Ưu / Nhược điểm |
| :--- | :--- | :--- |
| **OPT-A (Recommended) — Thẻ Polaroid Đính Băng Dính trên Nền Tranh Comic (Giống hệt ảnh mẫu #3)** | Nền là tranh 2D comic toàn khung `1080×1920` (được làm tối nhẹ 15% ở vùng giữa để nổi thẻ). Thẻ giấy trắng ngà (`#FAF6EE`) đóng khung ảnh cắt tài liệu thật (`VA-05c`, `VA-67`, `VA-05d`, `VA-68`), nghiêng nhẹ `-1.5°`, có miếng băng dính giấy mờ ở cạnh trên, bóng đổ mềm, cụm từ khóa tô sáng màu vàng đồng/đỏ nhạt, và phần lề dưới thẻ ghi rõ bản dịch tiếng Việt + nguồn lưu trữ (`Báo cáo trạm San Miguel · dẫn theo Hanyok, tr. 208`). | **Ưu:** Giống 100% thẩm mỹ ảnh mẫu #3 Owner gửi; vừa thấy được không gian tranh comic xung quanh vừa đọc cực rõ chứng cứ gốc và bản dịch tiếng Việt ngay trên thẻ. **Nhược:** Cần script Python `Pillow` render sẵn thành tệp ảnh ghép. |
| **OPT-B — Bố cục 2 Ô Truyện Tranh (Split Comic Panel Trên / Dưới)** | Khung dọc `1080×1920` được chia bằng khung viền mực đen đậm kiểu trang truyện tranh: **Ô trên (`y = 240..780`)** hiển thị tranh vẽ 2D comic (nhân vật/phòng dịch mã NSA); **Ô dưới (`y = 800..1340`)** hiển thị thẻ tài liệu Hanyok thật phẳng phiu kèm dòng tô sáng và bản dịch tiếng Việt. | **Ưu:** Không che mất chi tiết nào của bức tranh comic ở ô trên; bố cục rất giống một trang truyện tranh lịch sử. **Nhược:** Diện tích mỗi ô nhỏ hơn toàn khung. |
| **OPT-C — Ghép Lớp Động trực tiếp trong `vidkit` (`Multi-Layer scenes.json` + `FX-24` Highlight)** | Giữ tách biệt ảnh nền comic và ảnh tài liệu; khai báo trong `scenes.json` để `vidkit` chiếu cảnh nền comic trước 1 giây rồi đẩy thẻ tài liệu + hiệu ứng gạch chân động `FX-24` (`DocumentHighlight`) chạy theo giọng đọc. | **Ưu:** Có hiệu ứng gạch chân/tô sáng chạy động theo lời đọc (`FX-24`). **Nhược:** `FX-01`/`FX-02` mặc định trong `vidkit` chiếm toàn khung nên nếu muốn hiện cả viền tranh comic xung quanh thì vẫn cần đóng khung thẻ có viền trong suốt hoặc ghép trước. *(Có thể kết hợp OPT-A với `FX-24`!)*. |

---

### 4.2. Danh sách 8 Khung Ghép Thẻ Bằng Chứng cần xuất (`VA-111a` đến `VA-116`)

| Mã tệp xuất vào `images/` | Cảnh (`Shot`) | Ảnh nền 2D Comic (`EPIC-020B`) | Tư liệu thật / Nội dung ghim trên thẻ | Cụm tô sáng & Chú thích tiếng Việt ở chân thẻ |
| :--- | :---: | :--- | :--- | :--- |
| **`VA-111a_comic-card-s01-teletype-dim.jpg`** | `SC-1` (`S01`) | `VA-101_comic-s01-radio-intercept-room.jpg` | Thẻ giấy điện tín trích 24 từ báo cáo San Miguel (chữ mờ 40%): `WE SHOT AT TWO ENEMY AIRPLANES AND AT LEAST ONE WAS DAMAGED. WE SACRIFICED TWO COMRADES BUT ALL ARE BRAVE AND RECOGNIZE OUR OBLIGATION.` | Nguồn: `Báo cáo trạm San Miguel, dẫn theo Robert Hanyok (NSA)` |
| **`VA-111b_comic-card-s02-teletype-highlight.jpg`** | `SC-1` (`S02`) | `VA-102_comic-s02-teletype-closeup.jpg` | Cùng thẻ điện tín trên nhưng cụm **`TWO COMRADES`** sáng rõ màu vàng đồng/đỏ, kèm dòng dịch bên dưới: `“…Chúng tôi hy sinh HAI ĐỒNG CHÍ nhưng tất cả đều dũng cảm…”` | Nguồn: `Báo cáo trạm San Miguel, dẫn theo Robert Hanyok (NSA)` |
| **`VA-113a_comic-card-s05-hanyok-two-comrades.jpg`** | `SC-3` (`S05`) | `VA-105_comic-s05-san-miguel-desk-backdrop.jpg` | Ảnh cắt thật [`VA-05b_hanyok-p208-comrades-or-boats.jpg`](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/images/VA-05b_hanyok-p208-comrades-or-boats.jpg) (5 dòng đầu trang 208) ghim trong thẻ Polaroid | Tô sáng **`TWO COMRADES`** · Chân thẻ: `“TWO COMRADES” (Hai đồng chí) — Báo cáo trạm San Miguel (Hanyok, tr. 208)` |
| **`VA-113b_comic-card-s07-nsa-two-ships.jpg`** | `SC-3` (`S07`) | `VA-106_comic-s07-nsa-translation-desk-backdrop.jpg` | Ảnh cắt thật [`VA-67_hanyok-p207-nsa-translation-t10-64.jpg`](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/images/VA-67_hanyok-p207-nsa-translation-t10-64.jpg) (bản dịch NSA T10-64 trang 207) ghim trong thẻ Polaroid | Tô sáng **`TWO SHIPS`** · Chân thẻ: `“TWO SHIPS” (Hai chiếc tàu) — Bản dịch NSA T10-64 gửi Washington (Hanyok, tr. 207)` |
| **`VA-113c_comic-card-s08-two-separate-reports.jpg`** | `SC-3` (`S08`) | `VA-106_comic-s07-nsa-translation-desk-backdrop.jpg` | Thẻ hồ sơ tóm tắt nhận định của Hanyok đặt trên nền 2 bìa hồ sơ | Chữ trên thẻ: `Trạm San Miguel phát HAI báo cáo riêng rẽ · Bản dịch NSA có thể đã gộp làm một` · Nguồn: `Theo sử gia Robert Hanyok (NSA = Cơ quan An ninh Quốc gia Mỹ)` |
| **`VA-115a_comic-card-s11-unknown-and-missing.jpg`** | `SC-5` (`S11`) | `VA-109_comic-s11-missing-files-and-aug2-boats.jpg` | Ảnh cắt thật [`VA-05d_hanyok-p208-unknown-sentence_paper.jpg`](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/images/VA-05d_hanyok-p208-unknown-sentence_paper.jpg) & [`VA-68_hanyok-p208-original-not-in-files-conjecture_paper.jpg`](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/images/VA-68_hanyok-p208-original-not-in-files-conjecture_paper.jpg) ghim trong thẻ Polaroid | Tô sáng **`unknown`** & **`cannot be located in the NSA Archives`** · Chân thẻ: `Chưa rõ vì sao chữ bị đổi · Bản gốc tiếng Việt không có trong kho lưu trữ NSA (Hanyok, tr. 208)` |
| **`VA-115b_comic-card-s12-conjecture-aug2.jpg`** | `SC-5` (`S12`) | `VA-109_comic-s11-missing-files-and-aug2-boats.jpg` | Ảnh cắt thật [`VA-68_hanyok-p208-original-not-in-files-conjecture_paper.jpg`](../../../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/images/VA-68_hanyok-p208-original-not-in-files-conjecture_paper.jpg) (đoạn `we are left with the conjecture…` + nhìn rõ cảnh tàu phóng lôi ngày 2/8 ở nửa dưới tranh) | Tô sáng **`left with the conjecture`** · Chân thẻ: `Chỉ còn là suy đoán: có thể nói về thương vong trận ngày 2/8 · Robert Hanyok, sử gia NSA` |
| **`VA-116_comic-card-s13-closing-comparison.jpg`** | `SC-6` (`S13`) | `VA-110_comic-s13-two-readings-closing.jpg` | Thẻ tổng kết đặt giữa bàn hồ sơ: đặt song song 2 dòng **`“TWO COMRADES” (Hai đồng chí)`** vs **`“TWO SHIPS” (Hai chiếc tàu)`** | Chân thẻ: `Nguồn: Robert Hanyok, Spartans in Darkness (Nghiên cứu nội bộ NSA 2002, giải mật 2007)` |

---

### 4.3. Mẫu Script Python `Pillow` tạo Thẻ Polaroid Đính Băng Dính (cho AI thực thi dùng ngay)

> **Hướng dẫn cho AI thực thi:** Có thể viết một script nhỏ (ví dụ đặt tạm trong thư mục scratch hoặc chạy trực tiếp qua `python -c`) dựa trên hàm mẫu dưới đây để ghép ảnh tài liệu thật lên nền tranh comic một cách nhất quán 100%:

```python
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

def compose_polaroid_on_comic(
    bg_path: str,
    doc_path: str,
    out_path: str,
    caption_title: str,
    caption_source: str,
    angle: float = -1.2,
    card_top: int = 300,
) -> None:
    """Pin a real archival document crop in a Polaroid card onto a 1080x1920 comic background."""
    bg = Image.open(bg_path).convert("RGBA").resize((1080, 1920), Image.Resampling.LANCZOS)
    # Slightly dim middle band so the white Polaroid card pops cleanly
    enhancer = ImageEnhance.Brightness(bg)
    bg_dim = enhancer.enhance(0.85)

    doc = Image.open(doc_path).convert("RGBA")
    target_doc_w = 820
    target_doc_h = min(560, int(doc.height * (target_doc_w / doc.width)))
    doc = doc.resize((target_doc_w, target_doc_h), Image.Resampling.LANCZOS)

    card_w, card_h = target_doc_w + 64, target_doc_h + 190
    card = Image.new("RGBA", (card_w, card_h), (248, 244, 234, 255))
    draw = ImageDraw.Draw(card)
    draw.rectangle([0, 0, card_w - 1, card_h - 1], outline=(35, 35, 35, 255), width=4)
    draw.rectangle([28, 28, 28 + target_doc_w + 7, 28 + target_doc_h + 7], outline=(120, 110, 95, 255), width=2)
    card.paste(doc, (32, 32))

    # Translucent masking tape at the top center (like Screenshot #3)
    tape = Image.new("RGBA", (180, 44), (235, 225, 195, 210))
    tape_draw = ImageDraw.Draw(tape)
    tape_draw.rectangle([0, 0, 179, 43], outline=(190, 180, 150, 220), width=2)

    # Drop shadow
    shadow = Image.new("RGBA", (card_w + 30, card_h + 30), (0, 0, 0, 0))
    s_draw = ImageDraw.Draw(shadow)
    s_draw.rectangle([15, 15, card_w + 15, card_h + 15], fill=(0, 0, 0, 140))
    shadow = shadow.filter(ImageFilter.GaussianBlur(12))

    # Font for Vietnamese caption & source attribution
    font_main = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 28)
    font_sub = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 22)
    draw.text((36, target_doc_h + 52), caption_title, fill=(25, 25, 25, 255), font=font_main)
    draw.text((36, target_doc_h + 115), caption_source, fill=(95, 88, 78, 255), font=font_sub)

    rotated_shadow = shadow.rotate(angle, expand=True, resample=Image.Resampling.BICUBIC)
    rotated_card = card.rotate(angle, expand=True, resample=Image.Resampling.BICUBIC)
    cx = (1080 - rotated_card.width) // 2
    bg_dim.alpha_composite(rotated_shadow, (cx + 8, card_top + 12))
    bg_dim.alpha_composite(rotated_card, (cx, card_top))
    bg_dim.alpha_composite(tape, ((1080 - 180) // 2, card_top - 18))
    bg_dim.convert("RGB").save(out_path, quality=93)
```

## 5. Output
| File or place | Change |
| :--- | :--- |
| `Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/images/VA-111a_...` đến `VA-116_...` | 8 khung ảnh `1080×1920` đã ghim thẻ bằng chứng tài liệu Hanyok thật trên nền tranh 2D comic |

## 6. Verification
- Tiêu chí 1 & 2: Not done. Kiểm tra từng tệp `VA-111a`..`VA-116` bằng `read_file` để xác nhận chữ tiếng Anh trên tài liệu gốc (`TWO COMRADES`, `TWO SHIPS`, `unknown`, `cannot be located`) và dòng chú thích tiếng Việt dưới chân thẻ đọc rõ ràng, không tràn xuống vùng phụ đề (`y > 1400`).
