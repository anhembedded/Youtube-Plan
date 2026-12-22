# 06b — Thiết kế Âm thanh Điện ảnh Hà Nội `1930` (`SC-01..07` Spike) · Làm Đĩ · Bản dài 16:9

- **Video:** Làm Đĩ (`lam-di-vu-trong-phung`) · **Phạm vi:** Spike `SC-01..07` (`T001–T033`, **`258,91 s` = `4:18,91`** đo thật)
- **Nguyên tắc áp dụng:** **`Sonic World-Building`** (`rules/03_STYLE_GUIDE.md §2`) — **tuyệt đối không** dùng nhạc bảo tàng/Chiến tranh Lạnh cũ lệch bối cảnh; toàn bộ `BGM` & `Ambience` chủ đạo được tạo riêng đúng chất **Hà Nội `1930` thời Pháp thuộc**.
- **Liên kết:** [05b_VOICE_PRODUCTION.md](05b_VOICE_PRODUCTION.md) · [06_VISUAL_STORYBOARD.md](06_VISUAL_STORYBOARD.md) · [BGM README](../../../../../../../Docs/Resources/Audio/BGM/README.md) · [SFX README](../../../../../../../Docs/Resources/Audio/SFX/README.md)
- **Đích âm lượng:** `-14,0 LUFS`, true peak `≤ -1,0 dBTP` · **Cổng:** `QG-6` (Spike `SC-01..07`)

---

## 1. Kế hoạch `4` Lớp Âm thanh (*Voice-First + Cinema Hanoi 1930*)

1. **Lớp 1 — Giọng đọc (`VO`, `-14 LUFS` chuẩn):** `33` file `.mp3` đo thật tại `voice/T001..T033*.mp3` (`Minh Khôi`, `Ngọc Huyền`, `Hoàng Sơn`, `Ms Quin`). Riêng **`T011` (`59,84–69,44 s`, phá tường thứ 4)**: **tắt room tone/reverb (`dry`, `close-mic`)** để giọng đứng sát tai khán giả.
2. **Lớp 2 — Không khí nền thời kỳ (`Period Ambience`):**
   - `SFX-69_hanoi-1930-night-street-clogs.mp3` (`S01–S02`, đêm phố cổ ẩm, *guốc mộc* xa, chuông *xe kéo*)
   - `SFX-73_schoolyard-distant-whispers.mp3` (`S06`, rì rào sân trường xa không lời rõ chữ)
   - `SFX-72_wooden-room-night-crickets.mp3` (`S07`, đêm tĩnh ngoài cửa chớp gỗ, dế rỉ rả dịu)
   - `SFX-32_clock-tick-slow.mp3` (`S04`, đồng hồ quả lắc nhà ông phán)
   - `SFX-25_room-tone-quiet.mp3` (`T011` phá tường thứ 4 & `T023` mũi kim khựng)
3. **Lớp 3 — Nhạc nền Hà Nội `1930` (`BGM` gốc `eleven_music_v2_5`, cắt `< 50 Hz`, dìm `1–2,5 kHz`):**
   - **`BGM-35_hanoi-1930-red-lantern-noir.mp3`** (`S01–S02`, `0,00 → 54,28 s`, **tắt gọn trước `T010`**; tái dùng siêu nhỏ `-23 dB` ở `S07` `221,64 → 258,91 s`)
   - **`HARD MUTE` ở `T011` (`59,24 → 70,29 s`)**
   - **`BGM-36_hanoi-1930-school-courtyard.mp3`** (`S03` `70,29 → 101,13 s`, **cut cứng trước đồng hồ `S04`**)
   - **`BGM-37_hanoi-1930-au-hoa-parlor-satire.mp3`** (`S04–S06`, `102,4 → 220,79 s`, hạ `-6 dB` ở `T023`, fade-out `217–221 s`)
4. **Lớp 4 — Foley & điểm nhấn (`SFX`, không *laugh track*):** `SFX-41`, `SFX-48`, `SFX-28`, `SFX-04`, `SFX-70`, `SFX-71`.

---

## 2. Bản đồ Cue (`AC-01` đến `AC-15` — `100%` File Có Thật Trong Kho)

