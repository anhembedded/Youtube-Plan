# D-193 — `video-doctor`: Node.js và `node_modules` của Remotion là `INFO`, không `FLAG`

**Scope:** [EPIC-034](../../Tasks/epics/EPIC-034_vidkit-fast-inspection/README.md)
**Date:** 2026-12-01
**Status:** Accepted
**Decided by:** Owner trong chat, 2026-12-01: *"hạ ENV-7 ENV-8 xuống INFO, giữ phần còn lại"* (trả lời hai câu hỏi cuối biên bản rà [EPIC-034K](../../Tasks/epics/EPIC-034_vidkit-fast-inspection/completed/EPIC-034K_review-c-to-j.md): C-1 và F-1; "giữ phần còn lại" là giữ nguyên các mục còn lại). Dịch: hạ hai hàng `ENV-7` (Node.js) và `ENV-8` (`node_modules` của Remotion) từ `FLAG` xuống `INFO`; mọi thứ khác giữ nguyên.
**Answers:** C-1 của [README EPIC-034 §4a](../../Tasks/epics/EPIC-034_vidkit-fast-inspection/README.md); sửa D-191 §3.6 (D-191 không đổi, bản ghi này thay phần Node.js của nó)

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner quyết, trích một lần rồi dịch |

## 1. Context
D-191 §3.6 cho `video-doctor` coi Node.js và `node_modules` của Remotion là thứ bắt buộc (`FLAG`, thoát 1). Rà K (F-11 mục 3, R2-2) thấy cổng "sửa mọi `FLAG`" không thể thỏa trên máy chỉ làm dự án không có `motions`: dự án mẫu và phần lớn video không cần Node.js. Dự án có `motions` mà thiếu Remotion vẫn được `video-check` chặn bằng lỗi `CHECK-MOTION-DEPS`.

## 2. Options
| Option | Benefit | Cost and risk |
| :--- | :--- | :--- |
| A. Giữ `FLAG` | Báo sớm cho dự án có `motions` | Cổng không thỏa với dự án không dùng Remotion; dòng mẫu `08_FINAL_QC` đòi điều không thể |
| B. Hạ `ENV-7`, `ENV-8` xuống `INFO` (chọn) | Cổng thỏa được; `CHECK-MOTION-DEPS` vẫn là chốt chặn của dự án có `motions` | Người có `motions` chỉ thấy `INFO` ở `video-doctor` cho tới khi `video-check` báo lỗi |

## 3. Decision
Phương án B. `ENV-7`, `ENV-8` là `INFO` với chữ nói rõ chỉ dự án có `motions` cần chúng. `ENV-9` (`components.json`) và `ENV-10` (`render_bridge.mjs`) vẫn `FLAG` (tệp của repo, thiếu là hỏng kho). `ENV-3` (`raqm`) vẫn `FLAG`. `motion_ready()` không đổi nên `CHECK-MOTION-DEPS` vẫn liệt kê cả Node.js và `node_modules`.

**Giữ nguyên theo lời owner:** `LINT-SUBJECT` và `LINT-SAFE-AREA` mức `error` mặc định (F-1); `video-doctor` ngoài Git (F-06) và `sample` của ước lượng không đổi; không sửa thêm lỗi nhỏ nào khác.

## 4. Consequences
Mã `environment_probe.py` và các test của `video-doctor`; USAGE, Vocabulary, `inspection.md`, `TUTORIAL.md`, `validate-production` đã đổi cùng commit. Hết mâu thuẫn giữa dòng `08_FINAL_QC` ("`video-doctor` không còn `FLAG`") và `TUTORIAL.md` bước 0. Hệ quả: một máy thiếu Node.js nay thoát 0.

## 5. Open questions
Không có.
