# S-2 — Video thử 01: kịch bản đầy đủ cho dựng và giọng AI (AMN-8)

| Field | Value |
| :--- | :--- |
| Version | 1.1 (2026-11-06): sửa theo kiểm độc lập lần 7: nền câu trích SC-7 là thân dưới và bệ làm mờ, không phải mặt tượng · 1.0 (2026-11-06): phụ đề 48 px, đáy ở y 1460; điểm tập trung khung cận ở y 860; chữ và chín chấm của SC-9 dưới mặt tượng (D-029) · 0.9 (2026-11-06): sửa theo kiểm độc lập lần 6: dòng ghi nguồn ảnh 1918 thành "Source: H. Parmentier, 1918" (D-027); khung cận mặt nới để mắt, mũi, miệng nằm trong vùng an toàn; chín chấm ở SC-9 lên trên đầu tượng · 0.8 (2026-11-06): mẫu dựng cả 9 cảnh (VA-15 đến VA-23); kiểu chữ, màu, hiệu ứng ở Editor-Brief §4a; dòng ghi nguồn ảnh 1918 lên góc trên bên phải (góc dưới bị giao diện ứng dụng che); mũi tên ở SC-6 vẽ bằng hình vì font không có ký tự "→" · 0.7 (2026-11-05): mỗi tài nguyên có ID VA-n trong sổ tài nguyên §7; bảng lời và hình gọi tài nguyên bằng ID · 0.6 (2026-11-05): bản đồ làm sẵn từ dữ liệu miền công cộng Natural Earth, có đoạn chuyển động cho SC-5, SC-6, SC-7 (D-022) · 0.5 (2026-11-04): bảng lời và hình chia theo câu, thêm ảnh di tích Đồng Dương năm 1918 ở SC-5 (D-020) · 0.4 (2026-11-04): chuyển sang mẫu kịch bản (`.agents/templates/video-script.md`): bảng lời và hình gộp, chỉ đạo giọng, đầu vào cho công cụ giọng AI, chữ trên màn hình, âm thanh, sổ quyền tài nguyên, xuất và đăng; lời đọc không đổi · 0.3: sửa theo kiểm độc lập lần 2 · 0.2: theo lần 1 · 0.1: bản đầu |
| Status | **Owner duyệt** bản 4 và font ([D-018](../../../../Decisions/D-018_pilot01-script-font-and-q009.md), 2026-11-04) |
| Tests | A10, R-14 (không phải đọc lại tài liệu); câu mở cho KPI-1 |
| Brief | [Pilot-Brief](Pilot-Brief.md) · Task [EPIC-006B](../../../../../Tasks/epics/EPIC-006_derisk-museum-object-stories/completed/EPIC-006B_s2-pilot-script.md) |
| Next step | Owner tạo file giọng theo §4 (giọng D-025); rồi dựng theo [Editor-Brief](Editor-Brief.md) và ghi giờ vào [Results](Results.md) (S-3, EPIC-006D) |

**Hiện vật của video này** (đối chiếu trước khi dựng):

<img src="images/1935.147_web.jpg" alt="Enthroned planetary deity, Cleveland Museum of Art 1935.147" width="280">

