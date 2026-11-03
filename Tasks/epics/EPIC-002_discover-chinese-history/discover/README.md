# Discover — EPIC-002 Lịch sử Trung Quốc kể lại (AMN-4)

| Field | Value |
| :--- | :--- |
| Version | 0.1 (Draft, 2026-11-03) |
| Status | Đang làm; chưa chọn giải pháp nào; chờ owner duyệt hoặc loại ngách ở cuối epic |
| Inputs | [D-011](../../../../Docs/Decisions/D-011_drop-amn1-and-reopen-niche-selection.md), [Niche.md](../../../../Docs/Niches/AMN-4_Chinese-History-Retold/Niche.md), [Discover §2](../../../../Docs/Project-Management/Initiation-phase/Discover/Discover.md), dữ liệu đo ngày 2026-11-03 |
| Next step | Hoàn thành EPIC-002A đến G; sau đó owner duyệt hoặc loại; nếu duyệt, mở epic De-risk |

**Câu hỏi nghiên cứu:** *Có thể chọn ngách lịch sử Trung Quốc làm hướng của kênh không, khi đã biết nguồn, đối thủ, nhu cầu, khả năng kiểm chứng, hình ảnh và chính sách?*

---

## At a glance
| | |
| :--- | :--- |
| Kết quả hiện có | Ngách **đông**: 7 trên 20 chủ đề mẫu đã có video tiếng Anh dài trên 100.000 lượt xem; kênh lớn như Kings and Generals và Extra History đã có hơn 4 triệu người đăng ký. Ở chủ đề ít nổi tiếng, nguồn cung video thấp và lượt xem thấp, nhưng nhu cầu chưa được chứng minh |
| Chưa làm | Tính khả thi kiểm chứng Hán văn cổ, chính sách cho kênh lịch sử bằng AI, giấy phép nguồn hình, RPM, vòng sự kiện để chọn |
| Giới hạn | Mẫu 20 chủ đề do mình chọn trước theo thời kỳ, không ngẫu nhiên; kết quả tìm kiếm YouTube bị cá nhân hóa; Wikipedia chỉ đo được 12 trên 20 chủ đề |
| Xong khi | Mọi mục DS ở §7 có kết luận hoặc chuyển cho De-risk |

## 1. Context — where does the problem live?
- Khán giả mục tiêu: người nói tiếng Anh ở Global Tier 1 ([Clarify G2](../../../../Docs/Project-Management/Initiation-phase/Clarify/Clarify.md)); ngách là kể lại sự kiện trong chính sử Trung Quốc bằng cấu trúc tài liệu.
- Nguyên liệu: Nhị thập tứ sử có 3.213 quyển, khoảng 40 triệu chữ (SRC-79); chỉ *Sử ký* đang được dịch trọn sang tiếng Anh (SRC-79, SRC-80).
- Hình ảnh: The Met công bố hơn 470.000 tác phẩm theo CC0, dùng thương mại không cần xin phép (SRC-76); khoảng 1.794 ảnh miền công cộng khớp "Chinese" trong Asian Art (SRC-77, số xấp xỉ).

## 2. Problem decomposition and evaluation criteria
### 2.1 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Nguyên liệu có đủ cho nhiều video và còn khoảng trống tiếng Anh không | Kho đã bị kể; "bức tường ngôn ngữ" chưa đo | R-10, DS-17 |
| PRB-2 | Cạnh tranh: kênh nào đã chiếm chỗ nào | Kênh lớn tích lũy người xem; nhiều kênh nhỏ mới | R-1, R-5 |
| PRB-3 | Khán giả và doanh thu của ngách | Chưa có số liệu RPM và nhu cầu có nguồn | R-5 |
| PRB-4 | Kiểm chứng dữ kiện khi owner không đọc tiếng Trung | Hán văn cổ khó; dịch máy chưa đo | R-8, A4 |
| PRB-5 | Hình ảnh không toạ độ chính xác, không tư liệu bên thứ ba chưa duyệt | Nguồn ảnh có giấy phép chưa đọc; ảnh dễ trùng giữa các kênh | C1, R-2 |
| PRB-6 | Chính sách với nội dung lịch sử bằng AI | Có thể bị xếp vào nội dung lặp lại, hàng loạt | R-1, C5 |
| PRB-7 | Giờ làm mỗi video trong C3 | Chưa đo | C3, R-3 |

### 2.2 Evaluation criteria
| ID | Criterion | Definition & Metric | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Kho nguồn | Số chủ đề mẫu có nguồn đọc được và đủ chi tiết | PRB-1 |
| CR-2 | Khoảng trống tiếng Anh | Số video tiếng Anh dài (≥ 10 phút) liên quan và lượt xem cao nhất, theo chủ đề | PRB-1, PRB-2 |
| CR-3 | Cạnh tranh | Quy mô kênh (người đăng ký) và phân bố lượt xem | PRB-2 |
| CR-4 | Doanh thu | RPM và khán giả có nguồn đo thật | PRB-3 |
| CR-5 | Kiểm chứng được | Phút và độ chính xác để lập bảng dữ kiện một sự kiện | PRB-4 |
| CR-6 | Hình khả thi | Số ảnh có giấy phép đã đọc, đủ cho một video | PRB-5 |
| CR-7 | Tuân thủ chính sách | Điều áp dụng, bằng chứng bị từ chối nếu có | PRB-6 |
| CR-8 | Giờ mỗi video | Đo ở De-risk, không ở Discover | PRB-7 |

