# Nền tảng, điều kiện kiếm tiền theo quốc gia và dữ liệu chứng minh ngách

**Phiên bản:** 0.1 (2026-11-04) · **Phase:** Discover · **Nguồn:** mã SRC đăng ký ở [Docs/README.md §7](../../../../README.md), bản lưu ở [Docs/Evidence](../../../../Evidence/README.md)

## At a glance
| | |
| :--- | :--- |
| Vấn đề | Owner muốn có bằng chứng thành công sớm hơn YouTube video dài, và cân nhắc TikTok trước, YouTube sau khi có tiền từ TikTok (SRC-116) |
| Phát hiện chính | Chương trình trả tiền theo lượt xem tùy **nơi người làm sống**, không tùy nơi khán giả xem. Owner ở Việt Nam (SRC-116): YouTube Partner Program mở ở Việt Nam (SRC-114); TikTok Creator Rewards không mở (SRC-113); Spotify Partner Program không mở (SRC-115) |
| Hệ quả | TikTok ở Việt Nam là nơi đo phản ứng khán giả nhanh, không phải nguồn tiền theo lượt xem. Nguồn tiền đã xác nhận cho owner là YouTube, kể cả YouTube Shorts |
| Chưa làm | Facebook, Instagram, Snapchat chưa có trang chính thức xác nhận cho Việt Nam; chính sách nội dung AI của TikTok và Meta chưa đọc; ngưỡng của các chỉ số §4 chỉ là ví dụ |
| Chờ | Owner duyệt cách định nghĩa "ngách thành công" (§4) và hướng nền tảng (§5) trước khi viết lại Clarify |
| Tiếp theo | Viết lại Clarify (P1, O1, AC1, G mới), Approach và rủi ro, sau khi owner duyệt |

---

## 1. Câu hỏi
1. Nền tảng nào trả tiền cho một người sống ở Việt Nam, với ngưỡng nào?
2. Nền tảng nào cho phản hồi khán giả nhanh nhất cho một kênh mới?
3. Dữ liệu nào chứng minh một ngách thành công trước khi có tiền?

## 2. Nền tảng và điều kiện (kiểm tra 2026-11-04)
| Nền tảng | Người sống ở Việt Nam được trả tiền theo lượt xem? | Ngưỡng | Độ tin |
| :--- | :--- | :--- | :--- |
| YouTube (video dài và Shorts) | Có: Việt Nam nằm trong danh sách nơi đăng ký được Partner Program | 1.000 sub và 4.000 giờ xem trong 12 tháng, hoặc 1.000 sub và 10 triệu lượt xem Shorts trong 90 ngày | Fact, SRC-114, SRC-3 |
| TikTok | Không: Creator Rewards chỉ mở cho người ở Mỹ, Anh, Đức, Nhật, Hàn, Pháp, Mexico, Brazil, tài khoản đăng ký ở đó | 18 tuổi, 10.000 follower, 100.000 lượt xem trong 30 ngày; video trên 1 phút; lượt xem hợp lệ từ 5 giây | Fact, SRC-113 |
| TikTok, các cách khác | Quà LIVE, TikTok Shop affiliate, Subscription: theo blog | Quà LIVE khoảng 1.000 follower | Assumption, SRC-119 (blog) |
| Facebook | Chưa rõ: blog nói chương trình gộp đang mở dần theo nước, không nêu Việt Nam | Khoảng 10.000 follower, 5 video trong 30 ngày | Assumption, SRC-117 (blog) |
| Spotify (podcast có video) | Không: cần địa chỉ pháp lý ở thị trường được liệt kê | 3 tập; 2.000 giờ nghe và 1.000 người nghe trong 30 ngày | Fact, SRC-115 |
| Snapchat | Chưa rõ; chương trình theo lời mời | 50.000 follower, 15.000 giờ xem trong 28 ngày | Assumption, SRC-118 (blog) |
| Instagram | Chưa kiểm | — | `TODO → Discover phase` |

Dùng VPN hoặc đăng ký tài khoản ở nước khác để vào một chương trình không mở cho Việt Nam là trái điều kiện của chương trình (SRC-113: "you must be based in one of these countries"). Dự án không làm cách này.

## 3. Hệ quả cho dự án
1. **"TikTok lấy tiền trước" không dùng được cho owner ở Việt Nam**, theo SRC-113 tại ngày kiểm tra. Danh sách nước có thể đổi; kiểm lại trong TikTok Studio trước mỗi gate.
2. **YouTube Shorts là YouTube bản video ngắn** và có ngưỡng kiếm tiền riêng (SRC-3). "YouTube để sau" không bắt buộc phải là "video ngắn để sau".
3. **Một video dọc 1 đến 3 phút có thể đăng lên nhiều nền tảng.** TikTok cho phản hồi nhanh; YouTube Shorts vừa đo vừa tính vào ngưỡng kiếm tiền. Giờ làm thêm cho mỗi nền tảng và việc logo của nền tảng khác trên video có làm giảm đề xuất hay không: chưa đo, `TODO → De-risk phase`.
4. **Ngách đang đề xuất phải chấm lại.** Nhóm 1 ([Candidate-Comparison](Candidate-Comparison-2026-11.md)) là định dạng kể chậm dài trên 1 giờ, không hợp video ngắn. Cần thêm tiêu chí cho video ngắn vào [Niche-Criteria](../Frameworks/Niche-Criteria.md) sau khi owner duyệt hướng, `TODO → Discover phase`.

