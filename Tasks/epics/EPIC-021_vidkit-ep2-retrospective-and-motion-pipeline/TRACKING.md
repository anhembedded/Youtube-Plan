# EPIC-021 — Tracking

- **Epic:** [README](README.md)
- **Status:** ✅ Complete (`EPIC-021A..F` Done)
- **Target completion:** None — no deadline (Clarify §5.1)
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)

```mermaid
gantt
    title EPIC-021 - vidkit EP2 Upgrades, AMN-13 Hardening and PRO-007 Pilot
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m
    todayMarker stroke-width:2px,stroke:#d33,opacity:0.6

    section Phase 1 Design and Hardening
    EPIC-021D AMN-13 EP3 workflow hardening :done,    d, 2026-11-24, 1d
    EPIC-021A vidkit upgrades design lock    :done,    a, 2026-11-24, 1d
    Phase 1 Design Gate                      :milestone, m1, after a, 0d

    section Phase 2 vidkit Execution and Review
    EPIC-021B audio-only remux and music     :done,    b, after m1, 1d
    EPIC-021C RGBA composite and map HUD     :done,    c, after m1, 1d
    EPIC-021F Independent D-070 review       :done,    f, after c, 1d
    Phase 2 Core Gate                        :milestone, m2, after f, 0d

    section Phase 3 PRO-007 Pilot (Gated)
    Owner PRO-007 Decision                   :done,    o1, 2026-11-24, 1d
    EPIC-021E PRO-007 S13 S33 pilot          :done,    e, after o1, 1d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-021D](completed/EPIC-021D_amn13-ep3-workflow-and-pack-hardening.md) | Chuẩn hóa quy chuẩn Tập 3+ `AMN-13` | `main` | 🟢 | ✅ Done | 2026-11-24 |
| [EPIC-021A](completed/EPIC-021A_design-vidkit-ep2-upgrades.md) | Thiết kế 4 nâng cấp `vidkit` & khóa hợp đồng B–C | `main` | 🟡 | ✅ Done | 2026-11-24 |
| [EPIC-021B](completed/EPIC-021B_vidkit-audio-only-remux-and-scene-music.md) | Cài đặt `--audio-only` remux & nhạc nối cảnh | `main` | 🟡 | ✅ Done | 2026-11-24 |
| [EPIC-021C](completed/EPIC-021C_vidkit-alpha-overlay-and-map-hud-lint.md) | Cài đặt `ImageLayer` `RGBA` & kiểm nhãn `map-journey` | `main` | 🟡 | ✅ Done | 2026-11-24 |
| [EPIC-021E](completed/EPIC-021E_pro007-html-gsap-motion-pilot.md) | Thí điểm `PRO-007` HTML5/SVG/GSAP trên `S13`, `S33` | `main` | 🔴 | ✅ Done | 2026-11-24 |
| [EPIC-021F](completed/EPIC-021F_independent-vidkit-and-ep2-pilot-review.md) | Rà soát độc lập `D-070` & hồi quy `VP-016_en` | `main` | 🟡 | ✅ Done | 2026-11-24 |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-11-24 | Scaffold | Khởi tạo `EPIC-021` với 6 task con theo chuẩn Executable Task Contract (`DoR-1`..`DoR-7`). |
| 2026-11-24 | `EPIC-021D` | ✅ Done: cập nhật `03_STYLE_GUIDE.md` & `02_EVIDENCE_RULES.md` cho `AMN-13` Tập 3+. |
| 2026-11-24 | `EPIC-021A` | ✅ Done: khóa `VK-85..VK-88` trong `SPEC.md`, `VOCABULARY`, `D-154` & nâng cấp `EPIC-021B/C` lên `Ready`. |
| 2026-11-24 | `EPIC-021B/C/F` | ✅ Done: cài đặt `VK-85..VK-88`, đo remux `9.53 s`, rà soát độc lập `D-070` (`PASS`) và vượt `unit`/`module`/`integration`. |
| 2026-11-24 | `EPIC-021E` | ✅ Done: Owner duyệt `PRO-007` Phương án A (`D-155`), cài Node.js + Playwright + GSAP và xuất mẫu `S13`/`S33` trên `VA-24f`/`VA-17d`. |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| Owner chọn phương án cho [PRO-007](../../proposal/PRO-007.md) (cài Node/Playwright hoặc giữ thuần `vidkit`) | `EPIC-021E` | Owner duyệt Phương án A ([D-155](../../../Docs/Decisions/D-155_pro007-html5-svg-gsap-playwright-motion-overlay.md)) | ✅ Resolved |
| Hoàn thành `EPIC-021A` khóa `SPEC`/`CONTRACTS`/dòng mã mục tiêu | `EPIC-021B`, `EPIC-021C`, `EPIC-021F` | Hoàn thành `EPIC-021A` | ✅ Resolved |
