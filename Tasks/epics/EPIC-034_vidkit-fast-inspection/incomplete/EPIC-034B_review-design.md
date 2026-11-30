# EPIC-034B — Thiết kế EPIC-034A đạt rà độc lập

**Status:** 🔵 Backlog
**Task type:** Review
**Reasoning demand:** High — rà bảy tính năng và các thiết kế cũ bị sửa, trong ngữ cảnh mới, chỉ đọc.
**Readiness:** Ready — D-191 đã viết (EPIC-034A).
**Source:** Owner, 2026-11-30, *"Ok, viết Epic triển khai 7 ý đó"* (SRC-530).
**Risk:** 🟡 — thiết kế lọt lỗi chặn vào các task mã chạy song song.
**Size:** M — một bản ghi lớn, có thể nhiều vòng.
**Epic:** [EPIC-034](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-034A](../completed/EPIC-034A_design-fast-inspection.md)

---

## 1. Context and problem

### 1.1 Context
Quy tắc rà độc lập của `vidkit` (D-070): người rà không phải người viết, ngữ cảnh mới, chỉ đọc. Các task C đến J chạy song song sau B, nên lỗi thiết kế phải bắt ở đây.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Lỗi thiết kế lộ ra khi đã viết mã ở nhiều task cùng lúc | Không ai ngoài người viết đọc thiết kế trước khi chia việc | EPIC-034 §2 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Decisions/D-191_vidkit-fast-inspection.md` | toàn bộ | Authoritative | bản của A |
| [EPIC-034A](../completed/EPIC-034A_design-fast-inspection.md) | §2 CR-1 đến CR-4, §3 | Authoritative | bản của A |
| `Docs/Decisions/D-070_vidkit-independent-review-cadence.md` | toàn bộ | Authoritative | `936f8664` |

### 1.4 Scope
- **In-scope:** đọc thiết kế, bảng thiết kế cũ phải sửa, hợp đồng C đến J; ghi biên bản trong tệp này.
- **Out-of-scope:** sửa thiết kế (A sửa, rồi rà lại phần sửa).
- **Invariants to preserve:** người rà không sửa tệp nào ngoài biên bản; không tự chứng nhận..

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Không còn lỗi chặn | 0 lỗi chặn, lỗi lớn có chỗ sửa | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. Biên bản rà ghi từng phát hiện theo nhóm chặn, lớn, nhỏ; vòng cuối không còn lỗi chặn hay lỗi lớn (CR-1).
- [ ] 2. Người rà xác nhận CR-1 đến CR-4 của A và bảng thiết kế cũ phải sửa không sót bản ghi, quy trình hay hướng dẫn nào nhắc tới lệnh bị đổi.
- [ ] 3. Mỗi hợp đồng C đến J đặt `Ready` có lệnh kiểm chạy được.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** rà độc lập theo D-070 trong ngữ cảnh mới, chỉ đọc; mỗi vòng một biên bản trong tệp này.
- **Rationale:** người viết không tự chứng nhận việc của mình.
- **Decision / authority reference:** [D-070](../../../../Docs/Decisions/D-070_vidkit-independent-review-cadence.md).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | Các tệp ở §1.3 | Đọc, chạy lệnh kiểm, ghi phát hiện | Biên bản vòng 1 |
| 2 | Phần đã sửa | Rà lại | Biên bản vòng sau |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** None — any deviation triggers a stop condition.
- **Stop conditions:** người rà là người đã viết phần được rà.

## 5. Output
| File or place | Change |
| :--- | :--- |
| Tệp này (biên bản) | Thêm biên bản từng vòng |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Đọc biên bản | Tiêu chí 1 đạt | Not done | Not done |
| 2 | Đọc biên bản | Tiêu chí 2 đạt | Not done | Not done |
| 3 | Đọc biên bản | Tiêu chí 3 đạt | Not done | Not done |

- **Independent review:** Đây là task rà.
