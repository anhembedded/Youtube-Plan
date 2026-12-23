# LÃO HẠC — Nam Cao | Script v3 rút gọn khoảng 15 phút

> Kênh YouTube Truyện Thế Giới tiếng Việt bản ngang; TikTok Việt bản dọc thiết kế riêng. Tiếng Anh hoãn vì chưa có VPS Mỹ; tiếng Nhật làm sau kèm bản Việt song song.
> Trạng thái: CHỜ OWNER DUYỆT LẠI TRƯỚC GIỌNG/GHÉP. Chưa sinh giọng bản 15 phút, chưa ghép, chưa đăng.
> Mục tiêu thời lượng: khoảng 15 phút gồm đoạn show meme Cậu Vàng 12,6 giây và khoảng lặng. Bản cũ 23:36 được giữ nguyên làm bản dài dự phòng, không ghi đè.
> Chất khóa: hài cực điểm nửa đầu, bi chảy nước mắt cuối; meme chỉ ở lời dẫn ông giáo, không đùa trên nỗi đau lão Hạc; cắt hẳn meme từ cảnh 45.

## Cách rút gọn
- Giữ 64 cảnh để khớp neo/bối cảnh/inset/hình ngang/dọc đã duyệt, nhưng rút lời dẫn lặp, gộp ví von, giữ nguyên các cảnh khóa và cao trào: suất cơm, giữ tiền/vườn, ốm, chia cháo, dặn cậu Vàng, dắt đi, khóc kể, gửi tiền/giấy vườn, Binh Tư, cửa mở, câu hỏi cuối.
- Đoạn show meme chèn sau cảnh 27, khi cậu Vàng đang là idol của trẻ con và trước đêm lão không ngủ: ngang dùng `show-meme-cau-vang-phep-thuat.mp4`, dọc dùng `show-meme-cau-vang-phep-thuat-doc-1080x1920.mp4`, cùng 18 meme/12,6 giây. Nhạc synth tự tạo 124 BPM tránh bản quyền, duck dưới lời dẫn; hiệu ứng vòng phép thuật, sparkle, tia đèn bar, glow đổi màu, bóng chromatic, zoom/rung giật theo beat, flash chuyển cảnh. Dọc né rail phải và caption đáy.
- Từ cảnh 33 hài rút mạnh; từ cảnh 45 cắt hẳn meme/nhạc vui/hiệu ứng giật.


## THẺ CẢM XÚC / DIỄN GIỌNG v2 (owner bắt lỗi 2026-12-23: giọng phẳng, không cảm xúc/luyến láy, hài trong script không diễn ra)

### Nguyên nhân gốc của bản cũ
- Script chỉ có nhãn [MEME], KHÔNG có thẻ cảm xúc từng câu; thẻ `expr` trong lines-voice.json là nhãn chung lặp lại (vd "dẫn hài duyên meme GenZ / 3/5") và KHÔNG được đưa vào TTS — TTS chỉ nhận text viết hoa vài từ.
- Tốc độ 126–142 + ép tempo về 18,5 ký tự/giây là quá nhanh: punchline bị đọc lướt như câu thường, không còn chỗ ngắt/luyến.
- Nén compressor + chuẩn hóa loudnorm từng dòng làm phẳng động lực: câu hét và câu thì thầm đều một mức.

### Ký hiệu diễn (bắt buộc đưa vào khâu sinh giọng, không để trên giấy)
- `[ngắt 0,3–0,5s]` = lặng thật trước punchline/ý đau; dấu `...` trong text TTS = ngắt ngắn trong câu.
- `[NHẤN: từ]` = kéo dài + lên giọng ở từ đó (tempo chậm riêng mệnh đề chứa từ, pitch +6–14%), không chỉ viết hoa.
- `[lên]` / `[xuống]` = cao độ mệnh đề so với giọng nền nhân vật; `[nhanh]` setup, `[chậm]` punchline/bi.
- `[cười trong giọng]` = cười khẩy/tự trào ở đuôi câu, không thêm tiếng cười giả; `[nghẹn]` = chậm, xuống giọng, lặng dài, không rung giọng giả.
- Mỗi câu thoại tách thành mệnh đề diễn riêng khi sinh giọng: setup nhanh → ngắt → punchline chậm/nhấn. Không sinh cả câu dài một lượt ở một tốc độ.
- Không compressor mạnh, không loudnorm từng dòng: giữ động lực tự nhiên, chỉ limiter chống vỡ + chuẩn hóa toàn file.
- Tốc độ nền: ông giáo dẫn hài 108–116, lão Hạc 98–106, đoạn bi 96–104 (thay 126–142 cũ). Hệ quả: toàn tập sẽ dài hơn bản 15:15; owner duyệt mẫu xong mới chốt cắt script hay chấp nhận dài hơn, không ép nhanh lại cho đủ phút.

### Đường cong cảm xúc theo cảnh (thẻ cho từng cảnh)
- Cảnh 01 [HOOK bi→hài giật]: trầm đau mở đầu [xuống, chậm] → "sai bét" bật [lên, NHẤN] → [ngắt] "CẬU Vàng" kéo nhấn → punch "thiếu gia bốn chân" [chậm, cười trong giọng] → tự trào hạ giọng → punch cuối "check var chính mình" [lên, NHẤN].
- Cảnh 02–04 [hài duyên tự trào 4/5]: setup [nhanh] → [ngắt] punch meme [chậm, lên, NHẤN từ meme: nghèo bền vững / ví mỏng, ý kiến dày / hộ khẩu tình cảm / xe kéo riêng / ông chủ đích thực].
- Cảnh 05–06 [ấm hài hiền]: lão Hạc thủ thỉ [chậm, xuống nhẹ, kéo "Cậu Vàng..."], đếm suất rõ nhịp, "sòng phẳng" [NHẤN, cười hiền]; ông giáo dẫn punch "cổ đông bốn chân... cổ tức mỗi bữa" [ngắt trước cổ tức].
- Cảnh 07–17 [hài duyên + chớm đau]: vợ ông giáo thực tế cau nhẹ [gằn nhẹ cuối câu]; lão kể con trai [trầm dần, ngắt ở "biền biệt"]; meme vẫn ở lời dẫn, không đùa trên câu đau của lão.
- Cảnh 18–27 [hài mạnh dần, meme/show]: punchline ngắt–nhấn rõ, nhịp nhanh ở setup; show meme sau cảnh 27 lời dẫn phấn khích [lên, nhanh] rồi nối ra hạ giọng.
- Cảnh 28–32 [hài rút, lo lắng]: giảm meme, ngắt dài hơn, lão Hạc yếu dần [xuống, chậm].
- Cảnh 33–44 [bi hài thắt lại]: hài chỉ còn cười buồn ở lời dẫn; câu bán cậu Vàng/dắt đi [nghẹn, ngắt dài], khóc kể [bật khóc kìm, cường độ 4–5/5, không hét].
- Cảnh 45–64 [bi, cắt meme]: trang trọng chậm [96–104], lặng giữa câu, nhấn "không thiếu một đồng / không phiền ai / một người như thế ấy"; câu cuối rất nhẹ, để lặng cuối. Không cười, không meme, không lên giọng hài.
- Nhân vật: ông giáo dẫn = người kể tự trào, biến hóa nhất; ông giáo thoại = thân tình, tò mò; lão Hạc = hiền ấm, chậm, ít lên giọng, đau thì nghẹn xuống; vợ ông giáo = thực tế, chốt câu; Binh Tư = thật thà, cuối khóc ân hận.

