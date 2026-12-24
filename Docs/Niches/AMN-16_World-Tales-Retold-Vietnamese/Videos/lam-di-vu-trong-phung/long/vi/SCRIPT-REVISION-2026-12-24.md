# Làm Đĩ — Script Revision 2026-12-24 (cảnh 01–22, toàn phim)

## QUY ƯỚC VOICE / DIRECTION — BẮT BUỘC KHI GEN

- **VOICE duy nhất được gen:** dòng có mã `Txxx · NGƯỜI NÓI · nghỉ 0,45 s` và ngay sau đó là block trích dẫn bắt đầu bằng dấu trích dẫn. Parser voice chỉ được trích đúng các block trích dẫn nằm dưới dòng mã Txxx; phần mã T, tên người nói và ghi nghỉ giây nằm ngoài block trích dẫn, tuyệt đối không đọc thành tiếng.
- **KHÔNG ĐỌC:** mọi block ngoặc vuông đều bắt đầu đúng `[HÌNH/ÂM — KHÔNG ĐỌC:` và tuyệt đối không đưa vào voice list, không gen voice, không đọc thành tiếng.
- Mọi âm thanh chỉ nằm trong block không đọc. Không dùng block trích dẫn cho âm thanh.
- Cảm xúc, tâm lý, gợi tình, tình tiết quan trọng khán giả cần nghe phải nằm trong VOICE của NGƯỜI DẪN hoặc thoại nhân vật. Ngoặc vuông chỉ chứa camera/hành động ngắn, ambience, Foley, nhạc có nguồn, khoảng lặng và chuyển cảnh.
- Ambience là bed theo địa điểm chạy qua cut, không chỉ establishing 2–4 giây. Nguồn âm nhìn thấy phải nghe thấy. Vùng lặng vẫn còn room tone rất nhẹ, trừ trang giấy trắng/màn đen ngắn. Âm thanh duck dưới thoại; gain sản xuất theo LUFS đo thật.
- **Phạm vi sync:** cảnh 01–22 đã sync và renumber liên tục T001–T348, gồm khung cuối, epilogue và credits. T347 câu hỏi khán giả dùng bản dài owner chốt ngày 2026-12-24. Đây là file làm việc, chưa sửa script repo canonical, chưa gen voice/hình, chưa push, chưa merge.
- **Voice baseline:** hash thoại T001–T348 đã đóng ở `voice-manifest/voice-manifest-baseline.json` và `.csv` cùng thư mục; sửa thoại sau baseline phải chạy `voice-manifest/diff_voice_manifest.py` để biết T nào cần gen lại. Đổi pause/block hình-âm không tự nó bắt gen lại voice.
- **TRẠNG THÁI KHÓA:** Owner khóa kịch bản bản này ngày 2026-12-24 23:46 Asia/Saigon. Baseline khóa: 22 cảnh, T001–T348, 12.636 từ VOICE, nghỉ 237,85 giây, runtime ước tính 88:12 ở 150 từ/phút, voice manifest diff `unchanged=348, needs_regen=0`. Từ mốc khóa, không sửa âm thầm; mọi thay đổi thoại phải được owner duyệt, chạy manifest diff và ghi rõ T đổi/cần gen lại. Khóa bản làm việc không đồng nghĩa canonical repo/push/merge; chỉ merge khi owner trực tiếp bảo merge.
- **Chiến lược phát hành/kiếm tiền owner chốt 2026-12-24:** giữ nguyên nghệ thuật và gợi tình tinh tế trong script, chấp nhận video có thể bị giới hạn quảng cáo. Kênh mới ưu tiên khán giả, giờ xem, subscriber, niềm tin và định vị Nathan Không Ngây Thơ hơn quảng cáo của riêng video flagship này. Vẫn phải tránh age restriction/strike/kéo sai khán giả bằng đóng gói reach-safe: title văn học/nhân vật lên trước, thumbnail nhật ký/sổ nợ/nhẫn rộng/cánh cửa thay vì cơ thể sexualized, 30 giây đầu sạch, hình cảnh nóng bằng bóng/gương/tay/vật chứng không zoom ngực/eo/hông hay áo sheer focal, voice không rên/thở gợi dục, description nêu ngữ cảnh văn học Vũ Trọng Phụng 1936, khai self-certification trung thực và request human review nếu bị giới hạn.
- **Ghi nghỉ giây:** thoại thường qua lại nhanh 0,35–0,45 s; thoại đau/chậm và người dẫn chuyển ý 0,65–0,85 s; hook cuối cảnh 1,2–1,6 s; khoảng lặng đau đặc biệt 2,0–3,0 s dùng tiết chế. Ghi nghỉ là nhịp dự kiến cho voice/timeline, chưa phải thời lượng voice thật.
- **Nghỉ chuyển cảnh/chương:** ghi nghỉ sau T là toàn bộ khoảng lặng voice sau câu đó trước T kế, không cộng thêm nghỉ đầu cảnh riêng. Hook cuối cảnh 1,20–1,60 s; chuyển chương lớn/mốc đời 1,60–2,00 s chỉ khi thật cần; chuyển nhỏ cùng mạch 0,85–1,20 s; montage nén thời gian 0,45–0,65 s giữa các beat. Establishing hình, trang giấy trắng/màn đen giữ hình và J/L-cut ambience phải nằm trong khoảng nghỉ ấy, không cộng dồn thành khoảng chết; ambience cảnh mới vào trước hình (J-cut) hoặc ambience cảnh cũ kéo qua cut (L-cut) thì tai đã được dẫn, không kéo dài nghỉ thêm. Câu đầu cảnh mới vào hành động/thoại rủi ro sớm; nhảy thời gian lớn phải rõ mốc trong VOICE/montage, không trông cậy khoảng lặng dài.
- **Nguyên tắc cảnh nóng:** cảnh 06 đêm mưa với Lưu là cảnh nóng chi tiết của phần đầu. Trong cụm Kim/Tân chỉ ô tô cánh đồng ở cảnh 11 là cảnh nóng chi tiết; Kim nửa đời nửa đoạn, sex-appeal tủ gương và picnic đồi cỏ nói sơ, gợi nhẹ, trọng tâm là tâm lý Huyền sau đó.
- **Tên gọi:** sổ nợ ghi alias **Hồng**. **Duyên** là cô gái mới riêng ở làng chơi, không phải alias của Huyền. Vật chứng của Huyền là cuốn nhật ký. Địa điểm gọi là phố đèn đỏ hoặc ngôi nhà ở phố đèn đỏ.
- **Motif khóa:** cánh cửa buồng/phòng/cổng/rèm, thơ tám khổ của Quý, giày cao gót đầu tiên mòn gót, khăn tay tiền rồi rỗng, áo trắng, sách của Lưu, nhật ký giữ tên thật, đôi vòng và cái kiềng hồi môn, vòng ngọc bị bà chủ giữ làm tin, sổ nợ bút chì tên Hồng, gương, nhẫn cưới rộng, đồng hồ mười giờ. Mỗi lần motif trở lại trong VOICE phải đổi nghĩa hoặc đẩy quyết định; không điểm danh vật chứng ở các cảnh cuối.
- **Timeline chính thức:** cảnh 02 Huyền 16 tuổi, Quý học lớp trên, hơn cô khoảng ba tuổi; ba năm sau Huyền 19 tuổi gặp Lưu; cưới khoảng 20 tuổi; qua Tân, Sài Gòn, nửa năm nhà chứa rồi về Hà Nội, khung mở Huyền khoảng 22 tuổi, Quý khoảng 25 tuổi, đã học sư phạm, dạy ở thượng du, có vợ và hai con gái ở nơi dạy. Tổng gần sáu năm từ sân trường tới khung cuối. Production giữ Huyền đèn đỏ đẹp trưởng thành đầu 20, Quý giữa 20, không già.

---

## Cảnh 01 — Hai người đàn ông tử tế

[HÌNH/ÂM — KHÔNG ĐỌC: Mở cận mặt Huyền áo dài đỏ sẫm, tóc đen dài xõa, son đỏ, mắt khô, nhìn thẳng qua vai người kể; cuốn nhật ký sờn gáy trên bàn | AMB: room tone ngôi nhà ở phố đèn đỏ, tiếng hát muffled qua vách, giọt nước ngoài hiên | FOLEY: nhật ký đặt xuống bàn, ly rượu chạm đĩa rất nhẹ | LẶNG: giữ cận mặt và room tone trước câu đầu]

- **T001 · HUYỀN · nghỉ 0,85 s**
  > Đừng kết tội em khi chưa đọc hết.

- **T002 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Đó là câu Huyền nói khi đặt nhật ký lên bàn trong phòng đèn đỏ. Tôi chưa đọc hết ngay đêm ấy; chuyện này kể sau khi tôi đọc trọn nhật ký. Đời cô bắt đầu từ câu hỏi trẻ con về điều người lớn giấu sau cánh cửa buồng. Họ không trả lời, chỉ mắng, dạy cô xấu hổ vì tò mò. Lúc ấy tôi cứ tưởng đọc hết là chọn được một bên để kết tội: Huyền, hay những người chỉ dạy cô sợ hãi mà không dạy cô hiểu, kể cả hai người đàn ông trước mặt cô. Muốn biết vì sao câu hỏi ấy sai, phải kể từ đầu.

[HÌNH/ÂM — KHÔNG ĐỌC: Lùi chừng một giờ, khoảng tám giờ tối, bữa cơm nhà người kể, vợ người kể dưới bếp, Quý ngồi thở dài trước chén nước nóng, cuốn sổ tay nhỏ của thầy giáo để cạnh mũ | AMB: room tone nhà người kể buổi tối, chén đũa dưới bếp, phố Hà Nội xa | FOLEY: tăm đặt xuống đĩa, ghế dịch, bếp lửa lách tách xa]

- **T003 · NGƯỜI DẪN · nghỉ 0,75 s**
  > Chừng một giờ trước, khoảng tám giờ tối, Quý còn ngồi trong nhà tôi, thở dài như một nhà mô phạm bị đời bắt nạt. Vợ tôi ở dưới bếp. Tôi rủ anh đi chơi. Đi chơi nhé? Tửu, sắc, yên, đổ. Quý trợn mắt nhìn tôi như tôi vừa đề nghị đốt trường học.

- **T004 · QUÝ · nghỉ 0,45 s**
  > Tối bất khả! Mày phải biết chứ, tao bây giờ ít ra cũng là một nhà mô phạm hẳn hoi rồi.

- **T005 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Tôi đáp ngay: ông ghét nhất những quân đạo đức giả. Quý im một lúc, rồi xuống bếp xin phép vợ tôi cho hai đứa đi chơi phiếm. Anh rất có nguyên tắc: trước khi làm một việc không đứng đắn, nhất thiết phải xin phép cho đứng đắn đã.

- **T006 · VỢ NGƯỜI KỂ · nghỉ 0,45 s**
  > Đi thì đi, nhưng mười giờ phải về đấy. Đừng có la cà.

- **T007 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Quý vâng ngay: “Mười giờ thì mười giờ. Đi chơi phiếm chứ có đi làm điều gì thất đức đâu!” Đạo đức anh rất nghiêm: vợ tôi bảo mười giờ thì nhớ, vợ con ở thượng du thì tạm quên. Tôi bỏ học sớm, lăn vào nghề văn, đã có vợ. Quý hơn Huyền ba tuổi, học sư phạm, dạy ở thượng du, bị cha bắt lấy vợ, có hai con gái; đợt này về Hà Nội ít hôm. Miệng mô phạm, chân theo tôi xem Hà Nội văn minh. Nói sang là quan sát xã hội; nói thật là xem trình độ mãi dâm.

[HÌNH/ÂM — KHÔNG ĐỌC: Phố đèn đỏ ban đêm, hai người đàn ông dừng trước cổng ngôi nhà, Quý ôm mũ, người kể gõ cửa | AMB: phố đêm, xe kéo xa, nhạc khiêu vũ muffled trong nhà, tiếng hát qua vách | FOLEY: then cổng mở, giày bước trên gạch, mũ Quý bị nắm chặt]

- **T008 · QUÝ · nghỉ 0,65 s**
  > Hay thôi mày ạ. Vợ tao mà biết tao vào đây thì chết.

- **T009 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Tôi bảo vợ mày ở thượng du. Vợ tao mới là người hẹn mười giờ. Rồi tôi đẩy cửa bước vào, chủ động xin bà chủ cho gặp một cô. Quý đi sau, mặt nghiêm như sắp dự hội đồng kỷ luật. Đừng rửa chúng tôi thành hai nhà quan sát vô tội. Chúng tôi đến đây vì muốn đến. Chỉ khác nhau ở chỗ tôi dám nhận, còn Quý thì cần một cái nhãn đạo đức để che mặt.

[HÌNH/ÂM — KHÔNG ĐỌC: Huyền bước vào phòng áo dài đỏ sẫm, tóc dài xõa, nhìn Quý trước; mũ Quý rơi xuống sàn, không ai nhặt | AMB: room tone phòng đèn đỏ, tiếng hát muffled qua vách, giọt nước ngoài hiên | FOLEY: cửa mở, mũ rơi chạm gạch, ly rượu dừng giữa chừng | LẶNG: giữ room tone sau tiếng mũ rơi]

- **T010 · QUÝ · nghỉ 0,85 s**
  > Huyền?

- **T011 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Quý gọi tên cô như gọi một người đã chết. Gần sáu năm sau sân trường, Huyền hai mươi hai tuổi, Quý hai mươi lăm. Ngày ấy anh học lớp trên, hơn cô ba tuổi; giờ anh là thầy giáo có vợ con, đang đứng trong căn phòng này, nên không dám cúi xuống nhặt chiếc mũ của mình. Nhặt mũ thì phải thừa nhận mình đang ở đây.

- **T012 · HUYỀN · nghỉ 0,65 s**
  > Bà chủ bảo anh viết báo. Anh vẫn tin đàn bà chỉ đáng trọng khi không ai biết cô ta đã từng muốn gì, phải không?

[HÌNH/ÂM — KHÔNG ĐỌC: Huyền lấy cuốn nhật ký sờn gáy, đặt trước mặt người kể, không đặt trước Quý; tay cô rời bìa sách rất chậm | AMB: room tone phòng đèn đỏ, tiếng hát xa qua vách | FOLEY: nhật ký trượt trên mặt bàn, trang giấy sột soạt]

- **T013 · HUYỀN · nghỉ 0,45 s**
  > Anh Quý biết em ngày xưa, nên càng dễ kết tội em hôm nay.

- **T014 · HUYỀN · nghỉ 0,65 s**
  > Anh cầm lấy, đọc từ đầu. Em không xin anh thương. Em chỉ không để anh viết về một người đàn bà như thể cô ta sinh ra chỉ để được tha thứ.

- **T015 · NGƯỜI DẪN · nghỉ 1,40 s**
  > Trong phòng đêm ấy không có tiểu thuyết nào, chỉ có nhật ký một người đàn bà tự viết lại đời mình. Nhật ký là của Huyền. Những điều cô không tận mắt thấy, tôi dựng lại từ lời những người còn sống kể sau này. Có những khoảng trống, ngay cả nhật ký cũng không lấp được. Đó là *Làm Đĩ* của Vũ Trọng Phụng, đăng báo năm 1936, in sách năm 1939. Tôi mở trang đầu.

[HÌNH/ÂM — KHÔNG ĐỌC: Trang nhật ký lật mở, giấy trắng giữ hai giây rồi hòa thành sân trường; tiếng trống trường vào J-cut | AMB: room tone phòng đèn đỏ chuyển sang sân trường, ve kêu, học trò xa | FOLEY: trang giấy lật, trống trường gõ xa | LẶNG: trang trắng chỉ còn room tone cực nhẹ trước khi sân trường hiện]

---

## Cảnh 02 — Câu hỏi không ai trả lời

[HÌNH/ÂM — KHÔNG ĐỌC: Sân trường Hà Nội giờ nghỉ, Huyền mười sáu tuổi áo dài trắng, tóc đen dài xõa, cặp sách ôm trước ngực; Quý lớp trên ngồi ghế đá cuối sân cạnh người kể, cuốn sổ tay nhỏ mở trên gối | AMB: sân trường, ve kêu, trống xa, học trò rì rào chạy qua cut | FOLEY: giấy bút, thước kẻ chạm ghế đá, guốc học trò trên sân]

- **T016 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Trang nhật ký mở ra một sân trường. Huyền mười sáu tuổi, áo dài trắng, tóc đen dài xõa xuống lưng, cặp sách ôm trước ngực như một tấm khiên. Ở trường, thầy dạy lễ nghĩa rất kỹ: con gái phải ngoan, phải nhường, phải xấu hổ đúng chỗ. Chỉ có một điều không sách nào dạy: sau cánh cửa buồng, khi đèn đã tắt, người lớn làm gì với nhau.

- **T017 · BẠN GÁI · nghỉ 0,45 s**
  > Nghe nói chị lớp trên sắp lấy chồng rồi đấy. Đêm tân hôn người ta làm gì, mày biết không?

- **T018 · HUYỀN · nghỉ 0,35 s**
  > Làm gì là làm gì?

- **T019 · BẠN GÁI · nghỉ 0,35 s**
  > Chuyện người lớn. Hỏi nữa là hư đấy.

[HÌNH/ÂM — KHÔNG ĐỌC: Ghế đá cuối sân, Quý lớp trên ngồi cạnh người kể, viết thơ trong cuốn sổ tay nhỏ vẫn mang theo để ghi bài và địa chỉ; anh ngẩng lên nhìn Huyền rồi cúi xuống, cận tám khổ thơ chưa viết hết | AMB: sân trường giờ nghỉ, ve kêu, học trò xa | FOLEY: bút viết giấy, trang sổ lật vội]

- **T020 · NGƯỜI DẪN · nghỉ 0,75 s**
  > Quý học lớp trên, hơn Huyền ba tuổi. Anh viết một bài thơ tám khổ tặng cô trong cuốn sổ tay nhỏ vẫn mang theo, sửa từng chữ, rồi gấp lại kẹp ở trang cuối, chưa dám đưa. Sau này đổi sổ, anh lại kẹp bài thơ sang cuốn mới. Tám khổ thơ mà không đủ can đảm đưa một khổ.

- **T021 · HUYỀN · nghỉ 0,45 s**
  > Quý ơi, cho tớ mượn thước kẻ một lát.

[HÌNH/ÂM — KHÔNG ĐỌC: Huyền tới ghế đá, Quý úp sổ tay giấu thơ, tay giữ chặt bìa sổ, thước kẻ nằm ngay bên cạnh | AMB: sân trường lặng một nhịp, ve kêu ngoài sân | FOLEY: sổ úp xuống ghế đá, thước kẻ chạm gỗ]

- **T022 · QUÝ · nghỉ 0,35 s**
  > Thước... thước tớ để ở nhà rồi.

- **T023 · HUYỀN · nghỉ 0,35 s**
  > Thế cái cậu đang cầm là gì?

- **T024 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Trống vào lớp cứu Quý khỏi phải trả lời. Chiều hôm ấy Huyền về nhà, mẹ ngồi khâu áo bên cửa sổ, trong buồng bà hai cười khẽ, cha chưa về. Câu hỏi ở trường theo cô về tận nhà.

[HÌNH/ÂM — KHÔNG ĐỌC: Nhà ông phán buổi chiều, mẹ khâu áo bên cửa sổ, cửa buồng khép, Huyền đứng cạnh bàn học ôm cặp | AMB: room tone nhà buổi chiều, xe kéo xa ngoài phố, kéo cắt chỉ trong tay mẹ | FOLEY: kim chỉ qua vải, kéo cắt chỉ, cửa buồng khép rất nhẹ]

