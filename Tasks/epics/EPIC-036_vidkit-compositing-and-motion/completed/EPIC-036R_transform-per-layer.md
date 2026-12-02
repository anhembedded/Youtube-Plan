# EPIC-036R — Một biến đổi cho mỗi lớp, có điểm neo (D-200 PRB-1)

**Status:** ✅ Done (2026-12-02)
**Task type:** Execution
**Reasoning demand:** High — theo thiết kế D-200.
**Readiness:** Ready — owner chọn OPT-B ngày 2026-12-02 (D-200 §5).
**Source:** Owner, chat 2026-12-02: *"chọn OPT-B, chạy hết R đến W luôn"*.
**Risk:** 🔴 — đổi ảnh vàng hoặc chi phí dựng.
**Size:** L
**Epic:** [EPIC-036](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-036Q](../completed/EPIC-036Q_review-c-to-p.md)

---

## 1. Context and problem

### 1.1 Context
D-200 dò lại thiết kế EPIC-036 và tìm ba lỗi chung (PRB-1 đến PRB-3); OPT-B là cách sửa đã chọn.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Một biến đổi cho mỗi lớp, có điểm neo (D-200 PRB-1) | D-200 §3 | VK-114, VK-128..140 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [D-200](../../../../Docs/Decisions/D-200_vidkit-epic-036-design-recheck.md) | §5.2 | Authoritative | 2026-12-02 |

### 1.4 Scope
- **In-scope:** Một nhãn có `scale` thêm không quá 3 ms so với vẽ thẳng ở 1080p; phóng và xoay lấy tâm lớp; `--info`, lint và `video-motion` đọc cùng một biến đổi; con theo biến đổi cuối của cha (gồm `track`, `react`).
- **Out-of-scope:** việc của các task khác trong R đến W; gói bên thứ ba mới.
- **Invariants to preserve:** quy tắc mã vidkit (tệp ≤400 dòng, hàm ≤40 dòng, ABC trong `contracts/`); `--json` chỉ thêm khoá; ảnh vàng chỉ đổi khi ghi lý do ở `GOLDEN.md`.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đạt mô tả ở §1.4 | test bốn mức và số đo | PRB-1 |

## 3. Acceptance criteria
- [x] 1. Một nhãn có `scale` thêm không quá 3 ms so với vẽ thẳng ở 1080p; phóng và xoay lấy tâm lớp; `--info`, lint và `video-motion` đọc cùng một biến đổi; con theo biến đổi cuối của cha (gồm `track`, `react`) (CR-1).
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
| 1 | `python3 -m unittest discover -s tools/vidkit/tests/unit -t tools/vidkit` và đo tay bảng D-200 §2.1 | Tiêu chí đạt | Nhãn 300×100 px ở khung 1080p: vẽ thẳng 7,7 ms; `keys` 6,6 ms; `react` (phóng) 6,7 ms; ba nguồn gộp 6,7 ms; thêm depth 8,7 ms. Trước đó 60 ms, 91 ms, 143 ms (D-200 §2.1) | Đạt: dưới 3 ms so với vẽ thẳng |
| 2 | `python3 .github/scripts/check_docs.py` | OK | Test module VK-141: phóng và xoay lấy tâm lớp; con theo toàn bộ chuyển động của cha; phần khung xa lớp không đổi; test hồi quy `a_scaled_small_layer_grows_about_its_own_centre` | Đạt |

- **Independent review:** Rà ở EPIC-036W.

## Notes
Đo trên máy phiên làm việc, không phải máy owner. Lớp không có `bounds` (ảnh toàn khung, nhiều lớp FX cũ) vẫn dùng tấm toàn khung, tâm khung, nên ảnh vàng không đổi. Thứ tự gộp: `keys`, `react`, `track`, rồi `parent`.
