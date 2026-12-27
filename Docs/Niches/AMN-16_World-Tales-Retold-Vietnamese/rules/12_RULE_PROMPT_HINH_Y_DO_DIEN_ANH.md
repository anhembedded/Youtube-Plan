# Rule 12 — Prompt hình theo ý đồ điện ảnh — AMN-16

> Owner chốt 2026-12-23: “Gen một bộ hình cho cảnh đó với tư duy ý đồ điện ảnh, không phải tư duy dùng hình miêu tả lại thoại.”
>
> Áp dụng cho mọi tập AMN-16, cả bản ngang và bản dọc. Rule này bổ sung cho `05_RULE_HINH_ANH_TINH_COMIC_PANEL.md`, `07_RULE_PHU_DE_PHIA_TREN_TRANH_CHE_UI.md`, `09_CHECKLIST_BAM_RULE_MAU.md` và `11_RULE_6_AGENT_TUAN_TU_CHECK_CHEO.md`. Khi có xung đột về cách nghĩ hình, ý đồ điện ảnh của rule này thắng cách minh họa nguyên văn câu thoại.

## 1. Nguyên tắc cốt lõi

Hình không phải phụ đề bằng tranh. Lời kể nói một lớp, hình phải kể thêm một lớp nữa.

Mỗi cảnh là **một shot điện ảnh có ý đồ thị giác riêng**. Shot phải cho khán giả cảm hoặc hiểu thêm ít nhất một điều mà câu thoại chưa nói thẳng:

- quan hệ quyền lực, khoảng cách tình cảm, sự cô độc, đe dọa, hy vọng hoặc mất mát;
- điều nhân vật đang giấu, đang né tránh, đang chờ đợi hoặc chưa dám làm;
- hậu quả sắp tới, dấu vết của quá khứ, sự thay đổi trong không gian;
- nhịp hài bằng phản ứng, khoảng lặng, vật thể đặt sai chỗ hoặc sự tương phản thị giác;
- một chi tiết đời sống làm thế giới trong truyện thật hơn, không chỉ làm nền.

Trước khi viết prompt, người làm hình phải trả lời được một câu:

> **Shot này muốn khán giả cảm thấy hoặc nhận ra điều gì ngoài nội dung câu thoại?**

Không trả lời được thì chưa được gen hình.

### 1.1. Ba lớp thông tin của một shot

1. **Lớp sự kiện:** ai đang ở đâu, việc gì đang xảy ra. Lớp này giữ truyện rõ ràng.
2. **Lớp cảm xúc/subtext:** nhân vật thật sự cảm thấy gì, quan hệ giữa họ ra sao, điều gì không được nói thành lời.
3. **Lớp điện ảnh:** góc máy, bố cục, ánh sáng, khoảng trống, tiền cảnh/hậu cảnh và đạo cụ làm hai lớp trên bật lên.

Chỉ có lớp sự kiện là minh họa thoại. Đủ ba lớp mới là shot điện ảnh.

### 1.2. Cấm

- Minh họa nguyên văn từng danh từ, động từ trong câu thoại.
- Nhân vật đứng giữa khung, nhìn thẳng máy, giơ tay hoặc há miệng chỉ để “diễn lại” câu đang đọc.
- Hai nhân vật đứng đối diện cân xứng như ảnh sân khấu trong mọi cảnh đối thoại.
- Lặp cùng một cỡ cảnh, góc máy, vị trí nhân vật và bố cục qua nhiều cảnh liên tiếp.
- Đặt mọi vật được nhắc trong thoại vào cùng một hình như một bản kiểm kê đạo cụ.
- Dùng biểu cảm cường điệu thay cho blocking, ánh sáng và quan hệ không gian.
- Gen hình trước khi có shot brief; gen nhiều biến thể rồi chọn hình “đẹp” nhưng không có ý đồ.
- Dùng inset, badge hoặc panel để chữa một shot chính yếu. Inset chỉ là điểm nhấn thị giác.
- Cắt hình ngang thành hình dọc, dán bảng neo lên nền mờ, dùng bảng neo làm hình cảnh.
- Chữ giả, biển hiệu đọc được, số, logo, watermark hoặc chữ cháy trong hình gốc.
- Để mặt, tay, vật phẩm khóa hoặc điểm punchline rơi vào vùng phụ đề/giao diện nền tảng.

## 2. Shot brief bắt buộc cho từng cảnh

Không có shot brief thì không gen. Shot brief nằm trong hồ sơ tập, cạnh mã cảnh và dòng lời tương ứng.

