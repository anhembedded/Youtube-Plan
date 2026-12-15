# 08 — Kiểm định Chất lượng Bản dựng Cuối (Final QC & Deliverables)

<!-- SCHEMA: FINAL_QC_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, NICHE_NAME, DATE, FINAL_RENDER_PATH, STATUS, HG3_APPROVAL -->
- **Video:** {{VIDEO_TITLE}} (`{{VIDEO_SLUG}}`)
- **Định dạng:** {{FORMAT}} <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Sản xuất & QC (`ACTIVE_PRODUCTION_PROFILE`):** [`Profile A: Short 9:16` / `Profile B: Long 16:9`].
- **Ngôn ngữ:** {{LANG}} <!-- ENUM: "Tiếng Anh", "Tiếng Việt" -->
- **Ngách:** {{NICHE_NAME}}
- **Ngày lập:** {{DATE}} <!-- FORMAT: YYYY-MM-DD -->
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.0` · `UPSTREAM_VERSIONS: 01–07` · `LAST_VALIDATED: {{DATE}}`
- **Tệp xuất bản & Mã băm (`D-056`):** `produce/VP-nnn_<lang>/build/{{VIDEO_SLUG}}.mkv` (`sha256_12: [mã hash]`, `[số frame]` frames, `[thời lượng] s`)
- **Cổng chất lượng:** `QG-8` — 🔴 **HUMAN GATE 3 (Owner Physical Mobile Sign-off)**
- **Kết luận:** {{STATUS}} <!-- ENUM: "🟡 Chờ Owner kiểm điện thoại & duyệt (HG-3)", "🟢 Đã nghiệm thu (PASS HG-3 — Sẵn sàng đăng)" -->

---

- **Container/subtitle verification (D-185):** [Actual container; track language/name/default/forced; player test; SRT path; no-speech N/A if applicable]
- **Audio-to-script evidence:** [Voice take/hash + exported mix; approved script version; reviewer/method; missing/extra/wrong words/pronunciation findings; verdict. SRT matching alone is insufficient.]

## 1. Bảng Kiểm Kỹ thuật Thị giác, Lint & Contact Sheet (AI Probe & Contact-Sheet Audit)

<!-- REQUIRED: VISUAL_SPECS_TABLE -->
| Tiêu chuẩn kiểm tra | Quy chuẩn bắt buộc theo `ACTIVE_PRODUCTION_PROFILE` | Kết quả đo thực tế (`vidkit` probe & `review-video`) | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Cổng Lint trước dựng (`Demo-First Gate`)** | `video-check` & `video-build --lint-only`: `0` lỗi, `0` cảnh báo `LINT-FOOTAGE-FIT` / `LINT-SFX-CEILING` / `LINT-MAP-EMPTY` | [Ghi kết quả lệnh lint & dựng thử `video-scene --quality sample`] | 🟢 Đạt |
| **Độ phân giải & Khung hình (Resolution)** | `1080×1920` (Short `9:16`) hoặc `1920×1080` (Long `16:9`) | [Số đo probe thực tế] | 🟢 Đạt |
| **Tốc độ khung hình & Codec (FPS / Codec)** | `30 fps` (hoặc `24 fps` nếu dùng profile `CED-01` theo D-183) ổn định, `H.264 / AAC` trong `.mkv`, `0` dropped frames (`MO-0`) | [Số frame & thời lượng thực tế] | 🟢 Đạt |
| **Kiểm tra Contact Sheet & Bảo toàn Hình khối Chủ thể (`review-video`)** | Soi 100% contact sheet (`0.0s..end`) đối chiếu ảnh gốc: `VI-1..VI-3` PASS, mọi vật thể/khí tài giữ trọn dáng nhận diện (không bị crop thành mảng tường/chi tiết rời mất bối cảnh, không hụt đỉnh/đáy ở ảnh dọc/siêu rộng), đóng 100% mục `chờ dựng` | [Số tấm contact sheet đã mở kiểm; kết quả đối chiếu ảnh gốc & `VI-1..3`] | 🟢 Đạt |
| **Máy, lint bố cục, âm thanh từng cảnh (`vidkit`)** | `video-doctor` không còn `FLAG`; `video-build --lint-only` không còn `LINT-SUBJECT`, `LINT-SAFE-AREA`, `LINT-CONTRAST`, `LINT-GLYPH`; `video-sound` đã đọc, `SOUND-UNDER` và `SOUND-SILENCE` đã trả lời | [Kết quả ba lệnh; cảnh nào có cảnh báo và cách xử lý] | 🟢 Đạt |
| **Bản đồ tự hiểu khi tắt tiếng (`RULE-08-MAP-CHECK`)** | Bản đồ làm rõ ý định khi tắt tiếng, nhãn và nguồn đọc được, kiểm chuyển động nếu được duyệt | [Dẫn các shot bản đồ `Sxx` đã kiểm trên contact sheet] | 🟢 Đạt |
| **Chống lỗi chồng Phụ đề & Thẻ chữ (`RULE-08-SAFE-ZONE`)** | MKV: Long không burn-in, track riêng default on; Short burn-in, track riêng default off; forced off; thử player không chồng chữ; `0` chuỗi thẻ chữ `info-card` lặp lời thoại | [Xác nhận trên frame xuất] | 🟢 Đạt |

---

## 2. Bảng Kiểm Kỹ thuật Âm thanh (AI Acoustic Probe Audit — `RULE-08-AUDIO-COMPLIANCE`)

<!-- REQUIRED: AUDIO_SPECS_TABLE -->
| Tiêu chuẩn kiểm tra | Quy chuẩn bắt buộc | Kết quả đo thực tế (`AU-1..AU-5`) | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Độ to tổng thể (`AU-1` Integrated Loudness)** | **`-14.0 LUFS (±1.0 LUFS)`** | `[Ví dụ: -14.4 LUFS]` | 🟢 Đạt |
| **Đỉnh âm lượng thực (`AU-2` True Peak)** | **`≤ -1 dBTP`** | `[Ví dụ: -1.4 dBTP]` | 🟢 Đạt |
| **Biên độ & Độ sạch (`AU-3` LRA / `AU-4` Clipping)** | Không rè, không clipping (`none`) | `[LRA = ... LU, clipping = none]` | 🟢 Đạt |
| **Khoảng lặng, Room Tone & Nhịp nhạc (`AU-5`)** | Khớp cue đã duyệt và không có khoảng lặng ngoài ý đồ | [Mốc thực tế và kết quả nghe/đo] | [Chờ kiểm tra] |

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
- [ ] `[QG8-CRIT-4]` (`[RULE-08-MAP-CHECK]` & Contact-Sheet Audit): 100% of second-by-second contact sheets inspected via `review-video` (`0` unresolved `FLAG` rows) and cross-checked against full raw `VA-*` sources for whole-object legibility (no unrecognized over-cropped fuselage/wall fragments or clipped top/bottom aircraft parts on portrait/wide plates); each map communicates its purpose on mute with needed disclosure. Verify motion when specified (`[RULE-06-MAP-SELF-EXPLANATORY]`). Doubtful frames read with `video-frame --info`; `video-doctor`, the layout lint rules and `video-sound` answered (`.agents/skills/use-vidkit/references/inspection.md`).
- [ ] `[QG8-CRIT-5]` (`[RULE-08-PACKAGING-CONTINUITY]`): `Publish-Pack.md` aligns with `PACKAGING-LOCKED` (`03` Module 2 & `01_EDITORIAL_DIRECTION.md` §3): human-sounding titles (targeting `<= 55` chars Short, `< 60` chars Long with justified exceptions; zero AI clichés or causal inflation), clean Description & Pinned Comment (D-053) with all internal `[SRC-xx]`/`[F-xx]` codes stripped from copy-paste blocks, and rendered thumbnail/cover assets inspected on frame.
- [ ] `[QG8-CRIT-6]` (`Step 5 Niche Publishing Deliverables`): All niche-specific publishing deliverables declared at `QG-1` / Layer 0 verified (Selected Sources card, End-Screen space, public Research Notes timecode match, AI disclosure / provenance compliance; else marked `N/A`).
- [ ] `[QG8-CRIT-7]`: Verify the exported film with sound against the approved opening, visual payoffs, legibility, pacing and ending. For Long, inspect the full export for comprehension, purposeful holds, card sequences, continuity and actual listening quality.
- [ ] `[QG8-CRIT-8]` (`[RULE-08-MOBILE-SCREEN]`, `[RULE-08-HUMAN-GATE-3]`): AI leaves physical phone checks un-ticked (`[ ]`) at handoff; Owner completes physical mobile device audit (30–40 cm viewing distance, phone speakers, app UI clearance) and records formal `PASS 🔴 HG-3` sign-off before publication.

### Khối Ký duyệt Cổng cứng `🔴 HG-3` (Owner Final Sign-off)
- [ ] Đã kiểm tra trên điện thoại thật và phê duyệt bản dựng `.mkv` cùng `Publish-Pack.md` để đăng tải công khai.
- **Ý kiến chỉ đạo của Owner:** [Ghi nguyên văn nghiệm thu phát hành]
- **Ngày duyệt:** [YYYY-MM-DD]
- **Người duyệt:** [Nathan Tran]
