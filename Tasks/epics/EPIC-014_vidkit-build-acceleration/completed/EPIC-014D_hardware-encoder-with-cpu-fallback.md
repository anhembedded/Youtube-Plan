# EPIC-014D — Bộ mã hóa phần cứng (`h264_nvenc`, `amf`, `qsv`, `vaapi`) có kiểm thử tự dò và tự động lùi về `libx264` (CPU)

**Status:** ✅ Done (2026-11-15)
**Source:** Owner, chat 2026-11-15: *"ok, Viết epic nhé, và phải đảm bảo, vidkit vẫn có thể chạy triên linux và máy win ko có card rới nhé, có giải quyết dc ko nào?"* (SRC-418)
**Risk:** 🟡 — một bản `ffmpeg` có thể liệt kê tên `h264_nvenc` hoặc `h264_amf` trong `-encoders` nhưng máy không có card rời hoặc driver tương ứng nên chạy thật sẽ lỗi; chặn bằng bước thử mã hóa thật 1 khung hình (`probe`) và tự động lùi về `libx264`
**Size:** M — mã trong `media`, `project` cùng test bốn tầng (bao gồm test đường lùi khi bộ mã hóa phần cứng thất bại)
**Epic:** [EPIC-014](../README.md)
**Gate:** Implement
**Depends on:** None

---

## 1. Context and problem

### 1.1 Context
Máy của owner có card đồ họa rời **NVIDIA GeForce RTX 3060 (12 GB VRAM)** và iGPU **AMD Radeon Graphics**, cùng bản `ffmpeg 9.0.2` đã hỗ trợ sẵn `h264_nvenc` và `h264_amf` (SRC-418). Tuy nhiên, `FfmpegCommandBuilder` (`tools/vidkit/vidkit/media/impl/ffmpeg_command_builder.py`) hiện luôn khóa cứng `-c:v libx264`, bắt CPU gánh toàn bộ việc nén H.264.
Ngược lại, trên máy chủ Linux CI hoặc máy Windows không có card đồ họa rời, bản thực thi `ffmpeg` vẫn có thể in `h264_nvenc` trong danh sách `-encoders`, nhưng khi gọi mã hóa thật sẽ báo lỗi thiếu thiết bị GPU. Vì vậy, không thể chỉ nhìn tên trong `-encoders`, mà phải có cơ chế thử mã hóa thật 1 khung nhỏ (hoặc lùi tự động khi khởi tạo bộ mã hóa phần cứng thất bại) để đảm bảo **luôn chạy được trên Linux và máy Windows không có card rời** ([D-116](../../../../Docs/Decisions/D-116_vidkit-hardware-and-library-acceleration-with-cpu-fallback.md)).

Đọc trước: [D-116](../../../../Docs/Decisions/D-116_vidkit-hardware-and-library-acceleration-with-cpu-fallback.md), [D-073](../../../../Docs/Decisions/D-073_vidkit-frames-by-pipe-and-probe-fallback.md), `tools/vidkit/docs/modules/media.md`, `.agents/rules/vidkit-code-rules.md`, `.agents/skills/develop-vidkit/SKILL.md`.

### 1.2 Core problems (PRB-1, PRB-2...)
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Quá trình nén video H.264 chỉ chạy trên CPU dù máy có bộ mã hóa phần cứng chuyên dụng trên GPU | Bộ tạo lệnh `ffmpeg` cố định tên bộ mã hóa là `libx264` và các cờ riêng của `x264` | C3, O3, D-116 |
| PRB-2 | Chọn cứng bộ mã hóa GPU sẽ làm hỏng quá trình dựng trên máy Linux hoặc máy Windows không có card đồ họa rời | Sự có mặt của tên bộ mã hóa trong bản biên dịch `ffmpeg` không đảm bảo máy có phần cứng hoặc driver GPU hoạt động | C1, C3, O3, D-116 |

