# EPIC-057C1 — Nền an toàn: sửa bug `Finding`, thống nhất hold-frame, bỏ clamp ngầm và chuẩn hóa `ERROR`/`WARNING`

**Status:** 🔵 Planned
**Task type:** Execution
**Reasoning demand:** Medium — đặc tả đã khóa trong `D-251`, cần cẩn thận với test cũ và doctest `VK-40`.
**Readiness:** Ready — `D-251` đã được owner duyệt (`OPT-B`, 2026-12-30), đủ DoR-1..7.
**Source:** [D-251](../../../../Docs/Decisions/D-251_vidkit-editor-intuition-redesign.md) §3 (`EPIC-057C1`).
**Risk:** 🟡 — chạm lint rules, `CinematicFullbleedFactory`, và `cinematic_continuity.py`.
**Size:** M — 5 nhóm sửa gọn, không đổi schema timeline.
**Epic:** [README.md](../README.md)
**Gate:** Implement
**Depends on:** [EPIC-057B](../completed/EPIC-057B_redesign-editor-philosophy-and-spec.md), [D-251](../../../../Docs/Decisions/D-251_vidkit-editor-intuition-redesign.md)

---

## 1. Context and problem
### 1.1 Context
Thực thi nhóm lỗi an toàn Đợt 1 của `D-251` (`OPT-B`): giữ bản vá working-tree ngày 2026-12-30 (đã sửa bug cắt 9-tuple), sửa bug crash `AttributeError` ở 2 rule lint, đồng bộ hold-frame mọi `easing`, kiểm nhảy `scale` thoát hero, bỏ clamp ngầm và chuẩn hóa severity.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Dẫn chiếu `RF-04`, `RF-05`, `RF-09`, `RF-12`, `RF-19`, `RF-20`, `RF-21`, `RF-22` tại [Editor-Intuition-Audit.md](../../../../Docs/Evidence/EPIC-057/Editor-Intuition-Audit.md) | Xem `D-251` §1 | `tools/vidkit/` |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Decisions/D-251_vidkit-editor-intuition-redesign.md` | §3 `EPIC-057C1` | Authoritative | Accepted 2026-12-30 |
| `tools/vidkit/vidkit/qa/impl/mask_rule.py` | `MaskSubjectRule.check` | Authoritative | Working tree 2026-12-30 |
| `tools/vidkit/vidkit/qa/impl/look_drift_rule.py` | `LookDriftRule.check` | Authoritative | Working tree 2026-12-30 |
| `tools/vidkit/vidkit/project/impl/cinematic_factory.py` | `CinematicFullbleedFactory.make` | Authoritative | Working tree 2026-12-30 |
| `tools/vidkit/vidkit/project/impl/cinematic_continuity.py` | `_depth_problems` | Authoritative | Working tree 2026-12-30 |
| `tools/vidkit/vidkit/fx/impl/cinematic_fullbleed.py` | `zoom_range`, `_setup_camera`, `effective_grain` | Authoritative | Working tree 2026-12-30 |

### 1.4 Scope
- **In-scope:** `RF-04`, `RF-05`, `RF-09` (giữ fix 9-tuple), `RF-12`, `RF-19` (giữ `LINT-CAM-CONT = ERROR`), `RF-20`, `RF-21`, `RF-22` kèm unit/module/regression tests và đăng ký `KNOWN_DEFECTS`.
- **Out-of-scope:** Đổi mặc định `parallax_px` (`C2`), đổi `transition` mặc định (`C2`), continuous shot (`C3`).
- **Invariants to preserve:** Ranh giới module thuần, `400` dòng/file, `40` dòng/hàm, `test_traceability` xanh.

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Zero crash / zero silent fail ở nhóm `C1` | 100% `RF` của `C1` có test hồi quy pass | `PRB-1` |

## 3. Acceptance criteria
- [ ] 1. `MaskSubjectRule` (`ERROR`) và `LookDriftRule` (`WARNING`) truyền đúng `Finding(code, message, scene, second, severity=...)`, có test hồi quy không crash `AttributeError` (`RF-21`, `CR-1`).
- [ ] 2. `CinematicFullbleedFactory` áp hold-frame (`camera_seconds = scope.slot_seconds`, `span = Span(0, render_seconds)`) cho cả `"smooth"`, `"linear"`, `"through"` (`RF-04`, `CR-1`).
- [ ] 3. `_depth_problems()` kiểm thêm nhảy `scale_from`/`scale_to` giữa 2 clip `depth_stack` và khi thoát hero về phẳng (`RF-12`, `CR-1`).
- [ ] 4. Bỏ clamp im lặng trên `zoom`/`pan`/`focal`/`vignette`/`letterbox`; cập nhật `test_cinematic_fullbleed.py` và doctest `zoom_range` (`RF-05`, `CR-1`).
- [ ] 5. Nâng `LINT-GLYPH`, `unknown intent key`, `unknown layer key`, và tách `LINT-TEXT-MOTION` lên `ERROR`; đưa `LINT-BANDING` mặc định về `WARNING` (`RF-20`, `RF-22`, `CR-1`).

## 4. Approach
### 4.1 Selected solution
- **Locked option / approach:** `D-251` (`OPT-B`, slice `EPIC-057C1`).
- **Rationale:** Chặn crash và các lỗi im lặng trước khi đổi mặc định `parallax_px`/`transition` ở `C2`.
- **Decision / authority reference:** [D-251](../../../../Docs/Decisions/D-251_vidkit-editor-intuition-redesign.md).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `mask_rule.py`, `look_drift_rule.py` | Sửa thứ tự đối số `Finding` + thêm test hồi quy | Không crash `AttributeError` |
| 2 | `cinematic_factory.py` | Bỏ điều kiện chỉ `"linear"` mới giữ hold-frame | Mọi easing dùng chung đồng hồ slot |
| 3 | `cinematic_continuity.py` | Thêm kiểm `scale` trong `_depth_problems()` | Bắt snap scale khi thoát hero |
| 4 | `cinematic_fullbleed.py` + tests | Thay clamp im lặng bằng warning/error rõ | Pass `test_cinematic_fullbleed` & doctest |
| 5 | `glyph_rule.py`, `intent_wiring.py`, `scene_key_checker.py`, `overlay_motion_rule.py`, `banding_rule.py` | Chuẩn hóa severity theo `D-251` | Test qa/project xanh |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** None — any deviation triggers a stop condition.
- **Stop conditions:** Lỗi phá vỡ hợp đồng kiến trúc `SAD.md` hoặc cần thay đổi hành vi ngoài `D-251`.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/{qa,fx,project}/` + `tests/` | Sửa lỗi, test hồi quy, cập nhật `KNOWN_DEFECTS` |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `$env:OPENBLAS_NUM_THREADS="1"; python -m unittest tests.module.qa.test_rules` (hoặc test tương ứng) | Pass `MaskSubjectRule` & `LookDriftRule` | Not done | Not done |
| 2 | `$env:OPENBLAS_NUM_THREADS="1"; python -m unittest tests.module.project.test_cinematic_camera` | Pass hold-frame cho cả 3 easing | Not done | Not done |
| 3 | `$env:OPENBLAS_NUM_THREADS="1"; python -m unittest tests.module.project.test_cinematic_camera` | Pass kiểm snap `scale` | Not done | Not done |
| 4 | `$env:OPENBLAS_NUM_THREADS="1"; python -m unittest tests.unit.fx.test_cinematic_fullbleed` | Pass sau khi bỏ clamp im lặng | Not done | Not done |
| 5 | `$env:OPENBLAS_NUM_THREADS="1"; python -m unittest tests.module.architecture.test_traceability` | 0 lỗi thiếu `KNOWN_DEFECTS` | Not done | Not done |

- **Independent review:** Chuyển sang [EPIC-057D](EPIC-057D_redesign-pattern-review.md) sau khi xong cả `C1–C3`.

## Notes (written when done)
Chưa thực hiện.
