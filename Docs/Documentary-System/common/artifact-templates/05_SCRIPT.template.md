# 05 — Kịch bản Hoàn chỉnh (Full Script)
<!-- LAYOUT: SECTIONS — không dùng bảng Markdown; dùng tiểu mục `###` và gạch đầu dòng (D-237, tables_to_sections.py) -->

<!-- SCHEMA: FULL_SCRIPT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, LANG_ROLE, NICHE_NAME, DATE, STATUS -->
- **Video:** {{VIDEO_TITLE}} (`{{VIDEO_SLUG}}`)
- **Định dạng:** {{FORMAT}} <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Giọng kể & Nhịp (`ACTIVE_SCRIPT_PROFILE`):** [`Profile A: Short 9:16` / `Profile B: Long 16:9`]. Áp dụng giọng ngách, nhịp và giới hạn đã duyệt trong Blueprint.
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

<!-- Trường: Lượt viết (Pass) · Mục tiêu trọng tâm · Số đơn vị lời · Đơn vị/phút nếu dùng · Ngày hoàn thành · Ghi chú thay đổi & Kiểm định -->
### Pass A: Structure, Meaning & Evidence
- **Mục tiêu trọng tâm:** Triển khai engine, bối cảnh cần thiết, đối chứng, quan hệ chứng cứ và mốc đã duyệt. Giữ cửa sổ beat và phân công lời/hình.
- **Số đơn vị lời:** [số đếm]
- **Đơn vị/phút nếu dùng:** —
- **Ngày hoàn thành:** {{DATE}}
- **Ghi chú thay đổi & Kiểm định:** [ghi chú]

### Pass B: Narrative Craft & Niche Voice
- **Mục tiêu trọng tâm:** Phát triển giọng đã duyệt bằng chi tiết có nguồn, hình ảnh, câu chuyển, nhịp và cảm xúc phù hợp. Giữ quy nguồn và mức chắc chắn.
- **Số đơn vị lời:** [số đếm]
- **Đơn vị/phút nếu dùng:** —
- **Ngày hoàn thành:** {{DATE}}
- **Ghi chú thay đổi & Kiểm định:** [ghi chú]

### Pass C: Editorial Refinement & Listening Experience
- **Mục tiêu trọng tâm:** Gỡ vướng khi nghe và bỏ lời thừa. Giữ câu đóng góp mạch kể, khả năng quan sát, ý nghĩa con người, không khí, cảm xúc hoặc giọng riêng. Đối chiếu thời lượng với Tầng 4.
- **Số đơn vị lời:** [số đếm]
- **Đơn vị/phút nếu dùng:** [tốc độ]
- **Ngày hoàn thành:** {{DATE}}
- **Ghi chú thay đổi & Kiểm định:** [ghi chú]

### Phần còn lại của mục

- **Tổng đơn vị lời bản cuối:** `[số đếm]` đơn vị đọc chuẩn TTS (`đơn vị đọc mở gạch nối` / `[token]` cách trắng) trên **`[N]` câu ngắn (`T01..Tnn`)** — chia từng câu ngắn độc lập, không gộp nhiều câu thành 1 khối TTS (`D-212`).
- **Thời lượng (`AA-23`):**
  - *Tính toán:* `[Giây lời]` (`[đơn vị đọc]` @ `[WPM]` `effective`) + `[giây non_vo không trùng nhau]` = **`[Tổng dự kiến] s`**, đối chiếu cửa sổ từng beat ở `04_STORY_ARCHITECTURE.md`.
  - *Đo take thật (nếu đã gen):* `[N/N]` tệp đạt **`[X] s`** (`[Y] MiB`, `[WPM thực đo] WPM`, `0` lỗi giải mã, `max_zcr`) và trạng thái nghe `1x` ở `05b` §5.
