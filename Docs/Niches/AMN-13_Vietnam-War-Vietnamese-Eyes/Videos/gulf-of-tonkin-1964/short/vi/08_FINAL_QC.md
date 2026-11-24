# 08 — Nghiệm thu Spike Đồ họa 2D Comic (`EPIC-020`, `VP-017_vi`)

- **Video:** Sự kiện Vịnh Bắc Bộ 1964 (`gulf-of-tonkin-1964`, bản Short tiếng Việt)
- **Dự án dựng:** [`../../produce/VP-017_vi/build/gulf-of-tonkin-1964.mp4`](../../produce/VP-017_vi/build/gulf-of-tonkin-1964.mp4)
- **Thời lượng & Khung hình:** `87,20 giây`, `1080×1920`, `30 fps`
- **Ngày dựng:** 2026-11-24

## 1. Kết quả kiểm tra kỹ thuật (`vidkit video-make`)

| Hạng mục | Kết quả đo | Đánh giá |
| :--- | :--- | :---: |
| Âm lượng tổng (`AU-1`) | `-14,2 LUFS` (mục tiêu `-14 ± 1.0`) | ✅ PASS |
| Đỉnh âm thanh (`AU-2`) | `-1,9 dBTP` (ngưỡng `<= -1.0`) | ✅ PASS |
| Lời mở đầu (`AU-5`) | `0,00 s` | ✅ PASS |
| Nhấp nháy / đứng hình (`VI-3`, `MO-10`) | `0` cảnh báo đứng hình ngoài ý muốn (`23.9–25.9 s` là khoảng lặng 2s chủ đích; `84.6–87.2 s` là fade đen cuối) | ✅ PASS |
| Chi phí công cụ | `0 USD` (`image-generator` có sẵn + `gTTS` + `Pillow` + `vidkit`) | ✅ Đạt |

## 2. Nhật ký thời gian thực hiện Spike (`PB-14`)

| Bước | Nội dung | Thời gian thực tế | Ghi chú |
| :--- | :--- | :---: | :--- |
| `EPIC-020A` | Chuyển thể `05_SCRIPT.md`, sinh giọng `gTTS` (`SC-1`..`SC-6`) & `.srt` | ~10 phút | `edge-tts` trả về rỗng nên chuyển sang `gTTS` (`atempo=1.15`) |
| `EPIC-020B` | Sinh bộ tranh 2D comic `VA-101`..`VA-110` dựa trên ảnh thật | ~20 phút | 8/10 khung sinh bằng AI; `VA-102` (crop `VA-101`) & `VA-108` (Pillow cel-filter trên `VA-14` + `VA-50`) tạm thay thế do `gemini-3.1-flash-image` hết quota lúc 12:48 (`reset ~17:43+07:00`) |
| `EPIC-020C` | Script Pillow ghép 8 thẻ Polaroid tài liệu thật (`VA-111a`..`VA-116`) | ~5 phút | Tự động hoàn toàn, đọc rõ chữ gốc Hanyok + chú thích tiếng Việt |
| `EPIC-020D` | Xuất 3 Proposal Bản đồ & Tem ngày (`OPT-A`, `OPT-B`, `OPT-C`) + HTML | ~5 phút | Xem đối chiếu tại [`06_VISUAL_STORYBOARD_review.html`](06_VISUAL_STORYBOARD_review.html) |
| `EPIC-020E` | Cấu hình `VP-017_vi/scenes.json` & render `.mp4` (`h264_nvenc`) | ~5 phút | Render `2616` khung trong `67,7 giây` |
| **Tổng cộng** | **Trọn gói 1 Short Spike VI từ bản EN** | **~45 phút** | Hoàn toàn nằm gọn trong ngân sách 14 giờ/tuần (`C3`) |

## 3. Việc còn lại cho Owner
1. Mở [`06_VISUAL_STORYBOARD_review.html`](06_VISUAL_STORYBOARD_review.html) chọn 1 trong 3 Proposal Bản đồ & Tem ngày (`OPT-A`, `OPT-B`, hoặc `OPT-C`).
2. Xem trực tiếp tệp [`gulf-of-tonkin-1964.mp4`](../../produce/VP-017_vi/build/gulf-of-tonkin-1964.mp4) trên điện thoại và quyết định có cần gen lại 2 khung dự phòng (`VA-102`, `VA-108`) bằng AI sau khi quota reset hay không.
