# EPIC-031B — Lệnh `video-storyboard` ra tờ khung từng cảnh, ghi rõ khi thời gian là ước lượng

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** Medium — một lệnh và một bộ vẽ tờ theo mô tả.
**Readiness:** Ready — [EPIC-031A](../completed/EPIC-031A_estimated-timing-and-silent-audio.md) đã xong; owner đã duyệt `project.StoryboardOptions` (Q-038, SRC-522).
**Source:** Owner, 2026-11-29 (xem [Origin của epic](../README.md)).
**Risk:** 🟢 — lệnh mới, không đụng đường dựng cũ.
**Size:** M
**Epic:** [EPIC-031](../README.md)
**Gate:** Implement · Toolkit
**Depends on:** EPIC-031A; Q-038 (đã duyệt); [D-180](../../../../Docs/Decisions/D-180_vidkit-storyboard-with-estimated-timing.md) §3.2

---

## 1. Context and problem

### 1.1 Context
D-180 §3.2. Cổng storyboard của owner (D-119) cần một khung mỗi cảnh trước khi có giọng.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Storyboard trước giọng là việc tay | Không có lệnh | VK-101, D-119 |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| [D-180](../../../../Docs/Decisions/D-180_vidkit-storyboard-with-estimated-timing.md) | §3.2, §3.5 | Authoritative | Accepted |
| `tools/vidkit/vidkit/project/impl/video_frame_cli.py` | `StandardFrameCommand.run` (cách vẽ khung, `still_only`) | Authoritative | `27711f60` |
| `tools/vidkit/vidkit/qa/impl/grid_sheet_maker.py` | cách vẽ tờ và chữ nhãn (phông) | Reference | `27711f60` |
| `tools/vidkit/vidkit/qa/contracts/review.py` | `SheetMaker` làm mẫu cổng | Reference | `27711f60` |
| Sau A: `EstimatedSubtitleReader`, `SilentAudioPlanner`, `compose_video(subtitles=, audio_planner=)`, `script_readers(pack)`, `BuiltVideo.scene_spans` | các tên đã nêu ở cột đầu | Authoritative | theo commit của task trước |

### 1.4 Scope
- **In-scope:** `qa/contracts/storyboard.py` (cổng `StoryboardSheet`), `qa/impl/pillow_storyboard_sheet.py`, xuất ở `vidkit/qa/__init__.py`; `project/impl/video_storyboard_cli.py`; `StoryboardOptions` (`options.py`), cổng `StoryboardCommand` (`commands.py`), mục `DATA_ALLOWLIST`; đăng ký ở `cli.py`; test `tests/unit/qa/test_storyboard_sheet.py`, `tests/integration/test_video_storyboard.py`; USAGE §2; `docs/modules/qa.md`.
- **Out-of-scope:** `--scenes` (C).
- **Invariants to preserve:** không ghi hay xóa `build-manifest.json`; không đổi tệp đầu vào nào; `qa` không nhập `project`; hàm ≤ 40 dòng.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Chạy không giọng | Dự án mẫu không SRT, giọng, tiếng động cho ra tờ | PRB-1 |
| CR-2 | Trung thực | Tờ ước lượng có dải `ESTIMATED TIMING` | D-180 §3.2 |

