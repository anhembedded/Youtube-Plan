# 08 — Kiểm định Chất lượng Bản dựng Cuối (`Final QC & Deliverables`)
<!-- LAYOUT: SECTIONS — không dùng bảng Markdown; dùng tiểu mục ### và gạch đầu dòng (D-237) -->

<!-- SCHEMA: FINAL_QC_V3 -->
- **Video:** America's Electronic Fence vs. a Transistor Radio (`mcnamara-electronic-fence-1966-1973`)
- **Định dạng:** Bản dài 16:9
- **Hồ sơ Sản xuất & QC (`ACTIVE_PRODUCTION_PROFILE`):** `Profile B: Long 16:9`
- **Ngôn ngữ:** Tiếng Anh (`Track EN` · `International-EN`)
- **Ngách:** AMN-13 · Where They Stood: Vietnam War
- **Ngày lập:** `2026-12-21`
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 0.9` · `UPSTREAM_VERSIONS: 01–07` · `LAST_VALIDATED: 2026-12-21`
- **Tệp đang kiểm:**
  - Preview v3 (mới nhất, đã sửa hết 6 lỗi kiểm bản dựng): `produce/VP-047_en/build/mcnamara-electronic-fence-1966-1973_preview.mkv` (`854×480 @ 10 fps`, `1268.9 s`, `h264_qsv`)
  - Final `1080p` cũ (v1 — **KHÔNG DÙNG ĐỂ ĐĂNG**, còn lỗi hình/nhạc cũ): `produce/VP-047_en/build/mcnamara-electronic-fence-1966-1973.mkv` (`sha256_12: ab3bcb911d29`)
- **Cổng chất lượng:** `QG-8` — 🔴 **HUMAN GATE 3 (Owner Physical Mobile Sign-off)**
- **Kết luận hiện tại:** `🟡 Chờ render final 1080p v3 + Owner kiểm điện thoại & duyệt (HG-3)`

---

- **Container/subtitle verification (`D-185`):** Preview v3 là `matroska,webm` (`DL-1 PASS`). File phụ đề rời đầy đủ **`mcnamara-electronic-fence-1966-1973_full_239.srt`** (`314` cues, sinh từ đủ `239` câu gốc, ngắt `<= 42` ký tự × `2` dòng) đã chép cạnh `_preview.mkv`. Track nhúng trong MKV hiện vẫn là `50` cues cũ của `vidkit` (`DEF-04`) — **bắt buộc mux lại SRT `314` cues khi xuất `1080p final v3`**.
- **Audio-to-script evidence:** Đã dùng `239` clip `Michael Tran · eleven_v4` (`05b_VOICE_PRODUCTION.md`). **Chưa có biên bản nghe kiểm thực tế bằng tai (`VO-1`)** cho các tên tiếng Việt — chờ Owner nghe xác nhận.

## 1. Bảng Kiểm Kỹ thuật Thị giác, Lint & Contact Sheet (số đo preview v3)

### Cổng Lint trước dựng (`Demo-First Gate`)
- **Quy chuẩn:** `video-check` & `video-build --lint-only`: `0` lỗi.
- **Kết quả đo thực tế (v3):** `step 1 completed in 0.13 s`, `phase lint: 0.13 s`, **`0` lỗi**, chỉ còn `1` cảnh báo `LINT-TEXT-MOTION` trên `ov_CH01_part1` (`PL_CH01`).
- **Trạng thái:** 🟢 Đạt (v3 preview)

### Độ phân giải & Khung hình (`Resolution / FPS`)
- **Quy chuẩn `Profile B`:** `1920×1080`, `30 fps`, `H.264 / AAC` trong `.mkv`.
- **Kết quả đo thực tế:** Preview v3 là `854×480 @ 10 fps` (`12,689` frames, `h264_qsv`). **Chưa render bản `1080p @ 30 fps` cho v3.**
- **Trạng thái:** 🟡 Chờ render `1080p final v3` sau khi Owner duyệt preview v3

### Kiểm tra Contact Sheet & Bảo toàn Hình khối (`review-video`)
- **Kết quả đo thực tế (v3):**
  - `VI-1` (khung đen `>= 0.1 s`): **`none` (`PASS`)** — đã xóa toàn bộ 69 điểm chớp đen tại điểm cắt.
  - `VI-3` (flash screening): **`frames=12689 swings=61 windows=none` (`PASS`)**.
  - `MO-8 / MO-9`: `135` cuts, min `0.4 s`, median `6.5 s`, motion median `2.44`.
  - Đã mở kiểm chứng lại 4 tờ contact sheet sau sửa (`sheet_01.png`, `sheet_66.png`, `sheet_86.png`, `sheet_106.png`):
    - **Nghiêm trọng (`sheet_66.png`, `780–785 s`):** Đã gỡ cảnh `VF-10` có thi thể, thay bằng `VF-15c` phân tích ảnh trinh sát nối sang `VA-25` cảm biến `ADSID`.
    - **P1 `sheet_01.png` (`0–11 s`):** Đã gỡ nhãn sai `ARCHIVAL FILM - U.S. DoD` khỏi ảnh Wikimedia `VA-11`; chỉ hiện đúng trên phim `VF-15b`.
    - **P1 `sheet_106.png` (`1260–1268 s`):** Chữ End Screen bên trái **nguyên vẹn 100%**, không cắt chữ.
    - **P2 `sheet_86.png` (`1026 s`):** Thay khung tĩnh LBJ `VF-12` bằng cảnh động `VF-16` Robert McNamara.
  - Chưa mở toàn bộ `106/106` tờ contact sheet của v3 (mới đối chiếu `4` tờ trọng điểm sau khi kiểm `8` tờ ở v2).
- **Trạng thái:** 🟡 Đạt các lỗi chính — chờ duyệt full sheet khi xuất `1080p final v3`

### Máy & công cụ (`video-doctor`)
- **Kết quả đo thực tế:** `Python 3.12.10`, `Pillow 13.0.0`, `ffmpeg 9.0.2`, `OpenCV 5.1.0`, `h264_qsv` đều `PASS`. Còn `ENV-3 FLAG` (thiếu `raqm` cho Pillow trên Windows; video là `EN`, có vài ký tự tiếng Việt `áòơưễờ—`) và `ENV-7/8 INFO` (thiếu Node.js/Remotion — không dùng `motions`).
- **Trạng thái:** 🟡 Ghi nhận giới hạn môi trường

### Bản đồ tự hiểu khi tắt tiếng (`RULE-08-MAP-CHECK`)
- **Kết quả đo thực tế:** Đã sử dụng bản đồ động `ANIM_MAP_B04.mp4` (`B04`, `B17`) kết hợp bản đồ hoạt họa `VF-15a` (`65–115 s`, *Bugging the Battlefield*).
- **Trạng thái:** 🟢 Đạt trên preview v3 — chờ kiểm lại độ nét chữ ở `1080p`

---

## 2. Bảng Kiểm Kỹ thuật Âm thanh (`AU-1..AU-5`)

### Độ to tổng thể (`AU-1` Integrated Loudness)
- **Quy chuẩn:** **`-14.0 LUFS (±1.0 LUFS)`**
- **Kết quả đo thực tế (v3 preview):** **`-14.8 LUFS`**
- **Trạng thái:** 🟢 Đạt

### Đỉnh âm lượng thực (`AU-2` True Peak)
- **Quy chuẩn:** **`≤ -1.0 dBTP`**
- **Kết quả đo thực tế (v3 preview):** **`-1.2 dBTP`** (đã cải thiện từ `+0.1` bản v1 → `-0.1` bản v2 → `-1.2 dBTP` bản v3)
- **Trạng thái:** 🟢 Đạt

### Biên độ (`AU-3`) & Khoảng lặng (`AU-4` / `AU-5`)
- **Kết quả đo thực tế (v3 preview):** `LRA = 5.4 LU` (`INFO`), lời đầu tiên `0.00 s` (`AU-5 PASS`), `1` khoảng lặng `0.8 s` tại `452.4–453.2 s` (`AU-4 REVIEW` — điểm chuyển giữa `B07` Thailand và terminal).
- **Trạng thái:** 🟢 Đạt (`AU-4` chờ nghe xem có tự nhiên)

### Nhạc nền (`BGM`)
- **Kết quả đo thực tế (v3):** Đã đổi từ `98%` tối (`BGM-27/28`) sang `BGM-23 / 24 / 25 / 26 / 11` (chỉ giữ `BGM-28` cho 3 beat `[NO-HUMOR ZONE]` `B09`, `B11`, `B19`). `voice_over_music_db` đo bằng `video-sound`: **`8.7–16.0 dB`**.
- **Trạng thái:** 🟡 Chờ Owner nghe xác nhận độ sáng nhạc nền

---

## 3. Hạng mục `Final` còn chờ
- [ ] Render lại bản **`1080p @ 30 fps` final v3** (`~35 phút` với `h264_qsv`) và ghi `sha256_12` mới vào `build-manifest.json`.
- [ ] Mux file **`mcnamara-electronic-fence-1966-1973_full_239.srt`** (`314` cues) vào MKV final làm track phụ đề duy nhất.
- [ ] Kiểm đủ **`106/106` contact sheet** của bản `1080p final v3` và kiểm `0` metadata `c2pa`.
- [ ] Xử lý `DEF-01` (nguồn sơ cấp) và `DEF-02` (đồng bộ `06`/`06b`/`MANIFEST.md`).

---

## 4. Kiểm tra trên Điện thoại Thực tế (Owner — `HG-3` · `RULE-08-MOBILE-SCREEN`)
- [ ] Chữ tiêu đề, biểu đồ `B16`, bản đồ `B04/B17`, và End Screen `S22` đọc rõ trên màn hình điện thoại ở chế độ ngang `16:9`.
- [ ] Phụ đề `314` cues khớp miệng/nhịp giọng đọc, không che hình quan trọng.
- [ ] Giọng đọc `Michael Tran` phát âm tên riêng tiếng Việt (*Trường Sơn, Nguyễn Bá Tòng, U Bò, cây nhiệt đới, gậy ông đập lưng ông, Đồng Sĩ Nguyên*) tự nhiên qua loa điện thoại.
- [ ] Nhạc nền `BGM-23/24/25/26` và `BGM-28` (ở `B09/B11/B19`) có sắc thái vừa ý, không quá tối và không át giọng.
- [ ] Chưa phát hiện bất kỳ cảnh nhạy cảm / sai sự thật / lỗi bản quyền nào.
- **Ký duyệt `HG-3`:** `☐ Chưa ký` (Owner: Nathan Tran)
