# 02 — Sổ Bằng chứng & Hồ sơ Nguồn (Source Dossier & Evidence Ledger)

<!-- SCHEMA: SOURCE_DOSSIER_V2 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, NICHE_NAME, DATE, STATUS -->
- **Video:** Tượng Hoàng hậu Trịnh Thị Ngọc Trúc (Queen Trịnh Thị Ngọc Trúc) (`queen-trinh-thi-ngoc-truc-2026`)
- **Ngách:** AMN-8_Museum-Object-Stories
- **Ngày lập:** 2026-11-22 <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-2`
- **Trạng thái:** 🟡 Draft <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-2)" -->

---

## 1. Danh mục Nguồn Tài liệu Tham khảo (Source Bibliography)

<!-- REQUIRED: SOURCE_BIBLIOGRAPHY_TABLE -->
<!-- FIELD_SCHEMA: Source_ID (SRC-nn), Source_Type, Author_Title, Year_Era, Local_Path, Reliability -->

| Mã nguồn | Loại nguồn (Sơ cấp / Thứ cấp / Lưu trữ / Học thuật) | Tác giả & Tên tài liệu / Hồ sơ / Nhân chứng | Năm / Thời kỳ | Lưu trữ cục bộ trong `Evidence/` của ngách | Ghi chú & Độ tin cậy |
| :---: | :--- | :--- | :---: | :--- | :--- |
| `SRC-nn1` | Sơ cấp (Báo cáo giải mật) | National Security Agency (NSA), *Spartan Shadows: Gulf of Tonkin Report* | 1964 | `Evidence/SRC-nn1_NSA_Tonkin_1964.pdf` | Cao (Hồ sơ chính phủ Mỹ đã giải mật) |
| `SRC-nn2` | Sơ cấp (Nhật ký/Hồi ký) | Hồi ký Đại tướng Văn Tiến Dũng, *Đại thắng Mùa Xuân* | 1976 | `Evidence/SRC-nn2_VanTienDung_Memoir.pdf` | Cao (Chứng nhân lịch sử trực tiếp) |
| `SRC-nn3` | Thứ cấp (Học thuật) | Stanley Karnow, *Vietnam: A History*, Penguin Books | 1983 | `Evidence/SRC-nn3_Karnow_Vietnam_History.pdf` | Cao (Công trình nghiên cứu độc lập) |

---

## 2. Sổ Bằng chứng & Đóng băng Phân loại (Evidence Ledger)

<!-- REQUIRED: EVIDENCE_LEDGER_TABLE -->
<!-- RULES: Level Freezing enforced; no later layer may inflate certainty. Source conflict calibration per [RED-01]. -->
- `F-n` (Fact): Dữ kiện xác thực, có nguồn sơ cấp/thứ cấp độc lập chứng thực rõ ràng.
- `I-n` (Interpretation): Nhận định, suy luận chuyên gia (bắt buộc nêu rõ chủ thể quy gán).
- `H-n` (Hypothesis): Giả thuyết lịch sử còn tranh cãi (bắt buộc nêu các góc nhìn đối lập).
- `U-n` (Unverified / Myth): Giai thoại truyền miệng, đồn đoán (tuyệt đối không trình bày như sự thật).

| Mã ID | Phân loại | Tuyên bố / Dữ kiện cốt lõi | Nguồn chứng thực (`SRC-xx`) | Trích dẫn / Vị trí trang / Tài liệu | Xử lý Bất định & Mâu thuẫn nguồn `[RED-01]` |
| :---: | :---: | :--- | :---: | :--- | :--- |
| `F-01` | Fact | Đêm 4/8/1964, hai tàu khu trục USS Maddox và Turner Joy phát tín hiệu radar báo động bị tấn công | `SRC-nn1` | Trang 42-45 | ✅ Dữ kiện điện đàm đã xác thực |
| `I-01` | Interpretation | Các sử gia nhận định sự kiện đêm 4/8 phần lớn là do tín hiệu radar ảo và căng thẳng tâm lý | `SRC-nn3` | Chương 10, trang 368 | 💬 Nhận định quy gán cho Stanley Karnow |
| `H-01` | Hypothesis | Tranh cãi liệu chính quyền Johnson cố tình dàn dựng hay chỉ lợi dụng hiểu lầm kỹ thuật | `SRC-nn1`, `SRC-nn3` | Đối chiếu tài liệu Lầu Năm Góc | ⚖️ Giữ nguyên tính chất mở của hai giả thuyết |
| `U-01` | Myth | Lời đồn về việc tàu ngầm lạ xuất hiện hỗ trợ trong đêm | Không có nguồn tin cậy | — | 📖 Ghi rõ là giai thoại chưa được kiểm chứng |

---

## 3. Rà soát Bản quyền & Phân loại Thị giác 7 Nhóm (T1–T7) `[RED-04]`

<!-- REQUIRED: VISUAL_RIGHTS_TABLE -->
<!-- CLASSIFICATION: T1-ARCHIVE, T2-ILLUSTRATIVE, T3-RESTORED, T4-EXPLANATORY, T5-RECONSTRUCTION, T6-CONTEMPORARY, T7-AI-SYNTH-PROHIBITED -->

| Tên tư liệu / Hình ảnh / Bản đồ / Đoạn phim | Phân loại thị giác | Nguồn cung cấp / Đơn vị lưu trữ | Giấy phép bản quyền | Trạng thái sử dụng | Ghi chú thẩm quyền |
| :--- | :---: | :--- | :---: | :---: | :--- |
| Ảnh tàu khu trục USS Maddox năm 1964 | `[T1-ARCHIVE]` | U.S. National Archives (NARA) | Public Domain (Chính phủ Hoa Kỳ) | 🟢 Tự do sử dụng | Đã xác minh bản quyền công cộng |
| Bản đồ diễn biến hải trình Vịnh Bắc Bộ | `[T4-EXPLANATORY]` | Đồ họa tự xây dựng từ dữ liệu NARA | Bản quyền nội bộ kênh | 🟢 Tự do sử dụng | Đồ họa diễn giải thông tin |
| Ảnh phóng viên chiến trường (tác giả còn sống) | `[T1-ARCHIVE]` | AP / Getty Images | All Rights Reserved | 🔴 Dừng lại xin phê duyệt | Bắt buộc trình Owner phê duyệt hoặc thay ảnh mở |
| Ảnh chân dung nhân vật tạo bằng Midjourney | `[T7-PROHIBITED]` | AI generated | — | ❌ VI PHẠM `[RED-04]` | CẤM TUYỆT ĐỐI dùng ảnh giả tư liệu |

---

## 4. Rà soát Khớp nối Cổng QG-2 (Evaluation Matrix)

<!-- REQUIRED: QG2_EVALUATION_CHECKLIST -->
- [ ] `[QG2-CRIT-1]` 100% of core factual claims classified into exactly one of `F-n`, `I-n`, `H-n`, `U-n`.
- [ ] `[QG2-CRIT-2]` Every `F-n` cites a specific `SRC-xx` with page number, document identifier, or checkable excerpt.
- [ ] `[QG2-CRIT-3]` No `I-n`, `H-n` or `U-n` is inflated into an `F-n` fact (Level Freezing enforced).
- [ ] `[QG2-CRIT-4]` Source conflicts and historical uncertainties are recorded without arbitrary selection `[RED-01]`.
- [ ] `[QG2-CRIT-5]` Visual assets mapped to T1–T6 classes; rights table transparently flags items requiring Owner approval `[RED-04]`.
- [ ] `[QG2-CRIT-6]` Với phim dài AMN-13, các nguồn chính đã chọn có file mở được trong thư mục sources của tập và có mục trong sources/README.md. Ghi riêng các nguồn còn mở.
