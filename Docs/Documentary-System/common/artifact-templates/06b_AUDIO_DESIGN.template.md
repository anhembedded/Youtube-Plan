# 06b — Thiết kế Âm thanh & Ma trận Nghe–Nhìn (Audio Design)
<!-- LAYOUT: SECTIONS — cấu trúc gọn, không dùng từ quy trình AI trong nội dung dự án -->
<!-- SCHEMA: AUDIO_DESIGN_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->

- **Video:** {{VIDEO_TITLE}} (`{{VIDEO_SLUG}}`)
- **Định dạng:** {{FORMAT}} <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Âm thanh:** {`Profile A: Short 9:16` / `Profile B: Long 16:9`}
- **Ngách:** {{NICHE_NAME}} · **Quy chuẩn:** `Docs/Niches/<niche>/rules/audio-director.md`
- **Ngày lập:** {{DATE}} · **Cổng:** `QG-6` (đồng bộ 1:1 cùng `06_VISUAL_STORYBOARD.md` & `06_COMIC_PAGE_DIRECTION.md`)
- **Trạng thái:** {{STATUS}} <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-6)" -->

---

## 1. Nguyên tắc cứng & Thước đo LUFS

- **Nguồn âm thấy trên hình PHẢI nghe thấy** (hoặc ghi rõ `intentional silence` + lý do đạo diễn). Không để mưa không tiếng mưa, tiệc cưới không nhạc, phố đêm câm lặng.
- **Chống lặp vô nghĩa:** vẫn cấm tiếng động minh họa máy móc một từ vừa đọc hay làm lộ trước cú lật mà hình đang giấu.
- **Ambience bed chạy liên tục qua cut:** mỗi bối cảnh/thời tiết một bed xuyên cảnh, `J-cut` vào `1.0–1.5 s`, `L-cut` đuôi `1.0–1.5 s`, fade `~1.4 s`. Cấm bed tắt cụt sau `2–4 s` mở cảnh.
- **Tính `gain_db` bằng số đo thật (cấm chỉnh theo cảm tính):** `gain_db = LUFS mục tiêu hiệu dụng − LUFS file gốc`. Âm nào nằm dưới giọng `> 40 dB` coi như **không tồn tại**.

| Lớp âm | Mức mục tiêu hiệu dụng | Ghi chú |
| :--- | :--- | :--- |
| **Voice (`VO`)** | Median người dẫn (chuẩn hóa các vai khác về mốc, giữ `~50%` biên độ từng câu) | Nguồn chuẩn cho toàn tập |
| **Ambience bed** | `−36…−40 LUFS` (mưa/phố/đám đông `−34…−36 LUFS`) | Vùng lặng `[NO-HUMOR ZONE]`: `−42…−46 LUFS` |
| **Foley vật chứng** | Đỉnh `−28…−32 LUFS` | Gắn sát hành động gần (cửa, giấy, nhẫn, guốc, chén, xe) |
| **Diegetic music** | `−32…−36 LUFS` | Lọc/nghe qua vách, cửa, rèm đúng không gian |
| **Score (`BGM-nn`)** | Sidechain duck dưới thoại (`below_voice_db`) | Lùi thêm `+2–3 dB` khi ambience/diegetic đang kể; dâng lên ở đoạn không lời/kết phim |

---

## 2. Ma trận Nghe–Nhìn theo Cảnh (`AV Matrix` — cấm để ô trống)
<!-- REQUIRED: AV_MATRIX -->

### `SC-01` · {Không gian / Thời tiết / Sự kiện / Hành động gần}
- **Ambience Bed:** {`SFX-nn` / spec tạo mới / `intentional silence` + lý do} · `J/L-cut`: {s} · `file LUFS` → `gain_db`
- **Foley:** {`SFX-nn` gắn `KF` / `T-ID` · `intentional silence` + lý do} · `file LUFS` → `gain_db`
- **Diegetic Music:** {`BGM/SFX` hoặc `không có trong khung`}
- **Score (`BGM-nn`):** {mã bản nhạc, `below_voice_db`, đoạn tăng/rút/tắt}
- **Voice & Khoảng lặng:** {điểm ngắt `s` · ghi rõ khoảng lặng nằm ngoài file giọng}

---

## 3. Kế hoạch `BGM-nn` toàn tập (hạn chế lặp trong 1 tập)
<!-- REQUIRED: BGM_TRACKS_TABLE -->
### `[0:00 - ...]`
- **Chặng / Cảnh:** `SC-01..`
- **Mã & Tên (`Docs/Resources/Audio/BGM/`):** `BGM-nn`
- **Vai trò cảm xúc & Chuyển:** {mở / giữ căng / dâng / tắt hẳn} · `below_voice_db`: {số} · `fade_in / fade_out`: {s}

---

## 4. Kho hiệu ứng & Spec tạo mới cho file còn thiếu (`§3b`)
<!-- Cấm tự thay thế bằng file gần giống sai bối cảnh/thời đại. -->
- **Tái sử dụng đã kiểm kho (`check_stock.py` exit `0`):** {`SFX-nn`, `BGM-nn`}
- **Thiếu — Spec tạo mới (chỉ tạo sau khi chủ kênh duyệt):**
  - **Mã / Tên file:** `{SFX-nn_slug.mp3}` · **Loại:** {`SFX` / `BGM`} · **Thời lượng / Loop:** {s, loop/one-shot, stereo/mono}
  - **Prompt (EN, khóa thời đại/nơi chốn):** `{...}` · **Avoid:** `{...}`
  - **Đích lưu / Vị trí cue:** `{Docs/Resources/Audio/...}` · `{SC-xx, t, J/L-cut, gain_db mục tiêu}`

---

## 5. Kiểm chứng cuối (`Foley Audit` + `2` bài test nghe)
- **Kiểm độ phủ Foley:** tổng cue Foley `{N}`, file Foley tồn kho chưa dùng `{danh sách}`, hành động gần bị câm `{0 hoặc danh sách kèm lý do}`.
- **Test nhắm mắt (tắt hình):** mẫu {mưa / lễ-đám đông / phố / vùng lặng / kết} — nhận ra nơi & sự kiện chỉ bằng tai? {`Chờ nghe` / `PASS` / `Sửa`}
- **Test tắt tiếng (nhìn hình):** mọi nguồn âm thấy trong khung có tiếng tương ứng hoặc lý do `withhold`? {`Chờ kiểm` / `PASS` / `Sửa`}
- **Đối chiếu đường đi:** `06b cue → timeline clip → file thật trên đĩa → LUFS hiệu dụng`.
