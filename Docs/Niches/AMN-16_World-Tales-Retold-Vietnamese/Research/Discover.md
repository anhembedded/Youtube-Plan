# Discover — AMN-16 World Tales Retold in Vietnamese (epic theo dõi: EPIC-048)

| Field | Value |
| :--- | :--- |
| Version | 0.1 (2026-12-15) |
| Độ dày | Mỏng ([D-015](../../../Decisions/D-015_operating-system-thin-discover-independent-review.md)) |
| Time-box | Tối đa một ngày làm việc của trợ lý, đặt trước khi bắt đầu |
| Status | Đang làm: U-1 đã đo, U-2 đến U-4 và DA còn lại chưa làm |
| Inputs | [PRO-022](../../../../Tasks/proposal/PRO-022.md), [Sàng lọc §2.6](../../../Project-Management/Initiation-phase/Discover/Research/Niche-Screening-2026-11.md), [Niche-Criteria](../../../Project-Management/Initiation-phase/Discover/Frameworks/Niche-Criteria.md), đo [SRC-558](../../../Evidence/SRC-558.tsv) ngày 2026-12-15 |
| Next step | [EPIC-048A](../../../../Tasks/epics/EPIC-048_discover-world-tales-vietnamese/incomplete/EPIC-048A_research-areas.md): U-2 (RPM), U-3 (nhãn trẻ em), U-4 (nguồn miền công cộng) |

**Câu hỏi nghiên cứu:** *Truyện cổ và thần thoại thế giới kể lại bằng tiếng Việt cho người lớn, ở định dạng của Chiến lược kiểm chứng, có chỗ đứng không?*

## At a glance
| | |
| :--- | :--- |
| Kết quả | Chưa kết luận. Đã đo U-1 đến U-4; còn các mảng định vị, tâm lý, sản xuất và phản chứng |
| Mạnh nhất | Nguồn tư liệu ở miền công cộng và câu chuyện Aladdin có nguồn (DA-6); góc "nguồn gốc, so sánh các bản" chưa có video nào trong 20 kết quả đầu của truy vấn Aladdin (DA-7) |
| Rủi ro lớn nhất | RPM khán giả Việt chỉ khoảng $0,136 mỗi 1.000 lượt xem (DA-5); nhãn "made for kids" không có ô "người lớn" (DA-8); đông kênh và các kênh mới làm "truyện ngủ" có lượt thấp (DA-7) |
| Chuyển De-risk | Chưa liệt kê |
| Giới hạn | Truy vấn dùng trang tìm kiếm ngôn ngữ và vùng `en/US` của công cụ, không phải `vi/VN`, nên xếp hạng có thể lệch với người xem ở Việt Nam. 20 kết quả đầu mỗi truy vấn là mẫu, không phải toàn bộ. Truy vấn "truyện cổ tích thế giới cho người lớn nghe ngủ" trả về 0 kết quả nên không có dữ liệu |

## 1. Context
Owner đề xuất ngách ngày 2026-12-15; duyệt phương án B của [PRO-022](../../../../Tasks/proposal/PRO-022.md) ([D-220](../../../Decisions/D-220_accept-pro022-amn16-world-tales-vietnamese.md)) và cho mở Discover theo ngoại lệ tạm thời của trần ngách ([D-221](../../../Decisions/D-221_amn16-discover-only-cap-exception.md)).

## 2. Problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Chưa biết khán giả Việt có đủ RPM nuôi kênh không | Khán giả Việt thường có RPM thấp (Assumption, chưa kiểm) | DA-5 |
| PRB-2 | Cổ tích dễ bị gắn nhãn "made for kids" | Nội dung và nhân vật nhắm trẻ em (SRC-86) | DA-8 |
| PRB-3 | Đông kênh, định dạng "truyện ngủ" chưa chứng minh được lượt xem | §4 DA-7 | DA-7 |

