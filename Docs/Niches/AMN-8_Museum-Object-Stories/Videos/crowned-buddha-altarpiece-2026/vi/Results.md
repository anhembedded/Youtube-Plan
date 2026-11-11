**Status:** Draft

# Kết quả — bản tiếng Việt (TikTok) — Video thử 06 của AMN-8 ("Khám thờ Đức Phật đội vương miện", `1942.149`)

| Field | Value |
| :--- | :--- |
| Hiện vật chính | *Altarpiece with Buddha Enthroned*, The Cleveland Museum of Art, mã `1942.149` ([`SRC-322`](../../../Sources.md)) |
| Kịch bản | [S2_script_vi.md](S2_script_vi.md) (bản 0.4.3, approved bởi owner: *"ok duyetej script"*, `D-053`, `D-055`, `D-061`, `D-062`) |
| Kênh đăng | TikTok (`D-048`, tách riêng số đo khỏi bản tiếng Anh) |
| Giọng đọc | AI Voice (`D-048`, `Q-019`), phối BGM-02 tại -28 dB (`D-065`, `CH-11`) và chuông xoay Mật tông `SFX-08` |
| Ai điền | Owner báo số phút sau mỗi khâu của mình (KPI-7, R-18); trợ lý ghi ngay. Thời gian máy chạy trợ lý ghi riêng |
| Next step | Owner xem bản dựng trên điện thoại (nghe loa ngoài, kiểm phát âm tên riêng và vùng an toàn UI TikTok), rồi duyệt đăng |

---

## 1. Giờ làm từng khâu của owner (`KPI-7`, `R-18`, `D-048`)
| Khâu | Ngày | Phút | Ghi chú |
| :--- | :--- | :--- | :--- |
| Duyệt mở đề tài `VN-08` (`1942.149`) | 2026-11-11 | Không đo | Owner xem ảnh xem trước và duyệt (`"OK, duyệt"`, `D-057`) |
| Đọc to và duyệt kịch bản tiếng Việt (bản 0.4.3) | 2026-11-11 | Chờ owner báo | Duyệt trực tiếp qua chat (`D-061`, `D-062`) |
| Tạo giọng AI & tinh chỉnh âm thanh | 2026-11-11 | Máy chạy | Voice AI + chuông xoay `SFX-08` + BGM-02 |
| Xem bản dựng trên điện thoại | | | Chờ owner xem bản `01612a462b1b` |
| Đăng TikTok | | | |
| **Tổng** | | | |

---

## 2. Thời gian máy chạy và chi phí
| Khâu | Phút | Ghi chú |
| :--- | :--- | :--- |
| Tải ảnh CC0 (`VA-01`, `VA-04`, `VA-06`, `VA-03`) | 2 | Đầy đủ metadata và CC0 license |
| Render bản dựng video tiếng Việt (`build.py`) | 3,5 | Render 8 segments, ghép audio & subtitles |

---

## 2b. Kiểm bản dựng (Video Cut Review)
Kiểm tra độc lập bởi Independent Video Cut Reviewer theo rubric `.agents/skills/review-video/references/rubric.md` (8 chiều TE, VI, AU, CO, IM, MO, TX, ST, RE, PO) và bảng kiểm hiệu ứng thị giác [`CH-15`](../../../Channel/Visual-Effects-Checklist.md). Đã xem toàn bộ 6 tờ ảnh tiếp xúc (`sheet_01.png`..`sheet_06.png`, 71 khung), 5 tờ storyboard (`storyboard_01.png`..`storyboard_05.png`, 51 ô tương ứng 51 câu thoại), và trích xuất kiểm tra khung hình độ phân giải cao tại các điểm chuyển tiếp. Lệnh `segments.py check` xác nhận 8/8 bài kiểm đạt, 0 vi phạm vùng mặt thiêng liêng (`CS-007`).

