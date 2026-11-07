# Discover — Thông số kênh YouTube (YouTube Studio > Settings) cho AMN-8

| Field | Value |
| :--- | :--- |
| Version | 0.2 (2026-11-07): thêm §3a Customization > Profile (Mô tả kênh, Liên kết, Liên hệ, Dấu kênh) và §3b Hồ sơ TikTok, Facebook Page theo D-033, D-036 (SRC-240) · 0.1 (2026-11-04) |
| Status | Hồ sơ nghiên cứu: bản thông số chính thức để copy-paste vào YouTube Studio và TikTok đã tách sang [`../Channel/Identity-and-Profile.md`](../Channel/Identity-and-Profile.md) (`CH-3`) và [`../Channel/Platform-Settings.md`](../Channel/Platform-Settings.md) (`CH-4`, `CH-5`) |
| Task | [EPIC-006I](../../../../Tasks/epics/EPIC-006_derisk-museum-object-stories/completed/EPIC-006I_youtube-settings-discover.md), [EPIC-006C](../../../../Tasks/epics/EPIC-006_derisk-museum-object-stories/incomplete/EPIC-006C_owner-limits-accounts.md) |
| Phạm vi | Kênh YouTube, TikTok và Facebook Page của AMN-8. Phần Channel và Upload defaults dùng lại được cho kênh của ngách khác; từ khóa, danh mục, mô tả kênh và bio là riêng của ngách |
| Next step | Owner đặt theo §2, §3, §3a, §3b, bấm Publish/Save; chụp màn hình gửi trợ lý kiểm |

## At a glance
| | |
| :--- | :--- |
| Phải đúng | **Country of residence: Vietnam.** Partner Program xét điều kiện theo ô này (SRC-161); đặt nước khác là trái C8 và có thể mất kiếm tiền |
| Phải chọn | **Audience: "No, not made for kids".** Kênh là nội dung cho người xem phổ thông; bỏ trống thì kênh bị hạn chế và phải chọn từng video (SRC-161, SRC-162) |
| Không bật | **Automatic dubbing.** Loạt thử chỉ đổi một biến; bản lồng tiếng tự động thêm ngôn ngữ và người xem khác vào số liệu (Validation-Strategy §3) |
| Mặc định an toàn | **Upload defaults: Visibility = Private.** Video tải lên ở chế độ riêng tư, owner kiểm rồi mới công khai (C7) |
| Giới hạn | Trang trợ giúp chỉ nói cài đặt làm gì, không nói ảnh hưởng tới lượt đề xuất; tác động của danh mục và từ khóa lên lượt xem chưa có nguồn |

## 1. Nguyên tắc chọn
- Đúng sự thật và đúng luật trước (nước cư trú, đối tượng trẻ em, khai báo AI): đây là trách nhiệm pháp lý của người làm kênh (SRC-162).
- Không thêm biến vào loạt thử (lồng tiếng tự động, liên kết quảng cáo).
- Không tắt cái làm giảm tiền về sau khi không có lý do (quảng cáo theo sở thích).
- Mặc định an toàn: video chưa công khai cho tới khi owner duyệt.

## 2. Settings > Channel
| Mục | Đặt | Vì sao |
| :--- | :--- | :--- |
| Basic info: Country of residence | **Vietnam** | Điều kiện Partner Program theo ô này (SRC-161); C8 |
| Basic info: Keywords | `Asian art, museum objects, art history, Champa, Vietnam history, Khmer art, Korean ceramics, Japanese art, Chinese bronze` | Mô tả chủ đề kênh (SRC-161); tác động lên lượt xem chưa có nguồn, nên giữ ngắn và đúng |
| Advanced: Audience | **No, set this channel as not made for kids** | Hiện vật và lịch sử cho người lớn và thiếu niên là nội dung phổ thông, đặt "not made for kids" (SRC-162). Không chọn thì kênh bị hạn chế (SRC-161). Nếu sau này có video nhắm trẻ em, đổi riêng video đó |
| Advanced: Google Ads account linking | Không liên kết | Dự án không chạy quảng cáo trả tiền (C2) |
| Advanced: Automatic captions, "Don't show potentially inappropriate words" | Bật | Phụ đề tự động đôi khi sai (SRC-161); video đã có phụ đề cứng, nên đây chỉ là lớp an toàn |
| Advanced: Automatic dubbing | **Không bật** trong loạt thử | Tạo bản lồng tiếng dịch tự động, ghi "auto-dubbed" (SRC-165); thêm biến ngôn ngữ vào KPI; xét lại ở Plan (`TODO → Plan phase`) |
| Advanced: Advertisements, "Disable interest-based ads" | **Để trống** (không tắt) | Tắt có thể giảm doanh thu của kênh (SRC-161, SRC-167); chỉ có tác dụng khi kênh vào Partner Program |
| Advanced: Clips | Giữ mặc định (cho phép) | Người xem cắt đoạn để chia sẻ (SRC-161); không ảnh hưởng quyền của ảnh CC0 |
| Advanced: Channel insights sharing | Giữ mặc định (tắt) | Chỉ dành cho kênh đã vào Partner Program (SRC-161) |
| Feature eligibility | **Xác minh số điện thoại** | Mở nhóm tính năng trung gian, e.g. video dài hơn 15 phút, giới hạn tải lên cao hơn (SRC-163). Không ghi số điện thoại vào repo |

