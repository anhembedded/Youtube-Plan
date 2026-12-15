# 08 — Kiểm định Chất lượng Bản dựng Cuối (Final QC & Deliverables)

<!-- SCHEMA: FINAL_QC_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, NICHE_NAME, DATE, FINAL_RENDER_PATH, STATUS, HG3_APPROVAL -->
- **Video:** Every Type of Vietnam War Helicopter Explained (`every-type-of-vietnam-war-helicopter-explained`)
- **Định dạng:** Bản dài 16:9 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Sản xuất & QC (`ACTIVE_PRODUCTION_PROFILE`):** `Profile B: Long 16:9`
- **Ngôn ngữ:** Tiếng Anh (English) <!-- ENUM: "Tiếng Anh", "Tiếng Việt" -->
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-15 <!-- FORMAT: YYYY-MM-DD -->
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.3` · `UPSTREAM_VERSIONS: 01 v1.1, 02, long/03 v1.2, long/04 v1.1, long/05/05b v1.3 (+ Take 3 [solemnly]), long/06 v1.8, long/06b v1.3, long/07 v1.4` · `LAST_VALIDATED: 2026-12-15`
- **Tệp xuất bản & Mã băm (`D-056`):** [`VP-045_en`](../../produce/VP-045_en/project.json) $\rightarrow$ `produce/VP-045_en/build/the-helicopters-of-the-vietnam-war-explained.mkv` (`sha256_12: 9ec20332b818`, `84,716,700` bytes / `80.79 MiB`, `13,720` frames, `457.333 s` / `07:37`, `kept_in_repo: False` trong thư mục `.gitignore`; bản `.mp4` remux để Owner nghe/xem nhanh: `produce/VP-045_en/build/the-helicopters-of-the-vietnam-war-explained.mp4`, `85,006,426` bytes / `81.07 MiB`; [`build-manifest.json`](../../produce/VP-045_en/build-manifest.json) đã khóa khớp 100%)
- **Cổng chất lượng:** `QG-8` — 🔴 **HUMAN GATE 3 (Owner Physical Mobile/PC Sign-off)**
- **Kết luận:** 🟡 Chờ Owner kiểm điện thoại & duyệt (HG-3) <!-- ENUM: "🟡 Chờ Owner kiểm điện thoại & duyệt (HG-3)", "🟢 Đã nghiệm thu (PASS HG-3 — Sẵn sàng đăng)" -->

---

- **Container/subtitle verification (D-185):** Container `matroska,webm` (`DL-1 PASS`). Stream 0: `h264`, `1920×1080` (`16:9`), `30/1 fps`, `457.333 s`. Stream 1: `aac`, `48000 Hz`, `2` channels. Stream 2: soft track `subrip` (`126` cues); sidecar SRT tại `produce/VP-045_en/build/the-helicopters-of-the-vietnam-war-explained.srt` (`10,273` bytes, `srt_sha256_12: 48e61b15f58c`, `126` cues `00:00:01,300` $\rightarrow$ `00:07:19,680`). Tuân thủ chính sách `D-185` cho bản dài: **0** phụ đề đốt cứng lên hình video (`burned: False`).
- **Audio-to-script & Timeline source notes:** Cấu hình giọng ElevenLabs `eleven_v4` (`Chuck Miller`, `HIGUfNOdjuWQwwapnTRW`), `71/71` tệp lời dẫn (`394.88 s` VO thuần, `153.9 WPM`, `1,013` từ; đồng bộ `23` câu `v1.3` mới + **`Take 3 [solemnly]`** cho `T47` & `T51` theo lựa chọn của Owner, khớp nguyên văn [`05_SCRIPT.md`](05_SCRIPT.md) `v1.3` và [`05b_VOICE_PRODUCTION.md`](05b_VOICE_PRODUCTION.md) `v1.3`). `timeline.json` khóa `66` video scenes, `143` overlays, `71` lời thoại `T01..T71`, `6` bản `BGM` (`BGM-23, 24, 25, 26, 10, 11`), lặng nhạc có chủ đích suốt trích dẫn Thiếu tá Kelly `S35`. Các cột `AU-4`, `MO-10` giữ `REVIEW` theo `vidkit` để Owner nghe/xem xác nhận trực tiếp.

## 1. Bảng Kiểm Kỹ thuật Thị giác, Lint & Contact Sheet (AI Probe & Contact-Sheet Audit)

<!-- REQUIRED: VISUAL_SPECS_TABLE -->
| Tiêu chuẩn kiểm tra | Quy chuẩn bắt buộc theo `ACTIVE_PRODUCTION_PROFILE` | Kết quả đo thực tế (`vidkit` probe & `review-video`) | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Cổng Lint trước dựng (`Demo-First Gate`)** | `video-check` & `video-build --lint-only` + **Image A/B Pre-Render Gate**: `0` lỗi, `0` cảnh báo `LINT-FOOTAGE-FIT` | **`video-build --lint-only --json`: `status: ok`, `exit_code: 0`, `findings: []`** (`0` lỗi / `0` cảnh báo) và `video-check`: `complete`, `findings: []`. Đã qua kiểm bảng **Image A/B** (`EP03_AB_Ch1_Map_H21_Fix_v2.jpg`, `PL-514a_s14-spotdiff.png`) và preview `1-fps` trước khi xuất bản `--quality final` `1080p`. | 🟢 Đạt |
| **Độ phân giải & Khung hình (Resolution)** | `1920×1080` (Long `16:9`) | `ffprobe`: `1920×1080` (`16:9`), `h264`, `457.333 s`, `1,481,925 bps`. | 🟢 Đạt |
| **Tốc độ khung hình & Codec (FPS / Codec)** | `30 fps` ổn định, `H.264 / AAC` trong `.mkv`, `0` dropped frames (`MO-0`) | `30/1 fps`, `H.264 / AAC`, `13,720` frames (`457.333 s`), `MO-0: 13720 PASS` (`61 cuts, min 0.8, median 6.1`). | 🟢 Đạt |
| **Kiểm tra Contact Sheet & Bảo toàn Hình khối (`review-video` / `IM-14`)** | Soi 100% contact sheet (`0.0s..end`) đối chiếu ảnh gốc: `VI-1..VI-3` PASS, mọi khí tài giữ trọn dáng nhận diện (`0` mảng tôn mờ hay xén đỉnh/đáy ảnh dọc/siêu rộng), đóng `chờ dựng` | **`VI-1: none PASS`**, **`VI-2: none PASS`**, **`VI-3: frames=13720 swings=26 windows=none PASS`**. Đã soi các tấm contact sheet `1-fps` bản final (`qc_final_ch1_a/b`, `qc_final_s14a_s19`, `qc_final_b12`): cụm mở đầu `S01` chia 3 màn hình tiến dần (`H-21C` \| `CH-54` \| `UH-1`), `S05` & `S09` chia đôi 50/50 bản đồ Mercator + phim `VF-16`/`VF-17` (`0` mũi tên `PL-507`), `S06–S08b` dùng phim bay thật `VF-11..VF-15`, `S14a` bảng đối chiếu `UH-1D` vs `UH-1H` (`VA-33`), `S19` dùng `VF-07` bay ngoài trời; `MO-10` (`301 s, 8 s REVIEW`) là khoảng lặng có chủ đích ở `S35`. | 🟢 Đạt |
| **Máy, lint bố cục, âm thanh từng cảnh (`vidkit`)** | `video-doctor` sạch cho bản chạy; `video-build --lint-only` `0` lỗi; `video-sound` đã đọc, `SOUND-UNDER` và `SOUND-SILENCE` đã trả lời | `video-build --lint-only`: `findings: []`. `video-sound`: toàn phim **`-14.6 LUFS, peak -2.0 dBFS`**, `min_SNR = 11.1 dB` (`≥ 10 dB`); `silences` chỉ xuất hiện ở `SC-S35` (`305.295–307.55`, `311.223–312.31`), `SC-S36` (`312.31–313.217`) và đuôi `SC-S49` (`455.618–457.266`). | 🟢 Đạt |
| **Bản đồ tự hiểu khi tắt tiếng (`RULE-08-MAP-CHECK`)** | Bản đồ làm rõ ý định khi tắt tiếng, nhãn và nguồn đọc được | `3` bản đồ vector *Natural Earth* phép chiếu Mercator chuẩn tỉ lệ `1:1`: `S05` Sài Gòn `Dec 11, 1961` (chia đôi `930×1080` + `VF-16`), `S09` Nha Trang / Service Lifespan (chia đôi `930×1080` + `VF-17`), và `S43a` Miền Bắc / Đoàn `919`. | 🟢 Đạt |
| **Chống lỗi chồng Phụ đề & Thẻ chữ (`RULE-08-SAFE-ZONE`)** | Long chỉ soft sub `subrip default=1 forced=0`, hình sạch không burn-in; không chồng chữ hay lặp lời thoại | Hình video sạch (`burned: False`), track `subrip` (`126/126` cues khớp `v1.3`), không đốt chữ lên hình (`D-185`). | 🟢 Đạt |

---

## 2. Bảng Kiểm Kỹ thuật Âm thanh (AI Acoustic Probe Audit — `RULE-08-AUDIO-COMPLIANCE`)

<!-- REQUIRED: AUDIO_SPECS_TABLE -->
| Tiêu chuẩn kiểm tra | Quy chuẩn bắt buộc | Kết quả đo thực tế (`AU-1..AU-5`) | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Độ to tổng thể (`AU-1` Integrated Loudness)** | **`-14.0 LUFS (±1.0 LUFS)`** | **`-14.7 LUFS`** (`video-review` trên `.mkv` cuối; `video-sound`: `-14.6 LUFS`) | 🟢 Đạt |
| **Đỉnh âm lượng thực (`AU-2` True Peak)** | **`≤ -1 dBTP`** | **`-1.2 dBTP`** (`video-review` trên `.mkv` cuối; đạt chuẩn `≤ -1.0 dBTP`) | 🟢 Đạt |
| **Biên độ & Độ sạch (`AU-3` LRA / Clipping)** | Không rè, cân bằng thoại–nhạc ổn định | **`LRA = 4.9 LU` (`INFO`)**, `min_SNR` thoại–nhạc `11.1 dB` (`≥ 10 dB`) | 🟢 Đạt |
| **Khoảng lặng, Room Tone & Nhịp nhạc (`AU-5`)** | Khớp cue đã duyệt và không có khoảng lặng ngoài ý đồ | `AU-5`: lời dẫn đầu vào **`0.00 s`** (`PASS ≤ 0.5 s`); `AU-4` (`305.3–307.6`, `311.2–313.2`, `455.6–457.3`) là khoảng lặng Kelly `S35` & chuyển đoạn `S36` / hạ nhạc kết `S49`; `T47` & `T51` dùng `Take 3 [solemnly]`. | 🟢 Đạt |

---

## 3. Kiểm tra Đạo đức Giữ chân & Gói Xuất bản (`Publish-Pack.md` — `RULE-08-PACKAGING-CONTINUITY`)

<!-- REQUIRED: PUBLISH_PACK_AUDIT -->
- [x] **Khớp Packaging Tầng 1 & Blueprint (`Packaging-to-Opening Continuity`):** `Title B` ưu tiên tại [`Publish-Pack.md`](publish/Publish-Pack.md) (*The Helicopters of the Vietnam War Explained*, `44` ký tự) bám đúng `HG-1 LOCKED`, cùng 2 biến thể thử *Test & Compare* (`Why Vietnam War Helicopters Looked So Different`, `Vietnam War Helicopters: From Huey to Mi-6`).
- [x] **Sạch mã nội bộ trong khối Copy-Paste:** Toàn bộ `Description`, `Chapters`, `Tags`, `Pinned Comment` (theo `D-053` + bảng nguồn `F-01..11`, `I-01`, `U-01` ở `§0`), và [`Episode-Research-Notes.md`](publish/Episode-Research-Notes.md) đã tẩy **100% mã nội bộ** (`SRC-n`, `F-n`, `VA-n`, `SC-n`), giữ trọn link Archive.org (`HTTP 200`) và khai báo minh bạch `D-033`.
- [x] **Thumbnail & Màn hình kết (`D-133`):** Đã xuất lại & mở kiểm trực tiếp `3` thumbnail minh họa biên tập `1920×1080` (`T8` từ ảnh tư liệu thật theo ủy quyền Owner `2026-12-16`) tại [`photo-set/`](../../photo-set/) & [`publish/`](publish/) (`thumbnail_1_fleet-shapes.jpg` + `thumbnail_16x9.jpg`, `thumbnail_2_skycrane-no-cabin.jpg` đã giữ đủ buồng lái kính `CH-54`, `thumbnail_3_two-skies-chinook-mi6.jpg` `CH-47` vs `Mi-6 #7609` VPAF sạch khói nổ), góc dưới phải thoáng sạch cho nhãn `7:37`; End Screen `S49` (`448.33–457.33 s`, `9.00 s`) chừa gọn dải tối bên phải.
- [x] **Sản phẩm bàn giao đặc thù của ngách (`[QG8-CRIT-6]`):** Đã đồng bộ chính xác mốc timecode thực tế (`00:00–07:37`) trong [`Episode-Research-Notes.md`](publish/Episode-Research-Notes.md) và chạy `prepublish.py`.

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
- [x] `[QG8-CRIT-1]` (`[RULE-08-ENGINEERING-FIDELITY]`): `video-check` (`complete`, `findings: []`) & `video-build --lint-only` (`findings: []`, `0` lỗi / `0` cảnh báo); bản `.mkv` dựng `--quality final` ở `1920×1080`, `30 fps`, `H.264 / AAC`, `13,720` frames (`457.333 s`, `sha256_12: 9ec20332b818`, `MO-0 PASS`, `0` dropped frames), đã khóa `build-manifest.json`.
- [x] `[QG8-CRIT-2]`: Đo kiểm âm thanh đạt **`-14.7 LUFS`** (`AU-1 PASS`), **`-1.2 dBTP`** (`AU-2 PASS`), `LRA = 4.9 LU`, `AU-5 = 0.00 s` (`PASS`), `min_SNR = 11.1 dB`, khớp `71/71` file `eleven_v4` `v1.3` + `T47/T51 Take 3 [solemnly]`.
- [x] `[QG8-CRIT-3]` (`[RULE-08-SAFE-ZONE]`): Container `matroska,webm`, soft `subrip` (`126/126` cues), hình sạch `0` burn-in (`D-185`).
- [x] `[QG8-CRIT-4]` (`[RULE-08-MAP-CHECK]` & Contact-Sheet Audit): Đã kiểm contact sheet `1-fps` bản final (`qc_final_ch1_a/b`, `qc_final_s14a_s19`, `qc_final_b12`), `S05` & `S09` chia đôi Mercator + `VF-16`/`VF-17`, `S06–S08b` `VF-11..VF-15`, `S14a` `UH-1D` vs `UH-1H`, `S19` `VF-07`, `S01` Triptych `3` màn hình.
- [x] `[QG8-CRIT-5]` (`[RULE-08-PACKAGING-CONTINUITY]`): [`Publish-Pack.md`](publish/Publish-Pack.md) đồng bộ `Title B`, sạch mã nội bộ, xuất đủ `3` thumbnail `1920×1080`.
- [x] `[QG8-CRIT-6]` (`Step 5 Niche Publishing Deliverables`): Khớp [`Episode-Research-Notes.md`](publish/Episode-Research-Notes.md) theo Natural Runtime `00:00–07:44`.
- [ ] `[QG8-CRIT-7]`: Xác nhận nghe/xem trải nghiệm liên tục thực tế của bản dựng `.mkv` (bao gồm `DL-4`, `DL-5`, `VO-1`, nhịp `MO-10` ở `S05` và khoảng lặng `S35`) thuộc phần kiểm tra của Owner.
- [ ] `[QG8-CRIT-8]` (`[RULE-08-MOBILE-SCREEN]`, `[RULE-08-HUMAN-GATE-3]`): Chờ Owner xem kiểm trên thiết bị thật và phê duyệt **`PASS 🔴 HG-3`**.

### Khối Ký duyệt Cổng cứng `🔴 HG-3` (Owner Final Sign-off)
- [ ] Đã kiểm tra trên thiết bị thật và phê duyệt bản dựng `.mkv` cùng `Publish-Pack.md` để tải lên ở chế độ Private -> Public.
- **Ngày duyệt:** `YYYY-MM-DD`
- **Người duyệt:** Nathan Tran
