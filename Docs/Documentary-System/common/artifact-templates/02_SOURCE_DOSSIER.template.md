# 02 — Sổ Bằng chứng & Hồ sơ Nguồn (Source Dossier & Evidence Ledger)

<!-- SCHEMA: SOURCE_DOSSIER_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, NICHE_NAME, DATE, STATUS -->
- **Video:** {{VIDEO_TITLE}} (`{{VIDEO_SLUG}}`)
- **Ngách:** {{NICHE_NAME}}
- **Ngày lập:** {{DATE}} <!-- FORMAT: YYYY-MM-DD -->
- **Hồ sơ Định mức Nghiên cứu (`ACTIVE_RESEARCH_PROFILE`):** [`SHORT-ONLY` (6–12 mệnh đề, 4–8 tư liệu hình `9:16`) / `LONG-FIT` (bám `Research Budget` & thời lượng tự nhiên) / `DUAL-SPLIT`]
- **Quản lý phiên bản & Hợp đồng Bàn giao Tầng 1 (`Versioning & Upstream Sync`):**
  - `ARTIFACT_VERSION:` `1.0` · `UPSTREAM_VERSIONS:` `01_EDITORIAL_DIRECTION v1.0` · `LAST_VALIDATED:` `{{DATE}}`
  - `PACKAGING_STATUS:` [`PACKAGING-EVIDENCE-COMPATIBLE` / `REVISE_PACKAGING_IN_L1`] · `QG1_CONDITIONS_RESOLVED:` [`N/A (QG-1 PASS)` / `Yes — đóng toàn bộ` / `No — CHẶN Tầng 3`]
- **Cổng chất lượng:** `QG-2`
- **Trạng thái:** {{STATUS}} <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-2)" -->

---

## 1. Danh mục Nguồn Tài liệu Tham khảo (Source Bibliography)

<!-- REQUIRED: SOURCE_BIBLIOGRAPHY_TABLE -->
<!-- FIELD_SCHEMA: Source_ID (SRC-nn), Source_Type, Author_Title, Year_Era, Local_Path, Reliability -->

| Mã nguồn | Ánh xạ `PRE-SRC` (nếu có) | Loại nguồn (Sơ cấp / Thứ cấp / Lưu trữ / Bảo tàng) | Tác giả & Tên tài liệu / Hồ sơ / Hiện vật | Năm / Thời kỳ | Lưu trữ cục bộ trong `Evidence/` (hoặc Permalink / ID vĩnh viễn) | Ghi chú & Độ tin cậy |
| :---: | :---: | :--- | :--- | :---: | :--- | :--- |
| `SRC-nn1` | `PRE-SRC-01` | Sơ cấp (Hồ sơ lưu trữ / Bảo tàng) | [Cơ quan lưu trữ / Bảo tàng], *[Tên hồ sơ / Bản ghi hiện vật]* | [Năm] | `Evidence/SRC-nn1_<slug>.pdf` | Cao (Tư liệu gốc đã xác minh) |
| `SRC-nn2` | — | Sơ cấp (Nhật ký / Lời chứng) | [Tên nhân chứng / Tác giả], *[Tên nhật ký / Biên bản]* | [Năm] | `Evidence/SRC-nn2_<slug>.pdf` | Cao (Chứng nhân trực tiếp) |
| `SRC-nn3` | — | Thứ cấp (Công trình học thuật) | [Tác giả], *[Tên sách / Luận án / Chuyên khảo]* | [Năm] | `Evidence/SRC-nn3_<slug>.pdf` | Cao (Nghiên cứu độc lập) |

---

## 2. Sổ Bằng chứng & Đóng băng Phân loại (Evidence Ledger — `RULE-02-FREEZING`)

<!-- REQUIRED: EVIDENCE_LEDGER_TABLE -->
<!-- RULES: Level Freezing enforced; no later layer may inflate certainty. Source conflict calibration per [RED-01]. Every I-n MUST include a <= 5-word Spoken Attribution Alias. Zero narration sentences here. -->
- `F-n` (Fact): Dữ kiện xác thực, có nguồn sơ cấp/thứ cấp độc lập chứng thực rõ ràng.
- `I-n` (Interpretation): Nhận định, suy luận chuyên gia hoặc nhân chứng (bắt buộc có **Spoken Attribution Alias ≤ 5 từ** để Tầng 5 gán nguồn tự nhiên).
- `H-n` (Hypothesis): Giả thuyết còn tranh cãi (bắt buộc ghi rõ các góc nhìn đối lập).
- `U-n` (Unverified / Myth): Giai thoại, truyền miệng chưa kiểm chứng (cấm trình bày như sự thật).

