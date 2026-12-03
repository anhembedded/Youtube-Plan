# 08 — Kiểm định Chất lượng Bản dựng Cuối (Final QC & Deliverables · `short/vi`)

<!-- SCHEMA: FINAL_QC_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, NICHE_NAME, DATE, FINAL_RENDER_PATH, STATUS, HG3_APPROVAL -->
- **Video:** Dao găm Tlingit (Gwálaa): Hơn cả một lưỡi dao (`tlingit-warrior-dagger-2026`)
- **Định dạng:** Bản ngắn 9:16 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Sản xuất & QC Khóa theo Định dạng (`ACTIVE_PRODUCTION_PROFILE`):** `Profile A: Short 9:16 (1080×1920 @ 30fps · Sonic Hook 0–2s & Visual Interrupt 0–3s · Safe Zone top >=12%, bottom >=28%, right >=15% · tối đa 1 khoảng lặng 0.8–1.5s ở twist cuối · thẻ kết `end-card` im lặng không SFX theo D-156)`
- **Ngôn ngữ:** Tiếng Việt <!-- ENUM: "Tiếng Anh", "Tiếng Việt" -->
- **Ngách:** AMN-8_Museum-Object-Stories *(Hồ sơ thử nghiệm nội bộ ngoài phạm vi châu Á — `VD-02`)*
- **Ngày lập:** 2026-11-25 <!-- FORMAT: YYYY-MM-DD -->
- **Tệp xuất bản & Mã băm (`D-056`):** `produce/VP-019_vi/build/tlingit-warrior-dagger-2026-vi.mp4` (`42,018,486 bytes` ≈ `40.07 MiB`, `< 50 MiB` `D-028`, `111.80 s`, `3,354 frames`, `sha256_12: a423b27c1345`, `c2pa = 0`)
- **Cổng chất lượng:** `QG-8` — 🔴 **HUMAN GATE 3 (Owner Physical Mobile Sign-off)**
- **Kết luận:** 🟡 Chờ Owner kiểm điện thoại & duyệt (HG-3) <!-- ENUM: "🟡 Chờ Owner kiểm điện thoại & duyệt (HG-3)", "🟢 Đã nghiệm thu (PASS HG-3 — Sẵn sàng đăng)" -->

---

## 1. Bảng Kiểm Kỹ thuật Thị giác, Lint & Contact Sheet (AI Probe & Contact-Sheet Audit)

