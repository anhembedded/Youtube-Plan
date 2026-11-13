**Status:** Draft

# Kết quả — Video thử 06 của AMN-8 ("Khám thờ Đức Phật đội vương miện", `1942.149`)

| Field | Value |
| :--- | :--- |
| Hiện vật chính | *Altarpiece with Buddha Enthroned*, The Cleveland Museum of Art, mã `1942.149` ([`SRC-322`](../../Sources.md)) |
| Vì sao làm | Mở lại mạch tượng đồng Angkor tìm thấy tại Việt Nam (`D-057`, ngoại lệ `S-1`); đổi hoàn toàn dạng chuyện so với ảnh chiến tranh Video 05 (`R-16`), kể câu chuyện biểu tượng học vì sao tượng Phật đội vương miện và đeo trang sức |
| Ai điền | Owner báo số phút sau mỗi khâu của mình; trợ lý ghi ngay. Thời gian máy chạy trợ lý ghi riêng |
| Next step | Hoàn tất `Pilot-Brief.md`, bảng `F-n`, kịch bản song ngữ Anh–Việt (`D-053`, `D-055`), kiểm độc lập rồi gửi owner đọc to và duyệt |

Chỉ ghi số đo thật; ước tính ghi rõ là ước tính.

## 1. Giờ làm từng khâu của owner (`KPI-7`, `R-18`)
| Khâu | Ngày | Phút | Ghi chú |
| :--- | :--- | :--- | :--- |
| Duyệt mở đề tài `VN-08` (`1942.149`) | 2026-11-11 | Không đo | Owner xem ảnh xem trước và duyệt (`"OK, duyệt"`, `D-057`) |
| Đọc to và duyệt kịch bản (cả hai bản) | | | |
| Tạo giọng | | | |
| Xem bản dựng, góp ý | | | |
| Đăng | | | |
| **Tổng** | | | |

## 2. Thời gian máy chạy và chi phí
| Khâu | Phút | Ghi chú |
| :--- | :--- | :--- |
| Kiểm tra nguồn `1942.149`, tải ảnh `CC0` (`VA-01`, `VA-04`) | Chưa ghi | Sẽ ghi khi khép bước dựng |

## 2b. Kiểm bản dựng
Kiểm tra độc lập bởi Independent Video Cut Reviewer theo rubric `.agents/skills/review-video/references/rubric.md` (8 chiều TE, VI, AU, CO, IM, MO, TX, ST, RE, PO). Đã xem toàn bộ 6 tờ ảnh tiếp xúc (`sheet_01.png`..`sheet_06.png`, 71 khung), 5 tờ storyboard (`storyboard_01.png`..`storyboard_05.png`, 51 ô tương ứng 51 câu thoại), và trích xuất khung hình độ phân giải cao tại các điểm chuyển tiếp. `segments.py check` xác nhận 0 vi phạm vùng mặt thiêng liêng (`CS-007`). Trợ lý không nghe trực tiếp được bằng tai người: các chỉ số âm thanh đo bằng máy (-14,9 LUFS, Peak -4,1 dBTP, BGM-02 tại -28 dB); vòng thẩm định tai nghe thực tế và giao diện ứng dụng bàn giao cho owner kiểm trên điện thoại.

