# LH-SCRIPT-24 — LÃO HẠC (Nam Cao) | Script theo mẫu 05_SCRIPT format Làm Đĩ, áp LH-SCRIPT-23-TEST (cảnh 01–08, 2026-12-27)

> Mã số: **LH-SCRIPT-24** + **LH-MP3-24**. Owner gửi mẫu `05_SCRIPT-LAO-HAC-FORMAT-LAM-DI.md` và chốt “script theo mẫu này” (27/12 21:09). Bản này trình bày lại đúng format mẫu — mỗi cảnh: mục đích/hook → bối cảnh neo/shot → nhân vật → thoại VO kèm thẻ diễn → chuyển cảnh/nhịp — nhưng nội dung thoại là bản test mới nhất **LH-SCRIPT-23-TEST**: người dẫn (ông giáo) nhiều hơn (25/39 dòng = 64%), thoại nhân vật giao tiếp thật (không viết kiểu dẫn truyện, không tiền tố “Người bán hỏi:” trong câu thoại), giữ đủ từ nối/hư từ (thì…thì, còn, nhưng, mà, vậy mà, đã, rồi, đâu, chứ, nhé, ạ, cơ mà), hài tinh tế + meme nhẹ nửa đầu, giới thiệu tác phẩm ở cảnh 02, người bán cá là **nam** gọi “chú” giọng tươi tỉnh.

> Khác mẫu cũ ở điểm owner đã đổi rule 27/12: **không còn một giọng duy nhất** — mỗi nhân vật một giọng theo bảng khóa LH-17 (ông giáo GM-1230 giữ y nguyên chất). Không copy văn phong Làm Đĩ; chỉ mượn cách trình bày. Trạng thái: **mẫu cảnh 01–08 owner đã duyệt 27/12; đã áp format + nguyên tắc này cho toàn 94 cảnh thành LH-SCRIPT-26 (QC độc lập PASS, chờ owner duyệt toàn tập). Chưa đăng.**

## Định nghĩa mã số (người mới đọc mục này trước; bảng đầy đủ: LH-MA-25)

> Mọi mã theo khuôn `LH-<LOẠI>-<SỐ>[-TEST]`: **LH** = Lão Hạc (dự án này); **SỐ** tăng dần theo thời gian, số càng lớn càng mới; **-TEST** = bản thử, chưa thay bản chính, chưa duyệt thì không dùng làm bản cuối. SCRIPT và MP3 cùng số là một cặp (kịch bản + file tiếng mẫu đọc từ kịch bản đó). Bảng tra đầy đủ từng mã: `LH-MA-25-DINH-NGHIA-MA-SO-LAO-HAC-20261227.md` cùng thư mục.

| Họ mã | Nghĩa | Ví dụ trong dự án |
|---|---|---|
| LH-SCRIPT-\<số\> | Kịch bản: cảnh, hook, shot, nhân vật, thoại VO, chuyển cảnh | LH-SCRIPT-24 = kịch bản này; LH-SCRIPT-19 = bản chính 94 cảnh; LH-SCRIPT-23-TEST = bản test nội dung thoại đưa vào bản 24 |
| LH-MP3-\<số\> | File tiếng mẫu đọc từ kịch bản cùng số để owner nghe duyệt | LH-MP3-24 đi kèm kịch bản này; LH-MP3-17 = mẫu khóa bảng giọng |
| LH-NEO-\<số\> | Bảng neo hình nhân vật (khóa ngoại hình, gen hình phải đối chiếu) | LH-NEO-00 = bảng tổng hợp 12 nhân vật; LH-NEO-08 = neo người bán cá (nam) |
| LH-NV-\<số\> | Mã một nhân vật trong danh sách 12 nhân vật (NV = nhân vật; trùng số với NEO của cùng người) | LH-NV-08 = người bán cá; LH-NV-03 = ông giáo người dẫn |
| LH-HINH-\<số\> | Đợt hình cảnh/bối cảnh ngang + dọc theo ý đồ điện ảnh | LH-HINH-20 = 40 ảnh (20 cảnh × ngang/dọc); LH-HINH-19 = bảng cảnh thiếu/sai vị trí + mẫu SC45 |
| LH-RA-\<số\> | Báo cáo rà soát toàn bộ theo một tiêu chí | LH-RA-22 = rà từ nối/ý đồ điện ảnh/văn học |
| LH-TEST-\<số\> | Báo cáo của một đợt test | LH-TEST-20 = rà thoại giao tiếp đợt test 20 |
| LH-QC-\<số\> | Báo cáo kiểm tra độc lập cho kịch bản cùng số | LH-QC-19 PASS chờ duyệt |
| LH-DIFF-\<số\> | Tóm tắt bản mới sửa gì so với bản trước (+ file .patch) | LH-DIFF-19 |
| LH-LOG-\<số\> | Nhật ký gen giọng của mẫu MP3 cùng số | LH-LOG-17 |
| LH-MA-\<số\> | Bảng định nghĩa/tra cứu mã số | LH-MA-25 |
| LH-\<số\> | Gọi tắt một đợt sửa/bảng khóa của đợt đó | LH-17 = bảng giọng đã khóa (mỗi nhân vật một giọng) |
| GM-\<số\> | Giọng mẫu trong thư viện giọng VoiceStudio (GM = giọng mẫu) | GM-1230 = Nguyễn Ngọc Ngạn AI, giọng ông giáo, giữ y nguyên chất |
| VO-\<số\> / SC\<số\> | Một dòng thoại / một cảnh trong kịch bản | VO-031 = câu lão hỏi bán cá; SC08 = cảnh 08 chợ cá |

