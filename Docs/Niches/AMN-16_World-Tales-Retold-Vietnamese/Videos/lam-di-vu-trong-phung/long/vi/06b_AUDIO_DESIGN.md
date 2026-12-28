# 06b — Audio Design · *Làm Đĩ* (`AMN-16`, bản dài `16:9`)

> **Đồng bộ 1:1 với bản khóa `2026-12-27` (cập nhật hook `SC-01` `2026-12-28`, bỏ `4` câu meta cuối `SC-01`):** [05_SCRIPT.md](05_SCRIPT.md) (`21` cảnh + `Epilogue 60,0 s`, **`785` `T-ID`**, **`117` block `[HÌNH/ÂM]`**), [05b_VOICE_PRODUCTION.md](05b_VOICE_PRODUCTION.md) (`13` vai `K2`, `vibi.pro` · `eleven_v4`, `stability=0.50`, `NGƯỜI DẪN` `atempo=0.90`; `5` câu hook `SC-01` chờ gen lại), [06_COMIC_PAGE_DIRECTION.md](06_COMIC_PAGE_DIRECTION.md) (`166` `KF` + `10` `END`), và [06_VISUAL_STORYBOARD.md](06_VISUAL_STORYBOARD.md).
>
> *Thay thế hoàn toàn bản cũ `2026-12-23` (`64` cảnh, toàn bộ stock `pending`, và lệnh cấm sai tiếng mưa ở cảnh mưa / cấm nhạc đám cưới ở đám cưới).*

## 0. Khóa âm thanh điện ảnh (`2026-12-24/25`)

- **4 lớp & mục tiêu hiệu dụng đo thật (`LUFS`):**
  1. **Voice (lớp chính):** lấy median `LUFS` của **`NGƯỜI DẪN`** (`Ngoc Ngan`, `90%` tốc độ) làm mốc; chuẩn hóa toàn bộ `12` vai thoại về mốc (giữ `~50%` chênh lệch từng clip để giữ thì thầm/gắt). Đo và xuất bảng trước–sau khi mix.
  2. **Ambience bed (chạy xuyên cut):** **`−36…−40 LUFS`** hiệu dụng (mưa/đám đông/phố **`−34…−36 LUFS`**); J-cut vào trước hình **`1,0–1,5 s`**, L-cut đuôi **`1,0–1,5 s`**, fade **`~1,4 s`**. Cấm chỉ chạy establishing `2–4 s` rồi tắt. Vùng lặng giữ room tone **`−42…−46 LUFS`**; **im tuyệt đối chỉ ở Epilogue trước chữ cuối**.
  3. **Foley vật chứng / hành động:** đỉnh **`−28…−32 LUFS`** hiệu dụng. Phủ đủ mọi hành động cận/đổi nghĩa (cửa/then, mũ rơi, giấy/thư/báo, kéo vải, chén đũa, nhẫn, cân, guốc, đồng hồ, ô tô, vở/nhật ký).
  4. **Diegetic music & Score:** diegetic **`−32…−36 LUFS`** (muffled qua tường/rèm/cửa); score **sidechain-duck dưới thoại**, lùi thêm `2–3 dB` ở cảnh mưa/tiệc cưới. **Gain tính bằng đo thật:** `gain_db = LUFS mục tiêu − LUFS file đo thật` (lớp thấp hơn voice `> 40 dB` coi như mất tiếng).
- **Nguồn âm nhìn thấy phải nghe thấy (`AV Matrix`):** mưa trên hình = nghe mưa mái/cửa/phố ướt; đám cưới/phòng nhảy/phố đèn đỏ = nhạc diegetic + không khí đám đông/vách gỗ; ô tô/tàu/cửa/tách/nhẫn/kéo/vở = Foley thật hoặc ghi rõ `intentional silence` kèm lý do đạo diễn.
- **Vùng không đùa `[NO-HUMOR ZONE]`:** `SC-08` (từ `T144`), `SC-12`, `SC-14`, `SC-16`, `SC-18`, `SC-19` — cấm nhạc đùa/trào phúng, cấm sting rẻ.

## 1. Kho `BGM` / `SFX` thật đang dùng (đã kiểm `Docs/Resources/Audio/`)

- **BGM thật đã có sẵn (`8` bài):** `BGM-35`, `BGM-36`, `BGM-37`, `BGM-38`, `BGM-39`, `BGM-43`, `BGM-44`, `BGM-45`. *(Khóa `2026-12-24` — đồng bộ `2026-12-29`: `Epilogue` dùng **`BGM-39` `60,03 s`**, giây `50,0 s` chuyển sang thẻ đen; `BGM-38` `45,02 s` giữ làm dự phòng cũ.)*
- **SFX/AMB thật đã có sẵn (`43` file):** `SFX-100`, `SFX-101`, `SFX-102`, `SFX-103`, `SFX-104`, `SFX-105`, `SFX-106`, `SFX-107`, `SFX-108`, `SFX-110`, `SFX-111`, `SFX-112`, `SFX-28`, `SFX-29`, `SFX-32`, `SFX-52`, `SFX-69`, `SFX-70`, `SFX-71`, `SFX-72`, `SFX-73`, `SFX-74`, `SFX-75`, `SFX-76`, `SFX-79`, `SFX-80`, `SFX-81`, `SFX-82`, `SFX-83`, `SFX-84`, `SFX-85`, `SFX-86`, `SFX-87`, `SFX-88`, `SFX-90`, `SFX-91`, `SFX-92`, `SFX-93`, `SFX-95`, `SFX-96`, `SFX-97`, `SFX-98`, `SFX-99`.

## 2. AV Matrix & Cue Map theo từng cảnh (`21` cảnh + `Epilogue`)

