# YouTube Policies, Copyright & AI Disclosure Framework

> **Cập nhật 2026-11-03:** tài liệu này được viết khi ngách còn là AMN-1. Theo [D-011](../../../../Decisions/D-011_drop-amn1-and-reopen-niche-selection.md), mọi quy chuẩn riêng của ngách đó (bản đồ 3D, quy tắc "3 nguồn tài nguyên", từ vựng dã ngoại, phân tích sinh tồn) đã được gỡ. Còn lại là khung chung về chính sách YouTube; quy chuẩn chi tiết cho ngách mới được viết sau khi ngách được chọn (`TODO → Plan phase`). Các mã đã gỡ vẫn giữ chỗ để không dùng lại số.

> **At a glance:**  
> - **Chủ đề:** quy chuẩn biên tập chuyển hóa chống Reused Content, kiểm soát bản quyền, khai báo nhãn AI và giữ trạng thái quảng cáo cho kênh tài liệu tiếng Anh Global Tier 1.  
> - **Vấn đề cốt lõi:** nếu không kiểm soát chặt, kênh dính án phạt Reused Content (SRC-5), gậy bản quyền (SRC-8, R-2) hoặc bị bóp tương tác do nhãn AI (SRC-6).  
> - **Mục tiêu:** vượt kiểm duyệt YPP, 0 gậy bản quyền, giữ trạng thái kiếm tiền đầy đủ.  
> - **Thuộc Task:** [EPIC-001B4](../../../../../Tasks/epics/EPIC-001_project-start/completed/EPIC-001B4_youtube-policies.md) | **Gate:** Discover (Gate 2)  
> - **Tiếp theo:** quy chuẩn chi tiết cho ngách được chọn.

---

## 1. Bối cảnh & 4 Bài toán Chính sách Cốt lõi (PRB-6 đến PRB-9)

Trong giai đoạn 2024–2026, thuật toán kiểm duyệt của YouTube vận hành bởi các mô hình học máy đa phương thức: Content ID quét vân tay âm thanh và video; mô hình thị giác phân tích khung hình; mô hình ngôn ngữ phân tích transcript và đối chiếu với văn bản chính sách.

| Mã bài toán | Tên rào cản chính sách | Cơ chế trừng phạt của YouTube | Tác động dự án |
| :---: | :--- | :--- | :--- |
| **PRB-6** | **Bẫy Nội dung Tái sử dụng & Rập khuôn (Reused & Inauthentic Content)** | YPP từ chối đơn hoặc tước quyền kiếm tiền nếu kênh chỉ dịch và đọc lại tài liệu mà không tạo giá trị gia tăng đáng kể (SRC-5). | Vi phạm R-1, A1; mất khả năng tạo doanh thu (O1). |
| **PRB-7** | **Bẫy Gậy Bản quyền (Copyright Strike)** | Dùng ảnh, video hoặc âm thanh của người khác mà không có giấy phép phù hợp (SRC-8). | Vi phạm C1, R-2; 3 gậy dẫn đến xóa kênh. |
| **PRB-8** | **Bẫy Khai báo Sai Nhãn AI (Altered/Synthetic Media)** | Không khai báo hoặc khai báo sai nội dung do AI tạo sinh (SRC-6). | Vi phạm C5 d; giảm uy tín và tương tác. |
| **PRB-9** | **Bẫy Giới hạn Quảng cáo (Limited Ads)** | Nội dung bạo lực, nhạy cảm hoặc gây sốc vi phạm Tiêu chuẩn Nhà quảng cáo (SRC-21, SRC-73). | Doanh thu giảm mạnh; vi phạm O1, AC1. |

---

## 2. Tiêu chí Đánh giá Tuân thủ Chính sách (CR-6 đến CR-9)