- **Tốc độ tham chiếu:** `[Ngôn ngữ]` `[Định dạng]` · `[đơn vị/phút]` (`basis=effective`).
- **Vector độ dài câu từ `check_narration.py` (`Sentence lengths:`):** `[Dán Sentence lengths + Rhythm buckets; đảm bảo câu ngắn mạch lạc, 0 câu quá dài khó nghe và đối khớp 100% AA-22 với 05b §3b & §4.]`
- **Phương án mở đầu đã chọn:** `[Cách thực hiện lời hứa mở đầu trong 0–3 s (Short) / 0–30 s (Long) và lý do. Chỉ so sánh phương án nếu còn lựa chọn sáng tạo có ý nghĩa.]`

---

## 2. Kịch bản Chi tiết từng Cảnh (Scene-by-Scene Script)

<!-- REQUIRED: SCENE_SCRIPT_BLOCKS -->
<!-- RULE: Mọi câu khẳng định dữ kiện phải ghi kèm mã bằng chứng [F-n], nhận định [I-n], giả thuyết [H-n] hoặc giai thoại [U-n]. -->
<!-- RULE: CẤM TUYỆT ĐỐI BỊA ĐẶT TÂM LÝ [RED-03] (Không tự suy diễn nội tâm hoặc bịa thoại khi không có nhật ký/hồi ký gốc). -->

<!-- RULE: Mọi câu khẳng định dữ kiện phải ghi kèm mã bằng chứng [F-n], nhận định [I-n], giả thuyết [H-n] hoặc giai thoại [U-n]. -->
<!-- RULE: CẤM TUYỆT ĐỐI BỊA ĐẶT TÂM LÝ [RED-03] (Không tự suy diễn nội tâm hoặc bịa thoại khi không có nhật ký/hồi ký gốc). -->
<!-- RULE: CHIA TỪNG CÂU NGẮN (D-212): Tách lời dẫn thành từng câu ngắn độc lập (khuyến nghị <= 15-18 từ/câu với EN hoặc gọn 1 ý trọn vẹn với VI), mỗi câu một dòng > theo đúng thứ tự T01..Tnn để khớp 1:1 với 05b §3b và §4. Không gộp 2-3 câu hoặc câu ghép nhiều mệnh đề vào 1 đơn vị TTS. -->

> **Ghi chú đồng bộ thời lượng & nhịp câu (`QG-5 -> QG-6`):** Mỗi Beat ghi rõ khung giờ, thời lượng khoảng lặng (`non_vo`), ngân sách lời (`VO avail · trần -> viết`) và tách riêng từng câu ngắn trên từng dòng `>` để giữ `1:1` parity với `05b` (`T01..Tnn`) khi căn `timeline.json`.

### Phân đoạn 1 (`SEQ-01`): [Mục đích trong cấu trúc đã duyệt]

#### Beat `B01` (`0:00 - 0:25` · `25s`: `non_vo=3s`, `VO avail=22s` · trần `[N]`, viết `[M]` từ) — [Mục đích]
- **Tín hiệu hình ảnh (Visual Cue):** `[MÃ CHUYỂN NHỊP]` [Chi tiết có nguồn, ghi rõ nhãn nguồn/tư liệu và vùng an toàn khung hình nếu cần]
- **Tín hiệu âm thanh / Khoảng lặng (`non_vo`):** [Âm thanh tư liệu nếu có nguồn, hoặc nhạc/khoảng thở `non_vo` theo kế hoạch dựng]
- **Lời dẫn (Narration)** *(mỗi câu ngắn `1` dòng `>` khớp `1:1` với `T01, T02...` ở `05b`)*:
  > <Câu ngắn 1 — đúng 1 ý độc lập, không gộp nhiều câu dài thành một khối.> `[F-01]`
  > <Câu ngắn 2 — tách riêng câu kế tiếp để dễ căn nhịp và khoảng nghỉ.> `[F-02, I-01]`

