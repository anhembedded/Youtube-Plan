# Làm Đĩ — Script Revision 2026-12-24 (cập nhật Tập 1 SC-01–SC-03.01 ngày 2027-01-02)

## QUY ƯỚC VOICE / DIRECTION — BẮT BUỘC KHI GEN

- **VOICE duy nhất được gen:** dòng có mã `Txxx · NGƯỜI NÓI · nghỉ 0,45 s` và ngay sau đó là block trích dẫn bắt đầu bằng dấu trích dẫn. Parser voice chỉ được trích đúng các block trích dẫn nằm dưới dòng mã Txxx; phần mã T, tên người nói và ghi nghỉ giây nằm ngoài block trích dẫn, tuyệt đối không đọc thành tiếng.
- **KHÔNG ĐỌC:** mọi block ngoặc vuông đều bắt đầu đúng `[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH <số> s · KHÔNG VOICE:` và tuyệt đối không đưa vào voice list, không gen voice, không đọc thành tiếng. Timeline AI bắt buộc tạo visual beat riêng đúng số giây ghi trong block, chạy AMB/FOLEY/SFX suốt beat, không gộp hình vào câu thoại trước/sau và không bỏ beat vì không có lời.
- Mọi âm thanh chỉ nằm trong block không đọc. Không dùng block trích dẫn cho âm thanh.
- Cảm xúc, tâm lý, gợi tình, tình tiết quan trọng khán giả cần nghe phải nằm trong VOICE của NGƯỜI DẪN hoặc thoại nhân vật. Ngoặc vuông chỉ chứa camera/hành động ngắn, ambience, Foley, nhạc có nguồn, khoảng lặng và chuyển cảnh.
- Ambience là bed theo địa điểm chạy qua cut, không chỉ establishing 2–4 giây. Nguồn âm nhìn thấy phải nghe thấy. Vùng lặng vẫn còn room tone rất nhẹ, trừ trang giấy trắng/màn đen ngắn. Âm thanh duck dưới thoại; gain sản xuất theo LUFS đo thật.
- **Phạm vi sync:** cảnh 01–20 theo nguyên tác mức 2, gồm khung cuối và credits (`SC-01 → SC-03.01` đã gộp bản làm lại bám nguyên tác ngày `2027-01-02`; `SC-04 → Epilogue` giữ nguyên). Đây là file làm việc, chưa sửa script repo canonical, chưa gen voice/hình, chưa push, chưa merge.
- **Chiến lược phát hành/kiếm tiền owner chốt 2026-12-24:** giữ nguyên nghệ thuật và gợi tình tinh tế trong script, chấp nhận video có thể bị giới hạn quảng cáo. Kênh mới ưu tiên khán giả, giờ xem, subscriber, niềm tin và định vị kênh hơn quảng cáo của riêng video flagship này. Vẫn phải tránh age restriction/strike/kéo sai khán giả bằng đóng gói reach-safe: title văn học/nhân vật lên trước, thumbnail nhật ký/giấy thú tội/hai nhẫn/cánh cửa thay vì cơ thể sexualized, 30 giây đầu sạch, hình cảnh nóng bằng bóng/gương/tay/vật chứng không zoom ngực/eo/hông hay áo sheer focal, voice không rên/thở gợi dục, description nêu ngữ cảnh văn học Vũ Trọng Phụng, báo Sông Hương, bản sách Mai Lĩnh 1939, khai self-certification trung thực và request human review nếu bị giới hạn.
- **Ghi nghỉ giây:** thoại thường qua lại nhanh 0,35–0,45 s; thoại đau/chậm và người dẫn chuyển ý 0,65–0,85 s; hook cuối cảnh 1,2–1,6 s; khoảng lặng đau đặc biệt 2,0–3,0 s dùng tiết chế. Ghi nghỉ là nhịp dự kiến cho voice/timeline, chưa phải thời lượng voice thật.
- **Nghỉ chuyển cảnh/chương:** ghi nghỉ sau T là toàn bộ khoảng lặng voice sau câu đó trước T kế, không cộng thêm nghỉ đầu cảnh riêng. Hook cuối cảnh 1,20–1,60 s; chuyển chương lớn/mốc đời 1,60–2,00 s chỉ khi thật cần; chuyển nhỏ cùng mạch 0,85–1,20 s; montage nén thời gian 0,45–0,65 s giữa các beat. Establishing hình, trang giấy trắng/màn đen giữ hình và J/L-cut ambience phải nằm trong khoảng nghỉ ấy, không cộng dồn thành khoảng chết; ambience cảnh mới vào trước hình (J-cut) hoặc ambience cảnh cũ kéo qua cut (L-cut) thì tai đã được dẫn, không kéo dài nghỉ thêm. Câu đầu cảnh mới vào hành động/thoại rủi ro sớm; nhảy thời gian lớn phải rõ mốc trong VOICE/montage, không trông cậy khoảng lặng dài.
- **Nguyên tắc cảnh nóng:** cảnh 06 đêm mưa với Lưu là cảnh nóng chi tiết của phần đầu. Trong cụm Kim/Tân chỉ ô tô cánh đồng ở cảnh 11 là cảnh nóng chi tiết; Kim nửa đời nửa đoạn, sex-appeal tủ gương và picnic đồi cỏ nói sơ, gợi nhẹ, trọng tâm là tâm lý Huyền sau đó.
- **Tên gọi:** Huyền giữ tên thật, không còn alias Hồng sổ nợ sau viết lại nguyên tác 2026-12-27. Vật chứng của Huyền là cuốn nhật ký/quyển vở. Địa điểm gọi là phố đèn đỏ hoặc ngôi nhà ở phố đèn đỏ.
- **Motif khóa:** cánh cửa buồng/phòng/cổng/rèm, thơ tám khổ của Quý, giày cao gót đầu tiên mòn gót, khăn tay tiền rồi rỗng, áo trắng, nhật ký giữ tên thật, giấy thú tội ép ký, hai nhẫn kim cương ném trả, va ly nhỏ, gương.

---

## Cảnh 01 — Mở khung — gặp lại

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 4 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Mở thẳng trong phòng đèn đỏ. Cửa mở, ánh đỏ tràn vào; Huyền áo dài ôm eo, son đỏ, tóc đen dài xõa, mắt khô nhìn thẳng. Cuốn nhật ký trên bàn. Quý đứng chết lặng, chiếc mũ rơi xuống sàn | AMB: room tone ngôi nhà ở phố đèn đỏ, tiếng hát xa qua vách, phố đêm ngoài cửa | FOLEY: cửa mở, mũ rơi chạm gạch, nhật ký đặt xuống bàn]

- **T001 · NGƯỜI DẪN · [Mở khung] · nghỉ 1,00 s**
  > Đừng kết tội em khi chưa đọc hết.
- **T001.01 · NGƯỜI DẪN · nghỉ 0,45 s**
  > Đó là câu đầu tiên Huyền nói với chúng tôi.
- **T001.01.01 · NGƯỜI DẪN · nghỉ 0,45 s**
  > Trong căn phòng ngậm ánh đèn đỏ. Áo dài ôm eo. Son đỏ.
- **T001.01.02 · NGƯỜI DẪN · nghỉ 0,45 s**
  > Ánh mắt khô và thẳng đến mức Quý đánh rơi cả chiếc mũ.
- **T002 · NGƯỜI DẪN · nghỉ 0,60 s**
  > Đây là cuốn nhật ký của một cô gái nhà lành, viết khi cô ở trong một ngôi nhà nơi phố đèn đỏ.
- **T002.01 · NGƯỜI DẪN · nghỉ 0,60 s**
  > Đọc hết, bạn sẽ phải chọn: lỗi ở cô ấy, hay ở tất cả những người buộc cô ấy phải ngoan.
- **T003 · QUÝ · nghỉ 0,60 s**
  > Huyền?
- **T004 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Phải. Chính là Huyền. Con gái ông phán, Nàng Thơ của cả trường năm nào.
- **T004.01 · NGƯỜI DẪN · [Gợi ý chữ nhỏ trên màn đen sau câu này: *LÀM ĐĨ · Vũ Trọng Phụng · Sông Hương 1936 · Mai Lĩnh 1939*] · nghỉ 0,85 s**
  > Hà Nội những năm một chín ba mươi, thời Pháp thuộc.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 3 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Giữ cận mặt Huyền một nhịp, rồi hình tối dần thành màn đen. Chỉ còn tiếng hát xa tắt dần và room tone. Trên nền đen hiện rất nhỏ: LÀM ĐĨ. Giữ đen đủ lâu để khán giả hiểu phim bắt đầu từ đây. Tiếng chén đũa trong nhà người kể vào trước hình bằng J-cut]

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 3 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Một giờ trước. Nhà người kể buổi tối, mâm cơm vừa dọn, Quý ngồi trước chén nước nóng | AMB: room tone nhà buổi tối, chén đũa dưới bếp, phố Hà Nội xa | FOLEY: ghế dịch, chén đặt xuống bàn, bếp lửa lách tách xa]

- **T005 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Nhưng khoan đã. Muốn biết vì sao chúng tôi gặp lại Huyền ở nơi này, phải quay về một giờ trước. Khi ấy, Quý còn ngồi trong nhà tôi.
- **T005.01 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Anh là bạn học cũ, nay dạy học tận thượng du, đã có vợ con, về Hà Nội ít hôm.
- **T005.02 · NGƯỜI DẪN · nghỉ 0,55 s**
  > Tôi bỏ học sớm, đi viết báo. Ăn cơm xong, vợ tôi còn lúi húi dưới bếp, tôi lấm lét nhìn trước nhìn sau rồi khẽ nháy Quý.
- **T005.03 · NGƯỜI DẪN · nghỉ 0,35 s**
  > Đi chơi nhé?
- **T005.04 · QUÝ · nghỉ 0,40 s**
  > Ừ, đi thì đi! Nhưng mà… đi đâu?
- **T005.05 · NGƯỜI DẪN · nghỉ 0,45 s**
  > Tửu, sắc, yên, và… đổ!
- **T005.06 · QUÝ · nghỉ 0,50 s**
  > Tối bất khả! Mày phải biết chứ, tao… hiện nay, ít ra tao cũng là một nhà mô phạm hẳn hoi rồi!
- **T005.07 · NGƯỜI DẪN · nghỉ 0,55 s**
  > Ông ghét nhất những quân đạo đức giả!
- **T007 · NGƯỜI DẪN · [Hài nhẹ · Gợi ý góc màn hình: *Tửu, sắc, yên, đổ = rượu, gái, thuốc phiện, cờ bạc*] · nghỉ 0,65 s**
  > Quý vênh mặt lên khinh bỉ tôi chứ không đáp. Ấy vậy mà rồi vẫn lẽo đẽo xuống bếp xin phép vợ tôi đi chơi phiếm, “vâng vâng” rõ ngoan trước lời dặn mười giờ về — xong là ra phố luôn.
- **T007.01 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Hai đứa đi qua mấy con phố tối, đến trước một ngôi nhà có ánh đèn đỏ hắt ra cửa.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 3 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Phố đèn đỏ ban đêm, hai người dừng trước cổng, nhạc và tiếng hát vọng ra từ trong nhà; người kể gõ cửa, Quý đứng lùi lại nửa bước | AMB: phố đêm, xe kéo xa, nhạc muffled trong nhà | FOLEY: then cổng mở, giày bước trên gạch]

- **T009 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Bà chủ dẫn chúng tôi vào một căn phòng nhỏ rồi khép cửa. Then cửa cài lại sau lưng.
- **T009.01 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Ánh đèn đỏ hắt lên tường. Khói thuốc lơ lửng. Rèm cửa lay nhẹ.
- **T009.02 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Trên bàn có chai rượu, ba chiếc ly và một chiếc ghế trống. Chúng tôi ngồi chờ.
- **T009.025 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Từ phòng bên, tiếng hát và tiếng đàn vọng qua vách. Ngoài hiên, mưa rơi rất nhẹ.
- **T009.026 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Rồi ngoài hành lang, tiếng guốc đi qua. Chậm dần. Và dừng lại sau cánh cửa.
- **T009.026.901 · NGƯỜI DẪN · [Tả cảnh] · nghỉ 0,65 s**
  > Quý giữ chặt vành mũ trên gối. Tôi rót rượu mà chưa uống. Hai người cùng nhìn cánh cửa khép.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 6 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Phòng nhỏ ánh đỏ, khói thuốc lơ lửng, rèm cửa lay nhẹ. Quý đặt mũ lên gối, hai tay giữ chặt vành mũ; người kể rót rượu nhưng chưa uống. Camera lia chậm qua ba chiếc ly và chiếc ghế trống đối diện, rồi dừng ở cánh cửa khép | AMB: room tone phòng kín, tiếng hát và đàn từ phòng bên vọng qua vách, mưa rất nhẹ ngoài hiên | FOLEY: then cửa khép, ghế gỗ dịch trên gạch, rượu rót vào ly, guốc bước ngoài hành lang rồi dừng | LẶNG: giữ cánh cửa khép một nhịp]

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 6 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Cửa mở chậm. Bóng người con gái đổ dài trên nền gạch, rồi tà áo dài đỏ sẫm, bàn tay giữ mép cửa, cuối cùng mới đến khuôn mặt: tóc đen dài xõa, son đỏ, mắt mệt mỏi bỡ ngỡ. Quý đứng bật dậy, chiếc mũ rơi xuống sàn, không ai cúi nhặt | AMB: tiếng hát phòng bên xa dần, room tone phòng đèn đỏ | FOLEY: bản lề cửa, guốc bước vào phòng, mũ rơi chạm gạch, ly rượu khẽ rung | LẶNG: giữ hai người nhìn nhau]

- **T009.027 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Cửa mở. Một người đàn bà mặc áo dài đỏ sẫm bước vào.
- **T009.028 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Mái tóc đen dài buông xuống vai. Môi tô son đỏ. Gương mặt phảng phất vẻ mệt mỏi.
- **T009.029 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Quý vừa nhìn thấy đã đứng bật dậy. Chiếc mũ rơi xuống nền gạch. Anh không cúi nhặt.
- **T009.030 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Chỉ nhìn người đàn bà ấy. Rồi khản cổ thất thanh.
- **T009.03 · QUÝ · nghỉ 0,85 s**
  > Huyền!
- **T009.04 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Huyền! Phải, chính là Huyền. Còn Huyền thì vẫn cứ bỡ ngỡ mãi, vì không nhớ được ra chúng tôi là ai.
- **T009.04.901 · NGƯỜI DẪN · [Tả cảnh] · nghỉ 0,65 s**
  > Tôi khẽ lay vai Quý, rồi nhẹ nhàng gọi cô vào ngồi cho đỡ ngượng.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 3 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Cận mặt cô gái dưới ánh đỏ, một bên mặt sáng, một bên chìm trong bóng. Cô bỡ ngỡ nhìn qua Quý rồi sang người kể, chưa nhận ra hai người bạn học cũ | AMB: room tone, tiếng hát xa qua vách | FOLEY: giọt nước ngoài hiên, ly rượu đặt xuống rất nhẹ]

- **T010 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Huyền ơi, em còn nhớ ra các anh không? Em vào hẳn đây đi.
- **T010.001 · HUYỀN · nghỉ 0,65 s**
  > Trông các anh quen lắm!
- **T010.901 · NGƯỜI DẪN · [Tả cảnh] · nghỉ 0,85 s**
  > Tôi nhắc tên Quý, bạn học cũ năm nào, rồi buột miệng kể hồi ấy anh thương em lắm — mà chắc đến giờ vẫn còn thương. Huyền sực nhớ ra, cười tái nhợt, nói khẽ như đang tự thương thân.
- **T010.002 · HUYỀN · nghỉ 0,85 s**
  > Khổ quá! Cái thân đời em nào còn có ra gì mà vẫn cứ có người thương yêu em như thế! Người nào thương yêu em cũng chỉ làm cho em càng khổ tâm mà thôi.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 3 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Quý đứng sững giữa phòng, vai chùng xuống, mắt đỏ nghẹn ngào nhìn cô; giữa hai người là khoảng gạch lạnh dưới ánh đèn đỏ | AMB: room tone phòng đèn đỏ, mưa nhẹ ngoài hiên | LẶNG: giữ khoảng cách giữa hai người]

- **T010.01 · QUÝ · nghỉ 1,10 s**
  > Tôi hỏng duyên phận đã đành, cớ sao người tôi yêu quý nhất đời lại cũng đến nỗi này được!

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 3 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Huyền lặng đi, mắt ướt nhìn Quý một nhịp rồi đưa tay lau nhanh khóe mắt; cả căn phòng im phăng phắc dưới ánh đèn đỏ | AMB: room tone phòng đèn đỏ, tiếng hát phòng bên rất xa | LẶNG: giữ hai người đối diện trong nước mắt]

- **T011 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Thế là Huyền cũng sụt sịt khóc.
- **T011.01 · HUYỀN · nghỉ 1,00 s**
  > Em cảm ơn anh… vâng, cảm ơn anh. Em chỉ biết có cảm ơn mà thôi, chứ cũng chả biết làm thế nào mà đáp lại tấm lòng quý hóa của anh cho được!

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 3 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Sau câu cảm ơn, Huyền lặng lẽ quay vào trong, bóng áo dài đỏ khuất sau rèm cửa; Quý vẫn đứng lặng giữa phòng. Một lát sau cô trở ra, ngồi xuống chiếc ghế trống, đặt cuốn nhật ký sờn gáy lên bàn trước mặt người kể | AMB: tiếng guốc xa dần sau rèm, tiếng hát phòng bên vọng qua vách | FOLEY: rèm cửa lay, ngăn kéo mở rất khẽ, ghế dịch nhẹ, nhật ký trượt trên mặt bàn | LẶNG: khép cao trào nước mắt, hạ nhịp]

- **T011.901 · NGƯỜI DẪN · [Tả cảnh] · nghỉ 0,85 s**
  > Cô lặng lẽ vào sau rèm một lát, rồi trở ra ngồi xuống chiếc ghế trống. Trước mặt tôi, cô đặt nhẹ một cuốn nhật ký đã sờn gáy, tay rời bìa vở rất chậm.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 3 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Huyền ngồi lặng, ánh nhìn yếu ớt và trầm tĩnh qua cuốn nhật ký hướng sang người kể rồi sang Quý. Không ai trả lời. Cuốn nhật ký nằm giữa bàn, dưới ánh đèn đỏ | AMB: room tone, tiếng hát rất xa qua vách | LẶNG: giữ ánh nhìn của Huyền]

- **T012 · NGƯỜI DẪN · nghỉ 1,40 s**
  > Cả câu chuyện đời cô nằm trong đó. Tại sao con gái một nhà tử tế lại đến nông nỗi này? Thiên hạ chỉ buông một chữ: “Tại nó hư.” Nhưng mà… vì sao nó hư? Tôi mở trang đầu.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 4 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Cận bìa nhật ký sờn, sợi chỉ buộc gáy và bàn tay người kể mở trang đầu. Màu sắc trở lại theo tiếng lật trang vở; trang giấy trắng hòa thành sân trường, tiếng trống trường vào J-cut | AMB: room tone phòng đèn đỏ chuyển sang sân trường, ve kêu, học trò xa | FOLEY: bìa sách mở, trang giấy lật, trống trường gõ xa]

---

[HÌNH/ÂM — KHÔNG ĐỌC · KHÔNG VOICE · PRODUCTION TAKE CẢNH 01 (2026-12-29): bảng take 34 hình của Cảnh 01 (frame nào dùng file nào, trạng thái cập nhật 2027-01-02: kiểm lại delta sau khi gộp bản làm lại Tập 1) ghi đầy đủ trong `06_COMIC_PAGE_DIRECTION.md`, mục `Take SC-01 — file hình dùng cho từng frame` ngay sau bảng pilot SC-01, ảnh ở `images/sc01-20261229/`. Không ghi bảng take vào file kịch bản khóa này để tránh làm bẩn thoại/T lines và tránh hai bản take lệch nhau. Trạng thái lúc ghi: 29 hình bản 1 giữ nguyên (Minor không gen lại theo owner chốt) + KF06a/KF04e/KF08a đã gen lại cập nhật 2027-01-02: kiểm lại delta sau khi gộp bản làm lại Tập 1 + KF04b/KF04h đang gen lại theo ý owner, chưa chốt take; KF12b-v3/KF12c loại khỏi timeline]

---

## Cảnh 02 — Câu hỏi không ai trả lời


[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 4 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Sân trường Hà Nội buổi sáng, nắng qua hàng cây, học trò áo trắng qua lại. Huyền mười sáu tuổi áo dài trắng, tóc đen dài xõa, cặp sách ôm trước ngực; lớp học lễ nghĩa qua cửa sổ | AMB: sân trường, ve kêu, trống xa, học trò rì rào chạy qua cut | FOLEY: giấy bút trong lớp, thước kẻ chạm bàn, guốc học trò trên sân]

- **T012.902 · NGƯỜI DẪN · [Chuyển cảnh văn học] · nghỉ 0,85 s**
  > Trang giấy trắng mở ra. Tiếng hát qua vách xa dần. Thay vào đó là tiếng trống trường, tiếng ve, và nắng sớm trên sân gạch.
- **T016 · NGƯỜI DẪN · [Tả cảnh] · nghỉ 0,65 s**
  > Huyền mười sáu tuổi, áo dài trắng, tóc đen dài xõa xuống lưng, cặp sách ôm trước ngực như một tấm khiên.
- **T016.01 · NGƯỜI DẪN · nghỉ 0,75 s**
  > Nó đẹp, ngoan, đứng đắn, con nhà lương thiện, con một ông phán, cháu một ông đốc tờ… Chúng tôi đã ngầm tôn Huyền là một nữ lang hoàn toàn…

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 4 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Lớp học Hà Nội những năm 1930, áo dài trắng, bàn gỗ, cửa sổ mở ra sân trường. Huyền ngẩng lên nhìn bảng; ở bàn sau, Quý và người kể còn trẻ vội cúi xuống vở. Cận bài thơ tám khổ viết dở, nhiều chữ bị gạch sửa | AMB: room tone lớp học, ve kêu ngoài sân, học trò rì rào | FOLEY: bút viết trên giấy, trang vở lật vội, thước kẻ chạm bàn]

- **T017 · NGƯỜI DẪN · [Hài nhẹ] · nghỉ 0,45 s**
  > Cả lớp năm ấy có một quy luật ngầm: Huyền cứ ngẩng lên là mấy ông bàn sau tự động biến thành thi sĩ.
- **T017.01 · NGƯỜI DẪN · nghỉ 0,55 s**
  > Chép bài thì ít. Làm thơ tặng Huyền thì nhiều.
- **T018 · QUÝ · [Bài thơ tám khổ] · nghỉ 0,45 s**
  > Mày thấy không, tao mới làm tặng cô ấy bài thơ tám khổ.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 3 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Quý trẻ chìa vở thơ cho người kể xem, rồi vội úp lại khi Huyền quay xuống. Huyền không hề biết, chỉ cúi xuống chép bài, tóc đen dài đổ qua vai áo trắng | AMB: lớp học room tone, ve ngoài sân | FOLEY: vở úp xuống bàn, giấy sột soạt, bút chì lăn trên mặt gỗ]

- **T019 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Bài thơ tám khổ ấy Quý cất kỹ tới tận cuối năm, không dám đưa. Cứ lẩm nhẩm mong người ta hiểu lòng — mà người ta còn chưa biết mình tồn tại.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 4 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Tan học, học trò áo trắng ùa ra sân, nắng chiều qua hàng cây. Huyền ôm cặp đi giữa sân trường, gọn gàng và sạch sẽ. Tiếng trống tan trường tắt dần, thay bằng tiếng đồng hồ quả lắc nặng trịch trong nhà ông phán | AMB: sân trường chuyển sang room tone nhà buổi chiều, xe kéo xa ngoài phố | FOLEY: trống trường, guốc học trò trên sân, cổng nhà mở, đồng hồ quả lắc]

- **T020 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Cả trường giữ hình ảnh Huyền y như thế: gọn gàng, sạch sẽ, không một vết xước. Cho tới khi cô tan học và bước chân về nhà.
- **T020.901 · NGƯỜI DẪN · [Tả cảnh] · nghỉ 0,65 s**
  > Nhà ông phán có đèn điện sáng trưng, đồ gỗ Tây bóng loáng. Khá giả và tân thời bên ngoài, cổ hủ bên trong.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 4 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Huyền ôm cặp qua cổng nhà ông phán. Ngoài cổng có đèn điện và bóng chiếc xe nhà sơn đen, trong nhà đồ gỗ kiểu Tây, đồng hồ quả lắc, bàn ghế ngay ngắn. Cha Huyền đứng ở phòng khách, bộ vét thẳng tắp, cổ áo phẳng, giày bóng. Hiện thẻ chú thích góc màn hình 2–3 giây, không át phụ đề: ÔNG PHÁN (1930s) | AMB: room tone nhà buổi chiều, phố xa ngoài cổng, đồng hồ quả lắc | FOLEY: cổng mở, guốc bước trên gạch, cửa nhà khép]

- **T020.01 · NGƯỜI DẪN · [Hài khô] · nghỉ 0,45 s**
  > Mở cửa nhà ra, thứ đầu tiên đập vào mắt không phải sự bình yên — mà là bộ vét thẳng tắp như thước kẻ của cha cô.
- **T020.02 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Trong nhật ký, Huyền kể: Thầy em mỗi ngày bốn buổi chễm chệ trên chiếc xe nhà sơn đen từ nhà ra đi hoặc từ sở về nhà, và mỗi khi nói đến thầy em, ai cũng gọi là “ông Phán”.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 4 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Lia chậm từ đèn điện ngoài cổng, bộ vét của cha, bàn ghế kiểu Tây, rồi dừng ở cánh cửa buồng khép và mẹ Huyền cúi đầu khâu áo | AMB: room tone nhà buổi chiều, đồng hồ quả lắc rõ dần | FOLEY: công tắc đèn điện, cửa buồng khép rất nhẹ]

- **T020.04 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Huyền lớn lên trong ngôi nhà ấy. Ban ngày, cô học cách làm một đứa con gái ngoan. Tối về, cha mẹ đóng cửa buồng, còn cô nằm nghe tiếng đồng hồ quả lắc ngoài phòng khách. Không ai thấy có gì cần phải giải thích.
- **T020.05 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Nhưng tuổi dậy thì không chịu yên như thế. Càng lớn, Huyền càng nhận ra người lớn có một đời sống khác sau cánh cửa buồng. Ai cũng biết, chỉ riêng cô là không được hỏi. Thắc mắc ấy thật ra đã nhen từ hồi cô còn bé xíu, khi mẹ cô sắp sinh thêm em.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 4 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Hồi Huyền còn thơ bé, buổi chiều nắng nghiêng qua khung cửa gỗ. Mẹ Huyền bụng lùm lùm ngồi khâu áo, mũi kim đều tăm tắp. Bé Huyền đứng cạnh mẹ, ngước lên nhìn mẹ ngây thơ | AMB: room tone nhà buổi chiều, đồng hồ quả lắc, phố xa | FOLEY: kim chỉ qua vải đều đặn, kéo cắt chỉ đặt trên bàn]

- **T021 · NGƯỜI DẪN · nghỉ 0,55 s**
  > Hồi còn thơ, thấy bụng mẹ mỗi ngày một to, lại nghe bàn chuyện vào nhà thương, Huyền ngây thơ hỏi ngay.
- **T021.01 · HUYỀN · nghỉ 0,40 s**
  > Me ơi, sao bụng me lại to thế?
- **T021.02 · NGƯỜI DẪN · nghỉ 0,35 s**
  > Me em gọi em lại gần, hiền từ xoa đầu em, khẽ đáp:
- **T021.03 · MẸ HUYỀN · nghỉ 0,45 s**
  > Vì chị Huyền sắp có em bé nữa đấy, chị Huyền ạ.
- **T021.04 · HUYỀN · nghỉ 0,40 s**
  > Me có gãy tay đâu mà đi nhà thương?
- **T021.05 · MẸ HUYỀN · nghỉ 0,45 s**
  > Vào nhà thương để đẻ em bé, chị Huyền à.
- **T021.06 · HUYỀN · nghỉ 0,35 s**
  > Em bé ở đâu?
- **T021.07 · MẸ HUYỀN · nghỉ 0,45 s**
  > Ở trong bụng me đây.
- **T021.08 · NGƯỜI DẪN · nghỉ 0,50 s**
  > Em càng kinh ngạc. Em cho là người lớn nói dối em — vì bất cứ lúc nào, bất cứ việc gì, người lớn cũng chỉ nói dối. Em bèn nói gọn:
- **T021.08.1 · HUYỀN · nghỉ 0,35 s**
  > Chỉ dối!
- **T021.08.2 · CÔ EM *(em gái cha)* · nghỉ 0,45 s**
  > Thật đấy, em bé trong bụng me ấy.
- **T021.08.3 · HUYỀN · nghỉ 0,40 s**
  > Thế nó bú vào đâu? Sao không thấy nó khóc?
- **T021.08.4 · MẸ HUYỀN · nghỉ 0,40 s**
  > Đẻ xong nó mới bú chứ!
- **T021.08.5 · HUYỀN · nghỉ 0,40 s**
  > Thế đẻ ra bằng chỗ nào?
