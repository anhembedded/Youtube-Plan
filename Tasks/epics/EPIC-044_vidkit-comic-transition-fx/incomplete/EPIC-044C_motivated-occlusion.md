# EPIC-044C — Cửa hoặc cột che hình để chuyển cảnh đúng trục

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

Wipe có sẵn chạy theo mép màn hình. Cảnh cần vật thể thực che điểm cắt đúng lúc.

### 1.3 Required inputs

- **Authoritative** Contract 044A và [TR-09/TR-23 trong storyboard](../../../../Docs/Niches/AMN-15_English-Learning-System/Videos/pilot01-weekend-plans/long/06_VISUAL_STORYBOARD.md).
- **Reference** [Danh mục FX](../../../../tools/vidkit/docs/fx/KEYS.md).

### 1.4 Scope

- **In-scope** Cửa hoặc cột che hình để chuyển cảnh đúng trục.
- **Out-of-scope** Thay renderer hoặc mở rộng phạm vi ngoài các cue trong epic.
- **Invariants to preserve** Tương thích mặc định của timeline cũ, artwork canon, giọng và khoảng học. Dùng project mẫu để kiểm; giao timeline production cho 044F.

## 2. Evaluation criteria

- **CR-1** Mỗi tiêu chí dưới đây có bằng chứng truy nguyên được theo revision và fixture hoặc baseline.

## 3. Acceptance criteria

- [ ] (CR-1) Có clip hoặc fixture chứng minh occlusion trên foreground, đối chiếu cut với cùng thoại và cue âm.
- [ ] (CR-1) Ghi rõ cấu hình dùng được, giới hạn tái hiện và quyết định tích hợp; nếu có API mới, kèm test qua JSON.

## 4. Approach

### 4.1 Selected solution

Dùng contract 044A, chạy qua đường JSON thông thường và kiểm từ bản render.

### 4.2 Execution plan

1. Dựng A/B cho một cue. A là hard cut theo âm, B dùng foreground và matte theo hướng chuyển động thật, thử group/mask/keyframes hiện có.
2. Nếu clip đạt bằng cấu hình hiện có, bàn giao JSON và hướng dẫn đăng ký matte. Nếu code hiện tại có giới hạn tái hiện được và B có giá trị kể chuyện, hoàn thiện API opt-in theo contract. Kiểm alpha, timing chồng lớp và hành vi khi thiếu matte.
3. Nếu source không phù hợp hoặc B kém hơn cut, giữ cut cho Pilot và ghi nguồn/matte cần bổ sung nếu có. Dùng fixture dành riêng cho bằng chứng kỹ thuật.

### 4.3 Conditional handling and stop conditions

Ghi rõ phần còn thiếu khi fixture/baseline không tái hiện được. Giữ phương án đang chạy cho cue bị ảnh hưởng và tiếp tục phần độc lập. Nếu thay đổi phải sửa contract, trả về 044A trước khi triển khai phần phụ thuộc.

## 5. Output

Clip A/B, cấu hình và tài liệu. Code/test chỉ phát sinh nếu giới hạn đã được xác nhận theo contract.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| --- | --- | --- | --- | --- |
| CR-1 | Xem clip theo frame tại điểm che/mở; `video-build --lint-only --json` với project mẫu; chạy module FX/project nếu đổi code | Đạt các mục §3 và có đầu vào chạy lại được | Chờ thực thi | Chưa chạy |

- **Independent review** Đối chiếu lại trong 044E.
