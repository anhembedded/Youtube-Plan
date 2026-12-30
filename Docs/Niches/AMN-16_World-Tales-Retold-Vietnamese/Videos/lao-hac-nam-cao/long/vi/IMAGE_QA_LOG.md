# Image QA Log — `SC01` (Pilot) · *Lão Hạc* (`2026-12-29`)
<!-- SCHEMA: IMAGE_QA_LOG_V1 -->
<!-- REQUIRED: EPISODE, SCENE, REVIEWER_CONTEXT, SOURCE_SPEC, TAKE_DIR, VERDICT -->

- **Tập / Cảnh:** `lao-hac-nam-cao` (`AMN-16`, `long/vi`) · **`SC01` — Cụ Hạc không còn nữa rồi (Pilot)**
- **Nguồn đối chiếu khóa (`1:1`):** [`06_COMIC_PAGE_DIRECTION.md`](06_COMIC_PAGE_DIRECTION.md) + [`subframes/SC01-24.md`](subframes/SC01-24.md) + [`BRIEF-SC01.md`](BRIEF-SC01.md) + [`RETRO-IMAGE-DIRECTION.md`](RETRO-IMAGE-DIRECTION.md) + [`../../assets/anchors/README.md`](../../assets/anchors/README.md)
- **Thư mục take:** `images/sc01-YYYYMMDD/` *(chưa tạo — chờ chủ dự án tạo anchor đợt 1 & gen pilot `4` ảnh `SC01`)*
- **Bối cảnh reviewer:** `Phiên độc lập — KHÔNG phải người/session đã gen lô này`
- **Kết luận lô:** **`CHƯA CHẤM — CHỜ ẢNH TAKE`** · `PASS: 0` · `Minor: 0` · `Major: 0` · `Critical: 0` · **Chờ chủ kênh duyệt cuối:** `Chưa duyệt`

> **Quy tắc chốt:** Mọi `Critical` / `Major` đều **chặn** chưa cho vào `timeline.json`. **`DEF-8` da sần = `REGEN_3REF`** (cấm vá bằng blur/filter/renderer). Khi chấm `SC01` của *Lão Hạc*, soi thêm **`4` khóa đặc thù `RETRO-IMAGE-DIRECTION.md`**: (a) nhà tranh vách đất & cổng tre (không đô thị hóa từ `BP-06`), (b) áo cánh nâu sồng cúc vải + quần lá tọa (không `áo bà ba`/cúc nhựa), (c) không lộ Lão Hạc trong khung hiện tại `SC01`, (d) `[NO-HUMOR ZONE]` nghiêm tĩnh.

## 1. Bảng chấm từng frame (`4` ảnh tạo mới `SC01`)

| # | Frame | Tầng | File take | Mức cao nhất | Mã lỗi (`DEF-1..8`) | Fix route | Ghi chú ngắn (thấy gì ở 100%) | Trạng thái |
| ---: | :--- | :---: | :--- | :---: | :--- | :--- | :--- | :---: |
| 1 | `SC01-KF01a` | `MASTER_KF` *(Hero `2.5D`)* | `SC01-KF01a.png` | `CHỜ` | `—` | `—` | Kiểm FG chén trà bốc khói, cổng tre bật mở, Binh Tư mặt tái, ông giáo khựng lại | `Chờ take` |
| 2 | `SC01-KF02a` | `EDIT_FROM_KF` | `SC01-KF02a.png` | `CHỜ` | `—` | `—` | Kiểm OTS/MCU phản ứng, đúng mặt ông giáo & Binh Tư theo anchor | `Chờ take` |
| 3 | `SC01-KF03a` | `NEW_IMG` | `SC01-KF03a.png` | `CHỜ` | `—` | `—` | Kiểm cận chén trà sành chao sóng + bàn tay 5 ngón mượt matte | `Chờ take` |
| 4 | `SC01-KF04a` | `NEW_IMG` | `SC01-KF04a.png` | `CHỜ` | `—` | `—` | Kiểm góc thu/lia ngược sân vắng nắng sớm lạnh, 0 lộ Lão Hạc | `Chờ take` |

*(Ghi chú: `SC01-KF01b`, `SC01-KF02b`, `SC01-KF03b`, `SC01-KF04b` là `4` nhịp `0 gen` — `VIDKIT_REFRAME` / `HOLD` kế thừa trực tiếp từ `a` tương ứng.)*

## 2. Phiếu sửa `v2+` — `Intent-Lock Diff` & Kiểm hồi quy 2 trục

*(Trống — điền khi có frame cần gen lại `v2+`.)*

## 3. Lỗi từ brief gốc (`BRIEF_FIX` — trả ngược `visual-director`)

| Frame | Lý do `BRIEF_FIX` | Đã sửa tại |
| :--- | :--- | :--- |
| `—` | `—` | `—` |

## 4. Ký nhận chủ kênh (`Owner visual lock`)
- **Duyệt vào `timeline.json`:** `Chưa duyệt`
- **File loại khỏi timeline (giữ trên đĩa, không dùng):** `Chưa có`

## 5. Lỗi QC sót do owner bắt (2026-12-29)

- **Frame:** `SC01-KF03a` macro chén trà — owner bắt lỗi tay sai giải phẫu: hai bàn tay dính/chồng ngón vào nhau. QC vòng cuối chấm `PASS` cho khung này là **sót lỗi** (DEF-3 anatomy/hands).
- **Khắc phục:** gen lại `REGEN_PACKET` (không đính khung lỗi) khóa một bàn tay / đúng 5 ngón tách rõ; producer crop zoom vùng tay đếm ngón từng bản, bản sai tay loại ngay. Khóa tay đã ghi vào `BRIEF-SC01.md`.
- **Rule từ nay:** mọi khung macro/cận tay bắt buộc crop zoom vùng tay và đếm ngón + kiểm khớp trước khi chấm PASS/trình owner; chấm full-frame không đủ cho macro tay.

## 6. Take SC02–SC04 (producer gen 2026-12-29, chờ image-qa độc lập)

Owner chốt batch SC02–SC04 theo `06` + `subframes/SC01-24.md`; chỉ gen khung `a` (`MASTER_KF`/`NEW_IMG`/`EDIT_FROM_KF`), không gen `VIDKIT_REFRAME`/`HOLD`. Chuẩn pilot SC01 v3: candid lệch trục, 4 lớp sâu, không kịch/sân khấu. Boards mới cắt: `assets/anchors/boards/lao-hac-bust.png`, `lao-hac-daily.png`, `cau-vang-sitting.png`, `cau-vang-standing.png`. Producer tự kiểm full-size + zoom tay/mặt/chó; **chưa PASS** — chờ QA section riêng chấm DEF-1..8 rồi owner duyệt.

