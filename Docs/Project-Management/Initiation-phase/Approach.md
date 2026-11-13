# Approach — Phương thức vận hành dự án

## At a glance
| Mục | Nội dung |
| :--- | :--- |
| Method | Quy trình 6 gates: Clarify, Discover, De-risk, Plan, Implement, Validate. Dữ liệu thực tế đi trước cam kết; thực hiện 1 pilot video trước khi sản xuất hàng loạt. |
| Where we are | Gate 1 duyệt lại (Clarify 2.x, D-012). Gate 2 và 3 tính theo từng ngách: AMN-8 qua Gate 2 (2026-11-04); AMN-9 chưa làm Discover. Chưa có video thử nào. |
| Biggest risk | R-17: video của bất kỳ ngách nào bị coi là nội dung tái sử dụng hoặc rập khuôn nên không kiếm tiền được; với AMN-8 là R-14. R-13: Shorts chỉ chia tiền khi giữ 10 triệu lượt xem mỗi 90 ngày. |
| Next | De-risk của AMN-8 trước ([D-017](../../Decisions/D-017_amn8-derisk-first-amn9-later.md)); sau đó Discover mỏng của AMN-9. |

| Trường | Giá trị |
| :--- | :--- |
| Version | 0.8 (thêm R-19: dựng thuê ngoài, D-021) · 0.7 (gate theo từng ngách và theo giả định, D-015; dọn rủi ro của AMN-1; thêm R-17, R-18) |
| Date | 2026-11-04 |
| Lịch sử thay đổi | v0.1: Bản thảo ban đầu; v0.2: Cập nhật chính sách YouTube C5; v0.3: Chuyển sang solo owner project (quyền phê duyệt thuộc về owner SH-1); v0.4: Baseline được duyệt; v0.5: Bản ngữ hóa tiếng Việt kết hợp English terminology; v0.6: Tái đánh giá rủi ro R-1, R-2, R-5, R-6, R-8 sau khi chốt ngách AMN-1 (D-002); v0.7 (2026-11-03): R-5 nâng lên High vì RPM chưa có nguồn hợp lệ, cập nhật trạng thái đầu tệp. |

---

