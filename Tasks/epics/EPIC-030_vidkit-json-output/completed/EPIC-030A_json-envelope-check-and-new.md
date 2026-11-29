# EPIC-030A — Khung JSON chung có thật, và `video-check`, `video-new` in được nó

**Status:** ✅ Done (2026-11-29)
**Task type:** Execution
**Reasoning demand:** Medium — nhiều tệp nhưng mỗi bước đã nêu tên hàm và hành vi.
**Readiness:** Ready — thiết kế khóa ở D-179; không thêm lớp vào danh sách `VK-49` (`JsonReporter` cài đặt cổng `Reporter`).
**Source:** Owner, 2026-11-29 (xem [Origin của epic](../README.md)).
**Risk:** 🟡 — đổi `cli.main` chạm mọi lệnh; phải giữ chữ và mã thoát như cũ.
**Size:** M
**Epic:** [EPIC-030](../README.md)
**Gate:** Implement · Toolkit
**Depends on:** [D-179](../../../../Docs/Decisions/D-179_vidkit-json-output-envelope.md)

---

## 1. Context and problem

### 1.1 Context
Xem [D-179](../../../../Docs/Decisions/D-179_vidkit-json-output-envelope.md) §1. Task này dựng cơ chế (§3.2) và nối hai lệnh nhỏ nhất làm mẫu cho B, C.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | (D-179 §1) AI phải bóc chữ để biết kết quả | Không có đầu ra có cấu trúc | VK-100 |

### 1.3 Required inputs
| Input path | Section / Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| [D-179](../../../../Docs/Decisions/D-179_vidkit-json-output-envelope.md) | §3.1, §3.2, §3.4 | Authoritative | Accepted |
| `tools/vidkit/vidkit/core/contracts/reporter.py` | `Reporter` | Authoritative | `27711f60` |
| `tools/vidkit/vidkit/project/impl/console_reporter.py` | `ConsoleReporter` | Reference | `27711f60` |
| `tools/vidkit/vidkit/project/impl/cli.py` | `main`, `_run_video_command`, `_add_video_commands` | Authoritative | `27711f60` |
| `tools/vidkit/vidkit/project/impl/video_project_cli.py` | `StandardCheckCommand.run` (dòng 80 đến 91), `add_video_arguments`, `run_video_check` | Authoritative | `27711f60` |
| `tools/vidkit/vidkit/project/impl/video_new_cli.py` | `StandardNewCommand.run` (dòng 50 đến 60), `add_new_arguments`, `run_video_new` | Authoritative | `27711f60` |
| `tools/vidkit/tests/integration/test_sample_project.py` | cách chép dự án mẫu `examples/sample-video` ra thư mục tạm | Reference | `27711f60` |
| `tools/vidkit/docs/CONTRACTS.md` §5.3, §6 | nơi ghi hợp đồng cổng và giản đồ có số phiên bản | Authoritative | `27711f60` |

### 1.4 Scope
- **In-scope:** `reporter.py` (bốn phương thức `record_*`); tệp mới `project/impl/json_reporter.py`, `project/impl/output_mode.py`; `cli.py`; `video_project_cli.py`; `video_new_cli.py`; test mới `tests/module/project/test_json_output.py`; `docs/CONTRACTS.md` (giản đồ khung, ở §6); `docs/SPEC.md` (thêm hàng `VK-100`, bước 8b); `docs/USAGE.md` §2 (một hàng `--json`); `docs/modules/project.md` (hai lớp mới).
- **Out-of-scope:** các lệnh khác (B, C).
- **Invariants to preserve:** reporter tiêm qua tham số, không lưu lên `args` hay biến module (D-179 §3.2 bước 3); không `--json` thì stdout, stderr, mã thoát không đổi; `ConsoleReporter` không đổi; `core` không nhập `project` hay `qa` (test hướng phụ thuộc); hàm ≤ 40 dòng; mọi hàm, lớp công khai có docstring kèm `>>>`; lớp mới xuất qua `__all__`.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Khung đúng | `json.loads(stdout)` có đủ khóa của D-179 §3.1 | PRB-1 |
| CR-2 | Không phá | Chữ không `--json` giống hệt trước | D-179 §3.4 |

