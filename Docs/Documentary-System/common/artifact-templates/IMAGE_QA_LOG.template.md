# Image QA Log — `{SC-xx}` · `{Tên tập}` (`{YYYY-MM-DD}`)
<!-- LAYOUT: SECTIONS — báo cáo chấm độc lập DEF-1..DEF-8 & vòng sửa v2+ -->
<!-- SCHEMA: IMAGE_QA_LOG_V1 -->
<!-- REQUIRED: EPISODE, SCENE, REVIEWER_CONTEXT, SOURCE_SPEC, TAKE_DIR, VERDICT -->

- **Tập / Cảnh:** `{Mã tập}` · `{SC-xx}`
- **Nguồn đối chiếu khóa (`1:1`):** `{06_COMIC_PAGE_DIRECTION.md}` + `{subframes/<lô>.md}` + `{assets/anchors/README.md}` + `{Channel/visual-references/README.md}`
- **Thư mục take:** `{images/scxx-YYYYMMDD/ | link Drive}`
- **Bối cảnh reviewer:** `{Phiên độc lập — KHÔNG phải người/session đã gen lô này (Constitution §1)}`
- **Kết luận lô:** **`{APPROVE PILOT/BATCH | REVISE <N> FRAMES | SYSTEMIC STOP — FIX BRIEF/ANCHOR}`** *(tương ứng `PASS / CONDITIONAL PASS / FAIL`)* · `PASS: {n}` · `Minor: {n}` · `Major: {n}` · `Critical: {n}` · **Chờ chủ kênh duyệt cuối:** `{Có / Đã duyệt YYYY-MM-DD}`

> **Quy tắc chốt:** Mọi `Critical` / `Major` đều **chặn** chưa cho vào `timeline.json`. Lỗi `Minor` ghi nhận trung thực (mặc định giữ nguyên không tốn credit gen lại trừ khi chủ kênh chỉ đạo). **`DEF-8` da sần = `REGEN_3REF`** (cấm vá bằng blur/filter/renderer).

## 1. Bảng chấm từng frame

| # | Frame | Tầng | File take | Mức cao nhất | Mã lỗi (`DEF-1..8`) | Fix route | Ghi chú ngắn (thấy gì ở 100%) | Trạng thái |
| ---: | :--- | :---: | :--- | :---: | :--- | :--- | :--- | :---: |
| 1 | `SCxx-KF01a` | `MASTER_KF` | `SCxx-KF01a.png` | `{PASS \| Minor \| Major \| Critical}` | `{— \| DEF-n}` | `{— \| REGEN_PACKET \| REGEN_3REF \| REGIONAL_INPAINT \| REFRAME_LIMIT \| BRIEF_FIX \| ACCEPT_MINOR}` | {chi tiết cụ thể vị trí lỗi / xác nhận đạt} | `{Chờ owner \| Đã gen lại v2 \| Loại}` |

## 2. Phiếu sửa `v2+` — `Intent-Lock Diff` & Kiểm hồi quy 2 trục

*(Bắt buộc cho **mọi** ảnh gen lại `v2+` trước khi chuyển `image-producer` — cấm sửa mò chỉ từ lời phàn nàn.)*

### `{SCxx-KFyy}` (`v{N}` → `v{N+1}`)
- **Mã lỗi & tuyến sửa:** `{DEF-n}` · **`{REGEN_PACKET | REGEN_3REF | REGIONAL_INPAINT | BRIEF_FIX}`**
- **Kiểm tra ref đính kèm:** `{REGEN_PACKET: KHÔNG đính lại ảnh lỗi/phẳng · REGEN_3REF: ảnh gốc + anchor + style ref}`
- **`KEEP` *(Intent-Lock từ `06` / `subframes/`)*:**
  - `Subtext / Ai nắm quyền:` {...}
  - `Withhold / Eyeline:` {...}
  - `Trang phục / Trạng thái cơ thể:` {...}
  - `Nhịp kề cạnh:` {...}
- **`CHANGE` *(đúng lỗi cần sửa)*:** {mô tả cụ thể `1–2` điểm cần đổi}
- **Chấm lại `v{N+1}` (Dual-Axis Regression Gate):**
  - `Fix Check`: `{Đạt | Chưa đạt — lý do}`
  - `Director-Intent Regression Check (6 trục)`: `{Đạt | Trôi trục X -> chặn Major / REGEN_PACKET}`

## 3. Lỗi từ brief gốc (`BRIEF_FIX` — trả ngược `visual-director`)

| Frame | Lý do `BRIEF_FIX` (vd: áo mơ hồ `"màu nhạt"`, chọn `"A/B"`, thiếu lý do giữ đồ, lệch `06 ↔ subframes`) | Đã sửa tại |
| :--- | :--- | :--- |
| `{SCxx-KFyy}` | {...} | `{file:line}` |

## 4. Ký nhận chủ kênh (`Owner visual lock`)
- **Duyệt vào `timeline.json`:** `{Chưa duyệt | Owner xác nhận ngày YYYY-MM-DD}`
- **File loại khỏi timeline (giữ trên đĩa, không dùng):** `{danh sách hoặc không có}`
