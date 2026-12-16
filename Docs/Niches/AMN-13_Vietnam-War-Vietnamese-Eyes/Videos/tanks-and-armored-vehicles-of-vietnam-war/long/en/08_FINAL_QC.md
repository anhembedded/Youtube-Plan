# 08 — Kiểm định Chất lượng Bản dựng Cuối (Final QC & Deliverables — Long 16:9)

<!-- SCHEMA: FINAL_QC_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, NICHE_NAME, DATE, FINAL_RENDER_PATH, STATUS, HG3_APPROVAL -->
- **Video:** The Tanks and Armored Vehicles of the Vietnam War (`tanks-and-armored-vehicles-of-vietnam-war`)
- **Định dạng:** Bản dài 16:9 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Sản xuất & QC (`ACTIVE_PRODUCTION_PROFILE`):** [`Profile B: Long 16:9`](../03_DIRECTOR_BLUEPRINT.md)
- **Ngôn ngữ:** Tiếng Anh (English) <!-- ENUM: "Tiếng Anh", "Tiếng Việt" -->
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-16 <!-- FORMAT: YYYY-MM-DD -->
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.0` · `UPSTREAM_VERSIONS: 01 v1.1, 02 v1.1, 03 v1.1, 04 v1.1, 05 v1.0, 06 v1.4, 07 PASS` · `LAST_VALIDATED: 2026-12-16`
- **Tệp xuất bản & Mã băm (`D-056`):** `produce/VP-042_en/build/tanks-and-armored-vehicles-of-vietnam-war.mkv` (`sha256_12: 08b76728eb8c`, `14,055` frames, `468.50 s` / `7:48.50`, `109.77 MiB` / `115,098,791 bytes`, `c2pa = 0`)
- **Cổng chất lượng:** `QG-8` — 🔴 **HUMAN GATE 3 (Owner Physical Mobile Sign-off)**
- **Kết luận:** 🟡 Chờ Owner kiểm điện thoại & duyệt (HG-3) <!-- ENUM: "🟡 Chờ Owner kiểm điện thoại & duyệt (HG-3)", "🟢 Đã nghiệm thu (PASS HG-3 — Sẵn sàng đăng)" -->

---

- **Container/subtitle verification (D-185):** `matroska,webm` (`.mkv`), soft track `subrip eng default=1 forced=0` (`cues=185 of 185 PASS`), `0` phụ đề đốt cứng trên ảnh (`burned=false`); sidecar SRT rời đồng bộ tại `produce/VP-042_en/build/tanks-and-armored-vehicles-of-vietnam-war.srt` (`11,540 bytes`, `srt_sha256_12: 915ef2e49888`). Kiểm tra bật/tắt track trên player & điện thoại chờ Owner `HG-3`.
- **Audio-to-script evidence:** `70/70` takes `Chuck Miller` (`eleven_v4`, voice `HIGUfNOdjuWQwwapnTRW`, measured `384.08 s`, từng hash khóa trong `produce/VP-042_en/build-manifest.json`), đối khớp `100%` với `long/en/05_SCRIPT.md` (`v1.0`, `931` đơn vị đọc / `846` token cách trắng); `185` cues SRT khớp trọn mạch `T01..T70` (`0` sai tên xe/địa danh VN, `0` từ cấm `"tiny tank"` hay `"The Thing"`, giữ nguyên khoảng chuyển trung tính `2.0 s` trước Ấp Bắc & Sheridan `15/2/1969`). Verdict: **PASS**.

## 1. Bảng Kiểm Kỹ thuật Thị giác, Lint & Contact Sheet (AI Probe & Contact-Sheet Audit)

<!-- REQUIRED: VISUAL_SPECS_TABLE -->
| Tiêu chuẩn kiểm tra | Quy chuẩn bắt buộc theo `ACTIVE_PRODUCTION_PROFILE` | Kết quả đo thực tế (`vidkit` probe & `review-video`) | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Cổng Lint trước dựng (`Demo-First Gate`)** | `video-check` & `video-build --lint-only`: `0` lỗi, `0` cảnh báo `LINT-FOOTAGE-FIT` / `LINT-SFX-CEILING` / `LINT-MAP-EMPTY` | `video-check VP-042_en` -> `complete` (`0` problems); `video-build --lint-only` -> `exit 0` (`phase scene build 12.99 s + lint 0.05 s`); final build lint `0.07 s`, `0` warnings. | 🟢 Đạt |
| **Độ phân giải & Khung hình (Resolution)** | `1920×1080` (Long `16:9`) | `1920×1080` (`16:9`), `DAR 4:3` & `16:9` trên nền `#0E1217` sạch `side-blur`, toàn cảnh `11` cảnh rộng `<= 1.045x` theo `MO-13`. | 🟢 Đạt |
| **Tốc độ khung hình & Codec (FPS / Codec)** | `30 fps` ổn định, `H.264 / AAC` trong `.mkv`, `0` dropped frames (`MO-0`) | `468.50 s` (`7:48.50`, `14,055` frames @ `30.00 fps`, `h264_qsv`, `MO-0: 14055`, `109.77 MiB` ở `build/` ngoài git theo `D-056`). | 🟢 Đạt |
| **Kiểm tra Contact Sheet từng giây (`review-video`)** | Soi 100% contact sheet (`0.0s..end`): `VI-1..VI-3` PASS, khung nghi vấn đọc `video-frame --info` | Đã mở kiểm **40/40 tấm** `sheet_01.png .. sheet_40.png` (`469` khung bước `1 s`): `VI-3 flash = 6 swings / windows=none PASS`. `VI-1` chỉ còn `453.5–453.7 s` (`0.20 s` chuyển tối có chủ đích giữa `S34 Selected Sources` fade out & `S35 End Screen` `soft-open`, đã kiểm `sheet_38..40` + `t0458.000.png` sáng rõ). `VI-2 / MO-10` chỉ là giữ khung có chủ đích trên thẻ chia 3 (`S04`), 3 bản đồ Natural Earth (`S11/S25/S29`), `S34` (`11 s`) & `S35` (`15 s`). | 🟢 Đạt |
| **Máy, lint bố cục, âm thanh từng cảnh (`vidkit`)** | `video-doctor` sạch `FLAG` liên quan; `video-build --lint-only` sạch; `video-sound` đã đọc | `video-doctor --project VP-041/VP-042_en`: `11/12 PASS` (cờ duy nhất `ENV-3 Pillow raqm` cho tiếng Việt có dấu — **không ảnh hưởng** tập `EN`). `video-sound`: mọi cảnh `S01..S35` `silence: none`; sau chỉnh `bgm-11-close` (`9.0 -> 15.0 dB`), `S33a/b v-m = 13.4 dB`, `S35 v-m = 10.1 dB`. | 🟢 Đạt |
| **Bản đồ tự hiểu khi tắt tiếng (`RULE-08-MAP-CHECK`)** | Bản đồ làm rõ ý định khi tắt tiếng, nhãn và nguồn đọc được | Kiểm `S11` (`sheet_09`: `Regiment 202`), `S25` (`sheet_24–25`: `Lang Vei / Se Pon`), `S29` (`sheet_29–30`: `Ben Hai / Quang Tri`): cả 3 bản đồ Natural Earth `3` stage đều hiển thị pin, nhãn giải thích, nguồn và `Hoang Sa / Truong Sa` sắc nét khi tắt tiếng. | 🟢 Đạt |
| **Chống lỗi chồng Phụ đề & Thẻ chữ (`RULE-08-SAFE-ZONE`)** | Long không burn-in, soft track `default=1 forced=0`; sạch `Selected Sources` & vùng `End Screen` | `DL-1..3 PASS` (`matroska,webm`, `subrip eng default=1 forced=0`, `cues=185/185`), `TX-1..4 PASS` (`over=none`, `long=none`, `lines>2=none`, `short=none`, `460.2 vs 468.5`). `S34` (`442.5–453.5 s`) chữ thoáng dễ đọc; `S35` (`453.5–468.5 s`) cột trái `WHERE THEY STOOD` + vùng phải halo sạch cho nút YouTube End Screen. | 🟢 Đạt |

