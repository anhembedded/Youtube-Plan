# 06 — Bảng Phân cảnh Thị giác (Visual Storyboard)

<!-- SCHEMA: VISUAL_STORYBOARD_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG_ROLE, NICHE_NAME, DATE, STATUS -->
- **Video:** Tập 3 · *Who Controlled the Village?* (`who-controlled-the-village`)
- **Định dạng:** Bản dài `16:9` (`1920×1080`) <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Phân cảnh Khóa theo Định dạng (`ACTIVE_STORYBOARD_PROFILE`):** `Profile B: Long 16:9` (nhịp `4–10 s/shot` · `~70–130` shot gom theo `SEQ-01..05` · `lint.still_seconds: 7.5 s` · cấm `> 2` thẻ `FX-07` nối tiếp hoặc `FX-07` lặp thoại · bắt buộc kiểm tra `60–90 s` Moving Preview ở `QG-6`)
- **Track & Ngôn ngữ gốc (Baseline Track):** `Track EN (Channel/)` · Tiếng Anh (chuyển thể sang `Track VI (Channel-vi/)` dựng storyboard 2D Comic riêng tại `long/vi/06_VISUAL_STORYBOARD.md` theo D-153)
- **Ngách:** AMN-13 · Where They Stood: Vietnam War
- **Ngày lập:** 2026-11-25 <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-6` (sau khi đạt chuyển sang Hội đồng 5 vai `QG-7` trước khi trình 🔴 **HUMAN GATE 2**)
- **Trạng thái:** 🟡 Draft <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-6)" -->

---

## 1. Nguyên tắc Thị giác & Thực thi (`AMN-13` · *Battlefield Bronze* & `V3`)

1. **Tầm nhìn sắc bén, thông số thực thi được (`[RULE-06-PRODUCTION-GROUNDING]`):** Ánh xạ mọi hiệu ứng vào `FX-nn` của [`Channel/FX-Catalogue.md`](../../../Channel/FX-Catalogue.md) (`FX-29` `EditorialTitle`, `FX-07` `card_style: "editorial"`, `FX-08` `CH-12` nền tối `#0F1216`, `FX-17` `fit: "contain"`, `FX-19`, `FX-20`). Nếu shot cần tư liệu/hiệu ứng mới, bắt buộc ghi: `[Asset Spec mới: <mô tả> | FALLBACK: <shot thay thế có sẵn>]`.
2. **Mục đích thị giác rõ ràng (`Visual Purpose`):** Mỗi shot ở Cột 6 bắt buộc gắn 1 nhãn (`[HOOK-CONTRAST]`, `[PROOF]`, `[ORIENTATION]`, `[SCALE]`, `[METAPHOR]`, `[BREATH]`) kèm 1 dòng lý do (không ép ẩn dụ giả cho shot bằng chứng).
3. **Chữ trên hình & Bản đồ tự hiểu khi tắt tiếng (`[RULE-06-MAP-SELF-EXPLANATORY]`):**
   - **Cấm dùng hộp chữ `FX-07` lặp lại hoặc tóm tắt nguyên ý lời thoại**, và cấm dùng nền tối trơn `#0F1216` trơ trọi (sơ đồ đặt trên tư liệu hạ sáng hoặc overlay trong suốt).
   - Mọi bản đồ (`FX-08`, `CH-12`) bắt buộc vẽ biên giới đất liền nét đứt ([D-108](../../../../../Decisions/D-108_amn13-maps-borders-and-zoom-in.md)), thể hiện Hoàng Sa/Trường Sa & tên biển khi nằm trong khung ([D-147](../../../../../Decisions/D-147_amn13-paracel-spratly-allowed-on-maps.md)), tự hiểu khi tắt tiếng và có animation (`descend_from`, `tracks`, `zones`).
4. **Phân loại Tư liệu (`T1`–`T6`, cấm `T7`) `[RED-04]`:** `[T1-ARCHIVE]`, `[T2-ILLUSTRATIVE]`, `[T3-RESTORED]` (`"Restored"`), `[T4-EXPLANATORY]`, `[T5-RECONSTRUCTION]`, `[T6-CONTEMPORARY]` (`"Contemporary footage"`). Cấm tuyệt đối `[T7-AI-SYNTH-PROHIBITED]`.
5. **Bàn giao `Selected Sources` & End Screen (Series §0.6–0.7):** Đặt thẻ `Selected Sources` (`~10 s`) trước End Screen `~10 s` (*WHERE THEY STOOD*, trỏ vào Playlist *The Strategic Hamlet Program* khi công khai, không ghi *"coming soon"*).
6. **Điểm mới so với Tập 1 & Tập 2 (`[RULE-06-NOVELTY]`):** [Nêu rõ ít nhất 1 lựa chọn thị giác hoặc âm thanh khác biệt]

