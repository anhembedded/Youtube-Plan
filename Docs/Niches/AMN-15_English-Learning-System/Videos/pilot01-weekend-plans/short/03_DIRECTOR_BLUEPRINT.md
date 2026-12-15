# 03 — Bản Thiết kế Đạo diễn (Director Blueprint)

<!-- SCHEMA: DIRECTORS_BLUEPRINT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** When Weekend Plans Fall Through (`pilot01-weekend-plans`)
- **Định dạng:** Bản ngắn 9:16 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Đạo diễn (`ACTIVE_DIRECTING_PROFILE`):** `Profile A: Short 9:16`
- **Ngách:** AMN-15_English-Learning-System
- **Ngày lập:** 2026-12-03 <!-- FORMAT: YYYY-MM-DD -->
- **Phiên bản:** v1.2 · 2026-12-15
- **Cổng chất lượng:** `QG-3` / 🔴 `HG-1`
- **Trạng thái:** 🟡 Chờ Owner duyệt (HG-1)

## 1. Tuyên ngôn Đạo diễn & Tính khả thi

**Plot twists. Punchlines. English.** Một lần hụt kèo ở bước xỏ giày cuối biến thành màn đối đáp giữa hai người bạn. Gemma nói quá về việc đã ra khỏi cửa. Cap nhận ra một chân vẫn ở trong nhà và bắt bẻ nhẹ. Gemma đáp tỉnh rồi nhận lịch mới. Cú chốt có lý do để xem ngay cả khi khán giả đã biết hai cụm tiếng Anh.

- **Phạm vi giữ lại:** 17:55 tối thứ Sáu, công việc bất ngờ của Cap, hẹn lại thứ Bảy 10 giờ, 28 giây dự kiến trong khung 9:16. Khán giả hiểu trọn câu chuyện trong Short theo AX-6. Tiếng Anh hội thoại tự nhiên, không có lời dẫn tiếng Việt.
- **Thay đổi cần duyệt:** hook một chiếc giày đang mang, thông báo cuộc gọi video đến lúc 17:55, cú bắt bẻ ở ngưỡng cửa, tầm nhìn của Cap qua điện thoại và payoff đối đáp có lời, cùng hướng tạo master dọc/reaction mới.
- **Nguồn:** [Editorial Direction](../01_EDITORIAL_DIRECTION.md), [Source Dossier](../02_SOURCE_DOSSIER.md) và [Hiến chương](../../../rules/00_PROJECT_CONSTITUTION.md). [Architecture v1.3](04_STORY_ARCHITECTURE.md) cụ thể hóa phạm vi tái duyệt theo [Script v1.2](en/05_SCRIPT.md) Owner gửi.

## 2. Trục Nội dung & Điểm tựa

| Trục | Cách thực hiện | Bằng chứng |
| :--- | :--- | :--- |
| Entertainment attracts | Suýt ra cửa rồi bị hụt kèo. Chiếc giày thứ hai đặt ra câu hỏi bằng hình và quay lại ở cú chốt. | Tình huống hư cấu của tập. |
| Characters retain | Gemma nói quá để đùa. Cap xử lý lịch trước rồi nhặt đúng chi tiết mâu thuẫn. Gemma giữ thể diện bằng một câu đáp tỉnh. | [Gemma](../../../Channel/characters/gemma/profile.json), [Cap](../../../Channel/characters/cap/profile.json), [Character Bible](../../../Channel/Zodiac-Universe_Character-Bible.md). |
| English delivers lasting value | CK-03 gắn với việc gấp phát sinh. CK-04 đi cùng lịch có giờ hẹn thay thế và lời nhận hẹn. | `F-03`, `F-01`, `I-01`, `SF-02`. |

**`[HUM-SCHEMA]`:** Gemma và Cap là hai nhân vật hư cấu đã có canon, tương tác như bạn bè. Giữ giọng `Jessica + Mark` theo cấu hình hiện hành.

## 3. Sáu Module Đạo diễn

### Module 1 — Hướng Sáng tạo, Narrative Engine & Lời hứa Người xem

Mở ngay lúc Gemma sắp xỏ chiếc giày cuối. Cuộc gọi báo sự cố làm ngắt đà ra cửa và cho hai người đủ khả năng nhìn thấy nhau trong nửa sau. Sau khi Cap đề nghị giờ mới, Gemma nói quá về mức độ sẵn sàng. Cô vô tình cho Cap thấy đủ để nhận ra tình thế ở ngưỡng cửa. Cap hỏi tỉnh, người xem mới thấy một chân ở ngoài, một chân ở trong. Gemma né lời bắt bẻ rồi xác nhận lịch.

### Module 2 — Trải nghiệm, Packaging-to-Opening Bridge & Nhịp

Giữ tiêu đề hiện hành *Can We Take a Rain Check? (Real English)* làm ứng viên cho lượt duyệt này. Nội dung đáp lời hứa ngay khi kế hoạch vỡ, rồi thêm một cú kết thuộc về hai nhân vật. Kết trong tối thứ Sáu. Phần điều hướng sang tập dài, nếu có, thuộc gói đăng và nằm ngoài cú chốt.

### Module 3 — Trình tự Thông tin, Khả năng hiểu & Tiến triển

