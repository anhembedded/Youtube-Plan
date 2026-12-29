# IMAGE_QA_LOG — SC-14 Đáy bể mò kim (2026-12-29, chờ owner duyệt)

> QA độc lập riêng (không producer, không tự gen lại). Đối chiếu `subframes/SC13-15.md` §SC-14, skill `image_qa`, `rules/image-qa.md`, anchor `huyen-outfits-missing.png` (#0), `chu-khach-san-saigon.png` (#15), `refs-huyen-owner/ref-08`. Soi contact sheet toàn bộ 40 theo thứ tự timeline + crop full-size mặt/tay/vật chứng nghi ngờ (KF01b, KF02c, KF02f, KF03a, KF03c, KF03f, KF05e, KF07b, KF07d, KF08c, KF09g, KF09j) và full-size KF03c/KF08d. Minor giữ, Major liệt kê gen lại. Internal QA không phải owner duyệt.

## Tổng hợp

- Nhịp: **83** (409.38s) = **40 gen** (9 MASTER_KF 2048×1152 + 18 NEW_IMG + 13 EDIT_FROM_KF, phụ 1920×1080) + **43 nhịp 0-gen** (33 VIDKIT_REFRAME + 10 HOLD, không gen).
- Kết quả QA: **PASS 24 / Minor 14 / Major 2 / Critical 0**. Verdict: **REVISE 2 FRAMES** trước khi vào timeline.
- `[NO-HUMOR ZONE]` giữ toàn cảnh; **withhold tuyệt đối đạt**: KF06a cửa gỗ khép kín + vệt đèn khe cửa, 0 người/0 khách Bạc Liêu; KF09e lặp motif cửa khép lần hai, 0 người. 0 gợi dục ở KF05c/KF05a/KF06b/KF09b/KF09l.
- Mặt/má/mày/mắt: Huyền ~24–26t nhất quán với ref-08/#0, đẹp phẩm giá không hốc hác, má tự nhiên không hồng búp bê, mày/mắt khô đúng khóa; mắt ướt duy nhất KF07b (ngoại lệ script T250.03, khóc sau bàn tay không méo mặt), KF09h khép mắt, KF09j/KF09a khô lạnh lần ba. Môi hơi hồng ở KF03c/KF09j (Minor).
- Tay macro: KF02c, KF05e, KF07d, KF08c đủ ngón, cầm/nắm đúng vật lý; ngoại lệ KF03a (Major dưới). Gương KF09g: phản chiếu đúng người/áo/tóc, không duplicate độc lập (DEF-5 đạt).
- Anti-stage/lớp: đa số có FG che (cột hiên, quầy, khung cửa, song giường, rèm), chiều sâu Z và eye-path rõ; không dàn hàng ngang ≥3, không cutaway. Copy/thơ: các cặp EDIT/master gần nhau (KF04a→KF04c, KF05c↔KF05a, KF08b↔KF08a, KF09l→KF09a) là motif phòng/cửa lặp có chủ ý nhưng vẫn ghi Minor thơ ở khung lặp rõ nhất, không chặn.
- Chữ/số: tiền xu/giấy bạc/vé/lịch đều mờ không đọc được mệnh giá/số; tờ giấy dán sau kính KF03c có nét chữ giả không đọc được (Minor DEF-6).

## Outfit theo bối cảnh

| Bối cảnh | Huyền | Người khác |
|---|---|---|
| Phố/KS/Angkor/Nam Vang/quầy vé (KF01a–KF02f, KF03c–KF03d, KF04a/KF04c) | Măng tô dạ than cũ khoác ngoài áo dài xám sờn nhăn, va ly da nâu nhỏ, giày mòn, không trang sức; tóc xõa ẩm đường xa | Nhân viên/bồi plain đồng phục cũ; chủ KS áo bà ba trắng cổ tàu + chìa khóa đồng (#15) |
| Phòng trọ (KF02c, KF03a, KF03f–KF03i, KF05g, KF06b–KF09a) | Áo cánh cotton kem nhạt bạc màu + quần đen, tóc xõa buông lơi, mặt mộc không son, không trang sức | Chủ KS bà ba trắng ở cửa/hành lang (KF05b/KF05c/KF05a/KF09d) |
| Chuyển tiếp cửa phòng (KF05c/KF05e) | Áo dài xám cũ nhăn vừa đi về chưa thay — đúng brief, không lọt áo cánh sớm | — |

> **Systemic Minor DEF-2:** áo cánh kem trong phòng trọ vài khung (KF08b/KF08d/KF08a) dài qua hông, đọc hơi như áo dài ngắn; vẫn đúng màu/chất kem + quần đen và gần dáng anchor #0 nên giữ Minor, không gen lại hàng loạt. Tóc xõa ẩm rối xuyên cảnh hợp đường xa/mưa, không bay ngược trọng lực.

## Major phải gen lại (không tự gen trong lượt QA này)

- `SC14-KF01b.png` — **DEF-6 Major**: trùng đạo cụ va ly — một va ly da nâu lớn ở FG góc dưới trái và Huyền vẫn xách một va ly nữa ở MG; prop logic vỡ ngay vùng focal. Fix: `REGEN_PACKET` từ brief (không dùng ảnh lỗi làm ref layout), giữ nhân viên khoát tay từ chối + Huyền sững dưới hiên ẩm, chỉ **một** va ly trên tay Huyền (bỏ va ly FG hoặc bỏ va ly trên tay nếu giữ FG che).
- `SC14-KF03a.png` (MASTER_KF) — **DEF-3 Major**: tay macro trên bàn chỉ thấy 4 ngón dài, không thấy ngón cái ở cạnh gần máy; khung vật chứng focal nên lỗi tay lộ rõ khi macro-push. Fix: `REGEN_PACKET` giữ túi vải rỗng + xu lẻ + 2 bát cơm nguội, tay áo cánh kem đặt lặng đủ 5 ngón tự nhiên, 0 chữ/số trên tiền.

## Bảng take (thứ tự timeline)

| Nhịp | Mode | Take | QA | Ghi chú |
|---|---|---|---|---|
| `SC14-KF01a` | MASTER_KF | `SC14-KF01a.png` | Minor | DEF-6 Minor: vệt mưa vẽ còn thấy ở nền phố, brief khóa 0 hạt mưa procedural; phản đèn vàng vỉa hè ướt + măng tô/va ly đúng |
| `SC14-KF01b` | NEW_IMG | `SC14-KF01b.png` | **Major** | DEF-6 Major: 2 va ly (FG lớn + trên tay Huyền) — gen lại REGEN_PACKET |
| `SC14-KF01d` | NEW_IMG | `SC14-KF01d.png` | PASS | Angkor xám ẩm không tông du lịch, dáng nhỏ mệt, măng tô/va ly đúng |
| `SC14-KF02a` | MASTER_KF | `SC14-KF02a.png` | Minor | DEF-7 Minor: bồi khép cửa nhưng lắc đầu chưa đọc rõ; hành lang sâu + nắng ẩm đạt |
| `SC14-KF02b` | NEW_IMG | `SC14-KF02b.png` | PASS | Cúi bước vỉa hè ướt phản đèn vàng, mặt mộc, va ly sát gót |
| `SC14-KF02c` | EDIT_FROM_KF | `SC14-KF02c.png` | PASS | Tay mở ví vải đủ ngón, bạc lẻ nhàu 0 chữ/mệnh giá |
| `SC14-KF02e` | NEW_IMG | `SC14-KF02e.png` | Minor | DEF-7 Minor: Huyền đứng cạnh cửa sổ hơn là trước quầy; ghế trống/nắng bụi sảnh đúng ý hụt |
| `SC14-KF02f` | EDIT_FROM_KF | `SC14-KF02f.png` | PASS | Mặt 3/4, mày chùng ngờ vực, mắt khô, má/môi tự nhiên, da matte |
| `SC14-KF03a` | MASTER_KF | `SC14-KF03a.png` | **Major** | DEF-3 Major: tay macro thiếu ngón cái nhìn thấy được — gen lại REGEN_PACKET |
| `SC14-KF03c` | NEW_IMG | `SC14-KF03c.png` | Minor | DEF-2/6 Minor: măng tô đọc như áo khoác ngắn, áo xám chưa rõ áo dài; giấy sau kính nét chữ giả không đọc được; mặt/tay đạt |
| `SC14-KF03d` | EDIT_FROM_KF | `SC14-KF03d.png` | PASS | Quay lưng bước khỏi quầy, continuity măng tô/va ly, lớp hành lang sâu |
| `SC14-KF03f` | NEW_IMG | `SC14-KF03f.png` | Minor | DEF-6 Minor: 2 đôi đũa cho 1 bát và cơm còn bốc hơi dù brief cơm nguội; tĩnh vật đạm bạc đạt |
| `SC14-KF03h` | EDIT_FROM_KF | `SC14-KF03h.png` | Minor | DEF-7 Minor: mắt ngước lên hơn là nhìn thẳng tường ẩm; mặt mộc/áo cánh kem đúng |
| `SC14-KF03i` | NEW_IMG | `SC14-KF03i.png` | PASS | Giường sắt, va ly chân giường, dáng thu nhỏ, 0 gợi dục |
| `SC14-KF04a` | MASTER_KF | `SC14-KF04a.png` | PASS | OTS lưng chủ KS bà ba trắng + bồi xì xào, Huyền nhỏ góc tối, anti-stage đạt |
| `SC14-KF04c` | EDIT_FROM_KF | `SC14-KF04c.png` | Minor | DEF-7 Minor (thơ/copy): gần như bản rộng của KF04a; khoảng sảnh trống giữa hai phía đúng brief |
| `SC14-KF05b` | NEW_IMG | `SC14-KF05b.png` | PASS | Chủ KS #15 bà ba trắng, chìa khóa đồng, cười ngọt giả tạo, hành lang ẩm |
| `SC14-KF05c` | EDIT_FROM_KF | `SC14-KF05c.png` | PASS | OTS vai Huyền áo xám, chủ KS cúi nói nhỏ chắn lối sáng, 0 gợi dục |
| `SC14-KF05e` | NEW_IMG | `SC14-KF05e.png` | PASS | Tay siết quai va ly dưới gầm bàn đủ ngón, grip đúng vật lý |
| `SC14-KF05g` | EDIT_FROM_KF | `SC14-KF05g.png` | PASS | Túi vải rỗng trên đùi, áo cánh kem, cúi mặt bất lực |
| `SC14-KF05a` | MASTER_KF | `SC14-KF05a.png` | Minor | DEF-7 Minor (thơ/copy): bố cục gần KF05c bản rộng, Huyền lộ rõ bên trái thay vì khuất góc tối FG; chủ KS chắn cửa đạt |
| `SC14-KF06b` | NEW_IMG | `SC14-KF06b.png` | Minor | DEF-4 Minor: khe sáng cửa hé hơi gợi người sắp vào trước nhịp withhold; ngồi mép giường mắt khô, 0 gợi dục |
| `SC14-KF06a` | MASTER_KF | `SC14-KF06a.png` | PASS | Withhold tuyệt đối: cửa khép kín, vệt đèn khe cửa, 0 người |
| `SC14-KF07a` | MASTER_KF | `SC14-KF07a.png` | Minor | DEF-6 Minor: tập giấy bạc nằm cạnh mép gối hơn là dưới mép gối; 0 chữ/mệnh giá, sáng xám lạnh đúng |
| `SC14-KF07b` | NEW_IMG | `SC14-KF07b.png` | PASS | Khóc sau bàn tay đúng ngoại lệ T250.03, mắt ướt không méo mặt, tay đủ ngón |
| `SC14-KF07d` | EDIT_FROM_KF | `SC14-KF07d.png` | PASS | Ngón tay chạm mép giấy bạc dừng lại, tay matte đủ ngón |
| `SC14-KF08b` | NEW_IMG | `SC14-KF08b.png` | PASS | Bát cơm nóng trên bàn, mắt trống rỗng, áo cánh kem/quần đen |
| `SC14-KF08c` | EDIT_FROM_KF | `SC14-KF08c.png` | PASS | Hai tay đếm tiền lẻ đủ ngón, vé giấy trắng 0 chữ, tiền 0 mệnh giá đọc được |
| `SC14-KF08d` | NEW_IMG | `SC14-KF08d.png` | Minor | DEF-2 Minor: áo kem dài đọc như áo dài ngắn; va ly chân giường + phố ướt đèn vàng đúng |
| `SC14-KF08a` | MASTER_KF | `SC14-KF08a.png` | Minor | DEF-7 Minor (thơ/copy): góc phòng/dáng ngồi gần KF08b; lịch tường trắng 0 số, motif một tháng biện minh phần nào |
| `SC14-KF08f` | EDIT_FROM_KF | `SC14-KF08f.png` | PASS | Lùi rộng phòng trọ, dáng nhỏ giữa giường/bàn/va ly, lớp cửa sổ FG |
| `SC14-KF09b` | NEW_IMG | `SC14-KF09b.png` | PASS | Then cửa FG, ngồi thẳng mép giường đêm hai, mắt bớt ướt, 0 gợi dục |
| `SC14-KF09d` | NEW_IMG | `SC14-KF09d.png` | PASS | Bóng chủ KS bà ba trắng lướt hành lang, chìa khóa, 0 số phòng |
| `SC14-KF09e` | EDIT_FROM_KF | `SC14-KF09e.png` | Minor | DEF-4 Minor: vệt sáng khe cửa kéo thẳng dài trên sàn hơi cứng vật lý; cửa khép 0 người đúng motif lần hai |
| `SC14-KF09f` | NEW_IMG | `SC14-KF09f.png` | PASS | Chậu nước nguội + khăn trắng trên ghế gỗ góc tối, tĩnh vật đúng |
| `SC14-KF09g` | NEW_IMG | `SC14-KF09g.png` | PASS | Gương mờ phản chiếu đúng Huyền/áo/tóc, nhìn lại lặng, DEF-5 đạt |
| `SC14-KF09h` | EDIT_FROM_KF | `SC14-KF09h.png` | PASS | Khép mắt chậm, mặt matte, má/mày tự nhiên |
| `SC14-KF09j` | NEW_IMG | `SC14-KF09j.png` | Minor | DEF-8 Minor: môi hơi hồng hơn khóa mặt mộc; mắt khô chai, mặt đúng tuổi |
| `SC14-KF09l` | EDIT_FROM_KF | `SC14-KF09l.png` | PASS | Quay lưng nhìn đêm Sài Gòn qua cửa chớp, giường sau lưng, giấu mặt |
| `SC14-KF09a` | MASTER_KF | `SC14-KF09a.png` | PASS | Mắt khô lạnh lần ba, ngồi mép giường cạnh cửa sổ, phẩm giá giữ, kết cảnh nặng |

## Kết luận

**REVISE 2 FRAMES** — gen lại `SC14-KF01b` và `SC14-KF03a` (REGEN_PACKET, không dùng ảnh lỗi làm ref) rồi QA hồi quy 2 khung đó (Fix Check + Director-Intent Regression Check). 38 khung còn lại (24 PASS + 14 Minor giữ) đủ điều kiện trình owner duyệt; Minor không chặn timeline nhưng owner là mắt cuối. Không sửa `06_COMIC_PAGE_DIRECTION.md`, không commit trong lượt QA này.

## QA hồi quy v2 — KF01b-v2 / KF03a-v2 (2026-12-29, độc lập, chờ owner duyệt)

> Soi full-size 2 file v2 + crop phóng mặt/tay/va ly (KF01b-v2) và tay/xu (KF03a-v2), đối chiếu brief `subframes/SC13-15.md` §SC-14 và lỗi Major ở bảng trên. Không gen, không sửa `06_COMIC_PAGE_DIRECTION.md`. Internal QA không phải owner duyệt.

| Take | QA | Fix Check | Director-Intent Regression Check | Fix route |
|---|---|---|---|---|
| `SC14-KF01b-v2.png` (1920×1080, NEW_IMG) | **Minor** | **Đạt:** hết trùng đạo cụ — chỉ **1 va ly da nâu** trên tay Huyền ở góc dưới trái, không còn va ly FG thứ hai; tay nắm quai đúng vật lý. | **Giữ ý đồ:** nhân viên plain trong ngưỡng sảnh vàng giơ tay chặn/từ chối, Huyền sững dưới hiên ẩm phía rain-teal lạnh, măng tô than khoác ngoài áo dài xám sờn nhăn, không trang sức, mắt khô ngẩng nhìn chéo không van xin, `[NO-HUMOR ZONE]`, 0 hạt mưa procedural, 0 chữ biển; cột FG che trái + cửa kính chia hai thế giới + eye-path tay từ chối → Huyền → sảnh ấm, anti-stage đạt. **Minor DEF-7/6 giữ:** lòng bàn tay giơ thẳng đọc hơi như hiệu lệnh "dừng" hơn khoát tay lạnh nhạt né nhìn; tóc ướt bết sợi nặng hơn mức "ẩm đường xa". Không chặn timeline. | `ACCEPT_MINOR` — đủ điều kiện trình owner duyệt |
| `SC14-KF03a-v2.png` (2048×1152, MASTER_KF) | **Major** | **Chưa đạt:** ngón cái nay hiện rõ ở cạnh gần máy, nhưng crop phóng chỉ đếm được **4 đầu ngón tổng cộng (3 ngón dài + ngón cái)** — một ngón dài bị mất/gộp vào ngón kề; tay macro vật chứng focal nên lỗi vẫn lộ khi macro-push 1.11. | **Giữ ý đồ còn lại:** 0 mặt, tay áo cánh cotton kem bạc màu đặt lặng rìa phải, túi vải xẹp rỗng + 5 xu lẻ 0 chữ/số/mệnh giá đọc được + 2 bát cơm nguội + thìa nhôm mờ FG, sáng xám ẩm lạnh, `[NO-HUMOR ZONE]`, eye-path túi rỗng → xu → cơm/tay đúng brief; da tay matte mịn. Chỉ trục tay DEF-3 fail. | `REGEN_PACKET` (v3, không dùng ảnh lỗi làm ref layout): giữ nguyên packet vật chứng, tay đặt lặng **đủ 5 ngón tách rõ tự nhiên** (4 ngón dài + ngón cái), 0 chữ/số trên tiền |

**Verdict hồi quy: REVISE 1 FRAME** — `KF01b-v2` Minor giữ, trình owner; `KF03a-v2` **Major DEF-3, chặn timeline**, cần gen lại v3 rồi QA hồi quy riêng khung đó. Nếu thay take KF01b bằng v2 (KF03a giữ nguyên trạng Major), lô SC-14 cập nhật: **PASS 24 / Minor 15 / Major 1 / Critical 0**. Không tự gen/sửa `06` trong lượt QA này.

## QA hồi quy v3 — KF03a-v3 (2026-12-29, độc lập, chờ owner duyệt)

> Soi full-size `SC14-KF03a-v3.png` (2048×1152, MASTER_KF) + crop phóng tay/xu, đối chiếu brief `subframes/SC13-15.md` §SC-14 `SC14-KF03a` và lỗi Major DEF-3 của bản gốc/v2 ở trên. Không gen, không sửa `06_COMIC_PAGE_DIRECTION.md`. Internal QA không phải owner duyệt.

| Take | QA | Fix Check | Director-Intent Regression Check | Fix route |
|---|---|---|---|---|
| `SC14-KF03a-v3.png` (2048×1152, MASTER_KF) | **Minor** | **Đạt:** tay macro nay đủ **5 ngón tách rõ tự nhiên** — 4 ngón dài xòe lặng trên mặt bàn + ngón cái rõ ở cạnh gần máy; móng/khớp/đốt ngón đúng giải phẫu, không ngón gộp/mất như v2, da tay mịn matte không sần vữa (DEF-3/DEF-8 đạt ở vùng focal, chịu được macro-push 1.11). | **Giữ ý đồ:** 0 mặt/withhold trọn, `[NO-HUMOR ZONE]`; tay áo cánh cotton kem nhạt bạc màu đặt lặng rìa phải, túi vải xẹp rỗng miệng tối + **5 xu lẻ chỉ có relief mờ, 0 chữ/số/mệnh giá đọc được** + 2 bát cơm nguội không hơi nóng trên bàn gỗ trọ trầy tối; sáng xám ẩm lạnh, góc bàn chìm tối, eye-path túi rỗng → xu lẻ → cơm/tay đúng brief, nhịp kề `KF03b` reframe từ tay/mép bàn vẫn dùng được. **Minor DEF-7 giữ:** thìa nhôm FG đáy khung nét hơn mức "mờ" trong brief, hơi kéo mắt xuống mép dưới; không phá vật chứng/eye-path chính, không chặn timeline. | `ACCEPT_MINOR` — đủ điều kiện trình owner duyệt, không gen lại vì lỗi này |

**Verdict hồi quy v3: KF03a-v3 Minor giữ, hết Major chặn timeline của SC-14.** Nếu thay take bằng `KF01b-v2` (Minor) + `KF03a-v3` (Minor), lô SC-14 cập nhật: **PASS 24 / Minor 16 / Major 0 / Critical 0** — đủ điều kiện trình owner duyệt toàn bộ; owner là mắt cuối, internal QA không phải owner duyệt. Không tự gen/sửa `06`/commit trong lượt QA này.

## Independent QA tactile mới — 2026-12-29 (section tách producer, chờ owner duyệt)

> Soi full-size 1920×1080 + crop phóng tay đếm ngón, đối chiếu brief `subframes/SC13-15.md` §SC-14. `[NO-HUMOR ZONE]`. Không gen/sửa/commit. Internal QA không phải owner duyệt.

| Frame | QA | Nhận xét / DEF | Fix route |
|---|---|---|---|
| `SC14-KF06b2.png` | **Major** | DEF-2/6/8: chăn/ga focal là **teal-xanh bão hòa, impasto dày đọc như lụa/nước**, sai khóa brief "chăn/ga vải bông nhăn màu **ngà xám**" và lệch hẳn ga xám của `KF06c` kề sau (continuity đêm đầu). Tay siết đủ 4 đốt ngón + ngón cái, grip đúng vật lý, tay áo cánh kem bạc màu đúng, thành giường sắt FG, 0 mặt/0 gợi dục. Chỉ trục màu/chất chăn fail nhưng chiếm gần trọn khung. | `REGEN_PACKET` (không đính ảnh lỗi làm ref màu): giữ tay siết/thành sắt/áo kem, chăn bông **ngà xám sờn, khử bão hòa teal**, vệt vàng khe cửa yếu |
| `SC14-KF06c.png` | Minor | DEF-4 Minor: mu bàn tay đón sáng ấm rõ hơn nguồn vệt vàng mảnh dưới khe cửa xa phải. Tay mở buông đủ 5 ngón (út có đầu ngón tách sau áp út), da matte, tay áo kem, ga xám tối, vệt đèn hành lang đúng eye-path, withhold tuyệt đối 0 người thứ hai/0 gợi dục. | `ACCEPT_MINOR` |

**Verdict tactile SC14: PASS 0 / Minor 1 / Major 1 / Critical 0 — REVISE 1 FRAME (`KF06b2`, chặn timeline tới khi gen lại + QA hồi quy).**

## QA hồi quy v2 — KF06b2-v2 (2026-12-29, độc lập, chờ owner duyệt)

> Soi full-size `SC14-KF06b2-v2.png` (1920×1080) + crop phóng tay đếm ngón và crop BG khe cửa, đối chiếu brief `subframes/SC13-15.md` §`SC14-KF06b2` và lỗi Major DEF-2/6/8 của bản gốc ở trên. `[NO-HUMOR ZONE]`. Không gen, không sửa `06_COMIC_PAGE_DIRECTION.md`, không commit. Internal QA không phải owner duyệt.

| Take | QA | Fix Check | Director-Intent Regression Check | Fix route |
|---|---|---|---|---|
| `SC14-KF06b2-v2.png` | **Minor** | **Đạt:** chăn/ga focal nay là vải bông **ngà xám sờn, khử hẳn bão hòa teal** của bản gốc — nếp nhăn/xơ vải đọc là cotton cũ, không còn impasto lụa/nước, khớp continuity ga xám đêm đầu; vệt vàng khe cửa hành lang yếu ở BG phải. | **Giữ ý đồ:** crop tay đếm đủ **5 ngón** — ngón cái đè trên nếp chăn (móng rõ) + 4 ngón dài co siết xếp chồng dưới (đốt/móng riêng từng ngón, út dưới cùng), grip đúng vật lý vải bị vò giữa cái và các ngón; thành giường sắt tối gỉ FG chéo khung kẹp tay đơn độc, tay áo cánh kem bạc màu rìa trái, phòng tối lạnh/sàn ẩm BG, 0 lộ mặt/thân thể, 0 gợi dục — đúng ranh giới cuối đêm đầu, đối lập chai lì KF09. **Minor DEF-6/8 giữ:** da ngón/cổ tay hơi bóng ẩm dưới vệt sáng, tờ giấy tường BG có vệt mờ giả chữ (không đọc được chữ nào ở full-size), khe cửa hé sáng rõ hơn "vệt cực yếu" một nấc; không phá eye-path thành sắt → tay siết → bóng tối/khe cửa, không chặn timeline. | `ACCEPT_MINOR` — đủ điều kiện trình owner duyệt, không gen lại vì các lỗi này |

**Verdict hồi quy: KF06b2-v2 Minor giữ, hết Major chặn timeline của khung này.** Lô tactile SC14 nếu thay take bằng v2: **PASS 0 / Minor 2 / Major 0 / Critical 0** — trình owner duyệt; owner là mắt cuối, internal QA không phải owner duyệt.


## Owner duyệt — 2026-12-29

Owner duyệt toàn bộ take SC14 (42 hình) ngày 2026-12-29. Trạng thái take trong `06_COMIC_PAGE_DIRECTION.md` đã cập nhật thành owner duyệt 2026-12-29.
