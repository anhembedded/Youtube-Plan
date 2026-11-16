# D-125 — vidkit: cú lia dài đi một tốc độ đều (`ease: linear`), không dừng ở từng khóa

**Scope:** bộ công cụ dựng video (vidkit), mọi ngách; dùng đầu tiên cho Short cuộn Nam tuần (`produce/VP-006_vi`)
**Date:** 2026-11-16
**Status:** Accepted
**Decided by:** The owner, chat 2026-11-16: *"sao thấy lia máy ko mượt ảnh gựt gựt"*, *"bạn ko đi liền 1 mạch được sao"*, *"vừa đi vừa zoom cho đỡ chán, khoảng zoom 130% đến 100%"*

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner nêu lỗi giật và muốn một cú lia liền mạch; có câu trích |
| 🔵 Trợ lý soạn | nguyên nhân và cách sửa trong mã |

## 1. Context
Cú lia ở Short được viết nhiều khóa camera để đi theo con đường trên cuộn. Camera nối các khóa bằng chuyển động mượt dừng mềm ở đầu và cuối mỗi đoạn, nên tốc độ về 0 ở từng khóa rồi tăng lại: mắt thấy giật theo nhịp vài giây.

## 2. Options
| Option | Được | Mất |
| :--- | :--- | :--- |
| A. Chỉ hai khóa mỗi cảnh | Không đổi mã | Không đi theo con đường; vẫn dừng ở đầu và cuối mỗi cảnh |
| **B. Khóa `ease: linear` cho một camera (chọn)** | Một tốc độ đều qua mọi khóa; các cảnh khác không đổi | Tốc độ đổi đột ngột nếu hai đoạn có vận tốc khác nhau |
| C. Đường cong trơn qua mọi khóa (spline) | Mượt nhất | Mã phức tạp hơn, chưa cần |

## 3. Decision
🟢 **Chọn B.** `"ease": "linear"` ở cấp camera trong `scenes.json`; nhà máy camera nhận `easing` thay cho easing của nó (VK-76). Mặc định vẫn là chuyển động mượt cũ.

## 3b. Bổ sung (2026-11-16, owner: *"hình như lia camera vẫn bị giật... thêm tính năng cho FX... quỹ đạo cong dc nhưng liên tiếp luôn"*; *"giây 49 đến 52 là một ví dụ bug"*)
🔵 Đo trên khung thật ở chỗ nối SC-3 sang SC-4: chuyển động giữa hai khung liền nhau rơi từ 14,6 xuống 0,5 rồi tăng lại trong nửa giây, tức ảnh đứng khựng. Nguyên nhân là camera giữ nguyên sau khóa cuối trong lúc cảnh sau tan vào. Sửa: `"through"` (đi tiếp qua đoạn nối) và quỹ đạo cong `"ease": "curve"` (VK-77), một đường cong trơn qua mọi khóa.

## 4. Consequences
- Ảnh hưởng (mã): VK-76; AX-3, D-121.
- Short VP-006 SC-3 đến SC-6 dùng một cú lia liền, vừa đi vừa zoom từ 130% xuống 100%.
