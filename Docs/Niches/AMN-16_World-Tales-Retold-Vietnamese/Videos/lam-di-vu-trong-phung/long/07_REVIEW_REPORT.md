# 07 — Báo cáo Phản biện Độc lập (`QG-7`) · *Làm Đĩ* (`AMN-16`) · Spike `SC-01..07` (`16:9`)

> **Tuyên bố độc lập:** Phiên kiểm duyệt chạy trong **ngữ cảnh độc lập** (subagent `research` `54a1970a-21b5-4f48-b0bd-97cddaf4db86`, chỉ đọc — không sửa file). Độc lập về *ngữ cảnh*, **không** độc lập về *mô hình AI*; kiểm khung qua công cụ đọc ảnh (không thay thế xem/nghe `1×` của người thật). **Phán quyết `QG-7` không thay thế `HG-2` của Owner (`Nathan Tran`).**

- **Video / Phạm vi:** *Làm Đĩ* — Vũ Trọng Phụng (`lam-di-vu-trong-phung`) · **Spike nội bộ `SC-01..07` (`T001–T033`, `258,91 s` = `4:18,91`)**
- **Hồ sơ kiểm duyệt:** `Profile B: Long 16:9` (`1920×1080`, `30 fps`, soft `.srt` `D-186`)
- **Ngày kiểm:** `2026-12-22`
- **Quyết định Owner áp dụng cho spike:** `D-07 = soft .srt (D-186)`; chấp nhận `3` lưu ý ảnh nhỏ (`PG03-C` Quý mặc vét tối, `PG01–02` mắt Huyền hơi ướt, `PG05–06` mắt Huyền hơi to) ở trạng thái `Minor / deferred-to-final`.

## A. Kết luận Điều hành

- **Phán quyết Vòng 1 (Hội đồng độc lập):** **`🟡 REVISE`** (`0 Critical`, `4 Major` đồng bộ/dải đáy `DEF-01..04`, `9 Minor`).
- **Tình trạng sau sửa (`2026-12-22`):** `DEF-01`, `DEF-02`, và mô tả `DEF-07` đã được sửa đồng bộ trên `05_SCRIPT.md`, `05b_VOICE_PRODUCTION.md`, `03_DIRECTOR_BLUEPRINT.md`, `GRID-PLAN.md`, `06_COMIC_PAGE_DIRECTION.md`, `06_VISUAL_STORYBOARD.md`; `DEF-04` (đồng nhất dải đáy `PG01/02/03/05/07` vs `PG04/06`) và `DEF-11` (`CR-13` đa dạng hướng lia `establishing`) được xử lý trực tiếp khi dựng `spike_sc01_07`. `DEF-03` (chuẩn hóa `01/02/04` toàn tập + ký `HG-1`) giữ ngoại lệ cho spike nội bộ, hoàn tất trước khi mở `SC-08..64`.
- **Audience-First 7 điểm (`D-233`, không điểm số giả):** `Intent` **PASS** · `Value & Positioning` **PASS** · `Promise–Payoff` *(spike)* **PASS** · `Surface Fit` **REVISE → đang xử lý ở bản dựng (`DEF-04`)** · `Packaging Pair` **PASS (Provisional)** · `Trust / Policy / Niche Voice` **PASS** · `Hypothesis Honesty` **REVISE → `DEF-01` đã sửa, `DEF-03` chờ trước toàn tập**.

## B. Kiểm định Tự động & 3 Chuỗi Cốt lõi

- `check_script_safety.py`: **`OK (0 fail, 0 warn)`** (`INFO SS-04`: `T009`, `T094` ngoài spike, `T182`, `T232`).
- `check_voice_acting.py --profile amn16`: **`OK (0 fail, 0 warn)`** (`64` cảnh, `232` câu, `105` tag = `45.3%`).
- `check_voice_sync.py`: **`OK`** (`§3b=0, §4=232, §4b=0, tagged=105 (45.3%)`).
- `check_stock.py --format long --lang vi`: **`18 codes, 0 missing`** (`16/16` `.mp3` trong `Docs/Resources/Audio/` tồn tại thật).
- `storyboard_html.py --check-previews`: **`7 shots, 0 missing, Rendered frames: 7/7 shots`**.
- **Voice → Timing (`spike_sc01_07_durations.json`):** Khớp **`0,00 s` sai số** (`240,56 s` VO + `18,35 s` nghỉ = **`258,91 s`**).
- **Tuân thủ luật đạo diễn mới:** `7/7` trang `PG01–PG07` đạt `5` câu phân tích cảnh + `Redundancy ban` + `Supplement/Counterpoint/Withhold` + `establishing slide` + `7` điểm mù; `06b` đạt `Audio Redundancy Ban` + `Sonic World-Building`.
- **Kiểm `F-1..F-4` (`7/7` `preview` + `5` master + `v11`):** Đã kiểm đủ `S01..S07`; ghi nhận chi tiết trong Nhật ký Lỗi dưới đây.

## C. Trả lời `5/5` Cảnh báo `craft_signals.py`

- `CR-04` (`S03` `48 s`, `S04` `42 s`): `JUSTIFIED` (`S03` đóng băng `T011` chủ ý rồi tách `3` ô; `S04` cutaway `v11` ở `T019` + `FX-07`).
- `CR-08` (`S01–S07`): `JUSTIFIED` (false positive do parser gom tên thư mục `images/spike-16x9/`).
- `CR-09` (`S01` `25 s`): `JUSTIFIED` (`PG01-EST` `3,60 s` → `PG01-A` → mở `PG01-B` `11,81 s` → `vignette` `16,30 s`).
- `CR-13` (`push` `3/4` = `75%`): `PROBLEM (Minor)` → đổi hướng lia `establishing` khi dựng (`DEF-11`).
- `CR-15` (`S01–S07`): `JUSTIFIED` (cùng false positive gom thư mục `images/`).

