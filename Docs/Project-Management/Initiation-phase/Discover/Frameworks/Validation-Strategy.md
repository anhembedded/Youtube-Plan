# Chiến lược kiểm chứng ngách bằng video ngắn

**Phiên bản:** 0.1 (2026-11-04), đề xuất, chờ owner duyệt · **Phase:** Discover · **Nguồn:** mã SRC đăng ký ở [Docs/README.md §7](../../../../README.md); dữ kiện nền tảng ở [Nền tảng và kiếm tiền](../Research/Platforms-and-Monetization-2026-11.md)

## At a glance
| | |
| :--- | :--- |
| Vấn đề | Owner cần bằng chứng sớm rằng một ngách có khán giả, trước khi bỏ nhiều tháng cho video dài (SRC-116) |
| Là gì | Một quy trình kiểm chứng **dùng chung cho mọi ngách**: làm một loạt video ngắn, đăng nhiều nền tảng, đọc chỉ số KPI-1 đến KPI-8, rồi giữ, chỉnh hoặc bỏ ngách |
| Không làm | Không chọn ngách. Không định nghĩa tiêu chí ngách (nguồn duy nhất: [Niche-Criteria](Niche-Criteria.md)). Đổi ngách thì chạy lại quy trình này, quy trình không đổi |
| Giới hạn | Owner ở Việt Nam: tiền theo lượt xem chỉ đã xác nhận ở YouTube (SRC-114); TikTok Creator Rewards không mở (SRC-113). 14 giờ một tuần (C3). Không chi thêm tiền (C2) |
| Xong khi | Owner duyệt; các ngưỡng `e.g.` chốt ở Plan |
| Tiếp theo | Owner duyệt, rồi Clarify được viết lại theo chiến lược này |

---

## 1. Ý tưởng
Một ngách chỉ thành công khi **nhiều video liên tiếp** giữ được người xem và người xem muốn xem tiếp. Video ngắn cho câu trả lời trong vài tuần với chi phí thấp, nên được dùng để kiểm chứng trước. Video dài, podcast và các nguồn thu khác chỉ mở khi ngách đã qua kiểm chứng và có tiền.

