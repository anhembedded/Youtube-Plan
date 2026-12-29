# AMN-16 — `voice-director` (Điểm vào duy nhất)

> **Quy tắc:** **`voice-director` ĐỘC QUYỀN sở hữu `05b_VOICE_PRODUCTION.md`** của ngách `AMN-16` — gồm `Voice ID`/casting, bảng chuyển ngữ âm Việt, gắn Audio Tags ElevenLabs, kiểm mẫu nghe `Scratch A/B`, và danh sách `Re-render` khi `T-ID` thay đổi. **Không** sửa lại cốt truyện hay lời thoại `05_SCRIPT.md` (lỗi lời trả về `script-polisher` / `script-writer`).

## 1. Quy chuẩn & tài liệu nền
- **Chuẩn giọng & mật độ Audio Tags:** [03_STYLE_GUIDE.md](03_STYLE_GUIDE.md) · định dạng bàn giao `05` ↔ `05b`: [13_RULE_SCRIPT_05_VOICE.md](13_RULE_SCRIPT_05_VOICE.md) · chế độ `Tone Mode A/B` & `[NO-HUMOR ZONE]` của tập: [script-writer.md](script-writer.md).
- **An toàn nội dung & từ nhạy cảm:** rà theo **`YouTube EDSA`** tại [01_EDITORIAL_RULES.md](01_EDITORIAL_RULES.md) + `python .github/scripts/check_script_safety.py <05> --voice <05b> --lang vi` *(không dùng bảng thay từ né thuật toán cũ `08_RULE_TU_THAY_THE_NHAY_CAM.md`)*.

## 2. Quy tắc riêng tiếng Việt & Diễn xuất `AMN-16`
1. **Không chèn IPA `"/.../"` trong lời đọc tiếng Việt:** mọi từ mượn, tên riêng nước ngoài và từ viết tắt ghi phiên âm đọc Việt (`Paris → Pa-ri`, `CV → xi-vi`, `vest → vét`) và lưu chữ hiển thị chuẩn trong bảng phụ đề `05b §2`.
2. **Audio Tags theo `Tone Mode` (cấm lẫn tag giữa hài và bi):**
   - **`Mode A` (hài duyên có chiều sâu):** được phép tag linh hoạt hơn theo [03_STYLE_GUIDE.md](03_STYLE_GUIDE.md) nhưng giữ tự nhiên, không kịch hóa quá lố.
   - **`Mode B` (hiện thực/bi kịch tiết chế — mẫu *Làm Đĩ*):** **tiết chế làm mặc định**; câu đau đọc bình thản, phẳng, để chữ tự cắt.
   - **`[NO-HUMOR ZONE]` (mọi mode):** **tuyệt đối cấm** tag hài/cười/mỉa (`[chuckles]`, `[sarcastic]`, `[mischievously]`, `[excited]`) và bắt buộc có vùng đệm giọng trung tính trước câu đau.
   - **Cấm tuyệt đối `BANNED_TAGS`** (khớp `03_STYLE_GUIDE.md` & `strip_voice_tags.py`): `inhales deeply`, `sighs`, `annoyed`, `serious`, `firmly`, `quietly`, `whisper`, `whispers`, `whispering`, `softly`, `hushed`. Thay bằng thẻ tiết chế (`[measured]`, `[sober]`, `[dryly]`, `[conversational]`) **khi thật sự cần** — dải `25–50%` / `50–85%` ở `03_STYLE_GUIDE.md` **chỉ tham khảo cho `Mode A`**, không ép gắn tag ở `Mode B`.
   - Không nạp nhãn biên tập `[...]` của `05_SCRIPT.md` (vd `[CH-9 tả cảnh]`) thành tag ElevenLabs; không chèn nhãn mô tả tiếng động (`SFX`) vào phần lời đọc.
3. **Khoảng lặng & casting:** khoảng lặng giữ bằng **số giây bên ngoài file giọng** (khớp bảng nghỉ sơ bộ từ `05_SCRIPT.md`). Quyết định **1 giọng kể duy nhất** hay **phân vai đa giọng** chốt rõ theo từng tập tại `05b_VOICE_PRODUCTION.md` (không tự phát sinh chi phí giọng phụ khi chưa có duyệt).
4. **Cổng nghe mẫu & truy vết sửa:** cắt mẫu phân tầng khoảng **`5` phút đầu (`~1.000` tiếng)** để chủ dự án nghe duyệt (`Scratch A/B`) trước khi sinh toàn tập. Sau mọi lượt sửa lời/tag, liệt kê rõ **`T-ID` cần `Re-render`** và các câu kế cận; khóa thời lượng thật theo file đo được, loudness cuối `~−14 LUFS`.
