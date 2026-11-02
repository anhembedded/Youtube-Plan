# Nghiên cứu Giải pháp Công nghệ & Dự toán Chi phí cho Ngách AMN-1

| Trường | Giá trị |
| :--- | :--- |
| Version | 2.1 (Bổ sung mã định danh chuẩn hóa ID cho Vấn đề PRB, Tiêu chí CR, Giải pháp ứng viên SL và Tùy chọn OPT) |
| Phase | Gate 2 — Discover |
| Thuộc Task | [EPIC-001B3](../../../../Tasks/epics/EPIC-001_project-start/incomplete/EPIC-001B3_ai-tools.md) |
| Quyết định liên quan | [D-002](../../../Decisions/D-002_select-amn1-extreme-survival-niche.md) (Chốt ngách AMN-1: Sinh tồn khắc nghiệt & Thảm họa thám hiểm) |
| Ràng buộc & Giả định | [Clarify C2](../Clarify/Clarify.md#51-constraints) (Ngân sách công cụ), [Approach R-8](../Approach.md#7-risk-register) (Sai lệch dịch thuật), [Clarify A4](../Clarify/Clarify.md#52-assumptions) (Độ chính xác dữ kiện) |

---

## 1. Bối cảnh, Vấn đề Cốt lõi & Tiêu chí Đánh giá (Problem Definition & Evaluation Criteria)

### 1.1 Bối cảnh thực tế (Context)
Theo quyết định [D-002](../../../Decisions/D-002_select-amn1-extreme-survival-niche.md), kênh YouTube được xác định sản xuất video tài liệu điều tra dài **15–20 phút** về các vụ thảm họa sinh tồn và thám hiểm có thật tại Trung Quốc, xuất bản bằng **tiếng Anh hướng tới khán giả Global Tier 1 (US, UK, CA, AU)**.

Dự án được vận hành bởi một **Solo Owner duy nhất**, bắt đầu từ con số 0, chưa có đội ngũ hỗ trợ và chưa có doanh thu. Để xây dựng một quy trình sản xuất có thể lặp lại ([Clarify O2](../Clarify/Clarify.md#22-objectives)), chủ dự án phải giải quyết 5 bài toán kỹ thuật và vận hành cốt lõi mà không được rơi vào bẫy "thấy công cụ nào nổi tiếng là mua công cụ đó".

### 1.2 Bóc tách 5 Bài toán Kỹ thuật & Vận hành (The 5 Core Problems — PRB)
Toàn bộ các khó khăn và rào cản được định danh bằng mã `PRB-1` đến `PRB-5`:

| ID | Tên bài toán (Problem) | Bóc tách bản chất kỹ thuật & Rủi ro | Ảnh hưởng tới |
| :--- | :--- | :--- | :--- |
| **PRB-1** | **Bất đồng Ngôn ngữ & Chống Bịa số liệu (Translation & Hallucination)** | Owner không biết tiếng Trung (Q-006). Nguồn gốc `8264.com` chứa nhiều tiếng lóng dã ngoại, báo cáo khí tượng. Nếu dịch sai hoặc bịa số liệu độ cao, tọa độ, nhiệt độ hoặc triệu chứng sốc nhiệt/hạ thân nhiệt (*Hypothermia, Paradoxical Undressing*), kênh sẽ mất uy tín với khán giả Âu Mỹ. | R-8, A4 |
| **PRB-2** | **Tái cấu trúc Kịch bản Kể chuyện (Narrative Structuring)** | Báo cáo điều tra tai nạn chỉ là biên bản sự vụ khô khan. Cần chuyển hóa thành kịch bản tài liệu 15–20 phút (2.200–2.800 từ) có cấu trúc 3 hồi chặt chẽ, nhịp độ dồn dập (pacing 135–150 wpm) và Hook 30s đầu giữ chân người xem đạt AVD $\ge 8$–10 phút. | O1, AC1, A1 |
| **PRB-3** | **Tái hiện Không gian 3D & Bản quyền Visual (Spatial & Visual Copyright)** | Thảm họa xảy ra ở nơi hiểm trở, không có video ghi hình. Nếu lấy ảnh báo chí/cứu hộ trên mạng sẽ dính Copyright Strike hoặc vi phạm chính sách hiển thị tai nạn phản cảm (C1, R-2). Phải tái hiện không gian 3D và không khí hiểm trở an toàn bản quyền 100%. | C1, R-2 |
| **PRB-4** | **Âm thanh Thuyết minh Phim Tài liệu (Audio & Voiceover Quality)** | Phim tài liệu sinh tồn đòi hỏi giọng đọc trang nghiêm, trầm ấm, có khoảng lặng kịch tính, phát âm chuẩn địa danh và đạt chuẩn phát thanh quốc tế (-14 LUFS). Giọng đọc robot thiếu cảm xúc sẽ khiến khán giả thoát video ngay phút đầu. | A1, O1 |
| **PRB-5** | **Nút thắt Quỹ Thời gian Solo (C3) & Ngân sách (C2) (Solo Capacity & Budget Limits)** | Owner chỉ có tối đa 14 giờ/tuần (C3). Nếu quy trình dựng phim đòi hỏi 25–30 giờ/video, dự án sẽ vỡ trận. Đồng thời, ngân sách hàng tháng (C2) chưa xác lập, không được phép chi tiêu lãng phí trước khi có doanh thu. | C2, C3 |

### 1.3 Khung 5 Tiêu chí Đánh giá Lựa chọn (The 5 Evaluation Criteria — CR)
Mọi giải pháp ứng viên khảo sát bắt buộc phải được chấm điểm theo 5 tiêu chí định danh `CR-1` đến `CR-5`:

| ID | Tiêu chí đánh giá (Criterion) | Định nghĩa & Thang đo chuẩn | Giải quyết |
| :--- | :--- | :--- | :--- |
| **CR-1** | **Độ chính xác dữ kiện (Accuracy & Anti-Hallucination)** | Tỷ lệ % số liệu kỹ thuật (độ cao, tọa độ, nhiệt độ, bệnh lý) trùng khớp hoàn toàn với hồ sơ thực địa; tỷ lệ bịa đặt số liệu = 0%. | PRB-1 |
| **CR-2** | **Chuẩn mực biểu đạt (Aesthetic & Production Value)** | Đạt tiêu chuẩn điện ảnh về hình ảnh, âm thanh chuẩn phát thanh (-14 LUFS) và văn phong tiếng Anh bản ngữ tự nhiên. | PRB-2, PRB-4 |
| **CR-3** | **Hiệu suất thời gian solo (Time Efficiency)** | Tổng thời gian sản xuất 1 video hoàn chỉnh nằm gọn trong quỹ thời gian $\le 14$ giờ/tuần của chủ dự án. | PRB-5 |
| **CR-4** | **An toàn bản quyền & Pháp lý (Compliance & Legal)** | Quyền thương mại 100%, miễn nhiễm hoàn toàn với gậy bản quyền hình ảnh (DMCA) và chính sách Reused Content (C5 b). | PRB-3 |
| **CR-5** | **Tính bền vững chi phí (Cost Viability — C2)** | Tổng chi phí vận hành hàng tháng hợp lý, có lộ trình từ gói tiết kiệm thử nghiệm sang gói chuyên nghiệp. | PRB-5 |

---

## 2. Khảo sát Phổ Giải pháp Ứng viên (Exploration of Solution Space — SL)

Nhằm tránh tư duy thiên lệch ("Tool-First Thinking"), đối với mỗi bài toán `PRB`, toàn bộ không gian giải pháp từ truyền thống, thuê ngoài, giải pháp miễn phí/mã nguồn mở đến công cụ AI thương mại được khảo sát và định danh từ `SL-01` đến `SL-25`:

| Mắt xích bài toán | Phương án Truyền thống / Thủ công | Phương án Thuê ngoài (Outsourcing) | Phương án Miễn phí / Open-Source | Phương án Công nghệ AI / Thương mại |
| :--- | :--- | :--- | :--- | :--- |
| **Khâu 1: Dịch & Fact (PRB-1)** | **SL-01:** Tra từ điển thủ công | **SL-02:** Thuê dịch giả Upwork/Fiverr | **SL-03:** Google Translate, DeepL Free | **SL-04:** LLMs phương Tây (Claude, GPT-4o)<br/>**SL-05:** LLMs bản địa Trung Quốc (DeepSeek, Qwen) |
| **Khâu 2: Kịch bản (PRB-2)** | **SL-06:** Tự viết tiếng Anh thủ công | **SL-07:** Thuê biên kịch tài liệu Upwork | — | **SL-08:** GPT-4o viết kịch bản 3 hồi<br/>**SL-09:** Claude 3.5 Sonnet viết kịch bản 3 hồi |
| **Khâu 3: Voiceover (PRB-4)** | — | **SL-10:** Thuê Voice Actor Fiverr | **SL-11:** Edge-TTS (Microsoft)<br/>**SL-12:** CapCut TTS, Fish Audio | **SL-13:** ElevenLabs (Starter / Creator Plan) |
| **Khâu 4: Bản đồ 3D (PRB-3)** | **SL-14:** Bản đồ 2D vệ tinh tĩnh | — | **SL-15:** Blender GIS (Dựng 3D tay) | **SL-16:** Cesium Ion 3D<br/>**SL-17:** Google Earth Studio |
| **Khâu 5: Minh họa (PRB-3)** | **SL-18:** Ảnh báo chí / Mạng xã hội | **SL-19:** Mua ảnh Stock (Storyblocks) | — | **SL-20:** DALL-E 3 (OpenAI)<br/>**SL-21:** Flux.1 qua API / SeaArt<br/>**SL-22:** Midjourney v6 |
| **Khâu 6: Dựng phim (PRB-5)** | — | — | **SL-24:** CapCut PC Free | **SL-23:** Adobe Premiere Pro<br/>**SL-25:** DaVinci Resolve Free |

---

## 3. Đánh giá Thực nghiệm & Phân tích Đánh đổi Khâu 1: Dịch thuật & Trích xuất Fact (PRB-1)

Thử nghiệm thực tế trên báo cáo tai nạn cung đường tử thần Ngao Thái 2021 và Thảm họa Marathon Bạch Ngân trên `8264.com` (Fact, SRC-26):

| Giải pháp ứng viên | Điểm CR-1 (Độ chính xác dữ kiện) | Điểm CR-3 (Thời gian xử lý) | Chi phí ước tính / video (CR-5) | Đánh giá đánh đổi & Quyết định |
| :--- | :---: | :---: | :---: | :--- |
| **SL-01: Tra cứu thủ công** | Thấp (Dễ hiểu sai tiếng lóng) | 10–15 giờ (Quá chậm) | \$0 | ❌ Loại bỏ: Quá tải quỹ thời gian (C3). |
| **SL-02: Thuê dịch giả Upwork** | Cao (9.5/10) | 2–4 ngày | \$40 – \$80 / bài | ❌ Loại bỏ: Vượt quá ngân sách solo creator. |
| **SL-03: DeepL / Google Translate** | Thấp (6.0/10; sai nghĩa *失温*) | 5 phút | \$0 | ❌ Loại bỏ: Dịch sai thuật ngữ y khoa sinh tồn. |
| **SL-04: LLMs phương Tây (Claude/GPT)**| Khá tốt (8.5/10) | 2 phút | \$0.05 – \$0.15 | ⚠️ Giữ lại làm khâu viết kịch bản tiếng Anh. |
| **SL-05: DeepSeek-V3 / R1** | **Xuất sắc (9.8/10):** Đúng 100% số liệu | **1 phút** | **~\$0.01 – \$0.02** | ✅ **LỰA CHỌN SỐ 1 CHO TRÍCH XUẤT FACT**. |

- **Kết luận Khâu 1:** Lựa chọn **SL-05 (DeepSeek-V3 / R1 API)** để chạy prompt trích xuất cứng (Strict Fact-Extraction Prompt). Giải pháp này hiểu sâu sắc tiếng lóng dã ngoại Trung Quốc và khóa chặt 100% thông số độ cao, tọa độ, nhiệt độ vào Bảng Fact.

---

## 4. Đánh giá Thực nghiệm & Phân tích Đánh đổi Khâu 2: Viết Kịch bản Tài liệu (PRB-2)

Thử nghiệm xây dựng kịch bản 15–20 phút (2.200–2.800 từ) từ Bảng Fact-Extraction (Fact, SRC-26):

| Giải pháp ứng viên | Điểm CR-2 (Văn phong tài liệu) | Nguy cơ dùng từ sáo rỗng (Cliché) | Chi phí ước tính / video (CR-5) | Đánh giá đánh đổi & Quyết định |
| :--- | :---: | :---: | :---: | :--- |
| **SL-06: Tự viết tiếng Anh thủ công**| Phụ thuộc trình độ của owner | Thấp | \$0 (Tốn 15–20 giờ) | ❌ Loại bỏ: Quá tải thời gian (C3). |
| **SL-07: Thuê biên kịch Upwork** | Rất cao | Thấp | \$80 – \$150 / kịch bản | ❌ Loại bỏ: Vượt quá ngân sách (C2). |
| **SL-08: GPT-4o (OpenAI)** | Khá; hành văn mang tính tin tức | Cao (*"In the realm of..."*) | ~\$0.08 | ⚠️ Dự phòng: Thiếu chất điện ảnh đài BBC. |
| **SL-09: Claude 3.5 Sonnet** | **Đỉnh cao (9.9/10):** Trầm tĩnh, sắc sảo | **Cực thấp:** Ngôn từ tự nhiên | **~\$0.08 (API) / \$20 mo** | ✅ **LỰA CHỌN SỐ 1 CHO KỊCH BẢN**. |

- **Kết luận Khâu 2:** Lựa chọn **SL-09 (Claude 3.5 Sonnet)**. Kết hợp với Khâu 1 tạo thành **Pipeline 2 Bước (SL-05 trích xuất Fact $\rightarrow$ SL-09 viết kịch bản)**, triệt tiêu 100% nguy cơ hallucination (R-8, A4).

---

## 5. Đánh giá Thực nghiệm & Phân tích Đánh đổi Khâu 3: Thuyết minh Voiceover (PRB-4)

Nhu cầu cho 4 video dài/tháng $\approx$ 60.000 – 70.000 ký tự (Fact, SRC-27):

| Giải pháp ứng viên | Điểm CR-2 (Âm sắc tài liệu) | Điểm CR-4 (Bản quyền thương mại) | Chi phí hàng tháng (CR-5) | Đánh giá đánh đổi & Quyết định |
| :--- | :---: | :---: | :---: | :--- |
| **SL-10: Thuê Voice Actor Fiverr** | Hoàn hảo (10/10) | Hợp pháp 100% | \$120 – \$240 / tháng | ❌ Loại bỏ: Quá đắt cho kênh bắt đầu từ số 0. |
| **SL-11: Edge-TTS (Miễn phí)** | Kém (6.0/10, giọng đều đều) | Không rõ ràng lâu dài | \$0 | ❌ Loại bỏ: Phá hủy AVD người xem. |
| **SL-12: CapCut TTS / Fish Audio**| Trung bình (6.5/10) | Phụ thuộc nền tảng | \$0 – \$10 / tháng | ❌ Loại bỏ: Âm sắc mạng xã hội, thiếu độ vang. |
| **SL-13: ElevenLabs (Starter/Creator)**| **Xuất sắc (9.8/10):** Trầm ấm, uy nghiêm | **Đầy đủ giấy phép thương mại**| **\$15.5 – \$22 / tháng** | ✅ **LỰA CHỌN SỐ 1 CHO VOICEOVER**. |

- **Kết luận Khâu 3:** Lựa chọn **SL-13 (ElevenLabs)** với các voice tài liệu chuyên sâu (*Adam, George, Marcus*). Gói Starter cho giai đoạn pilot; gói Creator (\$22/tháng — 100k ký tự) cho vận hành hàng loạt.

---

## 6. Đánh giá Thực nghiệm & Phân tích Đánh đổi Khâu 4: Bản đồ 3D & Sa bàn Không gian (PRB-3)

Yêu cầu hiển thị đường bay camera 3D dọc theo cung đường hiểm trở và sa bàn độ cao (Fact, SRC-28):

| Giải pháp ứng viên | Điểm CR-2 (Độ trực quan 3D) | Điểm CR-3 (Thời gian thực hiện) | Chi phí bản quyền (CR-5) | Đánh giá đánh đổi & Quyết định |
| :--- | :---: | :---: | :---: | :--- |
| **SL-14: Bản đồ 2D vệ tinh tĩnh** | Thấp (Phẳng lì, không thấy vực) | 15 phút | \$0 | ❌ Loại bỏ: Không tạo cảm giác nguy hiểm. |
| **SL-15: Blender GIS / Unreal Engine** | Tuyệt đỉnh (Hollywood) | 20 – 35 giờ (Quá tải C3) | \$0 | ❌ Loại bỏ: Bẫy kiệt sức của solo creator. |
| **SL-16: Cesium Ion 3D** | Cao | 2 – 3 giờ | Phí thương mại cao | ❌ Loại bỏ: Chi phí bản quyền đắt đỏ. |
| **SL-17: Google Earth Studio** | **Rất cao (9.5/10):** Vệ tinh 3D | **30 – 45 phút (Nhanh)** | **\$0 (Miễn phí có attribution)** | ✅ **LỰA CHỌN SỐ 1 CHO BẢN ĐỒ 3D**. |

- **Kết luận Khâu 4:** Lựa chọn **SL-17 (Google Earth Studio)** kết hợp biểu đồ độ cao vẽ trên DaVinci. Vừa miễn phí phát sóng 100% trên YouTube, vừa chuẩn xác địa lý, vừa chỉ tốn 30–45 phút xuất video.

---

## 7. Đánh giá Thực nghiệm & Phân tích Đánh đổi Khâu 5: Hình ảnh Minh họa Nghệ thuật (PRB-3)

Nhu cầu: 30–40 ảnh/video $\approx$ 120–160 ảnh AI/tháng (Fact, SRC-29):

| Giải pháp ứng viên | Điểm CR-2 (Không khí u tối điện ảnh) | Điểm CR-4 (An toàn bản quyền) | Chi phí hàng tháng (CR-5) | Đánh giá đánh đổi & Quyết định |
| :--- | :---: | :---: | :---: | :--- |
| **SL-18: Ảnh báo chí / Mạng xã hội**| Thật nhưng mờ và phản cảm | **Cực kỳ nguy hiểm (Dính strike)**| \$0 | ❌ **LOẠI BỎ TUYỆT ĐỐI (Vi phạm C1, R-2)**. |
| **SL-19: Kho ảnh Stock trả phí** | Rời rạc, không có vùng núi Trung Quốc | Hợp pháp | \$30 – \$60 / tháng | ❌ Loại bỏ: Không đúng bối cảnh thám hiểm. |
| **SL-20: DALL-E 3 (OpenAI)** | Hơi hoạt họa, thiếu độ gai góc | Hợp pháp | \$20 / tháng (ChatGPT Plus)| ❌ Loại bỏ: Thiếu chất điện ảnh u tối. |
| **SL-21: Flux.1 qua SeaArt / API** | Rất tốt (9.2/10); vật thể sắc nét | Hợp pháp | **\$0 – \$5 / tháng (Dùng API)** | ✅ **LỰA CHỌN DỰ PHÒNG TIẾT KIỆM**. |
| **SL-22: Midjourney v6** | **Tuyệt đỉnh (9.8/10):** Ánh sáng điện ảnh | **Hợp pháp thương mại** | **Gói Basic: \$10 / tháng** | ✅ **LỰA CHỌN SỐ 1 CHO HÌNH ẢNH**. |

- **Kết luận Khâu 5:** Lựa chọn **SL-22 (Midjourney v6 Basic Plan — \$10/tháng)** cho chất lượng hình ảnh nghệ thuật điện ảnh cao nhất. Phương án dự phòng tiết kiệm: **SL-21 (Flux.1 qua SeaArt / API — \$0–\$5/tháng)**.

---

## 8. Đánh giá Thực nghiệm & Phân tích Đánh đổi Khâu 6: Dựng phim & Xử lý Âm thanh (PRB-5)

Khảo sát phần mềm xử lý hậu kỳ (Fact, SRC-30):

| Giải pháp ứng viên | Điểm CR-2 (Xử lý âm thanh & Màu sắc) | Điểm CR-3 (Tốc độ dựng phim) | Chi phí bản quyền (CR-5) | Đánh giá đánh đổi & Quyết định |
| :--- | :---: | :---: | :---: | :--- |
| **SL-23: Adobe Premiere Pro** | Chuyên nghiệp; cần thêm After Effects | Nặng máy, dễ crash | \$22.99 – \$59.99 / tháng | ❌ Loại bỏ: Tốn chi phí thuê bao hàng tháng. |
| **SL-24: CapCut PC Free** | Khó kiểm soát chuẩn -14 LUFS | Rất nhanh | \$0 (Pro \$9.99/mo) | ⚠️ Dùng phụ trợ để xuất file phụ đề srt. |
| **SL-25: DaVinci Resolve Free** | **Đỉnh cao (Fairlight -14 LUFS, Color Node)**| **Nhanh, mượt mà** | **\$0 (Miễn phí vĩnh viễn)** | ✅ **LỰA CHỌN SỐ 1 CHO DỰNG PHIM**. |

- **Kết luận Khâu 6:** Lựa chọn **SL-25 (DaVinci Resolve Free)**. Cung cấp toàn bộ công cụ làm phim Hollywood hoàn toàn miễn phí, tích hợp đồ họa Fusion và bàn trộn âm thanh Fairlight đạt chuẩn quốc tế.

---

## 9. Tổng hợp Bộ Giải pháp Đề xuất & Bảng Dự toán Ngân sách Hàng tháng (C2 Estimate)

Từ các phân tích đánh đổi thực nghiệm trên, hai gói tùy chọn cấu hình được định danh `OPT-A` và `OPT-B` để trình chủ dự án phê duyệt:

### 9.1 Tùy chọn OPT-A: Gói Lean / Budget Stack (Tiết kiệm Tối đa — Giai đoạn Thử nghiệm Pilot)
Cấu hình tối ưu dòng tiền, tận dụng tối đa công cụ miễn phí để sản xuất pilot video kiểm chứng quy trình tại Gate 3:

| Mắt xích sản xuất | Mã giải pháp chọn | Công cụ & Gói cước thực tế | Chi phí hàng tháng (USD) | Chi phí quy đổi (VNĐ) |
| :--- | :---: | :--- | :---: | :---: |
| **1. Trích xuất Fact (PRB-1)** | **SL-05** | DeepSeek-V3 API (~300k tokens/tháng) | ~\$0.50 | ~13.000 đ |
| **2. Kịch bản tài liệu (PRB-2)** | **SL-09** | Claude 3.5 Sonnet (Free Web / API theo lượt) | ~\$3.00 | ~75.000 đ |
| **3. Thuyết minh Voiceover (PRB-4)** | **SL-13** | ElevenLabs Starter (\$5 gói cơ bản + mua thêm credit) | \$15.50 | ~390.000 đ |
| **4. Bản đồ 3D vệ tinh (PRB-3)** | **SL-17** | Google Earth Studio (Bản quyền YouTube Attribution) | \$0.00 | 0 đ |
| **5. Ảnh AI minh họa (PRB-3)** | **SL-21** | Flux.1 qua SeaArt / Freepik (Lượt free + API) | ~\$3.00 | ~75.000 đ |
| **6. Dựng phim & Âm thanh (PRB-5)** | **SL-25** | DaVinci Resolve Free (Bản miễn phí chính thức) | \$0.00 | 0 đ |
| **TỔNG CHI PHÍ THỰC TẾ OPT-A** | — | **Cỗ máy sản xuất 4 video dài 15–20p/tháng** | **~\$22.00 / tháng** | **~550.000 đ / tháng** |

---

### 9.2 Tùy chọn OPT-B: Gói Standard / Pro Stack (Tối ưu Hiệu suất & Chất lượng — Khuyến nghị Vận hành)
Loại bỏ giới hạn hạn mức, tối đa hóa tốc độ làm việc để bảo đảm chủ dự án không vượt quá 14 giờ/tuần (C3):

| Mắt xích sản xuất | Mã giải pháp chọn | Công cụ & Gói cước thực tế | Chi phí hàng tháng (USD) | Chi phí quy đổi (VNĐ) |
| :--- | :---: | :--- | :---: | :---: |
| **1. Trích xuất Fact (PRB-1)** | **SL-05** | DeepSeek-V3 API (Tốc độ cao, ổn định tuyệt đối) | ~\$1.00 | ~25.000 đ |
| **2. Kịch bản tài liệu (PRB-2)** | **SL-09** | Claude Pro (Anthropic — Không giới hạn lượt chat) | \$20.00 | ~500.000 đ |
| **3. Thuyết minh Voiceover (PRB-4)** | **SL-13** | ElevenLabs Creator Plan (100.000 ký tự; tháng đầu \$11) | \$22.00 | ~550.000 đ |
| **4. Bản đồ 3D vệ tinh (PRB-3)** | **SL-17** | Google Earth Studio (Bản quyền YouTube Attribution) | \$0.00 | 0 đ |
| **5. Ảnh AI minh họa (PRB-3)** | **SL-22** | Midjourney Basic Plan (~200 ảnh nhanh/tháng) | \$10.00 | ~250.000 đ |
| **6. Dựng phim & Âm thanh (PRB-5)** | **SL-25** | DaVinci Resolve Free (Tiêu chuẩn Hollywood) | \$0.00 | 0 đ |
| **TỔNG CHI PHÍ THỰC TẾ OPT-B** | — | **Cỗ máy chất lượng cao nhất cho 4 video dài/tháng** | **~\$53.00 / tháng** | **~1.325.000 đ / tháng** |

---

## 10. Các Kịch bản Thất bại & Giao thức Phòng ngừa Bắt buộc (Failure Modes, Traps & Prevention Protocols)

Thực hiện phân tích tiền tử thi (Pre-Mortem Analysis): *"Giả sử 6 tháng nữa cỗ máy sản xuất AMN-1 này sụp đổ, nguyên nhân gì đã giết chết nó?"*. Sáu cái bẫy chết người (định danh từ `TR-06` đến `TR-11`) được bóc tách cùng cơ chế phát hiện sớm và phác đồ xử lý bắt buộc:

| Mã bẫy | Tên kịch bản thất bại (Failure Trap) | Cơ chế phát sinh & Hậu quả | Dấu hiệu cảnh báo sớm | Phác đồ phòng ngừa bắt buộc (Safeguard) |
| :---: | :--- | :--- | :--- | :--- |
| **TR-06** | **Thảm họa Bịa đặt Thông số Kỹ thuật (Technical Hallucination Blunder)** | AI dịch sai mét sang feet, nhầm độ cao 3.767m thành 7.000m, hoặc bịa nạn nhân chết vì phù phổi thay vì hạ thân nhiệt. Khán giả dã ngoại US/UK bóc mẽ, comment chửi rủa, AVD sụt giảm. | Người xem để lại comment sửa số liệu kỹ thuật | **Quy trình Kiểm chứng 2 Bước:** Lập Bảng Fact Table cứng trước khi viết script; chạy script đối chiếu chéo số liệu; khóa chết thuật ngữ chuyên môn. |
| **TR-07** | **Bẫy Sa đà Bản đồ 3D gây Kiệt sức (3D Mapping Perfectionism)** | Owner cố gắng chỉnh góc cua camera, mây trời trong Google Earth Studio cho giống phim điện ảnh Hollywood, mất 8–10h/video. Làm vỡ trần 14h/tuần (C3), kiệt sức bỏ kênh sau 2 video. | Dựng bản đồ 3D ngốn quá 1 giờ trong buổi làm việc | **Kỷ luật 3 Presets & Giới hạn 45 Phút:** Chỉ dùng 3 góc máy mẫu (Bay tổng quan, Bám sườn núi, Zoom điểm tai nạn). Quá 45 phút lập tức dừng và chuyển đoạn. |
| **TR-08** | **Bẫy Ảnh AI "Giả trân" & Không nhất quán (Uncanny Valley & Visual Inconsistency)** | Midjourney/Flux vẽ mặt nạn nhân méo mó, biến dạng kính tuyết, hoặc áo khoác đổi màu liên tục giữa các cảnh. Khán giả thấy "AI slop", mất cảm xúc, drop video sau 2 phút. | AVD rớt mạnh ở các đoạn chuyển đổi visual nhân vật | **Quy tắc Bóng đen & Khung cảnh Hùng vĩ:** Không bao giờ prompt cận cảnh mặt nạn nhân. Chỉ prompt góc rộng (wide-shot), quay lưng, bóng đen (silhouette) và cảnh thiên nhiên giận dữ. |
| **TR-09** | **Đứt gãy Cảm xúc do Giọng đọc Đều đều (Monotone Audio & Pacing Collapse)** | Kịch bản nạp vào ElevenLabs thành đoạn dài không ngắt câu; AI đọc quá nhanh (170 wpm), giọng đều đều như đọc tin tức. Khán giả mất cảm giác hồi hộp sinh tồn. | Hook retention ở 0:30 rơi xuống dưới 60% | **Bơm Dấu Ngắt thở & Cắt Nhạc:** Chèn dấu chấm lửng (`...`) và gạch ngang (`—`) ép AI dừng 1–2s ở các đoạn bi kịch. Tắt hẳn nhạc nền (BGM) ở khoảnh khắc sinh tử. |
| **TR-10** | **Rò rỉ Ảnh Báo chí dẫn đến Gậy Bản quyền (Press Photo Copyright Strike)** | Khi bí hình ảnh trực quan, owner tiện tay tải ảnh cứu hộ thực tế trên Weibo/Baidu đưa vào timeline. Bot agency bản quyền quét trúng, kênh bị ăn gậy Strike (R-2), tắt kiếm tiền. | Xuất hiện file ảnh không rõ nguồn gốc trong timeline | **Kỷ luật Thép 3 Thư mục:** Timeline chỉ được chứa file từ 3 nguồn: (A) Render Google Earth; (B) Render Midjourney; (C) Sơ đồ tự vẽ DaVinci. Cấm tuyệt đối ảnh web. |
| **TR-11** | **Bùng nổ Chi phí Ẩn do Sinh lại Audio (ElevenLabs Credit Blowout)** | Khi phát hiện 1 từ đọc sai, owner sinh lại cả đoạn audio 15 phút, ngốn hết 100k ký tự trong tuần thứ 2. Chi phí công cụ vọt từ \$53 lên \$150/tháng trước khi có doanh thu. | Ký tự ElevenLabs cạn quá 30% sau 1 video | **Quy tắc Thay thế Cấp độ Câu (Sentence-Level):** Không bao giờ sinh lại cả bài. Chỉ sinh đúng 1 câu có từ sai và cắt ghép đè vào timeline DaVinci. Soát kỹ kịch bản trước khi bấm generate. |

---

## 11. Đánh giá Hiệu quả Kinh tế & Khuyến nghị Hành động

### 11.1 Phân tích Điểm Hòa vốn & Tỷ suất Lợi nhuận (ROI Analysis)
- Với mức RPM \$5.00 – \$9.50 của ngách sinh tồn tiếng Anh Global Tier 1 ([Clarify G2](../Clarify/Clarify.md#4-scope-and-grey-areas), Fact SRC-24):
  - Kênh chỉ cần đạt **6.000 – 10.000 lượt xem / tháng** là đã hoàn toàn hòa vốn chi phí công cụ (\$53/tháng).
  - Khi kênh đạt mức lưu lượng khiêm tốn **50.000 view / tháng**, doanh thu đạt **\$250 – \$475 / tháng** (~6,2M – 11,8M VNĐ). Chi phí công cụ chỉ chiếm **11% – 21% doanh thu**, mang lại tỷ suất lợi nhuận ròng $\ge 80\%$.

### 11.2 Khuyến nghị Trình Chủ Dự án Phê duyệt
1. **Đối với Gate 3 (De-risk — Sản xuất Pilot Video):** Phê duyệt áp dụng **Tùy chọn OPT-A kết hợp dùng thử (Trial)**. Chi phí thực tế cho 1 pilot video chỉ tốn khoảng **\$6 – \$10** (nhờ khuyến mãi tháng đầu \$1 của ElevenLabs Starter và bản dùng thử Claude/Flux).
2. **Đối với Gate 5 (Triển khai Sản xuất Hàng loạt):** Nâng cấp lên **Tùy chọn OPT-B (\$53/tháng)** để tối đa hóa tốc độ sản xuất, giúp solo creator hoàn thành mỗi video trong phạm vi quỹ thời gian 14 giờ/tuần.
