# Làm Đĩ — Script Revision 2026-12-24 (cảnh 01–22, toàn phim)

## QUY ƯỚC VOICE / DIRECTION — BẮT BUỘC KHI GEN

- **VOICE duy nhất được gen:** dòng có mã `Txxx · NGƯỜI NÓI · nghỉ 0,45 s` và ngay sau đó là block trích dẫn bắt đầu bằng dấu trích dẫn. Parser voice chỉ được trích đúng các block trích dẫn nằm dưới dòng mã Txxx; phần mã T, tên người nói và ghi nghỉ giây nằm ngoài block trích dẫn, tuyệt đối không đọc thành tiếng.
- **KHÔNG ĐỌC:** mọi block ngoặc vuông đều bắt đầu đúng `[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH <số> s · KHÔNG VOICE:` và tuyệt đối không đưa vào voice list, không gen voice, không đọc thành tiếng. Timeline AI bắt buộc tạo visual beat riêng đúng số giây ghi trong block, chạy AMB/FOLEY/SFX suốt beat, không gộp hình vào câu thoại trước/sau và không bỏ beat vì không có lời.
- Mọi âm thanh chỉ nằm trong block không đọc. Không dùng block trích dẫn cho âm thanh.
- Cảm xúc, tâm lý, gợi tình, tình tiết quan trọng khán giả cần nghe phải nằm trong VOICE của NGƯỜI DẪN hoặc thoại nhân vật. Ngoặc vuông chỉ chứa camera/hành động ngắn, ambience, Foley, nhạc có nguồn, khoảng lặng và chuyển cảnh.
- Ambience là bed theo địa điểm chạy qua cut, không chỉ establishing 2–4 giây. Nguồn âm nhìn thấy phải nghe thấy. Vùng lặng vẫn còn room tone rất nhẹ, trừ trang giấy trắng/màn đen ngắn. Âm thanh duck dưới thoại; gain sản xuất theo LUFS đo thật.
- **Phạm vi sync:** cảnh 01–22 đã sync và renumber liên tục T001–T348, gồm khung cuối, epilogue và credits. T347 câu hỏi khán giả dùng bản dài owner chốt ngày 2026-12-24. Đây là file làm việc, chưa sửa script repo canonical, chưa gen voice/hình, chưa push, chưa merge.
- **Chiến lược phát hành/kiếm tiền owner chốt 2026-12-24:** giữ nguyên nghệ thuật và gợi tình tinh tế trong script, chấp nhận video có thể bị giới hạn quảng cáo. Kênh mới ưu tiên khán giả, giờ xem, subscriber, niềm tin và định vị Nathan Không Ngây Thơ hơn quảng cáo của riêng video flagship này. Vẫn phải tránh age restriction/strike/kéo sai khán giả bằng đóng gói reach-safe: title văn học/nhân vật lên trước, thumbnail nhật ký/sổ nợ/nhẫn rộng/cánh cửa thay vì cơ thể sexualized, 30 giây đầu sạch, hình cảnh nóng bằng bóng/gương/tay/vật chứng không zoom ngực/eo/hông hay áo sheer focal, voice không rên/thở gợi dục, description nêu ngữ cảnh văn học Vũ Trọng Phụng 1936, khai self-certification trung thực và request human review nếu bị giới hạn.
- **Ghi nghỉ giây:** thoại thường qua lại nhanh 0,35–0,45 s; thoại đau/chậm và người dẫn chuyển ý 0,65–0,85 s; hook cuối cảnh 1,2–1,6 s; khoảng lặng đau đặc biệt 2,0–3,0 s dùng tiết chế. Ghi nghỉ là nhịp dự kiến cho voice/timeline, chưa phải thời lượng voice thật.
- **Nghỉ chuyển cảnh/chương:** ghi nghỉ sau T là toàn bộ khoảng lặng voice sau câu đó trước T kế, không cộng thêm nghỉ đầu cảnh riêng. Hook cuối cảnh 1,20–1,60 s; chuyển chương lớn/mốc đời 1,60–2,00 s chỉ khi thật cần; chuyển nhỏ cùng mạch 0,85–1,20 s; montage nén thời gian 0,45–0,65 s giữa các beat. Establishing hình, trang giấy trắng/màn đen giữ hình và J/L-cut ambience phải nằm trong khoảng nghỉ ấy, không cộng dồn thành khoảng chết; ambience cảnh mới vào trước hình (J-cut) hoặc ambience cảnh cũ kéo qua cut (L-cut) thì tai đã được dẫn, không kéo dài nghỉ thêm. Câu đầu cảnh mới vào hành động/thoại rủi ro sớm; nhảy thời gian lớn phải rõ mốc trong VOICE/montage, không trông cậy khoảng lặng dài.
- **Nguyên tắc cảnh nóng:** cảnh 06 đêm mưa với Lưu là cảnh nóng chi tiết của phần đầu. Trong cụm Kim/Tân chỉ ô tô cánh đồng ở cảnh 11 là cảnh nóng chi tiết; Kim nửa đời nửa đoạn, sex-appeal tủ gương và picnic đồi cỏ nói sơ, gợi nhẹ, trọng tâm là tâm lý Huyền sau đó.
- **Tên gọi:** sổ nợ ghi alias **Hồng**. **Duyên** là cô gái mới riêng ở làng chơi, không phải alias của Huyền. Vật chứng của Huyền là cuốn nhật ký. Địa điểm gọi là phố đèn đỏ hoặc ngôi nhà ở phố đèn đỏ.
- **Motif khóa:** cánh cửa buồng/phòng/cổng/rèm, thơ tám khổ của Quý, giày cao gót đầu tiên mòn gót, khăn tay tiền rồi rỗng, áo trắng, sách của Lưu, nhật ký giữ tên thật, đôi vòng và cái kiềng hồi môn, vòng ngọc bị bà chủ giữ làm tin, sổ nợ bút chì tên Hồng, gương, nhẫn cưới rộng, đồng hồ mười giờ.

---

## Cảnh 01 — Mở khung — gặp lại

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 4 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Mở thẳng trong phòng đèn đỏ. Cửa mở, ánh đỏ tràn vào; Huyền áo dài ôm eo, son đỏ, tóc đen dài xõa, mắt khô nhìn thẳng. Cuốn nhật ký trên bàn. Quý đứng chết lặng, chiếc mũ rơi xuống sàn | AMB: room tone ngôi nhà ở phố đèn đỏ, tiếng hát xa qua vách, phố đêm ngoài cửa | FOLEY: cửa mở, mũ rơi chạm gạch, nhật ký đặt xuống bàn]

- **T001 · NGƯỜI DẪN · nghỉ 1,00 s**
  > Đừng kết tội em khi chưa đọc hết.

- **T001.01 · NGƯỜI DẪN · nghỉ 0,45 s**
  > Đó là câu đầu tiên Huyền nói với chúng tôi, trong căn phòng ngập ánh đèn đỏ, áo dài ôm eo, son đỏ, ánh mắt khô và thẳng đến mức Quý đánh rơi cả chiếc mũ.

- **T002 · NGƯỜI DẪN · nghỉ 0,60 s**
  > Đây là cuốn nhật ký của một cô gái nhà lành, viết khi đã trở thành gái bán hoa giữa khu phố đèn đỏ Hà Nội. Và khi đọc đến trang cuối, có lẽ bạn sẽ không còn hỏi Huyền đã sai ở đâu, mà phải tự hỏi: Vì sao một cô gái được dạy phải sống tử tế, cuối cùng lại chẳng được cuộc đời đối xử tử tế?

- **T003 · QUÝ · nghỉ 0,45 s**
  > Huyền?

- **T004 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Người đứng dưới ánh đèn đỏ là Huyền — con gái ông phán, Nàng Thơ của cả trường năm nào. Hà Nội những năm một chín ba mươi, thời Pháp thuộc.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 3 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Giữ cận mặt Huyền một nhịp, rồi hình tối dần thành màn đen. Chỉ còn tiếng hát xa tắt dần và room tone. Trên nền đen hiện rất nhỏ: LÀM ĐĨ. Giữ đen đủ lâu để khán giả hiểu phim bắt đầu từ đây. Tiếng chén đũa trong nhà người kể vào trước hình bằng J-cut]

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 3 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Một giờ trước. Nhà người kể buổi tối, mâm cơm vừa dọn, Quý ngồi trước chén nước nóng | AMB: room tone nhà buổi tối, chén đũa dưới bếp, phố Hà Nội xa | FOLEY: ghế dịch, chén đặt xuống bàn, bếp lửa lách tách xa]

- **T005 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Một giờ trước, Quý còn ngồi trong nhà tôi. Anh là bạn học cũ, nay dạy học tận thượng du, đã có vợ con, về Hà Nội ít hôm. Tôi bỏ học sớm, đi viết báo. Ăn cơm xong, tôi rủ anh ra phố đèn đỏ một vòng.

- **T005.01 · NGƯỜI DẪN · [Hài, có cười nhẹ] · nghỉ 0,65 s**
  > Quý nhìn tôi như tôi vừa rủ anh đi đốt trường học.

- **T007 · NGƯỜI DẪN · [Giọng hài] · nghỉ 0,65 s**
  > Quý gật đầu cái rụp. Còn tôi thì muốn xem Hà Nội về đêm đang sống thế nào để viết.

- **T007.01 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Hai đứa đi qua mấy con phố tối, đến trước một ngôi nhà có ánh đèn đỏ hắt ra cửa.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 3 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Phố đèn đỏ ban đêm, hai người dừng trước cổng, nhạc và tiếng hát vọng ra từ trong nhà; người kể gõ cửa, Quý đứng lùi lại nửa bước | AMB: phố đêm, xe kéo xa, nhạc muffled trong nhà | FOLEY: then cổng mở, giày bước trên gạch]

- **T009 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Bà chủ dẫn chúng tôi vào một căn phòng nhỏ rồi khép cửa. Trên bàn có chai rượu, ba chiếc ly và một chiếc ghế trống. Chúng tôi ngồi chờ. Ngoài hành lang, tiếng guốc đi qua, rồi dừng lại sau cánh cửa.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 6 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Phòng nhỏ ánh đỏ, khói thuốc lơ lửng, rèm cửa lay nhẹ. Quý đặt mũ lên gối, hai tay giữ chặt vành mũ; người kể rót rượu nhưng chưa uống. Camera lia chậm qua ba chiếc ly và chiếc ghế trống đối diện, rồi dừng ở cánh cửa khép | AMB: room tone phòng kín, tiếng hát và đàn từ phòng bên vọng qua vách, mưa rất nhẹ ngoài hiên | FOLEY: then cửa khép, ghế gỗ dịch trên gạch, rượu rót vào ly, guốc bước ngoài hành lang rồi dừng | LẶNG: giữ cánh cửa khép một nhịp]

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 6 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Cửa mở chậm. Bóng người con gái đổ dài trên nền gạch, rồi tà áo dài đỏ sẫm, bàn tay giữ mép cửa, cuối cùng mới đến khuôn mặt: tóc đen dài xõa, son đỏ, mắt khô mà mệt. Cô nhìn thẳng vào Quý. Quý đứng bật dậy, chiếc mũ rơi xuống sàn, không ai cúi nhặt | AMB: tiếng hát phòng bên xa dần, room tone phòng đèn đỏ | FOLEY: bản lề cửa, guốc bước vào phòng, mũ rơi chạm gạch, ly rượu khẽ rung | LẶNG: giữ hai người nhìn nhau]

- **T009.01 · QUÝ · nghỉ 0,85 s**
  > Huyền!

- **T009.02 · QUÝ · nghỉ 0,65 s**
  > Là em thật sao? Sao em lại ở chỗ này?

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 3 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Cận mặt cô gái dưới ánh đỏ, một bên mặt sáng, một bên chìm trong bóng. Cô nhìn Quý một lúc, khóe môi nhếch lên thành một nụ cười rất mệt | AMB: room tone, tiếng hát xa qua vách | FOLEY: giọt nước ngoài hiên, ly rượu đặt xuống rất nhẹ]

- **T010 · HUYỀN · nghỉ 0,65 s**
  > Phấn son dày thế này mà anh vẫn nhận ra. Ngày xưa, anh nhìn em cũng kỹ như thế.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 3 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Quý cúi xuống chiếc mũ dưới sàn, rồi lại ngẩng lên. Anh bước nửa bước về phía cô rồi dừng lại, hai tay buông thõng | AMB: room tone phòng đèn đỏ, mưa nhẹ ngoài hiên | LẶNG: giữ khoảng cách giữa hai người]

- **T010.01 · QUÝ · nghỉ 0,85 s**
  > Ai đã đẩy em ra nông nỗi này?

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 4 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Cô không đáp ngay. Nụ cười tắt dần. Cô quay vào trong, bóng áo dài đỏ khuất sau rèm cửa; chỉ còn Quý đứng giữa phòng và chiếc mũ nằm dưới sàn | AMB: tiếng guốc xa dần sau rèm, tiếng hát phòng bên vọng qua vách | FOLEY: rèm cửa lay, guốc bước trên gạch, ngăn kéo mở rất khẽ | LẶNG: chờ cô trở ra]

- **T011 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Quý hỏi như thể đời một người chỉ cần tìm ra một thủ phạm là xong. Cô không đáp. Lát sau, cô trở ra với một cuốn nhật ký đã sờn gáy, đặt nó trước mặt tôi.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 4 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Cô trở ra, ngồi xuống chiếc ghế trống, đặt cuốn nhật ký sờn gáy lên bàn trước mặt người kể. Tay cô rời bìa sách rất chậm. Quý vẫn đứng, nhìn cuốn nhật ký rồi nhìn cô | AMB: room tone, tiếng hát rất xa qua vách | FOLEY: ghế dịch nhẹ, nhật ký trượt trên mặt bàn, trang giấy sột soạt]

- **T011.01 · HUYỀN · nghỉ 0,85 s**
  > Muốn biết vì sao, thì đọc từ đầu. Đừng cắt lấy đoạn giữa rồi kết tội em.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 3 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Huyền nhìn thẳng vào người kể, rồi quay sang Quý. Không ai trả lời. Cuốn nhật ký nằm giữa bàn, dưới ánh đèn đỏ | AMB: room tone, tiếng hát rất xa qua vách | LẶNG: giữ ánh nhìn của Huyền]

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 2 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Phá bức tường thứ tư. Cắt nhạc và tạp âm phòng đèn đỏ, đóng băng khung hình Huyền nhìn thẳng, hạ màu nhẹ. Giọng người dẫn gần và khô, như nói riêng với khán giả. Hiện thẻ chữ nhỏ: MỘT NỬA SỰ THẬT ≠ SỰ THẬT]

- **T011.02 · NGƯỜI DẪN · [Phá bức tường thứ tư, close-mic] · nghỉ 0,85 s**
  > Này, dừng lại một chút — bạn có thấy câu đó quen không? Bây giờ cũng thế thôi: một nửa sự thật chỉ đủ để ta yên tâm phán xét, chứ chưa bao giờ là sự thật.

- **T012 · NGƯỜI DẪN · nghỉ 1,40 s**
  > Cả câu chuyện đời cô nằm trong đó. Cũng chính là *Làm Đĩ*, cuốn tiểu thuyết Vũ Trọng Phụng đăng báo năm một chín ba sáu, in sách năm một chín ba chín. Tôi mở trang đầu.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 4 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Cận bìa nhật ký sờn, sợi chỉ buộc gáy và bàn tay người kể mở trang đầu. Màu sắc trở lại theo tiếng lật trang vở; trang giấy trắng hòa thành sân trường, tiếng trống trường vào J-cut | AMB: room tone phòng đèn đỏ chuyển sang sân trường, ve kêu, học trò xa | FOLEY: bìa sách mở, trang giấy lật, trống trường gõ xa]

- **T012.01 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Vậy thì đừng đọc từ đoạn giữa nữa. Lật lại trang đầu tiên — Huyền của những năm áo dài trắng đi học.

---

## Cảnh 02 — Câu hỏi không ai trả lời

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 4 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Sân trường Hà Nội buổi sáng, nắng qua hàng cây, học trò áo trắng qua lại. Huyền mười sáu tuổi áo dài trắng, tóc đen dài xõa, cặp sách ôm trước ngực; lớp học lễ nghĩa qua cửa sổ | AMB: sân trường, ve kêu, trống xa, học trò rì rào chạy qua cut | FOLEY: giấy bút trong lớp, thước kẻ chạm bàn, guốc học trò trên sân]

- **T016 · NGƯỜI DẪN · [Tả cảnh, chậm] · nghỉ 0,65 s**
  > Trang nhật ký mở ra một sân trường. Huyền mười sáu tuổi, áo dài trắng, tóc đen dài xõa xuống lưng, cặp sách ôm trước ngực như một tấm khiên.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 4 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Lớp học Hà Nội những năm 1930, áo dài trắng, bàn gỗ, cửa sổ mở ra sân trường. Huyền ngẩng lên nhìn bảng; ở bàn sau, Quý và người kể còn trẻ vội cúi xuống vở. Cận bài thơ tám khổ viết dở, nhiều chữ bị gạch sửa | AMB: room tone lớp học, ve kêu ngoài sân, học trò rì rào | FOLEY: bút viết trên giấy, trang vở lật vội, thước kẻ chạm bàn]

- **T017 · NGƯỜI DẪN · nghỉ 0,45 s**
  > Cả lớp năm ấy có một quy luật ngầm: Huyền cứ ngẩng lên là mấy ông bàn sau tự động biến thành thi sĩ.

- **T017.01 · NGƯỜI DẪN · [Hài, deadpan] · nghỉ 0,65 s**
  > Chép bài thì ít. Làm thơ tặng Huyền thì nhiều. Simp từ thời chưa có chữ simp.

- **T018 · QUÝ · nghỉ 0,45 s**
  > Mày thấy không, tao mới làm tặng cô ấy bài thơ tám khổ.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 3 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Quý trẻ chìa vở thơ cho người kể xem, rồi vội úp lại khi Huyền quay xuống. Huyền không hề biết, chỉ cúi xuống chép bài, tóc đen dài đổ qua vai áo trắng | AMB: lớp học room tone, ve ngoài sân | FOLEY: vở úp xuống bàn, giấy sột soạt, bút chì lăn trên mặt gỗ]

- **T019 · NGƯỜI DẪN · [Hài, trêu Quý] · nghỉ 0,65 s**
  > Bài thơ tám khổ ấy Quý cất kỹ tới tận cuối năm, không dám đưa. Nó bảo đấy là manifest. Manifest kiểu gì mà người ta còn chưa biết mình tồn tại.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 4 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Tan học, học trò áo trắng ùa ra sân, nắng chiều qua hàng cây. Huyền ôm cặp đi giữa sân trường, gọn gàng và sạch sẽ. Tiếng trống tan trường tắt dần, thay bằng tiếng đồng hồ quả lắc nặng trịch trong nhà ông phán | AMB: sân trường chuyển sang room tone nhà buổi chiều, xe kéo xa ngoài phố | FOLEY: trống trường, guốc học trò trên sân, cổng nhà mở, đồng hồ quả lắc]

- **T020 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Cả trường giữ hình ảnh Huyền y như thế: gọn gàng, sạch sẽ, không một vết xước. Cho tới khi cô tan học và bước chân về nhà.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 4 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Huyền ôm cặp qua cổng nhà ông phán. Ngoài cổng có đèn điện, trong nhà đồ gỗ kiểu Tây, đồng hồ quả lắc, bàn ghế ngay ngắn. Cha Huyền đứng ở phòng khách, bộ vét thẳng tắp, cổ áo phẳng, giày bóng. Hiện thẻ chú thích góc màn hình 2–3 giây, không át phụ đề: ÔNG PHÁN (1930s) | AMB: room tone nhà buổi chiều, phố xa ngoài cổng, đồng hồ quả lắc | FOLEY: cổng mở, guốc bước trên gạch, cửa nhà khép]

- **T020.01 · NGƯỜI DẪN · [Deadpan nhẹ] · nghỉ 0,45 s**
  > Mở cửa nhà ra, thứ đầu tiên đập vào mắt không phải sự bình yên — mà là bộ vét thẳng tắp như thước kẻ của cha cô.

- **T020.02 · NGƯỜI DẪN · nghỉ 0,45 s**
  > Ông là ông phán, viên chức người Việt làm giấy tờ cho sở Pháp, lương cao, đi đâu cũng chỉn chu từ cổ áo tới gót giày.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 4 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Lia chậm từ đèn điện ngoài cổng, bộ vét của cha, bàn ghế kiểu Tây, rồi dừng ở cánh cửa buồng khép và mẹ Huyền cúi đầu khâu áo | AMB: room tone nhà buổi chiều, đồng hồ quả lắc rõ dần | FOLEY: công tắc đèn điện, cửa buồng khép rất nhẹ]

- **T020.04 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Huyền lớn lên trong ngôi nhà ấy. Ban ngày, cô học cách làm một đứa con gái ngoan. Tối về, cha mẹ đóng cửa buồng, còn cô nằm nghe tiếng đồng hồ quả lắc ngoài phòng khách. Không ai thấy có gì cần phải giải thích.

- **T020.05 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Nhưng tuổi dậy thì không chịu yên như thế. Càng lớn, Huyền càng nhận ra người lớn có một đời sống khác sau cánh cửa buồng. Ai cũng biết, chỉ riêng cô là không được hỏi. Ngày nay còn có điện thoại để lén tra. Huyền chỉ có cánh cửa buồng và trí tưởng tượng. Người đầu tiên cô hỏi là mẹ.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 4 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Một buổi chiều khác, nắng nghiêng qua khung cửa gỗ. Mẹ Huyền cúi đầu khâu áo, mũi kim đều tăm tắp. Huyền ngồi cạnh mẹ, cặp sách đặt dưới chân, ngập ngừng nhìn cánh cửa buồng rồi nhìn mẹ | AMB: room tone nhà buổi chiều, đồng hồ quả lắc, phố xa | FOLEY: kim chỉ qua vải đều đặn, kéo cắt chỉ đặt trên bàn]

- **T021 · NGƯỜI DẪN · [Tả cảnh, chậm] · nghỉ 0,45 s**
  > Một buổi chiều, nắng nghiêng qua khung cửa gỗ. Mẹ Huyền ngồi cúi đầu khâu áo, mũi kim đều tăm tắp. Huyền ngồi cạnh mẹ, ngập ngừng rồi buột miệng hỏi đúng điều cả nhà luôn né tránh.

- **T021.01 · HUYỀN · nghỉ 0,45 s**
  > Mẹ này, con hỏi thật nhé… Sao hai vợ chồng ngủ chung một buồng rồi lại có em bé? Em bé ở đâu ra hả mẹ?

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 2,5 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Mũi kim trên tay mẹ khựng hẳn lại. Bà vẫn cúi gằm, không ngẩng lên nhìn con. Đồng hồ quả lắc nghe rõ hơn trong khoảng lặng | AMB: room tone, đồng hồ quả lắc | FOLEY: kim dừng giữa vải, chỉ căng rất nhẹ | LẶNG: giữ mũi kim khựng]

- **T021.02 · NGƯỜI DẪN · nghỉ 0,45 s**
  > Mũi kim trên tay bà khựng hẳn lại. Bà vẫn cúi gằm, không ngẩng lên nhìn con.

- **T022 · MẸ HUYỀN · nghỉ 0,45 s**
  > Con gái con đứa! Hỏi những chuyện ấy làm gì?

- **T023 · HUYỀN · nghỉ 0,45 s**
  > Con chỉ muốn biết thôi. Sao ai cũng biết mà chẳng ai chịu nói?

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 2,5 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Huyền vẫn ngồi yên, mắt nhìn mẹ. Mẹ gấp chiếc áo ngay ngắn hơn mức cần thiết, tay đặt lên mép bàn, không trả lời | AMB: room tone, đồng hồ quả lắc | FOLEY: vải gấp sột soạt, kéo cắt chỉ chạm mặt bàn | LẶNG: mẹ né câu trả lời]

- **T024 · MẸ HUYỀN · nghỉ 0,65 s**
  > Bao giờ lấy chồng khắc rõ. Vào buồng học bài!

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 4 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Huyền ôm cặp đi vào buồng. Cánh cửa buồng khép lại trước mặt cô. Ngoài phòng khách, mẹ cầm kéo cắt chỉ, tiếng kéo kêu tách một tiếng rồi im bặt. Đóng băng nhẹ khung hình cánh cửa buồng, hạ màu, giọng người dẫn gần lại | AMB: room tone mỏng dần, đồng hồ quả lắc | FOLEY: cửa buồng khép, kéo cắt chỉ kêu tách | LẶNG: giữ cánh cửa buồng khép]

- **T024.01 · NGƯỜI DẪN · [Gần gũi, đời] · nghỉ 0,55 s**
  > Thời ấy, con gái học chữ thì ít, học ngoan thì nhiều.

- **T024.02 · NGƯỜI DẪN · [Mỉa mai] · nghỉ 0,55 s**
  > Công, dung, ngôn, hạnh nghe rất sang; nói trắng ra là phải đẹp, phải khéo, phải ít nói, phải biết nhường.

- **T024.03 · NGƯỜI DẪN · [Sắc lạnh] · nghỉ 0,55 s**
  > Chuyện người lớn thì không được hỏi. Nhưng ngoan là ngoan thế nào? Giữ mình là giữ khỏi cái gì? Không ai nói rõ.

- **T024.04 · NGƯỜI DẪN · [Công kích] · nghỉ 0,55 s**
  > Người lớn sợ một đứa con gái biết quá sớm, nhưng lại không sợ nó chẳng biết gì rồi tự trả giá.

- **T024.05 · NGƯỜI DẪN · [Liên hệ khán giả] · nghỉ 0,55 s**
  > Nghe có quen không? Ai từng qua tuổi dậy thì chắc hiểu cảm giác của Huyền lúc này: người lớn bảo mình đã lớn, nhưng câu hỏi lớn nhất của tuổi mới lớn lại bị cấm.

- **T024.06 · NGƯỜI DẪN · [Trào phúng] · nghỉ 0,55 s**
  > Họ gọi tò mò là hư, gọi im lặng là ngoan.

- **T024.07 · NGƯỜI DẪN · [Trầm, lạnh] · nghỉ 0,65 s**
  > Sau cánh cửa buồng, khi đèn đã tắt, người lớn làm gì với nhau — câu ấy, Huyền phải tự đi tìm.

