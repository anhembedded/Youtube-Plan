# IMAGE_QA_LOG — SC-15 Về Bắc (2026-12-29, chờ owner duyệt)

> QA section độc lập (không phải producer, không gen/sửa take). Đối chiếu `subframes/SC13-15.md` §SC-15, skill `youtube_plan_image_qa`, `rules/image-qa.md` AMN-16, mặt Huyền `ref-08-huyen-age20-challenging.png` (identity-only, tuổi đích 24–26). Soi contact sheet toàn bộ 34 + crop mặt/tay/phản chiếu các khung cận. Minor giữ, Major liệt kê gen lại. Internal QA không phải owner duyệt.

## Tổng hợp

- Nhịp gen: **34** (9 MASTER_KF 2048×1152: KF01a/02a/03a/04a/05a/06a/07a/08a/09a + 25 NEW_IMG/EDIT_FROM_KF 1920×1080). Đúng danh sách file trên đĩa, không thừa/thiếu.
- Kết quả: **PASS 12 / Minor 18 / Major 4 / Critical 0** → **REVISE 4 FRAMES** trước khi vào timeline.
- Điểm mạnh thật: anti-stage đạt toàn lô (FG che khuất xe kéo/cột/rèm, Z-depth 3 lớp, không dàn hàng ngang, không catalog pose); thơ ẩn dụ mạnh ở KF02a (mảnh tin + biển xám), KF07a hero ngã ba (2 cửa + đèn phố + vệt đỏ xa + bóng dài), KF09b/09e (vở + đèn dầu). 0 chữ đọc được, 0 watermark/logo. Da/tay mịn matte, impasto ở vải/gỗ/tường — không sần vữa (DEF-8 đạt).
- Mặt Huyền vs ref-08: cùng họ nét (mày thẳng, mắt dài, môi đầy, tóc đen dài), tuổi đọc 22–26, không già 30+, không hốc hác. Áo trắng ref-08 không lọt vào cảnh. Má/mày/mắt tự nhiên; chỉ KF04d/KF08f má-môi hơi hồng hơn mặt mộc khóa (Minor).
- Outfit bối cảnh đạt: về Bắc = măng tô dạ than cũ + áo dài xám sờn + va ly da nâu nhỏ + không trang sức (KF02b→KF07g nhất quán); ký ức nhà Kim xó bếp/ghế trống (KF05a/05c), Kim vét xám đi ngang không nhìn; cha vét thẳng quay lưng (KF06b); bà ấm **áo đen** khung cửa đỏ (KF08a, đúng khóa cấm áo đỏ cho bà ấm); đời đèn đỏ = áo dài lụa đỏ sẫm cổ đứng + stud nhỏ (KF08e/08f/09a, nối SC-01). Caveat khóa cũ chưa chốt: Kim xám/cha vét thẳng theo brief hiện hành, không tự đổi sang khóa chat cũ (Kim trắng/cha khăn xếp).

## Major — gen lại (4, REGEN_PACKET, cấm dùng ảnh fail làm ref)

1. **`SC15-KF04c`** — DEF-7/DEF-2 Major: bóng ký ức thành **"ma" xanh lá bão hòa cao** đứng tách hẳn bên cạnh Huyền, hào quang sáng, chân tan biến, quần trắng rõ — đọc là hồn ma literal, không phải "bóng mờ nhạt màu chồng sau lưng" theo brief; màu xanh cũng không có khóa. KEEP: Huyền măng tô than + va ly hiện tại, phố xám FG xe kéo. CHANGE: bóng bà tham tá xưa **chồng mờ ngay sau lưng** Huyền, giảm bão hòa ấm nhạt, không hào quang, không tan chân kiểu ma, áo dài sang màu trầm nhạt.
2. **`SC15-KF05b`** — DEF-7 Major: khung **nghiêng dutch ~15°**, phòng lầu ấm chỉ còn ô sáng nhỏ trên cao, 2/3 khung đen đặc không đọc được xó bếp — hai lớp ký ức (lầu ấm → bếp tối) không kể được bằng hình, góc kỳ cục. KEEP: 0 người, memory-pull giảm bão hòa. CHANGE: trục ngang ổn định, khung cửa/cột FG, phòng lầu vàng nhạt đọc rõ một phía bị mảng bếp ám khói lấn dần phía còn lại.
3. **`SC15-KF06e`** — DEF-7 Major (copy): gần **trùng bố cục/góc cổng nhà cha của master KF06a** (cùng tường, cổng gỗ, ngõ phải, chỉ tối hơn) — không đạt brief "nhìn xuyên vào khoảng râm trống **dưới mái cổng**, thềm trống, trụ cổng FG"; cụm cổng KF06a/06b/06e thành 3 khung na ná. KEEP: 0 người, khoảng trống ẩn dụ. CHANGE: góc thấp **dưới mái cổng nhìn ra**, thềm gạch trống chiếm FG/MG, ngõ chiều muộn BG — khác hẳn master.
4. **`SC15-KF08i`** — DEF-7/DEF-6 Major: ba không gian bị ép thành **một phòng cutaway mở thẳng ra biển** (cửa kính cao sát sàn kiểu hiện đại, tàu sát nhà), phòng Kim có đèn bàn chụp vải + tranh treo đọc hiện đại, góc đèn đỏ chỉ là giường trống không người — vi phạm khóa "dissolve/vignette mềm, CẤM cutaway dollhouse", vật lý không gian sai. KEEP: 3 tông đỏ đục/vàng lạnh/xám bạc, 0 người rõ. CHANGE: 3 lớp mờ hòa mềm theo chiều sâu (rèm đỏ FG → phòng Kim MG → tàu biển BG) không viền ô, không cửa kính hiện đại, không đèn chụp vải.

