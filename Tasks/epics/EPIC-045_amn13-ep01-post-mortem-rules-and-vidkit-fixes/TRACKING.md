# EPIC-045 — Tracking

- **Epic:** [README.md](README.md)
- **Status:** 🔵 Planned (`3` Ready, `1` Blocked)
- **Target completion:** None — theo vòng rảnh của Owner (`Clarify` §5.1)
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)

```mermaid
gantt
    title EPIC-045 - EP-01 Post-Mortem Rules & Vidkit Fixes
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m
    todayMarker stroke-width:2px,stroke:#d33,opacity:0.6

    section Phases
    Scope & gap audit from VP-039_en      :done,    p1, 2026-12-13, 1d

    section Independent Fixes
    EPIC-045A AMN-13 subtitle & plate rules :         a, after p1, 1d
    EPIC-045C Vidkit picklable easings      :         c, after p1, 2d
    EPIC-045D Check-docs 8-layer Publish    :         d, after p1, 1d

    section Post HG-3 Gate
    Owner approves EP-01 HG-3               :crit,    g1, after p1, 2d
    EPIC-045B Best-Practice-Visuals sync    :         b, after g1, 1d
    Epic closure                            :milestone, m1, after b, 0d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-045A](incomplete/EPIC-045A_amn13-subtitle-orthography-and-editorial-plate-rules.md) | Rule tách chữ TTS vs `.srt`, plate `dz = 0` / `source_y = 0.955` & cấm `"source": "none"` | `main` (chưa làm) | 🟢 | 🔵 Planned (`Ready`) | TBD |
| [EPIC-045B](incomplete/EPIC-045B_amn13-promote-ep01-visual-patterns-to-best-practice.md) | Lưu mẫu đã duyệt từ `EP-01` vào `Best-Practice-Visuals` | `main` (chờ `HG-3`) | 🟢 | 🔵 Planned (`Blocked`) | TBD |
| [EPIC-045C](incomplete/EPIC-045C_vidkit-picklable-easings-and-raqm-check.md) | Sửa `_mode.<locals>.<lambda>` trong `vidkit` & kiểm tra `ENV-3 libraqm` | `main` (chưa làm) | 🟡 | 🔵 Planned (`Ready`) | TBD |
| [EPIC-045D](incomplete/EPIC-045D_check-docs-8layer-publish-pack-path.md) | Hỗ trợ `long/<lang>/publish/Publish-Pack.md` trong `check_docs.py` | `main` (chưa làm) | 🟢 | 🔵 Planned (`Ready`) | TBD |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-12-13 | Scaffold | Khởi tạo `EPIC-045` và `4` task con (`A, C, D` `Ready`; `B` `Blocked` chờ `EP-01 HG-3`). |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| Chữ ký phê duyệt `EP-01 HG-3` của Owner | `EPIC-045B` | Owner (`Nathan Tran`) xem `.mkv` & chốt mẫu đẹp trước khi lưu thành chuẩn kênh | 🟡 Open |