| Cảnh | Dải `T-ID` | Mã cue `06b` | Không gian / Thời tiết | Ambience bed (xuyên cut) | Foley vật chứng | Diegetic music | Score (`BGM-nn`) | Vùng lặng / Withhold | Giọng & J/L-cut |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `SC-01` | `T001–T012` | `ASC-01-01..12` | Phòng đèn đỏ đêm (mưa nhẹ ngoài hiên) ↔ nhà người kể tối (`1h` trước) | `SFX-96` (jazz đèn đỏ muffled), `SFX-92` (room tone đêm), `SFX-91` (nhà tối), `SFX-69` (phố đêm), `SFX-87` (giọt hiên) | `SFX-103` (cửa mở/then), `SFX-74` (mũ phớt rơi), `SFX-75` (chén đũa/ghế/rượu), `SFX-80` (nhật ký lật trang), `SFX-102` (guốc hành lang) | `SFX-96` (hát/đàn phòng bên qua vách, `−34…−36 LUFS`) | `BGM-35` (mở siêu nhỏ `−19 dB` dưới VO, rút về `0` ở màn đen tựa `LÀM ĐĨ`) | Giữ im sau tiếng mũ rơi & trước câu `T001` (vẫn giữ room tone `−44 LUFS`) | NGƯỜI DẪN `90%` (`stability=0.50`), QUÝ/HUYỀN `100%` · *J-cut chén đũa `1,2 s` từ màn đen tựa về nhà người kể; bridge `SC-01 → SC-02` (`T012 → T012.902`): J-cut trống trường `SFX-70` + ve/sân trường `SFX-95` (`1,0–1,5 s` trước cut) **chồng lấp** nghỉ `1,40 s` của `T012` và Foley lật trang — không cộng dồn `1,40 s + 4 s + 4 s`* |
| `SC-02` | `T012.902–T025.02` | `ASC-02-01..10` | Sân trường sáng nắng ↔ lớp học ↔ phòng khách nhà ông phán chiều | `SFX-95` (sân trường sáng), `SFX-112` (gió lá bàng), `SFX-91` (room tone nhà gỗ ngày) | `SFX-70` (chuông trường), `SFX-102` (guốc học trò), `SFX-28` (lật vở/giấy), `SFX-29` (bút viết), `SFX-32` (đồng hồ quả lắc), `SFX-71` (kéo cắt chỉ tách), `SFX-103` (cửa buồng khép) | `intentional silence` (không nhạc trong lớp/nhà ông phán) | `BGM-36` (nhẹ `−20 dB` dưới VO chỉ ở sân trường `KF01–04`; cắt khi vào nhà ông phán) | Khoảng lặng mũi kim khựng `KF08` & gấp áo `KF09`: chỉ còn `SFX-32` đồng hồ + room tone `−44 LUFS` | HUYỀN học trò trong trẻo, MẸ HUYỀN cam chịu · *J-cut `SFX-95`/`SFX-70` từ `SC-01`; L-cut đồng hồ `SFX-32` `1,2 s` sang `SC-03`* |
| `SC-03` | `T025.902–T035.03` | `ASC-03-01..08` | Phòng khách nhà ông phán chiều · montage phố 1930 · khung điện thoại ẩn dụ | `SFX-91` (room tone nhà ngày), `SFX-93` (phố Hà Nội 1930 & tàu điện xa) | `SFX-28` (báo giấy), `SFX-102` (guốc gạch), `SFX-32` (đồng hồ quả lắc), `SFX-73` (xì xào sau cổng) | `intentional silence` (không nhạc hội trong nhà cha) | `BGM-37` (chỉ ở đoạn mỉa quần thâm vs tân thời `KF05–07`, `−20 dB` dưới VO) | Đứt giọng quát `T031`: tắt nền nhẹ để giữ câu ngắn rơi xuống khoảng lặng đồng hồ | CHA HUYỀN (`Dzung's Voice`) gằn lạnh, không gào vỡ mic · *L-cut tiếng xì xào mờ `SFX-73` chuyển vào montage `SC-03.01`* |
| `SC-03.01` | `T035.902–T042` | `ASC-03_01-01..06` | Phố Hàng Gai chuyển mùa · nhà ông phán đêm mưa 3h sáng · sáng rước bà Hai | `SFX-93` (phố Hàng Gai), `SFX-108` (tiệm may máy đạp chân), `SFX-88`/`SFX-87` (mưa đêm hiên/phố ướt), `SFX-91` (nhà ngày) | `SFX-105` (kéo cắt vải), `SFX-32` (đồng hồ 3h), `SFX-103` (then cổng khuya), `SFX-75` (chén cơm nguội), `SFX-111` (quạt gấp bà Hai) | `intentional silence` (không nhạc đàn ca ồn, chỉ xa mờ theo phố nếu có) | `BGM-37` (chỉ đoạn mỉa `T036–T037`, cắt hoàn toàn khi sang `T041` mẹ về quê) | Cảnh mẹ rời cổng `KF05`: chỉ còn room tone/chim sân nhỏ, giữ lặng sau tiếng then cài | NGƯỜI DẪN hạ giọng lạnh khi mẹ rút về quê · *Cross `SFX-93` qua montage chuyển mùa; J-cut tiếng cổng mở sang `SC-04`* |
| `SC-04` | `T042.902–T054` | `ASC-04-01..06` | Cổng/hành lang nhà ông phán · phòng học đèn dầu đêm · bàn gương trưa | `SFX-91` (nhà trưa/chiều), `SFX-92` (phòng học đêm), `SFX-93` (phố ngoài cổng) | `SFX-103` (cửa/then), `SFX-28` (sách cũ/giấy thư), `SFX-29` (bút viết), `SFX-32` (đồng hồ), `SFX-104` (mở phong bì thư) | `intentional silence` | `BGM-36` cực nhỏ ở `KF01–02` rồi rút sạch trước cảnh lá thư | Trưa vắng mở thư `KF05–06`: chỉ tiếng giấy rung nhẹ + room tone `−44 LUFS` | NGƯỜI DẪN giữ nhịp tò mò tỉnh bơ ở đoạn hồ sơ thủ phạm · *L-cut tiếng bước chân dừng ngoài cửa `SFX-102` sang `SC-05`* |
| `SC-05` | `T054.902–T084` | `ASC-05-01..07` | Phòng học trưa vắng nắng nghiêng · hành lang tránh mặt nhiều ngày | `SFX-91` (room tone trưa vắng), `SFX-112` (gió ngoài sân nhẹ) | `SFX-102` (bước chân rón rén), `SFX-28` (lá thư/sách toán pháp), `SFX-76` (ghế dịch khẽ), `SFX-32` (đồng hồ) | `intentional silence` | `BGM-45` (motif nhật ký piano/cello thưa chỉ sau `T083`, `−22 dB`; **không** dâng strings khi Lưu khóc!) | Trong `T075–T083`: giữ sạch không nhạc, để tiếng khóc thật của Lưu và khoảng lặng trưa gánh | LƯU run nghẹn chân thật; NGƯỜI DẪN giữ phẳng không mỉa đoạn `T075–T083` · *Cross room tone `SFX-91` nối montage nhiều ngày tránh mặt sang `SC-06`* |
| `SC-06` | `T084.902–T112.01` | `ASC-06-01..09` | Nhà ông phán · phòng trọ khiêu vũ chiều · gác chiều · hành lang đêm 3h | `SFX-91` (nhà/gác), `SFX-97` (không khí phòng trọ tiệc nhỏ), `SFX-110` (hành lang gỗ đêm kẽo kẹt), `SFX-72` (dế sân đêm) | `SFX-76` (ghế dịch), `SFX-102` (guốc/dép dừa), `SFX-28` (tập ảnh rơi), `SFX-32` (đồng hồ 3h), `SFX-103` (cửa sổ mở) | `BGM-44` (đĩa kèn valse/parlor muffled ở `KF02–05`, `−32…−36 LUFS`, duck dưới thoại) | `BGM-37` chỉ trước phòng nhảy; rút sạch từ `T105.01` sang vùng kín đáo | Đoạn `T105.07–10` và vách phòng cha: **withhold** mọi tiếng gợi dục, chỉ room tone + đồng hồ `SFX-32` | NGÂN lanh vô tư; GIÁO SƯ trơn tru; NGƯỜI DẪN bảo vệ kín đáo · *L-cut tiếng dế `SFX-72` & bước chân xuống thang sang `SC-07`* |
| `SC-07` | `T112.902–T132.02` | `ASC-07-01..05` | Phòng học đêm trăng → gác sáng hôm sau | `SFX-72` (dế sân đêm trăng), `SFX-92` (room tone đêm), `SFX-91` (sáng sớm nhà gỗ) | `SFX-102` (dép dừng ngoài ngưỡng), `SFX-76` (ghế mây dịch), `SFX-28` (sách đặt/khép), `SFX-103` (cửa khép nhẹ) | `intentional silence` | `BGM-45` (motif piano rất thưa, rút về `0` khi cửa khép `KF04`) | Vượt ranh giới `KF04`: **withhold** hoàn toàn bằng cửa gỗ khép + dế đêm xa dần (`−44 LUFS`) | HUYỀN/LƯU đối đáp thẳng chậm; không sến, không gợi dục · *J-cut chim sáng `SFX-99` nhẹ `1,2 s` sang sáng hôm sau `KF05` rồi `SC-08`* |
| `SC-08` | `T132.03–T153.03` | `ASC-08-01..14` | Phòng học sáng · bữa cơm tối · đêm Lưu · sáng tin dữ · đo áo cưới gấm **`[NO-HUMOR ZONE]` từ `T144`** | `SFX-91` (nhà ngày/bữa cơm), `SFX-86` (mưa mái ngói đêm Lưu), `SFX-92` (room tone lạnh từ `T144`), `SFX-93` (phố xa) | `SFX-104` (thư Nam Kỳ), `SFX-75` (chén đũa/trà nảy), `SFX-111` (quạt bà Hai), `SFX-103` (then cửa), `SFX-105` (kéo thợ may cắt gấm), `SFX-102` (guốc mẹ dừng), `SFX-106` (còi ô tô Kim) | `intentional silence` | `BGM-37` chỉ tới hết `T137.04` (mỉa chọn rể); **TẮT HẲN từ `T144`**, chỉ `BGM-45` cực mỏng một nốt trầm tại `KF12` | `T147–T153.03`: giữ room tone lạnh `−44 LUFS`, tuyệt đối không tiếng bi kịch rẻ hay trống tim | CHA/MẸ nghiêm; từ `T144` đọc thẳng phẳng lạnh · *L-cut tiếng ô tô Kim `SFX-106` sang xe hoa `SC-09`* |
| `SC-09` | `T153.902–T181.03` | `ASC-09-01..06` | Xe hoa & tiệc cưới nhà Kim · đêm tân hôn trước gương · sáng dọn ly | `SFX-90` (tiệc cưới/ly tách/khách), `SFX-92` (phòng ngủ đêm), `SFX-91` (nhà sáng) | `SFX-106` (ô tô đỗ), `SFX-101` (trang sức/nhẫn đặt xuống bàn), `SFX-76` (ghế trang điểm), `SFX-32` (đồng hồ phòng khách) | `BGM-43` (nhạc cưới diegetic Hà Nội 1930, `−32…−36 LUFS`, duck `~4,5 dB` dưới thoại; **bắt buộc audible** theo khóa `2026-12-24`!) | `BGM-43` lùi dần sau cửa khi vào phòng tân hôn; **không** score buồn ở đêm tân hôn | Sau câu tự hào của Kim (`KF03`) và đêm quay lưng (`KF05`): chỉ room tone `−44 LUFS` + đồng hồ | KIM tự mãn khoe vợ; HUYỀN trống rỗng phẳng · *J-cut còi ô tô `SFX-106` `1,2 s` từ `KF06` sang trường đua `SC-10`* |
| `SC-10` | `T180.902–T211.02` | `ASC-10-01..12` | Trường đua nắng gắt · ô tô phố Hà Nội · phòng khách/ăn/ngủ nhà Kim | `SFX-93` (phố Hà Nội), `SFX-97` (khách parlor/tiệc nối tiệc), `SFX-91` (nhà ngày), `SFX-92` (phòng ngủ đêm) | `SFX-106` (ô tô cổ), `SFX-75` (tách chè sen/chén đũa), `SFX-76` (ghế kéo), `SFX-103` (cửa tủ/phòng), `SFX-32` (đồng hồ 12 tiếng) | `BGM-44` (parlor/khiêu vũ muffled `−34 LUFS` ở montage `KF09`) | `BGM-37` (châm biếm nhẹ ở đoạn đầu `T182.01`, rút sạch khi căng thẳng tủ gương & bắt tay) | Phòng ngủ đêm `KF04`: room tone `−44 LUFS` + đồng hồ; cái bắt tay `KF10`: giữ lặng không sting | TÂN lịch thiệp trơn tru; KIM cười to vô tâm · *J-cut tiếng động cơ `SFX-106` `1,5 s` từ `KF12` sang đường Lạng Sơn `SC-11`* |
| `SC-11` | `T211.902–T220.03.901` | `ASC-11-01..10` | Đường núi Lạng Sơn · đồi cỏ Tam Thanh · xe đêm cây gạo · sáng về cổng | `SFX-106` (ô tô đường trường), `SFX-72` (dế đồng đêm), `SFX-99` (bình minh sáng), *(thiếu gió núi/suối rừng — xem `§3b`)* | `SFX-103` (cửa xe/then cổng), `SFX-75` (ly rượu picnic — dùng tạm rất nhẹ) | `intentional silence` | `BGM-45` rất nhẹ ở đoạn đầu/đường về sáng; **rút sạch** trong xe đêm `KF06–KF08` | Cảnh trong xe đêm dưới cây gạo: **withhold** hoàn toàn, chỉ dế đồng `SFX-72` + gió (`−42 LUFS`), cấm rên thở | HUYỀN/TÂN kìm nhẹ, không sến · *J-cut động cơ `SFX-106` vào cảnh; L-cut then cổng `SFX-103` sang phòng khách lạnh `SC-12`* |
| `SC-12` | `T222.01.901–T241.06.03` | `ASC-12-01..08` | Phòng khách nhà Kim chiều vắng · phòng ngủ viết giấy thú tội **`[NO-HUMOR ZONE]`** | `SFX-91` (room tone nhà vắng chiều), `SFX-92` (room tone phòng ngủ nặng lạnh) | `SFX-75` (tách trà đặt xuống), `SFX-32` (đồng hồ tích tắc), `SFX-29` (bút chì viết giấy), `SFX-104` (đẩy/gấp giấy thú tội), `SFX-76` (ghế dịch), `SFX-103` (cửa phòng đóng) | `intentional silence` | `BGM-45` tắt hoàn toàn từ `T222.01.901` — cả cảnh không score để giữ lạnh buốt | Khoảng lặng sau cái tát (`KF03` withhold) và 10 ngày trùm chăn: chỉ room tone `−44 LUFS` | KIM lạnh sắc gắt dần (không vỡ mic); HUYỀN tái mà rõ chữ · *L-cut tiếng bước chân Kim xa dần sang xó bếp `SC-13`* |
| `SC-13` | `T242–T247.05.03` | `ASC-13-01..12` | Xó bếp nhà Kim · biệt thự Tân xế chiều · xó bếp xé báo · ga tàu vào Nam | `SFX-98` (bếp xưa đêm), `SFX-91` (phòng khách Tân), `SFX-100` (ga tàu hơi nước 1930s), `SFX-93` (phố ngoài xa) | `SFX-79` (chổi tre/nước bếp), `SFX-75` (bát cơm), `SFX-103` (cửa đập/cổng sắt), `SFX-101` (hai nhẫn đặt/ném xuống gạch), `SFX-28` (mở & xé báo/giấy nhận thực), `SFX-104` (lá thư để lại) | *(thiếu violon ẻo lả biệt thự Tân `KF04` — xem `§3b`; tạm `intentional silence` thay nhạc sai chất!)* | `BGM-45` rất nhẹ chỉ lúc tàu rời ga `KF11–12` (`−22 dB` dưới VO) | Khoảnh khắc ném nhẫn `KF07` và đứng giữa ga không ai tiễn: lặng tiếng sau hành động sắc | TÂN lịch thiệp lạnh nhạt; HUYỀN cứng cỏi không khóc lóc · *J/L-cut tiếng ga tàu `SFX-100` kéo sang mưa Sài Gòn `SC-14`* |
| `SC-14` | `T248–T252.09` | `ASC-14-01..09` | Sài Gòn mưa · Angkor/Nam Vang · phòng khách sạn rẻ **`[NO-HUMOR ZONE]`** | `SFX-88` (mưa phố đá ướt), `SFX-86` (mưa mái tôn), `SFX-93` (phố đông/tàu điện tạm), `SFX-92` (phòng trọ đêm) | `SFX-107` (đếm xu ít dần/túi rỗng), `SFX-103` (cửa khách sạn khép), `SFX-28` (giấy lịch) | `intentional silence` | **Không score** toàn cảnh (hoặc `BGM-45` siêu mảnh ở `T252.09`); giữ mưa thật gánh lạnh | Đêm đầu tiên `KF06` & lần thứ ba `KF09`: chỉ mưa rào + room tone `−42 LUFS`, **withhold** tuyệt đối bên trong phòng | NGƯỜI DẪN đều lạnh như nhật ký đếm ngày, không thương hại sến · *L-cut mưa ngớt dần + J-cut ga tàu `SFX-100` sang `SC-15`* |
| `SC-15` | `T260–T260.34` | `ASC-15-01..09` | Tàu về Bắc · phố Hà Nội chiều · ký ức 2 cửa cũ · cửa bà ấm áo đen · phòng đèn dầu | `SFX-100` (ga tàu), `SFX-93` (Hà Nội chiều đông), `SFX-96` (phố đèn đỏ muffled khi tới `KF07`), `SFX-92` (phòng đèn dầu `KF08`) | `SFX-103` (cửa đóng ở ký ức & bà ấm mở cửa), `SFX-102` (bước chân chậm), `SFX-32` (đồng hồ ký ức) | `SFX-96` (chỉ từ `KF07` khi rẽ sang phố đèn đỏ, `−34 LUFS`) | `BGM-45` rất nhẹ hồi tưởng 2 cửa cũ (`KF04–05`), rút trước khi về phòng đèn dầu | Đứng ngã ba chiều tối `KF06`: hạ phố xuống để nghe rõ nỗi do dự | NGƯỜI DẪN điềm tĩnh chốt sắc câu 'đời không ký giấy công bằng' · *Cross `SFX-92`/`SFX-96` mượt từ `KF08` vào `SC-16`* |
| `SC-16` | `T300.901–T306.05` | `ASC-16-01..05` | Phòng đèn đỏ Hà Nội đêm khuya (nối lại `SC-01`) **`[NO-HUMOR ZONE]`** | `SFX-92` (room tone đêm), `SFX-96` (jazz xa rất mỏng `−38 LUFS` qua vách), `SFX-69` (phố đêm xa) | `SFX-80` (quyển vở đặt xuống/khép), `SFX-75` (rót nước/chai bia) | `SFX-96` rất xa, gần như tan | **Không score** — để quyển vở và im lặng nói thay | `T302.01` & `T306.05`: giữ room tone `−44 LUFS`, 0 nhạc | HUYỀN mệt nhẹ nhõm; QUÝ hẫng; NGƯỜI DẪN trang trọng · *Cross liên mạch room tone `SFX-92` sang `SC-17`* |
| `SC-17` | `T320–T327.01` | `ASC-17-01..04` | Phòng đèn đỏ đêm khuya | `SFX-92` (room tone đêm), `SFX-96` rất xa (`−40 LUFS`) | `SFX-28` (trang vở lật), `SFX-32` (đồng hồ xa) | `SFX-96` xa dần | **Không score** | `T327.01` im lặng Quý: chỉ room tone + 1 nhịp đồng hồ `SFX-32` | HUYỀN dứt khoát phẳng; NGƯỜI DẪN lắng · *Cross `SFX-92` sang mưa phùn 4h sáng `SC-18`* |
| `SC-18` | `T332.901–T335.02` | `ASC-18-01..04` | Phòng đèn đỏ 4h sáng mưa phùn gió bấc (Huyền vắng mặt) **`[NO-HUMOR ZONE]`** | `SFX-87` (mưa phùn hiên/cửa sổ), `SFX-92` (room tone lạnh), `SFX-69` (phố đêm tàn) | `SFX-102` (bước chân xuống thang), `SFX-75` (chén nước), `SFX-74` (nhặt mũ phớt — bản phủi bụi dùng nhẹ) | `intentional silence` | **Không score** — bookend chiếc mũ cần sự lạnh trần trụi | Sau câu cuối của Quý (`T334`) và lúc đội mũ (`KF04`): chỉ mưa phùn + `−44 LUFS` | QUÝ khô khan buông tay; NGƯỜI DẪN thất vọng phẳng · *Cross `SFX-92` + `SFX-87` sang `SC-19`* |
| `SC-19` | `T340–T343.15.901` | `ASC-19-01..05` | Phòng đèn đỏ đèn dầu thấp → KS Sài Gòn / bóng trời rộng → Hà Nội **`[NO-HUMOR ZONE]`** | `SFX-92` (room tone đêm khuya), chuyển nhẹ sang `SFX-52` (gió trời mở sạch khi hiện bóng phụ nữ) | `SFX-80` (trang vở khép), `SFX-103` (cửa mở nhẹ cuối cảnh) | `intentional silence` | `BGM-45` trầm tiết chế **chỉ ở `T343.10–T343.15` (`CHỦ KÊNH`)** (`−21 dB` dưới VO), rút sạch khi về phòng Hà Nội | Chuyển sang `SC-20`: tắt nền đêm để không khí bình minh bước vào sạch sẽ | `CHỦ KÊNH` ấm gần chân thành, tách hẳn chất 1930 · *J-cut chim bình minh `SFX-99` nhẹ `1,2 s` sang `SC-20`* |
| `SC-20` | `T346–T348.02` | `ASC-20-01..05` | Bình minh Hà Nội ngoài cửa sổ nhà đèn đỏ tắt đèn | `SFX-99` (chim bình minh yên tĩnh), `SFX-93` (phố sớm/xe kéo xa nhẹ) | `SFX-103` (cửa sổ mở khẽ), `SFX-80` (trang vở khép cuối) | `intentional silence` | `BGM-45` rất nhẹ tan dần trước `T348.02` → **crossfade `0,8 s` sang `BGM-39`** (Epilogue `0,0 s`) | Không nhạc to ở câu hỏi cuối `T347–T348.01`; nhường khoảng mở cho người xem | NGƯỜI DẪN trung tính ấm, rõ `Vũ Trọng Phụng / báo Sông Hương / Mai Lĩnh 1939` · *Crossfade `0,8 s` `T348.02` → `Epilogue 0,0 s` (`BGM-39` felt-piano arpeggio quay ngược ký ức)* |
| **`EPILOGUE`** | *(không lời)* | `A_END-01..10` | 5 chặng ngược thời gian (`60,0 s`) | Theo `SFX-80..85` (`−8..−12 dB` dưới nhạc) | `SFX-80` (nhật ký), `SFX-82` (sổ nợ), `SFX-101` (nhẫn tùy chọn) | `SFX-81`/`SFX-83`/`SFX-84`/`SFX-85` | **`BGM-39`** (`60,03 s`, giây `50,0 s` chuyển thẻ đen, `50–60 s` thả nốt treo vào lặng) | **`50,0–60,0s`: nốt treo rơi vào lặng (`1 s` lặng đầu thẻ)** | Không lời thoại (`0` giọng) · `crossfade 0,8 s` từ `SC-20` |

