# Bảng Theo dõi Tiến độ Video (Video Production Tracking)

- **Video:** Ấp chiến lược: Có thể ép buộc con người trở nên tự do? (`strategic-hamlets-loyalty-by-fence`)
- **Ngách:** AMN-13 · Where They Stood: Vietnam War (Channel-vi)
- **Ngày khởi tạo:** 2026-12-02
- **Trạng thái tổng thể:** 🟡 In progress (`QG-1`, `QG-2`, `HG-1` [`v1.1`, `SRC-541`], [D-197](../../../../Decisions/D-197_amn13-vi-philosophical-history-essay-strategic-hamlets.md) `Accepted`, [`04_STORY_ARCHITECTURE.md`](long/04_STORY_ARCHITECTURE.md) `v1.1` `🟢 PASS QG-4`, và [`05_SCRIPT.md`](long/vi/05_SCRIPT.md) + [`05b_VOICE_PRODUCTION.md`](long/vi/05b_VOICE_PRODUCTION.md) `🟢 PASS QG-5`; sẵn sàng mở Tầng 6 `write-storyboard`)

---

## 1. Tiến độ Cấp Đề tài Dùng chung (Cổng QG-0 đến QG-2)

| Cổng | Tên cổng | Hồ sơ đầu ra | Phụ trách | Trạng thái (`PASS` / `CONDITIONAL PASS` / `REVISE` / `HOLD` / `PIVOT` / `REJECT` / `BLOCKED`) | Ngày hoàn thành | Ghi chú & Biên bản |
| :---: | :--- | :--- | :---: | :---: | :---: | :--- |
| **QG-0** | Đề tài & Bản sắc Ngách | [D-197](../../../../Decisions/D-197_amn13-vi-philosophical-history-essay-strategic-hamlets.md) | Biên tập | 🟢 PASS | 2026-12-02 | Owner chốt mở tập độc lập trên `Channel-vi/` (`SRC-540`) |
| **QG-1** | Định hướng Biên tập | [01_EDITORIAL_DIRECTION.md](01_EDITORIAL_DIRECTION.md) | Biên kịch | 🟢 PASS | 2026-12-02 | Đạt 9/9 tiêu chí `QG1-CRIT-01..09`; ngoại lệ `[PREC-02]` (`D-197`) cần Owner ký trước khi vượt `HG-1` |
| **QG-2** | Sổ Bằng chứng & Nguồn | [02_SOURCE_DOSSIER.md](02_SOURCE_DOSSIER.md) | Nghiên cứu | 🟢 PASS | 2026-12-02 | Đã kiểm chứng & lưu cục bộ `SRC-534..539` + kế thừa kho Tập 1–3 (`SRC-440..473`); `0` tài sản `🔴` trong kế hoạch dựng chính thức |

---

## 2. Ma trận Tiến độ theo Từng Biến thể (Cổng QG-3 đến QG-8)

*Quy ước luồng cổng: `QG-3` (Đạo diễn / 🔴 **HG-1**) $\rightarrow$ `QG-4` (Cấu trúc) $\rightarrow$ `QG-5` (Kịch bản 3 lượt) $\rightarrow$ `QG-6` (Storyboard & Audio Plan) $\rightarrow$ `QG-7` (Phản biện độc lập 5 vai) $\rightarrow$ 🔴 **HG-2 (Owner duyệt Storyboard + Audio Dry-run)** $\rightarrow$ Sản xuất kỹ thuật $\rightarrow$ 🔴 **HG-3 (QG-8: Owner duyệt bản dựng .mkv/.mp4)**.*

| Biến thể | Cổng QG-3 / 🔴 HG-1 (Đạo diễn) | Cổng QG-4 (Cấu trúc) | Cổng QG-5 (Kịch bản) | Cổng QG-6 (Storyboard/Âm thanh) | Cổng QG-7 (Phản biện 5 vai) | 🔴 Cổng HG-2 (Owner duyệt Gói Tiền kỳ) | Dựng vidkit / Thu âm | 🔴 Cổng HG-3 / QG-8 (QC & Duyệt xuất bản) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Bản dài VI (`long/vi`)** | 🟢 PASS (`v1.1`, `SRC-541`) | 🟢 PASS ([`04 v1.1`](long/04_STORY_ARCHITECTURE.md)) | 🟢 PASS ([`05`](long/vi/05_SCRIPT.md), [`05b`](long/vi/05b_VOICE_PRODUCTION.md)) | 🟡 Ready (`write-storyboard`) | ⚪ Pending | ⚪ Pending | ⚪ Pending | ⚪ Pending |

