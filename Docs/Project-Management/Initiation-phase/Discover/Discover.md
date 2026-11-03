# Discover — Nghiên cứu thị trường, đối thủ và công cụ

| Trường | Giá trị |
| :--- | :--- |
| Version | 0.9 (2026-11-03: AMN-1 bị bỏ theo D-011; thêm §2.8 đối chiếu ứng viên AMN-4 theo khung này) |
| Status | Đang tiến hành, trình owner xem xét; chưa chốt giải pháp cuối cùng |
| Inputs | Clarify v1.3; dữ liệu sơ cấp thu thập từ internet ngày 2026-11-02 |
| Next step | De-risk (Gate 3) / Quyết định chốt các mục G1, G2, G3, G4 |

**Các câu hỏi nghiên cứu giải quyết:**
- Những story genres (G1) và thị trường ngôn ngữ (G2) nào mang lại tỷ lệ retention và RPM cao nhất để đạt mốc 8.000 qualified watch hours?
- Các kênh đối thủ thực tế cấu trúc video như thế nào, số liệu view thực tế ra sao và yếu tố nào giúp họ thành công?
- Kênh faceless mới bắt đầu từ số 0 như thế nào, timeline thực tế để bật kiếm tiền là bao lâu, và công thức cold start là gì?
- Nguyên nhân nào khiến hàng ngàn kênh AI faceless thất bại hoặc bị tắt kiếm tiền (phân tích survivorship bias)?
- Mô hình Churn & Burn re-up lồng tiếng có khả thi cho một solo creator không, và con số 200 triệu vào tháng thứ 3 có đứng vững trước dữ liệu nền tảng?
- Đâu là các nền tảng khai thác source story (G5) và thuật toán YouTube đề xuất nội dung này như thế nào (G7)?

---

## 1. Context — So sánh thị trường và kinh tế học khán giả

### 1.1 So sánh thị trường: Việt Nam vs Hoa Kỳ (RPM)
Một phát hiện cốt lõi từ dữ liệu thực tế là sự chênh lệch doanh thu cực lớn giữa thị trường nội địa Việt Nam và thị trường nói tiếng Anh toàn cầu (Assumption, SRC-12 ⚠️ nguồn chưa kiểm chứng):

| Tiêu chí | Việt Nam (Thị trường nội địa) | Hoa Kỳ / Tier 1 (Thị trường Global) |
| :--- | :--- | :--- |
| **RPM điển hình (trên 1.000 view)** | **$0.10 đến $0.50** | **$3.00 đến $11.00+** |
| **Doanh thu gộp trên 1.000.000 view** | **$100 đến $500** (~2,5M – 12,5M VNĐ) | **$3.000 đến $11.000** (~75M – 275M VNĐ) |
| **Thị hiếu & Văn hoá khán giả** | Độ gắn kết văn hóa Á Đông cao; từ ngữ Hán-Việt tự nhiên | Đòi hỏi hook nhanh; cấu trúc kịch bản phương Tây |
| **Độ khó sản xuất** | Thấp đến trung bình; solo creator dễ thẩm định kịch bản | Cao; đòi hỏi ngữ điệu tiếng Anh bản xứ và chuẩn ngữ pháp |
| **Bối cảnh đối thủ** | Nhiều kênh audio nghiệp dư; ít kênh đầu tư visual AI chỉn chu | Cạnh tranh khốc liệt; nhiều kênh faceless thương hiệu lớn |

*Bài học kinh tế mấu chốt:* Để đạt mốc doanh thu $1.000/tháng (~25 triệu VNĐ) từ AdSense, một channel tại Việt Nam cần **2.000.000 đến 10.000.000 view/tháng**, trong khi một channel tiếng Anh chỉ cần **100.000 đến 300.000 view/tháng** (Assumption, SRC-12 ⚠️ nguồn chưa kiểm chứng).

### 1.2 Thẩm định nhân khẩu học & RPM hỗn hợp thực tế (G2)
Để tránh giả định lạc quan rằng 100% người xem kênh tiếng Anh đều đến từ Mỹ, dữ liệu nhân khẩu học về các kênh "Asian Crime / Chinese Lore" cho thấy sự phân bổ khán giả thực tế (Assumption, SRC-13 ⚠️ nguồn chưa kiểm chứng):
1. **Khối Tier 1 (Mỹ, Anh, Canada, Úc):** Chiếm 35%–55% lượng người xem. Bao gồm kiều bào châu Á tìm kiếm các câu chuyện cội nguồn và khán giả phương Tây yêu thích true crime ở các vụ án nước ngoài chưa từng được kể. Khối này mang lại RPM cao ($4.00–$11.00).
2. **Khối Pan-Asian English (Philippines, Malaysia, Singapore, Ấn Độ):** Chiếm 45%–65% lượng người xem. Nhóm khán giả trẻ sử dụng tiếng Anh trên thiết bị di động, tiêu thụ các phim tài liệu châu Á. Khối này mang lại RPM thấp hơn ($0.40–$1.80).
3. **Mức RPM hỗn hợp thực tế (Blended RPM):** Mức sàn thực tế cho một kênh kể chuyện tiếng Anh hướng tới khán giả toàn cầu là **$2.50 đến $6.00 trên 1.000 view**, thay vì kỳ vọng mức $11.00 (Assumption, SRC-13 ⚠️ nguồn chưa kiểm chứng). Ngay cả ở mức $3.00, con số này vẫn cao gấp 6 đến 15 lần thị trường Việt Nam.

---

## 2. Toàn cảnh Phổ Thể loại & Bàn mổ xẻ "Ngách trong ngách" (G1)

Để trả lời câu hỏi cốt lõi của chủ dự án: *"Tìm một ngách thật sáng, tận dụng sức mạnh AI, tránh bẫy làm chung chung bằng chiến lược 'ngách trong ngách' (Micro-Niche)"*, toàn bộ các thể loại ứng viên — từ chính thống, vùng xám, độc hại đến các dòng nội dung mới nổi — được đưa lên bàn mổ xẻ đa chiều.

---

### 2.1 Bản đồ Phổ Phân loại Nội dung (The Content Spectrum)

Thuật toán YouTube và các quy định an toàn quảng cáo phân hóa nội dung thành 3 nhóm rõ rệt:

1. **Nhóm Sạch Truyền thống (Clean Storytelling):** Khai thác văn hóa Á Đông (Kỳ án, Zhihu, Dã sử). Tỷ lệ giữ chân cao, an toàn pháp lý, nhưng ngách rộng đang dần bão hòa và đòi hỏi kịch bản biến đổi sâu (C1).
2. **Nhóm Vùng xám & Độc hại (Grey & Toxic Content):** Khai thác sự tò mò bản năng (18+, Cứu hộ động vật dàn dựng, Tin giật gân). View bùng nổ tức thì nhưng đối mặt với **Bẫy Đô la vàng, Án phạt thuật toán và Khóa tài khoản vĩnh viễn**.
3. **Nhóm "Ngách trong ngách" trỗi sinh từ Thời đại AI (AI-Era Emerging Micro-Niches):** Các concept thế hệ mới (Alternate History, Speculative Biology, Analog Horror, Dark Sci-Fi Paradoxes). Nhắm vào tệp khán giả Global đam mê chiều sâu, đạt **RPM đỉnh cao ($4.00–$12.00+)** và phát huy 100% thế mạnh tạo hình của AI.

---

### 2.2 Đánh giá các Thể loại Truyền thống (Traditional Story Genres)

#### 2.2.1 Kỳ án, hồ sơ phá án & bí ẩn đô thị Á Đông (True Crime / Urban Mystery)
- **Cơ chế giữ chân (Retention):** Não bộ người xem bị kích thích bởi sự hồi hộp tâm lý ("Ai là hung thủ?" và "Cảnh sát phá án bằng cách nào?"). Khán giả nghe thụ động như podcast (Assumption, SRC-11 ⚠️ nguồn chưa kiểm chứng).
- **Thời lượng video tối ưu:** 25 đến 45 phút.
- **Đặc tính kinh tế:** Tích lũy watch hours rất nhanh (15–20 phút xem thực tế mỗi viewer). Nhưng để làm kênh tiếng Anh, cần biên kịch am hiểu tâm lý điều tra phương Tây và xử lý visual vụ án trang nghiêm.

