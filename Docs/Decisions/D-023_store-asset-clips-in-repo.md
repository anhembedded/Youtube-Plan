# D-023 — Lưu các đoạn tài nguyên video nhỏ (kênh tự làm cho người dựng) trong repo

**Scope:** cả dự án; đầu tiên là ba đoạn bản đồ của AMN-8 video thử 01
**Date:** 2026-11-05
**Status:** Accepted
**Decided by:** The owner: *"bạn ko gửi video vào commit dc hẻ"* (chat, 2026-11-05, SRC-181). Dịch: bạn không đưa video vào commit được à. Owner muốn các file video nằm trong repo thay vì chỉ nằm trong tin nhắn.

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner quyết; trích lời, rồi dịch |

## 1. Context
`CLAUDE.md` ghi repo "never videos", nên D-022 để ba đoạn bản đồ MP4 ngoài repo, chỉ gửi qua chat. File nằm ngoài repo thì dễ mất và không có lịch sử thay đổi.

## 2. Options
| Option | Benefit | Cost and risk |
| :--- | :--- | :--- |
| A. Cho phép đoạn tài nguyên nhỏ kênh tự làm, mỗi file dưới 5 MB, trong `clips/` của thư mục video | Có lịch sử, không mất, người dựng lấy cùng chỗ với ảnh | Repo nặng thêm một ít (ba đoạn đầu khoảng 1,1 MB) |
| B. Lưu mọi video kể cả bản dựng cuối | Mọi thứ một chỗ | Bản dựng hàng chục MB mỗi video, repo phình nhanh; bản dựng có quyền của người dựng tới khi trả tiền |
| C. Giữ như cũ (ngoài repo) | Repo nhẹ | Dễ mất file |

## 3. Decision
🟢 Phương án A. Bản dựng cuối và file dự án của người dựng vẫn không lưu trong repo.

## 4. Consequences
- `CLAUDE.md` và bối cảnh dự án ghi ngoại lệ này; D-022 §3 (MP4 không lưu trong repo) không còn áp dụng cho ba đoạn bản đồ.
- Ba đoạn bản đồ nằm ở `Docs/Niches/AMN-8_Museum-Object-Stories/Videos/dong-duong-planetary-deity-2026/clips/`; Editor-Brief §2 và S-2 trỏ tới đó.
- Ảnh hưởng (mã): C1 (sổ quyền giữ nguyên), D-022.