## 3. Solution landscape and candidate options
| Stage / Area | Candidate | Ghi chú | Against CR |
| :--- | :--- | :--- | :--- |
| Cách chọn chủ đề | SL-01: sự kiện nổi tiếng nhất | Nhu cầu cao, cạnh tranh cao (§4.1) | CR-2, CR-3 |
| Cách chọn chủ đề | SL-02: sự kiện hạng hai trong cùng thời kỳ | Cung thấp; nhu cầu chưa chứng minh | CR-2 |
| Cách chọn chủ đề | SL-03: một vòng sự kiện liên tiếp (một nhân vật hay một cuộc chiến) | Giữ cụm 15 đến 20 video (TR-5); cần EPIC-002F | CR-1, CR-3 |
| Nguồn hình | SL-04: ảnh CC0 bảo tàng cộng đồ họa tự vẽ | Giấy phép cần đọc; cần owner duyệt | CR-6 |
| Nguồn hình | SL-05: hình AI minh họa | Cần công cụ và chi tiền, khai báo (SRC-6) | CR-6 |

## 4. Empirical evaluation

### 4.1 Độ phủ tiếng Anh trên YouTube — 20 chủ đề mẫu (EPIC-002A, một phần)
**Cách làm (đặt trước khi đo):** chọn 20 sự kiện, rải đều theo thời kỳ (Tần và Chiến Quốc 3, Tây Hán 4, Đông Hán và Tam Quốc 4, Tấn và Nam Bắc triều 2, Đường 3, Tống 3, Minh 1), gồm cả sự kiện nổi tiếng lẫn hạng hai; mỗi chủ đề một truy vấn tiếng Anh trên trang tìm kiếm YouTube (hl=en); giữ lại kết quả có từ khóa của sự kiện trong tiêu đề và dài từ 10 phút. Dữ liệu: SRC-81; công cụ [youtube_search.py](../../../../.github/scripts/youtube_search.py).

| Chủ đề | Video dài liên quan | Lượt xem cao nhất | Từ 10.000 lượt xem | Wikipedia 12 tháng (SRC-83) |
| :--- | :-: | :-: | :-: | :-: |
| Battle of Changping 260 BC | 11 | 141.759 | 3 | 95.894 |
| Jing Ke ám sát vua Tần 227 BC | 5 | 535 | 0 | 41.511 |
| Khởi nghĩa Trần Thắng, Ngô Quảng 209 BC | 1 | 16 | 0 | 3.551 |
| Battle of Gaixia 202 BC | 5 | 48.874 | 1 | 27.626 |
| Han Xin bị giết 196 BC | 8 | 6.439 | 0 | 59.225 |
| Loạn bảy nước 154 BC | 5 | 25.356 | 1 | 15.447 |
| Vụ vu cổ (thái tử Lưu Cư) 91 BC | 1 | 11 | 0 | 8.083 (bài về thái tử, không phải sự kiện) |
| Đảng cố 166 | 1 | 63 | 0 | không đo được |
| Battle of Guandu 200 | 14 | 1.095.593 | 6 | 28.243 |
| Battle of Red Cliffs 208 | 11 | 681.950 | 2 | 119.090 |
| Cao Bình Lăng 249 | 5 | 5.259 | 0 | không đo được |
| Loạn bát vương | 5 | 783.395 | 1 | không đo được |
| Battle of Feishui 383 | 10 | 52.078 | 1 | 20.645 |
| Xuanwu Gate Incident 626 | 8 | 109.217 | 2 | 25.977 |
| An Lushan Rebellion 755 | 9 | 953.860 | 3 | 22.315 |
| Sweet Dew Incident 835 | 1 | 5 | 0 | 987 |
| Chenqiao Mutiny 960 | 4 | 73.366 | 1 | không đo được |
| Jingkang Incident 1127 | 6 | 5.250 | 0 | không đo được |
| Battle of Yamen 1279 | 6 | 510.636 | 1 | không đo được |
| Tumu Crisis 1449 | 7 | 31.295 | 1 | 33.900 |