## Quy ước
- Mỗi cảnh: mục đích/hook, bối cảnh neo/shot (ý đồ điện ảnh: cỡ/góc máy, tiền–trung–hậu cảnh, blocking/eyeline, điều hình nói thêm ngoài thoại), nhân vật (kèm giới tính + giọng), thoại VO kèm thẻ diễn, chuyển cảnh/nhịp.
- Chữ trong ngoặc kép là chữ đưa vào TTS nguyên văn. `...` = ngắt 0,2s tại đúng điểm ngắt. Thẻ diễn trong ngoặc vuông không đọc, nhưng phải đi vào lúc gen giọng.
- Người dẫn là ông giáo; miêu tả/tiền tố nằm ở lời dẫn, nhân vật chỉ nói trực tiếp với người đối diện. Từ nối/hư từ không lược bỏ để viết gọn.
- Nguyên tắc kể chuyện bằng lời dẫn: hình ảnh chỉ minh họa, không cắt miêu tả chỉ để show-don't-tell, ưu tiên cảm xúc người nghe, nhịp đọc, khả năng hình dung cảnh.

## Bảng giới tính + xưng hô 12 nhân vật (khóa theo neo LH-NEO-00, owner nhắc 27/12 21:05)

> ⚠️ Đọc bảng này trước khi viết/sửa thoại, cast giọng, gen hình. Giới tính lấy theo bảng neo nhân vật, không suy từ tên vai. Lỗi đã bắt: người bán cá là **nam** mà thoại gọi "cô" (sửa thành "chú" ở LH-23). Vai nhóm (hàng xóm, học trò) hình cảnh có cả nam lẫn nữ, nhưng nhân vật đại diện có thoại/giọng riêng thì theo neo chính ghi dưới đây.

