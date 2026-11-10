# Discover — AMN-11 Tư duy kỹ sư phần mềm thời AI (epic theo dõi: EPIC-007)

| Field | Value |
| :--- | :--- |
| Version | 0.5 (2026-11-10): sửa theo bản review owner dán (FIX-01 đến FIX-14, §8); Gate 2 qua (D-041) · 0.4 (2026-11-10): sửa theo kiểm độc lập lần 2 (§8) · 0.3 (2026-11-10): thêm góc mô phỏng hoạt hình và mô hình hệ thống (SL-06, SL-07) theo góp ý của owner (SRC-260) · 0.2 (2026-11-10): sửa theo kiểm độc lập (§8) · 0.1 (2026-11-10) |
| Độ dày | Mỏng (mặc định, D-015): mỗi mảng trả lời "có gì loại ngách này không?" với ít nhất một nguồn đã đọc |
| Time-box | Một buổi làm việc của trợ lý (đặt trước khi bắt đầu, 2026-11-10) |
| Status | **Gate 2: PASS vào De-risk có điều kiện** ([D-041](../../../Decisions/D-041_amn11-gate2-pass-to-derisk.md), 2026-11-10); chưa duyệt sản xuất quy mô lớn |
| Inputs | Yêu cầu và ý tưởng của owner (SRC-256); [Niche-Criteria](../../../Project-Management/Initiation-phase/Discover/Frameworks/Niche-Criteria.md); [Clarify](../../../Project-Management/Initiation-phase/Clarify/Clarify.md) 2.2; số đo YouTube Việt Nam và tiếng Anh ngày 2026-11-10 (SRC-250, SRC-257, SRC-258) |
| Next step | De-risk theo sáu bước ([EPIC-008](../../../../Tasks/epics/EPIC-008_derisk-software-engineering-thinking/README.md)); hồ sơ chính thức của kênh ở [Channel/README](../Channel/README.md) |

**Câu hỏi nghiên cứu:** *Ngách "giải thích cách kỹ sư phần mềm suy nghĩ và ra quyết định, nhất là những hiểu lầm khi dùng AI để làm phần mềm, bằng hoạt hình mô phỏng chính cơ chế của phần mềm và hệ thống", ở định dạng video dọc 1–3 phút cho người xem Việt Nam trước, có chỗ đứng không, khi biết mười mảng bằng chứng?*

## At a glance
| | |
| :--- | :--- |
| Kết quả | **Gate 2 PASS vào De-risk có điều kiện (D-041).** Không có gì loại ngách ở bản mỏng. Đã kiểm định vị và lợi thế chuyên môn của owner; chưa đủ bằng chứng thị trường (khoảng trống video dọc, nhu cầu thật của người xem Việt Nam), chưa đo được khả năng sản xuất (chi phí hoạt hình) và kinh doanh (RPM, tài trợ). Khoảng trống có thể có là khoảng trống ngôn ngữ: video nhiều lượt xem nhất khi tìm khái niệm phần mềm bằng tiếng Việt là tiếng Anh, Ấn Độ; video tiếng Việt có nhưng nhỏ (SRC-257). Kết quả tìm kiếm không phải lượng tìm kiếm |
| Mạnh nhất | DA-1, DA-7: khái niệm phần mềm có nhu cầu ở người xem Việt Nam nhưng được đáp chủ yếu bằng video tiếng Anh, Ấn Độ; video tiếng Việt nhỏ (SRC-257). DA-6: nội dung, hình mô phỏng và code đều tự làm, không cần tư liệu bên thứ ba. DA-2: hiểu lầm về AI có số đo làm câu mở (thí nghiệm METR 2025 (16 lập trình viên, công cụ đầu 2025) là một nghiên cứu điển hình về khoảng cách cảm nhận và thực tế, không mô tả năng suất hiện nay: vòng 2026 của METR cho dấu hiệu AI tăng tốc nhưng dữ liệu không đủ tin cậy để đo mức tăng (SRC-253, SRC-262); khảo sát 2025: 46% không tin độ chính xác của AI, SRC-251) |
| Rủi ro lớn nhất | DA-5: mô hình kinh doanh. RPM tiếng Việt chưa có nguồn đo; quy mô khán giả chưa đo (con số 530.000 của TopDev 2023 là lực lượng lao động công nghệ và CNTT, ước tính, không phải số lập trình viên, SRC-261); không nên dựa vào doanh thu quảng cáo Shorts. DA-9: chi phí làm hoạt hình mô phỏng chưa đo |
| Chuyển De-risk | Sáu bước của EPIC-008 (xác nhận biên tập; kiểm thử kỹ thuật hoạt hình; kiểm thử giọng và niềm tin; ba video thử; đọc khán giả; quyết định đầu tư). Giờ làm một video hoạt hình mô phỏng và công cụ làm nó (A15, công cụ do owner chọn); hoạt hình mô phỏng có giữ người xem hơn sơ đồ tĩnh không (A19); giữ chân và theo dõi của người xem với giọng AI không lộ mặt (A14); giờ làm một video sơ đồ và code (A15); người xem có phải người làm phần mềm không (A13); chất lượng giọng tiếng Việt khi đọc thuật ngữ tiếng Anh (A15) |
| Giới hạn | Tìm kiếm YouTube một vùng (gl=VN), một ngày, chỉ trang kết quả đầu (khoảng 20 video mỗi truy vấn), không có số Shorts riêng; chưa đọc TikTok, Facebook; số lập trình viên là báo cáo năm 2023 qua báo trích lại |

## 1. Context
Owner nêu ý tưởng ngày 2026-11-10 (SRC-256): bài luận có cơ sở về những hiểu lầm khi lập trình viên, người mới và người áp dụng AI vào phát triển phần mềm (nghĩ AI toàn năng, bỏ chia module, log, kiểm chứng, kiến trúc), hoặc câu hỏi phỏng vấn và cách trả lời, đánh thị trường Việt Nam trước; có thể gộp với khái niệm "Software Engineering Thinking" từ một bản phân tích bên ngoài owner dán vào chat. Bản phân tích đó dùng số liệu chưa kiểm (ví dụ các con số của Atlassian 2026): không dùng làm Fact ở đây; chỉ dùng như ý tưởng góc, không dùng lại câu chữ hay số liệu của nó (Hiến pháp, bất biến 12). Owner yêu cầu: *"hãy discover giúp toi"*.

Danh mục ngách cho tối đa hai ngách cùng ở Discover hoặc De-risk ([Strategy §1](../../../Project-Management/Strategy.md)). AMN-8 đang ở De-risk; AMN-9 (nghề trước và sau AI) được hẹn Discover sau ([D-017](../../../Decisions/D-017_amn8-derisk-first-amn9-later.md)) nhưng chưa bắt đầu. Ngách này chiếm chỗ thứ hai; AMN-9 chờ ([D-040](../../../Decisions/D-040_discover-amn11-software-engineering-thinking.md)).

