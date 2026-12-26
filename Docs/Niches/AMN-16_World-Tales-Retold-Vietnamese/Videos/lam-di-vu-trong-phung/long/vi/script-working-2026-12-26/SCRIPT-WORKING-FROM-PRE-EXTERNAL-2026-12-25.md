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

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 8 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Montage thời gian trôi: Huyền quần trắng bước qua cổng nhà nhiều lần, mùa nắng sang mùa mưa; hiệu thợ may, tiệm chụp ảnh, rửa phim, đàn ca, chợ phiên, bạn nhà giàu tân thời cười nói. Áo Huyền dần có màu, tóc uốn sóng, môi điểm son, giày cao gót gõ nhịp trên vỉa hè Hàng Gai | AMB: phố Hà Nội chuyển mùa, xe kéo, chuông tàu điện, đàn ca xa, chợ phiên rì rào | FOLEY: kéo cắt vải, máy ảnh chụp, phim rửa trong nước, giày cao gót trên vỉa hè, tiếng cười bạn]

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

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 4 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Chiều xuống, Huyền đứng trước tủ kính tiệm may phố Hàng Gai, đôi giày cao gót đen bên trong phản chiếu khuôn mặt cô. Bạn tân thời đứng cạnh, cười giục. Huyền nhìn đôi giày rất lâu | AMB: phố Hàng Gai buổi chiều, xe kéo xa, chuông tàu điện xa | FOLEY: giày cao gót của bạn gõ vỉa hè, kính tủ rung khẽ]

- **T042 · NGƯỜI DẪN · [Hook] · nghỉ 0,85 s**
  > Và đúng lúc ấy, trong hộp gương lược của Huyền xuất hiện một lá thư kỳ quái. Không ngày, không tên người nhận, không chữ ký.

---

## Cảnh 04 — Người anh họ

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 5 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Cổng nhà ông phán buổi chiều, Lưu khoảng hai mươi bốn tuổi áo dài the đen sờn, quần trắng, ôm sách cũ bước vào sân. Anh ruột Huyền ra đón, hai người vào phòng học. Huyền áo màu son phấn đi ngang qua hành lang, chỉ liếc một cái rồi đi tiếp cùng bạn ngoài cổng | AMB: sân nhà buổi chiều, phố xa, đồng hồ quả lắc trong nhà | FOLEY: then cổng mở, sách cũ chạm nhau, giày cao gót Huyền xa dần ngoài cổng]

- **T043 · NGƯỜI DẪN · [Hook, trầm] · nghỉ 0,55 s**
  > Nguyễn Lưu đến nhà Huyền để học. Nhưng chẳng bao lâu, chuyện sách đèn lại không còn là điều duy nhất khiến anh bận tâm.
- **T043.01 · NGƯỜI DẪN · [Kể, chậm] · nghỉ 0,55 s**
  > Lá thư trong hộp gương lược ấy, cũng từ những tháng ngày lặng lẽ ấy mà ra.
- **T043.02 · NGƯỜI DẪN · [Tả cảnh] · nghỉ 0,55 s**
  > Buổi chiều đầu tiên anh đến, Nguyễn Lưu ôm mấy cuốn sách cũ bước qua cổng. Anh khoảng hai mươi bốn tuổi, áo dài the đen đã sờn, quần trắng, dáng gầy và lặng.
- **T043.03 · NGƯỜI DẪN · [Giải thích đời] · nghỉ 0,55 s**
  > Lưu là anh họ của Huyền, con một bà bác ngoại. Cha mẹ buôn bán ở Lào Cai, anh về Hà Nội học lên bậc trung đẳng, đến ở tại nhà Huyền để cùng anh ruột cô học tập cho có bạn sách đèn.
- **T043.04 · NGƯỜI DẪN · [Deadpan] · nghỉ 0,65 s**
  > Anh ruột Huyền ra đón, hai người vào phòng học. Huyền áo màu son phấn đi ngang qua hành lang, chỉ liếc một cái rồi đi tiếp.
- **T044 · NGƯỜI DẪN · [Deadpan] · nghỉ 0,65 s**
  > Huyền chẳng đặc biệt chú ý. Nhà cô lúc ấy người ra người vào đã đủ loạn, thêm một ông anh họ ôm sách cũ thì có gì đáng nhìn.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 6 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Montage hai đời sống trong một nhà: phòng học đèn dầu, Lưu và anh ruột Huyền cặm cụi sách vở; ngoài phố, bạn tân thời của Huyền áo quần bóng bẩy, cười nói, chim gái, rủ đi chụp ảnh đàn ca. Huyền đi qua phòng học, nhìn Lưu cúi đầu học, khẽ nhếch môi | AMB: room tone phòng học đêm chuyển sang phố Hàng Gai, đàn ca xa, chuông tàu điện | FOLEY: trang sách lật, bút viết, tiếng cười thanh niên, giày cao gót trên vỉa hè]

- **T045 · NGƯỜI DẪN · [Kể] · nghỉ 0,65 s**
  > Lưu có nhiều nết tốt và rất ít tính xấu. Khác hẳn bạn hữu của anh Huyền, những người lười biếng, ham chơi, đua ăn đua mặc, coi chim gái là thủ đoạn anh hùng, Lưu siêng năng, chăm chỉ, đứng đắn đến lạ.
- **T046 · NGƯỜI DẪN · [Hài nhẹ] · nghỉ 0,65 s**
  > Giữa một nhà mà người lớn bận chơi bời, thanh niên bận tán gái, Lưu lại chỉ bận học. Một người đứng đắn đến mức, ở thời buổi ấy, xem ra cũng hơi lạc lõng.
- **T046.01 · NGƯỜI DẪN · [Trầm, gợi] · nghỉ 0,65 s**
  > Huyền có yêu Lưu không? Chưa. Ban đầu chỉ là kính trọng, một chút thiện cảm. Nhưng vì là anh em họ, hai người lại được tự do trò chuyện, chẳng ai nghi ngờ. Người ngoài cứ tưởng đã có họ thì không thể phải lòng nhau. Còn ái tình, xem ra chẳng mấy khi chịu nghe theo gia phả.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 5 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Huyền đi chơi về khuya, áo màu son phấn, bạn cười ngoài cổng. Lưu đứng trong hành lang ôm sách, mặt sa sầm, nhìn cô rồi quay vào phòng học. Huyền khựng lại, khó chịu | AMB: phố đêm xa dần, room tone hành lang, đồng hồ quả lắc | FOLEY: cổng khép, giày cao gót dừng trên gạch, sách khép lại]

- **T047 · LƯU · [Khó chịu, cố giữ lễ] · nghỉ 0,45 s**
  > Cô đi chơi khuya thế này, người ta lại nói ra nói vào.
- **T048 · HUYỀN · [Kiêu, đáp trả] · nghỉ 0,45 s**
  > Người ta nói quen rồi anh. Anh ở nhà em, hay anh định làm cha em thứ hai?

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 3 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Lưu sững lại, cúi xuống cuốn sách, không đáp. Huyền đi qua, tà áo màu lướt qua hành lang. Cửa phòng học khép khẽ | AMB: room tone hành lang, đồng hồ quả lắc | FOLEY: guốc Huyền xa dần, then cửa khép]

- **T049 · NGƯỜI DẪN · [Trầm] · nghỉ 0,65 s**
  > Lưu hết sức phản đối những cử chỉ tân thời của Huyền. Khi thì khuyên răn ngọt ngào, khi nói xa xôi bóng gió, khi lại mỉa mai dọa nạt. Anh dần can thiệp vào đời nữ sinh lãng mạn của cô, tìm cách ly gián cô với mấy cô bạn mới mà anh cho là đồ hư.
- **T050 · NGƯỜI DẪN · [Sắc lạnh] · nghỉ 0,65 s**
  > Nhất là sau những lúc Huyền đi chơi xa, hay chuyện phiếm thân mật với bạn thiếu niên, mặt Lưu lại sa sầm. Cử chỉ của anh tố cáo rõ ràng: anh ghen, và đã lạm quyền trong tình họ mạc.
- **T050.01 · NGƯỜI DẪN · [Giải thích đời thường, mỉa mai nhẹ] · nghỉ 0,75 s**
  > “Lạm quyền trong tình họ mạc”, nghe hơi cổ nhỉ? Nói dễ hiểu, Lưu là anh họ, nên có thể lấy danh nghĩa người nhà mà khuyên bảo Huyền. Nhưng khuyên một hồi, anh bắt đầu quản luôn chuyện cô đi đâu, chơi với ai. Mà khổ nỗi, cái khiến anh khó chịu lại chẳng hẳn là tình anh em. Anh ghen. Chỉ là chưa có tư cách người yêu, nên đành mượn tạm tư cách anh họ.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 5 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Buổi trưa nhà vắng, Huyền ngồi trước gương lược chải tóc đen dài uốn sóng. Trong hộp gương lược có một phong bì lạ. Cô cầm lên, nhìn quanh hành lang vắng, rồi mở ra. Bên trong là thư đánh máy, không ngày, không tên người nhận, không chữ ký | AMB: room tone buổi trưa, ve kêu ngoài sân, đồng hồ quả lắc xa | FOLEY: hộp lược mở, phong bì giấy sột soạt, lược đặt xuống bàn]

- **T051 · NGƯỜI DẪN · [Chậm, gợi] · nghỉ 0,65 s**
  > Một hôm, Huyền tình cờ thấy trong hộp gương lược của mình một phong bì. Bóc ra xem, đó là một lá thư kỳ quái, đánh máy chữ, không đề ngày, không tên người nhận, cũng không chữ ký.
- **T052 · NGƯỜI DẪN · [Trầm, chậm] · nghỉ 0,65 s**
  > Lá thư không đề tên người gửi, cũng chẳng ghi người nhận. Chỉ toàn những lời bàn về ái tình, nghiêm trang như một bài luân lý, mà lại được giấu trong hộp gương lược của một cô gái.
- **T052.01 · NGƯỜI DẪN · [Sắc lạnh, gợi tò mò] · nghỉ 0,65 s**
  > Người viết khuyên đừng thề nguyền, bởi lòng người dễ đổi thay khi dục vọng nổi lên. Lời lẽ nghe như đang dạy đời. Nhưng điều lạ nhất là: người viết dường như biết rất rõ mình muốn cảnh cáo ai.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 4 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Cận lá thư đánh máy trong tay Huyền, gương phản chiếu khuôn mặt cô đang nhíu mày. Ngoài hành lang, bóng Lưu ôm sách đi qua rồi dừng lại rất khẽ sau cửa | AMB: room tone buổi trưa, ve kêu | FOLEY: giấy thư run nhẹ, bước chân ngoài hành lang dừng lại]

- **T053 · HUYỀN · [Nhỏ, tự ái] · nghỉ 0,65 s**
  > Ai để cái này vào hộp lược của mình vậy? Chưa gì đã yên trí mình là đứa hư hỏng rồi sao?
- **T054 · NGƯỜI DẪN · [Hook cuối cảnh] · nghỉ 0,85 s**
  > Huyền xét mãi. Trong nhà này, người đủ chăm chỉ để dịch cả một bài luân lý về ái tình, rồi lén nhét vào hộp lược của cô, xem ra chỉ có một ứng viên. Thủ phạm chưa thú nhận, nhưng hồ sơ đã khá rõ. Huyền quyết định hỏi phăng ngay cho ra manh mối.

---

## Cảnh 05 — Lá thư trong hộp lược

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 5 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Buổi trưa nhà vắng, nắng nghiêng qua khung cửa phòng học. Lưu ôm trán trước quyển toán pháp, sách cũ xếp cạnh bàn. Huyền rón rén bước vào, đặt lá thư giữa bàn rồi ngồi xuống đối diện. Lưu nhìn mẩu giấy, ngẩn mặt ra, không dám cầm lên đọc | AMB: room tone buổi trưa, ve kêu ngoài sân, đồng hồ quả lắc xa | FOLEY: bước chân rón rén trên gạch, lá thư đặt xuống bàn gỗ, ghế dịch khẽ]

- **T069 · NGƯỜI DẪN · [Kể, chậm] · nghỉ 0,65 s**
  > Buổi trưa hôm ấy, thừa lúc nhà vắng, Lưu đang ôm trán trước quyển toán pháp. Huyền rón rén đến bên, đặt lá thư giữa bàn. Lưu trông thấy mẩu giấy là ngẩn mặt ra. Cử chỉ ấy đã đủ tố cáo anh, vì nếu không phải thủ phạm, sự tò mò hẳn đã buộc anh đọc kỹ.
- **T070 · HUYỀN · [Dịu dàng, tra hỏi] · nghỉ 0,45 s**
  > Anh để thư này vào hộp lược của em làm gì?

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 3 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Cận Lưu ấp úng, tay nắm mép quyển toán pháp. Huyền ngồi đối diện, nghiêm mặt chờ. Lá thư nằm giữa hai người trên bàn | AMB: room tone buổi trưa, ve kêu | FOLEY: giấy sách sột soạt rất khẽ]

- **T071 · LƯU · [Ấp úng, vụng] · nghỉ 0,55 s**
  > Những câu ấy tôi dịch ở một cuốn sách Tây... tưởng cô xem thì cũng có... cũng có phần bổ ích cho cô.
- **T072 · HUYỀN · [Mai mỉa, tự ái] · nghỉ 0,45 s**
  > Anh đã yên trí tôi là người hư hỏng mất rồi, phải không?
- **T073 · LƯU · [Nhỏ, sợ] · nghỉ 0,55 s**
  > Tôi... tôi chưa yên trí, nhưng mà tôi sợ thế lắm.
- **T074 · HUYỀN · [Giận, dồn] · nghỉ 0,65 s**
  > Thế là anh khinh tôi! Anh có quyền gì, phải, anh có quyền gì?

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 4 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Lưu cúi đầu hổ thẹn hồi lâu, rồi ngẩng lên nhìn thẳng Huyền, mắt đỏ, nghẹn ngào. Huyền khựng lại, nụ mai mỉa tắt dần | AMB: room tone buổi trưa, đồng hồ quả lắc | FOLEY: ghế kêu khẽ, hơi thở nghẹn]

- **T075 · LƯU · [Nghẹn, quả quyết] · nghỉ 0,75 s**
  > Phải, tôi có quyền gì đâu, tôi không có quyền gì cả! Cô chỉ là em họ tôi mà thôi. Nhưng mà... nếu cô hư, thì tôi đây, sẽ là người đau khổ nhất.
- **T076 · NGƯỜI DẪN · [Trầm, sắc] · nghỉ 0,65 s**
  > Thật là chí nguy. Huyền hối thì đã muộn. Nếu không có cuộc tra khảo này, Lưu không bao giờ dám ngỏ lòng yêu với cô. Một người cầm sách như anh, nói ra miệng là yêu em họ mình, chẳng khác nào tự thú một điều xấu xa bẩn thỉu.
- **T077 · LƯU · [Hậm hực, kể lể] · nghỉ 0,55 s**
  > Thật thế... bây giờ thì đã đến lúc tôi nói toang cái mối khổ tâm của tôi ra! Cô... cô không biết rằng...

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 3 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Cận Huyền nghẹn cổ, mắt ướt, tay nắm mép bàn, muốn can ngăn Lưu đừng nói thêm mà không thốt nên lời. Lưu vẫn hậm hực kể lể đối diện, lá thư giữa bàn | AMB: room tone buổi trưa, ve kêu xa | FOLEY: hơi thở nghẹn, móng tay chạm gỗ bàn]

