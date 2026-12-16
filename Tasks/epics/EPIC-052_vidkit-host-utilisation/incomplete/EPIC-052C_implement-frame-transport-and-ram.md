# EPIC-052C — Khung về tiến trình cha qua bộ nhớ chung, ảnh không bị chép theo tiến trình

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** High — vòng đời bộ nhớ chung giữa nhiều tiến trình
**Readiness:** Draft — chờ thiết kế của `EPIC-052B`
**Source:** Owner, chat 2026-12-16: *"tạo epic push, tui sẽ làm sau"*, sau khi đọc bản soát hiệu năng
**Risk:** 🟡 — có thể treo bản dựng hoặc rò bộ nhớ khi lỗi giữa chừng
**Size:** M — bộ dựng song song, bộ chia sẻ ảnh và test
**Epic:** [EPIC-052](../README.md)
**Gate:** Implement
**Depends on:** [EPIC-052B](EPIC-052B_design-frame-transport-ram-review.md); [D-236](../../../../Docs/Decisions/D-236_vidkit-default-workers-from-cores-and-ram.md) (đã duyệt)

---

## 1. Context and problem

### 1.1 Context
Xem [bản soát hiệu năng](../../../../tools/vidkit/docs/benchmarks/2026-12_host-utilisation-audit.md) §3, `PF-4` và `PF-5`.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 đến PRB-3 | Như [EPIC-052B](EPIC-052B_design-frame-transport-ram-review.md) §1.2 | Như trên | C3 |

### 1.3 Required inputs
`EPIC-052B` điền khi chốt thiết kế.

### 1.4 Scope
- **In-scope:** `tools/vidkit/vidkit/render/`, `tools/vidkit/vidkit/project/impl/runtime.py`, `USAGE.md`, `SPEC.md` (`VK-32`), test.
- **Out-of-scope:** hậu kiểm và đệm cảnh (`EPIC-052D`), GPU (`EPIC-052E`).
- **Invariants to preserve:** như `EPIC-052B` §1.4.

## 2. Evaluation criteria (CR-1, CR-2...)
Như [EPIC-052B](EPIC-052B_design-frame-transport-ram-review.md) §2.

## 3. Acceptance criteria
- [ ] 1. `VP-040_en` vẽ và mã hóa bằng 8 tiến trình, không đệm cảnh, ≤ 36 s trên máy owner, sau khi `EPIC-052A` đã xong (C3).
- [ ] 2. RAM riêng của một tiến trình vẽ lúc khởi động ở `VP-039_en` ≤ 350 MiB (C3).
- [ ] 3. Khung trùng từng byte với bộ dựng một tiến trình (AC3).
- [ ] 4. Sau lỗi vẽ, bộ mã hóa dừng sớm và Ctrl+C: không còn bộ nhớ chung hay tiến trình con, có test (AC3).
- [ ] 5. Số tiến trình mặc định tính theo nhân thật và RAM trống, được in ra khi dựng; `USAGE.md` và `VK-32` nói cùng quy tắc (D-236, C3).

## 4. Approach

### 4.1 Selected solution
Chưa chốt: lấy từ `EPIC-052B`. Số tiến trình mặc định theo [D-236](../../../../Docs/Decisions/D-236_vidkit-default-workers-from-cores-and-ram.md).

### 4.2 Execution plan
`EPIC-052B` điền.

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** `EPIC-052B` điền.
- **Stop conditions:** một khung lệch; bộ nhớ chung còn lại sau khi tiến trình cha thoát.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/render/`, `tools/vidkit/vidkit/project/impl/runtime.py` | Theo thiết kế của `EPIC-052B` |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 đến 5 | `EPIC-052B` điền lệnh đo và lệnh test | Như mục 3 | Not done | Not done |

- **Independent review:** Pending fresh reviewer context, ở [EPIC-052F](EPIC-052F_independent-review-and-remeasure.md).

## Notes (written when done)
Not done.
