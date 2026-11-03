# Strategy 1 (remake nguyên bản) và Strategy 2 (re-up hàng loạt)

**Phiên bản:** 1.0 (2026-11-03) · **Chuyển từ:** [Discover.md](../Discover.md) §5 (số mục giữ như bản cũ để các trích dẫn cũ vẫn tìm được) · **Nguồn:** mã SRC đăng ký ở [Docs/README.md §7](../../../../README.md)

## At a glance
| | |
| :--- | :--- |
| Nội dung | Thẩm định mô hình re-up lồng tiếng: kỹ thuật, toán lượt xem, chu kỳ thanh toán AdSense, chi phí ẩn |
| Kết luận | Strategy 1 là hướng phù hợp ràng buộc của dự án (nay là tiêu chí CR-40) |
| Độ tin | Nhiều số dựa trên nguồn chưa kiểm chứng (SRC-15, SRC-16, SRC-17, SRC-18) |
| Tiếp theo | Kết luận dùng chung nằm ở sổ phát hiện [Discover §3](../Discover.md) |

---

## 5. Strategic alternative analysis — Original Remake Asset (Strategy 1) vs Disposable Churn & Burn (Strategy 2)

*Bản phân tích toàn cảnh kiến trúc 4 trụ cột (Interconnectedness, Feedback Loops, Causality & Delays, Stocks and Flows) xem chi tiết tại [System Thinking](../Frameworks/System-Thinking.md).*

Một đề xuất phổ biến trong giới MMO là mô hình "Churn & Burn": *tải video ngắn Douyin/Kuaishou, lồng tiếng nhanh bằng AI, đăng ồ ạt để hốt tiền AdSense trước khi kênh bị khóa, rồi đổi tài khoản khác*. Tuyên bố thường gặp là một kênh có thể kiếm 200 triệu VNĐ (~$8.000 USD) vào tháng thứ 3 trước khi bị quét.

Dưới đây là thẩm định mô hình này bằng các quy định nền tảng và dữ liệu thực tế:

### 5.1 Quy trình kỹ thuật của mô hình Churn & Burn re-up lồng tiếng
Mô hình này vận hành qua 4 bước kỹ thuật (Assumption, SRC-18 ⚠️ nguồn chưa kiểm chứng):
1. **Cào video tự động (Scraping):** Tải các video drama ngắn từ Douyin hoặc Kuaishou bằng công cụ xóa watermark (SnapTik, SnapDouyin).
2. **Biên tập lách quét (Evasion Editing):** Lật gương video, tăng tốc độ 1.05x–1.1x, chỉnh màu và làm mờ chữ tiếng Trung trên màn hình nhằm qua mặt thuật toán nhận diện trùng lặp hash.
3. **Thay âm thanh & lồng tiếng tốc độ:** Tách bỏ hoàn toàn âm thanh và nhạc nền gốc tiếng Trung, dịch phụ đề sang tiếng Việt và dùng công cụ TTS đọc cấp tốc.
4. **Đăng tải hàng loạt (Velocity Uploading):** Đăng 3 đến 10 clip mỗi ngày lên Shorts và video dài để đón sóng đề xuất thuật toán trước khi bị phát hiện.

### 5.2 Con số 200 triệu VNĐ (~$8.000 USD) tháng thứ 3: Toán học lượng view & địa lý khán giả
Áp dụng số liệu RPM thực tế để kiểm chứng tính khả thi của con số 200 triệu VNĐ:

- **Ràng buộc địa lý:** Video lồng tiếng Việt và phụ đề tiếng Việt chỉ lưu hành trong tệp khán giả Việt Nam (>90%–98% traffic Việt Nam).
- **Dữ liệu RPM thực tế tại Việt Nam (Assumption, SRC-12 ⚠️ nguồn chưa kiểm chứng):** RPM trung bình cho người xem Việt Nam là **$0.10 đến $0.50** trên 1.000 view cho video dài (trung bình ~$0.25), và **$0.01 đến $0.03** cho YouTube Shorts.
- **Số view cần để đạt $8.000 USD (200 triệu VNĐ) doanh thu AdSense:**
  - *Video dài (RPM $0.25):* Cần **32.000.000 view (32 triệu view dài)**.
  - *Shorts (RPM $0.02):* Cần **400.000.000 view (400 triệu view Shorts)**.
- **Xác suất dữ liệu:** Đạt được 32 triệu view dài trên một kênh mới tạo trong vòng 90 ngày nằm ở nhóm ngoại lệ cực đoan (<0.05% tổng số kênh). Việc lấy số liệu của một video viral hiếm hoi làm kế hoạch kinh doanh cơ sở là biểu hiện điển hình của survivorship bias.