| Chặng | Điều người xem theo được | Tín hiệu hỗ trợ |
| :--- | :--- | :--- |
| Hụt kèo | Công việc bất ngờ khiến Cap chưa rời đi được. | Đồng hồ, cuộc gọi đến và công việc đang dang dở. `F-03`. |
| Hẹn lại | Lịch thứ Sáu được đổi sang thứ Bảy 10 giờ. Hai người vẫn muốn gặp. | Cùng một lịch đổi mốc. `F-01`, `I-01`, `SF-02`. |
| Bắt bẻ và chốt | Gemma nói quá về việc đã ra khỏi cửa. Cap bắt được chi tiết. Cô đáp tỉnh và nhận lịch. | Góc nhìn của Cap, ngưỡng cửa và chân chưa mang giày, rồi xác nhận thứ Bảy 10 giờ. |

### Module 4 — Bản sắc Hình ảnh, Tư liệu & Visual Payoff

ZUP-01 v2.0 và cinematic comic tĩnh. Giữ nhận diện, trang phục và dấu sao má của Gemma. Ưu tiên master dọc ở cửa, đường nhìn qua cuộc gọi, reaction và lịch đọc được ở cỡ điện thoại. Cap phải thấy chân Gemma qua góc điện thoại trước khi người xem nhìn rõ ngưỡng cửa. Lịch giữ đề nghị thứ Bảy 10 giờ đến khi Gemma xác nhận. `VA-02` là ứng viên cho bối cảnh hoặc Cap nếu đạt crop và diễn xuất. Master, reaction và graphic mới cần đăng ký theo quy trình tài sản. Dùng static cut và pose rõ, không có skeletal animation.

### Module 5 — Bản sắc Âm thanh & Trải nghiệm Nghe

Phân biệt báo cuộc gọi, lời thoại và nhịp tĩnh của phản ứng. Cap nói gọn, tự nhiên và tiết chế. Gemma chuyển từ khựng sang tinh nghịch. Lời bắt bẻ ngắn, nối với cú lộ ngưỡng cửa và câu đáp tỉnh. Giữ khoảng thở cho cái liếc và thao tác nhận lời. Cho phép Foley nhẹ khi đã xác minh nguồn. `VA-04` phải khóa đúng tệp dùng cho Short trước HG-2. Animatic có thể dùng khoảng lặng để kiểm nhịp trong lúc chờ.

### Module 6 — Góc nhìn Biên tập, Tiếp cận & Storytelling Fuel

Gắn CK-03 với nguyên nhân thể hiện trên hình. Dùng lịch thứ Bảy 10 giờ để tránh hiểu CK-04 là từ chối hẳn. Giữ hình mở đọc được một chiếc giày. Chỉ lộ vị trí hai chân qua ngưỡng cửa sau câu của Cap. Cú chốt dựa vào đối đáp, đổi lại phải kiểm vị trí điện thoại, ánh mắt và nhịp cắt để người xem hiểu Cap có đủ thông tin.

## 4. QG-3 & 🔴 HG-1

| Mã | Đối chiếu trước khi trình Owner |
| :--- | :--- |
| `QG3-CRIT-1` | Hai cụm từ nằm trong dossier. Plate và Foley mới có phạm vi và điều kiện kiểm. Bản này ở cấp đạo diễn. |
| `QG3-CRIT-2` | Hook 17:55 gắn trực tiếp với hẹn lại và lời hứa tiêu đề. Định vị theo Hiến chương AMN-15. |
| `QG3-CRIT-3` | Giải trí nhờ hai nhân vật và tình huống. Ý nghĩa học do ngữ cảnh. Diễn xuất dùng canon. |
| `QG3-CRIT-4` | Bảo vệ CK-03/04 và khoảng thở quanh lời đối đáp cuối. Âm thanh chưa khóa là phụ thuộc trước HG-2. |
| `QG3-CRIT-5` | Lịch mới và xác nhận đóng mạch. Kiểm khả năng đọc ngưỡng cửa, một chiếc giày và giờ hẹn trong animatic. |
| `QG3-CRIT-6` | So sánh lựa chọn trong Module 6 và Architecture v1.3. |
| `QG3-CRIT-7` | Cú chốt có chuyển trạng thái bằng hình và khoảng đọc. Độ rõ, hài và hiểu nghĩa cần kiểm trên bản thử. |
| `QG3-CRIT-8` | Chờ Owner duyệt hướng đối đáp ở Blueprint v1.2. Lời duyệt ngày 2026-12-15 áp dụng cho v1.1. |

### Khối Ký duyệt Cổng cứng 🔴 HG-1

- **Lịch sử:** Owner duyệt `Blueprint v1.0` ngày 2026-12-03, lời duyệt *“Duyet”*. Tiêu đề, cấu trúc và kết của phiên bản đó được ghi lại trong Git.
- **Bản duyệt lịch sử:** v1.1, lời “duyet” ngày 2026-12-15, hướng croissant. **Bản trình v1.2:** `REVALIDATION_SCOPE` chỉ gồm Short EN, tầm nhìn cuộc gọi, payoff đối đáp và VO ở BS04–05. Giữ tiêu đề, hai CK, giờ hẹn và tình bạn.
- **Sau HG-1:** tái kiểm [Architecture v1.3](04_STORY_ARCHITECTURE.md). [Script v1.2](en/05_SCRIPT.md) và 05b là bản chữ chờ duyệt phạm vi, chưa khóa take.