- **T025 · HUYỀN · nghỉ 0,45 s**
  > Mẹ ơi, sao cha có hai vợ, còn mẹ chỉ có một chồng?

- **T026 · MẸ HUYỀN · nghỉ 0,45 s**
  > Con gái con đứa! Hỏi những chuyện ấy làm gì?

- **T027 · HUYỀN · nghỉ 0,45 s**
  > Con chỉ muốn biết vì sao cha được, còn mẹ thì không. Mẹ có buồn không?

[HÌNH/ÂM — KHÔNG ĐỌC: Mũi kim của mẹ khựng lại, mẹ không nhìn Huyền, tay gấp áo rất ngay ngắn | AMB: room tone nhà buổi chiều, đồng hồ quả lắc xa | FOLEY: kim đặt xuống, vải gấp sột soạt | LẶNG: giữ room tone trước câu trả lời]

- **T028 · MẸ HUYỀN · nghỉ 0,45 s**
  > Bao giờ lấy chồng khắc rõ. Vào buồng học bài đi.

- **T029 · NGƯỜI DẪN · nghỉ 1,20 s**
  > “Khắc rõ” nghĩa là đợi đi, rồi tự hiểu, đừng hỏi nữa. Tối hôm ấy, câu trả lời ngồi ngay trước mắt Huyền ở bàn ăn: cha ở đầu bàn, mẹ một bên, bà hai một bên. Chỉ có Huyền là không được hỏi vì sao.

[HÌNH/ÂM — KHÔNG ĐỌC: Chuyển cảnh bằng tiếng chén đũa bữa tối J-cut, cửa buồng khép trước mặt Huyền | AMB: room tone nhà chuyển sang bữa cơm tối, đồng hồ quả lắc | FOLEY: cửa buồng khép, chén đũa chạm nhau xa]

---

## Cảnh 03 — Đôi đũa của mẹ

[HÌNH/ÂM — KHÔNG ĐỌC: Camera ngang mặt bàn ăn, chỉ thấy chén, đũa, tay người; chén đầu đặt trước cha, chén hai trước bà hai, chén ba trước Huyền, chén cuối trước mẹ | AMB: room tone bữa cơm nhà ông phán, đồng hồ quả lắc, phố tối xa | FOLEY: muôi chạm nồi canh, chén đặt xuống bàn theo thứ tự, đũa gắp thức ăn]

- **T030 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Bữa cơm nhà ông phán bắt đầu bằng thứ tự chén cơm. Chén đầu cho cha. Chén thứ hai cho bà hai. Chén thứ ba cho Huyền. Chén cuối cùng mới đến mẹ. Đũa của mẹ định gắp miếng thịt ngon cho cha, dừng giữa chừng, rồi tự gắp rau cho mình. Không ai nói gì. Trong nhà này, trật tự không cần tuyên bố. Nó nằm ngay trên mặt bàn.

- **T031 · CHA HUYỀN · nghỉ 0,45 s**
  > Hôm nay quan Tây khen giấy tờ của tôi làm rất sạch. Ông ấy bảo nhà mình có nền nếp, con cái biết lễ nghĩa.

- **T032 · MẸ HUYỀN · nghỉ 0,45 s**
  > Canh hôm nay hơi nhạt. Mai tôi bảo con sen nêm kỹ hơn.

- **T033 · CHA HUYỀN · nghỉ 0,45 s**
  > Ừ, bảo nó nêm kỹ vào. Nhà có khách mà canh nhạt thì mất mặt.

[HÌNH/ÂM — KHÔNG ĐỌC: Bà hai gắp miếng thịt ngon nhất cho cha; dưới gầm bàn, mũi giày bà hai khẽ nhón như thử giày cao gót rồi hạ xuống | AMB: room tone bữa cơm, đồng hồ quả lắc | FOLEY: đũa gắp thịt, chén chạm đĩa, mũi giày chạm sàn rất nhẹ]

- **T034 · BÀ HAI · nghỉ 0,65 s**
  > Hôm nay em đi qua phố Hàng Gai, thấy người ta mặc áo dài ôm eo, đi giày cao gót, trông cũng tân thời lắm. Con gái nhà ai cũng uốn tóc, tô son, đi phố như Tây.

- **T035 · CHA HUYỀN · nghỉ 0,45 s**
  > Đàn bà phô trương như thế là mất thể thống. Nhà mình không theo cái thói ấy.

- **T036 · BÀ HAI · nghỉ 0,45 s**
  > Em chỉ xem thôi, có dám mặc đâu. Ông yên tâm.

[HÌNH/ÂM — KHÔNG ĐỌC: Camera lần đầu ngẩng lên mặt Huyền; ba đôi đũa trong khung: đũa cha chỉ đâu, đũa bà hai theo đó, đũa mẹ dừng giữa chừng | AMB: room tone bữa cơm, đồng hồ quả lắc rõ hơn | FOLEY: đũa chạm chén thưa dần]

- **T037 · NGƯỜI DẪN · nghỉ 0,75 s**
  > Huyền nhìn ba đôi đũa trên bàn. Đũa của cha chỉ đâu, đũa của bà hai theo đó. Đũa của mẹ luôn dừng giữa chừng, như một câu hỏi không dám đi hết đường. Cô mười sáu tuổi, chưa biết gọi tên điều mình thấy. Cô chỉ biết trong bữa cơm này, ai cũng có chỗ ngồi, trừ câu hỏi của cô.

- **T038 · CHA HUYỀN · nghỉ 0,45 s**
  > Huyền, con nhớ lấy: đàn bà quý nhất là biết nhường nhịn. Sau này lấy chồng, nhà chồng mới trọng.

- **T039 · HUYỀN · nghỉ 0,45 s**
  > Thưa cha, thế đàn ông quý nhất là gì ạ?

[HÌNH/ÂM — KHÔNG ĐỌC: Mọi đôi đũa dừng lại, mẹ ngẩng lên, bà hai che miệng, cha nhìn Huyền; chỉ còn đồng hồ quả lắc | AMB: room tone bữa cơm lặng, đồng hồ quả lắc | FOLEY: đũa đặt xuống rất nhẹ | LẶNG: giữ khoảng im có room tone]

- **T040 · NGƯỜI DẪN · nghỉ 0,75 s**
  > Câu hỏi ấy không hỗn. Nó chỉ đòi một nửa còn lại của bài học lễ nghĩa. Mẹ ngẩng lên. Bà hai che miệng. Cha nhìn Huyền như nhìn một lỗi chính tả trong giấy tờ quan Tây vừa khen.

- **T041 · CHA HUYỀN · nghỉ 0,35 s**
  > Ăn đi.

- **T042 · NGƯỜI DẪN · nghỉ 1,40 s**
  > Cha gắp cho bà hai miếng ngon. Bà hai gắp thịt cho Huyền. Mẹ đưa đũa lên rồi rút về, gắp rau cho mình. Lễ giáo nhà ông phán rất công bằng: ai cũng phải nhường, trừ người ngồi đầu bàn. Bữa cơm tan, bà hai theo cha vào phòng trong, cửa khép trước mặt Huyền. Ngoài cổng vọng nhạc khiêu vũ và tiếng giày trên phố. Huyền đứng giữa sân tối, nhìn phòng trong đã khép, rồi nhìn cổng ngoài. Trong nhà dạy cô nhường nhịn; ngoài phố, Hà Nội đang dạy đàn bà bước ra ánh sáng.

[HÌNH/ÂM — KHÔNG ĐỌC: Sân tối nhà ông phán, cửa phòng trong đóng, cổng ngoài phố đóng, Huyền đứng giữa; nhạc khiêu vũ xa kéo sang sáng hôm sau phố và tiệm may | AMB: sân đêm room tone, nhạc khiêu vũ diegetic rất xa ngoài phố, giày cao gót xa | FOLEY: then cổng cài, cửa phòng trong khép, chén đũa thu dọn xa | J/L-CUT: nhạc phố kéo sang cảnh 04]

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
  > “Thể thống” là bộ mặt nhà ông phán treo ngoài cổng. Con gái đi giày cao gót thì mất thể thống. Cha lấy hai vợ, mẹ ngồi cuối bàn, bà hai ngồi cạnh cha thì thể thống vẫn còn nguyên.

- **T047 · BẠN GÁI · nghỉ 0,45 s**
  > Cha mày cấm mày, chứ có cấm bà hai ngắm giày đâu. Vào thử đi. Cùng lắm về nhà mày xách tay, đi như ăn trộm ấy.

[HÌNH/ÂM — KHÔNG ĐỌC: Cận khăn tay buộc tiền mừng tuổi trong tay Huyền, cô bước qua ngưỡng tiệm may | AMB: phố ngoài cửa chuyển J-cut vào room tone tiệm may | FOLEY: chuông cửa tiệm may reo một tiếng, cửa khép sau lưng, kéo cắt vải và phấn may bên trong]

- **T048 · HUYỀN · nghỉ 0,45 s**
  > Tiền mừng tuổi em để dành ba năm đấy. Mày đừng cười nếu em đi loạng choạng nhé.

- **T049 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Trong tiệm may, kéo cắt vải lách cách, phấn may vạch lên lụa hồng, bạn gái uốn mái tóc đen dài của Huyền thành sóng và chấm son đỏ lên môi cô. Không ai hỏi cha cô có cho phép không. Lần đầu tiên, cơ thể Huyền không bị đem ra bàn như một món đồ của nhà ông phán; nó chỉ được đo để vừa với chính cô.

[HÌNH/ÂM — KHÔNG ĐỌC: Rèm phòng thử khép rồi mở, Huyền bước ra trước gương áo dài hồng ôm eo, tóc dài uốn sóng, giày cao gót đen | AMB: room tone tiệm may chạy qua cut | FOLEY: giày cao gót thử bước, lúc đầu chông chênh rồi vững dần trên sàn gỗ]

- **T050 · HUYỀN · nghỉ 0,35 s**
  > Trông em có hư không?

- **T051 · BẠN GÁI · nghỉ 0,45 s**
  > Hư chỗ nào? Chỉ là lần đầu người ta nhìn thấy mày thôi. Đi chậm thôi, giày mới mà mày bước như cha đang đuổi sau lưng.

- **T052 · HUYỀN · nghỉ 0,45 s**
  > Cha chưa đuổi. Giày đuổi trước. Ở nhà hỏi gì cha cũng bảo “ăn đi”. Gương còn chịu nhìn em một lúc.

[HÌNH/ÂM — KHÔNG ĐỌC: Huyền ra phố, đàn ông ngoái đầu; Quý nửa người sau cột điện ôm sổ tay nhỏ, chuông tàu điện vang làm anh lùi lại | AMB: phố Hàng Gai, tàu điện, xe kéo, giày cao gót của Huyền gõ nhịp trên vỉa hè | FOLEY: chuông tàu điện, bìa sổ tay sột soạt trong tay Quý | J/L-CUT: tiếng giày Huyền kéo sang cổng nhà lúc chập tối]

- **T053 · NGƯỜI DẪN · nghỉ 0,75 s**
  > Ra phố, đàn ông ngoái lại. Quý nép sau cột điện, ôm sổ tay nhỏ, bài thơ tám khổ kẹp trang cuối chưa dám đưa. Huyền bước nhanh, vừa thích vừa sợ gặp người quen. Anh đã viết đủ tám khổ về đôi mắt cô, nhưng đến lúc cô đi ngang thì chỉ biết nhìn đôi giày.

- **T054 · NGƯỜI DẪN · nghỉ 0,75 s**
  > Trước cổng nhà, Huyền tháo đôi giày cao gót, xách trong tay rồi mới bước vào sân. Nhưng cô không lau son, cũng không thay áo. Cô chỉ đi chậm lại, như người vừa học một cách bước đi mới mà chưa muốn ai trong nhà nghe thấy.

[HÌNH/ÂM — KHÔNG ĐỌC: Phòng khách nhà ông phán, mẹ ngồi cạnh thanh niên áo dài the đen sờn ôm sách cũ; Huyền dừng ở ngưỡng cửa | AMB: room tone nhà buổi tối, đồng hồ quả lắc xa, phố ngoài cổng nhỏ dần | FOLEY: then cổng cài, giày cao gót chạm nhẹ vào nhau trong tay Huyền, trang sách khép lại]

- **T055 · NGƯỜI DẪN · nghỉ 0,75 s**
  > Trong phòng khách có một người đàn ông lạ, khoảng hai mươi bốn tuổi, áo dài the đen đã sờn, quần trắng, ôm cuốn sách cũ. Anh ngẩng lên, thấy áo hồng thì vội nhìn xuống sách, làm mất dấu trang.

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
  > Giày mới đi đau chân thật. Còn hư hay không... tôi không biết. Chắc một đôi giày chưa nói được chuyện ấy.

[HÌNH/ÂM — KHÔNG ĐỌC: Huyền bật cười khẽ, vai thả xuống; mẹ lặng lẽ đi vào trong | AMB: room tone nhà buổi tối chạy qua cut | FOLEY: guốc mẹ xa dần ngoài hành lang, tách trà chạm đĩa rất nhẹ]

- **T061 · HUYỀN · nghỉ 0,65 s**
  > Mẹ em cũng không nói thế. Hồi em mười sáu tuổi, em hỏi mẹ sao cha có hai vợ, còn mẹ chỉ có một chồng. Mẹ bảo bao giờ lấy chồng khắc rõ.

- **T062 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Nói xong Huyền giật mình, muốn rút câu hỏi lại như người trẻ lỡ gửi một tin nhắn quá thật. Ai từng hỏi bố mẹ điều rất thật rồi nhận câu “lớn lên khắc rõ” sẽ hiểu. Cô không cần người hùng, chỉ cần một người đừng đổi chủ đề.

[HÌNH/ÂM — KHÔNG ĐỌC: Lưu đặt sách xuống, không vội trả lời; Huyền tay siết quai giày | AMB: room tone, lá ngoài sân chạm nhau, đồng hồ xa | LẶNG: im lặng có room tone, không cắt ambience]

- **T063 · LƯU · nghỉ 0,45 s**
  > Cô hỏi cha cô... hay hỏi mẹ cô? Tôi nghe câu sau rõ hơn.

- **T064 · HUYỀN · nghỉ 0,45 s**
  > Em hỏi cả hai. Nhưng mẹ chỉ nghe câu đầu.

- **T065 · LƯU · nghỉ 0,65 s**
  > Mẹ cô... chắc có buồn. Buồn mà không được nói thì vẫn là buồn thôi.

- **T066 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Huyền nhìn Lưu rất lâu, hơi sợ vì anh nghe ra điều cô giấu. Cả phố hôm ấy khen cô đẹp, nhưng chưa ai hỏi mẹ cô có buồn không.

[HÌNH/ÂM — KHÔNG ĐỌC: Đôi giày cao gót đặt cạnh sách sờn gáy trên bàn; Huyền buông quai giày, tay để yên trên đầu gối | AMB: room tone đêm trong nhà | FOLEY: giày đặt xuống mặt bàn rất nhẹ, trang sách lật ở phòng đối diện qua J-cut]

- **T067 · HUYỀN · nghỉ 0,45 s**
  > Thế anh có nghĩ bao giờ lấy chồng, em sẽ rõ không?

- **T068 · LƯU · nghỉ 1,20 s**
  > Tôi không biết hết đâu. Cô hỏi thì tôi cố trả lời. Không biết, tôi nói không biết. Đừng... đừng sợ tôi bảo cô im.

[HÌNH/ÂM — KHÔNG ĐỌC: Sau cánh cửa phòng trong, mẹ đứng yên tay giữ then cửa rồi không bước ra; hai cửa phòng đối diện khép khẽ | AMB: hành lang đêm, room tone, mưa xa chưa tới | FOLEY: then cửa khép, tiếng lật sách trong đêm kéo L-cut sang cảnh 05]

---

## Cảnh 05 — Những câu hỏi kẹp trong sách

[HÌNH/ÂM — KHÔNG ĐỌC: Mở thẳng cận mảnh giấy trong tay Huyền và cuốn sách sờn gáy trên bàn; không tả cảnh trước | AMB: phòng khách/hành lang nhà ông phán buổi chiều, room tone chạy qua cut từ tiếng lật sách cảnh 04 | FOLEY: mảnh giấy gấp mở rất khẽ, guốc mẹ tiến lại gần ngoài hành lang]

- **T069 · HUYỀN · nghỉ 0,35 s**
  > Anh đọc xong thì xé đi.

- **T070 · LƯU · nghỉ 0,35 s**
  > Cô viết gì mà phải xé?

- **T071 · HUYỀN · nghỉ 0,45 s**
  > Mẹ mà đọc được thì chết em. Anh xé hộ đi.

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
  > Không hư. Muốn có người thương mình, ai chẳng muốn. Chỉ đừng coi nhau như của đem đổi chác... tôi nói thế có vụng không?

- **T077 · HUYỀN · nghỉ 0,65 s**
  > Thế còn chuyện sau cánh cửa buồng? Người lớn bảo em bao giờ lấy chồng khắc rõ. Nếu chưa lấy chồng mà đã muốn biết, có phải em hư không?

[HÌNH/ÂM — KHÔNG ĐỌC: Huyền giật mình nhìn ra cửa khi tách trà trong bếp chạm nhau; Lưu hạ giọng | AMB: room tone nhà, bếp xa | FOLEY: tách trà chạm đĩa, ghế dịch rất khẽ]

- **T078 · LƯU · nghỉ 0,75 s**
  > Một người chị họ tôi lấy chồng năm mười bảy, về nhà mẹ khóc bảo chẳng ai nói trước điều gì, chỉ dặn phải ngoan. Tôi nghe rồi nhớ mãi. Muốn biết không phải hư. Chuyện ấy... nếu một người không muốn, người kia phải thôi. Tôi chỉ biết đến thế.

- **T079 · HUYỀN · nghỉ 0,45 s**
  > Anh nói nhỏ thôi. Cha em nghe được lại bảo anh dạy hư em.

- **T080 · LƯU · nghỉ 0,75 s**
  > Tôi không... tôi cũng muốn gần cô, nói dối thì hèn. Nhưng cô không muốn thì cứ đóng cửa. Tôi ở ngoài. Tôi không giận đâu — có buồn, nhưng không giận.

- **T081 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Lưu nói xong tự thấy mình vụng, cúi xuống gấp mảnh giấy làm tư rồi lại mở ra. Huyền nhìn cửa phòng mình. Lần đầu cô nghĩ cánh cửa ấy có thể khép vì cô muốn, không phải vì cha bảo.

[HÌNH/ÂM — KHÔNG ĐỌC: Montage ngắn nhiều buổi chiều: tách trà nhạt/chát, mảnh giấy đổi trong sách, mẹ đi qua hành lang chậm hơn | AMB: room tone nhà nhiều buổi chiều nối bằng ambience bed, mưa xa rất nhẹ cuối montage | FOLEY: tách trà đặt xuống, lật sách, mảnh giấy kẹp trang, guốc mẹ ngoài hành lang]

- **T082 · MẸ HUYỀN · nghỉ 0,45 s**
  > Dạo này con chăm pha trà thế? Khách ở nhà mình cũng lâu rồi, con gái con đứa phải giữ ý một chút.

- **T083 · HUYỀN · nghỉ 0,45 s**
  > Con pha thử thôi mẹ. Trà này chát lắm, anh Lưu uống được thì uống. Uống hết em pha thêm.

- **T084 · LƯU · nghỉ 0,75 s**
  > Thôi... khổ cũng phải có chừng mực.

