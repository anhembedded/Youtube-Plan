# Image QA Log — `SC-01` · *Làm Đĩ* AMN-16 (`2026-12-29`)

- **Tập / Cảnh:** AMN-16 · `SC-01` Mở khung — gặp lại
- **Nguồn đối chiếu khóa (`1:1`):** `06_COMIC_PAGE_DIRECTION.md` §1a–§1b + pilot SC-01 + Take SC-01 (34 hình; SC-01 không có file subframes riêng) + `assets/anchors/README.md` + `rules/image-producer.md` + skill `youtube_plan_image_producer` bản mới
- **Thư mục take:** `images/sc01-20261229/` (34 file take khôi phục từ commit `e3867792`, không reset; tất cả `2048×1152`)
- **Bối cảnh reviewer:** Tự tách vai — producer audit outfit trước, QA độc lập chấm lại sau trên ảnh thật (contact sheet theo thứ tự take + zoom khung nghi vấn KF01a/KF04_H1/KF06a); không phải owner duyệt
- **Kết luận lô:** **`APPROVE BATCH`** (trục outfit) · `PASS: 24` · `Minor: 10` · `Major: 0` · `Critical: 0` · **Chờ chủ kênh duyệt cuối:** Có

> Quy tắc owner chốt `2026-12-29` (06 Take SC-01): Minor giữ nguyên bản 1, chỉ gen lại Major. Đợt audit outfit này **0 Major → 0 hình gen lại**, không đổi file take nào. Không sửa `06`, không commit/push/upload.

## 1. Bảng outfit theo bối cảnh

| Bối cảnh | Khóa brief/ma trận | Frame | Kết quả |
|---|---|---|---|
| Phòng đèn đỏ mở khung + gặp lại | Huyền áo dài đèn đỏ ôm eo cổ đứng lụa đỏ sẫm, tóc đen dài xõa, son đỏ, khuyên nụ tròn nhỏ stud, không trang sức thừa; Quý/Tôi vét than/sẫm | KF01a, KF01d, KF01e, KF02a/b, KF03a, KF04b/c, KF02_BLK, KF05a, KF06a/b/c/g, KF07a/b, KF08a, KF09a/b/c, KF10a/b, KF11a/c, KF12a | Đạt màu/kiểu/cổ đứng toàn bộ, không rò outfit anchor cổ sâu; Minor khuyên giọt/son nhạt/tóc xoăn ướt ở vài khung |
| Nhà người kể 1 giờ trước (đèn vàng) | Quý vét than sẫm, Tôi vét sẫm giản dị 1930, mâm cơm/chén nước | KF03_H1, KF03b, KF03d, KF03f, KF03g | Đạt; Minor mũ trên ghế đẩu KF03_H1 |
| Phố/cổng/hành lang/phòng chờ | Tôi vét sẫm, Quý vét than sẫm + mũ phớt xám (đội → cầm → trên gối → trong tay → trượt rơi KF06c; bỏ mũ từ KF08a theo owner) | KF04_H1, KF04e, KF04g, KF04h, KF05a, KF06a, KF06c, KF08a, KF09a/b | Đạt chuỗi mũ + bỏ mũ sau KF08a đúng owner chốt |

## 2. Bảng chấm từng frame (outfit là trục chính)