<!-- REQUIRED: VISUAL_SPECS_TABLE -->
| Tiêu chuẩn kiểm tra | Quy chuẩn bắt buộc theo `ACTIVE_PRODUCTION_PROFILE` | Kết quả đo thực tế (`vidkit` probe & `review-video`) | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Cổng Lint trước dựng (`Demo-First Gate`)** | `video-check` & `video-build --lint-only`: `0` lỗi, `0` cảnh báo `LINT-FOOTAGE-FIT` / `LINT-SFX-CEILING` / `LINT-MAP-EMPTY`; kiểm 8 khung cắt trước khi dựng full (`video-frame`) | `video-check`: `VP-019 ... complete`; `video-build --lint-only` exit `0` (`phase scene build: 0.57 s`, `phase lint: 2.02 s`, `0` lỗi); đã mở kiểm 8 khung mẫu (`t0002.000`..`t0110.000.png`) trước khi chạy `video-make --quality final` | 🟢 Đạt |
| **Độ phân giải & Khung hình (Resolution)** | `1080×1920` (Short `9:16`), `aspect 9:16` | `1080×1920`, `aspect 9:16` (`matches its composition`, `tlingit-warrior-dagger-2026-vi.mp4`) | 🟢 Đạt |
| **Tốc độ khung hình & Codec (FPS / Codec)** | `30 fps` ổn định, `H.264 / AAC` trong `.mp4`, `0` dropped frames (`MO-0`), `c2pa = 0` (`CH-9`) | `30 fps`, `3,354 frames` (`MO-0: 3354`, `h264_nvenc`, `--quality final`, `CvCubicSampler`), `duration: 111.80 s`, `c2pa = 0` (`ffprobe` chỉ có `major_brand/encoder` tiêu chuẩn) | 🟢 Đạt |
| **Kiểm tra Contact Sheet từng giây (`review-video`)** | Soi 100% contact sheet (`0.0s..end`): `VI-1..VI-3` PASS, không chớp đen/trắng, xử lý hết `REVIEW` | Đã mở kiểm đủ **10/10 contact sheet** (`sheet_01.png`–`sheet_10.png`, `112` khung mẫu): `VI-1: none (PASS)`, `VI-3: frames=3354 swings=6 windows=none (PASS)`, `MO-8: 7 cuts, min 2.9, median 16.3`, `MO-9: 0.85, 4.14, [1, 2, 3, 4, 44]`, `MO-10: 75 s, 1 s (PASS)`. Dòng `VI-2: 109.3+end (REVIEW)` là khung tĩnh có chủ đích của thẻ hồ sơ bảo tàng `end-card` (`108.85–111.80 s`, `2.95 s`, nằm trong chuẩn `CH-9`). **Lưu ý kiểm tra `P2` trên `SC-7` (`75–86 s`):** lớp nền mờ mặc định của `timeline` lấy màu xám sáng `theme.background = [171, 171, 171]` của `AMN-8/pack.json` khiến chữ trắng dựa vào viền đen để đọc — cần Owner soi độ dễ đọc ngoài sáng ở §4 | 🟢 Đạt *(kèm lưu ý `SC-7` §4)* |
| **Bản đồ động & Tự hiểu khi tắt tiếng (`RULE-08-MAP-CHECK`)** | 100% shot bản đồ (`map-journey`) có chuyển động thấy rõ qua các frame liên tiếp và đọc hiểu trọn ý khi tắt tiếng (`D-084`) | Đã kiểm `sheet_05.png` sau khi áp dụng **Option A** (`48.0–58.0 s`, `S10` `SC-5`, `span: [6.65, 18.1]`): bản đồ `map-journey` (`Look: paper`, `border_policy: "dashed"` theo `D-084`) mở cận Đông Nam Alaska (`52°–62.5°N`) và phóng mượt xuống `55.8°–60.0°N` (`push: 0.14`), hiện rõ `KLUKWAN`, `SITKA`, `THÁI BÌNH DƯƠNG` (không chạm mép), vòng sáng `radius_km: 135` và tuyến `Inside Passage` | 🟢 Đạt |
| **Chống lỗi chồng Phụ đề & Thẻ chữ (`RULE-08-SAFE-ZONE`)** | Chỉ có 1 lớp phụ đề hiển thị (đã đổi tên `.srt` rời thành `*_CC_youtube.srt`); `0` chuỗi thẻ chữ `info-card` lặp lời thoại | Đã đổi tên `build/tlingit-warrior-dagger-2026-vi.srt` $\rightarrow$ `build/tlingit-warrior-dagger-2026-vi_CC_youtube.srt`; `41` phụ đề tiếng Việt (`VA-01_subtitles_vi.srt`, `y = 1460`) khớp nhịp nói (`silencedetect` xác nhận `SC-8` câu 19 `"Ta không thể biết chắc."` dài đúng `0.84 s`); `SC-9` (`103.0–111.0 s`) tắt `subtitles: false` để `question-card` & `end-card` sạch hoàn toàn | 🟢 Đạt |

---

## 2. Bảng Kiểm Kỹ thuật Âm thanh (AI Acoustic Probe Audit — `RULE-08-AUDIO-COMPLIANCE`)

<!-- REQUIRED: AUDIO_SPECS_TABLE -->
| Tiêu chuẩn kiểm tra | Quy chuẩn bắt buộc | Kết quả đo thực tế (`AU-1..AU-5`) | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Độ to tổng thể (`AU-1` Integrated Loudness)** | **`-14.0 LUFS (±1.0 LUFS)`** | **`-14.4 LUFS`** (`AU-1`, `PASS`) | 🟢 Đạt |
| **Đỉnh âm lượng thực (`AU-2` True Peak)** | **`≤ -1.0 dBTP`** | **`-1.3 dBTP`** (`AU-2`, `PASS`) | 🟢 Đạt |
| **Biên độ, Đồng bộ & Độ sạch (`AU-3`, `AU-4`)** | Không rè, không khoảng lặng thừa `>= 0.8s` trong lời (`AU-4`) | `AU-3` `LRA: 4.4 LU` (`INFO`); `AU-4: none` (`PASS`); 9 clip giọng AI tiếng Việt của Owner (`SC-1`–`SC-9`, tổng thô `95.69 s`) khớp 100% Bản `0.3 — V3` (`VA-01_voice_vi.wav`, `sha256_12: a94d30d0c806`); `video-pacing`: `no finding` | 🟢 Đạt |
| **Khoảng lặng, Room Tone & Nhịp nhạc ([D-156](../../../../../../Decisions/D-156_amn8-silent-end-card-and-amn13-music-level.md))** | Nhạc nền `bed_default_db: 6.0`; Room Tone `SFX-25` `-36 dB` (`AU-5 <= 0.5 s`); thẻ kết `end-card` **không gắn SFX** | `AU-5 = 0.00 s` (`PASS`); `BGM-02` (`SC-1..7`) & `BGM-12` (`SC-8..9`) đặt ở `below_db: 6.0`; `SC-9` tắt SFX tại `end-card`, chỉ giữ `BGM-12` fade-out + `SFX-25` `[0.1, 0.4]` | 🟢 Đạt *(chờ Owner nghe loa ĐT ở §4)* |