| Mã tiêu chí | Tiêu chuẩn đánh giá | Thang đo | Hóa giải bài toán |
| :---: | :--- | :--- | :--- |
| **CR-6** | **Chuẩn mực Chuyển hóa & Tính Nguyên bản** | Kịch bản tiếng Anh viết mới 100%, có giá trị gia tăng rõ (phân tích, bối cảnh, cấu trúc), không là bản tóm tắt của bài gốc. | `PRB-6` |
| **CR-7** | **Miễn nhiễm Bản quyền** | Mọi tài nguyên trên timeline có giấy phép đã kiểm và tuân thủ ghi nguồn; số gậy = 0. | `PRB-7` |
| **CR-8** | **Khai báo Nhãn AI Hợp lệ** | Tuân thủ quy định khai báo (SRC-6) bằng cách trả lời đúng câu hỏi thật trong YouTube Studio. | `PRB-8` |
| **CR-9** | **Giữ Trạng thái Quảng cáo** | Video đạt biểu tượng kiếm tiền đầy đủ; không bị giới hạn quảng cáo hay gắn 18+. | `PRB-9` |

---

## 3. Quy chuẩn Biên tập Chuyển hóa (TRF)

Để vượt định nghĩa *"Reused Content"* theo [Chính sách Kiếm tiền Kênh YouTube](https://support.google.com/youtube/answer/1311392) (Fact, SRC-5), một video không được là bản tóm tắt thô. Các lớp giá trị gia tăng không phụ thuộc ngách:

| Mã lớp | Lớp chuyển hóa | Phương thức | Giá trị gia tăng cho người xem |
| :---: | :--- | :--- | :--- |
| **TRF-1** | **Tái cấu trúc cốt truyện (cấu trúc 3 hồi)** | Viết lại 100% kịch bản tiếng Anh theo cấu trúc kể chuyện tài liệu có mở, phát triển và kết. | Biến tư liệu khô thành trải nghiệm kể chuyện; hook đầu video giữ chân người xem. |
| **TRF-2** | (Đã gỡ 2026-11-03, D-011: mô phỏng bản đồ 3D của ngách cũ.) | — | — |
| **TRF-3** | **Phân tích nguyên nhân và giá trị giáo dục có nguồn** ([D-008](../../../../Decisions/D-008_redefine-trf3-as-sourced-cause-analysis.md); nội dung cụ thể theo ngách được chọn) | Mỗi nhận định phân tích có nguồn đã kiểm, không do trợ lý tự nghĩ. | Giá trị giáo dục mà nhân viên duyệt YPP tìm kiếm. |
| **TRF-4** | **Giọng đọc và âm thanh riêng** | Thuyết minh tiếng Anh bằng giọng AI đã chọn (ElevenLabs, giọng Adam, [D-006](../../../../Decisions/D-006_use-elevenlabs-starter-for-pilot.md)), ngắt nghỉ có chủ ý. | Giá trị sản xuất; tránh cảm giác đọc máy rập khuôn. |

---

## 4. Quy chế Bản quyền Tài nguyên

- **Nguyên tắc (Clarify C1, C7):** ảnh, video, nhạc, giọng và văn bản của người khác chỉ được dùng khi owner duyệt và có giấy phép đã đọc. Mỗi tài nguyên ghi lại nguồn, giấy phép và ngày kiểm tra.
- **Không dùng khi chưa có giấy phép:** ảnh báo chí và ảnh hiện trường (BLK-1), video do người khác quay (BLK-2), nhạc thương mại (BLK-3).
- **Nhạc:** YouTube Audio Library dùng được để kiếm tiền và không bị Content ID khiếu nại; nhạc Creative Commons phải ghi tác giả (SRC-68).
- **Danh sách nguồn hình cụ thể** cho ngách mới được đặt sau khi chọn ngách (`TODO → Plan phase`). Các mã AST-1 đến AST-3 của ngách cũ đã được gỡ.

---

## 5. Ma trận Quyết định Khai báo Nhãn AI (AID)

Từ 18/03/2024, YouTube yêu cầu khai báo nội dung do AI tạo sinh hoặc chỉnh sửa trong YouTube Studio ([Disclosing use of altered or synthetic content](https://support.google.com/youtube/answer/14328491), Fact, SRC-6). Cột "Quy định" là diễn giải của người soạn; kiểm tra lại câu hỏi thật trong YouTube Studio.

| Mã quy tắc | Thành phần nội dung | Công nghệ | Quy định YouTube (diễn giải) | Hành động |
| :---: | :--- | :--- | :--- | :--- |
| **AID-1** | (Đã gỡ 2026-11-03, D-011: bản đồ 3D của ngách cũ.) | — | — | — |
| **AID-2** | **Giọng đọc thuyết minh** | ElevenLabs | Không yêu cầu nếu không nhại giọng người thật | Không cần tích nhãn |
| **AID-3** | **Kịch bản và nghiên cứu** | DeepSeek, Claude | Không yêu cầu (công cụ hỗ trợ văn bản) | Không cần tích nhãn |
| **AID-4** | (Đã gỡ 2026-11-03, D-011: ảnh minh họa của ngách cũ; quy tắc cho hình AI sẽ viết theo ngách mới.) | — | — | — |
| **AID-5** | **Ảnh AI trông như ảnh chụp thật về sự kiện hay người thật** | Bất kỳ công cụ ảnh AI | **Phải khai báo** (cảnh trông thật nhưng không xảy ra, SRC-6) | Tích chọn "Có" |

**Nguyên tắc vận hành:** giữ hình ở dạng minh họa rõ ràng, không giả ảnh chụp; trả lời đúng ba câu hỏi của YouTube Studio về người thật, cảnh sự kiện thật và cảnh chân thực chưa từng xảy ra; ghi một câu disclaimer trong mô tả video nói rõ hình minh họa được tái hiện. Văn bản disclaimer cụ thể viết theo ngách được chọn.

---

## 6. Giữ trạng thái quảng cáo

Theo **YouTube Advertiser-Friendly Content Guidelines** (SRC-21, SRC-73), bối cảnh tin tức, giáo dục và tài liệu được tính, nhưng cảnh bạo lực hoặc hiện trường gần như không có ngữ cảnh thì không có thu nhập quảng cáo (SRC-73).

### 6.1 Quy tắc 30 giây đầu
- **Cơ sở (sửa 2026-11-03):** không có nguồn nào nói AI của YouTube chỉ quét 30 giây đầu để phân loại quảng cáo; SRC-21 đánh giá toàn bộ video, tiêu đề và hình thu nhỏ, và nêu mốc 7 giây đầu cho cảnh bạo lực hay máu me. Việc tránh một số từ trong 30 giây đầu là **biện pháp phòng ngừa của ta**, không phải quy tắc của YouTube.
- Danh sách từ cần tránh và từ thay thế, và bộ lọc hình ảnh (LEX, VCR), viết theo ngách được chọn. Các mã LEX-1 đến LEX-5 và VCR-2 của ngách cũ đã được gỡ.
- **VCR-1 (không máu me):** không tạo hình vết thương hở, máu hay biến dạng cơ thể, cho mọi ngách.

---

## 7. Phác đồ Tuân thủ (SAF)

| Mã phác đồ | Tên | Nội dung | Giải quyết |
| :---: | :--- | :--- | :--- |
| **SAF-1** | **Chuyển hóa** | Áp dụng TRF-1, TRF-3, TRF-4 cho mọi kịch bản. | `PRB-6` |
| **SAF-2** | **Tư liệu bên thứ ba** | Chỉ dùng tài nguyên đã được owner duyệt và có giấy phép đã kiểm; cấm BLK-1 đến BLK-3. | `PRB-7` |
| **SAF-3** | **Khai báo nhãn AI** | Áp dụng AID-2, AID-3, AID-5 và disclaimer trong mô tả. | `PRB-8` |
| **SAF-4** | **Giữ quảng cáo** | Áp dụng VCR-1 và các quy tắc từ ngữ, hình ảnh của ngách được chọn. | `PRB-9` |
