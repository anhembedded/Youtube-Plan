# 03 — Bản Thiết kế Đạo diễn (Director Blueprint)

<!-- SCHEMA: DIRECTORS_BLUEPRINT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** When Weekend Plans Fall Through (`pilot01-weekend-plans`)
- **Định dạng:** Bản ngắn 9:16 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Đạo diễn (`ACTIVE_DIRECTING_PROFILE`):** `Profile A: Short 9:16`
- **Ngách:** AMN-15_English-Learning-System
- **Ngày lập:** 2026-12-03 <!-- FORMAT: YYYY-MM-DD -->
- **Phiên bản:** v1.1 · 2026-12-15
- **Cổng chất lượng:** `QG-3` / 🔴 `HG-1`
- **Trạng thái:** 🟢 Owner đã duyệt (HG-1)

## 1. Tuyên ngôn Đạo diễn & Tính khả thi

**Plot twists. Punchlines. English.** Một lần hụt kèo ở bước xỏ giày cuối biến thành một trò mặc cả giữa hai người bạn. Gemma tự đặt quy tắc một croissant cho mỗi chiếc đã xỏ rồi tận dụng chính quy tắc ấy. Cap hiểu trò đùa và cập nhật lịch một cách nghiêm túc. Cú chốt có lý do để xem ngay cả khi khán giả đã biết hai cụm tiếng Anh.

- **Phạm vi giữ lại:** 17:55 tối thứ Sáu, công việc bất ngờ của Cap, hẹn lại thứ Bảy 10 giờ, 28 giây dự kiến trong khung 9:16. Khán giả hiểu trọn câu chuyện trong Short theo AX-6. Tiếng Anh hội thoại tự nhiên, không có lời dẫn tiếng Việt.
- **Thay đổi cần duyệt:** hook một chiếc giày đang mang, thông báo cuộc gọi video đến lúc 17:55, cú lật một thành hai giày và một thành hai croissant, cùng hướng tạo master dọc/reaction mới.
- **Nguồn:** [Editorial Direction](../01_EDITORIAL_DIRECTION.md), [Source Dossier](../02_SOURCE_DOSSIER.md) và [Hiến chương](../../../rules/00_PROJECT_CONSTITUTION.md). [Architecture v1.2](04_STORY_ARCHITECTURE.md) là phương án Owner gửi để cụ thể hóa phạm vi tái duyệt, đã được kiểm lại QG-4.

## 2. Trục Nội dung & Điểm tựa

| Trục | Cách thực hiện | Bằng chứng |
| :--- | :--- | :--- |
| Entertainment attracts | Suýt ra cửa rồi bị hụt kèo. Chiếc giày thứ hai đặt ra câu hỏi bằng hình và quay lại ở cú chốt. | Tình huống hư cấu của tập. |
| Characters retain | Gemma biến thất vọng thành trò đùa và chủ động nâng mức. Cap xử lý lịch trước, bắt trò bằng hành động nhỏ và deadpan. | [Gemma](../../../Channel/characters/gemma/profile.json), [Cap](../../../Channel/characters/cap/profile.json), [Character Bible](../../../Channel/Zodiac-Universe_Character-Bible.md). |
| English delivers lasting value | CK-03 gắn với việc gấp phát sinh. CK-04 đi cùng lịch có giờ hẹn thay thế và lời nhận hẹn. | `F-03`, `F-01`, `I-01`, `SF-02`. |

**`[HUM-SCHEMA]`:** Gemma và Cap là hai nhân vật hư cấu đã có canon, tương tác như bạn bè. Giữ giọng `Jessica + Mark` theo cấu hình hiện hành.

## 3. Sáu Module Đạo diễn

### Module 1 — Hướng Sáng tạo, Narrative Engine & Lời hứa Người xem

Mở ngay lúc Gemma sắp xỏ chiếc giày cuối. Cuộc gọi báo sự cố làm ngắt đà ra cửa và cho hai người đủ khả năng nhìn thấy nhau trong nửa sau. Sau khi đề nghị giờ mới, Gemma biến việc đã ăn diện thành một yêu cầu vui. Cap ghi nhận một chiếc qua lịch. Việc Gemma xỏ nốt chiếc thứ hai sau khi tối thứ Sáu đã hủy là cú lật. Cap cập nhật hai croissant và Gemma xác nhận giờ hẹn đã có.

### Module 2 — Trải nghiệm, Packaging-to-Opening Bridge & Nhịp

Giữ tiêu đề hiện hành *Can We Take a Rain Check? (Real English)* làm ứng viên cho lượt duyệt này. Nội dung đáp lời hứa ngay khi kế hoạch vỡ, rồi thêm một cú kết thuộc về hai nhân vật. Kết trong tối thứ Sáu. Phần điều hướng sang tập dài, nếu có, thuộc gói đăng và nằm ngoài cú chốt.

### Module 3 — Trình tự Thông tin, Khả năng hiểu & Tiến triển

