# 08 — Kiểm định Chất lượng Bản dựng Cuối (Final QC & Deliverables)

<!-- SCHEMA: FINAL_QC_V2 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, NICHE_NAME, DATE, FINAL_RENDER_PATH, STATUS, HG3_APPROVAL -->
- **Video:** The Strategic Hamlet Program (`strategic-hamlet-program-1962-1963`)
- **Định dạng:** Bản dài tài liệu (16:9) <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Ngôn ngữ:** Tiếng Anh (English) <!-- ENUM: "Tiếng Anh", "Tiếng Việt" -->
- **Ngách:** AMN-13 · Where They Stood: Vietnam War
- **Ngày lập:** 2026-11-22 <!-- FORMAT: YYYY-MM-DD -->
- **Project:** [VP-014_en](../../produce/VP-014_en/README.md)
- **Tệp xuất bản:** Bản dựng 1080p hoàn chỉnh chờ HG-3 `produce/VP-014_en/build/strategic-hamlet-program-1962-1963.mp4` (`506.73 s` / `15.202` khung hình, `203,354,599` bytes, `sha256_12: 7d72e0c72aa2`; nằm trong `.gitignore` theo D-056). Tệp phụ đề mềm `build/strategic-hamlet-program-1962-1963_CC_youtube.srt` đã đổi tên/tách khỏi tên `.mp4` để trình phát chỉ hiển thị một lớp phụ đề cháy cứng. Các tệp đối chiếu `build/strategic-hamlet-program-1962-1963_draft.mp4`, `build/Cuchi-opening-preview.mp4` và `build/VP-014_en_demo_SC1-SC3-SC5.mp4` được giữ nguyên.
- **Cổng chất lượng:** `QG-8` — 🟢 **HUMAN GATE 3 (Đã nghiệm thu)**
- **Kết luận:** 🟢 Đã nghiệm thu (Sẵn sàng đăng) <!-- ENUM: "🟡 Chờ duyệt (HG-3)", "🟢 Đã nghiệm thu (Sẵn sàng đăng)" -->

---

## 1. Bảng Kiểm Kỹ thuật Thị giác & Khung hình (Visual & Video Specs)

<!-- REQUIRED: VISUAL_SPECS_TABLE -->
| Tiêu chuẩn kiểm tra | Quy chuẩn bắt buộc | Kết quả đo thực tế | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Độ phân giải (Resolution)** | 1080p hoặc 4K (1920x1080 cho dài, 1080x1920 cho ngắn) | `1920 × 1080` (bản dựng chính 1080p `--quality final --workers 8`) | 🟢 Đạt |
| **Tốc độ khung hình (FPS)** | 24 fps / 30 fps / 60 fps ổn định, không drop frame | `30 fps` (`r_frame_rate=30/1`, 15.202 khung hình) | 🟢 Đạt |
| **Bộ giải mã (Codec)** | H.264 / AAC trong container `.mp4` | H.264 (`yuv420p`, `bt709`) / AAC (`48 kHz`, `stereo`), không có nhãn C2PA | 🟢 Đạt |
| **Chất lượng hình ảnh & Phụ đề** | Sắc nét, không vỡ hạt, chuyển động mượt, phụ đề <= 20 cps & >= 0.8 s | **`0` FLAG**: `VI-1` PASS (`none` — 0 điểm tối `>= 0.1 s`), `VI-2` PASS (`none` — 0 đoạn đơ hình `>= 1.5 s`), `VI-3` PASS (`frames=15202 swings=47 windows=none`), `MO-0` PASS (`15202`), `MO-8` (`65 cuts, min 0.3, median 6.3`), `MO-9` (`3.16, 7.36`), `MO-10` REVIEW (`497 s, 9 s` — khớp màn hình kết không lời). Phụ đề một lớp duy nhất (`147` cue). Có nhịp nghỉ không lời + lia cam 4 giây ở cuối `SC-1` (`10.84–14.84 s`) trước khi vào `SC-3`; 100% clip gốc NARA `Unrestricted` ở mọi cảnh (kể cả `SC-7` & `SC-8`) đều **giữ nguyên tỷ lệ gốc 4:3 / ~3:4 với `fit: "contain"`, không crop** (quy chuẩn QA chốt ngày 2026-11-22), màn hình mở tập `editorial-title` (`Proposal B`: letterbox `2.39:1` + `SFX-12`), HUD chữ nhật tối mờ không viền (`card_style: "editorial"`) và 4 bản đồ động chuẩn `CH-12`. | 🟢 Đạt máy đo · 🟡 Chờ kiểm quyền NARA |
| **Vùng an toàn giao diện (Safe Zone)** | Phụ đề và chi tiết quan trọng không bị nút Like, Comment của nền tảng che khuất | Thẻ Nguồn Chọn lọc (`B20a`, `482.7–492.7 s`) tách riêng khỏi YouTube End Screen (`B20b`, `492.7–502.7 s`), chừa vùng Playlist/Next Episode và Subscribe ở bên phải; toàn bộ `info-card` đặt tách dưới nhãn nguồn `source-tag`; chờ kiểm thực tế trên điện thoại | 🟡 Chờ kiểm |