---

## 2. Bảng Phân cảnh Chi tiết 10 Trường (`10-Field Shot Table`)

<!-- REQUIRED: SHOT_TABLE_10_FIELDS -->
<!-- PARSER_CONTRACT: Giữ đúng 10 cột dữ liệu để tương thích 100% với storyboard_html.py và craft_signals.py:
  Col 1: **`S01`** (Shot ID)
  Col 2: B01 · "<cụm từ neo lời dẫn>" (Beat & Anchor Cue — bắt buộc có mã Bnn)
  Col 3: 0:00 - 0:05 (~5s) (Target Duration & Window — bắt buộc mở đầu bằng m:ss - m:ss)
  Col 4: Framing & Composition (ECU/CU/MCU/MS/WS + vị trí điểm nhìn trong Safe Zone 16:9)
  Col 5: Visual Content & On-Screen Text Layer (Mô tả hình ảnh + lớp chữ tách phụ đề: FX-19/FX-20/Callout/TEXT: NONE)
  Col 6: Visual Purpose ([HOOK-CONTRAST] / [PROOF] / [ORIENTATION] / [SCALE] / [METAPHOR] / [BREATH] + lý do 1 dòng)
  Col 7: Camera & Graphic Motion (Push-in / Pan / Tilt / FX-nn)
  Col 8: Asset Source & Integrity Tag ([Asset có sẵn: <file>] hoặc [Asset Spec mới: <spec> | FALLBACK: <shot>] + [T1-ARCHIVE]..[T6-CONTEMPORARY])
  Col 9: Lighting, Palette & Audio Cue (Màu sắc/ánh sáng + cue SFX-nn / BGM-nn)
  Col 10: Transition & Safe-Zone Check (Cut/Dissolve + kiểm tra Safe Zone 16:9 & phụ đề đáy 0.89)
-->

| Shot # | Khớp Beat & Cụm từ neo (`Beat & Anchor Cue`) | Thời lượng (`Window & ~s`) | Cỡ cảnh & Bố cục (`Framing`) | Nội dung Hình ảnh & Lớp Chữ trên hình (`Visual & On-Screen Text`) | Mục đích Thị giác (`Visual Purpose`) | Chuyển động Máy & Đồ họa (`Camera & FX Motion`) | Tư liệu Nguồn & Phân loại (`T1`–`T6`) | Ánh sáng, Bảng màu & Cue Âm thanh | Chuyển cảnh & Kiểm tra Safe Zone |
| :---: | :--- | :---: | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`S01`** | B01 · *"[3–5 chữ đầu mở câu]"* | 0:00 - 0:05 (~5s) | CU · Giữa khung `16:9` | [Cảnh/tư liệu mở xác nhận Title/Thumbnail] · `TEXT: [FX-19 góc trên trái]` | `[HOOK-CONTRAST]` Xác nhận lời hứa gói mở và tạo tương phản ngay khi tắt tiếng | Slow Push-in `1.00 -> 1.07` (`FX-02`) | `[Asset có sẵn: ../assets/images/VA-01.jpg]` `[T1-ARCHIVE]` | Battlefield Bronze `#0F1216` · `BGM` & `SFX` mở | Cut · `FX-19` góc trên trái, thoáng đáy `0.89` |
| **`S02`** | B01 · *"[cụm từ neo thứ hai]"* | 0:05 - 0:13 (~8s) | WS · Khung tựa `FX-29` | [Cảnh chuyển mở tập + cụm tựa `FX-29`: *WHERE THEY STOOD · EPISODE III*] · `TEXT: [FX-19 tại y: 0.025]` | `[PROOF]` Neo đề tài và định danh tập kết series | Lia chậm (`FX-17` `fit: "contain"`) | `[Asset có sẵn: ../assets/clips/VA-02.mp4]` `[T2-ILLUSTRATIVE]` | Phủ tối nhẹ giữ chữ trắng ngà `#F2EFE6` · `SFX-12` | Cut · `FX-19` nâng trên dải letterbox |

---

## 2b. Phương án cho Shot Mở đầu và Shot Cao trào (`RULE-06-ALTERNATIVES`)

<!-- REQUIRED: ALTERNATIVES_TABLE. Mỗi shot mở đầu và shot cao trào có ít nhất 2 phương án xử lý hình khác biệt thực sự; đánh dấu "Khuyến nghị" ở đúng 1 phương án mỗi shot. -->

