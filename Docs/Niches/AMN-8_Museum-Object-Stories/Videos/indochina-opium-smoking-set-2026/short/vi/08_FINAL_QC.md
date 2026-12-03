# 08 — Kiểm định Chất lượng Bản dựng Cuối (Final QC & Deliverables)

<!-- SCHEMA: FINAL_QC_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, NICHE_NAME, DATE, FINAL_RENDER_PATH, STATUS, HG3_APPROVAL -->
- **Video:** Bộ Bàn đèn Thuốc phiện Đông Dương (`indochina-opium-smoking-set-2026`)
- **Định dạng:** Bản ngắn 9:16 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Sản xuất & QC Khóa theo Định dạng (`ACTIVE_PRODUCTION_PROFILE`):** `Profile A: Short 9:16 (1080×1920 · Sonic Hook 0–2s & Visual Interrupt 0–3s · Safe Zone top >=12%, bottom >=28%, right >=15% · tối đa 1 khoảng lặng 0.8–1.5s ở twist cuối)`
- **Ngôn ngữ:** Tiếng Việt <!-- ENUM: "Tiếng Anh", "Tiếng Việt" -->
- **Ngách:** AMN-8 — Museum Object Stories (Objects of Asia)
- **Ngày lập:** 2026-11-26 <!-- FORMAT: YYYY-MM-DD -->
- **Tệp xuất bản & Mã băm (`D-056`):** `produce/VP-020_vi/build/indochina-opium-smoking-set-2026-vi.mp4` (`sha256_12: 91ac8ebad4ac`, `39,791,437 bytes` ≈ `37.95 MiB` ngoài Git, `2,958` frames, `98.60 s`, `c2pa = 0`)
- **Cổng chất lượng:** `QG-8` — 🔴 **HUMAN GATE 3 (Owner Physical Mobile Sign-off)**
- **Kết luận:** 🟡 Chờ Owner kiểm điện thoại & duyệt (HG-3) <!-- ENUM: "🟡 Chờ Owner kiểm điện thoại & duyệt (HG-3)", "🟡 Chờ thu lại clip `SC-9` (`B09` mới) → dựng lại → Owner kiểm điện thoại & duyệt (HG-3)", "🟢 Đã nghiệm thu (PASS HG-3 — Sẵn sàng đăng)" -->

---

## 1. Bảng Kiểm Kỹ thuật Thị giác, Lint & Contact Sheet (AI Probe & Contact-Sheet Audit)

