# EPIC-037 — Tracking

- **Epic:** [README](README.md)
- **Status:** 🟡 In progress — **giữ khóa sản xuất (`EPIC-037B` giữ `Draft`)** sau khi cập nhật **`Meaning Through Experience` & `No Vietnamese Narration`** (`SL-04 v0.3`) trên `wip/amn15`
- **Target completion:** None — không có deadline ([Clarify §5.1](../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md), C4)
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)

```mermaid
gantt
    title EPIC-037 - De-risk AMN-15 (S-1 Voice & Pilot 01)
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m

    section De-risk Step 1
    D-201 Duyet Gate 2 OPT-A              :done,    g2, 2026-12-02, 1d
    EPIC-037A Spike S-1 giong AI & QA     :active,  a, after g2, 2d
    Owner nghe duyet S-1 & de tai Pilot   :milestone, m1, after a, 0d
    EPIC-037B Dung Pilot 01 & do KPI-7    :         b, after m1, 3d
    EPIC-037C Nghiem thu & ra tai C3      :         c, after b, 2d
    Owner quyet mo MVP 20 cum             :milestone, m2, after c, 0d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-037A](incomplete/EPIC-037A_voice-and-qa-spike.md) | Spike `S-1`: giọng AI song ngữ (`A41`), *linguistic QA*, ma trận `20` cụm & chọn đề tài Pilot 01 | `wip/amn15` | 🔴 | 🟡 In progress (chờ audio `S-1` & chốt `L1`) | — |
| [EPIC-037B](incomplete/EPIC-037B_pilot01-production-and-timebox.md) | Dựng Pilot 01 & đo giờ `KPI-7` (`A43`), kiểm `SRC-228` (`A40`) | `wip/amn15` | 🔴 | 🔵 Planned (`Draft`) | — |
| [EPIC-037C](incomplete/EPIC-037C_pilot01-review-and-mvp-gate.md) | Nghiệm thu Pilot 01 & rà tải `C3` cho `MVP 20` cụm | `wip/amn15` | 🟡 | 🔵 Planned (`Draft`) | — |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-12-03 | `BP-07..BP-19` | Lưu `13` bảng tham chiếu cảnh truyện, split-screen, POV tương tác và hệ thống đồ họa kênh `AMN-15` (`~532–637 KB/tệp`) vào `Channel/visual-references/`; giữ khóa sản xuất và push nhánh `wip/amn15`. |
| 2026-12-02 | `Bible v0.2 & BP-01..06` | Cập nhật *Zodiac Fashion Universe — Character Bible v0.2 (Proposed Canon)* (thay `CHR-06 = Libby`, `Sage = CHR-07`) và lưu `6` bảng dossier tạo hình (`~650–725 KB/tệp`) tại `Channel/visual-references/`; giữ khóa sản xuất. |
| 2026-12-02 | `Character Bible` | Lưu `ZODIAC UNIVERSE — Character Bible v0.1` (`6` nhân vật chính `Gemma, Cap, Rio, Leo, Archer, Sage`, *The Corner Café*, `15` cặp chemistry, Visual Canon không skeletal animation) tại `Research/Zodiac-Universe_Character-Bible.md`; chưa mở sản xuất. |
| 2026-12-02 | `ZUP-01` | Lưu ý tưởng vũ trụ `12` nhân vật cung hoàng đạo & mỹ thuật *Zodiac Urban Pop* (`Season 1`: `Gemma, Cap, Rio, Leo`; `pose swapping / freeze-frame / impact frame`) vào `Research/Character-Universe_Zodiac-Urban-Pop_ZUP01.md` (chưa chốt sản xuất). |
| 2026-12-02 | `M-01 v0.2` | Revise mẫu `M-01` thành mini-story *Jessica's Unlucky Day* (4 Act *running gag* + 1 cảnh *Transfer* ngoài), thêm `Intention → Consequence → Reaction`, tách `Watch & Discover` / `Listen & Answer` / `Story Episode` (`SL-04 v0.4`), cập nhật `QA-1..QA-10` và sửa *Linguistic QA*; chờ hồ sơ `4` nhân vật từ owner, chưa mở sản xuất. |
| 2026-12-02 | `M-01` | Soạn xong mẫu `1` cảnh *Show, Don't Explain* (`Sample_Show-Dont-Explain_I-Didnt-Mean-To.md`, `~75–85s`, `11` lượt thoại ElevenLabs `Jessica` + `Mark`, `0` lời dẫn Việt, `0` nhân vật trẻ em); giữ khóa sản xuất chờ owner test nghe & chốt bước tiếp. |
| 2026-12-02 | `SL-04 v0.3` | Chuyển toàn bộ hồ sơ `AMN-15` trên `wip/amn15` sang **`Meaning Through Experience` & `No Vietnamese Narration`** (`5` chức năng giáo dục, tiêu chí hiểu không cần dịch); giữ khóa sản xuất (`EPIC-037B` chưa chạy) chờ owner chốt bước rà `DA-7` quốc tế hay thử mẫu `Show, Don't Explain`. |
| 2026-12-02 | `EPIC-037A` | Owner xác nhận test nghe ElevenLabs *"rất đạt, mọi thứ rất tuyệt vời"*, chốt cặp giọng EN `Jessica - Playful, Bright, Warm` + `Mark - Natural Conversations` và format Dialogue (tên giọng để ngoài, trong ô copy chỉ giữ `[tag cảm xúc]`); còn chờ chốt giọng dẫn VI & đề tài `L1`. |
| 2026-12-02 | `EPIC-037A` | Hoàn tất bản thảo `S-1` (giọng AI + *linguistic QA*), `Learning-Coverage-Matrix-MVP20.md` (`20` cụm, `86` lượt phủ) và đề xuất Pilot 01 `L1`; giữ `🟡 In progress` chờ owner test âm thanh ElevenLabs (`A41`) và duyệt đề tài. |
| 2026-12-02 | Scaffold | Khởi tạo `EPIC-037` theo [D-201](../../../Docs/Decisions/D-201_amn15-gate2-pass-sl04-narrow-derisk.md); `EPIC-037A` sẵn sàng trên `wip/amn15`. |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| Nghe duyệt mẫu âm thanh `S-1` & chốt tên đề tài Pilot 01 | `EPIC-037B` | The owner sau khi xong `EPIC-037A` | 🟡 Open |
