# 06b — Bản Thiết kế Âm thanh (Audio Design) — Short "Two Readings, One Report"

- **Video:** Sự kiện Vịnh Bắc Bộ 1964 (`gulf-of-tonkin-1964`)
- **Định dạng:** short (9:16, 73 giây theo lịch của kịch bản)
- **Ngách:** AMN-13 (Where They Stood: Vietnam War)
- **Ngày lập:** 2026-11-19; viết lại cùng ngày để theo dòng **Audio Cue** của [`05_SCRIPT.md`](05_SCRIPT.md) (bản đầu thêm một lớp nhạc nền liên tục mà kịch bản không có)
- **Cổng chất lượng:** `QG-6` (đồng hành cùng [06_VISUAL_STORYBOARD.md](06_VISUAL_STORYBOARD.md))
- **Trạng thái:** 🟢 Owner đã duyệt Tầng 6 (*"Duyệt Tầng 6"*, chat, 2026-11-19); mới là kế hoạch, chưa phối thử

---

## 1. Định hướng

- **Âm thanh đi theo kịch bản:** mỗi beat thực hiện đúng dòng Audio Cue của kịch bản (B01 nhiễu vô tuyến và một nốt dây trầm; B02 biển, gió, một tiếng sonar, teletype; B03 teletype dừng, im lặng, một tiếng đánh; B04 dây trầm dưới giọng, tiếng động cơ xa ở câu cuối; B05 chỉ tiếng phòng và một nốt cello giữ dài ở câu cuối; B06 nhiễu mờ ra, im lặng 1 giây). Không có nhạc nền liên tục.
- **Kỷ luật trung thực ([`02_EVIDENCE_RULES.md` §4.1](../../../../rules/02_EVIDENCE_RULES.md)):** không có tiếng súng, nổ hay tiếng người; không có tư liệu âm thanh thật của đêm 4/8.
- **Khoảng lặng:** 2 giây ở S06 (Owner chọn 2 giây, đổi từ 1 đến 1,5 giây của kịch bản, 2026-11-19) và 1 giây cuối ở S13. Không để mất âm hoàn toàn: giữ nền `SFX-25` ở −38 dB.
- **Âm thanh tự chế, có sẵn trong thư viện** ([D-100](../../../../../../Decisions/D-100_amn13-sound-self-made.md), `Docs/Resources/Audio/`).

## 2. Mức và giọng

- Giọng đọc `−14 LUFS`, True Peak `≤ −1.0 dBFS`; nhạc và nền hạ thêm `−4` đến `−6 dB` khi có giọng. Giọng chưa chọn, chưa tạo ([`05b_VOICE_PRODUCTION.md`](05b_VOICE_PRODUCTION.md)).

## 3. Bản đồ âm theo shot (theo Audio Cue của kịch bản)

| Shot | Beat | Cue của kịch bản | Tệp và mức | Thời lượng shot · thời lượng cần tạo (xem §3b) |
| :---: | :---: | :--- | :--- | :--- |
| S01 | B01 | Nhiễu vô tuyến khẽ; một nốt dây trầm, không dâng | `SFX-17` radio-static −34 dB; một nốt dây ngắn lấy từ `BGM-08` (mở đầu), −26 dB; `SFX-27` teleprinter theo chữ hiện −26 dB | 3 s · static: 8 s (kéo qua S02), string note: 3 s, teleprinter: 4 s |
| S02 | B01 | như trên | như trên (nhiễu khẽ tiếp tục) | 4 s · (tiếp static và teleprinter của S01) |
| S03 | B02 | Biển và gió xa | `SFX-09` night-sea −27 dB (gió: `SFX-24` wind-deck −32 dB) | 7 s · night sea: 7 s (lặp được), wind: 7 s (lặp được) |
| S04 | B02 | Một tiếng sonar, rồi teletype khi cung sóng hiện | `SFX-16` sonar-ping −22 dB một lần; `SFX-27` ngắt quãng −28 dB | 5 s · sonar ping: 2 s (một lần), teleprinter ngắt quãng: 5 s |
| S05 | B03 | (trang 1; giọng đọc) | Nền `SFX-25` −38 dB; không nhạc | 3 s · room tone: 10 s (lặp, dùng cho S05, S06, S11) |
| S06 | B03 | Teletype dừng; im lặng 2 giây (Owner chọn) | Chỉ `SFX-25` −38 dB | 2 s · (room tone, 2 s im lặng) |
| S07 | B03 | Một tiếng đánh kim loại | **Một** tiếng khi vào shot. Chưa có tệp "kim loại" đã nghe: ứng viên `SFX-08` singing-bowl, `SFX-02` chime-spotlight, hoặc `SFX-12` hit-low; chọn bằng tai khi phối thử | 5 s · metal strike: 2 s (một lần, mở đầu shot) |
| S08 | B03 | (thẻ trống) | `SFX-04` tick-card −30 dB khi nhãn hiện | 6 s · tick-card: 0,5 s |
| S09 | B04 | Dây trầm dưới giọng | `BGM-10` office-night −28 dB (có giọng) | 9 s · office-night bed: 13 s (phủ S09 và S10, mờ ra ở cuối S10) |
| S10 | B04 | Tiếng động cơ xa chỉ ở câu cuối | `SFX-26` carrier-engines-far −32 dB, chỉ ở câu "The next day…"; `BGM-10` mờ ra | 4 s · carrier engines far: 4 s (chỉ ở câu cuối) |
| S11 | B05 | Chỉ tiếng phòng | `SFX-25` −36 dB; không nhạc | 9 s · room tone: dùng lại 10 s |
| S12 | B05 | Một nốt cello giữ dài dưới câu cuối | Một nốt giữ dài lấy từ `BGM-11` reflective-end, −26 dB, chỉ ở câu cuối | 10 s · sustained cello note: 6 s (chỉ ở câu cuối) |
| S13 | B06 | Nhiễu mờ ra; im lặng 1 giây | `SFX-17` mờ ra, rồi `SFX-25` −38 dB trong 1 giây cuối | 6 s · static fade-out: 6 s; room tone 1 s im lặng cuối |


