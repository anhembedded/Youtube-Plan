# Kiểm chất lượng dữ liệu các phần làm ngày 2026-11-04

**Phiên bản:** 1.0 (2026-11-04) · **Phạm vi:** [Nền tảng và kiếm tiền](Platforms-and-Monetization-2026-11.md), [Chiến lược kiểm chứng](../Frameworks/Validation-Strategy.md), [So sánh ứng viên](Candidate-Comparison-2026-11.md) phần 1 và phần 4, Clarify C5 · **Nguồn:** mã SRC ở [Docs/README.md §7](../../../../README.md)

## At a glance
| | |
| :--- | :--- |
| Cách kiểm | Mỗi dữ liệu được xếp mức theo loại thông tin, rồi kiểm số bước tương ứng (9 bước: định nghĩa, nguồn, độ chính xác, độ đại diện, giả định, biến gây nhiễu, cách thu thập, bối cảnh, giới hạn) và năm thiên lệch: chọn mẫu, đo lường, kẻ sống sót, không phản hồi, mỏ neo |
| Kết quả | Dữ kiện chính sách và danh sách nước giữ là Fact, kèm lưu ý trang có thể khác theo vùng. Ba blog về kiếm tiền là **không đáng tin**. Ngưỡng KPI ví dụ bị **thiên lệch mỏ neo** và thiếu biến gây nhiễu. Bảng chấm ứng viên phần 4 có **một ô sai bằng chứng** (N2, CR-44) và là nhận định của một người chấm |
| Đã sửa | N2 CR-44 từ ✅ xuống 🟡; thêm cách ghi biến gây nhiễu cho mỗi video thử; ngưỡng KPI chỉ đặt sau khi có số đo nền; ghi chú lưu ý vào từng tài liệu |
| Không đổi | Hướng D-012 (kiểm chứng bằng video ngắn, tiền từ YouTube) và kết luận "TikTok không trả tiền theo lượt xem cho người ở Việt Nam" |

---

## 1. Mức kiểm theo loại thông tin
| Mức | Loại thông tin | Kiểm |
| :--- | :--- | :--- |
| 0 | Lời owner; văn bản chính sách trên trang chính thức | Định nghĩa, nguồn, bối cảnh (ngày, vùng), giới hạn |
| 1 | Một dữ kiện từ nguồn thứ cấp đáng tin | Thêm độ chính xác |
| 2 | Số liệu, thống kê, số đo (kể cả số đo của dự án) | Cả 9 bước và 5 thiên lệch |
| 3 | Nhận định chuyển thành điểm hay xếp hạng | Định nghĩa, giả định, biến gây nhiễu, giới hạn; ai chấm và có biết trước đáp án không |

