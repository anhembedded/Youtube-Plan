# EPIC-020 — Tracking

- **Epic:** [EPIC-020](README.md)
- **Status:** 🔵 Planned
- **Target completion:** None — no deadline (cite Clarify §5.1)
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)

```mermaid
gantt
    title EPIC-020 - Vietnamese 2D Comic Visual Spike (Gulf of Tonkin Short)
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m
    todayMarker stroke-width:2px,stroke:#d33,opacity:0.6

    section Phase 1 Script and Base Art
    Epic scaffold and grill-me alignment             :done,    s1, 2026-11-24, 1d
    EPIC-020A Vietnamese script and AI voice         :         a, after s1, 1d
    EPIC-020B Comic Style Bible and base illustrations :       b, after s1, 1d

    section Phase 2 Evidence and 3 Map Proposals
    EPIC-020C Polaroid evidence card compositing     :         c, after b, 1d
    EPIC-020D Three map and date-stamp proposals     :         d, after b, 1d
    Owner proposal selection (OPT-A vs B vs C)       :milestone, m1, after d, 0d

    section Phase 3 Assembly and Spike Evaluation
    EPIC-020E vidkit VP-017_vi build and time log    :         e, after d, 1d
    Owner spike review                               :milestone, m2, after e, 0d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-020A](completed/EPIC-020A_vietnamese-script-and-voice-adaptation.md) | Chuyển thể kịch bản `short/vi/05_SCRIPT.md` từ bản EN đã duyệt và tạo giọng AI tiếng Việt + phụ đề `.srt` (3 phương án lời dẫn & 3 phương án giọng) | `main` | 🟢 | ✅ Done | 2026-11-24 |
| [EPIC-020B](incomplete/EPIC-020B_comic-style-bible-and-reference-mapping.md) | Thiết lập Style Bible 2D Comic, ghép cặp ảnh tham khảo thật (`Reference Pack`) và sinh bộ tranh nền `VA-101`..`VA-110` (3 phương án phong cách `OPT-A/B/C`) | `main` | 🟡 | 🟡 Active | — |
| [EPIC-020C](completed/EPIC-020C_evidence-card-and-polaroid-compositing.md) | Ghim thẻ bằng chứng tài liệu thật (`VA-05c`, `VA-67`, `VA-05d`, `VA-68`) lên nền tranh 2D Comic cho `SC-3` & `SC-5` (3 phương án bố cục `OPT-A/B/C`) | `main` | 🟢 | ✅ Done | 2026-11-24 |
| [EPIC-020D](completed/EPIC-020D_map-and-date-stamp-three-proposals.md) | Dựng 3 bản Proposal Bản đồ & Tem ngày tháng (`OPT-A` 100% Comic, `OPT-B` `map-journey` Dark, `OPT-C` `map-journey` Paper) và xuất trang HTML so sánh trực quan | `main` | 🟡 | ✅ Done | 2026-11-24 |
| [EPIC-020E](incomplete/EPIC-020E_vidkit-assembly-and-spike-evaluation.md) | Đóng gói dự án `produce/VP-017_vi`, lắp âm thanh `SFX/BGM` từ `VP-011_en`, dựng video Spike `.mp4` (3 phương án chuyển động `OPT-A/B/C`) và ghi số đo giờ làm | `main` | 🟢 | 🟡 Active | — |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-11-24 | Scaffold | Khởi tạo `EPIC-020` sau phiên `/grill-me` với Owner; chia 5 task con (`EPIC-020A`..`EPIC-020E`), mỗi task có 3 phương án (`OPT-A`, `OPT-B`, `OPT-C`) và hướng dẫn chi tiết từng bước cho trợ lý AI thực thi. |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| Owner chọn phương án ở từng bước (`OPT-A`, `OPT-B` hoặc `OPT-C`) sau khi xem kết quả mẫu | EPIC-020A, EPIC-020B, EPIC-020C, EPIC-020D, EPIC-020E | Trợ lý AI xuất đủ các phương án preview theo hướng dẫn trong từng task và trình Owner chọn | 🟡 Open |
