# 10 — Voice Production — Cuộn tranh Nam tuần, video dài 16:9 (`southern-tour-scrolls-2026`, `AMN-8`)

| Field | Value |
| :--- | :--- |
| Version | 0.1 (2026-11-17) |
| Status | **Nháp để owner duyệt.** Bản thiết kế toàn bộ quá trình sản xuất giọng đọc tiếng Việt của video dài. **Chưa có giọng nào được tạo**; tài liệu này không tạo giọng và không chi tiền: việc tạo giọng và chọn giọng là của owner (chi tiền và chọn công cụ là quyết định của owner). Căn cứ: kịch bản khóa [vi/S2_script_vi.md](vi/S2_script_vi.md) 1.4, [08_STORYBOARD.md](08_STORYBOARD.md), [09_AUDIO_DESIGN.md](09_AUDIO_DESIGN.md), [D-025](../../../../Decisions/D-025_amn8-pilot-voice-nichalia-schwartz.md), [D-048](../../../../Decisions/D-048_amn8-vietnamese-track-tiktok.md), [D-055](../../../../Decisions/D-055_amn8-voice-first-narration-and-owner-read-aloud.md), [D-102](../../../../Decisions/D-102_amn8-narrator-guide-no-added-facts.md), gói [pack.json](../../pack.json) |

## At a glance
| | |
| :--- | :--- |
| Là gì | Bảy module: danh tính giọng, hướng kể, chú thích diễn xuất từng cảnh, hướng dẫn phát âm, tạo giọng, kiểm chất lượng, bàn giao cho người dựng |
| Điều chưa quyết (của owner) | **Giọng nào** cho bản tiếng Việt của video dài (cùng giọng với Short, owner tự đọc, hay giọng mới); **model và thông số**; **ngân sách tạo giọng** (chi tiền). Xem mục 1.3 và mục 10 |
| Khối lượng | Lời đọc khoảng 1041 chữ (3717 ký tự không tính khoảng trắng), 32 đoạn, một đoạn mỗi cảnh; ước tính khoảng 5 phút giọng thuần ở tốc độ 3,37 chữ mỗi giây của Short (đo trên giọng Short, xem mục 1.2); cộng khoảng nghỉ và các đoạn hình ít lời thành khoảng 8:48 (ước tính, chưa đo) |
| Chờ | Owner quyết giọng và ngân sách; owner đọc to bản khóa (D-055, chưa làm); mẫu thử ba cảnh đầu (mục 5.2) trước khi tạo cả 32 đoạn |
| Tiếp theo | Owner quyết → mẫu thử → tạo 32 đoạn → kiểm máy rồi kiểm tai → bàn giao → dựng nháp |

## 0. Bốn tài liệu và ranh giới giữa chúng
| Tài liệu | Trả lời | Không chứa |
| :--- | :--- | :--- |
| Kịch bản khóa ([vi/S2_script_vi.md](vi/S2_script_vi.md), khối lời đọc ở mục 4; bản đọc ở [vi/S2_voice-text_vi.md](vi/S2_voice-text_vi.md)) | Người dẫn chuyện **nói gì** | Cách nói, mức âm, hình |
| **10 Voice Production (tài liệu này)** | Người dẫn chuyện **nói như thế nào**, tạo và kiểm giọng ra sao, bàn giao thế nào | Mức nhạc, ducking, SFX (09); hình (08); lời đọc (kịch bản) |
| [09 Audio Design](09_AUDIO_DESIGN.md) | Giọng **tương tác** với nhạc nền, SFX, ambience ra sao | Chỉ dẫn diễn xuất |
| [08 Storyboard](08_STORYBOARD.md) | Giọng xuất hiện **lúc nào**, đi cùng hình nào | Chỉ dẫn diễn xuất, mức âm |

Quy tắc giữ ranh giới: **chỉ dẫn diễn xuất** (cảm xúc, nhấn, nghỉ khi đọc) nằm ở tài liệu này và **không** được chèn vào khối lời đọc của kịch bản (khối đó phải sạch để máy kiểm). **Chỉ dẫn hậu kỳ** (mức nhạc dưới giọng, ducking, đổi mốc, loudness) nằm ở 09 và ở bước dựng; giọng bàn giao ở dạng **chưa xử lý hậu kỳ** (mục 7).

