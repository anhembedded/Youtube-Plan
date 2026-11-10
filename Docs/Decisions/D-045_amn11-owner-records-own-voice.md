# D-045 — AMN-11: owner tự thu âm lời đọc; thay giọng AI

**Scope:** AMN-11, lời đọc của mọi video (EPIC-008C, EPIC-008D)
**Date:** 2026-11-10
**Status:** Accepted
**Decided by:** The owner: *"tôi tự thu âm, ghi quyết định đi"* (chat, 2026-11-10, SRC-271), sau khi nghe bản giọng AI đọc phiên âm và thấy tệ (SRC-270)

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner quyết; có câu trích |

## 1. Context
R-23: người làm kỹ thuật có thể không tin giọng AI đọc thuật ngữ. Bản thử giọng AI đọc phiên âm ([S-2](../Niches/AMN-11_Software-Engineering-Thinking/Research/S2_voice-test.md)) bị owner đánh giá rất tệ (một người nghe, SRC-270).

## 2. Options
| Option | Benefit | Cost and risk |
| :--- | :--- | :--- |
| A. Owner tự thu âm | Giọng người thật, thuật ngữ nói như đồng nghiệp vẫn nói; tăng niềm tin (CH-5); không cần khai báo giọng AI | Tốn giờ thu và dọn tiếng trong quỹ 14 giờ mỗi tuần (C3); giọng phải ổn định qua nhiều video; chất lượng micro và phòng chưa biết |
| B. Giọng AI, nghe thử 5–10 người rồi chọn | Có số đo | Chậm; owner đã thấy tệ |
| C. Giọng AI để nguyên chữ Anh | Rẻ | Chưa nghe thử; owner không chọn |

## 3. Decision
🟢 Phương án A. Hệ quả cho các quyết định trước:
- [D-044](D-044_amn11-english-terms-phonetic.md) (phiên âm) chỉ còn đúng cho giọng AI; owner đọc thì nói thuật ngữ tiếng Anh như vẫn nói với đồng nghiệp, chữ Anh hiện trên hình và phụ đề. D-044 chuyển sang Superseded.
- Bài nghe thử 5–10 người của EPIC-008C không còn cần để chọn giọng; chất lượng giọng của owner được đo bằng KPI-3 trên người xem thật và bằng một mẫu thu âm kiểm kỹ thuật (độ ồn, âm lượng).
- Mô tả video AMN-11 không ghi "Narration: AI voice" (D-018, D-031 thuộc AMN-8) khi lời đọc là giọng owner; đoạn khai báo của từng video ghi ở Publish-Pack, kiểm lại theo chính sách từng nền tảng trước khi đăng (hình Manim vẽ bằng code, không phải hình AI trông như thật: Assumption, kiểm ở EPIC-008D).
- Mỗi video tính thêm giờ thu âm vào số giờ thật để đo C3 và A15.
- Ảnh hưởng (mã): A14, R-23, C3, A15, AX-7, EPIC-008C, EPIC-008D.
