# 06b — Audio Design · *Làm Đĩ* (`AMN-16`, bản dài `16:9`)

> **Đồng bộ `2026-12-29` (nguồn duy nhất cho thiết kế âm thanh `AMN-16` bản dài):**
> - **Thượng nguồn:** [05_SCRIPT.md](05_SCRIPT.md) (`21` cảnh + `Epilogue 60,0 s`, **`785` `T-ID`**, **`117` block `[HÌNH/ÂM]` truyện thật** + `10` dòng `PRODUCTION TAKE` `SC-01..SC-09`; lưu ý cục bộ `T048`/`T083.07` sửa câu chữ nhỏ chưa commit, không đổi `T-ID`/âm thanh), [05b_VOICE_PRODUCTION.md](05b_VOICE_PRODUCTION.md) (`19` giọng thật / `27` nhãn vai trong `voices.json`, thông số tạo giọng xem `05b`; `NGƯỜI DẪN` chậm `90%`; `5` câu hook `SC-01` chờ duyệt thu lại), [06_COMIC_PAGE_DIRECTION.md](06_COMIC_PAGE_DIRECTION.md) (`166` `KF` + `10` `END` + `51` nhịp `SC-01`), và [06_VISUAL_STORYBOARD.md](06_VISUAL_STORYBOARD.md).
> - **Đồng bộ `subframes/` (`1,372` nhịp `SC-02..SC-20`, tổng `1,423` nhịp / `7,314.63 s` đo thật chưa tính `Epilogue 60,0 s`):** [SC02-05.md](subframes/SC02-05.md) *(lưu ý `SC-02` còn bảng 8 cột cũ; `SC-03..SC-05` đã nâng 11 cột `BP-05`)*, [SC06-09.md](subframes/SC06-09.md), [SC10-12.md](subframes/SC10-12.md), [SC13-15.md](subframes/SC13-15.md), [SC16-20.md](subframes/SC16-20.md). File `06b` này giữ vai trò nguồn duy nhất cho cue âm thanh (không nhân bản cột âm sang 5 file `subframes/`).
> - **Quy chuẩn kênh & kho chung:** [`pack.json`](../../../../pack.json) (`−14.0 LUFS`, `−1.5 dBTP`, `bed_below_db: [10, 30]`), [Voice-Acting-and-Sound-Direction.md](../../../../Channel/Voice-Acting-and-Sound-Direction.md), [BGM/README.md](../../../../../../Resources/Audio/BGM/README.md), [SFX/README.md](../../../../../../Resources/Audio/SFX/README.md), [Outro/README.md](../../../../../../Resources/Audio/Outro/README.md) (`AMN-16` **chưa** có `OUTRO-nn` riêng — **cấm** dùng `OUTRO-01` của `AMN-8`).
> - **Kiểm chứng kho stock (`2026-12-29`):** `check_stock.py` (`--format long --lang vi`, lệnh chuẩn tại tài liệu công cụ dựng) → **exit `0`**, **`57 codes, 0 missing and not declared new`** (`8` `BGM` + `43` `SFX` đang dùng + `5` `SFX` dự phòng/ứng viên + `1` `OUTRO-01` nhắc cấm dùng; công cụ chỉ quét `06_VISUAL_STORYBOARD.md` & `06b_AUDIO_DESIGN.md`, không quét `subframes/*.md`).
>
> *Thay thế hoàn toàn bản cũ `2026-12-23` (`64` cảnh, stock `pending`) và cập nhật bổ sung từ bản `2026-12-29 00:19` (đo `LUFS` thật từng file, đồng bộ `subframes/`, bổ sung `BGM` arc, `PoA`/`Worldizing`, EQ `1–4 kHz` pocket, `DM&E` stems và `GAP-09..10`).*

## 0. Khóa âm thanh điện ảnh, `PoA` / *Worldizing*, `1–4 kHz` Pocket & `DM&E`

- **Chuẩn xuất toàn video (ưu tiên [`pack.json`](../../../../pack.json)):** **`−14.0 LUFS` integrated**, **True Peak `≤ −1.5 dBTP`** (chặt hơn trần web chung `−1.0 dBTP`), `bed_below_db: [10, 30]`, kiểm tra gập mono & loa điện thoại trước khi duyệt. Báo cáo `LRA` đo thật sau khi render.
- **4 lớp & mục tiêu hiệu dụng đo thật (`LUFS` — bỏ toàn bộ offset dB tĩnh cũ):**
  1. **Voice (lớp chính):** lấy median `LUFS` của **`NGƯỜI DẪN`** (`Ngoc Ngan`, `90%` tốc độ) làm mốc; chuẩn hóa toàn bộ `12` vai thoại về mốc (giữ `~50%` chênh lệch từng clip để giữ thì thầm/gắt). Đo và xuất bảng trước–sau khi mix.
  2. **Ambience bed (chạy xuyên cut):** **`−36…−40 LUFS`** hiệu dụng (mưa/đám đông/phố **`−34…−36 LUFS`**); J-cut vào trước hình **`1,0–1,5 s`**, L-cut đuôi **`1,0–1,5 s`**, fade **`~1,4 s`**. Cấm chỉ chạy establishing `2–4 s` rồi tắt. Vùng lặng giữ room tone **`−42…−46 LUFS`**; **im tuyệt đối chỉ ở `Epilogue` sau chữ cuối / mốc đen cuối phim**.
  3. **Foley vật chứng / hành động:** đỉnh **`−28…−32 LUFS`** hiệu dụng. Phủ đủ mọi hành động cận trong `06` **và `subframes/*.md`** (cửa/then, mũ rơi, giấy/thư/báo, kéo vải, chén đũa, nhẫn, guốc, đồng hồ, ô tô, vở/nhật ký, quạt trần, trường đua, thuốc lào).
  4. **Diegetic music & Score:** diegetic **`−32…−36 LUFS`** (muffled qua tường/rèm/cửa); score **sidechain-duck dưới thoại** (mục tiêu **`−34…−38 LUFS`** khi có VO, hạ thêm `2–3 dB` ở cảnh mưa/tiệc cưới; không vượt `bed_below_db`). **Công thức bắt buộc:** `gain_db = LUFS mục tiêu − LUFS file đo thật` *(lớp thấp hơn voice `> 40 dB` coi như mất tiếng).*
- **Điểm nghe (`PoA`), Phối cảnh âm thanh & *Worldizing*:**
  - **`PoA` (Point of Audition):** đi theo góc nhìn/trạng thái tâm lý của camera (vd: cảnh đêm đèn đỏ nghe thế giới qua tai Huyền/Quý trong phòng kín; cảnh `SC-12` tại cú đánh/bất tỉnh `T233` nghe sự im lặng nặng đặc như tai Huyền ù đi).
  - **Khoảng cách theo cỡ cảnh:** `WS`/`MLS` có reverb phòng nhẹ & lùi `2–4 dB` phần high-mid; `CU`/`ECU` vật chứng (giấy, nhẫn, kéo, đồng hồ) thu khô & rõ chi tiết hơn.
  - ***Worldizing* nhạc diegetic:** `SFX-96` (jazz đèn đỏ), `BGM-43` (nhạc cưới ngoài sảnh khi vào phòng tân hôn), `BGM-44` (đĩa kèn parlor), `GAP-02` (violon biệt thự Tân) phải qua LPF (`~1.2–2.2 kHz` khi đóng cửa/qua rèm) + early reflections ngắn — không dán khô phẳng như nhạc nền.
- **Khoét tần số thoại (`1–4 kHz` pocket):** đặt EQ cắt **`2–4 dB`** quanh **`1–3.5 kHz`** trên bus `BGM`/`AMB` khi có thoại (chỉ duck volume không đủ chống đè chữ), kèm HPF `50–80 Hz` tránh ù sub-bass.
- **Kiến trúc tách `DM&E` stems (phục vụ tái bản `VI` / `EN` / `JA`):** xuất song song **`D`** (Dialogue), **`M`** (Music: `BGM` + diegetic music), **`E`** (Effects: ambience + Foley) để tái dùng nền **`M&E`** sạch khi lồng tiếng ngôn ngữ khác.
- **Nguồn âm nhìn thấy phải nghe thấy (`AV Matrix`):** mưa/nền ướt, tiệc cưới, phòng nhảy, trường đua, tàu/ô tô, cửa/tách/nhẫn/kéo/vở/thuốc lào/quạt trần đều phải có cue thật hoặc ghi rõ `intentional silence` kèm lý do.
- **Vùng không đùa `[NO-HUMOR ZONE]`:** `SC-08` (từ `T144`), `SC-12`, `SC-14`, `SC-16`, `SC-18`, `SC-19` — cấm nhạc đùa/trào phúng, cấm sting rẻ.


### 0b. Routing `DM&E`, Sidechain, EQ `1–3.5 kHz` & Khung bảng `LUFS` giọng đọc

| Bus / Stem | Thành phần đi vào | Xử lý khởi điểm khi mix *(đo & tinh chỉnh bằng tai sau khi dựng)* | Xuất riêng cho `EN`/`JA` |
| :--- | :--- | :--- | :--- |
| **`D` (Dialogue)** | Toàn bộ `27` nhãn vai (`19` giọng thật trong `voices.json`) | HPF `75–80 Hz`; chuẩn hóa mọi vai về median `LUFS` của **`NGƯỜI DẪN`** (giữ `~50%` độ lệch từng clip); không nén quá tay làm mất hơi thở | Không đưa vào `M&E` |
| **`M` (Music)** | `BGM-35..37, 39, 43..45` + **`GAP-02`** (violon) + lớp jazz nghẹt của `SFX-96`/`SFX-81` | HPF `50 Hz`; EQ cắt **`2–4 dB`** (`Q ≈ 1.0–1.5`) tại **`1–3.5 kHz`** khi có thoại; sidechain từ bus `D` (`ratio ~3:1`, `attack ~25 ms`, `release ~300–450 ms`); *worldize* LPF `1.2–2.2 kHz` cho nhạc diegetic qua vách/cửa | Giữ trong `M&E` |
| **`E` (Effects)** | Ambience bed, Foley vật chứng, `SFX-80/82/83/84/85` (Epilogue), `GAP-01/03..11` | HPF `60–80 Hz` cho nền ồn; cắt nhẹ `2–3 dB` vùng `1.5–3 kHz` ở bed mưa/đám đông (`SFX-86..90, 93, 97, 100`) khi đè chữ; transient limiter riêng cho Foley đỉnh cao (`SFX-80/82/101`) | Giữ trong `M&E` |

- **Bảng chuẩn hóa `LUFS` `19` giọng thật (`voices.json` — *chờ đo từ `durations.json` sau khi hoàn tất `785` WAV*):** `NGƯỜI DẪN` (mốc median: `TBD LUFS`), `HUYỀN` / `HUYỀN · ĐỌC NHẬT KÝ`, `QUÝ`, `MẸ HUYỀN`, `CHA HUYỀN`, `BÀ HAI`, `LƯU`, `BẠN TRỌ`, `KIM`, `TÂN`, `BÀ CHỦ` / `BÀ CHỦ HÀ NỘI`, `BÀ CHỦ SÀI GÒN`, `BẠN GÁI` / `BẠN GÁI CŨ` / `NGÂN`, `VỢ NGƯỜI KỂ`, `DUYÊN`, `NGƯỜI HẦU`, `KHÁCH` / `KHÁCH HÀ NỘI`, `KHÁCH GIẢNG LUÂN LÝ` / `CHỦ KÊNH`, `KHÁCH LÀM THƠ` / `THẦY THUỐC` / `GIÁO SƯ KHIÊU VŨ` → điền `LUFS gốc / gain_db / LUFS sau mix` trước khi xuất bản cuối.

## 1. Kho `BGM` / `SFX` thật & số đo `LUFS` (`ffmpeg ebur128`, `2026-12-29`)

### 1a. Nhạc nền (`8` bài thật trong `Docs/Resources/Audio/BGM/`)

