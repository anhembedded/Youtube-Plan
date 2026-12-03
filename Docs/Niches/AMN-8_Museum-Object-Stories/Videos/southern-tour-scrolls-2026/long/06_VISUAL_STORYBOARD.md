# 08 — Storyboard (lớp 1: hình) — Cuộn tranh Nam tuần, video dài 16:9 (`southern-tour-scrolls-2026`, `AMN-8`)

| Field | Value |
| :--- | :--- |
| Version | 0.1 (2026-11-17) |
| Status | **Nháp để owner duyệt (Cổng 2).** Căn cứ: kịch bản khóa [vi/S2_script_vi.md](../vi/S2_script_vi.md) 1.4, [Director-Blueprint.md](../Director-Blueprint.md) 0.3, [07_VISUAL_ASSET_LIBRARY.md](../07_VISUAL_ASSET_LIBRARY.md). Mốc là **ước tính** theo kịch bản (chưa có giọng); cột âm thanh chỉ **tham chiếu** `BGM-nn`, `SFX-nn`, chi tiết ở [09_AUDIO_DESIGN.md](../09_AUDIO_DESIGN.md). Bản xem trực quan: `08_STORYBOARD.html` cùng thư mục (mở bằng trình duyệt; hình xem trước là khung gợi ý) |
| Hai tài liệu dùng chung | Mã cảnh `SC-n` và mốc thời gian; một shot ứng với một cảnh, một số shot có nhiều nhát cắt ghi ở Motion |
| Quan hệ với kịch bản khóa | **Lời đọc và mốc không đổi.** Cột hình của kịch bản khóa chỉ là gợi ý; storyboard là bản chi tiết và **thay** các chỗ sau (sau nhận xét độc lập ngày 2026-11-17): `VA-30` (bản nét hơn của cùng cảnh) thay `VA-02` ở `SC-11`, `SC-12`, `SC-14`, `SC-17`, `SC-28`, `SC-29`; `SC-10` dùng ba chi tiết `VA-41` đến `VA-43` thay một cú lia liền; `SC-24` không dùng thang `VA-08b`; `SC-30` và `SC-31` giữ đúng thứ tự của kịch bản (kéo lùi ở `SC-31`) |

## At a glance
| | |
| :--- | :--- |
| Là gì | 32 shot cho 32 cảnh của kịch bản khóa; mỗi shot có mười trường: mốc, lời, hình và mã tài nguyên, bố cục, chuyển động, chuyển cảnh, SFX, nhạc, chữ trên hình, ghi chú dựng |
| Việc làm trước 1: ghép cuộn bốn | Đã thử ghép chín đoạn của Met: **không ghép tự động được** (không thấy phần chồng mép tin cậy, mép cũng không liền mạch), nên toàn cuộn bốn ở `SC-24` dùng dải đoạn có ghi chú "đoạn", không giả làm toàn cuộn |
| Việc làm trước 2: đo chiếc lọng | `VA-12` khoảng 145 × 64 px (đo trên lưới, ảnh 4.000 px); `VA-03` khoảng 70 đến 100 px (đo bằng mắt); `VA-09` khoảng 500 px (ước tính). Ba chiếc lọng **không cùng tỷ lệ**; `SC-27` khoanh lọng nhỏ thay vì cắt cho bằng nhau |
| Giới hạn độ phóng | Lọng trong `VA-03` rất nhỏ nên `SC-1` chỉ đẩy tối đa khoảng 2,5 lần; `VA-30` rộng 4.000 px nên phóng vào chùa và cổng ở `SC-13` không quá khoảng 2,5 lần |
| Chờ | Owner duyệt hình; chọn take SFX và nhạc bằng tai ([09](../09_AUDIO_DESIGN.md)); lớp bản đồ tự vẽ cho `SC-8`, `SC-16`; dải đúng tỷ lệ (AS-029) nếu muốn ở `SC-24`; quyết giọng (chữ `Narration: AI voice` ở `SC-32`) |
| Tiếp theo | Duyệt → giọng đọc → dựng nháp (kèm phép thử cắt Càn Long, Blueprint mục 9) |


## 1. Kinh ngạc

### SHOT 001 — Chiếc lọng vàng (`SC-1`, 0:00–0:05)
1. **Timecode:** 0:00–0:05 (ước tính)
2. **Voice-over:** "Ai đang đứng dưới chiếc lọng vàng này?"
3. **Visual / Asset:** VA-03 (AS-004)
4. **Composition:** Chiếc lọng và người dưới lọng ở giữa khung, hơi lệch phải; xung quanh còn tường thành để nhận ra đây là tranh cổ. Lọng trong `VA-03` chỉ rộng khoảng 70 đến 100 px (đo bằng mắt trên lưới), nên khung xuất phát rộng khoảng 1.600 px.
5. **Motion:** Đẩy rất chậm (`micro-push`) từ khung khoảng 1.600 px tới khung khoảng 900 px (khoảng 1,8 lần); không đẩy tiếp, vì khung 900 px đã phóng khoảng 2,1 lần ở 1080p; không rung, không xoay.
6. **Transition:** Giữ nguyên hình, mở rộng khung sang `SC-2` (cùng một chuyển động lùi).
7. **SFX:** SFX-34 gió tường thành
8. **Music / BG:** BGM-01 (rất nhỏ)
9. **On-screen text:** Dòng nguồn ảnh Met nhỏ ở mép trên; không chữ khác.
10. **Editor notes:** Không thêm ánh sáng vàng hay quầng sáng quanh lọng. Câu hỏi đứng một mình rồi im 2 giây; mắt người xem phải tự tìm ra lọng.