## 3. Cue Map chi tiết cho Đoạn kết (`Epilogue`, `60,0 s` — khớp `BGM-39`)

| Cue | Mốc | Shot | Nguồn thật | Đặt mức / Chuyển | Mô tả nghe |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `A_END-01` | `0,0–8,0s` | `END-01` | `BGM-39` | `crossfade 0,8s` từ `SC-20` | Hiện tại: `0–15 s` felt-piano arpeggio quay ngược ký ức; room tone phòng yên nhỏ |
| `A_END-02` | `8,0–10,0s` | `END-02` | `SFX-80` | `−8..−12 dB` dưới `BGM-39` | Tay đóng cuốn nhật ký, giấy cũ sột soạt |
| `A_END-03` | `10,0–18,0s` | `END-03` | `BGM-39` + `SFX-81` | `SFX-81` `−8..−12 dB` dưới nhạc | Phố đèn đỏ: `15 s` cello pulse nhập nhịp bồn chồn; phố đêm, guốc gỗ, nhạc phòng rèm chặn |
| `A_END-04` | `18,0–20,0s` | `END-04` | `SFX-82` | `−8..−12 dB` dưới `BGM-39` | Ngòi bút cào giấy sổ nợ, trang giấy nặng lật |
| `A_END-05` | `20,0–28,0s` | `END-05` | `BGM-39` + `SFX-83` | `SFX-83` `−8..−12 dB` dưới nhạc | Lấy chồng: cello pulse dày lên; nến/voan, tiệc xa, không pháo |
| `A_END-06` | `28,0–30,0s` | `END-06` | `SFX-101` *(tùy chọn)* | Nhỏ dưới nhạc | Gần như im lặng, chạm kim loại khẽ khi nhẫn chạm bàn |
| `A_END-07` | `30,0–37,0s` | `END-07` | `BGM-39` + `SFX-84` | `SFX-84` `−8..−12 dB` dưới nhạc | Tân thời: `30–47 s` violin/viola dâng tiếc nuối; quán cà phê xa, tách thìa, tàu điện xa |
| `A_END-08` | `37,0–38,5s` | `END-08` | `BGM-39` | Không SFX ghế riêng | Im lặng dưới nhạc |
| `A_END-09` | `38,5–48,5s` | `END-09` | `BGM-39` + `SFX-85` | `SFX-85` `−8..−12 dB` dưới nhạc | Áo trắng: đỉnh `47 s` rồi thả dịu xuống nốt treo + chuông trường xa, gió lá sân trường |
| `A_END-10` | `48,5–60,0s` | `END-10` | `BGM-39` tail → silence | Điểm chuyển **`50,0 s`** | Fade đen `1,5s` (`48,5–50,0s`), `50–60 s` thả nốt treo rơi vào lặng (`1 s` lặng đầu thẻ trước chữ) |

