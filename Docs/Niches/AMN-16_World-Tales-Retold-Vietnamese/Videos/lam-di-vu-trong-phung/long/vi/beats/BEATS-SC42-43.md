# BEATS SC42–43 — Làm Đĩ AMN-16 (pilot SC34–43, phần SC42–43)

- Chỉ hình + panel crop, **chưa dựng timeline**.
- Script: `full-redo/05_SCRIPT.md` cảnh 42 (T171–T172, [NO-HUMOR] vùng nặng) + cảnh 43 (T173–T178).
- Inset: `SC42-IN01..05`, `SC43-IN01..07`, toàn khung 16:9 **2048×1152 WebP**, sơn dầu da mịn sáng hổ phách–teal, sạch chữ/UI/band/panel border. **Mọi lượt gen đều đính refer thật**: master trang (PG42 / PG43A / PG43B tùy cảnh) + anchor Huyền `01-huyen-anchor.png` + anchor bà chủ `10-ba-chu-anchor.webp` + style refer `full-redo/images/PG19A.webp`.
- Khóa đã áp: Huyền ~23–25, tóc đen xõa dài qua vai, thanh tú đẹp mà lạc lõng, áo nâu mỏng bạc, bỏ trang sức, mắt khô không khóc trực diện, không gợi dục, không pose album/catalog, không nhìn camera; áo dài mới SC43 chỉ là vật trên bàn, **chưa mặc**. Bà chủ ~45, áo đen/nâu sẫm, tóc búi, mặt bình thường sắc sảo từng trải, cười ngọt mà đanh, không đẹp cạnh Huyền; sổ nợ đúng tỉ lệ, không chữ/số đọc được.
- Ý đồ: **điện ảnh, không minh họa lời** — mỗi inset một job thị giác (khoảng cách/tiền cảnh/vật chứng/ánh sáng đối nghịch), tắt tiếng vẫn kể được; cấm literal thoại.
- Crop: PIL từ master canonical theo tọa độ % thật trong `CROP-COORDINATES-REAL.md`, **không pad/nén/resize** — kích thước file là kích thước panel thật.

## Trạng thái gen — ĐỦ 12/12 inset

4 inset từng thiếu do rate-limit (**`SC42-IN05`, `SC43-IN01`, `SC43-IN02`, `SC43-IN03`**) đã gen bổ sung **từng tấm một tuần tự** với đúng 4 refer (master PG42/PG43A + anchor Huyền + anchor bà chủ + style PG19A), 2048×1152 WebP, review độc lập từng tấm: **PASS cả 4**, không tấm nào phải gen lại `-v2` (minor ghi ở từng dòng + mục Minor). Cộng 8 inset trước đó: **12/12 PASS**.

## Crop panel thật (6)

| File | Master → panel thật | Tọa độ % [x1,y1,x2,y2] | Kích thước | Job / cue |
|---|---|---|---|---|
| `PG42-CR1.webp` | PG42 G1 | [1.32, 3.56, 49.85, 96.09] | 994×1066 | Huyền nhỏ bên phố đêm ướt, xe kéo xa dần · T171 |
| `PG42-CR2.webp` | PG42 G2 | [50.98, 3.47, 99.07, 96.09] | 985×1067 | Cận profile Huyền cúi, bóng bà chủ trong cửa sáng hậu cảnh · T172 cuối |
| `PG43A-CR1.webp` | PG43A G1 (thật) | [0.44, 0.52, 53.66, 46.35] | 1090×528 | Bà chủ dọn cơm tận tay, Huyền ăn dè dặt · T173–T174 |
| `PG43A-CR2.webp` | PG43A G4 (thật) | [37.30, 47.48, 69.78, 71.70] | 665×279 | Tay bà chủ trên sổ nợ + bàn tính (job gốc: sổ thay bát cơm) · T175 |
| `PG43A-CR3.webp` | PG43A G6 (thật) | [37.30, 72.57, 99.56, 99.31] | 1275×308 | Hai người ngồi cách nhau, quạt dừng, khoảng trống chờ · T176–T177 |
| `PG43B-CR1.webp` | PG43B G1 | [0.88, 2.00, 69.58, 98.09] | 1407×1107 | Áo dài đỏ mới + hộp phấn trên bàn, Huyền chưa chạm, mưa cửa sổ · T178 |