#### 2.2.2 Truyện Zhihu đời sống, trả thù & vả mặt (Zhihu Revenge Drama)
- **Cơ chế giữ chân:** Khai thác mâu thuẫn xã hội, drama hôn nhân/công sở và cú "vả mặt" quả báo ở kết cục. Hook phẫn nộ trong 60 giây đầu đẩy tương tác comment cực cao (Assumption, SRC-11 ⚠️ nguồn chưa kiểm chứng).
- **Thời lượng video tối ưu:** 12 đến 20 phút.
- **Hạn chế chiến lược:** Rất thịnh hành tại thị trường Việt Nam (RPM thấp $0.10–$0.40). Khi dịch sang tiếng Anh cho thị trường phương Tây, bối cảnh văn hóa mẹ chồng / vả mặt gia đấu thường khó tạo sự đồng cảm sâu rộng.

#### 2.2.3 Dã sử, truyền thuyết dân gian & bí ẩn triều đại (Folklore & Imperial Lore)
- **Cơ chế giữ chân:** Kích thích sự tò mò lịch sử và yếu tố kỳ bí (thâm cung bí sử, truyền thuyết lăng mộ). Tài sản thuộc phạm vi công cộng (public domain) nên an toàn bản quyền.
- **Thời lượng video tối ưu:** 15 đến 30 phút.
- **Thách thức:** Dễ rơi vào cảm giác bài giảng lịch sử khô khan nếu nhịp điệu kể chuyện và hình ảnh AI thiếu yếu tố điện ảnh hóa.

---

### 2.3 Mổ xẻ các Thể loại Vùng xám & Nội dung Độc hại (The Grey & Toxic Genres Dissection)

Nhiều người làm YouTube mới thường bị cám dỗ bởi các thể loại câu view nhanh. Dưới đây là giải phẫu dữ liệu về cái giá phải trả của từng thể loại:

#### 2.3.1 Tình dục trá hình, JAV, Sự thật ngành Porn, Tâm sự phòng the (Sensual Clickbait / Adult Lore)
- **Cơ chế hút view:** Đánh thẳng vào bản năng tò mò tình dục nguyên thủy. Dùng thumbnail hở hang, tiêu đề mập mờ, giọng đọc thì thầm. View có thể bùng nổ 500K – 2M view rất nhanh.
- **Cơ chế trừng phạt của Nền tảng (The Financial Trap, Fact, SRC-21):**
  1. *Bẫy Đô la vàng (Yellow Dollar - Limited Ads):* Theo quy định **YouTube Advertiser-Friendly Guidelines (Mục Adult Themes)**, các nhãn hàng lớn từ chối hiển thị quảng cáo. Doanh thu rơi 90%–98% (RPM tụt xuống chỉ còn **$0.01 – $0.03 / 1.000 view**). Video 1 triệu view chỉ thu về vỏn vẹn **$10 – $30 (~250.000đ – 750.000đ)**.
  2. *Gắn nhãn 18+ (Age-Restriction):* Thuật toán Computer Vision và NLP tự động quét hình ảnh và transcript. Khi bị dán nhãn 18+, video bị tước quyền xuất hiện trên trang chủ (Home/Browse). Kênh chết dần vì mất nguồn cấp traffic tự nhiên.
  3. *Nguy cơ xóa kênh:* Dính án phạt vi phạm nguyên tắc cộng đồng (Community Guidelines Strike), 3 gậy dẫn tới xóa sổ kênh và đóng băng vĩnh viễn tài khoản AdSense.

#### 2.3.2 Cứu hộ động vật dàn dựng (Staged Fake Animal Rescues)
- **Cơ chế hút view:** Đánh vào lòng trắc ẩn của con người bằng các cảnh chó con bị chôn sống, mèo bị trăn quấn, khỉ con bị bỏ rơi rồi xuất hiện người giải cứu.
- **Cơ chế trừng phạt của Nền tảng (The Lethal Trap, Assumption, SRC-20 ⚠️ nguồn chưa kiểm chứng):**
  1. *Chính sách Zero Tolerance:* Từ năm 2021, dưới sức ép của các tổ chức bảo vệ động vật quốc tế (PETA, Lady Freethinker), YouTube đã ban hành chính sách **Cấm hoàn toàn hành vi bạo hành động vật dàn dựng (Staged Animal Rescue Policy)**.
  2. *Hình phạt:* **One-strike termination (Xóa sổ kênh ngay lập tức, không cho phép phục hồi)**.
  3. *Rủi ro hình sự:* Vi phạm pháp luật hình sự về tội hành hạ động vật, đối mặt với nguy cơ bị điều tra pháp lý và tẩy chay toàn diện.

#### 2.3.3 Tin tức nhạt nhẽo phóng đại giật gân (Sensationalized Mundane News / Clickbait Rage-Bait)
- **Cơ chế hút view:** Lấy một sự việc đời thường rất nhạt nhẽo (hàng xóm cãi nhau vì bụi cây, người đi đường làm rơi ví), nhưng biên kịch giật tít như phim trinh thám Hollywood (*"Âm mưu kinh hoàng bị vạch trần...", "Cái bẫy chết người..."*), dùng giọng đọc gằn giọng nguy hiểm.
- **Cơ chế trừng phạt của Nền tảng (The Algorithmic Trap, Fact, SRC-22):**
  1. *Bẫy Thời lượng xem rớt đáy (Retention Drop-off):* Khán giả bấm vào vì tò mò, nhưng sau 15–30 giây nhận ra nội dung nhảm nhí, họ lập tức bấm thoát video (Retention < 15%–20%).
  2. *Hình phạt thuật toán (Clickbait Penalty):* Mô hình AI của YouTube (Google Gemini đánh giá Viewer Satisfaction) nhận diện tỷ lệ CTR cao bất thường nhưng thời lượng xem trung bình (AVD) cực thấp $\rightarrow$ Hệ thống lập tức gắn cờ **Misleading Metadata** và cắt đứt luồng phân phối (Dead Impressions).
  3. *Từ chối duyệt kiếm tiền:* Khi nộp đơn YPP, kênh bị từ chối với lý do: *"Inauthentic content / Sensationalism"*.

| Thể loại nội dung | Tốc độ View ban đầu | RPM & Kiếm tiền | Tỷ lệ sống sót kênh | Đánh giá cho Solo |
| :--- | :--- | :--- | :--- | :--- |
| **1. Tình dục trá hình / JAV / 18+** | Cực nhanh (Bùng nổ) | Rơi đáy ($0.01–$0.03 Đô vàng) | Dưới 10% (Trảm kênh/18+) | ❌ Tự sát tài chính |
| **2. Cứu hộ động vật dàn dựng** | Nhanh (Câu view bẩn) | Bị chặn 100% | 0% (One-strike ban vĩnh viễn) | ❌ Vi phạm hình sự & đạo đức |
| **3. Tin tức nhạt giật gân (Clickbait)** | Cao lúc đầu, rớt đáy | Rất thấp ($0.05–$0.15) | Dưới 20% (Bóp tương tác) | ❌ Lãng phí công sức |

---

### 2.4 Phản biện Hệ thống: Điểm mù Nguồn tư liệu (Sourcing), Tâm lý học Con người & Lợi thế Bất đối xứng

Khi đánh giá các ngách trỗi sinh từ thời đại AI (như *Analog Horror*, *Speculative Biology kiểu All Tomorrows*, *Dark Sci-Fi Paradoxes*), nếu chỉ nhìn vào **tốc độ dựng visual hạ nguồn (Downstream Production)** mà bỏ qua **Chuỗi cung ứng nguồn tư liệu thượng nguồn (Upstream Sourcing - Hệ thống con S1)** và **Tâm lý học hành vi khán giả**, dự án sẽ rơi vào 3 cái bẫy chiến lược nghiêm trọng:

#### 1. Bẫy Đứt gãy Nguồn tư liệu (Upstream Sourcing Starvation)
- **Thực tế của Analog Horror (Backrooms / SCP) & Speculative Biology (*All Tomorrows*):**
  - Không hề tồn tại một "mỏ văn bản thô khổng lồ cập nhật hàng ngày" cho các thể loại này.
  - Các kênh thành công ở phương Tây (Kane Pixels, Alex Kister, Alt Shift X) hoặc là các nhà làm phim 3D tự sáng작 cốt truyện từ đầu trong nhiều tháng, hoặc khai thác kho *SCP Wiki / All Tomorrows* vốn đã bị hàng trăm kênh tiếng Anh bản xứ cày nát suốt 10 năm qua.
  - **Giới hạn của AI (LLM):** AI cực kỳ xuất sắc trong việc **Dịch thuật, Bóc tách cấu trúc và Viết lại (Transformation)** từ một cốt truyện hay có sẵn; nhưng AI cực kỳ tệ khi phải **Tự bịa hoàn toàn một cốt truyện mới từ con số 0 (Zero-shot Fiction)**. Kịch bản do AI tự bịa sẽ rơi vào lối mòn sáo rỗng ("AI Slop"), bị khán giả Âu Mỹ phát hiện và thoát video ngay trong 30 giây đầu.

