# 06 — Comic Page Direction · Làm Đĩ (AMN-16)

> Đồng bộ ngày 2026-12-23 theo script canonical `05_SCRIPT.md`: **64 cảnh, 236 câu/T-ID**. File này là **nguồn gen/vidkit duy nhất** (69 trang / 187 grid) cho establishing slide, master `PG##`, trang/grid, crop provisional và reveal cue. `06_VISUAL_STORYBOARD.md` (157 panel) chỉ là tham chiếu ý đồ/đạo diễn, không gen/crop theo; lệch thì file này thắng. `06b_AUDIO_DESIGN.md` là nguồn sự thật duy nhất cho tiếng; audio cue ID ở đây chỉ là liên kết tới 06b. Không gen ảnh/giọng, không push trong lượt đồng bộ này.

## Khóa chung (áp mọi cảnh)

> **Retro lock owner 2026-12-23 (thắng mọi khóa cũ xung đột):** Trước khi gen/gen lại phải đọc toàn bộ script, dùng anchor identity/state/relationship cho từng nhân vật, costume continuity theo từng cảnh, và Scene Visual Packet gồm thời điểm, thời tiết, nguồn/hướng sáng, trang phục/tóc/makeup/trang sức/giày/props, blocking/gaze/camera/depth/negative space và điều cấm. Ngữ cảnh thắng giai đoạn: ở nhà áo cánh/bà ba; áo dài khi ra phố/tiếp khách/lễ/cưới/đèn đỏ; PG50 đời thường tóc xõa không trang điểm. Huyền luôn đẹp kiêu kỳ thanh tú yêu kiều phóng khoáng, mặt đời hơn không tàn; chỉ Huyền đẹp nổi bật, người khác bình thường. Bà chủ áo đen, Huyền đèn đỏ dùng áo PG45 đã chốt. Giai đoạn sau tóc xõa, bỏ trang sức khi sa cơ. Ảnh đúng mô tả nhưng pose album cưới/catalog vẫn fail điện ảnh. Chi tiết: `RETRO-IMAGE-DIRECTION.md`.

- **Đạo diễn, không minh họa thoại:** mỗi cảnh phân tích ngược 5 câu trước khi chia grid; hình supplement/counterpoint/withhold điều thoại không nói, giấu hoặc mâu thuẫn. Không một câu một ô máy móc.
- **Establishing slide:** mỗi cảnh 1 slide toàn cảnh 2–4 giây (`EST-01`…`EST-64`) định vị không gian/nhiệt màu trước trang grid; slide là asset riêng, không tính vào số trang comic.
- **Trang/grid:** số trang theo chuyển cảm xúc, số grid theo job `establish / turn / react / evidence / withhold / hold`; grid không job thì cắt. Panel không đều, panel cảm xúc lớn nhất được ghi rõ; eye path ghi từng cảnh.
- **Master sạch:** 16:9, không text, không UI, không bong bóng thoại, không watermark, không logo/tên kênh; sách/thư/sổ/biển hiệu/tạp chí/vé đều không chữ đọc được. Chừa **15% đáy** cho phụ đề: mặt, tay quyết định và vật chứng nằm trên vùng y≤85%.
- **Crop provisional:** tọa độ `[x_min, y_min, x_max, y_max]` theo % master, chỉ là provisional cho tới khi đo trên master trả về; mỗi panel một file crop dẫn xuất riêng `SC##-P#-G#`, cắt trừ gutter, panel chuyển động nguyên khối, artwork trong panel tĩnh.
- **Nhân vật:** tỉ lệ 7–7,5 đầu, cùng thang người trong khung; Huyền luôn đẹp và giữ phẩm giá kể cả áo nâu/mệt mỏi/tiều tụy, mắt khô mặc định, buồn ở ánh mắt/khoảng lặng/vật chứng. Gợi cảm chỉ ở Huyền trưởng thành từ SC-12 (sau đổi áo): áo ôm eo vừa phải, son, cổ tay, ánh mắt, khoảng cách; không hở hang, không tư thế mời gọi, camera không cắt vụn thân thể. Học trò SC-03–09 và chuyển tiếp SC-10–11 (áo trắng/guốc mộc) trong trẻo, chưa gợi cảm.
- **Trang phục Huyền:** theo bảng duy nhất dưới đây (dùng chung với 06; lệch thì bảng thắng). Không tự đổi mặt/trang phục/props nhận diện của anchor Hà Nội 1930s.

**Bảng trang phục duy nhất (dùng chung 06 + comic; lệch nhau thì bảng này thắng):**

| Giai đoạn | Cảnh | Trang phục Huyền |
|---|---|---|
| GĐ1 học trò | SC-03–09 | Áo dài trắng học trò, tóc dài, trong trẻo tuyệt đối; SC-09 dòng nữ tân thời áo hồng là người khác, Huyền vẫn áo trắng |
| Chuyển tiếp | SC-10–11 | Áo dài trắng ngắn dần theo năm tháng, **guốc mộc**, chưa son đỏ, chưa áo ôm eo, chưa giày cao gót |
| GĐ2 tân thời | SC-12–21 | Áo dài hồng ôm eo vừa phải, son đỏ, giày cao gót **từ SC-12**; SC-21 vải gấm đỏ rượu là vật chứng đo áo, Huyền chưa mặc áo cưới |
| GĐ3 lấy chồng | SC-22–24 | Áo gấm đỏ rượu lấy chồng |
| GĐ3 phu nhân | SC-25–32 | Áo dài phu nhân ôm eo sang, tông đỏ rượu/tối, son đỏ; không mặc lại nguyên bộ áo cưới gấm SC-22–24 |
| GĐ4 con sen/đi đường | SC-33–43 | Áo nâu, tóc búi gọn; SC-43 áo dài mới/son chỉ đặt trên bàn, chưa mặc |
| GĐ5 đèn đỏ | SC-01–02, SC-44–58 | Áo dài đèn đỏ ôm eo vừa phải, son đỏ, gầy đẹp, phẩm giá; SC-44 áo mới được đẩy tới trong đối đáp, mặc từ cuối SC-44/SC-45. **Không dùng áo xanh đen** trừ khi owner chốt riêng cho đoạn tiều tụy |
- **Vùng không đùa:** SC-20, SC-21, SC-42, SC-45, SC-56 tuyệt đối không hài, không nhạc dâng buồn, không gợi dục; SC-15–16 withhold thân mật. Châm biếm chỉ nhắm lễ giáo/đạo đức giả/Kim/Tân/khách, không cười trên thương vong hay Huyền.
- **Âm liên kết:** audio cue ID thống nhất với 06b: `A##-EST` (establishing), `A##-V` (giọng), `A##-1/2` (cue chính), `A##-0` (im lặng chủ ý); 06b là nguồn sự thật duy nhất cho tiếng, tóm tắt cue ở đây lệch 06b thì theo 06b ghi ngay từng cảnh để đồng bộ `06b_AUDIO_DESIGN.md`; tiếng không minh họa thoại (thoại nhắc mưa/đèn/phố không tự chèn tiếng tương ứng), không lộ điều hình giấu, nhạc tiết chế. Giây là provisional theo T-ID, retime khi có take đo thật.
- **Cập nhật lượt này:** T135.1/T135.2 flashback nghi ngờ ở SC-31 (2 trang); T142.1 hold ghế trống ở SC-32 (2 trang); T180.1 echo mẹ khâu ở SC-44 (2 trang); mệt mỏi tích tụ rõ ở SC-34, SC-44, SC-49 (SC-49 không bệnh/thầy thuốc/gói thuốc); SC-63 bỏ tên kênh/logo/thẻ chữ.

## Tổng số lượng

- **64/64 cảnh**, **64 establishing slide**, **69 trang comic**, **187 grid/panel**. Trang tăng thêm ở SC-19, SC-31, SC-32, SC-43, SC-44 (mỗi cảnh 2 trang) vì có hai chuyển cảm xúc rõ; còn lại 1 trang/cảnh.
- Reveal cue neo theo T-ID/phrase trong script; kiểm tra cuối file đối chiếu đủ 236 T-ID, không thừa/thiếu.

| Cảnh | T-ID | Trang | Grid |
|---|---|---:|---:|
| SC-01 Mở khung — gặp lại | T001–T004 (4) | 1 | 3 |
| SC-02 Thẻ câu hỏi | T005–T009 (5) | 1 | 3 |
| SC-03 Nàng Thơ trường học | T010–T016 (7) | 1 | 4 |
| SC-04 Nhà ông phán | T017–T020 (4) | 1 | 3 |
| SC-05 Câu hỏi bị gạt | T021–T027 (7) | 1 | 3 |
| SC-06 Bạn bè bàn tán | T028–T030 (3) | 1 | 2 |
| SC-07 Cấm đoán càng tò mò | T031–T033 (3) | 1 | 2 |
| SC-08 Hai mặt trong nhà | T034–T039 (6) | 1 | 4 |
| SC-09 Lễ giáo và tân thời va nhau | T040–T042 (3) | 1 | 3 |
| SC-10 Chặng 2 — Ra đời | T043–T044 (2) | 1 | 2 |
| SC-11 Bạn gái tân thời | T045–T052 (8) | 1 | 4 |
| SC-12 Đổi áo, đổi đời | T053–T056 (4) | 1 | 3 |
| SC-13 Lưu xuất hiện | T057–T061 (5) | 1 | 3 |
| SC-14 Gần gũi | T062–T068 (7) | 1 | 3 |
| SC-15 Đêm không ngủ | T069–T070 (2) | 1 | 2 |
| SC-16 Vượt ranh giới | T071–T073 (3) | 1 | 3 |
| SC-17 Giấu giếm | T074–T076 (3) | 1 | 3 |
| SC-18 Bàn trốn | T077–T082 (6) | 1 | 3 |
| SC-19 Tin định hôn | T083–T092 (10) | 2 | 6 |
| SC-20 Lưu tuyệt vọng | T093–T096 (4) | 1 | 2 |
| SC-21 Tang tóc lặng | T097–T100 (4) | 1 | 3 |
| SC-22 Chặng 3 — Lấy chồng | T101–T102 (2) | 1 | 2 |
| SC-23 Đám cưới nhà giàu | T103–T106 (4) | 1 | 3 |
| SC-24 Ở riêng như bà hoàng | T107–T110 (4) | 1 | 3 |
| SC-25 Kim sùng Âu hóa | T111–T113 (3) | 1 | 3 |
| SC-26 Tân xuất hiện | T114–T116 (3) | 1 | 3 |
| SC-27 Chồng đưa vợ ra giao thiệp | T117–T121 (5) | 1 | 4 |
| SC-28 Vụng trộm bắt đầu | T122–T128 (7) | 1 | 3 |
| SC-29 Kim khen vợ tân thời | T129–T131 (3) | 1 | 2 |
| SC-30 Say men tự do | T132–T134 (3) | 1 | 3 |
| SC-31 Dấu hiệu bị phát hiện | T135–T138 (6) | 2 | 6 |
| SC-32 Kim bắt gặp | T139–T144 (7) | 2 | 7 |
| SC-33 Giáng xuống con sen | T145–T146 (2) | 1 | 3 |
| SC-34 Nhẫn nhục chờ tha thứ | T147–T149 (3) | 1 | 3 |
| SC-35 Tìm Tân cầu cứu | T150–T152 (3) | 1 | 3 |
| SC-36 Tân thoái thác | T153–T156 (4) | 1 | 3 |
| SC-37 Hai nhẫn kim cương | T157–T158 (2) | 1 | 2 |
| SC-38 Từ chối và bỏ về | T159–T161 (3) | 1 | 3 |
| SC-39 Xó bếp dài ngày | T162–T163 (2) | 1 | 2 |
| SC-40 Bán nữ trang | T164–T166 (3) | 1 | 3 |
| SC-41 Đường tìm người | T167–T170 (4) | 1 | 3 |
| SC-42 Chặng 4 — Trụy lạc | T171–T172 (2) | 1 | 2 |
| SC-43 Không còn đường lui | T173–T178 (6) | 2 | 5 |
| SC-44 Vào làng chơi | T179–T183 (6) | 2 | 6 |
| SC-45 Đêm đầu tiên | T184 (1) | 1 | 2 |
| SC-46 Khách đủ hạng | T185–T189 (5) | 1 | 3 |
| SC-47 Sành sỏi dần | T190–T192 (3) | 1 | 3 |
| SC-48 Tiền và tủi nhục | T193–T194 (2) | 1 | 2 |
| SC-49 Mệt mỏi | T195–T197 (3) | 1 | 3 |
| SC-50 Bạn cũ xa lánh | T198–T201 (4) | 1 | 3 |
| SC-51 Nhớ Nàng Thơ | T202–T203 (2) | 1 | 2 |
| SC-52 Cuốn vở bắt đầu | T204–T205 (2) | 1 | 2 |
| SC-53 Viết để cảnh tỉnh | T206–T209 (4) | 1 | 4 |
| SC-54 Quay lại khung mở | T210 (1) | 1 | 2 |
| SC-55 Lời Huyền gửi lại | T211–T213 (3) | 1 | 2 |
| SC-56 Quý lặng người | T214–T216 (3) | 1 | 3 |
| SC-57 Người kể khép vở | T217 (1) | 1 | 2 |
| SC-58 Đêm mưa phố vắng | T218 (1) | 1 | 1 |
| SC-59 Trang vở cuối | T219–T220 (2) | 1 | 2 |
| SC-60 Bình minh Hà Nội | T221 (1) | 1 | 1 |
| SC-61 Thẻ đúc kết | T222–T226 (5) | 1 | 4 |
| SC-62 Hỏi khán giả | T227–T229 (3) | 1 | 3 |
| SC-63 Tease series | T230–T231 (2) | 1 | 1 |
| SC-64 Credits | T232 (1) | 1 | 1 |

## SC-01 — Mở khung — gặp lại (T001–T004)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Cô gái sau cửa đèn đỏ là ai và ai có quyền kết tội cô?
  2. Nhân vật muốn gì / giấu gì: Huyền muốn giành quyền kể, giấu toàn bộ quá khứ; Quý/Tôi muốn nhận diện, giấu cú sốc
  3. Khán giả biết/cảm trước → sau: Trước: tưởng cảnh làng chơi thường; sau: biết là Huyền, con gái ông phán, và có cuốn vở phải đọc hết
  4. Điểm chuyển cảm xúc: Chữ “Huyền” ở T003–T004, từ tò mò sang hẫng
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã nói áo dài ôm eo, son đỏ, mũ rơi — hình không phô thân thể hay phóng đại mũ rơi
- **Chiến lược hình:** withhold mặt Huyền tới cuối T004; supplement bằng khoảng cách hai người đàn ông ngoài ngưỡng cửa.
- **Establishing slide EST-01 (toàn cảnh):** EST 3s: phố Hà Nội đêm sau mưa, dãy nhà ống, một cửa gỗ hé vệt sáng đỏ, Quý và Tôi nhỏ ở mép khung, máy lia chậm dừng ở ngưỡng cửa.
- **Trang/grid:** 1 trang, 3 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG01` · layout L3** (panel không đều, G1 lớn nhất):
    - G1 [establish/withhold · **panel cảm xúc lớn nhất**] Cửa hé chiếm khung, vệt sáng đỏ cắt nền gạch ướt, hai người quay lưng một phần; chỉ thấy dáng và tay Huyền vịn cửa, chưa lộ mặt. Reveal cue: T001–T002. Crop provisional từ `PG01`: `[0, 0, 56, 85]` → `SC01-P1-G1`.
    - G2 [evidence] Cận mũ phớt của Quý nằm trên gạch ướt, chân Quý trần đầu ở mép ô; giữ qua tiếng gọi. Reveal cue: T003. Crop provisional từ `PG01`: `[56, 0, 100, 40]` → `SC01-P1-G2`.
    - G3 [turn/hold] Lộ mặt Huyền trong khung cửa: áo dài đèn đỏ ôm eo vừa phải, son đỏ, mắt khô thẳng, đẹp và giữ phẩm giá; zoom rất chậm, không cắt thêm. Reveal cue: T004. Crop provisional từ `PG01`: `[56, 40, 100, 85]` → `SC01-P1-G3`.
- **Eye path:** Cửa hé → mũ rơi → mặt Huyền; vệt đỏ dẫn mắt chéo lên.
- **Mute test:** Tắt tiếng vẫn thấy hai người bị chặn ở ngưỡng, mũ rơi, rồi nhận ra người quen sau cửa.
- **Blind spots / director review:** Không biến Huyền thành hình mời gọi; không lộ mặt sớm; mũ không thành gag; mặt/tay không lọt 15% đáy. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: vệt sáng đỏ. Ra: mũ phớt + cuốn vở sắp xuất hiện ở SC-02.
- **Audio cue liên kết:** A01-EST phố đêm rất xa, rút gần hết khi cửa hé (land); A01-0 im lặng quanh T003; không nhạc, không tiếng mũ phóng đại.
- **Trang phục/khóa riêng:** GĐ5 đèn đỏ ôm eo làng chơi, son đỏ, mệt nhưng đẹp/phẩm giá, mắt khô.

## SC-02 — Thẻ câu hỏi (T005–T009)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Một thủ phạm hay cả một đời phải đọc từ đầu?
  2. Nhân vật muốn gì / giấu gì: Quý muốn một nguyên nhân duy nhất; Huyền giấu quá khứ, muốn buộc họ đọc vở; Tôi giấu phán xét
  3. Khán giả biết/cảm trước → sau: Trước: hỏi “ai đẩy”; sau: câu hỏi bị thay bằng cuốn vở
  4. Điểm chuyển cảm xúc: Cuốn vở đặt lên bàn ở T008
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã hỏi phấn son/nông nỗi — cấm minh họa sa ngã hay vẽ son dày
- **Chiến lược hình:** counterpoint: Quý tiến nửa bước, Huyền lùi và đặt vật chứng giữa hai phía; withhold quá khứ.
- **Establishing slide EST-02 (toàn cảnh):** EST 2s: phòng đèn đỏ mờ, bàn gỗ giữa khung, khoảng trống lớn giữa Huyền và hai người đàn ông.
- **Trang/grid:** 1 trang, 3 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG02` · layout L3** (panel không đều, G1 lớn nhất):
    - G1 [turn · **panel cảm xúc lớn nhất**] Cận Huyền điềm tĩnh, nụ cười sắc rất nhẹ, mắt khô nhìn thẳng; giữ qua câu đáp. Reveal cue: T005–T006. Crop provisional từ `PG02`: `[0, 0, 56, 85]` → `SC02-P1-G1`.
    - G2 [react] Quý sững, tay đưa nửa chừng rồi hạ xuống; Tôi ở hậu cảnh giữ im lặng. Reveal cue: T007. Crop provisional từ `PG02`: `[56, 0, 100, 40]` → `SC02-P1-G2`.
    - G3 [evidence/hold] Cuốn vở học trò sờn gáy trên bàn, tay Huyền rút khỏi bìa, không chữ đọc được. Reveal cue: T008–T009. Crop provisional từ `PG02`: `[56, 40, 100, 85]` → `SC02-P1-G3`.
- **Eye path:** Mặt Huyền → tay Quý hạ xuống → cuốn vở ở thấp giữa khung.
- **Mute test:** Tắt tiếng vẫn hiểu: bị hỏi dồn, cô không kể miệng mà trao một cuốn vở.
- **Blind spots / director review:** Không thẻ chữ trong master; vở không có chữ; không để Quý che Huyền; giữ khoảng trống quyền lực. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: mũ phớt ngoài khung. Ra: bìa vở lấp khung, lật sang lớp học SC-03.
- **Audio cue liên kết:** A02-EST room tone phòng nhỏ (continue); A02-1 tiếng vở chạm bàn rất khẽ land đúng T008; không nhạc.
- **Trang phục/khóa riêng:** GĐ5 đèn đỏ ôm eo làng chơi, son đỏ, mệt nhưng đẹp/phẩm giá, mắt khô.

## SC-03 — Nàng Thơ trường học (T010–T016)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Hình ảnh “Nàng Thơ” trong trẻo ấy che mất điều gì?
  2. Nhân vật muốn gì / giấu gì: Huyền học trò muốn học yên ổn, giấu tò mò; Quý muốn được thấy, giấu bài thơ; người dẫn muốn phá phán xét nửa vời
  3. Khán giả biết/cảm trước → sau: Trước: Huyền hiện tại bị kết tội; sau: thấy cô từng là học trò áo trắng và Quý chỉ yêu cái bóng
  4. Điểm chuyển cảm xúc: Đóng băng ở T011 rồi thả về lớp học; cuối cảnh cổng nhà khép lại vẻ sạch sẽ
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã gọi simp/manifest — hình không meme hóa, không vẽ thơ tám khổ thành chữ
- **Chiến lược hình:** counterpoint quá khứ sáng với hiện tại đèn đỏ; supplement bằng Quý ôm vở thơ không dám đưa.
- **Establishing slide EST-03 (toàn cảnh):** EST 3s: lớp học sáng, dãy bàn gỗ, cửa sổ cao, Huyền áo dài trắng ở điểm sáng; giọng T010 L-cut đè lên hình.
- **Trang/grid:** 1 trang, 4 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG03` · layout T4** (panel không đều, G1 lớn nhất):
    - G1 [establish/hold · **panel cảm xúc lớn nhất**] Toàn lớp đóng băng đúng T011, hạ màu nhẹ ở hậu kỳ, Huyền ngẩng lên; học trò trong trẻo, không nhấn thân thể. Reveal cue: T010–T011. Crop provisional từ `PG03`: `[0, 0, 100, 46]` → `SC03-P1-G1`.
    - G2 [react] Các bạn nam bàn sau quay đầu, Huyền vẫn nhìn bảng, không biết mình thành “Nàng Thơ”. Reveal cue: T012–T013. Crop provisional từ `PG03`: `[0, 46, 38, 85]` → `SC03-P1-G2`.
    - G3 [evidence] Quý học trò áo trắng ôm vở thơ vào ngực, nửa người sau cột/bàn, không đưa ra. Reveal cue: T014–T015. Crop provisional từ `PG03`: `[38, 46, 72, 85]` → `SC03-P1-G3`.
    - G4 [withhold/hold] Máy lùi: lớp học gọn sạch, Huyền bước về phía cửa lớp, bóng nhà tối chờ ngoài khung. Reveal cue: T016. Crop provisional từ `PG03`: `[72, 46, 100, 85]` → `SC03-P1-G4`.
- **Eye path:** Huyền ở điểm sáng → các đầu quay → vở thơ của Quý → cửa lớp tối.
- **Mute test:** Tắt tiếng vẫn thấy cô được ngắm nhưng không được hỏi, Quý giữ thơ, rồi cô rời lớp về nhà.
- **Blind spots / director review:** Phá tường thứ tư là lớp hậu kỳ, master không chữ/UI; học trò tuyệt đối trong trẻo; không cười nhạo Quý quá tay. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: trang vở lật. Ra: tiếng trống tắt, đồng hồ quả lắc nhà ông phán SC-04.
- **Audio cue liên kết:** A03-EST lớp học xa; A03-1 cắt tạp âm ở T011 (withhold), A03-2 lật trang trả màu ở T012; trống tan trường tắt cuối T016.
- **Trang phục/khóa riêng:** GĐ1 áo dài trắng học trò, tóc dài, trong trẻo tuyệt đối, không nhấn thân thể.

## SC-04 — Nhà ông phán (T017–T020)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Ngôi nhà “Âu hóa” này dạy Huyền điều gì về đàn ông/đàn bà?
  2. Nhân vật muốn gì / giấu gì: Cha muốn giữ thể diện và hai vợ; mẹ giấu buồn; vợ bé giữ vị thế được cưng; Huyền muốn hiểu
  3. Khán giả biết/cảm trước → sau: Trước: tưởng nhà giàu yên bình; sau: thấy hai mặt lễ giáo/tân thời
  4. Điểm chuyển cảm xúc: Huyền đứng ở mép cửa nửa sáng nửa tối cuối T020
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã giải nghĩa ông phán/vợ cả vợ bé/Âu hóa nửa mùa — hình không thẻ chú thích trong master, không minh họa từng danh từ
- **Chiến lược hình:** supplement bằng bố cục quyền lực: cha giữa, hai người đàn bà hai phía, Huyền ở rìa.
- **Establishing slide EST-04 (toàn cảnh):** EST 3s: phòng khách nhà ông phán, đèn điện, đồng hồ quả lắc, bàn trà, cửa mở từ phố sáng vào nhà tối hơn.
- **Trang/grid:** 1 trang, 3 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG04` · layout L3** (panel không đều, G1 lớn nhất):
    - G1 [establish · **panel cảm xúc lớn nhất**] Cha khăn xếp đen, áo dài/gile chỉn chu đứng thẳng giữa phòng như thước kẻ, chống gậy. Reveal cue: T017–T018. Crop provisional từ `PG04`: `[0, 0, 56, 85]` → `SC04-P1-G1`.
    - G2 [counterpoint/evidence] Mẹ áo đen cúi bên mâm trầu; vợ bé áo kem hoa hồng phấn cầm quạt gấp ngồi gần cha, được ánh sáng ưu ái hơn. Reveal cue: T019. Crop provisional từ `PG04`: `[56, 0, 100, 40]` → `SC04-P1-G2`.
    - G3 [withhold/hold] Huyền áo trắng ở mép cửa, nửa sáng nửa tối, nhìn vào cấu trúc nhà. Reveal cue: T020. Crop provisional từ `PG04`: `[56, 40, 100, 85]` → `SC04-P1-G3`.
