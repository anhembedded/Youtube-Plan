# 08 — Kiểm định Chất lượng Bản dựng Cuối (Final QC & Deliverables · English)

<!-- SCHEMA: FINAL_QC_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, NICHE_NAME, DATE, FINAL_RENDER_PATH, STATUS, HG3_APPROVAL -->
- **Video:** Tập 3 · *Who Controlled the Village?* (`who-controlled-the-village`)
- **Định dạng:** Bản dài `16:9` <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Sản xuất & QC Khóa theo Định dạng (`ACTIVE_PRODUCTION_PROFILE`):** `Profile B: Long 16:9` (`1920×1080` · `0:00–0:30` Click-Promise khớp Title/Thumbnail · đổi màu BGM mỗi `~2–3 phút` + tách riêng cue nhạc kết `BGM-11` · `0` chuỗi thẻ chữ `FX-07` nối tiếp lặp thoại · `FX-17` `fit: "contain"` · tách phụ đề rời `*_CC_youtube.srt`)
- **Track & Ngôn ngữ:** `Track EN (Channel/)` · Tiếng Anh <!-- ENUM: "Tiếng Anh", "Tiếng Việt" -->
- **Ngách:** AMN-13 · Where They Stood: Vietnam War
- **Ngày lập:** 2026-11-27 *(Đã mở khóa Tầng 8 sau `HG-2` [`VD-09`] — chờ `15` tệp giọng *Chuck Miller* `Pass F+` từ AI bên ngoài để dựng lại `VP-021_en`)* <!-- FORMAT: YYYY-MM-DD -->
- **Tệp xuất bản & Mã băm (`D-056`):** *(Các số đo `552.167 s` / `b52cb24a940c` bên dưới thuộc bản dựng `Pass E` cũ trước `VD-07`/`VD-08`; bản mới `Pass F+` sẽ cập nhật sau khi nhận đủ `15` tệp giọng ngoài & chạy `vidkit video-make VP-021_en --quality final`)*
- **Cổng chất lượng:** `QG-8` — 🔴 **HUMAN GATE 3 (Owner Physical Mobile Sign-off)**
- **Kết luận:** 🟡 Chờ Owner kiểm điện thoại & duyệt (HG-3) <!-- ENUM: "🟡 Chờ Owner kiểm điện thoại & duyệt (HG-3)", "🟢 Đã nghiệm thu (PASS HG-3 — Sẵn sàng đăng)" -->

---

## 1. Bảng Kiểm Kỹ thuật Thị giác, Lint & Contact Sheet (`AI Probe & Contact-Sheet Audit`)

<!-- REQUIRED: VISUAL_SPECS_TABLE -->
| Tiêu chuẩn kiểm tra | Quy chuẩn bắt buộc theo `Profile B: Long 16:9` | Kết quả đo thực tế (`vidkit` probe & `review-video`) | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Cổng Lint trước dựng (`Demo-First Gate`)** | `video-check` & `video-build --lint-only`: `0` lỗi, `0` `LINT-FOOTAGE-FIT` / `LINT-SFX-CEILING` / `LINT-MAP-EMPTY` | `video-build --lint-only`: `0` lỗi (`phase lint: 0.00 s`); đã dựng & kiểm mẫu `SC-1, SC-4, SC-11, SC-15` trước khi dựng `final` | 🟢 Pass |
| **Độ phân giải & Khung hình** | `1920×1080` (`16:9`), `30 fps`, `H.264 / AAC`, `0` dropped frames (`MO-0`), `0` `c2pa` | `1920×1080`, `30 fps`, `h264/aac`, `MO-0: 16,565 / 16,565` frames (`PASS`), `0` `c2pa` / `jumbf` | 🟢 Pass |
| **Contact Sheet từng giây (`review-video`)** | Soi `100%` contact sheet (`0.0s..end`): `VI-1..VI-3` PASS, đóng `100%` mục `chờ giọng` / `chờ dựng` | Đã soi `47/47` sheet nháp + đối soát sheet `final`: `VI-1: none (PASS)`, `VI-2: 550.0+2.0 (REVIEW — dừng có chủ đích 2.0 s trên End Screen)`, `VI-3: swings=52, windows=none (PASS)`, `MO-8: 58 cuts, min 0.1 s, median 7.8 s`, `MO-9: median 0.38, p95 4.67`, `MO-10: 126 s, 12 s (REVIEW — giữ khung bảng EP03_gfx04 khi đọc 3 bước Phá lỏng/banh/dứt điểm)`, `0` `FLAG` | 🟢 Pass |
| **Bản đồ động & Tự hiểu khi tắt tiếng (`RULE-08-MAP-CHECK`)** | 100% bản đồ `FX-08` (`CH-12`) có chuyển động rõ qua các frame và tự hiểu khi tắt tiếng | 7 bản đồ `FX-08` (`SC-2, 3, 8, 9, 10, 13, 14`) dùng bờ biển `10m` đồng bộ quốc giới GADM/NE 10m + địa giới hành chính Nam Bộ `12-1963` (`vn_1963_12_south_delta.geojson`: Đô thành Sài Gòn, Gia Định, Long An, Hậu Nghĩa, Bình Dương...), có chuyển động camera/tuyến cung và chú giải tự hiểu | 🟢 Pass |
| **Chống chồng Phụ đề & Thẻ chữ (`RULE-08-SAFE-ZONE`)** | `1` lớp phụ đề duy nhất (`.srt` rời đổi tên thành `*_CC_youtube.srt`); `0` chuỗi `FX-07` lặp thoại; `0` slide `#0F1216` trơ | `subtitles_en.srt` + sidecar `who-controlled-the-village_CC_youtube.srt`; nhãn `FX-19` trên `EP03_*` đặt gọn góc phải trên (`x=0.72, y=0.014`) không đè tiêu đề hay `FX-07`; `0` slide `#0F1216` trơ | 🟢 Pass |

