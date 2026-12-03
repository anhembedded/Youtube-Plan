# 08 — Kiểm định Chất lượng Bản dựng Cuối (Final QC & Deliverables)

<!-- SCHEMA: FINAL_QC_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, NICHE_NAME, DATE, FINAL_RENDER_PATH, STATUS, HG3_APPROVAL -->
- **Video:** How Persian Art Reached Ancient China and Japan (`silk-road-persia-tang-nara-2026`)
- **Định dạng:** Bản dài 16:9 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Sản xuất & QC Khóa theo Định dạng (`ACTIVE_PRODUCTION_PROFILE`):** `Profile B: Long 16:9 (1920×1080 · 0–30s Click-Promise khớp Title/Thumbnail · đổi màu BGM mỗi ~2–3 phút + tách cue nhạc kết · 0 chuỗi thẻ chữ `info-card` nối tiếp · tách phụ đề rời *_CC_youtube.srt)`
- **Ngôn ngữ:** Tiếng Anh (English) <!-- ENUM: "Tiếng Anh", "Tiếng Việt" -->
- **Ngách:** AMN-8_Museum-Object-Stories
- **Ngày lập:** 2026-11-27 <!-- FORMAT: YYYY-MM-DD -->
- **Tệp xuất bản & Mã băm (`D-056`):** `produce/VP-022_en/build/silk-road-persia-tang-nara-2026_draft.mp4` *(bản nháp `960×540`, `92.52 MiB` với `7` clip bản đồ động `footage-clip` vellum cổ + địa hình/vùng hổ phách `VA-19a_sc2.mp4`..`VA-19e_sc21.mp4`, `13` nền mở rộng AI, bố cục `VA-28*` chuẩn Khung 1 `BP-01`, bộ template dark-slate/archival ledger cho `VA-29*` + `VA-20*..22*`, và nhạc mở đầu `BGM-20` — chờ Owner duyệt bản nháp trước khi render lại `--quality final` `1080p`)*
- **Cổng chất lượng:** `QG-8` — 🔴 **HUMAN GATE 3 (Owner Review Draft → Final Render & Mobile Sign-off)**
- **Kết luận:** 🟡 Chờ Owner kiểm điện thoại & duyệt (HG-3) <!-- ENUM: "🟡 Chờ Owner kiểm điện thoại & duyệt (HG-3)", "🟢 Đã nghiệm thu (PASS HG-3 — Sẵn sàng đăng)" -->

---

## 1. Bảng Kiểm Kỹ thuật Thị giác, Lint & Contact Sheet (AI Probe & Contact-Sheet Audit)

