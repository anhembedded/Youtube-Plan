# 01 — Định hướng Biên tập (Editorial Direction)
<!-- LAYOUT: SECTIONS — không dùng bảng Markdown; dùng tiểu mục `###` và gạch đầu dòng (D-237, tables_to_sections.py) -->

<!-- SCHEMA: EDITORIAL_DIRECTION_V4 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, NICHE_NAME, DATE, STATUS -->
- **Video:** How Landing Zones Became Traps for Helicopters in the Vietnam War (`helicopter-landing-zones-as-traps-vietnam-war`)
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-17 <!-- FORMAT: YYYY-MM-DD -->
- **Quy chuẩn áp dụng:** [Luật ngách (Tầng 0)](../../rules/).
- **Phân loại Series:** [Standalone / Series Tập N (N ≥ 2)]
- **Quản lý phiên bản & Phụ thuộc (`Versioning`):**
  - `ARTIFACT_VERSION:` `1.0`
  - `UPSTREAM_DEPENDENCIES:` `Niche Layer 0 rules, topic-pool / Owner brief`
  - `UPSTREAM_VERSIONS:` `[Niche rules date/version]`
  - `LAST_VALIDATED:` `2026-12-17`
  - `GATE_STATUS:` 🟡 Draft <!-- ENUM: "🟡 Draft", "🟢 PASS (QG-1)", "🟡 CONDITIONAL PASS (QG-1)", "🟠 REVISE (QG-1)", "⏸️ HOLD (QG-1)", "🔄 PIVOT (QG-1)", "🔴 REJECT (QG-1)" -->
  - `PACKAGING_STATUS:` `PACKAGING-CANDIDATE`
  - `INVALIDATED_BY:` `None`
  - `REVALIDATION_REQUIRED:` `No`

---

## 1. Hợp đồng Khán giả & Bảy Câu hỏi Sàng lọc (`RULE-01-AUDIENCE-CONTRACT`, `RULE-01-NARRATIVE-ENGINE`)

### 1.1. Hợp đồng Khán giả (`Audience Contract` — truyền xuống Tầng 3, 4, 5)
<!-- REQUIRED: AUDIENCE_CONTRACT -->

<!-- Trường: Trường (`Field`) · Khai báo cụ thể cho tập này -->
- **`Target Audience` (từ Layer 0):** [Domestic-VN / International-EN / Bilingual — dẫn chiếu `00_PROJECT_CONSTITUTION.md`]
- **`Primary Viewer` (Nhu cầu cụ thể):** [Xác định theo vấn đề, sự tò mò hoặc tình huống cụ thể của người xem — không chỉ ghi nhân khẩu học chung chung]
- **`Channel Familiarity`:** [`New viewer` / `Returning viewer` / `Unknown`]
- **`Subject Familiarity`:** [`Beginner` / `General knowledge` / `Specialist` / `Mixed` — *lưu ý: người xem mới (cold viewer) không đồng nghĩa với zero knowledge*]
- **`Language Accessibility`:** [`Native speaker` / `International English (ESL-friendly)` / `Mixed` — quy tắc thuật ngữ & tên riêng]
- **`Primary Discovery Surface`:** [`Search` / `Browse / Suggested` / `Shorts / Reels Feed` / `Undetermined`]
- **`Secondary Discovery Surface`:** [`Search` / `Browse / Suggested` / `Shorts / Reels Feed` / `None` — tách riêng với bề mặt chính]
- **`Audience Intent & Natural Question`:** [Họ chủ động tìm gì hoặc dừng lướt vì câu hỏi nào bằng ngôn ngữ tự nhiên của chính họ?]
- **`Expected Payoff`:** [Câu trả lời, sự rõ ràng, cảm xúc hoặc năng lực áp dụng cụ thể người xem thực sự nhận được khi xem hết]
- **`Prior Knowledge Floor & Ceiling`:** **Tối thiểu được phép giả định:** [...] · **Trần chuyên sâu phù hợp:** [...]
- **`Cultural Sensitivity / Perspective`:** [Tránh mặc định góc nhìn Mỹ/Âu cho `International-EN` hoặc mặc định biết sẵn mọi bối cảnh cho `Domestic-VN`]
- **`Standalone Requirement`:** [Tự hiểu được 100% khi chưa xem tập khác hay không?]
- **`Research vs. Hypothesis Status`:** [`AUDIENCE EVIDENCE` (truy vấn/benchmark đã kiểm) hay `EDITORIAL HYPOTHESIS / UNMEASURED` — không bịa số lượng tìm kiếm/CTR]