| # | Frame | Tầng | File take | Mức cao nhất | Mã lỗi (`DEF-1..8`) | Fix route | Ghi chú ngắn (thấy gì ở 100%) | Trạng thái |
| ---: | :--- | :---: | :--- | :---: | :--- | :--- | :--- | :--- |
| 1 | `SC01-KF01a` | `MASTER_KF` | `SC01-KF01a.png` | Minor | DEF-2/6 | ACCEPT_MINOR | Áo dài lụa đỏ sẫm cổ đứng ôm eo, tóc xõa, son đỏ đúng; khuyên giọt ngọc thay stud nụ tròn, tóc xoăn ướt hơn brief | Chờ owner |
| 2 | `SC01-KF01d` | `EDIT_FROM_KF` | `SC01-KF01d-v2.png` | Minor | DEF-2/6 | ACCEPT_MINOR | Áo đỏ cổ đứng đúng; stud không đọc rõ, tóc xoăn sóng ướt | Chờ owner |
| 3 | `SC01-KF01e` | `NEW_IMG` | `SC01-KF01e.png` | PASS | — | — | Ống quần than sẫm, giày da tối, 1 mũ phớt xám rơi gạch đúng chuỗi mũ | Chờ owner |
| 4 | `SC01-KF02a` | `NEW_IMG` | `SC01-KF02a.png` | PASS | — | — | Tĩnh vật vở, không outfit | Chờ owner |
| 5 | `SC01-KF02b` | `EDIT_FROM_KF` | `SC01-KF02b-v2.png` | PASS | — | — | Vai/tay áo đỏ Huyền FG; Quý + Tôi vét than/sẫm đúng | Chờ owner |
| 6 | `SC01-KF03a` | `NEW_IMG` | `SC01-KF03a-v2.png` | PASS | — | — | Quý vét than sẫm không mũ, vai đỏ Huyền FG đúng | Chờ owner |
| 7 | `SC01-KF04b` | `NEW_IMG` | `SC01-KF04b-v5.png` | Minor | DEF-2 | ACCEPT_MINOR | Huyền áo dài đỏ sẫm, hai nam vét sẫm đúng; xẻ tà/quần dưới áo dài không đọc rõ ở WS cao | Chờ owner |
| 8 | `SC01-KF04c` | `EDIT_FROM_KF` | `SC01-KF04c.png` | Minor | DEF-2 | ACCEPT_MINOR | Áo đỏ cổ đứng đúng; son nhạt hơn khóa son đỏ, stud không thấy | Chờ owner |
| 9 | `SC01-KF02_BLK` | `MASTER_KF` | `SC01-KF02_BLK.png` | Minor | DEF-2 | ACCEPT_MINOR | Cổ/vai áo đỏ cổ đứng đúng; son nhạt, stud không thấy | Chờ owner |
| 10 | `SC01-KF03_H1` | `MASTER_KF` | `SC01-KF03_H1-v2.png` | Minor | DEF-6 | ACCEPT_MINOR | Nhà người kể 1h trước: Quý + Tôi vét than/sẫm đúng; mũ phớt trên ghế đẩu là đạo cụ phụ ngoài brief | Chờ owner |
| 11 | `SC01-KF03b` | `NEW_IMG` | `SC01-KF03b-v2.png` | PASS | — | — | Quý vét than sẫm tại bàn cơm đèn vàng đúng | Chờ owner |
| 12 | `SC01-KF03d` | `EDIT_FROM_KF` | `SC01-KF03d-v2.png` | PASS | — | — | Quý vét than sẫm, chén nước đúng | Chờ owner |
| 13 | `SC01-KF03f` | `NEW_IMG` | `SC01-KF03f.png` | PASS | — | — | Tôi vét sẫm, vai Quý than sẫm FG đúng | Chờ owner |
| 14 | `SC01-KF03g` | `EDIT_FROM_KF` | `SC01-KF03g.png` | PASS | — | — | Hai vét sẫm rời bàn, Quý cầm 1 mũ phớt xám đúng | Chờ owner |
| 15 | `SC01-KF04_H1` | `MASTER_KF` | `SC01-KF04_H1.png` | PASS | — | — | Phố đêm: Tôi vét sẫm gõ cổng, Quý vét than sẫm đội mũ phớt xám lùi nửa bước đúng | Chờ owner |
| 16 | `SC01-KF04e` | `NEW_IMG` | `SC01-KF04e-v2.png` | PASS | — | — | Tay áo vét sẫm qua song cổng đúng | Chờ owner |
| 17 | `SC01-KF04g` | `EDIT_FROM_KF` | `SC01-KF04g-v2.png` | PASS | — | — | Không người rõ, rèm đỏ ngưỡng cửa đúng withhold | Chờ owner |
| 18 | `SC01-KF04h` | `NEW_IMG` | `SC01-KF04h-v3.png` | PASS | — | — | Phòng chờ: hai vét sẫm lệch trục, Quý cầm mũ đúng | Chờ owner |
| 19 | `SC01-KF05a` | `MASTER_KF` | `SC01-KF05a.png` | PASS | — | — | Quý vét than sẫm siết mũ trên gối, Tôi vét sẫm rót rượu, 3 ly + ghế trống đúng | Chờ owner |
| 20 | `SC01-KF06a` | `MASTER_KF` | `SC01-KF06a-v4.png` | Minor | DEF-2/6 | ACCEPT_MINOR | Huyền áo dài đỏ cổ đứng + quần đen, Quý vét than sẫm cầm mũ đúng chuỗi; khuyên giọt thay stud, guốc sáng màu ngoài brief, tóc xoăn ướt | Chờ owner |
| 21 | `SC01-KF06b` | `EDIT_FROM_KF` | `SC01-KF06b.png` | Minor | DEF-2 | ACCEPT_MINOR | Cổ áo đỏ đứng đúng; son nhạt hơn khóa, stud không đọc rõ | Chờ owner |
| 22 | `SC01-KF06c` | `NEW_IMG` | `SC01-KF06c-v3.png` | PASS | — | — | Quý vét than sẫm bật dậy mũ trượt rơi, bóng áo đỏ ngưỡng cửa đúng | Chờ owner |
| 23 | `SC01-KF06g` | `EDIT_FROM_KF` | `SC01-KF06g.png` | PASS | — | — | Quý vét than sẫm, vai/tóc đỏ Huyền FG đúng outfit | Chờ owner |
| 24 | `SC01-KF07a` | `MASTER_KF` | `SC01-KF07a.png` | PASS | — | — | Áo đỏ cổ đứng, khuyên nụ nhỏ bắt sáng, son đỏ nhẹ đúng | Chờ owner |
| 25 | `SC01-KF07b` | `EDIT_FROM_KF` | `SC01-KF07b.png` | PASS | — | — | Áo đỏ cổ đứng, tóc xõa đúng | Chờ owner |
| 26 | `SC01-KF08a` | `MASTER_KF` | `SC01-KF08a-v5.png` | PASS | — | — | Quý vét than sẫm, Huyền áo dài đỏ xa sau bàn; KHÔNG mũ theo owner chốt 2026-12-29 | Chờ owner |
| 27 | `SC01-KF09a` | `MASTER_KF` | `SC01-KF09a-v2.png` | PASS | — | — | Quý vét than sẫm, bóng áo đỏ khuất rèm; không mũ đúng owner chốt | Chờ owner |
| 28 | `SC01-KF09b` | `EDIT_FROM_KF` | `SC01-KF09b-v2.png` | PASS | — | — | Quý vét than sẫm nhỏ góc phòng, sàn trống không mũ đúng | Chờ owner |
| 29 | `SC01-KF09c` | `NEW_IMG` | `SC01-KF09c.png` | PASS | — | — | Tay áo dài đỏ qua khe rèm lấy vở đúng | Chờ owner |
| 30 | `SC01-KF10a` | `MASTER_KF` | `SC01-KF10a.png` | Minor | DEF-1 | ACCEPT_MINOR | Outfit áo đỏ cổ đứng đúng; mặt Huyền hơi trẻ/ngọt hơn ~24-26t đèn đỏ (ngoài trục outfit, ghi nhận) | Chờ owner |
| 31 | `SC01-KF10b` | `EDIT_FROM_KF` | `SC01-KF10b.png` | Minor | DEF-2 | ACCEPT_MINOR | Áo đỏ cổ đứng đúng; hoa văn gấm trên áo đậm hơn lụa trơn brief | Chờ owner |
| 32 | `SC01-KF11a` | `MASTER_KF` | `SC01-KF11a.png` | PASS | — | — | Huyền áo dài đỏ ngồi bàn, Tôi/Quý vét sẫm đúng | Chờ owner |
| 33 | `SC01-KF11c` | `NEW_IMG` | `SC01-KF11c.png` | PASS | — | — | Tĩnh vật vở + ly rượu, không outfit | Chờ owner |
| 34 | `SC01-KF12a` | `MASTER_KF` | `SC01-KF12a.png` | PASS | — | — | Tay áo vét sẫm mở trang vở đúng | Chờ owner |

