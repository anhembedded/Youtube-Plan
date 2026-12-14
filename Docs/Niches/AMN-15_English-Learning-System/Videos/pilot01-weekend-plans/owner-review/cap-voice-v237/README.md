# Pilot 01 v2.37 · Giọng Cap tự nhiên hơn

Owner chọn các take B sau khi nghe ba cặp A/B (chat 2026-12-14). Các take được tạo qua ElevenLabs MCP với Mark – Natural Conversations, model Eleven v4. MCP không cung cấp tham số stability/similarity trong lệnh tạo speech này.

| Tệp take | Prompt | Vị trí trong bản xem |
| :--- | :--- | :--- |
| [your-usual-B.mp3](your-usual-B.mp3) | `[matter-of-fact] Your usual.` | 01:26,4 và 09:41,0 |
| [end-up-B.mp3](end-up-B.mp3) | `Sorry again about last night. [conversational] So, what did you end up doing?` | 01:27,8 và 09:42,5 |
| [see-you-B.mp3](see-you-B.mp3) | `[casually] See you.` | 12:46,5 |

Dùng [recipe](rebuild_voice.py) với đường dẫn MP4 v2.36 và thư mục xuất làm hai đối số. Recipe dò chính xác take cũ trong bản mix, trừ tín hiệu thoại khớp ở hai kênh để giữ nền, canh đầu lời và cân RMS take mới theo take cũ. AAC được mã hóa lại. Luồng hình sao chép nguyên byte và bảy chương giữ nguyên tên, thời điểm. Đã giải mã toàn bộ MP4 không lỗi. [Mốc và số đo từng cue](voice-mix.json) · [Thông số bản xuất](measurements.json).

Bản v2.37 dài 12:55,5, nằm ngoài Git trong thư mục delivery cục bộ. QG-6 chờ Owner nghe trên điện thoại ở tốc độ thật.