| Chặng | Điều người xem theo được | Tín hiệu hỗ trợ |
| :--- | :--- | :--- |
| Hụt kèo | Công việc bất ngờ khiến Cap chưa rời đi được. | Đồng hồ, cuộc gọi đến và công việc đang dang dở. `F-03`. |
| Hẹn lại | Lịch thứ Sáu được đổi sang thứ Bảy 10 giờ. Hai người vẫn muốn gặp. | Cùng một lịch đổi mốc. `F-01`, `I-01`, `SF-02`. |
| Mặc cả và chốt | Số bánh tăng vì Gemma xỏ thêm giày. Giờ hẹn giữ nguyên và cô đã nhận lời. | Trạng thái giày, số bánh và xác nhận lịch. Xem tắt tiếng vẫn đọc được cú chốt sau khi quy tắc đã được thiết lập. |

### Module 4 — Bản sắc Hình ảnh, Tư liệu & Visual Payoff

ZUP-01 v2.0 và cinematic comic tĩnh. Giữ nhận diện, trang phục và dấu sao má của Gemma. Ưu tiên master dọc ở cửa, đường nhìn qua cuộc gọi, reaction và lịch đọc được ở cỡ điện thoại. Cap phải có góc nhìn hợp lý để thấy cả hai trạng thái giày. Giờ hẹn và số bánh tách nhau trên lịch. `VA-02` là ứng viên cho bối cảnh hoặc Cap nếu đạt crop và diễn xuất. Master, reaction và graphic mới cần đăng ký theo quy trình tài sản. Dùng static cut và pose rõ, không có skeletal animation.

### Module 5 — Bản sắc Âm thanh & Trải nghiệm Nghe

Phân biệt báo cuộc gọi, lời thoại và nhịp tĩnh của phản ứng. Cap nói gọn, tự nhiên và tiết chế. Gemma chuyển từ khựng sang tinh nghịch. Đoạn xỏ nốt giày đến xác nhận lịch giữ không thoại. Cho phép Foley nhẹ khi đã xác minh nguồn. `VA-04` phải khóa đúng tệp dùng cho Short trước HG-2. Animatic có thể dùng khoảng lặng để kiểm nhịp trong lúc chờ.

### Module 6 — Góc nhìn Biên tập, Tiếp cận & Storytelling Fuel

Gắn CK-03 với nguyên nhân thể hiện trên hình. Dùng lịch thứ Bảy 10 giờ để tránh hiểu CK-04 là từ chối hẳn. Giữ quy tắc một bánh mỗi giày đủ rõ để cú lật đọc được bằng hình. Phương án cũ kết ở nhẹ nhõm hoặc nhận một món bánh. Phương án mới cho Gemma một quyết định bất ngờ và cho Cap một phản ứng đúng tính cách, đổi lại cần kiểm continuity cuộc gọi và khả năng đọc số bánh trong 9:16.

## 4. QG-3 & 🔴 HG-1

| Mã | Đối chiếu trước khi trình Owner |
| :--- | :--- |
| `QG3-CRIT-1` | Hai cụm từ nằm trong dossier. Plate và Foley mới có phạm vi và điều kiện kiểm. Bản này ở cấp đạo diễn. |
| `QG3-CRIT-2` | Hook 17:55 gắn trực tiếp với hẹn lại và lời hứa tiêu đề. Định vị theo Hiến chương AMN-15. |
| `QG3-CRIT-3` | Giải trí nhờ hai nhân vật và tình huống. Ý nghĩa học do ngữ cảnh. Diễn xuất dùng canon. |
| `QG3-CRIT-4` | Bảo vệ CK-03/04 và đoạn payoff không thoại. Âm thanh chưa khóa là phụ thuộc trước HG-2. |
| `QG3-CRIT-5` | Lịch mới và xác nhận đóng mạch. Kiểm khả năng đọc số giày, bánh và giờ trong animatic. |
| `QG3-CRIT-6` | So sánh lựa chọn trong Module 6 và Architecture v1.2. |
| `QG3-CRIT-7` | Cú chốt có chuyển trạng thái bằng hình và khoảng đọc. Độ rõ, hài và hiểu nghĩa cần kiểm trên bản thử. |
| `QG3-CRIT-8` | Owner duyệt Blueprint v1.1 bằng lời “duyet” ngày 2026-12-15. |

### Khối Ký duyệt Cổng cứng 🔴 HG-1

- **Lịch sử:** Owner duyệt `Blueprint v1.0` ngày 2026-12-03, lời duyệt *“Duyet”*. Tiêu đề, cấu trúc và kết của phiên bản đó được ghi lại trong Git.
- **Bản đã duyệt ngày 2026-12-15:** `Blueprint v1.1`. `REVALIDATION_SCOPE`: Short EN, hook, cơ chế cuộc gọi, escalation một/hai giày, payoff một/hai bánh và hướng plate dọc. Tiêu đề hiện hành, CK-03/04 và phạm vi bạn bè được giữ. Long và các nhánh khác ngoài phạm vi.
- **Sau HG-1:** QG-4 đã đối chiếu [Architecture v1.2](04_STORY_ARCHITECTURE.md). [Tầng 5](en/05_SCRIPT.md) đã có bản chữ, chờ kiểm giọng trước khi đóng QG-5.
