# EPIC-009M — Dựng khung test bốn tầng, đối tượng giả và các test kiến trúc

**Status:** ✅ Done (2026-11-12)
**Source:** Owner, chat 2026-11-11: *"bạn tạo epic đã, chia từng task rồi mới làm, phải design từng module nha, các hợp đồng với từng module nữa"*
**Risk:** 🟡 — đổi mã làm hình hay âm thanh lệch bản đang dùng; chặn bằng ảnh vàng và test hồi quy
**Size:** M — mã, test bốn tầng và đo; chi tiết sau khi duyệt thiết kế
**Epic:** [EPIC-009](../README.md)
**Gate:** Implement
**Depends on:** EPIC-009Z

---

## 1. Context and problem

### 1.1 Context
Chi tiết viết khi tới lượt, sau thiết kế của mô-đun đó. Gồm: thư mục `unit`, `module`, `integration`, `regression`, `fakes`; test quét `import` (VK-43, VK-44); test mọi `VK-nn` có test (VK-46); test công khai có docstring (VK-40); guard chạy bốn tầng (VK-41); chốt giới hạn kích thước hàm và tệp, phiên bản Python tối thiểu. Nguồn: [SPEC](../../../../tools/vidkit/docs/SPEC.md), [SAD](../../../../tools/vidkit/docs/SAD.md), [quy tắc mã](../../../../.agents/rules/vidkit-code-rules.md), D-067, D-068, D-069.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Mã hiện nay chưa đạt chuẩn mô-đun, tiêm phụ thuộc và test bốn tầng của D-069 | Trạng thái chung, hàm đóng và thiếu test | R-14, C1, D-069 |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Yêu cầu phục vụ được phủ | Mỗi VK-40, VK-41, VK-43, VK-44, VK-45, VK-46, VK-47, VK-48 có hợp đồng và ca kiểm có tên | PRB-1 |
| CR-2 | Test bốn tầng | Có kế hoạch hoặc có test chạy ở cả bốn tầng, hoặc ghi lý do không áp dụng | PRB-1 |

## 3. Acceptance criteria
- [x] 1. Chi tiết viết khi tới lượt, sau thiết kế của mô-đun đó. Gồm: thư mục `unit`, `module`, `integration`, `regression`, `fakes`; test quét `import` (VK-43, VK-44); test mọi `VK-nn` có test (VK-46); test công khai có docstring (VK-40); guard chạy bốn tầng (VK-41); chốt giới hạn kích thước hàm và tệp, phiên bản Python tối thiểu. (Chi tiết viết khi tới lượt, sau thiết kế của mô-đun đó.) Phục vụ R-14, R-19 và C1 qua D-067.


## 4. Approach
Hoàn thiện khung test sau skeleton: skeleton chỉ có vài ca ở mỗi tầng; task này thêm test traceability, hợp đồng và danh sách hồi quy.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/tests/, tools/vidkit/pyproject.toml hoặc tệp tương đương` | mã và test |
| `Tasks/epics/EPIC-009_vidkit-video-toolkit/` | bảng, Gantt, nhật ký cập nhật |

## 6. Verification (kết quả)
`python3 tools/vidkit/run_tests.py` trên Linux: 45 đơn vị (0,1 s), 82 mô-đun (3,4 s), 5 tích hợp (9 s), 5 hồi quy (0,5 s), đều xanh; `check_docs.py` xanh. Đã cài: sổ truy vết VK-46 (`PENDING`, chỉ co lại, mỗi mục nêu epic sẽ làm) và danh sách lỗi đã biết VK-48 (`KNOWN_DEFECTS`); bộ test hợp đồng tự tìm mọi cài đặt của một cổng (`tests/contracts.py`, VK-47) áp dụng cho easing, nội suy, lớp (`Layer`) và bộ trộn khung; kiểm cấu trúc bốn tầng, thứ tự chạy, tầng media không bỏ qua âm thanh, chỉ dùng thư viện chuẩn và Pillow (VK-41, VK-45); kiểm không phụ thuộc hệ điều hành (VK-34); phiên bản Python tối thiểu viết một chỗ. Kiểm đột biến: bỏ một mục khỏi `PENDING` làm test đỏ; thêm `open()` thiếu mã hóa vào mã làm test đỏ. Chưa chạy trên Windows (owner chạy lại ở EPIC-009L).

## Notes (written when done)
- 15 yêu cầu B hoặc N chưa có test vì mô-đun của chúng chưa được cài (VK-02, 10, 13, 15, 17, 20, 22, 23, 24, 26, 27, 28, 32, 36, 38); mỗi cái nằm trong `PENDING` kèm epic.
- Hợp đồng của `Transition` và `Encoder` sẽ dùng cùng `tests/contracts.py` khi có từ hai cài đặt trở lên (EPIC-009O, P).
- Chưa có rà soát độc lập riêng cho task này (D-070: ba task một lượt rà soát; sẽ gộp với EPIC-009O).