- **T025 · NGƯỜI DẪN · [Thức tỉnh, công kích] · nghỉ 0,85 s**
  > “Khắc rõ” nghe như lời dạy, thật ra là cách người lớn trốn một câu hỏi khó. Họ tưởng im lặng là giữ con trong sạch. Nhưng đứa trẻ không vì thế mà hết tò mò. Nó chỉ học được hai điều: cơ thể mình là chuyện đáng xấu hổ, còn câu trả lời thì phải tự đi nhặt ngoài đường.

- **T025.01 · NGƯỜI DẪN · [Hook cuối cảnh, deadpan] · nghỉ 0,55 s**
  > Vài tháng sau, Huyền lại làm một chuyện khiến cả nhà nổi sóng.

- **T025.02 · NGƯỜI DẪN · [Hook, nhấn] · nghỉ 0,85 s**
  > Lần này không phải bằng một câu hỏi. Chỉ bằng một thứ rất nhỏ cô mặc trên người, nhỏ đến mức cha cô nhìn thấy là gọi thẳng con gái mình là đồ đĩ.

---

## Cảnh 03 — Cái quần trắng

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 3 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Phòng khách nhà ông phán buổi chiều, nắng nghiêng qua khung cửa, đồng hồ quả lắc. Cha ngồi đọc báo. Huyền ôm cặp từ ngoài sân bước vào, áo dài trắng, tóc đen dài đổ qua vai, quần trắng thay quần thâm, đi ngang qua cha | AMB: room tone nhà buổi chiều, đồng hồ quả lắc, phố xa ngoài cổng | FOLEY: báo giấy sột soạt, guốc Huyền bước trên gạch]

- **T030 · NGƯỜI DẪN · [Tả cảnh, chậm, êm] · nghỉ 0,65 s**
  > Vài tháng sau, vào một buổi chiều yên ả, nắng nghiêng qua khung cửa, tiếng đồng hồ quả lắc đều đều trong phòng khách. Huyền ôm cặp đi ngang qua cha, dáng vẻ chẳng có gì khác mọi ngày. À, chỉ trừ một chuyện nhỏ. Hôm ấy, cô mặc quần trắng thay vì quần thâm.

- **T030.01 · NGƯỜI DẪN · [Hóm hỉnh nhẹ, chuyển sang mỉa mai] · nghỉ 0,50 s**
  > Với Huyền, đó chỉ là một chiếc quần hợp mốt. Nhưng với cha cô, hình như cả nền nếp gia phong đang gặp nguy hiểm. Ông đặt tờ báo xuống, trừng mắt nhìn con gái.

- **T031 · CHA HUYỀN · [Gằn giọng] · nghỉ 0,45 s**
  > Huyền. Đứng lại.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 2 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Huyền khựng lại giữa phòng khách, tay siết quai cặp, quay nhìn cha, chưa hiểu chuyện gì | AMB: room tone lặng dần, đồng hồ quả lắc | FOLEY: guốc dừng trên gạch, quai cặp siết trong tay]

- **T031.01 · HUYỀN · [Ngơ ngác] · nghỉ 0,40 s**
  > Dạ?

- **T031.02 · CHA HUYỀN · [Sa sầm] · nghỉ 0,45 s**
  > Mày mặc cái gì thế kia?

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 2 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Huyền cúi xuống nhìn mình, rồi mới hiểu cha đang nói chiếc quần trắng | AMB: đồng hồ quả lắc | FOLEY: vải áo khẽ sột soạt]

- **T033 · CHA HUYỀN · [Quát] · nghỉ 0,50 s**
  > Đồ đĩ! Tao đã cho phép mày ăn mặc như thế đấy à?

- **T034 · MẸ HUYỀN · [Lo lắng, trách móc] · nghỉ 0,50 s**
  > Con nhà làm ăn mà quần với áo như thế ai người ta dám rước đi nữa?

- **T034.01 · NGƯỜI DẪN · [Trầm, kể] · nghỉ 0,65 s**
  > Huyền chưa dám cãi một lời. Cô chỉ đứng yên, tay siết chặt quai cặp. Cha cô im lặng, cái im lặng của người đàn ông quen dùng khinh bỉ thay cho lý lẽ.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 4 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Cả phòng khách lặng đi. Huyền đứng yên tay siết quai cặp, cha nhìn con gái, mẹ im lặng phía sau. Đóng băng nhẹ khung hình Huyền trong quần trắng, hạ màu, giọng người dẫn gần lại như nói riêng với khán giả | AMB: room tone mỏng dần, chỉ còn đồng hồ quả lắc | FOLEY: guốc dừng hẳn, vải áo khẽ động | LẶNG: giữ khung hình Huyền trong quần trắng]

- **T034.02 · NGƯỜI DẪN · [Gần gũi, hài nhẹ] · nghỉ 0,55 s**
  > Bây giờ nghe chuyện mặc quần trắng mà bị chửi là đĩ, chắc nhiều người thấy khó hiểu. Mặc cái quần thôi mà, có cần căng đến thế không?

- **T034.03 · NGƯỜI DẪN · [Trầm, dẫn vào bối cảnh] · nghỉ 0,55 s**
  > Nhưng ở Hà Nội những năm một chín ba mươi, chuyện ăn mặc của phụ nữ không đơn giản vậy đâu.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 3 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Montage Hà Nội 1930: con gái nhà lành quần thâm răng đen đi kín đáo qua phố, cắt sang thiếu nữ tân thời quần trắng răng trắng phấn son giày cao gót được đàn ông ngoái nhìn | AMB: phố Hà Nội xưa, xe kéo, chuông tàu điện xa | FOLEY: guốc trên vỉa hè, giày cao gót gõ nhịp]

- **T034.04 · NGƯỜI DẪN · [Giải thích đời thường] · nghỉ 0,55 s**
  > Nói cho dễ hình dung, quần thâm là quần vải màu đen hoặc nâu sẫm. Còn quần trắng thì đúng như tên gọi, là quần màu trắng, thường mặc bên dưới áo dài. Chẳng phải hai loại quần gì ghê gớm. Khác nhau mỗi màu vải thôi.

- **T034.05 · NGƯỜI DẪN · [Mỉa mai] · nghỉ 0,55 s**
  > Nhưng khổ nỗi, thời ấy người ta lại thích gắn đạo đức vào màu quần.

- **T034.06 · NGƯỜI DẪN · [Kể, rõ ý] · nghỉ 0,55 s**
  > Quần thâm, răng đen thì được xem là nền nếp, đoan trang. Còn quần trắng, răng trắng, giày cao gót, phấn son lại gắn với hình ảnh những cô gái tân thời, những người bắt đầu sống khác với khuôn phép cũ.

- **T034.07 · NGƯỜI DẪN · [Trào phúng, tăng nhịp] · nghỉ 0,55 s**
  > Mà trong mắt một số người, cứ tân thời là đua đòi. Đua đòi là hư hỏng. Hư hỏng thì… thôi, khỏi cần điều tra thêm.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 3 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Cận chiếc quần trắng dưới tà áo dài, rồi cận miệng cha mắng, mẹ lo lắng, hàng xóm xì xào sau cổng | AMB: room tone nhà ông phán, đồng hồ quả lắc | FOLEY: tiếng xì xào rất xa, cổng khẽ động]

- **T034.08 · NGƯỜI DẪN · [Sắc lạnh] · nghỉ 0,65 s**
  > Thế là từ một cái quần trắng đến chữ “đĩ”, người ta chỉ cần đúng một câu mắng.

- **T034.09 · NGƯỜI DẪN · [Hài, liên hệ hiện đại] · nghỉ 0,55 s**
  > Ngẫm cũng buồn cười. Gần trăm năm trôi qua, cái quần trắng từng bị xem là dấu hiệu hư hỏng, giờ lại thành trang phục hết sức bình thường. Chỉ có cái thói nhìn quần áo rồi kết luận nhân phẩm người khác là vẫn sống khỏe.

- **T034.10 · NGƯỜI DẪN · [Gen Z, trào phúng] · nghỉ 0,55 s**
  > Ngày xưa, con gái mặc quần trắng thì bị mắng mất nết. Bây giờ, một cô gái đăng tấm ảnh không vừa mắt ai đó, có khi chưa kịp đọc hết bình luận đã thấy cả một hội đồng đạo đức vào họp.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 3 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Màn hình điện thoại hiện đại, ảnh một cô gái, bình luận đạo đức nhảy lên liên tục như hội đồng họp không ai mời | AMB: room tone hiện đại rất nhẹ | FOLEY: thông báo điện thoại, ngón tay lướt màn hình]

- **T034.11 · NGƯỜI DẪN · [Deadpan, punchline] · nghỉ 0,85 s**
  > Mà hội đồng này cũng lạ. Chẳng ai mời, chẳng ai trả lương, nhưng làm việc rất nhiệt tình. Hóa ra thời trang thay đổi từng năm, còn cái thói thích làm quan tòa cuộc đời người khác thì chẳng bao giờ chịu lỗi mốt.

- **T035 · NGƯỜI DẪN · [Chậm, lạnh] · nghỉ 0,65 s**
  > Từ hôm ấy, Huyền vẫn mặc quần trắng. Cha mẹ vẫn lườm nguýt, nhưng nói mãi hóa nhàm, dần dần cũng không ai bắt bẻ nữa.

- **T035.01 · NGƯỜI DẪN · [Trầm] · nghỉ 0,65 s**
  > Cô thắng được chiếc quần trắng, nhưng lại mất dần lòng tin yêu của họ hàng, bạn thân, những người nhất nhất coi quần trắng là dấu hiệu hư thân mất nết.

- **T035.02 · NGƯỜI DẪN · [Sắc lạnh, thức tỉnh] · nghỉ 1,20 s**
  > Giá họ đừng nghiệt ngã quá, biết vừa phải, đừng dồn con bé vào góc, có lẽ Huyền đã không đến nỗi nào. Nhưng vì họ quá đáng, cô yên trí họ là hủ bại mất rồi. Từ đó, cả những lời khuyên đáng nghe nhất cũng không còn giá trị với cô nữa.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 5 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Montage vài tháng sau: Huyền vẫn mặc quần trắng bước qua phòng khách nhiều lần, cha mẹ lườm nguýt rồi quay đi, họ hàng xì xào sau lưng. Cuối montage Huyền bước ra cổng trong nắng chiều, tà quần trắng lướt qua nền gạch | AMB: room tone nhà buổi chiều chuyển sang sân nhà, phố xa | FOLEY: guốc bước trên gạch, cổng mở, tiếng xì xào xa dần]

---

## Cảnh 03.01 — Nhà nứt

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 8 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Montage thời gian trôi: Huyền quần trắng bước qua cổng nhà nhiều lần, mùa nắng sang mùa mưa; hiệu thợ may, tiệm chụp ảnh, rửa phim, đàn ca, chợ phiên, bạn gái nhà giàu tân thời cười nói. Áo Huyền dần có màu, tóc uốn sóng, môi điểm son, giày cao gót gõ nhịp trên vỉa hè Hàng Gai | AMB: phố Hà Nội chuyển mùa, xe kéo, chuông tàu điện, đàn ca xa, chợ phiên rì rào | FOLEY: kéo cắt vải, máy ảnh chụp, phim rửa trong nước, giày cao gót trên vỉa hè, tiếng cười bạn gái]

- **T036 · NGƯỜI DẪN · [Kể, hài nhẹ] · nghỉ 0,55 s**
  > Chinh phục được cái quần trắng, Huyền kết bạn với mấy cô nhà giàu đặc tân thời. Nay chụp ảnh, mai rửa phim, sáng hiệu thợ may, trưa đàn ca, chiều chợ phiên, tối đáp lễ bạn mới.

- **T036.01 · NGƯỜI DẪN · [Trào phúng] · nghỉ 0,65 s**
  > Không bao lâu, em đã hết nữ hạnh, nữ công để trở nên một gái tân thời ghê gớm.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 4 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Họ hàng, hàng xóm xì xào sau cổng khi Huyền áo màu son phấn đi qua. Huyền nghe thấy, khựng nửa nhịp, rồi ngẩng đầu bước tiếp, tóc đen dài uốn sóng đổ qua vai | AMB: phố chiều, tiếng xì xào xa dần | FOLEY: giày cao gót gõ đều, cổng khép sau lưng]

- **T037 · NGƯỜI DẪN · [Sắc lạnh] · nghỉ 0,65 s**
  > Trước những lời công kích của phái cổ, Huyền lại càng hóa ra kiêu ngạo, càng thêm tự tín. Bởi những tiếng lãng mạn, hư hỏng mà người ta buộc cho cô, thực chẳng có nghĩa lý gì. Cô chưa phải lòng một ai, vẫn còn trinh trắng. Những lời khuyên răn chỉ khiến cô thêm ác cảm. Ít lâu sau, người ta cũng đành để mặc Huyền tự do, mặc thích vẫy vùng.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 8 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Montage nhà nứt: đồng hồ quả lắc chỉ ba giờ đêm, cha say khướt được xe kéo đưa về cổng; mẹ chờ bên mâm cơm nguội, khóc lặng, người sút dần, mặt hốc hác. Ban ngày nhà vẫn yên vui, bàn ghế ngay ngắn, cha bộ vét thẳng tắp đi làm | AMB: đêm khuya, xe kéo xa, đồng hồ quả lắc, mưa rả rích ngoài hiên | FOLEY: then cổng mở khuya, bước chân loạng choạng, chén cơm nguội chạm đũa, mẹ khóc nấc rất khẽ]

- **T038 · NGƯỜI DẪN · [Trầm, lạnh] · nghỉ 0,65 s**
  > Trong khi Huyền ngày một tân thời, cha cô cũng bỗng dưng thay đổi cả tâm tính. Xưa kia đạo đức bao nhiêu, bây giờ đâm ra chơi bời bấy nhiêu. Thường đêm nào cũng đến ba giờ sáng mới về. Không hiểu cờ bạc hay trai gái, có khi là đủ cả combo.

- **T038.01 · NGƯỜI DẪN · [Đời, xót] · nghỉ 0,65 s**
  > Mẹ Huyền tủi thân khóc lóc, người sút dần, mặt hốc hác. Bề ngoài gia đình vẫn yên vui. Bên trong, cái thế trận đã đổ sụp từ lâu.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 6 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Cha đưa một người đàn bà trẻ áo dài kem hoa hồng phấn cầm quạt gấp vào nhà, bụng đã lùm lùm. Mẹ đứng ở ngưỡng cửa, tay giữ mép áo. Huyền nhìn cha, rồi nhìn người đàn bà mới. Không ai giới thiệu dài dòng | AMB: room tone nhà buổi chiều, đồng hồ quả lắc, phố xa ngoài cổng | FOLEY: cổng mở, guốc bước trên gạch, quạt gấp mở khẽ, cửa nhà khép]

- **T039 · NGƯỜI DẪN · [Sắc lạnh, mỉa] · nghỉ 0,65 s**
  > Rồi một hôm, cha Huyền thú nhận đã trót ăn nằm với một chị ả đào, nay người ta có mang. Sau vài trận cãi cọ với vợ, ông oanh liệt rước cô vợ bé về nhà. Thật cũng lạ đời. Người từng mắng con gái mặc quần trắng là đồ đĩ, nay lại đường hoàng đưa vợ lẽ về sống chung. Hóa ra, trong căn nhà ấy, đạo đức cũng có hai bộ luật. Một dành cho con gái, một dành cho ông bố.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 6 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Mẹ thu xếp tay nải, dắt mấy đứa con nhỏ ra cổng về quê ở riêng. Huyền đứng trong sân nhìn theo, áo màu son phấn, tay buông thõng. Bà hai đứng sau cửa sổ nhìn ra, quạt gấp phe phẩy rất chậm. Cổng khép lại | AMB: sân nhà buổi sáng, xe kéo xa, chim kêu trong vườn | FOLEY: tay nải buộc dây, guốc mẹ xa dần, then cổng cài]

- **T040 · NGƯỜI DẪN · [Tỉnh bơ, châm biếm sắc lạnh] · nghỉ 0,65 s**
  > Mẹ Huyền không chịu nổi, dắt mấy đứa con nhỏ về quê. Cha cô thì mải mê với vợ bé. Cái nhà từng nổi trận lôi đình vì một chiếc quần trắng, giờ tan tác vì chính người đứng ra giữ gìn gia phong. Nói theo cách bây giờ, tình hình hơi khê. Nhưng người gây ra chuyện thì có vẻ chẳng thấy khê chút nào.

- **T041 · NGƯỜI DẪN · [Trầm, chậm, bỏ hẳn giọng đùa] · nghỉ 0,85 s**
  > Còn Huyền, lại tân thời hơn một chút nữa. Tuổi xuân đang nảy nở mạnh mẽ, gia đình thì mỗi người một ngả. Cô đã mất lòng tôn kính cha, nhưng chưa biết phải đặt lòng tin vào đâu.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 4 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Chiều xuống, Huyền đứng trước tủ kính tiệm may phố Hàng Gai, đôi giày cao gót đen bên trong phản chiếu khuôn mặt cô. Bạn gái tân thời đứng cạnh, cười giục. Huyền nhìn đôi giày rất lâu | AMB: phố Hàng Gai buổi chiều, xe kéo xa, chuông tàu điện xa | FOLEY: giày cao gót của bạn gái gõ vỉa hè, kính tủ rung khẽ]

- **T042 · NGƯỜI DẪN · [Hook] · nghỉ 0,85 s**
  > Và đúng lúc ấy, một người đàn ông lạ sắp bước vào nhà cô. Nhưng trước hết, Huyền muốn thử một đôi giày.

---

## Cảnh 04 — Đôi giày đầu tiên

[HÌNH/ÂM — KHÔNG ĐỌC: Cận guốc mộc của Huyền dừng trước tủ kính tiệm may phố Hàng Gai, đôi giày cao gót đen bên trong | AMB: phố Hà Nội buổi chiều, xe kéo xa, chuông tàu điện xa, tiếng người qua lại chạy qua cut | FOLEY: guốc mộc dừng trên vỉa hè, kính tủ rung khẽ | NHẠC DIEGETIC: nhạc khiêu vũ rất xa từ một cửa tiệm, duck dưới thoại]

- **T043 · NGƯỜI DẪN · nghỉ 0,75 s**
  > Ba năm sau, Huyền mười chín tuổi và nói dối lần đầu tiên. Không phải vì một người đàn ông. Vì một đôi giày cao gót. Người yêu còn giấu được, chứ giày cao gót đi tới đâu, nó gõ cộp cộp báo cáo vị trí tới đó.

- **T044 · BẠN GÁI · nghỉ 0,45 s**
  > Đứng nhìn nữa là đôi giày nó tự đi mất đấy. Vào thử đi, Huyền.

- **T045 · HUYỀN · nghỉ 0,65 s**
  > Cha em mà biết thì chết. Ông bảo đàn bà ra phố phô trương là mất thể thống.

- **T046 · NGƯỜI DẪN · nghỉ 0,65 s**
  > “Thể thống” là bộ mặt nhà ông phán treo ngoài cổng cho thiên hạ nhìn vào. Con gái đi giày cao gót thì mất thể thống. Cha lấy hai vợ, mẹ ngồi cuối bàn, bà hai ngồi cạnh cha thì thể thống vẫn còn nguyên, không sứt một miếng.

- **T047 · BẠN GÁI · nghỉ 0,45 s**
  > Thế đôi giày này làm mất thể thống, hay chỉ làm lộ ra là thể thống nhà mày vốn chỉ áp dụng cho con gái?

[HÌNH/ÂM — KHÔNG ĐỌC: Cận khăn tay buộc tiền mừng tuổi trong tay Huyền, cô bước qua ngưỡng tiệm may | AMB: phố ngoài cửa chuyển J-cut vào room tone tiệm may | FOLEY: chuông cửa tiệm may reo một tiếng, cửa khép sau lưng, kéo cắt vải và phấn may bên trong]

- **T048 · HUYỀN · nghỉ 0,45 s**
  > Em không giấu áo. Em chỉ chưa xin phép thôi.

- **T049 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Trong tiệm may, kéo cắt vải lách cách, phấn may vạch lên lụa hồng, bạn gái uốn mái tóc đen dài của Huyền thành sóng và chấm son đỏ lên môi cô. Không ai hỏi cha cô có cho phép không. Lần đầu tiên, cơ thể Huyền không bị đem ra bàn như một món đồ của nhà ông phán; nó chỉ được đo để vừa với chính cô.

[HÌNH/ÂM — KHÔNG ĐỌC: Rèm phòng thử khép rồi mở, Huyền bước ra trước gương áo dài hồng ôm eo, tóc dài uốn sóng, giày cao gót đen | AMB: room tone tiệm may chạy qua cut | FOLEY: giày cao gót thử bước, lúc đầu chông chênh rồi vững dần trên sàn gỗ]

- **T050 · HUYỀN · nghỉ 0,35 s**
  > Trông em có hư không?

- **T051 · BẠN GÁI · nghỉ 0,45 s**
  > Hư chỗ nào? Chỉ là lần đầu người ta nhìn thấy mày thôi.

- **T052 · HUYỀN · nghỉ 0,45 s**
  > Ở nhà, hỏi gì cha cũng bảo “ăn đi”. Cái gương này ít ra còn trả lời.

[HÌNH/ÂM — KHÔNG ĐỌC: Huyền ra phố, đàn ông ngoái đầu; Quý nửa người sau cột điện ôm vở, chuông tàu điện vang làm anh lùi lại | AMB: phố Hàng Gai, tàu điện, xe kéo, giày cao gót của Huyền gõ nhịp trên vỉa hè | FOLEY: chuông tàu điện, giấy vở sột soạt trong tay Quý | J/L-CUT: tiếng giày Huyền kéo sang cổng nhà lúc chập tối]

- **T053 · NGƯỜI DẪN · nghỉ 0,75 s**
  > Ra phố, đàn ông ngoái đầu nhìn Huyền. Lễ giáo cấm đàn bà tô son, nhưng hình như quên cấm đàn ông nhìn. Cả phố nhìn cô như một người đàn bà. Quý đứng sau cột điện nhìn cô như một bài thơ tám khổ chưa dám đưa. Chưa ai hỏi cô muốn gì.

- **T054 · NGƯỜI DẪN · nghỉ 0,75 s**
  > Trước cổng nhà, Huyền tháo đôi giày cao gót, xách trong tay rồi mới bước vào sân. Nhưng cô không lau son, cũng không thay áo. Cô chỉ đi chậm lại, như người vừa học một cách bước đi mới mà chưa muốn ai trong nhà nghe thấy.

[HÌNH/ÂM — KHÔNG ĐỌC: Phòng khách nhà ông phán, mẹ ngồi cạnh thanh niên áo dài the đen sờn ôm sách cũ; Huyền dừng ở ngưỡng cửa | AMB: room tone nhà buổi tối, đồng hồ quả lắc xa, phố ngoài cổng nhỏ dần | FOLEY: then cổng cài, giày cao gót chạm nhẹ vào nhau trong tay Huyền, trang sách khép lại]

- **T055 · NGƯỜI DẪN · nghỉ 0,75 s**
  > Trong phòng khách có một người đàn ông lạ. Anh khoảng hai mươi bốn tuổi, áo dài the đen đã sờn, quần trắng, tay ôm cuốn sách cũ. Anh ngẩng đầu lên nhìn Huyền, không nhìn đôi giày trước, cũng không nhìn áo hồng trước. Anh nhìn thấy cô đang mệt.

- **T056 · MẸ HUYỀN · nghỉ 0,65 s**
  > Huyền về rồi à? Đây là Lưu, anh họ xa nhà mình. Anh ấy lên Hà Nội ôn thi, cha con cho ở trọ trong nhà một thời gian, phòng cạnh phòng học.

[HÌNH/ÂM — KHÔNG ĐỌC: Mẹ nhìn áo hồng, son đỏ, đôi giày trên tay Huyền rồi khép tay trong lòng; Lưu đứng dậy kéo ghế | AMB: room tone phòng khách, đồng hồ quả lắc | FOLEY: ghế gỗ kéo khẽ, sách đặt xuống bàn | LẶNG: giữ room tone rất nhẹ sau câu giới thiệu]

- **T057 · LƯU · nghỉ 0,45 s**
  > Cô mới đi phố về, giày mới chắc đau chân. Cô ngồi nghỉ một lát đã.

- **T058 · HUYỀN · nghỉ 0,65 s**
  > Anh không hỏi em đi đâu à? Cha em bảo đàn bà tô son, đi giày cao gót là mất thể thống. Anh thấy em có hư không?

- **T059 · NGƯỜI DẪN · nghỉ 0,75 s**
  > Huyền hỏi như ném một viên đá xuống nước, chỉ để xem mặt nước có nổi sóng không. Cô đã chuẩn bị sẵn một câu nói dối, chỉ chờ có người mắng. Lưu nhìn đôi giày trên tay cô, không nhìn vào áo cô.

- **T060 · LƯU · nghỉ 0,45 s**
  > Tôi thấy cô đi đau chân. Còn hư hay không, một đôi giày không quyết được.

[HÌNH/ÂM — KHÔNG ĐỌC: Huyền bật cười khẽ, vai thả xuống; mẹ lặng lẽ đi vào trong | AMB: room tone nhà buổi tối chạy qua cut | FOLEY: guốc mẹ xa dần ngoài hành lang, tách trà chạm đĩa rất nhẹ]

- **T061 · HUYỀN · nghỉ 0,65 s**
  > Mẹ em cũng không nói thế. Hồi em mười sáu tuổi, em hỏi mẹ sao cha có hai vợ, còn mẹ chỉ có một chồng. Mẹ bảo bao giờ lấy chồng khắc rõ.

- **T062 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Nói xong Huyền giật mình, muốn rút câu hỏi lại như người trẻ lỡ gửi một tin nhắn quá thật. Ai từng hỏi bố mẹ điều rất thật rồi nhận câu “lớn lên khắc rõ” sẽ hiểu. Cô không cần người hùng, chỉ cần một người đừng đổi chủ đề.

[HÌNH/ÂM — KHÔNG ĐỌC: Lưu đặt sách xuống, không vội trả lời; Huyền tay siết quai giày | AMB: room tone, lá ngoài sân chạm nhau, đồng hồ xa | LẶNG: im lặng có room tone, không cắt ambience]

- **T063 · LƯU · nghỉ 0,45 s**
  > Cô hỏi vì sao cha cô được, hay cô hỏi mẹ cô có buồn không?