## 1. Module 1 — Voice Identity
### 1.1. Điều đã có (Fact)
- **Chưa có chỗ nào trong repo ghi rõ giọng tiếng Việt đã dùng cho bản Short** (tên giọng, model, thông số). Owner xác nhận 12 clip của Short là **giọng tổng hợp** (chat 2026-11-16, ghi ở `Results.md`); thẻ cuối ghi "Giọng đọc: AI" và owner giữ dòng đó.
- Bản tiếng Anh của Short dùng giọng **Nichalia Schwartz - Bright and Friendly**, model **Eleven v4**, gói ElevenLabs Starter ([D-025](../../../../Decisions/D-025_amn8-pilot-voice-nichalia-schwartz.md)); tên tệp xuất ghi `pvc_s50_sim75_v4` (đọc từ tên tệp: nhiều khả năng là giọng đã chọn, độ ổn định 50, độ giống 75, model v4; **chưa đối chiếu với màn hình cài đặt**).
- Quy tắc kênh: giọng đọc đi đầu, nhạc dưới giọng (`CH-11`, D-135); loudness −14 LUFS, đỉnh −2,0 dBTP ([pack.json](../../pack.json)); khai báo giọng AI (D-018, D-048).
- Quy tắc người kể: người dẫn đường qua lịch sử, **không phải giáo sư, không phải người đọc tin**; giọng bình tĩnh, tự tin, kiềm chế; không thêm dữ kiện ngoài nguồn ([D-102](../../../../Decisions/D-102_amn8-narrator-guide-no-added-facts.md), `CH-16`; D-066: bỏ lời hứa đọc thành tiếng vì nghe "cải lương").

### 1.2. Đặc tính giọng mục tiêu (Assumption, owner chỉnh bằng tai)
| Thuộc tính | Mục tiêu | Vì sao |
| :--- | :--- | :--- |
| Chất giọng | Trầm ấm vừa, rõ chữ, không khàn, không "phát thanh viên" | Người dẫn đường, không phải đọc tin (D-102) |
| Tuổi cảm nhận | Khoảng 35 đến 50 (cảm nhận, không phải số đo) | Người am hiểu nhưng không giảng giải (A, chưa kiểm) |
| Giọng vùng | Giọng Việt chuẩn, không kịch, không nặng vùng; **Bắc hay Nam owner quyết** | Tên Hán-Việt đọc nhất quán; hai giọng khác nhau ở một số âm (chưa kiểm) |
| Tốc độ | Khoảng 3,3 đến 3,4 chữ mỗi giây trong từng đoạn (đo: 550 chữ trong 163 giây giọng thuần của Short, tức 3,37), cộng khoảng nghỉ theo gói (mục 7); chậm hơn ở chương 3 và 5 | Phù hợp tai người nghe suy ngẫm; số đo từ Short, không từ video này |
| Tính cách | Tò mò, điềm tĩnh, hơi hoài nghi lành mạnh, không cường điệu | Khớp trục tư tưởng "lịch sử được lựa chọn" |
| Không được | Kịch tính giả, giọng quảng cáo, giọng ru ngủ, giọng thơ ngâm | D-066, D-102 |

### 1.3. Điều owner cần quyết (Open question)
| Quyết định | Phương án | Khuyến nghị |
| :--- | :--- | :--- |
| Giọng tiếng Việt của video dài | (a) cùng giọng tổng hợp đã dùng cho Short, để cả kênh nhất quán; (b) owner tự đọc (D-045 đã làm cho AMN-11); (c) chọn giọng mới | (a), với điều kiện owner ghi tên giọng, model, thông số vào mục 5.1 để lần sau tạo lại đúng |
| Model và thông số | giữ model của Short; hoặc model mới hỗ trợ tiếng Việt tốt hơn | **Kiểm trên ElevenLabs** xem model nào đọc tiếng Việt có thanh điệu tự nhiên; tài liệu này **chưa kiểm** khả năng tiếng Việt của từng model |
| Chi tiền | ghi số ký tự ở mục 5.3; owner biết giới hạn gói | Owner duyệt trước khi tạo (chi tiền là quyết định của owner) |

## 2. Module 2 — Narration Direction
**Hướng tổng:** người dẫn đường điềm tĩnh, tò mò, suy tư; nói **với** người xem, không nói **cho** người xem; không bao giờ biết nhiều hơn nguồn: chỗ nguồn im (`Các nguồn không nêu tên ông`, `Tên của họ, các nguồn không nêu`) phải nghe là **sự dừng lại trung thực**, không phải bí ẩn kịch tính.