## Systemic (không chặn riêng từng khung, producer lưu ý khi gen lại)

- **Pose cằm ngước profile lặp** KF03c/KF07g/KF08e/KF08f: "thách thức" là nét mặt, không phải thái độ — 4 khung cùng ngước cằm nhìn lên làm Huyền thành kiêu/thơ mộng, giảm mệt mỏi phẩm giá. Gen lại các Major trên tránh lặp pose này.
- **Copy cụm phố/cổng:** KF07b gần trùng bố cục KF04a (chỉ thêm đèn chiều muộn — đọc như rhyme có chủ ý nên Minor), KF06b trùng cổng KF06a (thêm bóng cha nên Minor); KF06e trùng mà không thêm truyện nên Major ở trên.
- Tóc Huyền xõa rối dài mọi bối cảnh (bến, phòng trọ, tàu, phố) — nhất quán trong lô nhưng hơi "hoang" so với người vừa đi tàu nghìn cây số giữ phẩm giá; va ly trôi hình (giỏ/hộp ở KF04a/KF07b vs va ly da KF02d/KF08a). Minor continuity, không gen lại vì lý do này.

## Bảng take

| Nhịp | Mode | Take | QA | Ghi chú |
|---|---|---|---|---|
| `SC15-KF01a` | MASTER_KF | `SC15-KF01a.png` | PASS | Toa đêm ngược hướng SC-13, đồng tối qua kính, lớp FG ghế/BG ruộng đủ, thơ đạt |
| `SC15-KF01b` | NEW_IMG | `SC15-KF01b.png` | Minor | DEF-7 Minor: đọc là phố/cổng xe kéo, ga/tàu không rõ; Huyền va ly nhỏ phải khung đúng ý xa lạ |
| `SC15-KF02a` | MASTER_KF | `SC15-KF02a.png` | PASS | Tĩnh vật mảnh tin gấp (0 chữ) + biển xám + tàu xa, ghi đè note literal đạt, thơ mạnh |
| `SC15-KF02b` | NEW_IMG | `SC15-KF02b.png` | PASS | Profile khô lạnh đúng ref-08 họ nét, măng tô than, tờ tin + va ly, tàu lùi sương |
| `SC15-KF02d` | EDIT_FROM_KF | `SC15-KF02d.png` | Minor | DEF-3 Minor: ngón tay trên khóa va ly hơi dài, tóc xõa rối che mặt; phòng trọ trống + giường sắt đúng |
| `SC15-KF03a` | MASTER_KF | `SC15-KF03a.png` | Minor | DEF-5 Minor: phản chiếu kính đọc như mặt thứ hai nhìn ra, vẫn mờ hợp vật lý đêm; mặt mộc mệt + va ly sát chân đạt |
| `SC15-KF03c` | EDIT_FROM_KF | `SC15-KF03c.png` | Minor | DEF-7 Minor: cằm ngước cao hơi xuất thần khi nghe còi; toa tối sâu, outfit đúng |
| `SC15-KF04a` | MASTER_KF | `SC15-KF04a.png` | Minor | DEF-6 Minor: va ly đọc như giỏ/hộp quai xách; FG xe kéo + Huyền bất động giữa phố đông đạt anti-stage |
| `SC15-KF04c` | NEW_IMG | `SC15-KF04c.png` | **Major** | DEF-7/2: bóng ký ức thành ma xanh bão hòa đứng tách, hào quang, tan chân — gen lại (mục Major 1) |
| `SC15-KF04d` | EDIT_FROM_KF | `SC15-KF04d.png` | Minor | DEF-1/8 Minor: má-môi hơi hồng, tuổi đọc ~20–22 trẻ hơn khóa 24–26; mặt đủ lớn 3/4, mắt lạc hướng đạt |
| `SC15-KF04e` | NEW_IMG | `SC15-KF04e.png` | PASS | Lưng Huyền + va ly trước hai ngả phố, lớp mái hiên FG, thơ "hai nhà đều mở" đạt |
| `SC15-KF05a` | MASTER_KF | `SC15-KF05a.png` | PASS | Ghế trống xó bếp + Kim vét xám đi ngang không nhìn, đúng subtext đồ thừa |
| `SC15-KF05b` | NEW_IMG | `SC15-KF05b.png` | **Major** | DEF-7: nghiêng dutch, đen đặc, lầu ấm/xó bếp không đọc được — gen lại (mục Major 2) |
| `SC15-KF05c` | EDIT_FROM_KF | `SC15-KF05c.png` | PASS | Chậu thau FG + giường đơn góc tường ám khói, lạnh lẽo đúng ký ức |
| `SC15-KF05e` | NEW_IMG | `SC15-KF05e.png` | PASS | Cửa gỗ nhà Kim hé chiều lạnh, then không cài, khoảng cách vô hình đạt |
| `SC15-KF06a` | MASTER_KF | `SC15-KF06a.png` | PASS | Tường cổng nhà cha râm lạnh từ ngoài ngõ, bóng cây FG, đúng master |
| `SC15-KF06b` | NEW_IMG | `SC15-KF06b.png` | Minor | DEF-7 Minor: trùng góc cổng KF06a, cái lườm withheld chỉ còn lưng vét thẳng — vẫn kể được khước từ |
| `SC15-KF06c` | EDIT_FROM_KF | `SC15-KF06c.png` | Minor | DEF-1/7 Minor: chị đọc ~32–35 già hơn khóa 28–30, tay khâu vải thay vì kéo tay áo hỏi khẽ; mẹ im góc bếp BG đúng hai lớp |
| `SC15-KF06e` | NEW_IMG | `SC15-KF06e.png` | **Major** | DEF-7 copy: trùng bố cục master KF06a, không phải dưới mái cổng — gen lại (mục Major 3) |
| `SC15-KF07a` | MASTER_KF | `SC15-KF07a.png` | PASS | Hero 2.5D đạt: ngã ba chiều tối, hai cửa chưa đóng, đèn phố bóng dài, vệt đỏ xa; Huyền hơi nhỏ nhưng đúng ý bị nuốt |
| `SC15-KF07b` | NEW_IMG | `SC15-KF07b.png` | Minor | DEF-7 Minor: bố cục gần trùng KF04a (rhyme phố, thêm đèn muộn); bất động giữa dòng người đạt |
| `SC15-KF07d` | EDIT_FROM_KF | `SC15-KF07d.png` | Minor | DEF-3/6 Minor: chỉ một giày rõ, giày hơi chunky chưa đọc cao gót mòn; đường gạch kéo sâu + va ly sát chân đạt |
| `SC15-KF07f` | NEW_IMG | `SC15-KF07f.png` | Minor | DEF-7 Minor: cửa phải đọc đóng kín hơn "không cài chặt", cửa trái hé; bố cục kép 2 cửa không cutaway đạt |
| `SC15-KF07g` | EDIT_FROM_KF | `SC15-KF07g.png` | Minor | DEF-7 Minor: profile cằm ngước lặp pose; ranh sáng/tối trùm vai + đốm đỏ xa thơ đạt |
| `SC15-KF08a` | MASTER_KF | `SC15-KF08a.png` | PASS | Bà ấm áo đen to béo khung cửa đỏ mở đón, Huyền lưng măng tô + va ly bước vào, tay/mặt tự nhiên |
| `SC15-KF08b` | NEW_IMG | `SC15-KF08b.png` | PASS | Phố đèn đỏ rèm gỗ, xe kéo FG, phản chiếu ướt, kín đáo không phô bày |
| `SC15-KF08e` | NEW_IMG | `SC15-KF08e.png` | Minor | DEF-7 Minor: cằm ngước profile lặp; áo dài đỏ sẫm + rèm + đèn lồng, nóng/lạnh đạt |
| `SC15-KF08f` | EDIT_FROM_KF | `SC15-KF08f.png` | Minor | DEF-7/8 Minor: không thấy nét cười vừa tắt (môi phẳng sẵn), má hơi hồng, cằm ngước; stud nhỏ đúng khóa |
| `SC15-KF08h` | NEW_IMG | `SC15-KF08h.png` | Minor | DEF-7 Minor: FG chân bàn/ghế mờ chiếm trái khung hơi nặng; va ly cạnh ghế dưới đèn đỏ trầm đúng ý |
| `SC15-KF08i` | NEW_IMG | `SC15-KF08i.png` | **Major** | DEF-7/6: cutaway phòng mở ra biển, cửa kính/đèn bàn hiện đại — gen lại (mục Major 4) |
| `SC15-KF09a` | MASTER_KF | `SC15-KF09a.png` | Minor | DEF-6 Minor: 2 chai cao trong đọc chai rượu hơn chai bia, thêm ly, vở trên bàn thay vì bên gối; Huyền đỏ mắt khô + đèn dầu khớp SC-01 |
| `SC15-KF09b` | NEW_IMG | `SC15-KF09b.png` | PASS | Vở sờn mở trang cuối 0 chữ, đèn dầu, chai FG mờ, macro vật chứng đạt |
| `SC15-KF09c` | EDIT_FROM_KF | `SC15-KF09c.png` | Minor | DEF-7 Minor: nửa phải tối trống lớn, trang vở FG rất lớn; hòa đèn dầu nối hiện tại đạt |
| `SC15-KF09e` | NEW_IMG | `SC15-KF09e.png` | Minor | DEF-3 Minor: ngón tay người kể hơi dài/thuôn trên gáy vở; tay áo vét sẫm, 2 chai + đèn dầu BG đúng hook SC-16 |