| Frame | Tầng | File take | Px / MiB | Lần gen | Defect producer ghi nhận | Trạng thái |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- |
| `SC02-KF01a` | `MASTER_KF` | `images/sc02-20261229/SC02-KF01a.png` | 2560×1440 / 5.96 | 1 | Cúc áo lão hơi giống cúc chéo ngang; BG xa hẹp | Chờ QA |
| `SC02-KF02a` | `EDIT_FROM_KF` | `images/sc02-20261229/SC02-KF02a.png` | 2560×1440 / 3.97 | 1 | Cúc hơi cúc chéo; mặt lão hơi sáng/trẻ hơn master | Chờ QA |
| `SC02-KF03a` | `NEW_IMG` | `images/sc02-20261229/SC02-KF03a.png` | 2560×1440 / 4.35 | 1 | Macro tay vuốt chó; ngón út/áp út chồng khó đếm tách bạch | Chờ QA |
| `SC02-KF04a` | `NEW_IMG` | `images/sc02-20261229/SC02-KF04a.png` | 2560×1440 / 6.08 | 1 | Tay phải ông giáo co nắm ngón dính khi zoom; ông giáo trông ~40 | Chờ QA |
| `SC02-KF05a` | `NEW_IMG` | `images/sc02-20261229/SC02-KF05a.png` | 2560×1440 / 5.88 | 1 | Đuôi chó cong xuống chưa cuộn tôm rõ; hai nhà đọc như dãy hai mái | Chờ QA |
| `SC03-KF01a` | `MASTER_KF` | `images/sc03-20261229/SC03-KF01a.png` | 2560×1440 / 6.30 | 2 | Lần 1 ngược bát đầu cá/muối vừng, đã edit hoán đổi; cúc hơi khuy tàu ở zoom | Chờ QA |
| `SC03-KF02a` | `EDIT_FROM_KF` | `images/sc03-20261229/SC03-KF02a.png` | 2560×1440 / 4.30 | 1 | Không defect nặng thấy được | Chờ QA |
| `SC03-KF03a` | `NEW_IMG` | `images/sc03-20261229/SC03-KF03a.png` | 2560×1440 / 5.66 | 1 | Bố cục hơi frontal hơn hai khung kia | Chờ QA |
| `SC04-KF01a` | `MASTER_KF` | `images/sc04-20261229/SC04-KF01a.png` | 2560×1440 / 5.89 | 1 | Ông giáo khoanh tay hơi tĩnh; bát xám hơi giống kim loại | Chờ QA |
| `SC04-KF02a` | `EDIT_FROM_KF` | `images/sc04-20261229/SC04-KF02a.png` | 2560×1440 / 4.09 | 1 | Tay trái cầm bát rõ 2 ngón; cúc đọc hơi khuy ngang | Chờ QA |
| `SC04-KF03a` | `NEW_IMG` | `images/sc04-20261229/SC04-KF03a.png` | 2560×1440 / 6.02 | 1 | Ông giáo lặp pose khoanh tay, mặt nhỏ identity yếu ở wide | Chờ QA |

## 7. Sửa 6 khung Major SC02–SC04 theo QA độc lập (producer, 2026-12-29)

Lỗi hệ thống: anchor #01 + boards `lao-hac-bust/daily` vẽ khuy tàu ngang (Chinese frog buttons); khóa đúng cúc vải tết DỌC trên nẹp cựa gà. Đã sửa gốc trước: `01-lao-hac-identity-stages.png` (2 lượt inpaint, zoom kiểm sạch khuy ngang cả 4 pose), `boards/lao-hac-bust.png` + `lao-hac-daily.png` (1 lượt/board, cúc dọc rõ; bust cổ áo đóng cao hơn gốc một chút). Negative lock `no Chinese frog buttons, no horizontal toggle closures, vertical cloth-knot buttons only` đã ghi vào `RETRO-IMAGE-DIRECTION.md` §2.1. Bài học prompt: model bám liên tưởng "cúc vải tết = khuy tàu"; chỉ bỏ thanh ngang khi tả hàng cúc nhỏ dọc đều + đính board đã sửa làm ref nẹp. **Chưa PASS** — chờ image-qa độc lập chấm lại + owner duyệt. Không commit/push.

| Frame | Route | Lần gen | Kết quả tự kiểm zoom | Defect còn lại |
| :--- | :--- | ---: | :--- | :--- |
| `SC02-KF02a` | `REGIONAL_INPAINT` | 1 | Nẹp thành cột 5 cúc dọc; mặt lão già/khắc khổ hơn, bớt sáng/trẻ, identity giữ | 2 vệt may ngang mờ ở mức cúc giữa (zoom mới thấy) |
| `SC02-KF04a` | `REGIONAL_INPAINT` (+board ông giáo) | 1 | Tay phải mở buông, đếm đủ 5 ngón tách; mặt ông giáo trẻ về ~28–32 khớp board | Ngón hơi dài; tuổi hơi dưới dải 30–35 |
| `SC03-KF01a` | `REGIONAL_INPAINT` | 1 | Nẹp cúc dọc, hết khuy ngang; ông giáo mép phải ~30–35 hết cười tươi; hai bát giữ nguyên vị trí (muối vừng lão / đầu cá chó) | Cúc hơi nhiều/dày (~10) thay vì 5–6 thưa |
| `SC03-KF02a` | `REGIONAL_INPAINT` (+board lão) | 2 | Lượt 1 model vẫn vẽ khuy ngang rõ hơn gốc, không ghi đè; lượt 2 đính board đã sửa → hàng cúc nhỏ dọc sạch khuy ngang, bát/chó/mặt giữ nguyên | Cúc dọc hơi dày |
| `SC04-KF01a` | `REGEN_PACKET` (không đính khung lỗi) | 3 | Phá tam giác kịch: ông giáo dở bước qua cổng profile, không khoanh tay tựa cột; 4 lớp (rào/chum mờ → lão cầm bát sành → Cậu Vàng đuôi tôm → nhà tranh/lũy tre); tay cầm bát đủ 5 ngón; cúc dọc | Vệt ngang li ti trên vài cúc khi zoom sát; nan rào L1 hơi nét/to |
| `SC04-KF02a` | `REGIONAL_INPAINT` (+board lão lượt 2) | 2 | Ngực cài kín, bát kim loại xám → bát sành nâu, grip đủ ngón; lượt 2 sửa nẹp + hạ cổ cao kiểu tàu → cổ tròn thấp + cúc dọc sạch khuy ngang | — |

Preview chống cache: `~/workspace/your_files/<mã>-fix-20261229.png` cho cả 6 khung; file gốc ghi đè đúng `images/sc0X-20261229/`, 2560×1440 PNG <50 MiB.

## 8. Sửa nốt vạch ngang nẹp áo SC02-KF02a + SC04-KF01a (producer, 2026-12-29)

QA độc lập bắt cả hai khung còn vạch ngang tàn dư khuy tàu trên nẹp áo Lão Hạc khi zoom. `SC02-KF02a`: `REGIONAL_INPAINT` vùng nẹp (crop ngực + board `lao-hac-bust` đã sạch làm ref, 1 lượt) rồi ghép feather về khung gốc — zoom kiểm: vải nâu liền mạch, 5 cúc vải tết nhỏ dọc thưa, sạch hẳn vạch ngang. `SC04-KF01a`: crop inpaint bị model zoom lệch khung nên chuyển inpaint toàn khung đính board nẹp (1 lượt ghi đè; 2 lượt crop thử trước không dùng) — zoom kiểm nẹp cúc dọc sạch vạch ngang, bát sành thu nhỏ vừa tay hết dáng chậu, đuôi Cậu Vàng cuộn tôm tròn trên lưng rõ, giữ bố cục 4 lớp + ông giáo dở bước qua cổng. Preview chống cache `~/workspace/your_files/SC02-KF02a-fix2-20261229.png` + `SC04-KF01a-fix2-20261229.png` (md5 khớp gốc, 2560×1440 PNG <50 MiB). **Chưa PASS** — chờ image-qa độc lập chấm lại. Không commit/push.