| Cue ID | Shot | Mốc (`s`) / Anchor | File kho thật | Vai trò & Mix | Trạng thái |
| :--- | :---: | :--- | :--- | :--- | :---: |
| **`AC-01`** | `S01–S02` | `0,00 → 54,28` (`T001–T009`) | `BGM-35_hanoi-1930-red-lantern-noir.mp3` | Phố đèn đỏ Hà Nội `1930` (đĩa than, *đàn nguyệt*, bass trầm); `-19 dB` dưới VO, hạ `-4 dB` ở `T005–T009`, tắt gọn trước `T010` | **Có sẵn (mới tạo `2026-12-22`)** |
| **`AC-02`** | `S01–S02` | `0,00 → 53,0` (nền xa) | `SFX-69_hanoi-1930-night-street-clogs.mp3` | Không khí phố ẩm, *guốc mộc*, chuông *xe kéo* xa; `-28 dB`, **`HARD MUTE` trước `T010`** | **Có sẵn (mới tạo `2026-12-22`)** |
| **`AC-03`** | `S01` | `11,81` (`T002`, *"Cánh cửa gỗ vừa hé mở"*) | `SFX-41_storeroom-door.mp3` | Cửa gỗ nặng hé mở; `-24 dB`, cắt đuôi gọn `1,8 s` | **Có sẵn** |
| **`AC-04`** | `S01` | `16,30` (`-0,27 s` trước `T003`) | `SFX-48_focus-breath.mp3` | Tối viền + nhấn sững gọi `"Huyền?"`; `-30 dB` | **Có sẵn** |
| **`AC-05`** | `S02` | `39,80` (`T008`, *"đặt lên bàn một cuốn vở"*) | `SFX-28_paper-rustle.mp3` | Đặt/mở cuốn vở; `-26 dB` | **Có sẵn** |
| **`AC-06`** | `S03` | `59,24 → 70,29` (**`T011` phá tường thứ 4**) | `SFX-25_room-tone-quiet.mp3` | **`HARD MUTE` toàn bộ âm `1930`**; room tone `-38 dB` để `Minh Khôi` đứng sát tai | **Có sẵn** |
| **`AC-07`** | `S03` | `59,84` (`T011`, mở thẻ `Một nửa sự thật ≠ Sự thật`) | `SFX-04_tick-card.mp3` | Bật thẻ chữ; `-22 dB` | **Có sẵn** |
| **`AC-08`** | `S03` | `70,29 → 101,13` (`T012–T016`) | `SFX-28_paper-rustle_take2.mp3` + `SFX-70_vintage-bronze-school-bell.mp3` + `BGM-36_hanoi-1930-school-courtyard.mp3` | Lật trang → chuông đồng trường xưa `T012` → nhạc *đàn tranh*/piano `BGM-36` (`-20 dB`); thả nhịp chuông `SFX-70` lần 2 ở `T016` (`99,0 s`) rồi **cut cứng tại `101,8 s`** | **Có sẵn (mới tạo `2026-12-22`)** |
| **`AC-09`** | `S04` | `101,98 → 143,0` (`T017–T020`) | `SFX-32_clock-tick-slow.mp3` | Cut đối lập âm thanh vào nhà ông phán; đồng hồ quả lắc `-30 dB` dưới VO | **Có sẵn** |
| **`AC-10`** | `S04–S06` | `102,4 → 220,79` (`T017–T030`) | `BGM-37_hanoi-1930-au-hoa-parlor-satire.mp3` | *Âu hóa nửa mùa* (*accordion* Pháp + đàn gảy Việt); `-20 dB`, **hạ `-6 dB` ở `T023`**, fade-out `217–221 s` | **Có sẵn (mới tạo `2026-12-22`)** |
| **`AC-11`** | `S04` | `109,50` (`T018`) & `131,00` (`T020`) | `SFX-04_tick-card.mp3` | Bật `2` thẻ chú thích góc (`Ông phán`, `Âu hóa nửa mùa`); `-23 dB` | **Có sẵn** |
| **`AC-12`** | `S05` | `159,56 → 164,65` (`T023`, mũi kim khựng) & `180,2` (`T027`, *"kéo cắt chỉ kêu tách"*) | `SFX-25_room-tone-quiet.mp3` + `SFX-71_sewing-scissors-snip.mp3` | Lặng nén ở `T023` (`-38 dB`) → tiếng kéo cắt chỉ khô `SFX-71` (`-24 dB`) đúng chữ *“tách”* `T027` | **Có sẵn (mới tạo `2026-12-22`)** |
| **`AC-13`** | `S06` | `189,57 → 210,0` (`T028–T029`) | `SFX-73_schoolyard-distant-whispers.mp3` | Tiếng rì rào & cười khẽ xa sân trường; `-30 dB` (không át VO) | **Có sẵn (mới tạo `2026-12-22`)** |
| **`AC-14`** | `S07` | `221,64 → 258,91` (`T031–T033`) | `SFX-72_wooden-room-night-crickets.mp3` + `BGM-35_hanoi-1930-red-lantern-noir.mp3` | Dế đêm ngoài cửa chớp gỗ (`-32 dB`) + lặp chủ đề `BGM-35` cực nhỏ (`-23 dB`, fade-out `2,0 s` cuối) | **Có sẵn (mới tạo `2026-12-22`)** |
| **`AC-15`** | `S07` | `229,50` (`T031`, *"tiếng cánh cửa cài then lạch cạch"*) | `SFX-41_storeroom-door_take2.mp3` | Cửa gỗ xa khép lại — **rất khẽ `-32 dB`**, kiềm chế, không gợi dục | **Có sẵn** |

---

## 3. Kiểm tra Điểm chuyển & `§3b`

- **Không còn SFX thiếu cho `SC-01..07`!** (`0` mục chờ tạo thêm).
- **Điểm chuyển bắt buộc nghe `1×` khi dựng spike:**
  1. `0,00 → 16,57 s`: độ điện ảnh của **`BGM-35` + `SFX-69` (guốc mộc/xe kéo) + `SFX-41` (cửa mở)** dưới giọng `Minh Khôi`.
  2. `59,24 s` (`T010 → T011`): cú **`HARD MUTE`** vào phá tường thứ 4 rồi bật lại chuông trường **`SFX-70` + `BGM-36`** ở `70,29 s`.
  3. `101,98 s` (`T016 → T017`): cú cut cứng từ `BGM-36` + chuông trường sang đồng hồ quả lắc **`SFX-32`** + châm biếm *Âu hóa* **`BGM-37`**.
  4. `180,2 s` (`T027`): tiếng kéo cắt chỉ **`SFX-71`** khớp đúng nhịp chữ *“tách”*.
  5. `221,64 s` (`T030 → T031`): độ êm của dế đêm **`SFX-72` + `BGM-35` nhỏ**, giữ tuyệt đối nghiêm/an toàn.
