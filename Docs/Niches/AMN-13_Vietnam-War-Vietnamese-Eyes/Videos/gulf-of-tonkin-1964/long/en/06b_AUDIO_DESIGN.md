# 06b — Bản Thiết kế Âm thanh (Audio Design) — Bản dài tiếng Anh (`long/en`)

- **Video:** Sự kiện Vịnh Bắc Bộ 1964 — Hai ngày, một đêm, hai cách nhớ (`gulf-of-tonkin-1964`)
- **Định dạng:** long (16:9, 12:45 theo kịch bản, 77 shot của [`06_VISUAL_STORYBOARD.md`](06_VISUAL_STORYBOARD.md))
- **Ngách:** AMN-13 (Where They Stood: Vietnam War)
- **Trục nội dung ([D-142](../../../../../../Decisions/D-142_amn13-two-content-axes-military-and-human-stories.md)):** Trục 1 — Military History & Operations
- **Ngày lập:** 2026-11-20 (viết lại theo Audio Cue của `05_SCRIPT.md` và mã trong kho thật; thay bản 42 shot theo kịch bản VI)
- **Cổng chất lượng:** `QG-6`
- **Trạng thái:** 🟡 Bản 4, chờ Owner xem Tầng 6; mới là kế hoạch, chưa phối thử, chưa nghe

---

## 1. Định hướng

- **Âm thanh đi theo Audio Cue của kịch bản** ([`05_SCRIPT.md`](05_SCRIPT.md)), nhưng mã `SFX-nn` và `BGM-nn` của kịch bản không khớp kho nên §3a đối chiếu từng cue sang mã kho thật. Nhạc nền theo blueprint Module 5: dàn dây trầm và piano thưa, không kèn, không trống.
- **Kỷ luật trung thực ([`02_EVIDENCE_RULES.md` §4.1](../../../../rules/02_EVIDENCE_RULES.md), [`03_DIRECTOR_BLUEPRINT.md`](../03_DIRECTOR_BLUEPRINT.md) Module 5):** chỉ có ba cụm tiếng hỏa lực có ghi chép (ba phát cảnh cáo của Maddox, tiếng xả khí nén phóng lôi, một tiếng rốc-két nổ gần tàu ở Sông Gianh). Đêm 4/8 không có tiếng nổ trúng đích và không có tiếng hô; chỉ có biển, gió, giông xa, radar, sonar, và bắn xa thưa (xem §4 mục 3 của storyboard).
- **Khoảng lặng:** bốn chỗ (§3c). Không để mất âm hoàn toàn: giữ nền `SFX-25` ở −38 dB.
- **Âm thanh tự chế, có sẵn trong kho** ([D-100](../../../../../../Decisions/D-100_amn13-sound-self-made.md)); catalogue và prompt gốc nằm ở [`Docs/Resources/Audio/SFX/README.md`](../../../../../../Resources/Audio/SFX/README.md) và [`BGM/README.md`](../../../../../../Resources/Audio/BGM/README.md), không chép lại ở đây.

## 2. Mức và giọng

- Giọng đọc `−14 LUFS`, True Peak `≤ −1.0 dBFS`; nhạc và nền hạ thêm `−4` đến `−6 dB` khi có giọng. Giọng chưa chọn, chưa tạo ([`05b_VOICE_PRODUCTION.md`](05b_VOICE_PRODUCTION.md)).
- Nhạc theo sáu phân đoạn: Seq 1 (B01 đến B04) `BGM-08`; Seq 2 (B05 đến B10) `BGM-09` dâng chậm tới đỉnh ở B08 rồi hạ; Seq 3 và Seq 4 (B11 đến B19) `BGM-10`; Seq 5 (B20 đến B24) `BGM-09` thấp ở B20, `BGM-08` ở B21 đến B22, tắt ở B23 và B24; Seq 6 (B25 đến B27) `BGM-11`, mờ dần 4 giây về 0 ở cuối.

## 3. Bản đồ âm theo shot

| Shot | Beat | Cửa sổ | Tệp và mức |
| :---: | :---: | :---: | :--- |

