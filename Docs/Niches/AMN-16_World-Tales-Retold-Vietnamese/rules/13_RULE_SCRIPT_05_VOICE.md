# Rule trình bày script 05 / voice production

> **Đồng bộ `2026-12-29`:** Điểm vào chính thức `1:1` cho biên kịch `AMN-16` nằm tại [script-writer.md](script-writer.md) (chuẩn thực tế theo *Làm Đĩ* `05_SCRIPT.md`). File này tóm tắt hợp đồng bàn giao giữa `05_SCRIPT.md` và `05b_VOICE_PRODUCTION.md`.

- **Cấu trúc mỗi cảnh:** `## Cảnh NN — <Tên cảnh>` tách sạch **block `[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH <số> s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: ...]`** (tuyệt đối không đọc) và **dòng VOICE**.
- **Cú pháp câu thoại chuẩn (thay thế định dạng `VO-001` cũ):**
  - Header: `- **T001 · NGƯỜI DẪN · [Bình thản, nhìn thẳng] · nghỉ 1,00 s**`
  - Nội dung đọc: dòng kế tiếp bắt đầu bằng blockquote `> ...` — **parser voice chỉ trích đúng dòng `>`**; không đọc mã `T-ID`, tên vai, thẻ `[...]` hay số giây nghỉ.
- **Nhịp nghỉ chuyển cảnh:** ghi sau `T-ID` (`0,35–0,45 s` thoại nhanh · `0,45–0,65 s` montage · `0,65–0,85 s` chuyển ý/thoại chậm · `0,85–1,20 s` chuyển nhỏ · `1,20–1,60 s` hook cuối cảnh · `1,60–2,00 s` chuyển chương lớn · `2,00–3,00 s` lặng đau đặc biệt); không cộng dồn nghỉ đầu cảnh riêng, `J/L-cut` nằm trong khoảng nghỉ.
- **Phân vai giọng:** tên vai ghi rõ trong `05_SCRIPT.md` (`NGƯỜI DẪN`, nhân vật truyện…); quyết định **1 giọng kể duy nhất** hay **phân vai đa giọng** được chốt riêng theo từng tập trong `05b_VOICE_PRODUCTION.md` (không tự mở rộng chi phí giọng khi chưa có duyệt).
- **Diễn xuất & thẻ đọc:** thẻ diễn trong `[...]` đi vào hướng dẫn TTS/ElevenLabs theo [voice-director.md](voice-director.md) (tiết chế, không chèn SFX mô tả, không chèn IPA `"/.../"` trong lời tiếng Việt, không phẳng gây ngủ).
- **Không copy văn phong:** chỉ dùng lại format, không sao chép giọng văn tác phẩm mẫu sang truyện khác.
- **Quét nhạy cảm & kiểm mẫu:** tra mục cần dùng trong [08_RULE_TU_THAY_THE_NHAY_CAM.md](08_RULE_TU_THAY_THE_NHAY_CAM.md) trước khi sinh giọng; cắt mẫu khoảng **`5` phút đầu (`~1.000` tiếng)** để chủ dự án nghe duyệt trước khi sinh toàn tập.
- **Khóa thời lượng thật:** đo duration giọng thật từng `T-ID`, khóa hình/phụ đề/karaoke/inset theo timing thật; loudness cuối khoảng `−14 LUFS`.