### 1.2. Bảy Câu hỏi Sàng lọc Chủ đề (`Screening Questions`)
<!-- REQUIRED: SEVEN_SCREENING_QUESTIONS -->
1. **Điểm neo cụ thể (Concrete Anchor):** [Hiện vật, nhân vật, tài liệu, cơ chế hay sự kiện cụ thể nào neo giữ chủ đề? Dẫn `PRE-SRC-xx` nếu đã kiểm sơ bộ]
2. **Cơ chế Dẫn chuyện & Điểm xuất phát Khán giả (`Narrative Engine` — `RULE-01-NARRATIVE-ENGINE`):**
   - *Cơ chế dẫn chuyện chọn lọc (công cụ biên tập, cho phép Hybrid):* [`Cognitive Contradiction` / `Historical Mystery` / `Object Discovery` / `Human Conflict` / `Transformation` / `Hidden Mechanism` / `Historical Journey` / `Comparative Discovery` / `Consequence & Stakes` / `Survival & Preservation` / `Hybrid: ...`]
   - *Trạng thái điểm xuất phát khán giả (`Audience Starting Point`):* [`OBSERVED` / `EVIDENCE-SUPPORTED` / `PLAUSIBLE` / `UNKNOWN` / `NO PRIOR MODEL`]
   - *Cấu trúc tò mò (không bịa niềm tin giả định):*
     - Nếu `NO PRIOR MODEL` hoặc không chọn nghịch lý: `Observable Anchor` → `Verified Discovery / Mechanism` → `Curiosity Gap`
     - Nếu chọn `Cognitive Contradiction`: `Audience Starting Point` → `Verified Disruption (kèm PRE-SRC-xx)` → `Tension Gap`
3. **Câu hỏi cốt lõi (`Central Question`):** [Câu hỏi duy nhất mà bằng chứng cần trả lời xuyên suốt tập phim]
4. **Sơ bộ Chứng cứ & Bản quyền (`Evidence & Rights Summary`):** [Tóm tắt từ mục §2: nguồn cốt lõi đã đọc trực tiếp chưa, còn lỗ hổng gì, có blocker bản quyền đỏ nào không]
5. **Sức hút Đúng Định dạng & Giá trị Người xem (`Format-Matched Pull & Viewer Value`):**
   - *Theo đúng `Format Fit` đã chọn (không bắt buộc đánh giá định dạng không sử dụng):*
     - Nếu `LONG-FIT`: Title, Thumbnail, cam kết xem và `0:00–0:30` opening.
     - Nếu `SHORT-ONLY`: `0–3 s` độ rõ khung hình đầu, khả năng chống quẹt (`0–15 s`) và payoff ngắn.
     - Nếu `DUAL-SPLIT`: Tách riêng hai lời hứa nội dung giữa Short và Long.
   - *Hai engine trong cùng hành trình:* [Knowledge Engine: điều cần hiểu + giới hạn; Entertainment Engine: niềm vui theo dõi + chất liệu cụ thể; Narrative Engine: điều gì tiến triển và được trả. Đây là giả thuyết sáng tạo, không bắt hài/nghịch lý, không viết lời/shot.]
   - *Giá trị Người xem (`Viewer Value`):* **Click Promise:** [...] · **Viewing Value:** [...] · **Payoff Value:** [...] · **Memory Value:** [...] · **Channel Value:** [...]
