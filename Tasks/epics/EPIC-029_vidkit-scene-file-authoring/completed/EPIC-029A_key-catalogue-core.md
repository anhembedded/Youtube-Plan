# EPIC-029A — Danh mục khóa có kiểu cho cấp tệp, cảnh, camera, âm thanh và FX-01 đến FX-07

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** Medium — chép dữ liệu từ mã và USAGE vào bảng có sẵn khuôn; phải đọc đúng mặc định.
**Readiness:** Ready — DoR-1..7 đủ; owner đã duyệt `project.KeySpec` (Q-038, SRC-522).
**Source:** Owner, 2026-11-29 (xem [Origin của epic](../README.md)).
**Risk:** 🟡 — sai `kind` hay `default` làm bộ kiểm báo sai; test ở EPIC-029C bắt lại.
**Size:** M
**Epic:** [EPIC-029](../README.md)
**Gate:** Implement · Toolkit
**Depends on:** [D-178](../../../../Docs/Decisions/D-178_vidkit-scene-key-catalogue-schema-and-includes.md) §3.1; Q-038 (đã duyệt, SRC-522)

---

## 1. Context and problem

### 1.1 Context
Xem [D-178](../../../../Docs/Decisions/D-178_vidkit-scene-key-catalogue-schema-and-includes.md) §1. Task này tạo khuôn danh mục và điền phần cốt lõi; EPIC-029B điền FX-08 đến FX-29.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | (D-178 §1) Khóa nằm rải nhiều nơi, không có kiểu | Không có nguồn duy nhất | VK-98 |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| [D-178](../../../../Docs/Decisions/D-178_vidkit-scene-key-catalogue-schema-and-includes.md) | §3.1 (lớp, bảng, `KINDS`, luật `default`, `converted`, khóa mới) | Authoritative | Accepted |
| `tools/vidkit/vidkit/project/impl/scene_file_reader.py` | `TOP_KEYS`, `COMMON_LAYER_FIELDS`, `FX_FIELDS` (dòng 35 đến 70); `_parse_scene`, `_parse_camera`, `_parse_title`, `_parse_sub_override`, `_parse_sfx`, `_parse_music`, `_build_layer_spec` (FX-01 đến FX-06), `_build_layer_spec_mid` (FX-07) | Authoritative | `27711f60` |
| `tools/vidkit/vidkit/project/impl/layer_factories.py` | `PushFactory`, `PanFactory`, `SpotlightFactory`, `BracketFactory`, `LoupeFactory`, `SplitFactory` (khóa đọc qua `spec.extra`, `options_of`) | Authoritative | `27711f60` |
| `tools/vidkit/vidkit/project/impl/card_factory.py` | khóa của FX-07 | Authoritative | `27711f60` |
| `tools/vidkit/docs/USAGE.md` §4 | ý nghĩa khóa (gạch đầu dòng và bảng FX) | Authoritative | `27711f60` |
| `tools/vidkit/vidkit/project/models/scene_model.py` | mặc định của các `*LayerSpec` | Reference | `27711f60` |
| `tools/vidkit/tests/module/architecture/test_classes.py` | `DATA_ALLOWLIST` (dòng 13) | Authoritative | `27711f60` |