## 4. Dữ liệu chứng minh một ngách thành công (đề xuất)
Một video nhiều lượt xem có thể chỉ là may. Một ngách thành công là ngách **lặp lại được**: nhiều video liên tiếp giữ được người xem, và người xem quay lại. Vì vậy chỉ số được đọc theo **trung vị của một loạt video**, không theo video tốt nhất. Ngưỡng dưới đây là ví dụ (`e.g.`), owner chốt ở Plan; không có nguồn nào công bố ngưỡng chuẩn.

| ID | Chỉ số | Đo cái gì | Ngưỡng ví dụ |
| :--- | :--- | :--- | :--- |
| KPI-1 | Tỷ lệ ở lại sau giây đầu: "Viewed vs. swiped away" trên YouTube Shorts; lượt xem hợp lệ từ 5 giây trên TikTok (SRC-113) | Câu mở và chủ đề có giữ được người lướt qua không | e.g. trung vị ≥ 70% |
| KPI-2 | Phần trăm thời lượng được xem trung bình; tỷ lệ xem hết | Câu chuyện có giữ người xem tới cuối không | e.g. trung vị ≥ 50% thời lượng |
| KPI-3 | Follower hoặc sub mới trên 1.000 lượt xem | Người xem có muốn xem tiếp ngách này không, tức nhu cầu lặp lại | e.g. ≥ 5 |
| KPI-4 | Chia sẻ và lưu trên 1.000 lượt xem | Nội dung có giá trị để giữ hoặc gửi người khác không | e.g. ≥ 10 |
| KPI-5 | Độ đều: tỷ lệ video trong loạt đạt KPI-1 và KPI-2 | Thành công đến từ ngách hay từ một video may | e.g. ≥ 60% của 20 video |
| KPI-6 | Khớp giữa nền tảng: cùng video đạt KPI-1, KPI-2 trên ít nhất hai nền tảng | Tín hiệu là của ngách, không phải của một thuật toán | e.g. 2 trên 3 nền tảng |
| KPI-7 | Giờ làm mỗi video | Owner làm đều được trong 14 giờ một tuần (C3) không | e.g. ≤ 3 giờ cho video ngắn |
| KPI-8 | Đà tới ngưỡng tiền: lượt xem Shorts trong 90 ngày và số sub so với ngưỡng YouTube (SRC-3) | Bao lâu nữa có đồng tiền đầu tiên | Tính dự báo; không đặt ngưỡng |

**Cách đọc:**
- **Chứng minh ngách:** sau một loạt (e.g. 20 video trong 6 đến 8 tuần), KPI-1 đến KPI-6 đạt ngưỡng thì ngách có tín hiệu. KPI-7 không đạt thì ngách đúng nhưng cách làm chưa bền.
- **Chứng minh tiền:** KPI-8. Với owner ở Việt Nam, đồng tiền theo lượt xem đầu tiên chỉ đến từ YouTube (§2).
- **Dừng hoặc đổi:** sau một loạt mà KPI-1 hoặc KPI-3 dưới ngưỡng, đổi **một** thứ (câu mở, chủ đề trong ngách, hoặc ngách) rồi đo lại, không đổi nhiều thứ cùng lúc.
- **Đồng tiền đầu tiên không dùng làm bằng chứng sớm.** Nó đến sau ngưỡng 1.000 sub nên chậm; một khoản tiền nhỏ từ affiliate hay quà LIVE không nói ngách có lặp lại được hay không.

Định nghĩa các chỉ số đọc từ thẻ phân tích của từng nền tảng; trang hướng dẫn chính thức về "Viewed vs. swiped away" chưa tải được, `TODO → Discover phase`. Chỉ số giữ chân 30 giây đầu của video dài đã có ở [Growth-Signals](Growth-Signals.md) (SRC-56).

## 5. Hướng nền tảng đề xuất cho owner duyệt
| Phương án | Nội dung | Đánh giá |
| :--- | :--- | :--- |
| A. Chỉ TikTok, kiếm tiền bằng Creator Rewards | Như ý ban đầu | Không làm được khi owner ở Việt Nam (SRC-113, SRC-116) |
| **B. Video ngắn trên nhiều nền tảng trước (đề xuất)** | Một video dọc 1 đến 3 phút đăng TikTok, YouTube Shorts và Facebook Reels; chứng minh ngách bằng §4; tiền đầu tiên từ YouTube; video dài, podcast làm sau khi có tiền | Không tốn thêm tiền; dùng lại giọng đã mua (D-006); giờ đăng thêm chưa đo |
| C. TikTok Việt Nam, kiếm tiền bằng affiliate | Nội dung tiếng Việt, bán hàng | Đổi gần như toàn bộ dự án (ngôn ngữ, ngách, mô hình tiền) |

Đây là thay đổi phạm vi dự án: owner quyết. Khi owner duyệt, Clarify được viết lại: P1 (cần bằng chứng sớm), O1 và AC1 tách mốc chứng minh và mốc tiền, vùng chưa rõ mới về nền tảng và định nghĩa thành công (G2 ngôn ngữ, G3 định dạng, G6 nguồn thu đã có sẵn), C5 thêm chính sách TikTok và Meta.

## Sources
- **SRC-3:** YouTube Help, YPP overview & eligibility.
- **SRC-56:** YouTube Help, key moments for audience retention.
- **SRC-113:** TikTok Creator Academy, "Creator Rewards Program" (kiểm tra 2026-11-04).
- **SRC-114:** YouTube Help, "YouTube Partner Program availability" (kiểm tra 2026-11-04).
- **SRC-115:** Spotify for Creators, "Spotify Partner Program" (kiểm tra 2026-11-04).
- **SRC-116:** Owner trong chat, 2026-11-04.
- **SRC-117, SRC-118, SRC-119:** blog bên thứ ba về Facebook, Snapchat, TikTok (chưa kiểm chứng, chỉ là Assumption).