- **Eye path:** Cha giữa khung → hai phía vợ cả/vợ bé → Huyền ở rìa cửa.
- **Mute test:** Tắt tiếng vẫn đọc được thứ bậc: một người đàn ông giữa, hai người đàn bà, con gái ngoài rìa.
- **Blind spots / director review:** Thang người bằng nhau dù vị trí khác; vợ bé không caricature; chú thích thuật ngữ nếu có là hậu kỳ ngoài master. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: đồng hồ quả lắc. Ra: ánh mắt Huyền dẫn tới bàn khâu của mẹ SC-05.
- **Audio cue liên kết:** A04-EST đồng hồ quả lắc + room tone (continue); A04-1 hạ đồng hồ ở T020; không nhạc giải nghĩa.
- **Trang phục/khóa riêng:** GĐ1 áo dài trắng học trò, tóc dài, trong trẻo tuyệt đối, không nhấn thân thể.

## SC-05 — Câu hỏi bị gạt (T021–T027)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Vì sao một câu hỏi trẻ con bị coi như tội?
  2. Nhân vật muốn gì / giấu gì: Huyền muốn biết mẹ có buồn không; mẹ muốn giấu nỗi buồn và giữ con “ngoan”
  3. Khán giả biết/cảm trước → sau: Trước: câu hỏi logic; sau: hiểu im lặng là bài học đầu tiên
  4. Điểm chuyển cảm xúc: Kim khâu khựng ở T023, trước cả lời mắng
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã nói “khắc rõ” — hình không vẽ mẹ khóc hay Huyền tủi thân
- **Chiến lược hình:** supplement bằng tay/kim/kéo; withhold mặt mẹ khi né tránh.
- **Establishing slide EST-05 (toàn cảnh):** EST 3s: nắng nghiêng qua cửa gỗ, bàn khâu, hai mẹ con cùng thang người, phòng yên.
- **Trang/grid:** 1 trang, 3 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG05` · layout M3** (panel không đều, G2 lớn nhất):
    - G1 [establish] Mẹ áo đen khâu áo, Huyền áo trắng ngồi cạnh ngập ngừng, khoảng cách gần mà không chạm. Reveal cue: T021–T022. Crop provisional từ `PG05`: `[0, 0, 30, 85]` → `SC05-P1-G1`.
    - G2 [evidence/turn · **panel cảm xúc lớn nhất**] Cận tay mẹ: kim khựng giữa mũi khâu, chỉ căng; panel cảm xúc lớn nhất. Reveal cue: T023–T026. Crop provisional từ `PG05`: `[30, 0, 76, 85]` → `SC05-P1-G2`.
    - G3 [hold] Cửa buồng khép ở hậu cảnh mờ, kéo cắt chỉ trên bàn, mẹ cúi gằm ngoài trọng tâm. Reveal cue: T027. Crop provisional từ `PG05`: `[76, 0, 100, 85]` → `SC05-P1-G3`.
- **Eye path:** Hai mẹ con → kim khựng ở giữa → cửa khép/kéo.
- **Mute test:** Tắt tiếng vẫn thấy câu hỏi làm tay mẹ dừng, rồi cửa đóng thay câu trả lời.
- **Blind spots / director review:** Không cận nước mắt; tay/kim đúng giải phẫu; cửa không che mặt vào vùng phụ đề. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: bàn khâu. Ra: tiếng kéo tách, sân trường sáng SC-06.
- **Audio cue liên kết:** A05-EST nhà yên; A05-1 kim/chỉ dừng cảm giác ở T023 (withhold), A05-2 kéo cắt chỉ land cuối T027 rồi im.
- **Trang phục/khóa riêng:** GĐ1 áo dài trắng học trò, tóc dài, trong trẻo tuyệt đối, không nhấn thân thể.

## SC-06 — Bạn bè bàn tán (T028–T030)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Khi người lớn im lặng, trẻ con lấp khoảng trống bằng gì?
  2. Nhân vật muốn gì / giấu gì: Bạn bè muốn tỏ ra biết; Huyền muốn biết thật nhưng giấu rối
  3. Khán giả biết/cảm trước → sau: Trước: tưởng bạn bè có đáp án; sau: thấy toàn tin đồn và Huyền càng cô độc
  4. Điểm chuyển cảm xúc: Huyền đứng ngoài vòng bạn ở T030
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã liệt kê chuyện thì thầm — hình không minh họa nội dung tục, giữ học trò trong trẻo
- **Chiến lược hình:** counterpoint vòng bạn chụm đầu với Huyền ngoài vòng.
- **Establishing slide EST-06 (toàn cảnh):** EST 2s: sân trường dưới tán bàng, nắng râm, nhóm nữ sinh áo trắng, Huyền ở mép.
- **Trang/grid:** 1 trang, 2 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG06` · layout L2** (panel không đều, G1 lớn nhất):
    - G1 [establish · **panel cảm xúc lớn nhất**] Vòng bạn chụm đầu, tay che miệng, mắt liếc nhau, cười khúc khích; không ai nhìn Huyền. Reveal cue: T028–T029. Crop provisional từ `PG06`: `[0, 0, 62, 85]` → `SC06-P1-G1`.
    - G2 [react/hold] Huyền tiền cảnh ngoài vòng, ôm sách trước ngực, khoảng trống rõ giữa cô và nhóm. Reveal cue: T030. Crop provisional từ `PG06`: `[62, 0, 100, 85]` → `SC06-P1-G2`.
- **Eye path:** Vòng bạn kín → khoảng trống → Huyền một mình.
- **Mute test:** Tắt tiếng vẫn thấy tin đồn chạy trong vòng, người cần biết thật đứng ngoài.
- **Blind spots / director review:** Không gợi dục học trò; không biến bạn bè thành phản diện; sách không chữ. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: nắng sân trường. Ra: nắng tắt thành đèn dầu SC-07; cặp sách nặng hơn.
- **Audio cue liên kết:** A06-EST sân trường xa; A06-1 rì rào không rõ chữ hạ dần ở T030; không nhạc tinh nghịch quá tay.
- **Trang phục/khóa riêng:** GĐ1 áo dài trắng học trò, tóc dài, trong trẻo tuyệt đối, không nhấn thân thể.

## SC-07 — Cấm đoán càng tò mò (T031–T033)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Cấm đoán bảo vệ hay chỉ làm câu hỏi lớn lên trong bóng tối?
  2. Nhân vật muốn gì / giấu gì: Huyền muốn hiểu đời sống người lớn, giấu tò mò; nhà muốn giữ im lặng
  3. Khán giả biết/cảm trước → sau: Trước: tò mò trẻ con; sau: thấy cô bị bỏ một mình với tiếng động qua vách
  4. Điểm chuyển cảm xúc: Bóng Huyền lớn trên vách và trang vở trắng ở T032
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã nói seen không rep — hình không meme, không gợi dục trực diện
- **Chiến lược hình:** withhold phòng bên; supplement bằng bóng, sách khép, trang trắng.
- **Establishing slide EST-07 (toàn cảnh):** EST 3s: phòng Huyền đêm, đèn dầu, vách gỗ, chồng sách, bóng dài trên tường.
- **Trang/grid:** 1 trang, 2 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG07` · layout L2** (panel không đều, G1 lớn nhất):
    - G1 [establish/withhold · **panel cảm xúc lớn nhất**] Huyền áo trắng bên đèn dầu, bóng lớn trên vách, mắt khô nhìn vào khoảng tối; vách gỗ khép kín. Reveal cue: T031. Crop provisional từ `PG07`: `[0, 0, 62, 85]` → `SC07-P1-G1`.
    - G2 [evidence/hold] Tay trên trang vở trắng, sách giáo khoa khép bên cạnh; không chữ đọc được. Reveal cue: T032–T033. Crop provisional từ `PG07`: `[62, 0, 100, 85]` → `SC07-P1-G2`.
- **Eye path:** Đèn dầu → bóng trên vách → trang trắng.
- **Mute test:** Tắt tiếng vẫn thấy một cô gái thức với câu hỏi không sách nào trả lời.
- **Blind spots / director review:** Học trò trong trẻo tuyệt đối; không tiếng/hình gợi dục; bóng không thành ma mị rẻ tiền. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: đèn dầu. Ra: ngọn lửa match-cut sang hơi trà bữa sáng SC-08.
- **Audio cue liên kết:** A07-EST đêm tĩnh rất xa rồi rút; A07-0 im lặng cố ý tuyệt đối trước T033 theo 06b; không tiếng gỗ cựa, không cười/then cửa minh họa.
- **Trang phục/khóa riêng:** GĐ1 áo dài trắng học trò, tóc dài, trong trẻo tuyệt đối, không nhấn thân thể.

## SC-08 — Hai mặt trong nhà (T034–T039)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Luật trong nhà áp cho ai, và ai được miễn?
  2. Nhân vật muốn gì / giấu gì: Cha muốn dạy lễ; Huyền muốn luật công bằng; mẹ/vợ bé muốn tránh va chạm
  3. Khán giả biết/cảm trước → sau: Trước: cha dịu với vợ bé; sau: thấy dịu dàng có chọn lọc, câu hỏi của con gái bị tắt
  4. Điểm chuyển cảm xúc: “Ăn đi” T037 và cả bàn chùng đũa
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã đùa chế độ máy bay/ra đảo — hình giữ deadpan, không meme
- **Chiến lược hình:** counterpoint cha gắp cho vợ bé với cả bàn im lặng trước Huyền.
- **Establishing slide EST-08 (toàn cảnh):** EST 3s: bàn ăn sáng, mành tre, hơi trà, cha đầu bàn, mẹ và vợ bé hai phía, Huyền đối diện.
- **Trang/grid:** 1 trang, 4 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG08` · layout T4** (panel không đều, G1 lớn nhất):
    - G1 [establish · **panel cảm xúc lớn nhất**] Cha gắp miếng ngon cho vợ bé, ánh mắt mềm; mẹ áo đen phía đối diện cúi thấp. Reveal cue: T034–T035. Crop provisional từ `PG08`: `[0, 0, 100, 46]` → `SC08-P1-G1`.
    - G2 [turn] Cận Huyền áo trắng hỏi thẳng, điềm tĩnh, không hỗn. Reveal cue: T036–T037. Crop provisional từ `PG08`: `[0, 46, 38, 85]` → `SC08-P1-G2`.
    - G3 [react/hold] Toàn bàn sau “Ăn đi”: đũa chùng, vợ bé che miệng cười, mẹ cúi sát chén, không ai nhìn Huyền. Reveal cue: T038. Crop provisional từ `PG08`: `[38, 46, 72, 85]` → `SC08-P1-G3`.
    - G4 [evidence/hold] Cổng nhà hé sáng ngoài hậu cảnh, Huyền quay về phía cổng; phố mới chờ. Reveal cue: T039. Crop provisional từ `PG08`: `[72, 46, 100, 85]` → `SC08-P1-G4`.
- **Eye path:** Cha/vợ bé → mặt Huyền → cả bàn né → cổng sáng.
- **Mute test:** Tắt tiếng vẫn thấy câu hỏi làm cả bàn đóng băng, rồi cổng phố mở ra lối khác.
- **Blind spots / director review:** Không làm mẹ/vợ bé thành trò cười; thang người đều; hơi trà không che mặt. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: hơi trà. Ra: cổng mở ra phố tân thời SC-09.
- **Audio cue liên kết:** A08-EST chén sứ/đũa khẽ; A08-0 dừng hẳn sau T037, im lặng là đáp án; phố xa chỉ vào cuối T039.
- **Trang phục/khóa riêng:** GĐ1 áo dài trắng học trò, tóc dài, trong trẻo tuyệt đối, không nhấn thân thể.

## SC-09 — Lễ giáo và tân thời va nhau (T040–T042)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Tân thời cho phụ nữ tự do hay chỉ cho thêm cách bị nhìn?
  2. Nhân vật muốn gì / giấu gì: Phố muốn phô vẻ đẹp mới; Huyền muốn bước vào mà chưa có bản đồ
  3. Khán giả biết/cảm trước → sau: Trước: phố rực rỡ; sau: thấy Huyền thiếu tri thức tự giữ mình
  4. Điểm chuyển cảm xúc: Huyền đứng ngược dòng người ở T042
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã liệt kê áo/son/giày/nhạc — hình không catalogue minh họa từng món
- **Chiến lược hình:** counterpoint dòng nữ tân thời chuyển động với Huyền áo trắng đứng yên.
- **Establishing slide EST-09 (toàn cảnh):** EST 3s: phố Hà Nội 1930, đường ray tàu điện, nhà ống cửa chớp, dòng người qua lại.
- **Trang/grid:** 1 trang, 3 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG09` · layout L3** (panel không đều, G1 lớn nhất):
    - G1 [establish · **panel cảm xúc lớn nhất**] Dòng nữ tân thời áo hồng lướt qua, Huyền áo trắng ở mép ngược dòng, đẹp trong trẻo. Reveal cue: T040. Crop provisional từ `PG09`: `[0, 0, 56, 85]` → `SC09-P1-G1`.
    - G2 [evidence] Tạp chí Pa-ri nhàu góc trên tay một cô gái, hình người đàn bà nhìn thẳng nhưng không chữ đọc được. Reveal cue: T041. Crop provisional từ `PG09`: `[56, 0, 100, 40]` → `SC09-P1-G2`.
    - G3 [react/hold] Cận Huyền nhìn theo dòng người, tay giữ chặt quai túi, quyết tâm lẫn sợ. Reveal cue: T042. Crop provisional từ `PG09`: `[56, 40, 100, 85]` → `SC09-P1-G3`.
- **Eye path:** Dòng người chéo khung → tạp chí → mặt Huyền đứng yên.
- **Mute test:** Tắt tiếng vẫn thấy phố đã đổi, cô gái áo trắng chưa được trang bị để bước vào.
- **Blind spots / director review:** Không phô thân thể dòng người; tạp chí không chữ/logo; Huyền vẫn giai đoạn học trò trong trẻo. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: cổng nhà. Ra: dòng người cuốn qua, Huyền bước theo ở SC-10.
- **Audio cue liên kết:** A09-EST phố xa + chuông tàu điện một lần; A09-1 nhạc mỏng chỉ vào T042 rồi cắt; không nhạc khiêu vũ minh họa danh sách.
- **Trang phục/khóa riêng:** GĐ1 áo dài trắng học trò, tóc dài, trong trẻo tuyệt đối, không nhấn thân thể.

## SC-10 — Chặng 2 — Ra đời (T043–T044)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Hai mươi tuổi, Huyền là ai ngoài hai chữ gái ngoan?
  2. Nhân vật muốn gì / giấu gì: Huyền muốn tự định nghĩa, giấu sợ; phố hứa hẹn tự do
  3. Khán giả biết/cảm trước → sau: Trước: cô gái sau rèm; sau: người đàn bà trẻ bước ra phố và dễ tổn thương vì được lắng nghe
  4. Điểm chuyển cảm xúc: Bước qua ngưỡng cổng ở T044
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã nói tròn hai mươi/gương/rèm — hình không thẻ chặng chữ trong master
- **Chiến lược hình:** supplement bằng ngưỡng cổng nửa bóng nửa nắng; withhold người đàn ông cầm sách tới cảnh sau.
- **Establishing slide EST-10 (toàn cảnh):** EST 3s: cổng sắt nhà ông phán mở ra phố sáng, giữ lâu hơn thường lệ, rèm nhà tối phía sau.
- **Trang/grid:** 1 trang, 2 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG10` · layout L2** (panel không đều, G1 lớn nhất):
    - G1 [establish/turn · **panel cảm xúc lớn nhất**] Huyền 20 tuổi áo dài trắng ngắn dần, guốc mộc, chưa son/ôm eo, trước gương/cổng, nửa trong bóng nhà nửa ngoài nắng, đẹp điềm tĩnh. Reveal cue: T043. Crop provisional từ `PG10`: `[0, 0, 62, 85]` → `SC10-P1-G1`.
    - G2 [evidence/hold] Bước chân guốc mộc qua ngưỡng cổng, tà áo trắng, phố mở rộng; bóng người cầm sách chỉ mờ rất xa. Reveal cue: T044. Crop provisional từ `PG10`: `[62, 0, 100, 85]` → `SC10-P1-G2`.
- **Eye path:** Gương/cổng → bước chân → phố mở.
- **Mute test:** Tắt tiếng vẫn thấy cô rời nhà trong áo trắng/guốc mộc, chưa đổi áo, bước vào đời.
- **Blind spots / director review:** Chuyển tuổi phải rõ nhưng chưa đổi áo: áo trắng/guốc mộc, gợi cảm tinh tế của Huyền chỉ từ SC-12; không thẻ chữ; không lộ Lưu sớm. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: rèm/cổng. Ra: bước chân nối quán cà phê SC-11; cuốn sách sờn gáy chờ.
- **Audio cue liên kết:** A10-EST phố sáng mở dần; A10-1 nhạc mỏng nâng ở bước chân rồi hạ; không sting chặng.
- **Trang phục/khóa riêng:** Chuyển tiếp SC-10–11: áo dài trắng ngắn dần, guốc mộc, chưa son đỏ/ôm eo/cao gót; Huyền tròn 20 tuổi, đổi áo ở SC-12.

## SC-11 — Bạn gái tân thời (T045–T052)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Tự do bắt đầu bằng lựa chọn hay bằng áp lực bạn bè?
  2. Nhân vật muốn gì / giấu gì: Bạn gái muốn kéo Huyền sống; Huyền muốn đi nhưng sợ mẹ/lễ giáo
  3. Khán giả biết/cảm trước → sau: Trước: Huyền rụt rè; sau: cô tự gật đầu chọn sống cho mình
  4. Điểm chuyển cảm xúc: Đôi guốc mộc cạnh giày cao gót ở T051–T052
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đối đáp đã rõ — hình không lặp từng câu, giữ một ô gánh đối đáp
- **Chiến lược hình:** supplement bằng giày/guốc; counterpoint bạn tự tin và Huyền giữ khoảng cách.
- **Establishing slide EST-11 (toàn cảnh):** EST 2s: quán cà phê sáng, bàn tròn, hai cô gái, phố ngoài cửa kính.
- **Trang/grid:** 1 trang, 4 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG11` · layout T4** (panel không đều, G1 lớn nhất):
    - G1 [establish · **panel cảm xúc lớn nhất**] Bạn gái tóc uốn môi đỏ nghiêng người rủ rê, Huyền áo trắng ngồi thẳng giữ khoảng cách. Reveal cue: T045–T046. Crop provisional từ `PG11`: `[0, 0, 100, 46]` → `SC11-P1-G1`.
    - G2 [react] Cận Huyền ngập ngừng, tay xoay tách, bạn chờ không ép bằng tay. Reveal cue: T047–T050. Crop provisional từ `PG11`: `[0, 46, 38, 85]` → `SC11-P1-G2`.
    - G3 [evidence/turn] Dưới bàn: giày cao gót của bạn cạnh guốc mộc của Huyền; guốc nhấc lên. Reveal cue: T051. Crop provisional từ `PG11`: `[38, 46, 72, 85]` → `SC11-P1-G3`.
    - G4 [hold] Huyền bước vào tiệm may, guốc mộc để lại ngoài cửa như phần đời cũ. Reveal cue: T052. Crop provisional từ `PG11`: `[72, 46, 100, 85]` → `SC11-P1-G4`.
- **Eye path:** Hai mặt → tay xoay tách → giày/guốc → cửa tiệm may.
- **Mute test:** Tắt tiếng vẫn thấy lời rủ, do dự, rồi lựa chọn bằng bước chân.
- **Blind spots / director review:** Gợi cảm chỉ ở vẻ trưởng thành/son/giày, không phô thân; bạn gái không caricature. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: tách cà phê. Ra: guốc mộc ngoài tiệm may, gương SC-12.
- **Audio cue liên kết:** A11-EST quán cà phê xa; A11-1 tách chạm khẽ, hạ ở T051; bước chân land T052.
- **Trang phục/khóa riêng:** SC-11 chuyển tiếp áo trắng/guốc mộc; GĐ2 áo hồng ôm eo + giày cao gót từ SC-12–21; SC-21 vải gấm cưới là vật chứng, Huyền chưa mặc áo cưới.

## SC-12 — Đổi áo, đổi đời (T053–T056)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Đẹp theo cách của mình khác bị ngắm thế nào?
  2. Nhân vật muốn gì / giấu gì: Huyền muốn thấy mình đẹp; Quý muốn được cô nhìn thấy, giấu thơ
  3. Khán giả biết/cảm trước → sau: Trước: thư chưa bóc; sau: Huyền tự tin, Quý vẫn ngoài tầm nhìn của cô
  4. Điểm chuyển cảm xúc: Huyền mỉm cười trong gương rồi bước qua Quý
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã tả áo/son/gót — hình tập trung ánh mắt tự nhận ra, không quét thân thể
- **Chiến lược hình:** counterpoint gương của Huyền với cột điện của Quý.
- **Establishing slide EST-12 (toàn cảnh):** EST 2s: tiệm may, gương lớn, vải hồng, ánh sáng ấm, rèm vừa mở.
- **Trang/grid:** 1 trang, 3 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG12` · layout L3** (panel không đều, G1 lớn nhất):
    - G1 [turn · **panel cảm xúc lớn nhất**] Huyền áo hồng ôm eo vừa phải trước gương, tay chạm nhẹ cổ áo, son đỏ, mắt sáng điềm tĩnh. Reveal cue: T053. Crop provisional từ `PG12`: `[0, 0, 56, 85]` → `SC12-P1-G1`.
    - G2 [react] Quý vest đen mũ phớt sau cột điện, chỉ lộ nửa người, ngẩn ngơ. Reveal cue: T054–T055. Crop provisional từ `PG12`: `[56, 0, 100, 40]` → `SC12-P1-G2`.
    - G3 [evidence/hold] Huyền bước qua phố, Quý nhỏ hậu cảnh; cửa nhà cô xa hé sáng, bóng người cầm sách chưa rõ. Reveal cue: T056. Crop provisional từ `PG12`: `[56, 40, 100, 85]` → `SC12-P1-G3`.
- **Eye path:** Gương Huyền → Quý sau cột → Huyền đi qua, cửa nhà hé.
- **Mute test:** Tắt tiếng vẫn thấy cô đổi đời còn Quý vẫn đứng sai chỗ.
- **Blind spots / director review:** Gợi cảm tinh tế trưởng thành: eo/son/gót đủ, camera không cắt vụn thân thể; Quý hài nhưng không lố. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: gương tiệm may. Ra: cửa nhà mở, Lưu xuất hiện SC-13.
- **Audio cue liên kết:** A12-EST tiệm may/phố xa; A12-1 nhạc sáng mỏng ở T053, cắt khô ở T054 để gag Quý rơi phẳng.
- **Trang phục/khóa riêng:** GĐ2 áo hồng ôm eo tinh tế SC-12–21, giày cao gót từ SC-12; SC-21 vải gấm cưới là vật chứng, Huyền chưa mặc áo cưới.

