# Bảng Theo dõi Tiến độ Video (Video Production Tracking)

- **Video:** Bộ Bàn đèn Thuốc phiện Đông Dương (`indochina-opium-smoking-set-2026`)
- **Ngách:** AMN-8 — Museum Object Stories (Objects of Asia)
- **Ngày khởi tạo:** 2026-11-25
- **Trạng thái tổng thể:** 🟡 In progress

---

## 1. Tiến độ Cấp Đề tài Dùng chung (Cổng QG-0 đến QG-2)

| Cổng | Tên cổng | Hồ sơ đầu ra | Phụ trách | Trạng thái (PASS / REVISE / BLOCKED) | Ngày hoàn thành | Ghi chú & Biên bản |
| :---: | :--- | :--- | :---: | :---: | :---: | :--- |
| **QG-0** | Đề tài & Bản sắc Ngách | [`Object-Pool/Vietnam.md`](../../Research/Object-Pool/Vietnam.md) (`VN-18`) | Biên tập | 🟢 PASS | 2026-11-25 | Owner chốt `VN-18` (Short `vi`, TikTok trước) |
| **QG-1** | Định hướng Biên tập | [`01_EDITORIAL_DIRECTION.md`](01_EDITORIAL_DIRECTION.md) | Biên kịch | 🟢 PASS | 2026-11-26 | Đủ `QG1-CRIT-1..6`, chốt `SHORT-ONLY` (`VD-01`, `VD-02`), khóa phạm vi `Budget général` cho Tiêu đề A |
| **QG-2** | Sổ Bằng chứng & Nguồn | [`02_SOURCE_DOSSIER.md`](02_SOURCE_DOSSIER.md) | Nghiên cứu | 🟢 PASS | 2026-11-26 | Đủ `11` mệnh đề (`F/I/H/U`), khóa phạm vi `F-06` (`Budget général` + trích dẫn Descours-Gatin 1992 & Le Failler 2001 trong `SRC-477.txt`), `5` ảnh `CC0` trong `assets/` + `VA-06` |

---

## 2. Ma trận Tiến độ theo Từng Biến thể (Cổng QG-3 đến QG-8)

*Quy ước luồng cổng: `QG-3` (Đạo diễn / 🔴 **HG-1**) $\rightarrow$ `QG-4` (Cấu trúc) $\rightarrow$ `QG-5` (Kịch bản 3 lượt) $\rightarrow$ `QG-6` (Storyboard & Audio Plan) $\rightarrow$ `QG-7` (Phản biện độc lập 5 vai) $\rightarrow$ 🔴 **HG-2 (Owner duyệt Storyboard + Audio Dry-run)** $\rightarrow$ Sản xuất kỹ thuật $\rightarrow$ 🔴 **HG-3 (QG-8: Owner duyệt bản dựng .mp4)**.*

| Biến thể | Cổng QG-3 / 🔴 HG-1 (Đạo diễn) | Cổng QG-4 (Cấu trúc) | Cổng QG-5 (Kịch bản) | Cổng QG-6 (Storyboard/Âm thanh) | Cổng QG-7 (Phản biện 5 vai) | 🔴 Cổng HG-2 (Owner duyệt Gói Tiền kỳ) | Dựng vidkit / Thu âm | 🔴 Cổng HG-3 / QG-8 (QC & Duyệt xuất bản) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Bản ngắn VI (`short/vi`)** | 🟢 PASS (`HG-1`, 2026-11-25) | 🟢 PASS (2026-11-25) | 🟢 PASS (`1B + AI`, 2026-11-26) | 🟢 PASS (`ERR-01..10`, 2026-11-26) | 🟢 PASS (`QG-7`, 2026-11-26) | 🟢 PASS (`OK duyẹt`, 2026-11-26) | 🟢 Đã dựng `VP-020_vi` (`91ac8ebad4ac`, 2026-11-26) | 🟡 Chờ Owner kiểm điện thoại (`🔴 HG-3`) |
| **Biến thể khác (`short/en`, `long/*`)** | ⚪ N/A (`SHORT-ONLY`, `VD-01`) | — | — | — | — | — | — | — |

---

