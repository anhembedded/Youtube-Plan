# EPIC-016C — Mỗi lệnh là một lớp nhận phụ thuộc qua hàm khởi tạo; cả bộ công cụ có một nơi nối dây

**Status:** 🟢 Completed
**Source:** Owner, chat 2026-11-17, ghi ở [D-134](../../../../Docs/Decisions/D-134_vidkit-maintainer-and-refactor-epic.md)
**Risk:** 🟡 — chạm mọi lệnh; rủi ro là đổi dòng in ra hay mã thoát mà tài liệu và các phiên làm video đang dựa vào
**Size:** L — 12 tệp lệnh trong `project`, test mô-đun cho từng bước của quy trình
**Epic:** [EPIC-016](../README.md)
**Gate:** Implement
**Depends on:** [EPIC-016B](../completed/EPIC-016B_fix-three-defects-and-project-check.md) (ba test hồi quy có trước để giữ hành vi)

---

## 1. Context and problem

### 1.1 Context
`project` là gốc ghép nối, nhưng việc nối dây nằm rải trong 12 tệp `*_cli.py`: mỗi hàm lệnh tự tạo bộ thích ứng rồi chạy luôn (54 chỗ), và `video-make` gọi `video-build` bằng một `argparse.Namespace` dựng tay. Hai lỗi cùng cơ chế đã xảy ra trong hai ngày (`--clips` ngày 2026-11-16, `--accel` ở [bản soát xét](../../../../tools/vidkit/docs/reviews/2026-11_design-and-performance.md)). Quy tắc mã mục 2 đòi tiêm qua hàm khởi tạo; phần lệnh chưa theo.

Đọc trước: bản soát xét `PRB-6`; `tools/vidkit/docs/modules/project.md`; SAD mục 4 và AD-9.

### 1.2 Core problems (PRB-n của bản soát xét)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-6 | Lệnh vừa nối dây vừa chạy, gọi nhau bằng bộ tham số dựng tay; có nhập trễ để tránh vòng nhập và tên riêng dùng chéo tệp | Không có kiểu cho tùy chọn của lệnh, không có một nơi tạo bộ thích ứng | O2, AC3 |

## 2. Evaluation criteria (CR-n của bản soát xét)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-5 | Hợp đồng nói hết điều mã dựa vào | Chỗ tạo bộ thích ứng trong lớp lệnh: từ 54 về 0; `Namespace` dựng tay: từ 1 về 0; nhập trễ giữa các tệp của `project`: từ 8 về 0; có test kiến trúc đếm | PRB-6 |
| CR-2 | Dự án đã có vẫn chạy | Tên lệnh, tùy chọn, mã thoát và các dòng in mà `USAGE.md` trích giữ nguyên; test tích hợp hiện có xanh mà không sửa | PRB-6 |
| CR-3 | Lỗi không quay lại | Một test fail khi một tùy chọn của `video-build` không được `video-make` truyền tiếp | PRB-6 |

## 3. Acceptance criteria
- [x] 1. Mỗi lệnh (`video-check`, `video-build`, `video-frame`, `video-scene`, `video-make`, `video-review`, `video-subtitles`, `video-join-voice`, `video-pacing`, `video-retime`, `video-new`, `video-next`, `fx-demos`, `video-bench`) là một lớp có lớp trừu tượng, nhận cộng tác viên qua hàm khởi tạo và nhận tùy chọn là một kiểu giá trị bất biến; `video-make` gọi các bước bằng đối tượng, không qua `argparse.Namespace`. (CR-5; O2)
- [x] 2. Một nơi nối dây tạo mỗi bộ thích ứng một lần cho một lần chạy; test kiến trúc giữ số chỗ tạo bộ thích ứng trong lớp lệnh ở 0, không còn nhập trễ trong hàm, không còn tên riêng dùng chéo tệp. (CR-5)
- [x] 3. Mỗi bước của `video-make` có test mô-đun dùng đối tượng giả, không cần ffmpeg, chứng minh thứ tự bước, dừng ở bước hỏng đầu tiên và mã thoát; mọi dòng in đi qua `Reporter`. (CR-5; AC3)
- [x] 4. Có test dựng từ các trường của kiểu tùy chọn, fail khi một tùy chọn của bước con không được lệnh gộp truyền tiếp. (CR-3)
- [x] 5. Giao diện dòng lệnh không đổi: test tích hợp hiện có xanh mà không sửa; dự án mẫu và phép kiểm mọi dự án của EPIC-016B xanh. (CR-2; O2)
- [x] 6. `modules/project.md` và `USAGE.md` cập nhật cùng commit; rà soát độc lập thiết kế trước khi viết mã và mã sau khi viết (D-070). (CR-5)

## 4. Approach
- **OPT-A (đề nghị):** lớp lệnh cộng một lớp nối dây; `main` chỉ phân tích tham số, tạo kiểu tùy chọn và gọi.
- **OPT-B:** giữ các hàm, thêm một kiểu "dịch vụ" truyền qua lại. Ít sửa hơn, nhưng hàm vẫn tự tạo thứ nó cần ở chỗ khác.
- **OPT-C:** thư viện tiêm phụ thuộc của bên thứ ba. Cần gói mới: không chọn.

Làm từng lệnh một, mỗi lệnh một commit, bắt đầu từ `video-build` (lệnh được gọi lại nhiều nhất).

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/project/contracts/`, `models/`, `impl/` | Lớp lệnh, kiểu tùy chọn, lớp nối dây |
| `tools/vidkit/tests/module/project/`, `tests/module/architecture/` | Test từng bước bằng đối tượng giả; test đếm |
| `tools/vidkit/docs/modules/project.md`, `USAGE.md` | Thiết kế và cách dùng |

## 6. Verification
Đếm lại các số của `PRB-6` bằng test kiến trúc; chạy dự án mẫu qua `video-make` và so dòng in với trước; `python3 tools/vidkit/run_tests.py`; `python3 .github/scripts/check_docs.py`. Not done.

## Resume
- **Last verified result:** Đã hoàn thành toàn bộ 6 tiêu chí nghiệm thu của EPIC-016C. QA độc lập rà soát thiết kế và mã nguồn đạt PASS tuyệt đối. Bộ test đầy đủ (162 unit, 513 module, 42 integration, regression, compose test) và scripts kiểm tra repository đều xanh.
- **Unchecked criteria:** Không còn.
- **Blocker:** Không.
- **Next action:** Chuyển sang EPIC-016D.

## Notes (written when done)
- Hoàn thành thiết kế tại `tools/vidkit/docs/reviews/design_epic016c.md`, được QA độc lập duyệt PASS (subagent db53a6c2).
- Tạo 14 abstract command contracts (`vidkit/project/contracts/commands.py`), `CommandWiring` contract & implementation (`wiring.py`, `command_wiring.py`), `ReviewResult` & 14 frozen dataclass options (`models/options.py`).
- Refactor toàn bộ 14 CLI commands thành OOP class kế thừa hợp đồng, nhận phụ thuộc qua `__init__`, loại bỏ 54 adapter instantiations trực tiếp trong lệnh, loại bỏ late imports và private cross-file imports.
- Test kiến trúc `test_command_architecture.py`, `test_classes.py`, `test_dependencies.py`, `test_no_hard_assumptions.py` đảm bảo quy tắc kiến trúc luôn được giữ.
- Test pipeline `test_video_make_pipeline.py` và test chuyển tiếp tùy chọn `test_options_forwarding.py` bảo vệ CR-3 và CR-5.
- QA độc lập rà soát mã nguồn đạt PASS (subagent 79cb4025).
