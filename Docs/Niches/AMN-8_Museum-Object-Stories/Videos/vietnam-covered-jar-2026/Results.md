**Status:** Draft

# Kết quả — Video thử 03 của AMN-8 (Hũ gốm Việt Nam có nắp mua ở chợ trời Bangkok 1950)

| Field | Value |
| :--- | :--- |
| Hiện vật | [Cleveland 1998.285](https://clevelandart.org/art/1998.285) (`1998.285`, `.a`, `.b`), số 2 của [S-1](../../Research/S1_object-shortlist.md); owner chọn (2026-11-10) |
| Vì sao làm | Đưa mạch hiện vật Việt Nam (`DS-2`, `DS-10`) trở lại theo quy tắc đa dạng (`R-16`: tượng Champa → bình phong Nhật → gốm Việt), tiếp tục đo giờ làm (`KPI-7`) và kiểm chứng câu mở dạng truy xuất nguồn gốc |
| Ai điền | Owner báo số phút sau mỗi khâu của mình; trợ lý ghi ngay. Thời gian máy chạy trợ lý ghi riêng, không tính vào giờ owner |
| Next step | Owner xem bản `v2` ([final/amn8-03-vietnam-covered-jar-v2.mp4](final/amn8-03-vietnam-covered-jar-v2.mp4), bản `v1` vẫn giữ nguyên) trên điện thoại (nghe `AU-6..AU-8`, kiểm che chữ trên app `PB-19`), mở [Publish-Pack.md](Publish-Pack.md) để đăng lên YouTube Shorts & Facebook Reels (`D-046`), rồi báo số phút vào bảng §1 |

Chỉ ghi số đo thật; ước tính ghi rõ là ước tính.

## 1. Giờ làm từng khâu của owner (KPI-7, R-18)
| Khâu | Ngày | Phút | Ghi chú |
| :--- | :--- | :--- | :--- |
| Chọn hiện vật | 2026-11-10 | Không đo | Owner chọn #2 (`1998.285`) trong chat sau khi kiểm tra kho hiện vật Việt Nam |
| Đọc và duyệt kịch bản | 2026-11-10 | Chờ owner báo | Owner duyệt bản 0.2 + Phương án 1 AI disclosure |
| Tạo giọng (ElevenLabs) | 2026-11-10 | Chờ owner báo | Đã xuất `clips/VA-03_voice.mp3` (99,16 s, 1.603.510 B) |
| Xem bản dựng, góp ý | | | |
| Đăng ba nền tảng | | | |
| **Tổng** | | | |

## 2. Thời gian máy chạy và chi phí
| Khâu | Phút | Ghi chú |
| :--- | :--- | :--- |
| Tìm nguồn, lập Brief, viết S-3 và tự kiểm 2 lăng kính | — | Trợ lý thực hiện từ dữ liệu bảo tàng CC0 (`SRC-284`..`SRC-289`) |
| Dựng và xuất bản cuối | ~6 (máy chạy) | Đã xuất `final/amn8-03-vietnam-covered-jar-v1.mp4` (31,73 MiB, 1080×1920, BT.709, 30 fps, `-14.6 LUFS`, True Peak `-4.2 dBFS`, `33` lượt SFX gồm `SFX-06`, `c2pa = 0`) + `Publish-Pack.md` |
| Credit ElevenLabs | 1.425 ký tự (233 từ) | Số ký tự đầu vào thực tế tại §4 của `S3_facts-and-script.md` |

## 2a. Khác video 01 và 02 ở hình và tiếng (để đọc số liệu cho đúng)
Video 03 là hiện vật Việt Nam thứ hai (sau tượng Đồng Dương của Video 01), nhưng khác hẳn hai video trước ở:
- **Loại vật & Chất liệu:** Hũ gốm men hoa lam (1500s–1600s) có ba góc ảnh CC0 riêng (`1998.285`, `1998.285.a`, `1998.285.b`), kết hợp đối chiếu trực quan bằng ảnh bảo tàng thật cùng thời kỳ: bình sứ hoa lam nhà Minh `1917.13` (`VA-12`), bình gốm Chu Đậu thế kỷ 15 (`VA-13`), đĩa gốm tàu đắm Cù Lao Chàm (`VA-14`) và ảnh tư liệu phố Bangkok năm 1948 (`VA-15`), không phải tượng đá đơn (Video 01) hay bình phong đại cảnh (Video 02).
- **Kiểu câu mở (`PB-3`):** Mở đầu bằng nghịch lý nguồn gốc (*"acquired at a Bangkok flea market by 1950"* $\rightarrow$ trông như gốm Trung Quốc nhưng là gốm Việt Nam).
- **Khung hình 0–2s (`AX-1`):** Áp dụng ngay bài học `SRC-272` từ Video 02 — dùng khung trung-cận tràn 100% khung dọc 9:16 ngay từ giây 0.0s.

## 2b. Kiểm bản dựng
Theo quy trình kiểm bản dựng độc lập của dự án (`D-041`: mọi vòng kiểm của trợ lý — kể cả phiên tách ngữ cảnh theo yêu cầu của owner — đều là tự kiểm/tiền kiểm, chưa thay thế vòng owner xem trên điện thoại):

| Phiên bản | SHA-256 (12) | Ngày | Kết luận | Chặn / Cần sửa / Nhỏ | Tóm tắt & lớp sửa |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `v1` ([`amn8-03-vietnam-covered-jar-v1.mp4`](final/amn8-03-vietnam-covered-jar-v1.mp4)) | `7a670e97ada7` | 2026-11-11 | Cần sửa rồi kiểm lại | `0 / 5 / 4` | Kiểm bởi phiên độc lập `9d07a8fa-7d15-4fc7-a220-60b5b727036c`. **Cần sửa (5):** (1) thẻ kết chữ `< 40 px` (`27–32 px`); (2) `pad_studio()` kéo sọc dọc ở đáy `VA-13` (nhẹ ở `VA-12`, `VA-04`); (3) `SC-9` spotlight `FOOT_BOX` giữ tối thân gốm 50% ngay lúc nói *"and the brushwork"*; (4) `SC-6` tương phản nhãn bản đồ nền `< 4.5:1` (`2.39–2.89:1`, `Hue` không sáng); (5) `4` đoạn phụ đề `< 0.8 s` (`0.30–0.55 s`: 3 cue SRT + 1 tự tách ở `68.90 s`). **Nhỏ (4):** đồng bộ nhịp lia `SC-2`, `Hoi An` sáng trễ vào crossfade `SC-6`, hẹp dáng 2 bình `SC-7`, `8` dòng SRT `> 42` ký tự + chữ `'HIGH'` (`26 px`) + chú thích `SC-5` sát phụ đề. |
| `v2` ([`amn8-03-vietnam-covered-jar-v2.mp4`](final/amn8-03-vietnam-covered-jar-v2.mp4)) | `2795ff83d7eb` | 2026-11-11 | Sẵn sàng cho owner kiểm trên điện thoại | `0 / 0 / 0` | Kiểm lại (đối chiếu `v1 → v2`) bởi phiên độc lập `9d07a8fa-7d15-4fc7-a220-60b5b727036c`. Đã sửa sạch cả 5 lỗi cần sửa và 4 lỗi nhỏ (`31,0 MiB`, `103,70 s`, `-14,6 LUFS`, True peak `-4,0 dBFS`, `long=none`, `short=none`, tương phản bản đồ `6,46–13,44:1`, thẻ kết `40–54 px`, `orient 8/8`). Bản `v1` vẫn giữ nguyên tại `final/`. |

## 3. Số liệu sau 7 ngày (KPI-1 đến KPI-4)
`TODO → De-risk / Implement phase: sau khi đăng.`

## 3a. Giữ người xem theo từng cảnh (đọc cùng ngày với §3)
Ranh giới từng cảnh đo từ `clips/VA-09_subtitles.srt` (tổng thời lượng `103,70 s`):

| Cảnh | % còn xem ở đầu cảnh | % còn xem ở cuối cảnh | Ghi chú |
| :--- | :--- | :--- | :--- |
| SC-1 (`0.0–13.9 s`) | | | Hook chợ trời Bangkok & đặt vấn đề gốm Trung Quốc/Việt Nam |
| SC-2 (`13.9–24.5 s`) | | | Cổ đất mộc & chân đế tô nâu sắt |
| SC-3 (`24.5–35.2 s`) | | | Chim phượng hoàng lam cô-ban & nắp gỗ tiện |
| SC-4 (`35.2–45.1 s`) | | | Thước đo 23 cm × 21,8 cm & niên đại |
| SC-5 (`45.1–58.7 s`) | | | Lệnh hạn chế hải vận nhà Minh & Đồng bằng sông Hồng |
| SC-6 (`58.7–69.9 s`) | | | Bản đồ 4 điểm khảo cổ (Thái Lan, Java, Nhật Bản, Hội An) |
| SC-7 (`69.9–79.4 s`) | | | V&A: nhầm lẫn thương mại như đồ Trung Quốc |
| SC-8 (`79.4–88.9 s`) | | | Dòng thời gian Provenance (Việt Nam → Bangkok → Cleveland) |
| SC-9 (`88.9–103.8 s`) | | | Câu kết & thẻ hiện vật 4 giây cuối |

## 4. Biến gây nhiễu
- **Biến khác với Video 02 (đã biết trước khi đăng):**
  - **Dạng hook & nội dung:** Truy xuất nguồn gốc chợ trời Bangkok 1950 (hiện vật gốm Việt Nam `1998.285`, mở khung trung-cận 200% tràn 9:16), thay vì zoom tìm người trong bình phong Nhật `1960.193`.
  - **Thời lượng & nhịp dựng:** `103,70 s` (so với `121,7 s`), `7` hard cuts; bổ sung ảnh bảo tàng thật đối chứng (`VA-12..VA-15`, `D-047`) và bản đồ 4 ô (`VA-06`); `33` lượt SFX gồm `SFX-06_ceramic-resonance.mp3` (so với `24` lượt).
  - **Nền tảng đăng (`D-046`):** Bản tiếng Anh chỉ đăng **YouTube Shorts** và **Facebook Reels** (bỏ TikTok).
- **Sau khi đăng (`TODO`):** Ghi thêm ngày giờ đăng (giờ Việt Nam), link từng nền tảng, tuổi tài khoản, thứ tự trong loạt, và mọi cảnh báo kiểm duyệt/bản quyền nếu có.

