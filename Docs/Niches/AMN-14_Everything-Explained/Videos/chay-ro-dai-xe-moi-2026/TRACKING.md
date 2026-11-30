# Bảng Theo dõi Tiến độ Video (Video Production Tracking)

- **Video:** Xe máy mới mua: Chạy những km đầu thế nào? (`chay-ro-dai-xe-moi-2026` · Pilot 01 KNOW)
- **Ngách:** `AMN-14_Everything-Explained`
- **Ngày khởi tạo:** 2026-11-26 *(tái cấu trúc Pilot 01 Cấp 1 ngày 2026-11-27 theo `D-170`)*
- **Cập nhật 2026-11-30:** D-192 duyệt triết lý toàn kênh, 01 v0.8 / 03 v0.6 Guided Discovery đã soạn; đã rà, chờ Owner HG-1 riêng.
- **Trạng thái tổng thể:** 🟡 In progress — QG-1 PASS phạm vi kể/packaging; QG-3 1–7 đạt thiết kế, 8 chờ HG-1; QG-2 giữ nguồn; Tầng 4–8 chưa mở.

---

## 1. Tiến độ Cấp Đề tài Dùng chung (Cổng QG-0 đến QG-2)

| Cổng | Tên cổng | Hồ sơ đầu ra | Phụ trách | Trạng thái | Ngày hoàn thành | Ghi chú & Biên bản |
| :---: | :--- | :--- | :---: | :---: | :---: | :--- |
| **QG-0** | Đề tài & Bản sắc Ngách | `topic-pool/Topic-Pool.md` (`TOPIC-09`) | Biên tập | 🟢 PASS | 2026-11-27 | Chuyển sang Cụm `KNOW → UNDERSTAND → APPLY` (`D-170`, Pilot 01 là Cấp 1 `KNOW`) |
| **QG-1** | Định hướng Biên tập | `01_EDITORIAL_DIRECTION.md` | Biên tập | 🟢 PASS | 2026-11-30 | v0.8 Guided Discovery đã rà, packaging tương thích dossier; TASK-023 |
| **QG-2** | Sổ Bằng chứng & Nguồn | `02_SOURCE_DOSSIER.md` | Nghiên cứu | 🟢 PASS | 2026-11-27 | Revalidated `VD-14`: tách làm ấm vs nổ quá lâu (`F-08`), bỏ giả định tách khuôn đồng loạt (`F-11`) & suy diễn bán hàng (`I-06`), giữ chặt §1.1 |

---

## 2. Ma trận Tiến độ theo Từng Biến thể (Cổng QG-3 đến QG-8)

*(Chú thích: Thực thi **Pilot 01 Cấp 1 `long/vi`** trọn vẹn qua `HG-3` trước khi sản xuất Cấp 2 & Cấp 3; `Shorts 9:16` là định dạng phân phối tùy chọn từ bất kỳ cấp nào theo `D-170`.)*

| Biến thể | Cổng QG-3 / 🔴 HG-1 | Cổng QG-4 | Cổng QG-5 | Cổng QG-6 | Cổng QG-7 | 🔴 HG-2 | Dựng `vidkit` / Thu âm | 🔴 HG-3 / QG-8 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Pilot 01 Cấp 1 (`long/vi`)** | 🟡 Chờ Owner HG-1 `v0.6` | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending |
| **Định dạng phân phối (`short/vi`)** | ⚪ Tùy chọn hậu Pilot 01 | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending |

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
| 2026-11-27 | Chung / `long/vi` | Lưu trữ bản hỗn hợp cũ (`01 v0.5`, `03/04/05/05b v0.3`), rà soát lại `02_SOURCE_DOSSIER.md` §1.1 & lập mới `01_EDITORIAL_DIRECTION.md` `v0.6` (`Level 1 KNOW`, `D-170`, `VD-13`) | 0.8 (trợ lý) · 0.0 (owner) | Trợ lý | `archive/mixed-single-video-2026-11-26/`, `01_EDITORIAL_DIRECTION.md` `v0.6`, `02_SOURCE_DOSSIER.md` §1.1 |
| 2026-11-27 | `long/vi` | Tinh chỉnh `01_EDITORIAL_DIRECTION.md` `v0.6`, rà soát `02_SOURCE_DOSSIER.md` (`F-04..11`, `I-02..06`) & thiết kế `long/03_DIRECTOR_BLUEPRINT.md` `v0.4` (`VD-14`) | 0.7 (trợ lý) · 0.0 (owner) | Trợ lý | `01` `v0.6`, `02` Revalidated, `long/03_DIRECTOR_BLUEPRINT.md` `v0.4` (`🟡 Chờ HG-1`) |

## 6. Cập nhật 2026-11-30 — D-190
01 v0.7 và 03 v0.5 đã qua rà độc lập TASK-022; QG-1 PASS phạm vi sửa, QG-2 giữ nguồn. QG-3 tiêu chí 1–7 đạt thiết kế, 8 còn chờ Owner. Tầng 4–8 chưa mở; chưa đo giọng, hình, thời lượng hay phản ứng khán giả.

## 7. Cập nhật Discovery-first 2026-11-30
D-192 phát triển D-190; 01 v0.8 / 03 v0.6 thay hướng B bằng C. Các mục ở trên nhắc v0.7/v0.5 là lịch sử. Chưa mở Tầng 4–8. Nghiên cứu, claim và archive giữ nguyên.
