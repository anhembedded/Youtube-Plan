# S-2 (Bản tiếng Việt, viết lại) — Cuộn tranh Nam tuần (`southern-tour-scrolls-2026`, `AMN-8`)

| Field | Value |
| :--- | :--- |
| Version | **1.4 (2026-11-17): chỉ đổi cột hình của `SC-13` và hàng `VA-26` của sổ tài nguyên theo [D-136](../../../../../Decisions/D-136_amn8-long-video-no-modern-taishan-photo.md); lời đọc và mã cảnh không đổi, vẫn KHÓA** · 1.3 (2026-11-17): bỏ năm cảnh loại C (cũ `SC-11`, `SC-25`, `SC-27`, `SC-30`, `SC-31`), sửa chỗ đứt mạch, đánh số lại liền (32 cảnh), KHÓA** · 1.2 (2026-11-17): đọc nguyên trang các nguồn** (bài NEH, trang Columbia, New World Encyclopedia; Britannica trả 403) và sửa theo đó: `SC-7`, `SC-23`, `SC-33`, `SC-34`; chi tiết ở [Facts.md](../Facts.md) F-62 đến F-67 · 1.1 (2026-11-17): **sửa theo bài review thứ ba** (rút phần Càn Long, giải thích Mãn Thanh, chính xác hóa Thái Sơn, viết lại phần kết thành một chuỗi bằng chứng dẫn tới một câu hỏi; **đánh số lại `SC-33` đến `SC-37`**: bản 1.0 chưa dùng ở đâu) · 1.0 (2026-11-17): **viết lại hoàn toàn**, theo yêu cầu của owner (chat 2026-11-17: xóa kịch bản cũ, viết lại theo bài review và tư tưởng đạo diễn: điều khiển trải nghiệm của người xem từ đầu đến cuối). Mọi bản cũ (0.1 đến 0.5, văn bản biên tập của owner, [D-107](../../../../../Decisions/D-107_amn8-southern-tour-owner-voice-text.md)) bị bỏ; còn trong lịch sử git (commit `ee4d842`). Mã cảnh bắt đầu lại từ `SC-1` |
| Status | **SCRIPT LOCKED (2026-11-17)**, owner: "khoá đi" (chat 2026-11-17). Mã cảnh `SC-1` đến `SC-32` là **cố định từ nay**: sửa nội dung thì nâng bản và ghi lý do, không đánh số lại; cảnh bỏ giữ mã, đánh dấu bỏ. Điều **chưa** làm trước khi khóa, và owner biết: chưa đọc to, chưa đo thời lượng thật, chưa rà soát hai thấu kính, nguồn độc lập cho phần chuyện kể còn thiếu (PB-30); xem mục 12 |
| Brief và dữ kiện | [Pilot-Brief.md](../Pilot-Brief.md), [Facts.md](../Facts.md) (F-01 đến F-67) |
| Giọng | Người kể dẫn người xem đi cùng, chỉ ra điều họ chưa để ý; không giảng. Quy tắc nguồn của kênh (`CH-16`): mọi dữ kiện truy về một dòng `F-nn`; điều diễn giải của học giả nêu kèm "một học giả"; phần suy ngẫm của người dẫn có nhãn ở mục 11 |
| Độ dài | 32 cảnh, 1041 chữ; ước tính **khoảng 8:48** (2,6 chữ mỗi giây cộng khoảng lặng và đoạn lia ghi ở cột hình; ước tính, chưa đo; trong khoảng 8 đến 15 phút của [D-114](../../../../../Decisions/D-114_amn8-video-durations-shorts-2min-long-8-to-15min.md)). |

## At a glance
| | |
| :--- | :--- |
| Trục tư tưởng | Quyền lực không chỉ làm nên lịch sử, nó còn quyết định lịch sử được nhớ như thế nào. Ba hướng tiếp cận hiện vật: lịch sử (chuyến đi), nghệ thuật (dựng lại một hành trình trên lụa), quyền lực và ký ức (hoàng đế muốn hậu thế thấy gì). **Chọn hướng thứ ba làm trục; hai hướng đầu dùng để chứng minh và mở rộng nó** |
| Người xem đi qua | Kinh ngạc, khám phá, nghi ngờ, tái diễn giải, vỡ ra (mục 1) |
| Chờ | Nghiên cứu hình và storyboard cho bản đã khóa; chưa có `SND-nn` cho bản này (hai bản cũ lỗi thời, xem [Storyboard.md](../Storyboard.md), [Sound-Design.md](../Sound-Design.md)); nguồn độc lập cho phần chuyện kể (PB-30); lời kêu gọi cuối cho video dài (`Follow` hay `Subscribe`, owner chưa quyết) |
| Tiếp theo | Nghiên cứu hình → storyboard (Cổng 2) → giọng → dựng nháp (kèm phép thử cắt Càn Long, [Director-Blueprint.md](../Director-Blueprint.md) mục 9) → dựng cuối và kiểm |

## 1. Tư tưởng đạo diễn

**Nguyên tắc:** nghiên cứu cho biết ta biết gì; viết cho biết nói gì; đạo diễn quyết định người xem trải nghiệm gì. Sau mỗi chương, người xem phải nhìn thấy điều chưa từng thấy, đổi cách hiểu một điều, và có lý do để xem tiếp.

### 1.1. Năm giai đoạn trải nghiệm
| Giai đoạn | Mốc ước tính | Người xem thấy điều gì mới | Cách hiểu đổi thế nào | Vì sao xem tiếp |
| :--- | :--- | :--- | :--- | :--- |
| 1. Kinh ngạc (`SC-1` đến `SC-5`) | 0:00–0:49 | Một chiếc lọng vàng nhỏ trong cảnh đông đúc; rồi cả cuộn lụa gần 14 m kéo ra | Đây không phải một bức tranh, mà là một dải lụa dài | Ai dưới lọng, và hoàng đế muốn ta thấy gì |
| 2. Khám phá (`SC-6` đến `SC-14`) | 0:49–3:36 | Cả chuyến đi dài hơn hai nghìn dặm, cuộn lụa chỉ giữ ba mươi dặm; đi dọc cuộn từ tường thành tới Thái Sơn | Tranh không ghi lại hết; nó chọn | Vì sao khép lại ở Thái Sơn khi vua không tế núi |
| 3. Nghi ngờ (`SC-15` đến `SC-23`) | 3:36–5:42 | Người vẽ chính không đi cùng đoàn; bản nháp được vua duyệt trước khi có lụa; bộ tranh cất trong kho | Bản ghi chép hóa ra là một sự dựng lại có kiểm soát | Dựng cho ai xem, nếu hầu như không ai được thấy |
| 4. Tái diễn giải (`SC-24` đến `SC-27`) | 5:42–7:16 | Chiếc lọng vàng, cổng thành, cầu đá, đoàn kỵ mã quay lại ở hai cuộn của Càn Long, hơn bảy mươi năm sau | Đây là một ngôn ngữ hình ảnh, không phải một lần ngẫu nhiên | Điều đó nói gì về quyền lực |
| 5. Vỡ ra (`SC-28` đến `SC-32`) | 7:16–8:48 | Mỗi lựa chọn (ba mươi dặm, một chiếc lọng, một ngọn núi) hiện ra cùng lúc | Điều quan trọng không nằm ở nơi hoàng đế đi qua mà ở cách ông được kể lại | Câu hỏi mở: điều gì bị bỏ ngoài mép lụa |

