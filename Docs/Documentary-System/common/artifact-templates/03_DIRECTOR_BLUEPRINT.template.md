# 03 — Bản Thiết kế Đạo diễn (Director Blueprint)

<!-- SCHEMA: DIRECTORS_BLUEPRINT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** {{VIDEO_TITLE}} (`{{VIDEO_SLUG}}`)
- **Định dạng:** {{FORMAT}} <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Đạo diễn Khóa theo Định dạng (`ACTIVE_DIRECTING_PROFILE`):** [`Profile A: Short 9:16 (3 chặng nén · đổi trạng thái hình 3–5s · tối đa 1 khoảng lặng 0.8–1.5s ở twist cuối)` / `Profile B: Long 16:9 (0–30s xác nhận lời hứa Title/Thumbnail · bản đồ Open Loop mỗi 2–3 phút · khoảng lặng 1.0–2.5s có chọn lọc)`]
- **Ngách:** {{NICHE_NAME}}
- **Ngày lập:** {{DATE}} <!-- FORMAT: YYYY-MM-DD -->
- **Quản lý phiên bản & Hợp đồng Đóng gói (`Versioning`):**
  - `ARTIFACT_VERSION:` `1.0` · `UPSTREAM_VERSIONS:` `01 v1.0, 02 v1.0` · `LAST_VALIDATED:` `{{DATE}}`
  - `PACKAGING_STATUS:` [`PACKAGING-EVIDENCE-COMPATIBLE` → `PACKAGING-LOCKED` khi Owner ký `HG-1` *(khóa cho revision hiện tại; tái thẩm định nếu có thay đổi nội dung trọng yếu)*]
- **Cổng chất lượng:** `QG-3` — 🔴 **HUMAN GATE 1 (Owner Review)**
- **Trạng thái:** {{STATUS}} <!-- ENUM: "🟡 Chờ Owner duyệt (HG-1)", "🟢 Owner đã duyệt (HG-1)" -->

---

## 1. Tuyên ngôn Đạo diễn, Tính khả thi Tư liệu & Điểm mới (Director Statement & Feasibility)

<!-- REQUIRED: VISION, CREATIVE_FEASIBILITY, NOVELTY -->
- **Tầm nhìn trải nghiệm người xem:** [Đạo diễn muốn dẫn dắt cú lật nhận thức và cảm xúc gì cho khán giả mục tiêu của ngách?]
- **Bám sát tư liệu thật & Yêu cầu kỹ thuật (`[RULE-03-CREATIVE-FEASIBILITY]`):**
  - *Tư liệu nền (`T1–T6` từ `02_SOURCE_DOSSIER.md`):* [Khẳng định các trường đoạn chính đều neo vào tư liệu đã duyệt và khớp `Visual Coverage Verdict`]
  - *Yêu cầu kỹ thuật mới (`[TECH-REQUEST]` nếu có):* [`Không — Dùng năng lực dựng hiện có` / Hoặc mô tả rõ đồ họa/hiệu ứng mới cần Owner duyệt tại `HG-1`]
- **Điểm khác biệt so với 2 video gần nhất của kênh (`[RULE-03-NOVELTY]`):** [Nêu rõ ít nhất 1 lựa chọn cấu trúc phơi bày, cách mở đầu, motif hình ảnh hoặc âm thanh khác với 2 tập liền trước]
- **Ranh giới bất biến (`[RULE-03-SEPARATION]`):** Không viết câu thoại lời dẫn hay bảng chia shot chi tiết ở tầng này.

---

## 2. Đan cài Hai Trục Nội dung & Điểm tựa Con người (`RULE-03-DUAL-AXIS` & `RULE-03-HUMAN-SCHEMA`)

<!-- REQUIRED: MACRO_AXIS, MICRO_AXIS, HUMAN_ANCHOR -->
| Trục nội dung (theo `00_PROJECT_CONSTITUTION.md` của ngách) | Nghĩa vụ biên tập bắt buộc | Triển khai cụ thể trong tác phẩm (dẫn mã `F/I/H/U`) |
| :--- | :--- | :--- |
| **Trục Vĩ mô (`Macro Axis` — Hệ thống / Thời đại / Cơ chế / Bối cảnh lớn)** | Phải luôn neo vào hệ quả con người cụ thể hoặc vật chứng hữu hình | [Mô tả cơ chế / bối cảnh lịch sử / hệ thống văn hóa – kỹ thuật] |
| **Trục Vi mô (`Micro Axis` — Con người / Nhân chứng / Hiện vật cụ thể)** | Phải phản chiếu được bối cảnh lịch sử, văn hóa hoặc cơ chế hệ thống đứng sau nó | [Mô tả hiện vật / nhân vật / nhóm người cụ thể và sợi dây liên kết với trục vĩ mô] |

