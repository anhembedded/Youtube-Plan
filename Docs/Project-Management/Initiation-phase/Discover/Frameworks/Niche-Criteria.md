# Bộ tiêu chí chọn ngách (nguồn duy nhất)

**Phiên bản:** 1.4 (2026-11-04: §4 mặc định Discover mỏng, D-015) · 1.3 (2026-11-04: thêm §5, các mã Clarify mà Discover của một ngách phải trả lời, và quy tắc rủi ro thành mã R) · 1.2 (2026-11-04: thêm §4, mười mảng bằng chứng DA-1 đến DA-10 mà Discover của mọi ngách phải phủ; một ô chỉ được ✅ khi mảng nuôi nó có bằng chứng) · 1.1 (2026-11-04: thêm CR-42 đến CR-44 cho video ngắn, theo [D-012](../../../../Decisions/D-012_validate-niche-with-short-video-first.md)); 1.0 (2026-11-03) · **Thay cho:** các tiêu chí rải rác ở [ma trận 5 trụ cột cũ](../Research/Market-and-Genres-2026-11-02.md), Discover §9.1 cũ (CR-22), [Niche-Red-Team §4](../Research/Niche-Red-Team.md) (CR-23, CR-24) và [Demand-Criteria](Demand-Criteria.md) (CR-30 đến CR-37)

## At a glance
| | |
| :--- | :--- |
| Mục đích | Một chỗ duy nhất định nghĩa cách chấm một ngách ứng viên. Tài liệu khác chỉ trích mã ở đây, không định nghĩa lại |
| Cách dùng | Trước khi chấm, Discover của ngách phủ đủ mười mảng bằng chứng (§4). Sau đó áp theo thứ tự 4 lớp (§1): lớp 0 loại ngay, lớp 1 phân biệt, lớp 2 bền vững, lớp 3 phản chứng. Không cộng điểm |
| Độ dày | Mặc định mỏng (§4, D-015) |
| Thêm tiêu chí | Chỉ thêm ở đây, lấy mã CR tiếp theo, ghi bài học nào sinh ra nó |
| Không thuộc đây | Tiêu chí chọn công cụ (CR-1 đến CR-5, [AI-Tools-Benchmark](../Research/AI-Tools-Benchmark.md)), tiêu chí tuân thủ của từng video (CR-6 đến CR-9, [chính sách](YouTube-Policies-Compliance.md)), chất lượng nội dung (PSY, L-1 đến L-5, [System Thinking](System-Thinking.md)), nghiệm thu dự án (AC1 đến AC6, [Clarify](../../Clarify/Clarify.md)); cách kiểm chứng ngách bằng số liệu thật ([Chiến lược kiểm chứng](Validation-Strategy.md)) |

## 1. Bốn lớp
### Lớp 0 — Cổng: không đạt một tiêu chí là loại
| ID | Tiêu chí | Đạt khi | Sinh ra từ |
| :--- | :--- | :--- | :--- |
| CR-36 | An toàn chính sách và người thật | Không phụ thuộc nội dung không có quảng cáo (bạo lực gây sốc, kể cả lời kể, SRC-73), không bị coi là made for kids (SRC-86, SRC-95), không rập khuôn (SRC-5); không gây hại người thật còn sống (R-9) | Chính sách YouTube; ngách án |
| CR-35 | Hình không cần dữ liệu khó | Không cần toạ độ chính xác hay tư liệu chưa có giấy phép; đo bằng CR-22 | AMN-1 bị bỏ (D-011) |
| CR-40 | Remake, không copy | Câu chuyện chỉ là ý; kịch bản và hình là của mình; không phải chiếu clip của người khác để kể được (Clarify C1; [Strategy 1](../Research/Strategy-Original-vs-Churn-and-Burn.md)) | Quy tắc gốc của dự án; hướng react, reup |
| CR-42 | Trọn chuyện trong một video ngắn | Một đơn vị nội dung (một chuyện, một vật, một nghề, một phép đo) kể trọn trong video dọc 1 đến 3 phút, người xem không cần xem video trước để hiểu | D-012: giai đoạn 1 kiểm chứng bằng video ngắn |
| CR-41 | Owner kiểm chứng được nguồn | Nguồn chính bằng ngôn ngữ owner đọc được (tiếng Việt, tiếng Anh), hoặc phần không đọc được nhỏ và có trợ lý đối chiếu (R-8, Q-006) | Ngách lịch sử Trung Quốc, mạng Trung Quốc |

