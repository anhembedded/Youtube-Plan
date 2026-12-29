# Anchor Index — `{Tên tập phim}` (`{niche}`, `{long/vi | short/vi}`)
<!-- LAYOUT: SECTIONS — nguồn anchor chuẩn duy nhất của tập phim -->
<!-- SCHEMA: EPISODE_ANCHORS_V1 -->
<!-- REQUIRED: EPISODE, STYLE_REFS_PATH, CHAR_ANCHORS_DIR, BUDGET_PER_TURN -->

> **Nguồn sự thật duy nhất về ảnh tham chiếu nhân vật/đạo cụ của tập này.** Mọi công đoạn (`visual-director`, `image-producer`, `image-qa`) chỉ tra ảnh neo tại đây — **cấm** dùng lại tên anchor cũ đã đánh dấu `superseded` hoặc trỏ sang thư mục tập phim khác.

## 1. Tách rõ `3` lớp tham chiếu (KHÔNG trộn vai trò)

| Lớp | Đường dẫn chuẩn | Công dụng | Quy tắc dùng (`≤ 4` ảnh ref / lượt) |
| :--- | :--- | :--- | :--- |
| **A. Mỹ thuật kênh (`STYLE REF`)** | `../../../../Channel/visual-references/README.md` | Chỉ khóa **nét cọ, chất liệu, da mịn/bảng màu & ánh sáng** | **`1` ảnh/lượt** đúng ánh sáng cảnh (**cấm** copy mặt/đồ/đạo cụ của ảnh mẫu) |
| **B. Bố cục / góc máy (`DO/DON'T`)** | `../../../../Channel/visual-references/README.md` | Khóa chiều sâu Z, OTS, occlusion, chia sáng–tối | Tùy chọn **`0–1` ảnh/lượt** khi cần chống bố cục phẳng (**cấm** đính mẫu `DON'T`) |
| **C. Anchor tập phim (`IDENTITY / WARDROBE`)** | Thư mục hiện tại (`assets/anchors/`) | Chỉ khóa **mặt, tuổi, vóc dáng, tỷ lệ & trang phục đặc thù của tập** | Tối đa **`2` ảnh/lượt** *(ở Mode B L2 phải tính cả `sliced tile` trong trần `≤ 4` ảnh ref)*; thêm *`face/hair identity ONLY — DO NOT copy anchor outfit`* nếu đồ anchor khác cảnh |

*(Ngoại lệ: **Anti-Stage Gate** không áp cho bảng anchor/turnaround/wardrobe/ensemble lineup trên nền trung tính.)*

## 2. Master Sheets & Bảng `4K` đã cắt solo (`boards/`)

| # | Nhân vật / Vai | File chuẩn (`PNG` lossless, `< 50 MiB`) | Độ phân giải | Phạm vi / Giai đoạn dùng | Khóa nhận diện & Lưu ý cấm | Trạng thái |
| ---: | :--- | :--- | :---: | :--- | :--- | :---: |
| 1 | `{Nhân vật chính}` | `boards/{board-main}.png` | `3840×2160` | `{các giai đoạn tuổi}` | {đặc điểm mặt/tóc/thần thái cố định; lỗi thường gặp cần tránh} | `{owner-approved \| candidate \| superseded}` |
| 2 | `{Trang phục thiếu}` | `boards/{sheet-outfits}.png` *(hoặc đặt ở gốc `assets/anchors/`)* | `2048×1152` | `{các cảnh bổ sung}` | {kiểu + màu + chất liệu từng bộ} | `{owner-approved \| candidate}` |
| 3 | `{Tuyến phụ}` | `boards/{board-sub}.png` | `2048×1152` | `{các cảnh}` | {plain, không lấn tuyến chính; tuổi & phụ kiện cố định} | `{owner-approved \| candidate}` |

## 3. Ảnh tham chiếu trực tiếp của chủ kênh (`refs-<ten>-owner/`)

| Mã | File | Dùng cho cảnh / giai đoạn | Ghi chú từ chủ kênh | Trạng thái |
| :--- | :--- | :--- | :--- | :---: |
| `ref-01` | `refs-<ten>-owner/{file}.png` | `{tuổi / biểu cảm}` | {nét mặt / khí chất cần giữ} | `{owner-approved}` |

## 4. Bản cũ đã loại (`superseded` — DO NOT USE)

| Tên cũ | Lý do loại | Thay bằng |
| :--- | :--- | :--- |
| `{old-file.png}` | {sai tuổi / sai phong cách / lẫn người lạ} | `{new-file.png}` |

## 5. Tài liệu Prompt Sheet đi kèm
- Prompt tạo/bổ sung anchor sheet (nếu có): `{ANCHOR-PROMPTS-YYYY-MM-DD.md}`
- Kiểm `D-028`: mọi file lưu trong repo phải **`< 50 MiB`**; ưu tiên **`PNG` lossless** cho anchor & bảng ghép trung gian (chỉ nén `WebP q90` cho ảnh cảnh phim giao Drive/`vidkit`).
