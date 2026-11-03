# Discover — EPIC-003 Truyền thuyết và truyện cổ Việt Nam để nghe trước khi ngủ (AMN-5)

| Field | Value |
| :--- | :--- |
| Version | 0.2 (Draft, 2026-11-03): thêm chính sách (§4.3) và chi phí giọng (§4.4) |
| Status | Đang làm; chưa chọn giải pháp; owner duyệt hoặc loại ở cuối epic |
| Inputs | [Sàng lọc §2.6, §2.7](../../../../Docs/Project-Management/Initiation-phase/Discover/Niche-Screening-2026-11.md); [Niche.md](../../../../Docs/Niches/AMN-5_Vietnamese-Legends-for-Sleep/Niche.md); số đo 2026-11-03 |
| Next step | Hoàn thành EPIC-003C đến G |

**Câu hỏi nghiên cứu:** *Kể truyền thuyết và truyện cổ Việt Nam bằng tiếng Anh, dạng video dài để người lớn nghe trước khi ngủ, có chỗ đứng không, khi biết kho truyện, đối thủ, chính sách và chi phí?*

---

## At a glance
| | |
| :--- | :--- |
| Kết quả hiện có | **Truyện Việt Nam kể bằng tiếng Anh cho người lớn gần như chưa có.** Video có tiêu đề tiếng Anh với lượt xem lớn là phim và phim hoạt hình của hãng Việt Nam (TonyTV, iPhim TV, THVL Kids, VTV), không phải lời kể tiếng Anh cho người lớn. Mảng video để ngủ có nhu cầu lớn và đã có kênh lớn, nhưng truyện Việt Nam trong mảng đó mới có một kênh nhỏ |
| Chính sách (§4.3) | Không có quy tắc nào cấm ngách; ba rủi ro phải thiết kế để tránh: rập khuôn giữa các video, bị xếp made for kids, ảnh AI trông thật phải khai báo |
| Chi phí giọng (§4.4) | Ước tính: 1 giờ lời đọc khoảng 42.000 đến 53.000 ký tự; gói Creator (121.000 credit, 22 USD/tháng) đủ khoảng 2,3 đến 2,9 giờ mỗi tháng; đăng mỗi tuần một video 1 giờ cần gói Pro (600.000 credit, 99 USD/tháng). Chưa đo |
| Chưa làm | Kiểm chứng nguồn (C), hình (E), tổng hợp (G) |
| Giới hạn | Truy vấn tiếng Anh; nhận diện "tiếng Việt" bằng dấu trong tiêu đề; tìm kiếm bị cá nhân hóa; lượt xem tiếng Việt chỉ là chỉ báo truyện được biết đến, không phải nhu cầu tiếng Anh |

## 1. Context
- Định dạng video dài để ngủ lớn lên cùng thời AI và bị chỉ trích khi làm hàng loạt, sai sử (SRC-90).
- Owner đọc được tiếng Việt nên kiểm chứng được nguồn gốc (R-8).
- Chính sách: nội dung rập khuôn bị coi là không nguyên bản (SRC-5); truyện nhắm trẻ em có thể bị coi là made for kids (SRC-86).

## 2. Problem decomposition and evaluation criteria
### 2.1 Core problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Có đủ truyện và còn khoảng trống tiếng Anh không | Kho chưa đếm; độ phủ tiếng Anh chưa đo | R-10 |
| PRB-2 | Mảng ngủ đã có ai, còn chỗ không | Kênh lớn và nhiều kênh AI | R-1, R-5 |
| PRB-3 | Kiểm chứng và quyền | Bản kể hiện đại có bản quyền; dị bản nhiều | R-8, C1 |
| PRB-4 | Chính sách | Video ngủ giống nhau; truyện cổ dễ bị coi cho trẻ em | R-1, C5 |
| PRB-5 | Hình cho video dài | Nhiều giờ hình nhưng chi phí phải thấp | C1, C2 |
| PRB-6 | Chi phí và giờ | Lời đọc rất dài | C2, C3 |

