# Discover — EPIC-004 Câu chuyện một hiện vật bảo tàng (AMN-8)

| Field | Value |
| :--- | :--- |
| Version | 1.6 (2026-11-07): thêm AX-12 định hướng trong hiện vật (SRC-242, SRC-243) · 1.5 (2026-11-07): thêm §4.7a trải nghiệm người xem AX-1 đến AX-11 (D-035) · 1.4 (2026-11-04): A11 Holds theo S-1, thêm DS-10 · 1.3 (2026-11-04): chuyển từ thư mục epic sang thư mục ngách; thêm đối chiếu Clarify (§8) và rủi ro R-14 đến R-16 (§8a) · 1.2 (2026-11-04): thêm DA-2 đến DA-5 và DA-10 (§4.7 đến §4.11), chấm lại, đề xuất Gate 2 · 1.1 (2026-11-04): đối chiếu với mười mảng bằng chứng DA-1 đến DA-10 (Niche-Criteria §4); thiếu DA-2 đến DA-5, chấm lại các ô chúng nuôi; Gate 2 treo · 1.0: A đến F |
| Status | **Gate 2 đã duyệt** (owner, 2026-11-04): vào De-risk với góc SL-02; vào De-risk trước AMN-9 ([D-017](../../../Decisions/D-017_amn8-derisk-first-amn9-later.md)); ảnh CC0 cho phép (D-014) |
| Inputs | [Sàng lọc §2.7](../../../Project-Management/Initiation-phase/Discover/Research/Niche-Screening-2026-11.md) (N2); [Niche.md](../Niche.md); [Niche-Criteria](../../../Project-Management/Initiation-phase/Discover/Frameworks/Niche-Criteria.md); số đo 2026-11-04 |
| Next step | De-risk ([EPIC-006](../../../../Tasks/epics/EPIC-006_derisk-museum-object-stories/README.md)) |

**Câu hỏi nghiên cứu:** *Kể câu chuyện của một hiện vật bảo tàng trong video dọc 1 đến 3 phút, có chỗ đứng không, khi biết nguồn ảnh và giấy phép, đối thủ, chính sách và chi phí?*

---

## At a glance
| | |
| :--- | :--- |
| Độ phủ | Đủ mười mảng (§4.12); phần chỉ đo được trên video chuyển De-risk |
| Tâm lý, xã hội | Có cơ chế có nguồn: tò mò, kinh ngạc, động cơ khám phá; nhóm gốc Việt ở Mỹ khoảng 2,15 triệu; nguồn gốc hiện vật (trả tượng Khmer) vừa là rủi ro vừa là góc kể |
| Thị trường | Từ 2027-02-01, Shorts chỉ được chia tiền ở tháng có 10 triệu lượt xem trong 90 ngày (SRC-139): ảnh hưởng mọi ngách, không riêng AMN-8 |
| Kết quả | Ngách **làm được và an toàn về nguồn**, nhưng **chỗ trống và nhu cầu ngược chiều nhau**: góc hiện vật Việt Nam và Đông Nam Á gần như chưa ai làm video ngắn, nhưng các video ngắn hiện có của góc này có lượt xem thấp; góc hiện vật nói chung có video hàng triệu lượt nhưng đông |
| Nguồn ảnh | The Met (dữ liệu CC0), Cleveland (ảnh và dữ liệu CC0, khoảng 30.000 ảnh), Rijksmuseum (miền công cộng hoặc CC0, dùng thương mại được), Art Institute of Chicago (dữ liệu CC0, mô tả CC BY). Hiện vật châu Á có ảnh: hàng chục nghìn; Việt Nam: khoảng 200 |
| Rủi ro lớn nhất | Chính sách YouTube không cho kiếm tiền với nội dung "chỉ đọc lại tài liệu không do mình tạo" và "trình chiếu ảnh ít lời kể" (SRC-5). Kể lại thẻ mô tả của bảo tàng trên ảnh tĩnh rơi đúng vào hai điều này |
| Chi phí giọng | Ước tính: 13 video 2 phút mỗi tháng khoảng 23.000 ký tự, vừa gói Starter (30.000 credit). Chưa đo |
| Chuyển De-risk | Giờ làm mỗi video (KPI-7, CR-22), tỷ lệ ở lại và follow thật (KPI-1, KPI-3), đăng chéo (A8) |
| Giới hạn | Tìm kiếm YouTube chỉ trang đầu, vùng Mỹ, chỉ thấy video thắng; trang chính sách ảnh của Met, Smithsonian, British Museum và AIC chặn truy cập tự động nên chưa đọc |

## 1. Context
- Owner chọn N2 làm ứng viên đầu cho video thử, chưa chốt ngách ([D-013](../../../Decisions/D-013_pilot-candidates-n2-and-tp7.md)).
- Định dạng đánh giá: video dọc 1 đến 3 phút ([D-012](../../../Decisions/D-012_validate-niche-with-short-video-first.md)).
- Sàng lọc 2026-11-03: chủ đề hiện vật có nhu cầu ở video dài (57 trên 80 video dài trên 100.000 lượt, SRC-84), kênh lớn đã có.

## 2. Problem decomposition and evaluation criteria
### 2.1 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Góc nào còn chỗ | Hiện vật nói chung đã có kênh lớn | CR-31, CR-33 |
| PRB-2 | Video số 50 lấy hình ở đâu, có được dùng không | Ảnh bảo tàng là tư liệu bên thứ ba | CR-23, CR-34, CR-44 |
| PRB-3 | Có ai làm video ngắn cùng góc không | Chưa đo video ngắn | CR-31, CR-32 |
| PRB-4 | Có kiếm tiền được không | Kể lại mô tả bảo tàng trên ảnh tĩnh dễ thành nội dung tái sử dụng | CR-36, CR-40, C5 b, c |
| PRB-5 | Làm đều được không | Nhịp 3 video mỗi tuần trong 14 giờ | CR-37, CR-44 |

