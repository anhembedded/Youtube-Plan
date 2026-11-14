# D-101 — vidkit: thêm hiệu ứng FX-17 "đoạn phim" để phát clip phim trong video

**Scope:** `tools/vidkit/` (mô-đun `core`, `fx`, `media`, `project`); video Vịnh Bắc Bộ 1964 của AMN-13 là video đầu dùng; [SPEC](../../tools/vidkit/docs/SPEC.md) VK-63
**Date:** 2026-11-15
**Status:** Accepted
**Decided by:** The owner, chat 2026-11-15: *"thui dùng sound tự tao, còn video thì phát triển đẻ vidkit có thể làm được đi."* (SRC-401), trả lời đề nghị của trợ lý: hoặc lấy khung hình của clip làm ảnh, hoặc thêm hiệu ứng "đoạn phim" vào vidkit.

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner quyết; trích lời |
| 🟡 Assumption | điều chưa đo hay chưa kiểm |

## 1. Context
Bốn clip phim của AMN-13 (`VA-40` đến `VA-43`, họp báo Lầu Năm Góc 5/8/1964, 720x480, đen trắng, không tiếng, 35 đến 78 giây; SRC-398) cần phát trong video. vidkit chỉ nhận ảnh. [D-067](D-067_video-toolkit-vidkit-python.md) chỉ cho dùng Pillow và ffmpeg; [D-078](D-078_vidkit-fx-catalog.md) cho mỗi hiệu ứng một mã `FX-nn`.

## 2. Options
| Phương án | Được | Mất |
| :--- | :--- | :--- |
| A. Lấy 2 đến 3 khung hình mỗi clip làm ảnh, đẩy chậm | Không cần mã mới | Mất cử động của phim (cây chỉ lướt trên bản đồ, người quay sang) |
| **B. Hiệu ứng mới FX-17 "đoạn phim" (chọn)** | Phát phim thật, đúng khung ngang, có hạt phim, tối góc, mờ vào ra | Thêm mã, tài liệu và kiểm thử; cắt clip tốn thời gian và chỗ đệm |
| C. Cắt đoạn phim ngoài vidkit bằng ffmpeg rồi đưa vào như ảnh động | Không đổi vidkit | Thêm bước tay, không gắn với giây của giọng, khó kiểm tất định |

## 3. Decision
🟢 Chọn B, trong giới hạn Pillow và ffmpeg (không thêm gói nào).
1. **Cổng** `FootageSource` và `FootageClip` ở `core` (như `ImageSampler`): `open(path, start, seconds, fps)` trả một dãy khung theo số thứ tự. **Cài đặt** ở `media`: `FfmpegFootageSource` cắt một đoạn ra ảnh JPEG đánh số trong thư mục đệm, `SequenceFootageClip` đọc lại từng khung; cắt một lần cho mỗi tệp và đoạn.
2. **Hiệu ứng** `FootageLayer` (FX-17) ở `fx`: phát đoạn từ khung đầu ở đầu `span`, `speed`, vừa khung `cover` hoặc giữ nguyên `contain`, `focus`, `push`, hạt phim tất định bốc từ `seed`, tối bốn góc, mờ vào ra. Khung chỉ phụ thuộc `t` (VK-01).
3. **Tệp cảnh:** `scenes.json` có khóa `clips` (VA ID tới tệp, tính từ thư mục ảnh); lớp FX-17 dùng `clip`, `from`, `span` và các khóa trên. Thư mục đệm là `build/footage/` của dự án (đã nằm trong `.gitignore`).
4. **Tiếng gốc của clip bỏ**; tiếng động và nhạc do owner tạo đặt ở cue riêng ([D-100](D-100_amn13-sound-self-made.md)).
5. Lỗi nêu cảnh và cách sửa (span dài hơn clip nêu số giây còn lại; thiếu clip hay tệp).

## 4. Consequences
- Mã mới: `core/contracts/footage.py`, `fx/impl/footage_layer.py`, `media/impl/ffmpeg_footage_source.py`, `FootageFactory` ở `project`; `SceneScope` có thêm `clips`, `footage`, `fps`.
- Kiểm thử bốn tầng (module `fx`, `media`, `project`; tích hợp với ffmpeg thật; ảnh vàng `FX-17.png`); tài liệu: SPEC VK-63, danh mục FX, thiết kế `core`, `fx`, `media`, `project`, USAGE, Vocabulary.
- 🟡 Chưa đo tốc độ trên clip dài (14 giây ở 30 khung mỗi giây là khoảng 420 ảnh JPEG); chưa dựng video thật bằng FX-17; chưa chạy trên máy Windows của owner ngoài máy này và chưa qua rà soát độc lập của mã (quy tắc mã mục 7, một lượt sau khi owner xem kết quả).
- Ảnh hưởng (mã): D-067, D-078, D-100, VK-63.