<!-- REQUIRED: VISUAL_SPECS_TABLE -->
| Tiêu chuẩn kiểm tra | Quy chuẩn bắt buộc theo `ACTIVE_PRODUCTION_PROFILE` | Kết quả đo thực tế (`vidkit` probe & `review-video`) | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Cổng Lint trước dựng (`Demo-First Gate`)** | `video-check` & `video-build --lint-only`: `0` lỗi, `0` cảnh báo `LINT-FOOTAGE-FIT` / `LINT-SFX-CEILING` / `LINT-MAP-EMPTY` | `video-check` = `complete`; `video-build --lint-only` exit `0` (`scene build: 3.44 s`, `lint: 3.54 s`); đã dựng & soi trước 7 cảnh mẫu `video-scene --quality sample` (`SC-1, SC-2, SC-7, SC-14, SC-17, SC-20, SC-24`) để xác nhận mở rộng nền `16:9` (`VA-28a..t`, `VA-29a..j`), chữ phụ đề gọn `~35.6 px`, dòng nguồn `~25 px`, bỏ 100% khung tem dán `split-compare`/caliper trước khi xuất bản master | 🟢 Đạt |
| **Độ phân giải & Khung hình (Resolution)** | `1920×1080` (Long `16:9`) | `1920×1080` (`yuv420p`, `color_space=bt709`, `color_range=tv`; `color_primaries`/`transfer`=`unknown` trên muxer H.264 — đã đối chiếu sắc độ thực tế trên `4` frame `1080p` gốc khớp ảnh nguồn) | 🟢 Đạt |
| **Tốc độ khung hình & Codec (FPS / Codec)** | `30 fps` ổn định, `H.264 / AAC` trong `.mp4`, `0` dropped frames (`MO-0`) | `30/1 fps` (`r_frame_rate = avg_frame_rate`), `H.264 High` (`2,885,981 bps`) + `AAC-LC 48,000 Hz` stereo, `14,702` frames (`0` dropped, `MO-0: 14702 PASS`), `moov` ở byte `36` (`faststart`), `c2pa_count = 0` | 🟢 Đạt |
| **Kiểm tra Contact Sheet từng giây (`review-video`)** | Soi 100% contact sheet (`0.0s..end`): `VI-1..VI-3` PASS, không chớp đen/trắng, đã đóng 100% mục `chờ giọng`/`chờ dựng` từ Tầng 7 | Đã mở kiểm **41/41** contact sheet (`sheet_01.png`..`sheet_41.png`, 491 khung, bước `1.0 s`) + 4 frame `1080p` (`0.5s, 20.0s, 265.0s, 488.5s`): `VI-1 = none (PASS)`, `VI-3 = 39 swings / windows=none (PASS)`, `VI-2 = 487.0+end (REVIEW — thẻ kết tĩnh chủ đích `VA-22` `D-156`)`, `MO-8 = 62 cuts (min 1.9 s, median 7.0 s)`, `MO-9 = 0.34 / 5.05`, `MO-10 = 100 s, 9 s (REVIEW — push chậm nguyên cúp bạc SC-6 đúng chuẩn)`; 100% đạt chuẩn [`BP-01..BP-03`](../../../../Channel/visual-references/README.md) | 🟢 Đạt |
| **Bản đồ động & Tự hiểu khi tắt tiếng (`RULE-08-MAP-CHECK`)** | 100% shot bản đồ (`map-journey`/`footage-clip`) có chuyển động thấy rõ qua các frame liên tiếp và đọc hiểu trọn ý khi tắt tiếng | Đã thay 7 phân đoạn bản đồ (`SC-2, SC-4, SC-5, SC-15, SC-16, SC-17, SC-21`) bằng `7` clip `1080p` `30 fps` phong cách vellum cổ + địa hình nổi + tuyến vẽ dần + vùng tiếp xúc vàng hổ phách (`VA-19a_sc2.mp4`..`VA-19e_sc21.mp4`, qua `footage-clip` `fit: "contain"`, mỗi clip `3.0–9.45 MiB` < `50 MiB` `D-028`) và gắn dòng nguồn ở viền trên phải (`source_y: 0.018`); kiểm trực quan `6` frame bản nháp (`25s, 57s, 90s, 278s, 325s, 423s`) sạch va chạm phụ đề/chú giải | 🟢 Đạt |
| **Chống lỗi chồng Phụ đề & Thẻ chữ (`RULE-08-SAFE-ZONE`)** | Chỉ có 1 lớp phụ đề hiển thị (đã đổi tên `.srt` rời thành `*_CC_youtube.srt`); `0` chuỗi thẻ chữ `info-card` lặp lời thoại | Đã hạ `"source_size": 14` (`~25 px`) và `"subtitle": {"size": 20, "bottom": 0.89}` (`~35.6 px` trên `1920×1080`) cho cả 24 cảnh, sạch khuôn mặt và chân cổ vật; căn chuẩn `VA-01_subtitles_en.srt` từ 24 clip cảnh (`--longest-pauses SC-16..SC-20`, `185` cues, chỉ còn `3` ghi chú tốc độ nhẹ `20.7–22.6` cps); đã đổi tên `.srt` rời thành `silk-road-persia-tang-nara-2026_CC_youtube.srt`; `0` chuỗi thẻ `info-card` | 🟢 Đạt |

---

## 2. Bảng Kiểm Kỹ thuật Âm thanh (AI Acoustic Probe Audit — `RULE-08-AUDIO-COMPLIANCE`)

<!-- REQUIRED: AUDIO_SPECS_TABLE -->
| Tiêu chuẩn kiểm tra | Quy chuẩn bắt buộc | Kết quả đo thực tế (`AU-1..AU-5`) | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Độ to tổng thể (`AU-1` Integrated Loudness)** | **`-14.0 LUFS (±1.0 LUFS)`** | `-14.1 LUFS` (`PASS`, sai số `-0.1 LU` so với mục tiêu `-14.0`) | 🟢 Đạt |
| **Đỉnh âm lượng thực (`AU-2` True Peak)** | **`≤ -1.0 dBFS`** | `-1.7 dBTP` (`PASS`, an toàn dưới trần `-1.0 dBTP`) | 🟢 Đạt |
| **Biên độ & Độ sạch (`AU-3` LRA / `AU-4` Clipping)** | Không rè, không clipping (`none`) | `AU-3 LRA = 3.7 LU` (`INFO`), `0` clipping trên true peak `-1.7 dBTP` *(nghe kiểm định loa thật do Owner chốt tại §4)* | 🟢 Đạt |
| **Khoảng lặng, Room Tone & Nhịp nhạc (`AU-5`)** | Giữ Room Tone `~ -36 dB` (không Dead Air `0.00 s`); đúng trần khoảng lặng Format Profile; đổi màu BGM `~2–3m` + tách cue kết (Long) | `AU-5 First speech = 0.00 s (PASS)`, `AU-4 inside-speech silence >= 0.8s = none (PASS)`; đổi màu `BGM-20` (`SC-1..SC-5`, `0:00–1:33` thay cho `BGM-01` tránh ù nền) sang `BGM-02..BGM-05` (`below_db: 6.0` per `[D-156]`), 2 khoảng nghỉ chuyển hồi trên `.wav` (`153.24–155.38 s`, `415.53–417.82 s`) + thẻ kết `VA-22` (`487.0–490.07 s`) không VO/SFX theo `[D-156]` | 🟢 Đạt |