- **T021.08.6 · NGƯỜI DẪN · nghỉ 0,35 s**
  > Đến đây mẹ nín. Cô em cười mà bảo:
- **T021.08.7 · CÔ EM · nghỉ 0,45 s**
  > Đẻ ra đằng nách.
- **T021.08.8 · HUYỀN · nghỉ 0,40 s**
  > Làm thế nào thì có con?
- **T021.08.9 · NGƯỜI DẪN · nghỉ 0,35 s**
  > Mẹ chưa kịp đáp, thầy em đã sa sầm nét mặt:
- **T021.08.10 · CHA HUYỀN · nghỉ 0,70 s**
  > Thế mà cũng nói mãi được! Đi chơi! Đi ngay!

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 3 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Vườn sau nhà buổi sáng, chuồng gà gỗ cạnh giàn mướp. Bé Huyền đứng ngẩn nhìn con gà mái xù lông đẻ một quả trứng trắng; vú già bưng rổ quần áo bước vào phơi bên hàng rào | AMB: vườn trưa yên ả, tiếng gà cục tác xa | FOLEY: bước chân trên đất, vải quần áo rũ phơi trên dây]

- **T021.08.11 · NGƯỜI DẪN · nghỉ 0,55 s**
  > Sự sợ hãi không làm em bớt tò mò. Ít lâu sau, ra vườn sau chơi, Huyền tình cờ xem được con gà mái đẻ trứng. Thấy vú già vào phơi quần áo, em phô ngay chuyện — thì bị mắng là cứ xem gà đẻ rồi lang ben ăn mặt. Rồi vú già làu nhàu:
- **T021.08.12 · VÚ GIÀ · nghỉ 0,45 s**
  > Nó ăn no thì đẻ chứ làm sao nữa! Nó đẻ đằng đít chứ còn đằng nào nữa!
- **T021.08.13 · HUYỀN · nghỉ 0,40 s**
  > Sao nó không đẻ gà con mà lại đẻ trứng?
- **T021.08.14 · VÚ GIÀ · nghỉ 0,40 s**
  > Đẻ trứng rồi trứng mới nở ra gà con.
- **T021.08.15 · HUYỀN · nghỉ 0,35 s**
  > Thế me cũng đẻ ra trứng như gà à?
- **T021.08.16 · VÚ GIÀ · nghỉ 0,30 s**
  > Ừ!
- **T021.08.17 · HUYỀN · nghỉ 0,40 s**
  > Thế me đẻ đằng nào? Có như gà không?
- **T021.08.18 · VÚ GIÀ · nghỉ 0,55 s**
  > Me đẻ đằng bụng. Thôi, đi chơi, hỏi ít chứ!
- **T021.08.19 · NGƯỜI DẪN · nghỉ 0,60 s**
  > Thế là từ đấy, em bắt đầu không tin lời mẹ nữa — chỉ còn yên trí rằng muốn đẻ con thì cứ việc ăn cho rõ no. Và do sự ấy, em đã bị một trận đòn nhục nhã.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 3 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Mâm cỗ ngày giỗ đông họ hàng. Bé Huyền ngồi ngay ngắn bên bàn ăn. Đối diện là một cô giáo trẻ đẹp đỏ bừng mặt cạnh đĩa nộm; người lớn quanh mâm có kẻ tủm tỉm cười, có kẻ trừng mắt giận dữ | AMB: nhà có giỗ đông người, chén đũa lách cách | FOLEY: đũa đặt xuống bát, ghế khẽ cọt kẹt | LẶNG: cả mâm sững lại sau câu nói của Huyền]

- **T021.08.20 · NGƯỜI DẪN · nghỉ 0,55 s**
  > Bữa giỗ họ hàng đông lắm. Dưới bếp, Huyền nghe chị phô với anh rằng cô giáo trẻ đẹp kia từng chửa hoang một lần — em chẳng hiểu chữ hoang, chỉ biết cô ấy đã đẻ. Đến lúc ăn cỗ, cô giáo cười bảo:
- **T021.08.21 · CÔ GIÁO · nghỉ 0,45 s**
  > Đĩa nộm ngon lắm, lúc nãy ở dưới bếp tôi đã ăn vụng mãi.
- **T021.08.22 · HUYỀN · nghỉ 0,50 s**
  > Dì ăn vụng thế, nhỡ quá no mà đẻ em bé thì xấu lắm.
- **T021.08.23 · NGƯỜI DẪN · nghỉ 0,45 s**
  > Cô giáo đỏ cả mặt. Thấy chị tủm tỉm cười, Huyền ngây thơ nói tiếp:
- **T021.08.24 · HUYỀN · nghỉ 0,40 s**
  > Nay mai me cháu cũng đẻ, mà chắc là đẻ ra trứng.
- **T021.08.25 · CẢ NHÀ · nghỉ 0,65 s**
  > Câm ngay! Rõ con nhà vô phúc!

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 3,5 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: [KHÔNG HÀI] Buổi tối, ánh đèn dầu vàng sẫm trong buồng ngủ. Bé Huyền nằm úp mặt trên giường gỗ, tay nắm chặt mép chiếu; bóng thầy em cao lớn đứng bên cạnh, tay cầm cây xe điếu. Cắt nhanh ra bóng cửa khép, không tả bạo lực trực diện | AMB: room tone tối đặc, đồng hồ quả lắc chậm nặng | FOLEY: tiếng xe điếu chạm gỗ đanh gọn xa nhịp, hơi thở nín khóc | LẶNG: giữ bóng tối một nhịp dài sau roi thứ mười]

- **T021.08.26 · NGƯỜI DẪN · [KHÔNG HÀI] · nghỉ 0,70 s**
  > Tối hôm ấy, thầy em bắt em lên giường nằm, cầm xe điếu, bảo từ rày không được nói láo như thế, và vụt em mười cái. Mỗi lần vụt lại điểm một câu:
- **T021.08.27 · CHA HUYỀN · [KHÔNG HÀI] · nghỉ 0,80 s**
  > Mày nhớ chưa?
- **T021.08.28 · NGƯỜI DẪN · [KHÔNG HÀI] · nghỉ 0,90 s**
  > Cố nhiên em nhớ trận đòn ấy mãi đến bây giờ. Vì đó là lần đầu thầy em đánh em, và cũng là lần đầu em phải oán ghét thầy em. Em chỉ còn sợ mà thôi, chứ không thể nào yêu thầy em như xưa được nữa. Lúc phải đòn, em muốn cãi, lại cấm cả khóc nữa.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 2,5 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Chuyển sang Huyền lớn hơn ngồi cạnh mẹ khâu áo. Mũi kim trên tay mẹ khựng hẳn lại. Bà vẫn cúi gằm, không ngẩng lên nhìn con. Đồng hồ quả lắc nghe rõ hơn trong khoảng lặng | AMB: room tone, đồng hồ quả lắc | FOLEY: kim dừng giữa vải, chỉ căng rất nhẹ | LẶNG: giữ mũi kim khựng]

- **T021.09 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Lúc còn bé, mẹ còn xoa đầu mà dỗ dành qua chuyện. Đến khi Huyền lớn hơn, cũng câu hỏi ấy mà chẳng còn ai chịu cười hiền nữa. Một buổi chiều khác, nghe cô ngập ngừng hỏi chuyện vợ chồng sau cánh cửa buồng, mũi kim trên tay mẹ khựng hẳn lại. Bà vẫn cúi gằm, không ngẩng lên nhìn con.
- **T022 · MẸ HUYỀN · nghỉ 0,45 s**
  > Con gái con đứa! Hỏi những chuyện ấy làm gì?
- **T023 · HUYỀN · nghỉ 0,45 s**
  > Con chỉ muốn biết thôi. Sao ai cũng biết mà chẳng ai chịu nói?

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 2,5 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Huyền vẫn ngồi yên, mắt nhìn mẹ. Mẹ gấp chiếc áo ngay ngắn hơn mức cần thiết, tay đặt lên mép bàn, không trả lời | AMB: room tone, đồng hồ quả lắc | FOLEY: vải gấp sột soạt, kéo cắt chỉ chạm mặt bàn | LẶNG: mẹ né câu trả lời]

- **T024 · MẸ HUYỀN · nghỉ 0,65 s**
  > Bao giờ lấy chồng khắc rõ. Vào buồng học bài!
- **T024.901 · NGƯỜI DẪN · [Tả cảnh] · nghỉ 0,65 s**
  > Cửa buồng khép lại trước mặt Huyền. Tiếng cắt chỉ của mẹ cũng im bặt.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 4 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Huyền ôm cặp đi vào buồng. Cánh cửa buồng khép lại trước mặt cô. Ngoài phòng khách, mẹ cầm kéo cắt chỉ, tiếng kéo kêu tách một tiếng rồi im bặt. Đóng băng nhẹ khung hình cánh cửa buồng, hạ màu, giọng người dẫn gần lại | AMB: room tone mỏng dần, đồng hồ quả lắc | FOLEY: cửa buồng khép, kéo cắt chỉ kêu tách | LẶNG: giữ cánh cửa buồng khép]

- **T024.02 · NGƯỜI DẪN · [Mỉa mai gọn] · nghỉ 0,55 s**
  > Công, dung, ngôn, hạnh nghe rất sang; nói trắng ra là phải đẹp, phải khéo, phải ít nói, phải biết nhường.
- **T025 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Họ gọi tò mò là hư, gọi im lặng là ngoan. “Khắc rõ” nghe như lời dạy, thật ra là cách người lớn trốn một câu hỏi khó. Còn đứa trẻ thì chỉ học được hai điều: cơ thể mình là chuyện đáng xấu hổ, và câu trả lời phải tự đi nhặt ngoài đường.
- **T025.01 · NGƯỜI DẪN · [Chuyển cảnh] · nghỉ 0,55 s**
  > Vài tháng sau, Huyền lại làm một chuyện khiến cả nhà nổi sóng.
- **T025.02 · NGƯỜI DẪN · [Điểm nhấn cuối cảnh] · nghỉ 0,85 s**
  > Lần này không phải bằng một câu hỏi. Chỉ bằng một thứ rất nhỏ cô mặc trên người, nhỏ đến mức cha cô nhìn thấy là gọi thẳng con gái mình là đồ đĩ.

---

[HÌNH/ÂM — KHÔNG ĐỌC · KHÔNG VOICE · PRODUCTION TAKE CẢNH 02 (2026-12-29): bảng take 32 hình của Cảnh 02 (frame nào dùng file nào, trạng thái cập nhật 2027-01-02: kiểm lại delta sau khi gộp bản làm lại Tập 1) ghi đầy đủ trong `06_COMIC_PAGE_DIRECTION.md`, mục `Take SC-02 — file hình dùng cho từng frame` ngay sau bảng master SC-02, ảnh ở `images/sc02-20261229/`. Không ghi bảng take vào file kịch bản khóa này để tránh làm bẩn thoại/T lines và tránh hai bản take lệch nhau. Trạng thái lúc ghi: QA độc lập PASS 16 / Minor 16 / Major 0 / Critical 0, Minor giữ nguyên không gen lại theo quy tắc owner, cập nhật 2027-01-02: kiểm lại delta sau khi gộp bản làm lại Tập 1 (QA nội bộ không phải owner duyệt)]

---

## Cảnh 03 — Cái quần trắng


[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 3 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Phòng khách nhà ông phán buổi chiều, nắng nghiêng qua khung cửa, đồng hồ quả lắc. Cha ngồi đọc báo. Huyền ôm cặp từ ngoài sân bước vào, áo dài trắng, tóc đen dài đổ qua vai, quần trắng thay quần thâm, đi ngang qua cha | AMB: room tone nhà buổi chiều, đồng hồ quả lắc, phố xa ngoài cổng | FOLEY: báo giấy sột soạt, guốc Huyền bước trên gạch]

- **T025.902 · NGƯỜI DẪN · [Chuyển cảnh văn học] · nghỉ 0,85 s**
  > Tiếng trống tan trường tắt sau lưng. Con phố nhỏ dần. Rồi chỉ còn tiếng đồng hồ quả lắc trong nhà ông phán, đều đều như đếm từng ngày con gái lớn lên.
- **T030 · NGƯỜI DẪN · [Tả cảnh] · nghỉ 0,65 s**
  > Vài tháng sau, vào một buổi chiều yên ả, nắng nghiêng qua khung cửa, tiếng đồng hồ quả lắc đều đều trong phòng khách. Huyền ôm cặp đi ngang qua cha, dáng vẻ chẳng có gì khác mọi ngày. À, chỉ trừ một chuyện nhỏ. Hôm ấy, cô mặc quần trắng thay vì quần thâm.
- **T030.01 · NGƯỜI DẪN · [Hài nhẹ] · nghỉ 0,50 s**
  > Với Huyền, đó chỉ là một chiếc quần hợp mốt. Nhưng với cha cô, hình như cả nền nếp gia phong đang gặp nguy hiểm. Ông đặt tờ báo xuống, trừng mắt nhìn con gái.
- **T031 · CHA HUYỀN · nghỉ 0,45 s**
  > Huyền. Đứng lại.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 2 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Huyền khựng lại giữa phòng khách, tay siết quai cặp, quay nhìn cha, chưa hiểu chuyện gì | AMB: room tone lặng dần, đồng hồ quả lắc | FOLEY: guốc dừng trên gạch, quai cặp siết trong tay]

- **T031.01 · HUYỀN · nghỉ 0,40 s**
  > Thưa thầy, gọi con ạ?
- **T031.02 · CHA HUYỀN · nghỉ 0,45 s**
  > Mày mặc cái gì thế kia?
- **T031.02.901 · NGƯỜI DẪN · [Tả cảnh] · nghỉ 0,65 s**
  > Huyền cúi nhìn xuống mình. Lúc ấy cô mới hiểu cha đang nói đến cái quần trắng.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 2 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Huyền cúi xuống nhìn mình, rồi mới hiểu cha đang nói chiếc quần trắng | AMB: đồng hồ quả lắc | FOLEY: vải áo khẽ sột soạt]

- **T033 · CHA HUYỀN · nghỉ 0,50 s**
  > Đồ đĩ! Tao đã cho phép mày ăn mặc như thế đấy à?
- **T034 · MẸ HUYỀN · nghỉ 0,50 s**
  > Con nhà làm ăn mà quần với áo như thế ai người ta dám rước đi nữa?
- **T034.01 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Huyền chưa dám cãi một lời. Cô chỉ đứng yên, tay siết chặt quai cặp. Cha cô im lặng, cái im lặng của người đàn ông quen dùng khinh bỉ thay cho lý lẽ.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 4 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Cả phòng khách lặng đi. Huyền đứng yên tay siết quai cặp, cha nhìn con gái, mẹ im lặng phía sau. Đóng băng nhẹ khung hình Huyền trong quần trắng, hạ màu, giọng người dẫn gần lại | AMB: room tone mỏng dần, chỉ còn đồng hồ quả lắc | FOLEY: guốc dừng hẳn, vải áo khẽ động | LẶNG: giữ khung hình Huyền trong quần trắng]

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 3 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Cảnh phố Hà Nội 1930: con gái nhà lành quần thâm răng đen đi kín đáo qua phố, cắt sang thiếu nữ tân thời quần trắng răng trắng phấn son giày cao gót được đàn ông ngoái nhìn | AMB: phố Hà Nội xưa, xe kéo, chuông tàu điện xa | FOLEY: guốc trên vỉa hè, giày cao gót gõ nhịp]

- **T034.05 · NGƯỜI DẪN · [Mỉa mai] · nghỉ 0,55 s**
  > Nhưng khổ nỗi, thời ấy người ta lại thích gắn đạo đức vào màu quần.
- **T034.06 · NGƯỜI DẪN · nghỉ 0,55 s**
  > Quần thâm, răng đen thì được xem là nền nếp, đoan trang. Còn quần trắng, răng trắng, giày cao gót, phấn son lại gắn với hình ảnh những cô gái tân thời, những người bắt đầu sống khác với khuôn phép cũ.
- **T034.07 · NGƯỜI DẪN · nghỉ 0,55 s**
  > Mà trong mắt một số người, cứ tân thời là đua đòi. Đua đòi là hư hỏng. Hư hỏng thì… thôi, khỏi cần điều tra thêm.
- **T034.07.901 · NGƯỜI DẪN · [Tả cảnh] · nghỉ 0,65 s**
  > Sau cổng, hàng xóm xì xào với nhau.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 3 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Cận chiếc quần trắng dưới tà áo dài, rồi cận miệng cha mắng, mẹ lo lắng, hàng xóm xì xào sau cổng | AMB: room tone nhà ông phán, đồng hồ quả lắc | FOLEY: tiếng xì xào rất xa, cổng khẽ động]

- **T034.08 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Thế là từ một cái quần trắng đến chữ “đĩ”, người ta chỉ cần đúng một câu mắng.
- **T035 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Từ hôm ấy, Huyền vẫn mặc quần trắng. Cha mẹ vẫn lườm nguýt, nhưng nói mãi hóa nhàm, dần dần cũng không ai bắt bẻ nữa.
- **T035.01 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Cô thắng được chiếc quần trắng, nhưng lại mất dần lòng tin yêu của họ hàng, bạn thân, những người nhất nhất coi quần trắng là dấu hiệu hư thân mất nết.
- **T035.02 · NGƯỜI DẪN · nghỉ 1,20 s**
  > Giá họ đừng nghiệt ngã quá, biết vừa phải, đừng dồn con bé vào góc, có lẽ Huyền đã không đến nỗi nào. Nhưng vì họ quá đáng, cô yên trí họ là hủ bại mất rồi. Từ đó, cả những lời khuyên đáng nghe nhất cũng không còn giá trị với cô nữa.
- **T035.02.1 · NGƯỜI DẪN · nghỉ 1,00 s**
  > Trong nhật ký, Huyền tự viết: Em đã nói, sự hư hỏng của em bắt đầu bằng cái quần trắng, đó không là điều vu khoát. Vì rằng nó thay đổi hẳn quan niệm về y phục và cử chỉ của em, và mở đầu cho cái tự do, sự xã giao, sự ham mê hình sắc — nói tóm lại thì đủ cái thói xấu ngụ trong hai chữ tân thời.
- **T035.03 · NGƯỜI DẪN · [Áo trắng giày đầu] · nghỉ 0,85 s**
  > Năm ấy Huyền có chiếc áo trắng cô thích nhất, và đôi giày cao gót đầu tiên trong đời. Cô giữ cả hai như giữ một phần tuổi trẻ.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 5 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Chuỗi hình vài tháng sau: Huyền vẫn mặc quần trắng bước qua phòng khách nhiều lần, cha mẹ lườm nguýt rồi quay đi, họ hàng xì xào sau lưng. Cuối cảnh Huyền bước ra cổng trong nắng chiều, tà quần trắng lướt qua nền gạch | AMB: room tone nhà buổi chiều chuyển sang sân nhà, phố xa | FOLEY: guốc bước trên gạch, cổng mở, tiếng xì xào xa dần]

---

[HÌNH/ÂM — KHÔNG ĐỌC · KHÔNG VOICE · PRODUCTION TAKE CẢNH 03 (2026-12-29): bảng take 34 hình của Cảnh 03 (frame nào dùng file nào, QA PASS 17 · Minor 17 · Major 0, cập nhật 2027-01-02: kiểm lại delta sau khi gộp bản làm lại Tập 1) ghi đầy đủ trong `06_COMIC_PAGE_DIRECTION.md`, mục `Take SC-03 — file hình dùng cho từng frame`, ảnh ở `images/sc03-20261229/`. Không ghi bảng take vào file kịch bản khóa này để tránh làm bẩn thoại/T lines.]

---

## Cảnh 03.01 — Nhà nứt


[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 8 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Chuỗi hình thời gian trôi: Huyền quần trắng bước qua cổng nhà nhiều lần, mùa nắng sang mùa mưa; hiệu thợ may, tiệm chụp ảnh, rửa phim, đàn ca, chợ phiên, bạn nhà giàu tân thời cười nói. Áo Huyền dần có màu, tóc uốn sóng, môi điểm son, giày cao gót gõ nhịp trên vỉa hè Hàng Gai | AMB: phố Hà Nội chuyển mùa, xe kéo, chuông tàu điện, đàn ca xa, chợ phiên rì rào | FOLEY: kéo cắt vải, máy ảnh chụp, phim rửa trong nước, giày cao gót trên vỉa hè, tiếng cười bạn]

- **T035.902 · NGƯỜI DẪN · [Chuyển cảnh văn học] · nghỉ 0,85 s**
  > Mùa nắng qua. Mùa mưa tới. Chiếc quần trắng đi qua cổng nhà hết lần này đến lần khác, cho đến khi không ai còn ngoái nhìn nó nữa.
- **T036 · NGƯỜI DẪN · [Hài nhẹ] · nghỉ 0,55 s**
  > Chinh phục được cái quần trắng, Huyền kết bạn với mấy cô nhà giàu đặc tân thời. Nay chụp ảnh, mai rửa phim, sáng hiệu thợ may, trưa đàn ca, chiều chợ phiên, tối đáp lễ bạn mới.
- **T036.01 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Không bao lâu, em đã hết nữ hạnh, nữ công để trở nên một gái tân thời ghê gớm.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 4 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Họ hàng, hàng xóm xì xào sau cổng khi Huyền áo màu son phấn đi qua. Huyền nghe thấy, khựng nửa nhịp, rồi ngẩng đầu bước tiếp, tóc đen dài uốn sóng đổ qua vai | AMB: phố chiều, tiếng xì xào xa dần | FOLEY: giày cao gót gõ đều, cổng khép sau lưng]

- **T037.901 · NGƯỜI DẪN · [Tả cảnh] · nghỉ 0,65 s**
  > Huyền khựng lại nửa nhịp. Rồi cô ngẩng đầu lên.
- **T037 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Trước những lời công kích của phái cổ, Huyền lại càng hóa ra kiêu ngạo, càng thêm tự tín. Bởi những tiếng lãng mạn, hư hỏng mà người ta buộc cho cô, thực chẳng có nghĩa lý gì. Cô chưa phải lòng một ai, vẫn còn trinh trắng. Những lời khuyên răn chỉ khiến cô thêm ác cảm. Ít lâu sau, người ta cũng đành để mặc Huyền tự do, mặc thích vẫy vùng.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 8 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Chuỗi hình nhà nứt: đồng hồ quả lắc chỉ ba giờ đêm, cha say khướt được xe kéo đưa về cổng; mẹ chờ bên mâm cơm nguội, khóc lặng, người sút dần, mặt hốc hác. Ban ngày nhà vẫn yên vui, bàn ghế ngay ngắn, cha bộ vét thẳng tắp đi làm | AMB: đêm khuya, xe kéo xa, đồng hồ quả lắc, mưa rả rích ngoài hiên | FOLEY: then cổng mở khuya, bước chân loạng choạng, chén cơm nguội chạm đũa, mẹ khóc nấc rất khẽ]

- **T038.901 · NGƯỜI DẪN · [Tả cảnh] · nghỉ 0,65 s**
  > Ba giờ đêm, cha say, xe kéo đưa về tới cổng. Trong nhà, mẹ vẫn chờ bên mâm cơm đã nguội.
- **T038 · NGƯỜI DẪN · [Hài khô] · nghỉ 0,65 s**
  > Trong khi Huyền ngày một tân thời, cha cô cũng bỗng dưng thay đổi cả tâm tính. Xưa kia đạo đức bao nhiêu, bây giờ đâm ra chơi bời bấy nhiêu. Thường đêm nào cũng đến ba giờ sáng mới về. Không hiểu cờ bạc hay trai gái, có khi là đủ cả combo.
- **T038.01 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Mẹ Huyền tủi thân khóc lóc, người sút dần, mặt hốc hác. Bề ngoài gia đình vẫn yên vui. Bên trong, cái thế trận đã đổ sụp từ lâu.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 6 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Cha đưa một người đàn bà trẻ áo dài kem hoa hồng phấn cầm quạt gấp vào nhà, bụng đã lùm lùm. Mẹ đứng ở ngưỡng cửa, tay giữ mép áo. Huyền nhìn cha, rồi nhìn người đàn bà mới. Không ai giới thiệu dài dòng | AMB: room tone nhà buổi chiều, đồng hồ quả lắc, phố xa ngoài cổng | FOLEY: cổng mở, guốc bước trên gạch, quạt gấp mở khẽ, cửa nhà khép]

- **T039.901 · NGƯỜI DẪN · [Tả cảnh] · nghỉ 0,65 s**
  > Cha đưa người vợ bé bụng lùm lùm vào nhà. Mẹ sững lại ở ngưỡng cửa.
- **T039 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Rồi một hôm, cha Huyền thú nhận đã trót ăn nằm với một chị ả đào, nay người ta có mang. Sau vài trận cãi cọ với vợ, ông oanh liệt rước cô vợ bé về nhà. Thật cũng lạ đời. Người từng mắng con gái mặc quần trắng là đồ đĩ, nay lại đường hoàng đưa vợ lẽ về sống chung.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 6 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Mẹ thu xếp tay nải, dắt mấy đứa con nhỏ ra cổng về quê ở riêng. Huyền đứng trong sân nhìn theo, áo màu son phấn, tay buông thõng. Bà hai đứng sau cửa sổ nhìn ra, quạt gấp phe phẩy rất chậm. Cổng khép lại | AMB: sân nhà buổi sáng, xe kéo xa, chim kêu trong vườn | FOLEY: tay nải buộc dây, guốc mẹ xa dần, then cổng cài]

- **T040.901 · NGƯỜI DẪN · [Tả cảnh] · nghỉ 0,65 s**
  > Mẹ dắt con nhỏ về quê. Huyền ở lại, đứng giữa sân nhìn theo. Sau cửa sổ, bà hai phe phẩy quạt. Cổng khép lại.
- **T040 · NGƯỜI DẪN · [Hài khô] · nghỉ 0,65 s**
  > Mẹ Huyền không chịu nổi, dắt mấy đứa con nhỏ về quê. Cha cô thì mải mê với vợ bé. Cái nhà từng nổi trận lôi đình vì một chiếc quần trắng, giờ tan tác vì chính người đứng ra giữ gìn gia phong. Nói theo cách bây giờ, tình hình hơi khê. Nhưng người gây ra chuyện thì có vẻ chẳng thấy khê chút nào.
- **T041 · NGƯỜI DẪN · nghỉ 0,85 s**
  > Còn Huyền, lại tân thời hơn một chút nữa. Tuổi xuân đang nảy nở mạnh mẽ, gia đình thì mỗi người một ngả. Cô đã mất lòng tôn kính cha, nhưng chưa biết phải đặt lòng tin vào đâu.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 4 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Chiều xuống, Huyền đứng trước tủ kính tiệm may phố Hàng Gai, đôi giày cao gót đen bên trong phản chiếu khuôn mặt cô. Bạn tân thời đứng cạnh, cười giục. Huyền nhìn đôi giày rất lâu | AMB: phố Hàng Gai buổi chiều, xe kéo xa, chuông tàu điện xa | FOLEY: giày cao gót của bạn gõ vỉa hè, kính tủ rung khẽ]

- **T042.901 · NGƯỜI DẪN · [Tả cảnh] · nghỉ 0,65 s**
  > Huyền đứng lâu trước tủ kính Hàng Gai. Trong tủ là đôi giày cao gót đen. Bạn cười giục đi, cô vẫn chưa rời mắt.
- **T042 · NGƯỜI DẪN · [Lá thư trong hộp gương lược] · nghỉ 0,85 s**
  > Và đúng lúc ấy, trong hộp gương lược của Huyền xuất hiện một lá thư kỳ quái. Không ngày, không tên người nhận, không chữ ký.

[HÌNH/ÂM — KHÔNG ĐỌC · KHÔNG VOICE · PRODUCTION TAKE CẢNH 03.01 (2026-12-29): bảng take 25 hình của Cảnh 03.01 (frame nào dùng file nào, QA nội bộ PASS 12 · Minor 13 · Major 0, cập nhật 2027-01-02: kiểm lại delta sau khi gộp bản làm lại Tập 1) ghi đầy đủ trong `06_COMIC_PAGE_DIRECTION.md`, mục `Take SC-03.01 — file hình dùng cho từng frame`, ảnh ở `images/sc0301-20261229/`. Không ghi bảng take vào file kịch bản khóa này để tránh làm bẩn thoại/T lines.]

---

## Cảnh 04 — Người anh họ

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 5 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Cổng nhà ông phán buổi chiều, Lưu khoảng hai mươi bốn tuổi áo dài the đen sờn, quần trắng, ôm sách cũ bước vào sân. Anh ruột Huyền ra đón, hai người vào phòng học. Huyền áo màu son phấn đi ngang qua hành lang, chỉ liếc một cái rồi đi tiếp cùng bạn ngoài cổng | AMB: sân nhà buổi chiều, phố xa, đồng hồ quả lắc trong nhà | FOLEY: then cổng mở, sách cũ chạm nhau, giày cao gót Huyền xa dần ngoài cổng]

- **T042.902 · NGƯỜI DẪN · [Chuyển cảnh văn học] · nghỉ 0,85 s**
  > Một buổi chiều, then cổng khẽ mở. Tiếng sách cũ chạm nhau ngoài sân. Người anh họ bước vào nhà, lặng như một cái bóng.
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

