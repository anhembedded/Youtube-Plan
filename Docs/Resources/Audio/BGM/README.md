# Thư viện Nhạc nền Dùng chung Cấp Dự án (`BGM-01` trở đi)

| Trường | Giá trị |
| :--- | :--- |
| Phiên bản | 1.9 (2026-11-23): thêm `BGM-22` (`240,04 s`, Mean `-18,0 dB`, piano + dàn dây bi tráng điện ảnh chạy liền từ `0:00` cho Tập 2 AMN-13) · 1.8 (2026-11-23): thêm `BGM-21a` (`240,04 s`) & `BGM-21b` (`60,03 s`) do owner tạo riêng cho Tập 2 AMN-13 (`the-fence-around-the-village`) · 1.7 (2026-11-22): thêm `BGM-19` (3 bản take 1, take 2, take 3 do owner tạo cho AMN-13 video Ấp Chiến Lược, thay thế BGM-08) · 1.6 (2026-11-18): thêm `BGM-14` (đã chọn cho phần chiêm ngưỡng của video dài cuộn Nam tuần) và `BGM-15`, nhạc 4 phút do owner tạo · 1.5 (2026-11-16): thêm `BGM-12`, `BGM-13` (nhạc kết thúc vấn vương, kết không trọn, do owner tạo, D-100) · 1.4 (2026-11-15): thêm `BGM-08` đến `BGM-11` cho AMN-13 (owner tạo theo prompt ở Storyboard-0.3 mục 5.2, D-100) · 1.3 (2026-11-11): Lưu và lập chỉ mục thêm 2 bản Ancient Kingdom Soundtrack `BGM-06`, `BGM-07` (tứ tấu dây & sáo gỗ) · 1.2: `BGM-02..05` · 1.1: `BGM-01` |
| Trạng thái | **Thử nghiệm (Trial / Experimental)** — Đánh giá trên Video 06 trước khi mở rộng kênh (`D-065`); AMN-8 dùng nhạc nền ở mọi video từ [D-117](../../../Decisions/D-117_amn8-southern-tour-background-music-required.md) |
| Thư mục lưu file | `Docs/Resources/Audio/BGM/` |
| Tích hợp dựng | `vidkit` (khóa `music` của `project.json`, mức nhạc theo `pack.json`) |
| Chuẩn kỹ thuật | 48 kHz stereo MP3 · Âm lượng mix: `-18 dB` đến `-26 dB`, mặc định `-18 dB` cho mọi kênh ([D-135](../../../Decisions/D-135_all-channels-music-and-sfx-standard-levels.md); trước đó `-22 dB`, [D-132](../../../Decisions/D-132_amn8-background-music-louder.md)) (dưới giọng đọc `-14 LUFS`) |

## 1. Bảng Đăng ký Nhạc nền Chính thức