| Trường bắt buộc | Phải ghi rõ |
|---|---|
| Mã cảnh / dòng lời | Cảnh số mấy, đoạn lời nào, thời lượng dự kiến |
| Ý đồ/subtext | Khán giả cần cảm hoặc nhận ra điều gì ngoài câu thoại |
| Beat truyện | Setup, leo thang, punchline, phản ứng, callback, lặng, cao trào hay dư âm |
| Cỡ cảnh | Toàn cảnh, toàn trung, trung, trung cận, cận, cực cận chi tiết |
| Góc máy | Ngang tầm mắt, thấp, cao, qua vai, sau lưng, từ khe cửa, phản chiếu, nhìn qua vật tiền cảnh |
| Ống kính cảm nhận | Rộng để thấy không gian/cô độc; tiêu chuẩn để đời thường; dài để nén khoảng cách, cô lập nhân vật hoặc làm hậu cảnh đè lên |
| Bố cục | Điểm nhìn đầu tiên, đường dẫn mắt, cân bằng lệch, khung trong khung, đường chéo, khoảng trống có ý nghĩa |
| Tiền–trung–hậu cảnh | Mỗi lớp có vai trò gì; lớp nào che, dẫn mắt, tạo chiều sâu hoặc kể thêm thông tin |
| Blocking | Ai đứng/ngồi ở đâu, ai tiến, ai lùi, ai bị chặn, khoảng cách giữa các nhân vật |
| Eyeline | Nhân vật nhìn ai/vật gì; ai không nhìn ai; ánh mắt dẫn khán giả tới đâu |
| Ánh sáng/màu/thời gian | Nguồn sáng, hướng sáng, tương phản, màu chủ đạo, màu nhấn, giờ trong truyện |
| Đạo cụ kể chuyện | Vật nào mang ký ức, lời hứa, địa vị, nguy cơ hoặc callback; vật nào cố ý vắng mặt |
| Continuity | Neo nhân vật, trang phục, tóc, tuổi, vết thương, vật phẩm, trạng thái bối cảnh, hướng nhìn và vị trí đạo cụ |
| Chuyển động | Zoom vào/ra một chiều, lia cảm nhận, giữ tĩnh; điểm bắt đầu/kết thúc của khung |
| Cắt nối | Shot trước kết bằng gì, shot này mở bằng gì, shot sau nhận nhịp ra sao; tránh nhảy trục và lặp bố cục |
| Vùng an toàn | Vị trí phụ đề, header, inset/badge; vùng giao diện TikTok/Shorts phải né ở bản dọc |
| Prompt ngang | Prompt hoàn chỉnh cho khung 16:9 |
| Prompt dọc | Prompt thiết kế riêng cho khung 9:16, không ghi “crop từ ngang” |
| Negative prompt | Danh sách lỗi phải tránh của riêng cảnh |
| QC | Người kiểm, bằng chứng, lỗi phải gen lại hoặc được owner chấp nhận |

### 2.1. Mẫu shot brief ngắn

```md
### Cảnh 08 — [tên beat]
- Lời kể: [mã dòng / trích ngắn]
- Ý đồ/subtext: [điều hình kể thêm]
- Beat: [setup/punchline/phản ứng/lặng...]
- Shot: [cỡ cảnh], [góc máy], [ống kính cảm nhận]
- Bố cục: tiền cảnh [...] / trung cảnh [...] / hậu cảnh [...]
- Blocking/eyeline: [...]
- Ánh sáng/màu: [...]
- Đạo cụ kể chuyện: [...]
- Continuity khóa: [neo nhân vật + neo bối cảnh + trạng thái]
- Chuyển động/cắt nối: [...]
- Vùng an toàn ngang: [...]
- Vùng an toàn dọc: [...]
- Prompt ngang: [...]
- Prompt dọc: [...]
- Negative prompt: [...]
- QC: [ ] ý đồ rõ [ ] không lặp thoại [ ] không lặp bố cục [ ] đúng neo [ ] full-frame [ ] không chữ giả [ ] né phụ đề/UI
```

## 3. Tư duy chọn shot

### 3.1. Chọn cỡ cảnh theo cảm xúc, không theo độ dài câu

- **Toàn cảnh:** nhân vật nhỏ trong không gian, cô độc, bị hoàn cảnh nuốt, thế giới rộng hơn con người.
- **Toàn trung:** thấy quan hệ cơ thể với nhà cửa, đường đi, bàn ăn, ngưỡng cửa; hợp setup và thay đổi vị thế.
- **Trung cảnh:** đối thoại đời thường, hành động tay, khoảng cách xã hội.
- **Trung cận:** phản ứng, do dự, nén cảm xúc, punchline deadpan.
- **Cận mặt:** quyết định, nhận ra sự thật, nghẹn, sợ, xấu hổ; dùng ít để còn lực.
- **Cực cận chi tiết:** bàn tay, bát cơm, sợi dây, vết nứt, cánh cửa, vật còn lại sau biến cố. Chi tiết phải mang nghĩa, không chỉ “cho đẹp”.

