# EPIC-016 — Tracking

- **Epic:** [README](README.md)
- **Status:** 🟡 In progress
- **Target completion:** None — không có deadline ([Clarify §5.1](../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md), C4)
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)
Độ dài trong biểu đồ chỉ thể hiện thứ tự và phụ thuộc giữa các task, chưa phải ước lượng giờ (`TODO → Plan phase`). Ngày bắt đầu thật là ngày owner cho bắt đầu.

```mermaid
gantt
    title EPIC-016 - Tai cau truc vidkit - sua loi, thiet ke, toc do
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m
    todayMarker stroke-width:2px,stroke:#d33,opacity:0.6

    section Phases
    Soat xet va lap epic (D-134)             :done,    s1, 2026-11-17, 1d
    Owner cho bat dau                        :done,    s2, after s1, 1d

    section 1 Do va sua loi
    EPIC-016A Benchmark command and baseline :done,    a, after s2, 1d
    EPIC-016B Three defects and project check :done,    b, after s2, 1d

    section 2 Thiet ke
    EPIC-016C Commands with one wiring place :done,    c, after b, 1d
    EPIC-016D Scene file model               :done,    d, after c, 1d
    EPIC-016E Image patch type               :done,    e, after a, 1d
    EPIC-016F Parallel render in contracts   :done,    f, after e, 1d
    EPIC-016G Layer contract and strategies  :done,    g, after e, 1d
    EPIC-016L One build path                 :         l, after d, 1d
    EPIC-016M Line length limit              :         m, after l, 1d

    section 3 Toc do
    EPIC-016H Cache static content           :done,    h, after e, 1d
    EPIC-016I One reference sampler          :         i, after a, 1d
    EPIC-016J Draft render size              :         j, after c, 1d
    EPIC-016K Review in one decode pass      :         k, after a, 1d

    section 4 Dong
    EPIC-016N Closing benchmark and review   :         n, after f g h i j k m, 1d
    Exit check                               :milestone, m1, after n, 0d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-016A](completed/EPIC-016A_benchmark-command-and-baseline.md) | Lệnh đo lặp lại được và mốc tốc độ trên máy owner | `main` | 🟢 | ✅ Done | 2026-11-18 |
| [EPIC-016B](completed/EPIC-016B_fix-three-defects-and-project-check.md) | Sửa ba lỗi và thêm phép kiểm dự án đã có | `main` | 🟢 | ✅ Done | 2026-11-18 |
| [EPIC-016C](completed/EPIC-016C_commands-with-one-wiring-place.md) | Lệnh là lớp nhận phụ thuộc; một nơi nối dây | `main` | 🟡 | ✅ Done | 2026-11-18 |
| [EPIC-016D](completed/EPIC-016D_scene-file-model-and-validation.md) | Tệp cảnh có mô hình có kiểu; tách bộ dựng hình và bộ lập tiếng | `main` | 🟡 | ✅ Done | 2026-11-18 |
| [EPIC-016E](completed/EPIC-016E_image-patch-type.md) | Kiểu mảnh ảnh thay thuộc tính riêng trên ảnh | `main` | 🔴 | ✅ Done | 2026-11-18 |
| [EPIC-016F](completed/EPIC-016F_parallel-render-inside-contracts.md) | Dựng song song trong hợp đồng, chuyển khung rẻ hơn | `main` | 🔴 | ✅ Done | 2026-11-19 |
| [EPIC-016G](completed/EPIC-016G_layer-contract-and-theme-strategies.md) | Hợp đồng `Layer` chặt; kiểu thẻ chọn ở nơi nối dây | `main` | 🟡 | ✅ Done | 2026-11-19 |
| [EPIC-016H](completed/EPIC-016H_cache-static-content.md) | Nội dung đứng yên chỉ vẽ một lần | `main` | 🟡 | ✅ Done | 2026-11-19 |
| [EPIC-016I](completed/EPIC-016I_one-reference-sampler.md) | Một hình chuẩn trên mọi máy; lấy mẫu rẻ hơn | `main` | 🔴 | ✅ Done | 2026-11-19 |
| [EPIC-016J](completed/EPIC-016J_draft-render-size.md) | Bản nháp dựng ở khổ nhỏ theo yêu cầu | `main` | 🟢 | ✅ Done | 2026-11-19 |
| [EPIC-016K](incomplete/EPIC-016K_review-in-one-decode-pass.md) | Hậu kiểm trong một đến hai lượt giải mã | `main` | 🟡 | 🔵 Planned | — |
| [EPIC-016L](incomplete/EPIC-016L_one-build-path.md) | Một đường dựng; bỏ mã không còn dùng | `main` | 🟡 | 🔵 Planned | — |
| [EPIC-016M](incomplete/EPIC-016M_line-length-limit.md) | Giới hạn độ dài dòng, có test giữ | `main` | 🟢 | 🔵 Planned | — |
| [EPIC-016N](incomplete/EPIC-016N_closing-benchmark-and-review.md) | Đo lại, rà soát độc lập, SAD 0.4, đóng epic | `main` | 🟢 | 🔵 Planned | — |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-11-19 | EPIC-016H | Hoàn thành đệm nội dung tĩnh, làm mờ theo vùng (`panel`, `MapJourney`), `Layer.static_spans` & `clear_cache()`, giảm `195.4 -> 71.4 ms/khung` (`VP-901`) và `173.8 -> 81.0 ms/khung` (`VP-001`), cập nhật docs & hoàn tất rà soát D-070. |
| 2026-11-19 | EPIC-016G | Hoàn thành `LayerKind` enum, `Layer.span: Span`, `Scene.placed_layers()`, `CanvasFactory` (xóa `PillowCanvas` khỏi `scene/`), chiến lược `CardStyle`/`CardPainter` chọn một lần ở `project` (`test_fake_card_style.py`), cập nhật docs & hoàn tất rà soát độc lập D-070. |
| 2026-11-19 | EPIC-016F | Hoàn thành cổng `PictureSharer`, `SharedMemoryPictureSharer` (0 biến toàn cục, 0 stdlib private `_mmap`), vòng đời cache `clear_cache` qua hợp đồng (0 reflection string), 0 nuốt lỗi, tối ưu `workers_for` CPU >= 85%, `FfmpegEncoder` đọc stderr đồng thời chống deadlock. Bốn tầng test và check_docs xanh 100%. |
| 2026-11-18 | EPIC-016B | Sửa xong ba lỗi PRB-1 (NameError _repo_root), PRB-2 (--accel tới mọi lệnh), PRB-3 (mức nhạc ngách), bắt lỗi đầu vào thân thiện (VK-42) và thêm test kiểm toàn bộ dự án produce/VP-* (CR-2). 3 test hồi quy trong KNOWN_DEFECTS. |
| 2026-11-18 | Start | Owner cho bắt đầu epic trong chat. Kích hoạt EPIC-016 và bắt đầu thực hiện EPIC-016A (lệnh đo lặp lại được và mốc tốc độ). |
| 2026-11-17 | Scaffold | Soát xét mã ở commit `70da5b4` ([bản soát xét](../../../tools/vidkit/docs/reviews/2026-11_design-and-performance.md): 17 vấn đề, số đo trên máy đám mây), ghi [D-134](../../../Docs/Decisions/D-134_vidkit-maintainer-and-refactor-epic.md), lập epic và 14 task con. Chưa sửa mã. |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| Owner cho bắt đầu epic | Mọi task | Owner đọc bản soát xét và epic, cho bắt đầu trong chat (2026-11-18) | 🟢 Resolved |
| Số đo trên máy owner (Ryzen 5 5600G, RTX 3060): owner chạy một lệnh và gửi kết quả | EPIC-016A, EPIC-016N | Owner chạy lệnh đo khi EPIC-016A giao | 🟡 Open |
| Owner xem khung so sánh và chọn đường lấy mẫu làm hình chuẩn | EPIC-016I | Đã chọn OPT-D (`CvCubicSampler`, D-146, 2026-11-19) | 🟢 Resolved |
| Các phiên làm video và EPIC-013H cùng sửa `tools/vidkit/` | Mọi task | Commit nhỏ, `git pull --rebase` trước khi đẩy; không đổi lệnh và tệp dự án hiện có | 🟡 Open |