- **T064 · HUYỀN · nghỉ 0,45 s**
  > Em hỏi cả hai. Nhưng mẹ chỉ nghe câu đầu.

- **T065 · LƯU · nghỉ 0,65 s**
  > Tôi không biết vì sao cha cô được. Nhưng câu thứ hai đáng được trả lời. Mẹ cô chắc đã buồn, chỉ là bà không được phép nói ra.

- **T066 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Huyền nhìn Lưu rất lâu. Lần đầu cô không xấu hổ vì đã hỏi, chỉ sợ một người mới gặp đã nghe ra điều mình giấu. Người ta không rung động chỉ vì được khen đẹp; cả phố hôm ấy đã khen Huyền đẹp. Người ta rung động khi lần đầu không phải cắt bớt mình cho vừa lòng người đối diện.

[HÌNH/ÂM — KHÔNG ĐỌC: Đôi giày cao gót đặt cạnh sách sờn gáy trên bàn; Huyền buông quai giày, tay để yên trên đầu gối | AMB: room tone đêm trong nhà | FOLEY: giày đặt xuống mặt bàn rất nhẹ, trang sách lật ở phòng đối diện qua J-cut]

- **T067 · HUYỀN · nghỉ 0,45 s**
  > Thế anh có nghĩ bao giờ lấy chồng, em sẽ rõ không?

- **T068 · LƯU · nghỉ 1,20 s**
  > Tôi nghĩ người ta không nên đợi lấy chồng mới được hiểu đời mình. Cô muốn hỏi gì, cứ hỏi. Tôi không biết thì tôi nói không biết. Tôi không bảo cô im.

[HÌNH/ÂM — KHÔNG ĐỌC: Sau cánh cửa phòng trong, mẹ đứng yên tay giữ then cửa rồi không bước ra; hai cửa phòng đối diện khép khẽ | AMB: hành lang đêm, room tone, mưa xa chưa tới | FOLEY: then cửa khép, tiếng lật sách trong đêm kéo L-cut sang cảnh 05]

---

## Cảnh 05 — Những câu hỏi kẹp trong sách

[HÌNH/ÂM — KHÔNG ĐỌC: Mở thẳng cận mảnh giấy trong tay Huyền và cuốn sách sờn gáy trên bàn; không tả cảnh trước | AMB: phòng khách/hành lang nhà ông phán buổi chiều, room tone chạy qua cut từ tiếng lật sách cảnh 04 | FOLEY: mảnh giấy gấp mở rất khẽ, guốc mẹ tiến lại gần ngoài hành lang]

- **T069 · HUYỀN · nghỉ 0,35 s**
  > Anh đọc xong thì xé đi.

- **T070 · LƯU · nghỉ 0,35 s**
  > Cô viết gì mà phải xé?

- **T071 · HUYỀN · nghỉ 0,45 s**
  > Câu hỏi mà mẹ em nghe thấy thì thể thống nhà này mất thêm một miếng.

[HÌNH/ÂM — KHÔNG ĐỌC: Tiếng guốc mẹ dừng ngoài cửa; Huyền nhét mảnh giấy vào sách, đẩy sách về phía Lưu | AMB: room tone hành lang | FOLEY: guốc mẹ dừng, sách trượt trên mặt bàn, giấy kẹp giữa trang]

- **T072 · MẸ HUYỀN · nghỉ 0,35 s**
  > Huyền, con ở trong ấy à?

- **T073 · HUYỀN · nghỉ 0,35 s**
  > Con trả sách cho anh Lưu thôi mẹ.

[HÌNH/ÂM — KHÔNG ĐỌC: Guốc mẹ đi xa; Huyền thở ra, tay nắm mép bàn; Lưu mở mảnh giấy | AMB: room tone, đồng hồ xa | FOLEY: giấy mở, tách trà trong bếp chạm nhau]

- **T074 · LƯU · nghỉ 0,45 s**
  > “Nếu một người đàn bà muốn được thương, nhưng chưa muốn lấy chồng, thế có hư không?”

- **T075 · NGƯỜI DẪN · nghỉ 0,75 s**
  > Ai từng gửi một tin nhắn rất thật rồi ngồi nhìn màn hình, sợ người kia đã đọc mà không trả lời, sẽ hiểu mấy giây ấy dài thế nào. Huyền không có điện thoại. Cô chỉ có một mảnh giấy, và một người đàn ông đang đọc nó ngay trước mặt mình.

- **T076 · LƯU · nghỉ 0,65 s**
  > Không hư. Muốn được thương là chuyện của người sống. Hư hay không nằm ở chỗ người ta có coi nhau như một món đồ hay không.

- **T077 · HUYỀN · nghỉ 0,65 s**
  > Thế còn chuyện sau cánh cửa buồng? Người lớn bảo em bao giờ lấy chồng khắc rõ. Nếu chưa lấy chồng mà đã muốn biết, có phải em hư không?

[HÌNH/ÂM — KHÔNG ĐỌC: Huyền giật mình nhìn ra cửa khi tách trà trong bếp chạm nhau; Lưu hạ giọng | AMB: room tone nhà, bếp xa | FOLEY: tách trà chạm đĩa, ghế dịch rất khẽ]

- **T078 · LƯU · nghỉ 0,75 s**
  > Muốn biết không làm cô hư. Không ai dạy mà bắt cô tự đoán, rồi đoán sai lại mắng cô, thế mới bất công. Chuyện vợ chồng không chỉ là chuyện thân thể. Nó là hai người tự nguyện, hiểu mình đang làm gì, và người kia nói dừng thì phải dừng.

- **T079 · HUYỀN · nghỉ 0,45 s**
  > Anh nói nghe dễ thế. Cha em mà nghe được, ông bảo anh dạy hư em.

- **T080 · LƯU · nghỉ 0,75 s**
  > Tôi không dạy cô hư. Tôi chỉ trả lời câu cô hỏi. Còn tôi cũng không phải gỗ đá. Tôi cũng muốn được gần cô. Chính vì thế tôi càng phải nói rõ: nếu cô không muốn, cô cứ đóng cửa lại. Tôi không giận, cũng không được phép bước qua.

- **T081 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Lưu không biến mình thành thánh. Anh thừa nhận cũng có ham muốn, sợ nghèo, sợ cha Huyền, sợ cô bị gả cho người khác. Khác những người đàn ông trong nhà này, anh không dùng nỗi sợ để bắt Huyền im lặng. Huyền nhìn cánh cửa phòng mình và lần đầu hiểu nó có thể là của cô, không phải của cha, mẹ hay lễ giáo.

[HÌNH/ÂM — KHÔNG ĐỌC: Montage ngắn nhiều buổi chiều: tách trà nhạt/chát, mảnh giấy đổi trong sách, mẹ đi qua hành lang chậm hơn | AMB: room tone nhà nhiều buổi chiều nối bằng ambience bed, mưa xa rất nhẹ cuối montage | FOLEY: tách trà đặt xuống, lật sách, mảnh giấy kẹp trang, guốc mẹ ngoài hành lang]

- **T082 · MẸ HUYỀN · nghỉ 0,45 s**
  > Dạo này con chăm pha trà thế? Khách ở nhà mình cũng lâu rồi, con gái con đứa phải giữ ý một chút.

- **T083 · HUYỀN · nghỉ 0,45 s**
  > Con học nữ công thôi mẹ. Cha bảo đàn bà quý nhất là biết nhường nhịn, con nhường anh Lưu tách trà ngon nhất.

- **T084 · NGƯỜI DẪN · nghỉ 0,75 s**
  > Tách trà ấy chát ngắt. Lưu vẫn uống hết. Tình cảm đầu đời thường không bắt đầu bằng một lời tỏ tình lớn. Nó bắt đầu bằng việc mình nhớ người kia uống trà nhạt hay chát, chờ một mảnh giấy trong sách, và sợ tiếng guốc của mẹ hơn sợ cả lễ giáo trong sách vở.

[HÌNH/ÂM — KHÔNG ĐỌC: Buổi tối, Huyền đứng ngoài cửa phòng Lưu khép hờ, không bước vào; bóng Lưu trên vách | AMB: hành lang đêm, mưa xa bắt đầu gõ mái rất nhẹ | FOLEY: tách trà nguội chạm đĩa, trang sách dừng lật]

- **T085 · HUYỀN · nghỉ 0,45 s**
  > Anh Lưu này, nếu cha em gả em cho một người giàu, anh có bảo em cứ lấy đi cho sướng không?

- **T086 · LƯU · nghỉ 0,65 s**
  > Tôi không có ô tô, không có nhà lầu, cũng không dám hứa sẽ thắng được cha cô. Nhưng nếu cô không thương người ấy, tôi không bảo cô nhắm mắt bước vào. Tôi nghèo, nhưng tôi không đem cô đổi lấy sự yên ổn của mình.

- **T087 · HUYỀN · nghỉ 0,35 s**
  > Thế anh có gì?

- **T088 · LƯU · nghỉ 0,65 s**
  > Có một điều chắc: tôi thương cô, không phải thương cái nhà này, không phải thương của hồi môn. Và tôi sẽ nghe cô nói hết, kể cả khi câu trả lời làm tôi đau.

[HÌNH/ÂM — KHÔNG ĐỌC: Tay Huyền đặt lên khung cửa rồi rút về khi mẹ ho khẽ ở phòng trong | AMB: mưa xa lớn dần trên mái, room tone hành lang | FOLEY: tay chạm khung cửa, mẹ ho xa]

- **T089 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Huyền tự hỏi mình yêu Lưu, hay chỉ yêu cảm giác lần đầu được nghe. Cô chưa phân biệt được, nhưng cảm giác ấy là thật và lớn lên sau hai cánh cửa đối diện. Điều cô sợ không phải mình hư, mà là người duy nhất chịu nghe mình sẽ bị đuổi khỏi nhà.

[HÌNH/ÂM — KHÔNG ĐỌC: Sáng hôm sau phòng khách, cha mở báo, mẹ gấp góc khăn, bà hai phe phẩy quạt; Huyền ngoài hành lang ôm sách | AMB: room tone buổi sáng, phố xa, chim sân, mưa đã tạnh nhỏ giọt ngoài hiên | FOLEY: báo mở, quạt phe phẩy, mảnh giấy trượt khỏi sách rơi xuống gạch]

- **T090 · CHA HUYỀN · nghỉ 0,65 s**
  > Cuối tuần này nhà cậu Kim sang chơi. Cậu ấy là tham tá, nhà giàu, có ô tô riêng. Huyền chuẩn bị áo xống cho tử tế, đừng làm mất thể thống nhà này.

- **T091 · MẸ HUYỀN · nghỉ 1,20 s**
  > Giấy gì đây, Huyền?

[HÌNH/ÂM — KHÔNG ĐỌC: Cận mảnh giấy trong tay mẹ, Huyền nhìn về cửa phòng Lưu; cắt cảnh trên tiếng mưa bắt đầu gõ mạnh | AMB: mưa mái ngói vào J-cut sang cảnh 06, room tone hành lang bị mưa phủ dần | FOLEY: giấy trong tay mẹ sột soạt rất nhẹ | LẶNG: giữ mưa và room tone, không BGM]

---

## Cảnh 06 — Cánh cửa Huyền tự mở

[HÌNH/ÂM — KHÔNG ĐỌC: Cận bàn tay Huyền trên khung cửa phòng Lưu, cô không gõ thêm; cửa mở một khe hẹp | AMB: mưa mái ngói chạy liên tục từ cảnh 05 qua cut, hành lang đêm room tone dưới mưa | FOLEY: tiếng lật sách trong phòng dừng hẳn, bản lề cửa khẽ kêu | NHẠC: không BGM blanket, chỉ mưa và room tone]

- **T092 · LƯU · nghỉ 0,35 s**
  > Ai đấy?

- **T093 · HUYỀN · nghỉ 0,35 s**
  > Em. Mẹ nhặt được mảnh giấy rồi.

- **T094 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Mưa gõ mái ngói không ngừng. Hành lang tối chỉ còn ánh đèn dầu từ phòng Lưu, đủ thấy Huyền ngoài ngưỡng cửa: giày cao gót cầm tay, chân trần trên gạch lạnh, gấu áo hồng thấm mưa, tóc đen dài vài sợi dính vào má, son phai một nửa. Cô vẫn đẹp đến mức Lưu phải nhìn đi chỗ khác, sợ nhìn lâu sẽ không giữ được lời hứa không bước qua nếu cô không muốn.

- **T095 · LƯU · nghỉ 0,35 s**
  > Mẹ cô đọc mảnh giấy chưa?

- **T096 · HUYỀN · nghỉ 0,45 s**
  > Em không biết. Cha bảo cuối tuần này nhà cậu Kim sang chơi. Cậu ấy là tham tá, nhà giàu, có ô tô riêng.

[HÌNH/ÂM — KHÔNG ĐỌC: Lưu lùi một bước để ngưỡng cửa trống, không kéo Huyền vào, không đóng cửa | AMB: mưa mái ngói, giọt nước từ gấu áo Huyền nhỏ xuống gạch | FOLEY: chân trần dịch trên gạch lạnh, giày cao gót chạm nhau rất khẽ]

- **T097 · LƯU · nghỉ 0,45 s**
  > Cô về phòng đi. Mẹ cô mà thấy cô ở đây, tôi bị đuổi là một chuyện, cô bị gả ngay là chuyện khác.

- **T098 · HUYỀN · nghỉ 0,45 s**
  > Anh bảo nếu em không muốn thì cứ đóng cửa lại. Bây giờ em đang đứng ngoài cửa phòng anh. Anh có đóng lại không?

- **T099 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Hai người đứng qua ngưỡng cửa, chỉ một bước chân mà như cả lễ giáo đứng giữa. Huyền kể chuyện cậu Kim, ô tô, cha đã nhận lời người ta, mắt không rời bàn tay Lưu giữ mép cửa. Lưu hỏi mẹ có đọc mảnh giấy không, tai chỉ nghe mưa nhỏ giọt từ gấu áo cô xuống gạch, đều như tiếng tim đang cố tỏ ra bình tĩnh.

- **T100 · LƯU · nghỉ 0,45 s**
  > Tôi hỏi cô một câu thôi. Cô tới đây vì sợ bị gả cho Kim, hay vì cô thật sự muốn ở lại?

- **T101 · HUYỀN · nghỉ 0,85 s**
  > Cả hai. Em sợ bị gả. Nhưng em cũng muốn ở lại. Anh đừng bắt em phải nói cho thật đẹp mới được chọn.

[HÌNH/ÂM — KHÔNG ĐỌC: Huyền bước qua ngưỡng cửa, tự tay cài then; Lưu đứng yên chờ | AMB: mưa ngoài mái phủ room tone phòng nhỏ | FOLEY: then cửa cài, tiếng nhỏ hơn mưa rất nhiều]

- **T102 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Người trẻ thường bị hỏi một câu rất oan: “Mày yêu thật hay chỉ đang nổi loạn?” Huyền không phân biệt được. Cô chỉ biết lần đầu tiên trong đời, cánh cửa trước mặt không phải do cha mở, mẹ mở hay lễ giáo mở. Cô tự bước qua.

[HÌNH/ÂM — KHÔNG ĐỌC: Trong phòng, đèn dầu trên bàn sách, trà nguội, giày cao gót đặt cạnh sách sờn gáy | AMB: mưa mái ngói ngoài cửa sổ, room tone phòng nhỏ chạy qua cut | FOLEY: sách khép lệch một trang, giày đặt xuống cạnh chân bàn]

- **T103 · LƯU · nghỉ 0,35 s**
  > Tay cô lạnh quá.

- **T104 · HUYỀN · nghỉ 0,65 s**
  > Anh làm ấm đi.

- **T105 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Lưu giữ cổ tay Huyền như giữ một trang sách mỏng sợ gió thổi rách, ngón tay chạm chỗ mạch đập nhanh. Hơi ấm tay anh đối lập cái lạnh mưa trên da cô. Ánh đèn dầu hắt qua áo hồng mỏng thấm hơi mưa, chạy trên cổ, bờ vai vừa lộ khi tóc đen dài trượt xuống một bên, ôm đường cong từ eo thon xuống hông và tà áo ướt dính nhẹ vào đùi khi cô bước thêm nửa bước. Son phai một nửa, hơi thở nóng và gần. Lưu nhìn Huyền như quyển sách không dám mở, cũng chẳng muốn đóng: mở sợ rách những trang đầu đời cô, đóng thì cả đời không biết trong ấy viết gì.

- **T106 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Huyền biết anh đang nhìn. Lần đầu cô không cúi đầu, không kéo tà áo che lại, không xin lỗi vì mình đẹp. Cô đứng trong vệt sáng đèn dầu, đỏ mặt xấu hổ nhưng vẫn bước gần hơn, để mùi tóc ướt mưa, son phai và trà nguội quyện vào nhau. Trán cô chạm cằm Lưu; tay cô đặt lên ngực áo the đen nghe tim anh đập mạnh. Tay Lưu trượt từ cổ tay xuống eo, dừng trên lớp áo mỏng, cảm hơi ấm thân thể cô qua vải ướt. Ngón tay anh run, định rút về. Huyền giữ tay anh lại.

- **T107 · HUYỀN · nghỉ 0,45 s**
  > Anh đừng nhìn em như nhìn một quyển sách nữa. Em không phải sách. Em đang ở đây.

- **T108 · LƯU · nghỉ 0,35 s**
  > Được không?

- **T109 · HUYỀN · nghỉ 0,65 s**
  > Em biết anh sẽ hỏi câu ấy nên em mới dám ở lại.

[HÌNH/ÂM — KHÔNG ĐỌC: Lưu cúi xuống chậm, Huyền ngẩng mặt đón anh; son lem nhẹ sang cổ áo anh, giày rơi chạm gạch, sách trên bàn khép lại; bóng hai người nhập trên vách, đèn thấp dần | AMB: mưa lớn hơn trên mái, đủ che tiếng thở, room tone rất nhẹ dưới mưa | FOLEY: giày chạm nền gạch một tiếng nhỏ, trang sách khép, vải áo sột soạt rất khẽ | LẶNG: không BGM, mưa giữ qua fade]

- **T110 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Đèn dầu nghiêng theo hơi thở, bóng Huyền lớn hơn người thật trên vách: tóc dài xõa lưng, đường cong eo thon trong vòng tay Lưu, tà áo hồng mỏng bay nhẹ rồi yên. Mưa lớn hơn, che tiếng thở không còn đều, để cả nhà ông phán không nghe thấy một cô gái lần đầu được nhìn như đàn bà và tự chọn người đàn ông nhìn mình như thế. Đèn cháy thấp, bóng hai người nhập làm một. Trong nhật ký, chỗ ấy Huyền bỏ trống, không phải vì xấu hổ, mà vì có điều thuộc về riêng cô, chưa muốn ai đọc, kể cả người đang kể chuyện này.

[HÌNH/ÂM — KHÔNG ĐỌC: Trang giấy trắng giữ hai giây rồi nắng sáng qua khe cửa; sách sờn gáy nằm nghiêng, vệt son nhỏ trên cổ áo Lưu | AMB: mưa tạnh dần L-cut sang chim sân và chén đũa dưới bếp buổi sáng | FOLEY: giọt nước cuối từ mái hiên, gương đặt xuống bàn | LẶNG: trang trắng chỉ còn room tone cực nhẹ]

- **T111 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Sáng hôm sau mưa tạnh. Nắng qua khe cửa lên vai Huyền, mái tóc rối, sách sờn gáy nằm nghiêng, vệt son đỏ trên cổ áo the đen của Lưu. Huyền soi gương: vẫn gương mặt ấy, son phai, tóc chưa chải, nhưng cô không thấy người đàn bà hư như cha dọa. Cô thấy người vừa bước qua cánh cửa do chính mình mở, không muốn quay lại làm cô gái cúi đầu nghe “ăn đi”.

- **T112 · HUYỀN · nghỉ 1,40 s**
  > Anh Lưu này, đêm qua em đã bước qua một cánh cửa không quay lại được nữa. Giờ mình phải tìm cách bước tiếp cùng nhau, trước khi nhà em biết.

---

## Cảnh 07 — Giấu giếm và bàn trốn

[HÌNH/ÂM — KHÔNG ĐỌC: Mở thẳng mẹ đặt mảnh giấy gấp nguyên lên bàn trước mặt Huyền | AMB: room tone nhà buổi sáng, chén đũa dưới bếp xa, phố ngoài cổng rất nhẹ | FOLEY: mảnh giấy đặt xuống bàn, guốc mẹ dừng ở ngưỡng cửa]

- **T113 · MẸ HUYỀN · nghỉ 0,35 s**
  > Giấy của con đây.

- **T114 · HUYỀN · nghỉ 0,35 s**
  > Mẹ không đọc à?

- **T115 · MẸ HUYỀN · nghỉ 0,45 s**
  > Mẹ không đọc. Nhưng cuối tuần nhà cậu Kim sang, cha con đã nhận lời người ta rồi. Con đừng làm mẹ khó xử.

- **T116 · HUYỀN · nghỉ 0,45 s**
  > Mẹ ơi, nếu con không thương cậu Kim thì sao?

[HÌNH/ÂM — KHÔNG ĐỌC: Mẹ dừng ở ngưỡng cửa, không mắng, tay giữ then cửa | AMB: room tone hành lang buổi sáng | LẶNG: giữ room tone nhẹ trước câu trả lời]

- **T117 · MẸ HUYỀN · nghỉ 0,35 s**
  > Bao giờ lấy chồng khắc rõ, con ạ.

- **T118 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Mẹ Huyền không ác. Bà sống cả đời bằng cách không đọc những mảnh giấy làm mình đau. Bà trả lại bí mật, nhưng không trả quyền chọn chồng. “Bao giờ lấy chồng khắc rõ” nghe như lời khuyên, thật ra là cánh cửa đóng rất nhẹ, nhẹ đến mức người bị nhốt còn tưởng mình tự nguyện ở lại.

[HÌNH/ÂM — KHÔNG ĐỌC: Montage giấu giếm: thư kẹp sách, trà pha, Huyền úp mặt vào sách khi guốc mẹ tới, Lưu lật ngược trang | AMB: room tone nhà nhiều buổi nối bed qua cut, bếp xa, phố xa | FOLEY: lật sách, tách trà chạm đĩa, guốc mẹ hành lang, mảnh giấy kẹp trang]

- **T119 · MẸ HUYỀN · nghỉ 0,45 s**
  > Sách gì mà con đọc mãi một trang, mặt đỏ cả lên thế? Đưa mẹ xem nào.

- **T120 · HUYỀN · nghỉ 0,45 s**
  > Dạ, trang này khó ạ. Con đọc mãi chưa hiểu. Mẹ đừng lo, con tự đọc được.

- **T121 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Mẹ nhìn sách, rồi cổ áo the đen của Lưu, nơi vệt son đỏ đêm mưa vẫn còn như dấu tay không phai. Huyền đưa tách trà, ngón tay chạm tay anh lâu hơn cần thiết; Lưu kéo cổ áo, mặt đỏ tận tai. Yêu lén thời nay là giấu story, tắt định vị, đổi tên người yêu thành “anh họ”. Huyền có anh họ thật, chỉ tiếc anh họ ấy để son của cô trên cổ áo. Lễ giáo canh con gái rất kỹ, nhưng quên dạy đàn ông giặt áo.

[HÌNH/ÂM — KHÔNG ĐỌC: Phòng Lưu buổi chiều, Huyền đổ tiền từ khăn tay ra bàn đếm đi đếm lại | AMB: room tone phòng nhỏ, phố xa qua cửa sổ, mưa đã tạnh | FOLEY: đồng tiền nhỏ chạm mặt bàn, khăn tay buộc mở, sách sờn gáy đặt cạnh tiền]

- **T122 · HUYỀN · nghỉ 0,65 s**
  > Em đếm rồi. Đủ hai vé tàu vào Nam, thuê một gian phòng nhỏ, và ăn được một tháng. Anh dạy học, em may vá. Mình sống được.

- **T123 · LƯU · nghỉ 0,45 s**
  > Em ăn một tháng, hay cả hai đứa ăn một tháng?

- **T124 · HUYỀN · nghỉ 0,35 s**
  > Cả hai, nếu anh ăn ít.

[HÌNH/ÂM — KHÔNG ĐỌC: Lưu cười rồi tắt cười, nhìn tiền ít ỏi, giày cao gót cạnh cửa, căn phòng nhỏ | AMB: room tone, tiếng mẹ phơi áo ngoài sân xa, bà hai cười trong buồng rất xa | FOLEY: tiền gom lại vào khăn tay, nút buộc siết chặt]

- **T125 · LƯU · nghỉ 0,65 s**
  > Huyền này, anh nghèo thật. Đi với anh, em sẽ không có ô tô, không có nhà lầu, không có người hầu. Có khi còn bị cha mẹ từ mặt. Em chắc không?

- **T126 · HUYỀN · nghỉ 0,75 s**
  > Em sợ nghèo chứ. Em cũng sợ đói, sợ bị người ta chê cười, sợ một ngày anh hối hận vì đã mang em đi. Nhưng em sợ nhất là sống như mẹ: ngồi cuối bàn, gắp rau cho mình, rồi bảo con gái bao giờ lấy chồng khắc rõ. Em thà ăn ít với người chịu nghe em, còn hơn ăn ngon trong một căn nhà không ai hỏi em muốn gì.

- **T127 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Người trẻ hôm nay hay bị dọa: “Yêu thì yêu, nhưng phải thực tế.” Huyền thực tế chứ: cô đếm tiền, tính vé tàu, phòng thuê, cả chuyện anh ăn ít. Chỉ là hạnh phúc của cô không được tính vào phép tính người lớn. Cha tính thể thống, mẹ tính yên ổn, nhà Kim tính vợ đẹp. Chỉ Huyền và Lưu tính xem hai người có sống nổi với nhau không.

[HÌNH/ÂM — KHÔNG ĐỌC: Lưu viết “Thứ Bảy” lên mảnh giấy, kẹp vào sách; guốc mẹ tiến gần, Huyền giấu khăn tiền vào tay áo | AMB: hành lang chiều chuyển sang bữa cơm tối thứ Năm bằng J-cut chén đũa | FOLEY: bút viết giấy, sách khép, guốc mẹ, cửa phòng khép]