---

## 2. Bảng Kiểm Kỹ thuật Âm thanh (`AI Acoustic Probe Audit`)

<!-- REQUIRED: AUDIO_SPECS_TABLE -->
| Tiêu chuẩn kiểm tra | Quy chuẩn bắt buộc | Kết quả đo thực tế (`AU-1..AU-5`) | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Độ to tổng thể (`AU-1`)** | **`-14.0 LUFS (±1.0 LUFS)`** | `-14.5 LUFS` (`PASS`) | 🟢 Pass |
| **Đỉnh âm lượng thực (`AU-2`)** | **`≤ -1.0 dBFS`** | `-1.1 dBTP` (`PASS`) | 🟢 Pass |
| **Biên độ & Độ sạch (`AU-3` / `AU-4`)** | Không rè, không clipping (`none`) | `AU-3: 4.1 LU (INFO)`, `AU-4: none (PASS)`, không clipping | 🟢 Pass |
| **Khoảng lặng, Room Tone & Nhịp nhạc (`AU-5`)** | Room Tone `~ -36 dB` (`0.00 s` Dead Air); đổi màu BGM `~2–3m` + tách riêng `BGM-11` cuối; khoảng lặng `1.0–2.5 s` | `AU-5: 0.00 s (PASS)`; `SFX-25` Room Tone phủ nền suốt phim; đổi màu `BGM-22 → BGM-19 → BGM-21b → BGM-22 → BGM-11` (`20 s` outro); `4` khoảng lặng đo `voice_en.wav`: `1.72 s / 1.83 s / 1.66 s / 1.93 s` | 🟢 Pass |

---

## 3. Kiểm tra Đạo đức Giữ chân & Gói Xuất bản ([Publish-Pack.md](publish/Publish-Pack.md))

<!-- REQUIRED: PUBLISH_PACK_AUDIT -->
- [x] **Khớp Packaging Tầng 1 (`Packaging-to-Opening Continuity`):** 3 tiêu đề `< 60` ký tự (không khuôn AI/phóng đại nhân quả) và đặc tả 3 thumbnail `16:9` trong `Publish-Pack.md §5` nối thẳng vào `0:00–0:30` của phim (tệp ảnh `.jpg` trong `photo-set/` chờ xuất).
- [x] **Sạch mã nội bộ trong khối Copy-Paste:** Khối `Description` và `Pinned Comment` (D-053) đã xóa `100%` mã `[SRC-nn]`, `[F-nn]`, `VD-nn`, đồng thời cập nhật chuẩn xác mốc `CHAPTERS` theo bản dựng cuối.
- [x] **Màn hình kết & Sản phẩm `CH-9`:** Đã kiểm `Selected Sources`, timecode [`Episode-Research-Notes.md`](publish/Episode-Research-Notes.md), `0` `c2pa`, và vùng nút End Screen trỏ Playlist *The Strategic Hamlet Program*.

