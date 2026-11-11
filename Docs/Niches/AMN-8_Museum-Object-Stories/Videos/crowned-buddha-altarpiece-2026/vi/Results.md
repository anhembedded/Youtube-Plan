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
| Xem bản dựng trên điện thoại | | | Chờ owner xem bản `23891195035a` |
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
| `vi/build` ([`build-manifest_vi.json`](build-manifest_vi.json)) | `01612a462b1b` | 2026-11-11 | Cập nhật bản mới | `0 / 0 / 1` | Bản dựng thêm HUD calipers, spotlight, bản đồ và cao trào 3 nhịp SC-8; owner kiểm và chỉ ra 5 điểm cần hoàn thiện. |
| `vi/build` ([`build-manifest_vi.json`](build-manifest_vi.json)) | `0761ca92ae02` | 2026-11-11 | Cập nhật bản mới | `0 / 0 / 0` | Bản dựng hoàn thiện 5 góp ý đầu của owner; owner kiểm tra sâu và chỉ ra lỗi thước đo chưa chạm đỉnh (220 vs 320), chữ bị tràn, dao động lên xuống ở SC-2 và che mặt/thân tượng. |
| `vi/build` ([`build-manifest_vi.json`](build-manifest_vi.json)) | `4186c9f4c529` | 2026-11-11 | QA phát hiện lỗi chặn | `1 / 1 / 0` | Bản dựng sơ bộ sau góp ý; kiểm toán độc lập phát hiện thẻ Mathura tại y=130..240 đè 20px lên đỉnh hào quang thiêng (DEF-01 lỗi chặn) và camera Mathura đảo chiều trục dọc (DEF-02 lỗi cao). |
| `vi/build` ([`build-manifest_vi.json`](build-manifest_vi.json)) | `5b8246ca1dc5` | 2026-11-11 | Đạt chuẩn QA | `0 / 0 / 0` | Bản dựng khắc phục triệt để lỗi thẻ nhãn Mathura y=90..200 (clearance >65px) và camera đơn điệu; owner đề xuất kéo dài thời lượng bản đồ từ 1:19 đến 1:24. |
| `vi/build` ([`build-manifest_vi.json`](build-manifest_vi.json)) | `23891195035a` | 2026-11-11 | **SẴN SÀNG CHO OWNER KIỂM TRÊN ĐIỆN THOẠI** | `0 / 0 / 0` | **Bản dựng tối ưu nhịp điệu SC-7 theo yêu cầu owner — QA VERDICT: PASS (0 lỗi chặn, 0 lỗi cao):**<br>• SC-7: Bản đồ địa lý động kéo dài hiển thị từ 1:19.4 đến 1:24.9 (5,5 giây, thay vì 3,6 giây trước đây), trôi chậm rãi từ Angkor qua biên giới đến Biên Hòa/TP.HCM, bao quát trọn vẹn ngữ cảnh tìm thấy tại Nam Bộ; chuyển cảnh sang tượng và hồ sơ bảo tàng Paris/Cleveland lúc 1:25 chính xác, mượt mà.<br>• SC-2, SC-3, SC-6, SC-8: Bảo toàn 100% các tiêu chuẩn kỹ thuật, thước đo chuẩn đỉnh chóp và chân bệ, không đè diện mạo thiêng `CS-007`.<br>• Kỹ thuật: 119.53 s, 47.6 MiB (< 50 MiB, `D-028`), 1080×1920 (9:16), 30 fps CFR, H.264 High yuv420p, BT.709 limited, AAC 48 kHz stereo; -14.9 LUFS, true peak -4.2 dBTP, 0 C2PA (`D-033`). |

---

## 3. Số liệu sau 7 ngày (`KPI-1` đến `KPI-4`)
`TODO → De-risk phase: ghi theo quy trình đọc số liệu kênh sau 7 ngày đăng (read-channel-results).`

---

## 4. Biến gây nhiễu
`TODO → De-risk phase: ghi khi đăng (giờ đăng, phong cách câu mở, câu hỏi tương tác Báo thân CH-12/D-061, lời hứa kênh D-062).`
