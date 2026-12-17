# Số đo Hiệu quả Video (Video Performance Results)

> Bản dựng mới nhất là [Rev 3 Final bằng VidKit](produce/VP-046_vi/README.md), chờ nghiệm thu. Mục 2.0 lưu số đo Rev 2 để đối chiếu.

- **Video:** Có cả kho vàng, nhưng quên mất mật khẩu (`ali-baba-forty-thieves-2026`)
- **Ngách:** `AMN-16_World-Tales-Retold-Vietnamese`
- **Ngày phát hành đầu tiên:** Chưa đăng (chờ Owner kiểm `🔴 HG-3`)
- **Tập hợp bản dựng:** `short/vi` (`VP-046_vi`, đã dựng Final MKV); `long/vi` (đang ở Tầng 5 `Rev 2.6`)

---

## 1. Danh mục Liên kết Xuất bản Công khai (Public URLs)

| Định dạng & Ngôn ngữ | Nền tảng phát hành | Ngày đăng (Giờ VN) | URL công khai | Phút đăng (`KPI-7`) | Ghi chú xuất bản |
| :--- | :--- | :---: | :--- | :---: | :--- |
| **Bản ngắn 9:16 (VI)** | YouTube Shorts | Chưa đăng | Chờ Owner đăng Private → kiểm điện thoại → Public | — | Cross-post chính (`D-046`) |
| **Bản ngắn 9:16 (VI)** | Facebook Reels | Chưa đăng | Chờ Owner đăng | — | Cross-post kiểm chứng (`D-046`) |
| **Bản dài 16:9 (VI)** | YouTube Main | Chưa dựng | Chờ hoàn thiện sau Short | — | Gắn `Related Video` sau khi có URL thật |

---

## 2. Số đo Hiệu quả theo Từng Biến thể (Variant Analytics Snapshots)

### 2.0 Kiểm bản dựng kỹ thuật trước khi đăng (Pre-publish Technical Verification)

- **Rev 3 Final · 2026-12-17 · `72cf3290dca4`.** Đã sửa và [kiểm lại ba điểm hình](short/vi/08_REV3_FRAME_REVIEW.md#kiểm-lại-sau-sửa-trên-rev-3-final). MKV 1080 × 1920, 30 fps, 2.421 khung, 80,70 s. Giải mã hết tệp. [Hồ sơ dựng và kiểm bản Final](produce/VP-046_vi/README.md#kiểm-bản-final).

- **Rev 3 · 2026-12-17 · `85e1b5f9b33e` · REVISE.** [Review 81 khung, mỗi giây một khung](short/vi/08_REV3_FRAME_REVIEW.md) ghi một lỗi cao ở S04 và hai lỗi thấp ở S07–S08, S14.

- **Bản Short Trailer 9:16 tiếng Việt (`VP-046_vi`):**
  - File: `produce/VP-046_vi/build/ali-baba-forty-thieves-2026-trailer-cassim.mkv` (bản dựng `--quality final`)
  - Độ dài: `80,70 s` (`1:20.70`, `1080×1920` dọc `9:16`, `30 fps`, `2.421` frames)
  - Dung lượng: `28.797.054` bytes (`27,5 MiB` <= `50 MiB`, `D-028`, nằm trong `build/` theo `D-056`)
  - SHA-256 (12 ký tự): `a33bde3a7e68`
  - Full SHA-256: `a33bde3a7e68a9121eccd17907f2f253ed71f445c20aba7271d1b38ded669c51`
  - Container & phụ đề (`D-185`): Matroska `nb_streams=2` (`H.264 High yuv420p` + `AAC-LC 48 kHz`), **`0` track phụ đề nhúng trong `.mkv`** (hết double-subtitle trên player); tệp rời `produce/VP-046_vi/build/ali-baba-forty-thieves-2026-trailer-cassim_CC_youtube.srt` (`33/33` cues); `DL-1 PASS`, `DL-2 PASS`, `DL-3 INFO`.
  - Kiểm tra C2PA: `0` (`PASS`)
  - Âm thanh (`video-review`): `AU-1` `-14,5 LUFS` (`PASS`), `AU-2` `-1,1 dBTP` (`PASS`), `AU-5` `0,00 s` (`PASS`), `AU-4` `43,8–44,6 s` (`SIL-01` chủ ý)
  - Gói xuất bản: [short/vi/publish/Publish-Pack.md](short/vi/publish/Publish-Pack.md) & ảnh bìa [short/vi/photo-set/cover_9x16.jpg](short/vi/photo-set/cover_9x16.jpg) (`1080×1920`)
  - Trạng thái kiểm duyệt: Sẵn sàng cho Owner kiểm tra trên điện thoại (`🔴 HG-3` tại [short/vi/08_FINAL_QC.md](short/vi/08_FINAL_QC.md))

### 2.1 Bản ngắn 9:16 — Tiếng Việt (`short/vi` · YouTube Shorts & Facebook Reels)
| Cột mốc | Ngày ghi nhận | Lượt xem (Views) | Viewed vs Swiped (%) | Xem hết (%) | Bình luận | Chia sẻ | Ghi chú |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **24h đầu** | — | — | — | — | — | — | Chờ đọc sau đăng |
| **7 ngày** | — | — | — | — | — | — | Mốc đọc chính (`read-channel-results`) |
| **30 ngày** | — | — | — | — | — | — | — |

---

## 3. Nhật ký thay đổi sau đăng & Kiểm tra Bản quyền / Hạn chế Platform (§4)

| Ngày | Nền tảng | Sự kiện / Khiếu nại / Thay đổi hậu đăng | Xử lý & Kết quả |
| :---: | :---: | :--- | :--- |
| — | — | Chưa đăng | Giữ trống cho báo cáo sau khi tải bản `Private` lên Studio |