| Phiên bản | SHA-256 (12) | Ngày | Kết luận | Chặn / Cần sửa / Nhỏ | Tóm tắt |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `vi/build` (`build-manifest_vi.json` (bản kê cũ, nay chỉ còn trong lịch sử Git, D-083)) | `8e3ca87e2ce8` | 2026-11-11 | Cập nhật bản mới | `0 / 0 / 1` | Bản dựng đầu trước khi hoàn thiện chuỗi cao trào 3 nhịp SC-8. |
| `vi/build` (`build-manifest_vi.json` (bản kê cũ, nay chỉ còn trong lịch sử Git, D-083)) | `01612a462b1b` | 2026-11-11 | Cập nhật bản mới | `0 / 0 / 1` | Bản dựng thêm HUD calipers, spotlight, bản đồ và cao trào 3 nhịp SC-8; owner kiểm và chỉ ra 5 điểm cần hoàn thiện. |
| `vi/build` (`build-manifest_vi.json` (bản kê cũ, nay chỉ còn trong lịch sử Git, D-083)) | `0761ca92ae02` | 2026-11-11 | Cập nhật bản mới | `0 / 0 / 0` | Bản dựng hoàn thiện 5 góp ý đầu của owner; owner kiểm tra sâu và chỉ ra lỗi thước đo chưa chạm đỉnh (220 vs 320), chữ bị tràn, dao động lên xuống ở SC-2 và che mặt/thân tượng. |
| `vi/build` (`build-manifest_vi.json` (bản kê cũ, nay chỉ còn trong lịch sử Git, D-083)) | `4186c9f4c529` | 2026-11-11 | QA phát hiện lỗi chặn | `1 / 1 / 0` | Bản dựng sơ bộ; kiểm toán độc lập phát hiện thẻ Mathura tại y=130..240 đè 20px lên đỉnh hào quang thiêng (DEF-01 lỗi chặn) và camera Mathura đảo chiều trục dọc (DEF-02 lỗi cao). |
| `vi/build` (`build-manifest_vi.json` (bản kê cũ, nay chỉ còn trong lịch sử Git, D-083)) | `5b8246ca1dc5` | 2026-11-11 | Đạt chuẩn QA | `0 / 0 / 0` | Bản dựng hoàn thiện khắc phục triệt để lỗi thẻ nhãn Mathura y=90..200 và thước đo SC-3; owner đề xuất kéo dài thời lượng bản đồ từ 1:19 đến 1:24. |
| `vi/build` (`build-manifest_vi.json` (bản kê cũ, nay chỉ còn trong lịch sử Git, D-083)) | `23891195035a` | 2026-11-11 | Đạt chuẩn QA | `0 / 0 / 0` | Bản dựng kéo dài bản đồ 5,5s; owner phản hồi chữ trong thẻ timeline SC-6 còn nhỏ trên điện thoại. |
| `vi/build` (`build-manifest_vi.json` (bản kê cũ, nay chỉ còn trong lịch sử Git, D-083)) | `e2d6d50dd29c` | 2026-11-11 | **SẴN SÀNG CHO OWNER KIỂM TRÊN ĐIỆN THOẠI** | `0 / 0 / 0` | **Bản dựng nâng cấp Trục thời gian dọc (Vertical Timeline) cỡ lớn cho di động — Kiểm toán độc lập VERDICT: PASS (0 lỗi chặn, 0 lỗi cao):** SC-6 chuyển đổi toàn diện sang trục thời gian dọc 9:16 với font chữ lớn 26–38px (tiêu đề 38px, tên vua 36px, diễn giải 29px, badge 30px, Vishnu insight 32px), siêu rõ trên điện thoại; giữ vững bản đồ 5,5s (1:19.4 đến 1:24.9) và bảo toàn 100% các tiêu chuẩn CS-007 và thước đo HUD. Đo: 119.53 s, 47.6 MiB (< 50 MiB, D-028), 1080×1920 (9:16), 30 fps CFR, H.264 High yuv420p, BT.709 limited, AAC 48 kHz stereo; -14.9 LUFS, true peak -4.2 dBTP, 0 C2PA (D-033), 0 vi phạm CS-007 (8/8 pass). Chi tiết xem tại [`vi/Results.md`](vi/Results.md). |
| `en/build` (`build-manifest.json` (bản kê cũ, nay chỉ còn trong lịch sử Git, D-083)) | `d61ff5dc8251` | 2026-11-12 | **SẴN SÀNG CHO OWNER KIỂM TRÊN ĐIỆN THOẠI** | `0 / 0 / 0` | **Bản dựng tiếng Anh hoàn thiện toàn bộ các nâng cấp thị giác đồng bộ với bản tiếng Việt (D-053):**<br>• SC-2: Chia màn hình 50/50 (`FX-06`) với thẻ tiếng Anh `ANGKOR · 12TH CENTURY` / `ROYAL CROWN & REGALIA` vs `MATHURA · C. 120 CE` / `PLAIN ROBES · NO CROWN` đặt tại `y=90..200`, cách chóp vương miện Buddha > 375px và hào quang Mathura > 65px; zoom đồng bộ mượt mà không đảo chiều.<br>• SC-3: Thước đo HUD calipers (`FX-04`) gióng chính xác đỉnh chóp Bồ đề (`y=220`) và chân đế ngai đồng (`y=1314`), thẻ `26.8 CM / 10.5 IN / OVERALL HEIGHT` tại `x=910, y=380` không tràn chữ, bệ sạch không che khuất.<br>• SC-6: Trục thời gian dọc (Vertical Timeline) cỡ lớn cho di động 9:16 với font 24–36px (`12TH CENTURY KHMER HISTORICAL TIMELINE`, mốc Suryavarman II, pho tượng đồng 1942.149, Jayavarman VII, và phân tích Vishnu), căn lề thông thoáng không chạm viền thẻ.<br>• SC-7: Bản đồ địa lý động (`FX-08`) hiển thị 5,5s với toàn bộ nhãn tiếng Anh (`CAMBODIA`, `VIETNAM`, `Angkor`, `Bien Hoa`, `Ho Chi Minh City`, `ABOUT 400 KM`, `Map: Natural Earth`), thẻ `KHMER ART · FOUND IN SOUTHERN VIETNAM (NEAR HCM CITY)` nằm gọn trong màn hình.<br>• SC-8: Chuỗi cao trào 3 nhịp: Thẻ câu hỏi cao trào tương tác + Thẻ nhận diện kênh Objects of Asia + Thẻ bảo tàng tĩnh 4s cuối.<br>• Chuẩn kỹ thuật: 114.53 s, 45.1 MiB (< 50 MiB, `D-028`), 1080×1920 (9:16), 30 fps CFR, H.264 High yuv420p, BT.709 limited, AAC 48 kHz stereo; -14.6 LUFS, true peak -4.1 dBTP, 0 C2PA (`D-033`), 0 vi phạm vùng mặt thiêng liêng `CS-007` (8/8 pass). |
| `produce/VP-003_en/build` (`build-manifest.json` của dự án vidkit `VP-003`) | `17de10e523b2` | 2026-11-13 | Đạt bằng máy; chờ owner xem trên điện thoại | `0 / 0 / 2` | Bản dựng vidkit tiếng Anh (kịch bản 0.5.0, giọng AI tiếng Anh do owner tạo 2026-11-13, 130,9 s, 28,7 MB, không C2PA): AU-1 -14,0 LUFS, AU-2 -1,2 dBTP, AU-4, VI-1, VI-2, VI-3, TX-3, TX-4 đạt; **2 dòng REVIEW cho owner nghe: TX-1 (4 cue đọc trên 20 ký tự/giây), TX-2 (16 cue dài trên 42 ký tự)**. Bản đồ SC-6 chỉ có đất liền và bờ biển (`D-084`), SC-2 và SC-5 theo thứ tự lời tiếng Anh, SC-1 và SC-4 có chuyển động nhẹ để không đứng yên quá 3 giây (`CH-15`). Người xem các tờ ảnh tiếp xúc là trợ lý đã dựng bản này, **chưa có kiểm độc lập bằng agent khác cho bản tiếng Anh**. |

## 3. Số liệu sau 7 ngày (`KPI-1` đến `KPI-4`)
TODO → De-risk phase: ghi theo quy trình đọc số liệu kênh sau 7 ngày đăng (`read-channel-results`).

## 4. Biến gây nhiễu
TODO → De-risk phase: ghi khi đăng (giờ đăng, phong cách câu mở, tượng Phật đội vương miện, câu mời bình luận `CH-12`).