- **T045.901 · NGƯỜI DẪN · [CH-9 tả cảnh] · nghỉ 0,65 s**
  > Huyền nhếch môi nhìn Lưu cắm cúi học.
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
  > Người ta nói quen rồi anh. Anh ở nhà em, hay anh định làm cha thứ hai của em?
- **T048.901 · NGƯỜI DẪN · [CH-9 tả cảnh] · nghỉ 0,65 s**
  > Lưu sững lại, cúi xuống ôm sách. Anh rút vào phòng, khép cửa.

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
- **T052.01.901 · NGƯỜI DẪN · [CH-9 tả cảnh] · nghỉ 0,65 s**
  > Sau cánh cửa, bóng Lưu ôm sách dừng lại. Anh nhíu mày, lắng nghe phản ứng của Huyền.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 4 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Cận lá thư đánh máy trong tay Huyền, gương phản chiếu khuôn mặt cô đang nhíu mày. Ngoài hành lang, bóng Lưu ôm sách đi qua rồi dừng lại rất khẽ sau cửa | AMB: room tone buổi trưa, ve kêu | FOLEY: giấy thư run nhẹ, bước chân ngoài hành lang dừng lại]

- **T053 · HUYỀN · [Nhỏ, tự ái] · nghỉ 0,65 s**
  > Ai để cái này vào hộp lược của mình vậy? Chưa gì đã yên trí mình là đứa hư hỏng rồi sao?
- **T054 · NGƯỜI DẪN · [Hook cuối cảnh] · nghỉ 0,85 s**
  > Huyền xét mãi. Trong nhà này, người đủ chăm chỉ để dịch cả một bài luân lý về ái tình, rồi lén nhét vào hộp lược của cô, xem ra chỉ có một ứng viên. Thủ phạm chưa thú nhận, nhưng hồ sơ đã khá rõ. Huyền quyết định hỏi phăng ngay cho ra manh mối.

[HÌNH/ÂM — KHÔNG ĐỌC · KHÔNG VOICE · PRODUCTION TAKE CẢNH 04 (2026-12-29): bảng take 31 hình của Cảnh 04 (frame nào dùng file nào, QA độc lập PASS 17 · Minor 14 · Major 0, master 2048×1152 / hình phụ 1920×1080, chờ owner duyệt) ghi đầy đủ trong `06_COMIC_PAGE_DIRECTION.md`, mục `Take SC-04 — file hình dùng cho từng frame`, ảnh ở `images/sc04-20261229/`. Không ghi bảng take vào file kịch bản khóa này để tránh làm bẩn thoại/T lines.]

---

## Cảnh 05 — Lá thư trong hộp lược

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 5 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Buổi trưa nhà vắng, nắng nghiêng qua khung cửa phòng học. Lưu ôm trán trước quyển toán pháp, sách cũ xếp cạnh bàn. Huyền rón rén bước vào, đặt lá thư giữa bàn rồi ngồi xuống đối diện. Lưu nhìn mẩu giấy, ngẩn mặt ra, không dám cầm lên đọc | AMB: room tone buổi trưa, ve kêu ngoài sân, đồng hồ quả lắc xa | FOLEY: bước chân rón rén trên gạch, lá thư đặt xuống bàn gỗ, ghế dịch khẽ]

- **T054.902 · NGƯỜI DẪN · [Chuyển cảnh văn học] · nghỉ 0,85 s**
  > Trưa hôm sau, nhà vắng. Ve kêu ngoài sân. Đồng hồ quả lắc xa xa. Huyền cầm lá thư đi qua hành lang, nhẹ như sợ đánh thức cả căn nhà.
- **T069 · NGƯỜI DẪN · [Kể, chậm] · nghỉ 0,65 s**
  > Buổi trưa hôm ấy, thừa lúc nhà vắng, Lưu đang ôm trán trước quyển toán pháp. Huyền rón rén đến bên, đặt lá thư giữa bàn. Lưu trông thấy mẩu giấy là ngẩn mặt ra. Cử chỉ ấy đã đủ tố cáo anh.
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

- **T075.901 · NGƯỜI DẪN · [CH-9 tả cảnh] · nghỉ 0,65 s**
  > Lưu mắt đỏ, giọng nghẹn lại. Huyền khựng lại, nụ cười mai mỉa tắt dần.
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
  > Đến đây tôi cũng hơi bất ngờ.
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
  > Từ bữa ấy, Huyền lúc nào cũng bần thần. Cô không còn sống những cuộc vui với bạn, những cuộc vui Lưu không ưa.
- **T083.15 · NGƯỜI DẪN · [Sắc lạnh, hook] · nghỉ 0,85 s**
  > Lưu và Huyền hết sức tránh nhau. Nhưng càng chạy xa ái tình bao nhiêu, lại càng bị ái tình đuổi theo rất gấp.
- **T084 · NGƯỜI DẪN · [Deadpan, đóng hồ sơ] · nghỉ 0,65 s**
  > Vậy là thủ phạm bức thư trong hộp lược đã thú nhận. Hồ sơ khép lại. Chỉ có điều, người đi tra khảo sắp trở thành nạn nhân của tình ái.

[HÌNH/ÂM — KHÔNG ĐỌC · KHÔNG VOICE · PRODUCTION TAKE CẢNH 05 (2026-12-29): bảng take 37 hình của Cảnh 05 (frame nào dùng file nào, QA PASS 19 · Minor 18 · Major 0, master 2048×1152 / hình phụ 1920×1080, chờ owner duyệt) ghi đầy đủ trong `06_COMIC_PAGE_DIRECTION.md`, mục `Take SC-05 — file hình dùng cho từng frame`, ảnh ở `images/sc05-20261229/`. Không ghi bảng take vào file kịch bản khóa này để tránh làm bẩn thoại/T lines.]

---

## Cảnh 06 — Càng tránh càng đuổi

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 6 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Montage nhiều ngày trong nhà ông phán: Huyền buồn bã ngồi một mình bên cửa sổ, bạn ngoài cổng rủ đi chơi cô lắc đầu; hành lang, Huyền và Lưu tránh mặt nhau, một người vừa tới cửa phòng học người kia quay đi; bữa cơm vắng mẹ, bà hai quạt chậm, cha đi vắng, đồng hồ quả lắc đều đều | AMB: room tone nhà nhiều buổi nối nhau, phố xa, đồng hồ quả lắc | FOLEY: cổng khép, bước chân tránh nhau trên gạch, trang sách lật chậm, quạt phe phẩy]

- **T084.902 · NGƯỜI DẪN · [Chuyển cảnh văn học] · nghỉ 0,85 s**
  > Những ngày sau đó trôi chậm trong căn nhà vắng mẹ. Cổng khép. Hành lang dài. Hai người tránh nhau, mà tiếng bước chân của người kia vẫn nghe rõ hơn mọi âm thanh khác.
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

- **T097.901 · NGƯỜI DẪN · [CH-9 tả cảnh] · nghỉ 0,65 s**
  > Ngân đỏ mặt thú thật. Cô đã lén học nhảy đầm.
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

[HÌNH/ÂM — KHÔNG ĐỌC · KHÔNG VOICE · PRODUCTION TAKE CẢNH 06 (2026-12-29): bảng take 59 hình của Cảnh 06 (frame nào dùng file nào, QA PASS 39 · Minor 20 · Major 0, master 2048×1152 / hình phụ 1920×1080, chờ owner duyệt) ghi đầy đủ trong `06_COMIC_PAGE_DIRECTION.md`, mục `Take SC-06 — file hình dùng cho từng frame`, ảnh ở `images/sc06-20261229/`. Không ghi bảng take vào file kịch bản khóa này để tránh làm bẩn thoại/T lines.]

## Cảnh 07 — Đêm trăng, những câu hỏi

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 5 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Phòng học đêm trăng, Huyền ngồi ghế mây bên cửa sổ, Lưu đứng ngoài ngưỡng cửa, sách cũ ôm trước ngực, trăng đổ qua sân gạch | AMB: room tone phòng học đêm, côn trùng sân, đồng hồ quả lắc xa | FOLEY: dép Lưu dừng trên gạch, ghế mây kêu khẽ]

- **T112.902 · NGƯỜI DẪN · [Chuyển cảnh văn học] · nghỉ 0,85 s**
  > Đêm xuống. Trăng đổ qua sân gạch. Phòng học chỉ còn mùi sách cũ và tiếng côn trùng ngoài cửa sổ.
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
  > Họ nói những câu không đầu không cuối, càng nói càng nhỏ. Tay Lưu khẽ chạm vào cổ tay Huyền, chỗ mạch đập nhanh đến mức anh cảm nhận được. Hơi ấm từ bàn tay anh lan chậm. Lưu ôm cô vào lòng. Ánh trăng lướt trên cổ Huyền, trên môi son còn nguyên từ buổi chiều, xuống bờ vai vừa lộ khi tóc đen dài trượt sang một bên và đường cong eo thon dưới lớp áo mỏng. Anh nhìn Huyền như nhìn một quyển sách không dám mở, cũng chẳng muốn đóng: mở sợ rách những trang đầu đời cô, đóng thì cả đời không biết trong ấy viết gì.
- **T129 · NGƯỜI DẪN · [Chậm, fade] · nghỉ 0,85 s**
  > Họ không còn nói gì nữa. Chỉ có nhịp thở của cả hai dần không còn đều. Ngoài sân, trăng vẫn sáng. Tà áo mỏng bay nhẹ rồi yên. Trong phòng học, bóng hai người trên vách chậm rãi nhập làm một. Rồi trong cuốn nhật ký Huyền trao cho tôi, cô bỏ trống nửa trang cho đêm ấy. Nửa trang trắng, không một chữ. Có những đêm, chữ nghĩa đứng ngoài cửa như người thừa. Cô chỉ để lại nửa trang trắng, như một ký ức cô chỉ muốn giữ cho riêng mình.
- **T129.901 · NGƯỜI DẪN · [CH-9 tả cảnh] · nghỉ 0,65 s**
  > Sáng hôm sau, Huyền ôm bụng dưới, mặt tái đi. Ngoài cửa, Lưu đứng đó. Anh không dám bước vào.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 6 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Sáng hôm sau, Huyền ngồi bên giường gác, áo xộc xệch, tay ôm bụng dưới, mặt tái, nhìn vệt nắng qua cửa sổ, Lưu đứng ngoài cửa không dám vào | AMB: room tone sáng, phố xa, chim sân | FOLEY: giường kêu, áo sột soạt, hơi thở run]

- **T130 · NGƯỜI DẪN · [Trầm, hậu quả] · nghỉ 0,75 s**
  > Huyền soi gương rất lâu. Vẫn gương mặt ấy, vẫn đôi mắt ấy, mà cô cứ thấy mình khác rồi. Đau một chút, sợ một chút, xấu hổ một chút, rồi lại tự hỏi: mình có hư không, hay mình chỉ vừa lớn lên theo cách không ai chịu dạy?
- **T131 · NGƯỜI DẪN · [Sắc, chốt] · nghỉ 0,85 s**
  > Tui nghĩ nhiều cô gái từng có buổi sáng như thế. Không hẳn hối hận, cũng chưa chắc hạnh phúc. Chỉ là nằm im nghe tim mình đập, vừa muốn người ấy nhắn một câu tử tế, vừa sợ nếu người ta quay lưng thì mình biết giấu mặt vào đâu.
- **T132 · NGƯỜI DẪN · [Hook] · nghỉ 0,85 s**
  > Huyền cũng vậy. Cô không sợ đêm qua bằng sợ sáng nay phải đối diện với mọi người. Sợ cha mẹ biết, sợ Lưu đổi khác. Còn chuyện ngoan hay hư, Huyền đã chán nghe người khác chấm điểm đời mình rồi.
- **T132.01 · NGƯỜI DẪN · [Hook, kịch tính] · nghỉ 0,65 s**
  > Đúng lúc Huyền còn chưa biết phải nhìn Lưu thế nào sáng nay, ngoài cổng bỗng có tiếng xe kéo phanh lại. Tiếng guốc mẹ Huyền từ quê trở về, gấp gáp qua sân gạch.
- **T132.02 · NGƯỜI DẪN · [Hook, tin dữ] · nghỉ 0,85 s**
  > Mẹ không về một mình. Bà mang theo một tin cả nhà đã giấu Huyền: nhà cậu Kim đã sang hỏi cưới, và cha cô đã gật đầu.

---

[HÌNH/ÂM — KHÔNG ĐỌC · KHÔNG VOICE · PRODUCTION TAKE CẢNH 07 (2026-12-29): bảng take 34 hình của Cảnh 07 (frame nào dùng file nào, QA độc lập PASS 18 · Minor 16 · Major 0, master 2048×1152 / hình phụ 1920×1080, chờ owner duyệt) ghi đầy đủ trong `06_COMIC_PAGE_DIRECTION.md`, mục `Take SC-07 — file hình dùng cho từng frame`, ảnh ở `images/sc07-20261229/`. Không ghi bảng take vào file kịch bản khóa này để tránh làm bẩn thoại/T lines.]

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


[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 5 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Bữa cơm tối, cha đầu bàn, mẹ vừa về quê cúi mặt, bà hai phe quạt, Huyền đứng dậy, Lưu hành lang ôm sách | AMB: room tone bữa cơm, đồng hồ quả lắc, phố tối xa | FOLEY: ghế dịch, chén đũa dừng, quạt ngừng]

- **T134.901 · NGƯỜI DẪN · [CH-9 tả cảnh] · nghỉ 0,65 s**
  > Bữa cơm tối cả nhà quây quanh mâm. Mẹ cúi mặt. Bà hai phe quạt. Ngoài hành lang, Lưu ôm sách đứng nghe.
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

- **T138.901 · NGƯỜI DẪN · [CH-9 tả cảnh] · nghỉ 0,65 s**
  > Huyền cầu cứu mẹ. Mẹ cúi xuống chén cơm, tránh ánh mắt con gái.
- **T138 · BÀ HAI · [Châm, đời] · nghỉ 0,65 s**
  > Chị cả nói với cháu đi. Con gái lớn rồi, kén chọn quá người ta lại bảo nhà mình không biết dạy. Cậu Kim giàu thế, bao nhiêu nhà muốn gả con mà không được.
- **T139 · HUYỀN · [Sắc, thách thức] · nghỉ 0,65 s**
  > Thế sao dì không gả cho cậu ấy? Dì thích ô tô, thích nhà giàu, dì lấy đi. Con chỉ xin cha mẹ hỏi con một câu thôi: con có muốn không?

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 4 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Cha đập bàn, chén trà nảy, mẹ nắm tay áo Huyền, Lưu bước tới rồi dừng | AMB: room tone bữa cơm cắt ngang, đồng hồ chạy | FOLEY: tay đập bàn, chén trà chạm đĩa, ghế dịch]

- **T140.901 · NGƯỜI DẪN · [CH-9 tả cảnh] · nghỉ 0,65 s**
  > Cha đập bàn. Mẹ nắm lấy tay áo Huyền. Lưu bước tới một bước, rồi dừng lại.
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

- **T147.01.901 · NGƯỜI DẪN · [CH-9 tả cảnh] · nghỉ 0,65 s**
  > Đêm ấy Lưu ngồi một mình. Thư Nam Kỳ vẫn chưa đến. Sách mở trước mặt mà không đọc nổi một chữ, anh ôm đầu.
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
  > Cô muốn hỏi mẹ, anh ra đi thế nào, ở đâu, có ai bên cạnh không, có để lại lời gì cho cô không.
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
  > Hôm nay, người ở lại bước lên xe hoa, người ra đi nằm dưới đất lạnh. Âm dương cách biệt, vậy mà tiếng Lưu dặn đừng rối trí vẫn còn vang bên tai cô.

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
  > Ông chỉ thấy mắt sưng làm xấu mặt nhà ông trước ngày cưới.
- **T152.03 · NGƯỜI DẪN · [Cúi đầu] · nghỉ 0,75 s**
  > Huyền cúi đầu, không giải thích. Giải thích cũng không ai tin một cô dâu sắp cưới lại đang để tang người khác trong lòng.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 5 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Thước dây siết vải gấm, Huyền giơ tay đo ôm sách trắng khớp, giày cao gót góc phòng cạnh khăn tiền, ô tô Kim bóp còi ngoài cổng | AMB: room tone phòng khách, phố ngoài cổng | FOLEY: thước dây, kéo dừng, còi ô tô gần]

- **T153 · NGƯỜI DẪN · [Ba hôm sau] · nghỉ 0,65 s**
  > Ba hôm sau, đám cưới cậu Kim vẫn đến đúng hẹn, đủ sính lễ, đủ thể thống, chỉ thiếu một điều: cô dâu có muốn lấy chồng không.
- **T153.01 · NGƯỜI DẪN · [Không khóc] · nghỉ 0,55 s**
  > Huyền không khóc nữa.
- **T153.02 · NGƯỜI DẪN · [Xe hoa] · nghỉ 0,75 s**
  > Cô bước lên xe hoa với một lời hứa đã chết, một lá thư không bao giờ đến, và một câu hỏi không ai trong nhà dám hỏi: nếu Lưu còn sống, thì hôm nay Huyền sẽ ở đâu?
- **T153.03 · NGƯỜI DẪN · [Im lặng] · nghỉ 1,20 s**
  > Im lặng của cô đáng sợ hơn tiếng khóc, vì trong im lặng ấy, có một điều gì đó vừa đổi khác. Chưa ai biết, kể cả Huyền.

---

[HÌNH/ÂM — KHÔNG ĐỌC · KHÔNG VOICE · PRODUCTION TAKE CẢNH 08 (2026-12-29): bảng take 71 hình của Cảnh 08 (frame nào dùng file nào, QA độc lập PASS 57 · Minor 14 · Major 0, master 2048×1152 / hình phụ 1920×1080, chờ owner duyệt) ghi đầy đủ trong `06_COMIC_PAGE_DIRECTION.md`, mục `Take SC-08 — file hình dùng cho từng frame`, ảnh ở `images/sc08-20261229/`. Không ghi bảng take vào file kịch bản khóa này để tránh làm bẩn thoại/T lines.]

## Cảnh 09 — Cô dâu để tang

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 6 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Xe hoa dừng trước nhà Kim, pháo nổ, khách cười nói, Huyền áo gấm đỏ rượu tóc đen dài xõa bước xuống, mặt đẹp mà mắt trống, Kim nắm cổ tay cô giữa khách | AMB: tiệc cưới, pháo xa, khách nâng ly, ô tô đỗ trước nhà | FOLEY: pháo nổ, ly rượu chạm nhau, ghế tiệc dịch | NHẠC DIEGETIC: nhạc cưới trong tiệc, duck dưới thoại]

- **T153.902 · NGƯỜI DẪN · [Chuyển cảnh văn học] · nghỉ 0,85 s**
  > Rồi pháo nổ. Khách cười nói. Xe hoa dừng trước nhà Kim, và đời Huyền rẽ sang một con phố khác.
- **T154.901 · NGƯỜI DẪN · [CH-9 tả cảnh] · nghỉ 0,65 s**
  > Xe hoa đến nhà Kim giữa bao nhiêu khách khứa. Kim nắm lấy cổ tay Huyền.
- **T154 · NGƯỜI DẪN · [Chuyển cảnh] · nghỉ 0,65 s**
  > Ngày cưới, Huyền bước lên xe hoa. Ngoài mặt là cô dâu nhà ông phán gả cho cậu Kim tham tá. Trong lòng, cô vẫn để tang một người không ai trong tiệc cưới dám nhắc tên.
- **T155 · NGƯỜI DẪN · [Để tang] · nghỉ 0,65 s**
  > Cô không khóc nữa. Nước mắt đã khô sau cánh cửa cài then. Chỉ còn im lặng.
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
  > “Tử tế” là gồm có chức, có xe, có nhà. Còn tính cách thì xét sau, và bảo hành hết hạn khi cưới xong. Nếu nói theo kiểu Gen Z bây giờ, thì hôn nhân này đúng kiểu dự án ma: brochure đẹp nhưng pháp lý mơ hồ, còn chủ đầu tư là cha cô dâu.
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
  > Cha Huyền duyệt profile Kim rất kỹ: tham tá, ô tô riêng, nhà riêng, răng vàng sáng bàn tiệc. Nhưng ông chỉ quên duyệt mục sức khỏe của chú rể.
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
  > Kim giao việc rất rõ: tối nay tiếp khách quan trọng, em mặc đẹp, cười nhiều, cho thiên hạ thấy vợ mình tân thời.
- **T181.02 · NGƯỜI DẪN · [Logo] · nghỉ 0,65 s**
  > Huyền mới lấy chồng đã phải học vai phu nhân: cười đúng lúc, đẹp đúng chỗ, tiếp khách chu đáo để chồng nở mặt.
- **T181.025 · NGƯỜI DẪN · [Chuyển] · nghỉ 0,65 s**
  > Từ hôm ấy, Kim bắt đầu đưa Huyền đi khắp nơi: tiệc tùng, chợ phiên, trường đua, phòng trà. Đi đâu anh cũng giới thiệu vợ mình trước, cười rất hãnh diện.
- **T181.03 · NGƯỜI DẪN · [Hook Tân] · nghỉ 1,20 s**
  > Kim đem vợ đẹp đi tiếp khách, tưởng là khôn. Anh ta không biết mình vừa đưa mồi tới trước mặt bạn.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 5 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Sáng nhà Kim, người hầu dọn ly tiệc cưới, Huyền áo dài ôm eo tóc uốn sóng chỉnh tóc, Kim vét xám chuẩn bị ra phố; còi ô tô ngoài cổng | AMB: nhà Kim buổi sáng, phố Hà Nội, người hầu đi lại | FOLEY: ly chạm nhau khi dọn, gương đặt xuống, còi ô tô xa | J/L-CUT: còi ô tô kéo sang trường đua cảnh 10]

---

[HÌNH/ÂM — KHÔNG ĐỌC · KHÔNG VOICE · PRODUCTION TAKE CẢNH 09 (2026-12-29): bảng take 41 hình của Cảnh 09 (frame nào dùng file nào, QA độc lập PASS 18 · Minor 23 · Major 0, master 2048×1152 / hình phụ 1920×1080, chờ owner duyệt) ghi đầy đủ trong `06_COMIC_PAGE_DIRECTION.md`, mục `Take SC-09 — file hình dùng cho từng frame`, ảnh ở `images/sc09-20261229/`. Không ghi bảng take vào file kịch bản khóa này để tránh làm bẩn thoại/T lines.]

## Cảnh 10 — Tiếp đãi mặn mà hơn nữa

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 6 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Trường đua cá ngựa Hà Nội nắng gắt, Kim vét xám cười toe, Huyền áo dài ôm eo tóc uốn sóng son đỏ, Tân vét trắng đứng cạnh ô tô bóng loáng | AMB: trường đua, đám đông reo hò, ngựa chạy xa, phố ngoài cổng | FOLEY: vé cá ngựa xé, ly rượu chạm nhau, động cơ ô tô nổ máy]

- **T180.902 · NGƯỜI DẪN · [Chuyển cảnh văn học] · nghỉ 0,85 s**
  > Sáng hôm sau, ly tiệc cưới còn chưa dọn hết. Ngoài cổng, còi ô tô bóp một tiếng dài. Hà Nội chủ nhật đang chờ ngoài kia.
- **T181.04 · NGƯỜI DẪN · [Chuyển cảnh] · nghỉ 0,65 s**
  > Chiều chủ nhật, trường đua cá ngựa đông như hội, tiếng reo hò át cả tiếng còi ô tô ngoài cổng. Thiên hạ đến xem ngựa chạy. Kim vét xám cười toe, dắt Huyền áo dài ôm eo, tóc uốn sóng, son đỏ, đến để thiên hạ xem vợ mình. Thế mới gọi là văn minh. Tuyệt đối điện ảnh, theo cách nói của đám trẻ bây giờ.
- **T181.05 · NGƯỜI DẪN · [Tân] · nghỉ 0,65 s**
  > Anh ta dừng trước một người đàn ông vét trắng, đứng cạnh chiếc ô tô bóng loáng. Người ấy nhàn nhã lạ thường, như cả Hà Nội này chỉ là sân chơi, còn việc đời thì để người khác lo hộ.
- **T182 · KIM · nghỉ 0,65 s**
  > Huyền, đây là anh Tân, bạn học cũ của anh. Con ông tổng đốc, du học Pháp về, ở Hà Nội có hai mươi nóc nhà cho thuê, chẳng phải làm việc cho Tây, chẳng bận vợ con. Văn minh lắm, sung sướng nhất đời đấy.
- **T182.01 · NGƯỜI DẪN · [Giải thích] · nghỉ 0,65 s**
  > Tổng đốc thời ấy là quan đầu một tỉnh lớn, quyền cả dân sự lẫn quân sự, con nhà ấy sinh ra đã ngồi chiếu trên. Người thường đi làm để nuôi nhà. Tân thì nhà nuôi người: hai mươi nóc cho thuê, tháng tháng tiền tự tìm đến, như lương hưu của một ông chưa từng đi làm ngày nào. Đời Tân, nói theo Gen Z, peak từ lúc mới sinh ra.
- **T183 · TÂN · nghỉ 0,65 s**
  > Anh Kim khen quá lời. Tôi chỉ là người không có việc gì làm, nên đành tự tìm việc vui. Chị nhà hôm nay đẹp thế này, ngựa ngoài kia chạy nữa cũng chỉ tranh giải nhì thôi.
- **T183.01 · NGƯỜI DẪN · [Cơm nước gì chưa người đẹp] · nghỉ 0,65 s**
  > Thời nay đám trẻ chào nhau bằng câu "cơm nước gì chưa người đẹp". Tân thời ấy lịch sự hơn, văn minh hơn, nhưng ý thì cũng chỉ có một: khen người đẹp để bắt chuyện.
- **T184 · HUYỀN · nghỉ 0,45 s**
  > Anh Tân nói thế, chồng em lại tưởng anh khen con ngựa anh ấy vừa đặt tiền.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 5 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Kim vét xám cười lớn vỗ vai Tân vét trắng; Tân nhìn Huyền áo dài ôm eo lâu hơn phép lịch sự, mắt dừng lại trên mặt cô | AMB: đám đông trường đua reo khi ngựa về đích | FOLEY: vỗ tay, vé cá ngựa vẫy trong gió, ly rượu nâng lên]

- **T184.01 · NGƯỜI DẪN · [Ánh mắt] · nghỉ 0,65 s**
  > Kim cười lớn. Vỗ vai bạn. Tân cũng cười. Nhưng mắt hắn ở lại trên mặt Huyền. Lâu hơn phép lịch sự cho phép. Huyền biết. Cô không né.

- **T185 · NGƯỜI DẪN · [Nghe kỹ] · nghỉ 0,65 s**
  > Kim giới thiệu Tân như khoe một chiếc ô tô đời mới. Gia thế có. Học thức có. Tiền bạc có. Tự do đủ đường. Nghe rất văn minh. Rất có tầm nhìn.
- **T185.01 · NGƯỜI DẪN · [Một mục] · nghỉ 0,65 s**
  > Huyền nghe đủ thứ. Nhưng chỉ nhớ một mục. Chẳng bận vợ con. Sống một mình. Hưởng lạc thú. Tự do đủ đường. Bốn chữ cuối nghe như quảng cáo.
- **T185.02 · NGƯỜI DẪN · [Chưa đổi] · nghỉ 0,75 s**
  > Huyền cười. Đáp rất đúng phép. Chỉ có ánh mắt ấy ở lại trong đầu cô. Lâu hơn tiếng ngựa về đích. Lâu hơn cả phép lịch sự.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 6 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Ô tô Tân phóng nhanh phố Hà Nội, Huyền áo dài ôm eo ngồi sau nắm chặt tay vịn tóc bay, Kim vét xám cười khoái chí; rồi phòng khách nhà Kim Huyền pha chè sen đưa Tân | AMB: động cơ ô tô, còi xe, tàu điện leng keng chuyển room tone nhà Kim | FOLEY: bánh xe rít, vải áo dài bay, tách chè chạm đĩa]

- **T185.03 · NGƯỜI DẪN · [Tóm] · nghỉ 0,75 s**
  > Tân lái xe đưa hai vợ chồng về, phóng nhanh đến mức Huyền vừa sợ vừa bật cười. Kim mời bạn vào nhà, sai vợ pha chè tiếp khách cho ra dáng phu nhân. Huyền đưa tách chè, tay hơi run. Tân nhận lấy, mắt vẫn không rời cô.

- **T188.02 · NGƯỜI DẪN · [Chuyển đêm] · nghỉ 0,65 s**
  > Tối hôm ấy Tân về, nhà Kim lại yên như cũ. Chỉ có Huyền là không yên.
- **T188.03 · NGƯỜI DẪN · [Bữa cơm] · nghỉ 0,65 s**
  > Trong bữa cơm, Kim kể Tân lấy vợ năm mười tám tuổi, đã bỏ vợ, sang Pháp rồi về vẫn sống một mình. Huyền nghe, không hỏi thêm, chỉ nhớ kỹ hai chữ tự do.
- **T189 · NGƯỜI DẪN · [Tưởng tượng] · nghỉ 0,65 s**
  > Đêm ấy Kim ôm vợ. Thắp lửa. Rồi quay lưng ngáy. Ngọn lửa ấy cháy một mình. Huyền nằm trong vòng tay chồng, mắt mở trong bóng tối. Trong đầu cô không phải tiếng ngáy của Kim. Là ánh mắt Tân ở trường đua. Là bàn tay Tân nhận tách chè. Chạm rất khẽ. Mà nhớ rất lâu.
