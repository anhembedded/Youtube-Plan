# D-117 — AMN-8: mọi video từ nay có nhạc nền và nhạc kết thúc (bắt đầu từ video cuộn Nam tuần)

**Scope:** AMN-8, mọi video làm từ ngày này (áp dụng đầu tiên cho [southern-tour-scrolls-2026](../Niches/AMN-8_Museum-Object-Stories/Videos/southern-tour-scrolls-2026/Pilot-Brief.md), cả bản dài lẫn bản Short); đóng [Q-029](../README.md#5-open-question-register)
**Date:** 2026-11-15
**Status:** Accepted
**Decided by:** The owner: *"phần nhạc nền là phải có nhé … có cái nhạc kết thúc nữa hình như có tiêu chí nhạc kết thúc ở đâu đó đó"* (chat, 2026-11-15), sau khi trợ lý đưa thiết kế âm thanh 0.2 với nhạc nền để ngỏ (Q-029); và, khi trợ lý hiểu đó chỉ là cho video này: *"Ko, từ nay ngách này sẽ có nhạc nền tất cả"* (chat, 2026-11-15)

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner quyết: có nhạc nền và nhạc kết thúc |
| 🔵 Trợ lý chọn trong phạm vi đã duyệt | chọn bài nhạc trong thư viện chung (BGM-01 đến BGM-05), ghi lại; owner đổi được sau khi nghe |

## 1. Context
- Thiết kế âm thanh 0.2 coi nhạc nền là chọn lựa (M0 không nhạc là mặc định) vì quy tắc kênh cũ: *"không dùng nhạc nền trong loạt thử để giữ nguyên biến đo lường"* ([Editorial-and-Trust, mục Âm lượng, Tiếng động & Nhạc](../Niches/AMN-8_Museum-Object-Stories/Channel/Editorial-and-Trust.md)); thư viện nhạc nền ở trạng thái thử nghiệm ([BGM README](../Resources/Audio/BGM/README.md), D-065).
- Video này là một video dài kiểu phim tài liệu (D-104, D-114); owner muốn nó như một bộ phim chứ không phải một đoạn truyền thông tin.
- Tiêu chí kết thúc đã có sẵn ở hai nơi: [BGM README mục 2](../Resources/Audio/BGM/README.md) (nhạc nền hạ dần để nhường câu kết và thẻ bảo tàng; không tiết tấu mạnh; giọng đọc đi đầu) và [Outro README mục 2](../Resources/Audio/Outro/README.md) (đoạn kết khớp thẻ bảo tàng hai lớp `CH-9`, lồng trên `SFX-07` và nhạc nền hạ dần).

## 2. Options
| Option | Được | Mất |
| :--- | :--- | :--- |
| A. Không nhạc, chỉ tiếng động (M0) | Giữ biến đo lường; ít việc | Trái ý owner; khó dựng cảm xúc cho video 8 phút |
| **B. Nhạc nền suốt phim với các chỗ tắt có chủ ý, và nhạc kết thúc theo tiêu chí có sẵn (chọn)** | Đúng ý owner; thư viện có sẵn bài | Thêm một biến vào phép đo: so với video không nhạc phải ghi rõ |
| C. Tạo nhạc mới cho video này (D-100) | Hợp từng cảnh nhất | Tốn công và thời gian của owner; chưa cần ngay |

## 3. Decision
🟢 **Chọn B.**
1. **Mọi video AMN-8 từ nay có nhạc nền suốt phim và nhạc kết thúc**, bản dài và bản Short. Quy tắc "không nhạc nền trong loạt thử" hết hiệu lực; video 01 đến 09 đã làm trước đó không sửa lại.
2. 🔵 Bài dùng: `BGM-01` (nền trầm, bí ẩn), `BGM-02` đến `BGM-05` (piano và cello) cho phần còn lại; không dùng `BGM-06`/`BGM-07` (sáo gỗ, dễ nghe như nhạc phương Đông giả). Phân bố theo cảnh ở [Sound-Design mục 5](../Niches/AMN-8_Museum-Object-Stories/Videos/southern-tour-scrolls-2026/Sound-Design.md).
3. Nhạc kết thúc theo tiêu chí có sẵn: nhạc nền hạ dần từ lúc câu hỏi cuối để nhường câu mời follow và thẻ bảo tàng hai lớp; `SFX-07` ở thẻ kết (bắt buộc, `CH-11`); không kết bằng cao trào.
4. Nhạc nền không bao giờ tranh giọng đọc: −26 đến −32 dB dưới giọng, không trống (BGM README mục 2). Các chỗ im lặng có chủ ý (nguồn im, câu hỏi, chữ "im lặng") vẫn giữ; nhạc tắt ở đó.
5. Khi so kết quả một video có nhạc với các video không nhạc đã đăng trước đó, ghi "có nhạc nền" vào `Results.md` của video (một biến đổi khác; nhạc là mặc định của kênh từ nay, nên không còn phép so có/không nhạc trong cùng loạt).

## 4. Consequences
- Đóng Q-029 ([Docs/README.md](../README.md)); cập nhật `PB-28` trong Pilot-Brief và Sound-Design mục 5 (nhạc bắt buộc, bảng cảnh, nhạc kết thúc).
- Cập nhật `CH-8` và `CH-11` ([Channel/README](../Niches/AMN-8_Museum-Object-Stories/Channel/README.md), [Editorial-and-Trust](../Niches/AMN-8_Museum-Object-Stories/Channel/Editorial-and-Trust.md)): bỏ "không nhạc nền"; mọi brief video của AMN-8 từ nay có một dòng âm thanh gồm nhạc nền và nhạc kết thúc.
- Owner nghe thử và đổi bài hoặc yêu cầu tạo nhạc mới (phương án C) nếu chưa đủ.
- Ảnh hưởng (mã): C3, D-104, D-107, D-114, PB-28, PB-46, AX-12.
