# Approach — Phương thức vận hành dự án

## At a glance
| Mục | Nội dung |
| :--- | :--- |
| Method | Quy trình 6 gates: Clarify, Discover, De-risk, Plan, Implement, Validate. Dữ liệu thực tế đi trước cam kết; thực hiện 1 pilot video trước khi sản xuất hàng loạt. |
| Where we are | Gate 1 đã pass; Gate 2 (Discover) đang được thực hiện. |
| Biggest risk | R-1: Channel bị từ chối bật kiếm tiền do video bị đánh giá là Reused Content hoặc Inauthentic Content. |
| Next | Nghiên cứu thị trường và đối thủ trong Discover (Gate 2, EPIC-001B). |

| Trường | Giá trị |
| :--- | :--- |
| Version | 0.5 (Tiếng Việt & thuật ngữ chuẩn hóa) |
| Date | 2026-11-02 |
| Lịch sử thay đổi | v0.1: Bản thảo ban đầu; v0.2: Cập nhật chính sách YouTube C5; v0.3: Chuyển sang solo owner project (quyền phê duyệt thuộc về owner SH-1); v0.4: Baseline được duyệt; v0.5: Bản ngữ hóa tiếng Việt kết hợp English terminology. |

---

## 1. Principles
1. **Không cam kết khi chưa có dữ liệu (No commitment before evidence):** Không cố định công cụ, ngân sách hay timeline trước khi các ẩn số được giải quyết. Trước Gate 3, chỉ lập kế hoạch chi tiết cho gate kế tiếp.
2. **Ưu tiên giả định rủi ro nhất (Riskiest assumption first):** Thứ tự công việc được sắp xếp theo công thức `Impact × Uncertainty` (§7), không làm việc dễ trước.
3. **Thực hiện vòng lặp nhỏ nhất trước (Smallest end-to-end first):** Sản xuất 1 pilot video hoàn chỉnh (từ khâu chọn story đến khi upload thành công) trước khi làm hàng loạt, làm series hay mở rộng ngôn ngữ/kênh thứ hai.
4. **Minh bạch nhãn dữ liệu (Facts are labelled):** Mọi phát biểu đều phải phân định rõ là Fact (kèm nguồn và ngày kiểm chứng), Assumption (kèm phương pháp verify) hoặc Open question (kèm người chịu trách nhiệm trả lời).
5. **Remake, không bao giờ copy (Remake, never copy):** Tuân thủ tuyệt đối [Clarify C1](Clarify/Clarify.md#51-constraints).

Quy trình chi tiết của các gate được mô tả trong [Project-Process](../../Project-Process/Thinking%20New%20project.md).

## 2. How the work is organised
Cấu trúc repository, quy tắc định danh ID, quy trình ra quyết định và luồng chuyển đổi từ ý tưởng sang Epic và Task được quy định tại [PRO-001](../../../Tasks/proposal/PRO-001.md). Tài liệu dự án được lưu trữ tại thư mục `Docs/`; tiến độ công việc được theo dõi tại `Tasks/` trên [Board](../../../Tasks/README.md).

## 3. Who decides
**The owner** (`anhembedded`) là người duy nhất có quyền quyết định mọi vấn đề liên quan đến: chi tiêu ngân sách, lựa chọn công cụ/dịch vụ, khởi tạo tài khoản, xuất bản nội dung, sử dụng tư liệu của bên thứ ba, hoặc thay đổi scope, Acceptance Criteria, ngân sách hay deadline ([Clarify C7](Clarify/Clarify.md#51-constraints)). Mọi lựa chọn kỹ thuật khác được ghi lại trong Decision Record và báo cáo cho owner. Danh sách phê duyệt được lưu tại [Docs/README.md#3-approvals](../../README.md#3-approvals). Danh sách các bên liên quan xem tại [Stakeholders](../Stakeholders.md).

## 4. Life cycle
Vòng đời phát triển theo mô hình tiệm tiến (Incremental). Gates 1–4 được quản lý và theo dõi trong [EPIC-001](../../../Tasks/epics/EPIC-001_project-start/README.md). Gate 4 (Plan) sẽ xây dựng roadmap các Epic cho Gates 5 và 6 (`TODO → Plan phase`).

## 5. Gates and exit criteria
Một gate chỉ được coi là hoàn thành (passed) khi thỏa mãn Exit Criterion và có bằng chứng (evidence) được liên kết tại [Docs/README.md](../../README.md). Việc merge code/task đơn thuần không đồng nghĩa với việc pass gate.

| Gate | Bước | Exit criterion | Evidence | Time-box hoặc Stop rule |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Clarify | Charter làm rõ why, what, scope, constraints và done; mọi câu hỏi của owner đã được giải đáp hoặc chuyển thành Open question; owner phê duyệt Clarify §7. | Clarify §7 và bảng approvals | 2 vòng câu hỏi với owner (hoàn thành 2026-10-29); các mục chưa rõ chuyển tiếp |
| 2 | Discover | Mọi mục `TODO → Discover phase` đều có kết quả nghiên cứu kèm source và date, hoặc được chuyển giao sang De-risk. | Tài liệu Discover | `TODO → Plan phase` (xác định khi chia nhỏ EPIC-001B) |
| 3 | De-risk | Mọi rủi ro ưu tiên cao trong §7 đều có kết luận từ spike hoặc phương án xử lý được phê duyệt. | Tài liệu De-risk và các file spike | Mỗi spike có time-box riêng |
| 4 | Plan | Đã thiết lập các Milestones và roadmap chi tiết các Epic với scope, schedule, resources từ dữ liệu Gate 3. | Tài liệu Plan | `TODO → Plan phase` |
| 5 | Implement | Mỗi Epic trong roadmap đều đạt các exit criteria đề ra. | File README và tracking của từng Epic | Thiết lập riêng cho từng Epic |
| 6 | Validate | Đạt toàn bộ các Acceptance Criteria nêu tại [Clarify §6.1](Clarify/Clarify.md#61-acceptance-criteria). | Số liệu đo đạc thực tế đối chiếu từng tiêu chí | `TODO → Plan phase` |

## 6. Reporting
Mọi status report đều phải mở đầu bằng kết luận (Lead with the conclusion). Sau đó trình bày vị trí hiện tại (Gate và step), các yếu tố đang chặn gate tiếp theo (blockers) và ai có thẩm quyền xử lý, những việc đã hoàn thành, các rủi ro mới xuất hiện hoặc thay đổi, và bước hành động kế tiếp.

## 7. Risk register
Mức độ ưu tiên (Priority) = Impact × Uncertainty. Mọi rủi ro được coi là Assumption cho đến khi có kết quả từ spike hoặc số liệu đo đạc thực tế để đóng lại.

| ID | Phát biểu rủi ro (Risk statement) | Priority | Response | Status |
| :--- | :--- | :--- | :--- | :--- |
| R-1 | Nếu YouTube đánh giá video là đọc lại tài liệu có sẵn hoặc nội dung sản xuất hàng loạt theo mẫu (Clarify C5 b, c), channel bị từ chối bật kiếm tiền, dẫn đến O1 thất bại. | 🔥 Very high (Impact: High, Uncertainty: High) | Mitigate | Open |
| R-2 | Nếu các tác giả gốc hoặc nền tảng gửi khiếu nại bản quyền, video bị chặn hoặc channel bị dính Copyright Strike. | 🔥 Very high (Impact: High, Uncertainty: High) | Mitigate | Open |
| R-3 | Nếu thời gian làm một video vượt quá quỹ thời gian hàng tuần của owner (C3), channel không thể xuất bản đều đặn. | 🔥 Very high (Impact: High, Uncertainty: High) | Mitigate | Open |
| R-4 | Nếu chi phí công cụ vượt quá ngân sách của owner (C2), bắt buộc phải thay đổi quy trình sản xuất. | 🟠 High (Impact: Medium, Uncertainty: High) | Mitigate | Open |
| R-5 | Nếu ngôn ngữ và tệp khán giả mục tiêu có RPM quá thấp, channel bật kiếm tiền xong nhưng thu nhập không đáng kể (P1). | 🟠 High (Impact: High, Uncertainty: Medium) | Mitigate | Open |
| R-6 | Nếu chính sách của YouTube về nội dung AI thay đổi, channel đang hoạt động có thể bị tắt kiếm tiền đột ngột (từng đổi 2 lần trong 15 tháng: 2025-07-15 và 2027-02-01; Clarify C5). | 🔥 Very high (Impact: High, Uncertainty: High) | Accept, monitor | Open |
| R-7 | Nếu channel mới không đạt được ngưỡng điều kiện YPP mới từ 2027-02-01 (8.000 watch hours trong 365 ngày hoặc 20M Shorts views trong 90 ngày; Clarify C5 a), tiêu chí AC1 thất bại. | 🔥 Very high (Impact: High, Uncertainty: High) | Mitigate | Open |
| R-8 | Nếu công cụ dịch tự động làm sai lệch ý nghĩa của câu chuyện tiếng Trung, kịch bản remake sẽ bị yếu hoặc sai lệch logic. | 🟠 High (Impact: Medium, Uncertainty: High) | Mitigate | Open |

### Chi tiết kế hoạch hành động xử lý rủi ro (Action plans):
- **R-1:** Discover nghiên cứu ranh giới biên tập kịch bản so với bản gốc qua case studies; De-risk kiểm tra pilot video đối chiếu C5 b và c (A1).
- **R-2:** Discover nghiên cứu luật bản quyền và chính sách nền tảng (A2); áp dụng quy tắc C1 trên từng video.
- **R-3:** De-risk đo đạc số giờ sản xuất thực tế trên pilot video (A3).
- **R-4:** Discover lập bảng giá công cụ cập nhật theo ngày; De-risk tính toán chi phí thực tế của pilot video.
- **R-5:** Discover so sánh doanh thu trên 1.000 lượt xem (RPM) theo từng ngôn ngữ và quốc gia kèm nguồn dẫn (SRC-12, SRC-13).
- **R-6:** Kiểm tra lại quy định C5 tại mỗi gate và cập nhật ngày kiểm tra vào tài liệu.
- **R-7:** Discover nghiên cứu lộ trình tăng trưởng của các kênh tương tự; De-risk đối chiếu số liệu pilot video (A5).
- **R-8:** Discover so sánh chất lượng các công cụ dịch trên mẫu chuyện thực tế (A4); De-risk kiểm duyệt độ chính xác của câu chuyện trong pilot video.

**Next:** Sau khi owner phê duyệt Clarify, giai đoạn Discover ưu tiên giải quyết các rủi ro R-1, R-2, R-7, R-4, R-5 và R-8.
