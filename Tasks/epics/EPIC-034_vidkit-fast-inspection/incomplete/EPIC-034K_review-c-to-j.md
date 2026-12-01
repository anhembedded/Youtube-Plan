# EPIC-034K — Mã và hướng dẫn C đến J đạt rà độc lập

**Status:** 🔵 Backlog
**Task type:** Review
**Reasoning demand:** Medium — rà mã bảy tính năng và các hướng dẫn, ngữ cảnh mới, chỉ đọc.
**Readiness:** Draft — chờ C đến J.
**Source:** Owner, 2026-11-30, *"Ok, viết Epic triển khai 7 ý đó"* (SRC-530).
**Risk:** 🟡 — lỗi mã hay hướng dẫn sai lọt vào quy trình làm video.
**Size:** M — nhiều tệp mã, có thể nhiều vòng.
**Epic:** [EPIC-034](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-034C](../completed/EPIC-034C_environment-doctor.md) đến [EPIC-034J](../completed/EPIC-034J_guides-and-workflows.md); thiết kế [EPIC-034A](../completed/EPIC-034A_design-fast-inspection.md) (D-191 do A viết)

---

## 1. Context and problem

### 1.1 Context
Quy tắc rà độc lập của `vidkit` (D-070). Đã có hai lần rà sớm (D ngày 2026-12-01 và C đến H cùng ngày, theo yêu cầu của owner, không thay K): mọi lỗi lớn đã sửa, 17 lỗi nhỏ chưa sửa nằm ở [README của epic §4a](../README.md); K đọc lại các mục đó và cả hai phần sửa. Bài học TASK-021 (2026-11-30): chạy trọn mức regression và so với lần chạy gốc, không chỉ đọc kết quả đã lọc.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Lỗi lọt qua khi người viết tự kiểm | Người viết không thấy lỗi của chính mình | EPIC-034 §2 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Decisions/D-191_vidkit-fast-inspection.md` | toàn bộ | Authoritative | bản sau EPIC-034B |
| Commit của C đến J | diff | Authoritative | khi C đến J xong |
| `Docs/Decisions/D-070_vidkit-independent-review-cadence.md` | toàn bộ | Authoritative | `936f8664` |

### 1.4 Scope
- **In-scope:** rà mã, test, USAGE, các hướng dẫn; chạy trọn bốn mức test và so với lần chạy gốc; ghi biên bản trong tệp này.
- **Out-of-scope:** sửa (người viết sửa, rồi rà lại phần sửa).
- **Invariants to preserve:** người rà không sửa tệp nào ngoài biên bản; không tự chứng nhận..

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Không còn lỗi chặn | 0 lỗi chặn, lỗi lớn có chỗ sửa | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. Biên bản rà theo nhóm chặn, lớn, nhỏ; vòng cuối không còn lỗi chặn hay lỗi lớn (CR-1).
- [ ] 2. Bốn mức test chạy trọn, kết quả so với lần chạy gốc, ghi trong biên bản.
- [ ] 3. Người rà thử mỗi tính năng trên một dự án thật theo đúng câu trong hướng dẫn `use-vidkit`.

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