| S01 | B01 | 0:00 - 0:12 | BGM-08 −20 dB (−26 có giọng) · SFX-09 −27 dB nền biển · SFX-30 một tiếng khi dateline hiện |
| S02 | B01 | 0:12 - 0:25 | BGM-08 −26 dB · SFX-09 −27 dB · SFX-20 bow-spray −24 dB một lần lúc cắt vào |
| S03 | B02 | 0:25 - 0:33 | BGM-08 −26 dB · SFX-21 hull-creak −30 dB |
| S04 | B02 | 0:33 - 0:42 | BGM-08 −26 dB · SFX-30 một tiếng khi nhãn hiện |
| S05 | B02 | 0:42 - 0:50 | BGM-08 −26 dB · SFX-30 key-tap theo từng cụm chữ |
| S06 | B03 | 0:50 - 0:59 | BGM-08 −26 dB · SFX-30 một tiếng khi nhãn hiện |
| S07 | B03 | 0:59 - 1:07 | BGM-08 −26 dB · SFX-10 river-harbor −28 dB |
| S08 | B03 | 1:07 - 1:15 | BGM-08 −26 dB · SFX-10 −30 dB mờ dần · SFX-09 −30 dB vào lại ở cuối |
| S09 | B04 | 1:15 - 1:24 | BGM-08 −26 dB · SFX-30 key-tap mỗi dòng |
| S10 | B04 | 1:24 - 1:33 | BGM-08 cắt dứt khoát khi vào shot · SFX-11 radar-hum −30 dB · SFX-09 −32 dB |
| S11 | B04 | 1:33 - 1:45 | BGM tắt hẳn · SFX-09 −32 dB · SFX-25 room-tone −38 dB trong 1.0 s lặng |
| S12 | B05 | 1:45 - 1:54 | BGM-09 −18 dB (−24 có giọng) vào từ im lặng, dâng chậm · SFX-22 boat-fast-pass −26 dB |
| S13 | B05 | 1:54 - 2:05 | BGM-09 −24 dB · SFX-13 gun-far −26 dB ba lần cách nhau, đúng ba thẻ |
| S14 | B05 | 2:05 - 2:15 | BGM-09 −24 dB dâng · SFX-22 −26 dB |
| S15 | B06 | 2:15 - 2:25 | BGM-09 −24 dB · SFX-23 torpedo-launch −24 dB một lần · SFX-22 −26 dB |
| S16 | B06 | 2:25 - 2:37 | BGM-09 −24 dB · SFX-14 plane-pass −28 dB |
| S17 | B06 | 2:37 - 2:45 | BGM-09 ngắt dứt khoát · SFX-25 −38 dB trong 1.0 s lặng |
| S18 | B07 | 2:45 - 2:55 | BGM-09 −24 dB · SFX-23 −24 dB một lần |
| S19 | B07 | 2:55 - 3:06 | BGM-09 −24 dB dâng · SFX-22 −26 dB |
| S20 | B07 | 3:06 - 3:15 | BGM-09 −24 dB · SFX-12 hit-low −22 dB một lần khi thẻ hiện (dấu nhấn, không phải tiếng nổ) |
| S21 | B08 | 3:15 - 3:24 | BGM-09 −24 dB · SFX-22 −26 dB |
| S22 | B08 | 3:24 - 3:35 | BGM-09 −24 dB · SFX-23 −24 dB lúc thẻ hai (tiếng quăng xuống nước) |
| S23 | B08 | 3:35 - 3:45 | BGM-09 −24 dB đỉnh · SFX-22 −26 dB · SFX-23 −24 dB ở quả cuối |
| S24 | B09 | 3:45 - 3:53 | BGM-09 −26 dB hạ dần · SFX-30 một tiếng |
| S25 | B09 | 3:53 - 4:02 | BGM-09 hạ dần · SFX-30 mỗi cột |
| S26 | B09 | 4:02 - 4:10 | BGM tắt hẳn · SFX-25 −38 dB trong 1.0 s lặng |
| S27 | B10 | 4:10 - 4:20 | BGM-10 −22 dB rất khẽ vào ở cuối · SFX-03 sea-waves −28 dB |
| S28 | B10 | 4:20 - 4:30 | BGM-10 −22 dB · SFX-03 mờ dần · SFX-15 night-storm −34 dB vào khẽ |
| S29 | B11 | 4:30 - 4:40 | BGM-10 −22 dB (−28 có giọng) · SFX-15 −30 dB |
| S30 | B11 | 4:40 - 4:49 | BGM-10 −28 dB · SFX-24 wind-deck −32 dB · SFX-15 −30 dB |
| S31 | B11 | 4:49 - 5:00 | BGM-10 −28 dB · SFX-15 −30 dB · SFX-30 một tiếng |
| S32 | B12 | 5:00 - 5:11 | BGM-10 −28 dB · SFX-11 radar-hum −30 dB |
| S33 | B12 | 5:11 - 5:20 | BGM-10 −28 dB · SFX-11 −30 dB (ping quét mỗi 3 s) |
| S34 | B12 | 5:20 - 5:30 | BGM-10 −30 dB · SFX-16 sonar-ping −30 dB, ba tiếng thưa |
| S35 | B13 | 5:30 - 5:41 | BGM-10 −30 dB · SFX-15 −30 dB · SFX-13 gun-far −30 dB thưa, chỉ tiếng bắn xa, không tiếng đạn trúng |
| S36 | B13 | 5:41 - 5:53 | BGM-10 −30 dB · SFX-13 −30 dB · SFX-16 −30 dB một tiếng |
| S37 | B13 | 5:53 - 6:05 | BGM-10 −30 dB hạ · SFX-15 −32 dB · SFX-16 −32 dB một tiếng cuối |
| S38 | B14 | 6:05 - 6:15 | BGM-10 −28 dB · SFX-11 −32 dB · SFX-27 teleprinter −26 dB vào cuối shot |
| S39 | B14 | 6:15 - 6:26 | BGM-10 −30 dB · SFX-27 −26 dB đúng lúc chữ hiện |
| S40 | B14 | 6:26 - 6:35 | BGM-10 −28 dB hạ dần · SFX-28 paper-rustle −26 dB |
| S41 | B15 | 6:35 - 6:47 | BGM-10 −28 dB · SFX-18 room-murmur −30 dB · SFX-32 clock-tick-slow −32 dB vào dần |
| S42 | B15 | 6:47 - 7:00 | BGM-10 −28 dB · SFX-32 −32 dB đều nhịp · SFX-30 mỗi mốc |
| S43 | B16 | 7:00 - 7:14 | BGM-10 −30 dB · SFX-17 radio-static −30 dB vào dần |
| S44 | B16 | 7:14 - 7:30 | BGM-10 −30 dB · SFX-17 −30 dB · SFX-27 teleprinter −26 dB |
| S45 | B17 | 7:30 - 7:42 | BGM-10 −30 dB · SFX-17 −30 dB · SFX-27 −28 dB ngắt quãng |
| S46 | B17 | 7:42 - 7:53 | BGM-10 −30 dB · SFX-17 −32 dB |
| S47 | B17 | 7:53 - 8:05 | BGM-10 −30 dB · SFX-27 −26 dB rồi ngắt |
| S48 | B18 | 8:05 - 8:11 | BGM-10 hạ · SFX-27 teleprinter đột ngột dừng ở chữ đầu · một tiếng kim loại (xem §3b) |
| S49 | B18 | 8:11 - 8:17 | BGM tắt · SFX-25 −38 dB · SFX-12 hit-low −22 dB một lần khi chữ sáng |
| S50 | B18 | 8:17 - 8:24 | BGM tắt · SFX-25 −38 dB · SFX-28 paper-rustle −26 dB rất khẽ |
| S51 | B18 | 8:24 - 8:30 | BGM-10 −32 dB vào lại khẽ · SFX-25 −38 dB |
| S52 | B19 | 8:30 - 8:37 | BGM-10 −30 dB · SFX-25 −38 dB · SFX-30 một tiếng |
| S53 | B19 | 8:37 - 8:45 | BGM-10 −32 dB · SFX-25 −38 dB |
| S54 | B20 | 8:45 - 8:53 | BGM-09 −26 dB vào lại · SFX-18 room-murmur −30 dB · SFX-31 film-projector −32 dB |
| S55 | B20 | 8:53 - 9:01 | BGM-09 −26 dB · SFX-31 −32 dB · SFX-18 −32 dB |
| S56 | B20 | 9:01 - 9:08 | BGM-09 −26 dB · SFX-14 plane-pass −28 dB |
| S57 | B20 | 9:08 - 9:15 | BGM-09 −26 dB · SFX-26 carrier-engines-far −30 dB |
| S58 | B21 | 9:15 - 9:24 | BGM-08 −26 dB vào lại · SFX-10 river-harbor −28 dB · SFX-14 −30 dB |
| S59 | B21 | 9:24 - 9:35 | BGM-08 −28 dB · SFX-19 blast-far −24 dB một lần (một tiếng rốc-két gần mạn theo lời kể) · SFX-10 −28 dB |
| S60 | B21 | 9:35 - 9:45 | BGM-08 −28 dB · SFX-30 một tiếng |
| S61 | B22 | 9:45 - 9:56 | BGM-08 −28 dB · SFX-14 plane-pass −30 dB rất xa |
| S62 | B22 | 9:56 - 10:05 | BGM-08 −28 dB · SFX-30 một tiếng |
| S63 | B22 | 10:05 - 10:15 | BGM-08 −28 dB · SFX-30 mỗi cột |
| S64 | B23 | 10:15 - 10:23 | BGM tắt (nhạc rút ra) · SFX-28 paper-rustle −26 dB |
| S65 | B23 | 10:23 - 10:32 | BGM tắt · SFX-25 −38 dB · SFX-30 một tiếng |
| S66 | B23 | 10:32 - 10:40 | BGM tắt · SFX-29 pen-scratch −28 dB |
| S67 | B24 | 10:40 - 10:50 | BGM tắt · SFX-24 wind-deck −34 dB · SFX-25 −38 dB |
| S68 | B24 | 10:50 - 11:00 | BGM tắt · SFX-24 −34 dB · SFX-25 −38 dB trong 1.5 s lặng |
| S69 | B25 | 11:00 - 11:12 | BGM-11 −20 dB (−26 có giọng) vào chậm · SFX-25 −38 dB |
| S70 | B25 | 11:12 - 11:23 | BGM-11 −26 dB · SFX-25 −38 dB |
| S71 | B25 | 11:23 - 11:35 | BGM-11 −26 dB · SFX-25 −38 dB |
| S72 | B26 | 11:35 - 11:47 | BGM-11 −26 dB · SFX-25 −38 dB |
| S73 | B26 | 11:47 - 11:58 | BGM-11 −26 dB |
| S74 | B26 | 11:58 - 12:10 | BGM-11 −26 dB · SFX-03 sea-waves −32 dB vào khẽ |
| S75 | B27 | 12:10 - 12:22 | BGM-11 −26 dB · SFX-03 −28 dB |
| S76 | B27 | 12:22 - 12:34 | BGM-11 −26 dB · SFX-03 −28 dB |
| S77 | B27 | 12:34 - 12:45 | BGM-11 fade 4.0 s về 0 · SFX-03 −28 dB mờ dần |