## 3. Solution landscape (góc của ngách)
| ID | Góc | Ghi chú |
| :--- | :--- | :--- |
| SL-01 | Nguồn gốc và so sánh các bản của một truyện (Aladdin không có trong bản gốc) | Khoảng trống ở DA-7; cần xác minh bằng nguồn học thuật ở U-4 |
| SL-02 | Truyện ngủ giọng chậm theo từng truyện | Đông, các kênh mới có lượt thấp |
| SL-03 | Thần thoại kể kèm bối cảnh lịch sử | Chưa đo |

## 4. Evidence areas
### DA-1 Định vị và góc
Khán giả là người trưởng thành, không nhắm trẻ em và không phải nội dung 18+ ([D-222](../../../Decisions/D-222_amn16-adult-audience.md)). Các dấu hiệu định vị cho người lớn là giả thuyết, kiểm ở U-3 (`DA-8`) và De-risk. Phần còn lại chưa làm.
### DA-2 Tâm lý khán giả
Chưa làm.
### DA-3 Xã hội và văn hóa
Chưa làm.
### DA-4 Hành vi trên nền tảng
Chưa làm (U-3 sẽ phủ chính sách trẻ em).
### DA-5 Thị trường
**Fact ([SRC-558](../../../Evidence/SRC-558.tsv), 2026-12-15, 11 truy vấn có kết quả, 20 kết quả đầu mỗi truy vấn, 213 video có số lượt xem):** trung vị 36.733 lượt, 79 video từ 100.000 lượt, 39 video dưới 1.000 lượt.

| Truy vấn | Video | Trung vị lượt | ≥ 100.000 | < 1.000 | Kênh |
| :--- | :-: | :-: | :-: | :-: | :-: |
| nghìn lẻ một đêm kể chuyện | 19 | 18.891 | 4 | 4 | 14 |
| truyện nghìn lẻ một đêm nghe trước khi ngủ | 20 | 38.409 | 6 | 4 | 15 |
| Aladdin nguồn gốc nghìn lẻ một đêm | 20 | 22.304 | 7 | 3 | 18 |
| Sinbad nhà hàng hải nghìn lẻ một đêm | 18 | 18.891 | 5 | 2 | 13 |
| thần thoại Hy Lạp kể chuyện | 20 | 76.285 | 8 | 2 | 13 |
| thần thoại Hy Lạp nghe trước khi ngủ | 20 | 2.993 | 4 | 8 | 12 |
| thần thoại Bắc Âu kể chuyện | 20 | 44.463 | 9 | 6 | 14 |
| thần thoại Ai Cập kể chuyện | 18 | 214.624 | 12 | 1 | 15 |
| chuyện cổ tích kể đêm khuya | 20 | 608.223 | 19 | 0 | 15 |
| Mỵ Châu Trọng Thủy kể chuyện | 20 | 12.745 | 4 | 3 | 17 |
| Chử Đồng Tử Tiên Dung kể chuyện | 20 | 2.445 | 1 | 6 | 19 |