- **T077.01 · NGƯỜI DẪN · [Trầm, tâm lý] · nghỉ 0,65 s**
  > Có lẽ Huyền đã đoán được Lưu muốn nói gì rồi. Chỉ là đoán trong đầu một chuyện, nghe người ta nói thẳng ra lại là chuyện khác. Một nửa trong cô muốn nghe cho hết, một nửa chỉ muốn bịt tai chạy đi. Cô muốn van anh đừng nói nữa, mà cổ cứ nghẹn lại. Sợ anh nói tiếp, lại cũng sợ anh im luôn. Vì một khi đã nghe rồi, cô không thể giả vờ như chưa biết nữa.
- **T078 · HUYỀN · [Van, nghẹn] · nghỉ 0,45 s**
  > Thôi anh im đi! Anh im đi, tôi van anh.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 5 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Lưu khóc xì xụt, gục mặt xuống bàn cạnh lá thư và quyển toán pháp. Huyền run tay, mắt ướt, ngồi bất động đối diện. Nắng trưa vẫn nghiêng qua khung cửa, ve kêu ngoài sân như không biết gì | AMB: room tone buổi trưa, ve kêu, đồng hồ quả lắc | FOLEY: tiếng khóc nghẹn, ghế dịch, giấy thư chạm bàn]

- **T079 · LƯU · [Khóc, nghẹn] · nghỉ 0,45 s**
  > Thật đấy, tôi đã... tôi đã đau khổ lắm!
- **T079.01 · LƯU · [Trào ra] · nghỉ 0,45 s**
  > Huyền ơi, cô... em không biết rằng anh là người khổ sở nhất đời vì yêu em...
- **T079.02 · LƯU · [Đứt quãng] · nghỉ 0,45 s**
  > Một mối tình u ẩn... thất vọng... Đã bao lâu nay rồi...
- **T079.03 · LƯU · [Kể lể] · nghỉ 0,45 s**
  > Anh định sống đau khổ... để yêu em một cách tối tăm...
- **T079.04 · LƯU · [Oán, vỡ] · nghỉ 0,55 s**
  > Ấy thế mà em cứ lãng mạn, cứ tân thời! Anh không thể nín được nữa!
- **T079.05 · LƯU · [Khóc, oán Tạo hóa] · nghỉ 0,85 s**
  > Anh đương oán trách Tạo hóa sao lại sinh ra là anh có họ với em, làm cho anh không được yêu em... không thể lấy được em, phải khổ sở... Huyền...! Huyền ơi, Huyền!
- **T080 · NGƯỜI DẪN · [Trầm] · nghỉ 0,65 s**
  > Trống ngực Huyền đập rộn ràng, chân tay run lên như bị gió lạnh. Cô sắp nức nở thì Lưu khóc xì xụt, và nước mắt của anh gợi nước mắt của cô chảy ra lã chã. Cô thấy chóng mặt như sắp té nhào từ lầu cao xuống mặt đất.
- **T081 · NGƯỜI DẪN · [Sắc lạnh, đời] · nghỉ 0,55 s**
  > Bọn thiếu niên vẫn chim Huyền bằng cười cợt, liếc mắt, bông đùa, thư văn hoa đầy giọng giả dối.
- **T081.01 · NGƯỜI DẪN · [Deadpan] · nghỉ 0,55 s**
  > Chỉ làm cô lộn ruột.
- **T081.02 · NGƯỜI DẪN · [Trầm, punchline cụ Phụng] · nghỉ 0,85 s**
  > Còn Lưu chim gái bằng sự thành thực, bằng đau khổ, bằng nước mắt. Gái nào trơ trơ như sắt đá cho được.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 4 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Lưu đứng hẳn lên, nghiêm nghị, mặt còn nước mắt. Huyền thẫn thờ đứng dậy, đi ba bước rồi dừng lại, không quay mặt, như đợi anh nói thêm. Hành lang vắng, cửa phòng học mở | AMB: room tone hành lang trưa, ve kêu xa | FOLEY: bước chân Huyền dừng trên gạch, áo dài sột soạt]

- **T082 · LƯU · [Rắn rỏi bất đắc dĩ] · nghỉ 0,75 s**
  > Thôi, tôi xin lỗi em, xin lỗi cô. Cô tha thứ cho, vâng, xin cô cho những lời vừa nói là không đáng để lọt vào tai. Chúng ta đã là anh em họ với nhau, cô không tha lỗi cho tôi thì cũng xin cô giữ kín câu chuyện xảy ra, kẻo người ngoài... dù là...
- **T083 · NGƯỜI DẪN · [Chậm, gợi] · nghỉ 0,85 s**
  > Huyền đứng mãi, không dám quay mặt lại, vẫn ra ý đợi chờ xem Lưu có nói thêm gì nữa không. Anh chỉ trầm ngâm. Thì cô ung dung xuống dưới nhà. Nhưng chính thật ra, cô đã bị một mũi tên của ái tình trúng giữa tim rồi, hết phương cứu chữa.
- **T083.01 · NGƯỜI DẪN · [Tỉnh bơ, phá tường thứ tư] · nghỉ 0,55 s**
  > Khoan đã. Đến đây chắc có bạn đang thắc mắc giống tôi.
- **T083.02 · NGƯỜI DẪN · [Hỏi khán giả] · nghỉ 0,55 s**
  > Lưu yêu Huyền từ lúc nào vậy?
- **T083.03 · NGƯỜI DẪN · [Deadpan] · nghỉ 0,55 s**
  > Mới thấy anh ôm sách, rồi khuyên răn, rồi ghen, giờ đã đau khổ nhất đời vì yêu.
- **T083.04 · NGƯỜI DẪN · [Trò chuyện trực tiếp] · nghỉ 0,55 s**
  > Diễn biến hơi nhanh, đúng không?
- **T083.05 · NGƯỜI DẪN · [Phân tích đời] · nghỉ 0,55 s**
  > Cụ Vũ Trọng Phụng kể rất rõ Lưu yêu đến mức nào, nhưng lại không dành nhiều trang cho chuyện anh bắt đầu yêu ra sao.
- **T083.06 · NGƯỜI DẪN · [Trầm, gợi] · nghỉ 0,85 s**
  > Có lẽ vì điều cụ muốn mổ xẻ không phải một chuyện tình đẹp, mà là những gì xảy ra khi tình yêu đụng phải luân lý và hoàn cảnh. Dù vậy, nói thật, tôi vẫn muốn được thấy thêm một chút quá trình ấy.
- **T083.07 · NGƯỜI DẪN · [Tỉnh bơ, bất ngờ] · nghỉ 0,55 s**
  > Nói thật, đến đây tôi cũng hơi bất ngờ.
- **T083.08 · NGƯỜI DẪN · [Trò chuyện với khán giả] · nghỉ 0,55 s**
  > Từ đầu cứ tưởng Lưu là kiểu thanh niên nghiêm túc, sách vở đầy mình, nói chuyện đâu ra đấy.
- **T083.09 · NGƯỜI DẪN · [Deadpan, hài] · nghỉ 0,55 s**
  > Ai ngờ Huyền mới hỏi có mấy câu, anh đã khóc như mưa.
- **T083.10 · NGƯỜI DẪN · [Trào phúng Gen Z] · nghỉ 0,55 s**
  > Đúng là kiểu sinh viên Bách khoa điển hình. Đại số tuyến tính thì bảy điểm, nhưng đến bài toán tình cảm là bắt đầu vô nghiệm.
- **T083.11 · NGƯỜI DẪN · [Chậm lại, đồng cảm] · nghỉ 0,55 s**
  > Nhưng nghĩ lại cũng tội. Anh thích Huyền thật, lại biết rõ mình không nên thích.
- **T083.12 · NGƯỜI DẪN · [Trầm] · nghỉ 0,55 s**
  > Muốn nói thì không dám, muốn thôi thì không được. Dồn nén mãi, đến lúc bị hỏi trúng tim đen thì vỡ trận.
- **T083.13 · NGƯỜI DẪN · [Ấm, punchline nhẹ] · nghỉ 0,85 s**
  > Mà thôi, người ta yêu lần đầu, có ai được phát sẵn đáp án đâu.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 6 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Montage nhiều ngày sau tỏ tình: Huyền buồn bã ngồi một mình, bạn rủ đi chơi cô lắc đầu; hành lang nhà, Huyền và Lưu tránh mặt nhau, một người vừa tới cửa phòng học người kia quay đi; đồng hồ quả lắc, nắng đổi chiều, áo màu của Huyền nhạt dần trong khung hình | AMB: room tone nhà nhiều buổi nối nhau, phố xa, đồng hồ quả lắc | FOLEY: cổng khép, bước chân tránh nhau trên gạch, trang sách lật chậm]

- **T083.14 · NGƯỜI DẪN · [Trầm, payoff cảnh] · nghỉ 0,65 s**
  > Từ bữa ấy, Huyền lúc nào cũng buồn bã. Cô không còn sống những cuộc vui với bạn, những cuộc vui Lưu không ưa.
- **T083.15 · NGƯỜI DẪN · [Sắc lạnh, hook] · nghỉ 0,85 s**
  > Lưu và Huyền hết sức tránh nhau. Nhưng càng chạy xa ái tình bao nhiêu, lại càng bị ái tình đuổi theo rất gấp.
- **T084 · NGƯỜI DẪN · [Deadpan, đóng hồ sơ] · nghỉ 0,65 s**
  > Thủ phạm đã thú nhận. Hồ sơ khép lại. Chỉ có điều, người đi tra khảo sắp trở thành nạn nhân của tình ái.

---

## Cảnh 06 — Càng tránh càng đuổi

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 6 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Montage nhiều ngày trong nhà ông phán: Huyền buồn bã ngồi một mình bên cửa sổ, bạn ngoài cổng rủ đi chơi cô lắc đầu; hành lang, Huyền và Lưu tránh mặt nhau, một người vừa tới cửa phòng học người kia quay đi; bữa cơm vắng mẹ, bà hai quạt chậm, cha đi vắng, đồng hồ quả lắc đều đều | AMB: room tone nhà nhiều buổi nối nhau, phố xa, đồng hồ quả lắc | FOLEY: cổng khép, bước chân tránh nhau trên gạch, trang sách lật chậm, quạt phe phẩy]

- **T092 · NGƯỜI DẪN · [Trầm, kể] · nghỉ 0,65 s**
  > Từ bữa ấy, Huyền thay đổi hẳn. Lúc nào cũng buồn buồn, bạn rủ đi chơi cũng lắc đầu, nhất là những cuộc vui Lưu không ưa.
- **T093 · NGƯỜI DẪN · [Đời, tâm lý] · nghỉ 0,55 s**
  > Huyền chưa dám nhận mình thích Lưu, nhưng đã bắt đầu chiều ý anh từ lúc nào chẳng hay.
- **T093.01 · NGƯỜI DẪN · [Trào phúng nhẹ] · nghỉ 0,55 s**
  > Hai người cố tránh mặt nhau, dù vẫn sống chung một nhà. Đúng là một tình thế khó xử.
- **T093.02 · NGƯỜI DẪN · [Ấm, gợi] · nghỉ 0,85 s**
  > Miệng thì bảo không muốn gặp, mà tai cứ nghe ngóng tiếng bước chân ngoài hành lang. Tránh thì tránh, nhưng người ta đi vắng lại thấy thiếu.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 6 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Phòng trọ học sinh con giai buổi chiều, tranh mỹ nhân khỏa thân Tây phương và tài tử chiếu bóng treo tường, bàn ghế kê quanh, giữa phòng trống làm sàn nhảy. Paul Sanh âu phục thơm nước hoa, Mai Thiên Tố kính trắng môi son, Huỳnh Liên áo vàng lòe, Bích Ngọc đẹp vẻ đầm. Ngân kéo Huyền vào, Huyền lúng túng nhìn quanh | AMB: room tone phòng trọ, phố xa, đĩa kèn chưa quay | FOLEY: cửa mở, ghế dịch, cười nói thanh niên, giày cao gót trên sàn gỗ]

- **T094 · NGƯỜI DẪN · [Kể, chậm] · nghỉ 0,65 s**
  > Rồi một hôm, Ngân, cô bạn mới của Huyền, rủ cô tới chơi một nơi. Huyền cứ tưởng là nhà bạn học.
- **T094.01 · NGƯỜI DẪN · [Tả cảnh, chậm] · nghỉ 0,65 s**
  > Cửa mở ra, trong phòng đã có mấy anh thanh niên và hai cô gái tân thời, Huỳnh Liên áo vàng lòe, Bích Ngọc đẹp vẻ đầm. Tường treo đầy ảnh mỹ nhân Tây phương khỏa thân. Trong cùng còn một buồng nhỏ chắn màn mỏng, thoáng thấy giường. Nhìn là biết chỗ này không chỉ để học.
- **T094.02 · NGƯỜI DẪN · [Deadpan] · nghỉ 0,65 s**
  > Mang tiếng nhà nữ học sinh, nhìn qua đã thấy giống phòng trọ của đám con trai hơn.
- **T095 · HUYỀN · [Ngơ ngác] · nghỉ 0,55 s**
  > Hai chị này, chị nào là chủ nhà vậy?
- **T096 · NGÂN · [Tự nhiên nhất đời] · nghỉ 0,75 s**
  > Đây là nhà của mấy anh bạn. Hai chị ấy chỉ đến chơi thôi, có ở đây đâu.
- **T096.01 · NGƯỜI DẪN · [Sắc lạnh, bình] · nghỉ 0,55 s**
  > Trai gái tân thời lấy danh nghĩa bạn bè, giao hữu để gặp nhau, nhảy đầm, tán tỉnh. Ai cũng hiểu trong đó có ái tình, chỉ là không ai nói thẳng ra.
- **T096.02 · NGƯỜI DẪN · [Tư liệu đời] · nghỉ 0,55 s**
  > Thời đó, nam nữ ôm nhau nhảy đầm là cú sốc. Báo chí tranh cãi đạo đức hàng trăm số, các nhà đạo đức trong xã hội lo các cô gái tân thời mê nhảy rồi sa ngã.
- **T096.03 · NGƯỜI DẪN · [Deadpan, tư liệu] · nghỉ 0,85 s**
  > Vũ Trọng Phụng trong Lục xì còn liệt gái nhảy ở các tiệm khiêu vũ là một trong năm loại đĩ: đĩ có giấy, đĩ lậu, cô đào, gái nhảy, và me Tây. Nghe thì gắt, nhưng nó cho thấy xã hội lúc ấy nhìn một điệu nhảy bằng con mắt nào.
- **T096.04 · NGƯỜI DẪN · [Giải thích duyên, sắc] · nghỉ 0,75 s**
  > Chắc nhiều bạn trẻ nghe “me Tây” thấy lạ. Đó là người đàn bà Việt bước vào nhà một người đàn ông Tây, làm vợ, làm lẽ, hay chỉ sống chung một mái nhà. Chưa chắc người đàn bà ấy đã bán mình. Nhưng miệng đời đã đóng dấu lên trán cô ấy trước cả khi hỏi cô ấy là ai.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 5 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Cả bọn tranh luận khiêu vũ, Paul Sanh vặn đĩa kèn, ba cặp nhảy theo giáo sư khiêu vũ. Ngân và Huyền ngồi ngắm. Ngân đỏ mặt thú thật đã lén học nhảy đầm | AMB: đĩa kèn valse cũ, room tone phòng trọ, cười nói | FOLEY: kim đĩa kèn chạm rãnh, giày nhảy trên sàn gỗ, váy áo sột soạt]

- **T097 · NGƯỜI DẪN · [Trào phúng] · nghỉ 0,65 s**
  > Trong phòng hôm ấy, cả bọn lại cãi nhau đúng chuyện người lớn ngoài kia đang cãi: khiêu vũ có dâm không? Các cụ bảo dâm ô, thanh niên bảo mỹ thuật. Nếu nhảy là dâm thì cả châu Âu dâm mấy nghìn năm rồi à? Nghe cũng có lý. Chỉ là mỹ thuật gì mà ôm eo, chạm đùi, thở gấp theo nhạc, ranh giới với ham muốn hơi mỏng.
