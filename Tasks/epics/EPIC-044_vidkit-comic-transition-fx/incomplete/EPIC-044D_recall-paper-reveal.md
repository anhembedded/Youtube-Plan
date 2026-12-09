# EPIC-044D — Recall mở đáp án đúng lúc và giữ đủ thời gian đọc

**Status:** 🔵 Backlog\
**Task type:** Execution\
**Reasoning demand:** High\
**Readiness:** Blocked — Hoàn thành task phụ thuộc và cập nhật DoR trước khi chạy.\
**Risk:** 🟡\
**Size:** M\
**Source:** [EPIC-044](../README.md)\
**Epic:** [EPIC-044](../README.md)\
**Gate:** Implement\
**Depends on:** A

## 1. Context and problem

### 1.1 Context

Dùng mục tiêu và ràng buộc trong [Epic](../README.md). Xử lý đúng một phần bàn giao để kết quả có thể tái hiện độc lập.

### 1.2 Core problem

Chuyển cảnh Recall phải giấu đáp án và bảo toàn nhịp tự nhớ.

### 1.3 Required inputs

- **Authoritative** Contract 044A và [TR-32 trong storyboard](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/06_VISUAL_STORYBOARD.md).
- **Reference** [FX README](../../../../tools/vidkit/docs/fx/README.md).

### 1.4 Scope

- **In-scope** Recall mở đáp án đúng lúc và giữ đủ thời gian đọc.
- **Out-of-scope** Thay renderer hoặc mở rộng phạm vi ngoài các cue trong epic.
- **Invariants to preserve** Tương thích mặc định của timeline cũ, artwork canon, giọng và khoảng học. Dùng project mẫu để kiểm; giao timeline production cho 044F.

## 2. Evaluation criteria

- **CR-1** Mỗi tiêu chí dưới đây có bằng chứng truy nguyên được theo revision và fixture hoặc baseline.

## 3. Acceptance criteria

- [ ] (CR-1) Đáp án được che hoàn toàn trước cue; không có giọng đọc đáp án hay tín hiệu âm tiết lộ trước.
- [ ] (CR-1) Có clip A/B và hướng dẫn áp dụng; nếu có API mới, kèm test alpha, đầu/cuối và lỗi tham số.

## 4. Approach

### 4.1 Selected solution

Dùng contract 044A, chạy qua đường JSON thông thường và kiểm từ bản render.

### 4.2 Execution plan

1. Dựng một mục Recall. A dùng reveal hiện có, B thử peel ngắn bằng cover/mask với typography còn chỉnh được. Giữ nguyên response hold, cue đáp án và khoảng đọc.
2. Kiểm hình và âm ngay trước cue, trong reveal và sau settle. Nếu compositing hiện có đáp ứng, bàn giao cấu hình. Nếu thiếu capability đã tái hiện và peel cải thiện cue, triển khai FX opt-in theo contract. Nếu B làm rối hoặc giảm khả năng đọc, giữ reveal đã kiểm.

### 4.3 Conditional handling and stop conditions

Ghi rõ phần còn thiếu khi fixture/baseline không tái hiện được. Giữ phương án đang chạy cho cue bị ảnh hưởng và tiếp tục phần độc lập. Nếu thay đổi phải sửa contract, trả về 044A trước khi triển khai phần phụ thuộc.

## 5. Output

Fixture Recall, clip A/B và tài liệu. Code/test chỉ phát sinh nếu cần theo contract.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| --- | --- | --- | --- | --- |
| CR-1 | Kiểm từng frame quanh cue và nghe cả khoảng tự trả lời; `video-build --lint-only --json`; chạy module FX/project nếu đổi code | Đạt các mục §3 và có đầu vào chạy lại được | Chờ thực thi | Chưa chạy |

- **Independent review** Đối chiếu lại trong 044E.
