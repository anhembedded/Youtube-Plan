# Brief — Thần tinh tú Đồng Dương (AMN-8, video thử 01)

| Field | Value |
| :--- | :--- |
| Version | 0.7 (2026-11-06): thêm §2a truy vết mục tiêu (O, AC của Clarify) · 0.6 (2026-11-06): thêm PB-21 (chính sách "inauthentic content", SRC-189); PB-20 không dùng ở video 01 · 0.5 (2026-11-06): trạng thái PB-4, PB-6, PB-12 theo kịch bản 0.9 và mẫu dựng · 0.4 (2026-11-04): thêm PB-17 đến PB-19 (giọng AI, sổ quyền, vùng an toàn) · 0.3 (2026-11-04): trạng thái theo kịch bản bản 3 và kiểm độc lập lần 3 · 0.2: theo lần 1 · 0.1 |
| Status | Owner duyệt kịch bản bản 4 và font ([D-018](../../../../Decisions/D-018_pilot01-script-font-and-q009.md)); còn kiểm ở bản dựng (S-3) |
| Task | [EPIC-006B](../../../../../Tasks/epics/EPIC-006_derisk-museum-object-stories/completed/EPIC-006B_s2-pilot-script.md) |
| Subject | Hiện vật số 1 của [S-1](../../Research/S1_object-shortlist.md): *Enthroned planetary deity*, Cleveland 1935.147, Champa, Đồng Dương, 850–875 (SRC-149) |
| Next step | Kiểm PB còn Partly và Not yet trên bản dựng (S-3) và trước khi đăng (S-4) |

**Hiện vật của video này** (đối chiếu trước khi dựng):

<img src="images/1935.147_web.jpg" alt="Enthroned planetary deity, Cleveland Museum of Art 1935.147" width="280">