---

## 3. Kiểm tra Đạo đức Giữ chân & Gói Xuất bản (`Publish-Pack.md` — `RULE-08-PACKAGING-CONTINUITY`)

<!-- REQUIRED: PUBLISH_PACK_AUDIT -->
- [x] **Khớp Packaging Tầng 1 (`Packaging-to-Opening Continuity`):** 3 phương án tiêu đề (`40–46` ký tự $\le 55$, không mùi AI) và hook mở `0–3 s` (`ngà chạm khắc, vỏ trai ánh xanh — nằm ngay trên mười chín xăng-ti-mét thép`) nối thẳng từ `01_EDITORIAL_DIRECTION.md`, giữ ranh giới bằng chứng `F-01`..`F-06`, `I-01`..`I-02`, `H-01`, `U-01` và bỏ hoàn toàn chữ *"chiến binh"* / *"Warrior"*.
- [x] **Sạch mã nội bộ trong khối Copy-Paste:** Toàn bộ khối `Description` và `Pinned Comment` (`D-053`, `CH-12`) trong [`Publish-Pack.md`](publish/Publish-Pack.md) đã xóa 100% mã `[SRC-nn]`, `[F-nn]`, `VD-nn`, giữ nguyên khóa thử nghiệm nội bộ `VD-02` (không nhắc `@objectsofasia`).
- [ ] **Ảnh bìa / Thumbnail (`short/vi/publish/`):** Owner xác nhận **không tạo ảnh bìa riêng** (`"ko cần thumnail, tiktok thui"`) — sử dụng khung mở `0–2 s` hoặc chọn trực tiếp trên ứng dụng TikTok.
- [x] **Sản phẩm bàn giao đặc thù của ngách (`[QG8-CRIT-6]`):** Đã có [`Episode-Research-Notes.md`](publish/Episode-Research-Notes.md), thẻ `end-card` hai lớp ở `3 s` cuối (`CH-9`, `D-156`), khai báo giọng AI và nguồn ảnh thật `CC0` minh bạch (`c2pa = 0`).

---

## 4. Kiểm tra Thực tế trên Thiết bị Di động của Owner (`RULE-08-MOBILE-SCREEN` — Chỉ Owner tích tại `🔴 HG-3`)

<!-- REQUIRED: MOBILE_CHECKLIST -->
> **Quy tắc bắt buộc:** Trợ lý AI không nghe được loa điện thoại và không cầm được thiết bị thật nên **bắt buộc để trống `[ ]` mục này khi bàn giao**. Chỉ Owner mới được đánh dấu sau khi kiểm trên điện thoại thật.

- [ ] **Xem trên màn hình điện thoại thật (cầm cách mắt 30–40 cm):** Video `produce/VP-019_vi/build/tlingit-warrior-dagger-2026-vi.mp4` hiển thị sắc nét; kiểm tra riêng độ tương phản của bảng thời gian `SC-7` (`74–86 s`, `timeline` nền xám sáng `[171, 171, 171]` với chữ trắng có viền đen) xem có đủ rõ dưới ánh sáng thường hay cần hạ tối nền panel.
- [ ] **Kiểm tra vùng che giao diện thật (App UI Safe Zone):** Phụ đề (`y = 1460`), thẻ chữ `object-caption`, bản đồ `S10` (`map-journey`), câu hỏi mở `question-card` và thẻ hồ sơ `end-card` không bị thanh tiêu đề hay cột nút Like/Comment/Share của Shorts / Reels / TikTok che khuất.
- [ ] **Nghe qua loa ngoài điện thoại thật:** Giọng đọc tiếng Việt AI nghe tự nhiên (đặc biệt cách phát âm `gwálaa`, `Tlingit`, `Cleveland`), nhạc nền `bed_default_db: 6.0` (`-6 dB` dưới giọng theo `D-156`) không lấn giọng, và thẻ kết `end-card` im lặng SFX nghe êm.
- [ ] **Cảm nhận nhịp giữ chân toàn bài:** Nhịp chuyển cảnh đã căn lại theo lời Việt (`SC-1` `5.2 s`, `SC-2` `9.05 s`, `SC-3` `3.75 s`, `SC-5` `6.65 s`, `SC-6` `4.8 s`, `SC-8` `8.7 s`, `SC-9` `6.6 s`) ăn khớp tự nhiên với lời kể.