- **Fact:** truy vấn "chuyện cổ tích kể đêm khuya" có trung vị 608.223 nhưng hai kết quả lớn nhất là hoạt hình thiếu nhi ("Kids Planet Vietnamese", 18,6 triệu và 8 triệu lượt) và nhiều kết quả là truyện tâm sự đời sống. Đây là cầu của khán giả thiếu nhi và tâm sự, không phải của khán giả người lớn nghe truyện cổ, nên **không dùng làm bằng chứng nhu cầu của AMN-16** (Judgment).
- **Fact:** truy vấn thần thoại Ai Cập có kết quả lớn nhất là một phim tài liệu về kim tự tháp (3,97 triệu lượt), không phải truyện thần thoại; trung vị cao một phần do kết quả lẫn.
- **Fact:** truyền thuyết Việt cho trung vị thấp trong các truy vấn này (Chử Đồng Tử 2.445; Mỵ Châu 12.745). **Open question:** [Sàng lọc §2.6](../../../Project-Management/Initiation-phase/Discover/Research/Niche-Screening-2026-11.md) đo trung vị 99.966 cho truy vấn tiếng Việt rộng hơn; hai phép đo dùng truy vấn khác nhau nên chưa so sánh trực tiếp được.
**Doanh thu theo khán giả (U-2, đọc 2026-12-15):**
- **Fact ([SRC-571](../../../Evidence/SRC-571.txt), Dynamoi):** RPM của người xem Việt Nam là **$0,136 mỗi 1.000 lượt xem** (kỳ 2025-12-12 đến 2026-12-11), thấp hơn 86% so với trung bình mọi thị trường $0,99; xếp hạng 69 trên 82 thị trường có số liệu. Mỗi 100 lượt xem Việt Nam có 21 lượt phát quảng cáo, so với 65 trung bình thế giới. Giá quảng cáo $1,12 mỗi 1.000 lượt phát, so với $2,54. Nguồn ghi rõ số này đo trên các kênh kết nối với Dynamoi, **không phải mức của cả nước**.
- **Fact (SRC-572, YouTube Help):** RPM là doanh thu sau khi YouTube chia phần, trên 1.000 lượt xem, gồm quảng cáo, hội viên kênh, Premium, Super Chat; luôn thấp hơn CPM.
- **Fact ([SRC-573](../../../Evidence/SRC-573.txt), Dynamoi):** RPM của người xem Mỹ là $4,08, cao hơn 4,1 lần trung bình, hạng 5 trên 82.
- **Phép tính đơn giản (Assumption, dùng $0,136 làm mức tham chiếu):** 735.000 lượt xem mỗi tháng cho khoảng $100 mỗi tháng, và 3,7 triệu lượt cho khoảng $500. Trung vị lượt xem trong mẫu SRC-558 là 36.733 mỗi video (không phải mỗi tháng của kênh).
- **Giới hạn:** nguồn là một nhà cung cấp dịch vụ cho kênh nhạc, mẫu kênh của họ có thể lệch về nhạc (Assumption). Mọi nguồn khác đã tìm là ước tính của bên thứ ba, khoảng $0,10 đến $0,50 (không dùng làm Fact). Số chính xác chỉ có ở YouTube Studio của kênh thật, nên là phép đo De-risk. Video dài kể chuyện có thể có RPM khác mức trung bình; chưa có số.
- **Judgment:** doanh thu từ khán giả Việt rất thấp; ngách chỉ có ý nghĩa tài chính nếu có lượng xem lớn hoặc có thêm khán giả nói tiếng Anh. Hướng "truyện cổ lồng tiếng Anh" (D-220) có lý do tài chính, nhưng RPM của khán giả tiếng Anh cho nội dung này chưa đo.

### DA-6 Nguồn và quyền
**Nguyên tắc "kể lại, không sao chép" của dự án:** nguồn chỉ là ý tưởng; lời kể và kịch bản là mới, không dùng lại văn bản, hình, giọng hay nhạc của nguồn. Vì vậy câu hỏi quyền chia hai: (a) văn bản gốc và bản dịch cổ mà ta *đọc để làm tư liệu* có hết hạn bản quyền không, (b) hình minh họa dùng trong video.

**Bảng nguồn tư liệu (U-4, đọc ngày 2026-12-15; các trang bách khoa là nguồn thứ cấp):**