Không dùng cận mặt chỉ vì câu thoại quan trọng. Đôi khi giữ nhân vật rất nhỏ trong khung trống đau hơn một khuôn mặt khóc lớn.

### 3.2. Góc máy phải có quan điểm

- **Ngang tầm mắt:** bình đẳng, đời thường, người kể đứng cùng phía khán giả.
- **Góc thấp:** nhân vật có uy, vật nuôi thành “ngôi sao”, đe dọa lớn dần; hài có thể đến từ sự trang trọng quá mức.
- **Góc cao:** nhân vật bị hoàn cảnh đè, nhỏ bé, mất quyền kiểm soát.
- **Qua vai:** khán giả đứng trong quan hệ, thấy người nghe quan trọng không kém người nói.
- **Sau lưng:** chờ đợi, rời đi, không dám đối diện, hướng về điều chưa tới.
- **Qua khe cửa/khung cửa sổ:** bị loại khỏi thế giới bên trong, nghe lén, nghèo khó, ranh giới xã hội.
- **Phản chiếu:** tự nhận ra, hai mặt của một con người, ký ức chồng lên hiện tại.
- **Tiền cảnh che một phần:** bí mật, nguy cơ, cảm giác bị quan sát; không che mặt/vật khóa vô cớ.

### 3.3. Bố cục kể chuyện

- Nhân vật lệch khung và khoảng trống lớn phía trước có thể kể chờ đợi, tương lai hoặc sự vắng mặt.
- Khoảng trống phía sau nhân vật có thể kể quá khứ, điều đã mất hoặc đường lui bị cắt.
- Hai nhân vật cùng khung nhưng bị bàn, cửa, cột, bóng tối hoặc vật tiền cảnh chia cắt là quan hệ đang rạn.
- Một vật nhỏ ở tiền cảnh, nhân vật mờ ở hậu cảnh có thể làm vật đó thành trung tâm cảm xúc.
- Đường chéo của mái nhà, bờ ruộng, cầu thang, bóng nắng dẫn mắt và tạo bất ổn.
- Khung trong khung nhấn mạnh bị giam, bị nhìn, bị xã hội đóng khung.
- Đối xứng chỉ dùng khi có ý đồ: nghi lễ, quyền lực, hài trang trọng, đối đầu hoặc sự trống rỗng lạnh.

### 3.4. Ánh sáng và màu

- Ghi nguồn sáng thật trong cảnh: cửa sổ, bếp lửa, đèn dầu, nắng trưa, chiều muộn, trăng, đèn sân khấu.
- Ánh sáng phải thay đổi theo beat: ấm khi còn hy vọng, lạnh/trống khi mất mát, tương phản mạnh khi nguy cơ.
- Màu nhấn chỉ xuất hiện có lý do: vật của nhân vật, ký ức, lời hứa, nguy hiểm, show meme.
- Không phủ cùng một lớp màu “cổ tích” lên mọi cảnh. Bi kịch cần không gian thở và màu rút dần.
- Mặt nhân vật vẫn đọc được trên điện thoại; tối có ý đồ không đồng nghĩa đen đặc, mất chi tiết.

### 3.5. Đạo cụ và sự vắng mặt

Đạo cụ tốt không cần được thoại gọi tên. Nó có thể:

- nhắc một lời hứa chưa thực hiện;
- cho thấy địa vị hoặc sự túng thiếu;
- giữ dấu vết của người vừa rời đi;
- tạo callback thị giác ở cảnh sau;
- làm punchline bằng vị trí, kích thước hoặc sự trang trọng không hợp hoàn cảnh.

Sự vắng mặt cũng là hình ảnh: chỗ nằm trống, bát ăn thừa, dây buộc còn đó mà vật nuôi đã mất, ghế không người ngồi. Khi truyện đau, đừng vội lấp khung bằng hành động mới.

### 3.6. Nhịp bộ hình toàn tập

- Lập bản đồ shot cho toàn tập trước khi gen hàng loạt: cỡ cảnh, góc máy, hướng nhìn, màu, độ sáng, vị trí nhân vật.
- Không để ba cảnh liên tiếp cùng một công thức nếu không có chủ ý lặp để tạo hài/callback.
- Sau một toàn cảnh, thường cần phản ứng hoặc chi tiết; sau nhiều cận, cần mở không gian để khán giả thở.
- Punchline cần setup thị giác trước đó và phản ứng/lặng sau đó. Không gen riêng một hình “hài” rời rạc.
- Cao trào bi cần giảm mật độ chi tiết, giảm màu nhấn, tăng khoảng trống và thời gian giữ hình.
- Hình cuối một đoạn nên để lại dư âm hoặc câu hỏi thị giác, không chỉ kết thúc hành động.

