# 04 — Cấu trúc Chuyện kể (Story Architecture)

<!-- SCHEMA: STORY_ARCHITECTURE_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** {{VIDEO_TITLE}} (`{{VIDEO_SLUG}}`)
- **Định dạng:** {{FORMAT}} <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Kiến trúc (`ACTIVE_ARCHITECTURE_PROFILE`):** [`Profile A: Short 9:16` / `Profile B: Long 16:9`]
- **Ngách:** {{NICHE_NAME}}
- **Ngày lập:** {{DATE}} <!-- FORMAT: YYYY-MM-DD -->
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.0` · `UPSTREAM_VERSIONS: 01 v1.0, 02 v1.0, 03 v1.0` · `LAST_VALIDATED: {{DATE}}`
- **Cổng chất lượng:** `QG-4`
- **Trạng thái:** {{STATUS}} <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-4)" -->

---

## 1. So sánh Phương án Cấu trúc & Bản đồ Phân đoạn Tổng thể (Sequence Map)

- **Cấu trúc đề xuất:** [Thứ tự chặng, lý do phù hợp Narrative Engine và trường hợp có phương án khác đáng cân nhắc]
- **Dấu ấn cấu trúc:** [Lựa chọn giữ lại hoặc điều chỉnh theo đề tài]
- **Thời lượng:** [Khớp Blueprint. Bản dài theo thời lượng tự nhiên D-163.]

<!-- REQUIRED: SEQUENCE_MAP_TABLE -->
| Phân đoạn | Khung thời gian | Điều người xem hiểu hoặc nhận được | Cầu nối thông tin và hỗ trợ hình/âm nếu cần |
| :--- | :--- | :--- | :--- |
| [`SEQ-n` hoặc `PHASE-n`] | [Bắt đầu – kết thúc] | [Vai trò trong engine, bối cảnh, payoff hoặc kết] | [Lý do chuyển chặng và cách thể hiện] |

## 2. Bảng Phân tích Nhịp Chi tiết 8 Cột (Beat Sheet)

<!-- REQUIRED: BEAT_SHEET_TABLE -->
<!-- FIELD_SCHEMA: Beat_ID (Bnn), Sequence_ID (SEQ-nn / PHASE-n), Time_Window, Action_Description, Psychological_Function, Loop_State, Evidence_Codes, Visual_Anchor -->
<!-- RULE: Cấm viết câu thoại kịch bản ở đây ([RULE-04-SEPARATION]). Giữ cột Loop State (N/A khi phù hợp) và Visual Anchor (VA-nn / T1–T6). -->

| Beat # | Phân đoạn / Pha | Thời lượng (`Window & s`) | Mô tả Hành động / Nút Thông tin (Không viết lời thoại) | Chức năng Tâm lý | Trạng thái Vòng lặp (`Loop State`) | Mã Bằng chứng & Fuel (`F/I/H/U`, `SF-n`) | Điểm neo Thị giác (`Visual Anchor: VA-nn & T1–T6`) |
| :---: | :---: | :---: | :--- | :--- | :---: | :---: | :--- |
| **`B01`** | [ID] | [Khung giây] | [Mở đầu theo Blueprint] | [Định hướng / Trình diễn / Đối chiếu] | [Mã vòng lặp hoặc `N/A`] | [Mã nguồn] | [`VA-n` và loại hình] |
| **`B02`** | [ID] | [Khung giây] | [Điều tiếp theo cần hiểu] | [Chức năng] | [Mã hoặc `N/A`] | [Mã nguồn] | [`VA-n` và loại hình] |

## 3. Kiểm tra tiến triển & cổng QG-4

[Dẫn các chặng thực hiện lời hứa, payoff, ngữ cảnh thiết yếu, ý đồ âm thanh và kết đã duyệt.]

- [ ] `[QG4-CRIT-1]`: Sequence Map follows the approved Narrative Engine, gives the viewer necessary context, and delivers the supported payoff and ending.
- [ ] `[QG4-CRIT-2]`: All eight Beat Sheet fields are present and the planned durations sum to the target runtime.
- [ ] `[QG4-CRIT-3]` (`[RULE-04-EVIDENCE-AND-VISUAL-TRACE]`): 100% of factual nodes trace to valid `F/I/H/U` & `SF-n` codes in `02_SOURCE_DOSSIER.md`, and every beat maps to a cleared `Visual Anchor` (`VA-n` / `T1`–`T6`) capable of sustaining its duration.
- [ ] `[QG4-CRIT-4]`: Beats implement the approved creative direction, packaging bridge, applicable anchors and human profile, visual payoff and listening intent.
- [ ] `[QG4-CRIT-5]` (`[RULE-04-SEPARATION]`): File contains zero full voice-over narration sentences or spoken dialogue lines; structural separation strictly preserved.
- [ ] `[QG4-CRIT-6]`: The selected structure is justified, including material alternatives and intentional signature choices where applicable.
