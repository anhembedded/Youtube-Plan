# Đề xuất giọng, nhạc và phông chữ — video Aladdin và Hanna Diyab (AMN-16)

| Trường | Giá trị |
| :--- | :--- |
| Phiên bản | 0.1 (2026-12-15) |
| Trạng thái | Owner chọn `Trung`, không nhạc, Be Vietnam Pro ([D-224](../../../../Decisions/D-224_amn16-aladdin-video-voice-trung-no-music-be-vietnam-pro.md)) |
| Nối với | [EPIC-049C](../../../../../Tasks/epics/EPIC-049_derisk-world-tales-vietnamese/incomplete/EPIC-049C_produce-and-measure.md) §1.2, [S1](S1_aladdin-hanna-diyab.md) §3 đến §6 |

Trợ lý không nghe được âm thanh và không có khóa ElevenLabs, nên mọi lựa chọn về âm thanh dưới đây là **đề xuất theo tiền lệ trong repo**, không phải kết quả nghe.

## 1. Giọng
- **Đề xuất:** giọng tiếng Việt `Trung – Soft, Smooth and Narrative` trên ElevenLabs (mô hình v4), giọng chuẩn thử nghiệm của kênh tiếng Việt AMN-8 ([D-172](../../../../Decisions/D-172_amn8-separate-vietnamese-channel-doc-co-vat.md); D-172 liệt kê các video tiếng Việt `VP-006`, `VP-015`, `VP-020` của kênh đó, nhưng tôi chưa kiểm video nào dùng đúng giọng này).
- **Vì sao:** đã có tiền lệ vận hành, gói ElevenLabs Starter đã duyệt ([D-006](../../../../Decisions/D-006_use-elevenlabs-starter-for-pilot.md)), không thêm công cụ hay chi mới.
- **Rủi ro:** D-172 ghi `Trung` mới là baseline thử nghiệm, chưa khóa sau khi nghe thực tế. "Mềm và mượt" có thể quá nhẹ cho nội dung học giả cho người lớn; tránh giọng nghe như truyện thiếu nhi (`R-48`, PB-1).
- **Cách chọn:** owner tạo bản thử của SC-1 đến SC-3 (khoảng 540 ký tự) với `Trung` và một hoặc hai giọng nam trầm hơn trong thư viện giọng tiếng Việt; chọn bằng tai trên điện thoại. Tôi không nêu tên giọng khác vì chưa kiểm được trong thư viện.
- **Chi phí:** cả kịch bản khoảng 1.520 ký tự lời đọc (không tính thẻ nghỉ). Ở Eleven v4, D-006 đo 1 ký tự trừ 1 credit, nên khoảng 1.520 credit cho một lần tạo; mỗi lần tạo lại cộng thêm. Số dư credit hiện tại tôi chưa biết.
- **Tag cho nghỉ:** dùng dấu câu và ngắt dòng; không dùng các tag đã bị loại ở D-006 (`[sighs]` và tương tự). Mô hình giọng tiếng Việt có hiểu thẻ nghỉ nào, tôi chưa kiểm ở tài liệu của công cụ.

## 2. Nhạc
- **Đề xuất:** `BGM-02` (*piano cello history*, take 1; bản lặp 75 giây `BGM-02_piano-cello-history-take1_75s.mp3`, lặp hai lần cho khoảng 140 giây) làm nhạc nền, mức mặc định 18 dB dưới giọng ([D-135](../../../../Decisions/D-135_all-channels-music-and-sfx-standard-levels.md), khoảng cho phép 12 đến 26 dB, [D-138](../../../../Decisions/D-138_all-channels-music-range-12-to-26.md)). Tùy chọn cho câu cuối SC-9: `BGM-12` (hợp âm treo, không giải quyết), hợp với câu hỏi mở.
- **Vì sao:** piano và cello nhẹ, không trống, không lời: hợp giọng học giả cho người lớn, và không có dáng nhạc thiếu nhi. Tất cả đều có sẵn trong [thư viện BGM](../../../../Resources/Audio/BGM/README.md).
- **Điều tôi chưa kiểm:** README thư viện không ghi công cụ tạo nhạc và điều khoản dùng thương mại. Nhạc do owner tạo; **owner xác nhận công cụ và gói đã dùng cho phép đăng video kiếm tiền** trước khi dùng (nhạc là tư liệu bên thứ ba cần duyệt).
- **Phương án thay thế:** không nhạc ở video thử đầu. Lợi: bỏ một rủi ro bản quyền và đổi một biến mỗi lần (video chỉ có giọng). Hại: Short không có nhạc nền có thể nghe trống; D-117 yêu cầu nhạc cho AMN-8, nhưng AMN-16 chưa có quy tắc.
- **Cách chọn:** owner nghe `BGM-02` đến `BGM-05` (bốn bản cùng prompt) với bản thử giọng và chọn một, hoặc chọn không nhạc.

## 3. Phông chữ
- **Đề xuất:** **Be Vietnam Pro**, `Bold` cho dòng mở và câu hỏi cuối, `Regular` cho phụ đề và chú thích niên đại. Chữ trắng trên nền tối.
- **Vì sao:** có sẵn trong repo, giấy phép SIL Open Font License 1.1, vai trò đã ghi là phụ đề và chữ trên video ([Fonts/README](../../../../Resources/Fonts/README.md)); họ không chân đọc rõ trên nền bận; hỗ trợ tiếng Việt.
- **Không dùng:** Source Serif 4 (vai trò hạn chế cho đồ họa nền phẳng) và Cinzel (nhãn của bản tiếng Anh AMN-8).
- **Lưu ý:** `video-doctor` báo `ENV-3`: thiếu `libraqm`, nên chữ tiếng Việt có thể bị dựng khác ở Windows. Cần kiểm trên khung xuất thật (bước 3 của kế hoạch 049C) trước khi duyệt bố cục.

## 4. Việc cần owner
1. Nghe bản thử giọng (SC-1 đến SC-3) và chọn giọng.
2. Nghe `BGM-02` đến `BGM-05` và xác nhận quyền dùng thương mại của nhạc, hoặc chọn không nhạc.
3. Đồng ý Be Vietnam Pro, và quyết về `ENV-3`.