| Mã | Nhân vật | Giới tính theo neo | Người khác gọi | Tự xưng / gọi người khác | Cấm nhầm |
|---|---|---|---|---|---|
| LH-NV-01 | Lão Hạc | Nam, già | cụ / cụ Hạc / lão (lời dẫn ông giáo) | tôi; gọi ông giáo là "ông giáo / ông ạ", Cậu Vàng là "cậu", người bán cá là "chú", con trai là "con / nó" | Không gọi bán cá là cô |
| LH-NV-02 | Cậu Vàng | Chó đực | cậu / cậu Vàng (mọi người) | Không thoại, chỉ sủa/vẫy đuôi trong lời dẫn | Không gọi là "nó" trong thoại của lão (lão luôn gọi "cậu"); người mua gọi "nó" là cố ý lạnh |
| LH-NV-03 | Ông giáo (người dẫn) | Nam, trung niên | ông giáo / ông ạ / thầy (học trò) | tôi; gọi lão là "lão / cụ", vợ là "vợ tôi / bà", học trò là "các em" | Người dẫn duy nhất; thoại nhân vật khác không viết kiểu dẫn truyện |
| LH-NV-04 | Vợ ông giáo | Nữ, trung niên | bà / vợ tôi (ông giáo) | tôi/bà; gọi chồng là "ông" | Không gọi là cô/chị |
| LH-NV-05 | Binh Tư | Nam, khỏe, láu cá | anh Binh Tư (ông giáo hỏi lão) | tôi; gọi ông giáo là "ông giáo ơi / ông ạ", lão là "cụ Hạc / cụ" | Không phải nữ |
| LH-NV-06 | Con trai Lão Hạc | Nam, trẻ (vắng mặt) | con / con trai / nó (lão, lời dẫn) | Không thoại, không tên | Không bịa tên/giọng/số phận |
| LH-NV-07 | Hàng xóm / người làng | Đại diện có thoại: **nam** trung niên (neo 07); cảnh tụm có cả nam lẫn nữ | hàng xóm / người làng | cháu/tôi; gọi lão là "cụ" | Cast giọng đại diện là giọng nam; không gán thoại đại diện cho nhân vật nữ trong cảnh tụm |
| LH-NV-08 | Người bán cá | **Nam** trung niên (neo LH-NEO-08) | **chú** (lão gọi) | tôi; gọi lão là "cụ / cụ ạ", Cậu Vàng là "cậu" | **Cấm gọi "cô"**; giọng tươi tỉnh chợ sớm, không buồn/mệt |
| LH-NV-09 | Học trò | Đại diện có thoại: **bé trai** (neo LH-NEO-09); nhóm lớp có cả bé gái | các em / cháu (ông giáo) | em/cháu; gọi ông giáo là "thầy", Cậu Vàng là "cậu" | Giọng 238 đọc mọi thoại trẻ con; không đổi đứa hay hỏi thành bé gái |
| LH-NV-10 | Người mua Cậu Vàng | Nam trung niên (neo LH-NEO-10) | người mua / hắn (lời dẫn, lạnh) | tôi; gọi lão là "cụ", Cậu Vàng là "nó / cậu" | Cast giọng nam; không ác hóa thành phản diện |
| LH-NV-11 | Người gạ mua vườn | Nam trung niên (neo LH-NEO-11) | người gạ vườn / hắn (lời dẫn) | tôi/cháu; gọi lão là "cụ" | Cast giọng nam, nói ngọt |
| LH-NV-12 | Cô gái hồi tưởng | Nữ trẻ (neo LH-NEO-12) | cô gái (lời dẫn) | Không thoại, không tên | Không bịa tên/giọng/số phận |

## Bảng khóa giọng LH-17 (áp cho mẫu này)

| Nhân vật | Giới tính | Giọng | Ghi chú diễn |
|---|---|---|---|
| Ông giáo (người dẫn + thoại) | Nam | GM-1230 Nguyễn Ngọc Ngạn AI | Giữ y nguyên chất, nho nhã, hài duyên |
| Lão Hạc | Nam già | 224 Đào Tấn Thành | Trầm chậm, hiền, tự trọng, tempo 0.95 |
| Binh Tư | Nam | 245 Minh Hào | Láu cá, nhanh miệng; đoạn tin dữ chùng xuống |
| Vợ ông giáo | Nữ | 128 Liên Hương | Tỉnh bơ, chốt câu gọn mà đau |
| Người bán cá | **Nam** | 229 Khôi Nguyên | **Tươi tỉnh chợ sớm, tempo 1.10**, không buồn/mệt; lão gọi “chú” |
| Học trò (đứa hay hỏi) | Bé trai | 238 Kiều Linh | Hồn nhiên; giọng này đọc mọi thoại trẻ con |
| Cậu Vàng | Chó đực | Không thoại | Chỉ sủa/vẫy đuôi trong lời dẫn |
| Hàng xóm / người mua / người gạ vườn | Nam (đại diện) | Chưa cast | Không xuất hiện thoại ở cảnh 01–08; cast mẫu duyệt trước khi gen toàn tập |

## Cảnh 01 — Cụ Hạc không còn nữa rồi