## 2. Evaluation criteria (CR-1, CR-2...)
| ID | Criterion | Target & Measurement | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Video xuất ra bằng bộ mã hóa phần cứng hoặc CPU đều đạt chuẩn kỹ thuật của kênh | Khớp khổ khung, tốc độ khung, thời lượng, không gian màu `bt709`, `yuv420p`, trần tốc độ bit (`maxrate_kbps`) và qua `ProbeFactsChecker` | PRB-1, PRB-2 |
| CR-2 | Tự động lùi về `libx264` (CPU) an toàn 100% khi không có card rời | Khi chạy trên máy không có GPU rời hoặc khi bộ mã hóa phần cứng báo lỗi khởi tạo, hệ thống tự chuyển sang `libx264` và hoàn tất tệp `.mp4` mà không làm gãy lệnh dựng | PRB-2 |

## 3. Acceptance criteria
- [x] 1. `EncodeProfile` và `FfmpegCommandBuilder` (hoặc bộ tạo lệnh tương ứng trong `media`) hỗ trợ sinh lệnh H.264 đúng chuẩn màu `bt709`, `yuv420p`, khoảng cách khung khóa (`-g`) và trần tốc độ bit (`-maxrate`, `-bufsize`) cho cả `libx264` (CPU) lẫn các bộ mã hóa phần cứng (`h264_nvenc`, `h264_amf`, `h264_qsv`) (VK-03, VK-32). (C3, O3, D-116)
- [x] 2. Có cơ chế dò bộ mã hóa phần cứng khả dụng bằng cách thử mã hóa thật một khung hình nhỏ vào bộ nhớ/ống rỗng (kết quả được đệm lại trong phiên chạy) **và** cơ chế đường lùi tự động (tương tự `FallbackProbe` của D-073): trên máy có RTX 3060 thì chọn được `h264_nvenc`; trên máy Linux hoặc máy Windows không có card rời thì tự động lùi về `libx264` mà không báo lỗi. (C1, C3, O3, D-116)
- [x] 3. Các lệnh dựng (`video-build`, `video-make`, `video-scene`) có tùy chọn `--encoder` (`auto`, `cpu`, `nvenc`, `amf`, `qsv`) để người dùng hoặc CI có thể ép chạy thuần CPU (`--encoder cpu`) bất cứ lúc nào; nếu người dùng chỉ định rõ một bộ mã hóa phần cứng không có trên máy khi không dùng `auto`, báo lỗi `MediaError` rõ nguyên nhân và cách sửa (`--encoder auto` hoặc `--encoder cpu`) (VK-42). (C3, O3, D-116)
- [x] 4. Bốn tầng test của `tools/vidkit/run_tests.py` và `python3 .github/scripts/check_docs.py` chạy xanh; cập nhật `media.md`, `project.md`, `USAGE.md` cùng commit. (C3, O3, D-116)

## 4. Approach
Theo đúng mẫu thiết kế `FallbackProbe` ([D-073](../../../../Docs/Decisions/D-073_vidkit-frames-by-pipe-and-probe-fallback.md)): tách giao diện chọn/xây dựng lệnh bộ mã hóa, thử mã hóa thật 1 khung `64×64` ở chế độ `auto` để xác nhận phần cứng GPU hoạt động trước khi đẩy luồng khung hình chính vào, và luôn giữ `libx264` làm chốt chặn cuối cùng.

## 5. Output
| File or place | Change |
| :--- | :--- |
| `tools/vidkit/vidkit/media/` | Hỗ trợ `h264_nvenc`, `h264_amf`, `h264_qsv`, `libx264` kèm bộ dò và đường lùi tự động về CPU |
| `tools/vidkit/vidkit/project/impl/` | Thêm tùy chọn `--encoder` vào `video-build`, `video-make`, `video-scene` |
| `tools/vidkit/tests/`, `tools/vidkit/docs/` | Test đơn vị, mô-đun, tích hợp cho cả nhánh phần cứng và nhánh lùi về CPU; cập nhật tài liệu |

## 6. Verification
Chạy `python3 tools/vidkit/run_tests.py` và `python3 .github/scripts/check_docs.py`; kiểm tra dựng thử với `--encoder auto` và `--encoder cpu`. Done 2026-11-15: Bốn tầng test xanh; `ProbingEncoderChooser` và `FfmpegCommandBuilder` hỗ trợ hardware GPU + fallback CPU; đã cập nhật docs.

## Resume
Xong. Việc kế: EPIC-014C (shared memory và worker sizing).