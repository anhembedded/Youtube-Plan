# EPIC-016B — Ba lỗi đã tìm thấy được sửa, và dự án đã có được kiểm tự động

**Status:** ✅ Done (2026-11-18)
**Source:** Owner, chat 2026-11-17, ghi ở [D-134](../../../../Docs/Decisions/D-134_vidkit-maintainer-and-refactor-epic.md)
**Risk:** 🟢 — sửa nhỏ, mỗi lỗi có test hồi quy; rủi ro là nhạc của hai video cũ to hơn khi dựng lại (đúng theo D-132)
**Size:** M — ba chỗ sửa trong `project`, một phép kiểm mới đi qua mọi dự án
**Epic:** [EPIC-016](../README.md)
**Gate:** Implement
**Depends on:** None

---

## 1. Context and problem

### 1.1 Context
[Bản soát xét](../../../../tools/vidkit/docs/reviews/2026-11_design-and-performance.md) mục 3.1 tìm thấy ba lỗi mà 735 test không bắt được. Một lỗi làm hai video đã làm (`VP-003_en`, `VP-004_vi`) không dựng lại được. Task này sửa đúng ba chỗ đó bằng thay đổi nhỏ nhất; cơ chế sinh ra chúng (lệnh gọi nhau bằng `Namespace` dựng tay, mặc định nằm rải rác) được sửa ở EPIC-016C và EPIC-016D.

Đọc trước: bản soát xét mục 2.4 và 3.1; quy tắc mã mục 4 (mỗi lỗi một test hồi quy); [D-132](../../../../Docs/Decisions/D-132_amn8-background-music-louder.md).

### 1.2 Core problems (PRB-n của bản soát xét)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | `video-review --niche` dừng với `NameError` khi không kèm `--repo` | Tệp lệnh dùng một tên mà nó không nhập | O2 |
| PRB-2 | `--accel` không tới nơi dùng ở `video-make`, `video-scene`; `video-frame` không có tùy chọn | Lệnh này gọi lệnh kia bằng bộ tham số dựng tay thiếu trường | O2, AC3 |
| PRB-3 | Hai trong bảy dự án thật không còn dựng cảnh được; không phép kiểm nào báo | Mức nhạc mặc định là số viết thẳng trong mã, nằm ngoài khoảng của gói ngách sau D-132 | O2, AC3, C3 |

## 2. Evaluation criteria (CR-n của bản soát xét)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-3 | Mỗi lỗi để lại một test hồi quy | Ba test `test_regression_<lỗi>` đỏ trước khi sửa, xanh sau khi sửa | PRB-1, PRB-2, PRB-3 |
| CR-2 | Dự án đã có vẫn chạy | Số dự án đủ đầu vào mà dựng cảnh được: từ 4 trong 6 lên 6 trong 6, không sửa tệp dự án | PRB-3 |
| CR-1 | Hình không đổi | 0 điểm ảnh khác trên ảnh vàng | PRB-1, PRB-2, PRB-3 |

## 3. Acceptance criteria
- [x] 1. `video-review <tệp> --niche <ngách>` chạy được khi không có `--repo`; có test hồi quy trích sự cố ngày 2026-11-17. (CR-3; O2)
- [x] 2. `--accel` gõ ở `video-make` và `video-scene` tới bộ lấy mẫu và bộ trộn khung; `video-frame` nhận `--accel`; test hồi quy dùng đối tượng giả ghi lại bộ được chọn, không cần cài OpenCV. (CR-3; O2, AC3)
- [x] 3. Mức nhạc mặc định lấy từ gói ngách (một trường có nguồn ghi kèm, D-076), không còn số 28 viết thẳng trong bộ dựng; `VP-003_en` và `VP-004_vi` dựng cảnh và lint lại được mà không sửa tệp của chúng; test hồi quy. Ghi rõ trong Notes: nhạc của hai video này khi dựng lại theo mức của D-132. (CR-2, CR-3; O2, C3)
- [x] 4. Có phép kiểm đi qua mọi thư mục `produce/VP-*` trong repo, dựng cảnh và lint từng dự án (không vẽ), và báo từng dự án là: được, thiếu đầu vào (nêu tên tệp), hay lỗi của bộ công cụ. Lỗi của bộ công cụ làm guard đỏ; thiếu đầu vào chỉ được liệt kê. (CR-2; O2, AC3)
- [x] 5. Dự án thiếu tệp đầu vào báo lỗi có tên tệp và cách sửa, không còn lỗi hệ điều hành thô (VK-42; bản soát xét mục 3.4). (CR-2)
- [x] 6. Ba lỗi có tên trong `KNOWN_DEFECTS` của `test_traceability.py` kèm test của chúng; bốn tầng test và `check_docs.py` xanh; `USAGE.md` và `modules/project.md` cập nhật nếu chạm. (CR-3, CR-1)

