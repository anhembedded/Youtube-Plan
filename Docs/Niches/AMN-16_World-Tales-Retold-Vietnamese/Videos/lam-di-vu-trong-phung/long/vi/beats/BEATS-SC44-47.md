# BEATS SC44–47 — Làm Đĩ AMN-16 (đèn đỏ)

> Nhịp inset + crop panel. **16 inset gen mới** (SC44×6, SC45×2, SC46×4, SC47×4) + **11 crop panel** từ master theo `CROP-COORDINATES-REAL.md` (PG44A/PG45/PG46/PG47; PG44B thực tế 6 panel lệch direction nên không crop — dùng inset thay).
> Mỗi lượt gen đính đủ 4 refer: master trang tương ứng (PG44A/PG44B/PG46/PG47) + anchor Huyền đèn đỏ `12-huyen-den-do-anchor.png` + anchor bà chủ `10-ba-chu-anchor.webp` + style refer `PG45.webp`. Gen theo sheet 2×2 để giữ identity/style, cắt thành từng khung 16:9 toàn khung, không band, không chữ/UI.
> Thời lượng ước theo pace voice **3,05 từ/s** trên toàn bộ dòng T-ID trong `05_SCRIPT.md` (kể cả phần dẫn nhập thoại), cộng nghỉ ghi trong script khi đáng kể. Beat thường 3–6s; SC45 nhịp lặng ~8s/beat. Beat ghi "(trở lại)" = dùng lại file với push-in/crop khác, không giữ nguyên khung tĩnh.
> Nguyên tắc: hình không minh họa câu thoại. Mỗi beat một job điện ảnh: supplement (hình nói điều thoại không nói) / counterpoint (hình cãi hoặc lật nghĩa thoại) / withhold (giấu mặt, giấu khách, giấu quyết định). Test tắt tiếng: nhẫn cạnh sổ nợ → bóng sau cửa khép → kim khâu mẹ dừng → tay che chỗ tên → giọt mực đen → gương phủ khăn → một dòng trong vở → ấm trà và khách cười → mắt khách liếc ngang → đồng hồ trắng số khuya → khách tránh mắt ra về → tay bà chủ chỉnh cổ áo → gương cười, mặt thật không → sổ nợ trao tay, tàu mờ. Kể được không cần tiếng.

## SC44 — Vào làng chơi (T179–T183 · ~88,3s voice)

