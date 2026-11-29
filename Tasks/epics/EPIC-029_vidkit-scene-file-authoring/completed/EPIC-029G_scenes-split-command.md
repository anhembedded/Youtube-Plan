# EPIC-029G — Lệnh `video-scenes-split` tách `scenes.json` của một dự án thành mỗi cảnh một tệp mà không đổi gì của video

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** Low — một lệnh theo mẫu có sẵn, làm trên dữ liệu thô.
**Readiness:** Blocked — chờ [EPIC-029F](EPIC-029F_scene-include-files.md); owner đã duyệt `project.SplitOptions` (Q-038, SRC-522).
**Source:** Owner, 2026-11-29 (xem [Origin của epic](../README.md)).
**Risk:** 🟢 — không ghi đè; có kiểm tương đương.
**Size:** S
**Epic:** [EPIC-029](../README.md)
**Gate:** Implement · Toolkit
**Depends on:** EPIC-029F; Q-038 (đã duyệt); [D-178](../../../../Docs/Decisions/D-178_vidkit-scene-key-catalogue-schema-and-includes.md) §3.4

---

## 1. Context and problem

### 1.1 Context
Sau EPIC-029F, `include` đọc được; tách tay 30 cảnh dễ sai. D-178 §3.4 mô tả lệnh.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Tách tay dễ mất khóa hay đổi thứ tự | Việc lặp, dài | VK-99 |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| [D-178](../../../../Docs/Decisions/D-178_vidkit-scene-key-catalogue-schema-and-includes.md) | §3.4 (lệnh `video-scenes-split`) | Authoritative | Accepted |
| `tools/vidkit/vidkit/project/impl/video_new_cli.py` | mẫu lệnh | Reference | `27711f60` |
| `tools/vidkit/vidkit/project/impl/json_project_loader.py` | đọc `project.json` (`inputs.scenes`) | Reference | `27711f60` |
| `tools/vidkit/vidkit/project/impl/scene_includes.py` | sau F | Authoritative | theo commit của task trước |

### 1.4 Scope
- **In-scope:** `project/impl/video_scenes_split_cli.py` (mới), cổng `SplitCommand` (`commands.py`), `SplitOptions` (`options.py`), mục `DATA_ALLOWLIST`, đăng ký ở `cli.py`, test `tests/module/project/test_video_scenes_split.py`, USAGE §2.
- **Out-of-scope:** tách các dự án thật (owner hay người làm video quyết khi nào).
- **Invariants to preserve:** không ghi đè tệp có sẵn trừ khi `--force`; không đụng tệp ngoài thư mục dự án; dữ liệu thô (trước `localize`) được giữ nguyên, kể cả `$lang`.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Tương đương | `SceneFileSpec` trước và sau bằng nhau ở mọi ngôn ngữ của tệp | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. `video-scenes-split <dự án>` ghi `scenes/<tên cảnh>.json` và viết lại `scenes.json` với mục `include`, giữ mọi khóa khác và thứ tự. (CR-1)
- [ ] 2. Từ chối khi đã có `include`, khi tệp đích có sẵn (không `--force`), khi `inputs.scenes` trỏ ra ngoài thư mục dự án. (CR-1)
- [ ] 3. Test tương đương xanh trên bản chép của `VP-022_en` (và một dự án `vi` có `$lang`). (CR-1)

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** D-178 §3.4.
- **Rationale:** D-178 §2.
- **Decision / authority reference:** [D-178](../../../../Docs/Decisions/D-178_vidkit-scene-key-catalogue-schema-and-includes.md).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `video_scenes_split_cli.py` | `video-scenes-split <dự án> [--dir scenes] [--force] [--repo] [--json]`. Đọc `project.json`; tệp cảnh là `inputs.scenes` hay `scenes.json`; tệp đó phải nằm trong thư mục dự án, không thì lỗi có `fix` "split the project that owns <tệp>". Đọc JSON thô; có mục `include` thì lỗi. Tên tệp: `name` của cảnh, thay ký tự ngoài `[A-Za-z0-9_-]` bằng `-`; trùng tên thì lỗi. Ghi mỗi cảnh `json.dumps(cảnh, indent=2, ensure_ascii=False) + "\n"`, rồi viết lại tệp cảnh với `scenes` là `[{"include": "<dir>/<tên>.json"}, ...]`, cùng các khóa khác theo thứ tự cũ (dict của `json.loads` giữ thứ tự) | Lệnh chạy |
| 2 | `options.py`, `commands.py`, `test_classes.py`, `cli.py` | `SplitOptions` (frozen: `folder: Path`, `dir: str = "scenes"`, `force: bool = False`, `repo: Path \| None = None`); cổng `SplitCommand(ABC)`; `DATA_ALLOWLIST` thêm `"project.SplitOptions": "immutable value (EPIC-029, VK-99; owner Q-038)"`; đăng ký lệnh | Đăng ký |
| 3 | `test_video_scenes_split.py` | `test_split_keeps_the_spec_in_every_language` (chép `VP-022_en` và một dự án `vi` có `$lang` ra thư mục tạm; với mỗi ngôn ngữ xuất hiện trong `$lang` hay `phrases`, `SceneFileReader().read(..., lang)` trước và sau bằng nhau); `test_split_refuses_twice_existing_files_and_foreign_scene_files`; `test_split_writes_one_file_per_scene_and_keeps_other_keys` | 3 test xanh |
| 4 | USAGE §2 | Hàng `video-scenes-split`: việc, tùy chọn, "sau khi tách, lần `video-make` kế tiếp báo `MANIFEST-STALE` vì băm `scenes` đổi; video ra không đổi" | Có |
| 5 | `tools/vidkit` | `python run_tests.py` | OK |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** không có dự án `vi` nào dùng `$lang` trong `scenes.json`: dùng một tệp nhỏ tự tạo có `$lang` trong test và ghi vào Notes.
- **Stop conditions:** test tương đương đỏ.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/project/impl/video_scenes_split_cli.py`; `contracts/commands.py`, `models/options.py`, `impl/cli.py` | Lệnh mới |
| `tools/vidkit/tests/module/project/test_video_scenes_split.py`, `tests/module/architecture/test_classes.py` | Test, ngoại lệ |
| `tools/vidkit/docs/USAGE.md` §2 | Hàng mới |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python -m unittest tests.module.project.test_video_scenes_split -v` (trong `tools/vidkit`) | 3 OK | Not done | Not done |
| 2 | `python -m unittest tests.module.project.test_video_scenes_split -v` (trong `tools/vidkit`) | 3 OK | Not done | Not done |
| 3 | `python -m unittest tests.module.project.test_video_scenes_split -v` (trong `tools/vidkit`) | 3 OK | Not done | Not done |
| — | `python run_tests.py`; `python ../../.github/scripts/check_docs.py --diff` | OK; 0 phát hiện | Not done | Not done |

- **Independent review:** Pending — [EPIC-029H](EPIC-029H_review-e-to-g.md).

## Notes (written when done)
