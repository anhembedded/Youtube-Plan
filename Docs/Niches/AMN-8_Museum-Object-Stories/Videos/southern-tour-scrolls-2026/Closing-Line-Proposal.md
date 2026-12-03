# Đề xuất: lời kết và thẻ kết của video dài (`southern-tour-scrolls-2026`, `AMN-8`)

| Field | Value |
| :--- | :--- |
| Version | 0.1 (2026-11-17) |
| Status | **Đã chọn hình 2 (B)** ([D-139](../../../../Decisions/D-139_amn8-long-video-closing-sign-off.md)); lời giọng phương án 1 do trợ lý chọn, đổi được trước khi tạo giọng. Bản tiếng Anh đã thêm `SC-33`; bản tiếng Việt chưa |
| Căn cứ | [D-062](../../../../Decisions/D-062_amn8-closing-promise-and-follow-line.md) (dòng kết mọi video), [D-066](../../../../Decisions/D-066_amn8-closing-line-follow-only.md) (giọng chỉ còn lời mời follow, lời hứa ở lại thẻ chữ), [D-130](../../../../Decisions/D-130_amn8-short-closing-line-stands.md) (dòng kết của Short), [Director-Blueprint.md](Director-Blueprint.md) mục "Không làm" (chưa quyết `Follow` hay `Subscribe`) |

## At a glance
| | |
| :--- | :--- |
| Vấn đề | Bản dài chưa có lời kết nào bằng giọng sau câu hỏi cuối; đây là video dài đầu tiên của kênh |
| Nhận xét của người review (owner chuyển, 2026-11-17) | Không đọc `Objects of Asia. Each artifact, one thing most people miss. Follow for the stories behind museum objects.` thành lời: sau một video có tâm trạng bảo tàng, tài liệu, suy ngẫm, câu `Follow for the stories behind museum objects` nghe như mạng xã hội, rơi tông. Câu khẩu hiệu `Each artifact, one thing most people miss.` nên để bằng chữ trên màn hình, để người xem thấy đó là khẩu hiệu của thương hiệu chứ không phải lời quảng cáo theo dõi kênh |
| Đề xuất của trợ lý | Giọng chỉ hai nhịp ngắn, không có chữ `follow`; khẩu hiệu bằng chữ trên thẻ hồ sơ; không thanh Follow (hình A) |
| Chờ owner | Chọn câu giọng (1 hoặc 2 bên dưới), chọn hình A hoặc B, rồi tôi thêm `SC-33` ở cả hai ngôn ngữ |

## 1. Lời bằng giọng (một clip `SC-33`, sau câu hỏi cuối và một khoảng lặng)
| Phương án | Lời đọc | Ý |
| :--- | :--- | :--- |
| **1 (đề xuất)** | `Objects of Asia.` (dừng) `Another object. Another story.` | Báo trước kênh làm gì tiếp mà không xin gì; hợp một video đầu tiên của loạt |
| 2 | `Objects of Asia.` (dừng) `Until next time.` | Khép nhẹ nhất, nhưng chung chung, ít nói được kênh là gì |
| Không chọn | `Objects of Asia. Each artifact, one thing most people miss. Follow for the stories behind museum objects.` | Bị nhận xét là rơi tông (đoạn trên); dòng này giữ cho Short (D-130), không cho bản dài |

Cả hai phương án không có chữ `follow` hay `subscribe`, nên câu hỏi mở `Follow` hay `Subscribe` của Blueprint không còn chặn bản dài. Tiếng Việt: dùng clip `OUTRO-01` đã thu (`Objects of Asia. Mỗi cổ vật, một điều ít ai để ý. Follow để khám phá câu chuyện tiếp theo!`) chỉ khi owner muốn; nếu theo nhận xét trên thì bản Việt cần một câu tương ứng (ví dụ `Objects of Asia. Một cổ vật khác. Một câu chuyện khác.`), phải thu mới.

## 2. Thẻ kết bằng chữ (hai hình để xem, khung cuối của video, 1920 × 1080)
Hai hình dựng bằng chính `end-card` của vidkit trên khung cuối của `VP-010_en`:
- **A, chỉ chữ (đề xuất):** [proposal/end-card_A_text-only.png](proposal/end-card_A_text-only.png): thẻ hồ sơ bảo tàng, dòng `Each artifact, one thing most people miss.` ở cuối thẻ, không thanh Follow.
- **B, có thanh Follow:** [proposal/end-card_B_with-follow-bar.png](proposal/end-card_B_with-follow-bar.png): như A kèm thanh `FOLLOW OBJECTS OF ASIA`. Rõ lời mời hơn, nhưng đúng loại chữ mà nhận xét thấy giống quảng cáo.

Dòng `Narration: AI voice` vẫn nằm trong thẻ (D-137: giọng của bản dài là giọng cũ của Short).

## 3. Việc làm sau khi owner chọn
1. Thêm `SC-33` (loại A: lời kết) vào kịch bản tiếng Anh (0.5) và tiếng Việt (1.5), vào hai tệp lời đọc dạng đoạn; chuyển thẻ kết từ `SC-32` sang `SC-33`.
2. Cập nhật `scenes.json` của `VP-009_vi` và `VP-010_en`, [08_STORYBOARD.md](08_STORYBOARD.md) và [10_VOICE_PRODUCTION.md](10_VOICE_PRODUCTION.md) (33 cảnh).
3. Ghi một quyết định `D-nnn` (lời kết của bản dài), vì sửa `D-062`/`D-066` cho định dạng dài.
4. Owner tạo thêm clip `SC-33.mp3`; các clip `SC-1` đến `SC-32` không đổi.

Tiếp theo: owner chọn. Không ai cần duyệt thêm vì đây là việc của owner (đổi lời đọc đã khóa).