*Enthroned planetary deity*, Champa, Đồng Dương, 850–875; sa thạch, 86,5 cm. The Cleveland Museum of Art, số hiệu **1935.147** (mã API 114975), [trang hiện vật](https://clevelandart.org/art/1935.147). Ảnh CC0 (SRC-149), tải 2026-11-04. Nhận diện: ngồi trên ngai, một gối dựng (bên trái ảnh), tay trái của tượng cầm dao ngắn (bên phải ảnh), bông tai tròn lớn, tấm phù điêu mặt kirtimukha ở giữa bệ. Ảnh để dựng, đã tải sẵn: [images/VA-01_statue-1935.147-print.jpg](images/VA-01_statue-1935.147-print.jpg) (2125×3400, 3,6 MB, đủ phóng 1,5 đến 2 lần trên khung 1080×1920). Bản [full TIFF](https://openaccess-cdn.clevelandart.org/1935.147/1935.147_full.tif) nặng khoảng 47 MB nên không lưu trong repo; tải khi cần phóng sâu hơn.

## At a glance
| | |
| :--- | :--- |
| Khán giả và lời hứa | Người xem tiếng Anh thích hiện vật và lịch sử, có nhóm gốc Việt (DS-9). Lời hứa: năm 1935, chính bảo tàng giữ một bức tượng Việt Nam gọi nó bằng một tên khác với bây giờ, và điều đó dạy ta cách đọc điều bảo tàng viết |
| Insight | Điều một bảo tàng viết về hiện vật là cách đọc của một người, ở một năm: nhãn năm 1935 cho ta biết về năm 1935 (ghi sau khi đăng, D-035) |
| Định dạng | Dọc, 61 đến 180 giây, một file cho TikTok, YouTube Shorts, Facebook Reels ([Validation-Strategy §3](../../../../Project-Management/Initiation-phase/Discover/Frameworks/Validation-Strategy.md)) |
| Không làm | Nhạc (S-2 §6), tiêu đề cuối cùng (S-2 §8 là nháp) |
| Xong khi | Mọi PB có trạng thái; kịch bản tự kiểm theo PB; kiểm tra độc lập; owner duyệt |

## 1. Requirements
Trạng thái: Met, Partly, Not yet, Waiting.

| ID | Requirement | Answers | Check | Status |
| :--- | :--- | :--- | :--- | :--- |
| PB-1 | Kịch bản tổng hợp ít nhất hai nguồn ngoài bản ghi hiện tại của bảo tàng, có góc riêng; không câu nào diễn lại thẻ mô tả | R-14, R-17, A10, C5 b, DS-3 | So từng câu với bản ghi (SRC-149) | Partly: bản 3 đặt mỗi chi tiết cạnh cách đọc 1935; YouTube mới kết luận (A10) |
| PB-2 | Mỗi dữ kiện truy được về một dòng F-n có nguồn; điều chưa chắc ghi là chưa chắc hoặc bỏ | R-8 | Bảng dữ kiện S-2 §1, cột F ở §2 | Met |
| PB-3 | Câu mở trong khoảng 2 giây đầu đặt một câu hỏi về vật, và video trả lời đúng câu đó | CR-43, KPI-1, DS-6 (PSY-4) | Đọc câu mở, rồi câu trả lời | Met: "Who is he?" ở giây đầu; trả lời theo bản ghi hiện nay (một thần tinh tú) ở SC-3; hành tinh nào thì nói thẳng là bản ghi không nói |
| PB-4 | Dài trên 60 và dưới 180 giây; có một chỗ ngoặt ở giữa | KPI-2, C5 e | Đếm chữ (ước tính), rồi đo file giọng ở S-3 | Met: file giọng 111,2 giây, bản cuối 111,2 giây (đo bằng ffprobe, Results §2) |
| PB-5 | Có một bài học người xem áp dụng được ngoài video | O4, AC5 | Mục trong checklist | Met: owner duyệt kịch bản, gồm bài học SC-8 (D-018) |
| PB-6 | Hình có chuyển động: phóng vào chi tiết, bản đồ làm sẵn có chuyển động (D-022), chữ trên màn hình; không trình chiếu ảnh tĩnh | R-14, C5 b | Bảng lời và hình S-2 §2 | Partly: mẫu dựng cả 9 cảnh có chuyển động (VA-15 đến VA-23); kết luận khi có bản dựng có tiếng (S-3) |
| PB-7 | Không có hình AI trông như ảnh chụp thật; câu trả lời khai báo AI theo Q-009 | C5 d, C5 e, R-6 | Kiểm từng hình; Q-009 | Met: không hình AI; khai báo theo Q-009 (D-018), S-2 §8 |
| PB-8 | Nói thật về việc hiện vật rời Việt Nam (không có ghi chép), không suy diễn là phạm pháp; giọng tôn trọng với tượng tôn giáo | R-15, DS-7 | Đọc lại đoạn nguồn gốc | Met: SC-6 chỉ nói điều bản ghi nói; qua kiểm lần 3; owner duyệt (D-018) |
| PB-9 | Ghi dạng chuyện của video để video sau đổi dạng | R-16 | Một dòng ở S-2 At a glance | Met: "hai cách đọc một hiện vật" |
| PB-10 | Một file xuất cho ba nền tảng, không watermark hay logo; tiêu đề khớp với giây đầu | C5 e, C5 f, KPI-6, A8 | Checklist trước khi đăng (S-4) | Not yet |
| PB-11 | Ghi Cleveland là nguồn ảnh, không dùng logo hay tên bảo tàng như lời bảo trợ | C1, C7, DS-1 (SRC-127) | Đọc mô tả video | Met (S-2 §8) |
| PB-12 | Chỉ dùng ảnh CC0, ảnh miền công cộng đã kiểm giấy phép và owner duyệt, và hình tự làm; không dùng ảnh trang bản tin 1935, không dùng ảnh chưa rõ giấy phép; ảnh miền công cộng luôn ghi nguồn, và ghi tên người chụp khi nguồn nêu (D-027) | C1, C7 (D-014) | Sổ quyền S-2 §7 | Met: ảnh CC0, ảnh Parmentier 1918 (miền công cộng, owner duyệt D-020), hình tự làm; chú thích Fig. 2 và Fig. 167 không ghi người chụp (SRC-172), nên ghi "Source: H. Parmentier, 1918" |
| PB-13 | Làm được trong giờ của loạt thử: một hiện vật, ít loại hình; owner ghi giờ từng khâu | R-18, KPI-7, C3 | Giờ ở S-3 | Not met: owner chọn không ghi giờ (SRC-203) |
| PB-14 | Giọng nằm trong gói ElevenLabs Starter đã duyệt | R-4, C2, DS-5 (D-006) | Số ký tự kịch bản | Met: khoảng 1.690 ký tự kể cả thẻ và IPA (S-2 §4) |
| PB-15 | Tự kiểm theo C5 b, c trước khi owner xem; trượt hai bản thì báo owner | R-17, C5 c | S-2 §9, §10 | Partly: kiểm độc lập 5 lần; lần 1, 2, 4 chưa đạt vì nguồn gốc, câu kết và bản đồ (PB-8, PB-19), không lần nào vì C5 b; lần 3 và 5 đạt. Stop rule (hai lần trượt C5 b) chưa chạm; vẫn báo owner số lần trượt |
| PB-16 | Không lời kêu gọi follow ở video này, để KPI-3 đọc sạch (chỉ đổi một biến) | KPI-3, A12, R-12 | Đọc kịch bản | Met |
| PB-17 | Giọng AI đọc đúng tên riêng (Đồng Dương, Champa, Cham, Indravarman); chỉ dùng thẻ giọng đã chấp nhận | R-8, R-15, KPI-2 | S-2 §3, §4; owner nghe từng tên ở S-3; công cụ kiểm thẻ | Partly: IPA và thẻ có; chờ nghe |
| PB-18 | Mọi tài nguyên (ảnh, bản đồ, font, giọng, trích dẫn, nhạc) có một dòng nguồn và giấy phép | C1, C7, DS-1 | S-2 §7 (VA-n) | Met: owner duyệt font (D-018), bản đồ Natural Earth (D-022); sổ tài nguyên S-2 §7, mỗi tài nguyên một mã VA-n, máy kiểm mã khớp giữa kịch bản và gói giao việc |
| PB-19 | Chữ và mặt tượng nằm trong vùng an toàn của giao diện từng nền tảng; phụ đề đọc được | KPI-1, KPI-2, C5 e, C5 f | S-2 §5; owner xem trước trong ứng dụng | Not yet: kiểm ở S-3 |
| PB-20 | Khâu dựng thuê ngoài theo một gói giao việc bằng văn bản; người dựng chỉ dùng tài nguyên trong gói; nghiệm thu đủ 10 mục trước khi trả tiền | R-19, C1, C7, AC3 (D-021) | [Editor-Brief](Editor-Brief.md) §8 | Không dùng ở video 01: trợ lý dựng bản cuối (D-028); giữ cho khi dùng người dựng |
| PB-21 | Không giống hàng làm theo khuôn: video có lập luận riêng của kênh (không chỉ đọc lại bản ghi bảo tàng), và các video trong loạt không lặp cùng một cấu trúc cảnh, cùng câu mở hay cùng chữ tiêu đề | R-14, R-17, C5 b (SRC-189: "Image slideshows, templated storylines … with minimal or no narrative, commentary, or educational value") | Kiểm độc lập S-2 và so với các video trước của loạt | Partly: video 01 có lập luận 1935 so với nay (trợ lý tự đánh giá; kiểm độc lập lần 7 không chấm mục này); phần "không lặp khuôn" chỉ kiểm được từ video 02 |

## 1b. Trải nghiệm người xem (truy vết sau khi đăng)
Nguyên tắc AX có từ 2026-11-07 (D-035), sau khi video này đã đăng; bảng ghi video đã cho người xem điều gì để đọc biểu đồ giữ người xem cho đúng chỗ. Giây đo từ phụ đề VA-24.

| AX | Ở đâu trong video này | PB | Đọc sau khi đăng |
| :--- | :--- | :--- | :--- |
| AX-1 | SC-1, 0 giây: "Who is he?" trên toàn thân tượng | PB-3 | KPI-1 |
| AX-2 | Câu hỏi "ông là ai" mở ở SC-1, trả ở SC-3 (17 giây); câu "hành tinh nào" mở lại ở SC-9 (106 giây) | PB-3 | Biểu đồ quanh 17 giây và 92 giây (bài học SC-8 ở cuối) |
| AX-3 | Đổi không gian hình: màn chia đôi (SC-2) → cận dao (SC-3) → bệ (SC-4) → ảnh 1918 và bản đồ (SC-5, 46 giây) → đường Paris, Cleveland (SC-6) → câu trích (SC-7) → tấm nhãn (SC-8) | PB-6 | Biểu đồ theo cảnh (Results §3a) |
| AX-4 | Không có khoảnh khắc kinh ngạc riêng; gần nhất là "more than a thousand years" ở SC-5 | — (không có PB; video làm trước AX) | KPI-4 |
| AX-5 | Phần lớn là kể ngôi thứ ba; "you" chỉ ở bài học SC-8 | — (văn phong trước D-034) | KPI-2 |
| AX-6 | Đồng Dương trên bản đồ; ảnh 1918 không đặt dưới câu nói về hiện nay | PB-6 | — |
| AX-7 | SC-8: "who wrote it, and when?" | PB-5 | KPI-3 |
| AX-8 | Mô tả có nguồn và "Narration: AI voice"; chưa có dòng ảnh thật và thẻ hiện vật (có từ D-033) | PB-11 | Bình luận |
| AX-9 | Không có câu hỏi mời bình luận | — | Bình luận |
| AX-10 | "Champa", "Cham" giải thích bằng "central Vietnam" | PB-17 | — |
| AX-11 | Insight ở SC-7 và SC-8; SC-5 (di tích) là Context không nối rõ về Insight; kết ở SC-9 là câu hỏi Surface ("hành tinh nào") | — (làm trước AX) | Biểu đồ ở SC-5 (46–67 giây) |
| AX-12 | Video làm trước AX-12: các cảnh cắt thẳng giữa toàn thân tượng, cận dao, bệ và ảnh 1918, không zoom từ toàn cảnh | — (làm trước AX) | Biểu đồ giữ người xem quanh các chỗ cắt (Results §3a) |

## 2. Coverage of known items
| Item | Covered by |
| :--- | :--- |
| R-4, DS-5 | PB-14 |
| R-5 | Không áp cho kịch bản: RPM, quyết ở Plan |
| R-6 | PB-7 |
| R-7, R-11, R-13, DS-8 | Không áp cho kịch bản: ngưỡng và đường kiếm tiền, owner quyết (C5 a) |
| R-8 | PB-2, PB-17 |
| R-12, A12 | PB-16; đo ở S-4 (KPI-3, KPI-8) |
| R-14, R-17, A10, DS-3 | PB-1, PB-6, PB-15, PB-21 |
| R-15, DS-7 | PB-8, PB-17 |
| R-16 | PB-9 |
| R-18 | PB-13 |
| R-19 | PB-20 |
| DS-1 | PB-11, PB-12, PB-18 |
| DS-2 | Đo bằng KPI-1 đến KPI-3 của video này (góc Việt Nam) |
| DS-4, DS-10 | Không áp cho một video: độ lớn loạt thử, Plan |
| DS-6 | PB-3 |
| DS-9 | Khán giả ở At a glance; lời nói "central Vietnam" |
| C5 a | Không áp cho kịch bản |
| C5 b, C5 c | PB-1, PB-6, PB-15, PB-21 |
| C5 d | PB-7 |
| C5 e | PB-4, PB-7, PB-10, PB-19 |
| C5 f | PB-10, PB-19 |
| A8 | PB-10; đo ở S-4 (KPI-6) |

## 2a. Truy vết mục tiêu
Mỗi mục tiêu (O) và tiêu chí nghiệm thu (AC) của [Clarify](../../../../Project-Management/Initiation-phase/Clarify/Clarify.md): video này góp gì, đo bằng gì, và phần nào chỉ cả loạt thử hay cả kênh mới chứng minh được.

| ID | Video này góp gì | Đo bằng gì, khi nào | Chỉ chứng minh được khi |
| :--- | :--- | :--- | :--- |
| O1 | Không vi phạm chính sách kiếm tiền: nội dung tái sử dụng, làm theo khuôn, bản quyền, khai báo AI (PB-7, PB-11, PB-12, PB-15, PB-18, PB-21) | Kiểm độc lập lần 1 đến 7; nhãn AI từng nền tảng ở bước đăng (Q-017) | Cả kênh: 1.000 người đăng ký và 4.000 giờ xem, hoặc 10 triệu lượt xem Shorts trong 90 ngày (SRC-193) |
| AC1 | Như O1 | Trạng thái Partner Program | Cả kênh |
| O2 | Quy trình viết thành văn bản (D-026) và đo giờ, chi phí thật của video này | Giờ owner từng khâu, credit ElevenLabs, chi phí dựng (Results §1, §2; KPI-7) | Video 01 không có giờ owner và credit: owner chọn không ghi (SRC-203); chi phí dựng 0 đồng đo được. Trung vị cần các video sau |
| AC3 | Như O2 | Như O2 | Như O2 |
| O3 | Mỗi lựa chọn của video có decision record (giọng D-025, dựng D-028, kiểu dựng D-029, bản đồ D-022, ảnh D-020) | Nhật ký quyết định | Video này, cho phần của nó |
| AC4 | Như O3 | Như O3 | Như O3 |
| O4 | Bài học ở SC-8: đọc một bản ghi bảo tàng, hỏi ai viết, viết năm nào (PB-5) | Kịch bản owner duyệt (D-018); KPI-3 sau khi đăng | Video này |
| AC5 | Như O4 | Như O4 | Video này |
| O5 | Đăng ba nền tảng và đọc KPI-1 đến KPI-7 (PB-10, PB-16) | Số liệu sau e.g. 7 ngày (Results §3, EPIC-006E) | Cả loạt thử (Validation-Strategy §5) |
| AC6 | Như O5 | Như O5 | Cả loạt thử |

## 3. Open points
- Q-009: đã trả lời (D-018).
- Câu trích "slightly barbarous mind" của bài 1935: dùng để phê phán cách nhìn cũ; kiểm tra độc lập và owner xem có thấy xúc phạm người Chăm không (PB-8).
- Năm bom phá Đồng Dương: một nguồn thứ cấp ghi 1969 (SRC-152), báo Việt Nam chỉ ghi "chiến tranh" (SRC-151); kịch bản không nêu năm.