## SC-13 — Lưu xuất hiện (T057–T061)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Điều gì làm một người nghèo thắng cả nhà giàu trong mắt Huyền?
  2. Nhân vật muốn gì / giấu gì: Lưu muốn lễ phép/ở nhờ, giấu tình cảm; cha coi thường; Huyền muốn được nghe
  3. Khán giả biết/cảm trước → sau: Trước: Lưu lạc lõng giữa đồ Tây; sau: ghế của anh thành quen, im lặng của Huyền được tôn trọng
  4. Điểm chuyển cảm xúc: Khoảng cách hai đầu bàn thu hẹp qua mùa hè T060
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã nói sách sờn/áo the/giá trị — hình không biến Lưu thành thánh nghèo
- **Chiến lược hình:** supplement bằng sách sờn gáy và khoảng cách ghế; counterpoint đồ Tây bóng với áo the sẫm.
- **Establishing slide EST-13 (toàn cảnh):** EST 3s: phòng khách nhà ông phán, cổng mở, Lưu áo the sẫm kẹp sách đứng ở ngưỡng, Huyền quay đầu.
- **Trang/grid:** 1 trang, 3 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG13` · layout L3** (panel không đều, G1 lớn nhất):
    - G1 [establish · **panel cảm xúc lớn nhất**] Lưu và anh trai Huyền ở cửa, đồ Tây bóng quanh anh; Huyền nhìn sang. Reveal cue: T057. Crop provisional từ `PG13`: `[0, 0, 56, 85]` → `SC13-P1-G1`.
    - G2 [react] Cận Lưu hiền, sách kẹp tay, mắt thẳng lễ phép; cha mờ hậu cảnh đánh giá. Reveal cue: T058–T059. Crop provisional từ `PG13`: `[56, 0, 100, 40]` → `SC13-P1-G2`.
    - G3 [evidence/hold] Hai người hai đầu bàn trà, các cắt nhỏ trong cùng ô cho thấy ghế/sách/trà lặp lại và khoảng cách hẹp dần. Reveal cue: T060–T061. Crop provisional từ `PG13`: `[56, 40, 100, 85]` → `SC13-P1-G3`.
- **Eye path:** Ngưỡng cửa → mặt Lưu → bàn trà thu hẹp khoảng cách.
- **Mute test:** Tắt tiếng vẫn thấy người lạ nghèo dần thành người quen được chờ.
- **Blind spots / director review:** Sách không chữ; Lưu không quá đẹp kiểu tài tử; giữ thang người và lễ phép thời đại. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: sách sờn gáy. Ra: đèn phòng khách thu thành đèn dầu bàn sách SC-14.
- **Audio cue liên kết:** A13-EST room tone nhà; A13-1 trà/sách khẽ lặp ở T060; không nhạc lãng mạn.
- **Trang phục/khóa riêng:** GĐ2 áo hồng ôm eo tinh tế SC-12–21, giày cao gót từ SC-12; SC-21 vải gấm cưới là vật chứng, Huyền chưa mặc áo cưới.

## SC-14 — Gần gũi (T062–T068)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Tình yêu thật có đủ thay ô tô/nhà lầu không?
  2. Nhân vật muốn gì / giấu gì: Huyền muốn trốn cùng người thương; Lưu muốn đi nhưng giấu mặc cảm nghèo
  3. Khán giả biết/cảm trước → sau: Trước: bàn sách là biên giới; sau: hai người chọn nhau bằng lời hứa không đổi chác
  4. Điểm chuyển cảm xúc: “Em không hỏi cha em. Em hỏi anh” T066 và nụ cười T068
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã nói thương/không đổi — hình không ôm hôn minh họa
- **Chiến lược hình:** supplement bằng hai bóng gần hơn hai người và cuốn sách giữa bàn.
- **Establishing slide EST-14 (toàn cảnh):** EST 3s: bàn sách đèn dầu, hai bóng nghiêng về nhau trên vách, sách mở giữa bàn.
- **Trang/grid:** 1 trang, 3 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG14` · layout L3** (panel không đều, G1 lớn nhất):
    - G1 [establish · **panel cảm xúc lớn nhất**] Hai người hai phía đèn, sách như biên giới, bóng trên vách gần hơn thân người. Reveal cue: T062–T064. Crop provisional từ `PG14`: `[0, 0, 56, 85]` → `SC14-P1-G1`.
    - G2 [turn] Cận Lưu thẳng thắn, tay đặt phẳng trên bàn, không né câu hỏi nghèo. Reveal cue: T065–T067. Crop provisional từ `PG14`: `[56, 0, 100, 40]` → `SC14-P1-G2`.
    - G3 [react/hold] Cận Huyền nghe, mắt khô, nụ cười rất nhẹ; đèn ấm một phía mặt. Reveal cue: T068. Crop provisional từ `PG14`: `[56, 40, 100, 85]` → `SC14-P1-G3`.
- **Eye path:** Bàn/đèn → tay Lưu phẳng → nụ cười Huyền.
- **Mute test:** Tắt tiếng vẫn thấy khoảng cách thu hẹp và một lời hứa được tin.
- **Blind spots / director review:** Gợi cảm chỉ ánh đèn/cổ tay/khoảng gần, không thân mật literal; sách không chữ. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: đèn dầu/sách. Ra: đèn tắt dần, mưa đêm SC-15.
- **Audio cue liên kết:** A14-EST phòng yên; A14-0 lặng ngắn trước T068; không nhạc tình cảm dâng.
- **Trang phục/khóa riêng:** GĐ2 áo hồng ôm eo tinh tế SC-12–21, giày cao gót từ SC-12; SC-21 vải gấm cưới là vật chứng, Huyền chưa mặc áo cưới.

## SC-15 — Đêm không ngủ (T069–T070)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Khi lễ giáo đứng giữa ngưỡng cửa, ai bước qua trước?
  2. Nhân vật muốn gì / giấu gì: Huyền/Lưu muốn gần nhau, giấu sợ; người dẫn muốn khán giả soi lại tiêu chuẩn nhà/xe/lương
  3. Khán giả biết/cảm trước → sau: Trước: tình cảm chân thành tưởng đủ; sau: một cánh cửa khép và trang vở bỏ trống
  4. Điểm chuyển cảm xúc: Bóng hai người nhập một trên vách rồi đèn thấp dần cuối T070
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã tả mưa/tay/mạch đập — hình withhold thân thể, không gợi dục literal
- **Chiến lược hình:** withhold quyết định: hành lang, vệt sáng dưới cửa, bóng trên vách; supplement bằng hai tách trà nguội.
- **Establishing slide EST-15 (toàn cảnh):** EST 4s: hành lang tối, cửa sổ mưa mờ, vệt sáng dưới cửa phòng sách, nhà vắng.
- **Trang/grid:** 1 trang, 2 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG15` · layout L2** (panel không đều, G1 lớn nhất):
    - G1 [establish/counterpoint · **panel cảm xúc lớn nhất**] Hành lang trống, hai tách trà nguội trên bàn nhỏ; Huyền đứng xa cửa, tay chạm khung rồi rụt. Reveal cue: T069. Crop provisional từ `PG15`: `[0, 0, 62, 85]` → `SC15-P1-G1`.
    - G2 [withhold/hold] Cận vệt sáng dưới cửa khép, bóng chân dừng rồi biến mất; bóng hai người trên vách mờ nhập một, đèn thấp dần. Reveal cue: T070. Crop provisional từ `PG15`: `[62, 0, 100, 85]` → `SC15-P1-G2`.
- **Eye path:** Hành lang trống → tay rụt → vệt sáng dưới cửa.
- **Mute test:** Tắt tiếng vẫn hiểu một ngưỡng cửa đã bị bước qua mà không cần phô bày.
- **Blind spots / director review:** Trưởng thành nhưng tuyệt đối tinh tế: không giường, không cởi áo, không tư thế mời gọi; mưa không thành nhạc buồn. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: vệt sáng dưới cửa. Ra: vệt sáng thành nắng sớm SC-16; trang trắng.
- **Audio cue liên kết:** A15-EST mưa rất xa ở EST rồi rút hết; A15-0 im lặng ở T070; không nhạc.
- **Trang phục/khóa riêng:** GĐ2 áo hồng ôm eo tinh tế SC-12–21, giày cao gót từ SC-12; SC-21 vải gấm cưới là vật chứng, Huyền chưa mặc áo cưới.

## SC-16 — Vượt ranh giới (T071–T073)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Im lặng trong vở là che giấu hay trung thực?
  2. Nhân vật muốn gì / giấu gì: Huyền muốn bước tiếp cùng Lưu, giấu sợ nhà biết; người dẫn từ chối kể thêm
  3. Khán giả biết/cảm trước → sau: Trước: nửa trang trắng; sau: Huyền quyết tìm cách sống tiếp
  4. Điểm chuyển cảm xúc: Cô quay sang Lưu ngoài khung ở T073
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã nói nắng/tóc rối/sách nghiêng — hình không gợi dục sau đêm mưa
- **Chiến lược hình:** supplement bằng nửa trang trắng và nắng qua khe cửa; withhold chi tiết đêm trước.
- **Establishing slide EST-16 (toàn cảnh):** EST 3s: phòng sáng sớm, nắng qua khe cửa, bàn viết, cuốn vở mở.
- **Trang/grid:** 1 trang, 3 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG16` · layout L3** (panel không đều, G1 lớn nhất):
    - G1 [evidence · **panel cảm xúc lớn nhất**] Cuốn vở mở nửa trang trắng trống, bút đặt ngang, không chữ. Reveal cue: T071. Crop provisional từ `PG16`: `[0, 0, 56, 85]` → `SC16-P1-G1`.
    - G2 [react] Huyền áo hồng ngồi bên cửa sổ, điềm tĩnh nhìn nắng, đẹp và giữ phẩm giá. Reveal cue: T072. Crop provisional từ `PG16`: `[56, 0, 100, 40]` → `SC16-P1-G2`.
    - G3 [turn/hold] Cận Huyền quay sang Lưu ngoài khung, ánh mắt quyết định. Reveal cue: T073. Crop provisional từ `PG16`: `[56, 40, 100, 85]` → `SC16-P1-G3`.
- **Eye path:** Trang trắng → mặt Huyền trong nắng → ánh mắt quyết định.
- **Mute test:** Tắt tiếng vẫn thấy khoảng trống được tôn trọng và cô chọn bước tiếp.
- **Blind spots / director review:** Không dấu vết gợi dục; tóc/mặt không tiều tụy; trang trắng không chữ. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: trang trắng. Ra: thư gấp trong sách SC-17.
- **Audio cue liên kết:** A16-EST sáng sớm yên; A16-1 lật trang rất khẽ ở T071; không nhạc hy vọng giả.
- **Trang phục/khóa riêng:** GĐ2 áo hồng ôm eo tinh tế SC-12–21, giày cao gót từ SC-12; SC-21 vải gấm cưới là vật chứng, Huyền chưa mặc áo cưới.

## SC-17 — Giấu giếm (T074–T076)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Yêu lén trong nhà lễ giáo khác yêu lén học trò ở đâu?
  2. Nhân vật muốn gì / giấu gì: Huyền/Lưu muốn giữ hạnh phúc; mẹ muốn kiểm soát, giấu nghi ngờ
  3. Khán giả biết/cảm trước → sau: Trước: thư trong sách là trò giấu; sau: bị phát hiện có thể hỏng cả đời
  4. Điểm chuyển cảm xúc: Mép thư thò ra và tay Huyền che muộn ở T076
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã đùa ngăn bàn/dép mẹ — hình giữ căng, không gag
- **Chiến lược hình:** withhold lá thư tới panel cuối; supplement bằng tay giữ sách quá chặt.
- **Establishing slide EST-17 (toàn cảnh):** EST 3s: hành lang nhà ông phán chiều, cửa phòng Huyền khép hờ, vệt sáng hẹp.
- **Trang/grid:** 1 trang, 3 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG17` · layout L3** (panel không đều, G1 lớn nhất):
    - G1 [establish/withhold · **panel cảm xúc lớn nhất**] Huyền bên bàn học, sách mở đúng một trang, tay giữ mép sách quá chặt. Reveal cue: T074. Crop provisional từ `PG17`: `[0, 0, 56, 85]` → `SC17-P1-G1`.
    - G2 [turn] Mẹ đứng ở cửa không bước vào, mắt nhìn trang sách không nhìn con. Reveal cue: T075. Crop provisional từ `PG17`: `[56, 0, 100, 40]` → `SC17-P1-G2`.
    - G3 [evidence/hold] Cận mép lá thư thò khỏi trang sách, tay Huyền che vội nhưng muộn. Reveal cue: T076. Crop provisional từ `PG17`: `[56, 40, 100, 85]` → `SC17-P1-G3`.
- **Eye path:** Huyền/sách → mẹ ở cửa → mép thư.
- **Mute test:** Tắt tiếng vẫn thấy bí mật suýt lộ và câu đáp quá ngoan không xóa nghi ngờ.
- **Blind spots / director review:** Thư không chữ; mẹ không ác quỷ hóa; không tim đập minh họa. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: thư trong sách. Ra: lật sách sang tiền đếm SC-18.
- **Audio cue liên kết:** A17-EST nhà yên/đồng hồ xa; A17-1 guốc mẹ dừng trước cửa cuối T074; lặng trước T076.
- **Trang phục/khóa riêng:** GĐ2 áo hồng ôm eo tinh tế SC-12–21, giày cao gót từ SC-12; SC-21 vải gấm cưới là vật chứng, Huyền chưa mặc áo cưới.

## SC-18 — Bàn trốn (T077–T082)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Hai vé tàu và một tháng ăn có thắng nổi lễ giáo không?
  2. Nhân vật muốn gì / giấu gì: Huyền muốn trốn và đã chuẩn bị tiền; Lưu muốn đi, giấu lo tiền không đủ
  3. Khán giả biết/cảm trước → sau: Trước: kế hoạch có vẻ khả thi; sau: thứ Năm sắp phá thứ Bảy
  4. Điểm chuyển cảm xúc: Nụ cười khô ở câu ăn ít rồi ánh sáng tắt ở giấy hẹn T082
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã đếm tiền/vé — hình không hiện số tiền/chữ hẹn
- **Chiến lược hình:** supplement bằng khăn tiền ít hơn tưởng tượng; withhold biến cố thứ Năm.
- **Establishing slide EST-18 (toàn cảnh):** EST 3s: góc phố vắng cuối chiều, hai người nhỏ trong khung, nhà giàu mờ phía sau.
- **Trang/grid:** 1 trang, 3 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG18` · layout L3** (panel không đều, G1 lớn nhất):
    - G1 [evidence · **panel cảm xúc lớn nhất**] Cận tay Huyền mở khăn tiền, tiền ít, tay run mà mắt sáng. Reveal cue: T077–T078. Crop provisional từ `PG18`: `[0, 0, 56, 85]` → `SC18-P1-G1`.
    - G2 [react] Hai mặt gần nhau cười khô ngắn, Lưu nhìn tiền rồi nhìn Huyền. Reveal cue: T079–T081. Crop provisional từ `PG18`: `[56, 0, 100, 40]` → `SC18-P1-G2`.
    - G3 [withhold/hold] Giấy hẹn không chữ cạnh tiền, mép khung tối dần; không hiện thứ Năm. Reveal cue: T082. Crop provisional từ `PG18`: `[56, 40, 100, 85]` → `SC18-P1-G3`.
- **Eye path:** Khăn tiền → hai mặt cười → giấy hẹn tối dần.
- **Mute test:** Tắt tiếng vẫn thấy kế hoạch nghèo mà thật, và bóng biến cố phủ lên.
- **Blind spots / director review:** Tiền không số/chữ; không còi tàu minh họa; hy vọng không sến. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: khăn tiền. Ra: cửa phòng khách đóng, tin định hôn SC-19.
- **Audio cue liên kết:** A18-EST phố xa; A18-1 xu/giấy khẽ khi đếm, dừng hẳn T082; không nhạc hy vọng.
- **Trang phục/khóa riêng:** GĐ2 áo hồng ôm eo tinh tế SC-12–21, giày cao gót từ SC-12; SC-21 vải gấm cưới là vật chứng, Huyền chưa mặc áo cưới.

## SC-19 — Tin định hôn (T083–T092)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Cha gả con vì hạnh phúc hay vì một bản CV giàu sang?
  2. Nhân vật muốn gì / giấu gì: Cha muốn chốt hôn nhân; Huyền muốn được thương; mẹ giấu đồng cảm
  3. Khán giả biết/cảm trước → sau: Trước: kế hoạch thứ Bảy còn sống; sau: việc đã định, Lưu sắp nghe tin
  4. Điểm chuyển cảm xúc: Huyền hỏi “Mẹ con có sao không, cha đã hỏi mẹ chưa?” T090
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã tả Kim/ô tô/CV — hình không flex xe, không meme
- **Chiến lược hình:** counterpoint cha tuyên bố như văn bản với mẹ gấp khăn; supplement bằng xếp hàng gia đình.
- **Establishing slide EST-19 (toàn cảnh):** EST 3s: phòng khách tối thứ Năm, đèn ấm, cả nhà xếp ghế, Huyền ở mép khung, đồng hồ quả lắc.
- **Trang/grid:** 2 trang, 6 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG19A` · layout T3** (panel không đều, G1 lớn nhất):
    - G1 [establish · **panel cảm xúc lớn nhất**] Cha ngồi giữa tuyên bố, mẹ và vợ bé hai phía, Huyền đứng mép khung. Reveal cue: T083–T084. Crop provisional từ `PG19A`: `[0, 0, 100, 50]` → `SC19-P1-G1`.
    - G2 [evidence/counterpoint] Kim chỉ là vật chứng xa: chìa khóa ô tô và ly rượu trên bàn phụ, không cận flex; Huyền nhìn cha. Reveal cue: T085. Crop provisional từ `PG19A`: `[0, 50, 58, 85]` → `SC19-P1-G2`.
    - G3 [react] Huyền đối đáp, tay nắm mép áo; cha không nhìn cô khi nói giàu sang/ô tô. Reveal cue: T086–T089. Crop provisional từ `PG19A`: `[58, 50, 100, 85]` → `SC19-P1-G3`.
  - **Trang 2 · master `PG19B` · layout L3** (panel không đều, G1 lớn nhất):
    - G1 [turn · **panel cảm xúc lớn nhất**] Cận Huyền hỏi ngược, mắt nhìn mẹ không nhìn cha; panel lớn nhất trang. Reveal cue: T090. Crop provisional từ `PG19B`: `[0, 0, 56, 85]` → `SC19-P2-G1`.
    - G2 [evidence] Cận tay mẹ gấp đi gấp lại góc khăn, mặt mẹ ngoài khung. Reveal cue: T091. Crop provisional từ `PG19B`: `[56, 0, 100, 40]` → `SC19-P2-G2`.
    - G3 [hold] Huyền chết lặng, giấy hẹn thứ Bảy trong tay bị nhà tối nuốt dần; cha đập bàn ngoài trọng tâm. Reveal cue: T092. Crop provisional từ `PG19B`: `[56, 40, 100, 85]` → `SC19-P2-G3`.
- **Eye path:** Cha giữa → vật chứng Kim → Huyền phản kháng → câu hỏi sang mẹ → tay mẹ → giấy hẹn.
- **Mute test:** Tắt tiếng vẫn thấy hôn nhân bị tuyên bố, con gái hỏi đúng chỗ đau, mẹ im lặng.
- **Blind spots / director review:** Không ô tô khoe; không biến cha thành hề; hai trang vì hai chuyển cảm xúc: tuyên bố và câu hỏi về mẹ. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: giấy hẹn thứ Bảy. Ra: góc khăn gấp nối lá thư chưa bóc SC-20.
- **Audio cue liên kết:** A19-EST đồng hồ quả lắc; A19-1 đồng hồ hạ ở lặng sau T090; không tiếng ô tô/nhạc.
- **Trang phục/khóa riêng:** GĐ2 áo hồng ôm eo tinh tế SC-12–21, giày cao gót từ SC-12; SC-21 vải gấm cưới là vật chứng, Huyền chưa mặc áo cưới.

## SC-20 — Lưu tuyệt vọng (T093–T096)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Ai khép hai cánh cửa cùng lúc khiến người trẻ không còn khe sáng?
  2. Nhân vật muốn gì / giấu gì: Lưu muốn giữ Huyền nhưng tưởng đường đã tắt; Huyền muốn giữ hẹn nhưng thư đến muộn
  3. Khán giả biết/cảm trước → sau: Trước: tin đính hôn; sau: mất mát và thư chưa bóc thành bằng chứng chậm một đêm
  4. Điểm chuyển cảm xúc: Lá thư chưa bóc cạnh bàn đèn ở T095
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã nói rõ tự kết liễu — hình tuyệt đối không hiện phương thức/thi thể, không lãng mạn hóa
- **Chiến lược hình:** withhold người và hành động; supplement bằng phòng trống, giấy úp, thư chưa bóc. [NO-HUMOR].
- **Establishing slide EST-20 (toàn cảnh):** EST 4s: phòng trọ Lưu trống, bàn đèn một mình, ghế đổ bóng dài, máy đứng yên.
- **Trang/grid:** 1 trang, 2 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG20` · layout L2** (panel không đều, G1 lớn nhất):
    - G1 [withhold · **panel cảm xúc lớn nhất**] Bàn đèn, mấy dòng giấy úp mặt xuống không đọc được, sách sờn gáy mở trang cũ; không người. Reveal cue: T093–T094. Crop provisional từ `PG20`: `[0, 0, 62, 85]` → `SC20-P1-G1`.
    - G2 [evidence/hold] Lá thư Huyền chưa bóc nằm cạnh, phong bì nguyên, đèn tắt dần; giữ lặng dài. Reveal cue: T095–T096. Crop provisional từ `PG20`: `[62, 0, 100, 85]` → `SC20-P1-G2`.
- **Eye path:** Bàn đèn trống → thư chưa bóc.
- **Mute test:** Tắt tiếng vẫn hiểu người đã vắng và một lá thư đến muộn không cứu được hẹn.
- **Blind spots / director review:** Vùng không đùa: không nhạc, không thơ mộng hóa, không chi tiết tự hại; giấy/thư không chữ. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: thư chưa bóc. Ra: kéo cắt vải lạnh SC-21.
- **Audio cue liên kết:** A20-0 không nhạc toàn cảnh, chỉ room tone và lặng 1,4s sau T094, 1,6s cuối; tiếng không lộ điều hình giấu.
- **Trang phục/khóa riêng:** GĐ2 áo hồng ôm eo tinh tế SC-12–21, giày cao gót từ SC-12; SC-21 vải gấm cưới là vật chứng, Huyền chưa mặc áo cưới.