### 1.2. Trọng lượng của từng thành phần
| Thành phần | Vai trò trong phim | Quyết định |
| :--- | :--- | :--- |
| Chiếc lọng vàng | Hình ảnh chủ đạo, tạo tò mò; quay lại bốn lần (SC-1, SC-25, SC-27, SC-29) | Là motif, được dùng làm luận điểm ở `SC-27` |
| Chuyến tuần du | Bối cảnh lịch sử | Đọc ít tên, bản đồ làm phần còn lại |
| Hành trình trên lụa | Trải nghiệm thị giác | Phần dài nhất của cú lia, ít lời |
| Họa sĩ chưa từng đi theo chuyến đi | Phát hiện tạo bước ngoặt | Cao trào đầu tiên (giai đoạn 3) |
| Tranh Càn Long | Mở rộng góc nhìn, xác lập mô thức | So sánh bằng hình, không bằng số |
| Lịch sử được lựa chọn để ghi nhớ | Luận điểm cuối | Giai đoạn 5; câu mở cuối cùng |
| Kích thước, chất liệu, niên đại, sưu tập, mua lại | Thông tin tra cứu | **Không chiếm thời lượng ở đầu phim**: chỉ nằm trong thẻ chữ trên hình; hai chi tiết nhỏ (gần mười bốn mét, vào Metropolitan năm 1979) được đọc đúng lúc cần |

**Đã bỏ khỏi lời đọc so với kịch bản cũ, bản 1.0 và bản 1.1 (bản 1.3 bỏ thêm năm cảnh loại C, mục 10 của Blueprint: liệt kê vật khi lia cuộn, Met mua năm 1979 và lai lịch, quan hệ ông cháu, thuyền ngự, cuộn bốn toàn nước):** chiều dài cuộn bốn và cuộn sáu, năm mua của hai cuộn Càn Long, Castiglione, chiều cao 68 cm, tên các thành phố ngoài Đại Vận Hà (nằm trên bản đồ), tên Từ Dương và dịp mừng thọ (chuyển sang thẻ chữ), câu hỏi về chiếc thuyền ngự (chuyển sang thẻ chữ). Còn trong `Facts.md` nếu cần cho phần mô tả hoặc thẻ chữ.

### 1.3. Chỗ hình ảnh làm việc mà lời không làm được
- `SC-8`: bản đồ cả chuyến đi, rồi ba mươi dặm sáng lên và khớp với dải lụa: người xem tự thấy cuộn lụa chỉ là một mảnh.
- `SC-16`, `SC-17`: tuyến đi chạy một mình trên bản đồ, không có dấu người vẽ; rồi bản đồ chồng lên các cảnh trong tranh.
- `SC-26`: câu "ta đã thấy cả ba ở Tế Nam" đi kèm một nhát cắt nhanh về `VA-03`, để người xem nhận ra bằng mắt trước khi nghe.
- `SC-27`: ba khung cạnh nhau, chỉ chiếc lọng sáng lên.
- `SC-29`: ba cú cắt (bản đồ, chiếc lọng, Thái Sơn) làm bằng chứng cho kết luận; `SC-31` và `SC-32`: ba giây im lặng giữa câu hỏi cuối và câu "mép lụa".

## 3a. Bảng tên riêng và thuật ngữ
| Gốc | Dạng trong lời đọc | Dạng trên hình | Cơ sở | Ghi chú |
| :--- | :--- | :--- | :--- | :--- |
| Kangxi (康熙) | Khang Hy | KANGXI · KHANG HY | Hán-Việt quen dùng cho vua nhà Thanh (bậc 2 của `vi-rules`); hai nguồn tiếng Việt và hvdic chưa dẫn ở bản 0.1 | chưa chắc: cần kiểm |
| Qianlong (乾隆) | Càn Long | QIANLONG · CÀN LONG | như trên | chưa chắc: cần kiểm |
| Wang Hui (王翬) | Vương Huy | WANG HUI · VƯƠNG HUY | Hán-Việt của tên người Trung Quốc thời Thanh (bậc 2); chữ 翬 có nhiều cách đọc, cần kiểm hvdic | chưa chắc: cần kiểm |
| Xu Yang (徐揚) | Từ Dương | XU YANG · TỪ DƯƠNG | Hán-Việt (bậc 2) | chưa chắc: cần kiểm |
| Ji'nan (濟南) | Tế Nam | JI'NAN · TẾ NAM | Hán-Việt của tên thành phố (bậc 2) | thủ phủ tỉnh Sơn Đông (`F-16`) |
| Shandong | Sơn Đông | SHANDONG · SƠN ĐÔNG | Tên tỉnh Trung Quốc quen dùng | |
| Mount Tai (泰山) | Thái Sơn (cả trong lời đọc và trên hình; owner 2026-11-15: không nói "núi Thái") | MOUNT TAI · THÁI SƠN | Hán-Việt quen dùng | chưa chắc: cần kiểm |
| Feng Shan (封禪) | phong thiện (lễ tế trời ở đỉnh núi và tế đất ở chân núi) | PHONG THIỆN · FENG SHAN | Hán-Việt quen dùng trong sử Việt-Trung | chưa chắc: cần kiểm; nguồn F-63 |
| Maxwell K. Hearn | Maxwell Hearn (đọc nguyên tên), giám tuyển của Bảo tàng Metropolitan | MAXWELL K. HEARN | Tên người, giữ nguyên chữ | thử giọng |
| Beijing | Bắc Kinh | BẮC KINH | Tên quen dùng | |
| Grand Canal | Đại Vận Hà | GRAND CANAL · ĐẠI VẬN HÀ | Hán-Việt quen dùng | |
| Yellow River / Yangzi River | Hoàng Hà / Trường Giang | HOÀNG HÀ / TRƯỜNG GIANG | Tên quen dùng | |
| Yangzhou, Nanjing, Suzhou, Hangzhou | Dương Châu, Nam Kinh, Tô Châu, Hàng Châu | như lời đọc | Tên quen dùng | |
| Manchu | người Mãn | | Tên quen dùng | `F-12` |
| The Metropolitan Museum of Art | Bảo tàng Metropolitan | THE METROPOLITAN MUSEUM OF ART | Như video 07 (`Mê-trô-pô-li-tần`, thử giọng) | |
| HUMANITIES (NEH) | tạp chí Humanities của Hoa Kỳ | HUMANITIES, NEH (2009) | NEH là cơ quan nhân văn của chính phủ Mỹ; tên tiếng Việt chuẩn chưa tìm | chưa chắc: không viết tắt trong lời đọc |
| Columbia University | Đại học Columbia | COLUMBIA UNIVERSITY | Tên quen dùng | |
| New York | New York (đọc nguyên tên) | NEW YORK | Tên thành phố quen dùng, giữ nguyên | |
| mile | dặm Anh | MILES | Đơn vị của bài gốc, kèm cây số | `F-40` |