[HÌNH/ÂM — KHÔNG ĐỌC: Buổi tối, Huyền đứng ngoài cửa phòng Lưu khép hờ, không bước vào; bóng Lưu trên vách | AMB: hành lang đêm, mưa xa bắt đầu gõ mái rất nhẹ | FOLEY: tách trà nguội chạm đĩa, trang sách dừng lật]

- **T085 · HUYỀN · nghỉ 0,45 s**
  > Anh Lưu này, nếu cha em gả em cho một người giàu, anh có bảo em cứ lấy đi cho sướng không?

- **T086 · LƯU · nghỉ 0,65 s**
  > Cậu Kim có ô tô, có nhà. Tôi nghe cha cô nói mà khó chịu lắm, nói thật. Tôi không có những thứ ấy, cũng không dám hứa thắng được cha cô. Nhưng cô không thương cậu ấy thì đừng nhắm mắt lấy. Tôi nghèo, nhưng không muốn người ta bảo tôi xúi cô bỏ nhà giàu để theo mình.

- **T087 · HUYỀN · nghỉ 0,35 s**
  > Thế anh có gì?

- **T088 · LƯU · nghỉ 0,65 s**
  > Có ít tiền dành dụm. Với... tôi thương cô. Không phải cái nhà này, không phải hồi môn. Cô nói, tôi nghe. Nghe hết.

[HÌNH/ÂM — KHÔNG ĐỌC: Tay Huyền đặt lên khung cửa rồi rút về khi mẹ ho khẽ ở phòng trong | AMB: mưa xa lớn dần trên mái, room tone hành lang | FOLEY: tay chạm khung cửa, mẹ ho xa]

- **T089 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Huyền chưa biết mình yêu Lưu, hay chỉ quý những buổi trà chát và mảnh giấy kẹp trong sách. Cô chỉ sợ một hôm cha đuổi anh đi, hành lang lại yên như trước.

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
  > Sáng hôm sau mưa tạnh. Nắng lên vai Huyền, mái tóc rối, vệt son đỏ còn trên cổ áo the đen của Lưu. Huyền soi gương: son phai, tóc chưa chải, nhưng cô không thấy người đàn bà hư như cha dọa. Cô không muốn quay lại làm cô gái cúi đầu nghe “ăn đi”.

- **T112 · HUYỀN · nghỉ 1,40 s**
  > Anh Lưu này, đêm qua... em không quay lại như trước được nữa. Anh đừng để em một mình nghĩ cách. Mình tính với nhau, trước khi nhà em biết.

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
  > Mẹ Huyền không ác. Bà trả lại mảnh giấy chưa đọc, nhưng không trả quyền chọn chồng. “Bao giờ lấy chồng khắc rõ” là cách bà tránh nhìn thẳng vào câu hỏi của con gái, như năm mười sáu tuổi bà cũng từng tránh câu hỏi của chính mình.

[HÌNH/ÂM — KHÔNG ĐỌC: Montage giấu giếm: thư kẹp sách, trà pha, Huyền úp mặt vào sách khi guốc mẹ tới, Lưu lật ngược trang | AMB: room tone nhà nhiều buổi nối bed qua cut, bếp xa, phố xa | FOLEY: lật sách, tách trà chạm đĩa, guốc mẹ hành lang, mảnh giấy kẹp trang]

- **T119 · MẸ HUYỀN · nghỉ 0,45 s**
  > Sách gì mà con đọc mãi một trang, mặt đỏ cả lên thế? Đưa mẹ xem nào.

- **T120 · HUYỀN · nghỉ 0,45 s**
  > Dạ, trang này khó ạ. Con đọc mãi chưa hiểu. Mẹ đừng lo, con tự đọc được.

- **T121 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Mẹ nhìn sách, rồi cổ áo the đen của Lưu, nơi vệt son đỏ đêm mưa vẫn còn như dấu tay không phai. Huyền đưa tách trà, ngón tay chạm tay anh lâu hơn cần thiết; Lưu kéo cổ áo, mặt đỏ tận tai. Yêu lén thời nay là giấu story, tắt định vị, đổi tên người yêu thành “anh họ”. Huyền có anh họ thật, chỉ tiếc anh họ ấy để son của cô trên cổ áo. Lễ giáo canh con gái rất kỹ, nhưng quên dạy đàn ông giặt áo.

[HÌNH/ÂM — KHÔNG ĐỌC: Phòng Lưu buổi chiều, Huyền đổ tiền từ khăn tay của mình ra bàn đếm; Lưu đặt khoản tiền dành dụm ít ỏi của anh thành một chồng riêng bên cạnh, chưa góp chung | AMB: room tone phòng nhỏ, phố xa qua cửa sổ, mưa đã tạnh | FOLEY: đồng tiền nhỏ chạm mặt bàn, khăn tay buộc mở, sách sờn gáy đặt cạnh tiền]

- **T122 · HUYỀN · nghỉ 0,65 s**
  > Em đếm rồi. Khăn tay tiền mừng tuổi của em là phần lớn; cộng khoản anh dành dụm riêng thì đủ hai vé tàu vào Nam, thuê một gian phòng nhỏ, và ăn được một tháng. Anh giữ tiền của anh, em giữ khăn tay này, thứ Bảy mình góp lại ở ga. Anh dạy học, em may vá. Mình sống được.

- **T123 · LƯU · nghỉ 0,45 s**
  > Tiền của anh ít thế này, người ta lại bảo anh dụ con gái nhà ông phán, ăn theo tiền mừng tuổi của em.

- **T124 · HUYỀN · nghỉ 0,35 s**
  > Anh ăn ít một chút là đủ cả hai. Người ta bảo gì mặc người ta.

[HÌNH/ÂM — KHÔNG ĐỌC: Lưu cười rồi tắt cười, nhìn tiền ít ỏi, giày cao gót cạnh cửa, căn phòng nhỏ | AMB: room tone, tiếng mẹ phơi áo ngoài sân xa, bà hai cười trong buồng rất xa | FOLEY: tiền gom lại vào khăn tay, nút buộc siết chặt]

- **T125 · LƯU · nghỉ 0,65 s**
  > Anh đã tính rồi: thứ Bảy chuyến sớm nhất, vào Nam, anh xin dạy học, em may vá. Anh nghèo thật, không ô tô, không nhà lầu. Có khi cha mẹ từ mặt em. Anh nói hết rồi đấy — em còn muốn đi không?

- **T126 · HUYỀN · nghỉ 0,75 s**
  > Em sợ nghèo. Sợ đói nữa. Sợ sau này anh nhìn em rồi hối hận. Nhưng ở nhà... mẹ ngồi cuối bàn, gắp rau, rồi lại bảo em lấy chồng khắc rõ. Em không muốn thế. Anh ăn ít một chút, em may vá, mình thử sống xem.

- **T127 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Huyền đã đếm tiền, tính phòng, tính cả bữa ăn. Cha cô tính chuyện gả vào nhà giàu, mẹ tính sao cho yên nhà. Chẳng ai hỏi cô muốn sống với ai.

[HÌNH/ÂM — KHÔNG ĐỌC: Lưu viết “Thứ Bảy” lên mảnh giấy, kẹp vào sách; guốc mẹ tiến gần, Huyền giấu khăn tiền vào tay áo | AMB: hành lang chiều chuyển sang bữa cơm tối thứ Năm bằng J-cut chén đũa | FOLEY: bút viết giấy, sách khép, guốc mẹ, cửa phòng khép]

- **T128 · LƯU · nghỉ 0,65 s**
  > Thứ Bảy nhé. Chuyến sớm nhất, anh đã hỏi giờ tàu rồi. Anh ra ga trước, tiền của anh giữ chỗ; em mang khăn tay tới góp phần còn lại. Ít áo thôi. Đôi giày kia... để lại đi, chạy không kịp.

- **T129 · HUYỀN · nghỉ 0,45 s**
  > Em mang theo chứ. Đôi giày ấy là thứ đầu tiên em tự chọn. Anh không được bỏ nó lại.

- **T130 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Hai vé tàu, một gian phòng nhỏ, một tháng ăn ít, một đôi giày không nỡ bỏ lại. Họ chỉ còn chờ qua thứ Năm, thứ Sáu. Nhưng cha Huyền đã chọn ngày trước họ.

[HÌNH/ÂM — KHÔNG ĐỌC: Bữa cơm tối thứ Năm, cha đầu bàn, mẹ cúi mặt, bà hai phe phẩy quạt, Huyền cầm đũa không gắp; Lưu ngoài hành lang ôm sách | AMB: room tone bữa cơm, đồng hồ quả lắc, phố tối xa | FOLEY: chén đũa thưa dần, quạt phe phẩy, chén trà đặt xuống khô khốc]

- **T131 · CHA HUYỀN · nghỉ 0,45 s**
  > Cuối tháng này, con về làm dâu nhà cậu Kim. Việc đã định rồi, không bàn nữa.

- **T132 · NGƯỜI DẪN · nghỉ 1,40 s**
  > Đũa Huyền rơi xuống bàn. Mẹ cúi xuống, bà hai che miệng. Ngoài hành lang, Lưu nhặt mảnh giấy “Thứ Bảy”, gấp lại rồi đứng yên. Anh muốn bước vào nói một câu, lại sợ người ta bảo kẻ ở trọ nghèo dụ dỗ con gái chủ nhà. Câu ấy nghẹn lại.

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
  > Dì... dì thích nhà giàu thì dì... Con không nói nữa. Con chỉ xin cha mẹ hỏi con một câu thôi. Con có muốn không? Sao không ai hỏi con?

[HÌNH/ÂM — KHÔNG ĐỌC: Cha đập tay xuống bàn, chén trà nảy lên; Lưu ngoài hành lang bước tới rồi dừng | AMB: room tone bữa cơm bị tiếng đập bàn cắt ngang, đồng hồ vẫn chạy | FOLEY: tay đập bàn, chén trà chạm đĩa, nước sóng trong chén]

- **T139 · CHA HUYỀN · nghỉ 0,65 s**
  > Láo! Từ hôm nay mày ở trong phòng, không ra phố, không tiếp khách, không đọc sách vớ vẩn nữa. Cuối tháng này cưới. Ai còn dung túng cho nó, đừng trách tao.

- **T140 · CHA HUYỀN · nghỉ 0,45 s**
  > Còn cậu Lưu, nhà tôi không tiện giữ khách nữa. Sáng mai cậu thu xếp đi nơi khác ôn thi.

[HÌNH/ÂM — KHÔNG ĐỌC: Ánh mắt cha dừng trên vệt son mờ ở cổ áo Lưu; Huyền đứng bật dậy, mẹ nắm tay áo cô giữ lại | AMB: room tone bữa cơm lặng | FOLEY: ghế đổ ra sau, vải tay áo bị nắm, sách trong tay Lưu khép lại]

- **T141 · HUYỀN · nghỉ 0,45 s**
  > Cha đuổi anh ấy vì anh ấy nghèo phải không? Anh ấy chỉ... anh ấy chịu nghe con nói thôi mà.

- **T142 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Huyền chỉ nói được một câu: “Con không lấy.” Mẹ cô cúi xuống chén cơm. Bà chưa từng được nói câu ấy với ai.

[HÌNH/ÂM — KHÔNG ĐỌC: Đêm, cửa phòng Huyền cài then từ bên ngoài; cô viết mảnh giấy, luồn qua khe cửa khi guốc mẹ tới | AMB: hành lang đêm room tone, mưa bắt đầu lại trên mái rất nhẹ, phòng đối diện tối đèn không còn tiếng lật sách | FOLEY: bút viết giấy, giấy luồn qua khe cửa, guốc mẹ dừng rồi xa dần, cha ho khẽ trong phòng trong]

- **T143 · HUYỀN · nghỉ 0,45 s**
  > Mẹ ơi, con xin mẹ một lần thôi. Mẹ đưa mảnh giấy này cho anh Lưu. Mẹ không đọc cũng được. Mẹ chỉ đưa thôi.

- **T144 · MẸ HUYỀN · nghỉ 0,45 s**
  > Sáng mai mẹ đưa. Đêm nay cha con còn thức. Con ngủ đi, đừng làm mẹ khó xử nữa.

- **T145 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Huyền ngồi bên cánh cửa gỗ lạnh, ôm khăn tay tiền. Mưa gõ mái ngói, nhưng phòng đối diện không còn tiếng lật sách. Lá thư đến muộn không vì người viết chậm, mà vì người cầm thư sợ: mẹ sợ cha, sợ mất thể thống, sợ con khổ, sợ điều mình không dám làm năm mười sáu tuổi. Bà giữ giấy trong tay áo suốt đêm, tự nhủ sáng mai đưa cũng chưa muộn.

[HÌNH/ÂM — KHÔNG ĐỌC: Phòng trọ chật gần ga, đèn dầu thấp bên sách sờn gáy, mảnh giấy “Thứ Bảy” kẹp trang, khoản tiền dành dụm ít ỏi của Lưu xếp cạnh sách, một khoảng trống trên bàn | AMB: mưa trên mái tôn phòng trọ, còi tàu đêm xa, room tone phòng trọ chạy qua cut | FOLEY: đồng tiền đếm lại chạm bàn, trang giấy trắng sột soạt, đèn dầu nổ rất khẽ | NHẠC: không BGM blanket]

- **T146 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Cùng đêm ấy, trong phòng trọ gần ga, đèn dầu cháy cạn bên sách sờn gáy. Chiều tối Lưu đã quay lại cổng nhà ông phán; cổng đóng, người gác bảo nhà có việc cưới xin, khách trọ cũ không được vào. Bạn trọ báo nhà Kim đã đưa sính lễ, Huyền bị nhốt, áo cưới đã đặt may. Lưu nhớ tiếng cô cười, khăn tay tiền cô vẫn giữ, câu “cả hai, nếu anh ăn ít”, vệt son trên cổ áo mình. Anh không có tiền chuộc, không quen ai mở được cổng ấy, quê xa, chỗ trọ học vừa bị đuổi.

- **T147 · LƯU · nghỉ 0,35 s**
  > Cô ấy có nhắn gì không?

- **T148 · BẠN TRỌ · nghỉ 0,65 s**
  > Không. Cổng nhà ông phán đóng từ tối, có người canh. Sính lễ đưa rồi, người ta bảo cuối tháng cưới. Anh đừng quay lại cổng nữa, họ đuổi đấy.

- **T149 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Lưu nhìn mảnh giấy “Thứ Bảy” trong sách, đếm tiền dành dụm của mình, rồi nhìn chỗ Huyền sẽ đặt khăn tay tiền. Bạn trọ bảo sang nhờ thầy cũ nói một câu. Lưu lắc đầu: người ta sẽ bảo kẻ ở trọ nghèo dụ con gái ông phán bỏ nhà, anh không muốn Huyền mang tiếng vì mình. Anh biết cô bị nhốt, bị ép cưới, không phải đổi ý. Thứ Bảy chưa tới, nhưng sính lễ đã đưa, cổng có người canh, thư không tới. Lưu mở cuốn sổ, nhìn địa chỉ nhà thầy cũ đã ghi từ ngày mới lên Hà Nội. Anh gấp sổ lại. Chuyện học hành, anh từng dám xin thầy giúp. Chuyện này, anh không dám. Anh ngồi nghe còi tàu xa, không nghĩ ra nếu không trốn được thì học tiếp để làm gì.

[HÌNH/ÂM — KHÔNG ĐỌC: Đèn dầu thấp dần, sách đặt ngay ngắn trên bàn, Lưu ngồi lặng nhìn vệt son trên cổ áo; không tả phương thức, không hình ảnh trực diện | AMB: mưa mái tôn nhỏ dần, còi tàu xa, room tone phòng trọ | FOLEY: sách khép, ghế dịch rất khẽ rồi yên | LẶNG: room tone rất nhẹ, không BGM]

- **T150 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Đừng lãng mạn hóa sự ra đi của một người trẻ. Không phải một lá thư muộn giết Lưu, cũng không phải Huyền im lặng đồng ý. Anh bị đuổi, cổng có người canh, sính lễ chạy trước thứ Bảy, tiền và quan hệ đều không có, quê xa, chỗ trọ học và kỳ thi sụp xuống, thư bị giữ trong tay áo mẹ Huyền. Tự trọng lại khiến anh không chịu gõ cửa nhà thầy cũ xin giúp. Nếu thư đến kịp, nếu anh chịu xin một người giữ mình lại một đêm, có lẽ đã khác.

[HÌNH/ÂM — KHÔNG ĐỌC: Sáng hôm sau, mẹ tới phòng trọ, cửa mở, bạn trọ đứng lặng bên bàn đèn tắt; sách mở trang cũ, mảnh giấy “Thứ Bảy” còn kẹp trang | AMB: room tone phòng trọ buổi sáng, phố gần ga xa, giọt mưa cuối từ mái tôn | FOLEY: guốc mẹ dừng ở ngưỡng cửa, mảnh giấy của Huyền đặt lên bàn cạnh sách | LẶNG: giữ room tone, không nhạc]

- **T151 · MẸ HUYỀN · nghỉ 0,65 s**
  > Tôi đến muộn mất rồi.

- **T152 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Phòng trọ vẫn mùi dầu đèn, sách mở trang cũ như anh chỉ vừa bước ra ngoài. Mẹ đặt mảnh giấy Huyền lên bàn cạnh sách, vẫn gấp nguyên chưa ai bóc: “Đêm nay. Ga tàu. Em sẽ tới. Anh đừng đi một mình.” Rồi bà cầm cuốn sách sờn gáy của Lưu lên, mảnh giấy hẹn “Thứ Bảy” vẫn kẹp giữa những trang sách, mang về nhà ông phán. Chỉ chậm một đêm. Đời người đôi khi chỉ chậm một đêm là không còn đường quay lại.

[HÌNH/ÂM — KHÔNG ĐỌC: Cắt về phòng khách nhà ông phán, thợ may trải vải gấm đỏ rượu, hoa cưới đầy bàn, Huyền ôm sách Lưu ngồi giữa hoa | AMB: room tone phòng khách buổi sáng, khách/họ hàng xì xào rất xa ngoài sân, phố xa | FOLEY: kéo thợ may cắt vải đều đều, thước dây trượt trên vải gấm, hoa cưới sột soạt]

- **T153 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Về nhà, mẹ đặt cuốn sách sờn gáy của Lưu vào tay Huyền, mảnh giấy “Thứ Bảy” vẫn nằm giữa trang. Trong phòng khách, thợ may trải gấm đỏ rượu đo áo cưới, kéo cắt đều đều như không ai vừa ra đi. Hoa cưới ngọt đến ngạt. Huyền ôm sách, mắt sưng không còn khóc, như ngồi giữa đám tang không ai thừa nhận. Người ta đo áo cho cô, không ai đo nỗi đau của cô. Lễ giáo chỉ cần cô ngoan, không cần cô sống.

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
  > Họ nhìn em... hay nhìn cái áo, cái nhẫn anh vừa khoe? Em cười không nổi.

- **T158 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Khách cười, tưởng cô dâu đùa. Huyền cũng cười gượng, tay nắm chặt chiếc nhẫn rộng. Kim vẫn giữ cổ tay cô, quay sang nâng ly với khách. Áo gấm đỏ, tóc xõa, cả phòng nhìn cô; cô chỉ muốn ngồi xuống đâu đó khuất mắt.

- **T159 · KHÁCH · nghỉ 0,65 s**
  > Đẹp đôi quá! Cô dâu xinh, chú rể tham tá, có ô tô riêng, nhà riêng, răng vàng sáng cả bàn tiệc. Ông phán gả con vào chỗ tử tế rồi.