6. **Thông điệp đọng lại cụ thể (`Takeaway Insight`):** [1–2 câu nhận thức cụ thể, được bằng chứng hỗ trợ và dễ nhớ — không viết câu triết lý chung chung]
7. **Kết luận Định dạng, Thời lượng Tự nhiên & Phạm vi Layer 0:**
   - *Format Fit:* [`SHORT-ONLY` / `LONG-FIT` / `DUAL-SPLIT`]
   - *`ESTIMATED_NATURAL_RUNTIME` (`Provisional until Layer 4–5`):* [`~60–110 s` cho Short / `tự nhiên theo chiều sâu nội dung & bằng chứng` — không ép trần/sàn phút cứng (`D-163`)] · *`Padding Risk`:* [`LOW` / `MEDIUM` / `HIGH`] (dựa trên chiều sâu tự nhiên, mật độ bằng chứng và độ đa dạng hình ảnh — không cắt xén hay độn chữ cho đủ phút)
   - *Scope Layer 0:* [Đối chiếu đúng các mã `[SCOPE-*]` và `[RED-*]` khai báo trong `00_PROJECT_CONSTITUTION.md` của ngách]

---

## 2. Sổ Bằng chứng Sơ bộ & Khả thi Thị giác – Sản xuất (`RULE-01-PRELIMINARY-EVIDENCE`, `RULE-01-FORMAT-AND-PRODUCTION`)

### 2.1. Sổ Bằng chứng Sơ bộ (`Preliminary Evidence Ledger` — chuyển giao `PRE-SRC-xx -> SRC-nnn` sang Tầng 2)
<!-- REQUIRED: PRELIMINARY_EVIDENCE_LEDGER -->

<!-- Trường: Mã nguồn sơ bộ · Đường dẫn / Định danh (`URL / Locator`) · Loại nguồn · Mức tiếp cận (`Access Status`) · Mệnh đề được hỗ trợ (`Supported Claim`) · Độ mạnh (`Direct / Indirect / Contextual`) · Giới hạn đã biết (`Known Limitation`) · Khoảng trống cho Tầng 2 (`Research Gap`) -->
#### `PRE-SRC-01`
- **Đường dẫn / Định danh (`URL / Locator`):** [URL / Mã hồ sơ bảo tàng / DOI đã đọc trực tiếp]
- **Loại nguồn:** [Museum / Archive / Paper / Tech doc]
- **Mức tiếp cận:** [Full / Partial / Metadata]
- **Mệnh đề được hỗ trợ:** [Chính xác mệnh đề nào]
- **Độ mạnh (`Direct / Indirect / Contextual`):** [Direct]
- **Giới hạn đã biết:** [Điều nguồn KHÔNG chứng minh]
- **Khoảng trống cho Tầng 2:** [Tầng 2 cần đọc/kiểm gì thêm]

#### `PRE-SRC-02`
- **Đường dẫn / Định danh (`URL / Locator`):** [...]
- **Loại nguồn:** [...]
- **Mức tiếp cận:** [...]
- **Mệnh đề được hỗ trợ:** [...]
- **Độ mạnh (`Direct / Indirect / Contextual`):** [...]
- **Giới hạn đã biết:** [...]
- **Khoảng trống cho Tầng 2:** [...]

#### Phần còn lại của mục

- **Phân định trạng thái hiện tại:** `Verified Observations` (`[...]`) · `Provisional Narrative Hypothesis` (`[...]`) · `Unknowns` (`[...]`). *(Tuyệt đối không gọi search snippet hay tóm tắt AI là Verified.)*

### 2.2. Đánh giá Khả thi Hình ảnh Cấp Chiến lược (`Visual Feasibility`)

<!-- Trường: Hạng mục · Đánh giá sơ bộ (không viết shot list hay áp đặt animation lên Tầng 3) -->
- **Hero Visual & Availability:** [Hình ảnh trung tâm là gì; đã kiểm tồn tại thật chưa hay mới là giả thuyết?]
- **Primary / Comparative / Contextual Visuals:** [Ảnh chứng cứ trực tiếp, ảnh đối chứng, ảnh bối cảnh có sẵn đến đâu?]
- **Visual Diversity / Repetition / Resolution Risks:** [Khả năng giữ đa dạng khung hình, nguy cơ lặp hình hoặc ảnh độ phân giải thấp]
- **Rights Risk & Public vs Commercial Distinction:** [Phân biệt ảnh xem được trên web với quyền dùng kiếm tiền YouTube; điểm cần Tầng 2 xác minh quyền]
- **Reconstruction / AI Illustration Dependency:** [Mức phụ thuộc vào sơ đồ `T4`/`T5` hoặc cảnh quay thật; tuân thủ cấm `T7`]
- **Missing Critical Assets:** [Tư liệu hình ảnh bắt buộc nhưng chưa tìm thấy (nếu có)]
- **Visual Feasibility Verdict:** [`VISUAL-RICH` / `VISUAL-ADEQUATE` / `VISUAL-POOR` / `VISUAL-UNKNOWN` / `VISUAL-BLOCKED`] *(Ghi `VISUAL-UNKNOWN` nếu chưa đủ dữ liệu; không coi "chưa tìm thấy" là không tồn tại)*

