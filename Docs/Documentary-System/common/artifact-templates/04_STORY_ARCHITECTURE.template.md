# 04 — Cấu trúc Chuyện kể (Story Architecture)

<!-- SCHEMA: STORY_ARCHITECTURE_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** {{VIDEO_TITLE}} (`{{VIDEO_SLUG}}`)
- **Định dạng:** {{FORMAT}} <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Kiến trúc Khóa theo Định dạng (`ACTIVE_ARCHITECTURE_PROFILE`):** [`Profile A: Short 9:16 (4 pha nén · Beat 3–15s · Payoff ở ~80–88% · Thoát nhanh PHASE-4 <=8–14s)` / `Profile B: Long 16:9 (5 phân đoạn giữ chân · Intro SEQ-01 <=6% / 0:00–0:40 · Re-hook mỗi chuyển đoạn · Payoff muộn ~85–92% · Thoát nhanh SEQ-05 <=35–50s · Beat 15–45s)`]
- **Ngách:** {{NICHE_NAME}}
- **Ngày lập:** {{DATE}} <!-- FORMAT: YYYY-MM-DD -->
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.0` · `UPSTREAM_VERSIONS: 01 v1.0, 02 v1.0, 03 v1.0` · `LAST_VALIDATED: {{DATE}}`
- **Cổng chất lượng:** `QG-4`
- **Trạng thái:** {{STATUS}} <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-4)" -->

---

## 1. So sánh Phương án Cấu trúc & Bản đồ Phân đoạn Tổng thể (Sequence Map)

### 1.0. So sánh `>= 2` Phương án Cấu trúc (`RULE-04-ALTERNATIVES` & `RULE-04-NOVELTY`)
| Phương án Cấu trúc | Trình tự Phân đoạn / Trọng tâm Phơi bày | Đánh đổi Giữ chân (Retention Trade-off) | Khuyến nghị |
| :--- | :--- | :--- | :---: |
| **Phương án Cấu trúc A** | [Mô tả trình tự cấu trúc A] | [Ưu / nhược về tốc độ vào đề và độ giữ chân giữa bài] | 🟢 **Khuyến nghị** |
| **Phương án Cấu trúc B** | [Mô tả trình tự cấu trúc B khác biệt thực sự] | [Ưu / nhược] | ⚪ Dự phòng |

- **Điểm khác biệt cấu trúc so với 2 video gần nhất (`[RULE-04-NOVELTY]`):** [Nêu rõ ít nhất 1 điểm khác biệt về nhịp mở, thứ tự mở khóa hoặc vị trí đặt cú lật]

<!-- REQUIRED: SEQUENCE_MAP_TABLE -->
<!-- RULES: Chọn 1.1 (Long 16:9) hoặc 1.2 (Short 9:16) theo ACTIVE_ARCHITECTURE_PROFILE. Mọi chuyển đoạn phải ghi rõ 2 lớp: Cognitive Pivot (Đóng/Mở Open Loop nào) + Sensory Pivot (Hình/Âm đổi ra sao). -->

### 1.1. Cấu trúc Bản dài (`Profile B: Long 16:9 · Natural Runtime` — Phân đoạn Chống Rớt View, không giới hạn phút cố định `D-163`)
| Phân đoạn (`Sequence`) | Tên phân đoạn | Khung thời gian *(tỷ lệ theo độ dài tự nhiên)* | Tỷ lệ chuẩn | Mục tiêu tâm lý & Giữ chân | Chuyển đoạn Kép (`Cognitive Open-Loop Pivot` + `Sensory Pivot`) |
| :---: | :--- | :---: | :---: | :--- | :--- |
| **`SEQ-01`** | Click-Promise Hook & Setup | `0:00 - 0:40` | `0–6%` *(mở ≤ 80 từ)* | Xác nhận ngay lời hứa Title/Thumbnail, phơi bày điểm neo + `Narrative Engine` và mở `[OPEN-Q1]` | **Cognitive:** Mở câu hỏi gốc `Q1` · **Sensory:** Cú cắt sắc + hạ nhạc vào bằng chứng đầu tiên |
| **`SEQ-02`** | Investigation & First Turn | `[0:40 – ~32%]` | `6–32%` | Khám phá bối cảnh & dữ kiện lớp 1; đặt **Re-Hook** mỗi `~2–3 phút` bác bỏ cách giải thích thông thường | **Cognitive:** Đóng giả thuyết bề mặt, mở ngay `[RE-HOOK-1 / OPEN-Q2]` · **Sensory:** Đổi cue BGM + chuyển không gian/bản đồ |
| **`SEQ-03..n`** | Escalation, System & Cost | `[~32% – ~65%+]` | `32–65%` *(thêm Sequence nếu bài dài)* | Đẩy cao xung đột hệ thống & cái giá con người (`Macro ↔ Micro`); cứ `~2–3 phút` đặt 1 **Re-Hook** dẫn tới chìa khóa tiếp theo | **Cognitive:** Đẩy mâu thuẫn lên đỉnh, mở `[RE-HOOK-k / OPEN-Qk+1]` trước khi giải mã · **Sensory:** Hạ âm nền / đổi BGM mỗi `~2–3 phút` |
| **`SEQ-CLIMAX`** | Climax & Delayed Epiphany | `[~65%+ – ~92%]` | `65–92%` | Bùng nổ nhận thức và đặt **Cognitive Epiphany muộn (`~85–92%`, `[PAYOFF-Q1]`)** để giữ chân tới phút cuối | **Cognitive:** Giải mã trọn vẹn `Q1` + khoảng lặng Room Tone `-36 dB` (`1.0–2.5 s`) · **Sensory:** BGM cao trào lắng xuống cue kết |
| **`SEQ-EXIT`** | Fast Landing & Bridge | `[~92% – 100%]` | `92–100%` (`≤ 35–50 s`) | 1 thông điệp đọng lại sắc gọn + nối ngay sang CTA / End-Screen tập kế (cấm kéo lê `> 60 s` sau khi đã có đáp án) | **Cognitive:** Dư âm mở sang hành động/tập kế · **Sensory:** Cue nhạc kết tách riêng (`Outro BGM`) + vùng End-Screen |

### 1.2. Cấu trúc Bản ngắn (`Profile A: Short 9:16 · 60–130 s` — 4 Pha Nén Tốc Độ Cao)
| Pha (`Phase`) | Khung thời gian | Tỷ lệ chuẩn | Mục tiêu giữ chân | Chuyển pha Kép (`Cognitive Open-Loop Pivot` + `Sensory Pivot`) |
| :--- | :---: | :---: | :--- | :--- |
| **`PHASE-1`** (Visual & Paradox Interrupt) | `0:00 - 0:03` (`1` beat `3–5 s`) | `0–3 s` | Ngắt phản xạ quẹt bằng nghịch lý thị giác/vật lý; `0` nhãn bảo tàng/hành chính | **Cognitive:** Mở ngay `[OPEN-Q1]` từ hình ảnh đầu tiên · **Sensory:** Sonic Entry Hook `0–2 s` + cận cảnh macro |
| **`PHASE-2`** (ID & Lock-In Context) | `0:03 - ~0:25` (ID ở `5–12 s`) | `3–25%` | Định danh nhanh chủ thể, khóa chặt câu hỏi chính trước giây `15`, mở bối cảnh lớp 1 | **Cognitive:** Khóa `[ESCALATE-Q1]` ở `10–15 s` · **Sensory:** Đổi góc máy / hiện nhãn nguồn ngắn |
| **`PHASE-3`** (Evidence Turns & Late Reversal) | `~0:25 - ~1:25` | `25–88%` | Lần theo bằng chứng, bẻ góc giữa bài (`~45–60%`, `[RE-HOOK]`), chỉ ra giới hạn chứng cứ (`H-n`/`U-n`) và chốt **Twist muộn (`~80–88%`, `[PAYOFF-Q1]`)** | **Cognitive:** Bẻ hướng ở giữa bài rồi giải mã `Q1` sát cuối · **Sensory:** Khoảng lặng duy nhất `0.8–1.5 s` ngay điểm Twist |
| **`PHASE-4`** (Punch Exit & Card) | `~1:25 - ~1:35` | `88–100%` (`≤ 8–14 s`) | 1 câu hỏi mở gắn với vật chứng/chủ đề (`AX-9`) + `3–4 s` thẻ hồ sơ cuối; thoát nhanh bảo vệ Completion Rate | **Cognitive:** Để lại câu hỏi thảo luận ở bình luận · **Sensory:** Chuyển sang thẻ hồ sơ tĩnh/nhạc kết gọn |

---

## 2. Bảng Phân tích Nhịp Chi tiết 8 Cột (Beat Sheet)

<!-- REQUIRED: BEAT_SHEET_TABLE -->
<!-- FIELD_SCHEMA: Beat_ID (Bnn), Sequence_ID (SEQ-nn / PHASE-n), Time_Window, Action_Description, Psychological_Function, Loop_State, Evidence_Codes, Visual_Anchor -->
<!-- RULE: Cấm viết câu thoại kịch bản ở đây ([RULE-04-SEPARATION]). Độ dài mỗi Beat: Short 3–15s; Long 15–45s. Mọi Beat phải có Loop State và Visual Anchor (VA-nn / T1–T6). -->

| Beat # | Phân đoạn / Pha | Thời lượng (`Window & s`) | Mô tả Hành động / Nút Thông tin (Không viết lời thoại) | Chức năng Tâm lý | Trạng thái Vòng lặp (`Loop State`) | Mã Bằng chứng & Fuel (`F/I/H/U`, `SF-n`) | Điểm neo Thị giác (`Visual Anchor: VA-nn & T1–T6`) |
| :---: | :---: | :---: | :--- | :--- | :---: | :---: | :--- |
| **`B01`** | `SEQ-01` / `PHASE-1` | `0:00 - 0:04 (4s)` | Phơi bày chi tiết tương phản vật lý trên hiện vật/tư liệu, kích hoạt nghịch lý mở màn | `Curiosity Interrupt` | `[OPEN-Q1]` | `F-01`, `SF-01` | `VA-01` `[T1-ARCHIVE]` (Macro hero) |
| **`B02`** | `SEQ-01` / `PHASE-2` | `0:04 - 0:15 (11s)` | Định danh chủ thể sau cú ngắt và đặt cược mâu thuẫn giữa niềm tin mặc định với hồ sơ thật | `Tension Lock-in` | `[ESCALATE-Q1]` | `F-02`, `I-01` | `VA-02` `[T1-ARCHIVE]` |
| **`B03`** | `SEQ-02` / `PHASE-3` | `0:15 - 0:30 (15s)` | Đưa bằng chứng lớp 1 và bẻ gãy cách giải thích dễ dãi ban đầu, mở ra câu hỏi tầng sâu | `Mid-Shift / Complication` | `[RE-HOOK-1]` / `[OPEN-Q2]` | `F-03`, `I-02`, `SF-02` | `VA-03` `[T4-EXPLANATORY]` (Map/Diagram) |
| **`B04`** | `SEQ-04` / `PHASE-3` | `[Khung Climax 80–92%]` | Đặt bằng chứng quyết định giải mã nghịch lý trung tâm + khoảng lặng chiến lược (`0.8–1.5s` Short / `1.5–2.0s` Long) | `Cognitive Epiphany` | `[PAYOFF-Q1]` | `F-04`, `I-03` | `VA-04` `[T1-ARCHIVE]` |
| **`B05`** | `SEQ-05` / `PHASE-4` | `[Khung Exit ≤14s / ≤50s]` | Chốt thông điệp đọng lại + câu hỏi thảo luận / bàn giao màn hình kết | `Fast Resonance & CTA` | `[BRIDGE-OUT]` | `I-04` | `VA-05` `[T1-ARCHIVE]` / End Card |

---

## 3. Kiểm toán Vách đá Rớt View & Rà soát Cổng QG-4 (Retention Cliff & Gate Audit)

- **Kiểm tra Nén Mở bài (`Intro Compression`):** [`SEQ-01 <= 40s (6%)` cho Long / `PHASE-1 0–3s + Lock-in <= 15s` cho Short]
- **Kiểm tra Vùng trũng Giữa bài (`Zero Dead-Zone Check`):** [Xác nhận không có chuỗi beat `> 60 s` (Long) hoặc `> 15 s` (Short) chỉ kể nền mà không có `[OPEN-Q#]` / `[RE-HOOK]` đang mở]
- **Kiểm tra Đỉnh muộn & Đuôi thoát nhanh (`Late Climax & Post-Climax Tail`):** [Epiphany rơi ở `[XX%]` (`85–92%` Long / `80–88%` Short); thời lượng còn lại sau Epiphany = `[XXs]` (`<= 50 s` Long / `<= 14 s` Short)]

<!-- REQUIRED: EVALUATION_CHECKLIST -->
- [ ] `[QG4-CRIT-1]` (`[RULE-04-OPEN-LOOP-TRANSITIONS]`): Sequence Map obeys the locked **Format Architecture Profile** retention windows (compressed intro `<= 6%` Long / `0–3 s` Short, late climax `85–92%` Long / `80–88%` Short, fast exit `<= 50 s` Long / `<= 14 s` Short), and every transition specifies both a **Cognitive Open-Loop Pivot** and a **Sensory Pivot**.
- [ ] `[QG4-CRIT-2]` (`Procedure 3 Beat Sheet Schema`): Beat Sheet includes all 8 required columns (`Beat ID`, `Seq/Phase`, `Duration`, `Core Action`, `Psych Function`, `Loop State`, `Evidence/Fuel Codes`, `Visual Anchor`) within format beat-length caps (`3–15 s` Short / `15–45 s` Long) and sums to the target runtime.
- [ ] `[QG4-CRIT-3]` (`[RULE-04-EVIDENCE-AND-VISUAL-TRACE]`): 100% of factual nodes trace to valid `F/I/H/U` & `SF-n` codes in `02_SOURCE_DOSSIER.md`, and every beat maps to a cleared `Visual Anchor` (`VA-n` / `T1`–`T6`) capable of sustaining its duration.
- [ ] `[QG4-CRIT-4]` (`[RULE-04-BLUEPRINT-FIDELITY]`, `[RULE-04-HUMAN-INTEGRATION]`): Full fidelity to the `HG-1` Blueprint (Packaging-to-Opening Bridge, Retention Checkpoints, dual-axis balance, Format Silence Cap) AND `[HUM-SCHEMA]` / collective human anchor integration verified.
- [ ] `[QG4-CRIT-5]` (`[RULE-04-SEPARATION]`): File contains zero full voice-over narration sentences or spoken dialogue lines; structural separation strictly preserved.
- [ ] `[QG4-CRIT-6]` (`[RULE-04-ALTERNATIVES]`, `[RULE-04-NOVELTY]`): At least 2 genuinely different structural options compared with recommendation marked, plus explicit structural difference from the channel's last 2 videos stated.
