# D-103 — vidkit: nhạc nền theo cảnh và tiếng động nối vòng có mờ vào ra

**Scope:** `tools/vidkit/` (`core`, `media`, `project`); [SPEC](../../tools/vidkit/docs/SPEC.md) VK-64; video Vịnh Bắc Bộ 1964 của AMN-13
**Date:** 2026-11-15
**Status:** Accepted
**Decided by:** The owner, chat 2026-11-15: *"thêm tính năng đổi nhạc theo cảnh.. Giait quyết cái này luôn 'Các nền dài (biển đêm, cảng sông, radar) chỉ phát một lần (20 giây hoặc 12 giây), chưa nối vòng. Vì vậy sẽ có đoạn nền im.'"* (SRC-406)

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner quyết; trích lời |
| 🟡 Assumption | điều chưa đo hay chưa kiểm |

## 1. Context
vidkit chỉ có một nhạc nền chung (`inputs.music`, VK-57) và mỗi tiếng động phát một lần từ đầu tới hết tệp. Storyboard 0.3 cần nhạc khác nhau theo cảnh (căng ở SC-2, không nhạc ở SC-3) và nền dài phủ cả cảnh.

## 2. Options
| Phương án | Được | Mất |
| :--- | :--- | :--- |
| **A. `music` theo cảnh và `loop`, `until`, `fade` cho tiếng động (chọn)** | Khớp Storyboard; mọi mốc theo cụm lời; một cơ chế `seconds` và mờ cho cả nhạc và tiếng động | Mã mới ở `core`, `media`, `project` |
| B. Cắt, nối nhạc ngoài vidkit bằng công cụ khác | Không đổi mã | Thêm bước tay, không theo giây của giọng |

## 3. Decision
🟢 Chọn A, chỉ dùng ffmpeg đã có.
1. `SoundCue` có thêm `seconds`, `fade_in`, `fade_out`; bộ trộn ffmpeg nối vòng, cắt đúng `seconds` rồi mờ vào ra trước khi chỉnh mức và trễ (`FfmpegSoundMixer.fit`).
2. `scenes.json`: một cảnh có `music` (`id`, `below_db`, `fade`, `from`, `until`) lấy tệp `BGM-nn_*.mp3` trong `music_dir` (khóa mới của `project.json`), mờ ra trong những giây đầu của cảnh sau để hai cảnh chuyển chéo; một mục `sfx` có thêm `loop`, `until`, `seconds`, `fade`.
3. Mức nhạc theo quy tắc cũ: thấp hơn giọng trong khoảng của gói ngách (CH-11, D-065).

## 4. Consequences
- 🟡 Chỗ nối vòng của tệp ngắn (ví dụ 20 giây) có thể nghe mối nối: chưa nghe kiểm trên âm thanh thật; nếu nghe rõ thì thêm mờ chéo ở mối nối.
- 🟡 Tệp nhạc theo cảnh chưa vào bản kê dựng (một nhạc đổi không làm bản kê cũ).
- Chưa rà soát độc lập mã (quy tắc mã mục 7).
- Ảnh hưởng (mã): D-065, D-100, D-101, VK-23, VK-57, VK-64.
