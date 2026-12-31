# EPIC-061 — Tracking

- **Epic:** [README.md](README.md)
- **Status:** ✅ Done (2026-12-31)
- **Target completion:** None — no deadline
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)

```mermaid
gantt
    title EPIC-061 - Cross-Platform Resource Broker
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m
    todayMarker stroke-width:2px,stroke:#d33,opacity:0.6

    section Design
    EPIC-061A Design and SA learning guide    :done, a, 2026-12-31, 1d
    Owner design approval                     :milestone, m0, after a, 0d

    section Implementation and verification
    EPIC-061B Runtime ResourceBroker module   :done, b, after m0, 1d
    EPIC-061C Wire domain consumers           :done, c, after b, 1d
    EPIC-061F Chunked segment encode          :done, f, after c, 1d
    EPIC-061D Profile matrix and host tests   :done, d, after f, 1d
    EPIC-061E Independent pattern review      :crit, done, e, after d, 1d
    Exit check                                :milestone, m1, after e, 0d
```

---

## 2. Task matrix

| Id | Task | Risk | Status | Target / Merged |
| :--- | :--- | :-: | :--- | :--- |
| [EPIC-061A](completed/EPIC-061A_resource-broker-design-and-sa-guide.md) | Design `ResourceBroker` + SA learning guide | 🟢 | ✅ Done | 2026-12-31 |
| [EPIC-061B](completed/EPIC-061B_runtime-resource-broker-module.md) | Implement `vidkit/runtime/` broker & probes | 🟡 | ✅ Done | 2026-12-31 |
| [EPIC-061C](completed/EPIC-061C_wire-domain-consumers-to-broker.md) | Wire 3 domain consumers to broker | 🟡 | ✅ Done | 2026-12-31 |
| [EPIC-061F](completed/EPIC-061F_chunked-segment-encode.md) | Chunked/Segment Encode (`concat -c copy`) | 🔴 | ✅ Done | 2026-12-31 |
| [EPIC-061D](completed/EPIC-061D_profile-simulation-and-platform-tests.md) | Profile matrix & real host verification | 🟡 | ✅ Done | 2026-12-31 |
| [EPIC-061E](completed/EPIC-061E_redesign-pattern-review.md) | Final independent redesign & pattern review | 🟡 | ✅ Done | 2026-12-31 |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-12-31 | Scaffold | Created `EPIC-061` and drafted SA-level design guide (`OPT-B` recommended). |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| Owner approval of `OPT-B` in `EPIC-061A` | `EPIC-061B..E` | Approved in chat (2026-12-31) | ✅ Resolved |
