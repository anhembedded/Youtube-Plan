# 08 — Kiểm định Chất lượng Bản dựng Cuối (Final QC & Deliverables)

> [Quy tắc biên tập AMN-15](../../../../rules/01_EDITORIAL_RULES.md) · Tại QG-8/HG-3, đối chiếu bản cuối trên điện thoại với tình huống và payoff thể hiện trong thumbnail, tiêu đề và mô tả.

<!-- SCHEMA: FINAL_QC_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, NICHE_NAME, DATE, FINAL_RENDER_PATH, STATUS, HG3_APPROVAL -->
- **Video:** When Weekend Plans Fall Through (`pilot01-weekend-plans`)
- **Định dạng:** Bản dài tài liệu (16:9) <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Sản xuất & QC (`ACTIVE_PRODUCTION_PROFILE`):** [`Profile A: Short 9:16` / `Profile B: Long 16:9`].
- **Ngôn ngữ:** Tiếng Anh (English) <!-- ENUM: "Tiếng Anh", "Tiếng Việt" -->
- **Ngách:** AMN-15_English-Learning-System
- **Ngày lập:** 2026-12-06 <!-- FORMAT: YYYY-MM-DD -->
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 2.0` · `UPSTREAM_VERSIONS: 01–07 + EPIC-042F/G v2` · `LAST_VALIDATED: 2026-12-06`
- **Tệp xuất bản & Mã băm (`D-056`):** `produce/VP-026_en/build/pilot01-weekend-plans.mkv` (`sha256_12: fca566125e24`, `6564` frames, `218.80` s video / `218.92` s audio, `48.5 MiB`) · `PL-01`: `produce/VP-026_en/build/pilot01_passive_listening.mkv` (`sha256_12: 3c6c096396bf`, `3718` frames, `124.02` s, `15.4 MiB`) · `Booklet`: `booklet/dist/` (`6` PNG `1200×1700` + `booklet.pdf` + `index.html`)
- **Cổng chất lượng:** `QG-8` — 🔴 **HUMAN GATE 3 (Owner Physical Mobile Sign-off)**
- **Kết luận:** 🟡 Chờ Owner kiểm điện thoại & duyệt (HG-3) <!-- ENUM: "🟡 Chờ Owner kiểm điện thoại & duyệt (HG-3)", "🟢 Đã nghiệm thu (PASS HG-3 — Sẵn sàng đăng)" -->

## Bản tái dựng để QC · 2026-12-16

- **Tệp cục bộ** `C:/Users/hoang/Videos/AMN-15/Pilot01-v235/publish-recovery/pilot01-long-qc.mp4`, SHA-256 `96a77518f0d8778bc48c43902ecdc52814f6792b7bccb55efa116171596dad2d`.
- Tái dựng từ nền v2.37, các lớp VP-032 và ORI-06, dùng Intel Quick Sync H.264. Năm cửa sổ thay âm trùng mốc mẫu của [recipe v2.39](../../owner-review/qg7-audio-revision/rebuild_v239.py). Dùng lại hai patch Notebook v2.40 ở frame 7056 và 7938, giữ frame trong café qua hai điểm sửa v2.41. Bản tái dựng có mã băm riêng.
- Đã giải mã hình/tiếng và đối chiếu mã băm luồng hình sau cân tiếng. Gain +1,8 dB và limiter oversampling cho −14,7 LUFS-I và −1,3 dBTP sau mã hóa AAC. Đo 1920×1080, 30 fps, 23.505 frame, 783,5 s; bảy mốc chương trùng biên bản. Đã soi các ô Note 01/02, hai điểm nối café, Takeaways và outro. Tệp đo, bảng ảnh và trích đoạn nghe hai cue nằm cạnh MP4.
- [QG-7 v2.41](../07_REVIEW_REPORT.md) ghi REVISE. Bản tái dựng cần khóa phụ đề và phản biện đúng SHA, gồm các mục nguồn âm và hai cue còn mở. HG-2/HG-3 và URL Notebook công khai đang chờ.

## Kiểm kỹ thuật trước nghiệm thu · v2.41

Bản duyệt hiện hành `pilot01-v241-1080p-review.mp4`. Giải mã A/V toàn tập và kiểm 23.505 frame, 1080p30, bảy chapter, 783,5 s. AAC trùng v2.40. [SHA và ảnh đối chiếu cú cắt café](../../owner-review/qg7-audio-revision/README.md#bản-duyệt-v241--2026-12-14). QC xuất bản vẫn chờ QG-7/HG-2/HG-3. Ngày 2026-12-16, lượt chuẩn bị [gói đăng](publish/Publish-Pack.md) xác nhận ba ảnh bìa, mốc chương theo biên bản và PDF Notebook sáu trang. Chưa tìm thấy tệp MP4 v2.41 tại đường dẫn bàn giao để kiểm lại SHA hoặc khóa phụ đề.

## Kiểm kỹ thuật trước nghiệm thu · v2.40

- **Tệp duyệt:** `pilot01-v240-1080p-review.mp4`, 1920×1080 @ 30 fps, 23.505 frame, 13:03,5, bảy chapter. Giải mã A/V toàn tập đạt. AAC giống v2.39 theo SHA-256, –16,4 LUFS, –1,8 dBTP. [Biên bản máy đo](../../owner-review/qg7-audio-revision/v240-review-evidence.json).
- **Nghiệm thu nhìn:** Đã soi hai ô trích sửa, giữ đúng tô từ và bố cục. Điện thoại 1× và Studio còn chờ. End Screen giữ cửa sổ 12:56,500–13:03,500 theo bản v2.35 Owner chốt.
- **Nghiệm thu nội dung:** QG-7 REVISE và HG-2/HG-3 đang mở theo [07](../07_REVIEW_REPORT.md). Bên dưới là hồ sơ lịch sử.

## Kiểm kỹ thuật trước nghiệm thu · v2.39

Bản duyệt 1080p30 dài 783,5 s, 23.505 khung và bảy chapter. Giải mã toàn bộ hình/tiếng thành công. Âm lượng tích hợp –16,4 LUFS, đỉnh thật –1,8 dBTP. [Bằng chứng và SHA](../../owner-review/qg7-audio-revision/v239-review-evidence.json). Bảng QC dưới đây lưu hồ sơ cũ. QC cuối cập nhật khi có QG-7/HG-2 và bản khóa đúng định dạng; bài kiểm điện thoại HG-3 còn mở.

---

- **Container/subtitle verification (D-185):** Matroska `.mkv` (`matroska,webm`); 1 SubRip track (`eng`, `default=1`, `forced=0`), `27/27` cues khớp `pilot01-weekend-plans.srt`; `N/A` burn-in cho Long 16:9. Player check trên thiết bị thật chờ Owner tại `HG-3`.
- **Audio-to-script evidence:** Voice takes ElevenLabs `VO-L01..L04` + `T01a..T25`, `R01..R05` (synced `05_SCRIPT.md v2.2` & `episode-learning.json`); `vidkit video-sound` đo `50/50` cảnh `SC-V00..SC-V21_END` có `0` khoảng lặng ngoài ý muốn (`silence: none`); `2` vòng Independent Per-Second Review (Round 1 `166750be` -> Fix -> Round 2 `5fee2380`) đạt `PASS` (`0` lỗi chặn/vừa/nhẹ). Nghe tai thực tế qua loa ngoài điện thoại chờ Owner tại `HG-3`.

## 1. Bảng Kiểm Kỹ thuật Thị giác, Lint & Contact Sheet (AI Probe & Contact-Sheet Audit)

<!-- REQUIRED: VISUAL_SPECS_TABLE -->
| Tiêu chuẩn kiểm tra | Quy chuẩn bắt buộc theo `ACTIVE_PRODUCTION_PROFILE` | Kết quả đo thực tế (`vidkit` probe & `review-video`) | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Cổng Lint trước dựng (`Demo-First Gate`)** | `video-check` & `video-build --lint-only`: `0` lỗi, `0` cảnh báo `LINT-FOOTAGE-FIT` / `LINT-SFX-CEILING` / `LINT-MAP-EMPTY` | `video-build` `phase lint: 0.03 s` (`0` errors, `0` `SplitAttention` warnings) | 🟢 Đạt |
| **Độ phân giải & Khung hình (Resolution)** | `1080×1920` (Short `9:16`) hoặc `1920×1080` (Long `16:9`) | `1920×1080` (`16:9` Long), `bt709/bt709/bt709/tv` (`TE-4 PASS`); `PL-01` `1920×1080` (`BT.709 PASS`) | 🟢 Đạt |
| **Tốc độ khung hình & Codec (FPS / Codec)** | `30 fps` (hoặc `24 fps` nếu dùng profile `CED-01` theo D-183) ổn định, `H.264 / AAC` trong `.mkv`, `0` dropped frames (`MO-0`) | `30.0000 fps` (`r=30/1`), `H.264 High yuv420p` / `AAC-LC 48000 Hz 2 ch`, `6564` frames (`218.80 s`), `0` dropped frames | 🟢 Đạt |
| **Kiểm tra Contact Sheet từng giây (`review-video`)** | Soi 100% contact sheet (`0.0s..end`): `VI-1..VI-3` PASS, không chớp đen/trắng, đã đóng 100% mục `chờ giọng`/`chờ dựng` từ Tầng 7; khung nghi vấn đọc bằng `video-frame --info` | `VI-1..VI-3 PASS` (`0` black, `0` freeze, `0` flash swings). **Round 2 Independent Review (`5fee2380`)**: soi `100%` (`19` sheet + `3` storyboard Main, `11` sheet PL-01, `6` trang + `index.html` Booklet) -> **`PASS`** (`0` lỗi chặn/vừa/nhẹ) | 🟢 Đạt |
| **Máy, lint bố cục, âm thanh từng cảnh (`vidkit`)** | `video-doctor` không còn `FLAG`; `video-build --lint-only` không còn `LINT-SUBJECT`, `LINT-SAFE-AREA`, `LINT-CONTRAST`, `LINT-GLYPH`; `video-sound` đã đọc, `SOUND-UNDER` và `SOUND-SILENCE` đã trả lời | `video-sound`: `50/50` cảnh `silence: none` (`SC-V10` `v-m 19.5 dB` nhẹ hơn 26–30 dB do nhạc chợ phố chủ đích); `ENV-3` thiếu `libraqm` ghi nhận không ảnh hưởng English `TPL-01..08` | 🟢 Đạt |
| **Bản đồ tự hiểu khi tắt tiếng (`RULE-08-MAP-CHECK`)** | Bản đồ làm rõ ý định khi tắt tiếng, nhãn và nguồn đọc được, kiểm chuyển động nếu được duyệt | `N/A` (tập truyện tranh + presentation `TPL-01..08`, không dùng bản đồ địa lý) | 🟢 Đạt |
| **Chống lỗi chồng Phụ đề & Thẻ chữ (`RULE-08-SAFE-ZONE`)** | MKV: Long không burn-in, track riêng default on; Short burn-in, track riêng default off; forced off; thử player không chồng chữ; `0` chuỗi thẻ chữ `info-card` lặp lời thoại | Long `.mkv` không burn-in, track `eng` `default=1, forced=0`, `DL-1..3 PASS`, `TX-1/3/4 PASS`, `TX-2`: cues `#10/#14` `43` ký tự (`REVIEW`), `0` đè mặt trên `TPL-04/05/PL-01` | 🟢 Đạt |

