# 08 — Kiểm định Chất lượng Bản dựng Cuối (`Final QC & Deliverables`)

<!-- SCHEMA: FINAL_QC_V3 -->
- **Video:** Có cả kho vàng, nhưng quên mất mật khẩu (`ali-baba-forty-thieves-2026-trailer-cassim`)
- **Định dạng:** Bản ngắn `9:16`
- **Hồ sơ Sản xuất & QC (`ACTIVE_PRODUCTION_PROFILE`):** `Profile A: Short 9:16` (`VP-046_vi` · `80,70 s`)
- **Ngôn ngữ:** Tiếng Việt
- **Ngách:** `AMN-16_World-Tales-Retold-Vietnamese`
- **Ngày lập:** `2026-12-17`
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.0` · `UPSTREAM_VERSIONS: 02, 05 v3.0, 05b, 06 Rev 2, 06b Rev 2, 07 PASS HG-2` · `LAST_VALIDATED: 2026-12-17`
- **Tệp xuất bản & Mã băm (`D-056`):** `produce/VP-046_vi/build/ali-baba-forty-thieves-2026-trailer-cassim.mkv` (`sha256: a33bde3a7e68a9121eccd17907f2f253ed71f445c20aba7271d1b38ded669c51` · `sha256_12: a33bde3a7e68` · `28.797.054` byte = `27,5 MiB` · `2421` frames · `80,72 s`)
- **Cổng chất lượng:** `QG-8` — 🔴 **HUMAN GATE 3 (Owner Physical Mobile Sign-off)**
- **Kết luận của bản trước Rev 3:** **`🟡 Chờ Owner kiểm điện thoại & duyệt (HG-3)`**

---

- **Container/subtitle verification (`D-185`):** Container Matroska (`matroska,webm`), chỉ `2` luồng bên trong `.mkv` (`Stream 0`: video `H.264 High yuv420p` `1080×1920`, `30/1 fps`; `Stream 1`: audio `AAC-LC 48000 Hz stereo` `default=1`), **`0` track phụ đề nhúng bên trong `.mkv`** (tu chỉnh `D-185` 2026-12-17 chống lỗi Windows Media Player hiện double-subtitle); tệp phụ đề rời `produce/VP-046_vi/build/ali-baba-forty-thieves-2026-trailer-cassim_CC_youtube.srt` (`33/33` cues) xuất đúng chuẩn (`DL-1 PASS`, `DL-2 PASS: no track`, `DL-3 INFO`); phụ đề burn-in nằm sạch trên video tại `subtitles_portrait.bottom: 0.725`.
- **Audio-to-script evidence:** Bộ `22` WAV giọng `Trọng Nhân` (`T01..T22`, `73,76 s` đọc thật, đã duyệt STT Scribe `0` tag đọc thành chữ ở `05b §5a`) + `timeline_voice.wav` (`SHA-256` khóa trong `build/timeline_voice.hash`) phối cùng `MUS-PART1` (`bgm-nhac-goc.mp3`), `MUS-PART2` (`bgm-nohumor-58-80.mp3` tạo bằng ElevenLabs Music API), `AMB-HOUSE` (`amb-house-night.mp3` tạo bằng ElevenLabs Sound Effects) và `SFX-25/35/41/42/47`; đo máy `video-sound` & `probe.py` khớp `100%` mốc lời thoại và `SIL-01` (`43,8–44,6 s`). Phần nghe sắc thái, phát âm `"server"` (`T15`) và `"kéo rương"` (`T05`) qua loa điện thoại giữ mở cho Owner xác nhận tại `🔴 HG-3`.

> **2026-12-17 · Rev 3 đang REWORK.** [Storyboard và animatic bố cục](06_VISUAL_STORYBOARD.md) thay cách dàn trang. Kết quả, mã băm và cổng duyệt bên dưới chỉ ghi nhận bản trước. Chờ tranh còn thiếu, kiểm lại QG-7 và bản Full HD có âm trước HG-3.

## 1. Bảng Kiểm Kỹ thuật Thị giác, Lint & Contact Sheet (`AI Probe & Contact-Sheet Audit`)

| Tiêu chuẩn kiểm tra | Quy chuẩn bắt buộc theo `ACTIVE_PRODUCTION_PROFILE` | Kết quả đo thực tế (`vidkit` & `probe.py`) | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Cổng Lint trước dựng (`Demo-First Gate`)** | `video-check` & `video-build --lint-only`: `0` lỗi, `0` `LINT-SUBJECT` / `LINT-SAFE-AREA` | `video-check`: `ok` (`0` findings); `--lint-only`: `ok` (`0` findings); đã kiểm trước bản nháp `1 fps` sạch & có dải đỏ `--safe-zone` (`_draft1fps.mkv` & `_draft1fps_zones.mkv`, `DL-1..3 PASS`) | **`🟢 Đạt`** |
| **Độ phân giải & Khung hình** | `1080×1920` (`9:16`), đúng chuẩn ảnh nguồn (có miễn trừ `459×816` cho `VP-046_vi`) | `ffprobe`: **`1080×1920`** (`H.264 High yuv420p`, `2.85 Mbit/s`, `28.797.054` byte = `27,5 MiB <= 50 MiB` theo `D-028`) | **`🟢 Đạt`** |
| **Tốc độ khung hình & Thời lượng** | `30 fps` ổn định, `0` dropped frames, đồng bộ âm–hình `<= 0,1 s` | `ffprobe`: `r=30/1`, `avg=30/1 fps`, `MO-0 = 2421` frames (`0` dropped), `v=80.70 s, a=80.721 s` (`+0.02 s <= 0.1 s`), `color_space=bt709, color_range=tv` (`DL-1..2 PASS`, `DL-3 INFO`) | **`🟢 Đạt`** |
| **Kiểm tra Contact Sheet & Chủ thể (`review-video` & `CH-8 §2a`)** | Mở kiểm `100%` `sheet_01..02.png` & `storyboard_01..03.png`, `VI-1..3 PASS`, `0` lặp mặt cùng nhân vật | `video-make` dựng lại `2421` frames (`7` tờ `sheets/sheet_01..07.png`): `VI-1` `0` khung đen; `VI-2` `0` đóng băng `>= 1,5 s`; `VI-3` `0` chớp (`swings=0`); `MO-8`: `6` cuts (`min 3,8 s, median 6,5 s`); **đã bỏ hoàn toàn kiểu ghép đầu lơ lửng đè thân/giày:** `S02` tách thành `S02A` (cận tay + nhẫn chạm khe đá, `0` lộ mặt) → `S02B` (cắt trọn `VA-02` cả tay & mặt trong 1 bức tranh), `S08` tách thành `S08A` (`VA-06`) → `S08B` (cắt trọn `VA-07`, `0` hộp tay cắt nửa), giữ `S04`, `S05A → S05B`, `S10`, `S14`, `S16B`. | **`🟢 Đạt`** |
| **Máy, bố cục, âm thanh từng cảnh (`vidkit`)** | `video-doctor` `0` FLAG; `video-sound` đã kiểm toàn bộ `17` cảnh | `video-doctor`: `11/11 PASS` (`libraqm 0.11.0`); `video-build --lint-only`: `0` findings; `video-sound`: `SOUND-SILENCE` duy nhất tại `SC-S09` (`43,8–44,6 s` = `SIL-01` chủ ý) và `4` `SOUND-QUIET` nhẹ ở mở/lặng/outro (`30,5–41,0 dB`) | **`🟢 Đạt`** |
| **Thẻ nguồn AI & C2PA (`TE-10`)** | Nhãn `"Minh họa do AI vẽ"` rõ xuyên suốt; `0` metadata `C2PA` | Trên cả `5` tờ contact/storyboard đều hiện rõ nhãn `"Minh họa do AI vẽ"` gọn vùng an toàn trên; `probe.py TE-10`: **`0` chữ ký `C2PA`** (`PASS`) | **`🟢 Đạt`** |
| **Chống chồng Phụ đề, Hook & CTA (`SAFE-ZONE`)** | Burn-in `9:16` + soft SRT default off; `0` đè UI `15%` trên / `26%` đáy | Kiểm trực quan cả video `--safe-zone` (`288 / 499 px`) và `storyboard_01..03`: `OV-S01-HOOK` (`y=0,17`), mọi ô inset (`y<=0,655`), phụ đề (`subtitles_portrait.bottom=0,725`) và `OV-S16B-CTA` (`top=0,635`) đều sạch khỏi vùng che; `TX-1/3/4 PASS`, `TX-2 REVIEW` (`6` dòng SRT gốc dài `> 42` ký tự, nhưng chữ burn-in trên video đã ngắt gọn `<= 2` dòng) | **`🟢 Đạt`** |

---

## 2. Bảng Kiểm Kỹ thuật Âm thanh (`AI Acoustic Probe Audit`)

| Tiêu chuẩn kiểm tra | Quy chuẩn bắt buộc | Kết quả đo thực tế (`probe.py` & `video-sound`) | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Độ to tổng thể (`AU-1` Integrated Loudness)** | **`-14.0 LUFS (±1.0 LUFS)`** | `video-review AU-1`: **`-14.5 LUFS`** (`PASS`) | **`🟢 Đạt`** |
| **Đỉnh âm lượng thực (`AU-2` True Peak)** | **`≤ -1.0 dBTP`** | `video-review AU-2`: **`-1.1 dBTP`** (`PASS`) | **`🟢 Đạt`** |
| **Biên độ (`AU-3` LRA) & Điểm cắt (`AU-4` / clipping)** | Ổn định, `0` clipping | `LRA = 3,6 LU`, `AU-5` tiếng vào ở `0,00 s` (`PASS`) | **`🟢 Đạt`** |
| **Khoảng lặng, Room Tone & Nhịp nhạc (`AU-5`)** | Khớp cue đã duyệt, `0` khoảng lặng ngoài ý đồ | `video-review AU-4`: phát hiện duy nhất **`43,8–44,6 s`** (`SIL-01` sau `T12` trước `T13`, đúng thiết kế `06b`); `SC-S12..S16B` nhạc nền trầm `BGM-02` và `SFX-35` vó ngựa `67,78 s` vào trước ô `VA-11` (`68,16 s`) | **`🟢 Đạt`** |

---

## 3. Kiểm tra Gói Xuất bản (`Publish-Pack.md` — `RULE-08-PACKAGING-CONTINUITY`)

- [x] **Định vị Audience-First (`D-233`) & Khớp bản cắt:** Đã lập đủ bảng `Audience Intent`, `3` phương án Tiêu đề/Bìa khác góc hứa (`<= 55` ký tự), Mô tả *benefit-first* và Bình luận ghim tự nhiên tại [`publish/Publish-Pack.md`](publish/Publish-Pack.md).
- [x] **Sạch mã nội bộ trong khối Copy-Paste (`D-053`):** Đã kiểm 100% khối mô tả và bình luận ghim không chứa `[SRC-nn]`, `[F-nn]`, `VA-nn` hay mã hệ thống nội bộ.
- [ ] **Ảnh bìa dọc `1080×1920`, Tên kênh & Xác nhận bản quyền trước đăng:** Chờ Owner chốt tên kênh (`Pilot-Brief.md §3`), chọn 1 trong 3 cặp Tiêu đề/Cover (`S01` vs `S09` vs `S13`), cung cấp tên công cụ tạo [bgm-nhac-goc.mp3](sounds/bgm-nhac-goc.mp3) vào [`Ho-so-ban-quyen.md`](../../Ho-so-ban-quyen.md) và xác nhận quyền thương mại của công cụ ImageGen trước khi bấm đăng công khai.

---

## 4. Kiểm tra Thực tế trên Thiết bị Di động của Owner (`RULE-08-MOBILE-SCREEN` — Chỉ Owner tích tại `🔴 HG-3`)

> **Quy tắc bắt buộc:** Trợ lý AI không nghe được loa điện thoại và không cầm được thiết bị thật nên **bắt buộc để trống `[ ]` mục này khi bàn giao**. Chỉ Owner mới được đánh dấu sau khi kiểm trên điện thoại thật.

- [ ] **Xem trên màn hình điện thoại thật (cầm cách mắt 30–40 cm):** Kiểm tra độ sắc nét thực tế của bộ ảnh `459×816 px` phóng `1080×1920` (đặc biệt `S02A` cận tay, `OV-S04-DETAIL`, `S10`), chữ trên hình và phụ đề đọc rõ, không mỏi mắt.
- [ ] **Kiểm tra vùng che giao diện thật (App UI Safe Zone):** Xem thử trên giao diện YouTube Shorts / Facebook Reels xem phụ đề (`bottom 0,725`), nhãn AI và End Card (`top 0,635`) có bị thanh tiêu đề hoặc nút bấm che khuất không.
- [ ] **Nghe qua loa ngoài điện thoại thật:** Nghe `1×` toàn bộ `80,70 s`: giọng `Trọng Nhân` rõ từng chữ (`"server"` `T15`, `"kéo rương"` `T05`, nhịp `T14`), đoạn `SIL-01` `43,8–44,6 s` ngắt dứt khoát, nhạc trầm `58,26–80,70 s` và tiếng vó ngựa `67,78 s` cân bằng.
- [ ] **Trải nghiệm phim đã xuất:** Đối chiếu mở hang `B01`, cao trào `Vừng ơi / Lúa mạch ơi`, cú hẫng `SIL-01`, vùng nghiêm `[NO-HUMOR ZONE]` và kết `CÒN TIẾP` với ý đồ đạo diễn đã duyệt.

---

## 5. Rà soát Khớp nối Cổng `QG-8` & Nghiệm thu `🔴 HG-3`

- [x] `[QG8-CRIT-1]`: `video-check` & `--lint-only` đạt `0` lỗi; master `.mkv` `1080×1920 @ 30 fps`, `H.264 High / AAC`, `2421` frames (`0` dropped), đã kiểm nháp `1 fps` sạch & `--safe-zone`.
- [x] `[QG8-CRIT-2]`: `video-review` đo `-14,5 LUFS`, `-1,1 dBTP` (`PASS`), đúng giọng `Trọng Nhân` `22` WAV và giữ đúng `SIL-01` `43,8–44,6 s`.
- [x] `[QG8-CRIT-3]`: Phụ đề khớp từng từ với bản duyệt, sạch vùng `15%` trên & `26%` đáy, đóng gói Matroska (`0` track phụ đề nhúng bên trong `.mkv` chống double-subtitle + sidecar `_CC_youtube.srt`, `DL-1/DL-2 PASS`, `DL-3 INFO`).
- [x] `[QG8-CRIT-4]`: Đã mở kiểm `S02A`/`S02B`/`S08A`/`S08B` (`sheet_01.png`, `sheet_04.png`, `comic-page-states-full.jpg`) đối chiếu ảnh nguồn, `0` ghép đầu đè thân/giày khác cảnh / `0` đè chữ; `video-doctor` `11/11`, `video-sound` đã kiểm đủ `17` cảnh.
- [x] `[QG8-CRIT-5]`: `Publish-Pack.md` hoàn chỉnh chuẩn `D-233`, sạch mã nội bộ (`D-053`), giữ nguyên ràng buộc không hứa link Long giả.
- [x] `[QG8-CRIT-6]`: Đã gắn đủ nhãn `"Minh họa do AI vẽ"`, nguồn Galland/Gutenberg + AI trên màn hình kết (`§8`), `C2PA = 0`; còn chờ Owner chốt tên công cụ `bgm-nhac-goc.mp3` + điều khoản ImageGen & chọn kênh trước khi công khai.
- [x] `[QG8-CRIT-7]`: Đã đối chiếu toàn bộ chuỗi `0–80,70 s` trên khung xuất và đo âm cuối; chờ nghe thật `1×` trên loa điện thoại của Owner.
- [ ] `[QG8-CRIT-8]` (`🔴 HG-3`): Để trống cho Owner (`Nathan Tran`) kiểm tra điện thoại thật (Mục §4) và ký duyệt phát hành.

### Khối Ký duyệt Cổng cứng `🔴 HG-3` (Owner Final Sign-off)
- [ ] Đã kiểm tra trên điện thoại thật, xác nhận tên công cụ `bgm-nhac-goc.mp3` + quyền thương mại ImageGen, chọn kênh đăng và phê duyệt `produce/VP-046_vi/build/ali-baba-forty-thieves-2026-trailer-cassim.mkv` cùng [`Publish-Pack.md`](publish/Publish-Pack.md) để đăng tải công khai.
- **Ý kiến chỉ đạo của Owner:** [Ghi nguyên văn nghiệm thu phát hành]
- **Ngày duyệt:** [YYYY-MM-DD]
- **Người duyệt:** Nathan Tran