### 2.2 Evaluation criteria
Chỉ dùng mã của [Niche-Criteria](../../../Project-Management/Initiation-phase/Discover/Frameworks/Niche-Criteria.md); không định nghĩa tiêu chí riêng.

## 3. Solution landscape (góc của ngách)
| ID | Góc | Ghi chú |
| :--- | :--- | :--- |
| SL-01 | Hiện vật nói chung, mọi nền văn hóa | Nhu cầu đã thấy; đông nhất |
| SL-02 | Hiện vật châu Á (Trung Hoa, Nhật, Hàn, Đông Nam Á, Việt Nam) | Kho lớn; cung video ngắn vừa phải |
| SL-03 | Chỉ Việt Nam, Champa và Đông Nam Á | Owner có lợi thế đọc nguồn tiếng Việt; kho nhỏ |
| SL-04 | "Đồ vật đời thường kỳ lạ" xuyên văn hóa (đồ dùng, không phải tượng thờ) | Câu mở mạnh; trùng với SL-01 |

## 4. Empirical evaluation

### 4.1 Góc và nhu cầu (EPIC-004A; SRC-131)
12 truy vấn, trang kết quả đầu, mỗi truy vấn 25 video ngắn.

| Nhóm truy vấn | Trung vị lượt xem video ngắn | Cao nhất | Số video ngắn từ 100.000 |
| :--- | :-: | :-: | :-: |
| Hiện vật nói chung (4 truy vấn) | 207 đến 33.000 | 17.000.000 | 1 đến 10 mỗi truy vấn |
| Trung Hoa, Nhật, Hàn (3 truy vấn) | 265 đến 2.900 | 14.000.000 | 2 mỗi truy vấn |
| Việt Nam, Champa, trống Đông Sơn, Đông Nam Á (4 truy vấn) | 159 đến 617 | 160.000 | 0 đến 1 |

- Ở nhóm Việt Nam, video ngắn nhiều lượt xem nhất là về địa đạo Củ Chi, lạc đề; video đúng đề (trống Đông Sơn, tượng Champa) có 400 đến 13.000 lượt. Cung đúng đề có nhưng mỏng và ít người xem.
- Không phân biệt được "chưa ai làm nên chưa có người xem" với "ít người quan tâm": số đo chỉ thấy video đã có (kẻ sống sót) và kết quả bị cá nhân hóa theo vùng Mỹ.
- Nhu cầu nền: người xem dùng video để biết thông tin và giải trí (ND-1); câu mở dạng "vật này dùng để làm gì" có ở các video thắng của nhóm chung.

### 4.2 Nguồn ảnh và giấy phép (EPIC-004B)
| Bảo tàng | Giấy phép (trang chính thức) | Nguồn |
| :--- | :--- | :--- |
| The Met | Dữ liệu của hơn 470.000 hiện vật CC0, dùng thương mại không cần xin phép. Trang chính sách ảnh trả mã 429 (chặn truy cập tự động), nên giấy phép ảnh là Assumption: mỗi hiện vật có cờ "miền công cộng" trong API | SRC-126, SRC-130 |
| Cleveland Museum of Art | Ảnh độ phân giải cao và dữ liệu CC0; ảnh cho khoảng 30.000 hiện vật; không được dùng nhãn hiệu của bảo tàng | SRC-127 |
| Rijksmuseum | Phần lớn thông tin và dữ liệu dùng tự do kể cả thương mại; miền công cộng hoặc CC0, một số CC BY 4.0, ngoại lệ ghi trên trang hiện vật | SRC-128 |
| Art Institute of Chicago | Dữ liệu API CC0; trường mô tả CC BY 4.0. Giấy phép ảnh chưa đọc | SRC-129 |
| Smithsonian, British Museum | Trang bị chặn, chưa đọc: không dùng | — |

**Đếm hiện vật có ảnh (SRC-130):**

| Từ khóa | The Met (có ảnh) | Cleveland (CC0, có ảnh) |
| :--- | :-: | :-: |
| China | 18.908 | 3.115 |
| Japan | 22.122 | 3.540 |
| Korea | 793 | 504 |
| India | 4.697 | 3.509 |
| Indonesia | 2.660 | 73 |
| Thailand | 580 | 31 |
| Cambodia | 150 | 76 |
| Vietnam | 197 | 15 |

- Mẫu 29 hiện vật Met khớp "Vietnam": 22 là miền công cộng có ảnh (khoảng 76%); 11 là đồ kim loại, phần lớn rìu và chuông đồng Đông Sơn. Kho Việt Nam đủ số cho vài loạt thử (e.g. khoảng 150 ở Met), nhưng nhiều hiện vật cùng loại: rủi ro nhờn.
- Từ khóa khớp mọi trường nên có kết quả lạc đề; số Met là "có ảnh", tham số lọc miền công cộng bị API bỏ qua.
- Thông tin để kể: Cleveland có mô tả cho 97 đến 100% mẫu hiện vật Trung Hoa, Nhật, Hàn và 9 trên 15 hiện vật Việt Nam; Met API chỉ có thông tin cơ bản (tên, niên đại, chất liệu), nên câu chuyện phải lấy thêm từ nguồn khác.

### 4.3 Đối thủ (EPIC-004C)
- Video ngắn: xem §4.1. Kênh của video ngắn không đọc được từ trang kết quả, nên chưa đếm được tài khoản đối thủ.
- TikTok và Reels: chưa đo; hai nền tảng này không có trang tìm kiếm công khai đọc được bằng công cụ của dự án. Đếm tay khi có tài khoản, `TODO → De-risk phase`.
- Video dài: kênh lớn đã có (Great Museums, Behind the Masterpiece, BBC; SRC-84).