## Kết luận

**REVISE 4 FRAMES:** `SC15-KF04c`, `SC15-KF05b`, `SC15-KF06e`, `SC15-KF08i` gen lại REGEN_PACKET theo KEEP/CHANGE ở trên (không dùng ảnh fail làm ref, không patch). 30 khung còn lại (PASS 12 + Minor 18) giữ, chờ owner duyệt mắt cuối. Không sửa take `06`, không commit.

## QA lại v2 — 4 khung Major cũ (2026-12-29, chờ owner duyệt)

> QA section độc lập chấm lại `KF04c-v2/KF05b-v2/KF06e-v2/KF08i-v2` (đều 1920×1080, NEW_IMG) theo mục Major 1–4 ở trên + brief `subframes/SC13-15.md` §SC-15; soi full-size cả 4 + crop mặt/tay KF04c đối chiếu `ref-08-huyen-age20-challenging.png` (identity-only, tuổi đích 24–26). Mỗi khung chấm đủ Fix Check + Director-Intent Regression Check. Không gen/sửa take, không sửa `06`. Internal QA không phải owner duyệt.

**Kết quả v2: PASS 1 / Minor 3 / Major 0 / Critical 0** → 4/4 hết Major, giữ chờ owner duyệt mắt cuối (thay 4 take Major cũ trong timeline ứng viên; bản cũ giữ trên đĩa).

