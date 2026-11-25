# Bảng Theo dõi Tiến độ Video (Video Production Tracking)

- **Video:** Dao găm Tlingit (Gwálaa): Hơn cả một lưỡi dao (`tlingit-warrior-dagger-2026`)
- **Ngách:** AMN-8_Museum-Object-Stories *(Hồ sơ thử nghiệm ngoài phạm vi châu Á — `VD-02`)*
- **Ngày khởi tạo:** 2026-11-25
- **Trạng thái tổng thể:** 🟡 **Cả hai bản `VP-018_en` (`107.07 s`, `sha256_12: 3e43c56f4bca`, `-14.1 LUFS`) và `VP-019_vi` (`111.80 s`, `sha256_12: a423b27c1345`, `-14.4 LUFS`, `c2pa = 0`) đã dựng hoàn chỉnh `--quality final` — 🟡 Chờ Owner nghiệm thu điện thoại (🔴 `HG-3`)** *(Lưu ý `VD-02`: thử nghiệm nội bộ, không đăng lên `@objectsofasia`)*

---

## 1. Tiến độ Cấp Đề tài Dùng chung (Cổng QG-0 đến QG-2)

| Cổng | Tên cổng | Hồ sơ đầu ra | Phụ trách | Trạng thái (PASS / REVISE / BLOCKED) | Ngày hoàn thành | Ghi chú & Biên bản |
| :---: | :--- | :--- | :---: | :---: | :---: | :--- |
| **QG-0** | Đề tài & Bản sắc Ngách | [`DECISIONS.md`](DECISIONS.md) (`VD-02`) | Chủ sở hữu / Biên tập | 🟢 PASS *(Thử nghiệm)* | 2026-11-25 | Owner chốt mở hồ sơ #1 và giới hạn chỉ thử nghiệm video ngắn tiếng Anh (`VD-04`), không đăng công khai lên `@objectsofasia`. |
| **QG-1** | Định hướng Biên tập | [`01_EDITORIAL_DIRECTION.md`](01_EDITORIAL_DIRECTION.md) | Biên kịch | 🟢 PASS | 2026-11-25 | Đã rà sửa theo phản biện (`VD-03`) và Owner xác nhận đủ `D1–D4` (`VD-04`). |
| **QG-2** | Sổ Bằng chứng & Nguồn | [`02_SOURCE_DOSSIER.md`](02_SOURCE_DOSSIER.md) | Nghiên cứu | 🟢 PASS | 2026-11-25 | Đủ `SRC-472`..`SRC-475`; khóa `F-01`..`F-06`, `I-01`..`I-02`, `H-01`, `U-01`; đã tải 4 ảnh `CC0` độ phân giải in (`VA-01`, `VA-01b`, `VA-02`, `VA-02b`). |

---

## 2. Ma trận Tiến độ theo Từng Biến thể (Cổng QG-3 đến QG-8)

*Quy ước luồng cổng: `QG-3` (Đạo diễn / 🔴 **HG-1**) $\rightarrow$ `QG-4` (Cấu trúc) $\rightarrow$ `QG-5` (Kịch bản 3 lượt) $\rightarrow$ `QG-6` (Storyboard & Audio Plan) $\rightarrow$ `QG-7` (Phản biện độc lập 5 vai) $\rightarrow$ 🔴 **HG-2 (Owner duyệt Storyboard + Audio Dry-run)** $\rightarrow$ Sản xuất kỹ thuật $\rightarrow$ 🔴 **HG-3 (QG-8: Owner duyệt bản dựng .mp4)**.*

