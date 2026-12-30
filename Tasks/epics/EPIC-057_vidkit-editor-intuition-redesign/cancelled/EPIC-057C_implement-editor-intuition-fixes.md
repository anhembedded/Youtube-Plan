# EPIC-057C — Cài đặt các sửa đổi triết lý user-end đã duyệt cho `vidkit`

**Status:** 🔵 Planned
**Task type:** Execution
**Reasoning demand:** Medium — thực thi theo đặc tả đã khóa ở `EPIC-057B`, cần viết test hồi quy và kiểm chứng hình ảnh cẩn thận.
**Readiness:** Draft — chờ `EPIC-057B` chốt `D-nnn` và hoàn thiện DoR-1..7 trước khi thực thi.
**Source:** [EPIC-057 README](../README.md) · yêu cầu owner ngày 2026-12-30.
**Risk:** 🔴 — động vào lõi camera/depth/timeline/lint của `vidkit`.
**Size:** L — phạm vi cuối sẽ được chốt (và có thể tách thành `C1`, `C2`...) tại `EPIC-057B`.
**Epic:** [README.md](../README.md)
**Gate:** Implement
**Depends on:** [EPIC-057B](EPIC-057B_redesign-editor-philosophy-and-spec.md)

---

## 1. Context and problem

### 1.1 Context
Placeholder hợp đồng thực thi cho các sửa đổi triết lý user-end sẽ được khóa trong `EPIC-057B` (bao gồm quyết định cuối cho bản vá working-tree `parallax_from`/`parallax_to` và `LINT-CAM-CONT = error`).

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Dẫn chiếu từ `Docs/Evidence/EPIC-057/Editor-Intuition-Audit.md` và `D-nnn` (sau `EPIC-057B`) | Chưa khóa | `tools/vidkit/` |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Evidence/EPIC-057/Editor-Intuition-Audit.md` | Danh sách `RF-nn` | Authoritative | Chưa tạo (`EPIC-057A`) |
| `Docs/Decisions/D-nnn_*.md` | Quyết định thiết kế đã duyệt | Authoritative | Chưa tạo (`EPIC-057B`) |

### 1.4 Scope
- **In-scope:** Sẽ chốt cụ thể tại `EPIC-057B` (mã nguồn `tools/vidkit/`, test unit/module/integration/regression, `KNOWN_DEFECTS`, `USAGE.md`, hướng dẫn vận hành).
- **Out-of-scope:** Di chuyển dữ liệu video đang sản xuất ở các ngách khác nếu không được nêu rõ trong `D-nnn`.
- **Invariants to preserve:** Giới hạn `400` dòng/file, `40` dòng/hàm (theo `test_classes.py`), một nguồn sự thật cho công thức tính dịch chuyển/crop, test hồi quy đăng ký trong `KNOWN_DEFECTS`.

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đúng đặc tả `D-nnn` | Mọi `RF-nn` chốt `Fix now` có test xanh chứng minh hành vi mới | `PRB-1` |

## 3. Acceptance criteria
- [ ] 1. Mọi hạng mục `Fix now` trong `D-nnn` được cài đặt đầy đủ, tuân thủ ranh giới module và kích thước file/hàm (`PRB-1`, `CR-1`).
- [ ] 2. Có test hồi quy `test_regression_*` (đăng ký vào `KNOWN_DEFECTS`) cho từng lỗi user-end đã sửa (`PRB-1`, `CR-1`).
- [ ] 3. Cập nhật `tools/vidkit/docs/USAGE.md`, `SPEC.md`, `SAD.md` (nếu đổi) và `Docs/VOCABULARY/README.md` (nếu có thuật ngữ mới) (`CR-1`).
- [ ] 4. Có contact sheet `>= 3 fps` trên tài sản thật kiểm chứng các luồng chuyển cảnh/parallax mới (`PRB-1`, `CR-1`).

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** Chưa khóa — điền từ `EPIC-057B`.
- **Rationale:** Sẽ dẫn chiếu trực tiếp `D-nnn`.
- **Decision / authority reference:** Chờ `EPIC-057B`.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `TBD tại EPIC-057B` | Hoàn thiện DoR-5 trước khi chuyển `Ready` | Thực thi được không cần thiết kế lại |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** None — any deviation triggers a stop condition.
- **Stop conditions:** Chưa có `D-nnn` được duyệt hoặc xuất hiện phát hiện phá vỡ quyết định thiết kế đã khóa.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/` + `tools/vidkit/docs/` | Cài đặt, test và tài liệu theo `D-nnn` |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Chạy test unit/module/architecture trên các module bị chạm | Xanh 100% | Not done | Not done |
| 2 | `python -m unittest tests.module.architecture.test_traceability` | 0 `test_regression_*` thiếu trong `KNOWN_DEFECTS` | Not done | Not done |
| 3 | Kiểm tra `git diff` tài liệu khớp mã nguồn | Đầy đủ `USAGE.md`/`SPEC.md` | Not done | Not done |
| 4 | Render và kiểm mắt contact sheet `>= 3 fps` trên ảnh thật | Không giật/snap tại mối nối hoặc khi thoát hero | Not done | Not done |

- **Independent review:** Chuyển sang [EPIC-057D](EPIC-057D_redesign-pattern-review.md).

## Notes (written when done)
Chưa thực hiện.
