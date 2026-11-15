**Status:** In Progress (Bản dựng VP-007_vi đã hoàn thành, chờ duyệt trên điện thoại)

# Kết quả — Video 09 của AMN-8 ("Song kiếm chung một vỏ", `36.25.1452a–c`)

| Field | Value |
| :--- | :--- |
| Hiện vật chính | *Double Sword with Scabbard*, The Metropolitan Museum of Art, New York, mã `36.25.1452a–c` ([`SRC-413`](Sources.md)) |
| Vì sao làm | Hiện vật độc đáo thời Nguyễn; thiết kế phục vụ cả bản Short 9:16 (nghịch lý thị giác, tự vệ) lẫn bản Dài 16:9 (kỹ nghệ rèn kiếm đôi, nghệ thuật cẩn xà cừ, văn hóa võ trận); nguồn gốc sạch trước 1970 (di tặng George C. Stone 1935); áp dụng khung 3 tầng hình ảnh và B-roll theo [D-113](../../../../Decisions/D-113_amn8-contextual-broll-and-copyright-guardrails.md) |
| Ai điền | Owner báo số phút sau mỗi khâu của mình; trợ lý ghi ngay. Thời gian máy chạy trợ lý ghi riêng |
| Next step | Owner kiểm tra video `.mp4` trên điện thoại cá nhân (`D-055`), tải lên Private và chuyển Public theo [Publish-Pack_vi.md](vi/Publish-Pack_vi.md) |

Chỉ ghi số đo thật; ước tính ghi rõ là ước tính.

## 1. Giờ làm từng khâu của owner (`KPI-7`, `R-18`)
| Khâu | Ngày | Phút | Ghi chú |
| :--- | :--- | :--- | :--- |
| Duyệt mở đề tài `VN-01` (`36.25.1452a–c`) | 2026-11-15 | Không đo | Owner xem đề xuất và duyệt (*"OK, duyệt nhé, làm theo process nhé"*) |
| Đọc to và duyệt kịch bản (cả hai bản) | 2026-11-15 | Không đo | Duyệt kịch bản bản 2 phút (*"Oki, duyệt"*) |
| Tạo giọng đọc tiếng Việt | 2026-11-15 | Không đo | Owner tạo file giọng trên ElevenLabs (giọng `Trung` v4, 93.07 s) |
| Xem bản dựng, góp ý | 2026-11-15 | | Đang chờ owner xem bản dựng trên điện thoại |
| Đăng | | | |
| **Tổng** | | | |

## 2. Thời gian máy chạy và chi phí
| Khâu | Phút | Ghi chú |
| :--- | :--- | :--- |
| Tải và kiểm tra ảnh gốc `CC0` (`VA-01`..`VA-03`) từ Met | 1 | 3 ảnh phân giải cao `4000 × 4000 px` |
| B-roll mộc bản Oger 1908 (`VA-04`) | < 1 | Khảo cứu dân tộc học thợ cẩn xà cừ miền Bắc 1908 |
| Tạo phụ đề khớp giọng (`video-subtitles`) | < 1 | 40 captions căn chỉnh chính xác 11 cảnh |
| Dựng hoàn chỉnh (`video-make` `VP-007_vi`) | 3.5 | 2.937 khung hình (205.9 s, ~14 fps với `h264_nvenc`). Kết quả: 97.9 s, -14.3 LUFS, -1.0 dBTP, 20.45 MB, 0 c2pa |

## 3. Bản dựng và chỉ số kiểm soát chất lượng (`VP-007_vi`)
- **File video xuất:** `Docs/Niches/AMN-8_Museum-Object-Stories/Videos/vietnamese-double-sword-2026/produce/VP-007_vi/build/vietnamese-double-sword-2026-vi.mp4` (không commit Git per `D-028`, `D-056`)
- **Manifest:** `produce/VP-007_vi/build-manifest.json` (`sha256_12: 07cb075127b3`)
- **Bộ chữ đăng:** `Docs/Niches/AMN-8_Museum-Object-Stories/Videos/vietnamese-double-sword-2026/vi/Publish-Pack_vi.md`
- **Bộ thẻ đồ họa:**
  - `SC-1`: Tiêu đề mở đầu + Rọi sáng rãnh chuôi (`FX-03`)
  - `SC-3`: Kính lúp cận cảnh cấu tạo chuôi đôi mài phẳng (`FX-05`)
  - `SC-5`: Thẻ hồ sơ cấu tạo đa chất liệu (`FX-07`)
  - `SC-7`: Rọi sáng thép đặc sống tam giác thực chiến (`FX-03`)
  - `SC-8`: B-roll mộc bản Oger 1908 nghệ thuật cẩn xà cừ (`VA-04`)
  - `SC-10`: Thẻ câu hỏi cao trào suy ngẫm (`FX-09`)
  - `SC-11`: Thẻ kết hồ sơ hiện vật bảo tàng & Cam kết biên tập (`FX-21`, VK-73)
- **Kiểm tra âm thanh:** Nhạc nền BGM-01 (mở đầu) -> BGM-02 (thực chiến) -> Lặng (suy ngẫm) -> Thẻ kết `SFX-05` & `SFX-07` theo `D-117`.

## 4. Số liệu sau 7 ngày (`KPI-1` đến `KPI-4`)
TODO → Ghi theo quy trình đọc số liệu kênh sau 7 ngày đăng.