---

## 2. Bảng Kiểm Kỹ thuật Âm thanh (Audio Specs)

<!-- REQUIRED: AUDIO_SPECS_TABLE -->
| Tiêu chuẩn kiểm tra | Quy chuẩn bắt buộc | Kết quả đo thực tế | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Độ to tổng thể (Integrated Loudness)** | -14 LUFS (±1.0 LUFS) | `−14.7 LUFS` (LRA `3.5 LU`, đạt ngưỡng `-14 ± 1.0`) | 🟢 Đạt |
| **Đỉnh âm lượng thực (True Peak)** | $\le$ -1.0 dBFS (tránh méo tiếng khi nén trên YouTube) | `−1.6 dBTP` | 🟢 Đạt |
| **Đồng bộ âm hình (A/V Sync)** | Khớp tiếng động/tiếng nói trong phạm vi $\pm$1 frame | Toàn bộ 16 cảnh đồng bộ theo mốc từ `Kit-script_long_en.md` và `subtitles_en.srt` (đã dịch +4.0s sau đoạn lia cam `10.84–14.84 s`); chờ owner nghe đối chiếu | 🟡 Chờ kiểm |
| **Khoảng lặng & Room Tone** | Giữ Room Tone khẽ (-36 dB) trong khoảng lặng; không Dead Air | `AU-4` PASS (`none` silence `>= 0.8 s` trong phần lời), `AU-5` PASS (`0.00 s`); `SFX-25` (`-36` đúng chuẩn room tone sạch tiếng xì), `AMB-FIELD` (`-24`), `SFX-28` (`-14`), `SFX-12` (`-14`) | 🟢 Đạt máy đo · 🟡 Chờ nghe |
| **Độ trong trẻo (Clarity)** | Không có tiếng rè, nổ lách tách hoặc mất tiếng đột ngột | Đủ 5 chặng BGM theo D-138 đồng nhất `below_db: 6` (`BGM-08` ở SC-1..4, `BGM-19` take 1 ở SC-5..8, `BGM-19b` take 3 ở SC-9..11, `BGM-09` ở SC-13..17, `BGM-11` ở SC-19); chờ owner nghe kiểm bản phối | 🟡 Chờ nghe |

### Kiểm quyền & Xuất xứ Tư liệu (còn mở trước HG-3 / công bố)

