# EPIC-026B — Ưu tiên 0 · Hai lệnh QC kiểm cùng ngách và phụ đề

**Status:** 🔵 Backlog

**Task type:** Execution

**Reasoning demand:** Medium

**Readiness:** Blocked — cần kết quả EPIC-026A.

**Source:** [Nguồn yêu cầu và mục tiêu của epic](../README.md), 2026-11-29.

**Risk:** 🔴 — Trên cùng một MP4, bước QC trong luồng dựng và lệnh kiểm riêng có thể dùng hai bộ ngưỡng.

**Size:** M

**Epic:** [EPIC-026](../README.md)

**Gate:** De-risk · Toolkit

**Depends on:** [EPIC-026A](EPIC-026A_design-handoff-contract.md)

## 1. Context and problem

### 1.1 Context

Mốc tái hiện trên bản sao của mẫu là [SRC-518](../../../../Docs/Evidence/SRC-518.txt).

### 1.2 Core problems

PRB-1. Trên cùng một MP4, bước QC trong luồng dựng và lệnh kiểm riêng có thể dùng hai bộ ngưỡng.

### 1.3 Required inputs

| Input path | Section / Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| [Epic](../README.md) | §2 và §4, kết quả và điều kiện qua mốc | Authoritative | 2026-11-29 |
| [Đặc tả Vidkit](../../../../tools/vidkit/docs/SPEC.md) | VK-26, VK-31, VK-55 | Authoritative | `0a83e03d` |
| [Bằng chứng](../../../../Docs/Evidence/SRC-518.txt) | Ca mẫu, lệnh và kết quả dùng làm đối chứng | Reference | Windows, 2026-11-29 |
| [video_make_cli.py](../../../../tools/vidkit/vidkit/project/impl/video_make_cli.py) | StandardMakeCommand._run_steps4_5 | Reference | `0a83e03d` |
| [options.py](../../../../tools/vidkit/vidkit/project/models/options.py) | MakeOptions.to_review_options | Reference | `0a83e03d` |

### 1.4 Scope

- **In-scope:** Chung một cấu hình review lấy từ project, pack, SRT và các tùy chọn hợp lệ. Lưu ngưỡng hiệu lực, danh sách hàng đã chạy, kết quả đo và phán quyết vào manifest.
- **Out-of-scope:** Các task còn lại của epic và thay đổi nội dung video đang sản xuất.
- **Invariants to preserve:** Ngưỡng thuộc pack của ngách (D-076). Owner duyệt bản cuối (Clarify C7). Dùng bản sao để gây lỗi. Giữ khả năng mở project đang có và phân biệt bản preview với bản bàn giao.

## 2. Evaluation criteria

CR-1. Chạy make và review riêng với cùng pack/SRT, so các hàng AU và TX. Kết quả trả lời PRB-1.

## 3. Acceptance criteria

- [ ] 1. Trên cùng bản âm −13,9 LUFS, pack có mục tiêu −25 LUFS và dung sai 1 LU, cả hai lệnh báo AU-1 FLAG và thoát lỗi. Hai bảng có cùng giá trị, ngưỡng và kết quả ở cả bốn dòng TX. (EPIC-026 §2, C7.)
- [ ] 2. Với pack mẫu ban đầu và SRT hợp lệ, hai lệnh cùng đạt. Khi chỉ thay ngưỡng, chạy QC trên MP4 hiện có, cập nhật bằng chứng cho đúng hash và giữ nguyên bytes của MP4. (EPIC-026 §2, C7.)
- [ ] 3. Giữ kiểu gọi review độc lập trên MP4, báo rõ phạm vi kiểm khi người gọi không cấp SRT. SRT bắt buộc của project bị thiếu phải xuất hiện trong kết quả bàn giao. (EPIC-026 §2, C7.)

## 4. Approach

### 4.1 Selected solution

Chung một cấu hình review lấy từ project, pack, SRT và các tùy chọn hợp lệ. Lưu ngưỡng hiệu lực, danh sách hàng đã chạy, kết quả đo và phán quyết vào manifest.

### 4.2 Execution plan

1. Nối pack và SRT đã resolve của project vào `MakeOptions.to_review_options` và đường review dùng chung; giữ các tùy chọn CLI độc lập.
2. Mở rộng manifest theo hợp đồng A để lưu bộ kiểm, ngưỡng, số đo, kết luận và hash đầu ra; cho phép cập nhật QC trên đúng MP4 hiện có.
3. Thêm đối chứng hai ngưỡng vào `test_video_make_pipeline.py` và đường CLI thực vào `test_sample_project.py`.

### 4.3 Conditional handling and stop conditions

Khi hợp đồng A và bằng chứng thực tế mâu thuẫn, ghi ca tái hiện và trả về A trước khi thay hành vi CLI. Với dữ liệu cũ thiếu bằng chứng, dùng lối khôi phục mà A quy định.

## 5. Output

Đường dựng và review cùng đọc cấu hình đã xác định, manifest ghi đủ kết quả; test module và integration cho hai lệnh.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Chạy make và review riêng với cùng pack/SRT, so các hàng AU và TX. | Đạt tiêu chí 1 ở §3 | Chưa chạy | Not done |
| 2 | Đổi riêng ngưỡng, so SHA-256 của MP4 trước và sau khi kiểm lại. | Đạt tiêu chí 2 ở §3 | Chưa chạy | Not done |
| 3 | Thử review MP4 riêng và project thiếu SRT rồi đối chiếu điều kiện đủ QC. | Đạt tiêu chí 3 ở §3 | Chưa chạy | Not done |

- **Independent review:** Pending fresh reviewer context, theo D-070.
