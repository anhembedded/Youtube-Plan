**Status:** Draft

# Kết quả (Bản tiếng Việt — TikTok) — Video 05 `AMN-8`: Một cái hầm ở Đức Phổ

| Field | Value |
| :--- | :--- |
| Kịch bản | [S2_script_vi.md](S2_script_vi.md) (bản 0.10, owner duyệt bản 0.9 sau khi đọc to, 2026-11-11); giọng [`clips/VA-10_voice_vi.mp3`](clips/VA-10_voice_vi.mp3) |
| Nền tảng áp dụng | **TikTok** (tách hoàn toàn khỏi số đo YouTube Shorts và Facebook Reels của bản tiếng Anh, `D-046`, `D-048`) |
| Ai điền | Owner báo số phút thực tế cho phần tiếng Việt (KPI-7); trợ lý ghi thời gian máy chạy riêng |
| Next step | Owner xem [bản cuối tiếng Việt v2](final/amn8-05-duc-pho-tunnel-vi-v2.mp4) (`1b38020fd70b`) trên điện thoại; rồi đăng TikTok theo [Publish-Pack_vi.md](Publish-Pack_vi.md) |

---

## 1. Giờ biên của owner cho bản tiếng Việt (KPI-7, R-18, D-048)
| Khâu | Ngày | Phút | Ghi chú |
| :--- | :--- | :--- | :--- |
| Đọc to và duyệt kịch bản tiếng Việt | 2026-11-11 | Chờ owner báo | Owner: *"đọc xong rồi, duyệt"*; số phút chưa báo |
| Tạo giọng tiếng Việt (ElevenLabs) | 2026-11-11 | Chờ owner báo | File `clips/VA-10_voice_vi.mp3`: 80,51 s, 44,1 kHz mono, mang chữ ký `c2pa` gốc (đo: 3 lần xuất hiện), đã xóa khi xuất `.mp4` (`c2pa` = 0) |
| Xem bản dựng trên điện thoại | | | |
| Đăng TikTok | | | |
| **Tổng** | | | |

## 2. Thời gian máy chạy và chi phí
| Khâu | Phút | Ghi chú |
| :--- | :--- | :--- |
| Phụ đề từ giọng, chữ tiếng Việt trong `segments.py` (`VI=1`), dựng bản cuối tiếng Việt, kiểm bản dựng | khoảng 25 | Máy chạy, ước tính theo thời gian lệnh; dựng bản cuối khoảng 10 phút; bản cuối 85,07 s, 28,4 MiB (đo) |

## 2b. Kiểm bản dựng
Tự kiểm của trợ lý bằng bộ kiểm bản dựng (D-041: không có người kiểm độc lập; chưa thay vòng owner xem trên điện thoại). Trợ lý không nghe được giọng.

| Phiên bản | SHA-256 (12) | Ngày | Kết luận | Chặn / Cần sửa / Nhỏ | Tóm tắt |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `v2` ([`amn8-05-duc-pho-tunnel-vi-v2.mp4`](final/amn8-05-duc-pho-tunnel-vi-v2.mp4)) | `1b38020fd70b` | 2026-11-11 | Sẵn sàng cho owner kiểm trên điện thoại | `0 / 0 / 4` | Đo: 85,07 s, 28,3 MiB, 1080 × 1920, BT.709, −15,0 LUFS, đỉnh thật −4,1 dBTP, không C2PA, không khung đen; `segments.py check` đã chạy (cả hai ngôn ngữ), đạt; đã xem cả ba tờ ảnh theo câu phụ đề của `v1` (cùng hình): chữ tiếng Việt đủ dấu, không tràn, không đè mặt. `v2` cùng hình, giọng và phụ đề với `v1`, chỉ thêm tiếng động theo `CH-11` (12 sự kiện thay cho 7, gồm `SFX-07` `linger` ở 4 giây cuối, quy tắc owner 2026-11-11); `v1` đã bỏ khỏi `final/`. **Nhỏ (4):** (1) giọng nghỉ khoảng 1,3 giây giữa các câu (bảy chỗ dừng ≥ 0,8 s), đúng giọng AI, nghe thử trên điện thoại; (2) một cue 0,65 s ("Ai đã đào nó?") và một cue 20,1 ký tự mỗi giây, hơi vượt 17 ký tự mỗi giây của chuẩn phụ đề Việt (SRC-298) vì giọng đọc nhanh; (3) hai chỗ giữ hình 1,6 s ở cận cảnh khi giọng nghỉ; (4) dòng phụ đề nguồn dài trên 42 ký tự, chữ đã tách lại khi in. **Chưa kiểm được:** cách giọng đọc "Củ Chi", "Đức Phổ", ngữ điệu, độ to của tiếng động so với giọng trên loa điện thoại, và chữ dưới lớp giao diện TikTok. |

## 3. Số liệu sau 7 ngày (KPI-1 đến KPI-4)
TODO → De-risk phase: ghi theo quy trình đọc số liệu kênh sau 7 ngày đăng; số TikTok tách riêng.

## 4. Biến gây nhiễu
TODO → De-risk phase: ghi khi có bản đăng: giờ đăng, tài khoản TikTok mới hay cũ, câu mời bình luận tinh tế (D-054), chủ đề chiến tranh.