## 3. Phiếu sửa `v2+` — `Intent-Lock Diff`

Không có frame Major outfit → không phát hành `REGEN_PACKET`, không gen lại. Intent-Lock dự phòng nếu owner chỉ đạo sửa Minor: KEEP subtext/POV/Z-depth/eye path/light split/eyeline + chuỗi mũ + bỏ mũ từ KF08a; CHANGE chỉ stud nụ tròn/son đỏ/tóc xõa khô tự nhiên, mặt Huyền ~24–26t refer ref-04/06/07 (identity ONLY, cấm copy outfit cổ sâu anchor), Quý board-quy vét than sẫm, Tôi vét sẫm, anti-stage, master 2048 / phụ 1080.

## 4. Lỗi từ brief gốc (`BRIEF_FIX`)

| Frame | Lý do | Đã sửa tại |
| :--- | :--- | :--- |
| KF06a/KF08a/KF09a/KF09b (pilot) | Pilot còn ghi mũ rơi sàn ở KF06a và mũ sàn KF08a/KF09a/KF09b, trái chuỗi mũ + bỏ mũ owner chốt 2026-12-29 đã ghi ở Take SC-01 | Chưa sửa pilot — coordinator tích hợp vào `06`, không chặn take |

## 5. Ký nhận chủ kênh (`Owner visual lock`)
- **Duyệt vào `timeline.json`:** Chưa duyệt — chờ owner duyệt mắt.
- **File loại khỏi timeline (giữ trên đĩa, không dùng):** không đổi so với bảng Take SC-01 hiện hành (`SC01-KF12b-v3.png`, `SC01-KF12c.png` đã loại từ trước).
- **Danh sách take đổi file đợt này:** không có (0 Major, 0 gen lại).

## Vòng khóa ren đỏ cổ V 2026-12-29 — QA độc lập chấm take hiện hành SC-01

> QA section độc lập (không phải producer, không gen/sửa take). Đối chiếu khóa owner 2026-12-29 trong `06_COMIC_PAGE_DIRECTION.md` + `subframes/SC16-20.md`: Huyền SC01+SC16+SC17 áo dài ren ĐỎ cổ V nhỏ hở ngực nhẹ tinh tế (không rẻ/phô), mặt ~24–26 (ref-08 +3 tuổi, vẫn đẹp), cử chỉ phóng khoáng đời, biểu cảm nhẹ không hài/kịch, anti-stage 4 lớp, clean oil da mịn, má/mày/mắt tự nhiên, tay đúng ngón, tỉ lệ, Huyền không cao vượt. Soi từng file 2048×1152 + contact sheet + zoom crop tay cận/cổ áo nghi vấn. Minor giữ (`ACCEPT_MINOR`), Major/Critical liệt kê hướng gen lại. Internal QA không phải owner duyệt. Không commit/push.