### SHOT 002 — Cổng thành, cầu đá, đoàn kỵ mã (`SC-2`, 0:05–0:15)
1. **Timecode:** 0:05–0:15 (ước tính)
2. **Voice-over:** "Giữa cổng thành, cây cầu đá và đoàn kỵ mã đông đúc, chiếc lọng là nơi ánh mắt ta dừng lại."
3. **Visual / Asset:** VA-03 (AS-004)
4. **Composition:** Khung rộng dần: từ lọng xuống cổng thành, cầu đá, đoàn kỵ mã, rồi quay lại lọng. Thứ tự hình theo đúng thứ tự lời: cổng, cầu, đoàn người, lọng.
5. **Motion:** Lùi và lia (`pan-and-tilt-reveal`): lia nhanh vừa phải qua ba vật rồi dừng ở chiếc lọng; ba vật phải hiện rõ ít nhất một giây để gieo cho `SC-26`.
6. **Transition:** Cắt hòa chậm sang `SC-3` (cùng hình, thêm chữ).
7. **SFX:** SFX-35 vó ngựa trên cầu (rất khẽ); SFX-34 gió tường thành (tiếp từ `SC-1`)
8. **Music / BG:** BGM-01
9. **On-screen text:** Không.
10. **Editor notes:** Đây là chỗ gieo của ba thứ sẽ quay lại; đừng lia quá nhanh. Kiểm khi dựng nháp: người xem có nhớ được 'cổng, cầu, đoàn kỵ mã' không.

### SHOT 003 — Danh tính dưới lọng (`SC-3`, 0:15–0:27)
1. **Timecode:** 0:15–0:27 (ước tính)
2. **Voice-over:** "Theo tạp chí Humanities của Hoa Kỳ, dưới chiếc lọng ấy là hoàng đế Khang Hy, trong chuyến tuần phương Nam năm một nghìn sáu trăm tám mươi chín."
3. **Visual / Asset:** VA-03 (AS-004)
4. **Composition:** Trở lại chiếc lọng; nền dịu đi (`spotlight`) để lọng nổi lên mà không phát sáng thêm.
5. **Motion:** Giữ gần như tĩnh; rọi nhẹ bằng làm tối nền (không thêm sáng).
6. **Transition:** Từ từ lùi khung sang `SC-4`.
7. **SFX:** SFX-48 hơi thở tiêu điểm; SFX-34 (tiếp)
8. **Music / BG:** BGM-01
9. **On-screen text:** `KANGXI · KHANG HY`; thẻ nguồn `Meredith Hindley, Humanities (NEH, 2009)`.
10. **Editor notes:** Chữ nhỏ, không hộp (D-121). Không thêm quầng vàng.

### SHOT 004 — Cuộn lụa dài gần mười bốn mét (`SC-4`, 0:27–0:40)
1. **Timecode:** 0:27–0:40 (ước tính)
2. **Voice-over:** "Nhưng chiếc lọng chỉ là một chi tiết nhỏ. Cuộn lụa này dài gần mười bốn mét."
3. **Visual / Asset:** VA-01 (AS-001), thước 13,9 m (AS-029, tự dựng)
4. **Composition:** Từ chiếc lọng lùi ra cho tới khi cả cuộn dài hiện thành một dải; thước tỷ lệ 13,9 m nằm dưới dải, không che hình.
5. **Motion:** Từ `VA-03` hòa chéo sang `VA-01` (`crossfade`, 2 giây đầu của cú lùi), rồi kéo lùi dài (`micro-push`, `pan-and-tilt-reveal`) khoảng 6 giây gần như không lời; thước 13,9 m dựng bằng `scale-bracket` Scale bracket; mini map chưa hiện.
6. **Transition:** Dải cuộn nằm ngang giữ nguyên sang `SC-5`.
7. **SFX:** SFX-38 lụa mở dài; SFX-34 tắt dần ở cuối cảnh
8. **Music / BG:** BGM-01 → BGM-02
9. **On-screen text:** Thẻ nhỏ `The Metropolitan Museum of Art · 1979.5a–d` (không đọc thành lời); thước `13,9 m` (Original graphic).
10. **Editor notes:** Hình đi trước lời 'gần mười bốn mét'. `VA-01` chỉ nửa độ phân giải, đủ cho cú lùi; mối nối `VA-03` sang `VA-01` phải thử trên bản dựng nháp.

### SHOT 005 — Lời hứa khám phá (`SC-5`, 0:40–0:49)
1. **Timecode:** 0:40–0:49 (ước tính)
2. **Voice-over:** "Và khi mở nó ra, ta sẽ thấy một chuyến đi được kể lại theo một cách rất khác."
3. **Visual / Asset:** VA-01 (AS-001), VA-31 (AS-008)
4. **Composition:** Đầu cuộn (mép phải) sáng lên; phần còn lại của dải mờ nhẹ.
5. **Motion:** Đẩy chậm về mép phải của cuộn, chuẩn bị cho lúc mở cuộn.
6. **Transition:** Làm tối nhẹ rồi sang bản đồ (`SC-6`).
7. **SFX:** Không (giữ yên lặng)
8. **Music / BG:** BGM-02
9. **On-screen text:** `NAM TUẦN ĐỒ` hiện nhỏ rồi tắt.
10. **Editor notes:** Không hé luận điểm quyền lực. Nhạc dâng rất nhẹ ở cuối cảnh.


## 2. Khám phá

### SHOT 006 — Hai nghìn dặm từ Bắc Kinh xuống phía nam (`SC-6`, 0:49–1:12)
1. **Timecode:** 0:49–1:12 (ước tính)
2. **Voice-over:** "Năm một nghìn sáu trăm tám mươi chín, đoàn xa giá rời Bắc Kinh và đi xuống phía nam suốt bảy mươi hai ngày. Xuôi theo Đại Vận Hà, vượt Hoàng Hà, băng qua Trường Giang, tới những thành phố vùng hạ lưu. Hơn hai nghìn dặm, theo bài viết trên Humanities."
3. **Visual / Asset:** VA-05 (AS-025), VA-36 (AS-030, tùy chọn)
4. **Composition:** Bản đồ nét bảo tàng, không biên giới; tuyến chạy từ Bắc Kinh xuống tới vùng hạ lưu Trường Giang.
5. **Motion:** Bản đồ chạy theo nhịp lời (`map-journey` Map journey): Đại Vận Hà, Hoàng Hà, Trường Giang; tên Dương Châu, Nam Kinh, Tô Châu, Hàng Châu chỉ hiện trên bản đồ.
6. **Transition:** Giữ bản đồ sang `SC-7`.
7. **SFX:** SFX-46 nét bút vẽ đường
8. **Music / BG:** BGM-02
9. **On-screen text:** Tên thành phố trên bản đồ; chữ `Original graphic`.
10. **Editor notes:** Nếu dùng `VA-36` (bản đồ thật của người Thanh, niên đại muộn hơn chuyến 1689) thì ghi đúng niên đại trên hình, không nói là bản đồ thời Khang Hy.