### Thẻ chi tiết cho mẫu duyệt (VO-001/002/004/005/006/008/143)
- VO-001: "Một ông lão bán con chó của mình... [ngắt] rồi khóc như mất một đứa con." [trầm] | "Mà gọi là con chó thì... SAI BÉT!" [bật lên] | "Nhà lão, nó là CẬU Vàng!" [kéo nhấn] | "Danh xưng sang như... thiếu gia bốn chân." [punch chậm] | "Tôi từng cười lão." [hạ] | "Giờ chỉ muốn tự... check var chính mình!" [punch lên]
- VO-002: "Hồi ấy tôi cũng nghèo... bền vững." [tự trào, kéo] | setup nhanh | "Vậy mà tôi vẫn đánh giá nhà hàng xóm:" [ngắt 0,45s] | "Ví mỏng... ý kiến dày!" [punch kéo nhấn]
- VO-004: setup "hộ khẩu tình cảm:" [ngắt] "cậu Vàng." [reveal kéo] | "Vâng... CẬU!" [nhấn mạnh] | "chỉ thiếu... xe kéo riêng." [punch] | "Vibe ông chủ... đích thực!" [punch]
- VO-005/006 lão Hạc: "Cậu Vàng... ăn đi." [thủ thỉ] | "ngon lắm" [nâng niu kéo] | đếm "cậu một suất, tôi một suất" [rõ nhịp] | "Rõ ràng... sòng phẳng!" [cười hiền nhấn]
- VO-008: setup nhanh "chia cổ phần công ty" | "Cổ đông bốn chân chỉ góp sự đáng yêu..." [ngắt] "cổ tức nhận đều... mỗi bữa!" [punch]
- VO-143 bi: "Một người như thế ấy..." [nghẹn, lặng] "Một người như thế ấy!" [bức xúc bật] | liệt kê [dồn nén] | "Vậy mà chúng tôi... gọi lão là gàn." [rơi xuống ân hận]
- Mẫu sinh từ thẻ này: `giong-cam-xuc-mau/` (bản cũ để so sánh + bản mới + acting-map.json + checklist). Chưa sinh lại toàn tập khi owner chưa duyệt mẫu.

## SCRIPT 64 CẢNH

### Mở đầu — hook cảnh 01 trước, giới thiệu tác phẩm sau intro (owner chốt 2026-12-23)
- Cấu trúc: hook thu hút cảnh 01 (0–12,033s) → giới thiệu tác phẩm/tác giả bằng hình minh họa mỹ thuật nhà văn 1940 (12,033–28,133s) → cảnh 02 vào truyện. Kịch bản + nguồn: `video-15-phut/00-Kich-ban-hook-gioi-thieu-tac-pham.md`; bản ghép test v3: `video-15-phut/Lao-Hac-15-phut-test-ngang-v3-hook-gioi-thieu.mp4` (931,58s), checklist `video-15-phut/00-Checklist-hook-gioi-thieu-toan-tap-v3.md`.
- Ông giáo (dẫn, đoạn giới thiệu): "Câu chuyện ấy chính là Lão Hạc, truyện ngắn của Nam Cao, đăng báo lần đầu năm 1943. Ông là cây bút hiện thực phê phán, chuyên viết về người nông dân nghèo bị vùi dập mà vẫn giữ nhân phẩm. Qua lời ông giáo: một ông lão nghèo, cậu Vàng, và lời hứa với con đi xa. Nghe thì hài đấy, càng nghe càng đau."

### Đoạn giới thiệu tác phẩm bản trước — đã thay bằng cấu trúc hook-trước ở trên (bổ sung 2026-12-23, owner chỉ ra thiếu)
- Hình: làng quê xưa (SC03) crossfade sang lão Hạc vuốt đầu cậu Vàng (SC01), zoom chậm một chiều, nhãn pill "LÃO HẠC — Nam Cao" góc trên trái thẻ hình, phụ đề vùng trên. Không thẻ tiêu đề im lặng: lời dẫn nói ngay giây đầu, rồi nối thẳng vào hook cảnh 01.
- Ông giáo (dẫn): "Đây là Lão Hạc, truyện ngắn nổi tiếng của Nam Cao: câu chuyện một ông lão nghèo, một cậu chó tên Cậu Vàng, và một lời hứa với đứa con đi xa. Nghe thì hài đấy, nhưng càng nghe càng đau."
- Thời lượng giọng đo thật 9,02 giây + 0,4 giây lặng nối; toàn tập dài thêm khoảng 9,1 giây (khoảng 15:25). Giọng khóa cùng Ông giáo VO-001.
- Bổ sung chi tiết có nguồn (2026-12-23, chờ owner duyệt bản gọn/đầy đủ, chưa sinh giọng lại): "Đây là Lão Hạc, truyện ngắn của Nam Cao đăng báo lần đầu năm 1943 — cây bút hiện thực phê phán chuyên viết về người nông dân nghèo bị vùi dập mà vẫn giữ nhân phẩm. Qua lời ông giáo: một ông lão nghèo, cậu Vàng, và lời hứa với con đi xa. Nghe thì hài đấy, càng nghe càng đau." Nguồn + bản đầy đủ: `gioi-thieu-nam-cao/00-Checklist-gioi-thieu-tac-pham-tac-gia.md`. Không đưa năm sinh (nguồn ghi 1915/1917 không thống nhất).

