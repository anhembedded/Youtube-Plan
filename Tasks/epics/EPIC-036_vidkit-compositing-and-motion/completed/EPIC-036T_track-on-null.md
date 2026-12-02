# EPIC-036T — Bám chuyển động gắn trên lớp `null` và `LINT-TRACK-LOST` (D-200 PRB-1)

**Status:** ✅ Done (2026-12-02)
**Task type:** Execution
**Reasoning demand:** High — theo thiết kế D-200.
**Readiness:** Ready — owner chọn OPT-B ngày 2026-12-02 (D-200 §5).
**Source:** Owner, chat 2026-12-02: *"chọn OPT-B, chạy hết R đến W luôn"*.
**Risk:** 🟡 — đổi ảnh vàng hoặc chi phí dựng.
**Size:** M
**Epic:** [EPIC-036](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-036R](../completed/EPIC-036R_transform-per-layer.md)

---

## 1. Context and problem

### 1.1 Context
D-200 dò lại thiết kế EPIC-036 và tìm ba lỗi chung (PRB-1 đến PRB-3); OPT-B là cách sửa đã chọn.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Bám chuyển động gắn trên lớp `null` và `LINT-TRACK-LOST` (D-200 PRB-1) | D-200 §3 | VK-114, VK-128..140 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [D-200](../../../../Docs/Decisions/D-200_vidkit-epic-036-design-recheck.md) | §5.2 | Authoritative | 2026-12-02 |

### 1.4 Scope
- **In-scope:** `null` có `track`; chữ và mũi tên dùng `parent: <id>`; lint báo lớp giữ vị trí đã mất dấu.
- **Out-of-scope:** việc của các task khác trong R đến W; gói bên thứ ba mới.
- **Invariants to preserve:** quy tắc mã vidkit (tệp ≤400 dòng, hàm ≤40 dòng, ABC trong `contracts/`); `--json` chỉ thêm khoá; ảnh vàng chỉ đổi khi ghi lý do ở `GOLDEN.md`.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đạt mô tả ở §1.4 | test bốn mức và số đo | PRB-1 |

## 3. Acceptance criteria
- [x] 1. `null` có `track`; chữ và mũi tên dùng `parent: <id>`; lint báo lớp giữ vị trí đã mất dấu (CR-1).
- [x] 2. Guard xanh, SPEC và USAGE cập nhật cùng commit.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** OPT-B của D-200 §5.2.
- **Rationale:** sửa cả ba lỗi chung.
- **Decision / authority reference:** D-200.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `tools/vidkit/` | Viết mã và test theo §1.4 | Test xanh |
| 2 | `tools/vidkit/docs/`, SPEC | Cập nhật tài liệu | Guard xanh |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** None.
- **Stop conditions:** cần gói bên thứ ba, hoặc phải đổi ảnh vàng không có lý do.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/` | Theo §4.2 |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python3 -m unittest discover -s tools/vidkit/tests/integration -t tools/vidkit -p "test_vk135*"` | Tiêu chí đạt | Test tích hợp: `null` mang `track`, lớp có `parent` dịch theo hơn 100 px khi vật bám đi 50 px clip (đã quy đổi), `--info` ghi `track car` | Đạt |
| 2 | `python3 .github/scripts/check_docs.py` | OK | Test module VK-143: `LINT-TRACK-LOST` báo giây mất dấu, không báo khi không mất, khi mất sau khi lớp kết thúc, và thấy track trong chuyển động gộp | Đạt |

- **Independent review:** Rà ở EPIC-036W.

## Notes
Cơ chế `parent` sẵn có làm việc `parent: track:<tên>` của D-199; không thêm khoá mới.
