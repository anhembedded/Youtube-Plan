# Publish Pack — `weapons-of-the-vietnam-war-explained` (`long/en`)

**Revision:** v1.9 — Final PC Rebuild `VP-039_en` `08:46` (`525.97 s`, `c0bd091b9938`) đồng bộ `D-218` + `T15` sửa thoại tự nhiên (cấm `[firmly]`) + `S11` toàn cảnh `PL-372` (`428.56 s` thô) · `2026-12-14`

> **Owner gate: QG-8 / HG-3 — OPEN.** Chưa đăng công khai khi chưa có duyệt tay của Owner. Bản dựng cuối trên PC (`vidkit video-make --quality final --workers 5 --scene-cache on --accept`, `h264_nvenc`: `525.97 s` / `08:46`, `185.19 MiB`, `sha256_12: c0bd091b9938`, `-14.7 LUFS` / `-1.3 dBTP`, `0` C2PA, `0` FLAG qua `video-review`, `build-manifest.json` `complete`) đã đồng bộ trọn vẹn `95/95` câu thoại `v1.5` (thay `T15` sang `[conversational]` và đưa `[firmly]` vào danh sách cấm), dựng `S11` toàn cảnh `VA-04` qua `PL-372`, giữ sạch cutout M79/SKS (`S14`, `S15a/b`) và bỏ `[quietly]`, sẵn sàng cho bước kiểm điện thoại của Owner. Các nguồn/quyền dưới đây kế thừa Publish Pack gốc, chưa tái kiểm độc lập pháp lý ngoài hồ sơ đã lập.

## 1. Tóm tắt xuất bản (`16:9` Long-form)

| Trường | Giá trị |
| :--- | :--- |
| Kênh | Where They Stood |
| Format | Long-form `16:9` (`1920×1080`, `30 fps`, English) |
| Trụ cột | Pillar 01 — Military Encyclopedia · *Illustrated History* (EP-01) |
| Tệp dựng chính | `produce/VP-039_en/build/weapons-of-the-vietnam-war-explained.mkv` (`08:46` / `525.97 s`, `185.19 MiB`, `sha256_12: c0bd091b9938`, switchable UTF-8 `.srt` track `506499caf419`) |
| Tệp phụ đề rời | `produce/VP-039_en/build/weapons-of-the-vietnam-war-explained.srt` (`131` cues) |
| Nhãn AI YouTube Studio | Giữ quyết định `Modified or synthetic content = Yes` của Publish Pack gốc; Owner xác nhận khi upload. |
| Công bố trong video | Thẻ cuối (`511.0–526.0 s`, `0%` zoom), nguồn lưu trữ đầy đủ trên từng khung hình và disclosure AI trong YouTube Studio + Description (`không` gắn chữ `"Illustrative AI texture"` đè lên ảnh tư liệu thật). |
| Trạng thái | Packaging revision; chưa nghiệm thu bản dựng, thumbnail hoặc quyền phát hành. |

## 2. Titles (A / B / C)

- **Primary A (Control — `40` chars):** `The Weapons of the Vietnam War Explained`
- **Alternative B (Authenticity / Archive — `47` chars):** `Vietnam War Weapons | Archive-Based Documentary`
- **Alternative C (Story Hook — `44` chars):** `From WWII Guns to B-52s: Vietnam War Weapons`

Giữ **A** làm title mặc định (khớp `HG-1`, bao trùm đủ 6 cụm và khớp trung thực cơ cấu hình ảnh thực tế của bản `c0bd091b9938`). Không dùng “Every Weapon”, không dùng “NO AI” (vì tập sử dụng AI voice/BGM/SFX và đồ họa biên tập), và không hứa “Real Archival Footage” thuần túy để tránh hụt kỳ vọng ở các phân cảnh ảnh bảo tàng và thẻ thông tin. Nếu tài khoản Studio hỗ trợ Title A/B test và đủ impressions, giữ **cùng 1 thumbnail đã chốt** khi thử nghiệm (ưu tiên **B** cho giả thuyết Authenticity-led Packaging; nếu thử **C**, nên ghép với Thumbnail A `VIETNAM WAR ARSENAL` hoặc C `WEAPONS OF VIETNAM` để không lặp chữ `B-52s` của Thumbnail B).