| Mã | File | Dài (`s`) | `I` (`LUFS`) | `LRA` (`LU`) | `TP` (`dBFS`) | Cảnh dùng / Lưu ý kỹ thuật mix |
| :--- | :--- | ---: | ---: | ---: | ---: | :--- |
| `BGM-35` | `BGM-35_hanoi-1930-red-lantern-noir.mp3` | `60.00` | `−18.3` | `5.6` | `−0.9` | `SC-01` · hạ `~17–19 dB` dưới VO (`−35…−37 LUFS` hiệu dụng); `TP` sát `0`, luôn qua limiter kênh `−1.5 dBTP` |
| `BGM-36` | `BGM-36_hanoi-1930-school-courtyard.mp3` | `60.00` | `−22.5` | `14.3` | `−5.3` | `SC-02`, `SC-04` · **`LRA` rộng (`14.3 LU`)**, cần compress nhẹ/ride gain trước khi duck dưới VO |
| `BGM-37` | `BGM-37_hanoi-1930-au-hoa-parlor-satire.mp3` | `60.00` | `−23.7` | `4.4` | `−4.4` | `SC-03`, `SC-03.01`, `SC-06`, `SC-08` (`<T144`), `SC-10` · nền châm biếm ổn định (`LRA` hẹp) |
| `BGM-38` | `BGM-38_hanoi-1930-reverse-memory-ending.mp3` | `45.02` | `−17.2` | `19.5` | `−1.3` | *Dự phòng cũ (`45,02 s` gốc / bản cắt `43 s` cũ)* — không dùng bản hiện tại (đã thay bằng `BGM-39`) |
| `BGM-39` | `BGM-39_hanoi-1930-timelapse-memory-ending.mp3` | `60.03` | **`−13.1`** | `4.1` | **`−0.8`** | **`Epilogue` (`60,0 s`)** · **CẢNH BÁO:** file gốc nóng hơn chuẩn [`pack.json`](../../../../pack.json) (`−14.0 LUFS` / `−1.5 dBTP`) → bắt buộc hạ `−1.0…−1.5 dB` + limiter `−1.5 dBTP` |
| `BGM-43` | `BGM-43_hanoi-1930-wedding-diegetic.mp3` | `60.02` | `−15.6` | `4.2` | `−1.2` | `SC-09` (diegetic nhạc cưới) · hạ `~17–20 dB` (`−32…−36 LUFS` hiệu dụng) + *worldize* LPF khi vào phòng tân hôn |
| `BGM-44` | `BGM-44_hanoi-1930-parlor-dance-muffled.mp3` | `60.02` | `−15.6` | `12.6` | `−1.3` | `SC-06`, `SC-10` (diegetic parlor) · **`LRA 12.6 LU`**, ride nhẹ + *worldize* qua vách |
| `BGM-45` | `BGM-45_hanoi-1930-diary-motif.mp3` | `60.02` | `−20.9` | `19.6` | `−1.2` | `SC-05`, `SC-07`, `SC-08`, `SC-11`, `SC-13`, `SC-15`, `SC-19`, `SC-20` · **`LRA` rất rộng (`19.6 LU`)**, kiểm từng đoạn nhỏ tránh mất tiếng hoặc trồi đỉnh |

### 1b. Tiếng động & Ambience (`43` mã đang dùng + `5` mã dự phòng trong `Docs/Resources/Audio/SFX/`)

> **Cảnh báo biên độ `37.6 LU` giữa các file gốc:** bắt buộc áp `gain_db = target LUFS − file LUFS`, **cấm** dùng chung 1 offset tĩnh.

- **Nhóm nhỏ (`< −45 LUFS`, phải BOOST nhiều mới nghe rõ):** `SFX-32` (`−56.1 LUFS`, `12.8s`), `SFX-79` (`−55.6 LUFS`, `6.0s`), `SFX-91` (`−53.3 LUFS`, `15.0s`), `SFX-92` (`−51.4 LUFS`, `15.0s`), `SFX-110` (`−48.5 LUFS`, `12.0s`), `SFX-28` (`−48.1 LUFS`, `2.08s`), `SFX-73` (`−46.3 LUFS`, `6.0s`), `SFX-69` (`−46.2 LUFS`, `15.0s`), `SFX-83` (`−45.8 LUFS`, `5.0s`).
- **Nhóm trung bình (`−45…−33 LUFS`):** `SFX-52` (`−44.5`), `SFX-72` (`−43.4`), `SFX-99` (`−42.1`), `SFX-112` (`−41.9`), `SFX-87` (`−41.0`), `SFX-108` (`−39.7`), `SFX-88` (`−39.1`), `SFX-95` (`−38.9`), `SFX-104` (`−38.9`), `SFX-80` (`−38.6`), `SFX-81` (`−38.5`), `SFX-82` (`−38.5`), `SFX-85` (`−38.5`), `SFX-97` (`−38.2`), `SFX-102` (`−38.1`), `SFX-84` (`−37.9`), `SFX-106` (`−37.9`), `SFX-76` (`−37.8`), `SFX-75` (`−37.7`), `SFX-86` (`−37.7`), `SFX-71` (`−35.4`), `SFX-98` (`−34.8`), `SFX-93` (`−33.8`), `SFX-90` (`−33.6`).
- **Nhóm lớn (`> −33 LUFS`, thường phải HẠ dưới VO):** `SFX-105` (`−32.4`), `SFX-107` (`−32.3`), `SFX-111` (`−32.3`), `SFX-74` (`−28.6`), `SFX-103` (`−27.0`), `SFX-29` (`−26.6`), `SFX-101` (`−26.2`), `SFX-96` (`−25.8`), `SFX-70` (`−21.6`), `SFX-100` (`−18.5`).
- **`3` ứng viên tùy chọn (*có dẫn tên trong `§2`/`§3a` để thử khi mix*):**
  - `SFX-78` (`−26.3 LUFS`, `1.48s`, then cửa gỗ khô): ứng viên thay `SFX-103` ở cú đóng cửa dứt khoát (`SC-12`/`SC-18`).
  - `SFX-89` (`−38.3 LUFS`, `6.0s`, sấm trầm xa): ứng viên lớp nền nhẹ đêm mưa `SC-08` / `SC-14` nếu test nhắm mắt thấy thiếu chiều sâu thời tiết.
  - `SFX-94` (`−40.3 LUFS`, `15.0s`, quán cà phê cổ Hà Nội): dự phòng nối `SFX-84` ở `Epilogue`.
- **`2` file chưa dùng (`0` tham chiếu ngoài mục này):** `SFX-77` (`−36.1 LUFS`, `2.48s`, cân tiểu ly đồng) & `SFX-109` (`−38.9 LUFS`, `3.0s`, cân tiểu ly tiệm vàng) — bản khóa `21` cảnh đã lược cảnh tiệm vàng cũ.

## 2. AV Matrix & Cue Map theo từng cảnh (`21` cảnh + `Epilogue`)

