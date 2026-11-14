# D-100 — AMN-13: âm thanh và nhạc nền do owner tự tạo (như D-039), không dùng Thư viện âm thanh YouTube

**Scope:** AMN-13; video Vịnh Bắc Bộ 1964 và các video sau của ngách; [Storyboard-0.3.md](../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/Storyboard-0.3.md)
**Date:** 2026-11-15 (đổi lần một trong cùng ngày)
**Status:** Accepted
**Decided by:** The owner, chat 2026-11-15: lúc đầu *"bạn nên yêu cầu tui tạo thêm nhiều sound khác, bản có sẳn ko đủ đâu, ngoài ra con nhạc nền nữa, à, kênh này chỉ cho youtube, nên có thể dùng tài nguyên youtube"* (SRC-399); sau khi xem Storyboard 0.3 owner đổi: *"thui dùng sound tự tao, còn video thì phát triển đẻ vidkit có thể làm được đi."* (SRC-401). "Sound tự tạo" được hiểu là tiếng động và nhạc nền do owner tạo bằng công cụ tạo âm thanh như D-039 (ElevenLabs Sound Effects cho tiếng động, công cụ đã tạo `BGM-02` đến `BGM-07` cho nhạc).

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner quyết; trích lời |
| 🟡 Assumption | điều chưa kiểm, ghi để kiểm |

## 1. Context
[D-039](D-039_sound-effects-synthesised.md) chọn tiếng động tạo bằng ElevenLabs; [D-065](D-065_amn8-background-music-trial.md) cho thử nhạc nền ở AMN-8. Storyboard 0.3 của Vịnh Bắc Bộ cần nhiều tiếng động và nhạc hơn bộ hiện có. Owner cho biết kênh chỉ đăng YouTube, có thể dùng Thư viện âm thanh YouTube, rồi chọn tự tạo.

## 2. Options
| Phương án | Được | Mất |
| :--- | :--- | :--- |
| A. Thư viện âm thanh YouTube trước (SRC-400) | Miễn phí, kho lớn | Chỉ dùng trên YouTube; bản Creative Commons phải ghi công; không chọn được đúng âm cần |
| **B. Tự tạo bằng công cụ như D-039 (chọn)** | Đúng âm cần, một tệp dùng mọi nền tảng, không phải ghi công, hợp quy trình đã có | Tốn credit và thời gian của owner; chưa kiểm số credit còn lại |

## 3. Decision
🟢 Chọn B.
1. **Tiếng động:** owner tạo bằng ElevenLabs Sound Effects theo prompt ở Storyboard 0.3 mục 5 (25 mã mới `SFX-09` đến `SFX-33`); đặt vào `Docs/Resources/Audio/SFX/` và đăng ký ở README đó khi có tệp thật.
2. **Nhạc nền:** owner tạo bốn cue mới (`BGM-08` đến `BGM-11`) bằng công cụ đã tạo `BGM-02` đến `BGM-07`, theo prompt ở Storyboard 0.3 mục 5.2; đăng ký ở `Docs/Resources/Audio/BGM/README.md`. Quy tắc kỹ thuật theo D-065 (−26 đến −30 dB dưới giọng, không trống dồn) và quy tắc S6 của Storyboard (không sắc thái ca ngợi một bên, D-091).
3. **Không dùng Thư viện âm thanh YouTube** cho AMN-13 trừ khi owner đổi (SRC-400 giữ lại để tham chiếu).
4. **Âm tự tạo là nội dung tổng hợp:** cùng giọng đọc, theo nhãn AI của [D-031](D-031_ai-label-and-reels-pilot.md).
5. **Nền tảng:** owner nói kênh chỉ đăng YouTube (SRC-399); âm thanh tự tạo không giới hạn nền tảng, nên không phải thay âm khi đăng thêm nơi khác.
6. **Phim:** owner giao phát triển vidkit để phát được clip phim (hiệu ứng FX-17, xem [D-101](D-101_vidkit-fx17-footage-clip.md)), thay vì lấy khung hình làm ảnh.

## 4. Consequences
- 🟡 Chưa kiểm số credit ElevenLabs còn lại của gói và chưa kiểm điều khoản thương mại hiện hành (D-039 ghi gói Starter có bản quyền thương mại, ngày 2026-11-07); kiểm trước khi tạo hàng loạt.
- Storyboard 0.3 mục 5 chỉ còn prompt tự tạo; bỏ cột tìm trong Thư viện.
- Ảnh hưởng (mã): D-031, D-039, D-065, D-088, D-101, SRC-399, SRC-400, SRC-401.
