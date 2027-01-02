# 06b — Audio Design · *Làm Đĩ* (`AMN-16`, bản dài `16:9`)

> **Đồng bộ `2026-12-29` (nguồn duy nhất cho thiết kế âm thanh `AMN-16` bản dài):**
> - **Thượng nguồn:** [05_SCRIPT.md](05_SCRIPT.md) (`21` cảnh + `Epilogue 60,0 s`, **`785` `T-ID`**, **`117` block `[HÌNH/ÂM]` truyện thật** + `10` dòng `PRODUCTION TAKE` `SC-01..SC-09`; lưu ý cục bộ `T048`/`T083.07` sửa câu chữ nhỏ chưa commit, không đổi `T-ID`/âm thanh), [05b_VOICE_PRODUCTION.md](05b_VOICE_PRODUCTION.md) (`19` giọng thật / `27` nhãn vai trong `voices.json`, thông số tạo giọng xem `05b`; `NGƯỜI DẪN` chậm `90%`; `5` câu hook `SC-01` chờ duyệt thu lại), [06_COMIC_PAGE_DIRECTION.md](06_COMIC_PAGE_DIRECTION.md) (`166` `KF` + `10` `END` + `51` nhịp `SC-01`), và [06_VISUAL_STORYBOARD.md](06_VISUAL_STORYBOARD.md).
> - **Đồng bộ `subframes/` (`1,373` nhịp `SC-02..SC-20`, tổng `1,424` nhịp / `7,314.63 s` đo thật chưa tính `Epilogue 60,0 s`):** [SC02-05.md](subframes/SC02-05.md) *(lưu ý `SC-02` còn bảng 8 cột cũ; `SC-03..SC-05` đã nâng 11 cột `BP-05`)*, [SC06-09.md](subframes/SC06-09.md), [SC10-12.md](subframes/SC10-12.md), [SC13-15.md](subframes/SC13-15.md), [SC16-20.md](subframes/SC16-20.md). File `06b` này giữ vai trò nguồn duy nhất cho cue âm thanh (không nhân bản cột âm sang 5 file `subframes/`).
> - **Quy chuẩn kênh & kho chung:** [`pack.json`](../../../../pack.json) (`−14.0 LUFS`, `−1.5 dBTP`, `bed_below_db: [10, 30]`), [Voice-Acting-and-Sound-Direction.md](../../../../Channel/Voice-Acting-and-Sound-Direction.md), [BGM/README.md](../../../../../../Resources/Audio/BGM/README.md), [SFX/README.md](../../../../../../Resources/Audio/SFX/README.md), [Outro/README.md](../../../../../../Resources/Audio/Outro/README.md) (`AMN-16` **chưa** có `OUTRO-nn` riêng — **cấm** dùng `OUTRO-01` của `AMN-8`).
> - **Kiểm chứng kho stock (`2026-12-29`):** `check_stock.py` (`--format long --lang vi`, lệnh chuẩn tại tài liệu công cụ dựng) → **exit `0`**, **`98 codes, 0 missing and not declared new`** (`9` `BGM` + `83` `SFX` đang dùng + `5` `SFX` dự phòng/ứng viên + `1` `OUTRO-01` nhắc cấm dùng; đã tạo đủ `BGM-46`, `SFX-113..123`, `SFX-124..134`, `SFX-135..151` + `Tier 2` `_take2..4` và tái dùng `SFX-51` ngày `2026-12-29`; công cụ chỉ quét `06_VISUAL_STORYBOARD.md` & `06b_AUDIO_DESIGN.md`, không quét `subframes/*.md`).
>
> *Thay thế hoàn toàn bản cũ `2026-12-23` (`64` cảnh, stock `pending`) và cập nhật bổ sung từ bản `2026-12-29 00:19` (đo `LUFS` thật từng file, đồng bộ `subframes/`, bổ sung `BGM` arc, `PoA`/`Worldizing`, EQ `1–4 kHz` pocket, `DM&E` stems và `GAP-09..10`). **Bổ sung sản xuất thực tế `2027-01-01` (Full Score `Option C` `BGM-47..56`, bộ trộn `stem-v3`, trần tăng gain `SFX` `+6.0 dB` và dâng nhạc thủ công `Cách C` cho series) xem [§6](#6-cập-nhật-sản-xuất-thực-tế-2027-01-01--option-c-stem-v3--trần-sfx). Cập nhật chính thức **`EP01_FULL` (`SC-01 → SC-03.01 + SCR-04`, loại `BGM-57`, khóa `100%` 1930s, thêm `SFX-152/153`, giữ `100%` Foley/Ambience, `SC-04 → Epilogue` giữ nguyên `100%`)** ngày `2027-01-02` xem [§6d](#6d-khóa-âm-thanh-chính-thức-ep01_full-sc-01--sc-0301--scr-04-2027-01-02).***

## 0. Khóa âm thanh điện ảnh, `PoA` / *Worldizing*, `1–4 kHz` Pocket & `DM&E`

- **Chuẩn xuất toàn video (ưu tiên [`pack.json`](../../../../pack.json)):** **`−14.0 LUFS` integrated**, **True Peak `≤ −1.5 dBTP`** (chặt hơn trần web chung `−1.0 dBTP`), `bed_below_db: [10, 30]`, kiểm tra gập mono & loa điện thoại trước khi duyệt. Báo cáo `LRA` đo thật sau khi render.
- **4 lớp & mục tiêu hiệu dụng đo thật (`LUFS` — bỏ toàn bộ offset dB tĩnh cũ):**
  1. **Voice (lớp chính):** lấy median `LUFS` của **`NGƯỜI DẪN`** (`Ngoc Ngan`, `90%` tốc độ) làm mốc; chuẩn hóa toàn bộ `19` giọng thật (`27` nhãn vai `voices.json`) về mốc (giữ `~50%` chênh lệch từng clip để giữ thì thầm/gắt). Đo và xuất bảng trước–sau khi mix.
  2. **Ambience bed (chạy xuyên cut):** **`−36…−40 LUFS`** hiệu dụng (mưa/đám đông/phố **`−34…−36 LUFS`**); J-cut vào trước hình **`1,0–1,5 s`**, L-cut đuôi **`1,0–1,5 s`**, fade **`~1,4 s`**. Cấm chỉ chạy establishing `2–4 s` rồi tắt. Vùng lặng giữ room tone **`−42…−46 LUFS`**; **im tuyệt đối chỉ ở `Epilogue` sau chữ cuối / mốc đen cuối phim**.
  3. **Foley vật chứng / hành động:** đỉnh **`−28…−32 LUFS`** hiệu dụng. Phủ đủ mọi hành động cận trong `06` **và `subframes/*.md`** (cửa/then, mũ rơi, giấy/thư/báo, kéo vải, chén đũa, nhẫn, guốc, đồng hồ, ô tô, vở/nhật ký, quạt trần, trường đua, thuốc lào).
  4. **Diegetic music & Score:** diegetic **`−32…−36 LUFS`** (muffled qua tường/rèm/cửa); score **sidechain-duck dưới thoại** (mục tiêu **`−34…−38 LUFS`** khi có VO, hạ thêm `2–3 dB` ở cảnh mưa/tiệc cưới; không vượt `bed_below_db`). **Công thức bắt buộc:** `gain_db = LUFS mục tiêu − LUFS file đo thật` *(lớp thấp hơn voice `> 40 dB` coi như mất tiếng).*
- **Điểm nghe (`PoA`), Phối cảnh âm thanh & *Worldizing*:**
  - **`PoA` (Point of Audition):** đi theo góc nhìn/trạng thái tâm lý của camera (vd: cảnh đêm đèn đỏ nghe thế giới qua tai Huyền/Quý trong phòng kín; cảnh `SC-12` tại cú đánh/bất tỉnh `T233` nghe sự im lặng nặng đặc như tai Huyền ù đi).
  - **Khoảng cách theo cỡ cảnh:** `WS`/`MLS` có reverb phòng nhẹ & lùi `2–4 dB` phần high-mid; `CU`/`ECU` vật chứng (giấy, nhẫn, kéo, đồng hồ) thu khô & rõ chi tiết hơn.
  - ***Worldizing* nhạc diegetic:** `SFX-96` (jazz đèn đỏ), `BGM-43` (nhạc cưới ngoài sảnh khi vào phòng tân hôn), `BGM-44` (đĩa kèn parlor), `BGM-46` (violon biệt thự Tân) phải qua LPF (`~1.2–2.2 kHz` khi đóng cửa/qua rèm) + early reflections ngắn — không dán khô phẳng như nhạc nền.
- **Khoét tần số thoại (`1–4 kHz` pocket):** đặt EQ cắt **`2–4 dB`** quanh **`1–3.5 kHz`** trên bus `BGM`/`AMB` khi có thoại (chỉ duck volume không đủ chống đè chữ), kèm HPF `50–80 Hz` tránh ù sub-bass.
- **Kiến trúc tách `DM&E` stems (phục vụ tái bản `VI` / `EN` / `JA`):** xuất song song **`D`** (Dialogue), **`M`** (Music: `BGM` + diegetic music), **`E`** (Effects: ambience + Foley) để tái dùng nền **`M&E`** sạch khi lồng tiếng ngôn ngữ khác.
- **Nguồn âm nhìn thấy phải nghe thấy (`AV Matrix`):** mưa/nền ướt, tiệc cưới, phòng nhảy, trường đua, tàu/ô tô, cửa/tách/nhẫn/kéo/vở/thuốc lào/quạt trần đều phải có cue thật hoặc ghi rõ `intentional silence` kèm lý do.
- **Vùng không đùa `[NO-HUMOR ZONE]`:** `SC-08` (từ `T144`), `SC-12`, `SC-14`, `SC-16`, `SC-18`, `SC-19` — cấm nhạc đùa/trào phúng, cấm sting rẻ.


### 0b. Routing `DM&E`, Sidechain, EQ `1–3.5 kHz` & Khung bảng `LUFS` giọng đọc

| Bus / Stem | Thành phần đi vào | Xử lý khởi điểm khi mix *(đã khóa mốc tham chiếu `SC-01 v4` ngày `2026-12-30`)* | Xuất riêng cho `EN`/`JA` |
| :--- | :--- | :--- | :--- |
| **`D` (Dialogue)** | Toàn bộ `27` nhãn vai (`20` giọng thật trong `voices.json`) | HPF `70–80 Hz`; chuẩn hóa mọi vai về median `LUFS` của **`NGƯỜI DẪN`** (giữ `~50%` độ lệch từng clip); không nén quá tay làm mất hơi thở | Không đưa vào `M&E` |
| **`M` (Music + AMB nền)** | `BGM-35..37, 39, 43..46` *(gồm `BGM-46` violon)* + `SFX-92` room tone + jazz nghẹt `SFX-96`/`SFX-81` + phố nền `SFX-93` | HPF `55–60 Hz`; EQ cắt **`−3.5 dB`** (`Q ≈ 1.2`) tại **`2 kHz`**; sidechain nhẹ từ bus `D` (**`threshold=0.08`, `ratio=1.8:1`, `attack=25 ms`, `release=380 ms`**); *worldize* LPF `1.6 kHz` cho jazz qua vách. **Không cắt `BGM` về `0` suốt hồi tưởng dài** — chỉ hạ nhẹ `~2 s` ở màn đen tựa rồi chạy mượt tiếp | Giữ trong `M&E` |
| **`E` (Foley / SFX one-shot & J-cut)** | Foley vật chứng (`SFX-74`, `SFX-103`, `SFX-124`, `SFX-28`, `SFX-137`, `SFX-80/82..85`, `SFX-113..123`) & J-cut chuyển cảnh (`SFX-135`, `SFX-95`) | **Tách riêng bus, KHÔNG đi qua sidechain giọng nói** để giữ rõ chi tiết điện ảnh; transient limiter riêng cho Foley đỉnh cao (`SFX-80/82/101`) | Giữ trong `M&E` |

- **Thông số mix khóa mẫu `SC-01 v4` (owner duyệt `2026-12-30`, file `voice/sc01-regen-2026-12-29/SC01-FULL-MIX-PREVIEW-v4-2026-12-30.mp3`):**
  - **`BGM-35`:** hook **`0.55`** · màn đen tựa (`~2 s`) **`0.12`** · hồi tưởng **`0.28`** · phòng đèn đỏ **`0.50`** · fade J-cut cuối cảnh `3.5 s`.
  - **Ambience nền (trên bus `M` duck nhẹ `1.8:1`):** `SFX-92` room tone **`0.12`** · `SFX-96` jazz nghẹt (`LPF 1.6 kHz`) **`0.24`** (hook) / **`0.06`** (đầu hồi tưởng) / **`0.20`** (phòng đèn đỏ) · `SFX-93` phố đêm **`0.22`**.
  - **Foley / SFX one-shot (bus `E` KHÔNG duck):** `SFX-74` mũ rơi **`1.25`** (hook) / **`1.40`** (Quý rơi mũ) · `SFX-103` then/cửa **`1.35`** (khép) / **`1.20`** (mở) · `SFX-124` lụa **`1.00`** · `SFX-28` lật trang **`1.10`** · `SFX-137` trống trường J-cut **`0.90`** · `SFX-135` ve **`0.42`** · `SFX-95` sân trường **`0.38`**.
  - **Master bus:** `loudnorm=I=-14:TP=-1.5:LRA=11` → đo thực tế `v4` (`ffmpeg ebur128`): **`I: −16.0 LUFS` · `LRA: 3.3 LU` · `True Peak: −1.7 dBFS`**.

- **Bảng chuẩn hóa `LUFS` `20` giọng thật (`voices.json` — *cập nhật `CHỦ KÊNH` = `Hoàng Anh 3` / `QBan3PftbJbxr3R3nEOR` `2026-12-29`, chờ đo từ `durations.json` sau khi hoàn tất `785` WAV*):** `NGƯỜI DẪN` (mốc median: `TBD LUFS`), `HUYỀN` / `HUYỀN · ĐỌC NHẬT KÝ`, `QUÝ`, `MẸ HUYỀN`, `CHA HUYỀN`, `BÀ HAI`, `LƯU`, `BẠN TRỌ`, `KIM`, `TÂN`, `BÀ CHỦ` / `BÀ CHỦ HÀ NỘI`, `BÀ CHỦ SÀI GÒN`, `BẠN GÁI` / `BẠN GÁI CŨ` / `NGÂN`, `VỢ NGƯỜI KỂ`, `DUYÊN`, `NGƯỜI HẦU`, `KHÁCH` / `KHÁCH HÀ NỘI`, `KHÁCH GIẢNG LUÂN LÝ`, `CHỦ KÊNH` *(giọng thật Owner — Hoàng Anh 3)*, `KHÁCH LÀM THƠ` / `THẦY THUỐC` / `GIÁO SƯ KHIÊU VŨ` → điền `LUFS gốc / gain_db / LUFS sau mix` trước khi xuất bản cuối.

## 1. Kho `BGM` / `SFX` thật & số đo `LUFS` (`ffmpeg ebur128`, `2026-12-29`)

### 1a. Nhạc nền (`9` bài thật trong `Docs/Resources/Audio/BGM/`)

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
| `BGM-46` | `BGM-46_hanoi-1930-tan-villa-violin.mp3` | `20.04` | `−27.6` | `9.0` | `−13.3` | `SC-13 KF03` (`BGM-46` diegetic violon biệt thự Tân, *chờ nghe duyệt `2026-12-29`*) · *worldize* LPF sảnh cẩm thạch, `−32…−36 LUFS` hiệu dụng |

### 1b. Tiếng động & Ambience (`83` mã đang dùng + `5` mã ứng viên/chưa dùng trong `Docs/Resources/Audio/SFX/`)

> **Cảnh báo biên độ `37.6 LU` giữa các file gốc:** bắt buộc áp `gain_db = target LUFS − file LUFS`, **cấm** dùng chung 1 offset tĩnh.

- **Nhóm nhỏ (`< −45 LUFS`, phải BOOST nhiều mới nghe rõ):** `SFX-32` (`−56.1 LUFS`, `12.8s`), `SFX-79` (`−55.6 LUFS`, `6.0s`), `SFX-91` (`−53.3 LUFS`, `15.0s`), `SFX-92` (`−51.4 LUFS`, `15.0s`), `SFX-110` (`−48.5 LUFS`, `12.0s`), `SFX-28` (`−48.1 LUFS`, `2.08s`), `SFX-73` (`−46.3 LUFS`, `6.0s`), `SFX-69` (`−46.2 LUFS`, `15.0s`), `SFX-83` (`−45.8 LUFS`, `5.0s`).
- **Nhóm trung bình (`−45…−33 LUFS`):** `SFX-52` (`−44.5`), `SFX-72` (`−43.4`), `SFX-99` (`−42.1`), `SFX-112` (`−41.9`), `SFX-87` (`−41.0`), `SFX-108` (`−39.7`), `SFX-88` (`−39.1`), `SFX-95` (`−38.9`), `SFX-104` (`−38.9`), `SFX-80` (`−38.6`), `SFX-81` (`−38.5`), `SFX-82` (`−38.5`), `SFX-85` (`−38.5`), `SFX-97` (`−38.2`), `SFX-102` (`−38.1`), `SFX-84` (`−37.9`), `SFX-106` (`−37.9`), `SFX-76` (`−37.8`), `SFX-75` (`−37.7`), `SFX-86` (`−37.7`), `SFX-71` (`−35.4`), `SFX-98` (`−34.8`), `SFX-93` (`−33.8`), `SFX-90` (`−33.6`).
- **Nhóm lớn (`> −33 LUFS`, thường phải HẠ dưới VO):** `SFX-105` (`−32.4`), `SFX-107` (`−32.3`), `SFX-111` (`−32.3`), `SFX-74` (`−28.6`), `SFX-103` (`−27.0`), `SFX-29` (`−26.6`), `SFX-101` (`−26.2`), `SFX-96` (`−25.8`), `SFX-70` (`−21.6`), `SFX-100` (`−18.5`).
- **`3` ứng viên tùy chọn (*có dẫn tên trong `§2`/`§3a` để thử khi mix*):**
  - `SFX-78` (`−26.3 LUFS`, `1.48s`, then cửa gỗ khô): ứng viên thay `SFX-103` ở cú đóng cửa dứt khoát (`SC-12`/`SC-18`).
  - `SFX-89` (`−38.3 LUFS`, `6.0s`, sấm trầm xa): ứng viên lớp nền nhẹ đêm mưa `SC-08` / `SC-14` nếu test nhắm mắt thấy thiếu chiều sâu thời tiết.
  - `SFX-94` (`−40.3 LUFS`, `15.0s`, quán cà phê cổ Hà Nội): dự phòng nối `SFX-84` ở `Epilogue`.
- **`11` file mới tạo ngày `2026-12-29` cho `GAP-01, GAP-03..11` (*đã đăng ký `SFX/README.md`, chờ nghe duyệt*):** `SFX-113` (`−42.5 LUFS`, `TP −29.0`, `15.0s`), `SFX-114` (`−29.5`, `TP −7.6`, `5.0s`), `SFX-115` (`−35.5`, `TP −19.7`, `15.0s`), `SFX-116` (`−23.3`, `TP −12.4`, `2.0s`), `SFX-117` (`−43.8`, `TP −23.2`, `3.0s`), `SFX-118` (`−20.0`, `TP −6.5`, `2.0s`), `SFX-119` (`−38.0`, `TP −16.2`, `5.0s`), `SFX-120` (`−42.5`, `TP −23.4`, `15.0s`), `SFX-121` (`−43.2`, `TP −30.5`, `12.0s`), `SFX-122` (`−23.6`, `TP −15.2`, `15.0s`), `SFX-123` (`−24.2`, `TP −13.1`, `2.48s`).
- **`11` Foley/ambience đinh (`4` takes/mã = `44` file, đan xen chống lặp tai, *tạo `2026-12-29`, chờ nghe duyệt*):**
  - `SFX-124` (cọ vải lụa/chăn, `3.0 s`, `I −48.8…−46.4 LUFS`) · `SFX-125` (giày cao gót 1930s, `4.0 s`, `I −40.3…−33.9`) · `SFX-126` (chuông đồng hồ quả lắc điểm giờ, `6.0 s`, `I −38.5…−32.5`) · `SFX-127` (ly thủy tinh chạm, `2.48 s`, `I −32.7…−27.7`) · `SFX-128` (rót rượu/nước, `3.0 s`, `I −43.8…−40.8`) · `SFX-129` (kim đĩa than, `3.0 s`, `I −32.5…−28.6`) · `SFX-130` (còi ô tô cổ, `2.0 s`, `I −24.4…−20.3`) · `SFX-131` (khóa va ly/ngăn kéo, `2.48 s`, `I −29.4…−25.5`, **`take4 TP −0.8 dBFS`** → limiter) · `SFX-132` (đập bàn gỗ nặng, `2.0 s`, `I −21.4…−18.7`, **`take2..4 TP −0.8…−1.0 dBFS`** → limiter) · `SFX-133` (cười đùa/trò chuyện thanh niên 1930s không rõ từ, `12.0 s` loop, `I −38.5…−36.2`) · `SFX-134` (nệm/giường gỗ kẽo kẹt rất khẽ, trung tính không gợi dục, `3.0 s`, `I −48.1…−46.1`).
- **`17` SFX/AMB mới `Tier 1` (`SFX-135..151`, `45` file, *tạo `2026-12-29`, chờ nghe duyệt*) + `SFX-51` (`archival_shutter` dùng lại từ kho chung):**
  - `SFX-135` (ve kêu, `4`t, `15 s`, `−41.5…−39.5`) · `SFX-136` (xe kéo ngày, `4`t, `12 s`, `−40.2…−27.5`) · `SFX-137` (trống trường gỗ VN, `2`t, `3 s`, `−35.9…−24.0`) · `SFX-138` (ghế mây, `4`t, `2.48 s`, `−44.0…−39.2`) · `SFX-139` (dép dừa, `3`t, `4 s`, `−44.4…−42.6`) · `SFX-140` (cầu thang gỗ, `3`t, `4 s`, `−41.5…−37.6`) · `SFX-141` (giày da nam sàn gỗ, `4`t, `4 s`, `−40.5…−32.7`) · `SFX-142` (bút chì/gỗ, `3`t, `3 s`, `−47.9…−44.6`) · `SFX-143` (bát cơm sứ & đũa, `4`t, `3 s`, `−40.3…−33.1`) · `SFX-144` (ô tô cổ chạy nội thất, `2`t, `15 s`, `−26.6…−26.4`) · `SFX-145` (cửa ô tô cổ, `2`t, `2 s`, `−21.8…−20.4`) · `SFX-146` (cổng sắt kẽo kẹt, `1`t, `2.48 s`, `−40.8`) · `SFX-147` (đập cửa gỗ thình thình, `1`t, `3 s`, `−27.6`) · `SFX-148` (ngáy trầm, `2`t, `10 s`, **`take2 −59.3 LUFS`** → rất nhỏ) · `SFX-149` (ho khô bà Hội xa, `2`t, `2 s`, **`take2 TP −1.3 dBFS`**) · `SFX-150` (quạt giấy phe phẩy chậm, `2`t, `6 s`, `−52.9…−49.5`) · `SFX-151` (máy chữ xưa, `2`t, `3 s`, **`take1 TP −1.1 dBFS`**).
- **`Tier 2` — đã bổ sung `_take2..4` (`20` file, `2026-12-29`) cho các SFX cũ lặp `≥ 3×`:** `SFX-103` (`4`t), `SFX-102` (`4`t), `SFX-75` (`4`t), `SFX-76` (`3`t), `SFX-80` (`3`t), `SFX-104` (`3`t), `SFX-101` (`2`t), `SFX-106` (`2`t), `SFX-93` (`2`t), `SFX-96` (`2`t), `SFX-69` (`2`t). **Tổng cộng toàn phim không còn one-shot lặp `≥ 3` cảnh mà chỉ có `1` file!**
- **`2` file chưa dùng (`0` tham chiếu ngoài mục này):** `SFX-77` (`−36.1 LUFS`, `2.48s`, cân tiểu ly đồng) & `SFX-109` (`−38.9 LUFS`, `3.0s`, cân tiểu ly tiệm vàng) — bản khóa `21` cảnh đã lược cảnh tiệm vàng cũ.

## 2. AV Matrix & Cue Map theo từng cảnh (`21` cảnh + `Epilogue`)

| Cảnh | Dải `T-ID` | Mã cue `06b` | Không gian / Thời tiết | `PoA` & Perspective | Ambience bed (xuyên cut) | Foley vật chứng | Diegetic music | Score (`BGM-nn`, xem `§3`) | Vùng lặng / Withhold | Giọng & J/L-cut |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `SC-01` | `T001–T012` | `ASC-01-01..12` | Phòng đèn đỏ đêm (mưa nhẹ ngoài hiên) ↔ nhà người kể tối (`1h` trước) | Tai Quý/Huyền trong phòng kín; jazz *worldized* qua vách | `SFX-96`, `SFX-92`, `SFX-91`, `SFX-69`, `SFX-87`, `SFX-98` (bếp nhà người kể) | `SFX-103` (cửa/then), `SFX-74` (mũ phớt rơi), `SFX-75` (chén đũa), `SFX-76` (ghế gỗ), `SFX-127`/`SFX-128` (ly/rót rượu), `SFX-124` (vải/rèm), `SFX-131` (ngăn kéo), `SFX-80` (nhật ký lật trang), `SFX-102` (guốc) | `SFX-96` (qua vách, `LPF 1.6 kHz`, `−34…−36 LUFS`) | **`BGM-35`** (hook + nhà người kể, rút về `0` ở màn đen tựa `LÀM ĐĨ`) → **`BGM-55`** (nửa sau phòng đèn đỏ) *(§6d)* | Giữ im sau tiếng mũ rơi & trước `T001` (room tone `−44 LUFS`) | NGƯỜI DẪN `90%`, QUÝ/HUYỀN `100%` *(chi tiết giọng tại `05b`)* · *J-cut chén đũa `1,2 s` từ màn đen tựa về nhà người kể; bridge `SC-01 → SC-02` (`T012 → T012.902`): `SFX-80` lật trang → J-cut trống trường `SFX-137` + `SFX-70` + `SFX-95` (`1,0–1,5 s` trước cut) **chồng lấp** nghỉ `1,40 s` của `T012` — không cộng dồn* |
| `SC-02` | `T012.902–T025.02` | `ASC-02-01..10` | Sân trường sáng nắng ↔ lớp học ↔ phòng khách nhà ông phán chiều ↔ **vườn chuồng gà (`T021.08.11–18`) ↔ mâm giỗ (`T021.08.20–25`) ↔ buồng tối đèn dầu (`T021.08.26–28`, `[KHÔNG HÀI]`)** | Mở thoáng ngoài sân → thu hẹp khô dần trong nhà gỗ → mâm giỗ nghẹt sau vách → tối đặc sát tai | `SFX-95`, `SFX-135` (ve kêu), `SFX-136` (xe kéo ngày), `SFX-112`, `SFX-99` (vườn gà), `SFX-91`, **`SFX-90` (mâm giỗ, `LPF 1.8 kHz`)**, `SFX-92` (buồng tối) | `SFX-137` (trống trường), `SFX-70` (chuông đồng), `SFX-102` (guốc), `SFX-28` (vở), `SFX-142` (bút chì) + `SFX-29` (bút máy), `SFX-124` (vải quần áo vườn gà), **`SFX-152`** (`8.0 s`, gà cục tác xa `T021.08.11–18`, `+12..+16 dB`), `SFX-143`/`SFX-75`/`SFX-76` (bát đũa/ghế mâm giỗ), `SFX-32` (đồng hồ), **`SFX-153`** (`3.0 s`, xe điếu chạm gỗ `[KHÔNG HÀI]`), `SFX-71` (kéo chỉ), `SFX-103` (cửa) | `intentional silence` (không nhạc trong lớp/nhà) | **`BGM-52`** (`SC-02` sân trường/lớp/đầu nhà) → **TẮT NHẠC mâm giỗ (`0` BGM)** → **`BGM-49` (`[KHÔNG HÀI]` sau `T021.08.28`)** *(§6d)* | **Ngắt cụt `SFX-90` `0.8–1.0 s` trước `T021.08.25` `CẢ NHÀ`**; buồng tối `[KHÔNG HÀI]` chỉ `SFX-92` + `SFX-32` + `SFX-153`; mũi kim khựng `KF08` & gấp áo `KF09`: chỉ `SFX-32` + room tone `−44 LUFS` | HUYỀN học trò trong trẻo, MẸ HUYỀN cam chịu · *J-cut `SFX-95`/`SFX-70` từ `SC-01`; L-cut đồng hồ `SFX-32` `1,2 s` sang `SC-03`* |
| `SC-03` | `T025.902–T035.03` | `ASC-03-01..08` | Phòng khách chiều · montage phố 1930 · nhật ký `T035.02.1` *(bỏ ẩn dụ điện thoại `SC03-KF06f/g, KF07c` khỏi `EP01_FULL`)* | Tai Huyền chịu trận trong phòng ↔ xa phố ray tàu điện ↔ gần trang nhật ký | `SFX-91`, `SFX-93` (phố/tàu điện), `SFX-136` (xe kéo ngày) | `SFX-28` (báo), `SFX-102` (guốc) vs `SFX-125` (cao gót), `SFX-124` (vải áo trắng), `SFX-32` (đồng hồ), `SFX-73` (xì xào sau cổng), **`SFX-80`** (lật trang đầu `T035.02.1`) *(loại `SFX-116` khỏi `EP01_FULL`; vẫn giữ cho `SHORT_02`)* | `intentional silence` | **`BGM-37`** (`T034.05–08`) → **`BGM-47`** (`T035–035.03` kèm `T035.02.1`); **loại `BGM-57` (Gen Z) khỏi `EP01_FULL`** *(§6d)* | Đứt giọng quát `T031`: tắt nền nhẹ giữ khoảng lặng đồng hồ | CHA HUYỀN (`Dzung's Voice`) gằn lạnh · *L-cut xì xào `SFX-73` sang `SC-03.01`* |
| `SC-03.01` | `T035.902–T042` | `ASC-03_01-01..06` | Phố Hàng Gai (`KF01a..c`: **gạch ướt sau mưa tạnh**) · `3h` sáng sau mưa (`KF03`) · sáng rước bà Hai · **`SCR-04` (`22.0 s` cuối tập)** | Phân tách rõ: `KF01` ngoài trời nắng–ướt (không mưa rào) vs `KF03` đêm tĩnh sau mưa | `SFX-93`, `SFX-108` (máy may đạp chân), `SFX-87` (**mưa đêm `3h` / giọt hiên nhẹ sau mưa ở `KF03`** — bỏ mưa rào `SFX-88` khớp `subframes`), `SFX-91`, `SFX-99` (chim sân mẹ về quê) | `SFX-105` (kéo cắt vải), `SFX-51` (máy ảnh cổ tái dùng kho), `SFX-125` (giày cao gót), `SFX-133` (cười bạn), `SFX-136` (xe kéo khuya) + `SFX-126` (chuông đồng hồ điểm `3h`), `SFX-32`, `SFX-103` (bước chân/then cổng), `SFX-75` (chén cơm), `SFX-150` (quạt giấy bà Hai) / `SFX-111` (gập quạt), **`SFX-104`** (lá thư hộp gương) | `intentional silence` | **`BGM-51`** (`T035.902–037`) → **`BGM-49`** (`T038.901–T042`) → **`SCR-04` (`BGM-49`, `22.0 s`, offset tránh rãnh `12 s` / `80–90 s`)** *(§6d)* | Mẹ rời cổng `KF05`: chỉ room tone/chim sân `SFX-99` nhỏ sau tiếng then | NGƯỜI DẪN hạ giọng lạnh khi mẹ về quê · *Cross `SFX-93` qua montage; kết `EP01_FULL` bằng `SCR-04` (`EP01_FULL_HOOK_NEXT` `10.96 s` + `EP01_FULL_CTA` `7.12 s`)* |
| `SC-04` | `T042.902–T054` | `ASC-04-01..06` | Cổng/hành lang · phòng học đèn dầu đêm · bàn gương trưa | Kín, gần — tai người đọc trộm lá thư ở `KF05–06` | `SFX-91`, `SFX-92`, `SFX-93` | `SFX-103` (cửa/then), `SFX-125` (cao gót), `SFX-133` (thanh niên), `SFX-151` (máy chữ thư nặc danh), `SFX-28` (sách/giấy), `SFX-29` (bút), `SFX-32` (đồng hồ), `SFX-104` (phong bì) | `intentional silence` | `BGM-36` siêu mảnh ở `KF01–02`, rút sạch trước lá thư | Trưa vắng mở thư `KF05–06`: giấy rung nhẹ + room tone `−44 LUFS` | NGƯỜI DẪN tò mò tỉnh bơ · *L-cut bước chân dừng ngoài cửa `SFX-102` sang `SC-05`* |
| `SC-05` | `T054.902–T084` | `ASC-05-01..07` | Phòng học trưa vắng · hành lang tránh mặt nhiều ngày | `PoA` gần, không gian trưa oi câm lặng quanh Lưu | `SFX-91`, `SFX-135` (ve kêu trưa), `SFX-112` | `SFX-102` (bước rón rén), `SFX-28` (thư/sách), `SFX-76` (ghế dịch), `SFX-32` (đồng hồ) | `intentional silence` | `BGM-45` (motif nhật ký rất thưa `−37…−40 LUFS` **chỉ sau `T083`**; cấm dâng strings khi Lưu khóc!) | `T075–T083`: sạch nhạc, để tiếng khóc thật & lặng trưa gánh | LƯU nghẹn chân thật; NGƯỜI DẪN phẳng `T075–T083` · *Cross `SFX-91` sang `SC-06`* |
| `SC-06` | `T084.902–T112.01` | `ASC-06-01..09` | Nhà ông phán · phòng trọ khiêu vũ chiều · gác chiều · hành lang đêm 3h | Đối lập sảnh sàn gỗ ồn (`KF02–05`) vs hành lang đêm câm (`KF08–09`) | `SFX-91`, `SFX-97` (phòng trọ tiệc nhỏ), `SFX-110` (hành lang kẽo kẹt), `SFX-72` (dế) | `SFX-76`/`SFX-138` (ghế gỗ/ghế mây), `SFX-102`/`SFX-139`/`SFX-125`/`SFX-141` (guốc/dép dừa/cao gót/giày da), `SFX-140` (thang gỗ), `SFX-150` (quạt giấy), `SFX-129` (kim đĩa than), `SFX-133` (cười đùa), `SFX-124` (váy/chăn), `SFX-28` (tập ảnh), `SFX-32`+`SFX-126` (điểm 3h), `SFX-103` (cửa) | `BGM-44` (*worldized* valse/parlor `−32…−36 LUFS`, duck dưới thoại `KF02–05`) | `BGM-37` chỉ trước phòng nhảy; rút sạch từ `T105.01` | `T105.07–10` & vách phòng cha: **withhold** mọi tiếng gợi dục, chỉ room tone + `SFX-32` | NGÂN lanh vô tư; GIÁO SƯ trơn tru · *L-cut dế `SFX-72` sang `SC-07`* |
| `SC-07` | `T112.902–T132.02` | `ASC-07-01..05` | Phòng học đêm trăng → gác sáng hôm sau | `PoA` đứng ngoài cánh cửa khép (`KF04`) | `SFX-72`, `SFX-92`, `SFX-91` | `SFX-139` (dép dừa dừng), `SFX-138` (ghế mây), `SFX-124` (vải áo), `SFX-134` (giường gỗ khẽ trung tính `KF05`), `SFX-28` (sách), `SFX-103` (cửa khép) | `intentional silence` | `BGM-45` rất thưa, rút về `0` khi cửa khép `KF04` | Vượt ranh giới `KF04`: **withhold** hoàn toàn bằng cửa gỗ khép + dế đêm (`−44 LUFS`) | HUYỀN/LƯU đối đáp chậm thẳng · *J-cut chim sáng `SFX-99` `1,2 s` sang `KF05` → `SC-08`* |
| `SC-08` | `T132.03–T153.03` | `ASC-08-01..14` | Phòng học sáng · bữa cơm tối · đêm Lưu · sáng tin dữ · đo áo cưới **`[NO-HUMOR ZONE]` từ `T144`** | Chuyển từ bữa cơm kín sang lạnh buốt từ `T144` (thêm mưa mái `SFX-86` đêm Lưu) | `SFX-91`, `SFX-86` (mưa mái đêm Lưu; *dự phòng `SFX-89` sấm xa*), `SFX-92` (lạnh từ `T144`), `SFX-93` | `SFX-104` (thư Nam Kỳ), `SFX-75` (trà) + `SFX-143` (bát cơm/đũa), `SFX-73` (họ hàng xì xào `KF12–13`), `SFX-150`/`SFX-111` (quạt bà Hai), `SFX-103` (then cửa), `SFX-105` (kéo cắt gấm), `SFX-132` (tay đập bàn `T139`), `SFX-102` (guốc mẹ), `SFX-106`+`SFX-130` (ô tô/còi cổ Kim) | `intentional silence` | `BGM-37` chỉ tới `T137.04`; **TẮT HẲN từ `T144`**, chỉ 1 nốt trầm `BGM-45` cực mỏng tại `KF12` | `T147–T153.03`: room tone lạnh `−44 LUFS`, cấm sting bi kịch rẻ | CHA/MẸ nghiêm; từ `T144` đọc thẳng phẳng lạnh · *L-cut `SFX-106` sang xe hoa `SC-09`* |
| `SC-09` | `T153.902–T181.03` | `ASC-09-01..06` | Xe hoa & tiệc cưới nhà Kim · đêm tân hôn trước gương · sáng dọn ly | Ngoài cổng ồn rực → sau cánh cửa tân hôn **lùi LPF** thành tiếng xa nghẹt | `SFX-90` (tiệc/ly tách), `SFX-92` (phòng ngủ đêm), `SFX-91` (nhà sáng) | `SFX-106`+`SFX-130` (ô tô/còi cổ), **`SFX-114`** (pháo cưới xa `SC09-KF01a..c`), `SFX-127` (ly rượu), `SFX-101` (nhẫn), `SFX-134` (nệm lún khẽ `KF05`), `SFX-148` (ngáy Kim), `SFX-76` (ghế), `SFX-32`+`SFX-126` (đồng hồ) | `BGM-43` (nhạc cưới diegetic `−32…−36 LUFS`, **bắt buộc audible**; *worldize* lùi sau cửa phòng tân hôn) | Không score buồn ở đêm tân hôn (để sự lạc nhịp của `BGM-43` & lặng nói thay) | Sau câu tự hào Kim (`KF03`) & quay lưng (`KF05`): room tone `−44 LUFS` + đồng hồ | KIM tự mãn; HUYỀN trống phẳng · *J-cut còi ô tô `SFX-106` `1,2 s` sang trường đua `SC-10`* |
| `SC-10` | `T180.902–T211.02` | `ASC-10-01..12` | Trường đua nắng gắt (`KF01–02`) · ô tô phố · phòng khách/ăn/ngủ nhà Kim | Mở chói ngoài khán đài trường đua ↔ phòng khách hào nhoáng ↔ phòng ngủ lạnh | `SFX-93` (phố), `SFX-97` (parlor trong nhà — *không thay trường đua*), `SFX-91`, `SFX-92` | **`SFX-120`** (trường đua ngoài trời/vó ngựa `SC10-KF01..02`), `SFX-106`+`SFX-130` (ô tô/còi), `SFX-75`+`SFX-143`+`SFX-127`/`SFX-128` (tách/bát/ly/rót), `SFX-148` (ngáy Kim), `SFX-133` (cười khách), `SFX-124` (lụa/chăn), `SFX-76` (ghế), `SFX-103` (cửa tủ), `SFX-32`+`SFX-126` (12h) | `BGM-44` (*worldized* parlor `−34 LUFS` ở montage `KF09`) | `BGM-37` nhẹ ở `T182.01`; rút sạch ở tủ gương & bắt tay | Phòng ngủ `KF04`: room tone `−44 LUFS` + đồng hồ; bắt tay `KF10`: lặng không sting | TÂN trơn tru; KIM cười to · *J-cut `SFX-106` `1,5 s` từ `KF12` sang đường Lạng Sơn `SC-11`* |
| `SC-11` | `T211.902–T220.03.901` | `ASC-11-01..10` | Đường núi Lạng Sơn · đồi cỏ Tam Thanh · xe đêm cây gạo · sáng về cổng | Đồi núi rộng thoáng ban ngày → khoang xe đêm kín bưng (dế đồng sát kính) | `SFX-144` (ô tô nội thất đường đèo) + `SFX-106`, `SFX-72` (dế đêm), `SFX-99` (bình minh), **`SFX-113`** (gió núi & suối xa) | **`SFX-119`** (dừng/đề trên sỏi), `SFX-145` (cửa xe cổ), `SFX-124` (lụa chạm đá `KF04b_42_3`, tay/lụa trên ghế da `KF06b_56_0`), `SFX-149` (**ho khô bà Hội xa — cắt nụ hôn!**), `SFX-148` (bà Hội ngáy), `SFX-103` (then cổng), `SFX-127` (ly picnic) | `intentional silence` | `BGM-45` rất nhẹ đầu/sáng về; **rút sạch** trong xe đêm `KF06–KF08` | Trong xe đêm dưới cây gạo: **withhold** hoàn toàn, chỉ dế `SFX-72` + gió (`−42 LUFS`) | HUYỀN/TÂN kìm nhẹ · *J-cut `SFX-106`; L-cut then cổng `SFX-103` sang `SC-12`* |
| `SC-12` | `T222.01.901–T241.06.03` | `ASC-12-01..08` | Phòng khách nhà Kim chiều vắng · phòng ngủ viết giấy thú tội **`[NO-HUMOR ZONE]`** | `PoA` sát mặt Huyền — âm nền rút mỏng gây ngột ngạt lạnh buốt | `SFX-91` (nhà vắng), `SFX-92` (phòng ngủ nặng lạnh) | `SFX-75` (tách trà), `SFX-32` (đồng hồ), `SFX-142` (bút chì viết/lăn gỗ), `SFX-104` (đẩy/gấp giấy), `SFX-76` (ghế), `SFX-103` (cửa; *ứng viên `SFX-78`*) | `intentional silence` | **Tắt hoàn toàn** từ `T222.01.901` — 0 score cả cảnh | **Cú đánh/bất tỉnh `T233` (`subframes: SC12-KF03d..g`, `162.8–185.4 s`):** **`intentional silence` tuyệt đối** (khớp `WITHHOLD TUYỆT ĐỐI` ở `subframes/SC10-12.md` — cấm Foley đánh/tát giả!) + 10 ngày trùm chăn `−44 LUFS` | KIM lạnh sắc gắt dần; HUYỀN tái mà rõ chữ · *L-cut bước chân Kim xa dần sang `SC-13`* |
| `SC-13` | `T242–T247.05.03` | `ASC-13-01..12` | Xó bếp nhà Kim · biệt thự Tân **`KF03`** · **`KF08`** (xé *giấy nhận thực* + 2 nhẫn) → **`KF07`** (xé *nhật trình*) · ga tàu vào Nam | Tương phản bếp đá ẩm kín vs sảnh cẩm thạch xa cách (`KF03`) vs sân ga lộng gió | `SFX-98` (bếp đêm), `SFX-91` (nhà Tân), `SFX-100` (ga tàu hơi nước), **`SFX-115`** (tàu chạy trên ray `KF11–12`), `SFX-93` | `SFX-79` (chổi tre), `SFX-143` (bát cơm), `SFX-147` (đập cửa thình thình `KF01`), `SFX-146` (cổng sắt `KF03`), `SFX-140` (thang lim), `SFX-141` (giày da), `SFX-101` (hai nhẫn rơi gạch), `SFX-28` (xé *giấy nhận thực* `KF08b`) + **`SFX-118`** (xé *nhật trình* sắc `KF07`), `SFX-104` (thư để lại) | **`BGM-46`** (violon ẻo lả biệt thự Tân **`KF03` / `SC13-KF03a..g`**, *worldized* trong sảnh cẩm thạch; đã tạo `BGM-46` `20.04 s` — chờ nghe duyệt) | `BGM-45` siêu nhẹ chỉ lúc tàu rời ga `KF11–12` (`−38…−40 LUFS`) | Ném nhẫn `KF08` & đứng giữa ga không ai tiễn: lặng sắc sau hành động | TÂN lịch thiệp lạnh nhạt; HUYỀN cứng cỏi · *J/L-cut `SFX-100` + `SFX-115` sang mưa Sài Gòn `SC-14`* |
| `SC-14` | `T248–T252.09` | `ASC-14-01..09` | Sài Gòn mưa · Angkor/Nam Vang · phòng khách sạn rẻ **`[NO-HUMOR ZONE]`** | Mưa ngoài phố đá/mái tôn bao trùm phòng trọ kín, nghe như bị nhốt | `SFX-88` (mưa phố ướt), `SFX-86` (mưa mái tôn; *dự phòng `SFX-89` sấm xa*), `SFX-93`, `SFX-92` | `SFX-107` (đếm xu), `SFX-131` (va ly), `SFX-124`/`SFX-134` (siết/buông chăn `KF06b2/KF06c` & giường khẽ trung tính — giữ `withhold`), **`SFX-121`** (quạt trần `SC14-KF04a` / `ASC-14-04`; `KF02e` *dừng*), `SFX-103` (cửa KS), `SFX-28` (lịch) | `intentional silence` | **Không score** toàn cảnh (hoặc `BGM-45` siêu mảnh cuối `T252.09`) | Đêm đầu `KF06` & lần thứ ba `KF09`: chỉ mưa + room tone `−42 LUFS`, **withhold** bên trong phòng | NGƯỜI DẪN đều lạnh như đếm ngày · *L-cut mưa ngớt + J-cut `SFX-100` sang `SC-15`* |
| `SC-15` | `T260–T260.34` | `ASC-15-01..09` | **Biển xám/tàu thủy (`KF02a..d2`, `0–31.9 s`)** → tàu về Bắc (`KF01a`) → Hà Nội chiều · ký ức 2 cửa cũ · cửa bà ấm · phòng đèn dầu | Mở bằng bến cảng sương mù (`SFX-122`) → tàu đêm (`SFX-115`/`SFX-123`) → ngã ba đông → sau rèm | **`SFX-122`** (cảng biển xám `0–23.2 s`), `SFX-100`, **`SFX-115`** (tàu về Bắc từ `31.9 s`), `SFX-93`, `SFX-96` (`KF07`), `SFX-92` (`KF08`), `SFX-69` (phố vắng `KF08j`) | `SFX-122` (còi tàu thủy rời cảng), `SFX-123` (còi tàu rít đêm `SC15-KF03c`), `SFX-103`, `SFX-124` (rèm đỏ `KF08g`), `SFX-107` (xu lạnh `KF08h2`), `SFX-102`, `SFX-32` | `SFX-96` (*worldized* từ `KF07`, `−34 LUFS`) | `BGM-45` rất nhẹ hồi tưởng 2 cửa cũ (`KF04–05`), rút trước phòng đèn dầu | Ngã ba chiều tối `KF06`: hạ phố xuống để nghe rõ nỗi do dự | NGƯỜI DẪN điềm tĩnh chốt sắc câu "đời không ký giấy công bằng" · *Cross `SFX-92`/`SFX-96` vào `SC-16`* |
| `SC-16` | `T300.901–T306.05` | `ASC-16-01..05` | Phòng đèn đỏ đêm khuya (nối lại `SC-01`) **`[NO-HUMOR ZONE]`** | Phòng rất gần, khô; phố đèn đỏ lùi rất xa sau vách | `SFX-92`, `SFX-96` (rất mỏng `−38 LUFS`), `SFX-69` | `SFX-80` (quyển vở đặt/khép), `SFX-75` (rót nước), **`SFX-117`** (thuốc lào `SC16-KF03a`) | `SFX-96` rất xa, gần như tan | **Không score** | `T302.01` & `T306.05`: room tone `−44 LUFS`, 0 nhạc | HUYỀN mệt nhẹ nhõm; QUÝ hẫng · *Cross `SFX-92` sang `SC-17`* |
| `SC-17` | `T320–T327.01` | `ASC-17-01..04` | Phòng đèn đỏ đêm khuya | Cố định trong phòng hẹp, 1 nhịp đồng hồ làm trục căng | `SFX-92`, `SFX-96` (`−40 LUFS`) | `SFX-28` (trang vở lật), `SFX-32` (đồng hồ xa), **`SFX-117`** (thuốc lào phụ `SC17-KF01a`) | `SFX-96` xa dần | **Không score** | `T327.01` Quý im lặng: chỉ room tone + 1 nhịp `SFX-32` | HUYỀN dứt khoát phẳng · *Cross `SFX-92` sang `SC-18`* |
| `SC-18` | `T332.901–T335.02` | `ASC-18-01..04` | Phòng đèn đỏ 4h sáng mưa phùn gió bấc (Huyền vắng mặt) **`[NO-HUMOR ZONE]`** | Chéo từ cửa sổ mờ hơi mưa nhìn vào phòng trống lạnh (`SC18-KF01a..02a`) | `SFX-87` (mưa phùn hiên/cửa), `SFX-92` (lạnh), `SFX-69` | `SFX-140` (bước thang gỗ), `SFX-75` (chén nước), `SFX-126` (chuông 4h sáng), `SFX-74` (nhặt mũ phớt — phủi nhẹ), *(ứng viên `SFX-78` then cửa)* | `intentional silence` | **Không score** — bookend chiếc mũ trần trụi | Sau `T334` & lúc đội mũ (`KF04`): chỉ mưa phùn + `−44 LUFS` | QUÝ khô khan buông tay; NGƯỜI DẪN thất vọng phẳng · *Cross `SFX-92`/`SFX-87` sang `SC-19`* |
| `SC-19` | `T340–T343.15.901` | `ASC-19-01..05` | Phòng đèn dầu thấp → KS Sài Gòn / bóng trời rộng → Hà Nội **`[NO-HUMOR ZONE]`** | Từ phòng chật mở ra hơi gió rộng `SFX-52` khi hiện bóng phụ nữ | `SFX-92`, chuyển nhẹ `SFX-52` (gió trời mở sạch) | `SFX-80` (trang vở khép), `SFX-103` (cửa mở nhẹ cuối cảnh) | `intentional silence` | `BGM-45` trầm tiết chế **chỉ `T343.10–T343.15` (`CHỦ KÊNH`)** (`−36…−38 LUFS`), rút sạch khi về Hà Nội | Chuyển sang `SC-20`: tắt nền đêm để bình minh vào sạch | `CHỦ KÊNH` ấm gần chân thành · *J-cut chim bình minh `SFX-99` `1,2 s` sang `SC-20`* |
| `SC-20` | `T346–T348.02` | `ASC-20-01..05` | Bình minh Hà Nội ngoài cửa sổ nhà đèn đỏ tắt đèn | Cửa sổ mở đón phố sáng — giải phóng khỏi không gian kín suốt phim | `SFX-99` (chim bình minh), `SFX-136` (xe kéo sáng sớm), `SFX-93` (phố sớm) | `SFX-103` (cửa sổ mở khẽ), `SFX-80` (trang vở khép cuối) | `intentional silence` | `BGM-45` tan dần trước `T348.02` → **crossfade `0,8 s` sang `BGM-39`** | Nhường khoảng mở câu hỏi cuối `T347–T348.01` | NGƯỜI DẪN ấm rõ credits · *Crossfade `0,8 s` sang `Epilogue 0,0 s`* |
| **`EPILOGUE`** | *(không lời)* | `A_END-01..10` | 5 chặng ngược thời gian (`60,0 s`) | Chuyển mượt `WS` hồi tưởng → `CU` vật chứng (`END-02/04/06/08`) | `SFX-83`, `SFX-84`, `SFX-85` (`E` stem) + lớp phố `SFX-81` | `SFX-80` (nhật ký), `SFX-82` (sổ nợ), `SFX-101` (nhẫn tùy chọn) (`E` stem) | Chỉ lớp jazz nghẹt sau rèm trong `SFX-81` (`M` stem); `SFX-80/82..85` thuộc `E` stem | **`BGM-39`** (`60,03 s`, hạ `−1.0…−1.5 dB` về `−14.0…−14.5 LUFS`) | **`50,0–60,0 s`:** nốt treo rơi vào lặng (`1 s` lặng đầu thẻ đen) | `0` giọng · *chưa có `OUTRO-nn` riêng cho `AMN-16` (cấm dùng `OUTRO-01` của `AMN-8`)* |

## 3. Đường cong `BGM` Arc, Loop Seams & Chuyển cảnh (`21` cảnh + `Epilogue`)

> Vì **mọi bài `BGM-35..37, 43..45` đều dài `60,0 s`** trong khi các cảnh `SC-02..SC-15` dài **`217 → 746 s`**, bắt buộc dùng **loop crossfade `3–5 s` tại điểm nhạc thưa** (đã kiểm `zero-click`, tránh cắt giữa phách) hoặc **chia ngắn chỉ đặt ở đúng beat được chỉ định** (ưu tiên giữ khoảng lặng tự nhiên — **không trải nhạc đều khắp cảnh**).

| Chặng | Cảnh (thời lượng thật) | Bài `BGM` | Key / BPM | Thời lượng dùng vs `60 s` | Nhạc cụ / Thời kỳ (1930s) | Chiến lược loop / ride `LRA` / chuyển cảnh |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Mở đầu noir | `SC-01` (`258.5 s`) | `BGM-35` | Chưa đo *(xác nhận khi mix)* | Chỉ lót phòng đèn đỏ (~`135–140 s`, loop `4 s`) | Đĩa than, upright bass, felt piano, *đàn nguyệt* | Vào fade-in `1,0 s`, rút về `0` trước màn đen tựa `LÀM ĐĨ` |
| Tuổi học trò | `SC-02` (`272.3 s`), `SC-04` (`273.4 s`) | `BGM-36` | Chưa đo *(xác nhận khi mix)* | `SC-02`: `KF01–04` (~`55 s`, 0 loop); `SC-04`: `KF01–02` (~`40 s`) | Felt piano, *đàn tranh*, sáo trúc | **`LRA 14.3 LU`:** chọn trích đoạn đều / compress nhẹ `2:1` trước duck; fade-out `1,8 s` |
| Châm biếm Âu hóa | `SC-03` (`252.6 s`), `SC-03.01` (`217.3 s`), `SC-06` (`517.1 s`), `SC-08` (`597.8 s`, dùng `<T144`), `SC-10` (`736.0 s`) | `BGM-37` | Key chưa đo · `~92 BPM` | Dùng ngắn từng đoạn `30–70 s` (tối đa `1` lần loop `3 s`) | Pizzicato, *accordion* Pháp cổ, đàn gảy Việt, phách gỗ | **Cắt cứng về khoảng lặng đồng hồ** tại `T031`, `T041`, `T105.01`, `T144` (`[NO-HUMOR ZONE]`) |
| Diegetic biệt thự Tân | `SC-13` (`746.0 s`, `KF03`) | `BGM-46` | Chưa đo *(xác nhận khi mix)* | `20,04 s` (loop `2 s` nếu cần theo thời lượng `SC13-KF03a..g`) | Violon salon 1930s | *Worldize* LPF sảnh cẩm thạch; cắt trước `KF05` |
| Diegetic tiệc cưới & parlor | `SC-09` (`341.8 s`) · `SC-06` (`517.1 s`) / `SC-10` (`736.0 s`) | `BGM-43` · `BGM-44` | Chưa đo *(xác nhận khi mix)* | `SC-09`: tiệc (~`110 s`, loop `4 s` rồi LPF); parlor: `45–80 s` | Đàn dây/piano sảnh tiệc 1930 · foxtrot/jazz qua vách | **`BGM-44` `LRA 12.6 LU`:** ride gain giữ êm khi duck; *worldize* LPF khi đóng cửa |
| Motif nhật ký | `SC-05` (`344.5 s`), `SC-07` (`293.6 s`), `SC-08` (`597.8 s`, `KF12`), `SC-11` (`715.5 s`), `SC-13` (`746.0 s`, `KF11–12`), `SC-15` (`344.7 s`), `SC-19` (`123.0 s`, `CHỦ KÊNH`), `SC-20` (`99.2 s`) | `BGM-45` | Chưa đo *(xác nhận khi mix)* | Mỗi lần `15–55 s` (0 loop; *chỉ lặp cách quãng có vùng lặng*) | Solo felt piano + cello rất thưa | **`LRA 19.6 LU`:** chỉ chọn cửa sổ nốt đều/ride tay `±3 dB`, cấm cắt ngang nốt ngân; tắt ở `SC-12/14/16/17/18`; `SC-20` **crossfade `0,8 s` sang `BGM-39`** |
| **Đoạn kết ngược** | **`Epilogue` (`60,0 s`)** | **`BGM-39`** | `D minor` · `~122 BPM` | `60,03 s` — **vừa khít 1:1, 0 loop** | Felt-piano arpeggio → cello → violin/viola → nốt treo | Giây `50,0 s` chuyển thẻ đen, `50–60 s` thả nốt treo rơi vào lặng *(hạ `−1.0…−1.5 dB` khớp `pack.json`)* |

*(Ghi chú tính đa dạng: cả phim dùng `8` bài `BGM` khác nhau của riêng thời kỳ `1930s` — không mượn nhạc bảo tàng/chiến tranh của ngách khác. `BGM-37` và `BGM-45` được lặp có chủ đích làm leitmotif đối lập châm biếm vs nhật ký, luôn tách quãng dài không nhạc ở giữa.)*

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

## 3b. Sổ chốt `GAP-01..GAP-11` — **ĐÃ TẠO ĐỦ `12/12` FILE (`2026-12-29`, chờ nghe duyệt)**

| Mã gap | Mã kho đã đăng ký | Cảnh / `subframes` | Giây / Loop / `I` (`LUFS`) / `TP` (`dBFS`) | Mục tiêu & Perspective | Trạng thái |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `GAP-01` | **`SFX-113`** | `SC-11` (`KF01–04`) | `15.0 s` loop · `−42.5` · `−29.0` | `−36…−38 LUFS` · `WS` thoáng ngoài trời | Đã tạo, chờ nghe |
| `GAP-02` | **`BGM-46`** | `SC-13` (`KF03` / `SC13-KF03a..g`) | `20.04 s` loop · `−27.6` · `−13.3` | `−32…−36 LUFS` · *worldize* LPF sảnh cẩm thạch | Đã tạo, chờ nghe |
| `GAP-03` | **`SFX-114`** | `SC-09` (`KF01` / `SC09-KF01a..c`) | `5.0 s` one-shot · `−29.5` · `−7.6` | `−30…−34 LUFS` · xa ngoài cửa gỗ | Đã tạo, chờ nghe |
| `GAP-04` | **`SFX-115`** | `SC-13` (`KF11–12`), `SC-15` (`KF01–03`) | `15.0 s` loop · `−35.5` · `−19.7` | `−36…−38 LUFS` · trong toa gỗ | Đã tạo, chờ nghe |
| `GAP-05` | **`SFX-116`** | `SC-03` (`KF07` / `SC03-KF06f..KF07b`) | `2.0 s` one-shot · `−23.3` · `−12.4` | `−30…−32 LUFS` · `CU` khô gần | Đã tạo, chờ nghe |
| `GAP-06` | **`SFX-117`** | `SC-16` (`KF03a`), `SC-17` (`KF01a`) | `3.0 s` one-shot · `−43.8` · `−23.2` | `−30…−34 LUFS` · phòng đêm gần khô | Đã tạo, chờ nghe |
| `GAP-07` | **`SFX-118`** | `SC-13` (`KF07`) | `2.0 s` one-shot · `−20.0` · `−6.5` | `−28…−30 LUFS` · `CU` khô sắc | Đã tạo, chờ nghe |
| `GAP-08` | **`SFX-119`** | `SC-11` (`KF01/04`) | `5.0 s` one-shot · `−38.0` · `−16.2` | `−30…−34 LUFS` · `MS` ngoài trời | Đã tạo, chờ nghe |
| `GAP-09` | **`SFX-120`** | `SC-10` (`KF01–02` / `29` dòng `subframes`) | `15.0 s` loop · `−42.5` · `−23.4` | `−34…−36 LUFS` · `WS` khán đài ngoài trời | Đã tạo, chờ nghe |
| `GAP-10` | **`SFX-121`** | `SC-14` (`KF04` / `SC14-KF04a`) | `12.0 s` loop · `−43.2` · `−30.5` | `−38…−42 LUFS` · phòng ẩm kín | Đã tạo, chờ nghe |
| `GAP-11a` | **`SFX-122`** | `SC-15` (`KF02a..d2`, `0–31.9 s`) | `15.0 s` loop · `−23.6` · `−15.2` | `−36…−38 LUFS` · cảng sương mù xa | Đã tạo, chờ nghe |
| `GAP-11b` | **`SFX-123`** | `SC-15` (`KF03c`) | `2.48 s` one-shot · `−24.2` · `−13.1` | `−28 LUFS` · còi tàu rít đêm xa | Đã tạo, chờ nghe |

## 4. Handoff âm thanh từ `117` block `[HÌNH/ÂM]` của `05_SCRIPT.md` ↔ `166` `KF`

> **Đồng bộ `subframes/*.md` (`2026-12-29`):** `166` dòng `ASC-*` dưới đây map 1:1 với `166` `MASTER_KF` trong `06_COMIC_PAGE_DIRECTION.md` và toàn bộ **`1,424` nhịp** (`51` nhịp `SC-01` trong `06` + `1,373` nhịp `SC-02..SC-20` trong `5` file `subframes/`). Khi dựng từng `SUB`, kế thừa nền & Foley của `MASTER_KF` tương ứng; các điểm lệch/bổ sung đã chốt:
> - **`SC-03-KF07` (`ASC-03-07`, `SFX-116`):** trong `subframes/SC02-05.md` kéo dài qua **`SC03-KF06f, KF06g, KF07a, KF07b`** (`174.0–196.5 s`).
> - **`SC-10-KF01/02` (`ASC-10-01/02`):** bổ sung **`SFX-120`** (`29` dòng `subframes` / `13` dòng gen trường đua).
> - **`SC-10..12` `12` `MASTER_KF` = `0.0 s` trong `subframes/SC10-12.md`:** `SC-10-KF04/05/07/10/11/12`, `SC-11-KF04/06/10`, `SC-12-KF04/06/08` (các nhịp hình thật mang sang `SUB` kế tiếp).
> - **`SC-12` `T233`:** cú đánh/bất tỉnh nằm tại **`SC12-KF03d..g` (`162.8–185.4 s`)** — giữ `intentional silence` tuyệt đối.
> - **`SC-13` thứ tự thật:** `KF08` (xé *giấy nhận thực* + 2 nhẫn, `391.0 s`) **trước** `KF07` (xé *nhật trình* bếp, `408.6 s`, `SFX-118`); violon Tân ở **`KF03`** (`SC13-KF03a..g`).
> - **`SC-14-KF04` (`ASC-14-04`):** bổ sung **`SFX-121`** (`SC14-KF04a` quạt xoay chậm; `KF02e` quạt dừng).
> - **`SC-15` thứ tự thật:** mở bằng **`SC15-KF02a..d2` (`0.0–31.9 s`, `SFX-122` biển xám/tàu thủy)** → **`SC15-KF01a` (`31.9 s`, `SFX-115` tàu về Bắc)** → **`SC15-KF03c`** (còi tàu rít đêm).
> - **`SC-09-KF01` / `SC-16-KF03` / `SC-17-KF01`:** dẫn rõ `SFX-114` (pháo xa) và `SFX-117` (thuốc lào).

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
| `ASC-01-12` | `SC-01-KF12` | `T012` | 4 s | AMB: `SFX-92` → `SFX-95`, **`SFX-135`** ve kêu · FOLEY: `SFX-28` lật trang, **`SFX-137`** trống trường gỗ · **BRIDGE `SC-01 → SC-02` (`T012 → T012.902`):** J-cut trống trường `SFX-70` + ve/sân trường `SFX-95` (`1,0–1,5 s` trước cut hình) **chồng lấp** nghỉ `1,40 s` sau `T012` và Foley lật trang — crossfade thẳng sang `ASC-02-01`, **không** khoảng lặng chết / không xếp chồng `1,40 s + 4 s + 4 s` |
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
| `ASC-03-07` | `SC-03-KF07` | `T034.10` | 3 s | AMB: room tone hiện đại rất nhẹ · FOLEY: **`SFX-116`** thông báo ĐT, ngón tay lướt *(subframes: `SC03-KF06f..KF07b`)* |
| `ASC-03-08` | `SC-03-KF08` | `T035.03` | 5 s | AMB: room tone nhà buổi chiều chuyển sang sân nhà, phố xa · FOLEY: guốc bước trên gạch, cổng mở, tiếng xì xào xa dần |
| `ASC-03_01-01` | `SC-03_01-KF01` | `OPEN` | 8 s | AMB: phố Hà Nội chuyển mùa, xe kéo, chuông tàu điện, đàn ca xa, chợ phiên rì rào · FOLEY: `SFX-105` kéo, `SFX-51` máy ảnh cổ, `SFX-125` cao gót, `SFX-133` cười bạn, `SFX-136` xe kéo |
| `ASC-03_01-02` | `SC-03_01-KF02` | `T036.01` | 4 s | AMB: phố chiều, tiếng xì xào xa dần · FOLEY: giày cao gót gõ đều, cổng khép sau lưng |
| `ASC-03_01-03` | `SC-03_01-KF03` | `T037` | 8 s | AMB: `SFX-92` đêm khuya sau mưa tạnh *(bỏ mưa rào `SFX-88`, khớp `subframes`)*, **`SFX-87` giọt hiên nhẹ**, `SFX-32` đồng hồ · FOLEY: `SFX-103` then cổng, bước chân loạng choạng, `SFX-75` chén cơm, mẹ khóc nấc rất khẽ (`D` stem — `voice-director`) |
| `ASC-03_01-04` | `SC-03_01-KF04` | `T038.01` | 6 s | AMB: room tone nhà buổi chiều, đồng hồ quả lắc, phố xa ngoài cổng · FOLEY: cổng mở, guốc bước trên gạch, quạt gấp mở khẽ, cửa nhà khép |
| `ASC-03_01-05` | `SC-03_01-KF05` | `T039` | 6 s | AMB: sân nhà buổi sáng, xe kéo xa, chim kêu trong vườn · FOLEY: tay nải buộc dây, guốc mẹ xa dần, then cổng cài |
| `ASC-03_01-06` | `SC-03_01-KF06` | `T041` | 4 s | AMB: phố Hàng Gai buổi chiều, xe kéo xa, chuông tàu điện xa · FOLEY: giày cao gót của bạn gõ vỉa hè, kính tủ rung khẽ |
| `ASC-04-01` | `SC-04-KF01` | `OPEN` | 5 s | AMB: sân nhà buổi chiều, phố xa, đồng hồ quả lắc trong nhà · FOLEY: then cổng mở, sách cũ chạm nhau, giày cao gót Huyền xa dần ngoài cổng |
| `ASC-04-02` | `SC-04-KF02` | `T044` | 6 s | AMB: `SFX-92` → `SFX-93` · FOLEY: `SFX-28` sách, `SFX-29` bút, `SFX-151` máy chữ (thư nặc danh), `SFX-133` cười thanh niên, `SFX-125` cao gót |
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
| `ASC-06-03` | `SC-06-KF03` | `T096.04` | 5 s | AMB: `BGM-44` đĩa kèn, `SFX-133` cười nói · FOLEY: `SFX-129` kim đĩa than, `SFX-141` giày da sàn gỗ, `SFX-124` váy áo |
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
| `ASC-08-12` | `SC-08-KF12` | `T149` | 6 s | AMB: `SFX-92`, `SFX-32` xa, `SFX-73` họ hàng xì xào rất nhỏ rồi tắt · FOLEY: lưng chạm cửa gỗ, vải áo sột soạt, hơi thở nghẹn · NHẠC: piano đơn một nốt trầm lặp chậm, dây đàn kéo dài rất nhỏ, không trống, không cao trào rẻ |
| `ASC-08-13` | `SC-08-KF13` | `T150.025` | 6 s | AMB: room tone phòng khách sáng, họ hàng xì xào xa, phố xa · FOLEY: kéo cắt vải đều, thước dây trượt, hoa cưới sột soạt |
| `ASC-08-14` | `SC-08-KF14` | `T152.03` | 5 s | AMB: room tone phòng khách, phố ngoài cổng · FOLEY: thước dây, kéo dừng, còi ô tô gần |
| `ASC-09-01` | `SC-09-KF01` | `OPEN` | 6 s | AMB: `SFX-90` tiệc cưới, `SFX-106` ô tô đỗ · FOLEY: **`SFX-114`** pháo cưới xa (`SC09-KF01a..c`), ly chạm, ghế dịch · NHẠC DIEGETIC: `BGM-43` (*worldize* LPF khi vào phòng tân hôn) |
| `ASC-09-02` | `SC-09-KF02` | `T161.01` | 6 s | AMB: room tone phòng ngủ nhà Kim, tiệc cưới xa dần ngoài phố, đồng hồ phòng khách vọng vào · FOLEY: trang sức đặt lên bàn từng món |
| `ASC-09-03` | `SC-09-KF03` | `T176` | 5 s | AMB: room tone, đồng hồ xa gõ một tiếng · FOLEY: ghế trang điểm dịch khẽ · LẶNG: giữ room tone sau câu của Kim |
| `ASC-09-04` | `SC-09-KF04` | `T177.06` | 5 s | AMB: room tone phòng ngủ, tiếng thở Kim nặng mùi rượu · FOLEY: vải vét cọ áo gấm, ghế trang điểm kêu khẽ |
| `ASC-09-05` | `SC-09-KF05` | `T179.05` | 6 s | AMB: room tone phòng ngủ, tiếng ngáy Kim, xe kéo xa ngoài phố · FOLEY: nệm giường lún xuống, vải áo sột soạt · LẶNG: không nhạc |
| `ASC-09-06` | `SC-09-KF06` | `T181.03` | 5 s | AMB: nhà Kim buổi sáng, phố Hà Nội, người hầu đi lại · FOLEY: ly chạm nhau khi dọn, gương đặt xuống, còi ô tô xa · J/L-CUT: còi ô tô kéo sang trường đua cảnh 10 |
| `ASC-10-01` | `SC-10-KF01` | `OPEN` | 6 s | AMB: **`SFX-120`** trường đua ngoài trời/vó ngựa (`29` dòng `subframes`), `SFX-93` phố · FOLEY: vé cá ngựa xé, ly chạm, `SFX-106` ô tô |
| `ASC-10-02` | `SC-10-KF02` | `T184` | 5 s | AMB: **`SFX-120`** đám đông trường đua reo khi ngựa về đích · FOLEY: vỗ tay, vé cá ngựa vẫy, ly nâng |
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
| `ASC-11-01` | `SC-11-KF01` | `OPEN` | 8 s | AMB: **`SFX-144`** ô tô nội thất đường đèo, **`SFX-113`** gió đồi/suối xa · FOLEY: **`SFX-119`** bánh nghiến sỏi, `SFX-145` cửa xe, `SFX-148` bà Hội ngáy, **`SFX-149`** ho khô xa, tóc và tà áo bay trong gió, bà Hội ngáy khẽ theo nhịp xe, ly rượu chạm nhau, vải khăn picnic lay trong gió, giày cao gót bước trên cỏ mềm |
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
| `ASC-13-01` | `SC-13-KF01` | `OPEN` | 6 s | AMB: `SFX-98` bếp đêm, `SFX-69` · FOLEY: `SFX-143` bát cơm, **`SFX-147`** đập cửa thình thình, chậu thau nước |
| `ASC-13-02` | `SC-13-KF02` | `T242.01.02` | 4,5 s* | AMB sân nhà lạnh; FOLEY cổng khép sau lưng. |
| `ASC-13-03` | `SC-13-KF03` | `T242.025` | 6 s | AMB: sân cuội, `SFX-93` phố xa · **DIEGETIC: `BGM-46` violon ẻo lả (`SC13-KF03a..g`, *worldize* sảnh cẩm thạch)** · FOLEY: `SFX-103` cổng sắt, giày sân cuội, thang lim |
| `ASC-13-04` | `SC-13-KF04` | `T242.04` | 4 s* | AMB bếp đêm; đồng hồ xa điểm giờ. |
| `ASC-13-05` | `SC-13-KF05` | `T242.07.03` | 4 s* | AMB phòng khách sang im phắc sau tiếng violon. |
| `ASC-13-06` | `SC-13-KF06` | `T244.03` | 4,5 s* | AMB room tone; FOLEY nắp tủ bạc khép nhẹ. |
| `ASC-13-07` | `SC-13-KF07` | `T245.01` | 5 s | *Diễn ra **SAU** `KF08` (`408.6 s`)* · AMB: `SFX-98` xó bếp đêm · FOLEY: `SFX-28` + **`SFX-118`** xé *nhật trình* sắc, đèn dầu khẽ |
| `ASC-13-08` | `SC-13-KF08` | `T245.01` | 4 s* | *Diễn ra **TRƯỚC** `KF07` (`391.0 s`)* · FOLEY: `SFX-28` xé *giấy nhận thực* (`KF08b`), `SFX-101` hai nhẫn rơi sàn cẩm thạch, bước chân xa |
| `ASC-13-09` | `SC-13-KF09` | `T247.01.03` | 4 s* | AMB room tone sáng vắng; đồng hồ đều. |
| `ASC-13-10` | `SC-13-KF10` | `T247.02.03` | 4 s* | FOLEY khóa va ly bấm khép; còi tàu xa J-cut. |
| `ASC-13-11` | `SC-13-KF11` | `T247.02.08` | 3–5 s* | AMB: `SFX-100` + **`SFX-115`** tàu chạy ray, gió qua cửa toa · FOLEY: còi tàu xa, va ly chạm ghế, `SFX-28` giấy vé · J/L-CUT sang `SC-14` |
| `ASC-13-12` | `SC-13-KF12` | `T247.05.03` | 4,5 s* | AMB sân ga & phố Sài Gòn ồn lạ lẫm. |
| `ASC-14-01` | `SC-14-KF01` | `OPEN` | 3–5 s* | AMB: phố Sài Gòn, mưa rào, khách sạn đông khách, tàu điện · FOLEY: **`SFX-131`** xách/đặt va ly da trên vỉa hè ướt *(bỏ "bánh va ly" — sai thời kỳ 1930s)*, `SFX-107` đồng xu, `SFX-103` cửa KS |
| `ASC-14-02` | `SC-14-KF02` | `T248.005` | 4,5 s* | AMB `SFX-93` phố lạ, tàu điện; FOLEY **`SFX-131`** đặt va ly da xuống vỉa hè *(bỏ "bánh va ly")*. |
| `ASC-14-03` | `SC-14-KF03` | `T248.01c` | 4 s* | AMB phố chiều nặng; FOLEY đồng xu chạm gỗ. |
| `ASC-14-04` | `SC-14-KF04` | `T248.02d` | 4 s* | AMB: sảnh KS Sài Gòn ồn thì thầm + **`SFX-121`** quạt trần cũ xoay chậm (`SC14-KF04a`; *lưu ý `KF02e` là quạt dừng*) |
| `ASC-14-05` | `SC-14-KF05` | `T249.05` | 4 s* | AMB mưa rào nhẹ bắt đầu sau cửa chớp. |
| `ASC-14-06` | `SC-14-KF06` | `T250.01` | 5 s* | AMB mưa rào ngoài mái tôn; FOLEY then cửa khép. |
| `ASC-14-07` | `SC-14-KF07` | `T250.03` | 5 s* | AMB mưa ngớt nhỏ; room tone nặng lặng. |
| `ASC-14-08` | `SC-14-KF08` | `T251.04` | 4 s* | AMB phố Sài Gòn đêm nối sáng; tàu điện xa. |
| `ASC-14-09` | `SC-14-KF09` | `T252.09` | 5 s* | AMB room tone câm lặng, chỉ mưa xa dứt. |
| `ASC-15-01` | `SC-15-KF01` | `OPEN` | 3–5 s* | *Bắt đầu lúc `31.9 s` (SAU `KF02`)* · AMB: **`SFX-115`** tàu về Bắc, `SFX-100` ga, `SFX-93` phố Hà Nội · FOLEY: bước chân, va ly đặt xuống |
| `ASC-15-02` | `SC-15-KF02` | `T260.01` | 4 s* | *Mở đầu `SC-15` (`0.0–31.9 s`)* · AMB: **`SFX-122`** biển xám/cảng sương mù, còi tàu thủy rời Pháp → cuối đoạn J-cut **`SFX-115`** về khoang tàu |
| `ASC-15-03` | `SC-15-KF03` | `T260.04` | 4,5 s* | AMB: **`SFX-115`** bánh sắt đều đặn · FOLEY: **`SFX-123`** còi tàu rít đêm one-shot (`SC15-KF03c`) gọi giật Huyền dậy |
| `ASC-15-04` | `SC-15-KF04` | `T260.09` | 4,5 s* | AMB phố Hà Nội chiều đông rì rào. |
| `ASC-15-05` | `SC-15-KF05` | `T260.14` | 4 s* | AMB đồng hồ quả lắc xa, rất nhỏ. |
| `ASC-15-06` | `SC-15-KF06` | `T260.18` | 4 s* | AMB room tone câm, gió chiều lùa lá. |
| `ASC-15-07` | `SC-15-KF07` | `T260.24` | 4,5 s* | AMB phố thưa dần; bước chân chậm nặng. |
| `ASC-15-08` | `SC-15-KF08` | `T260.26` | 4,5 s* | AMB nhạc muffled qua rèm, phố đêm; FOLEY cửa khép. |
| `ASC-15-09` | `SC-15-KF09` | `T260.33` | 5 s* | AMB room tone đêm khuya phố đèn đỏ. |
| `ASC-16-01` | `SC-16-KF01` | `OPEN` | 3–5 s* | AMB: room tone phòng đèn đỏ, phố đêm xa · FOLEY: quyển vở đặt xuống, nước rót, vỏ hạt dưa |
| `ASC-16-02` | `SC-16-KF02` | `T302.01` | 4,5 s* | AMB room tone đặc; FOLEY bìa vở khép. |
| `ASC-16-03` | `SC-16-KF03` | `T303.01` | 4 s* | FOLEY: **`SFX-117`** hơi thuốc lào khẽ (`SC16-KF03a`); phòng im `SFX-92` `−44 LUFS` |
| `ASC-16-04` | `SC-16-KF04` | `T306.025` | 5 s* | AMB phố đêm rất xa; LẶNG hoàn toàn nhạc. |
| `ASC-16-05` | `SC-16-KF05` | `T306.05` | 4,5 s* | AMB room tone phòng khuya (0 nhạc). |
| `ASC-17-01` | `SC-17-KF01` | `OPEN` | 3–5 s* | AMB: `SFX-92`, `SFX-32` xa · FOLEY: `SFX-28` trang vở lật, **`SFX-117`** thuốc lào phụ (`SC17-KF01a`) |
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

1. **Test nhắm mắt (tắt hình):** nghe đoạn mẫu mưa (`SC-08`/`SC-14`), lễ cưới (`SC-09` có `SFX-114`), trường đua (`SC-10` `SFX-120`), phòng nhảy/phố (`SC-06`/`SC-10`), vùng lặng (`SC-12` tại cú đánh/bất tỉnh `T233`, `SC-16`, `SC-18`), bình minh (`SC-20`), và `Epilogue` (`60,0 s`) — nhắm mắt phải nhận ra đúng nơi chốn, thời tiết và khoảng cách `PoA`.
2. **Test tắt tiếng nhìn hình + đối chiếu Foley `subframes/*.md`:** mọi nguồn âm nhìn thấy trong `06` **và `subframes/*.md`** (mưa, nền gạch ướt sau mưa tạnh, tiệc, pháo, trường đua, quạt trần, thuốc lào, tách, kéo, vở, cửa, xe, tàu) đều có cue thật hoặc lý do `intentional silence` đã ghi ở `§2`.
3. **Test gập mono / loa điện thoại & kiểm EQ `1–4 kHz`:** kiểm tra không triệt pha, lời thoại nổi rõ trên loa điện thoại nhỏ ngay cả tại cảnh mưa/tiệc cưới (`BGM-43`, `SFX-88`, `SFX-90`), xác nhận bus `BGM`/`AMB` đã cắt pocket `2–4 dB` vùng `1–3.5 kHz`.
4. **Retime, Stem `DM&E` & Mix Audit cuối:** khi hoàn tất đủ `785` WAV (`durations.json` sau khi duyệt gen lại `5` câu hook `SC-01` và loại `4` WAV cũ cuối `SC-01`), xuất: (a) bảng `LUFS` `19` giọng (`27` nhãn vai `voices.json`) trước–sau *(chú ý trần `−1.5 dBTP` với `BGM-35/39/43/44/45`, `SFX-131_take4`, `SFX-132_take2..4`, `SFX-149_take2`, `SFX-151` và kiểm boost `SFX-148_take2` `−59.3 LUFS`)*, (b) `below_voice_db` đo thật (`[10, 30]` theo `pack.json`), (c) `3` stem **`D` / `M` / `E`** (+ bản **`M&E`** sạch cho `EN`/`JA`), (d) xác nhận toàn video đạt **`−14.0 LUFS` / `TP ≤ −1.5 dBTP`** và ghi nhận `LRA` đo thật.

## 6. Cập nhật sản xuất thực tế (`2027-01-01`) — `Option C`, `stem-v3` & trần `SFX`

> *Phần này ghi nhận cấu hình âm thanh thực tế đang chạy trong `VP-907_vi` (`commit 9ec96936` & `7d38c4cb`, đã kiểm định `PASS` tại [08_FINAL_QC.md](08_FINAL_QC.md)); ghi đè các thông số `stem-v2` / `BGM-35..46` cũ ở §0b–§1 phía trên khi có khác biệt.*

### 6a. Full Score `Option C` (`BGM-47..56`, độ phủ `27.5% → 67.3%`)

Đã tạo bổ sung **`10` bản nhạc không lời** (`eleven_music_v2_5`, `48 kHz stereo 192 kbps`, tổng `960.24 s`, chi `13,204` tín dụng gói Creator) đăng ký đầy đủ tại [BGM/README.md](../../../../../../Resources/Audio/BGM/README.md):

| Mã | Dài (`s`) | `I` (`LUFS`) | `LRA` (`LU`) | `TP` (`dBFS`) | Cụm cảnh chính trên `VP-907_vi` |
| :--- | ---: | ---: | ---: | ---: | :--- |
| `BGM-47` | `90.02` | `−13.1` | `6.4` | `−1.7` | `SC-05 >T083`, `SC-07`, `SC-11` đồi cỏ |
| `BGM-48` | `120.02` | `−19.2` | `15.4` | `−1.3` | `SC-14` *(bản local giới hạn đỉnh `TP −2.3 dBFS`)* |
| `BGM-49` | `90.02` | `−21.0` | `5.0` | `−6.7` | `SC-03.01 >T041`, `SC-08 ≥T144`, `SC-12 >T233`, `SC-13` bếp |
| `BGM-50` | `90.02` | `−16.8` | `4.2` | `−1.4` | `SC-16`, `SC-17`, `SC-19` (`CHỦ KÊNH`) |
| `BGM-51` | `90.02` | `−16.7` | `3.4` | `−1.1` | `SC-03`, `SC-03.01`, `SC-06`, `SC-10` |
| `BGM-52` | `90.02` | `−16.6` | `4.1` | `−1.4` | `SC-02`, `SC-04`, `SC-05` đầu |
| `BGM-53` | `90.02` | `−15.6` | `3.5` | `−1.0` | `SC-10` trường đua & Tân tới |
| `BGM-54` | `120.02` | `−14.5` | `8.5` | `−0.8` | `SC-13` xé báo/ga tàu, `SC-15` tàu thủy/về Bắc |
| `BGM-55` | `90.02` | `−20.7` | `8.4` | `−3.3` | `SC-01` nửa sau, `SC-15` 2 cửa cũ |
| `BGM-56` | `90.02` | `−13.7` | `5.6` | `−0.4` | `SC-20` → nối mượt sang `BGM-39` (`Epilogue`) |

- **Xử lý bản gốc & nối cảnh:** tạo bản nén trước `LRA` cho **`BGM-36_lra`**, **`BGM-44_lra`**, **`BGM-45_lra`** trong `VP-907_vi/assets/bgm/`; tỷ lệ chiếm sóng của `BGM-45` giảm từ **`38.9% → 1.9%`**; thay đoạn `BGM39-SC20-ENDING` cũ bằng **`BGM-56`** để xóa đường nối lặp tại `7415.62 s`; nâng `Epilogue 0–50 s` từ **`−25.7 → −13.9 LUFS`**.

### 6b. Bộ trộn `stem-v3`, sửa trần tăng `SFX` (`7d38c4cb`) & `SFX-88_warm`

- **Tham số `stem-v3` khóa trên [`pack.json`](../../../../pack.json):** `sidechaincompress` **`threshold=0.06 / ratio=1.8 / attack=30 ms / release=600 ms`**, `POCKET_EQ_BGM` **`−1.5 dB`**, `bed_below_db: [0, 30]`, `lint.bed_db_range: [10, 16]`.
- **Chặn nhiễu trắng nền `SFX` (`7d38c4cb`):** giới hạn tăng gain tối đa `sfx_max_gain_db: +6.0 dB`, thêm đo `active_mean_db()` và cảnh báo `LINT-SFX-BOOST`. Riêng `SC-14` thay mưa nền bằng **`SFX-88_rain-wet-street-night_warm.mp3`** (`−23.0 dB`) và hạ `SFX-92` xuống `−26.7 dB` → mức `E_effects` `[6275–6360 s]` giảm **`−34.9 → −40.4 LUFS`**.
- **Số đo tổng thể `full_mix.wav` (`1,435,321,678 B`):** **`I = −14.1 LUFS`**, **`LRA = 3.4 LU`**, **`TP = −2.5 dBFS`**, `0` clip.

### 6c. Dâng nhạc ở đoạn trống lời mở/kết series (`CH-10` — `Cách C`) & nhạc Gen Z **`BGM-57`** (`EP01 v3`)

- Vì `sidechaincompress` của `stem-v3` chỉ hạ nhẹ khi có thoại (`makeup=1`, không tự đẩy nhạc lên), để tránh bơm/giật nhạc giữa các câu thoại ngắn, bản **Tập Mũi Nhọn #1 (`EP01` — `SC-03`)** áp **`Cách C`**: tự chia cue và **dâng nhạc thủ công** tại màn tựa **`SCR-01`** (`2.8 s`), khoảng lấy hơi/nghỉ/đuôi trên **`SCR-04`** (`20.0 s`), rồi hạ êm khi lời thoại vào. Cơ chế tự động theo khoảng trống thoại toàn cục (`gap ≥ 4.0 s`) để sau khi đo thực tế trên `EP01`.
- **Vá khoảng trống nhạc `03:05 → 04:19` trên `EP01` (`2027-01-01`, chủ kênh chốt bản `v3` nâng nhạc `+2.0 dB`):**
  - `BGM-37` kéo đến `03:00.5` (`fade_out 0.8 s`) → nghỉ `0.48 s`.
  - **`BGM-57`** (*Modern Gen-Z Scroll Satire*, `45.024 s`, `633` credit, `0` vocal — cắt `12.0 → 40.82 s` lấy đuôi thu gọn tự nhiên) tại **`03:00.98 → 03:29.80`** đúng đoạn bình luận *"hội đồng đạo đức vào họp"* (`M − D = −10.5 dB` ở `v3`).
  - Nghỉ rửa tai `0.54 s` → **`BGM-47`** (`huyen-moonlight-theme`, `03:30.34 → 04:19.80`, `fade_in 2.2 s / fade_out 3.2 s`, đoạn `04:05–04:15` nở ấm `−23.7 LUFS`, `M − D = −6.0 dB` ở `v3`) → nghỉ `0.41 s` → **`BGM-49`** (`SCR-04`).
  - Toàn bus nhạc đi qua limiter **`−1.8 dBTP`** trước khi trộn (`I = −14.0 LUFS / LRA = 5.1 LU / TP = −1.7 dBFS`, `0` clip).
- *(Lưu ý `2027-01-02`: `BGM-57` **CHỈ giữ file cho `SHORT_02`** và bản trích đoạn `EP01` `SC-03` cũ; **đã loại khỏi `EP01_FULL` (`SC-01 → SC-03.01 + SCR-04`)** — xem `§6d`.)*

### 6d. Khóa âm thanh chính thức `EP01_FULL` (`SC-01 → SC-03.01 + SCR-04`, `2027-01-02`)

> **Phạm vi đồng bộ:** chỉ **`SC-01 → SC-03.01` (`135` `T`) + `SCR-04` (`22.0 s`)** cho dự án `VP-908_vi` (`EP01_FULL`); **giữ nguyên `100%` `SC-04 → Epilogue`**. Nguồn thượng nguồn: [05_SCRIPT.md](05_SCRIPT.md) (`2027-01-02`) & [SERIES_EP01_FULL.md](SERIES_EP01_FULL.md). Mọi thông số `LUFS` / `TP` dưới đây đo trực tiếp bằng `ffmpeg ebur128=peak=true` ngày `2027-01-02`.

#### 1) Khóa mạch nhạc `100%` 1930s & loại `BGM-57` (Gen Z)

- **Loại bỏ `BGM-57`** (`BGM-57_modern-genz-scroll-satire.mp3`, `45.02 s`, `I = −15.3 LUFS`, `TP = −1.3 dBFS`) khỏi toàn bộ `EP01_FULL` (`SC-01 → SC-03.01 + SCR-04`). **File vẫn giữ trên đĩa cho `SHORT_02`** (và tham chiếu trích đoạn `EP01` `6s10P7TUmC0` cũ).
- **Trình tự score khóa cho `EP01_FULL`:**

| Chặng | Phạm vi `T-ID` / Mốc | Bài `BGM` | Dài gốc / `I` / `TP` | Ghi chú chuyển & dâng nhạc |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `SC-01` hook + nhà người kể | **`BGM-35`** | `60.00 s` · `−18.3 LUFS` · `−0.9 dBFS` | Dip về `0` ở màn đen tựa `LÀM ĐĨ` → vào lại nhà người kể |
| 2 | `SC-01` phòng đèn đỏ (nửa sau) | **`BGM-55`** | `90.02 s` · `−20.7 LUFS` · `−3.3 dBFS` | Crossfade từ `BGM-35`, J-cut rút trước `SC-02` |
| 3 | `SC-02` sân trường / lớp / đầu nhà | **`BGM-52`** | `90.02 s` · `−16.6 LUFS` · `−1.4 dBFS` | Rút sạch trước cảnh mâm giỗ (`T021.08.20`) |
| 4 | `SC-02` mâm giỗ (`T021.08.20–25`) | **`0` BGM** | — | **Tắt nhạc hoàn toàn**, chỉ `SFX-90` (`LPF 1.8 kHz`) + Foley bát đũa → **ngắt cụt `0.8–1.0 s` trước `T021.08.25` `CẢ NHÀ`** |
| 5 | `SC-02` buồng tối **`[KHÔNG HÀI]`** (sau `T021.08.28`) | **`BGM-49`** | `90.02 s` · `−21.0 LUFS` · `−6.7 dBFS` | Trong lúc đòn `T021.08.26–28` giữ tối/lặng với `SFX-92` + `SFX-32` + `SFX-153`; `BGM-49` chỉ vào lạnh sau `T021.08.28` |
| 6 | `SC-03` đoạn mỉa quần trắng (`T034.05–08`) | **`BGM-37`** | `60.00 s` · `−23.7 LUFS` · `−4.4 dBFS` | Phố Hà Nội 1930 Âu hóa; rút trước `T035` |
| 7 | `SC-03` kết & nhật ký (`T035–035.03`, kèm `T035.02.1`) | **`BGM-47`** | `90.02 s` · `−13.1 LUFS` · `−1.7 dBFS` | Nở ấm quanh đoạn nhật ký `T035.02.1` (kèm `SFX-80` lật trang đầu) |
| 8 | `SC-03.01` phố Hàng Gai (`T035.902–037`) | **`BGM-51`** | `90.02 s` · `−16.7 LUFS` · `−1.1 dBFS` | Rút sạch trước đêm `3h` / rước bà Hai / mẹ về quê |
| 9 | `SC-03.01` nhà nứt → lá thư (`T038.901–T042`) | **`BGM-49`** | `90.02 s` · `−21.0 LUFS` · `−6.7 dBFS` | Vào lạnh sau khi nhà rạn nứt (`T038.901`), giữ khoảng lặng tự nhiên khi mẹ về quê |
| 10 | **`SCR-04`** cuối tập (`22.0 s`) | **`BGM-49`** *(cắt offset)* | `90.02 s` · `−21.0 LUFS` · `−6.7 dBFS` | **Vá rãnh hụt `F-F1-02` (xem mục 2 dưới đây)** |

#### 2) Vá rãnh hụt `F-F1-02` trên `SCR-04` (`BGM-49`, `22.0 s`)

- **Phép đo `BGM-49` (`ebur128` theo cửa sổ `2 s`):** các rãnh hụt lớn nhất nằm tại **`0–2 s`** (`min −34.5`, `avg −26.2 LUFS`), **`12–14 s`** (`min −32.4`, `avg −26.0 LUFS`), và đuôi tắt dần **`80–90 s`** (`−28.7 → −35.6 → −41.0 → −53.5 LUFS`).
- **Đề xuất cắt offset `22.0 s` (tránh hẳn `12 s` & `80–90 s`):** chọn **`44.0–66.0 s`** (`min −31.5 LUFS`, `avg −21.3 LUFS`, `20` khung `< −26 LUFS`) **hoặc** **`58.0–80.0 s`** (`min −31.6 LUFS`, `avg −21.2 LUFS`, ít khung `< −26 LUFS` nhất: `19`) — đủ trọn vẹn cho **`22.0 s`** gồm: khoảng lặng lấy hơi (`~1.0 s`) + **`EP01_FULL_HOOK_NEXT` (`10.96 s`)** + nghỉ giữa (`~1.0 s`) + **`EP01_FULL_CTA` (`7.12 s`)** + đuôi ngân (`~1.92 s`).
- **Lưu ý `tools/vidkit`:** schema `timeline.json` hiện **không có** khóa `offset`/`in_point` cho clip `bgm`, nên khi dựng `VP-908_vi` phải tạo sẵn file cắt cục bộ (ví dụ `BGM-49_scr04-slice.mp3` đăng ký `asset-register.md`) hoặc mở ticket `vidkit-dev` thêm khóa `in_point`. Áp `Cách C` chia clip để dâng nhẹ ở đầu/nghỉ giữa/đuôi khi không có thoại.

#### 3) Bảo toàn `100%` Foley & Ambience (`SC-01`, `SC-02`, `SC-03`, `SC-03.01`) & bảng `gain_db` đo thật (`vidkit-operator §6`)

> **Công thức bắt buộc:** `gain_db = LUFS mục tiêu hiệu dụng − LUFS file đo thật`. Mọi số dưới đây dùng đúng take gốc ngắn nhất trong `Docs/Resources/Audio/SFX/` *(đo `2027-01-02`)*. **Cảnh báo trần `sfx_max_gain_db`:** `tools/vidkit` mặc định kẹp tăng gain tối đa **`+6.0 dB`** (`LINT-SFX-BOOST`); các mã cần boost `> +6.0 dB` (đặc biệt `SFX-152`, `SFX-124`, `SFX-32`, `SFX-73`, `SFX-150`, `SFX-92`, `SFX-80`) phải **pre-boost/tạo bản cục bộ đăng ký `asset-register.md`** hoặc nâng trần `sfx_max_gain_db` trong `pack.json`.

| Cảnh | Mã `SFX` | Vai trò / Neo `T-ID` | Dài (`s`) | `I` gốc (`LUFS`) | `TP` (`dBFS`) | Mục tiêu hiệu dụng (`LUFS`) | `gain_db` tính toán |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| `SC-01` | `SFX-87` | Mưa hiên đêm | `15.00` | `−41.0` | `−22.7` | `−36…−34` | **`+5.0…+7.0`** |
| `SC-01` | `SFX-96` | Tiếng hát / jazz xa qua vách (`LPF 1.6 kHz`) | `15.00` | `−25.8` | `−9.0` | `−36…−32` | **`−10.2…−6.2`** |
| `SC-01` | `SFX-102` | Guốc hành lang | `4.00` | `−38.1` | `−16.8` | `−32…−28` | **`+6.1…+10.1`** |
| `SC-01` | `SFX-103` | Cửa mở / then cửa cài | `3.00` | `−27.0` | `−8.4` | `−32…−28` | **`−5.0…−1.0`** |
| `SC-01` | `SFX-74` | Mũ phớt rơi | `1.00` | `−28.6` | `−4.4` | `−30…−28` | **`−1.4…+0.6`** |
| `SC-01` | `SFX-127`/`128` | Ly chạm / rót rượu | `2.48`/`3.00` | `−32.7…−27.7` / `−43.8…−40.8` | — | `−32…−28` | Theo take chọn |
| `SC-01` | `SFX-75` | Chén đũa nhà người kể | `3.00` | `−37.7` | `−9.1` | `−32…−28` | **`+5.7…+9.7`** |
| `SC-01` | `SFX-76` | Ghế gỗ dịch | `2.00` | `−37.8` | `−23.3` | `−32…−28` | **`+5.8…+9.8`** |
| `SC-01` | `SFX-98` | Bếp đêm nhà người kể | `12.00` | `−34.8` | `−4.1` | `−40…−36` | **`−5.2…−1.2`** |
| `SC-01` | `SFX-80` | Lật trang nhật ký (`T012` → `SC-02`) | `3.00` | `−38.6` | `−9.0` | `−32…−28` *(limiter)* | **`+6.6…+10.6`** |
| `SC-01→02` | `SFX-137` | Trống trường gỗ J-cut | `3.00` | `−35.9` | `−16.5` | `−32…−28` | **`+3.9…+7.9`** |
| `SC-01→02` | `SFX-70` | Chuông trường đồng J-cut | `2.48` | `−21.6` | `−7.2` | `−30…−28` | **`−8.4…−6.4`** |
| `SC-01→02` | `SFX-95` | Sân trường buổi sáng | `15.00` | `−38.9` | `−26.3` | `−38…−36` | **`+0.9…+2.9`** |
| **`SC-02`** | **`SFX-152`** | **Gà cục tác xa vườn chuồng gà (`T021.08.11–18`)** *(file mới `SFX-152_hen-cluck-garden-distant.mp3`, chờ ghi vào `SFX/README.md`)* | **`8.00`** | **`−45.0`** | **`−22.2`** | **`−33…−29`** | **`+12.0…+16.0`** *(cần vượt/pre-boost trần `+6 dB`)* |
| `SC-02` | `SFX-112` / `SFX-135` | Gió lá bàng / ve kêu vườn gà | `12.00`/`15.00` | `−41.9` / `−41.5` | `−28.6` / `−29.8` | `−40…−36` | **`+1.9…+5.9`** / **`+1.5…+5.5`** |
| `SC-02` | `SFX-99` | Chim sân vườn | `15.00` | `−42.1` | `−29.1` | `−40…−36` | **`+2.1…+6.1`** |
| `SC-02` | `SFX-124` | Vải quần áo vú già rũ phơi | `3.00` | `−46.4` | `−31.0` | `−34…−30` | **`+12.4…+16.4`** |
| **`SC-02`** | **`SFX-90`** | **Mâm giỗ (`T021.08.20–24`, `LPF 1.8 kHz`) → ngắt cụt `0.8–1.0 s` trước `T021.08.25` `CẢ NHÀ`** | `12.00` | `−33.6` | `−5.5` | `−36…−34` | **`−2.4…−0.4`** |
| `SC-02` | `SFX-143`/`75`/`76` | Bát cơm / đũa / ghế mâm giỗ | `3.00`/`3.00`/`2.00` | `−38.1`/`−37.7`/`−37.8` | `−9.9`/`−9.1`/`−23.3` | `−32…−28` | **`+6.1…+10.1`** / **`+5.7…+9.7`** / **`+5.8…+9.8`** |
| `SC-02` | `SFX-92` | Room tone tối buồng ngủ `[KHÔNG HÀI]` | `15.00` | `−51.4` | `−38.5` | `−46…−42` | **`+5.4…+9.4`** |
| `SC-02` | `SFX-32` | Đồng hồ quả lắc | `12.80` | `−56.1` | `−34.9` | `−44…−38` | **`+12.1…+18.1`** |
| **`SC-02`** | **`SFX-153`** | **Cây xe điếu chạm gỗ đanh gọn (`T021.08.26–28`, `[KHÔNG HÀI]`, không tả bạo lực trực diện)** *(file mới `SFX-153_bamboo-pipe-wood-tap-muted.mp3`, chờ ghi vào `SFX/README.md`)* | **`3.00`** | **`−27.9`** | **`−8.1`** | **`−32…−28`** | **`−4.1…−0.1`** |
| `SC-03` | `SFX-93` | Phố / tàu điện 1930 | `15.00` | `−33.8` | `−18.7` | `−36…−34` | **`−2.2…−0.2`** |
| `SC-03` | `SFX-73` | Xì xào sau cổng | `6.00` | `−46.3` | `−24.5` | `−36…−32` | **`+10.3…+14.3`** |
| `SC-03` | `SFX-102`/`125` | Guốc vs giày cao gót | `4.00`/`4.00` | `−38.1`/`−40.3` | `−16.8`/`−14.8` | `−32…−28` | **`+6.1…+10.1`** / **`+8.3…+12.3`** |
| `SC-03` | `SFX-124` | Vải áo trắng | `3.00` | `−46.4` | `−31.0` | `−34…−30` | **`+12.4…+16.4`** |
| `SC-03` | `SFX-32` | Đồng hồ quả lắc | `12.80` | `−56.1` | `−34.9` | `−44…−38` | **`+12.1…+18.1`** |
| `SC-03` | **`SFX-80`** | **Lật trang nhật ký đầu `T035.02.1`** | `3.00` | `−38.6` | `−9.0` | `−32…−28` *(limiter)* | **`+6.6…+10.6`** |
| `SC-03.01` | `SFX-93` | Phố Hàng Gai | `15.00` | `−33.8` | `−18.7` | `−36…−34` | **`−2.2…−0.2`** |
| `SC-03.01` | `SFX-108` | Máy may đạp chân | `12.00` | `−39.7` | `−27.5` | `−38…−34` | **`+1.7…+5.7`** |
| `SC-03.01` | `SFX-105` | Kéo cắt vải | `3.00` | `−32.4` | `−6.1` | `−32…−28` | **`+0.4…+4.4`** |
| `SC-03.01` | `SFX-51` | Máy ảnh cổ | `1.00` | `−29.1` | `−8.9` | `−32…−28` | **`−2.9…+1.1`** |
| `SC-03.01` | `SFX-125` | Giày cao gót Hàng Gai | `4.00` | `−40.3` | `−14.8` | `−32…−28` | **`+8.3…+12.3`** |
| `SC-03.01` | `SFX-133` | Cười bạn tân thời | `12.00` | `−36.2` | `−17.4` | `−36…−34` | **`+0.2…+2.2`** |
| `SC-03.01` | `SFX-87` | Mưa đêm `3h` / giọt hiên | `15.00` | `−41.0` | `−22.7` | `−36…−34` | **`+5.0…+7.0`** |
| `SC-03.01` | `SFX-126` / `SFX-136` | Chuông đồng hồ điểm `3h` (`SFX-126`) & xe kéo khuya (`SFX-136`) | `6.00`/`12.00` | `−38.5` / `−32.6` | `−23.5` / `−15.3` | `−32…−28` / `−36…−34` | **`+6.5…+10.5`** / **`−3.4…−1.4`** |
| `SC-03.01` | `SFX-103` | Bước chân / then cổng khuya | `3.00` | `−27.0` | `−8.4` | `−32…−28` | **`−5.0…−1.0`** |
| `SC-03.01` | `SFX-150` / `SFX-111` | Quạt gấp bà hai phe phẩy / gập quạt | `6.00`/`3.00` | `−49.5` / `−32.3` | `−33.0` / `−11.9` | `−36…−32` / `−32…−28` | **`+13.5…+17.5`** / **`+0.3…+4.3`** |
| `SC-03.01` | `SFX-99` | Chim sân khi mẹ về quê | `15.00` | `−42.1` | `−29.1` | `−40…−36` | **`+2.1…+6.1`** |
| `SC-03.01` | `SFX-104` | Lá thư hộp gương | `3.00` | `−38.9` | `−11.1` | `−32…−28` | **`+6.9…+10.9`** |

*(Ghi chú kỹ thuật `VP-908_vi`: `SFX-126` là **chuông đồng hồ điểm giờ** còn `SFX-136` là **xe kéo** — giữ đủ cả hai tại đêm `3h` `SC-03.01`.)*
