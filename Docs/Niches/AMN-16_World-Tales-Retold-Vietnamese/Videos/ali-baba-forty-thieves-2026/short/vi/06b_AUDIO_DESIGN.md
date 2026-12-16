# 06b — Bản Thiết kế Âm thanh & Nhạc nền (Audio Design & Soundscape)

<!-- SCHEMA: AUDIO_DESIGN_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** Có cả kho vàng, nhưng quên mất mật khẩu (`ali-baba-forty-thieves-2026`)
- **Định dạng:** Bản ngắn 9:16 (`~81 s`, khóa cuối bằng độ dài giọng thật)
- **Hồ sơ Âm thanh (`ACTIVE_AUDIO_PROFILE`):** `Profile A: Short 9:16` · Entertainment-first Storytelling · nhịp hài hước châm biếm ở `B01–B05`, chuyển nghiêm `[NO-HUMOR ZONE]` ở `B06–B07`.
- **Ngách:** AMN-16_World-Tales-Retold-Vietnamese
- **Ngày lập:** 2026-12-16
- **Cổng chất lượng:** `QG-6` (đồng hành cùng `06_VISUAL_STORYBOARD.md`)
- **Trạng thái:** 🟡 Draft — Hoàn tất kế hoạch 4 lớp dùng `100%` kho có sẵn, chờ Owner chọn Voice ID

---

## 1. Ý đồ Nghe và Diễn tiến Âm thanh

- **Bản sắc và mạch:** Giọng kể chính rõ nét đi đầu (`Profile A`), nhạc nền phiêu lưu cổ dí dỏm vừa phải nâng nhịp ở nửa đầu (`B01–B04`), **cắt hoàn toàn nhạc nền** ở chặng quên mật khẩu (`B05`) để khoảng lặng `0,6–0,9 s` và cú nói *deadpan* nổi bật tự nhiên, rồi đưa chuỗi căng thẳng tối (`BGM-09`) cùng tiếng vó ngựa thật (`SFX-35`) ở `B06–B07` nhằm chốt cliffhanger.
- **Cách dùng:** Mỗi thay đổi nhạc/âm đều đi theo chuyển biến câu chuyện — **tuyệt đối không** nhồi meme sound, robot buzzer, còi hài hay nhạc bi tráng giả tạo (`Anti-Fake-SFX` theo `Voice-Acting-and-Sound-Direction.md`).
- **Nguồn:** `100%` âm thanh nền và Foley lấy từ kho âm thanh chuẩn hóa của dự án (`Docs/Resources/Audio/`), không dùng âm thanh có bản quyền bên thứ ba.
- **Khoảng lặng:**
  - `S02` cuối (`0:10 - 0:11`): lặng `0,25 s` sau *"Và ông quên đúng cái tên đó."* để chốt câu mở màn.
  - `S09` đầu (`0:45 - 0:46`): lặng `0,6–0,9 s` (tắt hẳn nhạc `BGM-23`, giữ `SFX-25` khô) ngay sau khẩu lệnh *"Lúa mạch ơi, mở ra!"* trước câu *"Không có gì xảy ra."*
  - `S11` cuối (`0:58 - 0:59`): lặng `0,3 s` sau *"không có nút quên mật khẩu."* để ngắt hẳn chất hài trước khi vào `B06`.

---

## 2. Kế hoạch Âm thanh 4 Lớp Chi tiết (Four-Layer Audio Plan)

### Lớp 1: Giọng đọc (Voiceover — VO)
<!-- REQUIRED: VO_PARAMS -->
- **Giọng và cách nghe:** Đọc theo `short/vi/05b_VOICE_PRODUCTION.md` (`22` ID `T01..T22`, `1` luồng Single-Stream có `Audio Tags`). Giọng đọc chính **`CHƯA KHÓA`** (chờ Owner chọn `Trọng Nhân` hay `Tung Anh` và cấu hình `K1` hay `K2`). Mức giọng kế hoạch: `-16.0 LUFS` trung bình, đỉnh thực `≤ −1.5 dBTP`, rõ phụ âm đầu/cuối trên loa điện thoại.
- **Ducking:** Khi giọng đọc hoạt động (`signal threshold: -28 dBFS`), nhạc nền (`BGM`) tự động nén mềm xuống `-10 dB` (xuống còn khoảng `-28` đến `-30 dBFS` tương đối dưới lời) và hồi mượt trong `0,45 s` ở các quãng nghỉ giữa beat (trừ đoạn `B05` tắt nhạc hoàn toàn).