### 2.1. Đường cong giọng theo năm chương
| Chương (cảnh) | Giọng | Tốc độ và âm vực | Nghỉ |
| :--- | :--- | :--- | :--- |
| 1 Kinh ngạc (`SC-1` đến `SC-5`) | Tò mò nhẹ, gần như thì thầm ở câu hỏi đầu | Chậm, âm vực vừa; `SC-4` mở ra ở `mười bốn mét` | 2 s sau `SC-1`; dài sau `SC-4` |
| 2 Khám phá (`SC-6` đến `SC-14`) | Tự tin dẫn đường, đều như đi | Nhịp đều; chậm hẳn ở `SC-8`; thưa ở `SC-10` | Thưa; ngắt mỗi dòng |
| 3 Nghi ngờ (`SC-15` đến `SC-23`) | Hạ xuống, kiềm chế, không cáo buộc | Chậm hơn chương 2; âm vực thấp | Dài hơn sau câu ngắn (`SC-19`) |
| 4 Tái diễn giải (`SC-24` đến `SC-27`) | Nhận ra, sáng lên nhẹ rồi chắc | Nhịp ngắn khớp nhát cắt; chậm nhất ở `SC-27` | Mỗi dòng một hơi |
| 5 Vỡ ra (`SC-28` đến `SC-32`) | Suy ngẫm, ấm, mềm | Chậm dần tới `SC-32`, âm vực hạ | Ba giây trước câu cuối |

### 2.2. Điều cấm
- Không nhấn mạnh dữ kiện bằng giọng kịch ("và bạn biết không…"); không gán cảm xúc cho nhân vật khi nguồn không nói.
- Không lên giọng ở câu khẳng định; câu hỏi chỉ lên nhẹ ở cuối.
- Câu nêu nguồn (`Theo…`, `…kể rằng`) nói rõ, đều, **không hạ thấp như thể chê** nguồn.

## 3. Module 3 — Performance Annotation (từng cảnh)
Chỉ dẫn diễn xuất, không phải lời đọc. Số chữ lấy từ khối lời đọc khóa. Cột nhấn là các từ cần giọng rõ hoặc nặng hơn nhẹ; cột nghỉ ghi chỗ cần nghỉ thêm ngoài khoảng nghỉ theo gói.