### SHOT 007 — Một hoàng đế người Mãn (`SC-7`, 1:12–1:30)
1. **Timecode:** 1:12–1:30 (ước tính)
2. **Voice-over:** "Khang Hy là một hoàng đế người Mãn, cai trị Trung Hoa. Bài viết ấy cho biết, qua những chuyến tuần phương Nam, ông muốn cai trị không như một kẻ chinh phục người Mãn, mà như một vị vua Trung Hoa truyền thống."
3. **Visual / Asset:** VA-05 (AS-025)
4. **Composition:** Giữ toàn tuyến; không thêm hình người.
5. **Motion:** Gần như tĩnh; tuyến hơi sáng lên.
6. **Transition:** Làm tối bản đồ, chừa đoạn Tế Nam tới Thái Sơn cho `SC-8`.
7. **SFX:** Không
8. **Music / BG:** BGM-02
9. **On-screen text:** Thẻ `Meredith Hindley, Humanities (NEH, 2009)`; không dùng chữ 'học giả' ở cảnh này.
10. **Editor notes:** Hai câu bối cảnh phải ngắn; hình giữ yên để người xem nghe.

### SHOT 008 — Hai nghìn dặm, ba mươi dặm (`SC-8`, 1:30–1:48)
1. **Timecode:** 1:30–1:48 (ước tính)
2. **Voice-over:** "Nhưng đây là điều khiến ta chững lại. Cả chuyến đi dài hơn hai nghìn dặm. Cuộn lụa trước mắt ta chỉ giữ lại ba mươi dặm của nó. Từ Tế Nam tới Thái Sơn."
3. **Visual / Asset:** VA-05 (AS-025), VA-01 (AS-001)
4. **Composition:** Bản đồ cả chuyến đi; mọi thứ mờ đi trừ đoạn Tế Nam tới Thái Sơn; đoạn sáng đó 'trượt xuống' thành dải cuộn `VA-01`.
5. **Motion:** Hình đi trước lời (`map-journey`, `spotlight`): đoạn ba mươi dặm sáng lên trước khi nói 'ba mươi dặm'; rồi ghép khớp với toàn cuộn, cả hai cùng sáng.
6. **Transition:** Dải cuộn giữ lại, camera dừng ở mép phải cuộn (`SC-9`).
7. **SFX:** SFX-46 (một nét ngắn khi đoạn sáng lên)
8. **Music / BG:** BGM-02
9. **On-screen text:** Nhãn `hơn 2.000 dặm` và `30 dặm` (Original graphic; nhãn chỉ nhắc con số đang nói, bỏ nếu nghe đủ).
10. **Editor notes:** Khoảnh khắc đạo diễn quan trọng nhất của giai đoạn 2. Cần lớp 'đoạn ba mươi dặm sáng' tự vẽ (xem thư viện hình mục E).

### SHOT 009 — Mở cuộn từ mép phải (`SC-9`, 1:48–2:05)
1. **Timecode:** 1:48–2:05 (ước tính)
2. **Voice-over:** "Cuộn tranh mở từ bên phải. Trang đề chữ Hán hiện ra trước. Rồi đến tường thành Tế Nam, với cổng thành, cầu đá, đoàn kỵ mã, nơi một ngày hành trình của nhà vua vừa bắt đầu."
3. **Visual / Asset:** VA-01 (AS-001), VA-31 (AS-008); AS-006 nếu cần nét hơn
4. **Composition:** Từ trang đề chữ Hán ở mép phải, cuộn mở dần sang trái tới tường thành Tế Nam; khung 16:9 trùm hết chiều cao cuộn.
5. **Motion:** Lia ngang đều, chậm (`pan-and-tilt-reveal`) từ đầu cuộn (x khoảng 26.700 trên `VA-01`) tới tường thành Tế Nam (x khoảng 24.000): khoảng 2.700 px trong 17 giây, tức khoảng 160 px/giây; mini map `mini-map` bắt đầu chạy. Vị trí lấy từ F-55 (ước tính, kiểm lại trên `VA-01`).
6. **Transition:** Liền mạch sang `SC-10` (cùng cú lia).
7. **SFX:** SFX-35 vó ngựa trên cầu (khi tới cầu)
8. **Music / BG:** BGM-02
9. **On-screen text:** Chữ Hán không dịch (F-54); mini map nhãn `THÁI SƠN` và `TẾ NAM`.
10. **Editor notes:** Khi tường thành hiện, lời gọi tên cổng thành, cầu đá, đoàn kỵ mã: giữ mỗi vật trong khung ít nhất một giây.

