# TASK-025 — Kiểm tài liệu song song và chạy test Vidkit theo phạm vi

**Status:** ✅ Done (2026-12-03)
**Task type:** Design
**Reasoning demand:** Medium — tách phép kiểm và giữ phạm vi Git chính xác
**Readiness:** Ready — Owner đã chốt đầu ra
**Priority:** P1
**Board:** Kiểm tài liệu đa tiến trình và chạy test Vidkit theo mô-đun.

## 1. Context and problem

Bộ kiểm tài liệu trước đây gọi cả bộ test Vidkit khi phát hiện bất kỳ thay đổi nào trong thư mục công cụ hoặc khi chạy trên CI.

### 1.3 Required inputs

| Đầu vào | Phạm vi | Vai trò | Phiên bản |
| :--- | :--- | :--- | :--- |
| Chỉ đạo Owner | Kiểm đa tiến trình, chạy toàn bộ hoặc theo mô-đun | Authoritative | 2026-12-03 |
| Quy trình CI và [runner](../../tools/vidkit/run_tests.py) | Phạm vi và kết quả chạy | Reference | `7c21bff4` |

### 1.4 Scope

- **In-scope:** Kiểm tài liệu, runner Vidkit, CI và hướng dẫn chạy.
- **Out-of-scope:** Sửa chức năng dựng hay dữ liệu video.
- **Invariants to preserve:** Mã thoát khi phát hiện lỗi, thứ tự kết quả tài liệu, và khả năng chạy đủ bốn tầng.

## 3. Acceptance criteria

- [x] 1. Kiểm tài liệu có thể dùng nhiều tiến trình và cho cùng kết quả như chạy tuần tự. (D-208)
- [x] 2. Vidkit hỗ trợ chọn mô-đun, tự chọn theo diff hoặc chạy toàn bộ. (D-208, VK-41)
- [x] 3. CI chạy riêng hai bộ kiểm và có phép kiểm chọn phạm vi. (D-208)

## 6. Verification

| AC | Check method | Expected result | Evidence | Actual result |
| :--- | :--- | :--- | :--- | :--- |
| 1 | So kết quả `--jobs 1` và `--jobs 4` | Cùng kết quả | Hai đầu ra giống hệt. 10 test kiểm tài liệu đạt. | Pass |
| 2 | Chạy `--module core qa --jobs 2` và kiểm kiến trúc | Chỉ chọn hai mô-đun | 213 test đã chạy. Phép kiểm kiến trúc xác nhận cơ chế media skip vẫn báo rõ trạng thái. | Pass |
| 3 | Kiểm chọn phạm vi với kho Git thử | Chọn đúng các mô-đun kể cả đổi tên qua thư mục | Test còn kiểm tệp mới, thay đổi dùng chung và trường hợp chỉ đổi tài liệu. | Pass |

- **Independent review:** Đối chiếu mã và hợp đồng chọn phạm vi trong phiên riêng. Kết quả ghi ở phần Notes.

## Notes

[D-208](../../Docs/Decisions/D-208_parallel-doc-check-and-module-tests.md).

Rà độc lập trong phiên riêng đã đối chiếu số ca của cả bốn tầng, phạm vi Git khi nhánh gốc tiến riêng và cách chuyển cờ `--full` sang runner. Đã sửa lại phép so với merge-base và kiểm cơ chế báo khi bỏ qua media. Vòng rà lại đạt 5 test bộ chọn và 7 test scaffold.

Kiểm tài liệu với 1 và 4 worker cho đầu ra giống hệt trên 1.406 tệp. Kiểm trực tiếp các bộ test `project` có lỗi lặp lại sáu lỗi như khi gọi qua runner, gồm yêu cầu OpenCV cho final và hành vi khi thư mục tạm nằm dưới Git root. Lần chạy full đi qua đủ bốn tầng. Unit đạt, integration đạt 136 test và regression đạt 60. Tầng module có sáu lỗi project tái hiện khi chạy trực tiếp. Một lỗi scaffold do đổi cách đọc cờ đã được sửa và kiểm lại bằng 7 test scaffold.

Rà sau khi đẩy xác nhận hai điểm thiếu: CI chưa chạy kiểm kiến trúc khi chỉ đổi một mô-đun và các tài liệu hợp đồng Markdown chưa kích hoạt test. Đã thêm kiểm kiến trúc vào chế độ tự chọn khi đổi mã. SPEC kích hoạt kiểm truy vết, KEYS và danh mục FX kích hoạt các test đối chiếu tương ứng. Giữ kiểm truy vết khi chỉ sửa test. Xác minh 8 test bộ chọn, 103 test QA, 26 test kiến trúc và 8 test đối chiếu tài liệu đều đạt. Sửa hai đường dẫn EPIC-038A tới hồ sơ EPIC-038D đã chuyển thư mục trên main.
