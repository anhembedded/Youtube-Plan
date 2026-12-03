# 06b — Thiết kế âm thanh · Hàng rào quanh làng

<!-- SCHEMA: AUDIO_DESIGN_V2 -->
- **Định dạng:** Bản dài 16:9 · EN nguồn (56 shot · 8:58.50)
- **Ngày cập nhật:** 2026-11-23
- **Trạng thái:** 🟢 Bản phối `VP-016_en` dùng `BGM-22` (`240,04 s`) chạy liền một mạch từ `0:00` đến hết hồi tưởng `SC-20` (`398,5 s`, fade `2,5 s`), sau đó chuyển êm sang nhạc kết **`BGM-11`** (`BGM-11_reflective-end.mp3`) tại `SC-21` (`S54`–`S55`), nâng nhạc nền lên mức **`below_db: 3`** (+3 dB so với mức `6` ban đầu) cùng đủ 4 SFX
- **Căn cứ:** [Storyboard 56 shot](06_VISUAL_STORYBOARD.md) · [Lời thu EN](en/05b_VOICE_PRODUCTION.md) · [Mẫu Tập 1](../../strategic-hamlet-program-1962-1963/long/06b_AUDIO_DESIGN.md).

## 1. Bốn lớp

| Lớp | Thiết kế |
| :--- | :--- |
| **VO** | Bản thu EN 1.008 từ (73 câu) từ [05b_VOICE_PRODUCTION.md](en/05b_VOICE_PRODUCTION.md), không chỉnh lời trên file thu. Canh lại mốc shot theo waveform thật. |
| **BGM** | **`BGM-22`** (`BGM-22_solemn-cinema-strings.mp3`, `240,04 s`, Mean `-18,0 dB`) đặt ở `SC-1` (`0:00`, `"until": 398.5`, `fade: [0.8, 2.5]`, `below_db: 3`) chạy mượt liên tục suốt mạch chuyện chính (không ngắt/đổi nhạc ở `6:29` `SC-20`). Tại `SC-21` (`S54` *Episode 3 · Next* $\rightarrow$ `S55` *Selected Sources*), **`BGM-11`** (`BGM-11_reflective-end.mp3`, `30,0 s`, `below_db: 3`, `fade: [1.5, 3.5]`, `until` cuối thẻ nguồn) vào làm nhạc kết đồng mức âm lượng. |
| **Ambience** | `SFX-25` (`SFX-25_room-tone-quiet.mp3`) làm lớp nền mỏng −36 dBFS xuyên suốt 4 khoảng lặng và vùng thẻ hồ sơ. Điểm khẽ `SFX-44` (`SFX-44_stream-village.mp3`, −34 dBFS dưới lời) ở đoạn kênh rạch Kiến Hòa (`S40`), ghi rõ là âm thanh thiết kế trên phim câm `NARA 652988`. |
| **Foley & Nhấn** | `SFX-12` (`SFX-12_hit-low.mp3`, −22 dB) khớp đúng điểm vào cụm tựa `editorial-title` tại `S02`. `SFX-28` (`SFX-28_paper-rustle.mp3`, −26 dB) chấm nhẹ 1 lần ở cú chuyển sang ấn phẩm trang 13 (`S06`) và 1 lần lúc lật về hồ sơ 16/11/1963 (`S45`). Không đặt tiếng súng hay hiệu ứng đóng cổng sắt giả trên ảnh Long An. |

Mục tiêu bản xuất cuối: **−14 LUFS ±1**, **true peak ≤ −1 dBTP**. Phối theo tai và đo trên file xuất thật ở Tầng 8 (`VP-015_en`).

## 2. Khoảng thở và giữ hình

