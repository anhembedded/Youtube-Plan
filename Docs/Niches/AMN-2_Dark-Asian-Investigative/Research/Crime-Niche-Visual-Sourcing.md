# Ngách án: các kênh lấy hình ở đâu, và quy tắc "không tư liệu bên thứ ba" có đúng không

> **Cập nhật 2026-11-03:** AMN-1 đã bị bỏ ([D-011](../../../Decisions/D-011_drop-amn1-and-reopen-niche-selection.md)). Tài liệu này phục vụ ngách án (phương án dự phòng AMN-2).

**Phiên bản:** 0.1 (2026-11-03) · **Liên quan:** [D-010](../../../Decisions/D-010_reopen-niche-choice-on-visual-cost.md), [CR-22](../../../Project-Management/Initiation-phase/Discover/Frameworks/CR-22_Visual-Cost-Test.md), [Clarify C1](../../../Project-Management/Initiation-phase/Clarify/Clarify.md)

## At a glance
| | |
| :--- | :--- |
| Câu hỏi | Quy tắc C1 (không dùng hình của bên thứ ba) có phải là yêu cầu của YouTube, hay là lựa chọn của dự án chặt hơn thông lệ của ngách án? |
| Kết quả | C1 chặt hơn thông lệ. Hai hướng dẫn cho người làm kênh án liệt kê nhiều nguồn hình hợp pháp ngoài slide; chính sách YouTube không cấm hình về vụ án mà cấm cảnh hiện trường hay tai nạn "gần như không có ngữ cảnh" |
| Độ tin | Chính sách: Fact (đã đọc trang gốc). Thông lệ ngách: Assumption (hai bài hướng dẫn của công ty bán công cụ, không phải số liệu kênh) |
| Chưa làm | Chưa kiểm giấy phép từng nguồn hình; chưa xem kênh án nào cụ thể; chưa có số liệu giữ chân so sánh slide với hình thật |
| Tiếp theo | Owner quyết có cho ngoại lệ C1 không; mình kiểm giấy phép của nguồn nào được chọn |

## 1. Chính sách YouTube (Fact, SRC-73, đọc 2026-11-03)
- Trang "Advertiser-friendly content guidelines" liệt kê trong nhóm bạo lực, mục *không có thu nhập quảng cáo*: "crime scenes or accident photos with little to no context" và hậu quả bạo lực có hình ảnh cực sốc (nhiều máu, quằn quại).
- Cùng trang, ở dòng "Enabling dishonest behavior", mục *có thể có thu nhập quảng cáo* ghi ví dụ: "Documentaries about crime. Personal accounts by individuals affected by crimes." Mình đọc cấu trúc bản trích văn bản, chưa xem bảng nhiều tầng trên trình duyệt; nên xem lại bằng mắt.
- Trang cũng nêu rằng ngữ cảnh giáo dục, báo chí hoặc phim tài liệu được tính (ví dụ báo cáo về một sự kiện bạo lực trong ngữ cảnh báo chí có thể đủ điều kiện kiếm tiền).
- **Chưa tìm thấy** câu nào về ảnh nạn nhân hay ảnh nghi phạm riêng. Đó là khoảng trống, không phải bằng chứng rằng được phép.

## 2. Thông lệ của ngách (Assumption, SRC-74 và SRC-75)
Hai bài hướng dẫn làm kênh án (công ty bán công cụ, mục đích tiếp thị; không phải số liệu kênh):
- SRC-75 liệt kê các loại hình: video địa điểm (Pexels, Pixabay, Storyblocks), phim tư liệu tin tức (AP Archive, Getty, có giấy phép), ảnh lưu trữ (Wikimedia Commons, kho báo), bản đồ động (Datawrapper, Canva), ảnh AI kiểu phác họa phiên tòa (Midjourney), chữ nêu dữ kiện, và dựng lại cảnh bằng video kho tránh máu.
- SRC-74 liệt kê "đường an toàn hơn": nguồn Creative Commons (Wikimedia Commons, Library of Congress), tài liệu công cộng, video kho có giấy phép; cảnh báo rằng dùng phim Reuters và AP là bị gậy bản quyền, và YouTube không quyết định thay ai chuyện fair use.
- Cả hai nói giống nhau nên không coi là hai bằng chứng độc lập.

## 3. Điều này nói gì về thử nghiệm T-B và về C1
- Slide chữ và dòng thời gian là một trong nhiều loại hình mà các hướng dẫn nêu, không phải toàn bộ loại hình của ngách. Cách đo của T-B chỉ phản ánh loại này.
- C1 (và luật của bài thử) chặt hơn thông lệ. Không có bằng chứng ở đây rằng C1 sai; chỉ biết nó loại bỏ cả nhóm nguồn hình mà người trong ngách dùng.
- Mỗi nguồn ngoại lệ có giấy phép riêng cần đọc (`TODO → Discover phase`): Wikimedia Commons (Creative Commons cần ghi tác giả), kho miễn phí (Pexels, Pixabay) chưa đọc điều khoản; phim tin tức có giấy phép tốn tiền.

## 4. Các lựa chọn cho hình (để owner quyết)
| Lựa chọn | Có gì | Điều chưa biết |
| :--- | :--- | :--- |
| 1. Giữ C1, chỉ hình tự tạo (đang đo ở T-B) | Không rủi ro bản quyền; đã có slide | Giữ chân với toàn slide chữ chưa đo |
| 2. Cho phép ảnh có giấy phép rõ (Commons, kho miễn phí) | Thêm ảnh địa điểm và tài liệu | Có ảnh nào cho vụ cụ thể không; giấy phép từng ảnh |
| 3. Hình AI kiểu phác họa | Bản vẽ không giống ảnh thật; ngách dùng | Cần chọn công cụ và chi tiền; khai báo theo SRC-6 |
| 4. Mua phim tư liệu tin tức có giấy phép | Gần với thông lệ | Giá chưa tra; cần ngân sách (Q-002) |

## 5. Bước tiếp
- Owner chọn có thử thêm lựa chọn 2 hoặc 3 trong bài đo hay không. Nếu có, mình tìm ảnh có giấy phép cho vụ Hugjiltu và ghi giấy phép từng ảnh trước khi dùng.
- Đo thêm một biến thể T-B với loại hình đó để so với slide chữ.