| Phiên bản | SHA-256 (12) | Ngày | Kết luận | Chặn / Cần sửa / Nhỏ | Tóm tắt |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `vi/build` ([`build-manifest_vi.json`](build-manifest_vi.json)) | `8e3ca87e2ce8` | 2026-11-11 | Cập nhật bản mới | `0 / 0 / 1` | Bản dựng đầu trước khi hoàn thiện chuỗi cao trào 3 nhịp SC-8. |
| `vi/build` ([`build-manifest_vi.json`](build-manifest_vi.json)) | `01612a462b1b` | 2026-11-11 | **SẴN SÀNG CHO OWNER KIỂM TRÊN ĐIỆN THOẠI** | `0 / 0 / 1` | **Đạt toàn bộ tiêu chuẩn kỹ thuật & hiệu ứng thị giác:**<br>• Kỹ thuật: 119.53 s, 46.2 MiB (< 50 MiB, `D-028`), 1080×1920 (9:16), 30 fps CFR h264 High yuv420p, BT.709 limited range, AAC-LC 48 kHz stereo, fast-start, 0 C2PA (`D-033`).<br>• Âm thanh: -14.9 LUFS (`AU-1`), True peak -4.3 dBTP (`AU-2`), BGM-02 tại -28 dB dưới giọng đọc (`CH-11`), chuông xoay thiền Mật tông `SFX-08` + tiếng gõ thước `SFX-04` + chime rọi sáng `SFX-02` + thẻ `SFX-05` + linger `SFX-07` cân bằng, 0 khoảng lặng bất thường (`AU-4`), tiếng mở đầu ngay 0.00 s (`AU-5`).<br>• Hiệu ứng thị giác & Chống chết hình (`CH-15`):<br>  - SC-3: Thước đo tỷ lệ HUD calipers `FX-04` (`26.8 CM / 10.5 IN`) nổi bật, camera lùi nhẹ.<br>  - SC-4: Tiêu điểm rọi sáng `FX-03` với vignette mờ dịu tập trung vào đôi bàn tay thiền định nâng nụ sen.<br>  - SC-7: Bản đồ địa lý động `FX-08` quét hành trình Nam Bộ / Biên Hòa ⇄ Angkor.<br>  - SC-8: Chuỗi cao trào 3 nhịp hoàn chỉnh: Ken Burns thăng hoa (`FX-01`, 93–103s) $\to$ Thẻ câu hỏi cao trào tương tác `FX-09` kính mờ viền vàng (~103–108.5s) $\to$ Thẻ nhận diện kênh `FX-07` kèm camera thở (`108.5–115.5s`) $\to$ Thẻ nguồn bảo tàng hai lớp `FX-10` giữ tĩnh 4,0s cuối (`115.5–119.5s`). Triệt tiêu 100% hiện tượng chết hình.<br>• Vùng thiêng bảo vệ (`CS-007`, `D-057`): Hộp bảo vệ diện mạo và vương miện (1060, 1530, 1420, 1960) đạt tuyệt đối 0 va chạm chữ/đồ họa (`segments.py check` 8/8 passed).<br>• Phụ đề: Phông Be Vietnam Pro, không câu nào vượt 2 dòng (`TX-2`), căn chỉnh hài hòa.<br>• Nhỏ (1): Vài cue ngắn đọc nhanh 34–41 cps theo nhịp tự nhiên của giọng AI (`TX-1`).<br>• Chưa kiểm được (chờ owner kiểm điện thoại): Nghe loa ngoài (`AU-8`), ngữ điệu tên riêng (`AU-7`), và kiểm vùng che giao diện TikTok (`TX-7`). |

---

## 3. Số liệu sau 7 ngày (`KPI-1` đến `KPI-4`)
`TODO → De-risk phase: ghi theo quy trình đọc số liệu kênh sau 7 ngày đăng (read-channel-results).`

---

## 4. Biến gây nhiễu
`TODO → De-risk phase: ghi khi đăng (giờ đăng, phong cách câu mở, câu hỏi tương tác Báo thân CH-12/D-061, lời hứa kênh D-062).`