| Nhịp | Mốc | Độ dài | Xử lý âm thanh |
| :--- | :---: | :---: | :--- |
| **`B03` (Khoảng lặng 1)** | 0:42.00 - 0:43.50 | 1,5 s | Ngắt VO và BGM, giữ `SFX-25` mức −36 dBFS trên cận cảnh `VA-24j`. |
| **`B05` (Giữ hình 4s)** | 1:39.00 - 1:43.00 | 4,0 s | Ngừng VO trong khi `S13` hoàn thành sơ đồ `7 Streams -> 5 Camps`; giữ `BGM-19` Take 2 êm −28 dB + `SFX-25`. |
| **`B09` (Khoảng lặng 2)** | 3:43.00 - 3:45.00 | 2,0 s | Rút hết nhạc nền trước cú cắt; giữ `SFX-25` −36 dBFS trên cận cảnh `VA-24d`. |
| **`B12` (Giữ hình 5s)** | 4:59.00 - 5:04.00 | 5,0 s | Ngừng VO trong lúc kim giờ `18:00–06:00` (`S33`) chạy hết cung; giữ `SFX-25` −36 dBFS + nốt bass nền mờ từ `BGM-19`. |
| **`B14` (Khoảng lặng 3)** | 5:45.00 - 5:46.50 | 1,5 s | Tắt VO và BGM; giữ `SFX-25` −36 dBFS trên cận bàn tay kiểm giấy `VA-25k`. |
| **`B18` (Khoảng lặng 4)** | 7:38.50 - 7:40.50 | 2,0 s | Tắt VO và BGM; giữ `SFX-25` −36 dBFS trên vệt đồng `document-highlight` trang 13 trước khi bước sang 1964. |
| **`B19` (Giữ hình 6s)** | 8:09.50 - 8:15.50 | 6,0 s | Ngừng VO cho mũi tên hồi hương `1962 -> 1964` (`S52`) khép vòng; giữ `BGM-19` Take 2 nhẹ cuối đoạn rồi chuyển `BGM-11` ở `S53`. |

## 3. Cue theo 56 Shot

