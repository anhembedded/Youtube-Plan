# 06b — Bản Thiết kế Âm thanh & Nhạc nền (Audio Design & Soundscape — Bản dài 16:9)

<!-- SCHEMA: AUDIO_DESIGN_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** The Weapons of the Vietnam War Explained (`weapons-of-the-vietnam-war-explained`)
- **Định dạng:** Bản dài 16:9 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Âm thanh (`ACTIVE_AUDIO_PROFILE`):** `Profile B: Long 16:9 · Natural Runtime (9:53 / 593 s)` · Ngôn ngữ nguồn: Tiếng Anh (`Track EN`, `Chuck Miller`, `Eleven v4`, `94/94` tệp `D-212` đã đo kiểm `433.28 s` thoại thô). Thực hiện đúng ý đồ nghe tại [`long/03_DIRECTOR_BLUEPRINT.md`](../03_DIRECTOR_BLUEPRINT.md) Module 5 (`HG-1 LOCKED`, `SRC-586`) & [`03_STYLE_GUIDE.md` §3](../../../../rules/03_STYLE_GUIDE.md#3-hướng-triển-khai-âm-thanh-theo-định-dạng-audio-direction-v3).
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-12 <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-6` (đồng hành cùng [`06_VISUAL_STORYBOARD.md`](06_VISUAL_STORYBOARD.md))
- **Trạng thái:** 🟢 Pass (QG-6) <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-6)" -->

---

## 1. Ý đồ Nghe và Diễn tiến Âm thanh

- **Bản sắc và mạch (`Blueprint Module 5`):** Trải nghiệm nghe mang sắc thái **một buổi tham quan bảo tàng & kho lưu trữ có người bạn am hiểu sử học dẫn chuyện** (*Illustrated Curiosity*, không gồng giọng trailer và không dùng nhạc bi tráng ca ngợi hỏa lực). Thay vì chạy 1 loop duy nhất cả 10 phút hay 6 bài rời rạc, tập dùng **một gia đình motif piano–cello chủ đạo gồm 4 biến thể (`BGM-02` → `BGM-03` → `BGM-04` → `BGM-05`)** làm sợi chỉ khám phá từ `Opening` qua `Infantry`, `Beyond`, `K-50M`, `War in the Sky`, rồi quay lại **`BGM-02` + `BGM-11`** ở phần kết; riêng hai chặng cần hạ nhiệt/trọng lượng vật chất (`B09` hậu quả mìn dùng `BGM-10` pad tĩnh trầm, `SEQ-04–05` Armor & Heavy Arsenal dùng `BGM-19` dây trầm tĩnh lặng) thay đổi sắc thái theo chức năng câu chuyện.
- **Cách dùng:** Nhạc và SFX chỉ đổi khi **câu chuyện đổi không gian hoặc điểm nhìn** (`Museum Curiosity` → `Sober Reality` → `International Provenance Micro-story` → `Industrial Armor/Artillery Scale` → `Airspace Horizon` → `Collection Callback`). Tuyệt đối tránh lặp `stinger` mỗi khi hiện tên vũ khí và không chèn tiếng kim loại lên từng hiện vật.
- **Nguồn (`D-100`, `D-142`):** **100% lớp `BGM` và `SFX/Ambience` là âm thanh thiết kế sẵn từ kho nội bộ đã đăng ký tại `Docs/Resources/Audio/`**, hoàn toàn **không** sử dụng hay giả mạo băng thu âm chiến trường lịch sử (mọi ảnh thời chiến và ảnh bảo tàng đều im tiếng gốc). Tuyệt đối **không** dùng tiếng súng nổ, đạn réo, cánh quạt trực thăng hay tiếng máy công xưởng mô phỏng thao tác chế tạo (`[BAN-06]`).
- **Khoảng lặng & Nhịp thở (`Silence / Observation Holds`, phi quota):** Áp dụng đúng 4 nhịp quan sát có chủ đích của Blueprint (tất cả đều dùng `SFX-25` room tone `-36 dBFS` để liền mạch sàn tiếng, phân biệt hoàn toàn với mất tín hiệu):
  1. `S01` (`0:00.0–0:00.5`, `0.5 s` cold-open pickup) và `S11` (`1:21.0–1:21.5`, `0.5 s` nhìn ảnh hầm `VA-04` trước lời).
  2. `S21–S22` (`B09`, `3:25–3:47`, `~3.8 s` rải nhẹ cuối cảnh mìn `Claymore`): tắt biến thể nhịp tò mò `BGM-03`, giữ `BGM-10` tối giản `-28 dB` dưới nền room tone `-36 dBFS`.
  3. `S23` (`B10`, `3:47.0–3:48.0`, `1.0 s` khoảng lặng chuyển giọng sang `K-50M`) & `S29` cuối (`~1.5 s` nhịp hít sâu trước khi sang thiết giáp `B13`).
  4. `S39` (`B17`, `6:44.0–6:45.5`, `1.5 s` lặng quan sát đầu ảnh `Biên Hòa 1969` `VA-23`, cộng `~8.6 s` khoảng thở rải cuối cảnh nhìn con người bên khẩu pháo `M107`) và `S50` (`B21`, `8:53–9:01`, `~9.2 s` cầu nhạc không lời mở không gian sang hồi kết).

---

## 2. Kế hoạch Âm thanh 4 Lớp Chi tiết (Four-Layer Audio Plan)

### Lớp 1: Giọng đọc (Voiceover — VO)
<!-- REQUIRED: VO_PARAMS -->
- **Giọng và cơ sở đo thật:** Sử dụng trọn bộ **`94/94` tệp MP3 `Chuck Miller` (`Eleven v4`)** do Owner tạo từ `05b_VOICE_PRODUCTION.md`, lưu tại `assets/audio/T01_narrator_b01_01.mp3`..`T94_narrator_b22_04.mp3` (tổng dung lượng `8.24 MiB`, kiểm giải mã `ffmpeg -xerror`: **`0` lỗi**). Tổng thời lượng thoại thô đo bằng `ffprobe`: **`433.28 s` (`7.22 m`)**, loudness thô trung bình **`-24.7 LUFS`** (`-30.7` đến `-18.1 LUFS`), True Peak tối đa **`-1.2 dBFS`**. Không cắt tốc độ hay *retime* bất kỳ file câu nào; dùng khoảng nghỉ giữa câu bằng giây (`D-212`, `0.35–0.85 s` giữa các câu trong beat và `1.0–1.5 s` tại ranh giới cảnh) để khớp chính xác tổng khung `593.00 s` (`9:53`). Nghe kiểm `1x` diễn xuất trọn tập gắn cùng `60–90 s` moving preview tại bước cuối Tầng 6 trước `QG-7` & 🔴 `HG-2`.
- **Ducking (`pack.json` `bed_below_db` / `D-135`, `D-138`):** Giọng đọc sau normalize đạt **`-14.0 LUFS` (`pack.json` `-14.2 LUFS`)**. Giữ nhạc nền dưới giọng trong biên độ chuẩn **`12–24 dB` tương đối dưới lời** (`VO` đang nói đặt nhạc từ **`-20 dB` đến `-26 dB` dưới VO**, tức ~`-34` đến `-40 LUFS`), mở lên `-16 dB` đến `-18 dB` trong các cầu nối không lời (`B21` `S50`, `B23` `S53–S54`) để giữ đường dây liên tục mà không lấn át.

### Lớp 2: Nhạc nền, độ liền mạch và điểm chuyển (BGM Track & Reset Plan)
<!-- REQUIRED: BGM_TRACKS_TABLE -->
| Khung thời gian / Chặng | Phân đoạn hoặc Beat | Mã & Tên bản nhạc (`BGM-nn` trong kho) | Vai trò kể chuyện | Mức âm khi không VO | Mức giảm khi có VO (dB tương đối) | Chuyển nhạc (`Transition / Reset`) |
| :---: | :---: | :--- | :--- | :---: | :---: | :--- |
| `0:00 - 2:10` | `SEQ-00` (`B01`) + `SEQ-01` (`B02..B05`) | **`BGM-02`** (`BGM-02_piano-cello-history-take1_75s.mp3`, loop nối mượt `48 kHz`) | Motif tò mò khám phá: piano nhẹ + cello ấm, mở nhịp nhanh gọn vào hiện vật đầu | `-20 dBFS` (RMS mục tiêu ở cầu) | `-20 dB` dưới VO | Crossfade mượt sang `BGM-03` tại đầu `B06` (`2:10`, cắt hình + đổi chương) |
| `2:10 - 3:25` | `SEQ-02` (`B06..B08`) | **`BGM-03`** (`BGM-03_piano-cello-history-take2_75s.mp3`) | Biến thể 2 cùng motif: giữ mạch nhẹ, châm nhẹ nét hóm M79 rồi thư giãn sang ảnh hỗn độn `VA-50` | `-22 dBFS` | `-22 dB` dưới VO | Fade out êm `2.0 s` cuối `B08` (`3:23–3:25`) nhường tông nghiêm túc `B09` |
| `3:25 - 3:47` | `SEQ-02` (`B09` — Mines & Hazards) | **`BGM-10`** (`BGM-10_office-night.mp3`, chỉ low pad nền thưa) | Hạ nhịp vui: chuyển không gian hồ sơ tĩnh trọng, tôn trọng hậu quả chiến tranh `[F-11]` | `-28 dBFS` | `-26 dB` dưới VO | Dứt mượt vào khoảng lặng `1.0 s` mở `B10` (`3:47`) |
| `3:47 - 4:59` | `SEQ-03` (`B10..B12` — `K-50M` Micro-story) | **`BGM-04`** (`BGM-04_piano-cello-history-take3_75s.mp3`) | Biến thể 3 nhấn câu chuyện xuất xứ quốc tế; nối nhịp kể hóm *"family tree"* | `-21 dBFS` | `-22 dB` dưới VO | Rút êm cuối `S29` (`4:57–4:59`) qua L-cut trầm sang `SEQ-04` |
| `4:59 - 7:44` | `SEQ-04` (`B13..B15`) + `SEQ-05` (`B16..B18`) | **`BGM-19`** (`BGM-19_solemn-rural-tension_take2.mp3`, bản thoáng ít đè lời) | Nền double bass/cello sâu mang sức nặng vật lý cho thiết giáp, pháo & con người Biên Hòa (`B17`) | `-22 dBFS` | `-24 dB` dưới VO | Hạ mỏng tại khoảng lặng `1.5 s` mở `S39` (`B17`); L-cut nhẹ sang `BGM-05` cuối `S42` (`7:42`) |
| `7:44 - 9:01` | `SEQ-06` (`B19..B21` — War in the Sky & `16s` Bridge) | **`BGM-05`** (`BGM-05_piano-cello-history-take4_75s.mp3`) | Biến thể 4 rộng mở cho trực thăng & không lực; nở trọn cụm trong `9.2 s` cầu nhạc `B21` (`S50`) | `-18 dBFS` (`S50` bridge) | `-20 dB` dưới VO | Trở lại mượt motif `BGM-02` ở đầu `B22` (`9:01`) |
| `9:01 - 9:28` | `SEQ-07` (`B22` — Collection Callback) | **`BGM-02`** (`BGM-02_piano-cello-history-take1_75s.mp3`) | Đóng vòng tròn: motif mở đầu quay lại đầy đặn, gắn kết 3 thế hệ hình ảnh | `-19 dBFS` | `-20 dB` dưới VO | Crossfade thẳng không đứt sang `BGM-11` tại `9:28` |
| `9:28 - 9:53` | `SEQ-07` (`B23` — Selected Sources & End Screen) | **`BGM-11`** (`BGM-11_reflective-end.mp3`, `30.00 s` không trống, kết mở) | Dư âm học thuật điềm tĩnh dưới `10 s` `Selected Sources` + `15 s` `End Screen` native | `-18 dBFS` (`S53`) giảm dần | `N/A` (không VO) | Fade out mượt `3.5 s` cuối về `-inf` tại `9:53.0` |

### Lớp 3: Âm thanh Môi trường & Room Tone (Ambience / Room Tone Bed)
<!-- REQUIRED: AMBIENCE_TABLE -->
| Khung thời gian | Không gian âm thanh | Mã / Tệp âm thanh nguồn | Mức âm lượng | Vai trò kỹ thuật |
| :---: | :--- | :--- | :---: | :--- |
| `0:00 - 9:53` (Toàn tập, nhất là mọi nhịp lặng) | Room tone nền tĩnh phòng lưu trữ | **`SFX-25`** (`Docs/Resources/Audio/SFX/SFX-25_room-tone-quiet.mp3`, loop liền mạch `15.48 s`) | **`-36 dBFS`** (RMS nền; tuân thủ `pack.json` giới hạn `<= -27.0 dB` offset) | Tránh rớt sàn về câm số tuyệt đối tại các khoảng nghỉ `S01`, `S11`, `S23`, `S39`, `S50` |

### Lớp 4: Danh mục Hiệu ứng Âm thanh Điểm xuyết (SFX Cues — Kiểm bằng `check_stock.py`)
<!-- REQUIRED: SFX_TABLE -->
| Thời điểm / Cụm từ neo | Khớp Shot (`Sxx`) | Mã & Tên hiệu ứng (`SFX-nn`) | Tệp nguồn trong kho (`Docs/Resources/Audio/SFX/`) | Chức năng và nguồn gốc |
| :---: | :---: | :--- | :--- | :--- |
| `0:04` (Cú cắt mở ra B-52D) | `S02` | **`SFX-01`** (`whoosh`) | `SFX-01_whoosh-soft.mp3` (`2.00 s`, `-19 dB` + `sfx_gain_db`) | Luồng chuyển êm giữa hai kích cỡ đối lập `PPSh` → `B-52D` (âm thiết kế kho dự án, không phải tiếng động cơ bay) |
| `0:09` (Hiện tựa `editorial-title`) | `S03` | **`SFX-12`** (`hit_low`) | `SFX-12_hit-low.mp3` (`2.00 s`, `-22 dB`) | Cú trầm đơn đánh dấu nhãn tựa tập theo chuẩn [`FX-Catalogue.md`](../../../../Channel/FX-Catalogue.md) `AMN-13` |
| `0:58` (Mở hồ sơ điều trần 1967) | `S09` | **`SFX-28`** (`paper_rustle`) | `SFX-28_paper-rustle.mp3` (`2.08 s`, `-26 dB`) | Tiếng giấy hồ sơ khẽ khi vào chứng cứ điều trần Quốc hội Mỹ `1967` (chỉ chấm 1 lần, không lặp mọi ảnh) |
| `2:15` (Hiện tên `M79` sau câu đùa nhẹ) | `S15` | **`SFX-04`** (`tick`) | `SFX-04_tick-card.mp3` (`0.69 s`, `-22 dB`) | Tiếng lật thẻ bảo tàng rất khẽ đúng điểm reveal tên `M79 Grenade Launcher` |
| `2:59` (Cắt vào đống khí tài `VA-50`) | `S19` | **`SFX-48`** (`focus_breath`) | `SFX-48_focus-breath.mp3` (`2.00 s`, `-30 dB`) | Hơi không gian trầm khi phá nhịp gallery sạch để nhìn bức ảnh chiến trường hỗn độn `1968` |
| `4:09` / `4:19` (Mở mốc `1941 -> 1962`) | `S25`, `S26` | **`SFX-04`** (`tick`) | `SFX-04_tick-card.mp3` (`-24 dB` hạ thêm trong mix) | Hai điểm chạm nhẹ đánh dấu hai cột mốc chính trên timeline xuất xứ `K-50M` (âm thiết kế, không có âm gia công) |
| `4:40` (Lật vào trang báo cáo `DIA 394`) | `S28` | **`SFX-28`** (`paper_rustle`) | `SFX-28_paper-rustle.mp3` (`-26 dB`) | Điểm chạm văn kiện giải mật `1983` `DIA DST-1110H-394-76` |
| `6:44` (`1.5 s` quan sát Biên Hòa `VA-23`) | `S39` | **`SFX-48`** (`focus_breath`) + `Khoảng lặng` | `SFX-48_focus-breath.mp3` (`-30 dB`) + `SFX-25` (`-36 dBFS`) | Mở không gian tĩnh trước lời `"Bien Hoa, nineteen sixty-nine"`, nhường mắt nhìn con người bên khẩu pháo `M107` |
| `9:28` (Chuyển sang thẻ `Selected Sources`) | `S53` | **`SFX-05`** (`card`) | `SFX-05_card-close.mp3` (`3.20 s`, giảm về `-22 dB` trong mix) | Hợp âm piano/cello trầm khép phần nội dung, bàn giao êm sang `BGM-11` (`10 s Sources` → `15 s End Screen`) |

### 2b. Danh mục Âm thanh Cần Tạo Mới (`Sounds to Create`)
| Mã dự kiến | Shot (`Sxx`) | Độ dài (giây) | Mô tả / Prompt chi tiết để tạo mới | Trạng thái |
| :---: | :---: | :---: | :--- | :---: |
| `[Không có — 100% dùng kho có sẵn]` | — | — | Toàn bộ `BGM-02, 03, 04, 05, 10, 11, 19` và `SFX-01, 04, 05, 12, 25, 28, 48` đã có sẵn tại `Docs/Resources/Audio/`. | 🟢 Đủ `100%` trong kho |

---

## 3. Chuẩn Kỹ thuật Trộn Âm Xuất bản (Mastering Specifications — `RULE-06-AUDIO-STANDARD`)

<!-- REQUIRED: MASTERING_SPECS_TABLE -->
| Kênh | Kế hoạch và đơn vị | Kiểm tra cần làm | Kết quả đo / nghe hiện có |
| :--- | :--- | :--- | :--- |
| Giọng đọc (`VO`) | Đích **`-14.0 LUFS (±1.0 LUFS)`** (integrated), True Peak **`<= -1.5 dBTP`** (`High-pass 80 Hz`, gentle de-ess, giữ sạch đầu/đuôi câu) | Rà kiểm che lời ở các cụm có từ kỹ thuật (`M14/M16`, `PPSh-41/MAT-49`, `S-75/SAM-2`), nghe thử `1x` trên bản ghép chuyển động trước `HG-2` | **Đã đo file thô `94/94`:** `433.28 s` thoại, `-30.7` đến `-18.1 LUFS` (avg `-24.7 LUFS`), peak tối đa `-1.2 dBFS`, `0` lỗi giải mã `ffmpeg`. |
| Nhạc nền, Room tone & SFX | `BGM`: **`-20` đến `-26 dB` tương đối dưới VO** (cầu không lời `-18 dBFS`); `SFX-25`: **`-36 dBFS`**; `SFX` điểm xuyết: `-19` đến `-30 dB` (áp `EQ` lùi `1–2 kHz` 1.5 dB nếu chạm dải giọng) | Chạy `video-sound` kiểm cảnh báo `SOUND-UNDER` & `SOUND-SILENCE`, đối chiếu không tạo cảm giác băng ghi lịch sử giả | Kho `7/7` bản `BGM` (`44.1/48 kHz`) & `7/7` mã `SFX` (`48 kHz`) đã kiểm tồn tại vật lý (`ffprobe` + `check_stock.py`). |
| Tổng thể xuất bản | **`-14.0 LUFS (±1.0 LUFS)`** integrated (`pack.json`: `-14.2 LUFS`), **True Peak `<= -1.0 dBTP`** (`pack.json`: `-2.0 dBTP`) | Tầng 8 đo chính thức file xuất cuối `.mp4/.mkv` qua `ffmpeg ebur128` + `video-review` + Owner nghe loa điện thoại tại 🔴 `HG-3` | Chờ dựng bản hoàn chỉnh ở Tầng 8 (`08_FINAL_QC.md`); phần xem trước Tầng 6 kiểm riêng trên đoạn **`60–90 s` (`3:47–5:10`, `83 s`)**. |

`dB` chỉ chênh lệch hoặc độ tăng/giảm tương đối; `dBFS` chỉ mức tín hiệu số (sample/peak hoặc RMS); `dBTP` chỉ đỉnh thực liên mẫu; `LUFS` đo độ to tích phân theo khung thời gian chuẩn (`ebur128`).
