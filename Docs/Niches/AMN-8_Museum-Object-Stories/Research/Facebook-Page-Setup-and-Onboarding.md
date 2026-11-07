# Discover — Thiết lập Facebook Page & Quy trình Vận hành Bảng điều khiển (Professional Dashboard) cho AMN-8

| Trường | Giá trị |
| :--- | :--- |
| Phiên bản | 1.0 (2026-11-07): Cập nhật toàn diện sau phản biện chuyên sâu (tách Fact/Decision/Hypothesis, sửa 7 điểm ưu tiên cao nhất và 7 điểm tối ưu hóa, cập nhật chính sách Meta tháng 3/2026 và tháng 10/2026 theo SRC-249) · 0.1 (2026-11-07) |
| Trạng thái | Hồ sơ nghiên cứu (Research): thông số chuẩn copy-paste lưu tại [`../Channel/Identity-and-Profile.md`](../Channel/Identity-and-Profile.md) (`CH-3`) và [`../Channel/Platform-Settings.md`](../Channel/Platform-Settings.md) (`CH-5`) |
| Task | [EPIC-006C](../../../../Tasks/epics/EPIC-006_derisk-museum-object-stories/incomplete/EPIC-006C_owner-limits-accounts.md), [D-031](../../../Decisions/D-031_ai-label-and-reels-pilot.md) |
| Phạm vi | Trang Facebook của ngách AMN-8 (`Objects of Asia`) phục vụ phân phối video ngắn Facebook Reels và phễu khám phá chuyển đổi sang YouTube |
| Tiếp theo | Owner thực hiện thiết lập theo §3 (bỏ qua mời bạn bè theo §3.3); đăng bài ghim theo §3.1 và đăng Reel đầu tiên theo §3.2 |

## At a glance
| | |
| :--- | :--- |
| **Tên Trang & Hạng mục** | **`Objects of Asia`**. Hạng mục chính: **`Người sáng tạo nội dung số` (Digital Creator)**. Hạng mục phụ: `Trang web giáo dục` hoặc `Nghệ thuật & Nhân văn`. **Không chọn "Bảo tàng"** vì hoạt động thực tế là kênh phim tài liệu độc lập nghiên cứu hiện vật bảo tàng, không phải thiết chế bảo tàng. |
| **Chiến lược phát triển tệp ban đầu** | **Không mời đại trà bạn bè cá nhân tại Việt Nam**: Đây là **lựa chọn chiến lược** nhằm bảo vệ tính nhất quán của tệp người theo dõi mục tiêu (khán giả quan tâm lịch sử nghệ thuật châu Á bằng tiếng Anh), không phải quy tắc kỹ thuật bất biến của Meta. Trạng thái nhiệm vụ: **`Skipped`**. |
| **Nút hành động (Action Button)** | Ưu tiên chọn **`Xem ngay` (Watch Now)** (hoặc `Tìm hiểu thêm` / `Learn More` tùy giao diện thực tế) trỏ về link YouTube `https://www.youtube.com/@objectsofasia`. Kiểm tra kỹ hiển thị trên giao diện di động. |
| **Tính nguyên bản (Meta Originality)** | Phân định rõ 3 lớp: (1) Bản quyền ảnh CC0; (2) Bản quyền giọng AI ElevenLabs; (3) **Giá trị nguyên bản biên tập (Editorial Originality)** do kênh đóng góp (nghiên cứu độc lập, phát hiện Insight, bản đồ tự vẽ, chuyển động hình ảnh). |
| **Chính sách kiếm tiền (Monetization)** | Facebook áp dụng chương trình *Facebook Content Monetization* (invite-only). Ở Gate 3, Facebook chỉ là kênh kiểm chứng thị trường và khám phá khán giả; dự án không phụ thuộc tài chính vào bonus Meta. |
| **Bảo mật & Quản trị** | Bật xác thực hai yếu tố (2FA) cho tài khoản cá nhân quản trị; phân quyền Page access vs Task access; không công khai dữ liệu cá nhân (`C7`). |

