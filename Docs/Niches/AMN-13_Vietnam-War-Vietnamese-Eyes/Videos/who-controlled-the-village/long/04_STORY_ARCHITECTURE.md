# 04 — Cấu trúc Chuyện kể (Story Architecture)

<!-- SCHEMA: STORY_ARCHITECTURE_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** Tập 3 · *Who Controlled the Village?* (`who-controlled-the-village`)
- **Định dạng:** Bản dài `16:9` <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Kiến trúc Khóa theo Định dạng (`ACTIVE_ARCHITECTURE_PROFILE`):** `Profile B: Long 16:9` (`5` phân đoạn giữ chân · Intro `SEQ-01 ≤ 6% / ≤ 40 s` · Re-hook mỗi chuyển đoạn · Climax muộn `~85–92%` · Thoát nhanh `SEQ-05 ≤ 35–50 s` · Beat `15–45 s` · tổng `8–10 phút`)
- **Track & Giọng điệu Khóa:** `Track EN (Channel/)` · `International-EN` · `VOICE_PERSONA: Restrained, Grounded & Dignified`
- **Ngách:** AMN-13 · Where They Stood: Vietnam War
- **Ngày lập:** 2026-11-25 <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-4`
- **Trạng thái:** 🟡 Draft <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-4)" -->

---

## 1. So sánh Phương án Cấu trúc & Bản đồ Phân đoạn Tổng thể (`Profile B: Long 16:9`)

### 1.0. So sánh `>= 2` Phương án Cấu trúc (`RULE-04-ALTERNATIVES` & `RULE-04-NOVELTY`)
| Phương án Cấu trúc | Trình tự Phân đoạn / Trọng tâm Phơi bày | Đánh đổi Giữ chân (Retention Trade-off) | Khuyến nghị |
| :--- | :--- | :--- | :---: |
| **Phương án Cấu trúc A** | [Mô tả trình tự cấu trúc A] | [Ưu / nhược về tốc độ vào đề và giữ chân giữa bài] | 🟢 **Khuyến nghị** |
| **Phương án Cấu trúc B** | [Mô tả trình tự cấu trúc B khác biệt thực sự] | [Ưu / nhược] | ⚪ Dự phòng |

- **Điểm khác biệt cấu trúc so với 2 video gần nhất (`[RULE-04-NOVELTY]`):** [Nêu rõ điểm khác biệt so với Tập 1 & Tập 2]

<!-- REQUIRED: SEQUENCE_MAP_TABLE -->
<!-- RULES: Mọi chuyển đoạn phải ghi rõ 2 lớp: Cognitive Pivot (Đóng/Mở Open Loop nào) + Sensory Pivot (Hình/Âm đổi ra sao). -->

### 1.1. Bản đồ 5 Phân đoạn (`SEQ-01` đến `SEQ-05` — `8–10 phút`)
| Phân đoạn | Tên phân đoạn | Khung dự kiến | Tỷ lệ chuẩn | Mục tiêu tâm lý & Giữ chân | Chuyển đoạn Kép (`Cognitive Open-Loop Pivot` + `Sensory Pivot`) |
| :---: | :--- | :---: | :---: | :--- | :--- |
| **`SEQ-01`** | Click-Promise Hook, Bridge & Paradox | `0:00 - ~0:38` | `0–6%` (`≤ 40 s`) | Xác nhận lời hứa Title/Thumbnail, đặt cầu nối series `1–2` câu, mở `[OPEN-Q1]` | **Cognitive:** Mở câu hỏi gốc `Q1` · **Sensory:** Cú cắt sắc + hạ nhạc vào bằng chứng đầu tiên |
| **`SEQ-02`** | Investigation & First Turn | `~0:38 - ~2:55` | `6–32%` | Dữ kiện lớp 1; kết bằng **Re-Hook #1** bác bỏ cách đọc chỉ số bề mặt | **Cognitive:** Đóng lớp bề mặt, mở `[RE-HOOK-1 / OPEN-Q2]` · **Sensory:** Đổi cue BGM + bản đồ/tư liệu mới |
| **`SEQ-03`** | Escalation, System & Cost | `~2:55 - ~5:55` | `32–65%` | Đẩy cao mâu thuẫn quân sự ↔ con người (`Macro ↔ Micro`); kết bằng **Re-Hook #2** | **Cognitive:** Mở `[RE-HOOK-2 / OPEN-Q3]` trước khi giải mã · **Sensory:** Đổi sắc thái BGM + khoảng lặng `1.0–2.5 s` |
| **`SEQ-04`** | Climax & Delayed Epiphany | `~5:55 - ~8:20` | `65–92%` | Đỉnh đối chiếu và **Cognitive Epiphany muộn (`~85–92%`, `[PAYOFF-Q1]`)** | **Cognitive:** Giải mã `Q1` + khoảng lặng Room Tone `-36 dB` (`1.0–2.5 s`) · **Sensory:** Lắng xuống cue kết |
| **`SEQ-05`** | Fast Landing, Selected Sources & End Screen | `~8:20 - ~9:00` | `92–100%` (`≤ 35–50 s`) | Thông điệp kết bộ ba + `Selected Sources` (`CH-9`) + End Screen (cấm `> 60 s`) | **Cognitive:** Dư âm khép series · **Sensory:** Cue nhạc kết `BGM-11` tách riêng + vùng End Screen |

---

## 2. Bảng Phân tích Nhịp Chi tiết 8 Cột (`Beat Sheet` — `15–45 s/beat`)

<!-- REQUIRED: BEAT_SHEET_TABLE -->
<!-- FIELD_SCHEMA: Beat_ID (Bnn), Sequence_ID (SEQ-nn), Time_Window, Action_Description, Psychological_Function, Loop_State, Evidence_Codes, Visual_Anchor -->
<!-- RULE: Cấm viết câu thoại kịch bản ở đây ([RULE-04-SEPARATION]). Beat dài 15–45s (gắn shift hình bên trong nếu >30s). Mọi Beat phải có Loop State và Visual Anchor (VA-nn / T1–T6). -->

| Beat # | Phân đoạn | Thời lượng (`Window & s`) | Mô tả Hành động / Nút Thông tin (Không viết lời thoại) | Chức năng Tâm lý | Trạng thái Vòng lặp (`Loop State`) | Mã Bằng chứng & Fuel (`F/I/H/U`, `SF-n`) | Điểm neo Thị giác (`Visual Anchor: VA-nn & T1–T6`) |
| :---: | :---: | :---: | :--- | :--- | :---: | :---: | :--- |
| **`B01`** | `SEQ-01` | `0:00 - 0:20 (20s)` | [Xác nhận lời hứa Title/Thumbnail bằng điểm neo thực tế + đặt nghịch lý 3 vế] | `Click-Promise & Interrupt` | `[OPEN-Q1]` | `F-01`, `SF-01` | `VA-01` `[T1-ARCHIVE]` |
| **`B02`** | `SEQ-01` | `0:20 - 0:38 (18s)` | [Cầu nối `1–2` câu bối cảnh series cho người xem mới + khóa `Tension Gap`] | `Series Bridge & Lock-in` | `[ESCALATE-Q1]` | `F-02`, `I-01` | `VA-02` `[T4-EXPLANATORY]` |
| **`B03`** | `SEQ-02` | `[Window]` | [Chờ điền các beat tiếp theo khi lập Tầng 4] | `Investigation` | `[RE-HOOK-1]` | — | — |
| **`Bnn-1`** | `SEQ-04` | `[85–92%]` | [Đỉnh đối chiếu giải mã câu hỏi trung tâm + khoảng lặng Room Tone `-36 dB`] | `Cognitive Epiphany` | `[PAYOFF-Q1]` | — | — |
| **`Bnn`** | `SEQ-05` | `[≤ 35–50 s]` | [Dư âm kết bộ ba + `Selected Sources` (`CH-9`) + End Screen Playlist] | `Fast Resonance & Bridge` | `[BRIDGE-OUT]` | — | `Selected Sources` & End Screen |

---

## 3. Kiểm toán Vách đá Rớt View & Rà soát Cổng QG-4 (`Retention Cliff & Gate Audit`)

- **Kiểm tra Nén Mở bài (`Intro Compression`):** `SEQ-01 ≤ 40 s (≤ 6%)` — [Điền số đo thực tế]
- **Kiểm tra Vùng trũng Giữa bài (`Zero Dead-Zone Check`):** [Xác nhận `0` chuỗi beat `> 60 s` chỉ kể nền mà không có `[OPEN-Q#]` / `[RE-HOOK]` đang mở]
- **Kiểm tra Đỉnh muộn & Đuôi thoát nhanh (`Late Climax & Post-Climax Tail`):** [Epiphany rơi ở `[XX%]` (`85–92%`); phần còn lại sau Epiphany = `[XXs]` (`≤ 50 s`)]
- **Kiểm tra Khoảng lặng:** [Mọi khoảng lặng `1.0–2.5 s` của Blueprint đều có ô beat hoặc phân bổ riêng]

<!-- REQUIRED: EVALUATION_CHECKLIST -->
- [ ] `[QG4-CRIT-1]` (`[RULE-04-OPEN-LOOP-TRANSITIONS]`): Sequence Map obeys `Profile B: Long 16:9` (`SEQ-01 ≤ 6%`, late climax `85–92%`, fast exit `≤ 50 s`), and every transition specifies both a **Cognitive Open-Loop Pivot** and a **Sensory Pivot**.
- [ ] `[QG4-CRIT-2]` (`Procedure 3 Beat Sheet Schema`): Beat Sheet includes all 8 required columns within Long beat caps (`15–45 s`, internal visual shift noted if `> 30 s`) and sums to `8–10 min`.
- [ ] `[QG4-CRIT-3]` (`[RULE-04-EVIDENCE-AND-VISUAL-TRACE]`): 100% of factual nodes trace to valid `F/I/H/U` & `SF-n` codes in `02_SOURCE_DOSSIER.md`, and every beat maps to a cleared `Visual Anchor` (`VA-n` / `T1–T6`).
- [ ] `[QG4-CRIT-4]` (`[RULE-04-BLUEPRINT-FIDELITY]`, `[RULE-04-HUMAN-INTEGRATION]`): Full fidelity to `HG-1` Blueprint (Click-Promise, Standalone Bridge, Open Loops, dual-axis balance, Silence Map) AND all 5 `[HUM-SCHEMA]` dimensions / Collective Human Anchor verified.
- [ ] `[QG4-CRIT-5]` (`[RULE-04-SEPARATION]`): Zero full voice-over narration sentences or spoken dialogue lines.
- [ ] `[QG4-CRIT-6]` (`[RULE-04-ALTERNATIVES]`, `[RULE-04-NOVELTY]`): `>= 2` structural options compared with recommendation marked + explicit structural difference vs. Tập 1 & Tập 2 stated.
