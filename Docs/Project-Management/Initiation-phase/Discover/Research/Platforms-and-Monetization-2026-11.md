# Nền tảng, điều kiện kiếm tiền theo quốc gia và dữ liệu chứng minh ngách

**Phiên bản:** 0.1 (2026-11-04) · **Phase:** Discover · **Nguồn:** mã SRC đăng ký ở [Docs/README.md §7](../../../../README.md), bản lưu ở [Docs/Evidence](../../../../Evidence/README.md)

## At a glance
| | |
| :--- | :--- |
| Vấn đề | Owner muốn có bằng chứng thành công sớm hơn YouTube video dài, và cân nhắc TikTok trước, YouTube sau khi có tiền từ TikTok (SRC-116) |
| Phát hiện chính | Chương trình trả tiền theo lượt xem tùy **nơi người làm sống**, không tùy nơi khán giả xem. Owner ở Việt Nam (SRC-116): YouTube Partner Program mở ở Việt Nam (SRC-114); TikTok Creator Rewards không mở (SRC-113); Spotify Partner Program không mở (SRC-115) |
| Hệ quả | TikTok ở Việt Nam là nơi đo phản ứng khán giả nhanh, không phải nguồn tiền theo lượt xem. Nguồn tiền đã xác nhận cho owner là YouTube, kể cả YouTube Shorts |
| Chưa làm | Facebook, Instagram, Snapchat chưa có trang chính thức xác nhận kiếm tiền cho Việt Nam |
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

### 2a. Chính sách nội dung AI và nguyên bản (kiểm tra 2026-11-04)
| Nền tảng | Khai báo AI | Nội dung không nguyên bản | Nguồn |
| :--- | :--- | :--- | :--- |
| YouTube | Nội dung AI trông như thật phải khai báo | Không kiếm tiền được nếu dùng lại nội dung không biến đổi đáng kể, hoặc sản xuất hàng loạt theo template | SRC-5, SRC-6 |
| TikTok | Người hoặc cảnh trông như thật phải khai báo; giọng TTS chung (không phải giọng nhận ra được của người nổi tiếng) và phong cách nghệ thuật thì không cần | Nội dung chép, tái dùng không biên tập, ghép nhiều nguồn ít giá trị thêm, có watermark hoặc logo của người khác: có thể bị loại khỏi For You | SRC-120, SRC-121 |
| Facebook | Nhãn "AI info" khi phát hiện tín hiệu AI hoặc người đăng tự khai báo | Dùng lại nội dung người khác nhiều lần: mất kiếm tiền một thời gian, giảm phân phối; tránh watermark bên thứ ba, nội dung lộ rõ là tái chế từ app khác, video quá ngắn ít giá trị | SRC-122, SRC-123 |

Hệ quả: một video tự làm đăng ở ba nơi không vi phạm các chính sách trên, với điều kiện file đăng sạch logo nền tảng và hình AI trông như thật được khai báo. Giọng ElevenLabs "Adam" là giọng có sẵn của nhà cung cấp, không phải giọng của một người nổi tiếng; xếp vào "TTS chung" của SRC-120 là Assumption, kiểm lại khi đăng video thử.

**Kiểm dữ liệu** ([Kiểm chất lượng dữ liệu](Data-Quality-Review-2026-11-04.md)): trang TikTok tải về hiển thị cho vùng Mỹ và không ghi ngày cập nhật; kết luận giữ là Fact tại ngày kiểm, kiểm lại trong TikTok Studio khi có tài khoản ở Việt Nam. Ba blog (SRC-117 đến SRC-119) mâu thuẫn nhau về danh sách nước: không đáng tin, không dùng để quyết.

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
- **SRC-5, SRC-6:** YouTube Help, chính sách kiếm tiền và khai báo AI.
- **SRC-120, SRC-121:** TikTok Creator Academy, nhãn AI và chính sách nguyên bản (kiểm tra 2026-11-04).
- **SRC-122, SRC-123:** Meta, nội dung không nguyên bản và nhãn AI (kiểm tra 2026-11-04).
- **SRC-117, SRC-118, SRC-119:** blog bên thứ ba về Facebook, Snapchat, TikTok (chưa kiểm chứng, chỉ là Assumption).