### Lớp 1 — Phân biệt: chọn giữa các ứng viên qua cổng
| ID | Tiêu chí | Đạt khi | Đo bằng |
| :--- | :--- | :--- | :--- |
| CR-31 | Cung đúng chủ đề còn trống | Truy vấn đúng chủ đề cho kết quả lạc đề hoặc ít video dài liên quan | YouTube; dạng đo theo mẫu chủ đề là CR-24 |
| CR-33 | Lợi thế khó sao chép của owner | Owner đọc được nguồn mà đa số kênh tiếng Anh không đọc được, hoặc có góc người trong cuộc | Lập luận |
| CR-30 | Chạm một nhu cầu có nguồn | Phục vụ ít nhất một nhu cầu ND-1 đến ND-6 ([Demand-Criteria](Demand-Criteria.md)) | Đối chiếu |
| CR-43 | Câu mở trong giây đầu | Mỗi đơn vị có một câu tò mò hoặc bất ngờ nói được trong khoảng 3 giây, không cần giật gân hay sai sự thật (CR-36) | Nhận định trước; đo bằng KPI-1 sau khi đăng ([Chiến lược kiểm chứng §4](Validation-Strategy.md)) |
| CR-32 | Nhu cầu kế bên đã chứng minh | Chủ đề gần kề có video trên 100.000 lượt | YouTube |

### Lớp 2 — Bền vững và kinh tế
| ID | Tiêu chí | Đạt khi | Đo bằng |
| :--- | :--- | :--- | :--- |
| CR-23 | Kho nguồn đủ lớn | Đủ cho ít nhất vài chục video ("video số 50 lấy ở đâu") | Đếm có nguồn |
| CR-34 | Quyền của nguồn | Miền công cộng, giấy phép đã đọc, hoặc chỉ dùng dữ kiện | Đọc giấy phép |
| CR-38 | Doanh thu | RPM có nguồn đo thật; nếu không có thì Unknown (không dùng ước lượng của trang bán công cụ) | Analytics thật, nguồn có kiểm |
| CR-39 | Lâu bền và giữ chân | Video không cũ nhanh, tích lũy giờ xem; định dạng giữ người xem lâu | Lập luận; đo sau khi đăng |
| CR-37 | Hợp một người, giọng AI | Làm được trong C3 (14 giờ/tuần), chi phí trong C2; người xem không đòi mặt người hay chuyên gia có tên | Ước tính có ghi rõ; đo ở De-risk (CR-22, S-4) |
| CR-22 | Chi phí hình mỗi video | Giờ và USD cho 2 phút thử, quy đổi cả video | [Đề bài CR-22](CR-22_Visual-Cost-Test.md) |
| CR-44 | Nhịp đăng của loạt thử | Kho nguồn và giờ làm cho phép e.g. 3 video ngắn mỗi tuần trong 14 giờ (C3) suốt một loạt thử | Ước tính có ghi rõ; đo bằng KPI-7 ở video thử |
| CR-24 | Khoảng trống tiếng Anh theo mẫu | Tỷ lệ chủ đề mẫu chưa có video tiếng Anh dài | Mẫu 20 chủ đề |

### Lớp 3 — Phản chứng (bắt buộc trước khi đề xuất)
1. **Ba câu hỏi bác bỏ:** video số 50 lấy nguyên liệu ở đâu; khán giả có nhờn sau 3 video không; biến số nào bị bỏ sót có thể giết ngách.
2. **Ba bẫy hệ thống** ([Failure-Traps](Failure-Traps.md)): đứt nguồn, nhờn cảm xúc, mất lợi thế bất đối xứng.
3. **Năm bẫy chết người TR-1 đến TR-5** ([Failure-Traps](Failure-Traps.md)): kiểm cho định dạng của ngách, ghi cách phòng.