### 4.4 Chính sách (EPIC-004D; SRC-5, SRC-6, SRC-120 đến SRC-123, SRC-127)
| Điều | Áp vào ngách | Cách tránh |
| :--- | :--- | :--- |
| Không kiếm tiền: "nội dung chỉ đọc lại tài liệu không do bạn tạo, như văn bản từ website" (SRC-5) | Kể lại thẻ mô tả của bảo tàng | Kịch bản tổng hợp từ ít nhất hai nguồn, có góc riêng (so sánh, cách dùng thật, vì sao còn lại); không diễn giải lại một thẻ |
| Không kiếm tiền: "trình chiếu ảnh ... ít hoặc không có lời kể, bình luận hay giá trị giáo dục" (SRC-5) | Video là ảnh hiện vật | Lời kể là phần chính; hình có chuyển động, nhiều góc chụp, bản đồ, so sánh kích thước |
| Không kiếm tiền: nội dung rập khuôn, cảm giác sản xuất hàng loạt (SRC-5) | Cùng một khuôn cho mọi hiện vật | Đổi dạng câu chuyện giữa các video (bí ẩn, cách dùng, hành trình của vật) |
| Khai báo AI (SRC-6, SRC-120, SRC-123) | Hình tái hiện bằng AI trông như thật | Khai báo; ưu tiên ảnh thật CC0 |
| Nhãn hiệu bảo tàng (SRC-127) | Dùng tên hay logo bảo tàng | Không dùng logo, không ngụ ý bảo tàng bảo trợ; ghi nguồn bằng chữ |
| Mô tả CC BY của AIC (SRC-129) | Trích nguyên văn mô tả | Không trích nguyên văn; nếu trích thì ghi nguồn |

Hiện vật là hài cốt người hoặc vật thờ còn đang thờ có thể nhạy cảm (CR-36): loại khỏi danh sách chủ đề.

### 4.5 Sản xuất ước tính (EPIC-004E)
- **Giả định:** đọc khoảng 150 từ mỗi phút; 5,86 ký tự mỗi từ (đếm trên kịch bản S-2, EPIC-003). Video 2 phút: khoảng 300 từ, khoảng 1.760 ký tự.
- **Ước tính:** 3 video mỗi tuần, khoảng 13 video mỗi tháng: khoảng 23.000 ký tự, dưới 30.000 credit của gói Starter (SRC-94), chưa tính đọc lại. Chưa đo với giọng Adam.
- **Hình:** ảnh CC0 độ phân giải cao (zoom, lia), bản đồ nơi tìm thấy, chữ; không cần toạ độ chính xác (CR-35). Giờ làm mỗi video: chưa biết, `TODO → De-risk phase` (KPI-7, CR-22).

### 4.7 DA-2 Tâm lý khán giả (EPIC-004G)
| Cơ chế | Bằng chứng | Áp vào ngách |
| :--- | :--- | :--- |
| Tò mò, khoảng trống thông tin (PSY-4) | Có cơ sở lý thuyết (Loewenstein); chưa thấy nghiên cứu tái lập ([System-Thinking §3.4](../../../Project-Management/Initiation-phase/Discover/Frameworks/System-Thinking.md)) | Câu mở là một câu hỏi về vật ("dùng để làm gì?", "vì sao còn nguyên?"); phải trả lời đúng điều đã hứa |
| Kinh ngạc (awe): cảm nhận điều lớn lao và nhu cầu điều chỉnh hiểu biết; năm sắc thái gồm vẻ đẹp và tài năng phi thường | Fact, SRC-136 (Keltner và Haidt 2003, tóm tắt) | Tuổi, kích thước, tay nghề của vật là nguồn kinh ngạc tự nhiên; ứng dụng vào video là Assumption |
| Động cơ "người khám phá" (explorer): đến bảo tàng vì tò mò, muốn biết điều mới; là một trong năm động cơ của Falk | Fact, SRC-137 (tóm tắt bài áp khung Falk cho website bảo tàng) | Khán giả mục tiêu là người khám phá; người xem video có cùng động cơ là Assumption |
| Nhờn khi lặp lại (PSY-2) | Chưa có nghiên cứu về chán thể loại khi lặp lại; khoảng trống bằng chứng (System-Thinking §3.4) | Không dùng một khuôn cho mọi video; đo bằng KPI-1, KPI-2 theo thứ tự video |

**Kết luận:** nhu cầu có cơ chế tâm lý có nguồn (tò mò, kinh ngạc, động cơ khám phá); cơ chế nào thật sự giữ người xem video ngắn thì chỉ đo được ở De-risk.

### 4.7a Trải nghiệm người xem (AX), thêm 2026-11-07
Các cơ chế ở §4.7 chỉ trả lời "ngách có người xem không". Bảng này biến chúng thành điều **mỗi video** phải cho người xem, giây theo giây; mọi brief video của ngách kế thừa (document rules 7b). Thêm sau khi owner chỉ ra rằng kịch bản video 02 chỉ được kiểm theo góc người làm phim, chưa theo góc người xem ([D-035](../../../Decisions/D-035_audience-lens-and-review-process.md), CS-008).