---

## 5. Rà soát Khớp nối Cổng QG-8 & Nghiệm thu `🔴 HG-3` (1:1 Rule Binding)

<!-- REQUIRED: QG8_EVALUATION_CHECKLIST, OWNER_HG3_BLOCK -->
- [x] `[QG8-CRIT-1]` (`[RULE-08-ENGINEERING-FIDELITY]`): `video-check` & `video-build --lint-only` đạt `0` lỗi; kiểm trước 8 khung `video-frame`; bản master `tlingit-warrior-dagger-2026-vi.mp4` dựng `1080×1920 @ 30 fps`, H.264 (`h264_nvenc`), `0` dropped frames (`3,354` frames); đã giải quyết xong toàn bộ mục `chờ giọng` / `chờ dựng` của `07_REVIEW_REPORT.md`.
- [x] `[QG8-CRIT-2]` (`[RULE-08-AUDIO-COMPLIANCE]`): Thông số đo thực tế đạt `-14.4 LUFS`, `-1.3 dBTP`, `AU-4 = none`, `AU-5 = 0.00 s`; nhạc nền `bed_default_db: 6.0` (`D-156`); thẻ kết `end-card` không gắn SFX (`D-156`).
- [x] `[QG8-CRIT-3]` (`[RULE-08-SAFE-ZONE]`): 41 phụ đề tiếng Việt khớp 100% lời Bản `0.3` (xác minh biên âm qua `silencedetect`), đúng chính tả (`gwálaa`, `xăng-ti-mét`, `Tlingit`), sidecar `.srt` trong `build/` đã đổi thành `tlingit-warrior-dagger-2026-vi_CC_youtube.srt`.
- [x] `[QG8-CRIT-4]` (`[RULE-08-MAP-CHECK]` & Contact-Sheet Audit): Đã kiểm 100% (`10/10` tấm contact sheet, `0` lỗi `FLAG`, `VI-2` là thẻ kết có chủ đích; lưu ý `P2` độ tương phản nền `timeline` `SC-7` để Owner kiểm trên điện thoại); bản đồ `S10` `map-journey` chuyển động rõ và đọc hiểu khi tắt tiếng.
- [x] `[QG8-CRIT-5]` (`[RULE-08-PACKAGING-CONTINUITY]`): `Publish-Pack.md` khớp Packaging Tầng 1, tiêu đề `40–46` ký tự sạch mùi AI, Description & Pinned Comment sạch 100% mã nội bộ (`còn mục ảnh bìa chữ Việt để [ ] ở §3 theo khóa VD-02`).
- [x] `[QG8-CRIT-6]` (`Step 5 Niche Publishing Deliverables`): Đủ `Episode-Research-Notes.md`, thẻ `end-card` 2 lớp `3 s`, nhãn AI minh bạch và `c2pa = 0`.
- [x] `[QG8-CRIT-7]` (`Continuous Full-Export Film Audit`): `N/A — Short 9:16`.
- [ ] `[QG8-CRIT-8]` (`[RULE-08-MOBILE-SCREEN]`, `[RULE-08-HUMAN-GATE-3]`): Đã để trống `[ ]` mục §4 cho Owner; chờ Owner xem và nghe trên điện thoại thật để ký `PASS 🔴 HG-3` (giữ khóa `VD-02` nội bộ nếu chưa có quyết định đăng mới).

### Khối Ký duyệt Cổng cứng `🔴 HG-3` (Owner Final Sign-off)
- [ ] Đã kiểm tra `produce/VP-019_vi/build/tlingit-warrior-dagger-2026-vi.mp4` trên điện thoại thật và phê duyệt nghiệm thu `VP-019_vi` (lưu ý `VD-02`: hồ sơ thử nghiệm nội bộ, **chưa** mở đăng công khai khi chưa có quyết định mới của Owner).
- **Ý kiến chỉ đạo của Owner:** [Chờ ghi nhận sau khi kiểm tra trên điện thoại]
- **Ngày duyệt:** [YYYY-MM-DD]
- **Người duyệt:** [Nathan Tran]
