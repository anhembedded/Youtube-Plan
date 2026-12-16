# 08 — Kiểm định Chất lượng Bản dựng Cuối (Final QC & Deliverables — Short 9:16)

<!-- SCHEMA: FINAL_QC_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, NICHE_NAME, DATE, FINAL_RENDER_PATH, STATUS, HG3_APPROVAL -->
- **Video:** The Tanks and Armored Vehicles of the Vietnam War — Funnel Short (`tanks-and-armored-vehicles-of-vietnam-war`)
- **Định dạng:** Bản ngắn 9:16 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Sản xuất & QC (`ACTIVE_PRODUCTION_PROFILE`):** [`Profile A: Short 9:16`](../03_DIRECTOR_BLUEPRINT.md)
- **Ngôn ngữ:** Tiếng Anh (English) <!-- ENUM: "Tiếng Anh", "Tiếng Việt" -->
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-16 <!-- FORMAT: YYYY-MM-DD -->
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.0` · `UPSTREAM_VERSIONS: 01 v1.1, 02 v1.1, 03 v1.1, 04 v1.1, 05 v1.0, 06 v1.4, 07 PASS` · `LAST_VALIDATED: 2026-12-16`
- **Tệp xuất bản & Mã băm (`D-056`):** `produce/VP-041_en/build/tanks-and-armored-vehicles-of-vietnam-war.mkv` (`sha256_12: 06cb26b68e16`, `1,764` frames, `58.80 s`, `10.33 MiB` / `10,830,080 bytes`, `c2pa = 0`)
- **Cổng chất lượng:** `QG-8` — 🔴 **HUMAN GATE 3 (Owner Physical Mobile Sign-off)**
- **Kết luận:** 🟡 Chờ Owner kiểm điện thoại trên bản Private (đã duyệt gói Publish-Pack v1.1 ngày 2026-12-16) <!-- ENUM: "🟡 Chờ Owner kiểm điện thoại & duyệt (HG-3)", "🟢 Đã nghiệm thu (PASS HG-3 — Sẵn sàng đăng)" -->

---

- **Container/subtitle verification (D-185):** `matroska,webm` (`.mkv`), soft track `subrip eng default=0 forced=0` (`cues=24 of 24 PASS`), paired with burned-in vertical subtitles across all speech (`TX-1..TX-4 PASS`); sidecar SRT at `produce/VP-041_en/build/tanks-and-armored-vehicles-of-vietnam-war_CC_youtube.srt` (`srt_sha256_12: d910e6688a15`). Player toggle & phone legibility awaiting Owner `HG-3`.
- **Audio-to-script evidence:** `12/12` takes of `Chuck Miller` (`eleven_v4`, voice `HIGUfNOdjuWQwwapnTRW`, measured `47.28 s`, hashes recorded in `produce/VP-041_en/build-manifest.json`, `T01=bdcf32fcefb7 .. T12=5001150ac624`) exported cleanly against `short/en/05_SCRIPT.md` (`v1.0`, `112` spoken units); subtitle burn-in across `sheet_01..05.png` matches spoken copy `100%` (`0` dropped/misread words; `U.S. DoD 1962 Demo` labeled cleanly; `0` prohibited terms `"tiny tank"` / `"The Thing"`). Verdict: **PASS**.

## 1. Bảng Kiểm Kỹ thuật Thị giác, Lint & Contact Sheet (AI Probe & Contact-Sheet Audit)

<!-- REQUIRED: VISUAL_SPECS_TABLE -->
| Tiêu chuẩn kiểm tra | Quy chuẩn bắt buộc theo `ACTIVE_PRODUCTION_PROFILE` | Kết quả đo thực tế (`vidkit` probe & `review-video`) | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Cổng Lint trước dựng (`Demo-First Gate`)** | `video-check` & `video-build --lint-only`: `0` lỗi, `0` cảnh báo `LINT-FOOTAGE-FIT` / `LINT-SFX-CEILING` / `LINT-MAP-EMPTY` | `video-check VP-041_en` -> `complete` (`0` problems); `video-build --lint-only` -> `exit 0` (`phase scene build 6.00 s + lint 0.09 s`); final build lint `0.06 s`, `0` warnings. | 🟢 Đạt |
| **Độ phân giải & Khung hình (Resolution)** | `1080×1920` (Short `9:16`) | `1080×1920` (`9:16`), giữ trọn bề ngang `1080 px` không `side-blur` trên nền `#0E1217`. | 🟢 Đạt |
| **Tốc độ khung hình & Codec (FPS / Codec)** | `30 fps` ổn định, `H.264 / AAC` trong `.mkv`, `0` dropped frames (`MO-0`) | `58.80 s` (`1,764` frames @ `30.00 fps`, `h264_qsv`, `MO-0: 1764` frames read, `10.33 MiB`). | 🟢 Đạt |
| **Kiểm tra Contact Sheet từng giây (`review-video`)** | Soi 100% contact sheet (`0.0s..end`): `VI-1..VI-3` PASS, không chớp đen/trắng, đóng 100% mục Tầng 7; khung nghi vấn đọc `video-frame --info` | Đã mở kiểm **5/5 tấm** `produce/VP-041_en/build/sheets/sheet_01.png .. sheet_05.png` (`59` khung bước `1 s`): `VI-1 black = none PASS`, `VI-2 freeze = none PASS`, `VI-3 flash = 0 swings PASS`, `MO-10 longest hold = 4 s (at 26 s) PASS`. Kiểm trực tiếp `1080p` `t0033.800`, `t0039.500`, `t0045.000`, `t0050.500`, `t0055.000`: đã đẩy đáy chữ overlay `PL-504/505/515/512/516/517` lên `-55 px` xử lý dứt điểm chạm phụ đề 2 dòng tại `S10` (`t0050.500.png`). | 🟢 Đạt |
| **Máy, lint bố cục, âm thanh từng cảnh (`vidkit`)** | `video-doctor` sạch `FLAG` liên quan; `video-build --lint-only` sạch; `video-sound` đã đọc | `video-doctor --project VP-041_en`: `11/12 PASS` (cờ duy nhất `ENV-3 Pillow raqm` cho tiếng Việt có dấu — **không ảnh hưởng** tập `EN`). `video-sound`: mọi cảnh `S01..S11` `silence: none`, `v-m` active `9.1–12.8 dB` & Huế nghiêm trang `16.7–18.1 dB`. | 🟢 Đạt |
| **Bản đồ tự hiểu khi tắt tiếng (`RULE-08-MAP-CHECK`)** | Bản đồ làm rõ ý định khi tắt tiếng, nhãn và nguồn đọc được | Kiểm `S06` (`sheet_03.png` `26–30 s`): bản đồ Natural Earth Dark Tactical `PL-406` + `3` stage `PL-511_hue_stage1..3` hiện rõ `Hue (Feb 1968)`, `Saigon`, `Hoang Sa (Paracels)`, `Truong Sa (Spratlys)`, `BIEN DONG / EAST SEA` và thẻ *Battle of Hue · 1968* không chạm phụ đề. | 🟢 Đạt |
| **Chống lỗi chồng Phụ đề & Thẻ chữ (`RULE-08-SAFE-ZONE`)** | Short burn-in, track riêng default off, forced off; sạch vùng `Bottom 28% / Right 15%`; `0` lặp chữ | `DL-1..3 PASS` (`matroska,webm`, `subrip eng default=0 forced=0`, `cues=24/24`), `TX-1..4 PASS` (`over=none`, `lines>2=none`, `short=none`, `56.9 vs 58.8`). Phụ đề & overlay nằm trong vùng `y: 195–1360 px`; `S11` chừa thoáng `bottom >= 28% / right >= 15%`. | 🟢 Đạt |

