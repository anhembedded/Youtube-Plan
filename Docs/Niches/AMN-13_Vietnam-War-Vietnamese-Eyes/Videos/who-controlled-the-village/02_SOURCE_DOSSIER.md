# 02 — Sổ Bằng chứng & Hồ sơ Nguồn (Source Dossier & Evidence Ledger)

<!-- SCHEMA: SOURCE_DOSSIER_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, NICHE_NAME, DATE, STATUS -->
- **Video:** Tập 3 · *Who Controlled the Village?* (`who-controlled-the-village`)
- **Ngách:** AMN-13 · Where They Stood: Vietnam War
- **Ngày lập:** 2026-11-25 <!-- FORMAT: YYYY-MM-DD -->
- **Hồ sơ Định mức Nghiên cứu (`ACTIVE_RESEARCH_PROFILE`):** `LONG-FIT` (≥ 3 tầng nhân quả, ≥ 25–40 tư liệu hình sạch `T1–T6` hoặc kế hoạch `T4/T5`)
- **Phạm vi dùng chung (`00_PROJECT_CONSTITUTION.md` §0):** Kho bằng chứng lõi `F/I/H/U`, `SF-n` và `sources/` dùng chung cho cả `Track EN` (`Channel/`) và `Track VI` (`Channel-vi/` — dùng `images/` làm `Reference Pack`); dữ liệu sau `1975` tuân thủ `[SCOPE-POST]`.
- **Cổng chất lượng:** `QG-2`
- **Trạng thái:** 🟡 Draft (Chờ `01_EDITORIAL_DIRECTION.md` qua `QG-1` trước khi điền nguồn & bằng chứng) <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-2)" -->