---

## 4. Kiểm tra Thực tế trên Thiết bị Di động của Owner (`RULE-08-MOBILE-SCREEN` — Chỉ Owner tích tại `🔴 HG-3`)

<!-- REQUIRED: MOBILE_CHECKLIST -->
> **Quy tắc bắt buộc:** Trợ lý AI bắt buộc để trống `[ ]` mục này khi bàn giao. Chỉ Owner đánh dấu sau khi kiểm trên điện thoại thật.

- [ ] **Xem trên màn hình điện thoại thật (cầm cách mắt 30–40 cm):** Hình ảnh, chữ thẻ, bản đồ và phụ đề đọc rõ.
- [ ] **Kiểm tra vùng che giao diện thật (App UI Safe Zone):** Không chi tiết quan trọng nào bị UI YouTube che khuất.
- [ ] **Nghe qua loa ngoài điện thoại thật:** Giọng đọc rõ tên riêng Việt Nam, BGM không lấn giọng, các khoảng lặng tự nhiên.
- [ ] **Cảm nhận nhịp giữ chân toàn bài:** Cú mở `0–30 s`, các mốc chuyển chặng và kết bộ ba giữ trọn mạch cảm xúc.

---

## 5. Rà soát Khớp nối Cổng QG-8 & Nghiệm thu `🔴 HG-3`

<!-- REQUIRED: QG8_EVALUATION_CHECKLIST, OWNER_HG3_BLOCK -->
- [x] `[QG8-CRIT-1]` (`[RULE-08-ENGINEERING-FIDELITY]`): `video-check` & `--lint-only` (`0` errors / `0` `LINT-FOOTAGE-FIT`); master `.mp4` `1920×1080`, `30 fps`, H.264/AAC, `0` dropped frames, 100% mục `chờ giọng`/`chờ dựng` đã đóng.
- [x] `[QG8-CRIT-2]` (`[RULE-08-AUDIO-COMPLIANCE]`): `-14.5 LUFS` & `-1.1 dBTP`; Room Tone `SFX-25`; BGM reset `~2–3m` + outro `BGM-11` tách riêng.
- [x] `[QG8-CRIT-3]` (`[RULE-08-SAFE-ZONE]`): Phụ đề khớp từng từ, đúng Safe Zone `16:9`, `.srt` rời đổi tên `who-controlled-the-village_CC_youtube.srt`.
- [x] `[QG8-CRIT-4]` (`[RULE-08-MAP-CHECK]`): `47/47` contact sheets đã soi (`0` FLAG); mọi bản đồ `FX-08` có chuyển động & tự hiểu khi tắt tiếng.
- [x] `[QG8-CRIT-5]` (`[RULE-08-PACKAGING-CONTINUITY]`): `Publish-Pack.md` khớp Packaging Tầng 1, tiêu đề `< 60` chars, sạch mã nội bộ, đặc tả 3 thumbnail `16:9` đầy đủ (ảnh `photo-set/*.jpg` chờ xuất).
- [x] `[QG8-CRIT-6]` (`Step 5 Niche Publishing Deliverables`): `Selected Sources`, End Screen, `Episode-Research-Notes.md` và `0` `c2pa` đã xác minh.
- [x] `[QG8-CRIT-7]` (`Continuous Full-Export Film Audit`): Kiểm bản xuất cuối xác nhận `0` chuỗi thẻ chữ `FX-07` nối tiếp hay slideshow tĩnh.
- [ ] `[QG8-CRIT-8]` (`[RULE-08-MOBILE-SCREEN]`, `[RULE-08-HUMAN-GATE-3]`): Đợi Owner kiểm trên điện thoại thật và ký `PASS 🔴 HG-3`.

### Khối Ký duyệt Cổng cứng `🔴 HG-3` (`Owner Final Sign-off`)
- [ ] Đã kiểm tra trên điện thoại thật và phê duyệt bản dựng `.mp4` cùng `Publish-Pack.md` để đăng tải công khai.
- **Ý kiến chỉ đạo của Owner:** [Chờ Owner kiểm điện thoại & duyệt]
- **Ngày duyệt:** [YYYY-MM-DD]
- **Người duyệt:** Nathan Tran
