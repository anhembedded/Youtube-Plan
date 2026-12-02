# TASK-024 — `vidkit` không treo, không đổ traceback, không bỏ cờ thừa; ước lượng `sample` dùng được

**Status:** ✅ Done (2026-12-02)
**Task type:** Execution
**Reasoning demand:** Medium — năm sửa nhỏ đã rõ chỗ, một số đo phải lấy lại.
**Readiness:** Ready — các phát hiện có chỗ và cách tái hiện trong biên bản rà EPIC-034K; cách làm khóa ở §4.1 và [D-194](../../Docs/Decisions/D-194_vidkit-render-workers-spawn.md).
**Priority:** P2
**Board:** `vidkit` không treo (`spawn`), lỗi ngoài repo có thông báo, cờ thừa là lỗi; ước lượng chỉ từ lịch sử, lúc dựng in thời gian còn lại (D-195)
**Source:** Owner, chat 2026-12-02: *"mở task nhóm 1 và 2 rồi làm luôn đi"* (làm nhóm 1, sửa chỗ dễ vỡ, và nhóm 2, ước lượng `sample`, trong danh sách nâng cấp trợ lý đề xuất sau EPIC-034).
**Risk:** 🟡 — đổi cách khởi động tiến trình vẽ khung chạm mọi lần dựng song song.
**Size:** M — sáu tệp mã, bảy tệp test, tài liệu.
**Gate:** De-risk
**Depends on:** [EPIC-034](../epics/EPIC-034_vidkit-fast-inspection/README.md) (đã đóng); biên bản [EPIC-034K](../epics/EPIC-034_vidkit-fast-inspection/completed/EPIC-034K_review-c-to-j.md)

---

## 1. Context and problem

### 1.1 Context
Sau EPIC-034 còn bốn chỗ dễ vỡ đã tái hiện được và một số đo kém, ghi ở biên bản rà EPIC-034K và Notes của EPIC-034I.

### 1.2 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Bộ test và lệnh dựng treo mãi trên Linux khi có OpenCV | Tiến trình vẽ khung tạo bằng `fork` từ tiến trình đã dùng luồng OpenCV; vá tạm bằng `cv2.setNumThreads(1)` (F-02) và biến môi trường | `VK-32`, `VK-112` |
| PRB-2 | `video-sound`, `video-frame` ngoài repo đổ traceback (F-05) | Tìm gốc repo nằm ngoài khối bắt lỗi | `VK-110`, `VK-106` |
| PRB-3 | `video-doctor` ngoài repo không kiểm gì (F-06, C-3) | Không có repo thì dừng trước mọi hàng | `VK-111` |
| PRB-4 | Cờ thừa của `video-frame` bị bỏ qua không báo (D-2) | Không kiểm tổ hợp cờ | `VK-106` |
| PRB-5 | Ước lượng `sample` lệch +54% đến +743% | Nghi khung mẫu đầu vẽ lạnh (nạp, co ảnh lần đầu) | `VK-112` |

### 1.3 Required inputs
| Input path | Section / Scope | Role (Authoritative / Reference) | Baseline / Effective version |
| :--- | :--- | :--- | :--- |
| `Tasks/epics/EPIC-034_vidkit-fast-inspection/completed/EPIC-034K_review-c-to-j.md` | F-02, F-05, F-06; README §4a D-2, C-3 | Authoritative | `2e76f061` |
| `Tasks/epics/EPIC-034_vidkit-fast-inspection/completed/EPIC-034I_run-time-estimate.md` | Notes, bảng sai số | Authoritative | `2e76f061` |
| `.agents/rules/vidkit-code-rules.md` | §1 đến §9 | Authoritative | `2e76f061` |
| `tools/vidkit/vidkit/render/impl/parallel_scene_renderer.py`, `tools/vidkit/vidkit/project/impl/{standard_run_estimator,video_doctor_cli,environment_probe,video_sound_cli,video_frame_cli,frame_times,repo_root}.py` | toàn tệp | Reference | `2e76f061` |

