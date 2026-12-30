# EPIC-057C2 — Đổi mặc định mới: `parallax_px` neo gốc `0` và bỏ trống `transition` = hard cut

**Status:** 🔵 Planned
**Task type:** Execution
**Reasoning demand:** Medium — đổi 2 mặc định quan trọng nhất (`RF-08`, `RF-17`), cần rà toàn bộ test và `depth_prep.py`.
**Readiness:** Ready — `D-251` đã được owner duyệt (`OPT-B`, 2026-12-30).
**Source:** [D-251](../../../../Docs/Decisions/D-251_vidkit-editor-intuition-redesign.md) §3 (`EPIC-057C2`).
**Risk:** 🔴 — breaking change chủ đích cho các timeline/test dựa vào mặc định cũ.
**Size:** M — sửa gọn nhưng cần cập nhật test & tài liệu đồng bộ.
**Epic:** [README.md](../README.md)
**Gate:** Implement
**Depends on:** [EPIC-057C1](EPIC-057C1_foundation-lint-bugs-and-camera-hold.md)

---

## 1. Context and problem
### 1.1 Context
Thực thi 2 thay đổi mặc định cốt lõi của `OPT-B` (`D-251`): `parallax_px` neo từ gốc `0 → parallax_px` (không kéo ngược `-0.5 * parallax_px` ở frame 0) và bỏ trống `transition` trên clip `video` nghĩa là hard cut (`Join(0)`).

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Dẫn chiếu `RF-08`, `RF-17` tại [Editor-Intuition-Audit.md](../../../../Docs/Evidence/EPIC-057/Editor-Intuition-Audit.md) | Xem `D-251` §1 & §3 | `cinematic_depth.py`, `depth_prep.py`, `scene_edit_compiler.py` |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Decisions/D-251_vidkit-editor-intuition-redesign.md` | §3 `EPIC-057C2` | Authoritative | Accepted 2026-12-30 |
| `tools/vidkit/vidkit/fx/impl/cinematic_depth.py` | `depth_plate_spec`, `plate_shift_bounds`, `plate_shift_px` | Authoritative | Working tree 2026-12-30 |
| `tools/vidkit/vidkit/assets/impl/depth_prep.py` | `_suggested_stack` | Authoritative | Working tree 2026-12-30 |
| `tools/vidkit/vidkit/timeline/impl/scene_edit_compiler.py` | `SceneEditCompiler._join` | Authoritative | Working tree 2026-12-30 |

### 1.4 Scope
- **In-scope:** Đổi `plate_shift_bounds()` mặc định sang `(0.0, parallax_px)`, cập nhật `depth_prep.py`, đổi `SceneEditCompiler._join()` khi `transition is None` sang hard cut (`None`/`Join(0)`), cập nhật `USAGE.md` + `SPEC.md` + các test bị ảnh hưởng.
- **Out-of-scope:** Continuous shot (`C3`), sửa timeline của các video đang sản xuất ở ngách khác.
- **Invariants to preserve:** `parallax_from`/`parallax_to` tường minh vẫn hoạt động và luôn thắng mặc định; 1 nguồn sự thật `plate_shift_px`.

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Frame 0 của `parallax_px` luôn ở `0` | `plate_shift_px((pic, 16, 1, "normal"), 0.0) == 0.0`, tại `u=1.0` là `16.0` | `RF-08`, `PRB-1` |
| CR-2 | Bỏ trống `transition` tạo hard cut | `SceneEditCompiler._join(clip_without_transition, 1, defaults) is None` | `RF-17`, `PRB-1` |

## 3. Acceptance criteria
- [ ] 1. `plate_shift_bounds` trả `(0.0, parallax_px)` khi không khai `parallax_from`/`parallax_to`; `depth_motion_report` và pixel render khớp nhau (`RF-08`, `CR-1`).
- [ ] 2. `depth_prep.py` `_suggested_stack()` sinh JSON phù hợp mặc định mới (`RF-08`, `CR-1`).
- [ ] 3. `SceneEditCompiler._join()` trả `None` (hard cut) khi clip `k >= 1` không khai `transition` (`RF-17`, `CR-2`).
- [ ] 4. Cập nhật `tools/vidkit/docs/USAGE.md`, test cũ chịu ảnh hưởng (`test_epic056_depth_semantics.py`, `test_cinematic_depth.py`, timeline tests) và `KNOWN_DEFECTS` (`CR-1`, `CR-2`).

## 4. Approach
### 4.1 Selected solution
- **Locked option / approach:** `D-251` (`OPT-B`, slice `EPIC-057C2`).
- **Rationale:** Xóa bỏ vĩnh viễn 2 mặc định phản trực giác nhất mà không nuôi dual-mode.
- **Decision / authority reference:** [D-251](../../../../Docs/Decisions/D-251_vidkit-editor-intuition-redesign.md).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `cinematic_depth.py` | Đổi mặc định `(-0.5*p, 0.5*p)` sang `(0.0, p)` | Frame 0 neo gốc `0` |
| 2 | `depth_prep.py` | Cập nhật `_suggested_stack()` | JSON gợi ý đúng hợp đồng mới |
| 3 | `scene_edit_compiler.py` | Trả `None` khi `t is None` | Bỏ trống `transition` = hard cut |
| 4 | `USAGE.md` + tests | Đồng bộ docs & regression tests | Toàn bộ test xanh |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** None — any deviation triggers a stop condition.
- **Stop conditions:** Phát hiện module khác phụ thuộc ẩn vào dissolve mặc định mà không có test rõ ràng.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `cinematic_depth.py`, `depth_prep.py`, `scene_edit_compiler.py`, `USAGE.md`, tests | Đổi mặc định mới & regression tests |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `$env:OPENBLAS_NUM_THREADS="1"; python -m unittest tests.unit.fx.test_cinematic_depth` | Pass `(0.0, parallax_px)` | Not done | Not done |
| 2 | `$env:OPENBLAS_NUM_THREADS="1"; python -m unittest tests.module.project.test_epic056_depth_semantics` | Pass | Not done | Not done |
| 3 | `$env:OPENBLAS_NUM_THREADS="1"; python -m unittest tests.unit.timeline` | Pass hard cut default | Not done | Not done |
| 4 | `$env:OPENBLAS_NUM_THREADS="1"; python -m unittest tests.module.architecture.test_traceability` | 0 lỗi thiếu `KNOWN_DEFECTS` | Not done | Not done |

- **Independent review:** Chuyển sang [EPIC-057D](EPIC-057D_redesign-pattern-review.md).

## Notes (written when done)
Chưa thực hiện.
