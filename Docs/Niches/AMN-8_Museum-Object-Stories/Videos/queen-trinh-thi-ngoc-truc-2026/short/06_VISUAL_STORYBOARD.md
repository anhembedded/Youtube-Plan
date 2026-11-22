# 06 — Bảng Phân cảnh Thị giác (Visual Storyboard)

<!-- SCHEMA: VISUAL_STORYBOARD_V2 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG_ROLE, NICHE_NAME, DATE, STATUS -->
- **Video:** Tượng Hoàng hậu Trịnh Thị Ngọc Trúc (Queen Trịnh Thị Ngọc Trúc) (`queen-trinh-thi-ngoc-truc-2026`)
- **Định dạng:** Bản ngắn Shorts/Reels (9:16) <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Ngôn ngữ nguồn (Source Language):** Ngôn ngữ chuẩn của video (xem TRACKING.md) <!-- ENUM: "Tiếng Anh", "Tiếng Việt" theo D-127 -->
- **Ngách:** AMN-8_Museum-Object-Stories
- **Ngày lập:** 2026-11-22 <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-6` (sau khi đạt sẽ chuyển sang Hội đồng 5 vai `QG-7` trước khi trình 🔴 **HUMAN GATE 2**)
- **Trạng thái:** 🟡 Draft <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-6)" -->

---

## 1. Nguyên tắc Thị giác Đạo diễn (Visual Directing Principles)

1. **Không hạn chế tư duy đạo diễn:** Đạo diễn toàn quyền thiết kế cú máy, ẩn dụ và bố cục tối ưu nhất; cột tư liệu nguồn cho phép ghi rõ là tư liệu có sẵn (`[Asset có sẵn: ...]`) hoặc yêu cầu quy chuẩn tư liệu cần săn lùng/sản xuất mới (`[Asset Spec mới: ...]`). Khâu sản xuất kỹ thuật chịu trách nhiệm hiện thực hóa.
2. **Hình ảnh không đơn thuần minh họa lời kể:** Tuyệt đối tránh việc lời đọc nhắc đến chi tiết nào thì chỉ chiếu cứng chi tiết đó; hình ảnh phải mang tầng nghĩa bổ trợ độc lập (Contextual Counterpoint hoặc Visual Metaphor).
3. **Cú máy & Nhịp dựng:** Không để một hình ảnh đứng yên quá 3–4 giây mà không có chuyển động máy (Pan, Tilt, Push-in) hoặc biến chuyển ánh sáng.
4. **Phân loại Tính toàn vẹn Tư liệu (T1–T7) `[RED-04]`:**
   - `[T1-ARCHIVE]`: Tư liệu lưu trữ gốc của đúng sự kiện/nhân vật.
   - `[T2-ILLUSTRATIVE]`: Tư liệu lưu trữ cùng thời kỳ minh họa bối cảnh (phải có chú thích).
   - `[T3-RESTORED]`: Tư liệu phục chế/tô màu/AI upscale (phải giữ tính chân thực, ghi rõ "Phục chế").
   - `[T4-EXPLANATORY]`: Đồ họa, bản đồ, diễn giải dữ liệu lịch sử.
   - `[T5-RECONSTRUCTION]`: Hoạt họa 2D/3D tái dựng cơ chế/đường đi tàu/máy bay.
   - `[T6-CONTEMPORARY]`: Cảnh quay hiện trường ngày nay (phải chú thích "Hiện trường ngày nay").
   - `[T7-AI-SYNTH-PROHIBITED]`: CẤM TUYỆT ĐỐI dùng AI tạo ảnh giả dạng ảnh tư liệu lịch sử.
5. **Vùng an toàn giao diện (Vertical Safe Zone):** Với định dạng 9:16 (Shorts / Reels), mọi điểm tập trung thị giác (Focal Point) và chữ đồ họa phải nằm trong vùng an toàn, cách mép trên 15% và cách mép dưới 20% (tránh vùng hiển thị tiêu đề và nút tương tác của nền tảng).
6. **Hành động sau câu chuyện:** [Theo lựa chọn của đạo diễn: CTA hoặc chủ ý không CTA; chữ/giọng, vị trí, độ dài dự kiến, âm thanh, vùng an toàn và phần tử tương tác cần thêm khi đăng.]

---

## 2. Bảng Phân cảnh Chi tiết 10 Trường (Shot-by-Shot Table)

<!-- REQUIRED: SHOT_TABLE_10_FIELDS -->
<!-- FIELD_SCHEMA: Shot_ID, Beat_Match, Duration_Window, Framing, Visual_Description, Visual_Metaphor, Camera_Motion, Asset_Source_And_Class, Lighting_Palette, Transition_And_SafeZone -->

| Shot # | Khớp Beat | Thời lượng | Cỡ cảnh & Cú máy | Mô tả Hình ảnh | Ẩn dụ Thị giác | Chuyển động (Camera Motion) | Tư liệu nguồn & Phân loại (`T1`–`T6`) | Không khí Ánh sáng / Màu sắc | Chuyển cảnh & Safe Zone 9:16 |
| :---: | :---: | :---: | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`S01`** | B01 | 0:00 - 0:06 | Extreme Close-Up (ECU) | Đặc tả góc bản đồ chiến dịch 1965 đã ố vàng, nét bút chì khoanh thung lũng | Bí mật lịch sử được đánh thức | Slow Push-in vào tọa độ trung tâm | `../assets/images/IMG_01_map_1965.jpg` `[T1-ARCHIVE]` | Ánh sáng vàng ấm, bụi giấy bay khẽ | Cut trực diện (Safe Zone tâm giữa) |
| **`S02`** | B01 | 0:06 - 0:15 | Medium Close-Up (MCU) | Trực thăng UH-1 Huey bay sát ngọn cây nhiệt đới | Cỗ máy chiến tranh hiện đại thâm nhập tự nhiên | Slow Tilt theo hướng trực thăng lướt qua | `../assets/images/IMG_02_huey_flight.jpg` `[T1-ARCHIVE]` | Gam màu xanh rêu - đất bazan gắt | Dissolve nhẹ 0.5s |
| **`S03`** | B02 | 0:15 - 0:30 | Wide Shot (WS) | Bản đồ đồ họa 3D thung lũng Ia Drang và dãy Chu Pông sừng sững | Cái bẫy địa hình cô lập | Slow Pan ngang theo hướng bãi đáp X-Ray | `[Asset Spec mới: Bản đồ địa hình 3D Ia Drang]` `[T4-EXPLANATORY]` | Gam màu xám tro lạnh, tương phản cao | Cut theo nhịp trống |
| **`S04`** | B02 | 0:30 - 0:45 | Close-Up (CU) | Chân dung đối chiếu hai vị chỉ huy thời điểm năm 1965 | Cuộc đấu trí chiến lược | Subtle Zoom out mở rộng khung nhìn | `../assets/images/IMG_04_commanders.jpg` `[T1-ARCHIVE]` | Đen trắng nguyên bản, ánh sáng phân cực | Giữ điểm nhìn 9:16 ở 1/3 trên |

---

## 2b. Phương án cho shot mở đầu và shot cao trào (`RULE-06-ALTERNATIVES`)

<!-- REQUIRED: ALTERNATIVES_TABLE. Mỗi shot mở đầu và shot cao trào có ít nhất hai cách xử lý hình thật sự khác nhau (khác ý hình, không chỉ đổi khung); đánh dấu "Khuyến nghị" ở đúng một phương án mỗi shot. Trang xem duyệt HTML hiển thị bảng này trong thẻ của shot để Owner chọn. -->

| Shot | Phương án | Mô tả | Đánh đổi | Khuyến nghị |
| :--- | :--- | :--- | :--- | :--- |
| `S01` | A | [ý hình thứ nhất] | [ưu và nhược] | [Khuyến nghị] |
| `S01` | B | [ý hình thứ hai, khác thật sự] | [ưu và nhược] | |

---

## 3. Bản vẽ Phác thảo Phân cảnh (Storyboard Sketches / Mockups)

<!-- REQUIRED: SKETCH_FILES_LIST -->
Các khung hình mẫu, sơ đồ đồ họa dữ liệu hoặc bố cục thị giác quan trọng được lưu tại thư mục: `storyboard/`
- `storyboard/shot_01_map_composition.png`
- `storyboard/shot_03_3d_terrain_map.png`

---

## 4. Kiểm tra Trước cổng QG-6 (Evaluation Matrix)

<!-- REQUIRED: STORYBOARD_EVALUATION_CHECKLIST -->
- [ ] `[QG6-CRIT-1]` Storyboard defines all 10 fields for 100% of shots without generic placeholders.
- [ ] `[QG6-CRIT-2]` Every visual asset categorized into T1–T6 classes; zero violations of `[RED-04]` (`T7-AI-SYNTH-PROHIBITED`).
- [ ] `[QG6-CRIT-3]` Any hold longer than 4.0 seconds has a stated purpose (camera move, light change, or a deliberate reading hold).
- [ ] `[QG6-CRIT-4]` Sound design specifies 4 distinct acoustic layers and targets −14 LUFS mastering.
- [ ] `[QG6-CRIT-5]` Strategic silences are specified and placed per Blueprint Module 5; a silence without a room tone is marked deliberate.
- [ ] `[QG6-CRIT-6]` Two genuinely different treatments shown for the opening and the climax shots with the recommended one marked, and the difference from the last two videos stated.

- [ ] `[QG6-CRIT-9]` Với phim dài AMN-13, ghi kết quả tìm hoặc thay tư liệu, đường dẫn đoạn storyboard chạy có giọng, timecode và kết luận kiểm nhịp theo WORKFLOW_06.
- [ ] `[QG6-CRIT-10]` Với phim dài AMN-13, mở thử file nguồn và file hình/phim đã chọn trong thư mục video. Gắn đường dẫn, mã nguồn và tình trạng quyền vào shot, hoặc ghi file thay thế đã chọn.
