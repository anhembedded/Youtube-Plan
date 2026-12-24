# RETRO — Đạo diễn hình ảnh Làm Đĩ AMN-16

Ngày: 2026-12-23  
Trạng thái: owner đã duyệt 9 bản gen lại Critical (PG08, PG29, PG31A, PG31B, PG35, PG44A, PG60, PG63, PG64).  
Nguồn bằng chứng: `REVIEW-IMAGES.md` — 69 master, 11 PASS, 11 Minor, 38 Major, 9 Critical trước khi gen lại Critical.

## 1. Đánh giá ý tưởng bổ sung của owner

Ý tưởng đúng và là bài học lớn nhất của đợt gen này:

1. Đánh giá toàn bộ script trước khi đạo diễn hình.
2. Tạo anchor cho từng nhân vật, kèm trang phục phù hợp từng cảnh.
3. Khi viết brief/prompt hình phải mô tả rõ nhân vật, trang phục, thời điểm sáng/tối, thời tiết và các điều kiện cảnh.
4. Khi gen, tiêu chuẩn không phải “đúng mô tả là được” mà phải đạt phong cách/ngôn ngữ điện ảnh.

Nhưng nếu chỉ biến ý tưởng thành prompt dài hơn thì vẫn chưa đủ. Prompt dài có thể làm model bám vật thể nhưng vẫn pose album cưới, sai quan hệ, sai hành động hoặc đổi mặt. Cần nâng thành một **hệ sản xuất hình ảnh** gồm bốn lớp:

- **Visual Production Bible:** nhân vật, địa điểm, đạo cụ, phong cách, ánh sáng và các khóa cấm.
- **Scene Visual Packet:** hồ sơ thị giác của từng cảnh, suy ra từ toàn bộ script và các cảnh kề.
- **Cinematic Direction Brief:** ý đồ kể chuyện bằng máy quay, blocking, ánh sáng, khoảng trống và nhịp panel.
- **Generation + Acceptance Gate:** gen thử, review theo tiêu chí, chỉ nhân rộng khi pilot đạt.

Nói ngắn: **anchor giữ danh tính, costume matrix giữ hoàn cảnh, scene packet giữ sự thật của cảnh, cinematic brief giữ nghệ thuật, review gate giữ chất lượng.**

## 2. Điều đã làm đúng

- Có phân tích đạo diễn ngược 5 câu, chiến lược supplement/counterpoint/withhold, establishing slide, grid theo job và reveal cue.
- Có một số anchor nhân vật và anchor bối cảnh từ đầu; về sau bổ sung Kim, Tân, Lưu, Bà chủ, anchor cưới Kim–Huyền và áo đèn đỏ PG45.
- Các trang vật chứng gián tiếp đạt điện ảnh thật: PG15, PG20, PG21, PG37, PG39, PG42, PG45, PG51, PG58.
- Review độc lập toàn bộ 69 master đã phát hiện lỗi hệ thống thay vì chỉ sửa từng ảnh theo cảm giác.
- Gen lại Critical theo đúng hành động/hoàn cảnh và owner đã duyệt.

## 3. Root cause của lỗi

### 3.1 Anchor đến muộn và chưa đủ lớp

- Ban đầu chỉ có 6 nhân vật; Kim, Tân, Lưu, Bà chủ được tạo khi đã gen một phần.
- Anchor chủ yếu khóa mặt/trang phục biểu tượng, chưa khóa đủ **trạng thái theo cảnh**: ở nhà, ra phố, tiếp khách, cưới, con sen, đèn đỏ, đời thường.
- Nhân vật phụ chưa có anchor riêng nên model tự làm họ đẹp như nữ chính: bạn học, bạn tân thời, vợ bé, bà vợ khách, bạn cũ.
- Anchor Huyền giai đoạn cuối trong bảng cũ ghi tiều tụy/hốc hác, xung đột với khóa owner về sau: Huyền luôn đẹp, mặt đời hơn, không tàn. Nếu không ghi rõ khóa mới thắng khóa cũ, prompt sẽ kéo nhau.

### 3.2 Bảng trang phục theo giai đoạn chưa phải costume continuity theo cảnh