| Nhóm | Văn bản gốc, bản đọc | Người, năm | Bằng chứng đã đọc | Tình trạng quyền |
| :--- | :--- | :--- | :--- | :--- |
| *Nghìn lẻ một đêm* (Aladdin, Ali Baba, Sinbad) | *Les Mille et Une Nuits*, Antoine Galland | Galland mất 1715-02-17 ([SRC-564](../../../Evidence/SRC-564.txt)); các tập in từ đầu thế kỷ 18 ([SRC-563](../../../Evidence/SRC-563.txt)) | SRC-563, SRC-564 | Tác giả mất hơn 300 năm; văn bản Pháp ngữ gốc ở miền công cộng (Judgment, theo ngày mất). **TODO:** chọn một bản số hóa cụ thể (Gallica hoặc Gutenberg) và ghi giấy phép của bản số hóa |
| *Nghìn lẻ một đêm* | *The Thousand and One Nights*, Edward William Lane | Lane mất 1876-08-10; in nhiều kỳ 1838 đến 1840, ba tập 1840 ([SRC-565](../../../Evidence/SRC-565.txt)) | SRC-565 | Người dịch mất hơn 140 năm; ở miền công cộng (Judgment) |
| *Nghìn lẻ một đêm* | *The Book of the Thousand Nights and a Night*, Richard Francis Burton | Burton mất 1890-10-20 ([SRC-566](../../../Evidence/SRC-566.txt)); năm in chưa kiểm trong nguồn đã lưu | SRC-566 | Người dịch mất hơn 130 năm; ở miền công cộng (Judgment). Bản Burton có nội dung gai góc, dùng có chọn lọc theo D-222 |
| Thần thoại Hy Lạp | Ovid, *Metamorphoses*; bản dịch Golding 1567, bản Garth 1717 (gồm Dryden, Addison, Pope) | ([SRC-568](../../../Evidence/SRC-568.txt)) | SRC-568 | Cả hai bản dịch hơn 300 năm; ở miền công cộng (Judgment). Tránh bản dịch hiện đại vì có bản quyền riêng của người dịch |
| Thần thoại Bắc Âu | Snorri Sturluson, *Prose Edda*; bản dịch Brodeur 1916, Anderson, Thorpe | ([SRC-567](../../../Evidence/SRC-567.txt)) | SRC-567 | Bản 1916 là bản cổ nhất trong danh sách của nguồn; **chưa kiểm** tình trạng quyền của bản cụ thể và bản số hóa (Assumption) |
| Truyền thuyết Việt | *Lĩnh Nam chích quái*, viết bằng chữ Hán, thế kỷ 14, Trần Thế Pháp; các biên tập sau do Vũ Quỳnh, Kiều Phú ([SRC-569](../../../Evidence/SRC-569.txt)) | SRC-569 | Văn bản gốc chữ Hán ở miền công cộng (Judgment). Các bản dịch quốc ngữ hiện đại có bản quyền người dịch (Assumption, chưa kiểm bản nào) |

**Fact (đã đọc, các nguồn cùng nói):** Aladdin và Ali Baba không nằm trong các bản chép tay *Nghìn lẻ một đêm* gốc; Galland đưa vào sau khi nghe Hanna Diyab, một người kể chuyện Maronite từ Aleppo, kể ở Paris năm 1709 ([SRC-562](../../../Evidence/SRC-562.txt) trích nhật ký Galland; [SRC-570](../../../Evidence/SRC-570.txt) của Time nói các học giả biết Diyab kể truyện Aladdin cho Galland nhưng không biết ông nghe ở đâu). Hai bản chép tay Ả Rập có Aladdin ở Thư viện Quốc gia Pháp được học giả Muhsin Mahdi xác định là "back-translations" của bản Pháp của Galland (SRC-562). Ruth Bottigheimer và Paulo Lemos Horta cho rằng Diyab có thể là tác giả thật của một số truyện; điểm này còn tranh luận (SRC-562). Ngày xuất bản bản Pháp của Aladdin khác nhau giữa các nguồn (1710 theo SRC-562, 1712 theo SRC-570), nên video chỉ nên nói "đầu thập niên 1710" cho tới khi kiểm sách gốc.
- **Giới hạn:** các nguồn đã lưu là bách khoa và báo chí, chưa phải bài học thuật gốc. Bài của Marzolph (Marvels & Tales) trả về lỗi HTTP 403 nên **không đọc được và không dùng**. Trước khi làm video, cần đọc ít nhất một bài học thuật gốc.
- **Bản dịch tiếng Việt hiện đại:** Assumption, chưa kiểm luật Việt Nam, rằng các bản dịch tiếng Việt của *Nghìn lẻ một đêm*, thần thoại và *Lĩnh Nam chích quái* còn bản quyền của người dịch; ta không dùng làm nguồn văn bản, chỉ dùng bản cổ. Hình minh họa: dùng tranh cổ chỉ khi xác minh từng bức CC0 hoặc miền công cộng, và mỗi tư liệu bên thứ ba cần owner duyệt theo D-113; chưa xét ở Discover.
### DA-7 Đối thủ
**Fact (SRC-558, 2026-12-15):**
- Kênh lặp nhiều nhất trong 215 kết quả: Mưa Radio (9), Trung Tâm Thư Viện (8), Văn Vở (8), SAMURICE (8), Olympus Dreams (7), Còi (6), Sinh Hub (6), Tèo Kể Chuyện (6).
- Audiobook dài đọc nguyên văn thống trị lượt xem ở *Nghìn lẻ một đêm*: ví dụ "NGHÌN LẺ MỘT ĐÊM (Tập 01) – Antoine Galland" của Mưa Radio có 236.333 lượt (8 giờ 16 phút).
- Kênh mới làm đúng định dạng "truyện ngủ" thần thoại có lượt rất thấp: Olympus Dreams "Hera: Nữ thần hôn nhân" 792 lượt (30 phút); Sinh Hub "Eros và Psyche" 469 lượt và "Sinbad và Bảy Chuyến Hải Trình" 50 lượt (đăng khoảng 5 tháng trước). Ngoại lệ lớn: SAMURICE "3H toàn bộ Thần Thoại Bắc Âu để đưa bạn vào giấc ngủ" 540.308 lượt (khoảng 2 năm trước).
- **Fact (khoảng trống):** trong 20 kết quả đầu của truy vấn "Aladdin nguồn gốc nghìn lẻ một đêm", không video nào có tiêu đề nói về nguồn gốc hay so sánh các bản; kết quả là phim review, hoạt hình và audiobook. Video gần nhất, "Tại sao NGHÌN LẺ MỘT ĐÊM trở thành di sản của thế giới?" (TAVISA), có 1.059 lượt. Kiểm chỉ qua tiêu đề, chưa xem nội dung.
- **Judgment:** định dạng "truyện ngủ" một mình chưa đủ để có lượt xem; nguyên nhân (tuổi kênh, chất lượng, từ khóa) chưa biết (Assumption). Góc nguồn gốc là khoảng trống có thể đáng thử, nhưng lượt xem thấp của video gần nhất cũng cho thấy nhu cầu của góc đó chưa được chứng minh.
### DA-8 Chính sách và rủi ro
**Fact (U-3, đọc ngày 2026-12-15 trên trang YouTube Help; bản lưu [SRC-559](../../../Evidence/SRC-559.txt), [SRC-560](../../../Evidence/SRC-560.txt), [SRC-561](../../../Evidence/SRC-561.txt)):**