### Hồ sơ Con người (`[HUM-SCHEMA]` cho nhân vật định danh, HOẶC Điểm tựa Tập thể cho hiện vật khuyết danh / `U-n`)
<!-- SCHEMA: CHARACTER_OR_COLLECTIVE_ANCHOR -->
- **Chế độ áp dụng:** [`Nhân vật định danh (5 chiều HUM-SCHEMA)` / `Điểm tựa tập thể xác thực (Collective Human Anchor cho hiện vật khuyết danh / U-n)`]
1. **Bối cảnh & Vai trò (Context / Role):** [Vị trí của nhân vật hoặc nhóm người (thợ chế tác, cư dân, đơn vị...) kèm con số/địa điểm có nguồn]
2. **Biến cố / Trải nghiệm thực tế (Lived Event):** [Sự việc hoặc quá trình tạo tác/biến cố trực tiếp có trong hồ sơ]
3. **Lựa chọn & Hành động (Decision / Action):** [Hành động, kỹ thuật hoặc quyết định cụ thể trước hoàn cảnh]
4. **Cái giá & Hệ quả (Cost / Consequence):** [Hệ quả lịch sử, mất mát hoặc dấu tích để lại trên hiện vật/số phận]
5. **Tiếng nói trực tiếp / Neo cơ chế (Direct Voice or Niche Anchor):** [Trích mã `SF-n` phù hợp với ngách từ bảng *Niche-Adaptive Storytelling Fuel* của `02_SOURCE_DOSSIER.md`; ghi `N/A — Không có lời chứng trực tiếp` nếu là hiện vật khuyết danh hoặc chủ đề giải thích cơ chế, giữ đúng bối cảnh `Speaker Stance`]

---

## 3. Sáu Module Thiết kế Trải nghiệm Đạo diễn

### Module 1: Ý niệm Cốt lõi & Câu hỏi Kịch tính (`>= 2` phương án — `RULE-03-ALTERNATIVES`)
<!-- REQUIRED: CENTRAL_IDEA, DRAMATIC_QUESTION, COGNITIVE_EPIPHANY, MODULE1_ALTERNATIVES -->
| Phương án | Ý niệm trung tâm & Câu hỏi kịch tính | Điểm bùng nổ nhận thức (Cognitive Epiphany + mã `F/I`) | Đánh đổi (Trade-off) | Khuyến nghị |
| :--- | :--- | :--- | :--- | :---: |
| **Phương án 1A** | [Ý niệm & Câu hỏi A] | [Khoảnh khắc vỡ òa nhận thức A] | [Ưu / nhược] | 🟢 **Khuyến nghị** |
| **Phương án 1B** | [Ý niệm & Câu hỏi B khác biệt thực sự] | [Khoảnh khắc vỡ òa nhận thức B] | [Ưu / nhược] | ⚪ Dự phòng |

### Module 2: Chuyển hóa Khán giả, Cầu nối Đóng gói & Đường cong Nhịp điệu (`Packaging Bridge & Pacing Arc`)
<!-- REQUIRED: PACKAGING_BRIDGE, AUDIENCE_TRANSFORMATION, ARC_MAPPING, CTA_PLAN -->
- **Cầu nối Đóng gói → Mở đầu (`Packaging-to-Opening Bridge`, `[RULE-03-OPENING-HOOK]`):**
  - *Title / Thumbnail (hoặc 0–3 s Visual Hook) từ Tầng 1:* [Dẫn lại phương án đóng gói từ `01_EDITORIAL_DIRECTION.md` §3 (`PACKAGING-EVIDENCE-COMPATIBLE` → `PACKAGING-LOCKED` khi ký `HG-1`)]
  - *Cách xác nhận ngay ở đầu video:* [`Short 9:16`: cú ngắt thị giác/tò mò `0–3 s` không mở kiểu nhãn bảo tàng, lùi định danh về `5–10 s` / `Long 16:9`: xác nhận ngay lời hứa Title & Thumbnail và đặt cược `Stakes` trong `0:00–0:30`]