---

## 2. Bảng Kiểm Kỹ thuật Âm thanh (AI Acoustic Probe Audit — `RULE-08-AUDIO-COMPLIANCE`)

<!-- REQUIRED: AUDIO_SPECS_TABLE -->
| Tiêu chuẩn kiểm tra | Quy chuẩn bắt buộc | Kết quả đo thực tế (`AU-1..AU-5`) | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Độ to tổng thể (`AU-1` Integrated Loudness)** | **`-14.0 LUFS (±1.0 LUFS)`** | **`-14.2 LUFS`** (`PASS`) | 🟢 Đạt |
| **Đỉnh âm lượng thực (`AU-2` True Peak)** | **`≤ -1 dBTP`** | **`-1.1 dBTP`** (`final` file probe; segment max peak `-1.5 dB` — `PASS`) | 🟢 Đạt |
| **Biên độ & Độ sạch (`AU-3` LRA / `AU-4` Clipping)** | Không rè, không clipping (`none`) | **`LRA = 5.1 LU`** (`INFO`), **`AU-4 silence = none` (`PASS`)**, `0` clipping | 🟢 Đạt |
| **Khoảng lặng, Room Tone & Nhịp nhạc (`AU-5`)** | Khớp cue đã duyệt và không có khoảng lặng ngoài ý đồ | `AU-5 first speech = 0.00 s` (`T01` vào `0.60 s`, `SFX-51` `0.05 s`), `BGM-24` (`9.1–12.8 dB` active), `1.05 s` nghỉ chuyển tông trước Huế (`S06`) -> `BGM-22` (`16.7–18.1 dB` `[NO-HUMOR ZONE]`), `BGM-23` (`9.9–10.5 dB` kết `S10–S11`) + `1.90 s` đuôi nhạc sạch; `SFX-25` room-tone đều suốt `58.80 s`. | 🟢 Đạt |

