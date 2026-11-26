# Bảng Theo dõi Tiến độ Video (Video Production Tracking)

- **Video:** Xe máy mới mua: Chạy rô-đai thế nào cho đúng? (`chay-ro-dai-xe-moi-2026`)
- **Ngách:** `AMN-14_Everything-Explained`
- **Ngày khởi tạo:** 2026-11-26
- **Trạng thái tổng thể:** 🟡 In progress (`EPIC-023B` — `long/vi` đã hoàn tất tái cấu trúc *Action-First* tới `QG-5 PASS` (`v0.2`), sẵn sàng sang Tầng 6 `write-storyboard` & chờ Owner đọc thử)

---

## 1. Tiến độ Cấp Đề tài Dùng chung (Cổng QG-0 đến QG-2)

| Cổng | Tên cổng | Hồ sơ đầu ra | Phụ trách | Trạng thái | Ngày hoàn thành | Ghi chú & Biên bản |
| :---: | :--- | :--- | :---: | :---: | :---: | :--- |
| **QG-0** | Đề tài & Bản sắc Ngách | `topic-pool/Topic-Pool.md` (`TOPIC-09`) | Biên tập | 🟢 PASS | 2026-11-26 | Owner chọn mở tập thử 01 ([D-158](../../../../Decisions/D-158_amn14-gate2-pass-and-topic09-pilot.md)) |
| **QG-1** | Định hướng Biên tập | `01_EDITORIAL_DIRECTION.md` | Biên tập | 🟢 PASS | 2026-11-26 | Bản v0.5 (`VD-09`, [SRC-506](../../../../README.md#7-source-register)): đổi tiêu đề *"Xe máy mới mua: Chạy rô-đai thế nào cho đúng?"* + trục *Action-First → Mechanism-to-Decision* (`[ED-07]`) |
| **QG-2** | Sổ Bằng chứng & Nguồn | `02_SOURCE_DOSSIER.md` | Nghiên cứu | 🟢 PASS | 2026-11-26 | `18` nguồn (`SRC-486..503`) lưu cục bộ `< 50 MiB`, `26` mệnh đề `F/I/H/U` (gồm đối chiếu lỗi web & lầm tưởng) + `28` tư liệu `Tier B` (`0` `Tier C`) |

---

## 2. Ma trận Tiến độ theo Từng Biến thể (Cổng QG-3 đến QG-8)

*(Chú thích: `AMN-14` khởi đầu chỉ chạy nhánh tiếng Việt `long/vi` và `short/vi` theo `D-157`.)*

| Biến thể | Cổng QG-3 / 🔴 HG-1 | Cổng QG-4 | Cổng QG-5 | Cổng QG-6 | Cổng QG-7 | 🔴 HG-2 | Dựng `vidkit` / Thu âm | 🔴 HG-3 / QG-8 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Bản dài VI (`long/vi`)** | 🟢 Owner duyệt (HG-1) | 🟢 PASS | 🟢 PASS | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending |
| **Bản ngắn VI (`short/vi`)** | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending |

---

## 3. Quy tắc Vận hành Cổng & Cơ chế Reset khi Quay lui (Backtrack)

1. Khi phát hiện lỗi phải quay lui về Cổng $k$, toàn bộ cổng phía sau ($> k$) của biến thể đó tự động chuyển về `🟡 Cần duyệt lại`.
2. Owner chỉ duyệt `HG-2` sau khi `QG-7` đạt `PASS`.

---

## 4. Lịch sử Quay lui (Backtrack History)

| Ngày | Biến thể | Từ Cổng | Về Cổng | Lý do quay lui | Hành động khắc phục | Trạng thái |
| :---: | :---: | :---: | :---: | :--- | :--- | :---: |
| 2026-11-26 | `long/vi` | Từ `QG-5` | Về `QG-1` / `HG-1` | Owner phát hiện kịch bản để cơ chế kỹ thuật lấn át nhu cầu thực tế của người vừa mua xe trong 3 phút đầu ([SRC-506](../../../../README.md#7-source-register)) | Bổ sung `[ED-07]` + phép kiểm *Audience Task Fulfillment* vào `01_EDITORIAL_RULES.md`; cập nhật `01_EDITORIAL_DIRECTION.md` (`v0.5`), `long/03_DIRECTOR_BLUEPRINT.md` (`v0.3`), `long/04_STORY_ARCHITECTURE.md` (`v0.3`) & `long/vi/05_SCRIPT.md` + `05b` (`v0.2`) | 🟢 Đã cập nhật (`QG-5 PASS` `v0.2`) |

---

## 5. Nhật ký Thời gian Thực tế (Time Tracking — đo `A33`, `KPI-7`)

| Ngày | Biến thể | Khâu công việc | Số giờ | Người thực hiện | Sản phẩm đạt được |
| :---: | :--- | :--- | :---: | :--- | :--- |
| 2026-11-26 | Chung | Khởi tạo thư mục (`init_video.py`) & hoàn tất `QG-1` | 0.5 (trợ lý) · 0.0 (owner) | Trợ lý | `01_EDITORIAL_DIRECTION.md` |
| 2026-11-26 | Chung | Sưu tầm, đọc trực tiếp 12 nguồn chính hãng/kỹ thuật & hoàn tất `QG-2` | 1.0 (trợ lý) · 0.0 (owner) | Trợ lý | `Evidence/SRC-486..497`, `VA-01..02`, `02_SOURCE_DOSSIER.md` |
| 2026-11-26 | `long/vi` | Thiết kế Bản Đạo diễn (`QG-3 v0.2`) + Mô hình hóa Cơ chế (`§2a`, hiệu chỉnh theo review) | 0.8 (trợ lý) · 0.0 (owner) | Trợ lý | `long/03_DIRECTOR_BLUEPRINT.md` `v0.2` (`🟢 Owner duyệt HG-1`, `SRC-505`) |
| 2026-11-26 | `long/vi` | Thiết kế Cấu trúc Chuyện kể & Beat Sheet 17 beats (`QG-4 PASS`) | 0.4 (trợ lý) · 0.0 (owner) | Trợ lý | `long/04_STORY_ARCHITECTURE.md` (`540 s`, `5 SEQ`) |
| 2026-11-26 | `long/vi` | Đối chiếu `SRC-496/497` & hiệu chỉnh `04_STORY_ARCHITECTURE.md` lên `v0.2` (`VD-08`) | 0.3 (trợ lý) · 0.0 (owner) | Trợ lý | `02_SOURCE_DOSSIER.md` (khóa phạm vi ô tô), `long/04_STORY_ARCHITECTURE.md` `v0.2` |
| 2026-11-26 | `long/vi` | Viết kịch bản 3 lượt (`Pass A→C`) & Hồ sơ giọng đọc (`QG-5 PASS`) | 0.7 (trợ lý) · 0.0 (owner) | Trợ lý | `long/vi/05_SCRIPT.md` (`1.273` âm tiết, `0 REVIEW`), `long/vi/05b_VOICE_PRODUCTION.md` |
| 2026-11-26 | Chung / `long/vi` | Quay lui `QG-5 → QG-1 / HG-1` tái cấu trúc *Action-First* (`VD-09`, `SRC-506`) | 0.5 (trợ lý) · 0.0 (owner) | Trợ lý | `rules/01_EDITORIAL_RULES.md` (`[ED-07]`), `01_EDITORIAL_DIRECTION.md` `v0.5`, `long/03_DIRECTOR_BLUEPRINT.md` `v0.3` (`🟡 Chờ duyệt HG-1`) |
| 2026-11-26 | `long/vi` | Cập nhật `04_STORY_ARCHITECTURE.md` (`v0.3`) & viết lại `05_SCRIPT.md` + `05b` (`v0.2` *Action-First*, `0 REVIEW`) | 0.7 (trợ lý) · 0.0 (owner) | Trợ lý | `long/04_STORY_ARCHITECTURE.md` `v0.3`, `long/vi/05_SCRIPT.md` `v0.2` (`1.321` âm tiết) |
| 2026-11-26 | `long/vi` | Viết lại `05_SCRIPT.md` + `05b` (`v0.3`) gỡ toàn bộ từ ngầm định kỹ thuật cho chuẩn lớp 9 (`VD-12`, `SRC-509`, `0 REVIEW`) | 0.5 (trợ lý) · 0.0 (owner) | Trợ lý | `long/vi/05_SCRIPT.md` `v0.3` (`1.492` từ, `83` câu, `~10:22`), `long/vi/05b_VOICE_PRODUCTION.md` `v0.3` |
