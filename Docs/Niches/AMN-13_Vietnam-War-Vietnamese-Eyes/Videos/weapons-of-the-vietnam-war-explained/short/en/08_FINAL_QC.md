# 08 — Kiểm định Chất lượng Bản dựng Cuối (Final QC & Deliverables — Bản ngắn 9:16)

<!-- SCHEMA: FINAL_QC_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, NICHE_NAME, DATE, FINAL_RENDER_PATH, STATUS, HG3_APPROVAL -->
- **Video:** The Weapons of the Vietnam War Explained — Funnel Short (`weapons-of-the-vietnam-war-explained`)
- **Định dạng:** Bản ngắn 9:16 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Sản xuất & QC (`ACTIVE_PRODUCTION_PROFILE`):** `Profile A: Short 9:16` (`1080×1920 @ 30 fps`, YouTube Shorts & Facebook Reels, nền **Dark Cinematic** `D-217` + bảng màu Đồng Chiến Trận `CH-8`).
- **Ngôn ngữ:** Tiếng Anh <!-- ENUM: "Tiếng Anh", "Tiếng Việt" -->
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-14 <!-- FORMAT: YYYY-MM-DD -->
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.0` (`v2 final render`) · `UPSTREAM_VERSIONS: 01 v1.2, 02 v2.1, short/03 v1.2 (HG-1 LOCKED), short/04 v1.1, short/05 v1.2, short/05b v1.2, short/06 v1.0, short/07 PASS (2026-12-14)` · `LAST_VALIDATED: 2026-12-14`
- **Tệp xuất bản & Mã băm (`D-056`):** `produce/VP-040_en/build/weapons-of-the-vietnam-war-explained.mkv` (`sha256_12: a35d51dd8feb`, `1893` frames, `63.10 s`, `24.11 MiB` / `25,277,907 bytes`; SRT kèm `weapons-of-the-vietnam-war-explained_CC_youtube.srt` `srt_sha256_12: 6f86f54de7d0`)
- **Cổng chất lượng:** `QG-8` — 🔴 **HUMAN GATE 3 (Owner Physical Mobile Sign-off)**
- **Kết luận:** 🟡 Chờ Owner kiểm điện thoại & duyệt (HG-3) <!-- ENUM: "🟡 Chờ Owner kiểm điện thoại & duyệt (HG-3)", "🟢 Đã nghiệm thu (PASS HG-3 — Sẵn sàng đăng)" -->

---

- **Container/subtitle verification (`D-185`):** Container `matroska,webm` (`H.264 High L4.1 yuv420p` `1080×1920 @ 30 fps` + `AAC-LC 48 kHz stereo` + `subrip` `eng` `default=0, forced=0`, `24/24` cues matching `produce/VP-040_en/build/weapons-of-the-vietnam-war-explained_CC_youtube.srt`, `last cue end 61.240 s < 63.100 s`). Phụ đề đốt sẵn (`burn-in` chuẩn `D-186` Short `9:16`) dựng từ `timeline.json` qua `pack.json` (`size: 80` $\approx 45\text{ px}$ hiển thị thực, `bottom: 0.705` $\approx 1354\text{ px}$, `max_chars: 33`) nằm hoàn toàn trong vùng an toàn `bottom >= 28%` (`y <= 1382 px`). Số metadata `C2PA / JUMBF` trong `.mkv`: **`0` hits** (`CH-9`). *(Cần người kiểm trên trình phát / điện thoại tại `§4` để xác nhận không chồng hai lớp phụ đề `DL-4`.)*
- **Audio-to-script evidence (`VO-1`):** `12/12` tệp thoại đơn lẻ `Chuck Miller · Eleven v4` (`assets/audio/T01..T12`, tổng `54.00 s` thoại thô / `1.03 MiB`, `0` lỗi giải mã `ffmpeg`, `max ZCR = 0.1514`, bao gồm `T07` `[chuckles]` `3.52 s` đã audition) được đóng gói vào `VP-040_en` đối chiếu 1:1 với [`05_SCRIPT.md`](05_SCRIPT.md) (`v1.2`, `142` đơn vị đọc) và [`05b_VOICE_PRODUCTION.md`](05b_VOICE_PRODUCTION.md) (`v1.2`). Chính tả hiển thị trên `timeline.json` / `.srt` đã chuẩn hóa (`K-50M`, `PPSh-41`, `MAT-49`, `1941`, `1962`, `1983`) tách khỏi chính tả đọc âm ở `05b`. Đo âm lượng sau mix trên bản cuối: `-14.6 LUFS`, `-1.6 dBTP`, `0` đoạn lặng bất thường (`AU-4: none`). *(Chờ Owner nghe trực tiếp loa ngoài điện thoại tại `§4` cho phần xác nhận `VO-1`.)*

---

## 1. Bảng Kiểm Kỹ thuật Thị giác, Lint & Contact Sheet (AI Probe & Contact-Sheet Audit)

<!-- REQUIRED: VISUAL_SPECS_TABLE -->
| Tiêu chuẩn kiểm tra | Quy chuẩn bắt buộc theo `ACTIVE_PRODUCTION_PROFILE` | Kết quả đo thực tế (`vidkit` probe & `review-video`) | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Cổng Lint trước dựng (`Demo-First Gate`)** | `video-check` & `video-build --lint-only`: `0` lỗi, `0` cảnh báo `LINT-FOOTAGE-FIT` / `LINT-SFX-CEILING` / `LINT-MAP-EMPTY` | `vidkit video-check VP-040_en`: `complete`; `video-build --lint-only`: `0 issues` (`phase lint: 0.09 s` trong `video-make --quality final --workers 5 --scene-cache on --accept`, `109.10 s` tổng); `0` cảnh báo `LINT-FOOTAGE-FIT` / `LINT-SAFE-AREA` / `LINT-AI-DISCLOSURE`. | 🟢 Đạt |
| **Độ phân giải & Khung hình (Resolution)** | `1080×1920` (Short `9:16`) | `ffprobe`: `1080×1920` (`display_aspect_ratio 9:16`, `SAR 1:1`, `bt709`, `yuv420p`, `bit_rate 3.20 Mbps`). | 🟢 Đạt |
| **Tốc độ khung hình & Codec (FPS / Codec)** | `30 fps` ổn định, `H.264 / AAC` trong `.mkv`, `0` dropped frames (`MO-0`) | `30/1 fps` (`h264_nvenc` / `aac 48000 Hz stereo`), `1893/1893` frames rendered (`63.10 s`), `MO-0 PASS` (`frames with YDIF = 1893`). | 🟢 Đạt |
| **Kiểm tra Contact Sheet từng giây (`review-video`)** | Soi 100% contact sheet (`0.0s..end`): `VI-1..VI-3` PASS, không chớp đen/trắng, khung nghi vấn đọc ảnh gốc | Đã mở kiểm **6/6 contact sheets** (`sheet_01.png`..`sheet_06.png`, bước `1s`, `64` ô) + trích kiểm **`5` khung full-res `1080×1920`** (`14.4s`, `29.5s`, `38.0s`, `55.0s`, `60.5s`) từ `.mkv` cuối. Kết quả v2: `VI-1: none PASS` (hết khung đen `14.3–14.5s` nhờ `crossfade 0.45s` + `fill: true`), `VI-2: none PASS` (thêm `move` `1.03 top` ở `S07`), `VI-3: PASS` (`swings=1`), `MO-8` (`7` cuts, `min 3.4s`, `median 6.9s`), `MO-10` (`0s, 1s PASS`). | 🟢 Đạt |
| **Máy, lint bố cục, âm thanh từng cảnh (`vidkit`)** | Không còn `FLAG`; sạch `LINT-SUBJECT`, `LINT-SAFE-AREA`, `LINT-CONTRAST`, `LINT-GLYPH`; `video-sound` đã đọc | `vidkit video-make` + `video-review`: **`0` FLAG** (`flag: []`, chỉ còn `3` mục `REVIEW` dành cho người: `DL-4`, `DL-5`, `VO-1`). Các điểm v1 mức cao đều đã đóng: `S05` nhánh `MAT-49` lùi gọn `x <= 840 px`; `S07` scrim hạ xuống `0.514` mở trọn dòng chữ cuối `67.a`; cỡ chữ plate tăng lên `22–25 px` (`S10` 2 dòng gọn trên đáy an toàn). | 🟢 Đạt |
| **Bản đồ tự hiểu khi tắt tiếng (`RULE-08-MAP-CHECK`)** | Bản đồ làm rõ ý định khi tắt tiếng, nhãn và nguồn đọc được, đủ `Hoàng Sa / Trường Sa` | Đã kiểm `S03` trên `sheet_02` (`15.0s–20.0s`) + `f_14.4.png`: nền `dark` `FX-08` `fill=true` (`1080×1920`, không khung hộp thừa), lớp phủ `PL-503` đặt tiêu đề `FIG. 1 · DESIGN TRANSFER SCHEMATIC / 3-Country Origin Trail`, tuyến đồng `USSR (1941) -> China (Type 50) -> Hanoi (1962)` tách biệt, `Hoàng Sa (Paracel)` & `Trường Sa (Spratly)` `side="r"` tách sạch khỏi bờ biển & nằm rõ trên thanh `scale_bar`. | 🟢 Đạt |
| **Chống lỗi chồng Phụ đề & Thẻ chữ (`RULE-08-SAFE-ZONE`)** | Short burn-in đúng safe zone, track riêng `default=0 forced=0`, `0` chuỗi thẻ chữ lặp lời | `TX-1..TX-4 PASS` (`24/24` cues, `over=none`, `long=none` theo `max_chars: 33`, `lines>2=none`, `short=none`, `overlap=none`, `61.2 vs 63.1s`). Đã kiểm `FX-19` `source-tag` ở `y ≈ 236 px` (`size: 42` $\approx 23\text{ px}$), nhãn plate ở `y >= 305 px`, phụ đề burn-in ở `y <= 1358 px` (`~45 px`), `S11` chữ `Watch via Related Video below` tách sạch khỏi vùng phụ đề. | 🟢 Đạt |

---

## 2. Bảng Kiểm Kỹ thuật Âm thanh (AI Acoustic Probe Audit — `RULE-08-AUDIO-COMPLIANCE`)

<!-- REQUIRED: AUDIO_SPECS_TABLE -->
| Tiêu chuẩn kiểm tra | Quy chuẩn bắt buộc | Kết quả đo thực tế (`AU-1..AU-5` & `video-sound`) | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Độ to tổng thể (`AU-1` Integrated Loudness)** | **`-14.0 LUFS (±1.0 LUFS)`** | Trên `.mkv` cuối (`video-review`): **`-14.6 LUFS`** (`video-sound` pre-encode mix: `-14.5 LUFS`). | 🟢 Đạt |
| **Đỉnh âm lượng thực (`AU-2` True Peak)** | **`≤ -1.0 dBTP`** | Trên `.mkv` cuối (`video-review`): **`-1.6 dBTP`** (`video-sound`: `-2.0 dBTP`). | 🟢 Đạt |
| **Biên độ & Độ sạch (`AU-3` LRA / Clipping)** | Không rè, không clipping (`none`), `v-m >= 12 dB` toàn tuyến | `AU-3 LRA = 4.9 LU`; `0` clipping; `video-sound` `11/11` cảnh đều đạt độ tách giọng/nhạc `v-m` từ **`13.2 dB`** (`SC-S10`, do chớm nhạc `BGM-23`) đến **`19.7 dB`** (`SC-S08`) — khắc phục hoàn toàn 2 cảnh `SC-S07/S09` `9.3/10.1 dB` của v1 sau khi tăng mức `BGM-24` lên `17 dB` ở `36.8–53.3s`. | 🟢 Đạt |
| **Khoảng lặng, Room Tone & Nhịp nhạc (`AU-5`, `AU-4`)** | Thoại đầu `<= 0.5 s` hoặc hold mở hợp lệ; `0` khoảng lặng ngoài ý đồ `>= 0.8 s` trong lời nói | `AU-5: 0.00 s PASS` (bắt đầu tiếng room tone + shutter ở `0.00–0.05 s`, thoại `T01` vào ở `0.60 s`); `AU-4: none PASS` (không có khoảng lặng `>= 0.8 s` bất thường giữa lời; giữ chủ ý `0.90 s` nhìn trang `VA-41` ở `36.8–37.7 s` và `1.86 s` giữ vùng chạm Related Video ở `61.24–63.10 s`). *(Chờ Owner nghe loa điện thoại tại `§4`.)* | 🟢 Đạt *(AI probe)* |

---

## 3. Kiểm tra Đạo đức Giữ chân & Gói Xuất bản (`Publish-Pack.md` — `RULE-08-PACKAGING-CONTINUITY`)

<!-- REQUIRED: PUBLISH_PACK_AUDIT -->
- [x] **Khớp Packaging Tầng 1 & Blueprint (`Packaging-to-Opening Continuity`):** `3` phương án tiêu đề (`44`, `41`, `45` ký tự — đều `<= 55` ký tự, `0` dấu hai chấm/gạch dài sáo rỗng, bám sát *PACKAGING-LOCKED* tại `short/03` Module 2) và `cover_9x16.jpg` mở thẳng đối sánh `1941 vs 1962`.
- [x] **Sạch mã nội bộ trong khối Copy-Paste:** Toàn bộ khối `Description`, `Tags`, `Pinned Comment` (`D-053` / `D-088`) trong [`Publish-Pack.md`](publish/Publish-Pack.md) và [`Episode-Research-Notes.md`](publish/Episode-Research-Notes.md) đã **xóa 100% mã nội bộ (`[SRC-nnn]`, `[F-05]`, `[G-3]`, `VA-nn`)**, giữ đúng tên văn kiện & giấy phép nguồn (`DIA DST-1110H-394-76 PD-USGov`, `CC0`, `CC BY 2.0`, `CC BY-SA 4.0/2.0`, `VTC News 2017`) và đã gắn URL công khai trên kho `Where-They-Stood-Vietnam-War`. *(Owner chỉ cần điền `[PUBLIC LONG-FORM EPISODE URL]` khi Publish.)*
- [x] **Ảnh bìa Cover (`9:16`) & Màn hình kết phễu:** Đã xuất và mở kiểm trực tiếp `photo-set/cover_9x16.jpg` (`t = 1.5 s`, `1080×1920`); `S11` chừa `1.86 s` tĩnh sạch & đường chỉ `Watch via Related Video below` cao trên vùng chạm UI đáy.
- [x] **Sản phẩm bàn giao đặc thù của ngách (`[QG8-CRIT-6]`):** Đã hoàn thiện [`short/en/publish/Episode-Research-Notes.md`](publish/Episode-Research-Notes.md) khớp timecode `63.10 s`, ghi chú khai báo AI (`Modified or synthetic content = Yes`), xác nhận **`0` C2PA** trong `.mkv` và hướng dẫn cross-post Facebook Reels.

---

## 4. Kiểm tra Thực tế trên Thiết bị Di động của Owner (`RULE-08-MOBILE-SCREEN` — Chỉ Owner tích tại `🔴 HG-3`)

<!-- REQUIRED: MOBILE_CHECKLIST -->
> **Quy tắc bắt buộc:** Trợ lý AI không nghe được loa điện thoại và không cầm được thiết bị thật nên **bắt buộc để trống `[ ]` mục này khi bàn giao**. Chỉ Owner mới được đánh dấu sau khi kiểm trên điện thoại thật.

- [ ] **Xem trên màn hình điện thoại thật (cầm cách mắt 30–40 cm):** Chữ trên hình (`1941 vs 1962`, sơ đồ `MAT-49` ở `S05`, đoạn trích `67.a` ở `S08`, `5` hiện vật + credit ở `S10`) và phụ đề đốt sẵn (`~45 px`) đọc sắc nét, không mỏi mắt.
- [ ] **Kiểm tra vùng che giao diện thật (App UI Safe Zone):** Phụ đề (`y <= 1358 px`), `source-tag` trên (`y ≈ 236 px`), nhãn đảo `Hoàng Sa / Trường Sa` (`S03`) và chữ dẫn `Watch via Related Video below` (`S11`) không bị thanh tiêu đề, nút Like/Comment/Share hay tên kênh của YouTube Shorts / Facebook Reels che khuất.
- [ ] **Nghe qua loa ngoài điện thoại thật:** Giọng `Chuck Miller` (`T01..T12`, kể cả `[chuckles]` tại `T07`) rõ từng chữ, `BGM-24 / BGM-23` không lấn giọng, `SFX` không chói gắt, nhịp thở `0.60s` mở đầu / `0.90s` mở trang `VA-41` / `1.86s` cuối tự nhiên.
- [ ] **Kiểm tra phụ đề trên trình phát & Studio (`DL-4`, `DL-5`):** Kiểm `.mkv` ở bản Draft/Unlisted hoặc VLC trên điện thoại để chắc không bị chồng 2 lớp phụ đề khi xem Shorts và kiểm `Related Video` trỏ đúng về tập dài *The Weapons of the Vietnam War Explained*.

---

## 5. Rà soát Khớp nối Cổng QG-8 & Nghiệm thu `🔴 HG-3` (1:1 Rule Binding)

<!-- REQUIRED: QG8_EVALUATION_CHECKLIST, OWNER_HG3_BLOCK -->
- [x] `[QG8-CRIT-1]` (`[RULE-08-ENGINEERING-FIDELITY]`): Demo/Scene-First Gate đạt (`video-check`: `complete`, `video-build --lint-only`: `0` issues); master `.mkv` `1080×1920`, `30 fps`, `H.264 High / AAC 48 kHz`, `1893` frames (`MO-0 PASS`, `0` dropped frames), mọi hạng mục cần sửa từ v1 đã xử lý xong.
- [x] `[QG8-CRIT-2]`: `AU-1` `-14.6 LUFS`, `AU-2` `-1.6 dBTP`, `AU-3` `4.9 LU`, `AU-4: none`, `AU-5: 0.00 s`; `video-sound` `11/11` cảnh `v-m >= 13.2 dB`; `12/12` tệp thoại `Chuck Miller · Eleven v4` (`54.00 s`) khớp 1:1 `05_SCRIPT.md v1.2` & `05b v1.2`.
- [x] `[QG8-CRIT-3]` (`[RULE-08-SAFE-ZONE]`): Phụ đề burn-in (`size: 80` `~45 px`, `bottom: 0.705` `~1354 px`, `max_chars: 33`) và track mềm `subrip eng default=0 forced=0` (`24/24` cues, `TX-1..TX-4 PASS`, `over=none`, `long=none`) khớp chính tả chuẩn; đã ghi riêng phần kiểm chứng Audio-to-script & container (`D-185`).
- [x] `[QG8-CRIT-4]` (`[RULE-08-MAP-CHECK]` & Contact-Sheet Audit): Đã mở kiểm **6/6 contact sheets** (`sheet_01..06.png`) + **`5` khung full-res `1080×1920`** (`0` `FLAG` còn mở); bản đồ `S03` tự hiểu khi tắt tiếng, đủ `Hoàng Sa / Trường Sa` rõ tách khỏi bờ biển và `scale_bar`.
- [x] `[QG8-CRIT-5]` (`[RULE-08-PACKAGING-CONTINUITY]`): [`Publish-Pack.md`](publish/Publish-Pack.md) đồng bộ *PACKAGING-LOCKED* (`3` title `<= 45` ký tự không sáo rỗng, khối copy-paste sạch 100% mã nội bộ, `cover_9x16.jpg` đã soi trực tiếp).
- [x] `[QG8-CRIT-6]` (`Step 5 Niche Publishing Deliverables`): [`Episode-Research-Notes.md`](publish/Episode-Research-Notes.md) hoàn chỉnh, `0` C2PA metadata (`CH-9`), khai báo `Modified or synthetic content = Yes`, giữ tệp `.mkv` trong `produce/VP-040_en/build/` (gitignored theo `D-028`, `24.11 MiB`).
- [x] `[QG8-CRIT-7]`: Đã đối chiếu toàn bộ `11` cảnh & `6` sheet từ mở đầu (`0.00 s`) đến giữ khung `Related Video` (`61.24–63.10 s`) khớp `short/03..07`.
- [ ] `[QG8-CRIT-8]` (`[RULE-08-MOBILE-SCREEN]`, `[RULE-08-HUMAN-GATE-3]`): Chờ **Owner (`Nathan Tran`)** kiểm trực tiếp trên điện thoại thật (`§4`), điền `[PUBLIC LONG-FORM EPISODE URL]` trong [`Publish-Pack.md`](publish/Publish-Pack.md), gắn `Related Video` trong YouTube Studio và ký phê duyệt **`🔴 HG-3`** trước khi đăng tải công khai lên YouTube Shorts & Facebook Reels.

### Khối Ký duyệt Cổng cứng `🔴 HG-3` (Owner Final Sign-off)
- [ ] Đã kiểm tra trên điện thoại thật và phê duyệt bản dựng `.mkv` cùng `Publish-Pack.md` để đăng tải công khai.
- **Ý kiến chỉ đạo của Owner:** [Chờ Owner nghiệm thu điện thoại]
- **Ngày duyệt:** [YYYY-MM-DD]
- **Người duyệt:** Nathan Tran

```yaml
OWNER_HG3_BLOCK:
  gate: HG-3 / QG-8
  episode: weapons-of-the-vietnam-war-explained (AMN-13 EP-01 short/en)
  status: PENDING_OWNER_REVIEW
  approved_by: null
  date: null
  selected_cover: photo-set/cover_9x16.jpg (t=1.5s from S01)
  phone_check_verified: false
  notes: "Built v2 MKV (vidkit video-make VP-040_en --quality final --workers 5 --scene-cache on --accept, h264_nvenc: sha256_12 a35d51dd8feb, 1893 frames / 63.10 s, 24.11 MiB, -14.6 LUFS, -1.6 dBTP, 0 FLAG, manifest complete, 0 C2PA). Resolved all v1 blocking/high defects: Short pack.json subtitles (size=80 ~45px, bottom=0.705 y<=1358px, max_chars=33), FX-19 source-tag (y=236px), S03 fill=True + crossfade 0.45s + PL-503 + Hoang Sa/Truong Sa side=r, S05 MAT-49 left shift, S07 scrim 0.514 + 1.03 move, S10 22px 2-line captions, BGM-24 boost to v-m >=13.2 dB. Ready for Owner phone check & HG-3 approval."
```