---

## 3. Kiểm tra Đạo đức Giữ chân & Gói Xuất bản (`Publish-Pack.md` — `RULE-08-PACKAGING-CONTINUITY`)

<!-- REQUIRED: PUBLISH_PACK_AUDIT -->
- [x] **Khớp Packaging Tầng 1 & Blueprint (`Packaging-to-Opening Continuity`):** 3 phương án tiêu đề (`45 / 37 / 47` ký tự, tất cả `<= 55` ký tự chuẩn di động; `0` công thức AI, `0` gạch dài/từ cấm `"tiny tank"` hoặc `"The Thing"`) và `cover_9x16.jpg` nối trực tiếp với cửa mở `VF-11` (`0–3.6 s`) & `short/03_DIRECTOR_BLUEPRINT.md`.
- [x] **Sạch mã nội bộ trong khối Copy-Paste:** Toàn bộ khối `Description`, `Caption Reels`, và `Pinned Comment` (`D-053`) trong [`publish/Publish-Pack.md`](publish/Publish-Pack.md) & [`publish/Episode-Research-Notes.md`](publish/Episode-Research-Notes.md) đã kiểm sạch **100% mã nội bộ (`[SRC-nn]`, `[F-nn]`, `VA-nn`, `VF-nn`, `Bnn`, `VD-nn`)**.
- [x] **Ảnh bìa / Thumbnail & Màn hình kết:** Đã xuất & mở kiểm trực tiếp bản cập nhật `v2` (`1080×1920`) [`photo-set/cover_9x16.jpg`](../../photo-set/cover_9x16.jpg) & [`publish/cover_9x16.jpg`](publish/cover_9x16.jpg) (`VA-12` ảnh thật `6` nòng `106mm`, tựa `WHERE ARE THE TANKS?`, sạch `15%` đỉnh & `26%` đáy, kèm dự phòng `cover_9x16_alt_built.jpg` trên `VA-10`); `S11` giữ trống `Related Video`.
- [x] **Sản phẩm bàn giao đặc thù của ngách (`[QG8-CRIT-6]`):** Đã đồng bộ [`publish/Episode-Research-Notes.md`](publish/Episode-Research-Notes.md) với timecode khớp chính xác `0.00–58.80 s` và `prepublish.py` `PP-1..PP-15 PASS`.

---

## 4. Kiểm tra Thực tế trên Thiết bị Di động của Owner (`RULE-08-MOBILE-SCREEN` — Chỉ Owner tích tại `🔴 HG-3`)

<!-- REQUIRED: MOBILE_CHECKLIST -->
> **Quy tắc bắt buộc:** Trợ lý AI không nghe được loa điện thoại và không cầm được thiết bị thật nên **bắt buộc để trống `[ ]` mục này khi bàn giao**. Chỉ Owner mới được đánh dấu sau khi kiểm trên điện thoại thật.

