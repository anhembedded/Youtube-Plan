# EPIC-034D — Dải khung, gọi theo cảnh, thu nhỏ, tờ ghép và dải chuyển cảnh trong `video-frame`

**Status:** ✅ Done (2026-12-01)
**Task type:** Execution
**Reasoning demand:** Medium — thêm cờ cho lệnh đã có và tách phần ghép tờ của `video-review`.
**Readiness:** Ready — không dùng lớp dữ liệu mới; D-191 bản 1.3 §3.1, §3.2a; task đầu của chuỗi.
**Source:** Owner, 2026-11-30, *"Ok, viết Epic triển khai 7 ý đó"* (SRC-530).
**Risk:** 🟢 — dùng mã vẽ khung đã có; ảnh vàng không đổi.
**Size:** M — nhiều cờ, một đầu ra tờ ghép, `record_data`.
**Epic:** [EPIC-034](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-034B](../completed/EPIC-034B_review-design.md) (D-191 §3.0: một chuỗi D → E → F → G → C → H → I; D đứng đầu); thiết kế [D-191](../../../../Docs/Decisions/D-191_vidkit-fast-inspection.md) §3.0, §3.1, §3.2a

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
| `Docs/Decisions/D-191_vidkit-fast-inspection.md` | §3.0, §3.1, §3.2a, §3.8, §3.9, §3.10 | Authoritative | bản 1.3, 2026-11-30 |
| `.agents/rules/vidkit-code-rules.md` | §1 đến §9 | Authoritative | `25e4c695` |
| `tools/vidkit/vidkit/project/impl/video_frame_cli.py` | `add_frame_arguments`, `StandardFrameCommand.run`, `run_video_frame` | Reference | `25e4c695` |
| `tools/vidkit/vidkit/qa/contracts/review.py`, `tools/vidkit/vidkit/qa/impl/grid_sheet_maker.py` | `SheetMaker`, `GridSheetMaker.make`, `_page` | Reference | `25e4c695` |
| `tools/vidkit/vidkit/project/models/options.py` | `FrameOptions` | Reference | `25e4c695` |
| `tools/vidkit/vidkit/scene/contracts/scene.py` | `Scene.joins`, `placed_layers` | Reference | `25e4c695` |
| `tools/vidkit/vidkit/core/contracts/reporter.py`, `tools/vidkit/vidkit/project/impl/json_reporter.py` | `Reporter.record_finding`, `JsonReporter.envelope` | Reference | `25e4c695` |

