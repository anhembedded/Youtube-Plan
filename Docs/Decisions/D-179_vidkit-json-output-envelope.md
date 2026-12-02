# D-179 — `vidkit`: mọi lệnh có `--json` in một đối tượng JSON chung ra stdout; chữ cho người giữ nguyên

**Scope:** [EPIC-030](../../Tasks/epics/EPIC-030_vidkit-json-output/README.md)
**Date:** 2026-11-29
**Status:** Accepted
**Decided by:** Trợ lý, trong phạm vi bộ công cụ đã duyệt ở [D-067](D-067_video-toolkit-vidkit-python.md). Không thêm lớp nào vào danh sách ngoại lệ `VK-49`.

| Label | Meaning |
| :--- | :--- |
| ✅ Fact | đã xác nhận từ nguồn có tên, kèm ngày kiểm |
| 🤖 Assistant decision | trong phạm vi đã duyệt: trợ lý quyết, ghi lại và báo owner |

## 1. Context
- ✅ Fact (`main` `27711f60`, 2026-11-29): trong 15 lệnh, chỉ `video-bench` có `--format json`. Các lệnh khác in chữ: hàng `FLAG`/`REVIEW`, phát hiện lint, đường dẫn tệp, lỗi `ERROR: ...`. AI phải tự bóc chữ (một phần là tiếng Việt) để biết lệnh đạt hay không và tệp nằm đâu.
- ✅ Fact: dữ liệu đã có cấu trúc trong mã: `VidkitError` (`message`, `file`, `scene`, `second`, `fix`), `qa.Finding` (`code`, `message`, `scene`, `second`, `severity`, `file`), `qa.CheckRow` (`id`, `check`, `value`, `verdict`), `project.NextStep`.
- ✅ Fact: các lệnh in qua cổng `core.Reporter` (`info`, `warn`, `error`) và đôi chỗ gọi thẳng `print(...)`; `compose_video` tự tạo `ConsoleReporter` bên trong.
- [EPIC-026E](../../Tasks/epics/EPIC-026_vidkit-qc-and-handoff/incomplete/EPIC-026E_machine-readable-next.md) đã nhận phần `video-next --json`. Quyết định này đặt khung chung để 026E dùng lại.
- Một lần dựng mất vài phút, nên dùng qua MCP dễ hết thời gian chờ; AI đã có shell. Vì vậy không làm máy chủ MCP: một CLI có JSON ổn định là đủ, và sau này bọc MCP chỉ là một lớp mỏng gọi CLI.

## 2. Options
| Option | Benefit | Cost and risk |
| :--- | :--- | :--- |
| A. Máy chủ MCP | AI gọi hàm có kiểu | Thêm tiến trình chạy liên tục và giao diện thứ hai; hết giờ chờ với lệnh dựng dài; vẫn cần dữ liệu có cấu trúc bên dưới |
| B. Mỗi lệnh tự in JSON riêng | Nhanh cho từng lệnh | Mỗi lệnh một dạng; AI phải học 15 dạng |
| **C. Một khung JSON chung; lệnh ghi thêm dữ liệu có cấu trúc qua `Reporter`; chữ cho người giữ nguyên từng byte** | Một dạng; thêm dần theo lệnh; không phá người dùng hiện có | Mỗi lệnh phải gọi thêm `record_*` ở chỗ in kết quả |

## 3. Decision
🤖 Chọn **C** (`VK-100`).

### 3.1 Khung (giản đồ 1)
`--json` làm stdout chỉ chứa **một** đối tượng JSON, in khi lệnh kết thúc (kể cả khi lỗi):
```json
{
  "vidkit": 1,
  "command": "video-check",
  "status": "ok",
  "exit_code": 0,
  "error": null,
  "findings": [{"code": "LINT-OVERLAP", "severity": "warning", "message": "...", "scene": "SC-16", "second": 12.5, "file": null, "fix": null}],
  "rows": [{"id": "AU-1", "check": "Loudness", "value": "-14.1 LUFS", "verdict": "PASS"}],
  "outputs": [{"kind": "video", "path": "C:/.../build/VP-022_en.mp4"}],
  "messages": [{"level": "info", "text": "phase lint: 0.84 s"}]
}
```
- `status`: `"error"` khi lệnh dừng vì lỗi (`error` khác `null`); ngược lại `"flag"` khi có hàng `verdict == "FLAG"`, có phát hiện `severity == "error"`, hay `exit_code != 0`; ngược lại `"ok"`.
- `messages[].level`: `info`, `warn` hay `error`, theo phương thức `Reporter` đã gọi. `exit_code` là mã thoát thật, **không đổi** so với hiện nay.
- `error`: `{"message", "file", "scene", "second", "fix"}` lấy từ `VidkitError`; lỗi khác `VidkitError` thì chỉ có `message` (chuỗi của ngoại lệ), các trường khác `null`.
- `outputs[].kind`: một trong `video`, `audio`, `frame`, `sheet`, `clip`, `manifest`, `report`, `cutout`, `subtitles`, `project`, `schema`, `doc`. `path` là đường dẫn tuyệt đối viết bằng `/`.
- Thêm trường là tương thích; đổi hay bỏ trường phải tăng `vidkit`. Giản đồ của khung nằm ở `tools/vidkit/docs/CONTRACTS.md`.
- `video-next` (EPIC-026E) thêm trường `next` (`{"state", "message", "command"}`) vào cùng khung.