### 3a. Đối chiếu Audio Cue của kịch bản sang mã trong kho

| Beat | Cue trong kịch bản (mã kịch bản) | Mã dùng ở đây | Ghi chú |
| :---: | :--- | :--- | :--- |
| B01 | sóng đập mạn tàu `SFX-09`; gió biển `SFX-10`; dây trầm `BGM-02` | `SFX-09`; `SFX-24` wind-deck; `BGM-08` | `SFX-10` trong kho là cửa sông, không phải gió |
| B02 | động cơ diesel `SFX-14` | `SFX-22` boat-fast-pass, `SFX-09` | `SFX-14` trong kho là `plane_pass` |
| B03 | sông chạm bến `SFX-03` | `SFX-10` river-harbor | `SFX-03` trong kho là sóng biển |
| B04 | bíp radar `SFX-11`; nhạc ngắt | `SFX-11` radar-hum; `BGM-08` ngắt | |
| B05 | động cơ `SFX-12`; pháo 5 inch `SFX-21` | `SFX-22`; `SFX-13` gun-far ba tiếng | `SFX-12` kho là `hit_low`; `SFX-21` kho là `hull_creak` |
| B06 | máy bay bổ nhào `SFX-16`; pháo 20 mm `SFX-22`; lặng | `SFX-14` plane-pass; không có tiếng bắn 20 mm | tiếng bắn máy bay không thuộc ba cụm hỏa lực có ghi chép |
| B07 | va đập kim loại; dây dồn | `SFX-12` hit-low một lần; `BGM-09` | dấu nhấn, không phải tiếng nổ |
| B08 | xả khí nén `SFX-23`; xoáy nước `SFX-12` | `SFX-23`; `SFX-22` | |
| B09 | cello một nốt; lặng | `BGM-09` hạ rồi tắt; `SFX-25` | |
| B10 | sóng ban ngày `SFX-03`; âm trầm báo điềm | `SFX-03`; `BGM-10`, `SFX-15` | |
| B11 | sấm xa `SFX-17`; gió `SFX-10` | `SFX-15` night-storm; `SFX-24` wind-deck | `SFX-17` kho là nhiễu vô tuyến |
| B12 | sonar `SFX-15`; nhiễu VHF `SFX-13` | `SFX-16` sonar-ping; `SFX-17` radio-static; `SFX-11` | |
| B13 | pháo liên tục `SFX-24`; vỏ đạn rơi; không tiếng trúng đích | `SFX-13` thưa −30 dB; bỏ vỏ đạn | Owner chọn 2026-11-21: `SFX-13` thưa |
| B14 | teletype `SFX-08`; dây hạ | `SFX-27` teleprinter; `SFX-28` | `SFX-08` kho là bát hát |
| B15 | xì xào phòng họp `SFX-18`; đồng hồ | `SFX-18`; `SFX-32` clock-tick-slow | |
| B16 | Morse `SFX-07`; dây điều tra `BGM-03` | `SFX-17`, `SFX-27`; `BGM-10` | |
| B17 | nhiễu sóng ngắn; Morse chậm | `SFX-17`; `SFX-27` ngắt quãng | |
| B18 | teletype dừng; tiếng chuông kim loại | `SFX-27` dừng đột ngột; **tiếng kim loại mới** (§3b); `SFX-12` ở S49 | chưa có tiếng đã nghe |
| B19 | cello giữ dài; tiếng phòng vang | `BGM-10` hạ; `SFX-25` | |
| B20 | máy bay phản lực `SFX-16`; bộ gõ | `SFX-26` carrier-engines-far; `BGM-09` thấp, không trống | blueprint cấm trống |
| B21 | rốc-két nổ `SFX-25`; nước bắn | `SFX-19` blast-far một lần | `SFX-25` kho là nền lặng |
| B22 | pháo cao xạ; còi báo động | bỏ; `SFX-14` rất xa | không có tiếng ghi chép |
| B23 | búa chủ tọa `SFX-04`; nhạc tắt | bỏ búa; `SFX-28`, `SFX-29` | búa không được ghi chép; `SFX-04` kho là `tick_card` |
| B24 | lặng hoàn toàn | `SFX-25` và `SFX-24` rất khẽ | không để mất âm hoàn toàn |
| B25 | piano và cello `BGM-04` | `BGM-11` | |
| B26 | chuông nhà thờ `SFX-06` | bỏ | chuông không được ghi chép; `SFX-06` kho là gốm |
| B27 | sóng êm `SFX-09`; piano tắt dần | `SFX-03` sea-waves; `BGM-11` mờ 4 giây | |

