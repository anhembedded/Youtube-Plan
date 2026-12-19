# Discover — tổng kết phase

| Trường | Giá trị |
| :--- | :--- |
| Version | 1.0 (2026-11-03): tách thành tài liệu tổng kết; nghiên cứu chi tiết chuyển sang `Research/`, khung và tiêu chí sang `Frameworks/` (quy tắc một cấp trừu tượng mỗi thư mục) |
| Status | Đang mở lại sau khi bỏ AMN-1 ([D-011](../../../Decisions/D-011_drop-amn1-and-reopen-niche-selection.md)); chưa chọn ngách mới |
| Inputs | Clarify; dữ liệu thu thập 2026-11-02 và 2026-11-03 |
| Next step | Owner chọn ngách từ [Candidate-Comparison](Research/Candidate-Comparison-2026-11.md); sau đó De-risk (bài thử) |

## At a glance
| | |
| :--- | :--- |
| Vấn đề | Chọn thể loại, ngôn ngữ, định dạng và công cụ (G1 đến G4) bằng dữ liệu thật |
| Đang ở đâu | AMN-1 bị bỏ; 16 ứng viên được so theo [Niche-Criteria](Frameworks/Niche-Criteria.md), gồm tiêu chí video ngắn CR-42 đến CR-44 (D-012); owner **chưa chốt ngách** (SRC-124) |
| Chưa làm | Không ứng viên nào có số đo giờ làm, RPM hay người xem thật |
| Chờ | Owner chọn 1–2 ứng viên để làm video thử ([So sánh ứng viên §3](Research/Candidate-Comparison-2026-11.md)) |

## 1. Câu hỏi nghiên cứu và nơi trả lời
| Câu hỏi | Trả lời ở | Trạng thái |
| :--- | :--- | :--- |
| Thể loại và thị trường ngôn ngữ nào (G1, G2) | [Thị trường và thể loại](Research/Market-and-Genres-2026-11-02.md); [Sàng lọc](Research/Niche-Screening-2026-11.md); [So sánh ứng viên](Research/Candidate-Comparison-2026-11.md) | Đang chọn lại (D-011) |
| Đối thủ làm thế nào; kênh mới khởi động ra sao | [Đối thủ và khởi động](Research/Competitors-and-Cold-Start.md); số đo theo ngách trong EPIC-002, EPIC-003 | Một phần là Assumption |
| Vì sao kênh AI thất bại | [Bẫy thất bại](Frameworks/Failure-Traps.md) | Assumption (SRC-15) |
| Re-up hàng loạt có khả thi không | [Strategy 1 và 2](Research/Strategy-Original-vs-Churn-and-Burn.md) | Kết luận: không; chọn remake nguyên bản |
| Thuật toán dùng tín hiệu nào (G7) | [Tín hiệu tăng trưởng](Research/Growth-Signals.md) | Hai Fact, phần còn lại Assumption |
| Chính sách, bản quyền, khai báo AI (C5) | [Chính sách YouTube](Frameworks/YouTube-Policies-Compliance.md) | Khung chung; quy chuẩn riêng của ngách viết sau khi chọn |
| Công cụ và chi phí (G4, C2) | [AI-Tools-Benchmark](Research/AI-Tools-Benchmark.md); ElevenLabs đã mua ([D-006](../../../Decisions/D-006_use-elevenlabs-starter-for-pilot.md)) | Chuỗi sản xuất chờ ngách mới |
| Nền tảng nào trả tiền cho owner ở Việt Nam; dữ liệu nào chứng minh ngách thành công | [Nền tảng và kiếm tiền](Research/Platforms-and-Monetization-2026-11.md); [Chiến lược kiểm chứng](Frameworks/Validation-Strategy.md) (dùng chung mọi ngách) | Phiên bản 0.1; chờ owner duyệt |
| Dữ liệu đã dùng có đáng tin không | [Kiểm chất lượng dữ liệu 2026-11-04](Research/Data-Quality-Review-2026-11-04.md) | Blog kiếm tiền không đáng tin; ngưỡng KPI là mỏ neo; bảng ứng viên phần 4 là nhận định |
| Chọn ngách theo tiêu chí nào | [Niche-Criteria](Frameworks/Niche-Criteria.md) (nguồn duy nhất); nhu cầu có nguồn: [Demand-Criteria](Frameworks/Demand-Criteria.md) | Phiên bản 1.0 |