## 4. Khóa neo nhưng vẫn đổi shot

Neo khóa **danh tính**, không khóa **bố cục**.

### 4.1. Phần không được trôi

- Khuôn mặt, tuổi cảm nhận, dáng người, tóc, trang phục khóa, màu nhận diện, phụ kiện riêng.
- Vật phẩm khóa, vết thương, trạng thái cơ thể và trang phục theo thời điểm truyện.
- Kiến trúc, vật liệu, đồ đạc chính và địa lý của bối cảnh neo.
- Phong cách vẽ, độ chi tiết, bảng màu nền của tập.

### 4.2. Phần bắt buộc thay đổi theo ý đồ

- Cỡ cảnh, góc máy, khoảng cách máy, hướng nhìn.
- Vị trí nhân vật trong khung, tiền cảnh, hậu cảnh, khoảng trống.
- Nguồn sáng, thời gian, tương phản, màu nhấn.
- Hành động nhỏ, tư thế, quan hệ cơ thể với đạo cụ và người khác.
- Điểm bắt đầu/kết thúc zoom và cách cắt sang cảnh sau.

### 4.3. Cách viết khóa neo trong prompt

Mỗi prompt phải có ba khối riêng:

1. **Khóa nhân vật:** mô tả ngắn, nguyên văn ổn định từ hồ sơ neo; không thêm tính từ mới làm trôi mặt/trang phục.
2. **Khóa bối cảnh:** địa điểm, vật liệu, đồ đạc chính, thời gian và trạng thái; không đổi kiến trúc giữa các cảnh cùng nơi.
3. **Shot riêng của cảnh:** ý đồ, góc máy, bố cục, blocking, ánh sáng, đạo cụ và khoảng trống.

Không đưa bảng neo, nhãn tên, nhiều ô nhân vật hoặc mũi tên vào prompt hình cảnh. Bảng neo là tài liệu tham chiếu, không phải hình nguồn để dán vào khung.

## 5. Vùng an toàn ngang và dọc

### 5.1. Bản ngang 16:9

- Hình full-frame, không cột mờ, không card thu nhỏ.
- Phụ đề nằm vùng trên dưới header theo rule 07; không đặt mặt, mắt, tay khóa, đạo cụ punchline hoặc inset dưới phụ đề.
- Chừa vùng trời/tường/khoảng trống có kiểm soát cho phụ đề, nhưng khoảng trống vẫn phải thuộc bố cục điện ảnh.
- Inset khoảng 37,5% chiều ngang khi dùng, viền rõ, fade đúng dòng; badge ở phía đối diện, không đè inset/mặt/vật khóa.
- Zoom một chiều chậm; điểm cuối zoom không cắt mặt, tay hoặc đạo cụ quan trọng.

### 5.2. Bản dọc 9:16

- Thiết kế lại shot cho khung dọc, không cắt từ ngang.
- Né vùng tab/tìm kiếm phía trên, rail biểu tượng bên phải, caption và thanh tiến trình phía dưới của TikTok/Shorts.
- Dùng chiều cao để kể: tiền cảnh thấp, nhân vật trung cảnh, hậu cảnh cao; ngưỡng cửa, mái nhà, cầu thang, bóng đổ dọc.
- Không đặt mặt sát mép trên, không đặt đạo cụ khóa sát rail phải, không đặt punchline ở vùng caption dưới.
- Phụ đề vùng trên dưới header, không che mắt/mặt; inset/badge không tranh vùng với phụ đề và rail.
- Full màn hình thật, không nền mờ, không thẻ chứa hình ngang, không bảng neo dán lên card.


## 6. Mẫu prompt gen hình

Prompt phải viết như chỉ đạo quay một shot, không viết như tóm tắt câu thoại. Thứ tự ưu tiên: **ý đồ → shot/bố cục → blocking → ánh sáng → khóa neo → vùng an toàn → giới hạn kỹ thuật**.

### 6.1. Mẫu prompt ngang 16:9

```text
Cinematic storybook illustration, full-frame 16:9 scene, [ý đồ/subtext của shot].
[Shot size] from [camera angle], [lens feeling], [composition and visual path].
Foreground: [lớp tiền cảnh và vai trò]. Midground: [nhân vật, blocking, eyeline].
Background: [không gian, thông tin kể thêm, khoảng trống].
Lighting: [nguồn sáng thật], [hướng sáng], [tương phản], [bảng màu và màu nhấn].
Story prop: [đạo cụ/chi tiết mang nghĩa hoặc sự vắng mặt có ý đồ].
Character lock: [mô tả neo nguyên văn của từng nhân vật].
Setting lock: [neo bối cảnh, vật liệu, đồ đạc chính, thời gian, trạng thái].
Keep faces, hands and the key prop clear of the upper subtitle zone.
No readable text, no signs, no numbers, no logo, no watermark, no speech bubble,
no character sheet, no labels, no arrows, no panel border, no pillar blur.
```