| # | Cue | Job điện ảnh (một dòng) | File | Ước |
|---|---|---|---|---|
| 44.1 | T179 đầu "Cha tôi gả tôi…" | turn — Huyền liệt kê đều, mắt thẳng, không khóc; thoại gánh, hình giữ phẩm giá | `assets/SC44-P1-G1-v2.webp` (gen 16:9 toàn khung thay crop panorama; đính PG44A+12+10+PG45) | 5,5s |
| 44.2 | T179 "Người tình trả giá tôi bằng hai chiếc nhẫn" | supplement/vật chứng — hai nhẫn cũ cạnh sổ nợ đóng, tay Huyền lơ lửng không chạm: giá cũ và giá mới cùng một bàn | `assets/SC44-IN01.webp` | 5,0s |
| 44.3 | T179 cuối "Giờ đến bà…" | counterpoint — trở lại mặt Huyền push-in chậm; câu kết tội nói bằng mắt khô, không cần flashback cha/chồng/người tình | `assets/SC44-P1-G1-v2.webp` (trở lại, push-in phía Huyền) | 5,2s |
| 44.4 | T180 "Ở đây ít ra cô biết rõ giá của mình" | react — bà chủ phẳng mở sổ, quạt khẽ; quyền lực nằm ở sự bình thản | `assets/SC44-P1-G2-v2.webp` (gen 16:9 qua vai bà chủ, Huyền nhìn bà chủ không nhìn camera) | 5,5s |
| 44.5 | T180 cuối "…bắt cô cảm ơn" | withhold — chỉ bóng Huyền ngồi thẳng trên tường cạnh cửa khép, bóng quạt dừng; giấu mặt để câu thoại tự đau | `assets/SC44-IN02.webp` | 5,6s |
| 44.6 | T180.1 đầu "Mẹ cô ngày xưa không dám trả lời" | counterpoint/echo — tay mẹ già khâu vải đen, kim dừng giữa mũi chỉ, ánh đỏ phòng khác rỉ vào mép khung; mẹ im lặng được hình nói thay | `assets/SC44-IN03.webp` | 4,8s |
| 44.7 | T180.1 "Đàn bà sinh ra đã có giá…" | counterpoint — echo mẹ trong vệt sáng mờ sau bà chủ, sổ nợ giữa hai lớp hình (crop master) | `assets/SC44-P1-G3.webp` (crop PG44A G3) | 4,8s |
| 44.8 | T180.1 "Cha mẹ ra giá bằng lễ giáo, chồng ra giá…" | supplement — trở lại bà chủ qua vai/crop hẹp; người ra giá hiện tại nói thay mọi người ra giá cũ | `assets/SC44-P1-G2-v2.webp` (trở lại, crop hẹp phía sổ) | 4,7s |
| 44.9 | T180.1 cuối "…cô tự ra giá cho mình" | withhold — trở lại echo mẹ, push-in vào kim chỉ dừng; "tự ra giá" đặt cạnh đời mẹ không được chọn | `assets/SC44-IN03.webp` (trở lại, push-in) | 4,7s |
| 44.10 | T181 đầu (im lặng rồi nói rõ) | supplement/khoảng cách quyền lực — vai bà chủ đen lớn mờ tiền cảnh, Huyền nhỏ xa nhưng lưng thẳng mắt khô, sổ nằm giữa hai người | `assets/SC44-IN04-v2.webp` | 4,8s |
| 44.11 | T181 "Đừng ghi tên thật của tôi" | evidence/phẩm giá giấu cảm xúc — tay Huyền giữ mép sổ, ngón che đúng chỗ tên, tay bà chủ cầm bút chờ ngoài mép khung | `assets/SC44-IN05-v2.webp` | 5,0s |
| 44.12 | T182 đầu "Bà chủ chấm mực, viết một cái tên khác" | transition bằng vật/màu — macro ngòi bút nhấc khỏi giọt mực đen loang trên giấy trắng, không một chữ đọc được; tên giả chỉ là vết mực | `assets/SC44-IN06-v2.webp` | 5,5s |
| 44.13 | T182 cuối "…chính thức bước vào làng chơi" | supplement — trở lại hai bàn tay hai màu áo quanh sổ, push-in phía bút/lọ mực; nghi thức ghi tên thay cho mọi cảnh bước qua cửa | `assets/SC44-IN05-v2.webp` (trở lại, push-in phía bút lơ lửng) | 5,6s |
| 44.14 | T183 đầu "Bà chủ nói đúng một nửa…" | counterpoint — trở lại nhẫn + sổ đóng; nửa đúng nằm ở vật chứng, không ở lời bào chữa | `assets/SC44-IN01.webp` (trở lại, pan chậm) | 5,0s |
| 44.15 | T183 "…ai cũng nhân danh tình thương, lễ giáo" | withhold — trở lại bóng sau cửa khép, vệt sáng dưới khe cửa; ngoài kia giả vờ, trong này cửa đóng thật | `assets/SC44-IN02.webp` (trở lại, giữ lâu) | 5,5s |
| 44.16 | T183 "Ở đây thì khác, giá ghi rõ trong sổ" | evidence — trở lại bà chủ/sổ crop hẹp; sổ rõ giá nhưng trang giấy không chữ cho khán giả đọc — rõ với cô, kín với ta | `assets/SC44-P1-G2-v2.webp` (trở lại, crop sổ trắng) | 5,5s |
| 44.17 | T183 cuối "Ít ra ở đây, người ta không giả vờ" + nghỉ 0,85s | hold/transition — giọt mực đen giữ nguyên, ánh đỏ phản chiếu rất nhẹ trên mực ướt; cắt sang gương phủ SC45 bằng cùng một vệt sáng | `assets/SC44-IN06-v2.webp` (trở lại, hold) | 5,6s |

## SC45 — Đêm đầu tiên (T184 · ~23,0s + nghỉ 1,6s) — [NO-HUMOR], không gợi dục, không khách

