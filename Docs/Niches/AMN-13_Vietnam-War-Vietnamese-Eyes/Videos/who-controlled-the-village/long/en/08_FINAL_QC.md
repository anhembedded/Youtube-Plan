# 08 — Kiểm định Chất lượng Bản dựng Cuối (Final QC & Deliverables · English)

<!-- SCHEMA: FINAL_QC_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, NICHE_NAME, DATE, FINAL_RENDER_PATH, STATUS, HG3_APPROVAL -->
- **Video:** Tập 3 · *Who Controlled the Village?* (`who-controlled-the-village`)
- **Định dạng:** Bản dài `16:9` <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Sản xuất & QC Khóa theo Định dạng (`ACTIVE_PRODUCTION_PROFILE`):** `Profile B: Long 16:9` (`1920×1080` · `0:00–0:30` Click-Promise khớp Title/Thumbnail · đổi màu BGM mỗi `~2–3 phút` + tách riêng cue nhạc kết `BGM-11` · `0` chuỗi thẻ chữ `info-card` nối tiếp lặp thoại · `footage-clip` `fit: "contain"` · tách phụ đề rời `*_CC_youtube.srt`)
- **Track & Ngôn ngữ:** `Track EN (Channel/)` · Tiếng Anh <!-- ENUM: "Tiếng Anh", "Tiếng Việt" -->
- **Ngách:** AMN-13 · Where They Stood: Vietnam War
- **Ngày lập:** 2026-11-27 *(Đã dựng hoàn chỉnh `--quality final` từ `15` tệp giọng *Chuck Miller* `Pass F+` — chờ Owner kiểm điện thoại và duyệt `🔴 HG-3`)* <!-- FORMAT: YYYY-MM-DD -->
- **Tệp xuất bản & Mã băm (`D-056`):** `produce/VP-021_en/build/who-controlled-the-village.mp4` (`1920×1080`, `30 fps`, `h264/aac`, `bt709/tv`, `16,009` frames, `533.633 s` / `8:53.63`, `174,283,402` bytes / `166.21 MiB`, `sha256_12: 90e3caeb2012`, `0` `c2pa` / `jumbf`) + phụ đề rời `produce/VP-021_en/build/who-controlled-the-village_CC_youtube.srt` (`154` captions / `13,222` bytes)
- **Cổng chất lượng:** `QG-8` — 🔴 **HUMAN GATE 3 (Owner Physical Mobile Sign-off)**
- **Kết luận:** 🟡 Chờ Owner kiểm điện thoại & duyệt (HG-3) <!-- ENUM: "🟡 Chờ Owner kiểm điện thoại & duyệt (HG-3)", "🟢 Đã nghiệm thu (PASS HG-3 — Sẵn sàng đăng)" -->

---

## 1. Bảng Kiểm Kỹ thuật Thị giác, Lint & Contact Sheet (`AI Probe & Contact-Sheet Audit`)

<!-- REQUIRED: VISUAL_SPECS_TABLE -->
| Tiêu chuẩn kiểm tra | Quy chuẩn bắt buộc theo `Profile B: Long 16:9` | Kết quả đo thực tế (`vidkit` probe & `review-video`) | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Cổng Lint trước dựng (`Demo-First Gate`)** | `video-check` & `video-build --lint-only`: `0` lỗi, `0` `LINT-FOOTAGE-FIT` / `LINT-SFX-CEILING` / `LINT-MAP-EMPTY` | `video-build --lint-only`: `0` lỗi (`phase lint: 0.00 s`); đã dựng mẫu 30 khung trên cả `SC-1..SC-15` trước khi chạy `--quality final` | 🟢 Pass |
| **Độ phân giải & Khung hình** | `1920×1080` (`16:9`), `30 fps`, `H.264 / AAC`, `0` dropped frames (`MO-0`), `0` `c2pa` | `1920×1080`, `30 fps`, `h264/aac`, `bt709/tv`, `MO-0: 16,009 / 16,009` frames (`PASS`), `0` `c2pa` / `jumbf` | 🟢 Pass |
| **Contact Sheet từng giây (`review-video`)** | Soi `100%` contact sheet (`0.0s..end`): `VI-1..VI-3` PASS, đóng `100%` mục `chờ giọng` / `chờ dựng` | Đã kiểm `45/45` sheet `final` (`sheet_01.png..sheet_45.png`, bản `90e3caeb2012` đã áp dụng chuẩn `Best-Practice-Visuals` & thẻ `source-tag` gọn): `VI-1: none (PASS)`, `VI-2: 372.0+1.9, 376.0+2.0, 380.0+1.5, 444.0+1.8, 530.0+2.0, 532.0+end (REVIEW — giữ khung có chủ đích trên ảnh trực thăng SC-12 dưới EP03_gfx08, ảnh CC22529 cuối SC-13 & End Screen)`, `VI-3: swings=49, windows=none (PASS)`, `MO-8: 55 cuts, min 0.3 s, median 8.6 s`, `MO-9: median 0.29, p95 4.47`, `MO-10: 344 s, 20 s (REVIEW — đoạn USIA/tư liệu `344–364 s` kèm đồ họa chuyển động chậm)`, `0` `FLAG` | 🟢 Pass |
| **Bản đồ động & Tự hiểu khi tắt tiếng (`RULE-08-MAP-CHECK`)** | 100% bản đồ `map-journey` (`CH-12`) có chuyển động rõ qua các frame và tự hiểu khi tắt tiếng | 7 bản đồ `map-journey` (`SC-2, 3, 8, 9, 10, 13, 14`) dùng bờ biển `10m` đồng bộ quốc giới GADM/NE 10m + địa giới hành chính Nam Bộ `12-1963` (`vn_1963_12_south_delta.geojson`: Đô thành Sài Gòn, Gia Định, Long An, Hậu Nghĩa, Bình Dương...), có chuyển động camera/tuyến cung và chú giải tự hiểu | 🟢 Pass |
| **Chống chồng Phụ đề & Thẻ chữ (`RULE-08-SAFE-ZONE`)** | `1` lớp phụ đề duy nhất (`.srt` rời đổi tên thành `*_CC_youtube.srt`); `0` chuỗi `info-card` lặp thoại; `0` slide `#0F1216` trơ | `subtitles_en.srt` + sidecar `who-controlled-the-village_CC_youtube.srt`; nhãn `source-tag` trên `EP03_*` đặt gọn góc phải trên (`x=0.72, y=0.014`) không đè tiêu đề hay `info-card`; `0` slide `#0F1216` trơ | 🟢 Pass |