## 3b. Danh sách asset còn thiếu (cần tạo mới nếu muốn đủ Foley chi tiết — *chưa tự nhận có sẵn*)

| Mã gap | Cảnh | Mô tả thiếu | Loại / Giây | Prompt mẫu (ElevenLabs, copy-paste) |
| :--- | :--- | :--- | :--- | :--- |
| `GAP-01` | `SC-11` | Gió núi đồi cỏ Tam Thanh & suối xa | SFX/AMB loop `15 s` | `Morning wind across grassy hills in northern Vietnam 1930s, subtle mountain stream far away, birds distant, no voices, no music` |
| `GAP-02` | `SC-13` | Tiếng violon ẻo lả biệt thự Tân | Diegetic Music `20 s` | `Muffled solitary 1930s vintage salon violin playing a languid detached melody inside a marble villa, slightly aloof and self-absorbed, no drums, no vocals` |
| `GAP-03` | `SC-09` | Pháo cưới xa ngoài cổng xe hoa | SFX one-shot `5 s` | `Distant 1930s Vietnamese wedding firecrackers echoing faintly from a courtyard behind wooden doors, muffled, restrained, no modern loud booms, no voices` |
| `GAP-04` | `SC-13, SC-15` | Bánh sắt tàu hơi nước *đang chạy* trên ray (khác `SFX-100` ga tàu) | AMB loop `15 s` | `Interior 1930s vintage wooden train carriage moving steadily on iron rails across open countryside, rhythmic clackety-clack, distant steam whistle once, soft wind, no voices` |
| `GAP-05` | `SC-03 (`KF07`)` | Thông báo điện thoại ẩn dụ hiện đại | SFX one-shot `2 s` | `Subtle soft muted smartphone notification pings in quiet modern room, clean minimal, no harsh ringtone, no music` |
| `GAP-06` | `SC-16` | Hơi thuốc lào & nước rót chén nhỏ | SFX one-shot `3 s` | `Soft quiet bamboo water pipe gentle bubble draw once, water pouring slowly into a small porcelain cup, intimate quiet room, no voices` |
| `GAP-07` | `SC-13 (`KF07`)` | Xé giấy báo sắc dứt khoát (bổ sung `SFX-28`) | SFX one-shot `2 s` | `Crisp vintage newspaper pages being torn sharply in half twice in a quiet dim room, no voices` |
| `GAP-08` | `SC-11 (`KF01/04`)` | Ô tô cổ dừng/khởi động trên đường sỏi núi | SFX one-shot `5 s` | `1930s vintage car engine starting softly and tires rolling gently on gravel road, restrained, no modern highway noise, no voices` |