**Đọc kết quả:**
- **Đã bão hòa ở top (có video dài trên 100.000 lượt xem):** 7 chủ đề (Changping, Guandu, Red Cliffs, Loạn bát vương, Xuanwu Gate, An Lushan, Yamen).
- **Cạnh tranh vừa (cao nhất từ 10.000 đến 100.000):** 5 chủ đề (Gaixia, Loạn bảy nước, Feishui, Chenqiao, Tumu).
- **Cung thấp (cao nhất dưới 10.000):** 8 chủ đề (Jing Ke, Trần Thắng, Han Xin, vụ vu cổ, Đảng cố, Cao Bình Lăng, Sweet Dew, Jingkang). Trong đó 4 chủ đề chỉ có một video dài liên quan.
- **Điều chưa biết:** lượt xem thấp có thể là cầu thấp hoặc video kém; Wikipedia chỉ là chỉ báo gián tiếp. Jing Ke (41.511 lượt Wikipedia, video tốt nhất 535) và Han Xin (59.225, video tốt nhất 6.439) có tín hiệu nhu cầu mà cung yếu, nhưng đây là giả thuyết chưa kiểm.

### 4.2 Phân bố của 123 video dài liên quan (SRC-81)
| Nhóm lượt xem | Số video |
| :--- | :-: |
| Dưới 1.000 | 71 |
| 1.000 đến dưới 10.000 | 29 |
| 10.000 đến dưới 100.000 | 15 |
| Từ 100.000 | 8 |

- 71 trên 123 video (58%) dưới 1.000 lượt xem; 8 video (6,5%) chiếm phần lớn người xem.
- 101 kênh khác nhau cho 123 video; 77 video đăng trong vòng dưới 12 tháng, 19 video "1 năm trước", 27 video cũ hơn. Nghĩa là số kênh mới vào rất nhiều; lượng này cho thấy cạnh tranh về số lượng, không cho biết bao nhiêu kênh làm bằng AI (chưa đo).
- Hạn chế: kết quả tìm kiếm ưu tiên video mới và bị cá nhân hóa.

### 4.3 Quy mô kênh (EPIC-002B, một phần; SRC-82)
Kings and Generals 4,22 triệu người đăng ký; Extra History 4,63 triệu; Flashback History 496.000; Cool History Bros 156.000; Amimisu 139.000; Historically Accurate 哈歷史 107.000 (kênh lịch sử Trung Quốc có tiếng Anh và phụ đề đa ngôn ngữ, theo mô tả của kênh); GatesOfKilikien 48.000; China Puzzle 15.800; History Timelines 18.000; Harry Johnson, Empires Reawakened, Three Kings, Most Intriguing Military Battles: dưới 10.000. Thể loại và định dạng từng kênh chưa phân loại.

## 5. Proposed solution bundles
Chưa đề xuất: cần EPIC-002C đến G.

## 6. Verification — how would we know it works?
Đo được ngay: giờ dựng bài thử 2 phút, độ phủ tiếng Anh theo chủ đề, quy mô kênh. Chỉ đo được sau khi đăng: giữ chân ("Intro"), RPM, thời gian đạt ngưỡng YPP.

## 7. Findings and the unknowns for De-risk
| ID | Finding or unknown | Effect on the charter | Proved by |
| :--- | :--- | :--- | :--- |
| DS-1 | Ngách đông ở các sự kiện nổi tiếng: 7 trên 20 chủ đề mẫu có video dài trên 100.000 lượt xem; hai kênh trên 4 triệu người đăng ký (SRC-81, SRC-82). | Kể lại sự kiện nổi tiếng không tạo khác biệt; cần chọn sự kiện hạng hai hoặc góc kể riêng | EPIC-002B, F |
| DS-2 | 71 trên 123 video dài liên quan dưới 1.000 lượt xem; 77 trong dưới 12 tháng (SRC-81). | Nhiều kênh mới vào mà ít người xem; xác suất nổi bật thấp nếu không có góc kể riêng | EPIC-002B |
| DS-3 | 8 chủ đề cung thấp, một số có tín hiệu nhu cầu qua Wikipedia (SRC-83) nhưng nhu cầu trên YouTube chưa đo. | Cơ hội có thể có ở sự kiện hạng hai, chưa chứng minh | EPIC-002A (hoàn thiện), bài thử |
| DS-4 | Đo được Wikipedia 12 trên 20 chủ đề; tên bài và tần suất truy vấn làm hỏng 8 chủ đề. | Cần đo lại hoặc dùng chỉ báo khác | EPIC-002A |
| DS-5 | Chưa biết khả năng kiểm chứng Hán văn cổ bằng công cụ dịch. | Có thể loại ngách nếu công sức mỗi sự kiện quá lớn | EPIC-002C |
| DS-6 | Chưa đọc giấy phép của các kho ảnh ngoài The Met; ảnh CC0 là tư liệu bên thứ ba cần owner duyệt. | Cần EPIC-002E | EPIC-002E |
| DS-7 | RPM của ngách chưa có số đo thật. | Không dùng làm căn cứ chọn | EPIC-002B, De-risk |

## Sources
SRC-5, SRC-6, SRC-73 (chính sách); SRC-76, SRC-77 (ảnh miền công cộng của The Met); SRC-79, SRC-80 (Nhị thập tứ sử, *Sử ký*); SRC-81 (kết quả tìm kiếm YouTube), SRC-82 (quy mô kênh), SRC-83 (lượt xem Wikipedia); đăng ký ở [Docs/README.md §7](../../../../Docs/README.md).