| ID | Tên file & Quy ước | Phong cách / Nhạc cụ | Thời lượng | Âm lượng mix | Trạng thái & Prompt |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`BGM-01`** | `BGM-01_minimal-museum-drone.mp3` | Minimalist museum ambient, warm analog pad drone, zero percussion | 14.6 s gốc (bản loop: 75 s `BGM-01_minimal-museum-drone_75s.mp3`) | `-28 dB` đến `-30 dB` | **Sẵn sàng** · Prompt: *"Minimalist museum exhibition ambient soundscape. Ultra-soft, warm continuous analog pad drone with gentle harmonic resonance..."* |
| **`BGM-02`** | `BGM-02_piano-cello-history-take1.mp3` | BBC History style: Soft piano, warm acoustic cello, slow emotional strings (Take 1) | 26.4 s gốc (bản loop: 75 s `BGM-02_piano-cello-history-take1_75s.mp3`) | `-28 dB` | **Sẵn sàng** · Prompt: *"An elegant and introspective documentary score. Soft acoustic piano playing slow, thoughtful notes, joined by a warm, rich solo cello and gentle background string ensemble..."* |
| **`BGM-03`** | `BGM-03_piano-cello-history-take2.mp3` | BBC History style: Soft piano, warm acoustic cello, slow emotional strings (Take 2) | 26.4 s gốc (bản loop: 75 s `BGM-03_piano-cello-history-take2_75s.mp3`) | `-28 dB` | **Sẵn sàng** · Cùng prompt với `BGM-02`, biến thể 2 |
| **`BGM-04`** | `BGM-04_piano-cello-history-take3.mp3` | BBC History style: Soft piano, warm acoustic cello, slow emotional strings (Take 3) | 26.4 s gốc (bản loop: 75 s `BGM-04_piano-cello-history-take3_75s.mp3`) | `-28 dB` | **Sẵn sàng** · Cùng prompt với `BGM-02`, biến thể 3 |
| **`BGM-05`** | `BGM-05_piano-cello-history-take4.mp3` | BBC History style: Soft piano, warm acoustic cello, slow emotional strings (Take 4) | 26.4 s gốc (bản loop: 75 s `BGM-05_piano-cello-history-take4_75s.mp3`) | `-28 dB` | **Sẵn sàng** · Cùng prompt với `BGM-02`, biến thể 4 |
| **`BGM-06`** | `BGM-06_ancient-temple-sunset-take1.mp3` | Ancient Kingdom: Tứ tấu dây ấm, sáo gỗ mộc, acoustic plucking hoàng hôn đền đài (Take 1) | 26.4 s gốc (bản loop: 75 s `BGM-06_ancient-temple-sunset-take1_75s.mp3`) | `-28 dB` | **Sẵn sàng** · Prompt: *"A lyrical, serene historical film soundtrack. Evoking the quiet beauty of an ancient stone temple at sunset. Warm string quartet playing a slow emotional theme, subtle wooden acoustic flute..."* |
| **`BGM-07`** | `BGM-07_ancient-temple-sunset-take2.mp3` | Ancient Kingdom: Tứ tấu dây ấm, sáo gỗ mộc, acoustic plucking hoàng hôn đền đài (Take 2) | 26.4 s gốc (bản loop: 75 s `BGM-07_ancient-temple-sunset-take2_75s.mp3`) | `-28 dB` | **Sẵn sàng** · Cùng prompt với `BGM-06`, biến thể 2 |
| **`BGM-08`** | `BGM-08_lonely-open.mp3` | Mở, trầm, đơn độc (cue mở của AMN-13: SC-1, SC-5 đoạn Sông Gianh); không trống, không lời | 30 s gốc, nối vòng | `-28 dB` | **Sẵn sàng (chưa nghe chọn)** · Prompt: bảng "Prompt tạo BGM-08 đến BGM-11" cuối README này |
| **`BGM-09`** | `BGM-09_tense-build.mp3` | Căng, dâng dần, không trống (cue căng: SC-2); không trống, không lời | 30 s gốc, nối vòng | `-28 dB` | **Sẵn sàng (chưa nghe chọn)** · Prompt: bảng "Prompt tạo BGM-08 đến BGM-11" cuối README này |
| **`BGM-10`** | `BGM-10_office-night.mp3` | Phòng làm việc đêm, nhịp thưa (cue Washington: SC-4 cuối); không trống, không lời | 30 s gốc, nối vòng | `-28 dB` | **Sẵn sàng (chưa nghe chọn)** · Prompt: bảng "Prompt tạo BGM-08 đến BGM-11" cuối README này |
| **`BGM-11`** | `BGM-11_reflective-end.mp3` | Hồi tưởng, kết mở (cue kết: SC-6); không trống, không lời | 30 s gốc, nối vòng | `-28 dB` | **Sẵn sàng (chưa nghe chọn)** · Prompt: bảng "Prompt tạo BGM-08 đến BGM-11" cuối README này · có thêm `_take2`, `_take3` (tên gốc `BGM-11-music`, `BGM-11-music-2`: owner xác nhận là bản của cue nào) |
| **`BGM-12`** | `BGM-12_unresolved-afterimage.mp3` | Nhạc kết thúc: vấn vương, lịch sử, hợp âm treo không giải quyết; không trống, không lời | 30,0 s | `-28 dB` | **Sẵn sàng (chưa nghe chọn)** · AMN-8 cue kết (thẻ kết, Short cuộn Nam tuần); prompt ở [Sound-Design mục 5](../../../Niches/AMN-8_Museum-Object-Stories/Videos/southern-tour-scrolls-2026/Sound-Design.md) |
| **`BGM-13`** | `BGM-13_unanswered-archive.mp3` | Nhạc kết thúc: bản thay thế của `BGM-12`, tiếng to hơn (đỉnh −5 dB) | 30,0 s | `-28 dB` | **Sẵn sàng (chưa nghe chọn)** · cùng prompt, bản khác |
| **`BGM-14`** | `BGM-14_wistful-lanterns.mp3` | Nhạc phần chiêm ngưỡng cuối video dài: piano, cello và dây, hoài niệm, không lời (owner tạo, Wistful Lanterns) | 240,0 s | `-16,5 dB` trung bình tệp (kit tự đo) | **Đã chọn** cho `SC-34` của `southern-tour-scrolls-2026` ([11_GALLERY_MUSIC_BRIEF.md](../../../Niches/AMN-8_Museum-Object-Stories/Videos/southern-tour-scrolls-2026/11_GALLERY_MUSIC_BRIEF.md)) |
| **`BGM-15`** | `BGM-15_quiet-gratitude.mp3` | Bản thứ hai của cùng bộ: nhẹ và biết ơn, không lời (owner tạo, Quiet Gratitude) | 240,0 s | `-14,1 dB` trung bình tệp (kit tự đo) | **Sẵn sàng (chưa dùng)**: dự phòng cho `SC-34` hoặc cho video dài khác |
| **`BGM-19`** | `BGM-19_solemn-rural-tension_take1.mp3`<br>`BGM-19_solemn-rural-tension_take2.mp3`<br>`BGM-19_solemn-rural-tension_take3.mp3` | Nhạc tài liệu lịch sử trang nghiêm, u hoài: double bass & cello drone sâu thẳm, sáo gỗ mộc u tịch, piano ấm rải thưa, căng thẳng ngấm ngầm, không trống, không lời, 60 BPM | 120,0 s (2 phút) | `-24 dB` đến `-28 dB` dưới VO | **Sẵn sàng (chờ nghe chọn khi dựng)** · Tạo mới thay thế `BGM-08` cho video Ấp Chiến Lược (AMN-13). Prompt: mục 3 bảng dưới |
| **`BGM-20`** | `BGM-20_lacquer-queen-contemplative_take1.mp3` | Nhạc bảo tàng trầm lắng, trang nghiêm: solo cello ấm, piano rải nhẹ thưa, string pad nền dịu, không trống, không lời, 60 BPM | 120,03 s (Mean `-18,5 dB`) | `-6 dB` dưới VO (`music_below_db: 6` theo yêu cầu Owner 2026-11-22) | **Đã tạo & chọn** cho `queen-trinh-thi-ngoc-truc-2026` (`VP-015_vi`). Prompt tại `short/06b_AUDIO_DESIGN.md §4` |
| **`BGM-21a`** | `BGM-21a_investigative-rural-pulse.mp3` | Tài liệu điều tra tiết tấu nhẹ từ `0:00`: cello pizzicato có nhịp, acoustic guitar arpeggio ấm trên nền dây trầm, không trống, không lời, 68 BPM | 240,04 s (Mean `-19,0 dB`) | `-6 dB` dưới giường nhạc (`below_db: 6`) | **Đã chọn** cho Tập 2 AMN-13 (`the-fence-around-the-village`, `SC-1`–`SC-17`) |
| **`BGM-21b`** | `BGM-21b_reflective-return-end.mp3` | Kết mở lắng đọng cho hồi hương 1964: solo cello ấm & piano thưa hợp âm treo, không trống, không lời, 60 BPM | 60,03 s (Mean `-24,2 dB`) | `-6 dB` dưới giường nhạc (`below_db: 6`) | **Chờ dùng** (đã thay bởi `BGM-22` ở Tập 2 AMN-13) |
| **`BGM-22`** | `BGM-22_solemn-cinema-strings.mp3` | Nhạc tài liệu chiến tranh điện ảnh, trầm buồn sâu lắng: piano trầm ấm & dàn dây ngân dài sâu lắng, không trống, không pizzicato, không lời | 240,04 s (Mean `-18,0 dB`) | `-6 dB` dưới giường nhạc (`below_db: 6`) | **Đã chọn** cho Tập 2 AMN-13 (`the-fence-around-the-village`, chạy 1 mạch liên tục `0:00` → thẻ nguồn `414 s`) |