| Cảnh | Dải `T-ID` | Mã cue `06b` | Không gian / Thời tiết | `PoA` & Perspective | Ambience bed (xuyên cut) | Foley vật chứng | Diegetic music | Score (`BGM-nn`, xem `§3`) | Vùng lặng / Withhold | Giọng & J/L-cut |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `SC-01` | `T001–T012` | `ASC-01-01..12` | Phòng đèn đỏ đêm (mưa nhẹ ngoài hiên) ↔ nhà người kể tối (`1h` trước) | Tai Quý/Huyền trong phòng kín; jazz *worldized* qua vách | `SFX-96`, `SFX-92`, `SFX-91`, `SFX-69`, `SFX-87` | `SFX-103` (cửa/then), `SFX-74` (mũ phớt rơi), `SFX-75` (chén đũa/ghế/rượu), `SFX-80` (nhật ký lật trang), `SFX-102` (guốc) | `SFX-96` (qua vách, `−34…−36 LUFS`) | `BGM-35` (siêu nhỏ `−35…−37 LUFS` dưới VO, rút về `0` ở màn đen tựa `LÀM ĐĨ`) | Giữ im sau tiếng mũ rơi & trước `T001` (room tone `−44 LUFS`) | NGƯỜI DẪN `90%`, QUÝ/HUYỀN `100%` *(chi tiết giọng tại `05b`)* · *J-cut chén đũa `1,2 s` từ màn đen tựa về nhà người kể; bridge `SC-01 → SC-02` (`T012 → T012.902`): J-cut trống trường `SFX-70` + `SFX-95` (`1,0–1,5 s` trước cut) **chồng lấp** nghỉ `1,40 s` của `T012` — không cộng dồn* |
| `SC-02` | `T012.902–T025.02` | `ASC-02-01..10` | Sân trường sáng nắng ↔ lớp học ↔ phòng khách nhà ông phán chiều | Mở thoáng ngoài sân → thu hẹp khô dần trong nhà gỗ ông phán | `SFX-95`, `SFX-112`, `SFX-91` | `SFX-70` (chuông trường), `SFX-102` (guốc), `SFX-28` (vở), `SFX-29` (bút), `SFX-32` (đồng hồ), `SFX-71` (kéo chỉ), `SFX-103` (cửa) | `intentional silence` (không nhạc trong lớp/nhà) | `BGM-36` (`−36…−38 LUFS` dưới VO chỉ sân trường `KF01–04`; cắt khi vào nhà) | Mũi kim khựng `KF08` & gấp áo `KF09`: chỉ `SFX-32` + room tone `−44 LUFS` | HUYỀN học trò trong trẻo, MẸ HUYỀN cam chịu · *J-cut `SFX-95`/`SFX-70` từ `SC-01`; L-cut đồng hồ `SFX-32` `1,2 s` sang `SC-03`* |
| `SC-03` | `T025.902–T035.03` | `ASC-03-01..08` | Phòng khách chiều · montage phố 1930 · ẩn dụ điện thoại (`KF07` / `SC03-KF06f..KF07b`) | Tai Huyền chịu trận trong phòng ↔ xa phố ray tàu điện ↔ `CU` khô màn hình | `SFX-91`, `SFX-93` (phố 1930 & tàu điện xa) | `SFX-28` (báo), `SFX-102` (guốc), `SFX-32` (đồng hồ), `SFX-73` (xì xào sau cổng), **`GAP-05`** (thông báo ĐT `KF07` / `subframes: SC03-KF06f, KF06g, KF07a, KF07b`, `174.0–196.5 s`) | `intentional silence` | `BGM-37` (`−36…−38 LUFS` đoạn mỉa `KF05–07`) | Đứt giọng quát `T031`: tắt nền nhẹ giữ khoảng lặng đồng hồ | CHA HUYỀN (`Dzung's Voice`) gằn lạnh · *L-cut xì xào `SFX-73` sang `SC-03.01`* |
| `SC-03.01` | `T035.902–T042` | `ASC-03_01-01..06` | Phố Hàng Gai (`KF01a..c`: **gạch ướt sau mưa tạnh**) · `3h` sáng sau mưa (`KF03`) · sáng rước bà Hai | Phân tách rõ: `KF01` ngoài trời nắng–ướt (không mưa rào) vs `KF03` đêm tĩnh sau mưa | `SFX-93`, `SFX-108` (máy may đạp chân), `SFX-87` (**giọt hiên nhẹ sau mưa ở `KF03`** — bỏ mưa rào `SFX-88` khớp `subframes`), `SFX-91` | `SFX-105` (kéo cắt vải), `SFX-32` (đồng hồ 3h), `SFX-103` (then cổng), `SFX-75` (chén cơm), `SFX-111` (quạt gấp bà Hai) | `intentional silence` | `BGM-37` (chỉ `T036–T037`; cắt hẳn từ `T041` mẹ về quê) | Mẹ rời cổng `KF05`: chỉ room tone/chim sân nhỏ sau tiếng then | NGƯỜI DẪN hạ giọng lạnh khi mẹ về quê · *Cross `SFX-93` qua montage; J-cut cổng mở sang `SC-04`* |
| `SC-04` | `T042.902–T054` | `ASC-04-01..06` | Cổng/hành lang · phòng học đèn dầu đêm · bàn gương trưa | Kín, gần — tai người đọc trộm lá thư ở `KF05–06` | `SFX-91`, `SFX-92`, `SFX-93` | `SFX-103` (cửa/then), `SFX-28` (sách/giấy thư), `SFX-29` (bút), `SFX-32` (đồng hồ), `SFX-104` (mở phong bì) | `intentional silence` | `BGM-36` siêu mảnh ở `KF01–02`, rút sạch trước lá thư | Trưa vắng mở thư `KF05–06`: giấy rung nhẹ + room tone `−44 LUFS` | NGƯỜI DẪN tò mò tỉnh bơ · *L-cut bước chân dừng ngoài cửa `SFX-102` sang `SC-05`* |
| `SC-05` | `T054.902–T084` | `ASC-05-01..07` | Phòng học trưa vắng · hành lang tránh mặt nhiều ngày | `PoA` gần, không gian trưa oi câm lặng quanh Lưu | `SFX-91`, `SFX-112` | `SFX-102` (bước rón rén), `SFX-28` (thư/sách), `SFX-76` (ghế dịch), `SFX-32` (đồng hồ) | `intentional silence` | `BGM-45` (motif nhật ký rất thưa `−37…−40 LUFS` **chỉ sau `T083`**; cấm dâng strings khi Lưu khóc!) | `T075–T083`: sạch nhạc, để tiếng khóc thật & lặng trưa gánh | LƯU nghẹn chân thật; NGƯỜI DẪN phẳng `T075–T083` · *Cross `SFX-91` sang `SC-06`* |
| `SC-06` | `T084.902–T112.01` | `ASC-06-01..09` | Nhà ông phán · phòng trọ khiêu vũ chiều · gác chiều · hành lang đêm 3h | Đối lập sảnh sàn gỗ ồn (`KF02–05`) vs hành lang đêm câm (`KF08–09`) | `SFX-91`, `SFX-97` (phòng trọ tiệc nhỏ), `SFX-110` (hành lang kẽo kẹt), `SFX-72` (dế) | `SFX-76` (ghế), `SFX-102` (guốc/dép dừa), `SFX-28` (tập ảnh rơi), `SFX-32` (đồng hồ 3h), `SFX-103` (cửa sổ) | `BGM-44` (*worldized* valse/parlor `−32…−36 LUFS`, duck dưới thoại `KF02–05`) | `BGM-37` chỉ trước phòng nhảy; rút sạch từ `T105.01` | `T105.07–10` & vách phòng cha: **withhold** mọi tiếng gợi dục, chỉ room tone + `SFX-32` | NGÂN lanh vô tư; GIÁO SƯ trơn tru · *L-cut dế `SFX-72` sang `SC-07`* |
| `SC-07` | `T112.902–T132.02` | `ASC-07-01..05` | Phòng học đêm trăng → gác sáng hôm sau | `PoA` đứng ngoài cánh cửa khép (`KF04`) | `SFX-72`, `SFX-92`, `SFX-91` | `SFX-102` (dép dừng), `SFX-76` (ghế mây), `SFX-28` (sách khép), `SFX-103` (cửa khép nhẹ) | `intentional silence` | `BGM-45` rất thưa, rút về `0` khi cửa khép `KF04` | Vượt ranh giới `KF04`: **withhold** hoàn toàn bằng cửa gỗ khép + dế đêm (`−44 LUFS`) | HUYỀN/LƯU đối đáp chậm thẳng · *J-cut chim sáng `SFX-99` `1,2 s` sang `KF05` → `SC-08`* |
| `SC-08` | `T132.03–T153.03` | `ASC-08-01..14` | Phòng học sáng · bữa cơm tối · đêm Lưu · sáng tin dữ · đo áo cưới **`[NO-HUMOR ZONE]` từ `T144`** | Chuyển từ bữa cơm kín sang lạnh buốt từ `T144` (thêm mưa mái `SFX-86` đêm Lưu) | `SFX-91`, `SFX-86` (mưa mái đêm Lưu; *dự phòng `SFX-89` sấm xa*), `SFX-92` (lạnh từ `T144`), `SFX-93` | `SFX-104` (thư Nam Kỳ), `SFX-75` (chén đũa/trà), `SFX-111` (quạt bà Hai), `SFX-103` (then cửa), `SFX-105` (kéo cắt gấm), `SFX-102` (guốc mẹ), `SFX-106` (còi ô tô Kim) | `intentional silence` | `BGM-37` chỉ tới `T137.04`; **TẮT HẲN từ `T144`**, chỉ 1 nốt trầm `BGM-45` cực mỏng tại `KF12` | `T147–T153.03`: room tone lạnh `−44 LUFS`, cấm sting bi kịch rẻ | CHA/MẸ nghiêm; từ `T144` đọc thẳng phẳng lạnh · *L-cut `SFX-106` sang xe hoa `SC-09`* |
| `SC-09` | `T153.902–T181.03` | `ASC-09-01..06` | Xe hoa & tiệc cưới nhà Kim · đêm tân hôn trước gương · sáng dọn ly | Ngoài cổng ồn rực → sau cánh cửa tân hôn **lùi LPF** thành tiếng xa nghẹt | `SFX-90` (tiệc/ly tách), `SFX-92` (phòng ngủ đêm), `SFX-91` (nhà sáng) | `SFX-106` (ô tô đỗ), **`GAP-03`** (pháo cưới xa `SC09-KF01a..c`), `SFX-101` (nhẫn/trang sức), `SFX-76` (ghế), `SFX-32` (đồng hồ) | `BGM-43` (nhạc cưới diegetic `−32…−36 LUFS`, **bắt buộc audible**; *worldize* lùi sau cửa phòng tân hôn) | Không score buồn ở đêm tân hôn (để sự lạc nhịp của `BGM-43` & lặng nói thay) | Sau câu tự hào Kim (`KF03`) & quay lưng (`KF05`): room tone `−44 LUFS` + đồng hồ | KIM tự mãn; HUYỀN trống phẳng · *J-cut còi ô tô `SFX-106` `1,2 s` sang trường đua `SC-10`* |
| `SC-10` | `T180.902–T211.02` | `ASC-10-01..12` | Trường đua nắng gắt (`KF01–02`) · ô tô phố · phòng khách/ăn/ngủ nhà Kim | Mở chói ngoài khán đài trường đua ↔ phòng khách hào nhoáng ↔ phòng ngủ lạnh | `SFX-93` (phố), `SFX-97` (parlor trong nhà — *không thay trường đua*), `SFX-91`, `SFX-92` | **`GAP-09`** (trường đua ngoài trời/vó ngựa `SC10-KF01..02`), `SFX-106` (ô tô), `SFX-75` (tách chè/đũa), `SFX-76` (ghế), `SFX-103` (cửa tủ), `SFX-32` (đồng hồ 12h) | `BGM-44` (*worldized* parlor `−34 LUFS` ở montage `KF09`) | `BGM-37` nhẹ ở `T182.01`; rút sạch ở tủ gương & bắt tay | Phòng ngủ `KF04`: room tone `−44 LUFS` + đồng hồ; bắt tay `KF10`: lặng không sting | TÂN trơn tru; KIM cười to · *J-cut `SFX-106` `1,5 s` từ `KF12` sang đường Lạng Sơn `SC-11`* |
| `SC-11` | `T211.902–T220.03.901` | `ASC-11-01..10` | Đường núi Lạng Sơn · đồi cỏ Tam Thanh · xe đêm cây gạo · sáng về cổng | Đồi núi rộng thoáng ban ngày → khoang xe đêm kín bưng (dế đồng sát kính) | `SFX-106` (đường trường), `SFX-72` (dế đêm), `SFX-99` (bình minh), **`GAP-01`** (gió núi & suối xa) | **`GAP-08`** (ô tô dừng/đề trên sỏi `KF01/04`), `SFX-103` (cửa xe/then cổng), `SFX-75` (ly picnic nhẹ) | `intentional silence` | `BGM-45` rất nhẹ đầu/sáng về; **rút sạch** trong xe đêm `KF06–KF08` | Trong xe đêm dưới cây gạo: **withhold** hoàn toàn, chỉ dế `SFX-72` + gió (`−42 LUFS`) | HUYỀN/TÂN kìm nhẹ · *J-cut `SFX-106`; L-cut then cổng `SFX-103` sang `SC-12`* |
| `SC-12` | `T222.01.901–T241.06.03` | `ASC-12-01..08` | Phòng khách nhà Kim chiều vắng · phòng ngủ viết giấy thú tội **`[NO-HUMOR ZONE]`** | `PoA` sát mặt Huyền — âm nền rút mỏng gây ngột ngạt lạnh buốt | `SFX-91` (nhà vắng), `SFX-92` (phòng ngủ nặng lạnh) | `SFX-75` (tách trà), `SFX-32` (đồng hồ), `SFX-29` (bút chì), `SFX-104` (đẩy/gấp giấy), `SFX-76` (ghế), `SFX-103` (cửa; *ứng viên `SFX-78`*) | `intentional silence` | **Tắt hoàn toàn** từ `T222.01.901` — 0 score cả cảnh | **Cú đánh/bất tỉnh `T233` (`subframes: SC12-KF03d..g`, `162.8–185.4 s`):** **`intentional silence` tuyệt đối** (khớp `WITHHOLD TUYỆT ĐỐI` ở `subframes/SC10-12.md` — cấm Foley đánh/tát giả!) + 10 ngày trùm chăn `−44 LUFS` | KIM lạnh sắc gắt dần; HUYỀN tái mà rõ chữ · *L-cut bước chân Kim xa dần sang `SC-13`* |
| `SC-13` | `T242–T247.05.03` | `ASC-13-01..12` | Xó bếp nhà Kim · biệt thự Tân **`KF03`** · **`KF08`** (xé *giấy nhận thực* + 2 nhẫn) → **`KF07`** (xé *nhật trình*) · ga tàu vào Nam | Tương phản bếp đá ẩm kín vs sảnh cẩm thạch xa cách (`KF03`) vs sân ga lộng gió | `SFX-98` (bếp đêm), `SFX-91` (nhà Tân), `SFX-100` (ga tàu hơi nước), **`GAP-04`** (tàu chạy trên ray `KF11–12`), `SFX-93` | `SFX-79` (chổi tre), `SFX-75` (bát cơm), `SFX-103` (cửa đập/cổng sắt), `SFX-101` (hai nhẫn rơi gạch), `SFX-28` (xé *giấy nhận thực* `KF08b`) + **`GAP-07`** (xé *nhật trình* sắc `KF07`), `SFX-104` (thư để lại) | **`GAP-02`** (violon ẻo lả biệt thự Tân **`KF03` / `SC13-KF03a..g`**, *worldized* trong sảnh cẩm thạch; chưa tạo file thì giữ `intentional silence`, **cấm** ghép nhạc sai chất!) | `BGM-45` siêu nhẹ chỉ lúc tàu rời ga `KF11–12` (`−38…−40 LUFS`) | Ném nhẫn `KF08` & đứng giữa ga không ai tiễn: lặng sắc sau hành động | TÂN lịch thiệp lạnh nhạt; HUYỀN cứng cỏi · *J/L-cut `SFX-100` + `GAP-04` sang mưa Sài Gòn `SC-14`* |
| `SC-14` | `T248–T252.09` | `ASC-14-01..09` | Sài Gòn mưa · Angkor/Nam Vang · phòng khách sạn rẻ **`[NO-HUMOR ZONE]`** | Mưa ngoài phố đá/mái tôn bao trùm phòng trọ kín, nghe như bị nhốt | `SFX-88` (mưa phố ướt), `SFX-86` (mưa mái tôn; *dự phòng `SFX-89` sấm xa*), `SFX-93`, `SFX-92` | `SFX-107` (đếm xu ít dần), **`GAP-10`** (quạt trần cũ `SC14-KF04a` / `ASC-14-04`; `KF02e` quạt *dừng quay*), `SFX-103` (cửa KS), `SFX-28` (giấy lịch) | `intentional silence` | **Không score** toàn cảnh (hoặc `BGM-45` siêu mảnh cuối `T252.09`) | Đêm đầu `KF06` & lần thứ ba `KF09`: chỉ mưa + room tone `−42 LUFS`, **withhold** bên trong phòng | NGƯỜI DẪN đều lạnh như đếm ngày · *L-cut mưa ngớt + J-cut `SFX-100` sang `SC-15`* |
| `SC-15` | `T260–T260.34` | `ASC-15-01..09` | **Biển xám/tàu thủy (`KF02a..d2`, `0–31.9 s`)** → tàu về Bắc (`KF01a`) → Hà Nội chiều · ký ức 2 cửa cũ · cửa bà ấm · phòng đèn dầu | Mở bằng bến cảng sương mù (`GAP-11`) → tàu đêm (`GAP-04`) → ngã ba đông → sau rèm | **`GAP-11`** (cảng biển xám `0–23.2 s`), `SFX-100`, **`GAP-04`** (tàu về Bắc từ `31.9 s`), `SFX-93`, `SFX-96` (`KF07`), `SFX-92` (`KF08`) | `GAP-11` (còi tàu thủy rời cảng), còi tàu hỏa rít đêm one-shot (`SC15-KF03c`), `SFX-103`, `SFX-102`, `SFX-32` | `SFX-96` (*worldized* từ `KF07`, `−34 LUFS`) | `BGM-45` rất nhẹ hồi tưởng 2 cửa cũ (`KF04–05`), rút trước phòng đèn dầu | Ngã ba chiều tối `KF06`: hạ phố xuống để nghe rõ nỗi do dự | NGƯỜI DẪN điềm tĩnh chốt sắc câu "đời không ký giấy công bằng" · *Cross `SFX-92`/`SFX-96` vào `SC-16`* |
| `SC-16` | `T300.901–T306.05` | `ASC-16-01..05` | Phòng đèn đỏ đêm khuya (nối lại `SC-01`) **`[NO-HUMOR ZONE]`** | Phòng rất gần, khô; phố đèn đỏ lùi rất xa sau vách | `SFX-92`, `SFX-96` (rất mỏng `−38 LUFS`), `SFX-69` | `SFX-80` (quyển vở đặt/khép), `SFX-75` (rót nước), **`GAP-06`** (thuốc lào `SC16-KF03a`) | `SFX-96` rất xa, gần như tan | **Không score** | `T302.01` & `T306.05`: room tone `−44 LUFS`, 0 nhạc | HUYỀN mệt nhẹ nhõm; QUÝ hẫng · *Cross `SFX-92` sang `SC-17`* |
| `SC-17` | `T320–T327.01` | `ASC-17-01..04` | Phòng đèn đỏ đêm khuya | Cố định trong phòng hẹp, 1 nhịp đồng hồ làm trục căng | `SFX-92`, `SFX-96` (`−40 LUFS`) | `SFX-28` (trang vở lật), `SFX-32` (đồng hồ xa), **`GAP-06`** (thuốc lào phụ `SC17-KF01a`) | `SFX-96` xa dần | **Không score** | `T327.01` Quý im lặng: chỉ room tone + 1 nhịp `SFX-32` | HUYỀN dứt khoát phẳng · *Cross `SFX-92` sang `SC-18`* |
| `SC-18` | `T332.901–T335.02` | `ASC-18-01..04` | Phòng đèn đỏ 4h sáng mưa phùn gió bấc (Huyền vắng mặt) **`[NO-HUMOR ZONE]`** | Chéo từ cửa sổ mờ hơi mưa nhìn vào phòng trống lạnh (`SC18-KF01a..02a`) | `SFX-87` (mưa phùn hiên/cửa), `SFX-92` (lạnh), `SFX-69` | `SFX-102` (bước xuống thang), `SFX-75` (chén nước), `SFX-74` (nhặt mũ phớt — phủi nhẹ), *(ứng viên `SFX-78` then cửa)* | `intentional silence` | **Không score** — bookend chiếc mũ trần trụi | Sau `T334` & lúc đội mũ (`KF04`): chỉ mưa phùn + `−44 LUFS` | QUÝ khô khan buông tay; NGƯỜI DẪN thất vọng phẳng · *Cross `SFX-92`/`SFX-87` sang `SC-19`* |
| `SC-19` | `T340–T343.15.901` | `ASC-19-01..05` | Phòng đèn dầu thấp → KS Sài Gòn / bóng trời rộng → Hà Nội **`[NO-HUMOR ZONE]`** | Từ phòng chật mở ra hơi gió rộng `SFX-52` khi hiện bóng phụ nữ | `SFX-92`, chuyển nhẹ `SFX-52` (gió trời mở sạch) | `SFX-80` (trang vở khép), `SFX-103` (cửa mở nhẹ cuối cảnh) | `intentional silence` | `BGM-45` trầm tiết chế **chỉ `T343.10–T343.15` (`CHỦ KÊNH`)** (`−36…−38 LUFS`), rút sạch khi về Hà Nội | Chuyển sang `SC-20`: tắt nền đêm để bình minh vào sạch | `CHỦ KÊNH` ấm gần chân thành · *J-cut chim bình minh `SFX-99` `1,2 s` sang `SC-20`* |
| `SC-20` | `T346–T348.02` | `ASC-20-01..05` | Bình minh Hà Nội ngoài cửa sổ nhà đèn đỏ tắt đèn | Cửa sổ mở đón phố sáng — giải phóng khỏi không gian kín suốt phim | `SFX-99` (chim bình minh), `SFX-93` (phố sớm nhẹ) | `SFX-103` (cửa sổ mở khẽ), `SFX-80` (trang vở khép cuối) | `intentional silence` | `BGM-45` tan dần trước `T348.02` → **crossfade `0,8 s` sang `BGM-39`** | Nhường khoảng mở câu hỏi cuối `T347–T348.01` | NGƯỜI DẪN ấm rõ credits · *Crossfade `0,8 s` sang `Epilogue 0,0 s`* |
| **`EPILOGUE`** | *(không lời)* | `A_END-01..10` | 5 chặng ngược thời gian (`60,0 s`) | Chuyển mượt `WS` hồi tưởng → `CU` vật chứng (`END-02/04/06/08`) | `SFX-83`, `SFX-84`, `SFX-85` (`E` stem) + lớp phố `SFX-81` | `SFX-80` (nhật ký), `SFX-82` (sổ nợ), `SFX-101` (nhẫn tùy chọn) (`E` stem) | Chỉ lớp jazz nghẹt sau rèm trong `SFX-81` (`M` stem); `SFX-80/82..85` thuộc `E` stem | **`BGM-39`** (`60,03 s`, hạ `−1.0…−1.5 dB` về `−14.0…−14.5 LUFS`) | **`50,0–60,0 s`:** nốt treo rơi vào lặng (`1 s` lặng đầu thẻ đen) | `0` giọng · *chưa có `OUTRO-nn` riêng cho `AMN-16` (cấm dùng `OUTRO-01` của `AMN-8`)* |

