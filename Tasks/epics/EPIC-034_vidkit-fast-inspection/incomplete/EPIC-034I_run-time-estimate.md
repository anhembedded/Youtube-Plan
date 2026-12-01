# EPIC-034I — Lệnh dựng báo trước thời gian chạy

**Status:** 🟡 In progress
**Task type:** Execution
**Reasoning demand:** Medium — ước lượng từ lịch sử và lần vẽ thử, đo sai số trên dự án thật.
**Readiness:** Ready — Q-045 duyệt (SRC-532); D-191 bản 1.3 (rà vòng 3 đạt); bắt đầu sau EPIC-034H (một chuỗi).
**Source:** Owner, 2026-11-30, *"Ok, viết Epic triển khai 7 ý đó"* (SRC-530).
**Risk:** 🟡 — ước lượng lệch nhiều làm chọn sai mức chất lượng.
**Size:** M — sổ thời gian, ước lượng, đo.
**Epic:** [EPIC-034](../README.md)
**Gate:** De-risk
**Depends on:** [EPIC-034H](../completed/EPIC-034H_audio-as-text.md) (D-191 §3.0: một chuỗi D → E → F → G → C → H → I); thiết kế [D-191](../../../../Docs/Decisions/D-191_vidkit-fast-inspection.md) §3.7

---

## 1. Context and problem