#### 2. Bẫy Nhờn Cảm Xúc trong Tâm lý học Con người (Psychological Desensitization)
Đánh giá lại 2026-11-03: hai "tầng" dưới đây là giả thuyết của người soạn; mô hình "limbic" đã lỗi thời và "không bao giờ chán" không suy ra được (xem [System Thinking §3.4](System-Thinking.md), PSY-1 và PSY-2). Phân chia sự chú ý dài hạn của con người thành 2 tầng:
- **Tầng Nhận thức Trừu tượng (Sci-Fi Lore / Hiệu ứng hù dọa VHS):** Kích thích sự tò mò trí tuệ ban đầu nhưng **thiếu nhân vật con người cụ thể (No Human Protagonist)** và **thiếu số phận thật**. Khán giả bị nhờn cảm xúc rất nhanh sau 2–3 video nhiễu sóng VHS giống nhau. Thực tế, trào lưu Analog Horror đã đạt đỉnh vào giai đoạn 2021–2023 và đang thoái trào mạnh.
- **Tầng Bản năng Sinh tồn & Xã hội Nguyên thủy (Limbic System — Sự thật, Sinh tồn, Tội ác, Công lý, Điều cấm kỵ):** Não bộ con người tiến hóa hàng trăm ngàn năm để luôn bị ám ảnh bởi các câu hỏi: *"Làm sao họ sống sót qua thảm họa đó?", "Kẻ thủ ác giấu mặt là ai?", "Chuyện kinh khủng gì đã thực sự xảy ra?"*. Đây là lý do các câu chuyện **Có thật về Con người (Real Human Stakes)** có quy mô khán giả (TAM) khổng lồ và người xem có thể nghe hàng ngày suốt nhiều năm không chán.

#### 3. Bẫy Đánh mất Lợi thế Bất đối xứng (Loss of Cross-Border Information Arbitrage)
- Nếu lấy nguồn tiếng Anh (Reddit, SCP Wiki, sách Sci-Fi phương Tây) để làm video tiếng Anh bán cho người Mỹ: Solo creator Việt Nam đang **lấy sở đoản đánh vào sở trường của hàng vạn creator bản xứ**.
- **Chiến lược Đại dương xanh Thực sự (Cross-Border Information Arbitrage):** Khai thác **Mỏ vàng tư liệu khổng lồ bị khóa sau bức tường ngôn ngữ tiếng Trung** (Zhihu, Bilibili, 8264.com, Weibo, Caixin — nơi 1 tỷ người dùng cập nhật hàng ngàn hồ sơ vụ việc, hồi ký sinh tồn, bí ẩn xã hội mỗi ngày mà phương Tây không thể đọc được) $\rightarrow$ Dùng AI chuyển ngữ và tái cấu trúc theo chuẩn **Western Documentary** để xuất khẩu sang thị trường Global Tier 1!

---

### 2.5 Bàn mổ xẻ 2 Nhóm Micro-Niches: "Thuần Phương Tây" vs "Bất Đối Xứng Xuyên Biên Giới"

#### Nhóm A: Các Micro-Niches Viễn tưởng / Kinh dị Thuần Phương Tây (Bị bác bỏ hoặc Hạ bậc vì thiếu nguồn)
1. **MN-1: Analog Horror & Anomaly Archives (Kiểu Backrooms / SCP / VHS):**
   - *Ưu điểm:* Dựng visual VHS tối giản rất nhanh (5–7h/video).
   - *Lý do bác bỏ làm hướng chính:* **Cạn nguồn tư liệu gốc (3.5/10)**; nguồn tiếng Anh đã bão hòa; thiếu nhân vật con người thật khiến khán giả chóng chán; tệp người xem nhỏ (chủ yếu thiếu niên mê game indie).
2. **MN-2: Speculative Biology (Kiểu *All Tomorrows*):**
   - *Ưu điểm:* RPM cao ($6–$12), viral mạnh nếu làm xuất sắc.
   - *Lý do bác bỏ cho Solo:* **Cạn nguồn tư liệu (3.0/10)** (chỉ có vài đầu sách kinh điển đã bị làm nát); thời gian làm visual AI quá nặng (12–16h/video), vượt trần C3.
