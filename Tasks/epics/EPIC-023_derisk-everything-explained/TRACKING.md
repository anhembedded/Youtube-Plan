# EPIC-023 — Tracking

- **Epic:** [README](README.md)
- **Status:** 🟡 In progress — đã xong `EPIC-023A` (`QG-1`, `QG-2`); đang mở `EPIC-023B` (`QG-3` / `HG-1`)
- **Target completion:** None — không có deadline ([Clarify §5.1](../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md), C4)
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)

```mermaid
gantt
    title EPIC-023 - De-risk AMN-14 Pilot 01 TOPIC-09
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m

    section De-risk
    D-158 Duyet Gate 2 va chon TOPIC-09     :done,    d1, 2026-11-26, 1d
    EPIC-023A Tang 1-2 Bien tap & Nguon     :done,    a, after d1, 1d
    EPIC-023B Tang 3-6 Dao dien & Storyboard:active,  b, after a, 2d
    EPIC-023C Tang 7-8 Dung & Do gio A33    :         c, after b, 2d
    Owner nghiem thu HG-3 & do A33          :milestone, m1, after c, 0d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-023A](completed/EPIC-023A_pilot01-editorial-and-evidence.md) | Quy trình 1 (`QG-1`, `QG-2`): `01_EDITORIAL_DIRECTION.md` & `02_SOURCE_DOSSIER.md` | `main` | 🔴 | ✅ Done | 2026-11-26 |
| [EPIC-023B](incomplete/EPIC-023B_pilot01-blueprint-and-mechanism.md) | Quy trình 2 (`QG-3`..`QG-6`): Mechanism Modeling, kịch bản, storyboard | `main` | 🔴 | 🟡 In progress (`Ready`) | — |
| [EPIC-023C](incomplete/EPIC-023C_pilot01-production-and-timebox.md) | Quy trình 3 (`QG-7`..`QG-8`): Phản biện, dựng `vidkit` + `PRO-007`, đo `A33` | `main` | 🟡 | 🔵 Planned (`Draft`) | — |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-11-26 | Scaffold & `QG-1` | Mở `EPIC-023` ([D-158](../../../Docs/Decisions/D-158_amn14-gate2-pass-and-topic09-pilot.md)), khởi tạo `chay-ro-dai-xe-moi-2026` và lập `01_EDITORIAL_DIRECTION.md`. |
| 2026-11-26 | Đóng `EPIC-023A` (`QG-2`) | Thu thập & lưu cục bộ `12` nguồn (`SRC-486..497`), hoàn tất `02_SOURCE_DOSSIER.md` (`QG-2 PASS`), mở `EPIC-023B`. |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| Nguồn sơ cấp chính hãng (sổ tay Honda/Yamaha/VinFast + FAA/MAHLE) lưu cục bộ cho `QG-2` | `EPIC-023A` | Đã lưu `SRC-486..497` (`< 50 MiB`) & khóa `02_SOURCE_DOSSIER.md` | 🟢 Closed |
| Duyệt `HG-1` (Tầng 3), thu giọng/quay Hybrid & tạo kênh `@ConMeoBietBoi` | `EPIC-023B`, `EPIC-023C` | Owner duyệt theo từng Human Gate (`C7`) | 🔵 Upcoming |
