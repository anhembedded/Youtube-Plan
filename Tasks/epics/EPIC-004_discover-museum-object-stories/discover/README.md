# Discover — EPIC-004 Câu chuyện một hiện vật bảo tàng (AMN-8)

| Field | Value |
| :--- | :--- |
| Version | 1.1 (2026-11-04): đối chiếu với mười mảng bằng chứng DA-1 đến DA-10 (Niche-Criteria §4); thiếu DA-2 đến DA-5, chấm lại các ô chúng nuôi; Gate 2 treo · 1.0: A đến F |
| Status | **Chưa xong**: thiếu tâm lý, xã hội, hành vi, thị trường (DA-2 đến DA-5, EPIC-004G); Gate 2 treo |
| Inputs | [Sàng lọc §2.7](../../../../Docs/Project-Management/Initiation-phase/Discover/Research/Niche-Screening-2026-11.md) (N2); [Niche.md](../../../../Docs/Niches/AMN-8_Museum-Object-Stories/Niche.md); [Niche-Criteria](../../../../Docs/Project-Management/Initiation-phase/Discover/Frameworks/Niche-Criteria.md); số đo 2026-11-04 |
| Next step | EPIC-004G, rồi chấm lại và đề xuất Gate 2 |

**Câu hỏi nghiên cứu:** *Kể câu chuyện của một hiện vật bảo tàng trong video dọc 1 đến 3 phút, có chỗ đứng không, khi biết nguồn ảnh và giấy phép, đối thủ, chính sách và chi phí?*

---

## At a glance
| | |
| :--- | :--- |
| Độ phủ | DA-1, DA-6, DA-7, DA-8, DA-9, DA-10 có bằng chứng; **DA-2 đến DA-5 chưa làm** |
| Kết quả | Ngách **làm được và an toàn về nguồn**, nhưng **chỗ trống và nhu cầu ngược chiều nhau**: góc hiện vật Việt Nam và Đông Nam Á gần như chưa ai làm video ngắn, nhưng các video ngắn hiện có của góc này có lượt xem thấp; góc hiện vật nói chung có video hàng triệu lượt nhưng đông |
| Nguồn ảnh | The Met (dữ liệu CC0), Cleveland (ảnh và dữ liệu CC0, khoảng 30.000 ảnh), Rijksmuseum (miền công cộng hoặc CC0, dùng thương mại được), Art Institute of Chicago (dữ liệu CC0, mô tả CC BY). Hiện vật châu Á có ảnh: hàng chục nghìn; Việt Nam: khoảng 200 |
| Rủi ro lớn nhất | Chính sách YouTube không cho kiếm tiền với nội dung "chỉ đọc lại tài liệu không do mình tạo" và "trình chiếu ảnh ít lời kể" (SRC-5). Kể lại thẻ mô tả của bảo tàng trên ảnh tĩnh rơi đúng vào hai điều này |
| Chi phí giọng | Ước tính: 13 video 2 phút mỗi tháng khoảng 23.000 ký tự, vừa gói Starter (30.000 credit). Chưa đo |
| Chuyển De-risk | Giờ làm mỗi video (KPI-7, CR-22), tỷ lệ ở lại và follow thật (KPI-1, KPI-3), đăng chéo (A8) |
| Giới hạn | Tìm kiếm YouTube chỉ trang đầu, vùng Mỹ, chỉ thấy video thắng; trang chính sách ảnh của Met, Smithsonian, British Museum và AIC chặn truy cập tự động nên chưa đọc |

## 1. Context
- Owner chọn N2 làm ứng viên đầu cho video thử, chưa chốt ngách ([D-013](../../../../Docs/Decisions/D-013_pilot-candidates-n2-and-tp7.md)).
- Định dạng đánh giá: video dọc 1 đến 3 phút ([D-012](../../../../Docs/Decisions/D-012_validate-niche-with-short-video-first.md)).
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
Chỉ dùng mã của [Niche-Criteria](../../../../Docs/Project-Management/Initiation-phase/Discover/Frameworks/Niche-Criteria.md); không định nghĩa tiêu chí riêng.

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

