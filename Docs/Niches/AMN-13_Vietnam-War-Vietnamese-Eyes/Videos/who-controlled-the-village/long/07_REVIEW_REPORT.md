# 07 — Báo cáo Phản biện Độc lập 5 Vai (Five-Role Review Report)

<!-- SCHEMA: REVIEW_REPORT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS, HG2_APPROVAL -->
- **Video:** Tập 3 · *Who Controlled the Village?* (`who-controlled-the-village`)
- **Định dạng:** Bản dài `16:9` <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Phản biện Khóa theo Định dạng (`ACTIVE_REVIEW_PROFILE`):** `Profile B: Long 16:9` (`0:00–0:30` xác nhận Title/Thumbnail + cầu nối series `≤ 45 s` · Open Loop mỗi `~2–3 phút` · 80% Conversational Tension / 20% Climax & tương phản `S/M/L` trần `25` từ · khoảng lặng `1.0–2.5 s` giữ Room Tone `-36 dB` · `60–90 s` Moving Preview)
- **Track & Giọng điệu Kiểm định:** `Track EN (Channel/)` (`International-EN`) · `VOICE_PERSONA: Restrained, Grounded & Dignified`
- **Giai đoạn Kiểm định (`RULE-07-IDEA-LEVEL`):** `Idea Stage` (trước khi thu giọng thật & dựng bản cuối; các thông số phụ thuộc file giọng/render thật ghi `chờ giọng` / `chờ dựng`)
- **Tính độc lập ngữ cảnh (`RULE-07-INDEPENDENCE`):** [Xác nhận phiên phản biện độc lập với phiên viết kịch bản/storyboard]
- **Ngách:** AMN-13 · Where They Stood: Vietnam War
- **Ngày lập:** 2026-11-25 <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-7` (trước khi trình 🔴 **HUMAN GATE 2**)
- **Kết luận:** 🟡 Draft <!-- ENUM: "🟡 REVISE", "🟢 PASS (QG-7)", "🔴 BLOCKED" -->

---

## 0. Kết quả Sàng lọc Cơ học Trước Phản biện (Mechanical Screening Summary)

| Công cụ / Hạng mục kiểm cơ học | Kết quả chạy thực tế | Bằng chứng / Ghi chú xử lý |
| :--- | :---: | :--- |
| `check_narration.py` (Độ dài câu, chuỗi đồng độ dài `S/M/L`, từ nối, AI opener) | [Chờ chạy] | `Sentence lengths:` [Kiểm `0` chuỗi `> 3` câu `M`/`L` liên tiếp & trần `≤ 25` từ] |
| `craft_signals.py` (Tín hiệu nhịp dựng, chữ trên hình, đa dạng hiệu ứng) | [Chờ chạy] | [Tóm tắt `CR-01..CR-12`: `PROBLEM` vs `JUSTIFIED`] |
| `check_stock.py` & Khung xem trước `preview/Sxx_preview.jpg` | [Chờ chạy] | [Xác nhận `100%` shot có frame xem trước & `0` file thiếu] |
| Moving Preview `60–90 s` (`QG-6`) | [Chờ kiểm] | [Xem liên tục đoạn `60–90 s` có lời & phụ đề] |

---

## 1. Đánh giá từ 5 Vai Phản biện Độc lập (`RULE-07-NO-RUBBER-STAMP`)

<!-- REQUIRED: FIVE_ROLE_REVIEWS -->

### Vai 1: Thẩm tra viên Dữ kiện, Sự thật & Quy gán Văn nói (`Fact, Evidence & Spoken Attribution Auditor`)
<!-- REQUIRED: FACT_AUDIT_REPORT -->
- **Đối chiếu `05_SCRIPT.md`, Nhãn hình `06` & `Episode-Research-Notes.md` với `02_SOURCE_DOSSIER.md` (`F/I/H/U`):** [Kiểm Level Freezing `100%`, phạm vi `[SCOPE-MAIN]` / `[SCOPE-PRE]` / `[SCOPE-POST]`]
- **Kiểm tra `[RED-03]` & `Storytelling Fuel (SF-n)`:** [Xác nhận mọi cảm xúc/trích dẫn neo vào `SF-n` trong `02_SOURCE_DOSSIER.md` §2.1]
- **Kiểm tra Quy gán `[I-n]` gọn theo `Spoken Attribution Alias (≤ 5 từ)`:** [Xác nhận không lặp mệnh đề học thuật kiểu Wikipedia]

### Vai 2: Nhà phê bình Giữ chân, Tự sự & Văn nói cho Tai nghe (`Retention, Narrative & Ear-Readiness Critic`)
<!-- REQUIRED: NARRATIVE_CRITIC_REPORT -->
- **Cầu nối Đóng gói → Mở đầu (`01_EDITORIAL_DIRECTION.md` §2 → `B01`/`S01`) & Cầu nối Series (`≤ 45 s`):** [Xác nhận `0:00–0:30` Click-Promise Validation, không dùng AI-cliché opener]
- **Kiểm toán Open Loops (`~2–3m`, `~5–6m`, `~8–9m`), Climax (`85–92%`) & Fast Exit (`≤ 50 s`):** [Dẫn mã `Beat` cụ thể]
- **Giọng kể `VOICE_PERSONA`, 80/20 `Conversational Tension` & Tương phản `S/M/L`:** [Kiểm `Sentence lengths:` của `check_narration.py`, chống bi lụy hóa hay giọng quân sự khô cứng]
- **Giải mã Điểm mù cho `Track EN` (`International-EN`) & `[ED-PRIN-06]`:** [Kiểm 5 cầu nối quốc tế, ngân sách `≤ 3` vùng bản đồ, và bảng Anti-Overlap vs Tập 1 & Tập 2]

### Vai 3: Người bảo vệ Tầm nhìn Đạo diễn & Bản đồ Khoảng lặng (`Director Vision & Silence Guardian`)
<!-- REQUIRED: VISION_GUARDIAN_REPORT -->
- **Độ khớp `03_DIRECTOR_BLUEPRINT.md` (`HG-1`):** [Kiểm `Macro ↔ Micro`, đủ 5 chiều `[HUM-SCHEMA]` và `SF-n` Sensory Anchors]
- **Kiểm toán Bản đồ Khoảng lặng (`1.0–2.5 s`, `-36 dB` Room Tone) & Nhạc nền (`BGM` đổi sắc thái + `BGM-11` tách riêng):** [Dẫn mã `Beat`/`Shot`]
- **Bàn giao `Selected Sources` & End Screen (`Series §0.6–0.7`):** [Kiểm khớp Module 2]

### Vai 4: Kỹ sư Khả thi Sản xuất, Khung hình & Xem Tắt tiếng (`Production Viability, Frame & Mute-Comprehension Engineer`)
<!-- REQUIRED: PRODUCTION_VIABILITY_REPORT -->
- **Kiểm tra `preview/Sxx_preview.jpg` (`F-1..F-4`), `Platform Readiness` & `FX-17` `fit: "contain"`:** [Xác nhận không dùng ảnh `LOW-RES` toàn khung thiếu xử lý]
- **Kiểm tra Bản đồ `FX-08` (`CH-12`) & Moving Preview `60–90 s` (`[QG7-CRIT-7]`):** [Xác nhận 100% bản đồ tự hiểu khi tắt tiếng + có animation và moving preview mượt]
- **Danh mục hoãn sang Tầng 8 (`chờ giọng` / `chờ dựng`):** [Liệt kê rõ]

### Vai 5: Chuyên viên Chính sách Nền tảng, Bản quyền & Chống Slideshow (`Platform Policy, Rights & Anti-Slideshow Specialist`)
<!-- REQUIRED: POLICY_COPYRIGHT_REPORT -->
- **Phân loại tư liệu (`T1–T6`, `0` `T7`) & Bản quyền 100%:** [Kiểm quyền `VA-nn` & `BGM/SFX` khớp `02_SOURCE_DOSSIER.md`]
- **Minh bạch AI, `CH-9` & Chống Slideshow / Hộp chữ `FX-07` lặp thoại:** [Xác nhận `0` chuỗi `FX-07` lặp thoại, `0` nền `#0F1216` trơ, `Research Notes` sẵn sàng]

