# D-028 — Lưu video trong repo (mỗi file dưới 50 MiB); trợ lý dựng bản cuối, phụ đề theo file SRT owner tạo từ giọng

**Scope:** cả dự án (lưu video); AMN-8 video thử 01 và các video sau (cách dựng)
**Date:** 2026-11-06
**Status:** Accepted; phần lưu video/media `< 50 MiB` trong repo bị [D-056](D-056_amn8-local-build-no-video-in-git.md) thay cho video AMN-8 từ video 06 và bị [D-253](D-253_stop-committing-heavy-media-in-git.md) thay thế trên toàn dự án từ ngày 2027-01-02 (chặn media nặng mới ngoài Git, giữ `media-manifest.json` SHA256 và một số ngoại lệ nhị phân siêu nhỏ). Thay D-023 (chỉ cho đoạn tài nguyên dưới 5 MB). Thay một phần D-021: người dựng thuê ngoài thành phương án dự phòng
**Decided by:** The owner: *"vẫn lưu video, sửa quy tắt đi, bạn ko cầnn gen script đâu, sau khi có voice, tui tự bảo phần mềm gen script. sau đó nhờ sonet đánh giá […] luôn nhé, nhớ cập kiến thức trên internet nữa"* (chat, 2026-11-06, SRC-187), trả lời câu hỏi "có nên dùng luôn video trợ lý làm" và đề xuất A, B, C. Dịch: vẫn lưu video, sửa quy tắc đi; bạn không cần tự làm phần chữ theo giọng, có giọng rồi tôi tự cho phần mềm tạo file phụ đề; sau đó nhờ Sonnet đánh giá [quy trình], nhớ cập nhật kiến thức trên internet. Rồi owner hỏi thêm: *"hay tui post voice, để bạn làm phụ đề luôn?"* (SRC-188); trợ lý nhận làm phụ đề từ file giọng.

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner quyết; trích lời, rồi dịch |
| 🔵 Reading | trợ lý hiểu câu trả lời là chọn phương án A (trợ lý dựng bản cuối); owner sửa nếu hiểu sai |

## 1. Options
| Option | Benefit | Cost and risk |
| :--- | :--- | :--- |
| A. Trợ lý dựng bản cuối từ mẫu, có giọng | 0 đồng, nhanh, cùng một kiểu cho cả loạt | Không có mắt người dựng chuyên nghiệp |
| B. Người dựng thuê ngoài như D-021 | Mắt người dựng | 100.000 đồng, phải chờ, R-19 |
| C. Người dựng chỉnh trên bản của trợ lý | Có mắt người dựng, rẻ hơn | Phải thỏa thuận giá |

## 2. Decision
- 🟢 Repo được lưu media của từng video (ảnh, đoạn tài nguyên, mẫu dựng, giọng, phụ đề, bản cuối) trong thư mục video, mỗi file dưới 50 MiB: GitHub cảnh báo file trên 50 MiB và chặn file trên 100 MiB; nên giữ cả repo dưới 1 GB (SRC-186). Bộ kiểm tài liệu báo lỗi file từ 50 MiB.
- 🔵 Phương án A: trợ lý dựng bản cuối bằng công cụ dựng mẫu đã lưu (D-026); người dựng (D-021) là dự phòng nếu owner không duyệt bản của trợ lý.
- 🟢 Owner tạo file giọng và gửi trợ lý. File phụ đề SRT: trợ lý làm từ file giọng (chữ lấy nguyên văn lời đọc của kịch bản; thời điểm lấy từ các khoảng lặng của file giọng, bằng ffmpeg đã có, không thêm công cụ hay dịch vụ), hoặc owner tạo bằng phần mềm chuyển giọng thành chữ. Độ dài từng cảnh, lúc đổi chữ và phụ đề theo SRT, không ước tính theo số ký tự.

## 3. Consequences
- `CLAUDE.md`, bối cảnh dự án: quy tắc lưu video mới. Thư mục video có thêm `final/` cho bản cuối.
- Quy trình (Video-Workflow) bước 7 đến 9 đổi: owner tạo giọng và SRT; trợ lý dựng bản cuối; owner xem trên điện thoại và duyệt theo danh sách nghiệm thu của gói giao việc §8.
- Ước tính của trợ lý (không phải số đo): một loạt thử 20 video, mỗi video khoảng 15 MB bản cuối và 20 MB mẫu, tốn khoảng 700 MB, gần mức GitHub khuyên giữ (dưới 1 GB, SRC-186). Theo dõi cỡ repo; khi gần 1 GB, owner quyết bỏ mẫu của video đã đăng hoặc chuyển sang nơi lưu khác.
- KPI-7: giờ owner gồm tạo giọng, xem và duyệt bản cuối (và tạo SRT nếu owner tự làm); khâu thuê ngoài không còn trong video 01 (R-19 không áp dụng khi dùng A).
- Ảnh hưởng (mã): C2, C3, AC3, KPI-7, R-18, R-19, D-021, D-023.