| Biến thể | Cổng QG-3 / 🔴 HG-1 (Đạo diễn) | Cổng QG-4 (Cấu trúc) | Cổng QG-5 (Kịch bản) | Cổng QG-6 (Storyboard/Âm thanh) | Cổng QG-7 (Phản biện 5 vai) | 🔴 Cổng HG-2 (Owner duyệt Gói Tiền kỳ) | Dựng vidkit / Thu âm | 🔴 Cổng HG-3 / QG-8 (QC & Duyệt xuất bản) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Bản ngắn EN (`short/en`)** | 🟢 [Owner đã duyệt (HG-1, 2026-11-25)](short/03_DIRECTOR_BLUEPRINT.md) | 🟢 [PASS (QG-4)](short/04_STORY_ARCHITECTURE.md) | 🟢 [PASS (QG-5)](short/en/05_SCRIPT.md) | 🟢 [PASS (QG-6)](short/06_VISUAL_STORYBOARD.md) | 🟢 [PASS (QG-7)](short/07_REVIEW_REPORT.md) | 🟢 [Owner đã duyệt (HG-2, 2026-11-25)](short/07_REVIEW_REPORT.md) | 🟢 [Đã dựng `--quality final` (`3e43c56f4bca`)](produce/VP-018_en/README.md) | 🟡 [Chờ Owner nghiệm thu điện thoại (🔴 HG-3)](short/en/08_FINAL_QC.md) |
| **Bản ngắn VI (`short/vi`)** | 🟢 Dùng chung `short/` (`HG-1`, `VD-13`) | 🟢 Dùng chung `short/` (`QG-4`) | 🟢 [PASS (QG-5 — Bản 0.3 V3)](short/vi/05_SCRIPT.md) | 🟢 Dùng chung `short/` (`QG-6` + `VP-019_vi` `D-084`) | 🟢 [PASS (QG-7, đã sửa `DEF-VI-01..03`)](short/vi/07_REVIEW_REPORT.md) | 🟢 [Owner đã duyệt (HG-2, `VD-14`)](short/vi/07_REVIEW_REPORT.md) | 🟢 [Đã dựng `--quality final` (`a423b27c1345`)](produce/VP-019_vi/README.md) | 🟡 [Chờ Owner nghiệm thu điện thoại (🔴 HG-3)](short/vi/08_FINAL_QC.md) |
| **Bản dài EN (`long/en`)** | ⚪ Không thực hiện (`VD-04`) | — | — | — | — | — | — | — |
| **Bản dài VI (`long/vi`)** | ⚪ Không thực hiện (`VD-04`) | — | — | — | — | — | — | — |

---

## 3. Quy tắc Vận hành Cổng & Cơ chế Reset khi Quay lui (Backtrack)

1. **Nguyên tắc Reset bắt buộc:** Khi phát hiện lỗi phải quay lui (Backtrack) về Cổng $k$, toàn bộ các cổng phía sau ($> k$) của biến thể đó (kể cả các cổng Human Gate đã duyệt trước đó) **tự động bị hủy hiệu lực và chuyển về trạng thái `🟡 Cần duyệt lại (Needs Re-approval)`**.
2. **Kỷ luật bảo vệ thời gian Owner (D-053):** Owner chỉ duyệt `HG-2` sau khi Báo cáo phản biện 5 vai ở Tầng 7 (`QG-7`) đã chấm `PASS` (sạch lỗi dữ kiện, không vi phạm bản quyền).

---

## 4. Lịch sử Quay lui (Backtrack History)

| Ngày | Biến thể | Từ Cổng | Về Cổng | Lý do quay lui | Hành động khắc phục | Trạng thái sau quay lui |
| :---: | :---: | :---: | :---: | :--- | :--- | :---: |
| 2026-11-25 | Chung | `QG-2` / `QG-1` | `QG-1` | Phản biện Tầng 1 chỉ ra lỗi nâng cấp giả thuyết chuyển đổi chức năng thành kết luận lịch sử của riêng `1916.720`, đánh đồng *crest* và *at.óow*, và khóa `QG-1` sớm trước khi Owner chốt `D1–D4`. | Cập nhật `01_EDITORIAL_DIRECTION.md`, bổ sung `SRC-475` vào `02_SOURCE_DOSSIER.md` (`VD-03`), và ghi nhận Owner chốt `D1–D4` (`VD-04`). | 🟢 Đã khóa `QG-1` PASS |

---

## 5. Nhật ký Thời gian Thực tế (Time Tracking)

| Ngày | Biến thể | Khâu công việc | Số giờ | Người thực hiện | Sản phẩm đạt được |
| :---: | :---: | :--- | :---: | :--- | :--- |
| 2026-11-25 | Chung & `short/en` | Tầng 1–3 (`QG-0`, `QG-1`, `QG-2`, `short/03_DIRECTOR_BLUEPRINT.md`): Khóa `D1–D4` (`VD-04`) và hoàn thành Thiết kế Đạo diễn Tầng 3 chờ `HG-1` | — | Trợ lý & Owner | Chờ owner ghi số phút nếu tính đo (`KPI-7`) |