**Kết quả SC-01 (16 khung): PASS 2 / Minor 9 / Major 5 / Critical 0.**

| File | QA | Nhận xét / lỗi cụ thể | Fix route |
|---|---|---|---|
| `SC01-KF01a-v2.png` | Minor DEF-1/7 | Ren đỏ + cổ V nhỏ đọc được, 4 lớp (lưng Quý FG → cửa MG → Huyền/phòng đỏ BG), mũ rơi sàn. Mặt nhỏ đọc ~22–23 chưa rõ 24–26, tay đặt bàn hơi cứng/thiếu phóng khoáng | `ACCEPT_MINOR` |
| `SC01-KF01d-v3.png` | Minor DEF-2/8 | Mặt 3/4 ~24 đẹp, ren đỏ rõ; cổ V sâu hơn "nhỏ" một chút (vẫn tinh tế), má ửng cam rõ, tóc bết như ướt | `ACCEPT_MINOR` |
| `SC01-KF02b-v3.png` | **PASS** | Lưng/vai ren đỏ FG, hai người MG, rèm/đèn BG đủ lớp; tay trên bàn/vở hợp lý, biểu cảm nhẹ, 0 chữ | Vào timeline chờ owner |
| `SC01-KF04b-v6.png` | **Major DEF-7** | Góc cao dollhouse nhìn xuống toàn phòng, sàn gạch trống chiếm giữa khung, Huyền nhỏ xa trái — mặt/cổ V không đọc, hai người nhỏ phải; stage/sơ đồ phòng hơn điện ảnh, tỉ lệ người bị thu nhỏ | `REGEN_PACKET`: hạ máy ngang/chếch thấp, FG rèm/vai che 1/4–1/3, Huyền MG đủ lớn đọc mặt+V, Quý/Tôi lệch trục Z, bỏ sàn trống trung tâm; không đính ảnh lỗi làm ref |
| `SC01-KF04c-v2.png` | Minor DEF-8/7 | Cổ V nhỏ + ren đỏ đạt, mặt ~23–24; mảng má cam do đèn hơi gắt, nền rèm phẳng ít lớp (close-up) | `ACCEPT_MINOR` |
| `SC01-KF02_BLK-v2.png` | Minor DEF-1/2 | Mặt đọc ~22 trẻ hơn khóa, cổ V bị tóc/bóng che không đọc, nền đen phẳng; má ửng, biểu cảm nhẹ | `ACCEPT_MINOR`, owner quyết nếu khung đen chủ ý |
| `SC01-KF06a-v5.png` | Minor DEF-1/7 | Cổ V nhỏ, cửa/rèm/ly FG đủ lớp, Huyền không cao vượt; mặt nhỏ ~22–23, Quý ngạc nhiên hơi kịch, guốc đọc như sandal lạ | `ACCEPT_MINOR` |
| `SC01-KF06b-v2.png` | **Major DEF-2** | Close-up đẹp mặt ~24 nhưng **cổ đứng cao kín, không có cổ V hở nhẹ** — trái thẳng khóa owner 2026-12-29 (khóa cũ cổ đứng đã bị thắng) | `REGEN_PACKET`/`REGIONAL_INPAINT` vùng cổ-ngực: ren đỏ cổ V nhỏ hở nhẹ tinh tế, giữ mặt/tóc/son/stud, tóc vén một bên để V đọc rõ |
| `SC01-KF07a-v2.png` | **Major DEF-2** | Zoom cổ: **cổ đứng + khe hở nhỏ dọc**, không phải cổ V nhỏ; mặt ~24, da mịn, biểu cảm nhẹ đạt | Như KF06b-v2: gen/inpaint cổ thành V nhỏ, giữ nguyên mặt |
| `SC01-KF07b-v2.png` | Minor DEF-1 | Cổ V rõ tinh tế, vai mờ FG + rèm/đèn BG; mặt ~23 hơi trẻ, má ửng nhẹ | `ACCEPT_MINOR` |
| `SC01-KF08a-v6.png` | **Major DEF-7** | Wide stage: Quý trái, Huyền nhỏ xa phải, sàn trống giữa, mặt/cổ V Huyền không đọc; hai người hai đầu như sân khấu dù có bàn/ly FG | `REGEN_PACKET`: đưa Huyền MG đủ lớn một phía lệch trục, FG che khuất thật, Quý OTS/lệch sâu, bỏ khoảng sàn trống đối xứng |
| `SC01-KF09a-v3.png` | **Major DEF-7** | **Copy gần nguyên KF08a-v6** (cùng phòng, vị trí/tư thế Quý, bàn+ly FG, đèn/rèm), chỉ Huyền quay lưng ở rèm xa phải; stage + trùng bố cục liên tiếp | `REGEN_PACKET` bố cục khác hẳn KF08a: cận/trung Huyền kéo rèm hoặc OTS qua vai Quý, 4 lớp, mặt/V đọc được |
| `SC01-KF09c-v2.png` | Minor DEF-3/2 | Zoom tay: tay phải ngón cái+trỏ kẹp dây vở, ngón còn lại cuộn sau hợp lý; tay trái cái/trỏ/giữa giữ mép vở, không thừa ngón. Ống tay ren loe chuông rộng hơn áo ôm | `ACCEPT_MINOR` |
| `SC01-KF10a-v2.png` | **PASS** | Cổ V rõ tinh tế, mặt ~24, tay trên vở đúng ngón, FG lưng người → Huyền MG → người/rèm BG, phóng khoáng ngồi bàn | Vào timeline chờ owner |
| `SC01-KF10b-v2.png` | Minor DEF-1/7 | Cổ V nhỏ đạt, mặt ~23, close-up nền ít lớp, má/son hơi đậm | `ACCEPT_MINOR` |
| `SC01-KF11a-v2.png` | Minor DEF-1 | Cổ V rõ, 4 lớp bàn/ly FG → Huyền → người BG, tay đúng; mặt trẻ ~22–23 chưa rõ +3 | `ACCEPT_MINOR` |

