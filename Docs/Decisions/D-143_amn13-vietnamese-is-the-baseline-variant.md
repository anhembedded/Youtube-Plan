# D-143 — AMN-13 `gulf-of-tonkin-1964`: bản tiếng Việt là bản chuẩn của video

**Scope:** video [`gulf-of-tonkin-1964`](../Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/TRACKING.md), bản dài 16:9 (`long/vi`, `long/en`)
**Date:** 2026-11-19
**Status:** Accepted
**Decided by:** The owner: *"Vậy lấy bản tiếng Việt làm chuẩn đi ní"* (chat, 2026-11-19) — "take the Vietnamese version as the standard".
**Supersedes / superseded by (optional):** Bị [D-149](D-149_amn13-tonkin-long-english-is-the-baseline.md) thay (2026-11-20): bản EN là bản chuẩn

| Label | Meaning |
| :--- | :--- |
| ✅ Fact | đã xác nhận từ nguồn cụ thể kèm ngày kiểm tra |
| 🟢 Owner decision | do owner quyết định; trích dẫn nguyên văn và dịch nghĩa |
| 🤖 Assistant decision | trong phạm vi đã duyệt, trợ lý quyết, ghi sổ và báo owner |
| ❓ Open | câu hỏi còn mở |

## 1. Context
- ✅ Kịch bản VI (`long/vi/05_SCRIPT.md`) dài 4.098 từ; kịch bản EN (`long/en/05_SCRIPT.md`) dài 1.979 từ (`TRACKING.md`, 2026-11-19). Hai bản không phải bản dịch từng câu của nhau.
- ✅ `06_VISUAL_STORYBOARD.md` cộng thời lượng 42 shot ra 12:45, trong khi kịch bản VI ghi mốc 18:27; mục §4.2 điểm 3 của storyboard để ngỏ "mốc đúng là bản nào".
- ✅ Dự án `produce/VP-005_vi` (vidkit) là bản VI; chưa có bản EN. `video-check` ngày 2026-11-19 báo thiếu `vi/clips/voice_vi.mp3` và `vi/clips/subtitles_vi.srt`, và không có file `.mp4` nào trên máy.

## 2. Options
| Option | Benefit | Cost and risk |
| :--- | :--- | :--- |
| A. Bản EN là chuẩn (storyboard 12:45 khớp EN) | Storyboard hiện tại không phải đổi nhịp | Bản VI, bản duy nhất có dự án dựng, phải bám một mốc không phải của nó |
| **B. Bản VI là chuẩn** | Khớp dự án `VP-005_vi` và kịch bản dài nhất đã qua QG-5 đến QG-7 | Storyboard 12:45 phải dựng lại mốc thời gian theo kịch bản VI; bản EN trở thành bản dẫn xuất |

## 3. Decision
Chọn **Phương án B** (🟢 Owner decision):
1. Mốc đối chiếu của bước kiểm bản dựng (`08_FINAL_QC.md`), của thời lượng và của thứ tự beat là kịch bản và bản dựng **VI**.
2. Bản EN được dựng và kiểm sau, bám bản VI; khi hai bản khác nhau thì bản VI đúng.
3. 🤖 Assistant decision: thời lượng "18:27" chỉ là ước tính của kịch bản cho đến khi có file bản dựng thật. Mốc thời lượng chính thức là số đo của bản dựng VI đầu tiên (đo sau khi thu giọng).

## 4. Consequences
- Storyboard: mốc thời gian của 42 shot phải tính lại theo kịch bản VI (việc của đạo diễn, ghi ở `06_VISUAL_STORYBOARD.md` §4.2 điểm 3). Các cổng QG-6 và QG-7 giữ nguyên cho đến khi đổi nội dung shot.
- Ghi chú còn mở: `05_SCRIPT.md` (VI) ghi tốc độ ~145 WPM nhưng 4.098 từ chia 145 là khoảng 28 phút, không phải 18:27 (4.098 từ trong 18:27 là khoảng 222 từ/phút). Hai số không cùng đúng; chỉ số đo sau khi thu giọng mới quyết được.