- Bảng cũ trả lời “giai đoạn này mặc gì” nhưng chưa trả lời “cảnh này đang ở đâu, làm gì, gặp ai, vừa từ đâu tới”.
- Vì vậy ở nhà vẫn áo dài; Huyền mặc lại gấm cưới khi đã là phu nhân; PG50 ra phố đời thường vẫn bị kéo về áo đèn đỏ; bà chủ có lúc mặc áo đỏ của Huyền.
- Tóc, trang điểm, trang sức, giày, đạo cụ và trạng thái ướt/mệt/bẩn chưa được khóa cùng một hàng với trang phục.

### 3.3 Scene brief thiếu điều kiện vật lý của cảnh

Nhiều brief có hành động và vật chứng nhưng thiếu hoặc không nhất quán:

- thời điểm: bình minh, sáng, chiều, hoàng hôn, đêm;
- thời tiết/mùa: mưa, sau mưa, nắng gắt, sương, nóng ẩm;
- nguồn sáng: cửa sổ, đèn dầu, đèn đỏ, đèn chùm, nắng xiên;
- hướng sáng, nhiệt màu, độ tương phản;
- không gian: trong/ngoài, ngưỡng cửa, tiền cảnh/trung cảnh/hậu cảnh;
- ai có mặt, ai vắng mặt, ai chỉ là bóng/echo;
- quan hệ quyền lực và khoảng cách cơ thể;
- hành động bắt đầu → chuyển → kết thúc trong panel.

Thiếu các trường này, model tự điền bằng khuôn mẫu phổ biến: tiệc sang, album cưới, cặp đôi lãng mạn, phố hiện đại, người đẹp đứng pose.

### 3.4 “Đúng mô tả” bị nhầm với “điện ảnh”

Một ảnh có đủ nhân vật, áo, đạo cụ vẫn có thể hỏng nếu:

- mọi người nhìn máy và đứng ngang hàng;
- không có tiền cảnh, chiều sâu, khoảng trống âm;
- ánh mắt không dẫn mắt người xem;
- panel sau không trả lời panel trước;
- cảm xúc bị minh họa trực diện thay vì qua tay, bóng, gương, ghế trống, vật chứng;
- ánh sáng phẳng như ảnh chụp/catalog;
- bố cục không cho biết ai có quyền, ai bị loại ra, ai đang giấu điều gì.

Điện ảnh phải được viết thành quyết định cụ thể: cỡ cảnh, góc máy, vị trí máy, blocking, gaze, foreground occlusion, depth, light direction, negative space, panel rhythm và transition.

### 3.5 Review đến sau khi đã nhân rộng

- Gen hàng loạt rồi mới review toàn bộ khiến lỗi anchor/trang phục lặp qua nhiều trang.
- Chưa có pilot đại diện cho từng giai đoạn/hoàn cảnh để owner khóa trước khi gen tiếp.
- Chưa có contact sheet review theo nhân vật và theo costume state; chỉ nhìn từng trang dễ bỏ qua đổi mặt/đổi áo giữa các trang.

## 4. Chuẩn bổ sung từ nay

### 4.1 Bước 0 — Đọc và đánh giá toàn bộ script

Trước khi viết storyboard/comic direction, phải lập **Script Visual Breakdown** cho toàn bộ script:

- danh sách nhân vật chính/phụ/quần chúng, tuổi, quan hệ, địa vị, mức độ nổi bật thị giác;
- đường cong ngoại hình của nhân vật chính theo thời gian;
- địa điểm lặp lại và địa điểm chỉ xuất hiện một lần;
- đạo cụ/vật chứng có vòng mở–đóng;
- thời gian, thời tiết, ánh sáng và motif màu theo chặng;
- cảnh cấm gợi cảm/không đùa/không trực diện;
- cảnh nhân vật phải vắng mặt hoặc chỉ hiện qua vật chứng;
- chuyển đổi trang phục/tóc/trang điểm và lý do chuyển;
- các cảnh có nguy cơ sai cao: đông người, tiệc, cưới, phố, mưa đêm, flashback, echo, vật chứng chữ.

Không bắt đầu gen khi chưa biết nhân vật nào xuất hiện ở đâu, mặc gì và thay đổi ra sao.

### 4.2 Character Anchor System

Mỗi nhân vật có ba lớp anchor:

