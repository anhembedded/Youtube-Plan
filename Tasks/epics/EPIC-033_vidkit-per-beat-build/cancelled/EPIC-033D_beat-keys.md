# EPIC-033D — Mỗi beat có một khóa nội dung: đổi gì làm khác hình của beat thì khóa đổi, đổi chỗ khác thì không

**Hủy (2026-11-29):** cổng [D-188](../../../../Docs/Decisions/D-188_vidkit-per-beat-folders-and-frame-segment-cache.md) §3.6 không đạt: tiết kiệm ước lượng khi sửa một beat là 38 đến 45 % pha vẽ và mã hóa, ngưỡng 50 % ([số đo](../../../../tools/vidkit/docs/benchmarks/2026-12_final-render-and-segment-cache.md) §3). Giữ tệp làm hồ sơ; làm tiếp cần một thiết kế mới.

**Status:** ❌ Cancelled (2026-11-29; cổng D-188 §3.6 không đạt)
**Task type:** Execution
**Reasoning demand:** Medium — gom tám nhóm dữ liệu theo danh sách đã khóa; nhiều ca test.
**Readiness:** Blocked — đã hủy.
**Source:** Owner, 2026-11-29 (xem [Origin của epic](../README.md)).
**Risk:** 🔴 — khóa thiếu một đầu vào thì đệm cũ được dùng và video sai mà không ai biết; test phải đổi từng đầu vào.
**Size:** M
**Epic:** [EPIC-033](../README.md)
**Gate:** Implement · Toolkit
**Depends on:** EPIC-033A, EPIC-033C; [D-188](../../../../Docs/Decisions/D-188_vidkit-per-beat-folders-and-frame-segment-cache.md) §3.3, §3.4

---

## 1. Context and problem

### 1.1 Context
D-188 §3.3 liệt kê tám nhóm dữ liệu của khóa và khóa của vùng chuyển cảnh. `built.scene` là một `SequentialScene` trần (`project/impl/project_scene_builder.py` dòng 87), có `slots`, `joins`, `scene_names`; khung thuần cảnh `k` là `[slots[k].start + joins[k-1].frames, slots[k].start + slots[k].frames)`.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Cần biết beat nào đổi mà không vẽ lại | Chưa có khóa theo beat | VK-103 |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| [D-188](../../../../Docs/Decisions/D-188_vidkit-per-beat-folders-and-frame-segment-cache.md) | §3.3, §3.4 (`BuiltVideo.scene_specs`) | Authoritative | Accepted |
| `tools/vidkit/vidkit/project/impl/project_video_builder.py` | `build` (đọc tệp cảnh, cue, khoảng cảnh) | Authoritative | `bf8938bc` |
| `tools/vidkit/vidkit/project/impl/project_scene_builder.py` | `build_scene` (dòng 61 đến 87), chỗ dời cue theo `span.start` (khoảng dòng 215) | Authoritative | `bf8938bc` |
| `tools/vidkit/vidkit/project/impl/scene_file_guard.py` | `localize` | Authoritative | `bf8938bc` |
| `tools/vidkit/vidkit/project/impl/scene_includes.py` | gộp tệp con (dữ liệu thô của từng cảnh) | Reference | `bf8938bc` |
| `tools/vidkit/vidkit/project/impl/json_build_manifest.py` | `_hash` (băm 12 ký tự, đổi dòng Windows) | Reference | `bf8938bc` |
| `tools/vidkit/vidkit/project/impl/render_adapters.py` | `make_sampler`, `make_blender` (tên lớp được chọn) | Reference | `bf8938bc` |
| `tools/vidkit/vidkit/project/models/video_build.py` | `BuiltVideo` | Authoritative | `bf8938bc` |

