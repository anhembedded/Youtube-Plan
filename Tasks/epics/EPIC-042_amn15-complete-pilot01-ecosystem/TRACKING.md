# EPIC-042 — Tracking

- **Epic:** [README.md](README.md)
- **Status:** 🟡 In progress
- **Target completion:** None — no deadline (Clarify §5.1)
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)

```mermaid
gantt
    title EPIC-042 - AMN-15 Complete Pilot 01 Ecosystem
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m
    todayMarker stroke-width:2px,stroke:#d33,opacity:0.6

    section Phases
    PRO-014..017 Owner Kickoff (D-214)  :done,    d214, 2026-12-05, 1d

    section Design and Visual Sign-off
    EPIC-042A Channel Arch & Design System :done,    tA, 2026-12-05, 1d
    EPIC-042B Data Contract & PRO-014 Spec :done,    tB, 2026-12-05, 1d
    EPIC-042C Static Prototypes & Sign-off :done,    tC, after tA, 1d
    Phase 1 Gate (Design & Visual Sign-off):milestone, done, g1, after tC, 0d

    section Engineering and Templates
    EPIC-042D PRO-014 Comic Motion in vidkit :done,    tD, 2026-12-05, 1d
    EPIC-042E Templates & Mode B Starter     :active,  tE, after tB tC, 2d
    Phase 2 Gate (Engineering & Templates)   :milestone, g2, after tD tE, 0d

    section Pilot 01 Release
    EPIC-042F Sync Pilot 01 & 3 Rough Cuts   :       tF, after tD tE, 2d
    EPIC-042G Review, QC & Human Gates       :       tG, after tF, 2d
    EPIC-042H GitHub Pages Library & KPI-7   :       tH, after tG, 1d
    Phase 3 Gate (Exit Check)                :milestone, m1, after tH, 0d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-042A](completed/EPIC-042A_revise-channel-architecture-and-draft-design-system.md) | Channel Architecture (`Mode A/B/Hybrid`, `8` phần) & Shared Presentation Design System | `main` | 🟡 | ✅ Done | 2026-12-05 |
| [EPIC-042B](completed/EPIC-042B_design-episode-learning-contract-and-pro014-motion-spec.md) | Contract `episode-learning.json` & SPEC `PRO-014` Comic Motion | `main` | 🟡 | ✅ Done | 2026-12-05 |
| [EPIC-042C](completed/EPIC-042C_static-screen-prototypes-and-owner-visual-signoff.md) | Static Screen Prototypes (`TPL-01..08`, `BK-01..06`, `PL-01`) & Owner Sign-off | `main` | 🔴 | ✅ Done | 2026-12-05 |
| [EPIC-042D](completed/EPIC-042D_implement-pro014-comic-panel-grammar-in-vidkit.md) | Cài đặt `PRO-014` (`DiagonalSplit` động + `4` manga FX) trong `vidkit` | `main` | 🟡 | ✅ Done | 2026-12-05 |
| [EPIC-042E](incomplete/EPIC-042E_implement-presentation-booklet-and-passive-listening-templates.md) | Cài đặt `TPL-01..08`, `BK-01..06`, `PL-01` & `Mode B Starter Pack` | `codex/amn15-pilot01` | 🔴 | 🟡 Active (`previews ready; Human Gate pending`) | — |
| [EPIC-042F](incomplete/EPIC-042F_sync-pilot01-and-render-3-product-rough-cuts.md) | Đồng bộ `Pilot 01` (`04/05/06/timeline`) & dựng `3` rough cuts | `codex/amn15-pilot01` | 🔴 | 🟡 Active (`3` sản phẩm v2 đã dựng) | — |
| [EPIC-042G](incomplete/EPIC-042G_review-qc-and-human-gates-for-pilot01.md) | Review độc lập (`QG-7`, `QG-BK`, `QG-PL`), `08_FINAL_QC` & `HG-2`/`HG-3` | `codex/amn15-pilot01` | 🔴 | 🟡 Active (`Round 2 PASS` kỹ thuật v2; chờ Director’s Cut có audio) | — |
| [EPIC-042H](incomplete/EPIC-042H_publish-booklet-library-and-log-kpi7.md) | Xuất bản GitHub Pages Booklet & ghi `KPI-7` (`Results.md`) | `wip/amn15` | 🟡 | 🔵 Planned (`Draft`) | — |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-12-05 | Scaffold | Epic created from [D-214](../../../Docs/Decisions/D-214_accept-pro014-to-pro017-amn15-complete-pilot01-ecosystem.md); `EPIC-042A` and `EPIC-042B` marked `Ready`. |
| 2026-12-05 | `EPIC-042B` | Done — `episode-learning.schema.json`, `PRO-014` SPEC (`VK-170..171`), and `SplitKeyframe` (`DATA_ALLOWLIST`) approved by Owner (`PASS` in Independent Review); `EPIC-042D` unblocked. |
| 2026-12-05 | `EPIC-042D` | Done — `DiagonalSplitLayer.split_keys`, `4` manga FX (`manga_fx.py`), `comic_factories.py`, `KEYS.md`/schemas updated; `comic` + `architecture` + `layer_contract` + `scene_schema` tests green after Independent Review fixes. |
| 2026-12-05 | `EPIC-042C` | Done — Owner Visual Sign-off complete for all `15/15` static prototypes (`BK-01..06`, `PL-01 v2`, `TPL-01..08`, commit `fe32b66d`); Phase 1 Gate closed and `EPIC-042E` unblocked. |
| 2026-12-05 | `EPIC-042E` | Reopened per Owner Review — smoke-test acknowledged, production template acceptance NOT granted; executing visual regression fix, `PL-01` compositing fix, `Production Asset Guard`, and 6-item Production Integration Spike. |
| 2026-12-05 | `EPIC-042E` | Owner accepted art direction. Typography/audio integration refinements and 6-item spike complete for review; 3 real audio previews, valid 6-page lossless PDF, source-resolution report. Independent engineering review PASS; phone/ear/Studio acceptance pending. Worktree `codex/amn15-pilot01`; F remains Draft. |
| 2026-12-06 | `EPIC-042F/G` | Hoàn tất dựng v2 `3` sản phẩm (`Main Video` `fca566125e24` `218.80 s`, `PL-01` `3c6c096396bf` `124.02 s`, `Booklet` `6` PNG + `PDF` + `index.html`) và `2` vòng Independent Per-Second Review (`Round 1` -> Fix -> `Round 2` `PASS`, `0` lỗi chặn/vừa/nhẹ); `08_FINAL_QC.md` & `Results.md` đã cập nhật, trình Owner kiểm `HG-2`/`HG-3`. |
| 2026-12-06 | `EPIC-042F/G` | Owner yêu cầu sửa hướng kể chuyện trước nghiệm thu. [Storyboard và Sound Design Pass](../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/06_VISUAL_STORYBOARD.md) đã cập nhật. Dựng thử `S01–S03` theo nhịp diễn, trình video có tiếng trước khi sửa phần truyện còn lại. |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| Owner duyệt *Shared Presentation Design System* & tên kênh công khai (hoặc placeholder) | `EPIC-042C` | Owner duyệt `v0.2` cho Visual Prototyping (`2026-12-05`); giữ placeholder tên kênh tới khi chốt Visual Sign-off | ✅ Resolved (`Wave 1`) |
| Owner nghiệm thu *Static Screen Prototypes* (`TPL-01..08`, `BK-01..06`, `PL-01`) | `EPIC-042E` | Owner sign-off ở `EPIC-042C` (`2026-12-05`, `fe32b66d`) | ✅ Resolved |
| Owner chốt tên & tạo public GitHub repo cho thư viện *The Corner Notebook* | `EPIC-042H` | Owner duyệt trước khi xuất bản | 🟡 Open |