- **Mục đích/hook:** Hook giật: tin dữ đến ngay giây đầu, rồi mới quay lại ngày còn cười được với nhau.
- **Bối cảnh neo / shot:** Cận chén trà còn bốc khói tiền cảnh, cổng tre hậu cảnh bật mở, Binh Tư xông vào khung, ông giáo khựng lại; eyeline Binh Tư → ông giáo, chén trà chao là điểm neo cảm xúc. Badge: “Cụ Hạc không còn nữa rồi”.
- **Nhân vật:** Ông giáo — người dẫn (nam, GM-1230); Binh Tư (nam, 245 Minh Hào).
- **Thoại (VO):**
  - **VO-001 NGƯỜI DẪN — ông giáo (GM-1230)** [[kể] [gấp dần]]: “Sáng hôm ấy, tôi đang cầm chén trà còn nóng thì cổng nhà bỗng bị đập dồn dập. Tôi còn chưa kịp hỏi ai đấy thì Binh Tư đã xông vào rồi, mặt tái mét, cứ như người vừa nhìn thấy điều không nên nhìn vậy.”
  - **VO-002 Binh Tư (245)** [[gấp] [nghẹn]]: “Ông giáo ơi! Cụ Hạc... cụ Hạc không còn nữa rồi ông ạ!”
  - **VO-003 NGƯỜI DẪN — ông giáo (GM-1230)** [[dồn] [lên]]: “Chén trà trên tay tôi chao đi. Tôi hỏi dồn: đêm qua cụ còn sang nhà tôi cơ mà, còn ngồi nói chuyện hẳn hoi, sao sáng nay lại đã thành ra thế này chứ?”
  - **VO-004 Binh Tư (245)** [[chùng] [ngắt 0,2s tại dấu …]]: “Cụ xin gói bột đắng của tôi... rồi cụ ăn mất rồi.”
  - **VO-005 NGƯỜI DẪN — ông giáo (GM-1230)** [[chậm] [xuống]]: “Cả sân im phăng phắc. Tôi vốn là thầy giáo cả làng, quen giảng giải mọi điều, vậy mà lúc ấy lại không nói nổi một chữ nào. Trà thì còn nóng, còn người hàng xóm thì đã thành người của buổi sáng hôm qua rồi.”
- **Chuyển cảnh/nhịp:** crossfade/đổi shot theo thời lượng VO thật; hình không chạy trước giọng; lặng 0,35s giữa các VO, punchline để cuối hơi thở rồi mới lặng.

## Cảnh 02 — Cậu nghe thấy đấy

- **Mục đích/hook:** Giới thiệu tác phẩm/tác giả sớm (VO-011) sau hook; hài tình huống: thầy giáo bị cậu chó nhìn cho quê.
- **Bối cảnh neo / shot:** Sân nắng vàng, tam giác lão trái — Cậu Vàng trung tâm ngồi thẳng — ông giáo phải bị cắt mép khung; cận tay lão vuốt đầu cậu, cuối cảnh cậu quay nhìn thẳng ống kính.
- **Nhân vật:** Ông giáo — người dẫn (nam, GM-1230); Lão Hạc (nam già, 224 Đào Tấn Thành); Cậu Vàng (chó đực, không thoại).
- **Thoại (VO):**
  - **VO-006 NGƯỜI DẪN — ông giáo (GM-1230)** [[kể] [ấm dần]]: “Muốn hiểu vì sao một ông lão hiền lành như thế lại chọn cách ra đi dữ dội đến vậy, thì phải quay lại cái ngày tôi còn cười lão. Hôm ấy nắng ấm, sân nhà lão vàng như mật, còn tôi thì buột miệng trêu một câu rất vô tâm.”
  - **VO-007 NGƯỜI DẪN — ông giáo (GM-1230)** [[tự giễu]]: “Tôi bảo: cậu gì mà cậu, chó thôi mà. Lão Hạc ngẩng lên, khẽ nói: ông giáo gọi thế thì cậu nghe thấy đấy, cậu buồn đấy ông ạ.”
  - **VO-008 NGƯỜI DẪN — ông giáo (GM-1230)** [[cười trong giọng] [ngắt 0,2s trước punchline]]: “Tôi bật cười, hỏi lại: cậu buồn thật à, hay là cụ buồn thay cho cậu thế? Lão đáp tỉnh bơ một câu mà tôi còn nhớ mãi.”
  - **VO-009 Lão Hạc (224)** [[tỉnh bơ] [NHẤN: buồn trước / buồn theo sau]]: “Cậu thì buồn trước. Còn tôi thì buồn theo sau thôi.”
  - **VO-010 NGƯỜI DẪN — ông giáo (GM-1230)** [[quê] [cười trong giọng]]: “Cậu Vàng ngước mắt nhìn tôi, đúng cái kiểu: thầy giáo mà ăn nói thế à, hết cứu rồi. Tôi im luôn. Bị một cậu chó nhìn cho quê như thế, đấy là lần đầu tiên trong đời dạy học của tôi.”
  - **VO-011 NGƯỜI DẪN — ông giáo (GM-1230)** [[kể] [xuống cuối]]: “Đó là Lão Hạc của Nam Cao, còn tôi thì là ông giáo hàng xóm của lão. Nhà tôi sát vách, sáng nào cũng nghe cậu Vàng sủa chào mặt trời. Vậy mà điều quan trọng nhất về lão thì tôi lại biết sau cùng, biết khi đã quá muộn rồi.”
