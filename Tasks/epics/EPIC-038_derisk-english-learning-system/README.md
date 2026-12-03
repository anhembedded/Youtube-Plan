# EPIC-038 — De-risk AMN-15: Spike giọng EN (`S-1`), Spike Animation `CVLS` `15–20s` (`S-2`) & Pilot 01 (`SL-04`)

- **Status:** 🟡 In progress — đã lưu [Creative Vision](../../../Docs/Niches/AMN-15_English-Learning-System/Research/Creative-Vision-and-Animation-Direction.md), [CVLS `v0.1`](../../../Docs/Niches/AMN-15_English-Learning-System/Research/Comic-Visual-Language-System_CVLS.md) và mở **Spike `S-2` (`15–20s` `Gemma × Cap`)** theo [D-206](../../../Docs/Decisions/D-206_amn15-cvls-and-15s-remotion-spike.md); **giữ khóa sản xuất Pilot dài (`EPIC-038B` giữ Draft)** cho tới khi nghiệm thu `S-2`
- **Origin:** Owner, 2026-12-02: *"Chốt AMN-15"* ([D-204](../../../Docs/Decisions/D-204_amn15-gate2-pass-sl04-narrow-derisk.md)) → cập nhật *No Vietnamese Narration* (2026-12-02) → chọn *"Lam B nhé"* ngày `2026-12-03` ([D-206](../../../Docs/Decisions/D-206_amn15-cvls-and-15s-remotion-spike.md), [SRC-549](../../../Docs/README.md#7-source-register))
- **North star:** [Niche.md](../../../Docs/Niches/AMN-15_English-Learning-System/Niche.md) · [Creative Vision](../../../Docs/Niches/AMN-15_English-Learning-System/Research/Creative-Vision-and-Animation-Direction.md) · [CVLS `v0.1`](../../../Docs/Niches/AMN-15_English-Learning-System/Research/Comic-Visual-Language-System_CVLS.md) · [Channel/README](../../../Docs/Niches/AMN-15_English-Learning-System/Channel/README.md) · [Discover của ngách](../../../Docs/Niches/AMN-15_English-Learning-System/Research/Discover.md) · [Ứng viên SL-04](../../../Docs/Niches/AMN-15_English-Learning-System/Research/Series-28-Day-Evaluation.md)
- **Phases:** Charter: skipped — [Clarify](../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md), [D-204](../../../Docs/Decisions/D-204_amn15-gate2-pass-sl04-narrow-derisk.md) và [D-206](../../../Docs/Decisions/D-206_amn15-cvls-and-15s-remotion-spike.md) đã đặt phạm vi · Discover: done — [EPIC-037](../EPIC-037_discover-english-learning-system/README.md) · De-risk: active — [S-1 giọng & QA](../../../Docs/Niches/AMN-15_English-Learning-System/Research/S1_voice-and-linguistic-qa.md) + [S-2 CVLS `15–20s`](../../../Docs/Niches/AMN-15_English-Learning-System/Research/S2_cvls-coffee-spill-spike.md) trước Pilot 01
- **Tracking:** [TRACKING.md](TRACKING.md)
- **Decisions:** [D-207](../../../Docs/Decisions/D-207_vidkit-comic-module-and-character-bundles.md) · [D-206](../../../Docs/Decisions/D-206_amn15-cvls-and-15s-remotion-spike.md) · [D-204](../../../Docs/Decisions/D-204_amn15-gate2-pass-sl04-narrow-derisk.md) · [D-203](../../../Docs/Decisions/D-203_amn15-discover-scope-q050.md) · [D-202](../../../Docs/Decisions/D-202_open-amn15-english-learning-discover-and-raise-wip-cap.md)
- **Dependencies:** [EPIC-037](../EPIC-037_discover-english-learning-system/README.md) (Gate 2 PASS ở `D-204`), [EPIC-040](../EPIC-040_vidkit-comic-module-and-character-bundles/README.md) (Đợt 1 `vidkit.comic` & gói `gemma/cap` cho `EPIC-038E`)

---

## 1. Decisions already made
1. Gate 2 PASS có điều kiện theo `OPT-A` (`SL-04` người lớn/SV mất gốc, `No Vietnamese Narration`); bước đầu khóa hẹp trước khi mở chuỗi `MVP 20` cụm ([D-204](../../../Docs/Decisions/D-204_amn15-gate2-pass-sl04-narrow-derisk.md)).
2. Lưu [CVLS `v0.1`](../../../Docs/Niches/AMN-15_English-Learning-System/Research/Comic-Visual-Language-System_CVLS.md) sạch bản quyền (`C1`) kèm `3` rào chắn (*Tách nhịp Nghe – Nhìn*, *Giải phẫu người lớn `7.25–7.75H` không chibi*, *Nguyên bản*) và mở **Spike `S-2` (`15–20s` `Gemma × Cap`)** (`EPIC-038D → EPIC-038E`) để đo chất lượng mắt nhìn, độ hiểu `A38` và giờ làm `KPI-7` (`A43`) trước khi mở Pilot 01 dài (`EPIC-038B`) ([D-206](../../../Docs/Decisions/D-206_amn15-cvls-and-15s-remotion-spike.md)).

## 2. Goals — measurable
| Metric | Today (2026-12-03) | When the epic is done |
| :--- | :-: | :-: |
| Kết quả kiểm chứng `A41` (độ tự nhiên giọng AI tiếng Anh + *linguistic QA*) | Đã đạt `2` giọng `Jessica + Mark` (`S-1`) | Đủ giọng cho các nhân vật xuất hiện và kết luận nghe kiểm của owner |
| Kiểm chứng `CVLS` & độ hiểu `A38` trên lát cắt `15–20s` (`Spike S-2`) | Blueprint ready (`v0.1`) | Có bản dựng `.mkv` `15–20s` (`Gemma × Cap`) đạt `S2-Q1..Q4` |
| Số giờ sản xuất thực tế (`A43`, `KPI-7`) | Chưa đo (`Open`) | Có số giờ thật của `S-2` (`15–20s`) và Pilot 01 đối chiếu trần `C3` |
| Chuẩn bị dữ liệu cho `MVP 20` cụm & quyết định mở rộng | Đã phác ma trận `20` cụm | Owner quyết bước tiếp dựa trên số đo thực nghiệm `S-2` & Pilot 01 |

## 3. Child tasks, ordered by risk
| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-038A](incomplete/EPIC-038A_voice-and-qa-spike.md) | Spike `S-1`: kiểm định giọng EN (`A41`), lập quy trình *linguistic / experience QA* (`R-44`), phác *Learning Coverage Matrix* `20` cụm (`Research` · Reasoning: `High`) | `D-204` | 🔴 | 🟡 In progress (đã chốt `Jessica + Mark`; còn mở rộng `4` giọng sau `S-2`) |
| [EPIC-038D](incomplete/EPIC-038D_cvls-spike-assets-and-voice.md) | Chuẩn bị `8` asset tách nền `RGBA` khớp `BP-20`, bảng ghép tĩnh `4` khung & `2` lượt thoại ElevenLabs cho Spike `S-2` (`15–20s` `Gemma × Cap`) (`Execution` · Reasoning: `Medium`) | `D-206` | 🔴 | 🔵 Planned (`Ready`) |
| [EPIC-038E](incomplete/EPIC-038E_program-cvls-spike-and-evaluate.md) | Dựng video Spike `S-2` (`15–20s` bằng `vidkit.comic` Đợt 1), kiểm duyệt kỹ thuật & đo giờ `KPI-7` / `S2-Q1..Q4` (`Execution` · Reasoning: `High`) | `EPIC-038D`, `EPIC-040F` | 🔴 | 🔵 Planned (`Draft`) |
| [EPIC-038B](incomplete/EPIC-038B_pilot01-production-and-timebox.md) | Dựng trọn tập Pilot 01, đo giờ `KPI-7` (`A43`, `R-42`) và kiểm đối chiếu `SRC-228` (`A40`, `R-43`) (`Execution` · Reasoning: `High`) | `EPIC-038E` & owner nghiệm thu `S-2` | 🔴 | 🔵 Planned (`Draft`) |
| [EPIC-038C](incomplete/EPIC-038C_pilot01-review-and-mvp-gate.md) | Nghiệm thu Pilot 01 (`HG-3`), test phản hồi người học thử (`A38`, `A39`) và rà tải `C3` để quyết mở `MVP 20` cụm hay lập kênh (`Review` · Reasoning: `High`) | `EPIC-038B` | 🟡 | 🔵 Planned (`Draft`) |

## 4. Phase exit criteria
| Phase | Required outcome | Evidence required to close |
| :--- | :--- | :--- |
| De-risk bước 1a (`Spike S-1` + `Spike S-2`) | Xác nhận ngôn ngữ thị giác `CVLS` (`Level 3 trên hạ tầng Level 2`), độ hiểu không cần bản dịch (`A38`) và giờ làm thực tế của lát cắt `15–20s` (`A43`) trước khi đầu tư module/Pilot lớn | Hồ sơ `S-1`, bảng ghép tĩnh `4` khung, bản `.mkv` `15–20s` và bảng giờ thật tại `S2_cvls-coffee-spill-spike.md` §5 |
| De-risk bước 1b (`Pilot 01`) | Bản dựng Pilot 01 đạt kiểm tra `CR-7` / `SRC-228`, có bảng `KPI-7` trọn tập để owner quyết mở `MVP 20` cụm hay dừng/chỉnh | Bảng `KPI-7` thật của Pilot 01, bản dựng `.mkv` kiểm trên điện thoại và quyết định của owner |

## 5. Out of scope
- Mở ngay chuỗi `MVP 20` cụm (`12–16` video), xây trọn `10` phân hệ `CVLS` trước khi nghiệm thu `S-2`, tạo kênh YouTube/Facebook công khai hoặc chi tiền mua công cụ mới khi chưa có duyệt riêng của owner ([D-204](../../../Docs/Decisions/D-204_amn15-gate2-pass-sl04-narrow-derisk.md), [D-206](../../../Docs/Decisions/D-206_amn15-cvls-and-15s-remotion-spike.md)).

## Notes (newest first)
- **2026-12-03** — Owner phê duyệt *"Lam B nhé"* ([D-206](../../../Docs/Decisions/D-206_amn15-cvls-and-15s-remotion-spike.md), [SRC-549](../../../Docs/README.md#7-source-register)): lưu [Comic-Visual-Language-System_CVLS.md](../../../Docs/Niches/AMN-15_English-Learning-System/Research/Comic-Visual-Language-System_CVLS.md) + đặc tả [S2_cvls-coffee-spill-spike.md](../../../Docs/Niches/AMN-15_English-Learning-System/Research/S2_cvls-coffee-spill-spike.md), mở `EPIC-038D` (`Ready`) và `EPIC-038E` (`Draft`, chờ chốt kiến trúc module `comic` chuyên biệt); giữ `EPIC-038B` ở `Draft` sau `S-2`.
- **2026-12-03** — Lưu `Character Consistency Bible v1.1` + `AMN15_Character_Canon_v1.json` (`BP-20`), `8` bảng tham chiếu nhân vật `BP-21..BP-28` và [Creative Vision & Animation Direction](../../../Docs/Niches/AMN-15_English-Learning-System/Research/Creative-Vision-and-Animation-Direction.md) trên nhánh `main`.
- **2026-12-02** — Owner cập nhật triết lý cốt lõi **`Meaning Through Experience` & `No Vietnamese Narration`** (`SL-04 v0.3`) và chốt cặp giọng EN `Jessica + Mark` ở `S-1`.
- **2026-12-02** — Khởi tạo `EPIC-038` theo [D-204](../../../Docs/Decisions/D-204_amn15-gate2-pass-sl04-narrow-derisk.md).
