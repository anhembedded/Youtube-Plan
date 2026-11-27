# Tầng 0B — Quy chuẩn Biên tập, Trụ cột, Định dạng & Mô hình hóa Cơ chế

- **Mã ngách:** `AMN-14`
- **Tên làm việc / Tên kênh đề xuất:** *Everything Explained* / `ConMeoBietBoi` ([Q-035](../../../README.md#5-open-question-register), [D-157](../../../Decisions/D-157_open-amn14-everything-explained-discover.md))
- **Ngày ban hành:** 2026-11-26

---

## 1. Sáu Nguyên tắc Biên tập Cốt lõi (Six Core Principles)

1. **`[ED-01]` Mechanism over Headlines:** Ưu tiên giải thích cơ chế hơn việc kể lại tiêu đề.
2. **`[ED-02]` Evidence before Explanation:** Mọi lời giải thích phải có cơ sở nguồn kiểm chứng được.
3. **`[ED-03]` Clarity over Complexity (Chuẩn Lớp 9, không học thuật):** Diễn đạt bằng tư duy trừu tượng, ẩn dụ đời thường và mô hình trực quan để **người trẻ từ trình độ lớp 9 vẫn hiểu trọn vẹn**, tuyệt đối tránh giọng giảng bài nặng công thức/thuật ngữ đại học, nhưng vẫn giữ đúng bản chất cơ chế ([SRC-480](../../../README.md#7-source-register), [SRC-482](../../../README.md#7-source-register)).
4. **`[ED-04]` Curiosity without Sensationalism (Khám phá công nghệ & cơ chế):** Dẫn dắt bằng **tinh thần tò mò khám phá** (*"tại sao thứ này lại làm được như vậy?"*) và niềm vui vỡ lẽ khi mở nắp hộp đen công nghệ/kỹ thuật — không giật gân, cũng không khô cứng như giáo trình ([SRC-482](../../../README.md#7-source-register)).
5. **`[ED-05]` Understanding over Opinion:** Tập trung giúp người xem hiểu cách hệ thống vận hành thay vì áp đặt quan điểm cá nhân.
6. **`[ED-06]` Useful Knowledge over Disposable Content:** Ưu tiên giá trị học hỏi có thể tồn tại sau khi xu hướng qua đi.
7. **`[ED-07]` Problem-First & Mechanism-to-Action (Đi từ vấn đề người xem trước cơ chế):** Bắt đầu từ vấn đề hoặc câu hỏi thực tế người xem đang gặp → giải thích cơ chế để họ hiểu bản chất vấn đề (**mỗi phần giải thích cơ chế phải nối với một hành động, quyết định hoặc cách kiểm chứng cụ thể**) → kết thúc bằng việc người xem biết mình nên làm gì. Tránh bắt khán giả học `2–3` phút kỹ thuật thuần túy trước khi biết kiến thức đó giúp họ quyết định điều gì.

---

## 2. Năm Trụ cột Nội dung (Content Pillars) & Giả thuyết Tỷ trọng

> **Khóa loạt thử đầu ([D-157](../../../Decisions/D-157_open-amn14-everything-explained-discover.md), [Q-035](../../../README.md#5-open-question-register)):** Trong **10–20 video đầu**, kênh chỉ chạy **2 trụ cột mũi nhọn: `PIL-01` (Technology & Digital Systems) và `PIL-02` (Engineering & Physical World)** để giữ tín hiệu thuật toán và tận dụng chuyên môn kỹ sư nhúng + guitar của owner. Các trụ cột `PIL-03..PIL-05` giữ ở dạng mở rộng dài hạn sau khi có tệp khán giả ổn định. Tỷ trọng bên dưới là giả thuyết dài hạn toàn thương hiệu và sẽ điều chỉnh theo số đo giữ chân, CTR và năng lực sản xuất (`C3`).

| Mã | Trụ cột | Phạm vi chủ đề | Câu hỏi trung tâm | Giả thuyết ban đầu |
| :--- | :--- | :--- | :--- | :-: |
| `PIL-01` | **01 — Technology & Digital Systems** | An ninh mạng, hacking, ransomware; Trí tuệ nhân tạo (AI); Phần mềm, internet, cloud; Blockchain, tiền mã hóa, thanh toán số; Hệ thống máy tính, phần cứng nhúng & công nghệ tiêu dùng | *Những hệ thống số vô hình này thực sự hoạt động như thế nào?* | 30% |
| `PIL-02` | **02 — Engineering & Physical World** | Điện, nhiệt, áp suất, năng lượng, âm học; Cơ khí, máy móc, động cơ; Vật liệu và khoa học kỹ thuật; Cháy nổ và tai nạn kỹ thuật; Hạ tầng, giao thông, công nghiệp | *Những quy luật vật lý, điều kiện kỹ thuật và tương tác nào tạo ra hiện tượng?* | 25% |
| `PIL-03` | **03 — Money & Economic Systems** | Lạm phát, lãi suất, tỷ giá; Ngân hàng, tín dụng, nợ; Chứng khoán, crypto, vàng; Doanh nghiệp, mô hình kinh doanh; Cơ chế vận hành thị trường | *Những lực nào đang khiến tiền bạc, thị trường và hệ thống kinh tế vận động?* | 20% |
| `PIL-04` | **04 — Human Behavior & Society** | Tâm lý hành vi; Hiệu ứng đám đông; Thuật toán mạng xã hội; Tin giả và thông tin sai lệch; Hiện tượng xã hội và hành vi tập thể | *Tại sao con người và xã hội hành động theo cách này?* | 15% |
| `PIL-05` | **05 — Science & Everyday Mysteries** | Vật lý, hóa học, sinh học; Thiên văn & khoa học tự nhiên; Cơ thể người (khoa học phổ thông); Thực phẩm, vật liệu, môi trường; Hiện tượng đời thường | *Điều tưởng như bình thường này thực chất diễn ra thế nào?* | 10% |

---

## 3. Năm Định dạng Nội dung (Content Formats) & Chiến lược Cụm (Cluster)

### 3.1. Năm định dạng & Giả thuyết phân bổ
*(Tỷ lệ có thể thay đổi theo giai đoạn phát triển của kênh; khung phát hành thực tế theo [D-157](../../../Decisions/D-157_open-amn14-everything-explained-discover.md) và [D-163](../../../Decisions/D-163_remove-long-form-duration-cap-natural-runtime.md) dùng bản dài `16:9` thời lượng tự nhiên theo nội dung + Shorts `9:16` phễu 1–3 phút).*

| Mã | Định dạng | Mục tiêu & Ví dụ điển hình | Giả thuyết ban đầu |
| :--- | :--- | :--- | :-: |
| `FMT-A` | **Trend Explainer** | Giải thích sự kiện đang thu hút chú ý (*Một sàn crypto bị tấn công như thế nào? Vì sao vụ nổ gas gây phá hủy lớn? Công nghệ AI mới chạy ra sao?*) | 40% |
| `FMT-B` | **Mechanism Explainer** | Đi sâu một cơ chế cụ thể (*Private key & chữ ký giao dịch? Khí gas tích tụ gây nổ ra sao? Thuật toán đề xuất hoạt động thế nào?*) | 30% |
| `FMT-C` | **Evergreen Explainer** | Kiến thức bền vững, không phụ thuộc sự kiện (*Wi-Fi truyền dữ liệu thế nào? Điện thoại sinh nhiệt từ đâu? Lãi suất tác động nền kinh tế ra sao?*) | 20% |
| `FMT-D` | **Myth vs Reality** | Giải thích và sửa hiểu lầm phổ biến bằng bằng chứng | 10% *(gộp cùng FMT-E)* |
| `FMT-E` | **System Explainer** | Giải thích hệ thống nhiều thành phần tương tác (*Một giao dịch ngân hàng đi qua những đâu? Điều phối chuyến bay? Tấn công mạng lan truyền qua doanh nghiệp?*) | *(trong nhóm 10% trên)* |

### 3.2. Chiến lược Cụm Nội dung (Content Cluster Strategy)
Không xem mỗi video là một nội dung rời rạc; mục tiêu là hình thành **thư viện kiến thức có cấu trúc**:
- **Chuỗi dẫn dắt chuẩn:** `Trend Explainer` → dẫn sang `Mechanism Explainer` → dẫn sang `Evergreen Explainer` → nối các chủ đề liên quan.
- **Điều kiện độc lập:** Không bắt buộc mọi sự kiện đều tách cụm; nhưng mỗi video bổ sung trong cụm **phải có giá trị độc lập**, người xem mới không cần xem tập trước vẫn hiểu trọn vẹn.

---

## 4. Quy trình Chọn Đề tài & Cổng Kiểm Đề tài (`QG-0` Topic Qualification)

Kênh đi theo chiến lược **trend-driven, nhưng mechanism-first**. Không coi lượt thảo luận hoặc tìm kiếm trên mạng xã hội là bằng chứng về tính đúng đắn của thông tin.

- **Nguồn theo dõi xu hướng (quốc tế & nội địa):** Google Trends, YouTube Search & Trending, TikTok Creative Center, cộng đồng Reddit / X, báo chí và chuyên trang uy tín, trang chính thức của doanh nghiệp/tổ chức/nhà sản xuất, tài liệu nghiên cứu và tài liệu kỹ thuật.
- **Chấm 5 tiêu chí (thang 1–5):**
  1. `Relevance`: Có nhu cầu thực tế từ khán giả không?
  2. `Mechanism`: Có cơ chế đáng để giải thích không?
  3. `Evidence` **(Điều kiện bắt buộc — Cổng cứng):** Có đủ nguồn đáng tin để xác minh không? *Không được dùng điểm cao ở 4 tiêu chí khác để bù cho việc thiếu bằng chứng.*
  4. `Visual Potential`: Có thể trực quan hóa cơ chế bằng sơ đồ/đồ họa không?
  5. `Learning Value`: Người xem học được gì có giá trị lâu dài?
- **Đầu ra bắt buộc (`Topic Brief` tại `topic-pool/` hoặc Tầng 1 `01_EDITORIAL_DIRECTION.md` theo `WORKFLOW_01` & `D-161`):** Chủ đề · Trend signal · `Audience Contract` (`Domestic-VN` chuẩn lớp 9, phân biệt kiến thức nền kỹ thuật) · `Narrative Engine` (ưu tiên *Hidden Mechanism* / *Transformation* / *Problem-First* — **không ép** tạo nghịch lý hay mâu thuẫn giả) · Câu hỏi trung tâm & `Takeaway Insight` áp dụng được · Sổ nguồn sơ bộ `PRE-SRC-xx` & `Visual Feasibility` · `Mandatory Counter-Evidence` / cách giải thích cạnh tranh · Định dạng & thời lượng tự nhiên · `Research Handoff Contract` (`Research Budget` & `Disconfirmation Criteria`) · Quyết định cổng `QG-1` (`PASS` / `CONDITIONAL PASS` / `REVISE` / `HOLD` / `PIVOT` / `REJECT`).
- **Quy tắc cho hiện tượng từ trò chơi điện tử / giải trí số ([SRC-481](../../../README.md#7-source-register)):** Một hiện tượng xuất hiện trong trò chơi điện tử (ví dụ *GTA 6*) là đề tài hợp lệ khi thỏa cả 3 điều kiện:
  1. Thực chất giải thích được cơ chế công nghệ, phần mềm hoặc kỹ thuật thuộc `PIL-01` / `PIL-02` (không làm review gameplay, cốt truyện, ending, easter egg, hay doanh thu game).
  2. Tách bạch **hiện tượng game làm điểm mở** với **cơ chế phần mềm/vật lý tổng quát (`Confirmed` từ tài liệu mô phỏng/kỹ thuật công khai)** — không suy đoán mã nguồn nội bộ chưa công bố của hãng game (`Unknown`, `[RED-01]`).
  3. Tuân thủ bản quyền hình ảnh `Mức B` (`C1`): ưu tiên sơ đồ mô phỏng tự dựng (`PRO-007`) + đạo cụ/thí nghiệm thật; không tự ý cắt ghép trailer hay ảnh báo chí `Mức C`.

---

## 5. Mô hình hóa Cơ chế Bắt buộc Trước Kịch bản (Mechanism Modeling Gate)

Trước khi chuyển sang Tầng 5 (`WORKFLOW_05` viết lời kịch bản), Tầng 3/Tầng 4 bắt buộc hoàn thành hồ sơ **Mô hình Cơ chế** trả lời đủ bước **0** (định vị đối tượng) và **8 câu hỏi** cốt lõi ([SRC-485](../../../README.md#7-source-register)):
0. **Đối tượng kỹ thuật, biến thể & biên giới áp dụng:** Cơ chế này áp dụng cho cấu hình kỹ thuật nào, các biến thể phổ biến khác nhau ở đâu (tránh trộn 2 trục phân loại như kiểu dáng và động cơ), và trường hợp nào đứng ngoài phạm vi lời giải thích?
1. Hệ thống hoặc hiện tượng gồm những **thành phần** nào?
2. Mỗi thành phần có **chức năng** gì?
3. Các thành phần **tương tác** với nhau như thế nào?
4. **Chuỗi nguyên nhân – kết quả** chính là gì?
5. **Điều kiện** nào khiến hiện tượng xuất hiện?
6. Có các **cách giải thích cạnh tranh** nào?
7. Điều gì **đã biết** và điều gì **chưa biết**?
8. Có thể dùng **ví dụ hoặc hình ảnh ẩn dụ** nào để người mới hiểu đúng bản chất?

- **Hình thức mô hình khuyến khích:** System diagrams, Cause-effect diagrams, State machines, Process flows, Feedback loops, Physical models, Data visualizations.
- **Quy tắc cổng cứng:** *Nếu người viết chưa hiểu cơ chế đủ để tự vẽ sơ đồ giải thích, chưa được phép chuyển sang viết kịch bản.*

---

## 6. Phép kiểm Bắt buộc tại Tầng 5 (`QG-5` — Audience Task Fulfillment)

Ngoài kiểm định ngữ điệu và độ dài câu (`check_narration.py`), mọi kịch bản `AMN-14` trước khi qua `QG-5` phải đạt phép kiểm **Hoàn thành nhiệm vụ của khán giả (`Audience Task Fulfillment`)**:
1. Trong `30–45 s` đầu, người xem biết ngay nên bắt đầu giải quyết vấn đề từ đâu (không phải chờ qua phút thứ `3`).
2. Mỗi đoạn giải thích cơ chế đều gắn liền với một quyết định, hành động hoặc cách nhìn thực tế mà cơ chế đó giúp người xem hiểu.
3. Người xem phân biệt được các nhóm đối tượng áp dụng / các cơ chế tách biệt (ví dụ động cơ vs lốp/phanh, xe xăng vs xe điện).
4. Người xem biết chính xác lấy thông tin chuẩn cho trường hợp riêng của mình ở đâu và những việc cần tránh.
5. Checklist cuối video đủ cụ thể để áp dụng ngay (**Bài kiểm người ngoài ngành:** một người không có nền tảng kỹ thuật sau khi xem có thể giải thích *mình cần làm gì và vì sao*, chứ không chỉ nhắc lại tên linh kiện).