### SHOT 010 — Đi dọc cuộn (chuỗi chi tiết) (`SC-10`, 2:05–2:39)
1. **Timecode:** 2:05–2:39 (ước tính)
2. **Voice-over:** "Ở đây, ta không nhìn cả hành trình cùng một lúc. Thành phố hiện ra, rồi lùi lại. Đường đi mở dần, và ta chỉ biết điều gì chờ phía trước khi đoạn lụa kế tiếp được mở ra."
3. **Visual / Asset:** VA-41, VA-42, VA-43 (AS-007), VA-01 (mini map)
4. **Composition:** Ba chi tiết Met nối tiếp thay cho một cú lia liền: làng và chợ (`VA-41`), cầu đá vòm bắc qua suối (`VA-42`), thị trấn (`VA-43`); cắt bỏ viền đen và thang màu ở đáy mỗi ảnh.
5. **Motion:** Mỗi chi tiết khoảng 10 đến 11 giây, trôi rất chậm (không quá 120 px/giây trên ảnh 4.000 px, phóng 1,1 đến 1,25 lần), hòa chéo 1,5 giây; mini map `mini-map` nhảy theo vị trí. Lý do: cả đoạn từ tường thành tới Thái Sơn dài khoảng 17.000 px trên `VA-01` (theo F-55, ước tính); đi hết trong khoảng 40 giây thì nhanh khoảng 425 px/giây, gấp hơn hai lần tốc độ chậm đã duyệt cho bản Short.
6. **Transition:** Liền mạch sang `SC-11`.
7. **SFX:** SFX-44 suối và làng xa; SFX-47 bước chân (rất khẽ)
8. **Music / BG:** BGM-02 (dâng nhẹ)
9. **On-screen text:** Không (mini map).
10. **Editor notes:** Cảnh dài khoảng 34 giây theo kịch bản; khoảng 18 giây gần như không lời. Tốc độ trôi là giả thuyết cần thử trên bản dựng nháp. `VA-41` đến `VA-43` đã nhập vào `images/` (SRC-402); phải kiểm lại đúng vị trí trên cuộn nếu sau này nói vị trí cụ thể.

### SHOT 011 — Ngọn núi ở phía xa (`SC-11`, 2:39–2:45)
1. **Timecode:** 2:39–2:45 (ước tính)
2. **Voice-over:** "Rồi ở phía xa, một ngọn núi."
3. **Visual / Asset:** VA-30 (AS-003); VA-01 (mini map)
4. **Composition:** Đỉnh núi hiện dần rồi chiếm giữa khung.
5. **Motion:** Hòa chéo sang `VA-30` ngay khi núi hiện, không lia tiếp trên `VA-01` (cú lia từ tường thành tới núi quá dài); mini map nhảy tới `THÁI SƠN`; nhạc hạ xuống.
6. **Transition:** Giữ `VA-30` sang `SC-12`.
7. **SFX:** SFX-44 tắt dần; SFX-42 gió núi vào (hòa chéo 2 giây)
8. **Music / BG:** BGM-02 (hạ xuống)
9. **On-screen text:** Không.
10. **Editor notes:** Cảnh ngắn (khoảng 6 giây); để núi tự nói.

### SHOT 012 — Thái Sơn và nghi lễ phong thiện (`SC-12`, 2:45–3:06)
1. **Timecode:** 2:45–3:06 (ước tính)
2. **Voice-over:** "Đó là Thái Sơn. Trong lịch sử Trung Hoa, nó gắn với những nghi lễ phong thiện, nơi các vua tế trời đất và tuyên bố quyền cai trị chính đáng. Dự án nghiên cứu của Metropolitan và Đại học Columbia kể rằng cuộn tranh khép lại ở chính nơi này."
3. **Visual / Asset:** VA-30 (AS-003); VA-02 (AS-002) dự phòng
4. **Composition:** Cả cảnh Thái Sơn, cắt bỏ viền đen và thang màu ở đáy ảnh.
5. **Motion:** Giữ gần như tĩnh, đẩy rất nhẹ vào giữa cảnh.
6. **Transition:** Đẩy tiếp vào chùa và cổng ở `SC-13`.
7. **SFX:** SFX-42 gió núi (tiếp)
8. **Music / BG:** BGM-02 (thấp)
9. **On-screen text:** Thẻ `PHONG THIỆN · FENG SHAN` (giải nghĩa ngắn); thẻ nguồn `Dự án Metropolitan–Columbia`.
10. **Editor notes:** Ngữ cảnh nghi lễ chỉ nằm ở lời và thẻ nhỏ, không bài giảng.

### SHOT 013 — Chùa chiền, cổng nhiều lớp (`SC-13`, 3:06–3:21)
1. **Timecode:** 3:06–3:21 (ước tính)
2. **Voice-over:** "Chùa chiền. Những cổng nhiều lớp. Đường mòn uốn quanh sườn núi. Dưới chân núi, một nhóm người đứng quanh một chiếc bàn."
3. **Visual / Asset:** VA-30 (AS-003)
4. **Composition:** Đẩy vào chùa, cổng nhiều lớp, rồi xuống chân núi, nhóm người quanh chiếc bàn. Không còn ảnh Thái Sơn hiện nay (D-136).
5. **Motion:** Đẩy và trượt xuống chậm theo thứ tự lời.
6. **Transition:** Giữ nguyên hình sang `SC-14`.
7. **SFX:** SFX-43 một tiếng chuông xa; SFX-42 (tiếp)
8. **Music / BG:** BGM-02 (thấp)
9. **On-screen text:** Không.
10. **Editor notes:** Độ phóng không quá khoảng 2,5 lần; `VA-30` có 4.000 px chiều ngang.

### SHOT 014 — Một điều lạ (`SC-14`, 3:21–3:36)
1. **Timecode:** 3:21–3:36 (ước tính)
2. **Voice-over:** "Nhưng có một điều lạ. Theo dự án ấy, Khang Hy không thực hiện nghi lễ tế ở Thái Sơn. Vậy vì sao cuộn tranh vẫn khép lại ở đó?"
3. **Visual / Asset:** VA-30 (AS-003)
4. **Composition:** Toàn cảnh Thái Sơn, đứng một mình; không chữ.
5. **Motion:** Tĩnh. Nhạc hạ thấp gần như ngừng đúng ở chữ 'không', giữ khoảng hai đến ba giây.
6. **Transition:** Làm tối nhẹ sang `SC-15`.
7. **SFX:** SFX-42 tắt dần trong 2 giây đầu, rồi không có gì (khoảng lặng)
8. **Music / BG:** BGM-02 (hạ, gần ngừng 2 đến 3 giây)
9. **On-screen text:** Không.
10. **Editor notes:** Khoảng lặng là giả thuyết cần thử: nếu biểu đồ giữ chân lõm ở đây thì rút ngắn.


