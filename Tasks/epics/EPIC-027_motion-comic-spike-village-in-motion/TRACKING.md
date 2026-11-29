# EPIC-027 — Tracking

- **Epic:** [README](README.md)
- **Status:** ✅ Done (`2026-11-29` — hoàn tất 5/5 task con `EPIC-027A..E`, chốt `D-175`)
- **Target completion:** None — no deadline (Clarify §5.1)
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)

```mermaid
gantt
    title EPIC-027 - AMN-13 VI Programmable Motion Comic Spike (SPIKE-01)
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m
    todayMarker stroke-width:2px,stroke:#d33,opacity:0.6

    section Phase 1 Design and Assets
    EPIC-027A Art Bible and vidkit check     :done,    a, 2026-11-29, 1d
    EPIC-027B Derive and normalize RGBA pack :done,    b, after a, 1d
    EPIC-027C Static composite Owner gate    :done,    c, after b, 1d
    Static Approval Gate                     :milestone, m1, after c, 0d

    section Phase 2 Code and Evaluation
    EPIC-027D Remotion 30s spike and audio   :done,    d, after m1, 1d
    EPIC-027E Criteria eval and Godot option :done,    e, after d, 1d
    Framework Decision Gate                  :milestone, m2, after e, 0d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-027A](completed/EPIC-027A_design-art-bible-and-vidkit-contract.md) | Kiểm `vidkit`, lập `Art Bible v0.1` & đặc tả asset `SPIKE-01` | `main` | 🟡 | ✅ Done | 2026-11-29 |
| [EPIC-027B](completed/EPIC-027B_generate-and-normalize-spike-assets.md) | Hoàn thiện bộ asset `RGBA` animation-ready & chuẩn hóa Python | `main` | 🔴 | ✅ Done | 2026-11-29 |
| [EPIC-027C](completed/EPIC-027C_static-composite-and-owner-gate.md) | Ghép cảnh tĩnh `0–30s` & trình Owner duyệt đồng bộ thị giác | `main` | 🟡 | ✅ Done | 2026-11-29 |
| [EPIC-027D](completed/EPIC-027D_program-remotion-spike-and-vidkit-render.md) | Lập trình Remotion `30s` `SPIKE-01` & xuất phim qua `vidkit` | `main` | 🔴 | ✅ Done | 2026-11-29 |
| [EPIC-027E](completed/EPIC-027E_evaluate-spike-and-godot-comparison.md) | Chấm 11 tiêu chí, đối chứng Godot (`v1` + `v2`) & Decision Record `D-175` | `main` | 🟡 | ✅ Done | 2026-11-29 |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-11-29 | `EPIC-027E` | ✅ Done: hoàn tất đối chứng Godot `4.7.2` `8–20s` (`v1` + `v2` rig 8 mảnh, `.avi` `23.89s`), Owner chốt **`OPT-A`** tại [D-175](../../../Docs/Decisions/D-175_amn13-vi-hybrid-vidkit-remotion-motion-comic.md), đóng toàn epic `EPIC-027`. |
| 2026-11-29 | `EPIC-027E` | 🟡 In progress: hoàn tất `04_SPIKE_EVALUATION.md` với đủ số đo thực & 3 phương án `OPT-A/B/C`; dừng chờ Owner xem `spike-01-village-in-motion.mp4` (`Tier C`). |
| 2026-11-29 | `EPIC-027D` | ✅ Done: cài `VillageMotionSpike.tsx` (`1.0.0`), dựng `VP-901_vi` (`30.00 s`, `1920×1080`, `24 fps`, `11.38 MiB`, `162.32 s` `h264_nvenc`), `video-review` / `typecheck` / `run_tests.py` PASS, mở khóa `EPIC-027E` `Ready`. |
| 2026-11-29 | `EPIC-027C` | ✅ Done: Owner duyệt `"OK"` 3 khung ghép tĩnh `static_01..03*.png`, mở khóa `EPIC-027D` `Ready`. |
| 2026-11-29 | `EPIC-027B` | ✅ Done: tiếp nhận thêm 4 sheet từ Owner (`seed_12..15`), tách Alpha sạch `17` asset + `assets_manifest.json`, mở `EPIC-027C` `Ready`. |
| 2026-11-29 | `EPIC-027B` | ⏸️ Blocked: đã tách Alpha xong `8` asset `RGBA` (`bg`, nhà, 2 nhân vật, cây dừa, khói, bụi, Jeep 3/4) + `assets_manifest.json` tạm; kẹt quota `generate_image` (`~4h59m`). |
| 2026-11-29 | `EPIC-027A` | ✅ Done: xác minh `24 fps` + `subtitles: false` + `voice_mean_db` trên `vidkit`, viết `01..03*.md`, mở `EPIC-027B` `Ready`. |
| 2026-11-29 | Scaffold | Khởi tạo `EPIC-027`, lưu 11 ảnh seed của Owner tại `Research/Spike-01_Village-in-Motion/assets/seed/`, mở `EPIC-027A` ở trạng thái `Ready`. |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| Kiểm hợp đồng `vidkit` (`fps`, `project.json` không thoại) & khóa `Art Bible v0.1` ở `EPIC-027A` | `EPIC-027B..E` | Đã hoàn tất `EPIC-027A` (`01..03*.md`) | ✅ Resolved |
| Owner duyệt đồng bộ thị giác tại cổng ghép tĩnh (`Static Composite Gate`) trước animation | `EPIC-027D` | Owner đã duyệt `"OK"` ngày `2026-11-29` | ✅ Resolved |