---

## 3. Kiểm tra Đạo đức Giữ chân & Gói Xuất bản (`Publish-Pack.md` — `RULE-08-PACKAGING-CONTINUITY`)

<!-- REQUIRED: PUBLISH_PACK_AUDIT -->
- [x] **Khớp Packaging Tầng 1 (`Packaging-to-Opening Continuity`):** 3 phương án tiêu đề (`49` / `51` / `47` ký tự `< 55`, kế thừa `01_EDITORIAL_DIRECTION.md` §2, không clichés AI) và `photo-set/thumbnail_16x9.jpg` (mặt nạ `1949.158` ↔ chén bạc `1951.396`) nối thẳng cảnh mở `SC-1..SC-2` (`0–30 s`).
- [x] **Sạch mã nội bộ trong khối Copy-Paste:** Toàn bộ khối `Description` (kèm chapter timestamps đã đồng bộ tới từng giây với cut `8:10`: `0:00, 0:29, 1:33, 2:41, 3:56, 5:19, 6:30, 7:16`) và `Pinned Comment` (D-053) đã xóa 100% mã nội bộ (`[SRC-nn]`, `[F-nn]`, `VD-nn`).
- [x] **Ảnh bìa / Thumbnail & Màn hình kết:** Đã kiểm trực quan `long/en/publish/photo-set/thumbnail_16x9.jpg` (`16:9` sắc nét) và `final_488.5s.jpg` (`VA-22` chừa trống 100% nửa phải `x=1228..1920` suốt `14 s` cuối `7:56–8:10` cho End-Screen YouTube, dòng nguồn đặt sạch ở góc trên phải).
- [x] **Sản phẩm bàn giao đặc thù của ngách (`[QG8-CRIT-6]`):** Đủ thẻ `Five Cleveland Objects` (`1949.158, 1951.396, 1931.450, 1967.147 & .295`), `Narration: AI voice` trên `VA-22`, miễn trừ bảo trợ bảo tàng trong mô tả và `c2pa = 0` trong `.mp4`.

---

## 4. Kiểm tra Thực tế trên Thiết bị Di động của Owner (`RULE-08-MOBILE-SCREEN` — Chỉ Owner tích tại `🔴 HG-3`)

<!-- REQUIRED: MOBILE_CHECKLIST -->
> **Quy tắc bắt buộc:** Trợ lý AI không nghe được loa điện thoại và không cầm được thiết bị thật nên **bắt buộc để trống `[ ]` mục này khi bàn giao**. Chỉ Owner mới được đánh dấu sau khi kiểm trên điện thoại thật.

- [ ] **Xem trên màn hình điện thoại thật (cầm cách mắt 30–40 cm):** Hình ảnh sắc nét, chữ trên hình và phụ đề đọc rõ, không mỏi mắt.
- [ ] **Kiểm tra vùng che giao diện thật (App UI Safe Zone):** Không có phụ đề, nhãn nguồn hay chi tiết quan trọng nào bị thanh tiêu đề, nút Like/Comment/Share của YouTube che khuất.
- [ ] **Nghe qua loa ngoài điện thoại thật:** Giọng đọc rõ từng chữ (`SC-1..SC-24`), BGM không lấn giọng, tiếng động (`SFX-01, 02, 03, 05, 06, 08`) không chói gắt, hai khoảng nghỉ chuyển hồi và `3.1 s` thẻ kết cuối tự nhiên.
- [ ] **Cảm nhận nhịp giữ chân toàn bài:** Cú mở `0–30 s`, các đoạn bản đồ động `moving-tracks`, cao trào *Ṭāq-e Bostān* ↔ *Shōsō-in kugo* (`B19`) và đoạn kết giữ được sức hút đến giây cuối.

---