| Mã ID | Phân loại | Tuyên bố / Dữ kiện cốt lõi (chỉ ghi sự thật, không mớm lời thoại) | Nguồn (`SRC-xx`) | Vị trí trang / ID / Trích đoạn | Nhãn gán nguồn văn nói (`Spoken Alias ≤ 5 từ`, bắt buộc cho `I-n`) | Xử lý Bất định & Mâu thuẫn nguồn `[RED-01]` |
| :---: | :---: | :--- | :---: | :--- | :--- | :--- |
| `F-01` | Fact | [Dữ kiện vật lý / sự kiện đã xác thực] | `SRC-nn1` | [Trang / Mã hồ sơ] | — | ✅ Dữ kiện gốc đã kiểm chứng |
| `I-01` | Interpretation | [Nhận định của chuyên gia / giám tuyển / báo cáo phân tích] | `SRC-nn3` | [Trang / Mục] | *"[Ví dụ: giám tuyển Cleveland / hồ sơ RAND]"* | 💬 Nhận định quy gán rõ chủ thể |
| `H-01` | Hypothesis | [Điểm còn tranh luận giữa các nguồn] | `SRC-nn1`, `SRC-nn3` | [Đối chiếu trang...] | *"[Ví dụ: hai luồng sử liệu]"* | ⚖️ Giữ nguyên hai giả thuyết đối lập |
| `U-01` | Myth | [Giai thoại hoặc lời truyền miệng] | `SRC-nn2` | [Ghi chú nguồn] | *"[Ví dụ: lời truyền địa phương]"* | 📖 Ghi rõ là giai thoại chưa kiểm chứng |

### 2.1. Nguyên liệu Kể chuyện Sống (Storytelling Fuel — `RULE-02-STORYTELLING-FUEL`)

<!-- REQUIRED: STORYTELLING_FUEL_TABLE -->
<!-- PURPOSE: Cấp nguyên liệu thật cho Hook 0-3s/0-30s và cảm xúc con người ở Tầng 5 mà không vi phạm [RED-03]. -->

| Mã neo | Loại nguyên liệu (`Verbatim Quote` / `Physical-Visual Contrast`) | Nội dung nguyên bản / Thông số vật lý cụ thể | Mã mệnh đề & Nguồn (`F-n` / `I-n`, `SRC-xx`, trang) | Ứng dụng gợi ý cho Tầng 3–5 (Hook / Twist / Nhân vật) |
| :---: | :--- | :--- | :---: | :--- |
| `SF-01` | `Physical-Visual Contrast` | [Ví dụ: Lưỡi sắt rèn dài 34,3 cm nhưng ốc xà cừ gắn răng chỉ 1 mm; hoặc 6 xe ủi san phẳng vườn trong 1 buổi sáng] | `F-01` (`SRC-nn1`, tr. X) | Mồi thị giác `0–3 s` / tương phản vật lý |
| `SF-02` | `Verbatim Quote` | *"[Trích nguyên văn câu chữ trong nhật ký / biên bản / lời chứng]"* | `I-01` (`SRC-nn2`, tr. Y) | Mở khóa cảm xúc nhân vật hợp pháp theo `[RED-03]` |

---

## 3. Rà soát Bản quyền, Phân loại Thị giác (`T1–T7`) & Độ phủ Định dạng (`RULE-02-VISUAL-CLASSES`)

<!-- REQUIRED: VISUAL_RIGHTS_TABLE -->
<!-- CLASSIFICATION: T1-ARCHIVE, T2-ILLUSTRATIVE, T3-RESTORED, T4-EXPLANATORY, T5-RECONSTRUCTION, T6-CONTEMPORARY, T7-AI-SYNTH-PROHIBITED -->