*Nhãn "made for kids" (SRC-559, SRC-561):*
- Không có ô "dành cho người lớn". Nhãn dựa trên việc nội dung có hướng tới trẻ em hay không, cân nhắc nhiều yếu tố: chủ đề, người xem dự định hoặc thực tế, nhân vật hoạt hình hoặc hình tượng hấp dẫn trẻ em, ngôn ngữ trẻ em hiểu được, hoạt động như chơi trò chơi hay bài hát đơn giản, và "songs, stories, or poems for children".
- "Stories" nằm trong danh sách yếu tố, nhưng chỉ khi chúng "reflect an intent to target children". Trang nói rõ một video không mặc nhiên là dành cho trẻ em chỉ vì an toàn cho mọi người xem, vì liên quan hoạt động thường gắn với trẻ em, hay vì trẻ em có thể vô tình xem.
- Nội dung nhắm người từ tuổi thiếu niên trở lên là "general audience" và đặt là "not made for kids". Nội dung có chủ đề người lớn "is likely not made for kids". Nội dung nhắm trẻ em như một trong các đối tượng ("mixed audience") được coi là made for kids.
- Ghi chú "13+" một mình không đủ: FTC cân nó với các yếu tố COPPA khác như nhân vật, trò chơi, bài hát, truyện hấp dẫn trẻ em và các phát biểu khác của chủ kênh.
- Trách nhiệm pháp lý thuộc về chủ kênh: YouTube chỉ ghi đè lựa chọn khi có lỗi hoặc lạm dụng; YouTube tự nói không đưa ra tư vấn pháp lý và khuyên hỏi luật sư khi không chắc. YouTube Analytics không được thiết kế để xác định có trẻ em xem hay không.
- Hệ quả của nhãn: một số tính năng bị hạn chế vì giới hạn thu thập dữ liệu, và video được đề xuất cạnh video trẻ em. Danh sách tính năng bị tắt nằm ở một trang khác **chưa đọc** (`TODO`, đọc khi tính doanh thu ở U-2).