### Cảnh 01 — [HOOK] Hai suất cơm
- Hình: cận mặt lão Hạc mắt đỏ hoe vuốt đầu cậu Vàng.
- Ông giáo (dẫn): "Một ông lão bán con chó của mình rồi khóc như mất một đứa con. [MEME] Mà gọi là con chó thì sai bét: nhà lão, nó là CẬU Vàng, danh xưng sang như thiếu gia bốn chân. Tôi từng cười lão, giờ chỉ muốn tự check var chính mình."

### Cảnh 02 — Ông giáo tự giới thiệu
- Hình: ông giáo bên bàn sách nhìn sang nhà hàng xóm.
- Ông giáo (dẫn): "Tôi là ông giáo làng, nhà cạnh nhà lão Hạc. [MEME] Hồi ấy tôi cũng nghèo bền vững, lương tháng nào cũng co kéo như chăn mùa lạnh. Vậy mà tôi vẫn đánh giá nhà hàng xóm: ví mỏng, ý kiến dày."

### Cảnh 03 — [KHUNG 1] Làng quê xưa
- Hình: toàn cảnh làng, mái rạ, lũy tre, ruộng xa.
- Ông giáo (dẫn): "Làng tôi ngày ấy, không có ruộng thì làm thuê theo ngày. Ốm nằm một ngày là bụng trống một ngày. [MEME] Hệ thống an sinh lúc đó tên là hàng xóm tốt bụng, mà hàng xóm thì hôm tốt, hôm bận."

### Cảnh 04 — Danh xưng cậu Vàng
- Hình: sân nắng sớm, lão Hạc ngồi xổm bên cậu Vàng lông vàng óng.
- Ông giáo (dẫn): "Lão Hạc sống một mình với một thành viên nữa trong hộ khẩu tình cảm: cậu Vàng. [MEME] Vâng, CẬU, nghe như thiếu gia nhà có của, chỉ thiếu xe kéo riêng. Cậu ngồi thẳng, vibe ông chủ đích thực."

### Cảnh 05 — [KHÓA] Suất ăn của cậu Vàng
- Hình: hai bát cơm, một bát đặt trước cậu Vàng.
- Lão Hạc: "Cậu Vàng ăn đi. Hôm nay có ít cá kho, cậu ăn phần đầu cá này, ngon lắm."
- Lão Hạc: "Ăn từ từ thôi. Nhà mình hai miệng ăn, cậu một suất, tôi một suất, rõ ràng sòng phẳng."
- Lão Hạc: "Ăn xong ra sân phơi nắng, chiều tôi làm về lại có quà cho cậu."
- Ông giáo (dẫn): "[MEME] Chia suất như chia cổ phần công ty. Cổ đông bốn chân chỉ góp sự đáng yêu, cổ tức nhận đều mỗi bữa."

### Cảnh 06 — [KHÓA] Ông giáo sang chơi
- Hình: ông giáo qua hàng rào, lão mời ngồi chõng tre.
- Ông giáo: "Cụ Hạc hôm nay không đi làm thuê à?"
- Lão Hạc: "Người ta chưa gọi, ông giáo ạ. Tôi ở nhà trông cậu Vàng, kẻo cậu buồn."
- Ông giáo: "Cụ trông cậu Vàng, thế ai trông cụ?"
- Lão Hạc: "Cậu Vàng trông tôi chứ ai. Tôi buồn, cậu nằm bên cạnh. Nhà hai người trông nhau là đủ."
- Ông giáo (dẫn): "[MEME] Một vòng lặp chăm sóc khép kín. Tôi nghe mà buồn cười; giờ người đáng cười là tôi."

### Cảnh 07 — [KHÓA] Nhà ông giáo cũng túng
- Hình: vợ ông giáo vá áo, mâm cơm đạm bạc.
- Vợ ông giáo: "Nhà mình còn đong gạo chịu. Ông sang chơi thì chơi, đừng hứa giúp gì đấy."
- Ông giáo: "Tôi chỉ sang nói chuyện cho lão đỡ buồn thôi."
- Vợ ông giáo: "Nói chuyện thì được. Ông hứa miệng, người ta trông vào, nhà mình lấy gì mà đỡ?"
- Ông giáo (dẫn): "[MEME] Vợ tôi là giám đốc tài chính, nói câu nào chốt sổ câu ấy. Thương người thì thương, nhưng thương bằng cái gì chưa có đáp án."

### Cảnh 08 — [KHÓA] Lão kể chuyện con trai
- Hình: lão nhìn mảnh vườn, cậu Vàng dưới chân.
- Ông giáo: "Con trai cụ đi xa lâu chưa, có thư về không?"
- Lão Hạc: "Nó đi mấy năm rồi, biền biệt chẳng một lá thư. Tôi để dành tiền và giữ mảnh vườn này cho nó."
- Ông giáo: "Cụ giữ tiền làm gì cho khổ, cứ tiêu cho khỏe người."
- Lão Hạc: "Không được. Tiền ấy của nó. Nó về còn cưới vợ, dựng nhà. Tôi tiêu của nó, nhìn mặt nó sao đặng."
- Ông giáo (dẫn): "[MEME] Tôi gật gù cho qua, chưa load được ý nghĩa. Mãi sau mới hiểu, lão giữ tiền ấy bằng cả phần đời còn lại."

### Cảnh 09 — [HỒI TƯỞNG] Người vợ và đám cưới hụt
- Hình: hồi tưởng mờ, người phụ nữ quay lưng bên bếp, chàng trai cúi đầu.
- Ông giáo (dẫn): "Vợ lão đã ra đi mãi mãi từ lâu. Con trai lão thương một cô gái, muốn cưới mà nhà không đủ tiền lo lễ. [MEME] Hàng xóm bàn tán như xem phim dài tập, chỉ người trong cuộc lặng im."

### Cảnh 10 — [KHUNG 2] Đồn điền cao su
- Hình: hàng cao su xa tít, bóng chàng trai mang tay nải.
- Ông giáo (dẫn): "Thời ấy thanh niên bỏ làng đi đồn điền cao su xa lắm. Đi thì hứa gửi tiền về, nhiều nhà chờ năm này qua năm khác chỉ được sự im lặng. [MEME] Con trai lão cũng giận dỗi mà đi, không hẹn ngày về."

### Cảnh 11 — Mảnh vườn báu vật
- Hình: lão cuốc vườn, luống rau xanh, cậu Vàng canh cổng.
- Ông giáo (dẫn): "Từ ngày con đi, lão giữ vườn như giữ lời hứa. [MEME] Vườn sạch tới mức nhà khác chỉ xin check-in ké. Lão cười: vườn của con tôi, tôi trông hộ nó thôi."

