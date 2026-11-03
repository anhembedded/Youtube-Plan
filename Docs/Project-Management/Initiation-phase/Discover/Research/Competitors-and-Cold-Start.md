# Đối thủ và giai đoạn khởi động (nghiên cứu 2026-11-02)

**Phiên bản:** 1.0 (2026-11-03) · **Chuyển từ:** [Discover.md](../Discover.md) §3 (số mục giữ như bản cũ để các trích dẫn cũ vẫn tìm được) · **Nguồn:** mã SRC đăng ký ở [Docs/README.md §7](../../../../README.md)

## At a glance
| | |
| :--- | :--- |
| Nội dung | Khảo sát kênh đối thủ và timeline khởi động của kênh faceless |
| Độ tin | Dựa trên SRC-11 và SRC-14 (chưa kiểm chứng, Assumption) |
| Trạng thái | Số đo mới hơn cho từng ngách nằm trong các epic Discover (EPIC-002, EPIC-003) |
| Tiếp theo | Kết luận dùng chung nằm ở sổ phát hiện [Discover §3](../Discover.md) |

---

## 3. How others do it — competitor teardown & cold start analysis

### 3.1 Competitor survey (Khảo sát đối thủ cạnh tranh)
Dữ liệu đo đạc thực tế trên YouTube ngày 2026-11-02 (Assumption, SRC-11 ⚠️ nguồn chưa kiểm chứng):

| Tên Channel | Thị trường mục tiêu | Thể loại / Category | Lượng Subscribers | Khoảng View trung bình |
| :--- | :--- | :--- | :--- | :--- |
| **Tra Án** | Việt Nam | Kỳ án & hồ sơ tội phạm | ~450.000 | 80.000 – 250.000 |
| **Giải Mã Kỳ Án** | Việt Nam | Trọng án Trung Quốc | ~131.000 | 50.000 – 150.000 |
| **Nhà có hũ Đậu / Zhihu Audio** | Việt Nam | Truyện Zhihu vả mặt | 1.600 – 50.000+ | 5.000 – 80.000+ |
| **M档案 (M Archives)** | Global (Tiếng Quan Thoại) | Hồ sơ vụ án pháp luật | ~950.000 | 100.000 – 500.000 |
| **Rotten Mango (Stephanie Soo)** | Global (Tiếng Anh) | Asian true crime | 4.310.000+ | 800.000 – 2.500.000 |

#### Đánh giá chi tiết từng channel:
1. **Tra Án (Việt Nam, ~450K subs):** Định dạng tài liệu 30–50 phút sử dụng hồ sơ vụ án thực và bản đồ trực quan. Chứng minh thể loại điều tra nghiêm túc tạo ra tệp khán giả trung thành cày lại toàn bộ danh mục video cũ (back catalogue).
2. **Giải Mã Kỳ Án (`@giaimakyanx`, Việt Nam, ~131K subs):** Video phân tích sâu 40–60 phút. Khán giả nghe như podcast; chất lượng giọng đọc và cấu trúc dẫn truyện quan trọng hơn hoạt họa cầu kỳ.
3. **Truyện Zhihu Audio / Nhà có hũ Đậu (Việt Nam):** Định dạng đọc một câu chuyện kịch tính dài 12–25 phút. Rất dễ tự động hóa cho solo creator; cốt truyện có thể dịch và viết lại nhanh chóng bằng LLM.
4. **M档案 (Global, ~950K subs, 833M+ views):** Minh chứng khán giả quốc tế và kiều bào có nhu cầu khổng lồ với các câu chuyện thực tế tại Trung Quốc khi được biên tập khách quan.
5. **Rotten Mango (Global, 4.31M subs):** Đoạn hook mở đầu là yếu tố sống còn để ngăn người xem thoát sớm. *Lưu ý: Rotten Mango là influencer quy mô lớn, không phải hình mẫu chi phí cho solo creator, nhưng cấu trúc hook mở đầu là tiêu chuẩn vàng cần học hỏi.*

### 3.2 Cold start analysis: Cách kênh faceless khởi động từ số 0 & timeline (Assumption, SRC-14 ⚠️ chưa kiểm chứng)
Số liệu tổng kết từ cộng đồng creator (`r/NewTubers`, `r/PartneredYoutube`) cho thấy thực tế khởi động:

#### Timeline tăng trưởng 3 giai đoạn:
1. **Giai đoạn 1: Flatline & Lập chỉ mục (Tháng 1–3, Video 1–15):**
   - *Thực tế:* 10–20 video đầu tiên hiếm khi vượt quá 20–100 view. Thuật toán YouTube đang thử nghiệm phân cụm hiển thị (impression cluster) để phân loại ngách của kênh.
   - *Điểm gãy:* Hơn 80% người sáng tạo bỏ cuộc trong giai đoạn này vì lầm tưởng kênh bị "shadowban".
2. **Giai đoạn 2: Bứt phá / Video Hit đầu tiên (Tháng 3–6, Video 15–30):**
   - *Thực tế:* Khi kênh đã có một cụm chủ đề nhất quán (topic cluster) gồm 15+ video liên quan, YouTube xác định được nhóm khán giả tương đồng. Một hoặc hai video thường sẽ bứt phá (15.000–50.000 view), kéo toàn bộ danh mục video cũ tăng trưởng theo.
3. **Giai đoạn 3: Cột mốc bật kiếm tiền (Tháng 5–12):**
   - *Thực tế:* Khung thời gian tiêu chuẩn để đạt 1.000 sub và 4.000/8.000 watch hours là **5 đến 12 tháng** đăng tải đều đặn hàng tuần. Các trường hợp bật kiếm tiền sau 2–4 tuần chỉ là ngoại lệ thống kê từ các trend lan truyền ngắn hạn.

#### Quy tắc hành động Cold Start (Playbook cho Ngày đầu tiên):
- **Search-First, Browse-Second:** Các video đầu tiên không thể trông chờ vào clickbait trang chủ. Tiêu đề phải nhắm vào từ khóa tìm kiếm có chủ đích (tên vụ án nổi tiếng, xung đột đạo đức rõ ràng) để hút traffic tìm kiếm chủ động.
- **Tập trung cụm ngách (Niche Clustering):** Tuyệt đối không đăng lộn xộn giữa kinh dị, hài hước và tình cảm. Phải xuất bản 10–15 video liên tục trong MỘT ngách duy nhất để khán giả xem liền mạch nhiều video trong một phiên truy cập.
- **Quy tắc 30 giây (The 30-Second Rule):** Không logo mở đầu, không chào hỏi rườm rà. Video phải đi thẳng vào nghịch lý trung tâm hoặc cao trào trong 15–30 giây đầu tiên trước khi quay lại mạch thời gian của câu chuyện.

---