- **Chuyển cảnh/nhịp:** crossfade/đổi shot theo thời lượng VO thật; hình không chạy trước giọng; lặng 0,35s giữa các VO, punchline để cuối hơi thở rồi mới lặng.

## Cảnh 03 — Hai suất, sòng phẳng

- **Mục đích/hook:** Setup hài hai suất cơm; punchline “sòng phẳng”, reaction ông giáo không có suất.
- **Bối cảnh neo / shot:** Góc thấp ngang chõng, hai bát cơm bằng nhau tiền cảnh, một bát có đầu cá, một bát muối vừng; lão và cậu hai phía cân xứng. Inset: hai bát cơm.
- **Nhân vật:** Ông giáo — người dẫn (nam, GM-1230); Lão Hạc (nam già, 224); Cậu Vàng (không thoại).
- **Thoại (VO):**
  - **VO-012 NGƯỜI DẪN — ông giáo (GM-1230)** [[kể] [cười nhẹ]]: “Nhà lão có hai suất cơm, sòng phẳng đến mức tôi phải bật cười. Hai cái bát đặt cạnh nhau trên chõng, một bát thì có đầu cá, còn một bát thì chỉ có muối vừng thôi. Nhìn thôi đã thấy ai mới là nhân vật chính trong nhà này rồi.”
  - **VO-013 NGƯỜI DẪN — ông giáo (GM-1230)** [[hỏi–đáp trong lời dẫn]]: “Tôi hỏi: sao cậu lại được phần ngon hơn cụ thế? Lão bảo: cậu thì trông nhà cả ngày, còn lão thì chỉ đi làm thuê thôi. Tôi hỏi tiếp: thế cụ làm gì cả ngày ạ? Lão nói: tôi thì trông cậu, phân công rõ ràng mà.”
  - **VO-014 Lão Hạc (224)** [[tỉnh bơ] [NHẤN: sòng phẳng]]: “Cậu một suất, tôi một suất. Thế là sòng phẳng rồi.”
  - **VO-015 NGƯỜI DẪN — ông giáo (GM-1230)** [[cười trong giọng] [xuống]]: “Cậu ngước nhìn tôi như hỏi: thế ông giáo có suất không? Không đâu. Ở nhà lão, khách quý đến mấy cũng không chen được vào biên chế hai miệng ăn đâu.”
- **Chuyển cảnh/nhịp:** crossfade/đổi shot theo thời lượng VO thật; hình không chạy trước giọng; lặng 0,35s giữa các VO, punchline để cuối hơi thở rồi mới lặng.

## Cảnh 04 — Phải phép với ai

- **Mục đích/hook:** Giải nghĩa chữ “cậu”: hài nhẹ chuyển sang cảm động, gieo động cơ con trai vắng mặt.
- **Bối cảnh neo / shot:** Tam giác thấp sân nắng, cậu trung tâm, lão trái, ông giáo phải; khoảng trống cạnh lão là chỗ của người con đi xa, không vẽ thêm người.
- **Nhân vật:** Ông giáo — người dẫn (nam, GM-1230); Lão Hạc (nam già, 224, thoại trích trong lời dẫn); Cậu Vàng (không thoại); con trai vắng mặt (nam trẻ, không thoại/không tên).
- **Thoại (VO):**
  - **VO-016 NGƯỜI DẪN — ông giáo (GM-1230)** [[thắc mắc]]: “Tôi vẫn thắc mắc vì sao lão lại gọi con chó là Cậu Vàng, trịnh trọng như gọi một người trong họ vậy. Lão bảo: nó là của con trai lão để lại, nên gọi cậu cho phải phép.”
  - **VO-017 NGƯỜI DẪN — ông giáo (GM-1230)** [[tỉnh bơ]]: “Tôi hỏi: phép với ai ạ? Lão đáp: với cậu chứ còn ai nữa, tỉnh bơ như chuyện hiển nhiên vậy. Tôi gật theo ngay, sợ mình lại thất lễ với cậu.”
  - **VO-018 NGƯỜI DẪN — ông giáo (GM-1230)** [[chậm] [ấm] [xuống]]: “Sau này tôi mới hiểu, chữ cậu lão gọi không phải để đùa đâu. Đó là cách một người cha gọi phần còn lại của con mình, cho căn nhà đỡ trống mà thôi.”
