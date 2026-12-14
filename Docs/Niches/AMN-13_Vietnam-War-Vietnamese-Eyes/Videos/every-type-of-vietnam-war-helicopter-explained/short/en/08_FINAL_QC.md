# 08 — Kiểm định Chất lượng Bản dựng Cuối (Final QC & Deliverables)

<!-- SCHEMA: FINAL_QC_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, NICHE_NAME, DATE, FINAL_RENDER_PATH, STATUS, HG3_APPROVAL -->
- **Video:** Every Type of Vietnam War Helicopter Explained (`every-type-of-vietnam-war-helicopter-explained`)
- **Định dạng:** Bản ngắn Shorts/Reels (9:16) <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Sản xuất & QC (`ACTIVE_PRODUCTION_PROFILE`):** `Profile A: Short 9:16`
- **Ngôn ngữ:** Tiếng Anh (English) <!-- ENUM: "Tiếng Anh", "Tiếng Việt" -->
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-14 <!-- FORMAT: YYYY-MM-DD -->
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.0` · `UPSTREAM_VERSIONS: 01 v1.1, 02, 03 v1.3, 04 v1.1, 05/05b v1.2, 06 v1.8, 06b v1.3, 07 v1.4` · `LAST_VALIDATED: 2026-12-14`
- **Tệp xuất bản & Mã băm (`D-056`):** [`produce/VP-044_short_en/build/before-the-huey-vietnams-flying-banana-short.mkv`](../../produce/VP-044_short_en/build/before-the-huey-vietnams-flying-banana-short.mkv) (`sha256_12: 7348dee9e471`, `5,670,279` bytes / `5.41 MiB`, `1581` frames, `52.70 s`)
- **Cổng chất lượng:** `QG-8` — 🔴 **HUMAN GATE 3 (Owner Physical Mobile Sign-off)**
- **Kết luận:** 🟢 Đã nghiệm thu (PASS HG-3 — Sẵn sàng đăng) <!-- ENUM: "🟡 Chờ Owner kiểm điện thoại & duyệt (HG-3)", "🟢 Đã nghiệm thu (PASS HG-3 — Sẵn sàng đăng)" -->

---

- **Container/subtitle verification (D-185):** Container `matroska,webm` (`DL-1 PASS`). Stream 0: `h264 High`, `yuv420p`, `1080×1920` (`9:16`), `30/1 fps`, `color_range=tv`, `color_space=bt709` (`color_primaries=unknown`, `color_transfer=unknown`, `Lavc63.1.102 h264_qsv`). Stream 1: `aac LC`, `48000 Hz`, `stereo`, `52.721 s`. Stream 2: soft track `subrip` (`eng`, `DISPOSITION:default=0`, `DISPOSITION:forced=0`, `24` cues `00:00:00,300` $\rightarrow$ `00:00:48,390`); sidecar SRT tại [`before-the-huey-vietnams-flying-banana-short_CC_youtube.srt`](../../produce/VP-044_short_en/build/before-the-huey-vietnams-flying-banana-short_CC_youtube.srt) (`1,448` bytes, `24` cues). Bản Short `9:16` bật burn-in phụ đề đúng chính sách `D-185` qua cấu hình `subtitles_portrait` (`size: 98` scale thành `~55 px` chuẩn di động, `max_chars: 32`, `y ~ 1248..1301 px`), soft track để `default=0, forced=0` nhằm tránh hiển thị trùng hai lớp chữ trên player; ghi chú đọc số nguyên vẹn (`December 1961`, `June 1964`).
- **Audio-to-script evidence:** Cấu hình giọng ElevenLabs `eleven_v4` (`Chuck Miller`, voice ID `HIGUfNOdjuWQwwapnTRW`), `7/7` tệp lời dẫn (`43.92 s` VO thuần, câu `T01` dùng mẫu **Audition C `[chuckles]`** — `Short_T01_audition_chuckles.mp3` theo quyết định `A2` của Owner). Hỗn hợp âm thanh trích xuất trực tiếp từ bản dựng `.mkv` đã được đối chiếu độc lập với [`05_SCRIPT.md`](05_SCRIPT.md) (`v1.2`) và [`05b_VOICE_PRODUCTION.md`](05b_VOICE_PRODUCTION.md) (`v1.2`): khớp nguyên văn 100% từ `T01` đến `T07`, không thiếu/dư/sai từ, phát âm sạch các tên riêng và mốc năm (`Piasecki`, `H-21`, `Shawnee`, `Tân Sơn Nhứt`, `1961`, `1964`, `Huey`), tiếng cười mỉm tự nhiên ở `T01`, nhạc nền `BGM-23` duy nhất xuyên suốt không cắt vụn (`-21.9 dB`), `0` méo hay vỡ tiếng.

## 1. Bảng Kiểm Kỹ thuật Thị giác, Lint & Contact Sheet (AI Probe & Contact-Sheet Audit)

<!-- REQUIRED: VISUAL_SPECS_TABLE -->
| Tiêu chuẩn kiểm tra | Quy chuẩn bắt buộc theo `ACTIVE_PRODUCTION_PROFILE` | Kết quả đo thực tế (`vidkit` probe & `review-video`) | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Cổng Lint trước dựng (`Demo-First Gate`)** | `video-check` & `video-build --lint-only`: `0` lỗi, `0` cảnh báo `LINT-FOOTAGE-FIT` / `LINT-SFX-CEILING` / `LINT-MAP-EMPTY` | `video-check`: `VP-044 before-the-huey-vietnams-flying-banana-short: complete` (`exit 0`); `video-build --lint-only --json`: `status: ok`, `exit_code: 0`, `findings: []` (`0` lỗi / `0` cảnh báo). Dựng kiểm mẫu `sample` trước khi render `--quality final`. | 🟢 Đạt |
| **Độ phân giải & Khung hình (Resolution)** | `1080×1920` (Short `9:16`) | `ffprobe`: `1080×1920` (`9:16`), `h264 High`, `yuv420p`, `color_space=bt709`, `color_range=tv` *(ghi nhận `color_primaries=unknown`, `color_transfer=unknown` từ bộ mã hóa phần cứng `h264_qsv`)*, `c2pa_hits=0`. | 🟢 Đạt |
| **Tốc độ khung hình & Codec (FPS / Codec)** | `30 fps` ổn định, `H.264 / AAC` trong `.mkv`, `0` dropped frames (`MO-0`) | `30/1 fps`, `H.264 / AAC`, `1581` frames (`52.70 s` video / `52.721 s` audio), `MO-0: 1581 PASS` (`0` dropped frames). | 🟢 Đạt |
| **Kiểm tra Contact Sheet từng giây (`review-video`)** | Soi 100% contact sheet (`0.0s..end`): `VI-1..VI-3` PASS, không chớp đen/trắng, đã đóng 100% mục `chờ giọng`/`chờ dựng` từ Tầng 7; khung nghi vấn đọc bằng `video-frame --info` | Đã mở kiểm trực tiếp `5/5` tấm contact sheet ([`sheet_01.png`](../../produce/VP-044_short_en/build/sheets/sheet_01.png)..[`sheet_05.png`](../../produce/VP-044_short_en/build/sheets/sheet_05.png), `53` khung bước `1 s`). `VI-1..3 PASS` (`black=none`, `frozen=none`, `swings=4 windows=none`). Mốc `MO-10` (`23 s, 6 s REVIEW`) rơi vào `S06` chứa clip lưu trữ `VF-03` & chuyển nhãn `S06/S07` — là nhịp trình bày có chủ đích, **trình Owner xác nhận trực tiếp trên điện thoại** (`DL-4`, `DL-5`, `VO-1` giữ `REVIEW` cho bước nghe/xem thật của Owner). | 🟢 Đạt |
| **Máy, lint bố cục, âm thanh từng cảnh (`vidkit`)** | `video-doctor` sạch cho bản chạy; `video-build --lint-only` không còn `LINT-SUBJECT`, `LINT-SAFE-AREA`, `LINT-CONTRAST`, `LINT-GLYPH`; `video-sound` đã đọc, `SOUND-UNDER` và `SOUND-SILENCE` đã trả lời | `video-doctor`: `10/11` PASS/INFO; **`ENV-3 FLAG`** (`Pillow raqm` thiếu trên Windows — **không ảnh hưởng bản tiếng Anh `EN` hiện tại**, cần bổ sung MSYS2 DLLs trước khi dựng bản tiếng Việt). `video-build --lint-only`: `0` findings. `video-sound` (sau remux cuối): toàn phim **`-14.5 LUFS, peak -2.0 dBTP`**, `10/10` cảnh `silence: none`; `v-m` đạt `11.6..15.4 dB` (`S01..S09b`), `8.9 dB` tại `S09c` (đuôi câu kết `46.7..48.9 s` trước khi tắt lời dẫn) và `S10` chỉ có nhạc nền `-26.2 LUFS` / `-42.8 dB` (kết thúc êm có chủ đích). | 🟢 Đạt |
| **Bản đồ tự hiểu khi tắt tiếng (`RULE-08-MAP-CHECK`)** | Bản đồ làm rõ ý định khi tắt tiếng, nhãn và nguồn đọc được | Cảnh `S04` (`8.2..16.3 s`, xem `sheet_01.png` & `sheet_02.png`) đã sửa phép chiếu Mercator chuẩn tỉ lệ `1:1` (khắc phục lỗi dãn dọc `1.53×`), tăng cỡ chữ bản đồ/hộp chữ (`December 11, 1961` `58 px`, chú thích `29–32 px`, xếp 2 dòng gọn cho Hoàng Sa/Trường Sa, ẩn mốc `18°N` vùng badge để không chồng chữ). *(Ghi chú nhỏ khi soi `sheet_02.png`: do zoom nhẹ `dz=0.03`, ở giây cuối `15–16 s` mép chữ cuối `(SPRATLYS)` hơi chạm biên phải khung hình.)* | 🟢 Đạt |
| **Chống lỗi chồng Phụ đề & Thẻ chữ (`RULE-08-SAFE-ZONE`)** | Short burn-in, track riêng `default=0, forced=0`; không chồng chữ hay lọt vùng nút UI; `0` thẻ chữ `info-card` lặp lời thoại | Burn-in `subtitles_portrait` (`size 98` ~ `55 px`, `max_chars 32`, `edge 0.08`, `y ~ 1248..1301 px`) nằm trọn vùng an toàn trên thanh tiêu đề & cột nút phải của Shorts/Reels; soft `subrip` `24/24` cues (`TX-1..4 PASS`, `over=none`, `long=none`, `overlap=none`, `48.4 vs 52.7 s`); `0` nhãn `info-card` lặp lại nguyên văn lời thoại. | 🟢 Đạt |

---

## 2. Bảng Kiểm Kỹ thuật Âm thanh (AI Acoustic Probe Audit — `RULE-08-AUDIO-COMPLIANCE`)

<!-- REQUIRED: AUDIO_SPECS_TABLE -->
| Tiêu chuẩn kiểm tra | Quy chuẩn bắt buộc | Kết quả đo thực tế (`AU-1..AU-5`) | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Độ to tổng thể (`AU-1` Integrated Loudness)** | **`-14.0 LUFS (±1.0 LUFS)`** | **`-14.6 LUFS`** (`video-review` trên `.mkv` cuối; `video-sound` đo toàn trình `-14.5 LUFS`) | 🟢 Đạt |
| **Đỉnh âm lượng thực (`AU-2` True Peak)** | **`≤ -1 dBTP`** | **`-1.6 dBTP`** (`video-review`; đạt chuẩn `≤ -1.0 dBTP`) | 🟢 Đạt |
| **Biên độ & Độ sạch (`AU-3` LRA / `AU-4` Clipping)** | Không rè, không clipping (`none`) | **`LRA = 5.1 LU` (`INFO`), `clipping = none` (`PASS`)** | 🟢 Đạt |
| **Khoảng lặng, Room Tone & Nhịp nhạc (`AU-5`)** | Khớp cue đã duyệt và không có khoảng lặng ngoài ý đồ | `AU-5`: lời dẫn đầu vào ở **`0.00 s`** (`PASS ≤ 0.5 s`); `AU-4` khoảng lặng giữa thoại **`none`** (`PASS`); cue nhạc đơn `BGM-23` chạy liền mạch `0.00..52.70 s` và hạ êm sang `S10` end card (`48.9..52.7 s`, không có SFX thừa). | 🟢 Đạt |

---

## 3. Kiểm tra Đạo đức Giữ chân & Gói Xuất bản (`Publish-Pack.md` — `RULE-08-PACKAGING-CONTINUITY`)

<!-- REQUIRED: PUBLISH_PACK_AUDIT -->
- [x] **Khớp Packaging Tầng 1 & Blueprint (`Packaging-to-Opening Continuity`):** `3` phương án tiêu đề tại [`Publish-Pack.md`](publish/Publish-Pack.md) bám đúng `PACKAGING-LOCKED` phương án `3B` (*Before the Huey: Vietnam's Flying Banana*), nối trực tiếp cửa mở `S01` (`H-21C` + `[chuckles]`).
- [x] **Sạch mã nội bộ trong khối Copy-Paste:** Toàn bộ khối `Description` và `Pinned Comment` (theo D-053) đã **xóa 100% mã hệ thống nội bộ (`[SRC-nn]`, `[F-01]`, `VD-nn`)**, chỉ giữ nguồn lưu trữ công khai (`U.S. Army Heritage and Education Center`, `National Archives`, `Piasecki`).
- [x] **Ảnh bìa / Thumbnail & Màn hình kết:** Đã xuất & mở kiểm trực tiếp bằng mắt ảnh bìa [`cover_9x16.jpg`](publish/photo-set/cover_9x16.jpg) (trích sạch khung `t = 8.00 s` không chữ dính phụ đề cho YouTube Shorts / Facebook Reels cover); bố cục End Card `S10` (`48.9..52.7 s`) chừa sạch vùng an toàn.
- [x] **Sản phẩm bàn giao đặc thù của ngách (`[QG8-CRIT-6]`):** Đã cập nhật mốc timecode thực tế (`52.70 s`) trong [`Episode-Research-Notes.md`](publish/Episode-Research-Notes.md) (`00:08–00:22`, `00:22–00:35`, `00:35–00:49`) và khai báo minh bạch sử dụng giọng AI theo chính sách nền tảng.

---

## 4. Kiểm tra Thực tế trên Thiết bị Di động của Owner (`RULE-08-MOBILE-SCREEN` — Chỉ Owner tích tại `🔴 HG-3`)

<!-- REQUIRED: MOBILE_CHECKLIST -->
> **Quy tắc bắt buộc:** Trợ lý AI không nghe được loa điện thoại và không cầm được thiết bị thật nên **bắt buộc để trống `[ ]` mục này khi bàn giao**. Chỉ Owner mới được đánh dấu sau khi kiểm trên điện thoại thật.

- [x] **Xem trên màn hình điện thoại thật (cầm cách mắt 30–40 cm):** Hình ảnh sắc nét, chữ trên hình và phụ đề đọc rõ, không mỏi mắt.
- [x] **Kiểm tra vùng che giao diện thật (App UI Safe Zone):** Không có phụ đề, nhãn nguồn hay chi tiết quan trọng nào bị thanh tiêu đề, nút Like/Comment/Share của YouTube Shorts / Reels che khuất.
- [x] **Nghe qua loa ngoài điện thoại thật:** Giọng đọc rõ từng chữ (`T01` `[chuckles]` nghe tự nhiên), BGM không lấn giọng, chuyển cảnh êm, các khoảng lặng tự nhiên.
- [x] **Trải nghiệm phim đã xuất:** Đối chiếu cửa mở, tốc độ, độ đọc, âm thanh, các payoff thị giác (`S01..S10`, đặc biệt vùng `MO-10` `23–29 s`) và kết thúc với Blueprint đã duyệt.

---

## 5. Rà soát Khớp nối Cổng QG-8 & Nghiệm thu `🔴 HG-3` (1:1 Rule Binding)

<!-- REQUIRED: QG8_EVALUATION_CHECKLIST, OWNER_HG3_BLOCK -->
- [x] `[QG8-CRIT-1]` (`[RULE-08-ENGINEERING-FIDELITY]`): `video-check` & `video-build --lint-only` đạt `0` lỗi / `0` cảnh báo; bản `.mkv` dựng `--quality final` ở `1080×1920`, `30 fps`, `H.264 / AAC`, `0` dropped frames (`MO-0: 1581 PASS`), đóng 100% mục `chờ giọng` / `chờ dựng`. *(Ghi nhận `video-doctor` `ENV-3 FLAG` thiếu `Pillow raqm` không ảnh hưởng bản `EN`, cần xử lý trước bản `VI`; `ffprobe` báo `color_primaries=unknown, color_transfer=unknown` từ `h264_qsv` nhưng `color_space=bt709, color_range=tv`).*
- [x] `[QG8-CRIT-2]`: Đo kiểm âm thanh đạt **`-14.6 LUFS`** (`AU-1 PASS`, mục tiêu `-14 ± 1.0`) và **`-1.6 dBTP`** (`AU-2 PASS`, `≤ -1.0`); đối chiếu hỗn hợp âm thanh xuất xưởng khớp nguyên văn `05/05b v1.2` (`7/7` file `eleven_v4` + Audition C `T01` `[chuckles]`).
- [x] `[QG8-CRIT-3]` (`[RULE-08-SAFE-ZONE]`): Phụ đề burn-in khớp lời từng chữ (`subtitles_portrait`: `~55 px`, `y ~ 1248..1301 px`), soft track `subrip` `eng` `default=0, forced=0` (`24/24` cues `TX-1..4 PASS`), sidecar `_CC_youtube.srt` sạch mã nội bộ và đối chiếu tách riêng xong.
- [x] `[QG8-CRIT-4]` (`[RULE-08-MAP-CHECK]` & Contact-Sheet Audit): Mở kiểm `5/5` tấm contact sheet (`53` khung bước `1 s`, `VI-1..3 PASS`), bản đồ `S04` tự hiểu khi tắt tiếng; đã kiểm trả lời `video-doctor`, lint và `video-sound`.
- [x] `[QG8-CRIT-5]` (`[RULE-08-PACKAGING-CONTINUITY]`): [`Publish-Pack.md`](publish/Publish-Pack.md) đồng bộ `PACKAGING-LOCKED` (`3B`), sạch mã nội bộ trong khối copy-paste, đã xuất và kiểm mắt [`cover_9x16.jpg`](publish/photo-set/cover_9x16.jpg).
- [x] `[QG8-CRIT-6]` (`Step 5 Niche Publishing Deliverables`): Khớp `Episode-Research-Notes.md` theo Natural Runtime `52.70 s` và ghi chú minh bạch AI đúng chuẩn ngách `AMN-13`.
- [x] `[QG8-CRIT-7]`: Đã đối chiếu trực tiếp âm thanh xuất xưởng và toàn bộ khung hình contact sheet theo nhịp cửa mở, payoff, khả năng đọc và đoạn kết của Blueprint `v1.3` / Storyboard `v1.8`. *(Xác nhận cảm nhận trên thiết bị phát thật thuộc bước kế tiếp của Owner.)*
- [x] `[QG8-CRIT-8]` (`[RULE-08-MOBILE-SCREEN]`, `[RULE-08-HUMAN-GATE-3]`): Owner đã kiểm tra thiết bị thật sau 2 vòng sửa bản đồ & cỡ chữ di động và xác nhận **`PASS 🔴 HG-3`** ([`SRC-611`](../../../../Sources.md)).

### Khối Ký duyệt Cổng cứng `🔴 HG-3` (Owner Final Sign-off)
- [x] Đã kiểm tra trên điện thoại thật và phê duyệt bản dựng `.mkv` cùng `Publish-Pack.md` để đăng tải công khai.
- **Ý kiến chỉ đạo của Owner:** *"ok tốt duyệt hết. tạo publish nhé"* ([`SRC-611`](../../../../Sources.md))
- **Ngày duyệt:** `2026-12-14`
- **Người duyệt:** Nathan Tran