#### Beat `B02` (0:25 - 0:30) — [Ví dụ: Quan sát vật chứng]
- **Tín hiệu hình ảnh (Visual Cue):** [Chi tiết và điều người xem có thể quan sát]
- **Tín hiệu âm thanh (Audio Cue):** [Âm hoặc khoảng lặng theo Blueprint]
- **Lời dẫn (Narration):** Không có lời. [Ví dụ beat chỉ có hình khi Layer 4 đã duyệt.]

---

**Bàn giao phần kết và nguồn:** [Câu chuyển có lời nếu được chọn, thẻ nguồn chọn lọc nếu ngách yêu cầu và màn hình điều hướng. Ghi mốc từng phần và dẫn Research Notes khi áp dụng.]

## 2b. Kiểm toán Giả định Khán giả & Độ chuẩn Chứng cứ (`AA-01`..`AA-24`, [GUIDE_VOICEOVER_WRITING §2b](../guides/GUIDE_VOICEOVER_WRITING.md))

<!-- RULES: Không đánh dấu PASS/FAIL máy móc; kiểm từ góc nhìn khán giả lần đầu ("Do not assume prior knowledge unless the script explicitly establishes it") và chỉ rõ Beat/Câu cho mọi giả định hoặc sai lệch thời lượng/chứng cứ phát hiện được. -->

<!-- Trường: Mã `AA-nn` · Vị trí (`Beat / Câu`) · Phát hiện giả định (Kịch bản đang mặc định gì?) · Mức độ (`High` / `Medium` / `Low`) · Đề xuất & Trạng thái xử lý -->
### `AA-03`
- **Vị trí (`Beat / Câu`):** `B06`
- **Phát hiện giả định:** [Ví dụ: Nhắc tên đế chế/địa danh chưa định vị bối cảnh]
- **Mức độ (`High` / `Medium` / `Low`):** `Medium`
- **Đề xuất & Trạng thái xử lý:** [Đã thêm câu định vị ngắn trước khi dùng / Hoặc ghi chú bàn giao `AA-07` cho Tầng 6]

## 2c. Đọc Liên tục & Đánh giá Chất lượng `QG-5` (`Cold Read`, `Expressive Read` & `10` Chiều Chất lượng · [D-218](../../../Decisions/D-218_upgrade-layer-5-narrative-connectivity-expressive-scriptwriting-and-qg5.md))

- **Tách bạch trạng thái:** `[Script Review: Đã đọc / Chờ]` · `[Voice Performance Review trên take thật: Đã nghe / Chưa có audio]`.
- **Cold Read (đọc liên tục toàn `§3b`, bỏ qua Audio Tags / mã Beat / tên shot / ghi chú kỹ thuật):** [Ghi nhận dòng suy nghĩ có liền mạch tự nhiên từ `T01` tới câu kết không; điểm nào bị đứt hoặc mang dáng văn tài liệu]
- **Expressive Read (đánh giá theo cụm `3–6` câu liên tiếp trước khi gắn tag):** [Ghi nhận sự liên kết, trọng âm, nhịp thở, sắc thái và năng lượng xuyên câu; không để mỗi câu nghe như bắt đầu cuộc trò chuyện mới]

<!-- Trường: Chiều đánh giá · Ghi nhận thực tế & Câu dẫn chứng · Câu / đoạn yếu đã phát hiện & Đề xuất sửa cụ thể · Trạng thái -->
### 1. Natural spoken English
- **Ghi nhận thực tế & Câu dẫn chứng:** [Văn nói tự nhiên, *contractions*, nhịp thở, không giọng tài liệu nghiên cứu]
- **Câu / đoạn yếu đã phát hiện & Đề xuất sửa cụ thể:** [Ví dụ `Txx -> Tyy`: trước vs. sau]
- **Trạng thái:** [ ]