## SC-21 — Tang tóc lặng (T097–T100)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Vì sao đám cưới vẫn chạy khi một người vừa mất?
  2. Nhân vật muốn gì / giấu gì: Huyền muốn khóc/giữ sách Lưu; mẹ muốn con nín vì họ hàng; nhà muốn cưới trọn
  3. Khán giả biết/cảm trước → sau: Trước: tang tóc thật; sau: Huyền học im lặng như búp bê
  4. Điểm chuyển cảm xúc: Cô giơ tay cho thợ đo áo cưới ở T100
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã nói hoa/kéo/vải — hình không khóc lóc phô trương
- **Chiến lược hình:** counterpoint vải cưới chiếm khung với Huyền nhỏ ở góc. [NO-HUMOR].
- **Establishing slide EST-21 (toàn cảnh):** EST 3s: phòng khách ban ngày, thợ may trải vải gấm đỏ rượu, hoa cưới, Huyền mép khung ôm sách.
- **Trang/grid:** 1 trang, 3 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG21` · layout L3** (panel không đều, G1 lớn nhất):
    - G1 [establish · **panel cảm xúc lớn nhất**] Vải áo cưới trải dài nửa khung, Huyền nhỏ ở góc ôm sách Lưu, mắt sưng nhưng phẩm giá giữ nguyên. Reveal cue: T097. Crop provisional từ `PG21`: `[0, 0, 56, 85]` → `SC21-P1-G1`.
    - G2 [turn] Mẹ cúi gần con, tay không chạm, mắt nhìn ra cửa sợ họ hàng. Reveal cue: T098. Crop provisional từ `PG21`: `[56, 0, 100, 40]` → `SC21-P1-G2`.
    - G3 [hold] Cận Huyền mắt khô dần, giơ tay cho thợ đo vải; thợ mờ phía sau vẫn làm. Reveal cue: T099–T100. Crop provisional từ `PG21`: `[56, 40, 100, 85]` → `SC21-P1-G3`.
- **Eye path:** Vải cưới → mẹ né chạm → tay Huyền giơ đo.
- **Mute test:** Tắt tiếng vẫn thấy thế giới cưới xin không dừng vì nỗi đau.
- **Blind spots / director review:** Vùng không đùa; nước mắt tiết chế, không cận sobbing; vải gấm không nuốt mặt vào phụ đề. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: sách Lưu/vải cưới. Ra: vải thành xe hoa SC-22.
- **Audio cue liên kết:** A21-EST kéo cắt vải đều; A21-1 kéo tiếp tục qua “Con nín”; không nhạc.
- **Trang phục/khóa riêng:** GĐ2 áo hồng ôm eo tinh tế SC-12–21, giày cao gót từ SC-12; SC-21 vải gấm cưới là vật chứng, Huyền chưa mặc áo cưới.

## SC-22 — Chặng 3 — Lấy chồng (T101–T102)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Đám cưới này là hôn nhân hay một vụ mua bán có pháo?
  2. Nhân vật muốn gì / giấu gì: Nhà muốn tiếng giàu; Huyền muốn biến mất khỏi lễ; khán giả phải thấy cô dâu không được hỏi
  3. Khán giả biết/cảm trước → sau: Trước: áo cưới đo trên người lặng; sau: cổng khép, cô vào nhà Kim
  4. Điểm chuyển cảm xúc: Bánh xe lăn qua nắng và cổng khép T102
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã gọi người mua/món hàng — hình không thẻ chặng chữ, không minh họa chợ
- **Chiến lược hình:** counterpoint pháo/xe hoa rộn với cô dâu lặng sau rèm.
- **Establishing slide EST-22 (toàn cảnh):** EST 3s: cổng nhà ông phán, xe hoa đỗ, pháo giấy rơi ít, người nhà tiễn xa.
- **Trang/grid:** 1 trang, 2 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG22` · layout L2** (panel không đều, G1 lớn nhất):
    - G1 [establish · **panel cảm xúc lớn nhất**] Xe hoa và cổng, khách/nhà tiễn ở xa, Huyền áo gấm đỏ rượu lặng sau rèm/cửa xe. Reveal cue: T101. Crop provisional từ `PG22`: `[0, 0, 62, 85]` → `SC22-P1-G1`.
    - G2 [hold] Bánh xe lăn qua vệt nắng, cổng khép lại phía sau, pháo giấy rơi xuống gạch. Reveal cue: T102. Crop provisional từ `PG22`: `[62, 0, 100, 85]` → `SC22-P1-G2`.
- **Eye path:** Cổng/xe hoa → bánh xe/cổng khép.
- **Mute test:** Tắt tiếng vẫn thấy lễ lớn đưa một cô dâu im lặng rời nhà.
- **Blind spots / director review:** Không nhạc cưới vui; không thẻ chữ; áo gấm đẹp nhưng mặt không rạng rỡ giả. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: vải cưới. Ra: tiếng khách chúc SC-23.
- **Audio cue liên kết:** A22-EST pháo ngắn xa, tắt trước T102; A22-0 lặng 0,6s trước câu kết.
- **Trang phục/khóa riêng:** GĐ3 áo gấm đỏ rượu lấy chồng, đẹp điềm tĩnh, gợi cảm tinh tế.

## SC-23 — Đám cưới nhà giàu (T103–T106)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Ai đang được chúc phúc: cô dâu hay tài chọn hàng của chú rể?
  2. Nhân vật muốn gì / giấu gì: Kim muốn flex vợ/xe; khách muốn khen; Huyền muốn trốn vào một điểm trên sàn
  3. Khán giả biết/cảm trước → sau: Trước: tiệc rộn; sau: cô dâu như khách lạ trong cưới mình
  4. Điểm chuyển cảm xúc: Cận Huyền nhìn sàn, khách mờ chuyển động quanh T106
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã đùa flex — hình deadpan, không meme
- **Chiến lược hình:** counterpoint khách/Kim chuyển động với Huyền bất động.
- **Establishing slide EST-23 (toàn cảnh):** EST 3s: tiệc cưới nhà giàu đèn sáng, khách đông, Huyền áo gấm đỏ rượu giữa khung mà như ngoài khung.
- **Trang/grid:** 1 trang, 3 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG23` · layout T3** (panel không đều, G1 lớn nhất):
    - G1 [establish · **panel cảm xúc lớn nhất**] Khách nâng ly chúc, Kim cười răng vàng giữa đám đông. Reveal cue: T103–T104. Crop provisional từ `PG23`: `[0, 0, 100, 50]` → `SC23-P1-G1`.
    - G2 [turn] Kim quay giới thiệu vợ như khoe món đồ, tay chỉ về Huyền. Reveal cue: T105. Crop provisional từ `PG23`: `[0, 50, 58, 85]` → `SC23-P1-G2`.
    - G3 [hold] Cận Huyền mắt khô nhìn đúng một điểm trên sàn, tà gấm quét bụi, khách mờ quanh. Reveal cue: T106. Crop provisional từ `PG23`: `[58, 50, 100, 85]` → `SC23-P1-G3`.
- **Eye path:** Khách/Kim → tay Kim chỉ → điểm sàn của Huyền.
- **Mute test:** Tắt tiếng vẫn thấy cô dâu bị trưng bày và tự rút khỏi tiệc.
- **Blind spots / director review:** Không làm Huyền cười hạnh phúc; răng vàng/ly rượu không caricature; gợi cảm chỉ áo gấm ôm eo tinh tế. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: ly rượu cưới. Ra: điểm sàn nối sàn nhà Kim trống SC-24.
- **Audio cue liên kết:** A23-EST chúc tụng/ly chạm xa; A23-1 tiếng tiệc hạ dần tới gần im ở T106.
- **Trang phục/khóa riêng:** GĐ3 áo gấm đỏ rượu lấy chồng, đẹp điềm tĩnh, gợi cảm tinh tế.

## SC-24 — Ở riêng như bà hoàng (T107–T110)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: “Tự do” do chồng ban có phải tự do không?
  2. Nhân vật muốn gì / giấu gì: Kim muốn ban ơn; Huyền muốn việc sống thật; người hầu giữ trật tự
  3. Khán giả biết/cảm trước → sau: Trước: nhà riêng sang; sau: phòng trống và lịch tiếp khách là cái lồng mới
  4. Điểm chuyển cảm xúc: Bàn trang điểm/ghế trống ban ngày chuyển đèn hội T110
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã giải nghĩa tham tá — hình không thẻ chữ, không minh họa chức danh
- **Chiến lược hình:** supplement bằng không gian rộng trống nuốt Huyền.
- **Establishing slide EST-24 (toàn cảnh):** EST 3s: nhà Kim rộng sạch trống, đèn chùm, bàn trang điểm gương lớn, Huyền nhỏ giữa phòng khách.
- **Trang/grid:** 1 trang, 3 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG24` · layout L3** (panel không đều, G1 lớn nhất):
    - G1 [establish · **panel cảm xúc lớn nhất**] Kim đứng cửa ban ơn, người hầu cúi xa, Huyền ngồi một mình giữa phòng. Reveal cue: T107. Crop provisional từ `PG24`: `[0, 0, 56, 85]` → `SC24-P1-G1`.
    - G2 [turn] Cận Huyền hỏi thật, mắt nhìn quanh phòng trống. Reveal cue: T108–T109. Crop provisional từ `PG24`: `[56, 0, 100, 40]` → `SC24-P1-G2`.
    - G3 [evidence/hold] Bàn trang điểm và ghế tiếp khách trống ban ngày, đèn hội bật dần phía sau. Reveal cue: T110. Crop provisional từ `PG24`: `[56, 40, 100, 85]` → `SC24-P1-G3`.
- **Eye path:** Kim ở cửa → mặt Huyền → ghế trống/đèn hội.
- **Mute test:** Tắt tiếng vẫn thấy “bà hoàng” bị đặt trong phòng trưng bày trống.
- **Blind spots / director review:** Không biến người hầu thành nền vô danh quá mức; nhà sang nhưng lạnh; trang phục giai đoạn lấy chồng. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: ghế trống. Ra: đèn phòng khách SC-25.
- **Audio cue liên kết:** A24-EST quạt máy đều xuyên cảnh; A24-1 ly khách vọng rất xa cuối T110, không mở hội thật.
- **Trang phục/khóa riêng:** GĐ3 áo dài phu nhân ôm eo sang tông đỏ rượu/tối tiếp khách (SC-25–32, không mặc lại áo cưới gấm), gợi cảm tinh tế trưởng thành.

## SC-25 — Kim sùng Âu hóa (T111–T113)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Giới thiệu vợ theo dáng/máy khác giới thiệu ô tô ở đâu?
  2. Nhân vật muốn gì / giấu gì: Kim muốn khách công nhận đẳng cấp; Huyền muốn không bị đấu giá; khách muốn ngắm
  3. Khán giả biết/cảm trước → sau: Trước: Huyền là phu nhân; sau: ánh mắt khách biến cô thành vật và Tân sắp vào
  4. Điểm chuyển cảm xúc: Bóng khách mới ở cửa, Kim hạ giọng T113
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã tả eo/da/môi — hình không quét thân thể, tập trung ánh mắt và tay lạnh quanh ly
- **Chiến lược hình:** counterpoint Kim nói lớn với Huyền cầm ly ngón tay lạnh; withhold mặt Tân.
- **Establishing slide EST-25 (toàn cảnh):** EST 2s: phòng khách tối đèn chùm, khách Âu hóa, Huyền áo dài phu nhân ôm eo sang tông đỏ rượu/tối cạnh Kim.
- **Trang/grid:** 1 trang, 3 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG25` · layout L3** (panel không đều, G1 lớn nhất):
    - G1 [establish · **panel cảm xúc lớn nhất**] Kim giơ ly giới thiệu, Huyền mỉm cười đúng mực, cổ áo vừa phải dưới đèn chùm. Reveal cue: T111. Crop provisional từ `PG25`: `[0, 0, 56, 85]` → `SC25-P1-G1`.
    - G2 [react] Ánh mắt khách dồn vào Huyền, Kim bị đẩy ra mép khung; cận tay Huyền lạnh quanh ly. Reveal cue: T112. Crop provisional từ `PG25`: `[56, 0, 100, 40]` → `SC25-P1-G2`.
    - G3 [withhold] Bóng người khách mới ở cửa, Kim quay lại hạ giọng, chưa lộ mặt Tân. Reveal cue: T113. Crop provisional từ `PG25`: `[56, 40, 100, 85]` → `SC25-P1-G3`.
- **Eye path:** Kim/Huyền → mắt khách/tay ly → bóng ở cửa.
- **Mute test:** Tắt tiếng vẫn thấy vợ bị trưng bày và một quyền lực mới bước vào.
- **Blind spots / director review:** Gợi cảm tinh tế trưởng thành, không hở hang/tư thế mời; khách không lewd caricature. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: ly rượu/tay lạnh. Ra: bóng cửa thành Tân SC-26.
- **Audio cue liên kết:** A25-EST nhạc phòng khách rất nhỏ + ly chạm; A25-1 nhạc hạ một nhịp ở T113, không sting.
- **Trang phục/khóa riêng:** GĐ3 áo dài phu nhân ôm eo sang tông đỏ rượu/tối tiếp khách (SC-25–32, không mặc lại áo cưới gấm), gợi cảm tinh tế trưởng thành.

## SC-26 — Tân xuất hiện (T114–T116)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Kim cần Tân vì làm ăn, Tân nhìn Huyền vì điều gì?
  2. Nhân vật muốn gì / giấu gì: Kim muốn mối vốn; Tân muốn chinh phục/định giá; Huyền vừa sợ vừa lạ vì được khao khát
  3. Khán giả biết/cảm trước → sau: Trước: khách mới; sau: tam giác tiền–vợ–người tình hình thành
  4. Điểm chuyển cảm xúc: Mắt Tân liếc nhẫn/ly rồi về Huyền T116
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã nói nợ/mối làm ăn — hình không giấy tờ số liệu
- **Chiến lược hình:** supplement bằng ghế/ly Kim vội phục vụ Tân; counterpoint Kim cười toe với Huyền cảm nhận ánh mắt.
- **Establishing slide EST-26 (toàn cảnh):** EST 2s: sảnh nhà Kim, Tân vét trắng nhẫn kim cương bước vào, Kim vội ra đón.
- **Trang/grid:** 1 trang, 3 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG26` · layout L3** (panel không đều, G1 lớn nhất):
    - G1 [establish · **panel cảm xúc lớn nhất**] Kim cúi chào/kéo ghế/rót rượu cho Tân, Huyền đứng sau quan sát. Reveal cue: T114. Crop provisional từ `PG26`: `[0, 0, 56, 85]` → `SC26-P1-G1`.
    - G2 [turn] Tân nhìn Huyền khen, Huyền giữ nụ cười xã giao, khoảng cách lịch sự nhưng mắt dừng lâu. Reveal cue: T115. Crop provisional từ `PG26`: `[56, 0, 100, 40]` → `SC26-P1-G2`.
    - G3 [evidence/hold] Cận mắt Tân liếc nhẫn, ly, rồi về Huyền như nhẩm giá; tay Huyền siết ly. Reveal cue: T116. Crop provisional từ `PG26`: `[56, 40, 100, 85]` → `SC26-P1-G3`.
- **Eye path:** Kim phục vụ Tân → hai ánh mắt → nhẫn/ly/tay siết.
- **Mute test:** Tắt tiếng vẫn thấy tiền quyền và ham muốn cùng định giá Huyền.
- **Blind spots / director review:** Tân hào hoa không anh hùng hóa; gợi cảm ở ánh mắt/khoảng cách, không phô thân. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: nhẫn kim cương của Tân. Ra: mắt Tân nối ghế bị kéo SC-27.
- **Audio cue liên kết:** A26-EST nhạc phòng khách tiếp nối, hạ dưới thoại; A26-1 ly chạm khẽ; không nhạc tán tỉnh.
- **Trang phục/khóa riêng:** GĐ3 áo dài phu nhân ôm eo sang tông đỏ rượu/tối tiếp khách (SC-25–32, không mặc lại áo cưới gấm), gợi cảm tinh tế trưởng thành.

## SC-27 — Chồng đưa vợ ra giao thiệp (T117–T121)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Kim đang giao thiệp hay đang giao vợ?
  2. Nhân vật muốn gì / giấu gì: Kim muốn mối làm ăn và giữ mặt; Huyền muốn nghe chồng nói thẳng; Tân chờ được phục vụ
  3. Khán giả biết/cảm trước → sau: Trước: tiếp khách xã giao; sau: ghế bị kéo sát, vợ thành công cụ
  4. Điểm chuyển cảm xúc: Chân ghế rít và Kim lùi hài lòng T120–T121
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã dịch cabin nhiệm vụ — hình không biểu đồ/meme, để ghế nói
- **Chiến lược hình:** supplement bằng tấm rèm và chiếc ghế; counterpoint Kim tưởng cầm quân với vị trí người kéo ghế.
- **Establishing slide EST-27 (toàn cảnh):** EST 2s: sau rèm phòng khách nhà Kim, nhạc/ly rượu vọng vào, Kim cầm ly thì thầm với Huyền.
- **Trang/grid:** 1 trang, 4 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG27` · layout T4** (panel không đều, G1 lớn nhất):
    - G1 [turn · **panel cảm xúc lớn nhất**] Sau rèm, Kim hạ giọng giao việc; Huyền nhìn qua khe rèm về Tân đang chờ. Reveal cue: T117–T118. Crop provisional từ `PG27`: `[0, 0, 100, 46]` → `SC27-P1-G1`.
    - G2 [withhold] Kim né ánh mắt vợ, tay đặt lên lưng ghế, nói cả ba việc phải làm. Reveal cue: T119. Crop provisional từ `PG27`: `[0, 46, 38, 85]` → `SC27-P1-G2`.
    - G3 [evidence] Kim kéo ghế đặt Huyền sát Tân, tà áo chạm ống quần vét trắng; ánh đèn trên cổ tay nâng ly. Reveal cue: T120. Crop provisional từ `PG27`: `[38, 46, 72, 85]` → `SC27-P1-G3`.
    - G4 [hold] Kim lùi ra khỏi khung hài lòng, Tân nâng ly cảm ơn như với người phục vụ; ghế ở giữa. Reveal cue: T121. Crop provisional từ `PG27`: `[72, 46, 100, 85]` → `SC27-P1-G4`.
- **Eye path:** Rèm/khe nhìn → tay Kim trên ghế → ghế kéo sát → Kim lùi.
- **Mute test:** Tắt tiếng vẫn thấy chồng tự tay đặt vợ cạnh người đàn ông khác.
- **Blind spots / director review:** Gợi cảm tinh tế: cổ tay/tà áo/khoảng sát, không thân mật; ghế là vật chứng chính. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: chiếc ghế. Ra: ghế cạnh Tân nối bàn cà phê SC-28.
- **Audio cue liên kết:** A27-EST tiệc xa sau rèm; A27-1 chân ghế rít land T120; không nhạc.
- **Trang phục/khóa riêng:** GĐ3 áo dài phu nhân ôm eo sang tông đỏ rượu/tối tiếp khách (SC-25–32, không mặc lại áo cưới gấm), gợi cảm tinh tế trưởng thành.

## SC-28 — Vụng trộm bắt đầu (T122–T128)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Được nhìn như đàn bà khác bị khoe như món đồ ở đâu, và cái giá là gì?
  2. Nhân vật muốn gì / giấu gì: Tân muốn chinh phục; Huyền muốn được nghe/khao khát, giấu nghi ngờ red flag
  3. Khán giả biết/cảm trước → sau: Trước: hẹn cà phê lịch sự; sau: rèm ren khép, cô về muộn và cười nhiều hơn
  4. Điểm chuyển cảm xúc: Nụ cười thật rồi tắt dần trước tách nguội T128
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã nói tay/bàn/hơi thở — hình withhold sau rèm, không gợi dục literal
- **Chiến lược hình:** supplement bằng khoảng cách bàn thu hẹp và tách cà phê nguội; withhold sau rèm ren.
- **Establishing slide EST-28 (toàn cảnh):** EST 3s: quán cà phê góc khuất sau rèm ren, tách cà phê, phố mờ ngoài kính.
- **Trang/grid:** 1 trang, 3 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG28` · layout L3** (panel không đều, G1 lớn nhất):
    - G1 [establish · **panel cảm xúc lớn nhất**] Hai người hai phía bàn, ngón tay Tân lướt mu bàn tay Huyền, cô không rụt. Reveal cue: T122–T123. Crop provisional từ `PG28`: `[0, 0, 56, 85]` → `SC28-P1-G1`.
    - G2 [react] Đối đáp sắc trong một ô: Huyền mỉm cười thật, Tân diễn ngạc nhiên, khoảng cách gần dần. Reveal cue: T124–T127. Crop provisional từ `PG28`: `[56, 0, 100, 40]` → `SC28-P1-G2`.
    - G3 [hold/withhold] Cận Huyền nụ cười tắt dần, tách cà phê còn nguyên, rèm ren khép mờ phía sau. Reveal cue: T128. Crop provisional từ `PG28`: `[56, 40, 100, 85]` → `SC28-P1-G3`.
- **Eye path:** Bàn/tay → hai mặt đối đáp → tách nguội/rèm khép.
- **Mute test:** Tắt tiếng vẫn thấy tán tỉnh, cô mềm lòng, rồi một cánh rèm khép lại.
- **Blind spots / director review:** Trưởng thành tinh tế: tay/ánh mắt/rèm, không giường/thân thể; Tân không lãng mạn hóa. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: rèm ren/tách cà phê. Ra: nụ cười thật nối Kim khoe SC-29.
- **Audio cue liên kết:** A28-EST quán xa/thìa tách; A28-1 âm quán hạ dần ở T128; không nhạc lãng mạn.
- **Trang phục/khóa riêng:** GĐ3 áo dài phu nhân ôm eo sang tông đỏ rượu/tối tiếp khách (SC-25–32, không mặc lại áo cưới gấm), gợi cảm tinh tế trưởng thành.

## SC-29 — Kim khen vợ tân thời (T129–T131)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Kim đang flex điều gì mà cả phòng đã biết trước anh ta?
  2. Nhân vật muốn gì / giấu gì: Kim muốn tự hào; khách/bà vợ giấu tin đồn; Huyền giữ mặt xã giao
  3. Khán giả biết/cảm trước → sau: Trước: Kim lớn tiếng; sau: ánh mắt sau lưng anh ta kể sự thật
  4. Điểm chuyển cảm xúc: Hai khách liếc nhau sau lưng Kim T130–T131
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã nói lịch hẹn kín — hình không lịch/chữ
- **Chiến lược hình:** counterpoint Kim tiền cảnh lớn tiếng với ánh mắt khách sau lưng.
- **Establishing slide EST-29 (toàn cảnh):** EST 2s: phòng khách nhà Kim đông bạn bè, Kim giữa khung nâng ly, Huyền cạnh bên.
- **Trang/grid:** 1 trang, 2 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG29` · layout L2** (panel không đều, G1 lớn nhất):
    - G1 [establish · **panel cảm xúc lớn nhất**] Kim nâng ly khoe, Huyền mỉm cười xã giao, khách cười theo. Reveal cue: T129. Crop provisional từ `PG29`: `[0, 0, 62, 85]` → `SC29-P1-G1`.
    - G2 [react/hold] Hai bà vợ/khách liếc nhau sau lưng Kim, môi mím; Kim không thấy. Reveal cue: T130–T131. Crop provisional từ `PG29`: `[62, 0, 100, 85]` → `SC29-P1-G2`.
- **Eye path:** Kim giữa khung → ánh mắt sau lưng.
- **Mute test:** Tắt tiếng vẫn thấy người khoe là người biết cuối cùng.
- **Blind spots / director review:** Không cười nhạo Huyền; tin đồn nằm ở ánh mắt, không thì thầm chữ. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: ly rượu Kim. Ra: ánh mắt khách nối quà/nữ trang SC-30.
- **Audio cue liên kết:** A29-EST cười khách/ly chạm; A29-0 cười tắt dần sau T130, “Rộng thật” rơi vào lặng.
- **Trang phục/khóa riêng:** GĐ3 áo dài phu nhân ôm eo sang tông đỏ rượu/tối tiếp khách (SC-25–32, không mặc lại áo cưới gấm), gợi cảm tinh tế trưởng thành.

## SC-30 — Say men tự do (T132–T134)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Rực rỡ vì được khao khát là tự do hay một cái lồng mới?
  2. Nhân vật muốn gì / giấu gì: Huyền muốn sống/trả thù, giấu tự lừa; Tân vắng mặt nhưng quà ở lại
  3. Khán giả biết/cảm trước → sau: Trước: quà/vòng/đêm hội; sau: câu hỏi bị gạch và chuyện vỡ lở sắp tới
  4. Điểm chuyển cảm xúc: Mặt trong gương tự hỏi T133, bút gạch rách giấy T134
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã liệt kê quà/áo/son — hình không catalogue, tập trung gương và lề vở
- **Chiến lược hình:** counterpoint nữ trang xếp như sổ nợ với mặt thật trong gương.
- **Establishing slide EST-30 (toàn cảnh):** EST 3s: bàn trang điểm đêm, hộp quà mở, vòng ngọc, Huyền trước gương áo dài ôm eo tinh tế.
- **Trang/grid:** 1 trang, 3 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG30` · layout L3** (panel không đều, G1 lớn nhất):
    - G1 [evidence · **panel cảm xúc lớn nhất**] Tay Huyền chạm quà/vòng ngọc xếp hàng, ánh mắt đàn ông chỉ là bóng mờ ngoài cửa sổ. Reveal cue: T132. Crop provisional từ `PG30`: `[0, 0, 56, 85]` → `SC30-P1-G1`.
    - G2 [turn] Cận mặt trong gương mắt khô tự hỏi, tháo vòng ngọc, không thì thầm kịch. Reveal cue: T133. Crop provisional từ `PG30`: `[56, 0, 100, 40]` → `SC30-P1-G2`.
    - G3 [evidence/hold] Dòng lề vở bị gạch mạnh, ngòi bút dừng, giấy rách nhẹ; chữ không đọc được. Reveal cue: T134. Crop provisional từ `PG30`: `[56, 40, 100, 85]` → `SC30-P1-G3`.