### 4.6 Độ phủ mười mảng bằng chứng
| Mảng | Ở đâu | Trạng thái |
| :--- | :--- | :--- |
| DA-1 Định vị và góc | §3, §4.1 | Có bằng chứng |
| DA-2 Tâm lý khán giả | — | Chưa làm (EPIC-004G) |
| DA-3 Xã hội và văn hóa | — | Chưa làm (EPIC-004G) |
| DA-4 Hành vi trên nền tảng | — | Chưa làm (EPIC-004G) |
| DA-5 Thị trường | — | Chưa làm (EPIC-004G) |
| DA-6 Nguồn và quyền | §4.2 | Có bằng chứng |
| DA-7 Đối thủ | §4.1, §4.3 | Có bằng chứng; TikTok, Reels chuyển De-risk |
| DA-8 Chính sách và rủi ro | §4.4 | Có bằng chứng |
| DA-9 Sản xuất và chi phí | §4.5 | Ước tính; giờ làm chuyển De-risk |
| DA-10 Hệ thống và phản chứng | §5 lớp 3 | Một phần; vòng phản hồi và độ trễ chưa làm (EPIC-004G) |

## 5. Chấm theo Niche-Criteria (góc làm việc SL-02, có mạch Việt Nam và Đông Nam Á)
| Lớp | Tiêu chí | Mức | Bằng chứng |
| :--- | :--- | :-: | :--- |
| 0 | CR-36 Chính sách, người thật | 🟡 | Không bạo lực, không người còn sống; loại hài cốt và vật thờ (§4.4); chủ đề nhạy cảm xã hội chưa xét (DA-3) |
| 0 | CR-35 Hình không cần dữ liệu khó | ✅ | Ảnh CC0 có sẵn (§4.2) |
| 0 | CR-40 Remake, không copy | 🟡 | Ảnh là của bảo tàng (CC0); kịch bản phải tổng hợp, không đọc lại thẻ (§4.4) |
| 0 | CR-41 Owner kiểm chứng được nguồn | ✅ | Hồ sơ bảo tàng bằng tiếng Anh; nguồn Việt Nam bằng tiếng Việt |
| 0 | CR-42 Trọn chuyện 1–3 phút | ✅ | Một hiện vật là một đơn vị |
| 1 | CR-31 Cung còn trống | 🟡 | Việt Nam, Đông Nam Á: mỏng; Trung Hoa, Nhật, Hàn: vừa; chung: đông (§4.1) |
| 1 | CR-33 Lợi thế của owner | 🟡 | Chỉ có ở mạch Việt Nam (đọc nguồn tiếng Việt) |
| 1 | CR-30 Nhu cầu có nguồn | ❔ | Chỉ có nhãn chung ND-1; cơ chế tâm lý và nhóm khán giả chưa làm (DA-2, DA-3) |
| 1 | CR-32 Nhu cầu kế bên | ✅ | Video ngắn hiện vật chung đến 17 triệu lượt (§4.1) |
| 1 | CR-43 Câu mở | ❔ | Nhận định chưa có cơ chế có nguồn (DA-2, DA-4); đo bằng KPI-1 ở De-risk |
| 2 | CR-23 Kho nguồn | ✅ | Hàng chục nghìn hiện vật châu Á có ảnh (§4.2) |
| 2 | CR-34 Quyền | ✅ | CC0 ở Cleveland, Rijksmuseum, dữ liệu Met; ảnh Met là Assumption |
| 2 | CR-38 Doanh thu | ❔ | Không có RPM có nguồn |
| 2 | CR-39 Lâu bền | ❔ | Hiện vật không cũ đi, nhưng hành vi xem lại và tích lũy chưa làm (DA-4) |
| 2 | CR-37 Một người, giọng AI | 🟡 | Giọng vừa Starter (ước tính); giờ làm chưa biết |
| 2 | CR-44 Nhịp đăng | 🟡 | Kho đủ; giờ làm chưa đo |
| 2 | CR-22, CR-24 | ❔ | CR-22 đo ở De-risk; CR-24 (khoảng trống theo mẫu từng chủ đề) không đo theo từng hiện vật vì hầu như hiện vật nào cũng chưa có video riêng; đo theo nhóm ở §4.1 |

