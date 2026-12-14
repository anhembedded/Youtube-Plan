# 02 — Sổ Bằng chứng & Hồ sơ Nguồn (Source Dossier & Evidence Ledger)

<!-- SCHEMA: SOURCE_DOSSIER_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, NICHE_NAME, DATE, STATUS -->
- **Video:** The Vietnam War Explained Through Its Major Battles (`vietnam-war-explained-through-major-battles`)
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-12 <!-- FORMAT: YYYY-MM-DD -->
- **Hồ sơ Định mức Nghiên cứu (`ACTIVE_RESEARCH_PROFILE`):** [`SHORT-ONLY` (mặc định lập kế hoạch: `6–12` mệnh đề, `4–8` tư liệu hình hoặc kế hoạch `T4/T5` cho `9:16`) / `LONG-FIT` (bám `Research Budget` & `ESTIMATED_NATURAL_RUNTIME`) / `DUAL-SPLIT`]
- **Quản lý phiên bản & Hợp đồng Bàn giao Tầng 1 (`Versioning & Upstream Sync`):**
  - `ARTIFACT_VERSION:` `1.0` · `UPSTREAM_VERSIONS:` `01_EDITORIAL_DIRECTION v1.0` · `LAST_VALIDATED:` `2026-12-12`
  - `PACKAGING_STATUS:` [`PACKAGING-EVIDENCE-COMPATIBLE` / `REVISE_PACKAGING_IN_L1`] · `QG1_CONDITIONS_RESOLVED:` [`N/A (QG-1 PASS)` / `Yes — đóng toàn bộ` / `No — CHẶN Tầng 3 / HG-1`]
  - `LEVEL_REVISION_LOG:` [`Không có` hoặc ghi rõ ID mệnh đề chỉnh hạng ngay tại Tầng 2 trước khi chốt `QG-2` kèm căn cứ nguồn mới]
- **Cổng chất lượng:** `QG-2`
- **Trạng thái:** 🟡 Draft <!-- ENUM: "🟡 Draft", "PASS", "CONDITIONAL PASS", "REVISE", "HOLD", "PIVOT", "REJECT" -->

---

## 1. Danh mục Nguồn Tài liệu Tham khảo (Source Bibliography)

<!-- REQUIRED: SOURCE_BIBLIOGRAPHY_TABLE -->
<!-- FIELD_SCHEMA: Source_ID (SRC-nn), Pre_SRC, Source_Type, Author_Title, Year_Era, Archive_Status, Local_Path, Independence_Reliability_Critique -->

| Mã nguồn | Ánh xạ `PRE-SRC` | Loại nguồn (Sơ cấp / Thứ cấp / Lưu trữ / Bảo tàng) | Tác giả & Tên tài liệu / Hồ sơ / Hiện vật | Năm / Thời kỳ | Trạng thái lưu trữ (`Archive Status`: `DISCOVERED` / `RETRIEVED` / `LOCAL STORED` / `PERMALINK LOCKED` / `VERIFIED FOR CLAIM`) & Đường dẫn | Độc lập nguồn, Độ tin cậy & Phê bình nguồn sơ cấp (tác giả, bối cảnh, động cơ báo cáo) |
| :---: | :---: | :--- | :--- | :---: | :--- | :--- |
| `SRC-nn1` | `PRE-SRC-01` | Sơ cấp (Hồ sơ lưu trữ / Bảo tàng) | [Cơ quan lưu trữ / Bảo tàng], *[Tên hồ sơ / Bản ghi hiện vật]* | [Năm] | `VERIFIED FOR CLAIM` — `Evidence/SRC-nn1_<slug>.pdf` | Cao · Độc lập với `SRC-nn3`; [ghi rõ bối cảnh lập hồ sơ / giới hạn hành chính] |
| `SRC-nn2` | — | Sơ cấp (Nhật ký / Lời chứng / Văn bản quy phạm) | [Tên nhân chứng / Cơ quan], *[Tên nhật ký / Biên bản]* | [Năm] | `LOCAL STORED` — `Evidence/SRC-nn2_<slug>.pdf` | [Ghi rõ lập trường người viết, khoảng cách thời gian, thiên kiến tiềm ẩn nếu có] |
| `SRC-nn3` | — | Thứ cấp (Công trình học thuật / Kỹ thuật) | [Tác giả], *[Tên sách / Luận án / Chuyên khảo]* | [Năm] | `PERMALINK LOCKED` — `Evidence/SRC-nn3_<slug>.pdf` | Cao · Dẫn chéo nguồn sơ cấp `[...]` *(lưu ý không đếm trùng nếu cùng dựa trên `SRC-nn1`)* |

