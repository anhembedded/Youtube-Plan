# 08 — Kiểm định Chất lượng Bản dựng Cuối (Final QC & Deliverables · Tiếng Việt — `Track VI`)

<!-- SCHEMA: FINAL_QC_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, NICHE_NAME, DATE, FINAL_RENDER_PATH, STATUS, HG3_APPROVAL -->
- **Video:** Tập 3 · *Ai thực sự kiểm soát ngôi làng?* (`who-controlled-the-village`)
- **Định dạng:** Bản dài `16:9` <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Sản xuất & QC Khóa theo Định dạng (`ACTIVE_PRODUCTION_PROFILE`):** `Profile B: Long 16:9` (`1920×1080` · `0:00–0:30` Click-Promise · phong cách *Hybrid 3 lớp 2D Comic* `Channel-vi/` + thẻ Polaroid `T1` · tái sử dụng `SFX`/`BGM` của bản EN + tách `BGM-11` cuối · tách phụ đề rời `*_CC_youtube.srt`)
- **Track & Ngôn ngữ:** `Track VI (Channel-vi/)` · Tiếng Việt <!-- ENUM: "Tiếng Anh", "Tiếng Việt" -->
- **Ngách:** AMN-13 · Where They Stood: Vietnam War
- **Ngày lập:** 2026-11-25 <!-- FORMAT: YYYY-MM-DD -->
- **Tệp xuất bản & Mã băm (`D-056`):** `produce/VP-nnn_vi/build/who-controlled-the-village.mp4` (`sha256_12: [mã hash]`, `[số frame]` frames, `[thời lượng] s`)
- **Cổng chất lượng:** `QG-8` — 🔴 **HUMAN GATE 3 (Owner Physical Mobile Sign-off)**
- **Kết luận:** 🟡 Draft <!-- ENUM: "🟡 Chờ Owner kiểm điện thoại & duyệt (HG-3)", "🟢 Đã nghiệm thu (PASS HG-3 — Sẵn sàng đăng)" -->

---

## 1. Bảng Kiểm Kỹ thuật Thị giác, Lint & Contact Sheet (`AI Probe & Contact-Sheet Audit`)

<!-- REQUIRED: VISUAL_SPECS_TABLE -->
| Tiêu chuẩn kiểm tra | Quy chuẩn bắt buộc theo `Profile B: Long 16:9` (`Channel-vi/`) | Kết quả đo thực tế (`vidkit` probe & `review-video`) | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Cổng Lint trước dựng (`Demo-First Gate`)** | `video-check` & `video-build --lint-only`: `0` lỗi | [Chờ dựng] | ⚪ Pending |
| **Độ phân giải & Khung hình** | `1920×1080` (`16:9`), `30 fps`, `H.264 / AAC`, `0` dropped frames (`MO-0`) | [Chờ dựng] | ⚪ Pending |
| **Contact Sheet từng giây (`review-video`)** | Soi `100%` contact sheet (`0.0s..end`): `VI-1..VI-3` PASS; thẻ Polaroid `T1` & tem ngày tiếng Việt không lỗi dấu | [Chờ dựng] | ⚪ Pending |
| **Bản đồ & Hoàng Sa / Trường Sa (`CH-12`)** | Đủ Hoàng Sa, Trường Sa ([D-147](../../../../../../Decisions/D-147_amn13-paracel-spratly-allowed-on-maps.md)), biên giới nét đứt ([D-108](../../../../../../Decisions/D-108_amn13-maps-borders-and-zoom-in.md)), tự hiểu khi tắt tiếng & có animation | [Chờ dựng] | ⚪ Pending |
| **Chống chồng Phụ đề** | `1` lớp phụ đề duy nhất (`.srt` rời đổi tên thành `*_CC_youtube.srt`) | [Chờ dựng] | ⚪ Pending |

---

## 2. Bảng Kiểm Kỹ thuật Âm thanh (`AI Acoustic Probe Audit`)

<!-- REQUIRED: AUDIO_SPECS_TABLE -->
| Tiêu chuẩn kiểm tra | Quy chuẩn bắt buộc | Kết quả đo thực tế (`AU-1..AU-5`) | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Độ to tổng thể (`AU-1`)** | **`-14.0 LUFS (±1.0 LUFS)`** | [Chờ đo] | ⚪ Pending |
| **Đỉnh âm lượng thực (`AU-2`)** | **`≤ -1.0 dBFS`** | [Chờ đo] | ⚪ Pending |
| **Biên độ & Độ sạch (`AU-3` / `AU-4`)** | Không rè, không clipping (`none`) | [Chờ đo] | ⚪ Pending |
| **Khoảng lặng, Room Tone & Nhịp nhạc (`AU-5`)** | Room Tone `~ -36 dB`; `SFX`/`BGM` kế thừa bản EN + tách `BGM-11` cuối; khoảng lặng `1.0–2.5 s` | [Chờ đo] | ⚪ Pending |

