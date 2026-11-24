# Cài đặt Kỹ thuật & Mặc định Tải lên Kênh Tiếng Việt (`CH-4`, `CH-5`) — `Channel-vi/`

| Trường | Giá trị |
| :--- | :--- |
| Phiên bản | 1.0 (2026-11-24: khởi tạo theo [D-153](../../../Decisions/D-153_amn13-separate-vietnamese-comic-channel.md)) |
| Trạng thái | **Đề xuất chờ Owner duyệt khi lập kênh (`Q-034`)** |
| Kênh song hành (EN) | [`Channel/Platform-Settings.md`](../Channel/Platform-Settings.md) |

---

## 1. `CH-4` — Cài đặt Kênh YouTube Studio (`Settings > Channel`)

| Trường cài đặt | Giá trị cấu hình | Căn cứ |
| :--- | :--- | :--- |
| **Country of residence** | **`Vietnam`** | Đúng quốc gia cư trú của Owner ([Clarify C8](../../../Project-Management/Initiation-phase/Clarify/Clarify.md)) |
| **Audience** | **`No, set this channel as not made for kids. I never upload content that's made for kids.`** | Dù dùng nét vẽ hoạt hình/comic, nội dung vẫn là tài liệu lịch sử chiến tranh dành cho khán giả trưởng thành; tuyệt đối không để YouTube phân loại nhầm thành nội dung trẻ em |
| **Automatic captions** | **Không** tích `Don't show potentially inappropriate words` | Tránh che từ khóa quân sự/lịch sử trong phụ đề |
| **Advertisements** | **Không** tích `Disable interest-based ads` | Giữ quảng cáo cá nhân hóa khi đạt điều kiện YPP |
| **Keywords (Từ khóa kênh)** | `Hồ Sơ Bằng Tranh, Chiến tranh Việt Nam, lịch sử Chiến tranh Việt Nam, lịch sử quân sự, hồ sơ giải mật, Vịnh Bắc Bộ, chiến dịch lịch sử, đời sống thời chiến, tư liệu gốc` | Tập trung 100% vào Chiến tranh Việt Nam (hai trục quân sự & con người) |

---

## 2. `CH-5` — Mặc định Tải lên (`Settings > Upload defaults`)

### 2.1. Tab `Basic info`
- **Visibility:** **`Private`** (chỉ chuyển `Public` sau khi Owner kiểm tra bản HD/4K, Content ID và phụ đề tiếng Việt).
- **Chân mô tả mặc định cho mỗi video:**

```text
Nguồn & Phương pháp: Mọi dữ kiện trong tập này được đối chiếu từ hồ sơ lưu trữ và tài liệu giải mật (hiển thị nguyên bản chụp tài liệu kèm nguồn lưu trữ ngay trong video).
Hình ảnh: Tranh minh họa 2D do kênh biên tập, vẽ dựa trên ảnh tư liệu thật từ NARA/NHHC/lưu trữ công cộng để tái hiện bối cảnh trực quan.
Giọng đọc: Giọng thuyết minh tiếng Việt.

Theo dõi Hồ Sơ Bằng Tranh: https://www.youtube.com/@HoSoBangTranh
```

### 2.2. Tab `Advanced settings` & Quy tắc `Altered content`
| Trường | Giá trị | Lưu ý cho Kênh Đồ họa Comic AI |
| :--- | :--- | :--- |
| **License** | `Standard YouTube License` | — |
| **Category** | **`Education`** | Tránh bị xếp nhầm sang giải trí/hoạt hình trẻ em |
| **Video language** | **`Vietnamese`** | Ngôn ngữ phát hành chính của kênh |
| **Title and description language** | **`Vietnamese`** | Đồng bộ tiếng Việt |
| **Altered or synthetic content** | **Đánh giá theo từng video trước khi đăng (`Q-034`)** | Theo chính sách YouTube, nhãn *Altered content* bắt buộc khi dùng AI tạo cảnh/âm thanh **trông như thật** gây nhầm lẫn về sự kiện có thật; **tranh vẽ hoạt hình/comic 2D stylized không bắt buộc** trừ khi video chèn cảnh AI photorealistic hoặc giả giọng người thật. Tuy nhiên Owner nên kiểm tra lại quy định cập nhật của YouTube Studio tại thời điểm đăng video đầu tiên (`Invariant 1`) |
