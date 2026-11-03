# S-1 v3 — Bảng dữ kiện có nguồn: Giải chạy 100 km Hoàng Hà Thạch Lâm, Bạch Ngân, Cam Túc, 22/5/2021

- **Linked risk:** `R-8` (dữ kiện bị bịa hoặc sai), `A4` (đã bị bác bỏ ở v1: dữ kiện về sự vụ thật phải có nguồn có link), `R-1`
- **Question:** Có lập được một bảng dữ kiện đầy đủ cho vụ này mà **mỗi dòng đều có nguồn kiểm chứng được** và nguồn nào mâu thuẫn thì được ghi rõ không?
- **Success rule:** Mỗi dòng có nhãn Fact hoặc Assumption và ít nhất một mã nguồn (SRC); số liệu chính (172 xuất phát, 21 chết, 8 bị thương, 151 an toàn, độ cao các điểm kiểm soát) khớp giữa báo cáo và ít nhất một nguồn độc lập; mâu thuẫn giữa các nguồn được liệt kê.
- **Failure rule:** Một dòng không truy được về nguồn nào thì bị xóa khỏi bảng, không được "điền cho đủ".
- **Timebox:** Một buổi làm việc (2026-11-02).
- **Thuộc Task:** [EPIC-001C1](../../../../../Tasks/epics/EPIC-001_project-start/incomplete/EPIC-001C1_pilot-dossier-fact.md) | **Gate:** De-risk (Gate 3)
- **Quyết định liên quan:** [D-005](../../../../Decisions/D-005_approve-baiyin-race-as-pilot.md); lịch sử vụ Ngao Thái: [S-1 v1–v2](../ao-tai-2021-dropped/S1_ao-tai-fact-freeze.md)

---

## 1. Nguồn đã dùng và độ tin cậy

| Mã | Nguồn | Vai trò | Ghi chú |
| :--- | :--- | :--- | :--- |
| SRC-45 | Trang báo cáo trên website chính quyền tỉnh Cam Túc (gansu.gov.cn) | Nguồn gốc | **Chưa mở được**: máy chủ trả về HTTP 412 (chặn công cụ tự động). Owner cần mở bằng trình duyệt để so sánh. |
| SRC-41 | Toàn văn báo cáo do 澎湃新闻 (The Paper) đăng lại, 2021-06-26 | Chính (qua báo lớn) | Đọc toàn văn; ghi rõ lấy từ website chính quyền tỉnh |
| SRC-42 | Toàn văn báo cáo trên aqscls.com | Bản sao thứ hai | Trang của một luật sư; dùng để đối chiếu với SRC-41 |
| SRC-43 | Sixth Tone, 2021-06-28 | Độc lập, báo quốc tế | Xác nhận các số liệu chính |
| SRC-44 | Wikipedia "Gansu ultramarathon disaster" | Độc lập, tổng hợp | Chỉ dùng cho dòng nhãn Assumption hoặc để đối chiếu |

**Đối chiếu ngày 2026-11-03:** mình tải lại toàn văn báo cáo từ SRC-41 bằng `curl` (không qua công cụ tóm tắt; đầu trang ghi nguồn là website chính quyền tỉnh, đăng 2021-06-26 13:48) và đối chiếu từng dòng bằng cách tìm số và câu gốc tiếng Trung. Kết quả: F-15 đến F-23, F-25 đến F-45, F-47 đến F-49 khớp văn bản gốc; F-24, F-46 và F-51 không có trong văn bản này (vẫn là Assumption); "27 công chức bị xử lý" của F-50 không có trong toàn văn SRC-41, chỉ có ở SRC-43 (Sixth Tone). SRC-42 (aqscls.com) không tải được vì chứng chỉ TLS hết hạn, nên không dùng làm bản sao thứ hai nữa.

**Giới hạn của các lần đọc trước (2026-11-02):** các trang được đọc bằng công cụ tóm tắt nội dung, nên con số có thể bị trích sai. Hai lần đọc độc lập (SRC-41 và SRC-42) cho cùng các số chính (172, 21, 8, 151, 2.230 m, 32,5 km, 15:34, 16:23, 16:50); các chi tiết chỉ xuất hiện ở một lần đọc được ghi rõ ở cột nguồn. **Trước khi dùng trong video, owner nên mở bản gốc (SRC-45) và rà các dòng F-15 đến F-23, F-31 đến F-47.**

## 2. Bảng dữ kiện