---

## 2. Bảng Kiểm Kỹ thuật Âm thanh (AI Acoustic Probe Audit — `RULE-08-AUDIO-COMPLIANCE`)

<!-- REQUIRED: AUDIO_SPECS_TABLE -->
| Tiêu chuẩn kiểm tra | Quy chuẩn bắt buộc | Kết quả đo thực tế (`AU-1..AU-5`) | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Độ to tổng thể (`AU-1` Integrated Loudness)** | **`-14.0 LUFS (±1.0 LUFS)`** | **`-14.5 LUFS`** (`PASS`) | 🟢 Đạt |
| **Đỉnh âm lượng thực (`AU-2` True Peak)** | **`≤ -1 dBTP`** | **`-1.0 dBTP`** (`PASS` sau khi hạ `bgm-11-close` xuống `-15 dB` dứt điểm spike `-0.9 dBTP` ở `458.3 s`; segment max `-1.5 dB`) | 🟢 Đạt |
| **Biên độ & Độ sạch (`AU-3` LRA / `AU-4` Clipping)** | Không rè, không clipping (`none`) | **`LRA = 5.6 LU`** (`INFO`), **`AU-4 silence = none` (`PASS`)**, `0` clipping | 🟢 Đạt |
| **Khoảng lặng, Room Tone & Nhịp nhạc (`AU-5`)** | Khớp cue đã duyệt và không có khoảng lặng ngoài ý đồ | `AU-5 first speech = 0.00 s` (`T01` vào `1.50 s`), ngắt chuyển tông trung tính `2.00 s` trước Ấp Bắc (`S13`), `1.00 s` trước Huế (`S20`), `2.00 s` trước vụ nổ Sheridan (`S24`), `SFX-25` room tone liên tục suốt `468.50 s`, nhạc tắt sạch `S35` fade out `3.5 s`. | 🟢 Đạt |

