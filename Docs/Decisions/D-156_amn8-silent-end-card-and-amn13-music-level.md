# D-156 — AMN-8: Bỏ SFX ở thẻ kết cuối video (`FX-21`) và nâng mức nhạc nền theo chuẩn AMN-13

**Scope:** Toàn bộ video thuộc ngách `AMN-8_Museum-Object-Stories` (`Objects of Asia`), cập nhật phần SFX thẻ kết của [D-039](D-039_sound-effects-synthesised.md) / `CH-11` và nâng mặc định nhạc nền từ [D-135](D-135_all-channels-music-and-sfx-standard-levels.md) lên bằng gói `AMN-13`.
**Date:** 2026-11-25
**Status:** Accepted
**Decided by:** The owner, trong phiên rà soát `VP-018_en` (2026-11-25): *"Cái FX cuối, xóa sound của FX đó đi, nâng dB của nhạc nền lên giống ngách 13, rule này áp dụng cho toàn bộ kênh này"*

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | Xóa toàn bộ SFX đi kèm thẻ kết cuối (`FX-21`: bỏ `SFX-05` và `SFX-07`); nâng mức nhạc nền của toàn kênh AMN-8 lên ngang chuẩn đang dùng ở AMN-13 (`bed_default_db: 6.0`, khoảng `-10` đến `26 dB`) |
| 🔵 Assistant choice | Thực thi trực tiếp ở `pack.json` của AMN-8 (`bed_default_db: 6.0`, `bed_below_db: [-10.0, 26.0]`) và cập nhật `CH-8`, `CH-11`, `SFX/README.md`, `Visual-Effects-Checklist.md` thay vì chỉ sửa cục bộ 1 video |

## 1. Context
Khi nghe bản dựng nháp đầu của `VP-018_en` (`tlingit-warrior-dagger-2026`), owner phản hồi âm thanh đính kèm trên thẻ hồ sơ bảo tàng cuối video (`FX-21` với `SFX-05` + `SFX-07`) gây gắt/thừa và mức nhạc nền mặc định `18–24 dB` dưới giọng đọc vẫn còn quá nhỏ so với cảm nhận điện thoại ở các tập gần đây của ngách `AMN-13` (đang cấu hình `bed_default_db: 6.0`, `bed_below_db: [-10.0, 26.0]`).

## 2. Options
| Option | For | Against |
| :--- | :--- | :--- |
| A. Chỉ sửa trong `scenes.json` của `VP-018_en` | Nhanh trước mắt | Các video AMN-8 sau vẫn mặc định `18 dB` và chèn `SFX-05`/`SFX-07` ở cảnh cuối |
| **B. Áp dụng làm rule chuẩn toàn kênh AMN-8 (chọn)** | Đúng yêu cầu *"rule này áp dụng cho toàn bộ kênh này"*; mọi video AMN-8 về sau tự động thừa hưởng qua `pack.json` và bảng kiểm | Khi nâng nhạc nền lên `6 dB` dưới giọng cần kiểm tra True Peak (`≤ -1.0 dBTP`) và độ rõ giọng đọc trên điện thoại ở `HG-3` |

## 3. Decision
🟢 **Chọn B.** Áp dụng cho toàn bộ kênh `AMN-8_Museum-Object-Stories`:
1. **Không gắn SFX ở FX kết cuối (`FX-21`):** Xóa `SFX-05` (`card-close`) và `SFX-07` (`wistful-linger`) khỏi thẻ kết hồ sơ bảo tàng cuối video. Thẻ `FX-21` đóng khung sạch sẽ chỉ với nhạc nền hạ êm dần và room tone (`SFX-25`).
2. **Nâng mức nhạc nền AMN-8 ngang ngách `AMN-13`:** Cập nhật `Docs/Niches/AMN-8_Museum-Object-Stories/pack.json` sang `"bed_below_db": [-10.0, 26.0]` và `"bed_default_db": 6.0` (ngang [`AMN-13/pack.json`](../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/pack.json)).
3. 🔵 **Giữ ranh giới kỹ thuật:** Toàn bộ video xuất bản vẫn giữ chuẩn tổng thể `-14.0 LUFS` và `True Peak ≤ -1.0 dBTP`; nếu một track nhạc cụ riêng quá dày làm lấn giọng ở mức `6 dB`, `BelowVoiceBedPlanner` vẫn cho phép đặt `below_db` riêng trên cảnh sau khi kiểm bằng tai trên điện thoại.

## 4. Consequences
- Cập nhật [`AMN-8/pack.json`](../Niches/AMN-8_Museum-Object-Stories/pack.json), [`Channel/Editorial-and-Trust.md`](../Niches/AMN-8_Museum-Object-Stories/Channel/Editorial-and-Trust.md), [`Channel/SFX/README.md`](../Niches/AMN-8_Museum-Object-Stories/Channel/SFX/README.md), [`Channel/Visual-Effects-Checklist.md`](../Niches/AMN-8_Museum-Object-Stories/Channel/Visual-Effects-Checklist.md) và [`Channel/README.md`](../Niches/AMN-8_Museum-Object-Stories/Channel/README.md).
- `VP-018_en` (`tlingit-warrior-dagger-2026`) là video đầu tiên dựng lại theo rule này.
