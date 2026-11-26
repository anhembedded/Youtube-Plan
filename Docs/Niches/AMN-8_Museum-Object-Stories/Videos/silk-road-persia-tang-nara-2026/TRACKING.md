# Bảng Theo dõi Tiến độ Video (Video Production Tracking)

- **Video:** How Persian Art Hid Inside Tang China & Nara Japan (`silk-road-persia-tang-nara-2026`)
- **Ngách:** AMN-8 — Museum Object Stories (Objects of Asia)
- **Ngày khởi tạo:** 2026-11-26
- **Trạng thái tổng thể:** 🟡 In progress

---

## 1. Tiến độ Cấp Đề tài Dùng chung (Cổng QG-0 đến QG-2)

| Cổng | Tên cổng | Hồ sơ đầu ra | Phụ trách | Trạng thái (PASS / REVISE / BLOCKED) | Ngày hoàn thành | Ghi chú & Biên bản |
| :---: | :--- | :--- | :---: | :---: | :---: | :--- |
| **QG-0** | Đề tài & Bản sắc Ngách | [`Object-Pool/Asia-Region.md`](../../Research/Object-Pool/Asia-Region.md) (`AS-09`, `AS-13`, `AS-14`, `AS-17`, `AS-18`) | Biên tập | 🟢 PASS | 2026-11-26 | Owner chốt cụm 5 cổ vật `CC0` sạch trước 1970 cho Long-En (`VD-01`) |
| **QG-1** | Định hướng Biên tập | [`01_EDITORIAL_DIRECTION.md`](01_EDITORIAL_DIRECTION.md) | Biên kịch | 🟢 PASS | 2026-11-26 | Đủ `QG1-CRIT-1..6`, chốt `LONG-FIT` (`long/en`), góc Truy vết ngược (`VD-02`) |
| **QG-2** | Sổ Bằng chứng & Nguồn | [`02_SOURCE_DOSSIER.md`](02_SOURCE_DOSSIER.md) | Nghiên cứu | 🟢 PASS | 2026-11-26 | Khóa `28` mệnh đề (`F/I/H/U`), lưu `SRC-505..511`, tải `34` ảnh `CC0`/`PD` (`VA-01..VA-18`, `VA-23/23b`, `VA-24`, `VA-25`, `VA-26`) + `4` cụm đồ họa `T4` (`38` tư liệu sạch, `0` tư liệu vướng bản quyền `D-113`, `0` `T7`) |

---

## 2. Ma trận Tiến độ theo Từng Biến thể (Cổng QG-3 đến QG-8)

*Quy ước luồng cổng: `QG-3` (Đạo diễn / 🔴 **HG-1**) $\rightarrow$ `QG-4` (Cấu trúc) $\rightarrow$ `QG-5` (Kịch bản 3 lượt) $\rightarrow$ `QG-6` (Storyboard & Audio Plan) $\rightarrow$ `QG-7` (Phản biện độc lập 5 vai) $\rightarrow$ 🔴 **HG-2 (Owner duyệt Storyboard + Audio Dry-run)** $\rightarrow$ Sản xuất kỹ thuật $\rightarrow$ 🔴 **HG-3 (QG-8: Owner duyệt bản dựng .mp4)**.*

| Biến thể | Cổng QG-3 / 🔴 HG-1 (Đạo diễn) | Cổng QG-4 (Cấu trúc) | Cổng QG-5 (Kịch bản) | Cổng QG-6 (Storyboard/Âm thanh) | Cổng QG-7 (Phản biện 5 vai) | 🔴 Cổng HG-2 (Owner duyệt Gói Tiền kỳ) | Dựng vidkit / Thu âm | 🔴 Cổng HG-3 / QG-8 (QC & Duyệt xuất bản) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Bản dài EN (`long/en`)** | 🟢 PASS (`HG-1` · `VD-03`) | 🟢 PASS (`23` beats · `10:30` · `VD-05`) | 🟢 PASS (`1,204` từ · `0 REVIEW` · `AA-01..12`) | 🟢 PASS (`77` shots · `17.44 MB preview` · `VA-23..26` & `VD-04`) | 🟢 PASS (`13/13` đã sửa · Vòng 6) | 🟢 Đã duyệt (`2026-11-27` · Rev 2 `VD-05`) | 🟡 In progress *(Đã khóa `D-159` Option A; chờ file giọng thật `ElevenLabs` từ Owner & khởi tạo `VP-nnn`)* | ⚪ Pending |
| **Biến thể khác (`short/*`, `long/vi`)** | ⚪ N/A (`LONG-FIT`, `VD-01`) | — | — | — | — | — | — | — |

---

## 3. Quy tắc Vận hành Cổng & Cơ chế Reset khi Quay lui (Backtrack)

1. **Nguyên tắc Reset bắt buộc:** Khi phát hiện lỗi phải quay lui (Backtrack) về Cổng $k$, toàn bộ các cổng phía sau ($> k$) của biến thể đó (kể cả các cổng Human Gate đã duyệt trước đó) **tự động bị hủy hiệu lực và chuyển về trạng thái `🟡 Cần duyệt lại (Needs Re-approval)`**.
2. **Kỷ luật bảo vệ thời gian Owner (D-053):** Owner chỉ duyệt `HG-2` sau khi Báo cáo phản biện 5 vai ở Tầng 7 (`QG-7`) đã chấm `PASS` (sạch lỗi dữ kiện, không vi phạm bản quyền).