---

## 3. Đóng gói Audience-First Thử nghiệm (`PACKAGING-CANDIDATE` — `RULE-01-PACKAGING-AND-VALUE`, `D-233`)

<!-- REQUIRED: PACKAGING_STRESS_TEST -->
- **Trạng thái đóng gói:** `PACKAGING-CANDIDATE` *(Khởi đi từ lý do khán giả xem trước mô tả nội bộ của người làm phim — KHÔNG lấy mặc định tên tập nội bộ/slug làm tiêu đề công khai. Chờ Tầng 2 kiểm tương thích bằng chứng → `PACKAGING-EVIDENCE-COMPATIBLE`; khóa ở Tầng 3/`HG-1` → `PACKAGING-LOCKED`)*
- **Độ tin cậy dự báo hiệu quả (`Performance Confidence`):** `EDITORIAL HYPOTHESIS / UNMEASURED` *(Tách riêng bằng chứng truy vấn/cạnh tranh đã đo với giả thuyết biên tập; mọi dự đoán sức hút đều chưa kiểm chứng tới khi có số đo thực tế)*

<!-- Trường: Phương án Đóng gói (khác góc tiếp cận, không đảo chữ) · Bề mặt chính (`Search / Browse / Shorts`) · Tiêu đề ứng viên (Short `≤ 55` / Long `< 60`; ghi rõ ngoại lệ nếu vượt) · Số ký tự · Cặp lời hứa (`Factual Promise` + vị trí `Payoff` dự kiến) · Ý tưởng Hình ảnh (`Thumbnail 16:9` hoặc `0–3 s Visual Hook 9:16`) · Kiểm tra `[RED-*]` & Chống hứa lố (`Every / NO AI / real footage`) -->
### Phương án A
- **Bề mặt chính (`Search / Browse / Shorts`):** [Search / Browse / Shorts]
- **Tiêu đề ứng viên (Short `≤ 55` / Long `< 60`; ghi rõ ngoại lệ nếu vượt):** [Candidate Title A]
- **Số ký tự:** [n]
- **Cặp lời hứa:** [Khán giả nhận gì + trả ở đâu]
- **Ý tưởng Hình ảnh (`Thumbnail 16:9` hoặc `0–3 s Visual Hook 9:16`):** [Khung hình / tương phản bổ trợ tiêu đề]
- **Kiểm tra `[RED-*]` & Chống hứa lố (`Every / NO AI / real footage`):** [Pass / Revise]

### Phương án B
- **Bề mặt chính (`Search / Browse / Shorts`):** [Browse / Search / Shorts]
- **Tiêu đề ứng viên (Short `≤ 55` / Long `< 60`; ghi rõ ngoại lệ nếu vượt):** [Candidate Title B]
- **Số ký tự:** [n]
- **Cặp lời hứa:** [Góc tiếp cận khác biệt thực sự]
- **Ý tưởng Hình ảnh (`Thumbnail 16:9` hoặc `0–3 s Visual Hook 9:16`):** [Khung hình khác biệt]
- **Kiểm tra `[RED-*]` & Chống hứa lố (`Every / NO AI / real footage`):** [Pass / Revise]

---

## 4. So sánh Góc Tiếp cận & Độ Phức tạp Sản xuất (`RULE-01-TRADE-OFF`)

