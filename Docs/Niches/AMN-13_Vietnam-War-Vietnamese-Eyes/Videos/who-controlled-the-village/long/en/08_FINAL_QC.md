# 08 — Kiểm định Chất lượng Bản dựng Cuối (Final QC & Deliverables · English)

<!-- SCHEMA: FINAL_QC_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, NICHE_NAME, DATE, FINAL_RENDER_PATH, STATUS, HG3_APPROVAL -->
- **Video:** Tập 3 · *Who Controlled the Village?* (`who-controlled-the-village`)
- **Định dạng:** Bản dài `16:9` <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Sản xuất & QC Khóa theo Định dạng (`ACTIVE_PRODUCTION_PROFILE`):** `Profile B: Long 16:9` (`1920×1080` · `0:00–0:30` Click-Promise khớp Title/Thumbnail · đổi màu BGM mỗi `~2–3 phút` + tách riêng cue nhạc kết `BGM-11` · `0` chuỗi thẻ chữ `FX-07` nối tiếp lặp thoại · `FX-17` `fit: "contain"` · tách phụ đề rời `*_CC_youtube.srt`)
- **Track & Ngôn ngữ:** `Track EN (Channel/)` · Tiếng Anh <!-- ENUM: "Tiếng Anh", "Tiếng Việt" -->
- **Ngách:** AMN-13 · Where They Stood: Vietnam War
- **Ngày lập:** 2026-11-25 <!-- FORMAT: YYYY-MM-DD -->
- **Tệp xuất bản & Mã băm (`D-056`):** `produce/VP-nnn_en/build/who-controlled-the-village.mp4` (`sha256_12: [mã hash]`, `[số frame]` frames, `[thời lượng] s`)
- **Cổng chất lượng:** `QG-8` — 🔴 **HUMAN GATE 3 (Owner Physical Mobile Sign-off)**
- **Kết luận:** 🟡 Draft <!-- ENUM: "🟡 Chờ Owner kiểm điện thoại & duyệt (HG-3)", "🟢 Đã nghiệm thu (PASS HG-3 — Sẵn sàng đăng)" -->

---

## 1. Bảng Kiểm Kỹ thuật Thị giác, Lint & Contact Sheet (`AI Probe & Contact-Sheet Audit`)

<!-- REQUIRED: VISUAL_SPECS_TABLE -->
| Tiêu chuẩn kiểm tra | Quy chuẩn bắt buộc theo `Profile B: Long 16:9` | Kết quả đo thực tế (`vidkit` probe & `review-video`) | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Cổng Lint trước dựng (`Demo-First Gate`)** | `video-check` & `video-build --lint-only`: `0` lỗi, `0` `LINT-FOOTAGE-FIT` / `LINT-SFX-CEILING` / `LINT-MAP-EMPTY` | [Chờ dựng] | ⚪ Pending |
| **Độ phân giải & Khung hình** | `1920×1080` (`16:9`), `30 fps`, `H.264 / AAC`, `0` dropped frames (`MO-0`), `0` `c2pa` | [Chờ dựng] | ⚪ Pending |
| **Contact Sheet từng giây (`review-video`)** | Soi `100%` contact sheet (`0.0s..end`): `VI-1..VI-3` PASS, đóng `100%` mục `chờ giọng` / `chờ dựng` | [Chờ dựng] | ⚪ Pending |
| **Bản đồ động & Tự hiểu khi tắt tiếng (`RULE-08-MAP-CHECK`)** | 100% bản đồ `FX-08` (`CH-12`) có chuyển động rõ qua các frame và tự hiểu khi tắt tiếng | [Chờ dựng] | ⚪ Pending |
| **Chống chồng Phụ đề & Thẻ chữ (`RULE-08-SAFE-ZONE`)** | `1` lớp phụ đề duy nhất (`.srt` rời đổi tên thành `*_CC_youtube.srt`); `0` chuỗi `FX-07` lặp thoại; `0` slide `#0F1216` trơ | [Chờ dựng] | ⚪ Pending |

---

## 2. Bảng Kiểm Kỹ thuật Âm thanh (`AI Acoustic Probe Audit`)

