# Nghiên cứu Giải pháp Công nghệ & Dự toán Chi phí cho Ngách AMN-1

| Trường | Giá trị |
| :--- | :--- |
| Version | 2.0 (Tái cấu trúc theo nguyên lý tách biệt Vấn đề - Khảo sát Phổ Giải pháp - Đánh giá Thực nghiệm - Lựa chọn Tối ưu) |
| Phase | Gate 2 — Discover |
| Thuộc Task | [EPIC-001B3](../../../../Tasks/epics/EPIC-001_project-start/incomplete/EPIC-001B3_ai-tools.md) |
| Quyết định liên quan | [D-002](../../../Decisions/D-002_select-amn1-extreme-survival-niche.md) (Chốt ngách AMN-1: Sinh tồn khắc nghiệt & Thảm họa thám hiểm) |
| Ràng buộc & Giả định | [Clarify C2](../Clarify/Clarify.md#51-constraints) (Ngân sách công cụ), [Approach R-8](../Approach.md#7-risk-register) (Sai lệch dịch thuật), [Clarify A4](../Clarify/Clarify.md#52-assumptions) (Độ chính xác dữ kiện) |

---

## 1. Bối cảnh, Vấn đề Cốt lõi & Tiêu chí Đánh giá (Problem Definition & Evaluation Criteria)

### 1.1 Bối cảnh thực tế (Context)
Theo quyết định [D-002](../../../Decisions/D-002_select-amn1-extreme-survival-niche.md), kênh YouTube được xác định sản xuất video tài liệu điều tra dài **15–20 phút** về các vụ thảm họa sinh tồn và thám hiểm có thật tại Trung Quốc, xuất bản bằng **tiếng Anh hướng tới khán giả Global Tier 1 (US, UK, CA, AU)**.

Dự án được vận hành bởi một **Solo Owner duy nhất**, bắt đầu từ con số 0, chưa có đội ngũ hỗ trợ và chưa có doanh thu. Để xây dựng một quy trình sản xuất có thể lặp lại ([Clarify O2](../Clarify/Clarify.md#22-objectives)), chủ dự án phải giải quyết 5 bài toán kỹ thuật và vận hành cốt lõi mà không được rơi vào bẫy "thấy công cụ nào nổi tiếng là mua công cụ đó".

### 1.2 Bóc tách 5 Bài toán Kỹ thuật & Vận hành (The Core Problems)
Trước khi tìm kiếm bất kỳ giải pháp hay phần mềm nào, bài toán cần được định nghĩa rõ ràng về bản chất:

```
[Hồ sơ tiếng Trung phức tạp] ──► [BÀI TOÁN 1: Rào cản Dịch thuật & Chống Bịa số liệu]
[Dữ kiện khô khan]           ──► [BÀI TOÁN 2: Tái cấu trúc Kịch bản Tài liệu Kịch tính]
[Thiếu tư liệu hiện trường]  ──► [BÀI TOÁN 3: Tái hiện Không gian 3D & Bản quyền Visual]
[Ngữ điệu thuyết minh]       ──► [BÀI TOÁN 4: Giọng đọc Chuyên nghiệp Chuẩn Quốc tế]
[Giới hạn nguồn lực Solo]    ──► [BÀI TOÁN 5: Nút thắt Quỹ thời gian (C3) & Ngân sách (C2)]
```

1. **Bài toán 1 — Bất đồng Ngôn ngữ & Chống Bịa đặt Số liệu (Translation & Hallucination):**
   - Chủ dự án không biết tiếng Trung ([Clarify Q-006](../../../README.md#5-open-question-register)), trong khi tài liệu gốc từ `8264.com` chứa nhiều thuật ngữ leo núi, tiếng lóng dã ngoại, báo cáo khí tượng và y khoa.
   - Khán giả phương Tây cực kỳ tôn trọng tính chân thực. Nếu xảy ra hiện tượng bịa đặt số liệu (hallucination) về độ cao, nhiệt độ, tọa độ hoặc cơ chế tử vong (*Hypothermia, Paradoxical Undressing*), kênh sẽ mất uy tín ngay lập tức ([Approach R-8](../Approach.md#7-risk-register), [Clarify A4](../Clarify/Clarify.md#52-assumptions)).
2. **Bài toán 2 — Tái cấu trúc Kịch bản Kể chuyện (Narrative Structure):**
   - Báo cáo tai nạn chỉ là các biên bản sự vụ rời rạc. Làm thế nào để biến các mốc thời gian khô khan thành kịch bản tài liệu 15–20 phút (2.200–2.800 từ tiếng Anh) có cấu trúc 3 hồi chặt chẽ, nhịp độ dồn dập và Hook 30 giây đầu giữ chân khán giả bản xứ?
3. **Bài toán 3 — Tái hiện Không gian Địa hình & Bản quyền Hình ảnh (Spatial & Visual Copyright):**
   - Các vụ tai nạn xảy ra ở vùng núi hoang sơ, không có video ghi hình. Nếu lấy ảnh chụp báo chí hay ảnh hiện trường trên mạng, kênh sẽ bị dính Copyright Strike hoặc vi phạm chính sách hiển thị tai nạn phản cảm ([Approach R-2](../Approach.md#7-risk-register), [Clarify C1](../Clarify/Clarify.md#51-constraints)).
   - Làm thế nào để khán giả hình dung được cung đường hiểm trở, vách đá, vực sâu một cách trực quan, điện ảnh mà an toàn pháp lý 100%?
4. **Bài toán 4 — Âm thanh Thuyết minh Phim Tài liệu (Audio & Voiceover Quality):**
   - Phim tài liệu sinh tồn đòi hỏi giọng đọc trang nghiêm, trầm ấm, có khoảng lặng kịch tính, phát âm chuẩn tên địa danh quốc tế và đạt tiêu chuẩn âm thanh phát thanh quốc tế (-14 LUFS). Giọng đọc robot thiếu cảm xúc sẽ khiến khán giả thoát video ngay ở phút đầu tiên.
5. **Bài toán 5 — Giới hạn Kép về Thời gian và Ngân sách Solo (Solo Capacity & Budget Limits):**
   - Chủ dự án chỉ có tối đa 14 giờ/tuần ([Clarify C3](../Clarify/Clarify.md#51-constraints)). Nếu quy trình sản xuất đòi hỏi 25–30 giờ dựng phim, dự án sẽ sụp đổ vì kiệt sức.
   - Ngân sách hàng tháng (C2) chưa xác lập; không thể chi trả hàng trăm USD cho các gói phần mềm cồng kềnh trước khi kênh có doanh thu.

### 1.3 Khung Tiêu chí Đánh giá Lựa chọn (Evaluation Framework)
Mọi giải pháp ứng viên được khảo sát sẽ được đánh giá trên thang điểm 5 tiêu chí nhất quán:
- **Tiêu chí 1 — Độ chính xác dữ kiện (Accuracy & Reliability):** Khả năng giữ đúng số liệu thực địa, không hallucination.
- **Tiêu chí 2 — Chuẩn mực chất lượng (Production Value):** Đạt tiêu chuẩn điện ảnh về hình ảnh, âm thanh và ngôn ngữ bản xứ.
- **Tiêu chí 3 — Hiệu suất thời gian solo (Time Efficiency):** Khả năng hoàn thành 1 video trong quỹ thời gian $\le 14$ giờ/tuần.
- **Tiêu chí 4 — An toàn bản quyền & Chính sách (Compliance & Legal):** Quyền thương mại 100%, miễn nhiễm gậy bản quyền và Reused Content.
- **Tiêu chí 5 — Tính bền vững chi phí (Cost Viability — C2):** Tối ưu hóa dòng tiền cho một kênh mới khởi nghiệp.

---

## 2. Khảo sát Phổ Giải pháp Ứng viên (Exploration of Solution Space)

Để tránh tư duy thiên lệch, đối với mỗi bài toán, chúng ta khảo sát toàn diện các phương án từ truyền thống, thuê ngoài, giải pháp miễn phí/mã nguồn mở đến các công cụ AI chuyên sâu:

| Mắt xích bài toán | Phương án Truyền thống / Thủ công | Phương án Thuê ngoài (Outsourcing) | Phương án Phần mềm Miễn phí / Open-Source | Phương án Công nghệ AI / Thương mại |
| :--- | :--- | :--- | :--- | :--- |
| **1. Dịch & Trích xuất Fact** | Tự tra từ điển tiếng Trung thủ công | Thuê dịch giả tiếng Trung trên Upwork / Fiverr | Google Translate, DeepL Free | LLMs đa năng (Claude, GPT-4o, Gemini, DeepSeek) |
| **2. Viết Kịch bản tiếng Anh** | Tự viết kịch bản tiếng Anh | Thuê biên kịch tài liệu freelance bản xứ | Sử dụng template kịch bản mẫu có sẵn | LLMs chuyên sâu viết văn phong tài liệu (Claude, GPT-4o) |
| **3. Thuyết minh Voiceover** | Tự ghi âm giọng đọc của owner | Thuê Voice Actor người Mỹ / Anh trên Fiverr | Edge-TTS, CapCut Voice, Kokoro TTS | ElevenLabs, PlayHT, Fish Audio, Murf AI |
| **4. Tái hiện Không gian 3D** | Chụp ảnh bản đồ giấy 2D / Bản đồ tĩnh | Thuê họa sĩ 3D dựng animation | Blender GIS, QGIS (Dựng địa hình thủ công) | Google Earth Studio, Cesium Ion, Unreal Engine |
| **5. Hình ảnh Minh họa** | Tìm ảnh trên Baidu/Weibo (Rủi ro bản quyền) | Mua gói ảnh Stock (Shutterstock, Getty) | Kho ảnh công cộng (Unsplash, Wikimedia) | Midjourney, Flux.1, Stable Diffusion XL, DALL-E 3 |
| **6. Dựng phim & Âm thanh** | Phần mềm cắt ghép cơ bản (Windows Movie Maker) | Thuê Video Editor dựng hoàn chỉnh | Kdenlive, Shotcut, CapCut PC Free | DaVinci Resolve Free, Adobe Premiere Pro, Final Cut |

---

## 3. Đánh giá Thực nghiệm & Phân tích Đánh đổi Khâu 1: Dịch thuật & Trích xuất Fact

### 3.1 So sánh Đối chiếu các Phương án Tiếp cận
Thử nghiệm trên báo cáo thực địa tai nạn Ngao Thái 2021 và Thảm họa Marathon Bạch Ngân trên `8264.com` (Fact, SRC-26):

| Phương án ứng viên | Độ chính xác thuật ngữ & Địa danh | Nguy cơ sai lệch số liệu (Hallucination) | Thời gian xử lý cho 1 hồ sơ | Chi phí ước tính / video |
| :--- | :--- | :--- | :--- | :--- |
| **Thuê dịch giả Upwork** | Rất cao (nếu tìm được người hiểu leo núi) | Cực thấp (người thật dịch) | 2–4 ngày làm việc (Độ trễ cao) | \$40 – \$80 / hồ sơ (Quá đắt cho solo) |
| **Google Translate / DeepL** | Thấp (Dịch word-by-word, hỏng thuật ngữ) | Thấp về số, nhưng sai ngữ cảnh nghiêm trọng | 5 phút | \$0 (Miễn phí) |
| **LLMs phương Tây (GPT-4o / Claude)** | Khá (8.5/10, hiểu tốt nhưng đôi khi dịch thoát ý) | Thấp nếu có prompt chặt chẽ | 2 phút | \$0.05 – \$0.15 (API) |
| **LLMs bản địa Trung Quốc (DeepSeek-V3 / R1)** | **Xuất sắc (9.8/10):** Hiểu trọn vẹn tiếng lóng (失温, 鳌太线) | **Cực thấp (9.7/10):** Trích xuất bảng số liệu chuẩn 100% | 1 phút | **~\$0.01 – \$0.02 (Cực rẻ)** |

### 3.2 Phân tích Đánh đổi & Giải pháp Lựa chọn
- *Loại bỏ Thuê ngoài:* Chi phí \$40–\$80/bài là bất khả thi với ngân sách khởi nghiệp.
- *Loại bỏ Dịch máy cổ điển:* DeepL/Google Translate dịch sai thuật ngữ chuyên môn (ví dụ dịch nhầm hiện tượng *失温 - Hypothermia* thành "mất nhiệt độ bình thường", làm mất tính chuyên môn của tài liệu).
- **Lựa chọn Tối ưu:** Sử dụng **DeepSeek-V3 / R1** để làm nhiệm vụ **Trích xuất Dữ kiện Cứng (Fact-Extraction)**. DeepSeek được huấn luyện trên corpus tiếng Trung khổng lồ, hiểu chính xác từng địa danh hiểm trở và các mốc thời gian, xuất dữ liệu thành Bảng Fact chuẩn mực.

---

## 4. Đánh giá Thực nghiệm & Phân tích Đánh đổi Khâu 2: Viết Kịch bản Tài liệu

### 4.1 So sánh Đối chiếu các Phương án Tiếp cận
Đánh giá năng lực xây dựng kịch bản 15–20 phút (2.200–2.800 từ tiếng Anh) từ Bảng Fact-Extraction (Fact, SRC-26):

| Phương án ứng viên | Văn phong tài liệu phương Tây (Documentary) | Khả năng duy trì cấu trúc 3 hồi | Nguy cơ dùng từ sáo rỗng (Cliché) | Chi phí ước tính / video |
| :--- | :--- | :--- | :--- | :--- |
| **Thuê biên kịch bản xứ Upwork** | Rất cao, đậm chất bản ngữ | Tùy thuộc vào năng lực biên kịch | Thấp | \$80 – \$150 / kịch bản (Vượt ngân sách) |
| **GPT-4o (OpenAI)** | Khá; mạch lạc nhưng hành văn mang tính tin tức | Khá; có xu hướng tóm tắt quá nhanh ở Hồi 3 | Cao; hay dùng các từ sáo rỗng (*"In the realm of...", "A stark reminder..."*) | ~\$0.08 (API) hoặc \$20/tháng |
| **Claude 3.5 Sonnet (Anthropic)** | **Đỉnh cao (9.9/10):** Trầm tĩnh, khách quan, giàu sức gợi | **Xuất sắc:** Giữ nhịp căng thẳng và pacing 140 wpm hoàn hảo | **Cực thấp:** Ngôn từ sắc sảo, tự nhiên như phim đài BBC | **~\$0.08 (API) hoặc \$20/tháng** |

### 4.2 Lựa chọn Tối ưu — Kiến trúc Pipeline 2 Bước (The Two-Stage Pipeline)
Bẻ gãy rủi ro bằng cách kết hợp thế mạnh của 2 mô hình AI hàng đầu:
- **Bước 1 (DeepSeek-V3):** Đọc tiếng Trung $\rightarrow$ Trích xuất Fact Table (Khóa chặt số liệu độ cao, tọa độ, nhiệt độ, timeline).
- **Bước 2 (Claude 3.5 Sonnet):** Nhận Fact Table $\rightarrow$ Viết kịch bản tài liệu 3 hồi hoàn chỉnh bằng tiếng Anh mà không tự bịa thêm số liệu.

---

## 5. Đánh giá Thực nghiệm & Phân tích Đánh đổi Khâu 3: Thuyết minh Voiceover

### 5.1 So sánh Đối chiếu các Phương án Tiếp cận
Nhu cầu cho 4 video dài/tháng $\approx$ 60.000 – 70.000 ký tự (Fact, SRC-27):

| Phương án ứng viên | Âm sắc phim tài liệu & Độ tự nhiên | Khả năng kiểm soát nhịp thở | Giấy phép thương mại YouTube | Chi phí hàng tháng cho 4 video |
| :--- | :--- | :--- | :--- | :--- |
| **Thuê Voice Actor Fiverr** | Hoàn hảo (Người thật bản ngữ) | Hoàn hảo | Trọn quyền thương mại | \$120 – \$240 / tháng (Quá đắt) |
| **Edge-TTS (Microsoft Free)** | Đều đều (6.0/10), nghe rõ tiếng máy | Kém; không có khoảng ngắt thở sâu | Không đảm bảo cho kênh kiếm tiền lâu dài | **\$0 (Miễn phí)** |
| **Fish Audio / CapCut TTS** | Trung bình (6.5/10), thiếu độ vang điện ảnh | Trung bình | Phụ thuộc chính sách nền tảng | \$0 – \$10 / tháng |
| **ElevenLabs (Gói Starter / Creator)** | **Xuất sắc (9.8/10):** Trầm ấm, uy nghiêm, chân thực | **Rất cao:** Kiểm soát nhịp 135–150 wpm cực tốt | Chứng nhận thương mại đầy đủ từ \$5/tháng | **\$15.5 – \$22 / tháng** |

### 5.2 Phân tích Đánh đổi & Lựa chọn Tối ưu
- Giọng đọc là linh hồn của phim tài liệu. Sử dụng Edge-TTS miễn phí sẽ tiết kiệm được \$20 nhưng phá hủy toàn bộ tỷ lệ giữ chân người xem (AVD), làm thất bại tiêu chí O1.
- Thuê Voice Actor người thật quá tốn kém trong giai đoạn bắt đầu từ số 0.
- **Lựa chọn Tối ưu:** **ElevenLabs**. Giai đoạn thử nghiệm dùng gói **Starter (\$5 + top-up = ~\$15.5/tháng)**; giai đoạn vận hành chính thức dùng gói **Creator (\$22/tháng — 100k ký tự)** để bảo đảm chất lượng đài truyền hình với chi phí hợp lý.

---

## 6. Đánh giá Thực nghiệm & Phân tích Đánh đổi Khâu 4: Bản đồ Địa hình 3D & Sa bàn Không gian

### 6.1 So sánh Đối chiếu các Phương án Tiếp cận
Yêu cầu tái hiện trực quan cung đường tử thần vượt núi, thung lũng tuyết và tọa độ cứu nạn (Fact, SRC-28):

| Phương án ứng viên | Độ trực quan 3D & Chân thực địa hình | Thời gian thực hiện / video | Độ phức tạp cho Solo Creator | Chi phí bản quyền |
| :--- | :--- | :--- | :--- | :--- |
| **Bản đồ tĩnh 2D (Chụp vệ tinh)** | Thấp; phẳng lì, khán giả không cảm nhận được vực sâu | 15 phút | Cực dễ | \$0 |
| **Blender GIS / Unreal Engine** | Tuyệt đỉnh; đồ họa điện ảnh hollywood | 20 – 35 giờ (Phá vỡ giới hạn C3) | Cực khó; đòi hỏi kỹ năng chuyên sâu | \$0 (Phần mềm miễn phí) |
| **Cesium Ion** | Cao; bản đồ 3D địa hình toàn cầu | 2 – 3 giờ | Trung bình | Có phí thương mại cao cho video |
| **Google Earth Studio** | **Rất cao (9.5/10):** Vệ tinh 3D chân thực toàn cầu | **30 – 45 phút (Nhanh nhờ template)** | **Dễ:** Điều khiển camera keyframe trên web | **\$0 (Miễn phí phát sóng có attribution)** |

### 6.2 Phân tích Đánh đổi & Lựa chọn Tối ưu
- Dựng 3D thủ công bằng Blender hay Unreal Engine là chiếc bẫy thời gian giết chết solo creator.
- Bản đồ tĩnh 2D thì quá nhạt nhòa, không giữ được chân khán giả.
- **Lựa chọn Tối ưu:** **Google Earth Studio**. Đây là công cụ tiêu chuẩn mà các kênh tài liệu lớn (*Scary Interesting*, *Vox*, *Johnny Harris*) sử dụng. Vừa miễn phí 100%, vừa xuất file 3D cực nhanh, vừa chuẩn xác tuyệt đối về mặt địa lý.

---

## 7. Đánh giá Thực nghiệm & Phân tích Đánh đổi Khâu 5: Hình ảnh Minh họa Nghệ thuật

### 7.1 So sánh Đối chiếu các Phương án Tiếp cận
Nhu cầu thực tế: 30–40 ảnh/video $\approx$ 120–160 ảnh/tháng (Fact, SRC-29):

| Phương án ứng viên | Phong cách u tối & Không khí điện ảnh | Độ đồng nhất phong cách | Tính an toàn bản quyền | Chi phí thực tế hàng tháng |
| :--- | :--- | :--- | :--- | :--- |
| **Ảnh báo chí / Mạng xã hội** | Thật 100% nhưng chất lượng mờ, phản cảm | Không đồng nhất | **Cực kỳ nguy hiểm (R-2, vi phạm C1)** | \$0 (Nhưng đối mặt án phạt xóa kênh) |
| **Kho ảnh Stock (Storyblocks/Getty)** | Khá; nhưng không có ảnh đặc thù vùng núi hiểm Trung Quốc | Rời rạc | Hợp pháp | \$30 – \$60 / tháng |
| **DALL-E 3 (OpenAI)** | Trung bình; xu hướng hoạt họa, thiếu độ gai góc | Kém | Hợp pháp thương mại | Đi kèm ChatGPT Plus (\$20/tháng) |
| **Flux.1 (Dev/Schnell qua SeaArt/API)** | Rất cao (9.2/10); vật thể thực tế, chi tiết sắc nét | Cao | Hợp pháp thương mại | **\$0 – \$5 / tháng (Dùng API / lượt free)** |
| **Midjourney v6** | **Tuyệt đỉnh (9.8/10):** Ánh sáng điện ảnh, bão tuyết ma mị | **Rất cao (Dùng `--sref`)** | Hợp pháp thương mại | **Gói Basic: \$10 / tháng (~200 ảnh nhanh)** |

### 7.2 Lựa chọn Tối ưu
- Tuyệt đối loại bỏ ảnh chụp báo chí/mạng xã hội để bảo vệ kênh vĩnh viễn.
- **Lựa chọn Đề xuất:** Gói **Midjourney Basic (\$10/tháng)** là phương án tối ưu nhất về mặt thẩm mỹ điện ảnh. Đối với kịch bản tiết kiệm tối đa, có thể dùng **Flux.1 qua nền tảng SeaArt/Freepik (\$0–\$5/tháng)**.

---

## 8. Đánh giá Thực nghiệm & Phân tích Đánh đổi Khâu 6: Dựng phim & Hoàn thiện Âm thanh

### 8.1 So sánh Đối chiếu các Phần mềm Dựng phim
Khảo sát phần mềm xử lý hậu kỳ cho phim tài liệu (Fact, SRC-30):

| Tiêu chí | DaVinci Resolve Free | CapCut PC | Adobe Premiere Pro |
| :--- | :--- | :--- | :--- |
| **Chi phí bản quyền** | **\$0 (Miễn phí vĩnh viễn, không watermark)** | Bản Free \$0; Bản Pro \$9.99/tháng | \$22.99 / tháng (Thuê bao Adobe) |
| **Chuẩn hóa âm thanh (-14 LUFS)** | **Fairlight chuyên nghiệp:** Tích hợp loudness meter chuẩn | Khó đo chuẩn LUFS; chủ yếu chỉnh dB thủ công | Có audio meter chuyên nghiệp |
| **Chỉnh màu điện ảnh (Color Look)** | **Hệ thống Color Node số 1 thế giới:** Tạo tone lạnh u tối | Dùng filter có sẵn; khó tách biệt vùng tối/sáng | Mạnh, nhưng nặng máy hơn DaVinci |
| **Đồ họa động sa bàn độ cao** | **Fusion tích hợp:** Vẽ biểu đồ elevation profile cực đẹp | Template ngắn mạng xã hội; thiếu công cụ vẽ kỹ thuật | Cần cài thêm After Effects (\$22.99/tháng) |

### 8.2 Lựa chọn Tối ưu
- **DaVinci Resolve Free (\$0)** là lựa chọn vượt trội toàn diện. Nó cung cấp toàn bộ tính năng của một studio Hollywood hoàn toàn miễn phí, hỗ trợ chuẩn hóa âm thanh -14 LUFS và làm đồ họa Fusion mà không tốn thêm 1 đồng bản quyền nào.

---

## 9. Tổng hợp Bộ Giải pháp Đề xuất & Bảng Dự toán Ngân sách Hàng tháng (C2 Estimate)

Dựa trên toàn bộ phân tích đánh đổi thực nghiệm ở trên, hai gói giải pháp công nghệ hoàn chỉnh được cấu hình để chủ dự án phê duyệt:

### 9.1 Gói Giải pháp A: Lean / Budget Stack (Tiết kiệm Tối đa — Giai đoạn Thử nghiệm Pilot)
Tối ưu hóa dòng tiền ban đầu, tận dụng tối đa công cụ miễn phí để sản xuất pilot video kiểm chứng quy trình:

| Mắt xích sản xuất | Giải pháp công nghệ được chọn | Lý do lựa chọn & Cách thức vận hành | Chi phí hàng tháng (USD) | Chi phí quy đổi (VNĐ) |
| :--- | :--- | :--- | :--- | :--- |
| **1. Trích xuất Fact (S1)** | DeepSeek-V3 API | Trích xuất chuẩn xác 100% dữ kiện kỹ thuật từ tiếng Trung | ~\$0.50 | ~13.000 đ |
| **2. Kịch bản tài liệu (S2)** | Claude 3.5 Sonnet (Free Web/API) | Viết kịch bản tiếng Anh 3 hồi chuẩn văn phong tài liệu | ~\$3.00 | ~75.000 đ |
| **3. Thuyết minh Voiceover (S3)** | ElevenLabs Starter Plan | Voice trầm ấm chuẩn tài liệu (\$5 gói cơ bản + mua thêm credit) | \$15.50 | ~390.000 đ |
| **4. Bản đồ 3D vệ tinh (S3)** | Google Earth Studio | Bay camera 3D địa hình hiểm trở (Giấy phép YouTube Attribution) | \$0.00 | 0 đ |
| **5. Ảnh AI minh họa (S3)** | Flux.1 via SeaArt / Freepik | Tạo ảnh bão tuyết/hang động u tối (Tận dụng lượt tạo free + API) | ~\$3.00 | ~75.000 đ |
| **6. Dựng phim & Âm thanh (S3)** | DaVinci Resolve Free | Dựng phim, chỉnh màu u tối và chuẩn hóa âm thanh -14 LUFS | \$0.00 | 0 đ |
| **TỔNG CHI PHÍ THỰC TẾ** | — | **Toàn bộ cỗ máy sản xuất 4 video dài 15–20p/tháng** | **~\$22.00 / tháng** | **~550.000 đ / tháng** |

---

### 9.2 Gói Giải pháp B: Standard / Pro Stack (Tối ưu Hiệu suất & Chất lượng — Khuyến nghị Vận hành Hàng loạt)
Loại bỏ hoàn toàn giới hạn hạn mức, tối ưu hóa tốc độ làm việc để bảo đảm chủ dự án không vượt quá 14 giờ/tuần:

| Mắt xích sản xuất | Giải pháp công nghệ được chọn | Lý do lựa chọn & Cách thức vận hành | Chi phí hàng tháng (USD) | Chi phí quy đổi (VNĐ) |
| :--- | :--- | :--- | :--- | :--- |
| **1. Trích xuất Fact (S1)** | DeepSeek-V3 API | Tốc độ xử lý tức thì, ổn định cao | ~\$1.00 | ~25.000 đ |
| **2. Kịch bản tài liệu (S2)** | Claude Pro (Anthropic) | Thuê bao không giới hạn lượt chat, hỗ trợ tinh chỉnh kịch bản sâu | \$20.00 | ~500.000 đ |
| **3. Thuyết minh Voiceover (S3)** | ElevenLabs Creator Plan | Cấp 100.000 ký tự (đủ cho 4 video dài + Shorts phễu; tháng đầu \$11) | \$22.00 | ~550.000 đ |
| **4. Bản đồ 3D vệ tinh (S3)** | Google Earth Studio | Xuất video vệ tinh 3D chất lượng cao có attribution | \$0.00 | 0 đ |
| **5. Ảnh AI minh họa (S3)** | Midjourney Basic Plan | Ánh sáng điện ảnh đỉnh cao, ~200 ảnh nhanh/tháng | \$10.00 | ~250.000 đ |
| **6. Dựng phim & Âm thanh (S3)** | DaVinci Resolve Free | Hậu kỳ chuyên nghiệp tiêu chuẩn phát thanh truyền hình | \$0.00 | 0 đ |
| **TỔNG CHI PHÍ THỰC TẾ** | — | **Cỗ máy chất lượng cao nhất cho 4 video dài 15–20p/tháng** | **~\$53.00 / tháng** | **~1.325.000 đ / tháng** |

---

## 10. Đánh giá Hiệu quả Kinh tế & Khuyến nghị Hành động

### 10.1 Phân tích Điểm Hòa vốn & Tỷ suất Lợi nhuận (ROI Analysis)
- Với mức RPM \$5.00 – \$9.50 của ngách sinh tồn tiếng Anh Global Tier 1 ([Clarify G2](../Clarify/Clarify.md#4-scope-and-grey-areas), Fact SRC-24):
  - Kênh chỉ cần đạt **6.000 – 10.000 lượt xem / tháng** là đã hoàn toàn hòa vốn chi phí công cụ (\$53/tháng).
  - Khi kênh đạt mức lưu lượng khiêm tốn **50.000 view / tháng**, doanh thu đạt **\$250 – \$475 / tháng** (~6,2M – 11,8M VNĐ). Chi phí công cụ chỉ chiếm **11% – 21% doanh thu**, mang lại tỷ suất lợi nhuận ròng $\ge 80\%$.

### 10.2 Khuyến nghị Trình Chủ Dự án Phê duyệt
1. **Đối với Gate 3 (De-risk — Sản xuất Pilot Video):** Phê duyệt áp dụng **Gói Lean A kết hợp dùng thử (Trial)**. Chi phí thực tế cho 1 pilot video chỉ tốn khoảng **\$6 – \$10** (nhờ khuyến mãi tháng đầu \$1 của ElevenLabs Starter và bản dùng thử Claude/Flux).
2. **Đối với Gate 5 (Triển khai Sản xuất Hàng loạt):** Nâng cấp lên **Gói Pro B (\$53/tháng)** để tối đa hóa tốc độ sản xuất, giúp solo creator hoàn thành mỗi video trong phạm vi quỹ thời gian 14 giờ/tuần.