## 2. Problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Người làm phần mềm dùng AI nhiều nhưng không đo được AI giúp hay hại công việc của mình | Cảm nhận khác thực tế (SRC-253); thiếu thói quen kiểm chứng | CR-30, CR-43 |
| PRB-2 | Nội dung tiếng Việt về thiết kế, kiến trúc, kiểm thử ít video mới (Assumption trên mẫu) | Kênh lớn tiếng Việt thiên về học ngôn ngữ, lộ trình, nghề, phỏng vấn thử (SRC-250) | CR-31 |
| PRB-3 | Mô hình kiếm tiền dựa vào quảng cáo Shorts có thể không đủ với khán giả kỹ thuật tiếng Việt | Quy mô khán giả chưa đo (530.000 là lực lượng lao động công nghệ và CNTT năm 2023, SRC-261); doanh thu quảng cáo Shorts cần 10 triệu lượt xem Shorts hợp lệ trong 90 ngày (SRC-263); RPM chưa đo | CR-38, R-13 |
| PRB-4 | Người xem kỹ thuật cần tin người nói, trong khi kênh không lộ mặt và dùng giọng AI | Q-009 (không lộ mặt); uy tín trong giáo dục kỹ thuật thường gắn với người thật có tên (Assumption) | CR-37, CR-33 |
| PRB-5 | Một lời khuyên kỹ thuật tuyệt đối dễ sai và bị người có kinh nghiệm bác | Kỹ thuật phần mềm là cân nhắc đánh đổi, không có đáp án chung | CR-36, CR-39 |

## 3. Solution landscape (góc của ngách)
| ID | Góc | Ghi chú |
| :--- | :--- | :--- |
| SL-01 | Hiểu lầm khi dùng AI để làm phần mềm (ý gốc của owner) | Có số đo chính thức làm câu mở (SRC-251, SRC-252, SRC-253); thời sự nhưng dễ cũ khi công cụ đổi (CR-39) |
| SL-02 | Câu hỏi phỏng vấn và cách trả lời, sửa ngộ nhận | Nhu cầu thật; dạng phỏng vấn thử dài đã đông (Việt Trí Đạo, Phạm Huy Hoàng, SRC-250); dạng ngắn "một câu hỏi, một ngộ nhận" chưa đo trên Shorts, TikTok. Bền lâu (bù điểm yếu CR-39 của SL-01): **giữ làm một dạng video trong SL-04** |
| SL-03 | Tư duy kỹ sư: thiết kế, hệ thống, thực thi, chất lượng ("Engineering Thinking", từ bản phân tích owner dán) | Bền lâu nhất; cần người nói có kinh nghiệm thật (Q-018) |
| SL-04 | Câu mở là một vấn đề có thật dẫn vào một nguyên lý bền. Bốn loại câu mở, đổi luân phiên để tránh khuôn: nghịch lý AI ("AI sinh code nhanh hơn mà giao hàng chậm hơn"), lỗi kỹ thuật ("vì sao sửa một module làm vỡ ba module khác"), thế khó thiết kế ("dependency nào cũng cần interface?"), hành vi hệ thống ("vì sao hàng đợi phát triển cứ dài ra") | **Đã chọn (D-041).** Câu mở thời sự hoặc đời thường, bài học không cũ; mỗi video một nguyên lý; không bắt mọi video mở bằng AI |
| SL-06 | Mô phỏng hoạt hình chính cơ chế của phần mềm: coupling (đổi một module làm vỡ module khác), race condition (hai luồng sửa cùng dữ liệu), state machine, observer, technical debt (lãi tăng khi trì hoãn), bottleneck, Conway's Law (ý của owner, SRC-260) | Video tiếng Việt về các khái niệm này có nhưng nhỏ (SRC-257); video giải thích tiếng Anh nhiều lượt xem tồn tại, trong đó có kênh hoạt hình (CodeAesthetic 1,17 triệu, Core Dumped 166 nghìn, SRC-258), nhưng vì sao chúng thắng (hoạt hình, cỡ kênh, chủ đề, tuổi video) chưa rõ (A19). **Đề xuất dùng cho video thử**, quyết dùng lâu dài sau khi đo A15, A19 |
| SL-07 | Tư duy hệ thống bằng mô hình: mô hình kho và dòng chảy, vòng phản hồi, mô phỏng cơ chế của một câu hỏi khó (ý của owner, SRC-260). Ví dụ cơ chế cần kiểm: khi code sinh ra nhanh hơn, hàng đợi kiểm chứng, tích hợp có dài thêm không (Assumption, chưa có nguồn) | Truy vấn "tư duy hệ thống" tiếng Việt chỉ ra video kỹ năng sống (SRC-257); chưa đo truy vấn tư duy hệ thống riêng cho phần mềm. Ranh giới với AMN-9: AMN-11 giữ cơ chế (hàng đợi, nút thắt kiểm chứng); AMN-9 giữ kết cục nghề nghiệp ("nghề còn hay mất"). Các video nghề và AI nhiều lượt xem ở tiếng Anh (1,97 triệu, 1,04 triệu, SRC-258) là nhu cầu của AMN-9, không tính cho AMN-11. Mô hình là minh họa, không phải bằng chứng cho luận điểm (R-24) |
| SL-05 | Nghề lập trình trước và sau AI ("AI thay lập trình viên", "ngành IT ảm đạm") | Thuộc AMN-9 (nghề trước và sau AI, cho mọi người xem); AMN-11 chỉ giữ phần "làm phần mềm thế nào cho đúng khi có AI", cho người làm nghề. Không chọn ở đây |

## 4. Evidence areas
### DA-1 Định vị và góc
Câu hỏi mỏng: góc có còn chỗ không. Trên YouTube Việt Nam (SRC-250, 271 kết quả, 261 video, trang đầu, một ngày):
- **Thiết kế phần mềm:** video hàng đầu có lượt xem từ thấp đến vừa và phần lớn đã cũ: "clean code là gì" 36 nghìn (3 năm), "SOLID là gì" 29 nghìn (7 năm), "kiến trúc phần mềm" 108 nghìn (5 năm), "design pattern tiếng việt" 139 nghìn (6 năm). Lượt xem cao của video cũ còn đứng đầu cũng có thể nghĩa là chưa ai làm tốt hơn, hoặc là chủ đề ít người tìm; mẫu không phân biệt được.
- **Góc gốc của owner (SL-01) đã có người làm ở video dài:** "Bạn có đang sử dụng AI trong lập trình sai cách?" 23 nghìn (1 năm); "Lứa lập trình viên làm biếng, ngu và mất dạy nhất trong lịch sử!" (Phạm Huy Hoàng) 307 nghìn (3 tháng).
- Không thấy kênh tiếng Việt chuyên dạy nguyên lý qua video ngắn (SL-04), nhưng đây là nhận định về sự vắng mặt trên một mẫu nhỏ, không có số Shorts, TikTok: **Assumption**, kiểm ở De-risk.
- Người xem Việt Nam cũng xem video tiếng Anh: truy vấn "vibe coding" và nhiều truy vấn thuật ngữ (dependency injection, unit test, system design) trả về video tiếng Anh dẫn đầu; điều này đụng G2 (ngôn ngữ).

