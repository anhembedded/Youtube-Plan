# 06b — Bản Thiết kế Âm thanh & Nhạc nền (Audio Design & Soundscape · Motion-Comic)

<!-- SCHEMA: AUDIO_DESIGN_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** Có cả kho vàng, nhưng quên mất mật khẩu (`ali-baba-forty-thieves-2026`)
- **Định dạng:** Bản ngắn 9:16 (`~81 s`, khóa cuối bằng độ dài giọng thật)
- **Hồ sơ Âm thanh (`ACTIVE_AUDIO_PROFILE`):** `Profile A: Short 9:16 · Motion-Comic` ([`CH-8`](../../../../Channel/Visual-Storytelling-Direction.md)) · Entertainment-first Storytelling · nhịp hài *deadpan* ở `B01–B05`, chuyển nghiêm `[NO-HUMOR ZONE]` ở `B06–B07`.
- **Ngách:** AMN-16_World-Tales-Retold-Vietnamese
- **Ngày lập:** 2026-12-16
- **Cổng chất lượng:** `QG-6` (đồng hành cùng `06_VISUAL_STORYBOARD.md`)
- **Trạng thái:** 🟡 Draft — Hoàn tất kế hoạch 4 lớp đồng bộ `18` nhịp *Motion-Comic*, dùng `100%` kho có sẵn; **đã khóa giọng `Trọng Nhân`** (`suTVCcP9E3x5q1uX2iMu`), chờ gen WAV & tạo `3` tờ ảnh

---

## 1. Ý đồ Nghe và Diễn tiến Âm thanh

- **Bản sắc và mạch:** Giọng kể chính làm trục dẫn (`Profile A`), nhạc nền phiêu lưu cổ hóm hỉnh vừa phải ở chặng mở–gom vàng (`B01–B04`, `S01–S10`), **cắt phăng nhạc nền** ngay cuối câu hô sai `"Lúa mạch ơi, mở ra!"` để màn diễn xuất `ACTING_SHEET` (`S11–S13`, `0:45–0:59`) diễn ra trên nền tĩnh khô hoàn toàn với khoảng lặng `0,8 s` trước khi vào *deadpan*, rồi chuyển sang chuỗi căng thẳng tối (`BGM-09`) kèm `L-cut` vó ngựa (`SFX-35`) ở `S15–S18`.
- **Cách dùng (`J/L-cut` & gắn nguyên nhân):** Không dùng tiếng động chung chung vô nghĩa (*Anti-Fake-SFX*: cấm robot buzzers, laugh tracks). Tiếng cửa đá (`SFX-41`) gắn trực tiếp lúc khe sáng `VA-09` bật ra (`S07`) và khi khối đá đóng sập (`S08`); `SFX-35` vó ngựa vang trước/trùm nhịp chuyển sang `Split` rừng (`S15`).
- **Nguồn:** `100%` âm thanh từ kho nội bộ (`Docs/Resources/Audio/`), không dùng âm thanh có bản quyền bên thứ ba.
- **Khoảng lặng chiến lược:**
  - `S03` cuối (`0:10 - 0:11`): lặng `0,25 s` sau *"Và ông quên đúng cái tên đó."*
  - `S11` đầu (`0:45 - 0:46`): **im lặng hoàn toàn `0,8 s`** (tắt nhạc `BGM-23`, giữ `SFX-25` khô) khi màn hình chuyển sang trạng thái khựng đơ `VA-13` trước câu `"Không có gì xảy ra."`
  - `S13` cuối (`0:58 - 0:59`): lặng `0,3 s` sau *"không có nút quên mật khẩu."* để ngắt hài hoàn toàn trước `B06`.

---

## 2. Kế hoạch Âm thanh 4 Lớp Chi tiết (Four-Layer Audio Plan)

### Lớp 1: Giọng đọc (Voiceover — VO)
<!-- REQUIRED: VO_PARAMS -->
- **Giọng và cách nghe:** Đọc theo `short/vi/05b_VOICE_PRODUCTION.md` (`22` ID `T01..T22`, `1` luồng Single-Stream có `Audio Tags`). Giọng đọc chính **đã khóa theo Owner (2026-12-16): `Trọng Nhân - Warm & Deep Storyteller` (`suTVCcP9E3x5q1uX2iMu`)**, khung `K1` một người kể diễn biến hóa. Mức giọng kế hoạch: `-16.0 LUFS` trung bình, đỉnh thực `≤ −1.5 dBTP`, rõ phụ âm đầu/cuối trên loa điện thoại.
- **Ducking:** Khi giọng đọc hoạt động (`signal threshold: -28 dBFS`), `BGM` tự nén mềm `-10 dB` (`~ −30 dBFS` dưới VO) và hồi mượt `0,45 s` ở các quãng nghỉ (trừ chặng `S11–S13` tắt hẳn nhạc).