<!-- REQUIRED: ANGLE_COMPARISON_TABLE -->
- **Góc tiếp cận được chọn:** [Lăng kính kể chuyện chính và lý do nổi trội]
- **Thông điệp đọng lại cụ thể (`Takeaway Insight`):** [Khẳng định cụ thể, bám bằng chứng, dễ nhớ]

<!-- Mỗi tiêu chí một tiểu mục, mỗi phương án một dòng, để so sánh A với B cạnh nhau. Thêm dòng cho phương án khác nếu có. -->
### Lăng kính & Cơ chế dẫn chuyện
- **Phương án A:** [...]
- **Phương án B:** [...]

### Sức hút & Độ sâu (`Audience Appeal / Narrative`)
- **Phương án A:** [...]
- **Phương án B:** [...]

### Tin cậy Bằng chứng & Hình/Quyền (`Evidence / Visual / Rights`)
- **Phương án A:** [...]
- **Phương án B:** [...]

### Độ khó Nghiên cứu, Sản xuất & Rủi ro Sửa lại (`LOW/MED/HIGH/UNKNOWN`)
- **Phương án A:** Research: [...] · Prod: [...] · Revision: [...]
- **Phương án B:** Research: [...] · Prod: [...] · Revision: [...]

### Tiềm năng Lâu bền & Hợp kênh (`Evergreen / Channel Fit`)
- **Phương án A:** [...]
- **Phương án B:** [...]

### Quyết định
- **Phương án A:** ⚪ Loại
- **Phương án B:** 🟢 **Chọn**

### Phần còn lại của mục

*(Lưu ý `D-141`: `Production Complexity` dùng để Owner cân đối ưu tiên đầu tư giữa các đề tài, không dùng để tự ý cấm tầm nhìn đạo diễn ở Tầng 3.)*

---

## 5. Phạm vi Biên tập, Bằng chứng Trái chiều & Chống Trùng lặp Series (`RULE-01-RAZOR-AND-COUNTER`, `RULE-01-SERIES-BOUNDARY`)

<!-- REQUIRED: SCOPE_BOUNDARIES -->
- **Tập trung vào (`In-Scope`):**
  1. [Trụ cột 1 phục vụ trực tiếp Central Question]
  2. [Trụ cột 2]
  3. [Trụ cột 3]
- **Loại trừ (`Out-of-Scope` — chi tiết ngoài lề không làm thay đổi câu trả lời):** [...]
- **Bối cảnh Bắt buộc (`Required Context` — cần giữ để tránh hiểu sai bằng chứng):** [...]
- **Bằng chứng Trái chiều Bắt buộc (`Mandatory Counter-Evidence` — dữ kiện thách thức, giới hạn hoặc làm phức tạp góc nhìn ưu tiên; CẤM đẩy sang Out-of-Scope):** [...]
- **Chống trùng lặp Series (`[RULE-01-SERIES-BOUNDARY]`):** [`N/A — Standalone` / Hoặc bảng tách ranh giới `Ep N-1` / `Ep N` / `Ep N+1`, phần dữ kiện tái sử dụng hợp lệ và bối cảnh tối thiểu cần giữ để tập này xem độc lập]

---

## 6. Hợp đồng Bàn giao Nghiên cứu sang Tầng 2 (`Research Handoff Contract` — `RULE-01-HANDOFF-AND-GATE`)

<!-- REQUIRED: RESEARCH_HANDOFF_CONTRACT -->

