# EPIC-050 — Tracking

- **Epic:** [README](README.md)
- **Status:** 🔵 Backlog (2026-12-15)
- **Target completion:** None — không có deadline ([Clarify §5.1](../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md), C4)
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)

```mermaid
gantt
    title EPIC-050 - Kiem tu dong de moi video ba diem duyet
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m

    section Implement
    D-227 Duyet PRO-023                   :done,    d1, 2026-12-15, 1d
    EPIC-050A Kiem hinh truoc khi dung    :         a, after d1, 3d
    EPIC-050B Cat tieng ngan dau cau      :         b, after d1, 2d
    EPIC-050C Bao tep xuat bi khoa        :         c, after d1, 1d
    EPIC-050D Tu sinh cau thoai va pack   :         d, after a, 4d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-050A](completed/EPIC-050A_preflight-picture-checks.md) | Kiểm hình trước khi dựng | `main` | 🟡 | ✅ Done (2026-12-15) | — |
| [EPIC-050B](completed/EPIC-050B_voice-leading-artifact-trim.md) | Cắt tiếng ngân đầu câu | `main` | 🟡 | ✅ Done (2026-12-15) | — |
| [EPIC-050C](completed/EPIC-050C_output-file-lock-check.md) | Báo tệp xuất bị khóa | `main` | 🟢 | ✅ Done (2026-12-15) | — |
| [EPIC-050D](completed/EPIC-050D_generate-voice-lines-publish-pack-image-plan.md) | Tự sinh danh sách câu thoại, Publish-Pack, kế hoạch ảnh | `main` | 🟡 | ✅ Done (2026-12-15) | — |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-12-15 | Scaffold | Lập epic theo [D-227](../../../Docs/Decisions/D-227_accept-pro023-three-approval-points.md); bốn việc ở trạng thái nháp. |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| Chốt phạm vi và ngưỡng từng việc (task nháp chưa đủ điều kiện sẵn sàng) | 050A đến 050D | Trợ lý viết hợp đồng việc, owner duyệt nếu đổi phạm vi | 🟡 Open |
