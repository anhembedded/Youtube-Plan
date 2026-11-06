# Discover — Các ô khi tải video lên YouTube Studio (Details, Video elements, Visibility) cho AMN-8

| Field | Value |
| :--- | :--- |
| Version | 0.1 (2026-11-06) |
| Status | Đề xuất; owner điền khi tải từng video lên (video tải lên ở chế độ Private, chưa công khai) |
| Phạm vi | Mỗi video Shorts của AMN-8. Giá trị riêng của từng video (tiêu đề, mô tả) nằm ở §8 kịch bản của video đó. Mặc định của kênh: [Thông số kênh](YouTube-Channel-Settings.md) |
| Next step | Owner điền theo §1 đến §3, để Private, chụp màn hình gửi trợ lý kiểm; công khai là quyết định riêng của owner (C7) |

## At a glance
| | |
| :--- | :--- |
| Phải đúng | Audience **"No, it's not made for kids"** (SRC-162); Paid promotion **không tích** (SRC-207); Altered content **No** khi video không có hình AI trông như thật (SRC-192, D-018) |
| Quan trọng nhất cho lượt xem | Tiêu đề, ảnh bìa và mô tả: YouTube nói ba thứ này quan trọng hơn thẻ (tags); thẻ "play a minimal role" (SRC-204) |
| Thêm | Tải file phụ đề SRT của video (Video elements > Subtitles), để phụ đề bật tắt được đọc đúng tên riêng (SRC-206) |
| Giới hạn | YouTube không công bố tác động của danh mục, danh sách phát, ảnh bìa Shorts lên lượt đề xuất; những ô đó chọn theo đúng sự thật, không theo phỏng đoán |

## 1. Details
| Ô | Điền | Vì sao |
| :--- | :--- | :--- |
| Title | Theo §8 kịch bản; tối đa 100 ký tự; bắt đầu bằng câu mở của video | Tiêu đề khớp với giây đầu (PB-10); YouTube xếp tiêu đề trong nhóm thông tin quan trọng nhất (SRC-204). Không dùng từ giật gân (PB-8) |
| Description | Theo §8 kịch bản: một câu tóm tắt, dòng ghi nguồn ảnh, nguồn tư liệu, "Narration: AI voice", rồi 3 hashtag đúng chủ đề | Ghi nguồn (PB-11, PB-12); khai báo giọng AI (D-018). Hashtag phải đúng nội dung; quá 60 hashtag thì YouTube bỏ qua tất cả (SRC-205) |
| Thumbnail | **Select from video**: khung ở SC-1 có chữ "WHO IS HE?" | Bìa theo §8 kịch bản. Tác động của ảnh bìa riêng cho Shorts lên lượt xem chưa có nguồn chính thức |
| Playlists | Để trống ở video 01 | Một video chưa cần danh sách; khi có từ 2 video cùng vùng thì tạo, e.g. "Southeast Asian objects" |
| Audience | **No, it's not made for kids** | Người xem chính không phải trẻ em; nội dung lịch sử nghệ thuật cho người xem phổ thông (SRC-162); trùng mặc định kênh |
| Age restriction | **No, don't restrict** | Không có nội dung người lớn; hạn chế tuổi làm giảm hiển thị và quảng cáo (dòng giải thích của YouTube Studio) |

## 2. Show more
| Ô | Điền | Vì sao |
| :--- | :--- | :--- |
| Paid promotion | **Không tích** | Video không có tài trợ hay quan hệ thương mại; ô này chỉ dành cho nội dung có tài trợ (SRC-207) |
| Altered content | **No** (nếu owner chọn phương án B ở Q-017 thì Yes) | YouTube bắt khai báo nội dung AI trông như thật; giọng kể chung không giả ai, hình là ảnh thật (SRC-192, D-018) |
| Automatic chapters, Featured places, Automatic concepts | Giữ mặc định | Không ảnh hưởng tới Shorts dưới 3 phút; không có nguồn nói khác |
| Tags | Vài thẻ đúng: `Champa, Cham art, Dong Duong, Vietnam history, Asian art` | Thẻ có vai trò nhỏ, hữu ích khi từ hay bị viết sai (SRC-204): "Dong Duong" không dấu giúp người gõ không dấu; thêm quá nhiều thẻ là vi phạm chính sách spam (SRC-204) |
| Language and captions certification | Video language **English**; Caption certification **None** | Ngôn ngữ gốc của lời (SRC-168); chứng nhận phụ đề chỉ dành cho nội dung từng phát trên truyền hình Mỹ (theo dòng giải thích của mục; owner bấm dấu ? để kiểm) |
| Recording date and location | Để trống | Video không quay ở đâu; ghi nơi chụp ảnh dễ gây hiểu sai |
| License | **Standard YouTube License** | Như mặc định kênh (SRC-166) |
| Allow embedding; Publish to subscriptions feed | Bật (mặc định) | Không có lý do tắt |
| Shorts remixing | Giữ mặc định | Chưa có nguồn chính thức về tác động; xét lại khi có người remix |
| Category | **Education** | Như mặc định kênh |
| Comments | Bật; **Hold potentially inappropriate comments for review** | Video nói về một câu miệt thị người Chăm năm 1935: giữ bình luận xấu để owner duyệt; bình luận là tín hiệu KPI-4 |

## 3. Video elements, Initial check, Visibility
| Bước | Làm | Vì sao |
| :--- | :--- | :--- |
| Video elements > Subtitles | **Add > Upload file > With timing**, chọn file SRT của video (VA-24 ở video 01), ngôn ngữ English | YouTube nhận file phụ đề có thời điểm (SRC-206). Phụ đề tự động dễ sai tên riêng (Đồng Dương, Indravarman); file của dự án đúng nguyên văn kịch bản. Phụ đề bật tắt mặc định tắt, nên không chồng lên phụ đề cứng |
| Video elements > End screen, Cards | Bỏ qua | Video không kêu gọi theo dõi (PB-16) |
| Initial check | Chờ kết quả kiểm bản quyền và mức phù hợp quảng cáo; chụp màn hình gửi trợ lý | Bằng chứng cho C5 (Content ID); không có cảnh báo chưa chứng minh được video kiếm tiền được (S-4) |
| Visibility | **Private** cho tới khi bản TikTok và Reels sẵn sàng; công khai cả ba trong cùng một khoảng giờ; ghi giờ đăng | Owner quyết công khai (C7); giờ đăng là biến gây nhiễu (Results §4, Validation-Strategy §3) |

## Sources
SRC-162, SRC-166, SRC-168, SRC-192, SRC-204 đến SRC-207 (trang trợ giúp chính thức của YouTube, đọc 2026-11-06); ảnh chụp màn hình YouTube Studio của owner (chat, 2026-11-06, SRC-208).