### 6.2. Mẫu prompt dọc 9:16

```text
Cinematic storybook illustration, full-frame vertical 9:16 scene designed for vertical framing,
[ý đồ/subtext của shot]. [Shot size] from [camera angle], [lens feeling].
Use the vertical depth: foreground [chi tiết thấp gần máy], midground [nhân vật/blocking/eyeline],
background [kiến trúc/khoảng trống phía trên kể thêm điều gì].
Lighting: [nguồn sáng thật], [hướng sáng], [tương phản], [bảng màu và màu nhấn].
Story prop: [đạo cụ/chi tiết mang nghĩa hoặc sự vắng mặt có ý đồ].
Character lock: [mô tả neo nguyên văn của từng nhân vật].
Setting lock: [neo bối cảnh, vật liệu, đồ đạc chính, thời gian, trạng thái].
Keep the face and key prop away from the top interface, right-side action rail,
bottom caption/progress zone and upper subtitle zone.
No readable text, no signs, no numbers, no logo, no watermark, no speech bubble,
no character sheet, no labels, no arrows, no card, no blurred background fill.
```

### 6.3. Negative prompt dùng chung

```text
literal dialogue illustration, characters posing for the camera, symmetrical stage blocking,
repeated medium shot, flat frontal composition, random props mentioned only in narration,
exaggerated facial expression without story cause, inconsistent face, changed costume,
extra fingers, deformed hands, duplicated character, modern objects in a period scene,
readable text, fake letters, numbers, logo, watermark, speech bubble, caption,
character sheet, contact sheet, labels, arrows, panel border, pillar blur, card layout,
face covered by subtitle zone, key prop at the frame edge, cluttered background
```

Negative prompt phải bổ sung lỗi riêng của cảnh: sai tuổi, sai trang phục, thêm người, đổi kiến trúc, vật hiện đại, ánh sáng sai thời gian, đạo cụ khóa biến mất hoặc nhân vật nhìn sai hướng.

### 6.4. Cách biến câu thoại thành shot

1. Gạch bỏ danh từ/động từ chỉ cần nghe, không cần thấy.
2. Tìm điều nhân vật không nói: xấu hổ, tự hào, sợ, hy vọng, né tránh, mất mát.
3. Chọn một quan hệ thị giác: gần/xa, cao/thấp, sáng/tối, trong/ngoài, đầy/trống, bị chặn/tự do.
4. Chọn đạo cụ hoặc khoảng trống mang quan hệ đó.
5. Chọn cỡ cảnh/góc máy làm quan hệ đó rõ nhất.
6. Kiểm tra shot trước/sau để không lặp công thức.
7. Viết prompt theo shot brief, không chép nguyên câu thoại vào prompt.

## 7. Ví dụ sai → sửa

### 7.1. Đối thoại thường

**Thoại:** “Ông giáo cười: Chó thôi mà. Lão Hạc đáp: Cậu nghe thấy, cậu buồn đấy.”

**Sai — miêu tả lại thoại:**

> Ông giáo đứng bên trái cười và chỉ vào con chó; Lão Hạc đứng bên phải buồn; con chó ngồi giữa hai người nhìn máy.

Lỗi: ba chủ thể xếp hàng minh họa câu, không có quan hệ, không có punchline thị giác.

**Đúng — shot điện ảnh:**

> Trung cận qua vai Ông giáo, vai và một phần nụ cười của ông mờ ở tiền cảnh trái. Cậu Vàng ở trung cảnh, không nhìn Ông giáo mà nhìn thẳng về phía máy với vẻ nghiêm trang quá mức. Lão Hạc ở hậu cảnh phải, tay vẫn đặt nhẹ trên đầu Cậu Vàng, mắt nhìn Ông giáo. Khoảng sân trống phía sau làm khoảnh khắc lặng hơn. Ánh chiều ấm, màu vàng của Cậu Vàng là điểm nhấn duy nhất. Giữ mặt Cậu Vàng và tay Lão Hạc ngoài vùng phụ đề phía trên.

Ý đồ: khán giả đứng vào vị trí người vừa lỡ lời; hài nằm ở ánh nhìn của Cậu Vàng và sự nghiêm túc của Lão Hạc, không nằm ở biểu cảm phóng đại.

