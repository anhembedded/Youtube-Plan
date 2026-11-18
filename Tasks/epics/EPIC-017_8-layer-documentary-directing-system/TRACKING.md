# EPIC-017 — Tracking

- **Epic:** [README](README.md)
- **Status:** 🟢 Done
- **Target completion:** None — không có deadline ([Clarify §5.1](../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md), C4)
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)

```mermaid
gantt
    title EPIC-017 - He thong san xuat phim tai lieu 3 quy trinh x 8 tang
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m
    todayMarker stroke-width:2px,stroke:#d33,opacity:0.6

    section Phases
    Chot kien truc va lap epic (D-141)            :done,    s1, 2026-11-18, 1d

    section 1 Xay khung sach tren propose
    EPIC-017A Scaffold propose dirs and init_video :done,    a, after s1, 1d
    EPIC-017B Process 2 Directing and Creation     :done,    b, after a, 1d
    EPIC-017C Process 1 Editorial and Evidence     :done,    c, after a, 1d
    EPIC-017D Process 3 Production and QC          :done,    d, after b c, 1d

    section 2 Nghiem thu va Chuyen doi
    EPIC-017E Owner review on propose              :done,    e, after d, 1d
    EPIC-017F Migrate AMN-8 AMN-13 and cleanup     :done,    f, after e, 1d
    Exit check                                     :milestone, m1, after f, 0d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-017A](completed/EPIC-017A_scaffold-propose-dirs-templates-and-init-script.md) | Tạo khung thư mục `propose/documentary-system/`, mẫu video (`long`/`short`, `en`/`vi`, `TRACKING.md`, `DECISIONS.md`), cổng `QG-0`..`QG-8` và script `init_video.py` | `main` | 🟢 | 🟢 Done | 2026-11-18 |
| [EPIC-017B](completed/EPIC-017B_process-2-directing-and-creation-workflows.md) | Xây Quy trình 2 — Đạo diễn & Sáng tác (`WORKFLOW_03`..`06`) và 2 tệp hướng dẫn đạo diễn | `main` | 🟡 | 🟢 Done | 2026-11-18 |
| [EPIC-017C](completed/EPIC-017C_process-1-editorial-and-evidence-workflows.md) | Xây Quy trình 1 — Nội dung & Chứng cứ (`WORKFLOW_01`, `02`) và hướng dẫn kiểm toán bằng chứng | `main` | 🟢 | 🟢 Done | 2026-11-18 |
| [EPIC-017D](completed/EPIC-017D_process-3-production-and-qc-workflows.md) | Xây Quy trình 3 — Sản xuất & Kiểm định (`WORKFLOW_07` 5 vai, `WORKFLOW_08`) và hướng dẫn viết lời kể | `main` | 🟡 | 🟢 Done | 2026-11-18 |
| [EPIC-017E](completed/EPIC-017E_owner-review-and-calibration-on-propose.md) | Kiểm thử toàn bộ hệ thống trên `propose/` và trình owner duyệt trước khi hợp nhất | `main` | 🟡 | 🟢 Done | 2026-11-18 |
| [EPIC-017F](completed/EPIC-017F_migrate-amn8-amn13-and-retire-old-dirs.md) | Đổ dữ liệu `AMN-8`, `AMN-13` sang cấu trúc mới, cập nhật bộ hướng dẫn của trợ lý và xóa thư mục cũ | `main` | 🔴 | 🟢 Done | 2026-11-18 |

---

## 3. Log

- **2026-11-18:** Hoàn thành `EPIC-017F`: Đổ dữ liệu hai ngách đang sống (`AMN-8` và `AMN-13`) sang cấu trúc mới 3 quy trình × 8 tầng, hoàn thiện 4 tệp luật Tầng 0 (`rules/00..03`) cho mỗi ngách, chuẩn hóa cây video `southern-tour-scrolls-2026` và `gulf-of-tonkin-1964` (`long/{en,vi}`, `short/{en,vi}`, `TRACKING.md`, `DECISIONS.md`, `01`, `02`, `assets/`, `evidence/`), chuyển `propose/documentary-system/` thành thư mục chính thức [`Docs/Documentary-System/`](../../../Docs/Documentary-System/README.md), cập nhật các kỹ năng trong `.agents/skills/` (`produce-video`, `documentary-script-review`, `edit-narration`), lưu trữ quy trình cũ `Video-Workflow.md` và dọn dẹp sạch `propose/`. Kiểm tra toàn diện 732 tệp markdown đạt 0 broken links và pass toàn bộ quy chuẩn quản trị tài liệu. Chuẩn bị cho Adversarial QA Review độc lập (Subagent lượt 3).

- **2026-11-18:** Hoàn thành `EPIC-017E`: Owner đã chính thức phê duyệt bộ khung sạch `propose/documentary-system/` (*"Tiếp. xong thì để section khác review"*). Kích hoạt thực thi `EPIC-017F` (Di chuyển `AMN-8`, `AMN-13`, đồng bộ bộ kỹ năng trợ lý và dọn dẹp thư mục cũ).

- **2026-11-18:** Thẩm định phản biện độc lập (Adversarial QA Review lượt 2) trên `EPIC-017C`, `EPIC-017D` và toàn bộ hệ thống `propose/documentary-system/`. Phát hiện 9 khuyết tật (`DEF-11` đến `DEF-19`, gồm 1 Critical `DEF-13`, 3 Major `DEF-11`, `DEF-12`, `DEF-14`, 5 Minor `DEF-15`..`DEF-19`). Đã xử lý triệt để 100% cả 9 lỗi: sửa 8 liên kết tương đối 5 cấp, thêm bảng Trade-off vào `01_EDITORIAL_DIRECTION.template.md`, bổ sung Mục 5 (Chữ ký duyệt 🔴 HG-2 của Owner) vào `07_REVIEW_REPORT.template.md`, đưa Cổng QG-3 / 🔴 HG-1 vào ma trận biến thể của `TRACKING.template.md`, gỡ bỏ hồ sơ ảo thư viện ảnh ở `WORKFLOW_08`, phân định ngôn ngữ trong Defect Log `07`, bọc bảo vệ các thuật ngữ và sửa tiêu đề tôn chỉ ngách theo luật Two-layer, chuẩn hóa liên kết template P2, và bổ sung cổng kiểm định vào header của `Publish-Pack.template.md`. Đạt 🟢 **PASS** Cổng `QG-7`.
- **2026-11-18:** Hoàn thành `EPIC-017D`: Xây dựng toàn bộ Quy trình 3 (Sản xuất & Kiểm định) gồm 2 tệp quy trình chuẩn 9 mục (`WORKFLOW_07_EDITORIAL_REVIEW.md` với 5 vai phản biện độc lập, cấu trúc bảng lỗi 6 trường kèm Trade-off và chuẩn bị phê duyệt 🔴 HG-2; `WORKFLOW_08_PRODUCTION_VALIDATION.md` với quy trình hiện thực hóa kỹ thuật, dựng `vidkit`, đóng gói `publish/` và checklist kiểm định 9 mục trên điện thoại thật xuất `08_FINAL_QC.md` trình Owner duyệt 🔴 HG-3), cùng cẩm nang chuyên sâu `GUIDE_VOICEOVER_WRITING.md` (7 kỹ thuật viết cho đôi tai, chuẩn WPM quốc tế, ký hiệu chỉ đạo diễn xuất giọng đọc). Sẵn sàng chuyển sang `EPIC-017E` (Kiểm thử toàn diện trên propose và trình Owner duyệt).

- **2026-11-18:** Hoàn thành `EPIC-017C`: Xây dựng toàn bộ Quy trình 1 (Nội dung & Chứng cứ) gồm 2 tệp quy trình chuẩn 9 mục (`WORKFLOW_01_EDITORIAL_DIRECTION.md` với 7 câu hỏi chọn đề tài, phân tích trade-off và lưỡi dao biên tập; `WORKFLOW_02_RESEARCH_AND_EVIDENCE.md` với phân tầng 4 cấp độ `F/I/H/U`, lưu trữ `evidence/`, rà soát bản quyền tự động (PD/CC0) và cảnh báo đỏ cần duyệt (D-113) và nguyên tắc đóng băng cấp độ), cùng cẩm nang chuyên sâu `GUIDE_EVIDENCE_AUDITING.md` (Thang 4 tầng nhận thức luận, bảng ánh xạ ngữ khí kịch bản chống lạm phát sự thật, đạo đức trích dẫn). Sẵn sàng chuyển sang `EPIC-017D`.
- **2026-11-18:** Thẩm định phản biện độc lập (Adversarial QA Review) trên `EPIC-017A` & `EPIC-017B`. Phát hiện 10 khuyết tật (`DEF-01` đến `DEF-10`). Đã xử lý triệt để toàn bộ 10 lỗi: chuyển `08_FINAL_QC` sang `_lang-template`, mở rộng `Results` theo dõi 4 biến thể, đưa cơ chế reset cổng vào `TRACKING`, đặt `QG-7` trước 🔴 `HG-2`, khôi phục 10 trường Storyboard và 4 lớp âm thanh, tối ưu hóa an toàn mã hóa UTF-8 / JSON / copytree cho CLI scripts, tổng quát hóa phi cổ vật cho toàn bộ thể loại phim tài liệu, sửa sạch liên kết markdown hỏng (636 tệp markdown pass 100%). Commit `58ff2301`.
- **2026-11-18:** Hoàn thành `EPIC-017B`: Xây dựng toàn bộ Quy trình 2 (Đạo diễn & Sáng tác) gồm 4 tệp quy trình chuẩn 9 mục (`WORKFLOW_03` đến `WORKFLOW_06`), 2 Cổng cứng của Owner (🔴 HG-1 và 🔴 HG-2), kỹ thuật viết kịch bản 3 lượt (Pass A/B/C), chuẩn WPM, và 2 cẩm nang chuyên sâu (`GUIDE_DOCUMENTARY_DIRECTING.md` với 7 nguyên tắc vàng chống công thức hóa và `GUIDE_VISUAL_STORYTELLING.md`). Sẵn sàng trình Owner duyệt trước khi bắt đầu `EPIC-017C`.
- **2026-11-18:** Hoàn thành `EPIC-017A`: Xây dựng toàn bộ khung thư mục `propose/documentary-system/`, quy chuẩn 9 cổng kiểm định `QG-0`..`QG-8`, bộ 14 mẫu hồ sơ bàn giao, 4 mẫu luật ngách, cây mẫu video `_video-template/` và 2 kịch bản khởi tạo tự động `init_video.py` và `init_niche.py`. Kiểm thử tự động và `check_docs.py` đã vượt qua 100%. Sẵn sàng trình Owner duyệt trước khi bắt đầu `EPIC-017B`.

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-11-18 | Scaffold | Ghi nhận [D-141](../../../Docs/Decisions/D-141_three-process-8-layer-documentary-system.md), khởi tạo `EPIC-017` và 6 task con (`EPIC-017A` đến `EPIC-017F`). |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| Owner duyệt bộ khung hoàn chỉnh trên `propose/documentary-system/` trước khi chuyển đổi ngách thật | EPIC-017F | Owner xem kết quả ở `EPIC-017E` và xác nhận cho phép gộp | 🟡 Open |