---

## 2. Sổ Bằng chứng, Khả năng Chứng minh & Đóng băng Phân loại (Evidence Ledger — `RULE-02-FREEZING`)

<!-- REQUIRED: EVIDENCE_LEDGER_TABLE -->
<!-- RULES: Source Entailment & Quantitative Scope enforced; downstream Level Freezing applies across Layers 3-8 (controlled revision inside Layer 2 must be logged above). Priority Storytelling Fuel reads active niche 02_EVIDENCE_RULES.md. Zero narration sentences here. -->
- `F-n` (Fact): Dữ kiện xác thực, được nguồn trực tiếp chứng minh trong đúng phạm vi nêu ra (*không suy diễn quá biên độ nguồn; vắng mặt trong mẫu khảo sát ≠ phủ định toàn cầu*).
- `I-n` (Interpretation): Nhận định, suy luận chuyên gia/nhân chứng (có **Spoken Alias** ngắn gọn ưu tiên `≤ 5 từ`, mở rộng tự nhiên khi cần giữ chính xác chủ thể/thời điểm).
- `H-n` (Hypothesis): Giả thuyết còn tranh cãi (giữ song hành các góc nhìn đối lập, không tự chốt).
- `U-n` (Unverified / Gap / Myth): Giai thoại chưa kiểm chứng hoặc khoảng trống dữ liệu (`GAP` — cấm trình bày như `F-n`).
- *Quy chuẩn định lượng (`Quantitative Scope`):* Mọi dòng `F/I/H` chứa số liệu/tỷ lệ/ngân sách phải ghi rõ trong cột *Loại & Khả năng chứng minh*: `Tử số · Mẫu số/Đơn vị · Gross/Net · Mốc cắt · Ước tính/Khảo sát vs Kiểm đếm (+ sai số)`.