| Cảnh | Ý đồ | Cảm xúc và nhịp | Nhấn | Nghỉ |
| :--- | :--- | :--- | :--- | :--- |
| `SC-1` (8 chữ) | Mở bằng câu hỏi, gần như tự hỏi | tò mò nhẹ, chậm | `ai`, `lọng vàng` | 2 s sau câu |
| `SC-2` (21 chữ) | Dẫn mắt người xem qua từng vật | ấm, chậm, từng cụm | `lọng` | ngắt sau `cổng thành`, `cầu đá` |
| `SC-3` (29 chữ) | Nêu nguồn của danh tính | điềm tĩnh, rõ chữ | `Khang Hy`; năm đọc chậm | nghỉ ngắn trước `dưới chiếc lọng ấy` |
| `SC-4` (17 chữ) | Chuyển quy mô: nhỏ rồi lớn | hạ ở `chi tiết nhỏ`, mở ra ở `mười bốn mét` | `mười bốn mét` | nghỉ dài sau câu hai (hình thước) |
| `SC-5` (19 chữ) | Lời hứa khám phá, chưa lộ luận điểm | nhẹ, tò mò, một hơi | `rất khác` | nghỉ ngắn cuối cảnh |
| `SC-6` (52 chữ) | Kể hành trình, nhịp đều như đi | đều, rõ | `bảy mươi hai ngày`, `hơn hai nghìn dặm` | ngắt mỗi dòng |
| `SC-7` (44 chữ) | Bối cảnh gọn, không giảng | trung tính, rõ nguồn | `người Mãn`, `truyền thống` | nghỉ ngắn giữa hai câu |
| `SC-8` (35 chữ) | Khoảnh khắc nghịch lý quy mô | chậm, hạ giọng, kiềm chế | `hai nghìn dặm`, `ba mươi dặm` | nghỉ trước `Từ Tế Nam tới Thái Sơn` |
| `SC-9` (38 chữ) | Mở cuộn, bắt đầu đi | nhẹ nhàng, không vội | `từ bên phải` | ngắt giữa ba câu |
| `SC-10` (39 chữ) | Trải nghiệm mở cuộn, để hình dẫn | thưa, gần như thì thầm | `từng đoạn` | nghỉ dài giữa các dòng (cảnh ít lời) |
| `SC-11` (7 chữ) | Một câu: ngọn núi hiện | ngạc nhiên rất nhẹ | `ngọn núi` | nghỉ sau |
| `SC-12` (51 chữ) | Giải nghĩa ngắn rồi nêu nguồn | điềm tĩnh | `phong thiện` rõ chữ | ngắt trước câu nêu nguồn |
| `SC-13` (23 chữ) | Liệt kê theo hình | nhịp khớp hình, từng cụm | `cổng nhiều lớp`, `chiếc bàn` | ngắt mỗi dòng |
| `SC-14` (30 chữ) | Bước ngoặt đầu tiên | hạ ở `một điều lạ`, câu hỏi lên nhẹ | `không thực hiện nghi lễ tế` | hạ gần ngừng quanh `không` (2 đến 3 s với nhạc) |
| `SC-15` (15 chữ) | Chuyển sang câu hỏi sâu hơn | chậm, rõ | `Ai đã vẽ` | nghỉ trước câu hỏi |
| `SC-16` (35 chữ) | Nêu người vẽ rồi cú vắng mặt | trung tính rồi hơi nặng | `không đi cùng đoàn xa giá` | nghỉ trước `Nhưng` |
| `SC-17` (42 chữ) | Hệ quả: cảnh là dựng lại | chậm, kiềm chế | `không phải`, `dựng lại` | ngắt giữa hai câu |
| `SC-18` (42 chữ) | Quy trình, từng bước | rõ, đều | `trình lên hoàng đế`, `chỉ khi nhà vua duyệt` | ngắt mỗi bước |
| `SC-19` (9 chữ) | Câu ngắn nhất của phim | thấp, như nói một mình | `sau sự đồng ý` | nghỉ dài sau câu |
| `SC-20` (33 chữ) | Mở rộng: không phải một người | rõ nguồn, rồi hạ giọng | `một đội họa sư`; `các nguồn không nêu` | nghỉ trước `Tên của họ` |
| `SC-21` (20 chữ) | Suy ngẫm sau chuỗi bằng chứng | thấp, chậm | `dựng lại có kiểm soát` | nghỉ sau |
| `SC-22` (48 chữ) | Hỏi rồi nêu cách cất giữ | lên nhẹ ở câu hỏi, rồi thận trọng ở `Rất có thể` | `không được trưng bày`, `ít người` | ngắt mỗi câu |
| `SC-23` (18 chữ) | Nghịch lý: làm công phu mà không ai thấy | chậm, tiếc nhẹ, không bi lụy | `tám năm`, `ngoài tầm mắt` | nghỉ ngắn trước `lại` |
| `SC-24` (38 chữ) | Đổi chương: sang ba cuộn | sáng lên nhẹ ở `không nằm một mình` | `Metropolitan`, `Càn Long` | nghỉ ngắn sau câu một |
| `SC-25` (51 chữ) | Quan sát lọng cuộn thứ nhất | kể chậm từng chi tiết | `lại thấy một chiếc lọng vàng`; `Các nguồn không nêu tên ông` kiềm chế, không đoán | ngắt mỗi dòng |
| `SC-26` (47 chữ) | Khoảnh khắc nhận diện | nhịp ngắn khớp nhát cắt, rồi chắc | `Ta đã thấy cả ba ở Tế Nam` | nghỉ trước câu cuối |
| `SC-27` (43 chữ) | Motif thành luận điểm | từng dòng một hơi, chậm | `vẫn ở đó`; ba chỗ lọng | nghỉ mỗi dòng ba chỗ lọng; chậm nhất ở câu cuối |
| `SC-28` (51 chữ) | Nêu nguồn: Hearn | điềm tĩnh, rõ nguồn | `Maxwell Hearn`, `vua Trung Hoa lý tưởng` | ngắt giữa hai câu |
| `SC-29` (61 chữ) | Gom bằng chứng | chậm, ba nhịp | `hai nghìn dặm`, `ba mươi dặm`, `chiếc lọng`, `ngọn núi` | nghỉ giữa ba câu |
| `SC-30` (36 chữ) | Suy ngẫm, kết luận mềm | thấp, ấm | `muốn hậu thế nhớ` | nghỉ ngắn sau |
| `SC-31` (28 chữ) | Câu hỏi mở cho người xem | chậm, lên nhẹ cuối câu | `lịch sử đã diễn ra`, `được lựa chọn` | nghỉ 3 s sau |
| `SC-32` (11 chữ) | Câu cuối của cả phim | chậm nhất, hạ xuống, không lên giọng hỏi | `bị bỏ lại`, `mép lụa` | để im sau câu (thẻ cuối hiện) |

