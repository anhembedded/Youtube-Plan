# EPIC-029F — Một cảnh nằm được trong tệp riêng (`{"include": ...}`), lỗi nêu đúng tệp, manifest băm cả tệp con

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** Medium — thứ tự gộp và băm đã định rõ; nhiều ca lỗi phải test.
**Readiness:** Blocked — chờ [EPIC-029D](EPIC-029D_review-a-to-c.md) (bộ đọc mới đã rà).
**Source:** Owner, 2026-11-29 (xem [Origin của epic](../README.md)).
**Risk:** 🟡 — đổi cách băm `scenes`: sai là mọi dự án báo `MANIFEST-STALE`.
**Size:** M
**Epic:** [EPIC-029](../README.md)
**Gate:** Implement · Toolkit
**Depends on:** EPIC-029C, EPIC-029D; [D-178](../../../../Docs/Decisions/D-178_vidkit-scene-key-catalogue-schema-and-includes.md) §3.4

---

## 1. Context and problem

### 1.1 Context
D-178 §1: tệp cảnh tới 7.221 dòng; đọc một cảnh là mở cả tệp. D-178 §3.4 định cách gộp, giới hạn đường dẫn và cách băm.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Tệp cảnh quá dài để đọc và sửa một cảnh | Một tệp cho cả video | VK-99 |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| [D-178](../../../../Docs/Decisions/D-178_vidkit-scene-key-catalogue-schema-and-includes.md) | §3.4 | Authoritative | Accepted |
| `tools/vidkit/vidkit/project/impl/scene_file_reader.py` | `read`, `_report_diagnostics` | Authoritative | sau C |
| `tools/vidkit/vidkit/project/impl/scene_file_guard.py` | `localize` | Authoritative | `27711f60` |
| `tools/vidkit/vidkit/project/impl/json_build_manifest.py` | `_inputs`, `_hash`, `write`, `check` (dòng 35 đến 105) | Authoritative | `27711f60` |
| `tools/vidkit/vidkit/project/impl/file_next_step_advisor.py` | dòng 33 đến 45 (gọi kiểm manifest) | Reference | `27711f60` |
| `tools/vidkit/tests/module/project/test_manifest.py` | test manifest có sẵn | Reference | `27711f60` |