| Mã ID | Phân loại | Tuyên bố / Dữ kiện cốt lõi (chỉ ghi sự thật, không mớm lời thoại) | Loại mệnh đề · Trạng thái chứng minh · Ranh giới phạm vi · Giới hạn nguồn *(và `Quantitative Scope` nếu có số liệu)* | Nguồn (`SRC-xx`) & Trang / ID | Nhãn gán nguồn văn nói (`Spoken Alias`, ưu tiên `≤ 5 từ`) | Xử lý Bất định, Phê bình & Mâu thuẫn `[RED-01]` |
| :---: | :---: | :--- | :--- | :---: | :--- | :--- |
| `F-01` | Fact | [Dữ kiện vật lý / hồ sơ gốc / thông số kỹ thuật] | `Catalog/Physical Fact` · `DIRECTLY ENTAILED` · **Phạm vi:** [chỉ hiện vật/địa phương cụ thể] · **Giới hạn:** [nguồn không chứng minh...] | `SRC-nn1` ([Trang / ID]) | — *(hoặc alias nếu cần rõ chủ thể)* | ✅ Xác minh trực tiếp; không suy rộng ra nhóm/tuyến khác |
| `F-02` | Fact (`Stat`) | [Dữ kiện số liệu, tỷ trọng hoặc mốc thống kê] | `Statistical Metric` · `DIRECTLY ENTAILED` · **Quant Scope:** Tử số `[...]` / Mẫu số `[...]` · `[Gross/Net]` · Mốc `[...]` · `[Báo cáo/Ước tính]` · **Giới hạn:** [không so sánh chéo khác định nghĩa] | `SRC-nn1` ([Trang / Mục]) | *"[nếu cần gắn nguồn số liệu]"* | ✅ Giữ nguyên định nghĩa gốc; tách rõ ước tính vs kiểm đếm |
| `I-01` | Interpretation | [Nhận định của chuyên gia / giám tuyển / cơ quan] | `Expert Interpretation` · `DIRECTLY ENTAILED` · **Phạm vi:** [...] · **Giới hạn:** [nhận định, chưa phải đồng thuận tuyệt đối] | `SRC-nn3` ([Trang / Mục]) | *"[Ví dụ: giám tuyển Cleveland / báo cáo RAND]"* | 💬 Quy gán rõ chủ thể & bối cảnh nguồn |
| `H-01` | Hypothesis | [Điểm còn tranh luận giữa các nguồn] | `Contested Hypothesis` · `PARTIALLY ENTAILED` · **Giới hạn:** [2 luồng lý giải song song] | `SRC-nn1`, `SRC-nn3` | *"[hai luồng sử liệu]"* | ⚖️ Giữ nguyên hai giả thuyết đối lập |
| `U-01` | Gap / Myth | [Khoảng trống hồ sơ hoặc giai thoại chưa kiểm chứng] | `Gap / Unverified` · `GAP` / `Not Established` · **Giới hạn:** [vắng dữ liệu trong mẫu khảo sát ≠ không tồn tại] | `SRC-nn2` ([Ghi chú]) | *"[ghi chú giai thoại/khoảng trống]"* | 📖 Ghi rõ khoảng trống; cấm biến im lặng thành phủ định tuyệt đối |

### 2.1. Nguyên liệu Kể chuyện Thích ứng theo Ngách (Niche-Adaptive Storytelling Fuel — `RULE-02-STORYTELLING-FUEL`)

<!-- REQUIRED: STORYTELLING_FUEL_TABLE -->
<!-- PURPOSE: Đọc nhóm ưu tiên từ `02_EVIDENCE_RULES.md` của ngách đang chạy (AMN-8 / AMN-13 / AMN-14). Trích dẫn lời nói là TÙY CHỌN (`N/A` hợp lệ); khi có trích dẫn phải giữ bối cảnh & lập trường. Không áp đặt phong cách/nhịp kể của Tầng 3–5. -->

| Mã neo | Nhóm nguyên liệu ưu tiên (theo `02_EVIDENCE_RULES.md` ngách) | Nội dung nguyên bản / Cơ chế / Tương phản vật lý | Bối cảnh & Lập trường nguồn *(bắt buộc nếu là trích dẫn; ghi `N/A` nếu không có lời chứng)* | Mã mệnh đề & Nguồn (`F/I/H`, `SRC-xx`, trang) | Tiềm năng gợi mở cho Tầng 3–5 *(không áp đặt)* |
| :---: | :--- | :--- | :--- | :---: | :--- |
| `SF-01` | [`Object/Wear/Provenance` · `Mechanism/Scale` · `Witness/Constraint`] | [Thông số vật lý, cơ chế vận hành, tỷ lệ đối chiếu hoặc chi tiết thực chứng] | `N/A — neo thực chứng vật lý/cơ chế` *(hoặc bối cảnh hồ sơ)* | `F-01` (`SRC-nn1`, tr. X) | Điểm neo trực quan / tương phản quy mô |
| `SF-02` | [`Human Testimony` / `Boundary Condition` / `Misconception` / `Optional Quote`] | *"[Trích nguyên văn nếu thực sự có lời chứng giá trị; hoặc ghi `N/A — không có trích dẫn gốc xác thực`]"* | [Ai nói, với ai, trong hoàn cảnh/lập trường nào; tránh hiểu lầm thành giọng toàn dân] | `I-01` (`SRC-nn2`, tr. Y) | Dẫn chứng thái độ / điều kiện biên |

---

## 3. Rà soát Bản quyền (5 Trạng thái), Vai trò Thị giác (`T1–T8`) & Độ phủ Định dạng (`RULE-02-VISUAL-CLASSES`)