<!-- Trường: Hạng mục Bàn giao · Nội dung ràng buộc cho Tầng 2 (`WORKFLOW_02`) -->
- **`CENTRAL QUESTION`:** [Câu hỏi trung tâm bằng chứng phải trả lời]
- **`WORKING NARRATIVE HYPOTHESIS`:** [Giả thuyết dẫn chuyện đang cân nhắc — Tầng 2 có quyền bác bỏ]
- **`VERIFIED OBSERVATIONS` & `PRE-SRC` MAP:** [Các điểm đã đọc trực tiếp từ `PRE-SRC-01..nn` để kế thừa sang `SRC-nnn`]
- **`ESSENTIAL CLAIMS`:** [Những mệnh đề bắt buộc phải có nguồn vững thì hướng tiếp cận này mới đứng vững]
- **`OPEN QUESTIONS` & `ALTERNATIVE EXPLANATIONS`:** [Những ẩn số cần tìm và các cách giải thích cạnh tranh bắt buộc phải điều tra]
- **`DISCONFIRMATION CRITERIA` (Tiêu chí Phản chứng):** [Bằng chứng nào nếu tìm thấy sẽ bác bỏ hoặc buộc đổi góc tiếp cận / Packaging ở Tầng 1?]
- **`MINIMUM VISUAL & RIGHTS REQUIREMENTS`:** [Những chứng cứ hình ảnh tối thiểu cần có và điều kiện bản quyền phải xác minh]
- **`OUT-OF-SCOPE` (Nhánh tránh sa đà):** [Các nhánh nghiên cứu lan man không phục vụ câu hỏi trung tâm]
- **`RESEARCH BUDGET` & `STOP CONDITIONS`:** **Ngân sách nghiên cứu được phép:** [...] · **Điều kiện dừng (`Stop`):** Đủ nguồn đa chiều trả lời `Central Question` và kiểm xong `Disconfirmation Criteria` (đo bằng độ trả lời câu hỏi, không đếm số tài liệu)
- **`ESCALATION CONDITIONS` & `REVERSE-SYNC TRIGGERS`:** **Điều kiện hỏi lại Owner (`Escalation`):** [...] · **Kích hoạt quay về Tầng 1 (`Reverse-Sync`):** [Phát hiện bác bỏ câu hỏi/angle, thiếu quyền ảnh thiết yếu, hoặc đổi `Format Fit`]

---

## 7. Đánh giá Cổng `QG-1` (`Group A / B / C` & Trạng thái Đa trị)

<!-- REQUIRED: QG1_EVALUATION_CHECKLIST -->

<!-- Trường: Mã tiêu chí · Nhóm · Trạng thái (`PASS / CONDITIONAL / UNVERIFIED / REVISE / HOLD / FAIL`) · Bằng chứng & Lập luận (`Evidence & Reasoning`) · Rủi ro còn mở (`Unresolved Risk`) · Hành động bắt buộc & Tầng phụ trách -->
### `[QG1-CRIT-01]` Layer 0 Binding & Precedence
- **Nhóm:** A
- **Trạng thái (`PASS / CONDITIONAL / UNVERIFIED / REVISE / HOLD / FAIL`):** [Status]
- **Bằng chứng & Lập luận:** [...]
- **Rủi ro còn mở:** [...]
- **Hành động bắt buộc & Tầng phụ trách:** [...]

### `[QG1-CRIT-02]` Audience Contract & Starting Point
- **Nhóm:** A/B
- **Trạng thái (`PASS / CONDITIONAL / UNVERIFIED / REVISE / HOLD / FAIL`):** [Status]
- **Bằng chứng & Lập luận:** [...]
- **Rủi ro còn mở:** [...]
- **Hành động bắt buộc & Tầng phụ trách:** [...]

### `[QG1-CRIT-03]` Narrative Engine (No Forced Paradox)
- **Nhóm:** B
- **Trạng thái (`PASS / CONDITIONAL / UNVERIFIED / REVISE / HOLD / FAIL`):** [Status]
- **Bằng chứng & Lập luận:** [...]
- **Rủi ro còn mở:** [...]
- **Hành động bắt buộc & Tầng phụ trách:** [...]

### `[QG1-CRIT-04]` Preliminary Evidence & Assumptions
- **Nhóm:** A/C
- **Trạng thái (`PASS / CONDITIONAL / UNVERIFIED / REVISE / HOLD / FAIL`):** [Status]
- **Bằng chứng & Lập luận:** [...]
- **Rủi ro còn mở:** [...]
- **Hành động bắt buộc & Tầng phụ trách:** [...]

### `[QG1-CRIT-05]` Angle Trade-off & Complexity
- **Nhóm:** B
- **Trạng thái (`PASS / CONDITIONAL / UNVERIFIED / REVISE / HOLD / FAIL`):** [Status]
- **Bằng chứng & Lập luận:** [...]
- **Rủi ro còn mở:** [...]
- **Hành động bắt buộc & Tầng phụ trách:** [...]