---

## 4. Lịch sử Quay lui (Backtrack History)

| Ngày | Biến thể | Từ Cổng | Về Cổng | Lý do quay lui | Hành động khắc phục | Trạng thái sau quay lui |
| :---: | :---: | :---: | :---: | :--- | :--- | :---: |
| `2026-11-26` | `long/en` | `QG-7` (vòng 1 `REVISE`) | `QG-5` / `QG-6` *(cục bộ)* | `5` Major (`ERR-01`..`ERR-05`) & `3` Minor (`ERR-06`..`ERR-08`) tại bảng `S04`/`S24`, đè chữ PNG, nhãn `S21`, `FX-21` & moving preview `S61`/`S69` | Sửa đồng bộ `05`/`05b`/`06`/`06b`, dựng lại T4 PNG, `77` preview, `preview_motion_82s.mp4`, `06_VISUAL_STORYBOARD_review.html` và phúc kiểm lại đạt `0` lỗi mở | 🟢 `PASS (QG-7)` |
| `2026-11-26` | `long/en` | `HG-2` *(phản hồi Owner)* → `QG-7` (vòng 3 `REVISE`) | `QG-6` *(thị giác & dữ kiện T4)* | Owner chỉ đạo đổi toàn bộ phong cách sang `tlingit-warrior-dagger-2026` (`VD-04`: cấm nền đen, mở rộng nền `D-126`, slide trên ảnh cổ vật nhòe, bản đồ giấy `#F3F0E9` có biên giới đất liền, thẻ `FX-21` 2 lớp); vòng 3 phát hiện `ERR-09` (`Major`: trích dẫn & hình học *kugo* `VA-20b`, chữ `VA-22a`) và `ERR-10` (`Minor`: `06`, `SAMARKAND`) | Khắc phục toàn bộ theo `VD-04` + sửa triệt để `ERR-09` & `ERR-10`; tái xuất `77` previews, `preview_motion_82s.mp4` (`4.27 MB`, `90.0 s`, tách lớp HUD) & `06_VISUAL_STORYBOARD_review.html`; phúc kiểm Vòng 4 đạt `0` lỗi | 🟢 `PASS (QG-7)` |
| `2026-11-26` | `long/en` | `HG-2` *(chỉ đạo Owner rà lại thoại & minh họa)* | `QG-5` / `QG-6` *(kèm cập nhật `QG-2`/`QG-4`)* | Owner chuyển phản biện khả năng tiếp cận người xem lần đầu & yêu cầu cập nhật phần đúng + bổ sung minh họa (`VD-05`): giảm tải thuật ngữ, giải thích *kugo* trước ở `B18`, bỏ suy đoán `[RED-03]` (`B05, B13, B17, B19`), tinh gọn `B20`, giữ `6` ảnh tham chiếu ngoài diện `CC0` ở hàng rào đỏ bản quyền (`D-113`) | Cập nhật `02_SOURCE_DOSSIER.md` + `SRC-505..511` (`VA-23/23b` *Ṭāq-e Bostān* `Met CC0`, `VA-24` *Shōsō-in* `CC0`, `VA-25/26` sứ Đường & Basra `CC0`), viết lại `05`/`05b` (`1,204` từ, `0 REVIEW`), gắn bảng `AA-01..12` (`D-160`), tái xuất `VA-21c/e`, `06`/`06b`, `preview/` & `preview_motion_82s.mp4` (`7.55 MB`, `S59–S70`), xử lý triệt để `ERR-11..13`; phúc kiểm Vòng 6 đạt `0` lỗi | 🟢 `PASS (QG-7)` |

---

## 5. Nhật ký Thời gian Thực tế (Time Tracking)

| Ngày | Biến thể | Khâu công việc | Số giờ | Người thực hiện | Sản phẩm đạt được |
| :---: | :--- | :--- | :---: | :--- | :--- |
| 2026-11-26 | Chung / `long/en` | Sàng lọc API CMA + Shōsō-in, khởi tạo thư mục và hoàn tất Tầng 1 (`QG-1`) | — *(trợ lý thực thi; phút của Owner ghi tại `Results.md` theo `KPI-7`)* | Trợ lý & Owner | `01_EDITORIAL_DIRECTION.md`, `DECISIONS.md` (`VD-01`, `VD-02`) |
| 2026-11-26 | Chung / `long/en` | Hoàn tất Tầng 2 (`QG-2`: `SRC-505..510`, `29` ảnh `CC0`/`PD`, `28` mệnh đề) & Bản thiết kế Đạo diễn Tầng 3 (`QG-3`, chờ 🔴 `HG-1`) | — *(trợ lý thực thi)* | Trợ lý | `02_SOURCE_DOSSIER.md`, `long/03_DIRECTOR_BLUEPRINT.md`, `Docs/Evidence/SRC-505..510.txt` |
| 2026-11-26 | `long/en` | Hoàn tất Tầng 4–6, đại tu thị giác `tlingit` theo `VD-04`, khắc phục `ERR-01..10` và đạt Phản biện Độc lập 5 vai Vòng 4 (`QG-7 PASS`) | — *(trợ lý thực thi)* | Trợ lý & Hội đồng `QG-7` | `DECISIONS.md` (`VD-04`), `03..06b`, `VA-19..22`, `77` previews + `preview_motion_82s.mp4`, `06_VISUAL_STORYBOARD_review.html`, `long/07_REVIEW_REPORT.md` |
