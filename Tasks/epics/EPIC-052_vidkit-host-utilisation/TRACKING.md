# EPIC-052 — Tracking

- **Epic:** [README.md](README.md)
- **Status:** 🔵 Planned (`A` và `B` đang `Ready`)
- **Target completion:** None — no fixed calendar deadline (Clarify §5.1); ngày trong biểu đồ chỉ thể hiện thứ tự
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)

```mermaid
gantt
    title EPIC-052 - vidkit host utilisation
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m
    todayMarker stroke-width:2px,stroke:#d33,opacity:0.6

    section Phases
    Performance audit and breakdown       :done,    s1, 2026-12-16, 1d
    Owner answers Q-055 and Q-056         :done,    s2, 2026-12-16, 1d

    section Work
    EPIC-052A Map and still layers        :         a, after s1, 2d
    EPIC-052B Design transport and review :         b, after s1, 2d
    EPIC-052C Frame transport and RAM     :         c, after b, 3d
    EPIC-052D Review passes and cache     :         d, after b, 2d
    EPIC-052E GPU sampler and warper      :         e, after c, 3d
    EPIC-052F Review and remeasure        :         f, after e, 1d
    Epic exit                             :milestone, m1, after f, 0d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| `EPIC-052A` | [Cảnh bản đồ và lớp phủ đứng yên](incomplete/EPIC-052A_map-and-still-layer-waste.md) | `main` | 🟢 | 🔵 Planned (`Ready`) | — |
| `EPIC-052B` | [Thiết kế đường khung, RAM, hậu kiểm](incomplete/EPIC-052B_design-frame-transport-ram-review.md) | `main` | 🟡 | 🔵 Planned (`Ready`) | — |
| `EPIC-052C` | [Cài đường khung và RAM](incomplete/EPIC-052C_implement-frame-transport-and-ram.md) | `main` | 🟡 | 🔵 Planned (`Draft`) | — |
| `EPIC-052D` | [Cài hậu kiểm và đệm cảnh](incomplete/EPIC-052D_implement-review-passes-and-scene-cache.md) | `main` | 🟢 | 🔵 Planned (`Draft`) | — |
| `EPIC-052E` | [Lấy mẫu và warp trên GPU](incomplete/EPIC-052E_gpu-sampler-and-warper.md) | `main` | 🟡 | 🔵 Planned (`Draft`) | — |
| `EPIC-052F` | [Rà soát độc lập và đo lại](incomplete/EPIC-052F_independent-review-and-remeasure.md) | `main` | 🟢 | 🔵 Planned (`Draft`) | — |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-12-16 | Scaffold | Lập epic từ [bản soát hiệu năng](../../../tools/vidkit/docs/benchmarks/2026-12_host-utilisation-audit.md); owner làm sau. |
| 2026-12-16 | Quyết định | Owner duyệt `Q-055` ([D-235](../../../Docs/Decisions/D-235_vidkit-gpu-sampling-for-final-builds.md)) và `Q-056` ([D-236](../../../Docs/Decisions/D-236_vidkit-default-workers-from-cores-and-ram.md)). |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| `Q-055`: bản final được lệch tối đa 2/255 để lấy mẫu trên GPU? | `EPIC-052E` | The owner: duyệt, [D-235](../../../Docs/Decisions/D-235_vidkit-gpu-sampling-for-final-builds.md) | ✅ Resolved |
| `Q-056`: bỏ mức mặc định 4 tiến trình, tính theo nhân và RAM trống? | `EPIC-052C` (chỉ phần mặc định) | The owner: duyệt, [D-236](../../../Docs/Decisions/D-236_vidkit-default-workers-from-cores-and-ram.md) | ✅ Resolved |
| Bản thiết kế của `EPIC-052B` | `EPIC-052C`, `EPIC-052D` | Làm `EPIC-052B` | 🟡 Open |
