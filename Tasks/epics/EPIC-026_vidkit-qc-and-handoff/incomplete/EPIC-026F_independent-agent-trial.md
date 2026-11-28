# EPIC-026F — Kiểm hồi quy và bàn giao bằng một phiên AI mới

**Status:** 🔵 Backlog

**Task type:** Review

**Reasoning demand:** High

**Readiness:** Blocked — cần kết quả EPIC-026B, EPIC-026C, EPIC-026D, EPIC-026E.

**Source:** [Nguồn yêu cầu và mục tiêu của epic](../README.md), 2026-11-29.

**Risk:** 🟡 — Bài đánh giá ban đầu dùng người kiểm đã biết đáp án. Chưa đo khả năng tiếp quản của một phiên AI mới.

**Size:** M

**Epic:** [EPIC-026](../README.md)

**Gate:** De-risk · Toolkit

**Depends on:** [EPIC-026B](EPIC-026B_shared-qc.md), [EPIC-026C](EPIC-026C_handoff-state.md), [EPIC-026D](EPIC-026D_preserve-last-good-build.md), [EPIC-026E](EPIC-026E_machine-readable-next.md)

## 1. Context and problem

### 1.1 Context

Mốc tái hiện trên bản sao của mẫu là [SRC-518](../../../../Docs/Evidence/SRC-518.txt).

### 1.2 Core problems

PRB-1. Bài đánh giá ban đầu dùng người kiểm đã biết đáp án. Chưa đo khả năng tiếp quản của một phiên AI mới.

### 1.3 Required inputs

| Input path | Section / Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| [Epic](../README.md) | §2 và §4, kết quả và điều kiện qua mốc | Authoritative | 2026-11-29 |
| [Đặc tả Vidkit](../../../../tools/vidkit/docs/SPEC.md) | VK-26, VK-31, VK-55 | Authoritative | `0a83e03d` |
| [Bằng chứng](../../../../Docs/Evidence/SRC-518.txt) | Ca mẫu, lệnh và kết quả dùng làm đối chứng | Reference | Windows, 2026-11-29 |
| [TUTORIAL.md](../../../../tools/vidkit/docs/TUTORIAL.md) | Mẫu VP-901_en | Reference | `0a83e03d` |
| [video_next_cli.py](../../../../tools/vidkit/vidkit/project/impl/video_next_cli.py) | các bước 1–6 | Reference | `0a83e03d` |

### 1.4 Scope

- **In-scope:** Rà soát độc lập trên bản sao VP-901_en. Người chuẩn bị giữ đáp án và log riêng; chỉ giao cho phiên mới đường dẫn project và yêu cầu sửa tiêu đề một cảnh, kiểm rồi bàn giao.
- **Out-of-scope:** Sửa mã trong lúc rà soát; chuyển phát hiện về đúng task.
- **Invariants to preserve:** Ngưỡng thuộc pack của ngách (D-076). Owner duyệt bản cuối (Clarify C7). Dùng bản sao để gây lỗi. Giữ khả năng mở project đang có và phân biệt bản preview với bản bàn giao.

## 2. Evaluation criteria

CR-1. Chạy ma trận trên bản sao độc lập và chạy python tools/vidkit/run_tests.py từ gốc repo. Kết quả trả lời PRB-1.

## 3. Acceptance criteria

- [ ] 1. Chạy lại các ca ưu tiên 0/1, project cũ và --repo ngoài Git. Đối chiếu kết quả thực tế, mã thoát và hash với tiêu chí B–E; mọi sai lệch có bằng chứng và task nhận lại. (EPIC-026 §2, C7.)
- [ ] 2. Phiên mới tự tìm lệnh, sửa đúng cảnh, xử lý một lỗi kỹ thuật có thể sửa và dừng đúng lúc khi gặp mục cần xem. Ghi số lần gọi lệnh, thời gian, số lần người chỉ kỹ thuật và số yêu cầu duyệt đúng. (EPIC-026 §2, C7.)
- [ ] 3. Ca sạch có MP4, QC và bằng chứng để owner duyệt; ca lỗi không được trình là đạt. Mục tiêu 0 lần người chỉ lệnh hoặc sửa file hộ. Ghi môi trường, giới hạn mẫu và kết quả kiểm hồi quy. (EPIC-026 §2, C7.)

## 4. Approach

### 4.1 Selected solution

Rà soát độc lập trên bản sao VP-901_en. Người chuẩn bị giữ đáp án và log riêng; chỉ giao cho phiên mới đường dẫn project và yêu cầu sửa tiêu đề một cảnh, kiểm rồi bàn giao.

### 4.2 Execution plan

1. Chuẩn bị bản sao sạch, bản có lỗi và đáp án từ A–E. Ghi trước kết quả mong đợi và lưu riêng với prompt của người thử.
2. Mở phiên độc lập và giao việc; quan sát chỉ qua nhật ký. Ghi lần can thiệp hoặc lúc phiên bị chặn trước khi cung cấp hỗ trợ.
3. Đối chiếu file, số đo, gói bàn giao và toàn bộ test hồi quy. Phân loại lỗi về task chịu trách nhiệm rồi cập nhật tracking.

### 4.3 Conditional handling and stop conditions

Nếu máy thiếu phụ thuộc, ghi là chưa kiểm chứng kèm môi trường. Nếu có ca bàn giao sai, giữ epic mở và trả lỗi về B–E.

## 5. Output

Điền kết quả và liên kết bằng chứng vào §6, ghi số đo của phiên mới, kết luận và task nhận lỗi.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Chạy ma trận trên bản sao độc lập và chạy python tools/vidkit/run_tests.py từ gốc repo. | Đạt tiêu chí 1 ở §3 | Chưa chạy | Not done |
| 2 | Lưu yêu cầu ban đầu, nhật ký nguyên văn và số đo; đối chiếu ảnh trước/sau ở giây 2, 8, 16, 20. | Đạt tiêu chí 2 ở §3 | Chưa chạy | Not done |
| 3 | Đối chiếu bàn giao ca sạch và ca lỗi với file thực tế; ghi kết luận độc lập trong task này. | Đạt tiêu chí 3 ở §3 | Chưa chạy | Not done |

- **Independent review:** Pending fresh reviewer context, theo D-070.
