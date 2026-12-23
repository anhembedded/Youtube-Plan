# BEATS SC51–54 — Làm Đĩ AMN-16 (rương áo trắng / viết vở / trao vở)

19 inset 16:9 toàn khung, không band. Sơn dầu lãng mạn hổ phách–teal, Huyền tóc đen xõa dài qua vai, mặt thanh tú đúng tuổi, áo đỏ đèn đỏ (SC51–54 đều trong phòng đèn đỏ/đêm viết — không dùng áo cánh), chỉ Huyền đẹp.
Pace 3,05 từ/s. Speech: T202 48 từ=15,7s · T203 13=4,3s · T204 55=18,0s · T205 34=11,1s · T206 36=11,8s · T207 29=9,5s · T208 30=9,8s · T209 31=10,2s · T210 54=17,7s. Tổng speech 108,1s + nghỉ script 5,7s + lặng cuối SC54 4,0s = **117,8s / 19 beat**.
Phương pháp: 5 inset **gen mới** cho góc master không có (đính master PGxx + anchor 12-huyen-den-do + 01-huyen + style PG53/PG45; SC54 thêm 03-nguoi-ke-toi), 14 inset **crop điện ảnh 16:9 trong một panel master** theo CROP-COORDINATES-REAL (PG51 L2, PG52 L3 thực tế, PG53 T3 thực tế, PG54 L2) — không gen lại góc master đã có. Crop ghi [x,y,w,h] px trên master 2048×1152, xuất 2048×1152.
Nguyên tắc: hình không minh họa thoại (không flashback Quý/Lưu ở T202, không chữ đọc được trên vở — chỉ vệt mực mờ, miệng không nhép khi đọc vở, không mặt khóc trực diện, không album/catalog). Mute test từng cảnh ghi cuối mục.

## SC51 — Nhớ Nàng Thơ (T202–T203) · 4 beat · 21,3s
| Beat | T-ID | Job điện ảnh | File / crop | Thời lượng |
|---|---|---|---|---|
| SC51-IN01 | T202 đầu | supplement: đáy rương mở, áo trắng ngả vàng là vệt sáng duy nhất giữa đỏ; mặt Huyền cắt mép trên — vật chứng trước, người sau | `assets/SC51-IN01.webp` crop PG51 [0,430,1088,612] | 5,5s |
| SC51-IN02 | T202 cuối | withhold: profile áp áo vào ngực, mắt cụp; thoại nhắc Quý/Lưu nhưng hình từ chối flashback — ký ức nằm trong nếp vải | `assets/SC51-IN02.webp` crop PG51 [260,170,828,466] | 5,5s |
| SC51-IN03 | T203 | evidence: cận hai tay vuốt/gấp nếp áo trắng, không mặt — "không nỡ vứt" nằm ở độ cẩn thận của tay, không ở nước mắt | `assets/SC51-IN03.webp` crop PG51 [1125,370,913,514] | 5,0s |
| SC51-IN04 | T203 đuôi + lặng | transition vật/màu: áo trắng học trò gấp mềm — cổ áo cao + một tay áo dài gập chéo, vải rủ qua mép bàn — đặt cạnh vở bìa sẫm đóng, tay áo đỏ sheer vừa buông vải rút về phía vở — quá khứ đặt xuống, việc viết sắp bắt đầu | `assets/SC51-IN04-v2.webp` **GEN v2** (sửa REVISE: v1 áo gấp cứng đọc thành sách) refer PG51+12+01+PG53 | 5,3s |

Mute test: tắt tiếng vẫn thấy áo học trò không mặc lại được nhưng được gấp giữ, và nó nhường chỗ cho cuốn vở.

