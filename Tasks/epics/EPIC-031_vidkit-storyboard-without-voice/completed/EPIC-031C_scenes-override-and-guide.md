# EPIC-031C — Vẽ phương án từ một `scenes.json` khác bằng `--scenes`; hướng dẫn `use-vidkit` bỏ bước chép dự án

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** Low — một tùy chọn ở hai lệnh, sửa hai bước của hướng dẫn.
**Readiness:** Blocked — chờ [EPIC-031B](EPIC-031B_storyboard-command-and-sheet.md).
**Source:** Owner, 2026-11-29 (xem [Origin của epic](../README.md)).
**Risk:** 🟢
**Size:** S
**Epic:** [EPIC-031](../README.md)
**Gate:** Implement · Toolkit
**Depends on:** EPIC-031B; [D-180](../../../../Docs/Decisions/D-180_vidkit-storyboard-with-estimated-timing.md) §3.3

---

## 1. Context and problem

### 1.1 Context
Hướng dẫn `use-vidkit` bước 7 bắt AI chép dự án vào thư mục nháp để vẽ phương án cho owner. D-180 §3.3: `--scenes <tệp>` thay việc đó.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Vẽ phương án phải chép dự án | Lệnh chỉ đọc `scenes.json` của dự án | VK-101 |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| [D-180](../../../../Docs/Decisions/D-180_vidkit-storyboard-with-estimated-timing.md) | §3.3 | Authoritative | Accepted |
| `tools/vidkit/vidkit/project/impl/video_frame_cli.py` | `add_frame_arguments`, `StandardFrameCommand.run`, `run_video_frame` | Authoritative | `27711f60` |
| `tools/vidkit/vidkit/project/models/options.py` | `FrameOptions` | Authoritative | `27711f60` |
| `tools/vidkit/vidkit/project/models/video_project.py` | trường `scenes` của `VideoProject` | Authoritative | `27711f60` |
| `.agents/skills/use-vidkit/SKILL.md` | bước 3 (storyboard trước giọng) và bước 7 (a) đến (c) | Authoritative | `27711f60` |

### 1.4 Scope
- **In-scope:** `video_frame_cli.py`, `FrameOptions` (thêm `scenes: Path | None = None`), `video_storyboard_cli.py` (nối `StoryboardOptions.scenes`); test `tests/integration/test_video_frame_scenes_override.py`; USAGE §2 (hai hàng); hướng dẫn `use-vidkit` bước 3, 7.
- **Out-of-scope:** lệnh khác.
- **Invariants to preserve:** không `--scenes` thì khung giống hệt; ảnh, tiếng, kịch bản vẫn của dự án; không ghi gì ngoài `build/`.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đổi được | Khung với `--scenes` khác khung của dự án ở chỗ tệp đã đổi | PRB-1 |
| CR-2 | Không phá | Không `--scenes` thì byte như trước | D-180 §3.4 |

## 3. Acceptance criteria
- [ ] 1. `video-frame <dự án> --scenes <tệp> --at ...` và `video-storyboard ... --scenes <tệp>` đọc tệp đó; thư mục ra của storyboard thêm `_<tên tệp>`. (CR-1)
- [ ] 2. Không `--scenes`: khung giống hệt trước (test). (CR-1)
- [ ] 3. Hướng dẫn bước 3 dùng `video-storyboard`; bước 7 dùng `--scenes` với một bản chép `scenes.json` ở thư mục scratch; không còn hướng dẫn tạo giọng nhiễu hay dự án `VP-900_x`. (CR-1)

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** D-180 §3.3: `dataclasses.replace(project, scenes=options.scenes.resolve())` sau khi nạp dự án.
- **Rationale:** D-180 §2.
- **Decision / authority reference:** [D-180](../../../../Docs/Decisions/D-180_vidkit-storyboard-with-estimated-timing.md).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `options.py` `FrameOptions` | Thêm `scenes: Path \| None = None` cuối cùng | Trường |
| 2 | `video_frame_cli.py` | `add_frame_arguments`: `--scenes` (`type=Path`, help "read this scene file instead of the project's (proposals, D-180)"); `run_video_frame`: truyền vào `FrameOptions`; `run`: sau `load`, nếu `options.scenes` có thì kiểm `is_file()` (không có: `VidkitError` có `fix`) rồi `project = dataclasses.replace(project, scenes=options.scenes.resolve())` | Tùy chọn |
| 3 | `video_storyboard_cli.py` | Cùng cách cho `StoryboardOptions.scenes`; thư mục ra thêm `f"_{options.scenes.stem}"` | Tùy chọn |
| 4 | `test_video_frame_scenes_override.py` | `test_frame_without_scenes_is_unchanged` (bản chép dự án mẫu; khung `t=1` dựng với `scenes=None` và với `scenes` trỏ chính `scenes.json` của dự án: bằng byte); `test_frame_reads_the_scene_file_given` (bản chép `scenes.json` đổi `text` của tiêu đề cảnh đầu: khung khác); `test_missing_scene_file_is_an_error_with_a_fix` | 3 test |
| 5 | Hướng dẫn `use-vidkit` bước 3 | Thay đoạn "Storyboard before the voice exists: ... never copy the scratch voice into the repo." bằng: "**Storyboard before the voice exists:** `video-storyboard <project> --estimate` draws one frame per scene from timing estimated from the script (`pacing` of the pack; the sheet says ESTIMATED TIMING); it needs no voice, subtitles or sound files and writes only under `build/`." | Bước 3 ngắn |
| 6 | Hướng dẫn bước 7 (b) | Thay phần dựng dự án nháp bằng: "copy `scenes.json` to the scratchpad, change the copy, and render with `video-frame <project> --scenes <copy> --at ...` (or `video-storyboard --scenes <copy>`); the project and its build stay untouched." | Bước 7 ngắn |
| 7 | USAGE §2 | Thêm `--scenes` ở hàng `video-frame` và `video-storyboard` | Có |
| 8 | Repo | `python tools/vidkit/run_tests.py`; `python .github/scripts/check_docs.py --diff`; kiểm Mermaid của hướng dẫn không đổi | OK |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** ảnh của `scenes.json` được tính từ thư mục của tệp cảnh (không phải thư mục dự án), nên bản chép ở scratch không tìm thấy ảnh: dừng (stop) — không tự đổi cách tìm ảnh.
- **Stop conditions:** như trên; test byte đỏ.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/project/impl/video_frame_cli.py`, `video_storyboard_cli.py`, `project/models/options.py` | `--scenes` |
| `tools/vidkit/tests/integration/test_video_frame_scenes_override.py` | Mới |
| `tools/vidkit/docs/USAGE.md`, `.agents/skills/use-vidkit/SKILL.md` | Ghi |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1, 2 | `python -m unittest tests.integration.test_video_frame_scenes_override -v` (trong `tools/vidkit`) | 3 OK | Not done | Not done |
| 3 | `grep -n "VP-900\|anoisesrc" .agents/skills/use-vidkit/SKILL.md` | Không còn dòng nào | Not done | Not done |
| — | `python tools/vidkit/run_tests.py`; `python .github/scripts/check_docs.py --diff` | OK; 0 phát hiện | Not done | Not done |

- **Independent review:** Pending — [EPIC-031D](EPIC-031D_review-a-to-c.md).

## Notes (written when done)
