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

- **ARTIFACT_VERSION:** `1.3` · Đồng bộ `long/06_VISUAL_STORYBOARD v1.8` & `long/en/05 + 05b v1.2` (`1,044` từ ≈ `423.2 s` @ `148 WPM`; giữ nguyên `Chuck Miller / Eleven v4`, tách Audition C `[chuckles]` riêng ở `05b §5b`); đã **nghe chọn (`audition`) trực tiếp toàn bộ 6 tệp `BGM-23, 24, 25, 26, 10, 11`**, **loại `SFX-28` khỏi `S41`**, điều chỉnh `B14–B15` khỏi `BGM-24`, và khóa **Natural Runtime** theo voice take thật (giữ nguyên 100% cấu hình `Chuck Miller / Eleven v4` ở `05b v1.2`). Trình preview rủi ro cao kèm nhạc phối thật tại **`HG-2`**.

---

## 1. Ý đồ Nghe và Diễn tiến Âm thanh

**Aviation Adventure — sound as storytelling, not decoration.** Nhạc mang cảm giác tò mò, mở rộng không gian và chất con người; giữ Chuck Miller/Eleven v4 và tham chiếu 148 WPM. Không sửa cấu hình voice production. Nhạc/SFX phải audition; không mặc định dùng kho chỉ vì có sẵn. Tắt âm gốc theo phạm vi đã khóa; không mô phỏng tiếng động cơ, súng, radio hoặc chiến trường như bản thu thật.

- S01–S19: `BGM-23` (`90.0s`, marimba/pizzicato tò mò + dây thoáng ở `~18s`) **đạt audition**; vì chương dài hơn `90s`, tách phrase/reset nhịp giữa `B03` và `B04` thay vì lặp máy móc qua `~3 phút`. Không tick mọi thẻ.
- S20–S24: `BGM-24` (`90.0s`, staccato detective nhẹ) **đạt audition riêng cho `B07–B08`** (`Loach`/`Cobra`); S25–S29: `BGM-25` (`120.0s`, nhịp trầm cơ khí + piano rải, `0` hit trailer) **đạt audition** cho `CH-47`/`CH-46`; S30–S32: `BGM-26` (`75.0s`, dây bay bổng) **đạt audition** cho `Skycrane`.
- S33–S35: `BGM-10` (`30.0s`) là drone trầm tối giản dài đúng `30s` — dùng nhỏ (`-22 dBFS`) ở `S33–S34` rồi **rút tắt hoàn toàn trước `S35`** để lời trích Kelly (`T51–T52`) đứng trong khoảng lặng sạch (`SFX-25` chỉ dùng nếu nối take cần thiết); không loop `30s`, không SFX, không giả radio. Đề xuất thêm lựa chọn cue piano tiết chế (`§2b`) nếu Owner muốn ấm hơn drone `BGM-10`.
- S36–S39: `BGM-26` hồi phục nhẹ ở `-21 dBFS` sau khoảng lặng Kelly rồi hạ dần ở `T58` để tránh cảm giác chiến thắng đột ngột; S40–S45 (`B14–B15`): qua audition, **`BGM-24` mang nét hóm hỉnh quá rõ nên không phù hợp hồ sơ `VNAF`/`919th`** — thay bằng đoạn mở tối giản trầm tĩnh của `BGM-25` (`0:00–0:45`, `-21 dBFS` không cao trào) hoặc cue trung lập mới (`§2b`) chờ Owner chọn từ bản preview; S46–S49: `BGM-11` (`take3`, `30.04s`, piano + dây ấm dịu) **đạt audition**, căn gọn tự nhiên theo voice take và phần kết thực tế.
- **Natural Runtime (Không ép đủ `10:40`):** Toàn bộ mốc thời gian (`0:00–10:40`) là trần tham khảo tiền kỳ. Tại Tầng 8, dựng phim căn sát **voice take thực tế** của `Chuck Miller`; tuyệt đối **không** kéo dài ảnh tĩnh, lặp nhạc hay thêm SFX/khoảng lặng đuôi chỉ để ép đủ `10:40`. Nếu kho không đạt sau kiểm nghe Owner, tạo cue mới có điều kiện ở `§2b`. Giữ nguyên 100% cấu hình `Chuck Miller / Eleven v4` (`05b v1.2`, `423.2 s` VO ước tính; Audition C `[chuckles]` tách riêng tại `05b §5b`).

## 2. Kế hoạch Âm thanh 4 Lớp Chi tiết (Four-Layer Audio Plan)