## 9. Gen lại 7 khung kịch/thiếu 4 lớp SC02–SC04 (producer, 2026-12-29)

Owner + QA gắt: nhiều cảnh kịch tam giác, không có 4 lớp thật. REGEN_PACKET 7 khung, không đính khung lỗi làm ref bố cục; refs BP-06 style-only + boards (cúc dọc sạch) + mốc SC01-KF01a khi cần. Khóa cứng: tiền cảnh occlusion mờ thật 1/4–1/3 khung, 4 lớp tách scale+nét mờ+sáng, cấm tam giác/frontal/nhìn máy/xòe tay giảng, khoảnh khắc đời dở dang, một người cắt mép/nhỏ xa, sáng dịu bớt vàng bão hòa. Giữ nguyên 4 khung đạt SC02-KF03a/05a, SC03-KF03a, SC04-KF03a. **Chưa PASS** — chờ image-qa độc lập + owner duyệt. Không commit/push.

| Frame | Lần gen | File | Tự kiểm 4 lớp / hết kịch | Defect còn lại |
| :--- | ---: | :--- | :--- | :--- |
| SC02-KF01a | 1 | 2560×1440 / 4.97 MiB | Nan cổng mờ 1/3 trái → lão lệch phải chõng cúi việc + chó quay lưng → hiên/chum → ông giáo nhỏ cổng sau + sương tre | Đuôi chó duỗi chưa rõ tôm; ngón chìm trong rơm không đếm rõ |
| SC02-KF02a | 2 | 2560×1440 / 5.05 MiB | Vai gáy ông giáo mờ 1/3 phải → lão 3/4 vuốt chạm đầu chó, đuôi tôm rõ → hiên tối → tre sương trái | Một ngón khuất sau đầu chó; cười nhẹ kín |
| SC02-KF04a | 1 | 2560×1440 / 5.25 MiB | Lưng/tai/đuôi chó mờ dải dưới → ông giáo lệch trái bước dở cúi → lão nhỏ hiên phải → sương tre | Sơ mi ông giáo hơi dài/cổ đứng; ngón nhỏ không đếm tách rõ |
| SC03-KF01a | 2 | 2560×1440 / 5.03 MiB | Cột/chum mờ 1/3 trái → lão xới cơm + chó chờ + ông giáo cắt rìa → vách/rào → ngõ sương; bát muối vừng/đầu cá đúng | FG hơi quá 1/3; mặt bàn trống lớn; bóng người nhỏ xa ngõ |
| SC03-KF02a | 2 | 2560×1440 / 4.90 MiB | Mép bàn + bát vừng mờ lớn → lão đẩy bát cá tay chạm mép, đủ 5 ngón → hiên tối → khe ngõ sáng | Bát vừng FG rất lớn; ông giáo cắt mạnh rìa |
| SC04-KF01a | 2 (chọn 1) | 2560×1440 / 3.52 MiB | Cột/nan mờ 1/3 trái → lão lưng 3/4 cầm bát sành → chó đi dở + ông giáo nhỏ đẩy cổng → sương tre | Đuôi buông cong nhẹ chưa cuộn tôm rõ; ngón miệng bát hơi dính zoom |
| SC04-KF02a | 2 (chọn 1) | 2560×1440 / 4.52 MiB | Vai ông giáo mờ 1/3 phải + đầu chó mờ dưới → lão cúi đặt bát chõng mắt tránh xuống → hiên tối → khe ngõ sáng | Da hơi impasto; ngón miệng bát hơi dính; sáng còn ấm nhẹ |

Preview chống cache `~/workspace/your_files/<mã>-v2-20261229.png` (md5 khớp gốc cả 7). File gốc ghi đè đúng `images/sc0X-20261229/`.

## 10. Owner duyệt SC02–SC04 (2026-12-29)
Owner: "OK duyệt" — batch 11 hình SC02–SC04 (7 khung gen lại bố cục 4 lớp + 4 khung giữ nguyên) owner-approved. Chưa commit/push/canonicalise.