### 2.2 Evaluation criteria
| ID | Criterion | Definition & Metric | Addresses |
| :--- | :--- | :--- | :--- |
| CR-1 | Khoảng trống tiếng Anh theo truyện | Số video dài tiếng Anh cho người lớn, lượt xem cao nhất | PRB-1 |
| CR-2 | Kho truyện | Số truyện có nguồn tiếng Việt đọc được (đếm theo tuyển tập) | PRB-1 |
| CR-3 | Cạnh tranh mảng ngủ | Quy mô kênh, độ dài, phân bố lượt xem | PRB-2 |
| CR-4 | Kiểm chứng và quyền | Một truyện thử: nguồn, dị bản, quyền | PRB-3 |
| CR-5 | Chính sách | Điều áp dụng, cách định vị cho người lớn | PRB-4 |
| CR-6 | Hình | Nguồn có giấy phép, số giờ hình mỗi video | PRB-5 |
| CR-7 | Chi phí | Ký tự mỗi video, gói giọng, giờ làm (ước tính ghi rõ; đo ở De-risk) | PRB-6 |

## 3. Solution landscape
| Area | Candidate | Ghi chú | Against CR |
| :--- | :--- | :--- | :--- |
| Độ dài | SL-01: video 30 đến 60 phút, một truyện | Ít ký tự hơn; giờ xem ít hơn | CR-3, CR-7 |
| Độ dài | SL-02: video 1 đến 2 giờ, nhiều truyện cùng chủ đề | Giờ xem nhiều; lời đọc rất dài | CR-3, CR-7 |
| Định vị | SL-03: cho người lớn (bối cảnh, ý nghĩa, dị bản) | Giảm rủi ro made for kids | CR-5 |
| Hình | SL-04: hình tĩnh, tối, chuyển chậm | Rẻ nhất; dễ trùng kênh khác | CR-6 |

## 4. Empirical evaluation

### 4.1 Độ phủ tiếng Anh của 20 truyện mẫu (EPIC-003A, một phần; SRC-91)
**Cách làm:** 20 truyện chọn trước, gồm truyền thuyết lập quốc, cổ tích và truyện trong *Truyền kỳ mạn lục*; mỗi truyện một truy vấn tiếng Anh. Video có dấu tiếng Việt trong tiêu đề tính là tiếng Việt.

| Truyện | Video dài tiêu đề tiếng Anh | Cao nhất (tiếng Anh, dài) | Video tiếng Việt | Cao nhất (tiếng Việt) |
| :--- | :-: | :-: | :-: | :-: |
| Lạc Long Quân và Âu Cơ | 3 | 82.498 | 14 | 5.383.134 |
| Thánh Gióng | 4 | 2.347.247 | 6 | 7.929.747 |
| Sơn Tinh, Thủy Tinh | 2 | 113.504 | 12 | 696.212 |
| Lang Liêu, bánh chưng | 1 | 1.189.054 | 6 | 2.936.472 |
| Mai An Tiêm | 2 | 211.603 | 6 | 20.926.427 |
| Chử Đồng Tử, Tiên Dung | 1 | 31 | 12 | 17.298 |
| An Dương Vương, Mỵ Châu, Trọng Thủy | 0 | 0 | 20 | 222.852 |
| Lê Lợi trả gươm | 2 | 38 | 4 | 14.855 |
| Tấm Cám | 3 | 1.696.332 | 9 | 1.168 |
| Sọ Dừa | 2 | 3.540 | 5 | 97 |
| Thạch Sanh | 3 | 1.925 | 10 | 2.195.670 |
| Cây tre trăm đốt | 0 | 0 | 3 | 18 |
| Sự tích trầu cau | 3 | 28 | 2 | 93 |
| Chú Cuội | 1 | 26.162 | 13 | 40.216.692 |
| Từ Thức gặp tiên | 2 | 322.609 | 9 | 558.631 |
| Người con gái Nam Xương | 3 | 115.011 | 12 | 224.788 |
| Hòn Vọng Phu | 0 | 0 | 15 | 4.637.431 |
| Táo Quân | 2 | 135.727 | 9 | 3.467.757 |
| Trương Chi, Mỵ Nương | 0 | 0 | 18 | 4.184.804 |
| Hạ Long, rồng hạ | 3 | 995 | 3 | 528 |