### 5.3 Chu kỳ thanh toán & Bẫy giữ tiền AdSense (Bản chất của việc "Hốt tiền trước")
Điểm gãy cốt tử của mô hình Churn & Burn nằm ở độ trễ thanh toán bắt buộc từ 21 đến 56 ngày của Google AdSense:

#### Chu kỳ tiền AdSense (Assumption, SRC-16, SRC-17 ⚠️ nguồn chưa kiểm chứng):
1. **Ngày 1 đến 30 (Tháng N):** View phát sinh; doanh thu hiển thị trên YouTube Studio chỉ là **ước tính (Estimated Earnings)**. *Chưa thể rút tiền.*
2. **Ngày 7 đến 12 (Tháng N+1):** Google rà soát lưu lượng, đối soát trừ traffic ảo và chuyển doanh thu hợp lệ thành **số dư chính thức (Finalized Balance)** trong AdSense. *Vẫn chưa thể rút tiền.*
3. **Ngày 21 đến 26 (Tháng N+1):** Google phát lệnh chuyển khoản ngân hàng, với điều kiện tài khoản và channel không dính lệnh giữ tiền hay vi phạm chính sách.

#### Điều khoản giữ tiền và thu hồi (Withholding & Clawback) (Assumption, SRC-16, SRC-17 ⚠️ nguồn chưa kiểm chứng):
- Theo Điều khoản dịch vụ Google AdSense §5 và quy định chính thức của YouTube Partner Program:
  > *"Người tham gia YPP không còn quyền nhận bất kỳ doanh thu nào nếu kênh bị chấm dứt. Chúng tôi cũng có quyền giữ lại các khoản thu nhập chưa thanh toán và hoàn tiền cho các nhà quảng cáo..."*
- Thực tế thanh toán phân hóa theo hình thức xử lý vi phạm:
  - **Trường hợp 1: Kênh bị Xóa sổ (Terminated do 3 gậy DMCA hoặc gian lận/spam nghiêm trọng):** Toàn bộ số dư chưa thanh toán—kể cả số dư đã chốt vào AdSense từ ngày 12—bị đóng băng, thu hồi và hoàn lại cho nhà quảng cáo. Creator nhận **0 VNĐ**.
  - **Trường hợp 2: Kênh bị Tắt kiếm tiền do Reused Content (loại khỏi YPP nhưng chưa xóa kênh):** Số dư đã chốt chuyển vào AdSense từ ngày 7–12 có thể vẫn được chuyển khoản vào ngày 21–26, nhưng toàn bộ doanh thu ước tính phát sinh trong tháng hiện tại trên YouTube Studio bị xoá trắng hoàn toàn.

#### Cửa sổ phát hiện vs Tốc độ tăng trưởng view:
- Các kênh re-up đạt hàng chục triệu view lập tức kích hoạt 2 cơ chế kiểm soát:
  1. **Hệ thống kiểm duyệt tự động quy mô lớn (Fact, SRC-19):** Theo Google Transparency Report, hơn 90% số lượng video và kênh vi phạm bị gỡ bỏ được phát hiện tự động bằng thuật toán AI/Machine Learning, tập trung quét spam, nội dung lặp lại và hành vi lách luật.
  2. **Agency bảo hộ bản quyền quốc tế (Assumption, SRC-18 ⚠️ nguồn chưa kiểm chứng):** Các công ty sản xuất phim ngắn Trung Quốc (ByteDance, Kuaishou, Tencent Video, ReelShort, DramaBox) ủy quyền cho các agency quốc tế (AIPLEX, Collab Asia, YoYo Television) sử dụng bot rà quét tự động và Content ID để gửi gậy DMCA trên YouTube.
- **Dữ liệu thực nghiệm từ cộng đồng MMO (Assumption, SRC-15 và SRC-18 ⚠️ chưa kiểm chứng):** Khảo sát các bài chia sẻ hậu kỳ trên diễn đàn `mmo4me.com` và cộng đồng `r/PartneredYoutube` cho thấy **ước tính khoảng 85% đến 90% các kênh re-up Douyin bị quét, tắt kiếm tiền hoặc sập kênh trước chu kỳ thanh toán thứ hai**. Người làm thấy 200 triệu hiển thị trên Studio vào ngày 15 hầu như luôn đối mặt với rủi ro mất trắng trước khi tiền về tài khoản ngân hàng.

### 5.4 Chi phí ẩn & Nguy cơ hủy hoại danh tính AdSense của Solo Creator
Vận hành Churn & Burn như một mô hình xoay vòng liên tục là điều bất khả thi đối với một solo creator hoạt động độc lập:

- **Quy tắc 1 cá nhân 1 tài khoản AdSense của Google (Fact, SRC-16):**
  - Google chỉ cho phép mỗi cá nhân hợp pháp (1 CCCD/Hộ chiếu, 1 mã số thuế, 1 tài khoản ngân hàng) sở hữu duy nhất **một** tài khoản AdSense.
  - Nếu solo creator dùng danh tính thật của mình liên kết vào kênh re-up bị sập vì vi phạm bản quyền hay spam, Google sẽ vô hiệu hóa AdSense và đưa danh tính cá nhân vào blacklist vĩnh viễn. Creator sẽ không bao giờ có thể tự đứng tên bật kiếm tiền cho bất kỳ kênh chân chính nào trong tương lai.
- **Chi phí vận hành xưởng MMO công nghiệp (Assumption, SRC-18 ⚠️ nguồn chưa kiểm chứng):**
  - Các đội nhóm MMO duy trì được mô hình này bắt buộc phải đầu tư hạ tầng tài nguyên ngầm:
    - *Kênh bật kiếm tiền sẵn (BKT):* 1.500.000 – 4.000.000 VNĐ / kênh (nguy cơ bị chủ cũ hack lại tài khoản rất cao).
    - *Tài khoản AdSense đã qua nhiều lần thanh toán (Gà pay):* 3.000.000 – 15.000.000 VNĐ / tài khoản.
    - *Proxy dân cư sạch & Trình duyệt chống phát hiện (Hidemyacc/Gologin):* $30 – $100 / tháng để tránh bị quét chéo IP và thiết bị.
    - *Phí dịch vụ rút tiền qua tài khoản ngân hàng thuê:* 10% đến 20% tổng doanh thu rút.
  - Thiết lập một vòng xoay 3 kênh đòi hỏi vốn ban đầu từ **15.000.000 đến 30.000.000 VNĐ tiền mặt**, với rủi ro mất trắng rất cao nếu bị quét trước kỳ thanh toán.

### 5.5 Comparative Matrix: Strategy 1 vs Strategy 2

| Tiêu chí | Strategy 1: Original Remake Asset | Strategy 2: Disposable Churn & Burn | Đánh giá cho Solo Creator |
| :--- | :--- | :--- | :--- |
| **Tuân thủ chính sách** | Nhằm tuân thủ quy tắc C1 và chính sách YouTube C5; chưa được YouTube xác nhận | Vi phạm C5 b (Reused) & C5 c (Inauthentic); rủi ro DMCA | Strategy 1 có rủi ro pháp lý thấp hơn nhiều, không phải bằng 0 |
| **Bảo vệ danh tính AdSense** | Không rủi ro; đăng ký chính chủ bằng CCCD của owner | Rủi ro chí mạng; danh tính cá nhân bị đưa vào blacklist trọn đời | Strategy 1 bảo vệ tài sản pháp lý của owner |
| **Tỷ lệ thực nhận tiền (Payout)** | Cao; doanh thu sạch được giải ngân đều đặn hàng tháng | Rất thấp (<15%, Assumption, nguồn ⚠️ chưa kiểm chứng); tiền bị hold và hoàn lại trước ngày 21 | Strategy 1 không bị các cơ chế giữ tiền của mô hình re-up, nhưng không bảo đảm doanh thu |
| **Vốn và công cụ ban đầu** | Thấp; chỉ tốn chi phí subscription công cụ AI (trong C2) | Rất cao; phải liên tục mua kênh BKT, proxy, tài khoản lậu | Strategy 1 phù hợp ngân sách solo creator |
| **Giá trị tài sản dài hạn** | Tích lũy; danh mục video cũ tiếp tục mang lại view và tiền | Bằng 0; kênh và tệp subscriber biến mất sau một đêm | Strategy 1 xây dựng thương hiệu bền vững |

### 5.6 Khuyến nghị dựa trên dữ liệu cho chủ sở hữu dự án
Dữ liệu từ các nguồn chưa kiểm chứng (SRC-15, SRC-18 ⚠️) gợi ý mô hình "Churn & Burn" re-up lồng tiếng tuy tạo ra các ảnh chụp doanh thu bắt mắt trên mạng xã hội, nhưng bản chất là trò chơi arbitrage rủi ro cao của các xưởng MMO công nghiệp chấp nhận chết kênh hàng loạt. Đối với một solo creator khởi đầu từ số 0:
1. Mô hình này đe dọa trực tiếp đến việc sở hữu tài khoản AdSense chính chủ trọn đời.
2. Khoảng trễ thanh toán 21–56 ngày khiến nền tảng dễ dàng đóng băng doanh thu vào đúng thời điểm bùng nổ view, khiến số tiền thực nhận trở về con số 0.
3. **Strategy 1 (Original Remake Asset)** là hướng phù hợp với ràng buộc của dự án (C1, C5), bảo toàn danh tính AdSense và vốn; doanh thu thực tế chưa được kiểm chứng.

---