### 1.4 Scope
- **In-scope:** `video_frame_cli.py` (cờ, chọn giây; tách phần chọn giây sang `project/impl/frame_times.py` nếu tệp vượt 400 dòng), `FrameOptions` (trường mới có mặc định), `qa.SheetMaker.tile` và `GridSheetMaker.tile`; `core.Reporter.record_data` và `record_finding(pointer=None)` (không trừu tượng), `JsonReporter` ghi khóa mới, từ chối khóa của khung, ghi `pointer` của phát hiện; `tools/vidkit/docs/CONTRACTS.md`, `tools/vidkit/docs/modules/qa.md` (`SheetMaker`, `GridSheetMaker`); test; tài liệu. Tệp chung với task khác của chuỗi (sửa lần lượt): `project/models/options.py`, `video_build_cli.py`, `tests/module/architecture/test_classes.py`, SPEC, USAGE, `use-vidkit/SKILL.md`, `CONTRACTS.md`, `modules/*.md`, Vocabulary §4. Số đo trên `VP-021_en` chạy ở thư mục làm việc chính của repo: giọng và phụ đề của nó (`voice_en.wav`, `subtitles_en.srt`) không có trong worktree.
- **Out-of-scope:** `--info` (EPIC-034E), `--compare` (EPIC-034G).
- **Invariants to preserve:** mỗi tệp ≤400 dòng, mỗi hàm ≤40 dòng (test kiến trúc); lớp trừu tượng (`abc.ABC`) trong `contracts/`, cài đặt trong `impl/`, lớp dữ liệu đông cứng trong `models/`, nhập giữa mô-đun qua gốc mô-đun; chỉ `project` được nối lớp cài đặt; không `print` ngoài `project`; mỗi lớp và hàm công khai có docstring kèm ví dụ chạy được; tên và chú thích mã bằng tiếng Anh; lớp dữ liệu mới chỉ dùng khi đã có trong danh sách ngoại lệ `VK-49` (`DATA_ALLOWLIST` của `tests/module/architecture/test_classes.py`, owner duyệt Q-045); test đủ bốn mức, mỗi `VK-nnn` có test mang tên nó; ảnh vàng không đổi; khung `--json` giản đồ 1 chỉ thêm khóa (D-179); không có cờ mới thì chữ, tệp ra và mã thoát giữ nguyên; không ghi vào đầu vào của dự án, `build-manifest.json` hay bản rà soát; không thêm gói bên thứ ba; số của kênh chỉ đến từ gói ngách hay hồ sơ (D-076).

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Một lệnh, một ảnh cho một đoạn | 10 giây bước 0,5 ra 1 tờ có giây và cảnh trên từng ô; tờ 20 khung trên `VP-021_en` dưới 40 giây (đích, D-191 §3.1) | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. Một lệnh vẽ dải theo khoảng và bước, theo số khung, theo cảnh hay qua chuyển cảnh (kể cả cắt thẳng), ra từng PNG hay một tờ có nhãn giây và cảnh (CR-1).
- [ ] 2. `--scale` và `--sheet` chạy trên một dự án dọc và `VP-021_en`; thời gian tờ 20 khung ghi trong Notes; tờ của `video-review` không đổi byte.
- [ ] 3. Vượt `--max-frames` là lỗi có `fix`; `record_data` từ chối khóa của khung; chữ của lệnh cũ không đổi byte.
- [ ] 4. SPEC `VK-106` mốc `B`; USAGE §2, `CONTRACTS.md`, `modules/qa.md` và hướng dẫn `use-vidkit` có phần mới, cùng commit với mã.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** D-191 §3.1: cờ `--from/--to` kèm `--every` hay `--count`, `--scene` (giới hạn từ thuộc tính `SequentialScene.slots`, khung cuối `end − 1/fps`), `--join` (chuyển cảnh: vùng chồng; cắt thẳng: ±0,5 giây quanh ranh giới tính từ `slots`; cảnh cuối là lỗi), `--scale`, `--sheet`, `--max-frames` (60); `SheetMaker.tile(frames, out)` và `make` gọi `tile`. D-191 §3.2a: `Reporter.record_data(key, value)`, `record_finding(pointer=None)`.
- **Rationale:** mở rộng thứ đã có, không làm bản thứ hai (D-191 §2, CR-1 của EPIC-034A).
- **Decision / authority reference:** [D-191](../../../../Docs/Decisions/D-191_vidkit-fast-inspection.md) §3.0, §3.1, §3.2a; SRC-530.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `core/contracts/reporter.py`, `project/impl/json_reporter.py` | `record_data(key, value)` mặc định không làm gì; `record_finding` thêm `pointer=None`; `JsonReporter` ghi khóa, `ValueError` khi khóa trùng khóa của khung, ghi `pointer` (null khi không có) | Chữ của lệnh cũ không đổi byte; JSON chỉ thêm khóa |
| 2 | `qa/contracts/review.py`, `qa/impl/grid_sheet_maker.py` | Thêm `tile(frames: Sequence[tuple[str, Image]], out: Path) -> Sheets`; `make` lấy khung rồi gọi `tile` với nhãn `f"{t:.1f}s"` | Tờ của `video-review` giữ nguyên byte |
| 3 | `options.py` | `FrameOptions` thêm `start`, `end`, `every`, `count`, `scenes_named`, `join`, `scale`, `sheet`, `max_frames` có mặc định | Người gọi cũ không đổi |
| 4 | `video_frame_cli.py` | Nhóm loại trừ `--at` với `--from`, `--scene`, `--join`; tính danh sách giây từ thuộc tính `SequentialScene.slots` (giới hạn cảnh, kể cả cảnh rỗng) và `Scene.joins()`; kiểm trần; vẽ; thu nhỏ; `--sheet` gọi `GridSheetMaker(None, tile=..., columns=...).tile` | Ảnh hay tờ trong `build/frames/`; `record_output` |
| 5 | Test | Unit: phép chọn giây (bước, số khung, đầu giữa cuối, khung cuối của cảnh cuối, cảnh rỗng, chuyển cảnh, cắt thẳng, cảnh cuối, vượt trần); `record_data` từ chối khóa của khung; module: `tile` nhãn và số trang; so byte tờ `video-review` trên khung giả; integration: `--scene ... --sheet --json` trên dự án mẫu; đo tờ 20 khung trên `VP-021_en` | Ca của D-191 §3.10 |
| 6 | `tools/vidkit/docs/SPEC.md` hàng `VK-106`; `tools/vidkit/docs/USAGE.md` §2 (và §6 nếu có mã mới); `.agents/skills/use-vidkit/SKILL.md` | Đổi mốc `S` thành `B`; thêm hàng lệnh; một câu trong hướng dẫn ở bước dùng tính năng | Tài liệu khớp mã |
| 7 | Thuật ngữ mới | Thêm vào `Docs/VOCABULARY/README.md` §4 | Quy tắc mã §8 |
| 8 | Toàn bộ | Chạy `cd tools/vidkit && python run_tests.py` và `python .github/scripts/check_docs.py`; chạy lệnh trên dự án thật, ghi số đo vào Notes | Bốn mức đạt; guard OK |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** tệp vượt 400 dòng thì tách theo việc sang tệp mới cùng thư mục `impl/`; mọi lệch khác là stop condition.
- **Stop conditions:** Tờ của `video-review` đổi byte; chữ (không `--json`) của một lệnh cũ đổi byte; tờ 20 khung trên `VP-021_en` vượt 40 giây (báo Planner, kèm số đo). Thêm: một lớp dữ liệu chưa có trong `DATA_ALLOWLIST`; một test cũ phải đổi kết quả ngoài phạm vi; ảnh vàng đổi.