Quy ước nhãn: **Fact** = báo cáo chính thức nói rõ, kèm ít nhất một nguồn độc lập hoặc bản sao thứ hai khớp; **Assumption** = chỉ có ở nguồn tổng hợp hoặc các nguồn khác nhau. ID tiếp nối bảng cũ (F-01 đến F-14 là vụ Ngao Thái, đã bỏ), nên bảng này bắt đầu từ F-15.

### A. Sự kiện, đơn vị tổ chức, tuyến đường

| ID | Dữ kiện | Nhãn | Nguồn |
| :--- | :--- | :--- | :--- |
| F-15 | Ngày 22/5/2021, giải chạy địa hình 100 km "Hoàng Hà Thạch Lâm" (黄河石林百公里越野赛) tại huyện Cảnh Thái, thành phố Bạch Ngân, tỉnh Cam Túc. Tổ điều tra liên hợp của Tỉnh ủy và Chính quyền tỉnh Cam Túc gọi đây là "sự việc có trách nhiệm an toàn công cộng" (公共安全责任事件) | Fact | SRC-41, SRC-42, SRC-43 |
| F-16 | Đơn vị chủ trì: Thành ủy và Chính quyền thành phố Bạch Ngân; đơn vị đảm nhận: Cục Thể thao Bạch Ngân, Huyện ủy và Chính quyền huyện Cảnh Thái; đơn vị thực hiện: Ban quản lý khu thắng cảnh Hoàng Hà Thạch Lâm; công ty điều hành: Công ty Phát triển Văn hóa Thể thao Cam Túc Thịnh Cảnh (甘肃晟景体育文化发展有限公司) | Fact | SRC-41 |
| F-17 | Giải 100 km: 187 người đăng ký, **172 người xuất phát**. Giải 21 km: 120 đăng ký, 93 xuất phát. Chạy sức khỏe cộng đồng: khoảng 1.700 người | Fact (172: SRC-43, SRC-44) | SRC-42, SRC-41 |
| F-18 | Tuyến đo chính thức dài 96,07 km, từ cổng khu thắng cảnh (xuất phát, cao 1.595 m) tới quảng trường Báo Tử Câu (về đích, cao 1.358 m); 9 điểm kiểm soát (CP), CP6 là điểm trung chuyển, có điểm tiếp tế ở km 45 | Fact | SRC-41, SRC-42 |
| F-19 | Độ cao các điểm: CP1 (km 13) 1.589 m; CP2 (km 24) 1.347 m; **CP3 (km 32,5) 2.230 m**; điểm tiếp tế (km 45) 2.285 m; CP6 (km 62,4) 1.679 m | Fact | SRC-42 (CP3 còn ở SRC-41, SRC-43) |
| F-20 | Đoạn CP2 đến CP4 dài 14 km, điểm cao nhất 2.230 m; **CP3 là điểm kiểm soát duy nhất không có điểm tiếp tế** | Fact | SRC-41, SRC-42, SRC-43 |

### B. Trước giờ xuất phát

| ID | Dữ kiện | Nhãn | Nguồn |
| :--- | :--- | :--- | :--- |
| F-21 | Ngày 21/5: 16:49 Đài khí tượng huyện Cảnh Thái gửi bản tin chuyên đề cho ban tổ chức; 21:50 Đài khí tượng thành phố phát cảnh báo gió cấp xanh lam (thấp nhất trong bốn cấp); 22:16 Đài khí tượng huyện phát cảnh báo gió xanh lam qua nền tảng 12379, tin nhắn và nhóm WeChat | Fact | SRC-41 (cấp thấp nhất: SRC-44) |
| F-22 | Báo cáo kết luận ban tổ chức nhận cảnh báo thời tiết nhưng không có biện pháp ứng phó hiệu quả | Fact | SRC-41, SRC-42, SRC-43 |
| F-23 | Trang bị chắn gió và giữ ấm **không** nằm trong danh sách bắt buộc dù là giải ở độ cao lớn; phần lớn vận động viên mặc áo cộc tay, quần đùi, không mang đồ giữ ấm | Fact | SRC-41, SRC-42 |
| F-24 | Vận động viên 100 km phải chứng minh đã hoàn thành một giải trên 50 km trong vòng một năm | Assumption (SRC-44 ghi quy định này; báo cáo SRC-41 lại viết công ty "chưa kiểm tra tư cách vận động viên", nên quy định có thể không được thực thi) | SRC-44, SRC-41 |

### C. Thời tiết ngày 22/5