## 4. Handoff âm thanh từ `117` block `[HÌNH/ÂM]` của `05_SCRIPT.md` ↔ `166` `KF`

| Mã cue | `KF` (`06`) | Neo `T-ID` | Giữ | Ghi chú âm gốc / Bổ sung |
| :--- | :--- | :--- | :--- | :--- |
| `ASC-01-01` | `SC-01-KF01` | `OPEN` | 4 s | AMB: room tone ngôi nhà ở phố đèn đỏ, tiếng hát xa qua vách, phố đêm ngoài cửa · FOLEY: cửa mở, mũ rơi chạm gạch, nhật ký đặt xuống bàn |
| `ASC-01-02` | `SC-01-KF02` | `T004.01` | 3 s | Theo `06b_AUDIO_DESIGN.md` |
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
| `ASC-03-07` | `SC-03-KF07` | `T034.10` | 3 s | AMB: room tone hiện đại rất nhẹ · FOLEY: thông báo điện thoại, ngón tay lướt màn hình |
| `ASC-03-08` | `SC-03-KF08` | `T035.03` | 5 s | AMB: room tone nhà buổi chiều chuyển sang sân nhà, phố xa · FOLEY: guốc bước trên gạch, cổng mở, tiếng xì xào xa dần |
| `ASC-03_01-01` | `SC-03_01-KF01` | `OPEN` | 8 s | AMB: phố Hà Nội chuyển mùa, xe kéo, chuông tàu điện, đàn ca xa, chợ phiên rì rào · FOLEY: kéo cắt vải, máy ảnh chụp, phim rửa trong nước, giày cao gót trên vỉa hè, tiếng cười bạn |
| `ASC-03_01-02` | `SC-03_01-KF02` | `T036.01` | 4 s | AMB: phố chiều, tiếng xì xào xa dần · FOLEY: giày cao gót gõ đều, cổng khép sau lưng |
| `ASC-03_01-03` | `SC-03_01-KF03` | `T037` | 8 s | AMB: đêm khuya, xe kéo xa, đồng hồ quả lắc, mưa rả rích ngoài hiên · FOLEY: then cổng mở khuya, bước chân loạng choạng, chén cơm nguội chạm đũa, mẹ khóc nấc rất khẽ |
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
| `ASC-09-01` | `SC-09-KF01` | `OPEN` | 6 s | AMB: tiệc cưới, pháo xa, khách nâng ly, ô tô đỗ trước nhà · FOLEY: pháo nổ, ly rượu chạm nhau, ghế tiệc dịch · NHẠC DIEGETIC: nhạc cưới trong tiệc, duck dưới thoại |
| `ASC-09-02` | `SC-09-KF02` | `T161.01` | 6 s | AMB: room tone phòng ngủ nhà Kim, tiệc cưới xa dần ngoài phố, đồng hồ phòng khách vọng vào · FOLEY: trang sức đặt lên bàn từng món |
| `ASC-09-03` | `SC-09-KF03` | `T176` | 5 s | AMB: room tone, đồng hồ xa gõ một tiếng · FOLEY: ghế trang điểm dịch khẽ · LẶNG: giữ room tone sau câu của Kim |
| `ASC-09-04` | `SC-09-KF04` | `T177.06` | 5 s | AMB: room tone phòng ngủ, tiếng thở Kim nặng mùi rượu · FOLEY: vải vét cọ áo gấm, ghế trang điểm kêu khẽ |
| `ASC-09-05` | `SC-09-KF05` | `T179.05` | 6 s | AMB: room tone phòng ngủ, tiếng ngáy Kim, xe kéo xa ngoài phố · FOLEY: nệm giường lún xuống, vải áo sột soạt · LẶNG: không nhạc |
| `ASC-09-06` | `SC-09-KF06` | `T181.03` | 5 s | AMB: nhà Kim buổi sáng, phố Hà Nội, người hầu đi lại · FOLEY: ly chạm nhau khi dọn, gương đặt xuống, còi ô tô xa · J/L-CUT: còi ô tô kéo sang trường đua cảnh 10 |
| `ASC-10-01` | `SC-10-KF01` | `OPEN` | 6 s | AMB: trường đua, đám đông reo hò, ngựa chạy xa, phố ngoài cổng · FOLEY: vé cá ngựa xé, ly rượu chạm nhau, động cơ ô tô nổ máy |
| `ASC-10-02` | `SC-10-KF02` | `T184` | 5 s | AMB: đám đông trường đua reo khi ngựa về đích · FOLEY: vỗ tay, vé cá ngựa vẫy trong gió, ly rượu nâng lên |
| `ASC-10-03` | `SC-10-KF03` | `T185.02` | 6 s | AMB: động cơ ô tô, còi xe, tàu điện leng keng chuyển room tone nhà Kim · FOLEY: bánh xe rít, vải áo dài bay, tách chè chạm đĩa |
| `ASC-10-04` | `SC-10-KF04` | `T189.02` | 3–5 s* | AMB: room tone phòng ngủ, đồng hồ gõ mười hai tiếng xa, phố đêm · FOLEY: tiếng ngáy Kim, chăn kéo lên, chăn sột soạt · LẶNG: giữ room tone sau tiếng đồng hồ |
| `ASC-10-05` | `SC-10-KF05` | `T191.02` | 3–5 s* | AMB: nhà Kim buổi sáng, chim ngoài sân, ô tô Tân nổ máy xa ngoài cổng · FOLEY: cửa tủ gương mở khẽ, vải áo dài rút khỏi móc, bước chân Tân dừng trên gạch hoa |
| `ASC-10-06` | `SC-10-KF06` | `T194` | 5 s | AMB: room tone, ô tô ngoài cổng · FOLEY: vải áo dài sột soạt, cửa phòng khép, động cơ ô tô xa dần |
| `ASC-10-07` | `SC-10-KF07` | `T195` | 3–5 s* | AMB: room tone phòng ăn, phố tối ngoài cổng · FOLEY: chén đũa chạm nhau, ghế dịch mạnh, ly nước đặt xuống bàn |
| `ASC-10-08` | `SC-10-KF08` | `T200` | 5 s | AMB: room tone phòng ăn, đồng hồ xa · FOLEY: đũa gắp rau, chén chạm đĩa, tiếng thở dài của Huyền rất khẽ |
| `ASC-10-09` | `SC-10-KF09` | `T201.24` | 8 s | AMB: phòng khách tiếp khách, ly rượu, nhạc khiêu vũ xa, phố ngoài cổng · FOLEY: tách chè, ly rượu nâng lên, ghế kéo, tiếng cười khách, ly chạm nhau |
| `ASC-10-10` | `SC-10-KF10` | `T205.01` | 3–5 s* | AMB: room tone phòng khách, ô tô Tân ngoài cổng nổ máy · FOLEY: vải áo lụa sột soạt, cửa mở, động cơ xe ran lên |
| `ASC-10-11` | `SC-10-KF11` | `T206.04` | 3–5 s* | AMB: room tone nhà Kim, phố ngoài cổng, người hầu đi lại xa · FOLEY: ly rượu chạm nhau, ghế dịch trên gạch hoa, chìa khóa ô tô xoay trong tay Tân |
| `ASC-10-12` | `SC-10-KF12` | `T211.02` | 3–5 s* | AMB: room tone nhà Kim chuyển sang động cơ ô tô và gió đường rừng · FOLEY: ly rượu đặt xuống, then cổng mở, bánh xe lăn trên đường |
| `ASC-11-01` | `SC-11-KF01` | `OPEN` | 8 s | AMB: động cơ ô tô trên đường Lạng Sơn, gió rừng lùa qua cửa xe, chim rừng gọi xa, suối xa, gió đồi cỏ · FOLEY: bánh xe nghiến sỏi, tóc và tà áo bay trong gió, bà Hội ngáy khẽ theo nhịp xe, ly rượu chạm nhau, vải khăn picnic lay trong gió, giày cao gót bước trên cỏ mềm |
| `ASC-11-02` | `SC-11-KF02` | `T212.006` | 4 s* | AMB động cơ + gió núi; FOLEY vải khăn lay. |
| `ASC-11-03` | `SC-11-KF03` | `T213.002.04` | 4 s* | AMB gió thung lũng; LẶNG trước khi Tân chạm tay. |
| `ASC-11-04` | `SC-11-KF04` | `T213.02.03` | 3–5 s* | AMB: gió rừng, suối xa, chim gọi nhau · FOLEY: vải áo cọ nhau, hơi thở gần, cỏ mềm dưới giày |
| `ASC-11-05` | `SC-11-KF05` | `T215.02.01` | 3,5 s* | AMB động cơ đều; FOLEY gió cửa kính. |
| `ASC-11-06` | `SC-11-KF06` | `T215.02.04` | 3–5 s* | AMB: cánh đồng đêm, dế kêu, gió qua lúa, ô tô xa rất thưa · FOLEY: cửa xe khép khẽ, da ghế cọ nhau, vải lụa sột soạt, hơi thở gần · LẶNG: giữ tiếng dế và gió đồng sau lời dẫn |
| `ASC-11-07` | `SC-11-KF07` | `T216.002` | 4 s* | AMB dế đồng đêm; FOLEY lụa sột soạt rất khẽ. |
| `ASC-11-08` | `SC-11-KF08` | `T219.01.03` | 4 s* | AMB dế + gió đồng (không nhạc dâng). |
| `ASC-11-09` | `SC-11-KF09` | `T219.02.05` | 5 s | AMB: tiếng dế và gió đồng nhỏ dần · FOLEY: động cơ khởi động, bánh xe lăn trên đường |
| `ASC-11-10` | `SC-11-KF10` | `T220.03.901` | 3–5 s* | AMB: không gian buổi sáng, tiếng bước chân người hầu · FOLEY: tiếng then cửa |
| `ASC-12-01` | `SC-12-KF01` | `OPEN` | 6 s | AMB: room tone nhà Kim buổi chiều, phố ngoài cổng xa · FOLEY: đồng hồ tích tắc, tách trà đặt xuống bàn |
| `ASC-12-02` | `SC-12-KF02` | `T230.005` | 4,5 s* | AMB room tone lạnh; đồng hồ tích tắc nặng. |
| `ASC-12-03` | `SC-12-KF03` | `T232` | 3,5 s* | AMB room tone căng đặc; LẶNG trước khi cắt. |
| `ASC-12-04` | `SC-12-KF04` | `T233` | 3–5 s* | AMB: room tone phòng ngủ, phố xa · FOLEY: bút chì viết giấy, chăn vải sột soạt |
| `ASC-12-05` | `SC-12-KF05` | `T236` | 4,5 s* | AMB phòng ngủ lặng; FOLEY vải áo chạm gạch. |
| `ASC-12-06` | `SC-12-KF06` | `T237.01.02` | 3–5 s* | AMB: room tone nhà Kim, đồng hồ xa · FOLEY: giấy đẩy trên mặt bàn, ghế dịch |
| `ASC-12-07` | `SC-12-KF07` | `T241.05.03` | 5 s* | FOLEY bút chì cào giấy, tờ giấy gấp đôi bỏ túi. |
| `ASC-12-08` | `SC-12-KF08` | `T241.05.05` | 3–5 s* | AMB: room tone nhà Kim, phố xa · FOLEY: giấy gấp, cửa đóng, bước chân xa dần |
| `ASC-13-01` | `SC-13-KF01` | `OPEN` | 6 s | AMB: bếp đêm, phố khuya xa · FOLEY: bát cơm đặt xuống, cửa đập thình thình, chậu thau nước |
| `ASC-13-02` | `SC-13-KF02` | `T242.01.02` | 4,5 s* | AMB sân nhà lạnh; FOLEY cổng khép sau lưng. |
| `ASC-13-03` | `SC-13-KF03` | `T242.025` | 6 s | AMB: sân cuội, nhạc violon ẻo lả, phố xa · FOLEY: cổng sắt khẽ đẩy, giày trên sân cuội, thang gỗ lim kêu |
| `ASC-13-04` | `SC-13-KF04` | `T242.04` | 4 s* | AMB bếp đêm; đồng hồ xa điểm giờ. |
| `ASC-13-05` | `SC-13-KF05` | `T242.07.03` | 4 s* | AMB phòng khách sang im phắc sau tiếng violon. |
| `ASC-13-06` | `SC-13-KF06` | `T244.03` | 4,5 s* | AMB room tone; FOLEY nắp tủ bạc khép nhẹ. |
| `ASC-13-07` | `SC-13-KF07` | `T245.01` | 5 s | AMB: room tone xó bếp đêm, phố xa · FOLEY: giấy báo mở, giấy xé nát, đèn dầu kêu khẽ |
| `ASC-13-08` | `SC-13-KF08` | `T245.01` | 4 s* | FOLEY giấy xé sắc, kim loại rơi gạch rồi bước chân xa. |
| `ASC-13-09` | `SC-13-KF09` | `T247.01.03` | 4 s* | AMB room tone sáng vắng; đồng hồ đều. |
| `ASC-13-10` | `SC-13-KF10` | `T247.02.03` | 4 s* | FOLEY khóa va ly bấm khép; còi tàu xa J-cut. |
| `ASC-13-11` | `SC-13-KF11` | `T247.02.08` | 3–5 s* | AMB: tàu chạy, bánh sắt tăng tốc, gió qua cửa sổ toa · FOLEY: còi tàu xa, va ly chạm thành ghế, giấy vé gấp lại · J/L-CUT: tiếng tàu kéo sang phố Sài Gòn mưa rào cảnh 14 |
| `ASC-13-12` | `SC-13-KF12` | `T247.05.03` | 4,5 s* | AMB sân ga & phố Sài Gòn ồn lạ lẫm. |
| `ASC-14-01` | `SC-14-KF01` | `OPEN` | 3–5 s* | AMB: phố Sài Gòn, mưa rào, khách sạn đông khách, tàu điện · FOLEY: bánh va ly trên vỉa hè ướt, đồng xu đếm ít dần, cửa khách sạn đóng |
| `ASC-14-02` | `SC-14-KF02` | `T248.005` | 4,5 s* | AMB phố lạ, tàu điện; FOLEY bánh va ly dừng. |
| `ASC-14-03` | `SC-14-KF03` | `T248.01c` | 4 s* | AMB phố chiều nặng; FOLEY đồng xu chạm gỗ. |
| `ASC-14-04` | `SC-14-KF04` | `T248.02d` | 4 s* | AMB sảnh KS ồn thì thầm; quạt trần cũ kêu. |
| `ASC-14-05` | `SC-14-KF05` | `T249.05` | 4 s* | AMB mưa rào nhẹ bắt đầu sau cửa chớp. |
| `ASC-14-06` | `SC-14-KF06` | `T250.01` | 5 s* | AMB mưa rào ngoài mái tôn; FOLEY then cửa khép. |
| `ASC-14-07` | `SC-14-KF07` | `T250.03` | 5 s* | AMB mưa ngớt nhỏ; room tone nặng lặng. |
| `ASC-14-08` | `SC-14-KF08` | `T251.04` | 4 s* | AMB phố Sài Gòn đêm nối sáng; tàu điện xa. |
| `ASC-14-09` | `SC-14-KF09` | `T252.09` | 5 s* | AMB room tone câm lặng, chỉ mưa xa dứt. |
| `ASC-15-01` | `SC-15-KF01` | `OPEN` | 3–5 s* | AMB: tiếng tàu, phố Hà Nội, xe kéo · FOLEY: bánh sắt trên ray, bước chân, va ly đặt xuống |
| `ASC-15-02` | `SC-15-KF02` | `T260.01` | 4 s* | AMB tàu chạy đều đều (J-cut về khoang tàu). |
| `ASC-15-03` | `SC-15-KF03` | `T260.04` | 4,5 s* | AMB bánh sắt trên ray đều đặn; còi tàu xa. |
| `ASC-15-04` | `SC-15-KF04` | `T260.09` | 4,5 s* | AMB phố Hà Nội chiều đông rì rào. |
| `ASC-15-05` | `SC-15-KF05` | `T260.14` | 4 s* | AMB đồng hồ quả lắc xa, rất nhỏ. |
| `ASC-15-06` | `SC-15-KF06` | `T260.18` | 4 s* | AMB room tone câm, gió chiều lùa lá. |
| `ASC-15-07` | `SC-15-KF07` | `T260.24` | 4,5 s* | AMB phố thưa dần; bước chân chậm nặng. |
| `ASC-15-08` | `SC-15-KF08` | `T260.26` | 4,5 s* | AMB nhạc muffled qua rèm, phố đêm; FOLEY cửa khép. |
| `ASC-15-09` | `SC-15-KF09` | `T260.33` | 5 s* | AMB room tone đêm khuya phố đèn đỏ. |
| `ASC-16-01` | `SC-16-KF01` | `OPEN` | 3–5 s* | AMB: room tone phòng đèn đỏ, phố đêm xa · FOLEY: quyển vở đặt xuống, nước rót, vỏ hạt dưa |
| `ASC-16-02` | `SC-16-KF02` | `T302.01` | 4,5 s* | AMB room tone đặc; FOLEY bìa vở khép. |
| `ASC-16-03` | `SC-16-KF03` | `T303.01` | 4 s* | FOLEY hơi thuốc lào khẽ; phòng im. |
| `ASC-16-04` | `SC-16-KF04` | `T306.025` | 5 s* | AMB phố đêm rất xa; LẶNG hoàn toàn nhạc. |
| `ASC-16-05` | `SC-16-KF05` | `T306.05` | 4,5 s* | AMB room tone phòng khuya (0 nhạc). |
| `ASC-17-01` | `SC-17-KF01` | `OPEN` | 3–5 s* | AMB: room tone, đồng hồ xa · FOLEY: trang vở lật, thuốc lào |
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
| `ASC-19-05` | `SC-19-KF05` | `T343.15.901` | 3–5 s* | AMB: tiếng phố đêm chuyển sang buổi sáng · FOLEY: tiếng cửa mở nhẹ |
| `ASC-20-01` | `SC-20-KF01` | `OPEN` | 3–5 s* | AMB: phố Hà Nội bình minh, xe kéo, chim sẻ · FOLEY: cửa sổ mở khẽ, trang vở khép |
| `ASC-20-02` | `SC-20-KF02` | `T346.01.901` | 4,5 s* | AMB phố Hà Nội bình minh, xe kéo, chim sẻ. |
| `ASC-20-03` | `SC-20-KF03` | `T346.02` | 4 s* | FOLEY trang vở khép cuối cùng. |
| `ASC-20-04` | `SC-20-KF04` | `T347.04` | 5 s* | AMB bình minh dịu, giảm dần để vào bookend. |
| `ASC-20-05` | `SC-20-KF05` | `T348.02` | 4,5 s* | AMB phố sớm rút êm sang `BGM-39` (`60,03 s`). |

## 5. Hai bài test nghe bắt buộc trước khi duyệt bản dựng

1. **Test nhắm mắt (tắt hình):** nghe đoạn mẫu mưa (`SC-08`/`SC-14`), lễ cưới (`SC-09`), phòng nhảy/phố (`SC-06`/`SC-10`), vùng lặng (`SC-12`/`SC-16`/`SC-18`), bình minh (`SC-20`), và `Epilogue` (`60,0 s`) — nhắm mắt phải nhận ra đúng nơi chốn, thời tiết và sự kiện.
2. **Test tắt tiếng nhìn hình:** mọi nguồn âm thấy trên khung (mưa, tiệc, tách, kéo, vở, cửa, xe, tàu) đều có cue thật hoặc lý do `intentional silence` đã ghi ở `§2`.
3. **Retime & Mix Audit:** khi xong toàn bộ `785` WAV (`durations.json` sau khi gen lại `5` câu hook `SC-01` và loại `4` WAV cũ cuối `SC-01`), xuất bảng `LUFS` từng vai trước–sau, mức `below_voice_db` đo thật, Foley cue count, và xác nhận `integrated LUFS / LRA / true peak`.
