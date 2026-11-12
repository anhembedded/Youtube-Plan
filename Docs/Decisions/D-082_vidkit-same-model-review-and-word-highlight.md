# D-082 — Rà soát bằng tác nhân cùng loại mô hình được chấp nhận; phụ đề tô sáng từng từ được duyệt làm, không thêm công cụ mới

**Scope:** `vidkit` (EPIC-009), D-070 và VK-24
**Date:** 2026-11-12
**Status:** Accepted
**Decided by:** Owner, chat 2026-11-12: *"tui chấp nhận agent cùng loại mô hình"* và, về dòng "Phụ đề tô sáng từng từ chưa làm (cần công cụ mới, bạn quyết)": *"duyệt"*

| Label | Meaning |
| :--- | :--- |
| 🔴 Owner decision | chấp nhận giới hạn của rà soát độc lập (D-070); duyệt làm một tính năng của VK-24 |

## 1. Context
D-070 đòi rà soát độc lập bởi một tác nhân mới, ngữ cảnh riêng, và ghi rõ giới hạn "độc lập về ngữ cảnh, không độc lập về mô hình". Mỗi lượt rà soát (EPIC-009M đến U) đều ghi giới hạn đó và để owner quyết. VK-24 chừa chỗ cho kiểu phụ đề tô sáng từng từ (mốc S); báo cáo trước nói kiểu này cần thời gian từng từ nên cần một công cụ mới.

## 2. Decision
🔴
1. **Rà soát độc lập bằng tác nhân mới cùng loại mô hình là đủ** cho yêu cầu rà soát của D-070 và EPIC-009; giới hạn vẫn được ghi trong nhật ký rà soát. Quyết định này **không** thay lượt owner duyệt thiết kế ở EPIC-009L.
2. **Phụ đề tô sáng từng từ được duyệt làm** (VK-24, phần "tô từ").
3. **Cách làm, không thêm công cụ ngoài:** bản đầu chia thời gian từng từ trong một phụ đề theo tỉ lệ ký tự (cách chia phụ đề hiện có) và tô từ đang nói; không thêm gói bên thứ ba, không nhận dạng giọng. Nếu cần thời gian từng từ chính xác hơn (căn chỉnh cưỡng bức hay nhận dạng giọng), đó là một công cụ mới: trợ lý trình các phương án và owner chọn trước khi thêm.

## 3. Consequences
- EPIC-009 ghi lượt rà soát cùng loại mô hình là đã được owner chấp nhận; EPIC-009L vẫn chờ owner duyệt thiết kế.
- VK-24 có thêm kiểu phụ đề tô từ ở bản xấp xỉ theo ký tự; độ chính xác của từng từ chỉ bằng độ chính xác của số ký tự, nên phải nghe thử trước khi dùng.
- Ảnh hưởng: R-14, R-19, C1, D-067, D-070.