3. **MN-3: Dark Sci-Fi Paradoxes (Fermi, Roko's Basilisk):**
   - *Ưu điểm:* Khán giả trí thức Âu Mỹ, RPM cao ($5–$10), dễ làm visual trừu tượng.
   - *Rủi ro hệ thống:* Tổng số nghịch lý khoa học/triết học kinh điển chỉ có khoảng 30–50 chủ đề. Sau 30 video kênh sẽ chạm đáy nguồn tư liệu và phải cạnh tranh trực diện với các gã khổng lồ bản xứ (Kurzgesagt, Aperture, Exurb1a).

#### Nhóm B: Các "Ngách trong ngách Bất đối xứng" (Asymmetric Micro-Niches — Nguồn Á Đông độc quyền + Đóng gói Global Tier 1)

##### 1. [AMN-1: Extreme Survival & Uncharted Disasters](../../../Niches/AMN-1_Extreme-Survival/Niche.md) (Hồ sơ Thảm họa Sinh tồn & Những Chuyến Thám hiểm Tử thần Có thật)
- **Hồ sơ chuyên sâu (Sourcing Spike & Competitor Teardown):** Xem chi tiết tại **[AMN-1_Extreme-Survival-Disasters.md](../../../Niches/AMN-1_Extreme-Survival/Niche.md)**.
- **Khái niệm:** Tái hiện từng giờ các vụ tai nạn thám hiểm, mắc kẹt hang động ngầm, lạc trên núi tuyết tử thần (như cung đường cấm Ngao Thái - Ao-Tai Line ở Tần Lĩnh nơi hàng chục phượt thủ bỏ mạng, thảm họa Ultra-Marathon Bạch Ngân, tai nạn lặn hang Karst Quảng Tây) dựa trên biên bản cứu hộ và hồi ký người sống sót (Assumption, SRC-24 ⚠️ nguồn chưa kiểm chứng).
- **Nguồn tư liệu đầu vào (Sourcing = 9.5/10):** Kho tư liệu khổng lồ, chi tiết từng phút trên **diễn đàn 8264.com (cộng đồng outdoor lớn nhất Trung Quốc), Zhihu, Bilibili** hoàn toàn chưa từng được dịch sang tiếng Anh.
- **Tâm lý học con người (Psychology = 9.5/10):** Đánh trực diện vào **Bản năng Sinh tồn Nguyên thủy (Primal Survival Instinct)**. Khán giả bị cuốn vào từng quyết định sống còn (*"Nếu rẽ trái ở phút thứ 15, họ đã không chết cóng"*). Các kênh tương tự ở phương Tây (*Scary Interesting* 2.05M sub, *Fatal Breakdown* 249K sub) đạt hàng trăm triệu view với retention >55%.
- **An toàn Quảng cáo & Sản xuất AI (Solo = 9.0/10):**
  - **Khả năng giữ Đô la xanh (Assumption, chưa kiểm chứng):** chủ đề thảm họa thiên nhiên và sinh tồn không có tình dục hay giết người máu me, nên nhiều khả năng ít bị giới hạn quảng cáo hơn nhóm tội phạm. Tuy vậy chính [YouTube-Policies-Compliance](YouTube-Policies-Compliance.md) §6 nói chủ đề tai nạn và thảm họa dễ rơi vào nhóm "Sensitive events"; kết quả thật chỉ biết sau khi tải video lên (S-5). RPM \$5.00 – \$9.50 / 1.000 view là con số chưa có nguồn hợp lệ (SRC-24 ⚠️).
  - **Visual AI (Assumption, chưa thử):** cảnh rộng, bóng người nhỏ và quay lưng ít lộ lỗi khuôn mặt hơn ảnh cận mặt, nhưng chưa có ảnh nào được tạo và kiểm tra. Thời gian sản xuất 6–8 giờ/video là ước tính, chưa đo (S-4).

##### 2. [AMN-2: Dark Asian Investigative Archives](../../../Niches/AMN-2_Dark-Asian-Investigative/Niche.md) (Hồ sơ Điều tra & Những Vụ việc Kỳ dị Có thật tại Châu Á)
- **Hồ sơ chuyên sâu (Sourcing Spike & Competitor Teardown):** Xem chi tiết tại **[AMN-2_Dark-Asian-Investigative.md](../../../Niches/AMN-2_Dark-Asian-Investigative/Niche.md)**.
- **Khái niệm:** Không làm tin án mạng thông thường, mà tập trung vào **những vụ án tâm lý học kỳ dị, những vụ mất tích bí ẩn không lời giải, các vụ án truy lùng bằng đột phá pháp y DNA kéo dài hàng chục năm tại Trung Quốc/Đông Á**, được kể theo phong cách phim tài liệu điều tra phương Tây (*Western Noir Documentary*) (Assumption, SRC-25 ⚠️ nguồn chưa kiểm chứng).
- **Nguồn tư liệu đầu vào (Sourcing = 9.5/10):** Hàng chục ngàn hồ sơ phóng sự điều tra dài trên **Jizhou Studio (极昼工作室), Sanlian Lifeweek (三联生活周刊), 剥洋葱, Zhihu, Bilibili (M档案, 脑洞乌托邦)** được cập nhật mới mỗi tuần.
- **Tâm lý học con người (Psychology = 9.5/10):** Kích hoạt sự tò mò về "Bức màn bí mật phương Đông" kết hợp với tâm lý giải mã tội ác (*Dark Asia with Megan* 1.29M sub, *KyotoRobato* 220K sub faceless). Tệp khán giả True Crime / Mystery Âu Mỹ (độ tuổi 25–54) có thói quen cày video dài 20–40 phút mỗi tối.
- **Sản xuất AI & Kinh tế (Solo = 8.5/10):** Kịch bản có sẵn sườn sự thật, LLM chỉ việc chuyển ngữ và viết lại theo cấu trúc điều tra; visual dùng phong cách hồ sơ lưu trữ, ảnh hiện trường phục dựng ánh sáng mờ ảo (Noir Silhouette style). RPM đạt **$4.50 – $8.50 / 1.000 view**.

##### 3. AMN-3: Oriental Rules Horror & Cursed Urban Lore (Truyền thuyết "Quy tắc Quái đản" & Kinh dị Logic Phương Đông xuất khẩu Global)
- **Khái niệm:** Khai thác trào lưu **Guize Guaitan (规则怪谈 — Kinh dị Quy tắc)** đang làm mưa làm gió tại Trung Quốc: Nhân vật tỉnh dậy ở một nơi bình thường (chuyến tàu đêm, bệnh viện, sở thú) và phát hiện một tờ giấy ghi các quy tắc sinh tồn kỳ quái mang tính sống còn và mâu thuẫn logic với nhau.
- **Nguồn tư liệu đầu vào (Sourcing = 9.0/10):** Hàng vạn truyện *Guize Guaitan* và kinh dị đô thị ngắn cực kỳ thông minh trên Zhihu Điểm Tuyển, Bilibili, Lofter. Ở phương Tây, ngách `r/RulesHorror` rất được yêu thích nhưng chưa có kênh YouTube lớn nào khai thác kho tàng kịch bản đỉnh cao từ Trung Quốc.
- **Tâm lý học con người (Psychology = 8.0/10):** Kết hợp giữa cảm giác rùng rợn và **Trò chơi Giải đố Logic (Intellectual Puzzle)** — khán giả phải căng não tìm xem quy tắc nào là thật, quy tắc nào là bẫy của quỷ dữ.
- **Sản xuất AI & Kinh tế (Solo = 9.0/10):** Thời gian làm cực nhanh (5–7h/video), visual kết hợp phong cách Analog Horror tối giản nhưng có cốt truyện sắc bén chống lưng. RPM đạt **$4.00 – $7.50 / 1.000 view**.

---

### 2.6 Ma trận Đánh giá Có Trọng số Toàn diện (5 Trụ cột: Bổ sung Nguồn tư liệu & Tâm lý học)

> **Lưu ý về độ tin cậy (rà soát 2026-11-02):** mọi điểm trong ma trận dưới đây là **nhận định chủ quan của người soạn**, chưa có phương pháp chấm và chưa đo. Trọng số 25% cho Nguồn và 25% cho Tâm lý cũng là lựa chọn của người soạn. Chênh lệch giữa AMN-1 (9.25) và AMN-2 (9.00) quá nhỏ để chứng minh thứ hạng. Quyết định chọn ngách thuộc về owner ([D-002](../../../Decisions/D-002_select-amn1-extreme-survival-niche.md)); cơ sở của nó là các nhận định này và các nguồn ⚠️, nên cần được kiểm chứng ở De-risk bằng số đo thật.

Ma trận mới được nâng cấp lên **5 tiêu chí** nhằm bổ sung hai điểm mù thượng nguồn và tâm lý học:
- **C1: Sourcing & Information Arbitrage (Độ dồi dào nguồn tư liệu & Lợi thế độc quyền ngôn ngữ): 25%**
- **C2: Human Psychology & Market Depth (Đánh trúng bản năng con người & Độ lớn tệp khán giả): 25%**
- **C3: Solo Production Feasibility (Khả thi sản xuất Solo $\le 14$h/tuần, tối ưu với AI): 20%**
- **C4: RPM & Advertiser Safety (Doanh thu Global Tier 1 & An toàn Đô la xanh): 15%**
- **C5: Retention & Evergreen Asset (Tỷ lệ giữ chân & Tích lũy thư viện tài sản dài hạn): 15%**

*(Công thức điểm tổng kết: $\text{Score} = C1 \times 0.25 + C2 \times 0.25 + C3 \times 0.20 + C4 \times 0.15 + C5 \times 0.15$)*

#### Bảng 1A: Đánh giá Thượng nguồn (Nguồn tư liệu, Tâm lý học) & Khả thi Solo (Thang điểm 1–10)

| Thể loại / Micro-Niche | C1: Nguồn (25%) | C2: Tâm lý (25%) | C3: Solo (20%) | Nhận định Phản biện Hệ thống |
| :--- | :-: | :-: | :-: | :--- |
| **AMN-1: Extreme Survival & Disasters** | **9.5** | **9.5** | **9.0** | Mỏ nguồn tiếng Trung vô tận; bản năng sinh tồn cực mạnh |
| **AMN-2: Dark Asian Investigative** | **9.5** | **9.5** | **8.5** | Kho kỳ án/bí ẩn xã hội khổng lồ; khán giả nghe nghiện |
| **AMN-3: Oriental Rules Horror** | **9.0** | **8.0** | **9.0** | Nguồn Zhihu/Bilibili cực lớn; giải đố cuốn hút, dựng nhanh |
| **MN-3: Dark Sci-Fi Paradoxes** | 4.5 | 6.5 | 8.5 | Nguồn hẹp (~40 chủ đề); dễ cạn ý tưởng sau 3 tháng |
| **MN-1: Analog Horror thuần Tây** | 3.5 | 4.5 | 9.5 | **Bẫy ảo tưởng:** Dựng nhanh nhưng cạn nguồn, chóng chán |
| **MN-2: Speculative Bio (*All Tomorrows*)**| 3.0 | 6.0 | 4.5 | **Bác bỏ:** Không có nguồn mới, làm visual AI quá tải |
| **Zhihu Drama (Thị trường nội địa VN)** | 9.5 | 8.0 | 8.5 | Nguồn dồi dào nhưng kẹt ở thị trường RPM thấp |

#### Bảng 1B: Đánh giá Hạ nguồn (RPM, Tài sản) & Bảng Xếp hạng Chiến lược Chung cuộc

| Hạng | Thể loại / Micro-Niche | C4: RPM (15%) | C5: Asset (15%) | Tổng điểm (Weighted) |
| :-: | :--- | :-: | :-: | :-: |
| 🥇 **1** | **AMN-1: Extreme Survival & Uncharted Disasters** | **9.0** | **9.0** | **9.25 / 10** |
| 🥈 **2** | **AMN-2: Dark Asian Investigative Archives** | **8.0** | **9.0** | **9.00 / 10** |
| 🥉 **3** | **AMN-3: Oriental Rules Horror & Urban Lore** | **7.5** | **8.0** | **8.38 / 10** |
| 4 | **Zhihu Drama (Thị trường nội địa VN)** | 2.0 | 5.0 | **7.13 / 10** |
| 5 | **MN-3: Dark Sci-Fi Paradoxes (Thuần Tây)** | 8.5 | 7.5 | **6.85 / 10** |
| 6 | **MN-1: Analog Horror thuần Tây (Backrooms/SCP)**| 7.0 | 5.0 | **5.70 / 10** |
| 7 | **MN-2: Speculative Biology (*All Tomorrows*)** | 8.5 | 7.5 | **5.55 / 10** |

---

### 2.7 Kết luận Phản biện & Đề xuất "Ngách Sáng Nhất" Đã Khử Điểm Mù

Sau khi đưa **Trọng số Nguồn tư liệu (25%)** và **Tâm lý học Con người (25%)** vào bàn cân, bảng xếp hạng đã đảo chiều hoàn toàn so với đánh giá bề nổi ban đầu:

1. **Bác bỏ các ngách *Analog Horror thuần Tây* (rớt xuống 5.70) và *All Tomorrows* (rớt xuống 5.55):**
   Dù nhìn có vẻ "hợp thời đại AI", nhưng chúng vi phạm nguyên tắc sống còn của hệ thống sản xuất: **Không có nguồn nguyên liệu đầu vào bền vững** và **thiếu câu chuyện con người thật để giữ chân đại chúng**.

2. **Chốt Quán quân Thực chiến: Chiến lược "Cross-Border Information Arbitrage" (Chênh lệch Thông tin Xuyên biên giới) với 2 mũi nhọn:**
   - **Mũi nhọn số 1 (`AMN-1` — Điểm: 9.25): Extreme Survival & Uncharted Asian Disasters (Hồ sơ Thảm họa Sinh tồn & Thám hiểm Tử thần)**
     - *Tại sao đây là "Ngách Vàng" cho Solo Creator?*
       1. **Nguồn vô tận & Độc quyền:** Hàng ngàn hồ sơ tai nạn leo núi, thám hiểm hang động, sinh tồn khắc nghiệt trên `8264.com`, `Zhihu`, `Bilibili` chưa từng xuất hiện bằng tiếng Anh.
       2. **Tâm lý học đỉnh cao:** Con người không thể rời mắt khỏi câu chuyện một nhóm người mắc kẹt trong bão tuyết hay hang sâu và từng quyết định dẫn đến cái chết hoặc sự sống.
       3. **Giả định về hình ảnh AI:** cảnh thiên nhiên rộng, bản đồ 3D và bóng người nhỏ có thể làm bằng AI mà ít lỗi hơn ảnh cận người; chưa kiểm tra bằng ảnh thật.
       4. **Giả định về Đô la xanh và RPM ($5.00–$9.50, chưa có nguồn hợp lệ):** chủ đề khám phá và sinh tồn có thể ít bị giới hạn quảng cáo hơn tội phạm, nhưng điều này chưa được kiểm chứng; chủ đề tai nạn có thể bị xếp vào "Sensitive events".
   - **Mũi nhọn số 2 (`AMN-2` — Điểm: 9.00): Dark Asian Investigative Archives (Hồ sơ Điều tra & Bí ẩn Kỳ dị Có thật tại Châu Á)**
     - Dùng chính mỏ tư liệu Zhihu/Bilibili mà dự án đã có lợi thế, nhưng thay vì làm cho thị trường Việt Nam (RPM $0.25) hay làm chuyện gia đình vụn vặt, ta lọc riêng **các vụ việc điều tra kỳ dị, bí ẩn đô thị, mất tích không lời giải** và đóng gói thành **English Investigative Documentary** bán cho khán giả Âu Mỹ (RPM $4.50–$8.50).

---

### 2.8 Sau khi bỏ AMN-1: đối chiếu ứng viên theo đúng khung ở trên (D-011)

AMN-1 bị bỏ vì hình ảnh cần toạ độ chính xác ([D-011](../../../Decisions/D-011_drop-amn1-and-reopen-niche-selection.md), [DS-15](#9-findings-and-the-unknowns-for-de-risk)). Ứng viên mới được đo bằng cùng bộ đánh giá của mục này: ma trận 5 trụ cột (§2.6), ba bẫy hệ thống (§2.4), năm bẫy TR-1 đến TR-5 (§4), Strategy 1 (§5) và quy chuẩn tuân thủ (§8).

| Ứng viên | Hồ sơ | Kết quả đối chiếu |
| :--- | :--- | :--- |
| **AMN-4 Chinese History Retold** (Dã sử và bí ẩn triều đại ở §2.2.3, nay làm thành ngách trong ngách: một vòng sự kiện trong chính sử) | [Niche.md](../../../Niches/AMN-4_Chinese-History-Retold/Niche.md) | Đạt ở nguồn (3.213 quyển, SRC-79), bức tường ngôn ngữ (chỉ *Sử ký* đang được dịch trọn, SRC-79, SRC-80), an toàn người thật, tài sản dài hạn. Chưa biết: độ phủ tiếng Anh theo chủ đề, đối thủ, RPM, giờ làm mỗi video, dịch Hán văn cổ. Cần ngoại lệ "3 nguồn sạch" để dùng ảnh CC0 của The Met (SRC-76) |
| AMN-2 Dark Asian Investigative | [Niche.md](../../../Niches/AMN-2_Dark-Asian-Investigative/Niche.md) | Dự phòng; rủi ro người thật và quảng cáo ([Crime-Niche-Visual-Sourcing](Crime-Niche-Visual-Sourcing.md)); bài thử T-B đã soạn |

Điểm số cũ (§2.6) không áp dụng cho AMN-4: chủ quan và chưa có số đo. Quyết định chọn ngách là việc của owner.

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

## 4. Survivorship bias & post-mortem analysis — the 5 mortal traps (TR-1 to TR-5)

Nghiên cứu các kênh bị tắt kiếm tiền hoặc bỏ cuộc trên diễn đàn creator (`r/PartneredYoutube`, `r/NewTubers`) làm sáng tỏ 5 cái bẫy chết người (Assumption, SRC-15 ⚠️ nguồn chưa kiểm chứng):

| ID | Bẫy chết người (Mortal trap) | Cơ chế thất bại | Cách YouTube-Plan phòng ngừa |
| :--- | :--- | :--- | :--- |
| **TR-1** | **Lazy aggregation (Nội dung tái sử dụng)** | Đọc bản dịch thô đè lên clip Douyin cắt ghép hoặc video stock có sẵn; bị thuật toán quét C5 b từ chối duyệt YPP hoặc tắt kiếm tiền trong các đợt quét. | Viết lại kịch bản nguyên bản (C1); tạo visual art mới hoàn toàn; không dùng footage gốc. |
| **TR-2** | **Template overlap (Nội dung không trung thực)** | Dùng giọng AI mặc định phổ biến của CapCut, prompt mẫu rập khuôn hoặc video template trùng lặp với hàng ngàn kênh khác; bị phân loại là spam hàng loạt (C5 c). | Thiết kế prompt riêng tạo văn phong độc đáo; tinh chỉnh nhịp ngắt giọng AI bằng dấu câu thủ công; tạo visual seed riêng biệt. |
| **TR-3** | **Outlier emulation (Kiệt sức do over-scope)** | Solo creator cố gắng bắt chước quy mô của Tra Án hay Stephanie Soo bằng cách dựng video 45–60 phút với hàng trăm cảnh cắt; kiệt sức sau 3–4 tuần mà không có view. | Giới hạn dung lượng từ 8–15 phút (1.500–2.500 từ), sử dụng quy trình sản xuất 5 bước khớp với quỹ thời gian của owner (C3). |
| **TR-4** | **Translation theft (Dính gậy bản quyền dịch thuật)** | Lấy lại các bản dịch tiếng Việt có sẵn trên Facebook, TikTok hay Wattpad thay vì dịch từ văn bản tiếng Trung gốc; bị người dịch tại Việt Nam đánh gậy bản quyền DMCA sập kênh (R-2). | Khai thác trực tiếp từ các nền tảng tiếng Trung (Zhihu, Douyin, Bilibili) qua công cụ dịch tự động (A4, G5), không qua bản dịch trung gian. |
| **TR-5** | **The flatline panic (Đổi chủ đề hỗn loạn)** | Hoảng loạn trong giai đoạn 1–3 tháng đầu (<100 view) rồi liên tục đổi thể loại mỗi tuần; thuật toán không thể phân loại được tệp khán giả phù hợp. | Cam kết nhất quán một cụm 15–20 video trong thể loại đã chọn trước khi đánh giá hiệu quả đề xuất browse. |

---

## 5. Strategic alternative analysis — Original Remake Asset (Strategy 1) vs Disposable Churn & Burn (Strategy 2)

*Bản phân tích toàn cảnh kiến trúc 4 trụ cột (Interconnectedness, Feedback Loops, Causality & Delays, Stocks and Flows) xem chi tiết tại [System Thinking](System-Thinking.md).*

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

## 6. The production chain & technology benchmark (G4 & C2)

Sau khi chốt quyết định [D-002](../../../Decisions/D-002_select-amn1-extreme-survival-niche.md) lựa chọn ngách **AMN-1 (Extreme Survival & Uncharted Disasters)**, nghiên cứu tại [AI-Tools-Benchmark.md](AI-Tools-Benchmark.md) khảo sát không gian giải pháp và **đề xuất** bộ công cụ cho solo creator. Giá và điều khoản đã kiểm tra trên trang chính thức (2026-11-02); các đánh giá chất lượng chưa chạy thử và chưa đo, và mọi lựa chọn chờ owner duyệt (ElevenLabs Starter đã được owner mua, [D-006](../../../Decisions/D-006_use-elevenlabs-starter-for-pilot.md)):

### 6.1 Dây chuyền sản xuất 6 mắt xích cho ngách AMN-1
1. **Khâu 1: Khai thác Dữ kiện & Trích xuất Fact chống Hallucination (S0 & S1):**
   - *Vấn đề:* Báo cáo tai nạn dã ngoại tiếng Trung chứa nhiều tiếng lóng và số liệu thời tiết/độ cao phức tạp; chủ dự án không biết tiếng Trung (Q-006).
   - *Giải pháp lựa chọn (đề xuất):* **DeepSeek API**. Dùng để dịch và trích xuất thô tiếng Trung; độ chính xác chưa đo, nên mọi con số phải được đối chiếu với nguồn gốc (bài học từ S-1). Giá hiện hành: [Benchmark §3](AI-Tools-Benchmark.md) (Fact, SRC-48).
2. **Khâu 2: Viết Kịch bản Phim Tài liệu 15–20 phút (S2):**
   - *Vấn đề:* Biến dữ kiện thô thành câu chuyện 3 hồi lôi cuốn khán giả Âu Mỹ với Hook 30s đầu.
   - *Giải pháp lựa chọn (đề xuất):* **Claude**. Viết kịch bản tiếng Anh từ bảng dữ kiện đã có nguồn; vẫn có thể sai số liệu nên phải đối chiếu lại bảng dữ kiện. Giá hiện hành: [Benchmark §4](AI-Tools-Benchmark.md) (Fact, SRC-49).
3. **Khâu 3: Thuyết minh Voiceover AI (S3):**
   - *Vấn đề:* Âm sắc uy nghiêm, nhịp điệu chậm rãi (135–150 wpm), đạt chuẩn phát thanh quốc tế (-14 LUFS).
   - *Giải pháp lựa chọn:* **ElevenLabs (Fact về giá, SRC-27)**. Giọng Adam đã được owner chọn và nghe thử ([D-006](../../../Decisions/D-006_use-elevenlabs-starter-for-pilot.md)). Giá niêm yết: Starter $6/tháng (tháng đầu $1), Creator $22/tháng (tháng đầu $11).
4. **Khâu 4: Bản đồ Vệ tinh 3D & Sa bàn Độ cao (S3):**
   - *Vấn đề:* Tái hiện cung đường hiểm trở, vực sâu mà không tốn hàng chục giờ dựng Blender và không vi phạm bản quyền.
   - *Giải pháp lựa chọn:* **Google Earth Studio (Fact về điều khoản, SRC-28)**. Video giải trí hoặc giáo dục có kiếm tiền không cần xin phép nhưng phải ghi nguồn trên màn hình; cấm dùng để quảng bá hoặc bán sản phẩm; cần xin quyền truy cập. Thời gian 30–45 phút là mục tiêu, chưa đo. Kết hợp sơ đồ mặt cắt độ cao (Elevation Profile) vẽ trên DaVinci.
5. **Khâu 5: Hình ảnh Minh họa Nghệ thuật Bầu không khí (S3):**
   - *Vấn đề:* Tái hiện không khí bão tuyết, đêm lạnh mà tuyệt đối KHÔNG dùng ảnh chụp báo chí có bản quyền (C1, R-2).
   - *Giải pháp lựa chọn:* **Midjourney Basic ($10/tháng, Fact, SRC-29; công cụ chưa được owner duyệt)**. Tạo 30–40 ảnh cinematic u tối/video (~120–160 ảnh/tháng). Tùy chọn tiết kiệm: Flux.1 qua SeaArt ($0–$5/tháng).
6. **Khâu 6: Dựng phim, Chỉnh màu & Xử lý Âm thanh (S3):**
   - *Vấn đề:* Chuẩn hóa âm thanh -14 LUFS, cân bằng BGM -18dB và chỉnh tone màu tài liệu u tối.
   - *Giải pháp lựa chọn:* **DaVinci Resolve Free (Blackmagic Design, Fact, SRC-30)**. Có bản Free ($0). Việc bản Free đủ cho nhu cầu của ta (ví dụ chuẩn -14 LUFS) chưa được kiểm chứng.

### 6.2 Bảng dự toán ngân sách công cụ hàng tháng (Clarify C2)
Chi tiết tại [AI-Tools-Benchmark.md](AI-Tools-Benchmark.md):
- **Phương án A (Lean / Budget Stack — Thử nghiệm Pilot Gate 3):** **~$12,5 / tháng** (ước tính; chỉ ElevenLabs là giá đã kiểm tra, xem Benchmark §9). Bản trước ghi $22.
- **Phương án B (Standard / Pro Stack — Vận hành Hàng loạt Gate 5):** **~$53 / tháng** (Claude, ElevenLabs, Midjourney là giá đã kiểm tra; DeepSeek là ước tính). Tỷ lệ so với doanh thu chưa tính được vì RPM chưa có nguồn hợp lệ. Cả hai chờ owner duyệt (Q-002).

---

## 7. Verification — growth mechanics & algorithm signals (G7)

Rà soát 2026-11-03: bản trước ghi ba "cơ chế" là Fact, SRC-7, nhưng trang SRC-7 không nêu các ngưỡng đó. Hiện tại:
1. **Giữ chân 30 giây đầu.** Fact (SRC-56): báo cáo Audience retention có chỉ số "Intro", tỷ lệ khán giả còn xem sau 30 giây đầu; Intro cao có thể nghĩa là nội dung khớp kỳ vọng từ tiêu đề và hình thu nhỏ. Assumption, không có nguồn: ngưỡng 65% và việc "YouTube ngừng phân phối thử nghiệm" nếu dưới ngưỡng đó.
2. **Thời lượng xem trung bình.** Assumption, không có nguồn: mốc 45%–50% "liên tục kích hoạt đề xuất tự nhiên". SRC-7 chỉ nói hệ thống gợi ý nhằm đáp ứng nhu cầu và làm người xem hài lòng, dùng hành vi xem, đánh giá, khảo sát hài lòng và uy tín kênh.
3. **Quảng cáo giữa video.** Fact (SRC-57): video kiếm tiền dài từ 8 phút trở lên có thể bật quảng cáo giữa video. Assumption, không có nguồn: mức tăng RPM "gấp 2 đến 3 lần".

---

## 8. YouTube policies, copyright & AI disclosure compliance (C5, A1, A2, R-2)

Chi tiết quy chuẩn tuân thủ chính sách nền tảng xem tại [YouTube-Policies-Compliance.md](YouTube-Policies-Compliance.md). Để hóa giải triệt để các rủi ro bị từ chối kiếm tiền (R-1), ăn gậy bản quyền (R-2), và dính Đô la vàng (SRC-21) trong ngách `AMN-1`, dự án thiết lập 4 trụ cột tuân thủ:

1. **Quy chuẩn Chuyển hóa 4 Lớp (Transformative Protocol chống Reused Content):**
   - *Lớp 1:* Kịch bản tiếng Anh viết mới 100% theo cấu trúc 3 hồi tài liệu kịch tính.
   - *Lớp 2:* Mô phỏng không gian sa bàn 3D bằng Google Earth Studio và sơ đồ mặt cắt độ cao.
   - *Lớp 3:* Phân tích khoa học sinh tồn & bệnh học dã ngoại (*Hypothermia, Paradoxical Undressing*).
   - *Lớp 4:* Thuyết minh điện ảnh bespoke (ElevenLabs) kết hợp thiết kế âm trường đa tầng.
2. **Kỷ luật Thép 3 Nguồn Tài nguyên Hợp pháp (Zero External Images & Zero Copyright Strike):**
   - Chỉ sử dụng 3 nguồn: (1) Google Earth Studio có hiển thị attribution; (2) AI Visuals (Midjourney/Flux) có bản quyền thương mại; (3) SFX/BGM bản quyền sạch từ YouTube Library và DaVinci Fairlight.
   - Cấm tuyệt đối tải ảnh báo chí, ảnh cứu hộ Weibo/Baidu hoặc video hiện trường của bên thứ ba.
3. **Chiến lược Khai báo Nhãn AI Minh bạch (Artistic Framing & Studio Disclosure):**
   - Định vị phong cách hình ảnh là *Dark Cinematic Concept Art*, kết hợp tuyên bố miễn trừ trách nhiệm (Disclaimer) minh bạch trong phần mô tả video. Không giả mạo ảnh chụp hiện trường, không kích hoạt nhãn cảnh báo nặng nề của YouTube.
4. **Cẩm nang Bảo vệ Đô la Xanh (Green Dollar Preservation):**
   - Áp dụng *Quy tắc 30 giây đầu* (tuyệt đối không nhắc từ ngữ chết chóc, tử vong trong 30s đầu).
   - Sử dụng Sổ tay từ vựng khoa học dã ngoại thay thế từ ngữ nhạy cảm và áp dụng bộ lọc hình ảnh không máu me rùng rợn.

---

## 9. Findings and the unknowns for De-risk

| ID | Phát hiện (Finding) | Tác động tới dự án | Chứng minh bằng |
| :--- | :--- | :--- | :--- |
| DS-1 | Kỳ án và drama trả thù Zhihu đạt tỷ lệ giữ chân watch time cao nhất trong các ngách truyện Trung Quốc trên YouTube. | Khẳng định định hướng G1 tập trung vào trinh thám kỳ án và drama. | Dữ liệu kênh thực tế SRC-11 |
| DS-2 | RPM thị trường tiếng Anh ($2.50–$6.00) cao gấp 6–15 lần Việt Nam ($0.10–$0.50), nhưng đòi hỏi kịch bản ngữ điệu bản xứ. | Làm rõ bài toán G2; pilot video sẽ đo đạc tính khả thi. | Dữ liệu nhân khẩu học SRC-12, SRC-13 |
| DS-3 | Video dài (8–15 phút) là điều kiện bắt buộc để đạt mốc 8.000 watch hours; Shorts đóng vai trò phễu kéo khán giả. | Xác nhận chiến lược hybrid định dạng cho G3. | Ngưỡng điều kiện C5 & SRC-7 |
| DS-4 | YouTube yêu cầu kịch bản remake phải có sự biến đổi đáng kể so với bản gốc để tránh án phạt Reused Content. | Đòi hỏi checklist viết kịch bản chặt chẽ (C1, A1). | Nghiên cứu sâu trong EPIC-001B3 |
| DS-5 | Thời gian từ số 0 đến khi bật kiếm tiền cần một cụm 15–30 video trong 5–12 tháng; hiện tượng flatline tháng 1–3 là bình thường. | Chuẩn hóa tiến độ và ngăn ngừa tâm lý hoảng loạn sớm. | Dữ liệu hồi cứu creator SRC-14 |
| DS-6 | Giai đoạn Cold Start cần tiêu đề Search-First và tập trung cụm ngách thay vì làm clickbait trang chủ chung chung. | Định hướng chiến lược đặt tiêu đề và làm thumbnail ban đầu. | Dữ liệu hồi cứu creator SRC-14 |
| DS-7 | 5 cái bẫy chết người (TR-1 đến TR-5) là nguyên nhân chính khiến phần lớn các kênh AI storytelling thất bại. | Thiết lập các nguyên tắc phòng ngừa bắt buộc khi sản xuất. | Dữ liệu post-mortem creator SRC-15 |
| DS-8 | Mô hình Churn & Burn đối mặt với bẫy giữ tiền AdSense (trễ 21–56 ngày) và tỷ lệ chết kênh cao (>85%), khiến con số 200 triệu tháng thứ 3 bất khả thi cho solo creator. | Khẳng định Strategy 1 là lựa chọn khả thi duy nhất bảo toàn danh tính AdSense. | Dữ liệu SRC-12, SRC-16, SRC-17, SRC-18 |
| DS-9 | Các thể loại vùng xám (18+, tin nhảm giật gân) và độc hại (cứu hộ dàn dựng) dẫn đến bẫy Đô la vàng, mất 90%–98% doanh thu hoặc bị xóa sổ kênh ngay lập tức. | Loại bỏ triệt để các ý tưởng làm nội dung bẩn/vùng xám. | Dữ liệu chính sách SRC-20, SRC-21, SRC-22 |
| DS-10 | Các ngách Analog Horror thuần phương Tây (5.70) và Speculative Biology (5.55) bị bác bỏ vì cạn nguồn tư liệu đầu vào và hiệu ứng nhờn cảm xúc tâm lý học. | Ngăn chặn bẫy chọn ngách chỉ nhìn vào độ dễ dựng visual mà quên chuỗi cung ứng nguồn (S1). | Phân tích phản biện §2.4 & Ma trận 5 trụ cột §2.6 |
| DS-11 | Chiến lược 'Chênh lệch thông tin xuyên biên giới' (lấy mỏ tư liệu sinh tồn/kỳ án tiếng Trung xuất khẩu thành Documentary tiếng Anh) được người soạn chấm cao nhất trong ma trận chủ quan: AMN-1 (9.25) và AMN-2 (9.00); đây không phải số đo. | Xác lập hướng đi đại dương xanh bền vững cho kênh Global Tier 1. | Ma trận đánh giá 5 trụ cột §2.6 & SRC-11, SRC-23 |
| DS-12 | Bộ công cụ sản xuất đa phương thức AMN-1 (DeepSeek trích xuất fact + Claude viết script + ElevenLabs voice + Google Earth Studio 3D map + DaVinci Resolve) được đề xuất với chi phí ước tính $12,5–$53/tháng (Benchmark §9, một phần là ước tính) và quỹ thời gian <= 14h/tuần là mục tiêu; chưa được kiểm chứng, chờ số đo ở De-risk (S-4). | Giải quyết bài toán G4 và định hình hạn mức C2; sẵn sàng làm pilot video trong De-risk. | Nghiên cứu benchmark AI-Tools-Benchmark.md & SRC-26 đến SRC-30 |
| DS-13 | Quy chuẩn chuyển hóa 4 lớp, kỷ luật 3 nguồn tài nguyên sạch và cẩm nang từ khóa dã ngoại nhằm giảm rủi ro Reused Content và Copyright Strike và hỗ trợ giữ Đô la Xanh; không bảo đảm tuyệt đối, kết quả thật chỉ có ở S-5. | Hoàn thành rà soát chính sách C5, A1, A2, R-2; sẵn sàng áp dụng vào kịch bản Pilot. | Nghiên cứu YouTube-Policies-Compliance.md, SRC-5, SRC-6, SRC-8, SRC-21 |
| DS-14 | Ngách dự phòng kiểu "án Châu Á" (như AMN-2, ví dụ kênh Tra Án mà owner nêu 2026-11-03): chưa đủ bằng chứng để chọn; mình không đọc được trang kênh (YouTube chỉ trả tên), nên chưa biết ngôn ngữ, số liệu hay cách làm của kênh đó. Rủi ro riêng so với AMN-1: người thật bị nêu tên (nạn nhân, nghi phạm), chính sách bạo lực và "emotionally manipulative formulas" (SRC-5, SRC-21), tin vụ án do AI bịa (một bản tin năm 2025 chỉ qua kết quả tìm kiếm, chưa mở). Ưu điểm: dùng được cùng quy trình, công cụ và cách lập bảng dữ kiện. Đề xuất: giữ AMN-1 làm chính; dự phòng gần nhất là cùng ngách nhưng khác vụ (có báo cáo chính thức); chỉ mở De-risk cho ngách án khi có điều kiện chuyển (xem AMN-2 và Plan). | Giữ nguyên tắc làm nhỏ trước, không mở ngách thứ hai khi chưa có lý do đo được; cần kênh mẫu được owner xem và ghi lại nguồn của họ | Quan sát của owner 2026-11-03; SRC-5, SRC-21 |
| DS-15 | Chi phí hình ảnh mỗi video chưa từng được đo: con số "6–8 giờ mỗi video, bản đồ 3D" của D-002 dựa trên SRC-24 (chưa kiểm chứng). Pilot Baiyin cho thấy ngược lại ở một điểm: không có toạ độ chính xác thì không dựng được CAM-2, CAM-3. | Điểm 9,25/10 của AMN-1 chưa có tiêu chí chi phí hình ảnh đã đo; mở lại việc chấm ngách ở phạm vi hẹp ([D-010](../../../Decisions/D-010_reopen-niche-choice-on-visual-cost.md)). | Quan sát của owner 2026-11-03; D-002; D-009 |
| DS-16 | Quy tắc C1 (không hình của bên thứ ba) chặt hơn thông lệ của ngách án: chính sách YouTube không cấm hình vụ án có ngữ cảnh, và hai hướng dẫn ngách nêu nhiều nguồn hình hợp pháp (Assumption). | T-B chỉ đo một loại hình (slide chữ); cần owner quyết có ngoại lệ C1 hay không ([phân tích](Crime-Niche-Visual-Sourcing.md)). | SRC-73; SRC-74, SRC-75 (Assumption) |
| DS-17 | Kho nguồn và khoảng trống thông tin sang tiếng Anh của từng ngách chưa được đếm; ">4.500 hồ sơ" là giả định (SRC-24). | Có thể làm cạn kho trước video số 50 (R-10); cần đếm CR-23, CR-24 ([Niche-Red-Team §4](Niche-Red-Team.md)). | SRC-24 (Assumption); SRC-43, SRC-44 (vụ pilot đã có bài tiếng Anh) |
| DS-18 | Ứng viên AMN-4 (lịch sử Trung Quốc) thỏa phần lớn khung đánh giá của §2 ở các trụ cột nguồn, an toàn và tài sản dài hạn; chưa biết ở độ phủ tiếng Anh, đối thủ, RPM và giờ mỗi video (§2.8). | Cần bài thử 2 phút theo khuôn CR-22 và đếm độ phủ tiếng Anh trên mẫu 20 chủ đề trước khi owner duyệt. | SRC-76, SRC-77, SRC-79, SRC-80 |


### 9.1 Tiêu chí bổ sung CR-22 (mở lại chấm ngách, D-010)

| ID | Tiêu chí | Đơn vị và ngưỡng | Cách đo |
| :--- | :--- | :--- | :--- |
| CR-22 | Chi phí hình ảnh mỗi video khi không có toạ độ chính xác và không dùng ảnh hay video của bên thứ ba | Giờ và USD mỗi video; ngưỡng: tổng thời gian cả video vẫn trong C3 (14 giờ/tuần) và chi phí trong C2, cả hai `TODO → Plan phase` | Dựng thử một đoạn 2 phút cho mỗi ngách (AMN-1, AMN-2, DS-14), owner ghi giờ thật; nhân suy ra cả video chỉ là ước tính, ghi rõ là ước tính |

Tiêu chí này được thêm sau khi các ngách đã được chấm; điểm cũ (AMN-1 9,25; AMN-2 9,00) không có tiêu chí này nên không so sánh trực tiếp. Việc chấm lại do [EPIC-001C6](../../../../Tasks/epics/EPIC-001_project-start/incomplete/EPIC-001C6_rescore-niches-visual-cost.md) thực hiện.

---

## Sources
> Nguồn đánh dấu ⚠️ chưa có link nên mọi dữ kiện dựa trên chúng là Assumption (xem `Docs/README.md` §7).

- **SRC-7:** How YouTube Works, "Recommendations" (Kiểm tra 2026-10-30).
- **SRC-11:** Dữ liệu khảo sát các kênh YouTube thực tế (Tra Án, Giải Mã Kỳ Án, M档案, Rotten Mango) ⚠️ **chưa có link, chưa kiểm chứng** (Kiểm tra 2026-11-02).
- **SRC-12:** Dữ liệu đối chiếu RPM YouTube (Việt Nam vs Hoa Kỳ) ⚠️ **chưa có link, chưa kiểm chứng** (Kiểm tra 2026-11-02).
- **SRC-13:** Dữ liệu phân bổ nhân khẩu học khán giả Asian True Crime & Storytelling (US/UK vs Pan-Asia) ⚠️ **chưa có link, chưa kiểm chứng** (Kiểm tra 2026-11-02).
- **SRC-14:** Case studies từ cộng đồng creator (`r/NewTubers`, `r/PartneredYoutube`) về timeline và cơ chế Cold Start ⚠️ **chưa có link, chưa kiểm chứng** (Kiểm tra 2026-11-02).
- **SRC-15:** Báo cáo hậu kỳ (post-mortems) từ cộng đồng creator về các đợt quét Reused Content, Inauthentic Content ⚠️ **chưa có link, chưa kiểm chứng** (Kiểm tra 2026-11-02).
- **SRC-16:** Google AdSense Terms of Service (§5: Termination, cancellation, and suspension; invalid activity withholding and advertiser refunds) (Kiểm tra 2026-11-02).
- **SRC-17:** YouTube Help, "Channel terminations & payment withholding policy in YPP" ⚠️ **chưa có link, chưa kiểm chứng** (Kiểm tra 2026-11-02).
- **SRC-18:** Dữ liệu thị trường MMO: Giá mua kênh BKT, giá tài khoản AdSense ngoại, chi phí proxy/danh tính và tỷ lệ sống sót của kênh re-up ⚠️ **chưa có link, chưa kiểm chứng** (Kiểm tra 2026-11-02).
- **SRC-19:** Google Transparency Report, "YouTube Community Guidelines Enforcement: Channel Removals & Automated Detection" (Kiểm tra 2026-11-02).
- **SRC-20:** YouTube Community Guidelines, "Animal cruelty policy & Staged rescue enforcement" ⚠️ **chưa có link, chưa kiểm chứng** (Kiểm tra 2026-11-02).
- **SRC-21:** YouTube Advertiser-Friendly Content Guidelines, "Sexually suggestive content, adult themes and yellow dollar monetization" (Kiểm tra 2026-11-02).
- **SRC-22:** YouTube Spam, Deceptive Practices & Scams Policies, "Misleading metadata, clickbait penalty and inauthentic engagement" (Kiểm tra 2026-11-02).
- **SRC-23:** Dữ liệu thực nghiệm các kênh Sci-Fi Lore & Micro-Niches (Alt Shift X, The Exploring Series, Kane Pixels, Mystery FleshPit) về RPM, Retention và thời gian sản xuất AI ⚠️ **chưa có link, chưa kiểm chứng** (Kiểm tra 2026-11-02).
- **SRC-24:** Khảo sát thực địa nguồn tư liệu sinh tồn Trung Quốc (`8264.com`, `Zhihu`, Báo cáo tai nạn Ngao Thái, Bạch Ngân, Mai Lý Tuyết Sơn) và kênh đối thủ Global (*Scary Interesting*, *Fatal Breakdown*) ⚠️ **chưa có link, chưa kiểm chứng** (Kiểm tra 2026-11-02).
- **SRC-25:** Khảo sát thực địa nguồn phóng sự điều tra Trung Quốc (*Jizhou Studio 极昼工作室*, *Sanlian Lifeweek 三联生活周刊*, *剥洋葱*, *脑洞乌托邦*, *M档案*) và kênh đối thủ Global (*Dark Asia with Megan*, *KyotoRobato*) ⚠️ **chưa có link, chưa kiểm chứng** (Kiểm tra 2026-11-02).
- **SRC-26:** Báo cáo đối chứng thực nghiệm năng lực trích xuất dữ kiện thảm họa của các LLMs (DeepSeek-V3, Claude 3.5 Sonnet, Gemini 1.5 Pro) và bảng giá API chính thức ⚠️ **chưa có link, chưa kiểm chứng** (Kiểm tra 2026-11-02).
- **SRC-27:** ElevenLabs Official Pricing & Commercial License Terms (Starter vs Creator Tier, Voice Library) — https://elevenlabs.io/pricing (Kiểm tra 2026-11-02).
- **SRC-28:** Google Earth Studio Terms of Service & Broadcast Permissions for YouTube — https://www.google.com/earth/studio/ (Kiểm tra 2026-11-02).
- **SRC-29:** Midjourney Official Subscription Plans & Commercial Usage (Basic vs Standard) — https://docs.midjourney.com/plans (Kiểm tra 2026-11-02).
- **SRC-30:** Blackmagic Design DaVinci Resolve Official Specifications & Features Matrix — https://www.blackmagicdesign.com/products/davinciresolve (Kiểm tra 2026-11-02).