- **Eye path:** Quà/vòng → mặt gương → bút gạch.
- **Mute test:** Tắt tiếng vẫn thấy hào nhoáng biến thành tự vấn và một dòng bị xóa.
- **Blind spots / director review:** Gương không gợi dục; chữ vở không đọc; ô tô phanh không minh họa bằng hình xe. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: vòng ngọc/lề vở. Ra: ngòi bút dừng nối lá thư SC-31.
- **Audio cue liên kết:** A30-EST nhạc hội xa tắt dần; A30-0 im lặng trước T133; không phanh xe phóng đại.
- **Trang phục/khóa riêng:** GĐ3 áo dài phu nhân ôm eo sang tông đỏ rượu/tối tiếp khách (SC-25–32, không mặc lại áo cưới gấm), gợi cảm tinh tế trưởng thành.

## SC-31 — Dấu hiệu bị phát hiện (T135–T138)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Tai tiếng rỉ ra từng giọt thế nào trước khi lá thư tới tay Kim?
  2. Nhân vật muốn gì / giấu gì: Kim muốn giữ mặt/làm ăn nên canh thư; Huyền giấu hẹn; người hầu sợ bị kẹt giữa
  3. Khán giả biết/cảm trước → sau: Trước: Kim chỉ gợn sóng từ lời cười quán cà phê, về muộn, mùi nước hoa lạ; sau: thư bị trình và gấp tư trong túi
  4. Điểm chuyển cảm xúc: T135.1–T135.2 là flashback nghi ngờ, rồi tay Kim nhận/xé thư T137
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã kể dấu hiệu — hình không hiện chữ thư, không minh họa mùi bằng ký hiệu
- **Chiến lược hình:** supplement bằng flashback vật chứng rời rạc; withhold nội dung thư và mặt người tình.
- **Establishing slide EST-31 (toàn cảnh):** EST 2s: phòng khách nhà Kim sáng sau tiệc, ly chưa rửa ghế xô lệch, Kim một mình gõ nhịp bàn.
- **Trang/grid:** 2 trang, 6 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG31A` · layout T3** (panel không đều, G1 lớn nhất):
    - G1 [establish · **panel cảm xúc lớn nhất**] Kim ngồi một mình giữa dấu vết tiệc, tay gõ bàn; gia nhân mờ ở cửa chờ lệnh. Reveal cue: T135. Crop provisional từ `PG31A`: `[0, 0, 100, 50]` → `SC31-P1-G1`.
    - G2 [evidence/flashback] Mấy tuần trước: quán cà phê, người ta cười sau lưng khi nhắc tên vợ Kim; Huyền về muộn qua cửa, son đậm, khăn tay thơm nước hoa lạ và Kim ngẩng lên. Reveal cue: T135.1. Crop provisional từ `PG31A`: `[0, 50, 58, 85]` → `SC31-P1-G2`.
    - G3 [turn/flashback] Kim dặn gia nhân canh thư: tay chỉ phong bì trống không chữ, người hầu cúi đầu; ly nước đầy mép bàn gợi giọt tràn. Reveal cue: T135.2. Crop provisional từ `PG31A`: `[58, 50, 100, 85]` → `SC31-P1-G3`.
  - **Trang 2 · master `PG31B` · layout L3** (panel không đều, G1 lớn nhất):
    - G1 [establish · **panel cảm xúc lớn nhất**] Người hầu bước vào cầm phong bì, Kim ngồi quay lưng một phần. Reveal cue: T136. Crop provisional từ `PG31B`: `[0, 0, 56, 85]` → `SC31-P2-G1`.
    - G2 [turn] Cận tay Kim giật phong bì, xé mở, mắt quét dòng chữ không đọc được, mặt đổi màu. Reveal cue: T137. Crop provisional từ `PG31B`: `[56, 0, 100, 40]` → `SC31-P2-G2`.
    - G3 [evidence/hold] Kim đọc lại, gấp thư làm tư bỏ túi áo, đứng dậy đi thẳng, giày nện nền gạch hoa. Reveal cue: T138. Crop provisional từ `PG31B`: `[56, 40, 100, 85]` → `SC31-P2-G3`.
- **Eye path:** Kim gõ bàn → flashback cười/về muộn → lệnh canh thư → phong bì gấp tư.
- **Mute test:** Tắt tiếng vẫn thấy nghi ngờ tích tụ thành cơ chế canh thư rồi bằng chứng tới tay chồng.
- **Blind spots / director review:** Flashback khác nhiệt màu nhẹ nhưng cùng master sạch; thư không chữ; không lộ Tân trong flashback; hai trang vì nghi ngờ và bằng chứng. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: lá thư/lề vở bị gạch. Ra: thư gấp tư trong túi nối đối đầu SC-32.
- **Audio cue liên kết:** A31-EST nhà yên/đồng hồ xa; A31-1 cười quán cà phê rất xa trong T135.1 rồi cắt; A31-2 giấy xé/gấp land T137–T138, không sting.
- **Trang phục/khóa riêng:** GĐ3 áo dài phu nhân ôm eo sang tông đỏ rượu/tối tiếp khách (SC-25–32, không mặc lại áo cưới gấm), gợi cảm tinh tế trưởng thành.

## SC-32 — Kim bắt gặp (T139–T144)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Ai bảo vợ ngồi cạnh khách, cười với khách, rồi cấm cô có cảm xúc?
  2. Nhân vật muốn gì / giấu gì: Kim muốn giữ mặt và trừng phạt; Huyền muốn được công nhận là người; người dẫn ở T142.1 muốn khán giả soi sự bỏ bê cảm xúc
  3. Khán giả biết/cảm trước → sau: Trước: thư bị ném xuống bàn trang điểm; sau: Huyền bị giáng xuống bếp nhưng nói rõ mình là món đồ bị khoe
  4. Điểm chuyển cảm xúc: Câu T142 và khoảng lặng T142.1 giữ trên ghế trống trước phán quyết T143
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại T142.1 đã giảng dài — hình không minh họa mưa ướt literal, không biểu đồ cảm xúc
- **Chiến lược hình:** counterpoint ghế trống SC-27 quay lại giữa hai vợ chồng; supplement T142.1 bằng hold tĩnh, không cắt minh họa.
- **Establishing slide EST-32 (toàn cảnh):** EST 3s: phòng Huyền/bàn trang điểm sáng lạnh, cửa bật mở, ghế trống giữa khung, Huyền chải tóc.
- **Trang/grid:** 2 trang, 7 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG32A` · layout T4** (panel không đều, G1 lớn nhất):
    - G1 [establish · **panel cảm xúc lớn nhất**] Kim ném lá thư xuống bàn trang điểm, Huyền nhìn thư rồi nhìn chồng qua gương. Reveal cue: T139–T140. Crop provisional từ `PG32A`: `[0, 0, 100, 46]` → `SC32-P1-G1`.
    - G2 [turn] Hai người đối diện qua ghế trống, Kim lạnh như hợp đồng. Reveal cue: T141. Crop provisional từ `PG32A`: `[0, 46, 38, 85]` → `SC32-P1-G2`.
    - G3 [hold] Cận Huyền đứng dậy đối mặt, mắt không chớp, điềm tĩnh đọc câu đau nhất. Reveal cue: T142. Crop provisional từ `PG32A`: `[38, 46, 72, 85]` → `SC32-P1-G3`.
    - G4 [withhold/hold] Giữ nguyên hai người và ghế trống, máy đẩy rất chậm; Huyền/Kim đóng băng cảm xúc trong lúc người dẫn nói T142.1, không thêm hình mưa/người thứ ba. Reveal cue: T142.1. Crop provisional từ `PG32A`: `[72, 46, 100, 85]` → `SC32-P1-G4`.
  - **Trang 2 · master `PG32B` · layout L3** (panel không đều, G1 lớn nhất):
    - G1 [evidence · **panel cảm xúc lớn nhất**] Kim quay đi phán xuống bếp, tay chỉ về cửa bếp tối. Reveal cue: T143. Crop provisional từ `PG32B`: `[0, 0, 56, 85]` → `SC32-P2-G1`.
    - G2 [turn/hold] Huyền cười đau hơn khóc, đứng một mình cạnh ghế trống, ánh bếp hắt từ cửa sau. Reveal cue: T144. Crop provisional từ `PG32B`: `[56, 0, 100, 40]` → `SC32-P2-G2`.
    - G3 [hold] Ghế trống và lá thư gấp tư trên bàn trang điểm ở lại, hai người đã tách hai phía. Reveal cue: T144 (giữ cuối). Crop provisional từ `PG32B`: `[56, 40, 100, 85]` → `SC32-P2-G3`.
- **Eye path:** Thư/gương → ghế trống → mặt Huyền → hold T142.1 → cửa bếp → Huyền một mình.
- **Mute test:** Tắt tiếng vẫn thấy chồng dùng ghế đặt vợ cạnh khách, nay ghế trống chia hai người và cô bị đẩy xuống bếp.
- **Blind spots / director review:** T142.1 dài: không cắt vụn, không mưa literal, không phá tường bằng chữ; hai trang vì đối đầu và phán quyết; Kim không bạo lực thể xác. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: thư gấp tư/ghế SC-27. Ra: ánh bếp/chổi tre SC-33.
- **Audio cue liên kết:** A32-0 không nhạc toàn cảnh; A32-1 lặng 1,2s sau T142, room tone mỏng suốt T142.1; chổi tre rất khẽ cuối T144.
- **Trang phục/khóa riêng:** GĐ3 áo dài phu nhân ôm eo sang tông đỏ rượu/tối tiếp khách (SC-25–32, không mặc lại áo cưới gấm), gợi cảm tinh tế trưởng thành.

## SC-33 — Giáng xuống con sen (T145–T146)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Một người bị xóa khỏi bữa tiệc mà vẫn ở trong nhà thì sống ở đâu?
  2. Nhân vật muốn gì / giấu gì: Kim muốn trừng phạt mà không mang tiếng đuổi vợ; Huyền muốn sống sót, giấu tủi
  3. Khán giả biết/cảm trước → sau: Trước: phu nhân tiếp khách; sau: áo nâu cầm chổi, cổng nhà mẹ đẻ cũng đóng
  4. Điểm chuyển cảm xúc: Cánh cửa phòng khách đóng và cổng mẹ đẻ không mở T146
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã giải nghĩa con sen — hình không thẻ chữ, không đùa trên nỗi đau
- **Chiến lược hình:** counterpoint áo lụa cũ treo cạnh chổi; withhold bữa tiệc sau cửa.
- **Establishing slide EST-33 (toàn cảnh):** EST 3s: xó bếp sáng sớm, cửa bếp khép, ánh lạnh khe cửa, Huyền áo nâu cầm chổi mép khung.
- **Trang/grid:** 1 trang, 3 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG33` · layout L3** (panel không đều, G1 lớn nhất):
    - G1 [establish/evidence · **panel cảm xúc lớn nhất**] Huyền quét bếp, tay phồng vì nước lạnh, áo dài lụa cũ treo móc tiền cảnh mờ: hai đời trong một khung. Reveal cue: T145. Crop provisional từ `PG33`: `[0, 0, 56, 85]` → `SC33-P1-G1`.
    - G2 [withhold] Cửa phòng khách đóng, bóng khách đi qua khe sáng mà không mở; nhạc vọng xa. Reveal cue: T146 (đầu). Crop provisional từ `PG33`: `[56, 0, 100, 40]` → `SC33-P1-G2`.
    - G3 [hold] Cổng nhà mẹ đẻ nhìn qua song, đóng kín; Huyền chỉ là bóng nhỏ ngoài cổng trong tưởng tượng bị cắt nửa khung. Reveal cue: T146 (cuối). Crop provisional từ `PG33`: `[56, 40, 100, 85]` → `SC33-P1-G3`.
- **Eye path:** Chổi/áo lụa → cửa đóng → cổng đóng.
- **Mute test:** Tắt tiếng vẫn thấy cô bị giáng xuống bếp và mọi cửa đều khép.
- **Blind spots / director review:** Áo nâu vẫn đẹp/phẩm giá, không lọ lem caricature; tay phồng tiết chế. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: chổi/áo lụa. Ra: tiếng bát canh SC-34.
- **Audio cue liên kết:** A33-EST room tone bếp/chổi tre; A33-1 nhạc khiêu vũ vọng rất xa sau cửa, không dâng buồn.
- **Trang phục/khóa riêng:** GĐ4 áo nâu con sen/đi đường, tóc búi gọn, mệt tăng dần nhưng đẹp/phẩm giá.

## SC-34 — Nhẫn nhục chờ tha thứ (T147–T149)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Chờ tha thứ từ người giận vì mất mặt thì chờ tới bao giờ?
  2. Nhân vật muốn gì / giấu gì: Huyền muốn Kim nguôi và giữ việc cho người hầu; người hầu muốn chăm bà chủ cũ; Kim vắng mặt nhưng quyền lực ở cửa bếp
  3. Khán giả biết/cảm trước → sau: Trước: nhiều tuần quét/rửa/nghe nhạc vọng xuống, mệt mỏi tích tụ; sau: cô hiểu không có tha thứ và nghĩ tới Tân
  4. Điểm chuyển cảm xúc: Bát canh bị từ chối để bảo vệ người hầu, rồi cửa bếp hé sáng T149
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã nói chờ — hình cho thấy mệt bằng nhịp ngày lặp, không sướt mướt
- **Chiến lược hình:** supplement bằng montage ngày lặp và bát canh nguội; counterpoint nhạc phòng khách xa với bếp tối.
- **Establishing slide EST-34 (toàn cảnh):** EST 3s: bếp tối dần, mâm cơm thừa, bát canh bốc hơi đặt riêng, Huyền áo nâu mệt mỏi ngồi thấp.
- **Trang/grid:** 1 trang, 3 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG34` · layout T3** (panel không đều, G1 lớn nhất):
    - G1 [establish · **panel cảm xúc lớn nhất**] Ba vệt sáng ngày khác nhau trong panel lớn: Huyền quét sân, rửa bát, ngồi nghe nhạc vọng; vai trĩu, mắt sâu vì mệt nhưng vẫn đẹp điềm tĩnh. Reveal cue: T147 (đầu). Crop provisional từ `PG34`: `[0, 0, 100, 50]` → `SC34-P1-G1`.
    - G2 [react/turn] Người hầu cúi nâng bát canh nóng; Huyền lắc đầu, tay đẩy nhẹ bát về phía người hầu để bảo vệ em. Reveal cue: T147 (cuối)–T148. Crop provisional từ `PG34`: `[0, 50, 58, 85]` → `SC34-P1-G2`.
    - G3 [evidence/hold] Bát canh nguội dần trên mâm, Huyền quay lưng nhìn cửa bếp hé sáng; quyết định tìm Tân chưa nói thành lời. Reveal cue: T149. Crop provisional từ `PG34`: `[58, 50, 100, 85]` → `SC34-P1-G3`.
- **Eye path:** Ngày lặp/mệt → bát canh được đẩy về → cửa bếp hé sáng.
- **Mute test:** Tắt tiếng vẫn thấy nhiều tuần nhẫn nhục, một lòng tốt bị từ chối vì sợ, rồi lối ra duy nhất hé sáng.
- **Blind spots / director review:** Cảnh 34 cập nhật mệt mỏi: quầng mắt/vai trĩu nhẹ, không bệnh tật, không mất phẩm giá; người hầu không nền. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: bát canh. Ra: cửa bếp hé sáng nối cửa nhà Tân SC-35.
- **Audio cue liên kết:** A34-EST bếp lặng/nước nhỏ giọt; A34-1 bát đặt xuống gần và ấm, nhạc phòng khách xa tắt dần ở T149.
- **Trang phục/khóa riêng:** GĐ4 áo nâu con sen/đi đường, tóc búi gọn, mệt tăng dần nhưng đẹp/phẩm giá.

## SC-35 — Tìm Tân cầu cứu (T150–T152)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Lời hứa của người tình có mở cửa khi vợ bị giáng xuống bếp không?
  2. Nhân vật muốn gì / giấu gì: Huyền muốn được đưa đi, giấu xấu hổ; Tân sau cửa giấu thoái thác
  3. Khán giả biết/cảm trước → sau: Trước: bám víu hy vọng; sau: im lặng sau cửa báo trước từ chối
  4. Điểm chuyển cảm xúc: Gõ ba tiếng rồi lặng không ai đáp T151
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã nhắc lời hứa — hình không flashback lãng mạn
- **Chiến lược hình:** withhold mặt Tân; supplement bằng tay bám tay áo/khe cửa.
- **Establishing slide EST-35 (toàn cảnh):** EST 3s: phố chiều, nhà Tân mặt tiền kín, Huyền áo nâu nhỏ trước cổng, mùi khói bếp còn trên áo.
- **Trang/grid:** 1 trang, 3 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG35` · layout L3** (panel không đều, G1 lớn nhất):
    - G1 [establish · **panel cảm xúc lớn nhất**] Huyền gõ cửa, tay run dừng trên mặt gỗ, đứng chờ. Reveal cue: T150. Crop provisional từ `PG35`: `[0, 0, 56, 85]` → `SC35-P1-G1`.
    - G2 [turn] Cửa hé, Tân vét trắng trong ngưỡng; Huyền bám tay áo hắn, gấp mà giữ phẩm giá. Reveal cue: T151. Crop provisional từ `PG35`: `[56, 0, 100, 40]` → `SC35-P1-G2`.
    - G3 [hold] Cận mắt Huyền hạ xuống, nhắc lời hứa như đưa bằng chứng; Tân ngoài trọng tâm. Reveal cue: T152. Crop provisional từ `PG35`: `[56, 40, 100, 85]` → `SC35-P1-G3`.
- **Eye path:** Nhà kín/Huyền nhỏ → khe cửa/tay bám → mắt hạ.
- **Mute test:** Tắt tiếng vẫn thấy cô cầu cứu và cánh cửa chỉ hé đủ để từ chối.
- **Blind spots / director review:** Không làm Huyền van xin lố; áo nâu mệt nhưng đẹp; Tân không anh hùng. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: cửa nhà Tân. Ra: im lặng cắt sang phòng khách Tân SC-36.
- **Audio cue liên kết:** A35-EST phố xa; A35-1 gõ cửa land sau T150, lặng 0,7s không đáp; không nhạc.
- **Trang phục/khóa riêng:** GĐ4 áo nâu con sen/đi đường, tóc búi gọn, mệt tăng dần nhưng đẹp/phẩm giá.

## SC-36 — Tân thoái thác (T153–T156)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Danh dự của Tân đi đâu lúc thề?
  2. Nhân vật muốn gì / giấu gì: Tân muốn thoát trách nhiệm và đi Pháp; Huyền muốn một câu trả lời thẳng
  3. Khán giả biết/cảm trước → sau: Trước: cầu cứu; sau: biết hắn có dăm bảy cô và sắp trả giá bằng tiền
  4. Điểm chuyển cảm xúc: Huyền hỏi phẳng T154, tay Tân mở ngăn kéo lấy hộp nhẫn T156
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã nói Pháp/danh dự — hình không vali minh họa quá tay, chỉ hậu cảnh
- **Chiến lược hình:** counterpoint Huyền đứng thẳng với Tân lùi/tránh mắt.
- **Establishing slide EST-36 (toàn cảnh):** EST 3s: phòng khách nhà Tân, vali/áo khoác sẵn cho chuyến Pháp ở hậu cảnh, hai người hai đầu bàn.
- **Trang/grid:** 1 trang, 3 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG36` · layout L3** (panel không đều, G1 lớn nhất):
    - G1 [establish · **panel cảm xúc lớn nhất**] Tân gỡ tay Huyền, lùi một bước, tay chạm vali, tránh mắt. Reveal cue: T153. Crop provisional từ `PG36`: `[0, 0, 56, 85]` → `SC36-P1-G1`.
    - G2 [turn] Cận Huyền hỏi phẳng rõ chữ, mắt sắc, không khóc. Reveal cue: T154. Crop provisional từ `PG36`: `[56, 0, 100, 40]` → `SC36-P1-G2`.
    - G3 [react/evidence] Tân nhún vai cười nhẹ, tay mở ngăn kéo lấy hộp nhẫn hé mở. Reveal cue: T155–T156. Crop provisional từ `PG36`: `[56, 40, 100, 85]` → `SC36-P1-G3`.
- **Eye path:** Hai đầu bàn/vali → mặt Huyền → ngăn kéo/hộp nhẫn.
- **Mute test:** Tắt tiếng vẫn thấy người tình lùi, cô hỏi thẳng, hắn chuẩn bị trả tiền.
- **Blind spots / director review:** Không biến Tân thành hề; hộp nhẫn chưa mở để dành SC-37. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: hộp nhẫn hé. Ra: nhẫn trên bàn SC-37.
- **Audio cue liên kết:** A36-EST đồng hồ/room tone lạnh; A36-1 ngăn kéo land T156; không nhạc.
- **Trang phục/khóa riêng:** GĐ4 áo nâu con sen/đi đường, tóc búi gọn, mệt tăng dần nhưng đẹp/phẩm giá.

## SC-37 — Hai nhẫn kim cương (T157–T158)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Hai nhẫn là quà, tiền bồi thường, hay giá của một người?
  2. Nhân vật muốn gì / giấu gì: Tân muốn thanh toán xong chuyện; Huyền muốn giữ phẩm giá, giấu đau
  3. Khán giả biết/cảm trước → sau: Trước: nhẫn lóe sáng; sau: nhẫn bị đẩy trả, tay không run
  4. Điểm chuyển cảm xúc: Tay Huyền đẩy nhẫn ngược lại T158
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã gọi thanh toán bữa ăn — hình không bàn ăn/minh họa ẩn dụ
- **Chiến lược hình:** withhold mặt người, vật chứng gánh cảnh; supplement bằng khoảng trống mặt bàn.
- **Establishing slide EST-37 (toàn cảnh):** EST 2s: mặt bàn gỗ tối, khoảng trống giữa hai phía, một vệt sáng, lặng trước câu.
- **Trang/grid:** 1 trang, 2 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG37` · layout L2** (panel không đều, G1 lớn nhất):
    - G1 [evidence · **panel cảm xúc lớn nhất**] Tay Tân đặt hai nhẫn kim cương và tờ giấy không chữ xuống bàn, nhẹ như thanh toán. Reveal cue: T157. Crop provisional từ `PG37`: `[0, 0, 62, 85]` → `SC37-P1-G1`.
    - G2 [turn/hold] Tay Huyền đẩy thẳng hai nhẫn về phía Tân, nhẫn dừng ở mép hắn; mặt cô chỉ một phần rìa khung, mắt khô. Reveal cue: T158. Crop provisional từ `PG37`: `[62, 0, 100, 85]` → `SC37-P1-G2`.
- **Eye path:** Nhẫn đặt xuống → nhẫn trượt trả.
- **Mute test:** Tắt tiếng vẫn hiểu một vụ trả giá bị từ chối.
- **Blind spots / director review:** Nhẫn không thành quảng cáo trang sức; giấy không chữ; tay đúng giải phẫu. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: hai nhẫn. Ra: ánh kim cương tắt, mưa đêm SC-38.
- **Audio cue liên kết:** A37-1 nhẫn chạm gỗ khẽ hai lần: đặt xuống và trượt về; A37-0 không nhạc.
- **Trang phục/khóa riêng:** GĐ4 áo nâu con sen/đi đường, tóc búi gọn, mệt tăng dần nhưng đẹp/phẩm giá.

## SC-38 — Từ chối và bỏ về (T159–T161)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Không nhận tiền bố thí rồi đi đâu trong mưa?
  2. Nhân vật muốn gì / giấu gì: Huyền muốn kiêu hãnh; Tân muốn yên thân; Kim ở nhà tưởng mình khôn
  3. Khán giả biết/cảm trước → sau: Trước: từ chối nhẫn; sau: lê về đúng nhà nhốt mình dưới bếp
  4. Điểm chuyển cảm xúc: Ngưỡng cửa sáng/tối và cổng nhà Kim chỉ còn cửa bếp sáng yếu
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại người dẫn đùa red flag/đi Pháp — hình giữ kiêu hãnh, không gag mưa
- **Chiến lược hình:** counterpoint lời từ chối thẳng với phố mưa trống.
- **Establishing slide EST-38 (toàn cảnh):** EST 3s: cửa nhà Tân mở ra phố mưa đêm, Huyền đứng ngưỡng sáng/tối áo nâu.
- **Trang/grid:** 1 trang, 3 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG38` · layout L3** (panel không đều, G1 lớn nhất):
    - G1 [turn · **panel cảm xúc lớn nhất**] Huyền đối diện Tân trong ngưỡng cửa, điềm tĩnh không lên giọng. Reveal cue: T159. Crop provisional từ `PG38`: `[0, 0, 56, 85]` → `SC38-P1-G1`.
    - G2 [react] Phố mưa, Huyền đi thẳng áo ướt sũng, túi nhẹ mấy hào không đếm hình. Reveal cue: T160. Crop provisional từ `PG38`: `[56, 0, 100, 40]` → `SC38-P1-G2`.
    - G3 [hold] Cổng nhà Kim từ xa, cửa bếp là lối duy nhất sáng yếu. Reveal cue: T161. Crop provisional từ `PG38`: `[56, 40, 100, 85]` → `SC38-P1-G3`.