- **T128 · LƯU · nghỉ 0,65 s**
  > Vậy thứ Bảy, chuyến sớm nhất. Anh ra ga trước, mua vé. Em mang theo ít áo thôi, đừng mang đôi giày cao gót ấy, chạy không kịp đâu.

- **T129 · HUYỀN · nghỉ 0,45 s**
  > Em mang theo chứ. Đôi giày ấy là thứ đầu tiên em tự chọn. Anh không được bỏ nó lại.

- **T130 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Kế hoạch của hai người trẻ giản dị đến tội: hai vé tàu, một gian phòng nhỏ, một tháng ăn ít, và một đôi giày cao gót không nỡ bỏ lại. Họ tưởng chỉ cần qua được thứ Năm, thứ Sáu, rồi thứ Bảy sẽ là ngày đầu tiên của một đời khác. Nhưng trong nhà ông phán, người lớn không đợi con gái tự chọn ngày. Họ chọn trước.

[HÌNH/ÂM — KHÔNG ĐỌC: Bữa cơm tối thứ Năm, cha đầu bàn, mẹ cúi mặt, bà hai phe phẩy quạt, Huyền cầm đũa không gắp; Lưu ngoài hành lang ôm sách | AMB: room tone bữa cơm, đồng hồ quả lắc, phố tối xa | FOLEY: chén đũa thưa dần, quạt phe phẩy, chén trà đặt xuống khô khốc]

- **T131 · CHA HUYỀN · nghỉ 0,45 s**
  > Cuối tháng này, con về làm dâu nhà cậu Kim. Việc đã định rồi, không bàn nữa.

- **T132 · NGƯỜI DẪN · nghỉ 1,40 s**
  > Đũa trên tay Huyền rơi xuống bàn. Mẹ không ngẩng lên, bà hai che miệng cười. Ngoài hành lang, sách trên tay Lưu khép lại, mảnh giấy “Thứ Bảy” rơi xuống nền gạch. Thứ Bảy còn hai ngày, nhưng tối thứ Năm cánh cửa nhà đã đóng. Lưu, người đầu tiên chịu nghe Huyền nói hết câu, lần đầu không biết nói gì để giữ cô lại.

[HÌNH/ÂM — KHÔNG ĐỌC: Cận mảnh giấy “Thứ Bảy” trên nền gạch, Huyền nắm khăn tiền trong tay áo | AMB: room tone bữa cơm lặng, ô tô nhà Kim bóp còi xa ngoài phố J-cut | FOLEY: đũa rơi, giấy chạm gạch, còi ô tô xa | LẶNG: room tone nhẹ, không BGM]

---

## Cảnh 08 — Thứ Bảy không đến

[HÌNH/ÂM — KHÔNG ĐỌC: Mở thẳng bữa cơm thứ Năm, Huyền đứng dậy, đũa mẹ dừng, bà hai hạ quạt, Lưu trong bóng hành lang | AMB: room tone bữa cơm, đồng hồ quả lắc, phố tối xa chạy qua cut | FOLEY: ghế dịch, chén đũa dừng, quạt ngừng phe phẩy]

- **T133 · HUYỀN · nghỉ 0,35 s**
  > Con không lấy cậu Kim.

- **T134 · CHA HUYỀN · nghỉ 0,35 s**
  > Mày nói lại xem?

- **T135 · HUYỀN · nghỉ 0,45 s**
  > Con không thương cậu ấy. Cha chưa hỏi con một câu nào, sao cha đã nhận lời người ta?

- **T136 · CHA HUYỀN · nghỉ 0,65 s**
  > Con gái nhà này không cần thương trước. Lấy chồng rồi khắc thương. Nhà cậu Kim là tham tá, có ô tô, có của ăn của để. Mày định làm mất thể thống nhà này đến bao giờ?

[HÌNH/ÂM — KHÔNG ĐỌC: Huyền nhìn mẹ, mẹ cúi xuống chén cơm gắp rau cho mình; bà hai phe phẩy quạt | AMB: room tone bữa cơm, đồng hồ quả lắc | FOLEY: đũa chạm chén rất nhẹ, quạt phe phẩy]

- **T137 · BÀ HAI · nghỉ 0,65 s**
  > Chị cả nói với cháu đi. Con gái lớn rồi, kén chọn quá người ta lại bảo nhà mình không biết dạy. Cậu Kim giàu thế, bao nhiêu nhà muốn gả con mà không được.

- **T138 · HUYỀN · nghỉ 0,65 s**
  > Thế sao dì không gả cho cậu ấy? Dì thích ô tô, thích nhà giàu, dì lấy đi. Con chỉ xin cha mẹ hỏi con một câu thôi: con có muốn không?

[HÌNH/ÂM — KHÔNG ĐỌC: Cha đập tay xuống bàn, chén trà nảy lên; Lưu ngoài hành lang bước tới rồi dừng | AMB: room tone bữa cơm bị tiếng đập bàn cắt ngang, đồng hồ vẫn chạy | FOLEY: tay đập bàn, chén trà chạm đĩa, nước sóng trong chén]

- **T139 · CHA HUYỀN · nghỉ 0,65 s**
  > Láo! Từ hôm nay mày ở trong phòng, không ra phố, không tiếp khách, không đọc sách vớ vẩn nữa. Cuối tháng này cưới. Ai còn dung túng cho nó, đừng trách tao.

- **T140 · CHA HUYỀN · nghỉ 0,45 s**
  > Còn cậu Lưu, nhà tôi không tiện giữ khách nữa. Sáng mai cậu thu xếp đi nơi khác ôn thi.

[HÌNH/ÂM — KHÔNG ĐỌC: Ánh mắt cha dừng trên vệt son mờ ở cổ áo Lưu; Huyền đứng bật dậy, mẹ nắm tay áo cô giữ lại | AMB: room tone bữa cơm lặng | FOLEY: ghế đổ ra sau, vải tay áo bị nắm, sách trong tay Lưu khép lại]

- **T141 · HUYỀN · nghỉ 0,45 s**
  > Cha đuổi anh ấy vì anh ấy nghèo, hay vì anh ấy là người duy nhất trong nhà này chịu nghe con nói hết câu?

- **T142 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Người trẻ phản kháng thường không bắt đầu bằng một bài diễn văn. Nó bắt đầu bằng một câu rất nhỏ: “Con không muốn.” Nhưng trong nhà ông phán, câu ấy nặng hơn cả việc mất thể thống. Vì nếu Huyền được quyền không muốn lấy Kim, mẹ cô cũng sẽ phải tự hỏi vì sao cả đời mình chưa từng được quyền không muốn điều gì.

[HÌNH/ÂM — KHÔNG ĐỌC: Đêm, cửa phòng Huyền cài then từ bên ngoài; cô viết mảnh giấy, luồn qua khe cửa khi guốc mẹ tới | AMB: hành lang đêm room tone, mưa bắt đầu lại trên mái rất nhẹ, phòng đối diện tối đèn không còn tiếng lật sách | FOLEY: bút viết giấy, giấy luồn qua khe cửa, guốc mẹ dừng rồi xa dần, cha ho khẽ trong phòng trong]

- **T143 · HUYỀN · nghỉ 0,45 s**
  > Mẹ ơi, con xin mẹ một lần thôi. Mẹ đưa mảnh giấy này cho anh Lưu. Mẹ không đọc cũng được. Mẹ chỉ đưa thôi.

- **T144 · MẸ HUYỀN · nghỉ 0,45 s**
  > Sáng mai mẹ đưa. Đêm nay cha con còn thức. Con ngủ đi, đừng làm mẹ khó xử nữa.

- **T145 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Huyền ngồi bên cánh cửa gỗ lạnh, ôm khăn tay tiền. Mưa gõ mái ngói, nhưng phòng đối diện không còn tiếng lật sách. Lá thư đến muộn không vì người viết chậm, mà vì người cầm thư sợ: mẹ sợ cha, sợ mất thể thống, sợ con khổ, sợ điều mình không dám làm năm mười sáu tuổi. Bà giữ giấy trong tay áo suốt đêm, tự nhủ sáng mai đưa cũng chưa muộn.

[HÌNH/ÂM — KHÔNG ĐỌC: Phòng trọ chật gần ga, đèn dầu thấp bên sách sờn gáy, mảnh giấy “Thứ Bảy” kẹp trang, tiền trong khăn tay trên bàn | AMB: mưa trên mái tôn phòng trọ, còi tàu đêm xa, room tone phòng trọ chạy qua cut | FOLEY: đồng tiền đếm lại chạm bàn, trang giấy trắng sột soạt, đèn dầu nổ rất khẽ | NHẠC: không BGM blanket]

- **T146 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Cùng đêm ấy, trong phòng trọ gần ga, đèn dầu cháy cạn bên sách sờn gáy. Bạn trọ báo nhà Kim đã đưa sính lễ, Huyền bị nhốt, áo cưới đã đặt may. Lưu ngồi lâu trước trang giấy trắng, nhớ tiếng Huyền cười, gói tiền khăn tay, câu “cả hai, nếu anh ăn ít”, vệt son trên cổ áo mình. Anh tự hỏi có gì giữ cô lại ngoài sách sờn gáy và hai bàn tay trắng.

- **T147 · LƯU · nghỉ 0,35 s**
  > Cô ấy có nhắn gì không?

- **T148 · BẠN TRỌ · nghỉ 0,65 s**
  > Không. Nhà ông phán đóng cổng từ tối. Người ta bảo cuối tháng cưới.

- **T149 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Lưu nhìn mảnh giấy “Thứ Bảy” kẹp trong sách, đếm lại số tiền Huyền đã đếm, đến đồng cuối rồi đếm từ đầu, như đếm đủ lâu ga sẽ mở, Huyền sẽ gõ cửa. Anh tuyệt vọng không vì tình yêu đẹp, mà vì nghèo, bị đuổi khỏi nhà người mình thương, nghe sính lễ đã đưa mà không nghe một lời từ Huyền. Anh tưởng im lặng là đồng ý, không biết cô bị cài then và mảnh giấy quan trọng nhất đang nằm trong tay áo mẹ cô. Đèn cháy thấp; còi tàu đêm vang xa, chuyến tàu không phải của hai người.

[HÌNH/ÂM — KHÔNG ĐỌC: Đèn dầu thấp dần, sách đặt ngay ngắn trên bàn, Lưu ngồi lặng nhìn vệt son trên cổ áo; không tả phương thức, không hình ảnh trực diện | AMB: mưa mái tôn nhỏ dần, còi tàu xa, room tone phòng trọ | FOLEY: sách khép, ghế dịch rất khẽ rồi yên | LẶNG: room tone rất nhẹ, không BGM]

- **T150 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Đừng lãng mạn hóa sự ra đi của một người trẻ. Lưu ra đi vì mọi cánh cửa đóng cùng lúc, còn người có thể nói “em sẽ tới” bị nhốt sau cánh cửa khác. Nếu mảnh giấy đến kịp, nếu có người nghe anh hết câu như anh từng nghe Huyền, có lẽ đã khác.

[HÌNH/ÂM — KHÔNG ĐỌC: Sáng hôm sau, mẹ tới phòng trọ, cửa mở, bạn trọ đứng lặng bên bàn đèn tắt; sách mở trang cũ, mảnh giấy “Thứ Bảy” còn kẹp trang | AMB: room tone phòng trọ buổi sáng, phố gần ga xa, giọt mưa cuối từ mái tôn | FOLEY: guốc mẹ dừng ở ngưỡng cửa, mảnh giấy của Huyền đặt lên bàn cạnh sách | LẶNG: giữ room tone, không nhạc]

- **T151 · MẸ HUYỀN · nghỉ 0,65 s**
  > Tôi đến muộn mất rồi.

- **T152 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Phòng trọ vẫn mùi dầu đèn, sách mở trang cũ như anh chỉ vừa bước ra ngoài. Mẹ đặt mảnh giấy Huyền lên bàn cạnh sách, vẫn gấp nguyên chưa ai bóc: “Đêm nay. Ga tàu. Em sẽ tới. Anh đừng đi một mình.” Chỉ chậm một đêm. Đời người đôi khi chỉ chậm một đêm là không còn đường quay lại.

[HÌNH/ÂM — KHÔNG ĐỌC: Cắt về phòng khách nhà ông phán, thợ may trải vải gấm đỏ rượu, hoa cưới đầy bàn, Huyền ôm sách Lưu ngồi giữa hoa | AMB: room tone phòng khách buổi sáng, khách/họ hàng xì xào rất xa ngoài sân, phố xa | FOLEY: kéo thợ may cắt vải đều đều, thước dây trượt trên vải gấm, hoa cưới sột soạt]

- **T153 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Trong phòng khách, thợ may trải gấm đỏ rượu đo áo cưới, kéo cắt đều đều như không ai vừa ra đi. Hoa cưới ngọt đến ngạt. Huyền ôm sách sờn gáy của Lưu, mắt sưng không còn khóc, như ngồi giữa đám tang không ai thừa nhận. Người ta đo áo cho cô, không ai đo nỗi đau của cô. Lễ giáo chỉ cần cô ngoan, không cần cô sống.

- **T154 · CHA HUYỀN · nghỉ 0,65 s**
  > Khóc xong rồi thì chuẩn bị cưới. Nhà người ta không chờ được đâu. Đừng làm mất thể thống nữa.

[HÌNH/ÂM — KHÔNG ĐỌC: Thước dây vòng quanh eo áo gấm, Huyền giơ tay cho đo, tay ôm sách siết trắng khớp; ô tô nhà Kim bóp còi ngoài cổng | AMB: room tone phòng khách, khách xa, phố ngoài cổng | FOLEY: thước dây siết khẽ trên vải, kéo cắt vải dừng một nhịp, còi ô tô gần hơn | J/L-CUT: còi ô tô kéo sang cảnh cưới sau]

- **T155 · NGƯỜI DẪN · nghỉ 2,50 s**
  > Thứ Bảy không đến. Hai vé tàu không ai mua. Giày cao gót Huyền không nỡ bỏ nằm góc phòng cạnh khăn tay tiền buộc chặt. Đám cưới cậu Kim vẫn đến đúng hẹn, đủ sính lễ, đủ thể thống, chỉ thiếu một điều: cô dâu có muốn lấy chồng không. Huyền không khóc nữa. Im lặng của cô đáng sợ hơn tiếng khóc.
---

## Cảnh 09 — Đám cưới không chú rể

[HÌNH/ÂM — KHÔNG ĐỌC: Tiệc cưới nhà Kim, Huyền áo gấm đỏ rượu tóc đen dài xõa, Kim nắm cổ tay cô giữa khách, nhẫn cưới rộng trượt trên ngón tay | AMB: tiệc cưới, khách nâng ly, phố ngoài cổng, ô tô đỗ trước nhà | FOLEY: ly rượu chạm nhau, nhẫn trượt qua khớp ngón tay, ghế tiệc dịch | NHẠC DIEGETIC: nhạc cưới trong tiệc, duck dưới thoại]

- **T156 · KIM · nghỉ 0,45 s**
  > Em cười lên. Người ta đang nhìn vợ anh đấy.

- **T157 · HUYỀN · nghỉ 0,45 s**
  > Họ nhìn em, hay kiểm tra hàng mới mua có xước không?

- **T158 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Đám cưới đủ pháo, trống chiêng, ô tô và khách khứa. Chú rể đứng cạnh cô dâu như chủ showroom đứng cạnh sản phẩm đắt tiền, chờ thiên hạ khen mình chọn hàng khéo. Huyền áo gấm đỏ rượu, tóc đen dài xõa xuống lưng, đẹp đến mức cả phòng ngoái nhìn. Cô ngồi ở vị trí đẹp nhất tiệc cưới, nhiệm vụ duy nhất là không tự ý lên tiếng.

- **T159 · KHÁCH · nghỉ 0,65 s**
  > Đẹp đôi quá! Cô dâu xinh, chú rể tham tá, có ô tô riêng, nhà riêng, răng vàng sáng cả bàn tiệc. Ông phán gả con vào chỗ tử tế rồi.

- **T160 · CHA HUYỀN · nghỉ 0,65 s**
  > Nhà tôi gả con là phải chọn chỗ tử tế. Cậu Kim có chức, có xe, có nhà, sau này con Huyền chỉ việc hưởng phúc.

- **T161 · NGƯỜI DẪN · nghỉ 0,75 s**
  > “Tử tế” gồm có chức, có xe, có nhà. Tính cách xét sau, bảo hành hết hạn khi cưới xong. Cha Huyền duyệt hồ sơ của Kim như duyệt hồ sơ vay vốn: kiểm cả ô tô, kiểm cả răng vàng, chỉ quên phỏng vấn con gái mình một câu: con có muốn không?

[HÌNH/ÂM — KHÔNG ĐỌC: Cận nhẫn cưới rộng trượt trên ngón tay Huyền, mẹ nắm tay cô giữ nhẫn | AMB: tiệc cưới xa dần, khách cười nói | FOLEY: nhẫn chạm thành ly, vải áo gấm sột soạt]

- **T162 · MẸ HUYỀN · nghỉ 0,45 s**
  > Nắm tay lại kẻo nhẫn rơi con ạ. Về nhà chồng, cái gì không vừa cũng phải nhẫn nhịn cho vừa.

- **T163 · HUYỀN · nghỉ 0,45 s**
  > Mẹ ơi, ngày cưới cha, mẹ có cười không?

- **T164 · MẸ HUYỀN · nghỉ 0,35 s**
  > Mẹ không nhớ nữa. Lâu quá rồi.

- **T165 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Nhẫn cưới rộng vì không ai đo xem đời sống này có vừa với Huyền không. Người ta đo áo gấm, đo sính lễ, đo thể thống, đo độ bóng của ô tô. Chỉ ngón tay cô dâu là không nằm trong biên bản bàn giao.

[HÌNH/ÂM — KHÔNG ĐỌC: Kim nâng ly giới thiệu Huyền trước khách, tay đặt sau lưng cô như giới thiệu một món đồ quý | AMB: tiệc cưới, khách vỗ tay thưa, nhạc cưới diegetic | FOLEY: ly nâng lên, ghế dịch, tiếng cười khách]

- **T166 · KIM · nghỉ 0,65 s**
  > Vợ tôi là người đẹp nhất Hà Nội đấy. Tân thời, biết giao thiệp, đi đâu cũng nở mặt chồng. Sau này các ông cứ nhìn vợ tôi mà biết nhà tôi ra sao.

- **T167 · KHÁCH · nghỉ 0,45 s**
  > Mang đi đâu cũng thắng! Cậu Kim chọn vợ khéo thật.

- **T168 · HUYỀN · nghỉ 0,45 s**
  > Anh Kim này, anh biết em thích gì không?

[HÌNH/ÂM — KHÔNG ĐỌC: Khách cười tưởng Huyền đùa, Kim cười theo rồi đáp rất nhanh | AMB: tiệc cưới, nhạc cưới duck dưới thoại | FOLEY: ly rượu đặt xuống, tiếng cười khách tắt dần]

- **T169 · KIM · nghỉ 0,65 s**
  > Em thích làm đẹp chứ gì. Sáng uốn tóc, chiều thử áo, tối tiếp khách. Vợ tham tá phải ra dáng phu nhân, thế là sướng nhất rồi còn gì.

- **T170 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Kim giới thiệu vợ như giới thiệu ô tô đời mới: dáng đẹp, nội thất sang, option đầy đủ, chỉ thiếu nút tắt tiếng khi vợ hỏi câu khó. Anh biết áo cô mặc, nụ cười cô dùng, người cô ngồi cạnh có thể thành mối làm ăn. Anh không biết cô thích gì, vì sở thích của cô dâu thuộc phụ lục không ai đọc.

[HÌNH/ÂM — KHÔNG ĐỌC: Đêm tân hôn, Huyền ngồi trước gương tháo trang sức, áo gấm đỏ rượu nới cổ, tóc xõa; đáy rương mở hé: áo trắng gấp, đôi vòng và kiềng hồi môn, giày cao gót mòn gót, khăn tay tiền, sách của Lưu, nhật ký | AMB: room tone phòng ngủ nhà Kim, tiệc cưới xa dần ngoài phố, đồng hồ phòng khách vọng vào | FOLEY: trang sức đặt lên bàn từng món, nhẫn cưới rộng chạm mặt gỗ, nắp rương mở khẽ, vải áo trắng sột soạt]

- **T171 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Đêm tân hôn, Huyền tháo trang sức trước gương. Đáy rương mẹ gấp áo trắng thơm mùi long não, đặt cạnh đôi vòng và cái kiềng hồi môn cha mẹ trao ngày cưới. Huyền giấu thêm giày cao gót đầu tiên đã mòn gót, khăn tay tiền mừng tuổi, sách của Lưu và cuốn nhật ký. Kim thu áo gấm, trang sức cưới và tiếng cười trước khách. Mấy thứ dưới đáy rương này, hắn chưa từng mua, cũng chưa từng nhìn thấy.

- **T172 · KIM · nghỉ 0,65 s**
  > Sao em tháo nhẫn ra rồi? Mai họ hàng sang chơi, em đeo vào cho người ta thấy. Vợ anh mà tay không, người ta lại tưởng nhà anh keo kiệt.

- **T173 · HUYỀN · nghỉ 0,45 s**
  > Nhẫn rộng lắm. Em đeo vào cứ sợ rơi.

- **T174 · KIM · nghỉ 0,45 s**
  > Rộng thì mai anh bảo thợ sửa. Còn đêm nay... anh không động vào em đâu. Em đừng sợ.

[HÌNH/ÂM — KHÔNG ĐỌC: Huyền ngẩng lên nhìn Kim qua gương, ngạc nhiên, ánh mắt mềm lại lần đầu từ ngày cưới | AMB: room tone phòng ngủ, phố đêm xa | FOLEY: ghế trang điểm dịch khẽ, vải gấm sột soạt]

- **T175 · HUYỀN · nghỉ 0,35 s**
  > Anh... tôn trọng em à?

- **T176 · KIM · nghỉ 0,65 s**
  > Bác sĩ dặn anh phải kiêng một thời gian. Anh đang chữa bệnh phong tình. Đàn ông bây giờ mắc bệnh ấy là chuyện thường, người ta còn năm lần bảy lượt. Anh thế này là ngoan lắm rồi, mợ biết chưa?

[HÌNH/ÂM — KHÔNG ĐỌC: Huyền đứng sững trước gương, tay cầm nhẫn rộng; Kim nói rất tự hào như vừa khoe một đức tính | AMB: room tone, đồng hồ xa gõ một tiếng | FOLEY: nhẫn cưới chạm mặt bàn trang điểm | LẶNG: giữ room tone sau câu của Kim]

- **T177 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Plot twist đêm tân hôn là đây. Cha Huyền duyệt profile Kim rất kỹ: tham tá, ô tô riêng, nhà riêng, răng vàng sáng bàn tiệc. Ông chỉ quên mục sức khỏe chú rể. Xe sang giấy tờ đẹp, nội thất bóng loáng, nhưng máy niêm phong bảo trì, hãng dặn tạm không được lái. Kim còn tự hào mình ngoan vì bệnh phong tình mới lần đầu, chưa năm lần bảy lượt như thiên hạ.

[HÌNH/ÂM — KHÔNG ĐỌC: Kim bước lại sau lưng Huyền, đặt tay lên vai cô, cúi gần tai; Huyền cứng người trước gương | AMB: room tone phòng ngủ, tiếng thở Kim nặng mùi rượu | FOLEY: vải vét cọ áo gấm, ghế trang điểm kêu khẽ]

- **T178 · KIM · nghỉ 0,45 s**
  > Nhưng anh nhớ vợ anh lắm. Kiêng thì kiêng, ôm một lát chắc không sao.

- **T179 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Rồi đêm nào cũng thế. Kim ôm Huyền, khêu dậy ham muốn của vợ, rồi nhớ bác sĩ dặn kiêng bệnh phong tình, quay lưng đi ngáy. Huyền nằm trong bóng tối, vừa ghê mùi rượu và bệnh tật của chồng, vừa xấu hổ vì cơ thể vẫn khao khát được ôm tiếp. Cô xấu hổ không phải vì có ham muốn, mà vì ham muốn bị người mình không yêu đánh thức rồi bỏ mặc giữa chừng. Điều tủi nhục không phải không được chạm vào, mà là được chạm như món đồ người ta hứng lên nghịch một lát, chán rồi quay lưng ngủ. Hôn nhân của cô thiếu cả tình yêu để muốn trao thân lẫn sự trọn vẹn để không thấy thân thể bị dùng dở dang. Lễ giáo dạy cô xấu hổ vì khao khát. Nhưng nằm nghe chồng ngáy, cô tự hỏi: nếu khao khát là hư, vì sao kẻ khêu dậy nó rồi bỏ mặc lại được gọi là chồng tử tế?

[HÌNH/ÂM — KHÔNG ĐỌC: Kim nằm quay lưng ngáy đều; Huyền ngồi trước gương tóc rối nhẹ, son phai một nửa, tay nắm chặt nhẫn rộng | AMB: room tone phòng ngủ, tiếng ngáy Kim, xe kéo xa ngoài phố | FOLEY: nệm giường lún xuống, nhẫn trượt qua khớp ngón tay, rương hồi môn khép lại rất khẽ | LẶNG: không nhạc]

- **T180 · HUYỀN · nghỉ 0,45 s**
  > Anh Kim, nếu em không đẹp nữa, anh còn cưới em không?

- **T181 · NGƯỜI DẪN · nghỉ 1,40 s**
  > Không ai trả lời Huyền. Sáng hôm sau Kim giao việc: tối tiếp khách quan trọng, mặc áo ôm eo, uốn tóc, cười nhiều, người này gật đầu mối làm ăn thành. Huyền mới lấy chồng một đêm đã nhận KPI cười đúng lúc, đẹp đúng chỗ, tiếp khách chu đáo để chồng chốt mối. Kim cần logo biết đi, gương mặt đẹp mở cửa làm ăn. Anh ta không biết vị khách sắp bước vào sẽ nhìn Huyền không như mặt mũi chồng, mà như người đàn bà có thể bị cướp đi. Chỉ tiếc hắn cũng không định trả cô về cho chính cô.

[HÌNH/ÂM — KHÔNG ĐỌC: Sáng nhà Kim, người hầu dọn ly tiệc cưới, Huyền trước gương chỉnh tóc, Kim mặc vét chuẩn bị ra phố; còi ô tô ngoài cổng | AMB: nhà Kim buổi sáng, phố Hà Nội, người hầu đi lại | FOLEY: ly chạm nhau khi dọn, gương đặt xuống, còi ô tô xa | J/L-CUT: còi ô tô kéo sang trường đua cảnh 10]

