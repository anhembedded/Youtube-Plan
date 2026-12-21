# D-250 — Đạo diễn âm thanh riêng cho đoạn truyện tranh động

**Scope:** Quy trình dùng chung cho đoạn chọn kể bằng trang comic theo [D-248](D-248_comic-page-direction-handoff.md).
**Date:** 2026-12-22
**Status:** Accepted
**Decided by:** Owner yêu cầu quy trình đạo diễn âm thanh riêng, có điểm gọi, đầu vào, thao tác và đầu ra rõ ràng.

## 1. Context

Hình và chữ của trang comic đã có mã trang, panel và cue trong storyboard. Thiết kế nghe cần dùng cùng các mốc để nhạc, tiếng môi trường và khoảng lặng phục vụ đúng điều người xem sắp nhận ra.

## 2. Options

| Phương án | Hệ quả |
| :--- | :--- |
| Ghi âm thanh trong từng dòng storyboard | Cue ngắn dễ tìm, nhưng mạch nghe xuyên trang dễ bị phân mảnh. |
| Quy trình đạo diễn âm thanh dùng 06b | Cue kỹ thuật và mạch nghe có một nguồn, trang comic giữ mã tham chiếu để ráp đúng nhịp. |

## 3. Decision

Tách hướng dẫn đạo diễn âm thanh cho hoạt họa trang ở Tầng 6. Dùng bản lời, thứ tự lộ panel, thông tin giọng và mỹ thuật âm thanh của kênh để lập mạch nghe, nghe thử phương án và ghi bảng cue trong [06b](../Documentary-System/common/artifact-templates/06b_AUDIO_DESIGN.template.md). Storyboard liên kết bằng đúng mã cue.

## 4. Consequences

Vidkit nhận các điểm neo của hình và tiếng trước khi ráp và khóa thời gian theo take. Hồ sơ 05b giữ chỉ đạo đọc. Hậu kỳ, review và duyệt theo quy trình hiện hành của tập.
