# 06b — Bản Thiết kế Âm thanh & Nhạc nền (Audio Design & Soundscape — Bản dài 16:9)

<!-- SCHEMA: AUDIO_DESIGN_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** The Helicopters of the Vietnam War Explained *(slug thư mục: `every-type-of-vietnam-war-helicopter-explained`)*
- **Định dạng:** Bản dài 16:9 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Âm thanh (`ACTIVE_AUDIO_PROFILE`):** `Profile B: Long 16:9` · *Historical Aviation Adventure Documentary* (`Chuck Miller`, `Eleven v4`, ấm áp – tò mò – tôn trọng nhân văn ở `B12/B16`, `0` âm gốc chiến trường, `0` hiệu ứng radio/bom đạn giả, tuân thủ [`03_STYLE_GUIDE.md`](../../../rules/03_STYLE_GUIDE.md) §3)
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-14 <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-6` (đồng hành cùng `long/06_VISUAL_STORYBOARD.md`)
- **Trạng thái:** 🟢 Pass (QG-6) <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-6)" -->

---

## 1. Ý đồ Nghe và Diễn tiến Âm thanh

- **Bản sắc và mạch:** Giữ màu kể chuyện *Historical Aviation Adventure* của tập `EP-03` bằng sự kết hợp giữa giọng trầm ấm, rõ nét của `Chuck Miller` (`-16 LUFS` ước tính mục tiêu) và bốn sắc thái nhạc cụ trong kho sẵn có: `BGM-23` (*curious historical adventure*, mở màn thập niên 60 tới `Huey`), `BGM-24` (*light wit archival detective*, tương phản `OH-6A` / `AH-1G` và giải mã hồ sơ giấy tờ `VNAF` / `VPAF`), `BGM-25` (*industrial weight calm tension*, sức nặng cơ khí và vết nứt `CH-46`), `BGM-26` (*airborne wonder horizon*, `CH-54 Skycrane` và cú tiếp dầu trên không), rút về piano tối giản `BGM-10` cho chương cứu thương `B12` và hòa âm ấm `BGM-11` khi khép lại vòng tròn hình dáng ở `B16–B17`.
- **Cách dùng:** Nhạc và hiệu ứng phục vụ từng chương nội dung chứ **không** cắt nhạc theo đồng hồ. Điểm chuyển giữa `BGM` luôn đi qua nhịp thở `non-vo` hoặc `SFX-48` thoáng khí mượt mà. Các âm `SFX-04`, `SFX-28`, `SFX-51`, `SFX-52` giữ siêu tiết chế (`-26 dB` đến `-32 dB` dưới đỉnh tổng) để hỗ trợ đọc đồ họa/bản đồ mà không lấn thoại.
- **Nguồn:** `100%` âm thanh được kiểm chứng từ kho cục bộ [`Docs/Resources/Audio/`](../../../../../Resources/Audio/BGM/README.md) (`BGM-10, 11, 23..26` & `SFX-04, 05, 12, 25, 28, 48, 51, 52` đều là âm thiết kế sáng tác riêng qua *ElevenLabs Music/SFX*, **không** tự nhận là bản thu lịch sử năm `1961–1975`). Toàn bộ `10` clip lưu trữ `VF-01..10` đều là phim câm hoặc đã tách sạch âm (`an`), **tuyệt đối không** ghép tiếng cánh quạt công nghiệp thô hay tiếng bộ đàm giả vào cảnh Charles Kelly (`B12`).
- **Khoảng lặng:**
  - `S01` (`0:00–0:01.5`): Khoảng mở hình ảnh `1.5 s` trên cánh quạt quay chậm trước khi `Chuck Miller` cất lời ở câu `T01` (nhạc pickup nhẹ).
  - `S04` (`0:27–0:30`, `~3 s`), `S16` (`3:02–3:05`, `~3 s`), `S19` (`3:27–3:30`, `~2.5 s`): Khoảng thở quan sát hình trước khi chuyển chương.
  - `S30` (`5:55–5:56.5`, `~1.5 s`): Lặng nhẹ ngay đầu *Skycrane* để người xem tự nhận ra khoang bụng rỗng trước khi `T43` vang lên.
  - **`S35` (`7:20–7:22.5`, `~2 s` sau T52 — Khoảng lặng chiến lược trọng tâm):** Ngay sau câu trích dẫn `"When I have your wounded"` và câu khép `T52`, rút hoàn toàn `BGM-10` về `-inf`, giữ nguyên `Room Tone` (`SFX-25` `-38 dBFS`) nhằm bảo toàn độ rơi nhân văn tự nhiên (phân biệt rõ với lỗi mất tín hiệu).

---

## 2. Kế hoạch Âm thanh 4 Lớp Chi tiết (Four-Layer Audio Plan)

### Lớp 1: Giọng đọc (Voiceover — VO)
<!-- REQUIRED: VO_PARAMS -->
- **Giọng và cách nghe:** `Chuck Miller` (`Eleven v4`, giọng nam trung bình, chuẩn xác âm tên riêng quân chủng theo từ điển phát âm [`05b_VOICE_PRODUCTION.md` §2](en/05b_VOICE_PRODUCTION.md)). Mức mục tiêu khi phối: khoảng `-16 LUFS` (integrated trên phần có thoại), peak không vượt `-1.5 dBTP`, dải động giữ tự nhiên không nén quá gắt (`ratio <= 2.5:1`), cao độ không đẩy tốc độ giả để nhồi khung `10:40`. Kiểm tra bằng tai `1x` toàn bộ câu chứa tên riêng tiếng Việt (*Sài Gòn, Sóc Trăng, Phú Bài, Pleiku, Cà Mau, Vĩnh Long, Đà Nẵng, Gia Lâm, Kiến An, Nhất Trai*) tại Tầng 8.
- **Ducking:** Sidechain tự động kích từ kênh thoại (`VO`) làm nguồn điều khiển: giảm `BGM` thêm **`-8 dB` đến `-10 dB`** tương đối (`below_db` trên lớp nhạc nền từ mức chuẩn `-20 dBFS` không thoại xuống khoảng `-28` đến `-30 dBFS` khi có thoại), attack `80 ms`, release `450 ms` (kéo dài thành `900 ms` ở đầu câu trích `B12` để nhạc không bật ngược gắt). Nghe kiểm kỹ đoạn đổi giọng sang trích dẫn `T51` (`S35`).

### Lớp 2: Nhạc nền, độ liền mạch và điểm chuyển (BGM Track & Reset Plan)
<!-- REQUIRED: BGM_TRACKS_TABLE -->
| Khung thời gian / Chặng | Phân đoạn hoặc Beat | Mã & Tên bản nhạc (`BGM-nn` trong kho) | Vai trò kể chuyện | Mức âm khi không VO | Mức giảm khi có VO (dB tương đối) | Chuyển nhạc (`Transition / Reset`) |
| :---: | :---: | :--- | :--- | :---: | :---: | :--- |
| `0:00 - 3:30` | `SEQ-00`..`SEQ-02` (`B01..B06`) | `BGM-23` (*Curious Historical Adventure*, `90s`, lặp nối nhịp sạch) | Mở không gian khám phá thập niên `60`, giữ nhiệt nhẹ cho `H-21`, `UH-34` và bước nhảy tua-bin `UH-1` | `-18 dBFS` (`S01` pickup, `S04`, `S16`, `S19`) | `-10 dB` (xuống `-28 dBFS`) | Giữ xuyên suốt `B01–B06`, giảm nhấn trống ở `B03` bằng EQ cắt trầm nhẹ, fade xuống êm trong `S19` (`3:27–3:30`) |
| `3:30 - 4:50` | `SEQ-03` (`B07..B08`) | `BGM-24` (*Archival Detective Light Wit*, `90s`) | Sắc thái tinh gọn, tò mò cho hình dáng giọt nước `OH-6A` và lưỡi dao `36-inch` của `AH-1G` | `-19 dBFS` (`S22` `1.5s` đầu) | `-9 dB` (xuống `-28 dBFS`) | Vào nhẹ sau nhịp thở `S19`, nhường nhịp xuống tầm trầm từ cuối `S24` (`4:48`) |
| `4:50 - 5:55` | `SEQ-04` (`B09..B10`) | `BGM-25` (*Industrial Weight Calm Tension*, `120s`) | Chiều sâu cơ khí cho `CH-47` cẩu nặng và sự cố kết cấu `CH-46` năm `1967` | `-18 dBFS` (`S25` `1.5s` đầu) | `-10 dB` (xuống `-28 dBFS`) | Vào cùng chuyển động dây cáp `VF-04`; giảm `3 dB` tầng trầm khi chuyển sang `CH-46` (`S28–S29`) |
| `5:55 - 6:35` | `SEQ-04` (`B11`) | `BGM-26` (*Airborne Wonder Horizon*, `75s`) | Đổi sang sắc thái choáng ngợp nhẹ khi nhìn khung bụng rỗng `CH-54 Skycrane` & `CH-53` | `-18 dBFS` (`S30` `1.5s` lặng đầu) | `-10 dB` | Mở rộng mượt ở `S30`, giảm êm ở cuối `S32` (`6:33`) |
| `6:35 - 7:25` | `SEQ-05` (`B12`) | `BGM-10` (*Minimal Piano / Office Night*, `30s`) | Tối giản tối đa cho câu chuyện cứu thương *Dust Off* và lời đáp của Charles Kelly | `-22 dBFS` (`S35` rút về `-inf` cho `2s` lặng) | `-11 dB` (xuống `-33 dBFS`) | Bỏ bộ gõ hoàn toàn; fade sạch về `-inf` ngay sau câu `T52`, giữ nguyên `Room Tone` `2 s` |
| `7:25 - 8:15` | `SEQ-05` (`B13`) | `BGM-26` (*Airborne Wonder Horizon*, `75s`) | Phục hồi mạch phiêu lưu kỹ thuật của thử nghiệm tiếp dầu `HC-130P` + `HH-3E/HH-53` | `-18 dBFS` (`S38`) | `-10 dB` | Vào khẽ từ `S36` (`7:25`), hạ dần trong `S39` (`8:08–8:15`) khi nói về giới hạn cứu hộ |
| `8:15 - 9:38` | `SEQ-06` (`B14..B15`) | `BGM-24` (*Archival Detective Light Wit*, `90s`, lọc thấp ấm) | Chất khám phá hồ sơ lưu trữ bình đẳng cho nút thắt `6.000` trang `VNAF` & đội bay `919` `VPAF` | `-19 dBFS` | `-9 dB` | Chuyển khẽ từ `S40` qua `S45`, bắt đầu crossfade `1.5 s` sang `BGM-11` ở cuối `S45` (`9:38`) |
| `9:38 - 10:40` | `SEQ-06` (`B16..B17`) | `BGM-11` (*Ending / Reflective Resolution*, `30s`, lặp nối kéo dài) | Dư âm trầm ấm khép lại tháng `4/1975`, hồi đáp `4` hình dáng và phủ suốt `Sources -> Native End Screen` | `-17 dBFS` (`10:15–10:37`) | `-10 dB` (`9:40–10:12`) | Vào êm ở `S46`, ngân ổn định qua `S48` & `S49` và **fade out mượt từ `10:37` về `-inf` tại `10:40`** *(không ngắt cụt)* |

### Lớp 3: Âm thanh Môi trường & Room Tone (Ambience / Room Tone Bed)
<!-- REQUIRED: AMBIENCE_TABLE -->
| Khung thời gian | Không gian âm thanh | Mã / Tệp âm thanh nguồn | Mức âm lượng | Vai trò kỹ thuật |
| :---: | :--- | :--- | :---: | :--- |
| `0:00 - 10:40` *(Toàn bộ video)* | Room tone nền phòng thu ấm ổn định | `SFX-25` (`Docs/Resources/Audio/SFX/SFX-25_room-tone-quiet.mp3` — trong kho) | `-38 dBFS` *(RMS)* | Trám khoảng trống giữa các câu đọc và nối liền mạch các điểm chuyển nhạc (`S19`, `S35`, `S39`) để người xem không nghe thấy độ khựng kỹ thuật của "tín hiệu số `0`" |
| `0:00 - 0:09` (`S01–S02`) & `10:02 - 10:15` (`S47`) | Gió thoáng không trung tinh giản *(motif không gian)* | `SFX-52` (`Docs/Resources/Audio/SFX/SFX-52_open-horizon-air-swell.mp3` — trong kho) | `-29 dBFS` *(RMS)* | Tạo lớp gió cao độ loãng rất nhẹ dưới thước phim bầu trời mây xám `VF-01` ở cửa mở và hồi đáp kết *(không mô phỏng tiếng động cơ cơ khí)* |

### Lớp 4: Danh mục Hiệu ứng Âm thanh Điểm xuyết (SFX Cues — Kiểm bằng `check_stock.py`)
<!-- REQUIRED: SFX_TABLE -->
| Thời điểm / Cụm từ neo | Khớp Shot (`Sxx`) | Mã & Tên hiệu ứng (`SFX-nn`) | Tệp nguồn trong kho (`Docs/Resources/Audio/SFX/`) | Chức năng và nguồn gốc |
| :---: | :---: | :--- | :--- | :--- |
| `0:04` (`S02` mở đầu ảnh `VA-01`), `4:21` (`S23` đối sánh) | `S02` | `SFX-51` (*Archival Shutter*) | `SFX-51_archival-shutter-snap.mp3` | Tiếng bấm cơ cực khẽ (`-26 dBFS`) báo hiệu chuyển vào ảnh tư liệu lưu trữ lịch sử |
| `0:30`, `1:24`, `2:40`, `4:21`, `5:42`, `9:30` | `S05, S09, S15, S23, S29, S45` | `SFX-04` (*Tick Card*) | `SFX-04_tick-card.mp3` | Điểm nhịp tinh gọn (`-28 dBFS`) mỗi khi thanh dữ kiện hoặc vạch bản đồ sáng lên theo lời dẫn |
| `1:10`, `3:30`, `6:35`, `8:15`, `9:54` | `S08, S20, S33, S40, S47` | `SFX-48` (*Focus Breath*) & `SFX-05` (*Card Close*) | `SFX-48_focus-breath.mp3`, `SFX-05_card-close.mp3` | Đánh dấu chuyển đoạn mềm giữa các chương lớn mà không dùng hiệu ứng *whoosh* điện ảnh lộ liễu |
| `4:50` (`S25`), `8:44` (`S42`), `9:40` (`S46`) | `S25, S42, S46` | `SFX-12` (*Hit Low* — hãm `-24 dBFS`) | `SFX-12_hit-low.mp3` | Điểm trọng tâm cực êm khi mở chương cẩu nặng `CH-47` và ảnh boong tàu `4/1975` |
| `8:28` (`S41` *~6,000 pages*) | `S41` | `SFX-28` (*Paper Rustle*) | `SFX-28_paper-rustle.mp3` | Tiếng sột soạt trang giấy siêu nhẹ (`-28 dBFS`) đồng bộ đồ họa đống tài liệu chưa dịch của `VNAF` |
| `7:20 - 7:22.5` *(Sau T52 — Kelly)* | `S35` | `Khoảng lặng chiến lược` | `SFX-25_room-tone-quiet.mp3` (`-38 dBFS`) | Cắt sạch `VO` & `BGM-10` tạo độ rơi nhân văn tôn trọng cho lời đáp `"When I have your wounded"` |

### 2b. Danh mục Âm thanh Cần Tạo Mới (`Sounds to Create` — nếu chưa có trong kho)
| Mã dự kiến | Shot (`Sxx`) | Độ dài (giây) | Mô tả / Prompt chi tiết để tạo mới | Trạng thái |
| :---: | :---: | :---: | :--- | :---: |
| `[Không có — 100% dùng kho có sẵn]` | — | — | Toàn bộ `BGM-10, 11, 23..26` và `SFX-04, 05, 12, 25, 28, 48, 51, 52` đều đã có sẵn trên đĩa và vượt kiểm `check_stock.py`. | 🟢 Đủ trong kho |

---

## 3. Chuẩn Kỹ thuật Trộn Âm Xuất bản (Mastering Specifications — `RULE-06-AUDIO-STANDARD`)

<!-- REQUIRED: MASTERING_SPECS_TABLE -->
| Kênh | Kế hoạch và đơn vị | Kiểm tra cần làm | Kết quả đo/nghe nếu có |
| :--- | :--- | :--- | :--- |
| **Giọng đọc (`VO`)** | Mục tiêu `-16.0 LUFS` (integrated trên vùng thoại), peak `≤ −1.5 dBTP`, dynamic range tự nhiên `6–9 LU` | Kiểm nghe `1x` độ rõ, tránh méo/clipping, xác nhận cách phát âm tên địa danh Việt Nam và giọng trích dẫn `B12` | Đo nháp ban đầu trên đoạn moving preview `75 s` ở Tầng 6; đo bản thật `Chuck Miller` tại Tầng 8 |
| **Nhạc nền, Môi trường & SFX** | `BGM`: `-18 dBFS` khi không thoại, duck còn `-28 dBFS` đến `-33 dBFS` khi có thoại (`-9` đến `-11 dB` tương đối); `Room Tone` `SFX-25`: `-38 dBFS`; `SFX` điểm xuyết `-26` đến `-29 dBFS` | Kiểm nhịp chuyển `BGM-23 -> 24 -> 25 -> 26 -> 10 -> 11`, không bật nhạc đột ngột sau `S35`, giữ `fade out` cuối `S49` sạch mượt | Đo trên moving preview `75 s` tại Tầng 6 (`ffmpeg ebur128`) & kiểm nghe toàn tuyến Tầng 8 |
| **Tổng thể xuất bản (YouTube `16:9`)** | **`−14.0 LUFS integrated (±1.0 LUFS)`**, **`≤ −1.0 dBTP`** theo chuẩn nền tảng YouTube & `03_STYLE_GUIDE.md` | Tầng 8 đo toàn file `.mp4` bằng `ffmpeg ebur128`, kiểm bằng tai từ `0:00` đến `10:40` và ghi vào `long/en/08_FINAL_QC.md` | `[Chờ trộn bản hoàn chỉnh Tầng 8; đoạn preview 75 s đo mẫu ở Tầng 6]` |