## 3. Nghi ngờ

### SHOT 015 — Ai đã vẽ cuộn tranh này? (`SC-15`, 3:36–3:43)
1. **Timecode:** 3:36–3:43 (ước tính)
2. **Voice-over:** "Để trả lời, ta phải hỏi một câu khác. Ai đã vẽ cuộn tranh này?"
3. **Visual / Asset:** VA-03 (AS-004), cắt lại từ ảnh 4.000 px
4. **Composition:** Chi tiết nét bút người và ngựa ở góc trái của `VA-03` (khung khoảng 1.300 px), cắt lại từ ảnh gốc nét hơn `VA-07`.
5. **Motion:** Trôi ngang rất chậm, phóng không quá 1,1 lần (không đẩy vào).
6. **Transition:** Cắt sang bản đồ ở `SC-16`.
7. **SFX:** SFX-40 bút trên lụa (khẽ)
8. **Music / BG:** BGM-02 (trở lại)
9. **On-screen text:** Không.
10. **Editor notes:** Hai câu ngắn; hình để người xem nhìn nét vẽ.

### SHOT 016 — Người vẽ không đi cùng đoàn (`SC-16`, 3:43–4:00)
1. **Timecode:** 3:43–4:00 (ước tính)
2. **Voice-over:** "Người đứng đầu công việc là họa gia Vương Huy, do chính Khang Hy chọn, để vẽ một bộ mười hai cuộn. Nhưng theo bài viết trên Humanities, ông không đi cùng đoàn xa giá."
3. **Visual / Asset:** VA-05 (AS-025), VA-39 (AS-033) hoặc VA-11 (AS-018)
4. **Composition:** Bản đồ: tuyến đi chạy một mình, không có dấu người vẽ; một trang tranh của Vương Huy hiện nhỏ ở góc.
5. **Motion:** Tuyến chạy; trang tranh nhỏ hiện rồi lùi vào nền.
6. **Transition:** Bản đồ chồng lên cảnh trong tranh ở `SC-17`.
7. **SFX:** SFX-46 nét bút vẽ đường
8. **Music / BG:** BGM-02
9. **On-screen text:** `WANG HUI · VƯƠNG HUY`; thẻ `Humanities (NEH, 2009)`.
10. **Editor notes:** Hình đi trước lời: người xem thấy chỗ trống trước khi nghe 'ông không đi cùng đoàn'. Không dùng `VA-40` gắn nhãn là chân dung Vương Huy.

### SHOT 017 — Dựng lại từ hồ sơ (`SC-17`, 4:00–4:19)
1. **Timecode:** 4:00–4:19 (ước tính)
2. **Voice-over:** "Những nơi ta vừa đi qua trên lụa không phải những gì Vương Huy trực tiếp chứng kiến trong chuyến tuần du ấy. Ông dựng lại chúng từ nhật ký triều đình, bản đồ và lời kể của những người đã đi."
3. **Visual / Asset:** VA-05 (AS-025), VA-03, VA-30
4. **Composition:** Bản đồ chồng lên các cảnh trong tranh (tường thành Tế Nam, Thái Sơn) rồi mờ đi, để thấy khoảng cách giữa bản đồ và tranh.
5. **Motion:** Hòa chồng hai lớp; không rung.
6. **Transition:** Sang sơ đồ ba bước ở `SC-18`.
7. **SFX:** Không
8. **Music / BG:** BGM-02
9. **On-screen text:** Thẻ nguồn `Humanities (NEH, 2009)`.
10. **Editor notes:** Lời nói 'nhật ký triều đình, bản đồ, lời kể': chỉ có bản đồ là hình (bản đồ vẽ lại, Original graphic); nhật ký và lời kể không có hình, không dựng hình giả.

### SHOT 018 — Bản nháp, duyệt, lụa (`SC-18`, 4:19–4:37)
1. **Timecode:** 4:19–4:37 (ước tính)
2. **Voice-over:** "Công việc kéo dài khoảng tám năm. Trước hết là những bản vẽ cỡ thật trên giấy, bằng mực và màu nhạt, trình lên hoàng đế. Chỉ khi nhà vua duyệt, lụa và màu khoáng mới được cấp để vẽ bản chính."
3. **Visual / Asset:** VA-06 (AS-026)
4. **Composition:** Sơ đồ ba bước: giấy và mực, vua duyệt, lụa và màu khoáng.
5. **Motion:** Ba bước hiện lần lượt theo nhịp lời (ảnh `VA-06`, không dùng thẻ hộp, D-121).
6. **Transition:** Phóng vào lớp màu ở `SC-19`.
7. **SFX:** SFX-39 mài mực (bước 1); SFX-40 bút trên lụa (bước 3)
8. **Music / BG:** BGM-02
9. **On-screen text:** Chữ `Original graphic`.
10. **Editor notes:** Giữ chi tiết 'màu khoáng', bỏ 'quý' (F-15).

### SHOT 019 — Màu sắc đến sau sự đồng ý (`SC-19`, 4:37–4:44)
1. **Timecode:** 4:37–4:44 (ước tính)
2. **Voice-over:** "Ở đây, màu sắc đến sau sự đồng ý."
3. **Visual / Asset:** VA-03 (AS-004), cắt lại từ ảnh 4.000 px
4. **Composition:** Chi tiết lớp màu khoáng ở tán thông và đá (khung khoảng 1.200 px), cắt lại từ ảnh gốc.
5. **Motion:** Trôi rất chậm; không đẩy vào (`VA-07` chỉ 1.600 × 900 px); im lặng một nhịp sau câu.
6. **Transition:** Cắt sang `SC-20`.
7. **SFX:** Không (khoảng lặng ngắn)
8. **Music / BG:** BGM-02 (thấp)
9. **On-screen text:** Không.
10. **Editor notes:** Câu ngắn nhất của phim; hình để người xem nhìn lớp màu.

