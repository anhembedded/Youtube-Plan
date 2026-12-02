# EPIC-036S — Lớp nhóm và bộ lọc giữ kênh alpha (D-200 PRB-2, PRB-3)

**Status:** ✅ Done (2026-12-02)
**Task type:** Execution
**Reasoning demand:** High — theo thiết kế D-200.
**Readiness:** Ready — owner chọn OPT-B ngày 2026-12-02 (D-200 §5).
**Source:** Owner, chat 2026-12-02: *"chọn OPT-B, chạy hết R đến W luôn"*.
**Risk:** 🟡 — đổi ảnh vàng hoặc chi phí dựng.
**Size:** L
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
| PRB-1 | Lớp nhóm và bộ lọc giữ kênh alpha (D-200 PRB-2, PRB-3) | D-200 §3 | VK-114, VK-128..140 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| [D-200](../../../../Docs/Decisions/D-200_vidkit-epic-036-design-recheck.md) | §5.2 | Authoritative | 2026-12-02 |

### 1.4 Scope
- **In-scope:** `fx: group` có `layers`; `effects`, `adjust`, `warp`, `mask`, `blend`, `depth` đặt trên nhóm chỉ áp lên nhóm; bộ lọc giữ alpha; `video-scene --alpha` của cảnh có bộ lọc ra nền trong suốt; kiểm `ffprobe` kênh alpha.
- **Out-of-scope:** việc của các task khác trong R đến W; gói bên thứ ba mới.
- **Invariants to preserve:** quy tắc mã vidkit (tệp ≤400 dòng, hàm ≤40 dòng, ABC trong `contracts/`); `--json` chỉ thêm khoá; ảnh vàng chỉ đổi khi ghi lý do ở `GOLDEN.md`.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đạt mô tả ở §1.4 | test bốn mức và số đo | PRB-1 |

## 3. Acceptance criteria
- [x] 1. `fx: group` có `layers`; `effects`, `adjust`, `warp`, `mask`, `blend`, `depth` đặt trên nhóm chỉ áp lên nhóm; bộ lọc giữ alpha; `video-scene --alpha` của cảnh có bộ lọc ra nền trong suốt; kiểm `ffprobe` kênh alpha (CR-1).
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
| 1 | `python3 -m unittest discover -s tools/vidkit/tests/module -t tools/vidkit` | Tiêu chí đạt | Test module VK-142: bộ lọc trong nhóm chỉ chạm lớp trong nhóm; `adjust` và `warp` giữ nền trong suốt; glow làm alpha lan ra khỏi hình; hộp nhóm là hợp các hộp con | Đạt |
| 2 | `python3 .github/scripts/check_docs.py` | OK | Test tích hợp VK-142: `--info` ghi `group of 2 layers`; `adjust` có `enter` ngoài nhóm báo lỗi chỉ sang nhóm; `video-scene --alpha png` của nhóm có `adjust` ra nền trong suốt (trước đó đen); `ffprobe` kiểm kênh alpha của ProRes (VK-140) | Đạt |

- **Independent review:** Rà ở EPIC-036W.

## Notes
Bộ lọc trong nhóm chạy trên cả tờ nhóm: nhóm có `glow` đo 61 ms mỗi khung, nhóm có `adjust` 26 ms (khung 1080p); chưa cắt theo hộp nhóm. Khoá của lớp con kiểm khi dựng, không có cảnh báo khoá lạ. Không lồng nhóm.