| # | Cue | Job điện ảnh (một dòng) | File | Ước |
|---|---|---|---|---|
| 45.1 | T184 đầu "Đêm đầu tiên sau cánh cửa đèn đỏ…" | withhold — gương phủ khăn chiếm khung, Huyền chỉ là bóng lưng nhỏ mờ trước cửa khép khe sáng; đêm đầu bị giấu hoàn toàn, chỉ còn phẩm giá và khoảng cách | `assets/SC45-IN01.webp` | 8,0s |
| 45.2 | T184 giữa "Tiếng nhạc vọng từ phòng khách, tiếng ly chạm, tiếng cười đàn ông" | counterpoint — Huyền đứng lưng 3/4 thẳng lặng trước gương phủ khăn, tay chắp sau lưng, không nhìn gương; tiếng cười ngoài phòng cãi với sự lặng trong khung | `assets/SC45-P1-G1-v2.webp` (gen mới 16:9 toàn khung: lưng 3/4 áo đỏ kín lưng tóc xõa dài trước gương phủ khăn + cửa khép khe sáng, không giường/không người khác; đính PG45 + `12-huyen-den-do` + `10-ba-chu`) | 8,0s |
| 45.3 | T184 cuối "hôm nay tôi không soi gương" + lặng 1,6s | supplement/hold — cận tay dừng trên một dòng mực mờ không đọc được, bút đã đặt xuống, hộp son đỏ xa mờ không chạm; giữ nguyên khung qua hết khoảng lặng | `assets/SC45-IN02.webp` | 8,6s |

> Dự phòng: `assets/SC45-P1-G2.webp` (crop PG45 G2, tay trên vở) nếu cần nhịp thứ tư — nhưng 3 beat lặng dài đúng tinh thần cảnh hơn.
> Lưu ý continuity: script T184 ghi "tóc uốn ôm vai" nhưng anchor/memory đã chốt tóc đen xõa dài qua vai mọi giai đoạn — inset theo anchor, không theo chữ script ở điểm này.

## SC46 — Khách đủ hạng (T185–T189 · ~38,4s) — châm biếm chỉ nhắm khách, Huyền bị withhold

| # | Cue | Job điện ảnh (một dòng) | File | Ước |
|---|---|---|---|---|
| 46.1 | T185 đầu "Từ đó, khách tìm tới đủ hạng…" | establish/counterpoint — dãy khách quanh bàn trà tiền cảnh, Huyền chỉ bóng phục vụ xa mờ; máy quay phán xét khách, không phô bày cô | `assets/SC46-P1-G1-v2.webp` (gen mới 16:9 toàn khung: dãy khách nam trung niên quanh bàn trà, Huyền chỉ vệt áo đỏ mờ hậu cảnh xa mép phải; đính PG46 + `12-huyen-den-do` + `10-ba-chu` + style PG45) | 4,6s |
| 46.2 | T185 "ai cũng bị hút bởi vẻ đẹp của Huyền…" | counterpoint — ấm trà khổng lồ tiền cảnh, khách cười nói phía sau, chỉ vệt tay áo đỏ mờ mép khung; vẻ đẹp bị giấu, cơn khát của khách lộ ra | `assets/SC46-IN01.webp` | 4,6s |
| 46.3 | T185 cuối "Có ông ban ngày giảng luân lý, có ông làm thơ…" | supplement — trở lại dãy khách push-in chậm qua mặt từng ông; "đủ hạng" đọc trên mặt khách, không cần minh họa thơ/luân lý | `assets/SC46-P1-G1-v2.webp` (trở lại, push-in qua mặt khách) | 4,6s |
| 46.4 | T186 "Cái nhà này thật là nỗi nhục của phong hóa!" | counterpoint/reaction — cận ông khách nâng chén che miệng, cằm cao giảng đạo nhưng mắt đã liếc ngang xuống ấm trà; đạo đức giả nằm ở ánh mắt, không ở lời | `assets/SC46-IN02.webp` | 5,9s |
| 46.5 | T187 "Cho thêm ấm trà" | turn — crop master ông khách hạ giọng; nhịp ngắn 3,6s cho câu xin trà rơi đúng chỗ hài | `assets/SC46-P1-G2.webp` (crop PG46 G2) | 3,6s |
| 46.6 | T188 đầu "…đã ngồi lại tới tận hai giờ sáng" | evidence/thời gian — đồng hồ tường mặt trắng không số kim gần hai giờ, bàn đầy chén rỗng khói thuốc, lưng khách vẫn ngồi; thời gian tố cáo thay lời dẫn | `assets/SC46-IN03.webp` | 4,6s |
| 46.7 | T188 cuối "về sau cùng" | hold — trở lại đồng hồ/bàn chén tàn, push-in chậm phía lưng khách vẫn ngồi lại khuya, Huyền vắng khỏi trung tâm (bỏ `SC46-P1-G3` khỏi beat theo review: khách đã đứng về + Huyền lộ rõ, kể trước câu thoại) | `assets/SC46-IN03.webp` (trở lại, push-in lưng khách) | 4,6s |
| 46.8 | T189 "ai cũng giả vờ không nhận ra ai. Tiện thật" + nghỉ 0,85s | withhold/kết cảnh — hai khách quay lưng ra cửa tránh mắt nhau, mũ cầm thấp, phòng đỏ trống không một bóng đàn bà; cửa khép dần trên ánh đèn | `assets/SC46-IN04.webp` | 5,9s |