## 2. Tiêu chuẩn Kỹ thuật Mix Nhạc nền (BGM Standard)

1. **Tôn trọng Nguyên tắc Voice-First (`CH-8`, `CH-11`):** Giọng đọc AI (`-14 LUFS`) là tâm điểm. Nhạc nền không bao giờ được tranh chấp dải tần giọng nói (300 Hz – 3.500 Hz).
2. **Không tiết tấu mạnh (No intrusive beats):** Không dùng trống dồn dập, kick, snare EDM hay nhịp gõ phân tán sự tập trung.
3. **Cắt tần số (EQ):** Low-cut dưới 50 Hz (tránh đục sub-bass), dìm nhẹ 1–2 dB ở dải 1 kHz – 2.5 kHz.
4. **Âm lượng tự động hạ khi kết thúc (Fade-out):** Fade out nhẹ từ giây thứ 50 để nhường trọn sự chú ý cho câu kết và Thẻ bảo tàng (`SC-8`).

## Prompt tạo BGM-08 đến BGM-11 (AMN-13)
**Cách tạo (theo [D-100](../../../Decisions/D-100_amn13-sound-self-made.md)):** dán nguyên prompt vào công cụ (ElevenLabs Sound Effects cho tiếng động, công cụ tạo nhạc cho BGM), đặt đúng số giây, tạo 2 hoặc 3 bản, chọn bằng tai bản sạch, không cường điệu, không có tiếng người; đặt tên đúng mã, bỏ vào thư mục này; tạo một lần, dùng lại cho mọi video của ngách. Prompt dưới đây chuyển từ Storyboard 0.3 của video Vịnh Bắc Bộ (đã xóa 2026-11-19, còn trong git). Tiêu chí chọn nhạc: không lời; không trống dồn, không kèn, không hợp xướng, không giai điệu dân tộc; không nghe như hành khúc hay bi tráng; nối vòng được; nghe qua tai nghe và loa điện thoại.

