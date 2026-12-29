# IMAGE_QA_LOG — SC-19 Nguyên văn (2026-12-29, chờ owner duyệt)

> QA section độc lập (khác producer, chỉ review, không gen/sửa ảnh, không commit/push). Đối chiếu `06_COMIC_PAGE_DIRECTION.md` take SC19 + `subframes/SC16-20.md` §SC-19, skill `youtube_plan_image_qa`, khóa owner: anti-stage/4 lớp thật, ánh sáng thật đèn dầu/đèn đỏ hắt lên da + light split mạnh, Huyền ren đỏ KHÔNG xuất hiện SC19 (flashback áo cánh kem / bóng vô diện theo brief), Quý sạch râu đội đúng 1 mũ phớt xám liền SC18, vở mỏng sờn 0 chữ, tay đủ ngón (zoom đếm macro), 0 chữ/credits trong tranh. Soi full-size 12/12 file take trên đĩa (KF01c/KF01g/KF03c là bản v2 copy đè, md5 trùng file `-v2.png`) + crop zoom 2× tay KF01a/KF02a, mũ/mặt KF01c. Minor giữ, Major bắt gen lại. Internal QA không phải owner duyệt.

## Tổng hợp

- **PASS 4 / Minor 6 / Major 2 / Critical 0** → **REVISE 2 FRAMES** (KF01c, KF02a), 10 khung còn lại giữ chờ owner duyệt.
- Khóa đạt toàn lô: Huyền ren đỏ vắng mặt 12/12; KF03a Huyền quay lưng áo cánh kem + quần đen đúng brief (không copy áo đỏ, không lộ mặt), KF03c–KF04c bóng vô diện không mặt/tuổi hiện đại; `[NO-HUMOR ZONE]` 0 đùa; 0 chữ đọc được; đèn dầu hắt thật + light split mạnh kiểu bản A đạt ở KF01a/01d/02b/05a, không khung phẳng trung tính; anti-stage đạt (FG tay/vở/rèm/song cửa che lớn mờ, nhân vật lệch trục Z, không dàn hàng/dollhouse).
- Systemic Minor: người dẫn bảnh/trẻ hơn khóa plain (KF01d rõ nhất, nối hệ SC16–18); vở trôi dày bìa da ở KF01a/KF02b so với vở mỏng KF05a; 3 khung silhouette đồi/trời KF03c/03e/04a cùng một pose/bố cục rhyme nhau (brief vốn gần nhau, nhưng KF04a master nên khác KF03e rõ hơn).

## Major — gen lại

### SC19-KF01c — Major DEF-6 (hai vành mũ)
- Zoom 2× xác nhận: ngoài mũ phớt xám Quý đang đội (crown + vành + băng mũ rõ), còn một đĩa vành mũ thứ hai xám sẫm cắt ngang toàn bộ mép trên khung, tách rời khỏi đầu — đọc thành 2 mũ, vi phạm khóa "mũ đúng 1". Gốc lỗi một phần từ brief subframe (FG "vành mũ phớt xám cắt sát phía trên mờ" của chính Quý) → kèm `BRIEF_FIX`: bỏ FG vành mũ, thay FG bằng mép rèm/bóng tối mờ.
- **Intent-Lock KEEP:** cận 3/4 thấp, cau mày đạo mạo plain đúng tuổi, đèn dầu hắt gắt từ dưới lên cằm/gờ mắt, trán chìm bóng dưới vành mũ, nền tối áp sau gáy, `[NO-HUMOR ZONE]`.
- **CHANGE:** đúng 1 mũ phớt xám trên đầu, 0 vật thể vành mũ thứ hai ở mép trên; FG occlusion lấy từ rèm tối/vai mờ ngoài trục mặt.
- **Route:** `REGEN_PACKET` (không đính ảnh fail làm layout ref) + `BRIEF_FIX` cho dòng FG trong subframe.

