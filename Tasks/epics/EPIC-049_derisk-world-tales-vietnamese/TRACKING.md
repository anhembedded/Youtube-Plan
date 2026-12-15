# EPIC-049 — Tracking

- **Epic:** [README](README.md)
- **Status:** 🟡 In progress (2026-12-15)
- **Target completion:** None — không có deadline ([Clarify §5.1](../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md), C4)
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)

```mermaid
gantt
    title EPIC-049 - De-risk AMN-16 World Tales Vietnamese
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m

    section De-risk
    D-223 Gate 2 PASS                     :done,    d1, 2026-12-15, 1d
    EPIC-049A Nguon va quyen hinh         :done,    a, after d1, 2d
    EPIC-049B Brief va kich ban           :done,    b, after a, 3d
    EPIC-049C Dung dang va do             :active,  c, after b, 5d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-049A](completed/EPIC-049A_sources-and-rights.md) | Bản số hóa và giấy phép hình | `main` | 🔴 | ✅ Done | 2026-12-15 |
| [EPIC-049B](completed/EPIC-049B_pilot-brief-and-script.md) | Brief và kịch bản | `main` | 🟡 | ✅ Done | 2026-12-15 |
| [EPIC-049C](incomplete/EPIC-049C_produce-and-measure.md) | Dựng, đăng, đo | `main` | 🔴 | 🟡 In progress | — |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-12-15 | `EPIC-049C` | Mở; chờ quyết định của owner về giọng, nhạc, phông chữ, `ENV-3`, kênh. |
| 2026-12-15 | `EPIC-049B` | Owner duyệt kịch bản; xong. |
| 2026-12-15 | `EPIC-049B` | Viết brief và kịch bản S1 (Aladdin và Hanna Diyab); chờ owner duyệt. |
| 2026-12-15 | `EPIC-049A` | Xong: owner chọn hình 01, 04, 09, 10, 12; `SRC-574..583`. |
| 2026-12-15 | `EPIC-049A` | Bắt đầu; lập bảng nguồn và hình cho Aladdin và Hanna Diyab, lưu `SRC-574..578`. |
| 2026-12-15 | Scaffold | Lập epic theo [D-223](../../../Docs/Decisions/D-223_amn16-gate2-pass-narrow-derisk-pause-amn8.md). |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| Duyệt của owner cho kênh, chi tiền, đăng và tư liệu bên thứ ba | `EPIC-049C` | Owner duyệt từng bước | 🟡 Open |