- **Khái niệm phần mềm (SL-06):** mười truy vấn tiếng Việt về khái niệm (SRC-257): video nhiều lượt xem nhất là tiếng Anh hoặc Ấn Độ, tiêu đề được dịch tự động: "coupling và cohesion" 722 nghìn (Gate Smashers), "observer pattern là gì" 674 nghìn (Derek Banas), "race condition là gì" 253 nghìn (Spanning Tree). Video tiếng Việt có ở mọi khái niệm nhưng nhỏ: observer 26,6 nghìn (Tips Javascript), 19 nghìn (Ông Dev); technical debt 14 nghìn (Eye on Tech); race condition 10 nghìn (Tips Javascript), 5,2 nghìn (VDEV). Đó là khoảng trống ngôn ngữ trong nhóm video nhiều lượt xem, không phải khoảng trống chủ đề; nó cũng cho thấy người Việt đang xem video tiếng Anh (G2). Video nào là hoạt hình: chưa đo.
- **Tư duy hệ thống (SL-07):** truy vấn "tư duy hệ thống" chỉ ra video kỹ năng sống (213 nghìn, 88 nghìn) (SRC-257); truy vấn này vốn nghiêng về kỹ năng sống, chưa đo truy vấn riêng cho phần mềm.

**Kết luận:** chưa có gì loại ngách; SL-01 đơn lẻ đã đông ở video dài; có khoảng trống ngôn ngữ ở khái niệm phần mềm (video tiếng Việt nhỏ), khoảng trống hình thức chưa đo (mẫu một ngày, trang đầu). Đề xuất góc: câu mở là một hiểu lầm hoặc câu hỏi khó (SL-04), phần giải thích là hoạt hình mô phỏng cơ chế (SL-06, SL-07). Lợi thế khó sao chép (CR-33) phụ thuộc kinh nghiệm thật của owner: dự án chưa ghi owner làm nghề gì (Q-018).

### DA-2 Tâm lý khán giả
- Nhu cầu năng lực (ND-2, tự quyết) và lo lắng về AI (ND-5) áp vào người làm nghề: khảo sát 2026: 17,1% người trả lời chọn lý do tránh dùng AI ở chỗ làm hay trường học là sợ mất kỹ năng hoặc dạy AI thay mình (41,3% không tránh) (Fact, SRC-252; khảo sát người tự chọn trả lời).
- Hiểu lầm có số đo: trong thí nghiệm ngẫu nhiên có đối chứng, lập trình viên mã nguồn mở có kinh nghiệm mất thêm 19% thời gian khi dùng AI, trong khi trước đó đoán nhanh hơn 24% và sau đó vẫn tin nhanh hơn 20% (Fact, SRC-253; 16 người, 246 việc, công cụ đầu 2025, kho mã lớn quen thuộc; tác giả nói không suy ra cho mọi bối cảnh). Vòng 2026 của METR (57 lập trình viên, 143 kho mã, hơn 800 việc, công cụ mới hơn) thấy dấu hiệu AI tăng tốc nhưng METR cho rằng dữ liệu là "tín hiệu không đáng tin" vì nhiều người từ chối làm việc không có AI (Fact, SRC-262). Hệ quả: không dùng 19% để mô tả năng suất lập trình viên hiện nay; dùng METR 2025 như nghiên cứu điển hình về cảm nhận khác đo lường. Luận điểm bền hơn: "sinh code nhanh hơn chưa chắc giao phần mềm nhanh hơn" (R-21).
- Niềm tin: khảo sát 2025: 46% không tin độ chính xác của AI, 33% tin, 3% rất tin (Fact, SRC-251); khảo sát 2026: 48% tin AI khi kiểm chứng được câu trả lời (Fact, SRC-252). Hai câu hỏi đo hai cách phân loại niềm tin khác nhau, không nối thành xu hướng. Cả hai là khảo sát người tự chọn trả lời, toàn cầu, không riêng Việt Nam: là tín hiệu AI đã vào công việc và niềm tin có điều kiện, không phải bằng chứng trực tiếp về nhu cầu của người xem Việt Nam.
- **Kết luận:** cơ chế giữ người xem là khoảng trống tò mò giữa cảm nhận và số đo, cộng nhu cầu năng lực. Đầu ra: AX ở §4.2a.

#### §4.2a Trải nghiệm người xem (AX), thêm 2026-11-10
Bản nháp cho ngách; mọi brief video của ngách kế thừa khi qua Gate 2 (D-035).

| ID | Người xem cần | Bằng chứng | Đo bằng |
| :--- | :--- | :--- | :--- |
| AX-1 | Trong 2 giây đầu, một điều trái với điều người xem tin về AI hay về code của chính họ | SRC-253 (khoảng cách cảm nhận và thực tế); PSY-4 | KPI-1 |
| AX-2 | Nhận ra tình huống của mình: một lỗi, một đoạn code, một cuộc họp họ đã gặp | Assumption (A13) | Bình luận "mình cũng gặp"; KPI-2 |
| AX-3 | Thấy cơ chế chạy, không chỉ nghe kết luận: một mô phỏng hoạt hình cho thấy chuyện gì xảy ra khi đổi một thứ (module vỡ dây chuyền, hai luồng tranh dữ liệu, hàng đợi dài ra) | Assumption (A19); video giải thích tiếng Anh nhiều lượt xem tồn tại, vì sao thắng chưa rõ (SRC-258); AMN-8 AX-6 | Ba chiều (A19): giữ người xem quanh đoạn mô phỏng (KPI-2); hiểu (người xem giải thích lại được nguyên nhân); chuyển giao (áp dụng được vào tình huống khác) |
| AX-4 | Thấy cái giá của lựa chọn: khi nào nguyên lý đúng, khi nào thừa | PRB-5 | Tỷ lệ bình luận phản bác có lý |
| AX-5 | Mang về một câu kiểm tra áp dụng được ngay ở dự án của mình | O4, AC5 | Lượt lưu (KPI-4) |
| AX-6 | Tin người nói: nguồn cho mọi con số, ví dụ code chạy được, không cường điệu về AI | SRC-251, SRC-252 (người làm nghề đòi kiểm chứng) | Tỷ lệ bình luận nghi ngờ |
| AX-7 | Hiểu từng câu dù chỉ biết một ngôn ngữ lập trình; thuật ngữ tiếng Anh giữ nguyên, giải thích bằng tiếng Việt | Assumption; thói quen dùng thuật ngữ tiếng Anh của lập trình viên Việt Nam | Kiểm người xem |
| AX-8 | Một câu hỏi để bình luận hoặc gửi đồng nghiệp | Assumption | KPI-4 |
| AX-9 | Bối cảnh trước lời khuyên: điều kiện, ràng buộc trước, rồi mới kết luận (ví dụ không nói "đừng dùng biến toàn cục" mà hỏi "khi nào trạng thái dùng chung thật sự gây hại") | Bản review owner dán (SRC-264); PRB-5 | Tỷ lệ bình luận phản bác có lý; kiểm biên tập |