- **Eye path:** Ngưỡng cửa → phố mưa → cổng bếp.
- **Mute test:** Tắt tiếng vẫn thấy kiêu hãnh không mua được nơi trú.
- **Blind spots / director review:** Mưa không gợi thân thể qua áo ướt; không lãng mạn hóa khổ. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: áo ướt/cửa bếp. Ra: xó bếp tối hơn SC-39.
- **Audio cue liên kết:** A38-EST mưa như không gian ở EST, không dâng theo câu buồn; A38-1 mưa hạ ở T161.
- **Trang phục/khóa riêng:** GĐ4 áo nâu con sen/đi đường, tóc búi gọn, mệt tăng dần nhưng đẹp/phẩm giá.

## SC-39 — Xó bếp dài ngày (T162–T163)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Đi tìm Tân để níu hắn hay để tự khép cánh cửa?
  2. Nhân vật muốn gì / giấu gì: Huyền muốn tự tay kết thúc lời hứa, giấu mệt/gầy; Tân đã chạy vào Sài Gòn
  3. Khán giả biết/cảm trước → sau: Trước: về bằng cửa bếp; sau: quyết đi không phải để níu
  4. Điểm chuyển cảm xúc: Mặt trong gương mờ và câu thề với bóng mình T163
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã nói gương/mắt sâu — hình không biến cô thành tiều tụy mất đẹp
- **Chiến lược hình:** supplement bằng gương mờ và vệt sáng ngày trôi trên tường bếp.
- **Establishing slide EST-39 (toàn cảnh):** EST 3s: xó bếp quen thuộc tối hơn SC-33, cửa trước khóa, lối cửa bếp, bếp lửa tàn.
- **Trang/grid:** 1 trang, 2 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG39` · layout L2** (panel không đều, G1 lớn nhất):
    - G1 [establish · **panel cảm xúc lớn nhất**] Huyền vào bằng cửa bếp áo ướt, ngồi co ro; vệt sáng đổi trên tường gợi ngày trôi, không lịch chữ. Reveal cue: T162. Crop provisional từ `PG39`: `[0, 0, 62, 85]` → `SC39-P1-G1`.
    - G2 [turn/hold] Gương mờ: mặt vẫn đẹp, gầy và buồn hơn, mắt sâu; cô nói với bóng mình, lưng thẳng dần. Reveal cue: T163. Crop provisional từ `PG39`: `[62, 0, 100, 85]` → `SC39-P1-G2`.
- **Eye path:** Cửa bếp/bóng dài → gương mờ/mặt quyết tâm.
- **Mute test:** Tắt tiếng vẫn thấy cô từ co ro chuyển sang quyết đi.
- **Blind spots / director review:** Gương mờ không ma mị; mệt/gầy tiết chế, phẩm giá giữ nguyên. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: gương mờ. Ra: hộp gỗ hồi môn SC-40.
- **Audio cue liên kết:** A39-EST nước nhỏ giọt; A39-0 nhỏ giọt dừng cuối T163; không nhạc.
- **Trang phục/khóa riêng:** GĐ4 áo nâu con sen/đi đường, tóc búi gọn, mệt tăng dần nhưng đẹp/phẩm giá.

## SC-40 — Bán nữ trang (T164–T166)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Đồ hồi môn cuối cùng đổi được tự do hay một vé đi tìm người đã bỏ mình?
  2. Nhân vật muốn gì / giấu gì: Huyền muốn tiền vé và tự khép chuyện; người cân chỉ làm việc
  3. Khán giả biết/cảm trước → sau: Trước: vòng/kiềng nặng trĩu; sau: tiền vừa đủ vé Sài Gòn
  4. Điểm chuyển cảm xúc: Đặt gói khăn lên quầy và nói bán cả T165
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã giải nghĩa kiềng/hồi môn — hình không thẻ chữ/số tiền
- **Chiến lược hình:** supplement bằng cân tiểu ly: nữ trang một phía, tiền/vé phía kia.
- **Establishing slide EST-40 (toàn cảnh):** EST 3s: tiệm vàng, quầy gỗ, cân tiểu ly, ánh ấm lạnh lùng, Huyền áo nâu.
- **Trang/grid:** 1 trang, 3 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG40` · layout L3** (panel không đều, G1 lớn nhất):
    - G1 [evidence · **panel cảm xúc lớn nhất**] Hộp gỗ mở: đôi vòng và kiềng trên khăn, tay Huyền cầm nặng rồi gói lại. Reveal cue: T164. Crop provisional từ `PG40`: `[0, 0, 56, 85]` → `SC40-P1-G1`.
    - G2 [turn] Huyền đặt gói khăn lên quầy, nói ngắn thực tế, mắt thẳng người cân. Reveal cue: T165. Crop provisional từ `PG40`: `[56, 0, 100, 40]` → `SC40-P1-G2`.
    - G3 [hold] Xấp tiền và vé tàu không chữ trên quầy, kiềng đã nằm phía bên kia cân; cô đếm tiền hai lần cất ngực áo. Reveal cue: T166. Crop provisional từ `PG40`: `[56, 40, 100, 85]` → `SC40-P1-G3`.
- **Eye path:** Hộp hồi môn → quầy cân → tiền/vé.
- **Mute test:** Tắt tiếng vẫn thấy quá khứ hôn nhân bị bán lấy đường đi.
- **Blind spots / director review:** Tiền/vé không số chữ; không biến tiệm vàng thành kho báu. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: kiềng/vé tàu. Ra: ga Sài Gòn SC-41.
- **Audio cue liên kết:** A40-EST tiếng cân/phố ngoài cửa; A40-1 cân leng keng land T165; không nhạc quyết liệt.
- **Trang phục/khóa riêng:** GĐ4 áo nâu con sen/đi đường, tóc búi gọn, mệt tăng dần nhưng đẹp/phẩm giá.

## SC-41 — Đường tìm người (T167–T170)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Ngàn dặm gần khi còn muốn, một tấm rèm xa khi lòng đã nguội — ai kéo rèm?
  2. Nhân vật muốn gì / giấu gì: Huyền muốn gặp Tân để khép chuyện; Tân muốn trốn; người hầu giữ lệnh
  3. Khán giả biết/cảm trước → sau: Trước: hành trình cạn tiền; sau: bàn tay kéo rèm thành bức tường
  4. Điểm chuyển cảm xúc: Rèm gác hai bị kéo sập T170
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã tả nắng/phố/nhà trọ — hình không montage du lịch
- **Chiến lược hình:** withhold mặt Tân, chỉ bàn tay kéo rèm; supplement bằng túi tiền nhẹ dần.
- **Establishing slide EST-41 (toàn cảnh):** EST 3s: ga/phố Sài Gòn nắng gắt, Huyền nhỏ giữa đám đông, hành lý gọn áo nâu bạc màu.
- **Trang/grid:** 1 trang, 3 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG41` · layout L3** (panel không đều, G1 lớn nhất):
    - G1 [establish · **panel cảm xúc lớn nhất**] Dãy nhà trọ/ga, Huyền hỏi đường qua ba vệt sáng ngày, túi tiền nhẹ dần, giày mòn gót mà dáng vẫn thanh. Reveal cue: T167. Crop provisional từ `PG41`: `[0, 0, 56, 85]` → `SC41-P1-G1`.
    - G2 [turn] Trước cửa sơn xanh nhà Tân ở tạm, Huyền nhắn người hầu, giữ phẩm giá; người hầu hé cửa tránh mắt. Reveal cue: T168–T169. Crop provisional từ `PG41`: `[56, 0, 100, 40]` → `SC41-P1-G2`.
    - G3 [evidence/hold] Ngẩng lên khung cửa sổ gác hai: bàn tay vội kéo sập rèm, Huyền nhỏ dưới phố. Reveal cue: T170. Crop provisional từ `PG41`: `[56, 40, 100, 85]` → `SC41-P1-G3`.
- **Eye path:** Đám đông/hỏi đường → cửa sơn xanh → rèm gác hai kéo sập.
- **Mute test:** Tắt tiếng vẫn thấy hành trình dài kết thúc bằng một tấm rèm.
- **Blind spots / director review:** Không lộ mặt Tân; rèm không chữ/biển hiệu; Huyền mệt nhưng đẹp. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: rèm kéo. Ra: phố đêm không lối SC-42.
- **Audio cue liên kết:** A41-EST ga/phố Sài Gòn xa rút dần; A41-1 rèm vải kéo land T170; không nhạc hành trình.
- **Trang phục/khóa riêng:** GĐ4 áo nâu con sen/đi đường, tóc búi gọn, mệt tăng dần nhưng đẹp/phẩm giá.

## SC-42 — Chặng 4 — Trụy lạc (T171–T172)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Khi tiền cạn, nhà đoạn tuyệt, phố lạ còn cửa nào mở?
  2. Nhân vật muốn gì / giấu gì: Huyền muốn trú chân, giấu đói/mệt; bà chủ nhà trọ tính toán giá của cô
  3. Khán giả biết/cảm trước → sau: Trước: lang thang Sài Gòn; sau: một ngưỡng cửa ấm xuất hiện như cứu giúp có giá
  4. Điểm chuyển cảm xúc: Bóng bà chủ ở cửa sáng ấm cuối T172
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã nói hoa rơi vũng nước — hình không minh họa ẩn dụ, không thẻ chặng chữ
- **Chiến lược hình:** withhold mặt bà chủ; supplement bằng túi vải rỗng và phố rộng nuốt người. [NO-HUMOR].
- **Establishing slide EST-42 (toàn cảnh):** EST 4s: phố đêm Sài Gòn rộng đèn vàng mặt đường ướt, Huyền áo nâu mép khung ôm túi rỗng.
- **Trang/grid:** 1 trang, 2 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG42` · layout L2** (panel không đều, G1 lớn nhất):
    - G1 [establish/hold · **panel cảm xúc lớn nhất**] Huyền đứng giữa phố lạ, xe kéo xa dần, không người thân; đẹp mà lạc lõng, mệt và đói nhưng phẩm giá giữ nguyên. Reveal cue: T171. Crop provisional từ `PG42`: `[0, 0, 62, 85]` → `SC42-P1-G1`.
    - G2 [withhold] Bóng người đàn bà chủ nhà trọ ở ngưỡng cửa sáng ấm phía xa, mặt chưa rõ, tay mở cửa. Reveal cue: T172. Crop provisional từ `PG42`: `[62, 0, 100, 85]` → `SC42-P1-G2`.
- **Eye path:** Phố rộng/Huyền nhỏ → cửa ấm xa.
- **Mute test:** Tắt tiếng vẫn thấy không còn đường lui và một cửa lạ mở ra.
- **Blind spots / director review:** Vùng không đùa: không nhạc, không gợi dục, không thẻ chữ; mệt không thành thảm hại. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: túi vải rỗng. Ra: bàn cơm nóng SC-43.
- **Audio cue liên kết:** A42-EST phố đêm thưa; A42-0 lặng trước T171, không nhạc; xe kéo xa dần.
- **Trang phục/khóa riêng:** GĐ4 áo nâu con sen/đi đường, tóc búi gọn, mệt tăng dần nhưng đẹp/phẩm giá.

## SC-43 — Không còn đường lui (T173–T178)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Cơm nóng của bà chủ là cứu giúp hay mồi của sổ nợ?
  2. Nhân vật muốn gì / giấu gì: Bà chủ muốn khóa người bằng nợ; Huyền muốn ăn/trú, giấu sợ giá phải trả
  3. Khán giả biết/cảm trước → sau: Trước: được đón như khách; sau: sổ nợ và áo/son đặt trước mặt, lựa chọn bị ép
  4. Điểm chuyển cảm xúc: Cùng bàn ăn ba hôm sau, bát cơm thay bằng sổ nợ T175
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã nói bán nụ cười/biển hiệu — hình không biển hiệu chữ, không khách/thân thể
- **Chiến lược hình:** counterpoint bàn cơm ấm với sổ nợ lạnh; withhold quyết định của Huyền tới SC-44.
- **Establishing slide EST-43 (toàn cảnh):** EST 3s: nhà trọ, bàn ăn nóng canh bốc khói, bà chủ đón vào quạt giấy, Huyền áo nâu dè dặt.
- **Trang/grid:** 2 trang, 5 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG43A` · layout L3** (panel không đều, G1 lớn nhất):
    - G1 [establish · **panel cảm xúc lớn nhất**] Bà chủ dọn cơm tận tay, Huyền ăn dè dặt, ánh ấm ru cả khán giả. Reveal cue: T173–T174. Crop provisional từ `PG43A`: `[0, 0, 56, 85]` → `SC43-P1-G1`.
    - G2 [turn] Cùng bàn ba hôm sau: sổ nợ thay bát cơm, ánh lạnh hơn, tay Huyền lạnh trên sổ. Reveal cue: T175. Crop provisional từ `PG43A`: `[56, 0, 100, 40]` → `SC43-P1-G2`.
    - G3 [evidence] Bà chủ khép sổ, quạt dừng, nói đều; Huyền nhìn con số không đọc được. Reveal cue: T176–T177. Crop provisional từ `PG43A`: `[56, 40, 100, 85]` → `SC43-P1-G3`.
  - **Trang 2 · master `PG43B` · layout L2** (panel không đều, G1 lớn nhất):
    - G1 [hold · **panel cảm xúc lớn nhất**] Bộ áo dài mới thơm vải và hộp phấn son đặt trước mặt Huyền, bà chủ ngồi chờ không giục. Reveal cue: T178 (đầu). Crop provisional từ `PG43B`: `[0, 0, 62, 85]` → `SC43-P2-G1`.
    - G2 [withhold/hold] Cận Huyền nhìn bộ áo rất lâu, mưa ngoài mái tôn, đèn trong sáng; chưa chạm áo. Reveal cue: T178 (cuối). Crop provisional từ `PG43B`: `[62, 0, 100, 85]` → `SC43-P2-G2`.
- **Eye path:** Cơm nóng → sổ nợ → bà chủ đanh lại → áo/son chờ → mắt Huyền.
- **Mute test:** Tắt tiếng vẫn thấy lòng tốt biến thành nợ và một bộ áo chờ cô bước vào.
- **Blind spots / director review:** Hai trang vì hai chuyển: cứu giúp thành nợ, nợ thành lựa chọn bị ép; sổ không chữ/số; không gợi dục. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: sổ nợ/áo mới. Ra: ngòi bút ghi sổ SC-44.
- **Audio cue liên kết:** A43-EST quạt giấy/bát đũa ấm; A43-1 quạt dừng ở T178; mưa mái tôn chỉ nền xa, không nhạc.
- **Trang phục/khóa riêng:** GĐ4 áo nâu; áo dài mới/son chỉ đặt trước mặt, chưa mặc.

## SC-44 — Vào làng chơi (T179–T183)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Ở đây biết rõ giá của mình có đỡ giả dối hơn ngoài kia không?
  2. Nhân vật muốn gì / giấu gì: Huyền muốn giữ tên thật/phẩm giá và nói rõ các lần bị định giá; bà chủ muốn ghi sổ, trả lời thay mẹ về giá của đàn bà
  3. Khán giả biết/cảm trước → sau: Trước: áo mới chờ, Huyền mệt mỏi sau nhiều lần bị dùng; sau: tên khác được ghi, cô bước vào làng chơi tỉnh táo
  4. Điểm chuyển cảm xúc: T180.1: bà chủ nói mẹ không dám trả lời, echo bàn khâu mẹ; rồi Huyền quyết ghi sổ nhưng không ghi tên thật T181
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã liệt kê cha/chồng/người tình/bà chủ — hình không flashback minh họa từng người, chỉ echo mẹ và sổ
- **Chiến lược hình:** counterpoint sổ nợ rõ giá với lễ giáo giả vờ; supplement T180.1 bằng echo mẹ khâu áo, không lặp SC-05 nguyên xi.
- **Establishing slide EST-44 (toàn cảnh):** EST 3s: phòng trong nhà trọ/đèn đỏ kín đáo, bàn sổ, cửa khép, không khách, Huyền áo dài tối mới nhưng mệt mỏi, vai trĩu.
- **Trang/grid:** 2 trang, 6 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG44A` · layout T3** (panel không đều, G1 lớn nhất):
    - G1 [turn · **panel cảm xúc lớn nhất**] Huyền liệt kê đều, mắt thẳng bà chủ, mỗi mệnh đề một nhịp; mệt nhưng tỉnh, không khóc. Reveal cue: T179. Crop provisional từ `PG44A`: `[0, 0, 100, 50]` → `SC44-P1-G1`.
    - G2 [react] Bà chủ phẳng mở sổ nợ, quạt khẽ; Huyền nghe câu biết rõ giá. Reveal cue: T180. Crop provisional từ `PG44A`: `[0, 50, 58, 85]` → `SC44-P1-G2`.
    - G3 [counterpoint/evidence] Echo ngắn: mẹ áo đen bên bàn khâu cúi mặt trong vệt sáng mờ phía sau bà chủ, kim dừng; bà chủ tiền cảnh nói thay, sổ nợ giữa hai lớp hình. Reveal cue: T180.1. Crop provisional từ `PG44A`: `[58, 50, 100, 85]` → `SC44-P1-G3`.
  - **Trang 2 · master `PG44B` · layout L3** (panel không đều, G1 lớn nhất):
    - G1 [turn · **panel cảm xúc lớn nhất**] Huyền im lặng rồi nói rõ: ghi sổ nhưng không ghi tên thật; tay giữ mép sổ. Reveal cue: T181. Crop provisional từ `PG44B`: `[0, 0, 56, 85]` → `SC44-P2-G1`.
    - G2 [evidence] Cận ngòi bút chấm mực viết tên khác không đọc được, mực loang trên giấy trắng. Reveal cue: T182. Crop provisional từ `PG44B`: `[56, 0, 100, 40]` → `SC44-P2-G2`.
    - G3 [hold] Huyền ngồi thẳng mệt mỏi bên sổ đã khép, đèn đỏ dịu, không khách; giá rõ mà đau. Reveal cue: T183. Crop provisional từ `PG44B`: `[56, 40, 100, 85]` → `SC44-P2-G3`.
- **Eye path:** Huyền liệt kê → sổ bà chủ → echo mẹ khâu → quyết định tên thật → ngòi bút → sổ khép.
- **Mute test:** Tắt tiếng vẫn thấy cô bị định giá nhiều lần, mẹ im lặng được bà chủ nói thay, và một tên khác bị ghi.
- **Blind spots / director review:** Cảnh 44 cập nhật mệt mỏi + T180.1; echo mẹ không thành ma, không chữ trong sổ, không gợi dục/khách; hai trang vì định giá và ghi tên. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: sổ nợ/ngòi bút. Ra: nét bút nối trang vở SC-45.
- **Audio cue liên kết:** A44-EST room tone/ngòi bút; A44-1 tiếng kim/kéo rất xa chỉ echo ở T180.1 rồi cắt; A44-2 ngòi bút land T182; không nhạc.
- **Trang phục/khóa riêng:** GĐ5 áo dài đèn đỏ ôm eo làng chơi, phấn son tăng dần SC-47, mệt rõ SC-49, luôn đẹp/phẩm giá.

## SC-45 — Đêm đầu tiên (T184)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Không soi gương là trốn tránh hay giữ lại một phần mình?
  2. Nhân vật muốn gì / giấu gì: Huyền muốn ghi một dòng thật, giấu đau; thế giới khách ngoài phòng muốn tiếng cười
  3. Khán giả biết/cảm trước → sau: Trước: tên khác trong sổ; sau: một dòng trong vở và gương bị phủ
  4. Điểm chuyển cảm xúc: Ngòi bút dừng sau dòng viết, lặng 1,6s
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại chỉ một câu dài — hình không minh họa khách/thân thể/đêm đầu literal
- **Chiến lược hình:** withhold gương và khách; supplement bằng trang sau cuốn vở. [NO-HUMOR].
- **Establishing slide EST-45 (toàn cảnh):** EST 4s: phòng nhỏ đèn đỏ dịu, cửa đóng, bàn viết, gương phủ khăn hậu cảnh, Huyền áo đèn đỏ ôm eo.
- **Trang/grid:** 1 trang, 2 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG45` · layout L2** (panel không đều, G1 lớn nhất):
    - G1 [establish/hold · **panel cảm xúc lớn nhất**] Huyền ngồi viết trang sau vở học trò, lưng thẳng mắt khô, không nhìn gương phủ khăn; son/áo chỉnh tề nhưng mệt, phẩm giá giữ nguyên. Reveal cue: T184 (đầu). Crop provisional từ `PG45`: `[0, 0, 62, 85]` → `SC45-P1-G1`.
    - G2 [evidence/hold] Cận tay dừng trên dòng viết không đọc được, khăn phủ gương mờ phía sau; giữ nguyên khung lặng cuối. Reveal cue: T184 (cuối). Crop provisional từ `PG45`: `[62, 0, 100, 85]` → `SC45-P1-G2`.
- **Eye path:** Phòng/gương phủ → tay viết dừng.
- **Mute test:** Tắt tiếng vẫn hiểu cô từ chối nhìn mình và chỉ giữ được một dòng thật.
- **Blind spots / director review:** Vùng không đùa: không nhạc/gợi dục/khách; chữ vở không đọc; đèn đỏ dịu không neon rẻ. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: trang vở/gương phủ. Ra: tiếng chén khách xâm nhập SC-46.
- **Audio cue liên kết:** A45-0 không nhạc; A45-1 ngòi bút dừng, lặng 1,6s bắt buộc; nhạc/ly ngoài phòng chỉ rất xa rồi rút.
- **Trang phục/khóa riêng:** GĐ5 áo dài đèn đỏ ôm eo làng chơi, phấn son tăng dần SC-47, mệt rõ SC-49, luôn đẹp/phẩm giá.

## SC-46 — Khách đủ hạng (T185–T189)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Ai làm nhục phong hóa: người đàn bà bị khóa nợ hay khách giảng luân lý rồi ngồi tới khuya?
  2. Nhân vật muốn gì / giấu gì: Khách muốn đạo mạo và được phục vụ; Huyền bị biến thành bóng phục vụ
  3. Khán giả biết/cảm trước → sau: Trước: khách đủ hạng; sau: họ tránh mắt nhau, đạo đức giả lộ rõ
  4. Điểm chuyển cảm xúc: Ông khách chê phong hóa rồi xin thêm ấm trà và ngồi lại
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã châm biếm — hình phán xét khách, không phô bày Huyền
- **Chiến lược hình:** counterpoint khách tiền cảnh bàn trà, Huyền chỉ bóng xa/mờ hoặc vắng mặt.
- **Establishing slide EST-46 (toàn cảnh):** EST 3s: bàn trà nhà đèn đỏ, khách nam đạo mạo, ấm trà, đồng hồ khuya không số rõ.
- **Trang/grid:** 1 trang, 3 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG46` · layout L3** (panel không đều, G1 lớn nhất):
    - G1 [establish · **panel cảm xúc lớn nhất**] Dãy khách đủ hạng quanh bàn, Huyền chỉ là bóng phục vụ xa mờ. Reveal cue: T185. Crop provisional từ `PG46`: `[0, 0, 56, 85]` → `SC46-P1-G1`.
    - G2 [turn] Một ông khách nâng ly giảng phong hóa, rồi liếc sang hạ giọng xin trà. Reveal cue: T186–T187. Crop provisional từ `PG46`: `[56, 0, 100, 40]` → `SC46-P1-G2`.
    - G3 [hold] Khách ngồi lại tới khuya, ra về tránh mắt nhau; Huyền không ở trung tâm khung. Reveal cue: T188–T189. Crop provisional từ `PG46`: `[56, 40, 100, 85]` → `SC46-P1-G3`.