---

## Cảnh 10 — Tiếp đãi mặn mà hơn nữa

[HÌNH/ÂM — KHÔNG ĐỌC: Trường đua cá ngựa Hà Nội, Kim cười toe, Huyền áo dài ôm eo tóc uốn sóng son đỏ, Tân vét trắng nhẫn kim cương tay trái đứng cạnh ô tô | AMB: trường đua, đám đông reo hò, ngựa chạy xa, phố ngoài cổng | FOLEY: vé cá ngựa xé, ly rượu chạm nhau, động cơ ô tô nổ máy | NHẠC DIEGETIC: nhạc khiêu vũ xa từ phòng trà gần trường đua, duck dưới thoại]

- **T182 · KIM · nghỉ 0,65 s**
  > Huyền, đây là anh Tân, bạn học cũ của anh. Con ông tổng đốc, du học Pháp về, nhà ở Hà Nội hai mươi nóc cho thuê, chẳng phải làm việc cho Tây, chẳng bận vợ con. Người sung sướng nhất đời đấy.

- **T183 · TÂN · nghỉ 0,65 s**
  > Anh Kim khen quá lời. Tôi chỉ là người không có việc gì làm, nên phải tự tìm việc vui thôi. Chị nhà hôm nay đẹp hơn cả trường đua này.

- **T184 · HUYỀN · nghỉ 0,45 s**
  > Anh Tân nói thế, chồng em lại tưởng anh đang khen ngựa của anh ấy.

[HÌNH/ÂM — KHÔNG ĐỌC: Kim cười lớn vỗ vai Tân; Tân nhìn Huyền lâu hơn phép lịch sự, mắt dừng ở nhẫn cưới rộng trên tay cô | AMB: đám đông trường đua reo khi ngựa về đích | FOLEY: vỗ tay, vé cá ngựa vẫy trong gió, ly rượu nâng lên]

- **T185 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Kim giới thiệu Tân như một chiếc ô tô đời mới: gia thế, học thức, tiền bạc, tự do đủ đường. Anh ta không biết vợ đang nghe kỹ một mục: Tân lấy vợ năm mười tám tuổi, đã bỏ vợ, sang Pháp rồi về, sống một mình hưởng lạc thú. Với Kim đó là sung sướng. Với Huyền, người bị chồng khêu dậy mỗi đêm rồi bỏ mặc vì bệnh phong tình, đó là cánh cửa hé ra ngoài trường đua.

[HÌNH/ÂM — KHÔNG ĐỌC: Ô tô Tân phóng nhanh trong thành phố, Huyền ngồi sau nắm chặt tay vịn tóc bay, Kim ngồi cạnh cười khoái chí | AMB: động cơ ô tô, còi xe, phố Hà Nội, tàu điện leng keng | FOLEY: bánh xe rít nhẹ khi vào cua, vải áo dài bay trong gió, Huyền thở gấp rồi bật cười]

- **T186 · HUYỀN · nghỉ 0,45 s**
  > Ngồi nhờ xe anh Tân mà về đến nhà mới biết mình còn sống đây.

- **T187 · TÂN · nghỉ 0,65 s**
  > Nếu không để đi nhanh thì dùng xe hơi làm gì, thưa chị? Tuy vậy tôi luôn rất cẩn thận. Nhất là khi trên xe có người đẹp.

- **T188 · KIM · nghỉ 0,65 s**
  > Anh vào chơi một lát đã. Bạn cũ với nhau, sao lại thế? Huyền, pha chè, lấy thuốc mời anh Tân đi. Tiếp khách cho ra dáng phu nhân vào.

[HÌNH/ÂM — KHÔNG ĐỌC: Phòng khách nhà Kim, Huyền pha chè sen tay hơi run khi đưa tách cho Tân, Kim bàn cá ngựa không nhìn vợ | AMB: room tone nhà Kim, phố ngoài cổng, ô tô Tân nguội máy | FOLEY: tách chè chạm đĩa, bao diêm mở, thuốc lá rút ra]

- **T189 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Đêm hôm ấy, Kim lại khêu dậy rồi bỏ mặc vợ như mọi đêm. Huyền nằm trong vòng tay chồng mà tưởng tượng đó là Tân, rồi tự gọi mình là kẻ ngoại tình bằng tinh thần. Cô xấu hổ, nhưng cũng lần đầu dám thừa nhận mình muốn một người đàn ông khác.

[HÌNH/ÂM — KHÔNG ĐỌC: Phòng ngủ tối, Kim ngáy quay lưng, Huyền mở mắt nhìn trần nhà, tay nắm nhẫn rộng | AMB: room tone phòng ngủ, đồng hồ gõ mười hai tiếng xa, phố đêm | FOLEY: tiếng ngáy Kim, chăn kéo lên, nhẫn chạm thành giường khẽ | LẶNG: giữ room tone sau tiếng đồng hồ]

- **T190 · HUYỀN · nghỉ 0,35 s**
  > Mình hỏng thật rồi sao?

- **T191 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Chủ nhật sau, Kim về quê. Tân hẹn đem xe đến đón hai vợ chồng đi chơi, không biết Kim vắng nhà. Hắn bắt gặp Huyền trước tủ gương trong áo cánh mỏng, tóc đen dài xõa xuống lưng. Cô biết hắn đang nhìn, và cố tình dềnh dàng thêm vài giây. Không cần nói nhiều: Huyền muốn thử xem cơ thể bị chồng đem khoe rồi bỏ mặc này, trong mắt một người đàn ông khác, còn đáng khao khát không.

[HÌNH/ÂM — KHÔNG ĐỌC: Phòng ngủ sáng chủ nhật, tủ gương mở, Huyền quay lưng phía cửa áo cánh mỏng tóc xõa, Tân đứng sững ở ngưỡng cửa mũ cầm trong tay | AMB: nhà Kim buổi sáng, chim ngoài sân, ô tô Tân nổ máy xa ngoài cổng | FOLEY: cửa tủ gương mở khẽ, vải áo dài rút khỏi móc, bước chân Tân dừng trên gạch hoa]

- **T192 · TÂN · nghỉ 0,35 s**
  > Bẩm... thế ra anh Kim không có nhà?

- **T193 · HUYỀN · nghỉ 0,45 s**
  > Vâng, nhà em có việc vội về quê, bảo em xin lỗi anh. Anh ngồi chơi xơi nước đã.

- **T194 · TÂN · nghỉ 0,45 s**
  > Thôi, chị cho phép... Tôi đi một mình vậy.

[HÌNH/ÂM — KHÔNG ĐỌC: Tân lùi ra cửa mắt vẫn không rời Huyền; Huyền khoác áo dài lên vai chậm, quay lại son đỏ mắt sáng | AMB: room tone, ô tô ngoài cổng | FOLEY: vải áo dài sột soạt, cửa phòng khép, động cơ ô tô xa dần]

- **T195 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Tân đi rồi, Huyền sung sướng vì đã làm một người đàn ông ham muốn mình. Nhưng niềm ấy rất ngắn, sau đó là khoảng trống lạnh hơn: Lưu từng nghe cô nói hết câu, Tân mới nhìn cô như cơ thể đẹp. Huyền biết khác biệt ấy, vẫn muốn được nhìn tiếp. Chiều hôm ấy Kim về, mắng vợ tiếp bạn quá nhạt nhẽo.

[HÌNH/ÂM — KHÔNG ĐỌC: Bàn ăn nhà Kim buổi tối, Kim vừa ăn vừa lầu nhầu, Huyền đối diện đũa dừng giữa chừng | AMB: room tone phòng ăn, phố tối ngoài cổng | FOLEY: chén đũa chạm nhau, ghế dịch mạnh, ly nước đặt xuống bàn]

- **T196 · KIM · nghỉ 0,65 s**
  > Mợ như thế thì khỉ thật. Người ta lịch sự, đem xe hơi đến đón tôi, tôi đã nhận lời trước, mà mợ tiếp đãi nhạt nhẽo thế à? Chó cũng không nhịn được.

- **T197 · HUYỀN · nghỉ 0,45 s**
  > Anh không có nhà thì em làm thế nào? Người ta chưa thân, em giữ ý là phải chứ.

- **T198 · KIM · nghỉ 0,75 s**
  > Thì mợ cứ tiếp người ta mặn mà hơn nữa thì đã sao? Mợ là nhà quê đấy à? Mợ ngu đần xưa nay à? Bạn học cũ của tôi, mợ nghe ra chưa? Sống đời mới, Âu hóa, mà không biết tiếp bạn chồng cho lịch sự thì phí cả hai tiếng tân thời.

- **T199 · HUYỀN · nghỉ 0,45 s**
  > Em chỉ nhà quê thế thôi. Anh muốn em mặn mà đến đâu nữa?

- **T200 · KIM · nghỉ 0,65 s**
  > Đến đâu là việc của mợ. Đừng làm anh mất mặt. Tân là thần tài của nhà này, mối làm ăn của anh nằm trong tay anh ấy. Mợ tiếp cho chu đáo, nhà mình mới phất lên được.

[HÌNH/ÂM — KHÔNG ĐỌC: Huyền cúi xuống chén cơm giấu nụ cười rất nhỏ, Kim vẫn ăn không thấy vợ vừa được chồng cấp phép tự do | AMB: room tone phòng ăn, đồng hồ xa | FOLEY: đũa gắp rau, chén chạm đĩa, tiếng thở dài của Huyền rất khẽ]

- **T201 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Kim mắng vợ rất Âu hóa: chồng vắng nhà, vợ phải tiếp bạn chồng mặn mà hơn, không nghi ngờ, không cổ hủ, không làm mất mặt. Huyền nghe mà sướng thầm. Từ lần sau, Tân đến cô sẽ tự do đủ đường mà chồng không nghi. Chỉ cần gian ngoan một chút, lễ giáo cũng tự mở cửa cho ngoại tình, miễn cánh cửa mang nhãn văn minh.

[HÌNH/ÂM — KHÔNG ĐỌC: Montage nhiều buổi chiều phòng khách nhà Kim, Tân đến ăn cơm mời tiệc, Huyền tiếp thân mật, Kim cười hài lòng khen vợ trước khách, hôn kêu lên má cô như thưởng | AMB: phòng khách tiếp khách, ly rượu, nhạc khiêu vũ xa, phố ngoài cổng | FOLEY: tách chè, ly rượu nâng lên, ghế kéo, tiếng cười khách, ly chạm nhau]

- **T202 · KIM · nghỉ 0,45 s**
  > Tốt lắm, thế mới phải. Tu es devenue très femme du monde. Vợ anh giờ ra dáng phu nhân tân thời rồi.

- **T203 · TÂN · nghỉ 0,75 s**
  > Chị Kim xét đoán tôi nhầm cả. Tôi không kén chọn quá đáng. Nếu mãi đến giờ tôi chưa lấy vợ nữa, là vì tôi có quan niệm ái tình khác hẳn thiên hạ. Tôi cho mục đích của ái tình không phải là hôn sự. Bao nhiêu người say mê nhau, cưới nhau rồi lại chán nhau. Hôn nhân làm hại ái tình. Thà không lấy nhau để cứ mãi khổ vì nhau, nghĩa là yêu nhau.

- **T204 · HUYỀN · nghỉ 0,45 s**
  > Anh nghĩ thế thì còn người đàn bà nào dám yêu anh nữa?

- **T205 · TÂN · nghỉ 0,75 s**
  > Ấy là mối khổ tâm của tôi. Tôi có tiền, có gia thế, có học thức, mà không bao giờ vui. Cái gì tôi cũng có, chỉ chút lòng yêu là không có. Người mình muốn yêu thì không được yêu mình. Yêu nhau thì phải hiểu nhau, mà hiểu nhau không dễ như thiên hạ tưởng.

[HÌNH/ÂM — KHÔNG ĐỌC: Tân bắt tay Huyền cáo lui, giữ tay cô lâu hơn phép lịch sự, Huyền không rút lại mắt nhìn xuống mũi giày | AMB: room tone phòng khách, ô tô Tân ngoài cổng nổ máy | FOLEY: vải áo lụa sột soạt, cửa mở, động cơ xe ran lên]

- **T206 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Mỗi lần Tân đến hay ra đi, động cơ ô tô nổ ran ngoài cổng như tim Huyền hồi hộp trong ngực. Kim sung sướng vì vợ biết tiếp bạn thân mật, đáng mặt phụ nữ tân thời. Anh ta không thấy ngụy trang đã rành rành: Tân ăn cơm luôn, mời tiệc luôn, vắng nhau thì nhớ nhau, chỉ chưa ai ngỏ rõ. Người chồng hoàn toàn trong mắt Huyền lúc ấy phải vô tâm, hết sức tin vợ, mù cả hai mắt, điếc cả hai tai. Kim có đủ, lại kín đáo rất mỹ thuật.

[HÌNH/ÂM — KHÔNG ĐỌC: Phòng khách nhà Kim một buổi chiều, Tân đứng cạnh ghế, Kim rót rượu, Huyền áo dài ôm eo ngồi nghe, ô tô Tân đỗ ngoài cổng | AMB: room tone nhà Kim, phố ngoài cổng, người hầu đi lại xa | FOLEY: ly rượu chạm nhau, ghế dịch trên gạch hoa, chìa khóa ô tô xoay trong tay Tân]

- **T207 · TÂN · nghỉ 0,75 s**
  > Anh Kim này, bà Hội là vợ một người bạn quá cố của tôi, góa chồng mấy năm nay, muốn tôi dùng xe đưa đi thăm động Tam Thanh. Tôi mời chị nhà đi cùng, hai người đàn bà có bạn đường cho vui, tôi cũng khỏi mang tiếng thị phi.

- **T208 · HUYỀN · nghỉ 0,45 s**
  > Đi xa thế, lại không có anh Kim, em thấy bất tiện lắm.

- **T209 · KIM · nghỉ 0,75 s**
  > Bất tiện cái gì? Ba người đi với nhau, có bà Hội làm chứng, ai nói được gì? Mợ đừng hủ bại nữa. Sống đời mới, Âu hóa, mà cứ nghi ngờ như người cổ thì còn gì là lịch sự. Tôi giao vợ tôi cho anh Tân, anh nhớ lái cẩn thận, đường Lạng Sơn rừng núi, đừng phóng bạt mạng.

- **T210 · TÂN · nghỉ 0,65 s**
  > Anh yên tâm. Sáng mai bảy giờ tôi đánh xe đến, chị nhà sửa soạn sẵn, mời bà Hội uống chén nước rồi đi ngay. Chiều tối mai đã về Hà Nội rồi.

- **T211 · NGƯỜI DẪN · nghỉ 1,40 s**
  > Huyền cãi chồng một câu cho phải phép, trong bụng sướng mê tơi. Kim tưởng mình văn minh, tin vợ, tin bạn, không ghen cổ hủ. Anh ta không biết sáng mai ô tô ấy đưa vợ lên đồi cỏ Tam Thanh, nơi bà Hội ngủ gật dưới gốc cây, còn Tân cầm tay Huyền nói câu chồng cô chưa từng nói trọn trong đêm tân hôn: tôi yêu Huyền mất rồi.

[HÌNH/ÂM — KHÔNG ĐỌC: Huyền nhìn Kim rồi nhìn Tân, Kim cười tự hào, ô tô ngoài cổng nổ máy J-cut sang đường Lạng Sơn | AMB: room tone nhà Kim chuyển sang động cơ ô tô và gió đường rừng | FOLEY: ly rượu đặt xuống, then cổng mở, bánh xe lăn trên đường]

---

## Cảnh 11 — Picnic đồi cỏ và chiếc xe bên cánh đồng

[HÌNH/ÂM — KHÔNG ĐỌC: Ô tô Tân trên đường Lạng Sơn, bà Hội ngủ gật cạnh Huyền, rồi picnic đồi cỏ Tam Thanh: khăn trải cỏ, đồ hộp, chai rượu đỏ, bà Hội nằm nghiêng ngủ dưới gốc cây | AMB: gió đồi cỏ, chim xa, động cơ ô tô nguội dần, suối xa | FOLEY: ly rượu chạm nhau, vải khăn picnic lay trong gió, giày cao gót bước trên cỏ mềm]

- **T212 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Sáng hôm sau, Tân lái xe đưa Huyền và bà Hội đi Tam Thanh. Trên xe, bà Hội ngủ gật cạnh Huyền như một tấm bình phong biết ngáy. Tới đồi cỏ, khăn picnic trải ra, đồ hộp và rượu đỏ bày lên, bà Hội mệt nằm ngủ dưới gốc cây. Bình phong xã giao đã hoàn thành nhiệm vụ: có mặt để Kim yên tâm, rồi ngủ để hai người kia được riêng.

- **T213 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Huyền và Tân đi riêng tới một hòn đá nhìn xuống thung lũng. Hắn cầm tay cô, hôn cô rất lâu. Huyền không rút lại. Đó không còn là nụ hôn xã giao của vợ bạn. Đó là chữ ký đầu tiên của một cuộc ngoại tình.

[HÌNH/ÂM — KHÔNG ĐỌC: Bóng hai người trên hòn đá, bà Hội vẫn ngủ xa dưới gốc cây, ô tô đỗ bên đường thuộc địa | AMB: gió rừng, suối xa, chim gọi nhau | FOLEY: vải áo cọ nhau, hơi thở gần, cỏ mềm dưới giày]

- **T214 · HUYỀN · nghỉ 0,35 s**
  > Anh Tân, mình đang làm gì thế này?

- **T215 · TÂN · nghỉ 0,65 s**
  > Làm điều Kim không biết làm với em. Nhìn em như một người đàn bà, và muốn em như một người đàn bà.

[HÌNH/ÂM — KHÔNG ĐỌC: Montage nhiều đêm ô tô đỗ bên vệ đường thuộc địa cách Hà Nội năm cây số, cánh đồng mênh mông, cây gạo đứng lặng dưới trăng, trong xe đèn nhỏ xanh mờ, cửa kính phủ hơi nước, bóng hai người gần lại sau kính mờ, không tả trực diện | AMB: cánh đồng đêm, dế kêu, gió qua lúa, ô tô xa rất thưa | FOLEY: cửa xe khép khẽ, da ghế cọ nhau, vải lụa sột soạt, hơi thở gần | LẶNG: giữ tiếng dế và gió đồng sau lời dẫn]

- **T216 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Sau chuyến Lạng Sơn, ô tô của Tân thành căn phòng kín đáo nhất Hà Nội. Nhiều đêm hắn lái ra đường thuộc địa cách thành phố năm cây số, đỗ bên vệ đường vắng giữa cánh đồng mênh mông, cây gạo hoặc cây xoan đứng lặng dưới trăng. Hắn tắt máy, mở đèn nhỏ xanh mờ. Ánh đèn lướt trên cổ Huyền, bờ vai vừa lộ khi tóc đen dài trượt xuống một bên, đường cong dưới áo dài mỏng đã nới cổ. Tân kéo cô lại gần, son cô lem lên cổ áo vét trắng, vòng tay cô qua cổ hắn, hơi thở quyện mùi da ghế, rượu đỏ và cỏ đêm ngoài kính mờ hơi nước. Chuyện trong xe không còn dừng ở nụ hôn. Huyền biết mình phản bội chồng, cũng biết lần đầu sau Lưu có người đàn ông muốn cô đến cùng, không khêu dậy rồi quay lưng bỏ mặc như Kim.

- **T217 · TÂN · nghỉ 0,65 s**
  > Ngày mười lăm này, năm giờ sáng, em ra ga Hàng Cỏ. Anh lấy hai vé vào Sài Gòn, từ đó mình sang Pháp. Đeo vòng ngọc anh tặng, anh sẽ nhận ra em giữa sân ga.

- **T218 · HUYỀN · nghỉ 0,65 s**
  > Anh hứa thật không? Hay anh chỉ hứa trong chiếc xe này, khi trời tối và không ai nhìn thấy?

- **T219 · TÂN · nghỉ 0,65 s**
  > Anh sẽ viết thư cho em. Ghi rõ ngày, rõ ga, rõ giờ. Thế đã đủ thật chưa?

[HÌNH/ÂM — KHÔNG ĐỌC: Tân đeo vòng ngọc vào cổ tay Huyền trong ánh đèn xanh mờ, vòng ngọc lạnh trên cổ tay đang nóng, son đỏ còn lem trên cổ áo hắn | AMB: cánh đồng đêm, dế kêu, gió qua cây gạo | FOLEY: vòng ngọc chạm khẽ vào đồng hồ tay Tân, khóa cửa xe bấm lại, động cơ nổ máy]

- **T220 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Xe quay về Hà Nội, Huyền ngồi im, tóc rối, son phai một nửa, tay nắm vòng ngọc lạnh. Cô vừa thỏa mãn, vừa sợ, vừa tự lừa đó là tình yêu. Sâu trong lòng, cô biết Tân chưa từng hỏi cô buồn chuyện gì như Lưu; hắn chỉ làm cô quên buồn trong xe tối. Nhưng với người đàn bà bị chồng bỏ mặc mỗi đêm, quên buồn cũng đủ giống được yêu, ít nhất vài tháng đầu.

[HÌNH/ÂM — KHÔNG ĐỌC: Ô tô đỗ trước cổng nhà Kim, Kim đứng ở cửa cười nhìn đồng hồ, Huyền bước xuống chỉnh tà áo, Tân ngồi sau tay lái gật đầu chào | AMB: phố Hà Nội về đêm, cổng nhà Kim, người hầu đi lại xa | FOLEY: cửa xe đóng, giày cao gót chạm gạch, then cổng mở]

- **T221 · KIM · nghỉ 0,45 s**
  > Ngần ấy việc mà đi chóng nhỉ. Nói chứ có xe cũng tiện thật.

- **T222 · NGƯỜI DẪN · nghỉ 1,40 s**
  > Kim không biết chiếc xe ấy vừa đưa vợ mình đi đâu. Anh ta chỉ biết từ hôm ấy, người ta ở quán cà phê bắt đầu nhắc tên Huyền rồi cười. Và anh ta dặn người hầu một câu: thư lạ gửi cho bà, phải trình ông trước.

[HÌNH/ÂM — KHÔNG ĐỌC: Cổng nhà Kim đóng, ô tô Tân xa dần, Huyền vào nhà tay chạm vòng ngọc dưới tay áo; cắt sang buổi sáng người hầu cầm thư | AMB: phố đêm chuyển J-cut sang room tone nhà Kim buổi sáng | FOLEY: then cổng cài, giày cao gót xa dần, phong thư sột soạt]

---

## Cảnh 12 — Lá thư trình lên buổi sáng

[HÌNH/ÂM — KHÔNG ĐỌC: Phòng khách nhà Kim buổi sáng, người hầu trình phong thư lên bàn trước mặt Kim, Huyền chưa xuống | AMB: room tone nhà Kim buổi sáng, phố ngoài cổng, người hầu đi lại xa | FOLEY: phong thư đặt lên bàn, tách trà chạm đĩa, ghế Kim dịch]

- **T223 · NGƯỜI HẦU · nghỉ 0,45 s**
  > Thưa ông, người của ông Tân đưa thư cho bà. Ông dặn thư lạ gửi bà phải trình ông trước, nên con đem lên ngay.

- **T224 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Kim đọc thư lần đầu ngay buổi sáng ấy. Thư Tân ghi ngày mười lăm, năm giờ sáng, ga Hàng Cỏ, hai vé vào Sài Gòn nối chuyến sang Pháp, dặn Huyền mang áo trắng và nhật ký, đeo vòng ngọc để hắn nhận ra, đừng để Kim biết. Không có vỡ lở đêm trước rồi hôm sau mới đọc. Chỉ một lá thư, một người hầu làm đúng lệnh, và người chồng đọc lời hẹn bỏ trốn trước khi vợ chạm vào phong bì.

[HÌNH/ÂM — KHÔNG ĐỌC: Huyền bước vào phòng khách, thấy thư mở trên bàn và mặt Kim; tay cô chạm tay áo nơi vòng ngọc giấu dưới vải | AMB: room tone phòng khách lặng, đồng hồ xa | FOLEY: giày cao gót dừng trên gạch hoa, giấy thư bị Kim nắm chặt]

- **T225 · HUYỀN · nghỉ 0,35 s**
  > Anh đọc thư của em à?

- **T226 · KIM · nghỉ 0,65 s**
  > Thư của Tân hẹn vợ tôi ngày mười lăm ra ga Hàng Cỏ, đeo vòng ngọc để hắn nhận ra. Vòng đâu?

[HÌNH/ÂM — KHÔNG ĐỌC: Huyền kéo tay áo lộ vòng ngọc trên cổ tay, không giấu nữa | AMB: room tone phòng khách | FOLEY: vải tay áo sột soạt, vòng ngọc chạm mép bàn rất khẽ]

- **T227 · HUYỀN · nghỉ 0,35 s**
  > Đây. Em không chối.

- **T228 · KIM · nghỉ 0,45 s**
  > Tôi bảo mợ tiếp bạn tôi cho chu đáo. Tôi không bảo mợ nhận vòng, nhận thư, hẹn ngày bỏ trốn với hắn.

- **T229 · HUYỀN · nghỉ 0,75 s**
  > Anh kéo ghế đặt em sát Tân, dặn em cười, rót rượu, đừng làm anh mất mặt. Nhưng người bước qua giới hạn là em. Em biết Tân trăng hoa. Em biết câu “em là người đầu tiên” đáng ngờ. Em vẫn giữ hẹn. Phần ấy em không đổ cho anh được.

- **T230 · HUYỀN · nghỉ 0,75 s**
  > Anh nhìn em như mặt mũi của anh. Tân nhìn em như một người đàn bà. Em muốn được khao khát. Em cũng muốn trả thù anh, xem món đồ anh đem khoe tự bỏ đi thì anh còn cười trước thiên hạ được không. Và em muốn tin mình còn một lối ra. Ba điều ấy không đẹp, nhưng đều là của em.

[HÌNH/ÂM — KHÔNG ĐỌC: Kim đứng dậy, thư và nhẫn cưới rộng trên bàn, Huyền đứng đối diện không cúi đầu | AMB: room tone phòng khách, phố ngoài cổng xa | FOLEY: ghế đẩy ra sau, giấy thư đặt xuống bàn]

