# EPIC-036 — Discover ngách Hệ thống học tiếng Anh tự nhiên & lặp lại ngắt quãng (AMN-15)

- **Status:** ✅ Done (2026-12-02) — Discover mỏng xong; chờ owner duyệt Gate 2 ([Discover AMN-15 §8](../../../Docs/Niches/AMN-15_English-Learning-System/Research/Discover.md#8-conclusion-and-gate-2))
- **Origin:** Owner, 2026-12-02: *"Mở ngách 15, tăng số lượng ngách active cùng lúc lên +1"* kèm bản đề xuất kênh YouTube học tiếng Anh ([D-199](../../../Docs/Decisions/D-199_open-amn15-english-learning-discover-and-raise-wip-cap.md), [SRC-542](../../../Docs/README.md#7-source-register))
- **North star:** [Niche.md](../../../Docs/Niches/AMN-15_English-Learning-System/Niche.md) · [Discover của ngách](../../../Docs/Niches/AMN-15_English-Learning-System/Research/Discover.md) · [Niche-Criteria](../../../Docs/Project-Management/Initiation-phase/Discover/Frameworks/Niche-Criteria.md)
- **Phases:** Charter: skipped — [Clarify](../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md) và [D-199](../../../Docs/Decisions/D-199_open-amn15-english-learning-discover-and-raise-wip-cap.md) đã đặt phạm vi · Discover: written — [Discover của ngách](../../../Docs/Niches/AMN-15_English-Learning-System/Research/Discover.md) · De-risk: ngoài phạm vi epic (chỉ mở sau khi owner duyệt Gate 2)
- **Tracking:** [TRACKING.md](TRACKING.md)
- **Decisions:** [D-199](../../../Docs/Decisions/D-199_open-amn15-english-learning-discover-and-raise-wip-cap.md) · [D-200](../../../Docs/Decisions/D-200_amn15-discover-scope-q047.md)
- **Dependencies:** [D-015](../../../Docs/Decisions/D-015_operating-system-thin-discover-independent-review.md) (Discover mỏng), [D-199](../../../Docs/Decisions/D-199_open-amn15-english-learning-discover-and-raise-wip-cap.md) (nâng trần lên 4 ngách active), [D-200](../../../Docs/Decisions/D-200_amn15-discover-scope-q047.md) (chốt `Q-047`)

---

## 1. Decisions already made
1. Mở `AMN-15` vào Discover mỏng và tăng trần số ngách hoạt động đồng thời lên `+1` (`4` ngách: `AMN-8`, `AMN-13`, `AMN-14` ở De-risk + `AMN-15` ở Discover) ([D-199](../../../Docs/Decisions/D-199_open-amn15-english-learning-discover-and-raise-wip-cap.md)).
2. Chốt `Q-047`: ưu tiên `SL-04` (người lớn/SV học lại) + giữ THPT SGK ở phạm vi phụ; long-form chính (`4–6`/`8–10`/`12–15`p) + `Shorts` bổ trợ; giọng AI song ngữ kèm *linguistic QA* bắt buộc ([D-200](../../../Docs/Decisions/D-200_amn15-discover-scope-q047.md)).

## 2. Goals — measurable
| Metric | Today (2026-12-02) | When the epic is done |
| :--- | :-: | :-: |
| Mảng `DA-1` đến `DA-10` có kết luận từ nguồn đã đọc/đo hoặc lý do chuyển De-risk | 10 / 10 | 10 / 10 |
| Dòng `Niche-Criteria §5` (`Đối chiếu Clarify`) có câu trả lời, phase hoặc mâu thuẫn | Đủ mọi nhóm mã | Đủ mọi dòng |
| Rủi ro riêng của ngách (`R-n` ở `Approach §7`) và giả định (`A-n` ở `Docs/README.md §6`) | `6` rủi ro (`R-42..R-47`), `6` giả định (`A38..A43`) | Đủ mọi rủi ro & giả định phát hiện |
| Quyết định Gate 2 của owner (vào De-risk hẹp theo `SL-04`, hay giữ/bỏ) | Đã trình | Owner đã quyết |

## 3. Child tasks, ordered by risk
| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-036A](completed/EPIC-036A_research-areas.md) | Khảo sát 9 mảng bằng chứng `DA-1` đến `DA-9`, kiểm chính sách Made for Kids & Inauthentic Content, đo YouTube VN (`Research` · Reasoning: `High`) | `D-200` | 🔴 | ✅ Done (2026-12-02) |
| [EPIC-036B](completed/EPIC-036B_synthesis.md) | Tổng hợp `DA-10`, chấm 4 lớp `Niche-Criteria`, đối chiếu Clarify, rủi ro `R-42..R-47`, giả định `A38..A43` và đề xuất Gate 2 (`Research` · Reasoning: `High`) | `EPIC-036A` | 🟡 | ✅ Done (2026-12-02) |

## 4. Phase exit criteria
| Phase | Required outcome | Evidence required to close |
| :--- | :--- | :--- |
| Discover (Gate 2 của `AMN-15`) | 10 mảng `DA-1..DA-10` có nguồn đã đọc/đo lưu tại `Docs/Evidence/SRC-544.tsv`; 4 lớp `Niche-Criteria` đã chấm; đối chiếu Clarify, `R-42..R-47`, `A38..A43` đầy đủ; trình Gate 2 cho owner | [Discover của ngách](../../../Docs/Niches/AMN-15_English-Learning-System/Research/Discover.md) `v1.0`; chờ quyết định Gate 2 của owner |

## 5. Out of scope
- Tạo kênh YouTube/Facebook, thu/tạo giọng đọc, dựng video thử, xây `Vocabulary Database`, hoặc chi tiền trước khi owner duyệt Gate 2 ([D-199](../../../Docs/Decisions/D-199_open-amn15-english-learning-discover-and-raise-wip-cap.md)).

## Notes (newest first)
- **2026-12-02** — Hoàn tất `EPIC-036A` (`SRC-544.tsv`, `124` dòng YouTube VN) và `EPIC-036B` (`Discover.md v1.0`, `Niche.md v1.0`, `R-42..R-47`, `A38..A43`, `DS-25`); trình owner **Gate 2 PASS có điều kiện** cho góc `SL-04` (phạm vi bước 1: `1` spike giọng AI + `1` Pilot đo `KPI-7`).
- **2026-12-02** — Khởi tạo `EPIC-036` và khung `AMN-15` theo [D-199](../../../Docs/Decisions/D-199_open-amn15-english-learning-discover-and-raise-wip-cap.md); chốt `Q-047` ở [D-200](../../../Docs/Decisions/D-200_amn15-discover-scope-q047.md).