### SC19-KF02a — Major DEF-3 (tay macro 3 ngón)
- Zoom 2× đếm ngón: bàn tay đặt trên gáy vở — điểm nhấn focal của master — chỉ có đúng 3 ngón có móng rõ, không ngón cái, không ngón thứ tư/út khuất hợp lý; mu tay phẳng liền thành một khối. Lỗi giải phẫu ở vùng focal, không chấp nhận Minor.
- **Intent-Lock KEEP:** góc trung thấp chéo cạnh bàn, tay đặt chắc lên gáy vở sờn, đèn dầu vàng chiếu rõ đốt tay/gáy vở, vai + ánh mắt thẳng hơi mờ phía trên, chén sứ mờ rìa trái, 0 chữ trên vở.
- **CHANGE:** bàn tay đủ 5 ngón (ngón cái tách rõ một phía, 4 ngón còn lại đếm được từng đầu ngón/móng), khớp/cổ tay liền mạch, tay trẻ mịn matte đúng ~24–26t.
- **Route:** `REGIONAL_INPAINT` vùng tay nếu producer giữ được mặt/ánh sáng master, hoặc `REGEN_PACKET`; sau sửa phải zoom đếm ngón lại.

## Bảng take

| Frame | Mode | Take | QA | Ghi chú |
|---|---|---|---|---|
| `SC19-KF01a` | MASTER_KF | `SC19-KF01a.png` | Minor | DEF-6 Minor: vở FG dày bìa da hơn vở mỏng khóa, tay FG mờ đọc 4 ngón (út khuất sau). Đạt: FG tay/vở che ~1/3, Quý 1 mũ phớt xám sạch râu căng mặt, đèn dầu hắt thật lên cằm/má, rèm đỏ + chai BG, 4 lớp rõ |
| `SC19-KF01c` | NEW_IMG | `SC19-KF01c.png` (=v2) | **Major** | DEF-6 Major: vành mũ thứ hai cắt ngang mép trên (zoom xác nhận), thành 2 mũ. Mặt/ánh sáng/cau mày đạt. Gen lại theo Intent-Lock trên |
| `SC19-KF01d` | EDIT_FROM_KF | `SC19-KF01d.png` | Minor | DEF-1 Minor: người dẫn trẻ bảnh kiểu idol, chưa plain ~24–26. Đạt: vai/vành mũ Quý FG mờ rìa phải, mắt thẳng không né, đèn dầu split mạnh, tay giữ vở đủ ngón đọc được |
| `SC19-KF01g` | NEW_IMG | `SC19-KF01g.png` (=v2) | PASS | Song cửa khép FG tối trái → quầng đèn dầu nhỏ MG → hai bóng đàn ông tách rời + tường đặc BG; đúng 2 người, Quý đội mũ, tối đặc có chủ đích, không hàng ngang |
| `SC19-KF02a` | MASTER_KF | `SC19-KF02a.png` | **Major** | DEF-3 Major: tay focal trên gáy vở chỉ 3 ngón (zoom đếm), thiếu ngón cái. Ánh sáng/bố cục/mặt đạt. Gen lại/inpaint theo Intent-Lock trên |
| `SC19-KF02b` | EDIT_FROM_KF | `SC19-KF02b.png` | Minor | DEF-7/6 Minor: Dutch tilt rất mạnh, vở mở FG dày trang trắng phát sáng hơn "mở nhẹ". Đạt: split vàng ấm trái / xanh lạnh phải, Quý 1 mũ né sáng, trang vở 0 chữ |
| `SC19-KF03a` | MASTER_KF | `SC19-KF03a.png` | PASS | Huyền quay lưng áo cánh kem + quần đen bên cửa sổ KS Sài Gòn (không ren đỏ, không lộ mặt), shutter FG phải, phòng đèn ấm MG, phố/sông/trời BG; chuyển sáng đêm→trời dịu đạt |
| `SC19-KF03c` | EDIT_FROM_KF | `SC19-KF03c.png` (=v2) | Minor | DEF-4/7 Minor: trời cam cháy rực kiểu postcard hoàng hôn, khung rộng hơn MS brief, pose silhouette trùng hệ KF03e/KF04a. Đạt: vô diện, cỏ FG mờ, đồi/sương BG |
| `SC19-KF03e` | NEW_IMG | `SC19-KF03e.png` | PASS | Bóng nhỏ đứng thẳng trên dải đất thấp, trời >3/4 khung hổ phách-xanh, vô diện tuyệt đối, đúng tỉ lệ nhỏ-giữa-rộng của brief |
| `SC19-KF04a` | MASTER_KF | `SC19-KF04a.png` | Minor | DEF-7 Minor: master gần như rhyme nguyên bố cục/pose silhouette-đồi-trời của KF03e (chỉ gần hơn + trời xanh nhạt hơn), chưa tách vai trò master. Đạt: cỏ FG mờ, ngược sáng viền vai, vô diện |
| `SC19-KF04c` | EDIT_FROM_KF | `SC19-KF04c.png` | Minor | DEF-7 Minor: bóng tóc dài tan trong sáng hơi ma mị, khung cửa sổ đọc yếu. Đạt: vô diện, split tối trái/sáng trắng ấm phải mạnh, không mặt/thời đại cụ thể |
| `SC19-KF05a` | MASTER_KF | `SC19-KF05a.png` | PASS | Rèm FG lớn trái + khe cửa xanh sớm → hai người lệch sâu hai phía bàn đèn dầu → tường/rèm đỏ BG; Quý 1 mũ, vở mỏng khép 0 chữ, đèn héo + xanh sớm đúng khóa |

