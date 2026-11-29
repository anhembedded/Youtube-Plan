# EPIC-032 — Tracking

- **Epic:** [README.md](README.md)
- **Status:** ✅ Done (2026-11-29 · `10/10` xong, verdict **`CONDITIONAL PASS`** — `68.0 s` slice đạt; **HOLD** khóa `CED-01 v1.0` và sản xuất toàn tập đến khi xong `S03` sau `429` & đủ `HG-2`).
- **Target completion:** Chưa cam kết; theo Clarify C2/C3 và PRO-012 §4, chưa có baseline effort.
- **Renders:** Mermaid CLI; biểu đồ dưới chỉ mô tả phụ thuộc, không phải lịch cam kết.

## 1. Schedule (Gantt)

**Quy ước:** 2026-11-29 là mốc vẽ sơ đồ. Mỗi thanh 1d là đơn vị bố trí, không phải ước lượng công sức/ngày thực hiện. Scope/A/B đã hoàn thành ngày 2026-11-29; phần còn lại vẫn là sơ đồ phụ thuộc chưa có ước lượng. Mốc policy là quyết định Q-040 hiện hữu, không phải human gate mới.

```mermaid
gantt
    title EPIC-032 - Dependency sketch only - no delivery estimate
    dateFormat YYYY-MM-DD
    axisFormat %d/%m
    todayMarker off
    section Scope
    Owner selects scope :milestone, done, scope, 2026-11-29, 0d
    Technical preview produced :milestone, done, preview, 2026-11-29, 0d
    section Audit and design
    EPIC-032A Audit :done, a, 2026-11-29, 1d
    EPIC-032B Integrity and profile :done, b, 2026-11-29, 1d
    Owner policy Q-040 :milestone, done, policy, after b, 0d
    EPIC-032C Asset method and playbook :done, c, 2026-11-29, 1d
    EPIC-032D Scene contract :done, d, 2026-11-29, 1d
    Design exit :milestone, done, p1, after d, 0d
    section One scene proof
    EPIC-032E Minimal capabilities :done, e, after p1, 1d
    EPIC-032F Layered scene :done, f, after e, 1d
    EPIC-032G Independent scene review :done, g, after f, 1d
    Scene proof exit :milestone, done, p2, after g, 0d
    section Integration and pilot
    EPIC-032H Workflow integration :done, h, after p2, 1d
    EPIC-032I Pilot through TASK-019 :done, i, after h, 1d
    EPIC-032J Readiness review :done, j, after i, 1d
    Pilot verdict :milestone, done, p3, after j, 0d
```

## 2. Task matrix