- **T160 · CHA HUYỀN · nghỉ 0,65 s**
  > Nhà tôi gả con là phải chọn chỗ tử tế. Cậu Kim có chức, có xe, có nhà, sau này con Huyền chỉ việc hưởng phúc.

- **T161 · NGƯỜI DẪN · nghỉ 0,75 s**
  > Cha Huyền đã xem kỹ chức, xe và nhà của Kim. Ông chỉ không hỏi con gái mình một câu: con có muốn không?

[HÌNH/ÂM — KHÔNG ĐỌC: Cận nhẫn cưới rộng trượt trên ngón tay Huyền, mẹ nắm tay cô giữ nhẫn | AMB: tiệc cưới xa dần, khách cười nói | FOLEY: nhẫn chạm thành ly, vải áo gấm sột soạt]

- **T162 · MẸ HUYỀN · nghỉ 0,45 s**
  > Nắm tay lại kẻo nhẫn rơi con ạ. Về nhà chồng, cái gì không vừa cũng phải nhẫn nhịn cho vừa.

- **T163 · HUYỀN · nghỉ 0,45 s**
  > Mẹ ơi, ngày cưới cha, mẹ có cười không?

- **T164 · MẸ HUYỀN · nghỉ 0,35 s**
  > Mẹ không nhớ nữa. Lâu quá rồi.

- **T165 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Người ta đã đo áo gấm, sính lễ và thể thống. Chỉ chiếc nhẫn trên tay Huyền là không ai đo cho vừa. Một sơ suất nhỏ trong cuộc hôn nhân được tính toán rất kỹ.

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
  > Kim biết áo nào làm vợ đẹp, cười sao khách vui. Cô thích gì, anh chưa hỏi.

[HÌNH/ÂM — KHÔNG ĐỌC: Đêm tân hôn, Huyền ngồi trước gương tháo trang sức, áo gấm đỏ rượu nới cổ, tóc xõa; đáy rương mở hé: áo trắng gấp, đôi vòng và kiềng hồi môn, sách của Lưu và nhật ký giấu dưới lớp vải | AMB: room tone phòng ngủ nhà Kim, tiệc cưới xa dần ngoài phố, đồng hồ phòng khách vọng vào | FOLEY: trang sức đặt lên bàn từng món, nhẫn cưới rộng chạm mặt gỗ, nắp rương mở khẽ, vải áo trắng sột soạt]

- **T171 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Đêm tân hôn, Huyền tháo trang sức trước gương. Đáy rương mẹ gấp áo trắng thơm mùi long não, đặt cạnh đôi vòng và cái kiềng hồi môn cha mẹ trao ngày cưới. Huyền giấu sách của Lưu và cuốn nhật ký xuống dưới. Kim chưa từng nhìn thấy mấy thứ ấy.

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
  > Cha Huyền duyệt kỹ chức, xe và nhà của Kim, chỉ quên sức khỏe chú rể. Kim tự hào vì bác sĩ dặn kiêng thì kiêng. Trong đầu anh, đàn ông mắc bệnh mà chịu nghe lời bác sĩ đã là người chồng có đạo đức. Huyền lấy chồng mới biết đạo đức cũng có loại cần đơn thuốc.

[HÌNH/ÂM — KHÔNG ĐỌC: Kim bước lại sau lưng Huyền, đặt tay lên vai cô, cúi gần tai; Huyền cứng người trước gương | AMB: room tone phòng ngủ, tiếng thở Kim nặng mùi rượu | FOLEY: vải vét cọ áo gấm, ghế trang điểm kêu khẽ]

- **T178 · KIM · nghỉ 0,45 s**
  > Nhưng anh nhớ vợ anh lắm. Kiêng thì kiêng, ôm một lát chắc không sao.

- **T179 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Rồi đêm nào cũng thế. Kim ôm Huyền, khêu dậy ham muốn của vợ, nhớ bác sĩ dặn kiêng bệnh phong tình, rồi quay lưng ngáy. Huyền vừa ghê mùi rượu, bệnh tật, vừa xấu hổ vì cơ thể vẫn muốn được ôm tiếp. Cô không xấu hổ vì ham muốn, mà vì nó bị người mình không yêu đánh thức rồi bỏ mặc giữa chừng, như món đồ hứng lên nghịch một lát rồi chán. Lễ giáo dạy cô khao khát là hư. Nằm nghe chồng ngáy, cô tự hỏi: vậy kẻ khêu dậy nó rồi bỏ mặc sao lại là chồng tử tế?

[HÌNH/ÂM — KHÔNG ĐỌC: Kim nằm quay lưng ngáy đều; Huyền ngồi trước gương tóc rối nhẹ, son phai một nửa, tay nắm chặt nhẫn rộng | AMB: room tone phòng ngủ, tiếng ngáy Kim, xe kéo xa ngoài phố | FOLEY: nệm giường lún xuống, nhẫn trượt qua khớp ngón tay, rương hồi môn khép lại rất khẽ | LẶNG: không nhạc]

- **T180 · HUYỀN · nghỉ 0,45 s**
  > Anh Kim, nếu em không đẹp nữa, anh còn cưới em không?

- **T181 · NGƯỜI DẪN · nghỉ 1,40 s**
  > Không ai trả lời Huyền. Mấy hôm sau cô đau đầu, bỏ cơm. Kim sai nấu cháo hành, tự bưng lên, đắp chăn vụng đến che cả mặt; Huyền bật cười, lòng mềm đi một lúc. Sáng sau anh lại giao việc: tối tiếp khách quan trọng, mặc áo ôm eo, cười nhiều, người này gật đầu thì mối làm ăn thành. Cô không biết nên nhớ bát cháo hay câu dặn ấy. Vị khách sắp tới là Tân.

[HÌNH/ÂM — KHÔNG ĐỌC: Đêm Huyền đau đầu bỏ cơm, Kim tự bưng bát cháo hành, đắp chăn vụng che cả mặt cô, Huyền bật cười; cắt sang sáng hôm sau Kim giao việc tiếp khách, Huyền trước gương chỉnh tóc, còi ô tô ngoài cổng | AMB: room tone phòng ngủ đêm chuyển sang nhà Kim buổi sáng, phố Hà Nội | FOLEY: bát cháo chạm bàn, chăn kéo vụng, ly tiệc cưới dọn xa, còi ô tô | J/L-CUT: còi ô tô kéo sang trường đua cảnh 10]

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
  > Huyền nghe kỹ một mục trong lời giới thiệu: Tân lấy vợ năm mười tám tuổi, đã bỏ vợ, sống một mình hưởng lạc thú. Kim gọi thế là sung sướng. Huyền, người bị chồng khêu dậy rồi bỏ mặc mỗi đêm, nghe khác hẳn.

[HÌNH/ÂM — KHÔNG ĐỌC: Ô tô Tân phóng nhanh trong thành phố, Huyền ngồi sau nắm chặt tay vịn tóc bay, Kim ngồi cạnh cười khoái chí | AMB: động cơ ô tô, còi xe, phố Hà Nội, tàu điện leng keng | FOLEY: bánh xe rít nhẹ khi vào cua, vải áo dài bay trong gió, Huyền thở gấp rồi bật cười]

- **T186 · HUYỀN · nghỉ 0,45 s**
  > Ngồi nhờ xe anh Tân mà về đến nhà mới biết mình còn sống đây.

- **T187 · TÂN · nghỉ 0,65 s**
  > Nếu không để đi nhanh thì dùng xe hơi làm gì, thưa chị? Tuy vậy tôi luôn rất cẩn thận. Nhất là khi trên xe có người đẹp.

- **T188 · KIM · nghỉ 0,65 s**
  > Anh vào chơi một lát đã. Bạn cũ với nhau, sao lại thế? Huyền, pha chè, lấy thuốc mời anh Tân đi. Tiếp khách cho ra dáng phu nhân vào.

[HÌNH/ÂM — KHÔNG ĐỌC: Phòng khách nhà Kim, Huyền pha chè sen tay hơi run khi đưa tách cho Tân, Kim bàn cá ngựa không nhìn vợ | AMB: room tone nhà Kim, phố ngoài cổng, ô tô Tân nguội máy | FOLEY: tách chè chạm đĩa, bao diêm mở, thuốc lá rút ra]

- **T189 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Đêm hôm ấy, Kim lại khêu dậy rồi bỏ mặc vợ. Huyền nằm cạnh chồng mà tưởng tượng đó là Tân, xấu hổ vì ý nghĩ ấy, nhưng không xua nó đi được.

[HÌNH/ÂM — KHÔNG ĐỌC: Phòng ngủ tối, Kim ngáy quay lưng, Huyền mở mắt nhìn trần nhà, tay nắm nhẫn rộng | AMB: room tone phòng ngủ, đồng hồ gõ mười hai tiếng xa, phố đêm | FOLEY: tiếng ngáy Kim, chăn kéo lên, nhẫn chạm thành giường khẽ | LẶNG: giữ room tone sau tiếng đồng hồ]

- **T190 · HUYỀN · nghỉ 0,35 s**
  > Mình hỏng thật rồi sao?

- **T191 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Chủ nhật sau, Kim về quê. Tân đem xe đến đón hai vợ chồng, không biết Kim vắng nhà, bắt gặp Huyền trước tủ gương trong áo cánh mỏng, tóc xõa xuống lưng. Cô biết hắn nhìn, cố tình dềnh dàng vài giây. Ở nhà, Kim chỉ nhìn xem vợ có làm anh nở mặt không. Tân nhìn lâu đến mức cô phải quay đi trước.

[HÌNH/ÂM — KHÔNG ĐỌC: Phòng ngủ sáng chủ nhật, tủ gương mở, Huyền quay lưng phía cửa áo cánh mỏng tóc xõa, Tân đứng sững ở ngưỡng cửa mũ cầm trong tay | AMB: nhà Kim buổi sáng, chim ngoài sân, ô tô Tân nổ máy xa ngoài cổng | FOLEY: cửa tủ gương mở khẽ, vải áo dài rút khỏi móc, bước chân Tân dừng trên gạch hoa]

- **T192 · TÂN · nghỉ 0,35 s**
  > Bẩm... thế ra anh Kim không có nhà?

- **T193 · HUYỀN · nghỉ 0,45 s**
  > Vâng, nhà em có việc vội về quê, bảo em xin lỗi anh. Anh ngồi chơi xơi nước đã.

- **T194 · TÂN · nghỉ 0,45 s**
  > Thôi, chị cho phép... Tôi đi một mình vậy.

[HÌNH/ÂM — KHÔNG ĐỌC: Tân lùi ra cửa mắt vẫn không rời Huyền; Huyền khoác áo dài lên vai chậm, quay lại son đỏ mắt sáng | AMB: room tone, ô tô ngoài cổng | FOLEY: vải áo dài sột soạt, cửa phòng khép, động cơ ô tô xa dần]

- **T195 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Tân đi rồi, Huyền vừa vui vừa xấu hổ. Chiều ấy cô soi gương hai lần, tự mắng mình, rồi lại nhớ ánh mắt hắn ở ngưỡng cửa.

[HÌNH/ÂM — KHÔNG ĐỌC: Bàn ăn nhà Kim buổi tối, Kim vừa ăn vừa lầu nhầu, Huyền đối diện đũa dừng giữa chừng | AMB: room tone phòng ăn, phố tối ngoài cổng | FOLEY: chén đũa chạm nhau, ghế dịch mạnh, ly nước đặt xuống bàn]

- **T196 · KIM · nghỉ 0,65 s**
  > Mợ như thế thì khỉ thật. Người ta lịch sự, đem xe hơi đến đón tôi, tôi đã nhận lời trước, mà mợ tiếp đãi nhạt nhẽo thế à? Chó cũng không nhịn được.

- **T197 · HUYỀN · nghỉ 0,45 s**
  > Anh không có nhà thì em làm thế nào? Người ta chưa thân, em giữ ý là phải chứ.

- **T198 · KIM · nghỉ 0,75 s**
  > Thì mợ cứ tiếp người ta mặn mà hơn nữa thì đã sao? Mợ là nhà quê đấy à? Mợ ngu đần xưa nay à? Bạn học cũ của tôi, mợ nghe ra chưa? Sống đời mới, Âu hóa, mà không biết tiếp bạn chồng cho lịch sự thì phí cả hai tiếng tân thời.

- **T199 · HUYỀN · nghỉ 0,45 s**
  > Em tiếp mặn mà hơn, nhỡ người ta hiểu lầm thì sao?

- **T200 · KIM · nghỉ 0,65 s**
  > Ai hiểu lầm? Tôi là chồng mợ, tôi còn không hiểu lầm, thiên hạ lấy quyền gì mà hiểu lầm? Đến đâu là việc của mợ. Đừng làm anh mất mặt. Tân là thần tài của nhà này, mối làm ăn của anh nằm trong tay anh ấy. Mợ tiếp cho chu đáo, nhà mình mới phất lên được.

[HÌNH/ÂM — KHÔNG ĐỌC: Huyền cúi xuống chén cơm giấu nụ cười rất nhỏ, Kim vẫn ăn không thấy vợ vừa được chồng cấp phép tự do | AMB: room tone phòng ăn, đồng hồ xa | FOLEY: đũa gắp rau, chén chạm đĩa, tiếng thở dài của Huyền rất khẽ]

- **T201 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Huyền cúi mặt, trong bụng nhẹ hẳn. Từ lần sau Tân đến, cô tiếp hắn thân mật hơn, chồng còn khen văn minh. Một buổi, Kim sai người hầu dọn đáy rương lấy chỗ để áo mới; sách sờn gáy của Lưu và cuốn nhật ký bị mang xuống phòng khách, Kim bảo đồ cũ thì bỏ đi. Tân cúi nhặt, không mở một trang, đặt lại vào tay Huyền: “Đồ của chị nhà, giữ lâu thế chắc quý.” Kim cười, tưởng bạn lịch sự. Huyền ôm sách, nhớ mãi hắn không lật trang nào. Tân ra về, không đòi cô cảm ơn, không hẹn gặp riêng.

[HÌNH/ÂM — KHÔNG ĐỌC: Montage nhiều buổi chiều phòng khách nhà Kim, Tân đến ăn cơm mời tiệc, Huyền tiếp thân mật, Kim khen vợ trước khách; một buổi người hầu mang sách sờn gáy của Lưu và nhật ký từ đáy rương xuống, Kim xua tay bảo bỏ, Tân cúi nhặt không mở trang nào, đặt lại vào tay Huyền rồi cáo lui | AMB: phòng khách tiếp khách, ly rượu, nhạc khiêu vũ xa, phố ngoài cổng | FOLEY: tách chè, ly chạm nhau, sách cũ chạm tay, cửa mở, ô tô Tân xa dần]

- **T202 · KIM · nghỉ 0,45 s**
  > Tốt lắm, thế mới phải. Tu es devenue très femme du monde. Vợ anh giờ ra dáng phu nhân tân thời rồi.

- **T203 · TÂN · nghỉ 0,75 s**
  > Chị xét đoán tôi nhầm cả. Tôi chưa lấy vợ nữa vì quan niệm ái tình khác thiên hạ. Mục đích của ái tình không phải hôn sự. Bao nhiêu người say mê nhau, cưới nhau rồi chán nhau. Hôn nhân làm hại ái tình. Thà không lấy nhau, cứ mãi khổ vì nhau, nghĩa là yêu nhau.

- **T204 · HUYỀN · nghỉ 0,45 s**
  > Anh nghĩ thế thì còn ai dám yêu anh nữa? Mà hôm ấy... sao anh không mở sách của em?

- **T205 · TÂN · nghỉ 0,75 s**
  > Vì nó không phải của tôi. Còn lấy vợ... tôi có tiền, gia thế, học thức mà chẳng vui. Cái thiếu là lòng yêu. Người mình muốn yêu lại không được yêu mình. Hiểu nhau đâu dễ như thiên hạ tưởng.

[HÌNH/ÂM — KHÔNG ĐỌC: Tân bắt tay Huyền cáo lui, giữ tay cô lâu hơn phép lịch sự, Huyền không rút lại mắt nhìn xuống mũi giày | AMB: room tone phòng khách, ô tô Tân ngoài cổng nổ máy | FOLEY: vải áo lụa sột soạt, cửa mở, động cơ xe ran lên]

- **T206 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Sau buổi ấy Tân đến luôn, mời tiệc luôn. Kim chỉ thấy vợ tiếp bạn thân mật và mối làm ăn đang đẹp dần.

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
  > Huyền cãi một câu cho phải phép, trong bụng sướng mê tơi. Sáng mai ô tô ấy đưa vợ lên Tam Thanh, bà Hội ngủ gật dưới gốc cây, Tân cầm tay cô nói: tôi yêu Huyền mất rồi.

[HÌNH/ÂM — KHÔNG ĐỌC: Huyền nhìn Kim rồi nhìn Tân, Kim cười tự hào, ô tô ngoài cổng nổ máy J-cut sang đường Lạng Sơn | AMB: room tone nhà Kim chuyển sang động cơ ô tô và gió đường rừng | FOLEY: ly rượu đặt xuống, then cổng mở, bánh xe lăn trên đường]

---

## Cảnh 11 — Picnic đồi cỏ và chiếc xe bên cánh đồng

[HÌNH/ÂM — KHÔNG ĐỌC: Ô tô Tân trên đường Lạng Sơn, bà Hội ngủ gật cạnh Huyền, rồi picnic đồi cỏ Tam Thanh: khăn trải cỏ, đồ hộp, chai rượu đỏ, bà Hội nằm nghiêng ngủ dưới gốc cây | AMB: gió đồi cỏ, chim xa, động cơ ô tô nguội dần, suối xa | FOLEY: ly rượu chạm nhau, vải khăn picnic lay trong gió, giày cao gót bước trên cỏ mềm]

- **T212 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Sáng hôm sau, Tân lái xe đưa Huyền và bà Hội đi Tam Thanh. Bà Hội ngủ gật trên xe, tới đồi cỏ lại nằm ngủ dưới gốc cây sau bữa picnic. Có mặt để Kim yên tâm, rồi ngủ để hai người kia được riêng.

- **T213 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Huyền và Tân đi riêng tới một hòn đá nhìn xuống thung lũng. Hắn cầm tay cô, hôn cô rất lâu. Huyền biết thế là sai với Kim, nhưng vẫn không rút tay lại.

[HÌNH/ÂM — KHÔNG ĐỌC: Bóng hai người trên hòn đá, bà Hội vẫn ngủ xa dưới gốc cây, ô tô đỗ bên đường thuộc địa | AMB: gió rừng, suối xa, chim gọi nhau | FOLEY: vải áo cọ nhau, hơi thở gần, cỏ mềm dưới giày]

- **T214 · HUYỀN · nghỉ 0,35 s**
  > Anh Tân, mình đang làm gì thế này?

- **T215 · TÂN · nghỉ 0,65 s**
  > Làm điều Kim không biết làm với em. Nhìn em như một người đàn bà, và muốn em như một người đàn bà.

[HÌNH/ÂM — KHÔNG ĐỌC: Montage nhiều đêm ô tô đỗ bên vệ đường thuộc địa cách Hà Nội năm cây số, cánh đồng mênh mông, cây gạo đứng lặng dưới trăng, trong xe đèn nhỏ xanh mờ, cửa kính phủ hơi nước, bóng hai người gần lại sau kính mờ, không tả trực diện | AMB: cánh đồng đêm, dế kêu, gió qua lúa, ô tô xa rất thưa | FOLEY: cửa xe khép khẽ, da ghế cọ nhau, vải lụa sột soạt, hơi thở gần | LẶNG: giữ tiếng dế và gió đồng sau lời dẫn]

