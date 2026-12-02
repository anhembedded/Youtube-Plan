# EPIC-037 — De-risk AMN-15: Spike giọng AI song ngữ (`S-1`) & Pilot 01 (`SL-04`)

- **Status:** 🟡 In progress — **Tạm giữ khóa sản xuất (`EPIC-037B` giữ Draft)** để cập nhật triết lý **`Meaning Through Experience` & `No Vietnamese Narration`** (`SL-04 v0.3`, owner chỉ đạo 2026-12-02) trên worktree `wip/amn15`
- **Origin:** Owner, 2026-12-02: *"Chốt AMN-15"* ([D-201](../../../Docs/Decisions/D-201_amn15-gate2-pass-sl04-narrow-derisk.md)) → cập nhật định hướng *No Vietnamese Narration* (2026-12-02)
- **North star:** [Niche.md](../../../Docs/Niches/AMN-15_English-Learning-System/Niche.md) · [Channel/README](../../../Docs/Niches/AMN-15_English-Learning-System/Channel/README.md) · [Discover của ngách](../../../Docs/Niches/AMN-15_English-Learning-System/Research/Discover.md) · [Ứng viên SL-04](../../../Docs/Niches/AMN-15_English-Learning-System/Research/Series-28-Day-Evaluation.md)
- **Phases:** Charter: skipped — [Clarify](../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md) và [D-201](../../../Docs/Decisions/D-201_amn15-gate2-pass-sl04-narrow-derisk.md) đã đặt phạm vi · Discover: done — [EPIC-036](../EPIC-036_discover-english-learning-system/README.md) · De-risk: active (`EPIC-037A..C`, khóa hẹp `1` spike giọng + `1` Pilot)
- **Tracking:** [TRACKING.md](TRACKING.md)
- **Decisions:** [D-201](../../../Docs/Decisions/D-201_amn15-gate2-pass-sl04-narrow-derisk.md) · [D-200](../../../Docs/Decisions/D-200_amn15-discover-scope-q047.md) · [D-199](../../../Docs/Decisions/D-199_open-amn15-english-learning-discover-and-raise-wip-cap.md)
- **Dependencies:** [EPIC-036](../EPIC-036_discover-english-learning-system/README.md) (Gate 2 PASS ở `D-201`)

---

## 1. Decisions already made
1. Gate 2 PASS có điều kiện theo `OPT-A` (`SL-04` người lớn/SV mất gốc), khóa bước 1 De-risk chỉ gồm `1` Spike kiểm giọng AI + *linguistic QA* (`S-1`, `A41`) và `1` tập Pilot đầu tiên đo `KPI-7` (`A43`), làm việc trên worktree riêng `wip/amn15` ([D-201](../../../Docs/Decisions/D-201_amn15-gate2-pass-sl04-narrow-derisk.md), [D-173](../../../Docs/Decisions/D-173_per-niche-git-worktree-production.md)).

## 2. Goals — measurable
| Metric | Today (2026-12-02) | When the epic is done |
| :--- | :-: | :-: |
| Kết quả kiểm chứng `A41` (độ tự nhiên giọng AI song ngữ + *linguistic QA*) | Chưa đo (`Open`) | Có mẫu audio thử `S-1` và kết luận nghe kiểm của owner |
| Số giờ sản xuất thực tế `1` tập Pilot (`A43`, `KPI-7`) | Chưa đo (`Open`) | Đo trọn khâu từ biên tập đến bản dựng `.mkv` |
| Chuẩn bị dữ liệu cho `MVP 20` cụm (`Learning Coverage Matrix` & thiết kế Pilot 01) | Chưa lập | Có `Learning Coverage Matrix` mẫu & Pilot 01 qua `HG-3` |
| Quyết định bước tiếp (mở `MVP 20` cụm hay tạm dừng 1 ngách khác để giữ `C3`) | Chưa trình | Owner quyết dựa trên số đo `A41`, `A43` |