### 3.2 Cơ chế
1. `core.Reporter` có thêm bốn phương thức **không trừu tượng**, mặc định không làm gì: `record_finding(code, severity, message, scene=None, second=None, file=None, fix=None)`, `record_row(row_id, check, value, verdict)`, `record_output(kind, path)`, `record_error(message, file=None, scene=None, second=None, fix=None)`. `ConsoleReporter` không đổi, nên chữ in ra không đổi.
2. Lớp mới `JsonReporter(Reporter)` ở `tools/vidkit/vidkit/project/impl/json_reporter.py`: `info`, `warn`, `error` ghi vào `messages` với `level` **và** in chữ đó ra stderr (để người xem vẫn thấy tiến độ của lần dựng dài); `record_*` ghi vào danh sách; `envelope(command, exit_code) -> dict` dựng khung §3.1; `emit(stream, command, exit_code)` in `json.dumps(..., ensure_ascii=False)` một dòng.
3. **Một reporter cho một lần chạy, tiêm qua hàm khởi tạo** (không giữ trên `args`, không trạng thái ẩn). `cli.main` tạo reporter một lần: `JsonReporter()` khi `args.json`, ngược lại `ConsoleReporter()`, và truyền nó vào hàm chạy lệnh: mọi `run_video_*` nhận thêm tham số `reporter: Reporter | None = None` (`None` giữ `ConsoleReporter()` cho người gọi cũ và test) và truyền nó tới **mọi** chỗ đang tạo `ConsoleReporter()`. Danh sách chỗ tạo hiện nay (`27711f60`), phải thay hết: `video_build_cli.py` dòng 83 (`FallbackMotionCache`) và 94 (`Ctx` trong `compose_video`, thêm tham số `reporter`); `video_make_cli.py` dòng 127 (reviewer), 281 (reviewer), 288 (lệnh phụ đề), 289 (lệnh dựng), 291 (lệnh make); `video_frame_cli.py` dòng 89; `video_scene_cli.py` dòng 149; `video_cutout_cli.py` dòng 220; `run_video_check`, `run_video_new`, `run_video_review`, `run_video_pacing`, `run_video_subtitles` (đều đang tạo `ConsoleReporter()` hay `CommandWiring.create()` không reporter; `CommandWiring.create(reporter=...)` đã có). Một test kiến trúc kiểm không còn `ConsoleReporter()` nào trong `project/impl/*.py` ngoài `cli.py` và các giá trị mặc định `reporter or ConsoleReporter()`.
4. **Chuyển hướng ở cấp hệ điều hành.** Khi `args.json`: `sys.stdout.flush()`, `saved = os.dup(1)`, `os.dup2(2, 1)` (cả tiến trình con như ffmpeg, Node, tiến trình con của `ProcessPoolExecutor` và thư viện C in ra fd 1 cũng sang stderr), rồi chạy lệnh trong `contextlib.redirect_stdout(sys.stderr)`. Trong `finally`: `sys.stdout.flush()`, `os.dup2(saved, 1)`, `os.close(saved)`, rồi `emit` khung ra stdout. Khi `sys.stdout.fileno()` không dùng được (một số môi trường test), bỏ bước dup, chỉ dùng `redirect_stdout`.
5. **Luôn có khung khi lệnh đã chạy.** Ở chế độ `--json`, `main` bắt mọi `Exception`: `VidkitError` ghi bằng `record_error` với đủ trường; ngoại lệ khác ghi `record_error(f"{type(e).__name__}: {e}")`; mã 1. Lỗi cú pháp dòng lệnh của `argparse` (mã 2) xảy ra trước khi lệnh chạy và **không** có khung; ghi điều này ở USAGE. Chế độ chữ giữ traceback như cũ.
6. Mỗi lệnh gọi thêm `record_*` **ngay cạnh** chỗ in chữ cũ: phát hiện, hàng kiểm, tệp ra. `print(f"ERROR: {e}", file=sys.stderr)` thành `self._reporter.error(f"ERROR: {e}")` kèm `record_error(...)`. Các `print` trực tiếp có nội dung kết quả chuyển sang reporter (giữ nguyên chữ): `video_make_cli.py` dòng 115, 130, 135 (dòng 135 thêm `record_output("manifest", path)`), `encoder_choice.py` dòng 29.

