# D-015 — Chấp thuận hệ vận hành 5 tầng (PRO-002); Discover ngách ở mức mỏng; cho phép kiểm độc lập bằng một phiên trợ lý mới

**Scope:** Project (cách vận hành; Approach §5; Niche-Criteria §4)
**Date:** 2026-11-04
**Status:** Accepted
**Decided by:** The owner: *"duyệt PRO-002, discover mỏng, cho kiểm độc lập"* (chat, 2026-11-04, SRC-145).
**Answers:** [PRO-002 §5](../../Tasks/proposal/PRO-002.md) điểm 1 đến 3. Điểm 4 (mở rộng bộ kiểm tra) chưa được trả lời: chưa làm.

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner quyết; trích lời, rồi dịch |

## 1. Context
PRO-002 nêu năm vấn đề gốc của quy trình và đề xuất hệ vận hành 5 tầng, với bốn lựa chọn cho owner.

## 2. Options
| Điểm | Phương án đã chọn | Phương án khác |
| :--- | :--- | :--- |
| Hướng | B: hệ vận hành 5 tầng, giữ gate và ID | A: vá từng chỗ; C: làm lại từ đầu |
| Độ dày Discover | Mỏng: mười mảng ở mức "có gì loại ngách không", đối chiếu Clarify, giả định rủi ro nhất chuyển De-risk | Sâu như AMN-8 |
| Kiểm độc lập | Một phiên trợ lý mới, không có ngữ cảnh chat, trước mỗi gate | Tự kiểm có ghi rõ |

## 3. Decision
🟢 Chọn cả ba phương án ở cột "đã chọn". Giao bằng EPIC-005, lộ trình R0 đến R5 của PRO-002 §4.3.

## 4. Consequences
- Approach §5 và Niche-Criteria §4 ghi mức Discover mỏng; AMN-9 là ngách đầu tiên dùng mức này (R5).
- Mỗi đề xuất gate gửi owner phải qua một phiên kiểm độc lập trước.
- Bộ kiểm tra chưa mở rộng cho tới khi owner trả lời điểm 4.
