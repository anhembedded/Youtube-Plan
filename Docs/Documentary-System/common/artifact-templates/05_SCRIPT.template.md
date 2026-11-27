# 05 — Kịch bản Hoàn chỉnh (Full Script)

<!-- SCHEMA: FULL_SCRIPT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, LANG_ROLE, NICHE_NAME, DATE, STATUS -->
- **Video:** {{VIDEO_TITLE}} (`{{VIDEO_SLUG}}`)
- **Định dạng:** {{FORMAT}} <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Giọng kể & Nhịp độ Khóa theo Định dạng (`ACTIVE_SCRIPT_PROFILE`):** [`Profile A: Short 9:16 (Trần câu 15–18 từ · cấm thông tin hành chính ở 0–15s / ~45 từ đầu · tương phản độ dài câu S/M/L · 1 Mid-Shift Re-hook · tối đa 1 khoảng lặng 0.8–1.5s ở twist cuối)` / `Profile B: Long 16:9 (0–30s xác nhận Title/Thumbnail · Conversational Tension ~80% + Climax ~20% · Re-hook mở câu hỏi mới ở mỗi điểm chuyển Sequence · tương phản nhịp sóng S/M/L trần 25 từ · thoát nhanh SEQ-05 <=35–50s)`]
- **Ngôn ngữ:** {{LANG}} <!-- ENUM: "Tiếng Anh", "Tiếng Việt" -->
- **Vai trò ngôn ngữ:** {{LANG_ROLE}} <!-- ENUM: "Ngôn ngữ nguồn (Source Language)", "Ngôn ngữ chuyển thể theo D-127" -->
- **Ngách:** {{NICHE_NAME}}
- **Ngày lập:** {{DATE}} <!-- FORMAT: YYYY-MM-DD -->
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.0` · `UPSTREAM_VERSIONS: 01 v1.0, 02 v1.0, 03 v1.0, 04 v1.0` · `LAST_VALIDATED: {{DATE}}`
- **Cổng chất lượng:** `QG-5`
- **Trạng thái:** {{STATUS}} <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-5)" -->

---

## 1. Nhật ký Ba Lượt Viết & Sàng lọc Nhịp câu (Pass Log & `check_narration.py` Vector)

<!-- REQUIRED: THREE_PASS_LOG_TABLE -->
<!-- RULES: Pass A (Structure, Open Loops & Evidence) -> Pass B (Conversational Tension & Clarity-First Spoken Aliases) -> Pass C (Compression & S/M/L Rhythm Contrast). -->

| Lượt viết (Pass) | Mục tiêu trọng tâm | Số từ thực tế | Tốc độ WPM ước tính | Ngày hoàn thành | Ghi chú thay đổi & Kiểm định |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Pass A: Structure, Loops & Evidence** | Khớp 100% Beat Sheet (`04`), thực thi các mốc `[OPEN-Q#]` / `[RE-HOOK]` / `[PAYOFF-Q#]` và gắn mã `[F/I/H/U]` | [số từ] | — | {{DATE}} | [ghi chú] |
| **Pass B: Conversational Tension** | Chuyển sang giọng kể giàu sức căng tự nhiên (*smart-friend tone*), cài `Niche-Adaptive Storytelling Fuel (SF-n)` và `Spoken Alias` (ưu tiên `≤ 5 từ`, linh hoạt theo độ rõ) cho `[I-n]` | [số từ] | — | {{DATE}} | [ghi chú] |
| **Pass C: Compression & `S/M/L` Rhythm** | Nén câu theo `ACTIVE_SCRIPT_PROFILE`, trộn câu ngắn `S (≤7 từ)` phá chuỗi câu `M/L` (`≤3` câu cùng nhóm liên tiếp), kiểm `check_narration.py` | [số từ] | [WPM] | {{DATE}} | [ghi chú] |

- **Tổng số từ bản hoàn thiện:** `[số từ]`
- **Thời lượng đọc dự kiến (`words ÷ WPM + khoảng lặng`):** `[phút:giây]` (so với thời lượng mục tiêu của `04`; thời lượng `SEQ-05` / `PHASE-4` sau Epiphany = `[XXs]`)
- **Tốc độ đọc tham chiếu (WPM):** `[WPM]` (Short: VI `150–170` / EN `160–180`; Long: VI `120–145` / EN `130–155`, ưu tiên tốc độ đo thực tế của giọng ngách)
- **Vector độ dài câu từ `check_narration.py` (`Sentence lengths:`):** `[Dán chuỗi độ dài câu và xác nhận 0 lỗi REVIEW / 0 chuỗi > 3 câu M hoặc L liên tiếp]`

---

## 2. Kịch bản Chi tiết từng Cảnh (Scene-by-Scene Script)

<!-- REQUIRED: SCENE_SCRIPT_BLOCKS -->
<!-- RULE: Mọi câu khẳng định dữ kiện phải ghi kèm mã bằng chứng [F-n], nhận định [I-n], giả thuyết [H-n] hoặc giai thoại [U-n]. -->
<!-- RULE: CẤM TUYỆT ĐỐI BỊA ĐẶT TÂM LÝ [RED-03] (Không tự suy diễn nội tâm hoặc bịa thoại khi không có nhật ký/hồi ký gốc). -->

### Phân đoạn 1: Mở đầu — Bối cảnh & Nghịch lý (0:00 - 1:30)

#### Beat `B01` (0:00 - 0:25) — Tiếng động trong lòng chảo
- **Tín hiệu hình ảnh (Visual Cue):** [Extreme Close-Up lướt chậm trên bề mặt bản đồ tác chiến năm 1965 đã ố vàng, vết gập rách ở thung lũng Ia Drang]
- **Tín hiệu âm thanh (Audio Cue):** [Tiếng drone điện tử trầm thấp kết hợp tiếng côn trùng rừng nhiệt đới khẽ (-36 dB)]
- **Lời dẫn (Narration):**
  > "Tháng 11 năm 1965, giữa lòng thung lũng Ia Drang hoang vu, một thử nghiệm quân sự chưa từng có tiền lệ trong lịch sử chiến tranh hiện đại chính thức bắt đầu. [F-01]
  > Những chiếc trực thăng vũ trang mang theo học thuyết cơ động đường không tối tân nhất của Lầu Năm Góc, tin rằng hỏa lực áp đảo sẽ nhanh chóng đè bẹp đối phương." [I-01]

#### Beat `B02` (0:25 - 0:55) — Nghịch lý chiến thuật
- **Tín hiệu hình ảnh (Visual Cue):** [Cắt sang chân dung đen trắng của hai vị chỉ huy đối địch: Trung tá Hal Moore và Thượng tá Nguyễn Hữu An]
- **Tín hiệu âm thanh (Audio Cue):** [Tiếng gõ kim loại ngắt quãng, âm lượng BGM hạ xuống -24 dB nhường chỗ cho giọng đọc]
- **Lời dẫn (Narration):**
  > "Nhưng ở phía bên kia chiến tuyến, những người lính bộ binh đối đầu với họ không rút lui vào rừng sâu. [F-02]
  > Họ chọn một cách đánh hoàn toàn bất ngờ: chủ động áp sát, bám thắt lưng, vô hiệu hóa toàn bộ ưu thế pháo binh và không quân đối phương." [F-03]

---

### Phân đoạn 2: Thâm nhập — Lần theo dấu vết (1:30 - 3:45)
<!-- Tiếp tục cấu trúc chuẩn cho các beat tiếp theo B03 đến B10... -->

---

**Bàn giao phần kết và nguồn:** [Câu chuyển có lời nếu được chọn, thẻ nguồn chọn lọc nếu ngách yêu cầu và màn hình điều hướng. Ghi mốc từng phần và dẫn Research Notes khi áp dụng.]

## 2b. Kiểm toán Giả định Khán giả & Độ chuẩn Chứng cứ (`AA-01`..`AA-24`, [GUIDE_VOICEOVER_WRITING §2b](../guides/GUIDE_VOICEOVER_WRITING.md))

<!-- RULES: Không đánh dấu PASS/FAIL máy móc; kiểm từ góc nhìn khán giả lần đầu ("Do not assume prior knowledge unless the script explicitly establishes it") và chỉ rõ Beat/Câu cho mọi giả định hoặc sai lệch thời lượng/chứng cứ phát hiện được. -->

| Mã `AA-nn` | Vị trí (`Beat / Câu`) | Phát hiện giả định (Kịch bản đang mặc định gì?) | Mức độ (`High` / `Medium` / `Low`) | Đề xuất & Trạng thái xử lý |
| :---: | :---: | :--- | :---: | :--- |
| `AA-03` | `B06` | [Ví dụ: Nhắc tên đế chế/địa danh chưa định vị bối cảnh] | `Medium` | [Đã thêm câu định vị ngắn trước khi dùng / Hoặc ghi chú bàn giao `AA-07` cho Tầng 6] |

## 3. Rà soát Tiêu chuẩn Cổng QG-5 (Evaluation Matrix)

<!-- REQUIRED: SCRIPT_EVALUATION_CHECKLIST -->
- [ ] `[QG5-CRIT-1]` (`[RULE-05-PASS-LOG]`): Pass Log records all 3 passes (`Pass A: Structure & Loops`, `Pass B: Conversational Tension`, `Pass C: Compression & S/M/L Rhythm Contrast`) with dates, word counts, and concrete edit notes.
- [ ] `[QG5-CRIT-2]` (`Format Runtime Fit`): Estimated runtime (`words ÷ measured/reference WPM + silence seconds`) fits the target runtime of `04_STORY_ARCHITECTURE.md` within the niche's tolerance, with `SEQ-01 <= 80` words on Long (`0–15 s <= ~45` words on Short) and post-climax exit tail inside budget (`<= 50 s` Long / `<= 14 s` Short).
- [ ] `[QG5-CRIT-3]` (`[RULE-05-TAGGING]`, `[RULE-05-LEVEL-FREEZING]`): 100% of factual statements carry explicit `[F-n]`, `[I-n]`, `[H-n]`, `[U-n]` tags matching `02_SOURCE_DOSSIER.md` and its `Scope Boundary` / `Evidence Limitation` / `Quantitative Scope`; `[I-n]` uses concise clarity-first Spoken Attribution Aliases or beat-level attribution (zero repetitive Wikipedia clauses).
- [ ] `[QG5-CRIT-4]` (`[RULE-05-NO-FABRICATION]`): Zero psychological fabrication `[RED-03]`; every emotional state or quote traces to `SF-n` / `F-n` / `I-n` in `02_SOURCE_DOSSIER.md`.
- [ ] `[QG5-CRIT-5]` (`[RULE-05-PRONUNCIATION]`): `05b_VOICE_PRODUCTION.md` provides phonetic respelling (`/IPA/` or phonetic guide) for 100% of proper names, places, codes, and ambiguous Sino-Vietnamese terms.
- [ ] `[QG5-CRIT-6]` (`[RULE-05-ALTERNATIVES]`): At least 2 genuinely different opening variants shown for `B01` with retention trade-offs and the recommended one marked (zero Hook Overclaim).
- [ ] `[QG5-CRIT-7]` (`[RULE-05-AI-DELIVERY]`): Both `05_SCRIPT.md` and `05b_VOICE_PRODUCTION.md` use valid model delivery cues (`strip_voice_tags.py` clean), strip `[F-n]` tags from `05b` TTS copy, and isolate exact-second silences as `video-retime` notes obeying the Format Silence Cap.
- [ ] `[QG5-CRIT-8]` (`Step 0 Public Evidence & CTA Handoff`): Key source labels, Selected Sources card, and draft Research Notes (where required by the niche) are mapped to source passages, and the Blueprint's CTA choice is accurately executed.
- [ ] `[QG5-CRIT-9]` (`[RULE-05-ORAL-SYNTAX]` & Format Retention Check): `check_narration.py` screening passed and `Sentence lengths:` vector verified: (a) opening obeys Format Profile (`0–3 s` interrupt + zero admin clutter in `0–15 s` for Short; `0:00–0:30` Click-Promise Validation for Long), (b) sentence lengths obey Format ceiling (`<= 15–18` words Short; `<= 25` words Long) with `S/M/L` rhythm contrast (`0` runs of `> 3` consecutive same-bucket `M`/`L` sentences), and (c) every Beat Sheet `[RE-HOOK]` / `[OPEN-Q#]` is verbalized cleanly.
- [ ] `[QG5-CRIT-10]` (`[RULE-05-AUDIENCE-ASSUMPTION-AUDIT]`): First-time listener & fidelity audit against `AA-01`..`AA-24` (`GUIDE_VOICEOVER_WRITING.md` §2b, calibrated to `01_EDITORIAL_DIRECTION.md` §1.1 `Audience Contract`) is logged in `05_SCRIPT.md` §2b with exact-match Pass Log parity (`AA-22`), reconciled per-beat spoken runtime (`AA-23`), specific `Beat/Sentence` findings and `High` / `Medium` / `Low` severities; `0` unresolved `High` gaps remain, and `AA-07`/`AA-24` visual/end-screen demands are handed explicitly to Layer 6 (`06_VISUAL_STORYBOARD.md`).
- [ ] `[QG5-CRIT-10]` (`[RULE-05-AUDIENCE-ASSUMPTION-AUDIT]`): First-time listener & fidelity audit against `AA-01`..`AA-24` (`GUIDE_VOICEOVER_WRITING.md` §2b) is logged in `§2b` with exact-match Pass Log parity (`AA-22`), reconciled per-beat runtime (`AA-23`), concrete `Beat/Sentence` citations and `High`/`Medium`/`Low` severities; `0` unresolved `High` gaps remain and `AA-07`/`AA-24` visual/end-screen demands are handed to Layer 6.