### 1.4 Scope
- **In-scope:** tệp mới `tools/vidkit/vidkit/project/models/scene_keys.py`, `fx_keys_core.py`; một mục `DATA_ALLOWLIST`; xuất `KeySpec`, `fx_keys` qua `vidkit/project/__init__.py`; test `tools/vidkit/tests/module/project/test_scene_keys.py`.
- **Out-of-scope:** bộ đọc dùng danh mục (EPIC-029C); FX-08 trở đi (EPIC-029B).
- **Invariants to preserve:** không `dict` hay đối tượng có thể đổi ở cấp module (chỉ tuple các `KeySpec`); tệp ≤ 400 dòng; mỗi hàm công khai có docstring kèm `>>>`; không đổi hành vi nào của bộ đọc.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đủ | Mọi tên trong `TOP_KEYS`, `COMMON_LAYER_FIELDS` và `FX_FIELDS` của FX-01 đến FX-07 cũ, cộng các khóa đọc ở nhà máy lớp, có `KeySpec` | PRB-1 |
| CR-2 | Đúng | `kind` thuộc `KINDS`; `default` chỉ ghi khi đọc được trong mã | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. `scene_keys.py` có `KeySpec`, `KINDS`, chín bảng cấp và `FX_KEYS`, `fx_keys`; `fx_keys_core.py` có FX-01 đến FX-07. (CR-1)
- [ ] 2. Có `comment`, `schema`, `$schema` theo D-178 §3.1; FX-07 có `y`, `size`; FX-01 **không** có `focus`. (CR-1)
- [ ] 3. Test đơn vị xanh; test kiến trúc xanh. (CR-1)

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** D-178 §3.1.
- **Rationale:** D-178 §2.
- **Decision / authority reference:** [D-178](../../../../Docs/Decisions/D-178_vidkit-scene-key-catalogue-schema-and-includes.md).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `scene_keys.py` | `@dataclass(frozen=True) class KeySpec` với sáu trường của D-178 §3.1 và `__post_init__` ném `ValueError` khi `kind` không thuộc `KINDS`; `KINDS = ("number", "integer", "bool", "string", "rgb", "box", "point", "moment", "span", "list", "object", "any")` | Có lớp |
| 2 | `scene_keys.py` | Bảng `TOP_KEYS`: mọi tên của `TOP_KEYS` cũ (bộ đọc, dòng 35) cộng `comment`, `schema`, `$schema`. `SCENE_KEYS`: `name`, `source`, `cameras`, `layers`, `title`, `subtitles`, `subtitle`, `sfx`, `music`, `source_y`, `source_column`, `comment`. `CAMERA_KEYS`: `picture`, `keys`, `ease` (`choices=("smooth", "linear", "curve")`), `through`. `CAMERA_KEY_KEYS`: `t` (`moment`), `x`, `y`, `w` (`number`, `converted=True`). `TITLE_KEYS`: `text`, `at`, `until`, `size`. `SUBTITLE_KEYS`: `size`, `bottom`, `edge`, `highlight`. `SFX_KEYS`: `id`, `at`, `until`, `seconds`, `loop`, `fade`. `MUSIC_KEYS`: `id`, `below_db`, `from`, `until`, `fade`, `continue`. `COMMON_LAYER_KEYS`: `fx`, `source`, `span`, `source_y`, `source_column`, `comment`. `kind`, `default`, `converted` đọc từ các hàm `_parse_*` (ví dụ `_parse_title`: `size` `integer`, mặc định `64`, `converted=True`) | Chín bảng |
| 3 | `fx_keys_core.py` | `FX_KEYS_CORE = (("FX-01", (...)), ..., ("FX-07", (...)))`: với mỗi FX, mọi tên của `FX_FIELDS` cũ của FX đó, cộng mọi khóa mà nhà máy lớp của FX đó đọc qua `spec.extra`, `spec.get`, `options_of(...)` (ví dụ FX-01 `transparent`; FX-07 `y`, `size` đọc ở `_build_layer_spec_mid`). `doc` là một câu từ USAGE §4; khóa không có chữ ở USAGE thì `doc` tả điều mã làm với nó | FX-01 đến FX-07 |
| 4 | `scene_keys.py` | `from .fx_keys_core import FX_KEYS_CORE`; `FX_KEYS = FX_KEYS_CORE` (EPIC-029B cộng thêm `FX_KEYS_RICH`); `def fx_keys(fx: str) -> tuple[KeySpec, ...]` duyệt tuple. Docstring `>>> [k.name for k in fx_keys("FX-03")][:2]` | Có hàm |
| 5 | `test_classes.py` `DATA_ALLOWLIST` | Thêm `"project.KeySpec": "immutable value (EPIC-029, VK-98; owner Q-038)"` | Test kiến trúc xanh |
| 6 | `vidkit/project/__init__.py` | Xuất `KeySpec`, `fx_keys` (thêm vào `__all__`) | Nhập được |
| 7 | `test_scene_keys.py` | `test_every_kind_is_known_and_bad_kind_is_refused`; `test_no_duplicate_key_in_any_table`; `test_core_effects_cover_the_old_reader_lists` (với FX-01..07: `{k.name for k in fx_keys(fx)} >= set(dict(FX_FIELDS)[fx])`, `FX_FIELDS` nhập từ `scene_file_reader`); `test_fx01_has_no_focus_key` (docstring trích D-178 §3.1, Q-037) | 4 test xanh |
| 8 | `tools/vidkit` | `python run_tests.py` | unit, module, integration OK |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** một khóa có nhiều dạng giá trị trong mã: `kind="any"` và ghi các dạng trong `doc`. `default` khác nhau giữa bộ đọc và nhà máy lớp: ghi giá trị mà nhà máy lớp thực sự dùng và ghi vào Notes.
- **Stop conditions:** tệp sẽ quá 400 dòng (báo Planner để tách).

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/project/models/scene_keys.py`, `fx_keys_core.py` | Mới |
| `tools/vidkit/vidkit/project/__init__.py`, `tests/module/architecture/test_classes.py` | Xuất, ngoại lệ |
| `test_scene_keys.py` | Mới |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python -m unittest tests.module.project.test_scene_keys -v` (trong `tools/vidkit`) | 4 OK | Not done | Not done |
| 2 | `python -m unittest tests.module.project.test_scene_keys -v` (trong `tools/vidkit`) | `test_fx01_has_no_focus_key` OK | Not done | Not done |
| 3 | `python run_tests.py` | unit, module, integration OK | Not done | Not done |

- **Independent review:** Pending — [EPIC-029D](EPIC-029D_review-a-to-c.md).

## Notes (written when done)
