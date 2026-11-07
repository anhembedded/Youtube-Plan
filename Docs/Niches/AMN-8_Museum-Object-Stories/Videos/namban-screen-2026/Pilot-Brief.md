# Brief — Bình phong "Người man di phương Nam đến" (AMN-8, video thử 02)

| Field | Value |
| :--- | :--- |
| Version | 0.3 (2026-11-07): cập nhật theo Lưỡi dao biên tập (D-036) và kịch bản S-2 bản 0.9 · 0.2 (2026-11-07): §1b trải nghiệm người xem, PB-22 đến PB-25 (D-035) · 0.1 (2026-11-07) |
| Status | Kịch bản S-2 bản 0.10 đã được owner duyệt (D-037); đã tạo giọng VA-03 (117,3 giây), phụ đề VA-09 và bản dựng cuối VA-11 (120,7 giây); chờ owner nghiệm thu trên điện thoại |
| Task | [EPIC-006J](../../../../../Tasks/epics/EPIC-006_derisk-museum-object-stories/incomplete/EPIC-006J_pilot-02-timed.md) ([D-032](../../../../Decisions/D-032_amn8-second-pilot-timed.md)) |
| Subject | Hiện vật số 11 của [S-1](../../Research/S1_object-shortlist.md): *Arrival of the "Southern Barbarians"*, Cleveland 1960.193, Nhật Bản, thời Momoyama, khoảng 1600 (SRC-219) |
| Next step | Owner nghiệm thu bản dựng cuối trên điện thoại và đăng theo [Publish-Pack.md](Publish-Pack.md) (ghi số phút vào [Results §1](Results.md)) |

**Hiện vật của video này** (đối chiếu trước khi dựng):

<img src="images/1960.193_web.jpg" alt="Arrival of the Southern Barbarians, Cleveland Museum of Art 1960.193" width="320">