**Đọc kết quả:**
- 37 video dài có tiêu đề tiếng Anh cho 20 truyện, trung bình chưa tới 2 video mỗi truyện; 4 truyện không có video dài tiếng Anh nào.
- Các video tiêu đề tiếng Anh nhiều lượt xem nhất là phim, phim hoạt hình hoặc bài học của hãng và đài Việt Nam (TonyTV, iPhim TV, THVL Kids, VTV Shows, VietJack) chứ không phải lời kể tiếng Anh cho người lớn (SRC-91).
- Lượt xem tiếng Việt rất cao ở nhiều truyện (Chú Cuội 40,2 triệu, Mai An Tiêm 20,9 triệu): truyện được biết rộng, nhưng đó là khán giả tiếng Việt và phần lớn là thiếu nhi; không suy ra nhu cầu tiếng Anh.

### 4.2 Thị trường video để ngủ (EPIC-003B, một phần; SRC-92, SRC-93)
- 169 video dài trong 10 truy vấn; 142 video dài từ 1 giờ; trung vị 50.934 lượt; 66 video trên 100.000; 17 video trên 1 triệu.
- Kênh lớn (người đăng ký): Get Sleepy 731.000; Sleepless Historian 716.000 (một trong các kênh 404 Media nêu trong bài về video lịch sử để ngủ làm bằng AI, SRC-90); ASMR Historian 405.000; Good Knights Sleep 350.000; Soothing Pod 163.000; Dan Jones Sleep Stories 146.000; Bedtime & Historian 117.000; Dreamoria 84.300; Sleepy History Channel 60.100.
- Truyện châu Á để ngủ: "Japanese folklore for sleep" và "Chinese mythology sleep story" có video 1,2 triệu (Get Sleepy); "Asian folklore for sleep" 485.589 (Sleepless Historian); **"Vietnamese stories for sleep" cao nhất 94.430 (Sleepy History Channel)**.
- Kết quả "fairy tales to fall asleep to" đứng đầu là kênh truyện thiếu nhi (19 triệu lượt): mảng ngủ cũng có phần thiếu nhi, nên định vị cho người lớn là bắt buộc.

