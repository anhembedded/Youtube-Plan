# 08 — Kiểm định Chất lượng Bản dựng Cuối (Final QC & Deliverables)

<!-- SCHEMA: FINAL_QC_V2 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, NICHE_NAME, DATE, FINAL_RENDER_PATH, STATUS, HG3_APPROVAL -->
- **Video:** Dao găm Tlingit (Gwálaa): Hơn cả một lưỡi dao (`tlingit-warrior-dagger-2026`)
- **Định dạng:** Bản ngắn 9:16 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Ngôn ngữ:** Tiếng Anh <!-- ENUM: "Tiếng Anh", "Tiếng Việt" -->
- **Ngách:** AMN-8_Museum-Object-Stories *(Hồ sơ thử nghiệm nội bộ ngoài phạm vi châu Á — `VD-02`)*
- **Ngày lập:** 2026-11-25 <!-- FORMAT: YYYY-MM-DD -->
- **Tệp xuất bản:** `produce/VP-018_en/build/tlingit-warrior-dagger-2026.mp4` (`26,991,758 bytes` ≈ `25.74 MiB`, `107.07 s`, `sha256_12: 3e43c56f4bca`; `c2pa = 0`)
- **Cổng chất lượng:** `QG-8` — 🔴 **HUMAN GATE 3 (Owner Sign-off)**
- **Kết luận:** 🟡 Chờ duyệt (HG-3) <!-- ENUM: "🟡 Chờ duyệt (HG-3)", "🟢 Đã nghiệm thu (Sẵn sàng đăng)" -->

---

## 1. Bảng Kiểm Kỹ thuật Thị giác & Khung hình (Visual & Video Specs)

<!-- REQUIRED: VISUAL_SPECS_TABLE -->
| Tiêu chuẩn kiểm tra | Quy chuẩn bắt buộc | Kết quả đo thực tế | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Độ phân giải (Resolution)** | 1080p hoặc 4K (`1080×1920` cho bản ngắn 9:16) | `1080×1920`, aspect 9:16 (`tlingit-warrior-dagger-2026.mp4`) | 🟢 Đạt |
| **Tốc độ khung hình (FPS)** | `30 fps` ổn định, không drop frame | `30 fps`, 3.212 khung hình (`h264_qsv`, `--quality final`, `CvCubicSampler`) | 🟢 Đạt |
| **Bộ giải mã (Codec) & Siêu dữ liệu** | H.264 / AAC trong container `.mp4`; `c2pa = 0` (`CH-9`) | `c2pa = 0`; `26,991,758 bytes` (`< 50 MiB`, `D-028`) | 🟢 Đạt |
| **Chất lượng hình ảnh & Kiểm định `review-video`** | 0 khung đen (`VI-1`), 0 khung treo (`VI-2`), 0 nháy flash (`VI-3`), đúng sửa lỗi `S07` zoom & `S10` bản đồ động | Kiểm đủ 9 contact sheet (`sheet_01.png`–`sheet_09.png`, 108 mẫu): `S07` kính lúp `loupe-inset` phóng thực `~2.4x` sắc nét; `S10` bản đồ `map-journey` `descend_from` + `push: 0.14` + tuyến `Klukwan → Sitka` + vùng sáng `TLINGIT COASTAL CREST HOMELAND` đọc hiểu không cần voice (`[RULE-06-MAP-SELF-EXPLANATORY]`); 0 frame xám trống ở mọi điểm nối `crossfade` | 🟢 Đạt |
| **Vùng an toàn giao diện (Safe Zone)** | Phụ đề (`y = 1460`, `VA-01_subtitles_en.srt`, 39 captions) và đồ họa (`scale-bracket`, `object-caption`, `mini-map`, `timeline`, `question-card`, `end-card`) không đè chi tiết chính và sạch vùng UI | Đã kiểm cả 9 contact sheet; `SC-9` (`question-card` & `end-card`) tắt phụ đề tránh lặp thừa | 🟢 Đạt |

---

## 2. Bảng Kiểm Kỹ thuật Âm thanh (Audio Specs)