- **Eye path:** Dãy khách → ông đạo mạo/ấm trà → khách tránh mắt.
- **Mute test:** Tắt tiếng vẫn thấy đạo đức giả của khách mà không cần phô bày Huyền.
- **Blind spots / director review:** Châm biếm chỉ nhắm khách; không gợi dục, không cười trên Huyền; đồng hồ không số. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: ấm trà. Ra: nụ cười gương SC-47.
- **Audio cue liên kết:** A46-EST chén/cười khàn xa; A46-1 cười tắt ở T189 “Tiện thật” phẳng; không nhạc hài.
- **Trang phục/khóa riêng:** GĐ5 áo dài đèn đỏ ôm eo làng chơi, phấn son tăng dần SC-47, mệt rõ SC-49, luôn đẹp/phẩm giá.

## SC-47 — Sành sỏi dần (T190–T192)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Nụ cười nghề khớp mặt thật tới mức nào thì người ta mất mình?
  2. Nhân vật muốn gì / giấu gì: Bà chủ muốn Huyền cười bằng mắt; Huyền muốn sống sót, giấu mặt thật
  3. Khán giả biết/cảm trước → sau: Trước: gương bị phủ; sau: buộc nhìn gương, nợ sang tay về Hà Nội
  4. Điểm chuyển cảm xúc: Mắt không cười trong gương T191
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã nói sang tay Hà Nội — hình không bản đồ/chữ ga
- **Chiến lược hình:** counterpoint SC-45 phủ gương: lần này gương sáng và cô buộc phải nhìn.
- **Establishing slide EST-47 (toàn cảnh):** EST 3s: bàn trang điểm gương sáng, phấn son, bà chủ đứng sau Huyền áo đèn đỏ ôm eo.
- **Trang/grid:** 1 trang, 3 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG47` · layout L3** (panel không đều, G1 lớn nhất):
    - G1 [turn · **panel cảm xúc lớn nhất**] Bà chủ chỉnh cổ áo vừa đủ, tay nâng cằm Huyền về phía gương, ra lệnh ngắn. Reveal cue: T190. Crop provisional từ `PG47`: `[0, 0, 56, 85]` → `SC47-P1-G1`.
    - G2 [react] Huyền cười trong gương môi đỏ cong, mắt không cười, lễ phép máy móc; panel lớn nhất. Reveal cue: T191. Crop provisional từ `PG47`: `[56, 0, 100, 40]` → `SC47-P1-G2`.
    - G3 [evidence/transition] Sổ nợ trao tay ngoài khung, cửa sổ/ga mờ phía sau; Huyền áo đèn đỏ ôm eo mệt mỏi quay về Hà Nội. Reveal cue: T192. Crop provisional từ `PG47`: `[56, 40, 100, 85]` → `SC47-P1-G3`.
- **Eye path:** Bà chủ/gương → nụ cười mắt không cười → sổ nợ/ga mờ.
- **Mute test:** Tắt tiếng vẫn thấy mặt nạ nghề khớp và cô bị chuyển về thành phố cũ.
- **Blind spots / director review:** Gợi cảm tinh tế: cổ áo/son/gương, không hở hang; mệt tăng dần. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: gương/nụ cười. Ra: ba đồng tiền SC-48.
- **Audio cue liên kết:** A47-EST nắp hộp phấn; A47-1 hộp phấn đóng, nền ga ngắn cuối T192; không nhạc buồn.
- **Trang phục/khóa riêng:** GĐ5 áo dài đèn đỏ ôm eo làng chơi, phấn son tăng dần SC-47, mệt rõ SC-49, luôn đẹp/phẩm giá.

## SC-48 — Tiền và tủi nhục (T193–T194)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Đếm tiền trả nợ còn lại ba đồng, tự do ở đâu?
  2. Nhân vật muốn gì / giấu gì: Huyền muốn trả hết; bà chủ muốn vòng nợ không dừng
  3. Khán giả biết/cảm trước → sau: Trước: tiền trong tay; sau: dòng nợ mới biên thêm, ba đồng nhỏ dần
  4. Điểm chuyển cảm xúc: Ngòi bút bà chủ biên dòng mới T194
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã đếm khoản — hình không số tiền/chữ sổ
- **Chiến lược hình:** supplement bằng ba đồng xếp thẳng và sổ nợ lớn dần trong khung.
- **Establishing slide EST-48 (toàn cảnh):** EST 3s: phòng nhỏ Hà Nội, bàn, sổ nợ, ba đồng xếp hàng, Huyền áo đèn đỏ ôm eo phấn son còn nguyên.
- **Trang/grid:** 1 trang, 2 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG48` · layout L2** (panel không đều, G1 lớn nhất):
    - G1 [evidence · **panel cảm xúc lớn nhất**] Tay Huyền đếm tiền trả từng khoản, còn ba đồng xếp thẳng; mặt rìa khung mắt khô mệt. Reveal cue: T193. Crop provisional từ `PG48`: `[0, 0, 62, 85]` → `SC48-P1-G1`.
    - G2 [hold] Ngòi bút bà chủ biên dòng mới vào sổ, ba đồng nhỏ dần, cửa phòng khép không khóa. Reveal cue: T194. Crop provisional từ `PG48`: `[62, 0, 100, 85]` → `SC48-P1-G2`.
- **Eye path:** Tay đếm/ba đồng → ngòi bút sổ nợ.
- **Mute test:** Tắt tiếng vẫn thấy làm bao nhiêu cũng bị nợ nuốt.
- **Blind spots / director review:** Không áo trễ vai gợi dục; tiền/sổ không số chữ; mệt nhưng đẹp. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: ba đồng/sổ nợ. Ra: gương mệt mỏi SC-49.
- **Audio cue liên kết:** A48-EST tiền đồng khẽ; A48-1 đồng đặt xuống ba lần, ngòi bút khép cảnh; không nhạc.
- **Trang phục/khóa riêng:** GĐ5 áo dài đèn đỏ ôm eo làng chơi, phấn son tăng dần SC-47, mệt rõ SC-49, luôn đẹp/phẩm giá.

## SC-49 — Mệt mỏi (T195–T197)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Cười được bao lâu nữa khi nghỉ một hôm nợ vẫn tính?
  2. Nhân vật muốn gì / giấu gì: Huyền muốn nghỉ và giữ nụ cười nghề; bà chủ muốn nợ chạy tiếp
  3. Khán giả biết/cảm trước → sau: Trước: đêm thức tới khuya, sáng trang điểm tiếp khách; sau: cô gấp khăn đứng dậy không nói
  4. Điểm chuyển cảm xúc: Câu hỏi trong gương T196 và bà chủ đi qua nói nợ vẫn tính T197
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã nói gầy/xanh/mắt sâu — hình cho mệt bằng nhịp lặp, không bệnh viện/thuốc
- **Chiến lược hình:** supplement bằng montage đêm–sáng lặp và gương; counterpoint bà chủ đi qua không dừng.
- **Establishing slide EST-49 (toàn cảnh):** EST 3s: phòng nhỏ gương, đèn khuya chuyển sáng sớm trong cùng không gian, Huyền áo đèn đỏ ôm eo.
- **Trang/grid:** 1 trang, 3 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG49` · layout T3** (panel không đều, G1 lớn nhất):
    - G1 [establish · **panel cảm xúc lớn nhất**] Montage mệt mỏi: Huyền tiếp khách chỉ bóng xa lúc khuya, rồi sáng ngồi trang điểm, vai trĩu mắt sâu, da xanh xao nhẹ nhưng vẫn đẹp phẩm giá. Reveal cue: T195. Crop provisional từ `PG49`: `[0, 0, 100, 50]` → `SC49-P1-G1`.
    - G2 [turn] Cận gương: Huyền thì thầm hỏi còn cười được bao lâu, nụ cười nghề tắt, tay dừng khăn phấn. Reveal cue: T196. Crop provisional từ `PG49`: `[0, 50, 58, 85]` → `SC49-P1-G2`.
    - G3 [hold] Bà chủ đi qua liếc nhìn không dừng; Huyền gấp khăn đứng dậy, sổ nợ mờ trên bàn. Reveal cue: T197. Crop provisional từ `PG49`: `[58, 50, 100, 85]` → `SC49-P1-G3`.
- **Eye path:** Đêm–sáng lặp → mặt gương hỏi → bà chủ đi qua/Huyền đứng dậy.
- **Mute test:** Tắt tiếng vẫn thấy kiệt sức tích tụ và không được phép nghỉ.
- **Blind spots / director review:** Cảnh 49 là mệt mỏi, không bệnh/thầy thuốc/gói thuốc; quầng mắt/gầy tiết chế, không mất đẹp/phẩm giá. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: gương/khăn phấn. Ra: phố Hà Nội chạm mặt bạn cũ SC-50.
- **Audio cue liên kết:** A49-EST room tone đêm chuyển sáng; A49-0 lặng trước T196; A49-1 bước chân bà chủ đi qua không dừng ở T197; không nhạc sướt.
- **Trang phục/khóa riêng:** GĐ5 áo dài đèn đỏ ôm eo làng chơi, phấn son tăng dần SC-47, mệt rõ SC-49, luôn đẹp/phẩm giá.

## SC-50 — Bạn cũ xa lánh (T198–T201)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Khi còn sáng ai cũng đứng gần, khi tối ai sợ lây bóng?
  2. Nhân vật muốn gì / giấu gì: Bạn gái muốn giữ tiếng; Huyền muốn được nhận ra mà vẫn giữ phẩm giá
  3. Khán giả biết/cảm trước → sau: Trước: chạm mặt bạn thân năm nào; sau: bị phủ nhận là nhầm người
  4. Điểm chuyển cảm xúc: Huyền đáp “Vâng. Chị nhầm” và đứng lại giữa phố
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã nói vòng ngọc/áo gấm — hình không biến bạn thành phản diện caricature
- **Chiến lược hình:** counterpoint bạn kéo chồng đi nhanh với Huyền đứng yên.
- **Establishing slide EST-50 (toàn cảnh):** EST 3s: phố Hà Nội ban ngày đông người, nắng vàng, Huyền nhỏ giữa dòng người.
- **Trang/grid:** 1 trang, 3 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG50` · layout L3** (panel không đều, G1 lớn nhất):
    - G1 [establish · **panel cảm xúc lớn nhất**] Huyền chạm mặt bạn gái áo gấm vòng ngọc cùng chồng trong đám đông. Reveal cue: T198. Crop provisional từ `PG50`: `[0, 0, 56, 85]` → `SC50-P1-G1`.
    - G2 [react] Bạn sững, quay đi, tay chồng bị kéo rảo bước. Reveal cue: T199. Crop provisional từ `PG50`: `[56, 0, 100, 40]` → `SC50-P1-G2`.
    - G3 [hold] Cận Huyền mỉm cười buồn mà đẹp, ôm túi nhỏ, đám đông mờ trôi qua. Reveal cue: T200–T201. Crop provisional từ `PG50`: `[56, 40, 100, 85]` → `SC50-P1-G3`.
- **Eye path:** Chạm mặt → bạn quay đi → Huyền đứng lại.
- **Mute test:** Tắt tiếng vẫn thấy tình bạn cũ phủ nhận cô giữa phố.
- **Blind spots / director review:** Không khóc lóc; bạn gái sợ tiếng hơn ác; Huyền mệt nhưng đẹp. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: túi nhỏ/phố. Ra: đáy rương áo trắng SC-51.
- **Audio cue liên kết:** A50-EST phố đông xa; A50-1 bước chân bạn xa dần, phố hạ ở T201; không nhạc.
- **Trang phục/khóa riêng:** GĐ5 áo dài đèn đỏ ôm eo làng chơi, phấn son tăng dần SC-47, mệt rõ SC-49, luôn đẹp/phẩm giá.

## SC-51 — Nhớ Nàng Thơ (T202–T203)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Áo trắng không vừa nữa, vứt thì sao không nỡ?
  2. Nhân vật muốn gì / giấu gì: Huyền muốn giữ phần đời trong trẻo; hiện tại muốn cô quên
  3. Khán giả biết/cảm trước → sau: Trước: bị bạn phủ nhận; sau: áo trắng thành vật chứng để viết lại đời
  4. Điểm chuyển cảm xúc: Tay vuốt nếp áo rồi gấp lại T203
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã nhắc Quý/Lưu — hình không flashback minh họa hai người
- **Chiến lược hình:** supplement bằng áo trắng ngả vàng trong đáy rương, vệt sáng duy nhất.
- **Establishing slide EST-51 (toàn cảnh):** EST 3s: phòng nhỏ tối, đáy rương mở, áo dài trắng ngả vàng thơm long não dưới vệt sáng.
- **Trang/grid:** 1 trang, 2 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG51` · layout L2** (panel không đều, G1 lớn nhất):
    - G1 [evidence · **panel cảm xúc lớn nhất**] Huyền quỳ cạnh rương, áp áo trắng vào ngực, mắt ướt tiết chế. Reveal cue: T202. Crop provisional từ `PG51`: `[0, 0, 62, 85]` → `SC51-P1-G1`.
    - G2 [hold] Cận tay vuốt nếp áo, tự cười đau, gấp lại cẩn thận không vứt. Reveal cue: T203. Crop provisional từ `PG51`: `[62, 0, 100, 85]` → `SC51-P1-G2`.
- **Eye path:** Rương/áo trắng → tay gấp áo.
- **Mute test:** Tắt tiếng vẫn thấy quá khứ không mặc vừa nhưng không bỏ được.
- **Blind spots / director review:** Áo học trò là vật chứng, không mặc lại gợi cảm; nước mắt nhẹ. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: áo trắng gấp. Ra: cuốn vở trắng SC-52.
- **Audio cue liên kết:** A51-EST phòng yên/vải khẽ; A51-0 lặng sau T203; không nhạc hoài niệm dâng.
- **Trang phục/khóa riêng:** GĐ5 áo dài đèn đỏ ôm eo làng chơi, phấn son tăng dần SC-47, mệt rõ SC-49, luôn đẹp/phẩm giá.

## SC-52 — Cuốn vở bắt đầu (T204–T205)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Viết tên thật lần này để làm gì khi ngoài kia không ai gọi nữa?
  2. Nhân vật muốn gì / giấu gì: Huyền muốn kể đúng thứ tự và cảnh tỉnh; bà chủ/sổ nợ vẫn tính tiền dầu
  3. Khán giả biết/cảm trước → sau: Trước: dòng rời rạc cũ; sau: trang trắng đầu tiên và tên thật được viết
  4. Điểm chuyển cảm xúc: Ngòi bút chạm trang đầu T205
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đọc vở đã nói tên — master không chữ đọc được
- **Chiến lược hình:** supplement bằng trang trắng lớn dưới đèn dầu; counterpoint sổ nợ mờ mép khung.
- **Establishing slide EST-52 (toàn cảnh):** EST 3s: bàn đèn dầu đêm mưa, cuốn vở trắng mở giữa khung, Huyền áo đèn đỏ ôm eo mệt mà sáng ý chí.
- **Trang/grid:** 1 trang, 2 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG52` · layout L2** (panel không đều, G1 lớn nhất):
    - G1 [turn · **panel cảm xúc lớn nhất**] Huyền gạt dòng rời rạc cũ, lật trang trắng đầu vở, ngòi bút run rồi vững. Reveal cue: T204. Crop provisional từ `PG52`: `[0, 0, 62, 85]` → `SC52-P1-G1`.
    - G2 [evidence/hold] Cận ngòi bút chạm trang đầu, tay không run nữa; không chữ đọc được. Reveal cue: T205. Crop provisional từ `PG52`: `[62, 0, 100, 85]` → `SC52-P1-G2`.
- **Eye path:** Đèn dầu/trang trắng → ngòi bút chạm giấy.
- **Mute test:** Tắt tiếng vẫn thấy cô bắt đầu viết lại đời mình từ đầu.
- **Blind spots / director review:** Chữ không đọc; mưa không minh họa buồn; mệt nhưng ý chí sáng. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: ngòi bút/trang trắng. Ra: trang vở đầy dần SC-53.
- **Audio cue liên kết:** A52-EST mưa mái tôn xa + đèn dầu; A52-1 ngòi bút land T205; không nhạc.
- **Trang phục/khóa riêng:** GĐ5 áo dài đèn đỏ ôm eo làng chơi, phấn son tăng dần SC-47, mệt rõ SC-49, luôn đẹp/phẩm giá.

## SC-53 — Viết để cảnh tỉnh (T206–T209)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Một cuốn vở có thắng sổ nợ không?
  2. Nhân vật muốn gì / giấu gì: Huyền muốn gái trẻ hỏi và cha mẹ nghe hết một câu; bà chủ tính tiền dầu
  3. Khán giả biết/cảm trước → sau: Trước: viết cho mình; sau: viết cho người khác, sự thật không ai mua/xóa được
  4. Điểm chuyển cảm xúc: Hai cuốn sổ cạnh nhau: vở và sổ nợ T209
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đọc vở đã rõ — hình không chữ, miệng không nhép
- **Chiến lược hình:** counterpoint vở sự thật với sổ nợ; supplement bằng đèn dầu thấp dần qua nhiều đêm.
- **Establishing slide EST-53 (toàn cảnh):** EST 3s: trang vở đầy dần dưới đèn dầu, sổ nợ mờ mép khung, mưa xa.
- **Trang/grid:** 1 trang, 4 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG53` · layout T4** (panel không đều, G1 lớn nhất):
    - G1 [establish · **panel cảm xúc lớn nhất**] Huyền viết, miệng không nhép, ánh đèn ấm; trang vở hướng về khán giả nhưng không chữ. Reveal cue: T206. Crop provisional từ `PG53`: `[0, 0, 100, 46]` → `SC53-P1-G1`.
    - G2 [turn] Góc máy đổi phía cha mẹ tưởng tượng: ghế trống đối diện bàn viết, Huyền vẫn viết. Reveal cue: T207. Crop provisional từ `PG53`: `[0, 46, 38, 85]` → `SC53-P1-G2`.
    - G3 [evidence] Tay viết qua nhiều đêm, đèn dầu thấp dần, mắt mờ tay mỏi nhưng lưng thẳng. Reveal cue: T208. Crop provisional từ `PG53`: `[38, 46, 72, 85]` → `SC53-P1-G3`.
    - G4 [counterpoint/hold] Hai cuốn sổ cạnh nhau: vở học trò và sổ nợ; tay Huyền giữ vở, sổ nợ mờ hơn. Reveal cue: T209. Crop provisional từ `PG53`: `[72, 46, 100, 85]` → `SC53-P1-G4`.
- **Eye path:** Huyền viết → ghế trống cha mẹ → tay/đèn nhiều đêm → hai cuốn sổ.
- **Mute test:** Tắt tiếng vẫn thấy viết thành hành động cảnh tỉnh chống lại sổ nợ.
- **Blind spots / director review:** Không chữ đọc; ghế trống không ma mị; mệt viết tiết chế. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: hai cuốn sổ. Ra: vở trao tay người kể SC-54.
- **Audio cue liên kết:** A53-EST ngòi bút/đèn dầu; A53-1 ngòi bút đều qua T208, dừng ở T209; không nhạc dâng.
- **Trang phục/khóa riêng:** GĐ5 áo dài đèn đỏ ôm eo làng chơi, phấn son tăng dần SC-47, mệt rõ SC-49, luôn đẹp/phẩm giá.

## SC-54 — Quay lại khung mở (T210)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Cuốn vở đổi chủ, quyền kể đổi tay thế nào?
  2. Nhân vật muốn gì / giấu gì: Huyền muốn trao vở và được kể đúng; Tôi/Quý muốn nhận mà không thương hại
  3. Khán giả biết/cảm trước → sau: Trước: đời Huyền trong vở; sau: vở nằm trong tay người kể, vòng truyện khép
  4. Điểm chuyển cảm xúc: Hai bàn tay trao vở, tay Huyền run nhẹ T210
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã tả lại áo/son/mắt — hình không lặp SC-01 nguyên xi, đổi góc máy
- **Chiến lược hình:** counterpoint góc máy ngược SC-01; supplement bằng tay run/mắt không khóc.
- **Establishing slide EST-54 (toàn cảnh):** EST 3s: phòng đèn đỏ như SC-01 nhưng góc ngược, ba người quanh bàn, cuốn vở giữa.
- **Trang/grid:** 1 trang, 2 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG54` · layout L2** (panel không đều, G1 lớn nhất):
    - G1 [establish · **panel cảm xúc lớn nhất**] Toàn cảnh ba người, Huyền áo đèn đỏ ôm eo son đỏ mắt khô thẳng, Quý cầm mũ, Tôi chờ nhận. Reveal cue: T210 (đầu). Crop provisional từ `PG54`: `[0, 0, 62, 85]` → `SC54-P1-G1`.
    - G2 [evidence/hold] Cận hai bàn tay trao vở, tay Huyền run nhẹ rồi buông; mắt cô ngoài trọng tâm vẫn khô. Reveal cue: T210 (cuối). Crop provisional từ `PG54`: `[62, 0, 100, 85]` → `SC54-P1-G2`.
- **Eye path:** Ba người/bàn → tay trao vở.
- **Mute test:** Tắt tiếng vẫn thấy quyền kể được trao đi.
- **Blind spots / director review:** Không lặp khung mở máy móc; gợi cảm chỉ áo/son trưởng thành tinh tế. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: cuốn vở trao tay. Ra: cận mặt Huyền gửi lời SC-55.
- **Audio cue liên kết:** A54-EST room tone phòng đèn đỏ; A54-1 vở chạm tay khẽ; không nhạc khép vòng sến.
- **Trang phục/khóa riêng:** GĐ5 áo dài đèn đỏ ôm eo làng chơi, phấn son tăng dần SC-47, mệt rõ SC-49, luôn đẹp/phẩm giá.