| Shot | Phương án | Mô tả Ý tưởng Thị giác & Chuyển động | Đánh đổi (Trade-off) | Khuyến nghị |
| :--- | :--- | :--- | :--- | :---: |
| `S01` | A | [Ý tưởng hình ảnh mở đầu A] | [Ưu / nhược] | Khuyến nghị |
| `S01` | B | [Ý tưởng hình ảnh mở đầu B khác biệt thực sự] | [Ưu / nhược] | |

---

## 3. Bảng Phụ thuộc Tư liệu / Hiệu ứng & Kiểm tra Moving Preview

### 3.1. Bảng Kiểm kê Phụ thuộc (`Dependency & Open Items Table`)
| Hạng mục (`Picture` / `FX` / `Map` / `Sound`) | Mã Shot sử dụng | Trạng thái (`Có sẵn` / `Required (mới)`) | Đường dẫn file có sẵn hoặc Đặc tả mới + `FALLBACK` |
| :--- | :---: | :---: | :--- |
| [Chờ điền khi lập Tầng 6] | `S01` | `Có sẵn` | — |

### 3.2. Kiểm tra Đoạn Xem thử Chuyển động `60–90 s` (`Procedure 6 — Bắt buộc cho Long 16:9`)
- **Áp dụng:** **Bắt buộc (`Profile B: Long 16:9`)**
- **Đoạn trích kiểm tra (`60–90 s` gồm cả điểm cắt vào/ra):** [Chờ điền ở Tầng 6 — ví dụ `SEQ-03..SEQ-04`]
- **Đường dẫn file preview chuyển động có lời & 1 lớp phụ đề:** [Chờ xuất ở Tầng 6]
- **Kết luận kiểm nhịp & chống Slideshow:** [Chờ kiểm ở Tầng 6]

---

## 4. Kiểm tra Trước Cổng QG-6 (Evaluation Matrix — 1:1 Rule Binding)

<!-- REQUIRED: STORYBOARD_EVALUATION_CHECKLIST -->
- [ ] `[QG6-CRIT-1]` (`[RULE-06-PRODUCTION-GROUNDING]`, `[RULE-06-VALUE-ADD-VISUALS]`): All 10 fields populated for 100% of shots using `Beat & Anchor Cue`, explicit `Visual Purpose` tags, and `[Asset Spec mới: ... | FALLBACK: ...]` wherever a new asset/effect is needed.
- [ ] `[QG6-CRIT-2]` (`[RULE-06-VISUAL-INTEGRITY]`): 100% of shots tagged `T1`–`T6` (`0` `T7`), keeping `FX-17` `fit: "contain"` and cleared Layer 2 rights/Platform Readiness.
- [ ] `[QG6-CRIT-3]` (`Profile B Visual Pacing & Safe Zones`): Shot durations `4–10 s` (`lint.still_seconds <= 7.5 s`), `0` runs of `> 2` consecutive `FX-07` cards, `0` bare `#0F1216` slides, and `16:9` Safe Zone clearance verified.
- [ ] `[QG6-CRIT-4]` (`Procedure 2` & `[RULE-06-MAP-SELF-EXPLANATORY]`): Subtitles separated from on-screen text (no `FX-07` repeating narration) AND 100% of `FX-08` maps (`CH-12`) are mute-readable with active animation.
- [ ] `[QG6-CRIT-5]` (`[RULE-06-AUDIO-STANDARD]`): 4-layer audio plan targets `−14.0 LUFS (±1.0)` / `True Peak <= −1.0 dBFS`, resets BGM cues every `~2–3 min` + isolates outro `BGM-11`, and obeys `1.0–2.5 s` silences (`check_stock.py` exit 0).
- [ ] `[QG6-CRIT-6]` (`[RULE-06-ALTERNATIVES]`, `[RULE-06-NOVELTY]`): `>= 2` genuinely different visual treatments compared for opening (`S01`) and climax shots with recommendation marked + novelty vs. Tập 1 & Tập 2 stated.
- [ ] `[QG6-CRIT-7]` (`[RULE-06-PREVIEW-BEFORE-GATE]`): `preview/Sxx_preview.jpg` frames exist for 100% of shots and `06_VISUAL_STORYBOARD_review.html` builds with `0` missing files.
- [ ] `[QG6-CRIT-8]` (`Procedure 3 CTA Handoff`): `Selected Sources` (`CH-9`) & End Screen to Playlist *The Strategic Hamlet Program* carried cleanly.
- [ ] `[QG6-CRIT-9]` (`Procedure 6 Long-Form Motion Audit`): `60–90 s` continuous moving-preview check completed with preview path, timecodes, and verdict recorded.
- [ ] `[QG6-CRIT-10]` (`Procedure 7 Niche Handoff` & `[RULE-06-GATE-SEQUENCE]`): `Episode-Research-Notes.md` aligned and strict sequence `QG-6 → QG-7 → 🔴 HG-2` preserved.