- **Chuyển cảnh/nhịp:** crossfade/đổi shot theo thời lượng VO thật; hình không chạy trước giọng; lặng 0,35s giữa các VO, punchline để cuối hơi thở rồi mới lặng.

## Cảnh 05 — Mặt ông hứa rồi

- **Mục đích/hook:** Hài vợ chồng: setup khuyên/hứa, pause trước punchline “mặt ông thì… hứa rồi chứ còn gì nữa”, giữ đủ từ nối thì…thì/nhưng/đâu/chứ.
- **Bối cảnh neo / shot:** Vợ tiền cảnh khâu vá nhìn mũi kim, ông giáo hậu cảnh đứng thừa, đèn dầu một phía; eyeline vợ không nhìn chồng mà vẫn bắt trúng, đó là subtext.
- **Nhân vật:** Ông giáo — người dẫn (nam, GM-1230); Vợ ông giáo (nữ trung niên, 128 Liên Hương, gọi chồng là “ông”, ông giáo gọi là “bà/vợ tôi”).
- **Thoại (VO):**
  - **VO-019 NGƯỜI DẪN — ông giáo (GM-1230)** [[kể] [tự giễu]]: “Ở nhà tôi thì lại khác. Vợ tôi chỉ cần nhìn mặt là biết tôi sắp sang nhà lão, và ngân sách nhà sắp thủng một lỗ vì lòng thương rồi. Bà hỏi: ông lại sang nhà lão Hạc đấy à? Tôi chống chế: tôi sang khuyên lão thôi mà.”
  - **VO-020 Vợ ông giáo (128)** [[tỉnh bơ] [ngắt 0,2s tại dấu …] [NHẤN: hứa rồi chứ còn gì nữa]]: “Khuyên thì được, nhưng đừng hứa giúp đấy nhé. Miệng ông thì chưa hứa đâu, nhưng cái mặt ông thì... hứa rồi chứ còn gì nữa.”
  - **VO-021 NGƯỜI DẪN — ông giáo (GM-1230)** [[cười trong giọng]]: “Tôi kêu: mặt tôi viết chữ à? Vợ tôi bảo: viết còn rõ hơn cả chữ ông dạy trên bảng ấy chứ. Ở nhà, người chấm bài cho tôi là vợ tôi, mà bà chấm thì gắt hơn cả tôi chấm học trò.”
  - **VO-022 NGƯỜI DẪN — ông giáo (GM-1230)** [[ấm] [cười nhẹ]]: “Vợ hỏi: thế mai ông có sang nữa không? Tôi đáp: sang chứ, mặt tôi hứa rồi mà. Bà chẳng cần xem sổ sách đâu, chỉ xem mặt tôi thôi là đủ rồi.”
- **Chuyển cảnh/nhịp:** crossfade/đổi shot theo thời lượng VO thật; hình không chạy trước giọng; lặng 0,35s giữa các VO, punchline để cuối hơi thở rồi mới lặng.

## Cảnh 06 — Ai trông cụ

- **Mục đích/hook:** Callback phân công: cậu trông lão, nỗi buồn cũng có người trực ca; hài tinh tế, ấm.
- **Bối cảnh neo / shot:** Qua nan rào, cậu nằm giữa hai người như trọng tài; lão và ông giáo hai phía, cậu là trục nối duy nhất trong khung. Badge: “Phân công rõ ràng”.
- **Nhân vật:** Ông giáo — người dẫn (nam, GM-1230); Lão Hạc (nam già, 224, thoại trích trong lời dẫn); Cậu Vàng (không thoại).
- **Thoại (VO):**
  - **VO-023 NGƯỜI DẪN — ông giáo (GM-1230)** [[ấm] [liệt kê có nhịp]]: “Có lần tôi hỏi: cụ trông cậu Vàng, thế ai trông cụ ạ? Lão cười: cậu trông tôi chứ còn ai nữa. Tôi buồn thì cậu nằm cạnh, tôi vui thì cậu chạy quanh sân, tôi ốm thì cậu nằm im, nhà cần yên thì cậu biết ngay.”
  - **VO-024 NGƯỜI DẪN — ông giáo (GM-1230)** [[tự giễu] [xuống nhẹ]]: “Nghe lão phân công, tôi bỗng thấy nhà mình mới là nơi thiếu tổ chức. Ở nhà lão, đến nỗi buồn cũng có người trực ca cơ mà. Còn nhà tôi thì một người phân công, một người nghe, mà người nghe ấy lại là tôi.”
