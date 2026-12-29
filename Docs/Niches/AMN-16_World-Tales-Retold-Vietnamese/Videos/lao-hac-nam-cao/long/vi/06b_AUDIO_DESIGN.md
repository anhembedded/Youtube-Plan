# 06b — Audio Design · *Lão Hạc* (`AMN-16`, `long/vi` `16:9`)

> **Đồng bộ `1:1`:** [`05_SCRIPT.md`](05_SCRIPT.md) (`94` cảnh + `Epilogue`, `402` `T-ID`) · [`05b_VOICE_PRODUCTION.md`](05b_VOICE_PRODUCTION.md) (`eleven_v4` tạm dự kiến) · [`06_COMIC_PAGE_DIRECTION.md`](06_COMIC_PAGE_DIRECTION.md) + `subframes/` (`312` ảnh tạo mới) · [`06_VISUAL_STORYBOARD.md`](06_VISUAL_STORYBOARD.md).
>
> **Lưu ý trung thực về kho stock:** `Docs/Resources/Audio/` hiện mạnh về bối cảnh Hà Nội đô thị `1930` (*Làm Đĩ*) và tài liệu lịch sử. Tài liệu này **CHỈ** gắn mã stock thật đã kiểm chứng tồn tại trên ổ đĩa; mọi âm thanh làng quê Bắc Bộ `1940s` chưa có (tiếng Cậu Vàng sủa/rên, đập cổng tre, điếu cày, gà gáy làng, nắp hòm gỗ…) đều được khai rõ tại **`§3b`** làm Generation Spec chờ chủ dự án duyệt chi phí — **tuyệt đối không** thế âm đô thị sai bối cảnh.

## 0. Khóa âm thanh `4` lớp & mục tiêu `LUFS` (đo thật khi mix)
1. **Voice (chính):** lấy median `LUFS` của `NGƯỜI DẪN` làm mốc (`~−14 LUFS` bản cuối); chuẩn hóa các vai phụ theo mốc nhưng giữ `~50%` chênh lệch từng clip.
2. **Ambience bed (xuyên cut):** **`−36…−40 LUFS`** hiệu dụng (mưa/chợ **`−34…−36 LUFS`**); J-cut vào trước **`1,0–1,5 s`**, L-cut đuôi **`1,0–1,5 s`**, fade **`~1,4 s`**. Vùng **`[NO-HUMOR ZONE]` (`SC01` & `SC50–SC94`)** giữ room tone **`−42…−46 LUFS`**.
3. **Foley vật chứng / hành động:** đỉnh **`−28…−32 LUFS`** hiệu dụng (bát đũa, cửa/cổng, giấy vườn, xu bạc, chổi tre, than hồng).
4. **Score (`BGM-nn`):** sidechain-duck dưới thoại; **`[NO-HUMOR ZONE]`** chỉ dùng nhạc trầm tối giản (`BGM-45` / `BGM-32` / `BGM-19 take 2`) hoặc tắt hẳn nhường room tone (`SC01, SC50, SC51, SC78, SC81–84, SC86`). Gain tính từ file thật: `gain_db = target LUFS − measured file LUFS`.

## 1. Kho `BGM` / `SFX` thật ĐÃ KIỂM CHỨNG trên `Docs/Resources/Audio/`
- **BGM (`6` bài thật — `BGM-22` dự phòng chưa gắn dòng `§2`):**
  - `BGM-06` (`BGM-06_ancient-temple-sunset-take1.mp3`) — sáo gỗ/dây mộc nhẹ dự phòng làng quê chiều (`SC02–SC25`)
  - `BGM-07` (`BGM-07_ancient-temple-sunset-take2.mp3`) — biến thể dây mộc nhẹ (`SC02–SC25`)
  - `BGM-19` (`BGM-19_solemn-rural-tension_take2.mp3`) — **nền nông thôn trầm căng không trống** (`SC26–SC48`)
  - `BGM-32` (`BGM-32_quiet-human-horizon.mp3`) — solo cello + felt piano nhân bản lắng (`SC85, SC87–SC94, EPILOGUE`)
  - `BGM-45` (`BGM-45_hanoi-1930-diary-motif.mp3`) — motif piano/cello tối giản (`SC49, SC52–SC80` — *nghe kiểm độ đô thị; ưu tiên `GAP-10` nếu lệch chất quê*)
  - `BGM-22` (`BGM-22_solemn-cinema-strings.mp3`) — *dự phòng chưa gắn vào `§2`*