### DA-3 Xã hội và văn hóa
**Khán giả chính (D-041):** lập trình viên junior đến trung cấp, khoảng 1–5 năm kinh nghiệm, đang dùng AI trong công việc và muốn giỏi hơn về thiết kế và kiểm chứng phần mềm: họ nhận ra vấn đề trong tình huống mô phỏng mà không cần học lại kiến thức nền, và có lý do áp dụng ngay. **Khán giả phụ:** sinh viên năm cuối ngành CNTT, người tự học đã có nền tảng lập trình, QA, DevOps và các vai trò kỹ thuật liên quan chất lượng và vận hành (Assumption, A13). Tranh luận xã hội gần ngách: "AI thay lập trình viên", "ngành IT ảm đạm" (video 169 nghìn lượt, SRC-250); phần này thuộc chủ đề của AMN-9 (SL-05), AMN-11 chỉ chạm khi nó đổi cách làm phần mềm. Không có chủ đề nhạy cảm văn hóa hay tôn giáo. Điều cần tránh: chê một công ty, công cụ hay người thật (CR-36). **Kết luận:** không có gì loại ngách.

### DA-4 Hành vi trên nền tảng
Trang khảo sát Stack Overflow 2026 ghi 73% dùng trợ lý code và agent hằng ngày; theo bản review owner dán, mẫu số là người đang dùng các công cụ đó (65,9% người trả lời), trợ lý chưa kiểm được mẫu số trên trang (SRC-252, SRC-264). Dù mẫu số nào, chủ đề nằm trong việc người làm nghề làm mỗi ngày. Video kỹ thuật tiếng Việt nhiều lượt xem nhất trong mẫu đều là video dài (SRC-250; công cụ không đếm Shorts riêng). Hành vi lướt, xem hết, theo dõi với video dọc kỹ thuật tiếng Việt: chưa đọc nguồn nào, chưa có số đo → De-risk (A14, KPI-1 đến KPI-3). **Kết luận:** không có gì loại; phần lớn chuyển De-risk; mảng này không nuôi ô nào thành ✅.

### DA-5 Thị trường
- Quy mô: chưa đo. Con số 530.000 của TopDev 2023 là "lực lượng lao động công nghệ, kỹ thuật số làm việc trong khoa học máy tính và các ngành liên quan CNTT", ước tính theo tỷ lệ khoảng 1% lực lượng lao động từ 15 tuổi, **không phải số lập trình viên** (Fact, SRC-261); tuyển sinh ngành CNTT khoảng 50.000–57.000 người mỗi năm là số khác, không cộng thẳng (SRC-261). Dùng khung ba tầng thay cho một con số: TAM (người Việt cần học và hiểu kỹ thuật phần mềm), SAM (nhóm tiếp cận được qua YouTube và video ngắn), SOM (nhóm thật sự xem, theo dõi, tương tác với kênh); SOM chỉ đo được ở De-risk.
- Kiếm tiền: YouTube Partner Program mở cho Việt Nam (SRC-114). RPM của nội dung kỹ thuật tiếng Việt: **Unknown** (dự án chưa có nguồn đo, SRC-12 không có link).
- Các bậc của YouTube (Fact, SRC-263): Partner Program mở rộng (quyên góp của người xem, mua sắm) cần 500 người đăng ký, 3 video công khai hợp lệ trong 90 ngày, và 3.000 giờ xem trong 12 tháng hoặc 3 triệu lượt xem Shorts hợp lệ trong 90 ngày; chia doanh thu quảng cáo cần 1.000 người đăng ký và 4.000 giờ xem công khai hợp lệ trong 12 tháng hoặc 10 triệu lượt xem Shorts công khai hợp lệ trong 90 ngày. Việt Nam được hỗ trợ (SRC-114). Bỏ phép tính "mỗi người xem 19 video" của bản trước: mẫu số sai và lượt xem không phải số người xem.
- **Mô hình kinh doanh (D-041):** không dựa vào quảng cáo Shorts. Đường đáng nghiên cứu: quảng cáo video dài; tài trợ công cụ cho lập trình viên; khóa học, tài liệu kỹ thuật khi đã có uy tín; affiliate sách và công cụ; mẫu kiến trúc, checklist kiểm thử; workshop về lâu dài. Phễu: video ngắn ("Vì sao code của bạn khó kiểm thử") dẫn sang video dài. RPM tiếng Việt giữ Unknown, không đưa vào quyết định Gate 2. Ở Plan so ba kịch bản: chỉ video ngắn; video ngắn cộng video dài; nội dung cộng tài trợ và sản phẩm số.
- **Kết luận:** không loại ngách ở giai đoạn 1 (kiểm chứng khán giả); khả thi kinh doanh chưa đủ dữ liệu (A9, A16), quyết ở Plan.

### DA-6 Nguồn và quyền
Nguyên liệu là kinh nghiệm, lập luận và ví dụ code tự viết; số liệu lấy từ khảo sát và nghiên cứu công khai, chỉ dùng dữ kiện, có ghi nguồn (SRC-251 đến SRC-253). Video số 50: các nguyên lý thiết kế, hệ thống, kiểm thử, quy trình có vẻ là kho lớn, nhưng **chưa đếm** (judgement; danh sách chủ đề trong bản owner dán chưa kiểm). Không cần ảnh hay footage bên thứ ba (khác AMN-8). Hai rủi ro về quyền: (1) kinh nghiệm thật của owner kể thành tình huống dự án có thể đụng thỏa thuận bảo mật hay quyền sở hữu mã của nơi owner làm việc (A17, Q-018); (2) kiểm đúng sai kỹ thuật (R-21). **Kết luận:** không có gì loại ngách; đếm kho chủ đề và trả lời Q-018 trước khi viết kịch bản.