*Nội dung lặp lại và không xác thực (SRC-560):*
- Từ 2025-07-15 chính sách "repetitious content" đổi tên thành "inauthentic content", nhấn mạnh nội dung sản xuất hàng loạt.
- Không được kiếm tiền: nội dung theo khuôn mẫu, các video "interchangeable"; "image slideshows, templated storylines, or scrolling text with minimal or no narrative, commentary, or educational value"; nội dung AI theo khuôn mẫu chung chung tạo cảm giác sản xuất hàng loạt mà không có góc nhìn riêng của người làm.
- Nội dung dùng lại: "exclusively features readings of other materials you did not originally create" nằm trong ví dụ nội dung không đạt; phải thêm bình luận, chỉnh sửa đáng kể hoặc giá trị giáo dục.
- Được phép: dùng AI để chỉnh kịch bản hoặc tạo hình nền cho một tường thuật "unique, well-researched, or creative"; mỗi video có "distinct storyline, focus, or concept".

**Judgment (kiểm D-222 với các trang trên):**
1. **Đủ ở mức định hướng, chưa đủ để bảo đảm.** Các biện pháp của D-222 (không nhân vật hoạt hình dễ thương, không ngôn ngữ "cho bé", chủ đề lịch sử, giọng trầm) khớp các yếu tố YouTube nêu. Nhưng kết quả phụ thuộc cân nhắc theo từng video, không có ô chọn "người lớn", và yếu tố "stories" cùng "tuổi người xem thực tế" nằm ngoài tầm kiểm soát. Cổ tích là thể loại gắn với trẻ em nên rủi ro không về 0.
2. **Thiếu hai biện pháp trong D-222:** (a) mỗi video lưu một bản lý do chọn "not made for kids", liệt kê từng yếu tố YouTube nêu và bằng chứng (đây là cơ chế, không dựa vào nhớ); (b) siêu dữ liệu và hình thu nhỏ không có từ khóa hay hình ảnh thu hút trẻ em, và không dựa vào ghi chú "13+" một mình.
3. **D-222 chưa phủ nội dung lặp lại.** Định dạng "truyện ngủ" chỉ đọc lại một truyện, dùng ảnh tĩnh, rơi vào các ví dụ không đạt của SRC-560 nếu không có bình luận hay góc nhìn riêng. Góc nguồn gốc và so sánh các bản (SL-01) có sẵn "original commentary", an toàn hơn về chính sách so với truyện ngủ thuần (SL-02).
4. **Quyết định pháp lý thuộc về owner:** YouTube khuyên hỏi luật sư khi không chắc; mức rủi ro chấp nhận được là việc của owner (chuyển Gate 2).
### DA-9 Sản xuất và chi phí
Chưa làm.
### DA-10 Hệ thống và phản chứng
Chưa làm.

## 5. Chấm theo Niche-Criteria
Chưa chấm; mọi ô là ❔ cho tới khi mảng DA tương ứng có kết luận có nguồn.

## 6. Đối chiếu Clarify
Chưa làm.

## 6a. Giả định rủi ro nhất (vào sổ giả định)
Chưa ghi vào sổ giả định; sẽ ghi khi [EPIC-048B](../../../../Tasks/epics/EPIC-048_discover-world-tales-vietnamese/incomplete/EPIC-048B_synthesis.md) chạy.

## 6a2. Rủi ro (ghi ở Approach §7)
Chưa ghi.

