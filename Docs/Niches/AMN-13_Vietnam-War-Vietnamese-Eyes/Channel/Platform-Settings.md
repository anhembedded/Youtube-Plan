# Cài đặt Kỹ thuật Kênh & Mặc định Tải lên (`CH-4`, `CH-5`) — AMN-13

| Trường | Giá trị |
| :--- | :--- |
| Phiên bản | 2.0 (2026-11-19: chuẩn hóa toàn diện theo đánh giá Review.md và D-142 hai trục nội dung) |
| Trạng thái | **Đề xuất trình owner phê duyệt** — theo [D-088](../../../Decisions/D-088_amn13-start-shorts-long-form-main.md), [D-089](../../../Decisions/D-089_amn13-own-channel.md), [D-142](../../../Decisions/D-142_amn13-two-content-axes-military-and-human-stories.md) |
| Ngách | [AMN-13 — Vietnam War, Vietnamese Eyes](../Niche.md) |
| Kênh YouTube | **`Where They Stood: Vietnam War`** (`@WhereTheyStood`) |

---

## 1. `CH-4` — Cài đặt Kênh trong YouTube Studio (`Settings > Channel`)

Thiết lập trong trang quản trị **YouTube Studio** khi khởi tạo và cấu hình kênh:

### 1.1. Tab `Basic info` (Thông tin cơ bản)

| Trường cài đặt | Giá trị cấu hình | Giải thích & Ràng buộc chuẩn sách trắng |
| :--- | :--- | :--- |
| **Country of residence (Quốc gia cư trú)** | **`Vietnam`** | **Khai đúng quốc gia cư trú thật của Owner (theo [Clarify C8](../../../Project-Management/Initiation-phase/Clarify/Clarify.md)):** Thông tin này liên quan trực tiếp đến điều kiện tham gia YouTube Partner Program (YPP) và đồng bộ thông tin thanh toán AdSense của creator tại Việt Nam; không khai báo sai lệch |
| **Keywords (Từ khóa kênh)** | Dán nguyên khối từ khóa tại mục 1.3 | Đóng vai trò thông tin bổ trợ về chủ đề và thương hiệu kênh (không thay thế cho Title, Thumbnail, Description và chất lượng nội dung) |

### 1.2. Tab `Advanced settings` (Cài đặt nâng cao)

| Trường cài đặt | Giá trị cấu hình | Giải thích & Căn cứ kỹ thuật |
| :--- | :--- | :--- |
| **Audience (Đối tượng khán giả)** | **`No, set this channel as not made for kids. I never upload content that's made for kids.`** | Kênh được sản xuất hướng tới đối tượng người lớn và đại chúng yêu thích lịch sử, không sản xuất nội dung nhắm vào trẻ em. Thiết lập áp dụng mặc định cho toàn kênh; có thể điều chỉnh riêng ở từng video nếu cần |
| **Automatic captions (Phụ đề tự động)** | **Không** tích chọn `Don't show potentially inappropriate words` | Trong phim tài liệu chiến tranh sẽ xuất hiện các thuật ngữ quân sự và lịch sử như *killed, shot, execution, massacre, prisoner*. Nếu tích chọn, YouTube sẽ tự động thay bằng `[ __ ]` làm sai lệch tư liệu. Phụ đề tự động chỉ dùng làm bản nháp, sau đó kiểm tra và xuất phụ đề thủ công |
| **Advertisements (Quảng cáo)** | **Không** tích chọn `Disable interest-based ads` | Giữ nguyên để cho phép hiển thị quảng cáo cá nhân hóa khi kênh đủ điều kiện tham gia YPP (tắt tùy chọn này sẽ làm giảm đáng kể doanh thu của creator) |
| **Clips (Trích đoạn ngắn)** | Tích chọn `Allow viewers to clip my content` | Cho phép người xem tạo và chia sẻ các đoạn clip ngắn từ video để tăng độ lan tỏa tự nhiên |

### 1.3. Khối từ khóa định danh kênh chuẩn (Channel Keywords)
*Khối từ khóa bao quát cả hai trục nội dung (lịch sử quân sự và trải nghiệm con người), sao chép và dán vào ô `Keywords`:*

```text
Where They Stood, Vietnam War, Vietnam War documentary, Vietnamese perspective, Vietnam War history, military history, Vietnamese history, Vietnam War veterans, Vietnam War soldiers, Vietnam War civilians, historical documentary, Cold War history, Indochina War, archival history, war stories
```

---

## 2. `CH-5` — Mặc định Tải lên (`Settings > Upload defaults`)

### 2.1. Tab `Basic info`

- **Visibility (Trạng thái hiển thị khi tải lên):** Đặt mặc định là **`Private` (Riêng tư)**.
  - *Quy trình xuất bản chuẩn 5 bước:*
    1. Tải video lên ở chế độ `Private`.
    2. Chờ hệ thống YouTube xử lý xong độ phân giải cao HD/4K.
    3. Kiểm tra quét bản quyền sơ bộ (Content ID check), độ khớp phụ đề và chất lượng hình âm.
    4. Chuyển sang `Unlisted` nếu cần gửi liên kết riêng cho người thẩm định hoặc Owner duyệt.
    5. Chuyển sang `Public` hoặc cài đặt hẹn giờ công chiếu (`Schedule`).