### Cảnh 12 — Lão đi làm thuê
- Hình: lão cuốc đất thuê, cậu Vàng chờ bờ ruộng.
- Ông giáo (dẫn): "Lão làm thuê khắp làng, miễn có tiền ăn mà không đụng món tiền của con. [MEME] Cậu Vàng theo ra bờ ruộng như bảo vệ tận tụy, lương trả bằng cơm và tình thương."

### Cảnh 13 — [KHÓA] Vì sao gọi là cậu
- Hình: hai người ngồi chõng, cậu Vàng nằm giữa.
- Ông giáo: "Sao cụ gọi nó là cậu Vàng, trịnh trọng thế?"
- Lão Hạc: "Nó là của con trai tôi để lại. Con tôi đi xa, nó ở nhà với tôi. Tôi gọi cậu cho nó có vị thế trong nhà."
- Ông giáo: "Cậu Vàng có biết mình có vị thế không?"
- Lão Hạc: "Biết chứ. Tôi buồn, cậu nằm im bên cạnh. Tôi vui, cậu chạy quanh sân. Nó hiểu hết, chỉ không nói được thôi."
- Ông giáo (dẫn): "[MEME] Hồ sơ cậu Vàng: ngoan, trung thành, hiểu chuyện, chỉ thiếu khả năng trả lời tin nhắn."

### Cảnh 14 — Bắt rận, chải lông
- Hình: lão bắt rận, cậu ngửa bụng lim dim.
- Ông giáo (dẫn): "Chiều nào lão cũng bắt rận, chải lông cho cậu. [MEME] Cậu ngửa bụng hưởng thụ như đi spa hạng sang, kỹ thuật viên là ông lão tận tâm nhất làng."

### Cảnh 15 — [KHÓA] Lão thủ thỉ với cậu Vàng
- Hình: cận cảnh nắng chiều, cậu nghiêng đầu nghe.
- Lão Hạc: "Cậu Vàng này, mai mốt con tôi về, cậu phải ngoan, đừng sủa nó. Nó là chủ của cậu đấy."
- Lão Hạc: "Nó về, nhà mình đông vui. Tôi cưới vợ cho nó, rồi có cháu bế. Cậu tha hồ chạy quanh sân với cháu tôi."
- Lão Hạc: "Nghe rõ chưa? Nghe rõ thì vẫy đuôi một cái xem nào."
- Ông giáo (dẫn): "[MEME] Cậu vẫy đuôi lia lịa như thả tim liên tục. Tôi từng nghĩ lão gàn; giờ chỉ thấy người cha tự ru mình bằng hy vọng."

### Cảnh 16 — Hàng xóm cười lão
- Hình: người làng đầu ngõ chỉ trỏ, lão dắt cậu đi qua.
- Ông giáo (dẫn): "Người làng cười lão thương chó hơn người, giữ tiền cho đứa con chẳng biết bao giờ về. [MEME] Đầu ngõ như nhóm hóng biến, tin chưa rõ đã bàn xong phần kết."

### Cảnh 17 — Ông giáo tự thú
- Hình: ông giáo một mình nhìn sang nhà lão.
- Ông giáo (dẫn): "Tôi cũng từng cười, cười trong bụng thôi, nhưng cười là cười. [MEME] Thấy ai sống khác mình là gắn nhãn gàn dở, dán nhanh như dán tem. Nhãn ấy dán một giây, người bị dán mang cả đời."

### Cảnh 18 — Mùa màng thất
- Hình: ruộng khô, lão chờ việc đầu làng.
- Ông giáo (dẫn): "Mùa màng thất bát, việc thuê thưa dần. Lão chờ từ sáng tới trưa, chẳng ai gọi. [MEME] Về nhà vẫn xới cơm hai suất: suất cậu Vàng không bao giờ bị cắt giảm biên chế."

### Cảnh 19 — Lão ốm nằm
- Hình: lão nằm chõng, cậu dưới chân chõng.
- Ông giáo (dẫn): "Rồi lão ốm, sốt mấy ngày, người gầy rộc. [MEME] Cậu Vàng nằm dưới chân chõng, ai vào cũng nhìn chằm chằm như xét duyệt khách."

### Cảnh 20 — [KHÓA] Ông giáo sang thăm
- Hình: ông giáo bưng cháo, lão gắng ngồi dậy.
- Ông giáo: "Cụ ốm sao không nhắn tôi? Tôi mang ít cháo sang, cụ ăn cho nóng."
- Lão Hạc: "Ốm xoàng thôi, ông giáo ạ. Ông bận dạy học, tôi không dám làm phiền."
- Ông giáo: "Cụ cứ ăn đi. Nhà tôi còn ít gạo, cụ thiếu cứ sang lấy."
- Lão Hạc: "Nhà ông giáo cũng chẳng dư dả gì, tôi biết chứ. Tôi tự lo được, ông yên tâm."
- Ông giáo (dẫn): "[MEME] Nhà tôi cũng chỉ còn gạo đáy thùng. Lão tay run, nhưng giọng xin xỏ thì không run."

### Cảnh 21 — Bát cháo chia đôi
- Hình: lão ăn nửa bát, nửa trút cho cậu Vàng.
- Ông giáo (dẫn): "Bát cháo ấy, lão ăn một nửa, nửa còn lại cho cậu Vàng. [MEME] Tôi xịt keo toàn tập, mọi câu đùa tự tắt nguồn. Lần đầu tiên, tôi không cười nổi nữa."

### Cảnh 22 — Túi tiền vơi dần
- Hình: inset túi vải, tiền ít dần.
- Ông giáo (dẫn): "Ốm nằm là không có tiền công. Ăn uống, chén nước lá, thứ gì cũng phải chi. Lão ăn vào tiền dành dụm của mình, từng đồng một. [MEME] Mỗi đồng tiêu đi, lão lại lặng rất lâu."

### Cảnh 23 — Không bán vườn
- Hình: lão giữa vườn lắc đầu, người làng ở cổng.
- Ông giáo (dẫn): "Có người gạ lão bán vườn lấy tiền sống nhàn. [MEME] Nói ngọt như môi giới bất động sản. Lão lắc đầu: bán vườn là bán mất chỗ con quay về."