## 3. Thumbnails (`photo-set/` — `1024×576`, 16:9)

Ba ứng viên do Owner cung cấp đã lưu tại `photo-set/` thay thế bộ Pillow cũ (`0` C2PA, `< 2 MiB`; lưu ý kích thước gốc là `1024×576` — hợp lệ chuẩn `>= 640 px`, có thể upscale lên `1280×720`/`1920×1080` nếu cần nét hơn trên màn hình lớn). Hiện `thumbnail_16x9.jpg` đang sao chép tạm từ ứng viên ưu tiên `thumbnail_1.jpg` chờ Owner chốt ở `HG-3`.

| Candidate | Text on thumbnail | Art direction | Target filename |
| :--- | :--- | :--- | :--- |
| A — Arsenal Diversity (primary candidate) | VIETNAM WAR ARSENAL | Illustrated historical editorial scene; M16, AK-47, Claymore, M113, pháo, trực thăng & B-52D, góc dưới phải thoáng cho nhãn thời lượng. | `thumbnail_1.jpg` (`470 KB`) |
| B — From Rifles to B-52s | RIFLES TO B-52s | Cinematic historical illustration; bộ binh cầm M16 ở tiền cảnh, M113/xe tăng, UH-1 và B-52D trên bầu trời; góc dưới phải thoáng. | `thumbnail_2.jpg` (`457 KB`) |
| C — Illustrated Military Field Guide | WEAPONS OF VIETNAM | Bố cục giấy ngà/tạp chí quân sự; bộ binh, SKS, AK-47, M16, Claymore, xe tăng & B-52D; góc dưới phải thoáng. | `thumbnail_3.jpg` (`488 KB`) |

**Art direction:** ba concept phải khác nhau thực sự, có điểm nhìn rõ khi thu nhỏ; tránh viền vàng toàn khung, thẻ badge thừa, cửa sổ ảnh nhỏ, bố cục slide, chữ quá dài, hoặc ảnh vũ khí lơ lửng. Chừa vùng nhãn thời lượng ở góc dưới phải. Hình AI là minh họa thiết kế, không phải ảnh/phim lịch sử thật; không gắn nguồn lưu trữ hoặc số hồ sơ giả lên hình AI. Đối với bản dùng ảnh tư liệu, thay hình minh họa bằng tài sản đã kiểm quyền và giữ attribution cần thiết. Không coi hình gen là bằng chứng nhận dạng hiện vật.

**Selection:** A là ứng viên ưu tiên ban đầu, không phải kết quả CTR đã đo. Owner xem cả ba ở kích thước thumbnail nhỏ, kiểm độ chính xác, quyền và độ phù hợp nội dung, chọn primary rồi lưu `thumbnail_16x9.jpg`. Nếu Studio hỗ trợ thử nghiệm trên tài khoản, dùng ba ứng viên với cùng title A và đánh giá theo kết quả thực tế; không cam kết hiệu suất.

## 4. Description (Copy-Paste Ready — YouTube)

Khối dưới giữ nguồn ghi công từ bản gốc và đã gắn URL công khai trên kho **`Where-They-Stood-Vietnam-War`**. Trước khi cập nhật công khai hoàn chỉnh, kiểm tra từng hyperlink trên GitHub và thêm permalink nếu license yêu cầu chi tiết hơn. Các chapter timecode đã đồng bộ 1:1 theo `timeline.json` (`08:46` / `525.96 s`) của bản `.mkv` `c0bd091b9938`.