| Take v2 | QA | Fix Check (lỗi Major cũ) | Director-Intent Regression Check |
|---|---|---|---|
| `SC15-KF04c-v2.png` | Minor | **Đạt:** hết ma xanh bão hòa/hào quang/quần trắng — bóng xưa nâu ấm nhạt, mờ chồng ngay sau lưng phải Huyền, profile quay xa, tan mềm xuống dưới; Huyền hiện tại măng tô than + áo dài xám sờn + va ly da nâu, FG xe kéo mờ trái, phố xám + tàu điện BG | Subtext/eyeline giữ: mặt 3/4 đủ lớn đúng họ nét ref-08 (mày thẳng, mắt dài, môi đầy), tuổi đọc ~23–25, mắt khô lạc phải, không cằm ngước kiêu; tay cầm va ly đủ ngón, da mịn matte. Minor DEF-7/1: bóng xưa áo nâu trầm chưa đọc rõ "sang trọng bà tham tá" (dễ đọc người thứ hai), tóc hai lớp cùng xõa rối, môi hơi hồng hơn mặt mộc khóa — giữ, owner quyết |
| `SC15-KF05b-v2.png` | Minor | **Đạt:** hết nghiêng dutch/đen đặc — trục ngang ổn định, cột gỗ FG giữa, phòng lầu vàng sáng đọc rõ bên trái (giường màn, cửa chớp), mảng bếp ám khói bên phải (bếp gạch, thau, kệ bát) lấn dần, 0 người, 0 chữ | Hai lớp ký ức kể được bằng sáng→tối đúng subtext. Minor DEF-7/8: hai phòng kề nhau cùng sàn đọc hơi dàn trải kiểu hai ô cạnh nhau, mất trục dọc "lầu sụp xuống bếp"; sáng phòng lầu bão hòa/nắng rõ hơn "vàng nhạt héo, giảm bão hòa ký ức" — chưa tới cutaway dollhouse (có cột/khung cửa FG, sàn hòa một mặt phẳng), giữ |
| `SC15-KF06e-v2.png` | PASS | **Đạt:** hết copy master KF06a — góc thấp dưới mái cổng ngói (mái đè FG trên khung), thềm đá trống chiếm FG/MG, trụ cổng trái, ngõ gạch vắng chiều muộn BG vệt nắng tắt, 0 người, 0 chữ | Đúng subtext khoảng trống không lời; xám lạnh Hà Nội, eye path trụ→thềm trống→ngõ sâu; đối xứng ngõ là quiet-hold có chủ ý, không stage. Không regression |
| `SC15-KF08i-v2.png` | Minor | **Đạt:** hết cutaway/cửa kính hiện đại/đèn chụp vải — rèm đỏ + đèn lồng đỏ FG trái → phòng khách Kim vàng lạnh MG (ghế gỗ, đèn dầu, tranh) → biển xám bạc + tàu xa khói mờ BG phải, hòa vignette mềm không viền ô, 0 người, 0 chữ | Ba tông đỏ đục/vàng lạnh/xám bạc + eye path đúng brief, tàu nhỏ xa đúng "lướt đi xa". Minor DEF-7: biển chiếm hơn nửa khung, góc đèn đỏ chỉ còn rèm/đèn (không giường/va ly nên lớp Huyền mỏng hơn hai lớp kia), sàn phòng hòa vào mặt biển hơi đọc phòng mở ra nước — là dissolve có chủ ý, giữ |

