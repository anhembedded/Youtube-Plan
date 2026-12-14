# EPIC-042 — `AMN-15`: Hệ sinh thái 3 Sản phẩm Hoàn chỉnh & Nâng cấp `Pilot 01` (`PRO-014..017`)

- **Status:** 🟡 In progress (`4/8` tasks done; `EPIC-042A`, `EPIC-042B`, `EPIC-042C`, `EPIC-042D` ✅ Done; `EPIC-042E`: Owner accepted art direction; Owner cho phép tiếp tục Pilot; còn hoàn thiện khung giấy, acting và tích hợp trước Human Gate)
- **Origin:** Owner trong chat `2026-12-05` (*"Okay, I want to kick off 4 proposal."*), chấp nhận [PRO-014](../../proposal/PRO-014.md), [PRO-015 v2.0](../../proposal/PRO-015.md), [PRO-016](../../proposal/PRO-016.md) và [PRO-017](../../proposal/PRO-017.md) tại [D-214](../../../Docs/Decisions/D-214_accept-pro014-to-pro017-amn15-complete-pilot01-ecosystem.md).
- **North star:** [Channel/README.md](../../../Docs/Niches/AMN-15_English-Learning-System/Channel/README.md) (`CH-1..CH-7`, `AX-1..AX-7`) và [pilot01-weekend-plans](../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/TRACKING.md).
- **Phases:** `Charter: skipped — PRO-014..017 & D-214 đã khóa phạm vi · Discover: skipped — AMN-15 Discover đã khóa ở D-204 · De-risk: dùng Pilot 01 đo KPI-7 vào Results.md · Decisions: D-214`
- **Tracking:** [TRACKING.md](TRACKING.md)
- **Decisions:** [D-214](../../../Docs/Decisions/D-214_accept-pro014-to-pro017-amn15-complete-pilot01-ecosystem.md)
- **Dependencies:** [EPIC-038B](../EPIC-038_derisk-english-learning-system/incomplete/EPIC-038B_pilot01-production-and-timebox.md) (giữ đồng bộ `Pilot 01`), [EPIC-040](../../epics/EPIC-040_vidkit-comic-module-and-character-bundles/README.md) (`vidkit.comic`), [EPIC-041](../../epics/EPIC-041_vidkit-timeline-json/README.md) (`vidkit.timeline`).

---

## 1. Decisions already made
1. [D-214](../../../Docs/Decisions/D-214_accept-pro014-to-pro017-amn15-complete-pilot01-ecosystem.md): Khởi động đồng bộ `PRO-014..017` theo lộ trình `10` bước (`PRO-015 v2.0` §6), tách `2` workstream kỹ thuật hội tụ về **Shared Presentation Design System** & **Pilot 01 Complete Release**, lấy `episode-learning.json` làm nguồn dữ liệu duy nhất cho cả `3` sản phẩm.

## 2. Goals — measurable
| Metric | Today (measured `2026-12-05`) | When the epic is done |
| :--- | :-: | :-: |
| Kiến trúc `2` Visual Modes + Shared Presentation System | Chưa khóa trong `Channel/README.md` | Đã khóa `Mode A`, `Mode B`, `Hybrid`, `8`-part Architecture & Design System |
| Bộ Reusable Templates (`TPL-01..08`, `BK-01..06`, `PL-01`) | `0/15` template hoàn chỉnh (`END-01` đang `TODO`) | `15/15` template chạy từ `episode-learning.json`, qua Owner visual sign-off |
| `PRO-014` Comic Motion (`DiagonalSplit` động + `4` manga FX) | `DiagonalSplitLayer` tĩnh; `SpeedLines` cơ bản | Chạy được trên `timeline.json`, `4` tầng test xanh |
| Bộ `3` sản phẩm cho `Pilot 01` (`Main Video + Booklet + Passive Listening`) | Mới có bản dựng 4 pha (`152s` / `162.93s`) | Cả `3` sản phẩm đạt QC, `HG-2`/`HG-3`, link GitHub Pages hoạt động, đo giờ `KPI-7` |

