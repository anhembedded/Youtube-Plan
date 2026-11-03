# Vụ Hugjiltu: lời nhắc hình ảnh chi tiết cho thử nghiệm T-B

**Phiên bản:** 0.1 (2026-11-03) · **Dữ kiện và lời đọc:** [Facts-and-Script](Facts-and-Script.md) · **Đề bài:** [CR-22](../../../../Project-Management/Initiation-phase/Discover/Frameworks/CR-22_Visual-Cost-Test.md)

## At a glance
| | |
| :--- | :--- |
| Mục đích | Cho owner một bộ lời nhắc đủ chi tiết để tạo hình 2 phút mà không phải nghĩ bố cục, rồi đo giờ thật |
| Gồm | 7 cảnh; lời nhắc dán vào claude.ai (§3); thông số một cảnh Earth Studio cỡ thành phố (§4); hướng dẫn dựng và bảng mốc theo lời đọc (§5) |
| Chưa làm | Chưa ai chạy lời nhắc; chưa biết claude.ai có làm đúng không (bước đối chiếu bắt buộc) |
| Giới hạn | Không ảnh người thật, không ảnh báo chí, không trích nguyên văn bản án; mọi con số lấy từ [bảng dữ kiện](Facts-and-Script.md) |
| Cách ghi giờ | Phút bạn dán và sửa lời nhắc, đối chiếu, dựng tính vào giờ của bạn; hình claude.ai tạo ra thì ghi riêng "phút máy chờ" (quy ước ở [đề bài §4](../../../../Project-Management/Initiation-phase/Discover/Frameworks/CR-22_Visual-Cost-Test.md)) |
| Tiếp theo | Owner chạy §3, kiểm §3.2, làm cảnh Earth Studio §4, dựng §5 |

## 1. Bảng cảnh

| Cảnh | Đoạn lời (mốc) | Nội dung hình | Nguồn | Tạo bằng |
| :--- | :--- | :--- | :--- | :--- |
| C1 | "On the night of the ninth of April..." đến "...The autopsy would later give the cause: strangulation." | Dòng thời gian 19:45 đến 21:15 | F-61, F-62, F-75 | Slide (§3) |
| C2 | "...in the city of Hohhot, in northern China" (chạy song song với đầu C1) | Cảnh bay xuống Hohhot cỡ thành phố | F-61 (địa điểm), SRC-72 | Earth Studio (§4) |
| C3 | "A young man named Hugjiltu had been in that toilet..." đến "...and reported it." | Thẻ ba bước | F-63 | Slide |
| C4 | "About five weeks later..." đến "...Sixty-two days after that evening." | Dòng thời gian 1996 | F-64 đến F-67, F-75 | Slide |
| C5 | "His parents did not accept the verdict..." đến "...the evidence was not enough." | Dòng thời gian 2014 | F-68, F-69, F-75 | Slide |
| C6 | "It gave three reasons..." đến "...did not match the other evidence." | Ba thẻ chứng cứ | F-70, F-71, F-72 | Slide |
| C7 | "Eighteen years and six months after..." đến hết | Thẻ chữ lớn với câu hỏi cuối | F-75, F-69 | Slide |

C2 thay cho phần "ảnh thành phố" mà không cần tọa độ chính xác. Nếu Earth Studio không dùng được, bỏ C2 và kéo dài C1; ghi việc đó vào bảng kết quả.

## 2. Quy tắc cho mọi cảnh
- Tiếng Anh trên hình (khán giả nói tiếng Anh); tối đa 25 từ mỗi cảnh ngoài dữ liệu.
- Không từ "died", "dead", "body", "murder", "rape", "killed". Dùng "did not survive", "strangulation" (theo nguồn), "sentence carried out".
- Không tên nạn nhân, nhân chứng hay cha mẹ; chỉ tên Hugjiltu như trong lời đọc.
- Không ảnh, không logo, không bản đồ sao chép; hình vẽ từ hình khối, đường và chữ.
- Chân trang mỗi cảnh slide: "Source: Supreme People's Court of China (People's Court Daily), 16 December 2014".
- Mỗi cảnh hiện từng phần theo lời, không hiện hết một lúc.

## 3. Lời nhắc dán vào claude.ai (gói Pro)
Mở cuộc trò chuyện mới, dán khối dưới. Sau đó làm §3.2.