---

## 1. Khung Quản trị Bằng chứng & Phân loại Thông tin (Platform Claim Registry)

Nhằm đảm bảo tính chuẩn xác và phân định rạch ròi giữa quy định chính thức của nền tảng, quyết định chiến lược của dự án và các giả thuyết vận hành, mọi nhận định được gắn mã trong bảng quản trị dưới đây:

| Claim ID | Nội dung khẳng định | Phân loại | Căn cứ / Nguồn kiểm chứng | Trạng thái |
| :--- | :--- | :---: | :--- | :---: |
| **PC-01** | Meta ưu tiên phân phối và xét duyệt kiếm tiền cho nội dung có giá trị sáng tạo nguyên bản đáng kể; chỉ thuyết minh lại nội dung có sẵn mà không bổ sung ý nghĩa có thể bị xem là thiếu nguyên bản | **Type A · Fact** | Meta Policy, *"Rewarding Original Creators on Facebook"* (03/2026, SRC-249) | **Verified** |
| **PC-02** | Nội dung có âm thanh nghe chân thực (realistic-sounding audio) được tạo bằng công nghệ số cần sử dụng công cụ khai báo nhãn AI Info | **Type A · Fact** | Meta AI Disclosure Guidelines (10/2026, SRC-202, SRC-249) | **Verified** |
| **PC-03** | Không gửi lời mời theo dõi đại trà tới bạn bè Facebook cá nhân không thuộc tệp khán giả mục tiêu | **Type B · Strategic Decision** | Quyết định chiến lược phát triển cộng đồng ngách ([D-036](../../../Decisions/D-036_editorial-razor-and-positioning-c.md)) | **Accepted** |
| **PC-04** | Người theo dõi ban đầu không đúng tệp sẽ khiến thuật toán bóp chết vĩnh viễn phân phối toàn cầu | **Type C · Hypothesis** | Thuật toán đề xuất Reels là hệ thống đa tín hiệu (Meta Engineering 03/2026 *Friend Bubbles* kết hợp quan hệ xã hội và sở thích); chưa có tài liệu chính thức xác nhận việc bóp vĩnh viễn | **Unverified (Không dùng làm căn cứ cứng)** |
| **PC-05** | Bấm đóng (dấu X) cửa sổ mời bạn bè sẽ được hệ thống Facebook ghi nhận là hoàn thành (Completed) | **Type C · Hypothesis** | Giao diện mạng xã hội phân biệt rõ Dismiss (bỏ qua lời nhắc) và Complete (hoàn thành điều kiện) | **Rejected (Sửa thành Skipped)** |
| **PC-06** | Chương trình *Facebook Content Monetization* hiện hoạt động theo cơ chế lời mời (invite-only) dựa trên hiệu suất nội dung công khai | **Type A · Fact** | Meta Announcement (03/2026, SRC-249) | **Verified** |
| **PC-07** | Đăng Reel đầu tiên sẽ tự động thu hút được ngay 3 người theo dõi | **Type C · Hypothesis** | Tăng trưởng người theo dõi phụ thuộc vào mức độ hấp dẫn của nội dung và phân phối tự nhiên | **Corrected (Chuyển thành Chỉ số đo lường)** |

---

## 2. Thông số Cơ bản khi Tạo Trang (Page Creation)