- **T231 · KIM · nghỉ 0,75 s**
  > Mợ tưởng tôi chỉ giận vì mất mặt à? Tôi khoe vợ khắp Hà Nội, nịnh Tân như thần tài vì mối làm ăn trong tay hắn. Giờ hắn hẹn vợ tôi ra ga, cả phố cười vào mặt tôi, mối làm ăn cũng tan. Tôi chịu được vợ không thương tôi. Tôi không chịu được bị vợ và bạn làm ăn cùng lừa một lúc.

- **T232 · HUYỀN · nghỉ 0,45 s**
  > Anh đau vì mất em, hay vì mất món hàng đẹp nhất và mối làm ăn lớn nhất trong cùng một buổi sáng?

- **T233 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Không ai trong phòng vô tội hoàn toàn. Kim mở cửa, kéo ghế, dùng vợ làm cầu nối mối làm ăn. Huyền biết Tân không đáng tin vẫn bước qua giới hạn. Tân hẹn ngày, ga, giờ rồi để người đàn bà đeo vòng ngọc tự chịu trận. Ba người cùng dựng bẫy, mỗi người chỉ nhìn thấy phần bẫy của người khác.

[HÌNH/ÂM — KHÔNG ĐỌC: Kim chỉ tay về phía cầu thang xuống bếp, người hầu đứng lặng ngoài cửa | AMB: room tone nhà Kim, bếp xa dưới nhà | FOLEY: chìa khóa phòng lầu đặt lên bàn, ghế dịch]

- **T234 · KIM · nghỉ 0,65 s**
  > Từ hôm nay mợ xuống bếp ở. Áo gấm, trang sức, phòng lầu, tôi thu lại hết. Tôi chưa đuổi mợ đi vì không muốn thiên hạ cười thêm. Nhưng nhà này không còn bà tham tá nữa.

[HÌNH/ÂM — KHÔNG ĐỌC: Huyền tháo nhẫn cưới rộng đặt cạnh lá thư trên bàn | AMB: room tone phòng khách lặng | FOLEY: nhẫn chạm mặt bàn gỗ, giấy thư sột soạt]

- **T235 · HUYỀN · nghỉ 0,45 s**
  > Nhẫn này từ ngày cưới đã không vừa. Anh giữ mà sửa cho người sau. Nhớ đo kỹ hơn.

[HÌNH/ÂM — KHÔNG ĐỌC: Phòng lầu, áo gấm và trang sức để riêng một bên, Huyền mở đáy rương lấy áo trắng, đôi vòng và kiềng hồi môn, giày cao gót mòn gót, khăn tay tiền, sách của Lưu, nhật ký; Kim đứng ở cửa | AMB: room tone phòng lầu, phố ngoài cửa sổ xa | FOLEY: nắp rương mở, vải áo trắng sột soạt, vòng hồi môn chạm nhau, sách đặt vào rương]

- **T236 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Trên phòng lầu, Huyền để áo gấm và trang sức cưới riêng một bên. Cô chỉ lấy những thứ dưới đáy rương: áo trắng mẹ gấp, đôi vòng và cái kiềng hồi môn, giày cao gót đầu tiên đã mòn gót, khăn tay tiền mừng tuổi, sách của Lưu và cuốn nhật ký. Kim nhìn chiếc rương rồi nói rương phải ở lại, xuống bếp thì tay không mà xuống.

- **T237 · HUYỀN · nghỉ 0,75 s**
  > Áo trắng mẹ gói, đôi vòng cái kiềng hồi môn của cha mẹ cho em, giày đầu tiên em tự mua, khăn tay tiền mừng tuổi, sách của em trước khi vào nhà anh, nhật ký của em. Anh mua đám cưới, áo gấm, tiếng cười trước khách. Mấy thứ đáy rương này anh chưa từng mua.

[HÌNH/ÂM — KHÔNG ĐỌC: Huyền tháo vòng ngọc gói vào khăn tay đặt vào rương, khóa rương, tự kéo rương qua mặt Kim xuống cầu thang bếp | AMB: room tone nhà Kim, bếp dưới nhà, phố xa | FOLEY: vòng ngọc chạm khăn tay, khóa rương bấm, bánh rương lăn trên gạch, cầu thang gỗ kêu]

- **T238 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Huyền tháo vòng ngọc, gói vào khăn tay cùng số tiền còn lại, đặt vào rương rồi khóa lại. Cô tự kéo rương qua mặt Kim, xuống bếp, không nhờ người hầu, không khóc. Trên lầu, Kim cầm lá thư và chiếc nhẫn cưới rộng. Dưới bếp, Huyền ngồi cạnh chiếc rương chứa toàn những thứ không ai mua được của cô.

- **T239 · KIM · nghỉ 0,45 s**
  > Ngày mười lăm mà mợ ra ga thì đừng mong quay lại nhà này nữa.

- **T240 · HUYỀN · nghỉ 0,45 s**
  > Em biết. Vì thế em phải tự quyết mình ra ga để làm gì.

- **T241 · NGƯỜI DẪN · nghỉ 1,60 s**
  > Ngày mười lăm còn ba ngày. Thư đã bị đọc, vòng ngọc đã nằm trong đáy rương, Huyền đã bị giáng xuống bếp. Cô chưa biết mình sẽ ra ga Hàng Cỏ để đi cùng Tân, hay để hỏi hắn trước thiên hạ lời hứa ấy đáng giá bao nhiêu.

[HÌNH/ÂM — KHÔNG ĐỌC: Xó bếp tối, Huyền ngồi cạnh rương khóa, trên lầu tiếng Kim đi lại xa; cắt sang ga Hàng Cỏ năm giờ sáng ba ngày sau | AMB: room tone bếp đêm chuyển J-cut sang ga tàu buổi sớm, còi xa, hành khách | FOLEY: khóa rương chạm tay, bánh rương lăn xa dần]

---

## Cảnh 13 — Ngày mười lăm và chuyến tàu vào Nam

[HÌNH/ÂM — KHÔNG ĐỌC: Montage nén: ga Hàng Cỏ năm giờ sáng Huyền kéo rương đeo vòng ngọc; Tân xuất hiện với hành lý và một vé tàu; hộp hai nhẫn kim cương đặt lên mặt bàn ga như thanh toán; mưa đêm phố Hà Nội; cổng nhà Kim và cổng nhà ông phán đóng; phòng trọ rẻ gần ga; tờ báo ảnh Tân chấm thi hoa hậu Sài Gòn; đôi vòng và kiềng hồi môn trên quầy cầm đồ; tàu vào Nam chuyển bánh | AMB: ga tàu buổi sớm, mưa phố đêm, room tone phòng trọ, quán nước ven đường, tiệm cầm đồ yên tĩnh, tàu rời ga | FOLEY: bánh rương lăn, hộp nhẫn chạm bàn, then cổng cài, giấy báo mở, vòng hồi môn chạm mặt kính, tiền giấy đếm, còi tàu xa]

- **T242 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Ngày mười lăm, Huyền ra ga Hàng Cỏ, kéo rương, đeo vòng ngọc, chờ hai vé vào Sài Gòn rồi sang Pháp như Tân hứa trong thư. Tân đến muộn với hành lý chất sẵn và chỉ một vé đi Hải Phòng nối chuyến sang Pháp, ghi tên hắn. Hắn nói say tình nên hứa bừa, nhắc hôn nhân làm hại ái tình, thú nhận luôn có dăm bảy cô nhân tình, rồi đặt hai nhẫn kim cương lên bàn nhẹ như thanh toán một bữa ăn. Huyền nhìn rất lâu, đẩy thẳng chúng ngược về phía hắn.

- **T243 · HUYỀN · nghỉ 0,65 s**
  > Anh cất đi. Em mất nhiều thứ rồi, nhưng không nhận tiền bố thí để anh đi yên thân đâu. Ái tình của anh chỉ sống được trong xe tối bên cánh đồng. Ra đến sân ga sáng rõ, nó chết.

- **T244 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Đêm ấy mưa, túi Huyền còn đúng mấy hào. Cô lê về ngôi nhà vừa nhốt mình dưới bếp, cửa trước khóa, phải vòng cửa bếp. Thiên hạ đã đồn vợ tham tá theo bạn chồng. Kim ép cô ký thú tội đem tiền chồng tiêu hoang với nhân tình để giữ mặt và mối làm ăn. Cổng nhà Kim đóng, cổng cha mẹ cũng đóng, mẹ khóc sau khe cửa không dám mở. Tên tử tế của Huyền mất sạch trong vài ngày. Cô ở phòng trọ rẻ gần ga, tiền khăn tay vơi dần, vòng ngọc vẫn giữ làm bằng chứng duy nhất lời hứa từng tồn tại.

- **T245 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Ít lâu sau, báo đăng ảnh Tân chấm thi hoa hậu ở Sài Gòn, được tung hô là nhà đạo đức trọng phụ nữ, hóa ra chưa sang Pháp. Huyền đọc đi đọc lại, tay nắm vòng ngọc trắng khớp. Kẻ bỏ cô giữa sân ga, đưa nhẫn trả công như mua món hàng, sắp ngồi ghế giám khảo để thiên hạ tung hô tử tế.

- **T246 · HUYỀN · nghỉ 0,75 s**
  > Anh chấm thi hoa hậu à? Anh trọng phụ nữ à? Được. Em vào Sài Gòn. Không phải để níu anh. Em vào để đứng trước mặt anh và đám đông tung hô anh, hỏi một câu thôi: lời hứa ở ga Hàng Cỏ, anh định trả bằng hai chiếc nhẫn thật sao?

- **T247 · NGƯỜI DẪN · nghỉ 1,40 s**
  > Huyền bán đôi vòng và cái kiềng hồi môn cha mẹ trao ngày cưới. Tiền đủ vé tàu vào Sài Gòn, mười ngày phòng trọ rẻ và cơm dè sẻn nếu không ốm, không bị lừa, không chờ quá lâu. Khăn tay tiền từng tính đủ hai vé trốn với Lưu nay rỗng không, cô gấp ngay ngắn để dưới áo trắng. Tàu vào Nam chuyển bánh lúc trời chưa sáng. Huyền ôm rương cạnh cửa sổ, cổ tay còn vòng ngọc của kẻ bỏ cô giữa sân ga. Sài Gòn rộng hơn một sân ga, mười ngày ngắn hơn một lời hứa, tiền trong túi cạn nhanh hơn cô tưởng.

[HÌNH/ÂM — KHÔNG ĐỌC: Tàu vào Nam rời ga, Hà Nội lùi sau cửa sổ, Huyền ôm rương, khăn tay rỗng gấp dưới áo trắng trong rương hé mở | AMB: tàu chạy, bánh sắt tăng tốc, gió qua cửa sổ toa | FOLEY: còi tàu xa, rương chạm thành ghế, giấy vé gấp lại | J/L-CUT: tiếng tàu kéo sang phố Sài Gòn mưa rào cảnh 14]

---

## Cảnh 14 — Mười ngày ở Sài Gòn và cuốn sổ nợ tên Hồng

[HÌNH/ÂM — KHÔNG ĐỌC: Montage Sài Gòn mười ngày: Huyền kéo rương hỏi khách sạn hoa hậu, tòa báo, rạp hát; lịch phòng trọ gạch từng ngày; túi tiền nhẹ dần; cửa sổ gác hai tấm rèm bị bàn tay kéo sập; mưa Sài Gòn, phố đèn vàng, xích lô | AMB: phố Sài Gòn, mưa rào, khách sạn đông khách, tòa báo máy in xa, tàu điện | FOLEY: bánh rương trên vỉa hè ướt, giấy báo lật, đồng xu đếm ít dần, rèm cửa sổ kéo sập, cửa khách sạn đóng]

- **T248 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Sài Gòn không có sân ga để Huyền chờ Tân nhận ra vòng ngọc. Cô hỏi khách sạn ban giám khảo hoa hậu, người ta bảo ông Tân rời đi hôm qua; đến tòa báo, ảnh chụp đã mấy hôm, không ai biết hắn đi đâu. Một buổi chiều cô lần ra nhà Tân ở tạm, nhắn có người từ Hà Nội vào đợi. Người hầu nói ông chủ đi vắng. Trên cửa sổ gác hai, một bàn tay vội kéo sập rèm. Mười ngày tiền phòng và cơm dè sẻn cạn nhanh: ngày thứ ba còn một nửa, ngày thứ sáu chỉ đủ cháo, ngày thứ tám chủ trọ đòi tiền trước, ngày thứ mười Huyền sốt nằm trong phòng, rương dưới gầm giường, túi không còn đồng trả tiền buồng.

[HÌNH/ÂM — KHÔNG ĐỌC: Phòng trọ rẻ Sài Gòn, Huyền sốt trên giường sắt áo dài sờn tóc rối, rương dưới gầm giường; bà chủ Sài Gòn khoảng bốn mươi lăm tuổi áo đen mặt bình thường sắc sảo bưng cơm nóng vào, sổ nợ kẹp nách | AMB: room tone phòng trọ, mưa Sài Gòn ngoài cửa sổ, phố xa | FOLEY: bát cơm nóng đặt xuống bàn, thìa chạm bát, sổ nợ mở ra, bút chì ghi từng dòng]

- **T249 · BÀ CHỦ SÀI GÒN · nghỉ 0,65 s**
  > Cháu đói thì ăn đi đã. Tiền nong tính sau. Ở đây không ai để gái đói mà tiếp khách đâu. Đói thì mặt xanh, khách chê, tôi lỗ.

- **T250 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Huyền ăn rất nhanh rồi xấu hổ chậm lại. Cơm nóng ngon vì cô đói và sốt ba hôm. Bà chủ nhớ cô không ăn hành, hay đau đầu khi mưa, để dành cháo nóng những đêm khách về khuya. Tình người có thật, nhưng luôn nằm trong sổ tính toán. Ba hôm sau tiền được tính thật: phòng, cơm cháo, thuốc men, áo dài mới, phấn son, giày cao gót cho ra dáng cô gái khách sạn sang. Tổng ba mươi tám đồng ghi bút chì vào sổ nợ. Mỗi ngày cộng phòng và cơm; khách trả bao nhiêu bà chủ giữ phần lớn, trừ nợ một phần nhỏ.

- **T251 · BÀ CHỦ SÀI GÒN · nghỉ 0,75 s**
  > Giờ cô lấy gì trả tôi? Chồng đóng cổng, cha mẹ đóng cổng, túi không còn đồng nào. Thôi, ở lại đây làm. Cơm, áo, giường nằm có cả. Cô tiếp một khách, tôi trừ nợ một phần. Cô không tiếp, mỗi ngày tiền phòng, tiền cơm, tiền thuốc lại cộng vào sổ. Nợ không tự nhỏ đi đâu, cô ạ.

- **T252 · BÀ CHỦ SÀI GÒN · nghỉ 0,45 s**
  > Đời này ai chẳng bán một thứ gì. Người ta bán chữ, bán hàng. Mình bán nụ cười. Khác nhau mỗi cái biển hiệu.

[HÌNH/ÂM — KHÔNG ĐỌC: Cận cuốn sổ nợ bút chì: phòng, cơm, thuốc, áo, phấn, giày, tổng ba mươi tám đồng; tay Huyền nắm mép chăn nhìn rương dưới gầm giường | AMB: mưa Sài Gòn, room tone phòng trọ | FOLEY: bút chì gạch dưới con số tổng, sổ nợ khép lại]

- **T253 · HUYỀN · nghỉ 0,45 s**
  > Cha tôi gả tôi, chồng tôi dùng tôi, người tình trả giá tôi. Giờ đến bà.

- **T254 · BÀ CHỦ SÀI GÒN · nghỉ 0,45 s**
  > Ở đây ít ra cô biết rõ giá của mình.

- **T255 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Câu nói của bà chủ đau nhất ở chỗ nó đúng một nửa. Ngoài kia, người ta dùng Huyền mà còn chẳng cần sòng phẳng. Bà ta chẳng cần lớn tiếng dọa nạt. Chỉ cần một món nợ không trả nổi là đủ khóa cửa.

- **T256 · BÀ CHỦ SÀI GÒN · nghỉ 0,45 s**
  > Tên cô là gì để tôi ghi sổ? Tên thật thì khách hỏi, người quen ở Hà Nội nghe được lại phiền cho cô.

- **T257 · HUYỀN · nghỉ 0,45 s**
  > Bà ghi sổ đi. Đừng ghi tên thật. Ghi là Hồng.

[HÌNH/ÂM — KHÔNG ĐỌC: Bút chì ghi vào sổ nợ hai chữ cô Hồng và con số ba mươi tám đồng; Huyền tháo vòng ngọc đặt lên bàn, bà chủ cầm vòng ngọc bỏ vào hộp khóa | AMB: mưa Sài Gòn nhỏ dần, phố đêm xa | FOLEY: bút chì viết trên giấy, vòng ngọc chạm mặt bàn, hộp khóa bấm lại, sổ nợ khép]

- **T258 · BÀ CHỦ SÀI GÒN · nghỉ 0,65 s**
  > Vòng ngọc này tôi giữ làm tin. Khi nào cô trả hết ba mươi tám đồng, tôi trả lại. Còn rương của cô, áo trắng, sách vở, giày cũ mòn gót, tôi không lấy. Mấy thứ ấy không đáng tiền, giữ lại mà nhớ mình là ai cũng được.

- **T259 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Từ đêm ấy, sổ nợ không còn Huyền con gái ông phán, vợ tham tá Kim, người từng kéo rương ra ga Hàng Cỏ chờ một lời hứa. Chỉ còn cô Hồng, ba mươi tám đồng, mỗi ngày cộng phòng và cơm. Nợ ghi bút chì, tẩy đi viết lại rất dễ; đời Huyền thì không tẩy được. Áo trắng mẹ vẫn giặt sạch, phơi sau sân nhà chứa cạnh áo dài đỏ. Sách Lưu mốc dần dưới chiếu, giày cao gót đầu tiên mòn gót dưới gầm giường. Nhật ký được giấu kỹ nhất vì là nơi duy nhất tên thật còn viết đúng. Bà chủ không biết câu hỏi thời thơ ấu của Huyền với mẹ, cũng không cần biết. Chính Huyền nhớ mẹ từng bảo bao giờ lấy chồng khắc rõ. Nay cô đã lấy chồng, theo nhân tình, vào Sài Gòn tìm kẻ đạo đức giả, và điều rõ nhất là cuốn sổ nợ ghi tên người khác.

[HÌNH/ÂM — KHÔNG ĐỌC: Đêm đầu tiên phòng nhỏ đèn đỏ, Huyền mở cuốn nhật ký giấu trong lớp lót rương, viết một dòng rồi khép lại, không tả khách | AMB: room tone phòng nhỏ, tiếng hát và ly rượu muffled ngoài phòng khách, phố Sài Gòn đêm xa | FOLEY: bút viết giấy một dòng, nhật ký khép, then cửa cài | LẶNG: giữ room tone rất nhẹ, không nhạc]

- **T260 · NGƯỜI DẪN · nghỉ 2,50 s**
  > Đêm đầu tiên sau cánh cửa đèn đỏ, Huyền mở cuốn nhật ký, viết vỏn vẹn một dòng: hôm nay tôi không soi gương.

[HÌNH/ÂM — KHÔNG ĐỌC: Sáng hôm sau phòng trọ Sài Gòn, Huyền trước gương nhỏ áo dài mới phấn son còn nguyên mắt khô; bà chủ đặt tách trà và sổ nợ lên bàn, trang mới cộng thêm tiền phòng hôm nay | AMB: phố Sài Gòn buổi sáng, xe kéo, hàng rong rao | FOLEY: tách trà chạm đĩa, sổ nợ mở ra, bút chì ghi thêm một dòng, cục tẩy mòn chà trên giấy]

- **T261 · BÀ CHỦ SÀI GÒN · nghỉ 0,65 s**
  > Đêm qua khách khen cô Hồng đẹp, biết nói chuyện. Tôi trừ cho cô hai đồng. Nhưng hôm nay tiền phòng và tiền cơm cộng thêm một đồng rưỡi. Nợ còn ba mươi bảy đồng rưỡi. Cô nghỉ một lát, tối nay có khách khác hỏi cô rồi.

- **T262 · HUYỀN · nghỉ 0,45 s**
  > Tiếp khách cả đêm chỉ trừ được nửa đồng sao?

- **T263 · BÀ CHỦ SÀI GÒN · nghỉ 1,20 s**
  > Cô tưởng khách trả tiền là tiền của cô hết à? Phòng này của tôi, áo phấn của tôi, khách do tôi kiếm. Cô chỉ có cái mặt đẹp và món nợ ba mươi tám đồng. Muốn hết nợ thì phải ở lại mà trả dần. Muốn bỏ đi thì để lại rương, áo trắng, sách vở gì trong đó cũng không đáng mười đồng đâu.

## Cảnh 15 — Cô Hồng ngoan lắm

[HÌNH/ÂM — KHÔNG ĐỌC: Phòng khách ngôi nhà ở phố đèn đỏ Sài Gòn về đêm, đèn vàng, bàn trà, khách đủ hạng; Huyền áo dài đỏ, tóc đen dài xõa, son đỏ, ngồi rót trà, đẹp nổi bật nhưng mắt mệt; bà chủ Sài Gòn áo đen đứng sau quầy sổ nợ | AMB: room tone ngôi nhà ở phố đèn đỏ, tiếng hát muffled qua vách, phố đêm Sài Gòn, mưa rào xa | FOLEY: ấm trà rót, chén chạm đĩa, ghế gỗ dịch, tiền giấy đặt lên bàn]

- **T264 · KHÁCH GIẢNG LUÂN LÝ · nghỉ 0,45 s**
  > Cái nhà này thật là nỗi nhục của phong hóa! Đàn bà con gái thời nay hư hỏng hết, lễ giáo còn đâu nữa?

- **T265 · HUYỀN · nghỉ 0,45 s**
  > Dạ, ông nói phải. Ông uống thêm chén trà cho ấm giọng rồi giảng tiếp ạ.

- **T266 · KHÁCH GIẢNG LUÂN LÝ · nghỉ 0,45 s**
  > Cho thêm ấm trà. Cô Hồng này ngoan, biết nghe. Khác hẳn bọn gái làng chơi ngoài kia.

[HÌNH/ÂM — KHÔNG ĐỌC: Huyền rót trà, cười đúng mực, mắt không cười; khách giảng luân lý ngồi lại, áo vét chỉnh tề, tay đặt tiền tip gấp tư lên bàn | AMB: tiếng hát qua vách, phố đêm, mưa nhỏ dần | FOLEY: trà rót đầy ấm, tiền giấy sột soạt, chén trà nâng lên]

- **T267 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Ông ban ngày giảng luân lý, tối chê phong hóa, rồi ngồi tới hai giờ sáng, về sau cùng. Ông thích gọi Huyền là Hồng vì Hồng ngoan, biết nghe, không làm ông phải nhớ mình đang ở đâu. Tên thật chỉ còn trong nhật ký giấu dưới chiếu. Tên giả được gọi ngọt hơn tên thật từng được gọi ở nhà chồng.

[HÌNH/ÂM — KHÔNG ĐỌC: Montage khách đủ hạng: ông làm thơ ca ngợi trinh tiết đọc thơ, ông quan Tây cười lớn, ông trẻ say khóc kể vợ ở nhà; Huyền rót trà, nghe, cười, tránh tay khách say rất khéo | AMB: phòng khách nhà chứa, nhạc khiêu vũ xa, phố đêm Sài Gòn | FOLEY: ly rượu chạm nhau, giấy thơ mở ra, ghế đổ khẽ rồi dựng lại, tiền lẻ đếm trên quầy]

- **T268 · KHÁCH LÀM THƠ · nghỉ 0,65 s**
  > Cô Hồng, tôi làm bài thơ ca ngợi người đàn bà trinh tiết, cô nghe xem có hay không. “Trinh tiết là ngọc quý trên đời…”

- **T269 · HUYỀN · nghỉ 0,45 s**
  > Thơ ông hay lắm. Ngọc quý thì phải giữ kỹ, đừng đem ra chỗ đông người kẻo rơi mất ạ.

- **T270 · BÀ CHỦ SÀI GÒN · nghỉ 0,45 s**
  > Cô Hồng nhà tôi biết nói chuyện lắm. Ông thương thì ở lại uống thêm ấm trà, tiền phòng tôi tính rẻ cho khách quen.

- **T271 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Ban đêm họ gặp nhau ở đây, ban ngày ra phố giả vờ không nhận ra ai. Tiện thật. Huyền học nhanh luật lệ: khách say rót trà loãng, khách khóc kể vợ nghe hết câu, khách thích thơ khen thơ hay, khách hỏi tên thật cười bảo em là Hồng. Cô không còn khóc sau mỗi đêm khách về; cô đếm tiền, trừ nợ, giặt áo trắng phơi sau sân, ngủ ngày để tối lại cười.

[HÌNH/ÂM — KHÔNG ĐỌC: Sáng sớm sau nhà chứa, áo trắng Huyền phơi cạnh áo dài đỏ các cô khác; Huyền ngồi đếm tiền lẻ trên bàn bếp, sổ nợ bút chì mở cạnh bát cháo nguội | AMB: sân sau nhà chứa buổi sáng, chim sẻ, phố Sài Gòn thức dậy | FOLEY: tiền lẻ đếm từng đồng, bút chì ghi sổ, thìa cháo chạm bát]

- **T272 · BÀ CHỦ SÀI GÒN · nghỉ 0,65 s**
  > Đêm qua khách tip nhiều, tôi trừ nợ cho cô ba đồng. Nhưng tiền áo, tiền phấn, tiền phòng hôm nay cộng hai đồng rưỡi. Nợ còn ba mươi bảy đồng. Cô Hồng ngoan thế này, trả dần rồi cũng hết.

- **T273 · HUYỀN · nghỉ 0,45 s**
  > Bà tính tiền phấn hai lần rồi. Hôm qua bà ghi một đồng, hôm nay lại ghi một đồng nữa, phấn trong hộp còn đầy.

- **T274 · BÀ CHỦ SÀI GÒN · nghỉ 0,75 s**
  > Cô sành rồi đấy. Thôi, tôi tẩy bớt nửa đồng. Nhưng vòng ngọc tôi vẫn giữ làm tin, địa chỉ nhà cha cô và nhà chồng cô tôi cũng ghi trong sổ rồi. Cô bỏ đi thì tôi cho người ra Hà Nội hỏi thăm, xem ông phán với cậu Kim có muốn nhận lại cô Hồng không.

