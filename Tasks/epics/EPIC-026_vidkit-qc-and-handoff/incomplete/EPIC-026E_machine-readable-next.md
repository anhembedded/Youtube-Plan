# EPIC-026E — Trạng thái và lệnh tiếp theo đọc được bằng JSON

**Status:** 🔵 Backlog

**Task type:** Execution

**Reasoning demand:** Medium

**Readiness:** Blocked — cần kết quả EPIC-026A, EPIC-026C, EPIC-026D.

**Source:** [Nguồn yêu cầu và mục tiêu của epic](../README.md), 2026-11-29.

**Risk:** 🟡 — Ứng dụng gọi CLI hiện phải tách văn bản để lấy hành động, lý do và vị trí bằng chứng.

**Size:** M

**Epic:** [EPIC-026](../README.md)

**Gate:** De-risk · Toolkit

**Depends on:** [EPIC-026A](EPIC-026A_design-handoff-contract.md), [EPIC-026C](EPIC-026C_handoff-state.md), [EPIC-026D](EPIC-026D_preserve-last-good-build.md)

## 1. Context and problem

### 1.1 Context

Mốc tái hiện trên bản sao của mẫu là [SRC-518](../../../../Docs/Evidence/SRC-518.txt).

### 1.2 Core problems

PRB-1. Ứng dụng gọi CLI hiện phải tách văn bản để lấy hành động, lý do và vị trí bằng chứng.

### 1.3 Required inputs

| Input path | Section / Scope | Role | Baseline |
| :--- | :--- | :--- | :--- |
| [Epic](../README.md) | §2 và §4, kết quả và điều kiện qua mốc | Authoritative | 2026-11-29 |
| [Đặc tả Vidkit](../../../../tools/vidkit/docs/SPEC.md) | VK-26, VK-31, VK-55 | Authoritative | `0a83e03d` |
| [Bằng chứng](../../../../Docs/Evidence/SRC-518.txt) | Ca mẫu, lệnh và kết quả dùng làm đối chứng | Reference | Windows, 2026-11-29 |
| [video_next_cli.py](../../../../tools/vidkit/vidkit/project/impl/video_next_cli.py) | StandardNextCommand.run | Reference | `0a83e03d` |
| [next_step.py](../../../../tools/vidkit/vidkit/project/models/next_step.py) | add_next_arguments | Reference | `0a83e03d` |

### 1.4 Scope

- **In-scope:** Thêm video-next --json dùng kết quả trạng thái chung. Tài liệu hóa phiên bản, mã trạng thái, lý do, danh sách đối số lệnh, đường dẫn bằng chứng và cách biểu diễn nhiều project.
- **Out-of-scope:** Các task còn lại của epic và thay đổi nội dung video đang sản xuất.
- **Invariants to preserve:** Ngưỡng thuộc pack của ngách (D-076). Owner duyệt bản cuối (Clarify C7). Dùng bản sao để gây lỗi. Giữ khả năng mở project đang có và phân biệt bản preview với bản bàn giao.

## 2. Evaluation criteria

CR-1. Phân tích stdout bằng json.loads và so các lý do với kết quả chế độ chữ. Kết quả trả lời PRB-1.

## 3. Acceptance criteria

- [ ] 1. Mọi ca của C và D trả đúng một tài liệu JSON hợp lệ trên stdout. Cùng đầu vào thì JSON và chế độ chữ chỉ cùng một hành động. (EPIC-026 §2, C7.)
- [ ] 2. Chạy nguyên danh sách đối số nhận được từ một project ngoài Git có dấu cách, giữ đúng --repo. Khi cần người xem, chỉ đúng hàng REVIEW và bằng chứng, không có lệnh giả. (EPIC-026 §2, C7.)
- [ ] 3. Lệnh mặc định dạng chữ và ca thư mục có nhiều project vẫn hoạt động. TUTORIAL và USAGE có ví dụ thành công, bị chặn và kiểm lại MP4 sau khi đổi ngưỡng. (EPIC-026 §2, C7.)

## 4. Approach

### 4.1 Selected solution

Thêm video-next --json dùng kết quả trạng thái chung. Tài liệu hóa phiên bản, mã trạng thái, lý do, danh sách đối số lệnh, đường dẫn bằng chứng và cách biểu diễn nhiều project.

### 4.2 Execution plan

1. Thêm cờ JSON ở `add_next_arguments`, serialize cùng giá trị được chế độ chữ sử dụng. Tách thông báo phụ sang stderr.
2. Thêm ca JSON cho thư mục video nhiều project, đường dẫn ngoài Git có khoảng trắng và trường hợp cần owner xem.
3. Cập nhật USAGE và TUTORIAL từ đầu ra lệnh thật. Chạy lại nguyên mảng đối số bằng subprocess.

### 4.3 Conditional handling and stop conditions

Khi hợp đồng A và bằng chứng thực tế mâu thuẫn, ghi ca tái hiện và trả về A trước khi thay hành vi CLI. Với dữ liệu cũ thiếu bằng chứng, dùng lối khôi phục mà A quy định.

## 5. Output

CLI, ví dụ `--json` trong USAGE/TUTORIAL và regression test cho stdout cùng danh sách đối số.

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Phân tích stdout bằng json.loads và so các lý do với kết quả chế độ chữ. | Đạt tiêu chí 1 ở §3 | Chưa chạy | Not done |
| 2 | Gọi lại công cụ bằng mảng đối số ở thư mục có khoảng trắng; mở được bằng chứng REVIEW. | Đạt tiêu chí 2 ở §3 | Chưa chạy | Not done |
| 3 | Chạy hai kiểu đầu ra trên một project và trên thư mục nhiều project, đối chiếu hướng dẫn. | Đạt tiêu chí 3 ở §3 | Chưa chạy | Not done |

- **Independent review:** Pending fresh reviewer context, theo D-070.