- **T216 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Sau chuyến Lạng Sơn, ô tô của Tân thành căn phòng kín đáo nhất Hà Nội. Nhiều đêm hắn đỗ bên vệ đường thuộc địa, cánh đồng mênh mông, cây gạo đứng lặng dưới trăng, đèn nhỏ xanh mờ, kính phủ hơi nước. Ánh đèn lướt trên cổ Huyền, tóc đen trượt xuống một bên, áo dài mỏng đã nới cổ; son cô lem lên cổ áo vét trắng, vòng tay qua cổ hắn, hơi thở quyện mùi da ghế và cỏ đêm. Chuyện trong xe không còn dừng ở nụ hôn. Huyền biết mình phản bội chồng, cũng biết lần đầu sau Lưu có người muốn cô đến cùng, không khêu dậy rồi quay lưng như Kim.

- **T217 · TÂN · nghỉ 0,65 s**
  > Ngày mười lăm này, năm giờ sáng, em ra ga Hàng Cỏ. Anh lấy hai vé vào Sài Gòn, từ đó mình sang Pháp. Đeo vòng ngọc anh tặng, anh sẽ nhận ra em giữa sân ga.

- **T218 · HUYỀN · nghỉ 0,65 s**
  > Anh hứa thật không? Hôm anh trả sách, anh không mở một trang, em tin anh vì thế. Nhưng hứa trong xe tối thì khác.

- **T219 · TÂN · nghỉ 0,65 s**
  > Anh sẽ viết thư, ghi rõ ngày, ga, giờ. Anh đã dặn người quen ở Hải Phòng giữ một phòng đêm mười lăm, xuống tàu có chỗ nghỉ rồi mới tính vé Sài Gòn. Vòng ngọc để anh nhận ra em. Thế đủ thật chưa?

[HÌNH/ÂM — KHÔNG ĐỌC: Tân đeo vòng ngọc vào cổ tay Huyền trong ánh đèn xanh mờ, vòng ngọc lạnh trên cổ tay đang nóng, son đỏ còn lem trên cổ áo hắn | AMB: cánh đồng đêm, dế kêu, gió qua cây gạo | FOLEY: vòng ngọc chạm khẽ vào đồng hồ tay Tân, khóa cửa xe bấm lại, động cơ nổ máy]

- **T220 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Xe về Hà Nội, Huyền tóc rối, son phai một nửa, tay nắm vòng ngọc lạnh. Cô biết Tân trăng hoa, đã bỏ vợ, nói hôn nhân hại ái tình. Nhưng hắn từng trả sách không mở một trang, nay hứa có ngày, ga, giờ, cả phòng nghỉ ở Hải Phòng. Cô tự nhủ với người khác hắn thế, với mình chắc khác. Tân chưa hỏi cô buồn như Lưu; được giữ bí mật và được muốn đến cùng, cô dễ nhầm với được yêu.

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
  > Kim đọc thư lần đầu ngay buổi sáng ấy. Thư Tân ghi ngày mười lăm, năm giờ sáng, ga Hàng Cỏ, hai vé vào Sài Gòn nối chuyến sang Pháp, người quen ở Hải Phòng đã giữ phòng một đêm, dặn Huyền mang áo trắng, nhật ký, đeo vòng ngọc để hắn nhận ra, đừng để Kim biết. Chỉ một lá thư, một người hầu làm đúng lệnh, và người chồng đọc lời hẹn trước khi vợ chạm vào phong bì.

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
  > Anh bảo em tiếp anh ấy cho chu đáo... em nghe lời anh, rồi em... không, phần sau là em. Em biết anh Tân không phải người chỉ có mình em. Câu anh ấy nói em là người đầu tiên, em cũng nửa tin nửa không. Vậy mà em vẫn giữ hẹn. Em không đổ hết cho anh được.

- **T230 · HUYỀN · nghỉ 0,75 s**
  > Ở nhà, anh chỉ nhìn xem em có làm anh nở mặt không. Anh Tân nhìn em... khác. Em muốn có người muốn em thật. Em cũng giận anh, muốn anh mất mặt một lần xem sao. Rồi em tự bảo ra ga là còn đường đi. Em nói thế thôi, chứ lúc ấy em có hiểu hết mình đâu.

[HÌNH/ÂM — KHÔNG ĐỌC: Kim đứng dậy, thư và nhẫn cưới rộng trên bàn, Huyền đứng đối diện không cúi đầu | AMB: room tone phòng khách, phố ngoài cổng xa | FOLEY: ghế đẩy ra sau, giấy thư đặt xuống bàn]

- **T231 · KIM · nghỉ 0,75 s**
  > Mợ tưởng tôi chỉ giận mất mặt à? Khoe vợ, nịnh Tân vì mối làm ăn, tôi có làm. Nhưng tôi cũng tưởng cưới rồi vợ sẽ ở lại. Đêm mợ đau đầu bỏ cơm, tôi bưng cháo hành lên, đắp chăn vụng che cả mặt, mợ còn cười. Tôi nghĩ nhà này, xe này, tôi kiêng bệnh ngoan thế là đủ tốt rồi. Giờ hắn hẹn mợ ra ga, cả phố cười, mối làm ăn tan. Vợ không thương tôi, tôi còn chịu được. Bị vợ với bạn cùng lừa thì không.

- **T232 · HUYỀN · nghỉ 0,45 s**
  > Anh giận vì mất em... hay vì người ta sắp cười anh? Đêm em đau đầu, anh bưng cháo lên, em nhớ chứ. Nhưng anh cũng bảo em tiếp anh ấy mặn mà hơn nữa. Anh nói thật đi.

- **T233 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Kim không nói được. Anh đã mở cửa, bảo vợ tiếp bạn cho chu đáo; Huyền biết Tân trăng hoa vẫn giữ hẹn; Tân trả sách không đọc, hứa có ngày giờ, phòng nghỉ, rồi để cô đeo vòng ngọc tự chịu trận. Không ai vô tội, nhưng tội không chia đều.

[HÌNH/ÂM — KHÔNG ĐỌC: Kim chỉ tay về phía cầu thang xuống bếp, người hầu đứng lặng ngoài cửa | AMB: room tone nhà Kim, bếp xa dưới nhà | FOLEY: chìa khóa phòng lầu đặt lên bàn, ghế dịch]

- **T234 · KIM · nghỉ 0,65 s**
  > Từ hôm nay mợ xuống bếp ở. Áo gấm, trang sức, phòng lầu, tôi thu lại hết. Tôi chưa đuổi mợ đi vì không muốn thiên hạ cười thêm. Nhưng nhà này không còn bà tham tá nữa.

[HÌNH/ÂM — KHÔNG ĐỌC: Huyền tháo nhẫn cưới rộng đặt cạnh lá thư trên bàn | AMB: room tone phòng khách lặng | FOLEY: nhẫn chạm mặt bàn gỗ, giấy thư sột soạt]

- **T235 · HUYỀN · nghỉ 0,45 s**
  > Nhẫn này từ ngày cưới đã không vừa. Anh giữ mà sửa cho người sau. Nhớ đo kỹ hơn.

[HÌNH/ÂM — KHÔNG ĐỌC: Phòng lầu, áo gấm và trang sức để riêng một bên, Huyền mở đáy rương lấy áo trắng, đôi vòng và kiềng hồi môn, giày cao gót mòn gót, khăn tay tiền, sách của Lưu, nhật ký; Kim đứng ở cửa | AMB: room tone phòng lầu, phố ngoài cửa sổ xa | FOLEY: nắp rương mở, vải áo trắng sột soạt, vòng hồi môn chạm nhau, sách đặt vào rương]

- **T236 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Trên phòng lầu, Huyền để áo gấm và trang sức cưới riêng một bên, mở đáy rương. Kim bảo rương phải ở lại, xuống bếp thì tay không.

- **T237 · HUYỀN · nghỉ 0,75 s**
  > Áo trắng mẹ gói, đôi vòng cái kiềng hồi môn của cha mẹ cho em, giày đầu tiên em tự mua, khăn tay tiền mừng tuổi, sách của em trước khi vào nhà anh, nhật ký của em. Anh mua đám cưới, áo gấm, tiếng cười trước khách. Mấy thứ đáy rương này anh chưa từng mua.

[HÌNH/ÂM — KHÔNG ĐỌC: Huyền tháo vòng ngọc gói vào khăn tay đặt vào rương, khóa rương, tự kéo rương qua mặt Kim xuống cầu thang bếp | AMB: room tone nhà Kim, bếp dưới nhà, phố xa | FOLEY: vòng ngọc chạm khăn tay, khóa rương bấm, bánh rương lăn trên gạch, cầu thang gỗ kêu]

- **T238 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Huyền tháo vòng ngọc, gói cùng số tiền còn lại, đặt vào rương rồi khóa lại. Cô tự kéo rương qua mặt Kim xuống bếp, không nhờ người hầu, không khóc. Trên lầu, Kim cầm lá thư và chiếc nhẫn cưới rộng.

- **T239 · KIM · nghỉ 0,45 s**
  > Ngày mười lăm mà mợ ra ga thì đừng mong quay lại nhà này nữa.

- **T240 · HUYỀN · nghỉ 0,45 s**
  > Em biết. Vì thế em phải tự quyết mình ra ga để làm gì.

- **T241 · NGƯỜI DẪN · nghỉ 1,60 s**
  > Ngày mười lăm còn ba ngày. Thư đã bị đọc, Huyền đã bị giáng xuống bếp. Cô chưa biết mình sẽ ra ga để đi cùng Tân, hay để hỏi hắn lời hứa ấy đáng giá bao nhiêu.

[HÌNH/ÂM — KHÔNG ĐỌC: Xó bếp tối, Huyền ngồi cạnh rương khóa, trên lầu tiếng Kim đi lại xa; cắt sang ga Hàng Cỏ năm giờ sáng ba ngày sau | AMB: room tone bếp đêm chuyển J-cut sang ga tàu buổi sớm, còi xa, hành khách | FOLEY: khóa rương chạm tay, bánh rương lăn xa dần]

---

## Cảnh 13 — Ngày mười lăm và chuyến tàu vào Nam

[HÌNH/ÂM — KHÔNG ĐỌC: Ga Hàng Cỏ năm giờ sáng, Huyền kéo rương, vòng ngọc trên cổ tay; Tân tới muộn với hành lý, một vé tàu kẹp trong tay, tránh nhìn rương của cô; hộp hai nhẫn kim cương đặt lên bàn ga. Cắt mưa đêm: Huyền đứng trước cổng nhà cha, tay giơ lên rồi hạ xuống, mẹ khóc sau khe cửa, then cổng không mở. Phòng trọ gần ga, tờ báo ảnh Tân chấm thi hoa hậu. Tiệm cầm đồ: đôi vòng và kiềng hồi môn đặt lên cân, Huyền giữ tay trên kiềng một nhịp rồi buông. Tàu vào Nam chuyển bánh | AMB: ga tàu buổi sớm, mưa phố đêm, room tone phòng trọ, tiệm cầm đồ yên tĩnh, tàu rời ga | FOLEY: bánh rương lăn, vé tàu gấp lại, hộp nhẫn chạm bàn, then cổng không nhúc nhích, giấy báo mở, vòng hồi môn chạm mặt cân, tiền giấy đếm, còi tàu xa]

- **T242 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Ngày mười lăm, năm giờ sáng, Huyền kéo rương ra ga Hàng Cỏ, vòng ngọc lạnh trên cổ tay. Tân tới muộn, hành lý chất sẵn, chỉ một vé đi Hải Phòng kẹp trong tay. Huyền hỏi: “Vé của em đâu? Phòng ở Hải Phòng anh nói giữ cho hai đứa mà?” Hắn tránh mắt cô: “Anh đi trước thu xếp. Em về tạm nhà Kim ít hôm.” Cô nhắc thư hắn viết hai vé, ngày, ga, giờ rõ ràng. Tân cười gượng, nói say tình nên hứa bừa, hôn nhân làm hại ái tình, hắn lúc nào cũng có dăm bảy nhân tình. Rồi hắn đặt hai nhẫn kim cương lên bàn, nhẹ như trả tiền một bữa ăn.

- **T243 · HUYỀN · nghỉ 0,65 s**
  > Anh cất đi. Em không lấy tiền để anh đi cho yên. Hôm ấy anh trả sách em, không mở một trang, em tưởng mình khác. Phòng Hải Phòng anh giữ cho một mình anh. Ra sân ga, anh cũng chỉ còn một vé.

- **T244 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Cả ngày Huyền ngồi phòng đợi ga, rương dưới chân, nhìn hết chuyến tàu này đến chuyến khác rời bến. Về nhà Kim ban ngày, cả phố sẽ thấy vợ tham tá kéo rương theo bạn chồng rồi bị bỏ lại; về nhà cha, cổng chưa chắc mở. Cô đợi đêm mưa, túi còn mấy hào, mới vòng cửa bếp vào nhà Kim, bị ép ký thú tội đem tiền chồng tiêu hoang với nhân tình, để hắn giữ mặt và mối làm ăn. Sáng sau cô kéo rương tới cổng nhà cha. Gọi một tiếng “mẹ ơi” rồi thôi. Sau khe cửa, mẹ khóc: “Huyền đấy à? Cha con còn giận...” Then cổng không mở. Tiếng khóc nhỏ dần. Cô tự kéo rương đi. Ở phòng trọ gần ga, tiền khăn tay vơi dần. Cô mang vòng ngọc đi cầm lấy tiền phòng; chủ tiệm bảo không giấy tờ, không chắc ngọc thật, chỉ trả mấy đồng. Cô đeo lại: bán rẻ đi, Tân càng dễ chối lời hứa ở ga.

- **T245 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Ít lâu sau, báo đăng ảnh Tân chấm thi hoa hậu ở Sài Gòn, được tung hô là nhà đạo đức trọng phụ nữ. Hóa ra hắn chưa sang Pháp. Huyền gấp tờ báo làm tư, nhét vào rương, không khóc.

- **T246 · HUYỀN · nghỉ 0,75 s**
  > Anh chưa đi. Anh còn ngồi chấm hoa hậu, để người ta khen anh trọng phụ nữ. Được. Em vào Sài Gòn hỏi anh trước mặt người ta: lời hứa ở ga, anh trả bằng hai chiếc nhẫn này thật à? Em không níu anh đâu.

- **T247 · NGƯỜI DẪN · nghỉ 1,40 s**
  > Ở tiệm cầm đồ, chủ tiệm đặt đôi vòng và cái kiềng hồi môn lên cân, trả giá thấp hơn Huyền tưởng. Cô giữ tay trên chiếc kiềng mẹ gói ngày cưới một nhịp, rồi buông ra: “Bán.” Tiền đủ vé vào Sài Gòn, mười ngày phòng trọ rẻ và cơm dè sẻn nếu không ốm, không bị lừa. Khăn tay từng đựng phần lớn tiền trốn với Lưu, nay rỗng, cô gấp lại cất vào rương. Tàu chuyển bánh lúc trời chưa sáng. Mười ngày ngắn hơn lời hứa ở ga, tiền trong túi cạn nhanh hơn cô tưởng.

[HÌNH/ÂM — KHÔNG ĐỌC: Tàu vào Nam rời ga, Hà Nội lùi sau cửa sổ, Huyền ôm rương, khăn tay rỗng gấp trong túi áo | AMB: tàu chạy, bánh sắt tăng tốc, gió qua cửa sổ toa | FOLEY: còi tàu xa, rương chạm thành ghế, giấy vé gấp lại | J/L-CUT: tiếng tàu kéo sang phố Sài Gòn mưa rào cảnh 14]

---

## Cảnh 14 — Mười ngày ở Sài Gòn và cuốn sổ nợ tên Hồng

[HÌNH/ÂM — KHÔNG ĐỌC: Montage Sài Gòn mười ngày: Huyền kéo rương hỏi khách sạn hoa hậu, tòa báo, rạp hát; lịch phòng trọ gạch từng ngày; túi tiền nhẹ dần; cửa sổ gác hai tấm rèm bị bàn tay kéo sập; mưa Sài Gòn, phố đèn vàng, xích lô | AMB: phố Sài Gòn, mưa rào, khách sạn đông khách, tòa báo máy in xa, tàu điện | FOLEY: bánh rương trên vỉa hè ướt, giấy báo lật, đồng xu đếm ít dần, rèm cửa sổ kéo sập, cửa khách sạn đóng]

- **T248 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Vào Sài Gòn, Huyền hỏi khách sạn ban giám khảo hoa hậu, người ta bảo ông Tân rời đi hôm qua; đến tòa báo, ảnh đã chụp mấy hôm, không ai biết hắn đi đâu. Một buổi chiều cô lần ra nhà Tân ở tạm, nhắn có người từ Hà Nội vào đợi. Người hầu nói ông chủ đi vắng; trên cửa sổ gác hai, một bàn tay vội kéo sập rèm. Mười ngày tiền phòng và cơm dè sẻn cạn nhanh: ngày thứ ba còn một nửa, ngày thứ sáu chỉ đủ cháo, ngày thứ tám chủ trọ đòi tiền trước, ngày thứ mười Huyền sốt trong phòng trọ thường, túi không còn đồng trả tiền buồng. Chủ trọ dọa sáng mai dọn rương ra sân. Dãy phòng sau sân cùng khu là chỗ một bà chủ thuê cho gái tiếp khách; nghe chủ trọ chửi, bà sang xem.

[HÌNH/ÂM — KHÔNG ĐỌC: Phòng trọ rẻ Sài Gòn, Huyền sốt trên giường sắt áo dài sờn tóc rối, rương dưới gầm giường; bà chủ Sài Gòn khoảng bốn mươi lăm tuổi áo đen mặt bình thường sắc sảo bưng cơm nóng vào, sổ nợ kẹp nách | AMB: room tone phòng trọ, mưa Sài Gòn ngoài cửa sổ, phố xa | FOLEY: bát cơm nóng đặt xuống bàn, thìa chạm bát, sổ nợ mở ra, bút chì ghi từng dòng]

- **T249 · BÀ CHỦ SÀI GÒN · nghỉ 0,65 s**
  > Cháu đói thì ăn đi đã. Tôi vừa ứng tiền buồng cũ cho chủ trọ, bát cơm với thuốc này tôi cũng ứng, tiền tính sau. Tôi thuê dãy phòng sau sân cho các cô tiếp khách; cháu chưa phải vào đó ngay, nhưng nợ thì phải có cách trả.

- **T250 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Huyền ăn rất nhanh rồi xấu hổ chậm lại. Cơm nóng ngon vì cô đói và sốt ba hôm; bà chủ để cháo nóng bên giường, nhớ cô hay đau đầu khi mưa. Tình người có thật, nhưng luôn nằm trong sổ tính toán. Khi sốt hạ, bà tính thật: tiền buồng cũ ứng trả chủ trọ, ba hôm phòng dãy sau, cơm cháo, thuốc men, áo dài mới, phấn son, giày cao gót. Tổng ba mươi tám đồng ghi bút chì vào sổ nợ. Bà là chủ dãy sau: cơm nóng thật, sổ nợ cũng thật. Mỗi ngày cộng phòng và cơm; khách trả bao nhiêu bà giữ phần lớn, trừ nợ một phần nhỏ.

- **T251 · BÀ CHỦ SÀI GÒN · nghỉ 0,75 s**
  > Giờ cô lấy gì trả tôi? Chồng đóng cổng, cha mẹ đóng cổng, túi không còn đồng nào. Thôi, chuyển sang dãy sau ở với các cô. Cơm, áo, giường nằm có cả. Cô tiếp một khách, tôi trừ nợ một phần. Cô không tiếp, mỗi ngày tiền phòng, tiền cơm, tiền thuốc lại cộng vào sổ. Nợ ứng trước không tự nhỏ đi đâu, cô ạ.

