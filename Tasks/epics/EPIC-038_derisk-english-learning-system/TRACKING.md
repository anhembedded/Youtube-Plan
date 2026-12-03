# EPIC-038 — Tracking

- **Epic:** [README](README.md)
- **Status:** 🟡 In progress — mở **Spike `S-2` (`15–20s` `Gemma × Cap`)** (`EPIC-038D` `Ready`, `EPIC-038E` `Draft`) theo [D-206](../../../Docs/Decisions/D-206_amn15-cvls-and-15s-remotion-spike.md); **giữ khóa sản xuất Pilot dài (`EPIC-038B` giữ `Draft`)** cho tới khi có kết quả `S-2`
- **Target completion:** None — không có deadline ([Clarify §5.1](../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md), C4)
- **Renders:** Bảng lịch trình Markdown bên dưới *(trình kiểm định Mermaid CLI `mmdc` không chạy được trên máy Windows hiện tại do chưa cài đặt `Node.js`/`npm`; hiển thị bằng bảng theo quy tắc kiểm định sơ đồ)*.

---

## 1. Schedule

| Hạng mục / Cổng | Phụ thuộc | Bắt đầu / Mốc | Trạng thái |
| :--- | :--- | :---: | :--- |
| `D-204` Duyệt Gate 2 `OPT-A` | `EPIC-037` | `2026-12-02` | ✅ Done |
| `EPIC-038A` Spike `S-1` giọng EN (`Jessica + Mark`) & QA | `D-204` | `2026-12-02` | 🟡 Active (đã đạt `2` giọng EN; chờ `4` giọng còn lại sau `S-2`) |
| `D-206` Duyệt lưu `CVLS` & mở Spike `S-2` (`15–20s`) | `D-204` | `2026-12-03` | ✅ Done |
| `EPIC-038D` Asset `RGBA`, ghép tĩnh `4` khung & thoại `S-2` | `D-206` | `2026-12-03` | ✅ Done (`2026-12-03`) |
| Cổng duyệt ghép tĩnh `4` khung & kiến trúc module `comic` | `EPIC-038D` | Sau `EPIC-038D` | ⏳ Milestone (Owner) |
| `EPIC-038E` Dựng video `15–20s` `S-2` & đo `KPI-7` | `EPIC-038D` + Cổng | Sau cổng | 🔵 Draft |
| Cổng nghiệm thu `S-2` (mở module `comic` / mở Pilot 01) | `EPIC-038E` | Sau `EPIC-038E` | ⏳ Milestone (Owner) |
| `EPIC-038B` Dựng trọn tập Pilot 01 & đo `KPI-7` | `EPIC-038E` + Cổng | Sau cổng `S-2` | 🔵 Draft |
| `EPIC-038C` Nghiệm thu Pilot 01 & rà tải `C3` | `EPIC-038B` | Sau `EPIC-038B` | 🔵 Draft |

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-038A](incomplete/EPIC-038A_voice-and-qa-spike.md) | Spike `S-1`: giọng EN (`A41`), *linguistic QA*, ma trận `20` cụm | `main` | 🔴 | 🟡 In progress (đã đạt `Jessica + Mark`; còn `4` giọng sau `S-2`) | — |
| [EPIC-038D](completed/EPIC-038D_cvls-spike-assets-and-voice.md) | Chuẩn bị `8` asset `RGBA`, ghép tĩnh `4` khung & thoại ElevenLabs cho Spike `S-2` (`15–20s` `Gemma × Cap`) | `main` | 🔴 | ✅ Done (`2026-12-03`) | — |
| [EPIC-038E](incomplete/EPIC-038E_program-cvls-spike-and-evaluate.md) | Dựng video Spike `S-2` (`15–20s` bằng `vidkit.comic` Đợt 1), kiểm duyệt & đo giờ `KPI-7` (`S2-Q1..Q4`) | `main` | 🔴 | 🔵 Planned (`Draft` — chờ `038D` & `EPIC-040F`) | — |
| [EPIC-038B](incomplete/EPIC-038B_pilot01-production-and-timebox.md) | Dựng Pilot 01 & đo giờ `KPI-7` (`A43`), kiểm `SRC-228` (`A40`) | `main` | 🔴 | 🔵 Planned (`Draft` — chờ nghiệm thu `S-2`) | — |
| [EPIC-038C](incomplete/EPIC-038C_pilot01-review-and-mvp-gate.md) | Nghiệm thu Pilot 01 & rà tải `C3` cho `MVP 20` cụm | `main` | 🟡 | 🔵 Planned (`Draft`) | — |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-12-03 | `EPIC-038D` | Hoàn tất `8` asset PNG (`RGBA`) + bảng ghép tĩnh `composite_4beats_preview.png` (`1920×1080`) cho `Spike S-2` (`~0.4 giờ` AI); chuyển `EPIC-038D` sang `completed/` chờ owner xem duyệt & bấm xuất `2` file thoại `D-006`. |
| 2026-12-03 | `D-207` & `EPIC-040` | Owner chốt `PA-1` (*"ok, tao epic đi ní"*, [D-207](../../../Docs/Decisions/D-207_vidkit-comic-module-and-character-bundles.md), [SRC-550](../../../Docs/README.md#7-source-register)): mở [EPIC-040](../EPIC-040_vidkit-comic-module-and-character-bundles/README.md) xây dựng `vidkit.comic` thuần Python + `Character Bundles` Đợt 1 (`A..F`) phục vụ trực tiếp `EPIC-038E`. |
| 2026-12-03 | `D-206` & `S-2` | Owner chọn *"Lam B nhé"* ([D-206](../../../Docs/Decisions/D-206_amn15-cvls-and-15s-remotion-spike.md), [SRC-549](../../../Docs/README.md#7-source-register)): lưu `Comic-Visual-Language-System_CVLS.md` (`v0.1`), đặc tả `S2_cvls-coffee-spill-spike.md` (`15–20s` `Gemma × Cap`), tạo `EPIC-038D` (`Ready`) và `EPIC-038E` (`Draft`, đang tham vấn owner kiến trúc module `comic` chuyên biệt); giữ khóa `EPIC-038B`. |
| 2026-12-03 | `Creative Vision & BP-20..28` | Lưu `Character Consistency Bible v1.1` + `AMN15_Character_Canon_v1.json` (`BP-20`), `8` bảng tham chiếu nhân vật `BP-21..BP-28` và `Creative-Vision-and-Animation-Direction.md` kèm đối chiếu `6` lớp trên `main`. |
| 2026-12-03 | `BP-07..BP-19` | Lưu `13` bảng tham chiếu cảnh truyện, split-screen, POV tương tác và hệ thống đồ họa kênh `AMN-15` vào `Channel/visual-references/`. |
| 2026-12-02 | `Bible v0.2 & BP-01..06` | Cập nhật *Zodiac Fashion Universe — Character Bible v0.2 (Proposed Canon)* (thay `CHR-06 = Libby`, `Sage = CHR-07`) và lưu `6` bảng dossier tạo hình (`~650–725 KB/tệp`) tại `Channel/visual-references/`. |
| 2026-12-02 | `Character Bible` | Lưu `ZODIAC UNIVERSE — Character Bible v0.1` tại `Research/Zodiac-Universe_Character-Bible.md`. |
| 2026-12-02 | `ZUP-01` | Lưu ý tưởng vũ trụ `12` nhân vật cung hoàng đạo & mỹ thuật *Zodiac Urban Pop* vào `Research/Character-Universe_Zodiac-Urban-Pop_ZUP01.md`. |
| 2026-12-02 | `M-01 v0.2` & `SL-04 v0.3` | Chuyển hồ sơ `AMN-15` sang **`Meaning Through Experience` & `No Vietnamese Narration`** và cập nhật mẫu `Sample_Show-Dont-Explain_I-Didnt-Mean-To.md` (`v0.2`). |
| 2026-12-02 | `EPIC-038A` | Owner xác nhận test nghe ElevenLabs đạt cặp giọng EN `Jessica - Playful, Bright, Warm` + `Mark - Natural Conversations` và format Dialogue; xong bản thảo `S-1` và `Learning-Coverage-Matrix-MVP20.md`. |
| 2026-12-02 | Scaffold | Khởi tạo `EPIC-038` theo [D-204](../../../Docs/Decisions/D-204_amn15-gate2-pass-sl04-narrow-derisk.md). |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| Hoàn tất asset & thoại ở `EPIC-038D` và hoàn tất Đợt 1 `vidkit.comic` ở `EPIC-040F` | `EPIC-038E` | Thực thi `EPIC-038D` & `EPIC-040A..F` ([D-207](../../../Docs/Decisions/D-207_vidkit-comic-module-and-character-bundles.md)) | 🟡 Open |
| Nghiệm thu kết quả và số giờ thực tế `KPI-7` của Spike `S-2` | `EPIC-038B` | The owner sau khi xong `EPIC-038E` | 🟡 Open |