*Enthroned planetary deity*, Champa, Đồng Dương, 850–875; sa thạch, 86,5 cm. The Cleveland Museum of Art, số hiệu **1935.147** (mã API 114975), [trang hiện vật](https://clevelandart.org/art/1935.147). Ảnh CC0 (SRC-149), tải 2026-11-04. Nhận diện: ngồi trên ngai, một gối dựng (bên trái ảnh), tay trái của tượng cầm dao ngắn (bên phải ảnh), bông tai tròn lớn, tấm phù điêu mặt kirtimukha ở giữa bệ. Ảnh để dựng, đã tải sẵn: [images/VA-01_statue-1935.147-print.jpg](images/VA-01_statue-1935.147-print.jpg) (2125×3400, 3,6 MB, đủ phóng 1,5 đến 2 lần trên khung 1080×1920). Bản [full TIFF](https://openaccess-cdn.clevelandart.org/1935.147/1935.147_full.tif) nặng khoảng 47 MB nên không lưu trong repo; tải khi cần phóng sâu hơn.

**Ảnh di tích Đồng Dương** (sách Parmentier 1918, miền công cộng; owner duyệt, D-020): Fig. 167 tháp chính Đồng Dương I, Fig. 2 tường bao (hai ảnh dùng ở SC-5); Fig. 6 tháp nhỏ Đồng Dương III, Fig. 139 mặt "đầu lá" trên tháp (dự phòng).

<img src="images/parmentier-1918-sheet.jpg" alt="Ảnh chụp di tích Đồng Dương trong sách Parmentier 1918" width="640">

## At a glance
| | |
| :--- | :--- |
| Logline | Năm 1935, một bảo tàng Mỹ gọi bức tượng Chăm này là thần Shiva và chê người tạc nó; nay chính bảo tàng đó đọc nó khác hẳn. Điều bảo tàng viết là một cách đọc, có người viết và năm viết |
| Dạng chuyện | "Hai cách đọc một hiện vật" (PB-9); video sau đổi dạng, e.g. "vật này dùng để làm gì" (R-16) |
| Nguồn | SRC-149 (bản ghi và mô tả), SRC-150 (bài 1935), SRC-151 (TTXVN); công cụ: SRC-153 (giọng), SRC-154 (font) |
| Độ dài | 273 từ, ước tính 100–117 giây ở 140 đến 160 từ mỗi phút (Assumption); đo bằng file giọng ở S-3, rồi chỉnh cột giây |
| Brief | [Brief §1](Pilot-Brief.md) |

## 1. Bảng dữ kiện (tiếng Anh)
Viết bằng tiếng Anh để khớp với kịch bản; trích dẫn giữ nguyên văn của nguồn.

| ID | Fact | Source |
| :--- | :--- | :--- |
| F-1 | Sandstone statue, 86.5 cm tall, from the Đồng Dương Buddhist monastery, central Vietnam (Champa), dated 850–875 | SRC-149; height SRC-150 |
| F-2 | The museum in Cleveland (Ohio) bought the statue in 1935 from the dealer Paul Mallon (Paris); the museum's record names no owner before Mallon | SRC-149, SRC-150 |
| F-3 | Howard Hollis's article in the museum's bulletin (October 1935) calls the statue the god Siva, "holding the conventional knife"; the throne is decorated on three sides with "the head of a fantastic monster" | SRC-150 |
| F-4 | A footnote of the 1935 article mentions "the rigid restrictions placed by the French Government on exportation". Not used in the script: next to the provenance line it would imply smuggling without evidence (PB-8) | SRC-150 |
| F-5 | The 1935 article says the statue's features "fulfill the requirements of an uncultivated and slightly barbarous mind", and that it represents the god of "a vigorous but immature people", meaning the Cham | SRC-150 |
| F-6 | Today the museum describes the statue as a personification of one of the nine planets that protected a Buddhist temple; it does not say which planet | SRC-149 (description appendix) |
| F-7 | The short dagger in his left hand, the moustache and the furrowed brow refer to his role as a fierce protector | SRC-149 (description appendix) |
| F-8 | The planetary deity protects the site and its worshippers from misfortune | SRC-149 (description appendix) |
| F-9 | The face on the relief panel in front of the pedestal is a "face of glory" (kirtimukha); it spits jewels and plant motifs that stand for abundance for worshippers. Treating the 1935 "monster head" on the throne as the same carving is the channel's inference | SRC-149 (description appendix) |
| F-10 | According to the inscription, in 875, under King Indravarman II, a Buddhist monastery and a temple to the Bodhisattva protector of the dynasty were built at Đồng Dương | SRC-151; the year 875 also in SRC-149 |
| F-12 | The Đồng Dương site was excavated in 1901 (L. Finot, French) and 1902 (H. Parmentier) | SRC-151 |
| F-13 | After more than a thousand years of nature and war, most of the architecture is destroyed; what remains is mainly foundations, part of a tower wall, and artefacts and sculptures | SRC-151 |
| F-14 | The site is now in Đà Nẵng city and has been a Special National Monument since 2016 | SRC-151 |
| F-15 | The ancestral hall of the Trà clan, a Cham family in the core zone of the monastery, keeps the Đồng Dương stele, the monastery's "founding inscription" | SRC-151: teaser of a related article at the end of the page, no date of its own |
| F-16 | Photographs of the Đồng Dương site in Henri Parmentier's survey (published 1918): the central tower of group I, west face (Fig. 167); the enclosure walls (Fig. 2); a small tower of group III (Fig. 6) | SRC-172 |

Không dùng: F-11 của bản 1 (bỏ); năm bom phá Đồng Dương (SRC-152 là nguồn thứ cấp, ghi 1969, chưa có nguồn thứ hai); câu của bài 1935 rằng Indrapura bị phá năm 982 (nghiên cứu sau đó khác, SRC-152).

## 2. Kịch bản: lời và hình
Mỗi đoạn có ID SC-n (góp ý ghi "SC-7"; ở tài liệu khác ghi "AMN-8 S-2 SC-7"). Lời đọc tiếng Anh; câu không có F là lời bình của kênh. Cột hình chia theo câu (a, b, c) để người dựng khớp hình với lời; giây là ước tính, chỉnh theo file giọng.

**Tài nguyên** được gọi bằng ID VA-n; file, nguồn và giấy phép của từng ID ở [§7 Sổ tài nguyên](#7-sổ-tài-nguyên-và-quyền). Mọi đoạn dùng font VA-12 cho chữ và giọng VA-13. Không ảnh AI, không ảnh trang bản tin 1935 (PB-7, PB-12).

| SC | Giây | Lời đọc | Hình, chữ trên màn hình | F |
| :--- | :--- | :--- | :--- | :--- |
| SC-1 Câu mở | 0–10 | Who is he? In 1935, a museum in Ohio bought him. Writing in its bulletin that year, Howard Hollis called him the god Shiva. | Mẫu dựng: VA-18. a) VA-01 toàn thân, chữ "WHO IS HE?"; phóng chậm vào mặt. b) Chữ "1935: SHIVA" | F-2, F-3 |
| SC-2 Hai cách đọc | 10–15 | Today, the same museum's record says he is someone else. Same stone. Two readings. | Mẫu dựng: VA-15. Màn chia đôi cùng ảnh VA-01: trái "1935", phải "TODAY"; cắt nhanh | F-6 |
| SC-3 Con dao | 15–30 | 1935 saw a god holding the usual knife. Today's record reads that short dagger, the moustache and the furrowed brow as signs of a fierce protector: one of nine planets guarding a Buddhist temple from misfortune. | Mẫu dựng: VA-16. a) VA-01 cận con dao (tay trái của tượng, bên phải ảnh), chữ "1935: A GOD'S KNIFE" / "TODAY: A PROTECTOR'S DAGGER". b) Lia lên ria và lông mày. c) Toàn thân, chữ "ONE OF NINE PLANETS" | F-3, F-7, F-6, F-8 |
| SC-4 Mặt ở bệ | 30–44 | On his throne, 1935 saw "the head of a fantastic monster." Today's record calls the face in front of his pedestal a face of glory, spitting out jewels: plenty, for everyone who came to pray. | Mẫu dựng: VA-17. VA-01 cận tấm phù điêu ở giữa bệ; chữ "1935: A FANTASTIC MONSTER", rồi "TODAY: FACE OF GLORY"; phóng chậm vào miệng | F-3, F-9 |
| SC-5 Đồng Dương | 44–64 | That temple was Đồng Dương, in central Vietnam, founded in 875 under a king of Champa, Indravarman the Second. Archaeologists excavated the site in 1901 and 1902. After more than a thousand years of weather and war, what's left is mostly foundations, part of one tower wall, and its sculptures. | Mẫu dựng: VA-19. a) Câu 1: VA-02 (Fig. 167, tháp chính Đồng Dương I), lia chậm từ chân lên đỉnh; chữ "ĐỒNG DƯƠNG · 875". b) Câu 2: VA-03 (Fig. 2, tường bao), chữ "EXCAVATED 1901–1902". Trên cả hai ảnh, góc trên bên phải: "Source: H. Parmentier, 1918". c) Câu 3: VA-06 (dự phòng: ảnh tĩnh VA-09): bờ biển miền Trung, không đường biên quốc gia, chấm Đà Nẵng và Đồng Dương hiện dần, phóng chậm; chữ "TODAY: FOUNDATIONS, ONE WALL". Không đặt ảnh 1918 dưới câu 3: ảnh chụp lúc tháp còn đứng, sẽ trái với lời | F-1, F-10, F-12, F-13, F-16 |
| SC-6 Nguồn gốc | 64–70 | The museum's record names no owner before a Paris dealer, Paul Mallon, who sold him in 1935. | Mẫu dựng: VA-20. VA-08 (dự phòng: ảnh tĩnh VA-10, VA-11): đường kẻ Paris → Cleveland chạy trên nền tối, chữ "1935: PAUL MALLON, PARIS → CLEVELAND"; không vẽ đoạn từ Việt Nam | F-2 |
| SC-7 Câu trích 1935 | 70–88 | Hollis wrote that his features fit "an uncultivated and slightly barbarous mind." He meant the Cham people who carved him. That tells us about 1935, not about the Cham. Today, a Cham clan's ancestral hall in Đồng Dương keeps the temple's founding inscription. | Mẫu dựng: VA-21. a) VA-01 phần thân dưới và bệ làm mờ phía sau (không dùng mặt tượng); câu trích VA-14 hiện bằng chữ kèm "HOWARD HOLLIS, 1935". b) Câu trích gạch dần. c) VA-07: cùng khung bản đồ ở cuối SC-5, chấm Đồng Dương nhấp nháy, chữ "A CHAM CLAN TODAY" | F-5, F-15 |
| SC-8 Bài học | 88–104 | So here's the lesson. What a museum writes about an object is not the object. It's someone's reading of it, written in a certain year, with that year's blind spots. When you read one, ask: who wrote it, and when? | Mẫu dựng: VA-22. Tấm nhãn hiện khi giọng tới "What a museum writes"; các vạch xám lần lượt hiện như dòng chữ của nhãn bảo tàng tới "blind spots", mờ đi ngay trước "who wrote it"; rồi chữ "WHO WROTE IT?" và "WHEN?" hiện từng dòng | — |
| SC-9 Kết | 104–109 | And which of the nine planets is he? Even the museum's record doesn't say. | Mẫu dựng: VA-23. VA-01 mặt tượng, lùi chậm ra toàn thân; chín chấm nhỏ thành một hàng dưới mặt tượng, ngang thân dưới (không đặt trên mặt), một chấm có dấu "?"; chữ "WHICH PLANET?" | F-6 |