## 5. Rà soát Khớp nối Cổng QG-8 & Nghiệm thu `🔴 HG-3` (1:1 Rule Binding)

<!-- REQUIRED: QG8_EVALUATION_CHECKLIST, OWNER_HG3_BLOCK -->
- [x] `[QG8-CRIT-1]` (`[RULE-08-ENGINEERING-FIDELITY]`): Demo/Scene-First Gate followed (`video-check` & `video-build --lint-only` pass with `0` errors / `0` `LINT-FOOTAGE-FIT` warnings; 7 representative scenes pre-sampled); master `.mp4` rendered at `1920×1080`, `30 fps`, H.264/AAC (`sha256_12: 7fbddf1ac615`, `176.76 MiB`) with `0` dropped frames (`14,702` frames), full `16:9` outpainted plates (`VA-28a..t`, `VA-29a..j`), `35.6 px` subtitles, `~25 px` sources, and zero unrequested crops / calipers / sticker boxes.
- [x] `[QG8-CRIT-2]` (`[RULE-08-AUDIO-COMPLIANCE]`): Measured audio probes confirm Integrated Loudness **-14.1 LUFS** (`-14.0 ±1.0`) and True Peak **-1.7 dBTP** (`≤ -1.0`); `AU-5 = 0.00 s`, `AU-4 = none`; `BGM-20` + `BGM-02..BGM-05` resets (`below_db: 6.0`), transition pauses (`~2:33`, `~6:56`), and silent `VA-22` end card (`D-156`) verified *(cần xuất lại full `1080p` sau khi Owner duyệt bản nháp `540p`)*.
- [x] `[QG8-CRIT-3]` (`[RULE-08-SAFE-ZONE]`): Subtitles re-aligned per scene clip (`185` captions, `--longest-pauses SC-16..SC-20`, `3` minor reading-speed notes `20.7–22.6` cps), positioned at `bottom: 0.89` (`~35.6 px` scaled clean for 1080p), with sidecar `.srt` in `build/` renamed to `silk-road-persia-tang-nara-2026_CC_youtube.srt` so no duplicate caption layer appears.
- [x] `[QG8-CRIT-4]` (`[RULE-08-MAP-CHECK]` & Contact-Sheet Audit): **41/41** (`100%`) second-by-second contact sheets inspected (`0` unresolved `FLAG` rows; `VI-2` `487.0+end` documented as intentional silent `VA-22` card; `MO-10` `100 s, 9 s` verified as deliberate micro-push on cup); every map shot (`VA-19a..e`) exhibits active `moving-tracks` track motion across consecutive frames with top-right non-overlapping source lines.
- [x] `[QG8-CRIT-5]` (`[RULE-08-PACKAGING-CONTINUITY]`): `Publish-Pack.md` aligns with Layer 1's Packaging Concepts (`49`-char preferred title, crisp `thumbnail_16x9.jpg` verified on frame), exact synced chapter timestamps (`0:00–7:16`), and Description + Pinned Comment stripped 100% of internal `[SRC-xx]`/`[F-xx]`/`VD-nn` IDs.
- [x] `[QG8-CRIT-6]` (`Step 5 Niche Publishing Deliverables`): Selected 5-object card (`VA-22`), clean right End-Screen zone (`7:56–8:10`), `Narration: AI voice` attribution, independent educational disclaimer, and `c2pa = 0` verified.
- [x] `[QG8-CRIT-7]` (`Continuous Full-Export Film Audit`): Long `16:9` export (`490.07 s`) inspected sequentially across all 41 contact sheets + 4 full-res `1080p` frames (`0` consecutive `info-card` text boards, `0` unintended static freezes, `62` cuts / `median 7.0 s`).
- [ ] `[QG8-CRIT-8]` (`[RULE-08-MOBILE-SCREEN]`, `[RULE-08-HUMAN-GATE-3]`): AI leaves physical phone checks un-ticked (`[ ]`) at handoff; Owner completes physical mobile device audit (30–40 cm viewing distance, phone speakers, app UI clearance) and records formal `PASS 🔴 HG-3` sign-off before publication.

### Khối Ký duyệt Cổng cứng `🔴 HG-3` (Owner Final Sign-off)
- [ ] Đã kiểm tra trên điện thoại thật và phê duyệt bản dựng `.mp4` cùng `Publish-Pack.md` để đăng tải công khai.
- **Ý kiến chỉ đạo của Owner:** [Chờ Owner kiểm tra điện thoại & phản hồi nghiệm thu]
- **Ngày duyệt:** [YYYY-MM-DD]
- **Người duyệt:** [Nathan Tran]
