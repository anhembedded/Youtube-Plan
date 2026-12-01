# EPIC-034C — Một lệnh kiểm môi trường; `video-check` báo thiếu thứ dự án cần

**Status:** ✅ Done (2026-12-01)
**Task type:** Execution
**Reasoning demand:** Low — đọc phiên bản và sự có mặt của công cụ, ghi vào khung JSON.
**Readiness:** Ready — Q-045 duyệt (SRC-532); D-191 bản 1.3 (rà vòng 3 đạt); bắt đầu sau EPIC-034G (một chuỗi).
**Source:** Owner, 2026-11-30, *"Ok, viết Epic triển khai 7 ý đó"* (SRC-530).
**Risk:** 🟢 — chỉ đọc môi trường.
**Size:** S — một lệnh, một phát hiện.
**Epic:** [EPIC-034](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-034G](../completed/EPIC-034G_compare-before-after.md) (D-191 §3.0: một chuỗi D → E → F → G → C → H → I); thiết kế [D-191](../../../../Docs/Decisions/D-191_vidkit-fast-inspection.md) §3.6

---

## 1. Context and problem

### 1.1 Context
Ngày 2026-11-30, `video-frame` trên `VP-022_en` hỏng sau 5,6 giây với `ERR_MODULE_NOT_FOUND` vì worktree không có `tools/vidkit/remotion/node_modules`, trong khi `video-check` báo `complete`. Ảnh vàng hỏng 16 ca trên máy Windows này vì thiếu `raqm`, chỉ biết khi so với lần chạy trước.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Thiếu phụ thuộc chỉ lộ ra giữa lúc dựng | D-191 §1, hàng của tính năng | EPIC-034 §2 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Decisions/D-191_vidkit-fast-inspection.md` | §3.6, §3.8, §3.9, §3.10 | Authoritative | bản 1.3, 2026-11-30 |
| `.agents/rules/vidkit-code-rules.md` | §1 đến §9 | Authoritative | `25e4c695` |
| `tools/vidkit/vidkit/project/impl/video_project_cli.py` | `StandardCheckCommand.run`, `run_video_check` | Reference | `25e4c695` |
| `tools/vidkit/vidkit/media/impl/remotion_motion_renderer.py` | `RemotionMotionRenderer.__init__` và các kiểm `components.json`, `render_bridge.mjs` | Reference | `25e4c695` |
| `tools/vidkit/vidkit/project/impl/cli.py` | đăng ký lệnh `video-*` (dòng 71 đến 100) | Reference | `25e4c695` |

### 1.4 Scope
- **In-scope:** `project/contracts/environment.py` (`EnvironmentProbe`), `project/impl/environment_probe.py`, `project/impl/video_doctor_cli.py`, `project/models/options.py` (`DoctorOptions`), `project/impl/cli.py` (đăng ký), `video_project_cli.py` (phát hiện `CHECK-MOTION-DEPS`); test bốn mức; tài liệu. `tools/vidkit/docs/modules/project.md` (lệnh mới). Tệp chung với task khác của chuỗi (sửa lần lượt): `project/models/options.py`, `video_build_cli.py`, `tests/module/architecture/test_classes.py`, SPEC, USAGE, `use-vidkit/SKILL.md`, `CONTRACTS.md`, `modules/*.md`, Vocabulary §4.
- **Out-of-scope:** tự cài phụ thuộc; sửa `RemotionMotionRenderer`.
- **Invariants to preserve:** mỗi tệp ≤400 dòng, mỗi hàm ≤40 dòng (test kiến trúc); lớp trừu tượng (`abc.ABC`) trong `contracts/`, cài đặt trong `impl/`, lớp dữ liệu đông cứng trong `models/`, nhập giữa mô-đun qua gốc mô-đun; chỉ `project` được nối lớp cài đặt; không `print` ngoài `project`; mỗi lớp và hàm công khai có docstring kèm ví dụ chạy được; tên và chú thích mã bằng tiếng Anh; lớp dữ liệu mới chỉ dùng khi đã có trong danh sách ngoại lệ `VK-49` (`DATA_ALLOWLIST` của `tests/module/architecture/test_classes.py`, owner duyệt Q-045); test đủ bốn mức, mỗi `VK-nnn` có test mang tên nó; ảnh vàng không đổi; khung `--json` giản đồ 1 chỉ thêm khóa (D-179); không có cờ mới thì chữ, tệp ra và mã thoát giữ nguyên; không ghi vào đầu vào của dự án, `build-manifest.json` hay bản rà soát; không thêm gói bên thứ ba; số của kênh chỉ đến từ gói ngách hay hồ sơ (D-076).

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Báo đủ thứ thiếu trước khi dựng | Ca thiếu `node_modules` và ca thiếu `raqm` đều có hàng kèm cách sửa | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. `video-doctor` in một hàng cho mỗi phụ thuộc ở D-191 §3.6, kèm phiên bản hay cách sửa, trong khung JSON; thoát 1 khi có `FLAG` (CR-1).
- [ ] 2. `video-check` trên dự án có `motions` mà thiếu `node_modules` có phát hiện `CHECK-MOTION-DEPS` kèm `fix`.
- [ ] 3. SPEC `VK-111` mốc `B`; USAGE §2 và hướng dẫn `use-vidkit` có lệnh, cùng commit với mã.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** D-191 §3.6: `EnvironmentProbe` trả `CheckRow` `ENV-n`; lệnh `video-doctor [--project] [--json]` thoát 1 khi có `FLAG`; `video-check` thêm `CHECK-MOTION-DEPS` khi tệp cảnh có `motions` mà Remotion chưa sẵn.
- **Rationale:** mở rộng thứ đã có, không làm bản thứ hai (D-191 §2, CR-1 của EPIC-034A).
- **Decision / authority reference:** [D-191](../../../../Docs/Decisions/D-191_vidkit-fast-inspection.md) §3.6; SRC-530.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `project/contracts/environment.py` | Lớp trừu tượng `EnvironmentProbe` với `rows(project=None) -> list[CheckRow]` và `motion_ready() -> list[str]` (danh sách thứ thiếu) | Hợp đồng |
| 2 | `project/impl/environment_probe.py` | Cài: Python, Pillow và `PIL.features.check('raqm')`, `ffmpeg -version`, `ffprobe -version`, OpenCV (tùy chọn), `node --version`, `remotion/node_modules`, `components.json`, `scripts/render_bridge.mjs`, bộ mã hóa qua `EncoderChooser`, phông của gói khi có dự án; tiến trình con chạy qua lớp được tiêm để test thay bằng giả | Hàng `ENV-1`... `PASS`, `FLAG` (bắt buộc thiếu) hay `INFO` (tùy chọn thiếu), mỗi `FLAG` có cách sửa trong `value` |
| 3 | `project/impl/video_doctor_cli.py`, `cli.py`, `options.py` | Lệnh `video-doctor`; `record_row` cho từng hàng; `--json` | Lệnh chạy |
| 4 | `video_project_cli.py` | Nếu `SceneFileSpec` có `motions` và `motion_ready()` khác rỗng: `Finding('CHECK-MOTION-DEPS', ..., severity='error')` kèm `fix` | `video-check` không báo `complete` |
| 5 | Test | Unit: probe với tiến trình giả; module: thư mục Remotion tạm thiếu `node_modules`; integration: `video-doctor --json` trên máy thật; khung JSON | Ca của D-191 §3.10 |
| 6 | `tools/vidkit/docs/SPEC.md` hàng `VK-111`; `tools/vidkit/docs/USAGE.md` §2 (và §6 nếu có mã mới); `.agents/skills/use-vidkit/SKILL.md` | Đổi mốc `S` thành `B`; thêm hàng lệnh; một câu trong hướng dẫn ở bước dùng tính năng | Tài liệu khớp mã |
| 7 | Thuật ngữ mới | Thêm vào `Docs/VOCABULARY/README.md` §4 | Quy tắc mã §8 |
| 8 | Toàn bộ | Chạy `cd tools/vidkit && python run_tests.py` và `python .github/scripts/check_docs.py`; chạy lệnh trên dự án thật, ghi số đo vào Notes | Bốn mức đạt; guard OK |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** tệp vượt 400 dòng thì tách theo việc sang tệp mới cùng thư mục `impl/`; mọi lệch khác là stop condition.
- **Stop conditions:** Kiểm một phụ thuộc cần gói mới hay quyền quản trị; `video-check` phải dựng cảnh mới biết có `motions` (khi đó dừng, báo Planner). Thêm: một lớp dữ liệu chưa có trong `DATA_ALLOWLIST`; một test cũ phải đổi kết quả ngoài phạm vi; ảnh vàng đổi.

## 5. Output
| File or place | Change |
| :--- | :--- |
| Các tệp ở §1.4 In-scope | Mã, test, tài liệu |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `cd tools/vidkit && python -m vidkit video-doctor --json` | Khung JSON có hàng `ENV-n` cho mọi mục; thoát 0 khi chỉ có `PASS` và `INFO`, 1 khi có `FLAG` | `python -m vidkit video-doctor --json` trên máy này (2026-12-01, không nạp raqm): 11 hàng `ENV-1` đến `ENV-11`; `ENV-3` (thiếu `raqm`), `ENV-7` (thiếu Node.js), `ENV-8` (thiếu `node_modules`) là `FLAG` kèm cách sửa; thoát 1. Với `--project` thêm `ENV-12` (phông của gói, `PASS`, 6 vai trò). Test `tests/module/project/test_environment_probe.py` (12 ca), `tests/integration/test_video_doctor_cli.py` | Pass |
| 2 | Test module thư mục Remotion tạm; `cd tools/vidkit && python run_tests.py` | Phát hiện có `fix`; bốn mức đạt | `video-check` trên `VP-022_en` (có `motions`, máy này thiếu Node.js và `node_modules`): `ERROR CHECK-MOTION-DEPS ... Remotion node_modules: missing: run `npm install` in tools/vidkit/remotion`, `1 problem(s)`; trên `VP-001_en` (không có `motions`): `complete`. Test có `fix`. `run_tests.py` (nạp raqm): unit 352, module 808, integration 80, regression 46 đạt | Pass |
| 3 | `git show --stat HEAD`; `grep -n "video-doctor" tools/vidkit/docs/USAGE.md .agents/skills/use-vidkit/SKILL.md` | Cùng commit; có dòng | `grep VK-111 SPEC.md`: mốc `B`; `video-doctor` có trong `USAGE.md` (hai chỗ) và `use-vidkit/SKILL.md`; cùng commit | Pass |

- **Independent review:** Pending — EPIC-034K.

## Notes (2026-12-01)
- Cài đúng D-191 §3.6: `EnvironmentProbe` (cổng) và `SystemEnvironmentProbe`; `ToolRunner` (cổng) và `SubprocessToolRunner`; lệnh `video-doctor [--project] [--repo] [--json]` (`video_doctor_cli.py`, `DoctorCommand`); `DoctorOptions` (thêm vào `DATA_ALLOWLIST`, Q-045); `video-check` thêm `CHECK-MOTION-DEPS` (`error`, `fix` `npm install`). Hàng: `ENV-1` Python (từ 3.12, theo `requires-python`), `ENV-2` Pillow, `ENV-3` `raqm`, `ENV-4` ffmpeg, `ENV-5` ffprobe, `ENV-6` OpenCV (`INFO` khi thiếu), `ENV-7` Node.js, `ENV-8` `node_modules`, `ENV-9` `components.json`, `ENV-10` `render_bridge.mjs`, `ENV-11` bộ mã hóa, `ENV-12` phông của gói (chỉ với `--project`).
- Lệch nhỏ, ghi để rà K đọc:
  - `video-check` đọc `motions` từ tệp cảnh chính bằng JSON (không dựng cảnh, không đọc tệp `include`): `motions` là khóa cấp cao nhất của tệp chính. Tệp cảnh không đọc được thì không báo gì (các kiểm khác báo).
  - `ENV-3` `raqm` là `FLAG` (bắt buộc): thiếu nó thì chữ có dấu xếp khác và ảnh vàng hỏng, như đã gặp. Cách sửa trong hàng nói rõ trên Windows phải chép DLL từ MSYS2 và nạp trước Pillow.
  - Node.js và các tệp Remotion luôn là `FLAG` khi thiếu, kể cả khi người dùng không có dự án nào dùng `motions`; D-191 không tách trường hợp này. Với `--repo` trỏ vào một repo không có `tools/vidkit/remotion` (như dự án mẫu), ba hàng Remotion hiện `FLAG`: đúng với cách bản dựng tìm thư mục đó (`repo/tools/vidkit/remotion`).
  - Bộ mã hóa chỉ báo `PASS` kèm tên (`h264_qsv` ở máy này); không có `FLAG` vì `auto` luôn rơi về `libx264`.
- Số đo: `video-doctor` mất khoảng 2 giây trên máy này (chạy `ffmpeg -version`, `ffprobe -version`, `node --version` và thử mã hóa phần cứng); chưa đo chính xác.
- Chưa kiểm: máy Linux hay macOS (chỉ chạy trên Windows này); `ProbingEncoderChooser` khi `ffmpeg` có mà không mã hóa được (có test thay bằng giả).
- Chạy test cần `PYTHONUTF8=1` và nạp raqm; tầng test vẫn tạo `build-manifest.json` trong `VP-022_en`, đã xoá.
- Rà độc lập sớm C đến H (2026-12-01, phiên mới chỉ đọc, theo yêu cầu của owner; không thay EPIC-034K): C đạt, chỉ lỗi nhỏ. Chưa sửa (ghi nhận): `ENV-3` và `ENV-7` luôn là `FLAG` kể cả với người không dùng `motions`; chữ cách sửa của `ENV-3` nhắc ảnh vàng (mối quan tâm của người phát triển); chưa thử `video-doctor` ngoài một repo.
- Rà độc lập: chờ EPIC-034K.