### Lớp 1: Giọng đọc (Voiceover — VO)
<!-- REQUIRED: VO_PARAMS -->
- **Giọng và cách nghe:** `Chuck Miller` (`Eleven v4`, giọng nam trung bình, chuẩn xác âm tên riêng quân chủng theo từ điển phát âm [`05b_VOICE_PRODUCTION.md` §2](en/05b_VOICE_PRODUCTION.md)). Mức mục tiêu khi phối: khoảng `-16 LUFS` (integrated trên phần có thoại), peak không vượt `-1.5 dBTP`, dải động giữ tự nhiên không nén quá gắt (`ratio <= 2.5:1`), cao độ không đẩy tốc độ giả để nhồi khung `10:40`. Kiểm tra bằng tai `1x` toàn bộ câu chứa tên riêng tiếng Việt (*Sài Gòn, Sóc Trăng, Phú Bài, Pleiku, Cà Mau, Vĩnh Long, Đà Nẵng, Gia Lâm, Kiến An, Nhất Trai*) tại Tầng 8.
- **Ducking:** Điểm xuất phát -8 đến -10 dB giảm tương đối khi VO, attack 80ms, release 450ms (điều chỉnh 900ms quanh quote nếu cần). Chỉ là đề xuất mix, không bắt buộc sidechain nếu automation tay tự nhiên hơn; tránh pumping. Căn lại theo take T51–T52, nhạc không bật ngược.

### Lớp 2: Nhạc nền, độ liền mạch và điểm chuyển (BGM Track & Reset Plan)
<!-- REQUIRED: BGM_TRACKS_TABLE -->
| Khung tham khảo *(căn theo take thật)* | Phân đoạn hoặc Beat | Mã & Tên bản nhạc (`BGM-nn` trong kho) | Vai trò kể chuyện & Kết quả Audition | Mức âm khi không VO | Mức giảm khi có VO (dB tương đối) | Chuyển nhạc (`Transition / Reset`) |
| :---: | :---: | :--- | :--- | :---: | :---: | :--- |
| Chặng 1 (`B01–B06`) | B01–B06 / S01–S19 | BGM-23 Curious Historical Adventure (`90.0s`) | **Đạt audition** (tò mò, thoáng; ngắt/reset giữa B03–B04 tránh lặp cơ khí) | -18 dBFS tham chiếu | -8 đến -10 dB | Chọn phrase, biến đổi ở B04; không lặp 90s lộ |
| Chặng 2 (`B07–B08`) | B07–B08 / S20–S24 | BGM-24 Archival Detective Light Wit (`90.0s`) | **Đạt audition riêng cho Loach/Cobra** (hình dáng linh hoạt) | -19 dBFS | -9 dB | Vào theo cadence, thoát dứt ở cuối B08 |
| Chặng 3 (`B09–B10`) | B09–B10 / S25–S29 | BGM-25 Industrial Weight Calm Tension (`120.0s`) | **Đạt audition** (trầm cơ khí, `0` hit trailer) | -18 dBFS | -10 dB | Hạ tension ở CH-46, không hit |
| Chặng 4 (`B11`) | B11 / S30–S32 | BGM-26 Airborne Wonder Horizon (`75.0s`) | **Đạt audition** (mở rộng không gian Skycrane/CH-53) | -18 dBFS | -10 dB | Nhạc mở vừa phải, rút xuống ở chuyển sang Dust Off |
| Chặng 5 (`B12`) | B12 / S33–S35 | BGM-10 Minimal Piano / Office Night (`30.0s`) | **Chỉ dùng nhẹ dưới `S33–S34`** (drone tối giản); **rút tắt hoàn toàn trước `S35`** | -22 dBFS | -9 đến -11 dB | Tắt dứt vào khoảng lặng sạch cho Kelly `T51–T52`; `0` loop |
| Chặng 6 (`B13`) | B13 / S36–S39 | BGM-26 Airborne Wonder Horizon (`75.0s`) | **Đạt có kiểm soát** (khống chế mức để không quá euphoric sau `S35`) | -21 dBFS | -10 dB | Fade vào thật êm sau silence, hạ ở T58 |
| Chặng 7 (`B14–B15`) | B14–B15 / S40–S45 | BGM-25 (`0:00–0:45` trầm tĩnh) hoặc Cue mới `§2b` *(thay `BGM-24`)* | **`BGM-24` bị loại tại đây sau audition** (quá nảy/hóm); `BGM-25` mở trầm kín đáo | -21 dBFS | -10 dB | Giữ trầm điềm tĩnh qua `VNAF` & `919th Mi-4/Mi-6`, thoát ở `T67` |
| Chặng 8 (`B16–B17`) | B16–B17 / S46–S49 | BGM-11 Ending / Reflective Resolution (`take3`, `30.04s`) | **Đạt audition** (`take3` piano + dây ấm tự nhiên); khớp độ dài kết tự nhiên | -18 dBFS | -10 dB | Vào từ `S46/S47`, fade cuối tự nhiên, **không kéo đuôi cho đủ `10:40`** |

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

