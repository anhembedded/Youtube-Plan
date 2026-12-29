# AMN-16 — `voice-director` (Điểm vào duy nhất)

> **Quy tắc:** Điểm vào duy nhất cho chỉ đạo diễn xuất giọng đọc, phát âm tiếng Việt, nhãn biểu cảm và kiểm soát đầu ra giọng của `AMN-16`.

- **Chuẩn giọng & diễn xuất:** [03_STYLE_GUIDE.md](03_STYLE_GUIDE.md) · định dạng trình bày `05`/`05b`: [13_RULE_SCRIPT_05_VOICE.md](13_RULE_SCRIPT_05_VOICE.md).
- **Quy tắc riêng tiếng Việt (`AMN-16`):**
  - **Không** chèn phiên âm IPA `"/.../"` trong lời đọc tiếng Việt; mọi từ mượn/tên riêng nước ngoài/từ viết tắt ghi phiên âm đọc Việt (`Paris → Pa-ri`, `CV → xi-vi`, `vest → vét`) và lưu chữ hiển thị chuẩn trong bảng phụ đề `05b §2`.
  - Tiết chế làm mặc định: câu đau thường đọc bình thản; khoảng lặng ghi bằng giây bên ngoài file giọng; **không** dùng nhãn mô tả tiếng động trong phần lời đọc.
  - An toàn nội dung & từ nhạy cảm: rà theo **`YouTube EDSA`** tại [01_EDITORIAL_RULES.md](01_EDITORIAL_RULES.md) + `check_script_safety.py` *(không dùng bảng thay từ né thuật toán cũ `08_RULE_TU_THAY_THE_NHAY_CAM.md`)*.
  - Chốt đúng giọng từng vai bằng bảng nghe thử phân tầng trước khi chạy cả tập; sau khi sửa câu phải liệt kê lại `T-ID` bị đổi và câu kế cận.