### `[QG1-CRIT-06]` Packaging Candidate, Value & Takeaway
- **Nhóm:** B/C
- **Trạng thái (`PASS / CONDITIONAL / UNVERIFIED / REVISE / HOLD / FAIL`):** [Status]
- **Bằng chứng & Lập luận:** [...]
- **Rủi ro còn mở:** [...]
- **Hành động bắt buộc & Tầng phụ trách:** [...]

### `[QG1-CRIT-07]` Format Fit, Visual & Rights Feasibility
- **Nhóm:** B/C
- **Trạng thái (`PASS / CONDITIONAL / UNVERIFIED / REVISE / HOLD / FAIL`):** [Status]
- **Bằng chứng & Lập luận:** [...]
- **Rủi ro còn mở:** [...]
- **Hành động bắt buộc & Tầng phụ trách:** [...]

### `[QG1-CRIT-08]` Scope, Counter-Evidence & Series
- **Nhóm:** A/B
- **Trạng thái (`PASS / CONDITIONAL / UNVERIFIED / REVISE / HOLD / FAIL`):** [Status]
- **Bằng chứng & Lập luận:** [...]
- **Rủi ro còn mở:** [...]
- **Hành động bắt buộc & Tầng phụ trách:** [...]

### `[QG1-CRIT-09]` Research Handoff, Separation & Gate
- **Nhóm:** A/C
- **Trạng thái (`PASS / CONDITIONAL / UNVERIFIED / REVISE / HOLD / FAIL`):** [Status]
- **Bằng chứng & Lập luận:** [...]
- **Rủi ro còn mở:** [...]
- **Hành động bắt buộc & Tầng phụ trách:** [...]

### Phần còn lại của mục

- **Quyết định Cổng `QG-1` (`Gate Verdict`):** [`PASS` / `CONDITIONAL PASS` / `REVISE` / `HOLD` / `PIVOT` / `REJECT`]
- **Điều kiện bắt buộc (nếu `CONDITIONAL PASS` — CẤM qua Tầng 3 khi chưa giải quyết):**
  - *Chưa giải quyết:* [...] · *Tầng chịu trách nhiệm:* [`Layer 2`] · *Bằng chứng cần thu:* [...] · *Tiêu chí hoàn thành:* [...] · *Hành động nếu không đạt:* [`PIVOT` / `REJECT` / quay về `QG-1`]

---

## 8. Truy vết mục tiêu
- **O1:** Theo dõi ở cấp kênh `Where They Stood` (`Track EN`); `EP-11` nằm ngoài danh sách 10 video của [`D-215`](../../../../Decisions/D-215_amn13-four-pillars-entertainment-philosophy-and-10-video-test-series.md), do Owner yêu cầu (`SRC-642`).
- **O2:** Đo giờ nghiên cứu và giờ sản xuất thực tế vào `Results.md` / `TRACKING.md`.
- **O3:** Bám quy chuẩn kênh `AMN-13` (`Track EN`) và [bể đề tài](../../topic-pool/Topic-Pool.md).
- **O4:** Khán giả quốc tế mới vẫn hiểu `Standalone` ngay từ tiêu đề, thumbnail và mở bài.
- **O5:** Đối chiếu `CTR`, giữ chân và `APV` theo từng bề mặt (`D-233`); mọi nhận định sức hút là `EDITORIAL HYPOTHESIS / UNMEASURED` tới khi có số liệu.
- **AC1:** Đóng góp giờ xem hợp lệ hướng tới ngưỡng `YouTube Partner Program`.
- **AC2:** Đã rút lại trong Clarify.
- **AC3:** Ghi giờ thực tế và chi phí phát sinh ở các tầng sau vào `Results.md`.
- **AC4:** Kiểm soát phạm vi hình ảnh bản quyền (`C1`) theo `[RED-04]`.
- **AC5:** Giữ chuẩn chứng cứ `F/I/H/U`; các khẳng định chiến thuật trong `SRC-643` chưa có nguồn nên chỉ thành Fact khi `QG-2` kiểm được (`[RED-01]`).
- **AC6:** Đọc số liệu Analytics thật sau phát hành để hiệu chỉnh tỷ trọng trụ cột (`A44`).