## 3. Đường cong `BGM` Arc, Loop Seams & Chuyển cảnh (`21` cảnh + `Epilogue`)

> Vì **mọi bài `BGM-35..37, 43..45` đều dài `60,0 s`** trong khi các cảnh `SC-02..SC-15` dài **`217 → 746 s`**, bắt buộc dùng **loop crossfade `3–5 s` tại điểm nhạc thưa** (đã kiểm `zero-click`, tránh cắt giữa phách) hoặc **chia ngắn chỉ đặt ở đúng beat được chỉ định** (ưu tiên giữ khoảng lặng tự nhiên — **không trải nhạc đều khắp cảnh**).

| Chặng | Cảnh (thời lượng thật) | Bài `BGM` | Key / BPM | Thời lượng dùng vs `60 s` | Nhạc cụ / Thời kỳ (1930s) | Chiến lược loop / ride `LRA` / chuyển cảnh |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Mở đầu noir | `SC-01` (`258.5 s`) | `BGM-35` | Chưa đo *(xác nhận khi mix)* | Chỉ lót phòng đèn đỏ (~`135–140 s`, loop `4 s`) | Đĩa than, upright bass, felt piano, *đàn nguyệt* | Vào fade-in `1,0 s`, rút về `0` trước màn đen tựa `LÀM ĐĨ` |
| Tuổi học trò | `SC-02` (`272.3 s`), `SC-04` (`273.4 s`) | `BGM-36` | Chưa đo *(xác nhận khi mix)* | `SC-02`: `KF01–04` (~`55 s`, 0 loop); `SC-04`: `KF01–02` (~`40 s`) | Felt piano, *đàn tranh*, sáo trúc | **`LRA 14.3 LU`:** chọn trích đoạn đều / compress nhẹ `2:1` trước duck; fade-out `1,8 s` |
| Châm biếm Âu hóa | `SC-03` (`252.6 s`), `SC-03.01` (`217.3 s`), `SC-06` (`517.1 s`), `SC-08` (`597.8 s`, dùng `<T144`), `SC-10` (`736.0 s`) | `BGM-37` | Key chưa đo · `~92 BPM` | Dùng ngắn từng đoạn `30–70 s` (tối đa `1` lần loop `3 s`) | Pizzicato, *accordion* Pháp cổ, đàn gảy Việt, phách gỗ | **Cắt cứng về khoảng lặng đồng hồ** tại `T031`, `T041`, `T105.01`, `T144` (`[NO-HUMOR ZONE]`) |
| Diegetic tiệc cưới & parlor | `SC-09` (`341.8 s`) · `SC-06` (`517.1 s`) / `SC-10` (`736.0 s`) | `BGM-43` · `BGM-44` | Chưa đo *(xác nhận khi mix)* | `SC-09`: tiệc (~`110 s`, loop `4 s` rồi LPF); parlor: `45–80 s` | Đàn dây/piano sảnh tiệc 1930 · foxtrot/jazz qua vách | **`BGM-44` `LRA 12.6 LU`:** ride gain giữ êm khi duck; *worldize* LPF khi đóng cửa |
| Motif nhật ký | `SC-05` (`344.5 s`), `SC-07` (`293.6 s`), `SC-08` (`597.8 s`, `KF12`), `SC-11` (`715.5 s`), `SC-13` (`746.0 s`, `KF11–12`), `SC-15` (`344.7 s`), `SC-19` (`123.0 s`, `CHỦ KÊNH`), `SC-20` (`99.2 s`) | `BGM-45` | Chưa đo *(xác nhận khi mix)* | Mỗi lần `15–55 s` (0 loop; *chỉ lặp cách quãng có vùng lặng*) | Solo felt piano + cello rất thưa | **`LRA 19.6 LU`:** chỉ chọn cửa sổ nốt đều/ride tay `±3 dB`, cấm cắt ngang nốt ngân; tắt ở `SC-12/14/16/17/18`; `SC-20` **crossfade `0,8 s` sang `BGM-39`** |
| **Đoạn kết ngược** | **`Epilogue` (`60,0 s`)** | **`BGM-39`** | `D minor` · `~122 BPM` | `60,03 s` — **vừa khít 1:1, 0 loop** | Felt-piano arpeggio → cello → violin/viola → nốt treo | Giây `50,0 s` chuyển thẻ đen, `50–60 s` thả nốt treo rơi vào lặng *(hạ `−1.0…−1.5 dB` khớp `pack.json`)* |

*(Ghi chú tính đa dạng: cả phim dùng `7` bài `BGM` khác nhau của riêng thời kỳ `1930s` — không mượn nhạc bảo tàng/chiến tranh của ngách khác. `BGM-37` và `BGM-45` được lặp có chủ đích làm leitmotif đối lập châm biếm vs nhật ký, luôn tách quãng dài không nhạc ở giữa.)*

## 3a. Cue Map chi tiết cho Đoạn kết (`Epilogue`, `60,0 s` — khớp `BGM-39`)

| Cue | Mốc | Shot | Nguồn thật (`I` đo gốc) | Mục tiêu hiệu dụng / `gain_db` gợi ý | Mô tả nghe |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `A_END-01` | `0,0–8,0s` | `END-01` | `BGM-39` (`−13.1 LUFS`) | `−14.1…−14.6 LUFS` (`−1.0…−1.5 dB`), `crossfade 0,8s` từ `SC-20` | Hiện tại: `0–15 s` felt-piano arpeggio quay ngược ký ức; room tone phòng yên nhỏ |
| `A_END-02` | `8,0–10,0s` | `END-02` | `SFX-80` (`−38.6 LUFS`, `TP −9.0 dBFS`) | `−28…−30 LUFS` (`+8.6…+10.6 dB`, **hạ transient `4–7 dB` / limiter `−6 dBFS`** — tránh clip đỉnh!) | Tay đóng cuốn nhật ký, giấy cũ sột soạt (`E` stem) |
| `A_END-03` | `10,0–18,0s` | `END-03` | `BGM-39` + `SFX-81` (`−38.5 LUFS`, `TP −26.1 dBFS`) | `SFX-81` `−24…−27 LUFS` (`+11.5…+14.5 dB`, peak thô `≤ −11.6 dBFS`) | Phố đèn đỏ: `15 s` cello pulse; phố đêm, guốc gỗ (`E`), jazz rèm chặn (`M`) |
| `A_END-04` | `18,0–20,0s` | `END-04` | `SFX-82` (`−38.5 LUFS`, `TP −14.8 dBFS`) | `−27…−29 LUFS` (`+9.5…+11.5 dB`, peak thô `−5.3…−3.3 dBFS`, an toàn dưới `−1.5 dBTP`) | Ngòi bút cào giấy sổ nợ, trang giấy nặng lật (`E` stem) |
| `A_END-05` | `20,0–28,0s` | `END-05` | `BGM-39` + `SFX-83` (`−45.8 LUFS`, `TP −29.0 dBFS`) | `SFX-83` `−26…−28 LUFS` (`+17.8…+19.8 dB`, peak thô `≤ −9.2 dBFS`) | Lấy chồng: cello pulse dày lên; nến/voan, tiệc xa, không pháo (`E` stem) |
| `A_END-06` | `28,0–30,0s` | `END-06` | `SFX-101` (`−26.2 LUFS`, `TP −7.2 dBFS`) *(tùy chọn)* | `−30…−34 LUFS` (`−3.8…−7.8 dB`, peak thô `≤ −11.0 dBFS`) | Gần như im lặng, chạm kim loại khẽ khi nhẫn chạm bàn (`E` stem) |
| `A_END-07` | `30,0–37,0s` | `END-07` | `BGM-39` + `SFX-84` (`−37.9 LUFS`, `TP −20.7 dBFS`) | `SFX-84` `−24…−27 LUFS` (`+10.9…+13.9 dB`, peak thô `≤ −6.8 dBFS`) *(dự phòng `SFX-94`)* | Tân thời: `30–47 s` violin/viola dâng tiếc nuối; quán cà phê xa, tách thìa, tàu điện xa (`E` stem) |
| `A_END-08` | `37,0–38,5s` | `END-08` | `BGM-39` | Không SFX ghế riêng | Im lặng dưới nhạc |
| `A_END-09` | `38,5–48,5s` | `END-09` | `BGM-39` + `SFX-85` (`−38.5 LUFS`, `TP −25.3 dBFS`) | `SFX-85` `−24…−27 LUFS` (`+11.5…+14.5 dB`, peak thô `≤ −10.8 dBFS`) | Áo trắng: đỉnh `47 s` rồi thả dịu xuống nốt treo + chuông trường xa, gió lá (`E` stem) |
| `A_END-10` | `48,5–60,0s` | `END-10` | `BGM-39` tail → silence | Điểm chuyển **`50,0 s`** | Fade đen `1,5s` (`48,5–50,0s`), `50–60 s` thả nốt treo rơi vào lặng (`1 s` lặng đầu thẻ trước chữ) |