### 1.4 Scope
- **In-scope:** tệp mới `project/impl/scene_includes.py`; `scene_file_reader.py`; `json_build_manifest.py`; test mới `tests/module/project/test_scene_includes.py`; `docs/USAGE.md` §4 (một gạch đầu dòng "Tách cảnh ra tệp"); `docs/CONTRACTS.md` §6 (luật băm `scenes`).
- **Out-of-scope:** lệnh tách (EPIC-029G); giản đồ manifest.
- **Invariants to preserve:** tệp không có `include` đọc ra như cũ và có băm như cũ; kiểm manifest không bao giờ ném vì tệp con; lỗi hiện có giữ chữ.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Tương đương | Tệp đã tách và chưa tách cho cùng `SceneFileSpec` | PRB-1 |
| CR-2 | An toàn | Manifest của 21 dự án thật không đổi trạng thái (không thành `MANIFEST-STALE`) | D-178 §3.4 |
| CR-3 | Lỗi rõ | Mỗi ca sai của §3.4 là `VidkitError` có `file` là tệp con và `fix` | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. `{"include": "scenes/SC-2.json"}` đọc được (một object hay một danh sách); `$lang`, `phrases` dùng như cũ. (CR-1)
- [ ] 2. Lỗi trong tệp con nêu tệp con; `include` ra ngoài thư mục, tuyệt đối, lồng, hay trong `$lang` là lỗi. (CR-1)
- [ ] 3. Băm `scenes` không đổi với tệp không `include`; đổi một tệp con thì `video-check` báo `MANIFEST-STALE`; xóa một tệp con thì kiểm manifest báo `MANIFEST-STALE`, không ném. (CR-1)

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** D-178 §3.4.
- **Rationale:** D-178 §2 (E).
- **Decision / authority reference:** [D-178](../../../../Docs/Decisions/D-178_vidkit-scene-key-catalogue-schema-and-includes.md).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `scene_includes.py` | `resolve_includes(raw, main) -> (merged, origins)`: duyệt `raw["scenes"]`; mục là dict có khóa `include` (và tùy `comment`, khóa khác là lỗi): kiểm đường dẫn (chuỗi, không bắt đầu bằng `/` hay chữ ổ đĩa, không có phần `..`; `(main.parent / rel).resolve()` nằm dưới `main.parent.resolve()`), đọc JSON (lỗi cú pháp: `VidkitError` có `file`=tệp con), nhận object hay list object; mục nào có `include` trong tệp con là lỗi; ghi `origins` một cặp `(tên cảnh, tệp con)` cho mỗi cảnh. Nếu thấy `include` bên trong một giá trị `{"$lang": ...}` của `scenes` hay của mục: lỗi. `include_files(main) -> tuple[Path, ...]`: cùng duyệt nhưng không ném (trả những tệp đọc được) | Có hàm |
| 2 | `scene_file_reader.py` `read` | Sau `json.loads`: `raw, origins = resolve_includes(raw, path)`; gọi `localize` cho phần không phải cảnh với `file=path` và cho từng cảnh với `file=` tệp gốc của nó (ghép lại thành `data`); truyền `origins` để `_parse_scene` đặt `file` của diagnostic là tệp gốc của cảnh | Lỗi nêu đúng tệp |
| 3 | `_report_diagnostics` | Dòng lỗi ghi `d.file` khi khác tệp chính (ví dụ `"scenes/SC-2.json: SC-2[layer 1] (key 'dim'): ..."`); `VidkitError(..., file=path)` giữ tệp chính | Chữ cũ giữ khi không `include` |
| 4 | `json_build_manifest.py` | `scenes_digest(main) -> str` theo D-178 §3.4 (không tệp con: `self._hash(main)`; có: SHA-256 của `main_bytes + b"\0" + rel.encode("utf-8") + b"\0" + child_bytes ...`, đổi `\r\n` thành `\n`, 12 ký tự đầu). `write` và `check` dùng `scenes_digest` cho đầu vào `scenes`; trong `check`, mọi lỗi đọc tệp con là băm khác | Băm cũ giữ |
| 5 | `test_scene_includes.py` | `test_split_and_unsplit_files_give_the_same_spec`; `test_errors_in_an_included_file_name_it`; `test_bad_include_paths_are_refused_with_a_fix` (`..`, tuyệt đối, lồng, trong `$lang`, khóa lạ cạnh `include`); `test_manifest_hash_is_unchanged_without_includes` (21 dự án thật: `scenes_digest == _hash`); `test_a_changed_or_missing_child_makes_the_manifest_stale_without_raising` | 5 test xanh |
| 6 | USAGE §4, CONTRACTS §6 | Gạch đầu dòng "Tách cảnh ra tệp (VK-99)": cú pháp, giới hạn, ví dụ; luật băm | Tài liệu |
| 8b | `tools/vidkit/docs/SPEC.md` | Thêm ngay sau hàng `VK-97` (hay sau hàng `VK-` lớn nhất đã có) hàng `VK-99` chép nguyên từ khối mã "Hàng SPEC" ở D-178 §4; docstring của ít nhất một test mới nêu `VK-99` (test truy vết đòi mỗi `VK` có test) | Test truy vết xanh |
| 7 | `tools/vidkit` | `python run_tests.py`; `python -m vidkit video-check` trên 3 dự án thật | OK; không `MANIFEST-STALE` mới |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** `localize` không nhận một cảnh riêng lẻ (cần cả tệp): gọi nó trên `{"scenes": [cảnh]}` và lấy lại cảnh; ghi vào Notes.
- **Stop conditions:** bước 7 có dự án thật đổi trạng thái manifest; `scene_file_reader.py` quá 400 dòng.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/project/impl/scene_includes.py` | Mới |
| `tools/vidkit/vidkit/project/impl/scene_file_reader.py`, `json_build_manifest.py` | Gộp, băm |
| `tools/vidkit/tests/module/project/test_scene_includes.py` | Mới |
| `tools/vidkit/docs/USAGE.md`, `CONTRACTS.md` | Ghi |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python -m unittest tests.module.project.test_scene_includes -v` (trong `tools/vidkit`) | 5 OK | Not done | Not done |
| 2 | `python -m unittest tests.module.project.test_scene_includes -v` (trong `tools/vidkit`) | 5 OK | Not done | Not done |
| 3 | `python -m unittest tests.module.project.test_scene_includes -v` (trong `tools/vidkit`) | 5 OK | Not done | Not done |
| — | `python run_tests.py`; `python ../../.github/scripts/check_docs.py --diff` | OK; 0 phát hiện | Not done | Not done |

- **Independent review:** Pending — [EPIC-029H](EPIC-029H_review-e-to-g.md).

## Notes (written when done)