Giới hạn về hình: video dựa trên một ảnh hiện vật, hai ảnh di tích năm 1918, chữ và bản đồ. Ba nguồn hình và chuyển động giảm nguy cơ bị coi là "trình chiếu ảnh" (SRC-5), nhưng không loại hẳn (A10, R-14).

## 3. Chỉ đạo giọng đọc và cách phát âm
- **Giọng:** trầm, chậm, kể chuyện bảo tàng; không kịch hóa. Tốc độ 1.0 (mặc định; công cụ cho 0,7 đến 1,2, giá trị cực có thể làm giảm chất lượng, SRC-153).
- **Ngừng và nhấn:** model Eleven v4 không nhận thẻ `<break>`; ngừng bằng thẻ âm thanh, dấu ba chấm và cách ngắt câu (SRC-153). Dùng `[short pause]` ở các chỗ đánh dấu trong §4. Nhấn: "Shiva" (SC-1), "Two readings" (SC-2), "who wrote it, and when" (SC-8).
- **Thẻ được dùng:** `[short pause]`, `[thoughtfully]`, `[somber]`, `[quietly]`, đều nằm trong các thẻ owner đã dùng và chấp nhận ở video trước (D-006, quan sát thứ hai); không dùng thẻ trong danh sách cấm của `.github/scripts/strip_voice_tags.py`.
- **Bảng thẻ của công cụ** (ảnh chụp của owner, 2026-11-04, SRC-171), chia theo giọng của ngách này (điềm tĩnh, tôn trọng, PB-8):

| Nhóm | Dùng được | Không dùng, vì sao |
| :--- | :--- | :--- |
| Delivery | `[pause]`, `[softly]`, `[slowly]` | `[whispering]` (gợi bí ẩn, trái PB-8); `[singing]`; `[voice breaking]` (thao túng cảm xúc) |
| Cảm xúc | — | `[angry]`, `[menacing]`, `[excited]`, `[playful]`, `[bored]`, `[tired]`, `[weak]`: sai giọng của ngách |
| Âm phát ra (vocalizations) | — | `[laughing]`, `[chuckling]`, `[scoffing]`, `[sighing]`, `[gasping]` và các thẻ khác: owner đã cấm thẻ thở dài và hít sâu ở video trước; cười hay chế giễu đặt cạnh câu trích về người Chăm (SC-7) dễ bị hiểu là chế nhạo |
| Giọng nhân vật | — | `[witch voice]`, `[drunken voice]`, `[sleepy drowsy voice]`: không hợp |
| Hiệu ứng âm thanh | — | Mọi thẻ (`[bell ringing]`, `[rain falling]`, `[heartbeat]`…): video 01 không có hiệu ứng (§6); thêm hiệu ứng là thêm một biến |

