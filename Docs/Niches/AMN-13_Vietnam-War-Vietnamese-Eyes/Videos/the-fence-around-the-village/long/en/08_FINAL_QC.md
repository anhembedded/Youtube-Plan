# 08 — Kiểm định Chất lượng Bản dựng Cuối (Final QC & Deliverables)

<!-- SCHEMA: FINAL_QC_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, NICHE_NAME, DATE, FINAL_RENDER_PATH, STATUS, HG3_APPROVAL -->
- **Video:** Tập 2 · *The Fence Around the Village* (`the-fence-around-the-village`)
- **Định dạng:** Bản dài 16:9 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Sản xuất & QC Khóa theo Định dạng (`ACTIVE_PRODUCTION_PROFILE`):** `Profile B: Long 16:9 (1920×1080 · 0–30s Click-Promise khớp Title/Thumbnail · đổi màu/liền mạch BGM + tách cue nhạc kết BGM-11 · 0 chuỗi thẻ chữ `info-card` nối tiếp lặp thoại · tách phụ đề rời)`
- **Ngôn ngữ:** Tiếng Anh <!-- ENUM: "Tiếng Anh", "Tiếng Việt" -->
- **Ngách:** AMN-13 · Where They Stood: Vietnam War
- **Ngày lập:** 2026-11-23 (Nâng khung báo cáo lên `FINAL_QC_V3` ngày 2026-11-25, giữ nguyên số đo bản dựng `VP-016_en`) <!-- FORMAT: YYYY-MM-DD -->
- **Project:** [`produce/VP-016_en/`](../../produce/VP-016_en/README.md)
- **Tệp xuất bản & Mã băm (`D-056`):** `produce/VP-016_en/build/the-fence-around-the-village.mp4` (`sha256_12: d2f4d2c675b2`, `12,803` frames, `426.77 s` / `7m 06.8s`, `160,880,024` bytes / `153.43 MiB`, `3,015,793 bps`, phụ đề rời `produce/VP-016_en/build/the-fence-around-the-village.srt`)
- **Cổng chất lượng:** `QG-8` — 🔴 **HUMAN GATE 3 (Owner Physical Mobile Sign-off)**
- **Kết luận:** 🟡 Chờ Owner kiểm điện thoại & duyệt (HG-3) <!-- ENUM: "🟡 Chờ Owner kiểm điện thoại & duyệt (HG-3)", "🟢 Đã nghiệm thu (PASS HG-3 — Sẵn sàng đăng)" -->

---

## 1. Bảng Kiểm Kỹ thuật Thị giác, Lint & Contact Sheet (AI Probe & Contact-Sheet Audit)

<!-- REQUIRED: VISUAL_SPECS_TABLE -->
| Tiêu chuẩn kiểm tra | Quy chuẩn bắt buộc theo `ACTIVE_PRODUCTION_PROFILE` | Kết quả đo thực tế (`vidkit` probe & `review-video`) | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Cổng Lint trước dựng (`Demo-First Gate`)** | `video-check` & `video-build --lint-only`: `0` lỗi, `0` cảnh báo `LINT-FOOTAGE-FIT` / `LINT-SFX-CEILING` / `LINT-MAP-EMPTY` | `video-check` & `--lint-only` `complete`, `0` warnings; toàn bộ clip lưu trữ giữ `fit: "contain"` | 🟢 Đạt |
| **Độ phân giải & Khung hình (Resolution)** | `1920×1080` (`16:9` Long) | `1920×1080` (`12,803` frames, `426.77 s`) | 🟢 Đạt |
| **Tốc độ khung hình & Codec (FPS / Codec)** | `30 fps` ổn định, `H.264 / AAC` trong `.mp4`, `0` dropped frames (`MO-0`), `0` `c2pa` | `30 fps` ổn định; `ffprobe` xác nhận `0` nhãn `c2pa` | 🟢 Đạt |
| **Kiểm tra Contact Sheet từng giây (`review-video`)** | Soi contact sheet: `VI-1..VI-3` PASS, không chớp đen/trắng, đóng các mục `chờ giọng`/`chờ dựng` từ Tầng 7 | `VI-1` (`none`), `VI-2` (`none`), `VI-3` (`windows=none`), `MO-10` (`287 s, 15 s` tại `S41` Vĩnh Long diagram — `REVIEW OK`); đã kiểm `sheet_01, 12, 18, 28` & sample frames; toàn bộ nguồn/clip cấm (`VA-32, VA-34a/b, VA-33, VA-25i, VA-25f/g, VA-24i` súng) đã loại, `VA-24c/e/g` khóa đúng `In/Out` sạch | 🟢 Đạt |
| **Bản đồ động & Tự hiểu khi tắt tiếng (`RULE-08-MAP-CHECK`)** | 100% shot bản đồ (`map-journey`) có chuyển động thấy rõ qua các frame liên tiếp và đọc hiểu trọn ý khi tắt tiếng | Cả 5 bản đồ `map-journey` (`S08, S11, S32, S39, S50`) dùng `fill: true`, `label_scale: 1.4`, `descend_from`, animated `tracks`/`route_span`, timed `zones`, biên giới nét đứt `draw_dashed_border` | 🟢 Đạt |
| **Chống lỗi chồng Phụ đề & Thẻ chữ (`RULE-08-SAFE-ZONE`)** | Chỉ có 1 lớp phụ đề cháy cứng (lưu ý đổi tên `.srt` rời sang `*_CC_youtube.srt` khi thử cục bộ để tránh player đọc kép); `0` chuỗi thẻ chữ `info-card` lặp lời thoại | Đã gỡ toàn bộ hộp chữ `info-card` lặp lời thoại theo review Owner; giữ nhãn gọn `question-card`, `dateline`, `document-highlight`, `editorial-title`, `source-tag` và `6` sơ đồ `GFX-*` trên nền ảnh lưu trữ hạ sáng (`0` slide nền `#0F1216` trơ) | 🟢 Đạt |