**Thẻ diễn xuất của công cụ (nếu dùng):** mặc định **không dùng thẻ**; ngắt câu bằng dấu câu và dòng trống trong khối lời đọc. Nếu bản tạo giọng cần thẻ, chỉ thêm vào bản tạo giọng (không vào kịch bản khóa) và chạy `strip_voice_tags.py ... --check` để chắc không lọt thẻ bị cấm (`inhales deeply`, `sighs`, `annoyed`, `serious`).

## 4. Module 4 — Pronunciation Guide
Cách đọc là **đề xuất, phải nghe thử**; cột "rủi ro" là điều giọng tổng hợp dễ đọc sai. Chỗ tôi chưa chắc ghi "hỏi owner hoặc thử".

| Từ | Cách đọc đề xuất | Rủi ro | Cách xử lý |
| :--- | :--- | :--- | :--- |
| Khang Hy, Càn Long, Vương Huy, Từ Dương | đọc Hán-Việt như viết | Đọc thành chữ lạ, sai thanh | Thử riêng từng tên; nếu sai, viết lại bằng chữ gần âm **chỉ trong bản tạo giọng** |
| Tế Nam, Thái Sơn, Sơn Đông, Bắc Kinh | Hán-Việt | `Tế` lẫn với `tế` (tế núi, tế trời đất) | Thử cặp `Tế Nam` và `tế núi` |
| Đại Vận Hà, Hoàng Hà, Trường Giang | Hán-Việt | Ngắt sai chỗ | Thử đọc liền |
| Dương Châu, Nam Kinh, Tô Châu, Hàng Châu | Hán-Việt | Không có trong lời đọc khóa (chỉ trên bản đồ) | Không cần |
| phong thiện | `phong thiện` | Hiểu thành từ khác | Thử; nếu sai thì tách `phong`, `thiện` |
| người Mãn, nhà Thanh | Hán-Việt | `Mãn` dễ bị bỏ dấu ngã | Thử |
| Metropolitan | `Mê-trô-pô-li-tần` (đã ghi trong bảng tên của kịch bản, thử giọng) | Đọc kiểu Anh nặng | Thử, chọn bản tự nhiên nhất |
| Humanities | `Hiu-ma-ni-tiz` (đề xuất, hỏi owner hoặc thử) | Đọc sai nhấn | Thử |
| Columbia, New York | `Cô-lum-bi-a`; `Niu Yoóc` hoặc giữ nguyên (kịch bản giữ nguyên `New York`) | Lẫn kiểu đọc | Thử, chốt một kiểu cho cả phim |
| Maxwell Hearn | đọc nguyên tên (hỏi owner hoặc thử) | Đọc Việt hóa gượng | Thử |
| Số và năm | Đã viết bằng chữ trong lời đọc (`một nghìn sáu trăm tám mươi chín`) | Đọc "một nghìn" khác "một ngàn" | Giữ đúng chữ trong lời đọc |
| Đơn vị | `mười bốn mét`, `hai nghìn dặm`, `ba mươi dặm` | Không | Giữ |

**Sổ phát âm sống:** mỗi từ sau khi thử ghi lại ở mục 6.3 (cột đã chốt) để mọi đoạn dùng cùng một kiểu đọc.

## 5. Module 5 — Voice Generation
### 5.1. Hồ sơ cấu hình (owner điền trước khi tạo)
| Trường | Giá trị |
| :--- | :--- |
| Công cụ, gói | ElevenLabs, gói do owner đang dùng (**chưa ghi trong repo**) |
| Giọng | **Owner điền** (phương án 1.3) |
| Model | **Owner điền** |
| Độ ổn định, độ giống, phong cách, tốc độ | **Owner điền**; giữ cố định cả 32 đoạn |
| Ngày tạo, người tạo | owner |

