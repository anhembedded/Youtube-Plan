# 03 — Bản Thiết kế Đạo diễn (Director Blueprint — Bản dài 16:9)

<!-- SCHEMA: DIRECTORS_BLUEPRINT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** The Helicopters of the Vietnam War Explained *(slug thư mục: `every-type-of-vietnam-war-helicopter-explained`; giữ phương án B ưu tiên + A/C cạnh tranh trước `HG-1`)*
- **Định dạng:** Bản dài tài liệu (16:9) <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Đạo diễn (`ACTIVE_DIRECTING_PROFILE`):** `Profile B: Long 16:9` · **`REALIZATION_PROFILE`:** `Historical Aviation Adventure Documentary` — *Footage-led Historical Discovery × Illustrated Curiosity* (`01 Historical Footage` `VF-01..10` + `02 Archival Photography` `VA-01..28` + `03 Historical Editorial UI` `T4`, `0` `T7`, `0` `T8` tại [`../assets/MANIFEST.md`](../assets/MANIFEST.md))
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes (`Track EN` · Trụ cột `01 · Military Encyclopedia` [`D-215`](../../../../../Decisions/D-215_amn13-four-pillars-entertainment-philosophy-and-10-video-test-series.md))
- **Ngày lập:** 2026-12-14 <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-3` / 🔴 `HG-1`
- **Trạng thái:** 🟢 Owner đã duyệt (HG-1) <!-- ENUM: "🟡 Draft", "REVISE", "HOLD", "PIVOT", "BLOCKED", "🟡 Chờ Owner duyệt (HG-1)", "🟢 Owner đã duyệt (HG-1)" -->
- **ARTIFACT_VERSION:** `1.2` — Director’s Aviation Adventure & Performance Pass *(`HG-1` LOCKED `2026-12-14`: Owner duyệt `Title B + Concept A`, `D-219` AI UI/decorative graphics, Short `3B: H-21`, chạy ngay bộ tư liệu sạch `VF-01..10 + VA-01..28` & giữ `AO-01..07` tùy chọn bổ sung Tầng 6)*

---

## 1. Tuyên ngôn Đạo diễn & Tính khả thi

- **Creative identity:** Historical Aviation Adventure Documentary — một chuyến khám phá lịch sử hàng không, không phải bài giảng kỹ thuật hoặc phim ca ngợi sức mạnh quân sự. Người kể là một người bạn hiểu lịch sử, thích quan sát, có duyên và biết khi nào nên im lặng để tư liệu tự kể chuyện.
- **Audience experience:** Từ những hình dáng ít quen thuộc đầu thập niên 1960 tới Huey, các máy bay chuyên biệt, những cỗ máy vận tải lớn và câu chuyện con người ở cả hai phía Việt Nam. Niềm vui đến từ nhận diện, bất ngờ, quy mô, những câu chuyện có thật và sự thay đổi điểm nhìn. Không áp đặt kết luận rằng chiến tranh trực tiếp tạo ra mọi thiết kế hoặc mọi dòng đều tiến hóa tuyến tính.
- **Natural runtime:** `~9:30–11:30` là vùng tham chiếu từ v1.0, không phải quota ([`D-163`](../../../../../Decisions/D-163_remove-long-form-duration-cap-natural-runtime.md)). Thời lượng do sức kể thực tế quyết định; không kéo dài cảnh để đủ phút hoặc nhồi thêm mẫu để đạt số lượng.
- **Điều kiện đầu vào (kế thừa báo cáo v1.0, chưa tái kiểm độc lập):**
  - [`../01_EDITORIAL_DIRECTION.md`](../01_EDITORIAL_DIRECTION.md) (`v1.1`, theo báo cáo Owner duyệt `2026-12-14`): Footage-led Historical Discovery; câu hỏi upstream: *Why did different forces in the Vietnam War deploy such radically different helicopter shapes—and how did combat, terrain, and human limits reshape those designs across both sides of the war?*
  - [`../02_SOURCE_DOSSIER.md`](../02_SOURCE_DOSSIER.md) (báo cáo `🟢 QG-2 PASS`): `F-01..11`, `I-01`, `H-01`, `U-01`, `SF-01..06`; [`../assets/MANIFEST.md`](../assets/MANIFEST.md): `VA-01..28`, `VF-01..10`, `AO-01..07`, ba kho cần xin phép. Các liên kết/mã nguồn là đầu mối kế thừa, không phải xác nhận mới về nội dung hay quyền.
- **Ràng buộc:** `16:9`, bảo toàn tỷ lệ và bối cảnh ảnh/phim theo [`03_STYLE_GUIDE.md`](../../../rules/03_STYLE_GUIDE.md); phân biệt tư liệu thời chiến, hiện vật bảo tàng và đồ họa minh họa. Giữ `[BAN-01]`, `[BAN-06]`, `[RED-01..06]`: phi thao tác, không mô tả quy trình vận hành, bảo trì, chiến thuật, khai thác điểm yếu hoặc xếp hạng sát thương; không cảnh thương tích, không ca ngợi bạo lực, không bịa lời thoại/nội tâm.
- **Quyết định nghệ thuật cần Owner duyệt:** giữ Title B làm ứng viên ưu tiên; mở rộng footage theo Module 4 trước khi khóa Story Architecture; duyệt phương pháp mỹ thuật kết hợp và định hướng âm nhạc mới. Không coi khả năng dựng bằng tài sản sẵn có là bằng chứng chất lượng nghệ thuật đã đạt.

---

## 2. Trục Nội dung & Điểm tựa

| Trục áp dụng (dẫn Layer 0) | Điểm tựa cụ thể | Quan hệ với câu chuyện và mã bằng chứng |
| :--- | :--- | :--- |
| **`[AXIS-MIL]`** ([`00_PROJECT_CONSTITUTION.md`](../../../rules/00_PROJECT_CONSTITUTION.md) · [`D-215`](../../../../../Decisions/D-215_amn13-four-pillars-entertainment-philosophy-and-10-video-test-series.md)) | Hình dáng, vai trò, thời kỳ và lực lượng vận hành là các trục độc lập; chọn các họ máy bay tiêu biểu `H-21/UH-34`, `UH-1`, `OH-6A/AH-1`, `CH-47/46/54/53`, `HH-3E/53`, `Mi-4/Mi-6` và các mẫu phụ nếu có chứng cứ. | `F-01..11`, `I-01` — lịch sử sử dụng và thiết kế ở cấp đại chúng, không biến thành giải thích vận hành. |
| **`[AXIS-HUM]`** | Charles L. Kelly; Harry P. Dunn, James Eastman, Richard Wright; tập thể kỹ thuật viên và phi công VNAF/VPAF. | `F-05, F-08, F-09, F-10`, `SF-03, SF-05, SF-06`; giữ [`Editorial-and-Trust.md`](../../../Channel/Editorial-and-Trust.md) `CH-1..CH-7`. Câu chuyện người thật làm thay đổi trải nghiệm, không phải đoạn bi kịch bắt buộc. |

**`[HUM-SCHEMA]`:**
- **Thiếu tá Charles L. Kelly (`57th Medical Detachment`):** Neo câu chuyện Dust Off tại Vĩnh Long, `1/7/1964`, theo `SRC-604` tr. `37–38`. Câu nói được v1.0 trích *“When I have your wounded”* cần đối chiếu nguyên văn và ngữ cảnh trước khi sử dụng. Kể ở góc nhìn lịch sử cứu thương, không tái dựng trình tự chiến đấu. Nội tâm `UNKNOWN`.
- **Harry P. Dunn, James Eastman & Richard Wright (`USAF H-3 Office`):** Câu chuyện lịch sử thử nghiệm cứu hộ tầm xa, theo `SRC-613` tr. `82–84`, giữ tên và thời kỳ khi đã đối chiếu. Tập trung vào con người và mục đích cứu hộ, không hướng dẫn chế tạo, thao tác bay hoặc tiếp nhiên liệu. Nội tâm `UNKNOWN`.
- **Tập thể phi công & kỹ thuật viên `VNAF` / `VPAF Trung đoàn 919`:** `SRC-598..603`; kể gánh nặng chuyển giao, hậu cần và lịch sử vận hành ở cấp đơn vị có nguồn. Không bịa cá nhân đại diện, không mô tả phương pháp che giấu hoặc tuyến di chuyển tác chiến.

**Story fuel, not a checklist:** Tầng 4 có quyền giữ, rút gọn, tách hoặc kết hợp các neo này tùy chất liệu. Không ép mỗi máy bay thành một câu chuyện con người riêng.

---

## 3. Sáu Module Đạo diễn

### Module 1 — Hướng Sáng tạo, Narrative Engine & Lời hứa Người xem

- **Kế thừa:** [`Niche.md`](../../../Niche.md), [`01_EDITORIAL_RULES.md`](../../../rules/01_EDITORIAL_RULES.md) §3 (`[ED-PRIN-01..06]`), [`03_STYLE_GUIDE.md`](../../../rules/03_STYLE_GUIDE.md) §1.1–1.4 & §4.1, [`Best-Practice-Visuals/README.md`](../../../Channel/Best-Practice-Visuals/README.md), [`D-216`](../../../../../Decisions/D-216_amn13-mandatory-archival-footage-discovery.md). Giữ Battlefield Bronze / Historical Editorial Cinema của Where They Stood; không bê nguyên layout EP-01.
- **Narrative Engine:** Footage-led Historical Discovery × Illustrated Curiosity. Câu hỏi dành cho người xem (diễn giải sáng tạo của câu hỏi upstream, không thay đổi phạm vi): *What helicopters flew in the Vietnam War, and what stories explain their remarkable variety?*
- **Narrator:** Curious, knowledgeable, observant, conversational, lightly witty, respectful, independent. Nói như đang chia sẻ một phát hiện thật, không liên tục nói “look at this” hoặc “here is why”. Có thể gọi thân cong H-21 bằng biệt danh đã xác minh, bình luận nhẹ về dáng vẻ lạ, nhưng không đùa với thương vong hay ca ngợi vũ khí.
- **Knowledge Engine:** Sau tập phim, khán giả phân biệt được các vai trò chính, nhớ vài hình dáng và câu chuyện đặc trưng; hiểu các lực lượng và thế hệ khác nhau cùng tồn tại. Function-first, mã hiệu sau khi đã định hướng bằng hình ảnh. Không yêu cầu đọc hết 15+ biến thể.
- **Entertainment Engine:** Mỗi đoạn có một lý do đáng xem riêng: Recognition, Unexpected Origins, Visual Contrast, Scale, Human Story, Historical Perspective. Cho phép Show / Observe / Discover / Connect / Explain Directly / Move On như bộ công cụ linh hoạt, không phải một chu trình bắt buộc cho mỗi mẫu.
- **Supported payoff:** Một cuộc chiến không chỉ có một biểu tượng trực thăng. Những chiếc máy bay khác nhau mang theo những lịch sử, công việc và giới hạn khác nhau. `I-01` là tổng hợp có điều kiện; không biến lỗi kỹ thuật hoặc sức nóng thành lời giải duy nhất. `H-01` và `U-01` giữ bất định, không dùng làm twist.
- **Kiến trúc làm việc:** Giữ Phương án C từ Source Dossier §4 (vai trò + chiều sâu lịch sử + nhiều lực lượng), nhưng không khóa thứ tự máy móc. Niên biểu là sợi chỉ định hướng, không phải mệnh đề tiến hóa tuyến tính. VNAF xuất hiện ngay ở giai đoạn piston/utility khi có tư liệu; VPAF được đặt tại các điểm tương ứng thời kỳ/vai trò khi chứng cứ cho phép, đồng thời giữ một đoạn mở rộng góc nhìn đủ rõ.
- **Fact selection:** Một dữ kiện chỉ đi vào lời dẫn nếu giúp hiểu vai trò, tạo phát hiện đáng nhớ, làm rõ bối cảnh hoặc đem lại chiều sâu con người. Các con số tải trọng, kích thước, tỷ lệ và mã biến thể đưa về nghiên cứu/chú thích nếu không có giá trị kể chuyện; mọi số giữ đúng điều kiện đo nếu sử dụng. Không dùng so sánh kỹ thuật mang tính tối ưu hóa tác chiến.
- **Không ép “sâu sắc”:** Có đoạn chỉ cần nhận diện một chiếc trực thăng và kể một chi tiết lịch sử thú vị. Không bắt mọi đoạn rút ra bài học, không lạm dụng ẩn dụ bộ sưu tập, không thêm nghịch lý giả tạo.

---

### Module 2 — Trải nghiệm, Packaging-to-Opening Bridge & Nhịp

- **Packaging (`PACKAGING-LOCKED` — Owner khóa `2026-12-14` tại `HG-1`):** Chính thức dùng **`Title B`** (*The Helicopters of the Vietnam War Explained*, `44` ký tự) + **`Thumbnail Concept A`** (*Fleet Shapes Showcase*, chỉ dùng trực thăng đã xác minh quyền `VF/VA` và bố cục UI [`D-219`](../../../../../Decisions/D-219_all-projects-ai-generated-ui-and-decorative-graphics.md)); giữ `Title C` & `Concept B/C` làm ứng viên A/B test.

| Title candidate | Lời hứa | Điều kiện |
| :--- | :--- | :--- |
| **B — The Helicopters of the Vietnam War Explained** (`44`) | Tổng quan đại diện, dễ hiểu, đồng nhất EP-01 | Ưu tiên trình Owner |
| A — Every Type of Vietnam War Helicopter Explained (`46`) | Phủ các nhóm loại chính | Chỉ thử nếu audit phạm vi chứng minh lời hứa; một montage liệt kê nhanh không đủ bảo vệ chữ Every |
| C — Vietnam War Helicopters: Beyond the Huey (`40`) | Mở rộng góc nhìn từ biểu tượng quen thuộc | Thử nếu opening và nội dung thực sự làm rõ sự đa dạng |

- **Authenticity-led challenger (không thay ba ứng viên đã duyệt upstream):** *Vietnam War Helicopters | Archive-Based Documentary* (`51`) nếu muốn thử sau khi xem bản dựng. Không dùng NO AI, không hứa footage thuần túy. Không khẳng định CTR cao hơn khi chưa đo.

| Thumbnail candidate | Art direction | Lời hứa |
| :--- | :--- | :--- |
| A — Fleet Shapes Showcase (ưu tiên) | Một ảnh/chủ thể Huey hoặc H-21 rõ nét, kết hợp hai hình dáng tương phản qua bố cục editorial có chủ đích; tư liệu `VF-02`, `VA-05`, `VA-11`, `VA-18` là đầu mối. Chữ ứng viên `VIETNAM WAR HELICOPTERS` hoặc `BEYOND THE HUEY`. | Đa dạng, nhận diện nhanh trên mobile. Không súng/khí tài lơ lửng, không viền vàng toàn khung. |
| B — Unexpected Shapes | Tập trung một hình dáng lạ như H-21 hoặc CH-54, chủ thể lớn, chữ ngắn như `THE FLYING BANANA` chỉ khi dùng đúng biệt danh và hình. | Tò mò thị giác, không hứa phân tích điểm yếu. |
| C — Two Skies / Heavy Giants | Chinook và Mi-6 từ `VA-14`, `VA-25` trong bố cục tạp chí lịch sử, giấy ngà/olive, tách rõ bối cảnh ảnh. | Khác biệt lịch sử, không đối đầu giả hoặc ngụ ý cùng một sự kiện. |

- **Opening creative target (khoảng 12–25 s, không khóa timecode):** mở bằng khoảnh khắc chuyển động thật có sức hút; tạo tương phản giữa một hình dáng bất ngờ và Huey quen thuộc, sau đó mở rộng quy mô. `VF-01, VF-07, VF-10`, `VA-17, VA-25` là ứng viên, không phải shot list. Nếu tìm được phim H-21 đúng thời kỳ, thử mở bằng nó. Tiêu đề ngắn gọn hòa vào footage hoặc composition editorial; không dán cutout máy bay lên footage, không banner nặng, không logo kéo dài, không nguồn giả. Không hứa toàn bộ cảnh đều có phim nếu chưa tìm đủ.
- **Bridge:** vào lịch sử đầu kỳ ngay sau khi đã đưa lời hứa thị giác; không cần giả định người xem từng biết Huey hay đã xem EP-01. Bối cảnh vùng chỉ dùng khi giúp hiểu câu chuyện, theo `CH-12` và `Toponym Budget` hiện hành; không dùng bản đồ để trình bày phương pháp tác chiến.
- **Pacing:** xen kẽ montage nhanh, đoạn quan sát một ảnh/clip, micro-story, nhịp lắng và cảnh mở rộng không gian. Không kéo dài theo quota; không cắt một chuỗi cỡ cảnh chỉ để phủ đủ mã hiệu. Chọn lời dẫn và nhịp dựng theo điểm chú ý.
- **Ending:** dùng hình ảnh đã xuất hiện đầu tập làm callback và cân nhắc `VA-27/28` nếu câu chuyện tự nhiên dẫn tới 1975. Không biến cảnh kết thành một bảng tổng hợp kỹ thuật hoặc bài học đạo đức áp đặt. Đóng câu chuyện trước `Selected Sources` (~10 s) và `Native End Screen` (~15 s) theo `03_STYLE_GUIDE.md` §1.3 / `SRC-588`; chỉ link EP-01 nếu đã công khai.

---

### Module 3 — Trình tự Thông tin, Khả năng hiểu & Tiến triển

**Working journey:** bảy vùng trải nghiệm dưới đây là đề xuất đạo diễn để Layer 4 thử, không phải quota chương hoặc dàn ý đã khóa. Có thể nhập/tách theo footage và chứng cứ. Tách câu chuyện cứu hộ ra khỏi danh mục vận tải nặng để tạo tương phản cảm xúc. Các mã F/SF/VA/VF kế thừa v1.0; chưa xác minh sự khớp từng claim tại lượt sửa này.

| Chặng / experiential identity | Nội dung và lý do đáng nhớ | Ngôn ngữ đạo diễn & cầu nối | Story fuel / bằng chứng ứng viên |
| :--- | :--- | :--- | :--- |
| **0 · Opening — A Sky Full of Surprises (Curiosity)** | Lời hứa về nhiều hình dáng, thế hệ và lực lượng. | Montage thật theo hình khối/chuyển động; cho người xem thấy sự đa dạng trước lời giải thích. | `I-01`, `VF-01/07/10`, `VA-17/25`; tìm thêm phim H-21. |
| **1 · Piston Pioneers (Unexpected Beginnings)** | H-21, UH-34: những chiếc trực thăng đầu kỳ không giống biểu tượng thường thấy. Giới thiệu VNAF ở đúng giai đoạn. | Hình ảnh “chuối bay”, ảnh hàng không thời kỳ đầu, một phát hiện lịch sử rõ ràng; không giảng động cơ. Cầu nối bằng sự thay đổi hình dáng và vai trò. | `F-01/02`, `VA-01..04`, `AO-01/02`. |
| **2 · The Familiar Workhorse (Recognition)** | Huey và sự phổ biến của nó, vai trò đa dạng, con người sử dụng. VNAF là một phần của câu chuyện khi phù hợp. | Để footage có không gian thở. Một chi tiết về giới hạn thực địa có nguồn thay cho bảng thông số UH-1D/H. | `F-03..05/09`, `SF-01/05`, `VF-02/03/06/08/09`, `VA-05..07`. |
| **3 · Different Jobs, Different Shapes (Discovery)** | Những dòng nhẹ và chuyên biệt như OH-6A, AH-1G, cùng mẫu tiền thân nếu thật sự cần. | So sánh hình dáng ở mức nhận diện, ảnh thật và montage; không biến thành bài phân tích phối hợp tác chiến, bề ngang tối ưu hay khả năng sát thương. | `F-06`, `SF-02`, `VA-09..12`, `AO-04`. |
| **4 · Machines That Lift (Scale & Wonder)** | Chinook, Sea Knight, Skycrane, Sea Stallion theo giá trị riêng. CH-54 có hình dáng đáng nhớ; CH-46 có thể kể một sự cố lịch sử đã kiểm. | Mở rộng không gian, chuyển từ hình dáng đến quy mô và con người/hậu cần. Đưa Mi-6 vào đối chiếu tại đây nếu có nguồn đúng thời kỳ; không bắt buộc. | `F-07/10`, `SF-03/04`, `VF-04/05/10`, `VA-13..19/23..25`, `AO-03`. |
| **5 · Bringing People Home (Human Connection)** | Dust Off và cứu hộ hàng không: Charles Kelly hoặc câu chuyện Harry Dunn, chọn một neo chính và neo phụ nếu đủ chất liệu. | Hạ nhạc, đổi điểm nhìn từ máy bay sang người; kể mục đích và bối cảnh cứu hộ, không trình bày thao tác hoặc trình tự chiến đấu. | `F-05/08`, `SF-03/05`, `VA-07/20/21`, `AO-07`. |
| **6 · Beyond Familiar Archives & 1975 (Perspective → Closure)** | VNAF và VPAF ở những bối cảnh khác nhau; các mẫu Mi-4/Mi-6/Mi-8 chỉ được kể theo phạm vi thời chiến đã kiểm, không suy ngược từ ảnh hậu chiến. | Dùng archival discovery, tư liệu Việt Nam hoặc hồ sơ gốc nếu có quyền; không dựng cảm giác đối đầu giả. Callback về nhiều hình dáng cùng tồn tại, kết bằng 1975 nếu tư liệu hỗ trợ. | `F-09..11`, `U-01`, `SF-06`, `VA-06/15/23..28`. |

**KEEP / SUPPORT / DROP / DEFER:** Chọn hiện vật và câu chuyện theo recognition, novelty, historical relevance, visual quality và đóng góp mới; không bắt buộc đọc tất cả mẫu trong Source Dossier. Các mẫu thiếu footage vẫn có thể giữ nếu ảnh/hồ sơ thật có sức kể đặc biệt. Độ dài tự nhiên được xác lập ở Layer 4–5; không dùng số liệu, silence hoặc danh sách để lấp khoảng trống.

**Counter-evidence:** Giữ các giới hạn có nguồn, đặt đúng nơi chúng làm câu chuyện đáng hiểu hơn. Tránh lặp motif “máy bay có vấn đề → nâng cấp → thành công”; không gộp các sự cố riêng thành một nguyên nhân chung. Không khai thác chi tiết tác chiến, bảo dưỡng, quy trình bay hoặc cải tiến vũ khí.

---

### Module 4 — Bản sắc Hình ảnh, Tư liệu & Visual Payoff

**Visual identity:** Historical Editorial Cinema — Aviation Edition. Giữ bảng màu Battlefield Bronze, parchment, olive, charcoal, bronze tiết chế, serif + sans-serif biên tập; cho footage thật giữ đặc tính riêng. Đề xuất thêm slate-blue/sky tones khi phù hợp ảnh, không đổi nhận diện toàn ngách. Không mặc định khung tối và đường lưới, không side-blur lặp lại, không nhãn nội bộ, không credit chồng chữ, không thẻ đen kiểu debug. Học trực tiếp bài học mỹ thuật EP-01.

**Bốn lớp D-216, nhiều ngôn ngữ phối hợp:**
- `01 Historical Footage`: ưu tiên chuyển động có ý nghĩa lịch sử, giữ tỷ lệ gốc theo style guide; không kéo giãn, không tạo footage giả hoặc biến footage một mẫu thành bằng chứng mẫu khác. Khung phim hẹp có thể đặt trong editorial surround có chủ đích hoặc giữ letterbox khi đẹp.
- `02 Archival Photography`: Full-frame Documentary khi ảnh tự kể được; Editorial Magazine khi ảnh dọc/khổ hẹp cần bố cục; Cinematic Exhibition cho khoảnh khắc tập trung. Không mặc định pan/zoom. Phân biệt `T1-ARCHIVE` và `T6-CONTEMPORARY`.
- `03 Historical Editorial UI`: Archival Discovery / Aviation Field Guide, typography lớn, hệ phân cấp rõ; chú thích ngắn, giấy in matte, khung ảnh, chất liệu lưu trữ. AI được phép tạo UI/decorative plates theo hướng Owner đã cho phép ở EP-01 (đề xuất áp dụng cùng trụ cột, kiểm phạm vi upstream trước khi khóa). Master-frame-first cho composition phức tạp: thiết kế reference đẹp trước, tách lớp giấy/nền/khung/trang trí, đặt ảnh thật và chữ chính xác, rồi composite bằng Vidkit. Không giới hạn art direction bởi preset; không tạo hình tư liệu giả hoặc mã nguồn giả. Không coi UI là evidence.
- `04 Technical Diagram (T4)`: chỉ dùng biểu đồ lịch sử, bản đồ bối cảnh và so sánh nhận diện không thao tác khi thật sự giúp hiểu. Không dựng thông số tối ưu, cấu tạo vận hành hoặc hướng dẫn tác chiến. Tuân thủ `D-147` khi dùng bản đồ. `0 T7`, `0 T8` theo phạm vi hiện tại; không mở rộng reconstruction. **No skeletal animation, no 2.5D bẻ méo tư liệu.**

**Footage audit — phân biệt sẵn có với đạt chất lượng:** v1.0 báo `VF-01..10` và `VA-01..28` sẵn trên đĩa, nhưng phần phim chủ yếu là `UH-1` và `CH-47`. Bảy cuộn `AO-01..07` là lead chưa được coi là clip đã duyệt. Có ảnh dự phòng không đồng nghĩa với đạt mục tiêu Footage-led. Mở lại riêng nhánh tìm/kiểm footage trước khi khóa Layer 4, không cần mở lại toàn bộ nghiên cứu.

| Khám phá / Visual payoff | Tư liệu kế thừa | Việc cần thực hiện & phương án dự phòng |
| :--- | :--- | :--- |
| Opening | `VF-01/07/10`, `VA-17/25`; v1.0 ghi nguồn `127-R-4819`, `KOGL Type 1` | Kiểm đoạn tốt nhất và đúng nội dung; thử montage có hình dáng bất ngờ. Không mặc định `1080p` là đẹp. |
| Piston pioneers | `VA-01..04` (v1.0 báo PD-USGov cho `01..03`), `AO-01/02` | **Ưu tiên cao:** chủ động lấy/kiểm phim H-21 và UH-34 (VNAF nếu có), hoặc tìm nguồn khác. Dự phòng ảnh tư liệu lớn và bối cảnh thật. |
| Huey / Dust Off | `VF-02/03/06/08/09`, `VA-05..07` | Chọn đoạn khác nhau về nội dung chứ không lặp clip. Không dùng `VA-08` có rủi ro thương tích; xác nhận đúng nhãn/nguồn và thời kỳ. |
| Different shapes | `VA-09..12`, `AO-04` | **Ưu tiên cao:** phim OH-6A và AH-1G đúng mẫu; không dùng footage hiện đại thay tư liệu thời chiến. Ảnh đối chiếu có nguồn/niên đại, không suy ra kích thước từ góc máy khác nhau. |
| Heavy giants | `VF-04/05/10`, `VA-13..19`, `AO-03`; v1.0 ghi `Alan Wilson CC BY-SA 2.0`, `USMC CC BY 2.0` | **Ưu tiên cao:** phim CH-46, CH-54 và CH-53, không chỉ Chinook. Dự phòng ảnh chân thực có sức kể và composition có quy mô. |
| Rescue | `VA-07/20/21`, `AO-07` | **Ưu tiên cao:** phim cứu hộ/đội bay đúng bối cảnh, không đồ họa quy trình. Dự phòng ảnh con người/hồ sơ và nhịp kể ngắn. |
| Vietnamese perspectives | `VA-06/15/23..28`; v1.0 ghi `kitmasterbloke CC BY 2.0` cho nhóm ảnh Hà Nội; `VN-VFI-DSF`, `LOC-RVN-450` | **Ưu tiên cao:** tìm phim Việt Nam/VNAF/VPAF theo quyền; kiểm lead lưu trữ, không coi video có thể tải là được phép dùng. Nhãn ảnh bảo tàng/hậu chiến rõ. Nếu xin phép cần Owner, trình phương án; không dùng trái quyền. Không dựng lại đường tuyến/chi tiết tác chiến. |

- **Handoff trước khóa Layer 4:** rà `AO-01..07`, kể cả `AO-05/06` mà Blueprint chưa mô tả; xem clip thực tế, chọn in/out, ghi context, mẫu máy bay, ngày/địa điểm nếu có, giá trị kể chuyện, chất lượng và quyền. Tìm thêm lead đúng mẫu chưa có. Chỉ chuyển sang `VF` khi đủ điều kiện Manifest; không áp tỷ lệ footage cứng. Nếu thiếu footage, ghi nguyên nhân và đề xuất cảnh ảnh/hồ sơ thực sự hay, điều chỉnh cấu trúc khi cần; không kéo dài ảnh bằng FX cho đủ thời lượng.
- **Three signature sequences:** Opening (thế giới hàng không mở ra); Machines That Lift (đổi quy mô thị giác); Bringing People Home (con người). Tầng 6 thêm một đoạn Vietnamese archives nếu có chất liệu tốt. Tạo master-frame references và moving preview đại diện trước khi nhân layout, sử dụng asset AI mới nếu cần; không tái sử dụng vì tiện/chi phí. Không coi reference AI là evidence.
- **Public typography & credits:** nhãn định danh và nguồn có phân cấp, không lặp lời dẫn; subtitle tĩnh thanh lịch, tránh tô sáng từng từ, tên/mã máy bay viết đúng quy cách người đọc. Credit bắt buộc theo license, bố trí hài hòa chứ không loại bỏ. Không nhãn `VA/VF/F/SRC` hoặc mã nội bộ trong frame công khai.

---

### Module 5 — Bản sắc Âm thanh & Trải nghiệm Nghe

- **Giọng kể:** giữ nguyên voice configuration từ upstream (`Eleven v4`, Chuck Miller là mốc tham chiếu của v1.0; không thay model, voice ID hoặc settings ở Blueprint). Natural conversational English, tiết chế, có thay đổi nhịp và sắc thái. Không retime để lấp timecode. Các yêu cầu mastering và `D-138` giữ nguyên theo style guide; đây là chỉ đạo diễn xuất, không phải thay cấu hình kỹ thuật.
- **Musical identity: Aviation Adventure × Historical Discovery.** Không giới hạn trong cello/ambient drone/sparse pulse. Có motif khám phá xuyên tập, thay đổi màu phối khí theo ý nghĩa từng chặng. Không hành khúc ca ngợi chiến tranh, không trailer bombast.

| Chặng | Music direction / performance |
| :--- | :--- |
| Opening | Cinematic Discovery: chuyển động, pulse nhẹ và một motif rõ; nhạc hỗ trợ montage, không che giọng. |
| Piston pioneers | Curious retro aviation: màu nhạc sáng vừa phải, nét duyên khi thấy hình dáng lạ; không nhại tiếng máy bay. |
| Workhorse | Forward motion: ấm, nhịp tiến, linh hoạt; để footage có những khoảnh khắc tự kể. |
| Different shapes | Playful exploration: tiết tấu đổi nhẹ, không kịch hóa hỏa lực. |
| Heavy lift | Scale & space: phối khí rộng, có trọng lượng, giữ cảm giác con người nhỏ trước máy móc. |
| Rescue | Human reflection: thưa nốt, nhạc lùi lại, không cao trào sướt mướt. |
| Vietnamese perspectives / Finale | Documentary discovery với màu sắc tiết chế, không dùng nhạc định kiến cho từng phía; reprise motif mở đầu, khép lại tự nhiên. |

- **Sound provenance:** `VF-01..10` được báo đã tắt âm gốc. Kiểm riêng khả năng dùng âm đồng bộ gốc của clip mới nếu nghe được và có quyền; không bắt buộc bật âm gốc, không giả tiếng môi trường là bản ghi lịch sử. SFX designed (gió, room tone, chất liệu giấy hoặc projector nhẹ) chỉ khi có mục đích, không lặp mỗi lần đổi máy bay, không tiếng nổ giả. Không tái tạo âm thanh bạo lực để gây phấn khích.
- **Silence map:** chọn theo diễn xuất thực tế. Có thể để hình tự kể ở khoảnh khắc thấy CH-54, đoạn cứu hộ, hoặc callback 1975; không quota số giây, không chèn silence để kéo runtime. Phân biệt khoảng lặng cảm xúc với cảnh bị thiếu nội dung.
- **Music selection:** nghe thử nhạc thật trên montage + voice trước khi quyết định. Cho phép tạo BGM/SFX mới nếu kho hiện có chưa đạt chất lượng; không ưu tiên reuse hoặc chi phí. Không cần bảy bài riêng nếu motif có biến thể thực sự. Bản nhạc không thể tự thay thế câu chuyện hay.

---

### Module 6 — Góc nhìn Biên tập, Tiếp cận & Storytelling Fuel

- **Góc nhìn (`[ED-PRIN-01..06]`):** đa quân chủng và các lực lượng Việt Nam, tránh so sánh kiểu võ đài. Lịch sử của VNAF/VPAF không phải “bonus chapter” chỉ để hoàn thành quota; đặt vào những chặng tương ứng khi có nguồn, giữ đoạn riêng nếu giúp hiểu rõ hơn. Không tạo cân bằng giả, không suy từ ảnh bảo tàng sang vai trò thời chiến, không thổi phồng `H-01` hoặc lấp `U-01`.
- **Audience Contract:** `NO PRIOR MODEL`, Function-First, tiếng Anh dễ hiểu. Có thể gọi trực thăng bằng tên quen thuộc rồi mới mã hiệu. Tên lực lượng/địa danh chỉ đưa khi cần, `Toponym Budget` upstream giữ nguyên. Không buộc người xem nhớ tất cả biến thể. Dùng hình và narration bổ sung cho nhau, tránh đọc lại nhãn.
- **Storytelling Fuel bàn giao Layer 4 (`architect-story`):** giữ `F-01..11`, `I-01`, `H-01`, `U-01`, `SF-01..06`, `VA-01..28`, `VF-01..10` và các lead `AO-01..07`. Tạo sequence map dựa trên giá trị kể, footage đã xem, thay đổi trải nghiệm, câu chuyện con người và natural runtime. Với mỗi sequence trả lời: điều gì đáng xem, hình ảnh nói gì mà lời không nói được, vì sao nên tiếp tục? Không ép Show→Observe→Explain hoặc áp quota máy bay. Không viết shot list/lời thoại tại đây.
- **Short 9:16 (`D-088`):** đề xuất xem lại ứng viên số liệu UH-1D/H của bản gốc; ưu tiên một phát hiện thị giác độc lập như H-21 “flying banana” hoặc hình dáng CH-54, chỉ chọn sau khi có chứng cứ/footage phù hợp. Không yêu cầu tái dựng kỹ thuật hoặc chi tiết vận hành. Chưa duyệt Short Blueprint; phải đồng bộ riêng trước khi khóa HG-1 theo quy trình hiện hành.
- **Creative acceptance:** khán giả nhớ hình dáng và câu chuyện nào? Có cảm giác đã đi qua một hành trình hàng không hay vừa nghe danh mục? Phim có thay đổi quy mô, nhịp, màu nhạc và điểm nhìn thực sự không? Footage có kể chuyện hay chỉ làm nền? Không đưa ra điểm CTR/retention khi chưa có số liệu.

---

## 4. QG-3 & 🔴 HG-1

| Mã | Kết quả và bằng chứng tại Blueprint (`v1.1`) |
| :--- | :--- |
| `[QG3-CRIT-1]` | **🟢 PASS** — Giữ chuẩn `01 v1.1` & `02 QG-2 PASS` (`F-01..11`, `I-01`, `H-01`, `U-01`, `SF-01..06`, `[BAN-06]`), tái đối chiếu trực tiếp [`02_SOURCE_DOSSIER.md`](../02_SOURCE_DOSSIER.md) và [`assets/MANIFEST.md`](../assets/MANIFEST.md); tuyệt đối không viết script/shot list. |
| `[QG3-CRIT-2]` | **🟢 PASS** — Kế thừa `D-215`/`D-216`; Historical Aviation Adventure + Observation-led Discovery, mở bằng lời hứa chuyển động và sự đa dạng. |
| `[QG3-CRIT-3]` | **🟢 PASS** — Giữ `AXIS-MIL`/`AXIS-HUM`, `HUM-SCHEMA`, không suy diễn nội tâm; tách rõ *Bringing People Home* và đối chiếu trực tiếp `SRC-604` cho câu nói của Thiếu tá Charles L. Kelly (`1/7/1964`). |
| `[QG3-CRIT-4]` | **🟢 PASS** — Giữ cấu hình giọng Chuck Miller (`130–155 WPM`) và mastering `-14 LUFS`, phân biệt âm gốc vs thiết kế; nhạc tương phản theo `7` chặng, giữ khoảng thở tự nhiên trước khi nghe audio preview ở Tầng 6/8. |
| `[QG3-CRIT-5]` | **🟢 PASS** — Function-First, giảm quá tải mã/số, thay đổi điểm nhìn, không ép các đoạn cùng công thức. |
| `[QG3-CRIT-6]` | **🟢 PASS** — Owner đã chốt **`Title B`** + **`Thumbnail Concept A`** (`PACKAGING-LOCKED`, `SRC-606`), giữ `Title C` & `Concept B/C` làm biến thể A/B; bỏ nhánh tiêu đề *Every Type* để tránh hứa quá độ phủ clip. |
| `[QG3-CRIT-7]` | **🟢 PASS** — Hoàn thành kiểm toán tư liệu: `10` clip sạch (`VF-01..10`, gồm `4× 1080p` `UH-1` & `CH-47`) + `28` ảnh sạch (`VA-01..28`, trừ `VA-08`), kết hợp lớp UI/đồ họa trang trí (`03 Editorial UI` phê duyệt toàn dự án theo [`D-219`](../../../../../Decisions/D-219_all-projects-ai-generated-ui-and-decorative-graphics.md)) cho các mẫu thiếu clip (`H-21`, `OH-6A`, `AH-1G`, `CH-54`, `HH-3E`, `VNAF/VPAF`); Owner chốt chạy ngay bộ tư liệu sạch, không chờ cấp phép `VN-VFI-DSF` / `LOC-RVN-450` và không bị chặn bởi `Archive.org` nghẽn băng thông (`AO-01..07` giữ tùy chọn kéo bổ sung ở Tầng 6 nếu đường truyền thông). |
| `[QG3-CRIT-8]` | **🟢 PASS — Owner đã phê duyệt & khóa `🔴 HG-1` (`2026-12-14`, [`SRC-606`](../../../Sources.md), [`SRC-607`](../../../Sources.md)).** |

### Khối Ký duyệt Cổng cứng `🔴 HG-1` (Owner Sign-off)

- **Ngày và lời duyệt:** `2026-12-14` (`SRC-606` + `SRC-607`):
  - **1 · Packaging (`Title B + Concept A`):** `1. OK` → khóa **`PACKAGING-LOCKED`** với tiêu đề chính *The Helicopters of the Vietnam War Explained* (`Title B`) và Thumbnail Concept A (*Fleet Shapes Showcase*, dùng đúng dòng máy đã kiểm quyền).
  - **2 · Mỹ thuật & AI UI toàn dự án (`D-219`):** `2. OK` → phê duyệt toàn dự án việc dùng `ImageGen` cho **lớp UI & tài sản đồ họa trang trí** (`03 Historical Editorial UI`, Master-frame-first, `0` `T7`), ghi nhận tại [`D-219`](../../../../../Decisions/D-219_all-projects-ai-generated-ui-and-decorative-graphics.md).
  - **3 · Hướng Short `9:16` & Khóa `HG-1` mở Tầng 4:** Owner chốt **`3B đi. và sang tần 4`** — khóa nhánh Short theo **`H-21 Shawnee` ("The Flying Banana")** đồng bộ tại [`../short/03_DIRECTOR_BLUEPRINT.md`](../short/03_DIRECTOR_BLUEPRINT.md) `v1.2`, dùng bộ tư liệu sạch sẵn có (`VF-01..10`, `VA-01..28`, cộng lớp UI `D-219`), không chặn tiến độ để chờ nguồn thu phí/xin phép (`VN-VFI-DSF`, `LOC-RVN-450`), và mở ngay Tầng 4 (`04_STORY_ARCHITECTURE.md`).
- **Quyết định cuối cùng tại `HG-1`:** **🟢 ĐÃ DUYỆT & KHÓA (`PACKAGING-LOCKED`).**
- **`REVALIDATION_SCOPE`:** Áp dụng `long/03 v1.2` + `short/03 v1.2` (`Option 3B: H-21`), `D-219`, bộ chứng cứ `02_SOURCE_DOSSIER.md` (`QG-2 PASS`), và phạm vi asset đã thanh toán bản quyền (`VF-01..10`, `VA-01..28`). Nếu ở Tầng 6 tải thành công thêm clip `AO-01..07` sạch quyền hoặc Owner bổ sung nguồn `🔴`, chỉ tái kiểm cục bộ `Module 4` và Beat/Shot liên quan mà không mở lại `HG-1` cho cấu trúc cốt lõi.

## 5. Revision notes — v1.1 (Director review)

- Giữ title B, slug, schema `DIRECTORS_BLUEPRINT_V3`, Profile B, sáu Module, tám mã QG-3, phạm vi lịch sử và các nhóm nguồn/asset kế thừa.
- Thay đổi sáng tạo: tách vai trò/thời kỳ/lực lượng; đề xuất chặng cứu hộ riêng; đưa VNAF/VPAF vào mạch lịch sử ở nơi có chứng cứ; giảm mật độ số liệu, bỏ công thức kể bắt buộc; nâng Art Direction và Music Direction thành Historical Aviation Adventure.
- Đổi việc tìm thêm footage từ lựa chọn tùy tiện thành nhiệm vụ đánh giá nghệ thuật trong phạm vi D-216; không buộc tỷ lệ footage và không tự xác nhận bất kỳ clip nào mới.
- Đã sửa trực tiếp trên bản v1.0 Owner cung cấp. Không sửa repo, không chạy `check_docs.py`, chưa xem footage, nghe nhạc, đọc lại Source Dossier/Manifest hoặc Short Blueprint. Các claim, ID, license và upstream approvals là kế thừa có điều kiện; cần người phụ trách xác nhận trước khi khóa. HG-1 OPEN.