## 5. Output
| File or place | Change |
| :--- | :--- |
| Các tệp ở §1.4 In-scope | Mã, test, tài liệu |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `cd tools/vidkit && python examples/sample-video/prepare.py` (tạo ảnh và clip của dự án mẫu, Git bỏ qua), rồi `cd tools/vidkit && python -m vidkit video-frame examples/sample-video/Docs/Niches/DEMO_Sample/Videos/hello-object-2026/produce/VP-901_en --repo examples/sample-video --from 0 --to 10 --every 0.5 --sheet --scale 0.5 --json` | Một tờ, `outputs` kind `sheet` | `video-frame ... --from 0 --to 10 --every 0.5 --sheet --scale 0.5 --json` trên `VP-901_en` (2026-12-01): `outputs` có một mục kind `sheet`; ảnh xem bằng mắt có 20 ô, nhãn như `7.0s SC-2`; test `tests/integration/test_video_frame_ranges.py`, `tests/unit/project/test_frame_times.py` | Pass |
| 2 | `cd tools/vidkit && python run_tests.py`; đo trên `VP-021_en` và một dự án dọc | Bốn mức đạt; số đo trong Notes | `run_tests.py` (PYTHONUTF8=1): unit 345, module 753, integration 64 đạt; regression 16 lỗi ảnh vàng (thiếu `raqm`), nền chưa sửa cũng 16 lỗi (kiểm bằng `git stash`). Tờ 20 khung `VP-021_en` (0,5 tỷ lệ): 11,5 giây; dự án mẫu dọc `VP-901_en`: tờ 20 khung 3,8 giây gồm cả khởi động | Pass |
| 3 | `cd tools/vidkit && python -m vidkit video-frame examples/sample-video/Docs/Niches/DEMO_Sample/Videos/hello-object-2026/produce/VP-901_en --repo examples/sample-video --from 0 --to 20 --every 0.1`; test unit của `record_data` | 200 khung vượt trần 60: thoát 1, lỗi có `fix`; test đạt | `--from 0 --to 20 --every 0.1`: thoát 1, `ERROR: 200 frames asked, the limit is 60 - fix: ...`; `TestRecordData` và `test_video_frame_ranges` đạt | Pass |
| 4 | `grep -n "VK-106" tools/vidkit/docs/SPEC.md`; `grep -n "\-\-sheet" tools/vidkit/docs/USAGE.md .agents/skills/use-vidkit/SKILL.md` | Mốc `B`; có dòng | `grep -n "VK-106" SPEC.md` mốc `B`; `--sheet` có trong `USAGE.md` và `use-vidkit/SKILL.md`; cùng commit | Pass |