---

## 2. Bảng Kiểm Kỹ thuật Âm thanh (AI Acoustic Probe Audit — `RULE-08-AUDIO-COMPLIANCE`)

<!-- REQUIRED: AUDIO_SPECS_TABLE -->
| Tiêu chuẩn kiểm tra | Quy chuẩn bắt buộc | Kết quả đo thực tế (`AU-1..AU-5`) | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Độ to tổng thể (`AU-1` Integrated Loudness)** | **`-14.0 LUFS (±1.0 LUFS)`** | **`-14.4 LUFS`** | 🟢 Đạt |
| **Đỉnh âm lượng thực (`AU-2` True Peak)** | **`≤ -1.0 dBFS`** | **`-1.4 dBTP`** | 🟢 Đạt |
| **Biên độ & Độ sạch (`AU-3` LRA / `AU-4` Clipping)** | Không rè, không clipping; không khoảng lặng bất thường trong lời đọc | `LRA = 3.9 LU`; `AU-4` (`425.7–426.7` chỉ ở đuôi fade cuối — PASS) | 🟢 Đạt |
| **Khoảng lặng, Room Tone & Nhịp nhạc (`AU-5`)** | Giữ Room Tone `~ -36 dB` (không Dead Air `0.00 s`); tách cue nhạc kết `BGM-11` | `AU-5 = 0.00 s` (PASS); `BGM-22` (`0:00–398.5 s`, `below_db: 3`) nối liền mạch tới `SC-21`, chuyển sang `BGM-11` (`30.0 s`, `below_db: 3`, `mean -20.0 dB` đoạn `407–422 s`) tại `S54–S55` + `SFX-12, 25, 28, 44` | 🟢 Đạt |

---

## 3. Kiểm tra Đạo đức Giữ chân & Gói Xuất bản ([Publish-Pack.md](publish/Publish-Pack.md) — `RULE-08-PACKAGING-CONTINUITY`)

<!-- REQUIRED: PUBLISH_PACK_AUDIT -->
- [x] **Khớp Packaging (`Packaging-to-Opening Continuity`):** 3 tiêu đề `≤ 60` ký tự (*Slot 1: 53 ký tự*, *Slot 2: 56 ký tự*, *Slot 3: 58 ký tự*) không dùng khuôn AI/phóng đại nhân quả, nối trực tiếp vào mở màn `0:00–0:30` (trạm gác cổng Long An `VA-25k` & cảnh báo tr. 13 `VA-25c`).
- [x] **Sạch mã nội bộ trong khối Copy-Paste:** Khối `Description` (§2) và `Pinned Comment` (§3) trong [`Publish-Pack.md`](publish/Publish-Pack.md) đã loại bỏ mã hệ thống nội bộ (`[SRC-nn]`, `[F-nn]`), chỉ giữ bảng đối chiếu ở §0 nội bộ.
- [x] **Ảnh bìa / Thumbnail & Màn hình kết:** Đủ 3 biến thể `1920×1080` (`thumbnail_1_protect-or-imprison.jpg`, `thumbnail_2_shut-at-six-pm.jpg`, `thumbnail_3_3-years-to-grow-1-to-rot.jpg`) + `thumbnail_16x9.jpg` trong `photo-set/`; End Screen `06:57–07:06.77` chừa vùng phải đặt ô Tập 3 / Playlist / Subscribe.
- [x] **Sản phẩm bàn giao đặc thù của ngách (`[QG8-CRIT-6]`):** Đã có thẻ `Selected Sources` (`6:47–6:57`) và [`Episode-Research-Notes.md`](publish/Episode-Research-Notes.md) *(lưu ý đẩy `Episode-Research-Notes.md` lên repo công khai `Where-They-Stood-Vietnam-War` trước khi bật `Public`)*.

---

## 4. Kiểm tra Thực tế trên Thiết bị Di động của Owner (`RULE-08-MOBILE-SCREEN` — Chỉ Owner tích tại `🔴 HG-3`)