<!-- REQUIRED: VISUAL_SPECS_TABLE -->
| Tiêu chuẩn kiểm tra | Quy chuẩn bắt buộc theo `ACTIVE_PRODUCTION_PROFILE` | Kết quả đo thực tế (`vidkit` probe & `review-video`) | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Cổng Lint trước dựng (`Demo-First Gate`)** | `video-check` & `video-build --lint-only`: `0` lỗi, `0` cảnh báo `LINT-FOOTAGE-FIT` / `LINT-SFX-CEILING` / `LINT-MAP-EMPTY` | `video-check`: `VP-020 indochina-opium-smoking-set-2026-vi: complete`; `video-build --lint-only`: `0` lỗi (`phase scene build: 0.97 s`, `phase lint: 2.77 s`); kiểm trước bằng `video-frame` qua 3 vòng ảnh tĩnh trước khi dựng `--quality final` | 🟢 Đạt |
| **Độ phân giải & Khung hình (Resolution)** | `1080×1920` (Short `9:16`) | `ffprobe`: `1080×1920` (`h264`, `CvCubicSampler`, `matches its composition`) | 🟢 Đạt |
| **Tốc độ khung hình & Codec (FPS / Codec)** | `30 fps` ổn định, `H.264 / AAC` trong `.mp4`, `0` dropped frames (`MO-0`) | `30/1 fps`, `H.264 High (yuv420p) / AAC-LC 48 kHz`, `2,958` frames / `98.60 s` (`MO-0 = 2958 PASS`, `VI-1 = none PASS`); `TE-4 FLAG`: `None/None/bt709/tv` (thiếu tag `color_primaries`/`color_transfer` từ bộ mã hóa `vidkit`, màu thực tế khớp ảnh gốc — mức `cao`, cần Owner chốt giữ hay gắn metadata sau) | 🟡 Lưu ý `TE-4` |
| **Kiểm tra Contact Sheet từng giây (`review-video`)** | Soi 100% contact sheet (`0.0s..end`): `VI-1..VI-3` PASS, không chớp đen/trắng, đã đóng 100% mục `chờ giọng`/`chờ dựng` từ Tầng 7 | Đã mở kiểm đủ **10/10 contact sheet 1s (`probe.py --step 1.0`, `111` frame `0.0s..98.0s`, khoảng hở dài nhất `1.0 s`) + 4/4 storyboard (`40` cues)**: `VI-1 = [] PASS`, `VI-3 = frames=2958 swings=11 windows=none PASS`, `MO-10 = 55 s, 2 s PASS`; `VI-2 = [(96.4, 1.6)] REVIEW` (thẻ kết `end-card` tĩnh chủ ý); `TX-1` (`10` cue `20.0–24.1 cps` trên `.srt`), `TX-2` (`10` cue dài trên `.srt`, bản đốt đều wrap `<= 2` dòng), `TX-3` (cue `#25` `"Là tiền."` `0.508 s`) đều hợp lệ khi soi từng tile; chữ `question-card` ở `91–95 s` nằm gọn 2 dòng trên nền tối; lưu ý mức `thấp`: `#35` (`78.7–80.4 s`) chữ trắng trên bục sáng hơi dịu tương phản (`CO-3`/`TX-8`), `#31`–`#32` tách `"một nghìn chín trăm"` / `"bốn mươi lăm"` (`TX-10`, nhưng thẻ `02/09/1945` vẫn hiện trên hình); `segments.py check: not run` (dự án `vidkit` dùng `scenes.json`); `c2pa = 0` | 🟢 Đạt |
| **Bản đồ động & Tự hiểu khi tắt tiếng (`RULE-08-MAP-CHECK`)** | 100% shot bản đồ (`map-journey`) có chuyển động thấy rõ qua các frame liên tiếp và đọc hiểu trọn ý khi tắt tiếng | `S11` (`32s–39s`, `sheet_03`–`sheet_04`): cú hạ + vẽ 2 tuyến Ấn Độ & Vân Nam tới Sài Gòn rõ nét; `S14` (`44s–52s`, `sheet_04`–`sheet_05`): cung võng Pháp → Đông Dương + 2 vùng sáng `CẤM 1916` / `MỞ BÁN` rõ chữ, nền đen liền khối (``pan-and-tilt-reveal` + `night-grade``), `graticule: false` | 🟢 Đạt |
| **Chống lỗi chồng Phụ đề & Thẻ chữ (`RULE-08-SAFE-ZONE`)** | Chỉ có 1 lớp phụ đề hiển thị (đã đổi tên `.srt` rời thành `*_CC_youtube.srt`); `0` chuỗi thẻ chữ `info-card` lặp lời thoại | Đã đổi tên `build/indochina-opium-smoking-set-2026-vi.srt` → `indochina-opium-smoking-set-2026-vi_CC_youtube.srt`; `S24` (`question-card`, `y = 0.68`) & `S25` (`end-card`) tắt phụ đề (`subtitles: false`), không chồng chữ; kiểm UI app thực tế chờ Owner ở §4 | 🟢 Đạt |

---

## 2. Bảng Kiểm Kỹ thuật Âm thanh (AI Acoustic Probe Audit — `RULE-08-AUDIO-COMPLIANCE`)