### 3b. Âm thanh cần tạo mới (cho Owner)

| # | Âm thanh | Mã | Khóa | Giây khi tạo | Cần ở shot | Prompt (dán nguyên) |
| :---: | :--- | :--- | :--- | :---: | :---: | :--- |
| 1 | Một tiếng đánh kim loại cho khoảnh khắc đối chiếu | chưa gán (ứng viên `SFX-12` hit-low, `SFX-08`, `SFX-02`; chọn bằng tai khi phối thử) | `metal_strike` (mới) | 2 | 2 s, một lần, mở đầu S48 | `One single dark metallic strike like a struck steel plate with a short resonant tail, low and heavy, no music, no reverb wash, no voices` |

Mọi mã khác ở §3 đã có trong `Docs/Resources/Audio/`; chỉ tạo mới nếu muốn thay.

### 3c. Bản đồ định thời Khoảng lặng (4 điểm, `QG6-CRIT-5`)

| Điểm | Shot | Mốc thời gian | Lời dẫn trước khoảng lặng | Nhạc và giọng | Âm duy trì | Thời lượng |
| :---: | :---: | :---: | :--- | :--- | :--- | :---: |
| 1 | S11 | 1:44 - 1:45 | `...concluded had never happened.` | tắt hẳn | `SFX-09` −32 dB, `SFX-25` −38 dB | 1.0 s |
| 2 | S17 | 2:44 - 2:45 | `Two men died, and the vessel was left drifting.` | tắt hẳn | `SFX-25` −38 dB | 1.0 s |
| 3 | S26 | 4:09 - 4:10 | `...while a surviving veteran recalled two.` | tắt hẳn | `SFX-25` −38 dB | 1.0 s |
| 4 | S68 | 10:58 - 11:00 | `...a blank check for war` (B24) | tắt hẳn | `SFX-24` −34 dB, `SFX-25` −38 dB | 1.5 s |

Lặng nào cũng có nền phòng nên không phải dead air; không có chỗ nào lặng hoàn toàn mà không có nền.

## 4. Kiểm tra trước cổng QG-6

- [x] Bốn lớp âm: giọng đọc, nhạc nền (ba bản `BGM-08` đến `BGM-11` theo Seq), nền môi trường (`SFX-09`, `SFX-10`, `SFX-11`, `SFX-15`, `SFX-24`, `SFX-25`, `SFX-18`), hiệu ứng điểm nhấn.
- [x] Đêm 4/8 không có tiếng nổ trúng đích hay tiếng hô; bắn xa thưa ở B13 chờ Owner chọn.
- [x] Mọi mã nêu có trong kho (`check_stock.py` thoát 0); cue không có tiếng ghi chép bị bỏ, không thay bằng tiếng khác.
- [x] Bốn khoảng lặng, mỗi chỗ có nền `SFX-25`.
- [ ] Chưa phối thử và chưa nghe: mức dB là mức theo kế hoạch; tiếng đánh kim loại ở S48 chưa chọn.
