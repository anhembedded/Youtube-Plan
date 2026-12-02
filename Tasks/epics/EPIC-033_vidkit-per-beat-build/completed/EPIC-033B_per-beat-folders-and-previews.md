# EPIC-033B — Mỗi beat một thư mục `scenes/SC-n/` có `scene.json` và `preview.png`; xem trước được riêng từng beat

**Status:** ✅ Done (2026-11-29)
**Task type:** Execution
**Reasoning demand:** Low — hai tùy chọn mới ở hai lệnh có sẵn, đã nêu tên hàm.
**Readiness:** Ready — DoR-1..7 đủ; không thêm lớp vào `VK-49` (chỉ thêm trường vào `SplitOptions`, `StoryboardOptions`).
**Source:** Owner, 2026-11-29 (xem [Origin của epic](../README.md)).
**Risk:** 🟢 — mặc định giữ hành vi cũ.
**Size:** S
**Epic:** [EPIC-033](../README.md)
**Gate:** Implement · Toolkit
**Depends on:** [D-188](../../../../Docs/Decisions/D-188_vidkit-per-beat-folders-and-frame-segment-cache.md) §3.1

---

## 1. Context and problem

### 1.1 Context
D-188 §3.1. `video-scenes-split` (`project/impl/video_scenes_split_cli.py`) ghi phẳng `scenes/<tên>.json` (dòng 49, `_plan_targets`). `video-storyboard` (`project/impl/video_storyboard_cli.py`) vẽ mọi cảnh vào `build/storyboard*/`.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | AI sửa một beat không có ảnh của riêng beat đó cạnh tệp JSON | Tệp phẳng; ảnh xem trước nằm trong `build/` | VK-102 |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| [D-188](../../../../Docs/Decisions/D-188_vidkit-per-beat-folders-and-frame-segment-cache.md) | §3.1, §4 (khối "Hàng SPEC", hàng `VK-102`) | Authoritative | Accepted |
| `tools/vidkit/vidkit/project/impl/video_scenes_split_cli.py` | `add_split_arguments` (dòng 21 đến 30), `_plan_targets` (dòng 40 đến 56), `run_video_scenes_split` | Authoritative | `bf8938bc` |
| `tools/vidkit/vidkit/project/impl/video_storyboard_cli.py` | `add_storyboard_arguments` (dòng 32 đến 38), lệnh `run` (vòng vẽ khung từng cảnh) | Authoritative | `bf8938bc` |
| `tools/vidkit/vidkit/project/models/options.py` | `StoryboardOptions` (dòng 278), `SplitOptions` (dòng 291) | Authoritative | `bf8938bc` |
| `tools/vidkit/tests/module/project/test_video_scenes_split.py`, `tests/integration/test_video_storyboard.py` | test có sẵn làm mẫu | Reference | `bf8938bc` |
| `.gitignore` (gốc repo) | mẫu bỏ qua hiện có | Authoritative | `bf8938bc` |

### 1.4 Scope
- **In-scope:** hai lệnh trên, `options.py`, `.gitignore`, test mới trong hai tệp test trên, hàng `VK-102` của `SPEC.md`, `USAGE.md` §2 (hai hàng), hướng dẫn `use-vidkit` bước 3 (một câu).
- **Out-of-scope:** đệm khung (các task sau).
- **Invariants to preserve:** không có tùy chọn mới thì hai lệnh chạy như cũ từng byte; `--layout folders` cho cùng `SceneFileSpec` như tệp chưa tách ở mọi ngôn ngữ; hàm ≤ 40 dòng; tệp ≤ 400 dòng.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đúng bố cục | `scenes/SC-1/scene.json`... và `include` trỏ tới đó; spec không đổi | PRB-1 |
| CR-2 | Ảnh đúng chỗ | `--previews` ghi `scenes/<tên>/preview.png`; Git bỏ qua | PRB-1 |

