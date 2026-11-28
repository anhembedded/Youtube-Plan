# EPIC-023 — De-risk AMN-14: Kiểm giả định qua tập thử đầu tiên `TOPIC-09` (ConMeoBietBoi)

- **Status:** 🟡 In progress — Theo [D-170](../../../Docs/Decisions/D-170_amn14-two-mode-editorial-and-know-understand-apply-clusters.md) (`SRC-510`), `TOPIC-09` đã chuyển sang **Cụm 3 cấp (`KNOW → UNDERSTAND → APPLY`)**: đã hoàn tất tinh chỉnh `01_EDITORIAL_DIRECTION.md` `v0.6`, rà soát lại `02_SOURCE_DOSSIER.md` (`VD-14`) và lập mới `long/03_DIRECTOR_BLUEPRINT.md` `v0.4` **chờ Owner duyệt `🔴 HG-1`**.
- **Origin:** Owner, 2026-11-26: *"mo video ve chu de nay cho tui 'Tại sao xe mới mua lại cần chạy rô-đai?...'"* + chọn *"C"* ([D-158](../../../Docs/Decisions/D-158_amn14-gate2-pass-and-topic09-pilot.md), [SRC-483](../../../Docs/README.md#7-source-register))
- **North star:** [Discover AMN-14](../../../Docs/Niches/AMN-14_Everything-Explained/Research/Discover.md) · [Niche.md](../../../Docs/Niches/AMN-14_Everything-Explained/Niche.md) · [Tầng 0 (`rules/`)](../../../Docs/Niches/AMN-14_Everything-Explained/rules/00_PROJECT_CONSTITUTION.md)
- **Phases:** Charter: skipped — [D-157](../../../Docs/Decisions/D-157_open-amn14-everything-explained-discover.md) và [D-158](../../../Docs/Decisions/D-158_amn14-gate2-pass-and-topic09-pilot.md) đã đặt phạm vi · Discover: done (`EPIC-022`) · De-risk: written (tập thử `TOPIC-09` tại `Videos/chay-ro-dai-xe-moi-2026/`)
- **Tracking:** [TRACKING.md](TRACKING.md)
- **Decisions:** [D-157](../../../Docs/Decisions/D-157_open-amn14-everything-explained-discover.md), [D-158](../../../Docs/Decisions/D-158_amn14-gate2-pass-and-topic09-pilot.md)
- **Dependencies:** [EPIC-022](../EPIC-022_discover-everything-explained/README.md) (xong), [D-171](../../../Docs/Decisions/D-171_pro009-remotion-supplementary-motion-engine.md) (đồ họa động Remotion trong `vidkit`, thay [D-155](../../../Docs/Decisions/D-155_pro007-html5-svg-gsap-playwright-motion-overlay.md)), [D-158](../../../Docs/Decisions/D-158_amn14-gate2-pass-and-topic09-pilot.md) (ngoại lệ WIP tạm 3 ngách)

---

## 1. Decisions already made
1. Khóa 2 trụ cột khởi động `PIL-01` + `PIL-02`, tên kênh `ConMeoBietBoi`, tiếng Việt, trục `16:9` thời lượng tự nhiên theo nội dung ([D-163](../../../Docs/Decisions/D-163_remove-long-form-duration-cap-natural-runtime.md)) + Shorts `9:16` phân phối ở mọi cấp độ ([D-170](../../../Docs/Decisions/D-170_amn14-two-mode-editorial-and-know-understand-apply-clusters.md)), lộ mặt Hybrid, tông khám phá tò mò mức lớp 9 ([D-157](../../../Docs/Decisions/D-157_open-amn14-everything-explained-discover.md), `D-N01`, `D-N03`).
2. Tập thử Pilot 01 là **Cấp 1 (`KNOW`)** của cụm `TOPIC-09` (*Xe máy mới mua: 3 điều cần biết trong những km đầu*, [D-170](../../../Docs/Decisions/D-170_amn14-two-mode-editorial-and-know-understand-apply-clusters.md)); chỉ sản xuất Cấp 2 (`UNDERSTAND`) và Cấp 3 (`APPLY` từng mẫu xe ~4–5 phút) sau khi Pilot 01 hoàn tất `HG-3` và đo giờ thực tế.

## 2. Goals — measurable
| Metric | Today (2026-11-27) | When the epic is done |
| :--- | :-: | :-: |
| Giả định `A33..A37` có kết quả đo / kiểm chứng bước đầu | 0 / 5 | Đo xong `A33` (`KPI-7`), bước đầu `A34..A37` |
| Giờ làm thực tế Pilot 01 Cấp 1 (`16:9`, `KPI-7`, `A33`) | Unknown | Có số đo từng khâu so với phần phân bổ bền vững trong tổng `35 giờ/tuần` toàn các kênh (`C3`, `D-170`) |
| Pilot 01 Cấp 1 `chay-ro-dai-xe-moi-2026` qua đủ 8 tầng và 3 cổng `HG-1..HG-3` | Reset `v0.6` (`QG-1` / `QG-2` PASS) | Hoàn tất `HG-3` & sẵn sàng đăng trước khi nhân rộng Cấp 2 & Cấp 3 |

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
- Mở `PIL-03..PIL-05` trước khi ổn định `PIL-01` + `PIL-02`; sản xuất hàng loạt các tập đồng hành Cấp 2 (`UNDERSTAND`) và Cấp 3 (`APPLY` từng mẫu xe) trước khi hoàn tất & rút kinh nghiệm từ Pilot 01 Cấp 1 (`D-170`); chi tiền mua thiết bị quay mới hoặc tạo kênh/đăng công khai khi chưa qua phê duyệt riêng của owner (`C7`).

## Notes (newest first)
- **2026-11-27** — Cập nhật chiến lược theo `D-170` (`SRC-510`): lưu trữ bản hỗn hợp cũ (`01 v0.5`, `03/04/05/05b v0.3`), lập lộ trình cụm 3 cấp `KNOW → UNDERSTAND → APPLY`, và làm lại Pilot 01 (`Cấp 1 KNOW` `16:9`) trước khi nhân rộng.
- **2026-11-26** — Khởi tạo `EPIC-023` sau khi owner duyệt Gate 2 & chọn phương án `C` ([D-158](../../../Docs/Decisions/D-158_amn14-gate2-pass-and-topic09-pilot.md)); mở thư mục `chay-ro-dai-xe-moi-2026` và chạy `EPIC-023A` (`QG-1`).
