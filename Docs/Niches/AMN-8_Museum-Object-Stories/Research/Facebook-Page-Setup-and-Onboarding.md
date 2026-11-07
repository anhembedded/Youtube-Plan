# Discover — Thiết lập Facebook Page & Xử lý Nhiệm vụ Tuần đầu (Professional Dashboard) cho AMN-8

| Field | Value |
| :--- | :--- |
| Version | 0.1 (2026-11-07): Khảo sát chi tiết thiết lập Facebook Page và giải quyết 12 nhiệm vụ trên Bảng điều khiển người sáng tạo (Professional Dashboard) theo D-024, D-031, D-033, D-036 (SRC-249) |
| Status | Hồ sơ nghiên cứu (Research): thông số chuẩn copy-paste lưu tại [`../Channel/Identity-and-Profile.md`](../Channel/Identity-and-Profile.md) (`CH-3`) và [`../Channel/Platform-Settings.md`](../Channel/Platform-Settings.md) (`CH-5`) |
| Task | [EPIC-006C](../../../../Tasks/epics/EPIC-006_derisk-museum-object-stories/incomplete/EPIC-006C_owner-limits-accounts.md), [D-031](../../../Decisions/D-031_ai-label-and-reels-pilot.md) |
| Phạm vi | Trang Facebook của ngách AMN-8 (`Objects of Asia`) phục vụ phân phối video ngắn Facebook Reels và phễu chuyển đổi sang YouTube Shorts |
| Next step | Owner hoàn tất các nhiệm vụ thiết lập theo §3 (chú ý bỏ qua bẫy mời bạn bè ở §3.3); đăng bài ghim giới thiệu theo §3.1 và đăng Reel đầu tiên theo §3.2 |

## At a glance
| | |
| :--- | :--- |
| **Tên Trang & Hạng mục** | **`Objects of Asia`**. Hạng mục: **`Người sáng tạo nội dung số` (Digital Creator)**, kết hợp `Trang web giáo dục` hoặc `Nghệ thuật & Nhân văn`. **Tuyệt đối không chọn "Bảo tàng"** để tránh vi phạm mạo danh tổ chức (D-033, SRC-249). |
| **Bẫy thuật toán cần tránh** | ⛔ **Không mời bạn bè Facebook cá nhân tại Việt Nam**: Thuật toán Meta sẽ dùng tệp bạn bè ban đầu để dò tìm người xem; nếu bạn bè lướt qua nhanh do không quan tâm lịch sử/nghệ thuật tiếng Anh, video sẽ bị bóp phân phối toàn cầu (System Trap TR-1). |
| **Nút hành động (Action Button)** | Chọn **`Xem ngay` (Watch Now)** trỏ trực tiếp về kênh YouTube `https://www.youtube.com/@objectsofasia` để xây dựng phễu khán giả dài hạn. |
| **Nội dung gốc (Meta Policy)** | Meta áp dụng chính sách *Limited Originality of Content (LOC)* rất nghiêm ngặt. Video phải có kịch bản tự viết, giọng đọc AI bản quyền và phân tích học thuật, không re-up hay ghép video sẵn (D-014, D-036). |
| **Bảo mật (`C7`)** | Không công khai email cá nhân, số điện thoại hay địa chỉ nhà riêng lên Trang công khai. |

---

## 1. Nguyên tắc Khảo sát & Vận hành

1. **Tuân thủ chính sách nền tảng Meta (Partner Monetization Policies):** Đáp ứng đầy đủ quy định về tính nguyên bản (Original Content), khai báo công nghệ trí tuệ nhân tạo (AI Label theo D-031) và an toàn cộng đồng (SRC-249).
2. **Không để dính Bẫy hệ thống (System Trap TR-1 / Cold-start poisoning):** Không sử dụng tệp tương tác nhân tạo hoặc bạn bè không đúng tệp khán giả mục tiêu để "tăng số ảo" ban đầu; để thuật toán học hành vi khán giả thật từ video Reels.
3. **Minh bạch và tạo tín nhiệm (Trust Signals - D-033):** Mọi bài viết và bài đăng trên Trang đều khẳng định rõ ràng vị thế là dự án làm phim tài liệu độc lập, dùng ảnh bảo tàng thật (CC0) và nghiên cứu có nguồn dẫn.
4. **Bảo mật tuyệt đối (`C7`):** Tách biệt tài khoản cá nhân của owner khỏi nhận diện công khai của Trang.

---

## 2. Thông số Cơ bản khi Tạo Trang (Page Creation)

Đối chiếu giao diện tạo Trang mới của Facebook với hệ thống nhận diện `CH-1`, `CH-2`, `CH-3`:

