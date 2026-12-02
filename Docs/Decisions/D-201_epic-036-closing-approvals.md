# D-201 — Duyệt đóng EPIC-036 và các mục còn mở

- **Trạng thái:** Accepted (2026-12-02)
- **Owner nói:** *"ban tu quyet di"* (2026-12-02), sau khi trợ lý nêu 6 mục cần duyệt và gợi ý từng mục.
- **Liên quan:** EPIC-036, D-200, Q-047, Q-048, Q-049, SRC-543.

## Quyết định
| Mục | Quyết định | Lý do |
| :--- | :--- | :--- |
| Đóng EPIC-036 | Đóng, 23/23 task xong, guard xanh | Việc chưa làm ghi trong Notes của EPIC-036W; làm tiếp thì mở epic mới |
| Nhóm gói tùy chọn `motion` (Q-047) | Giữ | Chỉ `video-track` và `--linear` dùng; không cài thì phần còn lại vẫn chạy |
| Thu hẹp EPIC-036L (Q-048) | Giữ | Đã nằm trong guard xanh |
| Q-047 đến Q-049 | Giữ trạng thái đã đóng | SRC-543 và lời owner hôm nay |
| Ngưỡng 25 cảnh báo ở test danh mục khóa | Không nới: trả về 23 | Ngưỡng chất lượng chỉ siết. Hai cảnh báo là khóa `sounds` ở SC-4, SC-5 của VP-025_vi; khóa không phải của vidkit nên chưa bao giờ phát tiếng. Đã bỏ khóa, âm thanh của video không đổi, ý định cũ ghi vào README của VP-025_vi |

## Giới hạn
- Việc phát các tiếng động đó bằng khóa `sfx` đổi mix của video, cần owner nghe lại: chưa làm.