### 3.3 Lệnh nhận `--json`
`video-check`, `video-new`, `video-build`, `video-make`, `video-review`, `video-frame`, `video-scene`, `video-pacing`, `video-cutout`, `video-subtitles`, cùng các lệnh mới của EPIC-029 và EPIC-031. `video-next`: EPIC-026E. `video-bench` giữ `--format json` riêng (đã có, đo hiệu năng, không phải kết quả kiểm). `fx-demos`, `video-join-voice`, `video-retime` để sau, khi có người dùng.

### 3.4 Không thay đổi
Không có `--json` thì stdout, stderr và mã thoát giữ nguyên từng byte. Test so trước và sau trên dự án mẫu cho: `video-check`, `video-build --lint-only` có lỗi (một `scenes.json` hỏng), và `video-review` (các hàng kiểm).

## 3a. Kiểm theo nguyên tắc dự án
| Nguyên tắc | Passes? | Evidence |
| :--- | :--- | :--- |
| 1 Evidence over assertion | ✅ | §1 đếm từ mã ngày 2026-11-29 |
| 2 One source of truth | ✅ | Một khung, giản đồ ở `CONTRACTS.md` |
| 3 Mechanism over memory | ✅ | Test khung cho từng lệnh |
| 6 Smallest end-to-end first | ✅ | Không làm MCP; không thêm gói |
| 8 Human gates never bypassed | ✅ | Không đụng việc của owner |
| 12 Remake, never copy | không đụng | |
| Reversible | ✅ | Tùy chọn mới; bỏ được |

## 4. Consequences
- `SPEC.md` có `VK-100`; `CONTRACTS.md` có giản đồ khung; `USAGE.md` §2 có dòng `--json`; hướng dẫn `use-vidkit` dặn AI dùng `--json`.
- Từ nay một lệnh mới phải có `--json` và test khung (ghi ở `develop-vidkit`).
- 2026-11-30, [D-191](D-191_vidkit-fast-inspection.md) §3.9: thêm khóa `frames` (`video-frame --info`, `--compare`), `sound` (`video-sound`), `estimate` (`video-build`, `video-make`); phát hiện có thêm `pointer` (JSON Pointer trong tệp cảnh); `Reporter` thêm `record_data(key, value)` không trừu tượng. Chỉ thêm trường, nên `vidkit` giữ giá trị 1 (§3.1).


Hàng SPEC (task triển khai thêm vào `tools/vidkit/docs/SPEC.md` cùng commit với test của nó):
```text
| VK-100 | `--json` in đúng một đối tượng JSON chung (`vidkit: 1`: `status`, `exit_code`, `error`, `findings`, `rows`, `outputs`, `messages`) ra stdout, kể cả khi tiến trình con in ra fd 1; không `--json` thì chữ và mã thoát không đổi | D-179 | Test: khung từng lệnh; tiến trình con in ra stdout; so byte chữ cũ | M4 · B |
```

## 5. Open questions
Không có.

## 6. Review log (code rules §7, rà thiết kế)
- **2026-11-29, vòng 1** (phiên có ngữ cảnh riêng, cùng loại model): FAIL. Chặn: giữ reporter trên `args` là trạng thái ẩn và hỏng ở `video-make` (tạo `Namespace` mới, tạo `ConsoleReporter()` cứng). Cần sửa: `redirect_stdout` không bắt fd 1 của tiến trình con; không có khung khi ngoại lệ khác; `status` `ok` khi mã 1; `print` trực tiếp mang đường dẫn; test byte chỉ một lệnh. Nhỏ: `messages` mất mức, không có tiến độ, `id` che tên có sẵn. Đã sửa tất cả ở §3.1 đến §3.4. Chưa rà lại.