### Cảnh 24 — [KHÓA] Nỗi sợ lớn nhất
- Hình: chiều muộn bên hiên, cậu Vàng nằm giữa.
- Lão Hạc: "Tôi sợ nhất là ăn hết tiền của con tôi. Tiền của nó, tôi giữ hộ. Tôi ăn vào đấy, khác nào lấy của con mình."
- Ông giáo: "Con cụ về thấy cụ khỏe là mừng rồi, tiền nong tính gì."
- Lão Hạc: "Nó về mà vườn mất, tiền hết, nó sẽ nghĩ cha nó không giữ được gì cho nó. Tôi không muốn nó nghĩ thế."
- Ông giáo: "Thế cụ định thế nào?"
- Lão Hạc: "Tôi phải tính cách khác. Cách nào để tiền của con còn nguyên, mà tôi không phiền đến ai."
- Ông giáo (dẫn): "[MEME] Tôi an ủi chung chung. Lão bình thản đến mức tôi chẳng nghi ngờ điều gì."

### Cảnh 25 — Cậu Vàng gầy theo
- Hình: cậu gầy, lông bớt óng, vẫn vẫy đuôi.
- Ông giáo (dẫn): "Cậu Vàng cũng gầy theo lão, cá kho thành chuyện ngày xưa. [MEME] Nhưng cậu không bỏ đi kiếm ăn nhà khác, đúng chuẩn cờ xanh di động. Nhà túng đến đâu, cậu vẫn ở."

### Cảnh 26 — [KHÓA] Cậu Vàng trông sân
- Hình: cậu sủa gà lạc vào vườn, lão chạy ra.
- Lão Hạc: "Cậu Vàng, thôi nào, gà nhà người ta lạc vào vườn thôi."
- Hàng xóm: "Cụ giữ cậu kỹ vào nhé, cậu sủa một tiếng cả xóm giật mình."
- Lão Hạc: "Tôi xin lỗi, cậu trông vườn quen rồi, thấy lạ là sủa. Để tôi đuổi gà về cho bác."
- Hàng xóm: "Gà về là được rồi cụ ạ. Mà cậu Vàng trông vườn giỏi thật, kẻ lạ nào dám bén mảng."
- Ông giáo (dẫn): "[MEME] Hàng xóm vừa phàn nàn vừa công nhận: nhân viên an ninh cả xóm đều nể."

### Cảnh 27 — Idol của trẻ con
- Hình: lớp học gốc đa, trẻ ngó sang sân lão, cậu phơi nắng.
- Ông giáo (dẫn): "Trẻ con lớp tôi học thì ít, ngó sang sân lão thì nhiều. [MEME] Cậu Vàng nằm phơi nắng thôi cũng thành idol, đứa nào cũng hỏi bao giờ cậu sang lớp chơi. Sức hút của tôi thua một cậu chó nằm ngủ."

### ĐOẠN SHOW MEME CẬU VÀNG — chèn sau cảnh 27, khoảng 12,6 giây
- Hình ngang 1920×1080 / dọc 1080×1920: 18 meme Cậu Vàng đúng neo, vòng phép thuật, sparkle, tia đèn bar, glow đổi màu, bóng chromatic, zoom/rung giật theo beat 124 BPM, flash chuyển cảnh. Dọc đặt thẻ meme lệch trái, né rail TikTok phải và caption đáy; không cắt từ bản ngang.
- Nhạc: synth tự tạo quẩy bar đẳng cấp, tránh bản quyền, duck dưới lời dẫn, tắt hẳn khi vào cảnh 28.
- Ông giáo (dẫn, trên nhạc): "[MEME] Và đây là Cậu Vàng, idol chính thức của xóm tôi: vibe chủ tịch, an ninh vườn, cờ xanh di động. Đẳng cấp này, thầy giáo như tôi xin thua."

### Cảnh 28 — Đêm lão không ngủ
- Hình: đèn dầu khuya, lão vuốt đầu cậu ngủ.
- Ông giáo (dẫn): "Đêm ấy đèn nhà lão sáng rất khuya. [MEME] Còn tôi ngủ say tới sáng. Lão ngồi tính tiền ăn, tiền của con, và việc lão không muốn làm nhất."

### Cảnh 29 — Buổi sáng lạ thường
- Hình: lão tắm, chải lông cậu bên giếng.
- Ông giáo (dẫn): "Sáng hôm sau, lão tắm rửa, chải lông cho cậu kỹ hơn mọi ngày. [MEME] Cậu khoái chí vẫy đuôi, tưởng hôm nay ngày hội. Cậu đâu biết, người ta chỉ chăm kỹ như thế khi sắp chia tay."

### Cảnh 30 — [KHÓA] Lão dặn cậu Vàng
- Hình: lão quỳ ngang tầm cậu, ôm đầu cậu.
- Lão Hạc: "Cậu Vàng này, hôm nay tôi đưa cậu đi chơi xa một chuyến."
- Lão Hạc: "Cậu phải ngoan, nghe lời người ta, đừng sủa bậy, đừng cắn ai. Cậu ngoan thì người ta thương cậu."
- Lão Hạc: "Tôi già rồi, không lo cho cậu được như trước nữa. Cậu đừng giận tôi nhé."
- Ông giáo (dẫn): "[MEME] Mỗi câu dặn là một lần lão tự làm đau lòng mình, còn cậu vẫn vẫy đuôi tin tưởng tuyệt đối."

### Cảnh 31 — Sợi dây dắt mới
- Hình: lão buộc dây, cậu nhảy nhót quanh sân.
- Ông giáo (dẫn): "Lão buộc dây dắt, cậu nhảy nhót mừng như sắp đi chơi xa thật. [MEME] Giá lúc ấy tôi hỏi thêm: cụ đưa cậu đi đâu đấy?"

### Cảnh 32 — Dắt cậu Vàng đi
- Hình: bóng hai thầy trò nhỏ dần trên đường làng.
- Ông giáo (dẫn): "Lão dắt cậu đi khỏi làng từ sáng sớm. [MEME] Chiều hôm ấy, lão trở về một mình, tay cầm sợi dây dắt trống không."

### Cảnh 33 — Sân nhà trống
- Hình: sân vắng, bát ăn góc hiên, lão đứng lặng.
- Ông giáo (dẫn): "Sân nhà lão trống một cách đáng sợ. Bát ăn của cậu vẫn ở góc hiên. Lão nhìn rất lâu, rồi mang vào cất như một kỷ vật."