## 2. Bản đồ thư mục Discover
| Thư mục | Chứa |
| :--- | :--- |
| `Discover/` | Chỉ tài liệu tổng kết này |
| `Discover/Frameworks/` | **Khung, tiêu chí và nguyên tắc CHÍNH THỨC cấp dự án** (rút từ `Research/`, có sổ chỉ mục mã ID tại [`Frameworks/README.md`](Frameworks/README.md)): Niche-Criteria, Demand-Criteria, Failure-Traps, System-Thinking, YouTube-Policies-Compliance, Validation-Strategy, CR-22_Visual-Cost-Test |
| `Discover/Research/` | **Nghiên cứu và khảo sát CHƯA CHÍNH THỨC cấp dự án** (lưu dữ liệu đo, đối thủ, các ứng viên và phương án so sánh): Market-and-Genres, Competitors-and-Cold-Start, Strategy-Original-vs-Churn-and-Burn, Growth-Signals, Platforms-and-Monetization, Data-Quality-Review, AI-Tools-Benchmark, Niche-Screening, Candidate-Comparison, Niche-Red-Team |
| `Docs/Niches/` | Hồ sơ từng ngách ([Sổ ngách](../../../Niches/README.md)), trong đó mỗi ngách cũng tách riêng `Channel/` (thông số & nguyên tắc chính thức của kênh, có `Channel/README.md`) và `Research/` (khảo sát chưa chính thức của ngách) |

