# EPIC-015 — Tracking

- **Epic:** [README](README.md)
- **Status:** 🔵 Planned
- **Target completion:** None — không có deadline ([Clarify §5.1](../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md), C4)
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)
Độ dài trong biểu đồ chỉ thể hiện thứ tự phụ thuộc giữa các task, chưa phải ước lượng giờ (`TODO → Plan phase`).

```mermaid
gantt
    title EPIC-015 - Huong dan lam video nhat quan, gon
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m
    todayMarker stroke-width:2px,stroke:#d33,opacity:0.6

    section Phases
    Ra soat va lap epic                      :done,    s1, 2026-11-16, 1d

    section Sua loi gap
    EPIC-015A Gemini nap quy tac goc         :done,    a, after s1, 1d
    EPIC-015B Mau thuan voi quyet dinh       :done,    b, after a, 1d
    EPIC-015C Loi nho                        :done,    c, after a, 1d

    section Owner quyet
    EPIC-015G Quyet dinh luat quy trinh      :done,    g, after s1, 1d

    section Gon lai
    EPIC-015D Tach huong dan lam video       :done,    d, after b c, 1d
    EPIC-015E Moi quy tac mot cho            :done,    e, after d, 1d
    EPIC-015F Video-Workflow 3.0             :crit,    f, after e g, 2d
    EPIC-015H Gom lan cho owner              :         h, after f, 1d
    Exit check                               :milestone, m1, after h, 0d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-015A](completed/EPIC-015A_gemini-loads-core-rules.md) | Phiên Gemini nạp quy tắc gốc; máy kiểm bắt lỗi khi mất | `main` | 🔴 | ✅ Done | 2026-11-16 |
| [EPIC-015B](completed/EPIC-015B_fix-contradictions-with-decisions.md) | `FX-09` theo D-121, ai làm bản đồ, SFX | `main` | 🔴 | ✅ Done | 2026-11-16 |
| [EPIC-015G](completed/EPIC-015G_process-rules-decision.md) | Quyết định luật quy trình (owner) | `main` | 🔴 | ✅ Done | 2026-11-16 |
| [EPIC-015C](completed/EPIC-015C_small-defects.md) | Lỗi nhỏ | `main` | 🟡 | ✅ Done | 2026-11-16 |
| [EPIC-015D](completed/EPIC-015D_split-produce-video.md) | Tách hướng dẫn làm video, trần dung lượng | `main` | 🟡 | ✅ Done | 2026-11-16 |
| [EPIC-015E](completed/EPIC-015E_one-home-per-rule.md) | Mỗi quy tắc một chỗ | `main` | 🟡 | ✅ Done | 2026-11-16 |
| [EPIC-015F](incomplete/EPIC-015F_video-workflow-3.md) | Video-Workflow 3.0, khai báo của ngách | `main` | 🟡 | 🔵 Planned | — |
| [EPIC-015H](incomplete/EPIC-015H_batch-owner-touchpoints.md) | Gom lần chờ owner | `main` | 🟢 | 🔵 Planned | — |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-11-16 | Scaffold | Rà soát các file hướng dẫn trợ lý, quy tắc tài liệu và Video-Workflow AMN-8: 6 mâu thuẫn, 6 quy tắc chép lặp, phiên Gemini không nạp quy tắc gốc. Lập epic với 8 task con. |
| 2026-11-16 | EPIC-015A | `GEMINI.md` nạp `constitution.md` và `project-context.md` bằng cú pháp `@[...]`; thêm bước đọc `HANDOVER.md` và `Resume`; `check_docs.py` kiểm tra tự động và bắt đúng khi thiếu. |
| 2026-11-16 | EPIC-015B | Sửa mâu thuẫn FX-09 theo D-121; viết quyết định D-126 cho phép trợ lý dựng bản đồ tuân thủ D-022 duyệt trên storyboard; chuẩn hóa nhà SFX toàn dự án ở Docs/Resources/Audio/SFX/. |
| 2026-11-16 | EPIC-015C | Đánh số lại các bước trong `use-vidkit`; sửa mô tả và cập nhật API vidkit cho `documentary-script-review`; gỡ TikTok khỏi bản tiếng Anh trong `produce-video` và `Video-Workflow.md` theo D-046. |
| 2026-11-16 | EPIC-015G | Owner duyệt 5 phương án khuyến nghị; lập quyết định D-127; cập nhật ngôn ngữ nguồn, định dạng ngắn/dài, bảng rà soát độc lập, nhãn giọng thực tế và quy ước kịch bản trong các hướng dẫn. |
| 2026-11-16 | EPIC-015D | Tách các hướng dẫn dựng cũ sang `references/legacy-render.md`; chuyển quy tắc AMN-8 về `Editorial-and-Trust.md`; rút gọn `produce-video/SKILL.md` từ 26.4 KB xuống 8.5 KB; bổ sung `check_skill_sizes()` trần 15 KB trong `check_docs.py`. |
| 2026-11-16 | EPIC-015E | Quy hoạch 6 nhóm quy tắc về nơi định nghĩa gốc duy nhất (CH-7, CH-9, documentary-script-review, use-vidkit, edit-narration), gỡ bỏ chép lặp tại produce-video, adapt-video-vietnamese, document-rules. |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| Owner trả lời: trợ lý có được tự dựng bản đồ bằng `maps.py` không | EPIC-015B | Owner | 🟡 Open |
| Owner trả lời: giọng bản Short cuộn Nam tuần là owner tự thu hay giọng AI | EPIC-015G | Owner | 🟡 Open |
| Owner quyết các luật quy trình của EPIC-015G | EPIC-015F | Owner | 🟡 Open |
| Phiên khác đang có thay đổi chưa commit trên cùng cây (vidkit, cuộn Nam tuần) | Mọi task | Mỗi task chỉ commit file của mình, `git pull --rebase` trước khi đẩy | 🟡 Open |