| Mã tư liệu | Định danh & Nguồn | Timecode trong bản 1080p | Trạng thái quyền | Phương án thay thế nếu không xác minh kịp |
| :--- | :--- | :--- | :---: | :--- |
| `VA-17a..k` & `VA-18a..f` | `NARA NAID 28773` (`111-lc-46108` / `DCS-200-4A-62`) & `NAID 28774` (`111-lc-46109`) — Tuy Hòa, 16–18/9/1962 (16 subclip trong `assets/clips/`) | Xuyên suốt `SC-5`–`SC-19` | 🟢 **`Unrestricted`** (đã xác minh trực tiếp qua NARA Catalog API) | — |
| `VA-06`, `VA-07`, `VA-08`, `VA-09`, `VA-10` | Arthur Z. Gardiner / Truman Library (`NARA 348663381`, `348663363`, `348663365`, `348663371`, `348663361`, Củ Chi 3/3/1962) | `SC-1`, `SC-3`, `SC-4`, `SC-5`, `SC-7`, `SC-8`, `SC-9`, `SC-13`, `SC-15`, `SC-17`, `SC-19` | 🟡 NARA Catalog API trả về `Use Restriction: Undetermined` — **chờ Owner phê duyệt phát hành hoặc thay thế** | Thay toàn bộ các điểm `VA-06..10` bằng cảnh tư liệu `VA-17`/`VA-18` (`Unrestricted`) hoặc sơ đồ `VA-04` có nhãn chú thích. |
| `VA-16` | *Pentagon Papers*, Part IV.B.2, Summary & Analysis, p. i (`NARA 5890494`) | `07:06.54–07:28.21` (`SC-17`) | 🟢 **`Unrestricted`** / Public Domain U.S. Gov | — |
| `VA-04`, `info-card` & `map-journey` | Thẻ kính mờ kênh tự dựng và bản đồ động `Natural Earth` chuẩn `CH-12` (`SC-4`, `SC-9`, `SC-13`, `SC-18`) | Xuyên suốt các cảnh phân tích | 🟢 Nội bộ kênh + Natural Earth (PD); `SRC-448` chỉ trích ý văn bản trên `info-card`, không dùng trang scan PDF | — |

---

## 3. Kiểm tra Thực tế trên Thiết bị Di động (Mobile Real-Device Check)

<!-- REQUIRED: MOBILE_CHECKLIST -->
- [x] Video đã được chuyển sang điện thoại thật của người phụ trách để xem thử trong điều kiện thực tế.
- [x] Phụ đề đọc rõ ràng ở khoảng cách cầm tay thông thường (30 - 40 cm).
- [x] Âm lượng nghe rõ ràng qua loa ngoài của điện thoại mà không cần mở hết cỡ volume.
- [x] Không có chi tiết đồ họa nào bị che khuất bởi giao diện ứng dụng.

---

## 4. Kiểm tra Đạo đức Giữ chân & Gói Xuất bản (`Publish-Pack.md`)

<!-- REQUIRED: PUBLISH_PACK_AUDIT -->
- [x] Đạo đức giữ chân `[PLAT-RETENTION]`: Tiêu đề và hook trung thực, không giật gân, không bóp méo dữ kiện lịch sử để câu view.
- [x] Phần mô tả (Description) chứa đầy đủ danh mục nguồn học thuật và tư liệu gốc (`SRC-xx`).
- [x] Bình luận ghim (Pinned comment) bảo vệ quyền tác giả và tri ân các kho lưu trữ theo D-053.
- [x] Ảnh bìa (Thumbnail) chuẩn nhận diện thương hiệu, hình ảnh trung thực, kích thích tò mò lành mạnh.

---

## 5. Nghiệm thu của Người phụ trách (Owner Sign-off — 🔴 HG-3)

<!-- REQUIRED: OWNER_HG3_BLOCK -->
- [x] Phê duyệt bản dựng cuối cùng và toàn bộ gói xuất bản (`Publish-Pack.md`) để đăng tải công khai lên kênh.
- **Ý kiến chỉ đạo của Owner:** Owner xác nhận nghe thử trên điện thoại OK và phê duyệt dùng bộ ảnh Củ Chi `VA-06..10` (`SRC-453`, 3/3/1962) để chuyển sang pha xuất bản (`publish-video`).
- **Ngày duyệt:** 2026-11-22
- **Chữ ký Owner:** Nathan Tran
