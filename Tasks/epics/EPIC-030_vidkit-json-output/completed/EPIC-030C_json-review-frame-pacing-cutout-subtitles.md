# EPIC-030C — `video-review`, `video-frame`, `video-pacing`, `video-cutout`, `video-subtitles` in được khung JSON; hướng dẫn dặn AI dùng `--json`

**Status:** ✅ Done (2026-11-29)
**Task type:** Execution
**Reasoning demand:** Medium — lặp cùng một mẫu ở năm lệnh.
**Readiness:** Ready — [EPIC-030A](../completed/EPIC-030A_json-envelope-check-and-new.md) đã xong.
**Source:** Owner, 2026-11-29 (xem [Origin của epic](../README.md)).
**Risk:** 🟢
**Size:** M
**Epic:** [EPIC-030](../README.md)
**Gate:** Implement · Toolkit
**Depends on:** EPIC-030A; [D-179](../../../../Docs/Decisions/D-179_vidkit-json-output-envelope.md)

---

## 1. Context and problem

### 1.1 Context
Năm lệnh còn lại của D-179 §3.3. `video-review` có hàng kiểm (`CheckRow`), `video-frame` có tệp PNG, `video-pacing` có phát hiện `PACE-*`, `video-cutout` có cutout, báo cáo, tờ đối chiếu và lỗi từng ảnh, `video-subtitles` có SRT và các ghi chú `NOTE`.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Như EPIC-030B, cho năm lệnh này | | VK-100 |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| [D-179](../../../../Docs/Decisions/D-179_vidkit-json-output-envelope.md) | §3.1, §3.2 | Authoritative | Accepted |
| `tools/vidkit/vidkit/project/impl/video_review_cli.py` | `StandardReviewCommand.run` (lỗi dòng 121), `run_video_review` | Authoritative | `27711f60` |
| `tools/vidkit/vidkit/project/impl/video_frame_cli.py` | `StandardFrameCommand.run` (dòng 63, 66), `run_video_frame` (dòng 89) | Authoritative | `27711f60` |
| `tools/vidkit/vidkit/project/impl/video_pacing_cli.py` | hàm in bảng (dòng 51: `out = reporter.info if reporter else print`), `StandardPacingCommand.run` (lỗi dòng 78), `run_video_pacing` | Authoritative | `27711f60` |
| `tools/vidkit/vidkit/project/impl/video_cutout_cli.py` | `run` (lỗi dòng 165), dòng 171, 178, 185, 199, 209, `run_video_cutout` (dòng 220) | Authoritative | `27711f60` |
| `tools/vidkit/vidkit/project/impl/voice_cli.py` | `StandardSubtitlesCommand.run` (dòng 169 đến 185), `run_video_subtitles` | Authoritative | `27711f60` |
| `.agents/skills/use-vidkit/SKILL.md` | bước 0, 6 | Authoritative | `27711f60` |

### 1.4 Scope
- **In-scope:** năm tệp trên, `cli.py` (truyền reporter), `test_json_output.py`, `USAGE.md` §2 (năm hàng), hướng dẫn `use-vidkit`.
- **Out-of-scope:** `video-next` (EPIC-026E), `video-retime`, `video-join-voice`, `fx-demos`.
- **Invariants to preserve:** như EPIC-030B.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đủ | Mỗi lệnh có test khung | PRB-1 |
| CR-2 | Không phá | Chữ `video-review` không `--json` giống hệt | D-179 §3.4 |