---

## 2. Bảng Kiểm Kỹ thuật Âm thanh (AI Acoustic Probe Audit — `RULE-08-AUDIO-COMPLIANCE`)

<!-- REQUIRED: AUDIO_SPECS_TABLE -->
| Tiêu chuẩn kiểm tra | Quy chuẩn bắt buộc | Kết quả đo thực tế (`AU-1..AU-5`) | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Độ to tổng thể (`AU-1` Integrated Loudness)** | **`-14.0 LUFS (±1.0 LUFS)`** | Main: **`-14.3 LUFS`** · PL-01: **`-14.6 LUFS`** | 🟢 Đạt |
| **Đỉnh âm lượng thực (`AU-2` True Peak)** | **`≤ -1 dBTP`** | Main: **`-1.3 dBTP`** · PL-01: **`-2.5 dBTP`** | 🟢 Đạt |
| **Biên độ & Độ sạch (`AU-3` LRA / `AU-4` Clipping)** | Không rè, không clipping (`none`) | Main: `LRA = 15.8 LU`, `AU-4: none` · PL-01: `LRA = 6.1 LU`, clipping `none` | 🟢 Đạt |
| **Khoảng lặng, Room Tone & Nhịp nhạc (`AU-5`)** | Khớp cue đã duyệt và không có khoảng lặng ngoài ý đồ | Main: `AU-5: 0.00 s PASS`, `0` khoảng lặng ngoài ý đồ trên `50/50` cảnh; PL-01 giữ `2.0 s` nghỉ chủ đích giữa các lượt | 🟢 Đạt |