### 2. Narrator personality
- **Ghi nhận thực tế & Câu dẫn chứng:** [Khớp cá tính riêng của ngách (với AMN-13: *Vietnamese Perspective × Natural Amused Storyteller × Entertainment First*)]
- **Câu / đoạn yếu đã phát hiện & Đề xuất sửa cụ thể:** [Chỉ rõ đoạn mất giọng khi rà fact/safety & cách khôi phục]
- **Trạng thái:** [ ]

### 3. Entertainment value
- **Ghi nhận thực tế & Câu dẫn chứng:** [Sức kéo khán giả nghe tiếp, trải nghiệm khám phá thay vì bài giảng]
- **Câu / đoạn yếu đã phát hiện & Đề xuất sửa cụ thể:** [Chỉ rõ đoạn khô & phương án làm sống động]
- **Trạng thái:** [ ]

### 4. Humor quality
- **Ghi nhận thực tế & Câu dẫn chứng:** [Hài tự nhiên từ quan sát, *understatement*, *deadpan*, *callback* đúng văn hóa khán giả đích; không giải thích joke, 0 đùa trên bi kịch]
- **Câu / đoạn yếu đã phát hiện & Đề xuất sửa cụ thể:** [Chỉ rõ chỗ gượng hoặc lạm dụng/đùa sai chỗ]
- **Trạng thái:** [ ]

### 5. Emotional variation
- **Ghi nhận thực tế & Câu dẫn chứng:** [Chuyển dịch tông tôn trọng – tò mò – hóm hỉnh – suy ngẫm; nghiêm túc nhưng không phẳng cảm xúc]
- **Câu / đoạn yếu đã phát hiện & Đề xuất sửa cụ thể:** [Đoạn đều nhịp hoặc chuyển tông đột ngột]
- **Trạng thái:** [ ]

### 6. Sentence continuity
- **Ghi nhận thực tế & Câu dẫn chứng:** [Mạch liên kết xuyên cụm `3–6` câu, callback, chuyển ý tự nhiên (`D-212`)]
- **Câu / đoạn yếu đã phát hiện & Đề xuất sửa cụ thể:** [Nêu chỗ nghe như mở lại cuộc trò chuyện mới]
- **Trạng thái:** [ ]

### 7. Cultural accessibility
- **Ghi nhận thực tế & Câu dẫn chứng:** [Cầu nối ngữ cảnh văn hóa / địa danh / thành ngữ cho khán giả quốc tế (`01_EDITORIAL_RULES.md §7` nếu ngách có quy định)]
- **Câu / đoạn yếu đã phát hiện & Đề xuất sửa cụ thể:** [Chỗ cần cả nghĩa đen lẫn hàm ý văn hóa mà không biến thành bài giảng]
- **Trạng thái:** [ ]

### 8. Hidden audience assumptions
- **Ghi nhận thực tế & Câu dẫn chứng:** [Các giả định ngầm về lịch sử, địa lý, thuật ngữ, tên riêng, thành ngữ, nguyên nhân–kết quả hoặc câu đùa cần kiến thức nền]
- **Câu / đoạn yếu đã phát hiện & Đề xuất sửa cụ thể:** [Chỗ cần giải thích ngắn đời thường hoặc phân biệt *claim / recollection / estimate / editorial comment*]
- **Trạng thái:** [ ]

### 9. Factual integrity
- **Ghi nhận thực tế & Câu dẫn chứng:** [Ranh giới dữ kiện có nguồn, hồi ức, ước lượng, suy luận và nhận xét biên tập]
- **Câu / đoạn yếu đã phát hiện & Đề xuất sửa cụ thể:** [Câu nào khẳng định quá mức bằng chứng hoặc làm mất cá tính narrator khi rà fact]
- **Trạng thái:** [ ]

### 10. Audio performance on real takes (when available)
- **Ghi nhận thực tế & Câu dẫn chứng:** [Nghe cụm `3–6` câu liên tiếp trên take thật; phát âm tên riêng, nhịp thở, độ tự nhiên của tag và không chồng khoảng lặng]
- **Câu / đoạn yếu đã phát hiện & Đề xuất sửa cụ thể:** [`Pending — chưa có audio take` nếu chưa gen TTS]
- **Trạng thái:** [ ]