---

## 3. Kiểm tra Đạo đức Giữ chân & Gói Xuất bản (`Publish-Pack.md` — `RULE-08-PACKAGING-CONTINUITY`)

<!-- REQUIRED: PUBLISH_PACK_AUDIT -->
- [x] **Khớp Packaging Tầng 1 & Blueprint (`Packaging-to-Opening Continuity`):** 3 phương án tiêu đề (`49 / 48 / 46` ký tự, `< 60` ký tự chuẩn di động/desktop, `0` công thức AI hay thổi phồng) & 3 thumbnail `1920×1080` nối trực tiếp với `PACKAGING-LOCKED` và cửa mở `VF-11` / `S04b`.
- [x] **Sạch mã nội bộ trong khối Copy-Paste:** Toàn bộ khối `Description`, `Pinned Comment` (`D-053`) trong [`publish/Publish-Pack.md`](publish/Publish-Pack.md) & [`publish/Episode-Research-Notes.md`](publish/Episode-Research-Notes.md) đã kiểm sạch **100% mã nội bộ (`[SRC-nn]`, `[F-nn]`, `VA-nn`, `VF-nn`, `Bnn`, `VD-nn`)**.
- [x] **Ảnh bìa / Thumbnail & Màn hình kết:** Đã xuất & mở kiểm mắt đủ `3` biến thể `1920×1080` ([`thumbnail_1_fleet-armor.jpg`](publish/thumbnail_1_fleet-armor.jpg), [`thumbnail_2_six-gun-ontos.jpg`](publish/thumbnail_2_six-gun-ontos.jpg), [`thumbnail_3_mud-and-steel.jpg`](publish/thumbnail_3_mud-and-steel.jpg) + `thumbnail_16x9.jpg`) tại cả `photo-set/` & `long/en/publish/`, góc dưới phải sạch cho nhãn `7:48`; `S35` giữ trống `2/3` phải cho Native End Screen.
- [x] **Sản phẩm bàn giao đặc thù của ngách (`[QG8-CRIT-6]`):** Đã đồng bộ thẻ `Selected Sources` (`S34`), timecode `Episode-Research-Notes.md` khớp chính xác `0.00–468.50 s`, minh bạch AI `D-033`, `c2pa = 0`, `prepublish.py` `PP-1..PP-15` sạch lỗi (`cut > 50 MiB` ở `build/` ngoài git hợp lệ theo `D-056`).

---

## 4. Kiểm tra Thực tế trên Thiết bị Di động của Owner (`RULE-08-MOBILE-SCREEN` — Chỉ Owner tích tại `🔴 HG-3`)

<!-- REQUIRED: MOBILE_CHECKLIST -->
> **Quy tắc bắt buộc:** Trợ lý AI không nghe được loa điện thoại và không cầm được thiết bị thật nên **bắt buộc để trống `[ ]` mục này khi bàn giao**. Chỉ Owner mới được đánh dấu sau khi kiểm trên điện thoại thật.

