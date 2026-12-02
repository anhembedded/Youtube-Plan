# EPIC-035 — Tracking

- **Epic:** [README](README.md)
- **Status:** ✅ Done (2026-12-02)
- **Target completion:** None — no deadline (Clarify C4).
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)

Các bar là ngày dự kiến, chạy một chuỗi; thứ tự E đến R do EPIC-035B chốt và có thể đổi.

```mermaid
gantt
    title EPIC-035 - vidkit AI-first
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m
    todayMarker stroke-width:2px,stroke:#d33,opacity:0.6

    section Phases
    Lap epic                                :done, s1, 2026-12-02, 1d

    section Design
    EPIC-035U Spike y dinh truoc va sau      :done, u, 2026-12-02, 1d
    EPIC-035A Triet ly AI-first va module intent:done, a, after u, 1d
    EPIC-035B Thiet ke 14 kha nang              :done, b, after a, 1d
    EPIC-035C Ra doc lap thiet ke               :done, c, after b, 1d

    section Work
    EPIC-035D Module intent va luat AI-first    :done, d, after c, 1d
    EPIC-035E Kieu vao ra va keyframe moi lop   :done, e, after d, 1d
    EPIC-035F Mask va blend                     :done, f, after e, 2d
    EPIC-035G Tong mau cua ngach                :done, g, after f, 2d
    EPIC-035H Motion blur                       :done, h, after g, 2d
    EPIC-035I Hoat hoa chu                      :done, i, after h, 2d
    EPIC-035J Hinh ve neo hien vat              :done, j, after i, 2d
    EPIC-035K 2.5D parallax                     :done, k, after j, 3d
    EPIC-035L Am thanh dong                     :done, l, after k, 2d
    EPIC-035M Footage chong rung, toc do        :done, m, after l, 2d
    EPIC-035N Mau canh co tham so               :done, n, after m, 3d
    EPIC-035O Hai dinh dang                     :done, o, after n, 3d
    EPIC-035P video-motion                      :done, p, after o, 2d
    EPIC-035Q Chuyen canh co ten                :done, q, after p, 1d
    EPIC-035R Component Remotion chung          :done, r, after q, 2d

    section Close
    EPIC-035S Huong dan va quy trinh            :done, s, after r, 2d
    EPIC-035T Ra doc lap D den S                :done, t, after s, 1d
    Dong epic                               :milestone, m1, after t, 0d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-035U](completed/EPIC-035U_spike-intent-rewrite.md) | Spike y dinh truoc va sau | `main` / không PR | 🔴 | ✅ Done | 2026-12-02 |
| [EPIC-035A](completed/EPIC-035A_ai-first-philosophy-and-intent-module.md) | Triet ly AI-first va module intent | `main` / không PR | 🔴 | ✅ Done | 2026-12-02 |
| [EPIC-035B](completed/EPIC-035B_design-fourteen-capabilities.md) | Thiet ke 14 kha nang | `main` / không PR | 🔴 | ✅ Done | 2026-12-02 |
| [EPIC-035C](completed/EPIC-035C_review-design.md) | Ra doc lap thiet ke | `main` / không PR | 🟡 | ✅ Done | 2026-12-02 |
| [EPIC-035D](completed/EPIC-035D_intent-module-and-ai-first-rules.md) | Module intent va luat AI-first | `main` / không PR | 🔴 | ✅ Done | 2026-12-02 |
| [EPIC-035E](completed/EPIC-035E_animation-for-every-layer.md) | Kieu vao ra va keyframe moi lop | `main` / không PR | 🔴 | ✅ Done | 2026-12-02 |
| [EPIC-035F](completed/EPIC-035F_masks-and-blend.md) | Mask va blend | `main` / không PR | 🟡 | ✅ Done | 2026-12-02 |
| [EPIC-035G](completed/EPIC-035G_niche-look.md) | Tong mau cua ngach | `main` / không PR | 🟡 | ✅ Done | 2026-12-02 |
| [EPIC-035H](completed/EPIC-035H_motion-blur.md) | Motion blur | `main` / không PR | 🟡 | ✅ Done | 2026-12-02 |
| [EPIC-035I](completed/EPIC-035I_text-animation.md) | Hoat hoa chu | `main` / không PR | 🟡 | ✅ Done | 2026-12-02 |
| [EPIC-035J](completed/EPIC-035J_anchored-shapes.md) | Hinh ve neo hien vat | `main` / không PR | 🟢 | ✅ Done | 2026-12-02 |
| [EPIC-035K](completed/EPIC-035K_parallax-depth.md) | 2.5D parallax | `main` / không PR | 🟡 | ✅ Done | 2026-12-02 |
| [EPIC-035L](completed/EPIC-035L_dynamic-audio.md) | Am thanh dong | `main` / không PR | 🟡 | ✅ Done | 2026-12-02 |
| [EPIC-035M](completed/EPIC-035M_footage-speed-and-stabilize.md) | Footage chong rung, toc do | `main` / không PR | 🟢 | ✅ Done | 2026-12-02 |
| [EPIC-035N](completed/EPIC-035N_scene-templates.md) | Mau canh co tham so | `main` / không PR | 🟡 | ✅ Done | 2026-12-02 |
| [EPIC-035O](completed/EPIC-035O_two-formats.md) | Hai dinh dang | `main` / không PR | 🟡 | ✅ Done | 2026-12-02 |
| [EPIC-035P](completed/EPIC-035P_video-motion-report.md) | video-motion | `main` / không PR | 🟢 | ✅ Done | 2026-12-02 |
| [EPIC-035Q](completed/EPIC-035Q_named-transitions.md) | Chuyen canh co ten | `main` / không PR | 🟢 | ✅ Done | 2026-12-02 |
| [EPIC-035R](completed/EPIC-035R_shared-remotion-components.md) | Component Remotion chung | `main` / không PR | 🟡 | ✅ Done | 2026-12-02 |
| [EPIC-035S](completed/EPIC-035S_guides-and-workflows.md) | Huong dan va quy trinh | `main` / không PR | 🟢 | ✅ Done | 2026-12-02 |
| [EPIC-035T](completed/EPIC-035T_review-d-to-s.md) | Ra doc lap D den S | `main` / không PR | 🟡 | ✅ Done | 2026-12-02 |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-12-02 | Scaffold | Owner duyệt phạm vi 14 khả năng (SRC-533) và hướng AI-first; lập epic 20 task: A, B thiết kế, C rà, D nền `intent`, E đến R 14 khả năng, S hướng dẫn, T rà. |
| 2026-12-02 | EPIC-035U | Spike: SC-3 của `VP-021_en` viết bằng ý định, 12/12 khung `diff` 0, 487 → 75 dòng; owner yêu cầu trước khi thiết kế. |
| 2026-12-02 | EPIC-035A | Xong thiết kế triết lý AI-first & module `intent` (`D-196`), nháp quy tắc mã §10, cập nhật `SAD.md`, mở `Q-046` chờ owner duyệt. |
| 2026-12-02 | EPIC-035B | Xong thiết kế 14 khả năng (`D-197`), đo chi phí 1080p, thêm `VK-113..127` (`S`), điền DoR `D..R`. Kế tiếp: `EPIC-035C`. |
| 2026-12-02 | EPIC-035C | Rà độc lập Vòng 1 `FAIL` (5 Chặn, 8 Lớn, 4 Nhỏ — đã sửa hết) → Vòng 2 `PASS`. Chờ owner duyệt `Q-046` để mở `EPIC-035D`. |
| 2026-12-02 | EPIC-035D | Cài xong `vidkit.intent` (`VK-113`), `VidkitError.pointer`, `test_ai_first_capabilities.py`, nối `video-frame --info --json`. Kế tiếp: `EPIC-035E`. |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| bản ghi của A và B đạt rà | D đến S | EPIC-035C | ✅ Closed (2026-12-02) |
| Quy tắc mã §10 AI-first (quy tắc mới) | D đến S | Owner duyệt nháp của A | 🟡 Open |
| Gói bên thứ ba (nếu thiết kế cần) | B, H, K, M | Owner (cần owner duyệt) | 🟡 Open |
| 2026-12-02 | EPIC-035T | Hoàn tất rà độc lập và đo `VP-021_en` (`651 → 90,6` dòng/phút, `-86,1%`). Đóng `EPIC-035` (`21/21`). |
