# EPIC-026A — Khóa hợp đồng QC, trạng thái và bản dựng hiện hành

**Status:** 🔵 Backlog

**Task type:** Design

**Reasoning demand:** High

**Readiness:** Ready — có phạm vi và ca đối chứng để chốt thiết kế.

**Source:** [Nguồn yêu cầu và mục tiêu của epic](../README.md), 2026-11-29.

**Risk:** 🔴 — Một manifest có thể mô tả lượt dựng cũ, còn file trên máy đã đổi. Cần định nghĩa bằng chứng nào cho phép chuyển sang duyệt.

**Size:** M

**Epic:** [EPIC-026](../README.md)

**Gate:** De-risk · Toolkit

**Depends on:** D-067 và D-076 đã được duyệt.

## 1. Context and problem

### 1.1 Context

Mốc tái hiện trên bản sao của mẫu là [SRC-518](../../../../Docs/Evidence/SRC-518.txt).

### 1.2 Core problems

PRB-1. Một manifest có thể mô tả lượt dựng cũ, còn file trên máy đã đổi. Cần định nghĩa bằng chứng nào cho phép chuyển sang duyệt.

### 1.3 Required inputs

| Input path | Section / Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| [Epic](../README.md) | §2 và §4, kết quả và điều kiện qua mốc | Authoritative | 2026-11-29 |
| [Đặc tả Vidkit](../../../../tools/vidkit/docs/SPEC.md) | VK-26, VK-31, VK-55 | Authoritative | `0a83e03d` |
| [Bằng chứng](../../../../Docs/Evidence/SRC-518.txt) | Ca mẫu, lệnh và kết quả dùng làm đối chứng | Reference | Windows, 2026-11-29 |
| [CONTRACTS.md](../../../../tools/vidkit/docs/CONTRACTS.md) | Schema manifest, quy tắc đổi hợp đồng | Reference | `0a83e03d` |
| [json_build_manifest.py](../../../../tools/vidkit/vidkit/project/impl/json_build_manifest.py) | JsonBuildManifest.check | Reference | `0a83e03d` |

### 1.4 Scope

- **In-scope:** Đặc tả ba phần trong SPEC và CONTRACTS: dữ liệu QC, bảng chuyển trạng thái và vòng đời bản dựng.
- **Out-of-scope:** Cài đặt CLI và thay đổi dữ liệu project đang sản xuất.
- **Invariants to preserve:** Ngưỡng thuộc pack của ngách (D-076). Owner duyệt bản cuối (Clarify C7). Dùng bản sao để gây lỗi. Giữ khả năng mở project đang có và phân biệt bản preview với bản bàn giao.

## 2. Evaluation criteria

CR-1. Mỗi ca SRC-518 ánh xạ được sang điều kiện, trạng thái, hành động và bằng chứng để kiểm. Kết quả trả lời PRB-1.

## 3. Acceptance criteria

- [ ] 1. Miền trạng thái chung phải phân biệt thiếu đầu vào, cần dựng, cần kiểm lại, có FLAG, cần người xem, sẵn sàng trình owner và lần dựng dở. Ghi hành động ưu tiên khi nhiều lỗi cùng xuất hiện, ví dụ FLAG mới và bản tốt cũ cùng tồn tại. (EPIC-026 §2, C7.)
- [ ] 2. Quy định đọc manifest schema 1 và đường dẫn cũ trên Windows/Linux, đặt tên lần dựng và cách chuyển con trỏ khi có hai lượt dựng. Xác định trường thay đổi hình/tiếng và trường chỉ thay ngưỡng QC. (EPIC-026 §2, C7.)
- [ ] 3. Khóa hợp đồng theo D-070 và cập nhật yêu cầu đầu vào của B–E trước khi chuyển từng task đủ điều kiện sang Ready. (EPIC-026 §2, C7.)

## 4. Approach

### 4.1 Selected solution

Khóa một hợp đồng dùng chung cho hai chế độ gọi. So cách chọn bản hiện hành bằng con trỏ nguyên tử với hành vi hiện tại ghi đè MP4/manifest riêng rẽ. Đánh giá bằng cửa sổ lỗi giữa hai lần ghi, khả năng giữ đường dẫn cũ và chi phí kiểm lại. Ghi lựa chọn triển khai vào hồ sơ quyết định khi chốt.

### 4.2 Execution plan

1. Trong SPEC §3.5 và §3.5b, khóa điều kiện QC và bảng đầu vào → trạng thái → hành động → bằng chứng. Chỉ rõ điểm khác giữa kiểm lại và dựng lại.
2. Trong CONTRACTS, thiết kế schema manifest, đường dẫn bản hiện hành và trạng thái của lần thử mới nhất. Lập bảng tương thích với schema 1, bản thiếu MP4 và preview. Ghi điểm chuyển con trỏ duy nhất, cách xử lý xung đột khi hai lượt hoàn tất khác thứ tự.
3. Rà soát độc lập theo D-070, ghi quyết định thiết kế và chuyển các chi tiết đã khóa vào B–E. Chỉ B được mở khi A xong; những task khác còn phụ thuộc như bảng epic.

### 4.3 Conditional handling and stop conditions

Khi schema cũ thiếu hash, đặc tả phải chỉ cách thu bằng chứng thực tế để nâng cấp. Nếu thiết kế đòi thay quyền duyệt của owner hoặc bỏ khả năng mở project cũ, ghi xung đột và trả lại phương án.

## 5. Output

Cập nhật `tools/vidkit/docs/SPEC.md`, `tools/vidkit/docs/CONTRACTS.md`, hồ sơ quyết định và các task phụ thuộc.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | So các trạng thái với từng ca trong SRC-518, gồm bản sạch và bản chưa từng dựng. | Đạt tiêu chí 1 ở §3 | Chưa chạy | Not done |
| 2 | Đọc đặc tả bên cạnh ví dụ schema 1, project ngoài Git, bản preview và bản đầu tiên chưa có bản tốt. | Đạt tiêu chí 2 ở §3 | Chưa chạy | Not done |
| 3 | Đọc biên bản rà soát D-070, quyết định và hợp đồng B–E sau khi chốt. | Đạt tiêu chí 3 ở §3 | Chưa chạy | Not done |

- **Independent review:** Pending fresh reviewer context, theo D-070.
