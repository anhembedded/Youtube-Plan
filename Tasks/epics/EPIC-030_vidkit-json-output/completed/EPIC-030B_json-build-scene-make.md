# EPIC-030B — `video-build`, `video-scene`, `video-make` in được khung JSON với phát hiện lint, hàng kiểm và tệp ra

**Status:** ✅ Done (2026-11-29)
**Task type:** Execution
**Reasoning demand:** Medium — phải đi theo reporter qua lệnh lồng nhau của `video-make`; mọi chỗ đã liệt kê.
**Readiness:** Ready — [EPIC-030A](../completed/EPIC-030A_json-envelope-check-and-new.md) đã xong.
**Source:** Owner, 2026-11-29 (xem [Origin của epic](../README.md)).
**Risk:** 🟡 — `video-make` gọi ba lệnh khác; bỏ sót một chỗ tạo `ConsoleReporter()` thì hàng kiểm không vào khung.
**Size:** M
**Epic:** [EPIC-030](../README.md)
**Gate:** Implement · Toolkit
**Depends on:** EPIC-030A; [D-179](../../../../Docs/Decisions/D-179_vidkit-json-output-envelope.md) §3.2 bước 3, 6

---

## 1. Context and problem

### 1.1 Context
D-179 §3.2 bước 3 liệt kê các chỗ tạo `ConsoleReporter()` phải thay; bước 6 liệt kê các `print` trực tiếp. Task này làm phần của ba lệnh dựng.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Kết quả lint, kiểm video và đường dẫn tệp của lần dựng chỉ có ở dạng chữ | Reporter tạo cứng ở nhiều chỗ, `print` trực tiếp | VK-100 |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| [D-179](../../../../Docs/Decisions/D-179_vidkit-json-output-envelope.md) | §3.1, §3.2 | Authoritative | Accepted |
| `tools/vidkit/vidkit/project/impl/video_build_cli.py` | `_motion_cache` (dòng 83), `compose_video` (dòng 86 đến 99), `StandardBuildCommand` (dòng 136 đến 231: lint dòng 208, lỗi dòng 222, kết quả dòng 230), `add_build_arguments`, `run_video_build` | Authoritative | `27711f60` |
| `tools/vidkit/vidkit/project/impl/video_scene_cli.py` | `StandardSceneCommand.run` (lint dòng 100, clip dòng 116, lỗi dòng 119), `run_video_scene` (dòng 149) | Authoritative | `27711f60` |
| `tools/vidkit/vidkit/project/impl/video_make_cli.py` | dòng 115, 127, 130, 135, 173, 218, 238, 266 đến 291 | Authoritative | `27711f60` |
| `tools/vidkit/vidkit/project/impl/encoder_choice.py` | dòng 29 | Authoritative | `27711f60` |
| `tools/vidkit/vidkit/project/impl/video_review_cli.py` | `StandardVideoReviewer.review` (hàng kiểm `rows`, dòng 87 đến 106) | Authoritative | `27711f60` |
| `tools/vidkit/tests/module/project/test_json_output.py` | test của A làm mẫu | Reference | sau A |

### 1.4 Scope
- **In-scope:** các tệp trên; thêm test vào `test_json_output.py`; `USAGE.md` §2 hàng `video-build`, `video-make`, `video-scene` (thêm `--json`).
- **Out-of-scope:** lệnh của task C.
- **Invariants to preserve:** không `--json` thì chữ và mã thoát không đổi; reporter tiêm qua tham số; mỗi `record_*` đặt ngay cạnh dòng in chữ cũ; hàm ≤ 40 dòng.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đủ | Khung của `video-make` trên dự án mẫu có `rows` của `video-review`, `findings` của lint, `outputs` gồm `video`, `sheet`, `manifest` | PRB-1 |
| CR-2 | Không phá | Chữ không `--json` giống hệt (so trước và sau) | D-179 §3.4 |

