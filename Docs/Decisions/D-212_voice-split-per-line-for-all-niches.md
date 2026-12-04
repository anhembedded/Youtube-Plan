# D-212 — Mọi video mới: lời đọc và thoại tách thành một tệp mỗi câu, đặt trên track `voice` của timeline

**Scope:** Project (mọi ngách), `tools/vidkit/`, đề xuất [PRO-013](../../Tasks/proposal/PRO-013.md)
**Date:** 2026-12-04
**Status:** Accepted
**Decided by:** Owner, chat 2026-12-04: *"ko riêng gì ngách nào. các câu thoại giờ đây phải được tách ra, để có thể ngừng nghỉ theo đúng yêu cầu của storyboard"* (không riêng ngách nào; các câu thoại từ nay phải tách ra, để ngừng nghỉ đúng theo yêu cầu của storyboard).
**Answers:** [PRO-013](../../Tasks/proposal/PRO-013.md) §2.3 (điểm mở về video một người đọc liền mạch)

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | decided by the owner; quoted, then translated |

## 1. Context
[D-211](D-211_vidkit-timeline-source-of-truth.md) chọn timeline JSON làm gốc thời gian. Video một người đọc liền mạch (một tệp giọng dài) hôm nay dùng `{"say": ...}` để tìm lúc một cụm từ được đọc; khoảng nghỉ giữa các câu nằm cứng trong tệp giọng, storyboard không chỉnh được.

## 2. Options
| Option | Benefit | Cost and risk | Evidence |
| :--- | :--- | :--- | :--- |
| A. Tách lời thành một tệp mỗi câu, mọi ngách | Khoảng nghỉ do timeline quyết, đúng storyboard; một cách làm cho mọi video | Nhiều tệp hơn; khâu thu giọng phải xuất theo câu | Pilot 01 AMN-15 đã có `31` tệp thoại rời (2026-12-04) |
| B. Giữ một tệp giọng dài, dò mốc lời rồi ghi số giây vào timeline | Ít tệp | Khoảng nghỉ vẫn cứng trong tệp; hai cách làm theo ngách | PRO-013 §2.3 |

## 3. Decision
🟢 Chọn **A** cho mọi video mới, mọi ngách: mỗi câu (lời dẫn hoặc thoại) là một tệp âm thanh, là một clip trên track `voice`; khoảng nghỉ giữa các câu do `start` trên timeline quyết theo storyboard. Video cũ không chuyển (D-211).

## 4. Consequences
- `vidkit`: đường mới không cần dò mốc lời (`say`) cho video mới; phụ đề lấy từ chữ của từng clip thoại ([PRO-013](../../Tasks/proposal/PRO-013.md)).
- Quy trình: khâu sản xuất giọng (`05b_VOICE_PRODUCTION`, kỹ năng viết kịch bản và storyboard) phải xuất một tệp mỗi câu, đặt tên theo mã câu, và storyboard ghi khoảng nghỉ; cập nhật ở task F của PRO-013.
- Ảnh hưởng: EPIC-038 (Pilot 01), các video tài liệu mới của AMN-8 và AMN-13, `C3` (giờ làm thu giọng: chưa đo).
