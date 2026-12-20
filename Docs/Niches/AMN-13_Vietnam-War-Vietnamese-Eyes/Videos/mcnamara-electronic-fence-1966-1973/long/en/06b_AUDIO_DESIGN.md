# 06b — Thiết kế Âm thanh (Audio Design — Bản dài 16:9 · Fast-Track)

- **Video:** The Billion-Dollar Electronic Fence That Was Fooled by a Transistor Radio (`mcnamara-electronic-fence-1966-1973`)
- **Định dạng:** Bản dài `16:9` (`Profile B` · ~`25:45–26:45` dự kiến theo `T01..T259`)
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes (`CH-11`, `D-100`, `D-138`)
- **Ngày lập:** `2026-12-20`
- **Trạng thái:** `🟡 Draft (Fast-Track)` — sẵn sàng ghép timeline sau khi có TTS & ảnh/footage Tầng 6

> **Nguyên tắc Sound-First:** Cấm để video chạy kiểu *"giọng đọc đều + 1 bản nhạc lặp 25 phút"*. Mọi phân đoạn bắt buộc phối đủ **`4` lớp âm thanh** (*Voice · Music arc · Motivated SFX · Ambience / Room Tone*), giữ độ tách giọng/nhạc **`v-m` `12–26 dB` (`D-138`)**, đạt đích **`-14.0 LUFS (±1.0)` / `True Peak <= -1.0 dBTP`**, và phân biệt rạch ròi **designed sound** với băng ghi âm lịch sử gốc (`CH-11`).

---

## 1. Kiến trúc `4` Lớp Âm thanh

| Lớp | Mục tiêu & Ngưỡng mức (`dB`) | Tài sản chính |
| :--- | :--- | :--- |
| **1. Voice** | Chính, rõ từng từ (`Chuck Miller · eleven_v4`, `T01..T259`) | `-14.0 LUFS` tổng thể, HPF `< 80 Hz`, De-ess nhẹ |
| **2. Music (BGM)** | Đổi sắc theo `SEQ-01..07` (dưới thoại `14–22 dB`, nhấc nhẹ `+4..+6 dB` ở điểm thở không lời) | Kho sẵn có: `BGM-23`, `BGM-24`, `BGM-25`, `BGM-09`, `BGM-10`, `BGM-22`, `BGM-11` |
| **3. Motivated SFX** | Nhấn đúng hành động/phát hiện/biểu đồ (không spam mỗi câu) | Kho sẵn có: `SFX-04`, `SFX-05`, `SFX-11`, `SFX-12`, `SFX-14`, `SFX-16`, `SFX-17`, `SFX-19`, `SFX-27`, `SFX-28`, `SFX-30`, `SFX-32`, `SFX-45`, `SFX-46`, `SFX-50`, `SFX-51`, `SFX-52` + **4 SFX tạo mới (`§3`)** |
| **4. Ambience / Room Tone** | Xóa cảm giác "chết nền" giữa các câu nghỉ (`-34..-38 dB`) | `SFX-25` (room tone), `SFX-42` (mountain wind), `SFX-44` (stream) + **rừng đêm Trường Sơn (`SFX-53`)** |

---

## 2. Bản đồ Phối Âm theo Phân đoạn (`SEQ-01..SEQ-07`)

