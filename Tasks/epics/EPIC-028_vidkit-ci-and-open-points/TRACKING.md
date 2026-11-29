# EPIC-028 — Tracking

- **Epic:** [README](README.md)
- **Status:** ✅ Done (2026-11-29)
- **Target completion:** None — no deadline (Clarify C4).
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)

```mermaid
gantt
    title EPIC-028 - CI xanh va diem con mo cua EPIC-024, EPIC-025
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m
    todayMarker stroke-width:2px,stroke:#d33,opacity:0.6

    section Phases
    Lap epic va chia task                 :done,    s1, 2026-11-29, 1d

    section Work
    EPIC-028A CI xanh                     :done,    a, 2026-11-29, 1d
    EPIC-028B Anh xam giu ho so mau       :done,    b, 2026-11-29, 1d
    EPIC-028C Test hop dong               :done,    c, 2026-11-29, 1d
    EPIC-028D Ra doc lap A den C          :done,    d, after a b c, 1d
    EPIC-028E USAGE va trang thai PRB     :done,    e, 2026-11-29, 1d
    EPIC-028F Do RAM theo pha             :done,    f, 2026-11-29, 1d
    Dong epic                             :milestone, m1, after d e f, 0d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-028A](completed/EPIC-028A_ci-green-links-and-optional-numpy.md) | CI xanh | `main` / không PR | 🟡 | ✅ Done | 2026-11-29 |
| [EPIC-028B](completed/EPIC-028B_grey-cutout-keeps-colour-profile.md) | Ảnh xám giữ hồ sơ màu | `main` / không PR | 🟢 | ✅ Done | 2026-11-29 |
| [EPIC-028C](completed/EPIC-028C_contract-tests-motion-cache-and-matting.md) | Test hợp đồng | `main` / không PR | 🟢 | ✅ Done | 2026-11-29 |
| [EPIC-028D](completed/EPIC-028D_review-a-to-c.md) | Rà độc lập A đến C | `main` / không PR | 🟡 | ✅ Done | 2026-11-29 |
| [EPIC-028E](completed/EPIC-028E_usage-truth-and-prb-status.md) | USAGE và trạng thái PRB | `main` / không PR | 🟢 | ✅ Done | 2026-11-29 |
| [EPIC-028F](completed/EPIC-028F_measure-ram-by-phase.md) | Đo RAM theo pha | `main` / không PR | 🟢 | ✅ Done | 2026-11-29 |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-11-29 | Scaffold | Epic lập từ bản rà vidkit, 6 task. |
| 2026-11-29 | EPIC-028A..F | Hoàn tất cả 6 task con (A–C, E, F thực thi; D rà độc lập `D-070` PASS), đóng epic. |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| A, B, C xong | D | Đã xong, D đã rà PASS | ✅ Closed |