### DA-7 Đối thủ
Mẫu SRC-250 (271 kết quả, 261 video, 16 truy vấn): kênh tiếng Việt lặp lại nhiều nhất là Việt Trí Đạo (20 lần, phỏng vấn thử), Phạm Huy Hoàng (12 lần, nghề và kiến thức tổng quát), TechCraft Official (11), Ngồi Ngẫm Code (7), Dũng Lại Lập Trình (5, AI). Kênh tiếng Anh xuất hiện trong kết quả tiếng Việt ở chủ đề system design, dependency injection, unit test (KodeKloud, Philipp Lackner, Andy Sterkowitz). Góc SL-02 (phỏng vấn) đã có người làm đều; góc SL-04 chưa thấy kênh tiếng Việt chuyên. Số người theo dõi từng kênh và tài khoản TikTok: chưa đo (giới hạn bản mỏng). Kiểu hoạt hình giải thích khái niệm phần mềm có kênh tiếng Anh mạnh: CodeAesthetic (dependency injection 1,17 triệu lượt), Core Dumped (race condition 166 nghìn, 1 năm), ArjanCodes; hoạt hình tư duy hệ thống chung đến 683 nghìn lượt (SRC-258). Truy vấn "why companies still need software engineers AI" trả về video về nghề và AI nói chung (1,97 triệu, The Infographics Show; 1,04 triệu, bài nói TEDx), không phải video giải thích; đó là nhu cầu của AMN-9 (SRC-258). Ở tiếng Việt có video giải thích khái niệm nhưng nhỏ; có kênh nào làm hoạt hình không thì chưa đo (SRC-257); Manim được dùng cho toán, vật lý (Vật Lý Chill). **Kết luận:** không loại; tránh cạnh tranh trực diện ở phỏng vấn thử; ở tiếng Anh giải thích khái niệm đã đông, ở tiếng Việt video còn nhỏ.

### DA-8 Chính sách và rủi ro
YouTube không kiếm tiền cho nội dung "inauthentic", sản xuất hàng loạt hoặc lặp khuôn (SRC-228); chính sách nhắm vào nội dung sản xuất hàng loạt, lặp lại, thiếu giá trị khác biệt, bất kể công nghệ làm ra; không cấm giọng AI hay một kiểu trình bày nhất quán. Điều cần tránh: chỉ đổi thuật ngữ rồi lặp lại cùng một video, đọc lại định nghĩa từ nguồn khác, hoạt hình cùng khuôn mà không có lập luận mới. Mỗi video có tình huống, lập luận và ví dụ riêng thì có cơ sở tốt hơn, nhưng không bảo đảm trước kết quả xét duyệt (R-17, A18). Không có nội dung dành cho trẻ em, không bạo lực. Rủi ro riêng: nói sai về một công cụ hay công ty (R-21), lời khuyên kỹ thuật sai gây hại cho người áp dụng. Nhãn AI: như dự án (Q-009, SRC-192). **Kết luận:** không loại; R-17 áp như mọi ngách.

### DA-9 Sản xuất và chi phí
Giọng: ElevenLabs Eleven v4 có tiếng Việt (Fact, SRC-254), nhưng chưa kiểm gói đã mua (D-006) có Eleven v4 không, và chưa nghe giọng tiếng Việt đọc thuật ngữ tiếng Anh ("dependency injection", "unit test"); kiểm bằng một đoạn mẫu 30 giây ở De-risk trước video thử (AX-7). Hình: hoạt hình mô phỏng (SL-06, SL-07), sơ đồ, đoạn code, trước và sau, không cần tư liệu ngoài. Công cụ: một phương án là Manim (thư viện Python làm hoạt hình toán học, giấy phép MIT, Fact, SRC-259); việc nó hợp với mô phỏng phần mềm là nhận định, chưa thử; chọn và thêm công cụ là việc của owner (C7), các phương án ở §7. Hoạt hình mô phỏng tốn công hơn sơ đồ tĩnh; dùng lại một bộ thành phần (module, luồng, hàng đợi, vòng phản hồi) giữa các video để giảm giờ làm; ước tính (không phải số đo) cho video sơ đồ tĩnh: 60–90 giây khoảng 3–5 giờ, phần lớn ở kịch bản và kiểm đúng sai kỹ thuật; hoạt hình mô phỏng chưa ước tính được. Đo ở De-risk (A15, KPI-7). **Kết luận:** không loại.

### DA-10 Hệ thống và phản chứng
- **Ba câu hỏi bác bỏ:** (1) Video số 50: kho nguyên lý có vẻ lớn nhưng chưa đếm (DA-6, CR-23). (2) Nhờn sau 3 video: có nguy cơ nếu mọi video là "hiểu lầm về AI" → đổi dạng giữa hiểu lầm, tình huống dự án, trước và sau (R-22). (3) Biến bị bỏ sót có thể giết ngách: quy mô khán giả tiếng Việt và RPM (DA-5); uy tín người nói khi không lộ mặt (PRB-4).
- **Vòng phản hồi:** uy tín tăng theo số video đúng và hữu ích → người làm nghề chia sẻ cho đồng nghiệp → thêm người xem (vòng tăng cường, có độ trễ dài); một lỗi kỹ thuật bị phát hiện công khai làm vòng này chạy ngược (R-21).
- **Ba bẫy hệ thống:** đứt nguồn (không); nhờn cảm xúc (có, R-22); mất lợi thế bất đối xứng (có nếu owner không có góc người trong cuộc, Q-018).
- **TR-1 đến TR-5** ([Failure-Traps](../../../Project-Management/Initiation-phase/Discover/Frameworks/Failure-Traps.md)): khuôn lặp (R-17), giờ làm (R-18), không ra tiền dù có khán giả (R-12, R-13, A16) là ba bẫy áp vào ngách; cách phòng ghi ở §6a2.

