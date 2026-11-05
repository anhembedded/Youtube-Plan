# D-022 — Bản đồ của video thử 01 vẽ từ dữ liệu miền công cộng Natural Earth; trợ lý làm sẵn hình và đoạn chuyển động bản đồ

**Scope:** AMN-8, video thử 01 (S-2, SC-5, SC-6, SC-7); cách làm bản đồ cho các video sau của ngách
**Date:** 2026-11-05
**Status:** Accepted
**Decided by:** The owner: *"duyệt A. bạn có gen cái video cho phần đó dc ko"* (chat, 2026-11-05, SRC-178), trả lời đề xuất ba phương án A, B, C. Dịch: duyệt phương án A; trợ lý có tạo được đoạn video cho phần đó không.

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner quyết; trích lời, rồi dịch |

## 1. Context
Kịch bản S-2 bản 0.5 để người dựng tự vẽ bản đồ, và sổ quyền ghi "không dùng dữ liệu bản đồ của bên thứ ba" (sau kiểm độc lập lần 4, vì bản đồ có thể chạm việc thể hiện lãnh thổ). Để người dựng tự vẽ thì họ dễ tải một bản đồ trên mạng (R-19) và mỗi video một kiểu.

## 2. Options
| Option | Benefit | Cost and risk |
| :--- | :--- | :--- |
| A. Bờ biển từ Natural Earth (miền công cộng, SRC-179), trợ lý làm sẵn | Đúng hình thật; mọi người dựng nhận cùng một hình | Dữ liệu bên thứ ba: cần owner duyệt (C7) |
| B. Trợ lý vẽ tay một đường bờ biển đơn giản | Kênh tự vẽ hoàn toàn | Kém chính xác |
| C. Người dựng tự vẽ (như cũ) | Không thêm việc | R-19 còn nguyên |

## 3. Decision
🟢 Phương án A, với các giới hạn:
- Chỉ một đoạn bờ biển miền Trung (kinh độ khoảng 106,9 đến 109,6 độ Đông): không đường biên quốc gia, không tới Hoàng Sa, Trường Sa, không ghi tên biển.
- Vị trí Phật viện Đồng Dương: một tọa độ từ OpenStreetMap (SRC-180); một tọa độ là dữ kiện, không phải trích phần đáng kể của cơ sở dữ liệu.
- Đường Paris → Cleveland không dùng dữ liệu bản đồ (chỉ hai chấm và một đường).
- Trợ lý làm sẵn ảnh tĩnh (trong `images/` của video) và ba đoạn chuyển động MP4 cho SC-5 câu 3, SC-6, SC-7 câu 3. File MP4 không lưu trong repo (repo không chứa video); owner giữ và gửi người dựng.

## 4. Consequences
- S-2 0.6: bảng lời và hình, sổ quyền §7; Editor-Brief §2 có các file bản đồ; Pilot-Brief PB-6, PB-18.
- Video sau: dùng lại cách làm này; vùng bản đồ khác vẫn kiểm theo các giới hạn ở §3.
- Ảnh hưởng (mã): C1, C7, R-19, R-14, PB-6, PB-18.
