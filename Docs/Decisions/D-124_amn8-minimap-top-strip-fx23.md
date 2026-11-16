# D-124 — AMN-8: mini map cho cuộn tranh là dải trên, tắt lúc thẻ toàn cảnh hiện (hiệu ứng FX-23)

**Scope:** AMN-8, video cuộn Nam tuần, bản Short (`produce/VP-006_vi`); hiệu ứng `FX-23` của bộ công cụ dùng được cho video khác có ảnh dài
**Date:** 2026-11-16
**Status:** Accepted
**Decided by:** The owner, chat 2026-11-16. Yêu cầu: lia máy tới đâu thì mini map hiện tới đó, giống minimap của VS Code. Chọn vị trí trong ba ảnh mô phỏng (`Owner-Review/minimap-options/`): *"chọn 1"* (phương án A, dải trên). Về thẻ toàn cảnh "FIG. 1": *"vẫn giữ, nhưng lúc đó k bật mini map"*

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner chọn vị trí và quy tắc tắt; có câu trích |
| 🔵 Trợ lý soạn | cách làm trong mã |

## 1. Context
Cuộn `VA-01` dài 13,9 m, camera lia từng đoạn nên người xem dễ lạc. Thẻ toàn cảnh `VA-24` ở SC-6 (giây 66 đến 69) chỉ hiện một lần. Owner muốn một bản thu nhỏ luôn có mặt trong các cảnh lia.

## 2. Options
| Option | Được | Mất |
| :--- | :--- | :--- |
| **A. Dải trên: dải mỏng 860 px dưới dòng nguồn ảnh, y khoảng 150 (chọn)** | Thấy ngay, không đè phụ đề, ngoài vùng nút ứng dụng | Che một phần trời của tranh |
| B. Dải dưới, y khoảng 1665 | Không che tranh | Có thể bị nút Shorts, Reels che |
| C. Khối trái, cuộn ba đoạn xếp chồng | Lớn, giống trình soạn thảo | Che mép trái tranh |

## 3. Decision
🟢 **Chọn A.** Mini map vẽ cuộn không lật: đầu cuộn (Tế Nam) bên phải, cuối cuộn (Thái Sơn) bên trái, khung vàng đi từ phải sang trái theo camera. Dùng ở SC-3 đến SC-6 và SC-11; tắt trong lúc thẻ `VA-24` hiện (SC-6, giây 66 đến 69). Thẻ toàn cảnh giữ nguyên.

🔵 Cách làm: hiệu ứng `FX-23` `MiniMap` (VK-75) nhận camera và ảnh như `FX-02`; hai nhãn hai đầu là dữ liệu của cảnh. Vị trí các địa danh trên dải là ước lượng từ ảnh toàn cuộn, chưa đo.

## 4. Consequences
- Ảnh hưởng (mã): AX-3, AX-6, D-121, D-122.
- Bản dựng SC-3 đến SC-6 và SC-11 đổi; đã xem khung hình trước khi build cả video.
