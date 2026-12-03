# EPIC-018H — Thẻ chữ FX-07 có độ mờ và nhấn cụm chữ (khung S01, S02 của Short "Two Readings, One Report")

**Status:** 🟡 In progress
**Source:** Phiên điều phối của Owner, 2026-11-19: Storyboard Tầng 6 đã duyệt cần S01 (đoạn trích San Miguel ở độ tương phản thấp như kết cấu tài liệu, chỉ nhãn nguồn bình thường) và S02 (cụm `TWO COMRADES` đổi màu và tăng tương phản trước, rồi `WE SACRIFICED TWO COMRADES BUT ALL ARE BRAVE`, không glow). Owner duyệt đề xuất mở rộng `info-card` thay vì thêm FX mới (chat, 2026-11-19: *"Duyệt, mở rộng `info-card` và làm đi"*) và duyệt hình phác (*"Ổn rồi, làm đi"*).
**Risk:** 🟢
**Size:** S — mã trong `vidkit` (`InfoCard`, `CardLine`, hai painter, nhà máy thẻ), SPEC VK-80, SAD, `fx.md`, `USAGE.md`, Vocabulary, test bốn cấp
**Epic:** [EPIC-018](../README.md)
**Gate:** Implement
**Depends on:** [EPIC-018A](../completed/EPIC-018A_dark-battlefield-map-style.md)

## 1. Context and problem
| ID | Problem | Cause | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Thẻ chữ chỉ vẽ một độ tương phản, không làm được "kết cấu tài liệu" | Chữ của thẻ luôn ở độ mờ 1 | S01 |
| PRB-2 | Không nhấn riêng một cụm chữ trong thẻ theo giây hoặc theo lời đọc | Một dòng là một mảnh chữ cùng màu | S02 |

## 2. Evaluation criteria
| ID | Criterion | Addresses |
| :--- | :--- | :--- |
| CR-1 | Khai được độ mờ của cả thẻ hoặc từng dòng trong `scenes.json` | PRB-1 |
| CR-2 | Nhấn một cụm theo giây hoặc `{"say": ...}` bằng đổi màu và tăng tương phản, không glow | PRB-2 |
| CR-3 | Không khai khóa mới thì ảnh vàng cũ khớp 100% | PRB-1, PRB-2 |

## 3. Acceptance criteria
- [x] 1. `opacity` của thẻ và của từng dòng, `emphasis` với `at` là giây hoặc `{"say": ...}`, hoạt động ở cả `PanelCardPainter` và `LabelCardPainter` (CR-1, CR-2).
- [x] 2. SPEC VK-80, SAD, `fx.md`, `USAGE.md`, Vocabulary cập nhật (CR-1, CR-2).
- [x] 3. Test đơn vị, mô-đun, tích hợp xanh; thẻ không khai khóa mới ra cùng byte (test mô-đun, cả hai painter) (CR-3). Ảnh vàng tầng hồi quy lệch từ trước trên máy này (cả ở mã gốc), nên chưa chứng minh được bằng ảnh vàng.
- [x] 4. Khung thử S01 (t=1.5 s) và S02 (t=5.0 s) của VP-011_en ra đúng mô tả; `check_docs.py` không thêm lỗi.

## 4. Decision
Mở rộng `info-card` (cùng lớp cơ sở cho `question-card`, `two-layer-card`) bằng khóa tùy chọn, không thêm FX mới: cùng một thẻ, không chép bố cục, ảnh cũ giữ nguyên.

## Resume
Xong, chờ Owner duyệt (2026-11-19, chưa commit). Đã có: `opacity`, `emphasis` cho `info-card`/09/10 (`cards.py`, `card_runs.py`, hai painter, `card_factory.py` tách khỏi `layer_factories.py` vì vượt 400 dòng), VK-80, tài liệu, test (đơn vị `test_card_runs`, mô-đun `test_card_emphasis`, tích hợp `test_card_emphasis_frames`); SC-1 của VP-011_en khai `opacity` 0.4 cho đoạn trích và `emphasis` theo giây (3.0 và 4.2; đổi sang `{"say": ...}` khi có giọng thật). Khung thử `short/en/preview/S01_preview.jpg` (1.5 s) và `S02_preview.jpg` (5.0 s) đã dựng lại. Chưa làm: review độc lập (code rules §7); ảnh vàng tầng hồi quy lệch máy từ trước.
