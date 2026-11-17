# D-140 — AMN-8: khoảng nghỉ giữa hai cảnh của giọng là 1,6 giây, trước cảnh cuối 2,0 giây

**Scope:** AMN-8, mọi video dựng từ nay (lệnh ghép giọng và làm phụ đề đọc gói ngách); thay `scene_gap` 0,85 và `before_last` 1,1 của gói; video đã dựng không đổi cho tới khi dựng lại
**Date:** 2026-11-17
**Status:** Accepted
**Decided by:** The owner, chat 2026-11-17, khi xem bản dài tiếng Anh: *"kéo khoảng nghỉ giữa cảnh từ 0,85 lên khoảng 1,6 giây"*

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | khoảng nghỉ giữa cảnh 1,6 giây |
| 🔵 Trợ lý chọn | `before_last` từ 1,1 lên 2,0 giây, để chỗ nghỉ trước cảnh cuối không ngắn hơn chỗ nghỉ thường |

## 1. Context
Bản dài tiếng Anh dài 7:35, dưới mốc 8 phút của [D-114](D-114_amn8-video-durations-shorts-2min-long-8-to-15min.md); khoảng nghỉ 0,85 giây giữa 33 cảnh nghe chật khi giọng đã chậm lại.

## 2. Decision
🟢 `scene_gap` = 1,6 giây trong `voice.plan` của `pack.json` AMN-8; 🔵 `before_last` = 2,0 giây.

## 3. Consequences
- Bản dài dài thêm khoảng 25 giây (33 cảnh).
- Các Short dựng lại bằng lệnh ghép giọng sẽ nghe nghỉ lâu hơn giữa các cảnh; muốn giữ nhịp cũ khi dựng lại một Short, ghép giọng với `--scene-gap 0.85 --before-last 1.1` cùng cờ cho `video-subtitles`.
- Test của gói AMN-8 (`test_niche_pack.py`) đổi theo; không đổi mã vidkit.