## Kết luận

**REVISE 2 FRAMES:** gen lại/inpaint KF01c (2 mũ) + KF02a (tay 3 ngón) theo Intent-Lock trên, QA độc lập chấm lại vòng sau (zoom đếm ngón/mũ + regression check). 10 khung còn lại PASS/Minor giữ, chờ owner duyệt mắt cuối. Không ghi owner-approved, không commit/push.

## Producer regen 2 Major (2026-12-29, chờ QA lại — không phải verdict QA)

> Section image-producer (khác QA, không tự PASS). Owner ủy quyền gen SC19–20, Major gen lại Minor giữ. Không commit/push.

- **`SC19-KF01c-v3.png`** (1920×1080, NEW_IMG): route `REGEN_PACKET` từ brief đã `BRIEF_FIX` + `board-quy.png` (identity) + `SC19-KF05a.png` keeper (style/ánh sáng/phòng), **không đính ảnh fail**. `BRIEF_FIX` trong `subframes/SC16-20.md` dòng SC19-KF01c: FG "vành mũ phớt xám cắt sát phía trên mờ" → FG mép rèm tối + vai mờ ngoài trục mặt (cấm FG vành mũ); Khung/Chắn bỏ "vành mũ phớt phía trên", khóa đúng 1 mũ/0 vành thứ hai ở mép trên; LOCKED "đội mũ phớt xám" → "đội đúng 1 mũ phớt xám (0 vành mũ thứ hai/FG vành mũ)". Không đụng dialogue `05`. Producer soi full-size: đúng 1 mũ phớt xám liền crown/vành/băng trên đầu, mép trên chỉ rèm/bóng tối, cau mày đạo mạo sạch râu, đèn dầu hắt gắt từ dưới lên cằm/gờ mắt, FG vai/rèm mờ trái, nền tối sau gáy + khe teal xa phải. Chờ QA lại + owner duyệt.
- **`SC19-KF02a-v6.png`** (2048×1152, MASTER_KF): route `REGEN_PACKET` v3/v4/v5 (board người dẫn + KF05a style, không đính ảnh fail gốc) — producer đếm zoom cả 3 bản đều chỉ 4 đầu ngón/móng (thiếu/nhập ngón út) nên loại khỏi take, giữ trên đĩa ngoài timeline → `REGIONAL_INPAINT` vùng tay trên bản trung gian v5 ra **v6**: producer đếm đủ 5 đầu ngón/5 móng (ngón cái tách rõ phía trái gáy vở, út ngắn tách phải), vở mỏng sờn 0 chữ, chén sứ FG mờ trái, đèn vàng rõ đốt tay, rèm đỏ + khe teal BG. Điểm QA cần soi kỹ: mắt người dẫn hơi hướng xuống-phải thay vì thẳng ngang tuyệt đối, mặt vẫn bảnh hơn khóa plain (systemic Minor vòng 1), tay hơi dài/gân. Chờ QA độc lập zoom đếm ngón + regression, rồi owner duyệt.
- Take `06_COMIC_PAGE_DIRECTION.md` đã trỏ KF01c→v3, KF02a→v6 trạng thái chờ QA lại + owner duyệt; bản cũ giữ nguyên trên đĩa, không ghi đè lịch sử.