## SC47 — Sành sỏi dần (T190–T192 · ~31,1s) — gương sáng đối trọng gương phủ SC45

| # | Cue | Job điện ảnh (một dòng) | File | Ước |
|---|---|---|---|---|
| 47.1 | T190 đầu "Bà chủ đứng sau lưng Huyền trước gương, chỉnh lại cổ áo…" | supplement/khoảng cách quyền lực — tay bà chủ áo đen chỉnh cổ áo/tóc Huyền từ phía sau như chỉnh một món hàng, vai Huyền cứng, mắt khép giấu phản ứng, gương còn mờ chưa cho phản chiếu | `assets/SC47-IN01.webp` | 5,4s |
| 47.2 | T190 cuối "Cười lên. Mắt cũng phải cười…" | react — bà chủ chỉnh cổ áo, nâng cằm Huyền trước gương mờ; mệnh lệnh nghề nghiệp, không gợi dục | `assets/SC47-P1-G1-v2.webp` (gen mới 16:9 toàn khung: bà chủ áo đen bình thường ~45–50 chỉnh cổ áo/nâng cằm Huyền trước gương mờ, chỉ Huyền đẹp tóc xõa dài tay sheer; đính PG47 + `12-huyen-den-do` + `10-ba-chu` + style PG45) | 5,4s |
| 47.3 | T191 "Cười thế này được chưa ạ?" | counterpoint — khung chia đôi: mặt thật nghiêng trong bóng môi lặng mắt mệt, phản chiếu trong gương môi đỏ cười nghề mà mắt lạnh trống; mặt nạ và mặt thật không khớp | `assets/SC47-IN02.webp` | 5,9s |
| 47.4 | T192 đầu "Được đến mức chính cô cũng không phân biệt nổi đâu là giả" | supplement — hộp phấn đã đóng, khăn tay trắng một vệt son hồng nhỏ, bàn tay áo đỏ ấn phẳng tự giữ mình yên; cái giá của nụ cười nằm ở vật nhỏ | `assets/SC47-IN03-v2.webp` (gen mới 16:9: cận tay nữ trẻ mảnh tay áo đỏ sheer cạnh hộp phấn đóng + khăn tay vệt son hồng nhỏ; đính PG47 + `12-huyen-den-do` + `10-ba-chu` + style PG45) | 4,8s |
| 47.5 | T192 "Nửa năm sau, món nợ của Huyền bị sang tay…" | evidence/withhold — trở lại hộp phấn đóng + vệt son, push-in chậm phía hộp phấn: cái giá đã đóng gói xong trước khi người kịp hiểu; nợ sang tay để IN04 kể bằng tay đen→người lạ (bỏ `SC47-P1-G3` khỏi beat theo review: tay áo đỏ nhận sổ = hiểu ngược hướng sang tay) | `assets/SC47-IN03-v2.webp` (trở lại, push-in phía hộp phấn đóng) | 4,8s |
| 47.6 | T192 cuối "…quay về đúng thành phố cũ, chỉ khác cái tên" + nghỉ 0,85s | transition bằng vật — sổ nợ trao từ tay áo đen sang tay người lạ ngoài khung, Huyền quay lưng tóc xõa dài nhìn tàu mờ qua cửa sổ, gói áo nhỏ dưới chân; người bị chuyển như món nợ, không biển ga/chữ | `assets/SC47-IN04.webp` | 4,8s |

