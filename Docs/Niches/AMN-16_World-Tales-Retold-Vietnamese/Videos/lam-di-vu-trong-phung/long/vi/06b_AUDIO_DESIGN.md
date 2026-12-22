# 06b — Thiết kế Âm thanh Điện ảnh Hà Nội `1930` (`SC-01..07` Spike) · Làm Đĩ · Bản dài 16:9

- **Video:** Làm Đĩ (`lam-di-vu-trong-phung`) · **Phạm vi:** Spike `SC-01..07` (`T001–T033`, **`258,91 s` = `4:18,91`** đo thật)
- **Nguyên tắc áp dụng:** **`Sonic World-Building`** (`rules/03_STYLE_GUIDE.md §2`) + **Đồng đạo diễn âm thanh (`direct-comic-audio`, `2026-12-22`)** — âm thanh kể chuyện và mang ẩn ý (`subtext`) **cùng** hình ảnh, **không** chạy theo kiểu minh họa lại từ khóa trong thoại.
- **Liên kết:** [05b_VOICE_PRODUCTION.md](05b_VOICE_PRODUCTION.md) · [06_COMIC_PAGE_DIRECTION.md](06_COMIC_PAGE_DIRECTION.md) · [06_VISUAL_STORYBOARD.md](06_VISUAL_STORYBOARD.md) · [BGM README](../../../../../../../Docs/Resources/Audio/BGM/README.md) · [SFX README](../../../../../../../Docs/Resources/Audio/SFX/README.md)
- **Đích âm lượng:** `-14,0 LUFS`, true peak `≤ -1,0 dBTP` · **Cổng:** `QG-6` (Spike `SC-01..07`)

---

## 1. Phân tích Âm thanh (đồng bộ cùng phân tích cảnh trước khi đặt cue)

- **Bổ sung / phản biện / giấu (`Subtext / Counterpoint / Withhold`):**
  - **`PG01–PG02`:** Tiếng *guốc mộc* & *xe kéo* xa (`SFX-69`) không chỉ tả phố đêm, mà tạo **sự vô tình của người ngoài** đối lập với cú sốc bên trong cánh cửa.
  - **`PG03` (`T010–T011`):** Giọng Huyền vang qua **L-cut** trên lớp học nắng trống (`Counterpoint`); rồi **`HARD MUTE` ở `T011`** rút sạch mọi lớp thời `1930` để phơi trần khoảng cách giữa ảo giác và sự thật.
  - **`PG04`:** Nhịp đồng hồ quả lắc (`SFX-32`) + nhạc *Âu hóa* châm biếm (`BGM-37`) biến phòng khách lộng lẫy thành **nhà tù lễ giáo có nhịp đếm**.
  - **`PG05` (`T023` & `T027`):** Thay vì tiếng mẹ quát, **sự im lặng nén (`SFX-25`) rồi tiếng kéo cắt chỉ khô (`SFX-71`)** mới là câu trả lời lạnh lùng nhất.
  - **`PG07`:** Không sến sẩm — chỉ để dế đêm dịu (`SFX-72`) và lặp chủ đề `BGM-35` ở `-23 dB`, kết nối nỗi thao thức tuổi trẻ với cánh cửa đèn đỏ ở `PG01`.
- **Cấm lặp thoại (`Audio Redundancy Ban`):**
  - **Không** thêm tiếng mưa rơi rầm rộ đè thoại `T001`, **không** thêm tiếng gió rít hoạt hình, **không** thêm tiếng *"rơi mũ bộp"* hay tiếng khóc/thút thít giả, **không** chèn *laugh track* hay tiếng cười chế nhạo ở `PG04`/`PG06`.
- **Motif & không gian `establishing`:** Mỗi slide toàn cảnh `PG0n_establishing_16x9.webp` (`2–4 s`) mở âm không gian **trước** lời dẫn để tai định vị không gian vật lý (`phố đêm` → `phòng đèn dầu` → `lớp học nắng` → `phòng khách đồng hồ` → `hiên nhà chiều` → `sân trường` → `hành lang đêm`). Hai motif lặp xuyên spike: **`SFX-41` (cửa gỗ)** ở `PG01` và `PG07` (khác hẳn nghĩa: mở ra sốc vs khép lại cô độc) và **`BGM-35`** ở `PG01–02` → `PG07` (`-23 dB`, gợi điềm báo vòng lặp).
- **Khoảng lặng mạnh nhất:** `T011` (`59,24 → 70,29 s`, `HARD MUTE` hoàn toàn) và `T023` (`159,56 → 164,65 s`, rút `BGM-37` `-6 dB` khi mũi kim dừng).

