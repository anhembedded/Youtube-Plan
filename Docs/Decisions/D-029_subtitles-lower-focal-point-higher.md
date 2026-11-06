# D-029 — Kiểu dựng: điểm tập trung của khung cận ở y 860; phụ đề 48 px, đáy ở y 1460

**Scope:** AMN-8, cả loạt thử (kiểu dựng chung, D-026); video thử 01 từ bản v3
**Date:** 2026-11-06
**Status:** Accepted. Đổi hai số của kiểu dựng ở D-026 (phụ đề 54 px, đáy y 1260; tâm khung cận ở giữa khung)
**Decided by:** The owner: *"tại sao script làm ở gần giữ vậy, nó che khá nhiều chi tiết á, dời nó được ko"* (SRC-197), rồi *"chọn D, đúng rùi, chỉnh tọa độ của điểm tập trung lên trên là được, nên updat spec chug nhé"* và *"thế thì cân nhắc dời sub xuống luôn"* (chat, 2026-11-06, SRC-198, SRC-199). Dịch: chọn D (dời điểm tập trung của khung lên trên), cập nhật spec chung; rồi cân nhắc dời phụ đề xuống luôn.

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner quyết; trích lời, rồi dịch |

## 1. Context
Phụ đề 54 px, đáy ở y 1260 (ngay trên 660 px dưới mà giao diện TikTok, Reels thường che) nằm gần giữa khung và che chi tiết chính (con dao, tay, gối tượng), vì tâm mỗi khung cận đặt ở giữa khung (y 960).

## 2. Options
| Option | Benefit | Cost and risk |
| :--- | :--- | :--- |
| A. Giữ nguyên | Không bị giao diện che | Che chi tiết |
| B. Phụ đề 48 px, đáy y 1460 | Lộ chi tiết | Lấn khoảng 200 px vào vùng giao diện có thể che |
| C. Phụ đề 48 px, đáy y 1620 | Lộ gần hết hình | Gần như chắc bị che trên TikTok, Reels |
| D. Đặt chi tiết chính cao hơn (điểm tập trung ở y khoảng 800) | An toàn với giao diện | Phải chỉnh từng khung |

## 3. Decision
🟢 D, rồi thêm B theo lời owner: điểm tập trung của mọi khung cận ở y 860 (giữa đáy chữ tiêu đề khoảng y 500 và đỉnh phụ đề khoảng y 1335); phụ đề Regular 48 px, đáy ở y 1460. Công cụ dựng đặt điểm tập trung tự động (`FOCUS_Y`); khung toàn ảnh không đổi.

## 4. Consequences
- Rủi ro của B: dòng mô tả dài trên TikTok, Reels có thể đè lên phụ đề. Giảm bằng: mô tả một dòng; owner xem bản nháp trong ứng dụng trước khi đăng (Editor-Brief §8 mục 8).
- SC-9: khi tượng lùi ra toàn thân, đầu tượng nằm đúng chỗ chữ tiêu đề; chữ "WHICH PLANET?" và chín chấm chuyển xuống dưới mặt tượng.
- Editor-Brief §4, §4a, §8; S-2 bản 1.0; mẫu gói giao việc; quy trình bản 1.4; bản cuối v3.
- Ảnh hưởng (mã): PB-19, PB-6, D-026.