## 2. Script (audio and video)
Mốc là **ước tính**, không phải số đo. Tầng: S = nhìn thấy, C = bối cảnh, I = điều đáng nhớ, A = lời kết.

| SC | Mốc | Lời đọc (tiếng Việt) | Hình và chữ trên màn hình | F |
| :--- | :--- | :--- | :--- | :--- |
| SC-1 (S) | 0:00–0:05 | Ai đang đứng dưới chiếc lọng vàng này? | [FX-01] `VA-03` mở bằng cận cảnh chiếc lọng vàng trên nền tối dần; dòng nguồn ảnh Met | F-42, F-52 |
| SC-2 (S) | 0:05–0:15 | Giữa cổng thành, cây cầu đá và đoàn kỵ mã đông đúc, chiếc lọng là nơi ánh mắt ta dừng lại. | [FX-02] `VA-03` lùi ra, lia nhanh qua cổng, cầu, đoàn người rồi dừng ở chiếc lọng | F-52; chưa nguồn (a) |
| SC-3 (C) | 0:15–0:27 | Theo tạp chí Humanities của Hoa Kỳ, dưới chiếc lọng ấy là hoàng đế Khang Hy, trong chuyến tuần phương Nam năm một nghìn sáu trăm tám mươi chín. | giữ `VA-03`; chữ `KANGXI · KHANG HY`; thẻ nguồn `Meredith Hindley, Humanities (NEH, 2009)` | F-40, F-42 |
| SC-4 (S) | 0:27–0:40 | Nhưng chiếc lọng chỉ là một chi tiết nhỏ. Cuộn lụa này dài gần mười bốn mét. | [FX-09] `VA-01` kéo lùi từ chiếc lọng ra toàn cuộn; thước dài 13,9 m (đồ họa kit tự vẽ, `Original graphic`); thẻ nhỏ `The Metropolitan Museum of Art · 1979.5a–d` (không đọc thành lời) | F-01 |
| SC-5 (I) | 0:40–0:49 | Và khi mở nó ra, ta sẽ thấy một chuyến đi được kể lại theo một cách rất khác. | `VA-01` sáng ở đầu cuộn (mép phải); tiêu đề `NAM TUẦN ĐỒ` hiện nhỏ rồi tắt | chưa nguồn (b) |
| SC-6 (C) | 0:49–1:12 | Năm một nghìn sáu trăm tám mươi chín, đoàn xa giá rời Bắc Kinh và đi xuống phía nam suốt bảy mươi hai ngày. Xuôi theo Đại Vận Hà, vượt Hoàng Hà, băng qua Trường Giang, tới những thành phố vùng hạ lưu. Hơn hai nghìn dặm, theo bài viết trên Humanities. | [FX-07] bản đồ tuyến `VA-05` (tám bước) vẽ theo nhịp lời; tên Dương Châu, Nam Kinh, Tô Châu, Hàng Châu chỉ hiện trên bản đồ, không đọc; chữ `Original graphic` | F-10, F-11, F-40 |
| SC-7 (C) | 1:12–1:30 | Khang Hy là một hoàng đế người Mãn, cai trị Trung Hoa. Bài viết ấy cho biết, qua những chuyến tuần phương Nam, ông muốn cai trị không như một kẻ chinh phục người Mãn, mà như một vị vua Trung Hoa truyền thống. | giữ bản đồ; thẻ nguồn `Meredith Hindley, Humanities (NEH, 2009)` | F-62, F-65 |
| SC-8 (I) | 1:30–1:48 | Nhưng đây là điều khiến ta chững lại. Cả chuyến đi dài hơn hai nghìn dặm. Cuộn lụa trước mắt ta chỉ giữ lại ba mươi dặm của nó. Từ Tế Nam tới Thái Sơn. | bản đồ phóng vào đoạn Tế Nam tới Thái Sơn, phần còn lại mờ đi; rồi ghép khớp với toàn cuộn `VA-01` (cả hai cùng sáng lên) | F-16, F-40, F-42 |
| SC-9 (S) | 1:48–2:05 | Cuộn tranh mở từ bên phải. Trang đề chữ Hán hiện ra trước. Rồi đến tường thành Tế Nam, với cổng thành, cầu đá, đoàn kỵ mã, nơi một ngày hành trình của nhà vua vừa bắt đầu. | [FX-02] `VA-01` lia từ mép phải; chữ Hán không dịch (`F-54`) | F-16, F-54, F-55 |
| SC-10 (S) | 2:05–2:39 | Ở đây, ta không nhìn cả hành trình cùng một lúc. Thành phố hiện ra, rồi lùi lại. Đường đi mở dần, và ta chỉ biết điều gì chờ phía trước khi đoạn lụa kế tiếp được mở ra. | `VA-01` lia dài, chậm, nhạc nền dâng nhẹ; mini map FX-23 chạy theo; đi qua làng mạc, ruộng đồng, cầu bắc qua sông (không đọc thành lời) | chưa nguồn (c) |
| SC-11 (S) | 2:39–2:45 | Rồi ở phía xa, một ngọn núi. | `VA-01` lia tới `VA-02`; đỉnh núi hiện dần; nhạc nền hạ xuống | F-16 |
| SC-12 (C) | 2:45–3:06 | Đó là Thái Sơn. Trong lịch sử Trung Hoa, nó gắn với những nghi lễ phong thiện, nơi các vua tế trời đất và tuyên bố quyền cai trị chính đáng. Dự án nghiên cứu của Metropolitan và Đại học Columbia kể rằng cuộn tranh khép lại ở chính nơi này. | `VA-02` giữ; thẻ chữ `PHONG THIỆN · FENG SHAN` (giải nghĩa ngắn); thẻ nguồn `Dự án Metropolitan–Columbia` | F-16, F-63 |
| SC-13 (S) | 3:06–3:21 | Chùa chiền. Những cổng nhiều lớp. Đường mòn uốn quanh sườn núi. Dưới chân núi, một nhóm người đứng quanh một chiếc bàn. | `VA-30` (Thái Sơn nét cao, cắt bỏ viền và thang màu) giữ chậm, đẩy vào chùa, cổng nhiều lớp và nhóm người quanh bàn; không có ảnh hiện nay (D-136) | F-53; chưa nguồn (e) |
| SC-14 (I) | 3:21–3:36 | Nhưng có một điều lạ. Theo dự án ấy, Khang Hy không thực hiện nghi lễ tế ở Thái Sơn. Vậy vì sao cuộn tranh vẫn khép lại ở đó? | `VA-02` giữ một mình; nhạc nền ngừng ở chữ "không" | F-17 |
| SC-15 (C) | 3:36–3:43 | Để trả lời, ta phải hỏi một câu khác. Ai đã vẽ cuộn tranh này? | `VA-07` nét bút người và ngựa, phóng chậm | — |
| SC-16 (S) | 3:43–4:00 | Người đứng đầu công việc là họa gia Vương Huy, do chính Khang Hy chọn, để vẽ một bộ mười hai cuộn. Nhưng theo bài viết trên Humanities, ông không đi cùng đoàn xa giá. | bản đồ `VA-05`: tuyến đi chạy một mình, không có dấu người vẽ; `VA-11` trang phong cảnh của Vương Huy (1692) hiện nhỏ; chữ `WANG HUI · VƯƠNG HUY` | F-13, F-37, F-43 |
| SC-17 (S) | 4:00–4:19 | Những nơi ta vừa đi qua trên lụa không phải những gì Vương Huy trực tiếp chứng kiến trong chuyến tuần du ấy. Ông dựng lại chúng từ nhật ký triều đình, bản đồ và lời kể của những người đã đi. | bản đồ chồng lên các cảnh cuộn (`VA-03`, `VA-02`) rồi mờ đi; thẻ nguồn `Humanities (NEH, 2009)` | F-41, F-43 |
| SC-18 (C) | 4:19–4:37 | Công việc kéo dài khoảng tám năm. Trước hết là những bản vẽ cỡ thật trên giấy, bằng mực và màu nhạt, trình lên hoàng đế. Chỉ khi nhà vua duyệt, lụa và màu khoáng mới được cấp để vẽ bản chính. | [FX-07] sơ đồ ba bước tự vẽ `VA-06` (giấy và mực, duyệt, lụa và màu); chữ `Original graphic` | F-13, F-15 |
| SC-19 (I) | 4:37–4:44 | Ở đây, màu sắc đến sau sự đồng ý. | `VA-07` phóng vào lớp màu khoáng và nét mực; im lặng một nhịp | chưa nguồn (f) |
| SC-20 (C) | 4:44–4:58 | Và cái tên Vương Huy không phải cả câu chuyện. Một học giả cho rằng phần lớn bộ tranh do cả một đội họa sư vẽ. Tên của họ, các nguồn không nêu. | `VA-07` nét vẽ người và núi; thẻ `A scholar writes` | F-04, F-14 |
| SC-21 (I) | 4:58–5:09 | Càng nhìn kỹ, cuộn tranh càng giống một sự dựng lại có kiểm soát, hơn là một bản ghi chép. | `VA-03` chậm; nhạc nền hạ thấp | chưa nguồn (g) |
| SC-22 (C) | 5:09–5:31 | Vậy nó được dựng cho ai xem? Theo dự án ấy, bộ tranh không được trưng bày cho công chúng. Rất có thể ngay trong triều cũng chỉ có ít người được xem. Nó được cất trong một kho dành cho bản đồ và chân dung hoàng đế. | `VA-04` tối dần tới đen; không chữ thêm | F-19, F-66 |
| SC-23 (I) | 5:31–5:42 | Một bộ tranh làm suốt tám năm lại nằm ngoài tầm mắt của phần lớn người đương thời. | đen; nhạc nền một nốt | F-13, F-19; chưa nguồn (h) |
| SC-24 (S) | 5:42–6:00 | Ngày nay, cuộn tranh nằm ở Bảo tàng Metropolitan, New York. Và nó không nằm một mình. Cùng nơi ấy còn hai cuộn nữa, thuộc một bộ tranh khác, của cháu nội Khang Hy, hoàng đế Càn Long. | `VA-04` hộp sơn mài hiện từ bóng tối; rồi ba dải cuộn (`VA-01`, `VA-09`, `VA-12`) xuất hiện cạnh nhau; thang `VA-08b`: 1698, 1770 (`72 năm`); thẻ chữ `1979.5a–d · 1984.16a–c · 1988.350a–d`, `QIANLONG · CÀN LONG`, `XU YANG · TỪ DƯƠNG chỉ đạo, 1770, dâng mừng thọ 60 tuổi` (không đọc thành lời) | F-01, F-30, F-31, F-34, F-36, F-61 |
| SC-25 (S) | 6:00–6:27 | Mở cuộn thứ nhất ra, ta lại thấy một chiếc lọng vàng. Lần này nó đứng bên mép nước. Dưới lọng, một người áo xanh đưa tay về phía trước. Quanh ông, những người áo vàng đứng thành nhóm. Ở mép nước, một người quỳ. Các nguồn không nêu tên ông. | [FX-02] `VA-09` bắt đầu bằng chiếc lọng, đẩy nhẹ sang người quỳ; dòng nguồn ảnh Met | F-02, F-56; chưa nguồn (j) |
| SC-26 (S) | 6:27–6:51 | Cuộn thứ hai đưa ta vào một thành phố dọc Đại Vận Hà. Một cổng thành có lầu cao. Một cây cầu đá vòm cong. Một đoàn kỵ mã tiến vào cổng. Cổng thành. Cầu đá. Đoàn kỵ mã. Ta đã thấy cả ba ở Tế Nam. | [FX-02] `VA-12` lia theo thứ tự lời; ở câu cuối cắt nhanh về `VA-03` rồi trở lại `VA-12` | F-03, F-52, F-58 |
| SC-27 (I) | 6:51–7:16 | Hoàng đế đã đổi. Họa sĩ đã đổi. Nhưng chiếc lọng vàng vẫn ở đó. Trên tường thành. Bên mép nước. Giữa đoàn người đang tiến vào cổng. Những khung cảnh khác nhau, nhưng dường như đang kể lại cùng một câu chuyện. | [FX-06] ba khung cạnh nhau (`VA-03`, `VA-09`, `VA-12`); lần lượt chỉ chiếc lọng sáng lên theo lời, các phần còn lại mờ đi | F-52, F-56, F-58, F-61; chưa nguồn (m) |
| SC-28 (I) | 7:16–7:38 | Theo Maxwell Hearn, giám tuyển của Bảo tàng Metropolitan, những cuộn tranh này nhấn mạnh các khoảnh khắc nghi lễ để dựng hình ảnh một vị vua Trung Hoa lý tưởng. Và chuyến thăm Thái Sơn, theo ông, là cách tuyên bố công khai Khang Hy muốn làm loại vua nào. | `VA-02` giữ chậm; thẻ nguồn `Maxwell K. Hearn, dự án Metropolitan–Columbia` | F-12, F-17, F-67 |
| SC-29 (I) | 7:38–8:06 | Nhìn lại, ta thấy cả một hành trình dài hơn hai nghìn dặm, nhưng chỉ ba mươi dặm được giữ lại trên lụa. Một đoàn người đông đúc, nhưng chiếc lọng vàng vẫn kéo ánh mắt ta về phía hoàng đế. Một ngọn núi được chọn để khép lại câu chuyện, dù Khang Hy không thực hiện lễ tế ở đó. | ba cú cắt nối nhau theo lời: bản đồ (ba mươi dặm sáng), `VA-03` (chiếc lọng), `VA-02` (Thái Sơn) | F-17, F-40, F-42, F-52, F-64; chưa nguồn (o) |
| SC-30 (I) | 8:06–8:24 | Có lẽ những cuộn tranh này không chỉ ghi lại nơi các vị hoàng đế đã đi qua. Chúng còn cho ta thấy triều đình muốn hậu thế nhớ những chuyến đi ấy như thế nào. | `VA-01` toàn cuộn, im lặng một nhịp; nhạc nền dâng | chưa nguồn (p) |
| SC-31 (A) | 8:24–8:39 | Vậy khi nhìn vào một cuộn tranh như thế này, ta đang nhìn thấy lịch sử đã diễn ra, hay lịch sử được lựa chọn để lưu truyền? | [FX-09] `VA-01` kéo lùi tới khi cả cuộn nằm gọn trong khung; câu hiện chậm (CH-12); im lặng 3 giây sau câu | chưa nguồn (q) |
| SC-32 (A) | 8:39–8:48 | Và điều gì đã bị bỏ lại bên ngoài mép lụa? | mép cuộn lụa chiếm cả khung, rồi tối; [FX-10] thẻ hồ sơ bảo tàng hai lớp giữ bốn giây (`CH-9`); dòng `Research & editorial: Objects of Asia · Narration: AI voice`; không có lời kêu gọi bằng giọng | — |