```text
Create a 16:9 (1920x1080) slide deck of 6 slides for a documentary video about a wrongful conviction in Hohhot, Inner Mongolia, China (1996 to 2014). The deck will sit behind a voiceover, so each slide must read in 5 seconds and work on its own. I will place a separate satellite-map shot between slides 1 and 2, so do not draw any map.

HARD RULES
- Use ONLY the facts and numbers below. Do not add, round, estimate or "improve" any fact. If a slide seems to need a fact I did not give, write "TBD" instead.
- No photographs, no stock images, no logos, no maps, no people, no faces, no names of any person except "Hugjiltu". Draw everything with shapes, lines and text.
- Plain, respectful tone. Never write "died", "dead", "body", "murder", "rape" or "killed". Use the exact wording I give. No emojis, no dramatic effects, no blood or weapon symbols.
- Text in English, at most 25 words per slide apart from dates and numbers.
- Footer on every slide, small, bottom left: "Source: Supreme People's Court of China (People's Court Daily), 16 December 2014".

STYLE
- Background #0e1116, main text #ececec, secondary text #8b949e, one accent colour #e5484d used only for the single most important item on a slide. Clean sans-serif (Inter or similar). Big numbers, generous space, no decoration.
- Timelines are horizontal bars with round markers. Each slide is built in click-steps: every item appears one at a time, in the order I list.

SLIDES
1. Title strip: "Hohhot, Inner Mongolia, China · 9 April 1996". Then a horizontal time bar from 19:45 to 21:15, drawn to scale. Marker at 19:45 labelled "19:45 She leaves a restaurant". Marker at 21:15 labelled "21:15 She is found". Between them, the label "90 minutes". Last step: a line of text under the bar: "Cause given by the autopsy: strangulation." (accent on the "21:15" marker only.)
2. Three steps, stacked vertically, numbered 1 to 3, each revealed in turn: "1  Hugjiltu goes into a public toilet earlier that evening." "2  He returns to his workplace and calls a colleague." "3  They go back, find her, and report it at a nearby security post."
3. 1996 timeline, horizontal, NOT to scale but with an equal-width label for each marker. Markers in order: "9 April" (small grey label "the evening"); "17 May · +38 days: Hohhot Intermediate People's Court finds him guilty of homicide and of 'hooliganism'. Sentence: death."; "5 June: Inner Mongolia High Court rejects his appeal and approves the sentence."; "10 June · +62 days: the sentence is carried out." Accent colour only on the "10 June" marker. Add a small note: "Days counted from 9 April 1996."
4. 2014 timeline, horizontal, with a visible axis break between the first marker and the others, and the note "Not to scale". Markers: "10 June 1996: sentence carried out"; then across the break the label "18 years 6 months"; "19 November 2014: the High Court orders a retrial"; "15 December 2014: judgment: NOT GUILTY". Under the last marker, the line: "Reason given: facts unclear, evidence not enough." Accent colour on the "15 December 2014" marker only.
5. Three evidence cards in a row, revealed one by one. Card 1, title "His statement": top line "He said he covered her mouth." second line "The autopsy found strangulation." third line (accent): "These do not match." Card 2, title "The blood": top line "Blood under his thumbnail: type O, the same as hers." second line "A blood type is shared by many people." third line (accent): "It cannot point to one person." Card 3, title "The confession": top line "It was not stable, and he took it back." second line "Her height, hair, clothes and accent as described did not match the other evidence." No third line. Use a simple geometric icon for each card (two unequal bars for card 1, a drop-shaped outline for card 2, a speech-bubble outline for card 3).
6. One large centred question, nothing else except the footer: "What can a confession prove, by itself?"

OUTPUT
- Export every click-step as its own 1920x1080 PNG, named s01_step1.png, s01_step2.png, and so on, so that I can place them on a video timeline as hard cuts.
- Before you build, list any fact in my text that you think is uncertain. After you build, give me a table of every number and date on every slide next to the value I gave you.
```

### 3.1 Vì sao lời nhắc đặt thế này
- Mỗi con số dẫn về một dòng dữ kiện: 90 phút (F-61, F-62), +38 và +62 ngày (F-75), 18 năm 6 tháng (F-75). Phép tính ở F-75.
- "Không trích nguyên văn bản án": mọi dòng là diễn đạt lại, không đặt trong ngoặc kép trừ chữ "hooliganism" là tên tội danh.
- Xuất từng bước thành ảnh riêng để dựng bằng cắt thẳng, không cần hoạt họa trong DaVinci; đó cũng là cách đo công bằng với T-A.