| Id | Task | Delivery location | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-032A](completed/EPIC-032A_audit-existing-system.md) | Audit cơ sở đã có và phần thiếu có bằng chứng | `main` — project documents/toolkit; no PR | 🟡 | ✅ Done (2026-11-29) |
| [EPIC-032B](completed/EPIC-032B_visual-integrity-and-profile-design.md) | Thiết kế phân loại minh họa và ràng buộc profile nhất quán | `main` — project documents/toolkit; no PR | 🔴 | ✅ Done (2026-11-29) |
| [EPIC-032C](completed/EPIC-032C_asset-method-and-playbook-design.md) | Phương pháp làm asset và playbook có thao tác, QA và fallback | `main` — project documents/toolkit; no PR | 🟡 | ✅ Done (2026-11-29) |
| [EPIC-032D](completed/EPIC-032D_asset-scene-contract-design.md) | Contract từ shot và layer plan đến cấu hình dựng hiện có | `main` — project documents/toolkit; no PR | 🔴 | ✅ Done (2026-11-29) |
| [EPIC-032E](completed/EPIC-032E_implement-required-capabilities.md) | Khả năng tối thiểu cho scene thử được xác minh | `main` — project documents/toolkit; no PR | 🔴 | ✅ Done (2026-11-29) |
| [EPIC-032F](completed/EPIC-032F_produce-one-layered-scene.md) | Một cảnh CED-01 nhiều layer 10–15 giây có âm thanh | `wip/amn13` — production artifacts | 🔴 | ✅ Done (2026-11-29) |
| [EPIC-032G](completed/EPIC-032G_review-scene-and-cost.md) | Scene thử có review độc lập và verdict về cách làm | `wip/amn13` — production artifacts | 🔴 | ✅ Done (2026-11-29 · PASS) |
| [EPIC-032H](completed/EPIC-032H_integrate-workflows-and-guidance.md) | Workflow và hướng dẫn thực thi dùng cùng phương pháp đã thử | `main` — project documents/toolkit; no PR | 🔴 | ✅ Done (2026-11-29 · PASS) |
| [EPIC-032I](completed/EPIC-032I_pilot-through-task019.md) | TASK-019 có mẫu chuẩn và moving preview 60–90 giây | `wip/amn13` — production artifacts | 🔴 | ✅ Done (2026-11-29 · `68s` + `4/5`, `S03` `429`) |
| [EPIC-032J](completed/EPIC-032J_review-production-readiness.md) | Verdict readiness có bằng chứng và giới hạn rõ | `wip/amn13` — production artifacts | 🟡 | ✅ Done (2026-11-29 · `CONDITIONAL PASS`) |

Commits/push chưa được yêu cầu trong lượt lập kế hoạch này. Khi thực hiện, theo D-173: global ở main, production trong worktree niche, không merge sản phẩm dở về main trừ Owner yêu cầu. Phối hợp cập nhật board với mốc đã kiểm; không tạo PR.

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-11-29 | VP-025_vi | Sample native 12s/24fps/288frames đã commit và push wip/amn13; review ba khung/config, chưa đạt final QC. |
| 2026-11-29 | D-182 / A / B | Scope accepted; audit và thiết kế được review độc lập Pass, Q-040 còn mở. |
| 2026-11-29 | Review kế hoạch | Kiểm riêng và Mermaid pass; review độc lập không còn finding. Guard toàn repo còn lỗi ngoài scope, ghi ở README §7. |
| 2026-11-29 | Scaffold | Tạo kế hoạch và 10 child Draft để Owner duyệt; chưa thực thi. |

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| Q-039 / PRO-012 | A–J | D-182 Owner duyệt OPT-B | Resolved |
| Q-040 / thiết kế B | C/D/H và enforce T8 | Owner duyệt gói A theo D-183 | Resolved |
| T8, fps và profile mapping | D–J | B đã có thiết kế cụ thể, Owner duyệt D-183; H sẽ đồng bộ | Đã duyệt; chưa enforce |
| Reference nghệ thuật, brief và ngữ liệu VI của pilot | C, D, F, I | A đối chiếu hai đề xuất đã nhận, xác định thiếu gì; không coi ảnh nhắc trong chat đã có file | Chưa audit |
| Bàn giao pipeline từ Owner theo D-181 | E, F, I | A/D ghi bằng chứng đầu vào (có thể SRC-523 nếu đủ), liệt kê chi tiết thiếu trước khi mở thực thi | Chưa audit |
| Gap engine | D–F | A xác nhận bridge/layer đã có; D khóa gap contract tối thiểu, E kiểm đường mới | Chưa design D |
| Chứng minh toàn tập | Ngoài epic | Sau verdict J mới lên kế hoạch | Deferred → Plan phase |

**Next:** Rà và review độc lập C/D; không mở production trước handoff D-181.

**Tái kiểm:** Bản pilot sau commit `86abd177` đã có S03. Đủ 5/5 mẫu theo TASK-019, còn điều kiện khóa chuẩn và HG-2. Xem [EPIC-032J §7](completed/EPIC-032J_review-production-readiness.md#7-kiểm-lại-sau-khi-bổ-sung-s03-2026-11-29).