### Cảnh 34 — [KHÓA] Lão khóc kể
- Hình: lão sang nhà ông giáo, sụp xuống chõng khóc.
- Lão Hạc: "Ông giáo ơi… tôi bán cậu Vàng rồi."
- Ông giáo: "Cụ bán thật rồi à? Sao không nói với tôi một tiếng?"
- Lão Hạc: "Người ta đưa cậu đi rồi. Cậu tin tôi lắm. Tôi dắt nó đi, nó cứ vẫy đuôi, tưởng tôi đưa nó đi chơi."
- Ông giáo: "Cụ đừng khóc nữa, cụ ốm mới khỏi, khóc thế này hại người lắm."
- Lão Hạc: "Nó có biết gì đâu. Nó tin tôi như tin một người cha. Vậy mà tôi đưa nó đến chỗ người ta, để người ta đưa nó đi không còn đường về."
- Ông giáo (dẫn): "Lão khóc như một đứa trẻ. Tôi ngồi bên, tay chân thừa thãi, chẳng biết an ủi bằng câu gì."

### Cảnh 35 — Lời an ủi vụng về
- Hình: ông giáo rót nước, lão vẫn nức nở.
- Ông giáo: "Thôi cụ ạ, hoàn cảnh nó thế, cụ cũng đâu còn cách nào khác."
- Lão Hạc: "Tôi nghĩ mãi rồi. Ăn vào tiền của con thì không đành. Phiền hàng xóm thì không muốn. Chỉ còn cậu Vàng là của tôi, bán cậu đi thì tiền của con còn nguyên."
- Ông giáo (dẫn): "Trong đầu lão, vườn của con, tiền của con, chỉ cậu Vàng và chính lão là của lão, muốn xử trí thế nào cũng được. Nghe đến đó, tôi bắt đầu thấy sợ."

### Cảnh 36 — Lão tự trách
- Hình: lão ngồi góc hiên, tay đặt khoảng đất trống.
- Ông giáo (dẫn): "Những ngày sau, lão hay ngồi nơi cậu Vàng vẫn nằm. Lão bảo: cậu mà biết trước, chắc cậu buồn lắm. Lão tự trách mình vì một con chó. Chính vì thế, lão đáng thương hơn bất cứ ai tôi từng gặp."

### Cảnh 37 — Tiếng cười tắt hẳn
- Hình: ông giáo nhìn qua hàng rào, chiều xám, sân vắng.
- Ông giáo (dẫn): "Từ hôm ấy, mọi câu đùa của tôi về nhà lão đều hết hạn. Tất cả hóa thành nỗi đau. Tiếng cười của tôi xây trên nỗi túng thiếu tôi không chịu nhìn kỹ."

### Cảnh 38 — Những ngày lặng lẽ
- Hình: lão ăn một bát cơm nhỏ quay mặt vào tường.
- Ông giáo (dẫn): "Lão ăn cơm một mình, một bát nhỏ, ăn rất chậm. Không còn ai vẫy đuôi chờ phần cá kho. Căn nhà vốn vắng, nay vắng thêm một tiếng chân bên hiên."

### Cảnh 39 — Vườn vẫn được chăm
- Hình: lão yếu vẫn nhổ cỏ, tưới rau.
- Ông giáo (dẫn): "Dù yếu, lão vẫn ra vườn mỗi ngày. Vườn của con phải xanh, phải ngay ngắn, để con về thấy cha đã giữ lời hứa đến cùng."

### Cảnh 40 — [KHÓA] Tiền bán cậu Vàng
- Hình: ông giáo thăm, lão chỉ túi vải trên vách.
- Ông giáo: "Tiền bán cậu Vàng, cụ để dành ăn dần chứ?"
- Lão Hạc: "Tôi ăn dần bằng tiền ấy, ăn dè sẻn thôi. Tiền của con tôi để riêng, không đụng một đồng."
- Ông giáo: "Ăn dè sẻn thế này, người làm sao khỏe lại được?"
- Lão Hạc: "Tôi già rồi, ăn ít cũng không sao. Miễn khi con về, tiền của nó còn nguyên, vườn của nó còn nguyên. Thế là tôi yên lòng."
- Ông giáo (dẫn): "Yên lòng. Lão nói hai chữ ấy nhiều lần. Về sau tôi mới hiểu, đó là việc lão sắp xếp cho xong trước khi buông tay."

### Cảnh 41 — Lão yếu dần
- Hình: lão nằm nhiều, bước chậm vịn vách.
- Ông giáo (dẫn): "Rồi lão yếu dần, việc thuê không ai gọi, có gọi cũng không đủ sức đi. Nhà tôi cũng túng, giúp được bát cháo, củ khoai là cùng."

### Cảnh 42 — [KHÓA] Xin lửa
- Hình: lão sang xin lửa, vợ ông giáo cau mày.
- Lão Hạc: "Ông giáo cho tôi xin ít lửa, bếp nhà tôi tắt mất rồi."
- Vợ ông giáo: "Cụ sang xin lửa hoài, nhà cháu cũng chẳng dư dả gì đâu cụ ạ."
- Ông giáo: "Thôi, mình lấy cho cụ ít lửa đi, nói thế cụ buồn."
- Lão Hạc: "Tôi xin lỗi, làm phiền nhà ông giáo quá. Từ mai tôi cố giữ bếp, không sang phiền nữa đâu."
- Ông giáo (dẫn): "Một câu vô tâm, lão nhớ mãi. Người tự trọng nghe câu ấy sẽ tự rút lui, lặng lẽ và triệt để."

### Cảnh 43 — Ông giáo áy náy
- Hình: ông giáo mang khoai, ngập ngừng ở cổng.
- Ông giáo (dẫn): "Tôi mang ít khoai sang biếu. Lão cảm ơn rối rít, rồi chia phần khoai để dành mấy bữa. Tôi tự hứa để ý đến lão nhiều hơn. Lời hứa ấy tôi giữ được rất ít ngày."

### Cảnh 44 — [KHÓA] Lão từ chối khéo
- Hình: ông giáo ngỏ ý giúp tiền, lão xua tay.
- Ông giáo: "Cụ nhận ít tiền này, ăn uống cho lại sức. Sau này con cụ về tính sau cũng được."
- Lão Hạc: "Ông giáo tốt với tôi, tôi ghi lòng. Nhưng tiền này tôi không nhận được. Nhận rồi thêm món nợ, tôi già rồi biết lấy gì trả."
- Ông giáo: "Giữa tôi với cụ, nợ nần gì đâu."
- Lão Hạc: "Ông nghĩ thế là quý tôi lắm rồi. Nhưng tôi tự lo được. Ông cứ yên tâm về tôi."
- Ông giáo (dẫn): "Lại câu tự lo được. Lần này tôi nghe mà lạnh cả người. Người nói đã quyết xong mọi chuyện, chỉ chờ thời điểm."

