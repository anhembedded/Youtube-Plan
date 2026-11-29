# EPIC-029C — Bộ đọc `scenes.json` kiểm khóa và kiểu theo danh mục: hết 474 cảnh báo sai, sai kiểu không còn là traceback

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** Medium — sửa bộ đọc theo thiết kế; hai test quét AST theo mô tả.
**Readiness:** Blocked — chờ [EPIC-029A](EPIC-029A_key-catalogue-core.md), [EPIC-029B](EPIC-029B_key-catalogue-rich-effects.md).
**Source:** Owner, 2026-11-29 (xem [Origin của epic](../README.md)).
**Risk:** 🟡 — bộ đọc là đường của mọi lần dựng; lỗi kiểu mới có thể chặn một dự án đang chạy được.
**Size:** M
**Epic:** [EPIC-029](../README.md)
**Gate:** Implement · Toolkit
**Depends on:** EPIC-029A, EPIC-029B; [D-178](../../../../Docs/Decisions/D-178_vidkit-scene-key-catalogue-schema-and-includes.md) §3.2

---

## 1. Context and problem

### 1.1 Context
D-178 §1: 474 cảnh báo sai che một lỗi thật (FX-01 `focus`); giá trị sai kiểu gây `ValueError` thô.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Cảnh báo sai làm người đọc bỏ qua cảnh báo đúng | `FX_FIELDS` thiếu khóa | VK-42, VK-98 |
| PRB-2 | Sai kiểu ra traceback | `float()` không được bọc | VK-42 |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| [D-178](../../../../Docs/Decisions/D-178_vidkit-scene-key-catalogue-schema-and-includes.md) | §3.2 | Authoritative | Accepted |
| `tools/vidkit/vidkit/project/impl/scene_file_reader.py` | toàn tệp (340 dòng) | Authoritative | `27711f60` |
| `tools/vidkit/vidkit/project/models/scene_keys.py` | sau A, B | Authoritative | theo commit của task trước |
| `tools/vidkit/tests/module/project/test_scene_file_reader.py` | test hiện có | Reference | `27711f60` |
| `tools/vidkit/vidkit/project/impl/layer_factories.py`, `card_factory.py`, `gap_factories.py`, `plate_options.py`, `caption_factories.py` | nơi đọc khóa cho test hai chiều | Reference | `27711f60` |