## 3. Acceptance criteria
- [x] 1. `video-scenes-split <dự án> --layout folders` ghi `scenes/<tên>/scene.json` và `include` tương ứng; `SceneFileSpec` trước và sau bằng nhau. (CR-1)
- [x] 2. `video-storyboard <dự án> --only SC-2 SC-3` chỉ vẽ hai cảnh đó; tên cảnh không có là lỗi có `fix`. (CR-1)
- [x] 3. `video-storyboard <dự án> --previews` ghi khung giữa của mỗi cảnh vào `scenes/<tên>/preview.png`; dự án tách phẳng hay chưa tách thì lỗi có `fix`; `git check-ignore` nhận đường dẫn đó. (CR-2)
- [x] 4. Hàng `VK-102` có trong `SPEC.md`, test truy vết xanh. (CR-1)

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** D-188 §3.1.
- **Rationale:** D-188 §2.
- **Decision / authority reference:** [D-188](../../../../Docs/Decisions/D-188_vidkit-per-beat-folders-and-frame-segment-cache.md).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `options.py` | `SplitOptions` thêm `layout: str = "flat"`; `StoryboardOptions` thêm `only: tuple[str, ...] = ()` và `previews: bool = False` (cuối lớp, có mặc định) | Trường mới |
| 2 | `video_scenes_split_cli.py` | `add_split_arguments`: `--layout` (`choices=("flat", "folders")`, mặc định `flat`). `_plan_targets` nhận `layout`: `folders` thì `target = base_dir / dir_name / stem / "scene.json"`, đường dẫn `include` là `f"{dir_name}/{stem}/scene.json"`; tạo thư mục cha trước khi ghi (`target.parent.mkdir(parents=True, exist_ok=True)`) | Bố cục thư mục |
| 3 | `video_storyboard_cli.py` | `--only` (`nargs="+"`, mặc định rỗng) và `--previews` (`store_true`). Trong `run`: `only` khác rỗng thì chỉ giữ các `span` có `span.name` thuộc `only`; tên không có trong `built.scene_spans` thì `VidkitError` có `fix` liệt kê tên cảnh. `previews`: đọc `scenes.json` thô; với mỗi cảnh, mục `include` phải có dạng `<dir>/<tên>/scene.json`, không thì `VidkitError` (`fix`: "split with `video-scenes-split --layout folders` first"); vẽ khung ở giữa khoảng của cảnh và lưu `<thư mục của tệp cảnh con>/preview.png`; vẫn ghi tờ storyboard như cũ | Hai tùy chọn |
| 4 | `.gitignore` | Thêm dòng `Docs/Niches/*/Videos/*/produce/*/scenes/*/preview.png` | Git bỏ qua |
| 5 | Test | `test_video_scenes_split.py`: `test_folder_layout_keeps_the_spec_and_writes_one_folder_per_scene`. `test_video_storyboard.py`: `test_only_draws_the_named_scenes_and_refuses_unknown_ones`; `test_previews_land_next_to_each_scene_file_and_need_the_folder_layout`. Docstring của test đầu nêu `VK-102` | 3 test xanh |
| 6 | `SPEC.md` | Thêm hàng `VK-102` chép nguyên từ khối "Hàng SPEC" ở D-188 §4, ngay sau hàng `VK-` lớn nhất | Truy vết xanh |
| 7 | `USAGE.md` §2, `.agents/skills/use-vidkit/SKILL.md` bước 3 | Ghi `--layout folders`, `--only`, `--previews`; một câu: "Muốn sửa từng beat: tách `--layout folders`, rồi `video-storyboard --previews` để có `preview.png` cạnh mỗi `scene.json`." | Tài liệu |
| 8 | `tools/vidkit` | `python run_tests.py`; từ gốc repo `python .github/scripts/check_docs.py` | OK; 0 phát hiện |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** `built.scene_spans` không có tên cảnh (chỉ có khoảng): lấy tên theo thứ tự cảnh trong `scenes.json`, ghi vào Notes.
- **Stop conditions:** test tương đương ở bước 5 đỏ; một test có sẵn đỏ.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/project/impl/video_scenes_split_cli.py`, `video_storyboard_cli.py`, `project/models/options.py` | Tùy chọn mới |
| `.gitignore` | Một dòng |
| `tools/vidkit/tests/module/project/test_video_scenes_split.py`, `tests/integration/test_video_storyboard.py` | 3 test |
| `tools/vidkit/docs/SPEC.md`, `USAGE.md`, `.agents/skills/use-vidkit/SKILL.md` | Ghi |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python -m unittest tests.module.project.test_video_scenes_split -v` (trong `tools/vidkit`) | OK | `test_video_scenes_split` OK | Pass |
| 2 | `python -m unittest tests.integration.test_video_storyboard -v` | `test_only_draws_the_named_scenes_and_refuses_unknown_ones` OK | `test_only_draws_the_named_scenes_and_refuses_unknown_ones` OK | Pass |
| 3 | `python -m unittest tests.integration.test_video_storyboard -v`; `git check-ignore -v Docs/Niches/X/Videos/Y/produce/VP-1_en/scenes/SC-1/preview.png` | OK; có dòng khớp | `test_previews_*` OK; `git check-ignore` khớp | Pass |
| 4 | `python -m unittest tests.module.architecture.test_traceability -v` | OK | `test_traceability` OK | Pass |

- **Independent review:** Completed — hai vòng, biên bản ở Notes (`EPIC-033E` đã hủy).

## Notes (written when done)
Rà độc lập theo `D-070` bởi một phiên có ngữ cảnh riêng, cùng loại model (độc lập về ngữ cảnh, không về model), ngày 2026-11-29:
- **Vòng 1: FAIL**, không lỗi chặn: lời hướng dẫn sửa không làm được với dự án tách phẳng; nhiều cảnh chung một thư mục ghi đè ảnh; JSON hỏng ra traceback; `--scenes` ghi đè ảnh của beat thật; `--only` ghi đè tờ đầy đủ; phép tính trong tệp số đo sai (tiết kiệm đúng là 38 đến 45 %). Đã sửa.
- **Vòng 2: PASS** cho các điểm đó, còn các điểm nhỏ: `scenes.json` sai dạng ra `AttributeError` (đã sửa sau vòng 2, kèm test, **chưa rà lại**).
- Còn mở: chưa test trường hợp có phụ đề thật mà không `--estimate` và thư mục ngoài `scenes/`; dự án ngôn ngữ thứ hai dùng chung tệp cảnh ghi đè ảnh xem trước (đã ghi ở USAGE).