### 1.4 Scope
- **In-scope:** `project/impl/beat_keys.py` (mới); `BuiltVideo.scene_specs` và nơi điền nó ở `ProjectVideoBuilder.build`; test `tests/module/project/test_beat_keys.py`.
- **Out-of-scope:** dùng khóa khi dựng (F, G).
- **Invariants to preserve:** tạo `BuiltVideo` theo vị trí ở chỗ khác vẫn đúng (trường mới có mặc định, đặt cuối); không đổi đầu ra dựng; hàm ≤ 40 dòng (tách mỗi nhóm khóa ra một hàm nhỏ).

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Nhạy | Đổi từng đầu vào của D-188 §3.3 làm khóa của đúng beat đó đổi | PRB-1 |
| CR-2 | Không thừa | Đổi âm thanh, đổi độ dài một beat khác, chạy lại: khóa các beat còn lại không đổi | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. `beat_segments` trả các đoạn liền nhau phủ đúng `[0, frames)`, thứ tự khung, vùng chuyển cảnh tách riêng. (CR-1)
- [ ] 2. Mỗi nhóm 1 đến 8 của D-188 §3.3 có một test: đổi nó thì khóa beat đó đổi. (CR-1)
- [ ] 3. Đổi `sound_levels`, đổi độ dài của cảnh `SC-1`: khóa khung thuần của `SC-3` không đổi. (CR-2)
- [ ] 4. Hai lần gọi trên cùng đầu vào cho cùng khóa (ổn định). (CR-2)

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** D-188 §3.3.
- **Rationale:** D-188 §2.
- **Decision / authority reference:** [D-188](../../../../Docs/Decisions/D-188_vidkit-per-beat-folders-and-frame-segment-cache.md).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `video_build.py` `BuiltVideo` | Thêm `scene_specs: tuple = ()` cuối lớp | Trường mới |
| 2 | `ProjectVideoBuilder.build` | Đọc JSON thô của tệp cảnh (sau `resolve_includes`), `localize` từng cảnh như bộ đọc làm, điền `scene_specs=tuple((s["name"], s) for s in scenes_localized)`; cùng lúc giữ `spans` và `cues` sẵn có trong `BuiltVideo` (thêm `scene_spans` đã có; thêm `cues: tuple = ()` nếu chưa có) | `BuiltVideo` đủ dữ liệu |
| 3 | `beat_keys.py` | Hàm nhỏ mỗi nhóm: `_scene_part`, `_shared_part` (bỏ `scenes`, `sound_levels`, `voice_mean_db`, `music_below_db`, `loudness`), `_project_part` (bỏ `output`), `_files_part` (băm 12 ký tự như `_hash` của manifest; chuỗi trong JSON cảnh trỏ tới tệp có thật trong thư mục ảnh, thư mục dự án hay `tools/vidkit/cache/`; tên thư mục đệm từ `layer.footage_clips()` của các lớp thuộc cảnh trong `built.scene.placed_layers()` có `scene_name` trùng), `_timing_part`, `_render_part`, `_pack_part`, `_code_part` (băm mọi `.py` dưới gói `vidkit`, `sys.version`, `PIL.__version__`, numpy và cv2 nếu nhập được, dòng đầu `ffmpeg -version`; tính một lần mỗi lần gọi `beat_segments`) | Tám hàm |
| 4 | `beat_keys.py` | `beat_segments(built, project, pack, profile, sampler_name, blender_name) -> tuple[Segment, ...]`: với mỗi `k`, nếu `joins[k-1].frames > 0` thêm `Segment(f"{prev}>{name}", slots[k].start, joins[k-1].frames, join_key)`; rồi `Segment(name, slots[k].start + joins[k-1].frames, slots[k].frames - joins[k-1].frames, key)`. Một nhóm ném lỗi khi tính thì `key=None` cho beat đó (không ném ra ngoài) | Hàm chính |
| 5 | `test_beat_keys.py` | Dùng dự án mẫu `examples/sample-video` chép ra thư mục tạm, `compose_video` như `test_sample_project.py`. Test: `test_segments_cover_the_video_in_order`; tám test `test_changing_<nhóm>_changes_the_key` (đổi một giá trị của nhóm đó, dựng lại, so khóa); `test_sound_and_other_beat_length_do_not_change_this_key`; `test_keys_are_stable`. Docstring test đầu nêu `VK-103` | 11 test |
| 6 | `tools/vidkit` | `python run_tests.py` | OK |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** dự án mẫu chỉ có một cảnh hay không có chuyển cảnh: thêm cảnh và mục `join` vào bản chép trong test.
- **Stop conditions:** thấy một thứ làm đổi hình của beat mà D-188 §3.3 không có (ví dụ một lớp đọc tệp tự mình): ghi vào Notes và báo Planner để sửa D-188; không tự thêm nhóm.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/project/impl/beat_keys.py` | Mới |
| `tools/vidkit/vidkit/project/models/video_build.py`, `project_video_builder.py` | Trường mới |
| `tools/vidkit/tests/module/project/test_beat_keys.py` | Mới |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python -m unittest tests.module.project.test_beat_keys -v` (trong `tools/vidkit`) | `test_segments_cover_the_video_in_order` OK | Not done | Not done |
| 2 | Cùng lệnh: `python -m unittest tests.module.project.test_beat_keys -v` | 8 test `test_changing_*` OK | Not done | Not done |
| 3 | `python -m unittest tests.module.project.test_beat_keys -v` | `test_sound_and_other_beat_length_do_not_change_this_key` OK | Not done | Not done |
| 4 | `python -m unittest tests.module.project.test_beat_keys -v` | `test_keys_are_stable` OK | Not done | Not done |

- **Independent review:** Pending — [EPIC-033E](EPIC-033E_review-b-to-d.md).

## Notes (written when done)