- **T098 · NGÂN · [Vật nài] · nghỉ 0,45 s**
  > Huyền, ra thử một bài đi! Đừng ngồi nhìn nữa. Nhảy được rồi nghe nhạc là người nhẹ bẫng như đi trên mây ấy, hay lắm!
- **T098.01 · NGƯỜI DẪN · [Giới thiệu, deadpan] · nghỉ 0,55 s**
  > Huyền nhảy với Ngân được mấy bước thì chạm giày nhau, luống cuống đứng im, Ngân cười rũ rượi. Đúng lúc ấy một anh thanh niên mới đến, người cả bọn gọi là giáo sư khiêu vũ, bước tới mời Huyền.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 6 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Huyền nhảy với Ngân luống cuống chạm giày, đứng im, Ngân cười rũ rượi. Giáo sư khiêu vũ kính cẩn giơ tay mời Huyền, một tay cầm tay cô, cánh tay kia ôm ngang lưng, mắt nhìn trần nghiêm nghị, chân đuổi nhịp kèn. Má Huyền đỏ bừng, gục đầu vào vai anh giấu mặt | AMB: đĩa kèn valse, room tone phòng trọ | FOLEY: giày chạm nhau, sàn gỗ kêu, hơi thở gấp, váy áo sột soạt]

- **T099 · GIÁO SƯ KHIÊU VŨ · [Kính cẩn, chim gái] · nghỉ 0,55 s**
  > Thưa quý nương, Ngân mới chỉ là học trò của tôi mà thôi, đã luyện tập cho ai thế nào được! Xin quý nương theo tôi, tôi entrainer mười phút thì quý nương sẽ hiểu rõ cái mỹ thuật tối cao của nhảy đầm.
- **T100 · NGƯỜI DẪN · [Chậm, gợi cảm tinh tế] · nghỉ 0,65 s**
  > Huyền chưa kịp chối, anh ta đã cầm tay cô, ôm ngang lưng, bước theo nhịp nhạc. Má cô đỏ bừng, cả người như có điện chạy qua, đầu óc mụ mị đi.
- **T101 · NGƯỜI DẪN · [Sắc lạnh] · nghỉ 0,65 s**
  > Cảm giác ấy chưa hẳn là khoái lạc, nhưng thật đến đáng sợ. Nửa đùa nửa thật, càng nhảy càng tăng. Huyền gục đầu vào vai anh ta để giấu mặt, sợ mấy cô kia nhìn qua là biết ngay cô đang cảm thấy gì.
- **T101.01 · NGƯỜI DẪN · [Chậm, gợi] · nghỉ 0,65 s**
  > Giáo sư khiêu vũ nắm chặt tay Huyền, ôm khít lưng cô, môi mấp máy như muốn xin một cái hôn, mắt đờ đẫn. Huyền rùng mình, đứng đờ người ra. Anh ta buông cô ra, ngồi xuống ghế thở gấp. Huyền về ngồi cạnh Ngân, mặt vẫn đỏ bừng mãi không nguôi.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 4 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Giáo sư nắm chặt tay Huyền, ôm khít lưng, môi mấp máy như xin hôn, mắt đờ đẫn. Huyền rùng mình đứng đờ người, anh buông ra ngồi xuống ghế thở ỳ ạch. Huyền ngồi cạnh Ngân, mặt đỏ bừng mãi | AMB: đĩa kèn valse chậm lại, room tone phòng trọ | FOLEY: giày dừng trên sàn, ghế kêu, hơi thở gấp]

- **T102 · GIÁO SƯ KHIÊU VŨ · [Chữa thẹn] · nghỉ 0,55 s**
  > Hoài của! Đương dẻo bước thì quý nương lại đứng lại! Cô có khuynh hướng về khiêu vũ lắm, chắc cô đã có tập nhảy vài bận thì mới có những bước chân ngọt đến như thế được.
- **T103 · HUYỀN · [Đỏ mặt, cãi] · nghỉ 0,55 s**
  > Không, tôi đã tập nhảy bao giờ đâu!
- **T104 · NGƯỜI DẪN · [Trầm, tâm lý] · nghỉ 0,65 s**
  > Hôm ấy, cảm giác tê mê quay lại. Ham muốn lúc trước tưởng đã nguội như than dưới tro, nay bị một điệu nhảy khêu lên, cháy lại còn mạnh hơn.
- **T105 · NGƯỜI DẪN · [Sắc, đời] · nghỉ 0,65 s**
  > Nhắm mắt lại, Huyền chỉ mơ được Lưu ôm trong lòng. Cô tự nhủ anh là chồng mình rồi, tưởng tượng với chồng thì có gì sai. Lý luận nghe rất xuôi, chỉ là nó xuôi đúng hướng ham muốn muốn đi.
- **T105.01 · NGƯỜI DẪN · [Bình, đồng cảm] · nghỉ 0,55 s**
  > Tui nghĩ khán giả ai cũng từng trải qua lần đầu cảm xúc như thế. Một cái chạm tay, một điệu nhạc, một người đứng quá gần, tự nhiên cơ thể mình biết trước cả đầu óc.
- **T105.02 · NGƯỜI DẪN · [Bình, trầm] · nghỉ 0,55 s**
  > Hồi ấy, chẳng ai dạy Huyền phải hiểu những rung động đầu đời như thế nào. Người lớn chỉ biết cấm, biết mắng, rồi bảo con gái phải ngoan.
- **T105.03 · NGƯỜI DẪN · [Bình, đồng cảm] · nghỉ 0,55 s**
  > Mà tuổi mới lớn lạ lắm. Có những cảm giác đến trước cả khi người ta đủ khôn để hiểu chúng. Vừa tò mò, vừa sợ hãi, vừa muốn tin rằng điều mình đang cảm thấy là đúng.
- **T105.04 · NGƯỜI DẪN · [Bình, tâm lý] · nghỉ 0,55 s**
  > Huyền cũng vậy. Cô chưa phân biệt nổi đâu là tình yêu, đâu là ham muốn, đâu chỉ là nỗi khao khát được một người thương mình.
- **T105.05 · NGƯỜI DẪN · [Bình, ngây thơ] · nghỉ 0,55 s**
  > Thế là cô tự tìm cho mình một lời giải thích dễ chịu nhất: anh là chồng mình rồi. Nghe thì ngây thơ.
- **T105.06 · NGƯỜI DẪN · [Bình, chốt] · nghỉ 0,85 s**
  > Nhưng đôi khi, người ta tự dối mình không phải vì muốn làm điều sai, mà vì chẳng biết phải đối diện với lòng mình thế nào.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 3 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Buổi chiều hôm sau, nắng nghiêng qua gác vắng, cặp sách anh cả mở trên bàn, tập ảnh giấy rơi tung tóe, Huyền ngồi bên cửa sổ mặt nóng | AMB: room tone gác vắng, phố xa, đồng hồ quả lắc | FOLEY: cặp mở, giấy rơi, ngón tay run]

- **T105.07 · NGƯỜI DẪN · [Mở chậm] · nghỉ 0,55 s**
  > Chiều hôm sau, nhà vắng. Cha và vợ bé đi chơi, Lưu và anh cả đi xem chớp bóng. Huyền một mình trên gác rộng.
- **T105.08 · NGƯỜI DẪN · [Mở chậm, vật chứng] · nghỉ 0,55 s**
  > Cô lục cặp sách anh tìm bút chì chép kiểu áo. Cặp sách phồng lên, rút một quyển sách ra, một tập ảnh giấy rơi tung tóe xuống sàn.
- **T105.09 · NGƯỜI DẪN · [Tinh tế, ẩn dụ] · nghỉ 0,65 s**
  > Huyền nhặt lên. Những người đàn bà Tây phương trong ảnh không mặc gì để che. Mặt cô nóng bừng, tim đập mạnh, như vừa mở nhầm một cánh cửa không nên mở.
- **T105.10 · NGƯỜI DẪN · [Chậm, ám] · nghỉ 0,85 s**
  > Cô ngồi bên cửa sổ nắng nghiêng, xem mãi không dứt ra được. Càng xem, cánh cửa ấy càng không khép lại.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 5 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Huyền chập ảnh lại cất vào sách nhét cặp, ra hiên sau ngồi, rồi lên giường trùm chăn như người ốm. Trong chăn tối, mí mắt nhắm mà hình ảnh vẫn chiếu, cô cắn ngón tay, úp mặt xuống gối, thở tức ngực, mệt lả dần | AMB: room tone gác chiều chuyển tối, phố xa nhỏ dần | FOLEY: cặp sách gập lại, chăn bông sột soạt, hơi thở gấp rồi chậm]

- **T108 · NGƯỜI DẪN · [Trầm] · nghỉ 0,65 s**
  > Xem xong cô lại xấu hổ, tự thấy mình hư, vội cất ảnh vào cặp. Nhưng ảnh không chịu ở trong cặp, nó chui theo vào chăn. Nhắm mắt lại vẫn thấy chiếu đi chiếu lại. Cô cắn ngón tay, úp mặt xuống gối, mãi mới mệt lả thiếp đi.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 6 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Đêm khuya, đồng hồ điểm ba giờ. Huyền tỉnh dậy trên giường, một tay tê như nghìn mũi kim châm. Qua vách gỗ sơn xanh phòng cha và vợ bé, tiếng hôn, hơi thở, giường lò xo rung lắc rắc. Huyền thở dài, rón rén xuống giường xỏ dép dừa, lần mò xuống thang như tên trộm, qua sân vào phòng học anh, lấy ghế ra cửa sổ nhìn trăng sao | AMB: room tone đêm, đồng hồ quả lắc điểm ba giờ, tiếng qua vách mờ, côn trùng sân | FOLEY: dép dừa trên gạch, thang gỗ kêu khẽ, ghế mây dịch, cửa sổ mở]

- **T109 · NGƯỜI DẪN · [Chậm, đêm] · nghỉ 0,65 s**
  > Huyền thiếp đi lúc nào không biết. Trong mơ toàn những hình ảnh chập chờn, nóng hổi, đáng sợ. Rồi cô tỉnh dậy.
- **T109.01 · NGƯỜI DẪN · [Đêm, đồng hồ] · nghỉ 0,65 s**
  > Đồng hồ dưới nhà điểm ba giờ đêm. Căn gác tối om. Huyền nằm im, nghe tiếng tim mình đập trong chăn.
- **T109.02 · NGƯỜI DẪN · [Qua vách, chậm] · nghỉ 0,65 s**
  > Sau vách gỗ là phòng cha với vợ bé. Tiếng hôn rất khẽ. Tiếng thở gấp. Giường lò xo rung lên từng hồi, như cả không gian bị ái tình của người lớn chiếm hết.
- **T110 · NGƯỜI DẪN · [Trầm, rón rén] · nghỉ 0,65 s**
  > Huyền thở dài. Cô rón rén xuống giường, xỏ dép, lần mò xuống thang như tên trộm trong chính nhà mình.
- **T110.01 · NGƯỜI DẪN · [Trăng, chờ] · nghỉ 0,75 s**
  > Qua sân, cô trốn vào phòng học của anh, kéo ghế ra cửa sổ ngồi nhìn trăng sao, như tìm một khoảng trời sạch để thở. Mệt lắm rồi mà không dám quay về giường, vì sau vách gỗ, đêm của người lớn vẫn chưa chịu ngủ.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 4 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Tiếng bước chân từ gác trên đi xuống, dừng ngoài cửa phòng học. Huyền ngồi ghế mây bên cửa sổ trăng khựng lại, không dám quay đầu | AMB: room tone phòng học đêm, côn trùng sân, đồng hồ quả lắc xa | FOLEY: bước chân xuống thang, dép trên gạch, ghế mây kêu khẽ]

- **T111 · NGƯỜI DẪN · [Hook, chậm] · nghỉ 0,65 s**
  > Rồi có tiếng người từ gác trên đi xuống. Bước chân chậm, ngập ngừng, như cũng đang chạy trốn một điều gì sau vách gỗ.
- **T111.01 · NGƯỜI DẪN · [Hồi hộp, xấu hổ] · nghỉ 0,75 s**
  > Huyền khựng lại, mặt nóng bừng. Cô sợ người ấy biết vì sao mình ngồi đây. Sợ hơn nữa, người ấy cũng đang chạy trốn tiếng ái tình sau vách như mình.
- **T112 · LƯU · [Ngạc nhiên, khẽ] · nghỉ 0,85 s**
  > Huyền ngồi đấy à?
- **T112.01 · NGƯỜI DẪN · [Chuyển cảnh, tả] · nghỉ 0,75 s**
  > Huyền quay lại. Lưu đứng ngoài ngưỡng cửa phòng học, áo the đen sờn, ôm sách trước ngực như một tấm khiên. Trăng đổ qua sân gạch, chia căn phòng thành hai nửa sáng tối. Huyền ngồi một bên vệt trăng, Lưu đứng bên kia, cả hai đều không dám bước qua trước.

---

## Cảnh 07 — Đêm trăng, những câu hỏi

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 5 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Phòng học đêm trăng, Huyền ngồi ghế mây bên cửa sổ, Lưu đứng ngoài ngưỡng cửa, sách cũ ôm trước ngực, trăng đổ qua sân gạch | AMB: room tone phòng học đêm, côn trùng sân, đồng hồ quả lắc xa | FOLEY: dép Lưu dừng trên gạch, ghế mây kêu khẽ]

- **T113 · HUYỀN · [Lạnh, hơi châm chọc] · nghỉ 0,45 s**
  > Anh đứng đấy làm gì? Lại định xem em có làm điều gì hư hỏng không à?
- **T114 · LƯU · [Ngập ngừng, mệt mỏi] · nghỉ 0,55 s**
  > Anh không ngủ được. Trên gác ồn quá.
- **T115 · NGƯỜI DẪN · [Trầm, chậm] · nghỉ 0,65 s**
  > Hai người cùng không ngủ được, lại gặp nhau trong phòng học. Ngoài sân, trăng sáng. Trong nhà, những chuyện người lớn vẫn chưa chịu yên.
- **T116 · HUYỀN · [Bình thản, sắc lạnh, nhìn thẳng] · nghỉ 0,55 s**
  > Hôm trước anh bảo thương em đến khổ sở. Em hỏi thật, anh thương em, hay anh chỉ không chịu nổi chuyện em chẳng thuộc về anh?
- **T117 · LƯU · [Trầm, nghẹn nhẹ, nhìn thẳng] · nghỉ 0,75 s**
  > Anh không dám nhận lòng mình hoàn toàn cao thượng. Anh có ghen, có ích kỷ, có muốn giữ em cho riêng mình. Nhưng thương một người đâu có nghĩa là được quyền sở hữu người ấy. Điều đó... anh hiểu hơi muộn.
- **T118 · HUYỀN · [Cười nhạt, sắc] · nghỉ 0,55 s**
  > Để mong em về, hay để có người mà mắng?
- **T119 · LƯU · [Khựng lại, nhận lỗi] · nghỉ 0,65 s**
  > Có lẽ cả hai. Anh đã nhiều lần lấy cớ khuyên em, trong khi thật ra anh ghen.
- **T120 · NGƯỜI DẪN · [Tỉnh bơ, trào phúng nhẹ] · nghỉ 0,65 s**
  > Một lời thú nhận chẳng lấy gì làm vẻ vang. Nhưng ít ra, lần này Lưu không đem đạo đức ra làm bình phong cho lòng ghen của mình.
- **T121 · HUYỀN · [Dịu đi một chút, vẫn dè chừng] · nghỉ 0,55 s**
  > Anh ghen thì cứ nói là ghen. Sao lại bảo em hư? Anh có biết những lời ấy làm em ghét anh thế nào không?
- **T122 · LƯU · [Nhỏ, hổ thẹn] · nghỉ 0,65 s**
  > Anh biết. Bây giờ thì biết. Anh xin lỗi em.