| ID | Người xem cần | Bằng chứng | Đo bằng |
| :--- | :--- | :--- | :--- |
| AX-1 | Một lý do dừng lại trong 2 giây đầu: một câu hỏi hay một điều lạ về chính vật đang thấy trên màn hình | PSY-4 (tò mò, lý thuyết); CR-43 | KPI-1 (viewed vs swiped away) |
| AX-2 | Một câu hỏi để ngỏ được giữ tới phần trả lời; không có đoạn nghe như kết thúc trước khoảng 80% thời lượng | PSY-4; nhận xét biên tập video 02 (SRC-234) | Biểu đồ giữ người xem quanh từng cảnh (Results §3a) |
| AX-3 | Cứ khoảng 15 đến 20 giây có một điều mới: một phát hiện, một góc nhìn khác, một không gian hình khác | Assumption: chưa có nghiên cứu cho video bảo tàng ngắn; PSY-2 (nhờn khi lặp) | Biểu đồ giữ người xem theo cảnh |
| AX-4 | Một khoảnh khắc kinh ngạc: tuổi, kích thước, tay nghề của vật | SRC-136 (awe); SRC-229 (cảm xúc mạnh tích cực được chia sẻ nhiều hơn) | KPI-4 (chia sẻ, lưu) |
| AX-5 | Được nói chuyện cùng, không bị giảng: "you", nhịp câu đa dạng, nghe hiểu ngay lần đầu, mỗi cảnh một ý (thay "câu ngắn" từ 2026-11-11) | SRC-230 (văn phong trò chuyện tăng ghi nhớ, áp dụng); D-034, D-055 | KPI-2; kiểm đọc |
| AX-6 | Điều lời kể hứa thì hình cho thấy; người xem không phải tưởng tượng thay cho hình | Assumption; trường hợp SC-8 video 02 (SRC-234) | Kiểm biên tập trên bản dựng |
| AX-7 | Thấy được điều mình chưa để ý, và mang về một cách nhìn áp dụng được; cách nhìn đó ghi rõ là cách đọc của kênh | SRC-137 (động cơ khám phá); O4, PSY-6 | KPI-3; bình luận |
| AX-8 | Tin điều mình thấy: ảnh thật, có nguồn, giọng AI được nói rõ | D-033; SRC-224, SRC-225 | Bình luận; tỷ lệ bình luận nghi ngờ |
| AX-9 | Một lý do để bình luận hay gửi cho người khác: một câu hỏi mời người xem tự nhìn | Assumption | KPI-4; số bình luận trên 1.000 lượt xem |
| AX-10 | Hiểu từng câu dù không biết gì trước: không thuật ngữ chưa giải thích, tiếng Anh tự nhiên | Assumption; nhận xét biên tập video 02 (SRC-234) | Kiểm của người xem, giọng đọc |
| AX-11 | Tiêu chuẩn và lưỡi dao biên tập ([D-035](../../../Decisions/D-035_audience-lens-and-review-process.md), [D-036](../../../Decisions/D-036_editorial-razor-and-positioning-c.md)): *"Don't just show people what an object is. Show them something they didn't notice before."* (SRC-235). Mỗi video có **một Insight**: một cách nhìn mới về hiện vật hay con người, nói được trong một câu. Ba tầng: Surface (vật là gì, khi nào), Context (bối cảnh lịch sử, văn hóa), Insight. **Lưỡi dao biên tập (*Insight before information volume*):** một phát hiện sâu sắc hơn mười dữ kiện rời rạc; chi tiết Surface hay Context nào làm cảnh vượt quá 1 ý chính / khoảng 40 từ hoặc cạnh tranh với Insight trung tâm thì **cắt bỏ**, không giữ lại rồi viết câu nối gượng ép; đoạn kết quay về Insight | Nhận xét biên tập video 02 và triết lý kênh do owner gửi và quyết (SRC-234, SRC-235, SRC-236); AX-7 | Kiểm người xem: mỗi cảnh ghi tầng S, C hay I; kiểm cắt bỏ chi tiết thừa; biểu đồ giữ người xem ở các cảnh C |
| AX-12 | Định hướng không gian & chuyển động máy quay êm (tách rõ phần chung của kênh và phần theo loại hiện vật): **(a) Chung mọi video của kênh:** người xem luôn biết mình đang nhìn phần nào của hiện vật; mọi cú zoom/pan đi theo đường thẳng (`move()`), không trôi cong và không zoom vào rồi lại zoom lùi ra liên tục gây chóng mặt. **(b) Theo loại hiện vật:** với *tranh đại cảnh hoặc hiện vật có nhiều chi tiết nhỏ* (như bình phong Namban), cận cảnh phải đến bằng một lần zoom thẳng từ toàn cảnh và khi sang chi tiết xa thì cắt về toàn cảnh rồi zoom vào lại (`img.orient_from_wide = True`), không cắt thẳng giữa hai cận cảnh; với *hiện vật đơn thể 3D hoặc ít bộ phận rõ ràng* (như tượng, bình gốm), chỉ cần mở đầu bằng toàn cảnh để định vị rồi có thể chuyển giữa các bộ phận rõ ràng hoặc các góc chụp khác nhau | Owner xem video 02 trên điện thoại: bản v1 nhảy ảnh trên tranh 300 nhân vật làm người xem không biết đang ở đâu (SRC-242); bản v2 zoom ra vào nhiều gây chóng mặt, quỹ đạo zoom lệch (SRC-243) | Bộ kiểm khung hình (`check` của bản dựng, bật `orient_from_wide` cho tranh nhiều chi tiết); biểu đồ giữ người xem quanh các chỗ chuyển khung |

### 4.8 DA-3 Xã hội và văn hóa (EPIC-004G)
- **Nhóm khán giả thấy mình trong nội dung:** người Việt ở Mỹ khoảng 2,15 triệu (2023), nhóm gốc Á lớn thứ tư (Fact, SRC-134). Người gốc Á ở Mỹ dùng Instagram, TikTok nhiều hơn người da trắng (Fact, SRC-133). Việc họ muốn xem hiện vật của cội nguồn bằng tiếng Anh là Assumption.
- **Vấn đề xã hội gắn với ngách — nguồn gốc hiện vật:** tháng 12/2023, The Met trả 16 tượng Khmer cho Campuchia và Thái Lan, liên quan người buôn cổ vật Douglas Latchford; từ 2017 công tố viên đã thực hiện hơn chục lệnh thu giữ hiện vật ở bảo tàng này (Fact, SRC-135, ICIJ). Hiện vật Khmer, Champa, Đông Nam Á có thể có nguồn gốc tranh chấp.
- **Hệ quả:** (a) rủi ro: kể một hiện vật bị lấy cắp như chuyện bình thường làm mất uy tín và có thể gây phản ứng của cộng đồng gốc; (b) cơ hội: "hành trình của hiện vật" (ai làm, ai lấy, nay ở đâu, đã trả chưa) là một góc kể có nguồn và ít người làm (Assumption). Mỗi hiện vật cần kiểm nguồn gốc (provenance) trên trang bảo tàng trước khi chọn.

