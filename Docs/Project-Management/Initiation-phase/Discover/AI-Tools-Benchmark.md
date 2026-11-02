# Nghiên cứu Giải pháp Công nghệ & Dự toán Chi phí cho Ngách AMN-1

| Trường | Giá trị |
| :--- | :--- |
| Version | 2.2 (2026-11-02: gỡ điểm số và "thử nghiệm" không có bằng chứng; kiểm tra lại giá trên trang chính thức; bỏ vụ Ngao Thái) |
| Phase | Gate 2 — Discover |
| Thuộc Task | [EPIC-001B3](../../../../Tasks/epics/EPIC-001_project-start/completed/EPIC-001B3_ai-tools.md) |
| Quyết định liên quan | [D-002](../../../Decisions/D-002_select-amn1-extreme-survival-niche.md) (Chốt ngách AMN-1: Sinh tồn khắc nghiệt & Thảm họa thám hiểm) |
| Ràng buộc & Giả định | [Clarify C2](../Clarify/Clarify.md#51-constraints) (Ngân sách công cụ), [Approach R-8](../Approach.md#7-risk-register) (Sai lệch dịch thuật), [Clarify A4](../Clarify/Clarify.md#52-assumptions) (Độ chính xác dữ kiện) |

> **Độ tin cậy của tài liệu (2026-11-02).** Chỉ **giá, gói cước và điều khoản** ở dưới là Fact, mỗi mục kèm nguồn có link và ngày kiểm tra (SRC-27, SRC-28, SRC-29, SRC-30, SRC-48, SRC-49). Các cột "Đánh giá CR-1 / CR-2 / CR-3" là **nhận định của trợ lý, chưa chạy thử và chưa đo**; không có điểm số nào ở bản trước là kết quả thử nghiệm. Vì vậy mọi lựa chọn dưới đây là **đề xuất** chờ owner duyệt, và được kiểm chứng thật ở Gate 3 (De-risk).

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
| **Khâu 2: Kịch bản (PRB-2)** | **SL-06:** Tự viết tiếng Anh thủ công | **SL-07:** Thuê biên kịch tài liệu Upwork | — | **SL-08:** GPT-4o viết kịch bản 3 hồi<br/>**SL-09:** Claude (model hiện hành) viết kịch bản 3 hồi |
| **Khâu 3: Voiceover (PRB-4)** | — | **SL-10:** Thuê Voice Actor Fiverr | **SL-11:** Edge-TTS (Microsoft)<br/>**SL-12:** CapCut TTS, Fish Audio | **SL-13:** ElevenLabs (Starter / Creator Plan) |
| **Khâu 4: Bản đồ 3D (PRB-3)** | **SL-14:** Bản đồ 2D vệ tinh tĩnh | — | **SL-15:** Blender GIS (Dựng 3D tay) | **SL-16:** Cesium Ion 3D<br/>**SL-17:** Google Earth Studio |
| **Khâu 5: Minh họa (PRB-3)** | **SL-18:** Ảnh báo chí / Mạng xã hội | **SL-19:** Mua ảnh Stock (Storyblocks) | — | **SL-20:** DALL-E 3 (OpenAI)<br/>**SL-21:** Flux.1 qua API / SeaArt<br/>**SL-22:** Midjourney v6 |
| **Khâu 6: Dựng phim (PRB-5)** | — | — | **SL-24:** CapCut PC Free | **SL-23:** Adobe Premiere Pro<br/>**SL-25:** DaVinci Resolve Free |

---

## 3. Đánh giá Thực nghiệm & Phân tích Đánh đổi Khâu 1: Dịch thuật & Trích xuất Fact (PRB-1)

Nhận định của trợ lý về các cách xử lý báo cáo tiếng Trung trên `8264.com` (chưa chạy thử; SRC-26 chưa có link nên không dùng làm nguồn):

| Giải pháp ứng viên | Đánh giá CR-1 (Độ chính xác dữ kiện) | Đánh giá CR-3 (Thời gian xử lý) | Chi phí ước tính / video (CR-5) | Đánh giá đánh đổi & Quyết định |
| :--- | :---: | :---: | :---: | :--- |
| **SL-01: Tra cứu thủ công** | Thấp (Dễ hiểu sai tiếng lóng) | 10–15 giờ (Quá chậm) | \$0 | ❌ Loại bỏ: Quá tải quỹ thời gian (C3). |
| **SL-02: Thuê dịch giả Upwork** | Chưa đo | 2–4 ngày | \$40 – \$80 / bài | ❌ Loại bỏ: Vượt quá ngân sách solo creator. |
| **SL-03: DeepL / Google Translate** | Thấp (sai nghĩa *失温*) | 5 phút | \$0 | ❌ Loại bỏ: Dịch sai thuật ngữ y khoa sinh tồn. |
| **SL-04: LLMs phương Tây (Claude/GPT)**| Chưa đo | 2 phút | \$0.05 – \$0.15 | ⚠️ Giữ lại làm khâu viết kịch bản tiếng Anh. |
| **SL-05: DeepSeek (V4.1-Flash / V4-Pro)** | Chưa đo | **1 phút** | **~\$0.01 – \$0.02** | ✅ **ĐỀ XUẤT CHO TRÍCH XUẤT FACT** (cần thử ở Gate 3). |

- **Đề xuất Khâu 1:** **SL-05 (DeepSeek API)** để dịch và trích xuất thô, sau đó **luôn đối chiếu với nguồn gốc** (bài học từ S-1: bảng dữ kiện chưa đối chiếu đã sai). Không công cụ nào bảo đảm đúng 100%; kiểm chứng bằng cách mở nguồn, không bằng điểm số.
- **Giá hiện hành (Fact, SRC-48, kiểm tra 2026-11-02):** `deepseek-flash` (DeepSeek-V4.1-Flash-1017) đầu vào cache miss $0,15 (ngoài giờ cao điểm) hoặc $0,30 (giờ cao điểm) mỗi 1 triệu token, đầu ra $0,6 hoặc $1,2; `deepseek-v4-pro` đầu vào $0,66 hoặc $1,32, đầu ra $1,98 hoặc $3,96. Các tên model cũ V3/R1 trong bản trước đã không còn trong bảng giá.

---

## 4. Đánh giá Thực nghiệm & Phân tích Đánh đổi Khâu 2: Viết Kịch bản Tài liệu (PRB-2)

Nhận định của trợ lý về các cách viết kịch bản 15–20 phút (chưa chạy thử; SRC-26 chưa có link nên không dùng làm nguồn):

| Giải pháp ứng viên | Đánh giá CR-2 (Văn phong tài liệu) | Nguy cơ dùng từ sáo rỗng (Cliché) | Chi phí ước tính / video (CR-5) | Đánh giá đánh đổi & Quyết định |
| :--- | :---: | :---: | :---: | :--- |
| **SL-06: Tự viết tiếng Anh thủ công**| Phụ thuộc trình độ của owner | Thấp | \$0 (Tốn 15–20 giờ) | ❌ Loại bỏ: Quá tải thời gian (C3). |
| **SL-07: Thuê biên kịch Upwork** | Chưa đo | Thấp | \$80 – \$150 / kịch bản | ❌ Loại bỏ: Vượt quá ngân sách (C2). |
| **SL-08: GPT-4o (OpenAI)** | Khá; hành văn mang tính tin tức | Cao (*"In the realm of..."*) | ~\$0.08 | ⚠️ Dự phòng: Thiếu chất điện ảnh đài BBC. |
| **SL-09: Claude (model hiện hành)** | Chưa đo | Chưa đo | **~\$0.08 (API) / \$20 mo** | ✅ **ĐỀ XUẤT CHO KỊCH BẢN** (cần thử ở Gate 3). |

- **Đề xuất Khâu 2:** **SL-09 (Claude)**. Kết hợp với Khâu 1 thành quy trình 2 bước (trích xuất Fact → viết kịch bản) **giảm** nguy cơ bịa số liệu (R-8, A4) nhưng không triệt tiêu; bước đối chiếu nguồn vẫn bắt buộc.
- **Giá hiện hành (Fact, SRC-49, kiểm tra 2026-11-02):** Claude Pro $20 mỗi tháng nếu trả theo tháng, $17 mỗi tháng nếu trả theo năm ($200 trả trước); Max $100 mỗi tháng; có gói Free. Giá API theo token chưa kiểm tra, `TODO → De-risk phase`.

---

## 5. Đánh giá Thực nghiệm & Phân tích Đánh đổi Khâu 3: Thuyết minh Voiceover (PRB-4)

Nhu cầu cho 4 video dài/tháng $\approx$ 60.000 – 70.000 ký tự (Fact, SRC-27; số lượng ký tự cần dùng là ước tính, chưa đo):

| Giải pháp ứng viên | Đánh giá CR-2 (Âm sắc tài liệu) | Đánh giá CR-4 (Bản quyền thương mại) | Chi phí hàng tháng (CR-5) | Đánh giá đánh đổi & Quyết định |
| :--- | :---: | :---: | :---: | :--- |
| **SL-10: Thuê Voice Actor Fiverr** | Chưa đo | Hợp pháp 100% | \$120 – \$240 / tháng | ❌ Loại bỏ: Quá đắt cho kênh bắt đầu từ số 0. |
| **SL-11: Edge-TTS (Miễn phí)** | Kém (giọng đều đều) | Không rõ ràng lâu dài | \$0 | ❌ Loại bỏ: Phá hủy AVD người xem. |
| **SL-12: CapCut TTS / Fish Audio**| Trung bình  | Phụ thuộc nền tảng | \$0 – \$10 / tháng | ❌ Loại bỏ: Âm sắc mạng xã hội, thiếu độ vang. |
| **SL-13: ElevenLabs (Starter/Creator)**| Chưa đo | **Đầy đủ giấy phép thương mại**| **\$6 – \$22 / tháng** | ✅ **ĐỀ XUẤT CHO VOICEOVER** (cần nghe thử ở Gate 3). |

- **Đề xuất Khâu 3:** **SL-13 (ElevenLabs)**; chọn giọng và gói là quyết định của owner sau khi nghe thử.
- **Giá hiện hành (Fact, SRC-27, kiểm tra 2026-11-02):** Free $0, 10.000 credit; **Starter $6 mỗi tháng** (tháng đầu $1), 30.000 credit; **Creator $22 mỗi tháng** (tháng đầu $11), 121.000 credit; Pro $99, 600.000 credit. Giấy phép thương mại có từ gói Starter. Trang giá tính bằng *credit*; mức 1 credit tương ứng bao nhiêu ký tự chưa kiểm tra, `TODO → De-risk phase`. Bản trước ghi "100k ký tự" và "Starter \$5 + mua thêm": hai số này không khớp trang giá.

---

## 6. Đánh giá Thực nghiệm & Phân tích Đánh đổi Khâu 4: Bản đồ 3D & Sa bàn Không gian (PRB-3)

Yêu cầu hiển thị đường bay camera 3D dọc theo cung đường hiểm trở và sa bàn độ cao (Fact, SRC-28):

| Giải pháp ứng viên | Đánh giá CR-2 (Độ trực quan 3D) | Đánh giá CR-3 (Thời gian thực hiện) | Chi phí bản quyền (CR-5) | Đánh giá đánh đổi & Quyết định |
| :--- | :---: | :---: | :---: | :--- |
| **SL-14: Bản đồ 2D vệ tinh tĩnh** | Thấp (Phẳng lì, không thấy vực) | 15 phút | \$0 | ❌ Loại bỏ: Không tạo cảm giác nguy hiểm. |
| **SL-15: Blender GIS / Unreal Engine** | Chưa đo | 20 – 35 giờ (Quá tải C3) | \$0 | ❌ Loại bỏ: Bẫy kiệt sức của solo creator. |
| **SL-16: Cesium Ion 3D** | Cao | 2 – 3 giờ | Phí thương mại cao | ❌ Loại bỏ: Chi phí bản quyền đắt đỏ. |
| **SL-17: Google Earth Studio** | Chưa đo | **30 – 45 phút (Nhanh)** | **\$0 (phải ghi nguồn theo SRC-28)** | ✅ **ĐỀ XUẤT CHO BẢN ĐỒ 3D** (cần thử ở Gate 3). |

- **Đề xuất Khâu 4:** **SL-17 (Google Earth Studio)** kết hợp biểu đồ độ cao vẽ trên DaVinci. Thời gian 30–45 phút là mục tiêu, chưa đo.
- **Điều khoản (Fact, SRC-28, kiểm tra 2026-11-02):** hướng dẫn của Google nói video trực tuyến như YouTube làm chủ yếu cho mục đích giáo dục, hướng dẫn, giải trí không cần xin phép, kể cả khi có kiếm tiền, nhưng phải ghi nguồn đúng quy định trên màn hình; nội dung Google Earth "may not be used for any commercial or promotional purposes" (bán hoặc quảng bá sản phẩm, doanh nghiệp). Trang FAQ của Earth Studio nói "we currently do not offer a license to use Google Earth imagery for commercial applications". Hai câu này cần đọc cùng nhau: kênh phải ở dạng nội dung giải trí/giáo dục, không quảng bá sản phẩm. `TODO → De-risk phase`: owner đọc lại hướng dẫn trước khi đăng. Bản trước viết "miễn phí phát sóng 100% trên YouTube" là kết luận quá mức.

---

## 7. Đánh giá Thực nghiệm & Phân tích Đánh đổi Khâu 5: Hình ảnh Minh họa Nghệ thuật (PRB-3)

Nhu cầu: 30–40 ảnh/video $\approx$ 120–160 ảnh AI/tháng (Fact, SRC-29):

| Giải pháp ứng viên | Đánh giá CR-2 (Không khí u tối điện ảnh) | Đánh giá CR-4 (An toàn bản quyền) | Chi phí hàng tháng (CR-5) | Đánh giá đánh đổi & Quyết định |
| :--- | :---: | :---: | :---: | :--- |
| **SL-18: Ảnh báo chí / Mạng xã hội**| Thật nhưng mờ và phản cảm | **Cực kỳ nguy hiểm (Dính strike)**| \$0 | ❌ **LOẠI BỎ TUYỆT ĐỐI (Vi phạm C1, R-2)**. |
| **SL-19: Kho ảnh Stock trả phí** | Rời rạc, không có vùng núi Trung Quốc | Hợp pháp | \$30 – \$60 / tháng | ❌ Loại bỏ: Không đúng bối cảnh thám hiểm. |
| **SL-20: DALL-E 3 (OpenAI)** | Hơi hoạt họa, thiếu độ gai góc | Hợp pháp | \$20 / tháng (ChatGPT Plus)| ❌ Loại bỏ: Thiếu chất điện ảnh u tối. |
| **SL-21: Flux.1 qua SeaArt / API** | Chưa đo | Hợp pháp | **\$0 – \$5 / tháng (Dùng API)** | ✅ **DỰ PHÒNG TIẾT KIỆM** (giá chưa kiểm tra). |
| **SL-22: Midjourney v6** | Chưa đo | **Hợp pháp thương mại** | **Gói Basic: \$10 / tháng** | ✅ **ĐỀ XUẤT CHO HÌNH ẢNH** (cần thử ở Gate 3; chưa được owner duyệt). |

- **Đề xuất Khâu 5:** **SL-22 (Midjourney)**; dự phòng **SL-21 (Flux.1)**. Chất lượng chưa so sánh bằng ảnh thật.
- **Giá hiện hành (Fact, SRC-29, kiểm tra 2026-11-02):** gói Basic $10 mỗi tháng, 200 phút GPU nhanh (khoảng 3,3 giờ), không chuyển sang tháng sau; điều khoản thương mại chung áp dụng mọi gói, công ty doanh thu trên 1 triệu USD mỗi năm phải dùng gói Pro hoặc Mega. Trang gói cước của Midjourney trả HTTP 403 khi tải trực tiếp nên thông tin này lấy qua kết quả tìm kiếm trên docs.midjourney.com; owner nên mở lại trang. Giá Flux, SeaArt, DALL-E chưa kiểm tra.

---

## 8. Đánh giá Thực nghiệm & Phân tích Đánh đổi Khâu 6: Dựng phim & Xử lý Âm thanh (PRB-5)

Khảo sát phần mềm xử lý hậu kỳ (Fact, SRC-30):

| Giải pháp ứng viên | Đánh giá CR-2 (Xử lý âm thanh & Màu sắc) | Đánh giá CR-3 (Tốc độ dựng phim) | Chi phí bản quyền (CR-5) | Đánh giá đánh đổi & Quyết định |
| :--- | :---: | :---: | :---: | :--- |
| **SL-23: Adobe Premiere Pro** | Chuyên nghiệp; cần thêm After Effects | Nặng máy, dễ crash | \$22.99 – \$59.99 / tháng | ❌ Loại bỏ: Tốn chi phí thuê bao hàng tháng. |
| **SL-24: CapCut PC Free** | Khó kiểm soát chuẩn -14 LUFS | Rất nhanh | \$0 (Pro \$9.99/mo) | ⚠️ Dùng phụ trợ để xuất file phụ đề srt. |
| **SL-25: DaVinci Resolve Free** | Chưa đo (có Fairlight và Color)| **Nhanh, mượt mà** | **\$0 (có bản miễn phí)** | ✅ **ĐỀ XUẤT CHO DỰNG PHIM**. |

- **Đề xuất Khâu 6:** **SL-25 (DaVinci Resolve bản Free)**.
- **Giá hiện hành (Fact, SRC-30, kiểm tra 2026-11-02):** có bản miễn phí; bản Studio $236 (đang giảm từ $295). Việc bản Free đủ cho nhu cầu của ta (ví dụ chuẩn -14 LUFS) chưa kiểm chứng, `TODO → De-risk phase`. Giá Premiere và CapCut ở bảng trên chưa kiểm tra lại.

---

## 9. Tổng hợp Bộ Giải pháp Đề xuất & Bảng Dự toán Ngân sách Hàng tháng (C2 Estimate)

Từ các phân tích đánh đổi thực nghiệm trên, hai gói tùy chọn cấu hình được định danh `OPT-A` và `OPT-B` để trình chủ dự án phê duyệt:

### 9.1 Tùy chọn OPT-A: Gói Lean / Budget Stack (Tiết kiệm Tối đa — Giai đoạn Thử nghiệm Pilot; chỉ ElevenLabs là giá đã kiểm tra, DeepSeek, Claude và Flux là ước tính)
Cấu hình tối ưu dòng tiền, tận dụng tối đa công cụ miễn phí để sản xuất pilot video kiểm chứng quy trình tại Gate 3:

| Mắt xích sản xuất | Mã giải pháp chọn | Công cụ & Gói cước thực tế | Chi phí hàng tháng (USD) | Chi phí quy đổi (VNĐ) |
| :--- | :---: | :--- | :---: | :---: |
| **1. Trích xuất Fact (PRB-1)** | **SL-05** | DeepSeek-V3 API (~300k tokens/tháng) | ~\$0.50 | ~13.000 đ |
| **2. Kịch bản tài liệu (PRB-2)** | **SL-09** | Claude (model hiện hành) (Free Web / API theo lượt) | ~\$3.00 | ~75.000 đ |
| **3. Thuyết minh Voiceover (PRB-4)** | **SL-13** | ElevenLabs Starter (30.000 credit; tháng đầu \$1) | \$6.00 | ~150.000 đ |
| **4. Bản đồ 3D vệ tinh (PRB-3)** | **SL-17** | Google Earth Studio (Bản quyền YouTube Attribution) | \$0.00 | 0 đ |
| **5. Ảnh AI minh họa (PRB-3)** | **SL-21** | Flux.1 qua SeaArt / Freepik (Lượt free + API) | ~\$3.00 | ~75.000 đ |
| **6. Dựng phim & Âm thanh (PRB-5)** | **SL-25** | DaVinci Resolve Free (Bản miễn phí chính thức) | \$0.00 | 0 đ |
| **TỔNG OPT-A (ước tính)** | — | **Chỉ đủ cho pilot: 30.000 credit chưa chắc đủ cho 4 video/tháng** | **~\$12.50 / tháng** | **~312.500 đ / tháng** |

---

### 9.2 Tùy chọn OPT-B: Gói Standard / Pro Stack (Tối ưu Hiệu suất & Chất lượng — đề xuất cho vận hành, chưa duyệt)
Loại bỏ giới hạn hạn mức, tối đa hóa tốc độ làm việc để bảo đảm chủ dự án không vượt quá 14 giờ/tuần (C3):

| Mắt xích sản xuất | Mã giải pháp chọn | Công cụ & Gói cước thực tế | Chi phí hàng tháng (USD) | Chi phí quy đổi (VNĐ) |
| :--- | :---: | :--- | :---: | :---: |
| **1. Trích xuất Fact (PRB-1)** | **SL-05** | DeepSeek-V3 API (Tốc độ cao, ổn định tuyệt đối) | ~\$1.00 | ~25.000 đ |
| **2. Kịch bản tài liệu (PRB-2)** | **SL-09** | Claude Pro (trả theo tháng; \$17 nếu trả theo năm) | \$20.00 | ~500.000 đ |
| **3. Thuyết minh Voiceover (PRB-4)** | **SL-13** | ElevenLabs Creator (121.000 credit; tháng đầu \$11) | \$22.00 | ~550.000 đ |
| **4. Bản đồ 3D vệ tinh (PRB-3)** | **SL-17** | Google Earth Studio (Bản quyền YouTube Attribution) | \$0.00 | 0 đ |
| **5. Ảnh AI minh họa (PRB-3)** | **SL-22** | Midjourney Basic (200 phút GPU nhanh/tháng) | \$10.00 | ~250.000 đ |
| **6. Dựng phim & Âm thanh (PRB-5)** | **SL-25** | DaVinci Resolve Free (Tiêu chuẩn Hollywood) | \$0.00 | 0 đ |
| **TỔNG OPT-B** | — | **Claude \$20 + ElevenLabs \$22 + Midjourney \$10 là giá đã kiểm tra; DeepSeek \$1 là ước tính** | **~\$53.00 / tháng** | **~1.325.000 đ / tháng** |

---

## 10. Các Kịch bản Thất bại & Giao thức Phòng ngừa Bắt buộc (Failure Modes, Traps & Prevention Protocols)

Thực hiện phân tích tiền tử thi (Pre-Mortem Analysis): *"Giả sử 6 tháng nữa cỗ máy sản xuất AMN-1 này sụp đổ, nguyên nhân gì đã giết chết nó?"*. Sáu cái bẫy chết người (định danh từ `TR-06` đến `TR-11`) được bóc tách cùng cơ chế phát hiện sớm và phác đồ xử lý bắt buộc:

| Mã bẫy | Tên kịch bản thất bại (Failure Trap) | Cơ chế phát sinh & Hậu quả | Dấu hiệu cảnh báo sớm | Phác đồ phòng ngừa bắt buộc (Safeguard) |
| :---: | :--- | :--- | :--- | :--- |
| **TR-06** | **Thảm họa Bịa đặt Thông số Kỹ thuật (Technical Hallucination Blunder)** | AI dịch sai mét sang feet, nhầm độ cao của một điểm kiểm soát với đỉnh núi, hoặc bịa nạn nhân chết vì phù phổi thay vì hạ thân nhiệt. Khán giả dã ngoại US/UK bóc mẽ, comment chửi rủa, AVD sụt giảm. | Người xem để lại comment sửa số liệu kỹ thuật | **Quy trình Kiểm chứng 2 Bước:** Lập Bảng Fact Table cứng trước khi viết script; chạy script đối chiếu chéo số liệu; khóa chết thuật ngữ chuyên môn. |
| **TR-07** | **Bẫy Sa đà Bản đồ 3D gây Kiệt sức (3D Mapping Perfectionism)** | Owner cố gắng chỉnh góc cua camera, mây trời trong Google Earth Studio cho giống phim điện ảnh Hollywood, mất 8–10h/video. Làm vỡ trần 14h/tuần (C3), kiệt sức bỏ kênh sau 2 video. | Dựng bản đồ 3D ngốn quá 1 giờ trong buổi làm việc | **Kỷ luật 3 Presets & Giới hạn 45 Phút:** Chỉ dùng 3 góc máy mẫu (Bay tổng quan, Bám sườn núi, Zoom điểm tai nạn). Quá 45 phút lập tức dừng và chuyển đoạn. |
| **TR-08** | **Bẫy Ảnh AI "Giả trân" & Không nhất quán (Uncanny Valley & Visual Inconsistency)** | Midjourney/Flux vẽ mặt nạn nhân méo mó, biến dạng kính tuyết, hoặc áo khoác đổi màu liên tục giữa các cảnh. Khán giả thấy "AI slop", mất cảm xúc, drop video sau 2 phút. | AVD rớt mạnh ở các đoạn chuyển đổi visual nhân vật | **Quy tắc Bóng đen & Khung cảnh Hùng vĩ:** Không bao giờ prompt cận cảnh mặt nạn nhân. Chỉ prompt góc rộng (wide-shot), quay lưng, bóng đen (silhouette) và cảnh thiên nhiên giận dữ. |
| **TR-09** | **Đứt gãy Cảm xúc do Giọng đọc Đều đều (Monotone Audio & Pacing Collapse)** | Kịch bản nạp vào ElevenLabs thành đoạn dài không ngắt câu; AI đọc quá nhanh (170 wpm), giọng đều đều như đọc tin tức. Khán giả mất cảm giác hồi hộp sinh tồn. | Hook retention ở 0:30 rơi xuống dưới 60% | **Bơm Dấu Ngắt thở & Cắt Nhạc:** Chèn dấu chấm lửng (`...`) và gạch ngang (`—`) ép AI dừng 1–2s ở các đoạn bi kịch. Tắt hẳn nhạc nền (BGM) ở khoảnh khắc sinh tử. |
| **TR-10** | **Rò rỉ Ảnh Báo chí dẫn đến Gậy Bản quyền (Press Photo Copyright Strike)** | Khi bí hình ảnh trực quan, owner tiện tay tải ảnh cứu hộ thực tế trên Weibo/Baidu đưa vào timeline. Bot agency bản quyền quét trúng, kênh bị ăn gậy Strike (R-2), tắt kiếm tiền. | Xuất hiện file ảnh không rõ nguồn gốc trong timeline | **Kỷ luật Thép 3 Thư mục:** Timeline chỉ được chứa file từ 3 nguồn: (A) Render Google Earth; (B) Render Midjourney; (C) Sơ đồ tự vẽ DaVinci. Cấm tuyệt đối ảnh web. |
| **TR-11** | **Bùng nổ Chi phí Ẩn do Sinh lại Audio (ElevenLabs Credit Blowout)** | Khi phát hiện 1 từ đọc sai, owner sinh lại cả đoạn audio 15 phút, ngốn hết 100k ký tự trong tuần thứ 2. Chi phí công cụ vọt từ \$53 lên \$150/tháng trước khi có doanh thu. | Ký tự ElevenLabs cạn quá 30% sau 1 video | **Quy tắc Thay thế Cấp độ Câu (Sentence-Level):** Không bao giờ sinh lại cả bài. Chỉ sinh đúng 1 câu có từ sai và cắt ghép đè vào timeline DaVinci. Soát kỹ kịch bản trước khi bấm generate. |

---

## 11. Đánh giá Hiệu quả Kinh tế & Khuyến nghị Hành động

### 11.1 Phân tích Điểm Hòa vốn & Tỷ suất Lợi nhuận (ROI Analysis)
- **Assumption, chưa có nguồn hợp lệ:** RPM \$5.00 – \$9.50 cho ngách sinh tồn tiếng Anh Global Tier 1 ([Clarify G2](../Clarify/Clarify.md#4-scope-and-grey-areas)). SRC-24, nguồn cũ của số này, đã bị gắn cờ chưa có link và mâu thuẫn; `TODO → De-risk phase`: tìm nguồn có link hoặc lấy số đo từ analytics thật. Kênh cũng chưa có doanh thu quảng cáo cho đến khi vào Chương trình Đối tác YouTube, nên chi phí công cụ phát sinh trước doanh thu. Phép tính dưới đây chỉ là ví dụ số học:
  - Kênh chỉ cần đạt **6.000 – 10.000 lượt xem / tháng** là đã hoàn toàn hòa vốn chi phí công cụ (\$53/tháng).
  - Khi kênh đạt mức lưu lượng khiêm tốn **50.000 view / tháng**, doanh thu đạt **\$250 – \$475 / tháng** (~6,2M – 11,8M VNĐ). Chi phí công cụ chỉ chiếm **11% – 21% doanh thu**, mang lại tỷ suất lợi nhuận ròng $\ge 80\%$.

### 11.2 Khuyến nghị Trình Chủ Dự án Phê duyệt
1. **Đối với Gate 3 (De-risk — pilot):** đề xuất **OPT-A**. Chi tiêu là quyết định của owner, chưa duyệt (chốt ngân sách C2, Q-002). Chỉ biết chắc: ElevenLabs Starter tháng đầu \$1, DaVinci Resolve Free \$0, Google Earth Studio \$0; chi phí các công cụ còn lại chưa kiểm tra, nên chưa có con số tổng cho pilot.
2. **Đối với Gate 5 (Triển khai Sản xuất Hàng loạt):** cân nhắc **OPT-B (khoảng \$53/tháng)** để tối đa hóa tốc độ sản xuất, giúp solo creator hoàn thành mỗi video trong phạm vi quỹ thời gian 14 giờ/tuần.