---

## 3. Kiểm tra Đạo đức Giữ chân & Gói Xuất bản (`Publish-Pack.md` — `RULE-08-PACKAGING-CONTINUITY`)

<!-- REQUIRED: PUBLISH_PACK_AUDIT -->
- [ ] **Khớp Packaging Tầng 1 & Blueprint (`Packaging-to-Opening Continuity`):** 3 phương án tiêu đề (ưu tiên `<= 55` ký tự cho Short, `< 60` ký tự cho Long, ngoại lệ có lý do; không dùng khuôn AI, dấu hai chấm/gạch dài sáo rỗng hay thổi phồng nhân quả) và Thumbnail/Cover nối trực tiếp với phương án `PACKAGING-LOCKED` ở `03_DIRECTOR_BLUEPRINT.md` (`01_EDITORIAL_DIRECTION.md` §3) và cửa mở đã duyệt.
- [ ] **Sạch mã nội bộ trong khối Copy-Paste:** Toàn bộ khối `Description` và `Pinned Comment` (theo D-053) đã **xóa 100% mã hệ thống nội bộ (`[SRC-nn]`, `[F-01]`, `VD-nn`)**, chỉ giữ tên nguồn học thuật/lưu trữ tự nhiên cho khán giả.
- [ ] **Ảnh bìa / Thumbnail & Màn hình kết:** Đã xuất và mở kiểm tra trực tiếp bằng mắt các file `photo-set/thumbnail_1..3.jpg` (`16:9`) hoặc `photo-set/cover_9x16.jpg` (`9:16`); bố cục End-Screen chừa đúng vùng nút tương tác.
- [ ] **Sản phẩm bàn giao đặc thù của ngách (`[QG8-CRIT-6]`):** Đã đối chiếu thẻ `Selected Sources`, timecode `Episode-Research-Notes.md` và nhãn minh bạch AI / `C2PA` theo chuẩn ngách.