*(Đã **xóa bỏ hoàn toàn `SFX-28 Paper Rustle` tại `S41`**: bố cục Subject-First trình bày trực tiếp số liệu `~6,000` trên nền ảnh RVNAF, không còn hành động lật giấy tờ.)*

Bỏ SFX-51 shutter mặc định, SFX-12 low hit (nhất là 1975), SFX-05 card-close, SFX-28 (S41) và SFX-48 chuyển chương hàng loạt. Không SFX trên S46. Các cue optional mặc định tắt khi audition không thấy giá trị. Nhạc, hình, VO tự đủ để kể.

### 2b. Danh mục Âm thanh Cần Tạo Mới (`Sounds to Create`)
| Mã dự kiến | Shot (`Sxx`) | Độ dài (giây) | Mô tả / Prompt chi tiết để tạo mới | Trạng thái |
| :---: | :---: | :---: | :--- | :---: |
| TBD — aviation motif variation | S01–S19 / S46–S49 | Theo phrase | Nếu BGM-23/11 không đủ: original instrumental historical aviation discovery, warm open harmony, light acoustic pulse, airy strings, no military march, no rotor or battle sounds, no vocals; reprise dịu cuối phim. | CONDITIONAL — audition trước, đăng ký mã kho nếu cần |
| TBD — rescue restraint | S33–S35 | Theo take | Nếu Owner muốn cue piano/dây ấm thay cho drone `BGM-10` trước khoảng lặng Kelly: sparse neutral piano/strings, restrained warmth, no tragic swell, leave room for silence. | CONDITIONAL — ưu tiên trình Owner nghe `BGM-10 -> silence` trước |
| TBD — vietnamese aviation neutral | S40–S45 | Theo take | Nếu `BGM-25` mở còn nặng và Owner muốn cue riêng cho VNAF/919th thay `BGM-24`: sober neutral documentary pulse, warm muted woodwinds and subtle plucked acoustic, dignified curiosity, zero playful quirk, no battle sound. | CONDITIONAL — thay thế `BGM-24` đã bị loại ở `B14–B15` |

Báo cáo gốc đã bổ sung **audition trực tiếp 6/6 tệp BGM** và loại `SFX-28`; xác nhận `check_stock.py` vẫn `exit 0`.

## 3. Chuẩn Kỹ thuật Trộn Âm Xuất bản (Mastering Specifications — `RULE-06-AUDIO-STANDARD`)
<!-- REQUIRED: MASTERING_SPECS_TABLE -->
| Kênh | Kế hoạch và đơn vị | Kiểm tra cần làm | Kết quả đo/nghe nếu có |
| :--- | :--- | :--- | :--- |
| VO | -16 LUFS vùng thoại, peak ≤ -1.5 dBTP (mục tiêu kế thừa); giữ dynamic range tự nhiên | Nghe 1x tên riêng, mono, điện thoại; không đổi voice model/parameters | PENDING |
| BGM/SFX/ambience | Gain staging và duck theo bảng, -8 đến -11 dB tương đối nếu cần; cue optional | Không pumping, không clipping, nhạc không lấn thoại, không loop lộ; fade cả room tone cuối | PENDING |
| Tổng xuất bản | -14.0 LUFS integrated ±1 LUFS; ≤ -1.0 dBTP, mục tiêu nội bộ | Đo toàn file thật ebur128/true peak, nghe 1x, cập nhật 08_FINAL_QC.md | PENDING — chưa mix |

## 4. Revalidation handoff
- Đã hoàn tất kiểm nghe trực tiếp 6 bản `BGM`, loại bỏ `SFX-28` tại `S41`, xuất [`EP03_high_risk_polish_preview.mp4`](preview/EP03_high_risk_polish_preview.mp4) và làm mới [`EP03_moving_preview.mp4`](preview/EP03_moving_preview.mp4) theo **Natural Runtime** (trình bày đúng tiến trình `BGM-24 -> BGM-26 -> BGM-10 vào khoảng lặng S35 -> BGM-26 -> BGM-25 điềm tĩnh tại S40-S45 -> BGM-11 take3`). Tại `HG-2`, trình Owner nghe kiểm thực tế trước khi sinh take `Chuck Miller` ở Tầng 8 (`10:40` chỉ là trần tham khảo, thời lượng cuối khớp hoàn toàn theo take thật).