[HÌNH/ÂM — KHÔNG ĐỌC: Cận sổ nợ bút chì: tên Hồng, nợ ba mươi sáu đồng rưỡi sau khi tẩy nửa đồng; bên cạnh là vòng ngọc trong hộp gỗ nhỏ bà chủ giữ, địa chỉ nhà ông phán và nhà Kim ghi ở trang sau | AMB: bếp nhà chứa buổi sáng, phố xa | FOLEY: cục tẩy mòn chà giấy, bút chì viết lại con số, hộp gỗ khép lại]

- **T275 · NGƯỜI DẪN · nghỉ 1,40 s**
  > Huyền không bỏ đi được không phải vì cửa khóa. Cửa ban ngày vẫn mở, phố Sài Gòn vẫn đông, tàu về Hà Nội vẫn chạy. Cô không đi được vì túi rỗng, người yếu, vòng ngọc bị giữ, địa chỉ nhà cha và nhà chồng nằm trong sổ nợ, hai cánh cổng Hà Nội đã đóng từ lâu. Bà chủ chẳng cần xích cô; chỉ cần sổ bút chì tẩy đi viết lại rất dễ, còn đời Huyền không tẩy được.

---

## Cảnh 16 — Cười lên, mắt cũng phải cười

[HÌNH/ÂM — KHÔNG ĐỌC: Phòng nhỏ nhà chứa Sài Gòn, gương trang điểm, phấn son dùng chung, áo dài đỏ treo cạnh áo trắng ngả vàng; Huyền ngồi trước gương tập cười, bà chủ Sài Gòn đứng sau lưng | AMB: room tone phòng nhỏ, tiếng hát qua vách, phố đêm bắt đầu lên đèn | FOLEY: hộp phấn mở, cọ phấn chạm má, ghế trang điểm dịch khẽ]

- **T276 · BÀ CHỦ SÀI GÒN · nghỉ 0,35 s**
  > Cười lên. Mắt cũng phải cười.

- **T277 · HUYỀN · nghỉ 0,35 s**
  > Cười thế này được chưa ạ?

- **T278 · BÀ CHỦ SÀI GÒN · nghỉ 0,45 s**
  > Được. Khách thích cô Hồng cười như thế. Buồn thì để sau bếp, ra phòng khách là phải vui.

- **T279 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Được đến mức chính Huyền cũng không phân biệt nổi đâu là giả. Ở nhà cha, cô bị dạy nhường nhịn. Ở nhà Kim, cô bị dạy cười tiếp khách cho chồng nở mặt. Ở nhà chứa, bà chủ dạy cười bằng cả mắt. Ba nơi đều cần nụ cười của cô, chỉ khác cái biển hiệu treo ngoài cửa.

[HÌNH/ÂM — KHÔNG ĐỌC: Montage nửa năm: lịch sổ nợ gạch từng tháng, áo trắng ngả vàng dần, sách Lưu mốc ẩm dưới chiếu, giày cao gót đầu tiên mòn gót để góc phòng, Huyền rót trà, nghe khách, đếm tiền, ngủ ngày ăn đêm | AMB: nhà chứa Sài Gòn qua nhiều đêm mưa nắng, phố, tàu điện xa | FOLEY: bút chì gạch lịch, tiền lẻ đếm, ấm trà rót, mưa trên mái tôn]

- **T280 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Nửa năm ở Sài Gòn, nợ vơi rất chậm. Có đêm khách tip nhiều bà chủ trừ ba đồng, sáng sau cộng phòng, cơm, áo, phấn, nợ lại gần như cũ. Huyền học mặc cả nửa đồng tiền phấn, tránh khách say, nghe đàn ông khóc kể vợ mà không khóc theo. Cô vẫn giặt áo trắng, giấu nhật ký dưới chiếu, nhớ tên thật khi viết. Chỉ nụ cười ngày càng giống thật.

[HÌNH/ÂM — KHÔNG ĐỌC: Phòng khách nhà chứa, bà chủ Sài Gòn đưa sổ nợ và hộp gỗ đựng vòng ngọc cho một người đàn bà khác khoảng bốn mươi lăm tuổi, áo đen, mặt bình thường sắc sảo; Huyền đứng sau rèm nghe | AMB: room tone nhà chứa ban ngày, phố Sài Gòn, xe kéo qua cổng | FOLEY: sổ nợ lật trang, hộp gỗ mở rồi khép, tiền giấy đếm nhanh]

- **T281 · BÀ CHỦ SÀI GÒN · nghỉ 0,75 s**
  > Cô Hồng này đẹp, ngoan, biết nói chuyện, nợ còn ba mươi lăm đồng, vòng ngọc tôi giữ làm tin, địa chỉ nhà cha và nhà chồng ở Hà Nội ghi đủ trong sổ. Bà mua món nợ này, đưa cô ấy về Hà Nội, khách ngoài ấy thích gái Hà Nội nói giọng Bắc, giá cao hơn Sài Gòn.

- **T282 · BÀ CHỦ HÀ NỘI · nghỉ 0,65 s**
  > Ba mươi lăm đồng nợ, mặt đẹp, biết cười bằng mắt, lại có vòng ngọc làm tin. Tôi mua. Nhưng cô ấy có bỏ trốn không?

- **T283 · BÀ CHỦ SÀI GÒN · nghỉ 0,65 s**
  > Không tiền, không nơi đi, cha mẹ đóng cổng, chồng đóng cổng, sổ nợ ghi tên Hồng, vòng ngọc trong tay bà. Cô ấy chạy đi đâu? Về Hà Nội càng tốt, càng sợ người quen nhận ra, càng phải ngoan.

[HÌNH/ÂM — KHÔNG ĐỌC: Huyền sau rèm nắm chặt mép áo, nghe món nợ của mình được mua bán như một món hàng; rương nhỏ dưới chân có áo trắng ngả vàng, sách Lưu mốc, giày mòn gót, khăn tay rỗng, nhật ký giấu kỹ | AMB: nhà chứa ban ngày yên tĩnh, phố xa | FOLEY: vải rèm sột soạt, quai rương kêu khẽ, sổ nợ khép lại]

- **T284 · HUYỀN · nghỉ 0,35 s**
  > Bà bán tôi về Hà Nội à?

- **T285 · BÀ CHỦ HÀ NỘI · nghỉ 0,65 s**
  > Tôi mua nợ của cô, không mua cô. Nghe cho sang tai một chút. Về Hà Nội, cô vẫn là Hồng, vẫn cười bằng mắt, vẫn trả dần. Khác mỗi thành phố thôi.

- **T286 · NGƯỜI DẪN · nghỉ 1,60 s**
  > Huyền về Hà Nội bằng chuyến tàu từng mơ đi cùng Tân, nhưng không có hai vé hay lời hứa sang Pháp, chỉ có sổ nợ ba mươi lăm đồng, vòng ngọc bị giữ làm tin và bà chủ mới cầm địa chỉ nhà cha, nhà chồng. Thành phố cũ vẫn đó, cổng ông phán và cổng Kim vẫn đóng. Chỉ Huyền không còn được gọi bằng tên thật khi bước xuống ga.

---

## Cảnh 17 — Ba đồng và bát chè của Duyên

[HÌNH/ÂM — KHÔNG ĐỌC: Ngôi nhà ở phố đèn đỏ Hà Nội, phòng khách đèn vàng, khách quen Hà Nội, Huyền áo dài đỏ rót trà; bà chủ Hà Nội áo đen ngồi quầy sổ nợ, hộp gỗ vòng ngọc khóa trong ngăn kéo | AMB: room tone ngôi nhà ở phố đèn đỏ, tiếng hát muffled qua vách, phố đèn đỏ đêm, tàu điện leng keng xa | FOLEY: ấm trà rót, tiền giấy đếm, ngăn kéo khóa, chén chạm đĩa]

- **T287 · KHÁCH HÀ NỘI · nghỉ 0,45 s**
  > Cô Hồng giọng Bắc nghe êm thật. Ở Sài Gòn lâu chưa mà nói chuyện khéo thế?

- **T288 · HUYỀN · nghỉ 0,45 s**
  > Dạ, em ở đâu cũng phải học nói cho khách vui thôi ạ. Ông uống thêm chén trà, đêm nay trời lạnh.

- **T289 · BÀ CHỦ HÀ NỘI · nghỉ 0,45 s**
  > Cô Hồng nhà tôi ngoan lắm, khách quen ai cũng thương. Ông ở lại thêm ấm trà, tôi tính giá người nhà.

- **T290 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Ở Hà Nội, Huyền sợ nhất gặp người quen. Cô cúi mặt khi khách mới vào, nghe giọng trước khi ngẩng lên, cười bằng mắt nhưng không nhìn thẳng quá lâu. Bà chủ Hà Nội biết điều ấy, giữ sổ kỹ, nhắc địa chỉ nhà ông phán và nhà Kim mỗi khi cô mệt muốn nghỉ. Nợ vơi rất chậm: trả bà chủ, tiền áo, tiền phấn, còn lại ba đồng.

[HÌNH/ÂM — KHÔNG ĐỌC: Sau bếp nhà chứa Hà Nội, cô gái mới tên Duyên khóc, áo dài chưa quen, son lem, bị khách ép uống rượu; Huyền đặt bát chè đậu xanh trước mặt Duyên, ba đồng tiền lẻ vừa trả xong để trên bàn | AMB: bếp nhà chứa, khách cười ngoài phòng khách, phố đêm xa | FOLEY: bát chè chạm bàn gỗ, thìa chạm thành bát, tiếng khóc nén lại, tiền lẻ đặt xuống]

- **T291 · DUYÊN · nghỉ 0,45 s**
  > Chị Hồng, em không uống được rượu nữa. Khách cứ ép, bà chủ bảo phải cười, em cười không nổi.

- **T292 · HUYỀN · nghỉ 0,65 s**
  > Ăn đi em. Chè đậu xanh còn nóng. Ở đây mình bán nụ cười thôi. Đừng bán thêm nước mắt, không ai trả tiền cho nước mắt đâu.

- **T293 · DUYÊN · nghỉ 0,65 s**
  > Chị còn ba đồng, sao mua chè cho em? Chị để dành trả nợ không tốt hơn à?

- **T294 · HUYỀN · nghỉ 0,65 s**
  > Ba đồng không mua được vé tàu về nhà, cũng không chuộc được vòng ngọc. Mua bát chè cho em khóc xong còn sức mà cười tiếp, thế là đáng nhất rồi.

[HÌNH/ÂM — KHÔNG ĐỌC: Duyên ăn chè, nước mắt rơi vào bát; Huyền ngồi cạnh vá lại gấu áo dài đỏ cho Duyên, kim chỉ luồn qua vải, ngoài phòng khách khách gọi cô Hồng | AMB: bếp nhà chứa, tiếng khách gọi xa, phố đêm | FOLEY: kim chỉ kéo qua vải, bát chè đặt xuống, ghế bếp dịch khẽ]

- **T295 · BÀ CHỦ HÀ NỘI · nghỉ 0,45 s**
  > Hồng đâu? Khách quen hỏi cô Hồng kìa. Cười lên, mắt cũng phải cười, đừng để khách chờ.

- **T296 · HUYỀN · nghỉ 0,65 s**
  > Dạ, em ra ngay. Duyên, ăn hết bát chè rồi rửa mặt. Son lem thì dặm lại ít thôi, đừng tô đỏ quá, khách say lại tưởng em dễ dãi.

- **T297 · NGƯỜI DẪN · nghỉ 1,40 s**
  > Huyền ra phòng khách, cười bằng mắt như bà chủ dạy. Sau bếp, Duyên ăn nốt bát chè mua bằng ba đồng cuối cùng của cô. Ở nơi nợ ghi bút chì, tẩy đi viết lại rất dễ, Huyền vẫn giữ một điều không ghi vào sổ: biết thương đứa con gái khác đang khóc, dù chính mình không còn đồng nào mua đường về nhà.

---

## Cảnh 18 — Thầy thuốc không nhìn thẳng mắt

[HÌNH/ÂM — KHÔNG ĐỌC: Phòng nhỏ nhà chứa Hà Nội ban ngày, Huyền sốt nằm trên giường, áo dài đỏ treo cạnh áo trắng ngả vàng; thầy thuốc bắt mạch, kê đơn, mắt nhìn xuống giấy; bà chủ Hà Nội đứng ở cửa cầm sổ nợ | AMB: room tone phòng nhỏ, phố Hà Nội ban ngày xa, tiếng rao hàng rong | FOLEY: bút kê đơn sột soạt, cốc thuốc chạm bàn, sổ nợ mở ra]

- **T298 · HUYỀN · nghỉ 0,35 s**
  > Còn chữa được không, thưa thầy?

- **T299 · THẦY THUỐC · nghỉ 0,65 s**
  > Uống thuốc đều, nghỉ ngơi ít hôm, đừng tiếp khách khuya quá. Bệnh này phải kiêng, không kiêng thì khó khỏi.

- **T300 · BÀ CHỦ HÀ NỘI · nghỉ 0,65 s**
  > Nghỉ thì ai trả nợ? Tiền thuốc tôi ứng trước, tiền phòng hôm nay vẫn cộng vào sổ. Cô Hồng khách quen đang hỏi, nghỉ một đêm là mất bao nhiêu tiền, thầy có biết không?

- **T301 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Thầy thuốc kê đơn xong, không nhìn thẳng vào mắt Huyền. Cô chợt nhớ Kim ngày cưới cũng bệnh phong tình, phải kiêng, vậy mà hắn tự hào mình ngoan vì chưa năm lần bảy lượt như thiên hạ. Đàn ông bệnh thì được gọi là chuyện thường, còn được cưới vợ đẹp về khoe. Đàn bà bệnh trong nhà chứa thì thầy thuốc cũng không dám nhìn mặt, bà chủ chỉ hỏi nghỉ thì ai trả nợ.

[HÌNH/ÂM — KHÔNG ĐỌC: Chiều Hà Nội, Huyền đội khăn, áo dài sờn, đi mua thuốc qua phố quen; một người bạn gái cũ áo dài tân thời nhìn thấy cô, sững lại rồi quay đi | AMB: phố Hà Nội chiều, tàu điện leng keng, hàng rong rao | FOLEY: gói thuốc giấy sột soạt, giày cao gót mòn gót bước chậm, guốc bạn cũ bước vội qua]

- **T302 · BẠN GÁI CŨ · nghỉ 0,85 s**
  > Huyền? Không... chắc tôi nhầm người.

- **T303 · HUYỀN · nghỉ 2,50 s**
  > Vâng. Chị nhầm.

[HÌNH/ÂM — KHÔNG ĐỌC: Bạn gái cũ bước đi rất nhanh, không ngoái lại; Huyền đứng giữa phố cầm gói thuốc, tóc đen dài xõa, mặt đẹp mà mệt, người qua đường không ai dừng lại | AMB: phố Hà Nội chiều, xe kéo, tiếng rao xa dần | FOLEY: gói thuốc nắm chặt trong tay, bước chân Huyền chậm lại, gió thổi tà áo sờn]

- **T304 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Huyền nói “chị nhầm” nhẹ như trả lại món đồ không phải của mình. Bạn cũ từng cùng cô vào tiệm may, uốn tóc, chấm son đỏ, hỏi giày cao gót có làm mất thể thống không. Nay bạn nhận ra cô giữa phố Hà Nội rồi tự sửa thành nhầm người cho sạch mắt. Huyền cũng giúp bạn nhầm cho trọn: cô không còn là Huyền trong sổ nợ, ngoài phố cũng không nên là Huyền nữa.

[HÌNH/ÂM — KHÔNG ĐỌC: Đêm phòng nhỏ nhà chứa, Huyền mở rương: áo trắng ngả vàng, giày cao gót đầu tiên mòn gót, khăn tay rỗng gấp ngay ngắn, sách Lưu mốc ẩm, cuốn nhật ký giấu dưới lớp lót; bà chủ Hà Nội gõ cửa ngoài hành lang | AMB: room tone phòng nhỏ, tiếng hát muffled qua vách, phố đèn đỏ đêm | FOLEY: nắp rương mở, vải áo trắng sột soạt, trang nhật ký lật khẽ, tiếng gõ cửa ba cái]

- **T305 · BÀ CHỦ HÀ NỘI · nghỉ 0,65 s**
  > Hồng, uống thuốc xong chưa? Khách quen tới rồi, cười lên, mắt cũng phải cười. Bệnh thì bệnh, nợ vẫn phải trả.

- **T306 · HUYỀN · nghỉ 0,45 s**
  > Dạ, em ra ngay. Bà cho em một phút dặm lại son.

- **T307 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Huyền gấp áo trắng ngả vàng, đặt lên nhật ký. Áo mẹ gói thơm long não, cô từng mặc đi học, mơ mặc khi trốn với Lưu, phơi sau sân nhà chứa Sài Gòn cạnh áo dài đỏ. Nay áo ngả vàng, mặc chắc không vừa, vứt thì không nỡ. Cô dặm son, tập cười bằng mắt trong gương, rồi mở cửa ra phòng khách.

- **T308 · NGƯỜI DẪN · nghỉ 1,60 s**
  > Đêm ấy khách quen khen cô Hồng ngoan, biết nghe, cười đẹp. Không ai biết cô vừa sốt, bị bạn cũ nhận ra rồi sửa thành nhầm người, vừa gấp áo trắng ngả vàng lên nhật ký giữ tên thật. Trong sổ nợ, Hồng vẫn nợ ba mươi mấy đồng, mỗi ngày cộng phòng, thuốc, dầu đèn. Nhưng trong rương dưới gầm giường, Huyền bắt đầu nghĩ tới những trang giấy còn trống. Nếu không ai nghe cô nói hết một câu, cô sẽ viết hết đời mình, kể từ đầu, không cắt đoạn giữa rồi kết tội.

---

## Cảnh 19 — Áo trắng ngả vàng

[HÌNH/ÂM — KHÔNG ĐỌC: Phòng nhỏ ngôi nhà ở phố đèn đỏ Hà Nội sau nửa đêm, khách đã về; Huyền áo dài đỏ đã nới cổ, tóc đen dài xõa, ngồi bên rương mở: áo trắng ngả vàng, giày cao gót đầu tiên mòn gót, khăn tay rỗng gấp ngay ngắn, sách của Lưu mốc ẩm ở gáy, cuốn nhật ký giấu dưới lớp lót | AMB: room tone phòng nhỏ, tiếng hát muffled qua vách đã tắt, phố đèn đỏ thưa dần | FOLEY: nắp rương mở, vải áo trắng sột soạt, trang sách mốc lật khẽ, khăn tay gấp lại]

- **T309 · DUYÊN · nghỉ 0,45 s**
  > Chị Hồng, áo trắng này ngả vàng rồi, sao chị còn giữ? Mặc đi tiếp khách cũng không được, bán cũng chẳng ai mua.

- **T310 · HUYỀN · nghỉ 0,65 s**
  > Áo này mẹ chị gói cho ngày cưới. Trước đó chị mặc đi học. Có lần chị mơ mặc nó khi trốn với một người chịu nghe mình nói hết câu. Giờ mặc không vừa nữa. Vứt thì không nỡ.

[HÌNH/ÂM — KHÔNG ĐỌC: Huyền ướm áo trắng ngả vàng lên vai trước gương nhỏ, áo chật ở eo, tóc đen dài phủ xuống lưng; áo dài đỏ treo cạnh gương, son đỏ còn trên môi | AMB: room tone, phố đêm xa | FOLEY: vải áo trắng kéo khẽ, gương nhỏ chạm bàn, ghế dịch]

- **T311 · DUYÊN · nghỉ 0,45 s**
  > Người chịu nghe chị nói hết câu là ai? Anh Lưu trong cuốn sách mốc này à?

- **T312 · HUYỀN · nghỉ 0,85 s**
  > Ừ. Anh ấy không giàu, không có ô tô, chỉ có sách sờn gáy và thói quen nghe người ta hỏi đến cùng. Chị hỏi vì sao cha có hai vợ, mẹ chỉ có một chồng, mẹ có buồn không. Mẹ bảo bao giờ lấy chồng khắc rõ. Anh Lưu là người đầu tiên nghe ra chị hỏi mẹ có buồn không, chứ không chỉ hỏi vì sao cha được quyền.

- **T313 · DUYÊN · nghỉ 0,45 s**
  > Thế bây giờ chị rõ chưa?

- **T314 · HUYỀN · nghỉ 1,20 s**
  > Rõ rồi. Mẹ buồn, nhưng không được phép nói ra. Chị cũng buồn, nên mới phải viết ra. Không viết, người ta chỉ nhớ cô Hồng trong sổ nợ thôi.

[HÌNH/ÂM — KHÔNG ĐỌC: Bà chủ Hà Nội gõ cửa, cầm sổ nợ bút chì và đèn dầu nhỏ; ngăn kéo quầy khóa hộp gỗ vòng ngọc ở phòng ngoài | AMB: hành lang nhà chứa đêm, phố đèn đỏ xa | FOLEY: tiếng gõ cửa ba cái, sổ nợ mở ra, bút chì ghi thêm một dòng]

- **T315 · BÀ CHỦ HÀ NỘI · nghỉ 0,65 s**
  > Hồng, đêm nay tiền phòng, tiền cơm, tiền dầu đèn cộng thêm một đồng rưỡi. Nợ còn ba mươi bốn đồng. Vòng ngọc tôi vẫn giữ làm tin, khi nào hết nợ tôi trả. Áo trắng ngả vàng với sách mốc của cô, tôi không lấy đâu, không đáng tiền.

- **T316 · HUYỀN · nghỉ 0,65 s**
  > Bà cứ ghi vào sổ. Áo trắng, sách, giày mòn gót, khăn tay rỗng, mấy thứ ấy không đáng tiền với bà. Với tôi, đó là bằng chứng tôi từng có tên thật, từng được một người nghe hết câu, từng tự chọn một đôi giày rồi mơ trốn đi bằng hai vé tàu không mua nổi.

- **T317 · BÀ CHỦ HÀ NỘI · nghỉ 0,45 s**
  > Nhớ tên thật thì tốt, nhưng ra phòng khách vẫn là Hồng. Khách quen mai lại hỏi cô Hồng ngoan, biết nghe, cười bằng mắt. Cô ngủ sớm đi, mai còn tiếp khách.

[HÌNH/ÂM — KHÔNG ĐỌC: Bà chủ Hà Nội khép sổ nợ đi ra; Huyền gấp áo trắng ngả vàng đặt lên trên cuốn nhật ký, giày mòn gót để cạnh rương, khăn tay rỗng gấp ngay ngắn | AMB: room tone phòng nhỏ, phố đêm thưa tiếng xe | FOLEY: sổ nợ khép, cửa phòng đóng, vải áo gấp, nắp rương khép hờ]

- **T318 · NGƯỜI DẪN · nghỉ 1,60 s**
  > Trong sổ nợ, cô là Hồng, nợ ba mươi bốn đồng, mỗi ngày cộng thêm tiền phòng, tiền cơm, tiền dầu đèn. Trong rương dưới gầm giường, áo trắng đã ngả vàng, sách của Lưu mốc ẩm, giày đầu tiên mòn gót, khăn tay rỗng. Chỉ còn cuốn nhật ký là nơi tên Huyền chưa bị ai tẩy đi viết lại. Đêm ấy, sau khi khách về hết, cô mở những trang còn trống và bắt đầu viết kể từ đầu.

---

## Cảnh 20 — Mười bảy đêm viết tên thật

[HÌNH/ÂM — KHÔNG ĐỌC: Phòng nhỏ nhà chứa Hà Nội, đèn dầu thấp, Huyền ngồi viết nhật ký sau giờ khách về; áo dài đỏ đã thay bằng áo cánh sờn, tóc đen dài buộc lỏng, áo trắng ngả vàng gấp cạnh rương | AMB: room tone đêm, tiếng hát qua vách rất xa, phố đèn đỏ lặng dần | FOLEY: bút chì viết trên giấy, trang nhật ký lật, đèn dầu cháy khẽ, chén trà nguội chạm bàn]

- **T319 · HUYỀN · ĐỌC NHẬT KÝ · nghỉ 0,85 s**
  > Tôi tên là Huyền. Tôi viết tên thật, lần này thôi. Trong sổ nợ người ta gọi tôi là Hồng. Ngoài phố, bạn cũ gặp tôi cũng tự sửa thành nhầm người. Nếu cuốn nhật ký này cũng ghi tên Hồng, đời tôi sẽ không còn chỗ nào là thật nữa.

- **T320 · HUYỀN · ĐỌC NHẬT KÝ · nghỉ 0,65 s**
  > Đêm mưa với anh Lưu, tôi bỏ trống một trang. Chuyện ấy thuộc về riêng tôi, tôi không viết chi tiết, cũng không xin ai tha thứ. Đêm đầu tiên ở nhà chứa, tôi viết một dòng: hôm nay tôi không soi gương. Bây giờ tôi viết lại theo thứ tự, từ câu hỏi trẻ con về điều người lớn giấu sau cánh cửa buồng, từ đôi đũa của mẹ dừng giữa chừng, từ câu cha bảo ăn đi.

[HÌNH/ÂM — KHÔNG ĐỌC: Montage mười bảy đêm: đèn dầu thấp dần, trang nhật ký đầy dần, bà chủ Hà Nội ghi tiền dầu vào sổ nợ, Duyên đặt bát cháo nóng ngoài cửa, khách gọi cô Hồng ngoài phòng khách rồi tiếng gọi xa dần | AMB: nhà chứa qua nhiều đêm mưa nắng, phố Hà Nội, tàu điện xa | FOLEY: bút chì viết đều, sổ nợ lật trang, bát cháo đặt xuống, cửa phòng khách mở rồi đóng]

- **T321 · BÀ CHỦ HÀ NỘI · nghỉ 0,45 s**
  > Hồng viết gì mà đêm nào cũng đốt dầu thế? Tiền dầu tôi ghi vào sổ rồi đấy. Viết ít thôi, mai khách quen hỏi cô Hồng, mắt thâm là khách chê.

