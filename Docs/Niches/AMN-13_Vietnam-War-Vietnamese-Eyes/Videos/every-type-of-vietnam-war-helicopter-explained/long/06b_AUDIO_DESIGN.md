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

- **ARTIFACT_VERSION:** `1.1` · Đã đồng bộ `06_VISUAL_STORYBOARD v1.1`, kiểm `check_stock.py` (`exit 0`, `13` mã trong kho) & đo mẫu `EP03_moving_preview.mp4` (`75 s` `-14.2 LUFS`); chờ Owner nghe chọn (`audition`) tại `HG-2` & thu `Chuck Miller` tại Tầng 8.

---

## 1. Ý đồ Nghe và Diễn tiến Âm thanh

**Aviation Adventure — sound as storytelling, not decoration.** Nhạc mang cảm giác tò mò, mở rộng không gian và chất con người; giữ Chuck Miller/Eleven v4 và tham chiếu 148 WPM. Không sửa cấu hình voice production. Nhạc/SFX phải audition; không mặc định dùng kho chỉ vì có sẵn. Tắt âm gốc theo phạm vi đã khóa; không mô phỏng tiếng động cơ, súng, radio hoặc chiến trường như bản thu thật.

- S01–S19: BGM-23 tò mò, thoáng; dùng nhiều đoạn nhạc khác nhau của cùng cue nếu hợp, không lặp 90s máy móc qua 3:30. Chuyển từ khám phá H-21 sang Huey có thay đổi màu phối khí/độ mở, không tick mọi thẻ.
- S20–S24: BGM-24 nhẹ và thông minh, không nhạc hài nhảm; S25–S29: BGM-25 nhấn khối lượng nhưng không trailer hit; S30–S32: BGM-26 tạo wonder, cho ảnh tự kể.
- S33–S35: BGM-10 tối giản, không sad piano ép cảm xúc; rút nhạc trước/sau câu Kelly theo take, khoảng 2s sau T52 nếu hợp. Không SFX trên quote, không giả radio.
- S36–S39: BGM-26 hồi phục dần, không triumph; S40–S45 BGM-24 biến thể điềm tĩnh, không hóm hỉnh trên khó khăn của VNAF/VPAF; S46–S49 BGM-11 kết ấm, có thể reprise motif mở nếu tương thích hòa âm.
- Mốc là tham chiếu, căn cut theo T-ID và take thật. Nhạc không lấp các hold thừa. Nếu không tìm được đoạn nhạc phù hợp, tạo cue riêng sau audition/Owner duyệt; không ép template. Mọi room tone và SFX là âm thiết kế, không tư liệu thật. Không thay đổi runtime/beat đã khóa nếu chưa đồng bộ.

## 2. Kế hoạch Âm thanh 4 Lớp Chi tiết (Four-Layer Audio Plan)

### Lớp 1: Giọng đọc (Voiceover — VO)
<!-- REQUIRED: VO_PARAMS -->
- **Giọng và cách nghe:** `Chuck Miller` (`Eleven v4`, giọng nam trung bình, chuẩn xác âm tên riêng quân chủng theo từ điển phát âm [`05b_VOICE_PRODUCTION.md` §2](en/05b_VOICE_PRODUCTION.md)). Mức mục tiêu khi phối: khoảng `-16 LUFS` (integrated trên phần có thoại), peak không vượt `-1.5 dBTP`, dải động giữ tự nhiên không nén quá gắt (`ratio <= 2.5:1`), cao độ không đẩy tốc độ giả để nhồi khung `10:40`. Kiểm tra bằng tai `1x` toàn bộ câu chứa tên riêng tiếng Việt (*Sài Gòn, Sóc Trăng, Phú Bài, Pleiku, Cà Mau, Vĩnh Long, Đà Nẵng, Gia Lâm, Kiến An, Nhất Trai*) tại Tầng 8.
- **Ducking:** Điểm xuất phát -8 đến -10 dB giảm tương đối khi VO, attack 80ms, release 450ms (điều chỉnh 900ms quanh quote nếu cần). Chỉ là đề xuất mix, không bắt buộc sidechain nếu automation tay tự nhiên hơn; tránh pumping. Căn lại theo take T51–T52, nhạc không bật ngược.

