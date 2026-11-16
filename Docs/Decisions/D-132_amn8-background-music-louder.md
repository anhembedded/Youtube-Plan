# D-132 — AMN-8: nhạc nền của cả kênh to hơn, mặc định 22 dB dưới giọng (cho phép 18 đến 26)

**Scope:** AMN-8, mọi video (kênh Objects of Asia); không đổi gói của AMN-13
**Date:** 2026-11-16
**Status:** Accepted
**Decided by:** The owner, chat 2026-11-16: *"update rule hay gì đó, tui muốn nhạc nền của cả kênh to hơn, vì nghe bằng loa điện thoại thấy nhỏ lắm"*

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner muốn nhạc nền to hơn cho cả kênh; có câu trích |
| 🔵 Trợ lý chọn số | khoảng và mức mặc định do trợ lý đề xuất, owner chỉnh bằng tai |

## 1. Context
Chuẩn cũ ghi nhạc nền ở **26 đến 30 dB dưới giọng đọc** (thư viện nhạc `BGM`, ghi chú ở `Docs/Resources/Audio/BGM/README.md`). Gói ngách `pack.json` của AMN-8 đã cho phép 18 đến 30 dB, nên giới hạn thật trong bộ công cụ rộng hơn chuẩn đã viết. Short cuộn Nam tuần đã dùng mức to nhất của chuẩn cũ (26 dB); owner nghe trên loa điện thoại vẫn thấy nhỏ.

## 2. Options
| Option | Được | Mất |
| :--- | :--- | :--- |
| A. Giữ 26 đến 30 dB | Giọng luôn rõ | Nhạc chìm trên loa điện thoại (không có âm trầm) |
| **B. 18 đến 26 dB, mặc định 22 (chọn)** | Nhạc nghe được trên loa điện thoại, giọng vẫn đi đầu | Mức quá to che lời ở đoạn giọng nhỏ; phải nghe thử |
| C. Bỏ giới hạn | Tự do | Nhạc có thể lấn giọng |

## 3. Decision
🟢 **Chọn B.**
- Nhạc nền AMN-8 đặt **22 dB dưới giọng đọc** theo mặc định, trong khoảng **18 đến 26 dB**; giọng đọc vẫn đi đầu (`CH-11`).
- Cập nhật chuẩn nhạc nền ở hai bản ghi chú `BGM`, quy tắc mục `BGM-01` và `pack.json` của AMN-8 (`bed_below_db: [18, 26]`).
- Short cuộn Nam tuần đặt 22 dB ở mọi cảnh có nhạc.
- 🔵 22 dB là đề xuất; owner nghe trên điện thoại rồi chỉnh (đặt `below_db` của từng cảnh trong khoảng cho phép).

## 4. Consequences
- Ảnh hưởng (mã): AX-8, D-117, D-132.
- Nhạc to hơn làm đỉnh thật vượt −1,0 dBTP ở lần dựng thử (−0,8); gói AMN-8 đặt đích đỉnh thật −2,0 dBTP (trước đó −1,5) để giữ đỉnh dưới −1,0; lần dựng lại đo −1,3 dBTP.
- Giải thích sai lệch: lần trước tôi báo 26 dB là mức to nhất cho phép; đó là chuẩn đã viết, còn gói ngách cho phép đến 18 dB.