### 1.4 Scope
- **In-scope:** tệp mới `tools/vidkit/vidkit/project/impl/scene_key_checker.py`; `scene_file_reader.py`; test mới `tools/vidkit/tests/module/project/test_scene_key_catalogue.py`; `KNOWN_DEFECTS` (một mục cho 474 cảnh báo sai, một mục cho traceback kiểu); `docs/SPEC.md` (thêm hàng `VK-98`, bước 8b).
- **Out-of-scope:** sửa `scenes.json` của video (FX-01 `focus` chờ owner, Q-037).
- **Invariants to preserve:** mọi lỗi hiện có vẫn là lỗi, cùng chữ; `SceneFileSpec` của 21 dự án thật đọc ra **bằng** trước khi sửa; `scene_file_reader.py` ≤ 400 dòng; hàm ≤ 40 dòng.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Hết cảnh báo sai | 21 dự án: 0 lỗi, 0 cảnh báo kiểu, cảnh báo khóa lạ chỉ còn 23 FX-01 `focus` | PRB-1 |
| CR-2 | Không traceback | Giá trị sai kiểu ở khóa `converted` cho `VidkitError` có `fix` | PRB-2 |
| CR-3 | Không lệch nữa | Test hai chiều và test mặc định xanh | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. `test_real_projects_have_only_the_known_warnings` xanh (CR-1).
- [ ] 2. `test_regression_a_wrong_type_is_a_reported_error_not_a_traceback` xanh. (CR-1)
- [ ] 3. `test_every_key_the_code_reads_is_in_the_catalogue_and_back` và `test_catalogue_defaults_match_the_specs` xanh. (CR-1)
- [ ] 4. `SceneFileSpec` của 21 dự án bằng trước khi sửa. (CR-1)

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** D-178 §3.2.
- **Rationale:** D-178 §2.
- **Decision / authority reference:** [D-178](../../../../Docs/Decisions/D-178_vidkit-scene-key-catalogue-schema-and-includes.md).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 0 | Mốc | Trước khi sửa: viết script nhỏ ở thư mục scratch đọc 21 `Docs/Niches/**/produce/*/scenes.json` bằng `SceneFileReader().read(path, lang)` (lang của `project.json` cạnh nó) và `pickle` các `SceneFileSpec` | Mốc |
| 1 | `scene_key_checker.py` (mới) | `check_keys(data, keys, file, scene, idx, diags)`: chuyển `_check_unknown_keys` cũ sang đây, nhận `tuple[KeySpec, ...]`. `check_kinds(data, keys, file, scene, idx, diags) -> bool`: với mỗi khóa có mặt, kiểm giá trị theo `kind` (bảng D-178 §3.1); sai thì thêm `Diagnostic("error" if spec.converted else "warning", file, scene, idx, k, f"key {k!r} should be {spec.kind}", <ví dụ>)`; trả `False` nếu có lỗi. Ví dụ theo kind: `number` → `"write a number, e.g. 0.6"` v.v. | Hai hàm có docstring `>>>` |
| 2 | `scene_file_reader.py` | `TOP_KEYS`, `COMMON_LAYER_FIELDS`, `FX_FIELDS` thành giá trị tính từ danh mục (`tuple(k.name for k in scene_keys.TOP_KEYS)`, ...). Xóa `_check_unknown_keys` (dùng `check_keys`). Ở `_parse_and_validate`, `_parse_scene`, `_parse_camera` (cả từng khóa camera), `_parse_title`, `_parse_sub_override`, `_parse_sfx`, `_parse_music`, `_parse_layer`: gọi `check_keys` và `check_kinds` với bảng của cấp đó **trước** khi đọc giá trị. Ở `_parse_layer`: nếu `check_kinds` trả `False` thì trả `BaseLayerSpec(fx)` không gọi `_build_layer_spec` | Bộ đọc dùng danh mục |
| 3 | `scene_file_reader.py` | Ở các hàm cấp cảnh, camera, tiêu đề, tiếng động, nhạc: nếu `check_kinds` trả `False`, trả spec với giá trị mặc định (không gọi `float()` trên giá trị sai) để các lỗi khác vẫn được gom | Không traceback |
| 4 | `test_scene_key_catalogue.py` (mới) | `test_real_projects_have_only_the_known_warnings`: như bước 0 nhưng gom `Diagnostic`; khẳng định 0 lỗi, 0 cảnh báo có chữ `should be`, và cảnh báo `unknown key` đúng là 23 cái `focus` FX-01 (`VP-012_en` 2, `VP-013_en` 21). `test_regression_a_wrong_type_is_a_reported_error_not_a_traceback`: `scenes.json` nhỏ có FX-03 `"dim": "x"` và camera `"x": "a"`; `read` ném `VidkitError` nêu cả hai khóa, có `fix` | 2 test |
| 5 | `test_scene_key_catalogue.py` | `test_every_key_the_code_reads_is_in_the_catalogue_and_back`: dùng `ast` đọc `scene_file_reader.py` và năm tệp nhà máy ở §1.3; gom chuỗi hằng là đối số thứ nhất của `.get(...)`, chỉ số của `s[...]`/`spec[...]`, vế trái của `"k" in s`, và tên đối số `numbers=`/`texts=` của `options_of(...)` nếu có; gắn mỗi chuỗi với FX bằng tên lớp nhà máy (bảng `FACTORY_FX` viết trong test, ví dụ `"PushFactory": "FX-01"`) hay hàm `_build_*` của bộ đọc. (a) Mỗi chuỗi gắn với FX phải có trong `fx_keys(fx)`; (b) mỗi khóa của danh mục phải có trong tập đã gom, trừ `EXEMPT = {"comment", "$schema", "schema", "map", "source", "span", "fx", "source_y", "source_column"}` | Hai chiều |
| 6 | `test_scene_key_catalogue.py` | `test_catalogue_defaults_match_the_specs`: với mỗi FX có lớp spec riêng, `spec = parse_layer_spec({"fx": fx})`; với mỗi `KeySpec` có `default` khác `None` và `hasattr(spec, k.name)`: `getattr(spec, k.name) == k.default` (so tuple với list bằng `tuple(...)`) | Mặc định đúng |
| 7 | `test_traceability.py` `KNOWN_DEFECTS` | Hai mục: `"474 unknown-key warnings on documented keys hid a real one (scan of 21 projects, D-178, 2026-11-29)": ("test_real_projects_have_only_the_known_warnings", None)`; `"a wrong value type stopped the reader with a raw ValueError (D-178 review, 2026-11-29)": ("test_regression_a_wrong_type_is_a_reported_error_not_a_traceback", None)` | Truy vết xanh |
| 8 | Mốc | Đọc lại 21 dự án, so với `pickle` bước 0 | Bằng nhau |
| 8b | `tools/vidkit/docs/SPEC.md` | Thêm ngay sau hàng `VK-97` (hay sau hàng `VK-` lớn nhất đã có) hàng `VK-98` chép nguyên từ khối mã "Hàng SPEC" ở D-178 §4; docstring của ít nhất một test mới nêu `VK-98` (test truy vết đòi mỗi `VK` có test) | Test truy vết xanh |
| 9 | `tools/vidkit` | `python run_tests.py` | OK |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** bước 4 thấy cảnh báo kiểu trên dự án thật: kind của danh mục sai (sửa `KeySpec` cho đúng giá trị đang dùng, kind rộng hơn) và ghi vào Notes. Test hai chiều thấy khóa mã đọc mà danh mục thiếu: thêm `KeySpec` vào danh mục. Thấy khóa danh mục có mà mã không đọc (ngoài `EXEMPT`): bỏ khỏi danh mục, ghi vào Notes.
- **Stop conditions:** bước 4 thấy **lỗi** trên một dự án thật (sẽ chặn dựng video đó): dừng, báo Planner; bước 8 khác; `scene_file_reader.py` quá 400 dòng mà không tách được sang `scene_key_checker.py`.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/project/impl/scene_key_checker.py` | Mới |
| `tools/vidkit/vidkit/project/impl/scene_file_reader.py` | Dùng danh mục |
| `tools/vidkit/tests/module/project/test_scene_key_catalogue.py`, `tests/module/architecture/test_traceability.py` | Test |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python -m unittest tests.module.project.test_scene_key_catalogue -v` (trong `tools/vidkit`) | 4 OK | Not done | Not done |
| 2 | `python -m unittest tests.module.project.test_scene_key_catalogue -v` (trong `tools/vidkit`) | 4 OK | Not done | Not done |
| 3 | `python -m unittest tests.module.project.test_scene_key_catalogue -v` (trong `tools/vidkit`) | 4 OK | Not done | Not done |
| 4 | Script bước 8 | Bằng nhau | Not done | Not done |
| — | `python run_tests.py`; `python ../../.github/scripts/check_docs.py --diff` | OK; 0 phát hiện | Not done | Not done |

- **Independent review:** Pending — [EPIC-029D](EPIC-029D_review-a-to-c.md).

## Notes (written when done)