1. **Identity anchor:** mặt, tuổi, dáng, chiều cao tương đối, nét nhận diện, mức đẹp so với nhân vật chính.
2. **State anchor:** trang phục, tóc, trang điểm, trang sức, giày, đạo cụ theo giai đoạn và ngữ cảnh.
3. **Relationship anchor:** đứng cạnh ai thì cao/thấp, gần/xa, ai nhìn ai, ai được ánh sáng ưu ái, ai bị đẩy ra rìa.

Nhân vật phụ cũng cần anchor hoặc ít nhất một thẻ khóa: tuổi, mặt bình thường/đặc biệt, trang phục, props và điều cấm. Với Làm Đĩ: chỉ Huyền đẹp nổi bật; người khác bình thường, trừ khi script cố ý yêu cầu khác.

Anchor phải có trạng thái duyệt: `candidate`, `owner-approved`, `superseded`. Khóa mới của owner phải ghi rõ thắng anchor cũ nào.

### 4.3 Costume Continuity Matrix

Mỗi cảnh có một hàng riêng, không chỉ theo giai đoạn:

| Trường | Phải khóa |
|---|---|
| Scene / Page | SC và PG |
| Ngữ cảnh | ở nhà, ra phố, tiếp khách, lễ/cưới, lao động, đèn đỏ, đời thường |
| Nhân vật | outfit code, màu/chất liệu, tóc, makeup, trang sức, giày |
| Đạo cụ | vật cầm tay, vật chứng, vật cấm xuất hiện |
| Trạng thái cơ thể | khô/ướt, mệt, son đậm/nhạt, bẩn/sạch, vừa đi mưa |
| Chuyển đổi | cảnh trước mặc gì, vì sao cảnh này đổi hoặc không đổi |

Nguyên tắc: **ngữ cảnh thắng giai đoạn**. Ví dụ Huyền giai đoạn đèn đỏ nhưng đi dạo đời thường thì không mặc áo đèn đỏ; ở nhà mặc áo cánh dù giai đoạn đó thường gắn với áo dài.

### 4.4 Location, Prop và Light Anchor

- Địa điểm lặp lại cần anchor riêng: nhà cha, nhà Kim, bếp, nhà trọ/đèn đỏ, phố Hà Nội, ga, hiệu sách.
- Đạo cụ kể chuyện cần anchor: vở, sổ nợ, mũ Quý, nhẫn, ghế trống, khăn tiền, áo trắng gấp.
- Mỗi chặng có palette và nguồn sáng chủ đạo; thay đổi ánh sáng phải có lý do kịch tính, không đổi ngẫu nhiên theo từng prompt.

### 4.5 Scene Visual Packet

Mỗi cảnh phải có packet trước khi viết prompt:

```text
Scene / Pages / T-ID:
Dramatic question:
Visual strategy: supplement / counterpoint / withhold
Characters present / absent / echo:
Age + relationship + power:
Location:
Time of day / season / weather:
Light source + direction + color temperature:
Costume state per character:
Hair / makeup / jewelry / shoes / props:
Action beats:
Evidence object:
Panel layout + emotional panel:
Camera: shot size, angle, position, lens feel
Blocking + gaze + distance:
Foreground / midground / background:
Negative space (không dải phụ đề đáy; tranh toàn khung, phụ đề overlay hậu kỳ):
Transition in / out:
Forbidden: text, UI, wrong character, wrong costume, modern objects, direct crying...
Reference images: style / identity / state / location / prop
Acceptance test:
```

Packet là nguồn sự thật. Prompt chỉ là bản dịch packet sang ngôn ngữ của công cụ gen.

### 4.6 Cinematic Direction Brief

Mỗi trang phải trả lời được:

- Mắt người xem vào đâu trước, đi đâu tiếp, dừng ở đâu?
- Ai có quyền trong khung và bằng chứng thị giác là gì?
- Điều gì bị giấu, bị cắt, chỉ thấy qua bóng/gương/vật chứng?
- Panel nào là turn, panel nào là hold?
- Ánh sáng kể điều gì mà thoại không nói?
- Nếu tắt tiếng, người xem hiểu thay đổi gì?
- Nếu bỏ nhân vật chính khỏi khung, cảnh còn kể được không? Nếu có, có nên withhold không?