- [ ] **Xem trên màn hình điện thoại thật (cầm cách mắt 30–40 cm):** Hình ảnh sắc nét, chữ trên hình và phụ đề bật/tắt `.srt` đọc rõ, không mỏi mắt.
- [ ] **Kiểm tra vùng che giao diện thật (App UI Safe Zone):** Phụ đề mềm không đè lên nhãn góc hay thẻ `Selected Sources` (`S34`); `End Screen` (`S35`) chừa sạch vùng thẻ video & Subscribe.
- [ ] **Nghe qua loa ngoài điện thoại thật:** Giọng đọc `Chuck Miller` rõ ràng, nhạc nền `BGM` không lấn lời (đặc biệt `S33–S35`), các khoảng chuyển tông trung tính đủ nặng.
- [ ] **Trải nghiệm phim đã xuất:** Đối chiếu cửa mở `Ontos`, 3 bản đồ Natural Earth, toàn cảnh rộng và 3 biến thể thumbnail với Blueprint đã duyệt.

---

## 5. Rà soát Khớp nối Cổng QG-8 & Nghiệm thu `🔴 HG-3` (1:1 Rule Binding)

<!-- REQUIRED: QG8_EVALUATION_CHECKLIST, OWNER_HG3_BLOCK -->
- [x] `[QG8-CRIT-1]` (`[RULE-08-ENGINEERING-FIDELITY]`): `video-check` & `video-build --lint-only` (`0` lỗi), master `.mkv` `1920×1080` `30 fps` (`14,055` frames, `0` dropped frames), giữ trọn góc toàn cảnh `MO-13` trên `11` cảnh ảnh.
- [x] `[QG8-CRIT-2]`: `-14.5 LUFS` / `-1.0 dBTP` (`PASS` chuẩn R128) / `LRA 5.6 LU`; `70/70` take `Chuck Miller` khớp nguyên văn kịch bản `05`.
- [x] `[QG8-CRIT-3]` (`[RULE-08-SAFE-ZONE]`): Ảnh sạch `0` burn-in, soft track `subrip eng default=1 forced=0` khớp `185/185` cues `tanks-and-armored-vehicles-of-vietnam-war.srt`.
- [x] `[QG8-CRIT-4]` (`[RULE-08-MAP-CHECK]` & Contact-Sheet Audit): Đã mở kiểm **40/40** contact sheets (`0.0s..468.0s`), 3 bản đồ tự hiểu khi tắt tiếng, `video-doctor`/`video-sound`/lint đã kiểm đủ.
- [x] `[QG8-CRIT-5]` (`[RULE-08-PACKAGING-CONTINUITY]`): [`publish/Publish-Pack.md`](publish/Publish-Pack.md) & `3` thumbnail `16:9` khớp `PACKAGING-LOCKED`, sạch mã nội bộ.
- [x] `[QG8-CRIT-6]` (`Step 5 Niche Publishing Deliverables`): Hoàn tất [`publish/Episode-Research-Notes.md`](publish/Episode-Research-Notes.md), thẻ `Selected Sources` `S34`, `End Screen` `S35`, `0` C2PA.
- [x] `[QG8-CRIT-7]`: Đối chiếu đầy đủ cửa mở `VF-11` -> `S04b`, chuỗi phát hiện đa lực lượng (`U.S.`, `ARVN`, `QĐNDVN`), `[NO-HUMOR ZONE]` và cái kết hậu cần Okinawa / bảo trì.
- [ ] `[QG8-CRIT-8]` (`[RULE-08-MOBILE-SCREEN]`, `[RULE-08-HUMAN-GATE-3]`): Chờ Owner kiểm tra trên thiết bị di động / PC và ký duyệt `🔴 HG-3` trước khi tải Private $\rightarrow$ Public.

### Khối Ký duyệt Cổng cứng `🔴 HG-3` (Owner Final Sign-off)
- [ ] Đã kiểm tra trên điện thoại thật và phê duyệt bản dựng `.mkv` cùng `Publish-Pack.md` để đăng tải công khai.
- **Ý kiến chỉ đạo của Owner:** Chờ Owner phản hồi kiểm điện thoại (`HG-3`)
- **Ngày duyệt:** Chờ duyệt
- **Người duyệt:** Nathan Tran