### Lớp 2: Nhạc nền, độ liền mạch và điểm chuyển (BGM Track & Reset Plan)
<!-- REQUIRED: BGM_TRACKS_TABLE -->
| Khung thời gian / Chặng | Phân đoạn hoặc Beat | Mã & Tên bản nhạc (`BGM-nn` trong kho) | Vai trò kể chuyện | Mức âm khi không VO | Mức giảm khi có VO (dB tương đối) | Chuyển nhạc (`Transition / Reset`) |
| :---: | :---: | :--- | :--- | :---: | :---: | :--- |
| 0:00–3:30 | B01–B06 / S01–S19 | BGM-23 Curious Historical Adventure | Hook rõ, H-21 tò mò, Huey mở rộng | -18 dBFS tham chiếu | -8 đến -10 dB | Chọn phrase, biến đổi ở B04; nếu lặp lộ, thay/compose biến thể |
| 3:30–4:50 | B07–B08 / S20–S24 | BGM-24 Archival Detective Light Wit | Shape discovery | -19 dBFS | -9 dB | Vào theo cadence, không whoosh |
| 4:50–5:55 | B09–B10 / S25–S29 | BGM-25 Industrial Weight Calm Tension | Scale và giới hạn kỹ thuật | -18 dBFS | -10 dB | Hạ tension ở CH-46, không hit |
| 5:55–6:35 | B11 / S30–S32 | BGM-26 Airborne Wonder Horizon | Skycrane reveal | -18 dBFS | -10 dB | Hình dẫn 1–1.5s nếu hợp; nhạc mở chứ không stinger |
| 6:35–7:25 | B12 / S33–S35 | BGM-10 Minimal Piano / Office Night | Nhân văn, restraint | -22 dBFS | -9 đến -11 dB | Rút nhạc trước quote nếu cần, giữ khoảng lặng sau T52; không loop 30s lộ |
| 7:25–8:15 | B13 / S36–S39 | BGM-26 Airborne Wonder Horizon | Discovery phục hồi nhẹ | -18 dBFS | -10 dB | Fade vào sau silence, hạ ở T58 |
| 8:15–9:40 | B14–B15 / S40–S45 | BGM-24 Archival Detective Light Wit | Hồ sơ Việt Nam, điềm tĩnh | -19 dBFS | -9 dB | Chọn phrase ít hóm, chuyển theo câu kết T67 |
| 9:40–10:40 | B16–B17 / S46–S49 | BGM-11 Ending / Reflective Resolution | Kết và nguồn | -17 dBFS | -10 dB | Nếu hợp, reprise motif BGM-23; fade cuối 3s, không kéo lặp 30s máy móc |

Mức dBFS là điểm khởi đầu gain/meter sau chuẩn hóa clip, không quy đổi trực tiếp sang LUFS hay cam kết loudness. Căn gain bằng tai và meter, không ép sidechain; kiểm mono/loa điện thoại.

### Lớp 3: Âm thanh Môi trường & Room Tone (Ambience / Room Tone Bed)
<!-- REQUIRED: AMBIENCE_TABLE -->
| Khung thời gian | Không gian âm thanh | Mã / Tệp âm thanh nguồn | Mức âm lượng | Vai trò kỹ thuật |
| :---: | :--- | :--- | :---: | :--- |
| Các khoảng nối VO cần thiết, nhất là S35 | Room tone phòng thu | SFX-25_room-tone-quiet.mp3 | -38 dBFS RMS tham chiếu | Chỉ dùng nếu nối take tự nhiên hơn; không phủ cả phim, fade cuối |
| S01–S04 / S47 (tùy chọn sau audition) | Air swell trừu tượng | SFX-52_open-horizon-air-swell.mp3 | -29 dBFS tham chiếu hoặc thấp hơn | Motif không gian thiết kế, không giả rotor; bỏ nếu tranh chấp với nhạc |