*Arrival of the "Southern Barbarians"*, cặp bình phong sáu tấm; mực, màu và vàng trên giấy; mỗi tấm 146,7 × 337,2 cm. The Cleveland Museum of Art, số hiệu **1960.193** (mã API 136311), [trang hiện vật](https://clevelandart.org/art/1960.193). Ảnh CC0 (SRC-219), tải 2026-11-07. Ảnh ghép hai bình phong trên dưới: trên là đoàn người trên phố và nhà thờ, dưới là tàu và thuyền cập bến. Bản in 3400×3098, bản full TIFF 13751×12528 (tải khi cần phóng sâu, không lưu trong repo).

## At a glance
| | |
| :--- | :--- |
| Khán giả và lời hứa | Người xem tiếng Anh thích hiện vật và lịch sử (DS-9). Lời hứa: nhìn người châu Âu qua mắt người Nhật khoảng năm 1600, và thấy "man di" là ai trong mắt ai. Lời hứa cuối cùng chốt ở kịch bản |
| Insight | Một bức tranh về người lạ đến cũng là bức tranh về những người đứng xem: người Nhật ở cửa sổ cho biết tranh được vẽ bằng mắt ai, và điều gì làm họ kinh ngạc. Mọi cảnh Context (chữ "nanban", thành mốt, lệnh cấm, hành trình, bản sao) phải nối về ý này |
| Định dạng | Dọc 1080×1920, 61 đến 180 giây, một file cho TikTok, YouTube Shorts, Facebook Reels ([Validation-Strategy §3](../../../../Project-Management/Initiation-phase/Discover/Frameworks/Validation-Strategy.md)) |
| Khác video 01 | Tranh, không phải tượng; chuyện gặp gỡ hai thế giới, không phải "đây là ai?"; không có mạch Việt Nam (R-16, PB-9, PB-21) |
| Không làm | Nhạc |
| Xong khi | Mọi PB có trạng thái; kiểm độc lập; owner duyệt kịch bản rồi bản cuối; giờ owner ghi ở [Results §1](Results.md) |

## 1. Requirements
Trạng thái: Met, Partly, Not yet, Waiting. Tách rõ thành **1.1. Quy tắc cố định của cả kênh** (kế thừa từ [`Channel/Editorial-and-Trust.md`](../../Channel/Editorial-and-Trust.md), video nào cũng giống nhau) và **1.2. Quy tắc theo loại hiện vật & riêng của Video 02 này** (chỉ giải quyết bài toán của bình phong Namban `1960.193`, không tự động chép sang Video 03).

### 1.1. Quy tắc cố định của cả kênh (Channel-wide — áp dụng cho mọi video của `AMN-8`)
| ID | Requirement (Chuẩn cố định của kênh) | Answers | Check | Status |
| :--- | :--- | :--- | :--- | :--- |
| PB-1 | Kịch bản tổng hợp ít nhất hai nguồn ngoài bản ghi của bảo tàng, có góc riêng; không câu nào diễn lại thẻ mô tả | R-14, R-17, A10, C5 b, DS-3, CH-6 | So từng câu với bản ghi (SRC-219) | Partly: lập luận "ai đang nhìn ai" và ba nguồn ngoài bản ghi (S-2 0.10); YouTube mới kết luận (A10) |
| PB-2 | Mỗi dữ kiện truy được về một dòng F-n có nguồn; điều chưa chắc ghi là chưa chắc hoặc bỏ | R-8, CH-7 | Bảng dữ kiện S-2 §1 | Met: F-1 đến F-12 (S-2 §1); qua kiểm độc lập đối chiếu nguồn |
| PB-3 | Câu mở trong khoảng 2 giây đầu đặt một câu hỏi hoặc khoảng trống tò mò về vật, video trả lời đúng câu đó; không lặp kiểu câu mở của video liền trước | CR-43, KPI-1, DS-6 (PSY-4), R-16, AX-1 | Đọc câu mở, rồi câu trả lời; so với video 01 | Met: "Can you find the 'Southern Barbarians'?" ở giây đầu, trả lời ở SC-2 |
| PB-4 | Dài trên 60 và dưới 180 giây; có một chỗ ngoặt ở giữa | KPI-2, C5 e, CH-8 | Đo file giọng | Met: file giọng 117,3 giây, bản cuối 120,7 giây (Results §2) |
| PB-5 | Có một bài học người xem áp dụng được ngoài video (ghi rõ là cách đọc của kênh) | O4, AC5, AX-7, CH-7 | Mục trong checklist | Met: SC-11 "look for the people watching too", viết "often"; owner duyệt (D-037) |
| PB-6 | Hình có chuyển động êm theo đường thẳng (`R.move()`), không zoom lùi gây chóng mặt, kết hợp chữ trên màn hình; không trình chiếu ảnh tĩnh | R-14, C5 b, AX-12, CH-8 | Bảng lời và hình S-2 §2; `segments.py` | Met: đã dựng bản cuối v5 |
| PB-7 | Không có hình AI trông như ảnh chụp thật; khai báo AI và không giữ C2PA theo D-018, D-031, D-033 | C5 d, C5 e, R-6, AX-8, CH-9 | Kiểm từng hình; `grep -c -a c2pa` = 0 | Met: kiểm trên `amn8-02-namban-screen-v5.mp4` ra 0 C2PA |
| PB-10 | Một file xuất cho ba nền tảng, không watermark hay logo; có `Publish-Pack.md` khớp quy tắc `AX` trên điện thoại | C5 e, C5 f, KPI-6, A8, CH-5 | `check_docs.py` (mục 7d) | Met: [`Publish-Pack.md`](Publish-Pack.md) |
| PB-11 | Ghi bảo tàng là nguồn ảnh kèm5 dấu hiệu tin cậy (D-033); không dùng logo hay tên bảo tàng như lời bảo trợ | C1, C7, DS-1 (SRC-127), AX-8, CH-9 | Đọc mô tả video và thẻ đầu/cuối | Met: có dòng 0–3s, thẻ cuối 3s và `Publish-Pack.md` |
| PB-12 | Chỉ dùng ảnh CC0, ảnh miền công cộng đã kiểm giấy phép và owner duyệt, và hình tự làm | C1, C7 (D-014), CH-6 | Sổ tài nguyên S-2 §7 | Met |
| PB-13 | Owner ghi số phút từng khâu của mình; trợ lý ghi thời gian máy chạy | R-18, KPI-7, C3 (D-032) | [Results §1, §2](Results.md) | Partly: đã ghi giờ duyệt kịch bản (10 phút) và tạo giọng (1 phút, `SRC-239`); chờ giờ xem bản cuối và đăng |
| PB-14 | Giọng nằm trong gói ElevenLabs Starter đã duyệt (Nichalia Schwartz, Eleven v4) | R-4, C2, DS-5 (D-006, D-025), CH-8 | Số ký tự kịch bản | Met: 1.933 ký tự / credit (Results §2, SRC-239) |
| PB-15 | Kiểm độc lập 2 lăng kính (dữ kiện & chính sách; người xem & biên tập) tối đa 2 vòng trước khi owner xem | R-17, C5 c, D-035, CH-7 | S-2 §9, §10 | Met: đã qua kiểm độc lập và owner duyệt bản 0.10 (D-037) |
| PB-16 | Không lời kêu gọi follow trong loạt thử, để KPI-3 so được giữa các video (chỉ đổi một biến) | KPI-3, A12, R-12 | Đọc kịch bản | Met |
| PB-17 | Giọng AI đọc đúng tên riêng và thuật ngữ nước ngoài bằng IPA; chỉ dùng thẻ giọng đã chấp nhận | R-8, KPI-2, AX-10, CH-8 | S-2 §3, §4; owner nghe | Met: đã tạo file giọng VA-03 |
| PB-18 | Mọi tài nguyên có một dòng nguồn và giấy phép, mỗi cái một mã VA-n | C1, C7, DS-1 | S-2 §7 | Met |
| PB-19 | Chữ nằm trong vùng an toàn của giao diện từng nền tảng (`0 px` tràn ngoài `[120, 960]`); không che vùng mặt nhân vật/tượng đã khai báo bảo vệ; phụ đề đọc được | KPI-1, KPI-2, C5 e, C5 f, CH-8 | Chế độ `check` và ảnh tờ liên hoàn | Met: `segments.py check` báo 0 lỗi tràn vùng an toàn và 0 lỗi đè vùng mặt |
| PB-20 | Khâu dựng thuê ngoài theo gói giao việc (dự phòng khi không dựng bằng công cụ của kênh) | R-19, C1, C7, AC3 (D-021) | Editor-Brief §8 | Không dùng: trợ lý dựng bản cuối (D-028, D-030) |
| PB-21 | Không giống hàng làm theo khuôn: có lập luận riêng của kênh; khác video liền trước về cấu trúc cảnh, câu mở và chữ tiêu đề | R-14, R-17, C5 b (SRC-189), CH-7 | Kiểm độc lập so với video 01 | Met: kiểm độc lập xác nhận khác cấu trúc video 01 |
| PB-22 | Không có đoạn nghe như kết thúc trước khoảng 80% thời lượng; đoạn chuyển ở giữa là bản lề mở sang nửa sau | AX-2, KPI-2, CH-7 | Kiểm người xem; biểu đồ giữ người xem | Met: SC-9 là bản lề, bài học ở cuối (SC-11) |
| PB-23 | Mỗi cảnh một ý chính, khoảng 40 từ trở xuống; ý thứ hai thì tách nhịp hình | AX-3, AX-5, KPI-2, CH-7 | Đếm từ từng SC (S-2 §2) | Met: mọi cảnh ≤ 34 từ (tổng 290 từ) |
| PB-26 | Mỗi cảnh ghi tầng (S, C, I); áp dụng Lưỡi dao biên tập (D-036: cắt bỏ chi tiết phụ không phục vụ Insight); câu kết quay về Insight | AX-11, AX-7, KPI-2, CH-7 | Kiểm người xem đọc từng cảnh | Met: kết ở SC-11 quay về những khuôn mặt bên cửa sổ |

### 1.2. Quy tắc theo Loại Hiện vật & Riêng của Video 02 (`namban-screen-2026` — không chép máy móc sang Video 03)
| ID | Requirement (Riêng của Bình phong Namban `1960.193`) | Answers | Check | Status |
| :--- | :--- | :--- | :--- | :--- |
| PB-8 | **[Riêng Video 02 — Từ nhạy cảm lịch sử]** Nói về người châu Âu, nhà truyền giáo và người Nhật bằng giọng tôn trọng; chữ `"barbarians"` là tên gọi dịch từ *nanban* thời đó, luôn đặt trong ngoặc kép hoặc kèm giải thích, không dùng để chê ai; không tách riêng người da màu trong đoàn vì chưa có nguồn học thuật | R-15, DS-7, CH-7 | Đọc lại S-2; kiểm độc lập | Met: owner đã duyệt bản 0.10 (D-037) |
| PB-9 | **[Riêng Video 02 — Dạng chuyện & biến đối chứng]** *"Đi tìm trong tranh — ai đang nhìn ai"* (tranh gặp gỡ hai thế giới, không có mạch Việt Nam để đo đối chứng `DS-2`, `DS-10` với Video 01) | R-16, DS-2, DS-10 | Một dòng ở S-2 At a glance | Met |
| PB-24 | **[Riêng Video 02 — Đồ họa minh họa lời hứa]** Điều lời kể hứa thì hình cho thấy bằng 3 tài nguyên riêng: (1) ở SC-6: con tàu Bồ Đào Nha bị chặn (hạ nhẹ độ sáng nền 20% dưới thẻ năm `1639`, giữ nguyên màu sắc gốc của hiện vật) rồi chuyển sang **bản đồ địa lý miền công cộng vùng vịnh Nagasaki** ghim vị trí đảo nhân tạo `Dejima` (`VA-04`, Natural Earth / OpenStreetMap, năm `1641`); (2) ở SC-10: hình bóng người cao `1,7 m` (`VA-07`) đặt cạnh tấm bình phong vẽ đúng tỷ lệ hình học và ghi rõ đủ hai chiều **`3.37 M WIDE × 1.47 M HIGH`**; (3) ở SC-8: ba nhịp trên bản gốc (`"ORIGINAL · CLEVELAND"` $\rightarrow$ `"2025: A HIGH-RESOLUTION COPY"` $\rightarrow$ `"GILDED IN KYOTO"` hòa hình sang mảng vàng lá $\rightarrow$ `"THE COPY → NAGASAKI"`, kèm dòng chú thích nhỏ gọn góc dưới `"Shown here: the c. 1600 original in Cleveland"` khi nói về bản sao 2025) | AX-6, CH-8 | Kiểm trên bản dựng v10 | Met |
| PB-25 | **[Riêng Video 02 — Tiêu đề]** Nêu đúng Insight của bức bình phong (người Nhật đứng xem châu Âu đến: *"A 400-Year-Old Painting of Japan Watching Europe Arrive"*), không chỉ ghi tên vật và năm | AX-1, AX-7, KPI-1 | Đọc tiêu đề ở `Publish-Pack.md` | Met |
| PB-27 | **[Loại hiện vật: Tranh đại cảnh nhiều tấm (`orient_from_wide = True`) + Phân cảnh riêng Video 02]** Cặp bình phong gồm 2 mặt phẳng tấm tranh riêng biệt (`UPPER_SCREEN` `y: 0..1520` và `LOWER_SCREEN` `y: 1570..3098`) với hơn 300 nhân vật. Áp dụng Mô hình chuyển cảnh và Ngân sách chuyển động (`AX-12`): (1) `SC-1` giữ toàn cảnh 2 tấm (`WIDE`) để người xem tự tìm; (2) `SC-2` zoom từ `WIDE` vào đoàn rước (`HATS`), giữ cận cảnh đọc chi tiết rồi **lia ngang (`PAN`) dọc con phố trên cùng tấm bình phong trên** sang nhóm giáo sĩ (`PRIESTS_BOX`) mà không nhảy về toàn cảnh; (3) `SC-3` mở từ tấm dưới (`LOWER_WIDE`), zoom vào thân tàu rồi tilt dọc lên cột buồm; (4) `SC-9` dùng khung trung cảnh con phố tấm trên (`UPPER_WIDE`, `ch = 1400`) để hai nhóm *Arrivals* và *Watchers* hiện rõ trên màn hình điện thoại; (5) `SC-5` giữ cận cảnh trang phục mũ rộng vành / quần phồng $\ge 3,2\text{ giây}$ rồi hòa hình (`crossfade`) về cuối cảnh; (6) kiểm tự động `test_orient_rules()` bảo đảm không có cú cắt nhảy đột ngột giữa hai góc cận rời rạc hoặc lia cận cảnh xuyên qua khe ghép hai tấm | AX-12, KPI-2 (SRC-242, SRC-243, SRC-247) | `segments.py check` (kèm regression suite `test_orient_rules()`); ảnh tờ liên hoàn | Met trên bản dựng v10: `check` và 8 regression test đạt 100%; chờ owner xem |
| PB-28 | **[Riêng Video 02 — Rọi sáng và âm thanh, owner duyệt thử]** Khi lời kể gọi tên một chi tiết, chi tiết đó sáng, phần còn lại của tranh tối đi (mũ rộng vành, thầy tu áo đen ở SC-2; khuôn mặt ở cửa sổ ở SC-4, SC-11; SC-5, SC-9); tiếng động lấy từ thư viện dùng chung [`Channel/SFX/README.md`](../../Channel/SFX/README.md) (`CH-11`: `SFX-01`..`SFX-04`, D-039) | AX-6, AX-7, AX-3, KPI-2, CH-11 (SRC-244, SRC-246) | Ảnh tờ; owner xem | Met trên bản dựng v9: rọi sáng ở SC-2, SC-4, SC-5, SC-9, SC-11; 24 tiếng động (D-039); kiểm độc lập hai vòng (S2 §10); chờ owner tải `SFX-01`..`SFX-04` vào `Channel/SFX/` và nghiệm thu |

## 1b. Trải nghiệm người xem
Mỗi nguyên tắc AX của ngách ([Discover AMN-8 §4.7a](../../Research/Discover.md)): người xem nhận được ở đâu trong video này. Giây đo thực tế theo phụ đề `VA-09` và bản dựng cuối `VA-11` (120,7 giây).

| AX | Ở đâu trong video này | PB | Đọc sau khi đăng |
| :--- | :--- | :--- | :--- |
| AX-1 | SC-1, 0–2 giây: "Can you find the 'Southern Barbarians' in this pair of Japanese screens…" trên ảnh cả cặp bình phong | PB-3, PB-25 | KPI-1 |
| AX-2 | Câu hỏi "man di là ai" trả lời ở SC-2 (6–17s); "vì sao man di" mở ở SC-3 (17–30s), dẫn tới "ai đang nhìn ai" ở SC-4 (39–51s); SC-9 (51–59s) là bản lề không có câu kiểu kết; bài học ở cuối (SC-11, 107–121s) | PB-22 | Biểu đồ giữ người xem ở 51–59 giây (SC-9) |
| AX-3 | Đổi không gian hình: đám đông (SC-1, 2) → tàu (SC-3) → lùi ra độ lớn (SC-10) → người ở cửa sổ (SC-4) → hai khung (SC-9) → cả hai bình phong (SC-5) → bản đồ Dejima (SC-6) → thẻ đường đi trên tranh (SC-7) → thẻ đối xứng (SC-8) | PB-6, PB-23 | Biểu đồ theo cảnh (Results §3a) |
| AX-4 | SC-10: mỗi tấm rộng 3,37 m × cao 1,47 m đặt cạnh hình người 1,7 m đúng tỷ lệ hình học, hơn 300 nhân vật | PB-6, PB-24 | KPI-4 |
| AX-5 | Cả bài: "you", câu ngắn (D-034) | PB-23 | KPI-2 |
| AX-6 | SC-6 bản đồ địa lý vịnh Nagasaki / Dejima (`VA-04`); SC-8 thẻ "ORIGINAL · CLEVELAND" và "THE COPY → NAGASAKI" kèm chú thích bản gốc | PB-24 | Kiểm trên bản dựng |
| AX-7 | SC-4 phát hiện người đứng xem; SC-11 "look for the people watching too", viết "often" | PB-5 | KPI-3; bình luận |
| AX-8 | Dòng "Real museum photograph" 0–3 giây; thẻ hiện vật cuối; khối mô tả (D-033) | PB-11 | Bình luận |
| AX-9 | Bình luận ghim: "What caught your eye first…" | PB-10 | Bình luận trên 1.000 lượt xem |
| AX-10 | "Nanban" và "Dejima" được giải thích ngay trong câu; kiểm người xem | PB-17 | Kiểm của người xem |
| AX-11 | Tầng từng cảnh ghi ở S-2 §2 (S, C, I); mỗi cảnh C có câu nối về Insight; kết ở SC-11 quay về người đứng xem | PB-26 | Biểu đồ giữ người xem ở các cảnh C (SC-5 đến SC-8) |
| AX-12 | Mở bằng cả cặp bình phong rồi zoom vào đoàn người và lia ngang dọc con phố sang nhóm giáo sĩ trên cùng tấm trên (SC-2); tàu ở tấm dưới tilt dọc lên cột buồm (SC-3); cửa sổ lia lên ban công (SC-4); bản lề trung cảnh con phố tấm trên (SC-9); hòa hình (`crossfade`) mượt ở cuối SC-5, SC-8, SC-11 | PB-27 | Biểu đồ giữ người xem quanh các chỗ chuyển khung (Results §3a) |

## 2. Coverage of known items
| Item | Covered by |
| :--- | :--- |
| R-1, R-2, R-3, R-9, R-10 | Rủi ro của các ngách và kế hoạch cũ; không áp cho video này |
| R-4, DS-5 | PB-14 |
| R-5 | Không áp cho kịch bản: RPM, quyết ở Plan |
| R-6 | PB-7 |
| R-7, R-11, R-13, DS-8 | Không áp cho kịch bản: ngưỡng và đường kiếm tiền (C5 a) |
| R-8 | PB-2, PB-17 |
| R-12, A12 | PB-16 |
| R-14, R-17, A10, DS-3 | PB-1, PB-6, PB-15, PB-21 |
| R-15, DS-7 | PB-8; nguồn gốc trước 1970 đã kiểm ở S-1 (Nagami Takutaro, Nagasaki; Mayuyama; bảo tàng mua 1960) |
| R-16 | PB-3, PB-9, PB-21 |
| R-18 | PB-13 |
| R-19 | PB-20 |
| DS-1 | PB-11, PB-12, PB-18 |
| DS-2, DS-10 | Video này không có mạch Việt Nam; so KPI với video 01 cho biết góc Việt Nam có giúp không |
| DS-4 | Không áp cho một video: độ lớn loạt thử, Plan |
| DS-6 | PB-3 |
| DS-9 | Khán giả ở At a glance |
| C5 a | Không áp cho kịch bản |
| C5 b, C5 c | PB-1, PB-6, PB-15, PB-21 |
| C5 d | PB-7 |
| C5 e | PB-4, PB-7, PB-10, PB-19 |
| C5 f | PB-10, PB-19 |
| A8 | PB-10 |

## 2a. Truy vết mục tiêu
| ID | Video này góp gì | Đo bằng gì, khi nào | Chỉ chứng minh được khi |
| :--- | :--- | :--- | :--- |
| O1 | Không vi phạm chính sách kiếm tiền (PB-7, PB-11, PB-12, PB-15, PB-18, PB-21) | Kiểm độc lập; nhãn AI theo D-031 | Cả kênh (SRC-193) |
| AC1 | Như O1 | Trạng thái Partner Program | Cả kênh |
| O2 | Giờ owner từng khâu theo quy trình đã viết (PB-13, KPI-7) | Results §1, §2 | Trung vị cần thêm video của loạt thử |
| AC3 | Như O2 | Như O2 | Như O2 |
| O3 | Mỗi lựa chọn mới của video có decision record | Nhật ký quyết định | Video này |
| AC4 | Như O3 | Như O3 | Video này |
| O4 | Bài học của video (PB-5) | Kịch bản owner duyệt | Video này |
| AC5 | Như O4 | Như O4 | Video này |
| O5 | Thêm một điểm số liệu KPI-1 đến KPI-4; so với video 01 | Sau khi đăng, e.g. 7 ngày | Cả loạt thử |
| AC6 | Như O5 | Như O5 | Cả loạt thử |

## 3. Open points
- Nguồn thứ hai cho kịch bản: TODO → De-risk phase (bước dữ kiện): tìm bài học thuật hoặc trang bảo tàng khác về bình phong namban; mỗi nguồn lưu ở `Docs/Evidence/` và có dòng SRC.