### 5.2. Cách chia đoạn và thứ tự
- **Một đoạn mỗi cảnh** (`SC-1` đến `SC-32`), đúng khối lời đọc 1 cảnh = 1 đoạn: khớp công cụ ghép giọng (`video-join-voice` đọc `SC-1.mp3`, `SC-2.mp3`...), khớp cách làm Short (12 đoạn).
- **Không ghép hai cảnh vào một lần tạo**; không tách một cảnh thành hai lần tạo, trừ cảnh dài nhất (`SC-10`, `SC-8`) nếu giọng trôi (ghi lại).
- **Mẫu thử trước:** tạo `SC-1`, `SC-3`, `SC-14` (ba chỗ khác nhau: câu hỏi, nguồn, bước ngoặt) để owner nghe và chốt giọng, thông số, bảng phát âm **trước khi** tạo 29 đoạn còn lại.
- **Theo chương:** tạo trọn một chương trong cùng một phiên làm việc để giọng không trôi giữa các lần tạo.
- **Mỗi đoạn tạo hai đến ba bản (take)**; chọn một; không xóa bản không chọn cho tới khi dựng cuối.

### 5.3. Khối lượng và chi phí (ước tính)
- Lời đọc khoảng 1041 chữ và 4726 ký tự (tính cả khoảng trắng); hai đến ba bản mỗi đoạn là khoảng 9452 đến 14178 ký tự; cộng phần tạo lại một số đoạn. **Số ký tự mỗi gói và giá: owner biết**; chưa tra trong tài liệu này.
- **Không tạo gì trước khi owner duyệt ngân sách.**

### 5.4. Quản lý phiên bản
- Tên tệp thô giữ nguyên tên ElevenLabs xuất (có ngày giờ) ở `vi/clips/long/takes/`; tệp **được chọn** đổi tên đúng `SC-n.mp3` ở `vi/clips/long/scenes/`.
- **Bảng nhật ký bản** (mục 6.3) ghi: cảnh, bản chọn, thông số, ghi chú; không đổi thông số giữa các bản của cùng một đoạn nếu không ghi lại.
- Sửa lời ở kịch bản khóa chỉ qua nâng bản kịch bản (mở khóa do owner); sau đó chỉ tạo lại các đoạn có lời đổi.

## 6. Module 6 — Voice Quality Control
### 6.1. Hai tầng kiểm
| Tầng | Ai làm | Kiểm gì |
| :--- | :--- | :--- |
| Máy | Trợ lý, bằng công cụ | Độ dài, khoảng lặng, độ lớn từng đoạn, mép phụ đề, khoảng nghỉ so với dấu ngắt; **không đánh giá cảm xúc hay độ tự nhiên bằng tai** (trợ lý không nghe được) |
| Tai | Owner | Phát âm, ngữ điệu, cảm xúc, độ tự nhiên, nghe trên **loa điện thoại** |

### 6.2. Danh mục kiểm từng đoạn
| Mục | Cách kiểm | Đạt khi |
| :--- | :--- | :--- |
| Phát âm tên riêng | Tai, theo mục 4 | Mọi tên đúng và nhất quán |
| Ngữ điệu, nhấn | Tai, theo mục 3 | Nhấn đúng chỗ, câu khẳng định không lên giọng |
| Cảm xúc, nhịp | Tai, theo mục 2 | Đúng chương; không kịch, không ru |
| Độ tự nhiên | Tai | Không máy móc, không thở lạ, không lặp âm |
| Lỗi âm thanh | Máy và tai | Không tiếng lạch cạch, méo, nhiễu, cắt cụt chữ |
| Độ dài | Máy: so với ước tính ở kịch bản (khoảng 2,6 chữ mỗi giây cả nghỉ) | Lệch quá khoảng 25% thì xem lại |
| Độ lớn | Máy: mức trung bình từng đoạn | Các đoạn cùng khoảng, không nhảy vọt (ghi `voice_mean_db`) |
| Khoảng lặng | Máy: `silencedetect` (ngưỡng theo gói `noise_db` −35) | Khoảng lặng nằm đúng chỗ ngắt, không lặng giữa câu |
| Mép phụ đề | `video-subtitles --clips` | Không còn ghi chú lệch ở cảnh đang xét |