### 4.9 DA-4 Hành vi trên nền tảng (EPIC-004G)
- 84% người lớn ở Mỹ dùng YouTube, 37% dùng TikTok (tăng từ 21% năm 2021); YouTube là nền tảng duy nhất cùng Facebook được đa số mọi nhóm tuổi dùng (Fact, SRC-133, khảo sát 5.022 người, 2025).
- Một bài tổng quan về TikTok trong khảo cổ học: nền tảng hợp để giới thiệu "lát cắt đời sống quá khứ", và phần bình luận, video đáp lại tạo chỗ học tiếp; dẫn một nghiên cứu cho thấy video giáo dục dưới 6 phút giữ chú ý gần trọn vẹn (Fact, SRC-138; nghiên cứu dẫn lại là nguồn thứ cấp).
- Lướt, xem hết, theo dõi cụ thể của ngách: chưa có số đo; đo bằng KPI-1 đến KPI-3 ở De-risk.

### 4.10 DA-5 Thị trường (EPIC-004G)
- **Quy mô:** khán giả tiềm năng ở Mỹ là người dùng YouTube và TikTok nói chung (SRC-133); số người quan tâm riêng đến hiện vật châu Á chưa có nguồn đo.
- **Kiếm tiền từ Shorts (Fact, SRC-139, trang chính thức):** doanh thu quảng cáo giữa các video trong Shorts Feed gộp vào một quỹ, chia theo lượt xem; người làm giữ 45% phần được chia. **Từ 2027-02-01, muốn được chia ở mỗi tháng phải có ít nhất 10 triệu lượt xem Shorts hợp lệ trong 90 ngày trước đó**; Shorts trên 1 phút có nội dung bị khiếu nại bản quyền bị chặn.
- **Độ trễ dòng tiền (Fact, SRC-140):** thu nhập YouTube của một tháng được chốt vào đầu tháng sau và trả từ ngày 21 đến 26 nếu vượt ngưỡng thanh toán.
- **Giá trị với nhà quảng cáo:** chưa có RPM có nguồn cho nội dung giáo dục, lịch sử (CR-38 ❔).
- **Hệ quả cho cả dự án (không riêng ngách):** thu nhập chỉ từ Shorts đòi giữ khoảng 10 triệu lượt xem mỗi 90 ngày (khoảng 111.000 mỗi ngày) liên tục; dưới mức đó thì Shorts không ra tiền dù kênh đã vào Partner Program. Đây là điều kiện mới so với lúc viết D-012.

### 4.11 DA-10 Vòng phản hồi và độ trễ (EPIC-004G)
| Vòng hoặc độ trễ | Cơ chế | Nguồn hoặc nhãn |
| :--- | :--- | :--- |
| R: uy tín tích lũy | Dữ kiện có nguồn → bình luận tin tưởng, chia sẻ → theo dõi → video sau được phân phối | Assumption; đo KPI-3, KPI-4 |
| B: nhờn khuôn | Cùng khuôn "vật này là gì" → tỷ lệ ở lại giảm dần → phân phối giảm | Assumption (PSY-2); đo KPI-1 theo thứ tự |
| B: sức một người | Video cần nhiều nguồn và kiểm nguồn gốc → giờ làm tăng → nhịp đăng giảm | Assumption; đo KPI-7 |
| Độ trễ: ngưỡng tiền | 1.000 sub và 10 triệu lượt xem Shorts trong 90 ngày để vào chương trình; sau đó vẫn phải giữ 10 triệu mỗi 90 ngày để được chia (từ 2027-02-01) | Fact, SRC-3, SRC-139 |
| Độ trễ: thanh toán | Chốt đầu tháng sau, trả ngày 21 đến 26 | Fact, SRC-140 |
| Phụ thuộc bên ngoài | API bảo tàng đổi (The Met bỏ API tìm kiếm cũ ngày 2026-10-01, SRC-130); tin trả hiện vật làm đổi dư luận | Fact (API); Assumption (dư luận) |

### 4.12 Độ phủ mười mảng bằng chứng
| Mảng | Ở đâu | Trạng thái |
| :--- | :--- | :--- |
| DA-1 Định vị và góc | §3, §4.1 | Có bằng chứng |
| DA-2 Tâm lý khán giả | §4.7, §4.7a (AX-1 đến AX-12) | Có bằng chứng; hiệu quả thật chuyển De-risk |
| DA-3 Xã hội và văn hóa | §4.8 | Có bằng chứng |
| DA-4 Hành vi trên nền tảng | §4.9 | Có bằng chứng chung; số đo của ngách chuyển De-risk |
| DA-5 Thị trường | §4.10 | Có bằng chứng; RPM chưa có nguồn |
| DA-6 Nguồn và quyền | §4.2 | Có bằng chứng |
| DA-7 Đối thủ | §4.1, §4.3 | Có bằng chứng; TikTok, Reels chuyển De-risk |
| DA-8 Chính sách và rủi ro | §4.4 | Có bằng chứng |
| DA-9 Sản xuất và chi phí | §4.5 | Ước tính; giờ làm chuyển De-risk |
| DA-10 Hệ thống và phản chứng | §4.11, §5 lớp 3 | Có bằng chứng |

