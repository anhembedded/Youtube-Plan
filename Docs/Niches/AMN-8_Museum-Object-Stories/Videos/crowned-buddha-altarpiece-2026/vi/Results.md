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
| Xem bản dựng trên điện thoại | 2026-11-13 | Chưa báo | Owner báo đã xem bản `59421b726abc` (chat) |
| Đăng TikTok | 2026-11-13 | Chưa báo | Owner báo đã đăng (chat); link chưa báo; giờ đăng không ghi theo ý owner |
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
| `vi/build` (`build-manifest_vi.json` (bản kê cũ, nay chỉ còn trong lịch sử Git, D-083)) | `8e3ca87e2ce8` | 2026-11-11 | Cập nhật bản mới | `0 / 0 / 1` | Bản dựng đầu trước khi hoàn thiện chuỗi cao trào 3 nhịp SC-8. |
| `vi/build` (`build-manifest_vi.json` (bản kê cũ, nay chỉ còn trong lịch sử Git, D-083)) | `01612a462b1b` | 2026-11-11 | Cập nhật bản mới | `0 / 0 / 1` | Bản dựng thêm HUD calipers, spotlight, bản đồ và cao trào 3 nhịp SC-8; owner kiểm và chỉ ra 5 điểm cần hoàn thiện. |
| `vi/build` (`build-manifest_vi.json` (bản kê cũ, nay chỉ còn trong lịch sử Git, D-083)) | `0761ca92ae02` | 2026-11-11 | Cập nhật bản mới | `0 / 0 / 0` | Bản dựng hoàn thiện 5 góp ý đầu của owner; owner kiểm tra sâu và chỉ ra lỗi thước đo chưa chạm đỉnh (220 vs 320), chữ bị tràn, dao động lên xuống ở SC-2 và che mặt/thân tượng. |
| `vi/build` (`build-manifest_vi.json` (bản kê cũ, nay chỉ còn trong lịch sử Git, D-083)) | `4186c9f4c529` | 2026-11-11 | QA phát hiện lỗi chặn | `1 / 1 / 0` | Bản dựng sơ bộ sau góp ý; kiểm toán độc lập phát hiện thẻ Mathura tại y=130..240 đè 20px lên đỉnh hào quang thiêng (DEF-01 lỗi chặn) và camera Mathura đảo chiều trục dọc (DEF-02 lỗi cao). |
| `vi/build` (`build-manifest_vi.json` (bản kê cũ, nay chỉ còn trong lịch sử Git, D-083)) | `5b8246ca1dc5` | 2026-11-11 | Đạt chuẩn QA | `0 / 0 / 0` | Bản dựng khắc phục triệt để lỗi thẻ nhãn Mathura y=90..200 (clearance >65px) và camera đơn điệu; owner đề xuất kéo dài thời lượng bản đồ từ 1:19 đến 1:24. |
| `vi/build` (`build-manifest_vi.json` (bản kê cũ, nay chỉ còn trong lịch sử Git, D-083)) | `23891195035a` | 2026-11-11 | Đạt chuẩn QA | `0 / 0 / 0` | Bản dựng kéo dài bản đồ 5,5s; owner phản hồi chữ trong thẻ timeline SC-6 còn nhỏ trên điện thoại. |
| `vi/build` (`build-manifest_vi.json` (bản kê cũ, nay chỉ còn trong lịch sử Git, D-083)) | `e2d6d50dd29c` | 2026-11-11 | **SẴN SÀNG CHO OWNER KIỂM TRÊN ĐIỆN THOẠI** | `0 / 0 / 0` | **Bản dựng nâng cấp Trục thời gian dọc (Vertical Timeline) cỡ lớn cho di động — QA VERDICT: PASS (0 lỗi chặn, 0 lỗi cao):**<br>• SC-6: Chuyển đổi toàn diện sang trục thời gian dọc (Vertical Timeline) chuẩn màn hình 9:16; toàn bộ cỡ chữ tăng vọt từ 18–26px lên **26–38px** (tiêu đề 38px, tên vua 36px, diễn giải 29px, thẻ niên đại 30px, Vishnu insight 32px), siêu rõ nét trên điện thoại; trục dọc nối phát sáng; khoảng cách an toàn tới credit trên đỉnh +25px và phụ đề dưới +74px.<br>• SC-7: Giữ vững bản đồ địa lý động kéo dài 5,5s (1:19.4 đến 1:24.9), chuyển cảnh sang hồ sơ bảo tàng lúc 1:25 chính xác.<br>• SC-2, SC-3, SC-8: Bảo toàn 100% các tiêu chuẩn CS-007, thước đo calipers và âm thanh.<br>• Kỹ thuật: 119.53 s, 47.6 MiB (< 50 MiB, `D-028`), 1080×1920 (9:16), 30 fps CFR, H.264 High yuv420p, BT.709 limited, AAC 48 kHz stereo; -14.9 LUFS, true peak -4.2 dBTP, 0 C2PA (`D-033`). |
| `produce/VP-004_vi/build` (`build-manifest.json` của dự án vidkit `VP-004`) | `59421b726abc` (file đã đăng TikTok); dựng lại ngày 2026-11-13 để bản kê khớp `scenes.json` dùng chung với bản Anh: `daa34e504fcf`, cùng chỉ số (-14,5 LUFS, -1,1 dBTP, VI-2 đạt), mã hóa không giống từng byte | 2026-11-13 | Đạt bằng máy; chờ owner xem trên điện thoại | `0 / 0 / 2` | Bản dựng vidkit (bản kịch bản 0.5.0, 138,9 s, 30,2 MB, không C2PA): AU-1 -14,5 LUFS, AU-2 -1,1 dBTP, AU-4, VI-1, VI-2, VI-3, TX-3, TX-4 đạt; **2 dòng REVIEW cho owner nghe: TX-1 (13 cue đọc trên 20 ký tự/giây), TX-2 (17 cue dài trên 42 ký tự)**. Đổi so với bản trước: SC-2 lưới 4 ô theo lời (FX-16), camera SC-5 sửa lỗi đi tới đi lui quanh 1:25, thẻ kết theo `CH-9`, `SFX-07` -12 dB, phụ đề làm lại theo khoảng nghỉ của giọng. Người xem các tờ ảnh tiếp xúc và khung hình là trợ lý đã dựng bản này, **chưa có kiểm độc lập bằng agent khác** (nhóm V, W, `D-070`, `D-082`, chờ làm). |

---

## 3. Số liệu sau 7 ngày (`KPI-1` đến `KPI-4`)
`TODO → De-risk phase: ghi theo quy trình đọc số liệu kênh sau 7 ngày đăng (read-channel-results).`

---

## 4. Biến gây nhiễu
- 2026-11-13: owner báo đã đăng bản `59421b726abc` lên TikTok; giờ đăng không ghi (owner không cần). Đọc số liệu từ ngày 2026-11-20 trở đi (7 ngày sau ngày báo, giờ đăng chưa biết).
`TODO → De-risk phase: ghi khi đăng (giờ đăng, phong cách câu mở, câu hỏi tương tác Báo thân CH-12/D-061, lời hứa kênh D-062).`
