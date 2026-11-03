# Clarify — the project charter (Hiến chương dự án)

## At a glance
| Mục | Nội dung |
| :--- | :--- |
| Problem | Owner muốn tạo ra nguồn thu nhập từ một YouTube channel mới. Owner chưa quyết định thể loại nội dung, ngôn ngữ, đối tượng khán giả, định dạng video hay công cụ sản xuất, và chưa nắm rõ cách một channel tăng trưởng trên YouTube. |
| Objective | Một channel mới được bật kiếm tiền (monetized), xuất bản các câu chuyện mạng xã hội Trung Quốc được làm lại với original script và AI voice, vận hành bằng một quy trình sản xuất có thể lặp lại (§2.2). |
| Not done | Re-upload hoặc chỉ cắt ghép chỉnh sửa sơ sài video của người khác; lưu trữ file video trong repository này; mở rộng doanh thu sau khi đã bật kiếm tiền (thuộc giai đoạn ongoing operation, §4). |
| Limits | Remake, không bao giờ copy (C1); Owner là người phê duyệt duy nhất (C7); Tuân thủ quy định YouTube (kiểm tra ngày 2026-10-30): channel mới nộp đơn từ 2027-02-01 cần 8.000 qualified watch hours trong 365 ngày hoặc 20M Shorts views trong 90 ngày, và nội dung chỉ đơn thuần đọc lại tài liệu không tự tạo sẽ không được kiếm tiền (C5); Thời gian 14 giờ/tuần (C3); ngân sách và deadline do owner quyết định (C2, C4). |
| Done when | Channel được chấp thuận vào YouTube Partner Program (nhóm ad-revenue) và quy trình sản xuất được văn bản hoá rõ ràng, có tính lặp lại: AC1, AC3 và AC4 (§6.1). |
| Waiting for | Không có — Charter đã được phê duyệt; Q-005 và Q-009 tiếp tục mở ([register](../../../README.md#5-open-question-register)). |
| Next | Discover (Gate 2) — nghiên cứu G1–G7, C5, A1, A2, A4, A5. |

| Trường | Giá trị |
| :--- | :--- |
| Version | 1.8 (thêm MV-4: P4, O4, AC5, A6) |
| Origin | Owner, ngày 2026-10-29: *"I want to make money by creating a youtube channel, the content i want to post is AI story copy from some social media on China."* Tinh chỉnh cùng ngày: cốt truyện được remake lại bằng kịch bản riêng của owner và đọc bằng AI voice, không copy (lựa chọn "(c)"). Tái thẩm định ngày 2026-11-02: Bổ sung so sánh mô hình Churn & Burn re-up lồng tiếng và chốt ngách AMN-1 (D-002). |

**Revision history (Lịch sử sửa đổi)**

| Version | Ngày | Tác giả | Mô tả |
| :--- | :--- | :--- | :--- |
| 0.1 | 2026-10-29 | Assistant, cho owner | Bản thảo đầu tiên từ các câu trả lời của owner; ghi nhận Q-001 đến Q-009 |
| 0.2 | 2026-10-29 | Assistant, cho owner | Cập nhật 2 vòng phản hồi của owner: cơ chế đồng thuận đối tác (C7), ngân sách/thời gian/deadline để ngỏ (C2–C4), mục tiêu kết thúc dự án là bật kiếm tiền + quy trình lặp lại (rút AC2), cần dịch thuật (A4), channel mới hoàn toàn (DL1, A5) |
| 0.3 | 2026-10-30 | Assistant, cho owner | Bổ sung thực tế owner chưa rõ thuật toán YouTube (P3, G7); dẫn nguồn Fact từ source register và ghi nhận Assumption log |
| 0.4 | 2026-10-30 | Assistant, cho owner | Kiểm tra quy định YouTube chính thức (SRC-3 đến SRC-9): C5 thành Fact; làm sắc nét A1, A2, A5; mở Q-011 hỏi về hạng kiếm tiền |
| 0.5 | 2026-11-02 | Assistant, cho owner | Cập nhật dự án solo owner: loại bỏ partner; cập nhật C7 (owner tự duyệt); đóng Q-010; cập nhật A3, A4, A5 và §7 |
| 1.0 | 2026-11-02 | Assistant, cho owner | Owner chính thức phê duyệt (Gate 1 passed) |
| 1.1 | 2026-11-02 | Assistant, cho owner | Đóng Q-011: xác nhận chọn hạng chia sẻ doanh thu quảng cáo (ad-revenue tier) cho AC1 |
| 1.2 | 2026-11-02 | Assistant, cho owner | Bổ sung phân tích so sánh 2 chiến lược ứng viên trong §2.1 và §4 (Chiến lược 1: Original Remake Asset vs Chiến lược 2: Disposable Churn & Burn) |
| 1.3 | 2026-11-02 | Assistant, cho owner | Bản ngữ hóa toàn bộ sang tiếng Việt kết hợp English terminology chuẩn xác |
| 1.4 | 2026-11-02 | Assistant, cho owner | Ghi nhận quyết định D-002 chốt G1, G2, G3, G5 (ngách AMN-1 Extreme Survival & Uncharted Disasters, tiếng Anh Global Tier 1); tái định nghĩa giả định A1, A2, A4 theo đặc thù hồ sơ tai nạn thực tế |
| 1.5 | 2026-11-02 | Assistant, cho owner | Owner chốt C3 = 14 giờ/tuần (SRC-31), đóng Q-003. Ngân sách C2 và deadline C4 vẫn để owner quyết định |
| 1.6 | 2026-11-02 | Assistant, cho owner | A4 chuyển False: bảng dữ kiện do LLM lập cho pilot mâu thuẫn với báo chí 2021 (De-risk S-1 §6). Scope và tiêu chí nghiệm thu không đổi |
| 1.7 | 2026-11-03 | Assistant, cho owner | Rà soát Gate 2: A2, A4, A5 và G2 gắn nhãn Assumption cho số liệu dựa trên nguồn chưa kiểm chứng (SRC-24 ⚠️); gỡ diễn đạt tuyệt đối |
| 1.8 | 2026-11-03 | Assistant, cho owner | Owner duyệt thêm động cơ MV-4 (bài học cho khán giả): P4, O4, AC5, A6 và cập nhật DL2. Điều kiện nghiệm thu dự án (AC1, AC3, AC4) không đổi |

**Cách đọc tài liệu này:** Mỗi phát biểu đều là **Fact** (kèm nguồn dẫn), **Assumption** (kèm phương pháp kiểm chứng) hoặc **Open question** (kèm người giải quyết). Mục `TODO` không có phase sẽ do owner quyết định ngay trong Clarify. Mục `TODO → Discover phase`, `→ De-risk phase` hoặc `→ Plan phase` sẽ được giải quyết ở giai đoạn tương ứng. Các chỉ số ví dụ (*e.g.*) chỉ mang tính minh họa cho đến khi owner chốt. **The owner** là GitHub `anhembedded` ([Stakeholders](../../Stakeholders.md)). Fact dẫn nguồn bằng mã (SRC-n) từ [Source register](../../../README.md#7-source-register); mỗi Assumption đều nằm trong [Assumption log](../../../README.md#6-assumption-log).

---

## 1. Problem

### 1.1 Background
Owner muốn khởi tạo một YouTube channel mới để tạo ra nguồn thu nhập (Fact, SRC-1: "Bắt đầu từ số 0", cập nhật 2026-11-02: solo project). Nội dung video là các câu chuyện khai thác từ mạng xã hội Trung Quốc, được viết lại bằng văn phong của owner và đọc bằng AI voice (Fact, SRC-1). Do owner không đọc được tiếng Trung, toàn bộ source story được xử lý qua công cụ dịch thuật (Fact, SRC-1: "Không, cần dịch thuật"). Repository này dùng để quản lý toàn bộ kế hoạch, quyết định, nghiên cứu và theo dõi dự án; không lưu trữ file video (Fact, SRC-1). Cơ chế tổ chức công việc xem tại [PRO-001](../../../../Tasks/proposal/PRO-001.md).

### 1.2 Pains
| ID | Nỗi đau (Pain) | Bằng chứng (Evidence) |
| :--- | :--- | :--- |
| P1 | Owner chưa có thu nhập từ YouTube và đang muốn tạo ra dòng tiền từ nền tảng này. | Fact, SRC-1 |
| P2 | Owner chưa quyết định story genre, ngôn ngữ, đối tượng khán giả (audience) hay định dạng video, do đó chưa có nội dung cụ thể để bắt tay sản xuất. | Fact, SRC-1: Trả lời "Chưa quyết định" cho từng mục |
| P3 | Owner chưa nắm được cơ chế tăng trưởng của một channel trên YouTube: tín hiệu nào khiến thuật toán đề xuất video, và công thức thành công của một video là gì. | Fact, SRC-2 |
| P4 | Owner chưa biết khán giả của ngách sinh tồn muốn gì ngoài việc thỏa mãn tò mò: nếu video chỉ kể lại diễn biến, khán giả có thể không có lý do xem hết hoặc quay lại. Việc khán giả muốn rút ra bài học áp dụng được là giả định (A6), chưa có nguồn. | Assumption, A6; xem [System Thinking §2.4](../Discover/Frameworks/System-Thinking.md) (MV-3, MV-4) |

## 2. Objectives

### 2.1 Requirement versus solution
Yêu cầu cốt lõi là **một YouTube channel được bật kiếm tiền, khai thác các câu chuyện mạng xã hội Trung Quốc, với một quy trình sản xuất có thể lặp lại để mang lại thu nhập đều đặn cho owner (Fact, SRC-1)**.

Để giải quyết yêu cầu này, có 2 mô hình chiến lược ứng viên:
- **Strategy 1: Original Remake Asset (Original Script & AI Voiceover)**
  - *Cơ chế:* Source story chỉ đóng vai trò là ý tưởng cốt truyện. Script được viết lại nguyên bản 100%, đọc bằng giọng AI voice, và dựng bằng visual assets hoàn toàn mới, không tái sử dụng footage video gốc (Ràng buộc C1).
  - *Mục tiêu:* Xây dựng một tài sản số bền vững, tuân thủ tuyệt đối quy định YouTube Partner Program (C5) và bảo vệ an toàn danh tính AdSense.
- **Strategy 2: Disposable Churn & Burn (Douyin/Kuaishou Re-up & Fast Dubbing)**
  - *Cơ chế:* Tải video ngắn Douyin/Kuaishou có sẵn, áp dụng các thủ thuật lật gương/tăng tốc/đổi màu, lồng tiếng AI cấp tốc, đăng tải liên tục để đón sóng đề xuất nhằm hốt tiền AdSense trước khi kênh bị quét/ban, sau đó đổi tài khoản mới.
  - *Mục tiêu:* Khai thác dòng tiền nhanh trước khi kênh bị khai tử.
  - *Trạng thái đánh giá:* Strategy 2 bị loại khỏi phạm vi triển khai chính bởi Ràng buộc C1 ("Remake, never copy") và chính sách chống Reused Content / Inauthentic Content của YouTube (C5 b, c). Tuy nhiên, để kiểm chứng thực tế và không phỏng đoán chủ quan (đối chiếu các tuyên bố kiếm 200 triệu vào tháng thứ 3), Strategy 2 được đưa vào Discover để thẩm định toàn diện bằng dữ liệu thị trường và chính sách AdSense (Discover §5).

### 2.2 Objectives
| ID | Mục tiêu (Outcome) | Đo lường và Chỉ tiêu | Giải quyết |
| :--- | :--- | :--- | :--- |
| O1 | Channel được bật kiếm tiền (Monetized). | Trạng thái kiếm tiền. Chỉ tiêu: Được duyệt vào YouTube Partner Program nhóm ad-revenue (Fact, SRC-1: "Bật kiếm tiền + lặp lại", xác nhận Q-011). Deadline: `TODO` — owner (Q-008). | P1, P3 |
| O2 | Video được sản xuất bằng một quy trình lặp lại, phù hợp với thời gian và ngân sách của owner. | Số giờ và chi phí sản xuất mỗi video. Chỉ tiêu: Nằm trong hạn mức C2 và C3; giá trị đo thực tế `TODO → De-risk phase` (pilot video). | P1 |
| O3 | Story genre, ngôn ngữ, định dạng và công cụ được lựa chọn dựa trên dữ liệu thực tế, không phỏng đoán. | Số lượng các vùng chưa rõ G1–G4 được chốt bằng Decision Record. Chỉ tiêu: 4/4 mục trước khi sản xuất hàng loạt. | P2 |
| O4 | Mỗi video cho khán giả điều họ có thể rút ra và áp dụng (MV-4), ngoài việc thỏa mãn tò mò (MV-3). | Phần "bài học" của kịch bản đạt mục kiểm tra trong checklist (AC5). Chỉ tiêu e.g.: mọi video xuất bản; mức chính thức `TODO → Plan phase`. Hiệu quả với khán giả đo bằng bình luận và biểu đồ giữ chân, `TODO → De-risk phase` | P4 |

Doanh thu sau khi bật kiếm tiền sẽ được theo dõi trong giai đoạn ongoing operation; đây không phải mục tiêu đo lường của dự án này (Fact, SRC-1).

## 3. Deliverables
| ID | Deliverable | Mục tiêu phục vụ |
| :--- | :--- | :--- |
| DL1 | Một YouTube channel mới, đã thiết lập hoàn chỉnh, đang xuất bản nội dung và được duyệt vào Partner Program. | O1 |
| DL2 | Quy trình sản xuất video bằng văn bản (story → translation → script → voice → visuals → edit → upload) kèm checklist cho từng video, trong đó có mục kiểm tra phần "bài học" của kịch bản (AC5). | O2, O4 |
| DL3 | Các Decision Records cho story genre, ngôn ngữ & tệp audience, định dạng video và bộ công cụ sản xuất. | O3 |

## 4. Scope and grey areas
**In scope (Thuộc phạm vi dự án):**
- Lựa chọn story genre, ngôn ngữ, đối tượng khán giả, định dạng video và bộ công cụ dựa trên dữ liệu kiểm chứng.
- Thẩm định so sánh mô hình vận hành (Strategy 1 Remake Asset vs Strategy 2 Churn & Burn) dựa trên số liệu nền tảng thực tế trong Discover.
- Thiết lập channel mới và hoàn thiện quy trình sản xuất (workflow).
- Sản xuất và xuất bản video đều đặn cho đến khi channel được duyệt vào Partner Program.
- Quản lý toàn diện dự án trong repository này.

**Out of scope (Ngoài phạm vi dự án):**
- Re-upload, dịch thô hoặc chỉ chỉnh sửa sơ sài video của người khác (C1; loại bỏ việc thực thi Strategy 2).
- Lưu trữ video hoàn chỉnh, file âm thanh hay project file dựng phim trong repository này (C6); lưu trên bộ nhớ riêng của owner.
- Mở rộng quy mô doanh thu sau khi đã bật kiếm tiền. Đó là giai đoạn ongoing operation, bắt đầu khi dự án này kết thúc.

| ID | Vùng chưa rõ (Grey area) | Các ứng viên xem xét | Phương án giải quyết |
| :--- | :--- | :--- | :--- |
| G1 | Story genre (**mở lại 2026-11-03**: AMN-1 bị bỏ theo [D-011](../../../Decisions/D-011_drop-amn1-and-reopen-niche-selection.md); ngách mới do [AMN-4 Chinese History Retold](../../../Niches/AMN-4_Chinese-History-Retold/Niche.md) chọn) | Truyện dân gian & dã sử, drama gia đình, trinh thám kỳ án, ngôn tình & huyền huyễn, sinh tồn & thảm họa thám hiểm | ✅ Chốt tại Discover ([D-002](../../../Decisions/D-002_select-amn1-extreme-survival-niche.md)): **AMN-1 (Extreme Survival & Uncharted Disasters)**; kiểm chứng thực nghiệm tại `De-risk phase` |
| G2 | Ngôn ngữ video và target audience | Tiếng Anh, tiếng Việt, tiếng Trung, hoặc đa ngôn ngữ | ✅ Chốt tại Discover ([D-002](../../../Decisions/D-002_select-amn1-extreme-survival-niche.md)): **Tiếng Anh — Global Tier 1** (Mỹ, Anh, Canada, Úc; RPM \$5.00–\$9.50 là Assumption, SRC-24 ⚠️ chưa kiểm chứng) |
| G3 | Định dạng video (Video format) | Long-form video, Shorts, hoặc kết hợp cả hai | ✅ Chốt tại Discover ([D-002](../../../Decisions/D-002_select-amn1-extreme-survival-niche.md)): **Hybrid** (Long-form Documentary 15–20 phút làm trụ cột + Shorts 45–60s cắt từ cao trào làm phễu); kiểm chứng tại `De-risk phase` |
| G4 | Công cụ dịch, viết script, tạo voice, tạo visual và dựng phim | Khảo sát và benchmark trong Discover chuyên biệt cho AMN-1 | `TODO → Discover phase (EPIC-001B3), then De-risk phase` |
| G5 | Nền tảng khai thác source story | Douyin, Bilibili, Kuaishou, Xiaohongshu, Weibo, diễn đàn chuyên ngành `8264.com`, `Zhihu`, tạp chí điều tra | ✅ Chốt tại Discover ([D-002](../../../Decisions/D-002_select-amn1-extreme-survival-niche.md)): **`8264.com` (事故报告), `Zhihu`, `Jizhou Studio (极昼工作室)`, `Sanlian Lifeweek`, `Bilibili`** (Fact, SRC-24) |
| G6 | Nguồn thu nhập (Income streams) | Quảng cáo AdSense (YPP), tài trợ (sponsorship), affiliate links, các nền tảng khác | `TODO → Discover phase` |
| G7 | Cơ chế tăng trưởng: các tín hiệu thuật toán YouTube dùng để đề xuất video, và đâu là rào cản chính | Growth model (Impressions → CTR → Watch time & Retention → Recommendations → Subscribers & Watch hours); đo đạc thực tế trên video của channel (Fact, SRC-7) | `TODO → Discover phase, then De-risk phase` |

## 5. Constraints and assumptions

### 5.1 Constraints
| ID | Ràng buộc (Constraint) | Nguồn dẫn | Ảnh hưởng tới |
| :--- | :--- | :--- | :--- |
| C1 | **Remake, không bao giờ copy.** Source story chỉ dùng làm ý tưởng cốt truyện. Script là nguyên bản 100%, giọng đọc là AI voice, và footage, hình ảnh, giọng đọc, âm nhạc, text của nguồn gốc tuyệt đối không được tái sử dụng. Nguồn gốc của mọi câu chuyện đều được lưu trữ nhật ký. | Fact, SRC-1 (lựa chọn "(c)") | O2, DL2, G5, A1, A2, R-1, R-2, Q-009 |
| C2 | Ngân sách công cụ hàng tháng: Chưa thiết lập. Owner sẽ chốt con số; trước đó không chi tiền (C7). | SRC-1: "Chưa quyết định" (Q-002). Owner quyết định muộn nhất tại Plan gate. | O2, G4, R-4 |
| C3 | Quỹ thời gian hàng tuần của owner: **14 giờ/tuần**. Pilot video sẽ đo số giờ thực tế để sản xuất một video và so với mức này. | Fact, SRC-31 (owner xác nhận 2026-11-02, đóng Q-003) | O2, A3, R-3 |
| C4 | Deadline hoàn thành dự án: Chưa thiết lập. Mỗi gate có time-box hoặc stop rule riêng ([Approach §5](../Approach.md#5-gates-and-exit-criteria)). | SRC-1: "Chưa quyết định" (Q-008). Owner quyết định muộn nhất tại Plan gate. | O1, AC1 |
| C5 | Quy định bật kiếm tiền của YouTube: các ngưỡng điều kiện, chính sách Reused Content, Inauthentic Content và khai báo nội dung AI. Chi tiết bên dưới bảng. | Fact, SRC-3 đến SRC-6, kiểm tra 2026-10-30 | O1, DL1, A1, A5, R-1, R-6, R-7, Q-005, Q-009, Q-011 |
| C6 | Repository này chỉ lưu trữ tài liệu quản lý dự án; không lưu file video. | Fact, SRC-1 | DL2 |
| C7 | **The owner phê duyệt.** Owner phê duyệt mọi gate và mọi quyết định chi tiền, khởi tạo tài khoản, xuất bản, sử dụng tư liệu bên ngoài, hoặc thay đổi scope, nghiệm thu, ngân sách, deadline. | Fact, SRC-1, cập nhật 2026-11-02: solo project | §7, AC1, C2 |

**Chi tiết quy định C5** (Cập nhật từ các trang chính thức của YouTube ngày 2026-10-30; rà soát lại ở mỗi gate):
- **a. Ngưỡng điều kiện (Thresholds):** Hiện tại cần 1.000 subscribers kèm 4.000 qualified watch hours trong 12 tháng hoặc 10M qualified Shorts views trong 90 ngày (Fact, SRC-3). Đối với các channel mới nộp đơn lần đầu từ ngày **2027-02-01**, điều kiện tăng lên **8.000 qualified watch hours trong 365 ngày hoặc 20M qualified Shorts views trong 90 ngày**; các channel đã bật kiếm tiền trước đó được giữ nguyên trạng thái (Fact, SRC-4). Nhóm điều kiện thấp hơn (500 sub, 3 video trong 90 ngày, 3.000 watch hours hoặc 3M Shorts views) chỉ mở tính năng Fan Funding và Shopping, không có doanh thu quảng cáo (Fact, SRC-9). Thời gian xét duyệt thường kéo dài khoảng 1 tháng (Fact, SRC-3).
- **b. Reused content (Nội dung tái sử dụng):** Không được kiếm tiền: nội dung lấy lại từ YouTube hoặc nền tảng khác mà không có sự biên tập/bình luận mang tính sáng tạo đáng kể, bao gồm *"nội dung chỉ đơn thuần đọc lại tài liệu mà bạn không tự sáng tạo ra"* và *"video ngắn tổng hợp từ các mạng xã hội khác"*; quy định này áp dụng *"ngay cả khi bạn đã có sự cho phép của tác giả gốc"* (Fact, SRC-5). Điều này ảnh hưởng trực tiếp đến việc kịch bản remake phải biến đổi khác biệt bao xa so với câu chuyện gốc (A1, R-1).
- **c. Inauthentic content (Nội dung không trung thực):** Đổi tên từ "repetitious content" ngày 2025-07-15. Không được kiếm tiền: nội dung lặp đi lặp lại hoặc sản xuất hàng loạt, bao gồm *"nội dung tạo bằng AI từ các template chung chung hoặc thiếu tính độc đáo, tạo ấn tượng về việc sản xuất hàng loạt"* (Fact, SRC-5).
- **d. Khai báo AI (AI disclosure):** Nội dung AI mô phỏng hiện thực (realistic) bắt buộc phải khai báo khi upload; nội dung hoạt họa, kỳ ảo hoặc dùng AI hỗ trợ viết script/thumbnail/tiêu đề không cần khai báo; cố tình không khai báo nhiều lần có thể bị đình chỉ khỏi YPP (Fact, SRC-6). Việc giọng đọc thuyết minh bằng AI có bắt buộc phải khai báo hay không chưa được quy định rõ (Open question, Q-009).

### 5.2 Assumptions
| ID | Giả định (Assumption) | Phương pháp kiểm chứng | Trạng thái |
| :--- | :--- | :--- | :--- |
| A1 | Video tài liệu sinh tồn (AMN-1) tổng hợp từ đa nguồn (`8264.com` + `Zhihu`), tái cấu trúc bằng kịch bản tiếng Anh nguyên bản, kết hợp bản đồ địa hình 3D, sơ đồ mặt cắt và AI voice chất lượng cao không bị đánh giá là "đọc lại tài liệu" hay "nội dung template hàng loạt" (C5 b, c), và đủ điều kiện bật kiếm tiền. | Văn bản chính sách đã nắm rõ (SRC-5) và đối chứng các kênh *Scary Interesting*, *Fatal Breakdown* (SRC-24). Discover (EPIC-001B4): thiết lập checklist biên tập. De-risk & Production: kết quả xét duyệt channel thật. | Open |
| A2 | Khai thác dữ kiện lịch sử/địa lý của các vụ tai nạn thám hiểm có thật (tọa độ, độ cao, nhiệt độ, timeline cứu hộ — vốn không thuộc phạm vi bảo hộ bản quyền theo SRC-8), kết hợp viết lại 100% kịch bản tiếng Anh từ 2–3 nguồn và sử dụng 100% visual AI/3D tự tạo (tuyệt đối không dùng ảnh báo chí/cứu hộ gốc có bản quyền) theo C1 sẽ không dẫn đến khiếu nại bản quyền (giả định; kết quả chỉ có sau khi tải bản thử lên, S-5). | Cơ quan Bản quyền Hoa Kỳ nói bản quyền không bảo hộ dữ kiện và ý tưởng (SRC-54); cách diễn đạt vẫn được bảo hộ, nên kịch bản phải tự viết. Discover (EPIC-001B4): quy định quy trình tổng hợp đa nguồn và cấm dùng ảnh báo chí gốc. Production: ghi nhận các claim thực tế nếu có. | Open |
| A3 | Một video tài liệu sinh tồn 15–20 phút (kèm 2–3 Shorts cắt từ cao trào) có thể được sản xuất trọn vẹn trong quỹ thời gian hàng tuần của owner (C3). | De-risk: sản xuất 1 pilot video AMN-1 hoàn chỉnh, ghi nhận chính xác số giờ và chi phí từng khâu. | Open |
| A4 | Quy trình dịch thuật và trích xuất dữ kiện bằng LLM giữ được độ chính xác cao về thông số kỹ thuật, địa danh địa lý, thuật ngữ y khoa/sinh tồn (*Hypothermia, Paradoxical Undressing, Pulmonary Edema, Trimix*) và trình tự thời gian từ hồ sơ tiếng Trung, không bị hallucination số liệu dù owner không biết tiếng Trung. | Discover (EPIC-001B3): benchmark các LLM trên hồ sơ tai nạn thực tế (`8264.com`) với prompt kiểm chứng chéo số liệu. De-risk: thẩm định độ chính xác dữ kiện của pilot video. | **False** (2026-11-02, bằng chứng: De-risk S-1 §6) |
| A5 | Channel mới ngách AMN-1 có thể đạt được ngưỡng điều kiện bật kiếm tiền (từ 2027-02-01: 1.000 sub và 8.000 watch hours trong 365 ngày, hoặc 20M Shorts views trong 90 ngày) nhờ thời lượng 15–20 phút/video; tỷ lệ giữ chân cao của dòng nội dung sinh tồn là giả định chưa có nguồn. | Nắm rõ các ngưỡng (SRC-3, SRC-4) và benchmark đối thủ (SRC-24 ⚠️ chưa kiểm chứng). De-risk: số liệu thực tế của pilot. Production: tốc độ tăng trưởng thực của channel. | Open |
| A6 | Khán giả Global Tier 1 của ngách sinh tồn muốn rút ra bài học áp dụng được (MV-4) ngoài việc thỏa mãn tò mò, và điều này tăng thời gian xem hoặc khả năng quay lại. | De-risk: đọc bình luận và biểu đồ giữ chân của video thử (SRC-56); `TODO → De-risk phase`: tìm nguồn về lý do người xem thể loại này | Open |
| A7 | Vị trí các điểm trên tuyến suy ra từ ảnh bản đồ tuyến (SRC-53) với giả định bắc ở trên và xuất phát tại điểm gốc thôn Long Loan (SRC-52), sai số khoảng 2 km; điểm neo Wikipedia (F-60) cách trung điểm CP2–CP3 ước lượng khoảng 1,3 km. | Bay tới điểm trong Earth Studio, kiểm địa hình (CP2 thấp ở mép sông, CP3 cao trên sườn) và độ cao mặt đất; [Clip-Spec §2](../../../Niches/AMN-1_Extreme-Survival/Videos/baiyin-2021/Clip-Spec.md). | Open |

## 6. Acceptance

### 6.1 Acceptance criteria
Dự án được nghiệm thu hoàn thành khi đạt đồng thời AC1, AC3 và AC4 (Fact, SRC-1: "Bật kiếm tiền + quy trình lặp lại").

| ID | Tiêu chí (Criterion) | Chỉ số đo lường (Metric) | Chỉ tiêu (Target) | Phương pháp đo |
| :--- | :--- | :--- | :--- | :--- |
| AC1 | Channel được bật kiếm tiền. | Trạng thái Partner Program | Được duyệt nhóm chia sẻ doanh thu quảng cáo (1.000 sub + 8.000 watch hours hoặc 20M Shorts views; xác nhận Q-011). Deadline: `TODO` — owner (Q-008) | YouTube Studio |
| AC2 | *Rút lại từ v0.2:* Chỉ tiêu doanh thu. Doanh thu được theo dõi trong giai đoạn ongoing operation (§2.2). | — | — | — |
| AC3 | Video có thể sản xuất trọn vẹn end-to-end với quy trình lặp lại bằng văn bản, nằm trong các hạn mức. | Số giờ và chi phí mỗi video; workflow và checklist hoàn chỉnh (DL2) | Nằm trong hạn mức C2 và C3 | Nhật ký sản xuất của pilot video và các video sau |
| AC4 | Các lựa chọn cốt lõi của channel được quyết định dựa trên dữ liệu thực tế. | G1–G4 được chốt bằng Decision Records được phê duyệt | Đạt 4/4 mục | Nhật ký quyết định tại [Docs/README.md#4-decision-log](../../../README.md#4-decision-log) |
| AC5 | Mỗi video có phần bài học để khán giả rút ra và áp dụng (MV-4). Đây là tiêu chí chất lượng cho từng video, không nằm trong điều kiện nghiệm thu dự án ở trên. | Mục "bài học" trong checklist của từng video (DL2) | e.g. ít nhất một phần kết nêu điều người xem có thể tự hỏi hoặc làm; số lượng và hình thức do owner chốt, `TODO → Plan phase` | Owner kiểm kịch bản trước khi xuất bản; hiệu quả với khán giả đo sau khi đăng (bình luận, biểu đồ giữ chân) |

**Truy vết (Trace):** P1, P3 → O1 → DL1 → AC1. P1 → O2 → DL2 → AC3. P2 → O3 → DL3 → AC4. P4 → O4 → DL2 → AC5.

## 7. Approval
Phê duyệt scope và constraints để tiến vào giai đoạn Discover. Đây chưa phải quyết định chốt thể loại, ngôn ngữ, định dạng hay công cụ. The owner phê duyệt (C7).

| Tên | Vai trò | Quyết định | Ngày |
| :--- | :--- | :--- | :--- |
| The owner (GitHub `anhembedded`) | Chủ sở hữu dự án | Approved (Đã duyệt) | 2026-11-02 |

**Next:** Sau khi owner phê duyệt, giai đoạn Discover (Gate 2) sẽ nghiên cứu G1–G7, C5, A1, A2, A4 và A5. Kế hoạch được theo dõi trong [EPIC-001](../../../../Tasks/epics/EPIC-001_project-start/README.md).
