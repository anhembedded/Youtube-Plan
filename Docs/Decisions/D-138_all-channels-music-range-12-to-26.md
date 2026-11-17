# D-138 — Mọi kênh: khoảng cho phép của nhạc nền mở rộng thành 12 đến 26 dB dưới giọng

**Scope:** mọi video của mọi ngách có gói `pack.json` (AMN-8, AMN-13); mở rộng phần "khoảng cho phép" của [D-135](D-135_all-channels-music-and-sfx-standard-levels.md). Mức mặc định 18 dB không đổi
**Date:** 2026-11-17
**Status:** Accepted
**Decided by:** The owner, chat 2026-11-17: *"nâng nhạc to hơn nữa bạn ơi"*, rồi khi kit dừng với lỗi "the bed would sit 15 dB under the voice, outside 18 to 26 dB": *"sửa cái này thành 12 -> 26 cho tui"*

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | nhạc nền được đặt từ 12 đến 26 dB dưới giọng |
| 🔵 Trợ lý chọn cách ghi | đổi `bed_below_db` từ `[18, 26]` thành `[12, 26]` ở gói AMN-8 và AMN-13, không đổi mã; `bed_default_db` giữ 18 |

## 1. Context
D-135 cho phép 18 đến 26 dB. Owner muốn nhạc to hơn nữa; một cảnh đặt 15 dB bị kit dừng vì ngoài khoảng.

## 2. Options
| Option | For | Against |
| :--- | :--- | :--- |
| A. Chỉ nâng số mặc định xuống 15 | Mọi video to hơn | Mất mức 18 owner đã nghe và nhận "ok" |
| **B. Mở khoảng thành 12 đến 26, mặc định giữ 18 (chọn)** | Cảnh nào cần to hơn tự đặt `below_db`; video cũ không đổi | Nhạc 12 dB dưới giọng có thể che lời: phải nghe lại |

## 3. Decision
🟢 **Chọn B.** `bed_below_db` = `[12, 26]` ở mọi gói ngách; mặc định 18.
- 🔵 Giữ nguyên kiểm tra true peak (−2.0 dBTP) và nguyên tắc giọng đọc đi đầu (`CH-11`): ở 12 đến 15 dB owner nghe lại phần có lời trước khi nhận cảnh.

## 4. Consequences
- Dự án nào đặt `below_db` thấp tới 12 nay dựng được; dự án không ghi gì vẫn ở 18.
- Cập nhật [D-135](D-135_all-channels-music-and-sfx-standard-levels.md) bằng bản ghi này; [BGM](../Resources/Audio/BGM/README.md) nêu khoảng mới nếu có ghi số cũ.