- **Danh sách cho phép** (máy kiểm, §4): `short pause, thoughtfully, somber, quietly, pause, softly, slowly`. Thẻ ngoài danh sách thì lệnh kiểm báo lỗi; muốn thêm thẻ thì thêm vào danh sách này trước.
- **Phát âm** (Eleven v4 hiểu IPA đặt giữa hai dấu `/`, SRC-153):

| Từ | IPA trong §4 | Gợi ý đọc | Nếu đọc sai |
| :--- | :--- | :--- | :--- |
| Đồng Dương | `/doʊŋ zɨəŋ/` | "dong zư-ơng" (gần giọng Bắc) | Viết "Dong Zuong" thay cho IPA |
| Champa | `/ˈtʃæmpə/` | "chăm-pờ" | Viết "Champ-uh" |
| Indravarman | `/ˌɪndrəˈvɑːrmən/` | "in-đra-va-mần" | Viết "Indra-varman" |
| Cham | `/tʃæm/` | "chăm" | Viết "Chamm" |

Owner nghe từng tên sau khi tạo; tên nào sai thì chỉ tạo lại câu đó (D-006, TR-11).

## 3a. Thử giọng trước khi tạo cả bài
**Kết quả: owner chọn Nichalia Schwartz, model Eleven v4 ([D-025](../../../../Decisions/D-025_amn8-pilot-voice-nichalia-schwartz.md), 2026-11-05).** Phần dưới giữ lại làm hồ sơ của lần thử.

Giọng Adam được chọn cho ngách cũ (D-006, video tài liệu thảm họa). Ảnh chụp thư viện giọng của owner (2026-11-04, SRC-170) cho thấy Adam không nằm trong nhóm "Best Voices for v4" mà công cụ gợi ý cho model đang dùng. Video này cần giọng kể bảo tàng: điềm tĩnh, ấm, rõ trên loa điện thoại. Nên thử bốn giọng trên cùng một đoạn ngắn rồi mới tạo cả bài.

| Giọng (tên trong thư viện) | Vì sao thử |
| :--- | :--- |
| Adam - Distinct, Deep and Engaging | Mốc so sánh: giọng đã dùng và đo credit (D-006) |
| Frederick Surrey - Smooth and Velvety | Giọng Anh (British), hợp không khí bảo tàng |
| Wyman - The Storyteller | Giọng kể chuyện |
| Sarah - Approachable and Informative | Giọng nữ, giải thích rõ; để so một giọng khác hẳn |
| Nichalia Schwartz - Bright and Friendly | Owner đề xuất (2026-11-04). Giọng nữ sáng, thân thiện: có thể hợp câu mở (KPI-1); cần nghe kỹ SC-5 và SC-7, nơi giọng phải trầm và tôn trọng (PB-8) |

- **Đoạn thử:** SC-1 và SC-5 trong khối §4 (khoảng 450 ký tự mỗi giọng, tổng khoảng 2.250 credit cho năm giọng). SC-5 có ba tên riêng viết bằng IPA.
- **Chấm, mỗi giọng một dòng ở [Results](Results.md):** đọc đúng "Đồng Dương", "Champa", "Indravarman" (PB-17); giọng tôn trọng, không kịch hóa (PB-8); nghe rõ trên loa điện thoại; tốc độ gần 150 từ mỗi phút; thẻ `[somber]` có tác dụng không.
- **Chọn:** giọng đạt cả bốn điểm và owner nghe thích nhất. Đây là lựa chọn trong công cụ đã duyệt (D-006), trợ lý ghi một decision record theo câu trả lời của owner. Giữ một giọng cho cả loạt thử để giọng không thành biến (Validation-Strategy §3).
- **Kiểm ở thư viện:** chỉ dùng giọng có sẵn trong thư viện, không dùng giọng nhái người nổi tiếng (TikTok chỉ miễn khai báo cho giọng TTS chung, SRC-120). Con số "2y" cạnh mỗi giọng có thể là thời hạn báo trước khi giọng bị gỡ khỏi thư viện; chưa kiểm, owner rê chuột lên biểu tượng để xem.

## 4. Đầu vào cho công cụ giọng AI
- **Công cụ:** ElevenLabs gói Starter, model Eleven v4, giọng **Nichalia Schwartz** ([D-025](../../../../Decisions/D-025_amn8-pilot-voice-nichalia-schwartz.md)), thay mặc định Adam của [D-006](../../../../Decisions/D-006_use-elevenlabs-starter-for-pilot.md); 1 ký tự trừ 1 credit, kể cả thẻ (đo ở D-006).
- **Văn bản để dán** (khoảng 1.690 ký tự, kể cả thẻ và IPA; vừa giới hạn 10.000 ký tự một lần tạo, D-006). Mỗi đoạn một SC; chữ trùng §2, chỉ thêm thẻ và thay tên riêng bằng IPA (§3):

```text
Who is he? [short pause] In 1935, a museum in Ohio bought him. Writing in its bulletin that year, Howard Hollis called him the god Shiva.

[thoughtfully] Today, the same museum's record says he is someone else. Same stone. [short pause] Two readings.

1935 saw a god holding the usual knife. Today's record reads that short dagger, the moustache and the furrowed brow as signs of a fierce protector: one of nine planets guarding a Buddhist temple from misfortune.

On his throne, 1935 saw "the head of a fantastic monster." Today's record calls the face in front of his pedestal a face of glory, spitting out jewels: plenty, for everyone who came to pray.

That temple was /doʊŋ zɨəŋ/, in central Vietnam, founded in 875 under a king of /ˈtʃæmpə/, /ˌɪndrəˈvɑːrmən/ the Second. Archaeologists excavated the site in 1901 and 1902. [somber] After more than a thousand years of weather and war, what's left is mostly foundations, part of one tower wall, and its sculptures.

The museum's record names no owner before a Paris dealer, Paul Mallon, who sold him in 1935.

[quietly] Hollis wrote that his features fit "an uncultivated and slightly barbarous mind." He meant the /tʃæm/ people who carved him. [short pause] That tells us about 1935, not about the /tʃæm/. Today, a /tʃæm/ clan's ancestral hall in /doʊŋ zɨəŋ/ keeps the temple's founding inscription.

So here's the lesson. What a museum writes about an object is not the object. It's someone's reading of it, written in a certain year, with that year's blind spots. When you read one, ask: [short pause] who wrote it, and when?

[thoughtfully] And which of the nine planets is he? [short pause] Even the museum's record doesn't say.
```