**Systemic SC-01:** (1) Cổ đứng cũ còn sót ở close-up KF06b/KF07a — packet regen phải khóa "small V-neckline, no mandarin collar" và vén tóc khỏi ngực. (2) Wide KF04b/KF08a/KF09a stage/dollhouse + copy bố cục. (3) Mặt trẻ ~22–23 ở khung xa/nhỏ (KF01a/KF06a/KF11a) — tuổi +3 chỉ đọc rõ ở close-up.

## Vòng gen lại sửa Major 2026-12-29 (tối) — QA độc lập chấm 5 file SC-01

> QA section độc lập (không phải producer, không gen/sửa take/commit). Soi full-size 2048×1152 từng file + zoom crop tay focal (KF04b/KF08a/KF09a), đối chiếu khóa owner 2026-12-29 trong `06` (Huyền ren đỏ cổ V nhỏ hở nhẹ tinh tế, mặt ~24–26 già hơn ~3, phóng khoáng đời, biểu cảm nhẹ, anti-stage 4 lớp) + bỏ mũ từ KF08a. Internal QA không phải owner duyệt.

**Kết quả SC-01 vòng này: PASS 1 / Minor 3 / Major 1 / Critical 0.**

| File | QA | Fix Check | Director-Intent Regression + lỗi cụ thể | Fix route |
|---|---|---|---|---|
| `SC01-KF04b-v7.png` | Minor DEF-7/1 | Hết dollhouse/stage v6: máy ngang eo, FG rèm+ly rượu mờ che ~1/3 trái → MG Huyền lớn đọc mặt/cổ V ren đỏ/tay ren → BG cửa/tranh → far Quý+Tôi sau bàn có vở; lệch trục Z, khoảng gạch ngăn hai phía còn nhưng không trống trung tâm | Mặt Huyền ~24, biểu cảm nhẹ, mắt hướng hai người; zoom tay trên ghế đủ 4 ngón + đầu ngón cái, ngón hơi dài. Minor: người đứng sau bàn miệng há ngạc nhiên hơi kịch/hài, tóc Huyền sợi ướt, tranh tường bóng người mờ | `ACCEPT_MINOR`, chờ owner duyệt |
| `SC01-KF06b-v3.png` | **PASS** | Hết cổ đứng v2: cổ V nhỏ ren đỏ rõ, tóc vén khỏi ngực, tay ren xuyên nhẹ, stud nụ nhỏ | Mặt ~24–26, da mịn matte, mắt khô hướng Quý, biểu cảm nhẹ không kịch; FG rèm tối trái → MG chân dung → BG rèm đỏ/đèn bokeh + khe teal, light split đỏ một bên mặt | Vào timeline chờ owner duyệt |
| `SC01-KF07a-v3.png` | Minor DEF-1/2 | Hết cổ đứng/khe dọc v2: cổ V nhỏ ren đỏ đọc rõ, tóc không che V | OTS vai/đầu mờ FG phải → Huyền MG → rèm/đèn BG; khóe môi nhếch mệt nhẹ, mắt hướng Quý. Minor: mặt đọc ~22–24 trẻ hơn khóa 24–26, kẻ mắt cánh hơi hiện đại/đậm, stud đọc hạt ngọc lớn hơn nụ vàng nhỏ | `ACCEPT_MINOR`, chờ owner duyệt |
| `SC01-KF08a-v7.png` | **Major DEF-3** | Hết stage đối xứng/sàn trống v6 + **không mũ** đúng chốt owner: FG ghế+ly mờ → MG bàn chéo/Quý lớn phải tay buông → BG Huyền ren đỏ nhỏ xa rèm đỏ, lệch trục Z mạnh | **Regression tay:** zoom hai tay Quý buông tiền cảnh — ngón cái tách nhưng 4 ngón còn lại dính thành khối 2 chạc kiểu móng vuốt cả hai tay, anatomy hỏng ở chủ thể lớn. Thêm Minor: nghiêng Dutch-tilt rất mạnh, mặt bàn hoa văn xanh đọc như gạch sàn, Huyền xa mặt/cổ V không đọc (chấp nhận được cho beat Quý khựng) | `REGIONAL_INPAINT` chỉ hai tay Quý đủ 5 ngón buông tự nhiên, giữ nguyên bố cục/không mũ; hoặc `REGEN_PACKET` nếu inpaint hỏng tay. Chưa vào timeline |
| `SC01-KF09a-v4.png` | Minor DEF-3/6 | Hết copy KF08a v3 + **không mũ**: cận/trung lưng Huyền lớn trái kéo rèm, bố cục khác hẳn KF08a-v7 | Huyền quay lưng khuất mặt đúng withhold, ren đỏ tay xuyên, rèm chéo FG/MG → ly rượu MG → Quý nhỏ BG phải nhìn rèm; zoom tay kéo rèm 4 ngón bám vải, ngón cái khuất sau rèm thuyết phục. Minor: tay/cổ tay hơi lớn dài, tóc xõa rất dày sợi ướt | `ACCEPT_MINOR`, chờ owner duyệt |