## 5. Chấm theo Niche-Criteria (góc làm việc SL-02, có mạch Việt Nam và Đông Nam Á)
| Lớp | Tiêu chí | Mức | Bằng chứng |
| :--- | :--- | :-: | :--- |
| 0 | CR-36 Chính sách, người thật | ✅ | Không bạo lực, không người còn sống; loại hài cốt và vật thờ (§4.4); kiểm nguồn gốc từng hiện vật trước khi chọn (§4.8) |
| 0 | CR-35 Hình không cần dữ liệu khó | ✅ | Ảnh CC0 có sẵn (§4.2) |
| 0 | CR-40 Remake, không copy | 🟡 | Ảnh là của bảo tàng (CC0); kịch bản phải tổng hợp, không đọc lại thẻ (§4.4) |
| 0 | CR-41 Owner kiểm chứng được nguồn | ✅ | Hồ sơ bảo tàng bằng tiếng Anh; nguồn Việt Nam bằng tiếng Việt |
| 0 | CR-42 Trọn chuyện 1–3 phút | ✅ | Một hiện vật là một đơn vị |
| 1 | CR-31 Cung còn trống | 🟡 | Việt Nam, Đông Nam Á: mỏng; Trung Hoa, Nhật, Hàn: vừa; chung: đông (§4.1) |
| 1 | CR-33 Lợi thế của owner | 🟡 | Chỉ có ở mạch Việt Nam (đọc nguồn tiếng Việt) |
| 1 | CR-30 Nhu cầu có nguồn | ✅ | Tò mò, kinh ngạc, động cơ khám phá (§4.7, SRC-136, SRC-137); nhóm gốc Việt, gốc Á (§4.8) |
| 1 | CR-32 Nhu cầu kế bên | ✅ | Video ngắn hiện vật chung đến 17 triệu lượt (§4.1) |
| 1 | CR-43 Câu mở | 🟡 | Có cơ chế (§4.7); video ngắn góc châu Á hiện có ít lượt xem (§4.1); đo KPI-1 ở De-risk |
| 2 | CR-23 Kho nguồn | ✅ | Hàng chục nghìn hiện vật châu Á có ảnh (§4.2) |
| 2 | CR-34 Quyền | ✅ | CC0 ở Cleveland, Rijksmuseum, dữ liệu Met; ảnh Met là Assumption |
| 2 | CR-38 Doanh thu | ❔ | Không có RPM có nguồn; Shorts chỉ ra tiền khi giữ 10 triệu lượt xem mỗi 90 ngày (§4.10) |
| 2 | CR-39 Lâu bền | 🟡 | Hiện vật không cũ đi; thời gian một video ngắn còn được phân phối chưa có nguồn (§4.9) |
| 2 | CR-37 Một người, giọng AI | 🟡 | Giọng vừa Starter (ước tính); giờ làm chưa biết |
| 2 | CR-44 Nhịp đăng | 🟡 | Kho đủ; giờ làm chưa đo |
| 2 | CR-22, CR-24 | ❔ | CR-22 đo ở De-risk; CR-24 (khoảng trống theo mẫu từng chủ đề) không đo theo từng hiện vật vì hầu như hiện vật nào cũng chưa có video riêng; đo theo nhóm ở §4.1 |

**Lớp 3, phản chứng:**
- *Video số 50 lấy ở đâu:* góc SL-02 có hàng chục nghìn hiện vật; góc SL-03 khoảng 150 đến 200, nhiều hiện vật cùng loại.
- *Khán giả có nhờn sau 3 video không:* có nguy cơ nếu mọi video cùng khuôn "đây là vật gì"; cần đổi dạng câu chuyện (§4.4).
- *Biến số bị bỏ sót:* nhu cầu tiếng Anh cho hiện vật châu Á có thể thấp (§4.1); các bảo tàng tự làm video ngắn có uy tín hơn.
- *Ba bẫy hệ thống:* đứt nguồn — không; nhờn cảm xúc — có nguy cơ; mất lợi thế bất đối xứng — lợi thế chỉ có ở mạch Việt Nam.

**TR-1 đến TR-5** ([Failure-Traps](../../../Project-Management/Initiation-phase/Discover/Frameworks/Failure-Traps.md)): TR-1 (tái sử dụng) là rủi ro chính, phòng bằng §4.4; TR-2 (khuôn trùng lặp) phòng bằng đổi dạng câu chuyện; TR-3 (quá sức) thấp vì video 1–3 phút; TR-4 (lấy bản dịch có sẵn) không áp dụng; TR-5 (hoảng loạn đổi chủ đề) phòng bằng quy tắc một loạt thử trọn vẹn ([Chiến lược kiểm chứng §5](../../../Project-Management/Initiation-phase/Discover/Frameworks/Validation-Strategy.md)).