### SHOT 020 — Một đội họa sư (`SC-20`, 4:44–4:58)
1. **Timecode:** 4:44–4:58 (ước tính)
2. **Voice-over:** "Và cái tên Vương Huy không phải cả câu chuyện. Một học giả cho rằng phần lớn bộ tranh do cả một đội họa sư vẽ. Tên của họ, các nguồn không nêu."
3. **Visual / Asset:** VA-03 (AS-004), cắt lại từ ảnh 4.000 px
4. **Composition:** Nhóm người cưỡi ngựa và đám đông ở trái `VA-03` (nhiều bàn tay vẽ; chỉ nói bằng lời, không dựng hình đội họa sĩ); khác khung ở `SC-15`.
5. **Motion:** Trôi chậm, không đẩy.
6. **Transition:** Hòa sang `SC-21`.
7. **SFX:** Không
8. **Music / BG:** BGM-02
9. **On-screen text:** Thẻ `A scholar writes`.
10. **Editor notes:** Tên đội họa sĩ nguồn không nêu (F-04): không đặt tên hay mặt giả.

### SHOT 021 — Một sự dựng lại có kiểm soát (`SC-21`, 4:58–5:09)
1. **Timecode:** 4:58–5:09 (ước tính)
2. **Voice-over:** "Càng nhìn kỹ, cuộn tranh càng giống một sự dựng lại có kiểm soát, hơn là một bản ghi chép."
3. **Visual / Asset:** VA-03 (AS-004)
4. **Composition:** Trở lại cảnh Tế Nam, chậm; nhạc hạ thấp.
5. **Motion:** Đẩy rất nhẹ.
6. **Transition:** Tối dần sang `SC-22`.
7. **SFX:** Không
8. **Music / BG:** BGM-02 (hạ thấp)
9. **On-screen text:** Không.
10. **Editor notes:** Có thể thêm một nhịp ngắn `VA-30` ở đầu `SC-22` (không chèn thêm thời gian); nếu chèn phải đổi mọi mốc sau đó.

### SHOT 022 — Dựng cho ai xem? (`SC-22`, 5:09–5:31)
1. **Timecode:** 5:09–5:31 (ước tính)
2. **Voice-over:** "Vậy nó được dựng cho ai xem? Theo dự án ấy, bộ tranh không được trưng bày cho công chúng. Rất có thể ngay trong triều cũng chỉ có ít người được xem. Nó được cất trong một kho dành cho bản đồ và chân dung hoàng đế."
3. **Visual / Asset:** VA-04 (AS-005)
4. **Composition:** Hộp sơn mài và cuộn lụa, tối dần nhưng vẫn thấy chuyển động rất chậm.
5. **Motion:** Đẩy chậm, tối dần ba đến bốn giây.
6. **Transition:** Tối hẳn một nhịp ngắn rồi sang `SC-23`.
7. **SFX:** SFX-41 cửa kho khép; SFX-45 nền trầm rất khẽ
8. **Music / BG:** BGM-02 (hạ thấp, không tắt)
9. **On-screen text:** Thẻ nguồn nhỏ `Dự án Metropolitan–Columbia`.
10. **Editor notes:** Rủi ro retention (owner): chỉ tối 3 đến 4 giây; phương án dự phòng: bỏ bóng tối, để hộp và lời chạy cùng lúc. Không viết chữ nói về ai được xem: nguồn có nói (F-66).

### SHOT 023 — Nằm ngoài tầm mắt (`SC-23`, 5:31–5:42)
1. **Timecode:** 5:31–5:42 (ước tính)
2. **Voice-over:** "Một bộ tranh làm suốt tám năm lại nằm ngoài tầm mắt của phần lớn người đương thời."
3. **Visual / Asset:** VA-04 (AS-005)
4. **Composition:** Gần đen; hộp sơn mài chỉ hiện lờ mờ ở rìa khung, một nốt nhạc.
5. **Motion:** Gần như tĩnh.
6. **Transition:** Hộp hiện ra khỏi bóng tối sang `SC-24`.
7. **SFX:** SFX-45 nền trầm (tắt dần)
8. **Music / BG:** BGM-02 (thấp)
9. **On-screen text:** Không.
10. **Editor notes:** Câu 'làm suốt tám năm' nói đúng khi hình còn thấy được.


## 4. Tái diễn giải

### SHOT 024 — Không nằm một mình (`SC-24`, 5:42–6:00)
1. **Timecode:** 5:42–6:00 (ước tính)
2. **Voice-over:** "Ngày nay, cuộn tranh nằm ở Bảo tàng Metropolitan, New York. Và nó không nằm một mình. Cùng nơi ấy còn hai cuộn nữa, thuộc một bộ tranh khác, của cháu nội Khang Hy, hoàng đế Càn Long."
3. **Visual / Asset:** VA-04 (AS-005), VA-31 (AS-008), VA-32 (AS-017), VA-13 (AS-011)
4. **Composition:** Hộp sơn mài hiện ra khỏi bóng tối; rồi ba dải xếp cạnh nhau: dải cuộn ba (`VA-31`), một khúc cuộn bốn ghi rõ `đoạn` (`VA-13`), dải cuộn sáu (`VA-32`). **Các dải không đúng tỷ lệ chiều dài** (chưa có dải cuộn bốn; thước và dải đúng tỷ lệ chưa dựng).
5. **Motion:** Ba dải hiện lần lượt từ trên xuống, mỗi dải khoảng 3 giây.
6. **Transition:** Dải thứ nhất (cuộn Càn Long) mở ra thành `SC-25`.
7. **SFX:** SFX-38 lụa mở (nhẹ)
8. **Music / BG:** BGM-03 (đổi sang bản khác của cặp piano và cello)
9. **On-screen text:** `1979.5a–d · 1984.16a–c · 1988.350a–d`; `QIANLONG · CÀN LONG`; thẻ nhỏ `XU YANG · TỪ DƯƠNG` (không đọc thành lời). Không dùng thang `VA-08b` (ảnh đó ghi 1689, 1751, 62 năm, 1764–1770, không khớp cảnh này).
10. **Editor notes:** Cảnh đông chữ: giữ tối đa hai dòng chữ cùng lúc. Nếu muốn dải đúng tỷ lệ, dựng AS-029 trước.