## QA độc lập chấm lại 2 khung gen lại (2026-12-29 vòng 2 — không owner-approved)

> Section image-qa độc lập (khác producer, chỉ review, không gen/sửa, không commit/push). Mở full-size 2/2 + crop zoom 2× mũ/mặt + dải mép trên KF01c-v3, tay focal + mặt KF02a-v6; đếm ngón tay bằng zoom và đối chiếu đếm điểm đầu ngón/móng (kết quả 4). Đối chiếu `subframes/SC16-20.md` §SC-19 KF01c/KF02a (kèm `BRIEF_FIX` FG rèm/vai) + Intent-Lock vòng 1.

**Kết luận vòng 2: REVISE 1 FRAME.** Toàn lô SC19 cập nhật: **PASS 4 / Minor 7 / Major 1 / Critical 0** (KF01c Major→Minor, KF02a vẫn Major). Internal QA không phải owner duyệt.

### `SC19-KF01c-v3.png` (1920×1080) — **Minor** `ACCEPT_MINOR` (owner chốt gu)
- **Fix Check (DEF-6 hai vành mũ): ĐẠT.** Đúng 1 mũ phớt xám liền crown + băng đen + vành trên đầu Quý; crop dải mép trên toàn chiều ngang chỉ có rèm đỏ/bóng tối + vai mờ trái, **0 vành/disc/ellipse thứ hai** ở mép trên, 0 FG vành mũ.
- **Director-Intent Regression Check: ĐẠT.** Cận 3/4 thấp lệch phải, cau mày đạo mạo (nếp giữa mày + miệng mím căng, không mỉa/hài), sạch râu, plain không idol, vét than sẫm + cà vạt; đèn dầu hắt thật từ dưới-trước lên cằm/má/sống mũi/tai, light split mạnh vàng ấm mặt vs rèm đỏ sau gáy vs khe teal + kệ chai tối xa phải; 4 lớp anti-stage thật (FG vai/rèm mờ che ~1/3 trái → MG Quý → near-BG rèm đỏ → far-BG khe teal/kệ tối), khác scale/blur/light, không dàn hàng/postcard.
- **Minor còn lại DEF-4/DEF-1:** trán dưới vành mũ vẫn sáng ấm cam, chưa chìm bóng lạnh như brief ("trán chìm bóng lạnh dưới mũ"); mặt hơi đầy/chững (đọc cuối 20s) so với khóa ~24–26t, tai hơi to nổi. Không phá khóa mũ/biểu cảm/ánh sáng — giữ chờ owner duyệt gu, không bắt gen lại.

