# D-208 — Kiểm tài liệu song song và chọn test theo mô-đun

**Date:** 2026-12-03
**Status:** Accepted
**Decided by:** Owner, chỉ đạo tách kiểm tài liệu và chỉ chạy test của mô-đun đã sửa.

Chạy các phép kiểm tài liệu độc lập bằng nhiều tiến trình. Ghép kết quả theo thứ tự cố định để so sánh được với lần kiểm một tiến trình. Tách CI tài liệu và CI Vidkit.

Runner Vidkit dùng diff của Git để chọn trực tiếp các mô-đun có thay đổi. Ca cục bộ chạy unit và module của mô-đun tương ứng. Ca thay đổi hạ tầng dùng chung, bộ test tích hợp hay hồi quy chạy đủ bốn tầng. Người thực hiện có thể chọn mô-đun hoặc chạy toàn bộ bằng cờ riêng. Giữ integration và regression theo bộ để tránh cạnh tranh tài nguyên dùng chung. [Cách chạy Vidkit](../../tools/vidkit/docs/README.md)

Sau rà soát, chế độ tự chọn chạy thêm bộ kiểm kiến trúc khi đổi mã trong mô-đun và kiểm truy vết khi chỉ đổi test. Tệp SPEC và hai tài liệu danh mục FX có phép kiểm đối chiếu được chọn theo hợp đồng tương ứng. Chế độ chọn mô-đun bằng tay giữ phạm vi đã chọn.