## 3. Acceptance criteria
- [ ] 1. `video-storyboard <dự án> [--estimate] [--rate] [--per-scene 1..4] [--out] [--repo] [--json]` theo D-180 §3.2. (CR-1)
- [ ] 2. Thư mục ra `build/storyboard/` hay `build/storyboard_estimated/`; `frames/<cảnh>_<k>.png`; trang tối đa 24 khung. (CR-1)
- [ ] 3. Manifest và đầu vào không đổi byte (test). (CR-1)

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** D-180 §3.2.
- **Rationale:** D-180 §2.
- **Decision / authority reference:** [D-180](../../../../Docs/Decisions/D-180_vidkit-storyboard-with-estimated-timing.md).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `qa/contracts/storyboard.py` | `class StoryboardSheet(ABC)`: `make(self, frames: Sequence[tuple[Path, str]], out: Path, banner: str \| None) -> tuple[Path, ...]` (docstring: viết `storyboard_01.png`... vào `out`, mỗi khung đúng một trang) | Cổng |
| 2 | `qa/impl/pillow_storyboard_sheet.py` | `PillowStoryboardSheet(per_page=24, thumb_width=360, columns=None)`: `columns` `None` thì 6 cho khung dọc (cao > rộng), 4 cho khung ngang; ảnh thu theo `thumb_width` giữ tỉ lệ; dưới mỗi ảnh nhãn chữ; `banner` khác `None` thì dải đầu trang nền đỏ sẫm chữ trắng; phông như `GridSheetMaker` | Lớp |
| 3 | `video_storyboard_cli.py` | Theo mẫu `video_frame_cli.py`. `run`: nạp dự án và gói; `estimated = options.estimate or not project.subtitles.is_file()`; `voices, marks = script_readers(pack)`; `subtitles = EstimatedSubtitleReader(voices, marks, project.script, project.lang, pack.pacing, options.rate) if estimated else None`; `built, ctx, _ = compose_video(project, pack, motion=..., subtitles=subtitles, audio_planner=SilentAudioPlanner())`; đặt `still_only` như `video-frame`; với mỗi `span` của `built.scene_spans` và `k` trong `range(per_scene)`: `t = span.start + (k + 0.5) * (span.end - span.start) / per_scene`, kẹp dưới `built.seconds`, lưu `frames/<span.name>_<k>.png`; nhãn `f"{span.name} · {t:.1f} s"`; `banner = f"ESTIMATED TIMING - not the voice ({rate:g} syllables/s)" if estimated else None`; gọi `PillowStoryboardSheet().make(...)`; in đường dẫn từng trang (và `record_output("sheet", ...)`, `record_output("frame", ...)` nếu EPIC-030A đã có) | Lệnh |
| 4 | `options.py`, `commands.py`, `test_classes.py`, `cli.py` | `StoryboardOptions` (frozen: `folder`, `estimate: bool`, `rate: float \| None`, `per_scene: int = 1`, `scenes: Path \| None = None`, `out: Path \| None`, `repo: Path \| None`, `motion: MotionSettings`); `per_scene` ngoài 1..4 là lỗi có `fix`; `DATA_ALLOWLIST` thêm `"project.StoryboardOptions": "immutable value (EPIC-031, VK-101; owner Q-038)"`; đăng ký lệnh | Đăng ký |
| 5 | `test_storyboard_sheet.py` | `test_25_frames_make_two_pages_and_the_banner_is_drawn` (ảnh tổng hợp; trang 1 có 24 ô; điểm ảnh ở dải đầu trang có màu dải khi có `banner`, không có khi `None`) | Test |
| 6 | `test_video_storyboard.py` | `test_storyboard_without_voice_subtitles_or_sounds` (bản chép dự án mẫu như `test_sample_project.py`; xóa SRT, giọng, tệp tiếng động; chạy lệnh; có `build/storyboard_estimated/storyboard_01.png` và một khung mỗi cảnh); `test_storyboard_changes_no_input_and_no_manifest` (băm mọi tệp ngoài `build/` và `build-manifest.json` trước và sau: bằng nhau); `test_storyboard_with_real_subtitles_has_no_banner_folder` (có SRT: thư mục `build/storyboard/`) | 3 test |
| 7 | USAGE §2, `modules/qa.md` | Hàng `video-storyboard`: việc, tùy chọn, "tờ ước lượng chỉ để duyệt bố cục, không duyệt nhịp" | Tài liệu |
| 8 | `tools/vidkit` | `python run_tests.py` | OK |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** dự án mẫu không có tệp tiếng động để xóa: bỏ bước xóa đó, giữ phần còn lại.
- **Stop conditions:** lệnh cần ghi vào thư mục ngoài `build/`.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/qa/contracts/storyboard.py`, `qa/impl/pillow_storyboard_sheet.py`, `project/impl/video_storyboard_cli.py` | Mới |
| `project/models/options.py`, `contracts/commands.py`, `impl/cli.py`, `qa/__init__.py`, `tests/module/architecture/test_classes.py` | Đăng ký |
| `tests/unit/qa/test_storyboard_sheet.py`, `tests/integration/test_video_storyboard.py` | Mới |
| `docs/USAGE.md`, `docs/modules/qa.md` | Ghi |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1, 2 | `python -m unittest tests.unit.qa.test_storyboard_sheet tests.integration.test_video_storyboard -v` (trong `tools/vidkit`) | 4 OK | Not done | Not done |
| 3 | Cùng lệnh (`test_storyboard_changes_no_input_and_no_manifest`) | OK | Not done | Not done |
| — | `python run_tests.py`; `python ../../.github/scripts/check_docs.py --diff` | OK; 0 phát hiện | Not done | Not done |

- **Independent review:** Pending — [EPIC-031D](EPIC-031D_review-a-to-c.md).

## Notes (written when done)