### SHOT 025 — Lọng vàng bên mép nước (`SC-25`, 6:00–6:27)
1. **Timecode:** 6:00–6:27 (ước tính)
2. **Voice-over:** "Mở cuộn thứ nhất ra, ta lại thấy một chiếc lọng vàng. Lần này nó đứng bên mép nước. Dưới lọng, một người áo xanh đưa tay về phía trước. Quanh ông, những người áo vàng đứng thành nhóm. Ở mép nước, một người quỳ. Các nguồn không nêu tên ông."
3. **Visual / Asset:** VA-09 (AS-010)
4. **Composition:** Chiếc lọng trên người áo xanh, người quỳ ở mép nước; sóng đều phía sau.
5. **Motion:** Bắt đầu cận lọng, lùi ra từ từ rồi đẩy nhẹ sang người quỳ.
6. **Transition:** Cắt sang cuộn thứ hai ở `SC-26`.
7. **SFX:** SFX-37 vải lọng lay (rất khẽ)
8. **Music / BG:** BGM-03
9. **On-screen text:** Dòng nguồn ảnh Met.
10. **Editor notes:** Hero của khối Càn Long. Không đặt tên người dưới lọng.

### SHOT 026 — Ta đã thấy cả ba ở Tế Nam (`SC-26`, 6:27–6:51)
1. **Timecode:** 6:27–6:51 (ước tính)
2. **Voice-over:** "Cuộn thứ hai đưa ta vào một thành phố dọc Đại Vận Hà. Một cổng thành có lầu cao. Một cây cầu đá vòm cong. Một đoàn kỵ mã tiến vào cổng. Cổng thành. Cầu đá. Đoàn kỵ mã. Ta đã thấy cả ba ở Tế Nam."
3. **Visual / Asset:** VA-12 (AS-014), VA-35 (AS-015), VA-03 (AS-004)
4. **Composition:** Cổng thành có lầu, cầu đá vòm, đoàn kỵ mã vào cổng; ở câu cuối cắt nhanh về `VA-03` (cổng, cầu, đoàn kỵ mã của Tế Nam) rồi trở lại `VA-12`.
5. **Motion:** Lia theo thứ tự lời; nhát cắt về `VA-03` dài khoảng một giây.
6. **Transition:** Giữ hình sang `SC-27`.
7. **SFX:** SFX-35 vó ngựa (khẽ) khi đoàn kỵ mã vào cổng
8. **Music / BG:** BGM-03
9. **On-screen text:** `1988.350a–d`; dòng nguồn ảnh Met.
10. **Editor notes:** Hình đi trước lời: nhát cắt phải tới trước câu 'ta đã thấy cả ba'. Kiểm cú gieo ở `SC-2` và `SC-9`.

### SHOT 027 — Ba chiếc lọng (`SC-27`, 6:51–7:16)
1. **Timecode:** 6:51–7:16 (ước tính)
2. **Voice-over:** "Hoàng đế đã đổi. Họa sĩ đã đổi. Nhưng chiếc lọng vàng vẫn ở đó. Trên tường thành. Bên mép nước. Giữa đoàn người đang tiến vào cổng. Những khung cảnh khác nhau, nhưng dường như đang kể lại cùng một câu chuyện."
3. **Visual / Asset:** VA-03 (AS-004), VA-09 (AS-010), VA-12 (AS-014)
4. **Composition:** Ba khung cạnh nhau, mỗi khung là khung cắt từ ảnh gốc theo điểm ảnh thật: `VA-03` (1900, 400, 2700, 850); `VA-09` (1500, 350, 2900, 1138); `VA-12` (1700, 600, 2200, 881). Mỗi lần lời nói 'trên tường thành', 'bên mép nước', 'giữa đoàn người', chiếc lọng ở khung ấy sáng lên (`spotlight`), phần còn lại mờ đi. Lọng ở `VA-03` và `VA-12` nhỏ (khoảng 70 đến 145 px), ở `VA-09` lớn (khoảng 500 px): không cắt cho bằng nhau; lọng nhỏ của `VA-12` có thêm lớp phóng `loupe-inset` (Loupe).
5. **Motion:** Ba nhịp làm sáng ứng với ba dòng lời (khoảng 7,5; 9,2; 11 giây kể từ đầu cảnh), rồi cả ba cùng hiện (`split-compare`).
6. **Transition:** Làm tối còn một khung `VA-02` sang `SC-28`.
7. **SFX:** SFX-37 vải lọng lay (ba lần, khớp ba nhịp sáng)
8. **Music / BG:** BGM-03 (dâng)
9. **On-screen text:** Không (khung khoanh tự vẽ).
10. **Editor notes:** Rủi ro lớn nhất của phim: người xem phải nhìn ra ba chiếc lọng. Nhịp chậm, mỗi câu một hơi.


## 5. Vỡ ra

### SHOT 028 — Hearn đọc những khoảnh khắc nghi lễ (`SC-28`, 7:16–7:38)
1. **Timecode:** 7:16–7:38 (ước tính)
2. **Voice-over:** "Theo Maxwell Hearn, giám tuyển của Bảo tàng Metropolitan, những cuộn tranh này nhấn mạnh các khoảnh khắc nghi lễ để dựng hình ảnh một vị vua Trung Hoa lý tưởng. Và chuyến thăm Thái Sơn, theo ông, là cách tuyên bố công khai Khang Hy muốn làm loại vua nào."
3. **Visual / Asset:** VA-30 (AS-003)
4. **Composition:** Thái Sơn giữ chậm.
5. **Motion:** Đẩy rất nhẹ.
6. **Transition:** Sang chuỗi bằng chứng `SC-29`.
7. **SFX:** Không
8. **Music / BG:** BGM-03
9. **On-screen text:** Thẻ nguồn `Maxwell K. Hearn, dự án Metropolitan–Columbia`.
10. **Editor notes:** Hai câu nêu nguồn; hình để yên.

