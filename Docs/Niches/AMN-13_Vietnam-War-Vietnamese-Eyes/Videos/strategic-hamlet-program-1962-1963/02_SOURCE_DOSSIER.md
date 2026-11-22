# 02 — Sổ Bằng chứng & Hồ sơ Nguồn (Source Dossier & Evidence Ledger)

<!-- SCHEMA: SOURCE_DOSSIER_V2 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, NICHE_NAME, DATE, STATUS -->
- **Video:** The Strategic Hamlet Program (`strategic-hamlet-program-1962-1963`)
- **Ngách:** AMN-13 · Where They Stood: Vietnam War
- **Ngày lập:** 2026-11-22 <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-2`
- **Trạng thái:** 🟡 Draft <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-2)" -->

---

Chờ owner duyệt Tầng 1. Các đầu mối khảo sát nằm trong [định hướng biên tập](01_EDITORIAL_DIRECTION.md).

## 1. Danh mục Nguồn Tài liệu Tham khảo (Source Bibliography)

<!-- REQUIRED: SOURCE_BIBLIOGRAPHY_TABLE -->
<!-- FIELD_SCHEMA: Source_ID (SRC-nn), Source_Type, Author_Title, Year_Era, Local_Path, Reliability -->

| Mã nguồn | Loại nguồn (Sơ cấp / Thứ cấp / Lưu trữ / Học thuật) | Tác giả & Tên tài liệu / Hồ sơ / Nhân chứng | Năm / Thời kỳ | Lưu trữ cục bộ trong `Evidence/` của ngách | Ghi chú & Độ tin cậy |
| :---: | :--- | :--- | :---: | :--- | :--- |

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

---

## 3. Rà soát Bản quyền & Phân loại Thị giác 7 Nhóm (T1–T7) `[RED-04]`

<!-- REQUIRED: VISUAL_RIGHTS_TABLE -->
<!-- CLASSIFICATION: T1-ARCHIVE, T2-ILLUSTRATIVE, T3-RESTORED, T4-EXPLANATORY, T5-RECONSTRUCTION, T6-CONTEMPORARY, T7-AI-SYNTH-PROHIBITED -->

| Tên tư liệu / Hình ảnh / Bản đồ / Đoạn phim | Phân loại thị giác | Nguồn cung cấp / Đơn vị lưu trữ | Giấy phép bản quyền | Trạng thái sử dụng | Ghi chú thẩm quyền |
| :--- | :---: | :--- | :---: | :---: | :--- |

---

## 4. Rà soát Khớp nối Cổng QG-2 (Evaluation Matrix)

<!-- REQUIRED: QG2_EVALUATION_CHECKLIST -->
- [ ] `[QG2-CRIT-1]` 100% of core factual claims classified into exactly one of `F-n`, `I-n`, `H-n`, `U-n`.
- [ ] `[QG2-CRIT-2]` Every `F-n` cites a specific `SRC-xx` with page number, document identifier, or checkable excerpt.
- [ ] `[QG2-CRIT-3]` No `I-n`, `H-n` or `U-n` is inflated into an `F-n` fact (Level Freezing enforced).
- [ ] `[QG2-CRIT-4]` Source conflicts and historical uncertainties are recorded without arbitrary selection `[RED-01]`.
- [ ] `[QG2-CRIT-5]` Visual assets mapped to T1–T6 classes; rights table transparently flags items requiring Owner approval `[RED-04]`.