### `SC19-KF02a-v6.png` (2048×1152) — **Major DEF-3** (tay focal vẫn thiếu 1 ngón)
- **Fix Check (DEF-3 tay 3 ngón): KHÔNG ĐẠT.** Crop zoom 2× vùng tay đếm được đúng **4 đầu ngón / 4 móng** (đối chiếu đếm điểm: 4), không phải 5 như producer báo: 1 ngón tách trái trên bìa vở + chỉ 3 ngón dài phía phải. Nếu ngón trái là ngón cái thì thiếu 1 trong 4 ngón còn lại; nếu là ngón trỏ thì vắng ngón cái — cả hai cách đọc đều thiếu 1 digit ở điểm focal macro của master, không hạ xuống Minor được. Đây là lần thứ hai cùng defect (v1: 3 ngón → v6: 4 ngón); v3–v5 producer cũng đã loại vì 4 ngón, nên inpaint vùng tay chưa giải quyết gốc.
- **Director-Intent Regression Check (ngoài tay): ĐẠT phần lớn.** Góc trung thấp chéo cạnh bàn Dutch nhẹ, tay đặt chắc lên vở mỏng sờn khép **0 chữ**, da tay trẻ mịn matte (hơi dài/gân — Minor phụ), đèn dầu vàng thật rõ đốt tay/gáy vở/mặt, split ấm vs rèm đỏ + khe cửa teal xa phải; 4 lớp anti-stage (FG chén sứ mờ lớn trái → MG tay/vở → near-BG mặt/vai người dẫn + rèm đỏ → far-BG khe teal), không stage phẳng.
- **Minor phụ DEF-1/DEF-7:** mặt người dẫn vẫn bảnh kiểu idol hơn khóa plain (systemic vòng 1), mắt hướng xuống-phải về phía vở/đối diện thấp thay vì thẳng ngang tuyệt đối như brief.
- **Intent-Lock KEEP:** bố cục chéo bàn, chén FG mờ, vở mỏng 0 chữ, đèn vàng đốt tay, rèm đỏ/khe teal, 4 lớp.
- **CHANGE:** bàn tay đủ **5 đầu ngón / 5 móng đếm được trên zoom** (ngón cái tách rõ một phía + 4 ngón còn lại, út ngắn tách riêng), khớp/cổ tay liền mạch, tay trẻ mịn.
- **Route:** `REGIONAL_INPAINT` vùng tay (giữ mặt/ánh sáng/bố cục master) hoặc `REGEN_PACKET` nếu inpaint tiếp tục ra 4 ngón; sau sửa QA độc lập zoom đếm ngón lại trước khi trình owner. Không đính bản fail làm layout ref cho regen toàn khung.

## Producer sửa tiếp KF02a sau QA vòng 2 (2026-12-29, chờ QA vòng 3 — không phải verdict QA)

> Section image-producer (khác QA, không tự PASS). Owner ủy quyền gen SC19–20, Major gen lại. Route `REGEN_PACKET` fresh: refer `board-nguoi-dan-toi.png` (identity plain ~24–26) + keeper `SC19-KF05a.png` (style/ánh sáng/phòng), **không đính ảnh fail v6/v1**. Intent-Lock KEEP: master cạnh bàn đêm Hà Nội, tay đặt chắc trên vở sờn mỏng khép 0 chữ, đèn dầu vàng rõ đốt tay, light split mạnh, 4 lớp anti-stage, mặt plain mắt thẳng, rèm đỏ + khe teal BG. CHANGE: đổi hẳn góc/tư thế tay để đếm được 5 đầu ngón/5 móng tách khe, không neo bố cục tay cũ. Không commit/push.

- **`SC19-KF02a-v7.png`** (2048×1152): tay phẳng xòe trên bìa nhìn chéo — producer soi full-size chỉ 4 đầu ngón rõ (ngón thứ tư khuất sau, móng không đếm đủ), tay quá to so với mặt, chén FG thành cốc lớn → **loại khỏi take**, giữ trên đĩa ngoài timeline.
- **`SC19-KF02a-v8.png`** (2048×1152, MASTER_KF, take hiện tại): camera cao chéo ~45° nhìn xuống mặt bàn, mu tay hướng lên camera, một tay duy nhất phẳng trên bìa vở, ngón xòe quạt trong mặt phẳng hình. **Producer crop zoom 2× vùng tay tự đếm đủ 5 đầu ngón / 5 móng**, từ sau-trên xuống dưới: (1) ngón út ngắn nhất, móng nhỏ phía trên-trái; (2) ngón nhẫn; (3) ngón giữa; (4) ngón trỏ; (5) ngón cái tách riêng phía dưới, hướng về camera — mỗi cặp ngón có khe bìa vở tối tách rõ, mỗi đầu ngón có bóng riêng trên nền bìa tương phản, không nhập/khuất. Vở mỏng sờn khép 0 chữ, chén sứ nhỏ FG mờ rìa trái, đèn dầu vàng hắt rõ đốt/móng tay, split ấm vs teal-đen, rèm đỏ phải + khe cửa teal trái, 4 lớp (chén FG → tay/vở MG nét → mặt/vai near-BG → rèm/khe teal far-BG), mắt người dẫn thẳng ngang sang trái (hết lỗi mắt xuống-phải của v6). Điểm QA cần soi kỹ: mặt còn hơi bảnh hơn khóa plain (systemic Minor), ngón tay hơi dài, vở hơi lớn. Chờ QA độc lập vòng 3 zoom đếm ngón + regression, rồi owner duyệt; không ghi owner-approved.