## 3b. Danh sách asset còn thiếu (`GAP-01..GAP-11` — *cần chủ dự án duyệt chi phí trước khi tạo*)

| Mã gap | Cảnh / `subframes` | Mô tả thiếu | Loại / Giây / Loop / Kênh | Target `LUFS` & Perspective | Mô tả tiếng Anh để tạo audio (tránh tạp âm hiện đại) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `GAP-01` | `SC-11` (`KF01–04`) | Gió núi đồi cỏ Tam Thanh & suối xa | AMB · `15 s` loop · stereo | `−36…−38 LUFS` · `WS` thoáng ngoài trời | `Morning wind across grassy hills in northern Vietnam 1930s, subtle mountain stream far away, birds distant, no voices, no music` |
| `GAP-02` | `SC-13` (`KF03` / `SC13-KF03a..g`) | Tiếng violon ẻo lả biệt thự Tân | Diegetic Music · `20 s` loop · stereo | `−32…−36 LUFS` · *worldize* LPF sảnh cẩm thạch | `Muffled solitary 1930s vintage salon violin playing a languid detached melody inside a marble villa, slightly aloof and self-absorbed, no drums, no vocals` |
| `GAP-03` | `SC-09` (`KF01` / `SC09-KF01a..c`) | Pháo cưới xa ngoài cổng xe hoa | SFX · `5 s` one-shot · mono | `−30…−34 LUFS` · xa ngoài cửa gỗ | `Distant 1930s Vietnamese wedding firecrackers echoing faintly from a courtyard behind wooden doors, muffled, restrained, no modern loud booms, no voices` |
| `GAP-04` | `SC-13` (`KF11–12`), `SC-15` (`KF01–03`) | Bánh sắt tàu hơi nước *đang chạy* trên ray (khác `SFX-100` ga tàu) | AMB · `15 s` loop · stereo | `−36…−38 LUFS` · trong toa gỗ | `Interior 1930s vintage wooden train carriage moving steadily on iron rails across open countryside, rhythmic clackety-clack, distant steam whistle once, soft wind, no voices` |
| `GAP-05` | `SC-03` (`KF07` / `subframes: SC03-KF06f, KF06g, KF07a, KF07b`) | Thông báo điện thoại ẩn dụ hiện đại | SFX · `2 s` one-shot · mono | `−30…−32 LUFS` · `CU` khô gần | `Subtle soft muted smartphone notification pings in quiet modern room, clean minimal, no harsh ringtone, no music` |
| `GAP-06` | `SC-16` (`KF03a`), `SC-17` (`KF01a`) | Hơi thuốc lào & nước rót chén nhỏ | SFX · `3 s` one-shot · mono | `−30…−34 LUFS` · phòng đêm gần khô | `Soft quiet bamboo water pipe gentle bubble draw once, water pouring slowly into a small porcelain cup, intimate quiet room, no voices` |
| `GAP-07` | `SC-13` (`KF07`) | Xé giấy báo sắc dứt khoát (bổ sung `SFX-28`) | SFX · `2 s` one-shot · mono | `−28…−30 LUFS` · `CU` khô sắc | `Crisp vintage newspaper pages being torn sharply in half twice in a quiet dim room, no voices` |
| `GAP-08` | `SC-11` (`KF01/04`) | Ô tô cổ dừng/khởi động trên đường sỏi núi | SFX · `5 s` one-shot · mono | `−30…−34 LUFS` · `MS` ngoài trời | `1930s vintage car engine starting softly and tires rolling gently on gravel road, restrained, no modern highway noise, no voices` |
| **`GAP-09`** | **`SC-10` (`KF01–02` / `29` dòng `subframes`, `13` dòng gen)** | **Trường đua ngựa Hà Nội 1930s: đám đông reo xa, vó ngựa, vé cá ngựa** *(không thay bằng `SFX-97` parlor)* | **AMB · `15 s` loop · stereo** | **`−34…−36 LUFS` · `WS` khán đài ngoài trời** | **`1930s outdoor horse racetrack crowd distant murmur and cheering swell, hooves galloping on dirt track far away, breeze across open grandstand, paper tickets fluttering, no modern PA speakers, no intelligible words, no music`** |
| **`GAP-10`** | **`SC-14` (`KF04` / `SC14-KF04a`, `ASC-14-04`; `KF02e` quạt dừng)** | **Quạt trần cũ quay chậm kêu kẽo kẹt trong khách sạn rẻ Sài Gòn** | **AMB · `12 s` loop · mono** | **`−38…−42 LUFS` · phòng ẩm kín** | **`Old slow ceiling fan gentle rhythmic blade whoosh with subtle dry metallic creak in a humid quiet 1930s colonial hotel room, restrained, no loud motor hum, no voices, no music`** |
| **`GAP-11`** | **`SC-15` (`KF02a..d2` `0–31.9 s` & `KF03c`)** | **Cảng biển xám/tàu thủy rời bến trong sương & còi tàu hỏa rít đêm** *(mở `SC-15` trước tàu về Bắc)* | **AMB `15 s` loop stereo + `1` whistle one-shot `2.5 s` mono** | **`−36…−38 LUFS` (cảng xa), `−28 LUFS` (còi rít đêm)** | **`Foggy misty gray 1930s harbor water gentle swell against steel steamship hull, distant low steamship foghorn once, soft wind, no seagulls screeching, no modern motors, no voices`** |

## 4. Handoff âm thanh từ `117` block `[HÌNH/ÂM]` của `05_SCRIPT.md` ↔ `166` `KF`

> **Đồng bộ `subframes/*.md` (`2026-12-29`):** `166` dòng `ASC-*` dưới đây map 1:1 với `166` `MASTER_KF` trong `06_COMIC_PAGE_DIRECTION.md` và toàn bộ **`1,423` nhịp** (`51` nhịp `SC-01` trong `06` + `1,372` nhịp `SC-02..SC-20` trong `5` file `subframes/`). Khi dựng từng `SUB`, kế thừa nền & Foley của `MASTER_KF` tương ứng; các điểm lệch/bổ sung đã chốt:
> - **`SC-03-KF07` (`ASC-03-07`, `GAP-05`):** trong `subframes/SC02-05.md` kéo dài qua **`SC03-KF06f, KF06g, KF07a, KF07b`** (`174.0–196.5 s`).
> - **`SC-10-KF01/02` (`ASC-10-01/02`):** bổ sung **`GAP-09`** (`29` dòng `subframes` / `13` dòng gen trường đua).
> - **`SC-10..12` `12` `MASTER_KF` = `0.0 s` trong `subframes/SC10-12.md`:** `SC-10-KF04/05/07/10/11/12`, `SC-11-KF04/06/10`, `SC-12-KF04/06/08` (các nhịp hình thật mang sang `SUB` kế tiếp).
> - **`SC-12` `T233`:** cú đánh/bất tỉnh nằm tại **`SC12-KF03d..g` (`162.8–185.4 s`)** — giữ `intentional silence` tuyệt đối.
> - **`SC-13` thứ tự thật:** `KF08` (xé *giấy nhận thực* + 2 nhẫn, `391.0 s`) **trước** `KF07` (xé *nhật trình* bếp, `408.6 s`, `GAP-07`); violon Tân ở **`KF03`** (`SC13-KF03a..g`).
> - **`SC-14-KF04` (`ASC-14-04`):** bổ sung **`GAP-10`** (`SC14-KF04a` quạt xoay chậm; `KF02e` quạt dừng).
> - **`SC-15` thứ tự thật:** mở bằng **`SC15-KF02a..d2` (`0.0–31.9 s`, `GAP-11` biển xám/tàu thủy)** → **`SC15-KF01a` (`31.9 s`, `GAP-04` tàu về Bắc)** → **`SC15-KF03c`** (còi tàu rít đêm).
> - **`SC-09-KF01` / `SC-16-KF03` / `SC-17-KF01`:** dẫn rõ `GAP-03` (pháo xa) và `GAP-06` (thuốc lào).