| SEQ / Beat | Nhạc nền (`BGM`) | Ambience | SFX Điểm nhấn (có động cơ kể chuyện) | Khoảng thở / Điểm đổi sắc |
| :--- | :--- | :--- | :--- | :--- |
| **`SEQ-01` (`B01–B02`)** | `BGM-23` *(curious adventure)* | `SFX-25` | `SFX-14` (jet far), `SFX-19` (`3` distant thuds), `SFX-17` (radio static), **`SFX-54`** (transistor tuning) | `1.5 s` cold open không lời trước `T01`; rút nhạc khô trước `1966`. |
| **`SEQ-02` (`B03–B05`)** | `BGM-24` *(light wit detective)* | `SFX-25` | `SFX-27` (teletype), `SFX-28` (paper rustle), `SFX-30` (key tap), `SFX-46` (route draw DMZ), `SFX-04` (card tick mỗi mật danh) | `0.8 s` *deadpan* trước câu *Electronic Fence*. |
| **`SEQ-03` (`B06–B09`)** | `BGM-25` *(industrial weight)* $\rightarrow$ hạ trầm ở `B09` | **`SFX-55`** (`IBM 360` hum) | `SFX-11` (radar hum), `SFX-16` (sonar/sensor ping), `SFX-32` (clock tick), `SFX-45` (drone low trước Khe Sanh), `SFX-51` (shutter ảnh `Khe Sanh`) | **Ngắt nhạc `1.0 s`** sau cú đùa *dog droppings*; `1.5 s` trung tính trước Khe Sanh (`[STRICT NO-HUMOR ZONE]`). |
| **`SEQ-04` (`B10–B11`)** | `BGM-09` *(tense build)* | **`SFX-53`** (rừng đêm Trường Sơn) + `SFX-42` (wind) | `SFX-52` (air swell qua sông Mekong), `SFX-14` (plane pass xa), `SFX-50` (distant rumble) | **`2.0 s` trung tính đầu `B11`** (`[STRICT NO-HUMOR ZONE]`). |
| **`SEQ-05` (`B12–B15`)** | `BGM-23` (`B12–B13`) $\rightarrow$ `BGM-24` sáng rõ (`B14–B15`) | **`SFX-53`** + **`SFX-56`** (small generator idle) | `SFX-28` (cloth wrap), `SFX-12` (crack open), **`SFX-54`** (transistor radio bật 7–10 PM), `SFX-14` (`OV-10/F-4`), `SFX-19` (`3` đợt bom xa), `SFX-44` (stream cá suối) | `1.0 s` trước bổ đôi `B13`; `1.2 s` trước *not a single truck* `B14`. |
| **`SEQ-06` (`B16–B18`)** | `BGM-10` *(office night)* $\rightarrow$ `BGM-25` fade dần | `SFX-25` + **`SFX-55`** nhẹ | `SFX-04` (từng cột `6k/10k/20k`), `SFX-27` (report stack), `SFX-05` (tắt đèn IBM `1973`) | `1.0 s` *deadpan* sau *four claimed, one believed*; `1.5 s` lặng cuối `B18`. |
| **`SEQ-07` (`B19–B20`)** | `BGM-22` *(strings)* (`B19`) $\rightarrow$ `BGM-11` *(reflective end)* (`B20`) | `SFX-25` (museum quiet) | `SFX-51` (ảnh bảo tàng hiện vật `T6`), `SFX-05` (khép `Selected Sources`) | **`2.0 s` trung tính trước 3/1971 (`[STRICT NO-HUMOR ZONE]`)**; `3.0 s` giữ tĩnh hiện vật trước `Selected Sources` / `End Screen`. |

---

## 3. `4` SFX Đặc thù Đề xuất Tạo mới (ElevenLabs SFX — *Cần Owner duyệt credits trước khi gen*)

| Mã tạm | Mô tả / Mục đích | Prompt ElevenLabs SFX gợi ý | Độ dài |
| :---: | :--- | :--- | :---: |
| **`SFX-53`** | Nền rừng đêm Trường Sơn (thay room tone ở `B10–B15`) | `Subtle tropical mountain jungle night ambience in Southeast Asia, soft distant crickets, gentle wind through dense canopy leaves, calm atmospheric, loopable, no birds shrieking, no music` | `20–30 s` |
| **`SFX-54`** | Tiếng bật & dò sóng đài bán dẫn cũ (`B01, B14, B15`) | `Vintage 1960s portable transistor radio click on, brief AM frequency tuning sweep with warm analog static hiss and faint garbled signal tone, dry close mic, no recognizable songs or clear speech` | `4–6 s` |
| **`SFX-55`** | Tiếng ù máy tính mainframe `IBM 360/65` (`B07, B16, B18`) | `1960s mainframe computer room low steady cooling fan hum with very subtle distant electrical relay clicks, clean archival tech ambience, no alarms, loopable` | `15–20 s` |
| **`SFX-56`** | Tiếng máy phát điện nhỏ chạy êm xa (`B14, B15`) | `Small vintage portable gasoline field generator idling softly from a distance outdoors in dense forest, muted steady low chug, subtle and non-intrusive, loopable` | `12–15 s` |