<!-- REQUIRED: AUDIO_SPECS_TABLE -->
| Tiêu chuẩn kiểm tra | Quy chuẩn bắt buộc | Kết quả đo thực tế (`AU-1..AU-5`) | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Độ to tổng thể (`AU-1` Integrated Loudness)** | **`-14.0 LUFS (±1.0 LUFS)`** | **`-14.3 LUFS`** (`PASS`) | 🟢 Đạt |
| **Đỉnh âm lượng thực (`AU-2` True Peak)** | **`≤ -1.0 dBFS`** | **`-1.2 dBTP`** (`PASS`) | 🟢 Đạt |
| **Biên độ & Độ sạch (`AU-3` LRA / `AU-4` Clipping)** | Không rè, không clipping (`none`) | `LRA = 3.8 LU` (`AU-3 INFO`); không có đỉnh quá ngưỡng `-1.0 dBTP` | 🟢 Đạt |
| **Khoảng lặng, Room Tone & Nhịp nhạc (`AU-5`)** | Giữ Room Tone `~ -36 dB` (không Dead Air `0.00 s`); đúng trần khoảng lặng Format Profile; có Sonic Hook `0–2s` (Short) | `AU-5 = 0.00 s` (`PASS`, `SFX-06` gõ sứ tại `0.15 s` + `BGM-02` fade-in `0.4 s`); `AU-4 = none` (`0` khoảng lặng `>= 0.8 s` giữa lời thoại); `1` khoảng lặng chủ đích `~1.0 s` cuối `SC-8` (`--before-last 0.78` + `0.223 s` đuôi clip) giữ `SFX-25` `-36 dB`; `BGM-02 → BGM-09 → BGM-12` đúng 3 chặng; `0` SFX trên thẻ `end-card` (`D-156`) | 🟢 Đạt |

---

## 3. Kiểm tra Đạo đức Giữ chân & Gói Xuất bản (`Publish-Pack.md` — `RULE-08-PACKAGING-CONTINUITY`)

<!-- REQUIRED: PUBLISH_PACK_AUDIT -->
- [x] **Khớp Packaging Tầng 1 (`Packaging-to-Opening Continuity`):** 3 phương án tiêu đề (`<= 55` ký tự: `50`, `49`, `54` ký tự, không khuôn AI) kế thừa từ `01_EDITORIAL_DIRECTION.md` §2; ảnh bìa chọn khung `0–2 s` (cận đôi chén sứ trắng trên khay bạc, không lộ ống tẩu).
- [x] **Sạch mã nội bộ trong khối Copy-Paste:** Toàn bộ khối `Caption` (§2.1) và `Pinned Comment` (§2.4) trong `Publish-Pack.md` và `Episode-Research-Notes.md` đã **xóa 100% mã hệ thống nội bộ (`[SRC-nn]`, `[F-01]`, `VD-nn`)**, giữ nguyên tên nguồn học thuật/lưu trữ tự nhiên và giới hạn `U-01`.
- [x] **Ảnh bìa / Thumbnail & Màn hình kết:** Thẻ kết `end-card` ở `96.4–98.6 s` (`sheet_10.png`) hiển thị rõ 2 lớp + `"Giọng đọc: AI"` + thanh theo dõi; chọn cover trực tiếp từ khung `0–2 s` trên TikTok theo `Publish-Pack.md` §2.2.
- [x] **Sản phẩm bàn giao đặc thù của ngách (`[QG8-CRIT-6]`):** Đã lập [`Episode-Research-Notes.md`](publish/Episode-Research-Notes.md) sạch mã nội bộ, kiểm tra `c2pa = 0` và khai báo AI đầy đủ theo `CH-5` / `CH-9` / `D-156`.

---

## 4. Kiểm tra Thực tế trên Thiết bị Di động của Owner (`RULE-08-MOBILE-SCREEN` — Chỉ Owner tích tại `🔴 HG-3`)

<!-- REQUIRED: MOBILE_CHECKLIST -->
> **Quy tắc bắt buộc:** Trợ lý AI không nghe được loa điện thoại và không cầm được thiết bị thật nên **bắt buộc để trống `[ ]` mục này khi bàn giao**. Chỉ Owner mới được đánh dấu sau khi kiểm trên điện thoại thật.

- [ ] **Xem trên màn hình điện thoại thật (cầm cách mắt 30–40 cm):** Hình ảnh sắc nét, chữ trên hình và phụ đề đọc rõ, không mỏi mắt.
- [ ] **Kiểm tra vùng che giao diện thật (App UI Safe Zone):** Không có phụ đề, nhãn nguồn hay chi tiết quan trọng nào bị thanh tiêu đề, nút Like/Comment/Share của TikTok che khuất.
- [ ] **Nghe qua loa ngoài điện thoại thật:** Giọng đọc rõ từng chữ (đặc biệt phát âm `San-tan Đê-cua Ga-tanh`, `Paris`, `công quản`, `môn bài`, `cỗ máy thu ngân`), BGM không lấn giọng, tiếng động (`SFX-06`, `SFX-01`, `SFX-02`, `SFX-04`, `SFX-48`) không chói gắt, khoảng lặng `1.0 s` cuối `B08` tự nhiên.
- [ ] **Cảm nhận nhịp giữ chân toàn bài:** Cú mở `0–3 s` và các điểm chuyển chặng giữ được sức hút đến giây cuối.