### Cảnh 45 — [KHÓA] [CẮT MEME] Gửi tiền và giấy vườn
- Hình: lão hai tay nâng túi tiền và tờ giấy đặt lên bàn.
- Lão Hạc: "Ông giáo, hôm nay tôi sang nhờ ông một việc quan trọng."
- Ông giáo: "Cụ cứ nói, việc gì giúp được tôi giúp ngay."
- Lão Hạc: "Đây là tiền của con trai tôi và giấy tờ mảnh vườn. Tôi gửi ông giữ hộ. Tôi già yếu rồi, giữ trong nhà không yên tâm."
- Ông giáo: "Sao cụ dặn kỹ thế, như sắp đi đâu xa vậy?"
- Lão Hạc: "Già rồi phải lo xa. Nhỡ tôi ốm nằm một chỗ, tiền và giấy vườn ở nhà ông thì tôi yên lòng hơn."
- Ông giáo (dẫn): "Tôi cất kỹ vào hòm, không biết đó là lần cuối lão giao phó cả cuộc đời mình vào tay tôi."

### Cảnh 46 — [KHÓA] Dặn dò nếu con về
- Hình: lão ngồi thẳng nói chậm, ông giáo lắng nghe.
- Lão Hạc: "Nếu con tôi về, ông trao lại tiền và giấy vườn cho nó, nói cha nó giữ nguyên, không thiếu một đồng."
- Ông giáo: "Tôi sẽ nói rõ cụ đã giữ gìn cẩn thận thế nào."
- Lão Hạc: "Nói thêm với nó: cha nó thương nó lắm, không giận chuyện bỏ đi đâu. Nó về là cha mừng rồi."
- Ông giáo: "Cụ yên tâm, tôi sẽ nói đủ, không thiếu câu nào."
- Ông giáo (dẫn): "Lão dặn từng câu như trước chuyến đi không hẹn ngày về. Tôi gật đầu, trong lòng chỉ thấy lạ, không thấy sợ. Đó là cái vô tâm tôi mang theo suốt đời."

### Cảnh 47 — [KHÓA] Dặn dò nếu con không về
- Hình: chiều, ánh sáng yếu qua cửa sổ.
- Lão Hạc: "Còn nếu con tôi không về… ông cứ trông nom mảnh vườn giúp tôi. Tiền ấy, ông lo liệu chu toàn mọi việc cho tôi, đừng phiền hàng xóm."
- Ông giáo: "Cụ nói gì lạ thế. Cụ còn khỏe, con cụ rồi sẽ về, đừng nghĩ quẩn."
- Lão Hạc: "Tôi nói phòng xa thôi. Lo liệu chu toàn, không phiền ai, thế là tôi yên lòng."
- Ông giáo: "Tôi hứa với cụ. Nhưng cụ phải giữ sức khỏe, chờ con về đấy."
- Lão Hạc: "Tôi hứa. Ông tốt với tôi quá, tôi không biết lấy gì đền đáp."
- Ông giáo (dẫn): "Lão cười hiền và mệt. Tôi tiễn lão ra cổng, bóng lão nhỏ dần trong chiều, nhỏ đến mức gió thổi một cái là bay mất."

### Cảnh 48 — Sân vắng, chỗ nằm trống
- Hình: lão ngồi góc hiên nhìn khoảng đất trống.
- Ông giáo (dẫn): "Đêm ấy chắc lão ngồi rất lâu ở góc hiên. Chỉ còn một ông lão và sự lặng im."

### Cảnh 49 — Sang nhà Binh Tư
- Hình: lão chống gậy sang nhà Binh Tư, màu trầm.
- Ông giáo (dẫn): "Chiều hôm sau, lão sang nhà Binh Tư, người trong làng thạo chuyện chó. Tôi không có mặt ở đó. Chuyện này về sau Binh Tư kể lại từng câu một."

### Cảnh 50 — [KHÓA] Lão xin gói bột đắng
- Hình: lão khép nép, Binh Tư nghi ngờ.
- Lão Hạc: "Anh Binh Tư, tôi sang xin ít bột đắng. Vườn nhà tôi có con chó lạ cứ vào phá, tôi muốn trị nó một phen."
- Binh Tư: "Cụ Hạc mà cũng trị chó à? Cậu Vàng đâu, sao không để cậu đuổi nó?"
- Lão Hạc: "Cậu Vàng tôi bán rồi. Giờ vườn không ai trông, chó lạ cứ phá rau của con tôi."
- Binh Tư: "Cụ cẩn thận đấy, thứ bột này đắng và mạnh lắm, để xa trẻ con, đừng lẫn vào thức ăn."
- Lão Hạc: "Tôi biết rồi, anh yên tâm. Tôi già rồi, tôi cẩn thận lắm."
- Ông giáo (dẫn): "Binh Tư đưa gói bột, lòng vẫn ngờ ngợ. Một ông lão thương chó như con bỗng xin bột đắng trị chó phá vườn. Câu chuyện nghe không xuôi."

### Cảnh 51 — Lão ra về
- Hình: lão cầm gói nhỏ trong khăn, hoàng hôn sẫm.
- Ông giáo (dẫn): "Lão cầm gói bột gói kỹ trong khăn, đi chậm về nhà. Trên đường, lão ghé nhìn mảnh vườn một lúc lâu. Rau vẫn xanh, hàng rào ngay ngắn. Mọi thứ nguyên vẹn như lão đã hứa."

### Cảnh 52 — Ngọn đèn tắt sớm
- Hình: cửa đóng, đèn tắt sớm, sân vắng.
- Ông giáo (dẫn): "Đêm ấy đèn nhà lão tắt sớm hơn mọi đêm. Tôi đi qua cánh cửa đóng im ỉm mà không gõ."

### Cảnh 53 — Sáng hôm sau
- Hình: người làng trước cổng, ông giáo chạy tới.
- Ông giáo (dẫn): "Sáng hôm sau, người làng xôn xao trước cổng nhà lão. Cửa vẫn đóng, gọi mãi không ai thưa. Tôi chạy sang, tim đập thình thịch: lão Hạc đâu, lão làm sao rồi?"

