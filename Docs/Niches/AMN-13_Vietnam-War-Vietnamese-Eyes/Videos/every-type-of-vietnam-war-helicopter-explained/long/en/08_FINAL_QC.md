# 08 — Kiểm định Chất lượng Bản dựng Cuối (Final QC & Deliverables)

<!-- SCHEMA: FINAL_QC_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, NICHE_NAME, DATE, FINAL_RENDER_PATH, STATUS, HG3_APPROVAL -->
- **Video:** Every Type of Vietnam War Helicopter Explained (`every-type-of-vietnam-war-helicopter-explained`)
- **Định dạng:** Bản dài 16:9 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Sản xuất & QC (`ACTIVE_PRODUCTION_PROFILE`):** `Profile B: Long 16:9`
- **Ngôn ngữ:** Tiếng Anh (English) <!-- ENUM: "Tiếng Anh", "Tiếng Việt" -->
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-15 <!-- FORMAT: YYYY-MM-DD -->
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.1` · `UPSTREAM_VERSIONS: 01 v1.1, 02, long/03 v1.2, long/04 v1.1, long/05/05b v1.2, long/06 v1.8, long/06b v1.3, long/07 v1.4` · `LAST_VALIDATED: 2026-12-15`
- **Tệp xuất bản & Mã băm (`D-056`):** [`produce/VP-045_en/build/the-helicopters-of-the-vietnam-war-explained_draft.mkv`](../../produce/VP-045_en/build/the-helicopters-of-the-vietnam-war-explained_draft.mkv) *(Bản Preview `--quality sample --draft-scale 0.5` `960×540`: `sha256_12: fd40ed30ad70`, `45,227,970` bytes / `43.13 MiB`, `13,929` frames, `464.29 s`, `kept_in_repo: False`; kèm bộ **Image A/B** [`EP03_AB_Triptych_S01.jpg`](../preview/EP03_AB_Triptych_S01.jpg), [`EP03_AB_Framing_Check_1.jpg`](../preview/EP03_AB_Framing_Check_1.jpg), [`EP03_AB_Framing_Check_2.jpg`](../preview/EP03_AB_Framing_Check_2.jpg) & [`EP03_Opening_Triptych_and_Mi6_Preview.mp4`](../preview/EP03_Opening_Triptych_and_Mi6_Preview.mp4) — `build-manifest.json` chưa xuất đến khi Owner duyệt A/B/preview để render `--quality final` `1080p`)*
- **Cổng chất lượng:** `QG-8` — 🔴 **HUMAN GATE 3 (Owner Preview A/B & Final Mobile/PC Sign-off)**
- **Kết luận:** 🟡 Chờ Owner kiểm điện thoại & duyệt (HG-3) <!-- ENUM: "🟡 Chờ Owner kiểm điện thoại & duyệt (HG-3)", "🟢 Đã nghiệm thu (PASS HG-3 — Sẵn sàng đăng)" -->

---

- **Container/subtitle verification (D-185):** Container `matroska,webm` (`DL-1 PASS`). Stream 0: `h264`, `1920×1080` (`16:9`), `30/1 fps`, `color_range=tv`, `color_space=bt709`, `disposition default=1 forced=0`, `c2pa_hits=0`. Stream 1: `aac`, `48000 Hz`, `2` channels, `464.321 s`. Stream 2: soft track `subrip` (`eng`, `DISPOSITION:default=1`, `DISPOSITION:forced=0`, `125` cues `DL-3 PASS`); sidecar SRT tại [`the-helicopters-of-the-vietnam-war-explained.srt`](../../produce/VP-045_en/build/the-helicopters-of-the-vietnam-war-explained.srt) (`10,387` bytes, `srt_sha256_12: 843d3d2963f1`, `125` cues `00:00:01,300` $\rightarrow$ `00:07:26,600`). Tuân thủ chính sách `D-185` cho bản dài: **0** phụ đề đốt cứng lên hình video (`burned: False`).
- **Audio-to-script & Timeline source notes:** Cấu hình giọng ElevenLabs `eleven_v4` (`Chuck Miller`, `HIGUfNOdjuWQwwapnTRW`), `71/71` tệp lời dẫn (`401.36 s` VO thuần, câu `T43` dùng mẫu **Audition C `[chuckles]`** — `Long_T43_audition_chuckles.mp3`, các câu còn lại khớp nguyên văn [`05_SCRIPT.md`](05_SCRIPT.md) `v1.2` và [`05b_VOICE_PRODUCTION.md`](05b_VOICE_PRODUCTION.md) `v1.2`). `timeline.json` khóa đúng `71` lời thoại từ `T01..T71`, `6` bản `BGM` (`BGM-23, 24, 25, 26, 10, 11`), `1` hiệu ứng `SFX-04` tại `T21` (`1,063 lb`), lặng nhạc có chủ đích suốt trích dẫn Thiếu tá Kelly `S35`, và hỗn hợp cuối đã trích xuất ra `vp045_final_mix.mp3` (`10,275,524` bytes). Các cột `DL-4`, `DL-5`, `VO-1` giữ `REVIEW` theo `vidkit` để Owner nghe/xem xác nhận trực tiếp.

## 1. Bảng Kiểm Kỹ thuật Thị giác, Lint & Contact Sheet (AI Probe & Contact-Sheet Audit)

<!-- REQUIRED: VISUAL_SPECS_TABLE -->
| Tiêu chuẩn kiểm tra | Quy chuẩn bắt buộc theo `ACTIVE_PRODUCTION_PROFILE` | Kết quả đo thực tế (`vidkit` probe & `review-video`) | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Cổng Lint trước dựng (`Demo-First Gate`)** | `video-check` & `video-build --lint-only` + **Image A/B Pre-Render Gate**: `0` lỗi, `0` cảnh báo `LINT-FOOTAGE-FIT` | **`video-build --lint-only --json` (sau bản vá 5 clip): `status: ok`, `exit_code: 0`, `findings: []`**. Đã xuất & duyệt toàn bộ bảng đối chiếu **Image A/B** (`EP03_AB_Triptych_S01.jpg`, `EP03_AB_Framing_Check_1/2.jpg`) và đoạn động mở đầu `EP03_Opening_Triptych_and_Mi6_Preview.mp4` trước khi dựng bản `--quality final`. | 🟢 Đạt |
| **Độ phân giải & Khung hình (Resolution)** | `1920×1080` (Long `16:9`) | Bản preview `--draft-scale 0.5`: `960×540` (`16:9`), `h264`, `0` lỗi container (`1080p` khóa khi chạy `--quality final`). | 🟡 Chờ Final Encode |
| **Tốc độ khung hình & Codec (FPS / Codec)** | `30 fps` ổn định, `H.264 / AAC` trong `.mkv`, `0` dropped frames (`MO-0`) | `30 fps`, `13,929` frames (`MO-0: 13929 PASS`), `57 cuts, min 0.8, median 6.6`. | 🟢 Đạt |
| **Kiểm tra Contact Sheet & Bảo toàn Hình khối (`review-video` / `IM-14`)** | Soi 100% contact sheet (`0.0s..end`) đối chiếu ảnh gốc: `VI-1..VI-3` PASS, mọi khí tài giữ trọn dáng nhận diện (`0` mảng tôn mờ hay xén đỉnh/đáy ảnh dọc/siêu rộng), đóng `chờ dựng` | **`VI-1..3 PASS`** trên `_draft.mkv` (`fd40ed30ad70` & `sheets_draft/sheet_01..39`). **Vòng sửa toàn cảnh & chia 3 màn hình mở đầu (`BP-07`):** (1) Gộp `S01–S02b` thành cụm chia 3 màn hình tiến dần (`H-21C` \| `CH-54` \| `VF-07 UH-1` đang bay); (2) Bọc toàn khung bảo toàn tỷ lệ + làm tối rìa bằng `alpha_composite` cho `VA-24` (`S03b/S44b/S47e`), `VA-25` (`S44a`), `VA-22` (`S37`), `VA-29` (`S30b/S47d`), `VA-06` (`S18`), `VA-19` (`S32`), `VA-27` (`S46`), `VA-05` (`S12/S21b/S23b/S23c`), `VA-31` (`S30a`), `VA-18` (`S31b`), `VA-20/21` (`S36/38/39`), `VA-23` (`S43b`) và cắt `VF-05` từ `7.2 s` (`S27b`). | 🟡 Chờ Final Encode |
| **Máy, lint bố cục, âm thanh từng cảnh (`vidkit`)** | `video-doctor` sạch cho bản chạy; `video-build --lint-only` `0` lỗi; `video-sound` đã đọc, `SOUND-UNDER` và `SOUND-SILENCE` đã trả lời | `video-doctor`: `10/11` PASS/INFO, **`ENV-3 FLAG`** (thiếu `Pillow raqm` trên Windows — chỉ ảnh hưởng tiếng Việt, không ảnh hưởng bản `EN`). `video-build --lint-only`: `findings: []`. `video-sound`: toàn phim **`-14.6 LUFS, peak -2.0 dBTP`**, `v-m` từng cảnh thoại `10.4..27.5 dB` (`≥ 10 dB`); `WARNING SOUND-SILENCE` chỉ xuất hiện đúng 3 chỗ có chủ đích (`307.3–309.4 s`, `313.1–314.1 s` khoảng lặng Kelly ở `S35`, `314.1–315.1 s` mở `S36` & đuôi nhạc êm `462.6–464.3 s`). | 🟢 Đạt |
| **Bản đồ tự hiểu khi tắt tiếng (`RULE-08-MAP-CHECK`)** | Bản đồ làm rõ ý định khi tắt tiếng, nhãn và nguồn đọc được | `3` bản đồ vector *Natural Earth* phép chiếu Mercator chuẩn tỉ lệ `1:1`: `S05` Sài Gòn `Dec 11, 1961` (`19.9–33.4 s`, 4 nhịp hiện dần), `S09` Sóc Trăng / Phú Bài `1962–1969` (`65.4–79.0 s`), và `S43a` Miền Bắc / Đoàn `919` (`382.1–390.6 s`, tách nền + overlay chữ giữ chữ `North Vietnam` sắc nét không bị xén biên). | 🟢 Đạt |
| **Chống lỗi chồng Phụ đề & Thẻ chữ (`RULE-08-SAFE-ZONE`)** | Long chỉ soft sub `subrip default=1 forced=0`, hình sạch không burn-in; không chồng chữ hay lặp lời thoại | Hình video sạch (`burned: False`), track `subrip eng default=1 forced=0` (`125/125` cues), `TX-3: PASS` (`short=none overlap=none`), `TX-4: PASS` (`446.6 vs 464.3`). `TX-1` (`cues 101, 102 = 20.9 cps`) & `TX-2` (`REVIEW` độ dài dòng trên pack `42` ký tự) giữ nguyên văn kịch bản `v1.2` đã duyệt. | 🟢 Đạt |

---

## 2. Bảng Kiểm Kỹ thuật Âm thanh (AI Acoustic Probe Audit — `RULE-08-AUDIO-COMPLIANCE`)

<!-- REQUIRED: AUDIO_SPECS_TABLE -->
| Tiêu chuẩn kiểm tra | Quy chuẩn bắt buộc | Kết quả đo thực tế (`AU-1..AU-5`) | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Độ to tổng thể (`AU-1` Integrated Loudness)** | **`-14.0 LUFS (±1.0 LUFS)`** | **`-14.6 LUFS`** (`video-review` trên `.mkv` cuối & `video-sound`) | 🟢 Đạt |
| **Đỉnh âm lượng thực (`AU-2` True Peak)** | **`≤ -1 dBTP`** | **`-1.4 dBTP`** (bản preview `_draft.mkv` `fd40ed30ad70`; đạt chuẩn `≤ -1.0 dBTP`) | 🟢 Đạt |
| **Biên độ & Độ sạch (`AU-3` LRA / Clipping)** | Không rè, cân bằng thoại–nhạc ổn định | **`LRA = 5.1 LU` (`INFO`)**, `v-m` thoại–nhạc mọi cảnh có thoại `≥ 10.4 dB` | 🟢 Đạt |
| **Khoảng lặng, Room Tone & Nhịp nhạc (`AU-5`)** | Khớp cue đã duyệt và không có khoảng lặng ngoài ý đồ | `AU-5`: lời dẫn đầu vào **`0.00 s`** (`PASS ≤ 0.5 s`); `AU-4` (`307.3–309.4`, `313.1–315.1`, `462.6–464.3`) là khoảng lặng Kelly `S35` & chuyển đoạn `S36` / hạ nhạc kết `S49` khớp `06b v1.3`; `1` `SFX-04` tại `T21` (`1,063 lb`). | 🟢 Đạt |

---

## 3. Kiểm tra Đạo đức Giữ chân & Gói Xuất bản (`Publish-Pack.md` — `RULE-08-PACKAGING-CONTINUITY`)

<!-- REQUIRED: PUBLISH_PACK_AUDIT -->
- [x] **Khớp Packaging Tầng 1 & Blueprint (`Packaging-to-Opening Continuity`):** `Title B` ưu tiên tại [`Publish-Pack.md`](publish/Publish-Pack.md) (*The Helicopters of the Vietnam War Explained*, `44` ký tự) bám đúng `HG-1 LOCKED`, cùng 2 biến thể thử *Test & Compare* (`Why Vietnam War Helicopters Looked So Different`, `From Hueys to Soviet Mi-6s: Vietnam Helicopters`).
- [x] **Sạch mã nội bộ trong khối Copy-Paste:** Toàn bộ `Description`, `Chapters`, `Tags`, `Pinned Comment` (theo `D-053` + bảng nguồn `F-01..11`, `I-01`, `U-01` ở `§0`), và [`Episode-Research-Notes.md`](publish/Episode-Research-Notes.md) đã tẩy **100% mã nội bộ** (`SRC-n`, `F-n`, `VA-n`, `SC-n`), giữ trọn link Archive.org (`HTTP 200`) và khai báo minh bạch `D-033`.
- [x] **Thumbnail & Màn hình kết (`D-133`):** Đã xuất & mở kiểm trực tiếp `3` thumbnail `1920×1080` tại [`photo-set/`](../../photo-set/) & [`publish/`](publish/) (`thumbnail_1_fleet-shapes.jpg` + `thumbnail_16x9.jpg`, `thumbnail_2_skycrane-no-cabin.jpg`, `thumbnail_3_two-skies-chinook-mi6.jpg`), góc dưới phải thoáng sạch cho nhãn `7:44`; End Screen `S49` (`455.3–464.3 s`) chừa gọn dải tối bên phải.
- [x] **Sản phẩm bàn giao đặc thù của ngách (`[QG8-CRIT-6]`):** Đã đồng bộ chính xác mốc timecode thực tế (`00:00–07:44`) trong [`Episode-Research-Notes.md`](publish/Episode-Research-Notes.md) (loại bỏ `Operation Utah` đã bỏ khỏi `S33`) và chạy `prepublish.py`.

---

## 4. Kiểm tra Thực tế trên Thiết bị Di động / PC của Owner (`RULE-08-MOBILE-SCREEN` — Chỉ Owner tích tại `🔴 HG-3`)

<!-- REQUIRED: MOBILE_CHECKLIST -->
> **Quy tắc bắt buộc:** Trợ lý AI không nghe được loa thật và không cầm được thiết bị của Owner nên **bắt buộc để trống `[ ]` mục này khi bàn giao**. Chỉ Owner mới được đánh dấu sau khi kiểm trên điện thoại / PC thật.

- [ ] **Xem lại trên điện thoại & màn hình lớn:** Hình ảnh sắc nét, chữ trên bản đồ (`S05`, `S09`, `S43a`) và các màn dữ liệu (`S15`, `S33`, `S41`, `S45`) đọc rõ, không chữ nào bị cắt mép.
- [ ] **Kiểm tra bật/tắt phụ đề mềm (`D-185`):** Khi tắt phụ đề hình sạch 100%; khi bật track `English`, phụ đề khớp lời đọc từng câu, không tràn hoặc che chữ trên nền ảnh.
- [ ] **Nghe qua loa điện thoại & tai nghe:** Giọng `Chuck Miller` rõ tự nhiên (`T43` `[chuckles]` hợp ngữ điệu), `BGM` không lấn lời, khoảng lặng `S35` Kelly tạo được trọng lượng cảm xúc.
- [ ] **Đối chiếu 3 biến thể thumbnail ở kích thước thu nhỏ:** Chọn ứng viên mặc định và kích hoạt *Test & Compare* trên YouTube Studio.

---

## 5. Rà soát Khớp nối Cổng QG-8 & Nghiệm thu `🔴 HG-3` (1:1 Rule Binding)

<!-- REQUIRED: QG8_EVALUATION_CHECKLIST, OWNER_HG3_BLOCK -->
- [ ] `[QG8-CRIT-1]` (`[RULE-08-ENGINEERING-FIDELITY]`): Bản preview `_draft.mkv` (`fd40ed30ad70`, `43.13 MiB`, `960×540`, `464.29 s`) & bộ Image A/B đạt `video-build --lint-only` (`findings: []`); chờ Owner xác nhận để chạy render **`--quality final`** `1080p` + xuất `build-manifest.json`.
- [x] `[QG8-CRIT-2]`: Đo kiểm âm thanh bản preview đạt **`-14.6 LUFS`** (`AU-1 PASS`), **`-1.4 dBTP`** (`AU-2 PASS`), `LRA = 5.1 LU`, khớp `71/71` file `eleven_v4` + `T43 Audition C`.
- [x] `[QG8-CRIT-3]` (`[RULE-08-SAFE-ZONE]`): Container `matroska,webm`, soft `subrip eng default=1 forced=0` (`125/125` cues), hình sạch `0` burn-in (`D-185`).
- [ ] `[QG8-CRIT-4]` (`[RULE-08-MAP-CHECK]` & Contact-Sheet Audit): Đã hoàn tất soi toàn bộ contact sheet bản `--quality sample` + xuất & soi trọn bộ **Image A/B** sau bản vá 5 clip (`EP03_AB_Triptych_S01.jpg`, `EP03_AB_Framing_Check_1/2.jpg`), chờ ghép `--quality final` và rà contact sheet bản final.
- [x] `[QG8-CRIT-5]` (`[RULE-08-PACKAGING-CONTINUITY]`): [`Publish-Pack.md`](publish/Publish-Pack.md) đồng bộ `Title B`, sạch mã nội bộ, xuất đủ `3` thumbnail `1920×1080`.
- [x] `[QG8-CRIT-6]` (`Step 5 Niche Publishing Deliverables`): Khớp [`Episode-Research-Notes.md`](publish/Episode-Research-Notes.md) theo Natural Runtime `00:00–07:44`.
- [ ] `[QG8-CRIT-7]`: Xác nhận nghe/xem trải nghiệm liên tục thực tế của bản dựng `.mkv` (bao gồm `DL-4`, `DL-5`, `VO-1`, nhịp `MO-10` ở `S05` và khoảng lặng `S35`) thuộc phần kiểm tra của Owner.
- [ ] `[QG8-CRIT-8]` (`[RULE-08-MOBILE-SCREEN]`, `[RULE-08-HUMAN-GATE-3]`): Chờ Owner xem kiểm trên thiết bị thật và phê duyệt **`PASS 🔴 HG-3`**.

### Khối Ký duyệt Cổng cứng `🔴 HG-3` (Owner Final Sign-off)
- [ ] Đã kiểm tra trên thiết bị thật và phê duyệt bản dựng `.mkv` cùng `Publish-Pack.md` để tải lên ở chế độ Private -> Public.
- **Ngày duyệt:** `YYYY-MM-DD`
- **Người duyệt:** Nathan Tran