## 3. Settings > Upload defaults
Chỉ áp cho video tải lên bằng trình duyệt ở youtube.com/upload; tải bằng điện thoại thì không theo mặc định (SRC-164). Owner tải video từ máy tính.

| Mục | Đặt | Vì sao |
| :--- | :--- | :--- |
| Basic info: Title | Để trống | Mỗi video một tiêu đề (S-2 §8) |
| Basic info: Description | Mẫu ở dưới bảng | Dòng ghi nguồn ảnh và khai báo giọng AI không bị quên (PB-11, D-018) |
| Basic info: Visibility | **Private** | Owner kiểm rồi mới chuyển Public hoặc hẹn giờ (C7) |
| Basic info: Tags | `Asian art, museum, art history` | Gợi ý; tác động chưa có nguồn |
| Advanced: License | **Standard YouTube License** | Creative Commons cho người khác dùng lại video (SRC-166); không cần, và video có giọng của công cụ trả phí |
| Advanced: Category | Education | Nội dung kể và giải thích lịch sử; tác động của danh mục lên lượt xem chưa có nguồn |
| Advanced: Video language; Title and description language | English | Giúp YouTube và người làm phụ đề biết ngôn ngữ gốc (SRC-168) |
| Advanced: Caption certification | None | Theo hiểu biết của trợ lý, mục này là chứng nhận phụ đề cho nội dung từng phát trên truyền hình Mỹ; chưa lưu trang nguồn, owner bấm dấu ? cạnh mục để kiểm |
| Advanced: Allow automatic chapters and key moments | Giữ mặc định | Không ảnh hưởng tới Shorts dưới 3 phút |
| Advanced: Comments | Giữ mặc định của YouTube | Bình luận là tín hiệu của khán giả (KPI-4); owner duyệt bình luận bị giữ |

**Mô tả mẫu** (owner thay phần trong ngoặc vuông ở từng video; checklist trước khi đăng kiểm không còn ngoặc vuông):

```text
[One-sentence summary of the video.]

Image: The Cleveland Museum of Art, Open Access (CC0), [object title], [accession number].
Sources: [source 1]; [source 2]; [source 3].
Narration: AI voice.
```

Khai báo "altered or synthetic content" của YouTube chọn ở từng video lúc tải lên: "No" khi video không có hình AI trông như thật (D-018, C5 d).

## 3a. Customization > Profile (YouTube Studio)
Đối chiếu từng mục trên màn hình `YouTube Studio > Customization > Profile` (SRC-159, SRC-240) với mục tiêu dự án (O1, C1, C5 b, c, C7) và các quyết định đã duyệt ([D-033](../../../Decisions/D-033_trust-signals-and-c2pa.md), [D-036](../../../Decisions/D-036_editorial-razor-and-positioning-c.md)):

| Mục | Đánh giá & Đặt | Vì sao |
| :--- | :--- | :--- |
| **Description** (Mô tả kênh, tối đa 1.000 ký tự) | **Phải điền** theo bản chuẩn ở dưới (786 ký tự): nêu rõ định vị *"A new way of seeing"* (D-036), khối minh bạch *"How we make these videos"* (D-033 mục 5), và câu khẳng định kênh độc lập không do bảo tàng bảo trợ (SRC-225) | Cho khán giả biết lý do theo dõi kênh (AX-7, AX-8) và giải thích rõ với người xét duyệt YouTube Partner Program rằng kênh tự nghiên cứu, viết kịch bản từ nhiều nguồn, không làm nội dung hàng loạt hay đọc lại thẻ bảo tàng (O1, R-14, R-17) |
| **+ Add language** (Bản dịch tên và mô tả kênh) | **Không thêm** trong loạt thử Gate 3 | Giữ nguyên 1 ngôn ngữ tiếng Anh để không kéo tệp người xem ngôn ngữ khác vào làm nhiễu số đo KPI-1 đến KPI-4 (cùng lý do tắt Automatic dubbing ở §2) |
| **Links** (`+ Add link`, tối đa 14 liên kết; link đầu hiện cạnh nút Subscribe) | Thêm liên kết tới **TikTok** (`@objectsofasia`) và **Facebook Page** (sau khi tạo). **Không** đặt link trang chủ bảo tàng ở đây | Liên kết chéo giữa các tài khoản của chính kênh giúp tăng độ tin cậy thương hiệu; không đặt link bảo tàng ở đầu trang kênh để tránh gây hiểu lầm bảo tàng bảo trợ (SRC-127, SRC-225) |
| **Contact info** (Email liên hệ công việc) | **Tạm để trống ở Gate 3**, hoặc chỉ điền một **email phụ tách biệt hoàn toàn** với tài khoản Google đăng nhập kênh | Bảo mật tài khoản (C7): không bao giờ công khai email đăng nhập chính của kênh lên trang About để tránh bị dò mật khẩu hoặc lừa đảo bản quyền (phishing). Không ghi email cá nhân vào repo |
| **Video watermark** (Dấu kênh 150×150 px ở góc phải dưới) | Tải file [`Channel-Art/watermark-150x150.png`](Channel-Art/watermark-150x150.png) (PNG viền vàng 150×150 px); chọn hiển thị *Entire video* | Nút dấu kênh hiển thị ở góc phải dưới khi người xem xem trên máy tính/laptop, cho phép bấm Subscribe một chạm trực tiếp. Trên Shorts di động YouTube tự ẩn nên không lo che khung hình |

