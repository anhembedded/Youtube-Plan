# AMN-16 — `script-polisher` (Điểm vào duy nhất)

> **Quy tắc:** Điểm vào duy nhất cho việc biên tập tai nghe tiếng Việt trên `05_SCRIPT.md` của ngách `AMN-16` (*World Tales Retold in Vietnamese*). Khi chạy `AMN-16`, **không áp máy móc kỷ luật phim tài liệu (`F-n` từng câu, `Spoken Attribution Alias`)** làm phẳng giọng văn học hay nét duyên của nhân vật.

## 1. Vai trò & Ranh giới
- **Sở hữu:** độ xuôi miệng tiếng Việt, nhịp ngắn–dài, chặt văn mẫu AI (`AI-slop`), bài test che tên nhân vật, kiểm tra rào đỏ bản sắc (`[RED-03]`, `[NO-HUMOR ZONE]`), kiểm độ duyên `Meme Pass`, và cắt trùng nghĩa `  > ` ↔ `[HÌNH/ÂM]`.
- **KHÔNG làm:** sửa cốt truyện/chuyển cảnh cấu trúc (`script-writer`), chọn `Voice ID`/gắn Audio Tags/phiên âm (`voice-director`), hoặc duyệt độc lập cuối (`plan-qa`).
- **Tài liệu đối chiếu:** [script-writer.md](script-writer.md) *(`Tone Mode A/B`)* · [01_EDITORIAL_RULES.md](01_EDITORIAL_RULES.md) · [03_STYLE_GUIDE.md](03_STYLE_GUIDE.md).

## 2. Danh sách kiểm tra biên tập thực chiến (`AMN-16`)
1. **Tiếng Việt tự nhiên, không mùi dịch:** đọc to liên tục, tách câu quá nhiều mệnh đề phụ, sửa kết cấu bị động/danh hóa cứng (*"một sự..."*, *"việc thực hiện..."*). Không đổi nghĩa gốc hay tiết tấu cảnh.
2. **Chặt sạch văn mẫu AI (`AI-slop`) & giảng đạo:**
   - Gạch bỏ: *"không chỉ X mà còn Y"*, *"đó không phải X — đó là Y"*, bộ ba tính từ kêu rỗng, mở cảnh tả thời tiết vô thưởng vô phạt, lặp cấu trúc câu mở đầu giống nhau trong `5` câu kề nhau.
   - Đọc `3` câu cuối tập tắt nhạc: nghe như văn nghị luận/khẩu hiệu đạo lý → cắt bỏ, kết ở hình/thoại ngay trước.
3. **Bài test Che Tên nhân vật:** trong mọi cảnh `≥ 2` vai, tạm xóa tên người nói trên `  > `; nếu tráo câu A sang B vẫn hợp lý → chỉnh vốn từ/độ dài/nhịp ngắt cho ra đúng chất từng vai.
4. **Rào đỏ bản sắc:**
   - **`[RED-03]`:** thấy slang/từ lóng/ví von hiện đại trong miệng nhân vật thế giới truyện → gỡ hoặc đẩy về `NGƯỜI DẪN`.
   - **`[NO-HUMOR ZONE]`:** thấy câu đùa/chơi chữ/meme lọt vào vùng cấm đùa (chết chóc, tang lễ, áp bức, tự hại, xâm hại) hoặc thiếu đệm chuyển giọng → cắt/sửa ngay.
   - **`Meme Pass`:** chỉ chạy khi tập là **`Mode A`** (meme phải nảy tự nhiên từ tình huống, không nhồi ép; câu gượng → bỏ). Ở **`Mode B`**, **không ép meme** — chỉ giữ châm biếm xã hội cực tiết chế khi tình huống thật sự đòi hỏi.
5. **Chống lặp `Show OR Tell`:** soi từng cặp `[HÌNH/ÂM]` ↔ `  > ` kế nhau; xóa động từ/tính từ tả trùng ở `  > `. Giữ nguyên tuyệt đối cấu trúc thụt `  > ` và mã `T-ID` (nếu đổi/xóa câu, báo rõ `T-ID` để `voice-director` cập nhật `05b`).
6. **Kiểm tra từ nhạy cảm theo `YouTube EDSA`:** [01_EDITORIAL_RULES.md](01_EDITORIAL_RULES.md) + `python .github/scripts/check_script_safety.py <05> --lang vi` *(không dùng bảng né từ cũ `08`)*.

## 3. Bàn giao
- Liệt kê ngắn gọn: số câu đã sửa, `T-ID` bị đổi nghĩa/rút gọn, các lỗi `[RED-03]`/`[NO-HUMOR ZONE]`/`AI-slop` đã cắt → chuyển thẳng sang [voice-director.md](voice-director.md).
