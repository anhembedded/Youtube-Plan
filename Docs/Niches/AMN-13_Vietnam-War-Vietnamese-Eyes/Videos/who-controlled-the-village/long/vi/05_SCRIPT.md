# 05 — Kịch bản Hoàn chỉnh (Full Script · Tiếng Việt — `Track VI` `Channel-vi/`)

<!-- SCHEMA: FULL_SCRIPT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, LANG_ROLE, NICHE_NAME, DATE, STATUS -->
- **Video:** Tập 3 · *Ai thực sự kiểm soát ngôi làng?* (`who-controlled-the-village`)
- **Định dạng:** Bản dài `16:9` (thời lượng tự nhiên theo nội dung, `D-163`) <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Giọng kể & Nhịp độ Khóa (`ACTIVE_SCRIPT_PROFILE`):** `Profile B: Long 16:9` (`0:00–0:30` Click-Promise + cầu nối series `≤ 45 s` · `80%` Conversational Tension / `20%` Climax · `Re-hook` mở câu hỏi mới ở mỗi điểm chuyển `SEQ` · tương phản câu `S/M/L` trần `≤ 25` từ · thoát nhanh `SEQ-05 ≤ 35–50 s` · tốc độ VI tham chiếu `120–145 WPM` hoặc mốc ngách `140–150 WPM`)
- **Track & Giọng điệu (`00_PROJECT_CONSTITUTION.md` §0 & [D-153](../../../../../../Decisions/D-153_amn13-separate-vietnamese-comic-channel.md)):** `Track VI (Channel-vi/)` · `Domestic-VN` (chuyển thể tiếng Việt tự nhiên cho khán giả trong nước, **bỏ giải thích thừa kiến thức văn hóa/địa danh Việt Nam phổ thông**, đồ họa 2D Comic AI Hybrid) · `VOICE_PERSONA: Restrained, Grounded & Dignified`
- **Ngôn ngữ:** Tiếng Việt (Vietnamese) <!-- ENUM: "Tiếng Anh", "Tiếng Việt" -->
- **Vai trò ngôn ngữ:** Ngôn ngữ chuyển thể theo D-127 <!-- ENUM: "Ngôn ngữ nguồn (Source Language)", "Ngôn ngữ chuyển thể theo D-127" -->
- **Ngách:** AMN-13 · Where They Stood: Vietnam War
- **Ngày lập:** 2026-11-25 <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-5`
- **Trạng thái:** 🟡 Draft <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-5)" -->

---

## 1. Nhật ký Ba Lượt Chuyển thể & Sàng lọc Nhịp câu (`Pass Log & check_vi.py / check_narration.py`)

<!-- REQUIRED: THREE_PASS_LOG_TABLE -->
<!-- RULES: Chuyển thể theo D-127 & adapt-video-vietnamese (cấm dịch word-by-word từ EN): Pass A (Khớp Beat & Loop State + F/I/H/U) -> Pass B (Khẩu ngữ Việt Conversational Tension + Spoken Alias ≤5 từ + bỏ giải thích thừa Domestic-VN) -> Pass C (Nén chữ S/M/L, check_vi.py + check_narration.py). -->

| Lượt viết (Pass) | Mục tiêu trọng tâm | Số từ thực tế | Tốc độ WPM ước tính | Ngày hoàn thành | Ghi chú thay đổi & Kiểm định |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Pass A: Structure, Loops & Evidence** | Khớp Beat Sheet (`04`) & `[F/I/H/U]` từ bản EN gốc (`../en/05_SCRIPT.md`), lập bảng tên riêng/thuật ngữ | [số từ] | — | [YYYY-MM-DD] | [ghi chú] |
| **Pass B: Conversational Tension (`Domestic-VN`)** | Kể bằng khẩu ngữ Việt tự nhiên, dùng `Spoken Alias ≤ 5 từ`, lược giải thích thừa cho khán giả Việt | [số từ] | — | [YYYY-MM-DD] | [ghi chú] |
| **Pass C: Compression & `S/M/L` Rhythm** | Nén câu `≤ 25` từ, trộn câu ngắn `S (≤7 từ)` ngắt chuỗi `M/L`, chạy `check_vi.py` & `check_narration.py` | [số từ] | [140–150 WPM] | [YYYY-MM-DD] | [ghi chú] |

- **Tổng số từ bản hoàn thiện:** `[số từ]`
- **Thời lượng đọc dự kiến (`words ÷ WPM + khoảng lặng`):** `[phút:giây]`
- **Vector độ dài câu từ `check_narration.py` (`Sentence lengths:`):** `[Chờ chạy sau khi hoàn thiện en/05_SCRIPT.md]`

### Bảng Tên riêng & Thuật ngữ (`adapt-video-vietnamese` §3a)
| Thuật ngữ / Tên riêng gốc | Dạng tiếng Việt chuẩn | Căn cứ |
| :--- | :--- | :--- |
| [Chờ điền khi chuyển thể] | — | — |

---

## 2. Kịch bản Chi tiết từng Nhịp (`Scene-by-Scene Script`)

<!-- REQUIRED: SCENE_SCRIPT_BLOCKS -->
<!-- RULE: Giữ nguyên mọi mã [F-n], [I-n], [H-n], [U-n] và mức chắc chắn từ bản EN gốc (D-127). -->
<!-- RULE: CẤM TUYỆT ĐỐI BỊA ĐẶT TÂM LÝ [RED-03]. -->

### `SEQ-01` · Mở đầu, Cầu nối Series & Nghịch lý (`0:00 - ~0:38`)

#### Beat `B01` (0:00 - 0:20) — [Chờ chuyển thể sau khi `../en/05_SCRIPT.md` đạt `QG-5`]
- **Tín hiệu hình ảnh 2D Comic (`Channel-vi/`):** [Tham khảo `images/` làm mẫu vẽ 2D *ligne-claire* + thẻ Polaroid `T1` nếu cần bằng chứng gốc]
- **Tín hiệu âm thanh (`Audio Cue`):** [Tái sử dụng `SFX`/`BGM` từ bản EN]
- **Lời dẫn (`Narration`):**
  > [Chờ chuyển thể theo D-127 & `adapt-video-vietnamese`]

---

## 3. Rà soát Tiêu chuẩn Cổng QG-5 (`Evaluation Matrix`)

<!-- REQUIRED: SCRIPT_EVALUATION_CHECKLIST -->
- [ ] `[QG5-CRIT-1]` (`[RULE-05-PASS-LOG]`): Pass Log records all 3 passes with dates, word counts, and `check_vi.py` / `check_narration.py` notes.
- [ ] `[QG5-CRIT-2]` (`Format Runtime Fit`): Estimated runtime matches natural story & evidence depth (`D-163`) with `SEQ-05` exit tail `<= 50 s`.
- [ ] `[QG5-CRIT-3]` (`[RULE-05-TAGGING]`, `[RULE-05-LEVEL-FREEZING]`): 100% `[F/I/H/U]` tags & qualifiers preserved verbatim from `en/05_SCRIPT.md`; Vietnamese `<= 5-word` Spoken Attribution Aliases used for `[I-n]`.
- [ ] `[QG5-CRIT-4]` (`[RULE-05-NO-FABRICATION]`): Zero psychological fabrication `[RED-03]`.
- [ ] `[QG5-CRIT-5]` (`[RULE-05-PRONUNCIATION]`): `05b_VOICE_PRODUCTION.md` covers 100% of foreign names, terms, and ambiguous Sino-Vietnamese words.
- [ ] `[QG5-CRIT-6]` (`[RULE-05-ALTERNATIVES]`): Opening variants verified cleanly (adapted from approved `en/05_SCRIPT.md`).
- [ ] `[QG5-CRIT-7]` (`[RULE-05-AI-DELIVERY]`): Clean Eleven v4/v3 cues (`strip_voice_tags.py` clean), `[F-n]` stripped from `05b` TTS copy, and `1.0–2.5 s` silences isolated as `video-retime` notes.
- [ ] `[QG5-CRIT-8]` (`Domestic-VN Track VI Calibration`): Unnecessary domestic explanations stripped for Vietnamese viewers; `Channel-vi/` CTA & source transparency handoff aligned.
- [ ] `[QG5-CRIT-9]` (`[RULE-05-ORAL-SYNTAX]` & `Profile B` Retention Check): `check_vi.py` & `check_narration.py` passed (`0` runs `> 3` same-bucket `M/L` sentences, ceiling `<= 25` words).
