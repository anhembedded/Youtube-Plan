# 07 — Báo cáo Phản biện Độc lập 5 Vai (Five-Role Review Report)

<!-- SCHEMA: REVIEW_REPORT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS, HG2_APPROVAL -->
- **Video:** {{VIDEO_TITLE}} (`{{VIDEO_SLUG}}`)
- **Định dạng:** {{FORMAT}} <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Phản biện Khóa theo Định dạng (`ACTIVE_REVIEW_PROFILE`):** [`Profile A: Short 9:16 (0–3s mute hook & 0–15s anti-admin · 10–15s lock-in & 45–60% mid-shift · trần câu 15–18 từ · tối đa 1 khoảng lặng 0.8–1.5s ở twist cuối)` / `Profile B: Long 16:9 (0–30s xác nhận Title/Thumbnail · Open Loop mỗi 2–3 phút · Conversational Tension & nhịp sóng · khoảng lặng 1.0–2.5s có Room Tone -36 dB)`]
- **Giai đoạn Kiểm định (`RULE-07-IDEA-LEVEL`):** `Idea Stage` (trước khi thu giọng thật & dựng bản cuối; các thông số phụ thuộc file giọng/render thật được ghi `chờ giọng` / `chờ dựng`)
- **Tính độc lập ngữ cảnh (`RULE-07-INDEPENDENCE`):** [Xác nhận phiên phản biện độc lập với phiên viết kịch bản/storyboard]
- **Ngách:** {{NICHE_NAME}}
- **Ngày lập:** {{DATE}} <!-- FORMAT: YYYY-MM-DD -->
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.0` · `UPSTREAM_VERSIONS: 01–06` · `LAST_VALIDATED: {{DATE}}`
- **Cổng chất lượng:** `QG-7` (trước khi trình 🔴 **HUMAN GATE 2**)
- **Kết luận:** {{STATUS}} <!-- ENUM: "🟡 REVISE", "🟢 PASS (QG-7)", "🔴 BLOCKED" -->

---

## 0. Kết quả Sàng lọc Cơ học Trước Phản biện (Mechanical Screening Summary)

| Công cụ / Hạng mục kiểm cơ học | Kết quả chạy thực tế | Bằng chứng / Ghi chú xử lý |
| :--- | :---: | :--- |
| `check_narration.py` (Độ dài câu, chuỗi câu đồng độ dài, từ nối công thức, AI opener) | [`0 REVIEW` / `n REVIEW (đã giải trình)`] | `Sentence lengths:` [Dán chuỗi độ dài câu & kiểm tra không quá 3 câu cùng nhóm độ dài liên tiếp] |
| `craft_signals.py` (Tín hiệu nhịp dựng, chữ trên hình, độ đa dạng hiệu ứng) | [`PASS` / `n cảnh báo đã phân loại PROBLEM / JUSTIFIED`] | [Tóm tắt các mã `CR-nn`] |
| `check_stock.py` & Khung xem trước `preview/Sxx_preview.jpg` | [`100% shot có frame xem trước, 0 thiếu file`] | [Tổng số shot `S01..Snn` đã mở kiểm bằng mắt] |

---

## 1. Đánh giá từ 5 Vai Phản biện Độc lập (`RULE-07-NO-RUBBER-STAMP` — Bắt buộc dẫn mã Beat / Shot / Claim / Asset)

<!-- REQUIRED: FIVE_ROLE_REVIEWS -->

### Vai 1: Thẩm tra viên Dữ kiện, Sự thật & Quy gán Văn nói (Fact, Evidence & Spoken Attribution Auditor)
<!-- REQUIRED: FACT_AUDIT_REPORT -->
- **Đối chiếu `05_SCRIPT.md` & Nhãn hình `06` với `02_SOURCE_DOSSIER.md` (`F/I/H/U`):** [Dẫn các mã `Beat`, `F-n`, `I-n`, `H-n`, `U-n` đã kiểm; xác nhận `0` lỗi thổi phồng độ chắc chắn, đặc biệt ở câu Hook `0–3 s` / `0–30 s`]
- **Kiểm tra `[RED-03]`, Giới hạn Nguồn & `Niche-Adaptive Storytelling Fuel (SF-n)`:** [Xác nhận lời thoại giữ nguyên `Scope Boundary` / `Evidence Limitation` / `Quantitative Scope`; cảm xúc/trích dẫn neo đúng `SF-n` và bối cảnh `Speaker Stance` — `N/A` trích dẫn hợp lệ với chủ đề cơ chế/khuyết danh]
- **Kiểm tra Quy gán `[I-n]` gọn theo `Spoken Attribution Alias`:** [Xác nhận kịch bản dùng `Spoken Alias` (ưu tiên `≤ 5 từ`, linh hoạt theo độ rõ) hoặc gán nguồn cấp đoạn/beat, không lặp cụm rào đón kiểu Wikipedia trong từng câu lẻ]

### Vai 2: Nhà phê bình Giữ chân, Tự sự & Văn nói cho Tai nghe (Retention, Narrative & Ear-Readiness Critic)
<!-- REQUIRED: NARRATIVE_CRITIC_REPORT -->
- **Cầu nối Đóng gói → Mở đầu (`Packaging-to-Opening Bridge` so với `01_EDITORIAL_DIRECTION.md` §3 & `PACKAGING-LOCKED` ở `03`):** [Đối chiếu `Beat B01` / `Shot S01` với Title & Thumbnail / Visual Hook; xác nhận không mở kiểu nhãn bảo tàng trong `0–15 s` (Short) và không dùng câu mở rập khuôn AI]
- **Kiểm toán Mốc Giữ chân & Open Loops theo `ACTIVE_REVIEW_PROFILE`:** [Dẫn mã `Beat` cụ thể cho mốc `10–15 s` Lock-in & `45–60%` Mid-Shift (Short), hoặc các mốc `Mini-Payoff + Open Loop` mỗi `~2–3 phút` (Long)]
- **Giọng kể `Conversational Tension` & Tương phản Độ dài Câu:** [Đánh giá tỷ lệ văn nói giàu sức căng (~80%) vs. cao trào điện ảnh (~20%); đối chiếu chuỗi độ dài câu từ `check_narration.py`]
- **Phúc kiểm Giả định Khán giả & Chứng cứ (`AA-01`..`AA-24`, [D-160](../../../Decisions/D-160_channel-wide-audience-assumption-audit-aa01-to-aa12.md)) theo `Audience Contract` (`01` §1.1) & `AX`:** [Đánh giá độc lập tách bạch khỏi `AX` / Retention / Editorial, đối chiếu với `Channel/Subject Familiarity` & `Prior Knowledge Floor/Ceiling`; dẫn các dòng `Beat/Câu` (`AA-01..21`), kiểm khớp thời lượng từng Beat (`AA-23`), đồng bộ Pass Log (`AA-22`), kiểm `AA-07`/`AA-24` trên `preview/` và kiểm `Mandatory Counter-Evidence` (`01` §5) không bị bỏ sót]

### Vai 3: Người bảo vệ Tầm nhìn Đạo diễn & Bản đồ Khoảng lặng (Director Vision & Silence Guardian)
<!-- REQUIRED: VISION_GUARDIAN_REPORT -->
- **Độ khớp với `03_DIRECTOR_BLUEPRINT.md` (`HG-1`):** [Kiểm tra cân bằng 2 trục `Macro ↔ Micro`, triển khai `2–3` Sensory Anchors (`SF-n`), và ẩn dụ thị giác vượt lên trên minh họa chữ đơn thuần]
- **Kiểm toán Bản đồ Khoảng lặng theo Định dạng (`Format-Safe Silence Map`):** [Short: xác nhận tối đa `1` khoảng lặng `0.8–1.5 s` ở cú lật cuối và `0` khoảng lặng giữa bài `>= 1.0 s`; Long: xác nhận các khoảng lặng `1.0–2.5 s` có Room Tone `-36 dB` đặt đúng sau bước ngoặt]
- **Bàn giao CTA / Màn hình kết:** [Xác nhận khớp với Module 2 của Blueprint và tạo động lực tương tác thật]

### Vai 4: Kỹ sư Khả thi Sản xuất, Khung hình & Xem Tắt tiếng (Production Viability, Frame & Mute-Comprehension Engineer)
<!-- REQUIRED: PRODUCTION_VIABILITY_REPORT -->
- **Kiểm tra trực tiếp `preview/Sxx_preview.jpg` (4 tiêu chí F-1..F-4) & `Platform Readiness`:** [Trích dẫn ít nhất 2–3 shot tiêu biểu đã soi; xác nhận không dùng ảnh `LOW-RES` làm hero shot toàn khung mà thiếu xử lý `T3`/`contain`]
- **Kiểm tra Tắt tiếng (`Silent-Scroll 0–3 s` trên Short & `[RULE-06-MAP-SELF-EXPLANATORY]` trên Bản đồ `FX-08`):** [Xác nhận `S01` gây tò mò ngay cả khi tắt tiếng, chữ không đè vùng an toàn `9:16`, và 100% shot bản đồ tự hiểu khi tắt tiếng + có animation rõ ràng]
- **Các hạng mục ghi nhận `chờ giọng` / `chờ dựng` cho Tầng 8:** [Liệt kê rõ các thông số sẽ đo trên file thu thật và bản render cuối]

### Vai 5: Chuyên viên Chính sách Nền tảng, Bản quyền & Chống Slideshow (Platform Policy, Rights & Anti-Slideshow Specialist)
<!-- REQUIRED: POLICY_COPYRIGHT_REPORT -->
- **Phân loại tư liệu (`T1–T6`, cấm `T7`) & Pháp lý Bản quyền:** [Xác nhận 100% `VA-nn` và `BGM/SFX` có nguồn sạch hoặc đã được Owner duyệt; `0` `T7`]
- **Minh bạch AI, Truy vết `Research Notes` & Chống lỗi *Inauthentic / Repetitious Content*:** [Xác nhận quy tắc khai báo AI/`C2PA`, truy vết nguồn công khai (nếu ngách yêu cầu) và xác nhận không có chuỗi slide tĩnh hay hộp chữ `FX-07` lặp lời thoại]

---

## 2. Bảng Tổng hợp Khuyết tật & Phương án Xử lý (6-Field Defect Log — `RULE-07-DEFECT-SCHEMA`)

<!-- REQUIRED: DEFECT_LOG_TABLE -->
<!-- FIELD_SCHEMA: Error_ID, Location, Reviewer_Role, Severity (Critical/Major/Minor), Defect_And_Mechanism, Consequence, Proposed_Fix, Trade_Off, Status -->

| Mã lỗi | Vị trí (`Beat` / `Shot` / `Line`) | Vai phản biện | Mức độ (`Critical` / `Major` / `Minor`) | Mô tả lỗi & Cơ chế gốc | Hệ quả nếu giữ nguyên | Đề xuất xử lý | Đánh đổi (Trade-off) | Trạng thái |
| :---: | :---: | :---: | :---: | :--- | :--- | :--- | :--- | :---: |
| `ERR-01` | [Ví dụ: `B01` / `S01`] | [Role 1–5] | [Critical / Major / Minor] | [Mô tả lỗi & cơ chế gốc] | [Tác động tới giữ chân / độ tin cậy / bản quyền] | [Hướng sửa cụ thể] | [Chi phí / ảnh hưởng dây chuyền] | [`Open` / `🟢 Đã sửa`] |

---

## 3. Khuyến nghị Quay lui & Nhật ký Khắc phục (Backtrack Routing & Resolution)

<!-- REQUIRED: BACKTRACK_EVALUATION -->
- [ ] Không cần quay lui hệ thống (Đã sửa trực tiếp tại Tầng 5/6 và phúc kiểm đạt 100%).
- [ ] **Quay lui về Tầng 1 (`QG-1`):** Lệch Packaging / `Narrative Engine` / `Mandatory Counter-Evidence` / Góc tiếp cận.
- [ ] **Quay lui về Tầng 2 (`QG-2`):** Thiếu dữ kiện, thiếu `Spoken Alias` / `Storytelling Fuel (SF-n)` hoặc thủng `[VISUAL-GAP]`.
- [ ] **Quay lui về Tầng 3 (`QG-3`):** Hỏng bản đồ Open-Loop / Silence Map hoặc chệch tầm nhìn `HG-1`.
- [ ] **Quay lui về Tầng 4 (`QG-4`):** Vỡ cấu trúc phân đoạn hoặc mất cân đối thời lượng Beat.
- [ ] **Quay lui về Tầng 5 (`QG-5`):** Thoại mang giọng văn viết/bách khoa, thiếu tương phản độ dài câu hoặc lặp cụm gán nguồn `[I-n]`.
- [ ] **Quay lui về Tầng 6 (`QG-6`):** Lỗi khung hình preview, bản đồ tĩnh/không tự hiểu khi tắt tiếng, hoặc hộp chữ `FX-07` lặp lời thoại.

---

## 4. Rà soát Khớp nối Cổng QG-7 (Evaluation Matrix — 1:1 Rule Binding)

<!-- REQUIRED: QG7_EVALUATION_CHECKLIST -->
- [ ] `[QG7-CRIT-1]` (`[RULE-07-INDEPENDENCE]`, `[RULE-07-IDEA-LEVEL]`, `[RULE-07-NO-RUBBER-STAMP]`): Review executed in an independent context at the Idea Stage (`chờ giọng` / `chờ dựng` separated cleanly); all 5 roles cite concrete Beat, Shot, Claim (`F/I/H/U`), and Asset (`VA-n`) IDs plus mechanical tool outputs (`check_narration.py`, `craft_signals.py`, `check_stock.py`, and `preview/Sxx_preview.jpg` inspection).
- [ ] `[QG7-CRIT-2]` (`[RULE-07-FORMAT-RETENTION-AUDIT]`, `D-160`): Package passes the locked **Format Review Profile** — Packaging-to-Opening Bridge (`01` → `05`/`06`), Anti-Admin/Anti-AI-Cliché Opening, Retention Checkpoints (`10–15 s` & `45–60%` for Short; `~2–3 min` Open Loops for Long), Conversational Tension & sentence-length contrast (`<= 3` consecutive same-bucket sentences), format-safe Silence Map, `[TARGET_AUDIENCE]` blind-spot calibration, and independent novice-listener & fidelity verification of `AA-01`..`AA-24` (`0` unresolved `High` gaps, `AA-07`/`AA-24` verified on preview frames, Pass Log & per-beat runtime reconciled).
- [ ] `[QG7-CRIT-3]` (`[RULE-07-DEFECT-SCHEMA]`, `[RULE-07-ZERO-TOLERANCE]`): 100% of findings logged with all 6 fields + severity; `0` unresolved `Critical` or `Major` defects remain.
- [ ] `[QG7-CRIT-4]` (`[RULE-07-RED-LINES]`): Zero violations of Layer 0 `[RED-*]` or `[BAN-*]` (100% `F/I/H/U` level-freezing intact, `[RED-03]` emotions grounded in `SF-n` quotes, `[I-n]` uses concise Spoken Aliases, `0` `T7` synthetic fakes, and `100%` `T1–T6` visual/audio rights & Platform Readiness cleared).
- [ ] `[QG7-CRIT-5]` (`Role 4 & Role 5 Platform Viability`): Confirmed `9:16` silent-scroll `0–3 s` comprehension & UI safe zones (for Shorts), `[RULE-06-MAP-SELF-EXPLANATORY]` (mute-readable + animated) on all map shots, plus AI disclosure and anti-slideshow / anti-redundant-text-card (`FX-07`) compliance.
- [ ] `[QG7-CRIT-6]` (`Niche Public Research Notes`): Where required by the niche, major claims in narration and on-screen labels trace accurately to cited passages in the public Research Notes and `02_SOURCE_DOSSIER.md` (else marked `N/A`).
- [ ] `[QG7-CRIT-7]` (`Niche Moving Preview`): Where required by the active niche's visual standard (e.g. long-form explanatory sequences), the `QG-6` moving preview was watched and verified free of static slideshow/asset-gap defects (else marked `N/A`).
- [ ] `[QG7-CRIT-8]` (`[RULE-07-HUMAN-GATE-2]`): Owner formal approval recorded (`PASS 🔴 HG-2`) before voice synthesis or final production build begins.

### Quyết định của Hội đồng Phản biện (`QG-7 Verdict`)
- **Kết luận của Hội đồng:** [`🟢 PASS (QG-7)` / `🟡 REVISE` / `🔴 BLOCKED`]
- **Ngày ra quyết định:** [YYYY-MM-DD]

---

## 5. Phê duyệt Cổng Cứng của Người phụ trách (Owner Sign-off — 🔴 HG-2)

<!-- REQUIRED: OWNER_HG2_BLOCK -->
- [ ] Phê duyệt Gói Tiền kỳ hoàn chỉnh (Kịch bản, Storyboard, Kế hoạch Âm thanh & Trang Review HTML) để mở khóa Tầng 8 (Thu/sinh giọng thật & Dựng bản cuối).
- **Ý kiến chỉ đạo của Owner:** [Ghi nguyên văn phê duyệt hoặc yêu cầu chỉnh sửa]
- **Ngày duyệt:** [YYYY-MM-DD]
- **Người duyệt:** [Nathan Tran]