## D. Nhật ký Lỗi 6 Trường

| ID | Mức | Vị trí | Cơ chế gốc | Hệ quả | Cách xử lý | Trạng thái |
| :--- | :---: | :--- | :--- | :--- | :--- | :---: |
| `DEF-01` | `Major` | `05_SCRIPT.md:7,35..125`; `05b:48,§4`; `03:18,113` | Sót ref `canh-doc-01..07.webp`, ước lượng `Trọng Nhân`, `.wav` ở `05b §4`, và `D-07` chưa đánh dấu chốt ở `03` | Lệch Single Source of Truth | Cập nhật `spike-16x9` ở `SC-01..07`, `Minh Khôi ~20,8` phút, `.mp3` ở `05b §4`, chốt `D-07` ở `03` | 🟢 Đã sửa |
| `DEF-02` | `Major` | `GRID-PLAN.md`; `06_COMIC_PAGE_DIRECTION.md`; `06_VISUAL_STORYBOARD.md` | Đếm nhầm `19` panel (thật là **`17`**: `2+3+3+3+3+1+2`) và ghi `v11` là *corner overlay* (thật là **full-frame `16:9`**) | Sai manifest / chữ `v11` quá nhỏ nếu thu góc | Sửa thành **`17` panel**; dùng `v11` dạng **cutaway full-frame** (`dz=0.0`, `117,04–129,76 s`) | 🟢 Đã sửa |
| `DEF-03` | `Major` *(toàn tập)* | `01`, `02`, `04`, `03 HG-1` | Thượng nguồn toàn tập chưa chuẩn hóa `F/I/H/U`, `T1–T8`, Beat Sheet 8 cột, chưa ký `HG-1` | Chặn `PASS` cho `SC-08..64` | Ngoại lệ cho spike nội bộ; hoàn tất trước `SC-08..64` | 🟡 Ngoại lệ spike |
| `DEF-04` | `Major` *(dựng)* | `PG01/02/03/05/07` vs `PG04/06` | `5` master có dải đáy cứng (`11–15%`) trong khi `PG04/06` tràn khung (`D-07` soft `.srt`) | Cắt chuyển bị giật dải đen | Xử lý đồng nhất khung `#1A1512` (cắt sạch thanh đáy lệch & căn giữa đồng đều trên `1920×1080`) khi dựng spike; bản final gen không dải đáy | 🟡 Xử lý khi dựng |
| `DEF-05` | `Minor` *(deferred)* | `PG03-C` | Quý mặc vét tối người lớn thay vì sơ mi trắng học sinh | Lệch phục trang tuổi học trò | Owner chấp nhận cho spike; gen lại trước bản phát hành | 🟡 Deferred |
| `DEF-06` | `Minor` *(deferred)* | `PG01-A`, `PG02-A` | Mắt Huyền hơi rớm đỏ/ướt | Hơi chạm mặc định *"mắt khô"* | Owner chấp nhận cho spike; chỉnh bản final | 🟡 Deferred |
| `DEF-07` | `Minor` *(deferred)* | `PG05-A`, `PG06_master` | Mắt Huyền hơi to; `PG06` ánh mắt gần như nhìn thẳng ống kính | Lệch mô tả *"nhìn ra ngoài nhóm"* | Đã sửa mô tả `06_COMIC_PAGE_DIRECTION`; mắt to Owner chấp nhận cho spike | 🟢 Mô tả đã sửa / Deferred ảnh |
| `DEF-08` | `Minor` | `PG04-A` | Nhân đôi quạt xếp (1 cầm tay, 1 trên bàn) | Lỗi AI tinh tế | Xóa quạt thừa ở bản final | 🟡 Deferred |
| `DEF-09` | `Minor` | `PG02-EST`/`A,C`; `PG07-A`/`B` | Ngoại hình/trạng thái cuốn vở đổi nhẹ giữa EST–master và A–B | Hơi giảm nhất quán đạo cụ | Chuẩn hóa mẫu cuốn vở ở bản final | 🟡 Deferred |
| `DEF-10` | `Minor` | `05_SCRIPT` `T029` (`46` tiếng), `T009/032/033` | Câu hơi dài theo ngưỡng sàng `NR-5` (`35` tiếng) | Có thể hụt nhịp khi nghe | `chờ nghe 1× khi dựng` trên file `.mp3` thật | ⚪ Chờ nghe `1×` |
| `DEF-11` | `Minor` | `PG01..05` (`CR-13`) | `3/4` `establishing` dùng `push` | Nhịp camera hơi lặp | Đa dạng `push / pull / pan` khi dựng spike | 🟡 Xử lý khi dựng |
| `DEF-12` | `Minor` | `06_VISUAL_STORYBOARD.md` | Thiếu bảng `"Khớp kịch bản"` từng dòng `T001–T033` | Khó tick QA bản final | Bổ sung khi khóa bản final | 🟡 Deferred |
| `DEF-13` | `Minor` | `05b` `T001..T033` `.mp3` | Take sinh trước commit `4c9559ca` (tiết chế giọng) | Có thể còn câu hơi kịch | `chờ nghe 1× khi dựng`; chỉ re-gen câu lố | ⚪ Chờ nghe `1×` |
