# Nền tảng, điều kiện kiếm tiền theo quốc gia và dữ liệu chứng minh ngách

**Phiên bản:** 0.1 (2026-11-04) · **Phase:** Discover · **Nguồn:** mã SRC đăng ký ở [Docs/README.md §7](../../../../README.md), bản lưu ở [Docs/Evidence](../../../../Evidence/README.md)

## At a glance
| | |
| :--- | :--- |
| Vấn đề | Owner muốn có bằng chứng thành công sớm hơn YouTube video dài, và cân nhắc TikTok trước, YouTube sau khi có tiền từ TikTok (SRC-116) |
| Phát hiện chính | Chương trình trả tiền theo lượt xem tùy **nơi người làm sống**, không tùy nơi khán giả xem. Owner ở Việt Nam (SRC-116): YouTube Partner Program mở ở Việt Nam (SRC-114); TikTok Creator Rewards không mở (SRC-113); Spotify Partner Program không mở (SRC-115) |
| Hệ quả | TikTok ở Việt Nam là nơi đo phản ứng khán giả nhanh, không phải nguồn tiền theo lượt xem. Nguồn tiền đã xác nhận cho owner là YouTube, kể cả YouTube Shorts |
| Chưa làm | Facebook, Instagram, Snapchat chưa có trang chính thức xác nhận cho Việt Nam; chính sách nội dung AI của TikTok và Meta chưa đọc |
| Dùng ở | [Chiến lược kiểm chứng](../Frameworks/Validation-Strategy.md), dùng chung cho mọi ngách |
| Tiếp theo | Viết lại Clarify (P1, O1, AC1, G mới), Approach và rủi ro, sau khi owner duyệt |

---

## 1. Câu hỏi
1. Nền tảng nào trả tiền cho một người sống ở Việt Nam, với ngưỡng nào?
2. Nền tảng nào cho phản hồi khán giả nhanh nhất cho một kênh mới?
3. Dữ liệu nào chứng minh một ngách thành công trước khi có tiền? Trả lời ở [Chiến lược kiểm chứng](../Frameworks/Validation-Strategy.md) §4.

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
4. **Mọi ngách đưa vào kiểm chứng phải làm được video ngắn.** Tiêu chí này thuộc [Niche-Criteria](../Frameworks/Niche-Criteria.md), thêm sau khi owner duyệt, `TODO → Discover phase`; ứng viên nào chấm lại là việc của ngách đó.

## 4. Chiến lược kiểm chứng
Cách dùng các dữ kiện trên để kiểm chứng một ngách, áp dụng cho mọi ngách, nằm ở [Chiến lược kiểm chứng](../Frameworks/Validation-Strategy.md): loạt video ngắn đăng nhiều nền tảng, chỉ số KPI-1 đến KPI-8, quy tắc giữ, chỉnh hoặc bỏ ngách. Phương án A (chỉ TikTok, lấy tiền từ Creator Rewards) bị loại vì SRC-113 và SRC-116; phương án C (TikTok Việt Nam, affiliate tiếng Việt) đổi gần như toàn bộ dự án và không được đề xuất.

## Sources
- **SRC-3:** YouTube Help, YPP overview & eligibility.
- **SRC-113:** TikTok Creator Academy, "Creator Rewards Program" (kiểm tra 2026-11-04).
- **SRC-114:** YouTube Help, "YouTube Partner Program availability" (kiểm tra 2026-11-04).
- **SRC-115:** Spotify for Creators, "Spotify Partner Program" (kiểm tra 2026-11-04).
- **SRC-116:** Owner trong chat, 2026-11-04.
- **SRC-117, SRC-118, SRC-119:** blog bên thứ ba về Facebook, Snapchat, TikTok (chưa kiểm chứng, chỉ là Assumption).