- [ ] **Xem trên màn hình điện thoại thật (cầm cách mắt 30–40 cm):** Hình ảnh sắc nét, chữ trên hình và phụ đề đọc rõ, không mỏi mắt.
- [ ] **Kiểm tra vùng che giao diện thật (App UI Safe Zone):** Không có phụ đề, nhãn nguồn hay chi tiết quan trọng nào bị thanh tiêu đề, nút Like/Comment/Share của YouTube Shorts / Reels che khuất.
- [ ] **Nghe qua loa ngoài điện thoại thật:** Giọng đọc rõ từng chữ, BGM không lấn giọng, tiếng động (`SFX`) không chói gắt, các khoảng lặng tự nhiên.
- [ ] **Trải nghiệm phim đã xuất:** Đối chiếu cửa mở, tốc độ, độ đọc, âm thanh, các payoff thị giác và kết với Blueprint đã duyệt.

---

## 5. Rà soát Khớp nối Cổng QG-8 & Nghiệm thu `🔴 HG-3` (1:1 Rule Binding)

<!-- REQUIRED: QG8_EVALUATION_CHECKLIST, OWNER_HG3_BLOCK -->
- [x] `[QG8-CRIT-1]` (`[RULE-08-ENGINEERING-FIDELITY]`): Đã chạy `video-check` & `video-build --lint-only` (`0` lỗi), render master `.mkv` `1080×1920` `30 fps` (`1,764` frames, `0` dropped frames), nâng cấp `S07–S09` theo `Option A` đã được Owner duyệt và chốt mọi mục từ Tầng 7.
- [x] `[QG8-CRIT-2]`: `-14.2 LUFS` / `-1.1 dBTP` / `LRA 5.1 LU` đạt ngưỡng; giữ nguyên `12/12` take giọng `Chuck Miller` và xác nhận khớp `100%` lời thoại kịch bản `05`.
- [x] `[QG8-CRIT-3]` (`[RULE-08-SAFE-ZONE]`): Phụ đề đốt hình + soft track `subrip eng default=0 forced=0` khớp `24/24` cues `*_CC_youtube.srt`, đã kiểm `t0050.500.png` sạch hoàn toàn chạm chữ đáy.
- [x] `[QG8-CRIT-4]` (`[RULE-08-MAP-CHECK]` & Contact-Sheet Audit): Đã mở kiểm **5/5** contact sheets (`0.0s..58.0s`), `S06` bản đồ Hue tự hiểu khi tắt tiếng, `video-doctor`/`video-sound`/lint đã trả lời đủ.
- [x] `[QG8-CRIT-5]` (`[RULE-08-PACKAGING-CONTINUITY]`): [`publish/Publish-Pack.md`](publish/Publish-Pack.md) và [`publish/cover_9x16.jpg`](publish/cover_9x16.jpg) khớp `PACKAGING-LOCKED`, sạch mã nội bộ và kiểm mắt trực tiếp.
- [x] `[QG8-CRIT-6]` (`Step 5 Niche Publishing Deliverables`): Hoàn tất [`publish/Episode-Research-Notes.md`](publish/Episode-Research-Notes.md), minh bạch AI `D-033`, `0` C2PA.
- [x] `[QG8-CRIT-7]`: Đối chiếu mở đầu `VF-11`, nhịp nghịch lý `S03–S05`, chuyển tông nghiêm trang Huế `S07–S09`, và payoff + phễu `S10–S11`.
- [ ] `[QG8-CRIT-8]` (`[RULE-08-MOBILE-SCREEN]`, `[RULE-08-HUMAN-GATE-3]`): Chờ Owner kiểm tra thực tế trên điện thoại và ký duyệt `🔴 HG-3` trước khi tải lên ở chế độ Private/Public.

### Khối Ký duyệt Cổng cứng `🔴 HG-3` (Owner Final Sign-off)
- [ ] Đã kiểm tra trên điện thoại thật và phê duyệt bản dựng `.mkv` cùng `Publish-Pack.md` để đăng tải công khai.
- **Ý kiến chỉ đạo của Owner:** Owner đã duyệt thay title/copy `v1.1` trên bản dựng `58.80 s` (`sha256_12: 06cb26b68e16`) ngày `2026-12-16` và yêu cầu cấp đường dẫn file video để tải đăng; phần kiểm điện thoại thực tế sau tải **Private** (`Mục 4`) vẫn để trống chờ Owner xác nhận trước khi bật **Public**.
- **Ngày duyệt:** 2026-12-16 (duyệt gói `Publish-Pack v1.1`; giữ kiểm ĐT trên bản Private trước `Public`)
- **Người duyệt:** Nathan Tran
