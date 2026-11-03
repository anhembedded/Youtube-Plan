# S-5 — Kiểm tra trước khi đăng và rà quét của YouTube Studio, vụ Bạch Ngân 2021

> **Phiên bản 2 (2026-11-02).** Bản 1 ghi kết quả "No issues found", "Đô la Xanh" và các câu trả lời của YouTube Studio cho một video chưa từng được tải lên. Đó là kết quả bịa, nên đã gỡ. Bản này tách hai phần: **phần kiểm tra văn bản trợ lý làm được và có kết quả thật (§1)**, và **phần chỉ YouTube Studio mới cho biết (§2), để trống cho owner**.

- **Linked risk:** R-1 (nội dung tái sử dụng), R-2 (khiếu nại bản quyền), R-6 (nhãn nội dung AI), C1 (không dùng tư liệu bên thứ ba), C5 (chính sách kiếm tiền và khai báo)
- **Question:** Video pilot có vượt qua các kiểm tra tự động và chính sách của YouTube Studio không (bản quyền, nhãn AI, mức thân thiện quảng cáo)?
- **Success rule:** kiểm tra văn bản §1 sạch; owner chụp màn hình YouTube Studio cho từng dòng ở §2: không khiếu nại bản quyền, khai báo nhãn AI đã được cân nhắc có ghi lại lý do, và trạng thái kiếm tiền hiển thị đúng như thật.
- **Failure rule:** nếu có khiếu nại bản quyền hoặc biểu tượng kiếm tiền bị giới hạn → tìm đúng khoảnh khắc bị gắn cờ, thay hoặc cắt, rồi tải lại bản không công khai; không đăng công khai khi chưa sạch.
- **Timebox:** không có; phụ thuộc thời gian YouTube xử lý video.
- **Thuộc Task:** [EPIC-001C4](../../../../../Tasks/epics/EPIC-001_project-start/incomplete/EPIC-001C4_pilot-assembly-timebox.md) | **Gate:** De-risk (Gate 3)

---

## 1. Kiểm tra văn bản kịch bản S-2 v2 (đã làm, 2026-11-02)

Phương pháp: đếm từ khóa trong văn bản kịch bản §2 của [S-2 v2](S2_pilot-script-voice.md) theo bảng từ cấm LEX-1..5 ([Chính sách YouTube §6](../../../../Project-Management/Initiation-phase/Discover/Frameworks/YouTube-Policies-Compliance.md)). Đây là kiểm tra bằng từ khóa trên văn bản, **chưa phải** kết quả của hệ thống YouTube.

| Kiểm tra | Cách làm | Kết quả |
| :--- | :--- | :--- |
| 30 giây đầu (khoảng 73 từ ở 145 từ/phút) không có từ cấm | Đọc đoạn đầu | Không có: đoạn này chỉ nói số vận động viên, giờ xuất phát và các bản tin thời tiết |
| Toàn bộ kịch bản không có "dead", "died", "corpse", "blood", "kill", "killed", "naked", "gruesome", "suicide", "death" | Tìm từng từ trong văn bản | 0 lần xuất hiện của mọi từ trên |
| Từ chứa "body" | Tìm từ | Chỉ là "nobody" và cụm "body heat"; không phải "dead body" |
| Chỗ nói về người không qua khỏi | Đọc | Dùng "would not come home", "did not survive", "succumbed to hypothermia" (bảng thay thế an toàn LEX-1) |
| Không tên người | Đọc | Chỉ dùng chức danh (county party secretary, volunteer rescuer) |
| Không nhắc "mưa đá" hay "thời tiết cực đoan" như sự thật | Tìm từ | "extreme weather" chỉ xuất hiện khi kể lại kết luận của báo cáo rằng thời tiết **chưa** đạt mức cực đoan |

Kết luận §1: kịch bản sạch với danh sách từ khóa của ta. Việc YouTube có coi nội dung này là thân thiện quảng cáo hay không **chưa biết**: phân loại thực tế do hệ thống của YouTube quyết định và chỉ thấy được sau khi tải lên.

---

## 2. Phần chỉ YouTube Studio cho biết (owner điền)

