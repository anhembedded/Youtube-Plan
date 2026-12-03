# EPIC-039 — Tracking

- **Epic:** [README](README.md)
- **Status:** 🔵 Planned
- **Target completion:** None — no deadline (Clarify C4).
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)

Các bar là ngày dự kiến. A và C chạy song song; D, E, F, G chạy một chuỗi sau B; H chờ owner sau C và chạy sau D; nếu owner không chọn lớp nền mới, H hủy và I chạy sau G.

```mermaid
gantt
    title EPIC-039 - vidkit dung lai theo canh, cu phap, lop nen
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m
    todayMarker stroke-width:2px,stroke:#d33,opacity:0.6

    section Phases
    Lap epic                                :done, s1, 2026-12-03, 1d

    section Design and spike
    EPIC-039A Thiet ke chung                 :done, a, 2026-12-03, 1d
    EPIC-039B Ra doc lap thiet ke            :done, b, 2026-12-03, 1d
    Thiet ke duyet                           :milestone, mb, after b, 0d
    EPIC-039C Do lop nen thay the            :done, c, 2026-12-03, 1d

    section Work
    EPIC-039D Dung lai theo canh             :done, d, 2026-12-03, 1d
    EPIC-039E Ten hieu ung don vi mac dinh   :active, e, after d, 2d
    EPIC-039F Moc theo loi doc               :active, f, after e, 2d
    EPIC-039G Shots mac dinh (bo chuyen canh cu, D-209)  :active, g, after f, 3d
    Owner chon lop nen                       :milestone, mc, after c, 0d
    EPIC-039H Dua lop nen vao vidkit         :done, h, after mc d, 3d

    section Close
    EPIC-039I Ra doc lap va do lai           :i, after g h, 1d
    Dong epic                                :milestone, m1, after i, 0d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-039A](completed/EPIC-039A_design-cache-syntax-infra.md) | Thiet ke chung | `main` / không PR | 🔴 | ✅ Done | 2026-12-03 |
| [EPIC-039B](completed/EPIC-039B_review-design.md) | Ra doc lap thiet ke | `main` / không PR | 🟡 | ✅ Done | 2026-12-03 |
| [EPIC-039C](completed/EPIC-039C_spike-infrastructure.md) | Do lop nen thay the | `main` / không PR | 🟡 | ✅ Done | 2026-12-03 |
| [EPIC-039D](completed/EPIC-039D_scene-cache.md) | Dung lai theo canh | `main` / không PR | 🔴 | ✅ Done | 2026-12-03 |
| [EPIC-039E](incomplete/EPIC-039E_names-units-defaults.md) | Ten hieu ung, don vi, mac dinh | `main` / không PR | 🟡 | 🟡 In progress | — |
| [EPIC-039F](incomplete/EPIC-039F_narration-time-anchors.md) | Moc theo loi doc | `main` / không PR | 🟡 | 🟡 In progress | — |
| [EPIC-039G](incomplete/EPIC-039G_shots-default-and-migration.md) | Shots mac dinh (bo chuyen canh cu, D-209) | `main` / không PR | 🔴 | 🟡 In progress | bỏ chuyển cảnh cũ (D-209); còn TUTORIAL |
| [EPIC-039H](completed/EPIC-039H_adopt-infrastructure.md) | Dua lop nen vao vidkit | `main` / không PR | 🟡 | ✅ Done | 2026-12-03 |
| [EPIC-039I](incomplete/EPIC-039I_review-and-remeasure.md) | Ra doc lap va do lai | `main` / không PR | 🟡 | 🔵 Planned | — |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-12-03 | EPIC-039A | D-205 viết (Proposed): thiết kế đệm theo cảnh, cú pháp, lớp nền; Q-051 đến Q-054 cho owner; SPEC VK-145 đến VK-155 ở mức S. Chờ EPIC-039B rà. |
| 2026-12-03 | EPIC-039C | S1: `Affine.warp` bằng OpenCV nhanh 6 đến 10 lần; Skia, mô hình tách nền khác, numpy âm thanh không đề xuất; Q-054 cho owner. |
| 2026-12-03 | EPIC-039B | Ba lần rà độc lập D-205, không còn lỗi chặn; owner trả lời Q-051 đến Q-054 (SRC-548). D, E, F, G chờ Planner điền DoR. |
| 2026-12-03 | EPIC-039G | Owner bỏ lệnh `video-scenes-migrate` ([D-209](../../../Docs/Decisions/D-209_drop-scenes-migrate.md)); giữ khóa `shots` mới và `video-scenes-units`. |
| 2026-12-03 | EPIC-039H | Owner chấp nhận −13% cả lần dựng thay đích 26% và đóng H ([D-210](../../../Docs/Decisions/D-210_accept-opencv-warp-13-percent.md)). |
| 2026-12-03 | Scaffold | Owner chọn C và các đề xuất lớp nền (SRC-547); 9 task: A thiết kế, B rà, C đo lớp nền, D đến H cài đặt, I rà và đo lại. |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| D-205 đạt rà | D, E, F, G | EPIC-039B (xong 2026-12-03) | ✅ Closed |
| Owner chọn gói mới sau số đo | H | Câu hỏi của EPIC-039C, owner | ✅ Closed (D-210) |
