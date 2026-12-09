# EPIC-044E — API, ví dụ JSON và clip mẫu đã kiểm trên main

**Status:** 🔵 Backlog\
**Task type:** Review\
**Reasoning demand:** Medium\
**Readiness:** Blocked — Hoàn thành task phụ thuộc và cập nhật DoR trước khi chạy.\
**Risk:** 🟡\
**Size:** M\
**Source:** [EPIC-044](../README.md)\
**Epic:** [EPIC-044](../README.md)\
**Gate:** Validate\
**Depends on:** B, C, D

## 1. Context and problem

### 1.1 Context

Dùng mục tiêu và ràng buộc trong [Epic](../README.md). Xử lý đúng một phần bàn giao để kết quả có thể tái hiện độc lập.

### 1.2 Core problem

Chat dựng Pilot cần revision, schema và ví dụ đã chạy được từ đầu vào JSON.

### 1.3 Required inputs

- **Authoritative** Contract 044A, commits và output từ 044B–D.
- **Reference** [Vidkit USAGE](../../../../tools/vidkit/docs/USAGE.md).

### 1.4 Scope

- **In-scope** API, ví dụ JSON và clip mẫu đã kiểm trên main.
- **Out-of-scope** Thay renderer hoặc mở rộng phạm vi ngoài các cue trong epic.
- **Invariants to preserve** Tương thích mặc định của timeline cũ, artwork canon, giọng và khoảng học. Dùng project mẫu để kiểm; giao timeline production cho 044F.

## 2. Evaluation criteria

- **CR-1** Mỗi tiêu chí dưới đây có bằng chứng truy nguyên được theo revision và fixture hoặc baseline.

## 3. Acceptance criteria

- [ ] (CR-1) Checkout main có revision đã kiểm và các ví dụ JSON chạy được.
- [ ] (CR-1) Handoff ghi API thực tế, kết quả cũ/mới và clip A/B có âm phù hợp từng cue.

## 4. Approach

### 4.1 Selected solution

Dùng contract 044A, chạy qua đường JSON thông thường và kiểm từ bản render.

### 4.2 Execution plan

1. Từ checkout sạch của revision bàn giao, lint và render fixture 1080p qua CLI. Kiểm tương thích fixture cũ, chạy test theo module đã sửa, xem các clip và kiểm replay trên khung cỡ điện thoại.
2. Chốt bảng mapping từ cue đến chức năng đã kiểm, ví dụ JSON tại đường dẫn cụ thể, giới hạn/fallback, kết quả test và link clip có tiếng. Ghi revision hai bên có thể dùng. Hoàn thành bàn giao khi revision đã tích hợp vào main.
3. Nếu một ca lỗi, trả về contract liên quan. C/D có thể hoàn thành bằng fixture về khả năng hiện có và fallback với bằng chứng.

### 4.3 Conditional handling and stop conditions

Ghi rõ phần còn thiếu khi fixture/baseline không tái hiện được. Giữ phương án đang chạy cho cue bị ảnh hưởng và tiếp tục phần độc lập. Nếu thay đổi phải sửa contract, trả về 044A trước khi triển khai phần phụ thuộc.

## 5. Output

Revision main, báo cáo test và link MP4 1080p có thể mở.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| --- | --- | --- | --- | --- |
| CR-1 | `python tools/vidkit/run_tests.py --module comic fx project`, lint và render fixture; xem 3 trạng thái và toàn đoạn liên tục | Đạt các mục §3 và có đầu vào chạy lại được | Chờ thực thi | Chưa chạy |

- **Independent review** Reviewer chạy lại fixture từ revision bàn giao.
