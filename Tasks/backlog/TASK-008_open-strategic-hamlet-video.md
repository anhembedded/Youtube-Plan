# TASK-008 — Mở hồ sơ video Ấp Chiến lược của AMN-13

**Status:** 🟡 In progress
**Priority:** P2
**Board:** Tập 1 đã viết lại storyboard cả tập; chờ dựng đoạn giữa để review.
**Source:** Owner giao mở video kế tiếp từ thư mục ý tưởng Ấp Chiến lược ngày 2026-11-22.
**Risk:** 🟢 — Dễ nhầm ba ý tưởng tập phim với ba dự án đã được khởi động.
**Size:** S — Khởi tạo một hồ sơ và định hướng biên tập sơ bộ.
**Gate:** De-risk
**Depends on:** [D-141](../../Docs/Decisions/D-141_three-process-8-layer-documentary-system.md), [D-142](../../Docs/Decisions/D-142_amn13-two-content-axes-military-and-human-stories.md).

## 1. Context and problem

Ý tưởng của owner đặt ra ba câu hỏi về cùng một chương trình. Yêu cầu lần này là mở video kế tiếp mang tên *The Strategic Hamlet Program*.

| ID | Vấn đề | Nguyên nhân | Liên hệ |
| :--- | :--- | :--- | :--- |
| PRB-1 | Ý tưởng tập 1 chưa có điểm bắt đầu trong kế hoạch video. | Ba đề xuất dùng chung tài liệu đầu vào. | O4, A25 |

## 2. Evaluation criteria

| ID | Tiêu chí | Cách kiểm | Xử lý |
| :--- | :--- | :--- | :--- |
| CR-1 | Ba tập có hồ sơ riêng và ranh giới nội dung rõ. | Ba mục trong chỉ mục dẫn đến hồ sơ tương ứng, mỗi tập có mục tiêu 8–10 phút. | PRB-1 |
| CR-2 | Có điểm tiếp tục cho công việc xác minh. | Theo dõi được trạng thái biên tập và các nguồn cần đọc ở bước tiếp theo. | PRB-1 |

## 3. Acceptance criteria

- [x] 1. Chỉ mục AMN-13 dẫn tới ba hồ sơ theo D-141. Mục 0 của tập 1 ghi câu hỏi, ranh giới và thời lượng mục tiêu 8–10 phút cho mỗi tập (O4).
- [x] 2. Hồ sơ theo dõi và danh mục nguồn của ngách ghi các đầu mối Việt–Mỹ cùng phần chứng cứ và hình ảnh còn phải kiểm (A25, R-34).

- [x] 3. Owner duyệt câu hỏi trọng tâm và điểm neo của [Tầng 1](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/strategic-hamlet-program-1962-1963/01_EDITORIAL_DIRECTION.md) trước khi làm tiếp (O4, AC5).

- [x] 4. Owner duyệt hồ sơ bằng chứng để mở Tầng 3 với phương án hình dựa trên đồ họa của kênh (A25, R-34).
- [x] 5. Owner giao chốt hướng đạo diễn bản dài tại HG-1 (O4, AC5).
- [x] 6. Owner báo cấu trúc Tầng 4 đạt (O4, AC5).
- [x] 7. Owner đọc và review kịch bản tiếng Anh cùng kế hoạch giọng ở Tầng 5 (O4, AC5).

## 4. Approach

Giữ hồ sơ tập 1 theo D-141 và ghi định hướng chung ở mục 0. Mở thư mục riêng cho tập 2 và 3 theo đề nghị của owner. Sau khi Tầng 1 tập 1 được duyệt, đối chiếu nguồn và ghi mức chắc chắn trong hồ sơ Tầng 2. Hai tập sau có đề bài riêng để phát triển khi bắt đầu.

## 5. Output

| Nơi lưu | Thay đổi |
| :--- | :--- |
| AMN-13 / Videos | Hồ sơ tập 1, thiết kế đạo diễn và cấu trúc bản dài, thư mục tập 2 và 3, chỉ mục series. |
| Tasks / Board | Kết quả mở hồ sơ. |

## 6. Verification

Kiểm cây thư mục và đường dẫn trong chỉ mục cho tiêu chí 1. Đọc định hướng, bảng theo dõi và sổ nguồn để kiểm tiêu chí 2. Chạy bộ kiểm tài liệu.

## Resume

- **Last verified (2026-11-22):**
  1. Hoàn tất dựng lại toàn tập `VP-014_en` (1080p, 30 fps, `502.73 s` / `8:22.73`) bỏ hoàn toàn slide tĩnh nền đen, bỏ bố cục 2 cột thừa và không dùng hình AI; thay bằng 16 clip màu gốc `NARA NAID 28773/28774` (`Unrestricted`, `< 13 MiB/tệp`), hộp kính tối mờ `FX-07` nổi trực tiếp trên tư liệu/bản đồ, và 4 bản đồ động chuẩn `CH-12` (`descend_from` / `push`, `tracks`, `zones`, đọc hiểu ngay khi tắt tiếng).
  2. Tách `.srt` xuất kèm thành `build/strategic-hamlet-program-1962-1963_CC_youtube.srt` để trình phát chỉ hiển thị một lớp phụ đề cháy cứng duy nhất; nâng cấp nhạc nền đủ 5 chặng xuyên suốt (`BGM-08` mở `13 dB` ở SC-1..4, `BGM-19` take 1 `13 dB` ở SC-5..8, `BGM-19b` take 3 `12 dB` ở SC-9..11, `BGM-09` `13 dB` ở SC-13..17, `BGM-11` `12 dB` ở SC-19), đo **`−14.6 LUFS` / `−1.3 dBTP`**, **0 FLAG**.
  3. Chạy `vidkit video-make --quality final --workers 8` và remux nhạc 5 chặng cho tệp `produce/VP-014_en/build/strategic-hamlet-program-1962-1963.mp4` (`206,086,086` bytes, `sha256_12: 17fe950e7f32`, `502.70 s` / `15.077` frames) đạt **0 FLAG** (`AU-1/2/4/5`, `VI-1/2/3`, `MO-0` đều PASS). Tối ưu worker đo được trên máy 12 CPU là `--workers 8` (`420.5 s` / `35.8 fps`).
  4. Cập nhật quy chuẩn bản đồ `CH-12` (tự hiểu khi tắt tiếng + có animation) trong `Channel/Editorial-and-Trust.md`, `Channel/README.md`, `rules/03_STYLE_GUIDE.md`, `WORKFLOW_06` và `write-storyboard/SKILL.md`, đồng thời tạo 3 proposal màn hình mở tập điện ảnh dùng chung (`A / B / C`) chờ Owner chọn.
- **Unchecked:** Owner chọn mẫu Title Screen mở tập (`A / B / C`) để đóng gói thành screen dùng chung trong `vidkit` và cập nhật riêng `SC-3`; kiểm âm thanh 5 chặng BGM + bản dựng trên điện thoại thật; chốt quyền `VA-06..10` và ký `HG-3`.
- **Blocker:** Chờ Nathan (Owner) chọn mẫu Title Screen (`A / B / C`), nghe thử nhạc nền mới và quyết định quyền ảnh `VA-06..10` tại `HG-3`.
- **Next action:** Sau khi Nathan chọn Title Screen (`A / B / C`), cài screen dùng chung vào `tools/vidkit/`, xuất thử riêng `SC-3` bằng `video-scene` để duyệt, rồi ghép và hoàn tất `HG-3`.