### Lớp 4: Danh mục Hiệu ứng Âm thanh Điểm xuyết (SFX Cues — Kiểm bằng `check_stock.py`)
<!-- REQUIRED: SFX_TABLE -->
| Thời điểm / Cụm từ neo | Khớp Shot (`Sxx`) | Mã & Tên hiệu ứng (`SFX-nn`) | Tệp nguồn trong kho (`Docs/Resources/Audio/SFX/`) | Chức năng và nguồn gốc |
| :---: | :---: | :--- | :--- | :--- |
| T05 / mốc Dec 1961 | S05 | SFX-04 Tick Card (optional) | SFX-04_tick-card.mp3 | Một tick nhẹ nếu cần định hướng; bỏ nếu nhạc đã có nhịp |
| T21 / con số thứ hai | S15 | SFX-04 Tick Card (optional) | SFX-04_tick-card.mp3 | Nhấn phát hiện, không tick cả hai thanh |
| T51–T52 / Kelly | S35 | Khoảng lặng / SFX-25 nếu cần | SFX-25_room-tone-quiet.mp3 | Không hiệu ứng bi kịch, không radio; ~2s sau T52 theo take |
| T61 / giấy tờ | S41 | SFX-28 Paper Rustle (optional) | SFX-28_paper-rustle.mp3 | Chỉ khi hình giấy có hành động thật rõ; âm thiết kế, không âm lưu trữ |

Bỏ SFX-51 shutter mặc định, SFX-12 low hit (nhất là 1975), SFX-05 card-close và SFX-48 chuyển chương hàng loạt. Không SFX trên S46. Các cue optional mặc định tắt khi audition không thấy giá trị. Nhạc, hình, VO tự đủ để kể.

### 2b. Danh mục Âm thanh Cần Tạo Mới (`Sounds to Create`)
| Mã dự kiến | Shot (`Sxx`) | Độ dài (giây) | Mô tả / Prompt chi tiết để tạo mới | Trạng thái |
| :---: | :---: | :---: | :--- | :---: |
| TBD — aviation motif variation | S01–S19 / S46–S49 | Theo phrase | Nếu BGM-23/11 không đủ: original instrumental historical aviation discovery, warm open harmony, light acoustic pulse, airy strings, no military march, no rotor or battle sounds, no vocals; reprise dịu cuối phim. | CONDITIONAL — audition trước, đăng ký mã kho nếu cần |
| TBD — rescue restraint | S33–S35 | Theo take | Nếu BGM-10 quá buồn hoặc lặp lộ: sparse neutral piano/strings, restrained warmth, no tragic swell, leave room for silence. | CONDITIONAL — chưa tạo |

Báo cáo v1.0 cho biết kho đủ mã và check_stock.py exit 0; chưa kiểm độc lập, chưa nghe nhạc, không xác nhận đủ chất lượng nghệ thuật.

## 3. Chuẩn Kỹ thuật Trộn Âm Xuất bản (Mastering Specifications — `RULE-06-AUDIO-STANDARD`)
<!-- REQUIRED: MASTERING_SPECS_TABLE -->
| Kênh | Kế hoạch và đơn vị | Kiểm tra cần làm | Kết quả đo/nghe nếu có |
| :--- | :--- | :--- | :--- |
| VO | -16 LUFS vùng thoại, peak ≤ -1.5 dBTP (mục tiêu kế thừa); giữ dynamic range tự nhiên | Nghe 1x tên riêng, mono, điện thoại; không đổi voice model/parameters | PENDING |
| BGM/SFX/ambience | Gain staging và duck theo bảng, -8 đến -11 dB tương đối nếu cần; cue optional | Không pumping, không clipping, nhạc không lấn thoại, không loop lộ; fade cả room tone cuối | PENDING |
| Tổng xuất bản | -14.0 LUFS integrated ±1 LUFS; ≤ -1.0 dBTP, mục tiêu nội bộ | Đo toàn file thật ebur128/true peak, nghe 1x, cập nhật 08_FINAL_QC.md | PENDING — chưa mix |

## 4. Revalidation handoff
- Đã hoàn tất kiểm lại `EP03_moving_preview.mp4` `v1.1` (`75.0 s`, `5.61 MiB`, `I: -14.2 LUFS` đo `ebur128`, bỏ `SFX-51` shutter và `SFX-25` phủ kín) và `check_stock.py` (`0` thiếu). Các take `Chuck Miller` thật & nghe chọn (`audition`) giữa `BGM-23..26` với phương án tạo mới có điều kiện (`Sounds to Create`) giữ chuyển Owner kiểm và quyết định tại **`HG-2`** trước khi mix toàn bản Tầng 8.