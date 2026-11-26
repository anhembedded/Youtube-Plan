# EPIC-023 — De-risk AMN-14: Kiểm giả định qua tập thử đầu tiên `TOPIC-09` (ConMeoBietBoi)

- **Status:** 🟡 In progress — đã xong `EPIC-023A` (`QG-1 v0.5`, `QG-2`); `long/vi` đã hoàn tất tái cấu trúc *Action-First* qua `HG-1` (`v0.3`), `QG-4` (`v0.3`) và `QG-5` (`v0.2`), chuẩn bị sang Tầng 6 (`write-storyboard`)
- **Origin:** Owner, 2026-11-26: *"mo video ve chu de nay cho tui 'Tại sao xe mới mua lại cần chạy rô-đai?...'"* + chọn *"C"* ([D-158](../../../Docs/Decisions/D-158_amn14-gate2-pass-and-topic09-pilot.md), [SRC-483](../../../Docs/README.md#7-source-register))
- **North star:** [Discover AMN-14](../../../Docs/Niches/AMN-14_Everything-Explained/Research/Discover.md) · [Niche.md](../../../Docs/Niches/AMN-14_Everything-Explained/Niche.md) · [Tầng 0 (`rules/`)](../../../Docs/Niches/AMN-14_Everything-Explained/rules/00_PROJECT_CONSTITUTION.md)
- **Phases:** Charter: skipped — [D-157](../../../Docs/Decisions/D-157_open-amn14-everything-explained-discover.md) và [D-158](../../../Docs/Decisions/D-158_amn14-gate2-pass-and-topic09-pilot.md) đã đặt phạm vi · Discover: done (`EPIC-022`) · De-risk: written (tập thử `TOPIC-09` tại `Videos/chay-ro-dai-xe-moi-2026/`)
- **Tracking:** [TRACKING.md](TRACKING.md)
- **Decisions:** [D-157](../../../Docs/Decisions/D-157_open-amn14-everything-explained-discover.md), [D-158](../../../Docs/Decisions/D-158_amn14-gate2-pass-and-topic09-pilot.md)
- **Dependencies:** [EPIC-022](../EPIC-022_discover-everything-explained/README.md) (xong), [D-155](../../../Docs/Decisions/D-155_pro007-html5-svg-gsap-playwright-motion-overlay.md) (`PRO-007` đồ họa động), [D-158](../../../Docs/Decisions/D-158_amn14-gate2-pass-and-topic09-pilot.md) (ngoại lệ WIP tạm 3 ngách)

---

## 1. Decisions already made
1. Khóa 2 trụ cột khởi động `PIL-01` + `PIL-02`, tên kênh `ConMeoBietBoi`, tiếng Việt, trục `16:9` 8–12 phút + Shorts phễu, lộ mặt Hybrid, tông khám phá tò mò mức lớp 9 ([D-157](../../../Docs/Decisions/D-157_open-amn14-everything-explained-discover.md), `D-N01`, `D-N03`).
2. Tập thử đầu tiên là `TOPIC-09` (*chạy rô-đai xe mới*, [D-158](../../../Docs/Decisions/D-158_amn14-gate2-pass-and-topic09-pilot.md)).

## 2. Goals — measurable
| Metric | Today (2026-11-26) | When the epic is done |
| :--- | :-: | :-: |
| Giả định `A33..A37` có kết quả đo / kiểm chứng bước đầu | 0 / 5 | Đo xong `A33` (`KPI-7`), bước đầu `A34..A37` |
| Giờ làm thực tế 1 video `16:9` 8–12 phút + 1 Short phễu (`KPI-7`, `A33`) | Unknown | Có số đo từng khâu so với `14 giờ/tuần` (`C3`) |
| Tập thử `chay-ro-dai-xe-moi-2026` qua đủ 8 tầng và 3 cổng `HG-1..HG-3` | Khởi tạo (`QG-0`) | Hoàn tất `HG-3` & sẵn sàng đăng |

## 3. Child tasks, ordered by risk
| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-023A](completed/EPIC-023A_pilot01-editorial-and-evidence.md) | Quy trình 1 (`QG-1`, `QG-2`): Định hướng biên tập & Sổ bằng chứng `TOPIC-09` (`Research` · Reasoning: `High`) | `D-158` | 🔴 | ✅ Done (`2026-11-26`) |
| [EPIC-023B](incomplete/EPIC-023B_pilot01-blueprint-and-mechanism.md) | Quy trình 2 (`QG-3` / 🔴 `HG-1` → `QG-6`): Mechanism Modeling, cấu trúc, kịch bản, storyboard (`Design` · Reasoning: `High`) | `EPIC-023A` | 🔴 | 🟡 In progress (`Ready`) |
| [EPIC-023C](incomplete/EPIC-023C_pilot01-production-and-timebox.md) | Quy trình 3 (`QG-7` / 🔴 `HG-2` → `QG-8` / 🔴 `HG-3`): Phản biện 5 vai, dựng `vidkit` + `PRO-007`, đo giờ `A33` (`Execution` · Reasoning: `Medium`) | `EPIC-023B` | 🟡 | 🔵 Planned (`Draft`) |

## 4. Phase exit criteria
| Phase | Required outcome | Evidence required to close |
| :--- | :--- | :--- |
| De-risk tập thử 01 (`AMN-14`) | Tập `chay-ro-dai-xe-moi-2026` đạt `HG-3`, có số đo giờ làm thực tế (`KPI-7`, `A33`), số liệu thử nghiệm đầu tiên (`A34..A36`) và đánh giá lại trần WIP `C3` | `08_FINAL_QC.md`, `Results.md`, `Publish-Pack.md`, và quyết định tiếp tục/điều chỉnh của owner |

## 5. Out of scope
- Mở `PIL-03..PIL-05` trước khi ổn định `PIL-01` + `PIL-02`; chi tiền mua thiết bị quay mới hoặc tạo kênh/đăng công khai khi chưa qua phê duyệt riêng của owner (`C7`).

## Notes (newest first)
- **2026-11-26** — Khởi tạo `EPIC-023` sau khi owner duyệt Gate 2 & chọn phương án `C` ([D-158](../../../Docs/Decisions/D-158_amn14-gate2-pass-and-topic09-pilot.md)); mở thư mục `chay-ro-dai-xe-moi-2026` và chạy `EPIC-023A` (`QG-1`).