| Trường | Giá trị chuẩn | Cơ sở lý luận & Quyết định |
| :--- | :--- | :--- |
| **Tên Trang (Page Name)** *(Bắt buộc)* | **`Objects of Asia`** | Đồng bộ thương hiệu 100% với YouTube và TikTok ([D-024](../../../Decisions/D-024_amn8-channel-name-and-avatar.md)). |
| **Hạng mục (Category)** *(Bắt buộc)* | 1. **`Người sáng tạo nội dung số`** (*Digital Creator*)<br>2. **`Trang web giáo dục`** (*Education*)<br>3. **`Nghệ thuật & Nhân văn`** (*Arts & Humanities*) | Chọn hạng mục thể hiện rõ vai trò sản xuất video/giáo dục. **Cấm chọn "Bảo tàng" (*Museum*)** vì kênh không phải là pháp nhân bảo tàng, tránh vi phạm điều khoản mạo danh ([D-033](../../../Decisions/D-033_trust-signals-and-c2pa.md)). |
| **Tiểu sử (Bio / Intro)** *(Tối đa 101 ký tự)* | `One Asian artifact. What most people miss.`<br>`Real museum photos · Sourced` *(73 ký tự)* | Đồng bộ với Bio TikTok; thể hiện trọn vẹn định vị *"A new way of seeing"* ([D-036](../../../Decisions/D-036_editorial-razor-and-positioning-c.md)). |
| **Ảnh đại diện (Avatar)** | [`Channel-Art/avatar-B-bear-wide.jpg`](Channel-Art/avatar-B-bear-wide.jpg) (800×800 px) | Tượng gấu đồng Tây Hán (CC0, The Cleveland Museum of Art 1994.203), căn lề an toàn viền tròn. |
| **Ảnh bìa (Cover Image)** | [`Channel-Art/banner-2560x1440.jpg`](Channel-Art/banner-2560x1440.jpg) (2560×1440 px) | Đầy đủ tên kênh, slogan và hình tượng trong vùng an toàn hiển thị. |
| **Trang web (Website)** | `https://www.youtube.com/@objectsofasia` | Gom khán giả từ Facebook về kênh YouTube chính thức. |
| **Email, SĐT, Vị trí** | **Để trống** | Bảo vệ dữ liệu cá nhân của owner theo tiêu chuẩn `C7`. |

---

## 3. Giải quyết 12 Nhiệm vụ trên Bảng Điều Khiển Người Sáng Tạo (Professional Dashboard)

Khi Trang vừa tạo xong, Facebook hiển thị danh sách nhiệm vụ thiết lập tuần đầu (*"Nhiệm vụ của tuần này"*). Dưới đây là phân tích và cách xử lý từng mục:

### 3.1. Nhiệm vụ 1: "Giới thiệu bản thân" (Bài viết ghim mở đầu - Pinned Welcome Post)
- **Mục tiêu:** Cung cấp thông tin nhận diện cho bất kỳ khán giả nào bấm từ Reels vào xem Trang.
- **Giải pháp:** Đăng 1 bài viết văn bản (kèm ảnh avatar hoặc banner), sau đó bấm vào dấu ba chấm `...` ở góc bài viết chọn **"Ghim bài viết" (Pin post)** để bài này luôn nằm trên cùng.
- **Nội dung chuẩn (Toàn văn tiếng Anh theo D-033, D-036):**

```text
Welcome to Objects of Asia.

Most people walk past museum display cases in a matter of seconds. We make 1- to 3-minute documentary videos that slow down and look closely—not just at what an artifact is, but at the human stories, beliefs, cultural encounters, and ways of seeing the world preserved in its details.

HOW WE MAKE THESE VIDEOS:
• Real Artifact Photographs: Every object featured is a real museum photograph released under Open Access (CC0) or public domain, cited with its official accession number.
• In-House Research: Every script is written from verified museum archives and scholarly publications. Maps and visual diagrams are drawn in-house.
• Narration: Generated using an AI voice.
• Transparency & Corrections: If you spot a factual error, leave a comment—we verify, correct, and pin the update.

Independent documentary project; not affiliated with or endorsed by any museum.

Follow along to discover a new way of seeing Asian history through its finest objects.
```

---

### 3.2. Nhiệm vụ 2: "Chia sẻ thước phim đầu tiên" (First Reel)
- **Mục tiêu:** Kích hoạt phân phối Reels của Trang.
- **Giải pháp:** Đăng file video Pilot 02 v10 đã hoàn thiện:  
  `Docs/Niches/AMN-8_Museum-Object-Stories/Videos/namban-screen-2026/final/amn8-02-namban-screen-v10.mp4`