---

## 4. Kiểm tra Thực tế trên Thiết bị Di động của Owner (`RULE-08-MOBILE-SCREEN` — Chỉ Owner tích tại `🔴 HG-3`)

<!-- REQUIRED: MOBILE_CHECKLIST -->
> **Quy tắc bắt buộc:** Trợ lý AI không nghe được loa điện thoại và không cầm được thiết bị thật nên **bắt buộc để trống `[ ]` mục này khi bàn giao**. Chỉ Owner mới được đánh dấu sau khi kiểm trên điện thoại thật.

- [ ] **Xem trên màn hình điện thoại thật (cầm cách mắt 30–40 cm):** Hình ảnh sắc nét, chữ trên hình và phụ đề đọc rõ, không mỏi mắt.
- [ ] **Kiểm tra vùng che giao diện thật (App UI Safe Zone):** Không có phụ đề, nhãn nguồn hay chi tiết quan trọng nào bị thanh tiêu đề, nút Like/Comment/Share của YouTube Shorts / Reels / YouTube Long che khuất.
- [ ] **Nghe qua loa ngoài điện thoại thật:** Giọng đọc rõ từng chữ, BGM không lấn giọng, tiếng động (`SFX`) không chói gắt, các khoảng lặng tự nhiên.
- [ ] **Trải nghiệm phim đã xuất:** Đối chiếu cửa mở, tốc độ, độ đọc, âm thanh, các payoff thị giác và kết với Blueprint đã duyệt.

---

