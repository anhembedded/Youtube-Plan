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
| Kết quả | Chưa kết luận. Mới có một phần DA-5 và DA-7 |
| Mạnh nhất | Nhu cầu có thật; góc "nguồn gốc, so sánh các bản" chưa có video nào trong 20 kết quả đầu của truy vấn Aladdin (§4 DA-7) |
| Rủi ro lớn nhất | Đông kênh, nhiều audiobook dài đọc nguyên văn, và các kênh mới làm "truyện ngủ" thần thoại có lượt xem rất thấp (§4 DA-7) |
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
### DA-6 Nguồn và quyền
Chưa làm (U-4).
### DA-7 Đối thủ
**Fact (SRC-558, 2026-12-15):**
- Kênh lặp nhiều nhất trong 215 kết quả: Mưa Radio (9), Trung Tâm Thư Viện (8), Văn Vở (8), SAMURICE (8), Olympus Dreams (7), Còi (6), Sinh Hub (6), Tèo Kể Chuyện (6).
- Audiobook dài đọc nguyên văn thống trị lượt xem ở *Nghìn lẻ một đêm*: ví dụ "NGHÌN LẺ MỘT ĐÊM (Tập 01) – Antoine Galland" của Mưa Radio có 236.333 lượt (8 giờ 16 phút).
- Kênh mới làm đúng định dạng "truyện ngủ" thần thoại có lượt rất thấp: Olympus Dreams "Hera: Nữ thần hôn nhân" 792 lượt (30 phút); Sinh Hub "Eros và Psyche" 469 lượt và "Sinbad và Bảy Chuyến Hải Trình" 50 lượt (đăng khoảng 5 tháng trước). Ngoại lệ lớn: SAMURICE "3H toàn bộ Thần Thoại Bắc Âu để đưa bạn vào giấc ngủ" 540.308 lượt (khoảng 2 năm trước).
- **Fact (khoảng trống):** trong 20 kết quả đầu của truy vấn "Aladdin nguồn gốc nghìn lẻ một đêm", không video nào có tiêu đề nói về nguồn gốc hay so sánh các bản; kết quả là phim review, hoạt hình và audiobook. Video gần nhất, "Tại sao NGHÌN LẺ MỘT ĐÊM trở thành di sản của thế giới?" (TAVISA), có 1.059 lượt. Kiểm chỉ qua tiêu đề, chưa xem nội dung.
- **Judgment:** định dạng "truyện ngủ" một mình chưa đủ để có lượt xem; nguyên nhân (tuổi kênh, chất lượng, từ khóa) chưa biết (Assumption). Góc nguồn gốc là khoảng trống có thể đáng thử, nhưng lượt xem thấp của video gần nhất cũng cho thấy nhu cầu của góc đó chưa được chứng minh.
### DA-8 Chính sách và rủi ro
Chưa làm (U-3).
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

## 7. Chuyển De-risk
Chưa liệt kê; chỉ gồm những gì chỉ đo được trên video thật, ghi khi tổng hợp.

## 8. Conclusion and Gate 2
Chưa có. Owner duyệt Gate 2 của AMN-16 sau EPIC-048B.

## Sources
- **SRC-558:** YouTube, 12 truy vấn tiếng Việt, 2026-12-15 ([SRC-558.tsv](../../../Evidence/SRC-558.tsv)).