### 7.2. Nghèo khó

**Thoại:** “Nhà lão chẳng còn gì đáng giá.”

**Sai:** Lão Hạc đứng giữa nhà, xung quanh bày mọi đồ vật cũ để chứng minh nhà nghèo.

**Đúng:** Toàn cảnh từ ngoài sân nhìn qua khung cửa thấp. Căn nhà chiếm phần lớn khung nhưng gần như trống; Lão Hạc nhỏ ở góc tối, một vệt nắng hẹp chạm vào chiếc ghế trống và bát ăn đã rửa sạch. Không bày thêm đạo cụ. Khoảng trống trong nhà lớn hơn con người.

Ý đồ: sự thiếu thốn được cảm bằng không gian trống và trật tự lặng lẽ, không biến nghèo khó thành cảnh trưng bày.

### 7.3. Quyết định đau

**Thoại:** “Lão quyết định bán Cậu Vàng.”

**Sai:** Lão Hạc cầm dây dắt Cậu Vàng, mặt khóc lớn, người mua đứng cạnh cầm tiền.

**Đúng:** Cực cận bàn tay già đặt cạnh sợi dây buộc đã sờn trên nền đất; Cậu Vàng mờ ở hậu cảnh, vẫn nhìn về phía nhà. Lão Hạc không xuất hiện toàn thân. Ánh sáng lạnh dần, một mảng nắng ấm còn sót trên lưng Cậu Vàng. Giữ sợi dây ở trung tâm thấp của khung, chừa khoảng trống phía trên cho phụ đề.

Ý đồ: quyết định nằm ở bàn tay không nỡ cầm dây; khán giả hiểu mất mát trước khi nghe giải thích.

### 7.4. Hài tình huống

**Thoại:** “Cậu Vàng được ăn suất cơm như một thành viên trong nhà.”

**Sai:** Cậu Vàng ngồi trước bát cơm đầy, Lão Hạc cười, Ông giáo giơ ngón tay cái.

**Đúng:** Góc thấp ngang mặt bàn tre. Bát cơm của Cậu Vàng ở tiền cảnh, được đặt ngay ngắn như một suất ăn chính thức; Cậu Vàng ngồi thẳng ở trung cảnh, ánh mắt nghiêm trang. Lão Hạc và Ông giáo nhỏ hơn ở hai phía hậu cảnh, bị bố cục biến thành người phục vụ cho “nhân vật chính”. Ánh bếp ấm, không thêm chữ hay biểu tượng hài.

Ý đồ: hài đến từ địa vị thị giác bị đảo ngược, đúng callback suất cơm, không cần nhân vật làm mặt hề.

## 8. Ví dụ áp dụng Lão Hạc

### 8.1. Hook mở đầu

- **Ý đồ:** Ông giáo tưởng mình đang đùa, nhưng khán giả nhận ra Cậu Vàng là một thành viên gia đình.
- **Shot:** qua vai Ông giáo, Cậu Vàng nhìn thẳng máy, Lão Hạc ở hậu cảnh giữ tay trên đầu Cậu Vàng.
- **Ánh sáng:** chiều ấm, sân làng yên; màu vàng của Cậu Vàng nổi hơn nền nâu xám.
- **Cắt nối:** giữ lặng sau punchline rồi mới chuyển sang giới thiệu tác phẩm; không chèn badge giải thích câu đùa.

### 8.2. Suất cơm và phân công trong nhà

- **Ý đồ:** Cậu Vàng có địa vị thật trong nhà, Lão Hạc tự hạ phần mình xuống.
- **Shot:** góc thấp ngang bàn, bát của Cậu Vàng tiền cảnh; phần ăn của Lão Hạc nhỏ và ở rìa khung.
- **Blocking:** Cậu Vàng ở trục giữa, hai người lớn lệch hai bên; eyeline của Lão Hạc hướng về Cậu Vàng, Ông giáo nhìn cảnh đó rồi mới nhìn khán giả.
- **Callback:** các cảnh sau lặp vị trí bát/suất cơm với thay đổi nhỏ, không lặp nguyên bố cục.

### 8.3. Show Cậu Vàng sau cảnh 27

- **Ý đồ:** một khoảnh khắc tưởng tượng rực rỡ, trang trọng quá mức, tương phản với đời sống túng thiếu.
- **Shot:** góc thấp, Cậu Vàng như ngôi sao ở trung tâm; tiền cảnh là mép bàn tre/thảm đỏ tưởng tượng, hậu cảnh sân nhà mờ dần thành ánh đèn.
- **Giới hạn:** show là tưởng tượng/meme, không đổi neo Cậu Vàng, không biến Lão Hạc thành hề, không dùng nhạc/chữ có bản quyền.
- **Cắt nối:** vào show bằng một chi tiết thật như bát cơm hoặc ánh mắt; ra show trở lại đúng không gian nhà, ánh sáng đời thường.