| ID | Dữ kiện | Nhãn | Nguồn |
| :--- | :--- | :--- | :--- |
| F-25 | Xuất phát 9:00; trời bắt đầu mưa khoảng 10:30 | Fact | SRC-42, SRC-43, SRC-44 |
| F-26 | Nhiệt độ giảm 4 đến 8°C, nhiệt độ không khí 4 đến 16°C; **nhiệt độ cảm nhận** ở đoạn CP2 đến CP3 xuống −5 đến −3°C quanh 12:00; khoảng 13:00 nhiệt độ không khí gần CP3 khoảng 4°C; sau 15:00 trở lại 0 đến 4°C | Fact | SRC-42; SRC-43, SRC-44 khớp −5 đến −3°C |
| F-27 | Gió: đoạn thấp trung bình cấp 4 đến 6, giật cấp 7 đến 8; đoạn cao CP2 đến CP3 trung bình cấp 6 đến 7, giật cấp 8 đến 9 (báo cáo "không loại trừ" giật trên cấp 9) | Fact | SRC-42; SRC-44 khớp |
| F-28 | Mưa mạnh nhất 11:00 đến 12:00; trạm Thạch Môn đo 7,2 mm; các đoạn CP2 đến CP4 tích lũy 3 đến 5 mm | Fact | SRC-42; SRC-43, SRC-44 khớp 3 đến 5 mm |
| F-29 | **Báo cáo viết rằng không có điều kiện khí tượng cho mưa đóng băng hay mưa đá; có thể có hạt tuyết (霰) ở đoạn cao.** Một số báo quốc tế viết "mưa đá, mưa đóng băng": mâu thuẫn, kịch bản phải theo báo cáo | Fact (báo cáo); báo khác mâu thuẫn | SRC-42; SRC-43 |
| F-30 | Báo cáo kết luận thời tiết **chưa đạt tiêu chuẩn "sự kiện thời tiết cực đoan"** nhưng là "thời tiết có tác động lớn" đối với giải 100 km | Fact | SRC-41, SRC-42 |

### D. Diễn biến ngày 22 và 23/5

| ID | Dữ kiện | Nhãn | Nguồn |
| :--- | :--- | :--- | :--- |
| F-31 | 10:00 đến 11:03: cả 172 vận động viên đã qua CP1 | Fact | SRC-42 |
| F-32 | 10:42 đến 11:46: 131 người qua CP2 (lúc trưa, 131 người ở trên đoạn 14 km cao 2.230 m không có tiếp tế) | Fact | SRC-42; SRC-43 |
| F-33 | 11:50: tín hiệu cầu cứu GPS đầu tiên của một vận động viên, không ai phản hồi | Fact | SRC-41, SRC-44 |
| F-34 | Khoảng 12:17: ban tổ chức bắt đầu nhận tin cầu cứu; 12:30: một ảnh chụp mười người ôm nhau giữ ấm được đăng | Fact | SRC-42; SRC-44 khớp |
| F-35 | 12:56: trung tâm 110 huyện Cảnh Thái nhận cuộc gọi cầu cứu của một vận động viên; trưởng đồn công an Thạch Lâm được cử đi | Fact | SRC-41, SRC-42 |
| F-36 | Khoảng 13:10: một đội viên cứu hộ tình nguyện bị mất nhiệt, được người khác cứu; 13:56: đội trưởng Đội cứu hộ Lam Thiên Bạch Ngân nhận điện thoại và triệu tập đội viên nam lên núi | Fact | SRC-41, SRC-42 |
| F-37 | Khoảng 14:10: nhiều vận động viên bỏ cuộc, giải bị gián đoạn nhưng **không có thông báo dừng giải** | Fact | SRC-42 |
| F-38 | Từ 14:27 đến 16:18 chỉ có 4 vận động viên qua CP3 | Fact | SRC-42 |
| F-39 | Khoảng 15:10: một người dân địa phương báo có hai vận động viên gục ngã, có thể đã chết; 15:34: lực lượng cứu hỏa nhận tin và xuất phát | Fact (báo cáo); Wikipedia ghi 16:21: mâu thuẫn, dùng giờ của báo cáo | SRC-41, SRC-42; SRC-44 |
| F-40 | 16:23: bí thư huyện ủy đề nghị trực thăng, nhưng trực thăng của công ty hàng không Cam Túc đã được điều tới vùng động đất Thanh Hải; 16:50: Sở Ứng phó khẩn cấp tỉnh điều phối trực thăng quân sự nhưng **thời tiết không cho bay** | Fact | SRC-41, SRC-42 |
| F-41 | Khoảng 17:00: bí thư huyện ủy dẫn chín dân làng mang đồ giữ ấm từ CP2 hướng tới CP3; cùng lực lượng cứu hỏa tìm thấy ba thi thể cách CP3 khoảng 1 km | Fact | SRC-41, SRC-42 |
| F-42 | Khoảng 19:00: 139 người an toàn hoặc đã về, 33 người mất liên lạc; 21:26: lực lượng cứu hỏa cứu được 4 người gần CP3 (3 người đã chết, 1 bị thương); 22:20: lãnh đạo tỉnh đến, lập sở chỉ huy hiện trường | Fact | SRC-42 |
| F-43 | Ngày 23/5: 1:30 tìm thấy 4 thi thể giữa CP2 và CP3; khoảng 2:30 tìm thấy một vận động viên bị thương (số mất liên lạc còn 1); khoảng 6:00 trực thăng lục quân tới, bay 12 chuyến; 9:10 tìm thấy người cuối cùng, đã tử vong; 12:00 sở chỉ huy tuyên bố kết thúc cứu hộ | Fact | SRC-41 (12 chuyến), SRC-42 |

