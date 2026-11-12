# D-080 — Mỗi video có thư mục `produce/` chứa các dự án dựng, mỗi dự án một thư mục riêng và một mã `VP-nnn`

**Scope:** EPIC-009 (EPIC-009R trở đi) và mọi video; thay phần vị trí của [D-079](D-079_vidkit-video-project-in-video-folder.md)
**Date:** 2026-11-12
**Status:** Accepted
**Decided by:** Owner, chat 2026-11-12: *"vậy tạo 1 DIR cho produce, từ nay video sẽ có dir produce, mỗi video sẽ có dir project video riêng. và các project được đánh số ID"*

| Label | Meaning |
| :--- | :--- |
| 🔴 Owner decision | thư mục `produce/`, thư mục riêng cho mỗi dự án, mã số dự án |
| 🟢 Chọn bởi trợ lý, báo lại owner | khuôn mã `VP-nnn`, tên thư mục `VP-nnn_<tên>`, nơi đặt mục lục, kiểm bằng test |

## 1. Context
D-079 đặt dự án dựng vào `<video>/vidkit/` và bản dịch vào `<video>/vi/vidkit/`: mỗi video chỉ có một chỗ, bản dịch tách xa, không có mã để nhắc đến một dự án.

## 2. Decision
🔴 🟢
1. **Mỗi video có thư mục `produce/`** (thư mục dựng) ngay trong thư mục của nó: `Docs/Niches/<ngách>/Videos/<video>/produce/`.
2. **Mỗi dự án dựng là một thư mục con riêng** `produce/VP-nnn_<tên>/` (ví dụ `VP-001_en`, `VP-002_vi`) chứa `project.json`, `README.md` (tiến độ chuyển cảnh) và `build/` (đầu ra, không đưa vào repo). Một video có nhiều dự án khi có nhiều bản (ngôn ngữ, bản thử); các bản dịch cũng ở `produce/` của video gốc, không ở `vi/`.
3. **Mã `VP-nnn`** (ít nhất ba chữ số) là mã vĩnh viễn của dự án, một dãy chung cho cả repo, không dùng lại và không đánh số lại; dự án bỏ đi giữ thư mục và hàng ở mục lục với trạng thái "bỏ". Mã nằm trong `project.json` (khóa `id`) và bắt đầu tên thư mục.
4. **Mục lục dự án** của một ngách là `Docs/Niches/<ngách>/Videos/README.md` (mã, video, bản, thư mục, trạng thái); số tiếp theo lấy từ số lớn nhất ở mọi mục lục.
5. **Kiểm bằng máy:** lệnh `video-check` nhận thư mục dự án hay thư mục video (kiểm mọi dự án trong `produce/`); bộ kiểm của vidkit báo mã sai khuôn, không bắt đầu tên thư mục, trùng trong repo hoặc chưa có trong mục lục của ngách.
6. D-079 giữ nguyên các điểm còn lại (đường dẫn tương đối hay `repo:`, dự án khai báo dữ liệu chứ không chứa mã, README theo dõi tiến độ); vị trí `vidkit/` và nơi ra `build/vidkit/` bị thay bởi quyết định này.

## 3. Consequences
- Video 07 có `produce/VP-001_en/` và `produce/VP-002_vi/`; các video sau tạo `produce/` khi chuyển sang vidkit (EPIC-009W).
- Có thể nhắc "dự án VP-001" ở mọi tài liệu và task.
- Rủi ro: mục lục lệch khỏi thư mục; giảm bằng test tích hợp.
- Ảnh hưởng: R-14, R-19, C1, D-067, D-076, D-077, D-079.
