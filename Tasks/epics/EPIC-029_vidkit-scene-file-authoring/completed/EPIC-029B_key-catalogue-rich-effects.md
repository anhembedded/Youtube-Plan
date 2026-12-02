# EPIC-029B — Danh mục khóa có kiểu cho FX-08 đến FX-29

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** Medium — như EPIC-029A, nhiều khóa hơn (FX-08 có khoảng 40).
**Readiness:** Blocked — chờ [EPIC-029A](EPIC-029A_key-catalogue-core.md).
**Source:** Owner, 2026-11-29 (xem [Origin của epic](../README.md)).
**Risk:** 🟡
**Size:** M
**Epic:** [EPIC-029](../README.md)
**Gate:** Implement · Toolkit
**Depends on:** EPIC-029A

---

## 1. Context and problem

### 1.1 Context
Phần còn lại của danh mục (D-178 §3.1). FX-26 đến FX-29 không có lớp spec riêng: khóa của chúng chỉ đọc ở nhà máy lớp qua `spec.extra` (`layer_factories.py` dòng 319, 323, 363 đến 367 và các nhà máy ở `gap_factories.py`).

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Như EPIC-029A, cho FX-08 đến FX-29 | | VK-98 |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| [D-178](../../../../Docs/Decisions/D-178_vidkit-scene-key-catalogue-schema-and-includes.md) | §3.1 | Authoritative | Accepted |
| `tools/vidkit/vidkit/project/models/scene_keys.py`, `fx_keys_core.py` | khuôn của EPIC-029A | Authoritative | sau A |
| `tools/vidkit/vidkit/project/impl/scene_file_reader.py` | `FX_FIELDS` FX-08 đến FX-29; `_build_layer_spec_mid` (FX-08 đến FX-18), `_build_timeline_spec`, `_build_footage_spec`, `_build_hud_spec` | Authoritative | `27711f60` |
| `tools/vidkit/vidkit/project/impl/layer_factories.py`, `plate_options.py`, `card_factory.py`, `gap_factories.py`, `caption_factories.py` | khóa đọc qua `spec.extra`, `spec.get`, `options_of`, `plate_options` | Authoritative | `27711f60` |
| `tools/vidkit/docs/USAGE.md` §4 | bảng FX-08 đến FX-29 | Authoritative | `27711f60` |

### 1.4 Scope
- **In-scope:** tệp mới `tools/vidkit/vidkit/project/models/fx_keys_rich.py`; `scene_keys.FX_KEYS = FX_KEYS_CORE + FX_KEYS_RICH`; thêm test vào `test_scene_keys.py`.
- **Out-of-scope:** đổi hành vi.
- **Invariants to preserve:** như EPIC-029A; FX-08 có `scale_bar`, `graticule`; FX-16 có `focus`, `columns`, `split`, `slide`, `push`, `margin`, `since`; FX-09, FX-10 có `y`, `size` (D-178 §1).

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đủ | Mọi tên của `FX_FIELDS` cũ và mọi khóa đọc ở nhà máy lớp của FX-08 đến FX-29 có `KeySpec` | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. `fx_keys_rich.py` có FX-08, FX-09, FX-10, FX-15 đến FX-29, mỗi FX đều là khóa của nó. (CR-1)
- [ ] 2. Các khóa ở §1.4 Invariants có mặt. (CR-1)
- [ ] 3. Test xanh. (CR-1)

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** D-178 §3.1, cùng khuôn EPIC-029A.
- **Rationale:** D-178 §2.
- **Decision / authority reference:** [D-178](../../../../Docs/Decisions/D-178_vidkit-scene-key-catalogue-schema-and-includes.md).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `fx_keys_rich.py` | `FX_KEYS_RICH = (("FX-08", (...)), ...)` theo thứ tự mã; với mỗi FX: tên của `FX_FIELDS` cũ, cộng khóa đọc ở nhà máy lớp (tìm bằng `grep -n "extra.get\|spec.get(\|options_of\|plate_options" tools/vidkit/vidkit/project/impl/*.py`), cộng khóa ghi ở bảng USAGE §4 của FX đó | Có bảng |
| 2 | FX-08 | `look` có `choices=("paper", "dark", "glass", "vellum")`; `border_policy` `choices=("none", "dashed")`; các khóa `window`, `zoom_from`, `descend_from` kind `list` (bốn số); `places`, `tracks`, `zones`, `regions`, `legend` kind `list` | Có |
| 3 | FX-17 | `fit` `choices=("cover", "contain")`; `fade` kind `any` (số hay `[vào, ra]`) | Có |
| 4 | `scene_keys.py` | `from .fx_keys_rich import FX_KEYS_RICH`; `FX_KEYS = FX_KEYS_CORE + FX_KEYS_RICH` | Gộp |
| 5 | `test_scene_keys.py` | `test_rich_effects_cover_the_old_reader_lists` (như ở A, cho FX-08 trở đi); `test_keys_found_in_real_projects_are_known` (mọi khóa xuất hiện trong lớp của 21 `scenes.json` dưới `Docs/Niches`, trừ FX-01 `focus`, có trong `fx_keys`) | 2 test xanh |
| 6 | `tools/vidkit` | `python run_tests.py` | OK |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** như EPIC-029A.
- **Stop conditions:** `fx_keys_rich.py` quá 400 dòng: tách FX-08 ra `fx_keys_maps.py` và ghi vào Notes (được phép trước); test ở bước 5 thấy một khóa có trong dự án thật mà không mã nào đọc (ngoài FX-01 `focus`): ghi vào Notes, không thêm vào danh mục, báo Planner.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/project/models/fx_keys_rich.py` | Mới |
| `tools/vidkit/vidkit/project/models/scene_keys.py`, `test_scene_keys.py` | Gộp, test |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python -m unittest tests.module.project.test_scene_keys -v`; `python run_tests.py` (trong `tools/vidkit`) | OK | Not done | Not done |
| 2 | `python -m unittest tests.module.project.test_scene_keys -v`; `python run_tests.py` (trong `tools/vidkit`) | OK | Not done | Not done |
| 3 | `python -m unittest tests.module.project.test_scene_keys -v`; `python run_tests.py` (trong `tools/vidkit`) | OK | Not done | Not done |

- **Independent review:** Pending — [EPIC-029D](EPIC-029D_review-a-to-c.md).

## Notes (written when done)