<!-- REQUIRED: MOBILE_CHECKLIST -->
> **Quy tắc bắt buộc:** Trợ lý AI không nghe được loa điện thoại và không cầm được thiết bị thật nên **bắt buộc để trống `[ ]` mục này khi bàn giao**. Chỉ Owner mới được đánh dấu sau khi kiểm trên điện thoại thật.

- [ ] **Xem trên màn hình điện thoại thật (cầm cách mắt 30–40 cm):** Xem `produce/VP-016_en/build/the-fence-around-the-village.mp4` trên điện thoại (không chỉ desktop); kiểm tra phụ đề, dateline/tiêu đề (``question-card`, `dateline`, `document-highlight`, `editorial-title``), 5 bản đồ `map-journey` và 6 sơ đồ `GFX-*` đọc rõ.
- [ ] **Kiểm tra vùng che giao diện thật (App UI Safe Zone):** Không có phụ đề, nhãn nguồn hay chi tiết quan trọng nào bị giao diện YouTube che khuất.
- [ ] **Nghe qua loa ngoài điện thoại thật (`AU-7`, `AU-8`):** Kiểm tra phát âm tên Việt (*Long An, Xóm Huế, Củ Chi, Bến Cát, Bến Tượng, Huỳnh Thị Liêm, Đỗ Mậu, Ba Xuyên, Thừa Thiên, Tân Thành, Cà Mau, Kiến Hòa, Lương Phú A, Vĩnh Long, Ngô Đình Diệm, Phạm Đức Thuận*), cú trầm `S02` `SFX-12`, âm suối `S40` `SFX-44`, và đoạn chuyển `BGM-22` → `BGM-11` (`6:40.6`).
- [ ] **Cảm nhận nhịp giữ chân toàn bài:** Đánh giá cú mở `0–30 s`, nhịp giữa và đoạn kết khi xem liền mạch đến giây cuối.

---

## 5. Rà soát Khớp nối Cổng QG-8 & Nghiệm thu `🔴 HG-3` (1:1 Rule Binding)

<!-- REQUIRED: QG8_EVALUATION_CHECKLIST, OWNER_HG3_BLOCK -->
- [x] `[QG8-CRIT-1]` (`[RULE-08-ENGINEERING-FIDELITY]`): `video-check` & `video-build --lint-only` đạt `0` lỗi / `0` warnings; bản dựng `1080p`, `30 fps`, H.264/AAC hoàn chỉnh (`12,803` frames).
- [x] `[QG8-CRIT-2]` (`[RULE-08-AUDIO-COMPLIANCE]`): Probe đo đạt `-14.4 LUFS` và `-1.4 dBTP`; `AU-5 = 0.00 s`; `BGM-22` nối liền mạch tới `SC-21` và tách riêng `BGM-11` ở cuối.
- [x] `[QG8-CRIT-3]` (`[RULE-08-SAFE-ZONE]`): Phụ đề đồng bộ và nằm trong safe zone; lưu ý đổi tên `build/the-fence-around-the-village.srt` thành `*_CC_youtube.srt` nếu cần kiểm player cục bộ tránh hiện kép.
- [x] `[QG8-CRIT-4]` (`[RULE-08-MAP-CHECK]` & Contact-Sheet Audit): Contact sheet đã kiểm `0` lỗi; 5 bản đồ `map-journey` có chuyển động và tự hiểu khi tắt tiếng.
- [x] `[QG8-CRIT-5]` (`[RULE-08-PACKAGING-CONTINUITY]`): `Publish-Pack.md` đủ 3 tiêu đề `≤ 60` ký tự, sạch mã `[SRC-xx]`/`[F-xx]` ở khối công khai, đủ 3 thumbnail `16:9`.
- [x] `[QG8-CRIT-6]` (`Step 5 Niche Publishing Deliverables`): Có `Selected Sources`, End Screen `6:57–7:06.77`, `Episode-Research-Notes.md` và `0` `c2pa`.
- [x] `[QG8-CRIT-7]` (`Continuous Full-Export Film Audit`): Kiểm tra toàn tập Long `16:9` xác nhận `0` chuỗi `info-card` lặp thoại và `0` slide nền trơ.
- [ ] `[QG8-CRIT-8]` (`[RULE-08-MOBILE-SCREEN]`, `[RULE-08-HUMAN-GATE-3]`): Đang chờ Owner kiểm trên điện thoại thật và ký `PASS 🔴 HG-3` trước khi tải/bật Public.

### Khối Ký duyệt Cổng cứng `🔴 HG-3` (Owner Final Sign-off)
- [ ] Đã kiểm tra trên điện thoại thật và phê duyệt bản dựng `.mp4` cùng `Publish-Pack.md` để đăng tải công khai.
- **Ý kiến chỉ đạo của Owner:** [Chờ Owner kiểm trên điện thoại thật]
- **Ngày duyệt:** [YYYY-MM-DD]
- **Người duyệt:** Nathan Tran