## 5. Chấm theo Niche-Criteria
| Lớp | Tiêu chí | Mức | Mảng | Bằng chứng |
| :--- | :--- | :-: | :--- | :--- |
| 0 | CR-36 An toàn chính sách | 🟡 | DA-8 | An toàn nội dung: không có nhóm nội dung bị hạn chế (SRC-228). Rủi ro nguyên bản (tách riêng): mỗi video phải có lập luận riêng (R-17, A18) |
| 0 | CR-35 Hình không cần dữ liệu khó | 🟡 | DA-9 | Sơ đồ và code tự làm, không cần dữ liệu ngoài (judgement); chi phí hình CR-22 chưa đo |
| 0 | CR-40 Remake, không copy | ✅ | DA-6 | Nội dung tự viết hoàn toàn; nhưng khác định nghĩa "kể lại câu chuyện" của Clarify (xem §6, C1) |
| 0 | CR-42 Trọn trong một video ngắn | 🟡 | DA-1 | Một vấn đề, một nguyên lý mỗi video (judgement); chưa có video thử chứng minh một cơ chế kể trọn trong 1–3 phút |
| 0 | CR-41 Owner kiểm chứng được nguồn | ✅ | DA-6 | Nguồn tiếng Anh, tiếng Việt (SRC-251 đến SRC-255) |
| 1 | CR-31 Chủ đề còn trống | 🟡 | DA-1, DA-7 | Khoảng trống ngôn ngữ trong nhóm video nhiều lượt xem (video tiếng Việt về khái niệm có nhưng nhỏ, SRC-257); khoảng trống hình thức chưa đo; SL-01 đã có video dài (SRC-250). Mẫu một ngày, trang đầu, chưa có Shorts, TikTok |
| 1 | CR-33 Lợi thế khó sao chép | 🟡 | DA-1, DA-9 | Kinh nghiệm phần mềm nhúng của owner (D-041): trừu tượng phần cứng, RTOS, kiểm thử không cần phần cứng là nguồn ví dụ thật; hoạt hình mô phỏng sao chép được (SRC-258); chờ video thử |
| 1 | CR-30 Chạm nhu cầu có nguồn | 🟡 | DA-2 | ND-2, ND-5; SRC-252: bằng chứng toàn cầu, chưa có dữ liệu riêng Việt Nam |
| 1 | CR-43 Câu mở giây đầu | 🟡 | DA-2 | Có chất liệu cho câu mở (SRC-253, SRC-262); chưa chứng minh giữ người xem (KPI-1) |
| 1 | CR-32 Nhu cầu kế bên trên 100.000 lượt | 🟡 | DA-7 | SRC-250, video về nghề lập trình: 369 nghìn ("Nếu học Lập Trình lại…", 4 năm), 307 nghìn (lập trình viên và AI, 3 tháng), 169 nghìn (ngành IT 2026, 9 tháng); video 515 nghìn và 356 nghìn là AI nói chung, không tính. Video về nghề không trực tiếp chứng minh nhu cầu tư duy kỹ sư |
| 2 | CR-23 Kho nguồn | 🟡 | DA-6 | Chưa đếm có nguồn; judgement là kho lớn |
| 2 | CR-34 Quyền của nguồn | ✅ | DA-6 | Chỉ dùng dữ kiện, có nguồn |
| 2 | CR-38 Doanh thu | ❔ | DA-5 | RPM tiếng Việt chưa có nguồn đo |
| 2 | CR-39 Lâu bền | 🟡 | DA-1, DA-10 | Nguyên lý và câu hỏi phỏng vấn bền; chủ đề công cụ AI cũ nhanh (judgement) |
| 2 | CR-37 Một người, giọng AI | 🟡 | DA-9, DA-2 | Eleven v4 có tiếng Việt (SRC-254); uy tín khi không lộ mặt chưa đo (A14) |
| 2 | CR-22 Chi phí hình | ❔ | DA-9 | Hoạt hình mô phỏng chưa làm thử; đo bằng một đoạn mô phỏng 2 phút ở De-risk (A15) |
| 2 | CR-44 Nhịp đăng loạt thử | 🟡 | DA-9 | Kho chưa đếm; giờ làm phụ thuộc kiểm đúng sai kỹ thuật (A15) |
| 2 | CR-24 Khoảng trống tiếng Anh theo mẫu | — | — | Không áp: ngách nhắm tiếng Việt trước; khoảng trống tiếng Việt đo ở CR-31 |

## 6. Đối chiếu Clarify
| Mã Clarify | Với ngách này | Trạng thái |
| :--- | :--- | :--- |
| P1 | Có đường kiếm tiền ngoài quảng cáo (tài trợ công cụ, khóa học) nhưng quảng cáo tiếng Việt chưa rõ (DA-5) | TODO → Plan phase |
| P2 | Gỡ phần ngách, khán giả và ngôn ngữ của loạt thử (tiếng Việt, D-041) | Đã trả lời (D-041) |
| P3 | Như mọi ngách | TODO → De-risk phase |
| P4 | Mỗi video có một câu kiểm tra áp dụng được (AX-5) | Đã trả lời |
| P5 | Video ngắn kiểm chứng sớm được | Đã trả lời |
| O1 | Ngưỡng Shorts khó với khán giả nhỏ (R-13, A16) | TODO → Plan phase |
| O2 | Giờ làm phụ thuộc kiểm đúng sai kỹ thuật (A15) | TODO → De-risk phase |
| O3 | Số đo tìm kiếm có ở đây (SRC-250) | Đã trả lời một phần |
| O4 | Bài học là bản chất của ngách | Đã trả lời |
| O5 | Đo bằng KPI-1 đến KPI-7 | TODO → De-risk phase |
| DL1 | Một kênh riêng cho AMN-11 (D-041); tạo tài khoản cần owner duyệt từng lần | Đã quyết; tạo kênh → De-risk phase |
| DL2 | Quy trình dùng lại công cụ dựng của dự án | TODO → De-risk phase |
| DL3, DL4 | Như mọi ngách | TODO → De-risk phase |
| G1 | AMN-11 qua Gate 2 vào De-risk có điều kiện | Đã quyết (D-041) |
| G2 | Loạt thử của AMN-11: lời đọc tiếng Việt, thuật ngữ tiếng Anh giữ nguyên, giải thích bằng tiếng Việt; không song ngữ trong loạt thử (D-041); Eleven v4 có tiếng Việt (SRC-254) | Đã quyết cho AMN-11 (D-041) |
| G3 | Video dọc 1–3 phút cho giai đoạn 1; video dài hợp với chủ đề hơn (DA-5) | Đã trả lời; video dài → Plan phase |
| G4 | Giọng sẵn có; hình là hoạt hình mô phỏng, cần chọn công cụ (Manim hay phương án khác, §7) | Kiểm thử kỹ thuật được phép trước khi chọn (D-041) → De-risk phase |
| G5 | Nguồn: kinh nghiệm owner, khảo sát, nghiên cứu công khai | Đã trả lời |
| G6 | Tài trợ và khóa học hợp ngách hơn quảng cáo | TODO → Plan phase |
| G7, G8, G9 | Như mọi ngách; TikTok, Facebook chưa đo | TODO → De-risk phase |
| C1 | Thêm ngoại lệ bài giải thích kỹ thuật dựa trên khái niệm (D-041, Clarify 2.9) | Đã quyết |
| C2 | Không cần chi thêm nếu dùng giọng đã mua | Đã trả lời |
| C3 | Ước tính 3–5 giờ mỗi video (chưa đo) | TODO → De-risk phase |
| C4 | Không đổi | — |
| C5 | R-17 áp (giọng AI, sơ đồ theo mẫu) | TODO → De-risk phase |
| C6 | Không đổi | — |
| C7 | Gate 2, ngôn ngữ, kênh riêng đã duyệt (D-041); tạo tài khoản, đăng bài, chọn công cụ vẫn cần owner từng lần | Đã trả lời một phần; còn lại → De-risk phase |
| C8 | YouTube Partner Program mở cho Việt Nam (SRC-114) | Đã trả lời |
| A4 | Ít liên quan: nguồn tiếng Anh, tiếng Việt | Không áp |
| A6 | Làm mạnh: người làm nghề muốn áp dụng | Đã trả lời một phần |
| A8 | Như mọi ngách | TODO → De-risk phase |
| A9 | Làm yếu: khán giả nhỏ (A16) | TODO → De-risk phase |
| AC1 | Khó hơn qua Shorts (R-13); đo ở Plan | TODO → Plan phase |
| AC3, AC5, AC6 | Như mọi ngách; AC5 hợp ngách | TODO → De-risk phase |
| AC4 | G1, G2 cho AMN-11 đã quyết bằng D-041; G4 (công cụ) quyết sau kiểm thử EPIC-008B | TODO → De-risk phase |
| R | R-20 đến R-24 mới (§6a2); R-12, R-13, R-17, R-18 áp | Đã ghi ở Approach §7 |

