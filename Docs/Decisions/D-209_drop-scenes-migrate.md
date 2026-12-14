# D-209 — Bỏ lệnh `video-scenes-migrate`; `shots` chỉ dùng cho kịch bản mới

**Date:** 2026-12-03
**Status:** Accepted
**Decided by:** Owner, chat 2026-12-03: *"bỏ chức năng chuyển sang shots đi, thường chuyển sang shots sẽ có kịch bản khác"* (cảnh viết lại cho `shots` thường kéo theo kịch bản khác, nên chuyển máy móc từ `layers` không có giá trị).

**Quyết định.** Gỡ lệnh `video-scenes-migrate`, bộ chuyển ngược và test của chúng. Video có sẵn giữ `layers` (lối thoát của D-196); cảnh của kịch bản mới viết thẳng bằng `shots`. Giữ các khóa `shots` đã thêm cho việc viết mới: `map.span`, `map.descend_from`, `map.trace`, `picture.backdrop`, `picture.source`. Giữ lệnh `video-scenes-units` (đổi camera pixel sang tỉ lệ, VK-150), vì nó không đổi cách viết cảnh.

**Thay thế một phần [D-205](D-205_vidkit-scene-cache-syntax-infra.md):** mục `shots` làm mặc định (VK-153) và dòng 3 của kế hoạch chuyển đổi §3.3 (lệnh `video-scenes-migrate`, chuyển video đang làm). VK-153 nay chỉ nói `shots` là cách viết mặc định cho cảnh mới. Q-052 (chuyển video đang làm) không còn áp dụng.

**Ảnh hưởng.** EPIC-039G đổi phạm vi: bỏ việc chuyển video (AC2, AC4 cũ); còn lại TUTORIAL viết bằng `shots`. SPEC, USAGE, `use-vidkit` đổi cùng commit.