## 3. Quy tắc Vận hành Cổng & Cơ chế Reset khi Quay lui (Backtrack)

1. **Nguyên tắc Reset bắt buộc:** Khi phát hiện lỗi phải quay lui (Backtrack) về Cổng $k$, toàn bộ các cổng phía sau ($> k$) của biến thể đó (kể cả các cổng Human Gate đã duyệt trước đó) **tự động bị hủy hiệu lực và chuyển về trạng thái `🟡 Cần duyệt lại (Needs Re-approval)`**.
2. **Kỷ luật bảo vệ thời gian Owner (D-053):** Owner chỉ duyệt `HG-2` sau khi Báo cáo phản biện 5 vai ở Tầng 7 (`QG-7`) đã chấm `PASS` (sạch lỗi dữ kiện, không vi phạm bản quyền).

---

## 4. Lịch sử Quay lui (Backtrack History)

| Ngày | Biến thể | Từ Cổng | Về Cổng | Lý do quay lui | Hành động khắc phục | Trạng thái sau quay lui |
| :---: | :---: | :---: | :---: | :--- | :--- | :---: |
| 2026-11-25 | `short/vi` | `QG-2` | `QG-1` | Rà soát phản biện Tầng 1 phát hiện rủi ro bộ lọc TikTok ở ảnh người cầm tẩu (`VA-04`), lệch thông số nhịp V3 Short (`AX-3`, `AX-5`, `AX-12`), lỗi đếm ký tự tiêu đề và thiếu cờ `[PROVISIONAL]` cho tỷ lệ `1/4 ngân sách` | Cập nhật `01_EDITORIAL_DIRECTION.md` (cấm chiếu thao tác hút, đồng bộ nhịp `1.5–3.5 s` / `3–5 s`, sửa tiêu đề B `49` ký tự, thêm điểm mù nhập khẩu–nấu Sài Gòn) và đồng bộ lại `02_SOURCE_DOSSIER.md` (hạn chế `VA-04`, gắn cờ `[PROVISIONAL]` trên `F-06`) | 🟢 `QG-1` & `QG-2` PASS lại |
| 2026-11-26 | `short/vi` | `QG-7` | `QG-2`, `QG-5`, `QG-6` | Phản biện Tầng 7 (`🟡 REVISE`) ghi nhận `ERR-01`..`ERR-10` (mép `TONKIN` & vỡ cột `S05`, hộp `dateline` vi phạm `D-121`, bản đồ `S11`/`S14` đè chữ, sai crop `S01`/`S03`/`S06`/`S10`/`S12`/`S18`/`S20`, gán nhầm `CC0` ở `S16`, phạm vi `F-06` & câu `B06`, `[H-01]` câu 1 `B01`, `y=0.79` ở `S24` & HTML `Beat Bnn`) | Đối chiếu chéo nguồn học thuật Descours-Gatin (1992) & Le Failler (2001) khóa phạm vi `F-06` trên *Budget général* (`SRC-477.txt`, `01`, `02`, `03`); sửa `B01`/`B06` & chuẩn hóa tiêu đề `Beat Bnn` trong `05` & `05b` (`11/11 PASS`, `0 REVIEW`); sửa bảng `06`/`06b`, kết xuất lại `25/25` ảnh `preview/` (`3840×2560` crop chuẩn xác) và xuất lại `06_VISUAL_STORYBOARD_review.html` sạch lỗi | 🟢 `QG-2`, `QG-5`, `QG-6` & `QG-7` PASS (trình `HG-2`) |

---

## 5. Nhật ký Thời gian Thực tế (Time Tracking)

| Ngày | Biến thể | Khâu công việc | Số giờ | Người thực hiện | Sản phẩm đạt được |
| :---: | :--- | :--- | :---: | :--- | :--- |
| 2026-11-25 | Chung / `short/vi` | Khởi tạo thư mục, sàng lọc ảnh `CC0` (`SRC-476`) và hoàn tất Tầng 1 (`QG-1`) | — *(trợ lý thực thi; phút của Owner ghi tại `Results.md` theo `KPI-7`)* | Trợ lý & Owner | `01_EDITORIAL_DIRECTION.md`, `DECISIONS.md` (`VD-01`, `VD-02`) |