## 6a. Giả định rủi ro nhất (vào sổ giả định)
| A | Giả định | Kiểm bằng (spike S hoặc KPI) |
| :--- | :--- | :--- |
| A13 | (AMN-11) Video về hiểu lầm khi dùng AI và nguyên lý thiết kế giữ được người xem Việt Nam làm phần mềm, không chỉ người tò mò về AI | KPI-1, KPI-2 của loạt thử; tỷ lệ bình luận có tình huống nghề |
| A14 | (AMN-11) Người làm phần mềm tin và theo dõi một kênh giọng AI, không lộ mặt, khi mọi con số có nguồn và code chạy được | KPI-3; tỷ lệ bình luận nghi ngờ |
| A15 | (AMN-11) Một video 60–90 giây (kịch bản, kiểm đúng sai kỹ thuật, sơ đồ, giọng) làm được trong e.g. 4 giờ | KPI-7 ở video thử đầu tiên |
| A16 | (AMN-11) Kênh có đường tiền đủ cho owner: video dài, tài trợ hoặc sản phẩm số, không dựa vào quảng cáo Shorts (bậc YouTube ở SRC-263). Mối nối video ngắn với tiền của mọi ngách là A9 | Ba kịch bản ở Plan; KPI-8 (R-13, R-20) |
| A17 | (AMN-11) Kinh nghiệm thật của owner và ví dụ code kể công khai được mà không vi phạm thỏa thuận bảo mật hay quyền sở hữu mã của nơi owner làm việc (nguồn và quyền) | Q-018; owner xác nhận trước kịch bản đầu tiên; ví dụ code viết mới, không lấy từ dự án thật |
| A18 | (AMN-11) Video giọng AI tiếng Việt với sơ đồ và code theo một kiểu trình bày được YouTube coi là nội dung nguyên bản, không phải "inauthentic content" (chính sách) | Xét duyệt Partner Program; C5 b, c; R-17, SRC-228 |
| A19 | (AMN-11) Hoạt hình mô phỏng cơ chế giúp người xem ở lại, hiểu nguyên nhân và kết quả, và áp dụng được vào tình huống khác, hơn sơ đồ tĩnh (hoạt hình đẹp hơn chưa chắc hiểu hơn) | Ba chiều: giữ người xem quanh đoạn mô phỏng (KPI-2); hiểu (câu hỏi kiểm tra hoặc bình luận giải thích lại đúng); chuyển giao (áp dụng sang ví dụ khác) |

## 6a2. Rủi ro (ghi ở Approach §7)
| R | Rủi ro của ngách | Cách xử lý |
| :--- | :--- | :--- |
| R-20 | (AMN-11) Nếu kênh dựa vào doanh thu quảng cáo Shorts (10 triệu lượt xem Shorts hợp lệ trong 90 ngày, SRC-263) trong khi quy mô khán giả chưa đo (530.000 là lực lượng lao động công nghệ và CNTT ước tính, SRC-261), kênh qua kiểm chứng vẫn không ra tiền | Không dựa vào quảng cáo Shorts; ba kịch bản kinh doanh ở Plan |
| R-21 | (AMN-11) Nếu một video nói sai về kỹ thuật hay về một công cụ, người làm nghề bác công khai và uy tín kênh giảm | Mỗi khẳng định có nguồn hoặc code chạy được; kiểm độc lập dữ kiện như AMN-8 (D-035); không chê công cụ hay người thật |
| R-22 | (AMN-11) Nếu mọi video mở bằng "AI làm sai", người xem nhận ra khuôn và nhờn; chủ đề cũ theo công cụ | Bốn loại câu mở luân phiên (SL-04); bài học là nguyên lý bền |
| R-23 | (AMN-11) Nếu người xem kỹ thuật không tin giọng AI không lộ mặt, kênh có lượt xem nhưng không có người theo dõi (KPI-3) | Hệ thống niềm tin (CH-5): code chạy được công khai, nguồn, ghi giả định mô hình, sửa lỗi công khai, giới thiệu nền tảng kỹ thuật của người làm. Không bỏ ngách chỉ vì một kiểu giọng: ngưỡng KPI và tiêu chí dừng đặt ở EPIC-008A trước video đầu; ít nhất một vòng chỉnh sau loạt thử đầu trước khi quyết dừng, trừ lỗi nghiêm trọng về dữ kiện, chính sách hoặc sản xuất |
| R-24 | (AMN-11) Nếu một mô hình hệ thống (SL-07) dùng tham số tự đặt mà người xem hiểu là dự báo hay số đo, video gây hiểu lầm và mất uy tín; nặng hơn khi cả luận điểm của video dựa vào mô hình (cộng dồn với R-21) | Mô hình chỉ minh họa cơ chế, không làm bằng chứng cho luận điểm; luận điểm phải có nguồn riêng; ghi rõ "mô hình minh họa", hiện giả định trên hình; tham số lấy từ nguồn khi có; kiểm dữ kiện như mọi kịch bản |
| R-25 | (AMN-11) Nếu hoạt hình làm người xem hiểu một mô hình đơn giản là sự thật phổ quát (đơn giản hóa quá mức) | Hiện giả định và giới hạn; phân biệt mô hình với thực tế; bảng khái niệm cần cẩn thận (CH-4) |
| R-26 | (AMN-11) Nếu nội dung đúng nhưng người xem không có lý do tin người nói (khoảng trống uy tín) | Code công khai, nguồn, hồ sơ kỹ thuật, sửa lỗi công khai (CH-5) |
| R-27 | (AMN-11) Nếu kênh liên tục nói AI sai, nó bị nhìn là kênh chống AI | Luôn nêu cả lợi ích, giới hạn, điều kiện dùng; có video AI làm tốt, có video lỗi nằm ở cách kỹ sư thiết kế quy trình (CH-3) |