## SC-55 — Lời Huyền gửi lại (T211–T213)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Kể đúng khác thương hại/sửa giúp ở đâu?
  2. Nhân vật muốn gì / giấu gì: Huyền muốn không bị sửa thành ngoan; Tôi muốn nghe và giữ lời dặn
  3. Khán giả biết/cảm trước → sau: Trước: vở đã trao; sau: điều kiện kể được đặt rõ
  4. Điểm chuyển cảm xúc: “Đừng sửa giúp tôi” T213, máy chuyển sang vở trong tay người kể
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại ba câu đã dứt khoát — hình không cắt vụn từng câu
- **Chiến lược hình:** supplement bằng ánh mắt thẳng và cuốn vở được giữ yên.
- **Establishing slide EST-55 (toàn cảnh):** EST 2s: cận không gian phòng, Huyền một phía, người kể ngoài khung, vở tiền cảnh.
- **Trang/grid:** 1 trang, 2 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG55` · layout L2** (panel không đều, G1 lớn nhất):
    - G1 [turn · **panel cảm xúc lớn nhất**] Cận mặt Huyền khàn mà dứt khoát nhìn thẳng, đẹp mệt nhưng phẩm giá cao. Reveal cue: T211–T212. Crop provisional từ `PG55`: `[0, 0, 62, 85]` → `SC55-P1-G1`.
    - G2 [hold] Cuốn vở trong tay người kể, Huyền mờ phía sau vẫn nhìn thẳng. Reveal cue: T213. Crop provisional từ `PG55`: `[62, 0, 100, 85]` → `SC55-P1-G2`.
- **Eye path:** Mặt Huyền → vở trong tay người kể.
- **Mute test:** Tắt tiếng vẫn thấy cô đặt điều kiện cho câu chuyện của mình.
- **Blind spots / director review:** Không nước mắt van xin; mặt không lọt phụ đề; son/áo tinh tế. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: ánh mắt Huyền. Ra: Quý và mũ dưới đất SC-56.
- **Audio cue liên kết:** A55-EST room tone; A55-0 lặng ngắn trước T213; không nhạc.
- **Trang phục/khóa riêng:** GĐ5 áo dài đèn đỏ ôm eo làng chơi, phấn son tăng dần SC-47, mệt rõ SC-49, luôn đẹp/phẩm giá.

## SC-56 — Quý lặng người (T214–T216)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Yêu Nàng Thơ trong thơ khác yêu một con người ở đâu?
  2. Nhân vật muốn gì / giấu gì: Quý muốn nhận lỗi chưa từng hỏi; Huyền muốn tha thứ muộn mà không xóa quá khứ
  3. Khán giả biết/cảm trước → sau: Trước: Quý yêu cái bóng; sau: anh hỏi được một câu, muộn còn hơn không
  4. Điểm chuyển cảm xúc: Huyền dịu lại đáp T216, khoảng trống giữa hai người giữ nguyên
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã tự thú — hình không flashback thơ/cột điện hài
- **Chiến lược hình:** supplement bằng mũ dưới đất bookend SC-01; withhold ôm/khóc. [NO-HUMOR].
- **Establishing slide EST-56 (toàn cảnh):** EST 3s: Quý trần đầu đứng, mũ dưới đất giữa hai người, Huyền đối diện, phòng đèn đỏ dịu.
- **Trang/grid:** 1 trang, 3 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG56` · layout T3** (panel không đều, G1 lớn nhất):
    - G1 [react · **panel cảm xúc lớn nhất**] Quý cúi nhìn mũ dưới đất, giọng nghẹn, tay không nhặt. Reveal cue: T214. Crop provisional từ `PG56`: `[0, 0, 100, 50]` → `SC56-P1-G1`.
    - G2 [turn] Cận Quý ngẩng lên hỏi thật lần đầu, mắt nhìn Huyền không nhìn bóng thơ. Reveal cue: T215. Crop provisional từ `PG56`: `[0, 50, 58, 85]` → `SC56-P1-G2`.
    - G3 [hold] Cận Huyền mắt khô dịu lại, khoảng trống giữa hai người, mũ mờ tiền cảnh. Reveal cue: T216. Crop provisional từ `PG56`: `[58, 50, 100, 85]` → `SC56-P1-G3`.
- **Eye path:** Mũ dưới đất → mặt Quý ngẩng → mặt Huyền/khoảng trống.
- **Mute test:** Tắt tiếng vẫn thấy người si tình học cách nhìn người thật.
- **Blind spots / director review:** Vùng không đùa: không gag mũ/cột điện; không ôm lãng mạn. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: mũ dưới đất. Ra: người kể ôm vở SC-57.
- **Audio cue liên kết:** A56-0 không nhạc; A56-1 room tone và lặng dài sau T216.
- **Trang phục/khóa riêng:** GĐ5 áo dài đèn đỏ ôm eo làng chơi, phấn son tăng dần SC-47, mệt rõ SC-49, luôn đẹp/phẩm giá.

## SC-57 — Người kể khép vở (T217)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Ôm một cuốn vở nặng như ôm một đời người thì bước ra thế nào?
  2. Nhân vật muốn gì / giấu gì: Tôi muốn giữ lời dặn; Quý muốn ở lại với hối hận; Huyền ở lại trong phòng
  3. Khán giả biết/cảm trước → sau: Trước: vở trao tay; sau: hai người bước ra, mũ ở lại
  4. Điểm chuyển cảm xúc: Hai người quay lưng, mũ tiền cảnh T217
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại một câu dài — hình không thêm lời tiễn
- **Chiến lược hình:** supplement bằng hai tay ôm vở và mũ bỏ lại.
- **Establishing slide EST-57 (toàn cảnh):** EST 3s: cửa phòng, hai người đàn ông quay lưng, mũ tiền cảnh, vệt đèn đỏ sau lưng.
- **Trang/grid:** 1 trang, 2 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG57` · layout L2** (panel không đều, G1 lớn nhất):
    - G1 [evidence · **panel cảm xúc lớn nhất**] Cận tay Tôi ôm vở bằng hai tay, Quý đứng lặng không nhặt mũ. Reveal cue: T217 (đầu). Crop provisional từ `PG57`: `[0, 0, 62, 85]` → `SC57-P1-G1`.
    - G2 [hold] Toàn cảnh hai người bước ra, mũ ở lại tiền cảnh, cửa khép dần. Reveal cue: T217 (cuối). Crop provisional từ `PG57`: `[62, 0, 100, 85]` → `SC57-P1-G2`.
- **Eye path:** Tay ôm vở → hai bóng bước ra/mũ ở lại.
- **Mute test:** Tắt tiếng vẫn thấy họ mang câu chuyện đi, để lại cái bóng si tình.
- **Blind spots / director review:** Không nhìn lại melodrama; vở không chữ. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: vở/mũ. Ra: cửa đèn đỏ khép phố mưa SC-58.
- **Audio cue liên kết:** A57-EST bước chân rất khẽ; A57-0 lặng 1,5s cuối; không nhạc.
- **Trang phục/khóa riêng:** GĐ5 áo dài đèn đỏ ôm eo làng chơi, phấn son tăng dần SC-47, mệt rõ SC-49, luôn đẹp/phẩm giá.

## SC-58 — Đêm mưa phố vắng (T218)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Huyền ở lại bên trong với cái tên không ai gọi nữa — khán giả còn thấy gì?
  2. Nhân vật muốn gì / giấu gì: Tôi/Quý đã ra ngoài; Huyền vắng mặt nhưng hiện diện qua vệt sáng
  3. Khán giả biết/cảm trước → sau: Trước: cửa mở; sau: cửa khép, đèn đỏ trên đường ướt
  4. Điểm chuyển cảm xúc: Vệt sáng đỏ kéo dài về phía máy suốt câu
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã nói mưa/then cửa — hình không hiện Huyền khóc sau cửa
- **Chiến lược hình:** withhold Huyền hoàn toàn; supplement bằng vệt sáng trên mặt đường ướt.
- **Establishing slide EST-58 (toàn cảnh):** EST 4s: phố mưa đêm, cửa gỗ khép, vệt đèn đỏ trên đường ướt, hai bóng đàn ông xa dần.
- **Trang/grid:** 1 trang, 1 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG58` · layout 1** (một panel lớn giữ lặng, là panel cảm xúc duy nhất):
    - G1 [hold/withhold · **panel cảm xúc lớn nhất**] Một panel lớn toàn khung: cửa khép chiếm khung, vệt sáng đỏ kéo về máy, mưa đều; không thấy Huyền, zoom rất chậm vào vệt sáng. Reveal cue: T218. Crop provisional từ `PG58`: `[0, 0, 100, 85]` → `SC58-P1-G1`.
- **Eye path:** Cửa khép → vệt sáng đỏ trên đường ướt.
- **Mute test:** Tắt tiếng vẫn thấy một đời bị để lại sau cánh cửa.
- **Blind spots / director review:** Một grid lớn là giữ lặng có chủ ý; mưa không gợi dục/buồn sướt; vùng phụ đề sạch. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: vệt sáng đỏ. Ra: đèn dầu bàn viết người kể SC-59.
- **Audio cue liên kết:** A58-EST mưa đều xa; A58-1 then cài khô khốc đầu câu rồi mưa hạ; không nhạc.
- **Trang phục/khóa riêng:** GĐ5 áo dài đèn đỏ ôm eo làng chơi, phấn son tăng dần SC-47, mệt rõ SC-49, luôn đẹp/phẩm giá.

## SC-59 — Trang vở cuối (T219–T220)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Đừng cắt đoạn giữa — người kể có giữ lời dặn ở bìa sau không?
  2. Nhân vật muốn gì / giấu gì: Tôi muốn đọc hết; Huyền qua chữ muốn kể từ đầu
  3. Khán giả biết/cảm trước → sau: Trước: vở đã trao; sau: lời dặn cuối thành nguyên tắc kể
  4. Điểm chuyển cảm xúc: Bàn tay giữ yên trang cuối T220
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đọc vở đã rõ — master không chữ đọc được
- **Chiến lược hình:** supplement bằng bìa sau/mực nhòe không chữ và đèn dầu phản chiếu.
- **Establishing slide EST-59 (toàn cảnh):** EST 3s: bàn viết người kể ban đêm, đèn dầu, bìa sau cuốn vở mở.
- **Trang/grid:** 1 trang, 2 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG59` · layout L2** (panel không đều, G1 lớn nhất):
    - G1 [evidence · **panel cảm xúc lớn nhất**] Tay Tôi lật tới bìa sau, chữ nghiêng mực nhòe chỉ là vệt không đọc được. Reveal cue: T219. Crop provisional từ `PG59`: `[0, 0, 62, 85]` → `SC59-P1-G1`.
    - G2 [hold] Cận trang cuối và bàn tay giữ yên, đèn dầu phản chiếu, khoảng tối quanh bàn. Reveal cue: T220. Crop provisional từ `PG59`: `[62, 0, 100, 85]` → `SC59-P1-G2`.
- **Eye path:** Tay lật bìa sau → trang cuối giữ yên.
- **Mute test:** Tắt tiếng vẫn thấy lời dặn cuối được đọc chậm và giữ lại.
- **Blind spots / director review:** Chữ không đọc; không hiện mặt Huyền ma mị. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: trang cuối. Ra: bình minh Hà Nội SC-60.
- **Audio cue liên kết:** A59-EST đèn dầu/room tone; A59-1 lật trang khẽ T219; không nhạc.
- **Trang phục/khóa riêng:** Huyền vắng mặt hoặc qua vật chứng; giữ bookend vở/áo trắng, không hiện thân thể.

## SC-60 — Bình minh Hà Nội (T221)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Thành phố lương thiện bắt đầu ngày sạch sẽ, ai đi ngược dòng?
  2. Nhân vật muốn gì / giấu gì: Phố muốn quên đêm qua; Tôi/Quý mang vở nặng trĩu
  3. Khán giả biết/cảm trước → sau: Trước: đêm mưa cửa đỏ; sau: sương hồ, xe kéo, hàng phở, hai người ngược dòng
  4. Điểm chuyển cảm xúc: Cửa đèn đỏ tắt đèn ở mép xa, vở trong tay người kể
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã liệt kê phố sáng — hình không catalogue minh họa từng món
- **Chiến lược hình:** counterpoint dòng người bình minh với hai người đi ngược.
- **Establishing slide EST-60 (toàn cảnh):** EST 4s: phố Hà Nội bình minh rộng, sương mỏng mặt hồ, xe kéo/hàng phở xa, ánh sáng trong.
- **Trang/grid:** 1 trang, 1 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG60` · layout 1** (một panel lớn giữ lặng, là panel cảm xúc duy nhất):
    - G1 [establish/hold · **panel cảm xúc lớn nhất**] Một panel lớn toàn cảnh, máy lia chậm: dòng người bắt đầu ngày mới, Tôi và Quý đi ngược ở mép khung ôm vở; cửa đèn đỏ xa đã tắt. Reveal cue: T221. Crop provisional từ `PG60`: `[0, 0, 100, 85]` → `SC60-P1-G1`.
- **Eye path:** Phố bình minh rộng → hai người ngược dòng ở mép.
- **Mute test:** Tắt tiếng vẫn thấy xã hội quay lại bình thường còn câu chuyện chưa xong.
- **Blind spots / director review:** Một grid lớn giữ chua nhẹ; không postcard du lịch; không chữ biển hiệu. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: vở/bình minh. Ra: mặt bàn vật chứng SC-61.
- **Audio cue liên kết:** A60-EST phố sáng xa, xe kéo lóc cóc rất nhẹ; A60-1 hạ phố ở cuối câu; không nhạc tươi giả.
- **Trang phục/khóa riêng:** Huyền vắng mặt hoặc qua vật chứng; giữ bookend vở/áo trắng, không hiện thân thể.

## SC-61 — Thẻ đúc kết (T222–T226)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Lỗi ở Huyền, cha mẹ, Kim/Tân/bà chủ, hay xã hội Âu hóa nửa mùa?
  2. Nhân vật muốn gì / giấu gì: Người dẫn muốn khán giả tự chọn mà không kết tội vội; Huyền vắng mặt qua vật chứng
  3. Khán giả biết/cảm trước → sau: Trước: bốn chặng khép vòng; sau: câu hỏi mở để lại cho khán giả
  4. Điểm chuyển cảm xúc: Cuốn vở một mình giữa các vật chứng rồi nhỏ dần trong khung lớn T224–T226
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã liệt kê — hình không thẻ chữ, không chân dung kết tội từng người
- **Chiến lược hình:** counterpoint vật chứng quanh vở với khoảng trống xã hội lớn.
- **Establishing slide EST-61 (toàn cảnh):** EST 3s: mặt bàn người kể, cuốn vở khép giữa, cửa sổ bình minh.
- **Trang/grid:** 1 trang, 4 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG61` · layout T4** (panel không đều, G1 lớn nhất):
    - G1 [evidence · **panel cảm xúc lớn nhất**] Bốn vật chứng quanh vở: áo trắng gấp, giấy hẹn/khăn tiền, ly rượu tiếp khách, sổ nợ; bố cục quanh vở, không liệt kê cứng. Reveal cue: T222–T223. Crop provisional từ `PG61`: `[0, 0, 100, 46]` → `SC61-P1-G1`.
    - G2 [turn] Cận cuốn vở một mình, khoảng tối quanh, câu hỏi lỗi ở Huyền treo lơ lửng. Reveal cue: T224. Crop provisional từ `PG61`: `[0, 46, 38, 85]` → `SC61-P1-G2`.
    - G3 [counterpoint] Bàn rộng hơn: vở nhỏ, bóng cửa nhà và phố bình minh ngoài cửa sổ gợi các bàn tay xã hội. Reveal cue: T225. Crop provisional từ `PG61`: `[38, 46, 72, 85]` → `SC61-P1-G3`.
    - G4 [hold] Toàn cảnh bàn và cửa sổ bình minh, vở nhỏ giữa khung lớn, không chữ. Reveal cue: T226. Crop provisional từ `PG61`: `[72, 46, 100, 85]` → `SC61-P1-G4`.
- **Eye path:** Vật chứng quanh vở → vở một mình → bàn rộng → bình minh.
- **Mute test:** Tắt tiếng vẫn thấy đời cô khép thành vật chứng và câu hỏi lớn hơn một cá nhân.
- **Blind spots / director review:** Vật chứng dễ thành liệt kê: giữ quanh vở, không gói thuốc/bệnh, không thẻ chữ. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: cuốn vở khép. Ra: người kể hỏi khán giả SC-62.
- **Audio cue liên kết:** A61-EST room tone sáng; A61-1 lặng ngắn trước mỗi cụm hỏi; không nhạc kết luận.
- **Trang phục/khóa riêng:** Huyền vắng mặt hoặc qua vật chứng; giữ bookend vở/áo trắng, không hiện thân thể.

## SC-62 — Hỏi khán giả (T227–T229)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Chỉ một người làm khác đi thì ai, ở khoảnh khắc nào?
  2. Nhân vật muốn gì / giấu gì: Người dẫn muốn bình luận thật, kể cả nghĩ lỗi một phần ở Huyền; khán giả phải tự soi
  3. Khán giả biết/cảm trước → sau: Trước: câu hỏi lỗi ở ai; sau: lựa chọn khoảnh khắc cụ thể
  4. Điểm chuyển cảm xúc: Khoảng trống lớn phía trên cuốn vở cho câu hỏi hậu kỳ, master sạch chữ
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã liệt kê lựa chọn — hình không UI bình luận, không icon, không chữ
- **Chiến lược hình:** withhold đáp án; supplement bằng ghế trống/bàn viết và khoảng trống.
- **Establishing slide EST-62 (toàn cảnh):** EST 3s: người kể ngồi cạnh bàn, cuốn vở trước mặt, nhìn về phía khán giả, bình minh cửa sổ.
- **Trang/grid:** 1 trang, 3 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG62` · layout T3** (panel không đều, G1 lớn nhất):
    - G1 [establish · **panel cảm xúc lớn nhất**] Người kể và cuốn vở, ánh mắt thẳng nhưng không giảng đạo. Reveal cue: T227. Crop provisional từ `PG62`: `[0, 0, 100, 50]` → `SC62-P1-G1`.
    - G2 [evidence/withhold] Bốn vật chứng mờ quanh bàn: kim khâu, giấy hẹn, ghế, sổ nợ; không mặt người kết tội. Reveal cue: T228. Crop provisional từ `PG62`: `[0, 50, 58, 85]` → `SC62-P1-G2`.
    - G3 [hold] Cận cuốn vở khép, khoảng trống lớn phía trên cho thẻ câu hỏi hậu kỳ; master sạch chữ/UI. Reveal cue: T229. Crop provisional từ `PG62`: `[58, 50, 100, 85]` → `SC62-P1-G3`.
- **Eye path:** Người kể → vật chứng lựa chọn → vở/khoảng trống.
- **Mute test:** Tắt tiếng vẫn thấy câu hỏi được trao cho khán giả mà không có đáp án sẵn.
- **Blind spots / director review:** Không UI/comment icon trong master; vật chứng không thành quiz show. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: cuốn vở/khoảng trống. Ra: phố sáng/hiệu sách cũ SC-63.
- **Audio cue liên kết:** A62-EST room tone; A62-0 lặng chờ sau T228; không nhạc mời gọi.
- **Trang phục/khóa riêng:** Huyền vắng mặt hoặc qua vật chứng; giữ bookend vở/áo trắng, không hiện thân thể.

## SC-63 — Tease series (T230–T231)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Tác phẩm văn học Việt tiếp theo hứa điều gì mà không lấn bi kịch vừa khép?
  2. Nhân vật muốn gì / giấu gì: Người dẫn muốn hẹn gặp ấm áp; khán giả cần thở sau câu chuyện
  3. Khán giả biết/cảm trước → sau: Trước: câu hỏi mở; sau: lời hẹn kể đúng, không tô hồng/kết tội vội
  4. Điểm chuyển cảm xúc: Phố sáng mở rộng, cuốn vở không còn trong khung
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã hẹn — hình tuyệt đối không tên kênh, không logo, không chữ series trong master hay overlay
- **Chiến lược hình:** supplement bằng hiệu sách cũ/phố sáng bình thường; withhold tác phẩm tiếp theo.
- **Establishing slide EST-63 (toàn cảnh):** EST 3s: phố Hà Nội sáng, hiệu sách cũ không biển chữ, người qua lại bình thường, máy lùi chậm.
- **Trang/grid:** 1 trang, 1 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG63` · layout 1** (một panel lớn giữ lặng, là panel cảm xúc duy nhất):
    - G1 [establish/hold · **panel cảm xúc lớn nhất**] Một panel lớn: phố sáng và hiệu sách cũ mở không gian, vài cuốn sách không chữ trên kệ cửa, không tên kênh/logo/chữ; cuốn vở Huyền không còn trong khung. Reveal cue: T230–T231. Crop provisional từ `PG63`: `[0, 0, 100, 85]` → `SC63-P1-G1`.
- **Eye path:** Hiệu sách cũ → phố sáng mở rộng.
- **Mute test:** Tắt tiếng vẫn thấy lời hẹn sang câu chuyện khác mà không thương mại hóa nỗi đau.
- **Blind spots / director review:** Cảnh 63 đã bỏ tên kênh: cấm logo/tên kênh/thẻ chữ trong master và lớp hậu kỳ của cảnh này. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: phố sáng. Ra: bìa vở/đèn tắt credits SC-64.
- **Audio cue liên kết:** A63-EST phố sáng xa; A63-1 nhạc mỏng ấm chỉ ở cuối T231, không jingle kênh.
- **Trang phục/khóa riêng:** Huyền vắng mặt hoặc qua vật chứng; giữ bookend vở/áo trắng, không hiện thân thể.

## SC-64 — Credits (T232)

- **Phân tích đạo diễn ngược (5 câu):**
  1. Câu hỏi kịch tính dưới bề mặt thoại: Kể lại theo nguyên tác cần ghi nguồn thế nào cho đúng và tôn trọng?
  2. Nhân vật muốn gì / giấu gì: Người dẫn muốn cảm ơn khán giả đã đọc hết; Huyền và Vũ Trọng Phụng được ghi nhận
  3. Khán giả biết/cảm trước → sau: Trước: lời hẹn; sau: nguồn 1936/1939 và cảm ơn
  4. Điểm chuyển cảm xúc: Bìa vở cạnh đèn dầu đã tắt trong bình minh, khoảng trống credits hậu kỳ
  5. Thoại đã nói rõ nên hình cấm lặp: Thoại đã đọc nguồn — master sạch chữ, credits là hậu kỳ
- **Chiến lược hình:** supplement bằng bìa vở/đèn tắt bookend; withhold chữ trong master.
- **Establishing slide EST-64 (toàn cảnh):** EST 3s: bìa cuốn vở đặt cạnh đèn dầu đã tắt, ánh bình minh, khoảng trống sạch phía trên.
- **Trang/grid:** 1 trang, 1 grid — chia theo chuyển cảm xúc/job, không theo số câu thoại.
  - **Trang 1 · master `PG64` · layout 1** (một panel lớn giữ lặng, là panel cảm xúc duy nhất):
    - G1 [hold · **panel cảm xúc lớn nhất**] Một panel tĩnh lớn: bìa vở sờn gáy, đèn dầu tắt, bình minh; khoảng trống cho credits hậu kỳ, master không chữ/logo/watermark. Reveal cue: T232. Crop provisional từ `PG64`: `[0, 0, 100, 85]` → `SC64-P1-G1`.
- **Eye path:** Bìa vở → đèn tắt → khoảng trống bình minh.
- **Mute test:** Tắt tiếng vẫn thấy câu chuyện khép lại và nguồn được tôn trọng qua hậu kỳ.
- **Blind spots / director review:** Credits hậu kỳ không che vở/đèn; không tên kênh/logo trong master. Kiểm thêm: tay/giải phẫu, thang 7–7,5 đầu, chữ trên vật chứng, mặt/vật chứng không lọt 15% đáy.
- **Vật chứng nối cảnh:** Vào: bìa vở. Ra: hết; bookend mũ SC-01/SC-56–57 và vở SC-02/SC-52–59 khép vòng.
- **Audio cue liên kết:** A64-EST room tone sáng; A64-1 nhạc mỏng tắt dần sau T232, không jingle.
- **Trang phục/khóa riêng:** Huyền vắng mặt hoặc qua vật chứng; giữ bookend vở/áo trắng, không hiện thân thể.

## Kiểm tra đồng bộ

- Cảnh: 64/64 (SC-01…SC-64). Establishing: 64. Trang comic: 69. Grid/panel: 187.
- T-ID: đối chiếu script canonical ở bước kiểm tra sau khi ghi; mọi T-ID phải xuất hiện trong reveal cue của đúng cảnh, gồm T135.1, T135.2, T142.1, T180.1.
- Phụ thuộc còn mở: crop/timing provisional tới khi có master và take đo thật; prompt gen từng master/establishing chỉ viết khi owner duyệt gói 06 và cho gen; asset âm cụ thể đăng ký nguồn khi dựng timeline. Không tự gen ảnh/giọng, không push.

> **Rule trang phục ngữ cảnh (owner 2026-12-23):** Ở nhà phụ nữ mặc áo cánh/bà ba quần lụa tóc vấn; áo dài chỉ ra phố, tiếp khách, lễ cưới, sân khấu đèn đỏ. Huyền tân thời ra phố áo dài ôm eo, ở nhà áo cánh trừ vừa đi phố về.

> **Chốt áo Huyền đèn đỏ (owner 2026-12-23):** áo dài đỏ sexy mỏng tay sheer lưng hở vừa như PG45-v2/anchor 12, tóc xõa, bà chủ áo đen.