Ghi chú map: PG43A thật có 6 panel; 3 crop chọn theo job gốc của `06_COMIC_PAGE_DIRECTION.md` (cơm → sổ → hai người chờ) thay vì lấy máy móc G1–G3. PG43B chỉ lấy G1 theo yêu cầu (G2 cận mặt có vệt nước mắt trong master — không dùng, trái khóa mắt khô).

## SC42 — Chặng 4 · Trụy lạc (T171–T172) · [NO-HUMOR] · 2 crop + 5 inset

Voice ước tính: T171 93 từ + T172 43 từ ≈ 52s + nghỉ. Beat dưới là nhịp hình; khi dựng hold/zoom chậm trong khung, không cắt nhanh.

| # | File | Loại | Job điện ảnh (tắt tiếng kể được) | Cue | Giây gợi ý | Verdict review |
|---|---|---|---|---|---:|---|
| 1 | `SC42-IN01.webp` | inset | **Phố đêm nuốt người**: toàn cảnh cực rộng, mặt tiền + đường ướt chiếm khung, Huyền tí hon lệch tâm ở 1/3 dưới quay lưng 3/4 ôm túi rỗng, xe kéo rút xa thờ ơ | T171 đầu | 7 | **PASS** — người đúng nghĩa nhỏ trong khung, không mặt khóc, không chữ biển |
| 2 | `PG42-CR1.webp` | crop | Huyền bên tường phố ướt, đèn vàng, xe kéo | T171 | 7 | crop thật, sạch gutter |
| 3 | `SC42-IN02.webp` | inset | **Túi rỗng**: cận tay lộn túi vải sờn, lòng túi rỗng chiếm tiền cảnh, mặt ngoài khung, phố đèn mờ sau; không tiền xu, không đếm | T171 giữa | 6 | **PASS** — vật chứng thay lời "tiền cạn"; minor: dáng như đang ngồi tựa, không lộ mặt nên không sai identity |
| 4 | `SC42-IN03.webp` | inset | **Chân không đi nổi nữa**: máy thấp mặt đường ướt, gấu áo nâu + giày mòn dừng mép vỉa, bóng phản chiếu vỡ trong vũng nước; đói/mỏi kể bằng sự đứng yên | T171 cuối–T172 đầu | 7 | **PASS** — không mặt, túi vải bên hông, phản chiếu hổ phách vỡ đúng job |
| 5 | `SC42-IN04.webp` | inset | **Bà chủ định giá qua khoảng cách**: vai/profile bà chủ lớn mờ tiền cảnh phải dưới mái hiên, Huyền nhỏ xa trái trong vũng đèn chưa biết mình bị nhìn; khoảng phố ướt ở giữa là chủ thể | T172 | 8 | **PASS** — đúng refer hai người (bà chủ búi tóc áo đen, Huyền tóc xõa áo nâu nhỏ xa); minor: profile bà chủ hơi trẻ ở cỡ nhỏ, vẫn già/plain hơn Huyền rõ |
| 6 | `SC42-IN05.webp` | inset | **Ngưỡng hiên**: Huyền dừng đúng mép vệt sáng ấm từ cửa mở, nửa người trong bóng teal lạnh nửa chạm sáng trong nhà, ôm túi nhìn xuống ngưỡng chưa bước; bà chủ lùi trong bóng giữ cửa, không ôm đón, không cười — chỗ trú và cái bẫy cùng một vệt sáng | T172 cuối | 7 | **PASS** — Huyền tóc xõa dài áo nâu bạc ôm túi, chân dừng mép bậc sáng, mắt khô nhìn xuống; bà chủ áo đen búi tóc già/plain giữ cửa trong bóng, không cười; phố teal ướt đối nghịch vệt sáng hiên. Minor: vệt sáng chia chủ yếu trên bậc đá hơn là cắt đôi người Huyền |
| 7 | `PG42-CR2.webp` | crop | Cận profile Huyền cúi, bóng bà chủ trong khung cửa sáng | T172 cuối | 7 | crop thật; minor có sẵn trong master: Huyền còn bông tai dài — inset đã bỏ trang sức đúng khóa, crop giữ nguyên master canonical |