*(Ghi chú: Đề tài khóa `LONG-FIT` tiếng Việt cho `Channel-vi/` theo [SRC-540](../../../../README.md#7-source-register); chưa mở nhánh `en/` hay `short/`.)*

---

## 3. Quy tắc Vận hành Cổng & Cơ chế Reset khi Quay lui (Backtrack)

1. **Nguyên tắc Reset bắt buộc (khi có thay đổi nội dung trọng yếu):** Khi phát hiện lỗi hoặc thay đổi trọng yếu (*material change*: câu hỏi trung tâm, `Narrative Engine`, mệnh đề cốt lõi, `Format Fit`, phạm vi hoặc lời hứa `Packaging`) phải quay lui (Backtrack) về Cổng $k$, các cổng phía sau bị ảnh hưởng trực tiếp (kể cả các cổng Human Gate đã duyệt trước đó) **tự động bị hủy hiệu lực và chuyển về trạng thái `🟡 Cần duyệt lại (Needs Re-approval)`** theo phạm vi tái thẩm định (`REVALIDATION_SCOPE`).
2. **QG-3 / HG-1:** Ghi `🟡 Chờ Owner duyệt (HG-1)` khi tiêu chí 1–7 đã đạt. Đồng thời trình Owner ký xác nhận [D-197](../../../../Decisions/D-197_amn13-vi-philosophical-history-essay-strategic-hamlets.md) (`[PREC-02]`) trước khi mở Tầng 4.
3. **Kỷ luật bảo vệ thời gian Owner (D-053):** Owner chỉ duyệt `HG-2` sau khi Báo cáo phản biện 5 vai ở Tầng 7 (`QG-7`) đã chấm `PASS`.

---

## 4. Lịch sử Quay lui (Backtrack History)

| Ngày | Biến thể | Từ Cổng | Về Cổng | Lý do quay lui | Hành động khắc phục | Trạng thái sau quay lui |
| :---: | :---: | :---: | :---: | :--- | :--- | :---: |
| — | — | — | — | Không có | — | — |

---

## 5. Nhật ký Thời gian Thực tế (Time Tracking)

| Ngày | Biến thể | Khâu công việc | Số giờ | Người thực hiện | Sản phẩm đạt được |
| :---: | :---: | :--- | :---: | :--- | :--- |
| 2026-12-02 | Chung | Khởi tạo thư mục, kiểm chứng `FRUS`/`SEP`/`Scott` và lập `01_EDITORIAL_DIRECTION.md` + `02_SOURCE_DOSSIER.md` | — *(Trợ lý thực thi; chưa ghi giờ Owner)* | Trợ lý AI | `D-197`, `SRC-534..539`, `01` (`QG-1 PASS`), `02` (`QG-2 PASS`) |
| 2026-12-02 | `long/vi` | Thiết kế và chỉnh sửa `03_DIRECTOR_BLUEPRINT.md` (`v1.0 → v1.1`) theo review `HG-1` lần 1 của Owner (`8/10`, giữ `1A`, `REVISE` Discovery/Entertainment/Interpretation) | — *(Trợ lý thực thi; chưa ghi giờ Owner)* | Trợ lý AI | `03_DIRECTOR_BLUEPRINT.md v1.1` tái trình `🔴 HG-1` |
| 2026-12-02 | `long/vi` | Ghi nhận Owner duyệt `HG-1` (`SRC-541`: *"Duyệt, move next"*), duyệt `D-197` (`Accepted`) và lập `long/04_STORY_ARCHITECTURE.md` (`SEQ-01..06`, `B01..B24`) | — *(Trợ lý thực thi; chưa ghi giờ Owner)* | The owner (`HG-1`) + Trợ lý AI (`QG-4`) | `HG-1 PASS`, `D-197 Accepted`, `04_STORY_ARCHITECTURE.md` (`🟢 PASS QG-4`) |
| 2026-12-02 | `long/vi` | Hoàn tất viết 3 lượt `long/vi/05_SCRIPT.md` + `05b_VOICE_PRODUCTION.md`, cân đối `04 v1.1` (`AA-22/23`: `1.606` / `1.752` tiếng, `23/23` beat `OK`), chạy `check_narration.py` + `strip_voice_tags.py` | — *(Trợ lý thực thi; chưa ghi giờ Owner)* | Trợ lý AI (`QG-5`) | `05_SCRIPT.md` & `05b_VOICE_PRODUCTION.md` (`🟢 PASS QG-5`), chờ Owner chọn giọng theo `D-127` |