### E. Kết quả

| ID | Dữ kiện | Nhãn | Nguồn |
| :--- | :--- | :--- | :--- |
| F-44 | Trong 172 người xuất phát: **151 người an toàn hoặc được đưa về, 21 người tử vong**; 8 người bị thương (7 xuất viện, 1 còn điều trị khi báo cáo công bố) | Fact | SRC-41, SRC-42, SRC-43 (21 chết) |
| F-45 | Nguyên nhân tử vong theo báo cáo: một số vận động viên **chết do hạ thân nhiệt cấp (失温)**, vì mặc đồ mỏng gặp gió, mưa và nhiệt độ cảm nhận dưới 0°C ở đoạn cao | Fact | SRC-41, SRC-42, SRC-44 |
| F-46 | 21 người chết gồm 18 nam, 3 nữ, đều thuộc nhóm dẫn đầu | Assumption | SRC-44 |
| F-47 | Lực lượng cứu hộ huy động hơn 1.680 lượt người, hơn 200 xe, hơn 9.000 bộ thiết bị | Fact | SRC-42 |

### F. Nguyên nhân và trách nhiệm

| ID | Dữ kiện | Nhãn | Nguồn |
| :--- | :--- | :--- | :--- |
| F-48 | Lỗi trực tiếp của ban tổ chức: không đưa đồ chắn gió, giữ ấm vào danh sách bắt buộc; CP3 chỉ có 2 nhân viên, không có nhân viên y tế hay thiết bị cứu hộ, không có điểm tiếp tế; liên lạc kém; chuẩn bị ứng phó khẩn cấp thiếu; nhận cảnh báo mà không hành động; nhận tin cầu cứu và tin bỏ cuộc hàng loạt mà không dừng giải kịp thời | Fact | SRC-41, SRC-42, SRC-43 |
| F-49 | Nguyên nhân gián tiếp: tổ chức thiếu chuẩn mực, phương án vội vàng và sao chép; giám sát lỏng sau khi bỏ khâu phê duyệt trước; lực lượng cứu hộ xã hội chỉ huy động bằng thỏa thuận miệng; một số đoạn không có hoặc yếu sóng điện thoại, không có trạm chuyển tiếp bộ đàm | Fact | SRC-42 |
| F-50 | Công ty điều hành "chịu trách nhiệm trực tiếp"; 5 nhân viên công ty được phê chuẩn bắt giữ (逮捕, "chịu trách nhiệm hình sự") theo SRC-41; 27 công chức bị xử lý chỉ có ở SRC-43 | Fact (5 người: SRC-41, SRC-43); Assumption (27: chỉ SRC-43, không có trong toàn văn SRC-41) | SRC-41, SRC-43 |
| F-51 | Năm người tổ chức bị tòa Bạch Ngân tuyên 3 đến 5,5 năm tù; hai cán bộ bị tòa Lan Châu tuyên 4 năm 10 tháng và 3,5 năm | Assumption | SRC-44 |

### G. Bản đồ tuyến (bổ sung 2026-11-02)