```text
From World War II-era weapons to Vietnam's own workshop designs and the enormous B-52 bomber, the Vietnam War brought together generations of military technology.

In this illustrated historical field guide, we explore the weapons that defined the conflict — their origins, their stories, and the people behind them.

Featuring authentic archival footage, historical photographs, museum collections, and original editorial graphics.

CHAPTERS
0:00 Introduction
0:19 The M14 and M16
1:20 The SKS and AK-47
2:01 Beyond the Rifle
2:39 Captured Weapons — Operation Coburg
3:05 The Claymore
3:28 The Story of the K-50M
4:31 Tanks and Armored Vehicles
5:01 Anti-Armor Weapons and Artillery
6:48 The War in the Sky
7:57 Three Eras, One War

SOURCES & RESEARCH NOTES
Full bibliography, archival film references, museum credits and applicable licenses:
https://github.com/anhembedded/Where-They-Stood-Vietnam-War/blob/main/episodes/ep04-weapons-of-the-vietnam-war-explained/Episode-Research-Notes.md

Editorial Standards & Corrections Log:
https://github.com/anhembedded/Where-They-Stood-Vietnam-War/blob/main/Editorial-Standards.md
https://github.com/anhembedded/Where-They-Stood-Vietnam-War/blob/main/Corrections-and-Updates.md

Archival motion pictures and collections cited:
• U.S. National Archives (NARA) Motion Pictures: ARC 31818; 127-R-4819 (CC BY 3.0); USAF 1968 (Ubon RTAFB); U.S. Army DASPO 1040VI0779 / 1040VI0781 / 1040VI0787 / 1040VI1524.
• Museum and Commons photography: National Museum of Scotland (CC0), Armémuseum (M14 CC BY-SA 4.0; SKS Public domain), Balon Greyjoy (CC0), ZiaLater (CC0), Gary Todd (CC0), Joe Loong (CC BY-SA 2.0), Joshbaumgartner (AHM · CC BY-SA 4.0), User:Nemo5576 (CC BY-SA 4.0), Atirador (CC BY-SA 3.0), kitmasterbloke (CC BY 2.0), M J Richardson (CC BY-SA 2.0), Z3144228 (CC BY-SA 4.0), Vietnam National Museum of History.
• Archival records: U.S. Army Center of Military History (CMH); U.S. House Ichord Report (1967); Defense Intelligence Agency (DIA DST-1110H-394-76, 1983); SAC History No. 105; U.S. Army Heritage and Education Center (USAHEC).

ABOUT WHERE THEY STOOD
Real history grounded in authentic archives and thoughtful storytelling. Discover military history through the objects, people, and ideas that shaped it.

EDITORIAL DISCLOSURE
AI-assisted narration, music, sound design, and decorative graphics are used alongside authentic historical materials. This documentary is intended for historical and educational purposes and does not provide operational or instructional guidance.

#VietnamWar #MilitaryHistory #HistoryDocumentary
```

## 4b. YouTube Studio Tags (Copy-Paste Ready — `357/500` chars)

```text
Where They Stood, Vietnam War weapons, Vietnam War documentary, military history, M14 vs M16, M16 Vietnam War, AK-47 Vietnam War, SKS carbine, K-50M submachine gun, M79 grenade launcher, M60 machine gun, M18A1 Claymore, M48 Patton Vietnam, M113 ACAV, T-54 tank, M72 LAW, UH-1 Huey, B-52 Arc Light, SAM-2 Vietnam, Vietnam War archives, historical documentary
```

## 5. Pinned Comment & End Screen Plan

### Pinned comment (copy-paste)

```text
Which weapon or piece of military equipment surprised you the most in this episode?

And what part of the Vietnam War would you like us to explore next?
```

### YouTube Native End Screen (`8:31–8:46` / `511.0–526.0 s`)

- Giữ bố cục đã chừa sẵn trên `PL-367` (*IN THIS SERIES · Military Encyclopedia · Vietnam War*), theo bản gốc.
- Đặt 1 playlist card (*Military Encyclopedia · Vietnam War*) và 1 subscribe button theo bố cục thực tế. Chỉ liên kết playlist khi đã tồn tại và có nội dung phù hợp; nếu chưa có, Owner chọn phương án end screen khả dụng.

## 6. Pre-Publish Checklist

