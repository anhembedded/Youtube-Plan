# 06 — Bảng Phân cảnh Thị giác (Visual Storyboard)
<!-- LAYOUT: SECTIONS — không dùng bảng Markdown; dùng tiểu mục `###` và gạch đầu dòng (D-237, tables_to_sections.py) -->

<!-- SCHEMA: VISUAL_STORYBOARD_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG_ROLE, NICHE_NAME, DATE, STATUS -->
- **Video:** {{VIDEO_TITLE}} (`{{VIDEO_SLUG}}`)
- **Định dạng:** {{FORMAT}} <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Phân cảnh (`ACTIVE_STORYBOARD_PROFILE`):** [`Profile A: Short 9:16` / `Profile B: Long 16:9 · Natural Runtime`. Ghi khung, nền tảng, lớp UI đích và yêu cầu ngách.]
- **Ngôn ngữ kịch bản gốc (Baseline Language):** {{LANG_ROLE}} <!-- ENUM: "Tiếng Anh", "Tiếng Việt" theo D-127 -->
- **Ngách:** {{NICHE_NAME}}
- **Ngày lập:** {{DATE}} <!-- FORMAT: YYYY-MM-DD -->
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.0` · `UPSTREAM_VERSIONS: 01 v1.0, 02 v1.0, 03 v1.0, 04 v1.0, 05 v1.0` · `LAST_VALIDATED: {{DATE}}`
- **Quy chuẩn ngách (`1:1`):** `Docs/Niches/<niche>/rules/storyboard.md` · **Hồ sơ đạo diễn khung:** `06_COMIC_PAGE_DIRECTION.md` (+ `subframes/` nếu có) · **Âm thanh:** `06b_AUDIO_DESIGN.md`
- **Production Approach (`A/B/C`) & `s/KF`:** ghi `A` (ảnh trọn khung), `B` (+ chữ overlay sạch), hoặc `C` (`Hero 2.5D` chọn lọc) cho từng cảnh; kiểm `s/KF` theo thời lượng giọng thật (báo cờ nếu `> 20 s/KF`); `16:9` full-bleed không chừa dải phụ đề đáy.
- **Cổng chất lượng:** `QG-6` (sau khi đạt chuyển sang Hội đồng 5 vai `QG-7` trước khi trình 🔴 **HUMAN GATE 2**)
- **Trạng thái:** {{STATUS}} <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-6)" -->

---

## 1. Nguyên tắc Thị giác & Thực thi (`RULE-06-PRODUCTION-GROUNDING` & `RULE-06-VALUE-ADD-VISUALS`)

1. **Ý đồ và kỹ thuật:** [Mục đích hình và âm của từng chặng, cách nối cửa mở, phát hiện chính và phần kết. Chọn kỹ thuật sau đó. Với tư liệu hoặc FX mới, ghi spec, `[TECH-REQUEST]` khi cần và phương án dự phòng đủ quyền, đúng chứng cứ, thực thi được.]
2. **Mục đích thị giác:** [Chọn nhãn hiện hành trong trường 5 (Mục đích Thị giác) và giải thích vai trò của shot trong chặng. Có thể xác nhận trực tiếp lời kể, cho thấy chứng cứ hay hệ quả, định vị, tạo không khí, dành thời gian quan sát hoặc nối mạch.]
3. **Chữ và bản đồ:** [Tách phụ đề, nhãn nguồn và chữ nội dung. Chỉ nhắc lại ý quan trọng khi giúp hiểu hoặc kiểm chứng. Bản đồ tự hiểu khi tắt tiếng. Dùng chữ, chú thích, nguồn, ngày, phạm vi và chuyển động theo nhu cầu đọc.]
4. **Toàn vẹn:** [Giữ T1–T6 (hoặc T8 chỉ trên track minh họa được phép), cấm T7 theo RED-04. Đối chiếu riêng nguồn gốc, quan hệ với mệnh đề, biến đổi, quyền và trạng thái. Tư liệu bối cảnh vẫn là bối cảnh khi phục chế. Ghi rõ phạm vi bất định và nhãn tiếng đích ở cỡ đọc được.]
5. **Bàn giao CTA & Màn hình kết:** [Ghi rõ vị trí, thời lượng, chữ trên hình, vùng chừa nút End-Screen tương tác (với Long 16:9) hoặc thẻ hồ sơ cuối (với Short 9:16) theo Module 2 của Blueprint.]
6. **Liên tục hình và âm:** [Ghi motif, bố cục, chuyển cảnh, hướng nhìn, nhịp và âm xuyên chặng. Ghi phần đổi ý nghĩa khi quay lại motif và tránh nối các hình lưu trữ thành sự kiện chưa được ghi nhận.]

---

## 2. Phân cảnh Chi tiết từng Shot (9 trường mỗi shot)

<!-- REQUIRED: SHOT_TABLE_10_FIELDS -->
<!-- PARSER_CONTRACT: mỗi shot là một tiểu mục `### \`Snn\`` theo sau là đúng 9 gạch đầu dòng `- **Nhãn:** giá trị`, ĐÚNG THỨ TỰ dưới đây (storyboard_html.py và craft_signals.py đọc theo thứ tự, không theo nhãn; được sửa chữ nhãn nhưng không đổi thứ tự):
  1. Khớp Beat & Cụm từ neo: B01 · "<cụm từ neo lời đã duyệt đúng ngôn ngữ>" hoặc B01 · VO=N/A (giữ mã Bnn)
  2. Thời lượng: 0:00 - 0:04 (~4s) (bắt buộc mở đầu bằng m:ss - m:ss)
  3. Cỡ cảnh & Bố cục: ECU/CU/MCU/MS/WS + vị trí điểm nhìn trong Safe Zone
  4. Nội dung Hình ảnh & Lớp Chữ trên hình: mô tả hình ảnh + lớp chữ tách biệt phụ đề (`source-tag`/`dateline`/Callout/TEXT: NONE)
  5. Mục đích Thị giác: [HOOK-CONTRAST] / [PROOF] / [ORIENTATION] / [SCALE] / [METAPHOR] / [BREATH] + lý do 1 dòng
  6. Chuyển động Máy & Đồ họa: Push-in / Pan / Tilt / Static hold có chủ đích + mã FX-nn
  7. Tư liệu Nguồn & Phân loại: [Asset có sẵn: <file>] hoặc [Asset Spec mới: <spec> | FALLBACK: <shot>] + [T1-ARCHIVE]..[T6-CONTEMPORARY]
  8. Ánh sáng, Bảng màu & Cue Âm thanh: màu sắc/ánh sáng + cue SFX-nn / BGM-nn đồng bộ
  9. Chuyển cảnh & Kiểm tra Safe Zone: Cut/Dissolve + kiểm tra vùng an toàn UI & phụ đề
  Mục `## 2b` (phương án) cũng theo thứ tự: Phương án · Mô tả · Đánh đổi · Khuyến nghị.
  Bảng cũ (10 cột) vẫn được các công cụ đọc cho các video đã tạo. -->

