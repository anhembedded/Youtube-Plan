# 03 — Bản Thiết kế Đạo diễn (Director Blueprint)

<!-- SCHEMA: DIRECTORS_BLUEPRINT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** When Weekend Plans Fall Through (`pilot01-weekend-plans`)
- **Định dạng:** Bản ngắn 9:16 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Đạo diễn (`ACTIVE_DIRECTING_PROFILE`):** `Profile A: Short 9:16`
- **Ngách:** AMN-15_English-Learning-System
- **Ngày lập:** 2026-12-03 <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-3` / 🔴 `HG-1`
- **Trạng thái:** 🟢 Owner đã duyệt (HG-1)

## 1. Tuyên ngôn Đạo diễn & Tính khả thi

- **Trải nghiệm chủ đạo:** Bản Short `9:16` (`~25–32s`, `1080×1920 @ 24 fps`, độc lập `100%`) trích tương phản sắc nét nhất của tập Pilot 01: cú lật kèo lúc `17:55` giữa `Gemma` (đã diện đồ sẵn sàng đi chơi) và `Cap` (*"Something came up — Can we take a rain check?"*) kèm Foley SFX tin nhắn + tiếng thở dài + lịch dời sang sáng thứ Bảy.
- **Điều kiện đầu vào:** `01_EDITORIAL_DIRECTION v1.0`, `02_SOURCE_DOSSIER v1.0` (`F-01`, `F-03`, `I-01`, `SF-02`).
- **Ràng buộc định dạng & ngách:** `CH-1..CH-6`, `0` lời dẫn Việt, `0` hiệu ứng đè cụm mục tiêu, cắt gọn từ bộ Master Frame của tập dài để không đội công sức (`R-42`).
- **Phụ thuộc trọng yếu:** Owner duyệt `HG-1` & khóa `VA-04` (Foley SFX `CC0`) trước `HG-2`.

## 2. Trục Nội dung & Điểm tựa

| Trục áp dụng | Điểm tựa cụ thể | Quan hệ với câu chuyện và mã bằng chứng |
| :--- | :--- | :--- |
| `Show, Don't Explain` (`CH-3`) | Tin nhắn hủy hẹn lúc `17:55` & lời hẹn lại thứ Bảy (`CK-03`, `CK-04`) | Cô đọng `2` cụm cốt lõi vào `1` cú lật tâm trạng `25–32s` (`F-01`, `F-03`, `SF-02`) |

**`[HUM-SCHEMA]`:** `Gemma` (`Jessica`) & `Cap` (`Mark`) theo `Character Consistency Bible v1.1` (`VA-01`).

## 3. Sáu Module Đạo diễn

### Module 1 — Hướng Sáng tạo, Narrative Engine & Lời hứa Người xem
- **Hướng sáng tạo & trình tự khám phá:** `0–3s` hook thị giác ngay cảnh `Gemma` soi gương bấm đồng hồ `17:55` → `BUZZ!` tin nhắn đến → tương phản mặt căng thẳng của `Cap` bên laptop (`F-03`) → gợi ý lịch dời sang *Sat 10AM* (`F-01`, `SF-02`) → payoff hài ngắn.
- **Hai engine & payoff:** **Knowledge:** hiểu cách từ chối/dời hẹn lịch sự (`Something came up` + `take a rain check`). **Entertainment:** cú tụt năng lượng đột ngột của `Gemma` và cái thở phào khi thấy lịch mới.

### Module 2 — Trải nghiệm, Packaging-to-Opening Bridge & Nhịp
- **Packaging và cửa mở:** Khớp **Phương án B** (`Can We Take a Rain Check? (Real English)`), `0–3s` mở bằng cảnh `Gemma` hào hứng + âm thanh khóa cửa/tin nhắn.
- **Nhịp & kết:** Độc lập `100%` (`AX-6`), kết gọn sau cú twist tin nhắn thứ Bảy, không dài dòng.

### Module 3 — Trình tự Thông tin, Khả năng hiểu & Tiến triển

| Chặng | Người xem học gì | Giá trị & cảm xúc | Bằng chứng |
| :--- | :--- | :--- | :--- |
| **0–12s (Hook & Disruption)** | `Something came up` khi thấy màn hình lỗi của `Cap` lúc `17:55` | Háo hức → Tụt mood tức thì | `F-03` |
| **12–28s (Payoff & Cue)** | `Can we take a rain check?` + sticker lịch *Sat 10AM* + café | Ngỡ tưởng bị bùng → Bật cười nhẹ nhõm | `F-01`, `I-01`, `SF-02` |

### Module 4 — Bản sắc Hình ảnh, Tư liệu & Visual Payoff
- Dùng khung `9:16` tách trên/dưới (`DiagonalSplit` hoặc `InsetPanel`) tái sử dụng trực tiếp Master Frame của tập dài (`VA-02`, `🟢 CLEARED`).

### Module 5 — Bản sắc Âm thanh & Trải nghiệm Nghe
- Giọng `Jessica + Mark`, Foley SFX *ping* tin nhắn, tiếng gõ phím, tiếng thở dài, và `0.8s` ngắt nhạc trước tin nhắn chốt (`VA-03`, `VA-04`).

### Module 6 — Góc nhìn Biên tập, Tiếp cận & Storytelling Fuel
- Bám `SF-02` (visual lịch hẹn), tốc độ `A2→B1`, `0` chữ Việt cứng trên hình.

## 4. QG-3 & 🔴 HG-1

| Mã | Kết quả và bằng chứng tại Blueprint |
| :--- | :--- |
| `[QG3-CRIT-1..7]` | Pass — Đủ `6` modules `Profile A: Short 9:16`, độc lập `100%`, không viết lời thoại/shot list |
| `[QG3-CRIT-8]` | Pass — Owner duyệt `HG-1` (`2026-12-03`: *"Duyet"*) |

### Khối Ký duyệt Cổng cứng `🔴 HG-1` (Owner Sign-off)

- **Ngày và lời duyệt:** `2026-12-03` — Owner: *"Duyet"*
- **Hướng được duyệt, phiên bản và điều kiện:** `Blueprint v1.0` (`Short 9:16` trích tương phản, giữ điều kiện khóa `VA-04` trước `HG-2`)
- **Packaging và `REVALIDATION_SCOPE`:** `PACKAGING-LOCKED` (*Can We Take a Rain Check? (Real English)*)