- **T123 · HUYỀN · [Ngừng một nhịp, hỏi khẽ] · nghỉ 0,55 s**
  > Thế nếu em vẫn cứ như bây giờ? Vẫn thích đi chơi, thích mặc đẹp, thích cãi lại anh?
- **T124 · LƯU · [Chậm, vụng về] · nghỉ 0,65 s**
  > Anh không dám nói mình sẽ chẳng bao giờ khó chịu. Nhưng anh sẽ cố đừng lấy cái khó chịu của mình mà bắt em phải đổi khác.
- **T124.01 · HUYỀN · [Nửa đùa, nửa thật, dịu giọng] · nghỉ 0,65 s**
  > Nghe cũng được đấy. Nhưng anh nhớ lấy lời. Em không dễ bảo như anh tưởng đâu.
- **T124.02 · HUYỀN · [Hóm hỉnh nhẹ, chủ động mở lòng] · nghỉ 0,75 s**
  > Thế thì anh ngồi xuống đi. Đứng đấy mãi, trông cứ như sắp bắt lỗi em lần nữa.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 5 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Lưu thoáng ngạc nhiên, đặt sách xuống bàn rồi kéo ghế ngồi đối diện Huyền, giữ khoảng cách vừa phải, Huyền nhìn anh khẽ mỉm cười, ánh trăng trải dài giữa hai chiếc ghế | AMB: côn trùng ngoài sân, đồng hồ quả lắc xa | FOLEY: sách đặt xuống bàn, ghế mây dịch nhẹ]

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 4 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Lưu ngồi đối diện Huyền, ánh trăng giữa hai ghế, Huyền khẽ mỉm cười | AMB: côn trùng sân, đồng hồ xa | FOLEY: ghế mây, sách trên bàn]

- **T124.025 · NGƯỜI DẪN · [Tả, chậm] · nghỉ 0,65 s**
  > Lưu thoáng ngạc nhiên, đặt sách xuống bàn rồi kéo ghế ngồi đối diện Huyền, giữ khoảng cách vừa phải. Huyền nhìn anh khẽ mỉm cười, ánh trăng trải dài giữa hai chiếc ghế.
- **T124.03 · NGƯỜI DẪN · [Trầm, ấm, chậm] · nghỉ 0,85 s**
  > Lưu ngồi xuống. Huyền không tránh ánh mắt anh nữa. Cô vẫn chưa biết những lời vừa nghe có đáng tin hay không. Nhưng ít nhất, đêm ấy, cô muốn nghe anh nói tiếp.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 8 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Lưu ngồi đối diện Huyền, ánh trăng giữa hai ghế, Huyền nhìn anh lâu, tay cô đặt lên tay anh trên đầu gối, anh khựng lại rồi nắm lấy, hai người đứng dậy chậm, sách trên bàn khép lại, cửa phòng học khép nhẹ | AMB: room tone đêm, côn trùng sân xa dần | FOLEY: ghế mây, áo sột soạt, cửa gỗ khép, hơi thở gần]

- **T125 · NGƯỜI DẪN · [Chậm, gợi] · nghỉ 0,65 s**
  > Huyền nhìn Lưu rất lâu. Cô đã thách thức đủ rồi, thử lòng đủ rồi. Giờ chỉ còn một câu hỏi không nói thành lời: anh có dám ở lại với em không, ngay cả khi em không ngoan?
- **T126 · NGƯỜI DẪN · [Tinh tế, thân mật] · nghỉ 0,65 s**
  > Cô đặt tay lên tay anh. Lưu khựng lại, như sợ chỉ một cử động mạnh sẽ làm vỡ mất khoảnh khắc này. Rồi anh nắm lấy tay cô, run run, kéo cô đứng dậy khỏi ghế mây.
- **T127 · NGƯỜI DẪN · [Ẩn dụ, chậm] · nghỉ 0,65 s**
  > Ánh trăng vẫn trải dài giữa hai chiếc ghế, nhưng Huyền bước qua vệt sáng ấy. Bước qua cái tên anh em họ, qua lời dặn con gái phải ngoan, qua cả nỗi sợ bị gọi là đồ đĩ.
- **T128 · NGƯỜI DẪN · [Gợi cảm tinh tế] · nghỉ 0,75 s**
  > Lưu ôm cô vào lòng. Ánh trăng lướt trên cổ Huyền, trên đường cong eo thon dưới lớp áo mỏng. Anh nhìn cô như nhìn một trang sách mình không dám lật, mà cũng không nỡ gấp lại.
- **T129 · NGƯỜI DẪN · [Chậm, fade] · nghỉ 0,85 s**
  > Ngoài sân, trăng vẫn sáng. Trong phòng học, bóng hai người trên vách chậm rãi nhập làm một. Rồi trong cuốn nhật ký Huyền trao cho tôi, cô bỏ trống nửa trang cho đêm ấy. Nửa trang trắng, không một chữ. Có những đêm, chữ nghĩa đứng ngoài cửa như người thừa. Cô chỉ để lại nửa trang trắng, như một ký ức cô chỉ muốn giữ cho riêng mình.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 6 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Sáng hôm sau, Huyền ngồi bên giường gác, áo xộc xệch, tay ôm bụng dưới, mặt tái, nhìn vệt nắng qua cửa sổ, Lưu đứng ngoài cửa không dám vào | AMB: room tone sáng, phố xa, chim sân | FOLEY: giường kêu, áo sột soạt, hơi thở run]

- **T130 · NGƯỜI DẪN · [Trầm, hậu quả] · nghỉ 0,75 s**
  > Sáng hôm sau, Huyền soi gương rất lâu. Vẫn gương mặt ấy, vẫn đôi mắt ấy, mà cô cứ thấy mình khác rồi. Đau một chút, sợ một chút, xấu hổ một chút, rồi lại tự hỏi: mình có hư không, hay mình chỉ vừa lớn lên theo cách không ai chịu dạy?
- **T131 · NGƯỜI DẪN · [Sắc, chốt] · nghỉ 0,85 s**
  > Tui nghĩ nhiều cô gái từng có buổi sáng như thế. Không hẳn hối hận, cũng chưa chắc hạnh phúc. Chỉ là nằm im nghe tim mình đập, vừa muốn người ấy nhắn một câu tử tế, vừa sợ nếu người ta quay lưng thì mình biết giấu mặt vào đâu.
- **T132 · NGƯỜI DẪN · [Hook] · nghỉ 0,85 s**
  > Huyền cũng vậy. Cô không sợ đêm qua bằng sợ sáng nay phải đối diện với mọi người. Sợ cha mẹ biết, sợ Lưu đổi khác. Còn chuyện ngoan hay hư, Huyền đã chán nghe người khác chấm điểm đời mình rồi.
- **T132.01 · NGƯỜI DẪN · [Hook, kịch tính] · nghỉ 0,65 s**
  > Đúng lúc Huyền còn chưa biết phải nhìn Lưu thế nào sáng nay, ngoài cổng bỗng có tiếng xe kéo phanh lại. Tiếng guốc mẹ Huyền từ quê trở về, gấp gáp qua sân gạch.
- **T132.02 · NGƯỜI DẪN · [Hook, tin dữ] · nghỉ 0,85 s**
  > Mẹ không về một mình. Bà mang theo một tin cả nhà đã giấu Huyền: nhà cậu Kim đã sang hỏi cưới, và cha cô đã gật đầu.

---

## Cảnh 08 — Ba hôm trước ngày cưới

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 4 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Trăng phòng học mờ dần thành nắng sáng, ghế mây trống, sách trên bàn, khăn tiền mở ra | AMB: côn trùng đêm chuyển chim sáng, phố xa | FOLEY: cửa sổ mở, giấy thư sột soạt]

- **T132.03 · NGƯỜI DẪN · [Chuyển cảnh 07→08] · nghỉ 0,75 s**
  > Đêm trăng qua đi, nắng sáng tràn vào phòng học. Huyền và Lưu không còn chỉ hỏi nhau thương là gì nữa. Họ bắt đầu tính chuyện sống thế nào, trốn ra sao, và nếu nhà này biết chuyện thì còn đường nào để đi.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 6 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Sáng sau đêm trăng, phòng học, Lưu viết thư vào Nam Kỳ xin việc dạy học, Huyền ngồi đối diện ôm khăn tiền, sách sờn gáy, nắng cửa sổ | AMB: room tone sáng, phố xa, chim sân | FOLEY: bút viết giấy, phong bì gấp, tiền chạm bàn]

- **T133 · NGƯỜI DẪN · [Chậm, bàn trốn] · nghỉ 0,65 s**
  > Sáng hôm sau, phòng học đầy nắng, sách sờn gáy nằm trên bàn, khăn tay tiền mở ra bên cạnh. Sau đêm trăng, Huyền và Lưu bàn chuyện trốn như người lớn thật sự. Lưu viết thư vào Nam Kỳ xin một chân dạy học, chờ hồi âm. Huyền đếm tiền dành dụm, tính vé tàu, phòng thuê, những thứ rất nhỏ mà hai người trẻ tưởng đủ để bắt đầu một đời khác.
- **T133.01 · HUYỀN · [Thực tế, quyết] · nghỉ 0,55 s**
  > Em đếm rồi. Đủ hai vé tàu vào Nam, thuê một gian phòng nhỏ, ăn được một tháng. Anh dạy học, em may vá. Mình sống được.
- **T133.02 · LƯU · [Lo, thật] · nghỉ 0,45 s**
  > Em ăn một tháng, hay cả hai đứa ăn một tháng?
- **T133.03 · HUYỀN · [Hóm, thách thức] · nghỉ 0,55 s**
  > Cả hai, nếu anh ăn ít. Anh mà hối hận vì đói, em bỏ anh ở ga luôn đấy.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 5 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Montage vài ngày chờ thư, hộp thư trống, Huyền nhìn cổng, Lưu phòng học lật sách không yên, lịch cưới Kim tiến gần, thợ may đo vải xa | AMB: room tone nhiều buổi, phố xa, đồng hồ quả lắc | FOLEY: hộp thư mở đóng, sách lật, kéo vải xa]

- **T133.04 · NGƯỜI DẪN · [Chờ đợi, montage] · nghỉ 0,55 s**
  > Rồi hai người chờ. Hộp thư ngoài cổng mở ra đóng vào, Huyền nhìn cổng đến mỏi mắt, Lưu lật sách mà chữ không vào đầu.

- **T133.05 · NGƯỜI DẪN · [Chờ thư Nam Kỳ] · nghỉ 0,55 s**
  > Chờ thư Nam Kỳ, chờ một chỗ dạy học, chờ một lối thoát không phải quỳ xin cha mẹ.

- **T133.06 · NGƯỜI DẪN · [Tin dữ] · nghỉ 0,75 s**
  > Thư chưa đến, nhưng tin khác đến trước: mẹ Huyền từ quê trở về, nhà cậu Kim đã sang hỏi cưới, cha cô đã gật đầu.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 5 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Bữa cơm tối, cha đầu bàn, mẹ vừa về quê cúi mặt, bà hai phe quạt, Huyền đứng dậy, Lưu hành lang ôm sách | AMB: room tone bữa cơm, đồng hồ quả lắc, phố tối xa | FOLEY: ghế dịch, chén đũa dừng, quạt ngừng]

- **T134 · HUYỀN · [Thẳng, thách thức] · nghỉ 0,45 s**
  > Con không lấy cậu Kim.
- **T135 · CHA HUYỀN · [Giận] · nghỉ 0,45 s**
  > Mày nói lại xem?
- **T136 · HUYỀN · [Đối đáp] · nghỉ 0,55 s**
  > Con không thương cậu ấy. Cha chưa hỏi con một câu nào, sao cha đã nhận lời người ta?
- **T137 · CHA HUYỀN · [Thể thống] · nghỉ 0,65 s**
  > Con gái nhà này không cần thương trước. Lấy chồng rồi khắc thương. Nhà cậu Kim là tham tá, có ô tô, có của ăn của để. Mày định làm mất thể thống nhà này đến bao giờ?
- **T137.01 · NGƯỜI DẪN · [Giải thích tham tá] · nghỉ 0,55 s**
  > Tham tá thời Pháp thuộc là công chức hành chính hạng trung, kiểu chuyên viên nhà nước thời nay, lương cao, có ô tô, có tiếng nói.

- **T137.02 · NGƯỜI DẪN · [Xi-vi biết đi] · nghỉ 0,55 s**
  > Trong mắt ông phán, Kim là một cái xi-vi biết đi: chức vụ, nhà giàu, xe riêng, răng vàng.

- **T137.03 · NGƯỜI DẪN · [Trào phúng] · nghỉ 0,55 s**
  > Thời nay gọi là xem xi-vi rồi chốt luôn, không cần phỏng vấn. Thời ấy còn tệ hơn, xi-vi này do cha duyệt.

- **T137.04 · NGƯỜI DẪN · [Punchline Tinder] · nghỉ 0,75 s**
  > May là ngày đó không có Tinder, chứ không là ông phán lướt Tinder thay con gái.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 4 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Huyền nhìn mẹ, mẹ cúi chén cơm, bà hai phe quạt, Lưu hành lang khựng | AMB: room tone bữa cơm, đồng hồ quả lắc | FOLEY: đũa chạm chén, quạt phe phẩy]

- **T138 · BÀ HAI · [Châm, đời] · nghỉ 0,65 s**
  > Chị cả nói với cháu đi. Con gái lớn rồi, kén chọn quá người ta lại bảo nhà mình không biết dạy. Cậu Kim giàu thế, bao nhiêu nhà muốn gả con mà không được.
- **T139 · HUYỀN · [Sắc, thách thức] · nghỉ 0,65 s**
  > Thế sao dì không gả cho cậu ấy? Dì thích ô tô, thích nhà giàu, dì lấy đi. Con chỉ xin cha mẹ hỏi con một câu thôi: con có muốn không?

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 4 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Cha đập bàn, chén trà nảy, mẹ nắm tay áo Huyền, Lưu bước tới rồi dừng | AMB: room tone bữa cơm cắt ngang, đồng hồ chạy | FOLEY: tay đập bàn, chén trà chạm đĩa, ghế dịch]

- **T140 · CHA HUYỀN · [Quát, nhốt] · nghỉ 0,65 s**
  > Láo! Từ hôm nay mày ở trong phòng, không ra phố, không tiếp khách, không đọc sách vớ vẩn nữa. Cuối tháng này cưới. Ai còn dung túng cho nó, đừng trách tao.
- **T141 · NGƯỜI DẪN · [Lưu biến mất] · nghỉ 0,65 s**
  > Từ hôm ấy, Lưu ít về nhà ăn cơm, nhiều đêm không ngủ ở phòng học nữa. Huyền muốn hỏi anh đi đâu, lại sợ hỏi nhiều người ta sinh nghi. Cô chỉ nhìn ghế trống bên bàn sách, ruột gan càng lúc càng nóng như lửa đốt.
- **T142 · HUYỀN · [Khẽ, lo] · nghỉ 0,55 s**
  > Anh Lưu mấy hôm nay không về ăn cơm. Cha mẹ có biết anh đi đâu không?
- **T142.01 · CHA HUYỀN · [Lạnh, gạt] · nghỉ 0,55 s**
  > Nó lớn rồi, đi đâu thì đi. Mày lo chuyện cưới của mày đi, đừng lo chuyện thiên hạ.
- **T142.02 · NGƯỜI DẪN · [Đóng câu hỏi] · nghỉ 0,65 s**
  > Huyền im lặng. Cô không dám hỏi nữa, vì hỏi thêm một câu, người ta sẽ biết cô đang chờ ai.