**Systemic vòng này:** cổ V ren đỏ + anti-stage đã sửa đạt ở 4/5; lỗi còn lại là tay nam tiền cảnh dính ngón (KF08a) — packet/inpaint phải khóa đếm ngón tay buông, QA zoom trước khi trình.

## QA độc lập `SC01-KF08a-v8.png` — 2026-12-29 (tối)

> QA section độc lập (không phải producer, không gen/sửa take/commit). Soi full-size 2048×1152 + zoom crop 3× hai tay Quý và Huyền xa, đối chiếu brief `SC01-KF08a` trong `06` + khóa owner 2026-12-29 (bỏ mũ từ `KF08a`, anti-stage 4 lớp, Huyền xa ren đỏ cổ V; khóa owner thắng dòng brief pilot còn ghi mũ trên sàn). Internal QA không phải owner duyệt.

| File | QA | Fix Check | Director-Intent Regression + lỗi cụ thể | Fix route |
|---|---|---|---|---|
| `SC01-KF08a-v8.png` | Minor DEF-3/2 | **Hết Major tay dính ngón của v7:** zoom đếm ngón — tay phải Quý (bên trái khung) đủ 5 ngón tách (cái ngắn phía trong + trỏ/giữa/áp út/út dài buông trước đùi), tay trái đủ 5 ngón tách (cái tách trái + 4 ngón buông, đầu ngón út tách rõ mép phải); không thừa/thiếu/dính khối móng vuốt. **Không mũ** bất cứ đâu (đầu Quý, sàn gạch, bàn, ghế FG) đúng khóa owner | Anti-stage 4 lớp đạt: FG lưng ghế tối + ly mờ che ~1/4 trái dưới → MG Quý lớn lệch trục vét than sẫm, hai tay buông khựng, mặt ~24–26 hụt hẫng hướng Huyền → near-BG bàn chéo + ly/đèn ngăn đôi → far-BG Huyền nhỏ xa phải ren đỏ cổ V đọc được khi zoom, tóc đen xõa, rèm đỏ + cửa sổ mưa xanh lạnh; khoảng gạch trống + bàn làm vật ngăn thay mũ, eye path ghế → tay/mặt Quý → bàn chéo → Huyền. Minor còn lại: ngón tay Quý hơi dài/gân guốc và impasto tay/tường nặng hơn matte mịn lý tưởng (đọc ổn ở full frame); váy Huyền xa xòe sàn hơi giống đầm dạ hội, xẻ tà/quần áo dài không đọc ở khoảng cách này, mặt nhỏ xa không kiểm identity/tuổi được — chấp nhận cho beat Quý khựng, owner quyết gu | `ACCEPT_MINOR`, chờ owner duyệt; không gen lại vì Minor này |

## Producer log — update identity đèn đỏ 2026-12-29 (chưa QA độc lập, chưa PASS)

Identity chính: ảnh mẫu owner `~/workspace/user/media_library/image/image-56f1cc52.png` (Huyền lúc đó luôn; không copy tóc ướt/khuyên giọt/bố cục dọc, giữ tóc khô xõa + khuyên nụ tròn vàng nhỏ). Dấu vết thời gian rất nhẹ: mí hơi mệt, quầng cực nhẹ, má còn đầy, không già/nặng. Áo dài ren đỏ ôm eo cổ V nhỏ hở nhẹ, tay ren xuyên nhẹ; cử chỉ phóng khoáng đời, biểu cảm nhẹ tinh tế, anti-stage, 4 lớp FG mờ/MG/near BG/far BG, clean cinematic impressionist oil, 1920×1080 PNG. REGEN_PACKET từ brief 06/subframes, KHÔNG dùng ảnh cũ/fail làm refer (chỉ ảnh mẫu + board Quý/Người dẫn khi có nam). Producer tự soi contact sheet, KHÔNG tự PASS — chờ image-qa độc lập + owner duyệt. Chưa commit/push.

