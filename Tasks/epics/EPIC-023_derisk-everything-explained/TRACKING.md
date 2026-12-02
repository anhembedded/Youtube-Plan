# EPIC-023 — Tracking

- **Epic:** [README](README.md)
- **Status:** 🟡 In progress — Theo [D-170](../../../Docs/Decisions/D-170_amn14-two-mode-editorial-and-know-understand-apply-clusters.md) (`2026-11-27`): lưu trữ bản hỗn hợp cũ (`01 v0.5`, `03/04/05 v0.3`), làm mới `01_EDITORIAL_DIRECTION.md` (`v0.6` — **Pilot 01 Cấp 1 `KNOW`**) & rà soát `02_SOURCE_DOSSIER.md` §1.1; sẵn sàng sang Tầng 3 `design-director-blueprint` cho Cấp 1.
- **Target completion:** None — không có deadline ([Clarify §5.1](../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md), C4)
- **Renders:** GitHub Markdown, VS Code Mermaid preview, or mermaid.live.

---

## 1. Schedule (Gantt)

```mermaid
gantt
    title EPIC-023 - De-risk AMN-14 Pilot 01 TOPIC-09
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m

    section De-risk
    D-158 Duyet Gate 2 va chon TOPIC-09     :done,    d1, 2026-11-26, 1d
    EPIC-023A Tang 1-2 Bien tap & Nguon     :done,    a, after d1, 1d
    EPIC-023B Tang 3-6 Dao dien & Storyboard:active,  b, after a, 2d
    EPIC-023C Tang 7-8 Dung & Do gio A33    :         c, after b, 2d
    Owner nghiem thu HG-3 & do A33          :milestone, m1, after c, 0d
```

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-023A](completed/EPIC-023A_pilot01-editorial-and-evidence.md) | Quy trình 1 (`QG-1`, `QG-2`): `01_EDITORIAL_DIRECTION.md` & `02_SOURCE_DOSSIER.md` | `main` | 🔴 | ✅ Done | 2026-11-26 |
| [EPIC-023B](incomplete/EPIC-023B_pilot01-blueprint-and-mechanism.md) | Quy trình 2 (`QG-3`..`QG-6`): Mechanism Modeling, kịch bản, storyboard | `main` | 🔴 | 🟡 In progress (`Ready`) | — |
| [EPIC-023C](incomplete/EPIC-023C_pilot01-production-and-timebox.md) | Quy trình 3 (`QG-7`..`QG-8`): Phản biện, dựng `vidkit` + `PRO-007`, đo `A33` | `main` | 🟡 | 🔵 Planned (`Draft`) | — |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-11-26 | Scaffold & `QG-1` | Mở `EPIC-023` ([D-158](../../../Docs/Decisions/D-158_amn14-gate2-pass-and-topic09-pilot.md)), khởi tạo `chay-ro-dai-xe-moi-2026` và lập `01_EDITORIAL_DIRECTION.md`. |
| 2026-11-26 | Đóng `EPIC-023A` (`QG-2`) | Thu thập & lưu cục bộ `12` nguồn (`SRC-486..497`), hoàn tất `02_SOURCE_DOSSIER.md` (`QG-2 PASS`), mở `EPIC-023B`. |
| 2026-11-26 | `EPIC-023B` Tầng 3 (`long/vi`) | Hoàn tất [long/03_DIRECTOR_BLUEPRINT.md](../../../Docs/Niches/AMN-14_Everything-Explained/Videos/chay-ro-dai-xe-moi-2026/long/03_DIRECTOR_BLUEPRINT.md) (`Profile B` + Mechanism Modeling `0 + 8` câu hỏi); dừng chờ Owner duyệt `🔴 HG-1`. |
| 2026-11-26 | `EPIC-023B` `🔴 HG-1` & `QG-4` (`long/vi`) | Owner duyệt `🔴 HG-1` ([SRC-505](../../../Docs/README.md#7-source-register)); hoàn tất [long/04_STORY_ARCHITECTURE.md](../../../Docs/Niches/AMN-14_Everything-Explained/Videos/chay-ro-dai-xe-moi-2026/long/04_STORY_ARCHITECTURE.md) (`5 SEQ`, `17 beats`, `540 s`, `QG-4 PASS`). |
| 2026-11-26 | `EPIC-023B` `QG-5` (`long/vi`) | Hoàn tất [long/vi/05_SCRIPT.md](../../../Docs/Niches/AMN-14_Everything-Explained/Videos/chay-ro-dai-xe-moi-2026/long/vi/05_SCRIPT.md) (`1.273` âm tiết, `0 REVIEW`) và [long/vi/05b_VOICE_PRODUCTION.md](../../../Docs/Niches/AMN-14_Everything-Explained/Videos/chay-ro-dai-xe-moi-2026/long/vi/05b_VOICE_PRODUCTION.md) (`QG-5 PASS`). |
| 2026-11-26 | Quay lui `QG-5 → QG-1 / HG-1` | Theo phản biện tái định hướng *Action-First* ([SRC-506](../../../Docs/README.md#7-source-register), `VD-09`), cập nhật `01_EDITORIAL_RULES.md` (`[ED-07]` + *Audience Task Fulfillment*), `01_EDITORIAL_DIRECTION.md` (`v0.5`), và `long/03_DIRECTOR_BLUEPRINT.md` (`v0.3`), dừng chờ duyệt lại `🔴 HG-1`. |
| 2026-11-26 | Tái xuất bản `HG-1`, `QG-4`, `QG-5` (`Action-First`) | Owner xác nhận ([SRC-507](../../../Docs/README.md#7-source-register), `VD-10`), cập nhật [long/04_STORY_ARCHITECTURE.md](../../../Docs/Niches/AMN-14_Everything-Explained/Videos/chay-ro-dai-xe-moi-2026/long/04_STORY_ARCHITECTURE.md) (`v0.3`, `17 beats = 540 s`), [long/vi/05_SCRIPT.md](../../../Docs/Niches/AMN-14_Everything-Explained/Videos/chay-ro-dai-xe-moi-2026/long/vi/05_SCRIPT.md) & [05b](../../../Docs/Niches/AMN-14_Everything-Explained/Videos/chay-ro-dai-xe-moi-2026/long/vi/05b_VOICE_PRODUCTION.md) (`v0.2`, `1.321` âm tiết, `0 REVIEW`, đạt *Audience Task Fulfillment*). |
| 2026-11-27 | Tái cấu trúc Cụm 3 cấp & Reset Pilot 01 Cấp 1 (`D-170`) | Theo `OWNER STRATEGIC REVIEW — AMN-14` ([SRC-510](../../../Docs/README.md#7-source-register)), lưu trữ bản hỗn hợp cũ (`01 v0.5`, `03/04/05/05b v0.3`) tại `archive/mixed-single-video-2026-11-26/`, khóa biên giới mẫu xe trong `02_SOURCE_DOSSIER.md` §1.1, lập mới `01_EDITORIAL_DIRECTION.md` `v0.6` (`Level 1 KNOW`) và mở lại `EPIC-023B` từ Tầng 3. |
| 2026-11-27 | `EPIC-023B` Tầng 3 (`long/vi` Cấp 1 `v0.4`) | Tinh chỉnh `01` `v0.6` & `02` Revalidated (`VD-14`: mô hình `MÁY · LỐP · PHANH`, tách làm ấm vs nổ quá lâu, gỡ `I-06` & đồng nhất lốp); hoàn tất [long/03_DIRECTOR_BLUEPRINT.md](../../../Docs/Niches/AMN-14_Everything-Explained/Videos/chay-ro-dai-xe-moi-2026/long/03_DIRECTOR_BLUEPRINT.md) `v0.4` trình Owner duyệt `🔴 HG-1`. |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| Nguồn sơ cấp chính hãng (sổ tay Honda/Yamaha/VinFast + FAA/MAHLE) lưu cục bộ cho `QG-2` | `EPIC-023A` | Đã lưu `SRC-486..497` (`< 50 MiB`) & khóa `02_SOURCE_DOSSIER.md` | 🟢 Closed |
| Duyệt `HG-1` (Tầng 3), thu giọng/quay Hybrid & tạo kênh `@ConMeoBietBoi` | `EPIC-023B`, `EPIC-023C` | Owner duyệt theo từng Human Gate (`C7`) | 🔵 Upcoming |

## Cập nhật Edutainment 2026-11-30
D-190 được Owner duyệt; TASK-022 đã rà đạt 01 v0.7 / 03 v0.5. HG-1 vẫn Pending, chưa mở QG-4. Không đổi các mốc hoàn thành lịch sử ở trên.

## Discovery-first 2026-11-30 (D-192)
TASK-023 đồng bộ toàn kênh, 01 v0.8 / 03 v0.6 đã rà. HG-1 vẫn Pending, không mở QG-4. Các mốc D-190/TASK-022 là lịch sử trước thay hướng kể.
