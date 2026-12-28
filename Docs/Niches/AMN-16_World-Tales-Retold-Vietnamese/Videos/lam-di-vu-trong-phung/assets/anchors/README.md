# Bộ Anchor Chính thức — *Làm Đĩ* (`AMN-16`, khóa `2026-12-28`)

> **Nguồn sự thật duy nhất về anchor nhân vật của tập *Làm Đĩ*.** Toàn bộ `12` anchor cũ (`01-huyen-anchor.png..12-huyen-den-do-anchor.png`) đã được gỡ bỏ ngày `2026-12-28`. Khi tạo bất kỳ cảnh phim mới nào, chỉ đính kèm **tối đa `3–4` file** từ danh mục dưới đây.
>
> **Lưu ý Git:** Toàn bộ bộ anchor (`5` master PNG gốc + `refs-huyen-owner/` + `boards/` `20` bảng `4K` + `candidates/` `166` ảnh đã lọc) đều được **lưu trực tiếp trong Git** (mọi file `< 50 MiB` theo `D-028`).

## 1. Master Anchors & Khóa mặt gốc

| File (`assets/anchors/`) | Vai trò | Trạng thái |
| :--- | :--- | :--- |
| `huyen-5-stages-board.png` (`2048×1152` PNG) | **Khóa mặt chính thức Huyền** — ghép từ `5` ảnh gốc chủ dự án gửi (*vừa yếu đuối, vừa thách thức*) | **Owner-approved** |
| `refs-huyen-owner/` (`7` ảnh gốc) | `ref-02` (~16t học trò) · `ref-05` (tân thời/cafe) · `ref-01` (gấm đỏ cưới) · `ref-03` (xanh chàm sa cơ) · `ref-04` (phố đèn đỏ dọc) · `ref-06` (`2000×1125`, **nghiêng profile đèn đỏ**) · `ref-07` (`1920×1080`, **phố đèn đỏ `16:9`**) | **Owner-approved** |
| `ong-phan-cha.png` (`1344×756` PNG) | Ông Phán **`~50t`, vét Tây 3 mảnh, không khăn xếp / gậy / râu** (kèm ảnh phụ say rượu) | **`PASS`** *(thay thế hoàn toàn bản cũ)* |
| `kim.png` (`1344×756` PNG) | Kim **`~38–42t`, không ria / không kính**, đồng hồ vàng tay trái, đã xóa mũ phớt lơ lửng | **`ACCEPT_MINOR`** |
| `tan.png` (`1344×756` PNG) | Tân **`~32–36t`**, vét trắng, nhẫn kim cương **tay trái**, violon *(lưu ý: mặt hơi bảnh so với khóa mặt thường)* | Ứng viên chính |
| `candidate-male-redlight-diary-vest.jpg` (`2000×1125` JPG) | Nam trẻ mặc gile kem, áo sơ mi trắng, cà vạt sẫm, **cầm sổ tay sờn + mũ phớt xám** dưới đèn đỏ *(lưu ý: mặt hơi bảnh so với khóa mặt thường; gộp gile kem/sổ của Tôi với mũ phớt của Quý)* | **Ứng viên — chờ chủ dự án chốt vai (`Tôi` / `Quý` / chỉ tham chiếu sáng)** |
| `huyen-01-identity.png` (`1344×756` PNG) | Turnaround toàn thân & tiến trình tuổi Huyền *(bản trước khi có `7` ảnh mặt `refs-huyen-owner/`)* | Tham chiếu dáng/tỷ lệ |

*(2 ảnh vuông bối cảnh/ánh sáng không lộ mặt do chủ dự án gửi ngày `2026-12-28` đã đưa vào kho mẫu kênh chung **`BP-06`** tại [`../../../../Channel/visual-references/README.md`](../../../../Channel/visual-references/README.md): `style-ref-rainy-hanoi-night-tramway.jpg` và `style-ref-golden-hanoi-courtyard-daylight.jpg`.)*

## 2. Bảng `4K` Reference Board (`boards/`, `20` bảng `3840×2160` PNG)

Chi tiết đầy đủ tại [boards/README.md](boards/README.md). Các bảng chính:
- **Huyền (`7` bảng):** `board-huyen-stage1-school.png`, `board-huyen-stage1b-premodern.png` *(~19–20t chưa tân thời)*, `board-huyen-stage2-modern.png`, `board-huyen-stage3-married.png`, `board-huyen-stage4-fallen.png`, `board-huyen-stage5-redlight.png`, `board-huyen-ending-portraits.png`.
- **Nhân vật phụ đã cắt solo sạch người lạ:** `board-quy.png`, `board-luu.png`, `board-kim-vp905.png`, `board-tan-vp905.png`.
- **Nhân vật phụ khác & đạo cụ:** `board-nguoi-dan-toi.png`, `board-me-huyen.png`, `board-ba-hai-vo-be.png`, `board-ba-am-ba-chu.png`, `board-nguoi-hau.png`, `board-ban-tan-thoi.png`, `board-props-1.png`, `board-props-2.png`.
- **Lưu ý riêng Ông Phán:** `board-ong-phan-legacy-expression-only.png` chỉ dùng tham chiếu thần thái — khóa tuổi/trang phục luôn lấy `ong-phan-cha.png`.

## 3. Thư mục nguồn đã lọc (`candidates/`, `166` file)

Chi tiết tại [candidates/README.md](candidates/README.md) — giữ nguyên ảnh gốc trích từ `VP-905_vi/assets/img/` để dự phòng cắt thêm khi cần.

## 4. Còn thiếu (`4` tấm để phủ kín `100%` `21` cảnh `§1b`)

Prompt sẵn tại [ANCHOR-PROMPTS-V2-2026-12-28.md](../../long/vi/ANCHOR-PROMPTS-V2-2026-12-28.md):
- `huyen-outfits-missing.png` (`#0` — đồ ngủ · xanh ngọc `SC-11` · măng tô đi tàu + va ly `SC-13..15` · áo cánh KS Sài Gòn `SC-14`)
- `ba-hoi-chaperone.png` (`SC-11`, `22` lần nhắc) — mục `#14`
- `chu-khach-san-saigon.png` (`SC-14`, `11` lần nhắc) — mục `#15`
- `sc06-ban-tan-thoi-lineup.png` (`SC-06` — `Paul Sanh`, `Mai Thiên Tố`, `Huỳnh Liên`, `Bích Ngọc`, `giáo sư khiêu vũ`) — mục `#17`
- *(Biến thể nhỏ tùy chọn: Lưu sơ mi trắng thô `SC-07`, Mẹ Huyền áo dài tối mang tay nải `SC-03.01`, Người dẫn sơ mi học trò `SC-02`.)*