- **Cấu hình theo [`Publish-Pack.md §3`](../Videos/namban-screen-2026/Publish-Pack.md#3-facebook-reels-facebook-page-objects-of-asia--create-reel):**
  - **Mô tả Reel (Caption):**
    ```text
    Around 1600, a Japanese screen showed the Portuguese arriving. Look who watches.

    Image: real photograph (CC0) of Arrival of the "Southern Barbarians", c. 1600, The Cleveland Museum of Art, 1960.193. Script & maps: made by this channel from historical sources. Narration: AI voice (synthetic). #Japan #Nanban #museum #arthistory
    ```
  - **Nhãn AI (Meta AI Info / Label):** **BẬT (On)** theo quy định của Meta về âm thanh giọng đọc nhân tạo ([D-031](../../../Decisions/D-031_ai-label-and-reels-pilot.md), `SRC-202`).
  - **Bình luận ghim sau khi đăng:** Đăng câu hỏi quan sát và nguồn tư liệu, sau đó ghim lên đầu bình luận.

---

### 3.3. Nhiệm vụ 3: "Mời bạn bè theo dõi Trang của bạn" — ⛔ Cảnh báo Bẫy Thuật toán (Algorithm Trap)
- **Vấn đề phân tích (Senior PM Push-back):**
  - Facebook cá nhân của owner là mạng lưới bạn bè, gia đình tại Việt Nam.
  - Khi mời bạn bè follow Page, tệp khán giả ban đầu (*seed audience*) của Page sẽ là người dùng Việt Nam có thói quen xem mạng xã hội thông thường.
  - Kênh `Objects of Asia` làm nội dung tài liệu lịch sử chuyên sâu bằng tiếng Anh hướng đến khán giả quốc tế (Mỹ, Châu Âu, Singapore, v.v.).
  - Khi đăng Reel mới, thuật toán Meta sẽ ưu tiên phân phối thử nghiệm cho tệp followers này trước. Nếu bạn bè không quan tâm và lướt qua trong 1–2 giây đầu (Retention cực thấp), thuật toán sẽ đánh giá video không hấp dẫn và **dừng phân phối ra quốc tế** (Bẫy hệ thống `TR-1: Policy Resistance / Cold-start Poisoning`).
- **Cách xử lý chuẩn:**
  - **TUYỆT ĐỐI KHÔNG gửi lời mời tới bạn bè cá nhân.**
  - Trên màn hình Dashboard: Bấm vào nhiệm vụ "Mời bạn bè" để mở cửa sổ lên, sau đó **bấm nút Đóng (dấu X)** mà không tích chọn ai. Hệ thống Facebook vẫn ghi nhận bạn đã tương tác với bước này để chuyển sang trạng thái hoàn tất.

---

### 3.4. Nhiệm vụ 4: "Thêm nút hành động" (Action Button)
- **Mục tiêu:** Tối ưu hóa chuyển đổi từ người xem Reels sang kênh YouTube.
- **Lựa chọn tối ưu:**
  - Chọn nút: **`Xem ngay` (Watch Now)**.
  - Liên kết website: `https://www.youtube.com/@objectsofasia`
- **Lợi ích:** Người xem thích video Reels khi ghé thăm Page sẽ có đường dẫn trực tiếp một chạm sang đăng ký kênh YouTube (phục vụ mục tiêu dài hạn YouTube Partner Program `D-012`).

---

### 3.5. Nhiệm vụ 5: "Tự động chia sẻ bài viết từ Instagram"
- **Đánh giá:** Ngách AMN-8 trong giai đoạn Gate 3 (De-risk) tập trung đo lường tam giác phân phối: **YouTube Shorts + TikTok + Facebook Reels** (Clarify 2.0). Việc tạo thêm tài khoản Instagram sẽ làm phân tán nguồn lực mà không đóng góp thêm vào số đo `KPI-1`..`KPI-4`.
- **Hành động:** Bỏ qua (Skip) bước này.

---

### 3.6. Nhiệm vụ 6: "Tìm cảm hứng cho thước phim của bạn"
- **Đánh giá:** Đây là trang đề xuất của Meta hiển thị các Reels đang xu hướng trong cùng danh mục.
- **Hành động:** Bấm vào xem lướt qua 5 giây để Facebook đánh dấu hoàn thành nhiệm vụ.

---

### 3.7 & 3.8. Nhiệm vụ 7 & 8: "Quản lý bình luận" & "Hỗ trợ kiểm duyệt" (Moderation Assist)
- **Mục tiêu:** Thiết lập bộ lọc tự động để bảo vệ Trang khỏi spam, lừa đảo hoặc bình luận khiếm nhã.
- **Cấu hình khuyên nghị:**
  1. **Chặn liên kết (Links in comments):** Tự động ẩn bình luận chứa liên kết (chống bot cờ bạc, link lừa đảo).
  2. **Chặn hình ảnh/video trong bình luận:** Giữ phần bình luận tập trung vào thảo luận văn bản.
  3. **Chặn tài khoản mới tạo hoặc không có avatar:** Ngăn chặn tài khoản clone quấy rối.

---

### 3.9. Nhiệm vụ 9: "Tìm hiểu về nội dung gốc" (Originality of Content)
- **Chính sách Meta (SRC-249):** Meta áp dụng chế tài rất nặng đối với lỗi *"Limited Originality of Content"* (LOC - Nội dung nguyên bản bị hạn chế). Kênh vi phạm sẽ bị mất đề xuất Reels và mất quyền kiếm tiền vĩnh viễn.
- **Tiêu chuẩn tuân thủ của AMN-8:**
  - Video không bao giờ được re-up hoặc cắt ghép từ video có sẵn của kênh khác.
  - Mọi hình ảnh là ảnh hiện vật bảo tàng thuộc phạm vi công cộng hoặc Open Access CC0 ([D-014](../../../Decisions/D-014_allow-cc0-museum-images.md)).
  - Kịch bản được nghiên cứu và viết độc lập từ hồ sơ bảo tàng và tài liệu học thuật ([D-036](../../../Decisions/D-036_editorial-razor-and-positioning-c.md)).
  - Bản đồ và đồ họa đo lường đều do công cụ của dự án vẽ từ dữ liệu công cộng (`Natural Earth`).
  - Giọng đọc AI được cấp phép thương mại đầy đủ (ElevenLabs bản quyền, [D-006](../../../Decisions/D-006_use-elevenlabs-starter-for-pilot.md)).

---

### 3.10. Nhiệm vụ 10: "Tìm hiểu về việc kiếm tiền" (Monetization on Facebook)
- **Chính sách hiện tại (2026):**
  - Facebook Reels hỗ trợ kiếm tiền qua chương trình *Content Monetization Beta* (kết hợp Reels Play bonus, Quảng cáo trên Reels, và Tiền thưởng hiệu suất).
  - Tặng Sao (Stars): Khán giả có thể tặng Sao khi xem Reels.
  - **Lưu ý của PM:** Mục tiêu của Facebook Reels trong giai đoạn Gate 3 là **kênh kiểm chứng thị trường (Validation) và kéo phễu khán giả**, không phụ thuộc vào tiền thưởng ngắn hạn của Meta; tiền kiếm chính của dự án vẫn tập trung vào YouTube Partner Program (Clarify 2.0).

---

### 3.11. Nhiệm vụ 11: "Tối ưu hóa nội dung bằng thử nghiệm A/B"
- **Đánh giá:** Meta cung cấp công cụ thử nghiệm A/B cho tiêu đề và hình thu nhỏ của video.
- **Hành động ở Gate 3:** Chưa cần dùng tính năng này ở loạt thử 3 video đầu để giữ nguyên biến đo lường theo `Validation-Strategy.md`.

---

### 3.12. Nhiệm vụ 12: "Thu hút 3 người theo dõi mới (0/3)"
- **Giải pháp:** Sẽ tự động hoàn thành một cách tự nhiên (organic) khi video Pilot 02 v10 được đăng tải và thuật toán Reels phân phối tới những người thực sự yêu thích lịch sử và cổ vật châu Á.

---

## 4. Tích hợp và Bước Tiếp theo

1. Các thông số tạo Trang và văn bản hồ sơ đã được tích hợp đầy đủ vào [`../Channel/Identity-and-Profile.md §3.3`](../Channel/Identity-and-Profile.md#33-facebook-page).
2. Quy định đăng bài và nhãn AI Meta đã được tích hợp tại [`../Channel/Platform-Settings.md §2.3`](../Channel/Platform-Settings.md#23-quy-tắc-nhãn-ai--bình-luận-ghim-khi-đăng-trên-3-nền-tảng-d-018-d-031-d-033) và kịch bản từng video [`../Videos/namban-screen-2026/Publish-Pack.md`](../Videos/namban-screen-2026/Publish-Pack.md).
3. Owner tiến hành:
   - Đăng bài giới thiệu bản thân (§3.1) và ghim lên đầu Trang.
   - Thêm nút hành động `Xem ngay` dẫn link YouTube (§3.4).
   - Đóng cửa sổ "Mời bạn bè" mà không mời ai (§3.3).
   - Đăng video Pilot 02 v10 theo gói `Publish-Pack.md`.