- **T143 · NGƯỜI DẪN · [Bình, sắc] · nghỉ 0,75 s**
  > Người trẻ phản kháng thường không bắt đầu bằng một bài diễn văn. Nó bắt đầu bằng một câu rất nhỏ: “Con không muốn.” Nhưng trong nhà ông phán, câu ấy nặng hơn cả việc mất thể thống. Vì nếu Huyền được quyền không muốn lấy Kim, mẹ cô cũng sẽ phải tự hỏi vì sao cả đời mình chưa từng được quyền không muốn điều gì.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 8 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Montage ngày cưới tiến gần, Huyền bị nhốt phòng, thợ may đo áo gấm, sính lễ Kim đưa vào sân, Lưu chờ thư Nam Kỳ hộp thư trống, lịch xé từng ngày | AMB: room tone nhiều ngày, phố xa, còi tàu xa | FOLEY: then cửa, kéo vải, hộp thư mở, giấy lịch xé]

- **T144 · NGƯỜI DẪN · [Montage, bế tắc] · nghỉ 0,75 s**
  > Những ngày sau đó, sân nhà ông phán đầy sính lễ, phòng khách trải vải gấm, thợ may ra vào, họ hàng xì xào. Nhà ông phán chuẩn bị cưới như chuẩn bị một lễ hội. Huyền bị giữ trong phòng, ngày nào cũng nhìn ra cổng, chờ một lá thư, chờ một người, chờ một tin tức đủ làm đám cưới dừng lại.
- **T145 · LƯU · [Khẽ, trấn an] · nghỉ 0,55 s**
  > Huyền cứ yên tâm. Còn hai tuần nữa. Anh xin khất ít ngày, đừng rối trí.
- **T146 · NGƯỜI DẪN · [Lo, montage] · nghỉ 0,65 s**
  > Huyền cố yên tâm trông cậy nơi Lưu. Cô không biết lời trấn an ấy là để dỗ cô, hay để Lưu tự dỗ chính mình.
- **T147 · NGƯỜI DẪN · [Bí ẩn, chậm] · nghỉ 0,85 s**
  > Rồi một buổi sáng, ghế của Lưu bên bàn cơm trống. Buổi tối, phòng học cũng trống. Huyền hỏi, cha chỉ gạt đi. Cô không dám hỏi nữa, chỉ nghe tiếng thợ may, tiếng họ hàng, tiếng chuẩn bị cưới mỗi ngày một gần, còn người mình chờ thì không thấy đâu.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 6 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Đêm, đèn dầu thấp, sách sờn gáy mở trang cũ, Lưu ngồi lặng, không tả phương thức, không hình trực diện | AMB: mưa mái tôn nhỏ, còi tàu xa, room tone phòng trọ | FOLEY: sách khép, ghế dịch khẽ rồi yên]

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 5 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Lưu đêm, ngồi một mình, thư Nam Kỳ chưa đến, sách mở không đọc, tay ôm đầu | AMB: mưa mái tôn, còi tàu xa | FOLEY: giấy thư cũ sột soạt, ghế dịch]

- **T147.01 · NGƯỜI DẪN · [Tâm lý Lưu] · nghỉ 0,75 s**
  > Huyền không biết Lưu đang ở đâu. Cô chỉ biết mỗi ngày trôi qua, áo cưới gần xong hơn, sính lễ đầy sân hơn, còn lời hứa của Lưu mỏng dần như sợi chỉ. Ban ngày cô tự nhủ còn hai tuần, còn thư Nam Kỳ, còn cách. Ban đêm, nghe tiếng họ hàng bàn chuyện cưới dưới nhà, cô nằm im, ruột gan nóng như lửa đốt, sợ nhất là sáng mai thức dậy vẫn không thấy anh.

- **T148 · NGƯỜI DẪN · [Không lãng mạn hóa] · nghỉ 0,85 s**
  > Sáng hôm ấy, nhà ông phán bỗng yên lạ. Không tiếng thợ may, không tiếng họ hàng cười nói. Mẹ Huyền đi qua sân rất chậm, tay nắm chặt mép áo. Huyền nhìn qua khe cửa, tim đập thình thịch, linh cảm có chuyện không lành mà không dám gọi mẹ hỏi.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 6 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Sáng hôm sau tin dữ về nhà, sách Lưu mở trang cũ trên bàn học, ghế trống | AMB: room tone nhà sáng, phố xa | FOLEY: guốc mẹ dừng ngưỡng cửa, sách giấy sột soạt]

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 4 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Mẹ dừng trước cửa phòng Huyền, tay giơ lên rồi hạ xuống, Huyền sau khe cửa nín thở | AMB: nhà yên lạ, đồng hồ quả lắc | FOLEY: guốc mẹ dừng, tay áo sột soạt]

- **T148.01 · NGƯỜI DẪN · [Chuyển cảnh] · nghỉ 0,55 s**
  > Mẹ dừng trước cửa phòng Huyền rất lâu.
- **T148.02 · NGƯỜI DẪN · [Nín thở] · nghỉ 0,55 s**
  > Huyền đứng sau cánh cửa cài then, không dám thở mạnh.
- **T148.03 · NGƯỜI DẪN · [Mẹ gọi] · nghỉ 0,65 s**
  > Rồi mẹ khẽ gọi, giọng như sợ chính mình nghe thấy.

- **T149 · MẸ HUYỀN · [Đau, muộn] · nghỉ 0,65 s**
  > Huyền... cậu Lưu... đi rồi.
[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 6 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Huyền sau cửa cài then trượt ngồi xuống sàn, tay bịt miệng, vai rung không thành tiếng, áo cưới gấm đỏ rượu treo gần đó, sách Lưu trên bàn học xa qua khe cửa | AMB: nhà yên, đồng hồ quả lắc xa, họ hàng xì xào rất nhỏ rồi tắt | FOLEY: lưng chạm cửa gỗ, vải áo sột soạt, hơi thở nghẹn | NHẠC: piano đơn một nốt trầm lặp chậm, dây đàn kéo dài rất nhỏ, không trống, không cao trào rẻ]

- **T150 · NGƯỜI DẪN · [Không khóc ngay] · nghỉ 0,65 s**
  > Mẹ nói xong, Huyền không khóc ngay.
- **T150.001 · NGƯỜI DẪN · [Đứng yên] · nghỉ 0,65 s**
  > Cô đứng yên, mắt nhìn vào khoảng trống trước mặt, như người vừa nghe một câu không thuộc về đời mình.
- **T150.002 · NGƯỜI DẪN · [Nhớ] · nghỉ 0,65 s**
  > Rồi cô chợt nhớ tiếng Lưu dặn đừng rối trí, nhớ bàn tay anh nắm tay cô đêm trăng, nhớ lời hứa còn hai tuần nữa.
- **T150.003 · NGƯỜI DẪN · [Gần] · nghỉ 0,65 s**
  > Những thứ ấy còn rất gần, gần đến mức cô không hiểu sao người vừa hứa lại không còn nữa.
- **T150.004 · NGƯỜI DẪN · [Ngồi thụp] · nghỉ 0,65 s**
  > Huyền ôm ngực, ngồi thụp xuống sau cánh cửa, cắn chặt môi để không bật thành tiếng.
- **T150.005 · NGƯỜI DẪN · [Đám tang] · nghỉ 0,85 s**
  > Ngoài sân, sính lễ vẫn đỏ. Trong phòng, một đám tang không ai dám gọi tên vừa bắt đầu.

- **T150.01 · NGƯỜI DẪN · [Muốn hỏi] · nghỉ 0,65 s**
  > Cô muốn hỏi mẹ anh ra đi thế nào, ở đâu, có ai bên cạnh không, có để lại lời gì cho cô không.
- **T150.011 · NGƯỜI DẪN · [Khép lại] · nghỉ 0,65 s**
  > Nhưng miệng mở ra rồi lại khép lại.
- **T150.012 · NGƯỜI DẪN · [Cô dâu] · nghỉ 0,65 s**
  > Trong căn nhà này, cô là cô dâu sắp cưới Kim, không phải người được khóc cho Lưu.
- **T150.013 · NGƯỜI DẪN · [Chia hai] · nghỉ 0,85 s**
  > Huyền chỉ biết ôm gối, nghe tiếng chuẩn bị cưới ngoài sân, cảm giác như đời mình bị chia làm hai: một nửa đang mặc áo cưới, một nửa vừa chôn người mình thương mà không được thắp một nén nhang.

- **T150.02 · NGƯỜI DẪN · [Kỷ niệm] · nghỉ 0,55 s**
  > Rồi kỷ niệm ùa về không theo thứ tự nào.
- **T150.021 · NGƯỜI DẪN · [Thư] · nghỉ 0,55 s**
  > Lá thư trong hộp lược. Lưu khóc nói oán Tạo hóa sinh ra có họ.
- **T150.022 · NGƯỜI DẪN · [Đêm trăng] · nghỉ 0,55 s**
  > Đêm trăng anh nắm tay cô, vụng về mà thật lòng.
- **T150.023 · NGƯỜI DẪN · [Đếm tiền] · nghỉ 0,65 s**
  > Buổi sáng hai người đếm tiền trong khăn tay, tính vé tàu vào Nam, cười vì chuyện ăn ít ăn nhiều.
- **T150.024 · NGƯỜI DẪN · [Tương lai] · nghỉ 0,65 s**
  > Mới hôm qua thôi, tương lai còn là một căn phòng nhỏ, một chỗ dạy học, một đời sống nghèo mà có nhau.
- **T150.025 · NGƯỜI DẪN · [Âm dương] · nghỉ 0,85 s**
  > Hôm nay, người ở lại bước lên xe hoa, người ra đi nằm dưới đất lạnh. Âm dương cách biệt, vậy mà tiếng anh dặn đừng rối trí vẫn còn vang bên tai cô.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 6 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Phòng khách thợ may trải gấm đỏ rượu, hoa cưới đầy bàn, Huyền ngồi giữa hoa, thước dây vòng eo | AMB: room tone phòng khách sáng, họ hàng xì xào xa, phố xa | FOLEY: kéo cắt vải đều, thước dây trượt, hoa cưới sột soạt]

- **T151 · NGƯỜI DẪN · [Phòng khách] · nghỉ 0,65 s**
  > Trong phòng khách, hoa cưới chất đầy bàn, mùi ngọt đến ngạt, thợ may trải gấm đỏ rượu đo áo cưới, kéo cắt đều đều như không ai vừa ra đi.
- **T151.01 · NGƯỜI DẪN · [Mắt sưng] · nghỉ 0,65 s**
  > Huyền mắt sưng không còn khóc, như ngồi giữa đám tang không ai thừa nhận.
- **T151.02 · NGƯỜI DẪN · [Đo áo] · nghỉ 0,85 s**
  > Người ta đo áo cho cô, không ai đo nỗi đau của cô. Lễ giáo chỉ cần cô ngoan, không cần cô sống.
- **T152 · CHA HUYỀN · [Không biết, thể thống] · nghỉ 0,65 s**
  > Sao mắt sưng thế kia? Sắp cưới rồi, đừng để nhà người ta nhìn vào lại cười cho. Chuẩn bị đi, đừng làm mất thể thống.
- **T152.01 · NGƯỜI DẪN · [Cha không biết] · nghỉ 0,55 s**
  > Cha không biết vì sao con gái khóc.
- **T152.02 · NGƯỜI DẪN · [Xấu mặt] · nghỉ 0,65 s**
  > Ông chỉ thấy mắt sưng làm xấu mặt nhà ông phán trước ngày cưới.
- **T152.03 · NGƯỜI DẪN · [Cúi đầu] · nghỉ 0,75 s**
  > Huyền cúi đầu, không giải thích. Giải thích cũng không ai tin một cô dâu sắp cưới lại đang để tang người khác trong lòng.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 5 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Thước dây siết vải gấm, Huyền giơ tay đo ôm sách trắng khớp, giày cao gót góc phòng cạnh khăn tiền, ô tô Kim bóp còi ngoài cổng | AMB: room tone phòng khách, phố ngoài cổng | FOLEY: thước dây, kéo dừng, còi ô tô gần]

- **T153 · NGƯỜI DẪN · [Ba hôm sau] · nghỉ 0,65 s**
  > Ba hôm sau, đám cưới cậu Kim vẫn đến đúng hẹn, đủ sính lễ, đủ thể thống, chỉ thiếu một điều: cô dâu có muốn lấy chồng không.
- **T153.01 · NGƯỜI DẪN · [Không khóc] · nghỉ 0,55 s**
  > Huyền không khóc nữa.
- **T153.02 · NGƯỜI DẪN · [Xe hoa] · nghỉ 0,75 s**
  > Cô bước lên xe hoa với một lời hứa đã chết, một lá thư không bao giờ đến, và một câu hỏi không ai trong nhà dám hỏi: nếu Lưu còn sống, hôm nay cô đã ở đâu?
- **T153.03 · NGƯỜI DẪN · [Im lặng] · nghỉ 1,20 s**
  > Im lặng của cô đáng sợ hơn tiếng khóc, vì trong im lặng ấy, có một điều gì đó vừa đổi khác. Chưa ai biết, kể cả Huyền.

---

## Cảnh 09 — Cô dâu để tang

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 6 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Xe hoa dừng trước nhà Kim, pháo nổ, khách cười nói, Huyền áo gấm đỏ rượu tóc đen dài xõa bước xuống, mặt đẹp mà mắt trống, Kim nắm cổ tay cô giữa khách | AMB: tiệc cưới, pháo xa, khách nâng ly, ô tô đỗ trước nhà | FOLEY: pháo nổ, ly rượu chạm nhau, ghế tiệc dịch | NHẠC DIEGETIC: nhạc cưới trong tiệc, duck dưới thoại]

- **T154 · NGƯỜI DẪN · [Chuyển cảnh] · nghỉ 0,65 s**
  > Ngày cưới, Huyền bước lên xe hoa. Ngoài mặt là cô dâu nhà ông phán gả cho cậu Kim tham tá. Trong lòng, cô vẫn để tang một người không ai trong tiệc cưới dám nhắc tên.
- **T155 · NGƯỜI DẪN · [Để tang] · nghỉ 0,65 s**
  > Cô không khóc nữa. Nước mắt đã khô sau cánh cửa cài then. Chỉ còn im lặng, và một điều gì đó đổi khác mà chưa ai biết.
- **T156 · KIM · [Nhắc cười] · nghỉ 0,45 s**
  > Em cười lên. Người ta đang nhìn vợ anh đấy.
- **T157 · HUYỀN · [Sắc, lạnh] · nghỉ 0,45 s**
  > Em cười rồi đấy. Anh xem có vừa ý khách không?
- **T158 · NGƯỜI DẪN · [Tiệc cưới] · nghỉ 0,65 s**
  > Đám cưới đủ pháo, trống chiêng, ô tô và khách khứa.
- **T158.01 · NGƯỜI DẪN · [Showroom] · nghỉ 0,65 s**
  > Chú rể đứng cạnh cô dâu như chủ showroom đứng cạnh sản phẩm đắt tiền, chờ thiên hạ khen mình chọn hàng khéo.
- **T158.02 · NGƯỜI DẪN · [Đẹp] · nghỉ 0,65 s**
  > Huyền áo gấm đỏ rượu ôm eo, tóc đen dài xõa xuống lưng, cổ trắng, mắt ướt mà nhìn thẳng không né ai. Cô đẹp kiểu mong manh khiến đàn ông muốn che chở, lại kiêu đến mức ai cũng muốn chinh phục. Cả phòng ngoái nhìn, còn cô chỉ cười nhẹ như biết rõ mình đang làm họ mất tập trung.
- **T158.03 · NGƯỜI DẪN · [Nhiệm vụ] · nghỉ 0,75 s**
  > Cô ngồi ở vị trí đẹp nhất tiệc cưới, nhiệm vụ duy nhất là không tự ý lên tiếng.