## SC43 — Không còn đường lui (T173–T178) · 3 crop + 7 inset

Voice ước tính: T173–T178 = 211 từ ≈ 81s + nghỉ. Nhịp hình chậm dần về cuối: càng về T178 càng ít cắt, hold lâu.

| # | File | Loại | Job điện ảnh (tắt tiếng kể được) | Cue | Giây gợi ý | Verdict review |
|---|---|---|---|---|---:|---|
| 1 | `SC43-IN01.webp` | inset | **Bát cơm nóng thành mồi**: bát cơm bốc khói lớn nét căng tiền cảnh, Huyền mờ sau đũa khựng giữa chừng cúi đầu dè dặt; chỉ bàn tay già áo đen của bà chủ từ mép tối đẩy bát lại gần thêm vài phân, mặt bà ngoài khung | T173 | 6 | **PASS** — bát cơm khói tiền cảnh, đũa Huyền khựng giữa chừng, chỉ tay già tay áo đen đẩy bát, mặt bà ngoài khung; Huyền tóc xõa dài áo nâu, không trang sức, mắt khô. Minor: Huyền nét/lớn hơn ý "mờ sau", nhưng quan hệ mồi–tay đẩy vẫn đọc rõ tắt tiếng |
| 2 | `PG43A-CR1.webp` | crop | Bà chủ dọn cơm tận tay, Huyền ăn dè dặt, ánh ấm ru khán giả | T173–T174 | 7 | crop thật |
| 3 | `SC43-IN02.webp` | inset | **Được nhìn như hàng hóa**: qua vai/tóc Huyền mờ tiền cảnh trái, cô nhỏ cúi ăn; bà chủ nét hơn phía bên kia bàn trong nửa bóng, tay xếp, cười ngọt khép môi không tới mắt tính toán; khói cơm + đèn dầu chia bàn | T174 | 7 | **PASS** — qua vai/tóc xõa dài mờ của Huyền cúi ăn, bà chủ nét hơn bên kia bàn tay xếp cười ngọt khép môi nhìn định giá, khói + đèn dầu chia bàn. Minor: bà chủ được chiếu sáng và đẹp/sang hơn khóa plain (mặt Huyền giấu sau tóc nên không cạnh đẹp trực tiếp), chưa thật nửa bóng — chỉ gen `-v2` nếu owner bắt plain/tối hơn |
| 4 | `SC43-IN03.webp` | inset | **Ba hôm sau**: cùng cái bàn, sáng lạnh teal thay đêm ấm; bát trống xếp chồng dạt một bên hết khói, sổ nợ đặt đúng chỗ bát cơm từng ở, chỉ vệt xám mờ không đọc được; tay Huyền lạnh đặt phẳng mép bàn, tay bà chủ đặt sở hữu lên góc sổ, mặt bà ngoài khung | T175 | 8 | **PASS** — sáng lạnh teal, đèn dầu tắt, bát trống hết khói dạt bên, sổ mở giữa bàn đúng chỗ bát cơm chỉ vệt xám không đọc được, tay trẻ áo nâu đặt phẳng mép bàn đối tay già áo đen sở hữu góc sổ, không mặt nào trong khung. Minor: bát trống để cạnh nhau thay vì xếp chồng; sổ hơi dày/lớn nhưng vẫn tỉ lệ sổ nợ cũ đọc được |
| 5 | `PG43A-CR2.webp` | crop | Tay bà chủ trên sổ + bàn tính | T175 | 5 | crop thật; chữ trong sổ là vệt mờ không đọc được |
| 6 | `SC43-IN04.webp` | inset | **Sổ khép như khóa cửa**: cận cực gần, ngón tay già bà chủ ép phẳng bìa sổ đã khép ở giữa khung như cánh cửa đóng; đầu ngón tay trẻ của Huyền rút khỏi mép bàn phía xa; bàn tính mờ hậu cảnh; không khóa/chìa literal | T176–T177 | 8 | **PASS** — sổ đúng tỉ lệ, không chữ đọc được, hai bàn tay hai phía bìa sổ kể đúng quyền lực; minor: nhẫn xanh trên tay bà chủ (đúng anchor bà chủ, khóa bỏ trang sức chỉ áp Huyền) |
| 7 | `PG43A-CR3.webp` | crop | Hai người ngồi cách nhau, quạt dừng, chờ | T177 | 6 | crop thật |
| 8 | `SC43-IN05.webp` | inset | **Áo dài mới + hộp phấn là bẫy chờ**: máy thấp dọc bàn, áo dài đỏ mới trải phẳng chưa ai chạm chiếm tiền cảnh + hộp phấn đóng kín; Huyền nhỏ xa hơn trong áo nâu tay giữ yên trong lòng không chạm áo; bà chủ bất động mép bóng chờ không giục; vải đỏ là thứ sáng nhất phòng | T178 đầu | 9 | **PASS** — áo chỉ là vật trên bàn chưa mặc, Huyền tóc xõa dài áo nâu mắt khô nhìn áo không nhìn camera, bà chủ plain trong bóng |
| 9 | `PG43B-CR1.webp` | crop | Áo đỏ trên bàn, Huyền tay ngập ngừng chưa chạm, mưa cửa sổ, bà chủ chờ sau | T178 | 8 | crop thật |
| 10 | `SC43-IN06.webp` | inset | **Mưa mái tôn / đèn sáng đối nghịch**: profile Huyền giữa hai nguồn sáng — trái cửa sổ mưa teal lạnh + mái tôn ướt, phải đèn dầu hổ phách cháy đều; mặt chia hai thứ sáng, mắt khô nhìn mưa; mép vải đỏ mờ chiếm đáy tiền cảnh chờ; bà chủ mờ bất động sau đèn | T178 giữa | 9 | **PASS** — không nước mắt, không khóc trực diện, đối nghịch sáng đúng job; mặt Huyền đúng tuổi/thanh tú, tóc xõa dài |
| 11 | `SC43-IN07.webp` | inset | **Chờ cá tự cắn câu**: toàn cảnh rộng, bàn dài chéo khung như đường chia; áo đỏ + hộp phấn nguyên vẹn giữa bàn dưới đèn; Huyền nhỏ đầu gần cúi nhìn áo, bà chủ đầu xa trong bóng quạt đóng trong lòng kiên nhẫn không giục; phòng tối trống + cửa mưa bao quanh, không ai động, chưa quyết gì | T178 cuối | 10 | **PASS** — tĩnh lặng và khoảng trống tạo áp lực, không pose album, cả hai không nhìn camera, áo chưa mặc |

## Minor còn lại (không chặn pilot)

- `SC42-IN02`: tư thế như ngồi tựa thay vì đứng — mặt ngoài khung, job túi rỗng vẫn trọn; chỉ gen lại nếu owner muốn nhất quán "đang lang thang đứng".
- `SC42-IN04`: profile bà chủ tiền cảnh hơi trẻ; ở cỡ khung này đọc vẫn là phụ nữ từng trải búi tóc áo đen, plain hơn Huyền. Không gen lại trừ khi owner bắt.
- Crop giữ nguyên master canonical nên còn chi tiết trái khóa inset: `PG42-CR2` bông tai dài của Huyền; `PG43A-CR2` nhẫn bà chủ. Không sửa crop (sửa là sai canonical) — quyết định thuộc owner nếu muốn gen lại master.
- 4 inset bổ sung (`SC42-IN05`, `SC43-IN01..03`) đã đủ và PASS; minor đáng cân nhắc nhất là `SC43-IN02` bà chủ sáng/đẹp hơn khóa plain — nếu owner muốn bà chủ tối/plain hơn thì gen riêng `-v2` tấm này, 3 tấm còn lại không cần động.