### Lớp 2: Nhạc nền, độ liền mạch và điểm chuyển (BGM Track & Reset Plan)
<!-- REQUIRED: BGM_TRACKS_TABLE -->
| Khung thời gian / Chặng | Phân đoạn hoặc Beat | Mã & Tên bản nhạc (`BGM-nn` trong kho) | Vai trò kể chuyện | Mức âm khi không VO | Mức giảm khi có VO (dB tương đối) | Chuyển nhạc (`Transition / Reset`) |
| :---: | :---: | :--- | :--- | :---: | :---: | :--- |
| `0:00 - 0:45` | `B01–B04` (`S01–S08`) | `BGM-23` (`BGM-23_curious-historical-adventure.mp3`) | Tạo không khí truyện cổ ly kỳ pha hóm hỉnh vừa phải trong chặng mở hang & gom vàng | `−20 dBFS` *(kế hoạch)* | Giảm `-10 dB` (`~ −30 dBFS` dưới VO) | Vào mượt `0.2s` sau tiếng mở đầu; **cắt gọn / fade nhanh `0.25s`** tại cuối `T12` trước khoảng lặng `S09` |
| `0:45 - 0:59` | `B05` (`S09–S11`) | `Tắt nhạc` *(chủ ý)* | Nhấn cú hụt `"Không có gì xảy ra"` và tông *deadpan* châm biếm server mà không gây loãng | — | — | Giữ khô với room tone `SFX-25` suốt `14 s` |
| `0:59 - 1:21` | `B06–B07` (`S12–S16`) | `BGM-09` (`BGM-09_tense-build.mp3`) | Dẫn nỗi sợ dâng dần khi băng cướp quay lại và giữ sức căng cliffhanger | `−21 dBFS` *(kế hoạch)* | Giảm `-10 dB` (`~ −31 dBFS` dưới VO) | Lén vào rất thấp từ cuối `S12`, nâng nhẹ dưới `SFX-35`, fade out êm ở `1:20–1:21` |

### Lớp 3: Âm thanh Môi trường & Room Tone (Ambience / Room Tone Bed)
<!-- REQUIRED: AMBIENCE_TABLE -->
| Khung thời gian | Không gian âm thanh | Mã / Tệp âm thanh nguồn | Mức âm lượng | Vai trò kỹ thuật |
| :---: | :--- | :--- | :---: | :--- |
| `0:00 - 1:21` | Nền tĩnh trung tính giữ liên tục cắt ghép | `SFX-25` (`Docs/Resources/Audio/SFX/SFX-25_room-tone-quiet.mp3`) | `−38 dBFS` *(kế hoạch)* | Ngăn cảm giác "chết micro" ở các quãng lặng `0,6–0,9 s` |
| `0:00 - 0:28` & `1:04 - 1:15` | Không khí vách đá ngoài trời / độ vang hang | `SFX-42` (`Docs/Resources/Audio/SFX/SFX-42_mountain-wind.mp3`) | `−34 dBFS` *(kế hoạch)* | Tạo chiều sâu không gian vách đá mà không lấn lời |