---

## 2. Bảng Tổng hợp Khuyết tật & Phương án Xử lý (`6-Field Defect Log`)

<!-- REQUIRED: DEFECT_LOG_TABLE -->
<!-- FIELD_SCHEMA: Error_ID, Location, Reviewer_Role, Severity (Critical/Major/Minor), Defect_And_Mechanism, Consequence, Proposed_Fix, Trade_Off, Status -->

| Mã lỗi | Vị trí (`Beat` / `Shot` / `Line`) | Vai phản biện | Mức độ (`Critical` / `Major` / `Minor`) | Mô tả lỗi & Cơ chế gốc | Hệ quả nếu giữ nguyên | Đề xuất xử lý | Đánh đổi (Trade-off) | Trạng thái |
| :---: | :--- | :--- | :---: | :--- | :--- | :--- | :--- | :---: |
| `ERR-01` | [Chờ phản biện] | — | — | — | — | — | — | — |

---

## 3. Khuyến nghị Quay lui & Nhật ký Khắc phục (`Backtrack Routing & Resolution`)

<!-- REQUIRED: BACKTRACK_EVALUATION -->
- [ ] Không cần quay lui hệ thống.
- [ ] **Quay lui về Tầng 1 (`QG-1`):** Lệch Packaging / Nghịch lý 3 vế / Anti-Overlap Tập 1–2–3.
- [ ] **Quay lui về Tầng 2 (`QG-2`):** Thiếu dữ kiện, `Spoken Alias`, `SF-n` hoặc `[VISUAL-GAP]`.
- [ ] **Quay lui về Tầng 3 (`QG-3`):** Hỏng Open-Loop / Silence Map hoặc thiếu chiều `[HUM-SCHEMA]`.
- [ ] **Quay lui về Tầng 4 (`QG-4`):** Vỡ cấu trúc phân đoạn hoặc mất cân đối Beat.
- [ ] **Quay lui về Tầng 5 (`QG-5`):** Thoại mang giọng văn viết/bi lụy, thiếu tương phản `S/M/L` hoặc lặp cụm gán nguồn `[I-n]`.
- [ ] **Quay lui về Tầng 6 (`QG-6`):** Lỗi khung preview, bản đồ tĩnh, moving preview trượt slideshow hoặc hộp chữ `FX-07` lặp lời thoại.