<!-- Trường: Shot # · Khớp Beat & Cụm từ neo (`Beat & Anchor Cue`) · Thời lượng (`Window & ~s`) · Cỡ cảnh & Bố cục (`Framing`) · Nội dung Hình ảnh & Lớp Chữ trên hình (`Visual & On-Screen Text`) · Mục đích Thị giác (`Visual Purpose`) · Chuyển động Máy & Đồ họa (`Camera & FX Motion`) · Tư liệu Nguồn & Phân loại (`T1`–`T6`) · Ánh sáng, Bảng màu & Cue Âm thanh · Chuyển cảnh & Kiểm tra Safe Zone -->
### `S01`
- **Khớp Beat & Cụm từ neo:** B01 · *"[3–5 chữ đầu của câu mở]"*
- **Thời lượng (`Window & ~s`):** 0:00 - 0:04 (~4s)
- **Cỡ cảnh & Bố cục:** Extreme Close-Up (ECU) · Tâm nhìn giữa khung an toàn
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** [Mô tả chi tiết vật lý/nghịch lý mở màn] · `TEXT: NONE` (không đè nhãn hành chính ở 0–3s)
- **Mục đích Thị giác:** `[HOOK-CONTRAST]` Gây đứt gãy thị giác ngay giây đầu tiên khi tắt tiếng
- **Chuyển động Máy & Đồ họa:** Slow Push-in `1.00 -> 1.08` (`micro-push`)
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `[Asset có sẵn: VA-01_hero.jpg]` `[T1-ARCHIVE]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** Tương phản cao, nền tối làm nổi chi tiết · `SFX-01` mở màn
- **Chuyển cảnh & Kiểm tra Safe Zone:** Hard Cut · Safe Zone `9:16` / `16:9` sạch

### `S02`
- **Khớp Beat & Cụm từ neo:** B01 · *"[cụm từ neo thứ hai]"*
- **Thời lượng (`Window & ~s`):** 0:04 - 0:09 (~5s)
- **Cỡ cảnh & Bố cục:** Medium Close-Up (MCU) · 1/3 trên
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** [Mô tả hiện vật/tài liệu định danh] · `TEXT: [`source-tag` Nguồn lưu trữ + `dateline` Địa điểm/Năm]`
- **Mục đích Thị giác:** `[PROOF]` Xác lập danh tính và xuất xứ vật chứng sau cú ngắt 0–3s
- **Chuyển động Máy & Đồ họa:** Slow Pan ngang mở rộng (`pan-and-tilt-reveal`)
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `[Asset có sẵn: VA-02_context.jpg]` `[T1-ARCHIVE]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** Ánh sáng trung tính chuẩn bảng màu kênh · `BGM-01` vào nền
- **Chuyển cảnh & Kiểm tra Safe Zone:** Cut theo nhịp lời · Chữ không chạm vùng phụ đề