### 3b. Danh sách âm thanh cần tạo: prompt và thời lượng (để Owner tạo SFX và BGM)

Cách làm giống bảng "Tiếng động mới cần tạo" của AMN-8 ([`Sound-Design.md`](../../../../../AMN-8_Museum-Object-Stories/Videos/southern-tour-scrolls-2026/Sound-Design.md) §2) và [D-100](../../../../../../Decisions/D-100_amn13-sound-self-made.md): dán nguyên prompt vào ElevenLabs (Sound Effects cho tiếng động, công cụ tạo nhạc cho BGM), đặt đúng số giây ở cột "Giây khi tạo", tạo 2 hoặc 3 bản, chọn bằng tai, đặt tên đúng mã vào `Docs/Resources/Audio/`. **Mọi tệp ở cột "Mã" đã có trong thư viện** ([SFX](../../../../../../Resources/Audio/SFX/README.md), [BGM](../../../../../../Resources/Audio/BGM/README.md), nơi cũng có bảng prompt gốc); chỉ tạo mới nếu muốn thay. Cột "Cần ở shot" là độ dài thực dùng trong Short (kit cắt từ bản dài hơn); mức dB lấy ở §3.

| # | Âm thanh | Mã | Khóa | Giây khi tạo | Cần ở shot | Dùng ở | Prompt (dán nguyên) |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- |
| 1 | Nhiễu vô tuyến | `SFX-17` | `radio_static` | 15, vòng | 8 s | S01 đến S02, mờ ra ở S13 | `Faint shortwave radio static with occasional soft electronic crackle and very quiet intermittent tone bleeps, no voices, no music, loopable` |
| 2 | Máy điện báo | `SFX-27` | `teleprinter` | 4 | 4 s (ngắt quãng, dùng nhiều lần) | S01, S02, S04 | `Old teleprinter machine clattering for a few seconds then a quiet carriage return, office room tone, no voices` |
| 3 | Biển đêm | `SFX-09` | `night_sea` | 20, vòng | 7 s | S03 | `Heavy dark ocean swell at night with small fast boats, low steady engine rumble and wind, water slapping a hull, tense but restrained, loopable, no voices, no music, no explosions` |
| 4 | Gió xa | `SFX-24` | `wind_deck` | 15, vòng | 7 s | S03 | `Steady cold sea wind across an open ship deck at night, low and continuous, no voices, no music, loopable` |
| 5 | Tiếng sonar | `SFX-16` | `sonar_ping` | 2 | 2 s (một lần) | S04 | `Single soft underwater sonar ping with gentle decay, distant, naval ship ambience, no voices` |
| 6 | Nền phòng im lặng | `SFX-25` | `room_tone_quiet` | 15, vòng | 10 s | S05, S06, S11, S13 (1 s cuối) | `Very quiet neutral room tone, almost silence with faint air movement, no voices, no hum, loopable` |
| 7 | Tiếng đánh kim loại | **chưa chọn** (ứng viên `SFX-12` `hit_low`, `SFX-08`, `SFX-02`) | `metal_strike` (mới) | 2 | 2 s (một lần) | S07 | Mới: `One single dark metallic strike like a struck steel plate with a short resonant tail, low and heavy, no music, no reverb wash, no voices` · hoặc ứng viên có sẵn `SFX-12`: `Single deep low sub-bass impact with short natural decay, cinematic documentary punctuation, not an explosion, no debris, no distortion` |
| 8 | Tiếng chạm thẻ | `SFX-04` | `tick` | (có sẵn, prompt gốc chưa ghi) | 0,5 s | S08 | Mới nếu cần tạo lại: `One soft light tap of a paper card on a desk, dry, very short, no voices` |
| 9 | Động cơ xa | `SFX-26` | `carrier_engines_far` | 8 | 4 s (câu cuối) | S10 | `Distant aircraft engines starting up one after another on an aircraft carrier deck, far away across water, no voices, no explosions` |
| 10 | Nốt dây trầm mở đầu | `BGM-08` (lấy 3 s đầu) | `lonely_open` | 30, nối vòng | 3 s | S01 | `A quiet, lonely and restrained cinematic documentary score. Very sparse soft piano notes over a low warm string pad, slow tempo, lots of space between notes, melancholic but not sentimental, no drums, no brass, no choir, no vocals, no melody that dominates, loopable` |
| 11 | Nền "phòng làm việc đêm" | `BGM-10` | `office_night` | 30, nối vòng | 13 s (phủ S09, S10, mờ ra) | S09 đến S10, dưới giọng | `A very quiet ambient underscore for a government office at night. Barely audible low pulse and soft sustained pad, no melody, no drums, no vocals, slow and neutral, loopable` |
| 12 | Nốt cello kết | `BGM-11` (có thêm take2, take3) | `reflective_end` | 30, nối vòng | 6 s (câu cuối) | S12 | `A reflective, unresolved documentary ending score. Soft solo piano and warm cello, slow, gentle, open-ended, no final resolution, no drums, no brass, no vocals, subtle and neutral, not patriotic` |
| 13 | **Tùy chọn, chưa có trong kịch bản:** nhạc nền chạy suốt | mã mới, ví dụ `BGM-16` (hoặc dùng sẵn `BGM-02` đến `BGM-05`, bản nối vòng 75 s) | `quiet_bed` | 80 | 73 s, −28 dB dưới giọng | cả Short | `A quiet, restrained cinematic documentary underscore for a quiet intelligence mystery. A very low sustained string pad with a faint slow pulse and an occasional single soft piano note, lots of space, tense but neutral, no drums, no brass, no choir, no vocals, no melody that dominates, not heroic, loopable` |