> Dự phòng: `assets/SC47-P1-G2.webp` (crop PG47 G2, cười trong gương) — IN02 mạnh hơn vì có cả mặt thật để đối trọng.

## Tổng kết nhịp

- **34 beat** (SC44: 17 · SC45: 3 lặng dài · SC46: 8 · SC47: 6), tổng ước ~182,4s voice + nghỉ.
- **16 inset gen mới** dùng hết; beat còn lại là crop panel master hoặc trở lại inset/crop với push-in/pan/crop khác.
- Vật chứng nối cảnh: nhẫn → sổ nợ → giọt mực (SC44) → một dòng vở/gương phủ (SC45) → ấm trà/đồng hồ trắng số (SC46) → vệt son/sổ trao tay/tàu mờ (SC47). Màu nối: đỏ đèn phản chiếu trên vàng nhẫn, mực đen, son — cùng một vệt đỏ đi xuyên bốn cảnh.

## QC tự kiểm so refer (mặt/tóc/trang phục/tay/chữ)

Đã xem từng sheet + contact sheet sau khi cắt. Đạt: Huyền tóc đen xõa dài qua vai, áo dài đỏ mỏng tay sheer ở mọi inset có mặt/tay cô (IN01/IN04/IN05/SC45/SC47), chỉ Huyền đẹp; bà chủ áo đen búi tóc (SC44-IN04 bóng lưng, SC47-IN01); khách SC46 bình thường, Huyền bị withhold đúng ý; tay đủ ngón, không dị dạng rõ; không chữ đọc được, không UI, không band; SC45 không gợi dục/không khách/không giường.

Đã gen lại:
- `SC44-IN06` bản đầu vệt mực đỏ loang đọc thành vết máu → gen lại `SC44-IN06-v2.webp` mực đen thuần, giấy trắng sạch, chỉ phản chiếu đỏ rất nhẹ. **Dùng v2**, v1 giữ trong assets nhưng không đưa vào timeline.

Minor còn lại (chấp nhận được, ghi để owner quyết):
1. `SC44-IN04` mặt Huyền hơi trẻ/sáng và cổ áo cao, tay sheer ít rõ — cô ở xa, nhỏ trong khung nên đọc như mệt/tỉnh; nếu owner khó tính tuổi ~25+ thì đây là ứng viên gen lại đầu tiên.
2. `SC44-IN05` trang sổ có vệt dòng mờ kiểu giả chữ, không đọc được chữ nào — tránh push-in sâu vào trang trái; beat 44.13 push-in phía bút/lọ mực là an toàn.
3. `SC47-IN01` mặt bà chủ thanh hơn anchor (vẫn áo đen, búi tóc, ~45, đứng sau Huyền) — không đẹp cạnh Huyền nhưng hiền hơn vẻ sắc sảo của anchor.
4. `SC47-IN03` v1 bàn tay lớn/già — đã thay bằng `SC47-IN03-v2.webp` tay nữ trẻ mảnh (ngón cái khuất dưới bàn tay, minor); v1 không đưa vào timeline.
5. Inset SC47 cắt từ sheet có viền kem nên đã trim: 974×548 (các inset khác 1024×576) — vẫn 16:9, upscale khi dựng.
6. Crop panel master không phải 16:9 (đúng hình học panel) — khi dựng dùng zoom/pad mờ, cấm bóp méo tỉ lệ tranh theo retro lock.


## Sửa REVISE 2026-12-23 (theo REVIEW-SC44-54, phạm vi SC44–47)

Đã sửa, file mới 1280×720 (16:9 toàn khung, cắt từ sheet 2×2 2560×1440, đính PG44A + anchor `12-huyen-den-do` + anchor `10-ba-chu` + style PG45; sheet gốc `sheets/media-generation-create-one-image-that-is-an-ex-0-958edae8-2e93-4496-a812-a0fd62eab4e4.webp`). Tự kiểm so refer: Huyền tóc đen xõa dài qua vai, mặt thanh tú đúng tuổi ~26, áo đỏ tay sheer, không nhìn camera, chỉ Huyền đẹp; bà chủ áo đen bình thường mặt đời; sổ trang gần trắng không giả chữ.