- **T252 · BÀ CHỦ SÀI GÒN · nghỉ 0,45 s**
  > Đời này ai chẳng bán một thứ gì. Người ta bán chữ, bán hàng. Mình bán nụ cười. Khác nhau mỗi cái biển hiệu. Mà biển hiệu của tôi ít ra còn ghi đúng nghề.

[HÌNH/ÂM — KHÔNG ĐỌC: Cận cuốn sổ nợ bút chì: tiền buồng cũ ứng trước, phòng dãy sau, cơm, thuốc, áo, phấn, giày, tổng ba mươi tám đồng; tay Huyền nắm mép chăn nhìn rương dưới gầm giường | AMB: mưa Sài Gòn, room tone phòng trọ | FOLEY: bút chì gạch dưới con số tổng, sổ nợ khép lại]

- **T253 · HUYỀN · nghỉ 0,45 s**
  > Cha tôi gả tôi, chồng tôi dùng tôi, người tình trả giá tôi. Giờ đến bà.

- **T254 · BÀ CHỦ SÀI GÒN · nghỉ 0,45 s**
  > Ở đây ít ra cô biết rõ giá của mình.

- **T255 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Câu nói của bà chủ đau nhất ở chỗ nó đúng một nửa. Ngoài kia, người ta dùng Huyền mà còn chẳng cần sòng phẳng. Bà ta chẳng cần lớn tiếng dọa nạt. Chỉ cần một món nợ ứng trước không trả nổi là đủ giữ cô ở lại.

- **T256 · BÀ CHỦ SÀI GÒN · nghỉ 0,45 s**
  > Tên cô là gì để tôi ghi sổ? Tên thật thì khách hỏi, người quen ở Hà Nội nghe được lại phiền cho cô.

- **T257 · HUYỀN · nghỉ 0,45 s**
  > Bà ghi sổ đi. Đừng ghi tên thật. Ghi là Hồng.

[HÌNH/ÂM — KHÔNG ĐỌC: Bút chì ghi vào sổ nợ hai chữ cô Hồng và con số ba mươi tám đồng; Huyền tháo vòng ngọc đặt lên bàn, bà chủ cầm vòng ngọc bỏ vào hộp khóa | AMB: mưa Sài Gòn nhỏ dần, phố đêm xa | FOLEY: bút chì viết trên giấy, vòng ngọc chạm mặt bàn, hộp khóa bấm lại, sổ nợ khép]

- **T258 · BÀ CHỦ SÀI GÒN · nghỉ 0,65 s**
  > Vòng ngọc này tôi giữ làm tin. Bán ra ngoài chẳng được bao nhiêu, giữ trong hộp của tôi thì cô còn nhớ mình nợ ai. Khi nào cô trả hết ba mươi tám đồng, tôi trả lại. Còn rương của cô tôi không lấy, trong ấy chẳng có gì đáng tiền.

- **T259 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Từ đêm ấy, trong sổ chỉ còn cô Hồng, ba mươi tám đồng, mỗi ngày cộng phòng và cơm. Nợ ghi bút chì, tẩy đi viết lại rất dễ; đời Huyền thì không tẩy được. Bà chủ không biết câu hỏi thời thơ ấu của cô với mẹ, cũng không cần biết. Huyền nhớ mẹ từng bảo bao giờ lấy chồng khắc rõ. Nay điều rõ nhất là sổ nợ ghi tên người khác, còn nhật ký giấu trong rương vẫn ghi tên cô.

[HÌNH/ÂM — KHÔNG ĐỌC: Đêm đầu tiên phòng nhỏ đèn đỏ, Huyền mở cuốn nhật ký giấu trong lớp lót rương, viết một dòng rồi khép lại, không tả khách | AMB: room tone phòng nhỏ, tiếng hát và ly rượu muffled ngoài phòng khách, phố Sài Gòn đêm xa | FOLEY: bút viết giấy một dòng, nhật ký khép, then cửa cài | LẶNG: giữ room tone rất nhẹ, không nhạc]

- **T260 · NGƯỜI DẪN · nghỉ 2,50 s**
  > Đêm đầu tiên ở dãy phòng sau sân, Huyền mở cuốn nhật ký, viết vỏn vẹn một dòng: hôm nay tôi không soi gương.

[HÌNH/ÂM — KHÔNG ĐỌC: Sáng hôm sau ở dãy phòng sau sân Sài Gòn, Huyền trước gương nhỏ áo dài mới phấn son còn nguyên mắt khô; bà chủ đặt tách trà và sổ nợ lên bàn, trang mới cộng thêm tiền phòng hôm nay | AMB: phố Sài Gòn buổi sáng, xe kéo, hàng rong rao | FOLEY: tách trà chạm đĩa, sổ nợ mở ra, bút chì ghi thêm một dòng, cục tẩy mòn chà trên giấy]

- **T261 · BÀ CHỦ SÀI GÒN · nghỉ 0,65 s**
  > Đêm qua khách khen cô Hồng đẹp, biết nói chuyện. Tôi trừ cho cô hai đồng. Nhưng hôm nay tiền phòng và tiền cơm cộng thêm một đồng rưỡi. Nợ còn ba mươi bảy đồng rưỡi. Cô nghỉ một lát, tối nay có khách khác hỏi cô rồi.

- **T262 · HUYỀN · nghỉ 0,45 s**
  > Tiếp khách cả đêm chỉ trừ được nửa đồng sao?

- **T263 · BÀ CHỦ SÀI GÒN · nghỉ 1,20 s**
  > Cô tưởng khách trả tiền là tiền của cô hết à? Phòng này của tôi, áo phấn của tôi, khách do tôi kiếm. Cô chỉ có cái mặt đẹp và món nợ hơn ba mươi bảy đồng. Muốn hết nợ thì phải ở lại mà trả dần. Muốn bỏ đi thì tay không mà đi, rương của cô cũng không đáng mười đồng đâu.

## Cảnh 15 — Cô Hồng ngoan lắm

[HÌNH/ÂM — KHÔNG ĐỌC: Phòng khách ngôi nhà ở phố đèn đỏ Sài Gòn về đêm, đèn vàng, bàn trà, khách đủ hạng; Huyền áo dài đỏ, tóc đen dài xõa, son đỏ, ngồi rót trà, đẹp nổi bật nhưng mắt mệt; bà chủ Sài Gòn áo đen đứng sau quầy sổ nợ | AMB: room tone ngôi nhà ở phố đèn đỏ, tiếng hát muffled qua vách, phố đêm Sài Gòn, mưa rào xa | FOLEY: ấm trà rót, chén chạm đĩa, ghế gỗ dịch, tiền giấy đặt lên bàn]

- **T264 · KHÁCH GIẢNG LUÂN LÝ · nghỉ 0,45 s**
  > Cái nhà này thật là nỗi nhục của phong hóa! Đàn bà con gái thời nay hư hỏng hết, lễ giáo còn đâu nữa?

- **T265 · HUYỀN · nghỉ 0,45 s**
  > Dạ, ông nói phải. Ông giảng luân lý đến mấy giờ ạ? Ông uống thêm chén trà cho ấm giọng rồi giảng tiếp ạ.

- **T266 · KHÁCH GIẢNG LUÂN LÝ · nghỉ 0,45 s**
  > Còn tùy cô tiếp tôi đến mấy giờ. Cho thêm ấm trà. Cô Hồng này ngoan, biết nghe. Khác hẳn bọn gái làng chơi ngoài kia.

[HÌNH/ÂM — KHÔNG ĐỌC: Huyền rót trà, cười đúng mực, mắt không cười; khách giảng luân lý ngồi lại, áo vét chỉnh tề, tay đặt tiền tip gấp tư lên bàn | AMB: tiếng hát qua vách, phố đêm, mưa nhỏ dần | FOLEY: trà rót đầy ấm, tiền giấy sột soạt, chén trà nâng lên]

- **T267 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Huyền rót trà: “Thế luân lý đêm nay chắc dài lắm.” Ông ngồi tới hai giờ sáng, về sau cùng. Ông thích gọi Huyền là Hồng vì Hồng ngoan, biết nghe, không làm ông phải nhớ mình đang ở đâu.

[HÌNH/ÂM — KHÔNG ĐỌC: Montage khách đủ hạng: ông làm thơ ca ngợi trinh tiết đọc thơ, ông quan Tây cười lớn, ông trẻ say khóc kể vợ ở nhà; Huyền rót trà, nghe, cười, tránh tay khách say rất khéo | AMB: phòng khách nhà chứa, nhạc khiêu vũ xa, phố đêm Sài Gòn | FOLEY: ly rượu chạm nhau, giấy thơ mở ra, ghế đổ khẽ rồi dựng lại, tiền lẻ đếm trên quầy]

- **T268 · KHÁCH LÀM THƠ · nghỉ 0,65 s**
  > Cô Hồng, tôi làm bài thơ ca ngợi người đàn bà trinh tiết, cô nghe xem có hay không. “Trinh tiết là ngọc quý trên đời…”

- **T269 · HUYỀN · nghỉ 0,45 s**
  > Thơ ông hay lắm. Ngọc quý thì phải giữ kỹ, đừng đem ra chỗ đông người kẻo rơi mất ạ.

- **T270 · BÀ CHỦ SÀI GÒN · nghỉ 0,45 s**
  > Cô Hồng nhà tôi biết nói chuyện lắm. Ông thương thì ở lại uống thêm ấm trà, tiền phòng tôi tính rẻ cho khách quen.

- **T271 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Ban đêm họ gặp nhau ở đây, ban ngày ra phố giả vờ không nhận ra ai. Tiện thật. Huyền học nhanh luật lệ: khách say rót trà loãng, khách khóc kể vợ thì ngồi nghe, khách thích thơ khen thơ hay, khách hỏi tên thật cười bảo em là Hồng. Cô không còn khóc sau mỗi đêm; đếm tiền, trừ nợ, ngủ ngày để tối lại cười.

[HÌNH/ÂM — KHÔNG ĐỌC: Sáng sớm sau nhà chứa, Huyền ngồi đếm tiền lẻ trên bàn bếp, sổ nợ bút chì mở cạnh bát cháo nguội | AMB: sân sau nhà chứa buổi sáng, chim sẻ, phố Sài Gòn thức dậy | FOLEY: tiền lẻ đếm từng đồng, bút chì ghi sổ, thìa cháo chạm bát]

- **T272 · BÀ CHỦ SÀI GÒN · nghỉ 0,65 s**
  > Sau nhiều đêm như thế, đêm qua khách tip nhiều, tôi trừ nợ cho cô ba đồng. Nhưng tiền áo, tiền phấn, tiền phòng hôm nay cộng hai đồng rưỡi. Nợ còn ba mươi bảy đồng. Cô Hồng ngoan thế này, trả dần rồi cũng hết.

- **T273 · HUYỀN · nghỉ 0,45 s**
  > Bà tính tiền phấn hai lần rồi. Hôm qua bà ghi một đồng, hôm nay lại ghi một đồng nữa, phấn trong hộp còn đầy.

- **T274 · BÀ CHỦ SÀI GÒN · nghỉ 0,75 s**
  > Cô sành rồi đấy. Thôi, tôi tẩy bớt nửa đồng. Nhưng vòng ngọc tôi vẫn giữ làm tin, địa chỉ nhà cha cô và nhà chồng cô tôi cũng ghi trong sổ rồi. Cô bỏ đi thì tôi cho người ra Hà Nội hỏi thăm, xem ông phán với cậu Kim có muốn nhận lại cô Hồng không.

[HÌNH/ÂM — KHÔNG ĐỌC: Cận sổ nợ bút chì: tên Hồng, nợ ba mươi sáu đồng rưỡi sau khi tẩy nửa đồng; bên cạnh là vòng ngọc trong hộp gỗ nhỏ bà chủ giữ, địa chỉ nhà ông phán và nhà Kim ghi ở trang sau | AMB: bếp nhà chứa buổi sáng, phố xa | FOLEY: cục tẩy mòn chà giấy, bút chì viết lại con số, hộp gỗ khép lại]

- **T275 · NGƯỜI DẪN · nghỉ 1,40 s**
  > Ban ngày phố vẫn đông, tàu về Hà Nội vẫn chạy. Huyền không đi được vì túi rỗng, người yếu, vòng ngọc bị giữ, địa chỉ nhà cha và nhà chồng nằm trong sổ nợ. Bà chủ chẳng cần xích cô.

---

## Cảnh 16 — Cười lên, mắt cũng phải cười

[HÌNH/ÂM — KHÔNG ĐỌC: Phòng nhỏ nhà chứa Sài Gòn, gương trang điểm, phấn son dùng chung, áo dài đỏ treo cạnh gương; Huyền ngồi tập cười, bà chủ Sài Gòn đứng sau lưng | AMB: room tone phòng nhỏ, tiếng hát qua vách, phố đêm bắt đầu lên đèn | FOLEY: hộp phấn mở, cọ phấn chạm má, ghế trang điểm dịch khẽ]

- **T276 · BÀ CHỦ SÀI GÒN · nghỉ 0,35 s**
  > Cười lên. Mắt cũng phải cười.

- **T277 · HUYỀN · nghỉ 0,35 s**
  > Cười thế này được chưa ạ?

- **T278 · BÀ CHỦ SÀI GÒN · nghỉ 0,45 s**
  > Được. Khách thích cô Hồng cười như thế. Buồn thì để sau bếp, ra phòng khách là phải vui.

- **T279 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Được đến mức chính Huyền cũng không phân biệt nổi đâu là giả. Ở nhà cha, cô bị dạy nhường nhịn. Ở nhà Kim, cô bị dạy cười tiếp khách cho chồng nở mặt. Ở nhà chứa, bà chủ dạy cười bằng cả mắt. Ba nơi đều cần nụ cười của cô. Nhà cha thu bằng thể thống, nhà chồng thu bằng danh dự, nhà chứa thu bằng đồng bạc. Ít ra ở đây còn có sổ ghi rõ.

[HÌNH/ÂM — KHÔNG ĐỌC: Montage nửa năm: lịch sổ nợ gạch từng tháng, Huyền rót trà, nghe khách, đếm tiền, ngủ ngày ăn đêm, nụ cười trước gương ngày càng giống thật | AMB: nhà chứa Sài Gòn qua nhiều đêm mưa nắng, phố, tàu điện xa | FOLEY: bút chì gạch lịch, tiền lẻ đếm, ấm trà rót, mưa trên mái tôn]

- **T280 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Nửa năm ở Sài Gòn, nợ vơi rất chậm. Có đêm khách tip nhiều bà chủ trừ ba đồng, sáng sau cộng phòng, cơm, áo, phấn, nợ lại gần như cũ. Huyền học mặc cả nửa đồng tiền phấn, tránh khách say, nghe đàn ông khóc kể vợ mà không khóc theo. Chỉ nụ cười ngày càng giống thật.

[HÌNH/ÂM — KHÔNG ĐỌC: Phòng khách nhà chứa, bà chủ Sài Gòn đưa sổ nợ và hộp gỗ đựng vòng ngọc cho một người đàn bà khác khoảng bốn mươi lăm tuổi, áo đen, mặt bình thường sắc sảo; Huyền đứng sau rèm nghe | AMB: room tone nhà chứa ban ngày, phố Sài Gòn, xe kéo qua cổng | FOLEY: sổ nợ lật trang, hộp gỗ mở rồi khép, tiền giấy đếm nhanh]

- **T281 · BÀ CHỦ SÀI GÒN · nghỉ 0,75 s**
  > Cô Hồng này đẹp, ngoan, biết nói chuyện, nợ còn ba mươi lăm đồng, vòng ngọc tôi giữ làm tin, địa chỉ nhà cha và nhà chồng ở Hà Nội ghi đủ trong sổ. Bà mua món nợ này, đưa cô ấy về Hà Nội, khách ngoài ấy thích gái Hà Nội nói giọng Bắc, giá cao hơn Sài Gòn.

- **T282 · BÀ CHỦ HÀ NỘI · nghỉ 0,65 s**
  > Ba mươi lăm đồng nợ, mặt đẹp, biết cười bằng mắt, lại có vòng ngọc làm tin. Tôi mua. Nhưng cô ấy có bỏ trốn không?

- **T283 · BÀ CHỦ SÀI GÒN · nghỉ 0,65 s**
  > Không tiền, không nơi đi, cha mẹ đóng cổng, chồng đóng cổng, sổ nợ ghi tên Hồng, vòng ngọc trong tay bà. Cô ấy chạy đi đâu? Về Hà Nội càng tốt, càng sợ người quen nhận ra, càng phải ngoan.

[HÌNH/ÂM — KHÔNG ĐỌC: Huyền sau rèm nắm chặt mép áo, nghe món nợ của mình được mua bán; rương nhỏ để dưới chân | AMB: nhà chứa ban ngày yên tĩnh, phố xa | FOLEY: vải rèm sột soạt, quai rương kêu khẽ, sổ nợ khép lại]

- **T284 · HUYỀN · nghỉ 0,35 s**
  > Bà bán tôi về Hà Nội à?

- **T285 · BÀ CHỦ HÀ NỘI · nghỉ 0,65 s**
  > Tôi mua nợ của cô, không mua cô. Nghe cho sang tai một chút. Về Hà Nội, cô vẫn là Hồng, vẫn cười bằng mắt, vẫn trả dần. Khác mỗi thành phố thôi.

- **T286 · NGƯỜI DẪN · nghỉ 1,60 s**
  > Huyền về Hà Nội bằng chuyến tàu từng mơ đi cùng Tân, nhưng không có hai vé hay lời hứa sang Pháp. Bà chủ mới cầm sổ nợ ba mươi lăm đồng và địa chỉ nhà cha, nhà chồng. Bước xuống ga, không ai gọi cô bằng tên thật nữa.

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
  > Ở Hà Nội, Huyền sợ nhất gặp người quen. Cô cúi mặt khi khách mới vào, nghe giọng trước khi ngẩng lên, cười bằng mắt nhưng không nhìn thẳng quá lâu. Bà chủ Hà Nội giữ sổ kỹ, nhắc địa chỉ nhà ông phán và nhà Kim mỗi khi cô mệt muốn nghỉ. Nợ vẫn hơn ba mươi đồng, vơi rất chậm: bà giữ phần lớn tiền khách, trừ áo, phấn, phòng xong, thỉnh thoảng khách cho riêng mới cho Huyền cầm ít tiền lẻ. Gom nhiều tuần, cô mới có ba đồng tiền riêng cuối cùng.

[HÌNH/ÂM — KHÔNG ĐỌC: Sau bếp nhà chứa Hà Nội, cô gái mới tên Duyên khóc, áo dài chưa quen, son lem, bị khách ép uống rượu; Huyền đặt bát chè đậu xanh mua bằng mấy hào vét từ ba đồng tiền riêng cuối cùng trước mặt Duyên | AMB: bếp nhà chứa, khách cười ngoài phòng khách, phố đêm xa | FOLEY: bát chè chạm bàn gỗ, thìa chạm thành bát, tiếng khóc nén lại, tiền lẻ đặt xuống]

- **T291 · DUYÊN · nghỉ 0,45 s**
  > Chị Hồng, em không uống được rượu nữa. Khách cứ ép, bà chủ bảo phải cười, em cười không nổi.

- **T292 · HUYỀN · nghỉ 0,65 s**
  > Ăn đi em. Chè đậu xanh còn nóng. Ở đây mình bán nụ cười thôi. Đừng bán thêm nước mắt, không ai trả tiền cho nước mắt đâu.