- **T189.01 · NGƯỜI DẪN · [Xấu hổ] · nghỉ 0,65 s**
  > Cô tự hỏi, mình sao thế này. Chưa ai chạm vào ai. Chưa một lời hẹn hò. Vậy mà nằm cạnh chồng, cô đã nghĩ tới một người đàn ông khác. Cô xấu hổ. Nhưng xấu hổ không làm ánh mắt ấy biến mất. Nó chỉ làm cô nhớ kỹ hơn.
- **T189.02 · NGƯỜI DẪN · [Thừa nhận] · nghỉ 0,75 s**
  > Điều làm cô sợ hơn là cảm giác ấy không biến mất khi cô tự mắng mình. Nó ở lại. Ấm. Và rõ. Như lần đầu cô dám thừa nhận một điều. Cô không muốn làm ngọn lửa thắp lên rồi bỏ mặc nữa. Cô muốn có người ngồi lại bên lửa. Thêm củi. Che gió. Để ngọn lửa bừng lớn dần. Lớn đến đỉnh điểm. Rồi mới dịu xuống trong vòng tay người ấy.

[HÌNH/ÂM — KHÔNG ĐỌC: Phòng ngủ tối, Kim ngáy quay lưng, Huyền mở mắt nhìn trần nhà, tay nắm chặt mép chăn | AMB: room tone phòng ngủ, đồng hồ gõ mười hai tiếng xa, phố đêm | FOLEY: tiếng ngáy Kim, chăn kéo lên, chăn sột soạt | LẶNG: giữ room tone sau tiếng đồng hồ]

- **T191 · NGƯỜI DẪN · [Chủ nhật] · nghỉ 0,65 s**
  > Chủ nhật sau, Kim về quê. Nhà vắng hoe. Ngoài cổng, còi ô tô bóp một tiếng dài. Huyền mở tủ gương lấy áo dài. Tay cô dừng lại. Trong nhà yên lặng. Chỉ còn tiếng tim cô đập. Nhanh hơn tiếng còi xe.
- **T191.01 · NGƯỜI DẪN · [Tủ gương] · nghỉ 0,65 s**
  > Tiếng giày ngoài hiên. Rồi dừng yên. Trong gương, sau lưng Huyền. Một bóng vét trắng. Tóc cô xõa xuống lưng. Áo cánh mỏng tang. Cô chưa quay lại.
- **T191.02 · NGƯỜI DẪN · [Dềnh dàng] · nghỉ 0,75 s**
  > Huyền biết hắn đang nhìn. Cô không giật mình che chắn. Chỉ chậm rãi khoác áo dài lên vai. Dềnh dàng thêm vài giây. Như cố tình để ánh mắt ấy cháy lâu hơn. Trong gương, cô thấy mình vừa mong manh. Vừa nguy hiểm. Và lần đầu cô hiểu. Chỉ một ánh mắt của mình cũng đủ làm lòng Tân dậy sóng.

[HÌNH/ÂM — KHÔNG ĐỌC: Nhà Kim sáng chủ nhật, tủ gương mở, Huyền quay lưng phía cửa áo cánh mỏng tóc xõa, Tân đứng sững ở ngưỡng cửa mũ cầm trong tay | AMB: nhà Kim buổi sáng, chim ngoài sân, ô tô Tân nổ máy xa ngoài cổng | FOLEY: cửa tủ gương mở khẽ, vải áo dài rút khỏi móc, bước chân Tân dừng trên gạch hoa]

- **T191.03 · NGƯỜI DẪN · [Ngưỡng cửa] · nghỉ 0,65 s**
  > Tân vét trắng đứng sững ở ngưỡng cửa. Mũ cầm trong tay. Nắng chủ nhật rọi qua rèm. Hắn nuốt khan. Mắt không biết đặt vào đâu. Cho phải phép.
- **T192 · TÂN · nghỉ 0,35 s**
  > Bẩm... thế ra anh Kim không có nhà?
- **T193 · HUYỀN · nghỉ 0,45 s**
  > Vâng, nhà em có việc vội về quê, bảo em xin lỗi anh. Anh ngồi chơi xơi nước đã.
- **T194 · TÂN · nghỉ 0,45 s**
  > Thôi, chị cho phép... Tôi đi một mình vậy.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 5 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Tân vét trắng lùi ra cửa mắt vẫn không rời Huyền áo dài ôm eo khoác chậm lên vai, quay lại son đỏ mắt sáng | AMB: room tone, ô tô ngoài cổng | FOLEY: vải áo dài sột soạt, cửa phòng khép, động cơ ô tô xa dần]

- **T194.01 · NGƯỜI DẪN · [Lùi cửa] · nghỉ 0,65 s**
  > Tân lùi ra cửa. Mắt vẫn không rời Huyền. Cô khoác áo dài lên vai. Quay lại. Son đỏ. Mắt sáng. Như vừa thắng một ván cờ. Không ai biết.

- **T195 · NGƯỜI DẪN · [Đóng cảnh Tân đến] · nghỉ 0,85 s**
  > Tân đi rồi. Huyền ngồi lại một mình. Sung sướng trong lòng. Cô vừa làm một người đàn ông ham muốn mình. Ngây ngất trong ba phút. Bằng cái trò học trên báo. Người ta gọi là sex-appeal. Nói tiếng Tây nghe mỹ thuật. Nói tiếng mẹ đẻ thành khiêu dâm. Ba phút ấy, Huyền thắng. Thắng mà không ai biết.

[HÌNH/ÂM — KHÔNG ĐỌC: Bàn ăn nhà Kim buổi tối, Kim vừa ăn vừa lầu nhầu, Huyền đối diện đũa dừng giữa chừng | AMB: room tone phòng ăn, phố tối ngoài cổng | FOLEY: chén đũa chạm nhau, ghế dịch mạnh, ly nước đặt xuống bàn]

- **T196.901 · NGƯỜI DẪN · [CH-9 tả cảnh] · nghỉ 0,65 s**
  > Tối ấy Kim về nhà, ngồi vào bàn ăn. Huyền đang gắp thức ăn, đôi đũa dừng giữa chừng.
- **T196 · KIM · nghỉ 0,65 s**
  > Mợ như thế thì khỉ thật. Người ta lịch sự, đem xe hơi đến đón tôi, tôi đã nhận lời trước, mà mợ tiếp đãi nhạt nhẽo thế à? Chó cũng không nhịn được.
- **T197 · HUYỀN · nghỉ 0,45 s**
  > Anh không có nhà thì em làm thế nào? Người ta chưa thân, em giữ ý là phải chứ.
- **T198 · KIM · nghỉ 0,75 s**
  > Thì mợ cứ tiếp người ta mặn mà hơn nữa thì đã sao? Mợ là nhà quê đấy à? Mợ ngu đần xưa nay à? Bạn học cũ của tôi, mợ nghe ra chưa? Sống đời mới, Âu hóa, mà không biết tiếp bạn chồng cho lịch sự thì phí cả hai tiếng tân thời.
- **T199 · HUYỀN · nghỉ 0,45 s**
  > Em chỉ nhà quê thế thôi. Anh muốn em mặn mà đến đâu nữa?
- **T200 · KIM · nghỉ 0,65 s**
  > Đến đâu là việc của mợ. Đừng làm anh mất mặt. Bạn học cũ của anh, mợ tiếp cho chu đáo, đừng để người ta cười nhà mình cổ hủ.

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
- **T201.04 · NGƯỜI DẪN · [Dẫn vào thơ] · nghỉ 0,65 s**
  > Đến nước này thì tôi cũng cạn lời với sếp Kim thật rồi. Thôi thì chẳng biết nói gì hơn. Xin dành tặng riêng sếp một bài thơ. Mong rằng nghe xong. Sếp sẽ hiểu được đôi điều.
- **T201.05 · NGƯỜI DẪN · [Thơ Kim về] · nghỉ 0,45 s**
  > Chiều về Kim nổi cơn la.
- **T201.06 · NGƯỜI DẪN · [Thơ Kim về] · nghỉ 0,45 s**
  > Trách Huyền tiếp khách sao mà nhạt ghê.
- **T201.07 · NGƯỜI DẪN · [Thơ Kim về] · nghỉ 0,45 s**
  > Khách sang phải biết vỗ về.
- **T201.08 · NGƯỜI DẪN · [Thơ Kim về] · nghỉ 0,45 s**
  > Phải cho người ta muốn về lại thăm.
- **T201.09 · NGƯỜI DẪN · [Thơ Kim về] · nghỉ 0,45 s**
  > Huyền nghe trong dạ mừng thầm.
- **T201.10 · NGƯỜI DẪN · [Thơ Kim về] · nghỉ 0,45 s**
  > Tưởng đâu bị mắng, ai ngờ được tha.
- **T201.11 · NGƯỜI DẪN · [Thơ Kim về] · nghỉ 0,45 s**
  > Từ nay Tân cứ ghé nhà.
- **T201.12 · NGƯỜI DẪN · [Thơ Kim về] · nghỉ 0,45 s**
  > Chẳng lo chồng hỏi, chẳng màng chồng nghi.
- **T201.13 · NGƯỜI DẪN · [Thơ Kim về] · nghỉ 0,45 s**
  > Kim còn khuyến khích Tân đi.
- **T201.14 · NGƯỜI DẪN · [Thơ Kim về] · nghỉ 0,45 s**
  > Khách sang cứ đến, ngại gì mà không.
- **T201.15 · NGƯỜI DẪN · [Thơ Kim về] · nghỉ 0,45 s**
  > Tưởng mình dạy vợ thành công.
- **T201.16 · NGƯỜI DẪN · [Thơ Kim về] · nghỉ 0,45 s**
  > Nào ngờ vợ hiểu còn thông hơn thầy.
- **T201.17 · NGƯỜI DẪN · [Thơ Kim về] · nghỉ 0,45 s**
  > Văn minh thời đại là đây.
- **T201.18 · NGƯỜI DẪN · [Thơ Kim về] · nghỉ 0,45 s**
  > Khách VIP đến phải đầy nhiệt tâm.
- **T201.19 · NGƯỜI DẪN · [Thơ Kim về] · nghỉ 0,45 s**
  > Chồng lo tiếp đón ân cần.
- **T201.20 · NGƯỜI DẪN · [Thơ Kim về] · nghỉ 0,45 s**
  > Vợ lo giữ khách đôi lần ghé chơi.
- **T201.21 · NGƯỜI DẪN · [Thơ Kim về] · nghỉ 0,45 s**
  > Chồng thì cứ tưởng mình tinh.
- **T201.22 · NGƯỜI DẪN · [Thơ Kim về] · nghỉ 0,45 s**
  > Dạy người văn minh, tự mình mở đường.
- **T201.23 · NGƯỜI DẪN · [Thơ Kim về] · nghỉ 0,45 s**
  > Văn minh nghe thật phi thường.
- **T201.24 · NGƯỜI DẪN · [Thơ Kim về] · nghỉ 0,45 s**
  > Khách chưa cần gọi, chồng nhường lối vô.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 8 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Montage nhiều buổi chiều phòng khách nhà Kim, Tân vét trắng đến ăn cơm mời tiệc, Huyền áo dài ôm eo tiếp thân mật, Kim vét xám cười hài lòng hôn kêu lên má vợ | AMB: phòng khách tiếp khách, ly rượu, nhạc khiêu vũ xa, phố ngoài cổng | FOLEY: tách chè, ly rượu nâng lên, ghế kéo, tiếng cười khách, ly chạm nhau]

- **T201.25 · NGƯỜI DẪN · [Chuyển] · nghỉ 0,65 s**
  > Từ hôm ấy, Tân đến nhà Kim thường hơn cả họ hàng ngày giỗ. Huyền tiếp mặn mà hơn: rót rượu, gắp thức ăn, cười đúng lúc, ngồi gần vừa đủ để Kim thấy văn minh, Tân thấy dậy sóng. Kim hài lòng lắm, tưởng vợ mình vừa tốt nghiệp khóa phu nhân tân thời.
- **T201.26 · NGƯỜI DẪN · [Kim kéo ghế] · nghỉ 0,65 s**
  > Kim kéo ghế lại gần hơn một chút. Chỉ một chút thôi. Đủ để Huyền ngồi sát Tân. Đủ để rót rượu không phải với tay. Kim cười hài lòng. Chỗ ngồi đã xếp xong. Phần còn lại, để văn minh lo.
- **T202 · KIM · nghỉ 0,45 s**
  > Tốt lắm, thế mới phải. Vợ anh giờ ra dáng phu nhân tân thời rồi.
- **T202.01 · NGƯỜI DẪN · [Nói chuyện riêng] · nghỉ 0,65 s**
  > Một sáng chủ nhật khác, Kim vắng nhà, Tân đến chơi. Lần này không có chồng ngồi giữa, hai người nói chuyện riêng rất lâu.
- **T202.02 · HUYỀN · nghỉ 0,45 s**
  > Anh kén quá nên mãi chưa lấy vợ nữa phải không?
- **T203 · TÂN · nghỉ 0,75 s**
  > Chị đoán nhầm rồi. Tôi không kén. Tôi chỉ nghĩ về ái tình khác người ta thôi.
- **T203.01 · TÂN · nghỉ 0,65 s**
  > Yêu nhau mà cưới nhau. Rồi lại chán nhau. Hôn nhân làm hại ái tình. Thà cứ khổ vì nhau. Thế mới là yêu.
- **T204 · HUYỀN · nghỉ 0,45 s**
  > Anh nghĩ thế, ai dám yêu anh nữa?
- **T205 · TÂN · nghỉ 0,75 s**
  > Đấy là khổ tâm của tôi. Tiền có. Gia thế có. Học thức có. Chỉ lòng yêu là không có. Người mình muốn yêu thì không được yêu. Yêu nhau phải hiểu nhau. Mà hiểu nhau đâu có dễ.

- **T205.01 · NGƯỜI DẪN · [Red flag] · nghỉ 0,65 s**
  > Nói theo thời nay. Đây là red flag to đùng. Hồ sơ Tinder mà ghi thế này. Không tìm mối quan hệ nghiêm túc. Chỉ tìm mối quan hệ ngắn hạn. Huyền nghe mà không chạy. Cô còn thấy hắn khổ tâm. Cờ đỏ cắm ngay trước mặt. Cô tưởng cờ hội.

[HÌNH/ÂM — KHÔNG ĐỌC: Tân bắt tay Huyền cáo lui, giữ tay cô lâu hơn phép lịch sự, Huyền không rút lại mắt nhìn xuống mũi giày | AMB: room tone phòng khách, ô tô Tân ngoài cổng nổ máy | FOLEY: vải áo lụa sột soạt, cửa mở, động cơ xe ran lên]

- **T206.901 · NGƯỜI DẪN · [CH-9 tả cảnh] · nghỉ 0,65 s**
  > Lúc cáo lui, Tân giữ tay Huyền lâu hơn phép lịch sự. Huyền biết. Cô không rút tay lại.
- **T206 · NGƯỜI DẪN · [Còi xe] · nghỉ 0,55 s**
  > Mỗi lần Tân đến hay ra đi, động cơ ô tô nổ ran ngoài cổng như tim Huyền hồi hộp trong ngực.
- **T206.03 · NGƯỜI DẪN · [Chồng hoàn toàn] · nghỉ 0,65 s**
  > Người chồng hoàn toàn trong mắt Huyền lúc ấy phải vô tâm, hết sức tin vợ, mù cả hai mắt, điếc cả hai tai.
- **T206.04 · NGƯỜI DẪN · [Mỹ thuật] · nghỉ 0,75 s**
  > Kim có đủ, lại kín đáo rất mỹ thuật.

[HÌNH/ÂM — KHÔNG ĐỌC: Phòng khách nhà Kim một buổi chiều, Tân đứng cạnh ghế, Kim rót rượu, Huyền áo dài ôm eo ngồi nghe, ô tô Tân đỗ ngoài cổng | AMB: room tone nhà Kim, phố ngoài cổng, người hầu đi lại xa | FOLEY: ly rượu chạm nhau, ghế dịch trên gạch hoa, chìa khóa ô tô xoay trong tay Tân]

- **T206.05 · NGƯỜI DẪN · [Chuyển] · nghỉ 0,65 s**
  > Một buổi chiều, Tân đến nhà Kim. Không ăn cơm. Không mời tiệc. Chỉ ngồi xoay chìa khóa ô tô trong tay. Cười như người vừa nghĩ ra một kế hoạch rất đứng đắn.
- **T207 · TÂN · nghỉ 0,75 s**
  > Anh Kim này. Bà Hội là vợ một người bạn quá cố của tôi. Góa chồng sáu năm nay. Từ Ninh Bình lên Hà Nội ít ngày. Muốn tôi dùng xe đưa đi thăm động Tam Thanh. Tôi mời chị nhà đi cùng. Hai người đàn bà có bạn đường cho vui. Tôi cũng khỏi mang tiếng thị phi.
- **T208 · HUYỀN · nghỉ 0,45 s**
  > Đi xa thế, lại không có anh Kim, em thấy bất tiện lắm.
- **T209 · KIM · nghỉ 0,75 s**
  > Bất tiện cái gì? Ba người đi với nhau. Có bà Hội làm chứng. Ai nói được gì? Mợ đừng hủ bại nữa. Sống đời mới. Âu hóa. Mà cứ nghi ngờ như người cổ thì còn gì là lịch sự. Tôi giao vợ tôi cho anh Tân. Anh nhớ lái cẩn thận. Đường Lạng Sơn rừng núi. Đừng phóng bạt mạng.
- **T210 · TÂN · nghỉ 0,65 s**
  > Anh yên tâm. Sáng mai bảy giờ tôi đánh xe đến. Chị nhà sửa soạn sẵn. Mời bà Hội uống chén nước rồi đi ngay. Đi ba giờ. Về ba giờ. Sẩm tối đã về Hà Nội rồi.
- **T211 · NGƯỜI DẪN · [Phải phép] · nghỉ 0,55 s**
  > Huyền cãi chồng một câu cho phải phép. Trong bụng sướng mê tơi. Sáng mai. Bảy giờ. Một chiếc ô tô. Một tấm bình phong tên bà Hội. Và một ngày dài không có chồng ngồi giữa.
- **T211.02 · NGƯỜI DẪN · [Hook] · nghỉ 0,75 s**
  > Anh ta không biết. Sáng mai chiếc ô tô ấy sẽ đưa Huyền lên đồi cỏ Tam Thanh. Nơi bà Hội ngủ gật dưới gốc cây. Còn Tân thì thức rất tỉnh.

[HÌNH/ÂM — KHÔNG ĐỌC: Huyền nhìn Kim rồi nhìn Tân, Kim cười tự hào, ô tô ngoài cổng nổ máy J-cut sang đường Lạng Sơn | AMB: room tone nhà Kim chuyển sang động cơ ô tô và gió đường rừng | FOLEY: ly rượu đặt xuống, then cổng mở, bánh xe lăn trên đường]

---

[HÌNH/ÂM — KHÔNG ĐỌC · KHÔNG VOICE · PRODUCTION TAKE CẢNH 10 (2026-12-29): bảng take 71 hình ghi đầy đủ trong `06_COMIC_PAGE_DIRECTION.md`, mục `Take SC-10 — file hình dùng cho từng frame`, ảnh ở `images/sc10-20261229/`, QA log `images/sc10-20261229/IMAGE_QA_LOG-SC10.md`, chờ owner duyệt. Không ghi bảng take vào file kịch bản khóa này để tránh làm bẩn thoại/T lines.]

## Cảnh 11 — Picnic đồi cỏ và chiếc xe bên cánh đồng

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 8 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Ô tô Tân trên đường Lạng Sơn, bà Hội áo dài nâu ngủ gật cạnh Huyền áo dài lụa xanh ngọc ôm eo tóc uốn sóng son đỏ, Tân vét trắng lái xe; picnic đồi cỏ Tam Thanh khăn trải cỏ, đồ hộp, chai rượu đỏ, bà Hội nằm nghiêng ngủ dưới gốc cây | AMB: động cơ ô tô trên đường Lạng Sơn, gió rừng lùa qua cửa xe, chim rừng gọi xa, suối xa, gió đồi cỏ | FOLEY: bánh xe nghiến sỏi, tóc và tà áo bay trong gió, bà Hội ngáy khẽ theo nhịp xe, ly rượu chạm nhau, vải khăn picnic lay trong gió, giày cao gót bước trên cỏ mềm]

- **T211.902 · NGƯỜI DẪN · [Chuyển cảnh văn học] · nghỉ 0,85 s**
  > Sáng hôm sau, ngoài cổng nhà Kim, sương còn đọng trên mui xe; động cơ vừa nổ máy, bánh xe đã lăn khỏi phố.
- **T212 · NGƯỜI DẪN · [Đường Lạng Sơn] · nghỉ 0,65 s**
  > Chiếc xe đưa ba người rời Hà Nội, hướng về phía Lạng Sơn. Phố phường dần lùi lại phía sau.
- **T212.01 · NGƯỜI DẪN · [Đường Lạng Sơn] · nghỉ 0,65 s**
  > Nhường chỗ cho những triền núi xanh nối nhau đến tận chân trời. Con đường quanh co uốn lượn giữa núi rừng. Lúc ẩn dưới bóng cây.
- **T212.02 · NGƯỜI DẪN · [Đường Lạng Sơn] · nghỉ 0,65 s**
  > Lúc mở ra trước những thung lũng ngập nắng. Huyền ngồi bên cửa sổ. Để mặc làn gió mát thổi tung những lọn tóc.
- **T212.03 · NGƯỜI DẪN · [Đường Lạng Sơn] · nghỉ 0,65 s**
  > Tà áo dài xanh ngọc khẽ bay theo từng nhịp xe. Thỉnh thoảng, cô quay sang Tân. Hai ánh mắt vừa chạm nhau đã vội nhìn đi nơi khác.
- **T212.04 · NGƯỜI DẪN · [Đường Lạng Sơn] · nghỉ 0,65 s**
  > Chẳng ai nói gì. Nhưng dường như cả hai đều hiểu. Chuyến đi này không đơn thuần chỉ để ngắm cảnh.
- **T212.005 · NGƯỜI DẪN · [Bà Hội say xe] · nghỉ 0,55 s**
  > Chỉ tội nghiệp bà Hội. Đường núi quanh co khiến bà chóng mặt. Người mệt lả. Bà đành ngả lưng xuống ghế. Dặn hai cháu cứ tự nhiên ngắm cảnh. Đừng bận tâm đến mình.
- **T212.006 · NGƯỜI DẪN · [Đắp khăn] · nghỉ 0,55 s**
  > Huyền ân cần lấy chiếc khăn choàng đắp lên vai bà. Bà Hội mỉm cười cảm ơn. Rồi nhắm mắt nghỉ ngơi. Chẳng bao lâu, tiếng thở đều đều đã cho biết bà ngủ say.
- **T212.01 · NGƯỜI DẪN · [Đồi cỏ Tam Thanh] · nghỉ 0,65 s**
  > Đến vùng đồi cỏ Tam Thanh, cả ba dừng xe nghỉ chân. Giữa khoảng trời rộng lớn, một tấm khăn picnic được trải dưới bóng cây. Rượu đỏ, đồ ăn và trái cây lần lượt được bày ra.
- **T212.01.01 · NGƯỜI DẪN · [Đồi cỏ Tam Thanh] · nghỉ 0,65 s**
  > Nhưng bà Hội vẫn chưa hết mệt. Bà chọn một gốc cây râm mát. Nằm xuống nghỉ thêm.
- **T212.01.02 · NGƯỜI DẪN · [Đồi cỏ Tam Thanh] · nghỉ 0,65 s**
  > Kể cũng lạ. Sếp Kim cẩn thận cử người đi theo để giữ gìn khuôn phép. Nào ngờ người giữ khuôn phép lại ngủ ngon lành nhất chuyến đi.
- **T212.01.03 · NGƯỜI DẪN · [Đồi cỏ Tam Thanh] · nghỉ 0,65 s**
  > Thành thử, có bà Hội đi cùng hay không. Lúc này cũng chẳng khác nhau là mấy.
- **T213 · NGƯỜI DẪN · [Bên thung lũng] · nghỉ 0,65 s**
  > Thấy bà Hội đã ngủ say, Tân rủ Huyền đi dạo một lát. Cô thoáng nhìn về phía gốc cây. Rồi nhẹ nhàng gật đầu. Hai người men theo con đường nhỏ phủ đầy cỏ dại. Đi xa dần khỏi chỗ nghỉ. Tiếng nói chuyện ban đầu còn rộn ràng. Rồi thưa dần. Cuối cùng, cả hai dừng lại bên một phiến đá lớn. Nơi có thể nhìn xuống thung lũng xanh trải dài phía dưới.
- **T213.001 · NGƯỜI DẪN · [Gió núi] · nghỉ 0,65 s**
  > Gió từ thung lũng thổi lên. Mang theo hơi mát của núi rừng. Huyền đưa tay giữ mái tóc đang bay.
- **T213.001.01 · NGƯỜI DẪN · [Gió núi] · nghỉ 0,65 s**
  > Mắt hướng về phía xa. Tân đứng bên cạnh. Nhưng chẳng còn tâm trí nào ngắm cảnh.
- **T213.001.02 · NGƯỜI DẪN · [Gió núi] · nghỉ 0,65 s**
  > Ánh mắt hắn cứ dừng lại trên gương mặt Huyền. Cô biết điều đó. Một người phụ nữ tinh ý như Huyền.
- **T213.001.03 · NGƯỜI DẪN · [Gió núi] · nghỉ 0,65 s**
  > Làm sao không nhận ra ánh mắt của một người đàn ông đang dành cho mình. Thế nhưng lần này, cô không né tránh.
- **T213.002 · NGƯỜI DẪN · [Giằng co] · nghỉ 0,65 s**
  > Có những khoảnh khắc trong đời. Người ta biết rất rõ điều gì nên làm. Điều gì không nên làm.
- **T213.002.01 · NGƯỜI DẪN · [Giằng co] · nghỉ 0,65 s**
  > Nhưng biết là một chuyện. Còn có đủ can đảm để quay lưng hay không. Lại là chuyện khác.
- **T213.002.02 · NGƯỜI DẪN · [Giằng co] · nghỉ 0,65 s**
  > Huyền cũng vậy. Cô biết mình đã có chồng. Biết người đàn ông đứng cạnh là bạn của Kim.
- **T213.002.03 · NGƯỜI DẪN · [Giằng co] · nghỉ 0,65 s**
  > Và biết rằng, nếu lúc này quay về bên bà Hội. Mọi chuyện vẫn có thể dừng lại như chưa từng xảy ra. Nhưng chẳng hiểu vì sao, đôi chân cô cứ đứng yên.
- **T213.002.04 · NGƯỜI DẪN · [Giằng co] · nghỉ 0,65 s**
  > Có lẽ điều khiến Huyền sợ nhất lúc ấy. Không phải là Tân sẽ tiến thêm một bước. Mà là chính cô cũng đang mong hắn làm như vậy.
- **T213.003 · NGƯỜI DẪN · [Khoảng cách] · nghỉ 0,65 s**
  > Tân hôm nay khác hẳn vẻ bông đùa thường ngày. Hắn không còn những lời tán tỉnh nửa đùa nửa thật. Cũng chẳng cố làm Huyền bật cười.
- **T213.003.01 · NGƯỜI DẪN · [Khoảng cách] · nghỉ 0,65 s**
  > Hắn chỉ lặng lẽ nhìn cô. Rồi chậm rãi đưa tay ra. Những ngón tay vừa chạm nhau, Huyền đã khẽ giật mình.
- **T213.003.02 · NGƯỜI DẪN · [Khoảng cách] · nghỉ 0,65 s**
  > Nhưng cô không rút tay lại. Giữa núi rừng rộng lớn, hai người đứng rất gần nhau. Gần đến mức chẳng ai còn muốn giả vờ.
- **T213.003.03 · NGƯỜI DẪN · [Khoảng cách] · nghỉ 0,65 s**
  > Rằng đây chỉ là một cuộc dạo chơi bình thường.
- **T213.004 · NGƯỜI DẪN · [Tiếng động bất ngờ] · nghỉ 0,55 s**
  > Bỗng từ phía gốc cây vọng lại một tiếng ho. Huyền giật mình quay đầu. Tân cũng lập tức buông tay.
- **T213.004.01 · NGƯỜI DẪN · [Tiếng động bất ngờ] · nghỉ 0,55 s**
  > Cả hai nhìn về phía bà Hội. Nhưng bà chỉ trở mình. Kéo lại chiếc khăn choàng rồi tiếp tục ngủ.
- **T213.004.02 · NGƯỜI DẪN · [Tiếng động bất ngờ] · nghỉ 0,55 s**
  > Huyền thở nhẹ. Tân nhìn cô, nở một nụ cười. Và lần này, chính Huyền cũng bật cười theo.
- **T213.004.03 · NGƯỜI DẪN · [Tiếng động bất ngờ] · nghỉ 0,55 s**
  > Tiếng cười rất khẽ. Nhưng đủ để xóa đi chút ngượng ngùng còn sót lại giữa hai người.
