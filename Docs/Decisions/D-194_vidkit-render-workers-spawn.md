# D-194 — `vidkit`: các tiến trình vẽ khung khởi động bằng `spawn` trên mọi hệ điều hành

**Scope:** [TASK-024](../../Tasks/backlog/TASK-024_vidkit-robustness-and-sample-estimate.md)
**Date:** 2026-12-02
**Status:** Accepted
**Decided by:** Trợ lý, Tier B (cách cài đặt bên trong bộ công cụ đã duyệt ở [D-067](D-067_video-toolkit-vidkit-python.md)); owner giao việc trong chat 2026-12-02: *"mở task nhóm 1 và 2 rồi làm luôn đi"*.
**Answers:** phát hiện F-02 và lỗi treo của bộ test ở biên bản [EPIC-034K](../../Tasks/epics/EPIC-034_vidkit-fast-inspection/completed/EPIC-034K_review-c-to-j.md)

| Label | Meaning |
| :--- | :--- |
| ✅ Fact | đã xác nhận từ nguồn có tên, kèm ngày kiểm |
| 🤖 Assistant decision | trong phạm vi đã duyệt: trợ lý quyết, ghi lại và báo owner |

## 1. Context
✅ Trên Linux, `ParallelSceneRenderer` tạo tiến trình vẽ bằng `fork` (mặc định của Python trên Linux). Ngày 2026-12-01, khi máy có OpenCV: cả bộ test mức module treo ở `tests/module/render/test_parallel` sau khi các test trước đã dùng luồng OpenCV, và một `video-build` treo sau khi bộ ước lượng thời gian vẽ khung mẫu trong tiến trình cha (EPIC-034I Notes). Một tiến trình đã có luồng rồi `fork` có thể để tiến trình con kẹt ở một khóa mà không luồng nào nhả. Cách vá tạm lúc đó là `cv2.setNumThreads(1)` trong bộ ước lượng (rà K gọi là trạng thái chung ẩn, F-02) và biến `OPENCV_FOR_THREADS_NUM=1` khi chạy test.

## 2. Options
| Option | Benefit | Cost and risk | Evidence |
| :--- | :--- | :--- | :--- |
| A. Giữ `fork`, ép OpenCV một luồng ở mọi chỗ trước khi vẽ | Không đổi thời gian khởi động | Chỉ chặn OpenCV; thư viện có luồng khác vẫn gây treo; trạng thái chung của cả tiến trình | F-02 của rà K |
| B. `spawn` trên mọi hệ điều hành (chọn) | Không mang trạng thái luồng sang tiến trình con; giống đường chạy trên Windows của owner (đã dùng `spawn`, `modules/render.md` §5.4) | Khởi động tiến trình con chậm hơn khoảng 1 s mỗi lần dựng | Số đo một lần mỗi bên, máy có thể bận khác nhau (không phải dữ kiện chắc): VP-011_en `preview` 20,3 s với `spawn` so với 18,7 đến 19,6 s với `fork` (máy này, 2026-12-02); ✅ bốn mức test chạy hết không cần biến môi trường (2026-12-02) |
| C. `forkserver` | Khởi động nhanh hơn `spawn` | Không có trên Windows, nên hai đường chạy khác nhau | — |

## 3. Decision
Phương án B: `ProcessPoolExecutor(..., mp_context=multiprocessing.get_context("spawn"))`. Bỏ `cv2.setNumThreads(1)` của bộ ước lượng (hết F-02). Một đường chạy cho Linux và Windows.

## 3a. Constitution check
| Invariant (`.agents/rules/constitution.md` §5) | Passes? | Evidence |
| :--- | :--- | :--- |
| 1 Evidence over assertion | ✅ | Thời gian đo trên VP-011_en, một lần mỗi bên, ghi là số đo của máy này |
| 2 One source of truth | ✅ | Một đường khởi động cho mọi hệ điều hành |
| 6 Smallest end-to-end first | ✅ | Một dòng mã, không thêm gói |
| 8 Human gates never bypassed (not Tier C) | ✅ | Không tiền, không công cụ mới, không xuất bản |
| 12 Remake, never copy | không đụng | Không đụng nội dung |
| Reversible; no money, account, publishing or third-party material | ✅ | Đổi lại một tham số |

## 4. Consequences
Mỗi lần dựng song song trên Linux chậm thêm khoảng 1 s lúc khởi động. Bộ test không còn cần `OPENCV_FOR_THREADS_NUM=1`. `tools/vidkit/docs/modules/render.md` §5.4 ghi lại.

## 5. Open questions
Không có.