## 1. Principles
1. **Không cam kết khi chưa có dữ liệu (No commitment before evidence):** Không cố định công cụ, ngân sách hay timeline trước khi các ẩn số được giải quyết. Trước Gate 3, chỉ lập kế hoạch chi tiết cho gate kế tiếp.
2. **Ưu tiên giả định rủi ro nhất (Riskiest assumption first):** Thứ tự công việc được sắp xếp theo công thức `Impact × Uncertainty` (§7), không làm việc dễ trước.
3. **Thực hiện vòng lặp nhỏ nhất trước (Smallest end-to-end first):** Sản xuất 1 pilot video hoàn chỉnh (từ khâu chọn story đến khi upload thành công) trước khi làm hàng loạt, làm series hay mở rộng ngôn ngữ/kênh thứ hai.
4. **Minh bạch nhãn dữ liệu (Facts are labelled):** Mọi phát biểu đều phải phân định rõ là Fact (kèm nguồn và ngày kiểm chứng), Assumption (kèm phương pháp verify) hoặc Open question (kèm người chịu trách nhiệm trả lời).
5. **Remake, không bao giờ copy (Remake, never copy):** Tuân thủ tuyệt đối [Clarify C1](Clarify/Clarify.md#51-constraints).

Quy trình chi tiết của các gate được mô tả trong [Project-Process](../../Project-Process/Guide/Thinking%20New%20project.md).

## 2. How the work is organised
Cấu trúc repository, quy tắc định danh ID, quy trình ra quyết định và luồng chuyển đổi từ ý tưởng sang Epic và Task được quy định tại [PRO-001](../../../Tasks/proposal/PRO-001.md). Tài liệu dự án được lưu trữ tại thư mục `Docs/`; tiến độ công việc được theo dõi tại `Tasks/` trên [Board](../../../Tasks/README.md).

## 3. Who decides
**The owner** (`Nathan Tran`) là người duy nhất có quyền quyết định mọi vấn đề liên quan đến: chi tiêu ngân sách, lựa chọn công cụ/dịch vụ, khởi tạo tài khoản, xuất bản nội dung, sử dụng tư liệu của bên thứ ba, hoặc thay đổi scope, Acceptance Criteria, ngân sách hay deadline ([Clarify C7](Clarify/Clarify.md#51-constraints)). Mọi lựa chọn kỹ thuật khác được ghi lại trong Decision Record và báo cáo cho owner. Danh sách phê duyệt được lưu tại [Docs/README.md#3-approvals](../../README.md#3-approvals). Danh sách các bên liên quan xem tại [Stakeholders](../Stakeholders.md).

## 4. Life cycle
Vòng đời phát triển theo mô hình tiệm tiến (Incremental). Gates 1–4 được quản lý và theo dõi trong [EPIC-001](../../../Tasks/epics/EPIC-001_project-start/README.md). Gate 4 (Plan) sẽ xây dựng roadmap các Epic cho Gates 5 và 6 (`TODO → Plan phase`).

## 5. Gates and exit criteria
Một gate chỉ được coi là hoàn thành (passed) khi thỏa mãn Exit Criterion và có bằng chứng (evidence) được liên kết tại [Docs/README.md](../../README.md). Việc merge code/task đơn thuần không đồng nghĩa với việc pass gate.

| Gate | Bước | Exit criterion | Evidence | Time-box hoặc Stop rule |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Clarify | Charter làm rõ why, what, scope, constraints và done; mọi câu hỏi của owner đã được giải đáp hoặc chuyển thành Open question; owner phê duyệt Clarify §7. | Clarify §7 và bảng approvals | 2 vòng câu hỏi với owner (hoàn thành 2026-10-29); các mục chưa rõ chuyển tiếp |
| 2 | Discover (theo từng ngách) | Discover mỏng của ngách ([D-015](../../Decisions/D-015_operating-system-thin-discover-independent-review.md)): mười mảng bằng chứng ở mức "có gì loại ngách không", đối chiếu các mã Clarify, rủi ro thành mã R, và **các giả định rủi ro nhất của ngách đã ghi mã A kèm thí nghiệm sẽ kiểm chúng** ([Niche-Criteria §4, §5](Discover/Frameworks/Niche-Criteria.md)). Mục `TODO → Discover phase` cấp dự án có kết quả hoặc chuyển giao. Đã qua kiểm tra độc lập | `Docs/Niches/<ngách>/Research/Discover.md`; owner duyệt ở `Docs/README.md` §3 | Một buổi làm việc mỗi ngách (e.g.); quá thì báo owner |
| 3 | De-risk (theo từng ngách) | Mỗi giả định rủi ro nhất của ngách có kết luận Holds hoặc False từ spike hay số đo (video thử), và mọi P, O, AC, R, D dựa trên nó đã cập nhật theo (lan ngược); rủi ro tính cho ngách (xem dưới bảng) có kết luận hoặc phương án được duyệt; giả định False dẫn tới quyết định của owner | Tệp spike S-n trong `Videos/<topic>-<year>/` của ngách | Mỗi spike có time-box riêng |
| 4 | Plan | Milestones và roadmap các epic với scope, schedule, resources; **mọi cam kết trích S, DS và nêu giới hạn của các A, R còn mở**; ngưỡng KPI đặt từ số đo nền (G9) | Tài liệu Plan | `TODO → Plan phase` |
| 5 | Implement | Mỗi Epic trong roadmap đều đạt các exit criteria đề ra. | File README và tracking của từng Epic | Thiết lập riêng cho từng Epic |
| 6 | Validate | Đạt toàn bộ các Acceptance Criteria nêu tại [Clarify §6.1](Clarify/Clarify.md#61-acceptance-criteria). | Số liệu đo đạc thực tế đối chiếu từng tiêu chí | `TODO → Plan phase` |

Gate 2 và Gate 3 tính riêng cho từng ngách; gate đã qua của một ngách không chuyển sang ngách khác (AMN-1 qua Gate 2 ngày 2026-11-02, nay đã bỏ). Vị trí loạt thử trong các gate: [Chiến lược kiểm chứng §1a](Discover/Frameworks/Validation-Strategy.md).

**Giả định rủi ro nhất** của một ngách là các giả định có Impact × Uncertainty cao nhất (§1); tối thiểu một giả định cho mỗi mảng có thể giết ngách: nguồn và quyền (DA-6), chính sách (DA-8), và mối nối giữa số liệu video ngắn với tiền (A9). Ở hai mảng DA-6 và DA-8, nguồn phải là trang chính thức hoặc nguồn thứ cấp đáng tin, không phải blog.

**Khi một giả định rủi ro nhất là False ở Gate 3:** chạy checklist đổi hướng (đổi góc, đổi cách làm, hoặc bỏ ngách) và owner quyết trước Plan. Rủi ro tính cho Gate 3 của một ngách là các R ghi tên ngách đó và các R chung có mức High trở lên mà video thử đo được (e.g. R-12, R-17, R-18).

**Vào Plan (Gate 4):** ít nhất một ngách đã qua Gate 3 và owner đã chọn ngách (G1).

## 6. Reporting
Mọi status report đều phải mở đầu bằng kết luận (Lead with the conclusion). Sau đó trình bày vị trí hiện tại (Gate và step), các yếu tố đang chặn gate tiếp theo (blockers) và ai có thẩm quyền xử lý, những việc đã hoàn thành, các rủi ro mới xuất hiện hoặc thay đổi, và bước hành động kế tiếp.

## 7. Risk register
> Cập nhật 2026-11-04 (thay ghi chú sau D-002 ngày 2026-11-02): [D-012](../../Decisions/D-012_validate-niche-with-short-video-first.md) đổi hướng sang kiểm chứng ngách bằng video ngắn trước. R-1, R-2, R-3, R-9, R-10 viết riêng cho AMN-1 nên đã đóng (2026-11-04); R-4 đến R-8 là rủi ro chung, còn mở. Cách các gate chứa loạt thử: [Chiến lược kiểm chứng §1a](Discover/Frameworks/Validation-Strategy.md).

Mức độ ưu tiên (Priority) = Impact × Uncertainty. Mọi rủi ro được coi là Assumption cho đến khi có kết quả từ spike hoặc số liệu đo đạc thực tế để đóng lại.  lựa chọn ngách **AMN-1: Extreme Survival & Uncharted Disasters**).

| ID | Phát biểu rủi ro (Risk statement) | Priority | Response | Status |
| :--- | :--- | :--- | :--- | :--- |
| R-1 | Nếu YouTube đánh giá video tài liệu sinh tồn (AMN-1) là đọc lại tài liệu có sẵn hoặc sản xuất hàng loạt theo template AI (Clarify C5 b, c), channel bị từ chối bật kiếm tiền, dẫn đến O1 thất bại. | 🔥 Very high (Impact: High, Uncertainty: High) | Mitigate | Closed 2026-11-04: viết cho AMN-1, ngách đã bỏ (D-011); rủi ro tương ứng của ngách mới ghi riêng (e.g. R-14) |
| R-2 | Nếu sử dụng trực tiếp bài báo đơn lẻ mà không tổng hợp đa nguồn, hoặc vô tình sử dụng ảnh hiện trường/cứu hộ có bản quyền trong video AMN-1, channel có thể bị khiếu nại bản quyền hoặc Copyright Strike. (Rủi ro bản quyền cốt truyện giảm nhờ dữ kiện lịch sử không bị bảo hộ theo SRC-8, nhưng rủi ro bản quyền hình ảnh cần kiểm soát chặt). | 🟡 Medium (Impact: High, Uncertainty: Low) | Mitigate | Closed 2026-11-04: viết cho AMN-1, ngách đã bỏ (D-011); rủi ro tương ứng của ngách mới ghi riêng (e.g. R-14) |
| R-3 | Nếu thời gian làm một video tài liệu sinh tồn 15–20 phút (kèm bản đồ 3D, sơ đồ mặt cắt và AI visuals) vượt quá quỹ thời gian hàng tuần của owner (C3), channel không thể xuất bản đều đặn. | 🔥 Very high (Impact: High, Uncertainty: High) | Mitigate | Closed 2026-11-04: viết cho AMN-1, ngách đã bỏ (D-011); rủi ro tương ứng của ngách mới ghi riêng (e.g. R-14) |
| R-4 | Nếu chi phí công cụ (giọng AI, tạo hình, dựng) vượt quá ngân sách của owner (C2), bắt buộc phải thay đổi quy trình sản xuất. | 🟠 High (Impact: Medium, Uncertainty: High) | Mitigate | Open |
| R-5 | Nếu ngôn ngữ và tệp khán giả mục tiêu có RPM quá thấp, channel bật kiếm tiền xong nhưng thu nhập không đáng kể (P1). | 🟠 High (Impact: High, Uncertainty: High — RPM chưa có nguồn hợp lệ; D-002 chọn ngôn ngữ nhưng không chứng minh RPM) | Mitigate | Open; RPM chưa có nguồn đo (CR-38); số liệu của D-002 là Assumption đã cũ |
| R-6 | Nếu chính sách của YouTube về nội dung AI thay đổi hoặc video dùng hình AI trông như thật bị phạt do không gắn nhãn *Altered/Synthetic Content* đúng quy định (Clarify C5 d, SRC-6), channel đang hoạt động có thể bị tắt kiếm tiền đột ngột. | 🔥 Very high (Impact: High, Uncertainty: High) | Mitigate, monitor | Open |
| R-7 | Nếu channel mới không đạt được ngưỡng điều kiện YPP mới từ 2027-02-01 (8.000 watch hours trong 365 ngày hoặc 20M Shorts views trong 90 ngày; Clarify C5 a), tiêu chí AC1 thất bại. | 🟠 High (Impact: High, Uncertainty: Medium — chưa có số đo của kênh; xem thêm R-13) | Mitigate | Open |
| R-8 | Nếu công cụ dịch/LLM làm sai lệch hoặc tự bịa (hallucinate) dữ kiện, con số, tên riêng hoặc thuật ngữ của câu chuyện, video sẽ mất uy tín với khán giả. | 🟠 High (Impact: High, Uncertainty: Medium) | Mitigate | **Đã xảy ra trên giấy** (2026-11-02, De-risk S-1 §6): bảng dữ kiện LLM mâu thuẫn với nguồn; biện pháp mới: mọi dữ kiện sự vụ cần nguồn có link do người đối chiếu |
| R-9 | Nếu video nêu tên nạn nhân hay nghi phạm thật và kể lại bi kịch theo cách khai thác (kịch hóa, chi tiết gây sốc, quy lỗi cho cá nhân), channel gây hại cho người thật và có thể mất kiếm tiền hoặc bị khiếu nại. | 🟠 High (Impact: High, Uncertainty: Medium — [System Thinking §3.4](Discover/Frameworks/System-Thinking.md): vùng xám G-1 đến G-7, bẫy TR-12 đến TR-22) | Mitigate | Closed 2026-11-04: viết cho AMN-1, ngách đã bỏ (D-011); rủi ro tương ứng của ngách mới ghi riêng (e.g. R-14) |
| R-10 | Nếu số vụ có nguồn chính thức đọc được và còn khoảng trống tiếng Anh quá ít (hoặc làm hình mỗi vụ quá tốn), kho nguyên liệu cạn trước video số 50 và quy trình không lặp lại được (AC3). | 🔥 Very high (Impact: High, Uncertainty: High — chưa ai đếm số vụ; [Niche-Red-Team](Discover/Research/Niche-Red-Team.md), CR-23, CR-24) | Mitigate | Closed 2026-11-04: viết cho AMN-1, ngách đã bỏ (D-011); rủi ro tương ứng của ngách mới ghi riêng (e.g. R-14) |
| R-11 | Nếu một nền tảng đổi danh sách nước hoặc điều kiện kiếm tiền (C8), hoặc YouTube đổi ngưỡng (C5 a), giai đoạn 2 có thể chậm hoặc phải đổi nơi kiếm tiền. | Medium (Impact: High, Uncertainty: Low — đã có trang chính thức ngày 2026-11-04, SRC-113, SRC-114) | Kiểm lại trang chính thức trước mỗi gate; không dựa vào nền tảng chưa xác nhận cho Việt Nam | Open |
| R-13 | Nếu kênh chỉ sống bằng Shorts, từ 2027-02-01 tháng nào dưới 10 triệu lượt xem Shorts trong 90 ngày thì không được chia doanh thu Shorts, dù đã vào Partner Program (SRC-139). | High (Impact: High, Uncertainty: Medium — điều kiện có nguồn chính thức, lượt xem của kênh chưa đo) | Owner xem lại đường kiếm tiền sau giai đoạn 1 (Shorts hay video dài, D-012); theo dõi KPI-8 | Open; owner giữ O1, AC1 và quyết đường kiếm tiền ở Plan (D-016) |
| R-12 | Nếu tín hiệu của video ngắn không chuyển thành sub và lượt xem đủ để đạt ngưỡng YouTube (A9), một ngách "qua kiểm chứng" vẫn có thể không ra tiền. | High (Impact: High, Uncertainty: High — chưa có số đo) | Theo dõi KPI-8 trong mỗi loạt thử ([Chiến lược kiểm chứng](Discover/Frameworks/Validation-Strategy.md)); owner xem lại sau loạt đầu | Open |
| R-14 | (AMN-8) Nếu kịch bản kể lại thẻ mô tả của bảo tàng trên ảnh tĩnh, video bị coi là đọc lại tài liệu hoặc trình chiếu ảnh và không kiếm tiền được (Clarify C5 b, SRC-5). | High (Impact: High, Uncertainty: Medium — điều cấm có nguồn chính thức; ranh giới cụ thể chưa kiểm) | Kịch bản tổng hợp ít nhất hai nguồn, có góc riêng; hình có chuyển động; kiểm A10 ở De-risk ([Discover AMN-8 §4.4](../../Niches/AMN-8_Museum-Object-Stories/Research/Discover.md)) | Open |
| R-15 | (AMN-8) Nếu video kể một hiện vật có nguồn gốc tranh chấp (e.g. tượng Khmer bị buôn lậu, SRC-135) như chuyện bình thường, kênh mất uy tín với cộng đồng gốc. | Medium (Impact: Medium, Uncertainty: Medium) | Kiểm nguồn gốc từng hiện vật trước khi chọn: lọc tên người buôn và mốc 17/11/1970 (SRC-148), đã áp cho 20 hiện vật của [AMN-8 S-1](../../Niches/AMN-8_Museum-Object-Stories/Research/S1_object-shortlist.md) | Open |
| R-16 | (AMN-8) Nếu mọi video dùng một khuôn, người xem nhờn và phân phối giảm (PSY-2). | Medium (Impact: Medium, Uncertainty: High — chưa có nghiên cứu) | Đổi dạng câu chuyện giữa các video; đo KPI-1, KPI-2 theo thứ tự | Open |
| R-17 | (mọi ngách) Nếu video bị YouTube coi là nội dung tái sử dụng hoặc rập khuôn (C5 b, c; SRC-5), kênh không được bật hoặc bị tắt kiếm tiền. | 🔥 Very high (Impact: High, Uncertainty: High — chưa có video nào được xét) | Mỗi ngách ghi cách tránh riêng (e.g. R-14); kiểm từng video thử theo C5 | Open |
| R-18 | (mọi ngách) Nếu giờ làm một video vượt nhịp đăng của loạt thử trong 14 giờ/tuần (C3), quy trình không lặp lại được (AC3). | 🟠 High (Impact: High, Uncertainty: High — chưa đo, KPI-7) | Đo giờ ở video thử đầu tiên của mỗi ngách; khâu dựng thuê ngoài từ video thử 01 của AMN-8 (D-021), giờ của owner còn tạo giọng, giao việc và nghiệm thu | Open |
| R-19 | (mọi ngách) Nếu người dựng thuê ngoài giao trễ, làm sai gói giao việc, hoặc tự thêm tài nguyên không rõ giấy phép (nhạc, ảnh kho, mẫu, ảnh AI), video phải làm lại, chậm loạt thử, hoặc bị khiếu nại bản quyền (C1, C5 b); phụ thuộc một người làm quy trình không lặp lại được (AC3). | 🟠 High (Impact: High, Uncertainty: Medium — chưa làm việc với người dựng nào) | Gói giao việc bằng văn bản theo mẫu, chỉ dùng tài nguyên trong gói; nghiệm thu theo checklist trước khi trả tiền; người dựng giao cả file dự án; ghi thời gian chờ và số lần sửa ở Results.md; có phương án dự phòng là owner tự dựng (D-019) | Open |
| R-20 | (AMN-11) Nếu kênh dựa vào doanh thu quảng cáo Shorts (10 triệu lượt xem Shorts hợp lệ trong 90 ngày, SRC-263) trong khi quy mô khán giả kỹ thuật tiếng Việt chưa đo (530.000 là lực lượng lao động công nghệ và CNTT ước tính, không phải số lập trình viên, SRC-261), kênh qua kiểm chứng vẫn không ra tiền (O1, A16). | 🟠 High (Impact: High, Uncertainty: High) | Không dựa vào quảng cáo Shorts; ở Plan so ba kịch bản: chỉ video ngắn, video ngắn cộng video dài, nội dung cộng tài trợ và sản phẩm số ([Discover AMN-11 §4 DA-5](../../Niches/AMN-11_Software-Engineering-Thinking/Research/Discover.md)) | Open |
| R-21 | (AMN-11) Nếu một video nói sai về kỹ thuật hay về một công cụ, người làm nghề bác công khai và uy tín kênh giảm (C5, A14). | 🟠 High (Impact: High, Uncertainty: Medium) | Mỗi khẳng định có nguồn hoặc code chạy được; kiểm độc lập dữ kiện (D-035); không chê công cụ hay người thật | Open |
| R-22 | (AMN-11) Nếu mọi video mở bằng "AI làm sai", người xem nhận ra khuôn và nhờn; chủ đề cũ theo công cụ (CR-39). | Medium (Impact: Medium, Uncertainty: High) | Bốn loại câu mở luân phiên (AMN-11 CH-3); bài học là nguyên lý bền | Open |
| R-23 | (AMN-11) Nếu người xem kỹ thuật không tin giọng AI không lộ mặt (Q-009), kênh có lượt xem nhưng không có người theo dõi (KPI-3, A14). | 🟠 High (Impact: High, Uncertainty: High) | Hệ thống niềm tin (AMN-11 CH-5); ngưỡng KPI và tiêu chí dừng đặt ở EPIC-008A trước video đầu; đọc tín hiệu thất bại theo tầng (câu mở, mạch kể, giải thích, niềm tin, sản xuất) trước khi đổi; ít nhất một vòng chỉnh trước khi dừng, trừ lỗi nghiêm trọng về dữ kiện, chính sách, sản xuất | Open |
| R-24 | (AMN-11) Nếu một mô hình hệ thống trong video dùng tham số tự đặt mà người xem hiểu là dự báo hay số đo, video gây hiểu lầm và mất uy tín (A14, R-21). | Medium (Impact: Medium, Uncertainty: Medium) | Ghi rõ "mô hình minh họa", hiện giả định trên hình; tham số lấy từ nguồn khi có; kiểm dữ kiện như mọi kịch bản | Open |
| R-25 | (AMN-11) Nếu hoạt hình làm người xem hiểu một mô hình đơn giản là sự thật phổ quát, kênh dạy sai và mất uy tín với người làm nghề (R-21). | Medium (Impact: Medium, Uncertainty: Medium) | Thẻ mô hình và bảng khái niệm cần cẩn thận (AMN-11 CH-4); hiện giả định và giới hạn trên hình | Open |
| R-26 | (AMN-11) Nếu nội dung đúng nhưng người xem không có lý do tin người nói, kênh không có người theo dõi (A14, KPI-3). | 🟠 High (Impact: High, Uncertainty: High) | Code công khai, nguồn, hồ sơ kỹ thuật, sửa lỗi công khai (AMN-11 CH-5) | Open |
| R-27 | (AMN-11) Nếu kênh liên tục nói AI sai, nó bị nhìn là kênh chống AI và mất người làm nghề đang dùng AI (A13). | Medium (Impact: Medium, Uncertainty: Medium) | Cân bằng về AI (AMN-11 CH-3 c) | Open |
| R-28 | (AMN-12) Nếu kênh kể tin chỉ đọc lại tin hoặc dùng mẫu giống nhau cho nhiều video, YouTube coi là nội dung tái sử dụng hoặc lặp và không bật kiếm tiền cho cả kênh (SRC-341). | High (Impact: High, Uncertainty: Medium) | Mỗi video có bình luận và giá trị riêng; không đọc lại tin | Open |
| R-29 | (AMN-12) Nếu không có hình hợp pháp cho tin (ảnh báo, video mạng xã hội là tác phẩm có bản quyền), mỗi video thiếu hình hoặc phải dùng hình không được phép. | High (Impact: High, Uncertainty: Medium) | Spike nguồn hình trước video thử (A22) | Open |
| R-30 | (AMN-12) Nếu tin sai hoặc một chiều, hay nêu người thật, kênh đăng tin sai hoặc gây tranh chấp. | High (Impact: High, Uncertainty: Medium) | Quy tắc chọn tin và hai nguồn độc lập (Q-023) | Open |
| R-31 | Từ 2027-02-01 kênh mới cần 8.000 giờ xem hợp lệ trong 365 ngày hoặc 20 triệu lượt Shorts trong 90 ngày (SRC-340): AC1 khó đạt hơn nhiều nếu chỉ làm video ngắn. | High (Impact: High, Uncertainty: Low) | Q-024: owner chọn con đường tới Chương trình đối tác | Open |
| R-32 | (AMN-13) Nếu lời kể hay hình có thương tích, chết chóc, bom đạn rõ, YouTube hạn chế hoặc tắt quảng cáo (SRC-345), kể cả trong video lịch sử. | High (Impact: High, Uncertainty: Medium) | Kể không đồ họa; kiểm hình thu nhỏ, tiêu đề; đo nhãn quảng cáo (A27) | Open |
| R-33 | (AMN-13) Nếu video bị coi là một chiều hay tuyên truyền, hoặc nêu sai sự kiện, kênh mất niềm tin của khán giả Mỹ và dễ bị tranh cãi. | High (Impact: High, Uncertainty: Medium) | Nêu rõ nguồn và ai nói; kiểm hai nguồn; giới hạn của owner (Q-025) | Open |
| R-34 | (AMN-13) Nếu các kênh lớn về chiến tranh Việt Nam đã phủ góc nhìn người Việt, kênh mới không có chỗ đứng. | Medium (Impact: High, Uncertainty: High) | KPI lượt xem trung vị của loạt thử (A26) | Open |
| R-35 | (AMN-13) Nếu một video dài tốn nhiều giờ hơn C3 cho phép, nhịp đăng thấp và 8.000 giờ xem không tới được trong 365 ngày. | High (Impact: High, Uncertainty: High) | Đo giờ video dài đầu tiên (A28); Shorts cắt từ video dài để dùng lại công việc | Open |
| R-36 | (AMN-13) Nếu owner, sống ở Việt Nam, đăng nội dung về chủ đề nhạy cảm chính trị (nhất là sự ra đi sau 1975), có thể có rủi ro pháp lý hoặc an toàn cá nhân mà dự án chưa kiểm. | High (Impact: High, Uncertainty: High) | Owner trả lời không vướng quy định (D-091, 2026-11-13); trợ lý chưa kiểm luật Việt Nam; xem lại nếu có phản ứng sau khi đăng | Accepted (theo lời owner, chưa kiểm độc lập) |

### Chi tiết kế hoạch hành động xử lý rủi ro (Action plans):
> Các kế hoạch R-1 đến R-10 dưới đây viết cho AMN-1 (đã bỏ) và chỉ còn là lịch sử. Cách xử lý hiện hành nằm ở cột Response của bảng; kế hoạch theo ngách nằm trong Discover của từng ngách.
- **R-1:** Discover (`EPIC-001B4`) thiết lập quy chuẩn biên tập AMN-1 (tổng hợp 2–3 nguồn, kết hợp bản đồ địa hình 3D + sơ đồ mặt cắt + nhịp dựng kịch tính để tạo giá trị gia tăng rõ rệt theo SRC-5); De-risk kiểm tra pilot video đối chiếu C5 b và c (A1).
- **R-2:** Áp dụng quy tắc bắt buộc cho AMN-1 (`EPIC-001B4`): (1) Tổng hợp dữ kiện lịch sử từ tối thiểu 2 nguồn (`8264.com` + `Zhihu`) và viết lại 100% bằng tiếng Anh; (2) Tuyệt đối không dùng ảnh chụp báo chí/hiện trường có bản quyền — 100% visual phải là ảnh AI minh họa bầu không khí (atmospheric reconstruction) + bản đồ 3D Google Earth Studio + sơ đồ kỹ thuật tự vẽ (A2, C1).
- **R-3:** De-risk đo đạc số giờ sản xuất thực tế cho từng khâu (trích xuất dữ kiện, viết script, tạo bản đồ 3D, tạo ảnh AI, dựng phim) trên pilot video AMN-1 (A3).
- **R-4:** Discover (`EPIC-001B3`) lập bảng benchmark giá và chất lượng công cụ AI chuyên biệt cho AMN-1; De-risk tính toán chi phí thực tế của pilot video.
- **R-5:** Mới giảm ở cấp độ chiến lược thông qua [D-002](../../Decisions/D-002_select-amn1-extreme-survival-niche.md): Chọn tiếng Anh hướng tới khán giả Global Tier 1 (US/UK/CA/AU) với chủ đề sinh tồn thám hiểm. RPM \$5.00–\$9.50 và việc chủ đề "sạch quảng cáo" là Assumption (SRC-24 ⚠️ chưa kiểm chứng; chủ đề tai nạn có thể bị xếp "Sensitive events"). `TODO → De-risk phase`: tìm nguồn có link hoặc đo bằng analytics thật khi kênh có doanh thu.
- **R-6:** Discover (`EPIC-001B4`) xác định rõ quy tắc gắn nhãn *Altered or Synthetic Content* (Clarify C5 d, SRC-6) đối với video AMN-1 kể về sự kiện/địa danh có thật dùng hình ảnh AI minh họa; kiểm tra lại quy định C5 tại mỗi gate.
- **R-7:** Tận dụng lợi thế thời lượng 15–20 phút của AMN-1 (chỉ cần ~48.000–60.000 lượt xem chất lượng ở mức trung bình 8–10 phút/view để đạt 8.000 giờ xem); De-risk đối chiếu số liệu pilot video (A5).
- **R-8:** Discover (`EPIC-001B3`) thiết kế quy trình dịch và trích xuất dữ kiện 2 bước (Fact-Extraction Table đối chiếu chéo số liệu độ cao, nhiệt độ, mốc thời gian trước khi viết script tiếng Anh) để chống LLM hallucination (A4); De-risk kiểm duyệt độ chính xác của pilot video.
- **R-9:** giữ danh sách L-1 đến L-5 và quy tắc không đổ lỗi cá nhân ([System Thinking §3.4](Discover/Frameworks/System-Thinking.md)); chỉ nêu tên người mà nguồn chính thức đã nêu; không mô tả bạo lực chi tiết.
- **R-10:** đếm kho nguồn và độ phủ tiếng Anh trước khi cam kết ngách (CR-23, CR-24 trong [Niche-Red-Team §4](Discover/Research/Niche-Red-Team.md)); đo chi phí hình mỗi vụ (CR-22).

**Next:** De-risk của AMN-8 (D-017), rồi Discover mỏng của AMN-9; owner duyệt từng gate của từng ngách.