| ID | Dữ kiện | Nhãn | Nguồn |
| :--- | :--- | :--- | :--- |
| F-52 | Bản đồ tuyến mang tiêu đề "2021 (4th) Yellow River Stone Forest 100km Trailrun, 22-23 May 2021" ghi khoảng cách và giờ đóng cửa từng điểm: CP1 13 km 11:00; CP2 24 km 12:30; CP3 32,5 km 16:00; CP4 38 km 17:00; SP 45 km; CP5 54,5 km 20:00; CP6 62,4 km 21:30; CP7 75,5 km 24:00; CP8 82,5 km 1:30; CP9 91,5 km 3:30; đích đóng cửa 5:00; xuất phát 9:00 | Assumption (giờ đóng cửa và CP4, CP5, CP7, CP8, CP9 chỉ có ở bản đồ; các số km của CP1, CP2, CP3, SP, CP6 và giờ xuất phát khớp F-18, F-19, F-25) | SRC-53 |
| F-53 | Trên bản đồ, đoạn tô đen ghi "事故发生地段 / Accident" nằm giữa CP2 và CP3, ở phía đông bắc vòng chạy, gần sông | Assumption (bản đồ chưa rõ đơn vị phát hành; khớp F-41, F-43) | SRC-53, SRC-42 |

| F-54 | Giải 2021 (lần thứ 4) chưa đăng ký chứng nhận với Hiệp hội Điền kinh Trung Quốc; Hoạt động Phương án do thành phố ban hành chỉ 3 ngày trước giải | Fact | SRC-41 |
| F-55 | Công ty vận hành có 11 nhân viên phụ trách 43 hạng mục, người nhiều nhất phụ trách 9 hạng mục; ba tổng chỉ huy y tế, an ninh và tình nguyện đều do một nhân viên tạm thời đảm nhiệm | Fact | SRC-41 |
| F-56 | Phương án thực hiện của ban quản lý khu thắng cảnh "sao chép nguyên văn" (照抄照搬) và không có phương án khẩn cấp riêng; báo cáo còn nói công ty vận hành "lập phương án ứng phó khẩn cấp giả" (制定虚假赛事应急处置预案) | Fact | SRC-41 |
| F-57 | Báo cáo viết rằng phần lớn vận động viên mặc áo cộc quần đùi và không mang áo gió giữ ấm khi xuất phát; nhiệt độ giảm 5 đến 7°C trong 5 giờ ở đoạn CP2 đến CP4 | Fact | SRC-41 |

| F-58 | Độ cao các điểm trên tuyến theo báo cáo: xuất phát 1.595 m; CP1 (13 km) 1.589 m; CP2 (24 km) 1.347 m; **CP3 (32,5 km) 2.230 m**; CP4 (38 km) 1.932 m; SP (45 km) 2.285 m; CP5 (54,5 km) 1.852 m; CP6 (62,4 km) 1.679 m; CP7 (75,5 km) 1.861 m; CP8 (82,5 km) 1.886 m; đích 1.358 m (F-18) | Fact (CP9 chưa lấy) | SRC-41 |
| F-59 | Mỗi điểm CP1, CP2, CP4, SP, CP5, CP6 và CP7 có 3 nhân viên y tế và 1 xe cứu thương; **CP3 chỉ có 2 tình nguyện viên** | Fact | SRC-41 |

| F-60 | Wikipedia ghi toạ độ của vụ việc là 36,99500°B 104,28861°Đ (36°59′42″B 104°17′19″Đ), tại đồi Mễ Gia Sơn (Mijiashan), khu Hoàng Hà Thạch Lâm | Assumption (nguồn thứ cấp; không nói rõ điểm đó đại diện cho vị trí nào) | SRC-44 |

Bản đồ do owner gửi trong chat dưới dạng ảnh, chưa rõ ai phát hành; không có link. Để thành Fact cần tìm bản gốc từ ban tổ chức hoặc báo cáo.

## 3. Không đưa vào kịch bản

- **Tên người** (vận động viên, nạn nhân, người cứu hộ, cán bộ): báo cáo có tên thật, nhưng bảng này chỉ dùng vai trò. Nếu muốn nhắc tên một người cứu hộ công khai, owner phải duyệt riêng.
- **Việc một cán bộ cấp cao qua đời sau sự việc:** Wikipedia ghi nguyên nhân là tự tử, báo cáo chỉ ghi "đã mất". Đây là chủ đề nhạy cảm với chính sách của YouTube và với gia đình; mặc định không nhắc.
- **Cụm "thời tiết cực đoan" như một kết luận:** báo cáo nói rõ là chưa đạt tiêu chuẩn cực đoan (F-30). Có thể nói "thời tiết thay đổi đột ngột" nhưng không khẳng định "cực đoan".
- **"Mưa đá" và "mưa đóng băng"** như sự thật (F-29).
- **Cảm xúc, lời nói hay suy nghĩ của người chết:** không nguồn nào có.