### Lớp 2: Nhạc nền, độ liền mạch và điểm chuyển (BGM Track & Reset Plan)
<!-- REQUIRED: BGM_TRACKS_TABLE -->
| Khung thời gian / Chặng | Phân đoạn hoặc Beat | Mã & Tên bản nhạc (`BGM-nn` trong kho) | Vai trò kể chuyện | Mức âm khi không VO | Mức giảm khi có VO (dB tương đối) | Chuyển nhạc (`Transition / Reset`) |
| :---: | :---: | :--- | :--- | :---: | :---: | :--- |
| `0:00 - 0:45` | `B01–B04` (`S01–S10`) | `BGM-23` (`BGM-23_curious-historical-adventure.mp3`) | Không khí truyện cổ ly kỳ pha dí dỏm tiết chế trong chặng mở hang & gom vàng | `−20 dBFS` *(kế hoạch)* | Giảm `-10 dB` (`~ −30 dBFS` dưới VO) | Vào mượt `0.2s` từ đầu; **cắt phăng (`0.15s` fade)** ngay cuối `T12` trước trạng thái im `S11` |
| `0:45 - 0:59` | `B05` (`S11–S13`) | `Tắt nhạc` *(chủ ý)* | Phục vụ *Acting Hold* (`S11`) và chuỗi thử sai + *deadpan* (`S12–S13`) | — | — | Giữ khô hoàn toàn trên nền `SFX-25` suốt `14 s` |
| `0:59 - 1:21` | `B06–B07` (`S14–S18`) | `BGM-09` (`BGM-09_tense-build.mp3`) | Dẫn nỗi sợ dâng dần khi tách sang `Split` rừng/hang & giữ cliffhanger | `−21 dBFS` *(kế hoạch)* | Giảm `-10 dB` (`~ −31 dBFS` dưới VO) | Lén vào thấp ở `S14`, đẩy nhẹ dưới `SFX-35` (`S15`), fade out êm ở `1:20–1:21` |

### Lớp 3: Âm thanh Môi trường & Room Tone (Ambience / Room Tone Bed)
<!-- REQUIRED: AMBIENCE_TABLE -->
| Khung thời gian | Không gian âm thanh | Mã / Tệp âm thanh nguồn | Mức âm lượng | Vai trò kỹ thuật |
| :---: | :--- | :--- | :---: | :--- |
| `0:00 - 1:21` | Nền tĩnh trung tính giữ liên tục cắt ghép | `SFX-25` (`Docs/Resources/Audio/SFX/SFX-25_room-tone-quiet.mp3`) | `−38 dBFS` *(kế hoạch)* | Bảo vệ các khoảng lặng `0,8 s` không bị hẫng tín hiệu |
| `0:00 - 0:28` & `1:04 - 1:15` | Gió vách núi / không gian đá | `SFX-42` (`Docs/Resources/Audio/SFX/SFX-42_mountain-wind.mp3`) | `−34 dBFS` *(kế hoạch)* | Tạo chiều sâu không gian khi mở cảnh hoặc chuyển `ENV` |