## 5. Rà soát Khớp nối Cổng QG-8 & Nghiệm thu `🔴 HG-3` (1:1 Rule Binding)

<!-- REQUIRED: QG8_EVALUATION_CHECKLIST, OWNER_HG3_BLOCK -->
- [ ] `[QG8-CRIT-1]` (`[RULE-08-ENGINEERING-FIDELITY]`): Demo/Scene-First Gate followed (`video-check` & `video-build --lint-only` pass with `0` errors / `0` `LINT-FOOTAGE-FIT` / `0` `LINT-AI-DISCLOSURE` warnings); master `.mkv` rendered in `1080p+`, `30 fps` (or `24 fps` when `CED-01` profile is bound per D-183), H.264/AAC with `0` dropped frames, actual required layers/motion/alpha verified, and all deferred `chờ giọng` / `chờ dựng` items from `07_REVIEW_REPORT.md` resolved.
- [ ] `[QG8-CRIT-2]`: Measured audio probes confirm the approved delivery targets, normally **−14 LUFS integrated (±1.0)** and **≤ −1 dBTP**. Measured configured-voice timing and listening evidence confirm the render preserves approved spoken copy, pronunciation, intelligibility, cues and intentional silence.
- [ ] `[QG8-CRIT-3]` (`[RULE-08-SAFE-ZONE]`): Subtitles 100% synchronized word-for-word, spelled accurately, clear of the target platform UI and other text, with container/subtitle policy D-185 verified (document `N/A — no speech` where applicable; Long clean picture + soft track; Short burned + default-off soft track), and actual audio-to-script comparison recorded separately.
- [ ] `[QG8-CRIT-4]` (`[RULE-08-MAP-CHECK]` & Contact-Sheet Audit): 100% of second-by-second contact sheets inspected via `review-video` (`0` unresolved `FLAG` rows); each map communicates its purpose on mute with needed disclosure. Verify motion when specified (`[RULE-06-MAP-SELF-EXPLANATORY]`). Doubtful frames read with `video-frame --info`; `video-doctor`, the layout lint rules and `video-sound` answered (`.agents/skills/use-vidkit/references/inspection.md`).
- [ ] `[QG8-CRIT-5]` (`[RULE-08-PACKAGING-CONTINUITY]`): `Publish-Pack.md` aligns with `PACKAGING-LOCKED` (`03` Module 2 & `01_EDITORIAL_DIRECTION.md` §3): human-sounding titles (targeting `<= 55` chars Short, `< 60` chars Long with justified exceptions; zero AI clichés or causal inflation), clean Description & Pinned Comment (D-053) with all internal `[SRC-xx]`/`[F-xx]` codes stripped from copy-paste blocks, and rendered thumbnail/cover assets inspected on frame.
- [ ] `[QG8-CRIT-6]` (`Step 5 Niche Publishing Deliverables`): All niche-specific publishing deliverables declared at `QG-1` / Layer 0 verified (Selected Sources card, End-Screen space, public Research Notes timecode match, AI disclosure / provenance compliance; else marked `N/A`).
- [ ] `[QG8-CRIT-7]`: Verify the exported film with sound against the approved opening, visual payoffs, legibility, pacing and ending. For Long, inspect the full export for comprehension, purposeful holds, card sequences, continuity and actual listening quality.
- [ ] `[QG8-CRIT-8]` (`[RULE-08-MOBILE-SCREEN]`, `[RULE-08-HUMAN-GATE-3]`): AI leaves physical phone checks un-ticked (`[ ]`) at handoff; Owner completes physical mobile device audit (30–40 cm viewing distance, phone speakers, app UI clearance) and records formal `PASS 🔴 HG-3` sign-off before publication.

### Khối Ký duyệt Cổng cứng `🔴 HG-3` (Owner Final Sign-off)
- [ ] Đã kiểm tra trên điện thoại thật và phê duyệt bản dựng `.mkv` cùng `Publish-Pack.md` để đăng tải công khai.
- **Ý kiến chỉ đạo của Owner:** [Ghi nguyên văn nghiệm thu phát hành]
- **Ngày duyệt:** [YYYY-MM-DD]
- **Người duyệt:** [Nathan Tran]