- **T213.01 · NGƯỜI DẪN · [Nụ hôn đầu] · nghỉ 0,75 s**
  > Khi tiếng cười lắng xuống, Tân vẫn đứng đó. Bàn tay chưa rời khỏi tay Huyền. Hắn nhìn cô như chờ đợi một câu trả lời.
- **T213.01.01 · NGƯỜI DẪN · [Nụ hôn đầu] · nghỉ 0,75 s**
  > Huyền cúi mắt. Trong một thoáng, hình ảnh Kim chợt hiện lên trong đầu. Người chồng vẫn tin tưởng vợ.
- **T213.01.02 · NGƯỜI DẪN · [Nụ hôn đầu] · nghỉ 0,75 s**
  > Vẫn nghĩ rằng chuyến đi này chỉ là một cuộc dạo chơi vô hại. Cô khẽ ngước nhìn Tân. Và rồi, khi hắn nghiêng người lại gần, Huyền không tránh.
- **T213.01.03 · NGƯỜI DẪN · [Nụ hôn đầu] · nghỉ 0,75 s**
  > Nụ hôn đầu tiên diễn ra giữa một buổi chiều đầy gió. Trên ngọn đồi vắng. Cách không xa nơi bà Hội vẫn đang ngủ say.
- **T213.01.04 · NGƯỜI DẪN · [Nụ hôn đầu] · nghỉ 0,75 s**
  > Khi hai người rời nhau, Huyền im lặng rất lâu. Cô hiểu, từ giây phút ấy. Có những điều đã không còn như trước nữa.
- **T213.02 · NGƯỜI DẪN · [Lời bình] · nghỉ 0,75 s**
  > Người ta vẫn bảo. Ranh giới giữa tình bạn và tình yêu đôi khi chỉ cách nhau một bước chân. Nhưng với Huyền và Tân, bước chân ấy lại đưa họ sang một con đường khác.
- **T213.02.01 · NGƯỜI DẪN · [Lời bình] · nghỉ 0,75 s**
  > Một con đường mà cả hai đều biết là không nên đi. Nhưng cuối cùng vẫn lựa chọn. Còn sếp Kim đáng kính của chúng ta thì sao?
- **T213.02.02 · NGƯỜI DẪN · [Lời bình] · nghỉ 0,75 s**
  > Giờ này, có lẽ ông vẫn đang yên tâm. Vì đã cử được bà Hội đi cùng để trông nom vợ. Chỉ tiếc rằng, người được giao nhiệm vụ giữ cửa lại ngủ quá say.
- **T213.02.03 · NGƯỜI DẪN · [Lời bình] · nghỉ 0,75 s**
  > Mà khi bà tỉnh dậy. Có một cánh cửa khác đã mở ra. Chẳng ai còn đóng lại được nữa.

[HÌNH/ÂM — KHÔNG ĐỌC: Bóng hai người trên hòn đá, bà Hội vẫn ngủ xa dưới gốc cây, ô tô đỗ bên đường thuộc địa | AMB: gió rừng, suối xa, chim gọi nhau | FOLEY: vải áo cọ nhau, hơi thở gần, cỏ mềm dưới giày]

- **T214 · HUYỀN · [Bối rối, giọng nhỏ] · nghỉ 0,35 s**
  > Anh Tân... Chúng mình đang làm gì thế này? Nếu anh Kim biết được thì...
- **T215 · TÂN · [Trầm giọng, dịu dàng] · nghỉ 0,65 s**
  > Huyền, em có bao giờ tự hỏi. Mình đã sống bao lâu chỉ để làm một người vợ ngoan chưa? Còn những điều em mong muốn. Những rung động trong lòng em. Có ai thực sự quan tâm không? Anh không biết Kim đã nhìn em như thế nào. Nhưng với anh, em không chỉ là vợ của một người bạn. Em là Huyền. Là người phụ nữ khiến anh không thể ngừng nghĩ đến.
- **T215.01 · NGƯỜI DẪN · [Trở về thực tại] · nghỉ 0,65 s**
  > Những lời ấy khiến Huyền lặng người. Đã bao lâu rồi cô mới được nghe những lời khiến trái tim mình rung động đến thế? Bỗng tiếng ho của bà Hội vang lên từ phía gốc cây.
- **T215.01.01 · NGƯỜI DẪN · [Trở về thực tại] · nghỉ 0,65 s**
  > Cả hai giật mình quay lại. Huyền vội chỉnh tà áo dài. Tân sửa lại ve áo vét trắng.
- **T215.01.02 · NGƯỜI DẪN · [Trở về thực tại] · nghỉ 0,65 s**
  > Rồi họ trở về chỗ nghỉ. Cố tỏ ra như chẳng có chuyện gì xảy ra. Nhưng cả hai đều hiểu.
- **T215.01.03 · NGƯỜI DẪN · [Trở về thực tại] · nghỉ 0,65 s**
  > Từ giây phút ấy, mọi chuyện đã khác.
- **T215.02 · NGƯỜI DẪN · [Chuyến xe trở về] · nghỉ 0,75 s**
  > Chiều xuống, chiếc ô tô đưa ba người trở về Hà Nội. Bà Hội vui vẻ kể chuyện phong cảnh. Còn Huyền chỉ lặng lẽ nhìn qua cửa kính.
- **T215.02.01 · NGƯỜI DẪN · [Chuyến xe trở về] · nghỉ 0,75 s**
  > Phía trước, Tân thỉnh thoảng nhìn vào gương chiếu hậu. Mỗi lần ánh mắt chạm nhau. Cả hai lại vội nhìn đi nơi khác.
- **T215.02.02 · NGƯỜI DẪN · [Chuyến xe trở về] · nghỉ 0,75 s**
  > Chuyến đi kết thúc đúng như sếp Kim mong đợi. Bà Hội bình an. Huyền trở về nguyên vẹn.
- **T215.02.03 · NGƯỜI DẪN · [Chuyến xe trở về] · nghỉ 0,75 s**
  > Mọi chuyện tưởng chừng chẳng có gì thay đổi. Chỉ tiếc rằng, lúc rời Hà Nội. Huyền mang theo một trái tim còn do dự.
- **T215.02.04 · NGƯỜI DẪN · [Chuyến xe trở về] · nghỉ 0,75 s**
  > Nhưng khi trở về. Cô đã mang theo một bí mật mà chồng mình không hề hay biết.

[HÌNH/ÂM — KHÔNG ĐỌC: Montage nhiều đêm ô tô đỗ bên vệ đường thuộc địa cách Hà Nội năm cây số, cánh đồng mênh mông, cây gạo đứng lặng dưới trăng, trong xe đèn nhỏ xanh mờ, cửa kính phủ hơi nước, bóng hai người gần lại sau kính mờ, không tả trực diện | AMB: cánh đồng đêm, dế kêu, gió qua lúa, ô tô xa rất thưa | FOLEY: cửa xe khép khẽ, da ghế cọ nhau, vải lụa sột soạt, hơi thở gần | LẶNG: giữ tiếng dế và gió đồng sau lời dẫn]

- **T216 · NGƯỜI DẪN · [Những chuyến xe đêm] · nghỉ 0,55 s**
  > Sau chuyến đi Lạng Sơn, có một chuyện khá lạ. Chiếc ô tô của Tân thường xuyên rời Hà Nội vào lúc đêm khuya. Nhưng những chuyến đi ấy chẳng có điểm đến nào rõ ràng. Hắn chỉ lái chừng năm cây số. Rồi dừng lại bên một con đường vắng. Giữa cánh đồng mênh mông.
- **T216.001 · NGƯỜI DẪN · [Cây gạo dưới trăng] · nghỉ 0,65 s**
  > Ở đó có một cây gạo già đứng lặng dưới ánh trăng. Xung quanh chẳng có nhà cửa. Chỉ có tiếng dế rả rích và gió thổi qua đồng lúa. Đêm nào cũng vậy, khi động cơ vừa tắt. Một ngọn đèn xanh nhỏ lại sáng lên trong xe. Nhưng Tân không đi một mình.
- **T216.002 · NGƯỜI DẪN · [Dấu son đỏ] · nghỉ 0,65 s**
  > Dưới ánh đèn xanh mờ, một bàn tay phụ nữ khẽ đặt lên thành ghế. Rồi một tiếng cười rất nhỏ vang lên. Tân nghiêng người sang bên cạnh. Trên ve áo vét trắng của hắn. Chẳng biết từ lúc nào đã xuất hiện một vệt son đỏ. Màu son ấy, nếu sếp Kim trông thấy. Có lẽ ông sẽ nhận ra ngay. Bởi đó chính là màu son Huyền vẫn thường dùng.
- **T216.003 · NGƯỜI DẪN · [Sau lớp kính mờ] · nghỉ 0,65 s**
  > Huyền ngồi sát bên Tân. Mái tóc đen dài buông xuống một bên vai. Dưới ánh đèn xanh, gương mặt cô vừa quen thuộc.
- **T216.003.01 · NGƯỜI DẪN · [Sau lớp kính mờ] · nghỉ 0,65 s**
  > Vừa có gì đó khác hẳn người vợ đoan trang thường xuất hiện bên cạnh Kim. Tân kéo cô lại gần. Huyền vòng tay qua cổ hắn.
- **T216.003.02 · NGƯỜI DẪN · [Sau lớp kính mờ] · nghỉ 0,65 s**
  > Màu son đỏ lại in thêm một vệt trên áo vét trắng. Tiếng vải lụa khẽ sột soạt. Hòa cùng tiếng gió ngoài đồng.
- **T216.003.03 · NGƯỜI DẪN · [Sau lớp kính mờ] · nghỉ 0,65 s**
  > Ngoài kia, cây gạo vẫn đứng im dưới trăng. Còn trong chiếc xe nhỏ, những lời thì thầm dần lắng xuống. Trên cửa kính, một lớp hơi nước mỏng dần phủ kín.
- **T216.003.04 · NGƯỜI DẪN · [Sau lớp kính mờ] · nghỉ 0,65 s**
  > Che khuất ánh đèn xanh và những bóng người phía trong.
- **T216.005 · NGƯỜI DẪN · [Những cái cớ] · nghỉ 0,65 s**
  > Những đêm Kim đi vắng đến khuya. Có khi sang nhà chú tiêm thuốc. Huyền lại lấy cớ đi xem hát hoặc thăm bạn.
- **T216.005.01 · NGƯỜI DẪN · [Những cái cớ] · nghỉ 0,65 s**
  > Cô bước ra khỏi nhà như mọi lần. Rồi lặng lẽ lên chiếc xe Tân đang đợi ở đầu phố. Kim vốn tự hào có một người vợ tân thời.
- **T216.005.02 · NGƯỜI DẪN · [Những cái cớ] · nghỉ 0,65 s**
  > Ông không thích quản thúc. Cũng chẳng mấy khi hỏi vợ đi đâu, gặp ai. Thành thử, người cần đề phòng nhất lại chính là người chẳng đề phòng điều gì.
- **T217 · TÂN · [Hứa, giọng dịu dàng] · nghỉ 0,65 s**
  > Anh sắp sang Pháp. Em chờ anh, rồi mình đi cùng nhau.
- **T218 · HUYỀN · [Dò hỏi, có chút bất an] · nghỉ 0,55 s**
  > Anh vừa nói hôn nhân làm hại ái tình, không bao giờ lấy vợ nữa. Giờ anh hứa đưa em đi cùng, là thật, hay chỉ hứa trong chiếc xe này, khi trời tối và không ai nhìn thấy?
- **T219 · TÂN · [Quả quyết] · nghỉ 0,65 s**
  > Anh không hứa hôn nhân. Anh hứa một chuyến đi. Chờ anh thu xếp xong, anh sẽ đón em. Thế đã đủ thật chưa?
- **T219.01 · NGƯỜI DẪN · [Lời hứa khéo léo] · nghỉ 0,75 s**
  > Nghe thì quả là một lời hứa có đầu có đuôi. Nhưng ngẫm kỹ mới thấy, Tân khéo thật. Huyền hỏi về tương lai của hai người.
- **T219.01.01 · NGƯỜI DẪN · [Lời hứa khéo léo] · nghỉ 0,75 s**
  > Hắn lại chỉ hứa một chuyến đi. Cô muốn biết mình có được yêu thương lâu dài hay không. Hắn lại chỉ hứa một chuyến đi không ngày, không nơi, không giờ.
- **T219.01.02 · NGƯỜI DẪN · [Lời hứa khéo léo] · nghỉ 0,75 s**
  > Một người hỏi chuyện cả đời. Một người chỉ trả lời chuyện lên đường. Vậy mà giữa lúc trái tim đang say mê.
- **T219.01.03 · NGƯỜI DẪN · [Lời hứa khéo léo] · nghỉ 0,75 s**
  > Đôi khi chỉ một lời hứa có vẻ chắc chắn cũng đủ khiến người ta tự thuyết phục mình.
- **T219.02 · NGƯỜI DẪN · [Lời bình] · nghỉ 0,75 s**
  > Nói cho công bằng. Ngoại tình vẫn là ngoại tình. Chẳng có nỗi niềm nào biến điều sai thành đúng.
- **T219.02.01 · NGƯỜI DẪN · [Lời bình] · nghỉ 0,75 s**
  > Nhưng muốn hiểu vì sao cô đi đến bước đường này. Cũng phải nhìn lại cuộc hôn nhân của cô. Kim cho vợ tiền bạc, danh phận và những cuộc vui.
- **T219.02.02 · NGƯỜI DẪN · [Lời bình] · nghỉ 0,75 s**
  > Nhưng lại chẳng mấy khi để tâm đến những điều cô thực sự mong muốn. Ông thích đem vẻ đẹp của vợ ra khoe với bạn bè. Thích nhìn người khác ngưỡng mộ mình có một người vợ hấp dẫn.
- **T219.02.03 · NGƯỜI DẪN · [Lời bình] · nghỉ 0,75 s**
  > Để rồi chính ông lại vô tư đẩy Huyền đến gần Tân. Một người đàn ông biết nói những lời mà cô đã mong được nghe từ lâu. Kim muốn vợ biết cười duyên.
- **T219.02.04 · NGƯỜI DẪN · [Lời bình] · nghỉ 0,75 s**
  > Biết chiều lòng khách. Biết khiến đàn ông lưu luyến. Nhưng ông lại tin rằng trái tim cô sẽ chẳng vì thế mà rung động.
- **T219.02.05 · NGƯỜI DẪN · [Lời bình] · nghỉ 0,75 s**
  > Khác nào bảo một người cứ đứng giữa trời mưa. Để mặc nước đổ xuống đầu. Nhưng nhất định không được ướt.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 5 s · KHÔNG VOICE: Ánh đèn xanh trong xe tắt. Huyền ngồi bên cửa kính, mái tóc hơi rối, màu son phai. Tân khởi động xe. Chiếc ô tô rời cây gạo, chạy về phía Hà Nội | AMB: tiếng dế và gió đồng nhỏ dần | FOLEY: động cơ khởi động, bánh xe lăn trên đường]

- **T220 · NGƯỜI DẪN · [Trên đường về] · nghỉ 0,85 s**
  > Chiếc xe lại lăn bánh về Hà Nội. Huyền ngồi im bên cửa kính. Mái tóc rối.
- **T220.01 · NGƯỜI DẪN · [Trên đường về] · nghỉ 0,85 s**
  > Màu son đã phai một nửa. Cô khẽ kéo lại tà áo dài. Lòng ngổn ngang những cảm xúc khó gọi thành tên.
- **T220.02 · NGƯỜI DẪN · [Trên đường về] · nghỉ 0,85 s**
  > Những phút gần gũi vừa qua khiến cô tin rằng mình đang được yêu. Nhưng khi màn đêm dần lùi lại phía sau. Một câu hỏi cứ trở đi trở lại trong đầu.
- **T220.03 · NGƯỜI DẪN · [Trên đường về] · nghỉ 0,85 s**
  > Liệu Tân có thật lòng với cô? Hay tất cả những lời ngọt ngào ấy cũng sẽ tan biến khi hắn rời khỏi Hà Nội?
- **T220.03.901 · NGƯỜI DẪN · [CH-9 tả cảnh] · nghỉ 0,65 s**
  > Xe đưa Huyền về cổng nhà Kim. Trời đã sáng dần.

[HÌNH/ÂM — KHÔNG ĐỌC: Cổng nhà Kim đóng kín, ô tô Tân khuất dần trên con đường vắng, trời sáng dần | AMB: không gian buổi sáng, tiếng bước chân người hầu | FOLEY: tiếng then cửa]

---

[HÌNH/ÂM — KHÔNG ĐỌC · KHÔNG VOICE · PRODUCTION TAKE CẢNH 11 (2026-12-29): bảng take 84 hình ghi đầy đủ trong `06_COMIC_PAGE_DIRECTION.md`, mục `Take SC-11 — file hình dùng cho từng frame`, ảnh ở `images/sc11-20261229/`, QA log `images/sc11-20261229/IMAGE_QA_LOG-SC11.md`, chờ owner duyệt. Không ghi bảng take vào file kịch bản khóa này để tránh làm bẩn thoại/T lines.]

## Cảnh 12 — Người chồng đã biết

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 6 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Phòng khách nhà Kim buổi chiều vắng người hầu, Kim vét xám khoanh tay đứng nghiêm, Huyền áo dài đứng đối diện | AMB: room tone nhà Kim buổi chiều, phố ngoài cổng xa | FOLEY: đồng hồ tích tắc, tách trà đặt xuống bàn]

- **T222.01.901 · NGƯỜI DẪN · [CH-9 tả cảnh] · nghỉ 0,65 s**
  > Kim khoanh tay đứng nghiêm trong phòng, nhìn Huyền rất lâu.
- **T222.01 · NGƯỜI DẪN · [Đã biết] · nghỉ 0,65 s**
  > Chiều hôm ấy, Kim cho người hầu lui hết. Trong phòng khách chỉ còn hai vợ chồng. Ông không nổi giận. Cũng chẳng lớn tiếng. Chỉ ngồi nhìn Huyền rất lâu. Rồi bất ngờ hỏi một câu về hạnh phúc của người đàn bà văn minh. Một câu hỏi nghe qua tưởng như bình thường. Nhưng với Huyền, đó là khởi đầu của một cơn ác mộng.
- **T223 · KIM · [Hỏi] · nghỉ 0,65 s**
  > Hạnh phúc của một người đàn bà ở thời buổi văn minh này là thế nào. Huyền có biết không?
- **T224 · NGƯỜI DẪN · [Giật mình] · nghỉ 0,65 s**
  > Huyền giật mình. Cô lúng túng. Muốn đáp ngay mà không đáp ngay được. Vẻ sợ hãi lộ ra nét mặt. Kim nhìn thấy. Ông cười nhạt.

- **T228 · KIM · [Cười nhạt] · nghỉ 0,55 s**
  > Huyền không trả lời được à? Để anh nói hộ nhé. Hạnh phúc của một người đàn bà văn minh là có một người chồng có tiền của. Có danh giá. Yêu chiều mình hết sức. Để rồi cho chồng mọc sừng.
- **T229 · NGƯỜI DẪN · [Lạnh giá] · nghỉ 0,65 s**
  > Huyền lạnh giá cả người. Cô cúi mặt xuống. Y như thú tội. Nhà hôm ấy vắng. Người hầu đã bị Kim sai đi hết. Không còn ai để cô cầu cứu.
- **T229.01 · KIM · [Kết tội] · nghỉ 0,55 s**
  > Đồ khốn nạn. Thú tội đi. Mày đi ngủ lang với thằng Tân đã bao nhiêu lần rồi? Tao ăn ở với mày như thế. Tao đã có lỗi gì với mày chưa. Mà mày lừa dối tao như thế?
- **T230 · HUYỀN · [Chối] · nghỉ 0,55 s**
  > Ai bảo cậu thế?

- **T230.005 · KIM · [Chứng cứ] · nghỉ 0,65 s**
  > Ai bảo tao, mày không cần biết. Thứ bảy tuần trước, mày nói đi mua khuy áo. Nhưng bảy giờ rưỡi, người ta thấy mày lên xe Tân ở vườn hoa Paul Bert. Hai đứa phóng qua cầu Sông Cái. Chín giờ, nó thả mày ở vườn hoa Hàng Đậu. Mày thuê xe tay về trước. Nửa giờ sau, Tân mới đến rủ tao đi đánh mạt chược. Có không?
- **T230.01 · NGƯỜI DẪN · [Không sai một ly] · nghỉ 0,65 s**
  > Huyền tái mặt. Từng giờ. Từng địa điểm. Kim đều nói đúng. Cô cứ tưởng những cuộc hẹn ấy đã được che giấu kín đáo. Nào ngờ chồng mình biết cả chuyện cô lên xe ở đâu. Xuống xe lúc nào. Nhưng ai đã báo cho Kim biết? Huyền không biết. Và Kim cũng chẳng chịu tiết lộ. Cô chưa kịp nghĩ thêm thì chồng đã tiếp tục kể ra một cuộc hẹn khác.
- **T231 · KIM · [Chứng cứ hai] · nghỉ 0,65 s**
  > Chưa hết. Tối thứ năm, nó lại đón mày ở Đài Trận Vong chiến sĩ. Rồi đưa mày về phía Kim Liên. Sau đó thả mày ở nhà Đấu Xảo Maurice Long. Mày còn muốn tao kể tiếp không? Cái xe hơi của nó chính là một cái nhà săm. Từ xưa đến nay, mày đã ngủ lang với nó ít nhất vài ba chục lần. Đáng mặt phụ nữ tân tiến lắm.
- **T232 · HUYỀN · [Đổ lỗi] · nghỉ 0,55 s**
  > Cậu đừng ghen bóng gió như thế. Cậu kéo ghế đặt tôi ngồi sát Tân. Dặn tôi cười, rót rượu, tiếp cho mặn mà. Nếu tôi đi chơi với Tân là tại cậu bắt buộc tôi. Cái ấy không phải tự tôi. Nói thí dụ tôi có ngoại tình nữa. Thì cũng tại cậu.
- **T233 · NGƯỜI DẪN · [Bất tỉnh] · nghỉ 0,85 s**
  > Huyền chưa kịp nói hết câu thì Kim đánh cô. Cô ngã xuống và bất tỉnh. Khi mở mắt, Huyền đã nằm trên giường. Một bên mặt đau nhức. Căn phòng im lặng đến lạ. Kim ngồi bên cạnh. Cúi đầu viết gì đó bằng bút chì trên tờ giấy trắng. Ông không nhìn vợ. Và chính sự bình thản ấy khiến Huyền càng thêm sợ hãi.

[HÌNH/ÂM — KHÔNG ĐỌC: Phòng ngủ nhà Kim, Huyền nằm trên giường mặt tái, Kim ngồi cạnh viết bút chì trên giấy kê bìa sách | AMB: room tone phòng ngủ, phố xa | FOLEY: bút chì viết giấy, chăn vải sột soạt]

- **T234 · KIM · [Bài học] · nghỉ 0,65 s**
  > Thật là một bài học cho bọn đàn ông ngu dại, quá tin vợ. Trong số ấy có tao. Tao cũng là thằng khốn nạn. Nhưng tao yêu quý mày mà mắc tiếng khốn nạn. Thì đó không phải cớ cho mày lừa tao. Đi ngủ với một thằng khốn nạn khác.
- **T234.01 · NGƯỜI DẪN · [Quỳ xin] · nghỉ 0,65 s**
  > Huyền hiểu rằng chối cãi lúc này chỉ khiến mọi chuyện tồi tệ hơn. Cô gượng ngồi dậy. Rồi quỳ xuống trước mặt chồng. Người đàn bà từng được Kim nâng niu. Đưa đi dự tiệc. Khoe với bạn bè. Giờ chắp hai tay van xin trong nước mắt.
- **T236 · HUYỀN · [Xin tha] · nghỉ 0,65 s**
  > Em lạy anh nghìn lạy. Em quả là đứa khốn nạn. Xin anh tha thứ cho.
- **T237 · KIM · [Ly dị] · nghỉ 0,65 s**
  > Được lắm. Biết điều lắm. Thế nào, ly dị nhé? Để tao dắt mày về nhà. Cho bố mẹ mày nghe những chuyện đê nhục của mày. Rồi dắt mày đến tòa. Cho mày nhận tội trước mặt quan tòa. Rồi mày muốn lấy đứa nào thì lấy. Đi theo thằng nào thì theo.
- **T237.005 · HUYỀN · [Không ly dị] · nghỉ 0,55 s**
  > Không. Không ly dị.
- **T237.01 · NGƯỜI DẪN · [Sợ bố mẹ nhục] · nghỉ 0,65 s**
  > Điều khiến Huyền kinh hãi nhất lúc này không chỉ là mất chồng. Cô còn nghĩ đến cha mẹ. Đến danh dự gia đình.
- **T237.01.01 · NGƯỜI DẪN · [Sợ bố mẹ nhục] · nghỉ 0,65 s**
  > Đến những lời đàm tiếu nếu chuyện ngoại tình bị đưa ra trước tòa. Huyền chắp tay như đứng trước tượng Phật. Khóc lóc nhận mình đã hiểu sai hai chữ văn minh, xã giao.
- **T237.01.02 · NGƯỜI DẪN · [Sợ bố mẹ nhục] · nghỉ 0,65 s**
  > Cô xin Kim thương lấy một người đàn bà nhẹ dạ, đã biết ăn năn. Nhưng Kim không định tha thứ dễ dàng.

[HÌNH/ÂM — KHÔNG ĐỌC: Kim ngồi bàn chỉ ghế đối diện, đẩy tờ giấy viết chì về phía Huyền, Huyền khép nép ngồi xuống | AMB: room tone nhà Kim, đồng hồ xa | FOLEY: giấy đẩy trên mặt bàn, ghế dịch]

- **T238 · KIM · [Hình phạt] · nghỉ 0,75 s**
  > Tôi xin cô giữ kín cái sự sỉ nhục cho tôi. Và cho bà. Nhất là cho bà.
- **T238.01 · KIM · [Hình phạt] · nghỉ 0,75 s**
  > Từ đây trở đi sẽ là một cuộc đời khổ nhục. Bà sẽ được coi như đứa con đòi, con sen. Bà sẽ không còn một chút quyền hành gì của người vợ nữa.
- **T238.02 · KIM · [Hình phạt] · nghỉ 0,75 s**
  > Tôi có thể kính trọng một con nhà thổ ở ngõ Yên Thái. Nhưng tôi không kính trọng bà được. Không muốn ly dị thì cúi đầu trước những lời giao hẹn ấy.
- **T241 · HUYỀN · [Chịu phạt] · nghỉ 0,65 s**
  > Vâng. Xin vâng. Tội của em đã như thế. Hình phạt nào, cách xỉ vả nào. Em cũng cắn răng mà chịu.
- **T241.01 · KIM · [Giấy thú tội] · nghỉ 0,65 s**
  > Đọc xong rồi chép đúng nguyên văn ra tờ giấy khác. Ký tên xuống dưới. Ít ra cũng phải có tang chứng. Tôi không thích khẩu thuyết vô bằng.
- **T241.02 · NGƯỜI DẪN · [Đọc giấy] · nghỉ 0,75 s**
  > Huyền cầm tờ giấy lên đọc. Trong đó viết rằng cô đã nhiều lần ngoại tình với Tân. Đã đem tiền của chồng cùng nhân tình tiêu hoang.
- **T241.02.01 · NGƯỜI DẪN · [Đọc giấy] · nghỉ 0,75 s**
  > Rằng chồng muốn ly dị nhưng cô không chịu. Và rằng cô tự nguyện từ bỏ mọi quyền lợi của người vợ chính thất. Cuối cùng, tờ giấy còn ghi rõ.
- **T241.02.02 · NGƯỜI DẪN · [Đọc giấy] · nghỉ 0,75 s**
  > Tất cả đều do cô tự nguyện. Không hề bị chồng ép buộc. Huyền đọc đến đó thì khựng lại.
- **T241.02.03 · NGƯỜI DẪN · [Đọc giấy] · nghỉ 0,75 s**
  > Có những tội cô đã phạm. Nhưng cũng có những điều cô chưa từng làm.
- **T241.03 · HUYỀN · [Vu oan] · nghỉ 0,55 s**
  > Em xin anh đừng bắt viết khoản tiêu phí tiền của anh. Đó là lời vu oan.
- **T241.04 · KIM · [Không sửa] · nghỉ 0,65 s**
  > Phải viết. Đúng như thế. Không sai một chữ. Ít ra tôi cũng phải có một thứ khí giới đối phó với kẻ quyến rũ vợ tôi. Bà không muốn viết thì thôi.
- **T241.05 · NGƯỜI DẪN · [Chép như máy] · nghỉ 0,85 s**
  > Huyền nhìn tờ giấy rất lâu. Cô muốn cãi. Nhưng chỉ cần nghĩ đến chuyện ly dị.
- **T241.05.01 · NGƯỜI DẪN · [Chép như máy] · nghỉ 0,85 s**
  > Đến cảnh bố mẹ phải nghe những lời nhục nhã trước thiên hạ. Cô lại không còn đủ can đảm. Bàn tay run rẩy cầm lấy bút.