### Lớp 4: Danh mục Hiệu ứng Âm thanh Điểm xuyết (SFX Cues — Kiểm bằng `check_stock.py`)
<!-- REQUIRED: SFX_TABLE -->
| Thời điểm / Cụm từ neo | Khớp Shot (`Sxx`) | Mã & Tên hiệu ứng (`SFX-nn`) | Tệp nguồn trong kho (`Docs/Resources/Audio/SFX/`) | Chức năng và nguồn gốc |
| :---: | :---: | :--- | :--- | :--- |
| `0:04` · Bật khung Inset hạt vừng | `S02` | `SFX-04` (`tick_card`) | `SFX-04_tick-card.mp3` | Một tiếng chạm nhẹ khi khung Inset `FX-05` mở ở góc (`-25 dBFS`) |
| `0:25` · Khe sáng `VA-09` mở | `S07` | `SFX-41` (`storeroom_door`) | `SFX-41_storeroom-door.mp3` | Tiếng đá trượt trầm gắn đúng nhịp *Controlled Edit* mở cửa (`-22 dBFS`) |
| `0:29` · Sập cửa `VA-10` đóng | `S08` | `SFX-41` (`storeroom_door`) | `SFX-41_storeroom-door.mp3` | Nhịp sập chốt khép ánh sáng bên trong hang (`-20 dBFS`) |
| `0:45` · `Acting Hold` `VA-13` | `S11` | `Khoảng lặng chiến lược` | `SFX-25_room-tone-quiet.mp3` | Cắt sạch nhạc `0,8 s` để đọc nét mặt sững người trước `"Không có gì xảy ra."` |
| `0:50` & `0:55` · Thẻ từ sai & `FX-07` | `S12`, `S13` | `SFX-04` (`tick_card`) | `SFX-04_tick-card.mp3` | Tick gỗ khô gọn gàng báo nhịp chữ xếp tầng (0 fake buzzer) |
| `1:02` · Chuyển nghiêm `S14` | `S14` | `SFX-48` (`focus_breath`) | `SFX-48_focus-breath.mp3` | Hơi thở khẽ hạ tông vào `[NO-HUMOR ZONE]` (`-28 dBFS`) |
| `1:05` · `L-cut` vào `Split` rừng | `S15` | `SFX-35` (`hooves_bridge`) | `SFX-35_hooves-bridge.mp3` | Vó ngựa thật vọng dần lên nối câu `T19` với khung rừng trên (`-20` -> `-16 dBFS`) |
| `1:09` · *"Băng cướp đã trở về."* | `S16` | `SFX-12` (`hit_low`) | `SFX-12_hit-low.mp3` | Một cú trầm nhẹ giữ độ nặng câu chốt `T20` (`-22 dBFS`) |
| `1:12` · Khóa tối sau khe đá | `S17` | `SFX-48` (`focus_breath`) | `SFX-48_focus-breath.mp3` | Nhịp nín thở ngắn trước khi chuyển match-cut sang sân đêm `S18` (`-30 dBFS`) |

### 2b. Danh mục Âm thanh Cần Tạo Mới (`Sounds to Create`)
| Mã dự kiến | Shot (`Sxx`) | Độ dài (giây) | Mô tả / Prompt chi tiết để tạo mới | Trạng thái |
| :---: | :---: | :---: | :--- | :---: |
| `[Không có — 100% dùng kho có sẵn]` | — | — | Mọi BGM, Ambience và SFX đều đã xác minh có tệp thật trong `Docs/Resources/Audio/` | 🟢 Đủ trong kho |

---

## 3. Chuẩn Kỹ thuật Trộn Âm Xuất bản (Mastering Specifications — `RULE-06-AUDIO-STANDARD`)

<!-- REQUIRED: MASTERING_SPECS_TABLE -->
| Kênh | Kế hoạch và đơn vị | Kiểm tra cần làm | Kết quả đo/nghe nếu có |
| :--- | :--- | :--- | :--- |
| Giọng | `-16.0 LUFS` (integrated trên phần lời), `≤ −1.5 dBTP` | Nghe kiểm đủ `22` câu `T01..T22` trên loa điện thoại; xác nhận nhấn âm rõ, không dính tag | `[Chưa có file — chờ Owner chọn Voice ID]` |
| Nhạc, môi trường và SFX | `BGM`: `−20` đến `−31 dBFS` (sau ducking); `Ambience`: `−34` đến `−38 dBFS`; `SFX`: `−16` đến `−28 dBFS` | Kiểm khoảng lặng `0,8 s` ở `S11` cắt sạch vang `BGM-23`, kiểm `L-cut` `SFX-35` không che chữ `T19–T20` | `[Kế hoạch — đo trên VP-046_vi]` |
| Tổng thể xuất bản | `−14.0 LUFS integrated (±1.0 LUFS)`, `≤ −1.5 dBTP` (`pack.json` `AMN-16`) | Chạy `vidkit` đo thật đầu ra MP4 ở Tầng 8 và ghi kết quả thật vào `08_FINAL_QC.md` | `[Chờ bản xuất VP-046_vi]` |