<!-- REQUIRED: AUDIO_SPECS_TABLE -->
| Tiêu chuẩn kiểm tra | Quy chuẩn bắt buộc | Kết quả đo thực tế | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Độ to tổng thể (Integrated Loudness)** | `-14 LUFS (±1.0 LUFS)` | `-14.1 LUFS` (`AU-1`, `LRA: 3.9 LU`) | 🟢 Đạt |
| **Đỉnh âm lượng thực (True Peak)** | `<= -1.0 dBTP` | `-1.9 dBTP` (`AU-2`) | 🟢 Đạt |
| **Giọng đọc & Đồng bộ âm hình (A/V Sync)** | `Nichalia Schwartz` Eleven v4 (9 clip `SC-1`..`SC-9` do Owner cung cấp), ghép thành `VA-01_voice_en.wav` (`104.66 s`, `sha256_12: 626b828d1ec4`); bắt đầu `<= 0.5 s` (`AU-5`) | `AU-5 = 0.00 s`; `AU-4` (không khoảng lặng `>= 0.8s` trong lời): `none`; `video-pacing`: `no finding`; phụ đề 39 đoạn khớp từng nhịp thở | 🟢 Đạt |
| **Mức nhạc nền & Quy chuẩn thẻ kết (`D-156`)** | `bed_default_db: 6.0` (nâng ngang `AMN-13`); thẻ kết cuối `end-card` **không gắn SFX** (`D-156`); `SFX-25` `-36 dB` chống Dead Air | `BGM-02` (`SC-1..7`) & `BGM-12` (`SC-8..9`) đặt ở `below_db: 6.0`; `SC-9` đã bỏ `SFX-05` & `SFX-07` tại `end-card`, giữ `SFX-25` fade-out `[0.1, 0.4]` | 🟢 Đạt |
| **Độ trong trẻo & Không rè trên thông số đo** | Không cắt đỉnh (`True Peak <= -1.0`), không rè/lỗi mix ở hai lượt `loudnorm` | Thông số đo đạt chuẩn (`-1.9 dBTP`, `-14.1 LUFS`); chờ Owner nghe trực tiếp loa ngoài điện thoại tại mục §3 | 🟡 Chờ kiểm loa điện thoại |

---

## 3. Kiểm tra Thực tế trên Thiết bị Di động (Mobile Real-Device Check)

<!-- REQUIRED: MOBILE_CHECKLIST -->
- [ ] Video `produce/VP-018_en/build/tlingit-warrior-dagger-2026.mp4` đã được chuyển sang điện thoại thật của Owner để xem thử trong điều kiện thực tế.
- [ ] Phụ đề (`48 px`, đáy `y = 1460`), chữ trên bản đồ `S10` và kính lúp `S07` đọc rõ ràng ở khoảng cách cầm tay thông thường (`30–40 cm`).
- [ ] Âm lượng nhạc nền mới (`-6 dB` dưới giọng theo chuẩn `AMN-13` / `D-156`) và giọng đọc `Nichalia Schwartz` nghe cân bằng, rõ chữ qua loa ngoài điện thoại; thẻ kết `end-card` im lặng SFX nghe êm tự nhiên.
- [ ] Không có chi tiết đồ họa hoặc chữ nào bị che khuất bởi giao diện ứng dụng Shorts / Reels (`Safe Zone`).

---

## 4. Kiểm tra Đạo đức Giữ chân & Gói Xuất bản (`Publish-Pack.md`)

<!-- REQUIRED: PUBLISH_PACK_AUDIT -->
- [x] Đạo đức giữ chân `[PLAT-RETENTION]`: Tiêu đề, hook mở (`0–3 s`: ngà – bào ngư xanh – thép, không nhãn bảo tàng) và phần câu hỏi mở tuân thủ ranh giới bằng chứng (`F-01`..`F-06`, `I-01`..`I-02`, `H-01`, `U-01`); bỏ hẳn chữ *"Warrior"* chưa có căn cứ (`VD-02`).
- [x] Phần mô tả ([`Publish-Pack.md`](publish/Publish-Pack.md)) chứa đầy đủ danh mục nguồn bảo tàng & học thuật (`SRC-472`..`SRC-475`), khai báo minh bạch giọng AI (`D-033`, `D-127`), và **chỉ giữ ranh giới thử nghiệm nội bộ (`Independent experimental draft`, không đăng lên `@objectsofasia` per `VD-02`)**.
- [x] Bình luận ghim nguồn và câu hỏi mở đã chuẩn bị trong `Publish-Pack.md` (giữ đúng ranh giới thử nghiệm).
- [x] Bộ 3 ảnh bìa / thumbnail `9:16` do Owner chọn đã lưu và kiểm tra tại [`publish/cover_9x16.jpg`](publish/cover_9x16.jpg) (`cover_1_seashell-on-steel.jpg`, `cover_2_more-than-a-blade.jpg`, `cover_3_name-lost-carving-stayed.jpg`, `576×1024`); sạch chi tiết đầu gấu & bào ngư xanh *(kiểm lại vùng chữ đáy `cover_1`/`cover_2` khi xem thực tế trên điện thoại ở §3)*.

---

## 5. Nghiệm thu của Người phụ trách (Owner Sign-off — 🔴 HG-3)

<!-- REQUIRED: OWNER_HG3_BLOCK -->
- [ ] Phê duyệt bản dựng cuối cùng `VP-018_en` sau khi kiểm tra trên điện thoại (lưu ý `VD-02`: đây là hồ sơ thử nghiệm nội bộ, **chưa** phê duyệt đăng công khai lên `@objectsofasia`).
- **Ý kiến chỉ đạo của Owner:** [Chờ ghi nhận sau khi kiểm tra `tlingit-warrior-dagger-2026.mp4` trên điện thoại]
- **Ngày duyệt:** [YYYY-MM-DD]
- **Chữ ký Owner:** [Nathan Tran]