## 3. Child tasks, ordered by risk
| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-042A](completed/EPIC-042A_revise-channel-architecture-and-draft-design-system.md) | Khóa kiến trúc `Mode A/B/Hybrid` + `8` phần trong `Channel/README.md` & soạn *Shared Presentation Design System* (`Design` · Reasoning: `High`) | `D-214` | 🟡 | ✅ Done (`2026-12-05`) |
| [EPIC-042B](completed/EPIC-042B_design-episode-learning-contract-and-pro014-motion-spec.md) | Thiết kế hợp đồng `episode-learning.json` & SPEC `PRO-014` (`DiagonalSplit` động + `4` manga FX) (`Design` · Reasoning: `High`) | `D-214` | 🟡 | ✅ Done (`2026-12-05`) |
| [EPIC-042C](completed/EPIC-042C_static-screen-prototypes-and-owner-visual-signoff.md) | Dựng Static Screen Prototypes (`TPL-01..08`, `BK-01..06`, `PL-01`) & xin Owner Visual Sign-off (`Execution` · Reasoning: `Medium`) | [EPIC-042A](completed/EPIC-042A_revise-channel-architecture-and-draft-design-system.md) | 🔴 | ✅ Done (`2026-12-05`) |
| [EPIC-042D](completed/EPIC-042D_implement-pro014-comic-panel-grammar-in-vidkit.md) | Cài đặt `PRO-014` (`DiagonalSplit` động, `PanelExpansion`, `4` manga FX) vào `vidkit.comic` & `timeline.json` (`Execution` · Reasoning: `High`) | [EPIC-042B](completed/EPIC-042B_design-episode-learning-contract-and-pro014-motion-spec.md) | 🟡 | ✅ Done (`2026-12-05`) |
| [EPIC-042E](incomplete/EPIC-042E_implement-presentation-booklet-and-passive-listening-templates.md) | Xây code `TPL-01..08`, `BK-01..06` (`PNG/PDF`), `PL-01` & `Mode B Starter Pack` (`Gemma + Cap`) (`Execution` · Reasoning: `High`) | `EPIC-042B`, `EPIC-042C` | 🔴 | 🟡 In progress (`art direction accepted; audio previews ready, Human Gate pending`) |
| [EPIC-042F](incomplete/EPIC-042F_sync-pilot01-and-render-3-product-rough-cuts.md) | Đồng bộ `04/05/06/episode-learning.json/timeline.json` & dựng bản nháp `3` sản phẩm `Pilot 01` (`Execution` · Reasoning: `High`) | `EPIC-042D`, `EPIC-042E` | 🔴 | 🟡 In progress (`3` sản phẩm v2 đã dựng; chuẩn bị Director’s Cut opening) |
| [EPIC-042G](incomplete/EPIC-042G_review-qc-and-human-gates-for-pilot01.md) | Phản biện độc lập (`QG-7`, `QG-BK`, `QG-PL`), hoàn thiện `08_FINAL_QC` & trình Owner `HG-2`/`HG-3` (`Review` · Reasoning: `High`) | `EPIC-042F` | 🔴 | 🟡 In progress (`Round 2 PASS` kỹ thuật v2; chờ Director’s Cut có audio) |
| [EPIC-042H](incomplete/EPIC-042H_publish-booklet-library-and-log-kpi7.md) | Xuất bản thư viện GitHub Pages cho `Pilot 01`, cập nhật `Publish-Pack.md` & chốt giờ `KPI-7` (`Execution` · Reasoning: `Medium`) | `EPIC-042G` | 🟡 | 🔵 Planned (`Draft`) |

## 4. Phase exit criteria
| Phase | Required outcome | Evidence required to close |
| :--- | :--- | :--- |
| Design & Visual Sign-off (`A..C`) | Kiến trúc kênh + Design System + Static Prototypes được Owner duyệt | `Channel/README.md`, Design System doc, static PNGs + Owner approval |
| Engineering & Templates (`D..E`) | `vidkit.comic` + `TPL-01..08` + `BK-01..06` + `PL-01` + `Mode B Starter Pack` | Test suite xanh + render mẫu sạch từ `episode-learning.json` |
| Pilot 01 Release & Validation (`F..H`) | `3` sản phẩm `Pilot 01` đạt QC, ký `HG-2`/`HG-3`, Booklet live trên GitHub Pages, ghi `KPI-7` | File `.mkv`, `PDF/PNG`, `HTTP 200` URL, `08_FINAL_QC.md`, `Results.md` |

## 5. Out of scope
- Sản xuất Tập 2..8 trong `MVP 20` cụm (chỉ mở sau khi `Pilot 01` qua nghiệm thu và đo xong `KPI-7`).
- Đổi toàn bộ video cũ ở `AMN-8` / `AMN-13` sang hệ template của `AMN-15`.
- Giao diện edit kéo thả cho `vidkit`.

## Notes (newest first)
- **2026-12-05 (Review mới):** Owner duyệt art direction; E giữ artwork, tăng typography, sửa timing/speaker/asset guard/PDF và giao [ba preview có tiếng](../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/owner-review/epic042e/README.md). Rà độc lập đạt engineering handoff; E còn mở; Owner đã cho phép tiếp tục tích hợp Pilot với refinements.
- **2026-12-05 (Reopen `EPIC-042E`):** *Owner Review — EPIC-042E Engineering & Templates* ghi nhận kết quả smoke-test kỹ thuật nhưng **chưa duyệt nghiệm thu template sản xuất** (`Visual Regression` ở `TPL-02/05/06/08`, lỗi compositing `PL-01`, `Booklet` cần dùng `Complete Artwork` & `PNG`-in-`PDF`, cần `Production Asset Guard` + `6`-item Production Integration Spike trước `EPIC-042F`).
- **2026-12-05** — Hoàn tất `EPIC-042E` (`VK-172..174` trong `vidkit.niche` + `vidkit.project`, Chrome CLI + `PillowPdfBookletWriter`, `Mode B Starter Pack` verified, Independent Review `PASS`), hoàn tất Phase 2 (`D..E`) và mở khóa `EPIC-042F`.
- **2026-12-05** — Owner duyệt toàn bộ `15/15` static prototypes (`TPL-01..08`, `BK-01..06`, `PL-01`) ở `EPIC-042C` (`fe32b66d`); hoàn tất Phase 1 (`A..C`) và mở khóa `EPIC-042E`.
- **2026-12-05** — Khởi tạo `EPIC-042` từ [D-214](../../../Docs/Decisions/D-214_accept-pro014-to-pro017-amn15-complete-pilot01-ecosystem.md) (`EPIC-042A` và `EPIC-042B` sẵn sàng `Ready`).