- **T159 · KHÁCH · [Khen] · nghỉ 0,65 s**
  > Đẹp đôi quá trời! Cô dâu xinh thế này, chú rể lại tham tá, có ô tô riêng nữa. Ông phán gả con vào chỗ tử tế rồi còn gì.
- **T160 · CHA HUYỀN · [Tử tế] · nghỉ 0,65 s**
  > Nhà tôi gả con là phải chọn chỗ tử tế. Cậu Kim có chức, có xe, có nhà, sau này con Huyền chỉ việc hưởng phúc.
- **T161 · NGƯỜI DẪN · [Tử tế] · nghỉ 0,65 s**
  > “Tử tế” gồm có chức, có xe, có nhà. Tính cách xét sau, bảo hành hết hạn khi cưới xong. Nói theo Gen Z bây giờ, hôn nhân này đúng kiểu dự án ma: brochure đẹp, pháp lý mơ hồ, chủ đầu tư là cha cô dâu.
- **T161.01 · NGƯỜI DẪN · [Hồ sơ] · nghỉ 0,75 s**
  > Cha Huyền duyệt hồ sơ của Kim như duyệt hồ sơ vay vốn: kiểm cả ô tô, kiểm cả răng vàng, chỉ quên phỏng vấn con gái mình một câu: con có muốn không?

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 6 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Đêm tân hôn, Huyền ngồi trước gương tháo trang sức, áo gấm đỏ rượu nới cổ, tóc xõa | AMB: room tone phòng ngủ nhà Kim, tiệc cưới xa dần ngoài phố, đồng hồ phòng khách vọng vào | FOLEY: trang sức đặt lên bàn từng món]

- **T171 · NGƯỜI DẪN · [Đêm tân hôn] · nghỉ 0,65 s**
  > Đêm tân hôn, tiệc cưới ngoài phố đã tan, phòng ngủ nhà Kim chỉ còn tiếng đồng hồ và mùi rượu sót lại. Huyền ngồi trước gương, tháo từng món trang sức đặt xuống bàn, áo gấm đỏ rượu vẫn nặng trên vai, tóc đen dài xõa xuống lưng.
- **T171.01 · NGƯỜI DẪN · [Gương] · nghỉ 0,75 s**
  > Mặt trong gương vẫn đẹp, mắt vẫn sưng nhẹ. Cô nhìn mình như nhìn một người vừa được bàn giao sang nhà khác, kèm sính lễ và áo gấm.
- **T172 · KIM · [Say, lịch sự] · nghỉ 0,55 s**
  > Em tháo trang sức đi, mệt cả ngày rồi. Anh ngồi đây thôi, không làm gì em đâu.
- **T173 · HUYỀN · [Ngạc nhiên] · nghỉ 0,45 s**
  > Anh nói thật à? Đêm tân hôn mà anh để em yên thế này sao?
- **T174 · KIM · [Cười gượng] · nghỉ 0,55 s**
  > Anh cũng muốn gần vợ lắm chứ. Nhưng bác sĩ dặn phải kiêng một thời gian.
- **T175 · HUYỀN · [Lo] · nghỉ 0,45 s**
  > Anh ốm à? Sao phải kiêng?
- **T176 · KIM · [Bệnh, tự hào] · nghỉ 0,65 s**
  > Anh đang chữa bệnh phong tình. Đàn ông bây giờ mắc bệnh ấy là chuyện thường, người ta còn năm lần bảy lượt. Anh mới lần đầu, thế là ngoan lắm rồi, mợ biết chưa?

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 5 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Huyền đứng sững trước gương; Kim nói rất tự hào như vừa khoe một đức tính | AMB: room tone, đồng hồ xa gõ một tiếng | FOLEY: ghế trang điểm dịch khẽ | LẶNG: giữ room tone sau câu của Kim]

- **T176.01 · NGƯỜI DẪN · [Châm biếm] · nghỉ 0,65 s**
  > Huyền đứng sững trước gương. Kim nói rất tự hào, như vừa khoe một đức tính.
- **T177 · NGƯỜI DẪN · [Plot twist] · nghỉ 0,65 s**
  > Plot twist đêm tân hôn là đây.
- **T177.01 · NGƯỜI DẪN · [Profile] · nghỉ 0,65 s**
  > Cha Huyền duyệt profile Kim rất kỹ: tham tá, ô tô riêng, nhà riêng, răng vàng sáng bàn tiệc. Ông chỉ quên mục sức khỏe chú rể.
- **T177.02 · NGƯỜI DẪN · [Xe sang] · nghỉ 0,55 s**
  > Xe sang giấy tờ đẹp, nội thất bóng loáng.
- **T177.03 · NGƯỜI DẪN · [Niêm phong] · nghỉ 0,55 s**
  > Nhưng máy niêm phong bảo trì, hãng dặn tạm không được lái.
- **T177.04 · NGƯỜI DẪN · [Ngoan] · nghỉ 0,55 s**
  > Kim còn tự hào mình ngoan vì bệnh phong tình mới lần đầu, chưa năm lần bảy lượt như thiên hạ.
- **T177.05 · NGƯỜI DẪN · [Cổ điển] · nghỉ 0,55 s**
  > Cổ điển, tôn trọng.
- **T177.06 · NGƯỜI DẪN · [Tự tin] · nghỉ 0,75 s**
  > Tôn trọng ở đây là tôn trọng sự tự tin của anh.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 5 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Kim bước lại sau lưng Huyền, đặt tay lên vai cô, cúi gần tai; Huyền cứng người trước gương | AMB: room tone phòng ngủ, tiếng thở Kim nặng mùi rượu | FOLEY: vải vét cọ áo gấm, ghế trang điểm kêu khẽ]

- **T179 · NGƯỜI DẪN · [Đêm đầu] · nghỉ 0,65 s**
  > Đêm đầu tiên, Huyền tưởng mình được tôn trọng.
- **T179.01 · NGƯỜI DẪN · [Đêm sau] · nghỉ 0,65 s**
  > Đêm sau, Kim ôm cô rất lâu, tay vuốt lưng, hơi thở nặng mùi rượu phả vào cổ.
- **T179.02 · NGƯỜI DẪN · [Khêu dậy] · nghỉ 0,65 s**
  > Cơ thể Huyền nóng lên, tim đập nhanh, cô vừa sợ vừa chờ một điều gì đó trọn vẹn.
- **T179.03 · NGƯỜI DẪN · [Quay lưng] · nghỉ 0,65 s**
  > Rồi Kim chợt nhớ bác sĩ dặn kiêng, buông cô ra, quay lưng đi ngáy.
- **T179.04 · NGƯỜI DẪN · [Bóng tối] · nghỉ 0,75 s**
  > Huyền nằm trong bóng tối, người còn run, lòng vừa ghê mùi rượu bệnh tật của chồng, vừa xấu hổ vì mình vẫn khao khát được ôm tiếp.
- **T179.05 · NGƯỜI DẪN · [Hỏi] · nghỉ 0,85 s**
  > Lễ giáo dạy cô xấu hổ vì khao khát. Nhưng nằm nghe chồng ngáy, cô tự hỏi: nếu khao khát là hư, vì sao kẻ khêu dậy nó rồi bỏ mặc lại được gọi là chồng tử tế?

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 6 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Kim áo ngủ lụa quay lưng ngáy đều; Huyền áo ngủ mỏng tóc rối nhẹ, son phai một nửa, tay nắm chặt mép bàn trang điểm | AMB: room tone phòng ngủ, tiếng ngáy Kim, xe kéo xa ngoài phố | FOLEY: nệm giường lún xuống, vải áo sột soạt | LẶNG: không nhạc]

- **T181.001 · NGƯỜI DẪN · [Chuyển cảnh] · nghỉ 0,65 s**
  > Sáng hôm sau, tiếng ly tiệc cưới còn leng keng dưới nhà, người hầu dọn bàn, còi ô tô Kim bóp ngoài cổng. Huyền áo dài ôm eo, tóc uốn sóng, đứng trước gương tập cười như tập một vai diễn.
- **T181.01 · NGƯỜI DẪN · [KPI] · nghỉ 0,65 s**
  > Kim giao việc rất rõ: tối nay tiếp khách quan trọng, em mặc đẹp, cười nhiều, người này gật đầu là mối làm ăn thành.
- **T181.02 · NGƯỜI DẪN · [Logo] · nghỉ 0,65 s**
  > Huyền mới lấy chồng đã phải học vai phu nhân: cười đúng lúc, đẹp đúng chỗ, tiếp khách chu đáo để chồng chốt mối.
- **T181.025 · NGƯỜI DẪN · [Chuyển] · nghỉ 0,65 s**
  > Từ hôm ấy, Kim bắt đầu đưa Huyền đi khắp nơi: tiệc tùng, chợ phiên, trường đua, phòng trà. Đi đâu anh cũng giới thiệu vợ mình trước, cười rất hãnh diện.
- **T181.03 · NGƯỜI DẪN · [Hook Tân] · nghỉ 1,20 s**
  > Kim đem vợ đẹp đi tiếp khách, tưởng là khôn. Anh ta không biết mình vừa đưa mồi tới trước mặt bạn.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 5 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Sáng nhà Kim, người hầu dọn ly tiệc cưới, Huyền áo dài ôm eo tóc uốn sóng chỉnh tóc, Kim vét xám chuẩn bị ra phố; còi ô tô ngoài cổng | AMB: nhà Kim buổi sáng, phố Hà Nội, người hầu đi lại | FOLEY: ly chạm nhau khi dọn, gương đặt xuống, còi ô tô xa | J/L-CUT: còi ô tô kéo sang trường đua cảnh 10]

---

## Cảnh 10 — Tiếp đãi mặn mà hơn nữa

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 6 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Trường đua cá ngựa Hà Nội nắng gắt, Kim vét xám cười toe, Huyền áo dài ôm eo tóc uốn sóng son đỏ, Tân vét trắng đứng cạnh ô tô bóng loáng | AMB: trường đua, đám đông reo hò, ngựa chạy xa, phố ngoài cổng | FOLEY: vé cá ngựa xé, ly rượu chạm nhau, động cơ ô tô nổ máy]

- **T181.04 · NGƯỜI DẪN · [Chuyển cảnh] · nghỉ 0,65 s**
  > Chiều chủ nhật, tiếng ngựa phi và đám đông reo hò ở trường đua cá ngựa át cả tiếng còi ô tô ngoài cổng. Kim vét xám cười toe, dắt Huyền áo dài ôm eo, tóc uốn sóng, son đỏ vào giới ăn chơi của mình. Anh ta dừng trước một người đàn ông vét trắng, đứng cạnh chiếc ô tô bóng loáng, dáng vẻ nhàn nhã như cả Hà Nội này chỉ là sân chơi của hắn.
- **T182 · KIM · nghỉ 0,65 s**
  > Huyền, đây là anh Tân, bạn học cũ của anh. Con ông tổng đốc, du học Pháp về, nhà ở Hà Nội hai mươi nóc cho thuê, chẳng phải làm việc cho Tây, chẳng bận vợ con. Người sung sướng nhất đời đấy.
- **T182.01 · NGƯỜI DẪN · [Giải thích] · nghỉ 0,65 s**
  > Tổng đốc thời ấy là quan đứng đầu một tỉnh lớn, quyền dân sự lẫn quân sự, con nhà ấy sinh ra đã ở chiếu trên. Nói nôm na bây giờ, Tân là thiếu gia chính hiệu, không cần đi làm cũng có nhà cho thuê nuôi cả đời ăn chơi.
- **T183 · TÂN · nghỉ 0,65 s**
  > Anh Kim khen quá lời. Tôi chỉ là người không có việc gì làm, nên phải tự tìm việc vui thôi. Chị nhà hôm nay đẹp hơn cả trường đua này.
- **T184 · HUYỀN · nghỉ 0,45 s**
  > Anh Tân nói thế, chồng em lại tưởng anh đang khen ngựa của anh ấy.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 5 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Kim vét xám cười lớn vỗ vai Tân vét trắng; Tân nhìn Huyền áo dài ôm eo lâu hơn phép lịch sự, mắt dừng ở eo và đôi môi son đỏ | AMB: đám đông trường đua reo khi ngựa về đích | FOLEY: vỗ tay, vé cá ngựa vẫy trong gió, ly rượu nâng lên]

- **T184.01 · NGƯỜI DẪN · [Ánh mắt] · nghỉ 0,65 s**
  > Kim cười lớn, vỗ vai bạn. Tân cũng cười, nhưng mắt hắn ở lại trên eo áo dài và đôi môi son đỏ của Huyền lâu hơn phép lịch sự cho phép. Huyền biết. Cô không né.

- **T185 · NGƯỜI DẪN · [Nghe kỹ] · nghỉ 0,65 s**
  > Kim giới thiệu Tân như khoe một chiếc ô tô đời mới: gia thế, học thức, tiền bạc, tự do đủ đường.
- **T185.01 · NGƯỜI DẪN · [Một mục] · nghỉ 0,65 s**
  > Huyền chỉ nghe kỹ một mục: Tân từng lấy vợ năm mười tám tuổi, đã bỏ vợ, sang Pháp rồi về, sống một mình hưởng lạc thú.
- **T185.02 · NGƯỜI DẪN · [Chưa đổi] · nghỉ 0,75 s**
  > Huyền cười, đáp lại rất đúng phép. Chỉ có điều, tối hôm ấy về nhà, cô nhớ ánh mắt Tân lâu hơn là nhớ tiếng ngựa về đích.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 6 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Ô tô Tân phóng nhanh phố Hà Nội, Huyền áo dài ôm eo ngồi sau nắm chặt tay vịn tóc bay, Kim vét xám cười khoái chí; rồi phòng khách nhà Kim Huyền pha chè sen đưa Tân | AMB: động cơ ô tô, còi xe, tàu điện leng keng chuyển room tone nhà Kim | FOLEY: bánh xe rít, vải áo dài bay, tách chè chạm đĩa]

- **T185.03 · NGƯỜI DẪN · [Tóm] · nghỉ 0,75 s**
  > Tân lái xe đưa hai vợ chồng về, phóng nhanh đến mức Huyền vừa sợ vừa bật cười. Kim mời bạn vào nhà, sai vợ pha chè tiếp khách cho ra dáng phu nhân. Huyền đưa tách chè, tay hơi run. Tân nhận lấy, mắt vẫn không rời cô.

- **T188.02 · NGƯỜI DẪN · [Chuyển đêm] · nghỉ 0,65 s**
  > Tối hôm ấy Tân về, nhà Kim lại yên như cũ. Chỉ có Huyền là không yên.
- **T189 · NGƯỜI DẪN · [Tưởng tượng] · nghỉ 0,65 s**
  > Đêm ấy Kim lại ôm vợ, thắp lửa rồi bỏ mặc ngọn lửa ấy cháy một mình, quay lưng ngáy. Huyền nằm trong vòng tay chồng, mà trong đầu lại là ánh mắt Tân ở trường đua, bàn tay Tân nhận tách chè.
- **T189.01 · NGƯỜI DẪN · [Xấu hổ] · nghỉ 0,65 s**
  > Cô giật mình xấu hổ. Chưa ai chạm vào ai, chưa một lời hẹn hò, vậy mà cô đã phản bội chồng trong tưởng tượng.
- **T189.02 · NGƯỜI DẪN · [Thừa nhận] · nghỉ 0,75 s**
  > Điều làm cô sợ hơn là cảm giác ấy không biến mất khi cô tự mắng mình. Nó ở lại, ấm và rõ, như lần đầu cô dám thừa nhận: mình muốn ngọn lửa trong người được một bàn tay khác giữ lấy, không thắp lên rồi bỏ mặc cháy một mình nữa.