---

## 4. Rà soát Khớp nối Cổng QG-7 (`Evaluation Matrix — 1:1 Rule Binding`)

<!-- REQUIRED: QG7_EVALUATION_CHECKLIST -->
- [ ] `[QG7-CRIT-1]` (`[RULE-07-INDEPENDENCE]`, `[RULE-07-IDEA-LEVEL]`, `[RULE-07-NO-RUBBER-STAMP]`): Independent context review at Idea Stage (`chờ giọng` / `chờ dựng` separated); all 5 roles cite concrete Beat/Shot/Claim/Asset IDs + mechanical outputs (`check_narration.py`, `craft_signals.py`, `check_stock.py`, `preview/`).
- [ ] `[QG7-CRIT-2]` (`[RULE-07-FORMAT-RETENTION-AUDIT]`): Passes `Profile B: Long 16:9` — `0:00–0:30` Click-Promise + Standalone Bridge (`≤ 45 s`), Open Loops (`~2–3m`, `~5–6m`, `~8–9m`), Conversational Tension & `S/M/L` contrast (`<= 3` same-bucket runs, ceiling `<= 25` words), `1.0–2.5 s` Silence Map, and `Track EN` blind-spot calibration.
- [ ] `[QG7-CRIT-3]` (`[RULE-07-DEFECT-SCHEMA]`, `[RULE-07-ZERO-TOLERANCE]`): 100% findings logged with 6 fields + severity; `0` unresolved `Critical` or `Major` defects remain.
- [ ] `[QG7-CRIT-4]` (`[RULE-07-RED-LINES]`): Zero `[RED-*]` / `[BAN-*]` breaches (`F/I/H/U` frozen, `[RED-03]` grounded in `SF-n`, `<= 5-word` Spoken Aliases, `0` `T7`, `100%` `T1–T6` rights & Platform Readiness cleared).
- [ ] `[QG7-CRIT-5]` (`Role 4 & Role 5 Platform Viability`): `[RULE-06-MAP-SELF-EXPLANATORY]` (mute-readable + animated), AI/C2PA transparency, `0` consecutive `FX-07` / static slideshow runs.
- [ ] `[QG7-CRIT-6]` (`Niche Public Research Notes`): Major claims & on-screen labels trace accurately to `Episode-Research-Notes.md` and `02_SOURCE_DOSSIER.md`.
- [ ] `[QG7-CRIT-7]` (`Niche Moving Preview`): `60–90 s` continuous moving preview watched and verified free of static slideshow/asset-gap defects.
- [ ] `[QG7-CRIT-8]` (`[RULE-07-HUMAN-GATE-2]`): Owner formal approval recorded (`PASS 🔴 HG-2`) before voice synthesis or final build begins.

### Quyết định của Hội đồng Phản biện (`QG-7 Verdict`)
- **Kết luận của Hội đồng:** [`🟢 PASS (QG-7)` / `🟡 REVISE` / `🔴 BLOCKED`]
- **Ngày ra quyết định:** [YYYY-MM-DD]

---

## 5. Phê duyệt Cổng Cứng của Người phụ trách (`Owner Sign-off — 🔴 HG-2`)

<!-- REQUIRED: OWNER_HG2_BLOCK -->
- [ ] Phê duyệt Gói Tiền kỳ hoàn chỉnh để mở khóa Tầng 8 (Thu/sinh giọng thật & Dựng bản cuối).
- **Ý kiến chỉ đạo của Owner:** [Chờ phản biện `QG-7`]
- **Ngày duyệt:** [YYYY-MM-DD]
- **Người duyệt:** Nathan Tran
