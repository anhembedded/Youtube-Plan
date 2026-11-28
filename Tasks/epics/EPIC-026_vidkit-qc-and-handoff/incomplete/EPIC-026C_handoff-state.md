# EPIC-026C — Ưu tiên 0 · Xác định đúng bước tiếp theo từ file thực tế

**Status:** 🔵 Backlog

**Task type:** Execution

**Reasoning demand:** High

**Readiness:** Blocked — cần kết quả EPIC-026A, EPIC-026B.

**Source:** [Nguồn yêu cầu và mục tiêu của epic](../README.md), 2026-11-29.

**Risk:** 🔴 — Bốn tình trạng khác nhau đều từng nhận chỉ dẫn trình owner duyệt.

**Size:** L

**Epic:** [EPIC-026](../README.md)

**Gate:** De-risk · Toolkit

**Depends on:** [EPIC-026A](EPIC-026A_design-handoff-contract.md), [EPIC-026B](EPIC-026B_shared-qc.md)

## 1. Context and problem

### 1.1 Context

Mốc tái hiện trên bản sao của mẫu là [SRC-518](../../../../Docs/Evidence/SRC-518.txt).

### 1.2 Core problems

PRB-1. Bốn tình trạng khác nhau đều từng nhận chỉ dẫn trình owner duyệt.

### 1.3 Required inputs

| Input path | Section / Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| [Epic](../README.md) | §2 và §4, kết quả và điều kiện qua mốc | Authoritative | 2026-11-29 |
| [Đặc tả Vidkit](../../../../tools/vidkit/docs/SPEC.md) | VK-26, VK-31, VK-55 | Authoritative | `0a83e03d` |
| [Bằng chứng](../../../../Docs/Evidence/SRC-518.txt) | Ca mẫu, lệnh và kết quả dùng làm đối chứng | Reference | Windows, 2026-11-29 |
| [file_next_step_advisor.py](../../../../tools/vidkit/vidkit/project/impl/file_next_step_advisor.py) | FileNextStepAdvisor.advise | Reference | `0a83e03d` |
| [video_project_cli.py](../../../../tools/vidkit/vidkit/project/impl/video_project_cli.py) | StandardCheckCommand.run | Reference | `0a83e03d` |

### 1.4 Scope

- **In-scope:** Dùng cùng một phép đánh giá cho video-check và video-next. Kiểm tính hợp lệ của manifest, MP4 cục bộ và hash, dấu vết nội dung tài sản thực sự tham gia dựng, cấu hình QC và các hàng FLAG/REVIEW.
- **Out-of-scope:** Các task còn lại của epic và thay đổi nội dung video đang sản xuất.
- **Invariants to preserve:** Ngưỡng thuộc pack của ngách (D-076). Owner duyệt bản cuối (Clarify C7). Dùng bản sao để gây lỗi. Giữ khả năng mở project đang có và phân biệt bản preview với bản bàn giao.

## 2. Evaluation criteria

CR-1. Trên bốn bản sao độc lập chạy cả hai lệnh và đối chiếu nguyên nhân/bước kế với A. Kết quả trả lời PRB-1.

## 3. Acceptance criteria

- [ ] 1. Tái hiện 4 ca độc lập: thay bytes ảnh cùng tên, chuyển MP4 khỏi thư mục, làm hỏng manifest, tạo FLAG thật. Cả 4 đều ngăn trình duyệt, chỉ rõ nguyên nhân và hành động khắc phục. (EPIC-026 §2, C7.)
- [ ] 2. Đổi ảnh hoặc nội dung pack ảnh hưởng render thì dựng lại. Đổi riêng ngưỡng thì chỉ kiểm lại. Khi nhiều lỗi cùng có mặt, lệnh trả bước khả thi đầu tiên và giữ đường dẫn --repo có khoảng trắng. (EPIC-026 §2, C7.)
- [ ] 3. Phân biệt REVIEW có bằng chứng để xem, bản đủ điều kiện trình owner và dự án chỉ có manifest cũ trong checkout mới. Hai lệnh giải thích cùng nguyên nhân theo hợp đồng A. (EPIC-026 §2, C7.)

## 4. Approach

### 4.1 Selected solution

Dùng cùng một phép đánh giá cho video-check và video-next. Kiểm tính hợp lệ của manifest, MP4 cục bộ và hash, dấu vết nội dung tài sản thực sự tham gia dựng, cấu hình QC và các hàng FLAG/REVIEW.

### 4.2 Execution plan

1. Hợp nhất cách đọc project, manifest và lỗi trong `FileNextStepAdvisor.advise` và `StandardCheckCommand.run`.
2. Theo dấu nội dung đầu vào thực dùng, MP4 và cấu hình QC theo A. Chọn dựng lại, kiểm lại, khôi phục file, sửa FLAG hoặc xem REVIEW theo nguyên nhân.
3. Cho hành động mang đủ đối số bao gồm root chỉ định. Bổ sung ca regression vào `test_manifest.py` và `test_video_next.py`.

### 4.3 Conditional handling and stop conditions

Khi hợp đồng A và bằng chứng thực tế mâu thuẫn, ghi ca tái hiện và trả về A trước khi thay hành vi CLI. Với dữ liệu cũ thiếu bằng chứng, dùng lối khôi phục mà A quy định.

## 5. Output

Bộ đánh giá trạng thái dùng chung, vết đầu vào theo nội dung và ca kiểm bước tiếp theo trên bản sao.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Trên bốn bản sao độc lập chạy cả hai lệnh và đối chiếu nguyên nhân/bước kế với A. | Đạt tiêu chí 1 ở §3 | Chưa chạy | Not done |
| 2 | Đổi lần lượt ảnh, cấu hình render và ngưỡng QC; thực thi đúng lệnh được in ra ở project ngoài Git. | Đạt tiêu chí 2 ở §3 | Chưa chạy | Not done |
| 3 | Đọc project cũ sạch, project có REVIEW và checkout chưa có MP4. | Đạt tiêu chí 3 ở §3 | Chưa chạy | Not done |

- **Independent review:** Pending fresh reviewer context, theo D-070.
