# D-070 — Nhịp rà soát độc lập của `vidkit`: mỗi mô-đun thiết kế một lượt, cài đặt ba task một lượt

**Scope:** EPIC-009 (thiết kế và cài đặt `vidkit`)
**Date:** 2026-11-11
**Status:** Accepted (mức B: trợ lý chọn giữa hai phương án của owner và ghi lại; owner có thể đổi)
**Decided by:** Trợ lý, theo câu hỏi của owner trong chat 2026-11-11: *"3 task 1 review độc lập, hoặc 1 module 1 review"*

| Label | Meaning |
| :--- | :--- |
| 🟡 Trợ lý quyết, owner xem lại | chọn nhịp kiểm trong phạm vi epic; không đổi phạm vi, tiền hay công cụ |

## 1. Context
Hiến pháp cấm tự kiểm việc của chính mình. EPIC-009 có mười một thiết kế (hợp đồng chung và mười mô-đun) rồi mười một task cài đặt. Cần quyết bao lâu thì có một lượt rà soát độc lập.

## 2. Options
| Option | Điểm mạnh | Điểm yếu |
| :--- | :--- | :--- |
| A. Một mô-đun một lượt | Bắt lỗi sớm; hợp đồng sai không lan sang thiết kế khác; người rà soát tập trung một đối tượng | Nhiều lượt (mười một lượt thiết kế) |
| B. Ba task một lượt | Ít lượt hơn | Lỗi ở task đầu nhóm đã được hai task sau dựa vào; người rà soát phải giữ ba đối tượng trong đầu |

## 3. Decision
🟡 Dùng cả hai, mỗi cái ở chỗ nó hợp:
1. **Thiết kế (EPIC-009A đến K): phương án A.** Mỗi thiết kế được rà soát một lượt ngay sau khi viết, vì các thiết kế dựa vào nhau (mọi mô-đun dùng hợp đồng chung A; `fx`, `qa`, `niche` dùng `scene`).
2. **Cài đặt (EPIC-009M đến W): phương án B.** Ba task một lượt, dừng ở ranh giới mốc: M-N-O, P-Q-R (khép mốc 1), S-T-U, V-W (khép mốc 5). Mã đã có thiết kế đã duyệt làm thước, nên rủi ro lan thấp hơn.
3. **EPIC-009L** giữ nguyên là rà soát chéo và là chỗ owner duyệt.
4. "Độc lập" là một lượt đọc riêng với ngữ cảnh riêng, không phải người viết, không cùng mô hình; giới hạn này ghi trong nhật ký, và lời duyệt của owner ở EPIC-009L là phép kiểm bằng người.

## 4. Consequences
- Mẫu `module-design.md` thêm mục 10 (nhật ký rà soát); quy tắc mã thêm mục 7; mỗi task thiết kế thêm một tiêu chí; bốn task O, R, U, W thêm tiêu chí rà soát nhóm.
- Ảnh hưởng (mã): R-14, R-19, C1, D-069.