- **Kiểm trước khi tạo:** `python3 .github/scripts/strip_voice_tags.py S2_facts-and-script.md --markdown --check --allow="short pause,thoughtfully,somber,quietly,pause,softly,slowly"`; mã 0 là không có thẻ cấm và không có thẻ ngoài danh sách cho phép (§3). Bản ngày 2026-11-04: mã 0.
- **Ghi lại sau khi tạo:** số dư credit trước và sau, số lần tạo lại, thời lượng file (PB-4, PB-13, PB-14), ở `Results.md` của video.

## 5. Chữ trên màn hình và phụ đề
- **Font:** Be Vietnam Pro, giấy phép SIL Open Font License 1.1, có bộ ký tự tiếng Việt (subset "vietnamese" trong METADATA của Google Fonts, SRC-154); owner kiểm chữ "ĐỒNG DƯƠNG" hiện đúng dấu khi dựng. Owner đã duyệt (C7, D-018).
- **Chữ:** kiểu chữ, cỡ, màu, vị trí và hiệu ứng của chữ tiêu đề, phụ đề, dòng ghi nguồn, câu trích và tấm nhãn ở một chỗ: [Editor-Brief §4a](Editor-Brief.md#4a-kiểu-chữ-màu-và-hiệu-ứng) (tiêu đề Bold 90 px tâm ở y 400; phụ đề Regular 48 px, đáy ở y 1460; điểm tập trung của khung cận ở y 860, D-029). `TODO → De-risk phase`: chỉnh cỡ chữ khi owner xem trước trên điện thoại.
- **Khung cận và chữ theo đoạn** (vị trí tính trên ảnh print của hiện vật):

| SC | Khung cận | Chữ |
| :--- | :--- | :--- |
| SC-1 | Toàn thân, rồi mặt (trên cùng, giữa ảnh) | "WHO IS HE?" → "1935: SHIVA" |
| SC-2 | Toàn thân, màn chia đôi | "1935" / "TODAY" |
| SC-3 | Con dao: tay trái của tượng, bên phải ảnh, ngang bụng; rồi ria và lông mày | "1935: A GOD'S KNIFE" / "TODAY: A PROTECTOR'S DAGGER"; rồi "ONE OF NINE PLANETS" |
| SC-4 | Tấm phù điêu ở giữa bệ (dưới cùng, giữa ảnh) | "1935: A FANTASTIC MONSTER" / "TODAY: FACE OF GLORY" |
| SC-5 | Fig. 167, Fig. 2, rồi bản đồ | "ĐỒNG DƯƠNG · 875" → "EXCAVATED 1901–1902" (góc trên bên phải: "Source: H. Parmentier, 1918") → "TODAY: FOUNDATIONS, ONE WALL" |
| SC-6 | Đường Paris → Cleveland | "1935: PAUL MALLON, PARIS → CLEVELAND" |
| SC-7 | Câu trích, rồi bản đồ | "AN UNCULTIVATED AND SLIGHTLY BARBAROUS MIND" (HOWARD HOLLIS, 1935) → "A CHAM CLAN TODAY" |
| SC-8 | Khung nhãn trống | "WHO WROTE IT?" → "WHEN?" |
| SC-9 | Mặt tượng, lùi ra; chín chấm và chữ dưới mặt tượng | "WHICH PLANET?" |
- **Phụ đề:** cứng, tiếng Anh, suốt video, tối đa hai dòng.
- **Vùng an toàn:** e.g. trên khung 1080×1920 giữ chữ và mặt tượng ngoài 240 px trên, 660 px dưới, 120 px mỗi bên. Con số này từ hướng dẫn của bên thứ ba, không phải trang chính thức của TikTok, và các nguồn khác nhau; owner kiểm bằng xem trước trong ứng dụng từng nền tảng trước khi đăng (`TODO → De-risk phase`, S-3).

## 6. Âm thanh
- **Video 01 không có nhạc và hiệu ứng:** chỉ giọng đọc, để không thêm tư liệu bên thứ ba và để KPI đọc trên một biến. Nhạc là biến của video sau, nếu dùng thì lấy từ YouTube Audio Library (SRC-68).
- **Âm lượng:** chuẩn hóa giọng đọc, e.g. khoảng −14 LUFS; mức này là thông lệ, chưa có nguồn chính thức (`TODO → De-risk phase`: kiểm âm lượng sau khi đăng thử).

## 7. Sổ tài nguyên và quyền
Mỗi tài nguyên có một ID VA-n cố định; không đánh số lại, tài nguyên bỏ đi giữ ID và ghi "bỏ". Bảng lời và hình (§2) và gói giao việc ([Editor-Brief](Editor-Brief.md) §2) gọi tài nguyên bằng ID này. Tên file bắt đầu bằng ID (`VA-01_…`), để người dựng nhìn tên file là biết mã. Đường dẫn tính từ thư mục video. Ảnh bản web `images/1935.147_web.jpg` và ảnh ghép `images/parmentier-1918-sheet.jpg` chỉ để nhận diện trong tài liệu, không phải tài nguyên của video.

| ID | Tài nguyên, file | Nguồn | Giấy phép | Kiểm |
| :--- | :--- | :--- | :--- | :--- |
| VA-01 | Ảnh tượng 1935.147, bản print 2125×3400: `images/VA-01_statue-1935.147-print.jpg` | Cleveland Open Access | CC0 trong bản ghi (SRC-149); không dùng nhãn hiệu bảo tàng (SRC-127); owner cho phép ảnh CC0 (D-014) | 2026-11-04 |
| VA-02 | Ảnh di tích Fig. 167, tháp chính Đồng Dương I: `images/VA-02_parmentier-1918-fig167-dong-duong-I-central-tower.jpg` | Parmentier 1918 (SRC-172), bản scan trên archive.org | Miền công cộng (xem dưới bảng); ghi "Source: H. Parmentier, 1918". Owner duyệt (C7, D-020) | 2026-11-04 |
| VA-03 | Ảnh di tích Fig. 2, tường bao (ảnh ngang): `images/VA-03_parmentier-1918-fig2-dong-duong-enclosure-walls.jpg` | Như VA-02 | Như VA-02 | 2026-11-04 |
| VA-04 | Dự phòng: Fig. 6, Đồng Dương III: `images/VA-04_parmentier-1918-fig6-dong-duong-III.jpg` | Như VA-02 | Như VA-02 | 2026-11-04 |
| VA-05 | Dự phòng: Fig. 139, đầu tượng trang trí lá: `images/VA-05_parmentier-1918-fig139-dong-duong-I-foliage-head.jpg` | Như VA-02 | Như VA-02 | 2026-11-04 |
| VA-06 | Đoạn bản đồ bờ biển miền Trung cho SC-5 câu 3, 10 giây: `clips/VA-06_map-coast.mp4` | Natural Earth 1:10m (SRC-179); tọa độ Đồng Dương từ OpenStreetMap (SRC-180); trợ lý làm | Miền công cộng, không cần ghi nguồn (SRC-179); một tọa độ là dữ kiện. Owner duyệt (C7, D-022). Kinh độ khoảng 106,9 đến 109,6 độ Đông: không đường biên quốc gia, không tới Hoàng Sa và Trường Sa, không ghi tên biển | 2026-11-05 |
| VA-07 | Đoạn bản đồ cho SC-7 câu 3, 7 giây (khung giống cuối VA-06): `clips/VA-07_map-dong-duong.mp4` | Như VA-06 | Như VA-06 | 2026-11-05 |
| VA-08 | Đoạn đường Paris → Cleveland cho SC-6, 8 giây: `clips/VA-08_paris-cleveland.mp4` | Kênh tự làm, không dùng dữ liệu bản đồ | Của kênh | 2026-11-05 |
| VA-09 | Ảnh tĩnh của VA-06: `images/VA-09_map-coast-still.jpg` | Như VA-06 | Như VA-06 | 2026-11-05 |
| VA-10 | Ảnh tĩnh của VA-08: `images/VA-10_paris-cleveland-still.jpg` | Như VA-08 | Của kênh | 2026-11-05 |
| VA-11 | Ảnh tĩnh của VA-08, chưa có đường kẻ: `images/VA-11_paris-cleveland-noline-still.jpg` | Như VA-08 | Của kênh | 2026-11-05 |
| VA-12 | Font Be Vietnam Pro (Bold, Regular) | Google Fonts | SIL OFL 1.1 (SRC-154); owner duyệt (D-018) | 2026-11-04 |
| VA-13 | File giọng đọc toàn bài, 111,2 giây, MP3 44,1 kHz mono: `clips/VA-13_voice.mp3` | ElevenLabs Starter, giọng Nichalia Schwartz, Eleven v4 (D-025); owner tạo 2026-11-06 | Điều khoản gói (SRC-27, D-006) | 2026-11-06 |
| VA-14 | Câu trích 1935 "an uncultivated and slightly barbarous mind" (chữ trên màn hình) | Bài của Howard Hollis (SRC-150) | Trích ngắn để bình luận; không dùng ảnh trang bản tin | 2026-11-04 |
| VA-15 | Mẫu dựng SC-2, 5 giây, có chữ tiêu đề và phụ đề mẫu, chưa có tiếng: `clips/VA-15_sample-sc2.mp4` | Trợ lý dựng từ VA-01 và VA-12 | Như VA-01, VA-12 | 2026-11-06 |
| VA-16 | Mẫu dựng SC-3, 15 giây: `clips/VA-16_sample-sc3.mp4` | Như VA-15 | Như VA-01, VA-12 | 2026-11-06 |
| VA-17 | Mẫu dựng SC-4, 14 giây: `clips/VA-17_sample-sc4.mp4` | Như VA-15 | Như VA-01, VA-12 | 2026-11-06 |
| VA-18 | Mẫu dựng SC-1, 10 giây: `clips/VA-18_sample-sc1.mp4` | Như VA-15 | Như VA-01, VA-12 | 2026-11-06 |
| VA-19 | Mẫu dựng SC-5, 20 giây: `clips/VA-19_sample-sc5.mp4` | Trợ lý dựng từ VA-02, VA-03, VA-06, VA-12 | Như các tài nguyên gốc; có dòng ghi nguồn Parmentier | 2026-11-06 |
| VA-20 | Mẫu dựng SC-6, 6 giây: `clips/VA-20_sample-sc6.mp4` | Trợ lý dựng từ VA-08, VA-12 | Của kênh | 2026-11-06 |
| VA-21 | Mẫu dựng SC-7, 18 giây: `clips/VA-21_sample-sc7.mp4` | Trợ lý dựng từ VA-01, VA-07, VA-12, VA-14 | Như các tài nguyên gốc | 2026-11-06 |
| VA-22 | Mẫu dựng SC-8, 16 giây: `clips/VA-22_sample-sc8.mp4` | Như VA-15 | Như VA-01, VA-12 | 2026-11-06 |
| VA-23 | Mẫu dựng SC-9, 5 giây: `clips/VA-23_sample-sc9.mp4` | Như VA-15 | Như VA-01, VA-12 | 2026-11-06 |
| VA-24 | Phụ đề tiếng Anh (SRT, 50 dòng phụ đề, 24 câu) của VA-13: `clips/VA-24_subtitles.srt` | Trợ lý làm từ VA-13: chữ là lời đọc §2, thời điểm từ khoảng lặng của file giọng (D-028) | Của kênh | 2026-11-06 |
| VA-25 | Ảnh bìa YouTube Shorts 2160×3840 (9:16): tượng toàn thân, chữ "WHO IS HE?": `images/VA-25_thumbnail-who-is-he.jpg` | Trợ lý dựng từ VA-01 (bản TIFF) và VA-12 | Như VA-01, VA-12 | 2026-11-06 |

Giấy phép ảnh Parmentier (VA-02 đến VA-05): sách *Inventaire descriptif des monuments čams de l'Annam*, tome II, Paris, 1918 (SRC-172), bản scan của Thư viện Đại học Michigan trên archive.org. Ở Mỹ, tác phẩm xuất bản ngoài nước Mỹ trước 1931 hết hạn bảo hộ (SRC-173). Ở Việt Nam, tác phẩm nhiếp ảnh được bảo hộ có thời hạn tính từ lần công bố đầu (50 năm trong luật 2005, sửa đổi năm 2009; SRC-174), nên ảnh in năm 1918 đã hết hạn. Quyền nhân thân (ghi tên tác giả, không xuyên tạc) là vô thời hạn (SRC-174): luôn ghi nguồn và không chỉnh sửa làm sai hình. Sách không ghi người chụp Fig. 2 và Fig. 167 (một ảnh khác trong sách ghi "Cliché de Ch. Carpeaux", SRC-172), nên dòng trên hình ghi nguồn là cuốn sách: "Source: H. Parmentier, 1918" ([D-027](../../../../Decisions/D-027_parmentier-photo-credit-wording.md)), không ghi "Photo:".

Mẫu dựng (VA-15 đến VA-23, cả 9 cảnh) cho thấy khung cận, chuyển động, chữ và hiệu ứng theo [Editor-Brief §4a, §4b](Editor-Brief.md); phụ đề chia đều theo số chữ, chưa khớp giọng thật. Người dựng dùng làm mẫu hoặc làm nền rồi canh lại theo file giọng VA-13.

Không phải tài nguyên: nhạc và hiệu ứng không dùng (§6). Bản dựng của người dựng thuê ngoài theo [Editor-Brief](Editor-Brief.md) (D-021): quyền với video thuộc owner khi trả tiền; người dựng không thêm tài nguyên ngoài gói.

## 8. Xuất file và đăng
- **Dựng:** thuê người dựng theo [Editor-Brief](Editor-Brief.md) ([D-021](../../../../Decisions/D-021_outsource-video-editing.md)); owner tự dựng bằng Premiere Pro là phương án dự phòng (D-019). Sequence dọc 1080×1920; cài font Be Vietnam Pro vào máy trước khi mở Premiere để chữ hiện đúng dấu.
- **Xuất:** một file dọc 1080×1920, e.g. 30 khung hình mỗi giây, MP4 (H.264, âm thanh AAC; thông số thông dụng, chưa đối chiếu trang chính thức: `TODO → De-risk phase`), không logo hay watermark; tên file `amn8-01-dong-duong-planetary-deity-v1.mp4` (PB-10).
- **Bìa:** VA-25 (tượng toàn thân, chữ "WHO IS HE?" ở dải dưới, không đè mặt tượng).
- **Tiêu đề (YouTube Shorts):** "Who is he? A museum called him Shiva in 1935" (44 ký tự): bắt đầu bằng câu mở của video (PB-3, PB-10); dự phòng: "A museum called him Shiva in 1935. Today it says something else." Các ô khác khi tải lên: [Discover các ô tải lên](../../Research/YouTube-Upload-Fields.md).
- **Mô tả YouTube (dán nguyên):**

```text
In 1935 a museum in Ohio called this Cham sculpture from Đồng Dương, Vietnam, the god Shiva. Today its record reads him as one of nine planetary deities. Who wrote the label, and when?

Image: The Cleveland Museum of Art, Open Access (CC0), Enthroned planetary deity, 1935.147.
Archival photos: from H. Parmentier, Inventaire descriptif des monuments čams de l'Annam II (Paris, 1918), public domain.
Map data: Natural Earth.
Sources: museum record; Cleveland Museum of Art Bulletin, October 1935; VietnamPlus, 16 Sep 2026.
Narration: AI voice.

#Champa #Vietnam #ArtHistory
```
- **Chú thích (TikTok, Reels, nháp):** "In 1935 a museum called this Cham statue from Vietnam the god Shiva. Today its record says he is someone else. Who wrote it, and when? #Champa #Vietnam #museum #arthistory"
- **Dòng ghi nguồn (mọi nền tảng):** "Image: The Cleveland Museum of Art, Open Access (CC0), Enthroned planetary deity, 1935.147. Archival photos: H. Parmentier, Inventaire descriptif des monuments čams de l'Annam II (Paris, 1918), public domain. Sources: museum record; Cleveland Museum of Art Bulletin, October 1935; VietnamPlus, 16 Sep 2026." Không logo, không câu ngụ ý bảo tàng bảo trợ (PB-11).
- **Khai báo AI:** theo Q-009 (D-018): ghi "Narration: AI voice" ở cuối mô tả; không tích ô của YouTube vì video không có hình AI trông như thật (PB-7). TikTok không đòi khai báo giọng TTS chung (SRC-120). YouTube (SRC-6) và Facebook Reels (nhãn "AI info" khi Meta phát hiện hoặc người đăng tự khai, SRC-123): theo Q-009.

## 9. Tự kiểm theo brief và chính sách
- **Không đọc lại tài liệu:** các chi tiết của bản ghi hiện tại (F-6 đến F-9) không còn đứng một mình theo thứ tự của bản ghi; mỗi chi tiết đặt cạnh cách đọc năm 1935 (F-3), nên phần này là so sánh của kênh. Phần còn lại: bối cảnh di tích từ nguồn Việt Nam, phản bác câu 1935 bằng dữ kiện về người Chăm hôm nay (F-15), bài học. Kết luận: có biến đổi thật, nhưng chỉ YouTube mới kết luận được (PB-1 Partly).
- **Không phải template hàng loạt:** góc kể dựa trên một tài liệu riêng của hiện vật này (bài 1935); không dùng lại được cho hiện vật khác. Đạt.
- **Giới hạn:** trợ lý tự kiểm, rồi một phiên kiểm độc lập kiểm lại; A10 chỉ có kết luận khi YouTube xét Partner Program.
- **Phần mới ở bản 4:** §3 đến §8 thêm thông số cho giọng, chữ, âm thanh, quyền và đăng; lời đọc không đổi. PB-17 đến PB-19 của brief ứng với các phần này.

## 10. Kiểm tra và duyệt
| Lần | Ai | Kết quả | Đã sửa |
| :--- | :--- | :--- | :--- |
| 1 (2026-11-04) | Kiểm độc lập | Chưa đạt: 2 lỗi chặn, 8 lỗi cần sửa | Bỏ câu hạn chế xuất khẩu (ngụ ý buôn lậu); bỏ câu kết "learning his name"; bỏ "set around" và vòng chín chấm; "monster" chỉ còn là chữ của 1935, đặt cạnh "face of glory"; câu trích có tên người viết, nói rõ là nhắm vào người Chăm và phản bác ngay; sửa câu "weather and war"; viết lại 10–32 giây thành so sánh; lưu phần mô tả vào SRC-149; câu mở là câu hỏi; trạng thái PB-1, PB-5, PB-8 hạ xuống |
| 2 (2026-11-04) | Kiểm độc lập | Chưa đạt: 1 lỗi chặn (câu "No record says how…" nói rộng hơn bằng chứng, gợi bí ẩn), 6 cần sửa | Câu nguồn gốc chỉ nói điều bản ghi nói (người buôn Paul Mallon, 1935), bỏ nét đứt và dấu "?" trên đường kẻ; gọi đúng tên Howard Hollis, bỏ chữ "curator" (nguồn không nêu chức danh); cách đọc ngày nay ghi là "today's label"; câu kết chỉ nói về nhãn của bảo tàng; thêm F-15 (người Chăm còn giữ tấm bia khai sinh) để phản bác có bằng chứng; F-1 thêm SRC-150; trích đủ "the head of a fantastic monster"; "excavated the site"; PB-6 hạ xuống Partly |
| 3 (2026-11-04) | Kiểm độc lập | Đạt cho owner: 0 lỗi chặn, 3 cần sửa, 4 nit | Câu về tấm bia viết đúng như nguồn (không "still"), F-15 ghi nguồn là đoạn giới thiệu; "label" đổi thành "record" và bài học nói về "what a museum writes"; §6 và brief cập nhật bản 3; F-9 ghi suy luận; "called" thay "was sure"; bỏ chữ "French"; cột giây kéo theo độ dài ước tính |
| 4 (2026-11-04) | Kiểm độc lập | Chưa đạt: 1 lỗi chặn (bản đồ có thể chạm việc thể hiện lãnh thổ), 5 cần sửa, 5 nit | Bản đồ chỉ còn một đoạn bờ biển miền Trung, không đường biên, không dữ liệu bản đồ bên thứ ba; thẻ `[thoughtfully]` thay `[thoughtful]` (đúng thẻ owner đã dùng); chú thích bỏ "label", "very differently"; khai báo AI cho Reels theo SRC-123 và Q-009; chỉ mục trong brief sửa theo bố cục mới; thêm bảng khung cận và chữ theo SC, cỡ chữ, vị trí phụ đề; cột giây tính lại ở 150 từ mỗi phút; con số kỹ thuật gắn `TODO → De-risk phase` |
| 5 (2026-11-04) | Kiểm độc lập | Đạt cho owner: 0 lỗi chặn, 2 cần sửa, 5 nit | Sửa chỉ mục và trạng thái trong brief; thống nhất chữ SC-4; thêm chữ "WHICH PLANET?" vào SC-9; "A CHAM CLAN TODAY" thay "Cham community today"; khoảng giây 100–117 |
| 6 (2026-11-06) | Kiểm độc lập (gói giao việc, mẫu dựng, quy trình) | Đạt cho owner: 0 lỗi chặn, 8 cần sửa, 5 nit | Dòng ghi nguồn ảnh 1918 không còn ghi người chụp (D-027); khung cận mặt nới; chín chấm lên trên đầu tượng; gói giao việc: bản kịch bản, mẫu chỉ để tham khảo, số đo còn thiếu ở §4a, thêm mục nghiệm thu; công cụ: bộ nhớ đệm bản đồ ngoài repo, báo lỗi thay vì cắt phụ đề; còn để owner: SC-4 đặt hai cách đọc trên cùng tấm phù điêu (F-9 là suy luận của kênh), chữ "ONE WALL" |
| 7 (2026-11-06) | Kiểm độc lập (bản cuối v4, phụ đề, D-027 đến D-029, CS-007, công cụ kiểm) | Chưa đạt: 2 lỗi chặn (chữ và đường gạch SC-7 trên mặt tượng làm mờ; ghi chép D-028 nói quá lời owner), 8 cần sửa | Nền SC-7 đổi sang thân dưới và bệ; công cụ kiểm thêm hình vẽ trực tiếp và nền dựng một lần, vùng mặt nới lề; ghi chép sửa ở D-030; các mục brief, nguồn, ước tính dung lượng sửa; bản cuối v5 |
| Owner | Nathan Tran | Duyệt bản 4 và font: *"duyệt hết"* (2026-11-04, D-018) | — |