### SHOT 029 — Ba lựa chọn (`SC-29`, 7:38–8:06)
1. **Timecode:** 7:38–8:06 (ước tính)
2. **Voice-over:** "Nhìn lại, ta thấy cả một hành trình dài hơn hai nghìn dặm, nhưng chỉ ba mươi dặm được giữ lại trên lụa. Một đoàn người đông đúc, nhưng chiếc lọng vàng vẫn kéo ánh mắt ta về phía hoàng đế. Một ngọn núi được chọn để khép lại câu chuyện, dù Khang Hy không thực hiện lễ tế ở đó."
3. **Visual / Asset:** VA-05 (AS-025), VA-03 (AS-004), VA-30 (AS-003)
4. **Composition:** Ba nhát cắt nối nhau theo lời: bản đồ với ba mươi dặm sáng; chiếc lọng; Thái Sơn.
5. **Motion:** Ba cú cắt chậm, mỗi cú một câu.
6. **Transition:** Cuộn lùi ra ở `SC-30`.
7. **SFX:** Không
8. **Music / BG:** BGM-03
9. **On-screen text:** Không.
10. **Editor notes:** Bằng chứng đến trước kết luận. Chỉ dùng hình đã xuất hiện trước đó để người xem nhận ra.

### SHOT 030 — Điều triều đình muốn hậu thế nhớ (`SC-30`, 8:06–8:24)
1. **Timecode:** 8:06–8:24 (ước tính)
2. **Voice-over:** "Có lẽ những cuộn tranh này không chỉ ghi lại nơi các vị hoàng đế đã đi qua. Chúng còn cho ta thấy triều đình muốn hậu thế nhớ những chuyến đi ấy như thế nào."
3. **Visual / Asset:** VA-01 (AS-001)
4. **Composition:** Một đoạn cao hết chiều cao cuộn ở đầu bên trái của `VA-01` (mép lụa và hồ nước), giữ nguyên, nhạc dâng; chưa kéo lùi.
5. **Motion:** Trôi rất chậm về phía mép trái, im lặng một nhịp sau câu thứ hai.
6. **Transition:** Sang `SC-31` bằng cú kéo lùi.
7. **SFX:** Không
8. **Music / BG:** BGM-03 (dâng tới đỉnh)
9. **On-screen text:** Không.
10. **Editor notes:** Theo kịch bản khóa: `SC-30` là toàn cuộn im lặng một nhịp, cú kéo lùi (FX) nằm ở `SC-31`. Nhạc dâng tới đỉnh ở đây rồi hạ ngay ở `SC-31`.

### SHOT 031 — Lịch sử đã diễn ra, hay được lựa chọn? (`SC-31`, 8:24–8:39)
1. **Timecode:** 8:24–8:39 (ước tính)
2. **Voice-over:** "Vậy khi nhìn vào một cuộn tranh như thế này, ta đang nhìn thấy lịch sử đã diễn ra, hay lịch sử được lựa chọn để lưu truyền?"
3. **Visual / Asset:** VA-01 (AS-001)
4. **Composition:** Cuộn kéo lùi tới khi cả cuộn nằm gọn trong khung: một dải mỏng (khoảng 1.920 × 98 px) giữa nền đen; câu hỏi hiện bằng chữ trơn (không hộp) phía trên và dưới dải, lấp khung.
5. **Motion:** Kéo lùi chậm (`micro-push`, `pan-and-tilt-reveal`) trong khoảng 6 giây đầu; sau đó giữ yên, câu hỏi hiện chậm từng dòng (CH-12); im lặng ba giây sau câu.
6. **Transition:** Dải mờ đi và mép lụa chiếm cả khung ở `SC-32`.
7. **SFX:** Không (khoảng lặng ba giây)
8. **Music / BG:** BGM-03 (hạ nhẹ)
9. **On-screen text:** Câu hỏi hiện chậm từng dòng.
10. **Editor notes:** Ba giây im lặng là giả thuyết cần thử.

### SHOT 032 — Bên ngoài mép lụa (`SC-32`, 8:39–8:48)
1. **Timecode:** 8:39–8:48 (ước tính)
2. **Voice-over:** "Và điều gì đã bị bỏ lại bên ngoài mép lụa?"
3. **Visual / Asset:** VA-01 (AS-001); thẻ hồ sơ hai lớp (tự dựng)
4. **Composition:** Mép trái của `VA-01` (mép lụa) chiếm cả khung, rồi tối; thẻ hồ sơ bảo tàng hai lớp giữ bốn giây.
5. **Motion:** Phóng vào mép trái của cuộn rồi tối dần; thẻ hiện (`two-layer-card`, `end-card`).
6. **Transition:** Kết thúc: giữ thẻ, không lời kêu gọi bằng giọng.
7. **SFX:** SFX-05 hợp âm thẻ; SFX-07 âm vang kết
8. **Music / BG:** BGM-12 nhạc kết thúc
9. **On-screen text:** `Research & editorial: Objects of Asia · Narration: AI voice` (**chờ owner quyết giọng**, D-048); thẻ hồ sơ: Artist Wang Hui, Date khoảng 1698 (Met: datable to 1698), Medium ink and color on silk, Accession 1979.5a–d; chữ cam kết của kênh.
10. **Editor notes:** Câu cuối là âm thanh cuối cùng của giọng. Lời kết chưa có trong lời đọc: xem [Closing-Line-Proposal.md](../Closing-Line-Proposal.md).


## Việc tiếp theo
Owner duyệt storyboard và [09_AUDIO_DESIGN.md](../09_AUDIO_DESIGN.md) → giọng đọc → dựng nháp.