<!-- REQUIRED: VISUAL_RIGHTS_TABLE -->
<!-- CLASSIFICATION: T1-ARCHIVE, T2-ILLUSTRATIVE, T3-RESTORED, T4-EXPLANATORY, T5-RECONSTRUCTION, T6-CONTEMPORARY, T7-AI-SYNTH-PROHIBITED, T8-ILLUSTRATIVE-RECONSTRUCTION -->

| Mã `VA-nn` | Tên tư liệu / Hình ảnh / Bản đồ / Mô hình | Lớp (`T1–T6`, hoặc `T8` nếu track cho phép) | Vai trò bằng chứng · Biến đổi · Giới hạn hiển thị (`Role · Transform · Limitation`) | Nguồn & Giấy phép | Trạng thái Quyền (`CLEARED` / `WITH CONDITIONS` / `UNVERIFIED` / `PERMISSION REQ` / `BLOCKED`) | Độ sẵn sàng Kỹ thuật (`Effective Crop Res · 9:16/16:9 Fit · Clean In/Out`) |
| :---: | :--- | :---: | :--- | :--- | :---: | :--- |
| `VA-01` | [Ảnh / Hiện vật / Tài liệu gốc] | `[T1-ARCHIVE]` | `Direct Proof` · `Raw/Crop` · [hiển thị rõ X; không chứng minh Y] | [Nguồn · PD / CC0] | `🟢 CLEARED` | `[2400×3200px · crop 9:16 vẫn >= 1080px · & 16:9]` |
| `VA-02` | [Ảnh mở cần ghi công / điều kiện] | `[T2-ILLUSTRATIVE]` | `Contextual/Comparative` · `Raw` · [cùng thời kỳ; chú thích bối cảnh] | [Nguồn · `CC BY 4.0`] | `🟢 CLEARED WITH CONDITIONS` *(ghi công tác giả/giấy phép)* | `[3000×2000px · khung 16:9 hoặc contain 9:16]` |
| `VA-03` | [Bản đồ / Sơ đồ cơ chế / Mô phỏng] | `[T4-EXPLANATORY]` / `[T5-RECONSTRUCTION]` | `Explanatory Reconstruction` · `Synthesized` từ `F-01`, `F-02` | [Đồ họa kênh từ nguồn mở] | `🟢 CLEARED` | `[1920×1080px / 1080×1920px · Ngôn ngữ thị giác chính]` |
| `VA-04` | [Tư liệu chưa rõ quyền / All Rights Reserved] | `[T1-ARCHIVE]` | `Direct Proof` · [cần thay hoặc xin Owner trước sản xuất] | [AP / Getty / `Undetermined`] | `🔴 UNVERIFIED` / `🔴 PERMISSION REQUIRED` *(hoặc `🔴 BLOCKED`)* | `[Chỉ tham chiếu nghiên cứu; CHẶN dùng làm cut chính thức nếu chưa gỡ]` |

- **Kết luận Độ phủ Thị giác (`Visual Storytelling Coverage`):**
  - *Tổng quan tư liệu sạch (`🟢 CLEARED` / `🟢 CLEARED WITH CONDITIONS`, `T1–T6`):* `[n]` tư liệu/cảnh dự kiến (đối chiếu tham chiếu lập kế hoạch: Short `~4–8` / Long theo nhịp kể & mật độ `T4/T5`; ưu tiên độ phủ ý niệm & bằng chứng hơn đếm số lượng thuần túy).
  - *Đánh giá độ phủ & Cảnh báo sớm:* [`SUFFICIENT` / `SUFFICIENT WITH T4-T5 VISUAL LANGUAGE` / `[VISUAL-GAP] — cần bổ sung đồ họa/tư liệu thay thế trước HG-1`]

---

## 4. Rà soát Khớp nối & Phán quyết Cổng QG-2 (Evaluation Matrix — Multi-Status Gate)