- **Sự chuyển hóa của người xem (`Audience Starting Point` → `Takeaway Insight`):**
  - *Điểm xuất phát (`Audience Starting Point` từ `01` §1.2):* [Tình trạng hiểu biết/tò mò ban đầu — `OBSERVED..NO PRIOR MODEL`]
  - *Giá trị đọng lại (`Payoff & Specific Takeaway Insight`):* [Nhận thức cụ thể, có căn cứ chứng cứ]
- **Đường cong Nhịp điệu theo `ACTIVE_DIRECTING_PROFILE`:**
  - *(Nếu `Profile A — Short 9:16`, dùng 3 chặng nén):*
    1. `Chặng 1 (0–15 s)`: `0–3 s` Visual/Curiosity Interrupt → `5–10 s` Định danh nhanh → `10–15 s` Lock-in khóa câu hỏi/căng thẳng trung tâm.
    2. `Chặng 2 (15 s – ~80%)`: Mở khóa bối cảnh tăng dần + Cú bẻ góc giữa bài (`45–60% Mid-Shift Re-hook`).
    3. `Chặng 3 (~80% – 100%)`: Cú lật nhận thức cuối (`Twist/Epiphany` + khoảng lặng duy nhất `0.8–1.5 s`) → Câu hỏi mở / Thẻ hồ sơ.
  - *(Nếu `Profile B — Long 16:9`, dùng đường cong đa sóng theo Act):*
    1. `Act I (0:00 – ~1:30)`: Xác nhận lời hứa Title/Thumbnail (`0–30 s`), neo vật chứng/tình huống và mở câu hỏi lớn.
    2. `Act II (~1:30 – ~4:30)`: Thâm nhập dữ kiện → `Mini-Payoff 1` + mở `Open Loop 1` tại phút `~2–3`.
    3. `Act III (~4:30 – ~7:30)`: Leo thang xung đột / đối chiếu đa nguồn → `Mini-Payoff 2` + mở `Open Loop 2` tại phút `~5–6`.
    4. `Act IV (~7:30 – ~10:00)`: Điểm gãy & Bùng nổ nhận thức (`Climax / Epiphany` tại phút `~8–9`).
    5. `Act V (~10:00 – hết)`: Dư âm nhân văn, trả lời trọn vẹn câu hỏi gốc và bàn giao CTA.
- **Cầu nối Series độc lập (nếu là Tập $N \ge 2$) & Hành động sau câu chuyện (CTA Plan):** [Ghi rõ ý đồ cầu nối tập trước trong 45s đầu nếu có; hình thức, vị trí và lý do của CTA hoặc chủ ý không dùng CTA. Không viết lời thoại ở đây.]

### Module 3: Kiến trúc Phơi bày Thông tin & Bảng Mốc Giữ chân (`Open Loops & Retention Checkpoints`)
<!-- REQUIRED: PLANTING_INFO, DELAYED_REVEAL, RETENTION_CHECKPOINT_TABLE, MODULE3_ALTERNATIVES -->
| Phương án Phơi bày | Trình tự Gieo thông tin (`Plants`) → Trì hoãn (`Delayed Reveal`) → Cú lật (`Twist`) | Đánh đổi giữ chân (Retention Trade-off) | Khuyến nghị |
| :--- | :--- | :--- | :---: |
| **Phương án 3A** | [Trình tự A] | [Ưu / nhược] | 🟢 **Khuyến nghị** |
| **Phương án 3B** | [Trình tự B đảo cấu trúc phơi bày] | [Ưu / nhược] | ⚪ Dự phòng |

