# D-065 — AMN-8: Thử nghiệm nhạc nền (BGM) cho video tài liệu cổ vật ngắn

**Scope:** AMN-8; chuẩn âm thanh kênh (`CH-11`), thư viện BGM dự án (`Docs/Resources/Audio/BGM/`), Video 06 là video thử đầu tiên  
**Date:** 2026-11-11  
**Status:** Accepted  
**Decided by:** Owner, chat 2026-11-11: *"tui muón thử nghiệm nhạc nền ở video này... lưu lại, them ID cho nó."*

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | Owner chỉ đạo thử nghiệm nhạc nền trên Video 06 và lưu trữ với ID chuẩn |

## 1. Context
Trước đây, kênh `Objects of Asia` áp dụng quy chuẩn giọng đọc AI phối hợp cùng tiếng động điểm xuyết (`SFX-01`..`SFX-08`), không có nhạc nền (`CH-11`, D-025, D-039). Đến Video 06 ("Khám thờ Đức Phật đội vương miện"), owner quyết định thử nghiệm bổ sung nhạc nền để tăng trải nghiệm cảm xúc điện ảnh cho người xem.

## 2. Decision
🟢 Chấp thuận thử nghiệm nhạc nền với các nguyên tắc kỹ thuật và quản lý tài nguyên sau:
1. **Hệ thống định danh (`BGM-nn`):** Nhạc nền dùng chung hoặc thử nghiệm mang mã `BGM-nn` (Background Music), lưu tại `Docs/Resources/Audio/BGM/`. Track đầu tiên được chọn từ prompt của owner là **`BGM-01` (`BGM-01_minimal-museum-drone.mp3`)**.
2. **Bất biến Voice-First (`CH-11`):** Giọng đọc AI (`-14 LUFS`) luôn là tâm điểm số 1. Nhạc nền phải giữ ở mức âm lượng thấp, mục tiêu **`-26 dB` đến `-30 dB`** để không lấn át hay gây mệt tai (listening fatigue).
3. **Chất âm:** Tối giản (minimalist ambient), không trống/tiết tấu gõ dồn dập (zero percussive beats), không có tần số chuông đồng réo chói tai.
4. **Đo lường:** Đánh giá phản hồi người xem (tỷ lệ giữ chân, bình luận) trên Video 06 trước khi quyết định mở rộng dùng thường trực cho các video tiếp theo.

## 3. Consequences
- Tạo thư viện `Docs/Resources/Audio/BGM/README.md` và mã `BGM-01`.
- Cập nhật quy tắc tài liệu `document-rules.md` bổ sung mã `BGM-nn`.
- Ảnh hưởng: `CH-8`, `CH-11`, `D-025`, `D-039`, `render_lib.py`.