- **Chuyển cảnh/nhịp:** crossfade/đổi shot theo thời lượng VO thật; hình không chạy trước giọng; lặng 0,35s giữa các VO, punchline để cuối hơi thở rồi mới lặng.

## Cảnh 07 — Cậu thuộc bài hơn cả lớp

- **Mục đích/hook:** Hài lớp học, sân khấu học trò: đứa hay hỏi là bé trai, thoại giao tiếp trực tiếp với thầy.
- **Bối cảnh neo / shot:** Cậu nằm ngoài hàng rào lớp học phơi nắng tai vểnh, trẻ con lén nhìn qua nan, ông giáo giả nghiêm tiền cảnh; eyeline cả lớp lệch về cậu, không về bảng.
- **Nhân vật:** Ông giáo — người dẫn (nam, GM-1230); Học trò đứa hay hỏi (bé trai, 238 Kiều Linh, gọi “thầy”); Cậu Vàng (không thoại).
- **Thoại (VO):**
  - **VO-025 NGƯỜI DẪN — ông giáo (GM-1230)** [[kể] [nhanh nhẹ]]: “Lớp học của tôi nằm sát sân nhà lão, nên cậu Vàng thành bạn học bất đắc dĩ của cả lớp. Tôi giảng bài, trẻ con nghe được nửa câu, còn nửa câu còn lại thì chúng ngó sang sân, nơi cậu nằm phơi nắng, tai vểnh lên như đang nghe giảng thật vậy.”
  - **VO-026 NGƯỜI DẪN — ông giáo (GM-1230)** [[nghiêm giả]]: “Tôi hỏi cả lớp: ai thuộc bài rồi nào? Cả lớp im. Chỉ có cậu sủa một tiếng, rõ ràng nhất. Đứa hay hỏi nhất lớp hỏi: cậu có phải học bài không thầy?”
  - **VO-027 Học trò (238)** [[hồn nhiên] [lên cuối]]: “Cậu có phải học bài không hả thầy?”
  - **VO-028 NGƯỜI DẪN — ông giáo (GM-1230)** [[cười trong giọng] [tự giễu]]: “Tôi đáp: cậu thuộc rồi, các em lo học đi. Sức hút của thầy giáo mà thua một cậu chó nằm ngủ thì đúng là toang, không cần cãi nữa. Cả lớp học bài, cậu thì học cách nằm yên, ấy thế mà đứa được thầy khen hôm ấy lại là đứa không cầm bút cơ đấy.”
- **Chuyển cảnh/nhịp:** crossfade/đổi shot theo thời lượng VO thật; hình không chạy trước giọng; lặng 0,35s giữa các VO, punchline để cuối hơi thở rồi mới lặng.

## Cảnh 08 — Đầu cá và lời mặc cả