### 1.4 Scope
- **In-scope:** sáu tệp mã ở §1.3; test ở bốn mức; `tools/vidkit/docs/USAGE.md`, `tools/vidkit/docs/modules/render.md`, `tools/vidkit/docs/modules/project.md`; D-194.
- **Out-of-scope:** các lỗi nhỏ khác của EPIC-034 (F-08, F-09, F-10, F-12, F-13; README §4a trừ D-2, C-3); tốc độ `video-sound`; F-1 và mức `ENV-3` (owner giữ nguyên, D-193).
- **Invariants to preserve:** mỗi tệp ≤400 dòng, mỗi hàm ≤40 dòng; lớp trừu tượng trong `contracts/`, cài đặt trong `impl/`; không thêm gói bên thứ ba; khung `--json` chỉ thêm khóa; ảnh vàng không đổi; khung vẽ song song giống từng byte bản tuần tự.

## 2. Evaluation criteria
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Không treo | Bốn mức test chạy hết **không** đặt `OPENCV_FOR_THREADS_NUM` | PRB-1 |
| CR-2 | Lỗi có thông báo | Ngoài repo: `ERROR` kèm `fix`, thoát 1, không traceback; `video-doctor` in đủ 11 hàng | PRB-2, PRB-3 |
| CR-3 | Ước lượng `sample` dùng được | e.g. lệch dưới 50% trên hai dự án thật (đích của task này, không phải số đo) | PRB-5 |

## 3. Acceptance criteria
- [x] 1. Tiến trình vẽ khung khởi động bằng `spawn`; bỏ `cv2.setNumThreads(1)`; test hồi quy; bốn mức test sạch không cần biến môi trường (CR-1).
- [x] 2. `video-sound`, `video-frame` ngoài repo báo lỗi kèm `--repo`; `video-doctor` ngoài repo in 11 hàng, `ENV-8` đến `ENV-10` là `INFO`; `--project` ngoài repo vẫn là lỗi (CR-2).
- [x] 3. Cờ thừa của `video-frame` là lỗi kèm cách sửa; tổ hợp hợp lệ vẫn chạy.
- [x] 4. ~~Ước lượng `sample` vẽ một khung khởi động không tính giờ; bảng sai số mới trên hai dự án thật trong Notes (CR-3).~~ Đổi theo owner (2026-12-02, [D-195](../../Docs/Decisions/D-195_vidkit-estimate-history-and-time-left.md)): bỏ `sample`; trước khi dựng chỉ ước từ lịch sử (`none` khi chưa có); lúc dựng in thời gian còn lại từ 5% số khung; bảng sai số của dòng này trên hai dự án thật trong Notes.
- [x] 5. USAGE, `modules/render.md`, `modules/project.md` khớp mã cùng commit.

## 4. Approach

### 4.1 Selected solution
- **Locked option / approach:** `spawn` cho mọi hệ điều hành ([D-194](../../Docs/Decisions/D-194_vidkit-render-workers-spawn.md)); hàm `repo_or_report` báo lỗi thay traceback; `video-doctor` không repo thì kiểm máy, tệp Remotion là `INFO` "unknown"; `check_selection` từ chối tổ hợp cờ; một khung khởi động không tính giờ trước ba khung đo.
- **Rationale:** sửa đúng cơ chế đã tái hiện, không thêm tính năng; `spawn` là đường đã chạy trên Windows của owner.
- **Decision / authority reference:** D-194; biên bản EPIC-034K; owner 2026-12-02.

### 4.2 Execution plan
| Step | Target file or object | Action | Expected result |
| :--- | :--- | :--- | :--- |
| 1 | `parallel_scene_renderer.py`, `standard_run_estimator.py` | `spawn`; bỏ vá OpenCV; khung khởi động | Không treo; ước lượng mới |
| 2 | `repo_root.py`, `video_sound_cli.py`, `video_frame_cli.py`, `video_doctor_cli.py`, `environment_probe.py`, `frame_times.py` | Báo lỗi ngoài repo; doctor không repo; kiểm tổ hợp cờ | CR-2 |
| 3 | Test | Hồi quy `spawn`; module ngoài repo; unit tổ hợp cờ; doctor không repo | Ca của §3 |
| 4 | Dự án thật | `VP-011_en` (`preview`, `sample`), `VP-021_en` (`preview`): ước lượng `sample` rồi dựng thật | Bảng sai số |
| 5 | Tài liệu | USAGE, `modules/render.md`, `modules/project.md` | Khớp mã |
| 6 | Toàn bộ | `cd tools/vidkit && python run_tests.py` không biến môi trường; `python3 .github/scripts/check_docs.py` | Bốn mức đạt |