- **T322 · HUYỀN · nghỉ 0,65 s**
  > Bà cứ ghi tiền dầu vào sổ. Tôi viết mười bảy đêm, nợ thêm mười bảy lần tiền dầu. Nhưng nếu không viết, đời tôi chỉ còn ba mươi mấy đồng nợ và một cái tên giả. Tôi muốn có một nơi ghi đúng tên mình, đúng chuyện mình, kể cả những chỗ tôi sai.

- **T323 · DUYÊN · nghỉ 0,45 s**
  > Chị viết cho ai đọc? Cha mẹ chị đóng cổng rồi, chồng chị đóng cổng rồi, anh Tân bỏ chị ở ga rồi. Ai chịu đọc hết đời chị nữa?

- **T324 · HUYỀN · nghỉ 0,85 s**
  > Chị viết cho người nào sau này gặp một đứa con gái hỏi câu thật mà bị bảo lớn lên khắc rõ. Chị viết cho mẹ chị, người buồn cả đời mà không được phép nói ra. Chị viết cho chính chị, để nhớ mình không sinh ra là cô Hồng trong sổ nợ.

- **T325 · HUYỀN · ĐỌC NHẬT KÝ · nghỉ 0,85 s**
  > Xin cứ hỏi. Xin nghe con mình nói hết một câu. Đừng dạy con gái phải xấu hổ vì tò mò, rồi bỏ mặc nó tự đoán điều người lớn giấu sau cánh cửa buồng. Đừng gả nó cho một người đàn ông chỉ biết khoe nó đẹp, khêu dậy ham muốn rồi quay lưng bỏ mặc. Đừng gọi nó là hư khi nó đi tìm một người chịu nhìn nó như đàn bà, rồi kết tội nó một mình khi người ấy bỏ nó giữa sân ga.

[HÌNH/ÂM — KHÔNG ĐỌC: Huyền viết tới trang cuối, tay run, đèn dầu gần cạn; áo trắng ngả vàng gấp cạnh nhật ký, sách Lưu mốc ẩm, giày mòn gót, khăn tay rỗng trong rương mở | AMB: room tone gần sáng, chim sẻ ngoài cửa sổ, phố Hà Nội thức dậy xa | FOLEY: bút chì dừng lại, trang giấy khép, đèn dầu tắt khẽ, nắp rương đóng]

- **T326 · HUYỀN · ĐỌC NHẬT KÝ · nghỉ 1,20 s**
  > Tôi không xin thương hại. Kể cả những chỗ tôi sai, đừng sửa giúp tôi. Tôi đã tự chọn đôi giày đầu tiên, tự bước qua cửa phòng anh Lưu, tự đứng trước tủ gương để Tân nhìn, tự kéo rương ra ga Hàng Cỏ, tự bán hồi môn vào Sài Gòn, tự ghi tên Hồng vào sổ nợ. Tôi sai nhiều chỗ. Nhưng tôi không sinh ra để người ta cắt lấy đoạn giữa rồi kết tội. Muốn hiểu tôi, hãy đọc kể từ đầu.

- **T327 · DUYÊN · nghỉ 0,45 s**
  > Chị viết xong rồi, chị đưa cho ai? Bà chủ giữ vòng ngọc, giữ sổ nợ, giữ địa chỉ nhà cha chị. Chị đưa nhật ký cho ai thì người ta mới chịu đọc hết?

- **T328 · HUYỀN · nghỉ 0,85 s**
  > Chị chưa biết. Có thể một người đàn ông tử tế nào đó bước vào đây, miệng nói đi xem trình độ mãi dâm, chân thì tìm thú nguyệt hoa. Nếu anh ta còn biết xấu hổ, chị sẽ đặt cuốn nhật ký trước mặt anh ta và nói: đừng kết tội em khi chưa đọc hết.

[HÌNH/ÂM — KHÔNG ĐỌC: Bình minh Hà Nội ngoài cửa sổ phòng nhỏ, Huyền khép nhật ký, đặt tay lên bìa sờn; ngoài hành lang bà chủ Hà Nội gọi cô Hồng, khách quen sắp tới, phố đèn đỏ bắt đầu một ngày mới | AMB: phố Hà Nội sáng sớm, hàng rong rao xa, tàu điện leng keng | FOLEY: nhật ký khép lại, ghế dịch, cửa phòng mở, giày cao gót bước ra hành lang]

- **T329 · BÀ CHỦ HÀ NỘI · nghỉ 0,45 s**
  > Hồng đâu? Khách quen tới rồi. Cười lên, mắt cũng phải cười. Đêm qua viết lách gì thì để sau, ra tiếp khách đã.

- **T330 · HUYỀN · nghỉ 0,65 s**
  > Dạ, em ra ngay. Bà ghi tiền dầu đêm qua vào sổ chưa? Ghi đủ mười bảy đêm nhé, đừng thiếu. Cuốn nhật ký này đắt lắm, nó tốn của em mười bảy đêm tiền dầu và cả một đời tên thật.

- **T331 · NGƯỜI DẪN · nghỉ 1,60 s**
  > Huyền bước ra phòng khách, cười bằng mắt như bà chủ dạy, khách quen khen cô Hồng ngoan, biết nghe. Không ai biết trong rương dưới gầm giường, cuốn nhật ký đã viết xong mười bảy đêm, bắt đầu bằng tên thật và kết bằng một lời dặn: kể từ đầu, đừng cắt lấy đoạn giữa rồi kết tội tôi. Chỉ còn chờ một người đàn ông tử tế bước qua cánh cửa phố đèn đỏ, đủ xấu hổ để cầm lấy cuốn nhật ký ấy và đọc hết.


---

## Cảnh 21 — Người đàn ông tử tế quá mười giờ

[HÌNH/ÂM — KHÔNG ĐỌC: Phòng đèn đỏ khung mở, đêm đã khuya; Huyền áo dài đỏ sẫm, tóc đen dài xõa, đặt cuốn nhật ký sờn gáy vào tay người kể; Quý đứng lặng, mũ vẫn dưới đất, tay chạm túi áo nơi giữ bài thơ tám khổ cũ; đồng hồ trên tường đã quá mười giờ | AMB: room tone phòng đèn đỏ, tiếng hát muffled qua vách, phố đêm xa, giọt nước ngoài hiên | FOLEY: nhật ký chạm tay người kể, giấy thơ cũ sột soạt trong túi áo Quý, đồng hồ tích tắc]

- **T332 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Đó là cuốn nhật ký đêm ấy Huyền đặt thẳng vào tay tôi. Tay cô run, nhưng mắt thì khô ráo. Quý đứng lặng bên cạnh, chiếc mũ vẫn nằm dưới đất từ lúc anh nhận ra cô. Đồng hồ trên tường đã quá mười giờ, giờ vợ tôi dặn phải về, giờ Quý đã vâng ngay từ đầu buổi tối.

- **T333 · HUYỀN · nghỉ 0,65 s**
  > Anh cầm lấy. Đừng thương hại tôi, thương hại thì ai cho cũng được.

- **T334 · HUYỀN · nghỉ 0,65 s**
  > Chỉ xin kể cho đúng: tôi không sinh ra đã thế này.

- **T335 · HUYỀN · nghỉ 0,85 s**
  > Kể cả những chỗ tôi sai. Đừng sửa giúp tôi.

[HÌNH/ÂM — KHÔNG ĐỌC: Quý rút bài thơ tám khổ cũ đã ố vàng trong túi áo, giấy gấp tư, mực nhòe; Huyền nhìn bài thơ, rồi nhìn Quý, không cầm lấy | AMB: room tone phòng đèn đỏ, tiếng hát qua vách nhỏ dần | FOLEY: giấy thơ mở ra khẽ, mũ dưới đất bị chân Quý chạm nhẹ nhưng không nhặt]

- **T336 · QUÝ · nghỉ 0,85 s**
  > Huyền... bài thơ tám khổ ngày xưa anh viết tặng em, anh vẫn giữ. Anh chưa dám đưa, sợ đưa rồi vỡ mộng.

- **T337 · QUÝ · nghỉ 0,85 s**
  > Ngày xưa anh chỉ biết yêu một Nàng Thơ trong thơ của anh. Anh chưa một lần hỏi em đang nghĩ gì.

- **T338 · HUYỀN · nghỉ 1,20 s**
  > Hôm nay anh hỏi được rồi đấy. Muộn thôi.

- **T339 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Còn tôi, miệng nói rủ Quý đi xem trình độ mãi dâm của Hà Nội văn minh, chân thì tìm thú nguyệt hoa. Vợ tôi ở nhà dặn mười giờ về, tôi ngồi quá mười giờ trong phòng đèn đỏ, cầm nhật ký của một người đàn bà bị cả nhà, cả chồng, cả nhân tình không chịu nghe hết câu. Hai người đàn ông tử tế chúng tôi, một người yêu Nàng Thơ trong thơ, một người yêu câu chuyện hay để viết, đều đến muộn theo cách của mình.

[HÌNH/ÂM — KHÔNG ĐỌC: Huyền nhìn người kể, rồi nhìn Quý; cuốn nhật ký nằm trong hai tay người kể, bài thơ tám khổ nằm trong tay Quý, mũ vẫn dưới đất | AMB: room tone, đồng hồ tích tắc, phố đêm xa | FOLEY: bìa nhật ký sờn chạm ngón tay người kể, giấy thơ gấp lại]

- **T340 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Huyền, đọc hết cuốn nhật ký này, tôi phải chọn lỗi ở em, hay ở những người chỉ dạy em sợ hãi mà không dạy em hiểu?

- **T341 · HUYỀN · nghỉ 1,20 s**
  > Anh đừng chọn một người cho dễ kết tội. Đọc hết rồi tự hỏi ai đã không nghe ai, ai đã dùng ai, ai đã bỏ ai giữa sân ga, ai đã ghi tên ai vào sổ nợ. Em sai phần của em. Nhưng em không sinh ra là cô Hồng. Em tên là Huyền.

- **T342 · NGƯỜI DẪN · nghỉ 1,60 s**
  > Quý gấp bài thơ tám khổ lại, vẫn không nhặt chiếc mũ dưới đất. Tôi ôm cuốn nhật ký bằng cả hai tay. Huyền đứng trong ánh đèn đỏ, đẹp, mệt, mắt khô, không xin thương hại, không xin sửa giúp những chỗ sai. Cô chỉ dặn một điều ở trang cuối, điều mà cả đời cô chưa từng được ai làm cho mình: nghe hết câu, đọc hết chuyện, rồi hãy kết tội.

---

## Cảnh 22 — Bình minh người lương thiện

[HÌNH/ÂM — KHÔNG ĐỌC: Cửa gỗ ngôi nhà ở phố đèn đỏ khép lại sau lưng người kể và Quý; ánh đèn đỏ hắt ra mặt đường ướt, Huyền ở lại bên trong; Quý đi tay không, mũ bỏ lại trong phòng, người kể ôm nhật ký trước ngực | AMB: phố Hà Nội đêm mưa vừa tạnh, giọt nước từ mái hiên, xe kéo xa | FOLEY: cửa gỗ khép, then cài khẽ, giày bước trên đường ướt, bìa nhật ký chạm áo người kể]

- **T343 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Cánh cửa gỗ khép lại sau lưng chúng tôi. Ánh đèn đỏ vẫn hắt ra mặt đường ướt. Huyền ở lại bên trong.

[HÌNH/ÂM — KHÔNG ĐỌC: Phòng làm việc người kể gần sáng, đèn bàn vàng, cuốn nhật ký mở tới trang cuối; vợ người kể ngủ trong buồng trong, đồng hồ chỉ quá mười giờ từ lâu | AMB: room tone nhà người kể, chim sẻ ngoài cửa sổ, phố Hà Nội thức dậy xa | FOLEY: trang nhật ký lật tới cuối, ghế gỗ dịch khẽ, tách trà nguội đặt xuống bàn]

- **T344 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Về đến nhà, vợ tôi đã ngủ. Tôi mở tới dòng chữ cuối cùng Huyền để lại ở trang sau cuốn nhật ký.

- **T345 · HUYỀN · ĐỌC NHẬT KÝ · nghỉ 1,60 s**
  > Kể từ đầu. Đừng cắt lấy đoạn giữa rồi kết tội tôi.

[HÌNH/ÂM — KHÔNG ĐỌC: Bình minh Hà Nội, xe kéo chạy, hàng phở mở, người đi làm, học trò áo trắng qua phố, cổng nhà ông phán đóng, cổng nhà Kim đóng, ngôi nhà ở phố đèn đỏ tắt đèn; người kể đứng bên cửa sổ cầm nhật ký nhìn xuống phố | AMB: phố Hà Nội bình minh, hàng phở, xe kéo, tàu điện leng keng, chim sẻ | FOLEY: bát phở chạm bàn xa, bánh xe kéo lăn, cửa sổ mở khẽ]

- **T346 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Ngoài phố trời vừa hửng sáng. Xe kéo lại chạy, hàng phở lại mở, bao người lương thiện lại bắt đầu một ngày sạch sẽ và bận rộn, như thể đêm qua chẳng có chuyện gì.

[HÌNH/ÂM — KHÔNG ĐỌC: Epilogue hình ảnh lật ngược chân dung Huyền: hiện tại áo dài đỏ đèn đỏ, phố đèn đỏ, đám cưới áo gấm đỏ rượu nhẫn rộng, tân thời áo hồng giày cao gót, áo trắng học trò tóc dài xõa; chữ lần lượt hiện: “Cuốn nhật ký còn ở đây.” / “Sổ nợ ghi một cái tên khác: Hồng.” / “Đám cưới không chú rể.” / “Lần đầu có người chịu nghe.” / “Câu hỏi mẹ không trả lời.” | AMB: piano/nhạc kết rất nhẹ, phố Hà Nội sáng xa dần | FOLEY: trang nhật ký lật ngược từng trang, then cổng đóng xa, trống trường xa, giày cao gót một bước rồi dừng]

- **T347 · NGƯỜI DẪN · nghỉ 2,00 s**
  > Tôi chỉ hỏi bạn một câu, và xin đừng vội trả lời là Huyền. Trong câu chuyện này, chỉ cần một người làm khác đi: mẹ trả lời con gái thay vì bảo lớn lên khắc rõ; cha hỏi con có muốn lấy chồng không thay vì bảo ăn đi; Kim nhìn vợ như một người đàn bà thay vì mặt mũi của mình; Tân giữ lời hứa ngoài sân ga sáng rõ thay vì chỉ yêu trong xe tối; Quý hỏi Huyền đang nghĩ gì thay vì yêu Nàng Thơ trong thơ; hay tôi về nhà đúng mười giờ thay vì ngồi trong phòng đèn đỏ nghe một người đàn bà kể đời mình. Bạn chọn khoảnh khắc nào? Và quan trọng hơn: ngoài đời, bạn đã từng đứng ở khoảnh khắc ấy chưa, rồi cũng im lặng, cũng quay lưng, cũng bảo người ta lớn lên khắc rõ? Viết cho tôi ở phần bình luận. Kể cả khi bạn nghĩ lỗi có một phần của Huyền. Nhưng trước khi kết tội cô ấy, hãy kể từ đầu, và kể cả phần của chính mình.

[HÌNH/ÂM — KHÔNG ĐỌC: Màn đen, chữ trắng hiện chậm: “Đừng kết tội em khi chưa đọc hết.” Giữ màn đen hai giây, rồi credits một lần: Làm Đĩ, kể lại theo tiểu thuyết của Vũ Trọng Phụng, đăng báo 1936, in sách 1939; Nathan Không Ngây Thơ — Không ngây thơ về con người | AMB: lặng gần như tuyệt đối, một nốt piano cuối tan dần | FOLEY: trang nhật ký khép lại rất khẽ trước credits]

- **T348 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Kể lại theo tiểu thuyết *Làm Đĩ* của nhà văn Vũ Trọng Phụng, đăng dài kỳ năm một chín ba sáu, in sách năm một chín ba chín. Nathan Không Ngây Thơ. Không ngây thơ về con người.

---

## Ghi chú tự đánh giá sau sync toàn phim cảnh 01–22

- Cảnh 01–03 thiết kế đúng 42 dòng VOICE để cảnh 04 bắt đầu T043 như bản đã sync trước, giữ hai câu owner chốt ở T101 và T102 nguyên văn.
- Mỗi cảnh một hook cuối thật sự: cảnh 01 nhật ký không phải tiểu thuyết, cảnh 02 bàn ăn câu trả lời, cảnh 03 hai cánh cửa, cảnh 09 khách sắp bước vào, cảnh 10 picnic Tam Thanh, cảnh 11 dặn trình thư, cảnh 12 ngày mười lăm tự quyết, cảnh 13 tiền cạn nhanh ở Sài Gòn, cảnh 14 sáng hôm sau nợ vẫn cộng, cảnh 16 nợ sang tay về Hà Nội chỉ khác tên.
- Cảnh nóng phân tầng: cảnh 06 Lưu chi tiết đẹp và tự chọn; cảnh 09 Kim nói sơ và tâm lý sâu; cảnh 10 sex-appeal một hình ảnh gợi nhẹ và tâm lý quyền lực/trống rỗng; cảnh 11 picnic nói sơ, ô tô cánh đồng là cảnh nóng chi tiết duy nhất trong cụm Kim/Tân, không tả trực diện.
- Vật chứng đi một đường: giày cao gót đầu tiên mòn gót vào đáy rương, khăn tay tiền rồi rỗng gấp dưới áo trắng, đôi vòng và kiềng hồi môn bán đi Sài Gòn, vòng ngọc từ ô tô cánh đồng qua thư, ga, phòng trọ tới bà chủ giữ làm tin, áo trắng phơi sau nhà chứa, sách của Lưu mốc dưới chiếu, nhật ký giữ tên thật, sổ nợ bút chì tên Hồng, Duyên là gái mới riêng.
- Khung cuối đóng motif: thơ tám khổ thật trong túi Quý, mũ rơi không nhặt, đồng hồ quá mười giờ vợ người kể dặn, người kể tự nhận miệng nói xem trình độ mãi dâm chân tìm thú nguyệt hoa, Huyền tên thật không phải cô Hồng, cửa gỗ đèn đỏ khép, trang cuối kể từ đầu, bình minh người lương thiện sạch sẽ, epilogue chữ khớp sổ nợ Hồng/nhẫn rộng/câu hỏi mẹ.
- Âm thanh: ambience bed theo địa điểm qua cut, Foley vật chứng, nhạc diegetic chỉ khi có nguồn ở tiệc cưới/trường đua/phố, cảnh bi kịch không BGM blanket, lặng còn room tone, J/L-cut mưa, còi ô tô, tàu, nhạc phố. Mọi âm thanh nằm trong block không đọc.
- Điểm còn yếu/chưa kiểm chứng: độ dài thật, nhịp hook và độ dài cảnh 10/20 chưa kiểm bằng voice thật; cảnh 11 gợi tình cần nghe voice người dẫn để chắc tinh tế không chậm; cảnh 08 vẫn cần review độc lập về an toàn tự hại trước khi gen voice/hình; patch bệnh đã sync cảnh 18; khung cuối/epilogue/credits đã sync cảnh 21–22 với T347 bản dài. Rủi ro còn mở cần owner quyết trước canonical hóa: runtime toàn phim dài, tuổi khung mở của Quý/Huyền so với mốc thầy giáo có vợ hai con, hệ giá tiền tương đối (hồi môn đủ vé + mười ngày, nợ 38→35→34 đồng, vòng ngọc giữ làm tin chưa trừ nợ), bệnh phong tình của Kim/Huyền giữ ở mức ám chỉ đạo đức xã hội, không kết luận y khoa/trừng phạt.

---

## Runtime ước tính toàn phim cảnh 01–22 — chưa phải voice thật

Ước tính bằng đếm từ trong block VOICE T001–T348, cộng ghi nghỉ giây sau mỗi T. Không tính nhạc mở/kết, khoảng hình không thoại ngoài ghi nghỉ, màn đen epilogue giữ hình, hay tốc độ diễn riêng từng vai. Ba mốc 140/150/160 từ/phút là giả định đọc tiếng Việt tự nhiên để cảnh báo độ dài, không thay thế đo voice thật. Credits T348 đã tính trong VOICE.

- Tổng VOICE: **348 T**, **13.465 từ**
- Tổng ghi nghỉ: **237,85 giây** (3:58)
- Runtime ước tính 140 từ/phút + nghỉ: **100:08**
- Runtime ước tính 150 từ/phút + nghỉ: **93:44**
- Runtime ước tính 160 từ/phút + nghỉ: **88:07**
- Tỉ lệ từ: NGƯỜI DẪN **56,6%** (7.617 từ), HUYỀN gồm đọc nhật ký **17,9%** (2.406 từ), các vai khác **25,6%** (3.442 từ).
- Gói C cảnh 19–20: **23 T**, **1.131 từ**, nghỉ **17,35 giây**, runtime mốc 150 từ/phút + nghỉ **7:50** (cảnh 19 2:51; cảnh 20 4:59).
- Gói D/E cảnh 21–22: **17 T**, **716 từ**, nghỉ **17,00 giây**, runtime mốc 150 từ/phút + nghỉ **5:03** (cảnh 21 2:49; cảnh 22 2:14). T347 câu hỏi khán giả bản dài 186 từ, nghỉ 2,00 s, một mình khoảng 1:16 ở mốc 150 từ/phút + nghỉ.
- Lượt tỉa trước đó chỉ cắt trùng kể hai lần và nén tâm lý người dẫn nói hộ quá dài ở cảnh 01–18; gói C/D/E sync nội dung đã duyệt, không dựa vào hình/âm để thay ý. Nhãn NGƯỜI KỂ ở bản trình gói D đã chuẩn hóa thành NGƯỜI DẪN ở T339/T340 để không tách thành vai voice thứ hai.

| Cảnh | T | Số T | Từ VOICE | Nghỉ (giây) | Runtime 150 từ/phút + nghỉ |
|---|---:|---:|---:|---:|---:|
| 01 — Hai người đàn ông tử tế | T001–T015 | 15 | 584 | 10,80 | 4:04 |
| 02 — Câu hỏi không ai trả lời | T016–T029 | 14 | 329 | 7,75 | 2:19 |
| 03 — Đôi đũa của mẹ | T030–T042 | 13 | 427 | 7,90 | 2:59 |
| 04 — Đôi giày đầu tiên | T043–T068 | 26 | 803 | 16,25 | 5:37 |
| 05 — Những câu hỏi kẹp trong sách | T069–T091 | 23 | 660 | 13,60 | 4:38 |
| 06 — Cánh cửa Huyền tự mở | T092–T112 | 21 | 823 | 13,50 | 5:43 |
| 07 — Giấu giếm và bàn trốn | T113–T132 | 20 | 662 | 11,85 | 4:37 |
| 08 — Thứ Bảy không đến | T133–T155 | 23 | 878 | 15,90 | 6:07 |
| 09 — Đám cưới không chú rể | T156–T181 | 26 | 1004 | 15,95 | 6:58 |
| 10 — Tiếp đãi mặn mà hơn nữa | T182–T211 | 30 | 1214 | 19,35 | 8:25 |
| 11 — Picnic đồi cỏ và chiếc xe bên cánh đồng | T212–T222 | 11 | 527 | 8,20 | 3:40 |
| 12 — Lá thư trình lên buổi sáng | T223–T241 | 19 | 758 | 12,70 | 5:16 |
| 13 — Ngày mười lăm và chuyến tàu vào Nam | T242–T247 | 6 | 479 | 5,35 | 3:17 |
| 14 — Mười ngày ở Sài Gòn và cuốn sổ nợ tên Hồng | T248–T263 | 16 | 821 | 12,50 | 5:41 |
| 15 — Cô Hồng ngoan lắm | T264–T275 | 12 | 475 | 7,45 | 3:17 |
| 16 — Cười lên, mắt cũng phải cười | T276–T286 | 11 | 405 | 7,30 | 2:49 |
| 17 — Ba đồng và bát chè của Duyên | T287–T297 | 11 | 344 | 7,10 | 2:25 |
| 18 — Thầy thuốc không nhìn thẳng mắt | T298–T308 | 11 | 425 | 10,05 | 3:00 |
| 19 — Áo trắng ngả vàng | T309–T318 | 10 | 409 | 7,40 | 2:51 |
| 20 — Mười bảy đêm viết tên thật | T319–T331 | 13 | 722 | 9,95 | 4:59 |
| 21 — Người đàn ông tử tế quá mười giờ | T332–T342 | 11 | 398 | 10,20 | 2:49 |
| 22 — Bình minh người lương thiện | T343–T348 | 6 | 318 | 6,80 | 2:14 |

**Cảnh báo độ dài:** toàn phim ước tính khoảng **88:07–100:08** tùy tốc độ đọc, mốc giữa 150 từ/phút là **93:44**, chưa tính nhạc mở/kết, khoảng hình không thoại ngoài ghi nghỉ và màn đen epilogue giữ hình. Cảnh dài nhất ở mốc 150 từ/phút: cảnh 10 **8:25**, cảnh 09 **6:58**, cảnh 08 **6:07**, cảnh 06 **5:43**, cảnh 14 **5:41**, cảnh 04 **5:37**. Cảnh 20 đọc nhật ký dày **4:59** và T347 bản dài cần nghe voice thật để kiểm nhịp; không tự cắt mạnh chỉ vì dài, chỉ tỉa trùng lặp/tâm lý nói hộ nếu owner bảo.

**Kiểm cơ học gói F sau sync D/E:** 348 T liên tục T001–T348, không trùng/thiếu, mọi T có ghi nghỉ; 348 VOICE heads khớp 348 block trích dẫn; 138 block `[HÌNH/ÂM — KHÔNG ĐỌC: ...]` đúng format, 0 block ngoặc sai format; 0 cue AMB/FOLEY/NHẠC/LẶNG/J-L-CUT lọt vào VOICE; T101/T102 nguyên văn; thoại đắt bản cũ đoạn cuối nguyên văn; T347 bản dài nguyên văn; alias Hồng, Duyên gái mới riêng; bà chủ Sài Gòn/Hà Nội tách nhãn; không “cuốn vở” cho nhật ký Huyền, không cách gọi sai “nhà đèn đỏ”, không còn patch khung cuối chờ sync. Nhãn khách tách theo chức năng cảnh (KHÁCH / KHÁCH GIẢNG LUÂN LÝ / KHÁCH LÀM THƠ / KHÁCH HÀ NỘI) và BẠN GÁI / BẠN GÁI CŨ tách theo giai đoạn, khi cast voice có thể dùng chung diễn viên phụ nếu muốn.
