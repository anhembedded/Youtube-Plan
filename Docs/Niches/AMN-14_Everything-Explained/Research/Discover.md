# Discover — AMN-14 Everything Explained / ConMeoBietBoi (epic theo dõi: EPIC-022)

> Bản nghiên cứu/sổ nguồn giữ lịch sử dữ kiện, không phải nơi khóa bản sắc hiện hành. D-192 và [Channel/README](../Channel/README.md#ax) là chuẩn mới cho trải nghiệm. Không sửa nhận định/nguồn để hợp hướng kể.

| Field | Value |
| :--- | :--- |
| Version | 0.2 (2026-11-26: hoàn tất Discover mỏng `DA-1..DA-10`, đo YouTube VN `SRC-479`, chốt `Q-035`) · 0.1 (2026-11-26: khởi tạo khung) |
| Độ dày | Mỏng (mặc định, [D-015](../../../Decisions/D-015_operating-system-thin-discover-independent-review.md)): mỗi mảng trả lời "có gì loại ngách này không?" với ít nhất một nguồn đã đọc |
| Time-box | Một buổi làm việc (2026-11-26) |
| Status | **Xong Discover mỏng — chờ owner quyết Gate 2** (chưa có kiểm độc lập, tạm dừng từ [D-041](../../../Decisions/D-041_amn11-gate2-pass-to-derisk.md); đã tự kiểm theo quy tắc chất lượng dữ liệu) |
| Inputs | [SRC-478](../../../README.md#7-source-register), [SRC-480](../../../README.md#7-source-register), [D-157](../../../Decisions/D-157_open-amn14-everything-explained-discover.md), [Q-035](../../../README.md#5-open-question-register), đo YouTube VN `SRC-479` (2026-11-26), `SRC-250`, `SRC-257`, `SRC-261`, `SRC-228`, `SRC-340`, `SRC-192`, `SRC-114`, [Niche-Criteria](../../../Project-Management/Initiation-phase/Discover/Frameworks/Niche-Criteria.md) |
| Next step | Owner quyết Gate 2 của `AMN-14` (và thu xếp trần 2 ngách nếu mở De-risk, [D-157](../../../Decisions/D-157_open-amn14-everything-explained-discover.md)) |

**Câu hỏi nghiên cứu:** *Ngách giải thích cơ chế bằng tiếng Việt (`16:9` dài 8–12 phút + Shorts `9:16` phễu, khóa 2 trụ cột `PIL-01` Công nghệ & Hệ thống số + `PIL-02` Kỹ thuật & Thế giới vật lý, thương hiệu `ConMeoBietBoi`, góc nhìn kỹ sư nhúng chơi guitar xuất hiện Hybrid) có chỗ đứng khả thi qua mười mảng bằng chứng và ràng buộc `C3 = 14 giờ/tuần` không?*

## At a glance
| | |
| :--- | :--- |
| Kết quả | **Đủ cơ sở đề nghị vào De-risk có điều kiện** (chỉ mở De-risk sau khi tạm dừng 1 ngách khác để giữ trần 2 ngách, [D-157](../../../Decisions/D-157_open-amn14-everything-explained-discover.md)). Không có yếu tố loại ở lớp 0; tên `ConMeoBietBoi` né được trùng lặp với 10/10 kết quả dạy guitar của `"kỹ sư chơi ghita"` (`SRC-479`). |
| Mạnh nhất | `DA-1`, `DA-7`: khoảng trống rõ ở **bắt từ thời sự sang cơ chế** (truy vấn `"tại sao bình gas phát nổ"` 9/10 kết quả đầu là tin hiện trường báo chí; `"mã hóa đầu cuối hoạt động như thế nào"` phần lớn là hướng dẫn cài app) và video giải thích cơ chế cốt lõi tiếng Việt đa số đã cũ 4–7 năm (`SRC-479`). `DA-6`: kho >50 chủ đề `PIL-01` + `PIL-02` dồi dào, 100% đồ họa tự dựng (`D-155`) + quay thực tế Hybrid không vướng bản quyền clip tin. |
| Rủi ro lớn nhất | `DA-9` & `C3`: quay Hybrid + vẽ sơ đồ động `16:9` 8–12 phút dễ vượt `14 giờ/tuần` (`R-40`), làm chậm tiến độ gom `8.000` giờ xem (`SRC-340`). `DA-5`: RPM tiếng Việt `Unknown` (`R-41`). `DA-1`: tên `ConMeoBietBoi` không tự nói lên chủ đề và gần chuỗi `"Con Mèo Biết Bơi"` vốn ra video thiếu nhi (`SRC-479`, `R-37`). |
| Chuyển De-risk | `A33` (giờ làm thực tế 1 video Hybrid `16:9` 8–12 phút vs `C3`), `A34` (tỷ lệ giữ chân & click khi dùng thương hiệu `ConMeoBietBoi`), `A35` (sức hút góc "Trend → Cơ chế" tiếng Việt với kênh 0 sub), `A36` (tính nguyên bản & doanh thu quảng cáo `16:9` tiếng Việt), `A37` (độ tin cậy khi giải thích sang `PIL-02` ngoài mảng nhúng). |
| Giới hạn | Đo YouTube VN một thời điểm (`hl=vi&gl=VN`, 10 kết quả đầu cho 12 truy vấn); không có số Shorts riêng hay lượng tìm kiếm tuyệt đối; RPM tiếng Việt và số liệu Facebook Reels chưa đo. |

## 1. Context
Owner đề xuất mở ngách giải thích cơ chế (*Everything Explained*: 5 trụ cột, 5 định dạng, cụm nội dung, Topic Qualification có cổng cứng `Evidence`, Mechanism Modeling trước kịch bản, phân tách `Confirmed / Inferred / Unknown`) và chốt tại [D-157](../../../Decisions/D-157_open-amn14-everything-explained-discover.md) + [Q-035](../../../README.md#5-open-question-register):
- **Ngoại lệ WIP (`1C`):** Chạy Discover mỏng song song với `AMN-8` và `AMN-13`, nhưng không vào De-risk nếu chưa tạm dừng 1 ngách để quay về trần 2 ngách ([Strategy §1](../../../Project-Management/Strategy.md)).
- **Ngôn ngữ & định dạng (`2B`, `3B`):** Tiếng Việt (`Domestic-VN`), trục chính `16:9` (8–12 phút) hướng tới ngưỡng `8.000` giờ xem + Shorts `9:16` cắt làm phễu.
- **Khởi động hẹp (`4B`) & Nhân vật trung tâm (`Q-035`, `SRC-480`):** Khóa 2 trụ cột mũi nhọn `PIL-01` (Công nghệ & Hệ thống số) + `PIL-02` (Kỹ thuật & Thế giới vật lý); tên kênh đề xuất **`ConMeoBietBoi`**, tận dụng nền tảng **kỹ sư cơ điện tử** (liên ngành cơ khí – điện – nhúng – AI), tư duy trừu tượng / hệ thống và chuẩn giải thích **người trẻ lớp 9 vẫn hiểu được vấn đề phức tạp**, xuất hiện **Hybrid** (lộ mặt/bàn tay + đạo cụ ở mở/chốt, thân bài dùng sơ đồ động).

## 2. Problems
| ID | Problem statement | Root cause / Failure mode | Affects |
| :--- | :--- | :--- | :--- |
| PRB-1 | Tên *"Kỹ sư chơi ghita"* bị trùng 10/10 kết quả dạy đàn Guitar (`SRC-479`), còn *"ConMeoBietBoi"* không tự mô tả chủ đề kỹ thuật và có thể bị lẫn với `"Con Mèo Biết Bơi"` (nhạc thiếu nhi, `SRC-479`) | Chơi chữ không gắn từ khóa chủ đề đòi hỏi tiêu đề/banner phải gánh toàn bộ việc định vị | CR-31, CR-43, R-37 |
| PRB-2 | Dàn trải nhiều lĩnh vực ở kênh 0 người đăng ký làm loãng tín hiệu thuật toán | Người xem vì chủ đề kinh tế không tự động xem tiếp chủ đề vật lý hay an ninh mạng | CR-39, O5, DA-4 |
| PRB-3 | Chủ đề thời sự đòi hỏi kiểm chứng đa nguồn và mô hình cơ chế sâu có thể trễ sóng xu hướng hoặc thiếu kết luận điều tra gốc | Kết luận tai nạn kỹ thuật/tấn công mạng thường mất nhiều tuần–tháng; quỹ thời gian là `14 giờ/tuần` (`C3`) | C3, CR-44, R-39 |
| PRB-4 | Sự kiện hiện đại thiếu ảnh/video miễn phí bản quyền trong khi kênh không sao chép clip tin tức và cấm dựng ảnh giả | Ảnh báo chí và footage tin tức giữ bản quyền (`Mức C`); mọi hình phải dựa vào sơ đồ tự dựng hoặc cảnh quay thật của owner | C1, CR-35, CR-22 |
| PRB-5 | Quay lộ mặt Hybrid + vẽ sơ đồ động cho bài dài 8–12 phút có nguy cơ vượt trần `14 giờ/tuần` (`C3`) | Quay A-roll + đạo cụ + dựng đồ họa tốn công hơn faceless thuần đồ họa | C3, CR-37, R-40 |

## 3. Solution landscape (góc của ngách)
| ID | Góc | Ghi chú |
| :--- | :--- | :--- |
| **SL-01** | **Chọn (`Q-035`): `ConMeoBietBoi` — Kỹ sư nhúng bóc tách cơ chế `PIL-01` + `PIL-02` (Hybrid)** | Bắt đầu từ sự kiện thời sự hoặc câu hỏi đời thường → vẽ/mô phỏng cơ chế thật qua lăng kính kỹ sư nhúng (thỉnh thoảng dùng guitar/âm thanh làm ví dụ thực tế); giữ `PIL-03..05` cho giai đoạn sau. |
| SL-02 | Thương hiệu ô dù *Everything Explained* bản Việt | Bị owner bác vì cảm giác giống "kênh AI hời hợt" (`SRC-478`). |
| SL-03 | Tên kênh *"Kỹ sư chơi ghita"* | Bị loại qua số đo `SRC-479`: 10/10 kết quả đầu là video dạy đánh đàn guitar (`695k–1,55M` lượt xem), gây lệch tệp nặng. |

## 4. Evidence areas

### DA-1 Định vị và góc
- **Kiểm chứng tên kênh (`SRC-479`):**
  - `"kỹ sư chơi ghita"` trả về 10/10 video hướng dẫn học guitar (`KEYMAN MUSIC` 1,30 triệu lượt, `Lớp Đàn Thuận Guitar` 1,39 triệu lượt, `Key Music Official` 1,55 triệu lượt). Dùng tên này sẽ kéo nhầm tệp người học đàn.
  - `"ConMeoBietBoi"` viết liền chỉ có **2 kết quả nhỏ lẻ** (1.106 và 14 lượt xem) — **sạch hoàn toàn về trùng tên kênh**. Tuy nhiên `"Con Mèo Biết Bơi"` có dấu trả về nhạc thiếu nhi (`BabyBus` 5,79 triệu lượt) và clip mèo. Do đó bắt buộc giữ dạng viết liền **`ConMeoBietBoi`** và khóa banner/tagline/tiêu đề theo từ khóa cơ chế để tránh nhiễu tìm kiếm (`R-37`).
- **Khoảng trống góc tiếp cận (`SRC-479`, `SRC-250`, `SRC-257`):**
  - Các chủ đề nền tảng (*CPU*, *Wi-Fi*, *Internet*, *Pin Lithium*) có video lớn trên YouTube Việt Nam nhưng phần lớn đã xuất bản **4–7 năm trước** từ các kênh tổng hợp kiến thức (`KIẾN THỨC THÚ VỊ Official`, `Tri Thức Nhân Loại`, `Soi Sáng`).
  - Ở các chủ đề thời sự/hệ thống cụ thể: `"tại sao bình gas phát nổ"` có **9/10 kết quả đầu là clip tin hiện trường báo chí** (Tiền Phong, Thanh Niên, Sức khỏe & Đời sống, HTV), chỉ có 1 video giải thích cơ chế từ 4 năm trước (39.844 lượt); `"mã hóa đầu cuối hoạt động như thế nào"` chủ yếu ra hướng dẫn bật/tắt Messenger.
- **Kết luận:** Không có gì loại ngách; định vị `SL-01` (bắt từ vấn đề/xu hướng → giải thích cơ chế bằng tư duy kỹ sư) có chỗ đứng rõ ràng hơn kênh tin tức hoặc kênh dạy code thuần túy. Chuyển De-risk: đo độ nhận diện và CTR với tên `ConMeoBietBoi` (`A34`).

### DA-2 Tâm lý khán giả
- **Cơ chế thu hút:** Khoảng trống tò mò giữa *cái thấy bề mặt* (tin nóng / thiết bị dùng hằng ngày) và *cơ chế ẩn bên dưới* (`PSY-4` tò mò nhận thức + `ND-2` nhu cầu năng lực/hiểu biết từ [Demand-Criteria](../../../Project-Management/Initiation-phase/Discover/Frameworks/Demand-Criteria.md)).
- **Niềm tin với nội dung kỹ thuật (`SRC-251`, `SRC-252`, kinh nghiệm `AMN-11`):** Khán giả quan tâm công nghệ/kỹ thuật đánh giá cao người có nền tảng thật, dẫn nguồn rõ và không phóng đại. Việc owner dùng giọng thật và xuất hiện Hybrid trực tiếp giải bài toán niềm tin (`PRB-4` của `AMN-11`).
- **Kết luận:** Không có gì loại; đầu ra là bộ nguyên tắc trải nghiệm `AX-1..AX-8` dưới đây.

#### §4.2a Trải nghiệm người xem (AX)
*(Bản nháp cho `AMN-14`; mọi brief video của ngách kế thừa khi qua Gate 2.)*

| ID | Người xem cần | Bằng chứng / Cơ sở | Đo bằng |
| :--- | :--- | :--- | :--- |
| AX-1 | Trong 15–30 giây đầu thấy ngay một nghịch lý hoặc câu hỏi cơ chế gắn với chủ đề đang quan tâm, hiểu kênh nói về giải thích cơ chế (bù cho tên `ConMeoBietBoi`) | `SRC-56` (Intro 30s); `SRC-479` (`R-37`) | Intro 30s (`YouTube Studio`); `KPI-1` (Shorts) |
| AX-2 | Người trình độ lớp 9 vẫn nắm được bối cảnh và mạch logic của vấn đề phức tạp; mọi thuật ngữ được giải thích ngắn bằng ví dụ gần gũi trước khi dùng sâu | `00_PROJECT_CONSTITUTION.md` §2; `ED-03` (`SRC-480`) | Giữ chân đoạn đầu; phản hồi bình luận |
| AX-3 | Thấy cơ chế vận hành trực quan qua sơ đồ hệ thống / nhân quả / luồng chạy từng bước, không chỉ nghe đọc chữ | `01_EDITORIAL_RULES.md` §5; [D-155](../../../Decisions/D-155_pro007-html5-svg-gsap-playwright-motion-overlay.md) | Giữ chân quanh đoạn mô phỏng |
| AX-4 | Phân biệt rõ đâu là điều đã xác nhận (`Confirmed`), đâu là suy luận (`Inferred`), đâu là chưa có kết luận (`Unknown`) | `02_EVIDENCE_RULES.md` §1; `RED-01`, `RED-02` | Tỷ lệ bình luận phản bác có lý; kiểm biên tập |
| AX-5 | Nhận được câu trả lời trọn vẹn cho câu hỏi trung tâm, không cố tình giấu đáp án để kéo dài video | `00_PROJECT_CONSTITUTION.md` §2 | Tỷ lệ xem hết / thời lượng xem trung bình |
| AX-6 | Thấy sự có mặt thật của người dẫn (giọng thật, góc quay Hybrid/đạo cụ thực tế) để tin tưởng đây là phân tích của kỹ sư thật, không phải nội dung AI rập khuôn | `SRC-228`; `SRC-478` | Tỷ lệ sub mới (`KPI-3`); bình luận |
| AX-7 | Rút ra được một quy luật hoặc nguyên lý áp dụng/quan sát được sau khi xu hướng qua đi (`O4`, `AC5`, `ED-06`) | Clarify `O4`, `AC5` | Lượt lưu / chia sẻ (`KPI-4`) |
| AX-8 | Có một câu hỏi gợi mở hoặc liên kết tự nhiên sang video cơ chế/evergreen tiếp theo trong cụm | `01_EDITORIAL_RULES.md` §3.2 | Tỷ lệ xem video tiếp theo; bình luận |

### DA-3 Xã hội và văn hóa
- **Khán giả mục tiêu:** Khán giả Việt Nam tò mò về công nghệ, kỹ thuật và cơ chế thế giới (người đi làm kỹ thuật/phi kỹ thuật, sinh viên, người hay đọc tin công nghệ-khoa học).
- **Nhạy cảm văn hóa & pháp lý:** Chủ yếu thuộc mảng kỹ thuật, vật lý, hệ thống số nên ít rủi ro văn hóa/tôn giáo; điểm cần giữ nghiêm là khi giải thích **tai nạn kỹ thuật / cháy nổ / sự cố an ninh mạng** có thiệt hại người thật: tuân thủ `[RED-02]` (không kết luận thay cơ quan điều tra khi chưa có báo cáo) và `[RED-05]` (không khai thác nỗi đau hay nêu tên nạn nhân cá nhân).
- **Kết luận:** Không có gì loại ngách.

### DA-4 Hành vi trên nền tảng
- Video giải thích cơ chế tiếng Việt nhiều lượt xem trên YouTube đa số là **video dài 5–17 phút** (`SRC-479`: `KIẾN THỨC THÚ VỊ` 5:23–9:16, `Tri Thức Nhân Loại` 8:30–17:11, `Sâu Kén` 32:07, `Lật Mở` 14:45). Điều này khớp với định dạng `16:9` 8–12 phút đã chọn ở [D-157](../../../Decisions/D-157_open-amn14-everything-explained-discover.md).
- Tín hiệu giữ chân 30 giây đầu (`Intro`, `SRC-56`) quyết định người xem có ở lại với định dạng dài hay không; hành vi chuyển đổi từ Shorts phễu sang video dài tiếng Việt của kênh mới chưa đo → **Chuyển De-risk**.
- **Kết luận:** Không có gì loại ngách; hiệu quả phễu Shorts → Long-form là giả định cần đo (`A35`).

### DA-5 Thị trường
- **Cầu thực tế (`CR-32` ✅, `SRC-479`):** Có nhiều video tiếng Việt về cơ chế công nghệ & vật lý đạt >100.000 đến >1,7 triệu lượt xem (`CPU` 1,76 triệu; `Wi-Fi` 1,02 triệu; `AI là gì` 972 nghìn; `Pin` 266 nghìn; `Internet` 256 nghìn; `LLMs` 374 nghìn; `Lật Mở` mới 1 tháng đạt 60,7 nghìn).
- **Điều kiện kiếm tiền (`SRC-114`, `SRC-339`, `SRC-340`, `SRC-57`):**
  - YouTube Partner Program mở cho Việt Nam (`SRC-114`, `SRC-339`).
  - Từ `2027-02-01`, kênh mới cần `1.000` sub + `8.000` giờ xem hợp lệ trong 365 ngày hoặc `20 triệu` lượt Shorts trong 90 ngày (`SRC-340`). Video `16:9` 8–12 phút tính vào đường `8.000` giờ xem và đủ điều kiện chèn quảng cáo giữa video (`≥ 8 phút`, `SRC-57`).
- **RPM tiếng Việt (`CR-38`):** **Unknown** — dự án chưa có nguồn đo RPM thực tế cho nội dung giải thích khoa học/công nghệ tiếng Việt (`R-41`).
- **Kết luận:** Không loại ngách ở Gate 2; mô hình doanh thu bổ sung (tài trợ công cụ, khóa học/sản phẩm số nếu cần bù RPM tiếng Việt) xét ở Plan sau khi có số liệu giữ chân.

### DA-6 Nguồn và quyền
- **Kho 50 chủ đề (`CR-23` ✅):** Tổ hợp `PIL-01` (vi xử lý, bộ nhớ, RTOS, giao thức mạng/Wi-Fi, mã hóa, kiến trúc AI/LLM, cảm biến, an ninh mạng, phần cứng tiêu dùng) + `PIL-02` (âm học/sóng âm/đàn guitar, điện-nhiệt-pin, áp suất/cháy nổ, cơ khí, hạ tầng) dễ dàng vượt 50 chủ đề độc lập. Hơn nữa phần lớn chủ đề evergreen/mechanism không phụ thuộc tin tức ngày một ngày hai.
- **Nguồn kiểm chứng:** Tài liệu kỹ thuật chính thức của nhà sản xuất (datasheet, RFC, chuẩn IEEE, tài liệu học thuật), báo cáo điều tra kỹ thuật công khai, nghiên cứu khoa học; chủ đề nào không có nguồn cấp 1–3 bị loại ngay ở cổng `Topic Qualification`.
- **Quyền hình ảnh (`C1`, `Mức B`):** 100% hình thân bài dùng **sơ đồ động tự dựng** (`D-155`), ảnh/clip quay thật của owner (mạch, thiết bị đo, đàn guitar), và dữ liệu/ảnh `CC0`/Public Domain nếu có. Tuyệt đối không dùng clip báo chí hoặc ảnh hiện trường giữ bản quyền (`Mức C`).
- **An toàn nghề nghiệp (`Q-018`):** Mọi ví dụ từ kinh nghiệm nhúng phải viết mới ở mức nguyên lý, không lộ mã nguồn, kiến trúc hay khách hàng nơi làm việc.
- **Kết luận:** Không có gì loại ngách; điểm cần theo dõi là quy tắc không suy đoán khi sự vụ thời sự chưa có kết luận gốc (`R-39`).

### DA-7 Đối thủ
- **Nhóm kênh lớn tổng hợp (`SRC-479`):** `KIẾN THỨC THÚ VỊ Official`, `Tri Thức Nhân Loại`, `Soi Sáng` — mạnh về độ phủ rộng nhưng nhiều video nền đã cũ (4–7 năm trước) và theo lối tóm tắt đại chúng, không đi từ góc kỹ sư phần cứng/nhúng.
- **Nhóm kênh lập trình/AI (`SRC-250`, `SRC-479`):** `Dũng Lại Lập Trình`, `Phạm Huy Hoàng`, `Sâu Kén`, `Lật Mở`, `Orzlab` — thiên về phần mềm/AI/nghề nghiệp, ít chạm giao điểm **phần cứng – thế giới vật lý (`PIL-02`)** hoặc bóc tách sự kiện kỹ thuật đời thực.
- **Kênh mới nổi đáng chú ý:** `Lật Mở` (1 tháng trước đạt `60.768` lượt xem cho *"A.I Hoạt Động Như Thế Nào?"*, `14:45`), chứng tỏ khán giả tiếng Việt vẫn xem mạnh các bài giải thích cơ chế làm mới và có chiều sâu.
- **Kết luận:** Thị trường có đối thủ nhưng chưa bão hòa ở góc **kỹ sư thật kết hợp đồ họa cơ chế + kết nối sự kiện đời thực** (`CR-31` 🟡).

### DA-8 Chính sách và rủi ro
- **Nguyên bản & chống lặp (`SRC-228`, đã đọc):** Chính sách `Inauthentic content` cho phép dùng khung trình bày nhất quán nếu mỗi video có câu chuyện, trọng tâm và giá trị giáo dục riêng. Giọng thật + xuất hiện Hybrid + mô hình cơ chế riêng từng tập đáp ứng tốt tiêu chuẩn này, nhưng vẫn giữ kiểm `R-17` ở mọi video.
- **Khai báo AI (`SRC-192`, đã đọc):** Đồ họa thông tin (`infographic`), chỉnh màu/âm thanh, hỗ trợ dàn ý không phải khai báo AI; chỉ khai báo nếu có cảnh AI trông như sự kiện/người thật (`[RED-04]` vốn đã cấm).
- **Rủi ro riêng:** `R-37` (lệch tệp từ tên `ConMeoBietBoi`), `R-38` (sai kiến thức kỹ thuật ngoài mảng nhúng), `R-39` (thiếu kết luận điều tra gốc với tin thời sự), `R-40` (vượt `14 giờ/tuần`), `R-41` (RPM tiếng Việt thấp).
- **Kết luận:** Không có gì loại ngách; ghi `R-37..R-41` vào [Approach §7](../../../Project-Management/Initiation-phase/Approach.md#7-risk-register).

### DA-9 Sản xuất và chi phí
- **Chuỗi sản xuất:** Nghiên cứu & lập `Topic Brief` + `Source Dossier` → vẽ `Mechanism Modeling` → viết kịch bản tiếng Việt → tự thu giọng & quay Hybrid (điện thoại/webcam có sẵn, **chưa chi mua thiết bị mới**) → dựng đồ họa động `HTML5 + SVG + GSAP` ghép `vidkit` ([D-155](../../../Decisions/D-155_pro007-html5-svg-gsap-playwright-motion-overlay.md)).
- **Giờ sản xuất (`C3 = 14 giờ/tuần`):** Chưa đo thực tế cho mô hình Hybrid + sơ đồ động `16:9` 8–12 phút (**ước tính là rủi ro cao**, `R-40`, `A33`). Cần tái sử dụng thư viện component sơ đồ (block diagram, waveform, packet flow, feedback loop) để giảm giờ dựng từ video thứ 2 trở đi.
- **Chi phí:** `0 USD` chi phí giọng nói (tự thu) và `0 USD` chi phí dựng/đồ họa (dùng `vidkit` + Playwright cục bộ); thiết bị quay dùng đồ có sẵn ở De-risk.
- **Kết luận:** Không loại ngách ở Discover, nhưng **phải đo giờ làm thật của 1 video thử (`A33`, `KPI-7`) ngay bước đầu tiên nếu vào De-risk**.

### DA-10 Hệ thống và phản chứng
- **Ba câu hỏi bác bỏ:**
  1. *Video số 50 lấy nguyên liệu ở đâu?* → Có sẵn >50 chủ đề bền trong `PIL-01` + `PIL-02`, không lệ thuộc vào tin nóng hằng ngày (`CR-23` ✅).
  2. *Khán giả có nhờn sau 3 video không?* → Có thể nhờn nếu mọi tập đều giảng giáo điều hoặc mở cùng một kiểu câu hỏi → luân phiên 5 định dạng (`FMT-A..E`) và luôn neo vào một nghịch lý hoặc sự kiện cụ thể (`ED-01`).
  3. *Biến số bị bỏ sót nào có thể giết ngách?* → **(a) Quỹ `14 giờ/tuần` (`C3`)** bị vỡ khi gánh cả quay mặt Hybrid lẫn dựng đồ họa dài 8–12 phút, dẫn tới nhịp đăng quá thưa không đủ `8.000` giờ xem/năm; **(b) Tên `ConMeoBietBoi`** gây hiểu nhầm ở 0 sub nếu thumbnail/tiêu đề không khóa rõ chủ đề cơ chế.
- **Vòng phản hồi & độ trễ:** Video dài cần 3–6 tháng để thuật toán phân loại đúng tệp người xem (`TR-5`), nhất là khi tên kênh không tự mô tả chủ đề; đổi lại mỗi video cơ chế evergreen tích lũy lượt xem tìm kiếm dài hạn (`CR-39`).
- **Ba bẫy hệ thống & `TR-1..TR-5`:** Không đứt nguồn (`S1`); không mất lợi thế bất đối xứng vì chính chuyên môn kỹ sư nhúng + giọng/mặt thật là rào cản (`CR-33`); rủi ro lớn nhất nằm ở **`TR-3` (Outlier emulation — tham vọng dựng đồ họa quá công phu so với `14 giờ/tuần`)** và **`TR-5` (Flatline panic — bỏ cuộc sớm trong 3 tháng đầu)**.

## 5. Chấm theo Niche-Criteria
*(Nhận định từ bằng chứng Discover mỏng, chưa có kiểm độc lập theo [D-041](../../../Decisions/D-041_amn11-gate2-pass-to-derisk.md).)*

| Lớp | Tiêu chí | Mức | Mảng | Bằng chứng |
| :--- | :--- | :-: | :--- | :--- |
| 0 | CR-36 An toàn chính sách và người thật | ✅ | DA-8 | `SRC-228`, `SRC-192`; quy tắc `[RED-02]`, `[RED-05]` tránh bạo lực/quy kết |
| 0 | CR-35 Hình không cần dữ liệu khó | ✅ | DA-6, DA-9 | Đồ họa sơ đồ tự dựng (`D-155`) + quay Hybrid đạo cụ thật; không cần tư liệu ngoài |
| 0 | CR-40 Remake, không copy | ✅ | DA-6 | 100% kịch bản & sơ đồ tự làm từ nguồn kỹ thuật (`C1`) |
| 0 | CR-42 Trọn chuyện trong video ngắn (phễu) | 🟡 | DA-1, DA-4 | Trục chính là `16:9` 8–12 phút (`D-157`); bản Shorts cắt phễu cần giữ 1 cơ chế gọn 1–3 phút (nhận định) |
| 0 | CR-41 Owner kiểm chứng được nguồn | ✅ | DA-6 | Tiếng Việt và tiếng Anh kỹ thuật owner đều đọc được (`Q-018`, `SRC-478`) |
| 1 | CR-31 Cung đúng chủ đề còn trống | 🟡 | DA-1, DA-7 | `SRC-479`: trống ở góc kỹ sư bóc tách cơ chế từ sự kiện thời sự (vd nổ gas, mã hóa); chủ đề nền tảng có video lớn nhưng cũ |
| 1 | CR-33 Lợi thế khó sao chép của owner | ✅ | DA-1, DA-6 | Nền tảng kỹ sư cơ điện tử (liên ngành cơ khí–điện–nhúng–AI), tư duy trừu tượng/hệ thống + giọng/mặt thật (`Q-018`, `SRC-478`, `SRC-480`) |
| 1 | CR-30 Chạm một nhu cầu có nguồn | 🟡 | DA-2, DA-5 | `SRC-479`: cầu thực tế lớn trên YouTube VN; chưa có khảo sát riêng cho góc `SL-01` |
| 1 | CR-43 Câu mở trong giây đầu | 🟡 | DA-1, DA-2 | Có nghịch lý cơ chế làm hook (nhận định); cần đo Intro 30s & `KPI-1` trên video thật (`A34`) |
| 1 | CR-32 Nhu cầu kế bên đã chứng minh | ✅ | DA-5 | Nhiều video giải thích công nghệ/vật lý tiếng Việt >100k đến >1,7M lượt (`SRC-479`) |
| 2 | CR-23 Kho nguồn đủ lớn | ✅ | DA-6 | `PIL-01` + `PIL-02` >50 chủ đề kỹ thuật & vật lý độc lập (lập luận kiểm chứng) |
| 2 | CR-34 Quyền của nguồn | ✅ | DA-6 | Chỉ dùng dữ kiện/tài liệu kỹ thuật công khai + 100% hình/âm tự tạo |
| 2 | CR-38 Doanh thu | ❔ | DA-5 | RPM tiếng Việt chưa có nguồn đo (`Unknown`, `R-41`) |
| 2 | CR-39 Lâu bền và giữ chân | 🟡 | DA-10 | Nội dung evergreen tích lũy lâu dài (lập luận); giữ chân `16:9` chưa đo (`A35`) |
| 2 | CR-37 Hợp một người | 🟡 | DA-9 | Tự thu giọng + Hybrid hợp một người, nhưng tải dựng đồ họa dài chưa đo (`A33`) |
| 2 | CR-22 Chi phí hình mỗi video | ❔ | DA-9 | Chưa đo giờ làm sơ đồ `PRO-007` cho 1 tập dài (`A33`) |
| 2 | CR-44 Nhịp đăng của loạt thử | 🟡 | DA-9 | Loạt thử `16:9` trong `14 giờ/tuần` rủi ro căng giờ (`R-40`, `A33`) |
| 2 | CR-24 Khoảng trống theo mẫu | 🟡 | DA-1, DA-7 | Đo 9 truy vấn chủ đề tiếng Việt (`SRC-479`): 100% có video, nhưng góc kỹ sư + thời sự còn trống ở 2–3 truy vấn |

## 6. Đối chiếu Clarify
| Mã Clarify | Với ngách này | Trạng thái |
| :--- | :--- | :--- |
| P1–P5 | Giải `P2` (chọn ngách), hướng `P1` qua đường `8.000` giờ xem (`D-157`), `P4` giải qua quy luật áp dụng ở mỗi bài cơ chế (`ED-06`); `P3`, `P5` kiểm bằng số đo thật | Đã trả lời phần định hướng; hiệu quả `TODO → De-risk phase` |
| O1–O5, DL1–DL4 | `O1`: đường `8.000` giờ xem dài (`SRC-340`, `D-088`); `O4`/`AC5`: mỗi bài có phần nguyên lý cốt lõi từ *Mechanism Modeling*; `O5`: đo qua giữ chân dài + phễu Shorts; `DL1`: tạo kênh riêng `ConMeoBietBoi` chỉ sau Gate 2 & chốt WIP | Đã trả lời phần định hướng; đo ở De-risk |
| G1–G9 | `G2` chốt tiếng Việt (`2B`), `G3` chốt `16:9` 8–12 phút + Shorts phễu (`3B`), `G5` nguồn kỹ thuật công khai + tự quay/vẽ; `G1` chờ Gate 2; `G4` dùng `vidkit` + `PRO-007` + quay đồ có sẵn; `G7`, `G8`, `G9` đo ở De-risk/Plan | Đang xử lý (`D-157`, `Q-035`) |
| C1–C8 | `C1`: remake 100% + đồ họa tự dựng (`Mức B`); `C2`: `0 USD` ở Discover & spike đầu (không mua thiết bị mới); `C3`: **`14 giờ/tuần` ở thời điểm Discover (được cập nhật lên tổng `35 giờ/tuần` toàn bộ các kênh theo [D-170](../../../Decisions/D-170_amn14-two-mode-editorial-and-know-understand-apply-clusters.md)) — tải bền vững cho `AMN-14` vẫn cần đo thật (`R-40`)**; `C5`: đạt `SRC-228` & `SRC-192`; `C7`: tạo kênh, đăng bài & chi phí do owner duyệt; `C8`: YPP mở cho Việt Nam (`SRC-114`) | `C3` cần đo tải thật ở De-risk (`A33`) |
| Q-009 | Ngoại lệ có phạm vi cho `AMN-14`: cho phép lộ mặt mức Hybrid nếu owner duyệt Gate 2 (`Q-035`) | Đã trả lời cho `AMN-14`; chờ khóa ở Gate 2 |
| A6, A8, A9 | Sinh 5 giả định mới `A33..A37` cho `AMN-14` ở §6a | Đã lập |
| AC1–AC6 | `AC1` đường `8.000` giờ xem; `AC3` chuẩn hóa qua quy trình 8 tầng + thư viện component đồ họa; `AC5` kiểm qua *Mechanism Modeling* | Đã đối chiếu |
| R | Sinh 5 rủi ro `R-37..R-41` vào [Approach §7](../../../Project-Management/Initiation-phase/Approach.md#7-risk-register) | Đã ghi |

## 6a. Giả định rủi ro nhất (vào sổ giả định)
*(Xếp theo Impact × Uncertainty; đã ghi vào [Docs/README.md §6](../../../README.md#6-assumption-log).)*

| A | Giả định | Kiểm bằng (spike S hoặc KPI) |
| :--- | :--- | :--- |
| A33 | (AMN-14) Một video `16:9` (thời lượng tự nhiên theo nội dung — `D-163`; Mechanism Modeling + quay Hybrid + đồ họa `PRO-007`) sản xuất được trong phần tải bền vững dành cho `AMN-14` từ tổng công suất khai báo `35 giờ/tuần` toàn các kênh (`C3`, [D-170](../../../Decisions/D-170_amn14-two-mode-editorial-and-know-understand-apply-clusters.md)) | Đo giờ từng khâu (`KPI-7`) trên tập thử Pilot 01 `Level 1` (`CR-22`) |
| A34 | (AMN-14) Thương hiệu `ConMeoBietBoi` kết hợp banner/tiêu đề nêu rõ cơ chế không bị sụt CTR hay lệch sang tệp thiếu nhi/giải trí | CTR và Intro 30 giây (`SRC-56`) trên 3–5 video đầu |
| A35 | (AMN-14) Kênh mới 0 người đăng ký giải thích cơ chế `PIL-01` + `PIL-02` bằng tiếng Việt (kết hợp góc "Trend → Cơ chế") đạt giữ chân và tăng trưởng đủ tiến tới `8.000` giờ xem trong 365 ngày | Trung vị `KPI-1`, `KPI-2`, `KPI-3`, thời gian xem trung bình và `KPI-8` |
| A36 | (AMN-14) Kết hợp quay Hybrid của owner và sơ đồ động `HTML5/SVG/GSAP` qua được xét duyệt nguyên bản (`SRC-228`) và giữ quảng cáo đầy đủ, kể cả khi giải thích sự cố kỹ thuật (`[RED-02]`, `[RED-05]`) | Kết quả xét duyệt YPP và nhãn quảng cáo YouTube Studio |
| A37 | (AMN-14) Nền tảng kỹ sư cơ điện tử + tư duy hệ thống của owner giúp kiểm chứng chính xác cả `PIL-01` (số/nhúng/AI) lẫn `PIL-02` (cơ khí/điện/vật lý) từ nguồn cấp 1–3, và giải thích đạt chuẩn học sinh lớp 9 vẫn hiểu mà không làm sai bản chất | Kiểm độc lập dữ kiện trước Tầng 7, test hiểu với người không chuyên, và tỷ lệ bình luận phản bác có lý (`R-38`) |

## 6a2. Rủi ro (ghi ở Approach §7)
| R | Rủi ro của ngách | Cách xử lý |
| :--- | :--- | :--- |
| R-37 | (AMN-14) Tên `ConMeoBietBoi` không tự mô tả chủ đề hoặc bị nhiễu tìm kiếm sang `"Con Mèo Biết Bơi"` (nhạc thiếu nhi, `SRC-479`), làm giảm CTR hoặc kéo sai tệp | Viết liền `ConMeoBietBoi`; khóa banner/tagline/3 giây đầu nêu rõ giải thích cơ chế; tiêu đề tập dùng từ khóa Search/Mechanism-first |
| R-38 | (AMN-14) Sai kiến thức ở mảng chuyên sâu ngoài cơ điện tử cốt lõi hoặc đơn giản hóa tới mức sai bản chất để hợp mức lớp 9, khiến cộng đồng chuyên môn phản bác công khai | Chỉ chọn chủ đề có nguồn cấp 1–3 (`02_EVIDENCE_RULES.md`), hoàn tất *Mechanism Modeling* trước kịch bản, tách rõ `Confirmed/Inferred/Unknown` (`A37`) |
| R-39 | (AMN-14) Làm chủ đề thời sự (tai nạn, sự cố mạng) khi chưa có báo cáo điều tra gốc dẫn tới suy đoán sai hoặc trễ sóng xu hướng | Chỉ dùng tin thời sự làm điểm mở khi đã có kết luận kỹ thuật hoặc giới hạn chặt vào phần cơ chế vật lý/hệ thống đã biết (`[RED-02]`) |
| R-40 | (AMN-14) Quay Hybrid + vẽ sơ đồ động `16:9` vượt phần phân bổ bền vững cho `AMN-14` trong tổng `35 giờ/tuần` toàn các kênh (`C3`, [D-170](../../../Decisions/D-170_amn14-two-mode-editorial-and-know-understand-apply-clusters.md)), làm nhịp đăng thưa và không đạt `8.000` giờ xem/năm (`SRC-340`) | Tái sử dụng component đồ họa `PRO-007`; giới hạn cảnh quay mặt ở mở/chốt; đo giờ ngay video thử đầu tiên (`A33`) |
| R-41 | (AMN-14) RPM nội dung khoa học/công nghệ tiếng Việt thấp (`Unknown`, `CR-38`), bật kiếm tiền xong doanh thu quảng cáo thấp | Theo dõi RPM thật khi đủ ngưỡng; lập kịch bản doanh thu bổ sung (tài trợ công cụ, sản phẩm số) tại Plan |

## 6b. Discover findings (AMN-14 DS)
| ID | Phát hiện | Ảnh hưởng (mã P, O, AC, C, G, A, R) | Chứng minh bằng |
| :--- | :--- | :--- | :--- |
| DS-1 | Tên *"Kỹ sư chơi ghita"* trùng 10/10 kết quả dạy đàn Guitar (`SRC-479`), còn `ConMeoBietBoi` gần như trống nhưng bản có dấu `"Con Mèo Biết Bơi"` ra video thiếu nhi | G1, CR-31, R-37, A34 | `SRC-479` |
| DS-2 | Thị trường Việt Nam có cầu thực tế >100k–1,7M lượt xem cho cơ chế công nghệ & vật lý, trong khi chủ đề thời sự (vd nổ gas) ngập tin hiện trường báo chí và thiếu bài bóc tách cơ chế | P2, O5, CR-31, CR-32, A35 | `SRC-479`, `SRC-250`, `SRC-257` |
| DS-3 | Kết hợp `PIL-01` + `PIL-02`, giọng/mặt Hybrid của kỹ sư thật và sơ đồ động `PRO-007` giải quyết đồng thời khoảng trống nguồn hình `C1` và uy tín chống `Inauthentic content` | C1, C5, CR-33, CR-35, CR-36, A36 | `SRC-228`, `SRC-192`, `SRC-478`, [D-155](../../../Decisions/D-155_pro007-html5-svg-gsap-playwright-motion-overlay.md) |
| DS-4 | Rủi ro vận hành lớn nhất không phải nguồn đề tài mà là ngân sách thời gian `C3` (14 giờ/tuần) cho video dài 8–12 phút quay Hybrid + sơ đồ | C3, O2, AC3, CR-37, CR-44, R-40, A33 | [Clarify §5.1](../../../Project-Management/Initiation-phase/Clarify/Clarify.md), `SRC-340` |

## 7. Chuyển De-risk
*(Chỉ mở nếu owner duyệt Gate 2 VÀ tạm dừng 1 trong 2 ngách đang hoạt động `AMN-8` hoặc `AMN-13`, [D-157](../../../Decisions/D-157_open-amn14-everything-explained-discover.md).)*

| Câu hỏi | Vì sao không trả lời được ở Discover | Đo bằng |
| :--- | :--- | :--- |
| Một video dài `16:9` (8–12 phút) quay Hybrid + sơ đồ động `PRO-007` + cắt 1 Short phễu mất bao nhiêu giờ thật? | Chưa dựng thử với thư viện component sơ đồ | `A33`, `KPI-7`, `CR-22` (1 video thử đầu tiên) |
| Khán giả Việt Nam có click và ở lại với thương hiệu `ConMeoBietBoi` ở góc `PIL-01` + `PIL-02` không? | Tìm kiếm công khai không đo được CTR, Intro và sub chuyển đổi | `A34`, `A35`, Intro 30s (`SRC-56`), `KPI-1..3` |
| Góc Hybrid + `PRO-007` có qua xét duyệt nguyên bản và giữ quảng cáo đầy đủ không? | Chỉ kiểm chứng được trên kênh/video thật | `A36`, trạng thái YouTube Studio |

## 8. Conclusion and Gate 2
- **Kết luận:** **Đủ cơ sở đề nghị vào De-risk có điều kiện** cho `AMN-14` với cấu hình đã khóa ở [D-157](../../../Decisions/D-157_open-amn14-everything-explained-discover.md) & [Q-035](../../../README.md#5-open-question-register): tên kênh **`ConMeoBietBoi`**, ngôn ngữ tiếng Việt, trục chính `16:9` 8–12 phút + Shorts phễu, khóa 2 trụ cột **`PIL-01` + `PIL-02`**, lộ mặt Hybrid.
- **Điều kiện bắt buộc để mở De-risk (quyết định của owner):**
  1. **Thu xếp trần 2 ngách (`Strategy §1`, `D-157`):** Chọn **tạm dừng `AMN-8` hay `AMN-13`** để nhường 1 suất De-risk cho `AMN-14` (hoặc giữ `AMN-14` ở trạng thái *Gate 2 Đạt — chờ mở De-risk* cho tới khi hoàn tất mốc hiện tại của `AMN-13`).
  2. **Spike đầu tiên khi vào De-risk:** Chỉ làm **1 video thử `16:9` + 1 Short cắt phễu** để đo giờ thực tế (`A33`, `KPI-7`) và dựng bộ component sơ đồ mẫu `PRO-007`, không chi tiền mua thiết bị mới và không tạo kênh công khai trước khi chốt đề tài thử.
- **Owner duyệt:** **Gate 2 PASS (2026-11-26, [D-158](../../../Decisions/D-158_amn14-gate2-pass-and-topic09-pilot.md))** — nới tạm trần 3 ngách ở De-risk, mở tập thử 01 `TOPIC-09` ([EPIC-023](../../../../Tasks/epics/EPIC-023_derisk-everything-explained/README.md)).

## Sources
- **[SRC-478](../../../README.md#7-source-register):** Owner trong chat, 2026-11-26 ([D-157](../../../Decisions/D-157_open-amn14-everything-explained-discover.md)).
- **SRC-479:** Kết quả tìm kiếm công khai YouTube (`hl=vi&gl=VN`) 12 truy vấn (`ConMeoBietBoi`, `Con Mèo Biết Bơi`, `kỹ sư chơi ghita`, 9 chủ đề `PIL-01` + `PIL-02`), 2026-11-26 ([`Docs/Evidence/SRC-479.tsv`](../../../Evidence/SRC-479.tsv)).
- **Nguồn dùng chung trích dẫn từ `Docs/README.md` §7:** `SRC-56`, `SRC-57`, `SRC-114`, `SRC-192`, `SRC-228`, `SRC-250`, `SRC-251`, `SRC-252`, `SRC-257`, `SRC-339`, `SRC-340`.
