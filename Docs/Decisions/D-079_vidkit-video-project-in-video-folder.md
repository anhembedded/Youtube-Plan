# D-079 — `vidkit`: dự án dựng của mỗi video nằm trong thư mục của video đó

**Scope:** EPIC-009 (EPIC-009R trở đi), mỗi thư mục video trong `Docs/Niches/<ngách>/Videos/`
**Date:** 2026-11-12
**Status:** Accepted; vị trí thay bởi [D-080](D-080_vidkit-produce-folder-and-project-ids.md) (thư mục `produce/VP-nnn_<tên>/`)
**Decided by:** Owner, chat 2026-11-12: *"giờ tạo video project trong dir của video đó luôn đi cho dễ kiểm soát"*

| Label | Meaning |
| :--- | :--- |
| 🔴 Owner decision | nơi đặt dự án dựng của một video |

## 1. Context
Video 07 được dựng bằng `render_lib.py` và `segments.py` đặt trong `.agents/skills/produce-video/examples/amn8-07/`, tách khỏi kịch bản, ảnh, giọng và kết quả của video. Khi chuyển sang vidkit (EPIC-009R), nếu dự án dựng lại nằm ở nơi khác thì khó biết một video dùng gì và dựng đến đâu.

## 2. Decision
🔴
1. **Mỗi video có một dự án vidkit trong thư mục của nó:** `<thư mục video>/vidkit/project.json` (bản gốc) và `<thư mục video>/vi/vidkit/project.json` (bản dịch). Tệp khai báo: tên, ngách, ngôn ngữ, khổ khung và fps, đầu vào (kịch bản, giọng, phụ đề, ảnh, tiếng động, tệp chứa sổ tài sản nếu khác kịch bản, cảnh cũ đang chuyển) và nơi ra.
2. **Đường dẫn** trong tệp là tương đối so với tệp, viết bằng `/`; đường dẫn bắt đầu bằng `repo:` tính từ gốc repo, cho tài nguyên dùng chung (tiếng động).
3. **Kiểm máy:** lệnh `python -m vidkit video-check <thư mục video>` đọc dự án, kiểm mọi đầu vào có tồn tại và đối chiếu sổ tài sản (VK-20); thoát mã 1 khi có lỗi.
4. **Đầu ra** vào `<thư mục video>/build/vidkit/` (thư mục `build` không đưa vào repo, D-028).
5. **README của dự án** (`vidkit/README.md`) là nơi theo dõi tiến độ chuyển từng cảnh sang vidkit, và chỉ ghi "đã chuyển" khi có số đo khớp (VK-30).
6. Dự án khai báo **dữ liệu**, không chứa mã; cảnh sẽ được khai báo bằng dữ liệu hoặc cài ở gói ngách (D-077), không đặt mã Python trong thư mục tài liệu.

## 3. Consequences
- Một thư mục video giữ cả tư liệu và cách dựng; các video sau (06) làm tương tự khi chuyển (EPIC-009W).
- Rủi ro: tệp dự án lệch khỏi kịch bản; giảm bằng lệnh `video-check` chạy trong bộ test (test tích hợp kiểm hai dự án của video 07).
- Ảnh hưởng: R-14, R-19, C1, D-067, D-076, D-077.