**Lớp 3, phản chứng:**
- *Video số 50 lấy ở đâu:* góc SL-02 có hàng chục nghìn hiện vật; góc SL-03 khoảng 150 đến 200, nhiều hiện vật cùng loại.
- *Khán giả có nhờn sau 3 video không:* có nguy cơ nếu mọi video cùng khuôn "đây là vật gì"; cần đổi dạng câu chuyện (§4.4).
- *Biến số bị bỏ sót:* nhu cầu tiếng Anh cho hiện vật châu Á có thể thấp (§4.1); các bảo tàng tự làm video ngắn có uy tín hơn.
- *Ba bẫy hệ thống:* đứt nguồn — không; nhờn cảm xúc — có nguy cơ; mất lợi thế bất đối xứng — lợi thế chỉ có ở mạch Việt Nam.

**TR-1 đến TR-5** ([Failure-Traps](../../../../Docs/Project-Management/Initiation-phase/Discover/Frameworks/Failure-Traps.md)): TR-1 (tái sử dụng) là rủi ro chính, phòng bằng §4.4; TR-2 (khuôn trùng lặp) phòng bằng đổi dạng câu chuyện; TR-3 (quá sức) thấp vì video 1–3 phút; TR-4 (lấy bản dịch có sẵn) không áp dụng; TR-5 (hoảng loạn đổi chủ đề) phòng bằng quy tắc một loạt thử trọn vẹn ([Chiến lược kiểm chứng §5](../../../../Docs/Project-Management/Initiation-phase/Discover/Frameworks/Validation-Strategy.md)).

## 6. Discover findings (EPIC-004 DS)
| ID | Phát hiện | Tác động | Chứng minh bằng |
| :--- | :--- | :--- | :--- |
| DS-1 | Ảnh và dữ liệu hiện vật dùng thương mại được ở ít nhất ba bảo tàng (CC0) | Nguồn hình không cần mua hay xin phép; owner vẫn duyệt việc dùng tư liệu bên thứ ba | SRC-126, SRC-127, SRC-128 |
| DS-2 | Video ngắn về hiện vật Việt Nam, Đông Nam Á còn mỏng và ít lượt xem; hiện vật chung đông và có video triệu lượt | Chỗ trống và nhu cầu ngược chiều; chỉ video thử mới phân biệt được | SRC-131 |
| DS-3 | Kể lại mô tả bảo tàng trên ảnh tĩnh trùng hai ví dụ "không kiếm tiền" của YouTube | Kịch bản phải tổng hợp nhiều nguồn và có góc riêng; hình phải có chuyển động | SRC-5 |
| DS-4 | Kho Việt Nam khoảng 150 đến 200 hiện vật, nhiều cùng loại | Góc chỉ Việt Nam có nguy cơ nhờn; nên làm mạch Việt Nam trong góc châu Á | SRC-130 |
| DS-5 | Giọng cho 13 video 2 phút mỗi tháng vừa gói Starter (ước tính) | Không cần nâng gói cho loạt thử | SRC-94 (Assumption về tốc độ đọc) |

## 7. Conclusion and Gate 2
- **Tạm thời (bản 1.0):** AMN-8 qua cổng về nguồn và chính sách; chỗ trống và nhu cầu ngược chiều nhau.
- **Gate 2 treo:** Discover chưa phủ tâm lý, xã hội, hành vi và thị trường (DA-2 đến DA-5), nên CR-30, CR-43, CR-39 là ❔ và CR-36 là 🟡. Đề xuất Gate 2 viết lại sau EPIC-004G.

## Sources
- **SRC-5, SRC-6:** YouTube Help, chính sách kiếm tiền và khai báo AI.
- **SRC-84:** tìm kiếm YouTube, sàng lọc 2026-11-03.
- **SRC-94:** ElevenLabs, trang giá.
- **SRC-120 đến SRC-123:** chính sách AI và nguyên bản của TikTok, Meta.
- **SRC-126 đến SRC-129:** giấy phép của The Met, Cleveland, Rijksmuseum, Art Institute of Chicago (kiểm tra 2026-11-04).
- **SRC-130:** số đo qua API của The Met và Cleveland (2026-11-04).
- **SRC-131:** tìm kiếm YouTube 12 truy vấn về hiện vật (2026-11-04).
