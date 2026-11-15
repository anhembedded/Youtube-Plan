**Status:** In Progress (Bản dựng VP-007_vi đợt 2: FX-16 DetailGrid 6 ô, SC-8 võ học song kiếm, SC-3 camera push hilt, tăng âm lượng BGM -21 dB)

# Kết quả — Video 09 của AMN-8 ("Song kiếm chung một vỏ", `36.25.1452a–c`)

| Field | Value |
| :--- | :--- |
| Hiện vật chính | *Double Sword with Scabbard*, The Metropolitan Museum of Art, New York, mã `36.25.1452a–c` ([`SRC-413`](Sources.md)) |
| Vì sao làm | Hiện vật độc đáo thời Nguyễn; thiết kế phục vụ cả bản Short 9:16 (nghịch lý thị giác, tự vệ) lẫn bản Dài 16:9 (kỹ nghệ rèn kiếm đôi, nghệ thuật cẩn xà cừ, văn hóa võ trận); nguồn gốc sạch trước 1970 (di tặng George C. Stone 1935); áp dụng khung 3 tầng hình ảnh và B-roll theo [D-113](../../../../Decisions/D-113_amn8-contextual-broll-and-copyright-guardrails.md) |
| Ai điền | Owner báo số phút sau mỗi khâu của mình; trợ lý ghi ngay. Thời gian máy chạy trợ lý ghi riêng |
| Next step | Owner kiểm tra bản dựng cập nhật trên điện thoại cá nhân (`D-055`), tải lên Private và chuyển Public theo [Publish-Pack_vi.md](vi/Publish-Pack_vi.md) |

Chỉ ghi số đo thật; ước tính ghi rõ là ước tính.

## 1. Giờ làm từng khâu của owner (`KPI-7`, `R-18`)
| Khâu | Ngày | Phút | Ghi chú |
| :--- | :--- | :--- | :--- |
| Duyệt mở đề tài `VN-01` (`36.25.1452a–c`) | 2026-11-15 | Không đo | Owner xem đề xuất và duyệt (*"OK, duyệt nhé, làm theo process nhé"*) |
| Đọc to và duyệt kịch bản (cả hai bản) | 2026-11-15 | Không đo | Duyệt kịch bản bản 2 phút (*"Oki, duyệt"*) |
| Tạo giọng đọc tiếng Việt | 2026-11-15 | Không đo | Owner tạo file giọng trên ElevenLabs (giọng `Trung` v4, 93.07 s) |
| Xem bản dựng đợt 1, góp ý | 2026-11-16 | Không đo | Owner chỉ ra 4 điểm: SC-5 chia lưới 6 ô, SC-8 sửa lệch ảnh võ thuật, SC-3 bỏ kính lúp cắt chuôi, tăng âm lượng nhạc nền |
| Xem bản dựng đợt 2 | 2026-11-16 | | Đang chờ owner xem bản cập nhật trên điện thoại |
| Đăng | | | |
| **Tổng** | | | |

## 2. Thời gian máy chạy và chi phí
| Khâu | Phút | Ghi chú |
| :--- | :--- | :--- |
| Tải và kiểm tra ảnh gốc `CC0` (`VA-01`..`VA-03`) từ Met | 1 | 3 ảnh phân giải cao `4000 × 4000 px` |
| Tạo phụ đề khớp giọng (`video-subtitles`) | < 1 | 40 captions căn chỉnh chính xác 11 cảnh |
| Dựng hoàn chỉnh đợt 1 (`video-make` `VP-007_vi`) | 3.5 | 2.937 khung hình (205.9 s, -14.3 LUFS, -1.0 dBTP, 20.45 MB) |
| Kiểm định QA độc lập (Independent QA Reviewer) | 2 | Phân tích 4 lỗi, test render SC-3, SC-5, SC-8 và đo đạc âm lượng |
| Dựng hoàn chỉnh đợt 2 (`video-make` `VP-007_vi`) | 3.5 | Cập nhật FX-16 DetailGrid, SC-8 song kiếm, SC-3 camera push, BGM -21 dB |

## 3. Bản dựng và chỉ số kiểm soát chất lượng (`VP-007_vi` đợt 2)
- **File video xuất:** `Docs/Niches/AMN-8_Museum-Object-Stories/Videos/vietnamese-double-sword-2026/produce/VP-007_vi/build/vietnamese-double-sword-2026-vi.mp4` (không commit Git per `D-028`, `D-056`)
- **Manifest:** `produce/VP-007_vi/build-manifest.json`
- **Bộ chữ đăng:** `Docs/Niches/AMN-8_Museum-Object-Stories/Videos/vietnamese-double-sword-2026/Publish-Pack.md`
- **Các cải tiến kỹ thuật theo review:**
  - `SC-3`: Bỏ kính lúp `FX-05`, dùng camera push trực tiếp vào mặt phẳng chuôi ngà đôi.
  - `SC-5`: Thay thẻ chữ tĩnh bằng **`FX-16 DetailGrid` (3 cột x 2 hàng)** zoom vào 6 chất liệu: *Thép, Ngà voi, Gỗ quý, Xà cừ, Đồng, Bạc*.
  - `SC-8`: Bỏ mộc bản Henri Oger thợ khảm xà cừ (lệch đề tài), thay bằng ảnh hai kiếm rút trần song song `VA-01` khớp câu thoại võ học và yếu tố bất ngờ.
  - `SC-11`: Thẻ kết hồ sơ bảo tàng & Cam kết biên tập `FX-21` (VK-73) giữ 5s cuối kèm `SFX-05` & `SFX-07`.
  - **Âm lượng BGM:** Tăng độ lợi nhạc nền lên `below_db: 21.0` (tăng +7 dB so với đợt 1).

## 4. Số liệu sau 7 ngày (`KPI-1` đến `KPI-4`)
TODO → Ghi theo quy trình đọc số liệu kênh sau 7 ngày đăng.