| Mã | Cue | Dùng ở | Prompt (dán nguyên vào công cụ tạo nhạc) | Ghi chú chọn |
|---|---|---|---|---|
| `BGM-08` | **Mở, trầm, đơn độc** (thay hoặc cùng `BGM-02`) | SC-1, SC-5 đoạn Sông Gianh | `A quiet, lonely and restrained cinematic documentary score. Very sparse soft piano notes over a low warm string pad, slow tempo, lots of space between notes, melancholic but not sentimental, no drums, no brass, no choir, no vocals, no melody that dominates, loopable` | Chậm, ít nốt, không giai điệu rõ |
| `BGM-09` | **Căng, dâng dần, không trống** | SC-2 (trận ngày 2/8) | `A dark, tense minimalist cinematic score. Low sustained strings and a deep drone that slowly builds over a minute to one restrained peak, then falls away, occasional single low piano note, no drums, no percussion hits, no brass, no choir, no vocals, no heroic or triumphant feeling, loopable` | Dâng chậm, có đỉnh một lần |
| `BGM-10` | **Phòng làm việc đêm, nhịp thưa** | SC-4 cuối cảnh (từ "Cuộc tranh cãi ... sẽ còn kéo dài") | `A very quiet ambient underscore for a government office at night. Barely audible low pulse and soft sustained pad, no melody, no drums, no vocals, slow and neutral, loopable` | Rất nhỏ, gần như nền |
| `BGM-11` | **Hồi tưởng, kết** (thay hoặc cùng `BGM-03`) | SC-6 | `A reflective, unresolved documentary ending score. Soft solo piano and warm cello, slow, gentle, open-ended, no final resolution, no drums, no brass, no vocals, subtle and neutral, not patriotic` | Không "giải quyết" hẳn, kết mở |