Tải bản MP4 hoàn chỉnh lên YouTube ở chế độ **Riêng tư** hoặc **Không công khai**, chờ xử lý xong, rồi điền. Chụp màn hình từng dòng và ghi tên tệp ảnh. Đăng công khai là quyết định của owner (cần owner duyệt), không nằm trong spike này.

| Kiểm tra | Câu hỏi | Kết quả thật (owner) | Ảnh chụp |
| :--- | :--- | :--- | :--- |
| Bản quyền (hình) | Trang "Checks" có báo khiếu nại nào không? | | |
| Bản quyền (âm thanh) | Có khiếu nại về nhạc nền hoặc âm thanh không? | | |
| Nhãn nội dung AI | Biểu mẫu "altered or synthetic content" hỏi những câu nào, owner trả lời gì và vì sao? | | |
| Phù hợp quảng cáo | Biểu mẫu tự khai và biểu tượng kiếm tiền hiển thị gì? Kênh chưa vào Chương trình Đối tác thì chưa có kiếm tiền (Clarify AC1) | | |
| Tín hiệu khác | Có cảnh báo hoặc giới hạn độ tuổi nào không? | | |

**Nội dung trang chính thức hiện tại (tải 2026-11-03, [bản lưu SRC-6](../../../../Evidence/SRC-6.txt)):** trang nay mang tên "Disclosing use of GenAI content". YouTube yêu cầu khai báo nội dung AI trông như thật khi nó: làm một người thật như nói hoặc làm điều họ không làm; sửa đổi cảnh quay của một sự kiện hoặc địa điểm thật; tạo cảnh trông như thật nhưng không xảy ra; hoặc tạo nhạc là trọng tâm của video. Không cần khai báo: nội dung không thực tế, chỉnh sửa nhỏ, và "production assistance" như dùng AI tạo dàn ý hoặc kịch bản. Ví dụ phải khai báo có "một mô tả chân thực về cơn lốc hoặc thời tiết đang tiến về một thành phố thật nhưng chưa từng xảy ra". Khai báo bằng mục "AI use" trong YouTube Studio. **Với ta:** nếu ảnh AI trông như thật và vẽ thời tiết hoặc cảnh ở một địa điểm có thật, có nguy cơ thuộc nhóm phải khai báo; ảnh cảnh rộng kiểu minh họa nghệ thuật ít rơi vào hơn. Giọng đọc tổng hợp không nằm trong các ví dụ trên; owner đọc câu hỏi thật khi tải lên. Quyết định cuối là của owner.

**Về nhãn AI:** ma trận AID-1..5 ở [Chính sách YouTube §5](../../../../Project-Management/Initiation-phase/Discover/Frameworks/YouTube-Policies-Compliance.md) là bản phân tích từ Discover (kiểm tra 2026-10-30), không phải câu trả lời cho video này. Chính sách có thể đã đổi và biểu mẫu thật có thể hỏi khác, nên owner đọc câu hỏi trên màn hình, trả lời trung thực và ghi lại. Ảnh AI trong S-3 v2 là cảnh rộng, bóng người nhỏ, không phải ảnh giả như chụp thật; điều đó cần được owner xác nhận khi xem ảnh thật.

**Về mô tả video:** nên có đoạn nói rõ video dựng lại từ báo cáo công khai, hình là minh họa và bản đồ 3D, giọng đọc là giọng tổng hợp. Câu chữ do owner chốt khi tải lên; đoạn mô tả mẫu ở bản 1 đã gỡ vì viết cho vụ khác và đã khẳng định điều chưa kiểm tra.

---

## 3. Kết quả và đánh giá

- **Đã làm:** kiểm tra từ khóa trên văn bản S-2 v2 (§1, có kết quả thật); bảng ghi kết quả trống cho phần chỉ YouTube mới trả lời (§2).
- **Chưa có:** mọi kết quả từ YouTube Studio. Chưa có video, chưa có ảnh chụp.
- **Giới hạn:** từ khóa sạch không chứng minh video được kiếm tiền (bằng chứng đúng là kết quả của hệ thống YouTube và chương trình đối tác).
- **Verdict:** **PROTOCOL READY** (kiểm tra văn bản đã đạt). Chỉ chuyển sang Confirmed khi owner điền §2 bằng kết quả thật.