### 4.3 Chính sách cho video ngủ kể truyện cổ (EPIC-003D; đọc 2026-11-03)
| Chủ đề | Chính sách nói gì | Ảnh hưởng tới ngách | Cách tránh |
| :--- | :--- | :--- | :--- |
| Nội dung không nguyên bản, rập khuôn | "Similar or repetitive content with low educational value, commentary, narratives, or minimal variation across videos" và "templated storylines" bị coi là không nguyên bản (Fact, SRC-5) | Video ngủ dễ giống nhau: cùng giọng, cùng nhạc, cùng hình tối. Đây là rủi ro lớn nhất | Mỗi video một truyện khác, có bối cảnh lịch sử, dị bản và nguồn ghi trong mô tả; không dùng mở đầu và hình giống hệt nhau giữa các tập |
| Made for kids | Video có thể bị xếp made for kids khi trẻ em là khán giả chính hoặc truyện, nhân vật cho thấy ý nhắm trẻ em (Fact, SRC-86). Khi đó YouTube không chạy quảng cáo cá nhân hóa, có thể làm giảm doanh thu, và hạn chế bình luận, thông báo (Fact, SRC-95) | Truyện cổ tích dễ bị hiểu là cho trẻ em; kết quả "fairy tales to fall asleep to" đứng đầu là kênh thiếu nhi (SRC-92) | Định vị cho người lớn: bối cảnh, ý nghĩa, dị bản, giọng và hình người lớn; tiêu đề và hình thu nhỏ không theo kiểu thiếu nhi; khai báo khán giả trung thực |
| Khai báo AI | Phải khai báo nội dung AI trông thật: làm người thật nói hay làm điều họ không làm, sửa cảnh thật, tạo cảnh trông thật chưa từng xảy ra. Nhãn có thể hiện trong mô tả cho âm thanh AI không phải nhạc. Khai báo không làm giảm người xem hay quyền kiếm tiền (Fact, SRC-6) | Giọng AI kể truyện không thuộc nhóm bắt buộc theo danh sách; ảnh AI trông như ảnh chụp thì phải khai báo | Hình minh họa rõ là tranh; trả lời câu hỏi thật của YouTube Studio |
| Nội dung bạo lực | Bối cảnh giáo dục, tài liệu được tính; hình bạo lực gây sốc không có quảng cáo (Fact, SRC-73) | Một số truyện có cảnh chém giết (ví dụ An Dương Vương, Mỵ Châu) | Kể, không tả chi tiết; không có hình máu me (VCR-1) |

**Kết luận D:** không có quy tắc nào loại ngách này. Rủi ro rập khuôn và made for kids là rủi ro thiết kế: phải viết thành quy chuẩn của ngách (ở Plan) và kiểm lại bằng bài thử thật trên YouTube Studio (De-risk).

### 4.4 Chi phí giọng và độ dài lời đọc (EPIC-003F; ước tính, chưa đo)
**Dữ kiện dùng để tính:**
- Giá ElevenLabs (Fact, SRC-94, kiểm 2026-11-03): Starter 6 USD/tháng, 30.000 credit; Creator 22 USD/tháng, 121.000 credit; Pro 99 USD/tháng, 600.000 credit; với mô hình V2 Multilingual, 1 ký tự bằng 1 credit; mô hình Flash/Turbo dùng qua API tốn 0,5 đến 1 credit mỗi ký tự.
- Owner đo được 1 ký tự bằng 1 credit với giọng Adam ([D-006](../../../../Docs/Decisions/D-006_use-elevenlabs-starter-for-pilot.md)).
- Kịch bản S-2 có 1.890 từ và 11.073 ký tự lời đọc, tức khoảng 5,86 ký tự mỗi từ (đếm trên văn bản).
- **Giả định:** tốc độ đọc 120 đến 150 từ mỗi phút (video ngủ đọc chậm, nên nghiêng về 120). Chưa đo với giọng Adam; đo được ngay nếu owner cho biết độ dài file âm thanh S-2 đã tạo.

| Tốc độ (giả định) | Ký tự mỗi phút | 1 giờ | 2 giờ | Starter đủ | Creator đủ | Pro đủ |
| :--- | :-: | :-: | :-: | :-: | :-: | :-: |
| 120 từ/phút | khoảng 703 | khoảng 42.200 | khoảng 84.400 | 43 phút/tháng | 2,9 giờ/tháng | 14,2 giờ/tháng |
| 140 từ/phút | khoảng 820 | khoảng 49.200 | khoảng 98.400 | 37 phút/tháng | 2,5 giờ/tháng | 12,2 giờ/tháng |
| 150 từ/phút | khoảng 879 | khoảng 52.700 | khoảng 105.500 | 34 phút/tháng | 2,3 giờ/tháng | 11,4 giờ/tháng |

Số trên chưa tính lần tạo lại; owner từng ghi nhận lần thử đầu tốn credit nhiều hơn số ký tự vì tạo hai bản mẫu (chat 2026-11-02), nên chi phí thật cao hơn.