#### Bảng Mốc Giữ chân Bắt buộc (`Retention Checkpoint Table` theo Profile đã khóa)
| Mốc thời gian / Điểm chết Retention | Cơ chế Giữ chân (`Interrupt` / `Lock-in` / `Mini-Payoff + Open Loop`) | Dữ kiện & Tư liệu neo (`F/I/H/U`, `VA-nn`, `SF-nn`) | Câu hỏi mở giữ người xem đi tiếp (không phải câu thoại) |
| :--- | :--- | :---: | :--- |
| **[Mốc 1: `0–3 s` (Short) hoặc `0:00–0:30` (Long)]** | [Ngắt mẫu thị giác / Xác nhận lời hứa Title & Thumbnail] | [`F-..`, `VA-..`, `SF-..`] | [Câu hỏi kích hoạt tò mò ngay lập tức] |
| **[Mốc 2: `10–15 s` (Short) hoặc `~2–3 min` Act I→II (Long)]** | [Khóa xung đột sau định danh / Đóng bí ẩn nhỏ 1, mở Open Loop 1] | [`F-..`, `VA-..`] | [Câu hỏi mới ngăn người xem thoát video] |
| **[Mốc 3: `45–60%` Mid-Shift (Short) hoặc `~5–6 min` Act II→III (Long)]** | [Bẻ góc nhận thức giữa bài / Đóng nhánh 2, mở Open Loop lớn hơn] | [`I-..`, `VA-..`] | [Nút thắt đẩy thẳng về cao trào] |
| **[Mốc 4: `~80–100%` Twist/Payoff (Short) hoặc `~8–9 min` Climax (Long)]** | [Giải mã câu hỏi trung tâm + Payoff] | [`F-..`, `I-..`, `VA-..`] | [Dư âm / động lực bình luận hoặc xem tập kế] |

### Module 4: Ngữ pháp Thị giác & Bảng màu (`>= 2` phương án — `RULE-03-ALTERNATIVES`)
<!-- REQUIRED: PALETTE, CAMERA_GRAMMAR, VISUAL_MOTIFS, ASSET_CLASSES, MODULE4_ALTERNATIVES -->
| Phương án Thị giác | Ngữ pháp khung hình, Nhịp đổi trạng thái hình & Motif chủ đạo | Ánh xạ lớp tư liệu (`T1–T6`) & Vùng an toàn (`9:16` / `16:9`) | Đánh đổi sản xuất | Khuyến nghị |
| :--- | :--- | :--- | :--- | :---: |
| **Phương án 4A** | [Thiết kế thị giác A] | [Danh mục `T1–T6`, nhịp đổi cảnh `3–5s` cho Short hoặc nhịp sóng cho Long] | [Ưu / nhược] | 🟢 **Khuyến nghị** |
| **Phương án 4B** | [Thiết kế thị giác B khác biệt] | [Danh mục `T1–T6` & xử lý khác] | [Ưu / nhược] | ⚪ Dự phòng |

- **Bảng màu & Tỷ lệ cỡ cảnh (Macro/CU vs MS vs WS):** [Mô tả cụ thể theo `03_STYLE_GUIDE.md` của ngách]

### Module 5: Ngữ pháp Âm thanh & Bản đồ Khoảng lặng theo Định dạng (`Format-Safe Silence Map`)
<!-- REQUIRED: BGM_CHARACTER, FOLEY_AMBIENCE, SILENCE_MAPPING -->
- **Nhạc nền chủ đạo (BGM Character):** [Mô tả âm sắc và đường cong năng lượng theo từng chặng/Act]
- **Tiếng động & Không gian nền (SFX & Ambience):** [Các lớp âm thanh thực tế phù hợp đề tài; không gán ghép âm thanh quân sự vào đề tài phi quân sự]
- **Bản đồ Khoảng lặng (`Silence Mapping` — tuân thủ trần của `ACTIVE_DIRECTING_PROFILE`):**
  - *(Short 9:16: tối đa `1` khoảng lặng `0.8–1.5 s` đặt đúng ở cú lật cuối; Long 16:9: các khoảng lặng `1.0–2.5 s` giữ Room Tone `-36 dB` sau các bước ngoặt lớn)*
  - *Khoảng lặng 1:* [Vị trí tương đối + độ dài giây + lớp âm nền `-36 dB` + lý do tâm lý]

