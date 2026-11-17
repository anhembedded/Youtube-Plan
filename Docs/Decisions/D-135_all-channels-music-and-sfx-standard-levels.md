# D-135 — Mọi kênh: mức chuẩn của nhạc nền và hiệu ứng âm thanh (SFX)

**Scope:** mọi video của mọi ngách có gói `pack.json` (AMN-8, AMN-13 và ngách sau này); thay phần mặc định của [D-132](D-132_amn8-background-music-louder.md)
**Date:** 2026-11-17
**Status:** Accepted
**Decided by:** The owner, chat 2026-11-17: *"nhạc to hơn nữa đi ní"*, rồi sau khi nghe bản dựng nhạc 18 dB: *"nhạc ok"*, *"SFX cũng nên to lên như vậy"*, và *"Tốt, đây là giá trị chuẩn của video của tất cả kênh luôn nhé, update giúp tôi"*

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | nhạc 18 dB dưới giọng và SFX to hơn 6 dB là giá trị chuẩn cho mọi kênh |
| 🔵 Trợ lý chọn cách ghi | hai số nằm trong `pack.json` của từng ngách (`bed_default_db`, `sfx_gain_db`), không đặt trong mã |

## 1. Context
D-132 đặt nhạc 22 dB dưới giọng, cho phép 18 đến 26. Owner nghe trên điện thoại thấy vẫn nhỏ: bản Short tiếng Anh của cuộn Nam tuần được dựng ở 20 rồi 18 dB và owner nhận "nhạc ok"; SFX cũng quá nhỏ, cộng 6 dB thì owner nhận "tốt". Cuộc dựng thử ở 18 dB và SFX cộng 6 dB đo được −14.2 LUFS và true peak −1.5 dBTP (đạt, ngưỡng −1.0).

## 2. Options
| Option | For | Against |
| :--- | :--- | :--- |
| A. Chỉ sửa từng video | Không đổi mã | Mỗi video và mỗi ngách phải nhớ; dễ quên |
| **B. Giá trị chuẩn trong `pack.json` (chọn)** | Mọi video dựng sau tự có, một chỗ để chỉnh | Thêm hai khóa vào gói ngách và một yêu cầu của kit |

## 3. Decision
🟢 **Chọn B.**
- **Nhạc nền:** mặc định **18 dB dưới giọng** (`bed_default_db`: 18), khoảng cho phép **18 đến 26** (`bed_below_db`). Ghi `below_db` trong cảnh chỉ khi cảnh cần mức khác.
- **SFX:** mọi hiệu ứng âm thanh **cộng 6 dB** so với mức ghi trong `sound_levels` của video (`sfx_gain_db`: 6). Các mức trong `sound_levels` và trong bảng SFX giữ nguyên làm mức gốc.
- Gói AMN-8 và AMN-13 đều đặt ba giá trị này; AMN-13 trước đó là 24 đến 28 dB dưới giọng (nay 18 đến 26).
- Kit thêm hai khóa gói ngách, mặc định không đổi hành vi cũ: 28 dB và 0 dB ([VK-78](../../tools/vidkit/docs/SPEC.md)).
- 🔵 Giới hạn kiểm tra: true peak của gói AMN-8 là −2.0 dBTP; video nào vượt thì nâng `below_db` hoặc hạ SFX.

## 4. Consequences
- Video dựng lại từ nay (cả bản Việt `VP-006_vi`) nghe to hơn bản đã dựng trước ngày này; owner dựng lại khi muốn.
- Bản tiếng Anh `VP-008_en` bỏ phần +6 dB đã ghi trong `scenes.json` (nay do gói cộng).
- Bản ghi [BGM](../Resources/Audio/BGM/README.md) và [SFX](../Resources/Audio/SFX/README.md) nêu mức chuẩn mới.