- **T241.05.02 · NGƯỜI DẪN · [Chép như máy] · nghỉ 0,85 s**
  > Từng dòng chữ hiện ra trên trang giấy. Chính tay cô đang chép lại những lời buộc tội mình. Kể cả điều cô vừa khẳng định là vu oan.
- **T241.05.03 · NGƯỜI DẪN · [Chép như máy] · nghỉ 0,85 s**
  > Cô ký tên, rồi điểm chỉ. Kim nhận lấy, gấp lại, cất vào túi áo. Từ giây phút ấy, ông không chỉ giữ một lời thú tội.
- **T241.05.04 · NGƯỜI DẪN · [Chép như máy] · nghỉ 0,85 s**
  > Ông còn giữ trong tay thứ có thể khiến Huyền phải cúi đầu mỗi khi muốn phản kháng. Kim đứng dậy, lấy mũ. Trước khi ra khỏi phòng, ông chỉ nói một câu.
- **T241.05.05 · NGƯỜI DẪN · [Chép như máy] · nghỉ 0,85 s**
  > Cảm ơn bà. Từ bây giờ bà sẽ sống một cuộc đời khác.

[HÌNH/ÂM — KHÔNG ĐỌC: Kim cất giấy vào túi áo bước ra, Huyền nằm trùm chăn trên giường, cửa phòng khép | AMB: room tone nhà Kim, phố xa | FOLEY: giấy gấp, cửa đóng, bước chân xa dần]

- **T241.06 · NGƯỜI DẪN · [Mười ngày] · nghỉ 1,40 s**
  > Suốt mười ngày sau đó, Huyền nằm liệt trên giường. Không phải vì cơn bệnh thông thường. Mà bởi tinh thần cô đã suy sụp đến mức chẳng còn thiết làm gì.
- **T241.06.01 · NGƯỜI DẪN · [Mười ngày] · nghỉ 1,40 s**
  > Kim vẫn đi về đều đặn. Trước mặt người hầu, ông hỏi vợ vài câu lấy lệ. Nhưng khi chỉ còn hai người, ông không nói với cô lấy nửa lời.
- **T241.06.02 · NGƯỜI DẪN · [Mười ngày] · nghỉ 1,40 s**
  > Huyền nằm quay mặt vào chăn. Khóc hết ngày này sang ngày khác. Cô đã sai khi phản bội chồng.
- **T241.06.03 · NGƯỜI DẪN · [Mười ngày] · nghỉ 1,40 s**
  > Nhưng cái giá phải trả không chỉ là mất mát tình yêu hay danh dự. Một cuộc đời khổ nhục mà Kim vừa tuyên bố. Giờ mới thực sự bắt đầu.

---

[HÌNH/ÂM — KHÔNG ĐỌC · KHÔNG VOICE · PRODUCTION TAKE CẢNH 12 (2026-12-29): bảng take 49 hình ghi đầy đủ trong `06_COMIC_PAGE_DIRECTION.md`, mục `Take SC-12 — file hình dùng cho từng frame`, ảnh ở `images/sc12-20261229/`, QA log `images/sc12-20261229/IMAGE_QA_LOG-SC12.md`, chờ owner duyệt. Không ghi bảng take vào file kịch bản khóa này để tránh làm bẩn thoại/T lines.]

## Cảnh 13 — Người tình không muốn cưới

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 6 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Xó bếp nhà Kim, Huyền ăn cơm cùng vú già thằng xe, giường riêng, Kim về khuya đập cửa | AMB: bếp đêm, phố khuya xa | FOLEY: bát cơm đặt xuống, cửa đập thình thình, chậu thau nước]

- **T242 · NGƯỜI DẪN · [Ba bốn tháng xó bếp] · nghỉ 0,75 s**
  > Ba bốn tháng sống dưới xó bếp. Huyền quen với những bữa cơm cùng người hầu. Quen với chiếc giường riêng.
- **T242.01 · NGƯỜI DẪN · [Ba bốn tháng xó bếp] · nghỉ 0,75 s**
  > Quen với ánh mắt lạnh nhạt. Có khi cô ngồi bên ngọn đèn dầu nhỏ. Chờ chồng đến bốn giờ đêm.
- **T242.02 · NGƯỜI DẪN · [Ba bốn tháng xó bếp] · nghỉ 0,75 s**
  > Kim về, đập cửa thình thình. Uống chén nước cô rót. Rửa mặt vào chậu thau cô bưng.
- **T242.03 · NGƯỜI DẪN · [Ba bốn tháng xó bếp] · nghỉ 0,75 s**
  > Vứt mũ áo xuống giường cho cô dọn. Rồi lên giường ngủ. Không một lời cảm ơn.
- **T242.04 · NGƯỜI DẪN · [Ba bốn tháng xó bếp] · nghỉ 0,75 s**
  > Không một lời sai bảo. Chính sách khinh bỉ bằng im lặng ấy tàn nhẫn bằng vạn sự chửi rủa. Có khi một câu mắng còn dễ chịu hơn sự im lặng kéo dài ngày này sang ngày khác.
- **T242.01 · NGƯỜI DẪN · [Về thăm nhà] · nghỉ 0,75 s**
  > Một hôm về thăm nhà, cả nhà lãnh đạm hẳn với Huyền. Thầy cô lườm một cái, xo vai thất vọng. Mẹ cô cũng không thèm hỏi một lời.
- **T242.01.01 · NGƯỜI DẪN · [Về thăm nhà] · nghỉ 0,75 s**
  > Chị cô gọi xuống bếp, khẽ hỏi hai vợ chồng ăn ở ra sao. Huyền đáp bừa rằng mình chẳng hề làm gì cả. Nước mắt lập tức cải chính lời nói ấy.
- **T242.01.02 · NGƯỜI DẪN · [Về thăm nhà] · nghỉ 0,75 s**
  > Cô vội ra về như người đi trốn. Từ đấy, cô không bao giờ còn trông thấy mặt bố mẹ nữa.
- **T242.02 · NGƯỜI DẪN · [Tìm Tân] · nghỉ 0,75 s**
  > Thế nhưng giữa những tháng ngày tủi nhục ấy. Có một điều Huyền vẫn chưa thể dứt bỏ. Đó là Tân.
- **T242.02.01 · NGƯỜI DẪN · [Tìm Tân] · nghỉ 0,75 s**
  > Không hẳn vì cô còn yêu hắn như trước. Mà vì cô chưa chịu nổi ý nghĩ mình đã đánh đổi tất cả cho một người chẳng hề đoái hoài. Nếu Tân còn thương cô.
- **T242.02.02 · NGƯỜI DẪN · [Tìm Tân] · nghỉ 0,75 s**
  > Nỗi nhục này ít ra còn có một lý do. Nếu hắn cũng bỏ cô. Vậy những tháng ngày dưới xó bếp này là vì cái gì?
- **T242.02.03 · NGƯỜI DẪN · [Tìm Tân] · nghỉ 0,75 s**
  > Người ta khi mất hết thường bám vào hy vọng cuối cùng. Dù hy vọng ấy chính là thứ đã đẩy mình xuống vực.
- **T242.025 · NGƯỜI DẪN · [Một buổi chiều] · nghỉ 0,65 s**
  > Một buổi chiều, Huyền lẳng lặng tìm đến biệt thự Tân. Cô cần nghe chính miệng hắn nói. Hắn còn muốn ở bên cô hay không.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 6 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Biệt thự Tân buổi xế chiều, xe hơi trong nhà chứa xe, hoa hồng hàng rào, đèn điện khe cửa, Tân tựa cột cẩm thạch kéo violon | AMB: sân cuội, nhạc violon ẻo lả, phố xa | FOLEY: cổng sắt khẽ đẩy, giày trên sân cuội, thang gỗ lim kêu]

- **T242.03 · NGƯỜI DẪN · [Biệt thự Tân] · nghỉ 0,65 s**
  > Đứng trước biệt thự Tân, Huyền nghe tiếng đàn violon vọng ra. Cô khẽ đẩy cổng sắt. Bước qua sân cuội.
- **T242.03.01 · NGƯỜI DẪN · [Biệt thự Tân] · nghỉ 0,65 s**
  > Rồi rón rén lên cầu thang gỗ lim. Dưới ánh đèn chùm, Tân đang tựa bên cột cẩm thạch, thong thả kéo đàn. Nghe tiếng động, hắn chỉ hơi quay đầu.
- **T242.03.02 · NGƯỜI DẪN · [Biệt thự Tân] · nghỉ 0,65 s**
  > Rồi tiếp tục bản nhạc. Huyền đứng chờ. Mấy tháng qua, cuộc đời cô đã thay đổi đến mức chẳng còn nhận ra.
- **T242.03.03 · NGƯỜI DẪN · [Biệt thự Tân] · nghỉ 0,65 s**
  > Vậy mà Tân vẫn ung dung như thể chưa từng có chuyện gì xảy ra. Kéo xong bản nhạc, hắn mới đến gần, hôn nhẹ lên má cô. Hóa ra, chuyện vỡ lở giữa Huyền và Kim.
- **T242.03.04 · NGƯỜI DẪN · [Biệt thự Tân] · nghỉ 0,65 s**
  > Tân vẫn chưa hề hay biết.
- **T242.04 · HUYỀN · [Hỏi yêu] · nghỉ 0,55 s**
  > Tân ơi, chúng mình yêu nhau thế này có ích gì không? Để làm gì nhỉ? Chúng ta có phương kế gì làm cho lòng yêu trường cửu được không?
- **T242.05 · TÂN · [Được ngày nào] · nghỉ 0,65 s**
  > Yêu là để yêu. Được ngày nào hay ngày ấy. Lòng yêu không phải sự trường cửu. Thì ai làm thế nào cho nó trường cửu được.
- **T242.06 · HUYỀN · [Muốn mãi] · nghỉ 0,55 s**
  > Mình nghĩ thế, nhưng tôi nghĩ khác. Tôi muốn chúng ta phải được yêu nhau mãi mới được.
- **T242.07 · TÂN · [Thù ghét hôn sự] · nghỉ 0,75 s**
  > Ồ, té ra em vẫn chưa hiểu anh. Em muốn ly dị chồng à? Để lấy Tân à?
- **T242.07.01 · TÂN · [Thù ghét hôn sự] · nghỉ 0,75 s**
  > Không đời nào. Anh thù ghét hôn sự. Nếu ta lấy nhau, ái tình sẽ tiêu diệt.
- **T242.07.02 · TÂN · [Thù ghét hôn sự] · nghỉ 0,75 s**
  > Muốn lòng yêu trường cửu, chỉ cứ vụng trộm thế này thôi. Vì đâu Tân lại đi yêu một người đàn bà có chồng? Vì yêu như thế không lụy đến mình.
- **T242.07.03 · TÂN · [Thù ghét hôn sự] · nghỉ 0,75 s**
  > Người đàn bà trút cái cặn bã của ái tình vào đầu chồng. Dành riêng cho nhân tình những gì đáng gọi là tinh hoa.
- **T243 · NGƯỜI DẪN · [Văn minh là dã man] · nghỉ 0,65 s**
  > Huyền nghe mà lạnh người. Hóa ra điều cô tưởng là tình yêu có thể nương tựa. Với Tân lại là cuộc tình chỉ đẹp khi chẳng ai phải chịu trách nhiệm. Những lý lẽ ấy trước kia từng khiến cô say mê. Nhưng giờ đây, sau bao tháng ngày nhục nhã. Chúng chỉ khiến cô thêm bất bình. Một quan niệm như thế mà gọi là văn minh. Thì văn minh chẳng khác gì dã man.
- **T243.01 · HUYỀN · [Không yêu nữa] · nghỉ 0,55 s**
  > Nếu thế thì tôi không thể yêu anh được nữa.
- **T243.02 · TÂN · [Cổ hủ] · nghỉ 0,65 s**
  > Đàn bà giống nhau như đúc. Trước anh tưởng Huyền cũng khá. Bây giờ mới rõ em cũng cổ hủ như bọn tam tòng tứ đức. Trước khi yêu tôi, cô rõ tôi là hạng người nào rồi. Cô tự do yêu tôi. Chứ không phải chuyện vật nài, quyến rũ, ép uổng gì cả.
- **T243.03 · HUYỀN · [Vỡ lở] · nghỉ 0,65 s**
  > Nhưng ngộ việc này vỡ lở thì số phận em sẽ thế nào? Việc vỡ lở rồi, anh ạ. Em muốn anh cứu vớt em ra khỏi mọi hình phạt của chồng. Nhưng anh đã thế, thì em cũng đành từ đây.
- **T243.04 · TÂN · [Sao không chối] · nghỉ 0,65 s**
  > Vỡ lở thế nào? Sao nó vẫn tiếp anh tử tế? Huyền ngu quá đi mất. Sao lại không chối cãi? Biết đâu nó chỉ ghen bóng ghen gió?
- **T243.05 · HUYỀN · [Biết rõ cả] · nghỉ 0,55 s**
  > Khốn nỗi, chồng em biết rõ cả rồi. Chối cãi gì nữa. Hay là tại anh có cô nhân tình nào nữa?
- **T243.06 · TÂN · [Dăm bẩy cô] · nghỉ 0,65 s**
  > Lúc nào anh cũng có dăm bẩy cô nhân tình. Có lẽ ai rình mò em rồi thù em thật đấy. Vì đối với em, anh yêu em nhất. Còn những ả khác chỉ là những thứ đồ chơi tạm bợ.
- **T244 · HUYỀN · [Đồ chơi] · nghỉ 0,55 s**
  > Còn em, dễ em không là một thú đồ chơi?
- **T244.01 · TÂN · [Sắp sang Pháp] · nghỉ 0,75 s**
  > Lòng yêu em của anh đặc biệt, khác hẳn. Không thể dùng lời mà tả được. Vả lại anh có ở nhà lâu đâu. Độ một tháng nữa, anh xuống tàu đi Pháp rồi. Em cứ việc ở nhà thờ chồng. Nghĩ đến anh. Yêu anh trong tâm.
- **T244.02 · NGƯỜI DẪN · [Hai nhẫn] · nghỉ 0,75 s**
  > Tân thở dài, ôm đầu nghĩ ngợi. Hắn ngả mình trên ghế. Im lặng đến gần nửa giờ.
- **T244.02.01 · NGƯỜI DẪN · [Hai nhẫn] · nghỉ 0,75 s**
  > Rồi như vừa nghĩ ra một phương kế. Hắn đứng dậy, mở tủ bạc. Lấy ra một chiếc nhẫn kim cương cùng hai tờ giấy nhận thực mua hàng.
- **T244.02.02 · NGƯỜI DẪN · [Hai nhẫn] · nghỉ 0,75 s**
  > Giấy nhận thực, nói theo thời nay, là giấy chứng nhận món hàng thật. Kèm hóa đơn để sau này bán lại không bị ép giá. Chưa hết, hắn còn tháo chiếc nhẫn kim cương đang đeo ở ngón út.
- **T244.02.03 · NGƯỜI DẪN · [Hai nhẫn] · nghỉ 0,75 s**
  > Hai chiếc nhẫn sáng lấp lánh trong lòng bàn tay. Tân cầm tay Huyền, dịu giọng nói.
- **T244.03 · TÂN · [Phòng thân] · nghỉ 0,75 s**
  > Đây là phương kế cuối cùng. Em cầm lấy hai nhẫn này mà phòng thân. Nếu bị ly dị, hoặc vẫn ở với nó, hoặc về ở với bố mẹ, hoặc lấy người khác, hoặc tìm sinh kế độc lập. Hai nhẫn này cũng hữu ích cả. Anh chỉ yêu cầu một điều. Hình ảnh của anh mãi mãi tồn tại trong tâm hồn em.
- **T245 · NGƯỜI DẪN · [Như gái giang hồ] · nghỉ 0,75 s**
  > Hai nhẫn kim cương nằm trong lòng bàn tay Huyền. Chúng có thể giúp cô sống qua những ngày khốn khó. Nhưng cô không đến đây để xin tiền.
- **T245.01 · NGƯỜI DẪN · [Như gái giang hồ] · nghỉ 0,75 s**
  > Cô đến vì tưởng mình vẫn còn một người yêu. Và giờ đây, người ấy lại muốn dùng hai chiếc nhẫn để khép lại tất cả. Cử chỉ ấy khiến cô ngượng cả mặt.
- **T245.02 · NGƯỜI DẪN · [Như gái giang hồ] · nghỉ 0,75 s**
  > Tân coi cô như gái giang hồ. Tờ giấy bạc của khách làng chơi đưa cho gái mãi dâm. Hay hai nhẫn kim cương để vào tay cô.
- **T245.03 · NGƯỜI DẪN · [Như gái giang hồ] · nghỉ 0,75 s**
  > Giá trị khác nhau. Ý nghĩa chỉ là một.
- **T245.01 · NGƯỜI DẪN · [Ném nhẫn] · nghỉ 0,85 s**
  > Huyền đứng phắt dậy. Cô xé nát hai tờ giấy nhận thực, ném về phía Tân. Rồi ném trả cả hai chiếc nhẫn kim cương. Tân gọi với theo hai ba lần. Nhưng Huyền không quay lại. Cô đã đánh mất quá nhiều vì người đàn ông ấy. Và lần này, cô không muốn đánh mất thêm lòng tự trọng của mình. Từ hôm ấy, Huyền không bao giờ gặp mặt Tân nữa.

[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH 5 s · KHÔNG VOICE · AMB/FOLEY/SFX chạy suốt beat: Phòng xó bếp đèn dầu, Huyền mở tờ nhật trình thấy ảnh Tân thi sắc đẹp Sài Gòn, xé nát tờ báo | AMB: room tone xó bếp đêm, phố xa | FOLEY: giấy báo mở, giấy xé nát, đèn dầu kêu khẽ]

- **T246 · NGƯỜI DẪN · [Tờ báo Sài Gòn] · nghỉ 0,75 s**
  > Tân sắp sang Pháp. Hắn đã nói thế. Huyền cũng tưởng thế.
- **T246.01 · NGƯỜI DẪN · [Tờ báo Sài Gòn] · nghỉ 0,75 s**
  > Nào ngờ, ít lâu sau, trên một tờ nhật trình. Cô lại thấy cái mặt người tình cũ. Không phải ở bến tàu.
- **T246.02 · NGƯỜI DẪN · [Tờ báo Sài Gòn] · nghỉ 0,75 s**
  > Cũng chẳng phải nơi đất khách quê người. Mà ở một cuộc thi sắc đẹp tận Sài Gòn. Giữa hàng ghế đầu, lẫn với ban giám khảo.
- **T246.03 · NGƯỜI DẪN · [Tờ báo Sài Gòn] · nghỉ 0,75 s**
  > Tân ngồi đó, đường hoàng, lịch thiệp. Trước mặt hắn là những người đẹp đang khoe sắc. Hay thật.
- **T246.04 · NGƯỜI DẪN · [Tờ báo Sài Gòn] · nghỉ 0,75 s**
  > Người đàn ông từng giảng giải rằng hôn nhân sẽ giết chết ái tình. Từng khuyên Huyền cứ ở nhà thờ chồng. Còn mình thì ung dung đi thưởng thức sắc đẹp thiên hạ.
- **T246.05 · NGƯỜI DẪN · [Tờ báo Sài Gòn] · nghỉ 0,75 s**
  > Hóa ra ái tình của Tân không chết. Nó chỉ đổi chỗ mà thôi. Huyền nhìn tấm ảnh.
- **T246.06 · NGƯỜI DẪN · [Tờ báo Sài Gòn] · nghỉ 0,75 s**
  > Càng nhìn càng thấy cay đắng. Rồi cô xé nát tờ báo. Nhưng điều khiến cô tức giận nhất.
- **T246.07 · NGƯỜI DẪN · [Tờ báo Sài Gòn] · nghỉ 0,75 s**
  > Có lẽ không phải vì Tân đang ngồi giữa những người đẹp. Mà vì sau tất cả những gì đã xảy ra. Hắn vẫn có thể sống vui vẻ như chưa từng làm tổn thương ai.
- **T247 · NGƯỜI DẪN · [Hỏi tin] · nghỉ 0,65 s**
  > Xé báo thì xé. Nhưng chuyện đâu đã xong. Hôm sau, Huyền lấy danh nghĩa chồng đi dò hỏi tin tức Tân.
- **T247.01 · NGƯỜI DẪN · [Hỏi tin] · nghỉ 0,65 s**
  > Và cô biết được một điều. Hắn chưa đi Pháp. Không những chưa đi.
- **T247.02 · NGƯỜI DẪN · [Hỏi tin] · nghỉ 0,65 s**
  > Mà còn ở Sài Gòn ít nhất ba tháng nữa. Chờ một người bạn thu xếp công việc để cùng lên đường. Huyền hỏi kỹ địa chỉ.
- **T247.03 · NGƯỜI DẪN · [Hỏi tin] · nghỉ 0,65 s**
  > Người ta nói đến đâu, cô nhớ đến đấy. Rồi cô cáo lui. Không khóc.
- **T247.04 · NGƯỜI DẪN · [Hỏi tin] · nghỉ 0,65 s**
  > Không than. Cũng chẳng nói thêm lời nào. Nhưng từ lúc bước ra khỏi cửa.
- **T247.05 · NGƯỜI DẪN · [Hỏi tin] · nghỉ 0,65 s**
  > Trong đầu cô đã có một quyết định.
- **T247.01 · NGƯỜI DẪN · [Thư để lại] · nghỉ 0,75 s**
  > Đi Sài Gòn. Phải. Huyền quyết định đi tìm Tân.
- **T247.01.01 · NGƯỜI DẪN · [Thư để lại] · nghỉ 0,75 s**
  > Người đàn ông ấy từng bảo cô cứ ở nhà mà nhớ hắn. Yêu hắn trong tâm tưởng. Nhưng Huyền không chịu ngồi yên nữa.
- **T247.01.02 · NGƯỜI DẪN · [Thư để lại] · nghỉ 0,75 s**
  > Cô để lại cho Kim một lá thư. Không kể lể dài dòng. Chỉ xin vắng nhà ít lâu.
- **T247.01.03 · NGƯỜI DẪN · [Thư để lại] · nghỉ 0,75 s**
  > Đi đâu, làm gì, sớm muộn rồi ông cũng biết. Và nếu cô không trở về. Thì cứ coi như cô đã chết.
- **T247.01.04 · NGƯỜI DẪN · [Thư để lại] · nghỉ 0,75 s**
  > Một câu viết ra nhẹ tênh. Nhưng đủ để hiểu Huyền đã chẳng còn thiết giữ lấy cuộc sống cũ. Lần này, cô không xin Tân đưa đi.
- **T247.01.05 · NGƯỜI DẪN · [Thư để lại] · nghỉ 0,75 s**
  > Cô tự đi tìm hắn.
- **T247.02 · NGƯỜI DẪN · [Tàu vào Nam] · nghỉ 1,40 s**
  > Nói đi là đi. Huyền đem bán đồ nữ trang, đổi lấy tiền lộ phí. Buổi trưa hôm sau, cô đã có mặt trên chuyến xe lửa tốc hành vào Nam Kỳ.
- **T247.02.01 · NGƯỜI DẪN · [Tàu vào Nam] · nghỉ 1,40 s**
  > Không còn áo gấm lộng lẫy. Không còn những cuộc vui sang trọng. Cũng chẳng còn chiếc ô tô của Tân đợi sẵn ở đầu phố.
- **T247.02.02 · NGƯỜI DẪN · [Tàu vào Nam] · nghỉ 1,40 s**
  > Chỉ có một người đàn bà co ro trong chiếc áo măng tô. Ngồi nép ở góc tối toa tàu hạng tư. Bên cạnh là chiếc va ly nhỏ.
- **T247.02.03 · NGƯỜI DẪN · [Tàu vào Nam] · nghỉ 1,40 s**
  > Trong va ly là áo trắng, giày cao gót đầu tiên mòn gót, khăn tay rỗng và cuốn nhật ký. Sân ga đông nghịt người. Kẻ ôm vai, người bịn rịn.
- **T247.02.04 · NGƯỜI DẪN · [Tàu vào Nam] · nghỉ 1,40 s**
  > Tiếng gọi nhau, tiếng dặn dò, tiếng cười nói chen lẫn tiếng còi tàu. Còn Huyền? Không ai tiễn.
- **T247.02.05 · NGƯỜI DẪN · [Tàu vào Nam] · nghỉ 1,40 s**
  > Mà cô cũng chẳng muốn ai trông thấy mình. Cô chỉ mong đoàn tàu mau chuyển bánh. Bởi Hà Nội lúc này chẳng còn gì khiến cô muốn ngoảnh đầu nhìn lại.
- **T247.02.06 · NGƯỜI DẪN · [Tàu vào Nam] · nghỉ 1,40 s**
  > Tiếng còi vang lên. Bánh sắt bắt đầu lăn. Và giữa những hành khách đang vẫy tay chào người thân.
- **T247.02.07 · NGƯỜI DẪN · [Tàu vào Nam] · nghỉ 1,40 s**
  > Huyền vẫn ngồi im, giấu mặt trong cổ áo. Tân từng bảo cô cứ yêu hắn trong tâm tưởng. Nhưng người đàn bà ấy đã mua vé tàu thật.
- **T247.02.08 · NGƯỜI DẪN · [Tàu vào Nam] · nghỉ 1,40 s**
  > Đi một quãng đường thật. Để tìm đến một người đàn ông chỉ muốn giữ tình yêu trong lời nói.

[HÌNH/ÂM — KHÔNG ĐỌC: Tàu tốc hành đi Nam rời ga, Huyền ôm va ly nhỏ cạnh cửa sổ toa hạng tư, Hà Nội lùi sau | AMB: tàu chạy, bánh sắt tăng tốc, gió qua cửa sổ toa | FOLEY: còi tàu xa, va ly chạm thành ghế, giấy vé gấp lại | J/L-CUT: tiếng tàu kéo sang phố Sài Gòn mưa rào cảnh 14]

- **T247.03 · NGƯỜI DẪN · [Con tàu rời Hà Nội] · nghỉ 0,85 s**
  > Con tàu rời Hà Nội. Những mái nhà quen thuộc lùi dần. Rồi phố xá cũng khuất hẳn sau những cánh đồng.
- **T247.03.01 · NGƯỜI DẪN · [Con tàu rời Hà Nội] · nghỉ 0,85 s**
  > Huyền ngồi nép bên cửa sổ toa hạng tư. Chiếc va ly nhỏ đặt dưới chân. Mới ít lâu trước, cô còn là bà tham tá Kim.
- **T247.03.02 · NGƯỜI DẪN · [Con tàu rời Hà Nội] · nghỉ 0,85 s**
  > Được chồng đưa đi dự tiệc. Có ô tô sang trọng đón đưa. Giờ đây, chẳng ai biết người đàn bà ngồi lặng lẽ trong góc toa kia là ai.
- **T247.03.03 · NGƯỜI DẪN · [Con tàu rời Hà Nội] · nghỉ 0,85 s**
  > Mà có lẽ, Huyền cũng chẳng muốn ai nhận ra mình.
- **T247.04 · NGƯỜI DẪN · [Qua những miền đất lạ] · nghỉ 0,85 s**
  > Con tàu cứ thế đi về phương Nam. Qua những cánh đồng trải dài. Những dãy núi xanh mờ.
- **T247.04.01 · NGƯỜI DẪN · [Qua những miền đất lạ] · nghỉ 0,85 s**
  > Những nhà ga xa lạ mà Huyền chưa từng đặt chân đến. Ban ngày, nắng hắt qua cửa sổ. Đêm xuống, bóng tối phủ kín những miền đất lạ.
- **T247.04.02 · NGƯỜI DẪN · [Qua những miền đất lạ] · nghỉ 0,85 s**
  > Người trên tàu có kẻ đi làm ăn. Người về thăm nhà. Người tìm một cuộc sống mới.
- **T247.04.03 · NGƯỜI DẪN · [Qua những miền đất lạ] · nghỉ 0,85 s**
  > Còn Huyền, cô đi tìm một người đàn ông. Một người từng nói yêu cô hơn tất cả. Nhưng cũng chính người ấy đã khiến cô hiểu rằng tình yêu đôi khi chẳng đi cùng trách nhiệm.
- **T247.04.04 · NGƯỜI DẪN · [Qua những miền đất lạ] · nghỉ 0,85 s**
  > Biết thế, cô vẫn đi. Bởi có những chuyện, dù đã nghe câu trả lời. Người ta vẫn muốn tận mắt nhìn thấy sự thật.
- **T247.05 · NGƯỜI DẪN · [Sài Gòn trước mắt] · nghỉ 0,85 s**
  > Rồi Sài Gòn hiện ra. Một thành phố xa lạ, đông đúc và náo nhiệt. Người xe qua lại, cửa hiệu san sát.
- **T247.05.01 · NGƯỜI DẪN · [Sài Gòn trước mắt] · nghỉ 0,85 s**
  > Tiếng rao hàng chen lẫn những âm thanh mà Huyền chưa quen. Giữa dòng người ấy, cô đứng với chiếc va ly nhỏ trong tay. Ở Hà Nội, ít ra Huyền còn biết mình phải tìm ai, hỏi ai.
- **T247.05.02 · NGƯỜI DẪN · [Sài Gòn trước mắt] · nghỉ 0,85 s**
  > Còn tại Sài Gòn, cô chỉ có những tin tức đã dò hỏi được về Tân. Thành phố rộng lớn trước mặt. Nhưng tìm được một người trong thành phố ấy.