- **Description (Mặc định khung chân mô tả cho mọi video):**
  *Bản mô tả chuẩn hóa đại diện đầy đủ 2 trục nội dung (quân sự và con người), minh bạch phương pháp nghiên cứu và bản quyền:*

```text
Where They Stood explores the Vietnam War through the people who lived it and the military events that shaped their lives.

From battlefield operations and military decisions to personal histories and civilian experiences, we examine the conflict through historical records, archival material, and multiple perspectives.

Research & Sources: Our documentaries draw on historical documents, archival photographs, firsthand accounts, and published scholarship. Sources are credited in individual videos.

Visuals: Archival photographs and footage, historical maps, documents, and clearly identified explanatory visuals.

Editorial Approach: Independent historical research. We distinguish documented facts, historical interpretations, eyewitness accounts, and details that remain uncertain.

Subscribe for more Vietnam War documentaries:
https://www.youtube.com/@WhereTheyStood
```

### 2.2. Tab `Advanced settings`

| Trường cài đặt | Giá trị cấu hình | Giải thích & Tiêu chuẩn áp dụng |
| :--- | :--- | :--- |
| **License** | **`Standard YouTube License`** | Cấp phép phân phối chuẩn trên nền tảng YouTube; không thay thế bản quyền tác giả gốc đối với kịch bản và bản dựng; tiếp tục quản lý giấy phép bản quyền của từng tài sản tư liệu (assets) |
| **Category (Danh mục)** | **`Education`** *(Giáo dục)* | Phù hợp nhất với định hướng phim tài liệu giáo dục và phổ biến kiến thức lịch sử |
| **Video language** | **`English`** | Ngôn ngữ phát hành chính của kênh (hướng tới khán giả Mỹ và quốc tế); nếu video có bản tiếng Việt riêng, khai báo ghi đè (override) ở cấp video đó |
| **Title and description language** | **`English`** | Đồng bộ với ngôn ngữ hiển thị chính thức của kênh |
| **Caption certification** | Chọn `This content has never aired on television in the U.S.` | Khai báo tuân thủ quy định phụ đề của FCC đối với nội dung video trực tuyến chưa từng phát sóng trên truyền hình Mỹ |
| **Comments (Bình luận)** | Chọn **`Hold potentially inappropriate comments for review`** | Giữ bình luận có từ ngữ nhạy cảm để duyệt. *Nguyên tắc kiểm duyệt:* Cho phép tranh luận lịch sử có dẫn chứng và quan điểm chính trị khác biệt; chỉ lọc các bình luận công kích cá nhân, thù ghét cực đoan hoặc spam |
| **Altered content (Khai báo nội dung AI)** | **Chọn `No`** (có điều kiện theo từng video) | Giọng đọc AI đọc kịch bản tài liệu có nguồn dẫn chứng không bắt buộc gắn nhãn Altered content. *Quy tắc biên tập nội bộ:* Giọng đọc AI tuyệt đối không được mạo danh là băng ghi âm gốc hoặc giọng của một nhân vật có thật; nếu video có sử dụng hình ảnh phục dựng AI chân thực, bắt buộc đánh giá lại để khai báo `Yes` |

---

## 3. `CH-6` — Cài đặt Quy tắc Cộng đồng (`Settings > Community moderation > Channel guidelines`)

Thiết lập thông điệp chào mừng và 3 quy tắc ứng xử hiển thị cho người xem trước khi họ bình luận lần đầu tiên, đảm bảo giữ vững không gian thảo luận lịch sử văn minh, học thuật và tôn trọng sự hy sinh của con người:

### 3.1. Welcome message (Thông điệp chào mừng — Tối đa 500 ký tự)

```text
Welcome to Where They Stood. We explore the Vietnam War through declassified archives and the human lives who lived it. We welcome open, critical, and respectful discussion grounded in historical records.
```

### 3.2. Your guidelines (3 Quy tắc cộng đồng chuẩn quốc tế)

1. **Quy tắc 1 (Tranh luận văn minh & Không công kích cá nhân):**
```text
Keep discussions civil. Disagreements on historical interpretations are welcome, but personal attacks, hate speech, harassment, and modern partisan mudslinging will be removed.
```

2. **Quy tắc 2 (Dựa trên bằng chứng & Hồ sơ lịch sử):**
```text
Ground claims in evidence. When disputing a fact, cite primary archives, official documents, or verified historical scholarship rather than speculation or propaganda.
```

3. **Quy tắc 3 (Tôn trọng trải nghiệm & Mất mát con người):**
```text
Respect human experience. This channel documents wartime reality and real human sacrifice. Mockery of casualties, veterans, or civilians will not be tolerated.
```
