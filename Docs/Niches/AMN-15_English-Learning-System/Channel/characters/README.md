# AMN-15 — Hồ sơ Tài sản Nhân vật & Quy ước Đặt tên (`Channel/characters/`)

Mỗi nhân vật chính (`CHR-01..CHR-06`) có một thư mục riêng theo `id` viết thường dưới `Channel/characters/<id>/`, tách biệt rõ **ảnh riêng từng nhân vật** với **bảng chung nhiều nhân vật** tại [visual-references/cast/](../visual-references/cast/).

---

## Hồ sơ đọc trước khi viết thoại

Đọc mục tương ứng trong [Official Character Bible](../Zodiac-Universe_Character-Bible.md) để lấy mục tiêu, mâu thuẫn, quan hệ và chất hài. Đối chiếu các trường `personality`, `dialogue_voice`, `acting_direction`, `signature_behavior` và `do_not` trong hồ sơ của từng nhân vật có thoại.

- [Gemma](gemma/profile.json) · [Cap](cap/profile.json) · [Rio](rio/profile.json)
- [Leo](leo/profile.json) · [Archer](archer/profile.json) · [Libby](libby/profile.json)

## 1. Cấu trúc Thư mục chuẩn của mỗi Nhân vật (`<id>/`)

| Thư mục / Tệp | Mục đích | Quy ước đặt tên tệp |
| :--- | :--- | :--- |
| `profile.json`, `voice.json`, `signature_fx.json` | Cấu hình nhân vật, giọng ElevenLabs & signature FX cho `vidkit` | Cố định tên JSON ở root của `<id>/` |
| `dossier/` | Ảnh gốc khóa nhận diện (Identity Lock) luôn đính kèm khi gen ảnh mới | `<id>_dossier_<slug>.(jpg\|png)` *(ví dụ `gemma_dossier_main.jpg`, `gemma_dossier_style-profile.jpg`)* |
| `outfits/` | Trang phục đã duyệt theo bối cảnh qua các tập (`FRI-OUT`, `SAT-OUT`…) | `<id>_outfit_<slug>.(jpg\|png)` *(ví dụ `gemma_outfit_sat-out.jpg`)* |
| `sprites/` | Sprite tách nền `RGBA` (`768×1024`) dùng cho `PL-01` & overlay | `(norm_)?<id>_<pose-or-sheet>.(png\|jpg)` *(giữ tên đang bind trong `episode-learning.json`)* |
| `ref_plates/` | Khung hình đơn / biểu cảm cận đẹp trích ra để tham chiếu hoặc tái dùng | `<id>_plate_<slug>.(jpg\|png)` *(ví dụ `cap_plate_deadpan-spare.png`)* |
| `kits/` *(tùy chọn)* | Sticker / đạo cụ scrapbook riêng của nhân vật (bind qua `presentation-assets/manifest.json`) | `<id>_<slug>.png` *(ví dụ `gemma_butterfly.png`, `cap_coffee_ring.png`)* |

- **Quy tắc chung cho `<slug>`:** chỉ dùng chữ thường `a-z`, số `0-9` và dấu gạch nối `-` (kebab-case); **không** khoảng trắng, **không** chữ hoa, **không** ký tự đặc biệt; mỗi tệp `<= 50 MiB` (`D-028`).
- **Tài sản chung nhiều nhân vật:** đặt tại `Channel/visual-references/cast/` theo mẫu `cast_<nn>_<slug>.(png|jpg)` (bảng chiều cao, lineup, turnaround chung).

---

## 2. Chỉ mục Tài sản Hiện có (`CHR-01..CHR-06`)

| ID | Nhân vật | Dossier (`dossier/`) | Sprites (`sprites/`) | Ref Plates (`ref_plates/`) |
| :--- | :--- | :--- | :--- | :--- |
| `CHR-01` | **Gemma** (`gemma/`) | [gemma_dossier_main.jpg](gemma/dossier/gemma_dossier_main.jpg), [gemma_dossier_style-profile.jpg](gemma/dossier/gemma_dossier_style-profile.jpg) | `8` RGBA (`speaking`, `listening`, `surprised_phone`, `tactile_listening`, `norm_gemma_{happy,surprised,thoughtful,worried}`) + `gemma_sheet_2x2.jpg` | [gemma_plate_panic-closeup.png](gemma/ref_plates/gemma_plate_panic-closeup.png) |
| `CHR-02` | **Cap** (`cap/`) | [cap_dossier_main.jpg](cap/dossier/cap_dossier_main.jpg), [cap_dossier_style-profile.jpg](cap/dossier/cap_dossier_style-profile.jpg) | `3` RGBA (`speaking`, `listening`, `tactile_listening`) + `cap_sheet_2x2.jpg` | [cap_plate_deadpan-spare.png](cap/ref_plates/cap_plate_deadpan-spare.png) |
| `CHR-03` | **Rio** (`rio/`) | [rio_dossier_main.jpg](rio/dossier/rio_dossier_main.jpg), [rio_dossier_style-profile.jpg](rio/dossier/rio_dossier_style-profile.jpg) | *Chờ gen (`outfits/` & `sprites/`)* | `.gitkeep` |
| `CHR-04` | **Leo** (`leo/`) | [leo_dossier_main.jpg](leo/dossier/leo_dossier_main.jpg), [leo_dossier_style-profile.jpg](leo/dossier/leo_dossier_style-profile.jpg) | *Chờ gen* | `.gitkeep` |
| `CHR-05` | **Archer** (`archer/`) | [archer_dossier_main.jpg](archer/dossier/archer_dossier_main.jpg), [archer_dossier_style-profile.jpg](archer/dossier/archer_dossier_style-profile.jpg) | *Chờ gen* | `.gitkeep` |
| `CHR-06` | **Libby** (`libby/`) | [libby_dossier_main.jpg](libby/dossier/libby_dossier_main.jpg), [libby_dossier_style-profile.jpg](libby/dossier/libby_dossier_style-profile.jpg) | *Chờ gen* | `.gitkeep` |

---

## 3. Script Kiểm tra Tự động

Chạy kiểm tra quy ước tên file, cấu trúc 4 thư mục, kênh alpha `sprites/*.png` và giới hạn `50 MiB` (`D-028`):

```powershell
python Docs/Niches/AMN-15_English-Learning-System/Channel/characters/check_character_assets.py
```