---

## 2. Bảng Kiểm Kỹ thuật Âm thanh (`AI Acoustic Probe Audit`)

<!-- REQUIRED: AUDIO_SPECS_TABLE -->
| Tiêu chuẩn kiểm tra | Quy chuẩn bắt buộc | Kết quả đo thực tế (`AU-1..AU-5`) | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Độ to tổng thể (`AU-1`)** | **`-14.0 LUFS (±1.0 LUFS)`** | `-14.5 LUFS` (`PASS`) | 🟢 Pass |
| **Đỉnh âm lượng thực (`AU-2`)** | **`≤ -1.0 dBFS`** | `-1.4 dBTP` (`PASS`) | 🟢 Pass |
| **Biên độ & Độ sạch (`AU-3` / `AU-4`)** | Không rè, không clipping (`none`) | `AU-3: 4.2 LU (INFO)`, `AU-4: none (PASS)`, không clipping | 🟢 Pass |
| **Khoảng lặng, Room Tone & Nhịp nhạc (`AU-5`)** | Room Tone `~ -36 dB` (`0.00 s` Dead Air); đổi màu BGM `~2–3m` + tách riêng `BGM-11` cuối; khoảng lặng `1.0–2.5 s` | `AU-5: 0.00 s (PASS)`; `SFX-25` Room Tone phủ nền suốt phim; đổi màu `BGM-22 → BGM-19 → BGM-21b → BGM-22 → BGM-11`; `14` khoảng nghỉ chuyển cảnh đo `voice_en.wav`: `1.38 s – 2.02 s` | 🟢 Pass |

---

## 3. Kiểm tra Đạo đức Giữ chân & Gói Xuất bản ([Publish-Pack.md](publish/Publish-Pack.md))

<!-- REQUIRED: PUBLISH_PACK_AUDIT -->
- [x] **Khớp Packaging Tầng 1 (`Packaging-to-Opening Continuity`):** 3 tiêu đề `< 60` ký tự (không khuôn AI/phóng đại nhân quả) và 3 thumbnail `16:9` (`photo-set/thumbnail_1..3.jpg` + `thumbnail_16x9.jpg`) nối thẳng vào `0:00–0:30` của phim.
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
- [x] `[QG8-CRIT-2]` (`[RULE-08-AUDIO-COMPLIANCE]`): `-14.5 LUFS` & `-1.4 dBTP`; Room Tone `SFX-25`; BGM reset `~2–3m` + outro `BGM-11` tách riêng.
- [x] `[QG8-CRIT-3]` (`[RULE-08-SAFE-ZONE]`): Phụ đề `154` captions khớp `--clips`, đúng Safe Zone `16:9`, `.srt` rời đổi tên `who-controlled-the-village_CC_youtube.srt`.
- [x] `[QG8-CRIT-4]` (`[RULE-08-MAP-CHECK]`): `45/45` contact sheets đã soi (`0` FLAG); mọi bản đồ `map-journey` có chuyển động & tự hiểu khi tắt tiếng.
- [x] `[QG8-CRIT-5]` (`[RULE-08-PACKAGING-CONTINUITY]`): `Publish-Pack.md` khớp Packaging Tầng 1 và quy tắc ưu tiên tên đại trà (2026-11-27), tiêu đề `< 60` chars, sạch mã nội bộ, bộ 3 thumbnail `16:9` (`photo-set/thumbnail_1..3.jpg`) đã xuất đầy đủ.
- [x] `[QG8-CRIT-6]` (`Step 5 Niche Publishing Deliverables`): `Selected Sources`, End Screen, `Episode-Research-Notes.md` và `0` `c2pa` đã xác minh.
- [x] `[QG8-CRIT-7]` (`Continuous Full-Export Film Audit`): Kiểm bản xuất cuối xác nhận `0` chuỗi thẻ chữ `info-card` nối tiếp hay slideshow tĩnh.
- [ ] `[QG8-CRIT-8]` (`[RULE-08-MOBILE-SCREEN]`, `[RULE-08-HUMAN-GATE-3]`): Đợi Owner kiểm trên điện thoại thật và ký `PASS 🔴 HG-3`.

### Khối Ký duyệt Cổng cứng `🔴 HG-3` (`Owner Final Sign-off`)
- [ ] Đã kiểm tra trên điện thoại thật và phê duyệt bản dựng `.mp4` cùng `Publish-Pack.md` để đăng tải công khai.
- **Ý kiến chỉ đạo của Owner:** [Chờ Owner kiểm điện thoại & duyệt]
- **Ngày duyệt:** [YYYY-MM-DD]
- **Người duyệt:** Nathan Tran