[HÌNH/ÂM — KHÔNG ĐỌC: Phòng ngủ tối, Kim ngáy quay lưng, Huyền mở mắt nhìn trần nhà, tay nắm chặt mép chăn | AMB: room tone phòng ngủ, đồng hồ gõ mười hai tiếng xa, phố đêm | FOLEY: tiếng ngáy Kim, chăn kéo lên, chăn sột soạt | LẶNG: giữ room tone sau tiếng đồng hồ]

- **T191 · NGƯỜI DẪN · [Chủ nhật] · nghỉ 0,65 s**
  > Chủ nhật sau, Kim về quê từ sớm, để lại căn nhà trống và một lời hẹn quên báo. Ngoài cổng, còi ô tô Tân bóp một tiếng dài. Trong nhà, chỉ còn Huyền và tiếng tim mình đập nhanh hơn tiếng còi.
- **T191.01 · NGƯỜI DẪN · [Tủ gương] · nghỉ 0,65 s**
  > Hắn bước vào, bắt gặp Huyền trước tủ gương, áo cánh mỏng ôm sát người, tóc đen dài xõa xuống lưng trần, cổ trắng, eo thon, mắt còn ngái ngủ mà đã sắc như dao.
- **T191.02 · NGƯỜI DẪN · [Dềnh dàng] · nghỉ 0,75 s**
  > Huyền biết hắn đang nhìn. Cô không giật mình che chắn, chỉ chậm rãi khoác áo dài lên vai, dềnh dàng thêm vài giây như cố tình để ánh mắt ấy cháy lâu hơn. Trong gương, cô thấy mình vừa mong manh vừa nguy hiểm, và lần đầu hiểu chỉ một ánh mắt của mình cũng đủ làm lòng Tân dậy sóng.

[HÌNH/ÂM — KHÔNG ĐỌC: Phòng ngủ sáng chủ nhật, tủ gương mở, Huyền quay lưng phía cửa áo cánh mỏng tóc xõa, Tân đứng sững ở ngưỡng cửa mũ cầm trong tay | AMB: nhà Kim buổi sáng, chim ngoài sân, ô tô Tân nổ máy xa ngoài cổng | FOLEY: cửa tủ gương mở khẽ, vải áo dài rút khỏi móc, bước chân Tân dừng trên gạch hoa]

- **T191.03 · NGƯỜI DẪN · [Ngưỡng cửa] · nghỉ 0,65 s**
  > Tân vét trắng đứng sững ở ngưỡng cửa phòng ngủ, mũ cầm trong tay, nắng chủ nhật rọi qua rèm làm áo cánh mỏng của Huyền gần như trong suốt. Hắn nuốt khan, mắt không biết đặt vào đâu cho phải phép.
- **T192 · TÂN · nghỉ 0,35 s**
  > Bẩm... thế ra anh Kim không có nhà?
- **T193 · HUYỀN · nghỉ 0,45 s**
  > Vâng, nhà em có việc vội về quê, bảo em xin lỗi anh. Anh ngồi chơi xơi nước đã.
- **T194 · TÂN · nghỉ 0,45 s**
  > Thôi, chị cho phép... Tôi đi một mình vậy.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 5 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Tân vét trắng lùi ra cửa mắt vẫn không rời Huyền áo dài ôm eo khoác chậm lên vai, quay lại son đỏ mắt sáng | AMB: room tone, ô tô ngoài cổng | FOLEY: vải áo dài sột soạt, cửa phòng khép, động cơ ô tô xa dần]

- **T194.01 · NGƯỜI DẪN · [Lùi cửa] · nghỉ 0,65 s**
  > Tân lùi ra cửa, mắt vẫn không rời Huyền. Huyền khoác áo dài lên vai chậm, quay lại, son đỏ, mắt sáng như vừa thắng một ván cờ không ai biết.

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

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 5 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Huyền áo dài ôm eo cúi xuống chén cơm giấu nụ cười rất nhỏ, Kim vét xám vẫn ăn không thấy vợ | AMB: room tone phòng ăn, đồng hồ xa | FOLEY: đũa gắp rau, chén chạm đĩa, tiếng thở dài của Huyền rất khẽ]

- **T200.01 · NGƯỜI DẪN · [Giấu cười] · nghỉ 0,65 s**
  > Huyền cúi xuống chén cơm, giấu một nụ cười rất nhỏ. Kim vẫn ăn, không thấy vợ vừa được chính chồng cấp phép tự do.

- **T201 · NGƯỜI DẪN · [Âu hóa] · nghỉ 0,55 s**
  > Kim mắng vợ rất Âu hóa: chồng vắng nhà, vợ phải tiếp bạn chồng mặn mà hơn.
- **T201.01 · NGƯỜI DẪN · [Văn minh] · nghỉ 0,55 s**
  > Không nghi ngờ. Không cổ hủ. Không làm mất mặt chồng.
- **T201.02 · NGƯỜI DẪN · [Sướng thầm] · nghỉ 0,65 s**
  > Huyền nghe mà sướng thầm. Từ lần sau, Tân đến, cô tự do đủ đường mà chồng không nghi.
- **T201.03 · NGƯỜI DẪN · [Mở cửa] · nghỉ 0,75 s**
  > Hóa ra lễ giáo không khóa cửa ngoại tình. Nó chỉ đòi cánh cửa phải mang nhãn văn minh.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 8 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Montage nhiều buổi chiều phòng khách nhà Kim, Tân vét trắng đến ăn cơm mời tiệc, Huyền áo dài ôm eo tiếp thân mật, Kim vét xám cười hài lòng hôn kêu lên má vợ | AMB: phòng khách tiếp khách, ly rượu, nhạc khiêu vũ xa, phố ngoài cổng | FOLEY: tách chè, ly rượu nâng lên, ghế kéo, tiếng cười khách, ly chạm nhau]

- **T201.05 · NGƯỜI DẪN · [Chuyển] · nghỉ 0,65 s**
  > Từ hôm ấy, Tân đến nhà Kim thường hơn cả họ hàng ngày giỗ. Huyền tiếp mặn mà hơn: rót rượu, gắp thức ăn, cười đúng lúc, ngồi gần vừa đủ để Kim thấy văn minh, Tân thấy dậy sóng. Kim hài lòng lắm, tưởng vợ mình vừa tốt nghiệp khóa phu nhân tân thời.
- **T202 · KIM · nghỉ 0,45 s**
  > Tốt lắm, thế mới phải. Tu es devenue très femme du monde. Vợ anh giờ ra dáng phu nhân tân thời rồi.
- **T203 · TÂN · nghỉ 0,75 s**
  > Chị Kim xét đoán tôi nhầm cả. Tôi không kén chọn quá đáng. Nếu mãi đến giờ tôi chưa lấy vợ nữa, là vì tôi có quan niệm ái tình khác hẳn thiên hạ. Tôi cho mục đích của ái tình không phải là hôn sự. Bao nhiêu người say mê nhau, cưới nhau rồi lại chán nhau. Hôn nhân làm hại ái tình. Thà không lấy nhau để cứ mãi khổ vì nhau, nghĩa là yêu nhau.
- **T204 · HUYỀN · nghỉ 0,45 s**
  > Anh nghĩ thế thì còn người đàn bà nào dám yêu anh nữa?
- **T205 · TÂN · nghỉ 0,75 s**
  > Ấy là mối khổ tâm của tôi. Tôi có tiền, có gia thế, có học thức, mà không bao giờ vui. Cái gì tôi cũng có, chỉ chút lòng yêu là không có. Người mình muốn yêu thì không được yêu mình. Yêu nhau thì phải hiểu nhau, mà hiểu nhau không dễ như thiên hạ tưởng.

[HÌNH/ÂM — KHÔNG ĐỌC: Tân bắt tay Huyền cáo lui, giữ tay cô lâu hơn phép lịch sự, Huyền không rút lại mắt nhìn xuống mũi giày | AMB: room tone phòng khách, ô tô Tân ngoài cổng nổ máy | FOLEY: vải áo lụa sột soạt, cửa mở, động cơ xe ran lên]

- **T206 · NGƯỜI DẪN · [Còi xe] · nghỉ 0,55 s**
  > Mỗi lần Tân đến hay ra đi, động cơ ô tô nổ ran ngoài cổng như tim Huyền hồi hộp trong ngực.
- **T206.01 · NGƯỜI DẪN · [Sung sướng] · nghỉ 0,55 s**
  > Kim sung sướng vì vợ biết tiếp bạn thân mật, đáng mặt phụ nữ tân thời.
- **T206.02 · NGƯỜI DẪN · [Ngụy trang] · nghỉ 0,65 s**
  > Anh ta không thấy ngụy trang đã rành rành: Tân ăn cơm luôn, mời tiệc luôn, vắng nhau thì nhớ nhau, chỉ chưa ai ngỏ rõ.
- **T206.03 · NGƯỜI DẪN · [Chồng hoàn toàn] · nghỉ 0,65 s**
  > Người chồng hoàn toàn trong mắt Huyền lúc ấy phải vô tâm, hết sức tin vợ, mù cả hai mắt, điếc cả hai tai.
- **T206.04 · NGƯỜI DẪN · [Mỹ thuật] · nghỉ 0,75 s**
  > Kim có đủ, lại kín đáo rất mỹ thuật.

[HÌNH/ÂM — KHÔNG ĐỌC: Phòng khách nhà Kim một buổi chiều, Tân đứng cạnh ghế, Kim rót rượu, Huyền áo dài ôm eo ngồi nghe, ô tô Tân đỗ ngoài cổng | AMB: room tone nhà Kim, phố ngoài cổng, người hầu đi lại xa | FOLEY: ly rượu chạm nhau, ghế dịch trên gạch hoa, chìa khóa ô tô xoay trong tay Tân]

- **T206.05 · NGƯỜI DẪN · [Chuyển] · nghỉ 0,65 s**
  > Một buổi chiều, Tân đến nhà Kim, không ăn cơm, không mời tiệc, chỉ ngồi xoay chìa khóa ô tô trong tay, cười như người vừa nghĩ ra một kế hoạch rất đứng đắn.
- **T207 · TÂN · nghỉ 0,75 s**
  > Anh Kim này, bà Hội là vợ một người bạn quá cố của tôi, góa chồng mấy năm nay, muốn tôi dùng xe đưa đi thăm động Tam Thanh. Tôi mời chị nhà đi cùng, hai người đàn bà có bạn đường cho vui, tôi cũng khỏi mang tiếng thị phi.
- **T208 · HUYỀN · nghỉ 0,45 s**
  > Đi xa thế, lại không có anh Kim, em thấy bất tiện lắm.
- **T209 · KIM · nghỉ 0,75 s**
  > Bất tiện cái gì? Ba người đi với nhau, có bà Hội làm chứng, ai nói được gì? Mợ đừng hủ bại nữa. Sống đời mới, Âu hóa, mà cứ nghi ngờ như người cổ thì còn gì là lịch sự. Tôi giao vợ tôi cho anh Tân, anh nhớ lái cẩn thận, đường Lạng Sơn rừng núi, đừng phóng bạt mạng.
- **T210 · TÂN · nghỉ 0,65 s**
  > Anh yên tâm. Sáng mai bảy giờ tôi đánh xe đến, chị nhà sửa soạn sẵn, mời bà Hội uống chén nước rồi đi ngay. Chiều tối mai đã về Hà Nội rồi.
- **T211 · NGƯỜI DẪN · [Phải phép] · nghỉ 0,55 s**
  > Huyền cãi chồng một câu cho phải phép, trong bụng sướng mê tơi.
- **T211.01 · NGƯỜI DẪN · [Văn minh] · nghỉ 0,55 s**
  > Kim tưởng mình văn minh: tin vợ, tin bạn, không ghen cổ hủ.
- **T211.02 · NGƯỜI DẪN · [Hook] · nghỉ 0,75 s**
  > Anh ta không biết sáng mai, chiếc ô tô mình vừa giao vợ cho bạn lái sẽ đưa Huyền lên đồi cỏ Tam Thanh, nơi bà Hội ngủ gật dưới gốc cây, còn Tân thì thức rất tỉnh.

[HÌNH/ÂM — KHÔNG ĐỌC: Huyền nhìn Kim rồi nhìn Tân, Kim cười tự hào, ô tô ngoài cổng nổ máy J-cut sang đường Lạng Sơn | AMB: room tone nhà Kim chuyển sang động cơ ô tô và gió đường rừng | FOLEY: ly rượu đặt xuống, then cổng mở, bánh xe lăn trên đường]

---

## Cảnh 11 — Picnic đồi cỏ và chiếc xe bên cánh đồng

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 8 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Ô tô Tân trên đường Lạng Sơn, bà Hội áo dài nâu ngủ gật cạnh Huyền áo dài lụa xanh ngọc ôm eo tóc uốn sóng son đỏ, Tân vét trắng lái xe; picnic đồi cỏ Tam Thanh khăn trải cỏ, đồ hộp, chai rượu đỏ, bà Hội nằm nghiêng ngủ dưới gốc cây | AMB: gió đồi cỏ, chim xa, động cơ ô tô nguội dần, suối xa | FOLEY: ly rượu chạm nhau, vải khăn picnic lay trong gió, giày cao gót bước trên cỏ mềm]

- **T212 · NGƯỜI DẪN · [Đường Lạng Sơn] · nghỉ 0,65 s**
  > Sáng hôm sau, ô tô Tân rời Hà Nội, đường Lạng Sơn mở ra rừng núi xanh ngắt, gió thổi tung tóc Huyền áo dài lụa xanh ngọc. Bà Hội áo dài nâu ngồi cạnh ngủ gật, đầu gật theo nhịp xe như một tấm bình phong biết ngáy.
- **T212.01 · NGƯỜI DẪN · [Đồi cỏ] · nghỉ 0,65 s**
  > Tới đồi cỏ Tam Thanh, khăn picnic trải ra, đồ hộp và rượu đỏ bày lên, bà Hội mệt nằm ngủ dưới gốc cây. Nói thật, bình phong này làm việc rất có tâm: có mặt để Kim yên tâm, rồi ngủ để hai người kia được riêng.
- **T213 · NGƯỜI DẪN · [Đi xa] · nghỉ 0,65 s**
  > Bà Hội ngủ say dưới gốc cây. Huyền và Tân lặng lẽ đi xa khỏi khăn picnic, tới một hòn đá nhìn xuống thung lũng.
- **T213.001 · NGƯỜI DẪN · [Gió núi] · nghỉ 0,65 s**
  > Gió núi làm tà áo dài xanh ngọc ôm sát eo Huyền, tóc đen dài bay qua vai, son đỏ nổi bật giữa nắng. Cô đứng cạnh Tân, gần đến mức nghe rõ hơi thở của hắn.
- **T213.002 · NGƯỜI DẪN · [Không quay lại] · nghỉ 0,65 s**
  > Lòng Huyền dậy sóng, mặt nóng lên, tay lạnh đi. Cô biết chỉ cần quay lại chỗ bà Hội là mọi chuyện còn dừng được. Cô không quay lại.
- **T213.003 · NGƯỜI DẪN · [Tân] · nghỉ 0,65 s**
  > Tân cũng không còn cười đùa như ở trường đua. Hắn nhìn Huyền lâu, bàn tay đưa ra chậm, chạm nhẹ vào tay cô như hỏi một câu không dám nói thành lời.
- **T213.01 · NGƯỜI DẪN · [Nụ hôn] · nghỉ 0,75 s**
  > Huyền không rút tay lại. Tân kéo cô lại gần, hôn rất lâu, tay cô bấu nhẹ vào ve áo vét trắng của hắn.
- **T213.02 · NGƯỜI DẪN · [Lời bình] · nghỉ 0,75 s**
  > Đó không còn là nụ hôn xã giao của vợ bạn. Đó là chữ ký đầu tiên của một cuộc ngoại tình, ký bằng môi son đỏ.