## 2. Cách chấm và ghi kết quả
- Một ô chỉ được ✅ khi mảng bằng chứng nuôi nó (§4) có kết luận có nguồn. Mảng chưa làm thì ô là ❔, dù nhận định có vẻ tốt.
- Mỗi ô một mức: ✅ đạt, 🟡 một phần hoặc có rủi ro, ❌ không đạt, ❔ chưa đo. Ô dựa trên số đo phải có nguồn; ô dựa trên nhận định ghi là nhận định.
- Một ❌ ở lớp 0 là loại. Giữa các ứng viên còn lại, ưu tiên ứng viên đạt cả CR-31 và CR-33.
- Bảng so sánh chia thành nhiều phần, mỗi phần tối đa 5 cột. Bảng hiện hành: [Candidate-Comparison](../Research/Candidate-Comparison-2026-11.md).

## 3. Tiêu chí cũ đi đâu
| Tiêu chí cũ | Ở đâu | Nay là |
| :--- | :--- | :--- |
| Trụ cột 1 "Nguồn và chênh lệch thông tin" (25%) | Discover §2.6 | CR-23, CR-31, CR-33 |
| Trụ cột 2 "Tâm lý và độ sâu thị trường" (25%) | Discover §2.6 | CR-30, CR-32 (khung "limbic" cũ đã bị đánh giá lại, System Thinking §3.4) |
| Trụ cột 3 "Khả thi solo" (20%) | Discover §2.6 | CR-35, CR-37, CR-22 |
| Trụ cột 4 "RPM và an toàn quảng cáo" (15%) | Discover §2.6 | CR-38, CR-36 |
| Trụ cột 5 "Giữ chân và tài sản dài hạn" (15%) | Discover §2.6 | CR-39 |
| Trọng số và điểm số 1 đến 10 | Discover §2.6 | Bỏ: điểm là chủ quan, không phương pháp ([Niche-Red-Team §3](../Research/Niche-Red-Team.md)) |
| CR-22 chi phí hình | Discover §9.1 | Giữ, ở lớp 2; là cách đo của CR-35 và CR-37 |
| CR-23 kho nguồn, CR-24 khoảng trống tiếng Anh | Niche-Red-Team §4 | Giữ, ở lớp 2; CR-24 là dạng đo của CR-31 |
| CR-30 đến CR-37 | Demand-Criteria §2 | Giữ, chia vào lớp 0, 1, 2 |
| Ba bẫy hệ thống, ba câu hỏi bác bỏ, TR-1 đến TR-5 | Discover §2.4, §4; quy trình chọn ngách | Lớp 3 |
| "Không dùng tư liệu bên thứ ba", Strategy 1 | Clarify C1, Discover §5 | CR-40 |
| "Owner không đọc tiếng Trung" | Q-006, R-8 | CR-41 |

## 4. Mười mảng bằng chứng của Discover một ngách
**Độ dày (D-015, 2026-11-04): mặc định là mỏng.** Mỗi mảng trả lời câu hỏi "có gì loại ngách này không?" với ít nhất một nguồn đã đọc, rồi liệt kê các giả định rủi ro nhất (mã A) để video thử kiểm. Lý do: cái giá của việc chọn sai một ngách video ngắn thấp, và chỉ thị trường cho số đo thật. Discover sâu (trả lời đủ mọi câu hỏi của mảng, như AMN-8) chỉ khi owner yêu cầu.

Discover của mọi ngách phủ đủ mười mảng: mỗi mảng có câu trả lời "có loại ngách không" kèm nguồn, hoặc ghi rõ phần chuyển sang De-risk và vì sao (chỉ số đo thật trên video). Sinh ra từ: Discover của AMN-8 bỏ sót tâm lý, xã hội, hành vi và thị trường (2026-11-04).