- **T293 · DUYÊN · nghỉ 0,65 s**
  > Chị chỉ còn ba đồng tiền riêng, sao mua chè cho em? Chị để dành trả nợ không tốt hơn à?

- **T294 · HUYỀN · nghỉ 0,65 s**
  > Ba đồng tiền riêng ấy không mua được vé tàu về nhà, không chuộc được vòng ngọc, không làm món nợ hơn ba mươi đồng nhỏ đi bao nhiêu. Vét mấy hào trong ấy mua bát chè cho em khóc xong còn sức cười tiếp, thế là đáng nhất.

[HÌNH/ÂM — KHÔNG ĐỌC: Duyên ăn chè, nước mắt rơi vào bát; Huyền ngồi cạnh vá lại gấu áo dài đỏ cho Duyên, kim chỉ luồn qua vải, ngoài phòng khách khách gọi cô Hồng | AMB: bếp nhà chứa, tiếng khách gọi xa, phố đêm | FOLEY: kim chỉ kéo qua vải, bát chè đặt xuống, ghế bếp dịch khẽ]

- **T295 · BÀ CHỦ HÀ NỘI · nghỉ 0,45 s**
  > Hồng đâu? Khách quen hỏi cô Hồng kìa. Cười lên, mắt cũng phải cười, đừng để khách chờ.

- **T296 · HUYỀN · nghỉ 0,65 s**
  > Dạ, em ra ngay. Duyên, ăn hết bát chè rồi rửa mặt. Son lem thì dặm lại ít thôi, đừng tô đỏ quá, khách say lại tưởng em dễ dãi.

- **T297 · NGƯỜI DẪN · nghỉ 1,40 s**
  > Huyền ra phòng khách, cười bằng mắt như bà chủ dạy. Sau bếp, Duyên ăn nốt bát chè mua bằng mấy hào vét từ ba đồng tiền riêng cuối cùng.

---

## Cảnh 18 — Thầy thuốc không nhìn thẳng mắt

[HÌNH/ÂM — KHÔNG ĐỌC: Phòng nhỏ nhà chứa Hà Nội ban ngày, Huyền sốt nằm trên giường, áo dài đỏ treo cạnh gương; thầy thuốc bắt mạch, kê đơn, mắt nhìn xuống giấy; bà chủ Hà Nội đứng ở cửa cầm sổ nợ | AMB: room tone phòng nhỏ, phố Hà Nội ban ngày xa, tiếng rao hàng rong | FOLEY: bút kê đơn sột soạt, cốc thuốc chạm bàn, sổ nợ mở ra]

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
  > Bạn cũ từng cùng Huyền vào tiệm may, chấm son cho nhau, cười khi cô tập đi đôi giày đầu tiên. Nay nhận ra cô giữa phố, bạn tự sửa thành nhầm người cho sạch mắt. Huyền giúp bạn nhầm cho trọn.

[HÌNH/ÂM — KHÔNG ĐỌC: Đêm phòng nhỏ nhà chứa, Huyền ngồi trước gương, gói thuốc chưa mở trên bàn; bà chủ Hà Nội gõ cửa ngoài hành lang | AMB: room tone phòng nhỏ, tiếng hát muffled qua vách, phố đèn đỏ đêm | FOLEY: gói thuốc giấy đặt xuống, hộp phấn mở, tiếng gõ cửa ba cái]

- **T305 · BÀ CHỦ HÀ NỘI · nghỉ 0,65 s**
  > Hồng, uống thuốc xong chưa? Khách quen tới rồi, cười lên, mắt cũng phải cười. Bệnh thì bệnh, nợ vẫn phải trả.

- **T306 · HUYỀN · nghỉ 0,45 s**
  > Dạ, em ra ngay. Bà cho em một phút dặm lại son.

- **T307 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Huyền dặm son lên gương mặt còn sốt, tập cười bằng mắt trong gương. Nụ cười được, mắt vẫn mệt. Cô đứng dậy mở cửa ra phòng khách.

- **T308 · NGƯỜI DẪN · nghỉ 1,60 s**
  > Đêm ấy khách quen khen cô Hồng ngoan, biết nghe, cười đẹp. Không ai biết cô vừa sốt, vừa bị bạn cũ nhận ra rồi sửa thành nhầm người. Tan khách, Huyền lấy giấy bút ra. Cô sẽ viết hết đời mình, kể từ đầu, không cắt đoạn giữa rồi kết tội.

---

## Cảnh 19 — Áo trắng ngả vàng

[HÌNH/ÂM — KHÔNG ĐỌC: Phòng nhỏ ngôi nhà ở phố đèn đỏ Hà Nội sau nửa đêm, khách đã về; Huyền ngồi bên rương mở, áo trắng ngả vàng trên tay, cuốn sách mốc ẩm đặt cạnh, đôi giày đầu tiên mòn gót dưới gầm giường | AMB: room tone phòng nhỏ, tiếng hát muffled qua vách đã tắt, phố đèn đỏ thưa dần | FOLEY: nắp rương mở, vải áo trắng sột soạt, trang sách mốc lật khẽ]

- **T309 · DUYÊN · nghỉ 0,45 s**
  > Chị Hồng, áo trắng này ngả vàng rồi, sao chị còn giữ? Mặc đi tiếp khách cũng không được, bán cũng chẳng ai mua.

- **T310 · HUYỀN · nghỉ 0,65 s**
  > Áo này mẹ chị gói cho ngày cưới. Trước đó chị mặc đi học. Có lần chị mơ mặc nó hôm trốn đi với anh Lưu. Giờ mặc không vừa nữa. Vứt thì không nỡ.

[HÌNH/ÂM — KHÔNG ĐỌC: Huyền ướm áo trắng ngả vàng lên vai trước gương nhỏ, áo chật ở eo, tóc đen dài phủ xuống lưng; áo dài đỏ treo cạnh gương, son đỏ còn trên môi | AMB: room tone, phố đêm xa | FOLEY: vải áo trắng kéo khẽ, gương nhỏ chạm bàn, ghế dịch]

- **T311 · DUYÊN · nghỉ 0,45 s**
  > Anh Lưu là ai? Người trong cuốn sách mốc này à?

- **T312 · HUYỀN · nghỉ 0,85 s**
  > Ừ. Anh ấy nghèo, ở trọ nhà chị để ôn thi. Chị hỏi vì sao cha có hai vợ, mẹ chỉ có một chồng, mẹ có buồn không. Mẹ bảo bao giờ lấy chồng khắc rõ. Anh Lưu là người đầu tiên hỏi lại: thế mẹ chị có buồn không?

- **T313 · DUYÊN · nghỉ 0,45 s**
  > Thế bây giờ chị rõ chưa?

- **T314 · HUYỀN · nghỉ 1,20 s**
  > Rõ rồi. Mẹ buồn, nhưng không được phép nói ra. Chị cũng buồn, nên mới phải viết ra. Không viết, người ta chỉ nhớ cô Hồng trong sổ nợ thôi.

[HÌNH/ÂM — KHÔNG ĐỌC: Bà chủ Hà Nội gõ cửa, cầm sổ nợ bút chì và đèn dầu nhỏ; ngăn kéo quầy khóa hộp gỗ vòng ngọc ở phòng ngoài | AMB: hành lang nhà chứa đêm, phố đèn đỏ xa | FOLEY: tiếng gõ cửa ba cái, sổ nợ mở ra, bút chì ghi thêm một dòng]

- **T315 · BÀ CHỦ HÀ NỘI · nghỉ 0,65 s**
  > Hồng, đêm nay tiền phòng, tiền cơm, tiền dầu đèn cộng thêm một đồng rưỡi. Nợ còn ba mươi bốn đồng. Vòng ngọc tôi vẫn giữ làm tin, khi nào hết nợ tôi trả.

- **T316 · HUYỀN · nghỉ 0,65 s**
  > Bà cứ ghi vào sổ. Đôi giày dưới gầm giường mòn gót rồi, tôi vẫn không bỏ. Nó là thứ đầu tiên tôi tự chọn.

- **T317 · BÀ CHỦ HÀ NỘI · nghỉ 0,45 s**
  > Nhớ tên thật thì tốt, nhưng ra phòng khách vẫn là Hồng. Khách quen mai lại hỏi cô Hồng ngoan, biết nghe, cười bằng mắt. Cô ngủ sớm đi, mai còn tiếp khách.

[HÌNH/ÂM — KHÔNG ĐỌC: Bà chủ Hà Nội khép sổ nợ đi ra; Huyền gấp áo trắng đặt lại vào rương, tay chạm bìa cuốn nhật ký giấu dưới lớp lót | AMB: room tone phòng nhỏ, phố đêm thưa tiếng xe | FOLEY: sổ nợ khép, cửa phòng đóng, vải áo gấp, nắp rương khép hờ]

- **T318 · NGƯỜI DẪN · nghỉ 1,60 s**
  > Trong sổ nợ, cô là Hồng, nợ ba mươi bốn đồng. Trong rương, cuốn nhật ký vẫn ghi tên Huyền. Đêm ấy, sau khi khách về hết, cô mở những trang còn trống và bắt đầu viết kể từ đầu.

---

## Cảnh 20 — Mười bảy đêm viết tên thật

[HÌNH/ÂM — KHÔNG ĐỌC: Phòng nhỏ nhà chứa Hà Nội, đèn dầu thấp, Huyền ngồi viết nhật ký sau giờ khách về; áo dài đỏ đã thay bằng áo cánh sờn, tóc đen dài buộc lỏng | AMB: room tone đêm, tiếng hát qua vách rất xa, phố đèn đỏ lặng dần | FOLEY: bút chì viết trên giấy, trang nhật ký lật, đèn dầu cháy khẽ, chén trà nguội chạm bàn]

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
  > Chị viết cho ai đọc? Ở đây ai cũng chỉ gọi chị là Hồng. Ai chịu đọc hết đời chị nữa?

- **T324 · HUYỀN · nghỉ 0,85 s**
  > Chị viết cho người nào sau này gặp một đứa con gái hỏi câu thật mà bị bảo lớn lên khắc rõ. Chị viết cho mẹ chị, người buồn cả đời mà không được phép nói ra. Chị viết cho chính chị, để nhớ mình không sinh ra với cái tên Hồng.

- **T325 · HUYỀN · ĐỌC NHẬT KÝ · nghỉ 0,85 s**
  > Xin cứ hỏi. Xin nghe con mình nói hết một câu. Đừng dạy con gái phải xấu hổ vì tò mò, rồi bỏ mặc nó tự đoán điều người lớn giấu sau cánh cửa buồng. Đừng gả nó cho một người đàn ông chỉ biết khoe nó đẹp, khêu dậy ham muốn rồi quay lưng bỏ mặc. Đừng gọi nó là hư khi nó đi tìm một người chịu nhìn nó như đàn bà, rồi kết tội nó một mình khi người ấy bỏ nó giữa sân ga.

[HÌNH/ÂM — KHÔNG ĐỌC: Huyền viết tới trang cuối, tay run, đèn dầu gần cạn; chỉ còn cuốn nhật ký mở trên bàn | AMB: room tone gần sáng, chim sẻ ngoài cửa sổ, phố Hà Nội thức dậy xa | FOLEY: bút chì dừng lại, trang giấy khép, đèn dầu tắt khẽ]

- **T326 · HUYỀN · ĐỌC NHẬT KÝ · nghỉ 1,20 s**
  > Tôi không xin thương hại. Kể cả những chỗ tôi sai, đừng sửa giúp tôi. Tôi đã tự chọn, tự bước qua, tự đứng trước tủ gương để Tân nhìn, tự kéo rương ra ga, tự bán hồi môn vào Sài Gòn, tự ghi tên Hồng vào sổ nợ. Tôi sai nhiều chỗ. Nhưng tôi không sinh ra để người ta cắt lấy đoạn giữa rồi kết tội. Muốn hiểu tôi, hãy đọc kể từ đầu.

- **T327 · DUYÊN · nghỉ 0,45 s**
  > Chị viết xong rồi, chị đưa cho ai? Bà chủ có cho chị gửi đi không? Ai chịu đọc hết?

- **T328 · HUYỀN · nghỉ 0,85 s**
  > Chị chưa biết. Có thể một người đàn ông tử tế nào đó bước vào đây, miệng nói đi xem trình độ mãi dâm, chân thì tìm thú nguyệt hoa. Nếu anh ta còn biết xấu hổ, chị sẽ đặt cuốn nhật ký trước mặt anh ta và nói: đừng kết tội em khi chưa đọc hết.

[HÌNH/ÂM — KHÔNG ĐỌC: Bình minh Hà Nội ngoài cửa sổ phòng nhỏ, Huyền khép nhật ký, đặt tay lên bìa sờn; ngoài hành lang bà chủ Hà Nội gọi cô Hồng, khách quen sắp tới, phố đèn đỏ bắt đầu một ngày mới | AMB: phố Hà Nội sáng sớm, hàng rong rao xa, tàu điện leng keng | FOLEY: nhật ký khép lại, ghế dịch, cửa phòng mở, giày cao gót bước ra hành lang]

- **T329 · BÀ CHỦ HÀ NỘI · nghỉ 0,45 s**
  > Hồng đâu? Khách quen tới rồi. Cười lên, mắt cũng phải cười. Đêm qua viết lách gì thì để sau, ra tiếp khách đã.

- **T330 · HUYỀN · nghỉ 0,65 s**
  > Dạ, em ra ngay. Bà ghi tiền dầu đêm qua vào sổ chưa? Ghi đủ mười bảy đêm nhé, đừng thiếu. Cuốn nhật ký này đắt lắm, nó tốn của em mười bảy đêm tiền dầu và cả một đời tên thật.

- **T331 · NGƯỜI DẪN · nghỉ 1,60 s**
  > Huyền bước ra phòng khách, cười bằng mắt như bà chủ dạy, khách quen khen cô Hồng ngoan, biết nghe. Không ai biết trong rương dưới gầm giường, cuốn nhật ký đã viết xong mười bảy đêm, bắt đầu bằng tên thật và kết bằng một lời dặn: kể từ đầu, đừng cắt lấy đoạn giữa rồi kết tội tôi. Chỉ còn chờ một người đàn ông tử tế bước vào đây, đủ xấu hổ để cầm lấy cuốn nhật ký ấy và đọc hết.


---

## Cảnh 21 — Người đàn ông tử tế quá mười giờ

[HÌNH/ÂM — KHÔNG ĐỌC: Phòng đèn đỏ khung mở, đêm đã khuya; Huyền áo dài đỏ sẫm, tóc đen dài xõa, đặt cuốn nhật ký sờn gáy vào tay người kể; Quý đứng lặng, mũ vẫn dưới đất, tay chạm cuốn sổ tay nhỏ trong túi áo khoác; đồng hồ trên tường đã quá mười giờ | AMB: room tone phòng đèn đỏ, tiếng hát muffled qua vách, phố đêm xa, giọt nước ngoài hiên | FOLEY: nhật ký chạm tay người kể, bìa sổ tay sột soạt trong túi áo Quý, đồng hồ tích tắc]

- **T332 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Đó là cuốn nhật ký đêm ấy Huyền đặt thẳng vào tay tôi. Tay cô run, nhưng mắt thì khô ráo. Quý đứng lặng bên cạnh, chiếc mũ vẫn nằm dưới đất từ lúc anh nhận ra cô. Đồng hồ trên tường đã quá mười giờ, giờ vợ tôi dặn phải về, giờ Quý đã vâng ngay từ đầu buổi tối.

- **T333 · HUYỀN · nghỉ 0,65 s**
  > Anh cầm lấy. Đừng thương hại tôi, thương hại thì ai cho cũng được.

- **T334 · HUYỀN · nghỉ 0,65 s**
  > Chỉ xin kể cho đúng: tôi không sinh ra đã thế này.

- **T335 · HUYỀN · nghỉ 0,85 s**
  > Kể cả những chỗ tôi sai. Đừng sửa giúp tôi.

[HÌNH/ÂM — KHÔNG ĐỌC: Quý lấy cuốn sổ tay nhỏ vẫn mang theo để ghi bài và địa chỉ, mở tới trang cuối, rút bài thơ tám khổ đã ố vàng gấp tư kẹp trong ấy; Huyền nhìn bài thơ, rồi nhìn Quý, không cầm lấy | AMB: room tone phòng đèn đỏ, tiếng hát qua vách nhỏ dần | FOLEY: bìa sổ mở, giấy thơ gấp tư mở ra khẽ, mũ dưới đất bị chân Quý chạm nhẹ nhưng không nhặt]

- **T336 · QUÝ · nghỉ 0,85 s**
  > Huyền... bài thơ tám khổ ngày xưa anh viết tặng em. Anh vẫn kẹp trong sổ tay, đổi mấy cuốn sổ lại kẹp sang cuốn mới. Anh chưa dám đưa, sợ đưa rồi vỡ mộng.

- **T337 · QUÝ · nghỉ 0,85 s**
  > Ngày xưa anh chỉ biết yêu một Nàng Thơ trong thơ của anh. Anh chưa một lần hỏi em đang nghĩ gì.

- **T338 · HUYỀN · nghỉ 1,20 s**
  > Hôm nay anh hỏi được rồi đấy. Muộn thôi.

- **T339 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Còn tôi, miệng nói rủ Quý đi xem trình độ mãi dâm của Hà Nội văn minh, chân thì tìm thú nguyệt hoa. Vợ tôi ở nhà dặn mười giờ về, tôi ngồi quá mười giờ trong phòng đèn đỏ, cầm nhật ký của một người đàn bà mà cả nhà, cả chồng, cả nhân tình chưa từng hỏi cô muốn gì. Hai người đàn ông tử tế chúng tôi, một người yêu Nàng Thơ trong thơ, một người yêu câu chuyện hay để viết, đều đến muộn theo cách của mình.

[HÌNH/ÂM — KHÔNG ĐỌC: Huyền nhìn người kể, rồi nhìn Quý; cuốn nhật ký nằm trong hai tay người kể, bài thơ tám khổ nằm trên cuốn sổ tay mở của Quý, mũ vẫn dưới đất | AMB: room tone, đồng hồ tích tắc, phố đêm xa | FOLEY: bìa nhật ký sờn chạm ngón tay người kể, giấy thơ gấp lại]

- **T340 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Huyền, đọc hết cuốn nhật ký này, tôi phải chọn lỗi ở em, hay ở những người chỉ dạy em sợ hãi mà không dạy em hiểu?

- **T341 · HUYỀN · nghỉ 1,20 s**
  > Anh đừng chọn một người cho dễ kết tội. Đọc hết rồi tự hỏi ai đã không nghe ai, ai đã dùng ai, ai đã bỏ ai giữa sân ga, ai đã ghi tên ai vào sổ nợ. Em sai phần của em. Nhưng em không sinh ra là cô Hồng. Em tên là Huyền.

- **T342 · NGƯỜI DẪN · nghỉ 1,60 s**
  > Quý gấp bài thơ tám khổ lại, kẹp vào trang cuối sổ tay, vẫn không nhặt chiếc mũ dưới đất. Tôi ôm cuốn nhật ký bằng cả hai tay. Huyền đứng trong ánh đèn đỏ, đẹp, mệt, mắt khô, không xin thương hại, không xin sửa giúp những chỗ sai. Cô chỉ dặn một điều ở trang cuối, điều mà cả đời cô chưa từng được ai làm cho mình: nghe hết câu, đọc hết chuyện, rồi hãy kết tội.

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
  > Ngoài phố trời vừa hửng sáng. Xe kéo lại chạy, hàng phở lại mở. Những người lương thiện trở về với công việc lương thiện, những người đạo đức giả trở về với lời giảng đạo đức. Hà Nội bắt đầu một ngày sạch sẽ, như thể đêm qua chẳng có chuyện gì.

