# D-210 — EPIC-039H: chấp nhận −13% cả lần dựng, đóng task H

**Date:** 2026-12-03
**Status:** Accepted
**Decided by:** Owner, chat 2026-12-03: *"1 đi, chấp nhận -13% và đóng H"*.

**Quyết định.** Chấp nhận warp bằng OpenCV (`CvImageWarper`) với mức giảm đo được **13,2%** cả lần dựng `--quality final` của VP-025_vi (134,6 s xuống 116,9 s, hai lần mỗi bản, một máy 4 nhân) thay cho đích 26%. Đích 26% là số ước từ hồ sơ vẽ ở S1, chưa từng đo cả lần dựng. Không thay `PERSPECTIVE` và không làm mờ bằng OpenCV (số đo ở task H: không video nào dùng tilt; làm mờ OpenCV chậm hơn Pillow ở bán kính lớn).

**Ảnh hưởng.** Đổi tiêu chí chấp nhận AC2 của [EPIC-039H](../../Tasks/epics/EPIC-039_vidkit-scene-cache-syntax-infra/completed/EPIC-039H_adopt-infrastructure.md) từ 26% thành 13% do owner duyệt. EPIC-039I đo lại cả lần dựng theo mốc này. Không thay đổi D-205.