## 3. Sổ phát hiện (DS)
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
| DS-11 | Chiến lược 'Chênh lệch thông tin xuyên biên giới' (lấy mỏ tư liệu tiếng Trung xuất khẩu thành tài liệu tiếng Anh) được người soạn chấm cao nhất trong ma trận chủ quan; đây không phải số đo. Ngách AMN-1 từng là mũi nhọn số 1 đã bị bỏ (D-011). | Xác lập hướng cho kênh Global Tier 1, cần số đo riêng cho ngách mới. | Ma trận 5 trụ cột §2.6 & SRC-11, SRC-23 |
| DS-12 | (Đã gỡ 2026-11-03, D-011: bộ công cụ gắn với chuỗi sản xuất của AMN-1.) | — | — |
| DS-13 | (Đã gỡ 2026-11-03, D-011: quy chuẩn tuân thủ riêng của AMN-1.) | — | — |
| DS-14 | Ngách dự phòng kiểu "án Châu Á" (như AMN-2, ví dụ kênh Tra Án mà owner nêu 2026-11-03): chưa đủ bằng chứng để chọn; mình không đọc được trang kênh (YouTube chỉ trả tên), nên chưa biết ngôn ngữ, số liệu hay cách làm của kênh đó. Rủi ro riêng so với AMN-1: người thật bị nêu tên (nạn nhân, nghi phạm), chính sách bạo lực và "emotionally manipulative formulas" (SRC-5, SRC-21), tin vụ án do AI bịa (một bản tin năm 2025 chỉ qua kết quả tìm kiếm, chưa mở). Ưu điểm: dùng được cùng quy trình, công cụ và cách lập bảng dữ kiện. Đề xuất: giữ AMN-1 làm chính; dự phòng gần nhất là cùng ngách nhưng khác vụ (có báo cáo chính thức); chỉ mở De-risk cho ngách án khi có điều kiện chuyển (xem AMN-2 và Plan). | Giữ nguyên tắc làm nhỏ trước, không mở ngách thứ hai khi chưa có lý do đo được; cần kênh mẫu được owner xem và ghi lại nguồn của họ | Quan sát của owner 2026-11-03; SRC-5, SRC-21 |
| DS-15 | Chi phí hình ảnh mỗi video chưa từng được đo: con số "6–8 giờ mỗi video, bản đồ 3D" của D-002 dựa trên SRC-24 (chưa kiểm chứng). Pilot Baiyin cho thấy ngược lại ở một điểm: không có toạ độ chính xác thì không dựng được CAM-2, CAM-3. | Điểm 9,25/10 của AMN-1 chưa có tiêu chí chi phí hình ảnh đã đo; mở lại việc chấm ngách ở phạm vi hẹp ([D-010](../../../Decisions/D-010_reopen-niche-choice-on-visual-cost.md)). | Quan sát của owner 2026-11-03; D-002; D-009 |
| DS-16 | Quy tắc C1 (không hình của bên thứ ba) chặt hơn thông lệ của ngách án: chính sách YouTube không cấm hình vụ án có ngữ cảnh, và hai hướng dẫn ngách nêu nhiều nguồn hình hợp pháp (Assumption). | T-B chỉ đo một loại hình (slide chữ); cần owner quyết có ngoại lệ C1 hay không ([phân tích](../../../Niches/AMN-2_Dark-Asian-Investigative/Research/Crime-Niche-Visual-Sourcing.md)). | SRC-73; SRC-74, SRC-75 (Assumption) |
| DS-17 | Kho nguồn và khoảng trống thông tin sang tiếng Anh của từng ngách chưa được đếm; ">4.500 hồ sơ" là giả định (SRC-24). | Có thể làm cạn kho trước video số 50 (R-10); cần đếm CR-23, CR-24 ([Niche-Red-Team §4](Research/Niche-Red-Team.md)). | SRC-24 (Assumption); SRC-43, SRC-44 (vụ pilot đã có bài tiếng Anh) |
| DS-18 | Ứng viên AMN-4 (lịch sử Trung Quốc) thỏa phần lớn khung đánh giá của §2 ở các trụ cột nguồn, an toàn và tài sản dài hạn; chưa biết ở độ phủ tiếng Anh, đối thủ, RPM và giờ mỗi video (§2.8). | Cần bài thử 2 phút theo khuôn CR-22 và đếm độ phủ tiếng Anh trên mẫu 20 chủ đề trước khi owner duyệt. | SRC-76, SRC-77, SRC-79, SRC-80 |
| DS-19 | Chương trình trả tiền theo lượt xem tùy nơi người làm sống. Owner ở Việt Nam: YouTube Partner Program mở, TikTok Creator Rewards và Spotify Partner Program không mở. | Ý "TikTok lấy tiền trước" không dùng được; TikTok chỉ là nơi đo khán giả, tiền đầu tiên từ YouTube (cả Shorts). Mọi ngách được kiểm chứng bằng cùng một quy trình video ngắn ([Chiến lược kiểm chứng](Frameworks/Validation-Strategy.md)). | SRC-113, SRC-114, SRC-115, SRC-116 |
| DS-20 | Theo tiêu chí video ngắn, ứng viên hợp nhất là N2 Hiện vật bảo tàng và TP-7 Nghề trước và sau AI; TP-1 và AMN-5 mạnh ở phân biệt nhưng yếu hơn ở câu mở, AMN-5 phải đổi định dạng ngủ. Mọi ô là nhận định. Chính sách TikTok, Meta, YouTube không phạt đăng chéo nội dung tự làm nếu file sạch logo nền tảng. | Chọn ngách bằng số đo video thử, không bằng nhận định thêm ([So sánh ứng viên](Research/Candidate-Comparison-2026-11.md), [Nền tảng §2a](Research/Platforms-and-Monetization-2026-11.md)). | SRC-120, SRC-121, SRC-122, SRC-123 |
| DS-21 | AMN-8 (hiện vật bảo tàng): ảnh và dữ liệu CC0 có ở ít nhất ba bảo tàng; video ngắn về hiện vật Việt Nam, Đông Nam Á mỏng nhưng ít lượt xem; kể lại mô tả bảo tàng trên ảnh tĩnh là nội dung không kiếm tiền được. | Owner duyệt Gate 2 của AMN-8; chỉ video thử phân biệt được chỗ trống với thiếu nhu cầu ([Discover EPIC-004](../../../Niches/AMN-8_Museum-Object-Stories/Research/Discover.md)). | SRC-5, SRC-126 đến SRC-131 |
| DS-22 | Từ 2027-02-01, YouTube chỉ chia doanh thu Shorts cho tháng mà kênh có ít nhất 10 triệu lượt xem Shorts hợp lệ trong 90 ngày trước đó; doanh thu Shorts tách khỏi doanh thu video dài. | Thu nhập chỉ từ Shorts đòi khoảng 111.000 lượt xem mỗi ngày liên tục; phần "tiền từ YouTube Shorts" của D-012 khó hơn; owner xem lại đường kiếm tiền (R-13). | SRC-139 |
| DS-23 | AMN-11 (tư duy kỹ sư phần mềm thời AI): video tiếng Việt về thiết kế phần mềm phần lớn đã cũ; góc "dùng AI sai cách" đã có video dài; người Việt tìm khái niệm phần mềm thì gặp video tiếng Anh nhiều lượt xem, video tiếng Việt có nhưng nhỏ (SRC-257); quy mô khán giả chưa đo (530.000 của TopDev 2023 là lực lượng lao động công nghệ và CNTT, không phải số lập trình viên, SRC-261), không nên dựa vào quảng cáo Shorts; nội dung không cần tư liệu bên thứ ba. | G1, G2, C1, O1, R-13, R-20 đến R-23 | [Discover AMN-11](../../../Niches/AMN-11_Software-Engineering-Thinking/Research/Discover.md) (SRC-250, SRC-253, SRC-255) |
| DS-24 | AMN-14 (`ConMeoBietBoi` — giải thích cơ chế `PIL-01` + `PIL-02`, tiếng Việt, trục `16:9` 8–12 phút + Shorts phễu, lộ mặt Hybrid): tên *"Kỹ sư chơi ghita"* trùng 10/10 video dạy guitar (`SRC-479`), còn `ConMeoBietBoi` sạch trùng tên nhưng bản có dấu ra nhạc thiếu nhi; thị trường Việt có cầu >100k–1,76M lượt xem cho cơ chế nền tảng (cũ 4–7 năm) và thiếu bài bóc tách cơ chế khi có tin thời sự (vd nổ gas); điểm nghẽn chính là quỹ 14 giờ/tuần (C3) cho quay Hybrid + đồ họa dài. | G1, G2, G3, C3, O1, R-37 đến R-41, A33 đến A37 | [Discover AMN-14](../../../Niches/AMN-14_Everything-Explained/Research/Discover.md) (SRC-478, SRC-479, SRC-228, SRC-340) |
| DS-25 | AMN-15 (*English Learning System* — `SL-04` tiếng Anh giao tiếp tự nhiên cho người lớn/SV): `SRC-546.tsv` (`124` dòng trên `13` truy vấn VN) cho thấy từ vựng THPT *Global Success* đã phủ dày bởi `VietJack`/`OLM` (video mới chỉ `25–923` lượt), còn nhóm giao tiếp tự nhiên/phản xạ/truyện song ngữ đạt `100k–3,6M` lượt và tách thành 3 mảnh rời (mẹo học, đọc 100 câu, truyện thiếu *Active Recall*). Biến số chặn là tải `C3 = 35 giờ/tuần` chia 4 ngách, rủi ro *Inauthentic Content* (`SRC-228`) và độ tự nhiên ngữ điệu AI. | G1, G2, G3, C3, C5, O1, O4, R-42 đến R-47, A38 đến A43 | [Discover AMN-15](../../../Niches/AMN-15_English-Learning-System/Research/Discover.md) (SRC-546, SRC-86, SRC-228, SRC-340, SRC-545) |
| DS-26 | AMN-17 BÓC NGHĨA có cầu kế bên ngoài hẹn hò, nhưng mức xem của hai Short công sở gần định vị rất khác nhau. Khuyến nghị khởi đầu từ Dịch Cabin về công sở, chờ Gate 2 và suất | G1, O5, A56, R-56 | [AMN-17 DS-1](../../../Niches/AMN-17_Boc-Nghia/Research/Discover.md#6b-discover-findings) (SRC-645, SRC-646) |



## 4. Mục cũ của tài liệu này nay ở đâu
Các tài liệu khác có thể trích "Discover §x" theo bản cũ; bảng này chỉ chỗ mới.

| Mục cũ | Nay ở |
| :--- | :--- |
| §1 Thị trường và RPM; §2.1 đến §2.3 phổ thể loại; §2.5 đến §2.8 ngách trong ngách, ma trận 5 trụ cột, kết luận cũ | [Market-and-Genres](Research/Market-and-Genres-2026-11-02.md) |
| §2.4 Ba bẫy hệ thống; §4 TR-1 đến TR-5 | [Failure-Traps](Frameworks/Failure-Traps.md) |
| §3 Đối thủ và khởi động | [Competitors-and-Cold-Start](Research/Competitors-and-Cold-Start.md) |
| §5 Strategy 1 và 2 | [Strategy-Original-vs-Churn-and-Burn](Research/Strategy-Original-vs-Churn-and-Burn.md) |
| §6 Chuỗi sản xuất | §1 ở trên (dòng công cụ) và [AI-Tools-Benchmark](Research/AI-Tools-Benchmark.md) |
| §7 Tín hiệu tăng trưởng | [Growth-Signals](Research/Growth-Signals.md) |
| §8 Chính sách | [YouTube-Policies-Compliance](Frameworks/YouTube-Policies-Compliance.md) |
| §9 Sổ phát hiện | §3 ở trên |
| §9.1 Tiêu chí bổ sung | [Niche-Criteria](Frameworks/Niche-Criteria.md) |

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
- **SRC-29:** Midjourney Official Subscription Plans & Commercial Usage (Basic vs Standard) — https://docs.midjourney.com/plans (Kiểm tra 2026-11-02).
- **SRC-30:** Blackmagic Design DaVinci Resolve Official Specifications & Features Matrix — https://www.blackmagicdesign.com/products/davinciresolve (Kiểm tra 2026-11-02).