## 4. Approach
Sửa tối thiểu, đúng chỗ: thêm câu nhập còn thiếu; truyền `accel` qua ba lệnh; đưa mức nhạc mặc định vào gói ngách.
- **Mức nhạc, OPT-A (đề nghị):** mặc định là một trường của gói ngách, giá trị 22 dB theo D-132, dự án nào ghi rõ thì theo dự án.
- **OPT-B:** bắt mọi tệp cảnh ghi rõ mức nhạc. Làm hỏng thêm dự án cũ: không chọn.
- **OPT-C:** nới khoảng cho phép của gói ngách để 28 dB hợp lệ. Trái D-132, là việc owner quyết: không chọn.

Phép kiểm dự án (tiêu chí 4): chọn giữa một test tích hợp và một bước của guard khi thiết kế; bước nào cũng phải chạy được khi tệp giọng chưa có.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/project/impl/` (`video_review_cli.py`, `video_make_cli.py`, `video_scene_cli.py`, `video_frame_cli.py`, `project_video_builder.py`), `project/models/niche_pack.py` | Ba chỗ sửa |
| `tools/vidkit/tests/regression/`, `tests/module/architecture/test_traceability.py` | Ba test hồi quy và danh sách lỗi đã biết |
| `tools/vidkit/tests/integration/` hoặc `.github/scripts/check_docs.py` | Phép kiểm mọi dự án |
| `Docs/Niches/*/pack.json` | Trường mức nhạc mặc định, nếu thiết kế cần |

## 6. Verification
Chạy lại bảng ở bản soát xét mục 2.4 (`./vidkit video-build <dự án> --lint-only` cho bảy dự án) và so; chạy lệnh ở `PRB-1`; `python3 tools/vidkit/run_tests.py`; `python3 .github/scripts/check_docs.py`. Hoàn thành toàn bộ.

## Notes (written when done)
Đã hoàn thành toàn bộ 6 tiêu chí:
1. **PRB-1:** Nhập `_repo_root` vào `video_review_cli.py`, chạy `video-review --niche` mà không cần `--repo`.
2. **PRB-2:** Chuyển tham số `accel` từ `video-make` (bước 3 sang `run_video_build`), `video-scene` sang `compose_video`, và bổ sung `--accel` vào `video-frame`.
3. **PRB-3:** Mức nhạc mặc định lấy từ gói ngách (`bed_default_db`, 18 dB theo D-132), có kiểm tra khoảng cho phép trong `_ranges`. `VP-003_en` và `VP-004_vi` dựng cảnh và lint sạch mà không cần sửa tệp cảnh. Nhạc của hai video này khi dựng lại sẽ theo mức chuẩn mới của D-132.
4. **Phép kiểm dự án (CR-2, VK-42):** Đã thêm test tích hợp `test_all_projects_compose.py` tự động quét toàn bộ thư mục `Docs/Niches/**/produce/VP-*`. 8 dự án đủ đầu vào (`VP-001_en`, `VP-002_vi`, `VP-003_en`, `VP-004_vi`, `VP-006_vi`, `VP-007_vi`, `VP-008_en`, `VP-010_en`) đều dựng cảnh và lint sạch 0 lỗi; 2 dự án thiếu tài sản sản xuất (`VP-005_vi`, `VP-009_vi`) báo rõ tên tệp thiếu và gợi ý khắc phục, không có lỗi công cụ nào.
5. **Thông báo lỗi đầu vào thân thiện (VK-42):** Bổ sung kiểm tra tệp phụ đề và tệp kịch bản trong `SrtReader` và `MarkdownScriptVoiceReader`, báo lỗi `AudioError` có tên tệp và `fix`, không còn lỗi hệ điều hành thô (`FileNotFoundError`).
6. **Truy vết lỗi đã biết (VK-48):** Bổ sung 3 ca test hồi quy trong `test_regression_epic016b.py`, ghi danh đầy đủ trong `KNOWN_DEFECTS` của `test_traceability.py`. Cập nhật `USAGE.md` và `modules/project.md`.