### 3.2 Kiểm sau khi claude.ai trả kết quả (bắt buộc)
1. Mở từng ảnh, so từng số và ngày với bảng đối chiếu claude.ai trả về, rồi với [bảng dữ kiện](Facts-and-Script.md) §3.
2. Mọi câu nào không có trong lời nhắc là chi tiết claude.ai tự thêm: xóa bằng cách nhắn lại "remove it" rồi xuất lại.
3. Không có chữ cấm ở §2. Không có hình giống ảnh người.
4. Ghi số lần phải nhắn lại và số phút bạn bỏ ra, vào cột "Phút bạn tạo hình".

## 4. Cảnh C2 — Hohhot cỡ thành phố trong Earth Studio
- **Điểm nhìn:** tọa độ trung tâm thành phố 40,842° N, 111,749° E (Wikipedia, mã nguồn trang ghi nguồn Gaode; SRC-72). Đây là Assumption dùng ở cỡ thành phố; sai vài trăm mét không ảnh hưởng. Kiểm bằng nhãn "Hohhot" hiện trong Earth Studio.
- **Thông số thiết kế (chưa thử):** bay xuống từ độ cao lớn (nhìn thấy vùng Nội Mông) đến độ cao vài chục km nhìn xuống thành phố, khoảng 8 giây. Không ghim điểm nào; không gắn vị trí nhà vệ sinh hay nhà máy.
- **Tại sao ổn:** cỡ thành phố chịu được sai số tọa độ, nên không dính vấn đề đã chặn CAM-2 và CAM-3 ([Clip-Spec](../../../AMN-1_Extreme-Survival/Videos/baiyin-2021/Clip-Spec.md)).
- **Điều kiện dùng:** giữ logo Google và dòng ghi nguồn mặc định (AST-1, [Chính sách YouTube](../../../../Project-Management/Initiation-phase/Discover/Frameworks/YouTube-Policies-Compliance.md)); đây là video tin tức hay giáo dục, không quảng bá.
- **Kết xuất:** kết xuất trên đám mây như lần trước; ghi thời gian chờ ở cột "Phút máy chờ".

## 5. Dựng trong DaVinci Resolve
Thứ tự trên timeline, tính từ mốc trong lời đọc. Độ dài mỗi cảnh lấy từ tệp âm thanh thật của bạn, không đoán.

| Mốc trong lời đọc (câu bắt đầu) | Đặt gì | Cách chuyển |
| :--- | :--- | :--- |
| "On the night of the ninth of April..." | C2 (Earth Studio) chạy hết đoạn "northern China", rồi cắt sang s01_step1 | Fade ngắn |
| "...left a restaurant at about a quarter to eight" | s01_step2 (mốc 19:45) | Cắt thẳng |
| "At a quarter past nine..." | s01_step3 (mốc 21:15 và "90 minutes") | Cắt thẳng |
| "The autopsy would later give the cause" | s01_step4 (dòng cuối) | Cắt thẳng |
| "A young man named Hugjiltu..." | s02_step1, rồi step2, step3 khi lời đến "called a colleague" và "reported it" | Cắt thẳng |
| "About five weeks later..." | s03_step1 đến step4, mỗi mốc khi lời nhắc đến ngày đó | Cắt thẳng |
| "His parents did not accept..." | s04_step1 đến step4 theo từng ngày | Cắt thẳng |
| "It gave three reasons." | s05_step1, step2, step3 khi lời đến "First", "Second", "Third" | Cắt thẳng |
| "Eighteen years and six months..." | s06 (câu hỏi cuối) giữ đến hết | Fade ra |

Quy tắc dựng: zoom chậm 100% đến 106% trong mỗi bước nếu bước dài hơn 8 giây (tham số thiết kế, chưa thử); không nhạc; âm thanh chỉ có giọng. Ghi vào bảng kết quả hình đứng yên lâu nhất (giây).

## 6. Sau khi dựng
Điền hàng T-B trong bảng ở [đề bài §5](../../../../Project-Management/Initiation-phase/Discover/Frameworks/CR-22_Visual-Cost-Test.md), kèm độ dài tệp âm thanh, số cảnh khác loại (ở đây có: dòng thời gian, thẻ bước, thẻ chứng cứ, thẻ chữ, bản đồ vệ tinh) và hình đứng yên lâu nhất. Chưa có số nào ở đây; không điền số ước tính.