Mức của gói: `min_pause` 0,18 s; khoảng nghỉ giữa câu 0,45 s, giữa cảnh 0,85 s, trước câu cuối 1,1 s, đầu 0,15 s, cuối 0,4 s (`pack.json`). Chúng áp ở bước ghép, không phải lúc tạo giọng.

### 6.3. Nhật ký bản và sổ phát âm (điền khi sản xuất)
| Cảnh | Bản chọn | Thông số | Kết quả kiểm | Ghi chú |
| :--- | :--- | :--- | :--- | :--- |
| `SC-1` | chưa có | chưa có | chưa kiểm | |

(Mỗi cảnh một hàng khi tạo. Sổ phát âm: thêm hàng ở mục 4 khi một từ được chốt cách đọc.)

### 6.4. Cổng nghiệm thu
1. **Mẫu thử** (`SC-1`, `SC-3`, `SC-14`): owner đạt hoặc chỉnh giọng và thông số.
2. **Từng chương:** máy kiểm, owner nghe; sửa đoạn không đạt (tạo lại, không sửa tay).
3. **Cả phim:** ghép, nghe trọn một lượt trên điện thoại; đo mức, mép phụ đề; owner duyệt giọng.
4. Chỉ sau cổng 3 mới sang dựng nháp.

## 7. Module 7 — Delivery Specification
| Hạng mục | Quy định |
| :--- | :--- |
| Tên tệp đoạn | `SC-1.mp3` đến `SC-32.mp3` (đúng mã cảnh khóa), ở `vi/clips/long/scenes/` |
| Định dạng đoạn | MP3, 44,1 kHz, một kênh, 128 kb/s (như các đoạn của Short) |
| Tệp ghép | `video-join-voice` tạo WAV 44,1 kHz, 16 bit, một kênh, ở `vi/clips/long/voice_vi_long.wav`; clip không bị cắt hay sửa |
| Chưa xử lý hậu kỳ | Không nén, không cân bằng, không khử ồn, không đổi tốc độ hay cao độ; loudness −14 LUFS, đỉnh −2,0 dBTP xử lý ở bước dựng (gói AMN-8) |
| Phụ đề | `video-subtitles --clips ...` tạo `subtitles_vi_long.srt`; ghi chú đọc chậm ở thẻ cuối được xem lại |
| Bảng thời lượng | Sau khi ghép: bảng độ dài từng đoạn (thay cho mốc ước tính ở 08 và 09) |
| Gói bàn giao cho người dựng | 32 tệp `SC-n.mp3`; tệp ghép; SRT; nhật ký bản (6.3); sổ phát âm; **mốc thật** để cập nhật 08 và 09 |
| Điều người dựng không làm | Đổi tốc độ, cao độ hoặc cắt bên trong một đoạn mà không ghi lại; thay đoạn mà không báo; chỉnh nhạc theo mốc cũ |
| Khai báo giọng AI | Thẻ cuối ghi `Narration: AI voice` / `Giọng đọc: AI` **chỉ khi** giọng là tổng hợp (D-018, D-048); không ghi nếu owner tự đọc |

## 8. Việc phụ thuộc và thứ tự
Owner quyết giọng và chi tiền (mục 1.3) → mẫu thử (5.2) → tạo 32 đoạn theo chương → kiểm (6) → ghép và bàn giao (7) → dựng nháp (kiểm mọi mốc của 08 và 09 theo mốc thật).

## 9. Điều tài liệu này chưa chắc
- Giọng, model, thông số của Short tiếng Việt chưa ghi trong repo; mục 1.1 chỉ nêu điều đã có.
- Khả năng đọc tiếng Việt của từng model ElevenLabs chưa kiểm ở đây.
- Cách đọc ở mục 4 là đề xuất, chưa nghe thử.
- Tốc độ 3,37 chữ mỗi giây đo từ giọng Short, không phải giọng của video này.
- Owner chưa đọc to bản khóa ([D-055](../../../../Decisions/D-055_amn8-voice-first-narration-and-owner-read-aloud.md)); các câu nghe cứng có thể phải sửa (mở khóa kịch bản) trước khi tạo giọng.

## 10. Việc tiếp theo
Owner trả lời ba quyết định ở mục 1.3 và điền mục 5.1 → mẫu thử ba cảnh → tạo giọng theo chương.