## 3. Prompt và Chi tiết BGM-19 (AMN-13 · Video Ấp Chiến Lược)

**Bối cảnh tạo:** Nhằm thay thế `BGM-08` (đã dùng cho nhiều video trước đó) bằng một bản nhạc nền mang sắc thái tài liệu lịch sử sâu sắc, giàu cảm xúc, trầm mặc và phản ánh được không gian nông thôn miền Nam đầu thập niên 1960. Do Owner trực tiếp sinh bằng AI ngày 2026-11-22.

**Prompt gốc (dán nguyên văn vào công cụ tạo nhạc):**
> `solemn historical documentary soundtrack, deep resonant double bass and cello drone, haunting wooden flute, sparse warm piano, atmospheric tension, reflective grief, introspective cinematic orchestral, peaceful yet tense, 60 bpm, instrumental only, organic acoustic textures`

**Phân tích nhạc học & đặc trưng âm thanh theo prompt:**
- **Nhạc cụ & âm sắc hữu cơ (Organic acoustic textures):** Dải trầm dầy dặn từ double bass và cello drone tạo nền tảng vững chãi và áp lực ngấm ngầm (atmospheric tension); tiếng sáo gỗ mộc (wooden flute) u hoài, cô độc, đậm chất thôn dã; các nốt dương cầm ấm (sparse warm piano) rải chậm, thưa thớt tạo không gian lắng đọng và chiêm nghiệm (reflective grief / introspective).
- **Tiết tấu & Nhịp độ:** 60 BPM (nhịp tim lúc tĩnh lặng), không trống (percussion-free), hoàn toàn không lời thoại (instrumental only), tránh mọi cảm giác bi tráng hay kịch tính thái quá.

**Đặc điểm 3 bản Take (đều dài 120,03 s, MP3 44.1 kHz stereo):**

| Bản / File | Mức âm thanh thực tế | Đặc tính biểu cảm | Khuyến nghị sử dụng trong video |
| :--- | :--- | :--- | :--- |
| **Take 1**<br>`BGM-19_solemn-rural-tension_take1.mp3` | Mean: `−17.2 dB`<br>Max: `−0.8 dB` | Dày dặn, độ hiện diện cao, bè cello drone và các nốt piano rõ nét, giai điệu có tính dẫn dắt hơn. | Thích hợp cho đoạn mở đầu hồ sơ chính sách (B05–B06) hoặc đoạn chuyển tiếp có sức nặng kịch tính lịch sử. |
| **Take 2**<br>`BGM-19_solemn-rural-tension_take2.mp3` | Mean: `−25.0 dB`<br>Max: `−8.3 dB` | Rất tĩnh và thoáng, nhiều khoảng lặng giữa tiếng sáo và nốt piano, bè bass drone chìm sâu dưới nền. | **Khuyến nghị số 1 cho Underscore:** Tuyệt đối không đè lời dẫn voice-over, tạo không gian căng thẳng ngấm ngầm khi phân tích mô hình ấp. |
| **Take 3**<br>`BGM-19_solemn-rural-tension_take3.mp3` | Mean: `−21.6 dB`<br>Max: `−4.3 dB` | Cân bằng giữa âm nền và giai điệu u tịch của tiếng sáo gỗ, giàu tính chiêm nghiệm và mất mát. | Thích hợp cho đoạn phân tích kết quả hoặc làm nhạc nền dự phòng nếu muốn có giai điệu sáo gỗ rõ hơn. |