- **T247.05.03 · NGƯỜI DẪN · [Sài Gòn trước mắt] · nghỉ 0,85 s**
  > Hóa ra không đơn giản như mua một tấm vé tàu.

---


[HÌNH/ÂM — KHÔNG ĐỌC · KHÔNG VOICE · PRODUCTION TAKE CẢNH 13 (2026-12-29): bảng take 77 hình trong `06_COMIC_PAGE_DIRECTION.md`, ảnh `images/sc13-20261229/`, QA log `images/sc13-20261229/IMAGE_QA_LOG-SC13.md`, chờ owner duyệt.]

## Cảnh 14 — Đáy bể mò kim

[HÌNH/ÂM — KHÔNG ĐỌC: Montage đuổi theo Tân: Sài Gòn, Angkor, Nam Vang, quay về Sài Gòn; va ly nhỏ, túi tiền nhẹ dần; mưa Sài Gòn, phố đèn vàng | AMB: phố Sài Gòn, mưa rào, khách sạn đông khách, tàu điện | FOLEY: bánh va ly trên vỉa hè ướt, đồng xu đếm ít dần, cửa khách sạn đóng]

- **T248 · NGƯỜI DẪN · [Đáy bể mò kim] · nghỉ 0,85 s**
  > Đến Sài Gòn, Huyền tìm ngay địa chỉ của Tân. Cứ tưởng phen này sẽ gặp được người tình. Ai dè, hắn đã đi Đế Thiên Đế Thích du ngoạn, mấy tuần nữa mới về.
- **T248.001 · NGƯỜI DẪN · [Đáy bể mò kim] · nghỉ 0,85 s**
  > Người có tiền thì đi chơi. Người hết tiền lại phải chạy theo người đi chơi. Đời đôi khi trớ trêu đến thế.
- **T248.002 · NGƯỜI DẪN · [Đáy bể mò kim] · nghỉ 0,85 s**
  > Đáng lẽ Huyền cứ ở Sài Gòn mà đợi. Nhưng lòng đang nóng như lửa đốt, bảo ngồi yên sao được. Thế là cô đi Angkor.
- **T248.003 · NGƯỜI DẪN · [Đáy bể mò kim] · nghỉ 0,85 s**
  > Đến nơi, người ta bảo Tân vừa về Nam Vang. Cô lại đi Nam Vang. Đến khách sạn, người ta bảo hắn đã quay về Sài Gòn.
- **T248.004 · NGƯỜI DẪN · [Đáy bể mò kim] · nghỉ 0,85 s**
  > Huyền lại tất tả trở về. Tân đi du lịch một vòng cho vui. Huyền chạy theo một vòng, gần sạch túi.
- **T248.005 · NGƯỜI DẪN · [Đáy bể mò kim] · nghỉ 0,85 s**
  > Đếm đi đếm lại, tiền còn đủ đúng hai bữa ăn…
- **T248.01 · NGƯỜI DẪN · [Vọng Các] · nghỉ 0,85 s**
  > Về tới Sài Gòn, Huyền lại dò được chỗ trọ của Tân. Tưởng trời thương, phen này cho gặp. Nhưng không.
- **T248.01a · NGƯỜI DẪN · [Vọng Các] · nghỉ 0,85 s**
  > Hắn đã cùng bạn sang Vọng Các du sơn ngoạn thủy. Đến đây thì Huyền bắt đầu nghĩ quẩn. Hay Tân biết mình đang tìm, nên cố tình tránh mặt?
- **T248.01b · NGƯỜI DẪN · [Vọng Các] · nghỉ 0,85 s**
  > Nghĩ thế thì đau. Mà không nghĩ thế, cũng chẳng biết giải thích ra sao. Cô muốn đuổi theo đến tận Vọng Các.
- **T248.01c · NGƯỜI DẪN · [Vọng Các] · nghỉ 0,85 s**
  > Nhưng hỏi ra mới biết, muốn sang kinh đô nước Xiêm phải ký quỹ hai trăm bạc. Hai trăm bạc. Trong túi Huyền, tiền ăn hai bữa còn phải tính.
- **T248.01d · NGƯỜI DẪN · [Vọng Các] · nghỉ 0,85 s**
  > Người ta có thể yêu nhau không cần tính toán. Nhưng muốn đi tìm người yêu, vé tàu xe và tiền ký quỹ thì chẳng ai cho chịu. Đến đây, Huyền mới chịu dừng chân.
- **T248.01e · NGƯỜI DẪN · [Vọng Các] · nghỉ 0,85 s**
  > Không phải vì hết yêu. Cũng chưa chắc vì hết giận. Mà vì hết tiền.
- **T248.02 · NGƯỜI DẪN · [Hai bữa nữa] · nghỉ 0,85 s**
  > Hai bữa ăn. Nghe thì còn được hai bữa. Nhưng ăn hết rồi sao?
- **T248.02a · NGƯỜI DẪN · [Hai bữa nữa] · nghỉ 0,85 s**
  > Trước kia, Huyền có thể ngồi hàng giờ nghĩ xem Tân yêu mình thật hay giả. Kim có đáng trách hay không. Văn minh rốt cuộc là cái gì.
- **T248.02b · NGƯỜI DẪN · [Hai bữa nữa] · nghỉ 0,85 s**
  > Giờ thì khỏi cần bàn chuyện cao xa. Trưa nay ăn gì? Tối nay ngủ đâu?
- **T248.02c · NGƯỜI DẪN · [Hai bữa nữa] · nghỉ 0,85 s**
  > Mai lấy tiền nào trả khách sạn? Bụng đói có cái tài rất lạ. Nó khiến những chuyện từng tưởng lớn bằng trời bỗng bé lại.
- **T248.02d · NGƯỜI DẪN · [Hai bữa nữa] · nghỉ 0,85 s**
  > Ông chủ khách sạn bắt đầu nhìn cô khác trước. Bọn bồi cũng xì xào. Một người đàn bà trẻ, ở trọ một mình, ngày ngày đi tìm đàn ông, lại sắp hết tiền.
- **T248.02e · NGƯỜI DẪN · [Hai bữa nữa] · nghỉ 0,85 s**
  > Thiên hạ chỉ cần chừng ấy là đủ dựng nên cả một câu chuyện. Huyền nghe, nhưng biết cãi vào đâu? Cô đã đi hàng nghìn cây số để tìm một người đàn ông.
- **T248.02f · NGƯỜI DẪN · [Hai bữa nữa] · nghỉ 0,85 s**
  > Giờ đến một chỗ ngủ qua đêm, cô cũng không biết giữ bằng cách nào.
- **T249 · NGƯỜI DẪN · [Chủ khách sạn] · nghỉ 0,75 s**
  > Và đúng lúc ấy, ông chủ khách sạn bỗng trở nên tử tế lạ thường. Lão nói giọng Nam Bộ ngọt như mía lùi. Hết tiền thì có sao.
- **T249.01 · NGƯỜI DẪN · [Chủ khách sạn] · nghỉ 0,75 s**
  > Đàn bà trẻ đẹp như cô, lo gì chuyện cơm áo. Chỉ cần chịu khó trò chuyện riêng một đêm với một vị khách quý trong khách sạn. Mọi chuyện sẽ được thu xếp.
- **T249.02 · NGƯỜI DẪN · [Chủ khách sạn] · nghỉ 0,75 s**
  > Nghe lão nói, cứ tưởng việc nhẹ nhàng lắm. Nhưng Huyền đâu phải không hiểu. Cái lão gọi là trò chuyện.
- **T249.03 · NGƯỜI DẪN · [Chủ khách sạn] · nghỉ 0,75 s**
  > Chẳng phải thứ chuyện người ta ngồi uống trà rồi ai về phòng nấy. Huyền từng được Tân tặng hai chiếc nhẫn kim cương. Cô còn đủ tự ái để ném trả.
- **T249.04 · NGƯỜI DẪN · [Chủ khách sạn] · nghỉ 0,75 s**
  > Giờ một lão chủ khách sạn chỉ cần nhắc đến tiền ăn, tiền phòng. Đã khiến cô không biết phải trả lời thế nào. Lão chẳng cần giỏi thuyết phục.
- **T249.05 · NGƯỜI DẪN · [Chủ khách sạn] · nghỉ 0,75 s**
  > Cái túi rỗng của Huyền đã nói hộ lão quá nhiều rồi.
- **T250 · NGƯỜI DẪN · [Đêm đầu tiên] · nghỉ 0,85 s**
  > Huyền có muốn không? Nếu muốn, cô đã chẳng phải ngồi nghĩ ngợi đến thế. Nhưng không muốn thì lấy gì mà sống?
- **T250.01 · NGƯỜI DẪN · [Đêm đầu tiên] · nghỉ 0,85 s**
  > Cuối cùng, cô đành nhận lời ông chủ khách sạn. Đêm ấy, Huyền tiếp một người khách làng chơi từ Bạc Liêu đến. Chuyện xảy ra thế nào, có lẽ chẳng cần kể thêm.
- **T250.02 · NGƯỜI DẪN · [Đêm đầu tiên] · nghỉ 0,85 s**
  > Chỉ biết sau đó, dưới gối Huyền có một tập giấy bạc. Tiền thật. Đủ để trả phòng, mua cơm, sống thêm ít ngày.
- **T250.03 · NGƯỜI DẪN · [Đêm đầu tiên] · nghỉ 0,85 s**
  > Cô nhìn tập tiền ấy, rồi khóc nức nở. Khóc như một đứa trẻ vừa làm vỡ món đồ quý nhất trong nhà. Biết có khóc đến mấy cũng chẳng thể làm nó lành lại.
- **T250.04 · NGƯỜI DẪN · [Đêm đầu tiên] · nghỉ 0,85 s**
  > Ngày trước, hai chiếc nhẫn kim cương của Tân, cô ném trả không tiếc. Bây giờ, một tập giấy bạc dưới gối, cô lại chẳng dám ném đi. Không phải vì cô đã hết lòng tự trọng.
- **T250.05 · NGƯỜI DẪN · [Đêm đầu tiên] · nghỉ 0,85 s**
  > Mà vì ngày mai, cô vẫn phải ăn.
- **T251 · NGƯỜI DẪN · [Một tháng Nam kỳ] · nghỉ 0,85 s**
  > Tưởng có tiền rồi thì mọi chuyện sẽ dễ thở. Nhưng đời đâu có cho người ta yên nhanh thế. Có tiền ăn hôm nay, lại phải lo ngày mai.
- **T251.01 · NGƯỜI DẪN · [Một tháng Nam kỳ] · nghỉ 0,85 s**
  > Dư được chút ít, Huyền bắt đầu tính tiền tàu về Bắc. Tính xong lại tiếc. Đã lặn lội đến tận đây, chẳng lẽ chưa gặp Tân đã quay về?
- **T251.02 · NGƯỜI DẪN · [Một tháng Nam kỳ] · nghỉ 0,85 s**
  > Thôi thì ở lại thêm ít bữa. Nhưng thêm ít bữa là thêm tiền phòng, tiền ăn. Đến khi Huyền chán ngán, quyết bụng trở về Hà Nội.
- **T251.03 · NGƯỜI DẪN · [Một tháng Nam kỳ] · nghỉ 0,85 s**
  > Thì tiền dành dụm cũng đã tiêu gần hết. Muốn về thì thiếu tiền. Kiếm được tiền lại muốn ở.
- **T251.04 · NGƯỜI DẪN · [Một tháng Nam kỳ] · nghỉ 0,85 s**
  > Ở thêm thì lại hết tiền. Cứ thế, cô tự mắc vào một cái vòng luẩn quẩn. Thoắt một cái, Huyền đã ở Nam Kỳ tròn một tháng.
- **T251.05 · NGƯỜI DẪN · [Một tháng Nam kỳ] · nghỉ 0,85 s**
  > Một tháng trước, cô đến đây để tìm Tân. Một tháng sau, việc khó nhất lại là tìm đường về cho chính mình.
- **T252 · NGƯỜI DẪN · [Lần thứ ba] · nghỉ 0,85 s**
  > Đêm đầu tiên, Huyền đã tự thề, chỉ một lần này thôi. Đời người ai chẳng có lúc sa cơ. Qua được cơn khốn khó này, cô sẽ không bao giờ phải làm thế nữa.
- **T252.01 · NGƯỜI DẪN · [Lần thứ ba] · nghỉ 0,85 s**
  > Nhưng tiền lại hết. Mà ông chủ khách sạn thì vẫn ở đấy. Khách làng chơi vẫn có.
- **T252.02 · NGƯỜI DẪN · [Lần thứ ba] · nghỉ 0,85 s**
  > Chỉ có đường thoát là chưa thấy đâu. Thế là có lần thứ hai. Lần này, Huyền lại tự dặn mình, lần cuối.
- **T252.03 · NGƯỜI DẪN · [Lần thứ ba] · nghỉ 0,85 s**
  > Nhưng rồi đến lần thứ ba. Cái câu lần cuối ấy, chính cô cũng không còn tin nổi nữa. Đời đáng sợ ở chỗ đó.
- **T252.04 · NGƯỜI DẪN · [Lần thứ ba] · nghỉ 0,85 s**
  > Có những việc lần đầu làm, người ta xấu hổ đến không dám nhìn lại mình. Lần thứ hai, còn biết tự trách. Nhưng đến lần thứ ba, điều từng khiến người ta đau đớn lại bắt đầu trở nên quen thuộc.
- **T252.05 · NGƯỜI DẪN · [Lần thứ ba] · nghỉ 0,85 s**
  > Người ta vẫn nói, có công mài sắt, có ngày nên kim. Chỉ tiếc, Huyền đang bị cuộc đời mài theo một cách mà cô chưa từng mong muốn.


- **T252.06 · NGƯỜI DẪN · [Hook đảo góc nhìn] · nghỉ 0,85 s**
  > Lần đầu, Huyền khóc. Lần thứ hai, cô còn tự hứa đây sẽ là lần cuối. Đến lần thứ ba, cô chẳng buồn hứa nữa.
- **T252.07 · NGƯỜI DẪN · [Hook đảo góc nhìn] · nghỉ 0,85 s**
  > Tân vẫn biệt tăm. Tiền bạc kiếm được rồi lại hết. Một tháng ở Nam Kỳ đã trôi qua.
- **T252.08 · NGƯỜI DẪN · [Hook đảo góc nhìn] · nghỉ 0,85 s**
  > Huyền từng nghĩ mình vào đây để đuổi theo một người đàn ông. Nhưng đến lúc này, có lẽ chính cô cũng không ngờ. Người đàn ông ấy đã không còn là điều đáng sợ nhất.
- **T252.09 · NGƯỜI DẪN · [Hook đảo góc nhìn] · nghỉ 1,60 s**
  > Đáng sợ hơn là nếu ngày mai Tân bất ngờ xuất hiện trước mặt. Liệu Huyền còn muốn đi theo hắn nữa không?

---


[HÌNH/ÂM — KHÔNG ĐỌC · KHÔNG VOICE · PRODUCTION TAKE CẢNH 14 (2026-12-29): bảng take 40 hình trong `06_COMIC_PAGE_DIRECTION.md`, ảnh `images/sc14-20261229/`, QA log `images/sc14-20261229/IMAGE_QA_LOG-SC14.md`, chờ owner duyệt.]

## Cảnh 15 — Về Bắc

[HÌNH/ÂM — KHÔNG ĐỌC: Tàu về Bắc, Hà Nội hiện ra, Huyền mang va ly nhỏ trở về phố cũ. Hình ảnh chỉ minh họa lời kể | AMB: tiếng tàu, phố Hà Nội, xe kéo | FOLEY: bánh sắt trên ray, bước chân, va ly đặt xuống]

- **T260 · NGƯỜI DẪN · [Tân đi Pháp] · nghỉ 0,85 s**
  > Cuối cùng, Huyền cũng có tin chắc chắn về Tân. Hắn đã rời Vọng Các, xuống tàu sang Pháp. Văn minh lắm.
- **T260.02 · NGƯỜI DẪN · [Chuyến tàu trở về] · nghỉ 0,85 s**
  > Vậy là hết. Không còn địa chỉ nào để hỏi, không còn khách sạn nào để tìm. Cũng chẳng còn chuyến xe nào đáng để đuổi theo.
- **T260.03 · NGƯỜI DẪN · [Chuyến tàu trở về] · nghỉ 0,85 s**
  > Huyền lên tàu trở về Bắc. Tiếng bánh sắt nghiến đều trên đường ray. Ngoài cửa sổ, những cánh đồng nối nhau chạy lùi về phía sau.
- **T260.04 · NGƯỜI DẪN · [Chuyến tàu trở về] · nghỉ 0,85 s**
  > Hết những mái nhà thấp lại đến những nhà ga xa lạ. Đêm xuống, ánh đèn trong toa hắt lên gương mặt mệt mỏi của Huyền. Cô ngồi nép một góc, chiếc va ly nhỏ đặt bên chân.
- **T260.05 · NGƯỜI DẪN · [Chuyến tàu trở về] · nghỉ 0,85 s**
  > Thỉnh thoảng, tiếng còi tàu rít lên giữa khoảng đồng vắng khiến cô giật mình ngước nhìn. Ngày vào Nam, cô còn mang theo hy vọng gặp lại Tân. Ngày trở về, hy vọng ấy đã tắt.
- **T260.06 · NGƯỜI DẪN · [Chuyến tàu trở về] · nghỉ 0,85 s**
  > Nhưng Huyền chưa muốn buông xuôi. Cô vẫn muốn làm lại cuộc đời.
- **T260.07 · NGƯỜI DẪN · [Hà Nội ngày trở lại] · nghỉ 0,85 s**
  > Rồi Hà Nội hiện ra. Tiếng tàu chậm dần, tiếng người gọi nhau trên sân ga mỗi lúc một rõ. Những chiếc xe kéo đứng đợi ngoài đường.
- **T260.08 · NGƯỜI DẪN · [Hà Nội ngày trở lại] · nghỉ 0,85 s**
  > Phố xá vẫn đông đúc, tiếng giày, tiếng bánh xe, tiếng rao hàng chen nhau giữa buổi chiều. Huyền bước xuống tàu, mang theo chiếc va ly nhỏ. Thành phố vẫn quen thuộc đến từng con phố, từng mái nhà.
- **T260.09 · NGƯỜI DẪN · [Hà Nội ngày trở lại] · nghỉ 0,85 s**
  > Nhưng cô lại thấy mình như một người xa lạ. Ngày trước, Huyền đi giữa Hà Nội với danh phận bà tham tá Kim. Được chồng đưa đi dự tiệc, được người ta chào hỏi, có một mái nhà để trở về.
- **T260.10 · NGƯỜI DẪN · [Hà Nội ngày trở lại] · nghỉ 0,85 s**
  > Giờ đây, cô vẫn đứng trên những con phố ấy, nhưng chẳng biết nên đi về đâu. Bởi ở Hà Nội, Huyền còn hai nơi có thể tìm đến. Một là nhà chồng.
- **T260.11 · NGƯỜI DẪN · [Hà Nội ngày trở lại] · nghỉ 0,85 s**
  > Hai là nhà cha mẹ đẻ.
- **T260.12 · NGƯỜI DẪN · [Nhà chồng] · nghỉ 0,85 s**
  > Nghĩ đến nhà chồng, Huyền nhớ ngay căn phòng lầu ngày trước, những bộ áo đẹp. Những bữa tiệc mà Kim từng đưa cô đi dự. Nhưng rồi ký ức ấy lại nhường chỗ cho xó bếp, chiếc giường riêng.
- **T260.13 · NGƯỜI DẪN · [Nhà chồng] · nghỉ 0,85 s**
  > Những bữa cơm ăn cùng người hầu và những đêm phải chờ đến bốn giờ sáng để mở cửa cho chồng. Cô nhớ cả sự im lặng của Kim. Ông đi qua cô như đi qua một món đồ trong nhà.
- **T260.14 · NGƯỜI DẪN · [Nhà chồng] · nghỉ 0,85 s**
  > Chẳng mắng, chẳng hỏi, cũng chẳng buồn nhìn. Trở về đó ư? Huyền không biết Kim sẽ đối xử với mình thế nào.
- **T260.15 · NGƯỜI DẪN · [Nhà chồng] · nghỉ 0,85 s**
  > Nhưng chỉ nghĩ đến chuyện phải bước vào căn nhà ấy, cô đã thấy lòng chùn xuống.
- **T260.16 · NGƯỜI DẪN · [Nhà cha mẹ] · nghỉ 0,85 s**
  > Còn nhà cha mẹ? Huyền nhớ lần cuối mình về thăm. Cha chỉ lườm một cái rồi quay đi.
- **T260.17 · NGƯỜI DẪN · [Nhà cha mẹ] · nghỉ 0,85 s**
  > Mẹ không hỏi lấy một lời. Người chị gọi cô xuống bếp, khẽ hỏi hai vợ chồng ăn ở ra sao. Huyền đã cố nói rằng chẳng có chuyện gì.
- **T260.18 · NGƯỜI DẪN · [Nhà cha mẹ] · nghỉ 0,85 s**
  > Nhưng nước mắt lại rơi xuống trước khi cô kịp giấu. Lần ấy, cô đã vội vã ra về như người đi trốn. Giờ nếu trở lại, cô sẽ nói gì?
- **T260.19 · NGƯỜI DẪN · [Nhà cha mẹ] · nghỉ 0,85 s**
  > Rằng mình đã bỏ nhà vào Nam tìm Tân? Rằng đã đi khắp nơi mà không gặp được hắn? Hay kể cả những chuyện ở khách sạn Sài Gòn?
- **T260.21 · NGƯỜI DẪN · [Quãng đường khó nhất] · nghỉ 0,85 s**
  > Huyền đứng giữa Hà Nội, lòng ngổn ngang. Ngoài phố, người xe vẫn qua lại. Ai có việc nấy, chẳng ai biết người đàn bà mang chiếc va ly nhỏ kia đang phải lựa chọn điều gì.
- **T260.22 · NGƯỜI DẪN · [Quãng đường khó nhất] · nghỉ 0,85 s**
  > Nghĩ cũng lạ. Cô từng dám một mình đi từ Hà Nội vào Sài Gòn, rồi sang Angkor, Nam Vang, lại quay về. Dám đuổi theo một người đàn ông qua bao miền đất lạ.
- **T260.23 · NGƯỜI DẪN · [Quãng đường khó nhất] · nghỉ 0,85 s**
  > Vậy mà quãng đường từ ngoài phố bước vào nhà mình, cô lại không đủ gan đi hết. Không ai biết nếu Huyền tìm về, Kim hay cha mẹ sẽ đối xử với cô ra sao. Bởi cô đã không thử.
- **T260.24 · NGƯỜI DẪN · [Quãng đường khó nhất] · nghỉ 0,85 s**
  > Hai cánh cửa ấy chưa hề đóng trước mặt cô. Chính nỗi sợ đã khiến Huyền không dám gõ.
- **T260.25 · NGƯỜI DẪN · [Cánh cửa thứ ba] · nghỉ 0,85 s**
  > Chiều muộn dần. Những ngọn đèn bắt đầu sáng trên phố. Tiếng xe kéo thưa đi, nhường chỗ cho tiếng bước chân và những cuộc trò chuyện vọng ra từ các căn nhà ven đường.
- **T260.26 · NGƯỜI DẪN · [Cánh cửa thứ ba] · nghỉ 0,85 s**
  > Huyền vẫn phải tìm một nơi để đi. Cuối cùng, cô không trở về nhà chồng, cũng chẳng tìm đến cha mẹ. Cô rẽ sang một con phố khác, tìm đến bà ấm, bà chủ to béo ở phố đèn đỏ.
- **T260.27 · NGƯỜI DẪN · [Cánh cửa thứ ba] · nghỉ 0,85 s**
  > Từ đó, cuộc đời Huyền tiếp tục trôi nổi trong chốn giang hồ. Có lúc lên voi, xuống chó. Có phút sướng đến ứa nước mắt, khổ lại phải cười sằng sặc.
- **T260.28 · NGƯỜI DẪN · [Cánh cửa thứ ba] · nghỉ 0,85 s**
  > Người đàn bà từng muốn làm lại cuộc đời. Cuối cùng vẫn chưa tìm được đường trở về với cuộc đời ấy.
- **T260.29 · NGƯỜI DẪN · [Đời không công bằng] · nghỉ 0,85 s**
  > Đến đây, tôi đoán không ít quý vị sẽ thấy khó chịu. Tôi cũng thế. Chẳng lẽ sau bao nhiêu chuyện, Huyền vẫn không được làm lại cuộc đời?
- **T260.30 · NGƯỜI DẪN · [Đời không công bằng] · nghỉ 0,85 s**
  > Tân thì sang Pháp. Kim vẫn ở nhà. Còn Huyền, từ bà tham tá thành gái giang hồ.
- **T260.31 · NGƯỜI DẪN · [Đời không công bằng] · nghỉ 1,20 s**
  > Nghe có công bằng không? Không. Nhưng đời có bao giờ ký giấy cam kết sẽ công bằng với ai đâu.
- **T260.32 · NGƯỜI DẪN · [Trở lại căn phòng] · nghỉ 0,85 s**
  > Nhưng khoan đã. Đó mới chỉ là những dòng cuối cùng trong cuốn nhật ký ấy, cuốn Huyền gọi là quyển vở. Tiếng phố Hà Nội của những năm tháng ấy dường như lùi xa.
- **T260.33 · NGƯỜI DẪN · [Trở lại căn phòng] · nghỉ 0,85 s**
  > Thay vào đó là căn phòng nhỏ dưới ánh đèn dầu héo hắt, hai chai bia đã cạn và quyển vở nằm bên gối. Người đàn bà mà chúng ta vừa theo chân qua bao nhiêu biến cố. Giờ đang ngồi ngay trước mặt người kể chuyện.
- **T260.34 · NGƯỜI DẪN · [Trở lại căn phòng] · nghỉ 1,20 s**
  > Và câu chuyện của cô, vẫn chưa thực sự kết thúc. Vì quyển vở ấy, sắp được đem ra trước người đời.

---


[HÌNH/ÂM — KHÔNG ĐỌC · KHÔNG VOICE · PRODUCTION TAKE CẢNH 15 (2026-12-29): bảng take 34 hình trong `06_COMIC_PAGE_DIRECTION.md`, ảnh `images/sc15-20261229/`, QA log `images/sc15-20261229/IMAGE_QA_LOG-SC15.md`, chờ owner duyệt.]

## Cảnh 16 — Quyển vở

[HÌNH/ÂM — KHÔNG ĐỌC: Phòng đèn đỏ Hà Nội đêm khuya, Huyền bỏ quyển vở xuống cạnh gối, rót nước uống, hai chai bia cạn, đèn dầu héo hắt, Quý và người dẫn ngồi lặng | AMB: room tone phòng đèn đỏ, phố đêm xa | FOLEY: quyển vở đặt xuống, nước rót, vỏ hạt dưa]

- **T300.901 · NGƯỜI DẪN · [CH-9 tả cảnh] · nghỉ 0,65 s**
  > Đêm đã khuya. Chúng tôi lại ở trong căn phòng đèn đỏ ở Hà Nội, quyển vở nằm bên gối Huyền.
- **T300 · NGƯỜI DẪN · [Hết chuyện] · nghỉ 0,75 s**
  > Huyền uể oải bỏ quyển vở xuống cạnh gối. Nhọc mệt ngồi lên, rót nước uống. Hai chai bia đều không còn một giọt.
- **T300.01 · NGƯỜI DẪN · [Hết chuyện] · nghỉ 0,75 s**
  > Ngọn đèn dầu lạc chiếu thứ ánh sáng héo hắt. Tôi nằm lặng im, nhắm mắt lại để nghĩ ngợi cho thỏa chí.
- **T301 · QUÝ · nghỉ 0,55 s**
  > Chỉ mới có thế thôi à, em? Thế là hết à, hở em?
- **T302 · HUYỀN · nghỉ 0,65 s**
  > Em muốn viết nữa. Nhưng đã lâu chưa có thời giờ.
- **T302.01 · NGƯỜI DẪN · [Im lặng] · nghỉ 0,85 s**
  > Tôi khép quyển vở lại. Trong căn phòng nhỏ, không ai nói gì. Có những chuyện, nghe xong người ta không biết nên trách, nên thương, hay nên nói một lời gì khác.
- **T303 · NGƯỜI DẪN · [Cảm ơn] · nghỉ 0,75 s**
  > Tôi cầm lấy quyển vở, giở đi giở lại. Đời Huyền, gần cả một đời của Huyền. Đã thu gọn trong tập vật liệu mỏng mảnh ấy.
- **T303.01 · NGƯỜI DẪN · [Cảm ơn] · nghỉ 0,75 s**
  > Tôi hút một hơi thuốc lào khoan khoái, rồi trịnh trọng nói. Huyền ơi, xin cảm ơn em.
- **T304 · HUYỀN · nghỉ 0,55 s**
  > Ơ hay? Vì lẽ gì mà anh cảm ơn?
- **T305 · NGƯỜI DẪN · nghỉ 0,75 s**
  > Cảm ơn về thiên bút ký em đưa cho đọc. Về câu chuyện em vui lòng kể. Và nhất là về lòng thật thà ít có mà em cho hai người này được hưởng.