### 8.4. Sau khi bán Cậu Vàng

- **Ý đồ:** nhà vẫn nguyên hình dạng nhưng mất trung tâm tình cảm.
- **Shot:** lặp một bố cục quen thuộc ở nửa đầu nhưng bỏ Cậu Vàng khỏi vị trí trung tâm; bát/chỗ nằm/dây buộc còn lại ở tiền cảnh.
- **Ánh sáng/màu:** rút màu vàng ấm, tăng khoảng trống xám/nâu, giữ hình lâu hơn.
- **Cấm:** badge meme, biểu tượng hài, inset giải thích nỗi buồn.

### 8.5. Đoạn cuối bi kịch

- **Ý đồ:** dư âm và sự vắng mặt, không phô bày đau đớn.
- **Shot:** toàn cảnh nhà/sân trống, nhân vật nhỏ hoặc ngoài khung; một đạo cụ quen thuộc còn lại trong vệt sáng cuối.
- **Chuyển động:** zoom rất chậm hoặc giữ tĩnh; không cắt nhanh, không inset, không badge.
- **Tôn trọng:** không đặc tả thân thể, không biến cái chết thành hình giật gân, không meme.

## 9. Inset và badge trong tư duy điện ảnh

- Shot chính phải tự kể được cảnh. Inset không được dùng để vá shot chính thiếu ý đồ.
- Inset chỉ xuất hiện khi chi tiết nhỏ mang thông tin/cảm xúc mà shot chính không đọc được trên điện thoại: vết sờn của dây, bát cơm, bàn tay, vật hứa hẹn, dấu vết còn lại.
- Inset phải là hình vẽ riêng, không crop từ shot chính, không bảng neo, không chữ giả.
- Badge meme chỉ dùng ở nửa hài, đúng beat, không giải thích punchline và cắt hẳn từ đoạn bi theo rule tập.
- Inset/badge không che mặt, tay, đạo cụ khóa, eyeline hoặc điểm nhìn đầu tiên của shot.
- Nếu bỏ inset mà cảnh vẫn rõ và mạnh hơn, bỏ inset.

## 10. Quy trình làm bộ hình một tập

1. **Đọc rule:** mục lục rule, rule 05, 07, 09, 11 và rule 12 này; ghi ngày/giờ đọc vào hồ sơ tập.
2. **Khóa neo:** nhân vật, bối cảnh, đạo cụ, trạng thái; duyệt một bảng neo mẫu trước khi nhân rộng.
3. **Lập bản đồ shot toàn tập:** ý đồ, cỡ cảnh, góc máy, màu, ánh sáng, vị trí nhân vật, đạo cụ callback cho từng cảnh.
4. **Kiểm tra nhịp thị giác:** tìm cảnh lặp bố cục, đoạn thiếu phản ứng, đoạn quá nhiều cận, đoạn bi còn màu/badge hài.
5. **Duyệt mẫu:** một cảnh hài, một cảnh chuyển tông, một cảnh bi; mỗi cảnh đủ ngang và dọc. Owner duyệt mẫu trước khi gen toàn bộ.
6. **Gen theo shot brief:** mỗi cảnh một hình riêng; lưu prompt, negative prompt, mã neo và phiên bản hình.
7. **QC từng hình:** đối chiếu shot brief, neo, vùng an toàn và continuity.
8. **QC bộ hình:** xem contact sheet theo thứ tự truyện để bắt lặp góc/bố cục, trôi màu, nhảy trục, mất callback.
9. **Dựng test:** kiểm hình với giọng thật, phụ đề, inset/badge, zoom và giao diện nền tảng ở kích thước điện thoại.
10. **QC độc lập:** tối thiểu hai vòng; lỗi quay về đúng cảnh/shot brief, gen lại rồi QC lại.

## 11. Checklist QC từng cảnh

Tick kèm bằng chứng: file hình, shot brief, timestamp test hoặc khung hình kiểm tra. Tick miệng không tính.

