# EPIC-040 — Tracking

- **Epic:** [README](README.md)
- **Status:** 🟡 In progress (`6/7` — `EPIC-040E` mở lại `2026-12-04` do chưa nối khóa JSON `vidkit.comic` vào `intent/` & `project/`) · phục vụ trực tiếp [EPIC-038B](../EPIC-038_derisk-english-learning-system/incomplete/EPIC-038B_pilot01-production-and-timebox.md)
- **Target completion:** None — không có deadline ([Clarify §5.1](../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md), C4)
- **Renders:** Bảng lịch trình Markdown bên dưới *(trình kiểm định Mermaid CLI `mmdc` không chạy được trên máy Windows hiện tại do chưa cài đặt `Node.js`/`npm`; hiển thị bằng bảng theo quy tắc kiểm định sơ đồ)*.

---

## 1. Schedule

| Hạng mục / Cổng | Phụ thuộc | Bắt đầu / Mốc | Trạng thái |
| :--- | :--- | :---: | :--- |
| `D-207` Duyệt kiến trúc `PA-1` (`vidkit.comic` + `Character Bundles`) | `D-206` | `2026-12-03` | ✅ Done |
| `EPIC-040A` Thiết kế `modules/comic.md`, `VK-156..161` & DoR `C..E` | `D-207` | `2026-12-03` | 🟢 Done |
| `EPIC-040B` Rà soát độc lập thiết kế `vidkit.comic` (`D-070`) | `EPIC-040A` | `2026-12-03` | 🟢 Done |
| `EPIC-040C` Cài đặt `panels/` & `layers/` tách lớp `MasterFrame` (`VK-156..157`) | `EPIC-040B`, `DATA_ALLOWLIST` | `2026-12-03` | 🟢 Done |
| `EPIC-040D` Cài đặt `speech/` & `fx/` (`Manpu` theo `U`) (`VK-158..159`) | `EPIC-040C` | `2026-12-03` | 🟢 Done |
| `EPIC-040E` Cài đặt `CharacterBundle`, `intent`/`qa` lint & gói `gemma/`, `cap/` (`VK-160..161`) | `EPIC-040D` | `2026-12-03` | 🟡 In progress *(reopened `2026-12-04`)* |
| `EPIC-040F` Rà soát độc lập mã Đợt 1 & bàn giao cho `EPIC-038E` | `EPIC-040C..E` | `2026-12-03` | 🔵 Ready |
| Cổng Owner nghiệm thu video `Spike S-2` (`15–20s`) & giờ `KPI-7` | `EPIC-040F` + `EPIC-038E` | Sau `038E` | ⏳ Milestone (Owner) |
| `EPIC-040G` Đợt 2: `4` gói nhân vật còn lại & hiệu ứng mở rộng | Cổng `S-2` | Sau cổng `S-2` | 🔵 Draft |

---

## 2. Task matrix

| Id | Task | Branch / PR | Risk | Status | Target / Merged |
| :--- | :--- | :--- | :-: | :--- | :--- |
| [EPIC-040A](completed/EPIC-040A_design-comic-module-and-character-bundles.md) | Thiết kế chi tiết `vidkit.comic`, `VK-156..161`, giản đồ `Character Bundle` & DoR `C..E` | `main` | 🔴 | 🟢 Done | `2026-12-03` |
| [EPIC-040B](completed/EPIC-040B_review-comic-module-design.md) | Rà soát độc lập thiết kế `modules/comic.md` (`D-070`) | `main` | 🟡 | 🟢 Done | `2026-12-03` |
| [EPIC-040C](completed/EPIC-040C_implement-panels-and-ground-line-scaler.md) | Cài đặt `impl/panels/` & `impl/layers/` tách lớp `MasterFrame` (`VK-156`, `VK-157`) | `main` | 🔴 | 🟢 Done | `2026-12-03` |
| [EPIC-040D](completed/EPIC-040D_implement-actor-manpu-and-speech-bubbles.md) | Cài đặt `impl/speech/` & `impl/fx/` cơ bản + `Manpu` (`VK-158`, `VK-159`) | `main` | 🔴 | 🟢 Done | `2026-12-03` |
| [EPIC-040E](incomplete/EPIC-040E_implement-signature-fx-lint-and-gemma-cap-bundles.md) | Nối `FileCharacterBundleSource`/`intent`/`qa`/`project` & tạo gói `gemma/`, `cap/` (`VK-160`, `VK-161`) | `main` | 🟡 | 🟡 In progress *(reopened `2026-12-04`)* | — |
| [EPIC-040F](completed/EPIC-040F_independent-review-wave1-and-handoff-s2.md) | Rà soát độc lập mã Đợt 1 (`C..E`), đo ms/khung & mở khóa `EPIC-038E` | `main` | 🟡 | 🔵 Planned (`Ready`) | — |
| [EPIC-040G](completed/EPIC-040G_wave2-remaining-character-bundles-and-extended-cvls.md) | Đợt 2: tạo `4` gói nhân vật còn lại (`rio, leo, archer, libby`) & preset mở rộng | `main` | 🟡 | 🔵 Planned (`Draft` — chờ cổng `S-2`) | — |

---

## 3. Log

| Date | Item | Event and outcome |
| :--- | :--- | :--- |
| 2026-12-03 | `EPIC-040A` | Chuyển `D-207` & `EPIC-040` sang Phương án A (*Master-Frame-First & Layer Decomposition*, `SRC-551`), hoàn tất `modules/comic.md` `v0.1`, điền DoR `C..E`, chuyển `EPIC-040B` sang `Ready`. |
| 2026-12-03 | Scaffold | Khởi tạo `EPIC-040` theo [D-207](../../../Docs/Decisions/D-207_vidkit-comic-module-and-character-bundles.md) ([SRC-550](../../../Docs/README.md#7-source-register)): tách `7` task con (`A` Thiết kế `Ready`, `B` Rà thiết kế, `C..E` Cài đặt Đợt 1, `F` Rà mã Đợt 1, `G` Đợt 2 sau cổng `S-2`). |

---

## 4. Blockers and dependencies

| Blocker or dependency | Tasks affected | Resolution / owner | Status |
| :--- | :--- | :--- | :--- |
| Hoàn tất thiết kế `EPIC-040A` và rà độc lập `EPIC-040B` | `EPIC-040C..E` | Thực thi tuần tự `EPIC-040A → EPIC-040B` | 🟡 Open |
| Kết quả nghiệm thu video `Spike S-2` (`EPIC-038E`) của owner | `EPIC-040G` (Đợt 2) | The owner sau khi xem bản dựng `S-2` và số đo `KPI-7` | 🟡 Open |
