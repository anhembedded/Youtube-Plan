# D-043 — AMN-11: dùng Manim cho loạt thử; tạo kênh riêng trước video thử đầu

**Scope:** AMN-11 De-risk (EPIC-008A tiêu chí 5, EPIC-008B tiêu chí 5)
**Date:** 2026-11-10
**Status:** Accepted
**Decided by:** The owner: *"OK chọn Manim, tạo kênh trước video đầu."* (chat, 2026-11-10, SRC-268)

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner quyết; có câu trích |

## 1. Context
[S-1](../Niches/AMN-11_Software-Engineering-Thinking/Research/S1_animation-spike.md) dựng cùng một câu chuyện bằng Manim và Motion Canvas. Motion Canvas hoạt hình code tốt hơn và có dòng thời gian khớp giọng đọc, nhưng viết bằng TypeScript, xuất video qua trình duyệt tự động, và bản cuối phát hành 14/12/2024 (SRC-266). Manim cùng Python với mô hình kỹ thuật, dựng bằng dòng lệnh, còn được bảo trì.

## 2. Options
| Option | Benefit | Cost and risk |
| :--- | :--- | :--- |
| A. Manim | Cùng ngôn ngữ với mô hình; dòng lệnh; còn bảo trì | Đổi chữ trong code kém mượt hơn: dùng FadeTransform và Code mobject |
| B. Motion Canvas | Hoạt hình code, dòng thời gian | TypeScript, xuất qua trình duyệt, ngừng phát hành gần 23 tháng |
| C. Ghép hai công cụ | Mỗi công cụ ở chỗ mạnh | Hai chuỗi công cụ, mô hình xuất JSON; chưa có lý do đo được |

## 3. Decision
🟢 Phương án A cho loạt thử. Xét lại phương án C nếu loạt thử cho thấy video nặng về code giữ người xem tốt nhất (cần số đo, không phải cảm giác).
🟢 Kênh riêng của AMN-11 (D-041) được tạo trước video thử đầu. Việc tạo tài khoản và kênh do owner làm (Q-016, C7); chưa có kênh tại thời điểm ghi quyết định này.

## 4. Consequences
- EPIC-008B tiêu chí 5 xong; render_lib và ví dụ `amn11-copy-spike` là nền cho video 1.
- EPIC-008A tiêu chí 5 xong; khi owner tạo kênh, cấu hình theo hồ sơ kênh CH-1 trở đi của AMN-11 và ghi ảnh chụp thông số như AMN-8.
- Bước tiếp: EPIC-008C (thử giọng tiếng Việt, mời 5–10 người nghe), rồi EPIC-008D.
- Ảnh hưởng (mã): A15, D-041, EPIC-008A, EPIC-008B, EPIC-008C, EPIC-008D.
