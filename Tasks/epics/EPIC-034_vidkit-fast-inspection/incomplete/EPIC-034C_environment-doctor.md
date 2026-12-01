# EPIC-034C — Một lệnh kiểm môi trường; `video-check` báo thiếu thứ dự án cần

**Status:** 🔵 Backlog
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
| 1 | `cd tools/vidkit && python -m vidkit video-doctor --json` | Khung JSON có hàng `ENV-n` cho mọi mục; thoát 0 khi chỉ có `PASS` và `INFO`, 1 khi có `FLAG` | Not done | Not done |
| 2 | Test module thư mục Remotion tạm; `cd tools/vidkit && python run_tests.py` | Phát hiện có `fix`; bốn mức đạt | Not done | Not done |
| 3 | `git show --stat HEAD`; `grep -n "video-doctor" tools/vidkit/docs/USAGE.md .agents/skills/use-vidkit/SKILL.md` | Cùng commit; có dòng | Not done | Not done |

- **Independent review:** Pending — EPIC-034K.