## QA độc lập chấm lại KF02a-v8 (2026-12-29 vòng 3 — không owner-approved)

> Section image-qa độc lập (khác producer, chỉ review, không gen/sửa, không commit/push). Mở full-size `SC19-KF02a-v8.png` (2048×1152) + crop zoom 2× vùng tay (đếm đầu ngón/móng, đối chiếu đếm điểm: 5) + crop zoom 2× mặt. Đối chiếu `subframes/SC16-20.md` §SC-19 KF02a + Intent-Lock vòng 1/2.

**Kết luận vòng 3: không còn Major ở SC19.** Toàn lô cập nhật: **PASS 4 / Minor 8 / Major 0 / Critical 0** (KF02a Major→Minor). Internal QA không phải owner duyệt.

### `SC19-KF02a-v8.png` (2048×1152) — **Minor** `ACCEPT_MINOR` (owner chốt gu)
- **Fix Check (DEF-3 tay thiếu ngón): ĐẠT.** Crop zoom 2× đếm đủ **5 đầu ngón / 5 móng tách khe rõ**: út ngắn nhất phía trên-trái (móng nhỏ), nhẫn, giữa, trỏ dài xòe quạt trên bìa, **ngón cái tách riêng phía dưới hướng về camera**; mỗi ngón có bóng riêng trên bìa vở tối, khớp/cổ tay/cuff liền mạch, 0 ngón nhập/khuất/thừa. Hết lỗi 3 ngón (v1) → 4 ngón (v6).
- **Director-Intent Regression Check: ĐẠT phần lớn.** Tay đặt chắc phẳng trên **vở mỏng sờn khép 0 chữ** (bìa trống tuyệt đối, gáy/mép trang mòn rìa trái), đèn dầu vàng hắt thật từ trước-trái rõ đốt/móng tay + nửa mặt, light split mạnh ấm vàng tay/mặt vs khe cửa teal trái vs rèm đỏ phải; 4 lớp anti-stage thật khác scale/blur/light (FG chén sứ hoa xanh cắt rìa trái → MG tay/vở nét focal → near-BG mặt/vai người dẫn lệch phải → far-BG khe teal + rèm đỏ), bàn chéo lệch trục, không dàn hàng/postcard; mắt thẳng ngang sang trái, kiên định không né (hết lỗi mắt xuống-phải v6), `[NO-HUMOR ZONE]` 0 đùa, 0 chữ/UI.
- **Minor còn lại:** DEF-1 mặt vẫn bảnh sắc nét kiểu idol (hàm gọn, mày rậm) hơn khóa plain ~24–26t — systemic Minor vòng 1, không riêng khung này; DEF-3 tay tiền cảnh phóng đại theo phối cảnh (ngón dài, đốt tay gân/nhăn hơi già hơn tuổi khóa) và vở khổ lớn hơn vở mỏng thường, tay phẳng trên bìa thay vì ôm gáy vở như brief gốc — đọc vẫn là cái đặt tay dứt khoát, không phá subtext cam kết. Giữ chờ owner duyệt gu, không bắt gen lại.


## Owner duyệt — 2026-12-29

Owner duyệt toàn bộ take SC19 (12 hình) ngày 2026-12-29. Trạng thái take trong `06_COMIC_PAGE_DIRECTION.md` đã cập nhật thành owner duyệt 2026-12-29.