[HÌNH/ÂM — KHÔNG ĐỌC: Bóng hai người trên hòn đá, bà Hội vẫn ngủ xa dưới gốc cây, ô tô đỗ bên đường thuộc địa | AMB: gió rừng, suối xa, chim gọi nhau | FOLEY: vải áo cọ nhau, hơi thở gần, cỏ mềm dưới giày]

- **T214 · HUYỀN · nghỉ 0,35 s**
  > Anh Tân, mình đang làm gì thế này?
- **T215 · TÂN · nghỉ 0,65 s**
  > Làm điều Kim không biết làm với em. Nhìn em như một người đàn bà, và muốn em như một người đàn bà.

- **T215.01 · NGƯỜI DẪN · [Đóng chuyến đi] · nghỉ 0,65 s**
  > Tiếng bà Hội ho khẽ dưới gốc cây làm hai người giật mình tách ra. Huyền vuốt lại tà áo dài xanh ngọc, son đỏ đã lem một góc, Tân chỉnh lại ve áo vét trắng, cả hai quay về khăn picnic như chưa có gì xảy ra.
- **T215.02 · NGƯỜI DẪN · [Payoff] · nghỉ 0,75 s**
  > Chiều ấy ô tô về Hà Nội, bà Hội vẫn ngủ, Tân lái xe im lặng, Huyền nhìn ra cửa kính. Chuyến đi kết thúc đúng lịch trình. Chỉ có một thứ không về đúng chỗ cũ nữa: lòng Huyền.
[HÌNH/ÂM — KHÔNG ĐỌC: Montage nhiều đêm ô tô đỗ bên vệ đường thuộc địa cách Hà Nội năm cây số, cánh đồng mênh mông, cây gạo đứng lặng dưới trăng, trong xe đèn nhỏ xanh mờ, cửa kính phủ hơi nước, bóng hai người gần lại sau kính mờ, không tả trực diện | AMB: cánh đồng đêm, dế kêu, gió qua lúa, ô tô xa rất thưa | FOLEY: cửa xe khép khẽ, da ghế cọ nhau, vải lụa sột soạt, hơi thở gần | LẶNG: giữ tiếng dế và gió đồng sau lời dẫn]

- **T216 · NGƯỜI DẪN · [Căn phòng] · nghỉ 0,55 s**
  > Sau chuyến Lạng Sơn, ô tô của Tân thành căn phòng kín đáo nhất Hà Nội.
- **T216.001 · NGƯỜI DẪN · [Cánh đồng] · nghỉ 0,65 s**
  > Nhiều đêm hắn lái ra đường thuộc địa cách thành phố năm cây số, đỗ bên vệ đường vắng giữa cánh đồng mênh mông, cây gạo đứng lặng dưới trăng.
- **T216.002 · NGƯỜI DẪN · [Đèn xanh] · nghỉ 0,65 s**
  > Hắn tắt máy, mở đèn nhỏ xanh mờ. Ánh đèn lướt trên cổ Huyền, bờ vai vừa lộ khi tóc đen dài trượt xuống một bên, đường cong dưới áo dài mỏng đã nới cổ.
- **T216.003 · NGƯỜI DẪN · [Trong xe] · nghỉ 0,65 s**
  > Tân kéo cô lại gần, son cô lem lên cổ áo vét trắng, vòng tay cô qua cổ hắn, hơi thở quyện mùi da ghế, rượu đỏ và cỏ đêm ngoài kính mờ hơi nước.
- **T216.004 · NGƯỜI DẪN · [Đến cùng] · nghỉ 0,75 s**
  > Chuyện trong xe không còn dừng ở nụ hôn. Huyền biết mình phản bội chồng, cũng biết lần đầu sau Lưu có người đàn ông muốn cô đến cùng, không thắp lửa rồi quay lưng bỏ mặc như Kim.
- **T216.01 · NGƯỜI DẪN · [Công bằng] · nghỉ 0,55 s**
  > Nói cho công bằng, Huyền sai.
- **T216.02 · NGƯỜI DẪN · [Ngoại tình] · nghỉ 0,55 s**
  > Ngoại tình là ngoại tình, không có cách gọi nào làm nó thành đúng.
- **T216.03 · NGƯỜI DẪN · [Từng trải] · nghỉ 0,65 s**
  > Nhưng đàn ông từng trải sẽ hiểu một điều: khi một người vợ bị chồng đem khoe, thắp lửa rồi bỏ mặc, lại bị chính chồng đẩy tới ngồi cạnh một người đàn ông biết nhìn cô ấy như đàn bà, thì trái tim cô ấy dậy sóng không phải chuyện lạ.
- **T216.04 · NGƯỜI DẪN · [Mưa] · nghỉ 0,75 s**
  > Kim bảo vợ cười với Tân, mà lại mong cô không có cảm xúc. Đó là bảo một người đứng dưới mưa mà không được ướt.
- **T217 · TÂN · [Hứa] · nghỉ 0,65 s**
  > Anh sắp sang Pháp. Em chờ anh, anh sẽ viết thư, rồi mình đi cùng nhau.
- **T218 · HUYỀN · [Thử] · nghỉ 0,55 s**
  > Anh hứa thật không? Hay anh chỉ hứa trong chiếc xe này, khi trời tối và không ai nhìn thấy?
- **T219 · TÂN · [Thư] · nghỉ 0,65 s**
  > Anh sẽ viết thư cho em. Ghi rõ ngày, rõ nơi, rõ giờ. Thế đã đủ thật chưa?

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 5 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Trong xe đèn xanh mờ, Huyền áo dài mỏng tóc rối son lem, Tân vét trắng nắm tay cô, kính mờ hơi nước | AMB: cánh đồng đêm, dế kêu, gió qua cây gạo | FOLEY: khóa cửa xe bấm lại, động cơ nổ máy]

- **T220 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Xe quay về Hà Nội, Huyền ngồi im, tóc rối, son phai một nửa, tay nắm chặt mép áo. Người thì thỏa mãn mệt rã, lòng thì rối như tơ. Cô tự nhủ đó là tình yêu, dù sâu trong lòng cô biết Tân chưa từng hỏi cô buồn chuyện gì như Lưu. Hắn chỉ ôm cô thật chặt, làm cô tạm quên đời mình đang rối thế nào. Mà với người đàn bà bị chồng thắp lửa rồi bỏ mặc mỗi đêm, tạm quên một lúc cũng đủ giống được yêu.

[HÌNH/ÂM — KHÔNG ĐỌC: Ô tô đỗ trước cổng nhà Kim, Kim đứng ở cửa cười nhìn đồng hồ, Huyền bước xuống chỉnh tà áo, Tân ngồi sau tay lái gật đầu chào | AMB: phố Hà Nội về đêm, cổng nhà Kim, người hầu đi lại xa | FOLEY: cửa xe đóng, giày cao gót chạm gạch, then cổng mở]

- **T221 · KIM · nghỉ 0,45 s**
  > Về rồi à? Anh Tân lái nhanh thật, mới đó đã tới nhà.
- **T222 · NGƯỜI DẪN · nghỉ 1,40 s**
  > Kim không biết chiếc xe ấy vừa đưa vợ mình đi đâu. Anh ta chỉ biết ít lâu sau, tin đồn bắt đầu len vào nhà: người ta nhắc tên Huyền rồi cười. Kim chưa có bằng chứng, nhưng bắt đầu nghi. Anh ta dặn người hầu một câu: thư lạ gửi cho bà, phải trình ông trước.

[HÌNH/ÂM — KHÔNG ĐỌC: Cổng nhà Kim đóng, ô tô Tân xa dần, Huyền vào nhà tay chạm mép áo; cắt sang buổi sáng người hầu cầm thư | AMB: phố đêm chuyển J-cut sang room tone nhà Kim buổi sáng | FOLEY: then cổng cài, giày cao gót xa dần, phong thư sột soạt]

---

## Cảnh 12 — Lá thư trình lên buổi sáng

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 6 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Phòng khách nhà Kim buổi sáng, người hầu trình phong thư lên bàn trước Kim vét xám, Huyền áo dài ôm eo bước vào thấy thư mở | AMB: room tone nhà Kim buổi sáng, phố ngoài cổng | FOLEY: phong thư đặt lên bàn, tách trà chạm đĩa, giày cao gót dừng trên gạch hoa]

- **T222.01 · NGƯỜI DẪN · [Chuyển cảnh] · nghỉ 0,65 s**
  > Một buổi sáng, người hầu trình lên một lá thư gửi cho bà. Kim mở ra đọc trước khi Huyền kịp chạm vào phong bì.
- **T223 · NGƯỜI DẪN · [Thư Tân] · nghỉ 0,65 s**
  > Thư của Tân hẹn ngày, hẹn nơi, hẹn giờ bỏ trốn sang Pháp, dặn Huyền đừng để Kim biết.
- **T224 · NGƯỜI DẪN · [Đối mặt] · nghỉ 0,65 s**
  > Huyền bước vào phòng khách, thấy lá thư mở trên bàn và mặt chồng đã đổi màu. Cô không chối.

- **T228 · KIM · [Giận] · nghỉ 0,45 s**
  > Mợ nói đi. Thư này là sao?
- **T229 · HUYỀN · [Không chối] · nghỉ 0,55 s**
  > Anh đọc rồi còn hỏi em làm gì. Em có hẹn với anh Tân.
- **T229.01 · KIM · [Sững] · nghỉ 0,45 s**
  > Mợ dám nhận à?
- **T230 · HUYỀN · [Thật] · nghỉ 0,65 s**
  > Em dám làm thì dám nhận. Anh bảo em tiếp anh ấy cho mặn mà, em tiếp. Rồi em thương anh ấy lúc nào không hay.

- **T230.01 · NGƯỜI DẪN · [Trào phúng] · nghỉ 0,65 s**
  > Kim bảo tiếp mặn mà, vợ tiếp mặn thật. Giờ mặn quá, anh ta lại kêu cay. Đúng là giao việc không ghi rõ giới hạn, nhân viên làm vượt KPI.
[HÌNH/ÂM — KHÔNG ĐỌC: Kim đứng dậy, lá thư trên bàn, Huyền đứng đối diện không cúi đầu | AMB: room tone phòng khách, phố ngoài cổng xa | FOLEY: ghế đẩy ra sau, giấy thư đặt xuống bàn]

- **T231 · KIM · nghỉ 0,75 s**
  > Mợ tưởng tôi chỉ giận vì mất mặt à? Tôi khoe vợ khắp Hà Nội, nịnh Tân như thần tài vì mối làm ăn trong tay hắn. Giờ hắn hẹn vợ tôi ra ga, cả phố cười vào mặt tôi, mối làm ăn cũng tan. Tôi chịu được vợ không thương tôi. Tôi không chịu được bị vợ và bạn làm ăn cùng lừa một lúc.
- **T232 · HUYỀN · nghỉ 0,45 s**
  > Anh đau vì mất em, hay vì mất món hàng đẹp nhất và mối làm ăn lớn nhất trong cùng một buổi sáng?
- **T233 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Ba người, ba cái sai. Kim đem vợ làm mồi câu. Huyền biết sai vẫn đi tiếp. Tân thì không có mặt, chỉ có lá thư của hắn nằm trên bàn. Hai vợ chồng nhìn nhau, ai cũng thấy mình là nạn nhân.

[HÌNH/ÂM — KHÔNG ĐỌC: Kim chỉ tay về phía cầu thang xuống bếp, người hầu đứng lặng ngoài cửa | AMB: room tone nhà Kim, bếp xa dưới nhà | FOLEY: chìa khóa phòng lầu đặt lên bàn, ghế dịch]

- **T234 · KIM · nghỉ 0,65 s**
  > Từ hôm nay mợ xuống bếp ở. Áo gấm, trang sức, phòng lầu, tôi thu lại hết. Tôi chưa đuổi mợ đi vì không muốn thiên hạ cười thêm. Nhưng nhà này không còn bà tham tá nữa.


- **T234.01 · NGƯỜI DẪN · [Con sen] · nghỉ 0,65 s**
  > Từ bà tham tá, Huyền thành con sen trong chính nhà mình. Kim không đuổi, chỉ giáng chức.
[HÌNH/ÂM — KHÔNG ĐỌC: Phòng lầu, áo gấm và trang sức để riêng một bên, Huyền mở đáy rương lấy áo trắng, đôi vòng và kiềng hồi môn, giày cao gót mòn gót, khăn tay tiền, sách của Lưu, nhật ký; Kim đứng ở cửa | AMB: room tone phòng lầu, phố ngoài cửa sổ xa | FOLEY: nắp rương mở, vải áo trắng sột soạt, vòng hồi môn chạm nhau, sách đặt vào rương]

- **T236 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Trên phòng lầu, Huyền để áo gấm và trang sức cưới riêng một bên. Cô chỉ lấy những thứ dưới đáy rương: đôi vòng và cái kiềng hồi môn, cuốn nhật ký. Kim nhìn chiếc rương rồi nói rương phải ở lại, xuống bếp thì tay không mà xuống.
- **T237 · HUYỀN · nghỉ 0,75 s**
  > Đôi vòng cái kiềng hồi môn của cha mẹ cho em, nhật ký của em. Anh mua đám cưới, áo gấm, tiếng cười trước khách. Mấy thứ đáy rương này anh chưa từng mua.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 6 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Huyền áo dài ôm eo khóa rương, tự kéo rương qua mặt Kim vét xám xuống cầu thang bếp | AMB: room tone nhà Kim, bếp dưới nhà, phố xa | FOLEY: khóa rương bấm, bánh rương lăn trên gạch, cầu thang gỗ kêu]

- **T238 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Huyền khóa rương, tự kéo qua mặt Kim, xuống bếp, không nhờ người hầu, không khóc. Trên lầu, Kim cầm lá thư. Dưới bếp, Huyền ngồi cạnh chiếc rương chứa hồi môn và nhật ký.
- **T241 · NGƯỜI DẪN · nghỉ 1,60 s**
  > Thư đã bị đọc, Huyền đã bị giáng xuống bếp, Kim giữ lá thư như giữ bằng chứng. Chỉ còn một người chưa lên tiếng: Tân, người viết thư hẹn bỏ trốn. Hắn sẽ đến đón cô, hay để cô tự chịu trận dưới bếp nhà chồng?

[HÌNH/ÂM — KHÔNG ĐỌC: Xó bếp tối, Huyền ngồi cạnh rương khóa, trên lầu tiếng Kim đi lại xa; cắt sang buổi sáng hôm sau | AMB: room tone bếp đêm chuyển J-cut sang ga tàu buổi sớm, còi xa, hành khách | FOLEY: khóa rương chạm tay, bánh rương lăn xa dần]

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

[HÌNH/ÂM — KHÔNG ĐỌC: Chiều Hà Nội, Huyền đội khăn, áo dài sờn, đi mua thuốc qua phố quen; một người bạn cũ áo dài tân thời nhìn thấy cô, sững lại rồi quay đi | AMB: phố Hà Nội chiều, tàu điện leng keng, hàng rong rao | FOLEY: gói thuốc giấy sột soạt, giày cao gót mòn gót bước chậm, guốc bạn cũ bước vội qua]

- **T302 · BẠN GÁI CŨ · nghỉ 0,85 s**
  > Huyền? Không... chắc tôi nhầm người.
- **T303 · HUYỀN · nghỉ 2,50 s**
  > Vâng. Chị nhầm.

[HÌNH/ÂM — KHÔNG ĐỌC: Bạn cũ bước đi rất nhanh, không ngoái lại; Huyền đứng giữa phố cầm gói thuốc, tóc đen dài xõa, mặt đẹp mà mệt, người qua đường không ai dừng lại | AMB: phố Hà Nội chiều, xe kéo, tiếng rao xa dần | FOLEY: gói thuốc nắm chặt trong tay, bước chân Huyền chậm lại, gió thổi tà áo sờn]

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
| --- | --- | --- | --- | --- | --- |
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