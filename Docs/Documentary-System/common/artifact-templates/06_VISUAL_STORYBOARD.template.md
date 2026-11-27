# 06 — Bảng Phân cảnh Thị giác (Visual Storyboard)

<!-- SCHEMA: VISUAL_STORYBOARD_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG_ROLE, NICHE_NAME, DATE, STATUS -->
- **Video:** {{VIDEO_TITLE}} (`{{VIDEO_SLUG}}`)
- **Định dạng:** {{FORMAT}} <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Phân cảnh Khóa theo Định dạng (`ACTIVE_STORYBOARD_PROFILE`):** [`Profile A: Short 9:16 (nhịp 1.5–3.5s ở 0–15s đầu & 3–5s ở thân bài · không giữ hình tĩnh >3.5s · Safe Zone top >=12%, bottom >=28%, right >=15%)` / `Profile B: Long 16:9 · Natural Runtime (nhịp 4–10s/shot co giãn tự nhiên theo độ dài nội dung, gom theo Sequence · cấm >2 thẻ chữ FX-07 liên tiếp · bắt buộc kiểm tra 60–90s Moving Preview)`]
- **Ngôn ngữ kịch bản gốc (Baseline Language):** {{LANG_ROLE}} <!-- ENUM: "Tiếng Anh", "Tiếng Việt" theo D-127 -->
- **Ngách:** {{NICHE_NAME}}
- **Ngày lập:** {{DATE}} <!-- FORMAT: YYYY-MM-DD -->
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.0` · `UPSTREAM_VERSIONS: 01 v1.0, 02 v1.0, 03 v1.0, 04 v1.0, 05 v1.0` · `LAST_VALIDATED: {{DATE}}`
- **Cổng chất lượng:** `QG-6` (sau khi đạt chuyển sang Hội đồng 5 vai `QG-7` trước khi trình 🔴 **HUMAN GATE 2**)
- **Trạng thái:** {{STATUS}} <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-6)" -->

---

## 1. Nguyên tắc Thị giác & Thực thi (`RULE-06-PRODUCTION-GROUNDING` & `RULE-06-VALUE-ADD-VISUALS`)

1. **Tầm nhìn sắc bén, thông số thực thi được (`[RULE-06-PRODUCTION-GROUNDING]`):** Mọi hiệu ứng chuyển động/đồ họa phải ánh xạ vào danh mục `FX-nn` hiện có của kênh. Nếu shot cần tư liệu/hiệu ứng mới chưa có sẵn, bắt buộc ghi kèm phương án dự phòng thực thi được ngay: `[Asset Spec mới: <mô tả> | FALLBACK: <shot thay thế bằng tư liệu có sẵn>]`.
2. **Mục đích thị giác rõ ràng (`Visual Purpose` — chống ép ẩn dụ sáo rỗng):** Không ghép danh từ trong lời đọc với ảnh tĩnh minh họa lười biếng, và không bịa ẩn dụ văn vẻ cho các shot kỹ thuật. Mỗi shot ở Cột 6 bắt buộc gắn 1 nhãn chức năng:
   - `[HOOK-CONTRAST]`: Tương phản thị giác / nghịch lý mở màn giữ chân.
   - `[PROOF]`: Bằng chứng tư liệu, văn bản, số đo hoặc chi tiết vật lý chứng minh cho lời kể.
   - `[ORIENTATION]`: Bản đồ (`FX-08`), sơ đồ không gian hoặc mốc thời gian định vị cho người xem.
   - `[SCALE]`: So sánh kích thước, quy mô, tương quan lực lượng/vật thể.
   - `[METAPHOR]`: Ẩn dụ thị giác hoặc đối vị cảm xúc (chỉ dùng khi hình ảnh thực sự mang tầng nghĩa ẩn dụ).
   - `[BREATH]`: Nhịp nghỉ thị giác / khoảng lặng chiêm nghiệm khớp Silence Map.
3. **Phân tách Chữ trên hình (`On-Screen Text Layer`) khỏi Phụ đề & Bản đồ tự hiểu khi tắt tiếng (`[RULE-06-MAP-SELF-EXPLANATORY]`):**
   - Cấm dùng hộp chữ `FX-07` lặp lại hoặc tóm tắt nguyên văn lời thoại đang đọc.
   - Mọi bản đồ (`FX-08`) bắt buộc có tiêu đề mục đích, nhãn vùng/lộ trình có ngữ cảnh, chú thích phạm vi + nguồn và **bắt buộc có chuyển động (animation)** để tự hiểu được khi tắt tiếng.
4. **Phân loại Tính toàn vẹn Tư liệu (`T1–T6`, cấm `T7`) `[RED-04]` (nhãn hiển thị theo ngôn ngữ đích `[lang]`):**
   - `[T1-ARCHIVE]`, `[T2-ILLUSTRATIVE]`, `[T3-RESTORED]` (`"Restored"` / `"Phục chế"`), `[T4-EXPLANATORY]`, `[T5-RECONSTRUCTION]`, `[T6-CONTEMPORARY]` (`"Contemporary footage"` / `"Hiện trường ngày nay"`). Cấm tuyệt đối `[T7-AI-SYNTH-PROHIBITED]`.
5. **Bàn giao CTA & Màn hình kết:** [Ghi rõ vị trí, thời lượng, chữ trên hình, vùng chừa nút End-Screen tương tác (với Long 16:9) hoặc thẻ hồ sơ cuối (với Short 9:16) theo Module 2 của Blueprint.]
6. **Điểm mới so với 2 video gần nhất (`[RULE-06-NOVELTY]`):** [Nêu rõ ít nhất 1 lựa chọn thị giác hoặc âm thanh khác với 2 tập liền trước.]

---

## 2. Bảng Phân cảnh Chi tiết 10 Trường (10-Field Shot-by-Shot Table)

<!-- REQUIRED: SHOT_TABLE_10_FIELDS -->
<!-- PARSER_CONTRACT: Giữ đúng 10 cột dữ liệu để tương thích 100% với storyboard_html.py và craft_signals.py:
  Col 1: **`S01`** (Shot ID)
  Col 2: B01 · "<cụm từ neo lời dẫn>" (Beat & Anchor Cue — bắt buộc có mã Bnn)
  Col 3: 0:00 - 0:04 (~4s) (Target Duration & Window — bắt buộc mở đầu bằng m:ss - m:ss)
  Col 4: Framing & Composition (ECU/CU/MCU/MS/WS + vị trí điểm nhìn trong Safe Zone)
  Col 5: Visual Content & On-Screen Text Layer (Mô tả hình ảnh + lớp chữ trên hình tách biệt phụ đề: FX-19/FX-20/Callout/TEXT: NONE)
  Col 6: Visual Purpose ([HOOK-CONTRAST] / [PROOF] / [ORIENTATION] / [SCALE] / [METAPHOR] / [BREATH] + lý do 1 dòng, >= 3 từ)
  Col 7: Camera & Graphic Motion (Push-in / Pan / Tilt / Static hold có chủ đích + mã FX-nn)
  Col 8: Asset Source & Integrity Tag ([Asset có sẵn: <file>] hoặc [Asset Spec mới: <spec> | FALLBACK: <shot>] + [T1-ARCHIVE]..[T6-CONTEMPORARY])
  Col 9: Lighting, Palette & Audio Cue (Màu sắc/ánh sáng + cue SFX-nn / BGM-nn đồng bộ)
  Col 10: Transition & Safe-Zone Check (Cut/Dissolve + kiểm tra vùng an toàn UI & phụ đề)
-->

| Shot # | Khớp Beat & Cụm từ neo (`Beat & Anchor Cue`) | Thời lượng (`Window & ~s`) | Cỡ cảnh & Bố cục (`Framing`) | Nội dung Hình ảnh & Lớp Chữ trên hình (`Visual & On-Screen Text`) | Mục đích Thị giác (`Visual Purpose`) | Chuyển động Máy & Đồ họa (`Camera & FX Motion`) | Tư liệu Nguồn & Phân loại (`T1`–`T6`) | Ánh sáng, Bảng màu & Cue Âm thanh | Chuyển cảnh & Kiểm tra Safe Zone |
| :---: | :--- | :---: | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`S01`** | B01 · *"[3–5 chữ đầu của câu mở]"* | 0:00 - 0:04 (~4s) | Extreme Close-Up (ECU) · Tâm nhìn giữa khung an toàn | [Mô tả chi tiết vật lý/nghịch lý mở màn] · `TEXT: NONE` (không đè nhãn hành chính ở 0–3s) | `[HOOK-CONTRAST]` Gây đứt gãy thị giác ngay giây đầu tiên khi tắt tiếng | Slow Push-in `1.00 -> 1.08` (`FX-01`) | `[Asset có sẵn: VA-01_hero.jpg]` `[T1-ARCHIVE]` | Tương phản cao, nền tối làm nổi chi tiết · `SFX-01` mở màn | Hard Cut · Safe Zone `9:16` / `16:9` sạch |
| **`S02`** | B01 · *"[cụm từ neo thứ hai]"* | 0:04 - 0:09 (~5s) | Medium Close-Up (MCU) · 1/3 trên | [Mô tả hiện vật/tài liệu định danh] · `TEXT: [FX-19 Nguồn lưu trữ + FX-20 Địa điểm/Năm]` | `[PROOF]` Xác lập danh tính và xuất xứ vật chứng sau cú ngắt 0–3s | Slow Pan ngang mở rộng (`FX-02`) | `[Asset có sẵn: VA-02_context.jpg]` `[T1-ARCHIVE]` | Ánh sáng trung tính chuẩn bảng màu kênh · `BGM-01` vào nền | Cut theo nhịp lời · Chữ không chạm vùng phụ đề |
| **`S03`** | B02 · *"[cụm từ neo bản đồ]"* | 0:09 - 0:16 (~7s) | Wide Shot (WS) · Bản đồ toàn khung | [Bản đồ giải thích không gian] · `TEXT: [Tiêu đề bản đồ + Nhãn vùng + Chú thích nguồn tự hiểu khi tắt tiếng]` | `[ORIENTATION]` Định vị không gian tối đa 3 vùng có mốc neo quen thuộc | Camera Zoom-in + đường lộ trình chạy động (`FX-08`) | `[Asset Spec mới: Bản đồ FX-08 3 vùng | FALLBACK: VA-03_archive_map.jpg]` `[T4-EXPLANATORY]` | Bảng màu bản đồ nền tối của ngách · `SFX-02` điểm nhấn | Dissolve 0.4s · Không che nhãn bản đồ |

---

## 2b. Phương án cho Shot Mở đầu và Shot Cao trào (`RULE-06-ALTERNATIVES`)

<!-- REQUIRED: ALTERNATIVES_TABLE. Mỗi shot mở đầu và shot cao trào có ít nhất 2 phương án xử lý hình khác biệt thực sự; đánh dấu "Khuyến nghị" ở đúng 1 phương án mỗi shot. -->

| Shot | Phương án | Mô tả Ý tưởng Thị giác & Chuyển động | Đánh đổi (Trade-off) | Khuyến nghị |
| :--- | :--- | :--- | :--- | :--- |
| `S01` | A | [Ý tưởng hình ảnh mở đầu A] | [Ưu / nhược] | Khuyến nghị |
| `S01` | B | [Ý tưởng hình ảnh mở đầu B khác biệt thực sự] | [Ưu / nhược] | |

---

## 3. Bảng Phụ thuộc Tư liệu / Hiệu ứng & Kiểm tra Moving Preview

### 3.1. Bảng Kiểm kê Phụ thuộc (`Dependency & Open Items Table`)
| Hạng mục (`Picture` / `FX` / `Map` / `Sound`) | Mã Shot sử dụng | Trạng thái (`Có sẵn` / `Required (mới)`) | Đường dẫn file có sẵn hoặc Đặc tả mới + `FALLBACK` |
| :--- | :---: | :---: | :--- |
| [Tư liệu / Hiệu ứng 1] | `S01` | `Có sẵn` | `images/VA-01_hero.jpg` |
| [Đồ họa / Bản đồ mới] | `S03` | `Required (mới)` | `[Spec mới + FALLBACK đã gắn khung preview]` |

### 3.2. Kiểm tra Đoạn Xem thử Chuyển động 60–90s (`Procedure 6 — Bắt buộc cho mọi video Long 16:9`)
- **Áp dụng:** [`Bắt buộc (Long 16:9)` / `N/A — Bản Short 9:16`]
- **Đoạn trích kiểm tra (60–90s gồm cả điểm cắt vào/ra):** [Ví dụ: `SEQ-02` / `Beat B05–B09` (`01:45 - 03:10`)]
- **Đường dẫn file preview chuyển động có lời & 1 lớp phụ đề:** [`produce/preview_motion_60s.mp4` hoặc ghi chú trạng thái]
- **Kết luận kiểm nhịp & chống Slideshow:** [`PASS — Không có chuỗi thẻ chữ FX-07 nối tiếp, chuyển động mượt, tự hiểu rõ ý` / `REVISE`]

---

## 4. Kiểm tra Trước Cổng QG-6 (Evaluation Matrix — 1:1 Rule Binding)

<!-- REQUIRED: STORYBOARD_EVALUATION_CHECKLIST -->
- [ ] `[QG6-CRIT-1]` (`[RULE-06-PRODUCTION-GROUNDING]`, `[RULE-06-VALUE-ADD-VISUALS]`): All 10 fields populated for 100% of shots using `Beat & Anchor Cue`, explicit `Visual Purpose` tags (`[HOOK-CONTRAST]`, `[PROOF]`, `[ORIENTATION]`, `[SCALE]`, `[METAPHOR]`, `[BREATH]`), and `[Asset Spec mới: ... | FALLBACK: ...]` wherever a new asset/effect is needed.
- [ ] `[QG6-CRIT-2]` (`[RULE-06-VISUAL-INTEGRITY]`): 100% of shots tagged `T1`–`T6` with target-language disclosure labels (`0` `T7` synthetic fakes) and verified against cleared Layer 2 rights & Platform Readiness.
- [ ] `[QG6-CRIT-3]` (`Format Profile Visual Pacing & Safe Zones`): Hold durations and visual state changes obey the locked **Format Profile** (`<= 3.5 s` static on Short; `<= 4.0 s` unjustified hold on Long; explicit `9:16` / `16:9` Safe Zone clearance).
- [ ] `[QG6-CRIT-4]` (`Procedure 2` & `[RULE-06-MAP-SELF-EXPLANATORY]`): Text-by-role hierarchy separated from subtitles (zero redundant `FX-07` boxes repeating narration; source disclosures preserved) AND 100% of map shots (`FX-08`) are mute-readable with active animation.
- [ ] `[QG6-CRIT-5]` (`[RULE-06-AUDIO-STANDARD]`): 4-layer audio plan targets `−14 LUFS (±1.0)` / `True Peak <= −1.0 dBFS`, includes Format-appropriate sonic hook (`0–2 s` Short) or BGM cue resets (`~2–3 min` Long + isolated outro), and obeys the Format Silence Cap (`check_stock.py` exit 0).
- [ ] `[QG6-CRIT-6]` (`[RULE-06-ALTERNATIVES]`, `[RULE-06-NOVELTY]`): `>= 2` genuinely different visual treatments compared for opening (`S01`, obeying niche motion rules) and climax shots with recommendation marked, plus named visual/audio novelty vs. the last 2 videos.
- [ ] `[QG6-CRIT-7]` (`[RULE-06-PREVIEW-BEFORE-GATE]`): Rendered `preview/Sxx_preview.jpg` frames exist for 100% of shots and `06_VISUAL_STORYBOARD_review.html` builds with `0` missing files; frames checked for focal point, phone-size legibility, UI overlap, and shot-row match.
- [ ] `[QG6-CRIT-8]` (`Procedure 3 CTA Handoff`): Director's CTA / end-screen plan (or deliberate omission) carried cleanly into visual and audio layers with zero unauthorized script edits.
- [ ] `[QG6-CRIT-9]` (`Procedure 6 Long-Form Motion Audit`): For all Long `16:9` videos (Short marked `N/A — Short`), the `60–90 s` continuous moving-preview check is completed with preview path, timecodes, and verdict recorded, confirming zero consecutive text-board sequences or static slideshows.
- [ ] `[QG6-CRIT-10]` (`Procedure 7 Niche Handoff` & `[RULE-06-GATE-SEQUENCE]`): Niche-specific visual/local-file handoff rules from Layer 0 verified (where applicable; else `N/A`), and strict sequence `QG-6 → QG-7 → 🔴 HG-2` preserved.