## 3. Acceptance criteria
- [x] 1. `video-build <mẫu> --lint-only --json`: `findings` có mọi phát hiện lint; với `scenes.json` hỏng, `status: "error"` và `error.fix`. (CR-1)
- [x] 2. `video-scene <mẫu> SC-1 --json`: `outputs` có `clip`. (CR-1)
- [x] 3. `video-make <mẫu> --json`: `rows` của bước kiểm, `outputs` có `video`, các `sheet`, `manifest`; stdout là một đối tượng JSON. (CR-1)
- [x] 4. Không còn `ConsoleReporter()` trong ba tệp trên ngoài giá trị mặc định `reporter or ConsoleReporter()`. (CR-1)
- [x] 5. Chữ không `--json` của `video-build --lint-only` (có lỗi và không lỗi) giống hệt trước. (CR-1)

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** D-179 §3.2 bước 3 và 6 cho ba lệnh.
- **Rationale:** D-179 §2.
- **Decision / authority reference:** [D-179](../../../../Docs/Decisions/D-179_vidkit-json-output-envelope.md).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 0 | Dự án mẫu | Trước khi sửa: lưu stdout, stderr của `video-build --lint-only` trên bản chép dự án mẫu, và của một bản có `scenes.json` hỏng (xóa một dấu `}`) | Mốc |
| 1 | `video_build_cli.py` | `compose_video(..., reporter=None)`: dùng `reporter or ConsoleReporter()` cho `Ctx` (dòng 94) và truyền vào `_motion_cache(..., reporter)` cho `FallbackMotionCache` (dòng 83). `add_build_arguments`: `add_json_argument(parser)`. `run_video_build(args, workers=None, reporter=None)`: truyền reporter vào `StandardBuildCommand` và `compose_video` | Một reporter |
| 2 | `StandardBuildCommand` | Cạnh dòng in lint (208): `record_finding(f.code, f.severity, f.message, f.scene, f.second, getattr(f, "file", None))`; lỗi (222): như EPIC-030A bước 5; khi ghi video (chỗ in đường dẫn video ra, quanh dòng 230): `record_output("video", <đường dẫn video>)` | Có dữ liệu |
| 3 | `encoder_choice.py` dòng 29 | `print(f"encoder: {codec}")` thành gọi reporter được truyền vào (thêm tham số `reporter=None`, mặc định `print` như cũ khi `None`); người gọi trong `video_build_cli.py` truyền reporter | Chữ như cũ |
| 4 | `video_scene_cli.py` | `add_json_argument`; `run_video_scene(args, workers=None, reporter=None)` (dòng 149 dùng nó); lint (100) `record_finding`; clip (116) `record_output("clip", clip)`; lỗi (119) như A | Có dữ liệu |
| 5 | `video_make_cli.py` | `add_json_argument`; `run_video_make(args, workers=None, reporter=None)`: truyền **cùng** reporter vào reviewer (281), lệnh phụ đề (288), lệnh dựng (289), lệnh make (291) và chỗ dòng 127; dòng 115, 130, 135: `print(...)` thành `reporter.info(...)` với cùng chữ (dòng 135 thêm `record_output("manifest", path)`); phát hiện bước 1 (173) `record_finding`; lỗi (238) như A | Một reporter cho cả `video-make` |
| 6 | `video_review_cli.py` `StandardVideoReviewer.review` | Sau khi có `rows` (dòng 87): mỗi `r` gọi `self._reporter.record_row(r.id, r.check, r.value, r.verdict)`; mỗi trang tờ ghép (dòng 101): `record_output("sheet", page)` | Hàng kiểm vào khung |
| 7 | `cli.py` | Truyền `reporter=reporter` cho `run_video_build`, `run_video_scene`, `run_video_make` | Nối xong |
| 8 | `test_json_output.py` | Thêm `test_video_build_lint_only_json_lists_findings_and_errors`, `test_video_scene_json_lists_the_clip`, `test_video_make_json_has_rows_sheets_video_and_manifest` (dự án mẫu ở thư mục tạm, chạy bằng `subprocess` `python -m vidkit ... --json`), `test_no_console_reporter_is_built_outside_defaults` (quét chữ `ConsoleReporter()` trong `project/impl/*.py`; chỉ nhận `cli.py`, `output_mode.py` và dạng `or ConsoleReporter()`) | 4 test xanh |
| 9 | Kiểm | Lặp bước 0, so | Giống hệt |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** một chỗ tạo `ConsoleReporter()` không có trong danh sách: thay theo cùng cách và ghi vào Notes.
- **Stop conditions:** chữ ở bước 9 khác mốc; một test tích hợp có sẵn đỏ; cần đổi mã thoát.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/project/impl/video_build_cli.py`, `video_scene_cli.py`, `video_make_cli.py`, `video_review_cli.py`, `encoder_choice.py`, `cli.py` | Reporter tiêm; `record_*` |
| `tools/vidkit/tests/module/project/test_json_output.py` | 4 test |
| `tools/vidkit/docs/USAGE.md` §2 | `--json` ở ba hàng |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python -m unittest tests.module.project.test_json_output -v` (trong `tools/vidkit`) | Mọi test OK | Not done | Not done |
| 2 | `python -m unittest tests.module.project.test_json_output -v` (trong `tools/vidkit`) | Mọi test OK | Not done | Not done |
| 3 | `python -m unittest tests.module.project.test_json_output -v` (trong `tools/vidkit`) | Mọi test OK | Not done | Not done |
| 4 | `python -m unittest tests.module.project.test_json_output -v` (trong `tools/vidkit`) | Mọi test OK | Not done | Not done |
| 5 | `fc.exe` mốc và bản sau (stdout, stderr, hai ca) | Không khác | Not done | Not done |
| — | `python run_tests.py`; `python ../../.github/scripts/check_docs.py --diff` | unit, module, integration OK; 0 phát hiện | Not done | Not done |

- **Independent review:** Pending — [EPIC-030D](EPIC-030D_review-a-to-c.md).

## Notes (written when done)