---

## 2. Kế hoạch `4` Lớp Âm thanh (*Voice-First + Cinema Hanoi 1930*)

1. **Lớp 1 — Giọng đọc (`VO`, `-14 LUFS` chuẩn):** `33` file `.mp3` đo thật tại `voice/T001..T033*.mp3` (`Minh Khôi`, `Ngọc Huyền`, `Hoàng Sơn`, `Ms Quin`). Riêng **`T011` (`59,84–69,44 s`)**: tắt reverb/room tone (`dry`, `close-mic`).
2. **Lớp 2 — Không khí nền thời kỳ (`Period Ambience`):** `SFX-69` (`S01–S02`), `SFX-32` (`S04`), `SFX-25` (`T011` & `T023`), `SFX-73` (`S06`), `SFX-72` (`S07`).
3. **Lớp 3 — Nhạc nền Hà Nội `1930` (`BGM` gốc `eleven_music_v2_5`, cắt `< 50 Hz`, dìm `1–2,5 kHz`):** `BGM-35` (`S01–S02` + motif nhỏ `S07`), `HARD MUTE` (`T011`), `BGM-36` (`S03` `T012–T016`), `BGM-37` (`S04–S06`, loop mượt khi dựng `AC-10`).
4. **Lớp 4 — Điểm nhấn tiết chế (`SFX`, không *laugh track*):** `SFX-41`, `SFX-48`, `SFX-28`, `SFX-04`, `SFX-70`, `SFX-71`.

---

## 3. Bản đồ Cue (`AC-01` đến `AC-15` — `100%` File Có Thật Trong Kho)