### Module 6: Góc nhìn Tác giả, Điểm neo Giác quan (`SF-n`) & Giải mã Khán giả (`RULE-03-AUDIENCE-CALIBRATION`)
<!-- REQUIRED: AUTHORIAL_STANCE, SENSORY_ANCHORS, AUDIENCE_CALIBRATION -->
- **Góc nhìn tác giả (Authorial Stance):** [Điềm tĩnh, khách quan, nhân văn theo chuẩn ngách]
- **2–3 Điểm neo Giác quan rút từ `02_SOURCE_DOSSIER.md` §2.1 (`SF-n` — cấm tự bịa chi tiết):**
  1. [Điểm neo giác quan / tương phản vật lý 1 (`SF-01`, `F-..`)]
  2. [Điểm neo giác quan / trích dẫn nguyên bản 2 (`SF-02`, `I-..`)]
- **Giải mã Trải nghiệm theo `Audience Contract` (`[RULE-03-AUDIENCE-CALIBRATION]` — `01` §1.1 & `[TARGET_AUDIENCE]`):**
  - *Cách xử lý thị giác & cấu trúc theo `Prior Knowledge Floor/Ceiling` & `Subject Familiarity`:* [Giải thích bằng hình ảnh/chức năng trước thuật ngữ; gom bản đồ tối đa `3` vùng có mốc neo; tránh giải thích thừa những điều khán giả đã nắm]

---

## 4. Rà soát Cổng QG-3 & Phê duyệt của Owner (`🔴 HG-1`)

<!-- REQUIRED: QG3_EVALUATION_CHECKLIST, OWNER_APPROVAL_BLOCK -->
- [ ] `[QG3-CRIT-1]` (`[RULE-03-CREATIVE-FEASIBILITY]`, `[RULE-03-FACT-BASED]`, `[RULE-03-SEPARATION]`): All 6 Director Modules completed cleanly; every visual/dramatic turn maps to `F/I/H/U`, `SF-n` & `T1–T6` (any unautomated graphic flagged `[TECH-REQUEST]`) with zero fabricated drama and zero narration/shot leaks.
- [ ] `[QG3-CRIT-2]` (`[RULE-03-OPENING-HOOK]`): Packaging-to-Opening Bridge, Opening Hook (`0–3 s` Interrupt for Short; `0–30 s` Click-Promise Validation for Long), and Format Retention Checkpoints (Short 3-stage vs Long Open-Loop Map) align with the locked **Format Directing Profile**.
- [ ] `[QG3-CRIT-3]` (`[RULE-03-DUAL-AXIS]`, `[RULE-03-HUMAN-SCHEMA]`): Dual-axis balance (`Macro ↔ Micro/Human-Object`) verified per Niche Layer 0; `[HUM-SCHEMA]` applied to named figures OR verified collective human anchor used for anonymous/`U-n` subjects.
- [ ] `[QG3-CRIT-4]` (Module 5 Silence Map): Silence map obeys the active Format Directing Profile silence cap (`<= 1` pause `0.8–1.5 s` at final turn for Short; `1.0–2.5 s` room-tone pauses after major turns for Long) and specifies exact placement and rationale.
- [ ] `[QG3-CRIT-5]` (`[RULE-03-AUDIENCE-CALIBRATION]`): Visual and structural calibration to Layer 1's `Audience Contract` (`Prior Knowledge Floor/Ceiling`, `Subject Familiarity`, `Standalone Requirement`) verified against `[TARGET_AUDIENCE]`.
- [ ] `[QG3-CRIT-6]` (`[RULE-03-ALTERNATIVES]`, `[RULE-03-NOVELTY]`): Genuine alternatives (`>= 2`) shown for Modules 1, 3, and 4 with recommendation marked, plus explicit difference from the channel's last 2 videos.
- [ ] `[QG3-CRIT-7]` (Module 2 CTA Plan): Post-story viewer action (CTA, next-episode bridge, or deliberate omission) recorded with placement and rationale.
- [ ] `[QG3-CRIT-8]` (`[RULE-03-HUMAN-GATE]`): Owner formal approval recorded (`PASS 🔴 HG-1`) before pipeline resumes to Layer 4.

### Khối Ký duyệt Cổng cứng `🔴 HG-1` (Owner Sign-off)
- [ ] Phê duyệt Bản thiết kế đạo diễn để mở khóa Tầng 4 (Cấu trúc chuyện kể) và Tầng 5 (Kịch bản).
- **Phương án Owner chọn (Module 1 / 3 / 4) & Chỉ đạo:** [Ghi nguyên văn quyết định của Owner]
- **Ngày duyệt:** [YYYY-MM-DD]
- **Người duyệt:** [Nathan Tran]