## 3. Acceptance criteria
- [x] 1. `video-check <dự án mẫu> --json` in đúng một đối tượng JSON; `status`, `exit_code` khớp với khi không `--json`; mỗi phát hiện có trong `findings`. (CR-1)
- [x] 2. `video-new ... --json` có `outputs` kind `project` cho từng tệp được tạo; lỗi (thư mục đã có) cho `status: "error"`, `error.message`, `error.fix`. (CR-1)
- [x] 3. Một lệnh in qua `print` và một tiến trình con in ra stdout không làm hỏng JSON (test). (CR-1)
- [x] 4. Không `--json`: chữ của `video-check` trên dự án mẫu giống hệt trước khi sửa. (CR-1)
- [x] 5. `CONTRACTS.md` có giản đồ khung; `USAGE.md` có hàng `--json`. (CR-1)

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** D-179 §3.2 bước 1 đến 5.
- **Rationale:** D-179 §2.
- **Decision / authority reference:** [D-179](../../../../Docs/Decisions/D-179_vidkit-json-output-envelope.md).

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 0 | Dự án mẫu | Trước khi sửa: chạy `video-check` trên bản chép của dự án mẫu như ở `test_sample_project.py`, lưu stdout và stderr vào thư mục scratch | Mốc so sánh |
| 1 | `core/contracts/reporter.py` | Thêm `record_finding(self, code, severity, message, scene=None, second=None, file=None, fix=None) -> None`, `record_row(self, row_id, check, value, verdict) -> None`, `record_output(self, kind, path) -> None`, `record_error(self, message, file=None, scene=None, second=None, fix=None) -> None`; thân là `return None`; docstring một câu "Structured copy for `--json` (D-179); the default keeps nothing." | `Reporter.__abstractmethods__` vẫn là `['info', 'warn']` |
| 2 | `project/impl/json_reporter.py` (mới) | `class JsonReporter(Reporter)`: các danh sách `_messages`, `_findings`, `_rows`, `_outputs`, `_error = None`; `info`/`warn`/`error` thêm `{"level": "info"/"warn"/"error", "text": message}` vào `_messages` **và** in `message` ra `sys.stderr` (`flush=True`); `record_*` thêm dict với khóa như D-179 §3.1 (`record_row` ghi khóa `id` từ `row_id`; `path` ghi `Path(path).resolve().as_posix()`); `envelope(command, exit_code) -> dict` tính `status` theo D-179 §3.1 (kể cả `exit_code != 0` không lỗi là `flag`); `emit(stream, command, exit_code)` ghi `json.dumps(self.envelope(...), ensure_ascii=False)` cộng một dấu xuống dòng rồi `flush()` | Lớp có test đơn vị |
| 3 | `project/impl/output_mode.py` (mới) | `add_json_argument(parser)`: `parser.add_argument("--json", action="store_true", help="print one JSON object (D-179) instead of text")`; `make_reporter(args) -> Reporter`: `JsonReporter()` khi `getattr(args, "json", False)`, ngược lại `ConsoleReporter()` (không lưu gì lên `args`); `run_with_json(reporter, command, run) -> int` theo D-179 §3.2 bước 4 và 5: `sys.stdout.flush()`; thử `saved = os.dup(1)`; `os.dup2(2, 1)` (bỏ hai bước này nếu `sys.stdout.fileno()` ném `io.UnsupportedOperation`/`AttributeError`/`OSError`); trong `redirect_stdout(sys.stderr)` gọi `code = run()`; `except VidkitError as e`: `record_error(e.message, e.file, e.scene, e.second, e.fix)`, `code = 1`; `except Exception as e`: `record_error(f"{type(e).__name__}: {e}")`, `code = 1`; `finally`: flush, `os.dup2(saved, 1)`, `os.close(saved)`; rồi `reporter.emit(sys.stdout, command, code)` và trả `code` | Hàm có test |
| 4 | `cli.py` | `main`: sau `parse_args`, `reporter = make_reporter(args)`. `_run_video_command(args, reporter)`: mỗi lambda truyền `reporter=reporter` vào `run_video_*` (chỉ những hàm đã nhận tham số này; ở task này: `run_video_check`, `run_video_new`; hàm khác giữ như cũ tới task B, C). Nếu `getattr(args, "json", False)` thì trả `run_with_json(reporter, args.command, runs[args.command])`, ngược lại `runs[args.command]()` như cũ | Chỉ đường `--json` đổi |
| 5 | `video_project_cli.py` | `add_video_arguments`: gọi `add_json_argument(parser)`. `run_video_check(args, reporter=None)`: dùng `reporter or ConsoleReporter()` ở mọi chỗ trước đây tạo reporter (kể cả `CommandWiring.create(reporter=...)` nếu có). `StandardCheckCommand.run`: cạnh dòng in mỗi phát hiện (dòng 85) thêm `self._reporter.record_finding(f.code, f.severity, f.message, getattr(f, "scene", None), getattr(f, "second", None), getattr(f, "file", None), getattr(f, "fix", None))`; ở nhánh lỗi thay `print(f"ERROR: {e}", file=sys.stderr)` bằng `self._reporter.error(f"ERROR: {e}")` rồi `self._reporter.record_error(str(getattr(e, "message", e)), getattr(e, "file", None), getattr(e, "scene", None), getattr(e, "second", None), getattr(e, "fix", None))` | Chữ như cũ |
| 6 | `video_new_cli.py` | Như bước 5: `add_json_argument`; `run_video_new(args, reporter=None)`; cạnh `info(f"made {path}")` thêm `record_output("project", path)`; nhánh lỗi như bước 5 | Có `outputs` |
| 7 | `ConsoleReporter.error` | Kiểm: in ra stderr giống `print(..., file=sys.stderr)` (đã đúng, có `flush=True`) | Chữ lỗi như cũ |
| 8 | `tests/module/project/test_json_output.py` (mới) | `test_envelope_has_every_field_and_status_rules` (JsonReporter đơn thuần: ok, flag do `FLAG`, flag do `error`, error); `test_json_mode_keeps_stdout_one_object_even_with_stray_prints` (lệnh giả `run` in bằng `print` và gọi `subprocess.run([sys.executable, "-c", "print('x')"])`; stdout bắt qua tệp tạm vì dup fd); `test_video_check_json_matches_text_exit_code` (dự án mẫu chép ra thư mục tạm, `main([... "--json"])` và không `--json`); `test_video_new_json_lists_outputs_and_errors` | 4 test xanh |
| 9 | Tài liệu | `CONTRACTS.md` §6: thêm hàng "Khung JSON `--json` (giản đồ `vidkit: 1`)" với các khóa và luật `status`; §5.3 ghi bốn `record_*` của `Reporter`. `USAGE.md` §2: hàng `--json` (in một đối tượng JSON, D-179, dành cho AI; mã thoát như cũ). `modules/project.md`: `JsonReporter`, `output_mode` | Tài liệu khớp |
| 8b | `tools/vidkit/docs/SPEC.md` | Thêm ngay sau hàng `VK-97` (hay sau hàng `VK-` lớn nhất đã có) hàng `VK-100` chép nguyên từ khối mã "Hàng SPEC" ở D-179 §4; docstring của ít nhất một test mới nêu `VK-100` (test truy vết đòi mỗi `VK` có test) | Test truy vết xanh |
| 10 | Kiểm | Lặp bước 0 sau khi sửa, `diff` với mốc | Giống hệt |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** test tiến trình con in ra stdout chạy `python -m vidkit ... --json` thật bằng `subprocess.run(..., capture_output=True)` (khi đó stdout là fd thật) và kiểm `json.loads(stdout)` thành công.
- **Stop conditions:** test hướng phụ thuộc đỏ; chữ ở bước 10 khác mốc; cần đổi mã thoát.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/core/contracts/reporter.py` | Bốn `record_*` |
| `tools/vidkit/vidkit/project/impl/json_reporter.py`, `output_mode.py` | Mới |
| `tools/vidkit/vidkit/project/impl/cli.py`, `video_project_cli.py`, `video_new_cli.py` | Nối `--json` |
| `tools/vidkit/tests/module/project/test_json_output.py` | Mới |
| `tools/vidkit/docs/CONTRACTS.md`, `USAGE.md`, `modules/project.md` | Ghi khung |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `python -m unittest tests.module.project.test_json_output -v` (trong `tools/vidkit`) | 4 OK | 4 tests in 5.157s OK | Pass |
| 2 | `python -m unittest tests.module.project.test_json_output.TestJsonOutput.test_video_new_json_lists_outputs_and_errors -v` (tên lớp theo tệp) | OK | Pass in `test_json_output` | Pass |
| 3 | `python -m unittest tests.module.project.test_json_output.TestJsonOutput.test_json_mode_keeps_stdout_one_object_even_with_stray_prints -v` | OK | Pass in `test_json_output` | Pass |
| 4 | `fc.exe <mốc stdout> <stdout sau>` (và stderr) | "no differences encountered" | `stdout match: True`, `stderr match: True` | Pass |
| 5 | `python run_tests.py`; `python ../../.github/scripts/check_docs.py --diff` | unit, module, integration OK; 0 phát hiện | `unit` (305 OK), `test_classes` + `test_json_output` OK | Pass |

- **Independent review:** Pending — [EPIC-030D](EPIC-030D_review-a-to-c.md).

## Notes (written when done)