| REVISE | Cách sửa | File dùng trong beat |
|---|---|---|
| SC44-P1-G1 panorama | Gen 16:9 two-shot hai đầu bàn, đèn đỏ giữa, Huyền profile nhìn bà chủ | `assets/SC44-P1-G1-v2.webp` (44.1, 44.3) |
| SC44-P1-G2 vuông + nhìn camera | Gen 16:9 qua vai bà chủ, sổ trắng tiền cảnh, Huyền nhìn bà chủ lệch trục máy | `assets/SC44-P1-G2-v2.webp` (44.4, 44.8, 44.16) |
| SC44-IN04 mặt trẻ/catalog, áo đục | Gen cùng blocking khoảng cách quyền lực, Huyền nhỏ xa lưng thẳng mắt hướng bà chủ, áo đỏ tay sheer | `assets/SC44-IN04-v2.webp` (44.10) |
| SC44-IN05 tay không che tên + giả chữ dày | Gen cận hai tay: ngón/tay Huyền che phẳng chỗ trống trên trang gần trắng không chữ, bút bà chủ lơ lửng chưa chấm mực | `assets/SC44-IN05-v2.webp` (44.11, 44.13) |
| SC46-P1-G3 sai job (khách đã về, Huyền lộ) | Không gen: bỏ khỏi beat, dùng SC46-IN03 trở lại push-in lưng khách | `assets/SC46-IN03.webp` (46.6, 46.7) |
| SC47-P1-G3 sổ trao tay áo đỏ (ngược hướng sang tay) | Không gen: bỏ khỏi beat 47.5, dùng SC47-IN03-v2 trở lại push-in phía hộp phấn; hướng sổ đen→người lạ do IN04 (47.6) kể | `assets/SC47-IN03-v2.webp` (47.4, 47.5) |

Bổ sung 2026-12-23 (gen mới tách từng khung, không sheet; mỗi khung 2048×1152 toàn khung sơn dầu hổ phách–teal, sạch chữ/UI, đính master tương ứng PG45/PG46/PG47 + anchor `12-huyen-den-do` + anchor `10-ba-chu` + style PG45). Tự kiểm so refer đạt cả 4:

| REVISE | Cách sửa | File dùng trong beat |
|---|---|---|
| SC45-P1-G1 vuông + giường/hở lưng | Gen 16:9 lưng 3/4 áo đỏ kín lưng tóc xõa dài, gương phủ khăn + cửa khép khe sáng, phẩm giá lặng, không giường/không người khác/không gợi dục | `assets/SC45-P1-G1-v2.webp` (45.2) |
| SC46-P1-G1 crop dọc | Gen 16:9 dãy khách nam trung niên quanh bàn trà phòng khách Hà Nội 1930, Huyền chỉ vệt áo đỏ mờ hậu cảnh xa mép phải, withhold | `assets/SC46-P1-G1-v2.webp` (46.1, 46.3) |
| SC47-P1-G1 vuông + bà chủ thanh đẹp | Gen 16:9 bà chủ áo đen bình thường ~45–50 chỉnh cổ áo/nâng cằm Huyền trước gương mờ; Huyền áo đỏ tay sheer tóc xõa dài mặt thanh tú đúng tuổi, chỉ Huyền đẹp, bà chủ không đẹp cạnh | `assets/SC47-P1-G1-v2.webp` (47.2) |
| SC47-IN03 tay già/nam + vệt son như máu | Gen 16:9 cận tay nữ trẻ mảnh tay áo đỏ sheer đặt cạnh hộp phấn đóng + khăn tay vệt son hồng nhỏ (minor: ngón cái khuất dưới bàn tay) | `assets/SC47-IN03-v2.webp` (47.4, 47.5) |

Không còn REVISE mở trong phạm vi SC44–47 của mục này; các beat 45.2/46.1/46.3/47.2/47.4/47.5 đã trỏ file v2.