- [ ] Ý đồ/subtext ghi rõ và nhìn hình là cảm được, không cần đọc lại thoại mới hiểu dụng ý.
- [ ] Hình kể thêm thông tin/cảm xúc ngoài câu thoại; không minh họa nguyên văn.
- [ ] Cỡ cảnh và góc máy có lý do; không mặc định trung cảnh ngang tầm mắt.
- [ ] Tiền–trung–hậu cảnh có vai trò; không nền phẳng hoặc đạo cụ bày kiểm kê.
- [ ] Blocking và eyeline rõ quan hệ; nhân vật không đứng xếp hàng nhìn máy vô cớ.
- [ ] Ánh sáng có nguồn thật, đúng thời gian và beat; màu nhấn có lý do.
- [ ] Đạo cụ/sự vắng mặt mang nghĩa hoặc callback; không vật thừa làm loãng shot.
- [ ] Đúng neo nhân vật/bối cảnh, trang phục, tuổi, vật phẩm và trạng thái continuity.
- [ ] Full-frame, đúng tỉ lệ, đủ nét ở kích thước giao; không cột mờ/card/bảng neo.
- [ ] Không chữ giả, biển hiệu đọc được, số, logo, watermark, bong bóng thoại.
- [ ] Mặt, tay, đạo cụ khóa và punchline không bị phụ đề/header/inset/badge che.
- [ ] Bản dọc thiết kế riêng, né tab/tìm kiếm trên, rail phải, caption/progress dưới.
- [ ] Zoom/cắt nối không cắt mặt/tay/vật khóa, không nhảy trục vô cớ.
- [ ] Inset/badge là điểm nhấn thị giác, không thay shot chính và không giải thích punchline.

## 12. Checklist QC bộ hình toàn tập

- [ ] Bản đồ shot toàn tập đã lập trước khi gen hàng loạt.
- [ ] Không ba cảnh liên tiếp lặp cùng cỡ cảnh/góc máy/bố cục nếu không có chủ ý callback.
- [ ] Có đủ toàn cảnh, phản ứng, chi tiết và khoảng lặng; nhịp hình không đều đều gây ngủ.
- [ ] Hài nằm ở tình huống, blocking, phản ứng và callback; không dựa vào mặt hề/badge rời.
- [ ] Sau điểm ngoặt bi, màu/badge/meme giảm đúng đường cong; đoạn cuối không hài.
- [ ] Callback thị giác thay đổi theo truyện, đặc biệt đạo cụ/chỗ trống sau biến cố.
- [ ] Màu và ánh sáng chuyển tông có chủ ý, không phủ một lớp màu giống nhau mọi cảnh.
- [ ] Neo nhân vật/bối cảnh không trôi khi đổi shot; trang phục/vật phẩm/trạng thái khớp thời điểm.
- [ ] Ngang và dọc cùng ý đồ nhưng bố cục riêng; dọc không phải bản cắt từ ngang.
- [ ] Xem test ở kích thước điện thoại với phụ đề và giao diện nền tảng; không che nội dung khóa.
- [ ] QC độc lập tối thiểu hai vòng, lỗi đã gen lại và kiểm lại trên file mới.
- [ ] Checklist đã tick kèm bằng chứng được gửi cùng video/gói giao.

## 13. Điều kiện FAIL phải gen lại

Một hình FAIL và không được đưa vào bản dựng nếu có bất kỳ lỗi nào sau đây:

- chỉ minh họa lại câu thoại, không có subtext;
- nhân vật sai neo, sai tuổi, sai trang phục hoặc thêm người/vật không có trong truyện;
- bố cục lặp máy móc với cảnh trước mà không có chủ ý;
- mặt/tay/đạo cụ khóa bị phụ đề, inset, badge hoặc giao diện nền tảng che;
- chữ giả, logo, watermark, bảng neo, nhãn, mũi tên hoặc panel lọt vào hình;
- bản dọc là hình ngang bị cắt, hình nhỏ dán card hoặc nền mờ;
- ánh sáng/màu phá beat, đặc biệt hài/badge lọt vào đoạn bi;
- inset thay thế shot chính hoặc giải thích punchline;
- hình đẹp nhưng sai ý đồ shot brief.

Không “cứu” hình FAIL bằng crop mạnh, che chữ, thêm badge hoặc kéo dài thời gian giữ hình. Sửa shot brief nếu ý đồ sai; gen lại nếu hình thực thi sai ý đồ.

## 14. Hồ sơ phải lưu

Mỗi tập lưu cùng source:

- bản đồ shot toàn tập;
- shot brief từng cảnh;
- prompt ngang, prompt dọc và negative prompt đã dùng;
- mã neo nhân vật/bối cảnh/đạo cụ;
- file hình gốc từng cảnh, phiên bản được chọn và phiên bản bị loại;
- contact sheet theo thứ tự truyện;
- checklist QC từng cảnh/bộ hình đã tick kèm bằng chứng;
- quyết định ngoại lệ của owner, nguyên văn và ngày, nếu có.

Rule này không thay thế neo, inset, phụ đề, chống nội dung dùng lại hay QC độc lập. Nó khóa cách nghĩ trước khi gen: **hình phải là điện ảnh, không phải thoại được vẽ lại**.