## 6. Discover findings (AMN-8 DS)
| ID | Phát hiện | Tác động | Chứng minh bằng |
| :--- | :--- | :--- | :--- |
| DS-1 | Ảnh và dữ liệu hiện vật dùng thương mại được ở ít nhất ba bảo tàng (CC0) | Nguồn hình không cần mua hay xin phép; owner vẫn duyệt việc dùng tư liệu bên thứ ba | SRC-126, SRC-127, SRC-128 |
| DS-2 | Video ngắn về hiện vật Việt Nam, Đông Nam Á còn mỏng và ít lượt xem; hiện vật chung đông và có video triệu lượt | Chỗ trống và nhu cầu ngược chiều; chỉ video thử mới phân biệt được | SRC-131 |
| DS-3 | Kể lại mô tả bảo tàng trên ảnh tĩnh trùng hai ví dụ "không kiếm tiền" của YouTube | Kịch bản phải tổng hợp nhiều nguồn và có góc riêng; hình phải có chuyển động | SRC-5 |
| DS-4 | Kho Việt Nam khoảng 150 đến 200 hiện vật, nhiều cùng loại | Góc chỉ Việt Nam có nguy cơ nhờn; nên làm mạch Việt Nam trong góc châu Á | SRC-130 |
| DS-5 | Giọng cho 13 video 2 phút mỗi tháng vừa gói Starter (ước tính) | Không cần nâng gói cho loạt thử | SRC-94 (Assumption về tốc độ đọc) |
| DS-6 | Nhu cầu của ngách có cơ chế tâm lý có nguồn: tò mò, kinh ngạc, động cơ khám phá | CR-30 đạt; hiệu quả thật đo KPI-1 đến KPI-3 | SRC-136, SRC-137 |
| DS-7 | Hiện vật Khmer, Champa có thể có nguồn gốc tranh chấp (The Met trả 16 tượng năm 2023) | Kiểm nguồn gốc từng hiện vật; "hành trình của hiện vật" là góc kể có thể dùng | SRC-135 |
| DS-8 | Điều kiện chia tiền Shorts từ 2027-02-01: phát hiện cấp dự án, ghi một chỗ ở [Discover DS-22](../../../Project-Management/Initiation-phase/Discover/Discover.md) | R-13 | SRC-139 |
| DS-9 | Nhóm gốc Việt ở Mỹ khoảng 2,15 triệu; người gốc Á dùng TikTok, Instagram nhiều hơn | Có nhóm khán giả bản sắc cho mạch Việt Nam; mức quan tâm thật chưa đo | SRC-133, SRC-134 |
| DS-10 | (De-risk, S-1) Ở Cleveland chỉ 2 hiện vật Việt Nam không phải tượng Phật có nguồn gốc ghi chép trước 1970; tượng Champa và gốm thời Lê vào sau 1970 không ghi chủ cũ | A11 Holds cho loạt châu Á, nhưng mạch Việt Nam (CR-31, CR-33) cần bảo tàng khác; R-15 | SRC-149 |

## 8. Đối chiếu Clarify
Theo [Niche-Criteria §5](../../../Project-Management/Initiation-phase/Discover/Frameworks/Niche-Criteria.md); mã ở [Clarify](../../../Project-Management/Initiation-phase/Clarify/Clarify.md).

| Mã Clarify | Với ngách AMN-8 | Trạng thái |
| :--- | :--- | :--- |
| P2 | Cho một ngách cụ thể có nguồn, kho và định dạng rõ | Đã trả lời (một phần: chưa chọn) |
| P4 | Giữ người xem bằng tò mò và kinh ngạc (§4.7); chưa biết có đủ để xem hết không | TODO → De-risk phase (KPI-2) |
| P5 | Kiểm chứng được bằng video ngắn trong vài tuần (CR-42 ✅) | Đã trả lời |
| O4, AC5 (bài học) | Chưa nghiên cứu phần "bài học" cho hiện vật; ví dụ có thể: vật kể gì về cách người xưa giải quyết một vấn đề (Assumption) | TODO → De-risk phase (kịch bản video thử) |
| O5, AC6 | Đo được bằng KPI-1 đến KPI-7 như mọi ngách | TODO → De-risk phase |
| G1 | AMN-8 là ứng viên; chọn hay không là của owner | Owner quyết (Gate 2, rồi sau De-risk) |
| G2 | Tiếng Anh; khán giả có động cơ khám phá, nhóm gốc Á và gốc Việt ở Mỹ (§4.7, §4.8) | Đã trả lời cho ngách |
| G3 | Video dọc 1–3 phút hợp (CR-42) | Đã trả lời |
| G4 | Ảnh CC0, giọng ElevenLabs (D-006); dựng bằng Adobe Premiere Pro (D-019) | Đã trả lời cho video thử |
| G5 | Nguồn: The Met, Cleveland, Rijksmuseum, AIC (§4.2) | Đã trả lời cho ngách |
| G6 | Shorts chỉ chia tiền khi giữ 10 triệu lượt xem mỗi 90 ngày (§4.10); RPM chưa có | Owner quyết đường kiếm tiền (R-13) |
| G7 | Cơ chế có nguồn (§4.7); tín hiệu thật chưa đo | TODO → De-risk phase |
| G8 | YouTube có số đo; TikTok, Reels chưa đo (§4.3) | TODO → De-risk phase |
| G9 | Ngưỡng KPI | TODO → Plan phase |
| C1 | Ảnh bảo tàng của chính hiện vật là hình chính của video (CC0, §4.2) | Owner cho phép: ngoại lệ C1 ([D-014](../../../Decisions/D-014_allow-cc0-museum-images.md)) |
| C2 | Giọng vừa gói Starter (ước tính, §4.5); ảnh CC0 không tốn tiền | Đã trả lời (ước tính) |
| C3 | Giờ làm chưa biết | TODO → De-risk phase (KPI-7) |
| C5 | Rủi ro đọc lại tài liệu và trình chiếu ảnh (§4.4) | R-14 |
| C7 | Dùng ảnh bảo tàng là tư liệu bên thứ ba | Owner đã duyệt (D-014) |
| C8 | Tiền chỉ từ YouTube (Platforms-and-Monetization) | Đã trả lời |
| A6 | Khán giả muốn bài học: chưa có bằng chứng riêng cho ngách | Giữ Open |
| A8, A9 | Không có thông tin riêng của ngách | Giữ Open, đo ở De-risk |
| A10 đến A12 (mới) | Giả định rủi ro nhất của ngách, ở §8b | A11 Holds (S-1); A10, A12 Open |