## 3. Ghi chú giọng
- Bình tĩnh, chậm; mỗi dòng một hơi, dừng lâu ở các dòng một hai chữ. Thử trước cách đọc `Khang Hy`, `Càn Long`, `Vương Huy`, `Từ Dương`, `Tế Nam`, `Thái Sơn`, `Metropolitan`, `Humanities`.
- Hai chỗ cần khoảng lặng thật: giữa `SC-31` và `SC-32` (ba giây), và sau `SC-14`.
- Giọng AI kênh hay giọng owner chưa quyết (`D-048`).
- Nhạc nền theo mức chuẩn (D-135: 18 dB dưới giọng) và nhạc kết thúc bắt buộc (D-117); tín hiệu `SND-nn` làm lại sau khi owner gạch kịch bản.

## 4. Khối văn bản tạo giọng đọc (tiếng Việt)
- Kiểm thẻ: `python3 .github/scripts/strip_voice_tags.py Docs/Niches/AMN-8_Museum-Object-Stories/Videos/southern-tour-scrolls-2026/vi/S2_script_vi.md --markdown --check`.

```text
Ai đang đứng dưới chiếc lọng vàng này?

Giữa cổng thành, cây cầu đá và đoàn kỵ mã đông đúc, chiếc lọng là nơi ánh mắt ta dừng lại.

Theo tạp chí Humanities của Hoa Kỳ, dưới chiếc lọng ấy là hoàng đế Khang Hy, trong chuyến tuần phương Nam năm một nghìn sáu trăm tám mươi chín.

Nhưng chiếc lọng chỉ là một chi tiết nhỏ.
Cuộn lụa này dài gần mười bốn mét.

Và khi mở nó ra, ta sẽ thấy một chuyến đi được kể lại theo một cách rất khác.

Năm một nghìn sáu trăm tám mươi chín, đoàn xa giá rời Bắc Kinh và đi xuống phía nam suốt bảy mươi hai ngày.
Xuôi theo Đại Vận Hà, vượt Hoàng Hà, băng qua Trường Giang, tới những thành phố vùng hạ lưu.
Hơn hai nghìn dặm, theo bài viết trên Humanities.

Khang Hy là một hoàng đế người Mãn, cai trị Trung Hoa.
Bài viết ấy cho biết, qua những chuyến tuần phương Nam, ông muốn cai trị không như một kẻ chinh phục người Mãn, mà như một vị vua Trung Hoa truyền thống.

Nhưng đây là điều khiến ta chững lại.
Cả chuyến đi dài hơn hai nghìn dặm.
Cuộn lụa trước mắt ta chỉ giữ lại ba mươi dặm của nó.
Từ Tế Nam tới Thái Sơn.

Cuộn tranh mở từ bên phải.
Trang đề chữ Hán hiện ra trước.
Rồi đến tường thành Tế Nam, với cổng thành, cầu đá, đoàn kỵ mã, nơi một ngày hành trình của nhà vua vừa bắt đầu.

Ở đây, ta không nhìn cả hành trình cùng một lúc.
Thành phố hiện ra, rồi lùi lại.
Đường đi mở dần, và ta chỉ biết điều gì chờ phía trước khi đoạn lụa kế tiếp được mở ra.

Rồi ở phía xa, một ngọn núi.

Đó là Thái Sơn.
Trong lịch sử Trung Hoa, nó gắn với những nghi lễ phong thiện, nơi các vua tế trời đất và tuyên bố quyền cai trị chính đáng.
Dự án nghiên cứu của Metropolitan và Đại học Columbia kể rằng cuộn tranh khép lại ở chính nơi này.

Chùa chiền.
Những cổng nhiều lớp.
Đường mòn uốn quanh sườn núi.
Dưới chân núi, một nhóm người đứng quanh một chiếc bàn.

Nhưng có một điều lạ.
Theo dự án ấy, Khang Hy không thực hiện nghi lễ tế ở Thái Sơn.
Vậy vì sao cuộn tranh vẫn khép lại ở đó?

Để trả lời, ta phải hỏi một câu khác.
Ai đã vẽ cuộn tranh này?

Người đứng đầu công việc là họa gia Vương Huy, do chính Khang Hy chọn, để vẽ một bộ mười hai cuộn.
Nhưng theo bài viết trên Humanities, ông không đi cùng đoàn xa giá.

Những nơi ta vừa đi qua trên lụa không phải những gì Vương Huy trực tiếp chứng kiến trong chuyến tuần du ấy.
Ông dựng lại chúng từ nhật ký triều đình, bản đồ và lời kể của những người đã đi.

Công việc kéo dài khoảng tám năm.
Trước hết là những bản vẽ cỡ thật trên giấy, bằng mực và màu nhạt, trình lên hoàng đế.
Chỉ khi nhà vua duyệt, lụa và màu khoáng mới được cấp để vẽ bản chính.

Ở đây, màu sắc đến sau sự đồng ý.

Và cái tên Vương Huy không phải cả câu chuyện.
Một học giả cho rằng phần lớn bộ tranh do cả một đội họa sư vẽ.
Tên của họ, các nguồn không nêu.

Càng nhìn kỹ, cuộn tranh càng giống một sự dựng lại có kiểm soát, hơn là một bản ghi chép.

Vậy nó được dựng cho ai xem?
Theo dự án ấy, bộ tranh không được trưng bày cho công chúng.
Rất có thể ngay trong triều cũng chỉ có ít người được xem.
Nó được cất trong một kho dành cho bản đồ và chân dung hoàng đế.

Một bộ tranh làm suốt tám năm lại nằm ngoài tầm mắt của phần lớn người đương thời.

Ngày nay, cuộn tranh nằm ở Bảo tàng Metropolitan, New York.
Và nó không nằm một mình.
Cùng nơi ấy còn hai cuộn nữa, thuộc một bộ tranh khác, của cháu nội Khang Hy, hoàng đế Càn Long.

Mở cuộn thứ nhất ra, ta lại thấy một chiếc lọng vàng.
Lần này nó đứng bên mép nước.
Dưới lọng, một người áo xanh đưa tay về phía trước.
Quanh ông, những người áo vàng đứng thành nhóm.
Ở mép nước, một người quỳ.
Các nguồn không nêu tên ông.

Cuộn thứ hai đưa ta vào một thành phố dọc Đại Vận Hà.
Một cổng thành có lầu cao.
Một cây cầu đá vòm cong.
Một đoàn kỵ mã tiến vào cổng.
Cổng thành. Cầu đá. Đoàn kỵ mã.
Ta đã thấy cả ba ở Tế Nam.

Hoàng đế đã đổi.
Họa sĩ đã đổi.
Nhưng chiếc lọng vàng vẫn ở đó.
Trên tường thành.
Bên mép nước.
Giữa đoàn người đang tiến vào cổng.
Những khung cảnh khác nhau, nhưng dường như đang kể lại cùng một câu chuyện.

Theo Maxwell Hearn, giám tuyển của Bảo tàng Metropolitan, những cuộn tranh này nhấn mạnh các khoảnh khắc nghi lễ để dựng hình ảnh một vị vua Trung Hoa lý tưởng.
Và chuyến thăm Thái Sơn, theo ông, là cách tuyên bố công khai Khang Hy muốn làm loại vua nào.

Nhìn lại, ta thấy cả một hành trình dài hơn hai nghìn dặm, nhưng chỉ ba mươi dặm được giữ lại trên lụa.
Một đoàn người đông đúc, nhưng chiếc lọng vàng vẫn kéo ánh mắt ta về phía hoàng đế.
Một ngọn núi được chọn để khép lại câu chuyện, dù Khang Hy không thực hiện lễ tế ở đó.

Có lẽ những cuộn tranh này không chỉ ghi lại nơi các vị hoàng đế đã đi qua.
Chúng còn cho ta thấy triều đình muốn hậu thế nhớ những chuyến đi ấy như thế nào.

Vậy khi nhìn vào một cuộn tranh như thế này, ta đang nhìn thấy lịch sử đã diễn ra, hay lịch sử được lựa chọn để lưu truyền?

Và điều gì đã bị bỏ lại bên ngoài mép lụa?
```