## 3. Child tasks, ordered by risk
| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-037A](incomplete/EPIC-037A_voice-and-qa-spike.md) | Spike `S-1`: kiểm định giọng AI song ngữ (`A41`), lập quy trình *linguistic QA* (`R-44`), phác *Learning Coverage Matrix* `20` cụm & chọn đề tài Pilot 01 (`Research` · Reasoning: `High`) | `D-201` | 🔴 | 🟡 In progress (chờ owner nghe `S-1` & chốt `L1`) |
| [EPIC-037B](incomplete/EPIC-037B_pilot01-production-and-timebox.md) | Dựng Pilot 01 trên `wip/amn15` (`01..08`), đo giờ `KPI-7` (`A43`, `R-42`) và kiểm đối chiếu `SRC-228` (`A40`, `R-43`) (`Execution` · Reasoning: `High`) | `EPIC-037A` & owner duyệt `S-1` | 🔴 | 🔵 Planned (`Draft`) |
| [EPIC-037C](incomplete/EPIC-037C_pilot01-review-and-mvp-gate.md) | Nghiệm thu Pilot 01 (`HG-3`), test phản hồi người học thử (`A38`, `A39`) và rà tải `C3` để quyết mở `MVP 20` cụm hay lập kênh (`Review` · Reasoning: `High`) | `EPIC-037B` | 🟡 | 🔵 Planned (`Draft`) |

## 4. Phase exit criteria
| Phase | Required outcome | Evidence required to close |
| :--- | :--- | :--- |
| De-risk bước 1 (`AMN-15`) | Có kết luận thực nghiệm cho `A41` (giọng AI + *linguistic QA*) và `A43` (giờ làm `KPI-7` dưới trần `C3`), bản dựng Pilot 01 đạt kiểm tra `CR-7` / `SRC-228` và được owner xem xét cho quyết định mở `MVP 20` cụm hay dừng/chỉnh | Hồ sơ Spike `S-1`, bảng `KPI-7` thật của Pilot 01, bản dựng `.mkv` kiểm tra trên điện thoại, và quyết định tiếp theo của owner |

## 5. Out of scope
- Mở ngay chuỗi `MVP 20` cụm (`12–16` video), xây `Vocabulary Database` / phần mềm riêng, tạo kênh YouTube/Facebook công khai hoặc chi tiền mua công cụ mới trước khi xong `EPIC-037A/B` ([D-201](../../../Docs/Decisions/D-201_amn15-gate2-pass-sl04-narrow-derisk.md)).

## Notes (newest first)
- **2026-12-02** — Owner cập nhật triết lý cốt lõi **`Meaning Through Experience` & `No Vietnamese Narration`** (`SL-04 v0.3`) và giữ trạng thái chưa mở sản xuất: đã đồng bộ [Series-28-Day-Evaluation](../../../Docs/Niches/AMN-15_English-Learning-System/Research/Series-28-Day-Evaluation.md), [Discover](../../../Docs/Niches/AMN-15_English-Learning-System/Research/Discover.md), [Channel/README](../../../Docs/Niches/AMN-15_English-Learning-System/Channel/README.md), [S1_voice-and-linguistic-qa](../../../Docs/Niches/AMN-15_English-Learning-System/Research/S1_voice-and-linguistic-qa.md) và [Learning-Coverage-Matrix-MVP20](../../../Docs/Niches/AMN-15_English-Learning-System/Research/Learning-Coverage-Matrix-MVP20.md); khóa `EPIC-037B` chờ owner chốt rà `DA-7` quốc tế hay thử mẫu `Show, Don't Explain`.
- **2026-12-02** — Khởi chạy `EPIC-037A` trên `wip/amn15`: xong bản thảo `S-1` ([S1_voice-and-linguistic-qa.md](../../../Docs/Niches/AMN-15_English-Learning-System/Research/S1_voice-and-linguistic-qa.md)), *Learning Coverage Matrix* `MVP 20` & đề xuất Pilot 01 `L1` ([Learning-Coverage-Matrix-MVP20.md](../../../Docs/Niches/AMN-15_English-Learning-System/Research/Learning-Coverage-Matrix-MVP20.md)); `AC 2–3` hoàn thành, `AC 1` chờ owner tạo & nghe audio `S-1`.
- **2026-12-02** — Khởi tạo `EPIC-037` theo [D-201](../../../Docs/Decisions/D-201_amn15-gate2-pass-sl04-narrow-derisk.md) (`Gate 2 PASS` có điều kiện `OPT-A`); chuẩn bị mở worktree `wip/amn15` ([D-173](../../../Docs/Decisions/D-173_per-niche-git-worktree-production.md)).
