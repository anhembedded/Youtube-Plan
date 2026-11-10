# D-044 — AMN-11: từ tiếng Anh trong lời đọc viết bằng phiên âm tiếng Việt

**Scope:** AMN-11, lời đọc của mọi video và bài thử giọng (EPIC-008C)
**Date:** 2026-11-10
**Status:** Superseded by [D-045](D-045_amn11-owner-records-own-voice.md) (còn đúng nếu dùng giọng AI)
**Decided by:** The owner: *"tiếng anh phải dùng phiên âm thui ní"* (chat, 2026-11-10, SRC-269)

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner quyết; có câu trích |

## 1. Context
Bản thử giọng đầu để nguyên chữ Anh (dependency injection, race condition...) trong lời đọc. Giọng tiếng Việt đọc chữ Anh nguyên dạng dễ lạ tai hoặc đọc sai.

## 2. Options
| Option | Benefit | Cost and risk |
| :--- | :--- | :--- |
| A. Phiên âm tiếng Việt cho mọi từ Anh | Giọng đọc đều một hệ âm; kiểm soát được cách đọc | Phải duy trì bảng phiên âm; phụ đề và tên gọi trên hình vẫn dùng chữ Anh để người xem tra cứu |
| B. Để nguyên chữ Anh | Không phải phiên âm | Phát âm khó đoán, lệ thuộc model |

## 3. Decision
🟢 Phương án A. Lời đọc dùng phiên âm; chữ Anh gốc vẫn hiện trên hình và trong phụ đề khi cần tra cứu (phần này là đề xuất của trợ lý, owner chưa nói riêng). Bảng phiên âm nằm trong [S-2 §2](../Niches/AMN-11_Software-Engineering-Thinking/Research/S2_voice-test.md) và mở rộng theo từng video.

## 4. Consequences
- Sửa kịch bản thử S-2 theo quy tắc này; phiếu nghe hỏi mức giống cách người làm nghề nói.
- Ảnh hưởng (mã): A14, R-23, AX-7, EPIC-008C.