**BGM ở đâu?** Theo Audio Cue của kịch bản, Short này **không có nhạc nền liên tục**: nhạc chỉ xuất hiện ở ba chỗ ngắn (mục 10, 11, 12; nguồn `BGM-08`, `BGM-10`, `BGM-11`, mỗi tệp 30 giây, đã có trong `Docs/Resources/Audio/BGM/`). Mục 13 là phương án nếu Owner muốn một lớp nhạc nền suốt 73 giây: **chưa duyệt**, vì thêm nó là đổi Audio Cue đã duyệt ở Tầng 5; Owner nghe thử rồi quyết, hoặc dùng bản có sẵn `BGM-02` đến `BGM-05`.

## 4. Kiểm tra trước cổng QG-6
- [x] Mọi beat thực hiện đúng dòng Audio Cue của kịch bản; không thêm lớp nhạc nền liên tục.
- [x] Không có tiếng súng, nổ hay tiếng người; chỉ điện báo, teletype, nhiễu, biển đêm, im lặng.
- [x] Mọi tệp nêu có trong `Docs/Resources/Audio/` (BGM mỗi tệp 30 giây; chỉ lấy một nốt ngắn ở S01 và S12, và `BGM-10` phủ S09 đến S10 trong 13 giây).
- [x] Có nền ở các khoảng lặng (`SFX-25`).
- [ ] Chưa phối thử và chưa nghe: mức dB là mức theo kế hoạch của bản dài; tiếng đánh kim loại ở S07 chưa chọn.
- [x] Owner xem Tầng 6: duyệt ngày 2026-11-19.
