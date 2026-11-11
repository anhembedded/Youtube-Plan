# D-054 — AMN-8: mọi video có một câu mời bình luận tinh tế (thay nhóm "không lời mời" của D-049)

**Scope:** AMN-8, mọi video từ video 05 (video 04 đã duyệt kịch bản có dòng mời rõ, giữ nguyên trừ khi owner đổi)
**Date:** 2026-11-11
**Status:** Accepted
**Decided by:** The owner: *"và thêm 1 tiêu chí mới cho video chung là, phải có câu hỏi hay gì đó để khuyến khích khán giả cmt, nhưng phải thật tinh tế"* (chat, 2026-11-11)

| Label | Meaning |
| :--- | :--- |
| 🟢 Owner decision | owner quyết; có câu trích |

## 1. Context
[D-049](D-049_amn8-cta-ab-test.md) xen kẽ video có và không có dòng mời tương tác để đo; nhóm không lời mời (video 03, 05) không có câu nào khuyến khích bình luận. Owner muốn mọi video có một lời khuyến khích, nhưng tinh tế. Facebook từng hạ mức hiển thị bài ép người xem "like, share, comment" (SRC-317), còn bài xin lời khuyên hay gợi ý thì không bị ảnh hưởng; bằng chứng này từ năm 2017, về News Feed, chưa nói về Reels.

## 2. Options
| Option | Benefit | Cost and risk |
| :--- | :--- | :--- |
| A. Giữ xen kẽ của D-049 | Biến đo sạch | Một nửa số video không khuyến khích bình luận; owner không muốn |
| B. Mọi video có một câu hỏi mở tinh tế rút từ Insight | Mọi video đều có lời mời; câu hỏi gốc từ chuyện nên ít giống mồi tương tác | Mất nhóm "không lời mời" làm mốc nền; khó đo riêng hiệu quả |
| C. Mọi video có dòng mời rõ ("tell me in the comments") | Dễ thấy | Giống mồi tương tác (SRC-317); không tinh tế |

## 3. Decision
🟢 Phương án B. Quy tắc chính thức là `CH-12` ở [Editorial-and-Trust §7](../Niches/AMN-8_Museum-Object-Stories/Channel/Editorial-and-Trust.md). Tóm tắt: một câu hỏi mở trong cảnh cuối, tối đa khoảng 15 từ, rút từ Insight, người xem trả lời bằng nơi chốn, kinh nghiệm hay hiểu biết của chính họ; không có chữ "comment", "like", "subscribe" hay lệnh; không xin một từ, emoji hay con số cụ thể; không chọn phe; trung lập ở chủ đề chiến tranh; bình luận ghim lặp lại ý đó bằng chữ khác (AX-9). D-049 hết hiệu lực từ video 05: không còn nhóm "không lời mời"; kiểu dòng mời rõ của video 04 là nhóm duy nhất để so với kiểu tinh tế của các video sau, đọc khi đủ số video (ví dụ).

## 4. Consequences
- Sửa mẫu brief (PB-16), bước kịch bản của quy trình, vòng kiểm kịch bản, Video-Workflow §2b.
- Video 05: SC-8 có câu hỏi "Where you live, which place has a story that no single record tells?" và bản Việt tương ứng (câu hỏi đổi sau kiểm độc lập vòng 1 để tránh câu trả lời có/không).
- Đo: bình luận trên 1.000 lượt xem (AX-9), nhóm theo kiểu câu hỏi; chưa đo được, `TODO → De-risk phase`.
- Ảnh hưởng (mã): A12, A21, R-12, KPI-3, AX-9, D-049.