| Mã cue | `KF` (`06`) | Neo `T-ID` | Giữ | Ghi chú âm gốc / Bổ sung |
| :--- | :--- | :--- | :--- | :--- |
| `ASC-01-01` | `SC-01-KF01` | `OPEN` | 4 s | AMB: room tone ngôi nhà ở phố đèn đỏ, tiếng hát xa qua vách, phố đêm ngoài cửa · FOLEY: cửa mở, mũ rơi chạm gạch, nhật ký đặt xuống bàn |
| `ASC-01-02` | `SC-01-KF02` | `T004.01` | 3 s | AMB: `SFX-96` xa tắt dần, `SFX-92` room tone `−44 LUFS` · LẶNG: màn đen tựa *LÀM ĐĨ*, rút `BGM-35` về `0` |
| `ASC-01-03` | `SC-01-KF03` | `T004.01` | 3 s | AMB: room tone nhà buổi tối, chén đũa dưới bếp, phố Hà Nội xa · FOLEY: ghế dịch, chén đặt xuống bàn, bếp lửa lách tách xa |
| `ASC-01-04` | `SC-01-KF04` | `T007.01` | 3 s | AMB: phố đêm, xe kéo xa, nhạc muffled trong nhà · FOLEY: then cổng mở, giày bước trên gạch |
| `ASC-01-05` | `SC-01-KF05` | `T009.026.901` | 6 s | AMB: room tone phòng kín, tiếng hát và đàn từ phòng bên vọng qua vách, mưa rất nhẹ ngoài hiên · FOLEY: then cửa khép, ghế gỗ dịch trên gạch, rượu rót vào ly, guốc bước ngoài hành lang rồi dừng · LẶNG: giữ cánh cửa khép một nhịp |
| `ASC-01-06` | `SC-01-KF06` | `T009.026.901` | 6 s | AMB: tiếng hát phòng bên xa dần, room tone phòng đèn đỏ · FOLEY: bản lề cửa, guốc bước vào phòng, mũ rơi chạm gạch, ly rượu khẽ rung · LẶNG: giữ hai người nhìn nhau |
| `ASC-01-07` | `SC-01-KF07` | `T009.04.901` | 3 s | AMB: room tone, tiếng hát xa qua vách · FOLEY: giọt nước ngoài hiên, ly rượu đặt xuống rất nhẹ |
| `ASC-01-08` | `SC-01-KF08` | `T010.901` | 3 s | AMB: room tone phòng đèn đỏ, mưa nhẹ ngoài hiên · LẶNG: giữ khoảng cách giữa hai người |
| `ASC-01-09` | `SC-01-KF09` | `T010.01` | 4 s | AMB: tiếng guốc xa dần sau rèm, tiếng hát phòng bên vọng qua vách · FOLEY: rèm cửa lay, guốc bước trên gạch, ngăn kéo mở rất khẽ · LẶNG: chờ cô trở ra |
| `ASC-01-10` | `SC-01-KF10` | `T011.901` | 4 s | AMB: room tone, tiếng hát rất xa qua vách · FOLEY: ghế dịch nhẹ, nhật ký trượt trên mặt bàn, trang giấy sột soạt |
| `ASC-01-11` | `SC-01-KF11` | `T011.01` | 3 s | AMB: room tone, tiếng hát rất xa qua vách · LẶNG: giữ ánh nhìn của Huyền |
| `ASC-01-12` | `SC-01-KF12` | `T012` | 4 s | AMB: room tone phòng đèn đỏ chuyển sang sân trường, ve kêu, học trò xa · FOLEY: bìa sách mở, trang giấy lật, trống trường gõ xa · **BRIDGE `SC-01 → SC-02` (`T012 → T012.902`):** J-cut trống trường `SFX-70` + ve/sân trường `SFX-95` (`1,0–1,5 s` trước cut hình) **chồng lấp** nghỉ `1,40 s` sau `T012` và Foley lật trang — crossfade thẳng sang `ASC-02-01`, **không** khoảng lặng chết / không xếp chồng `1,40 s + 4 s + 4 s` |
| `ASC-02-01` | `SC-02-KF01` | `OPEN` | 4 s | AMB: sân trường, ve kêu, trống xa, học trò rì rào chạy qua cut · FOLEY: giấy bút trong lớp, thước kẻ chạm bàn, guốc học trò trên sân · BRIDGE: nhận crossfade chồng lấp từ `ASC-01-12`, không cộng dồn `4 s + 4 s` |
| `ASC-02-02` | `SC-02-KF02` | `T016` | 4 s | AMB: room tone lớp học, ve kêu ngoài sân, học trò rì rào · FOLEY: bút viết trên giấy, trang vở lật vội, thước kẻ chạm bàn |
| `ASC-02-03` | `SC-02-KF03` | `T018` | 3 s | AMB: lớp học room tone, ve ngoài sân · FOLEY: vở úp xuống bàn, giấy sột soạt, bút chì lăn trên mặt gỗ |
| `ASC-02-04` | `SC-02-KF04` | `T019` | 4 s | AMB: sân trường chuyển sang room tone nhà buổi chiều, xe kéo xa ngoài phố · FOLEY: trống trường, guốc học trò trên sân, cổng nhà mở, đồng hồ quả lắc |
| `ASC-02-05` | `SC-02-KF05` | `T020.901` | 4 s | AMB: room tone nhà buổi chiều, phố xa ngoài cổng, đồng hồ quả lắc · FOLEY: cổng mở, guốc bước trên gạch, cửa nhà khép |
| `ASC-02-06` | `SC-02-KF06` | `T020.02` | 4 s | AMB: room tone nhà buổi chiều, đồng hồ quả lắc rõ dần · FOLEY: công tắc đèn điện, cửa buồng khép rất nhẹ |
| `ASC-02-07` | `SC-02-KF07` | `T020.05` | 4 s | AMB: room tone nhà buổi chiều, đồng hồ quả lắc, phố xa · FOLEY: kim chỉ qua vải đều đặn, kéo cắt chỉ đặt trên bàn |
| `ASC-02-08` | `SC-02-KF08` | `T021.01` | 2,5 s | AMB: room tone, đồng hồ quả lắc · FOLEY: kim dừng giữa vải, chỉ căng rất nhẹ · LẶNG: giữ mũi kim khựng |
| `ASC-02-09` | `SC-02-KF09` | `T023` | 2,5 s | AMB: room tone, đồng hồ quả lắc · FOLEY: vải gấp sột soạt, kéo cắt chỉ chạm mặt bàn · LẶNG: mẹ né câu trả lời |
| `ASC-02-10` | `SC-02-KF10` | `T024.901` | 4 s | AMB: room tone mỏng dần, đồng hồ quả lắc · FOLEY: cửa buồng khép, kéo cắt chỉ kêu tách · LẶNG: giữ cánh cửa buồng khép |
| `ASC-03-01` | `SC-03-KF01` | `OPEN` | 3 s | AMB: room tone nhà buổi chiều, đồng hồ quả lắc, phố xa ngoài cổng · FOLEY: báo giấy sột soạt, guốc Huyền bước trên gạch |
| `ASC-03-02` | `SC-03-KF02` | `T031` | 2 s | AMB: room tone lặng dần, đồng hồ quả lắc · FOLEY: guốc dừng trên gạch, quai cặp siết trong tay |
| `ASC-03-03` | `SC-03-KF03` | `T031.02.901` | 2 s | AMB: đồng hồ quả lắc · FOLEY: vải áo khẽ sột soạt |
| `ASC-03-04` | `SC-03-KF04` | `T034.01` | 4 s | AMB: room tone mỏng dần, chỉ còn đồng hồ quả lắc · FOLEY: guốc dừng hẳn, vải áo khẽ động · LẶNG: giữ khung hình Huyền trong quần trắng |
| `ASC-03-05` | `SC-03-KF05` | `T034.03` | 3 s | AMB: phố Hà Nội xưa, xe kéo, chuông tàu điện xa · FOLEY: guốc trên vỉa hè, giày cao gót gõ nhịp |
| `ASC-03-06` | `SC-03-KF06` | `T034.07.901` | 3 s | AMB: room tone nhà ông phán, đồng hồ quả lắc · FOLEY: tiếng xì xào rất xa, cổng khẽ động |
| `ASC-03-07` | `SC-03-KF07` | `T034.10` | 3 s | AMB: room tone hiện đại rất nhẹ · FOLEY: **`GAP-05`** thông báo ĐT, ngón tay lướt *(subframes: `SC03-KF06f..KF07b`)* |
| `ASC-03-08` | `SC-03-KF08` | `T035.03` | 5 s | AMB: room tone nhà buổi chiều chuyển sang sân nhà, phố xa · FOLEY: guốc bước trên gạch, cổng mở, tiếng xì xào xa dần |
| `ASC-03_01-01` | `SC-03_01-KF01` | `OPEN` | 8 s | AMB: phố Hà Nội chuyển mùa, xe kéo, chuông tàu điện, đàn ca xa, chợ phiên rì rào · FOLEY: kéo cắt vải, máy ảnh chụp, phim rửa trong nước, giày cao gót trên vỉa hè, tiếng cười bạn |
| `ASC-03_01-02` | `SC-03_01-KF02` | `T036.01` | 4 s | AMB: phố chiều, tiếng xì xào xa dần · FOLEY: giày cao gót gõ đều, cổng khép sau lưng |
| `ASC-03_01-03` | `SC-03_01-KF03` | `T037` | 8 s | AMB: `SFX-92` đêm khuya sau mưa tạnh *(bỏ mưa rào `SFX-88`, khớp `subframes`)*, **`SFX-87` giọt hiên nhẹ**, `SFX-32` đồng hồ · FOLEY: `SFX-103` then cổng, bước chân loạng choạng, `SFX-75` chén cơm, mẹ khóc nấc rất khẽ |
| `ASC-03_01-04` | `SC-03_01-KF04` | `T038.01` | 6 s | AMB: room tone nhà buổi chiều, đồng hồ quả lắc, phố xa ngoài cổng · FOLEY: cổng mở, guốc bước trên gạch, quạt gấp mở khẽ, cửa nhà khép |
| `ASC-03_01-05` | `SC-03_01-KF05` | `T039` | 6 s | AMB: sân nhà buổi sáng, xe kéo xa, chim kêu trong vườn · FOLEY: tay nải buộc dây, guốc mẹ xa dần, then cổng cài |
| `ASC-03_01-06` | `SC-03_01-KF06` | `T041` | 4 s | AMB: phố Hàng Gai buổi chiều, xe kéo xa, chuông tàu điện xa · FOLEY: giày cao gót của bạn gõ vỉa hè, kính tủ rung khẽ |
| `ASC-04-01` | `SC-04-KF01` | `OPEN` | 5 s | AMB: sân nhà buổi chiều, phố xa, đồng hồ quả lắc trong nhà · FOLEY: then cổng mở, sách cũ chạm nhau, giày cao gót Huyền xa dần ngoài cổng |
| `ASC-04-02` | `SC-04-KF02` | `T044` | 6 s | AMB: room tone phòng học đêm chuyển sang phố Hàng Gai, đàn ca xa, chuông tàu điện · FOLEY: trang sách lật, bút viết, tiếng cười thanh niên, giày cao gót trên vỉa hè |
| `ASC-04-03` | `SC-04-KF03` | `T046.01` | 5 s | AMB: phố đêm xa dần, room tone hành lang, đồng hồ quả lắc · FOLEY: cổng khép, giày cao gót dừng trên gạch, sách khép lại |
| `ASC-04-04` | `SC-04-KF04` | `T048.901` | 3 s | AMB: room tone hành lang, đồng hồ quả lắc · FOLEY: guốc Huyền xa dần, then cửa khép |
| `ASC-04-05` | `SC-04-KF05` | `T050.01` | 5 s | AMB: room tone buổi trưa, ve kêu ngoài sân, đồng hồ quả lắc xa · FOLEY: hộp lược mở, phong bì giấy sột soạt, lược đặt xuống bàn |
| `ASC-04-06` | `SC-04-KF06` | `T052.01.901` | 4 s | AMB: room tone buổi trưa, ve kêu · FOLEY: giấy thư run nhẹ, bước chân ngoài hành lang dừng lại |
| `ASC-05-01` | `SC-05-KF01` | `OPEN` | 5 s | AMB: room tone buổi trưa, ve kêu ngoài sân, đồng hồ quả lắc xa · FOLEY: bước chân rón rén trên gạch, lá thư đặt xuống bàn gỗ, ghế dịch khẽ |
| `ASC-05-02` | `SC-05-KF02` | `T070` | 3 s | AMB: room tone buổi trưa, ve kêu · FOLEY: giấy sách sột soạt rất khẽ |
| `ASC-05-03` | `SC-05-KF03` | `T074` | 4 s | AMB: room tone buổi trưa, đồng hồ quả lắc · FOLEY: ghế kêu khẽ, hơi thở nghẹn |
| `ASC-05-04` | `SC-05-KF04` | `T077` | 3 s | AMB: room tone buổi trưa, ve kêu xa · FOLEY: hơi thở nghẹn, móng tay chạm gỗ bàn |
| `ASC-05-05` | `SC-05-KF05` | `T078` | 5 s | AMB: room tone buổi trưa, ve kêu, đồng hồ quả lắc · FOLEY: tiếng khóc nghẹn, ghế dịch, giấy thư chạm bàn |
| `ASC-05-06` | `SC-05-KF06` | `T081.02` | 4 s | AMB: room tone hành lang trưa, ve kêu xa · FOLEY: bước chân Huyền dừng trên gạch, áo dài sột soạt |
| `ASC-05-07` | `SC-05-KF07` | `T083.13` | 6 s | AMB: room tone nhà nhiều buổi nối nhau, phố xa, đồng hồ quả lắc · FOLEY: cổng khép, bước chân tránh nhau trên gạch, trang sách lật chậm |
| `ASC-06-01` | `SC-06-KF01` | `OPEN` | 6 s | AMB: room tone nhà nhiều buổi nối nhau, phố xa, đồng hồ quả lắc · FOLEY: cổng khép, bước chân tránh nhau trên gạch, trang sách lật chậm, quạt phe phẩy |
| `ASC-06-02` | `SC-06-KF02` | `T093.02` | 6 s | AMB: room tone phòng trọ, phố xa, đĩa kèn chưa quay · FOLEY: cửa mở, ghế dịch, cười nói thanh niên, giày cao gót trên sàn gỗ |
| `ASC-06-03` | `SC-06-KF03` | `T096.04` | 5 s | AMB: đĩa kèn valse cũ, room tone phòng trọ, cười nói · FOLEY: kim đĩa kèn chạm rãnh, giày nhảy trên sàn gỗ, váy áo sột soạt |
| `ASC-06-04` | `SC-06-KF04` | `T098.01` | 6 s | AMB: đĩa kèn valse, room tone phòng trọ · FOLEY: giày chạm nhau, sàn gỗ kêu, hơi thở gấp, váy áo sột soạt |
| `ASC-06-05` | `SC-06-KF05` | `T101.01` | 4 s | AMB: đĩa kèn valse chậm lại, room tone phòng trọ · FOLEY: giày dừng trên sàn, ghế kêu, hơi thở gấp |
| `ASC-06-06` | `SC-06-KF06` | `T105.06` | 3 s | AMB: room tone gác vắng, phố xa, đồng hồ quả lắc · FOLEY: cặp mở, giấy rơi, ngón tay run |
| `ASC-06-07` | `SC-06-KF07` | `T105.10` | 5 s | AMB: room tone gác chiều chuyển tối, phố xa nhỏ dần · FOLEY: cặp sách gập lại, chăn bông sột soạt, hơi thở gấp rồi chậm |
| `ASC-06-08` | `SC-06-KF08` | `T108` | 6 s | AMB: room tone đêm, đồng hồ quả lắc điểm ba giờ, tiếng qua vách mờ, côn trùng sân · FOLEY: dép dừa trên gạch, thang gỗ kêu khẽ, ghế mây dịch, cửa sổ mở |
| `ASC-06-09` | `SC-06-KF09` | `T110.01` | 4 s | AMB: room tone phòng học đêm, côn trùng sân, đồng hồ quả lắc xa · FOLEY: bước chân xuống thang, dép trên gạch, ghế mây kêu khẽ |
| `ASC-07-01` | `SC-07-KF01` | `OPEN` | 5 s | AMB: room tone phòng học đêm, côn trùng sân, đồng hồ quả lắc xa · FOLEY: dép Lưu dừng trên gạch, ghế mây kêu khẽ |
| `ASC-07-02` | `SC-07-KF02` | `T124.02` | 5 s | AMB: côn trùng ngoài sân, đồng hồ quả lắc xa · FOLEY: sách đặt xuống bàn, ghế mây dịch nhẹ |
| `ASC-07-03` | `SC-07-KF03` | `T124.02` | 4 s | AMB: côn trùng sân, đồng hồ xa · FOLEY: ghế mây, sách trên bàn |
| `ASC-07-04` | `SC-07-KF04` | `T124.03` | 8 s | AMB: room tone đêm, côn trùng sân xa dần · FOLEY: ghế mây, áo sột soạt, cửa gỗ khép, hơi thở gần |
| `ASC-07-05` | `SC-07-KF05` | `T129.901` | 6 s | AMB: room tone sáng, phố xa, chim sân · FOLEY: giường kêu, áo sột soạt, hơi thở run |
| `ASC-08-01` | `SC-08-KF01` | `OPEN` | 4 s | AMB: côn trùng đêm chuyển chim sáng, phố xa · FOLEY: cửa sổ mở, giấy thư sột soạt |
| `ASC-08-02` | `SC-08-KF02` | `T132.03` | 6 s | AMB: room tone sáng, phố xa, chim sân · FOLEY: bút viết giấy, phong bì gấp, tiền chạm bàn |
| `ASC-08-03` | `SC-08-KF03` | `T133.03` | 5 s | AMB: room tone nhiều buổi, phố xa, đồng hồ quả lắc · FOLEY: hộp thư mở đóng, sách lật, kéo vải xa |
| `ASC-08-04` | `SC-08-KF04` | `T133.05` | 5 s | AMB: room tone bữa cơm, đồng hồ quả lắc, phố tối xa · FOLEY: ghế dịch, chén đũa dừng, quạt ngừng |
| `ASC-08-05` | `SC-08-KF05` | `T137.04` | 4 s | AMB: room tone bữa cơm, đồng hồ quả lắc · FOLEY: đũa chạm chén, quạt phe phẩy |
| `ASC-08-06` | `SC-08-KF06` | `T139` | 4 s | AMB: room tone bữa cơm cắt ngang, đồng hồ chạy · FOLEY: tay đập bàn, chén trà chạm đĩa, ghế dịch |
| `ASC-08-07` | `SC-08-KF07` | `T143` | 8 s | AMB: room tone nhiều ngày, phố xa, còi tàu xa · FOLEY: then cửa, kéo vải, hộp thư mở, giấy lịch xé |
| `ASC-08-08` | `SC-08-KF08` | `T147` | 6 s | AMB: mưa mái tôn nhỏ, còi tàu xa, room tone phòng trọ · FOLEY: sách khép, ghế dịch khẽ rồi yên |
| `ASC-08-09` | `SC-08-KF09` | `T147` | 5 s | AMB: mưa mái tôn, còi tàu xa · FOLEY: giấy thư cũ sột soạt, ghế dịch |
| `ASC-08-10` | `SC-08-KF10` | `T148` | 6 s | AMB: room tone nhà sáng, phố xa · FOLEY: guốc mẹ dừng ngưỡng cửa, sách giấy sột soạt |
| `ASC-08-11` | `SC-08-KF11` | `T148` | 4 s | AMB: nhà yên lạ, đồng hồ quả lắc · FOLEY: guốc mẹ dừng, tay áo sột soạt |
| `ASC-08-12` | `SC-08-KF12` | `T149` | 6 s | AMB: nhà yên, đồng hồ quả lắc xa, họ hàng xì xào rất nhỏ rồi tắt · FOLEY: lưng chạm cửa gỗ, vải áo sột soạt, hơi thở nghẹn · NHẠC: piano đơn một nốt trầm lặp chậm, dây đàn kéo dài rất nhỏ, không trống, không cao trào rẻ |
| `ASC-08-13` | `SC-08-KF13` | `T150.025` | 6 s | AMB: room tone phòng khách sáng, họ hàng xì xào xa, phố xa · FOLEY: kéo cắt vải đều, thước dây trượt, hoa cưới sột soạt |
| `ASC-08-14` | `SC-08-KF14` | `T152.03` | 5 s | AMB: room tone phòng khách, phố ngoài cổng · FOLEY: thước dây, kéo dừng, còi ô tô gần |
| `ASC-09-01` | `SC-09-KF01` | `OPEN` | 6 s | AMB: `SFX-90` tiệc cưới, `SFX-106` ô tô đỗ · FOLEY: **`GAP-03`** pháo cưới xa (`SC09-KF01a..c`), ly chạm, ghế dịch · NHẠC DIEGETIC: `BGM-43` (*worldize* LPF khi vào phòng tân hôn) |
| `ASC-09-02` | `SC-09-KF02` | `T161.01` | 6 s | AMB: room tone phòng ngủ nhà Kim, tiệc cưới xa dần ngoài phố, đồng hồ phòng khách vọng vào · FOLEY: trang sức đặt lên bàn từng món |
| `ASC-09-03` | `SC-09-KF03` | `T176` | 5 s | AMB: room tone, đồng hồ xa gõ một tiếng · FOLEY: ghế trang điểm dịch khẽ · LẶNG: giữ room tone sau câu của Kim |
| `ASC-09-04` | `SC-09-KF04` | `T177.06` | 5 s | AMB: room tone phòng ngủ, tiếng thở Kim nặng mùi rượu · FOLEY: vải vét cọ áo gấm, ghế trang điểm kêu khẽ |
| `ASC-09-05` | `SC-09-KF05` | `T179.05` | 6 s | AMB: room tone phòng ngủ, tiếng ngáy Kim, xe kéo xa ngoài phố · FOLEY: nệm giường lún xuống, vải áo sột soạt · LẶNG: không nhạc |
| `ASC-09-06` | `SC-09-KF06` | `T181.03` | 5 s | AMB: nhà Kim buổi sáng, phố Hà Nội, người hầu đi lại · FOLEY: ly chạm nhau khi dọn, gương đặt xuống, còi ô tô xa · J/L-CUT: còi ô tô kéo sang trường đua cảnh 10 |
| `ASC-10-01` | `SC-10-KF01` | `OPEN` | 6 s | AMB: **`GAP-09`** trường đua ngoài trời/vó ngựa (`29` dòng `subframes`), `SFX-93` phố · FOLEY: vé cá ngựa xé, ly chạm, `SFX-106` ô tô |
| `ASC-10-02` | `SC-10-KF02` | `T184` | 5 s | AMB: **`GAP-09`** đám đông trường đua reo khi ngựa về đích · FOLEY: vỗ tay, vé cá ngựa vẫy, ly nâng |
| `ASC-10-03` | `SC-10-KF03` | `T185.02` | 6 s | AMB: động cơ ô tô, còi xe, tàu điện leng keng chuyển room tone nhà Kim · FOLEY: bánh xe rít, vải áo dài bay, tách chè chạm đĩa |
| `ASC-10-04` | `SC-10-KF04` | `T189.02` | 3–5 s* (`0.0 s` SF) | AMB: room tone phòng ngủ, đồng hồ gõ mười hai tiếng xa, phố đêm · FOLEY: tiếng ngáy Kim, chăn kéo lên, chăn sột soạt · LẶNG: giữ room tone sau tiếng đồng hồ |
| `ASC-10-05` | `SC-10-KF05` | `T191.02` | 3–5 s* (`0.0 s` SF) | AMB: nhà Kim buổi sáng, chim ngoài sân, ô tô Tân nổ máy xa ngoài cổng · FOLEY: cửa tủ gương mở khẽ, vải áo dài rút khỏi móc, bước chân Tân dừng trên gạch hoa |
| `ASC-10-06` | `SC-10-KF06` | `T194` | 5 s | AMB: room tone, ô tô ngoài cổng · FOLEY: vải áo dài sột soạt, cửa phòng khép, động cơ ô tô xa dần |
| `ASC-10-07` | `SC-10-KF07` | `T195` | 3–5 s* (`0.0 s` SF) | AMB: room tone phòng ăn, phố tối ngoài cổng · FOLEY: chén đũa chạm nhau, ghế dịch mạnh, ly nước đặt xuống bàn |
| `ASC-10-08` | `SC-10-KF08` | `T200` | 5 s | AMB: room tone phòng ăn, đồng hồ xa · FOLEY: đũa gắp rau, chén chạm đĩa, tiếng thở dài của Huyền rất khẽ |
| `ASC-10-09` | `SC-10-KF09` | `T201.24` | 8 s | AMB: phòng khách tiếp khách, ly rượu, nhạc khiêu vũ xa, phố ngoài cổng · FOLEY: tách chè, ly rượu nâng lên, ghế kéo, tiếng cười khách, ly chạm nhau |
| `ASC-10-10` | `SC-10-KF10` | `T205.01` | 3–5 s* (`0.0 s` SF) | AMB: room tone phòng khách, ô tô Tân ngoài cổng nổ máy · FOLEY: vải áo lụa sột soạt, cửa mở, động cơ xe ran lên |
| `ASC-10-11` | `SC-10-KF11` | `T206.04` | 3–5 s* (`0.0 s` SF) | AMB: room tone nhà Kim, phố ngoài cổng, người hầu đi lại xa · FOLEY: ly rượu chạm nhau, ghế dịch trên gạch hoa, chìa khóa ô tô xoay trong tay Tân |
| `ASC-10-12` | `SC-10-KF12` | `T211.02` | 3–5 s* (`0.0 s` SF) | AMB: room tone nhà Kim chuyển sang động cơ ô tô và gió đường rừng · FOLEY: ly rượu đặt xuống, then cổng mở, bánh xe lăn trên đường |
| `ASC-11-01` | `SC-11-KF01` | `OPEN` | 8 s | AMB: động cơ ô tô trên đường Lạng Sơn, gió rừng lùa qua cửa xe, chim rừng gọi xa, suối xa, gió đồi cỏ · FOLEY: bánh xe nghiến sỏi, tóc và tà áo bay trong gió, bà Hội ngáy khẽ theo nhịp xe, ly rượu chạm nhau, vải khăn picnic lay trong gió, giày cao gót bước trên cỏ mềm |
| `ASC-11-02` | `SC-11-KF02` | `T212.006` | 4 s* | AMB động cơ + gió núi; FOLEY vải khăn lay. |
| `ASC-11-03` | `SC-11-KF03` | `T213.002.04` | 4 s* | AMB gió thung lũng; LẶNG trước khi Tân chạm tay. |
| `ASC-11-04` | `SC-11-KF04` | `T213.02.03` | 3–5 s* (`0.0 s` SF) | AMB: gió rừng, suối xa, chim gọi nhau · FOLEY: vải áo cọ nhau, hơi thở gần, cỏ mềm dưới giày |
| `ASC-11-05` | `SC-11-KF05` | `T215.02.01` | 3,5 s* | AMB động cơ đều; FOLEY gió cửa kính. |
| `ASC-11-06` | `SC-11-KF06` | `T215.02.04` | 3–5 s* (`0.0 s` SF) | AMB: cánh đồng đêm, dế kêu, gió qua lúa, ô tô xa rất thưa · FOLEY: cửa xe khép khẽ, da ghế cọ nhau, vải lụa sột soạt, hơi thở gần · LẶNG: giữ tiếng dế và gió đồng sau lời dẫn |
| `ASC-11-07` | `SC-11-KF07` | `T216.002` | 4 s* | AMB dế đồng đêm; FOLEY lụa sột soạt rất khẽ. |
| `ASC-11-08` | `SC-11-KF08` | `T219.01.03` | 4 s* | AMB dế + gió đồng (không nhạc dâng). |
| `ASC-11-09` | `SC-11-KF09` | `T219.02.05` | 5 s | AMB: tiếng dế và gió đồng nhỏ dần · FOLEY: động cơ khởi động, bánh xe lăn trên đường |
| `ASC-11-10` | `SC-11-KF10` | `T220.03.901` | 3–5 s* (`0.0 s` SF) | AMB: không gian buổi sáng, tiếng bước chân người hầu · FOLEY: tiếng then cửa |
| `ASC-12-01` | `SC-12-KF01` | `OPEN` | 6 s | AMB: room tone nhà Kim buổi chiều, phố ngoài cổng xa · FOLEY: đồng hồ tích tắc, tách trà đặt xuống bàn |
| `ASC-12-02` | `SC-12-KF02` | `T230.005` | 4,5 s* | AMB room tone lạnh; đồng hồ tích tắc nặng. |
| `ASC-12-03` | `SC-12-KF03` | `T232` | 3,5 s* | AMB `SFX-92` căng đặc · **WITHHOLD cú đánh/bất tỉnh `T233` (`SC12-KF03d..g` `162.8–185.4 s`):** **`intentional silence` tuyệt đối**, cấm Foley đánh giả |
| `ASC-12-04` | `SC-12-KF04` | `T233` | 3–5 s* (`0.0 s` SF) | **WITHHOLD `T233` → `intentional silence` (`SFX-92` `−44 LUFS`)**; bút chì/chăn vải chỉ chạy từ beat sau khi Huyền tỉnh (`KF04b+`) |
| `ASC-12-05` | `SC-12-KF05` | `T236` | 4,5 s* | AMB phòng ngủ lặng; FOLEY vải áo chạm gạch. |
| `ASC-12-06` | `SC-12-KF06` | `T237.01.02` | 3–5 s* (`0.0 s` SF) | AMB: room tone nhà Kim, đồng hồ xa · FOLEY: giấy đẩy trên mặt bàn, ghế dịch |
| `ASC-12-07` | `SC-12-KF07` | `T241.05.03` | 5 s* | FOLEY bút chì cào giấy, tờ giấy gấp đôi bỏ túi. |
| `ASC-12-08` | `SC-12-KF08` | `T241.05.05` | 3–5 s* (`0.0 s` SF) | AMB: room tone nhà Kim, phố xa · FOLEY: giấy gấp, cửa đóng, bước chân xa dần |
| `ASC-13-01` | `SC-13-KF01` | `OPEN` | 6 s | AMB: bếp đêm, phố khuya xa · FOLEY: bát cơm đặt xuống, cửa đập thình thình, chậu thau nước |
| `ASC-13-02` | `SC-13-KF02` | `T242.01.02` | 4,5 s* | AMB sân nhà lạnh; FOLEY cổng khép sau lưng. |
| `ASC-13-03` | `SC-13-KF03` | `T242.025` | 6 s | AMB: sân cuội, `SFX-93` phố xa · **DIEGETIC: `GAP-02` violon ẻo lả (`SC13-KF03a..g`, *worldize* sảnh cẩm thạch)** · FOLEY: `SFX-103` cổng sắt, giày sân cuội, thang lim |
| `ASC-13-04` | `SC-13-KF04` | `T242.04` | 4 s* | AMB bếp đêm; đồng hồ xa điểm giờ. |
| `ASC-13-05` | `SC-13-KF05` | `T242.07.03` | 4 s* | AMB phòng khách sang im phắc sau tiếng violon. |
| `ASC-13-06` | `SC-13-KF06` | `T244.03` | 4,5 s* | AMB room tone; FOLEY nắp tủ bạc khép nhẹ. |
| `ASC-13-07` | `SC-13-KF07` | `T245.01` | 5 s | *Diễn ra **SAU** `KF08` (`408.6 s`)* · AMB: `SFX-98` xó bếp đêm · FOLEY: `SFX-28` + **`GAP-07`** xé *nhật trình* sắc, đèn dầu khẽ |
| `ASC-13-08` | `SC-13-KF08` | `T245.01` | 4 s* | *Diễn ra **TRƯỚC** `KF07` (`391.0 s`)* · FOLEY: `SFX-28` xé *giấy nhận thực* (`KF08b`), `SFX-101` hai nhẫn rơi sàn cẩm thạch, bước chân xa |
| `ASC-13-09` | `SC-13-KF09` | `T247.01.03` | 4 s* | AMB room tone sáng vắng; đồng hồ đều. |
| `ASC-13-10` | `SC-13-KF10` | `T247.02.03` | 4 s* | FOLEY khóa va ly bấm khép; còi tàu xa J-cut. |
| `ASC-13-11` | `SC-13-KF11` | `T247.02.08` | 3–5 s* | AMB: `SFX-100` + **`GAP-04`** tàu chạy ray, gió qua cửa toa · FOLEY: còi tàu xa, va ly chạm ghế, `SFX-28` giấy vé · J/L-CUT sang `SC-14` |
| `ASC-13-12` | `SC-13-KF12` | `T247.05.03` | 4,5 s* | AMB sân ga & phố Sài Gòn ồn lạ lẫm. |
| `ASC-14-01` | `SC-14-KF01` | `OPEN` | 3–5 s* | AMB: phố Sài Gòn, mưa rào, khách sạn đông khách, tàu điện · FOLEY: bánh va ly trên vỉa hè ướt, đồng xu đếm ít dần, cửa khách sạn đóng |
| `ASC-14-02` | `SC-14-KF02` | `T248.005` | 4,5 s* | AMB phố lạ, tàu điện; FOLEY bánh va ly dừng. |
| `ASC-14-03` | `SC-14-KF03` | `T248.01c` | 4 s* | AMB phố chiều nặng; FOLEY đồng xu chạm gỗ. |
| `ASC-14-04` | `SC-14-KF04` | `T248.02d` | 4 s* | AMB: sảnh KS Sài Gòn ồn thì thầm + **`GAP-10`** quạt trần cũ xoay chậm (`SC14-KF04a`; *lưu ý `KF02e` là quạt dừng*) |
| `ASC-14-05` | `SC-14-KF05` | `T249.05` | 4 s* | AMB mưa rào nhẹ bắt đầu sau cửa chớp. |
| `ASC-14-06` | `SC-14-KF06` | `T250.01` | 5 s* | AMB mưa rào ngoài mái tôn; FOLEY then cửa khép. |
| `ASC-14-07` | `SC-14-KF07` | `T250.03` | 5 s* | AMB mưa ngớt nhỏ; room tone nặng lặng. |
| `ASC-14-08` | `SC-14-KF08` | `T251.04` | 4 s* | AMB phố Sài Gòn đêm nối sáng; tàu điện xa. |
| `ASC-14-09` | `SC-14-KF09` | `T252.09` | 5 s* | AMB room tone câm lặng, chỉ mưa xa dứt. |
| `ASC-15-01` | `SC-15-KF01` | `OPEN` | 3–5 s* | *Bắt đầu lúc `31.9 s` (SAU `KF02`)* · AMB: **`GAP-04`** tàu về Bắc, `SFX-100` ga, `SFX-93` phố Hà Nội · FOLEY: bước chân, va ly đặt xuống |
| `ASC-15-02` | `SC-15-KF02` | `T260.01` | 4 s* | *Mở đầu `SC-15` (`0.0–31.9 s`)* · AMB: **`GAP-11`** biển xám/cảng sương mù, còi tàu thủy rời Pháp → cuối đoạn J-cut **`GAP-04`** về khoang tàu |
| `ASC-15-03` | `SC-15-KF03` | `T260.04` | 4,5 s* | AMB: **`GAP-04`** bánh sắt đều đặn · FOLEY: **còi tàu rít đêm one-shot** (`SC15-KF03c`) gọi giật Huyền dậy |
| `ASC-15-04` | `SC-15-KF04` | `T260.09` | 4,5 s* | AMB phố Hà Nội chiều đông rì rào. |
| `ASC-15-05` | `SC-15-KF05` | `T260.14` | 4 s* | AMB đồng hồ quả lắc xa, rất nhỏ. |
| `ASC-15-06` | `SC-15-KF06` | `T260.18` | 4 s* | AMB room tone câm, gió chiều lùa lá. |
| `ASC-15-07` | `SC-15-KF07` | `T260.24` | 4,5 s* | AMB phố thưa dần; bước chân chậm nặng. |
| `ASC-15-08` | `SC-15-KF08` | `T260.26` | 4,5 s* | AMB nhạc muffled qua rèm, phố đêm; FOLEY cửa khép. |
| `ASC-15-09` | `SC-15-KF09` | `T260.33` | 5 s* | AMB room tone đêm khuya phố đèn đỏ. |
| `ASC-16-01` | `SC-16-KF01` | `OPEN` | 3–5 s* | AMB: room tone phòng đèn đỏ, phố đêm xa · FOLEY: quyển vở đặt xuống, nước rót, vỏ hạt dưa |
| `ASC-16-02` | `SC-16-KF02` | `T302.01` | 4,5 s* | AMB room tone đặc; FOLEY bìa vở khép. |
| `ASC-16-03` | `SC-16-KF03` | `T303.01` | 4 s* | FOLEY: **`GAP-06`** hơi thuốc lào khẽ (`SC16-KF03a`); phòng im `SFX-92` `−44 LUFS` |
| `ASC-16-04` | `SC-16-KF04` | `T306.025` | 5 s* | AMB phố đêm rất xa; LẶNG hoàn toàn nhạc. |
| `ASC-16-05` | `SC-16-KF05` | `T306.05` | 4,5 s* | AMB room tone phòng khuya (0 nhạc). |
| `ASC-17-01` | `SC-17-KF01` | `OPEN` | 3–5 s* | AMB: `SFX-92`, `SFX-32` xa · FOLEY: `SFX-28` trang vở lật, **`GAP-06`** thuốc lào phụ (`SC17-KF01a`) |
| `ASC-17-02` | `SC-17-KF02` | `T324.01` | 4 s* | AMB room tone; đồng hồ xa. |
| `ASC-17-03` | `SC-17-KF03` | `T325` | 4 s* | AMB room tone dịu. |
| `ASC-17-04` | `SC-17-KF04` | `T327.01` | 5 s* | AMB đồng hồ xa gõ một tiếng; LẶNG. |
| `ASC-18-01` | `SC-18-KF01` | `OPEN` | 3–5 s* | AMB: mưa phùn, phố đêm, đồng hồ · FOLEY: bước chân xuống thang, chén nước |
| `ASC-18-02` | `SC-18-KF02` | `T332.01` | 4,5 s* | AMB mưa phùn gió bấc; chuông đồng hồ 4 tiếng. |
| `ASC-18-03` | `SC-18-KF03` | `T334` | 4,5 s* | AMB mưa phùn; room tone lạnh. |
| `ASC-18-04` | `SC-18-KF04` | `T335.02` | 5 s* | FOLEY vải nỉ phủi bụi khẽ; LẶNG nặng. |
| `ASC-19-01` | `SC-19-KF01` | `OPEN` | 3–5 s* | AMB: room tone đêm khuya · FOLEY: trang vở khép |
| `ASC-19-02` | `SC-19-KF02` | `T343.003` | 4 s* | AMB room tone đêm khuya. |
| `ASC-19-03` | `SC-19-KF03` | `T343.005.01` | 3–5 s* | AMB: tiếng phố đêm nhỏ dần · NHẠC: trầm, tiết chế, không bi lụy |
| `ASC-19-04` | `SC-19-KF04` | `T343.13` | 5 s* | NHẠC trầm tiết chế cực nhẹ (không bi lụy). |
| `ASC-19-05` | `SC-19-KF05` | `T343.15.901` | 3–5 s* | *Khóa bối cảnh: phòng đèn dầu Hà Nội (khớp `06` + `subframes/SC16-20.md`; `06_VISUAL_STORYBOARD.md:309` còn ghi cũ *Sài Gòn đã sáng*)* · AMB: `SFX-92` rút sang `SFX-99` bình minh · FOLEY: `SFX-103` cửa mở nhẹ |
| `ASC-20-01` | `SC-20-KF01` | `OPEN` | 3–5 s* | AMB: phố Hà Nội bình minh, xe kéo, chim sẻ · FOLEY: cửa sổ mở khẽ, trang vở khép |
| `ASC-20-02` | `SC-20-KF02` | `T346.01.901` | 4,5 s* | AMB phố Hà Nội bình minh, xe kéo, chim sẻ. |
| `ASC-20-03` | `SC-20-KF03` | `T346.02` | 4 s* | FOLEY trang vở khép cuối cùng. |
| `ASC-20-04` | `SC-20-KF04` | `T347.04` | 5 s* | AMB bình minh dịu, giảm dần để vào bookend. |
| `ASC-20-05` | `SC-20-KF05` | `T348.02` | 4,5 s* | AMB phố sớm rút êm sang `BGM-39` (`60,03 s`). |