| Cue ID | Shot / Page | Mốc (`s`) / Anchor | File kho thật | Vai trò kể chuyện & Mix | Trạng thái |
| :--- | :---: | :--- | :--- | :--- | :---: |
| **`AC-01`** | `S01–S02` / `PG01–02` | `0,00 → 54,28` (`T001–T009`, gồm `PG01-EST`/`PG02-EST`) | `BGM-35_hanoi-1930-red-lantern-noir.mp3` | Định vị phố đèn đỏ Hà Nội `1930`; `-19 dB` dưới VO, hạ `-4 dB` ở `T005–T009`, **tắt gọn trước `T010`** | **Có sẵn** |
| **`AC-02`** | `S01–S02` / `PG01–02` | `0,00 → 53,0` (nền xa) | `SFX-69_hanoi-1930-night-street-clogs.mp3` | *Supplement:* thế giới bên ngoài vô tình (guốc mộc, xe kéo xa); `-28 dB`, **`HARD MUTE` trước `T010`** | **Có sẵn** |
| **`AC-03`** | `S01` / `PG01-B` | `11,81` (`T002`, mở ô mũ rơi) | `SFX-41_storeroom-door.mp3` | Motif cửa gỗ (mở ra cú sốc); `-24 dB`, cắt đuôi gọn `1,8 s` | **Có sẵn** |
| **`AC-04`** | `S01` / `PG01-A` | `16,30` (`-0,27 s` trước `T003`) | `SFX-48_focus-breath.mp3` | Dồn tiêu điểm về gương mặt Huyền trước tiếng gọi `"Huyền?"`; `-30 dB` | **Có sẵn** |
| **`AC-05`** | `S02` / `PG02-C` | `39,80` (`T008`, mở ô cuốn vở) | `SFX-28_paper-rustle.mp3` | Đặt vật chứng tự kể xuống bàn; `-26 dB` | **Có sẵn** |
| **`AC-06`** | `S03` / `PG03-EST` | `59,24 → 70,29` (**`T011` phá tường thứ 4**) | `SFX-25_room-tone-quiet.mp3` | **Khoảng lặng mạnh nhất (`HARD MUTE`):** cắt sạch âm `1930`, room tone `-38 dB` để `Minh Khôi` đứng sát tai | **Có sẵn** |
| **`AC-07`** | `S03` / `PG03-EST` | `59,84` (`T011`, thẻ `Một nửa sự thật ≠ Sự thật`) | `SFX-04_tick-card.mp3` | Bật thẻ chữ sắc gọn; `-22 dB` | **Có sẵn** |
| **`AC-08`** | `S03` / `PG03-A..C` | `70,29 → 101,13` (`T012–T016`) | `SFX-28_paper-rustle_take2.mp3` + `SFX-70_vintage-bronze-school-bell.mp3` + `BGM-36_hanoi-1930-school-courtyard.mp3` | Trả màu lớp học bằng lật trang + chuông đồng `T012` → `BGM-36` (`-20 dB`); chuông lần 2 ở `99,0 s` rồi **cut cứng `101,8 s`** | **Có sẵn** |
| **`AC-09`** | `S04` / `PG04-EST..C` | `101,98 → 143,0` (`T017–T020`) | `SFX-32_clock-tick-slow.mp3` | *Counterpoint:* nhịp đếm gò bó sau bức tường sang trọng nhà ông phán; `-30 dB` dưới VO | **Có sẵn** |
| **`AC-10`** | `S04–S06` / `PG04–06` | `102,4 → 220,79` (`T017–T030`) | `BGM-37_hanoi-1930-au-hoa-parlor-satire.mp3` | Châm biếm *Âu hóa nửa mùa* (`-20 dB`); **loop mượt qua `102,4–220,79 s`**, hạ `-6 dB` ở `T023`, fade-out `217–221 s` | **Có sẵn** |
| **`AC-11`** | `S04` / `PG04` | `109,50` (`T018`) & `131,00` (`T020`) | `SFX-04_tick-card.mp3` | Bật `2` thẻ chú thích góc (`Ông phán`, `Âu hóa nửa mùa`); `-23 dB` | **Có sẵn** |
| **`AC-12`** | `S05` / `PG05-B..C` | `159,56 → 164,65` (`T023`) & `180,2` (`T027`) | `SFX-25_room-tone-quiet.mp3` + `SFX-71_sewing-scissors-snip.mp3` | *Show, Don't Tell bằng âm:* lặng nén `-38 dB` lúc kim khựng → **1 tiếng kéo cắt chỉ khô `-24 dB` trả lời thay mẹ** | **Có sẵn** |
| **`AC-13`** | `S06` / `PG06-EST..M` | `189,57 → 210,0` (`T028–T029`) | `SFX-73_schoolyard-distant-whispers.mp3` | Nhịp rì rào xa nhấn thêm vẻ đứng ngoài của Huyền; `-30 dB` | **Có sẵn** |
| **`AC-14`** | `S07` / `PG07-EST..B` | `221,64 → 258,91` (`T031–T033`) | `SFX-72_wooden-room-night-crickets.mp3` + `BGM-35_hanoi-1930-red-lantern-noir.mp3` | Dế đêm `-32 dB` + motif `BGM-35` cực nhỏ `-23 dB` (fade-out `2,0 s` cuối) | **Có sẵn** |
| **`AC-15`** | `S07` / `PG07-A` | `229,50` (`T031`, cửa khép xa) | `SFX-41_storeroom-door_take2.mp3` | Motif cửa gỗ (đảo nghĩa sang cô độc, kín đáo); `-32 dB` | **Có sẵn** |

---

## 4. Điểm chuyển bắt buộc nghe `1×` khi dựng spike

1. `0,00 → 16,57 s`: `PG01-EST → PG01-A/B` (`BGM-35` + `SFX-69` + `SFX-41` cửa mở đúng `11,81 s`).
2. `54,28 → 70,29 s`: `L-cut` `T010` → **`HARD MUTE` `T011`** → trả màu chuông trường `SFX-70` + `BGM-36`.
3. `101,98 s`: cut cứng từ `BGM-36` sang `SFX-32` + loop mượt `BGM-37` (`AC-10`).
4. `159,56 s` & `180,2 s`: độ nén lặng `T023` + cú kéo `SFX-71` khớp đúng chữ *“tách”*.
5. `221,64 → 258,91 s`: dế đêm `SFX-72` + `BGM-35` nhỏ + then cửa xa `SFX-41` (`-32 dB`), giữ tuyệt đối tiết chế.