| Trường | Giá trị chuẩn | Căn cứ & Quyết định |
| :--- | :--- | :--- |
| **Tên Trang (Page Name)** *(Bắt buộc)* | **`Objects of Asia`** | Đồng bộ thương hiệu 100% với YouTube và TikTok ([D-024](../../../Decisions/D-024_amn8-channel-name-and-avatar.md)). |
| **Hạng mục (Category)** *(Bắt buộc)* | 1. **`Người sáng tạo nội dung số`** (*Digital Creator*) — Lựa chọn chính.<br>2. **`Trang web giáo dục`** (*Education*) hoặc **`Nghệ thuật & Nhân văn`** (*Arts & Humanities*) — Lựa chọn phụ (nếu có trong giao diện). | **Không chọn "Bảo tàng" (*Museum*)**: Đây là quyết định dựa trên bản chất hoạt động thực tế (kênh làm phim tài liệu độc lập nghiên cứu hiện vật bảo tàng, không phải thiết chế bảo tàng). Tách bạch rõ giữa chọn category chính xác và cam kết không mạo danh bảo tàng ([D-033](../../../Decisions/D-033_trust-signals-and-c2pa.md)). |
| **Tiểu sử (Bio / Intro)** *(Tối đa 101 ký tự)* | **Phương án 1 (73 ký tự, khuyên dùng):**<br>`One Asian artifact. What most people miss.`<br>`Real museum photos · Sourced`<br><br>**Phương án 2 (Độc lập & Nghiên cứu — 76 ký tự):**<br>`One Asian artifact. What most people miss.`<br>`Museum images · Independently researched` | Phản ánh định vị *"A new way of seeing"* ([D-036](../../../Decisions/D-036_editorial-razor-and-positioning-c.md)), kết hợp tín hiệu minh bạch nguồn học thuật và tính độc lập của dự án. |
| **Ảnh đại diện (Avatar)** | [`Channel-Art/avatar-B-bear-wide.jpg`](Channel-Art/avatar-B-bear-wide.jpg) (800×800 px) | Tượng gấu đồng Tây Hán (CC0, The Cleveland Museum of Art 1994.203), căn lề an toàn viền tròn. |
| **Ảnh bìa (Cover Image)** | [`Channel-Art/banner-2560x1440.jpg`](Channel-Art/banner-2560x1440.jpg) (2560×1440 px) | Đầy đủ tên kênh, slogan và hình tượng trong vùng an toàn hiển thị. |
| **Trang web (Website)** | `https://www.youtube.com/@objectsofasia` | Điều hướng người xem ghé thăm kênh YouTube. |
| **Email, SĐT, Vị trí** | **Để trống** | Bảo mật dữ liệu cá nhân của owner theo tiêu chuẩn `C7`. |

---

## 3. Quy trình Vận hành 12 Nhiệm vụ trên Bảng Điều Khiển (Professional Dashboard)

Danh sách 12 nhiệm vụ dưới đây được quan sát trực tiếp trên giao diện tài khoản cụ thể của owner tại thời điểm tạo trang. Cách xử lý từng nhiệm vụ tuân theo tiêu chuẩn vận hành:

### 3.1. Nhiệm vụ 1: "Giới thiệu bản thân" (Pinned Welcome Post)
- **Mục tiêu:** Tạo điểm chạm đầu tiên giải thích rõ ràng lời hứa thương hiệu, phương pháp tiếp cận và tính minh bạch cho khán giả ghé thăm Trang từ Reels.
- **Thao tác:** Đăng bài viết văn bản (có thể đính kèm ảnh avatar hoặc banner), bấm vào dấu `...` góc phải bài viết chọn **"Ghim bài viết" (Pin post)**.
- **Văn bản chuẩn (Tinh gọn, ấm áp, kết nối khán giả theo D-033, D-036):**

```text
Welcome to Objects of Asia.

Most people walk past museum display cases in a matter of seconds. We take a little longer.

Objects of Asia makes short documentaries exploring Asian museum objects—not just what they are, but the human stories, beliefs, cultural encounters, and ways of seeing the world preserved in its details.

WHAT WE DO
• Real photographs of museum objects, used under the applicable Open Access or public-domain terms.
• Independently researched stories based on museum records and scholarly sources.
• Original maps, visual explanations, and documentary storytelling.
• AI-generated narration, disclosed transparently.

OUR APPROACH
We distinguish documented facts from interpretation. We cite our sources, acknowledge uncertainty, and welcome factual corrections.

Objects of Asia is an independent documentary project, not affiliated with or endorsed by any museum.

One object. One overlooked detail. A new way of seeing.

Follow along.
```