- **Mục đích/hook:** Sân khấu người bán cá nam: hỏi–đáp giao tiếp thật, tươi tỉnh chợ sớm, lão gọi “chú” cấm “cô”; callback gói lá chuối/hai miệng ăn.
- **Bối cảnh neo / shot:** Sạp cá chợ sớm, người bán cá nam trung niên (neo LH-NEO-08) sau sạp, lão đếm tiền trong lòng bàn tay tiền cảnh, cậu ngồi ngoan chờ bên sạp; gói lá chuối buộc lạt là inset cuối cảnh.
- **Nhân vật:** Ông giáo — người dẫn (nam, GM-1230); Lão Hạc (nam già, 224, gọi người bán cá là “chú”); Người bán cá (NAM trung niên, 229 Khôi Nguyên tempo 1.10 tươi tỉnh, gọi lão là “cụ/cụ ạ”); Cậu Vàng (không thoại).
- **Thoại (VO):**
  - **VO-029 NGƯỜI DẪN — ông giáo (GM-1230)** [[kể] [chậm]]: “Chợ sớm hôm ấy, lão đếm tiền trong lòng bàn tay, đếm đi rồi lại đếm lại. Người bán cá nhìn lão, rồi nhìn cậu Vàng ngồi ngoan bên sạp, cười mà hỏi.”
  - **VO-030 Người bán cá (229)** [[tươi tỉnh] [rôm rả] [lên]]: “Cụ Hạc đấy à! Cụ lấy đầu cá này không ạ? Hôm nay tôi để rẻ cho cụ đấy nhé!”
  - **VO-031 Lão Hạc (224)** [[chậm] [ngắt 0,2s tại dấu …]]: “Ừ... để tôi đếm lại đã nhé. Bấy nhiêu này... đã đủ chưa hả chú?”
  - **VO-032 Người bán cá (229)** [[tươi tỉnh] [nhanh]]: “Đủ rồi cụ ạ, đủ rồi! Mà cụ mua cho cậu, hay là mua cho cụ thế ạ?”
  - **VO-033 Lão Hạc (224)** [[hiền] [ấm]]: “Mua cho cả nhà mà. Nhà tôi có hai miệng ăn cơ mà.”
  - **VO-034 Người bán cá (229)** [[tươi tỉnh] [trêu nhẹ]]: “Hai miệng ăn mà chỉ có một đầu cá thôi à? Thế thì chia sao hả cụ?”
  - **VO-035 Lão Hạc (224)** [[tỉnh bơ] [NHẤN: đầu cá thì của cậu]]: “Đầu cá thì của cậu. Còn tôi thì ăn muối vừng quen rồi.”
  - **VO-036 Người bán cá (229)** [[tươi tỉnh] [dặn dò]]: “Thế thì để tôi gói kỹ vào lá chuối cho cậu nhé! Cụ cầm chắc tay vào, mang về kẻo cậu ở nhà chờ lâu đấy!”
  - **VO-037 Lão Hạc (224)** [[ấm] [cười nhẹ]]: “Ừ, cảm ơn chú nhé. Cậu mà thấy gói lá chuối thì mừng lắm đấy.”
  - **VO-038 NGƯỜI DẪN — ông giáo (GM-1230)** [[kể] [chậm]]: “Người bán buộc sợi lạt thật chặt, gói kỹ như gói quà cưới vậy, rồi mới đưa tận tay cho lão.”
  - **VO-039 NGƯỜI DẪN — ông giáo (GM-1230)** [[chậm] [xuống] [ngắt lặng sau câu cuối]]: “Hai miệng ăn, một người một cậu, nghe thì như chuyện đùa vậy thôi. Chỉ có lão mới biết đó là cách lão giữ mình không cô độc. Ở chợ nghèo, sự tử tế thường được buộc bằng một sợi lạt rất chặt.”
- **Chuyển cảnh/nhịp:** crossfade/đổi shot theo thời lượng VO thật; hình không chạy trước giọng; lặng 0,35s giữa các VO, punchline để cuối hơi thở rồi mới lặng.

## QC mẫu LH-SCRIPT-24
- Thoại 39 dòng khớp nguyên văn LH-SCRIPT-23-TEST (chỉ đổi trình bày sang format mẫu + thêm thẻ diễn), người dẫn 25/39 = 64%.
- Xưng hô/giới tính rà theo bảng 12 nhân vật: bán cá nam gọi “chú” (VO-031, VO-037), không còn gọi “cô” (chữ “cô” còn lại chỉ trong “cô độc”); vợ gọi chồng “ông”; học trò bé trai gọi “thầy”; Binh Tư gọi “ông giáo ơi/ông ạ, cụ Hạc”.
- Từ nối giữ đủ: cặp đối thì…thì (VO-005, VO-009, VO-012, VO-020, VO-035), nhưng/vậy mà/đã/rồi/đâu/chứ/nhé/ạ/cơ mà rải đúng nhịp nói, không nhồi máy móc.
- MP3 mẫu LH-MP3-24 cảnh 01–08 tái dùng segment LH-MP3-23-TEST (text không đổi) + loudnorm 1 pass, đo lại −15,3 LUFS / TP −1,7 dB, 381,5s (6:22); chưa QC tai người độc lập, chờ owner nghe duyệt.
- Đã áp cho cảnh 09–94 thành LH-SCRIPT-26 + LH-MP3-26 gen lại; QC độc lập LH-QC-26 PASS, chờ owner duyệt toàn tập. Chưa đăng.
