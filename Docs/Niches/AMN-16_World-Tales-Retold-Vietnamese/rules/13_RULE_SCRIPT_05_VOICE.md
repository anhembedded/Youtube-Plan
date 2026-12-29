# Rule trình bày script 05 / voice production

> **Đồng bộ `2026-12-29`:** Điểm vào chính thức `1:1` cho biên kịch `AMN-16` nằm tại [script-writer.md](script-writer.md) (chuẩn thực tế theo *Làm Đĩ* `05_SCRIPT.md`). File này tóm tắt hợp đồng bàn giao giữa `05_SCRIPT.md` và `05b_VOICE_PRODUCTION.md`.

- **Cấu trúc mỗi cảnh:** `## Cảnh NN — <Tên cảnh>` (gồm cả số thập phân như `03.01`, ngăn bằng `---`, phần kết `## Đoạn kết (Epilogue) ... [HÌNH/ÂM — KHÔNG ĐỌC]`) tách sạch **block `[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH <số> s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: ...]`** và **dòng VOICE**.
- **Cú pháp câu thoại chuẩn (thay thế định dạng `VO-001` cũ):**
  - Header: `- **T001 · NGƯỜI DẪN · [ghi chú biên tập tùy chọn] · nghỉ 1,00 s**` (mã phụ hỗ trợ thập phân `T001.01.01` và chữ cái `T248.01a`–`f`).
  - Nội dung đọc: dòng kế tiếp **thụt 2 dấu cách + `> ` (`  > `)** — **bộ tách lời đọc chỉ trích đúng dòng `  > ` ngay dưới `- **T...**`**; tuyệt đối không đọc mã `T-ID`, tên vai, thẻ `[...]`, số giây nghỉ, hay dòng `>` không thụt lề trong Epilogue.
- **Nhịp nghỉ chuyển cảnh:** ghi sau `T-ID` (`0,35–0,45 s` thoại nhanh · `0,45–0,65 s` montage · `0,65–0,85 s` chuyển ý/thoại chậm · `0,85–1,20 s` chuyển nhỏ · `1,20–1,60 s` hook cuối cảnh · `1,60–2,00 s` chuyển chương lớn · `2,00–3,00 s` lặng đau đặc biệt); không cộng dồn nghỉ đầu cảnh riêng, `J/L-cut` nằm trong khoảng nghỉ.
- **Phân vai giọng:** tên vai ghi rõ trong `05_SCRIPT.md` (`NGƯỜI DẪN`, nhân vật truyện…); quyết định **1 giọng kể duy nhất** hay **phân vai đa giọng** được chốt riêng theo từng tập trong `05b_VOICE_PRODUCTION.md` (không tự mở rộng chi phí giọng khi chưa có duyệt).
- **Tách thẻ biên tập vs. diễn xuất TTS:** nhãn `[...]` trong `05_SCRIPT.md` (vd `[CH-9 tả cảnh]`, `[Lời bình]`) là **ghi chú ngữ cảnh/biên tập** — **không** nạp thẳng vào TTS; thẻ diễn cho ElevenLabs nằm riêng tại `05b_VOICE_PRODUCTION.md` theo [voice-director.md](voice-director.md) và [03_STYLE_GUIDE.md](03_STYLE_GUIDE.md) (tiết chế, không chèn SFX mô tả, không chèn IPA `"/.../"` trong lời tiếng Việt).
- **Không copy văn phong:** chỉ dùng lại định dạng, không sao chép giọng văn tác phẩm mẫu sang truyện khác.
- **An toàn nội dung & kiểm mẫu:** rà theo **`YouTube EDSA`** tại [01_EDITORIAL_RULES.md](01_EDITORIAL_RULES.md) + `check_script_safety.py` *(không dùng bảng thay từ né thuật toán cũ `08_RULE_TU_THAY_THE_NHAY_CAM.md`)*; cắt mẫu khoảng **`5` phút đầu (`~1.000` tiếng)** để chủ dự án nghe duyệt trước khi sinh toàn tập.
- **Khóa thời lượng thật:** đo duration giọng thật từng `T-ID`, khóa hình/phụ đề/karaoke/inset theo timing thật; loudness cuối khoảng `−14 LUFS`.