File mới vào take (12): `SC01-KF01a-v3.png`, `SC01-KF01d-v4.png`, `SC01-KF04b-v8.png`, `SC01-KF04c-v3.png`, `SC01-KF02_BLK-v3.png`, `SC01-KF06a-v6.png`, `SC01-KF06b-v4.png`, `SC01-KF07a-v4.png`, `SC01-KF07b-v3.png`, `SC01-KF10a-v3.png`, `SC01-KF10b-v3.png`, `SC01-KF11a-v3.png`.

Giữ nguyên: `KF02b-v3` lưng Huyền; `KF08a-v8` Huyền xa rất nhỏ không đọc mặt; `KF09a-v4` quay lưng kéo rèm; `KF09c-v2` torso/tay không mặt; còn lại không Huyền/torso mặt. Producer lưu ý cho QA: `KF06a-v6` vật Quý cầm đọc như sách/hộp hơn mũ — QA kiểm chuỗi mũ `KF05a→KF06a→KF06c`.

## QA độc lập — update identity đèn đỏ 2026-12-29 (12 khung SC-01, section image-qa riêng, không phải producer)

> Mở full-size từng khung + zoom-crop tay/khuyên; đối chiếu identity chính `image-56f1cc52.png` (mặt mẫu = Huyền lúc đó), khóa 06: dấu vết rất nhẹ không già/nặng, áo dài ren đỏ cổ V nhỏ hở nhẹ, khuyên nụ tròn vàng nhỏ (không copy tóc ướt/khuyên giọt của mẫu), anti-stage 4 lớp. **SC-01: PASS 1 / Minor 10 / Major 1 / Critical 0.** Chưa owner-approved, không commit/push.

| File | QA | Nhận xét (Fix Check + Director-Intent Regression) | Fix route |
|---|---|---|---|
| `SC01-KF01a-v3.png` | Minor DEF-2/1 | Mặt nhỏ đúng họ mẫu, trẻ, V nhỏ ren đỏ, stud; 4 lớp vai Quý/cửa FG → Huyền MG → phòng đèn near BG → hành lang teal far BG. Quý FG áo sơ mi sáng thay vét than sẫm; mặt Huyền nhỏ nên identity đọc vừa | `ACCEPT_MINOR` |
| `SC01-KF01d-v4.png` | Minor DEF-2/3/8 | Mặt cận đúng mẫu (oval mềm, má đầy, mày mềm, quầng cực nhẹ, không già), stud; zoom tay 4 ngón + ngón cái khuất hợp lý nhưng da tay sần/già hơn mặt; V sâu hơn "nhỏ" một chút, tóc sợi bết như ướt | `ACCEPT_MINOR` |
| `SC01-KF04b-v8.png` | **PASS** | Mặt 3/4 đúng mẫu trẻ đẹp dấu vết nhẹ, ren đỏ V nhỏ, stud; zoom hai tay đủ ngón hợp lý; FG rèm mờ → Huyền MG → khách near BG → hành lang far BG, anti-stage | Chờ owner duyệt |
| `SC01-KF04c-v3.png` | Minor DEF-7/2 | Mặt đúng mẫu, zoom khuyên một hạt stud vàng; FG rèm đỏ chiếm ~45% khung hơi nặng, V đọc thành khe sâu sau tóc | `ACCEPT_MINOR` |
| `SC01-KF02_BLK-v3.png` | Minor DEF-2/7 | Mặt đúng mẫu, quầng/mệt nhẹ vẫn trẻ; zoom tay 4 ngón cuộn hợp lý; V khe sâu tới ngực (sâu hơn khóa V nhỏ), nền đen phải phẳng — lớp far chỉ vệt đèn mờ, 4 lớp yếu nhất batch | `ACCEPT_MINOR`, owner quyết khung đen chủ ý |
| `SC01-KF06a-v6.png` | **Major DEF-4/2** | **Chuỗi mũ ĐẠT:** Quý cầm fedora sẫm rõ trên gối/tay (không phải sách/hộp như producer lo), nối KF06c-v3 mũ trượt ở gối/ghế cùng dáng fedora. **Nhưng ngoài cửa sáng ban ngày xanh + vệt nắng trên sàn** trái mạch đèn đỏ ban đêm SC-01; Huyền đứng trong sáng ngày, áo đọc satin thêu vàng tay lỡ hơn ren, khuyên có giọt nhỏ. Mặt đúng mẫu, V nhỏ | `REGEN_PACKET`: giữ bố cục/mũ trong tay Quý, đổi ngoài cửa thành đêm teal đèn đỏ, ren đỏ tay dài, stud; không đính v6 làm refer layout sáng ngày |
| `SC01-KF06b-v4.png` | Minor DEF-2/3 | Mặt đúng mẫu nhẹ, stud; zoom tay 4 ngón ngón cái khuất dưới bàn, da tay sần; V sâu tới khe ngực hơn khóa nhỏ; 4 lớp rèm FG → Huyền → đèn/ghế → khách xa | `ACCEPT_MINOR` |
| `SC01-KF07a-v4.png` | Minor DEF-2/7 | Mặt đúng mẫu, biểu cảm nhẹ, stud; zoom tay 4 ngón hợp lý da sần; V sâu lộ khe ngực; khung OTS trung cảnh sáng đều, chưa có chiaroscuro nửa mặt như brief 06 KF07a | `ACCEPT_MINOR` / owner quyết nếu bắt brief nửa mặt |
| `SC01-KF07b-v3.png` | Minor DEF-2/8 | Mặt cận đúng mẫu nhất batch, dấu vết rất nhẹ, stud; tay áo satin thêu vàng ít ren, V khe sâu, tóc bết sợi như ướt (copy nét mẫu) | `ACCEPT_MINOR` |
| `SC01-KF10a-v3.png` | Minor DEF-2 | Mặt đúng mẫu, stud; zoom tay trên bàn 4 ngón + cái khuất mép bàn hợp lý; V khe sâu; 4 lớp lưng Quý FG → Huyền → rèm/người near → cửa far | `ACCEPT_MINOR` |
| `SC01-KF10b-v3.png` | Minor DEF-2 | Mặt đúng mẫu nhẹ, V nhỏ đạt, 4 lớp đèn/vở FG mờ → Huyền → rèm near → phố đèn far; khuyên đọc hai chấm vàng nhỏ thay một stud | `ACCEPT_MINOR` |
| `SC01-KF11a-v3.png` | Minor DEF-2 | Mặt đúng mẫu, stud hai tai; zoom hai tay đan đủ ngón hợp lý; Quý FG áo trắng (lệch vét than), V sâu hơn nhỏ; 4 lớp OTS/bàn → Huyền → phòng near → cửa far | `ACCEPT_MINOR` |