| Shot | Beat | Mốc EN dự kiến | VO | BGM | Nền (`Ambience`) | Foley / Điểm nhấn |
| :---: | :---: | :---: | :--- | :--- | :--- | :--- |
| `S01` | B01 | 0:00.00 - 0:05.00 | Câu 1 B01 | — | `SFX-25` −36 dBFS | — |
| `S02` | B01 | 0:05.00 - 0:13.00 | Câu 2 B01 | — | `SFX-25` −36 dBFS | `SFX-12` −22 dB vào đúng nhịp cụm tựa `editorial-title` |
| `S03` | B01 | 0:13.00 - 0:20.00 | Câu hỏi cuối B01 | — | `SFX-25` −36 dBFS | — |
| `S04` | B02 | 0:20.00 - 0:28.00 | Câu 1–2 B02 | — | `SFX-25` −36 dBFS | — |
| `S05` | B02 | 0:28.00 - 0:34.00 | Câu 3 B02 | — | `SFX-25` −36 dBFS | — |
| `S06` | B02 | 0:34.00 - 0:42.00 | Câu 4 B02 | — | `SFX-25` −36 dBFS | `SFX-28` −26 dB, một tiếng lật trang vào p. 13 |
| `S07` | B03 | 0:42.00 - 0:43.50 | — (Dừng VO) | — (Dừng nhạc) | `SFX-25` −36 dBFS | — |
| `S08` | B04 | 0:43.50 - 0:54.50 | Câu 1–2 B04 | `BGM-19` Take 2 vào −26 dB | `SFX-25` −36 dBFS | — |
| `S09` | B04 | 0:54.50 - 1:03.50 | Câu 3–4 B04 | `BGM-19` −24 dB dưới VO | `SFX-25` −36 dBFS | — |
| `S10` | B04 | 1:03.50 - 1:15.00 | Câu 5–6 B04 | `BGM-19` −24 dB dưới VO | `SFX-25` −36 dBFS | — |
| `S11` | B05 | 1:15.00 - 1:24.00 | Câu 1–2 B05 | `BGM-19` −24 dB dưới VO | `SFX-25` −36 dBFS | — |
| `S12` | B05 | 1:24.00 - 1:35.00 | Câu 3–4 đầu B05 | `BGM-19` −24 dB dưới VO | `SFX-25` −36 dBFS | — |
| `S13` | B05 | 1:35.00 - 1:46.00 | Đuôi câu 4 + **Giữ 4s** | `BGM-19` giữ êm −26 dB ở 4s lặng | `SFX-25` −36 dBFS | — |
| `S14` | B05 | 1:46.00 - 1:55.00 | Câu 5 B05 | `BGM-19` −24 dB dưới VO | `SFX-25` −36 dBFS | — |
| `S15` | B06 | 1:55.00 - 2:06.00 | Câu 1 B06 | `BGM-19` −24 dB dưới VO | `SFX-25` −36 dBFS | — |
| `S16` | B06 | 2:06.00 - 2:15.00 | Câu 2 B06 | `BGM-19` −24 dB dưới VO | `SFX-25` −36 dBFS | — |
| `S17` | B06 | 2:15.00 - 2:26.00 | Câu 3–4 B06 | `BGM-19` −26 dB dưới VO | `SFX-25` −36 dBFS | — |
| `S18` | B07 | 2:26.00 - 2:35.50 | Câu 1–2 B07 | `BGM-19` −24 dB dưới VO | `SFX-25` −36 dBFS | — |
| `S19` | B07 | 2:35.50 - 2:45.50 | Câu 3–4 B07 | `BGM-19` −24 dB dưới VO | `SFX-25` −36 dBFS | — |
| `S20` | B07 | 2:45.50 - 2:56.50 | Câu 5 B07 | `BGM-19` −26 dB dưới VO | `SFX-25` −36 dBFS | — |
| `S21` | B07 | 2:56.50 - 3:06.00 | Câu 6 B07 | `BGM-19` −24 dB dưới VO | `SFX-25` −36 dBFS | — |
| `S22` | B08 | 3:06.00 - 3:18.00 | Câu 1–2 B08 | `BGM-19` −24 dB dưới VO | `SFX-25` −36 dBFS | — |
| `S23` | B08 | 3:18.00 - 3:30.50 | Câu 3–4 B08 | `BGM-19` −26 dB dưới VO | `SFX-25` −36 dBFS | — |
| `S24` | B08 | 3:30.50 - 3:43.00 | Câu 5 B08 | `BGM-19` rút dần trong 2s cuối | `SFX-25` −36 dBFS | — |
| `S25` | B09 | 3:43.00 - 3:45.00 | — (Dừng VO) | — (Nhạc đã rút hết) | `SFX-25` −36 dBFS | — |
| `S26` | B10 | 3:45.00 - 3:55.50 | Câu 1–2 đầu B10 | `BGM-19` Take 2 vào lại −26 dB | `SFX-25` −36 dBFS | — |
| `S27` | B10 | 3:55.50 - 4:01.00 | Câu 2–3 B10 | `BGM-19` −26 dB | `SFX-25` −36 dBFS | — |
| `S28` | B10 | 4:01.00 - 4:10.00 | Câu 3 B10 | `BGM-19` −24 dB | `SFX-25` −36 dBFS | — |
| `S29` | B10 | 4:10.00 - 4:20.00 | Câu 4–5 B10 | `BGM-19` −24 dB | `SFX-25` −36 dBFS | — |
| `S30` | B11 | 4:20.00 - 4:33.00 | Câu 1–2 B11 | `BGM-19` −24 dB | `SFX-25` −36 dBFS | — |
| `S31` | B11 | 4:33.00 - 4:46.00 | Câu 3 B11 | `BGM-19` −24 dB | `SFX-25` −36 dBFS | — |
| `S32` | B12 | 4:46.00 - 4:55.00 | Câu 1 B12 | `BGM-19` hạ nhẹ −28 dB | `SFX-25` −36 dBFS | — |
| `S33` | B12 | 4:55.00 - 5:07.00 | Câu 2 + **Giữ 5s** | `BGM-19` giữ thật khẽ −30 dB | `SFX-25` −36 dBFS | — |
| `S34` | B12 | 5:07.00 - 5:15.00 | Câu 3 B12 | `BGM-19` −26 dB | `SFX-25` −36 dBFS | — |
| `S35` | B13 | 5:15.00 - 5:25.00 | Câu 1–2 đầu B13 | `BGM-19` −24 dB | `SFX-25` −36 dBFS | — |
| `S36` | B13 | 5:25.00 - 5:35.00 | Câu 3 B13 | `BGM-19` −26 dB | `SFX-25` −36 dBFS | — |
| `S37` | B13 | 5:35.00 - 5:45.00 | Câu 4 B13 | `BGM-19` rút hết ở giây cuối | `SFX-25` −36 dBFS | — |
| `S38` | B14 | 5:45.00 - 5:46.50 | — (Dừng VO) | — (Dừng nhạc) | `SFX-25` −36 dBFS | — |
| `S39` | B15 | 5:46.50 - 5:58.50 | Câu 1 B15 | `BGM-19` vào lại −26 dB | `SFX-25` −36 dBFS | — |
| `S40` | B15 | 5:58.50 - 6:12.50 | Câu 2–3 B15 | `BGM-19` −26 dB | `SFX-44` −34 dBFS (tiếng nước nhẹ thiết kế) | — |
| `S41` | B15 | 6:12.50 - 6:26.50 | Câu 4–6 B15 | `BGM-19` −24 dB | `SFX-25` −36 dBFS | — |
| `S42` | B16 | 6:26.50 - 6:36.50 | Câu 1–2 B16 | `BGM-19` −26 dB | `SFX-25` −36 dBFS | — |
| `S43` | B16 | 6:36.50 - 6:46.50 | Câu 3 B16 | `BGM-19` −26 dB | `SFX-25` −36 dBFS | — |
| `S44` | B16 | 6:46.50 - 6:56.50 | Câu 4 B16 | `BGM-19` rút dần sang cảnh lật | `SFX-25` −36 dBFS | — |
| `S45` | B17 | 6:56.50 - 7:07.50 | Câu 1–2 B17 | `BGM-19` −24 dB | `SFX-25` −36 dBFS | `SFX-28` −26 dB, một tiếng lật hồ sơ 11/1963 |
| `S46` | B17 | 7:07.50 - 7:17.50 | Câu 3–5 đầu B17 | `BGM-19` −26 dB | `SFX-25` −36 dBFS | — |
| `S47` | B17 | 7:17.50 - 7:27.50 | Câu 5–6 B17 | `BGM-19` −26 dB | `SFX-25` −36 dBFS | — |
| `S48` | B17 | 7:27.50 - 7:38.50 | Câu 7 B17 | `BGM-19` rút hết trước khoảng lặng 4 | `SFX-25` −36 dBFS | — |
| `S49` | B18 | 7:38.50 - 7:40.50 | — (Dừng VO) | — (Dừng nhạc) | `SFX-25` −36 dBFS | — |
| `S50` | B19 | 7:40.50 - 7:51.50 | Câu 1–2 B19 | `BGM-19` vào êm −26 dB | `SFX-25` −36 dBFS | — |
| `S51` | B19 | 7:51.50 - 8:03.50 | Câu 3–4 đầu B19 | `BGM-19` −24 dB | `SFX-25` −36 dBFS | — |
| `S52` | B19 | 8:03.50 - 8:15.50 | Đuôi câu 4 + **Giữ 6s** | `BGM-19` giữ êm −26 dB rồi tắt ở cuối | `SFX-25` −36 dBFS | — |
| `S53` | B20 | 8:15.50 - 8:30.50 | Câu 1–2 B20 | `BGM-11` (`take2`) vào êm −26 dB dưới VO | `SFX-25` −36 dBFS | — |
| `S54` | B21 | 8:30.50 - 8:38.50 | Câu hỏi dẫn Tập 3 | `BGM-11` giữ êm −24 dB | `SFX-25` −36 dBFS | — |
| `S55` | B22 | 8:38.50 - 8:48.50 | — (Selected Sources 10s) | `BGM-11` hạ dần đều hết câu nguồn | `SFX-25` −36 dBFS | — |
| `S56` | B23 | 8:48.50 - 8:58.50 | — (End Screen 10s) | — | `SFX-25` −36 dBFS rút tắt ở giây 9 | — |

## 4. Kiểm trước `QG-6`

- [ ] Khớp 56 shot với waveform thật khi có bản thu EN chính thức ở Tầng 8.
- [ ] Kiểm độ rõ lời qua loa điện thoại tại `S02` (`SFX-12` + `editorial-title`) và `S40` (`SFX-44` −34 dBFS).
- [ ] Kiểm 4 khoảng lặng (`S07, S25, S38, S49`) và 3 điểm giữ (`S13, S33, S52`) không có tiếng rít nền hoặc vết cắt nhạc đột ngột.