- [x] Tiêu đề chính rõ ràng, không phóng đại “Every Weapon”.
- [x] Description viết lại theo trải nghiệm khám phá; loại bỏ nhận định “forced every weapon to evolve”.
- [x] Giữ 11 chapter timecode từ bản gốc, đơn giản hóa nhãn.
- [x] Giữ danh mục nguồn và disclosure từ bản gốc; không tuyên bố tư liệu chưa qua chỉnh sửa.
- [x] Pinned comment ngắn, mở, phù hợp định hướng series.
- [ ] Chọn thumbnail primary sau khi kiểm ba ảnh mới trên màn hình nhỏ; xác minh hình minh họa và quyền tài sản.
- [ ] Công khai `Episode-Research-Notes.md` ở URL thực, thay placeholder trong description, kiểm link.
- [ ] Kiểm nguồn gốc và quyền từng đoạn phim/ảnh, kể cả các điều kiện attribution, license và biến đổi tài sản; không chỉ dựa vào danh sách ghi công kế thừa.
- [ ] Xem bản upload unlisted, kiểm chapter, phụ đề, end screen và lựa chọn disclosure trong Studio.
- [ ] Owner ký duyệt HG-3 trước khi xuất bản.

## 7. Revision notes

- Không mở lại script, storyboard, audio hoặc thời lượng bản dựng.
- `v1.1`: Giữ title A; thay ba hướng thumbnail; sửa description và chapter labels; rút gọn pinned comment.
- `v1.2`: Đối chiếu lại `05_SCRIPT.md v1.3` (`B01..B23`) và `timeline.json` (`68.4 s` / `13.0%` footage động): bỏ `How Vietnam War Weapons Evolved` (do script nhấn mạnh đa thế hệ cùng tồn tại thay vì tiến hóa tuyến tính), thay bằng bộ 3 title `< 60` ký tự (`40 / 47 / 44` chars) gồm **A** (Control), **B** (`Archive-Based Documentary` — định vị xác thực lưu trữ không dùng `NO AI`), và **C** (`From WWII Guns to B-52s` — bám hook mở/kết `B01`/`B22`).
- Định vị Authenticity-led Packaging chỉ ghi ở mức giả thuyết thử nghiệm trên `EP-01`; chưa nâng thành quy tắc bắt buộc toàn ngách `AMN-13` trước khi có số đo CTR / retention thực tế.
- Đã lưu đủ `3` file thumbnail Owner cung cấp (`thumbnail_1.jpg` `VIETNAM WAR ARSENAL`, `thumbnail_2.jpg` `RIFLES TO B-52s`, `thumbnail_3.jpg` `WEAPONS OF VIETNAM`, tất cả `1024×576`, `0` C2PA) vào `photo-set/` (kèm `thumbnail_16x9.jpg` tạm trỏ theo A); vẫn chờ Owner kiểm điện thoại nhỏ và xác nhận chọn primary ở `HG-3`.
- `v1.4`: Cập nhật mốc `b999462d2633` (`109.30 MiB`) trước đợt đổi nền video 75%.
- `v1.5` (`2026-12-14`): Đồng bộ số đo bản build PC `fa144418668b` (`186.60 MiB`) & cơ cấu hình ảnh `57.3%`.
- `v1.6` (`2026-12-14`): Đồng bộ số đo bản rebuild `D-217` (`0482d6b711cd`, `188.78 MiB`, `-14.7 LUFS` / `-1.6 dBTP`) sau khi bỏ container trên `S06/S12/S45/S53` và chẻ nhịp `S09`.
- `v1.7` (`2026-12-14`): Đồng bộ số đo bản rebuild **`879e837b6490`** (`189.15 MiB`, `-14.7 LUFS` / `-1.6 dBTP`, `0` FLAG) sau khi sửa cutout `M79` (`S15a/b`) & `SKS` (`S14`) và tạo lại `T37`/`T41`/`T75` bỏ `[quietly]`.
- Hình thumbnail gen là ứng viên minh họa thiết kế, không phải tư liệu lịch sử được xác minh. Không dùng ảnh AI như bằng chứng lịch sử; giữ khai báo `Modified or synthetic content = Yes` khi đăng.
- Chưa xem MKV cuối, chưa xác minh độc lập Research Notes, nguồn quyền hoặc dữ liệu Studio; chưa thay đổi repo hay đánh dấu QG-8/HG-3 PASS.