<!-- REQUIRED: AUDIO_SPECS_TABLE -->
| Tiêu chuẩn kiểm tra | Quy chuẩn bắt buộc | Kết quả đo thực tế (`AU-1..AU-5`) | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Độ to tổng thể (`AU-1`)** | **`-14.0 LUFS (±1.0 LUFS)`** | [Chờ đo] | ⚪ Pending |
| **Đỉnh âm lượng thực (`AU-2`)** | **`≤ -1.0 dBFS`** | [Chờ đo] | ⚪ Pending |
| **Biên độ & Độ sạch (`AU-3` / `AU-4`)** | Không rè, không clipping (`none`) | [Chờ đo] | ⚪ Pending |
| **Khoảng lặng, Room Tone & Nhịp nhạc (`AU-5`)** | Room Tone `~ -36 dB` (`0.00 s` Dead Air); đổi màu BGM `~2–3m` + tách riêng `BGM-11` cuối; khoảng lặng `1.0–2.5 s` | [Chờ đo] | ⚪ Pending |

---

## 3. Kiểm tra Đạo đức Giữ chân & Gói Xuất bản ([Publish-Pack.md](publish/Publish-Pack.md))

<!-- REQUIRED: PUBLISH_PACK_AUDIT -->
- [ ] **Khớp Packaging Tầng 1 (`Packaging-to-Opening Continuity`):** 3 tiêu đề `< 60` ký tự (không khuôn AI/phóng đại nhân quả) và 3 thumbnail `16:9` nối thẳng vào `0:00–0:30` của phim.
- [ ] **Sạch mã nội bộ trong khối Copy-Paste:** Khối `Description` và `Pinned Comment` (D-053) đã xóa `100%` mã `[SRC-nn]`, `[F-nn]`, `VD-nn`.
- [ ] **Màn hình kết & Sản phẩm `CH-9`:** Đã kiểm `Selected Sources`, timecode [`Episode-Research-Notes.md`](publish/Episode-Research-Notes.md), `0` `c2pa`, và vùng nút End Screen trỏ Playlist *The Strategic Hamlet Program*.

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
- [ ] `[QG8-CRIT-1]` (`[RULE-08-ENGINEERING-FIDELITY]`): `video-check` & `--lint-only` (`0` errors / `0` `LINT-FOOTAGE-FIT`); master `.mp4` `1920×1080`, `30 fps`, H.264/AAC, `0` dropped frames, 100% mục `chờ giọng`/`chờ dựng` đã đóng.
- [ ] `[QG8-CRIT-2]` (`[RULE-08-AUDIO-COMPLIANCE]`): `-14.0 LUFS (±1.0)` & `True Peak <= -1.0 dBFS`; Room Tone `~ -36 dB`; BGM reset `~2–3m` + outro `BGM-11` tách riêng.
- [ ] `[QG8-CRIT-3]` (`[RULE-08-SAFE-ZONE]`): Phụ đề khớp từng từ, đúng Safe Zone `16:9`, `.srt` rời đổi tên `*_CC_youtube.srt`.
- [ ] `[QG8-CRIT-4]` (`[RULE-08-MAP-CHECK]`): `100%` contact sheets đã soi (`0` FLAG); mọi bản đồ `FX-08` có chuyển động & tự hiểu khi tắt tiếng.
- [ ] `[QG8-CRIT-5]` (`[RULE-08-PACKAGING-CONTINUITY]`): `Publish-Pack.md` khớp Packaging Tầng 1, tiêu đề `< 60` chars, sạch mã nội bộ, thumbnail `16:9` đã kiểm mắt.
- [ ] `[QG8-CRIT-6]` (`Step 5 Niche Publishing Deliverables`): `Selected Sources`, End Screen, `Episode-Research-Notes.md` và `0` `c2pa` đã xác minh.
- [ ] `[QG8-CRIT-7]` (`Continuous Full-Export Film Audit`): Kiểm toàn bản xuất xác nhận `0` chuỗi thẻ chữ `FX-07` nối tiếp hay slideshow tĩnh.
- [ ] `[QG8-CRIT-8]` (`[RULE-08-MOBILE-SCREEN]`, `[RULE-08-HUMAN-GATE-3]`): Đợi Owner kiểm trên điện thoại thật và ký `PASS 🔴 HG-3`.

### Khối Ký duyệt Cổng cứng `🔴 HG-3` (`Owner Final Sign-off`)
- [ ] Đã kiểm tra trên điện thoại thật và phê duyệt bản dựng `.mp4` cùng `Publish-Pack.md` để đăng tải công khai.
- **Ý kiến chỉ đạo của Owner:** [Chờ sản xuất]
- **Ngày duyệt:** [YYYY-MM-DD]
- **Người duyệt:** Nathan Tran
