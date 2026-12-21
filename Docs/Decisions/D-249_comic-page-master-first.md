# D-249 — Dùng một master mỗi trang và cắt từng ô để dựng

**Scope:** Các đoạn sử dụng quy trình trang comic của [D-248](D-248_comic-page-direction-handoff.md).
**Date:** 2026-12-21
**Status:** Accepted
**Decided by:** Owner yêu cầu mỗi trang luôn có master, cắt từng ô từ master và chỉ tạo chuyển động cho ô cùng phần thoại hiển thị.

## 1. Context

D-248 đặt trang truyện làm đơn vị đạo diễn. Owner xác định mức chuyển động và trật tự tạo hình cho cách dựng này.

## 2. Decision

Một master đầy đủ trên mỗi screen. Viết một prompt cho cả trang. Đo tọa độ trên master thực và cắt từng panel thành tệp dẫn xuất cùng phiên bản. Khi crop không dùng được, chỉnh bố cục hoặc chỉnh master rồi cắt lại. Dựng cách ô xuất hiện, mở rộng, giữ hoặc chuyển tiêu điểm, cùng chữ thoại theo cue. Hình bên trong ô giữ tĩnh.

## 3. Consequences

[Mẫu trang truyện](../Documentary-System/common/artifact-templates/06_COMIC_PAGE_DIRECTION.template.md) ghi đường dẫn master, tọa độ thực, tệp crop và cue thoại/ô. Bước Vidkit nhận đúng phiên bản trang và các crop dẫn xuất. Mỹ thuật và hồ sơ duyệt theo quy định của tập.
