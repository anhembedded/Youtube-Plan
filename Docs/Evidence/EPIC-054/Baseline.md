# EPIC-054A — Baseline và nguồn kiểm thử

| Nguồn | Git / SHA-256 | Vai trò |
| :--- | :--- | :--- |
| Timeline VP-906 | `0b39aae2` · `ec780e1be7c6179255884d4f2faa8a5523f90e287f65b9aec5c1b05768a09c6c` | Mẫu ảnh, camera và đoạn kết cũ |
| Production map 348T | `0b39aae2` · `fae26242379f24f69af9acd08c4288940f1a761218d47e0d5673f1f64bfb3ac0` | Phiên bản nội dung mới |
| Script | `0b39aae2` · `7582e3882aa2479308789be72a60eefb6e1fbfb66881b9a978f3384721f2d4dc` | Đối chiếu nội dung khi dựng lại phim |
| SRC-692 | [Spec](../SRC-692.txt) | Yêu cầu và số liệu pilot được báo |

VP-906 ghi 2.926,875 giây, 236 clip thoại và đoạn kết 60 giây. Spec mô tả 348T dài 70:20. Hai timeline cần khóa riêng trước khi đối chiếu thật. Số 36 đảo zoom và 47 nhảy biên vẫn là số báo trong spec.

Driver native có commit `1fa3c008`. Kiểm Git refs, worktree hiện có và tìm `TEST150` trong Documents và các worktree Codex chưa xác định được patch gốc hay file chẩn đoán. Từng hunk còn thiếu nguồn cần thiết để kết luận giữ hay thay. Phạm vi thử công cụ đã được owner đổi sang cảnh tượng trưng và sử dụng bộ layer có nguồn tái lập. [Bộ tạo layer](../../../tools/vidkit/examples/epic054/make_layers.py)