### 1.1 Context
`video-build` không cho biết trước sẽ chạy bao lâu ở `preview`, `sample` hay `final`; chỉ in thời gian từng pha sau khi chạy.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Không biết trước lệnh dựng chạy bao lâu | D-191 §1, hàng của tính năng | EPIC-034 §2 |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Docs/Decisions/D-191_vidkit-fast-inspection.md` | §3.7, §3.8, §3.9, §3.10 | Authoritative | bản 1.3, 2026-11-30 |
| `.agents/rules/vidkit-code-rules.md` | §1 đến §9 | Authoritative | `25e4c695` |
| `tools/vidkit/vidkit/project/impl/video_build_cli.py` | `StandardBuildCommand.run`, `_deliver`, dòng `phase ...` | Reference | `25e4c695` |
| `tools/vidkit/vidkit/project/impl/video_make_cli.py` | bước dựng | Reference | `25e4c695` |
| `tools/vidkit/vidkit/render/contracts/stopwatch.py` | `Stopwatch` | Reference | `25e4c695` |

### 1.4 Scope
- **In-scope:** `project/contracts/` (`RunEstimator`, `RunHistory`), `project/impl/` (ước lượng, sổ `build/run-times.jsonl`); `RunEstimate`; `--estimate-only` ở `video-build` và `video-make`; khóa `estimate`; test; tài liệu. `tools/vidkit/docs/modules/project.md`. Tệp chung với task khác của chuỗi (sửa lần lượt): `project/models/options.py`, `video_build_cli.py`, `tests/module/architecture/test_classes.py`, SPEC, USAGE, `use-vidkit/SKILL.md`, `CONTRACTS.md`, `modules/*.md`, Vocabulary §4.
- **Out-of-scope:** làm dựng nhanh hơn.
- **Invariants to preserve:** mỗi tệp ≤400 dòng, mỗi hàm ≤40 dòng (test kiến trúc); lớp trừu tượng (`abc.ABC`) trong `contracts/`, cài đặt trong `impl/`, lớp dữ liệu đông cứng trong `models/`, nhập giữa mô-đun qua gốc mô-đun; chỉ `project` được nối lớp cài đặt; không `print` ngoài `project`; mỗi lớp và hàm công khai có docstring kèm ví dụ chạy được; tên và chú thích mã bằng tiếng Anh; lớp dữ liệu mới chỉ dùng khi đã có trong danh sách ngoại lệ `VK-49` (`DATA_ALLOWLIST` của `tests/module/architecture/test_classes.py`, owner duyệt Q-045); test đủ bốn mức, mỗi `VK-nnn` có test mang tên nó; ảnh vàng không đổi; khung `--json` giản đồ 1 chỉ thêm khóa (D-179); không có cờ mới thì chữ, tệp ra và mã thoát giữ nguyên; không ghi vào đầu vào của dự án, `build-manifest.json` hay bản rà soát; không thêm gói bên thứ ba; số của kênh chỉ đến từ gói ngách hay hồ sơ (D-076).

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Đủ chính xác để chọn mức chất lượng | `history` sai số dưới 30% trên hai dự án, hai mức chất lượng | PRB-1 |

## 3. Acceptance criteria
- [ ] 1. `video-build` và `video-make` in ước lượng và ghi khóa `estimate`; `--estimate-only` không ghi tệp nào (CR-1).
- [ ] 2. Bảng ước lượng và thời gian thật (hai dự án, hai mức) trong Notes; `history` dưới 30%.
- [ ] 3. SPEC `VK-112` mốc `B`; USAGE §2 và hướng dẫn `use-vidkit` có cờ, cùng commit với mã.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** D-191 §3.7: sổ `<project.output>/run-times.jsonl` với `encoder` thật và tên pha như dòng `phase ...`; `history` nhân tỉ lệ khung và tiến trình; `sample` vẽ trong bộ nhớ 3 khung không có lớp chuyển động, `motion render`, `audio mix`, mã hóa là `null` khi chưa có lịch sử; `--estimate-only` không dựng chuyển động, không ghi tệp nào.
- **Rationale:** mở rộng thứ đã có, không làm bản thứ hai (D-191 §2, CR-1 của EPIC-034A).
- **Decision / authority reference:** [D-191](../../../../Docs/Decisions/D-191_vidkit-fast-inspection.md) §3.7; SRC-530.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `project/contracts/`, `project/impl/`, `project/models/`, `DATA_ALLOWLIST` | `RunHistory` (đọc, thêm dòng ở `project.output`), `RunEstimator` (`history`, `sample`), `RunEstimate` | Hai cách ước lượng |
| 2 | `video_build_cli.py`, `video_make_cli.py` | Chọn bộ mã hóa thật trước; in ước lượng trước pha vẽ; ghi khóa `estimate`; ghi sổ khi dựng xong; `--estimate-only` thoát 0 không ghi gì | Ước lượng hiện ra |
| 3 | Test | Lịch sử giả cho đúng phép nhân; `--estimate-only` (kể cả dự án có `motions`) không ghi tệp nào; `encoder` ghi bộ mã hóa thật; khung JSON | Ca của D-191 §3.10 |
| 4 | Dự án thật | Hai dự án, mỗi dự án hai mức chất lượng: ước lượng và thời gian thật | Bảng sai số trong Notes |
| 5 | `tools/vidkit/docs/SPEC.md` hàng `VK-112`; `tools/vidkit/docs/USAGE.md` §2 (và §6 nếu có mã mới); `.agents/skills/use-vidkit/SKILL.md` | Đổi mốc `S` thành `B`; thêm hàng lệnh; một câu trong hướng dẫn ở bước dùng tính năng | Tài liệu khớp mã |
| 6 | Thuật ngữ mới | Thêm vào `Docs/VOCABULARY/README.md` §4 | Quy tắc mã §8 |
| 7 | Toàn bộ | Chạy `cd tools/vidkit && python run_tests.py` và `python .github/scripts/check_docs.py`; chạy lệnh trên dự án thật, ghi số đo vào Notes | Bốn mức đạt; guard OK |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** tệp vượt 400 dòng thì tách theo việc sang tệp mới cùng thư mục `impl/`; mọi lệch khác là stop condition.
- **Stop conditions:** Sai số `history` vượt 30% trên một trong hai dự án (báo Planner xem lại cách ước lượng, kèm số đo). Thêm: một lớp dữ liệu chưa có trong `DATA_ALLOWLIST`; một test cũ phải đổi kết quả ngoài phạm vi; ảnh vàng đổi.

## 5. Output
| File or place | Change |
| :--- | :--- |
| Các tệp ở §1.4 In-scope | Mã, test, tài liệu |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `cd tools/vidkit && python examples/sample-video/prepare.py` (tạo ảnh và clip của dự án mẫu, Git bỏ qua), rồi `cd tools/vidkit && python -m vidkit video-build examples/sample-video/Docs/Niches/DEMO_Sample/Videos/hello-object-2026/produce/VP-901_en --repo examples/sample-video --estimate-only --json` | Khóa `estimate`; không tệp mới trong `build/` | Not done | Not done |
| 2 | `cd tools/vidkit && python run_tests.py`; dựng hai dự án thật | Bốn mức đạt; bảng sai số | Not done | Not done |
| 3 | `grep -n "estimate-only" tools/vidkit/docs/USAGE.md .agents/skills/use-vidkit/SKILL.md` | Có dòng | Not done | Not done |

- **Independent review:** Pending — EPIC-034K.

## Resume
- **Last verified (2026-12-01):** mã và tài liệu đã viết (bước 1, 2, 3, 5, 6 của §4.2); unit 356 đạt; 4 test integration/module mới của ước lượng đạt; trên dự án mẫu `history` 3,7 s so với thật 3,85 s.
- **Chưa xong:** (a) `cd tools/vidkit && python run_tests.py` bốn mức chưa chạy hết (4 test lỗi cũ do thiếu OpenCV đã được cài `opencv-python-headless`; cần xác nhận hết); (b) bước 4: bảng sai số trên hai dự án thật, mỗi dự án hai mức (không dùng dự án có `motions`: máy này thiếu Node.js; `sample` của VP-021_en cho 2051 s, nghi quá cao, cần đo thật); (c) `status_page.py`, `check_docs.py`; (d) ghi Notes, AC, chuyển sang `completed/`, board, TRACKING, README epic.
- **Đã sửa ngoài kế hoạch:** vẽ mẫu ở tiến trình cha làm `ParallelSceneRenderer` treo khi OpenCV có mặt, nên ước lượng ép OpenCV một luồng (`_one_thread_for_pictures`). Ba test cũ chỉ đổi chỗ nối dây (`FakeRunEstimator`, `codec=None`); khớp lịch sử thêm cỡ khung `size` (ngoài `quality` và `encoder` của D-191 §3.7), vì `--draft-scale` đổi cỡ.
- **Next action:** chạy `python run_tests.py`, đo bảng sai số, rồi hoàn tất §7 của execute-task.
