# EPIC-044B — Inset giữ đúng bố cục nội dung khi di chuyển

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

Ảnh và mask cần đi cùng nhau trong panel động mà timeline cũ vẫn cho cùng hình.

### 1.3 Required inputs

- **Authoritative** Contract 044A.
- **Reference** [Module comic](../../../../tools/vidkit/docs/modules/comic.md), [InsetPanelLayer](../../../../tools/vidkit/vidkit/comic/impl/inset_panel.py), [polygon panel](../../../../tools/vidkit/vidkit/comic/impl/polygon_panel.py).

### 1.4 Scope

- **In-scope** Inset giữ đúng bố cục nội dung khi di chuyển.
- **Out-of-scope** Thay renderer hoặc mở rộng phạm vi ngoài các cue trong epic.
- **Invariants to preserve** Tương thích mặc định của timeline cũ, artwork canon, giọng và khoảng học. Dùng project mẫu để kiểm; giao timeline production cho 044F.

## 2. Evaluation criteria

- **CR-1** Mỗi tiêu chí dưới đây có bằng chứng truy nguyên được theo revision và fixture hoặc baseline.

## 3. Acceptance criteria

- [ ] (CR-1) Fixture opt-in mở/move/thu mượt, giữ đúng focal point; ảnh và viền không méo.
- [ ] (CR-1) Fixture cũ cho kết quả giống từng pixel; có regression test qua đường JSON.

## 4. Approach

### 4.1 Selected solution

Dùng contract 044A, chạy qua đường JSON thông thường và kiểm từ bản render.

### 4.2 Execution plan

1. Thêm placement opt-in cho inset qua API/JSON được duyệt ở A. Ảnh bám hệ tọa độ panel, giữ tỉ lệ, hỗ trợ crop/focal theo contract và giữ đúng mask, viền, alpha. Geometry theo keyframe hiện có để di chuyển và mở/thu.
2. Dùng ảnh crop thường cho fixture. So đầu/giữa/cuối, kiểm ổn định vùng chủ thể và vị trí mặt trên trang.
3. Kiểm timeline kiểu cũ dùng hệ tọa độ canvas bằng đối chiếu pixel trên fixture. Ghi cách chọn placement và ảnh hưởng khi dùng artwork đăng ký canvas cũ.

### 4.3 Conditional handling and stop conditions

Ghi rõ phần còn thiếu khi fixture/baseline không tái hiện được. Giữ phương án đang chạy cho cue bị ảnh hưởng và tiếp tục phần độc lập. Nếu thay đổi phải sửa contract, trả về 044A trước khi triển khai phần phụ thuộc.

## 5. Output

Code, test, fixture và ví dụ JSON trong Vidkit.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| --- | --- | --- | --- | --- |
| CR-1 | Test module comic và project bằng `python tools/vidkit/run_tests.py --module comic project`; kiểm pixel bằng fixture A | Đạt các mục §3 và có đầu vào chạy lại được | Chờ thực thi | Chưa chạy |

- **Independent review** Đối chiếu lại trong 044E.