Xem [định hướng biên tập](01_EDITORIAL_DIRECTION.md) và quy chuẩn bàn giao tệp của ngách tại [`02_EVIDENCE_RULES.md` §3.1](../../rules/02_EVIDENCE_RULES.md#31-bàn-giao-file-kiểm-tra-sẵn-sàng-nền-tảng--phủ-hình-platform-readiness--visual-coverage) (lập `sources/` + `sources/README.md` và khóa khoảng `In/Out` sạch cho từng clip ngay tại Tầng 2).

---

## 1. Danh mục Nguồn Tài liệu Tham khảo (Source Bibliography)

<!-- REQUIRED: SOURCE_BIBLIOGRAPHY_TABLE -->
<!-- FIELD_SCHEMA: Source_ID (SRC-nn), Source_Type, Author_Title, Year_Era, Local_Path, Reliability -->

| Mã nguồn | Loại nguồn (Sơ cấp / Thứ cấp / Lưu trữ) | Tác giả & Tên tài liệu / Hồ sơ | Năm / Thời kỳ | Lưu trữ cục bộ trong `Evidence/` & `sources/` | Ghi chú & Độ tin cậy |
| :---: | :--- | :--- | :---: | :--- | :--- |
| `SRC-nn1` | [Chờ điền] | [Hồ sơ lưu trữ Việt Nam / Mỹ / Học thuật] | [Năm] | `sources/SRC-nn1_<slug>.pdf` | [Độ tin cậy] |

---

## 2. Sổ Bằng chứng & Đóng băng Phân loại (Evidence Ledger — `RULE-02-FREEZING`)

<!-- REQUIRED: EVIDENCE_LEDGER_TABLE -->
<!-- RULES: Level Freezing enforced; no later layer may inflate certainty. Source conflict calibration per [RED-01]. Every I-n MUST include a <= 5-word Spoken Attribution Alias. Zero narration sentences here. -->
- `F-n` (Fact): Dữ kiện xác thực, có nguồn sơ cấp/thứ cấp độc lập chứng thực rõ ràng.
- `I-n` (Interpretation): Nhận định, đánh giá có chủ thể rõ ràng (bắt buộc có **Spoken Attribution Alias ≤ 5 từ** để Tầng 5 gán nguồn tự nhiên).
- `H-n` (Hypothesis): Giả thuyết còn tranh cãi (bắt buộc ghi rõ các góc nhìn đối lập).
- `U-n` (Unverified / Myth): Giai thoại, lời kể đơn lẻ chưa kiểm chứng (cấm trình bày như sự thật).

| Mã ID | Phân loại | Tuyên bố / Dữ kiện cốt lõi (chỉ ghi sự thật, không mớm lời thoại) | Nguồn (`SRC-xx`) | Vị trí trang / ID / Trích đoạn | Nhãn gán nguồn văn nói (`Spoken Alias ≤ 5 từ`, bắt buộc cho `I-n`) | Xử lý Bất định & Mâu thuẫn nguồn `[RED-01]` |
| :---: | :---: | :--- | :---: | :--- | :--- | :--- |
| `F-01` | Fact | [Chờ điền sau `QG-1`] | — | — | — | — |
| `I-01` | Interpretation | [Chờ điền sau `QG-1`] | — | — | *"[Alias ≤ 5 từ]"* | — |

### 2.1. Nguyên liệu Kể chuyện Sống (Storytelling Fuel — `RULE-02-STORYTELLING-FUEL`)

<!-- REQUIRED: STORYTELLING_FUEL_TABLE -->
<!-- PURPOSE: Cấp nguyên liệu thật cho Hook 0-30s và cảm xúc con người ở Tầng 5 mà không vi phạm [RED-03]. -->

| Mã neo | Loại nguyên liệu (`Verbatim Quote` / `Physical-Visual Contrast`) | Nội dung nguyên bản / Thông số vật lý cụ thể | Mã mệnh đề & Nguồn (`F-n` / `I-n`, `SRC-xx`, trang) | Ứng dụng gợi ý cho Tầng 3–5 (Hook / Twist / Nhân vật) |
| :---: | :--- | :--- | :---: | :--- |
| `SF-01` | `Physical-Visual Contrast` | [Chờ điền] | — | — |
| `SF-02` | `Verbatim Quote` | [Chờ điền] | — | — |

---

## 3. Rà soát Bản quyền, Phân loại Thị giác (`T1–T7`) & Độ phủ Định dạng (`RULE-02-VISUAL-CLASSES`)

<!-- REQUIRED: VISUAL_RIGHTS_TABLE -->
<!-- CLASSIFICATION: T1-ARCHIVE, T2-ILLUSTRATIVE, T3-RESTORED, T4-EXPLANATORY, T5-RECONSTRUCTION, T6-CONTEMPORARY, T7-AI-SYNTH-PROHIBITED -->

| Mã `VA-nn` | Tên tư liệu / Hình ảnh / Bản đồ / Clip | Lớp thị giác (`T1–T6`) | Nguồn & Giấy phép | Trạng thái Quyền | Độ sẵn sàng Kỹ thuật (`Platform Readiness: Độ phân giải >=1080px / LOW-RES, Khung 16:9, Clean In/Out`) |
| :---: | :--- | :---: | :--- | :---: | :--- |
| `VA-01` | [Chờ điền] | `[T1-ARCHIVE]` | — | — | [Chờ kiểm độ phân giải & In/Out] |

- **Kết luận Độ phủ Hình ảnh (`Visual Coverage Verdict`):**
  - *Tổng số tư liệu sạch (`🟢 Tự do sử dụng`, `T1–T6`):* `0` tư liệu (mục tiêu `Profile B Long`: `≥ 25–40` tư liệu hình hoặc kế hoạch `T4/T5`).
  - *Đánh giá độ phủ & Cảnh báo sớm:* Chưa khảo sát (chờ `QG-1`).

---

## 4. Rà soát Khớp nối Cổng QG-2 (Evaluation Matrix — 1:1 Rule Binding)

<!-- REQUIRED: QG2_EVALUATION_CHECKLIST -->
- [ ] `[QG2-CRIT-1]` (`[RULE-02-EVIDENCE]`, `[RULE-02-FREEZING]`): 100% of claims graded (`F/I/H/U`), every `F-n` cites an exact page/ID/excerpt, and Level Freezing holds (zero `I/H/U` inflated to `F-n`).
- [ ] `[QG2-CRIT-2]` (`[RULE-02-UNCERTAINTY]`, `[RULE-02-MULTI-SOURCE-BALANCE]`): Source conflicts calibrated without forced consensus (`[RED-01]`) and multi-source balance meets both niche Layer 0 rules (`[ED-PRIN-05]`) and `LONG-FIT`.
- [ ] `[QG2-CRIT-3]` (`[RULE-02-LOCAL-STORE]`): Every key source archived locally in `Evidence/` or locked with a permanent identifier.
- [ ] `[QG2-CRIT-4]` (`[RULE-02-STORYTELLING-FUEL]`): Every `I-n` carries a `<= 5-word` Spoken Attribution Alias, and Sub-table 2.1 extracts verbatim witness/primary quotes + concrete physical/visual contrasts to support `[RED-03]` downstream.
- [ ] `[QG2-CRIT-5]` (`[RULE-02-RIGHTS-GATE]`, `[RULE-02-VISUAL-CLASSES]`): Visual Table maps `T1`–`T6` (`0` `T7`), flags any `🔴` restricted items for Owner decision, records Platform Readiness (resolution, `16:9` framing, clean `In/Out` clip spans), and states the Visual Coverage Verdict for `LONG-FIT`.
- [ ] `[QG2-CRIT-6]` (`[RULE-02-REVERSE-SYNC]`, `[RULE-02-SEPARATION]`): Layer 1 Reverse-Sync verified (`01_EDITORIAL_DIRECTION.md` updated if anchor/paradox/scope shifted) and zero voice-over narration drafted in the dossier.
- [ ] `[QG2-CRIT-7]` (`Niche-Specific Handoff Binding`): `sources/` + `sources/README.md` + clip `In/Out` locked per `02_EVIDENCE_RULES.md` §3.1.