**Kết luận v2:** không còn Major/Critical trong 4 khung gen lại; SC-15 ứng viên = 30 khung giữ cũ (PASS 12 + Minor 18) + 4 bản v2 trên (PASS 1 + Minor 3), chờ owner duyệt. Không sửa take `06`, không commit.

## Independent QA tactile mới — 2026-12-29 (section tách producer, chờ owner duyệt)

> Soi full-size 1920×1080 + crop phóng tay/bóng đếm ngón, đối chiếu brief `subframes/SC13-15.md` §SC-15. Không gen/sửa/commit. Internal QA không phải owner duyệt.

| Frame | QA | Nhận xét / DEF | Fix route |
|---|---|---|---|
| `SC15-KF08g.png` | Minor | DEF-3/7 Minor: tay/cánh tay phải hòa vào thân áo dài đỏ sẫm, không đọc rõ bàn tay; bóng quay lưng hơn "quay nghiêng" brief. Rèm đỏ FG hai dải ép khung, tóc xõa dài, áo kín cổ 0 phô bày, đèn dầu BG, redlight-teal đạt. | `ACCEPT_MINOR` |
| `SC15-KF08h2.png` | PASS | Tay đặt phẳng đủ 5 ngón tách tự nhiên (út có đầu ngón sau áp út), da matte, tay áo lụa đỏ sẫm, **4 đồng xu relief mờ 0 chữ/mệnh giá đọc được**, chén trà sứ FG mờ, bàn gỗ xước, ánh đỏ trầm — đối chiếu chai lì vs tay siết chăn SC14 đạt. | — |
| `SC15-KF08j.png` | Minor | DEF-7 Minor: song cửa gỗ nặng/nét và trục khung nghiêng nhẹ, đọc hơi như song sắt; phố ướt chỉ chiếm nửa phải. POV trong rèm đỏ hai bên, đường đá ướt phản đèn vàng, 0 người/0 chữ/0 xe hiện đại/0 hạt mưa procedural, chốt câu tự vấn đạt. | `ACCEPT_MINOR` |

**Verdict tactile SC15: PASS 1 / Minor 2 / Major 0 / Critical 0 — đủ điều kiện trình owner duyệt.**


## Owner duyệt — 2026-12-29

Owner duyệt toàn bộ take SC15 (37 hình) ngày 2026-12-29. Trạng thái take trong `06_COMIC_PAGE_DIRECTION.md` đã cập nhật thành owner duyệt 2026-12-29.