Ưu tiên: qua vai, lưng/profile, tiền cảnh mờ, khung trong khung, gương, bóng, khoảng trống âm, nhân vật nhỏ trong không gian, cận tay/vật chứng, góc thấp/cao có lý do. Tránh pose ngang hàng nhìn máy, album cưới, minh họa từng câu thoại.

### 4.7 Prompt Assembly

Thứ tự lắp prompt:

1. Style reference và chất liệu.
2. Identity anchor của từng nhân vật.
3. State/costume anchor đúng cảnh.
4. Location/prop anchor.
5. Scene packet: thời gian, thời tiết, ánh sáng, hành động, quan hệ.
6. Cinematic grammar: panel, camera, blocking, depth, gaze, negative space.
7. Negative locks: sai người, sai áo, chữ/UI, vật hiện đại, trực diện khóc, người phụ quá đẹp.

Không dùng prompt ngắn kiểu “nhân vật + hành động + cinematic” cho cảnh quan trọng. Từ “cinematic” không thay thế quyết định đạo diễn.

### 4.8 Pilot và Review Gate

- Trước khi gen hàng loạt, gen pilot đại diện: mỗi giai đoạn trang phục, mỗi địa điểm chính, cảnh đông người, cảnh đêm/mưa, cảnh vật chứng.
- Owner duyệt pilot và anchor/state trước khi nhân rộng.
- Gen theo đợt nhỏ, review ngay contact sheet của đợt và so với anchor.
- Review độc lập theo 5 trục: đúng script/hành động; đúng danh tính; đúng trang phục/ngữ cảnh; điện ảnh; kỹ thuật master/crop.
- Critical sai người/sai hành động/sai hoàn cảnh: gen lại, không vá prompt mơ hồ.
- Chỉ đưa vào vidkit khi master, crop và reveal cue khớp nhau.

## 5. Áp dụng ngay cho Làm Đĩ

1. Giữ 9 bản Critical đã duyệt làm canonical.
2. Trước khi gen lại nhóm Major, lập costume/state matrix cho các trang còn sửa, đặc biệt PG02, PG24–PG28, PG32A/B, PG46–PG50, PG54, PG56, PG61–PG62.
3. Bổ sung thẻ anchor nhân vật phụ: bạn học, bạn tân thời/bạn cũ, khách, người hầu, bà chủ nhà trọ nếu khác bà chủ đèn đỏ.
4. Ghi rõ các khóa owner thắng tài liệu cũ:
   - Huyền luôn đẹp, kiêu kỳ, thanh tú, yêu kiều, phóng khoáng, mặt đời hơn, không tàn/hốc hác.
   - Chỉ Huyền đẹp nổi bật; người khác bình thường.
   - Ở nhà áo cánh/bà ba; áo dài khi ra phố, tiếp khách, lễ/cưới, đèn đỏ.
   - Bà chủ áo đen; chỉ Huyền mặc áo đèn đỏ đã chốt.
   - Giai đoạn sau tóc Huyền xõa, bỏ trang sức khi sa cơ; PG50 đời thường không trang điểm.
   - Không trực diện khóc; cảm xúc qua vật chứng, bóng, khoảng cách và im lặng.
5. Không gen lại toàn bộ 69 trang. Chỉ gen lại trang có defect Major/Critical hoặc trang owner muốn nâng chất lượng; trang PASS giữ nguyên để tránh phá hệ đã đạt.

## 6. Kết luận retro

Lỗi không nằm ở việc thiếu một câu prompt hay. Lỗi nằm ở chỗ hệ thống đạo diễn hình chưa có đủ **dữ liệu sản xuất** để giữ nhân vật, trang phục, thời gian, thời tiết, ánh sáng và quan hệ nhất quán qua 64 cảnh.

Bổ sung đúng hướng là biến đạo diễn hình ảnh thành quy trình:

**đọc toàn bộ script → lập visual bible → khóa anchor/state → viết scene packet → đạo diễn điện ảnh → gen pilot → review gate → nhân rộng.**

Đó là chuẩn cần đưa vào quy trình đạo diễn hình ảnh và dùng cho các video sau, không chỉ sửa riêng Làm Đĩ.
