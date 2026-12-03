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
  1. Đóng gói hai thành phần dùng chung riêng cho ngách `AMN-13` trong `tools/vidkit/`: màn hình mở tập điện ảnh `editorial-title` (`EditorialTitle`, **Proposal B**: letterbox `2.39:1` + viền đồng mảnh + chữ serif căn giữa + `SFX-12` `hit_low`) và `card_style: "editorial"` (`EditorialCardPainter`: nền chữ nhật tối mờ không viền, vạch đồng `2px` trên đầu). Toàn bộ `unit` (283/283), `module` (605/605) và `integration` (43/43) của `vidkit` đều PASS (`regression` có 16 test so sánh byte-exact golden cũ của `LabelCardStyle` bị lệch font/OS, không liên quan `editorial`).
  2. Hạ `SFX-25` về `-36 dB` (hết tiếng xì nền) và `AMB-FIELD` về `-24 dB`, chèn 4 giây im lặng voice + lia cam cuối `SC-1` (`10.84–14.84 s`) trước khi vào `SC-3`, ép `fit: "contain"` cho 100% `footage-clip` ở mọi cảnh (kể cả `SC-7` & `SC-8`, giữ tỷ lệ gốc 4:3 / ~3:4, không crop), và chạy lại `vidkit video-make --quality final` (mặc định 4 core) cho `VP-014_en` (`15.202` frames, `506.73 s`, `203,354,599` bytes, `sha256_12: 7d72e0c72aa2`) với 5 chặng BGM đồng nhất **`below_db: 6`**.
  3. Kiểm tra 100% 43 contact sheet từng giây (`0.0s..506.0s`) và chỉ số tự động đạt **`0` FLAG**: `AU-1` `−14.7 LUFS` PASS, `AU-2` `−1.6 dBTP` PASS, `AU-3` `3.5 LU`, `AU-4` PASS (`none`), `AU-5` PASS (`0.00 s`), `VI-1` PASS (`none`), `VI-2` PASS (`none`), `VI-3` PASS (`swings=47, windows=none`), `MO-0` PASS (`15202`), `MO-10` REVIEW duy nhất ở `497 s, 9 s` (màn hình kết không lời). Đã tách phụ đề rời thành `build/strategic-hamlet-program-1962-1963_CC_youtube.srt`.
  4. **Hậu kiểm Tập 1 (`2026-11-23`):** Khóa quy chuẩn thành kiểm tra tự động trong `vidkit` (`VK-84`: `FootageFitRule` / `LINT-FOOTAGE-FIT` cho `footage-clip`, `LINT-SFX-CEILING` cho `SFX-25`/`AMB-FIELD`), đồng bộ `pack.json` `AMN-13`, nâng cấp quy trình kiểm chứng nguồn, dựng thử và chuẩn bị đăng tải (`prepublish.py` `PP-14`/`PP-15`), hoàn thiện `Publish-Pack.md` (Pinned Comment `D-053` + bảng YouTube Studio) và vượt qua review độc lập trước khi push `main`.
- **Unchecked:** Owner tải MP4 và 3 mẫu thumbnail A/B/C (`photo-set/thumbnail_1..3.jpg` & `thumbnail_16x9.jpg`) lên YouTube ở chế độ Private để kiểm bản quyền Studio, rồi chuyển Public và báo link + thời gian thực hiện để ghi `Results.md`.
- **Blocker:** Không còn blocker kỹ thuật hay bản quyền — `HG-3` đã được Nathan phê duyệt ngày 2026-11-22 (đã xác nhận nghe điện thoại OK và duyệt dùng `VA-06..10`), và đã xuất đủ 3 mẫu thumbnail tiếng Anh chuẩn đối chiếu YouTube thực tế + tập trước.
- **Next action:** Nathan tải `produce/VP-014_en/build/strategic-hamlet-program-1962-1963.mp4` (`sha256_12: 7d72e0c72aa2`) cùng bộ 3 thumbnail A/B/C trong [Publish-Pack.md](../../Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/strategic-hamlet-program-1962-1963/long/en/publish/Publish-Pack.md) lên YouTube Private, kiểm tra bản quyền & điện thoại rồi đặt Public, sau đó báo link & ngày giờ đăng để ghi nhận kết quả (đọc số liệu sau 7 ngày).
