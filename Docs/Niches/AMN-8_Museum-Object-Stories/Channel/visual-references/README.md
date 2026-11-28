# Tham Chiếu Thiết Kế Hình Ảnh Chuẩn Kênh (`BP-01` – `BP-04`)

Thư mục này lưu các mẫu thiết kế thị giác **được Owner phê duyệt trực tiếp từ thực tế dựng 16:9 (`silk-road-persia-tang-nara-2026`, 2026-11-27)** để làm chuẩn tham chiếu bắt buộc cho Tầng 6 (Storyboard), Tầng 8 (`vidkit` Production) và quy trình kiểm định (`review-video`).

---

## 1. Danh mục Ảnh Chuẩn & Chống Lặp Lỗi

| Mã | Tệp | Áp dụng cho | Tiêu chuẩn bắt buộc |
| :--- | :--- | :--- | :--- |
| **`BP-01`** | [BP-01_16x9-opening-outpaint-hero.png](BP-01_16x9-opening-outpaint-hero.png) | **Mở đầu 16:9 & TẤT CẢ khung giới thiệu hiện vật đơn/chủ thể chính** (`SC-1` và mọi `VA-28*` giới thiệu cổ vật độc lập trong phim) | 1. **Tuyệt đối không crop cụt đầu/chân/vành cổ vật** để ép ảnh dọc thành `16:9` — ưu tiên dùng **AI `image-generator` mở rộng nền studio** (giữ nguyên 100% chi tiết, vết rạn, men gốm của hiện vật, chỉ nối dài nền, bóng đổ và mặt bàn/bệ trưng bày); **tránh dùng script kéo/làm nhòe mép ảnh bằng Gaussian blur** vì tạo vệt bệt giả.<br>2. **Áp dụng đồng bộ bố cục Khung 1 cho toàn bộ các cảnh giới thiệu hiện vật chính** (không để cổ vật trơ trọi giữa nền trống): đặt cổ vật sạch sẽ bên phải (hoặc nửa dưới với nhóm ngang 4 tượng), hệ nhãn bảo tàng `Source Serif 4` đồng nhất bên trái (hoặc góc trên trái nếu là nhóm tượng ngang: gạch ngang vàng kim + `eyebrow` vàng kim + tên chính trắng + phụ đề nghiêng + thông số/bảo tàng, tuyệt đối không đè lên cổ vật).<br>3. Dòng nguồn `Real museum photograph ...` nhỏ (`source_size: 14`, ~`25 px` trên `1920×1080`).<br>4. Phụ đề gọn (`size: 20`, `~35.5 px` trên `1920×1080`, `bottom: 0.89`), không đè lên cổ vật. |
| **`BP-02`** | [BP-02_16x9-split-outpaint-clean-header.png](BP-02_16x9-split-outpaint-clean-header.png) | **Đối chiếu 50/50 chuẩn Kiểu 2 (Full-bleed Không Khung Hộp — Bắt buộc)** | 1. **Tuyệt đối KHÔNG đóng khung viền hộp quanh từng ảnh (`đừng đóng khung kiểu 1`)**; mỗi nửa `960×1080` mở rộng nền tràn viền (`full-bleed`) bằng AI `image-generator` (nối nền studio, bệ đứng, bóng đổ liên tục).<br>2. Thanh chia giữa mảnh màu vàng kim (`GILT`), top/bottom scrim dịu để chữ đọc rõ.<br>3. Nhãn đầu cột dùng kiểu chữ `Source Serif 4` + dòng phụ `eyebrow` vàng kim, **không gắn thước caliper `\|---\|` làm nhãn tiêu đề** khi không đo chiều rộng thực.<br>4. Phụ đề `~35.5 px` (`size: 20` trên `1920×1080`) và dòng nguồn nhỏ ở chân mỗi nửa. |
| **`BP-03`** | [BP-03_16x9-split-archival-plates-outpaint.png](BP-03_16x9-split-archival-plates-outpaint.png) | **Đối chiếu 50/50 Kiểu 2 cho 2 ảnh khác tông nền** (`Met 54.169` ↔ `Met 51.93`) | 1. Khi 2 ảnh có nền studio hoặc màu sắc khác tông rõ rệt vẫn giữ **bố cục Kiểu 2 Full-bleed (tràn viền `960×1080` mỗi nửa, tuyệt đối KHÔNG đóng khung viền hộp)**.<br>2. Dùng AI `image-generator` mở rộng đủ bệ đứng/mặt bàn (như toàn bộ bệ vải lanh của `Met 51.93`) và kéo mượt dải sáng trên/dưới để hiện vật lớn cân xứng mà không tạo dải đen `#000` hay góc bị cắt.<br>3. Tiêu đề `Source Serif 4` + phụ đề `~35.5 px` + nguồn nhỏ tách bạch sạch ở trên/dưới. |
| **`BP-04`** | [BP-04_16x9-forbidden-antipatterns.png](BP-04_16x9-forbidden-antipatterns.png) | **Cảnh báo Anti-Patterns (Cấm lặp lại)** | Chụp lại 3 lỗi thực tế từng gặp để chặn ngay ở Tầng 6 & Tầng 8:<br>1. Crop cụt đầu/cằm hiện vật khi không có ý định zoom + chữ ~85 px che mặt.<br>2. Tem dán vuông nhỏ xíu + dùng thước caliper `\|---\|` làm nhãn đối chiếu + chữ nhãn tràn viền.<br>3. Hai nửa split lệch hẳn nền xám/đen `#000` ghép sống + phụ đề khổng lồ. |

---

## 2. Thông số Chữ Bắt buộc cho `16:9` (`1920×1080` trong `vidkit`)

Vì `Theme.reference_width = 1080` trong `tools/vidkit` nhân hệ số `1920 / 1080 = 1.778x` khi dựng bản dài `16:9`:
- Không để mặc định `subtitles.size = 48` (sẽ phóng thành `~85 px`). Mỗi scene `16:9` trong `scenes.json` **bắt buộc khai báo**:
  ```json
  "source_size": 14,
  ...
  "subtitle": { "size": 20, "bottom": 0.89 }
  ```
  (cho kích thước thực trên màn hình `1920×1080`: **phụ đề `~35.6 px`** gọn đẹp tại `y ≈ 89%`, **dòng nguồn `~25 px`**).
