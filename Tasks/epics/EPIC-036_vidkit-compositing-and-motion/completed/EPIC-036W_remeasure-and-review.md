# EPIC-036W — Đo lại D-200 §2 và rà độc lập R đến V

**Status:** ✅ Done (2026-12-02)
**Task type:** Review
**Reasoning demand:** High — theo thiết kế D-200.
**Readiness:** Ready — owner chọn OPT-B ngày 2026-12-02 (D-200 §5).
**Source:** Owner, chat 2026-12-02: *"chọn OPT-B, chạy hết R đến W luôn"*.
**Risk:** 🟡 — đổi ảnh vàng hoặc chi phí dựng.
**Size:** M
**Epic:** [EPIC-036](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-036V](../completed/EPIC-036V_remaining-deviations.md)

---

## 1. Context and problem

### 1.1 Context
D-200 dò lại thiết kế EPIC-036 và tìm ba lỗi chung (PRB-1 đến PRB-3); OPT-B là cách sửa đã chọn.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Đo lại D-200 §2 và rà độc lập R đến V | D-200 §3 | VK-114, VK-128..140 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [D-200](../../../../Docs/Decisions/D-200_vidkit-epic-036-design-recheck.md) | §5.2 | Authoritative | 2026-12-02 |

### 1.4 Scope
- **In-scope:** Bảng chi phí đo lại có số; rà độc lập không còn lỗi chặn.
- **Out-of-scope:** việc của các task khác trong R đến W; gói bên thứ ba mới.
- **Invariants to preserve:** quy tắc mã vidkit (tệp ≤400 dòng, hàm ≤40 dòng, ABC trong `contracts/`); `--json` chỉ thêm khoá; ảnh vàng chỉ đổi khi ghi lý do ở `GOLDEN.md`.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đạt mô tả ở §1.4 | test bốn mức và số đo | PRB-1 |

## 3. Acceptance criteria
- [x] 1. Bảng chi phí đo lại có số; rà độc lập không còn lỗi chặn (CR-1).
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
| 1 | `python3 .github/scripts/check_docs.py` | Tiêu chí đạt | Guard `python3 .github/scripts/check_docs.py` chạy sau rà độc lập và sửa B1, B2, N1 đến N6 | Xanh (số test ghi ở Log) |
| 2 | `python3 .github/scripts/check_docs.py` | OK | Đo lại D-200 §2 sau R đến V: lớp 300x100 có scale 1,3 từ 68,6 ms còn 7,7 đến 8,3 ms; nhóm kèm adjust 53 ms, kèm glow 73 ms, kèm adjust blur 119 ms | Có số đo; chi phí nhóm cao hơn ước tính trước, đã ghi trong D-200 §7 |

- **Independent review:** Đây là task rà.

## Notes
Rà độc lập về ngữ cảnh, không độc lập về mô hình (D-070). Chưa sửa các mục nhỏ: AnimatedLayer.bounds bỏ qua góc xoay; `grows` nhận biết bằng thuộc tính, LightSweep và ChromaticOffset chưa xử lý; lớp con của nhóm không hiện trong --info; LINT-TRACK-LOST báo lớp null chứ không báo lớp bám; pal8 bị coi là có alpha; pack.defaults chạy trước khi mở shots. Không làm: đăng ký FX-nn cho hiệu ứng ánh sáng, FX-18 dùng chung TrimPath, focus theo chủ thể, đệm mờ cho lớp tĩnh, test lệch A/V cho cảnh quay ngược, export_profiles, ngưỡng video-track trong gói. AnimatedLayer không có trường neo (neo cố định ở tâm hộp).
