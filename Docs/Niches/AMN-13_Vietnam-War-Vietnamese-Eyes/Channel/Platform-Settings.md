# Cài đặt Kỹ thuật Kênh & Mặc định Tải lên (`CH-4`, `CH-5`) — AMN-13

| Trường | Giá trị |
| :--- | :--- |
| Phiên bản | 1.0 (2026-11-15: thiết lập kỹ thuật kênh YouTube độc lập AMN-13) |
| Trạng thái | **Đề xuất trình owner phê duyệt** — theo [D-088](../../../Decisions/D-088_amn13-start-shorts-long-form-main.md), [D-089](../../../Decisions/D-089_amn13-own-channel.md) |
| Ngách | [AMN-13 — Vietnam War, Vietnamese Eyes](../Niche.md) |

---

## 1. `CH-4` — Cài đặt Kênh trong YouTube Studio (`Settings > Channel`)

Owner thực hiện tại trang quản trị **YouTube Studio** khi khởi tạo kênh:

### 1.1. Tab `Basic info` (Thông tin cơ bản)
| Trường cài đặt | Giá trị cấu hình | Giải thích & Ràng buộc |
| :--- | :--- | :--- |
| **Country of residence** | **`Vietnam`** | **Bắt buộc theo nguyên tắc [C8](../../../Project-Management/Initiation-phase/Clarify/Clarify.md):** Owner sống và nhận thanh toán tại Việt Nam; không dùng VPN hay khai báo quốc gia khác để tránh bị khóa AdSense khi xác minh danh tính (KYC) |
| **Keywords (Từ khóa kênh)** | Dán nguyên khối từ khóa chuẩn ở mục 1.3 dưới đây | Giúp thuật toán YouTube phân loại chính xác tệp khán giả yêu thích lịch sử chiến sự và tài liệu giải mật |

### 1.2. Tab `Advanced settings` (Cài đặt nâng cao)
| Trường cài đặt | Giá trị cấu hình | Giải thích & Ràng buộc |
| :--- | :--- | :--- |
| **Audience (Đối tượng khán giả)** | **`No, set this channel as not made for kids. I never upload content that's made for kids.`** | **Bắt buộc:** Phim tài liệu chiến tranh lịch sử có yếu tố vũ khí, bom đạn, pháo kích, tuyệt đối không dành cho trẻ em theo luật COPPA |
| **Automatic captions** | Tích chọn `Don't show potentially inappropriate words` | Giữ phụ đề tự động sạch |
| **Advertisements** | **Không** tích chọn `Disable interest-based ads` | Giữ nguyên để tối ưu doanh thu quảng cáo khi kênh đạt chuẩn bật kiếm tiền (AC1) |
| **Clips** | Tích chọn `Allow viewers to clip my content` | Khuyến khích người xem trích đoạn clip ngắn chia sẻ ra ngoài |

### 1.3. Khối từ khóa SEO kênh chuẩn (Channel Keywords)
*Sao chép nguyên khối này và dán vào ô `Keywords`:*

```text
"Vietnam War", "Vietnam War documentary", "Where They Stood", "Gulf of Tonkin", "declassified history", "military history", "Vietnamese perspective", "NARA archives", "Vietnam War untold", "naval combat", "historical documentaries", "Cold War history", "North Vietnam military", "battlefield history", "untold war stories"
```

---

## 2. `CH-5` — Mặc định Tải lên (`Settings > Upload defaults`)

### 2.1. Tab `Basic info`
- **Visibility:** Đặt mặc định là **`Unlisted`** (Không công khai) hoặc **`Private`** (Riêng tư). Không bao giờ đặt `Public` ngay khi tải lên để có thời gian kiểm tra bản quyền (Content ID) và chất lượng hiển thị 4K/1080p.
- **Description (Mặc định chân mô tả cho mọi video):**
```text
Where They Stood brings you declassified, scene-by-scene military documentaries of the Vietnam War—told from the ground where the Vietnamese stood.

• Primary Sources: Declassified documents from U.S. National Archives (NARA), Naval History & Heritage Command, and Vietnamese military records.
• Visuals: 100% authentic archival photographs and declassified operational charts.
• Editorial: Independent historical educational research. Free of propaganda.

Subscribe for declassified historical documentaries: https://www.youtube.com/@WhereTheyStood
```

### 2.2. Tab `Advanced settings`
| Trường cài đặt | Giá trị cấu hình | Giải thích |
| :--- | :--- | :--- |
| **License** | **`Standard YouTube License`** | Bảo vệ bản quyền kịch bản và bản dựng video của kênh |
| **Category (Danh mục)** | **`Education`** *(Giáo dục)* | Danh mục chuẩn nhất cho phim tài liệu lịch sử, mang lại uy tín phân phối cao và CPM quảng cáo tốt |
| **Video language** | **`English`** *(bản chính)* / **`Vietnamese`** *(bản tiếng Việt)* | Chọn đúng ngôn ngữ của file âm thanh |
| **Title and description language** | **`English`** | Thống nhất với ngôn ngữ hiển thị |
| **Caption certification** | Chọn `This content has never aired on television in the U.S.` | Khai báo chuẩn FCC cho nội dung trực tuyến |
| **Comments (Bình luận)** | Chọn **`Hold potentially inappropriate comments for review`** (Tăng cường mức độ nghiêm ngặt) | Bảo vệ khu vực bình luận khỏi tranh cãi kích động hoặc ngôn từ cực đoan |
| **Altered content (Khai báo AI)** | **Chọn `No`** cho các video chỉ sử dụng ảnh/phim tài liệu thật và giọng đọc AI | Theo chính sách YouTube (C5 d, SRC-120): Giọng đọc AI đọc kịch bản tài liệu không bắt buộc phải gắn nhãn altered content (chỉ bắt buộc khi dùng video/ảnh AI tạo người hoặc sự kiện giả mạo trông như thật). Việc minh bạch giọng AI được ghi rõ ở phần mô tả video |
