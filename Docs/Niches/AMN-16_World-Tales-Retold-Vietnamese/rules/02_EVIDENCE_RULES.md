# Tầng 0C — Quy chuẩn Chứng cứ Truyện cổ & Nghiên cứu Văn hóa Meme (`AMN-16`)

- **Mã ngách:** `AMN-16` (`World Tales Retold in Vietnamese`)
- **Ngày ban hành:** 2026-12-16 ([D-237](../../../Decisions/D-237_amn16-narrator-meme-voice-acting-and-sync-validation.md))
- **Tài liệu gốc:** [`00_PROJECT_CONSTITUTION.md`](00_PROJECT_CONSTITUTION.md) · [`../Sources.md`](../Sources.md)

---

## 1. Chứng cứ Truyện cổ, Học thuật & Hình ảnh (`F/I/H/U`)

Mỗi video `AMN-16` phải có `02_SOURCE_DOSSIER.md` (hoặc bảng nguồn được truy vết và lưu kiểm chứng cục bộ vào `Docs/Evidence/` trước `QG-5 PASS`):

1. **Phân cấp `F/I/H/U`:**
   - `[F-n]`: Sự kiện văn bản/lịch sử có chứng cứ trực tiếp (ấn bản `Galland 1806`, ngày `27/5/1709` ghi trong công trình kiểm chứng `Marzolph 2018`, bài báo `JRAS 1910`).
   - `[I-n]`: Nhận định học thuật có quy nguồn ngắn gọn tự nhiên trong lời kể (*"theo nhật ký của Galland"*, *"theo học giả Muhsin Mahdi"*).
   - `[H-n]`: Giả thuyết học thuật chưa ngã ngũ (*ví dụ giả thuyết Paulo Lemos Horta về Aladdin*): **bắt buộc** nêu rõ là giả thuyết ngay trong câu kể.
   - `[U-n]`: Truyền thuyết dân gian / giai thoại chưa kiểm chứng.
2. **Ranh giới lời bình hiện đại vs. dữ kiện cổ:**
   - Lời bình cá nhân của người kể (so sánh xác thực hai lớp, kế toán, đăng xuất, đổi *skin*) **không cần gắn mã `F-n`** vì là góc nhìn bình luận của narrator, **nhưng không được tự ý thêm chi tiết cốt truyện hay con số lịch sử không có trong nguồn `F/I/H/U`**.
   - Quy ước diễn đạt dân gian (như gọi bình da là *"chum"* hay dụng cụ đong là *"cái đấu"*) phải ghi rõ trong mục *Fidelity Notes* của `02_SOURCE_DOSSIER.md` / `05_SCRIPT.md`.
3. **Bản quyền hình ảnh & âm thanh:** Hình AI khai trong mô tả và màn cuối (không overlay trên khung hình); ảnh tư liệu bảo tàng phải lưu giấy phép `CC0`/`Public Domain` trước khi dùng (`D-226`). Tuyệt đối không chèn meme clip hoặc nhạc trend có bản quyền.

---

## 2. Giao thức Nghiên cứu Bắt buộc: Meme & Cultural Relevance Pass (`MF-nn`)

Trước khi khóa `05_SCRIPT.md` và tạo audio `05b_VOICE_PRODUCTION.md`, phải thực hiện và lưu **Nhật ký Nghiên cứu Meme & Văn hóa Gen Z Việt Nam** (`MF-01..MF-nn`) — **hoặc** thành tệp riêng theo mẫu [`Workflow/templates/Meme-Cultural-Research-Log.md`](../Workflow/templates/Meme-Cultural-Research-Log.md) **hoặc** ghi trực tiếp thành mục trong `05_SCRIPT.md §1b` khi chưa mở tầng tiền kỳ riêng — miễn đủ thông tin đối chiếu sau:

1. **Phạm vi khảo sát bắt buộc:** Kiểm tra các nguồn phản ánh đời sống ngôn ngữ Gen Z / giới trẻ Việt Nam tại thời điểm sản xuất: cộng đồng Facebook, nhóm meme, TikTok, Threads, báo chí/chuyên mục đời sống giới trẻ Việt Nam.
2. **Sáu trường bắt buộc cho mỗi mục `MF-nn` được cân nhắc đưa vào kịch bản:**
   - `Nguồn & Liên kết` (tên cộng đồng/kênh/bài viết/từ điển văn hóa mạng + URL truy cập thật).
   - `Thời điểm nghiên cứu` (`YYYY-MM-DD`, đảm bảo không dùng trend đã lỗi thời mà tưởng mới).
   - `Ngữ cảnh sử dụng` (dùng trong tình huống gì ở đời thực/mạng xã hội).
   - `Ý nghĩa & Sắc thái` (hàm ý hài, mỉa mai, tự trào hay cảm thán; có nhạy cảm hay thiếu tôn trọng không).
   - `Đánh giá phù hợp` (khớp tình tiết nào của truyện, hợp khán giả trưởng thành `D-222` không, người nghe phổ thông ngoài Gen Z có hiểu nổi qua ngữ cảnh không).
   - `Quyết định dùng` (`Chọn đưa vào Txxx` / `Loại vì gượng hoặc hết hạn`).
3. **Quy tắc Trung thực Nền tảng (Bắt buộc):**
   - **Nếu không truy cập được một nền tảng** (do yêu cầu đăng nhập Facebook/Threads/TikTok, tường chống bot hoặc giới hạn mạng): **phải ghi rõ nền tảng nào bị chặn ở mục *Giới hạn tiếp cận*** và **tìm nguồn thay thế tiếp cận được** (ví dụ: tổng hợp báo chí/bài phân tích trend trên web mở, hoặc đề nghị Owner rà nhanh từ khóa trên ứng dụng).
   - **Tuyệt đối cấm giả vờ đã lướt nền tảng bị chặn hoặc tự bịa một trend/slang không có nguồn xác thực.**
4. **Không áp đặt quota số lượng:** Không quy định "mỗi video phải có ít nhất `N` meme". Độ tự nhiên, lý do tình huống và hiệu quả gây cười là tiêu chí duy nhất.