| Mã `VA-nn` | Tên tư liệu / Hình ảnh / Bản đồ / Clip | Lớp thị giác (`T1–T6`) | Nguồn & Giấy phép | Trạng thái Quyền | Độ sẵn sàng Kỹ thuật (`Platform Readiness: Độ phân giải, Khung 9:16 vs 16:9, Clean In/Out`) |
| :---: | :--- | :---: | :--- | :---: | :--- |
| `VA-01` | [Ảnh / Hiện vật / Tài liệu gốc] | `[T1-ARCHIVE]` | [Nguồn · Public Domain / CC0] | 🟢 Tự do sử dụng | `[Ví dụ: 2400×3200px · 9:16 crop-safe & 16:9 pan]` |
| `VA-02` | [Bản đồ / Sơ đồ dữ liệu] | `[T4-EXPLANATORY]` | [Đồ họa kênh từ `SRC-nn1`] | 🟢 Tự do sử dụng | `[1920×1080px hoặc 1080×1920px · Animation-ready]` |
| `VA-03` | [Mô phỏng cơ chế / không gian / lộ trình] | `[T5-RECONSTRUCTION]` | [Đồ họa dựng từ thông số `F-02`] | 🟢 Tự do sử dụng | `[Chuẩn khung hình đích]` |
| `VA-04` | [Ảnh báo chí / bản quyền chưa rõ] | `[T1-ARCHIVE]` | [AP / Getty / `Undetermined`] | 🔴 Dừng xin Owner | `[Cần Owner duyệt hoặc thay bằng ảnh mở]` |

- **Kết luận Độ phủ Hình ảnh (`Visual Coverage Verdict`):**
  - *Tổng số tư liệu sạch (`🟢 Tự do sử dụng`, `T1–T6`):* `[n]` tư liệu (so với ngưỡng Format Profile: Short `4–8` / Long `25–40`).
  - *Đánh giá độ phủ & Cảnh báo sớm:* [`PASS — Đủ phủ thời lượng không lặp cảnh` / `[VISUAL-GAP] — Cần bổ sung [X] đồ họa T4/T5 ở Tầng 3–6`]

---

## 4. Rà soát Khớp nối Cổng QG-2 (Evaluation Matrix — 1:1 Rule Binding)

<!-- REQUIRED: QG2_EVALUATION_CHECKLIST -->
- [ ] `[QG2-CRIT-1]` (`[RULE-02-EVIDENCE]`, `[RULE-02-FREEZING]`): 100% of claims graded (`F/I/H/U`), every `F-n` cites an exact page/ID/excerpt, and Level Freezing holds (zero `I/H/U` inflated to `F-n`).
- [ ] `[QG2-CRIT-2]` (`[RULE-02-UNCERTAINTY]`, `[RULE-02-MULTI-SOURCE-BALANCE]`): Source conflicts calibrated without forced consensus (`[RED-01]`) and multi-source balance meets both niche Layer 0 rules and the locked Format Research Profile.
- [ ] `[QG2-CRIT-3]` (`[RULE-02-LOCAL-STORE]`): Every key source archived locally in `Evidence/` or locked with a permanent identifier.
- [ ] `[QG2-CRIT-4]` (`[RULE-02-STORYTELLING-FUEL]`): Every `I-n` carries a `<= 5-word` Spoken Attribution Alias, and Sub-table 2.1 extracts verbatim witness/primary quotes + concrete physical/visual contrasts to support `[RED-03]` downstream.
- [ ] `[QG2-CRIT-5]` (`[RULE-02-RIGHTS-GATE]`, `[RULE-02-VISUAL-CLASSES]`): Visual Table maps `T1`–`T6` (`0` `T7`), flags any `🔴` restricted items for Owner decision, records Platform Readiness (resolution, `9:16` vs `16:9` framing, clean clip spans), and states the Visual Coverage Verdict for the target format.
- [ ] `[QG2-CRIT-6]` (`[RULE-02-REVERSE-SYNC]`, `[RULE-02-SEPARATION]`): `PRE-SRC-xx` leads inherited/mapped to `SRC-nnn`; `Disconfirmation Criteria` & `PACKAGING-EVIDENCE-COMPATIBLE` verified; mandatory `QG-1 CONDITIONAL PASS` conditions resolved (cannot advance to Layer 3 if open); Layer 1 Reverse-Sync executed if anchor/question/engine/scope shifted; zero voice-over narration drafted in the dossier.
- [ ] `[QG2-CRIT-7]` (`Niche-Specific Handoff Binding`): Additional per-video handoff rules in the active niche's `02_EVIDENCE_RULES.md` verified (or explicitly marked `N/A — Standard Niche Archive`).