## 5. Bốn bài kiểm nghe & bàn giao bắt buộc trước khi duyệt bản dựng

1. **Test nhắm mắt (tắt hình):** nghe đoạn mẫu mưa (`SC-08`/`SC-14`), lễ cưới (`SC-09` có `GAP-03`), trường đua (`SC-10` `GAP-09`), phòng nhảy/phố (`SC-06`/`SC-10`), vùng lặng (`SC-12` tại cú đánh/bất tỉnh `T233`, `SC-16`, `SC-18`), bình minh (`SC-20`), và `Epilogue` (`60,0 s`) — nhắm mắt phải nhận ra đúng nơi chốn, thời tiết và khoảng cách `PoA`.
2. **Test tắt tiếng nhìn hình + đối chiếu Foley `subframes/*.md`:** mọi nguồn âm nhìn thấy trong `06` **và `subframes/*.md`** (mưa, nền gạch ướt sau mưa tạnh, tiệc, pháo, trường đua, quạt trần, thuốc lào, tách, kéo, vở, cửa, xe, tàu) đều có cue thật hoặc lý do `intentional silence` đã ghi ở `§2`.
3. **Test gập mono / loa điện thoại & kiểm EQ `1–4 kHz`:** kiểm tra không triệt pha, lời thoại nổi rõ trên loa điện thoại nhỏ ngay cả tại cảnh mưa/tiệc cưới (`BGM-43`, `SFX-88`, `SFX-90`), xác nhận bus `BGM`/`AMB` đã cắt pocket `2–4 dB` vùng `1–3.5 kHz`.
4. **Retime, Stem `DM&E` & Mix Audit cuối:** khi hoàn tất đủ `785` WAV (`durations.json` sau khi duyệt gen lại `5` câu hook `SC-01` và loại `4` WAV cũ cuối `SC-01`), xuất: (a) bảng `LUFS` `19` giọng (`27` nhãn vai `voices.json`) trước–sau, (b) `below_voice_db` đo thật (`[10, 30]` theo `pack.json`), (c) `3` stem **`D` / `M` / `E`** (+ bản **`M&E`** sạch cho `EN`/`JA`), (d) xác nhận toàn video đạt **`−14.0 LUFS` / `TP ≤ −1.5 dBTP`** và ghi nhận `LRA` đo thật.
