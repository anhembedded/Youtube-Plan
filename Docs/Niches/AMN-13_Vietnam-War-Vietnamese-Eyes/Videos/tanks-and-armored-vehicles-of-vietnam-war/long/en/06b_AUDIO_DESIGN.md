# 06b — Thiết kế Âm thanh (Audio Design & 4-Layer Mix — Bản dài 16:9)

<!-- SCHEMA: AUDIO_DESIGN_V3 -->
<!-- REQUIRED: AUDIO_OVERVIEW, AUDIO_SPECIFICATION_TABLE -->
- **Video:** The Tanks and Armored Vehicles of the Vietnam War (`tanks-and-armored-vehicles-of-vietnam-war`)
- **Định dạng:** Bản dài `16:9` (`1920×1080`, `30 fps`, **`468.50 s` / `7:48.50`** · Dự án `vidkit`: [`produce/VP-042_en/`](../../produce/VP-042_en/))
- **Chuẩn tham chiếu:** [`03_STYLE_GUIDE.md` §3.2 & §4.1](../../../../rules/03_STYLE_GUIDE.md#32-chuẩn-kỹ-thuật-âm-thanh--nhịp-nhạckhoảng-lặng-workflow-0608-v3), [`Docs/Resources/Audio/BGM/README.md`](../../../../../../Resources/Audio/BGM/README.md), [`Docs/Resources/Audio/SFX/README.md`](../../../../../../Resources/Audio/SFX/README.md)
- **Độ dài VO thực đo:** **`384.08 s` (`6:24.08`)** (`70/70` tệp `T01..T70`, ElevenLabs `Chuck Miller · eleven_v4`, `0` lỗi giải mã, `max_zcr <= 0.4559`) + **`84.42 s`** khoảng thở tự nhiên, chuyển tông trung tính, `Selected Sources` (`11.00 s`) & `End Screen` (`15.00 s`).
- **Ngày lập:** 2026-12-15
- **Trạng thái:** 🟢 Pass (QG-6 · Dùng `100%` kho `BGM / SFX` sẵn có — `0` chi phí tạo nhạc/SFX mới)

---

## 1. Kiến trúc Hòa âm 4 Lớp (`4-Layer Mix`) & Kỷ luật Âm thanh

| Lớp âm thanh | Tài nguyên sử dụng | Cấu hình hòa âm & Kỷ luật Tông (`AMN-13`) |
| :--- | :--- | :--- |
| **Lớp 1: Dialogue (Lời dẫn)** | `70` tệp `T01..T70` (`Chuck Miller · eleven_v4`) tại `assets/audio/` | Master kênh chuẩn `-14.0 LUFS` / True Peak `<= -1.5 dBFS` (`vidkit` ducking). Căn nguyên giây thực tế từng câu (`0` *retime* tăng tốc ép lời, `B21 VO=N/A`). |
| **Lớp 2: Room Tone (Nền phòng tĩnh)** | `SFX-25` (`room-tone-quiet`, `15.48 s` vòng sạch) | Chạy liên tục suốt **`0:00.00 – 7:48.50` (`468.50 s`)** ở mức **`-36 dB`** giữ liền mạch âm học trong mọi khoảng chuyển tông (`S01`, `S13`, `S20`, `S24`, `S33`, `S34`). |
| **Lớp 3: BGM (Đường cong 11 Cue không đè chồng)** | `BGM-24` (tò mò nhẹ / *dry wit*), `BGM-23` (khám phá lịch sử), `BGM-22` (dây trầm `[NO-HUMOR ZONE]`), `BGM-25` (nhịp hậu cần Lào), `BGM-26` (chuyển rộng `1975`), `BGM-11` (kết lắng ấm) | Ducking tự động `15–18 dB below voice` cho mạch khám phá và hạ sâu **`-21 dB`** ở các đoạn nghiêm trang (`S13–S16`, `S20`, `S22`, `S24–S30`). Tắt hẳn nhạc hài trước khi mở Ấp Bắc (`S13`), Huế (`S20`) và sự cố Sheridan `15/2/1969` (`S24`). |
| **Lớp 4: Editorial SFX (Điểm nhịp tài liệu)** | `SFX-51`, `SFX-28`, `SFX-04`, `SFX-48`, `SFX-05` (`100%` kho sẵn có) | Mức `-16` đến `-22 dB`. **CHỈ dùng tiếng lật hồ sơ / đóng khung / chuyển nhịp.** **CẤM TUYỆT ĐỐI** tiếng súng, pháo, nổ, xích xe hay động cơ giả đồng bộ trên `10` clip câm `-an`. |

---

## 2. Bảng Tham số Âm thanh Chi tiết theo Cảnh (`S01..S35`)

| Shot ID | Beat | Timecode | Giọng đọc `Voice` (giờ thực tế) | Nhạc nền `BGM` (`below_voice_db`) | `SFX` điểm nhịp (ngoài `SFX-25`) | Ghi chú Nhịp thở & Chuyển tông |
| :--- | :---: | :--- | :--- | :--- | :--- | :--- |
| **S01** | `B01` | `0:00.00 - 0:06.40` | `T01` (`1.50 - 5.42`) | `BGM-24` (`16 dB`, fade in `0.3s`) | `SFX-51` (`0.05s`, `-16 dB`) | Mở lạnh **`1.50 s` hình động câm** + `0.98 s` phản ứng (`0` SFX máy). |
| **S02** | `B01` | `0:06.40 - 0:17.60` | `T02` (`6.80`), `T03` (`13.62`) | `BGM-24` tiếp diễn (`16 dB`) | — | Giải sớm vai trò chống tăng; `0.70 s` cuối cảnh. |
| **S03** | `B02` | `0:17.60 - 0:21.40` | `T04` (`18.00 - 21.04`) | `BGM-24` tiếp diễn (`16 dB`) | — | Mở rộng khung nhìn trên `VF-01` (`DAR 4:3`). |
| **S04** | `B02` | `0:21.40 - 0:33.10` | `T05` (`21.85`), `T06` (`28.90`) | `BGM-24` tiếp diễn (`16 dB`) | — | Câu hỏi trung tâm dẫn qua `SEQ-02`. |
| **S05** | `B03` | `0:33.10 - 0:41.30` | `T07` (`33.55 - 40.03`) | `BGM-24` tiếp diễn (`16 dB`) | — | Nêu bối cảnh nghi ngại trước `1965` (`VF-03`). |
| **S06** | `B03` | `0:41.30 - 0:55.60` | `T08` (`41.75 - 49.99`), `T09` (`51.05 - 54.41`) | `BGM-24` fade out `55.00 - 55.60` | `SFX-28` (`41.35s`, `-18 dB`) | **`1.06 s` nhịp *deadpan* (`49.99–51.05`)** trước *"Fair enough..."*. |
| **S07** | `B04` | `0:55.60 - 1:02.90` | `T10` (`56.05 - 62.13`) | `BGM-23` (`16 dB`, fade in `0.6s`) | — | Chuyển nhịp lịch sử mở rộng qua `VF-05`. |
| **S08** | `B04` | `1:02.90 - 1:18.80` | `T11` (`63.35`), `T12` (`68.40`) | `BGM-23` giữ đều (`16 dB`) | — | Tông khách quan tôn trọng rào cản *adding machine*. |
| **S09** | `B05` | `1:18.80 - 1:29.80` | `T13` (`79.25`), `T14` (`83.30`) | `BGM-23` giữ đều (`16 dB`) | `SFX-51` (`78.85s`, `-16 dB`) | Nhịp ảnh tư liệu `VA-06 / VA-07`. |
| **S10** | `B05` | `1:29.80 - 1:36.40` | `T15` (`90.25 - 95.61`) | `BGM-23` giữ đều (`16 dB`) | — | Nhấn tự nhiên chi tiết xe `M41-A1` phía QĐNDVN. |
| **S11** | `B06` | `1:36.40 - 1:47.20` | `T16` (`96.85`), `T17` (`100.85`) | `BGM-23` giữ đều (`16 dB`) | — | Mở bản đồ tối `D-147` (`Oct 1959`). |
| **S12** | `B06` | `1:47.20 - 1:52.50` | `T18` (`107.65 - 111.97`) | `BGM-23` fade out `111.30 - 112.50` | — | Tắt sạch `BGM-23` chuẩn bị bước sang Ấp Bắc. |
| **S13** | `B07` | `1:52.50 - 2:05.10` | `T19` (`114.50`), `T20` (`119.75`) | `BGM-22` (`21 dB`, vào từ `114.20s`) | `SFX-48` (`112.90s`, `-22 dB`) | **`2.00 s` chuyển tông trung tính (`112.50–114.50`)** vào `[STRICT NO-HUMOR ZONE]`. |
| **S14** | `B07` | `2:05.10 - 2:19.90` | `T21` (`125.55`), `T22` (`131.30`) | `BGM-22` trầm ổn (`21 dB`) | — | Giữ nghiêm trang cho `14` xạ thủ hy sinh tại Ấp Bắc (`0` SFX chiến sự). |
| **S15** | `B08` | `2:19.90 - 2:32.90` | `T23` (`140.35`), `T24` (`143.35`) | `BGM-22` giữ đều (`21 dB`) | — | Gắn nhãn ngữ cảnh địa hình `1967` minh họa giai đoạn `1963–65`. |
| **S16** | `B08` | `2:32.90 - 2:40.10` | `T25` (`153.35 - 159.35`) | `BGM-22` fade out `159.30 - 160.10` | — | Tôn vinh tinh thần tháo vát `>90%`. |
| **S17** | `B09` | `2:40.10 - 3:01.60` | `T26` (`160.55`), `T27` (`167.90`), `T28` (`174.90`) | `BGM-25` (`18 dB`, `160.10 - 181.60`) | — | Nhịp trầm bền bỉ hành trình Lào `1969–70` (`10/11` xe). |
| **S18** | `B10` | `3:01.60 - 3:23.80` | `T29..T31` (`182.05..196.38`) + `T32` (`197.40 - 203.16`) | `BGM-24` (`16 dB`, `181.60 - 214.20`) | `SFX-04` (`197.10s`, `-18 dB`) | **`1.02 s` nhịp *deadpan* (`196.38–197.40`)** trước *"Paperwork took a little longer."* |
| **S19** | `B11` | `3:23.80 - 3:34.20` | `T33` (`204.25`), `T34` (`208.05`) | `BGM-24` fade out `213.40 - 214.20` | — | *Callback* gọn về `Ontos` rồi khép hẳn tông nhẹ. |
| **S20** | `B11` | `3:34.20 - 3:46.00` | `T35` (`215.20`), `T36` (`219.35`) | `BGM-22` (`21 dB`, vào từ `215.10s`) | `SFX-48` (`214.40s`, `-22 dB`) | **`1.00 s` chuyển tông trung tính (`214.20–215.20`)** trước Huế `2/1968`. |
| **S21** | `B12` | `3:46.00 - 3:50.60` | `T37` (`226.45 - 230.13`) | `BGM-22` giữ nền (`21 dB`) | — | Clip `VF-10` câm (`1962 Demo`, `0` tiếng sóng/máy giả). |
| **S22** | `B12` | `3:50.60 - 4:07.50` | `T38` (`231.05`), `T39` (`234.80`), `T40` (`238.85`) | `BGM-22` fade out `246.90 - 247.50` | — | Quy gán `Weise` trang trọng; `0` pha trò. |
| **S23** | `B13` | `4:07.50 - 4:19.60` | `T41` (`247.95`), `T42` (`251.40`) | `BGM-24` (`16 dB`, `247.50 - 259.60`) | — | Đúng nhịp *dry irony* cho `$300,000`, tắt sạch ở `259.60 s`. |
| **S24** | `B13` | `4:19.60 - 4:41.40` | `T43` (`261.60`), `T44` (`265.50`), `T45` (`273.75`) | `BGM-22` (`21 dB`, vào từ `261.20s`) | `SFX-48` (`259.90s`, `-22 dB`) | **`2.00 s` ngắt cứng tông hài (`259.60–261.60`)** trước sự cố nổ `15/2/1969` (`0` SFX nổ). |
| **S25** | `B14` | `4:41.40 - 4:53.60` | `T46` (`281.85`), `T47` (`286.45`) | `BGM-22` giữ đều (`21 dB`) | — | Mở bản đồ Làng Vây / sông Sê Pôn. |
| **S26** | `B14` | `4:53.60 - 5:11.50` | `T48` (`294.05`), `T49` (`304.10`) | `BGM-22` giữ đều (`21 dB`) | `SFX-28` (`303.70s`, `-18 dB`) | **`1.01 s` dừng đọc hồ sơ `CIA L-4878` (`303.09–304.10`)**. |
| **S27** | `B15` | `5:11.50 - 5:32.50` | `T50..T53` (`311.95..332.40`) | `BGM-22` giữ trầm (`21 dB`) | — | `[STRICT NO-HUMOR ZONE]` Bến Hét `3/1969`, `0` hiệu ứng nổ. |
| **S28** | `B16` | `5:32.50 - 5:42.40` | `T54` (`332.95 - 341.75`) | `BGM-22` giữ đều (`21 dB`) | — | Giới thiệu `BTR-50` & `K-63`. |
| **S29** | `B16` | `5:42.40 - 5:55.00` | `T55` (`342.85`), `T56` (`347.55`) | `BGM-22` giữ trầm (`21 dB`) | — | Phản chứng sông Bến Hải `4/1972` (tôn trọng tổn thất). |
| **S30** | `B17` | `5:55.00 - 6:14.20` | `T57` (`355.45`), `T58` (`360.35`), `T59` (`368.40`) | `BGM-22` fade out `373.40 - 374.20` | — | Quảng Trị `1972` nghiêm trang, tách rõ tổn thất hai phía. |
| **S31** | `B18` | `6:14.20 - 6:37.80` | `T60` (`374.65`), `T61` (`381.30`), `T62` (`390.05`) | `BGM-26` (`17 dB`, `374.20 - 397.80`) | — | Không khí lịch sử rộng mở trang nhã cho mốc `1975` (`0` nhạc chiến thắng). |
| **S32** | `B19` | `6:37.80 - 7:01.80` | `T63..T65` (`398.25..416.19`), `T66` (`417.00 - 420.28`) | `BGM-23` (`16 dB`, `397.80 - 421.80`) | `SFX-04` (`416.70s`, `-18 dB`) | *Callback* Okinawa **`0.81 s` nhịp gãy** trước *"The parts were there. The inventory was not."* |
| **S33** | `B20` | `7:01.80 - 7:22.50` | `T67` (`422.25`), `T68` (`426.70`), `T69` (`434.30`) | `BGM-11` (`15 dB`, vào từ `421.80s`) | — | **`3.32 s` lắng sâu cuối cảnh (`439.18–442.50`)** giữ ảnh bảo tàng. |
| **S34** | `B21` | `7:22.50 - 7:33.50` | `VO = N/A` (`11.00 s` không lời) | `BGM-11` tiếp diễn (`15 dB`) | `SFX-05` (`442.60s`, `-16 dB`) | Tách bạch **`11 s` `Selected Sources`** yên tĩnh đọc nguồn. |
| **S35** | `B22` | `7:33.50 - 7:48.50` | `T70` (`455.50 - 460.22`) | `BGM-11` fade out `465.00 - 468.50` | — | **`2.00 s`** vào khung `End Screen` $\rightarrow$ `1` CTA sang `EP-01` $\rightarrow$ **`8.28 s` đuôi nhạc tắt sạch**. |
