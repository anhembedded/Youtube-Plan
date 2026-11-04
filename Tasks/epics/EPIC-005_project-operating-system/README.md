# EPIC-005 — Hệ vận hành dự án (PRO-002)

- **Status:** 🟡 In progress
- **Origin:** [PRO-002](../../proposal/PRO-002.md), owner chấp thuận 2026-11-04 ([D-015](../../../Docs/Decisions/D-015_operating-system-thin-discover-independent-review.md))
- **North star:** [PRO-002 §4](../../proposal/PRO-002.md): năm tầng, bảng giữ gộp bỏ, lộ trình R0 đến R5
- **Phases:** Charter: skipped — PRO-002 là charter · Discover: skipped — PRO-002 §1 đã có bằng chứng · De-risk: R5 là bài chạy thử · Decisions: D-015
- **Tracking:** [TRACKING.md](TRACKING.md)
- **Decisions:** [D-015](../../../Docs/Decisions/D-015_operating-system-thin-discover-independent-review.md)
- **Dependencies:** PRO-002 điểm 4 (bộ kiểm tra) chờ owner, chặn một phần EPIC-005D

---

## 1. Decisions already made
1. Phương án B, Discover mỏng, kiểm độc lập (D-015).

## 2. Goals — measurable
Các chỉ số của [PRO-002 §2](../../proposal/PRO-002.md), đo ở EPIC-005F.

## 3. Child tasks, ordered by risk
| Id | Task | Depends on | Risk | Status |
| :--- | :--- | :--- | :-: | :--- |
| [EPIC-005A](completed/EPIC-005A_r0-cleanup.md) | R0: dọn trạng thái cũ sau các lần đổi hướng (bảng công việc, trạng thái, rủi ro, epic ngách vượt giới hạn hai ngách) | None | 🔴 | ✅ Done (2026-11-04) |
| [EPIC-005B](completed/EPIC-005B_r1-assumption-backbone.md) | R1: xương sống giả thuyết: hai cột vòng đời ở bảng mã, quy tắc lan ngược, điều kiện gate theo giả định, cách gọi ID của ngách, Discover mỏng | EPIC-005A | 🔴 | ✅ Done (2026-11-04) |
| [EPIC-005C](incomplete/EPIC-005C_r2-strategy-status.md) | R2: trang chiến lược và trang trạng thái cho owner | EPIC-005B | 🟡 | ✅ Done (2026-11-04) |
| [EPIC-005D](incomplete/EPIC-005D_r3-enforcement.md) | R3: cưỡng chế: cách kiểm độc lập; luật mới của bộ kiểm tra (chờ owner, PRO-002 điểm 4) | EPIC-005B | 🟡 | ✅ Done (2026-11-04) |
| [EPIC-005E](incomplete/EPIC-005E_r4-consolidation.md) | R4: gộp và bỏ quy tắc, quy trình, mẫu theo PRO-002 §4.2; số dòng quy tắc không tăng | EPIC-005B | 🟡 | ✅ Done (2026-11-04) |
| [EPIC-005F](incomplete/EPIC-005F_r5-pilot-amn9.md) | R5: chạy thử hệ mới trên Discover mỏng của AMN-9; đo các chỉ số của PRO-002 §2 | EPIC-005C, D, E | 🔴 | 🔵 Planned |

## 4. Phase exit criteria
| Phase | Required outcome | Evidence required to close |
| :--- | :--- | :--- |
| Implement | R0 đến R4 xong; R5 chạy Discover AMN-9 bằng hệ mới | Các chỉ số PRO-002 §2; owner xác nhận |

## 5. Out of scope
Chọn ngách, đường kiếm tiền, phạm vi và tiêu chí nghiệm thu của Clarify.

## Notes (newest first)
- **2026-11-04** — Xong R0, R1. Kiểm tra độc lập tìm 17 phát hiện; các điểm cần owner (chỗ ở của giả định của ngách, bộ kiểm tra) ở hàng chờ owner.
- **2026-11-04** — Lập epic sau khi owner chấp thuận PRO-002.
