# EPIC-034D — Dải khung, gọi theo cảnh, thu nhỏ, tờ ghép và dải chuyển cảnh trong `video-frame`

**Status:** 🔵 Backlog
**Task type:** Execution
**Reasoning demand:** Medium — thêm cờ cho lệnh đã có và tách phần ghép tờ của `video-review`.
**Readiness:** Ready — không dùng lớp dữ liệu mới (chỉ thêm trường vào `FrameOptions`); thiết kế D-191 §3.1.
**Source:** Owner, 2026-11-30, *"Ok, viết Epic triển khai 7 ý đó"* (SRC-530).
**Risk:** 🟢 — dùng mã vẽ khung đã có; ảnh vàng không đổi.
**Size:** M — nhiều cờ, một đầu ra tờ ghép.
**Epic:** [EPIC-034](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-034B](EPIC-034B_review-design.md); thiết kế [D-191](../../../../Docs/Decisions/D-191_vidkit-fast-inspection.md) §3.1

---

## 1. Context and problem

### 1.1 Context
`video-frame --at` nhận danh sách giây gõ tay và ghi mỗi khung một PNG đủ khổ. Xem 10 giây, cứ 0,5 giây một khung, cần gõ 20 số và mở 20 tệp. `GridSheetMaker` của `video-review` ghép được tờ nhưng chỉ lấy khung từ tệp video.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Xem một đoạn hay một chuyển cảnh tốn nhiều ảnh lớn | D-191 §1, hàng của tính năng | EPIC-034 §2 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Decisions/D-191_vidkit-fast-inspection.md` | §3.1, §3.8, §3.9, §3.10 | Authoritative | 2026-11-30 |
| `.agents/rules/vidkit-code-rules.md` | §1 đến §9 | Authoritative | `25e4c695` |
| `tools/vidkit/vidkit/project/impl/video_frame_cli.py` | `add_frame_arguments`, `StandardFrameCommand.run`, `run_video_frame` | Reference | `25e4c695` |
| `tools/vidkit/vidkit/qa/contracts/review.py`, `tools/vidkit/vidkit/qa/impl/grid_sheet_maker.py` | `SheetMaker`, `GridSheetMaker.make`, `_page` | Reference | `25e4c695` |
| `tools/vidkit/vidkit/project/models/options.py` | `FrameOptions` | Reference | `25e4c695` |
| `tools/vidkit/vidkit/scene/contracts/scene.py` | `Scene.joins`, `placed_layers` | Reference | `25e4c695` |

### 1.4 Scope
- **In-scope:** `video_frame_cli.py` (cờ, chọn giây; tách phần chọn giây sang `project/impl/frame_times.py` nếu tệp vượt 400 dòng), `FrameOptions` (trường mới có mặc định), `qa.SheetMaker.tile` và `GridSheetMaker.tile`; test; tài liệu.
- **Out-of-scope:** `--info` (EPIC-034E), `--compare` (EPIC-034G).
- **Invariants to preserve:** mỗi tệp ≤400 dòng, mỗi hàm ≤40 dòng (test kiến trúc); lớp trừu tượng (`abc.ABC`) trong `contracts/`, cài đặt trong `impl/`, lớp dữ liệu đông cứng trong `models/`, nhập giữa mô-đun qua gốc mô-đun; chỉ `project` được nối lớp cài đặt; không `print` ngoài `project`; mỗi lớp và hàm công khai có docstring kèm ví dụ chạy được; tên và chú thích mã bằng tiếng Anh; lớp dữ liệu mới chỉ dùng khi đã có trong danh sách ngoại lệ `VK-49` (`DATA_ALLOWLIST` của `tests/module/architecture/test_classes.py`, owner duyệt Q-045); test đủ bốn mức, mỗi `VK-nnn` có test mang tên nó; ảnh vàng không đổi; khung `--json` giản đồ 1 chỉ thêm khóa (D-179); không có cờ mới thì chữ, tệp ra và mã thoát giữ nguyên; không ghi vào đầu vào của dự án, `build-manifest.json` hay bản rà soát; không thêm gói bên thứ ba; số của kênh chỉ đến từ gói ngách hay hồ sơ (D-076).

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Một lệnh, một ảnh cho một đoạn | 10 giây bước 0,5 ra 1 tờ có giây và cảnh trên từng ô | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. Một lệnh vẽ dải theo khoảng và bước, theo số khung, theo cảnh hay qua chuyển cảnh, ra từng PNG hay một tờ có nhãn giây và cảnh (CR-1).
- [ ] 2. `--scale` và `--sheet` chạy trên một dự án dọc và một dự án ngang thật; thời gian ghi trong Notes; tờ của `video-review` không đổi byte.
- [ ] 3. Vượt `--max-frames` là lỗi có `fix`.
- [ ] 4. SPEC `VK-106` mốc `B`; USAGE §2 và hướng dẫn `use-vidkit` có cờ, cùng commit với mã.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** D-191 §3.1: cờ `--from/--to` kèm `--every` hay `--count`, `--scene`, `--join`, `--scale`, `--sheet`, `--max-frames` (60); `SheetMaker.tile(frames, out)` và `make` gọi `tile`.
- **Rationale:** mở rộng thứ đã có, không làm bản thứ hai (D-191 §2, CR-1 của EPIC-034A).
- **Decision / authority reference:** [D-191](../../../../Docs/Decisions/D-191_vidkit-fast-inspection.md) §3.1; SRC-530.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `qa/contracts/review.py`, `qa/impl/grid_sheet_maker.py` | Thêm `tile(frames: Sequence[tuple[str, Image]], out: Path) -> Sheets`; `make` lấy khung rồi gọi `tile` với nhãn `f"{t:.1f}s"` | Tờ của `video-review` giữ nguyên byte |
| 2 | `options.py` | `FrameOptions` thêm `start`, `end`, `every`, `count`, `scenes_named`, `join`, `scale`, `sheet`, `max_frames` có mặc định | Người gọi cũ không đổi |
| 3 | `video_frame_cli.py` | Nhóm loại trừ `--at` với `--from`, `--scene`, `--join`; tính danh sách giây từ cảnh (`placed_layers` và tên cảnh) và `joins()`; kiểm trần; vẽ; thu nhỏ; `--sheet` gọi `GridSheetMaker(None, tile=..., columns=...).tile` | Ảnh hay tờ trong `build/frames/`; `record_output` |
| 4 | Test | Unit: phép chọn giây (bước, số khung, đầu giữa cuối, chuyển cảnh, vượt trần); module: `tile` nhãn và số trang; so byte tờ `video-review` trên khung giả; integration: `--scene ... --sheet --json` trên dự án mẫu | Ca của D-191 §3.10 |
| 5 | `tools/vidkit/docs/SPEC.md` hàng `VK-106`; `tools/vidkit/docs/USAGE.md` §2 (và §6 nếu có mã mới); `.agents/skills/use-vidkit/SKILL.md` | Đổi mốc `S` thành `B`; thêm hàng lệnh; một câu trong hướng dẫn ở bước dùng tính năng | Tài liệu khớp mã |
| 6 | Thuật ngữ mới | Thêm vào `Docs/VOCABULARY/README.md` §4 | Quy tắc mã §8 |
| 7 | Toàn bộ | Chạy `cd tools/vidkit && python run_tests.py` và `python .github/scripts/check_docs.py`; chạy lệnh trên dự án thật, ghi số đo vào Notes | Bốn mức đạt; guard OK |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** tệp vượt 400 dòng thì tách theo việc sang tệp mới cùng thư mục `impl/`; mọi lệch khác là stop condition.
- **Stop conditions:** Tờ của `video-review` đổi byte; `Scene.joins()` không cho biết giây của chuyển cảnh (dừng, báo Planner). Thêm: một lớp dữ liệu chưa có trong `DATA_ALLOWLIST`; một test cũ phải đổi kết quả ngoài phạm vi; ảnh vàng đổi.

## 5. Output
| File or place | Change |
| :--- | :--- |
| Các tệp ở §1.4 In-scope | Mã, test, tài liệu |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `cd tools/vidkit && python -m vidkit video-frame <dự án mẫu> --from 0 --to 10 --every 0.5 --sheet --scale 0.5 --json` | Một tờ, `outputs` kind `sheet` | Not done | Not done |
| 2 | `cd tools/vidkit && python run_tests.py`; đo trên `VP-021_en` và một dự án dọc | Bốn mức đạt; số đo trong Notes | Not done | Not done |
| 3 | `cd tools/vidkit && python -m vidkit video-frame <dự án mẫu> --from 0 --to 100 --every 0.1` | Thoát 1, lỗi có `fix` | Not done | Not done |
| 4 | `grep -n "VK-106" tools/vidkit/docs/SPEC.md`; `grep -n "\-\-sheet" tools/vidkit/docs/USAGE.md .agents/skills/use-vidkit/SKILL.md` | Mốc `B`; có dòng | Not done | Not done |

- **Independent review:** Pending — EPIC-034K.