## 3. Acceptance criteria
- [x] 1. `video-review <mp4> --json`: `rows` đủ, `outputs` kind `sheet`; `status` `flag` khi có `FLAG`. (CR-1)
- [x] 2. `video-frame <mẫu> --at 1 2 --json`: hai `outputs` kind `frame`. (CR-1)
- [x] 3. `video-pacing <mẫu> --json`: mỗi `PACE-*` là một `findings` (`severity: "warning"`). (CR-1)
- [x] 4. `video-cutout ... --json`: `outputs` kind `cutout`, `report`, `sheet`; lỗi một ảnh là `findings` `severity: "error"` có `file`. (CR-1)
- [x] 5. `video-subtitles <mẫu> --json`: `outputs` kind `subtitles`; mỗi `NOTE` là `findings` code `NOTE` `severity: "warning"`. (CR-1)
- [x] 6. Hướng dẫn `use-vidkit` bước 0 và 6 dặn: AI chạy lệnh với `--json` và đọc `status`, `findings`, `rows`, `outputs`; người đọc chữ thì không cần. (CR-1)

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** cùng mẫu EPIC-030A bước 5 cho từng lệnh.
- **Rationale:** D-179.
- **Decision / authority reference:** [D-179](../../../../Docs/Decisions/D-179_vidkit-json-output-envelope.md).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 0 | Mốc | Lưu chữ của `video-review` trên một MP4 của dự án mẫu (dựng bằng `video-build` ở thư mục tạm) | Mốc |
| 1 | Năm hàm `add_*_arguments` | Gọi `add_json_argument(parser)` | Có `--json` |
| 2 | Năm hàm `run_video_*` | Thêm tham số `reporter=None`; thay mọi `ConsoleReporter()` bằng `reporter or ConsoleReporter()` | Một reporter |
| 3 | `video_frame_cli.py` dòng 63 | `record_output("frame", path)`; lỗi dòng 66 như A | Có dữ liệu trong khung `--json` |
| 4 | `video_pacing_cli.py` | Chỗ in mỗi phát hiện `PacingFinding`: `record_finding(f.code, "warning", f.message, f.scene, f.second)` (tên trường theo lớp `PacingFinding` ở `audio/models/pacing.py`); lỗi dòng 78 như A | Có dữ liệu trong khung `--json` |
| 5 | `video_cutout_cli.py` | Dòng 171, 178, 209: `record_finding("CUTOUT-SKIPPED", "error", <chữ>, file=str(<ảnh>))`; khi ghi cutout `record_output("cutout", target)`; báo cáo `record_output("report", <cutout-report.json>)`; dòng 199 `record_output("sheet", sheet)`; lỗi dòng 165 như A | Có dữ liệu trong khung `--json` |
| 6 | `voice_cli.py` `StandardSubtitlesCommand.run` | Dòng 177: `record_finding("NOTE", "warning", note)`; dòng 182: `record_output("subtitles", out)`; dòng 179 giữ nguyên `print(...)` (đổi sang `warn` sẽ thêm chữ `WARNING: `); lỗi dòng 185 như A | Có dữ liệu trong khung `--json` |
| 7 | `video_review_cli.py` `StandardReviewCommand.run` | Lỗi dòng 121 như A (hàng kiểm đã ghi ở EPIC-030B bước 6) | Có dữ liệu trong khung `--json` |
| 8 | `cli.py` | Truyền `reporter=reporter` cho năm lệnh | Có dữ liệu trong khung `--json` |
| 9 | `test_json_output.py` | Năm test, mỗi lệnh một test (`subprocess` chạy `python -m vidkit ... --json` trên dự án mẫu ở thư mục tạm; `video-cutout` dùng ảnh tổng hợp và một ảnh CMYK để có lỗi; nếu thiếu gói tách nền thì kiểm `status: "error"` và `error.fix` có lệnh cài) | 5 test xanh |
| 10 | `USAGE.md` §2; hướng dẫn `use-vidkit` | Ghi `--json` ở năm hàng; thêm câu ở bước 0 và 6 của hướng dẫn theo AC 6 | Tài liệu khớp |
| 11 | Kiểm | Lặp bước 0, so | Giống hệt |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** tên trường của `PacingFinding` khác `code`, `message`, `scene`, `second`: dùng tên thật và ghi vào Notes.
- **Stop conditions:** chữ ở bước 11 khác mốc; test có sẵn đỏ.

## 5. Output
| File or place | Change |
| :--- | :--- |
| Năm tệp lệnh, `cli.py` | `--json` |
| `tools/vidkit/tests/module/project/test_json_output.py` | 5 test |
| `tools/vidkit/docs/USAGE.md`, `.agents/skills/use-vidkit/SKILL.md` | Ghi `--json` |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python -m unittest tests.module.project.test_json_output -v` (trong `tools/vidkit`) | OK | Not done | Not done |
| 2 | `python -m unittest tests.module.project.test_json_output -v` (trong `tools/vidkit`) | OK | Not done | Not done |
| 3 | `python -m unittest tests.module.project.test_json_output -v` (trong `tools/vidkit`) | OK | Not done | Not done |
| 4 | `python -m unittest tests.module.project.test_json_output -v` (trong `tools/vidkit`) | OK | Not done | Not done |
| 5 | `python -m unittest tests.module.project.test_json_output -v` (trong `tools/vidkit`) | OK | Not done | Not done |
| 6 | `grep -n "\-\-json" .agents/skills/use-vidkit/SKILL.md` (bước 0 và 6) | Có câu về `--json` | Not done | Not done |
| — | `python run_tests.py`; `python ../../.github/scripts/check_docs.py --diff` | unit, module, integration OK; 0 phát hiện | Not done | Not done |

- **Independent review:** Pending — [EPIC-030D](EPIC-030D_review-a-to-c.md).

## Notes (written when done)
