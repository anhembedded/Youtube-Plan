# Discover — AMN-11 Tư duy kỹ sư phần mềm thời AI (epic theo dõi: EPIC-007)

| Field | Value |
| :--- | :--- |
| Version | 0.1 (2026-11-10) |
| Độ dày | Mỏng (mặc định, D-015): mỗi mảng trả lời "có gì loại ngách này không?" với ít nhất một nguồn đã đọc |
| Time-box | Một buổi làm việc của trợ lý (đặt trước khi bắt đầu, 2026-11-10) |
| Status | Xong bản mỏng; chờ kiểm độc lập và owner duyệt Gate 2 |
| Inputs | Yêu cầu và ý tưởng của owner (SRC-256); [Niche-Criteria](../../../Project-Management/Initiation-phase/Discover/Frameworks/Niche-Criteria.md); [Clarify](../../../Project-Management/Initiation-phase/Clarify/Clarify.md) 2.2; số đo YouTube Việt Nam ngày 2026-11-10 (SRC-250) |
| Next step | Kiểm độc lập (Framework §8 quy tắc 1); owner quyết Gate 2, ngôn ngữ (G2) và chỗ của AMN-9 (§6, [Sổ chờ owner](../../../README.md#1a-waiting-for-the-owner)) |

**Câu hỏi nghiên cứu:** *Ngách "giải thích cách kỹ sư phần mềm suy nghĩ và ra quyết định, nhất là những hiểu lầm khi dùng AI để làm phần mềm", ở định dạng video dọc 1–3 phút cho người xem Việt Nam trước, có chỗ đứng không, khi biết mười mảng bằng chứng?*

## At a glance
| | |
| :--- | :--- |
| Kết quả | **Không có gì loại ngách ở bản mỏng; ngách đi tiếp được, với hai điều owner phải quyết trước:** ngôn ngữ (tiếng Việt khác hướng tiếng Anh đang giữ, G2) và việc ngách chiếm chỗ thứ hai thay AMN-9 (giới hạn hai ngách). Khoảng trống rõ nhất: thiết kế và kiến trúc phần mềm bằng tiếng Việt có ít video và đã cũ; chủ đề AI trong lập trình có nhu cầu thật (SRC-250) |
| Mạnh nhất | DA-6 nguồn và quyền: nội dung là lập luận và ví dụ code tự viết, không cần tư liệu bên thứ ba. DA-2: hiểu lầm về AI có số đo chính thức (người dùng AI tin mình nhanh hơn 20% trong khi chậm hơn 19%, SRC-253; 46% không tin độ chính xác của AI, SRC-251) |
| Rủi ro lớn nhất | DA-5: khán giả lập trình viên Việt Nam nhỏ (khoảng 530.000 người theo TopDev 2023, SRC-255) so với ngưỡng 10 triệu lượt xem Shorts trong 90 ngày (R-13); RPM tiếng Việt chưa có nguồn đo. DA-1, CR-33: lợi thế phụ thuộc kinh nghiệm thật của owner, chưa ghi ở dự án (Q-018) |
| Chuyển De-risk | Giữ chân và theo dõi của người xem với giọng AI không lộ mặt (A14); giờ làm một video sơ đồ và code (A15); tỷ lệ người xem ngoài giới lập trình (A13) |
| Giới hạn | Tìm kiếm YouTube một vùng (gl=VN), một ngày, chỉ trang kết quả đầu (khoảng 20 video mỗi truy vấn), không có số Shorts riêng; chưa đọc TikTok, Facebook; số lập trình viên là báo cáo năm 2023 qua báo trích lại |

## 1. Context
Owner nêu ý tưởng ngày 2026-11-10 (SRC-256): bài luận có cơ sở về những hiểu lầm khi lập trình viên, người mới và người áp dụng AI vào phát triển phần mềm (nghĩ AI toàn năng, bỏ chia module, log, kiểm chứng, kiến trúc), hoặc câu hỏi phỏng vấn và cách trả lời, đánh thị trường Việt Nam trước; có thể gộp với khái niệm "Software Engineering Thinking" từ một bản phân tích bên ngoài owner dán vào chat. Bản phân tích đó dùng số liệu chưa kiểm (ví dụ các con số của Atlassian 2026): không dùng làm Fact ở đây; chỉ dùng như ý tưởng góc. Owner yêu cầu: *"hãy discover giúp toi"*.

Danh mục ngách cho tối đa hai ngách cùng ở Discover hoặc De-risk ([Strategy §1](../../../Project-Management/Strategy.md)). AMN-8 đang ở De-risk; AMN-9 (nghề trước và sau AI) được hẹn Discover sau ([D-017](../../../Decisions/D-017_amn8-derisk-first-amn9-later.md)) nhưng chưa bắt đầu. Ngách này chiếm chỗ thứ hai; AMN-9 chờ ([D-040](../../../Decisions/D-040_discover-amn11-software-engineering-thinking.md)).

## 2. Problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Người làm phần mềm dùng AI nhiều nhưng không đo được AI giúp hay hại công việc của mình | Cảm nhận khác thực tế (SRC-253); thiếu thói quen kiểm chứng | CR-30, CR-43 |
| PRB-2 | Nội dung tiếng Việt về thiết kế, kiến trúc, kiểm thử ít và cũ | Kênh lớn tiếng Việt thiên về học ngôn ngữ, lộ trình, nghề (SRC-250) | CR-31 |
| PRB-3 | Khán giả lập trình viên Việt Nam nhỏ so với ngưỡng doanh thu Shorts | Quy mô ngành khoảng 530.000 người (SRC-255); ngưỡng 10 triệu lượt xem mỗi 90 ngày (SRC-139) | CR-38, R-13 |
| PRB-4 | Người xem kỹ thuật cần tin người nói, trong khi kênh không lộ mặt và dùng giọng AI | Q-009 (không lộ mặt); uy tín trong giáo dục kỹ thuật thường gắn với người thật có tên (Assumption) | CR-37, CR-33 |
| PRB-5 | Một lời khuyên kỹ thuật tuyệt đối dễ sai và bị người có kinh nghiệm bác | Kỹ thuật phần mềm là cân nhắc đánh đổi, không có đáp án chung | CR-36, CR-39 |

## 3. Solution landscape (góc của ngách)
| ID | Góc | Ghi chú |
| :--- | :--- | :--- |
| SL-01 | Hiểu lầm khi dùng AI để làm phần mềm (ý gốc của owner) | Có số đo chính thức làm câu mở (SRC-251, SRC-252, SRC-253); thời sự nhưng dễ cũ khi công cụ đổi (CR-39) |
| SL-02 | Câu hỏi phỏng vấn và cách trả lời, sửa ngộ nhận | Nhu cầu thật nhưng đông người làm ở dạng phỏng vấn thử dài (Việt Trí Đạo, Phạm Huy Hoàng, SRC-250); đáp án dễ bị chép |
| SL-03 | Tư duy kỹ sư: thiết kế, hệ thống, thực thi, chất lượng ("Engineering Thinking", từ bản phân tích owner dán) | Bền lâu nhất; cần người nói có kinh nghiệm thật (Q-018) |
| SL-04 | Ghép: dùng hiểu lầm về AI (SL-01) làm câu mở để dạy một nguyên lý bền (SL-03) | **Đề xuất:** câu mở thời sự, bài học không cũ; mỗi video một nguyên lý |
| SL-05 | Nghề lập trình trước và sau AI | Trùng AMN-9; không chọn ở đây |

## 4. Evidence areas
### DA-1 Định vị và góc
Câu hỏi mỏng: góc có còn chỗ không. Trên YouTube Việt Nam (SRC-250), các truy vấn về thiết kế phần mềm cho video hàng đầu ít lượt xem và cũ: "clean code là gì" 36 nghìn (3 năm), "SOLID là gì" 29 nghìn (7 năm), "kiến trúc phần mềm" 108 nghìn (5 năm), "design pattern tiếng việt" 139 nghìn (6 năm); trong khi chủ đề AI và lập trình có video trên 100 nghìn trong vòng một năm (515 nghìn, "99% người dùng AI không biết 5 nền tảng cơ bản này", 7 tháng). **Kết luận:** góc SL-04 còn chỗ ở tiếng Việt (judgement trên mẫu). Lợi thế khó sao chép (CR-33) phụ thuộc kinh nghiệm thật của owner: dự án chưa ghi owner làm nghề gì (Q-018).

### DA-2 Tâm lý khán giả
- Nhu cầu năng lực (ND-2, tự quyết) và lo lắng về AI (ND-5) áp vào người làm nghề: 17,1% người trả lời chọn "sợ mất kỹ năng" làm lý do tránh dùng AI ở chỗ làm hay trường học (Fact, SRC-252).
- Hiểu lầm có số đo: trong thí nghiệm ngẫu nhiên có đối chứng, lập trình viên mã nguồn mở có kinh nghiệm mất thêm 19% thời gian khi dùng AI, trong khi trước đó đoán nhanh hơn 24% và sau đó vẫn tin nhanh hơn 20% (Fact, SRC-253; 16 người, 246 việc, công cụ đầu 2025, kho mã lớn quen thuộc; tác giả nói không suy ra cho mọi bối cảnh).
- Niềm tin: 46% không tin độ chính xác của AI, 33% tin, 3% rất tin (Fact, SRC-251); 48% chỉ tin khi kiểm chứng được câu trả lời (Fact, SRC-252).
- **Kết luận:** cơ chế giữ người xem là khoảng trống tò mò giữa cảm nhận và số đo, cộng nhu cầu năng lực. Đầu ra: AX ở §4.2a.

#### §4.2a Trải nghiệm người xem (AX), thêm 2026-11-10
Bản nháp cho ngách; mọi brief video của ngách kế thừa khi qua Gate 2 (D-035).

| ID | Người xem cần | Bằng chứng | Đo bằng |
| :--- | :--- | :--- | :--- |
| AX-1 | Trong 2 giây đầu, một điều trái với điều người xem tin về AI hay về code của chính họ | SRC-253 (khoảng cách cảm nhận và thực tế); PSY-4 | KPI-1 |
| AX-2 | Nhận ra tình huống của mình: một lỗi, một đoạn code, một cuộc họp họ đã gặp | Assumption (A13) | Bình luận "mình cũng gặp"; KPI-2 |
| AX-3 | Hiểu cơ chế, không chỉ nghe kết luận: hình cho thấy vì sao (sơ đồ phụ thuộc, luồng dữ liệu, trước và sau) | Assumption; AMN-8 AX-6 | Kiểm biên tập; KPI-2 |
| AX-4 | Thấy cái giá của lựa chọn: khi nào nguyên lý đúng, khi nào thừa | PRB-5 | Tỷ lệ bình luận phản bác có lý |
| AX-5 | Mang về một câu kiểm tra áp dụng được ngay ở dự án của mình | O4, AC5 | Lượt lưu (KPI-4) |
| AX-6 | Tin người nói: nguồn cho mọi con số, ví dụ code chạy được, không cường điệu về AI | SRC-251, SRC-252 (người làm nghề đòi kiểm chứng) | Tỷ lệ bình luận nghi ngờ |
| AX-7 | Hiểu từng câu dù chỉ biết một ngôn ngữ lập trình; thuật ngữ tiếng Anh giữ nguyên, giải thích bằng tiếng Việt | Assumption; thói quen dùng thuật ngữ tiếng Anh của lập trình viên Việt Nam | Kiểm người xem |
| AX-8 | Một câu hỏi để bình luận hoặc gửi đồng nghiệp | Assumption | KPI-4 |

### DA-3 Xã hội và văn hóa
Nhóm thấy mình trong nội dung: người làm phần mềm Việt Nam, sinh viên, người chuyển nghề; nhiều người ở mức fresher, junior (Assumption: một nguồn giáo dục trích TopDev, chưa kiểm). Tranh luận xã hội gắn với ngách: "AI thay lập trình viên", "ngành IT ảm đạm" (video 169 nghìn lượt, SRC-250). Không có chủ đề nhạy cảm văn hóa hay tôn giáo. Điều cần tránh: chê một công ty, công cụ hay người thật (CR-36). **Kết luận:** không có gì loại ngách.

### DA-4 Hành vi trên nền tảng
Người làm nghề dùng AI hằng ngày (73% người trả lời dùng trợ lý code hằng ngày, Fact, SRC-252), tức chủ đề nằm trong việc họ làm mỗi ngày. Video kỹ thuật tiếng Việt nhiều lượt xem nhất trong mẫu đều là video dài (SRC-250; công cụ không đếm Shorts riêng). Hành vi lướt, xem hết, theo dõi với video dọc kỹ thuật tiếng Việt: chưa có số đo → De-risk (A14, KPI-1 đến KPI-3). **Kết luận:** không có gì loại; phần lớn chuyển De-risk.

### DA-5 Thị trường
- Quy mô: khoảng 530.000 lập trình viên ở Việt Nam (TopDev 2023 qua báo trích, SRC-255); thêm sinh viên và người tự học (chưa có số).
- Kiếm tiền: YouTube Partner Program mở cho Việt Nam (SRC-114). RPM của nội dung kỹ thuật tiếng Việt: **Unknown** (dự án chưa có nguồn đo, SRC-12 không có link).
- Hệ quả với Shorts: một khán giả cỡ vài trăm nghìn người khó đạt 10 triệu lượt xem Shorts mỗi 90 ngày (R-13, SRC-139); video dài và đường ngoài quảng cáo (tài trợ, khóa học) hợp hơn, quyết ở Plan (Strategy §2). Đây là nhận định, không phải số đo.
- **Kết luận:** không loại ngách ở giai đoạn 1 (kiểm chứng khán giả), nhưng làm yếu mối nối video ngắn với tiền (A9, A16).

### DA-6 Nguồn và quyền
Nguyên liệu là kinh nghiệm, lập luận và ví dụ code tự viết; số liệu lấy từ khảo sát và nghiên cứu công khai, chỉ dùng dữ kiện, có ghi nguồn (SRC-251 đến SRC-253). Video số 50: các nguyên lý thiết kế, hệ thống, kiểm thử, quy trình là kho rất lớn; ý tưởng SL-03 trong bản owner dán đã liệt kê khoảng 30 chủ đề. Không cần ảnh hay footage bên thứ ba (khác AMN-8). **Kết luận:** mạnh nhất; rủi ro chỉ ở việc kiểm chứng đúng sai kỹ thuật (R-21).

### DA-7 Đối thủ
Mẫu SRC-250 (272 video, 16 truy vấn): kênh tiếng Việt lặp lại nhiều nhất là Việt Trí Đạo (20 lần, phỏng vấn thử), Phạm Huy Hoàng (12 lần, nghề và kiến thức tổng quát), TechCraft Official (11), Ngồi Ngẫm Code (7), Dũng Lại Lập Trình (5, AI). Kênh tiếng Anh xuất hiện trong kết quả tiếng Việt ở chủ đề system design, dependency injection, unit test (KodeKloud, Philipp Lackner, Andy Sterkowitz). Góc SL-02 (phỏng vấn) đã có người làm đều; góc SL-04 chưa thấy kênh tiếng Việt chuyên. Số người theo dõi từng kênh và tài khoản TikTok: chưa đo (giới hạn bản mỏng). **Kết luận:** không loại; tránh cạnh tranh trực diện ở phỏng vấn thử.

### DA-8 Chính sách và rủi ro
YouTube không kiếm tiền cho nội dung "inauthentic", sản xuất hàng loạt hoặc lặp khuôn (SRC-228); video giải thích nguyên bản có lập luận riêng là trường hợp được phép, nhưng giọng AI cộng sơ đồ theo mẫu là đúng kiểu dễ bị xét (R-17). Không có nội dung dành cho trẻ em, không bạo lực. Rủi ro riêng: nói sai về một công cụ hay công ty (R-21), lời khuyên kỹ thuật sai gây hại cho người áp dụng. Nhãn AI: như dự án (Q-009, SRC-192). **Kết luận:** không loại; R-17 áp như mọi ngách.

### DA-9 Sản xuất và chi phí
Giọng: ElevenLabs Eleven v4 có tiếng Việt (Fact, SRC-254), dùng được gói đã mua (D-006) nếu owner chọn tiếng Việt. Hình: sơ đồ, đoạn code, trước và sau, dựng bằng công cụ dựng sẵn có của dự án (render_lib), không cần tư liệu ngoài; ước tính (không phải số đo): một video 60–90 giây khoảng 3–5 giờ, phần lớn ở kịch bản và kiểm đúng sai kỹ thuật. Đo ở De-risk (A15, KPI-7). **Kết luận:** không loại.

### DA-10 Hệ thống và phản chứng
- **Ba câu hỏi bác bỏ:** (1) Video số 50: kho nguyên lý lớn, không cạn (DA-6). (2) Nhờn sau 3 video: có nguy cơ nếu mọi video là "hiểu lầm về AI" → đổi dạng giữa hiểu lầm, tình huống dự án, trước và sau (R-22). (3) Biến bị bỏ sót có thể giết ngách: quy mô khán giả tiếng Việt và RPM (DA-5); uy tín người nói khi không lộ mặt (PRB-4).
- **Vòng phản hồi:** uy tín tăng theo số video đúng và hữu ích → người làm nghề chia sẻ cho đồng nghiệp → thêm người xem (vòng tăng cường, có độ trễ dài); một lỗi kỹ thuật bị phát hiện công khai làm vòng này chạy ngược (R-21).
- **Ba bẫy hệ thống:** đứt nguồn (không); nhờn cảm xúc (có, R-22); mất lợi thế bất đối xứng (có nếu owner không có góc người trong cuộc, Q-018).
- **TR-1 đến TR-5** ([Failure-Traps](../../../Project-Management/Initiation-phase/Discover/Frameworks/Failure-Traps.md)): khuôn lặp (R-17), giờ làm (R-18), không ra tiền dù có khán giả (R-12, R-13, A16) là ba bẫy áp vào ngách; cách phòng ghi ở §6a2.

## 5. Chấm theo Niche-Criteria
| Lớp | Tiêu chí | Mức | Mảng | Bằng chứng |
| :--- | :--- | :-: | :--- | :--- |
| 0 | CR-36 An toàn chính sách | ✅ | DA-8 | SRC-228; không có nhóm nội dung bị hạn chế |
| 0 | CR-35 Hình không cần dữ liệu khó | ✅ | DA-9 | Sơ đồ và code tự làm (judgement) |
| 0 | CR-40 Remake, không copy | ✅ | DA-6 | Nội dung tự viết hoàn toàn; nhưng khác định nghĩa "kể lại câu chuyện" của Clarify (xem §6, C1) |
| 0 | CR-42 Trọn trong một video ngắn | ✅ | DA-1 | Một hiểu lầm, một nguyên lý mỗi video (judgement) |
| 0 | CR-41 Owner kiểm chứng được nguồn | ✅ | DA-6 | Nguồn tiếng Anh, tiếng Việt (SRC-251 đến SRC-255) |
| 1 | CR-31 Chủ đề còn trống | ✅ | DA-1, DA-7 | SRC-250: video thiết kế tiếng Việt ít lượt và cũ |
| 1 | CR-33 Lợi thế khó sao chép | ❔ | DA-1 | Phụ thuộc kinh nghiệm thật của owner (Q-018) |
| 1 | CR-30 Chạm nhu cầu có nguồn | ✅ | DA-2 | ND-2, ND-5; SRC-252 |
| 1 | CR-43 Câu mở giây đầu | ✅ | DA-2 | SRC-253 cho câu mở có số đo (judgement về từng video) |
| 1 | CR-32 Nhu cầu kế bên trên 100.000 lượt | ✅ | DA-7 | SRC-250: 515 nghìn, 369 nghìn, 356 nghìn |
| 2 | CR-23 Kho nguồn | ✅ | DA-6 | Judgement; danh sách chủ đề SL-03 |
| 2 | CR-34 Quyền của nguồn | ✅ | DA-6 | Chỉ dùng dữ kiện, có nguồn |
| 2 | CR-38 Doanh thu | ❔ | DA-5 | RPM tiếng Việt chưa có nguồn đo |
| 2 | CR-39 Lâu bền | 🟡 | DA-1, DA-10 | Nguyên lý bền; chủ đề công cụ AI cũ nhanh |
| 2 | CR-37 Một người, giọng AI | 🟡 | DA-9, DA-2 | Eleven v4 có tiếng Việt (SRC-254); uy tín khi không lộ mặt chưa đo (A14) |
| 2 | CR-22 Chi phí hình | ❔ | DA-9 | Ước tính; đo ở De-risk |
| 2 | CR-44 Nhịp đăng loạt thử | 🟡 | DA-9 | Kho đủ; giờ làm phụ thuộc kiểm đúng sai kỹ thuật (A15) |
| 2 | CR-24 Khoảng trống tiếng Anh theo mẫu | — | — | Không áp: ngách nhắm tiếng Việt trước; khoảng trống tiếng Việt đo ở CR-31 |

## 6. Đối chiếu Clarify
| Mã Clarify | Với ngách này | Trạng thái |
| :--- | :--- | :--- |
| P1 | Có đường kiếm tiền ngoài quảng cáo (tài trợ công cụ, khóa học) nhưng quảng cáo tiếng Việt chưa rõ (DA-5) | TODO → Plan phase |
| P2 | Gỡ một phần: ngách, khán giả (lập trình viên Việt Nam) rõ; ngôn ngữ cần owner (G2) | Mâu thuẫn, owner quyết (G2) |
| P3 | Như mọi ngách | TODO → De-risk phase |
| P4 | Mỗi video có một câu kiểm tra áp dụng được (AX-5) | Đã trả lời |
| P5 | Video ngắn kiểm chứng sớm được | Đã trả lời |
| O1 | Ngưỡng Shorts khó với khán giả nhỏ (R-13, A16) | TODO → Plan phase |
| O2 | Giờ làm phụ thuộc kiểm đúng sai kỹ thuật (A15) | TODO → De-risk phase |
| O3 | Số đo tìm kiếm có ở đây (SRC-250) | Đã trả lời một phần |
| O4 | Bài học là bản chất của ngách | Đã trả lời |
| O5 | Đo bằng KPI-1 đến KPI-7 | TODO → De-risk phase |
| DL1 | Một kênh riêng; không gộp vào kênh AMN-8 (khán giả, ngôn ngữ, hình khác) | Mâu thuẫn, owner quyết (thêm kênh cần owner duyệt, C7) |
| DL2 | Quy trình dùng lại công cụ dựng của dự án | TODO → De-risk phase |
| DL3, DL4 | Như mọi ngách | TODO → De-risk phase |
| G1 | Ứng viên mới | Owner quyết |
| G2 | Owner muốn tiếng Việt trước; dự án đang giữ tiếng Anh (D-002, D-011); Eleven v4 có tiếng Việt (SRC-254) | Mâu thuẫn, owner quyết |
| G3 | Video dọc 1–3 phút cho giai đoạn 1; video dài hợp với chủ đề hơn (DA-5) | Đã trả lời; video dài → Plan phase |
| G4 | Giọng sẵn có, hình bằng công cụ của dự án | Đã trả lời |
| G5 | Nguồn: kinh nghiệm owner, khảo sát, nghiên cứu công khai | Đã trả lời |
| G6 | Tài trợ và khóa học hợp ngách hơn quảng cáo | TODO → Plan phase |
| G7, G8, G9 | Như mọi ngách; TikTok, Facebook chưa đo | TODO → De-risk phase |
| C1 | Nội dung tự viết, không dùng câu chuyện nguồn: đạt tinh thần "không copy", nhưng khác câu chữ "câu chuyện kể lại" của Clarify | Mâu thuẫn, owner quyết (đổi câu chữ C1 hoặc ghi ngoại lệ) |
| C2 | Không cần chi thêm nếu dùng giọng đã mua | Đã trả lời |
| C3 | Ước tính 3–5 giờ mỗi video (chưa đo) | TODO → De-risk phase |
| C4 | Không đổi | — |
| C5 | R-17 áp (giọng AI, sơ đồ theo mẫu) | TODO → De-risk phase |
| C6 | Không đổi | — |
| C7 | Thêm kênh, đổi ngôn ngữ, Gate 2 cần owner | Owner quyết |
| C8 | YouTube Partner Program mở cho Việt Nam (SRC-114) | Đã trả lời |
| A4 | Ít liên quan: nguồn tiếng Anh, tiếng Việt | Không áp |
| A6 | Làm mạnh: người làm nghề muốn áp dụng | Đã trả lời một phần |
| A8 | Như mọi ngách | TODO → De-risk phase |
| A9 | Làm yếu: khán giả nhỏ (A16) | TODO → De-risk phase |
| AC1 | Khó hơn qua Shorts (R-13); đo ở Plan | TODO → Plan phase |
| AC3, AC5, AC6 | Như mọi ngách; AC5 hợp ngách | TODO → De-risk phase |
| AC4 | Quyết G1, G2 bằng số đo ở đây và ở video thử | Owner quyết |
| R | R-20 đến R-23 mới (§6a2); R-12, R-13, R-17, R-18 áp | Đã ghi ở Approach §7 |

## 6a. Giả định rủi ro nhất (vào sổ giả định)
| A | Giả định | Kiểm bằng (spike S hoặc KPI) |
| :--- | :--- | :--- |
| A13 | (AMN-11) Video về hiểu lầm khi dùng AI và nguyên lý thiết kế giữ được người xem Việt Nam làm phần mềm, không chỉ người tò mò về AI | KPI-1, KPI-2 của loạt thử; tỷ lệ bình luận có tình huống nghề |
| A14 | (AMN-11) Người làm phần mềm tin và theo dõi một kênh giọng AI, không lộ mặt, khi mọi con số có nguồn và code chạy được | KPI-3; tỷ lệ bình luận nghi ngờ |
| A15 | (AMN-11) Một video 60–90 giây (kịch bản, kiểm đúng sai kỹ thuật, sơ đồ, giọng) làm được trong e.g. 4 giờ | KPI-7 ở video thử đầu tiên |
| A16 | (AMN-11) Khán giả tiếng Việt đủ lớn để một kênh của ngách tiến tới ngưỡng YouTube; nếu không, cần video dài hoặc đường tiền khác | KPI-8; quyết ở Plan (R-13) |

## 6a2. Rủi ro (ghi ở Approach §7)
| R | Rủi ro của ngách | Cách xử lý |
| :--- | :--- | :--- |
| R-20 | (AMN-11) Nếu khán giả lập trình viên tiếng Việt quá nhỏ (khoảng 530.000 người, SRC-255) để đạt ngưỡng Shorts, kênh qua kiểm chứng vẫn không ra tiền từ quảng cáo | Kiểm chứng khán giả bằng video ngắn; quyết video dài, tiếng Anh song song hoặc đường tiền khác ở Plan |
| R-21 | (AMN-11) Nếu một video nói sai về kỹ thuật hay về một công cụ, người làm nghề bác công khai và uy tín kênh giảm | Mỗi khẳng định có nguồn hoặc code chạy được; kiểm độc lập dữ kiện như AMN-8 (D-035); không chê công cụ hay người thật |
| R-22 | (AMN-11) Nếu mọi video là "hiểu lầm về AI", người xem nhờn và chủ đề cũ theo công cụ | Đổi dạng giữa hiểu lầm, tình huống dự án, trước và sau; bài học là nguyên lý bền (SL-04) |
| R-23 | (AMN-11) Nếu người xem kỹ thuật không tin giọng AI không lộ mặt, kênh không có người theo dõi dù có lượt xem | Đo KPI-3 ở loạt thử; nếu thấp, owner cân nhắc dùng giọng thật (owner quyết, C7) |

## 6b. Discover findings (AMN-11 DS)
| ID | Phát hiện | Ảnh hưởng (mã P, O, AC, C, G, A, R) | Chứng minh bằng |
| :--- | :--- | :--- | :--- |
| DS-1 | Video tiếng Việt về thiết kế, kiến trúc, kiểm thử ít lượt xem và cũ; chủ đề AI trong lập trình có video trên 100 nghìn lượt trong năm qua | G1, CR-31, CR-32 | SRC-250 |
| DS-2 | Có số đo chính thức cho khoảng cách giữa cảm nhận và thực tế khi dùng AI để làm phần mềm | O4, A13, AX-1 | SRC-253, SRC-251, SRC-252 |
| DS-3 | Khán giả lập trình viên Việt Nam khoảng 530.000 người: nhỏ so với ngưỡng Shorts | O1, A9, A16, R-13, R-20 | SRC-255, SRC-139 |
| DS-4 | Eleven v4 đọc được tiếng Việt: đổi ngôn ngữ không cần công cụ mới | G2, G4, C2 | SRC-254 |
| DS-5 | Nội dung không cần tư liệu bên thứ ba, nhưng khác câu chữ C1 (câu chuyện kể lại) | C1, CR-40 | Clarify C1 |

## 7. Bước tiếp
1. Kiểm độc lập bản này (Framework §8 quy tắc 1).
2. Owner quyết (C7): Gate 2 của AMN-11 (vào De-risk hay không); ngôn ngữ tiếng Việt (G2); kênh riêng (DL1); câu chữ C1; xác nhận AMN-11 chiếm chỗ thứ hai, AMN-9 chờ (D-040); và trả lời Q-018 (kinh nghiệm của owner dùng được trong video ở mức nào).
3. Nếu qua Gate 2: một video thử theo góc SL-04, đo A13 đến A15.