- **SFX/AMB thật đã kiểm chứng (`20` file trên đĩa — `5` file dự phòng chưa gắn `§2`: `SFX-28, SFX-29, SFX-32, SFX-52, SFX-80`; lưu ý `SFX-86` mái ngói / `SFX-79` nền đá / `SFX-99` chim Hà Nội cần nghe kiểm khi mix):** `SFX-25` (room tone yên tĩnh — chỉ dùng làm bed, không gán Foley đất/lá), `SFX-47` (bước chân đường đất), `SFX-72` (dế đêm tĩnh ngoài vườn tre), `SFX-75` (bát/chén đũa bàn gỗ), `SFX-79` (chổi tre quét nền), `SFX-86` (mưa gõ mái — tạm cho mái rạ), `SFX-87` (giọt rơi hiên), `SFX-91` (room tone nhà gỗ ngày), `SFX-92` (room tone đêm), `SFX-98` (gian bếp xưa), `SFX-99` (bình minh chim hót xa), `SFX-103` (cửa gỗ mở/then), `SFX-104` (mở thư/giấy gấp), `SFX-107` (đếm xu — **CHỈ** cảnh tiền bạc), `SFX-112` (gió tán lá).

## 2. AV Matrix & Cue Map theo từng cảnh (`94` cảnh + `Epilogue`)
| Cảnh | Dải `T-ID` | Mã cue | Không gian / Giờ | Ambience bed (xuyên cut) | Foley vật chứng | Score (`BGM-nn`) | Vùng lặng / Gap cần sinh (`§3b`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `SC01` | `T001–T005` | `ASC-01` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-75`, `SFX-103` | *(tắt nhạc — giữ room tone)* | `GAP-02` (đập cổng tre), `[NO-HUMOR ZONE]` |
| `SC02` | `T006–T011` | `ASC-02` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | — *(giữ bed/room tone nhẹ)* | `BGM-06` / `BGM-07` *(dịu)* | `GAP-01` (Cậu Vàng sủa/rên), `GAP-03` (gà gáy sớm) |
| `SC03` | `T012–T015` | `ASC-03` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-75` | `BGM-06` / `BGM-07` *(dịu)* | — |
| `SC04` | `T016–T018` | `ASC-04` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | — *(giữ bed/room tone nhẹ)* | `BGM-06` / `BGM-07` *(dịu)* | — |
| `SC05` | `T019–T022` | `ASC-05` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | — *(giữ bed/room tone nhẹ)* | `BGM-06` / `BGM-07` *(dịu)* | — |
| `SC06` | `T023–T024` | `ASC-06` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | — *(giữ bed/room tone nhẹ)* | `BGM-06` / `BGM-07` *(dịu)* | — |
| `SC07` | `T025–T028` | `ASC-07` | Lớp học làng sáng | `SFX-112` (gió lá) + `SFX-91` | — *(giữ bed/room tone nhẹ)* | `BGM-06` / `BGM-07` *(dịu)* | `GAP-01` (Cậu Vàng sủa/rên) |
| `SC08` | `T029–T039` | `ASC-08` | Chợ quê sáng | `SFX-47` + **`GAP-05` (chợ quê)** | `SFX-107` | `BGM-06` / `BGM-07` *(dịu)* | `GAP-05` (chợ quê) |
| `SC09` | `T040–T044` | `ASC-09` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-103`, `SFX-75`, `SFX-98` | `BGM-06` / `BGM-07` *(dịu)* | — |
| `SC10` | `T045–T049` | `ASC-10` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-103`, `SFX-75` | `BGM-06` / `BGM-07` *(dịu)* | — |
| `SC11` | `T050–T055` | `ASC-11` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-103`, `SFX-47` | `BGM-06` / `BGM-07` *(dịu)* | — |
| `SC12` | `T056–T060` | `ASC-12` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-98` | `BGM-06` / `BGM-07` *(dịu)* | `GAP-10` (nhạc quê mộc) |
| `SC13` | `T061–T065` | `ASC-13` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-103`, `SFX-107`, `SFX-104` | `BGM-06` / `BGM-07` *(dịu)* | — |
| `SC14` | `T066–T070` | `ASC-14` | Vườn/đường làng | `SFX-112` (gió tre) + `SFX-99` (chim xa) | `SFX-103`, `SFX-104`, `SFX-47` | `BGM-06` / `BGM-07` *(dịu)* | `GAP-07` (cuốc/tưới rau) |
| `SC15` | `T071–T075` | `ASC-15` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-75` | `BGM-06` / `BGM-07` *(dịu)* | — |
| `SC16` | `T076–T079` | `ASC-16` | Nhà/sân đêm | `SFX-72` (dế đêm) + `SFX-92` | `SFX-103` | `BGM-06` / `BGM-07` *(dịu)* | `GAP-04` (điếu cày/than), `GAP-08` (gió tre đêm) |
| `SC17` | `T080–T084` | `ASC-17` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-103` | `BGM-06` / `BGM-07` *(dịu)* | `GAP-01` (Cậu Vàng sủa/rên) |
| `SC18` | `T085–T089` | `ASC-18` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-103` | `BGM-06` / `BGM-07` *(dịu)* | `GAP-01` (Cậu Vàng sủa/rên) |
| `SC19` | `T090–T093` | `ASC-19` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-103` | `BGM-06` / `BGM-07` *(dịu)* | `GAP-01` (Cậu Vàng sủa/rên) |
| `SC20` | `T094–T098` | `ASC-20` | Vườn/đường làng | `SFX-112` (gió tre) + `SFX-99` (chim xa) | `SFX-47` | `BGM-06` / `BGM-07` *(dịu)* | `GAP-03` (gà gáy sớm) |
| `SC21` | `T099–T102` | `ASC-21` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-103` | `BGM-06` / `BGM-07` *(dịu)* | — |
| `SC22` | `T103–T107` | `ASC-22` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-103` | `BGM-06` / `BGM-07` *(dịu)* | `GAP-01` (Cậu Vàng sủa/rên) |
| `SC23` | `T108–T111` | `ASC-23` | Nhà lá ngày giỗ | `SFX-91` + **`GAP-06` (ngày giỗ)** | — *(giữ bed/room tone nhẹ)* | `BGM-06` / `BGM-07` *(dịu)* | `GAP-06` (hương/nhang tĩnh) |
| `SC24` | `T112–T115` | `ASC-24` | Nhà/sân đêm | `SFX-72` (dế đêm) + `SFX-92` | `SFX-75`, `SFX-47` | `BGM-06` / `BGM-07` *(dịu)* | — |
| `SC25` | `T116–T119` | `ASC-25` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-103`, `SFX-75` | `BGM-06` / `BGM-07` *(dịu)* | — |
| `SC26` | `T120–T123` | `ASC-26` | Nhà lá mưa/dột | `SFX-86` *(tạm mái ngói)* + `SFX-87` (giọt hiên) | — *(giữ bed/room tone nhẹ)* | `BGM-19` *(take 2)* | — |
| `SC27` | `T124–T127` | `ASC-27` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-47` | `BGM-19` *(take 2)* | — |
| `SC28` | `T128–T131` | `ASC-28` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-98` | `BGM-19` *(take 2)* | — |
| `SC29` | `T132–T135` | `ASC-29` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | — *(giữ bed/room tone nhẹ)* | `BGM-19` *(take 2)* | — |
| `SC30` | `T136–T139` | `ASC-30` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | — *(giữ bed/room tone nhẹ)* | `BGM-19` *(take 2)* | — |
| `SC31` | `T140–T143` | `ASC-31` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-103` | `BGM-19` *(take 2)* | `GAP-09` (chõng tre cọt kẹt) |
| `SC32` | `T144–T147` | `ASC-32` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-103`, `SFX-75` | `BGM-19` *(take 2)* | `GAP-09` (chõng tre cọt kẹt) |
| `SC33` | `T148–T151` | `ASC-33` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-103`, `SFX-75`, `SFX-98` | `BGM-19` *(take 2)* | `GAP-09` (chõng tre cọt kẹt) |
| `SC34` | `T152–T155` | `ASC-34` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-103`, `SFX-75` | `BGM-19` *(take 2)* | `GAP-09` (chõng tre cọt kẹt) |
| `SC35` | `T156–T160` | `ASC-35` | Vườn/đường làng | `SFX-112` (gió tre) + `SFX-99` (chim xa) | — *(giữ bed/room tone nhẹ)* | `BGM-19` *(take 2)* | — |
| `SC36` | `T161–T165` | `ASC-36` | Vườn/đường làng | `SFX-112` (gió tre) + `SFX-99` (chim xa) | `SFX-103` | `BGM-19` *(take 2)* | — |
| `SC37` | `T166–T169` | `ASC-37` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-107` | `BGM-19` *(take 2)* | — |
| `SC38` | `T170–T173` | `ASC-38` | Nhà/sân đêm | `SFX-72` (dế đêm) + `SFX-92` | `SFX-103`, `SFX-107` | `BGM-19` *(take 2)* | — |
| `SC39` | `T174–T177` | `ASC-39` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | — *(giữ bed/room tone nhẹ)* | `BGM-19` *(take 2)* | — |
| `SC40` | `T178–T181` | `ASC-40` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-47` | `BGM-19` *(take 2)* | — |
| `SC41` | `T182–T185` | `ASC-41` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-75` | `BGM-19` *(take 2)* | — |
| `SC42` | `T186–T189` | `ASC-42` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-103`, `SFX-75` | `BGM-19` *(take 2)* | — |
| `SC43` | `T190–T193` | `ASC-43` | Lớp học làng sáng | `SFX-112` (gió lá) + `SFX-91` | `SFX-103` | `BGM-19` *(take 2)* | — |
| `SC44` | `T194–T197` | `ASC-44` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-98` | `BGM-19` *(take 2)* | — |
| `SC45` | `T198–T202` | `ASC-45` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-103` | `BGM-19` *(take 2)* | — |
| `SC46` | `T203–T206` | `ASC-46` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-75`, `SFX-98` | `BGM-19` *(take 2)* | — |
| `SC47` | `T207–T210` | `ASC-47` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-103`, `SFX-47` | `BGM-19` *(take 2)* | — |
| `SC48` | `T211–T214` | `ASC-48` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-103` | `BGM-19` *(take 2)* | — |
| `SC49` | `T215–T219` | `ASC-49` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-75`, `SFX-107` | `BGM-45` (mỏng) | `GAP-01` (Cậu Vàng sủa/rên) |
| `SC50` | `T220–T223` | `ASC-50` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-103`, `SFX-75`, `SFX-107` | *(tắt nhạc — giữ room tone)* | `GAP-01` (Cậu Vàng sủa/rên), `[NO-HUMOR ZONE]` |
| `SC51` | `T224–T227` | `ASC-51` | Nhà/sân đêm | `SFX-72` (dế đêm) + `SFX-92` | — *(giữ bed/room tone nhẹ)* | *(tắt nhạc — giữ room tone)* | `[NO-HUMOR ZONE]` |
| `SC52` | `T228–T231` | `ASC-52` | Nhà/sân đêm | `SFX-72` (dế đêm) + `SFX-92` | — *(giữ bed/room tone nhẹ)* | `BGM-45` (mỏng) | `[NO-HUMOR ZONE]` |
| `SC53` | `T232–T235` | `ASC-53` | Nhà/sân đêm | `SFX-72` (dế đêm) + `SFX-92` | `SFX-75`, `SFX-103` | `BGM-45` (mỏng) | `[NO-HUMOR ZONE]` |
| `SC54` | `T236–T239` | `ASC-54` | Nhà/sân đêm | `SFX-72` (dế đêm) + `SFX-92` | `SFX-103` | `BGM-45` (mỏng) | `[NO-HUMOR ZONE]` |
| `SC55` | `T240–T243` | `ASC-55` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-75`, `SFX-107` | `BGM-45` (mỏng) | `[NO-HUMOR ZONE]` |
| `SC56` | `T244–T247` | `ASC-56` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-75` | `BGM-45` (mỏng) | `[NO-HUMOR ZONE]` |
| `SC57` | `T248–T251` | `ASC-57` | Vườn/đường làng | `SFX-112` (gió tre) + `SFX-99` (chim xa) | `SFX-103` | `BGM-45` (mỏng) | `[NO-HUMOR ZONE]` |
| `SC58` | `T252–T255` | `ASC-58` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-103`, `SFX-107` | `BGM-45` (mỏng) | `[NO-HUMOR ZONE]` |
| `SC59` | `T256–T260` | `ASC-59` | Chợ quê sáng | `SFX-47` + **`GAP-05` (chợ quê)** | — *(giữ bed/room tone nhẹ)* | `BGM-45` | `GAP-05` (chợ quê), `[NO-HUMOR ZONE]` |
| `SC60` | `T261–T264` | `ASC-60` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-103` | `BGM-45` | `[NO-HUMOR ZONE]` |
| `SC61` | `T265–T268` | `ASC-61` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-75`, `SFX-98` | `BGM-45` | `[NO-HUMOR ZONE]` |
| `SC62` | `T269–T272` | `ASC-62` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-103` | `BGM-45` | `[NO-HUMOR ZONE]` |
| `SC63` | `T273–T277` | `ASC-63` | Nhà/sân đêm | `SFX-72` (dế đêm) + `SFX-92` | `SFX-103`, `SFX-98` | `BGM-45` | `GAP-04` (điếu cày/than), `[NO-HUMOR ZONE]` |
| `SC64` | `T278–T282` | `ASC-64` | Nhà/sân đêm | `SFX-72` (dế đêm) + `SFX-92` | `SFX-103`, `SFX-98` | `BGM-45` | `GAP-04` (điếu cày/than), `[NO-HUMOR ZONE]` |
| `SC65` | `T283–T286` | `ASC-65` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-103` | `BGM-45` | `[NO-HUMOR ZONE]` |
| `SC66` | `T287–T290` | `ASC-66` | Lớp học làng sáng | `SFX-112` (gió lá) + `SFX-91` | `SFX-103` | `BGM-45` | `GAP-08` (gió tre đêm), `[NO-HUMOR ZONE]` |
| `SC67` | `T291–T295` | `ASC-67` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-75` | `BGM-45` | `[NO-HUMOR ZONE]` |
| `SC68` | `T296–T300` | `ASC-68` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-103`, `SFX-107` | `BGM-45` | `[NO-HUMOR ZONE]` |
| `SC69` | `T301–T305` | `ASC-69` | Vườn/đường làng | `SFX-112` (gió tre) + `SFX-99` (chim xa) | `SFX-103`, `SFX-107`, `SFX-104` | `BGM-45` (mỏng) | `[NO-HUMOR ZONE]` |
| `SC70` | `T306–T309` | `ASC-70` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-103`, `SFX-107`, `SFX-104` | `BGM-45` (mỏng) | `[NO-HUMOR ZONE]` |
| `SC71` | `T310–T313` | `ASC-71` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-103`, `SFX-107` | `BGM-45` (mỏng) | `[NO-HUMOR ZONE]` |
| `SC72` | `T314–T316` | `ASC-72` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-75`, `SFX-79` *(tạm)* | `BGM-45` | `[NO-HUMOR ZONE]` |
| `SC73` | `T317–T319` | `ASC-73` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-103`, `SFX-104` | `BGM-45` | `[NO-HUMOR ZONE]` |
| `SC74` | `T320–T323` | `ASC-74` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-103`, `SFX-75` | `BGM-45` | `[NO-HUMOR ZONE]` |
| `SC75` | `T324–T327` | `ASC-75` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | — *(giữ bed/room tone nhẹ)* | `BGM-45` (mỏng) | `[NO-HUMOR ZONE]` |
| `SC76` | `T328–T331` | `ASC-76` | Vườn/đường làng | `SFX-112` (gió tre) + `SFX-99` (chim xa) | `SFX-103`, `SFX-47` | `BGM-45` (mỏng) | `[NO-HUMOR ZONE]` |
| `SC77` | `T332–T336` | `ASC-77` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-103` | `BGM-45` (mỏng) | `[NO-HUMOR ZONE]` |
| `SC78` | `T337–T341` | `ASC-78` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | — *(giữ bed/room tone nhẹ)* | *(tắt nhạc — giữ room tone)* | `[NO-HUMOR ZONE]` |
| `SC79` | `T342–T345` | `ASC-79` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-103` | `BGM-45` | `[NO-HUMOR ZONE]` |
| `SC80` | `T346–T349` | `ASC-80` | Vườn/đường làng | `SFX-112` (gió tre) + `SFX-99` (chim xa) | `SFX-103` | `BGM-45` | `[NO-HUMOR ZONE]` |
| `SC81` | `T350–T353` | `ASC-81` | Nhà/sân đêm | `SFX-72` (dế đêm) + `SFX-92` | `SFX-103` | *(tắt nhạc — giữ room tone)* | `[NO-HUMOR ZONE]` |
| `SC82` | `T354–T357` | `ASC-82` | Nhà/sân đêm | `SFX-72` (dế đêm) + `SFX-92` | `SFX-103` | *(tắt nhạc — giữ room tone)* | `[NO-HUMOR ZONE]` |
| `SC83` | `T358–T361` | `ASC-83` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-103` | *(tắt nhạc — giữ room tone)* | `GAP-03` (gà gáy sớm), `[NO-HUMOR ZONE]` |
| `SC84` | `T362–T365` | `ASC-84` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-103` | *(tắt nhạc — giữ room tone)* | `[NO-HUMOR ZONE]` + room tone `−44 LUFS` |
| `SC85` | `T366–T369` | `ASC-85` | Nhà/sân tang lễ | `SFX-91` + **`GAP-06` (hậu sự)** | `SFX-107`, `SFX-104`, `SFX-79` *(tạm)* | `BGM-32` (lắng) | `GAP-06` (hương/nhang tĩnh), `[NO-HUMOR ZONE]` |
| `SC86` | `T370–T373` | `ASC-86` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | — *(giữ bed/room tone nhẹ)* | *(tắt nhạc — giữ room tone)* | `[NO-HUMOR ZONE]` |
| `SC87` | `T374–T378` | `ASC-87` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-75`, `SFX-104`, `SFX-98` | `BGM-32` (lắng) | `GAP-04` (điếu cày/than), `[NO-HUMOR ZONE]` |
| `SC88` | `T379–T382` | `ASC-88` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-75` | `BGM-32` (lắng) | `GAP-10` (nhạc quê mộc), `[NO-HUMOR ZONE]` |
| `SC89` | `T383–T386` | `ASC-89` | Vườn/đường làng | `SFX-112` (gió tre) + `SFX-99` (chim xa) | `SFX-103` | `BGM-32` (lắng) | `GAP-07` (cuốc/tưới rau), `[NO-HUMOR ZONE]` |
| `SC90` | `T387–T390` | `ASC-90` | Vườn/đường làng | `SFX-112` (gió tre) + `SFX-99` (chim xa) | `SFX-103`, `SFX-104` | `BGM-32` (lắng) | `GAP-11` (nắp hòm gỗ khép), `[NO-HUMOR ZONE]` |
| `SC91` | `T391–T394` | `ASC-91` | Lớp học làng sáng | `SFX-112` (gió lá) + `SFX-91` | `SFX-103` | `BGM-32` (lắng) | `[NO-HUMOR ZONE]` |
| `SC92` | `T395–T398` | `ASC-92` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-103` | `BGM-32` (lắng) | `[NO-HUMOR ZONE]` |
| `SC93` | `T399–T402` | `ASC-93` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | `SFX-75` | `BGM-32` (lắng) | `[NO-HUMOR ZONE]` |
| `SC94` | `T403–T406` | `ASC-94` | Sân/nhà lão (ngày) | `SFX-91` + `SFX-112` (rất nhẹ) | — *(giữ bed/room tone nhẹ)* | `BGM-32` (lắng) | `[NO-HUMOR ZONE]` |
| `EPILOGUE` | *(không lời)* | `A_END-01` | Sân vắng → hòm gỗ → đen | `SFX-112` + `SFX-25` | **`GAP-11`** (nắp hòm gỗ khép) | `BGM-32` hạ dần về lặng | `2 s` lặng tuyệt đối trước đóng màn |

## 3b. Generation Spec — Âm thanh làng quê Bắc Bộ `1940s` chưa có trong kho *(Chờ chủ dự án duyệt chi phí)*
| Mã gap | Cảnh dùng | Mô tả thiếu | Loại / Giây | Prompt mẫu (English, `eleven_text_to_sound_v3`) |
| :--- | :--- | :--- | :--- | :--- |
| `GAP-01` | `SC02, 07, 17–19, 22, 49–50` | Cậu Vàng sủa xa / rên nhỏ bị dắt đi | SFX `3–5 s` | `Single distant friendly Vietnamese yellow village dog bark in a quiet rural courtyard, soft natural outdoor echo, no aggressive growling` *(bản 2: `soft sad dog whimper trailing off into quiet distance`)* |
| `GAP-02` | `SC01` | Tiếng đập cổng tre dồn dập buổi sáng | SFX `2.5 s` | `Urgent knocking and rattling on an old weathered bamboo village gate in early morning northern Vietnam, wooden latch clatter, no voices` |
| `GAP-03` | `SC02, 20, 83` | Gà gáy sớm làng Bắc Bộ xa | AMB `6 s` | `Single distant rooster crow across misty northern Vietnamese rice village dawn, soft breeze through bamboo grove, calm rural atmosphere` |
| `GAP-04` | `SC16, 63–64, 87` | Tiếng rít điếu cày nhẹ & gẩy than hồng | SFX `3 s` | `Quiet rural northern Vietnamese bamboo water pipe gentle bubble draw once followed by soft charcoal ember crackle in clay shard, intimate room` |
| `GAP-05` | `SC08, 59` | Không khí chợ quê sáng sớm không rõ lời | AMB `15 s` loop | `1940s rural northern Vietnamese morning village market ambience, distant soft chatter with no intelligible words, woven baskets rustling, light breeze` |
| `GAP-06` | `SC23, 85` | Không khí giỗ / hậu sự thôn quê trầm tĩnh | AMB `15 s` loop | `Very quiet solemn 1940s northern Vietnamese wooden house interior, faint incense ember crackle, soft bamboo wind outside, restrained room tone, no chants` |
| `GAP-07` | `SC66, 89` | Tiếng cuốc đất & nước tưới luống rau | SFX `5 s` | `Soft hand hoe digging loamy garden soil slowly twice followed by gentle water pouring from wooden bucket onto leafy vegetables, peaceful rural morning` |
| `GAP-08` | `SC16, 88` | Tiếng gió tre đêm vắng (khác dế) | AMB `15 s` loop | `Gentle night breeze rustling thick bamboo leaves in a quiet northern Vietnamese village, subtle natural organic texture, seamless loop, no thunder` |
| `GAP-09` | `SC31–34` | Tiếng gõ chõng tre cọt kẹt nhẹ | SFX `2 s` | `Subtle creak of an old bamboo cot bed inside a quiet thatched rural house when someone shifts weight slowly, no voices` |
| `GAP-10` | `SC12, 88` | Nhạc nền quê hương mộc (đàn bầu/sáo trúc cực thưa) | BGM `60 s` | `Minimal restrained northern Vietnamese acoustic solo bamboo flute and sparse soft acoustic pluck over subtle warm drone, 60 bpm, nostalgic, humble, no drums, no vocals, instrumental only` |
| `GAP-11` | `SC90, EPILOGUE` | Nắp hòm gỗ cũ khép khẽ trong phòng tĩnh | SFX `2 s` | `Soft old weathered wooden chest lid closing gently with dull muted timber thud in a quiet rural house room, no metallic slam, no echo` |

## 4. Checklist 2 bài test nghe trước khi xuất final
- [ ] *Eyes-closed test:* nghe riêng các đoạn `SC01` (cổng), `SC08` (chợ), `SC16` (đêm), `SC50` (cổng khép), `SC84` (cửa mở), `SC89` (vườn) — nhận ra ngay không gian làng Bắc Bộ `1940s`.
- [ ] *Mute-picture test:* mọi nguồn âm nhìn thấy trong tranh đều có cue âm hoặc lý do `withhold`.
- [ ] Đo `LUFS` thật từng file và xuất bảng gain trước khi mix — **chưa** tính hoàn tất khi chưa có audio thật.