### Lớp 4: Danh mục Hiệu ứng Âm thanh Điểm xuyết (SFX Cues — Kiểm bằng `check_stock.py`)
<!-- REQUIRED: SFX_TABLE -->
| Thời điểm / Cụm từ neo | Khớp Shot (`Sxx`) | Mã & Tên hiệu ứng (`SFX-nn`) | Tệp nguồn trong kho (`Docs/Resources/Audio/SFX/`) | Chức năng và nguồn gốc |
| :---: | :---: | :--- | :--- | :--- |
| `0:24` · *"Vừng ơi, mở ra!"* | `S05` | `SFX-41` (`storeroom_door`) | `SFX-41_storeroom-door.mp3` | Tiếng chuyển động đá/cửa nặng trầm ngắn gợi mở cửa hang; mức `-22 dBFS` |
| `0:29` · *"cánh cửa đá khép lại..."* | `S06` | `SFX-41` (`storeroom_door`) | `SFX-41_storeroom-door.mp3` | Cắt gọn nửa sau để tạo cảm giác cửa đá đóng sập phía sau; mức `-20 dBFS` |
| `0:45` · Sau `T12` | `S09` | `Khoảng lặng chiến lược` | `SFX-25_room-tone-quiet.mp3` | Cắt toàn bộ nhạc & VO `0,6–0,9 s` theo Silence Map của `05_SCRIPT.md` |
| `0:50` & `0:55` · Thẻ từ sai & lỗi | `S10`, `S11` | `SFX-04` (`tick_card`) | `SFX-04_tick-card.mp3` | Một tiếng tick gỗ/thẻ cực gọn báo nhịp hiện nhãn chữ (không dùng tiếng bíp robot giả) |
| `1:02` · Chuyển nghiêm `B06` | `S12` | `SFX-48` (`focus_breath`) | `SFX-48_focus-breath.mp3` | Điểm thở chuyển tông nhẹ sang `[NO-HUMOR ZONE]` (`-28 dBFS`) |
| `1:06` · Sau *"tiếng vó ngựa."* | `S13` | `SFX-35` (`hooves_bridge`) | `SFX-35_hooves-bridge.mp3` | Tiếng vó ngựa thật vọng dần lên sau câu `T19`, không lấn câu đọc (`-20` -> `-16 dBFS`) |
| `1:09` · *"Băng cướp đã trở về."* | `S14` | `SFX-12` (`hit_low`) | `SFX-12_hit-low.mp3` | Một cú trầm đơn giữ độ nặng cho câu chốt nguy hiểm (`-22 dBFS`) |

### 2b. Danh mục Âm thanh Cần Tạo Mới (`Sounds to Create`)
| Mã dự kiến | Shot (`Sxx`) | Độ dài (giây) | Mô tả / Prompt chi tiết để tạo mới | Trạng thái |
| :---: | :---: | :---: | :--- | :---: |
| `[Không có — 100% dùng kho có sẵn]` | — | — | Mọi BGM, Ambience và SFX đều đã xác minh có tệp thật trong `Docs/Resources/Audio/` | 🟢 Đủ trong kho |

---

## 3. Chuẩn Kỹ thuật Trộn Âm Xuất bản (Mastering Specifications — `RULE-06-AUDIO-STANDARD`)

<!-- REQUIRED: MASTERING_SPECS_TABLE -->
| Kênh | Kế hoạch và đơn vị | Kiểm tra cần làm | Kết quả đo/nghe nếu có |
| :--- | :--- | :--- | :--- |
| Giọng | `-16.0 LUFS` (integrated trên phần lời), `≤ −1.5 dBTP` | Nghe kiểm từng đoạn `T01..T22` trên loa điện thoại; xác nhận không dính từ hoặc mất dấu thanh tiếng Việt | `[Chưa có file — chờ Owner chọn Voice ID]` |
| Nhạc, môi trường và SFX | `BGM`: `−20` đến `−31 dBFS` (sau ducking); `Ambience`: `−34` đến `−38 dBFS`; `SFX`: `−16` đến `−28 dBFS` | Kiểm khoảng lặng `S09` cắt sạch đuôi vang `BGM-23`, `SFX-35` không che chữ `T19–T20` | `[Kế hoạch — đo trên VP-046_vi]` |
| Tổng thể xuất bản | `−14.0 LUFS integrated (±1.0 LUFS)`, `≤ −1.5 dBTP` (`pack.json` `AMN-16`) | Chạy `vidkit` đo thật đầu ra MP4 ở Tầng 8 và ghi kết quả thật vào `08_FINAL_QC.md` | `[Chờ bản xuất VP-046_vi]` |