### `S03`
- **Khớp Beat & Cụm từ neo:** B02 · VO=N/A
- **Thời lượng (`Window & ~s`):** 0:09 - 0:16 (~7s)
- **Cỡ cảnh & Bố cục:** Wide Shot (WS) · Bản đồ toàn khung
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** [Bản đồ định vị] · `TEXT: [Vùng, mốc và nguồn dễ đọc]`
- **Mục đích Thị giác:** `[ORIENTATION]` Cho người xem đủ thời gian đối chiếu hai vị trí
- **Chuyển động Máy & Đồ họa:** Giữ tĩnh có chủ đích (`map-journey`)
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `[Asset Spec mới: Bản đồ định vị hai vùng | FALLBACK: VA-03_archive_map.jpg]` `[T4-EXPLANATORY]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** Theo bảng màu ngách · giữ âm nền chủ ý
- **Chuyển cảnh & Kiểm tra Safe Zone:** Dissolve 0.4s · Nhãn đọc rõ trên UI đích

---

## 2b. Phương án xử lý hình ảnh (`RULE-06-ALTERNATIVES`)

<!-- REQUIRED: ALTERNATIVES_TABLE. Ghi phương án chọn. Chỉ so sánh khi có lựa chọn ảnh hưởng thực chất đến ý đồ. -->

<!-- Trường: Shot · Phương án · Mô tả Ý tưởng Thị giác & Chuyển động · Đánh đổi (Trade-off) · Khuyến nghị -->
### `S01`
- **Phương án:** A
- **Mô tả Ý tưởng Thị giác & Chuyển động:** [Ý tưởng hình ảnh mở đầu A]
- **Đánh đổi:** [Ưu / nhược]
- **Khuyến nghị:** Khuyến nghị

### `S01` — B
- **Phương án:** B
- **Mô tả Ý tưởng Thị giác & Chuyển động:** [Ý tưởng hình ảnh mở đầu B khác biệt thực sự]
- **Đánh đổi:** [Ưu / nhược]
- **Khuyến nghị:**

---

## 3. Bảng Phụ thuộc Tư liệu / Hiệu ứng & Kiểm tra Moving Preview

### 3.1. Bảng Kiểm kê Phụ thuộc (`Dependency & Open Items Table`)

<!-- Trường: Hạng mục, mã Shot · Trạng thái · Chứng cứ, quyền và đường dẫn/spec · Phương án dự phòng hoặc trạng thái hình xem trước · Phụ trách, khi nào dùng dự phòng và minh chứng cần có -->
#### [Vật chứng], `S01`
- **Trạng thái:** Có sẵn
- **Chứng cứ, quyền và đường dẫn/spec:** [VA, nguồn, quyền, điều kiện sẵn sàng, đường dẫn]
- **Phương án dự phòng hoặc trạng thái hình xem trước:** [Bản thực]
- **Phụ trách, khi nào dùng dự phòng và minh chứng cần có:** [Cách đã xác minh]

#### [Bản đồ], `S03`
- **Trạng thái:** Dự kiến
- **Chứng cứ, quyền và đường dẫn/spec:** [Spec, quyền, liên kết `TECH-REQUEST` nếu có]
- **Phương án dự phòng hoặc trạng thái hình xem trước:** [Có thể dựng từ tư liệu dự phòng đã đủ quyền, đánh dấu `[Preview: Fallback]`. Khung chỉ duyệt bố cục dùng `[Preview: Placeholder]`]
- **Phụ trách, khi nào dùng dự phòng và minh chứng cần có:** [Người/tầng chịu trách nhiệm, mốc chuyển, bằng chứng cần kiểm]

### 3.2. Kiểm tra Đoạn Xem thử Chuyển động 60–90s (`Procedure 6 — Bắt buộc cho mọi video Long 16:9`)
- **Áp dụng:** [`Bắt buộc (Long 16:9)` / `N/A — Bản Short 9:16`]
- **Đoạn và lý do chọn (60–90 s, có điểm cắt vào/ra):** [Beat, mốc giây và rủi ro cần thử].
- **Đường dẫn và cơ sở giọng/phụ đề:** [Tệp, giọng thử/giọng đúng cấu hình hoặc đoạn không có lời, một lớp phụ đề khi có lời].
- **Kiểm tra hình tĩnh và HTML:** [Cửa mở, phát hiện chính và phần kết. Ghi khung thật, dự phòng và placeholder].
- **Kết quả xem/nghe đoạn chuyển động:** [Ghi phần đã xem hoặc nghe, nhịp và kết nối, mốc chưa xác minh, kết luận và xử lý].

---

## 4. Kiểm tra Trước Cổng QG-6 (Evaluation Matrix — 1:1 Rule Binding)

<!-- REQUIRED: STORYBOARD_EVALUATION_CHECKLIST -->
- [ ] `[QG6-CRIT-1]`: (`[RULE-06-PRODUCTION-GROUNDING]`, `[RULE-06-VALUE-ADD-VISUALS]`): All nine fields are populated. Stable beat IDs, language anchors or visual-only markers, time windows, purpose tags and rationale connect each shot to its sequence. New specs use the existing dependency and fallback mechanism.
- [ ] `[QG6-CRIT-2]`: (`[RULE-06-VISUAL-INTEGRITY]`): Check T1–T6 (plus T8 only on authorized illustration tracks; never on archival-only tracks), original provenance, claim relationship, transformation, rights, readiness and readable localized labels. T7 is prohibited. Cleared, executable and evidence-safe fallbacks preserve intended payoffs. Unresolved material blockers or central payoffs preclude PASS.
- [ ] `[QG6-CRIT-3]`: Check connected shot and beat timing, deliberate non-VO holds, niche pacing and actual platform/aspect/UI legibility. Reconcile overrun with shot timing or Layer 4 before considering a script edit.
- [ ] `[QG6-CRIT-4]`: (`[RULE-06-MAP-SELF-EXPLANATORY]`): Text roles and captions are distinct. Reinforcement is purposeful and disclosures remain readable. Maps communicate on mute with the context and source the shot needs. Use animation where it helps or is specifically required.
- [ ] `[QG6-CRIT-5]`: (`[RULE-06-AUDIO-STANDARD]`): Four-layer plan supports the approved listening intent. Verify stock and provenance. Document narrative function, mix targets with units, and timing. Distinguish planned levels from measured evidence and hand final mix checks to Layer 8.
- [ ] `[QG6-CRIT-6]`: (`[RULE-06-ALTERNATIVES]`, `[RULE-06-NOVELTY]`): Review motifs, composition, continuity, emotional progression and sound across sequences. Explain the chosen treatment and material alternatives. Preserve identity and the limits of archival evidence.
- [ ] `[QG6-CRIT-7]`: (`[RULE-06-PREVIEW-BEFORE-GATE]`): Each shot has a rendered frame and the HTML review has zero missing required files. Verify opening, payoffs and ending. Check focal point, legibility, localization and UI overlap. Mark any placeholder or fallback and record readiness separately.
- [ ] `[QG6-CRIT-8]`: (`Procedure 3 CTA Handoff`): Realize the approved CTA/end-screen or omission. Keep spoken content exact and carry language-specific anchors and holds into retiming. Any narration change goes through Layer 5.
- [ ] `[QG6-CRIT-9]`: (`Procedure 6 Long-Form Motion Audit`): All Long 16:9 projects have an inspected, high-risk `60–90 s` moving preview. Record reason, path, timecodes, voice basis, what was verified and verdict. Check continuity, holds and any text-card run in context. Short: `N/A — Short`.
- [ ] `[QG6-CRIT-10]`: (`Procedure 7 Niche Handoff`, `[RULE-06-GATE-SEQUENCE]`): Verify niche handoffs and document authorized open dependencies with fallback, responsible stage, verification evidence and activation condition. Keep `QG-6 → QG-7 → 🔴 HG-2`.