### Cảnh 54 — Cánh cửa mở ra
- Hình: cửa mở hé, bên trong tối lặng, dừng ngưỡng cửa.
- Ông giáo (dẫn): "Cánh cửa mở ra. Bên trong tối và lặng. Tôi không kể thêm điều gì trong căn nhà ấy. Chỉ biết lão đã lặng lẽ bước ra khỏi cuộc đời, không phiền ai, không đụng tiền của con, không để lại món nợ nào."

### Cảnh 55 — [KHÓA] Binh Tư kể lại
- Hình: Binh Tư sụp xuống hiên, ôm đầu.
- Binh Tư: "Ông giáo ơi, hôm qua cụ Hạc sang xin tôi gói bột đắng, nói trị chó phá vườn."
- Ông giáo: "Anh đưa cho cụ thật à? Anh không nghi ngờ gì sao?"
- Binh Tư: "Tôi có nghi, nhưng cụ thương cậu Vàng thế, đời nào cụ… Tôi đâu ngờ cụ tự khép lại câu chuyện đời mình như thế."
- Ông giáo: "Không phải lỗi của anh. Cụ quyết từ lâu rồi, gửi cả tiền và giấy vườn cho tôi, dặn dò chu toàn."
- Binh Tư: "Cụ khổ quá. Cả đời lo cho con, đến lúc ra đi cũng lo không phiền ai."
- Ông giáo (dẫn): "Binh Tư khóc. Tôi cũng khóc. Hai người đàn ông khóc cho ông lão cả làng từng gọi là gàn."

### Cảnh 56 — Ông giáo hiểu ra
- Hình: ông giáo bên hòm gỗ, túi tiền và giấy vườn.
- Ông giáo (dẫn): "Đến lúc ấy tôi mới hiểu hết. Lão bán cậu Vàng để tiền của con còn nguyên, gửi tiền và giấy vườn để mọi việc chu toàn, rồi tự khép lại câu chuyện đời mình để không ăn vào tiền của con, không phiền hàng xóm."

### Cảnh 57 — [HỒI TƯỞNG] Tiếng cười ngày xưa
- Hình: hồi tưởng lão cười bên cậu, mờ về hiện tại xám.
- Ông giáo (dẫn): "Tôi nhớ lão cười bên cậu Vàng, nhớ suất cơm sòng phẳng, nhớ câu dặn cậu phải ngoan. Lão không gàn. Lão thương con, cậu Vàng và danh dự của mình, thương đến mức không còn chỗ cho bản thân."

### Cảnh 58 — Mảnh vườn còn xanh
- Hình: vườn xanh, nhà vắng, bát ăn góc hiên.
- Ông giáo (dẫn): "Vườn vẫn xanh. Nhà thì vắng. Người làng đi qua cổng, ai cũng chậm lại, không ai cười nữa."

### Cảnh 59 — [KHUNG 3] Lời hứa còn nguyên
- Hình: inset túi tiền và giấy vườn trong hòm gỗ.
- Ông giáo (dẫn): "Túi tiền và giấy vườn tôi vẫn giữ nguyên. Đó là cả cuộc đời một người cha gói lại gửi con trai."

### Cảnh 60 — Câu hỏi bỏ ngỏ
- Hình: đường làng dài, bóng người xa mờ.
- Ông giáo (dẫn): "Con trai lão có về không? Tôi không biết. Chỉ biết nếu anh ta trở về, sẽ thấy vườn còn xanh, tiền còn nguyên, và nghe về người cha giữ lời hứa bằng phần đời cuối cùng."

### Cảnh 61 — Ông giáo tự trách
- Hình: ông giáo già bên cửa sổ nhìn nhà vắng.
- Ông giáo (dẫn): "Tôi tự trách nhiều năm: đã cười lão, đã đi qua cánh cửa đóng mà không gõ, đã thương chưa đủ sâu, chưa đủ sớm. Ai cũng có nỗi niềm không nói ra, đáng thương trước khi đáng cười."

### Cảnh 62 — Câu cảm thán
- Hình: cận mặt ông giáo mắt đỏ, sân vắng nắng chiều.
- Ông giáo (dẫn): "Một người như thế ấy… một người như thế ấy! Cả đời giữ vườn, giữ tiền cho con, thương một con chó như thương con, ra đi cũng không muốn phiền ai. Vậy mà chúng tôi gọi lão là gàn."

### Cảnh 63 — Câu hỏi cho khán giả
- Hình: ông giáo nhìn máy quay, inset mờ lão và cậu dưới nắng.
- Ông giáo (dẫn): "Bạn đã từng cười một người, rồi sau này mới biết họ đang gánh nỗi đau không nói thành lời chưa? Theo bạn, lão Hạc bán cậu Vàng là đúng hay sai? Nếu là ông giáo, bạn có nhận ra để ngăn lão lại không? Hãy để lại suy nghĩ ở bình luận. Nếu câu chuyện chạm đến bạn, hãy theo dõi Truyện Thế Giới để nghe thêm văn học Việt Nam được kể bằng sự trân trọng."

### Cảnh 64 — Credits
- Hình: thẻ credits tĩnh hai cột, giọng tổng hợp, khai AI, Nam Cao, Truyện Thế Giới.
- Ông giáo (dẫn, rất nhẹ): "Cảm ơn bạn đã ở lại đến cuối câu chuyện của lão Hạc và cậu Vàng. Hẹn gặp bạn ở câu chuyện tiếp theo."
- Nhạc: tự tạo, nhỏ dần rồi tắt, vài giây lặng.

## CHECKLIST BÁM RULE v3
| Tick | Mục | Bằng chứng |
|---|---|---|
| [x] | Khoảng 15 phút, giữ 64 cảnh khớp asset | Đếm lời thoại trong báo cáo giao; show meme 12,6 giây sau cảnh 27 |
| [x] | Bi hài/cao trào giữ nguyên | Hài cảnh 01–32, khóc kể 34, gửi tiền 45–47, Binh Tư 50/55, cửa 54 |
| [x] | Meme Cậu Vàng đúng cảnh hài | 18 meme sau cảnh 27, nhạc/hiệu ứng phép thuật giật beat |
| [x] | Cắt meme từ cảnh 45 | Cảnh 45–64 không thẻ meme, không nhạc vui |
| [x] | Dọc né rail/caption | Clip dọc 1080×1920, thẻ lệch trái, đáy trống |
| [x] | Nhạc tự tạo tránh bản quyền | Synth 124 BPM, duck dưới lời dẫn |
| [ ] | Owner duyệt lại v3 | Chờ duyệt, chưa giọng/ghép/đăng |