---

## 3. Kiểm tra Đạo đức Giữ chân & Gói Xuất bản ([Publish-Pack.md](publish/Publish-Pack.md))

<!-- REQUIRED: PUBLISH_PACK_AUDIT -->
- [ ] **Khớp Packaging (`Packaging-to-Opening Continuity`):** 3 tiêu đề `< 60` ký tự tự nhiên bằng tiếng Việt, không khuôn AI, khớp thumbnail `16:9` 2D Comic.
- [ ] **Sạch mã nội bộ trong khối Copy-Paste:** Khối `Description` và `Pinned Comment` (D-053) đã xóa `100%` mã nội bộ (`[SRC-nn]`, `[F-nn]`, `VD-nn`).
- [ ] **Khai báo `Channel-vi/` & `Altered content`:** Áp dụng đúng cài đặt `Channel-vi/Platform-Settings.md` (`CH-4`, `CH-5`) cho Owner kiểm tra trước khi đăng.

---

## 4. Kiểm tra Thực tế trên Thiết bị Di động của Owner (`RULE-08-MOBILE-SCREEN` — Chỉ Owner tích tại `🔴 HG-3`)

<!-- REQUIRED: MOBILE_CHECKLIST -->
> **Quy tắc bắt buộc:** Trợ lý AI bắt buộc để trống `[ ]` mục này khi bàn giao. Chỉ Owner đánh dấu sau khi kiểm trên điện thoại thật.

- [ ] **Xem trên màn hình điện thoại thật (cầm cách mắt 30–40 cm):** Tranh 2D Comic, thẻ Polaroid, tem ngày và phụ đề tiếng Việt đọc rõ, đúng dấu.
- [ ] **Kiểm tra vùng che giao diện thật (App UI Safe Zone):** Không chi tiết quan trọng nào bị UI YouTube che khuất.
- [ ] **Nghe qua loa ngoài điện thoại thật:** Giọng đọc tiếng Việt rõ nét, BGM không lấn giọng, khoảng lặng tự nhiên.
- [ ] **Cảm nhận nhịp giữ chân toàn bài:** Cú mở `0–30 s`, nhịp giữa và đoạn kết giữ trọn mạch cảm xúc.

---

## 5. Rà soát Khớp nối Cổng QG-8 & Nghiệm thu `🔴 HG-3`

<!-- REQUIRED: QG8_EVALUATION_CHECKLIST, OWNER_HG3_BLOCK -->
- [ ] `[QG8-CRIT-1]` (`[RULE-08-ENGINEERING-FIDELITY]`): `video-check` & `--lint-only` (`0` errors); master `.mp4` `1920×1080`, `30 fps`, H.264/AAC, `0` dropped frames.
- [ ] `[QG8-CRIT-2]` (`[RULE-08-AUDIO-COMPLIANCE]`): `-14.0 LUFS (±1.0)` & `True Peak <= -1.0 dBFS`; Room Tone `~ -36 dB`.
- [ ] `[QG8-CRIT-3]` (`[RULE-08-SAFE-ZONE]`): Phụ đề khớp từng từ, `.srt` rời đổi tên `*_CC_youtube.srt`.
- [ ] `[QG8-CRIT-4]` (`[RULE-08-MAP-CHECK]`): `100%` contact sheets đã soi (`0` FLAG); bản đồ có chuyển động, Hoàng Sa/Trường Sa & tự hiểu khi tắt tiếng.
- [ ] `[QG8-CRIT-5]` (`[RULE-08-PACKAGING-CONTINUITY]`): `Publish-Pack.md` khớp Packaging, sạch mã nội bộ, thumbnail `16:9` đã kiểm mắt.
- [ ] `[QG8-CRIT-6]` (`Channel-vi/ Deliverables`): Công khai phương pháp đối chiếu & minh bạch minh họa 2D Comic + thẻ gốc `T1`.
- [ ] `[QG8-CRIT-7]` (`Continuous Full-Export Film Audit`): Kiểm toàn bản xuất xác nhận không trượt thành slideshow tĩnh.
- [ ] `[QG8-CRIT-8]` (`[RULE-08-MOBILE-SCREEN]`, `[RULE-08-HUMAN-GATE-3]`): Đợi Owner kiểm trên điện thoại thật và ký `PASS 🔴 HG-3`.

### Khối Ký duyệt Cổng cứng `🔴 HG-3` (`Owner Final Sign-off`)
- [ ] Đã kiểm tra trên điện thoại thật và phê duyệt bản dựng `.mp4` cùng `Publish-Pack.md` để đăng tải công khai lên `Channel-vi/`.
- **Ý kiến chỉ đạo của Owner:** [Chờ sản xuất]
- **Ngày duyệt:** [YYYY-MM-DD]
- **Người duyệt:** Nathan Tran