## 8b. Giả định rủi ro nhất (bổ sung 2026-11-04 theo điều kiện Gate 2 mới, D-015)
Xếp theo Impact × Uncertainty ([Approach §5](../../../Project-Management/Initiation-phase/Approach.md#5-gates-and-exit-criteria)); mỗi mảng có thể giết ngách có ít nhất một giả định.

| A | Giả định | Kiểm bằng | Trạng thái |
| :--- | :--- | :--- | :--- |
| A10 | (Chính sách, DA-8) Video dùng ảnh CC0 của bảo tàng với lời kể tổng hợp từ nhiều nguồn không bị YouTube coi là nội dung tái sử dụng (C5 b) | Video thử: kiểm theo C5 b trước khi đăng; kết quả xét duyệt Partner Program | Open |
| A11 | (Nguồn và quyền, DA-6) Đủ hiện vật châu Á có ảnh CC0 hoặc miền công cộng đã đọc giấy phép từng ảnh, nguồn gốc không tranh chấp, đa dạng loại vật, cho e.g. 20 video của một loạt thử | Danh sách 20 hiện vật kèm giấy phép và nguồn gốc, lập trước video thử | **Holds** 2026-11-04: [S-1](S1_object-shortlist.md), SRC-149 |
| A12 | (Mối nối với tiền, A9) Người xem video ngắn về hiện vật châu Á theo dõi kênh đủ để kênh tiến tới ngưỡng YouTube | KPI-3 và KPI-8 của video thử và loạt thử | Open |
| A20 | "Thời lượng xem trung bình" của YouTube Studio chỉ tính lượt xem ở lại, không tính lượt lướt qua (giờ xem chia lượt xem ra khoảng 37 giây, trong khi Studio ghi 1:00; chia cho số lượt ở lại ra khớp; cột Engaged views 255 trên 412 cũng khớp) | Số liệu 7 ngày của hai video thử và trang trợ giúp của YouTube về chỉ số này | Open |
| A21 | Một dòng mời trong cảnh cuối (câu hỏi mời bình luận và lời hứa video sau) làm tăng sub và bình luận trên 1.000 lượt xem so với video không có | D-049: thử xen kẽ có và không có; KPI-3, bình luận và KPI-4 trên 1.000 lượt xem; mỗi nhóm ít nhất 4 video | Open |

## 8a. Rủi ro (ghi ở [Approach §7](../../../Project-Management/Initiation-phase/Approach.md#7-risk-register))
| R | Rủi ro của ngách | Cách xử lý |
| :--- | :--- | :--- |
| R-14 | Kể lại thẻ mô tả của bảo tàng trên ảnh tĩnh bị coi là nội dung tái sử dụng, không kiếm tiền được | Tổng hợp ít nhất hai nguồn, có góc riêng; hình có chuyển động (§4.4); A10 |
| R-15 | Kể một hiện vật có nguồn gốc tranh chấp như chuyện bình thường làm mất uy tín | Kiểm nguồn gốc từng hiện vật trước khi chọn (§4.8); quy tắc đã áp ở [S-1](S1_object-shortlist.md) |
| R-16 | Cùng một khuôn cho mọi video làm người xem nhờn, phân phối giảm | Đổi dạng câu chuyện; đo KPI-1, KPI-2 theo thứ tự video (§4.11) |
| R-13 | (cả dự án) Shorts chỉ chia tiền khi giữ 10 triệu lượt xem mỗi 90 ngày | Owner quyết đường kiếm tiền |

## 7. Conclusion and Gate 2
- **Kết luận:** AMN-8 qua mọi cổng (lớp 0). Nhu cầu có cơ chế tâm lý có nguồn (CR-30 ✅). Điểm yếu: chỗ trống và lợi thế của owner chỉ mạnh ở mạch Việt Nam (CR-31, CR-33 🟡), câu mở và độ bền của video ngắn chưa đo (CR-43, CR-39 🟡), doanh thu chưa có nguồn (CR-38 ❔). Rủi ro xã hội mới: nguồn gốc hiện vật; rủi ro chính sách: kể lại thẻ mô tả (§4.4).
- **Đề xuất cho owner (Gate 2):** đưa AMN-8 vào De-risk với góc SL-02 (hiện vật châu Á, có mạch Việt Nam và Đông Nam Á), quy tắc kiểm nguồn gốc từng hiện vật, (bản đề xuất ban đầu: vào De-risk cùng lúc với AMN-9 sau khi Discover của AMN-9 xong. Owner sau đó đổi thứ tự: AMN-8 trước, D-017).
- **Cần owner xem riêng (cả dự án):** điều kiện Shorts 10 triệu lượt xem mỗi 90 ngày (DS-8) làm phần "tiền từ YouTube Shorts" của D-012 khó hơn lúc quyết định. Chiến lược kiểm chứng bằng video ngắn không đổi; đường kiếm tiền (Shorts hay video dài) là quyết định của owner.
- **Mâu thuẫn với Clarify cần owner quyết (§8):** C1 cấm dùng lại hình ảnh của nguồn, trong khi ảnh CC0 của hiện vật là hình chính của ngách này.
- **Owner đã duyệt (2026-11-04):** Gate 2 của AMN-8 với góc SL-02; ảnh CC0 cho phép (D-014).

## Sources
- **SRC-5, SRC-6:** YouTube Help, chính sách kiếm tiền và khai báo AI.
- **SRC-84:** tìm kiếm YouTube, sàng lọc 2026-11-03.
- **SRC-94:** ElevenLabs, trang giá.
- **SRC-120 đến SRC-123:** chính sách AI và nguyên bản của TikTok, Meta.
- **SRC-126 đến SRC-129:** giấy phép của The Met, Cleveland, Rijksmuseum, Art Institute of Chicago (kiểm tra 2026-11-04).
- **SRC-130:** số đo qua API của The Met và Cleveland (2026-11-04).
- **SRC-131:** tìm kiếm YouTube 12 truy vấn về hiện vật (2026-11-04).
- **SRC-133, SRC-134:** Pew Research Center, dùng mạng xã hội 2025; người Việt ở Mỹ.
- **SRC-135:** ICIJ, The Met trả 16 tượng Khmer (2023).
- **SRC-136, SRC-137:** Keltner và Haidt (2003) về kinh ngạc; khung động cơ của Falk.
- **SRC-138:** Advances in Archaeological Practice (2022), TikTok trong khảo cổ học.
- **SRC-139, SRC-140:** YouTube Help, kiếm tiền từ Shorts; AdSense, lịch thanh toán (kiểm tra 2026-11-04).
- **SRC-3:** YouTube Help, ngưỡng YPP.