### 4.3 Conditional handling and stop conditions
- **Conditional handling:** tệp vượt 400 dòng thì tách theo việc; một test cũ chỉ đổi chỗ nối dây (thêm tham số cho bản giả) thì sửa và ghi ở Notes.
- **Stop conditions:** khung song song khác bản tuần tự; ảnh vàng đổi; `spawn` làm một lần dựng chậm hơn 20%.

## 5. Output
| File or place | Change |
| :--- | :--- |
| Các tệp ở §1.4 In-scope | Mã, test, tài liệu |

## 6. Verification
| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `cd tools/vidkit && python run_tests.py` (không `OPENCV_FOR_THREADS_NUM`) | Bốn mức đạt | 2026-12-02, không `OPENCV_FOR_THREADS_NUM`: unit 357, module 832, integration 88, regression 48, đều OK | Pass |
| 2 | `tests/module/project/test_commands_outside_a_repository.py`, `TestDoctorOutsideARepository` | Đạt | Trong lần chạy bốn mức trên | Pass |
| 3 | `tests/unit/project/test_frame_times.py` | Đạt | Trong lần chạy bốn mức trên | Pass |
| 4 | Đọc bảng sai số trong `## Notes` (`grep -n "sai số" Tasks/backlog/TASK-024_vidkit-robustness-and-sample-estimate.md`) | `sample` lệch dưới 50% | Bảng trong Notes | Cách cũ Fail trên `VP-021_en`; owner chọn D-195; bảng của thời gian còn lại ghi trong Notes |
| 5 | `git show --stat a22e0076`; đối chiếu USAGE, `render.md`, `project.md` | Khớp | Người rà đối chiếu USAGE, `render.md`, `project.md`, D-194 với mã | Pass |

- **Independent review:** Completed 2026-12-02: một phiên mới chỉ đọc, PASS (0 chặn, 0 lớn, 6 nhỏ); biên bản ở `## Notes` của chính tệp này (`Tasks/backlog/TASK-024_vidkit-robustness-and-sample-estimate.md`).

## Notes (2026-12-02)
- **Kết quả cuối (sau D-195).** Owner chọn phương án (b): `sample` bị bỏ, không vẽ khung nào để ước lượng; trước khi dựng chỉ có `history` (không có thì `estimate: none yet`); trong lúc vẽ, từ 5% số khung, dòng tiến độ in `about N s left` theo tốc độ đo từ khi khung đầu ra. Độ chính xác của dòng này, đo một lần mỗi dự án trên máy này (`spawn`, `libx264`; "thật" là từ dòng đó tới khi vẽ xong):

| Dự án / mức | 5% | 10% | 25% | 50% | 75% |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `VP-021_en` `preview` (5336 khung, vẽ 88 s) | +22% | +59% | +26% | -12% | -3% |
| `VP-011_en` `sample` (vẽ khoảng 95 s) | -15% | +3% | +37% | +12% | +12% |
| `VP-011_en` `preview` (vẽ khoảng 10 s) | 5 s / 9 s | 18 s / 7 s | 10 s / 6 s | 5 s / 4 s | 3 s / 2 s |

  Lúc đầu con số còn lệch khi phần đầu video vẽ chậm hay nhanh hơn phần sau (VP-021_en); từ khoảng giữa trở đi lệch dưới 15%. Video ngắn lệch theo phần trăm nhiều nhưng chỉ vài giây. Lần đo đầu tính tốc độ từ lúc bắt đầu vẽ (gồm khởi động tiến trình) cho +69% ở 5%; đổi sang tính từ khung đầu ra.
- Bốn mức test sau D-195 (trước sửa cách tính tốc độ từ khung đầu): unit 356, module 833, integration 88, regression 48, OK; guard `check_docs.py` 1272 tệp OK.
- Phần dưới là số đo và thử nghiệm trước khi owner chọn (b).
- **Bảng sai số của `sample`** (máy này, Linux, `libx264`, tiến trình vẽ bằng `spawn`; "ước" là lần `--estimate-only` rồi lần ước trong chính lệnh dựng; "thật" là `video-build total` của lần dựng đó):