## 3. Rà soát Tiêu chuẩn Cổng QG-5 (Evaluation Matrix)

<!-- REQUIRED: SCRIPT_EVALUATION_CHECKLIST -->
Ghi minh chứng cho các mục đã đạt và ghi phụ thuộc được phép bàn giao kèm tầng chịu trách nhiệm, bằng chứng phải thu và cách xử lý nếu không đạt.

- [ ] `[QG5-CRIT-1]` (`[RULE-05-PASS-LOG]`): Pass Log records `Pass A: Structure, Meaning & Evidence`, `Pass B: Narrative Craft & Niche Voice` and `Pass C: Editorial Refinement & Listening Experience`, with dates, language-unit counts and concrete edits.
- [ ] `[QG5-CRIT-2]` Spoken duration and non-overlapping holds fit the approved Beat Sheet and applicable limits (`AA-23`). Distinguish estimated, proxy and configured-voice durations and listening status. Record any permitted deferral and its verification owner.
- [ ] `[QG5-CRIT-3]` (`[RULE-05-TAGGING]`, `[RULE-05-LEVEL-FREEZING]`): 100% of factual statements carry explicit `[F-n]`, `[I-n]`, `[H-n]`, `[U-n]` tags matching `02_SOURCE_DOSSIER.md` with strict Source Entailment, including event, chronology, scope and certainty. `[I-n]` uses clear concise or beat-level attribution that preserves who says what.
- [ ] `[QG5-CRIT-4]` (`[RULE-05-NO-FABRICATION]`): Historical conditions, sensory details, emotions, intentions and dialogue stay within the source record. Designed atmosphere stays distinct from historical evidence.
- [ ] `[QG5-CRIT-5]` (`[RULE-05-PRONUNCIATION]`): Review potentially difficult terms and provide guidance for identified risks. Verify machine syntax against the configured model and record pending audio verification when applicable.
- [ ] `[QG5-CRIT-6]` The selected opening fulfils the approved promise with cited support. Record its rationale. Compare alternatives only where a meaningful choice remains.
- [ ] `[QG5-CRIT-7]` (`[RULE-05-AI-DELIVERY]`): Spoken copy matches the final script after authorized transforms (`AA-22`). Internal tags are excluded, delivery cues are valid and timed silence follows the approved intent.
- [ ] `[QG5-CRIT-8]` (`Step 0 Public Evidence & CTA Handoff`): Key source labels, Selected Sources card, and draft Research Notes (where required by the niche) are mapped to source passages, and the Blueprint's CTA choice is accurately executed.
- [ ] `[QG5-CRIT-9]` (`[RULE-05-ORAL-SYNTAX]`, Pass C): Review screening in context. Resolve genuine listening difficulties while preserving niche voice and useful wording, rhythm, atmosphere and emotional weight. Check approved limits and retain wording that earns its place.
- [ ] `[QG5-CRIT-10]` (`[RULE-05-AUDIENCE-ASSUMPTION-AUDIT]`): Log `AA-01`..`AA-24` findings by beat or sentence in `05` §2b. Reconcile copy and metrics (`AA-22`) and beat timing (`AA-23`). Resolve material blockers regardless of initial severity and hand `AA-07`/`AA-24` checks to Layers 6–7.
- [ ] `[QG5-CRIT-11]` (`Cold/Expressive Read` & `10` Chiều Chất lượng · `D-218`): Đã thực hiện Cold Read liên tục & Expressive Read (cụm `3–6` câu) trong §2c; tách rõ **Script Review** và **Voice Performance Review** khi chưa có audio thật; không chấm PASS cơ học chỉ vì đủ sử liệu/schema/từ/tag.