## SC52 — Cuốn vở bắt đầu (T204–T205) · 5 beat · 30,4s
| Beat | T-ID | Job điện ảnh | File / crop | Thời lượng |
|---|---|---|---|---|
| SC52-IN01 | T204 đầu | establish/counterpoint: gương phủ vải + đèn đỏ, Huyền quay lưng 3/4 — phòng của nghề cũ, người sắp viết tên thật | `assets/SC52-IN01.webp` crop PG52 [0,40,1088,612] | 5,8s |
| SC52-IN02 | T204 giữa | withhold: gương phủ chiếm tiền cảnh, chỉ bóng đỏ mờ sau vải, vở đóng + đèn dầu + cửa mưa phía sau; danh tính bị che đúng trước khi cô viết tên thật | `assets/SC52-IN02.webp` **GEN** refer PG52+12+01+PG53 | 5,8s |
| SC52-IN03 | T204 cuối | supplement: qua vai, tay gạt giấy cũ lật trang trắng — hành động sắp xếp lại đời theo thứ tự, không minh họa mưa buồn | `assets/SC52-IN03.webp` crop PG52 [120,430,968,544] | 5,8s |
| SC52-IN04 | T205 đầu | evidence: tay lơ lửng trên trang trắng, bút chưa cầm — khoảnh khắc run trước dòng đầu, trang trống lớn hơn người | `assets/SC52-IN04-v2.webp` crop PG52 [1110,40,938,528], **trim gutter kem mép trái ~2%** (40px, giữ 16:9, xuất lại 2048×1152, không gen) | 6,0s |
| SC52-IN05 | T205 cuối | hold lặng viết: ngòi bút chạm đầu trang gần trắng, tay áo đỏ sheer vững, chỉ một vệt mực mờ ngắn của dòng đầu tiên, phần trang còn lại trống — tên thật được nghe, không được nhìn thấy | `assets/SC52-IN05-v2.webp` **GEN v2** (sửa REVISE: v1 trang đầy giả chữ trước dòng đầu) refer PG52+12+01+PG53 | 7,0s |

Mute test: gương bị che → trang trắng → ngòi bút chạm giấy: một người tự lấy lại tên mình.

## SC53 — Viết để cảnh tỉnh (T206–T209) · 6 beat · 43,5s (đoạn viết lặng, beat 6,5–8,0s)
| Beat | T-ID | Job điện ảnh | File / crop | Thời lượng |
|---|---|---|---|---|
| SC53-IN01 | T206 | supplement: profile viết bên cửa mưa teal, miệng kín, đèn dầu hổ phách — lời gửi cô gái khác vang trong phòng trống | `assets/SC53-IN01.webp` crop PG53 [350,0,995,560] | 7,0s |
| SC53-IN02 | T207 | counterpoint: lưng ghế trống chiếm tiền cảnh (ghế cha mẹ tưởng tượng), Huyền nhỏ phía sau vẫn viết — người được gọi không ngồi đó | `assets/SC53-IN02.webp` **GEN** refer PG53+12+01+PG45 | 7,0s |
| SC53-IN03 | T208 đầu | evidence thời gian: cận tay viết + chồng giấy dày + đèn dầu, không mặt — mười bảy đêm đo bằng độ dày giấy | `assets/SC53-IN03.webp` crop PG53 [683,560,682,384] | 7,5s |
| SC53-IN04 | T208 cuối | counterpoint: đèn dầu cận giữa khung, mép bàn + vở + lọ mực + lưng ghế dưới, tường trống vừa phải phía phải — dầu bị tính tiền, ánh sáng là thứ bị định giá | `assets/SC53-IN04-v2.webp` **re-crop cận đèn** PG53 [1010,165,690,388] (sửa REVISE: v1 ~70% tường trống, đèn nhỏ mép trái; nguồn 690px upscale, không zoom thêm khi dựng) | 6,5s |
| SC53-IN05 | T209 đầu | counterpoint vật chứng: vở sáng màu tay Huyền giữ cạnh sổ nợ sẫm dày — hai cuốn sổ, hai hệ giá trị, không chữ nào đọc được | `assets/SC53-IN05.webp` crop PG53 [1366,700,682,384] | 7,5s |
| SC53-IN06 | T209 cuối + lặng | reaction phẩm giá: cận profile lưng thẳng, mắt cụp khô, tóc dài đổ vai — sự thật không mua/xóa được nằm ở tư thế, không ở tuyên ngôn hình | `assets/SC53-IN06.webp` crop PG53 [520,20,760,428] | 8,0s |