<!-- REQUIRED: QG2_EVALUATION_CHECKLIST -->
- [ ] `[QG2-CRIT-1]` (`[RULE-02-EVIDENCE]`, `[RULE-02-FREEZING]`): 100% of claims graded (`F/I/H/U`) with **Claim Nature**, **Entailment Status**, **Scope Boundary**, **Evidence Limitation**, and **`Quantitative Scope`** (on all statistical claims); absence-of-evidence never inverted into false universal negation; `Level Freezing` intact (`0` unverified claims asserted as Fact; any Layer 2 revisions logged).
- [ ] `[QG2-CRIT-2]` (`[RULE-02-UNCERTAINTY]`, `[RULE-02-MULTI-SOURCE-BALANCE]`): Primary-source bias/context critiqued, source conflicts calibrated (`[RED-01]`), and **Source Independence** verified per niche Layer 0 rules (shared lineages not double-counted; uncontested single-catalog facts distinguished from multi-source claims).
- [ ] `[QG2-CRIT-3]` (`[RULE-02-LOCAL-STORE]`): Every key source tracks `Archive Status` (`LOCAL STORED` / `PERMALINK LOCKED` / `VERIFIED FOR CLAIM`) in `Evidence/`, with zero unverified/HTTP-blocked leads misrepresented as verified local records.
- [ ] `[QG2-CRIT-4]` (`[RULE-02-STORYTELLING-FUEL]`): Spoken Attribution tags prioritize clarity & accuracy (`<= 5 words` preferred where clear) on `I-n`; Sub-table 2.1 extracts niche-priority Storytelling Fuel per niche `02_EVIDENCE_RULES.md` (quotes strictly optional / `N/A` allowed; `Speaker Stance & Context` preserved on every quote used).
- [ ] `[QG2-CRIT-5]` (`[RULE-02-RIGHTS-GATE]`, `[RULE-02-VISUAL-CLASSES]`): Visual Table maps `T1`–`T6` (plus `T8-ILLUSTRATIVE-RECONSTRUCTION` only on authorized illustration tracks; `0` `T7`), assigns exact 5-state rights status (`CLEARED` .. `BLOCKED`) keeping research leads separate from cleared assets, records **Evidence Role & Transformation** + effective crop resolution, and verifies **Visual Storytelling Coverage** (supporting `T4/T5` primary visual language when appropriate).
- [ ] `[QG2-CRIT-6]` (`[RULE-02-REVERSE-SYNC]`, `[RULE-02-SEPARATION]`): `PRE-SRC-xx` mapped to `SRC-nn`; `Disconfirmation Criteria` & `PACKAGING-EVIDENCE-COMPATIBLE` checked; `QG-1 CONDITIONAL PASS` status honestly resolved or flagged; bounded Layer 2 facts synced (major `PIVOT`/`REJECT` escalated); zero voice-over prose drafted and Director creative freedom preserved.
- [ ] `[QG2-CRIT-7]` (`Niche-Specific Handoff Binding`): Additional per-video handoff rules in active niche `02_EVIDENCE_RULES.md` verified (or `N/A — Standard Niche Archive`).

### Phán quyết Cổng `QG-2` (`QG-2` Gate Verdict & Condition Register)
- **Trạng thái cổng `QG-2`:** [`PASS` / `CONDITIONAL PASS` / `REVISE` / `HOLD` / `PIVOT` / `REJECT`]
- **Điều kiện còn mở *(nếu `CONDITIONAL PASS` / `HOLD`, ghi rõ; CẤM vượt quá `HG-1`/Tầng 3 khi mệnh đề lõi hoặc tài sản `🔴` đang dùng chưa giải quyết)*:**
  - *Hạng mục chưa đóng:* [`N/A` hoặc mô tả rõ giới hạn phi-cốt lõi / tài sản thay thế `VA-xx`] · *Tầng chịu trách nhiệm:* [`Layer 2` / `Layer 3`] · *Bằng chứng/hành động cần có:* [...] · *Ngưỡng đạt:* [...] · *Hướng xử lý nếu không đạt:* [...]