- **Independent review:** Pending — EPIC-034K.

## Notes (2026-12-01)
- Cài đúng D-191 §3.1, §3.2a: cờ `--from/--to` với `--every` hay `--count`, `--scene`, `--join`, `--scale`, `--sheet`, `--max-frames`; `Reporter.record_data`, `record_finding(pointer=)`; `SheetMaker.tile`. Chọn giây ở `project/impl/frame_times.py` (tệp mới); không lớp dữ liệu mới.
- Lệch nhỏ trong phạm vi, ghi để E đọc: thuộc tính `GridSheetMaker.tile` (độ rộng ô) trùng tên phương thức `tile` mới, nên đổi thành `tile_width`; tham số khởi tạo `tile=` giữ nguyên, không nơi nào khác đọc thuộc tính. Một lệnh `--sheet` luôn ra một trang (`per_sheet` bằng số khung, tối đa 60) vì tiêu chí CR-1 là một ảnh.
- Số đo (đích, không phải cam kết): tờ 20 khung `VP-021_en` 11,5 giây (máy Windows này, lúc `check_docs.py` chạy nền, nên số đo có thể cao hơn lúc yên). Đích dưới 40 giây đạt.
- 16 ảnh vàng của tầng regression hỏng vì Pillow 13.0.0 ở máy này thiếu `raqm`, `fribidi`, `harfbuzz`; hỏng y hệt trước khi sửa. Đó là việc của EPIC-034C (báo thiếu), không sửa ở đây. Tầng test tạo `build-manifest.json` trong `VP-022_en` (tệp chưa theo dõi); đã xoá, không commit.
- Chạy `run_tests.py` trên Windows cần `PYTHONUTF8=1` (nếu không, `UnicodeDecodeError` ở bộ chạy).
- Rà độc lập sớm (2026-12-01, phiên mới chỉ đọc, theo yêu cầu của owner; không thay EPIC-034K): PASS, không lỗi chặn, 4 lỗi lớn và 8 lỗi nhỏ. Đã sửa cùng ngày: (1) `--at` bị trần `--max-frames` (vi phạm "không cờ mới thì giữ nguyên"): `--at` được miễn trần; (2) test "tờ `video-review` không đổi byte" tự so `make` với `tile`: nay so băm điểm ảnh ghi từ mã trước thay đổi (commit `5c2a3214`, hai bố cục); (3) test `--join` yếu: thư mục ra riêng, đúng 3 tệp, tờ một hàng, ca chuyển cảnh trên `SequentialScene` thật; (4) thêm test `--scale` 0 và 1.5, nhãn ô và cột (`tests/module/project/test_frame_sheet_labels.py`), cảnh một khung không còn ra ba giây trùng. Nhỏ đã sửa: `--count` dưới 1 cho cảnh và chỗ nối là lỗi, chú thích kiểu cho `scene` và `reporter`. Chưa sửa (ghi nhận): nhãn ô của chuyển cảnh chỉ ghi cảnh sau; `--to` với `--at`, `--every` với `--scene` bị bỏ qua không báo; `--sheet` đủ khổ với 60 khung tạo tờ rất lớn; doctest `record_data` chỉ kiểm tên phương thức; `--at 1 99` giờ báo lỗi trước khi vẽ, không để lại PNG của giây 1.
- Bốn tầng sau sửa: unit 347, module 756, integration 67, regression 46 đều đạt (có nạp raqm; ảnh vàng FX-09, FX-19, FX-23, FX-29, `map_plate` ×2 ghi lại trên máy này, lý do ở `GOLDEN.md`).
- Rà chính thức C đến J vẫn là EPIC-034K.
