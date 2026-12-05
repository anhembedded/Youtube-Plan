# EPIC-041 — Tracking

- **Epic:** [README](README.md)
- **Status:** ✅ Done (2026-12-05)
- **Target completion:** None — không có deadline ([Clarify §5.1](../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md), C4)
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)

```mermaid
gantt
    title EPIC-041 - vidkit timeline.json
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m
    todayMarker stroke-width:2px,stroke:#d33,opacity:0.6

    section Phases
    PRO-013 accepted and task breakdown  :done,    s1, 2026-12-04, 1d

    section Work
    EPIC-041A Design and review          :done,    a, 2026-12-04, 1d
    EPIC-041B Read and compile           :done,    b, 2026-12-04, 1d
    EPIC-041D Rules and table            :done,    d, 2026-12-04, 1d
    EPIC-041C Wire into project            :done,    c, after d, 1d
    EPIC-041E Rebuild Pilot 01 long EN   :done,    e, after c, 1d
    EPIC-041F Docs and code review       :done,    f, after e, 1d
    EPIC-041G Remove scenes.json path    :done,    g, after f, 1d
    Exit check                           :milestone, m1, after g, 0d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-041A](completed/EPIC-041A_design-timeline-json.md) | Thiết kế và rà soát | `main` | 🔴 | ✅ Done | 2026-12-04 |
| [EPIC-041B](completed/EPIC-041B_read-and-compile-timeline.md) | Đọc và biên dịch | `main` | 🔴 | ✅ Done | 2026-12-04 |
| [EPIC-041C](completed/EPIC-041C_place-audio-and-subtitles.md) | Nối vào `project`, âm thanh, phụ đề, lệnh | `main` | 🔴 | ✅ Done | 2026-12-04 |
| [EPIC-041D](completed/EPIC-041D_timeline-lint-and-report.md) | Luật `TL-nn` và bảng | `main` | 🟡 | ✅ Done | 2026-12-04 |
| [EPIC-041E](completed/EPIC-041E_rebuild-pilot01-long-en.md) | Dựng lại bản dài EN Pilot 01 | `main` | 🔴 | ✅ Done | 2026-12-04 |
| [EPIC-041F](completed/EPIC-041F_docs-and-code-review.md) | Tài liệu, kỹ năng, rà soát mã | `main` | 🟡 | ✅ Done | 2026-12-04 |
| [EPIC-041G](completed/EPIC-041G_remove-scenes-json-path.md) | Gỡ đường `scenes.json` | `main` | 🟡 | ✅ Done | 2026-12-05 |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-12-04 | EPIC-041F | Xong: rà soát độc lập (2 chặn, 7 cần sửa, 4 nhỏ), đã sửa, 3 điểm để lại ghi ở `timeline.md` §9; tài liệu và kỹ năng theo D-212. |
| 2026-12-04 | EPIC-041E | Xong: `VP-026_en` dựng từ timeline, `162,93 s`, `-14,2 LUFS` (đạt ±0,5 LU); đỉnh âm `-0,3 dBTP` FLAG ghi lại; `sound` nhận đường dẫn `.mp3`. |
| 2026-12-04 | EPIC-041C | Xong: `inputs.timeline` dựng được qua `compose_video`; chuyển cảnh từng cặp, giờ theo clip, giọng ghép theo băm, phụ đề sinh ra, `video-timeline`; 15 test mới, bốn mức xanh. |
| 2026-12-04 | EPIC-041D | Xong: `GeometryEditChecker` TL-01..TL-14, `EditTable`; 30 + 3 test mới; nháp Pilot 01 `0` lỗi. |
| 2026-12-04 | EPIC-041B | Xong: mô-đun `timeline` thuần, 38 test mới, kiểm kiến trúc xanh; 6 cổng, 4 lớp cài, 11 kiểu giá trị. |
| 2026-12-04 | EPIC-041A | Xong: thiết kế v0.3, hai vòng rà (vòng 1: 4 chặn; vòng 2: 3 chặn; đã sửa), hợp đồng B, D, C `Ready`. |
| 2026-12-04 | Scaffold | Epic tạo từ PRO-013 (D-213), bảy task; A bắt đầu. |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| Thiết kế A được rà soát độc lập | B, C, D | Hai vòng rà xong; điểm sửa v0.3 rà cùng mã ở F | ✅ Closed |
