# D-211 — `vidkit`: timeline trong tệp JSON là nguồn sự thật về thời gian, một hệ duy nhất, chỉ áp dụng cho video đang làm

**Scope:** Project (`tools/vidkit/`), đề xuất [PRO-013](../../Tasks/proposal/PRO-013.md)
**Date:** 2026-12-04
**Status:** Accepted
**Decided by:** Owner, chat 2026-12-04: *"Ko cần làm 2 hệ song song. Cái ý này thật phản trực giác, tui ko yêu cầu script là nguồn sự thật thời gian"*, rồi *"Các clip cũ ko cần quan tâm, khi nào cần làm lại thì sẽ làm, chỉ áp dụng cho clip đang làm thui. OK làm theo đề xuất"* (không cần hai hệ song song; không lấy kịch bản làm gốc thời gian; video cũ không chuyển, khi nào làm lại thì làm; chỉ áp dụng cho video đang làm).

| Label | Meaning |
| :--- | :--- |
| ✅ Fact | confirmed from a named source, with the date checked |
| 🟢 Owner decision | decided by the owner; quoted, then translated |
| ❓ Open | blocks the named phase until answered |

## 1. Context
✅ Hôm nay độ dài cảnh lấy từ giọng và phụ đề, không viết tay; mốc thời gian viết bằng giây của cảnh hoặc `{"say": ...}` ([USAGE §4](../../tools/vidkit/docs/USAGE.md), kiểm 2026-12-04). Camera cũ viết bằng pixel của ảnh gốc (ví dụ `VP-025_vi`). Owner thấy cách này phản trực giác khi sửa tay và muốn tệp JSON đọc như timeline của phần mềm dựng phim (track, `start`, `duration`, khung `0..1`).

## 2. Options
| Option | Benefit | Cost and risk | Evidence |
| :--- | :--- | :--- | :--- |
| A. Giữ giọng + `.srt` làm gốc, thêm `after: prev` và lint chống lệch | Ít đổi mã | Vẫn là hai nguồn thời gian; owner từ chối | Chat 2026-12-04 |
| B. Timeline là gốc; chuyển mọi video cũ sang timeline | Một hệ cho mọi video | Tốn công chuyển và so khung từng video cũ | Chat 2026-12-04 |
| C. Timeline là gốc; video cũ không chuyển, làm lại khi cần | Một hệ cho video mới, không tốn công cho video đã xong | Video cũ dựng lại bằng phiên bản `vidkit` trước đó (nhãn git) | Chat 2026-12-04 |

## 3. Decision
🟢 Chọn **C**.
1. Thời gian của video mới chỉ đến từ timeline trong tệp JSON: mỗi clip nằm trên một track, có `start` rõ ràng; tệp âm thanh chỉ cho độ dài tự nhiên của clip đó. Kịch bản và `.srt` không phải gốc thời gian; phụ đề sinh ra từ timeline.
2. Không xây hai hệ song song: không thêm tính năng mới cho đường `scenes.json` cũ; video cũ không chuyển.
3. Áp dụng trước cho video đang làm (Pilot 01 `AMN-15`). Hình dạng tệp, các bước và phạm vi mã do [PRO-013](../../Tasks/proposal/PRO-013.md) đề xuất và chờ owner duyệt.

## 4. Consequences
- Đổi phương pháp của `vidkit` (D-196 `shots`, D-209): đường mới thay cho `scenes.json` ở video mới; `D-196` và `D-209` vẫn đúng cho video cũ đến khi đường cũ được gỡ.
- Ảnh hưởng: [EPIC-038](../../Tasks/epics/EPIC-038_derisk-english-learning-system/README.md) (Pilot 01 dựng bằng timeline), `C3` (giờ làm của owner: sửa tay nhanh hơn là mục tiêu), `R-17` không đổi.
- ❓ Khi nào gỡ hẳn đường `scenes.json` khỏi `main`: đề xuất trong [PRO-013](../../Tasks/proposal/PRO-013.md) §4.