## 5. Chữ trên hình
Chữ tiếng Anh ở cột hình giữ nguyên trong bản dựng tiếng Việt, kèm tên Hán-Việt (bảng ở mục 1); font `Be Vietnam Pro`, chữ trơn nhỏ không hộp (`D-121`); một dòng nguồn ảnh trên mọi hình (`PB-35`); chữ `A scholar writes` đi kèm mọi câu diễn giải của học giả (F-12, F-14, F-17).

## 6. Sound
Làm lại sau khi owner gạch kịch bản; [Sound-Design.md](../Sound-Design.md) hiện là của kịch bản cũ.

## 7. Assets
| ID | Tài nguyên | Nguồn, giấy phép | Trạng thái |
| :--- | :--- | :--- | :--- |
| VA-01 | Cuộn ba toàn cuộn, nửa độ phân giải 28.125 × 1.429 px | Met `1979.5a–d`, miền công cộng (SRC-402) | Có trong `images/` |
| VA-02 | Cuộn ba, cảnh Thái Sơn, 3001 × 1372 px | Met, miền công cộng | Có |
| VA-03 | Cuộn ba, chi tiết tường thành Tế Nam, 4000 × 3000 px | Met, miền công cộng | Có |
| VA-04 | Cuộn ba cuộn lại cạnh hộp sơn mài | Met, miền công cộng | Có |
| VA-05 | Bản đồ tuyến 1689, tám bước hiện dần (`VA-05_map-route-1689_step0` đến `step7`): bờ biển và hai sông, bảy thành phố, tuyến nối nét đứt, không biên giới (tự vẽ, `Original graphic`; kiểu nhãn bảo tàng, PRO-003) | Tự làm bằng `museum_plates.py` từ Natural Earth (miền công cộng, SRC-179, D-022) | Có |
| VA-06 | Sơ đồ ba bước, ba bước hiện dần (`VA-06_process-plates_step1` đến `step3`), ghép từ `VA-23`, `VA-15`, `VA-07` | Tự làm bằng `museum_plates.py`; hình thành phần từ Met, miền công cộng (SRC-408) | Có |
| VA-07 | Nét vẽ người và ngựa (ô cắt từ ảnh cuộn ba, VA-03) | Met, miền công cộng | Có |
| VA-08 | Hai thang thời gian, mỗi thang ba bước: `VA-08a_timeline-silence` (1698 đến 1979, SC-10) và `VA-08b_timeline-two-sets` (1689, 1751, 1764–1770, SC-30) | Tự làm bằng `museum_plates.py` | Có |
| VA-09 | Cuộn bốn (Càn Long), chi tiết người dưới lọng vàng, 4000 × 3001 px | Met `1984.16a–c`, miền công cộng (SRC-402) | Có |
| VA-10 | Cuộn sáu, chi tiết thuyền lớn, 4000 × 1710 px | Met `1988.350a–d`, miền công cộng | Có |
| VA-11 | Vương Huy, một trang *Landscapes after old masters* (1692), 900 × 820 px | Met `2000.665.2a–p`, miền công cộng (SRC-408) | Có (dùng nhỏ) |
| VA-12 | Cuộn sáu, đoàn qua cổng thành, 4000 × 1924 px | Met, miền công cộng | Có |
| VA-13 | Cuộn bốn, thuyền buồm trên nước, 3725 × 1741 px | Met, miền công cộng | Có |
| VA-14 | Mặt lụa (ô cắt từ ảnh cuộn ba) | Met, miền công cộng | Có |
| VA-15 | Chân dung Khang Hy (tên theo hồ sơ Met), 2556 × 4000 px | Met `42.141.2`, miền công cộng (SRC-408) | Có, minh họa |
| VA-16 | *Horsemanship Competition…* (1662): cờ và đội hình | Met `2002.328`, miền công cộng (SRC-408) | Có, minh họa |
| VA-17 | *Horsemanship Competition…* (1662): kỵ binh bắn cung | Met `2002.328` | Có, minh họa |
| VA-18 | *Ten Thousand Miles along the Yellow River*: khung màu khoáng xanh | Met `2006.272a, b`, miền công cộng (SRC-408) | Có, minh họa |
| VA-19 | *Ten Thousand Miles along the Yellow River*: sông uốn | Met `2006.272a, b` | Có, minh họa |
| VA-20 | In mộc bản *A Record of Tiger Hill in Suzhou* | Met `2025.373`, miền công cộng (SRC-408) | Có, minh họa |
| VA-21 | Nghiên mực *Ink pallet* | Met `2015.500.6.20`, miền công cộng (SRC-408) | Có, minh họa |
| VA-22 | *Inkstone with Bamboo Design* | Met `1981.120.1a–c`, miền công cộng (SRC-408) | Có, minh họa |
| VA-23 | Tranh mực trên giấy, *Landscapes* của Đới Bản Hiếu | Met `1989.142a–l`, miền công cộng (SRC-408) | Có, minh họa |
| VA-24 | Toàn cảnh cuộn ba cắt xếp dải (sổ ở [kịch bản Short](../S3_short_script_vi.md#7-assets-asset-register)) | Tự làm từ `VA-01`, `Original graphic` | Có |
| VA-26 | Sườn Thái Sơn có cáp treo, ảnh hiện nay (sổ ở kịch bản Short) | **Không dùng trong video dài** (owner, D-136); vẫn dùng cho bản Short theo D-122 | Không dùng |
| VA-30 | Cuộn ba, Thái Sơn độ nét cao, 4000 × 2167 px (có viền đen và thang màu, cần cắt) | Met `1979.5a–d`, `DP-18552-020.jpg`, miền công cộng (SRC-402) | Có, nhập 2026-11-17 |
| VA-31 | Cuộn ba, dải tổng quan 4000 × 203 px | Met `1979.5a–d`, `DP-18552-001.jpg`, miền công cộng | Có |
| VA-32 | Cuộn sáu, dải tổng quan a, 4000 × 404 px | Met `1988.350a–d`, `DP-19447-001.jpg`, miền công cộng | Có |
| VA-33 | Cuộn sáu, dải tổng quan b, 4000 × 620 px | Met `1988.350a–d`, `DP-19447-026.jpg`, miền công cộng | Có |
| VA-34 | Cuộn sáu, dải tổng quan c, 4000 × 472 px | Met `1988.350a–d`, `DP-19447-027.jpg`, miền công cộng | Có |
| VA-35 | Cuộn sáu, phố có sân khấu nhiều màu và cầu đá, 3849 × 2431 px | Met `1988.350a–d`, `DT296216.jpg`, miền công cộng | Có |
| VA-36 | Bản đồ *Map of the Grand Canal from Beijing to the Yangzi River* (một đoạn; thế kỷ 18 muộn hoặc đầu 19), 3871 × 3013 px | Met `2003.417`, `DP142632.jpg`, miền công cộng (SRC-426) | Có, nhập 2026-11-17 |
| VA-37 | Từ Dương, *Palaces of the Immortals* (1753), 4000 × 2654 px (có thang màu ở đáy, cần cắt) | Met `2003.132`, `DP104399.jpg`, miền công cộng (SRC-426) | Có |
| VA-38 | Castiglione, *Portraits of the Qianlong Emperor and His Twelve Consorts* (một tờ chân dung Càn Long), 3400 × 2300 px | Cleveland `1969.31`, CC0 (SRC-427) | Có, dự phòng (kịch bản khóa chưa có cảnh) |
| VA-39 | Vương Huy, *Mountains after Rain* (1695), 3676 × 1790 px | Met `1989.363.144`, `DP153889.jpg`, miền công cộng (SRC-426) | Có |
| VA-40 | Vương Huy, *Portrait of An Qi* (1715), 1728 × 3400 px | Cleveland `1971.17`, CC0 (SRC-427) | Có |
| VA-41 | Cuộn ba, chi tiết làng và chợ, 4000 × 3000 px (có viền đen và thang màu, cần cắt) | Met `1979.5a–d`, `DP-18552-008.jpg`, miền công cộng (SRC-402) | Có, nhập 2026-11-17 |
| VA-42 | Cuộn ba, chi tiết cầu đá vòm bắc qua suối, 4000 × 3000 px | Met `1979.5a–d`, `DP-18552-009.jpg`, miền công cộng | Có |
| VA-43 | Cuộn ba, chi tiết thị trấn, 4000 × 3000 px | Met `1979.5a–d`, `DP-18552-012.jpg`, miền công cộng | Có |

Địa chỉ ảnh của Met ở [`evidence/image-urls.json`](../evidence/image-urls.json).

## 10. Reviews and approval
| Round | Who | Result | Changed |
| :--- | :--- | :--- | :--- |
| 3 | Owner (chat 2026-11-17): "bỏ các cảnh loại C, làm bản 1.3, kiểm tra và fix các lỗi không liền mạch, sau đó khoá đi" | Bản 1.3: bỏ 5 cảnh; sửa ba chỗ đứt do việc bỏ: (a) `SC-24` mới giới thiệu Bảo tàng Metropolitan và Càn Long (cũ `SC-25`, `SC-26`, `SC-27` đã bỏ), (b) gieo "cổng thành, cầu đá, đoàn kỵ mã" ở `SC-2` và `SC-9` để câu "ta đã thấy cả ba ở Tế Nam" (`SC-26`) có chỗ trả, (c) bỏ chữ "Hơn bảy mươi năm trôi qua" ở `SC-27` vì khoảng cách đã nằm ở thẻ chữ của `SC-24`; đổi "cuộn bốn, cuộn sáu" thành "cuộn thứ nhất, thứ hai" để người xem khỏi đếm số; `SC-7` đổi lời dẫn nguồn cho bớt lặp; `SC-10` nhận thêm khoảng lia (cũ `SC-11`); khóa kịch bản | Bản 1.3 |
| 1 | Owner mang về bài review thứ ba (chat 2026-11-17): giữ cấu trúc lớn; sửa bối cảnh Thanh, Thái Sơn, rút Càn Long, viết lại kết | Bản 1.1: áp phần lớn; **không áp** hai chỗ lệch nguồn của review: "hơn tám mươi năm sau" (cách đúng: 1689 tới 1751 là 62 năm, 1698 tới 1770 là 72 năm, F-61) và "cuộn dài gần mười bốn mét được thực hiện suốt tám năm" (tám năm là của cả bộ mười hai cuộn, F-13) | Bản 1.1 |
| 0 | Tác giả (bản 1.0) | Viết lại từ đầu theo bài review của owner (hai bài, chat 2026-11-17) và tư tưởng đạo diễn; kiểm cấu trúc: mỗi chương có điều mới, cách hiểu đổi, lý do xem tiếp (mục 1.1). Chưa đọc to, chưa kiểm độc lập | Bản 1.0 |

## 11. Câu chưa có nguồn đã đọc
Không trái dữ kiện nào đã biết; owner gạch được. "Đúng chung" nghĩa là đúng theo kiến thức chung nhưng không nằm trong nguồn của video.

| Nhãn | SC | Câu | Loại |
| :--- | :--- | :--- | :--- |
| (a) | 2 | "…chiếc lọng là nơi ánh mắt ta dừng lại." | Cách đọc ảnh `VA-03` của người dẫn (F-52) |
| (b) | 5 | "…ta sẽ thấy một chuyến đi được kể lại theo một cách rất khác." | Lời hứa khám phá của người dẫn, chưa nêu luận điểm; đỡ lưng bằng F-12, F-17 |
| (c) | 10 | "…ta chỉ biết điều gì chờ phía trước khi đoạn lụa kế tiếp được mở ra." | Tu từ về cách xem cuộn ngang; chưa có nguồn đã đọc |
| (e) | 13 | "…một nhóm người đứng quanh một chiếc bàn." | Cách đọc ảnh `VA-02` (F-53) |
| (f) | 19 | "Ở đây, màu sắc đến sau sự đồng ý." | Diễn giải của người dẫn; đỡ lưng bằng F-15 (lụa và màu cấp sau khi bản nháp được duyệt) |
| (g) | 21 | "…giống một sự dựng lại có kiểm soát, hơn là một bản ghi chép." | Diễn giải của người dẫn từ F-14, F-15, F-43 |
| (h) | 23 | "Một bộ tranh làm suốt tám năm lại nằm ngoài tầm mắt của phần lớn người đương thời." | Diễn lại F-13 (tám năm của cả bộ) và F-66 (không trưng bày cho công chúng); "phần lớn người đương thời" là tu từ |
| (j) | 25 | "Các nguồn không nêu tên ông." | Nguồn im về người dưới lọng cuộn bốn (F-56); chưa đọc hết trang Met và Columbia |
| (m) | 27 | "…dường như đang kể lại cùng một câu chuyện." | Diễn giải của người dẫn (có "dường như"); chỉ nói về ba cuộn của Metropolitan, không nói về cả hai bộ |
| (o) | 29 | "…chiếc lọng vàng vẫn kéo ánh mắt ta về phía hoàng đế.", "…một ngọn núi được chọn để khép lại…" | Diễn giải "chọn" và "kéo ánh mắt"; số dặm có nguồn (F-40, F-42), việc ai chọn không nêu trong nguồn |
| (p) | 30 | "Có lẽ những cuộn tranh này… muốn hậu thế nhớ những chuyến đi ấy như thế nào." | Luận điểm của người dẫn (có "có lẽ"); đỡ lưng bằng F-12, F-17 |
| (q) | 31 | "…lịch sử đã diễn ra, hay lịch sử được lựa chọn để lưu truyền?" | Câu hỏi của người dẫn |

Điểm cần owner biết: (1) hai câu bối cảnh `SC-7` (nhà Thanh do người Mãn lập nên) và `SC-13` (Thái Sơn gắn với nghi lễ phong thiện) lấy từ kết quả tìm kiếm của Britannica và New World Encyclopedia, **chưa đọc nguyên trang**, nên là F-62 và F-63 ở mức "chờ đọc trang", đã đưa vào [Sources.md](../Sources.md) (`SRC-423`, `SRC-424`); (2) bản này không đưa Castiglione, chiều dài hai cuộn Càn Long và năm mua vào lời đọc; (3) lời kêu gọi cuối cho video dài chưa viết, chờ owner quyết (`Follow` hay `Subscribe`).

## 12. Hồ sơ khóa (bước 1: Script Lock)
**Đã kiểm trước khi khóa (2026-11-17):**
- **Chính xác:** mọi câu dữ kiện trỏ về một dòng `F-nn` của [Facts.md](../Facts.md) (F-01 đến F-67), đã đọc nguyên trang SRC-403 (trang chỉ mục), SRC-406, SRC-424; chỗ hai nguồn lệch (Thái Sơn, F-64) nêu kèm nguồn, không nói "không có nghi lễ nào". Ba chỗ reviewer nhầm (80 năm, tám năm của một cuộn, "tế trời" chung chung) không có trong bản này.
- **Liền mạch:** đọc lại từ `SC-1` đến `SC-32`; sửa ba chỗ đứt do bỏ cảnh (xem hàng 3 ở mục 10); không còn tham chiếu tới cảnh đã bỏ.
- **Thời lượng:** ước tính 8:48 cho 32 cảnh, trong khoảng 8 đến 15 phút của D-114 (ước tính, chưa đo).
- **Nhịp nói:** câu ngắn và dài xen kẽ ở phần mở và phần kết; ba chỗ liệt kê ngắn (`SC-14`, `SC-24` đến `SC-26`) có chủ đích; chưa nghe thật.

**Chưa làm, nên khóa này chỉ là khóa nội dung biên tập:**
- Chưa đọc to; chưa đo thời lượng với giọng thật.
- Chưa rà soát hai thấu kính độc lập (dữ kiện và người xem).
- PB-30 (nguồn độc lập cho phần chuyện kể) còn mở; trang con cuộn ba trên Columbia, sách Hearn 2008 và Britannica chưa đọc được.
- Lời kêu gọi cuối (`Follow` hay `Subscribe`) chưa quyết; không có trong lời đọc.
- Lai lịch (Met không nêu chủ cũ, F-04) không còn trong lời đọc; ghi ở phần mô tả khi đăng.

**Mở khóa:** chỉ owner; mỗi lần sửa nâng bản (1.4, ...) và ghi lý do ở mục 10.
