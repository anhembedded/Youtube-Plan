# Image QA Log — `SC01` (Pilot) · *Lão Hạc* (`2026-12-29`)
<!-- SCHEMA: IMAGE_QA_LOG_V1 -->
<!-- REQUIRED: EPISODE, SCENE, REVIEWER_CONTEXT, SOURCE_SPEC, TAKE_DIR, VERDICT -->

- **Tập / Cảnh:** `lao-hac-nam-cao` (`AMN-16`, `long/vi`) · **`SC01` — Cụ Hạc không còn nữa rồi (Pilot)**
- **Nguồn đối chiếu khóa (`1:1`):** [`06_COMIC_PAGE_DIRECTION.md`](06_COMIC_PAGE_DIRECTION.md) + [`subframes/SC01-24.md`](subframes/SC01-24.md) + [`BRIEF-SC01.md`](BRIEF-SC01.md) + [`RETRO-IMAGE-DIRECTION.md`](RETRO-IMAGE-DIRECTION.md) + [`../../assets/anchors/README.md`](../../assets/anchors/README.md)
- **Thư mục take:** `images/sc01-YYYYMMDD/` *(chưa tạo — chờ chủ dự án tạo anchor đợt 1 & gen pilot `4` ảnh `SC01`)*
- **Bối cảnh reviewer:** `Phiên độc lập — KHÔNG phải người/session đã gen lô này`
- **Kết luận lô:** **`CHƯA CHẤM — CHỜ ẢNH TAKE`** · `PASS: 0` · `Minor: 0` · `Major: 0` · `Critical: 0` · **Chờ chủ kênh duyệt cuối:** `Chưa duyệt`

> **Quy tắc chốt:** Mọi `Critical` / `Major` đều **chặn** chưa cho vào `timeline.json`. **`DEF-8` da sần = `REGEN_3REF`** (cấm vá bằng blur/filter/renderer). Khi chấm `SC01` của *Lão Hạc*, soi thêm **`4` khóa đặc thù `RETRO-IMAGE-DIRECTION.md`**: (a) nhà tranh vách đất & cổng tre (không đô thị hóa từ `BP-06`), (b) áo cánh nâu sồng cúc vải + quần lá tọa (không `áo bà ba`/cúc nhựa), (c) không lộ Lão Hạc trong khung hiện tại `SC01`, (d) `[NO-HUMOR ZONE]` nghiêm tĩnh.

## 1. Bảng chấm từng frame (`4` ảnh tạo mới `SC01`)

| # | Frame | Tầng | File take | Mức cao nhất | Mã lỗi (`DEF-1..8`) | Fix route | Ghi chú ngắn (thấy gì ở 100%) | Trạng thái |
| ---: | :--- | :---: | :--- | :---: | :--- | :--- | :--- | :---: |
| 1 | `SC01-KF01a` | `MASTER_KF` *(Hero `2.5D`)* | `SC01-KF01a.png` | `CHỜ` | `—` | `—` | Kiểm FG chén trà bốc khói, cổng tre bật mở, Binh Tư mặt tái, ông giáo khựng lại | `Chờ take` |
| 2 | `SC01-KF02a` | `EDIT_FROM_KF` | `SC01-KF02a.png` | `CHỜ` | `—` | `—` | Kiểm OTS/MCU phản ứng, đúng mặt ông giáo & Binh Tư theo anchor | `Chờ take` |
| 3 | `SC01-KF03a` | `NEW_IMG` | `SC01-KF03a.png` | `CHỜ` | `—` | `—` | Kiểm cận chén trà sành chao sóng + bàn tay 5 ngón mượt matte | `Chờ take` |
| 4 | `SC01-KF04a` | `NEW_IMG` | `SC01-KF04a.png` | `CHỜ` | `—` | `—` | Kiểm góc thu/lia ngược sân vắng nắng sớm lạnh, 0 lộ Lão Hạc | `Chờ take` |

*(Ghi chú: `SC01-KF01b`, `SC01-KF02b`, `SC01-KF03b`, `SC01-KF04b` là `4` nhịp `0 gen` — `VIDKIT_REFRAME` / `HOLD` kế thừa trực tiếp từ `a` tương ứng.)*

## 2. Phiếu sửa `v2+` — `Intent-Lock Diff` & Kiểm hồi quy 2 trục

*(Trống — điền khi có frame cần gen lại `v2+`.)*

## 3. Lỗi từ brief gốc (`BRIEF_FIX` — trả ngược `visual-director`)

| Frame | Lý do `BRIEF_FIX` | Đã sửa tại |
| :--- | :--- | :--- |
| `—` | `—` | `—` |

## 4. Ký nhận chủ kênh (`Owner visual lock`)
- **Duyệt vào `timeline.json`:** `Chưa duyệt`
- **File loại khỏi timeline (giữ trên đĩa, không dùng):** `Chưa có`
