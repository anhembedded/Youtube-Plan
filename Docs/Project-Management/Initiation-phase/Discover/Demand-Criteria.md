# Tiêu chí tìm chủ đề theo nhu cầu (dùng chung cho mọi ngách)

**Phiên bản:** 0.1 (2026-11-03) · **Dùng ở:** [Sàng lọc §2.9](Niche-Screening-2026-11.md) · **Bổ sung cho:** ma trận 5 trụ cột ở [Discover §2.6](Discover.md)

## At a glance
| | |
| :--- | :--- |
| Mục đích | Tìm chủ đề **chưa có người làm** nhưng có nhu cầu thật, bằng cách đi từ nhu cầu của con người và xã hội tới chủ đề, thay vì đi từ chủ đề đang hot |
| Gồm | Nhu cầu có nguồn (§1), tiêu chí CR-30 đến CR-37 (§2), cách đo (§3), giới hạn (§4) |
| Giới hạn chính | Không tiêu chí nào dự báo được "bùng nổ". Tiêu chí chỉ cho biết: nhu cầu có thật, chỗ còn trống, và kênh của mình có làm được không |
| Tiếp theo | Áp dụng cho từng chủ đề ứng viên; chủ đề đạt thì mở thư mục ngách và epic Discover riêng |

## 1. Nhu cầu có nguồn
| ID | Nhu cầu | Bằng chứng |
| :--- | :--- | :--- |
| ND-1 | Người xem dùng truyền thông để: biết thông tin, tìm bản thân (identity), có quan hệ với nhân vật, giải trí, thoát khỏi áp lực; các nghiên cứu sau thêm thư giãn và tìm kiếm thông tin | Fact, SRC-108 (lý thuyết sử dụng và hài lòng, Katz, Blumler, Gurevitch 1974; McQuail và cộng sự) |
| ND-2 | Ba nhu cầu tâm lý cơ bản: tự chủ, năng lực, gắn kết | Fact, SRC-109 (thuyết tự quyết, Deci và Ryan) |
| ND-3 | Cô đơn: khoảng 1 trên 6 người trên thế giới; cao nhất ở thanh thiếu niên và người trẻ (khoảng 1 trên 5); liên quan khoảng 871.000 ca tử vong mỗi năm | Fact, SRC-105 (WHO, 30/6/2025) |
| ND-4 | Hoài niệm làm tăng cảm nhận được hỗ trợ xã hội và bù lại phần nào cảm giác cô đơn | Fact, SRC-107 (APS tóm tắt nghiên cứu Zhou và cộng sự, 2008, *Psychological Science*) |
| ND-5 | Lo lắng về AI: 50% người lớn ở Mỹ lo nhiều hơn hào hứng về AI trong đời sống (tăng từ 37% năm 2021); 50% cho rằng AI sẽ làm kém đi khả năng tạo quan hệ có ý nghĩa | Fact, SRC-106 (Pew Research Center, khảo sát 9 đến 15/6/2025) |
| ND-6 | Nhu cầu nghe để ngủ và thư giãn rất lớn trên YouTube | Fact, SRC-88, SRC-92 (số đo của dự án) |

Mô hình "limbic" và các khẳng định tâm lý cũ của dự án đã bị đánh giá lại ([System Thinking §3.4](System-Thinking.md)); bảng trên chỉ dùng những gì có nguồn.

## 2. Tiêu chí
| ID | Tiêu chí | Đạt khi | Đo bằng |
| :--- | :--- | :--- | :--- |
| CR-30 | Chạm một nhu cầu có nguồn | Chủ đề phục vụ ít nhất một ND-1 đến ND-6, nói rõ cái nào | Lập luận, đối chiếu §1 |
| CR-31 | Cung đúng chủ đề còn trống | Truy vấn đúng chủ đề cho kết quả lạc đề hoặc ít video dài liên quan | YouTube (công cụ đo), đọc tiêu đề kết quả |
| CR-32 | Nhu cầu kế bên đã được chứng minh | Chủ đề gần kề (cùng nhu cầu, khác nội dung) có video trên 100.000 lượt | YouTube |
| CR-33 | Lợi thế khó sao chép của owner | Owner đọc được nguồn mà đa số kênh tiếng Anh không đọc được, hoặc có góc nhìn người trong cuộc | Lập luận |
| CR-34 | Kho nguồn và quyền | Đủ nguồn cho ít nhất vài chục video; quyền đọc được (miền công cộng hoặc chỉ dùng dữ kiện) | Đếm, đọc giấy phép |
| CR-35 | Hình không cần tư liệu khó | Không cần toạ độ chính xác hay ảnh của người khác chưa có giấy phép | Lập luận, nguồn hình |
| CR-36 | An toàn chính sách và người thật | Không vướng made for kids, nội dung rập khuôn, bạo lực, người thật còn sống bị hại | SRC-5, SRC-6, SRC-73, SRC-86 |
| CR-37 | Hợp năng lực một người, giọng AI | Làm được trong C3; người xem không đòi mặt người hay chuyên gia có tên tuổi | Lập luận; đo ở De-risk |

## 3. Cách đo
1. Mỗi chủ đề ứng viên: 3 truy vấn tiếng Anh đúng chủ đề, chạy bằng [youtube_search.py](../../../../.github/scripts/youtube_search.py).
2. Đọc tiêu đề các kết quả đầu: nếu video nhiều lượt xem nhất **lạc đề** (ví dụ hỏi "đời sống làng Việt 1930" mà ra video du lịch), đó là dấu hiệu cung đúng chủ đề còn trống (CR-31).
3. Ghi nhu cầu kế bên có nguồn (CR-32).
4. Chấm từng tiêu chí: đạt, chưa đạt, chưa biết; không cộng điểm.

## 4. Giới hạn
- Tìm kiếm YouTube bị cá nhân hóa; không đo được lượt tìm kiếm thật.
- "Cung trống" có thể vì không ai muốn xem; CR-32 chỉ là chỉ báo gián tiếp. Bằng chứng duy nhất là đăng thử.
- Các nghiên cứu ở §1 đo trên người nói chung, không đo trên khán giả YouTube của một chủ đề.