## 6b. Discover findings (AMN-16 DS)
| ID | Phát hiện | Ảnh hưởng | Chứng minh bằng |
| :--- | :--- | :--- | :--- |
| DS-1 | Nhu cầu tiếng Việt cho *Nghìn lẻ một đêm* và thần thoại có thật nhưng lượt xem tập trung vào audiobook dài đọc nguyên văn | Định vị, đối thủ | SRC-558 |
| DS-2 | Các kênh mới làm "truyện ngủ" thần thoại có lượt xem rất thấp; định dạng một mình chưa đủ | Rủi ro thị trường | SRC-558 |
| DS-3 | Góc nguồn gốc và so sánh các bản chưa có video trong mẫu Aladdin | Cơ hội cần xác minh | SRC-558 |
| DS-4 | Truy vấn "cổ tích kể đêm khuya" không đo khán giả người lớn | Phạm vi bằng chứng | SRC-558 |
| DS-5 | Nhãn "made for kids" do chủ kênh tự khai và chịu trách nhiệm; không có ô "người lớn"; D-222 đúng hướng nhưng chưa bảo đảm | Rủi ro chính sách, cần lý do khai từng video | SRC-559, SRC-561 |
| DS-7 | Nguồn tư liệu chính (Galland, Lane, Burton, Golding, Garth, Prose Edda) đủ cũ để ở miền công cộng theo ngày mất của tác giả; việc cần làm là chọn bản số hóa cụ thể và tránh bản dịch tiếng Việt hiện đại | Nguồn và quyền (DA-6) | SRC-563..569 |
| DS-8 | Câu chuyện "Aladdin không có trong bản gốc, người kể là Hanna Diyab" có ít nhất hai nguồn độc lập đã đọc; vài chi tiết (tác giả thật của Diyab, năm in) còn tranh luận | Chủ đề đầu tiên khả thi về nguồn | SRC-562, SRC-570 |
| DS-9 | RPM của khán giả Việt chỉ khoảng $0,136 mỗi 1.000 lượt xem (mẫu một nhà cung cấp), thấp hơn 86% trung bình thế giới; cần khoảng 735.000 lượt xem mỗi tháng cho $100 mỗi tháng | Tiền (Clarify C8), cân nhắc thêm bản tiếng Anh | SRC-571, SRC-572, SRC-573 |
| DS-6 | "Truyện ngủ" thuần (đọc lại, ảnh tĩnh) có nguy cơ bị coi là nội dung lặp lại hoặc dùng lại; góc nguồn gốc kèm bình luận an toàn hơn | Chọn SL-01 trước SL-02 | SRC-560 |

## 7. Chuyển De-risk
Chưa liệt kê; chỉ gồm những gì chỉ đo được trên video thật, ghi khi tổng hợp.

## 8. Conclusion and Gate 2
Chưa có. Owner duyệt Gate 2 của AMN-16 sau EPIC-048B.

## Sources
- **SRC-571:** Dynamoi, "Vietnam YouTube RPM (2026)" ([bản lưu](../../../Evidence/SRC-571.txt)); **SRC-572:** YouTube Help, "Understand ad revenue analytics" ([bản lưu](../../../Evidence/SRC-572.txt)); **SRC-573:** Dynamoi, "United States YouTube RPM (2026)" ([bản lưu](../../../Evidence/SRC-573.txt)); đọc 2026-12-15.
- **SRC-562 đến SRC-569:** các trang Wikipedia (wikitext, đọc 2026-12-15): Aladdin, Les Mille et Une Nuits, Antoine Galland, Edward William Lane, Richard Francis Burton, Prose Edda, Metamorphoses, Lĩnh Nam chích quái; lưu ở `Docs/Evidence/SRC-562.txt` đến `SRC-569.txt`.
- **SRC-570:** Time, "Aladdin's True History" (đọc 2026-12-15; [bản lưu](../../../Evidence/SRC-570.txt)). Bài Marzolph (Marvels & Tales) không đọc được (HTTP 403).
- **SRC-559:** YouTube Help, "Determining if your content is made for kids", đọc 2026-12-15 ([bản lưu](../../../Evidence/SRC-559.txt)).
- **SRC-560:** YouTube Help, "YouTube channel monetization policies" (inauthentic content, reused content), đọc 2026-12-15 ([bản lưu](../../../Evidence/SRC-560.txt)).
- **SRC-561:** YouTube Help, "Frequently asked questions about made for kids", đọc 2026-12-15 ([bản lưu](../../../Evidence/SRC-561.txt)).
- **SRC-558:** YouTube, 12 truy vấn tiếng Việt, 2026-12-15 ([SRC-558.tsv](../../../Evidence/SRC-558.tsv)).