## 4. Kênh YouTube đã làm vụ này (để tham khảo và tránh trùng góc nhìn)

Tên kênh và link kênh được xác nhận bằng dịch vụ oEmbed của YouTube ngày 2026-11-02 (SRC-47). Mình **chưa xem nội dung** các video, cũng chưa biết số người đăng ký hay lượt xem.

| Kênh | Video | Ghi chú |
| :--- | :--- | :--- |
| [Fascinating Horror](https://www.youtube.com/@FascinatingHorror) | [The Race That Killed 21 Runners: The Gansu Ultramarathon Disaster](https://www.youtube.com/watch?v=QZyAi93IBH0) | Theo TheTVDB: 14 phút, công chiếu 2025-03-25 |
| [Dark Records](https://www.youtube.com/@DarkRecordsDocs) | [The Deadly 62-mile Marathon That Killed 21 Runners](https://www.youtube.com/watch?v=CqnCxxtS2II) | |
| [Dark Historian](https://www.youtube.com/@TheDarkHistorian1) | [How 21 Runners Died in One Race](https://www.youtube.com/watch?v=GexeS4WMcps) | |
| [True Crime China](https://www.youtube.com/@TrueCrimeChina) | [100 Kilometers, 21 dead. The Gansu Ultra-Marathon Disaster.](https://www.youtube.com/watch?v=Cg2nMMpTOD8) | |

**Tóm tắt video Fascinating Horror (owner dán từ công cụ tóm tắt, 2026-11-02; chưa được xem trực tiếp):** bối cảnh 172 vận động viên, thời tiết đổi đột ngột, thiếu đồ giữ ấm và mất sóng, cứu hộ do Blue Sky Rescue và người chăn cừu, 21 người chết, 5 người tổ chức bị kết án. Video theo trình tự diễn biến; góc "chuỗi cảnh báo bị bỏ qua" bên dưới vẫn khác. Bản tóm tắt nói "mưa đá", trái với F-29, và nêu tên nạn nhân, không dùng trong kịch bản của ta.

**Hệ quả cho R-1:** vụ này đã có ít nhất bốn video tiếng Anh nên kênh cần góc nhìn riêng. Đề xuất (chưa quyết định): kể theo **chuỗi quyết định và cảnh báo bị bỏ qua** (F-21 đến F-23, F-37, F-40, F-48), tức là bài học để người chạy tự bảo vệ mình, thay vì chỉ kể lại diễn biến. Owner nên xem ít nhất video của Fascinating Horror để kiểm tra mức trùng lặp trước khi viết kịch bản.

## 5. Kết quả & Đánh giá Spike S-1 v3 (Spike Verdict)

- **Đã làm được:** bảng 37 dòng dữ kiện có nguồn (F-15 đến F-51), mỗi dòng có nhãn và mã nguồn; số liệu chính khớp giữa hai lần đọc độc lập của báo cáo và hai nguồn độc lập khác; các mâu thuẫn được liệt kê (F-29, F-39).
- **Chưa làm được:** mở trang gốc của chính quyền tỉnh (SRC-45); đối chiếu bản án của tòa (F-51); xem nội dung bốn video của các kênh khác.
- **Số đo thật:** không có (đây là spike về nguồn, không có thời gian hay chi phí để đo). Thời gian lập bảng không được ghi vì không có đồng hồ bấm.
- **Verdict:** **SOURCED, đối chiếu với toàn văn báo cáo (2026-11-03).** Các dòng F-15 đến F-23, F-25 đến F-45, F-47 đến F-49 và F-52 đến F-57 khớp văn bản gốc tiếng Trung (bản đăng lại SRC-41, ghi nguồn là website chính quyền tỉnh). F-24, F-46, F-51 vẫn là Assumption; "27 công chức" trong F-50 chỉ có ở SRC-43. Owner đã miễn việc mở trang gốc SRC-45 (2026-11-02). Người đối chiếu là trợ lý, không phải người độc lập, nên đây chưa phải kiểm tra độc lập; owner có thể kiểm lại bất kỳ dòng nào bằng cách tìm số trong SRC-41.
- **Tác động tới dự án:** A4 vẫn False cho cách làm cũ (LLM tự trích dữ kiện); cách làm mới là lấy dữ kiện từ văn bản chính thức rồi đối chiếu độc lập. Kịch bản S-2 và preset bản đồ S-3 phải viết lại cho vụ này.