Mute test: ghế trống, giấy dày dần, đèn nhỏ dần, hai cuốn sổ đối nhau — viết là hành động chống lại sổ nợ.

## SC54 — Quay lại khung mở (T210) · 4 beat · 22,6s (gồm 4,0s lặng cuối trước SC55)
| Beat | T-ID | Job điện ảnh | File / crop | Thời lượng |
|---|---|---|---|---|
| SC54-IN01 | T210 đầu | establish góc ngược khung mở: tam giác ba người, Huyền profile son đỏ mắt khô thẳng, Quý cầm mũ, người kể chờ — chưa ai chạm vở | `assets/SC54-IN01.webp` crop PG54 [0,0,1330,748] | 4,0s |
| SC54-IN02 | T210 giữa | evidence/hold trao vở: cận tay Huyền áo đỏ và tay người kể cùng giữ bìa vở sẫm — quyền kể đang đổi tay, mặt bị withhold | `assets/SC54-IN02.webp` crop PG54 [1355,430,693,390] | 7,0s |
| SC54-IN03 | T210 cuối | counterpoint reaction: Quý cúi đầu cầm mũ, mũ người kể mờ tiền cảnh — người không nói được câu nào giữ khung, Huyền ngoài khung | `assets/SC54-IN03.webp` crop PG54 [640,0,693,390] | 4,6s |
| SC54-IN04 | lặng sau T210 | hold kết: vở đã nằm trong hai tay người kể, tay Huyền còn chạm nhẹ mép bìa, Quý mờ phía sau — vòng truyện khép bằng vật, không bằng mặt khóc | `assets/SC54-IN04.webp` **GEN** refer PG54+12+01+03+PG53 | 7,0s |

Mute test: ba người → hai bàn tay trên một cuốn vở → người thứ ba lặng → vở đổi chủ.

## Tự kiểm so refer / minor
- Đã xem contact sheet 19/19; vòng đầu phát hiện crop vượt seam/gutter panel (SC51-IN02, SC52-IN03/IN05, SC53-IN01/IN03/IN04/IN05/IN06, SC54-IN02/IN03) → đã crop lại trong một panel, kiểm lại sheet: hết gutter/seam, hết đèn nhân đôi.
- Huyền mọi khung có mặt: tóc đen xõa dài qua vai, profile thanh tú đúng tuổi, áo đỏ; không tóc ngắn/trẻ con, không mặt khóc trực diện, không album/catalog. Người kể/Quý chỉ ở SC54 đúng master/anchor.
- Chữ trên vở: không đọc được ở mọi khung; SC52-IN05-v2 trang gần trắng chỉ một vệt mực mờ ở ngòi bút (dòng đầu tiên), SC52-IN04-v2 trang phải giả chữ mờ không đọc được (đúng mức cho phép).
- Sửa REVISE theo REVIEW-SC44-54 (2026-12-23): SC51-IN04-v2 gen lại (cổ/tay áo trắng đọc rõ vải mềm cạnh vở sẫm, không còn khối sách), SC52-IN05-v2 gen lại (trang gần trắng, một vệt mực dòng đầu, hết giả chữ đầy trang), SC53-IN04-v2 re-crop cận đèn từ PG53 (đèn giữa khung đọc được, negative space vừa), SC52-IN04-v2 trim gutter kem mép trái ~2% không gen. Đã soi riêng 4/4 file v2: 2048×1152 toàn khung, không band/gutter, không chữ đọc được, tay/tỉ lệ ổn.
- Minor còn lại: (1) SC54-IN04 tay Huyền chưa rút hẳn khỏi bìa (chạm nhẹ mép) — dùng như hold "vừa buông", không gen lại; (2) crop từ panel nhỏ (SC53-IN03/IN04-v2/IN05, SC54-IN02/IN03, nguồn ~682–693px) upscale 2048 nên mềm hơn khung gen — chất sơn dầu che được, khi dựng nên để các beat này không zoom thêm.
- File v1 của 4 beat trên giữ nguyên trong assets để đối chiếu, beat chỉ trỏ -v2.