| ID | Mảng | Câu hỏi khi làm sâu (mức mỏng chỉ hỏi "có loại ngách không") | Dùng khung | Nuôi tiêu chí |
| :--- | :--- | :--- | :--- | :--- |
| DA-1 | Định vị và góc | Ngách hẹp đến đâu; các góc có thể (SL) và góc nào còn chỗ | Danh mục giải pháp (SL) | CR-31, CR-33, CR-42 |
| DA-2 | Tâm lý khán giả | Cơ chế nào giữ người xem (PSY), có nhờn sau vài video không, động cơ của người xem (MV). **Đầu ra:** các nguyên tắc trải nghiệm người xem AX-n (người xem phải dừng lại, ở lại, phát hiện, kinh ngạc, tin, áp dụng, chia sẻ vì điều gì), mỗi AX có bằng chứng và cách đo; mọi brief video của ngách kế thừa chúng | [System-Thinking §2.2, §3.4](System-Thinking.md); [Demand-Criteria](Demand-Criteria.md) | CR-30, CR-43, lớp 3 |
| DA-3 | Xã hội và văn hóa | Nhóm khán giả nào thấy mình trong nội dung (bản sắc, cộng đồng); tranh luận xã hội, chủ đề nhạy cảm gắn với ngách | [Demand-Criteria](Demand-Criteria.md) (ND) | CR-30, CR-36, CR-33 |
| DA-4 | Hành vi trên nền tảng | Người xem lướt, xem hết, theo dõi ra sao với loại nội dung này; tín hiệu đề xuất của từng nền tảng | [Growth-Signals](../Research/Growth-Signals.md); [Chiến lược kiểm chứng §4](Validation-Strategy.md) | CR-43, CR-39 |
| DA-5 | Thị trường | Quy mô và chân dung khán giả; xu hướng; giá trị với nhà quảng cáo; cách kiếm tiền và độ trễ dòng tiền | [Nền tảng và kiếm tiền](../Research/Platforms-and-Monetization-2026-11.md) | CR-32, CR-38 |
| DA-6 | Nguồn và quyền | Video số 50 lấy ở đâu; giấy phép đọc trên trang chính thức; owner kiểm chứng được không | — | CR-23, CR-34, CR-41, CR-44 |
| DA-7 | Đối thủ | Ai đang làm, trên từng nền tảng, góc nào đã có người | — | CR-31, CR-32 |
| DA-8 | Chính sách và rủi ro | Điều nào của các nền tảng áp vào ngách (C5); người thật; nhãn AI | [YouTube-Policies-Compliance](YouTube-Policies-Compliance.md); Clarify C5 | CR-36, CR-40 |
| DA-9 | Sản xuất và chi phí | Hình làm thế nào, giọng tốn bao nhiêu, giờ mỗi video (ước tính ghi rõ; đo ở De-risk) | [CR-22](CR-22_Visual-Cost-Test.md) | CR-35, CR-37, CR-22, CR-44 |
| DA-10 | Hệ thống và phản chứng | Vòng phản hồi, độ trễ, biến số bị bỏ sót; ba câu hỏi bác bỏ, ba bẫy, TR-1 đến TR-5 | [System-Thinking](System-Thinking.md); [Failure-Traps](Failure-Traps.md) | Lớp 3 |

## 5. Truy vết về Clarify
Discover của một ngách giải quyết các mã của [Clarify](../../Clarify/Clarify.md) cho ngách đó, không chỉ chấm tiêu chí. Mỗi mã dưới đây có một dòng trong bản Discover của ngách (mục "Đối chiếu Clarify"): đã trả lời cho ngách này, chuyển phase nào, hoặc mâu thuẫn cần owner. Sinh ra từ: Discover của AMN-8 chỉ chấm CR, không đối chiếu Clarify (2026-11-04).

Đọc Clarify hiện hành; không dựa vào danh sách mã nhớ sẵn. Mỗi nhóm mã dưới đây là **mọi mã còn hiệu lực** của nhóm đó.

| Nhóm mã Clarify | Discover của ngách phải trả lời | Mảng |
| :--- | :--- | :--- |
| P (mọi nỗi đau) | Ngách gỡ được nỗi đau nào, phần nào chưa; phát hiện nào đụng nỗi đau (e.g. dòng tiền, P1) | DA-1, DA-2, DA-5 |
| O, DL | Ngách góp gì cho từng mục tiêu; phần "bài học" (O4) làm thế nào | DA-2, DA-4 |
| G (mọi vùng chưa rõ) | Câu trả lời cho ngách này; G1 là quyết định của owner | DA-1 đến DA-9 |
| C (mọi ràng buộc) | Ngách có vướng, có làm căng ràng buộc nào | DA-5, DA-6, DA-8, DA-9 |
| A (mọi giả định còn Open) | Ngách làm mạnh hay yếu giả định nào; giả định mới của ngách có mã A, vào sổ giả định | DA-2, DA-4, DA-9 |
| AC (mọi tiêu chí) | Ngách đo được tiêu chí thế nào | DA-4 |
| R | Mỗi rủi ro thành một dòng R ở [Approach §7](../../Approach.md#7-risk-register), ghi tên ngách | DA-8, DA-10 |