**Hệ quả cho cách làm:**
- Một video 1 giờ mỗi tuần (khoảng 4,3 giờ mỗi tháng) vượt gói Creator và cần gói Pro, 99 USD/tháng (ước tính).
- Một video 30 đến 45 phút mỗi tuần (khoảng 2,2 đến 3,2 giờ mỗi tháng) nằm sát mức gói Creator, 22 USD/tháng.
- Lời đọc 1 giờ là khoảng 7.200 đến 9.000 từ, gấp 4 đến 5 lần S-2: công viết và kiểm dữ kiện tăng theo.
- Nghe lại để kiểm: owner ước tính 12 phút nghe lại cho phần S-2 (S-4), tức gần bằng thời lượng; video 1 giờ cần khoảng 1 giờ nghe lại.
- Ngân sách C2 chưa chốt (Q-002), nên chưa kết luận đạt hay không đạt; đây là đầu vào cho quyết định ngân sách.

**Kết luận F:** chi phí giọng không loại ngách, nhưng ép chọn độ dài và nhịp đăng: video 30 đến 45 phút với gói Creator, hoặc 1 giờ trở lên với gói Pro. Số thật đo ở De-risk.

## 5. Proposed solution bundles
Chưa đề xuất: cần EPIC-003C đến G.

## 6. Verification
Đo được trước khi đăng: độ phủ tiếng Anh, kho truyện, chi phí lời đọc, giờ làm bài thử. Chỉ đo được sau khi đăng: giữ chân, RPM, tỷ lệ người xem ở Global Tier 1.

## 7. Findings and the unknowns for De-risk
| ID | Finding or unknown | Effect | Proved by |
| :--- | :--- | :--- | :--- |
| DS-1 | Truyện Việt Nam kể bằng tiếng Anh cho người lớn gần như chưa có: 37 video dài tiêu đề tiếng Anh cho 20 truyện, phần lớn là phim và hoạt hình của hãng Việt Nam (SRC-91). | Khoảng trống cung thật | EPIC-003A |
| DS-2 | Mảng video để ngủ có nhu cầu lớn và kênh lớn; truyện Việt Nam trong mảng này mới có một kênh nhỏ với video cao nhất 94.430 (SRC-92, SRC-93). | Có chỗ, nhưng nhu cầu riêng cho truyện Việt chưa chứng minh | EPIC-003B, bài thử |
| DS-3 | Nhu cầu tiếng Anh theo từng truyện chưa đo; lượt xem tiếng Việt chỉ cho thấy truyện nổi tiếng. | Chưa biết khán giả tiếng Anh lớn tới đâu | De-risk (bài thử) |
| DS-4 | Kho truyện theo tuyển tập chưa đếm. | R-10 chưa trả lời | EPIC-003A |
| DS-5 | Không có quy tắc nào cấm ngách; rủi ro rập khuôn (SRC-5) và made for kids (SRC-86, SRC-95) là rủi ro thiết kế; giọng AI kể truyện không thuộc nhóm bắt buộc khai báo; khai báo không làm giảm quyền kiếm tiền (SRC-6). | Cần quy chuẩn riêng của ngách và kiểm bằng bài thử thật | Plan, De-risk |
| DS-6 | Ước tính: 1 giờ lời đọc khoảng 42.000 đến 53.000 ký tự; mỗi tuần một video 1 giờ cần gói Pro 99 USD/tháng, video 30 đến 45 phút vừa gói Creator 22 USD/tháng (SRC-94; tốc độ đọc là giả định). | Ép chọn độ dài và nhịp đăng; đầu vào cho Q-002 | De-risk (đo tốc độ đọc và giờ làm) |

## Sources
SRC-5, SRC-6, SRC-73, SRC-86, SRC-88, SRC-90, SRC-91, SRC-92, SRC-93, SRC-94, SRC-95; đăng ký ở [Docs/README.md §7](../../../../Docs/README.md).