## 11. Anchor Batch 2 gen xong, chờ QA + owner duyệt (2026-12-29)
7 sheet 2048x1152 PNG trong assets/anchors/: 05-vo-ong-giao (2.37MiB, 3 lần), 07-con-trai-lao-hac (3.31, 2 lần, đính #01), 08-co-gai-hoi-tuong-sc12 (1.89, 3 lần), 09-nguoi-ban-ca-nam (2.46, 3 lần), 10-hoc-tro-lop-hoc (2.66, 3 lần), 11-nguoi-mua-cau-vang (3.57, 2 gen + 1 inpaint cúc), 12-nguoi-ga-mua-vuon (3.44, 2 gen + 1 inpaint cúc). README sửa áo bà ba/tứ thân vợ ông giáo -> áo cánh cúc vải tết dọc + váy đụp đen. Khuy tàu ngang đã loại/inpaint sạch theo tự kiểm producer. Chưa QA độc lập, chưa owner-approved, chưa commit/push.

## 12. Gen SC05–SC07 (producer, 2026-12-29)
Owner: gen hết, review, duyệt sau. Boards mới cắt: `vo-ong-giao-bust/daily`, `hoc-tro-bust/daily`. 9 hình khung a (SC05 3, SC06 2, SC07 4), 2560x1440 PNG trong `images/sc05-20261229/`, `sc06-20261229/`, `sc07-20261229/`, preview `~/workspace/your_files/<mã>-20261229.png` md5 khớp. Chuẩn 4 lớp/candid/cúc dọc áp dụng. SC05 mỗi khung 1 lần; SC06 mỗi khung 1 lần; SC07 KF01a 3 lần giữ v2, KF02a 1, KF03a 2 giữ v2, KF04a 1. Defect producer flag: SC05 tiền cảnh tối/OTS vợ ~40%; SC06 tay lão ngón cái khuất, tông hơi ấm; SC07 chó nằm trong rào thay vì ngoài rào, đuôi cuộn vòng chặt, bút kim loại hiện đại nhỏ trên bàn KF01a/KF02a, tay macro KF03a hơi dài, KF04a nắng vàng sáng hơn nội thất. **Chưa PASS** — chờ image-qa độc lập + owner duyệt. Không commit/push.

## 13. Inpaint sửa 3 khung Major SC05–SC07 (producer, 2026-12-29)

QA độc lập bắt 3 khung Major; producer `REGIONAL_INPAINT` crop vùng lỗi + ghép feather về khung gốc (bố cục/mặt/4 lớp giữ nguyên), mỗi khung 1 lượt ăn, tự kiểm zoom vùng sửa. Preview chống cache `~/workspace/your_files/<mã>-fix-20261229.png` md5 khớp gốc, 2560×1440 PNG <50 MiB. **Chưa PASS** — chờ image-qa độc lập chấm lại + owner duyệt. Không commit/push.

| Frame | Sửa | Tự kiểm zoom | Defect còn lại |
| :--- | :--- | :--- | :--- |
| `SC06-KF01a` | Nẹp áo khuy tàu ngang → hàng ~6 cúc vải tết nhỏ dọc thưa (đính board `lao-hac-bust` sạch); tay phải trên chõng | Vải nâu liền mạch, sạch vạch ngang; tay đủ 5 ngón tách tự nhiên gồm ngón cái | Cúc hơi nhỏ khi xem wide |
| `SC07-KF01a` | Hai bút kim loại hiện đại (bàn tiền cảnh mờ + bàn học trò phải) → bút lông chì gỗ; thêm lọ mực sành nhỏ cạnh bút phải | Hết kim loại bóng, bút gỗ đúng era, mờ tiền cảnh giữ nguyên | — |
| `SC07-KF02a` | Bút máy kim loại trước học trò → bút lông chì gỗ | Cán gỗ mộc ngòi tối, tay/vở/bàn giữ nguyên | — |

Khóa đạo cụ lớp học đã ghi vào `RETRO-IMAGE-DIRECTION.md` §4: bút lông chì gỗ, lọ mực sành, phấn trắng; cấm bút bi/kim loại hiện đại.

## 14. Owner duyệt Anchor Batch 2 + SC05–SC07 (2026-12-29)
Owner: "Duyệt làm tiếp nhé" — 7 anchor batch 2 + 9 hình SC05–SC07 owner-approved. Chưa commit/push/canonicalise.

## 15. Producer SC08–SC10 (2026-12-29) — chờ image-qa độc lập
Gen 13/13 khung a (SC08 5, SC09 4, SC10 4), 2560x1440 PNG, images/sc08-20261229/, sc09-20261229/, sc10-20261229/. Boards mới: nguoi-ban-ca-bust/daily. Producer tự kiểm full-size + zoom tay/mặt/nẹp/4 lớp, không tự tuyên PASS.
- SC08 chợ cá: KF01a/KF02a/KF04a 2 lần (inpaint cột điện mờ + khuy ngang -> cúc dọc), KF03a/KF05a 1 lần. Minor: đuôi tôm KF01 yếu, nón chú bán cá KF02 đội khác master, KF04 hơi đối xứng quanh gói.
- SC09 bát canh: 4 khung 1 lần, grade chạng vạng + đèn dầu theo script T040 "Tối hôm ấy" (subframe ghi ban ngày — xung đột cần QA/owner chốt). Chỉ ông giáo + vợ. Minor: lá rau KF03 hơi tươi, tay dưới bát KF04 hơi dính.
- SC10 bữa cơm nhà lão: 4 khung 1 lần, chỉ ông giáo + Lão Hạc + Cậu Vàng (vợ không xuất hiện). Minor: tiền cảnh KF01 chưa mờ mạnh, rau hơi tươi, KF04 sân nắng ấm hơn, đuôi tôm chỉ rõ KF02.

## 16. Inpaint sửa 2 khung SC08 + BRIEF_FIX SC09 (producer, 2026-12-29)
`REGIONAL_INPAINT` crop vùng lỗi + ghép feather về khung gốc, mỗi khung 1 lượt, tự kiểm zoom. Preview `~/workspace/your_files/<mã>-fix-20261229.png` md5 khớp gốc, 2560x1440 PNG <50 MiB. **Chưa PASS** — chờ image-qa độc lập chấm lại + owner duyệt. Không commit/push.
- `SC08-KF02a`: bỏ nón lá đội trên đầu chú bán cá (master nón treo sau lưng), trả tóc đen ngắn + nền chợ mờ; OTS/mặt Lão Hạc/bố cục giữ nguyên. Defect còn: tóc hơi dày, profile chú bán cá hơi blunt khi zoom.
- `SC08-KF03a` macro: tay trái Lão Hạc ngón cụt dính cục → một bàn tay già 5 ngón tách rõ (ngón cái + 4 ngón cong), da matte mịn; gói lá chuối/xu/đầu cá giữ nguyên.
- `BRIEF_FIX`: `subframes/SC01-24.md` SC09 grade ban ngày/nắng vàng → tối/chạng vạng bếp nhà ông giáo, đèn dầu ấm một phía, theo script T040 "Tối hôm ấy"; ghi chú BRIEF_FIX đầu mục SC09, áp 4 khung gen + reframe kế thừa.

## 17. Owner duyệt SC08–SC10 (2026-12-29)
Owner: "OK duyệt làm tiếp nhiều nhiều đi bạn" — 13 hình SC08–SC10 owner-approved, gen tiếp batch lớn. Chưa commit/push/canonicalise.

## 18. Producer gen SC11–SC16 (2026-12-29) — chờ image-qa độc lập
24/24 hình khung a (SC11 5, SC12 4, SC13 4, SC14 4, SC15 4, SC16 3), 2560x1440 PNG 3.48–5.99 MiB, trong images/sc11-20261229/ … sc16-20261229/, preview ~/workspace/your_files/<mã>-20261229.png. Boards mới: con-trai-bust/daily, co-gai-bust/daily. Producer tự kiểm full-size+zoom, sửa khuy tàu SC11-KF02a/SC13-KF02a/SC16-KF02a. Defect minor còn lại ghi trong báo cáo producer (tay trong lá SC11-KF04a, ấm kim loại SC12-KF01a/KF04a, SC14-KF04a không ông giáo, tiền cảnh SC15-KF02a nhập nhằng hàng xóm/ông giáo). Chưa QA độc lập, chưa owner-approved, chưa commit/push.

## 19. Inpaint SC12-KF04a ấm sành (producer, 2026-12-29)
`REGIONAL_INPAINT` crop vùng bếp phải + ghép feather về khung gốc, 1 lượt. Ấm đen quai cong vòi dài đọc kim loại hiện đại → ấm sành nâu thô nhỏ era 1940s trên bếp đất, sepia hồi tưởng/bố cục/mặt/cơi trầu giữ nguyên tuyệt đối ngoài vùng ấm. Tự kiểm full-size + zoom bếp: hết quai cong/vòi dài/kim loại bóng, ấm đất nâu matte vòi ngắn nắp sành. Ghi đè đúng file 2560x1440 PNG 5.0 MiB, preview `~/workspace/your_files/SC12-KF04a-fix-20261229.png` md5 khớp gốc. **Chưa PASS** — chờ image-qa độc lập. Không commit/push.

## 20. Owner duyệt SC11–SC16 (2026-12-29)
Owner: "Duyệt hết" — 24 hình SC11–SC16 owner-approved. Chưa commit/push/canonicalise.

## 21. Producer gen SC17–SC24 (2026-12-29, chờ image-qa độc lập)
Owner chốt batch SC17–SC24. Producer gen đủ 28/28 khung a (SC17 4, SC18 4, SC19 3, SC20 4, SC21 3, SC22 4, SC23 3, SC24 3; MASTER/NEW/EDIT, không reframe/hold), master trước, subframe bám master. Canonical `images/sc17-20261229/` … `sc24-20261229/`, tất cả 2560x1440 PNG 3.54–6.33 MiB (<50MiB), preview `~/workspace/your_files/<mã>-20261229.png` md5 khớp gốc 28/28 (coordinator verify). Boards mới: hang-xom-nu/nam-daily, nguoi-ga-vuon-daily/bust. Chuẩn owner: candid dở dang, 4 lớp tách thật, tiền cảnh occlusion mờ 1/4–1/3, xa sương nhạt, cấm tam giác/frontal/nhìn máy, cúc vải tết dọc, tay macro zoom đếm 5 ngón, Cậu Vàng chó ta đuôi tôm.
Tự sửa trong lúc gen: SC17-KF03a gen lại (trùng chó nền/khuy tay áo); SC18-KF02a, SC19-KF01a, SC20-KF02a inpaint khuy tàu → cúc dọc; SC20-KF01a gen lại bỏ frontal; SC22-KF02a/KF03a gen lại (nhân đôi lược, tay 4 ngón); SC23-KF02a gen lại cúc vòng khuy tàu.
Defect/điểm QA soi nhất: SC18-KF01a xe đạp nhỏ xa nền ngõ; SC18-KF03a tai+chân cậu dễ đọc 2 chó; SC22-KF01a cốc thủy tinh trên bàn + ông giáo xa hơi frontal, SC22-KF04a thiếu ông giáo/cổng chưa mở hé (theo script T106 sân chỉ lão+cậu); SC23 cả 3 khung ly thủy tinh nhỏ trên bàn thờ thay chén sành; SC24 theo script T112–T115 sáng sớm đầu ngõ (subframes ghi đêm đèn dầu — lệch brief/script, producer theo script), hoa dâm bụt đỏ nổi, lão cười hơi tươi, bát cơm nguội FG KF03a rất lớn; da tay/mặt impasto vài khung, đuôi tôm yếu khi chó nằm, tông vàng ấm vài khung SC17.
**Chưa PASS** — chờ image-qa độc lập chấm DEF-1..8 + owner duyệt. Không commit/push/canonicalise, không đụng lam-di/SC01–16.

## 22. Inpaint sửa 5 khung SC19/SC22/SC23 + BRIEF_FIX SC24 (producer, 2026-12-29)
`REGIONAL_INPAINT` crop vùng lỗi + ghép feather về khung gốc, ghi đè đúng file 2560x1440 PNG <50MiB, preview `~/workspace/your_files/<mã>-fix-20261229.png` md5 khớp gốc 5/5. Tự kiểm zoom từng vùng sửa. **Chưa PASS** — chờ image-qa độc lập chấm lại + owner duyệt. Không commit/push, không đụng khung khác/lam-di.
- `SC19-KF02a`: nẹp áo khuy tàu ngang → 6 cúc vải tết nhỏ dọc thưa (đính board lao-hac-bust sạch; lượt ghép đầu lệch vị trí nẹp đã khôi phục từ preview gốc rồi inpaint lại crop sát nẹp, zoom sạch vạch ngang).
- `SC22-KF01a`: cốc thủy tinh trong trên chõng → chén sành nhỏ nâu xám matte.
- `SC23-KF01a/02a/03a`: ly thủy tinh bàn thờ → chén sành nhỏ nâu xám cúng; mâm cúng/bài vị trống/mặt/bố cục giữ nguyên. Minor: chén hơi dáng cốc trụ thấp, texture crop hơi sắc hơn gốc (KF03a).
- `BRIEF_FIX`: subframes SC24 grade đêm/đèn dầu → sáng sớm nhạt đầu ngõ theo script T112, áp 3 khung gen + reframe kế thừa, ghi chú đầu mục SC24. Khóa đạo cụ RETRO §4: chén sành nhỏ nâu xám, cấm cốc/ly thủy tinh trong suốt (`no transparent drinking glass, small brown-grey stoneware cup only`).

## 23. Owner duyệt SC17–SC24 (2026-12-29)
Owner: "OK làm hết" — 28 hình SC17–SC24 owner-approved, gen tiếp các lô sau. Chưa commit/push/canonicalise.

## 24. Producer gen SC25–SC36 (2026-12-29) — chờ image-qa độc lập
36/36 hình khung a (mỗi cảnh KF01a MASTER_KF + KF02a EDIT_FROM_KF + KF03a NEW_IMG), 2560×1440 PNG <50MiB, `images/sc25-20261229/` … `sc36-20261229/`, preview `~/workspace/your_files/<mã>-20261229.png` md5 khớp gốc 36/36. Producer tự kiểm full-size + zoom tay/nẹp, lỗi nặng đã tự sửa: SC29-KF01a + SC35/SC36 khuy ngang inpaint/gen lại cúc vải tết dọc, SC30-KF03a bỏ nhân đôi bàn/đèn, SC31-KF03a + SC33-KF03a gen lại hết nhìn máy, SC35-KF01a gen lại người gạ hết nhìn máy. Defect còn lại producer flag cho QA: da tay/mặt impasto gân ở cận/macro nhiều khung; đuôi tôm yếu khi chó nằm; áo vợ ngả xám-nâu nhạt SC25-KF01a/SC28-KF03a, mặt vợ trẻ SC25-KF02a; tông vàng ấm SC27-KF03a/SC29-KF02a/03a; SC32-KF02a mỗi tay đọc 4 ngón + vệt chéo cúc dưới; SC33-KF03a bát thuốc đọc như bát hạt; SC34-KF03a gối hoa văn hơi hiện đại; SC35-KF02a chỉ ngang nhỏ quanh khuy; SC36-KF03a hàng khuy sau lưng áo lão + người gạ xa cầm vật giống hai nón. Cast bám script: SC25 chỉ hai vợ chồng (lão qua cửa sổ), ông giáo vào KF02a SC26/SC27 dạng vai cắt mép. Chưa owner-approved, chưa commit/push.

## 25. Inpaint sửa 3 khung SC32/SC34/SC36 (producer, 2026-12-29)
`REGIONAL_INPAINT` crop vùng lỗi + ghép feather về gốc, ghi đè đúng file 2560×1440 PNG <50MiB, preview `~/workspace/your_files/<mã>-fix-20261229.png` md5 khớp gốc. Tự kiểm zoom từng vùng sửa. **Chưa PASS** — chờ image-qa độc lập chấm lại + owner duyệt. Không commit/push, không đụng khung khác/lam-di.
- `SC32-KF02a` macro trao bát (2 lần): hai bàn tay mỗi tay đủ 5 ngón tách rõ (zoom đếm 5 móng/tay), da smooth matte hết crusty/bóng, vệt chéo quanh cúc dưới đã xoá, nẹp cúc vải tết dọc thưa liền mạch. Lưu ý QA: bàn tay thứ ba sau miệng bát chỉ rõ ngón cái (giữ nguyên gốc), tay phải mịn/trẻ hơn tay trái.
- `SC34-KF03a` (1 lần): gối hoa văn hiện đại → gối vải thô trơn nâu-xám sẫm nhà nghèo; thìa kim loại bóng → thìa gỗ mộc, đầu thìa hơi to.
- `SC36-KF03a` (1 lần, 2 crop): lưng áo Lão Hạc vải nâu liền mạch, xoá hàng khuy dọc sống lưng; người gạ vườn xa chỉ một nón cầm tay, tay phải trống.

## 26. Owner duyệt SC25–SC36 (2026-12-29)
Owner: "ok Duyệt hết chạy tiếp đi bạn" — 36 hình SC25–SC36 owner-approved. Chưa commit/push/canonicalise.

## 27. Producer gen SC37–SC49 (2026-12-29)
42 hình khung a (SC37 3, SC38 3, SC39 4, SC40 3, SC41 3, SC42 3, SC43 3, SC44 3, SC45 4, SC46 3, SC47 3, SC48 3, SC49 4), 2560x1440 PNG <50MiB, images/sc37-20261229/ … sc49-20261229/, preview your_files md5 khớp 42/42. Master trước, EDIT bám master, không reframe/hold, chưa commit/push, chờ image-qa độc lập + owner duyệt.
Tự sửa lỗi nặng khi gen: SC38-KF01a bỏ vòng dây treo đọc như thòng lọng; SC39-KF03a khuy tàu ngang inpaint cúc vải tết dọc; SC41-KF01a ấm kim loại gen lại ấm sành; SC42 chó gầy trơ xương/bát kim loại gen lại gầy nhẹ bát sành; SC45-KF03a khuy tàu + tay macro gen/edit đủ 5 ngón; SC48-KF02a trùng 2 ông giáo + áo vợ cúc chéo sửa; SC49-KF02a khuy tàu sửa cúc dọc.
Theo script hơn subframe generic: SC38 lão đếm xu một mình đêm (ông giáo nhà bên tối), SC40/SC48 đèn dầu tối, SC43 chỉ cậu qua cửa sổ lớp học, SC44 bếp nhà ông giáo không lão, người mua chỉ ghé từ SC45-KF03a/KF04a. Cậu Vàng gầy dần SC42-48, SC49 dây thừng gai.
Defect còn lại producer flag cho QA: cúc vòng nút borderline khuy tàu SC37-KF01a/02a, SC39-KF01a, SC40; da tay/mặt impasto gân macro SC37/39/41/45/49; nhân vật xa hơi hướng máy SC41-KF03a, SC43-KF01a, SC46-KF03a, SC47-KF01a, SC48-KF01a vợ frontal, SC49 người mua tay ngắn/hướng máy; SC40-KF03a FG rào ~2/5; SC43-KF03a vật như bút trên bàn + cửa chớp kiểu Pháp; SC44-KF03a áo vợ xám + bát men hoa lam; SC45-KF04a sân ướt bóng như ngập; SC47-KF02a lưỡi cậu thè hơi cute; SC47-KF03a gà nền phụ; SC49-KF04a dây chưa quấn cổ rõ.

## 28. Inpaint sửa 3 khung SC37/SC49 (producer, 2026-12-29)
`REGIONAL_INPAINT` crop vùng lỗi + ghép feather về khung gốc, ghi đè đúng file 2560x1440 PNG <50MiB, preview `~/workspace/your_files/<mã>-fix-20261229.png` md5 khớp gốc. Tự kiểm full-size + zoom từng vùng sửa. **Chưa PASS** — chờ image-qa độc lập chấm lại + owner duyệt. Không commit/push, không đụng khung khác/lam-di.
- `SC37-KF01a` (1 lần): nẹp áo cúc vòng khuy tàu → 5 cúc vải tết nhỏ dọc thưa (đính board lao-hac-bust sạch), mặt/bố cục/4 lớp giữ nguyên.
- `SC37-KF02a` (1 lần): nẹp áo cúc vòng khuy tàu → 6 cúc vải tết nhỏ dọc thưa, mặt/bố cục/4 lớp giữ nguyên.
- `SC49-KF04a` (1 lần, mask ghép 2 lượt): dây thừng gai từ tay Lão Hạc nối rõ vòng buộc cổ Cậu Vàng theo continuity KF03a, chó đứng lặng ngước nhìn, người mua xa cổng giữ nguyên, biểu cảm nén không hài.

## 29. Owner duyệt SC37–SC49 (2026-12-29)
Owner: "làm tiếm nhé" — 42 hình SC37–SC49 owner-approved, gen tiếp SC50+. Chưa commit/push/canonicalise.

## 30. Producer gen SC50–SC62 (2026-12-29)
40 hình khung a (SC50–58 mỗi cảnh 3, SC59 4, SC60–62 mỗi cảnh 3), 2560×1440 PNG <50MiB, images/sc50-20261229/ … sc62-20261229/, preview your_files/<mã>-20261229.png md5 khớp 40/40. [NO-HUMOR] lặng khô mắt; Cậu Vàng bị đưa đi SC50, vắng mặt sau đó; áo lão vá vai SC55+. Chờ image-qa độc lập, chưa owner-approved, chưa commit/push.

## 31. Inpaint sửa 5 khung SC50/SC52/SC56/SC58/SC59 (producer, 2026-12-29)
`REGIONAL_INPAINT` crop vùng lỗi + ghép feather về khung gốc, ghi đè đúng file 2560x1440 PNG <50MiB, preview `~/workspace/your_files/<mã>-fix-20261229.png` md5 khớp gốc 5/5. Tự kiểm zoom từng vùng sửa. **Chưa PASS** — chờ image-qa độc lập chấm lại + owner duyệt. Không commit/push, không đụng khung khác/lam-di.
- `SC50-KF01a` (2 lần, lần 1 bỏ): dây thừng gai nối liền tay người mua tới vòng buộc cổ Cậu Vàng có nút thắt, võng tự nhiên, chó đứng lặng; minor chó hơi đậm/nhỉnh hơn gốc, đuôi dây ngắn ở nút cổ.
- `SC52-KF03a` (1 lần): lưng áo vợ vải liền mạch, xoá hàng cúc sống lưng; minor lưng giữa hơi tối/phẳng.
- `SC56-KF01a` (3 lần): tay trái bưng bát 5 ngón tách rõ, da hai tay smooth matte hết crusty; minor thumb tay phải cầm đũa ẩn sau lòng bàn tay, chỉ 4 ngón đọc rõ — QA phán.
- `SC58-KF02a` (2 lần): còn đúng 5 đồng xu zoom đếm rõ. Lưu ý producer đếm gốc 8 xu (không phải 7) nên thực tế bỏ 3 để đạt 5 — QA recount xác nhận.
- `SC59-KF01a` (1 lần): xoá xe đạp hậu cảnh chợ, thay gánh hàng/giỏ tre/cọc tre/sương nhạt; minor đòn gánh hơi dài chéo, giỏ hơi rõ nét.

## 32. Owner duyệt SC50–SC62 (2026-12-29)
Owner: "OK tiếp nào" — 40 hình SC50–SC62 owner-approved, gen tiếp SC63+. Chưa commit/push/canonicalise.

## 32. Producer gen SC63–SC72 (2026-12-29)
34 hình khung a (SC63 4, SC64 4, SC65 3, SC66 3, SC67 3, SC68 4, SC69 4, SC70 3, SC71 3, SC72 3) trong images/sc63-20261229/ ... sc72-20261229/, 2560x1440 PNG <50MiB, preview your_files md5 khớp. [NO-HUMOR], Cậu Vàng vắng, vá vai sờn mờ. Producer tự sửa khuy tàu/cúc lưng/vá cam/ấm kim loại. Chờ image-qa độc lập + owner duyệt. Chưa commit/push/canonicalise.

## 33. Inpaint sửa 5 khung SC63/SC69/SC72 (producer, 2026-12-29)
`REGIONAL_INPAINT` crop vùng lỗi + ghép feather về gốc, ghi đè đúng file 2560x1440 PNG <50MiB, preview `~/workspace/your_files/<mã>-fix-20261229.png` md5 khớp gốc 5/5. Tự kiểm zoom từng vùng sửa, pixel ngoài mask giữ nguyên. **Chưa PASS** — chờ image-qa độc lập chấm lại + owner duyệt. Không commit/push, không đụng khung khác/lam-di.
- `SC63-KF03a` macro than hồng (3 lần, ghép lần 2): hai tay mỗi tay đủ 5 ngón tách (zoom đếm), da smooth matte hết crusty/gân/bóng; minor rãnh áp út/út mờ, tay trên mịn/sáng hơn tay dưới, ngón trỏ/giữa tay dưới hơi dài.
- `SC72-KF02a` (3 lần, ghép lần 1, đính board lao-hac-bust): nẹp khuy tàu → 6 cúc vải tết nhỏ dọc thưa, sạch thanh ngang/vòng khuy; minor vệt rất nhỏ sát cán chổi chỉ thấy zoom 3x, vải dải nẹp hơi mịn.
- `SC69-KF01a` (2 lần): giấy vườn mở trắng → gói giấy gấp gọn ngà cũ buộc dây gai chéo cạnh túi tiền, không chữ; minor gói hơi giống tập giấy gấp dày, vệt sáng mờ mũi túi.
- `SC69-KF02a` (1 lần): giấy mở trắng → gói gấp buộc dây chéo cạnh túi tiền, không chữ; minor gói hơi sáng/sạch hơn mặt bàn.
- `SC69-KF03a` (1 lần): giấy mở trắng lớn → gói gấp buộc dây chéo cạnh túi tiền, không chữ, tay ông giáo chạm bàn trống không xuyên gói; minor gói hơi gọn/sáng, vân gỗ vùng lấp hơi mịn.

## 34. Owner duyệt SC63–SC72 (2026-12-29)
Owner: "OK gen tiếp nhé" — 34 hình SC63–SC72 owner-approved, gen tiếp SC73+. Chưa commit/push/canonicalise.

## 35. Producer gen SC73–SC83 (2026-12-29)
34/34 hình khung a (SC77 4, còn lại mỗi cảnh 3) 2560x1440 PNG <50MiB trong images/sc73-20261229/ ... sc83-20261229/, preview your_files md5 khớp 34/34. [NO-HUMOR] lặng khô mắt, Cậu Vàng vắng, cast theo script T (subframes cột Ai là template lặp). Producer tự sửa: frontal SC75-KF01a, khuy tàu SC75-KF02a/SC83-KF02a, cúc lưng SC76-KF01a/SC80-KF03a, gaze Binh Tư SC83-KF01a, gói bột phong bì SC79-KF01a. Chờ image-qa độc lập + owner duyệt, chưa PASS/commit/push.
Defect QA soi: áo vợ cúc gần bà ba SC74, vòng ngang nhỏ cúc SC77-KF02a/SC78-KF02a/SC79-KF02a + nút gồ lưng SC79-KF02a, cúc chéo vợ SC82-KF01a/02a + đèn dầu bóng kim, cúc khuy chéo bà hàng xóm SC83-KF01a, tiền cảnh ~40% SC81-KF03a/SC83-KF03a, tay 4 ngón rõ SC76-KF02a/SC81-KF02a, da tay gân macro, vá vai bóng/nổi, gói bột nhỏ tối SC79-KF03a. Lưu ý SC77-79 áo vá vai theo task giao, khác dòng 06 áo sạch nhất cài kín.

## 36. Inpaint sửa SC77–SC79 + SC83-KF01a (producer, 2026-12-29)
REGIONAL_INPAINT crop vùng lỗi + ghép feather, pixel ngoài mask giữ nguyên, ghi đè đúng file 2560x1440 PNG <50MiB, preview ~/workspace/your_files/<mã>-fix-20261229.png md5 khớp 10/10. Không commit/push, chưa QA độc lập/owner duyệt.
- Nẹp khuy tàu -> cúc vải tết dọc thưa: SC77-KF02a (5 cúc, board lao-hac-bust), SC78-KF02a + SC79-KF02a Binh Tư (board binh-tu-bust), SC83-KF01a bà hàng xóm (~6 cúc nhỏ, board hang-xom-nu-daily — board này bản thân vẫn vẽ khuy tàu, cần sửa riêng nếu dùng làm ref cúc chuẩn).
- SC77-KF03a macro hai tay đan: da smooth matte hết crusty/gân, ngón tách đếm được, cúc nẹp dọc.
- Bỏ vá vai bóng Lão Hạc SC77–79 theo khóa áo sạch nhất cài kín (brief subframes đã đúng, không cần BRIEF_FIX; vá vai Binh Tư giữ nguyên): sửa SC77-KF01a..04a, SC78-KF01a..03a, SC79-KF01a/KF02a. SC79-KF03a zoom không đọc thành vá nên không sửa, không preview.
- Minor producer tự kiểm: vệt loang/seam mờ nhẹ vài vai áo, cúc SC78-KF02a còn vòng vải ngắn cạnh nút, dải nẹp SC79-KF02a hơi sẫm, cúc SC83 nhỏ mờ ở toàn cảnh.

## 37. Owner duyệt SC73–SC83 (2026-12-29)
Owner: "Duyệt tiếp nhé" — 34 hình SC73–SC83 owner-approved, gen lô cuối SC84–94. Chưa commit/push/canonicalise.

## 38. Producer gen SC84–SC94 (2026-12-29)
37/37 hình khung a (SC84 3, SC85 4, SC86 3, SC87 4, SC88 4, SC89 3, SC90 3, SC91 3, SC92 3, SC93 3, SC94 4), 2560x1440 PNG <50MiB, preview md5 khớp 37/37. [NO-HUMOR]+Epilogue, Cậu Vàng vắng, cast theo script. Producer tự sửa khuy tàu SC85-KF01a, SC89-KF01a/02a, SC91-KF01a, SC92-KF02a. Chờ image-qa độc lập + owner duyệt, chưa commit/push/canonicalise.

## 39. Inpaint sửa 3 khung SC86/SC88/SC94 (producer, 2026-12-29)
REGIONAL_INPAINT crop vùng lỗi + ghép feather về khung gốc, ghi đè đúng file 2560x1440 PNG <50MiB, preview ~/workspace/your_files/<mã>-fix-20261229.png md5 khớp gốc 3/3. Tự kiểm full-size + zoom từng vùng sửa. **Chưa PASS** — chờ image-qa độc lập chấm lại + owner duyệt. Không commit/push, không đụng khung khác/lam-di.
- `SC86-KF02a` (1 lần): hai cụm tay (tay ôm đầu, tay nắm cẳng tay + tay ông giáo đặt lên) ngón tách đếm được, da smooth matte hết crusty/gân phóng đại, mặt cúi khô giữ nguyên.
- `SC88-KF03a` macro tay cầm đũa (2 lần, lần 1 ngón út nhập): đủ 5 ngón tách rõ gồm ngón út riêng ở đáy tay, da smooth matte, bát cơm sành + chõng tre giữ nguyên.
- `SC94-KF01a` (inpaint mắt 3 lần đều lệch trái nên bỏ; edit bám master toàn khung rồi ghép feather vùng đầu): đầu ngoái ba phần tư, mắt nhìn về ngõ phải, hết nhìn ống kính, mặt khô lặng giữ nguyên; minor vệt mờ nhẹ ở cổ/cổ áo khi zoom.

## 40. Owner bắt lỗi thao tác rương SC90 + producer gen lại 3 khung (2026-12-29)
Owner chỉ SC90-KF01a: "sai nè, người bình thường k mở rương kiểu đó" — ông giáo đứng khom cầm mép nắp lơ lửng, giấy trải phẳng như mở sách, sai vật lý thao tác. Producer kiểm: SC90-KF02a cùng lỗi đứng khom cầm nắp + giấy phẳng; SC90-KF03a đứng khom đóng nắp, giấy phẳng trong hòm. Gen lại bố cục khác hẳn cả 3 (không dùng ảnh fail làm layout ref): ông giáo ngồi ghế thấp cạnh hòm trên bàn thấp, bản lề nắp phía xa, tay phải nắm mép trước gần khóa nâng/đóng nắp, tay trái đỡ hông hòm, hai gói giấy gấp buộc dây gai nằm đáy hòm. KF02a OTS vợ cận hơn, KF03a wide đóng nắp. Ghi đè canonical 2560x1440 PNG, preview -v2-20261229 md5 khớp. Chờ image-qa độc lập + owner duyệt, chưa commit/push.

## 41. Owner duyệt lô cuối SC84–SC94 + SC90 v2 (2026-12-29)
Owner: "OK, giờ làm gì nữa nào ní?" sau khi xem SC90 v2 — 37 hình SC84–SC94 owner-approved (SC90 theo bản v2 thao tác rương). Toàn bộ 312/312 hình SC01–SC94 owner-approved. Chưa commit/push/canonicalise/upload.

## 42. Ghi take + up Drive (2026-12-29)
Verify local đủ 312/312 file take canonical `images/scXX-20261229/SCXX-KF0Na.png`, đúng mã theo subframes, 2560x1440 PNG, không thiếu/thừa/trùng mã. Bảng take đầy đủ ghi tại `06_COMIC_PAGE_DIRECTION.md` §5, tham chiếu ngắn ở `05_SCRIPT.md`. Up Google Drive thư mục `takes-lao-hac-sc01-94-2026-12-29` (https://drive.google.com/drive/folders/1MhRPQ7h6fPw6aPS7FTSmgGMKRxaQOb9D), cấu trúc 94 thư mục cảnh, verify 312/312 file khớp dung lượng local (1 bản trùng SC13-KF03a do up lại đã đưa vào thùng rác Drive). Chỉ ảnh take, không preview/thừa/fail.

## 43. Gen 59 hình bổ sung nhịp 4–5s (2026-12-30)
Owner duyệt docs `subframes/SUBFRAME-EXPANSION-4-5S.md`, lệnh gen 59 hình edit/new trước. Producer gen đủ 47 EDIT_FROM_KF + 12 NEW_IMG theo manifest docs (4 đợt SC01–36/SC37–63/SC65–83/SC84–94), không gen 211 VIDKIT_REFRAME. Verify 59/59 canonical `images/scXX-20261229/<mã>.png` 2560x1440 PNG <50MiB, preview `~/workspace/your_files/<mã>-20261230.png` md5 khớp, mã không trùng. Producer tự kiểm, chưa QA độc lập, chưa owner duyệt hình. Chưa commit/push/upload.

## 44. Sửa 8 khung Major trong 59 hình bổ sung (2026-12-30)
Producer (4 section song song, mỗi section 2 khung) sửa: SC03-KF03c tay đan ngón tách/mắt lệch ông giáo hết cười nhìn máy; SC28-KF02c vợ hết nhìn thẳng máy/glaring, mắt về chồng OTS; SC51-KF02c chén sứ hoa lam + đĩa lót -> chén sành nâu xám nhỏ bỏ đĩa; SC53-KF01c nẹp khuy tàu -> cúc vải tết dọc thưa (ref board lao-hac-bust); SC61-KF01c bỏ vá chữ nhật cam giữa ngực, áo nâu liền, vá vai sờn mờ giữ; SC69-KF04c mặt lặng khô [NO-HUMOR] hết cười, giấy mở phẳng -> gói giấy gấp buộc dây gai; SC78-KF03c regen bố cục khác hẳn một OTS duy nhất hết nhân đôi lưng, áo sạch nhất cài kín cúc dọc; SC84-KF02c tay macro khung cửa 5 ngón tách da smooth matte. Giữ bố cục/4 lớp/identity trừ SC78 regen, tối đa 3 lần/khung, tự kiểm zoom. Verify 8/8 canonical 2560x1440 PNG <50MiB, preview ~/workspace/your_files/<mã>-fix-20261230.png md5 khớp. Producer không tự tuyên PASS — chờ QA độc lập + owner duyệt. Chưa commit/push/upload.

## SC03-KF03c inpaint nẹp áo (2026-12-30)
Producer REGIONAL_INPAINT 2 lượt, đính board lao-hac-bust sạch: ba khuy vòng thanh ngang khuy tàu -> cúc vải tết dọc thưa. Ghép feather dải nẹp, ngoài vùng giữ pixel gốc (tay đan/mặt/bố cục/4 lớp). Preview SC03-KF03c-fix2-20261230.png. Chờ image-qa độc lập, chưa owner duyệt bản sửa.

## Producer fix seam SC03-KF03c (2026-12-30)
Vệt ghép chữ nhật quanh nẹp áo (hai cạnh dọc + vệt ngang đáy trên đùi, vải phẳng/mờ) đã blend/inpaint lại mask feather rộng (crop edit + ghép feather 90px), khôi phục nếp vải liền mạch, giữ hàng cúc vải tết dọc, tay đan, mặt, bố cục. Tự kiểm zoom + full-size: hết seam đọc được. Preview SC03-KF03c-fix3-20261230.png. Chờ image-qa độc lập, chưa owner duyệt bản sửa, chưa commit/push.

## 45. Owner bắt SC50-KF02c "kịch quá" — gen lại v2 (2026-12-30)
Bản cũ lão đứng profile dàn cảnh nhìn theo người mua dắt Cậu Vàng như sân khấu. Gen lại bố cục khác hẳn, không dùng ảnh fail làm layout ref: tiền cảnh rào tre/lá chuối mờ chiếm ~1/3 trái, lão bị cắt ở mép phải lưng quay ba-phần-tư tay bám cột cổng, sân/ngõ trống giữa khung, người mua dắt Cậu Vàng nhỏ xa sương ngõ dây nối cổ đuôi tôm. Producer tự kiểm anti-stage đạt, chờ QA độc lập + owner duyệt, chưa tuyên PASS.

## 46. Owner duyệt 59 hình bổ sung + ghi take (2026-12-30)
QA độc lập: vòng đầu PASS 6 / Minor 45 / Major 8, producer sửa 8 khung; kiểm cuối lộ SC03-KF03c khuy tàu + seam nẹp, đã sửa sạch; SC50-KF02c owner bắt "kịch quá", gen lại v2 candid (lão cắt mép phải lưng quay, tiền cảnh rào mờ 1/3, người mua dắt Cậu Vàng xa sương), QA Minor. Owner: "OK duyệt" 2026-12-30 — 59/59 hình bổ sung (47 EDIT_FROM_KF + 12 NEW_IMG) owner-approved. Verify 59/59 canonical 2560x1440 đúng manifest docs expansion. Bảng take tại `06_COMIC_PAGE_DIRECTION.md` §5.1, tổng 371 take; tham chiếu ngắn ở `05_SCRIPT.md`. Push text + up Drive 59 take vào thư mục takes hiện có theo lệnh owner.