---

### 3.2. Nhiệm vụ 2: "Chia sẻ thước phim đầu tiên" (First Reel)
- **Mục tiêu:** Đưa video thử nghiệm vào hệ sinh thái phân phối Reels của Meta.
- **Nội dung:** Video Pilot 02 v10 (`amn8-02-namban-screen-v10.mp4`).
- **Thực thi:** Tuân thủ trọn vẹn gói đăng bài đã chuẩn bị sẵn tại [`Publish-Pack.md §3`](../Videos/namban-screen-2026/Publish-Pack.md#3-facebook-reels-facebook-page-objects-of-asia--create-reel):
  - **Mô tả (Caption):** Dòng 1 gọn gàng trước dấu `...more`, dòng 2 ghi rõ nguồn CC0, kịch bản tự viết và hashtag.
  - **Nhãn AI (Meta AI Info):** **BẬT (On)**. Căn cứ chính sách cập nhật của Meta (10/2026, SRC-249), giọng đọc ElevenLabs có âm thanh nghe chân thực (realistic-sounding audio) tạo bằng công nghệ số nên việc chủ động bật nhãn là đúng quy định và thể hiện tính minh bạch.
  - **Bình luận ghim (Pinned Comment):** Đăng câu hỏi mở quan sát hiện vật kèm nguồn tư liệu và cam kết đính chính lỗi.

---

### 3.3. Nhiệm vụ 3: "Mời bạn bè theo dõi Trang" (Invite Friends)
- **Phân loại vấn đề:** Rủi ro chất lượng tệp khán giả ban đầu (*Audience-fit risk during initial acquisition*).
- **Phân tích chiến lược:**
  - Kênh được định vị bằng tiếng Anh cho khán giả quốc tế yêu thích lịch sử nghệ thuật. Mời đại trà bạn bè cá nhân tại Việt Nam (vốn có sở thích nội dung đời thường khác biệt) sẽ tạo ra một tệp người theo dõi không có nhu cầu thực tế.
  - Mặc dù hệ thống phân phối của Meta là đa tín hiệu (không có bằng chứng xác nhận việc bóp nghẹt vĩnh viễn), việc chủ động giữ tệp người theo dõi ban đầu tập trung vào những người thực sự quan tâm là một lựa chọn chiến lược đúng đắn.
- **Quyết định:** **Bỏ qua (Skip)**.
- **Thao tác:** Không gửi lời mời đại trà. Đóng hoặc bỏ qua gợi ý trên giao diện. Ghi nhận trạng thái là **`Skipped / Not applicable during initial validation`**; không giả định rằng việc bấm đóng sẽ chuyển trạng thái thành `Completed`. Một quy trình vận hành lành mạnh chấp nhận có những bước chủ động bỏ qua.

---

### 3.4. Nhiệm vụ 4: "Thêm nút hành động" (Action Button)
- **Mục tiêu:** Cung cấp đường dẫn đưa khán giả tiềm năng sang kênh YouTube.
- **Thứ tự ưu tiên (Tùy thuộc vào danh sách nút thực tế hiển thị trên Trang):**
  1. **Ưu tiên 1:** Nút **`Xem ngay` (Watch Now)** dẫn tới `https://www.youtube.com/@objectsofasia`.
  2. **Ưu tiên 2:** Nút **`Tìm hiểu thêm` (Learn More)** nếu Trang không có tùy chọn *Watch Now*.
  3. **Ưu tiên 3:** Khai báo link trong trường **Website** nếu không có nút CTA phù hợp.
- **Lưu ý kiểm tra:** Nút hành động giúp mở website video, không đồng nghĩa với hành vi Subscribe. Bắt buộc kiểm tra lại hiển thị của nút trên ứng dụng Facebook di động sau khi lưu.

---

### 3.5. Nhiệm vụ 5: "Tự động chia sẻ bài viết từ Instagram"
- **Đánh giá:** Nằm ngoài phạm vi phân phối của Gate 3 (*Out of current distribution scope*). Dự án tập trung nguồn lực kiểm chứng 3 nền tảng chủ lực: YouTube Shorts, TikTok và Facebook Reels.
- **Hành động:** Bỏ qua (Skip).

---

### 3.6. Nhiệm vụ 6: "Tìm cảm hứng cho thước phim của bạn"
- **Đánh giá:** Tính năng gợi ý xu hướng nội dung của Meta.
- **Hành động:** Có thể truy cập để quan sát các kỹ thuật mở đầu (hook) và nhịp dựng Reels đang được phân phối tốt trong lĩnh vực văn hóa/giáo dục; không tạo thao tác giả chỉ để hoàn thành checklist.

---

### 3.7 & 3.8. Nhiệm vụ 7 & 8: Quản lý Bình luận & Hỗ trợ Kiểm duyệt (Moderation Assist)
- **Triết lý vận hành:** *"Moderate harmful behavior, not legitimate participation"* (Kiểm duyệt hành vi độc hại, không ngăn cản thảo luận học thuật). Kênh khuyến khích khán giả bổ sung nguồn dẫn và trao đổi kiến thức.
- **Cấu hình đề xuất:**
  - **Bật:** Bộ lọc từ khóa lừa đảo, cờ bạc, ngôn từ kích động thù địch hoặc xúc phạm (Blocklist).
  - **Bật:** Tự động ẩn bình luận bị hệ thống Meta đánh giá là có khả năng spam (*Likely spam*).
  - **Không tự động ẩn tất cả bình luận chứa liên kết:** Khán giả có thể dẫn link tới catalogue bảo tàng hoặc bài báo khoa học. Thiết lập lọc link đáng ngờ nếu công cụ hỗ trợ.
  - **Chưa cần bật:** Chặn tài khoản mới hoặc không có avatar ở giai đoạn này để tránh ngăn cản người dùng mới tương tác.
  - **Hoạt động định kỳ:** Thường xuyên kiểm tra `Activity Log` của Trang để rà soát các bình luận bị ẩn tự động và khôi phục nếu là thảo luận hợp lệ.

---

### 3.9. Nhiệm vụ 9: "Tìm hiểu về nội dung gốc" (Meta Content Originality)
- **Chính sách Meta (Cập nhật 03/2026, SRC-249):**
  - Meta phân định rõ giữa nội dung creator tự quay/sản xuất, nội dung sử dụng tư liệu bên thứ ba có đóng góp giá trị sáng tạo ý nghĩa, và nội dung chỉ cắt ghép, biên tập tối thiểu hoặc đọc lại thông tin có sẵn.
  - Nội dung thiếu giá trị sáng tạo mới có thể bị giảm phân phối; tài khoản đăng chủ yếu nội dung không nguyên bản có thể bị hạn chế đề xuất và không đủ điều kiện kiếm tiền (Meta cung cấp cơ chế khiếu nại).
- **Tiêu chuẩn nguyên bản của AMN-8 (Tách bạch 3 lớp rõ ràng):**
  1. **Lớp Bản quyền tư liệu (Copyright / Open Access):** Ảnh hiện vật bảo tàng được sử dụng đúng điều khoản Open Access hoặc Public Domain (chỉ giải quyết quyền sử dụng, không chứng minh tính nguyên bản).
  2. **Lớp Bản quyền công cụ (Tool Licensing):** Giọng đọc ElevenLabs có gói thương mại hợp lệ (chỉ giải quyết quyền thương mại đầu ra âm thanh).
  3. **Lớp Giá trị Nguyên bản Biên tập (Editorial Originality - Yếu tố cốt lõi của Meta):**
     - Kịch bản được nghiên cứu độc lập từ văn thư lưu trữ và công trình học thuật chuyên sâu ([D-036](../../../Decisions/D-036_editorial-razor-and-positioning-c.md)).
     - Giải thích bối cảnh lịch sử và phân định rạch ròi giữa dữ kiện xác thực và nhận định phân tích.
     - Hệ thống bản đồ địa lý và đồ họa so sánh tỷ lệ thực do kênh tự vẽ hoàn toàn.
     - Cấu trúc chuyện kể điện ảnh xây dựng xoay quanh một phát hiện trung tâm (*Central Insight* / Triết lý *"A new way of seeing"*).

---

### 3.10. Nhiệm vụ 10: "Tìm hiểu về việc kiếm tiền" (Facebook Monetization)
- **Chính sách hiện hành (03/2026, SRC-249):**
  - Chương trình **Facebook Content Monetization** thưởng cho nội dung công khai đủ điều kiện dựa trên hiệu suất (gồm Reels, video dài, Stories, ảnh và bài viết văn bản).
  - Trạng thái chương trình: **Theo lời mời (Invite-only)**. Creator có thể bày tỏ sự quan tâm qua `Professional Dashboard > Monetization > Content Monetization` (việc bày tỏ không đảm bảo sẽ được mời).
  - Các chỉ số đánh giá của Meta: *Qualified Views*, *Earnings Rate* và *Non-Qualified Views*.
  - Tính năng Tặng Sao (*Stars*): Tính năng ủng hộ từ người xem, trạng thái khả dụng cần kiểm tra trực tiếp trong Dashboard.
  - Cơ hội dài hạn: Chương trình *Creator Fast Track* (03/2026) dành cho creator đã có lượng khán giả đáng kể trên YouTube/TikTok khi đủ điều kiện.
- **Định vị chiến lược của AMN-8:**
  - Ở Gate 3 (De-risk), Facebook chủ yếu là kênh **kiểm chứng thị trường và khám phá khán giả**.
  - Mô hình tài chính của dự án không phụ thuộc vào tiền thưởng Facebook; mục tiêu dài hạn vẫn là YouTube Partner Program (Clarify 2.0). Kênh tuyệt đối không bẻ cong chiến lược biên tập để chạy theo các ưu đãi thuật toán ngắn hạn.

---

### 3.11. Nhiệm vụ 11: "Tối ưu hóa nội dung bằng thử nghiệm A/B"
- **Phạm vi tính năng Meta:** Meta hỗ trợ thử nghiệm A/B tối đa 4 biến thể của **Chú thích (Caption)** và **Hình thu nhỏ (Thumbnail)** trên thiết bị di động.
- **Quyết định vận hành:** Tạm thời chưa sử dụng A/B testing trong loạt 3 video thử nghiệm đầu tiên nhằm giữ nguyên một đường cơ sở (baseline) ổn định để đo lường các phản ứng tự nhiên của khán giả theo `Validation-Strategy.md`. Vẫn theo dõi sát sao biểu đồ giữ chân (retention) để so sánh hiệu quả giữa các video.

---

### 3.12. Nhiệm vụ 12: "Thu hút 3 người theo dõi mới" (Audience Target)
- **Chuyển hóa mục tiêu:** Không coi đây là kết quả tự động xuất hiện, mà xác lập thành một chỉ số đo lường:  
  **`Target: Acquire the first 3 relevant organic followers`** (Đạt được 3 người theo dõi tự nhiên thực sự quan tâm đến nội dung).
- **Phân loại chất lượng:** Ưu tiên người theo dõi vì giá trị nội dung, thay vì người theo dõi xã giao.

---

## 4. Quản trị Bảo mật & An toàn Tài khoản Toàn diện

Bảo vệ kênh không chỉ nằm ở việc ẩn thông tin cá nhân, mà đòi hỏi quy trình bảo mật tài khoản chặt chẽ:

| Hạng mục | Quy định thực thi | Cơ sở |
| :--- | :--- | :--- |
| **Tài khoản quản trị cá nhân** | Sử dụng tài khoản Facebook thật của owner để tạo và quản lý Trang | Tránh bị khóa checkpoint hoặc mất quyền sở hữu |
| **Xác thực hai yếu tố (2FA)** | Bắt buộc bật 2FA (qua ứng dụng xác thực như Google Authenticator) trên tài khoản cá nhân | Ngăn chặn nguy cơ chiếm quyền điều khiển tài khoản |
| **Mã khôi phục (Recovery Codes)** | Tải và lưu trữ bộ mã khôi phục an toàn ngoại tuyến | Đảm bảo truy cập khi đổi thiết bị |
| **Phân quyền truy cập (Access Control)** | Phân biệt rõ quyền **Facebook access** (Toàn quyền quản trị) và **Task access** (Chỉ tạo nội dung hoặc xem số liệu) khi có cộng tác viên | Nguyên tắc đặc quyền tối thiểu (Least Privilege) |
| **Không chia sẻ thông tin đăng nhập** | Không bao giờ chia sẻ mật khẩu tài khoản cá nhân | Tuân thủ tiêu chuẩn an ninh hệ thống |
| **Minh bạch Trang (Page Transparency)** | Định kỳ kiểm tra mục Page Transparency để biết thông tin nào của Trang đang hiển thị công khai | Kiểm soát dấu chân số công khai (`C7`) |

---

## 5. Khung Chỉ số Đo lường Hiệu quả Riêng cho Facebook (Facebook Metrics)

Để phân biệt rõ giữa hiệu quả **Khám phá (Discovery)** và **Chuyển đổi (Conversion)**, các chỉ số sau sẽ được theo dõi trong Bảng điều khiển:

| Nhóm mục tiêu | Chỉ số (Metric) | Câu hỏi đánh giá của PM |
| :--- | :--- | :--- |
| **Khám phá (Discovery)** | **Non-follower Reels Reach** | Thuật toán Reels có phân phối video ra ngoài tệp người theo dõi hay không? |
| **Giữ chân (Retention)** | **Viewed vs Swiped away** | Hook 2 giây đầu có đủ hấp dẫn để giữ chân người xem lướt bảng tin? |
| **Chất lượng nội dung** | **Average watch time & % viewed** | Người xem có theo dõi câu chuyện đến điểm lật mở Insight hay không? |
| **Độ lan tỏa** | **Shares & Saves** | Giá trị nội dung có đủ sâu sắc để người xem lưu trữ hoặc chia sẻ cho người khác? |
| **Gắn kết** | **Relevant organic followers** | Có thu hút đúng đối tượng khán giả mục tiêu yêu thích lịch sử/nghệ thuật? |
| **Chuyển đổi phễu** | **YouTube referral traffic** | Facebook có hỗ trợ gom người xem sang đăng ký kênh YouTube hay không? |

---

## 6. Nguồn Kiểm chứng & Đối chiếu (Sources)

1. **Meta Policy (03/2026):** *"Rewarding Original Creators on Facebook"* — https://about.fb.com/news/2026/03/rewarding-original-creators-on-facebook/ (`SRC-249`).
2. **Meta AI Disclosure (10/2026):** *"Meta's AI-generated content disclosure"* — https://about.fb.com/news/2026/02/meta-prepares-for-2026-us-midterms/ (`SRC-202`, `SRC-249`).
3. **Meta Monetization (03/2026):** *"Facebook Creator Fast Track & Content Monetization"* — https://about.fb.com/news/2026/03/creator-fast-track-grow-your-audience-earn-money-on-facebook/ (`SRC-249`).
4. **Meta Engineering (03/2026):** *"Friend Bubbles: Enhancing Social Discovery on Facebook Reels"* — https://engineering.fb.com/2026/03/18/ml-applications/friend-bubbles-enhancing-social-discovery-on-facebook-reels/ (`SRC-249`).
5. **Meta Creator Tools:** *"Helping creators test content and earn rewards"* — https://about.fb.com/news/2023/11/helping-creators-test-content-and-earn-rewards/ (`SRC-249`).