### Bản chuẩn YouTube Channel Description (786 ký tự — dán thẳng vào ô Description):

```text
One object from Asia. What most people walk past.

Objects of Asia makes short documentaries (1–3 minutes) that help you read Asian museum objects—not just what an object is or when it was made, but the human lives, beliefs, cultural encounters, and ways of seeing the world hidden inside its details.

HOW WE MAKE THESE VIDEOS
• Real photographs: Every object shown is a real museum photograph released under Open Access (CC0) or in the public domain, cited with its museum accession number.
• Sourced writing: Every script is researched and written by this channel from museum records and historical studies. Maps and diagrams are made in-house.
• Voice: Narration is generated with an AI voice.
• Corrections: Spotted an error? Comment on the video—we verify, correct, and log it in the pinned comment.

Independent project; not affiliated with or endorsed by any museum.
```

### Bản chuẩn Links trên YouTube Profile:
- **Link 1 — Title:** `TikTok` · **URL:** `https://www.tiktok.com/@objectsofasia` *(hoặc đúng handle TikTok owner đã đặt)*
- **Link 2 (sau khi tạo Page) — Title:** `Facebook` · **URL:** đường dẫn Facebook Page của kênh.

---

## 3b. Hồ sơ TikTok và Facebook Page (Bio & Liên kết)
- **Giới hạn của TikTok:** Ô Bio trên TikTok giới hạn tối đa **80 ký tự** (kể cả khoảng trắng và dấu câu, Assumption từ tài liệu hướng dẫn bên thứ ba; owner kiểm khi dán). Tài khoản cá nhân/sáng tạo dưới 1.000 người theo dõi chưa có ô Website bấm được, nhưng có mục **Social links** liên kết trực tiếp sang YouTube.
- **Đánh giá:** Vì TikTok Bio chỉ có 80 ký tự, không dán bản dài của YouTube vào được (phần minh bạch nguồn và giọng AI trên TikTok đã nằm trong mô tả từng video và bình luận ghim theo D-033). Bio TikTok cần truyền tải đúng 2 ý: **Lời hứa góc nhìn mới (D-036)** + **Ảnh bảo tàng thật có nguồn (D-033)**.

### Bản chuẩn TikTok Bio (chọn 1 trong 2 phương án, đều ≤ 80 ký tự):
- **Phương án 1 (Khuyến nghị — 76 ký tự, đủ cả định vị và tín hiệu tin cậy):**
  ```text
  One Asian artifact. What most people miss.
  Real museum photos · Sourced
  ```
- **Phương án 2 (Ngắn gọn — 64 ký tự):**
  ```text
  Learning to read Asian museum objects. Real photos, sourced.
  ```
- **TikTok Social Links (`Edit profile > Social > YouTube`):** Kết nối tới kênh YouTube `Objects of Asia` (`https://www.youtube.com/channel/UCiQI8bljZ0Zdfus1Lil6x_w`).

### Bản chuẩn cho Facebook Page (khi tạo Page đăng Reels theo D-031):
- **Bio ngắn (Intro — giới hạn 101 ký tự):** Dùng **Phương án 1** của TikTok ở trên (76 ký tự).
- **Mục About / Story của Page:** Dán bản đầy đủ **YouTube Channel Description** ở §3a.

## 4. Còn mở
- Tác động của danh mục, từ khóa và thẻ lên lượt đề xuất: chưa có nguồn chính thức; nếu cần thì đo ở loạt thử (`TODO → Plan phase`).

## Sources
SRC-159, SRC-161 đến SRC-168, SRC-225, SRC-240 (trang trợ giúp chính thức của YouTube và chính sách bảo tàng); ảnh chụp màn hình YouTube Studio của owner (chat, 2026-11-04 SRC-169, và 2026-11-07 SRC-240).