**Systemic SC-01:** (1) tóc sợi bết như ướt lan nhiều khung (copy tóc mẫu, khóa là tóc khô xõa) — Minor, packet sau khóa dry loose hair. (2) V thường sâu thành khe tới ngực thay V nhỏ nông — Minor theo tiền lệ vòng ren đỏ, trừ khi owner siết. (3) da tay sần/già hơn mặt ở cận tay. Identity/dấu vết nhẹ: đạt toàn batch, không khung già/nặng.

## Producer log — sửa Major KF06a-v6 2026-12-29 (chưa QA độc lập, chưa PASS)

Intent-Lock Diff: KEEP bố cục Quý ngồi trái cầm fedora trên gối/tay, Huyền đứng cửa phải, chuỗi mũ KF05a→KF06a→KF06c, 4 lớp anti-stage; CHANGE ngoài cửa sáng ban ngày → đêm teal đèn đỏ, áo satin thêu vàng tay lỡ → áo dài ren đỏ tay ren dài tới cổ tay, khuyên giọt → stud nụ tròn vàng nhỏ một hạt, V nhỏ nông, tóc khô xõa. Identity chính `image-56f1cc52.png` (không copy tóc ướt/khuyên giọt), dấu vết rất nhẹ không già/nặng; REGEN_PACKET không đính v6 làm refer. **Kết quả: request gen bị safety check chặn, producer không retry vòng — chưa có file mới, take giữ `SC01-KF06a-v6.png`, chờ owner/QA quyết.** Chưa commit/push.

## Owner chọn A/B đèn đỏ — 2026-12-29

A = trước update identity, B = mặt Huyền mới theo ảnh mẫu. Owner chọn theo thứ tự trình; take trong `06_COMIC_PAGE_DIRECTION.md` đã cập nhật, bản không chọn ngoài timeline giữ file không xóa:

- SC01-KF01a: **B** — `SC01-KF01a-v3.png`
- SC01-KF01d: **A** — `SC01-KF01d-v3.png`
- SC01-KF04b: **B** — `SC01-KF04b-v8.png`
- SC01-KF04c: **A** — `SC01-KF04c-v2.png`
- SC01-KF02_BLK: **A** — `SC01-KF02_BLK-v2.png`
- SC01-KF06a: **B** — `SC01-KF06a-v6.png`
- SC01-KF06b: **A** — `SC01-KF06b-v3.png`
- SC01-KF07a: **A** — `SC01-KF07a-v3.png`
- SC01-KF07b: **B** — `SC01-KF07b-v3.png`
- SC01-KF10a: **A** — `SC01-KF10a-v2.png`
- SC01-KF10b: **A** — `SC01-KF10b-v2.png`
- SC01-KF11a: **A** — `SC01-KF11a-v2.png`