## 1a. Vị trí trong các gate
Mỗi ngách đi qua các gate theo thứ tự, gate nào cũng tính riêng cho ngách đó ([Approach §5](../../Approach.md#5-gates-and-exit-criteria)):

| Gate | Việc của chiến lược này | Owner duyệt |
| :--- | :--- | :--- |
| 2 Discover | Discover sâu của ngách: đủ các mục của `Niche.md`, chấm đủ bốn lớp [Niche-Criteria](Niche-Criteria.md) | Có đưa ngách vào De-risk không |
| 3 De-risk | Video thử: kịch bản, dựng, đo giờ (KPI-7), kiểm chính sách, đăng thử; hai ngách có thể chạy cùng điều kiện để so | Kết quả video thử; có làm loạt thử không |
| 4 Plan | Chốt ngưỡng KPI và độ lớn loạt thử từ số đo video thử (G9) | Kế hoạch loạt thử |
| 5 Implement | Chạy loạt thử (§3) | Quyết định sau loạt (§5) |
| 6 Validate | Đối chiếu AC6, rồi AC1 | Nghiệm thu |

Muốn nhanh thì làm gọn việc bên trong một gate, không bỏ qua gate.

## 2. Đầu vào: ngách nào được đưa vào kiểm chứng
- Ngách đã qua Gate 2 của chính nó (Discover sâu, owner duyệt), nên đã qua lớp 0 (cổng) của [Niche-Criteria](Niche-Criteria.md) và có hồ sơ ở `Docs/Niches/<niche>/`.
- Ngách đạt CR-42 (trọn chuyện trong một video ngắn) của Niche-Criteria; CR-43 (câu mở) và CR-44 (nhịp đăng) được chấm trước, rồi đo bằng KPI-1 và KPI-7.

## 3. Loạt thử
| Phần | Nội dung |
| :--- | :--- |
| Đơn vị | Một loạt thử là một ngách, một định dạng, e.g. 20 video trong 6 đến 8 tuần |
| Video | Dọc, 1 đến 3 phút (TikTok chỉ tính video trên 1 phút cho chương trình trả tiền, SRC-113), kịch bản nguyên bản (C1) |
| Đăng ở | Cùng một file lên YouTube Shorts và Facebook Reels (TikTok bỏ ngày 2026-11-10, [D-046](../../../../Decisions/D-046_drop-tiktok-from-validation.md)). File xuất thẳng từ phần mềm dựng, không tải lại từ nền tảng khác: không có watermark hay logo nền tảng (SRC-121, SRC-122). Hình AI trông như thật phải khai báo (SRC-6, SRC-120, SRC-123) |
| Ghi lại | Mỗi video một dòng số liệu theo §4, ở `Videos/<topic>-<year>/Results.md` của ngách (dòng đầu `**Status:** Draft` hoặc `**Status:** Published`; trang trạng thái đếm video đã đăng theo dòng này), kèm các biến có thể gây nhiễu: ngày và giờ đăng, tuổi tài khoản, thứ tự trong loạt, có lời kêu gọi follow không |
| So hai ứng viên | Chạy cùng khoảng thời gian, cùng nhịp đăng, cùng cách viết câu mở; dùng tài khoản riêng hay chung: `TODO → De-risk phase` |
| Chỉ đổi một thứ | Trong một loạt chỉ đổi một biến (câu mở, chủ đề trong ngách, độ dài) để biết cái gì gây ra kết quả. Theo [D-233](../../../../Decisions/D-233_audience-first-packaging-system-standard.md), khi đọc kết quả từng video phải tách riêng theo bề mặt (`Search`, `Browse / Suggested`, `Shorts / Reels Feed`, chuyển tiếp phễu), ghi `PENDING` nếu thiếu mẫu, và **không** gộp việc đổi tiêu đề tuần tự thành thử nghiệm A/B ngẫu nhiên |

| Nền tảng | Vai trò trong kiểm chứng |
| :--- | :--- |
| TikTok | Đã bỏ khỏi kiểm chứng bản tiếng Anh (D-046): owner báo vướng ở Việt Nam; không phải nguồn tiền cho owner (SRC-113). Chỉ dùng cho bản tiếng Việt của AMN-8 (D-048), không tính vào KPI-6 |
| YouTube Shorts | Vừa đo, vừa tính vào ngưỡng kiếm tiền của YouTube (SRC-3, SRC-114) |
| Facebook Reels | Nền tảng thứ hai để so tín hiệu; kiếm tiền ở Việt Nam chưa xác nhận (SRC-117, Assumption) |

Giờ làm thêm khi đăng ba nơi và phân phối thật của video đăng chéo: chưa đo, `TODO → De-risk phase` (A8). Chính sách cả ba nền tảng không phạt việc đăng nội dung tự làm ở nhiều nơi; Meta cho đăng cùng nội dung lên các Page của mình (SRC-122).

## 4. Chỉ số
Mỗi chỉ số đọc theo **trung vị của loạt**, không theo video tốt nhất. Ngưỡng là ví dụ, owner chốt ở Plan; không nguồn nào công bố ngưỡng chuẩn.

Ngưỡng chính thức đặt từ số đo nền của video thử và loạt đầu, không từ con số ví dụ ở trên hay "ngưỡng tốt" trên mạng (do kênh thành công công bố). Khi đọc kết quả, tính tới các biến đã ghi ở §3: video đầu của tài khoản mới có thể được phân phối ít hơn, lời kêu gọi follow đẩy KPI-3, khán giả mỗi nền tảng khác nhau (KPI-6).

| ID | Chỉ số | Đo cái gì | Ngưỡng ví dụ |
| :--- | :--- | :--- | :--- |
| KPI-1 | Tỷ lệ ở lại sau giây đầu ("Viewed vs. swiped away" trên Shorts; lượt xem hợp lệ từ 5 giây trên TikTok, SRC-113) | Câu mở và chủ đề có giữ được người lướt qua không | e.g. ≥ 70% |
| KPI-2 | Phần trăm thời lượng được xem trung bình; tỷ lệ xem hết | Câu chuyện có giữ tới cuối không | e.g. ≥ 50% |
| KPI-3 | Follower hoặc sub mới trên 1.000 lượt xem | Người xem có muốn xem tiếp ngách này không | e.g. ≥ 5 |
| KPI-4 | Chia sẻ và lưu trên 1.000 lượt xem | Nội dung có đáng giữ hoặc gửi người khác không | e.g. ≥ 10 |
| KPI-5 | Độ đều: tỷ lệ video của loạt đạt KPI-1 và KPI-2 | Kết quả do ngách hay do một video may | e.g. ≥ 60% |
| KPI-6 | Khớp giữa nền tảng: KPI-1 và KPI-2 đạt trên nhiều nền tảng | Tín hiệu là của ngách, không của một thuật toán | e.g. cả hai nền tảng (D-046); chưa đọc được khi một nền tảng thiếu dữ liệu |
| KPI-7 | Giờ làm mỗi video của owner; khâu thuê ngoài ghi thêm chi phí, thời gian chờ và số lần sửa | Làm đều được trong 14 giờ một tuần (C3) và trong ngân sách (C2) không | e.g. ≤ 3 giờ |
| KPI-8 | Đà tới ngưỡng YouTube: lượt xem Shorts 90 ngày và sub so với ngưỡng (SRC-3) | Bao lâu tới đồng tiền đầu tiên | Chỉ dự báo |

Đồng tiền đầu tiên không dùng làm bằng chứng sớm: ở Việt Nam nó đến sau ngưỡng YouTube nên chậm, và một khoản nhỏ từ affiliate hay quà LIVE không cho biết ngách có lặp lại được hay không.

## 5. Quyết định sau một loạt
| Kết quả | Làm gì |
| :--- | :--- |
| KPI-1 đến KPI-6 đạt, KPI-7 đạt | Ngách qua kiểm chứng: tiếp tục tới ngưỡng YouTube (KPI-8); owner quyết có mở video dài hay không |
| KPI-1 đến KPI-6 đạt, KPI-7 không đạt | Ngách đúng, cách làm chưa bền: sửa quy trình sản xuất, giữ ngách |
| KPI-1 hoặc KPI-2 không đạt | Đổi một biến (câu mở, chủ đề trong ngách) và chạy thêm một loạt |
| KPI-3 không đạt sau hai loạt | Đề xuất bỏ ngách: một decision record, đổi trạng thái ở [Sổ ngách](../../../../Niches/README.md); ngách tiếp theo chạy lại từ §2 |

## 6. Sau khi có tiền
Video dài trên YouTube, podcast (Spotify chưa mở cho Việt Nam, SRC-115) và nguồn thu khác (G6) chỉ được lên kế hoạch khi một ngách đã qua §5 và kênh đạt ngưỡng kiếm tiền. Mỗi việc đó là một quyết định riêng của owner.