## 6b. Discover findings (AMN-11 DS)
| ID | Phát hiện | Ảnh hưởng (mã P, O, AC, C, G, A, R) | Chứng minh bằng |
| :--- | :--- | :--- | :--- |
| DS-1 | Video tiếng Việt về thiết kế, kiến trúc phần lớn đã cũ; góc "dùng AI sai cách" đã có video dài (đến 307 nghìn lượt); góc dạy nguyên lý qua video ngắn chưa đo | G1, CR-31, CR-32 | SRC-250 |
| DS-2 | Có số đo chính thức cho khoảng cách giữa cảm nhận và thực tế khi dùng AI để làm phần mềm | O4, A13, AX-1 | SRC-253, SRC-251, SRC-252 |
| DS-3 | Quy mô khán giả Việt Nam chưa đo; con số 530.000 là lực lượng lao động công nghệ và CNTT ước tính, không phải số lập trình viên; quảng cáo Shorts không nên là cơ sở doanh thu | O1, A9, A16, R-13, R-20 | SRC-261, SRC-263 |
| DS-4 | Eleven v4 đọc được tiếng Việt: đổi ngôn ngữ không cần công cụ mới | G2, G4, C2 | SRC-254 |
| DS-5 | Nội dung không cần tư liệu bên thứ ba, nhưng khác câu chữ C1 (câu chuyện kể lại); kinh nghiệm thật của owner có thể vướng thỏa thuận bảo mật (A17) | C1, CR-40, A17 | Clarify C1 |
| DS-6 | Người Việt tìm khái niệm phần mềm thì gặp video tiếng Anh, Ấn Độ nhiều lượt xem; video tiếng Việt có nhưng nhỏ (phần lớn dưới 20 nghìn lượt); video giải thích tiếng Anh nhiều lượt xem tồn tại, vì sao thắng chưa rõ | G1, G2, G4, CR-31, CR-33, A19 | SRC-257, SRC-258 |
| DS-7 | METR 2026 không lặp lại kết quả "chậm hơn 19%": có dấu hiệu tăng tốc nhưng dữ liệu không đủ tin cậy | A13, R-21, AX-1 | SRC-262 |

## 7. Bước tiếp
De-risk theo sáu bước, epic [EPIC-008](../../../../Tasks/epics/EPIC-008_derisk-software-engineering-thinking/README.md): (1) xác nhận biên tập và ngưỡng KPI, tiêu chí dừng; (2) kiểm thử kỹ thuật hoạt hình (race condition trước); (3) kiểm thử giọng tiếng Việt và niềm tin với 5–10 người làm kỹ thuật; (4) ba video thử: race condition, AI và nút thắt kiểm chứng, logic nghiệp vụ và GPIO; (5) đọc khán giả theo tín hiệu thất bại; (6) quyết định mở rộng, thu hẹp, đổi định dạng hay dừng. Chỉ mở rộng hệ thống sản xuất sau khi có tín hiệu đủ tốt về khán giả, giá trị học và kinh tế sản xuất.

## 8. Kiểm độc lập
| Lần | Ai | Kết quả | Đã sửa |
| :--- | :--- | :--- | :--- |
| 1 (2026-11-10, bản 0.1) | Trợ lý độc lập, không viết bản này; mở SRC-250 đến SRC-255 để kiểm từng số | 5 lỗi chặn: CR-32 dẫn video AI nói chung; CR-31 ✅ dựa trên nhận định vắng mặt từ mẫu nhỏ; CR-23 ✅ không có số đếm; CR-35, CR-36 ✅ quá tay; thiếu giả định về quyền (thỏa thuận bảo mật) và chính sách. 8 góp ý nhỏ (số video, giới hạn của METR, chất lượng giọng tiếng Việt, góc phỏng vấn bị gạt nhanh, ranh giới với AMN-9, KPI-3 là tiêu chí bỏ ngách, phép tính khán giả, DA-4 không có nguồn). Mọi con số khác khớp bản lưu | Bản 0.2: CR-31, CR-23, CR-35, CR-36 thành 🟡; CR-32 dẫn video về nghề; A17, A18 thêm; A16 tách hai ngưỡng; SL-02 giữ làm dạng video; SL-05 ghi ranh giới với AMN-9; phép tính ở DA-5; giới hạn của METR ở At a glance. Không đổi: con số 369 nghìn (người kiểm cho là không có; có trong bản lưu: 368.974 lượt, "Nếu học Lập Trình lại từ đâu…") |
| 2 (2026-11-10, bản 0.3) | Cùng trợ lý độc lập, kiểm phần thêm (SL-06, SL-07) với SRC-257 đến SRC-259 | 4 lỗi chặn: nói "không có video tiếng Việt" trong khi có (nhỏ); CR-31 nâng ✅ không đúng định nghĩa (đó là khoảng trống ngôn ngữ, hình thức chưa đo); "chưa ai làm" ở CR-33 chưa kiểm; "hoạt hình đã chứng minh" là suy luận lẫn biến (cỡ kênh, tuổi video, câu truy vấn có chữ "animation"). 6 góp ý nhỏ (thử Manim cần owner cho phép; ranh giới AMN-9 cho câu "vì sao vẫn cần lập trình viên"; cơ chế hàng đợi là giả định; số 272; truy vấn "tư duy hệ thống" nghiêng kỹ năng sống; ước tính giờ chỉ cho sơ đồ tĩnh) | Bản 0.4: sửa cả bốn lỗi chặn và sáu góp ý; CR-31 về 🟡 |
| 3 (2026-11-10, bản 0.4) | Bản review bên ngoài owner dán vào chat (SRC-264); trợ lý kiểm các dữ kiện mới trên trang gốc: TopDev 2023 trang "outsourcing destination" (SRC-261), METR 2026 (SRC-262), các bậc YPP (SRC-263) đều khớp; mẫu số 73% của Stack Overflow chưa kiểm được | 8,3/10; PASS vào De-risk có điều kiện; 14 chỉnh sửa FIX-01 đến FIX-14 | Bản 0.5: FIX-01 (530.000), FIX-02, FIX-04 (METR 2026), FIX-03 (mẫu số 73%, ghi thận trọng), FIX-05 (bậc YPP), FIX-06 (Q-018), FIX-07 (G2), FIX-08 (C1), FIX-09 (ranh giới AMN-9, CH-6), FIX-10 (R-25 đến R-27), FIX-11 (đặc tả mô hình, CH-4), FIX-12 (ngưỡng KPI, tiêu chí dừng → EPIC-008A), FIX-13 (A19 ba chiều), FIX-14 (chi phí lần đầu và biên → EPIC-008B); chấm lại CR-30, CR-32, CR-42, CR-43 thành 🟡. Kiểm độc lập bằng trợ lý tạm dừng (D-041) |