| Dự án / mức | Trước TASK-024 (3 khung, không khởi động) | Nay: ước / thật | Lệch |
| :--- | :--- | :--- | :--- |
| `VP-011_en` `preview` | 165 s / 19,6 s (+743%) | 16 s, 22 s / 19,2 s | -17%, +15% |
| `VP-011_en` `sample` | 542 s / 119,6 s (+353%) | 75 s, 70 s / 104,5 s | -28%, -33% |
| `VP-021_en` `preview` | 288 s / 140,3 s (+105%) | 415 s, 190 s / 115,9 s | +258%, +64% |

  Ba lần `--estimate-only` nữa trên `VP-021_en` `preview` (đĩa đã nóng): 183, 189, 213 s, tức +58% đến +84%. Lần 415 s là lần đầu, đĩa còn lạnh. **Đích CR-3 (e.g. dưới 50%) không đạt trên `VP-021_en`.** Khung khởi động cải thiện cả ba dòng so với trước, nên giữ.
- **Thử, không giữ (không commit):** 15 khung thay 3: `VP-021_en` 106 đến 117 s (đúng) nhưng `VP-011_en` `preview` 60 s (+212%), `sample` 187 s (+79%). Cụm khung liền nhau (3 x 8, 5 x 8, 3 x 16; khung đầu mỗi cụm không tính): `VP-011_en` `preview` 3 đến 4 s (-80%), `sample` 14 đến 20 s (-81% đến -87%), `VP-021_en` 80 đến 177 s (-31% đến +53%). Không cách nào ổn định trên cả hai dự án. Kết luận: vẽ vài khung trong tiến trình cha không phản ánh được lần dựng thật (bộ đệm theo cụm của tiến trình vẽ, mã hóa, khởi động tiến trình, trộn âm thanh). `history` vẫn là cách tin được (EPIC-034I: -3,9% đến +8,9%).
- **Đề xuất cho owner (chưa làm):** (a) giữ `sample` như hiện tại và ghi trong USAGE là ước lượng thô, sai đến khoảng gấp 2 đến 3 lần; hoặc (b) thay bằng ước lượng trong lúc dựng: sau khoảng 5% số khung, in thời gian còn lại theo tốc độ đo thật (chính xác hơn nhiều, nhưng không còn cho biết trước khi dựng).
- `spawn` làm mỗi lần dựng song song chậm thêm khoảng 1 s lúc khởi động (`VP-011_en` `preview` 20,3 s so với 18,7 đến 19,6 s trước đây; mỗi bên một lần đo, máy có thể bận khác nhau).
- Test cũ đổi chỗ nối dây: bản giả `InProcessPool` của `tests/module/render/test_parallel.py` nhận thêm `mp_context`; unit test của ước lượng đếm 4 khung vẽ (1 khởi động + 3 đo).

- **Rà độc lập (2026-12-02, phiên mới chỉ đọc; độc lập về ngữ cảnh, không về mô hình):** PASS, 0 chặn, 0 lớn, 6 nhỏ. Người rà chạy unit 357 và module 832 không biến môi trường (OK); dựng song song thật trên dự án mẫu (`--workers 3` và `2`) không cảnh báo, không sót bộ nhớ chung; test hồi quy `spawn` thất bại trên mã cũ; thử 9 tổ hợp cờ hợp lệ (chạy) và 5 tổ hợp thừa (lỗi kèm cách sửa); `video-doctor` ngoài repo in đủ 11 hàng. Sáu lỗi nhỏ đã sửa cùng ngày: T24-1 câu chú thích khung khởi động nói quá (chỉ làm ấm khung mẫu đầu); T24-2 thiếu kiểu `Reporter`; T24-3 tóm tắt của `video-doctor` ngoài repo nay nêu hàng chưa kiểm; T24-4 `check_selection` chạy trước khi dựng cảnh; T24-5 USAGE: hai cách chọn giây là lỗi của dòng lệnh (thoát 2); T24-6 D-194 ghi số đo một lần là số đo, không phải dữ kiện chắc.
- **Ngoài phạm vi, người rà liệt kê (chưa sửa):** chạy ngoài repo vẫn đổ traceback ở `video-make`, `video-storyboard`, `video-scenes-split`, `video-scene`, `video-check`, `video-build`, `video-review`, `video-subtitles`, `video-pacing`, `video-retime`, `video-next`, `video-join-voice`; vài lệnh báo `file: .` (có thể tìm repo từ thư mục hiện tại thay vì thư mục dự án, chưa kiểm). Một quan sát chưa xác nhận: `video-frame` trong vòng lặp shell đọc heredoc báo "ffmpeg did not report a mean volume", có thể vì ffmpeg đọc stdin (thiếu `-nostdin`).
