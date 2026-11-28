# Tầng 0D — Quy chuẩn Phong cách Thị giác & Âm thanh (Niche Style Guide)

- **Mã ngách:** `AMN-14`
- **Tên làm việc / Tên kênh đề xuất:** *Everything Explained* / `ConMeoBietBoi` *(phong cách người dẫn: kỹ sư phần mềm nhúng chơi guitar, [Q-035](../../../README.md#5-open-question-register))*
- **Ngày ban hành:** 2026-11-26 *(Bản nháp Tầng 0; bảng màu và nhận diện chính thức chỉ khóa vào `Channel/` sau khi qua Gate 2)*

---

## 1. Định hướng Thị giác Cốt lõi (Visual Identity — Draft)

Vì `AMN-14` giải thích cơ chế của các sự kiện và hệ thống hiện đại mà không dùng lại clip báo chí (`Clarify C1`, `[RED-04]`), **đồ họa giải thích cơ chế tự dựng là xương sống thị giác** của kênh:
- **Kiến trúc đồ họa:** Sơ đồ hệ thống, chuỗi nhân quả, luồng dữ liệu, mô hình vật lý và biểu đồ dựng trên nền tối dễ đọc trên điện thoại, kết hợp engine đồ họa động `HTML5 + SVG + GSAP` ghép vào `vidkit` ([D-155](../../../Decisions/D-155_pro007-html5-svg-gsap-playwright-motion-overlay.md)).
- **Phân tách ảnh minh họa và bằng chứng:** Mọi sơ đồ/mô phỏng cơ chế phải mang tính trừu tượng hoặc sơ đồ hóa rõ ràng, tuyệt đối không gắn nhãn hoặc tạo cảm giác đây là ảnh chụp hiện trường thật (`[RED-04]`).
- **Tỷ lệ khung hình ([D-157](../../../Decisions/D-157_open-amn14-everything-explained-discover.md), [D-170](../../../Decisions/D-170_amn14-two-mode-editorial-and-know-understand-apply-clusters.md)):**
  - Trục chính: `16:9` (`1920×1080`), thời lượng tự nhiên theo chiều sâu cơ chế & bằng chứng ([D-163](../../../Decisions/D-163_remove-long-form-duration-cap-natural-runtime.md)).
  - Định dạng phân phối ngắn: `9:16` (`1080×1920`), 1–3 phút (có thể cắt/chuyển thể từ bất kỳ cấp kiến thức nào, giữ vùng an toàn: chữ và chi tiết chính cách mép trên 15% và mép dưới 20%).

---

## 2. Định hướng Chủ thể & Âm thanh (Audio & Creator Presence — Chốt Hybrid tại `Q-035`)

- **Giọng đọc & ngôn ngữ:** Tiếng Việt (`Domestic-VN`), giọng thật của owner (`D-045` / [Q-035](../../../README.md#5-open-question-register)); thuật ngữ chuyên ngành giữ nguyên tiếng Anh khi phổ biến trong giới kỹ thuật nhưng phải giải thích ngắn ngay trước hoặc ngay lúc xuất hiện lần đầu (`00_PROJECT_CONSTITUTION.md` §2).
- **Chủ thể trung tâm & Lộ mặt Hybrid (`Q-035`, ngoại lệ `Q-009` cho `AMN-14`):** Chủ yếu giọng thật của owner + sơ đồ động `70–80%` thời lượng; kết hợp quay mặt ngắn hoặc cận cảnh bàn tay + đạo cụ thật (vi mạch, đồng hồ đo, đàn guitar khi giải thích sóng/tín hiệu) ở phần mở/chốt và các điểm chuyển cảnh để tạo dấu ấn người thật mà không làm quá tải phần phân bổ bền vững cho `AMN-14` trong tổng quỹ `35 giờ/tuần` toàn bộ các kênh (`C3`, [D-170](../../../Decisions/D-170_amn14-two-mode-editorial-and-know-understand-apply-clusters.md)).
- **Mỏ neo nhận diện cho tên `ConMeoBietBoi`:** Vì tên kênh mang tính chơi chữ không tự mô tả lĩnh vực, banner kênh, câu giới thiệu 3 giây đầu và tiêu đề tập phải nêu rõ lời hứa cơ chế/kỹ thuật để tránh nhầm sang kênh thú cưng hoặc vlog giải trí.
- **Nhịp dẫn & Tông kể ([SRC-482](../../../README.md#7-source-register)):** Tự nhiên, tò mò và hào hứng khám phá cùng người xem (*"mở hộp đen ra xem bên trong chạy gì"*), **tránh giọng đọc giảng bài học thuật**; ưu tiên câu ngắn dễ nghe khi chuyển bước nhân quả, có khoảng nghỉ 0,5–1,0 giây sau mỗi mắt xích cơ chế để khán giả kịp "à!" lên hiểu ý.
- **Nhạc nền & Tiếng động:** Theo chuẩn chung toàn dự án ([D-135](../../../Decisions/D-135_all-channels-music-and-sfx-standard-levels.md), [D-138](../../../Decisions/D-138_all-channels-music-range-12-to-26.md)); nhạc nền không lấn giọng giải thích và không dùng nhịp điệu kịch tính giả tạo.
