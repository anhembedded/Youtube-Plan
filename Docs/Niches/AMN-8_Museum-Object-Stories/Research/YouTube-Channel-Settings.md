# Discover — Thông số kênh YouTube (YouTube Studio > Settings) cho AMN-8

| Field | Value |
| :--- | :--- |
| Version | 0.1 (2026-11-04) |
| Status | Đề xuất; owner đặt trong YouTube Studio |
| Task | [EPIC-006I](../../../../Tasks/epics/EPIC-006_derisk-museum-object-stories/completed/EPIC-006I_youtube-settings-discover.md) |
| Phạm vi | Kênh YouTube của AMN-8. Phần Channel và Upload defaults dùng lại được cho kênh của ngách khác; từ khóa, danh mục, mô tả mẫu là riêng của ngách. TikTok và Facebook: làm khi có tài khoản |
| Next step | Owner đặt theo §2 và §3, bấm Save; chụp màn hình gửi trợ lý kiểm |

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

## 4. Còn mở
- Tác động của danh mục, từ khóa và thẻ lên lượt đề xuất: chưa có nguồn chính thức; nếu cần thì đo ở loạt thử (`TODO → Plan phase`).
- Cài đặt TikTok và Facebook Page: Discover riêng khi owner tạo tài khoản (`TODO → De-risk phase`, EPIC-006C).

## Sources
SRC-161 đến SRC-168 (trang trợ giúp chính thức của YouTube, đọc 2026-11-04); ảnh chụp màn hình YouTube Studio của owner (chat, 2026-11-04, SRC-169).