- **T306 · HUYỀN · nghỉ 0,75 s**
  > Thế mà cũng gọi là ơn với huệ. Anh rõ khéo thêu dệt cho quá nặng tình. Em muốn đem dùng những sự từng trải của em.
- **T306.01 · HUYỀN · nghỉ 0,75 s**
  > Cho nên mới chịu khó viết vào đây cả cuộc đời mình. Đã viết thì không phải để giữ làm của riêng. Hay để cho con cháu sau này cúng cơm.
- **T306.02 · HUYỀN · nghỉ 0,75 s**
  > Thế thì em phải cảm ơn anh mới là hợp lý chứ.

- **T306.025 · NGƯỜI DẪN · [Va ly] · nghỉ 0,85 s**
  > Dưới gầm giường, chiếc va ly nhỏ vẫn nằm đó. Trong va ly, áo trắng đã ngả màu, giày cao gót đầu tiên mòn gót, khăn tay rỗng. Chỉ còn quyển vở là giữ đúng tên Huyền.
- **T306.03 · NGƯỜI DẪN · [Quyển vở] · nghỉ 0,85 s**
  > Huyền nói thế rồi im lặng. Quyển vở nằm giữa chúng tôi, mỏng đến mức tưởng như chẳng chứa được bao nhiêu chuyện. Vậy mà trong ấy có cả một đời người.
- **T306.04 · NGƯỜI DẪN · [Quyển vở] · nghỉ 0,85 s**
  > Một đời từng được nâng niu, từng lầm lỡ, từng kiêu hãnh. Rồi từng phải cúi đầu trước miếng ăn.
- **T306.05 · NGƯỜI DẪN · [Quyển vở] · nghỉ 1,20 s**
  > Tôi không biết sau đêm ấy Huyền sẽ đi đâu, hay cuộc đời cô rồi sẽ ra sao. Nhưng ít nhất, đêm nay, có người đã nghe cô kể hết câu chuyện của mình.

[HÌNH/ÂM — KHÔNG ĐỌC · KHÔNG VOICE · PRODUCTION TAKE CẢNH 16 (2026-12-29): bảng take 14 hình trong `06_COMIC_PAGE_DIRECTION.md`, ảnh `images/sc16-20261229/`, QA log `images/sc16-20261229/IMAGE_QA_LOG-SC16.md`, QA độc lập PASS 3 · Minor 11 · Major 0 (`KF03a-v2` thay v1), chờ owner duyệt.]

---

## Cảnh 17 — Công bố

[HÌNH/ÂM — KHÔNG ĐỌC: Người dẫn cầm quyển vở sang chỗ mình nằm, Huyền nhìn theo, Quý cầm quyển vở ngắm nghía | AMB: room tone, đồng hồ xa | FOLEY: trang vở lật, thuốc lào]

- **T320 · NGƯỜI DẪN · [Lấy vở] · nghỉ 0,65 s**
  > Thế thì anh lấy thiên ký ức này ngay bây giờ.
- **T321 · HUYỀN · nghỉ 0,55 s**
  > Ấy, để em viết nốt đã rồi nhờ anh sau.
- **T322 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Không cần. Vì thế này là đủ lắm.
- **T323 · HUYỀN · nghỉ 0,55 s**
  > Vì rằng viết nữa, có lẽ sẽ là thừa? Thì nào em đã viết nốt đoạn đời từ khi đã trụy lạc cho đến bây giờ đâu?
- **T324 · NGƯỜI DẪN · [Đủ rồi] · nghỉ 0,85 s**
  > Đối với thiên hạ, đời một người như em. Đương ở chốn yên lành mà vào nơi chông gai. Chỉ có đoạn ấy là đáng nói thôi.
- **T324.01 · NGƯỜI DẪN · [Đủ rồi] · nghỉ 0,85 s**
  > Tại sao con nhà tử tế hẳn hoi, con nhà quý phái nữa. Mà rồi đến nỗi trụy lạc. Người đời chỉ cần biết rõ những nguyên nhân ấy.
- **T324.02 · NGƯỜI DẪN · [Đủ rồi] · nghỉ 0,85 s**
  > Chứ một quyển sách tả một đời trụy lạc. Kể từ lúc trụy lạc trở đi. Thiết tưởng chẳng có ích gì cho đời.
- **T324.10 · NGƯỜI DẪN · [Hiểu ra] · nghỉ 0,85 s**
  > Huyền nhìn quyển vở, rồi nhìn tôi. Có lẽ đến lúc ấy, cô mới hiểu điều tôi muốn làm không phải là đem những chuyện riêng tư của cô ra mua vui cho thiên hạ. Mà là để người đời biết, một người đàn bà đã đi đến bước đường này như thế nào.
- **T325 · HUYỀN · nghỉ 0,75 s**
  > Thế thì em hiểu ra rồi. Trước kia tưởng còn phải ghi chép nữa. Em thấy phiền lắm. Không biết đến bao giờ mới là xong quyển sách. Vâng, thế thì anh cứ cầm về.
- **T326 · HUYỀN · nghỉ 0,75 s**
  > Vậy nhờ anh sửa đổi, thêm bớt, xếp đặt sao cho thành ra nghe được. Rồi cứ việc công bố nó lên. Chỉ yêu cầu anh có thế.
- **T327 · NGƯỜI DẪN · nghỉ 0,65 s**
  > Điều ấy, em không phải dặn. Vả cũng không phải sửa mấy tí.
- **T327.01 · NGƯỜI DẪN · [Quý im lặng] · nghỉ 1,20 s**
  > Quý im lặng nhìn quyển vở. Hắn không nói gì. Nhưng gương mặt hắn đã khác lúc đầu đêm.

[HÌNH/ÂM — KHÔNG ĐỌC · KHÔNG VOICE · PRODUCTION TAKE CẢNH 17 (2026-12-29): bảng take 10 hình trong `06_COMIC_PAGE_DIRECTION.md`, ảnh `images/sc17-20261229/`, QA log `images/sc17-20261229/IMAGE_QA_LOG-SC17.md`, QA độc lập PASS 2 · Minor 8 · Major 0 (`KF03a-v2` thay v1), chờ owner duyệt.]

---

## Cảnh 18 — Quý bạc

[HÌNH/ÂM — KHÔNG ĐỌC: Huyền xuống nhà dưới sai pha nước, Quý và người dẫn còn lại, chuông đồng hồ bốn tiếng, mưa phùn gió bấc đêm khuya | AMB: mưa phùn, phố đêm, đồng hồ | FOLEY: bước chân xuống thang, chén nước]

- **T332.901 · NGƯỜI DẪN · [CH-9 tả cảnh] · nghỉ 0,65 s**
  > Huyền xuống nhà dưới, sai pha nước. Trong phòng chỉ còn Quý và tôi.
- **T332 · NGƯỜI DẪN · [Đêm ấy] · nghỉ 0,75 s**
  > Huyền xuống nhà dưới. Bốn tiếng chuông đồng hồ báo lúc mưa phùn gió bấc. Đêm khuya sắp tàn.
- **T332.01 · NGƯỜI DẪN · [Đêm ấy] · nghỉ 0,75 s**
  > Đời đã lại sắp hé một buổi lê minh. Quý lắc đầu hoài mà rằng. Ba đêm liền chỉ hết bia lại thuốc phiện.
- **T332.02 · NGƯỜI DẪN · [Đêm ấy] · nghỉ 0,75 s**
  > Uống xong hút cho khỏi say. Rã rượu rồi lại hút để có sức thức mà nghe. Sự đời lẩn quẩn loanh quanh chạy vòng đèn cù như thế mãi.
- **T332.03 · NGƯỜI DẪN · [Đêm ấy] · nghỉ 0,75 s**
  > Thôi thôi, mai thì tao xin đi.
- **T333 · NGƯỜI DẪN · [Hết yêu] · nghỉ 0,75 s**
  > Tôi bỗng ác cảm bạn. Thấy quả nhiên là thằng này được ăn, được nói, lại được gói mang về. Lần đầu gặp Huyền, bạn tôi há đã chẳng rơi lụy đó sao.
- **T333.01 · NGƯỜI DẪN · [Hết yêu] · nghỉ 0,75 s**
  > Tôi hỏi, mày không phải lòng Nàng Thơ của mày nữa à? Quý bình tĩnh lắc đầu.
- **T334 · QUÝ · nghỉ 0,75 s**
  > Ừ nhỉ, sao lúc ấy tao đàn bà thế. Mà bây giờ lòng tao lại không còn thổn thức gì cả. Đến nỗi khô khan thế này? Nhưng mà nghĩ cho cùng. Con nhà tử tế mà như thế, khó thương lắm. Đĩ quá, hư quá, ai mà hình dung được.
- **T335 · NGƯỜI DẪN · [Nàng Thơ] · nghỉ 0,85 s**
  > Tôi nhìn Quý mà bỗng thấy chán. Mới đầu đêm, hắn còn say mê Huyền như gặp được Nàng Thơ. Giờ nghe hết chuyện đời cô, hắn lại thấy cô khó thương.
- **T335.01 · NGƯỜI DẪN · [Nàng Thơ] · nghỉ 0,85 s**
  > Hóa ra có những người đàn ông yêu một người phụ nữ bằng tất cả những gì mình tưởng tượng về cô ấy. Đến khi gặp con người thật, họ lại trách cô không giống điều mình tưởng.

- **T335.02 · NGƯỜI DẪN · [Mũ và thơ] · nghỉ 0,85 s**
  > Quý nhặt chiếc mũ rơi từ lúc nhận ra Huyền, phủi bụi rồi đội lên. Bài thơ tám khổ trong túi áo, hắn không lấy ra nữa. Nàng Thơ đã chết, chỉ còn người đàn bà thật ngồi trong phòng này.

[HÌNH/ÂM — KHÔNG ĐỌC · KHÔNG VOICE · PRODUCTION TAKE CẢNH 18 (2026-12-29): bảng take 11 hình trong `06_COMIC_PAGE_DIRECTION.md`, ảnh `images/sc18-20261229/`, QA log `images/sc18-20261229/IMAGE_QA_LOG-SC18.md`, QA độc lập PASS 4 · Minor 7 · Major 0, chờ owner duyệt.]

---

## Cảnh 19 — Nguyên văn

[HÌNH/ÂM — KHÔNG ĐỌC: Quý đứng đắn hỏi, người dẫn cầm quyển vở, đèn dầu thấp | AMB: room tone đêm khuya | FOLEY: trang vở khép]

- **T340 · QUÝ · nghỉ 0,55 s**
  > Chết nỗi. Anh sẽ công bố tập văn này nguyên văn?
- **T341 · NGƯỜI DẪN · nghỉ 0,55 s**
  > Chỉ phải chữa rất ít.
- **T342 · QUÝ · nghỉ 0,55 s**
  > Anh cứ để nguyên những thủ đoạn tả chân nói về xác thịt? Anh nói thật hay nói đùa?
- **T343 · NGƯỜI DẪN · [Không nhắm mắt] · nghỉ 0,85 s**
  > Ô hay, thì cả tập văn bản này chỉ có nói xác thịt. Anh muốn tôi sửa đổi hay bỏ đứt những đoạn tả đúng sự thực? Người đàn bà hư hỏng chính chỉ là những sự thực ấy.
- **T343.001 · NGƯỜI DẪN · [Không nhắm mắt] · nghỉ 0,85 s**
  > Dẫu đó là những sự thực xấu xa. Những cái xấu ấy, người đời không biết. Hay làm thinh không để ý tới.
- **T343.002 · NGƯỜI DẪN · [Không nhắm mắt] · nghỉ 0,85 s**
  > Cam tâm làm ra như ngu dốt. Và do thế di hại cho kẻ biết bao nhiêu người khác. Vì cái sự nhắm mắt làm ngơ.
- **T343.003 · NGƯỜI DẪN · [Không nhắm mắt] · nghỉ 0,85 s**
  > Tất nhiên là tôi phải làm cho họ không nhắm mắt nữa.
- **T343.005 · NGƯỜI DẪN · [Hai cách nhìn] · nghỉ 1,20 s**
  > Cùng nghe một câu chuyện, Quý nhìn thấy một người đàn bà hư hỏng. Còn người kể chuyện lại nhìn thấy những nguyên nhân đã đẩy cô đến bước đường ấy. Vậy còn chúng ta?
- **T343.005.01 · NGƯỜI DẪN · [Hai cách nhìn] · nghỉ 1,20 s**
  > Liệu biết hết quá khứ của một người, có đồng nghĩa với việc đã hiểu hết con người họ?

[HÌNH/ÂM — KHÔNG ĐỌC: Hình Huyền ngồi một mình bên cửa sổ khách sạn Sài Gòn. Chuyển chậm sang bóng một người phụ nữ đứng trước khoảng trời rộng, không thể hiện danh tính cụ thể | AMB: tiếng phố đêm nhỏ dần | NHẠC: trầm, tiết chế, không bi lụy]

- **T343.10 · CHỦ KÊNH · [Chuyện thật của tôi] · nghỉ 1,20 s**
  > Đến đây, tôi muốn nói một chuyện riêng. Chuyện thật của tôi, không phải chuyện trong sách. Tôi từng yêu một người phụ nữ rất giống Huyền.
- **T343.11 · CHỦ KÊNH · [Chuyện thật của tôi] · nghỉ 1,20 s**
  > Gan lì, bướng bỉnh, đã muốn điều gì thì dám lao theo đến cùng. Quá khứ của cô ấy cũng đầy bóng tối. Có những chuyện cô ấy từng làm.
- **T343.12 · CHỦ KÊNH · [Chuyện thật của tôi] · nghỉ 1,20 s**
  > Nói thẳng ra, đủ sức thách thức cả tam quan của đại chúng. Nhưng quý vị biết điều thú vị nhất là gì không? Người phụ nữ ấy bây giờ thực sự là một chiến tướng.
- **T343.13 · CHỦ KÊNH · [Chuyện thật của tôi] · nghỉ 1,20 s**
  > Đánh Đông dẹp Tây, chẳng phải nói quá. Vậy nên khi nhìn Huyền, tôi không chỉ thấy một người đàn bà ngoại tình rồi sa ngã. Tôi thấy một thứ bản lĩnh rất gai góc.
- **T343.14 · CHỦ KÊNH · [Chuyện thật của tôi] · nghỉ 1,20 s**
  > Nhưng sinh nhầm thời, gặp nhầm người. Rồi bị chính những lựa chọn của mình đẩy vào đường cùng. Nếu đặt Huyền vào thời nay, cho cô ấy thêm cơ hội và chút may mắn.
- **T343.15 · CHỦ KÊNH · [Chuyện thật của tôi] · nghỉ 1,20 s**
  > Biết đâu câu chuyện đã khác. Có những con người, nếu chỉ nhìn vào quá khứ của họ. Ta sẽ chẳng bao giờ hình dung nổi họ có thể đi xa đến đâu.
- **T343.15.901 · NGƯỜI DẪN · [CH-9 tả cảnh] · nghỉ 0,65 s**
  > Hình ảnh ấy tan đi. Chúng tôi vẫn ở Hà Nội, trong căn phòng nhỏ ấy.

[HÌNH/ÂM — KHÔNG ĐỌC: Bóng người phụ nữ đứng trước khoảng trời rộng tan dần. Chuyển trở lại Huyền trong căn phòng khách sạn. Ngoài cửa sổ, Sài Gòn đã sáng | AMB: tiếng phố đêm chuyển sang buổi sáng | FOLEY: tiếng cửa mở nhẹ]

[HÌNH/ÂM — KHÔNG ĐỌC · KHÔNG VOICE · PRODUCTION TAKE CẢNH 19 (2026-12-29): bảng take 12 hình của Cảnh 19 (frame nào dùng file nào, master 2048×1152 / hình phụ 1920×1080, chờ QA độc lập + owner duyệt) ghi đầy đủ trong `06_COMIC_PAGE_DIRECTION.md`, mục `Take SC19 — file hình dùng cho từng frame`, ảnh ở `images/sc19-20261229/`. Không ghi bảng take vào file kịch bản khóa này để tránh làm bẩn thoại/T lines.]

---

## Cảnh 20 — Bình minh

[HÌNH/ÂM — KHÔNG ĐỌC: Bình minh Hà Nội, phố thức dậy, ngôi nhà phố đèn đỏ tắt đèn, người dẫn cầm quyển vở nhìn xuống phố | AMB: phố Hà Nội bình minh, xe kéo, chim sẻ | FOLEY: cửa sổ mở khẽ, trang vở khép]

- **T346 · NGƯỜI DẪN · [Bình minh] · nghỉ 0,85 s**
  > Ngoài phố, trời đã hửng sáng. Tiếng xe kéo bắt đầu lăn trên mặt đường. Tiếng người gọi nhau, tiếng hàng rong và những bước chân vội vã lại đánh thức Hà Nội.
- **T346.01 · NGƯỜI DẪN · [Bình minh] · nghỉ 0,85 s**
  > Một đêm dài đã qua. Thành phố vẫn tiếp tục cuộc sống thường ngày, như thể chẳng có chuyện gì xảy ra. Nhưng trong căn phòng nhỏ, quyển vở của Huyền vẫn nằm đó.
- **T346.01.901 · NGƯỜI DẪN · [CH-9 tả cảnh] · nghỉ 0,65 s**
  > Tôi cầm quyển vở theo. Ngoài phố, nhà đèn đỏ đã tắt đèn.
- **T346.02 · NGƯỜI DẪN · [Bình minh] · nghỉ 0,85 s**
  > Mỏng thôi. Mà chứa cả một đời người.
- **T347 · NGƯỜI DẪN · [Câu hỏi cuối] · nghỉ 1,40 s**
  > Nghe hết chuyện Huyền, có lẽ mỗi người sẽ tìm ra một kẻ đáng trách. Người trách Huyền. Người trách Kim.
- **T347.01 · NGƯỜI DẪN · [Câu hỏi cuối] · nghỉ 1,40 s**
  > Người căm ghét Tân. Cũng có người trách cả cha mẹ cô. Nhưng tôi muốn hỏi quý vị một điều.
- **T347.02 · NGƯỜI DẪN · [Câu hỏi cuối] · nghỉ 1,40 s**
  > Nếu được quay lại một khoảnh khắc trong cuộc đời Huyền, quý vị sẽ thay đổi khoảnh khắc nào? Một câu trả lời của người mẹ? Một quyết định của người cha?
- **T347.03 · NGƯỜI DẪN · [Câu hỏi cuối] · nghỉ 1,40 s**
  > Một hành động của Kim? Hay một lời hứa của Tân? Và nếu ngoài đời, quý vị từng đứng trước một khoảnh khắc như thế.
- **T347.04 · NGƯỜI DẪN · [Câu hỏi cuối] · nghỉ 1,40 s**
  > Liệu quý vị đã làm khác đi chưa?
- **T348 · NGƯỜI DẪN · [Kết] · nghỉ 1,40 s**
  > Đó là câu hỏi tôi muốn để lại. Không phải để chúng ta cùng kết tội một người đàn bà. Mà để thử nhìn lại phần trách nhiệm của mỗi người trong một bi kịch.
- **T348.01 · NGƯỜI DẪN · [Kết · bookend T001] · nghỉ 1,00 s**
  > Viết cho tôi ở phần bình luận. Kể cả khi quý vị nghĩ lỗi có một phần của Huyền. Chỉ xin đừng kết tội khi chưa đọc hết, như cô đã dặn.
- **T348.02 · NGƯỜI DẪN · [Ghi nguồn] · nghỉ 1,40 s**
  > Chuyển thể từ tiểu thuyết *Làm đĩ* của nhà văn Vũ Trọng Phụng. Từng đăng trên báo Sông Hương, bản sách Mai Lĩnh năm một chín ba chín.

---

[HÌNH/ÂM — KHÔNG ĐỌC · KHÔNG VOICE · PRODUCTION TAKE CẢNH 20 (2026-12-29): bảng take 10 hình của Cảnh 20 (frame nào dùng file nào, master 2048×1152 / hình phụ 1920×1080, chờ QA độc lập + owner duyệt) ghi đầy đủ trong `06_COMIC_PAGE_DIRECTION.md`, mục `Take SC20 — file hình dùng cho từng frame`, ảnh ở `images/sc20-20261229/`. Không ghi bảng take vào file kịch bản khóa này để tránh làm bẩn thoại/T lines.]

## Đoạn kết (Epilogue) — Lật ngược một khuôn mặt `[HÌNH/ÂM — KHÔNG ĐỌC]`

> Đoạn kết **không có lời thoại mới**, không thêm tình tiết ngoài tác phẩm (`0` credit TTS, không đưa vào `05b_VOICE_PRODUCTION.md`). Nó bắt đầu ngay sau câu ghi nguồn **`T348.02` của Cảnh 20 (*Bình minh*)** và thay thẻ credits hình cũ (`UI-922`): credits chỉ xuất hiện một lần, ở màn đen cuối đoạn kết. Thời lượng **`60,0` giây** *(đồng bộ khóa `2026-12-24` — thay bản cũ `43,1 s / BGM-38`)*.
> Nhạc/SFX đã có sẵn trong kho: **`BGM-39`** (`BGM-39_hanoi-1930-timelapse-memory-ending.mp3`, `60,03 s` — giây `50,0 s` chuyển sang thẻ đen *“Đừng kết tội em khi chưa đọc hết.”*, `50–60 s` thả nốt treo rơi vào lặng) + **`SFX-80..85`** (`Docs/Resources/Audio/`). *(`BGM-38` `45,02 s` giữ làm dự phòng cũ.)* Đặc tả dựng đầy đủ: `produce/VP-905_vi/ENDING.md`.

### Ý đồ đạo diễn

Suốt **`20` cảnh (`SC-01..SC-20`, gồm `03.01 Nhà nứt`)**, khán giả đã nghe đời Huyền kể xuôi và không tránh khỏi việc phán quyết cô. Đoạn kết không tranh luận thêm bằng lời. Nó lật ngược thời gian trên **cùng một khuôn mặt**: hiện tại → phố đèn đỏ → lấy chồng → tân thời → áo trắng. Dấu vết trưởng thành tự rút dần khỏi ánh mắt, làn da, cách giữ miệng; khán giả nhìn thấy cái giá của từng chặng mà không cần ai giảng, và buộc phải xét lại phán quyết của chính mình khi khuôn mặt cuối cùng là cô học trò áo trắng — người đã hỏi một câu mà không ai trả lời.

Ba khóa hình ảnh, sai một khóa là đoạn kết hỏng:

1. **Không slideshow, không album.** Năm chân dung không đứng yên nối nhau như thẻ sưu tập. Mỗi giai đoạn là một khung điện ảnh full-bleed: chân dung hòa mép mờ trên bối cảnh cùng thời kỳ, hai lớp parallax ngược hướng, tiền cảnh mờ riêng từng thời kỳ (bụi sáng cửa sổ, bokeh đèn lồng nhấp nháy, bokeh nến cưới, bokeh quán, vệt nắng lá), grain và vignette nhẹ, letterbox vào/ra mềm. Giữa các chân dung xen insert vật chứng `1,5` giây làm nhịp thở: tay đóng nhật ký, sổ nợ, nhẫn + hoa héo, tay vịn ghế.
2. **Căn đồng bộ vị trí nhân vật.** Năm chân dung gốc có góc đứng và tỉ lệ đầu lệch nhau (khung hiện tại mặt nhỏ hơn hẳn). Khi dựng phải căn theo landmark mắt/cằm/đỉnh đầu về cùng một đường mắt, cùng chiều cao đầu, cùng tâm mặt trong khung; chuyển động push-in/pull-back neo tại điểm mắt để mặt không nhảy vị trí hay kích thước khi dissolve. Chỉ crop/scale/align ảnh gốc — không gen lại mặt, vì giá trị của bộ chân dung này là dấu vết thời gian tự nhiên trên khuôn mặt.
3. **Chữ ít và đúng nguyên văn.** Mỗi giai đoạn chỉ một tiêu đề + một câu, chữ serif nghiêng mảnh ở vùng tối góc dưới trái, hiện mờ dần, không plate, không khung viền, không che mặt. Chữ không giải thích cảm xúc; nó gọi tên vật chứng của chặng đời đó rồi để hình tự nói.

Nhạc (**`BGM-39`**, ~122 BPM, D minor, `60,03 s`) mở bằng felt-piano arpeggio dồn dập kiểu quay ngược ký ức (`0–15 s`) → cello pulse (`15 s`) → violin/viola dâng trào tiếc nuối (`30–47 s`) → thả nốt treo rơi vào lặng (`50–60 s`), khớp đúng điểm chuyển **`50,0 s`** sang thẻ đen cuối. Cái bồn chồn nằm ở nhịp quay ngược, hợp âm treo và khoảng lặng, không nằm ở nhạc to.

### Bảng dựng từng giai đoạn (`60,0` giây — khớp `BGM-39`)

| Mốc | Hình ảnh | Camera / chuyển cảnh | Chữ trên hình (nguyên văn) | Nhạc / SFX |
| :--- | :--- | :--- | :--- | :--- |
| `0,0–8,0s` | **Hiện tại.** Huyền áo sẫm ôm nhật ký, chân dung hòa trên phố bình minh mờ, bụi sáng tiền cảnh | Push-in chậm neo điểm mắt; vào từ **Cảnh 20 (`T348.02`)** bằng crossfade `0,8s` | `HIỆN TẠI` / “Cuốn nhật ký còn ở đây.” | `BGM-39` (`0–15 s` felt-piano arpeggio quay ngược ký ức); SFX phòng yên rất nhỏ |
| `8,0–10,0s` | Insert: tay đóng cuốn nhật ký | Pan chậm, dissolve `0,55s` hai đầu | — | `SFX-80..85`: tiếng bìa/gáy nhật ký khép, giấy sột soạt |
| `10,0–18,0s` | **Phố đèn đỏ.** Cận mặt áo đỏ, nền phố đèn lồng, bokeh đỏ tiền cảnh, sáng nhấp nháy | Pull-back chậm neo điểm mắt; nhiệt màu đỏ ấm | `PHỐ ĐÈN ĐỎ` / “Tên thật nằm trong sổ nợ.” | `BGM-39` (`15 s` cello pulse nhập nhịp bồn chồn); phố đêm xa, guốc gỗ, nhạc phòng khách bị rèm chặn |
| `18,0–20,0s` | Insert: sổ nợ | Pan ngược hướng insert trước | — | Ngòi bút cào giấy sổ, trang giấy lật |
| `20,0–28,0s` | **Lấy chồng.** Áo gấm đỏ rượu, dây chuyền vàng, nền cổng cưới, bokeh nến | Push-in chậm; flicker nến nhẹ | `LẤY CHỒNG` / “Đám cưới không chú rể.” | `BGM-39` cello pulse dày lên; nến/voan, phòng cưới xa, không pháo, không chúc tụng |
| `28,0–30,0s` | Insert: nhẫn cưới cạnh hoa héo | Tĩnh, zoom rất chậm | — | Im lặng gần như tuyệt đối, tiếng kim loại rất nhỏ khi nhẫn chạm mặt bàn (giữ dưới nhạc) |
| `30,0–37,0s` | **Tân thời.** Áo hồng, nền phố mưa/quán, bokeh quán tiền cảnh | Pull-back chậm; nhiệt màu ấm hồng | `TÂN THỜI` / “Người chịu nghe đã đến.” | `BGM-39` (`30–47 s` violin/viola dâng tiếc nuối); quán cà phê xa, tách thìa, tàu điện xa một lần |
| `37,0–38,5s` | Insert: tay vịn ghế | Pan chậm | — | Im lặng dưới nhạc (không SFX ghế riêng) |
| `38,5–48,5s` | **Áo trắng.** Học trò áo trắng ôm sách, nền sân trường nắng, vệt nắng lá tiền cảnh. Giữ lâu nhất đoạn kết (`10,0 s`) | Push-in chậm nhất, gần như tĩnh ở cuối; sáng trong | `ÁO TRẮNG` / “Câu hỏi mẹ không trả lời.” | `BGM-39` đỉnh `47 s` rồi thả dịu xuống nốt treo + chuông trường xa; gió lá sân trường |
| `48,5–50,0s` | Fade đen từ khuôn mặt áo trắng | Fade `1,5s`, letterbox rút dần | — | `BGM-39` thả về điểm chuyển `50,0 s` |
| `50,0–60,0s` | Màn đen | Tĩnh | “Đừng kết tội em khi chưa đọc hết.” rồi credits nhỏ `LÀM ĐĨ · Vũ Trọng Phụng · 1936–1939` | `BGM-39` (`50–60 s`) thả nốt treo rơi vào lặng (`1 s` lặng đầu thẻ trước chữ) |

### Điều cấm

- Không thêm Huyền ở một "hiện tại" ngoài tác phẩm, không tuổi thơ bịa thêm, không giai đoạn nào ngoài năm chặng trên.
- Không pose album cưới/catalog, không cười trực diện, không trình diễn nhan sắc: Huyền đẹp và giữ phẩm giá mọi giai đoạn, chỉ ánh mắt đời dần.
- Không lời thoại, không người dẫn bình luận đè lên đoạn kết.
- Không nhạc buồn generic, không dâng trào bi tráng ở câu cuối: treo hợp âm rồi im lặng mới là câu kết thật.