[HÌNH/ÂM — KHÔNG ĐỌC: Epilogue hình ảnh lật ngược chân dung Huyền: hiện tại áo dài đỏ đèn đỏ, phố đèn đỏ, đám cưới áo gấm đỏ rượu nhẫn rộng, tân thời áo hồng giày cao gót, áo trắng học trò tóc dài xõa; chữ lần lượt hiện: “Cuốn nhật ký còn ở đây.” / “Sổ nợ ghi một cái tên khác: Hồng.” / “Đám cưới không chú rể.” / “Lần đầu có người chịu nghe.” / “Câu hỏi mẹ không trả lời.” | AMB: piano/nhạc kết rất nhẹ, phố Hà Nội sáng xa dần | FOLEY: trang nhật ký lật ngược từng trang, then cổng đóng xa, trống trường xa, giày cao gót một bước rồi dừng]

- **T347 · NGƯỜI DẪN · nghỉ 2,00 s**
  > Tôi chỉ hỏi bạn một câu, và xin đừng vội trả lời là Huyền. Trong câu chuyện này, chỉ cần một người làm khác đi: mẹ trả lời con gái thay vì bảo lớn lên khắc rõ; cha hỏi con có muốn lấy chồng không thay vì bảo ăn đi; Kim nhìn vợ như một người đàn bà thay vì mặt mũi của mình; Tân giữ lời hứa ngoài sân ga sáng rõ thay vì chỉ yêu trong xe tối; Quý hỏi Huyền đang nghĩ gì thay vì yêu Nàng Thơ trong thơ; hay tôi, khi bước vào căn phòng ấy, chịu nhìn Huyền như một con người thay vì chỉ nhìn thấy một câu chuyện đáng đem về viết. Bạn chọn khoảnh khắc nào? Và quan trọng hơn: ngoài đời, bạn đã từng đứng ở khoảnh khắc ấy chưa, rồi cũng im lặng, cũng quay lưng, cũng bảo người ta lớn lên khắc rõ? Viết cho tôi ở phần bình luận. Kể cả khi bạn nghĩ lỗi có một phần của Huyền. Nhưng trước khi kết tội cô ấy, hãy kể từ đầu, và kể cả phần của chính mình.

[HÌNH/ÂM — KHÔNG ĐỌC: Màn đen, chữ trắng hiện chậm: “Đừng kết tội em khi chưa đọc hết.” Giữ màn đen hai giây, rồi credits một lần: Làm Đĩ, kể lại theo tiểu thuyết của Vũ Trọng Phụng, đăng báo 1936, in sách 1939; Nathan Không Ngây Thơ — Không ngây thơ về con người | AMB: lặng gần như tuyệt đối, một nốt piano cuối tan dần | FOLEY: trang nhật ký khép lại rất khẽ trước credits]

- **T348 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Kể lại theo tiểu thuyết *Làm Đĩ* của nhà văn Vũ Trọng Phụng, đăng dài kỳ năm một chín ba sáu, in sách năm một chín ba chín. Nathan Không Ngây Thơ. Không ngây thơ về con người.

---

## Ghi chú tự đánh giá sau sync toàn phim cảnh 01–22

- Cảnh 01–03 thiết kế đúng 42 dòng VOICE để cảnh 04 bắt đầu T043 như bản đã sync trước, giữ hai câu owner chốt ở T101 và T102 nguyên văn.
- Mỗi cảnh một hook cuối thật sự: cảnh 01 nhật ký không phải tiểu thuyết, cảnh 02 bàn ăn câu trả lời, cảnh 03 phòng trong khép/cổng ngoài phố, cảnh 09 khách sắp bước vào, cảnh 10 picnic Tam Thanh, cảnh 11 dặn trình thư, cảnh 12 ngày mười lăm tự quyết, cảnh 13 tiền cạn nhanh ở Sài Gòn, cảnh 14 sáng hôm sau nợ vẫn cộng, cảnh 16 nợ sang tay về Hà Nội chỉ khác tên.
- Cảnh nóng phân tầng: cảnh 06 Lưu chi tiết đẹp và tự chọn; cảnh 09 Kim nói sơ và tâm lý sâu; cảnh 10 sex-appeal một hình ảnh gợi nhẹ và tâm lý quyền lực/trống rỗng; cảnh 11 picnic nói sơ, ô tô cánh đồng là cảnh nóng chi tiết duy nhất trong cụm Kim/Tân, không tả trực diện.
- Nhân vật không nói cùng một giọng luận đề: Lưu biết nghe nhưng tự trọng nghèo lớn, sợ bị coi là dụ dỗ/lợi dụng con gái nhà ông phán, ghen với nhà Kim, tự tính ngày/giờ tàu rồi mới hỏi Huyền, nói chuyện buồng còn vụng và phải sửa lời; tự trọng ấy khiến anh không gõ cửa nhà thầy cũ xin giúp ở cảnh 08. Kim coi vợ là mặt mũi, dùng vợ cầu mối làm ăn, khêu dậy rồi bỏ mặc vì bệnh, nhưng cũng tự bưng cháo hành, đắp chăn vụng khi Huyền đau đầu và thật lòng tin nhà/xe/kiêng bệnh ngoan là đủ tử tế; tốt và tổn thương cùng tồn tại, không rửa tội. Tân vẫn bỏ vợ, hưởng lạc, nói hôn nhân hại ái tình, nhưng từng ngăn Kim vứt sách Lưu/nhật ký, trả lại không mở một trang và không đòi đáp lại; hành động giữ bí mật ấy cộng kế hoạch ngày/ga/giờ/phòng Hải Phòng khiến Huyền tự nhủ mình là ngoại lệ, dù hành động tốt vẫn có thể là kỹ thuật quyến rũ. Huyền phân tầng giọng: 16 tuổi hỏi bản năng, 19 tuổi đùa/ngây thơ và dễ tổn thương với Lưu, lấy Kim nói bật ra vì tủi, với Tân tự biện hộ nửa tin nửa không, đối chất Kim còn mâu thuẫn/chưa gọi đúng tên, tới nhà chứa/nhật ký/khung cuối mới sắc và phân tích sâu nhất.
- Vật chứng/tiền đi một đường: khăn tay tiền của Huyền là phần lớn tiền bỏ trốn, Lưu giữ khoản dành dụm riêng để góp ở ga, khăn tay sau này rỗng ở cảnh 13; sách của Lưu từ phòng trọ được mẹ mang về đặt vào tay Huyền, mảnh giấy “Thứ Bảy” còn kẹp trang, rồi vào đáy rương, xuống bếp, tới cảnh 19 đã mốc ẩm; giày đầu tiên tự chọn ở cảnh 04, mòn gót chỉ nhấn ở T316; đôi vòng và kiềng hồi môn bán đi Sài Gòn; vòng ngọc từ ô tô cánh đồng qua thư, ga, tiệm cầm đồ trả rẻ không đủ sống nên Huyền giữ làm bằng chứng đối chất Tân, tới bà chủ dãy sau Sài Gòn giữ làm tin; áo trắng mẹ gói/mặc không vừa ở cảnh 19, sách mốc chỉ nhấn một lần ở cảnh 19, giày mòn gót chỉ nhấn ở T316, nhật ký giữ tên thật ở cảnh 20–22, sổ nợ bút chì tên Hồng đi 38 → 37,5 → 37 → 36,5 → 35 → 34 đồng, ba đồng ở cảnh 17 là tiền riêng cuối cùng của Huyền, Duyên là gái mới riêng.
- Timeline/motif đã khóa sau audit 14–18: mở phim lùi chừng một giờ từ khoảng tám giờ tối, đủ bữa cơm/xin phép vợ/đi phố đèn đỏ trước mốc mười giờ; Huyền 16 tuổi ở sân trường, Quý lớp trên hơn ba tuổi, gần sáu năm sau Huyền khoảng 22, Quý khoảng 25, thầy giáo thượng du có vợ và hai con gái ở nơi dạy. Thơ tám khổ được Quý gấp kẹp trang cuối cuốn sổ tay nhỏ vẫn mang theo từ thời đi học, đổi sổ lại kẹp sang cuốn mới, nên cảnh 21 mở sổ tay là vật chứng hợp lý, không phải trùng hợp mang đúng tờ thơ trong túi áo. Motif không điểm danh: áo trắng/sách mốc/giày mòn chỉ nhấn quyết định ở cảnh 19, nhật ký ở cảnh 20–22, khăn tay rỗng ở cảnh 13, “nghe hết câu” chỉ còn các mốc đổi nghĩa và câu cuối T342. Khung cuối đóng motif: thơ tám khổ trong sổ tay Quý, mũ rơi không nhặt, đồng hồ quá mười giờ vợ người kể dặn, người kể tự nhận miệng nói xem trình độ mãi dâm chân tìm thú nguyệt hoa, Huyền tên thật không phải cô Hồng, cửa gỗ đèn đỏ khép, trang cuối kể từ đầu, bình minh người lương thiện sạch sẽ, epilogue chữ khớp sổ nợ Hồng/nhẫn rộng/câu hỏi mẹ.
- Âm thanh: ambience bed theo địa điểm qua cut, Foley vật chứng, nhạc diegetic chỉ khi có nguồn ở tiệc cưới/trường đua/phố, cảnh bi kịch không BGM blanket, lặng còn room tone, J/L-cut mưa, còi ô tô, tàu, nhạc phố. Mọi âm thanh nằm trong block không đọc.
- Điểm còn yếu/chưa kiểm chứng: độ dài thật, nhịp hook và độ dài cảnh 10/20 chưa kiểm bằng voice thật; cảnh 11 gợi tình cần nghe voice người dẫn để chắc tinh tế không chậm; cảnh 08 vẫn cần review độc lập về an toàn tự hại trước khi gen voice/hình; patch bệnh đã sync cảnh 18; khung cuối/epilogue/credits đã sync cảnh 21–22 với T347 bản dài. Rủi ro còn mở cần owner quyết trước canonical hóa: runtime toàn phim dài, giá tiền chưa có neo tuyệt đối kiểm chứng theo thập niên 1930 dù quan hệ nội bộ đã khóa (hồi môn đủ vé + mười ngày; nợ 38 → 37,5 → 37 → 36,5 → 35 → 34 đồng; ba đồng là tiền riêng; vòng ngọc cầm đồ trả rẻ không đủ thoát nợ, bà chủ giữ để khóa người), bệnh phong tình của Kim/Huyền giữ ở mức ám chỉ đạo đức xã hội, không kết luận y khoa/trừng phạt.

---

## Runtime ước tính toàn phim cảnh 01–22 — chưa phải voice thật

Ước tính bằng đếm từ trong block VOICE T001–T348, cộng ghi nghỉ giây sau mỗi T. Không tính nhạc mở/kết, khoảng hình không thoại ngoài ghi nghỉ, màn đen epilogue giữ hình, hay tốc độ diễn riêng từng vai. Ba mốc 140/150/160 từ/phút là giả định đọc tiếng Việt tự nhiên để cảnh báo độ dài, không thay thế đo voice thật. Credits T348 đã tính trong VOICE.

- Tổng VOICE: **348 T**, **12.636 từ**
- Tổng ghi nghỉ: **237,85 giây** (3:58)
- Runtime ước tính 140 từ/phút + nghỉ: **94:13**
- Runtime ước tính 150 từ/phút + nghỉ: **88:12**
- Runtime ước tính 160 từ/phút + nghỉ: **82:56**
- Tỉ lệ từ: NGƯỜI DẪN **53,0%** (6.691 từ), HUYỀN gồm đọc nhật ký **19,0%** (2.404 từ), các vai khác **28,0%** (3.541 từ); riêng LƯU **3,9%** (492 từ).
- Gói C cảnh 19–20: **23 T**, **970 từ**, nghỉ **17,35 giây**, runtime mốc 150 từ/phút + nghỉ **6:45** (cảnh 19 2:03; cảnh 20 4:43).
- Gói D/E cảnh 21–22: **17 T**, **757 từ**, nghỉ **17,00 giây**, runtime mốc 150 từ/phút + nghỉ **5:20** (cảnh 21 2:57; cảnh 22 2:23). T347 câu hỏi khán giả bản dài 191 từ, nghỉ 2,00 s, một mình khoảng 1:18 ở mốc 150 từ/phút + nghỉ.
- Lượt tỉa trước đó chỉ cắt trùng kể hai lần và nén tâm lý người dẫn nói hộ quá dài ở cảnh 01–18; gói C/D/E sync nội dung đã duyệt, không dựa vào hình/âm để thay ý. Nhãn NGƯỜI KỂ ở bản trình gói D đã chuẩn hóa thành NGƯỜI DẪN ở T339/T340 để không tách thành vai voice thứ hai.

| Cảnh | T | Số T | Từ VOICE | Nghỉ (giây) | Runtime 150 từ/phút + nghỉ |
|---|---:|---:|---:|---:|---:|
| 01 — Hai người đàn ông tử tế | T001–T015 | 15 | 679 | 10,8 | 4:42 |
| 02 — Câu hỏi không ai trả lời | T016–T029 | 14 | 324 | 7,75 | 2:17 |
| 03 — Đôi đũa của mẹ | T030–T042 | 13 | 423 | 7,9 | 2:57 |
| 04 — Đôi giày đầu tiên | T043–T068 | 26 | 767 | 16,25 | 5:23 |
| 05 — Những câu hỏi kẹp trong sách | T069–T091 | 23 | 532 | 13,6 | 3:46 |
| 06 — Cánh cửa Huyền tự mở | T092–T112 | 21 | 794 | 13,5 | 5:31 |
| 07 — Giấu giếm và bàn trốn | T113–T132 | 20 | 618 | 11,85 | 4:19 |
| 08 — Thứ Bảy không đến | T133–T155 | 23 | 992 | 15,9 | 6:53 |
| 09 — Đám cưới không chú rể | T156–T181 | 26 | 755 | 15,95 | 5:18 |
| 10 — Tiếp đãi mặn mà hơn nữa | T182–T211 | 30 | 1.024 | 19,35 | 7:09 |
| 11 — Picnic đồi cỏ và chiếc xe bên cánh đồng | T212–T222 | 11 | 484 | 8,2 | 3:22 |
| 12 — Lá thư trình lên buổi sáng | T223–T241 | 19 | 715 | 12,7 | 4:59 |
| 13 — Ngày mười lăm và chuyến tàu vào Nam | T242–T247 | 6 | 523 | 5,35 | 3:35 |
| 14 — Mười ngày ở Sài Gòn và cuốn sổ nợ tên Hồng | T248–T263 | 16 | 810 | 12,5 | 5:37 |
| 15 — Cô Hồng ngoan lắm | T264–T275 | 12 | 423 | 7,45 | 2:57 |
| 16 — Cười lên, mắt cũng phải cười | T276–T286 | 11 | 386 | 7,3 | 2:42 |
| 17 — Ba đồng và bát chè của Duyên | T287–T297 | 11 | 354 | 7,1 | 2:29 |
| 18 — Thầy thuốc không nhìn thẳng mắt | T298–T308 | 11 | 306 | 10,05 | 2:12 |
| 19 — Áo trắng ngả vàng | T309–T318 | 10 | 288 | 7,4 | 2:03 |
| 20 — Mười bảy đêm viết tên thật | T319–T331 | 13 | 682 | 9,95 | 4:43 |
| 21 — Người đàn ông tử tế quá mười giờ | T332–T342 | 11 | 417 | 10,2 | 2:57 |
| 22 — Bình minh người lương thiện | T343–T348 | 6 | 340 | 6,8 | 2:23 |

**Cảnh báo độ dài:** toàn phim ước tính khoảng **82:56–94:13** tùy tốc độ đọc, mốc giữa 150 từ/phút là **88:12**, chưa tính nhạc mở/kết, khoảng hình không thoại ngoài ghi nghỉ và màn đen epilogue giữ hình. Audit 14–18 mở rộng cảnh 13 bằng đối chất ga, cổng nhà cha và bán hồi môn, đồng thời tỉa điểm danh motif cảnh 18–20 cùng narrator cảnh 10; bốn lỗi rẻ khung kể/Quý về Hà Nội/sổ tay thơ/giá chè đưa tổng từ về 12.417; review lần 2 sửa T002/T015/T149/T244/T347 đưa tổng từ lên 12.515; thêm 5 nhịp hài vào T007, T051/T052, T083/T084, T199/T200 và T265–T267 đưa tổng từ lên 12.528; gói hài trào phúng chọn lọc 9 điểm ở T005, T009, T020, T053, T165, T177, T252, T279 và T346 đưa tổng từ lên 12.636, nghỉ không đổi. Owner đã quyết không tỉa gói 8 điểm narrator lặp thông tin/giải thích quá sớm và phục hồi nguyên trạng các T146, T150, T161, T170, T211, T233, T255, T331. Cảnh dài nhất ở mốc 150 từ/phút: cảnh 10 **7:09**, cảnh 08 **6:53**, cảnh 14 **5:37**, cảnh 06 **5:31**, cảnh 04 **5:23**, cảnh 09 **5:18**. Cảnh 13 **3:35**, cảnh 18 **2:12**, cảnh 19 **2:03**, cảnh 20 **4:43**. T347 bản dài cần nghe voice thật để kiểm nhịp; không tự cắt mạnh chỉ vì dài, chỉ tỉa trùng lặp/tâm lý nói hộ nếu owner bảo.

**Kiểm cơ học gói F sau sync D/E:** 348 T liên tục T001–T348, không trùng/thiếu, mọi T có ghi nghỉ; 348 VOICE heads khớp 348 block trích dẫn; 138 block `[HÌNH/ÂM — KHÔNG ĐỌC: ...]` đúng format, 0 block ngoặc sai format; 0 cue AMB/FOLEY/NHẠC/LẶNG/J-L-CUT lọt vào VOICE; T101/T102 nguyên văn; thoại đắt bản cũ đoạn cuối nguyên văn; T347 bản dài nguyên văn; alias Hồng, Duyên gái mới riêng; bà chủ Sài Gòn/Hà Nội tách nhãn; không “cuốn vở” cho nhật ký Huyền, không cách gọi sai “nhà đèn đỏ”, không còn patch khung cuối chờ sync; không còn ý Lưu hiểu lầm im lặng thành đồng ý, tiền khăn tay trên bàn phòng Lưu, hay câu gây hiểu nhầm nợ còn ba đồng. Continuity đã khóa: Lưu biết Huyền bị nhốt/ép cưới và đã thử tới cổng bị người gác chặn; sách Lưu do mẹ mang từ phòng trọ về trao Huyền; tiền bỏ trốn gồm khăn tay của Huyền cộng khoản dành dụm riêng của Lưu; bà chủ Sài Gòn là chủ dãy phòng sau sân ứng tiền buồng/cơm/thuốc rồi đề nghị chuyển sang dãy sau; sổ nợ 38 → 37,5 → 37 → 36,5 → 35 → 34 đồng và ba đồng là tiền riêng; vòng ngọc từng mang cầm đồ bị trả rẻ không đủ sống, Huyền giữ để đối chất Tân, bà chủ giữ làm tin để khóa người. Nhãn khách tách theo chức năng cảnh (KHÁCH / KHÁCH GIẢNG LUÂN LÝ / KHÁCH LÀM THƠ / KHÁCH HÀ NỘI) và BẠN GÁI / BẠN GÁI CŨ tách theo giai đoạn, khi cast voice có thể dùng chung diễn viên phụ nếu muốn.