## 2. Kết quả từng mục
| Mục | Mức | Thiên lệch hoặc bước không đạt | Hệ quả |
| :--- | :-: | :--- | :--- |
| Danh sách nước của TikTok, YouTube, Spotify (SRC-113, SRC-114, SRC-115) | 0 | Đo lường: trang TikTok tải về được hiển thị cho vùng Mỹ (dữ liệu trang ghi mã nước US); trang không ghi ngày cập nhật | Giữ là Fact tại ngày kiểm; kiểm lại trong TikTok Studio khi có tài khoản ở Việt Nam |
| Chính sách AI và nguyên bản (SRC-120 đến SRC-123) | 0 | Bối cảnh: SRC-122 là bài thông báo 2025 chỉ áp cho Facebook; SRC-123 là bài 2024, có thể đã cũ | Giữ là Fact kèm ngày; kiểm lại trước khi đăng video thử |
| Ba blog về Facebook, Snapchat, TikTok ở Việt Nam (SRC-117, SRC-118, SRC-119) | 2 | Nguồn (bên bán công cụ hoặc dịch vụ); độ chính xác (các blog cho danh sách nước khác nhau); chọn mẫu không rõ | **Không đáng tin**: không dùng để chấm, đặt chỉ tiêu hay quyết định |
| Ngưỡng ví dụ của KPI-1 đến KPI-7 | 3 | Mỏ neo: các con số do trợ lý đặt, sẽ kéo con số chốt ở Plan về gần chúng; kẻ sống sót: các "ngưỡng tốt" trên mạng (e.g. 75–80% ở lại) do kênh thành công công bố; giả định: chưa có số đo nền của dự án | Ngưỡng chỉ đặt sau khi có số đo nền (§3); con số e.g. không dùng để kết luận |
| Đọc kết quả loạt thử | 2 | Biến gây nhiễu: tuổi tài khoản (video đầu của kênh mới có thể được phân phối ít), giờ và ngày đăng, thứ tự chủ đề (ý hay nhất thường làm trước), lời kêu gọi follow trong video (đẩy KPI-3), khác biệt khán giả giữa nền tảng (KPI-6); không phản hồi: người bình luận tự chọn (A6); cỡ mẫu 20 video còn nhiễu | Mỗi video ghi kèm các biến này (§3); so hai ứng viên trong cùng điều kiện |
| So sánh ứng viên phần 4 (CR-42 đến CR-44) | 3 | Đo lường: một người chấm, đã biết xếp hạng cũ (mỏ neo); độ chính xác: ô N2 CR-44 ✅ dựa trên số ảnh Met đếm cho chủ đề Việt Nam ở EPIC-003, không phải kho của N2 | N2 CR-44 xuống 🟡 (chưa đếm); N2 không còn là ứng viên duy nhất không có ô 🟡 |
| Tìm kiếm YouTube làm bằng chứng cho CR-31, CR-32 (SRC-91, SRC-110, SRC-112) | 2 | Chọn mẫu: chỉ trang kết quả đầu, vùng Mỹ (`gl=US`), không đăng nhập; đo lường: câu truy vấn do trợ lý chọn; kẻ sống sót: CR-32 (chủ đề kế bên có video trên 100.000 lượt) chỉ thấy video thắng, không thấy kênh cùng chủ đề đã thất bại | Ô CR-31, CR-32 là tín hiệu, không phải chứng minh; giữ mức nhưng không ô nào được nâng lên chỉ nhờ tìm kiếm |
| Ngưỡng YouTube (C5 a, SRC-3, SRC-4) | 0 | Không | Giữ |
| Tiền đề của chiến lược: tín hiệu video ngắn dự báo việc đạt ngưỡng YouTube | 3 | Giả định: quan hệ nhân quả chưa chứng minh | Đã là A9 và R-12; theo dõi bằng KPI-8 |

## 3. Sửa đổi đã làm
1. **Ngưỡng KPI theo số đo nền.** Ở [Chiến lược kiểm chứng §4](../Frameworks/Validation-Strategy.md): ngưỡng chính thức đặt ở Plan từ số đo của video thử và loạt đầu, không từ con số ví dụ hay "chuẩn" trên mạng.
2. **Ghi biến gây nhiễu cho từng video.** Ở [Chiến lược kiểm chứng §3](../Frameworks/Validation-Strategy.md): ngày và giờ đăng, tuổi tài khoản, có lời kêu gọi follow không, thứ tự trong loạt.
3. **So hai ứng viên công bằng.** Hai ứng viên chạy cùng khoảng thời gian, cùng nhịp đăng, cùng cách viết câu mở; nên dùng tài khoản riêng hay chung là `TODO → De-risk phase`.
4. **Sửa bảng ứng viên.** [So sánh ứng viên](Candidate-Comparison-2026-11.md) phần 4: N2 CR-44 🟡; thêm ghi chú kiểm dữ liệu cho phần 1 và phần 4.
5. **Ghi lưu ý vùng hiển thị** ở [Nền tảng và kiếm tiền §2](Platforms-and-Monetization-2026-11.md).

## 4. Giới hạn của lần kiểm này
Lần kiểm do chính người đã làm các phần trên thực hiện, nên vẫn có thể bỏ sót. Các mục cũ hơn (sàng lọc ngách, EPIC-003) chưa được kiểm lại theo cách này, `TODO → Discover phase` khi một ứng viên của chúng được chọn làm video thử.

## Sources
- **SRC-3, SRC-4:** YouTube Help, ngưỡng YPP.
- **SRC-91, SRC-110, SRC-112:** tìm kiếm công khai của YouTube do trợ lý đo.
- **SRC-113 đến SRC-115, SRC-120 đến SRC-123:** trang chính thức của TikTok, YouTube, Spotify, Meta (kiểm tra 2026-11-04).
- **SRC-117 đến SRC-119:** blog bên thứ ba.