---

## 5. Rà soát Khớp nối Cổng QG-8 & Nghiệm thu `🔴 HG-3` (1:1 Rule Binding)

<!-- REQUIRED: QG8_EVALUATION_CHECKLIST, OWNER_HG3_BLOCK -->
- [x] `[QG8-CRIT-1]` (`[RULE-08-ENGINEERING-FIDELITY]`): `video-check` & `video-build --lint-only` đạt `0` lỗi / `0` cảnh báo; master `.mp4` dựng ở `1080×1920`, `30 fps`, H.264/AAC (`2,958` frames, `0` dropped frames); đã đóng toàn bộ mục `chờ giọng` / `chờ dựng` kỹ thuật từ `07_REVIEW_REPORT.md` (trừ đánh giá phát âm & độ đọc bằng mắt trên điện thoại của Owner tại `🔴 HG-3`).
- [x] `[QG8-CRIT-2]` (`[RULE-08-AUDIO-COMPLIANCE]`): Đo thực tế `Integrated Loudness = -14.3 LUFS`, `True Peak = -1.2 dBTP`, `AU-5 = 0.00 s`, `AU-4 = none`; `1` khoảng lặng `1.0 s` giữ `SFX-25` `-36 dB`, `0` SFX ở `end-card` (`D-156`).
- [x] `[QG8-CRIT-3]` (`[RULE-08-SAFE-ZONE]`): `40` dòng phụ đề khớp kịch bản và pause clip (`video-subtitles --clips`), đổi tên sidecar `*_CC_youtube.srt`, tắt phụ đề trên `S24` & `S25` (`subtitles: false`).
- [x] `[QG8-CRIT-4]` (`[RULE-08-MAP-CHECK]` & Contact-Sheet Audit): Đã soi đủ **10/10 contact sheet 1s & 4/4 storyboard của `review-video/scripts/probe.py --step 1.0`** (`1` `FLAG` `TE-4` thiếu tag primaries/transfer BT.709 từ encoder; `4` `REVIEW` `VI-2`, `TX-1`, `TX-2`, `TX-3` và 2 lưu ý `thấp` đã giải trình theo từng frame; `segments.py check: not run` do dùng `scenes.json`); cả 2 bản đồ `map-journey` (`S11`, `S14`) chuyển động mượt và tự hiểu khi tắt tiếng.
- [x] `[QG8-CRIT-5]` (`[RULE-08-PACKAGING-CONTINUITY]`): `Publish-Pack.md` khớp `01_EDITORIAL_DIRECTION.md` §2, tiêu đề `<= 55` ký tự, mô tả và bình luận ghim sạch 100% mã nội bộ (`D-053`).
- [x] `[QG8-CRIT-6]` (`Step 5 Niche Publishing Deliverables`): Đủ `Episode-Research-Notes.md`, thẻ kết `end-card` ghi `"Giọng đọc: AI"`, `c2pa = 0`.
- [x] `[QG8-CRIT-7]` (`Continuous Full-Export Film Audit`): `N/A — Bản ngắn 9:16`.
- [ ] `[QG8-CRIT-8]` (`[RULE-08-MOBILE-SCREEN]`, `[RULE-08-HUMAN-GATE-3]`): Chờ Owner kiểm tra thực tế trên điện thoại (§4) và ký duyệt `PASS 🔴 HG-3` trước khi đăng tải công khai.

### Khối Ký duyệt Cổng cứng `🔴 HG-3` (Owner Final Sign-off)
- [ ] Đã kiểm tra trên điện thoại thật và phê duyệt bản dựng `.mp4` cùng `Publish-Pack.md` để đăng tải công khai.
- **Ý kiến chỉ đạo của Owner:** [Ghi nguyên văn nghiệm thu phát hành]
- **Ngày duyệt:** [YYYY-MM-DD]
- **Người duyệt:** Nathan Tran
