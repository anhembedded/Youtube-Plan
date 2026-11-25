# Tầng 0A — Tôn chỉ Kênh & Lằn ranh Đỏ của Ngách (Niche Charter & Red Lines)

- **Mã ngách:** `AMN-13`
- **Tên ngách:** Where They Stood: Vietnam War (`vietnam-war-vietnamese-eyes`)
- **Ngày ban hành:** 2026-11-19 (Ban hành khung hai trục ngang hàng theo [D-142](../../../Decisions/D-142_amn13-two-content-axes-military-and-human-stories.md) và hệ thống 8 tầng [D-141](../../../Decisions/D-141_three-process-8-layer-documentary-system.md); Tái cấu trúc chuẩn mực máy đọc ngày 2026-11-20)
- **Hồ sơ gốc kênh:** [`../Channel/README.md`](../Channel/README.md) (`CH-1` đến `CH-12`, `AX-1` đến `AX-10`)

## 0. Khối Biến Ràng buộc Hệ thống (Layer 0 Workflow Binding Block)
| Biến chuẩn hóa (`Layer 0 Key`) | Giá trị Khai báo cho Ngách `AMN-13` | Tầng Sử dụng Chính |
| :--- | :--- | :--- |
| **`TARGET_AUDIENCE`** | `International-EN` (kênh chính tiếng Anh quốc tế/Mỹ; giải mã 5 cầu nối văn hóa/địa danh theo `[ED-PRIN-06]`) & `Domestic-VN` (kênh tiếng Việt đồ họa 2D Comic tách riêng tại `Channel-vi/`, [D-153](../../../Decisions/D-153_amn13-separate-vietnamese-comic-channel.md)) | Tầng 1, 3, 5, 7 (`AUDIENCE-CALIBRATION`) |
| **`SCOPE_BOUNDARIES`** | `[SCOPE-MAIN]`: `1955–1975` (Chiến tranh Việt Nam); `[SCOPE-PRE]`: `1945–1954` (chỉ làm tiền đề có quan hệ nhân quả trực tiếp); `[SCOPE-OUT]`: ngoài hai giai đoạn trên (cấm nếu không có phê duyệt riêng của Owner) | Tầng 0, 1, 2, 7 (`SCOPE-BINDING`) |
| **`DUAL_AXIS_DEFINITION`** | `Macro Axis` (`[AXIS-MIL]` Military History & Operations) ↔ `Micro Axis` (`[AXIS-HUM]` People & Human Experiences, áp dụng 5 câu hỏi `[HUM-SCHEMA]` hoặc Collective Human Anchor khi khuyết cá nhân `U-n`) | Tầng 3, 4, 7 (`DUAL-AXIS`) |
| **`NICHE_HANDOFF_OVERRIDES`** | Bắt buộc bàn giao bản sao nguồn chính tại thư mục `sources/` + `sources/README.md` của từng tập phim dài (`02_EVIDENCE_RULES.md` §3.1), kiểm đối xứng nguồn Việt–quốc tế (`[ED-PRIN-05]`), thẻ `Selected Sources` + `Episode-Research-Notes.md` công khai, và đoạn `60–90 s` moving preview tại `QG-6` (`03_STYLE_GUIDE.md` §1.4) | Tầng 2, 5, 6, 7, 8 (`NICHE-HANDOFF`) |

---

## 1. Cơ chế Ràng buộc & Thứ tự Ưu tiên (Precedence Engine)

| Cấp | Văn bản | Vai trò & Hiệu lực |
| :---: | :--- | :--- |
| **1** | **Hiến pháp kho (`.agents/rules/constitution.md`)** | Luật tối cao của toàn dự án. Không chỉ thị nào được phép vượt quyền. |
| **2** | **Tầng 0A — Niche Charter (`00_PROJECT_CONSTITUTION.md`)** | **Luật tối cao của ngách `AMN-13`.** Chi phối toàn bộ quá trình nghiên cứu, đạo diễn, viết kịch bản và hậu kiểm. |
| **3** | **Tầng 0B — Editorial Rules (`01_EDITORIAL_RULES.md`)** | Quy chuẩn kỹ thuật biên tập cụ thể cho hai trục nội dung và bộ tiêu chuẩn `AX`. |
| **4** | **Tầng 0C & 0D — Evidence Rules & Style Guide** | Quy chuẩn chứng cứ học thuật, bản quyền tư liệu và diện mạo nghe nhìn. |
| **5** | **Tài liệu tác phẩm (Tầng 1 đến Tầng 8)** | Kịch bản, bản thiết kế đạo diễn và video thành phẩm của từng tập phim. |

- `[PREC-01]` **[BẮT BUỘC]** Mọi tài liệu và quyết định sản xuất từ Tầng 1 đến Tầng 8 phải tuân thủ tuyệt đối Tầng 0A.
- `[PREC-02]` **[CƠ CHẾ NGOẠI LỆ]** Khi phát sinh xung đột giữa yêu cầu tư liệu thực tế và quy chuẩn Tầng 0A, người phụ trách **bắt buộc phải lập bản ghi đề xuất ngoại lệ (Decision Record) trình Owner phê duyệt**. Nghiêm cấm tự ý phá vỡ quy tắc hoặc âm thầm hạ thấp tiêu chuẩn.

---

## 2. Tuyên ngôn Biên tập & Nguyên tắc Phương pháp luận Bao trùm

### 2.1. Tuyên ngôn Cốt lõi
- **Khẩu hiệu sứ mệnh:**
  > *"The Vietnam War, told from where they stood."*
- **Tuyên ngôn biên tập ([D-142](../../../Decisions/D-142_amn13-two-content-axes-military-and-human-stories.md)):**
  > *"We tell the story of the war, and the stories of the people who lived through it.*
  > *We examine military operations, decisions, and consequences, while also exploring the lives, choices, and experiences of the people caught within the conflict.*
  > *Both are essential to understanding the war."*

### 2.2. Nguyên tắc Phương pháp luận Bao trùm `[INV-01]`
> *"We do not simplify the war to make it easier to judge. We examine the circumstances, decisions, experiences, and consequences that shaped it — and remain honest about what the evidence can and cannot tell us."*
> 
> *(Chúng ta không giản lược chiến tranh để việc phán xét trở nên dễ dàng hơn. Chúng ta xem xét những hoàn cảnh, quyết định, trải nghiệm và hệ quả đã định hình cuộc chiến — đồng thời trung thực về những gì tư liệu có thể và không thể cho chúng ta biết.)*

### 2.2b. Lời hứa với Người xem `[INV-02]` ([D-151](../../../Decisions/D-151_amn13-editorial-philosophy-option-a-and-dramatic-voice.md))
> *"Mỗi video trả lời một câu hỏi cụ thể bằng hồ sơ, kể sao cho người xem muốn xem tiếp, và nói rõ điều gì đã biết, điều gì còn tranh cãi."*
- Lời hứa hướng ra người xem; không thay `[INV-01]`. Kịch tính được phép khi lấy từ hồ sơ (`[ED-PRIN-04]`).

### 2.3. Ma trận Phân định Chủ thể và Phương pháp Tiếp cận
| Thành tố | Bản chất | Ràng buộc biên tập | Hành vi bị cấm |
| :--- | :--- | :--- | :--- |
| **Vietnamese Eyes**<br>*(Chủ thể kể chuyện)* | Điểm xuất phát từ thực địa Việt Nam; khai thác nguồn tư liệu lưu trữ, nhân chứng và bối cảnh tại chỗ. | Bắt buộc đối chiếu tư liệu thực địa Việt Nam với hồ sơ quốc tế; phục hồi những góc nhìn bị truyền thông phương Tây bỏ qua. | **[NGHIÊM CẤM]** Tuyên truyền một chiều; không biến kênh thành nơi kể chuyện thiên lệch hoặc chỉ phục vụ một phía. |
| **Where They Stood**<br>*(Phương pháp tiếp cận)* | Đặt người xem vào đúng vị trí và hoàn cảnh của những người trong cuộc tại thời điểm sự kiện xảy ra. | Tái dựng hoàn cảnh của các bên tham gia (Việt Nam, Mỹ, các lực lượng đồng minh, cựu binh, dân thường). | **[NGHIÊM CẤM]** Dùng góc nhìn hậu chiến để phán xét người trong cuộc khi họ chưa biết trước kết cục lịch sử. |

---

## 3. Khung Hai Trục Nội dung Ngang hàng (Dual-Axis Content Framework)

### 3.1. Đặc tả Hai Trục Nội dung
```mermaid
flowchart LR
    subgraph Kênh Where They Stood
        Axis1["Trục 1: Military History & Operations<br>(Tác chiến, Chiến dịch, Quyết định)"]
        Axis2["Trục 2: People & Human Experiences<br>(Tiểu sử, Số phận, Ký ức)"]
        Axis1 <-->|"Tác động nhận thức 2 chiều"| Axis2
    end
```

| Mã quy tắc | Trục nội dung | Định nghĩa phạm vi | Nghĩa vụ biên tập bắt buộc |
| :--- | :--- | :--- | :--- |
| `[AXIS-MIL]` | **Military History & Operations**<br>*(Lịch sử Quân sự & Tác chiến)* | Trận đánh, chiến dịch, tình báo, chiến thuật, quyết định chỉ huy, hậu cần và diễn biến chiến trường. | **[BẮT BUỘC] Phải thể hiện yếu tố con người:** Người xem không chỉ hiểu diễn biến bàn cờ mà phải thấu hiểu áp lực sinh tử của người lính và cái giá phải trả của quyết định chỉ huy. |
| `[AXIS-HUM]` | **People & Human Experiences**<br>*(Con người & Số phận Chiến tranh)* | Tiểu sử, người lính, dân thường, tù nhân, gia đình, lựa chọn cá nhân, mất mát và ký ức hậu chiến. | **[BẮT BUỘC] Phải làm rõ bối cảnh lịch sử - quân sự:** Người xem hiểu số phận cá nhân không chỉ do lựa chọn riêng định đoạt mà chịu sự chi phối của cơ chế lịch sử chiến tranh. |

### 3.2. Bộ 5 Câu hỏi Biên tập Trục Human `[HUM-SCHEMA]`
Mọi kịch bản trục Con người / Tiểu sử bắt buộc phải trả lời tối thiểu 3 trong 5 câu hỏi sau:
1. `Circumstance`: Điều kiện và cơ chế lịch sử cụ thể nào đã đặt nhân vật vào tình thế đó?
2. `Choice`: Nhân vật thực sự có những lựa chọn nào? Giới hạn nhận thức và thực tế của họ là gì?
3. `Agency`: Họ đã nỗ lực tác động đến hoàn cảnh của mình tới mức độ nào?
4. `Consequence`: Những lựa chọn và biến cố đó đã làm thay đổi cuộc đời họ và những người xung quanh ra sao?
5. `Memory`: Gia đình, cộng đồng và lịch sử nhớ về họ như thế nào? Ký ức ấy có điểm gì mâu thuẫn với hồ sơ lưu trữ chính thức?

- `[RULE-COMPLEX]` **[BẮT BUỘC] Tôn trọng tính phức tạp của con người:** Nhân vật lịch sử không được miêu tả như biểu tượng hoàn hảo hay nạn nhân bất lực. Bắt buộc phản ánh trung thực những mâu thuẫn, sai lầm, giới hạn và góc khuất đời thường của họ.

---

## 4. Phân kỳ Lịch sử & Phạm vi Kênh (Scope Boundaries)

| Mã phạm vi | Giai đoạn lịch sử | Trạng thái xử lý | Ràng buộc biên tập |
| :--- | :--- | :--- | :--- |
| `[SCOPE-MAIN]` | **1955 – 1975**<br>*(Chiến tranh Việt Nam)* | **Phạm vi trọng tâm chính** | Áp dụng đầy đủ toàn bộ quy chuẩn của Tầng 0A và 0B. |
| `[SCOPE-PRE]` | **1945 – 1954**<br>*(Kháng chiến chống Pháp & Bối cảnh)* | **Nội dung tiền đề / Cội nguồn** | **[BẮT BUỘC]** Phải ghi rõ trong kịch bản và giới thiệu đầu phim: đây là *nội dung tiền đề dẫn tới cuộc chiến*, không để khán giả quốc tế hiểu lầm. Mọi ví dụ trong tài liệu chỉ mang tính minh họa phương pháp. |
| `[SCOPE-OUT]` | Ngoài các giai đoạn trên | **Ngoài phạm vi** | **[NGHIÊM CẤM]** Không đưa vào sản xuất nếu không có quyết định phê duyệt riêng của Owner. |

---

## 5. Đối tượng Khán giả Mục tiêu (Target Audience Profile)

| Nhóm khán giả | Đặc điểm nhận diện | Kỳ vọng trải nghiệm cốt lõi |
| :--- | :--- | :--- |
| **Khán giả cốt lõi**<br>*(Core Audience)* | Người nghiên cứu lịch sử quân sự, cựu binh, học giả quốc tế và độc giả tìm kiếm tính chính xác cao độ của tư liệu thực địa. | Đối chiếu tài liệu độc lập; không định kiến; tính minh bạch về nguồn và tọa độ; hiểu sâu sắc diễn biến và cơ chế lịch sử. |
| **Khán giả mở rộng**<br>*(Extended Audience)* | Công chúng trong nước và quốc tế quan tâm tới thân phận con người, tiểu sử nhân vật, lịch sử xã hội và ký ức chiến tranh. | Xúc động tự nhiên trước số phận có thật; kết nối cảm xúc điềm tĩnh; không bị dẫn dụ bởi thủ pháp kịch tính hóa giả tạo. |

---

## 6. Bảy Lằn ranh Đỏ Bất biến (The 7 Red Lines)

### `[RED-01]` Sự thật Lịch sử, Bằng chứng & Mức độ Bất định (Evidence & Uncertainty)
- **Quy tắc kiểm chứng:** Đối chiếu nguồn căn cứ trên **tính độc lập, nguồn gốc phát sinh, phương pháp thu thập và khả năng kiểm chứng chéo**; không tính theo số lượng hình thức hoặc quốc tịch của nguồn.
- **Phân định 4 cấp độ tư liệu:**
  1. *Sự kiện được xác nhận (Confirmed Fact):* Bằng chứng lưu trữ độc lập hoặc hiện vật vật lý chứng minh đồng nhất.
  2. *Lời chứng / hồi ức (Testimony):* Thể hiện đúng vị thế là trải nghiệm chủ quan của nhân chứng, không biến thành chân lý tuyệt đối.
  3. *Diễn giải học thuật (Interpretation):* Nêu rõ chủ thể đưa ra nhận định, không đánh đồng với sự kiện đã được chứng minh.
  4. *Hình ảnh / kịch bản tái dựng (Reconstruction):* Phải minh bạch là hình thức phục dựng minh họa.
- **Xử lý bất định:** **[BẮT BUỘC]** Khi các nguồn đáng tin cậy mâu thuẫn nhau hoặc tư liệu chưa đủ, kịch bản phải công khai mức độ bất định và trình bày các luồng giả thuyết, **[NGHIÊM CẤM]** ép buộc một kết luận duy nhất.

### `[RED-02]` Không Tuyên truyền & Không Áp đặt Phán xét Đạo đức Giản đơn
- **[NGHIÊM CẤM]** Biến lịch sử thành câu chuyện tuyên truyền một chiều hoặc chia phe thiện – ác giản đơn.
- **Phân định ranh giới đánh giá:**
  - *Phán xét thay cho bằng chứng:* **[NGHIÊM CẤM]**.
  - *Quy chụp bản chất thiện/ác cho một dân tộc, quân đội hay tập thể:* **[NGHIÊM CẤM]**.
  - *Đánh giá hành vi và quyết định lịch sử:* **[ĐƯỢC PHÉP KHI]** Có bằng chứng xác thực, tiêu chuẩn đánh giá được công khai minh bạch và bối cảnh lịch sử được trình bày đầy đủ.

### `[RED-03]` Tôn trọng Phẩm giá Con người (Human Dignity) & Cấm Bịa đặt Tâm lý
- **[NGHIÊM CẤM] Khai thác đau thương (Trauma Exploitation):** Tuyệt đối không dùng cái chết, thương tích hoặc sự đau khổ cá nhân làm công cụ giật gân, câu view. Không giản lược con người thành con số thương vong vô danh.
- **[NGHIÊM CẤM] Suy diễn nội tâm nhân vật:** Không được tự ý bịa đặt cảm xúc nhân vật (ví dụ: *"ông cảm thấy tuyệt vọng"*, *"anh biết mình sẽ chết"*) nếu không có nhật ký, thư từ hoặc lời chứng xác thực. Cảm xúc phải toát ra từ hoàn cảnh và hành động thực tế.

### `[RED-04]` Chính trực Tư liệu Hình ảnh (Visual Integrity)
- **[NGHIÊM CẤM] Tuyệt đối không sử dụng công cụ tạo sinh (AI)** để vẽ giả mạo ảnh tư liệu lịch sử, tài liệu lưu trữ hoặc chân dung nhân vật.
- **Phân loại 7 nhóm tư liệu bắt buộc:**

| Nhóm | Loại tư liệu | Định nghĩa & Ràng buộc hiển thị | Hành vi bị cấm |
| :---: | :--- | :--- | :--- |
| **T1** | *Archival Evidence* | Ảnh/phim ghi nhận trực tiếp tại sự kiện và thời điểm đang kể. | Cấm gán nhầm sự kiện hoặc thời điểm. |
| **T2** | *Archival Illustration* | Ảnh/phim có thật cùng thời kỳ nhưng không phải sự kiện đang kể. **Bắt buộc ghi rõ nhãn "Ảnh minh họa".** | **[NGHIÊM CẤM]** Để cách dựng khiến người xem hiểu lầm là bằng chứng trực tiếp. |
| **T3** | *Reconstructed Maps* | Bản đồ, sơ đồ được dựng lại từ tọa độ nghiên cứu. | Cấm bịa đặt đường biên giới hoặc tọa độ. |
| **T4** | *Movement Animations* | Hoạt họa đường di chuyển của tàu thuyền, máy bay. | Cấm phóng đại sai lệch tốc độ hoặc vị trí tác chiến. |
| **T5** | *Contemporary Footage* | Cảnh quay thực địa di tích ngày nay. | Cấm giả làm tư liệu lịch sử thời chiến. |
| **T6** | *Restored Material* | Ảnh/phim lưu trữ được tô màu, khử nhiễu số. **Bắt buộc ghi chú "Đã qua phục chế số".** | Cấm đánh lừa người xem là bản màu nguyên gốc. |
| **T7** | *Designed Sound* | Âm thanh thiết kế phục vụ không gian phim. | Cấm giả mạo là âm thanh hiện trường nếu không phải bản thu gốc. |

### `[RED-05]` Đính chính & Trách nhiệm sau Phát hành (Correction & Accountability)
- `[ACT-CORRECT]` **[BẮT BUỘC]** Khi phát hiện thông tin sai, trích dẫn thiếu chính xác hoặc hình ảnh gây hiểu lầm sau khi video đã công chiếu, kênh phải:
  1. Đánh giá mức độ ảnh hưởng của sai sót.
  2. Thực hiện đính chính công khai (ghim bình luận, sửa mô tả, bổ sung chú thích hoặc biên tập lại bản video nếu sai sót nghiêm trọng).
  3. Cập nhật hồ sơ lưu trữ nội bộ (`Sources.md`, `DECISIONS.md`).
- **[NGHIÊM CẤM]** Âm thầm che giấu sai sót hoặc giữ nguyên nội dung sai lệch chỉ vì video đã phát hành.

### `[RED-06]` Tôn trọng Quyền Sáng tạo của Đạo diễn trên Quy trình 8 Tầng
- Tầng 1 (`01_EDITORIAL_DIRECTION.md`) xác định trục nội dung và ranh giới đề tài.
- Tầng 3 (`03_DIRECTOR_BLUEPRINT.md`) toàn quyền quyết định cấu trúc kể chuyện, nhịp điệu và ngôn ngữ nghe nhìn phù hợp với câu chuyện (từ nhịp căng thẳng chiến dịch đến nhịp trầm lắng suy tưởng).
- Các khâu sau có trách nhiệm hiện thực hóa với sự chuẩn xác cao nhất, không áp đặt công thức khuôn mẫu cứng nhắc lên đạo diễn.

### `[RED-07]` Ba Cổng Phê duyệt của Owner (Human Gates) — Cấu trúc Hai Lớp

| Cổng | Lớp 1: Tiêu chuẩn Chung (Common QC) | Lớp 2A: Tiêu chuẩn Phim Tác chiến (*Military*) | Lớp 2B: Tiêu chuẩn Phim Con người (*Human*) |
| :--- | :--- | :--- | :--- |
| 🔴 **Gate 1: Blueprint**<br>(`03_DIRECTOR_BLUEPRINT.md`) | - Xác định rõ Câu hỏi trung tâm và Luận điểm lịch sử.<br>- Trả lời: *Bộ phim giúp khán giả hiểu thêm điều gì mới về chiến tranh?*<br>- Phân định rõ điều đã biết, điều còn tranh luận và điều chưa thể kết luận.<br>- Đạt tiêu chí lưu trữ thư viện của kênh. | Bản đồ địa lý chuẩn xác, các bên tham chiến rõ ràng, áp lực chiến trường chân thực. | Mạch đời nhân vật, bước ngoặt số phận, áp dụng bộ 5 câu hỏi `[HUM-SCHEMA]`. |
| 🔴 **Gate 2: Script & Storyboard**<br>(`05_SCRIPT.md`, `06_VISUAL_STORYBOARD.md`) | - **Visual Integrity:** Phân định rõ tư liệu chứng minh vs minh họa theo `[RED-04]`.<br>- Phân biệt minh bạch sự kiện vs diễn giải.<br>- Kiểm tra bản quyền và nguồn gốc 100% tư liệu. | Chính xác thuật ngữ quân sự, mốc thời gian, tọa độ, hải đồ và khí tài. | Chính xác tiểu sử; tâm lý nhân vật hoàn toàn có căn cứ tư liệu (không suy diễn). |
| 🔴 **Gate 3: Final QC**<br>(`08_FINAL_QC.md`) | - Không có kết luận vượt quá bằng chứng.<br>- Không có hình ảnh gây hiểu lầm nguồn gốc/thời điểm.<br>- Không có trích dẫn cắt xén ngữ cảnh.<br>- Thể hiện đúng mức các điểm bất định.<br>- Tính mạch lạc và chuẩn mực phụ đề. | Diễn biến tác chiến khúc chiết, bản đồ trực quan, không sai đơn vị/địa danh. | Mạch phim tự nhiên, giàu sức gợi suy ngẫm, không rơi vào bi kịch hóa rẻ tiền. |

---

## 7. Quy chuẩn Nền tảng & Mô hình Phát hành (Platform Rules)

| Mã quy tắc | Nền tảng / Khía cạnh | Ràng buộc kỹ thuật & Biên tập | Hành vi bị cấm |
| :--- | :--- | :--- | :--- |
| `[PLAT-YT]` | **YouTube Long-form (Chủ lực)** | Định dạng 16:9 chất lượng cao. Khung thời lượng tham chiếu là `15–25 phút`. Thời lượng thực tế do yêu cầu biên tập quyết định. Mốc 8.000 giờ xem là KPI nội bộ phục vụ tự chủ tài chính. | **[NGHIÊM CẤM]** Kéo dài thời lượng giả tạo hoặc cắt xén câu chuyện chỉ để đạt chỉ tiêu số phút. |
| `[PLAT-SHORTS]` | **YouTube Shorts** | Định dạng dọc 9:16. Phục vụ phễu khám phá khán giả và dẫn dắt người xem về tác phẩm dài. | Cấm đưa thông tin giật gân, thiếu kiểm chứng trên Shorts. |
| `[PLAT-REELS]` | **Facebook Reels** | Nền tảng phân phối bổ trợ. | Không dùng định dạng Reels để chi phối cấu trúc biên tập của bản phim gốc. |
| `[PLAT-ETHICS]` | **Chính sách Bạo lực & Nhạy cảm** | Tuân thủ chính sách YouTube: không quay cận cảnh thi thể, không máu me kinh dị, làm mờ đúng chuẩn các vết thương chiến tranh. | Cấm vi phạm chính sách cộng đồng và an toàn nội dung của nền tảng. |
| `[PLAT-RETENTION]` | **Nguyên tắc Giữ chân & Hài lòng của Khán giả** | Giữ chân là chỉ số cần đo (Intro, đường cong giữ chân), nhưng mục tiêu là sự hài lòng của người xem, không phải mọi giây xem ([S-2](../Research/S2_editorial-philosophy-review.md)). | **[NGHIÊM CẤM] Hy sinh tính chính xác lịch sử, ngữ cảnh hoặc sự thật để tối ưu retention hay CTR.** |

---

## 8. Bảng Kiểm Định Kỳ Nhị phân (Binary Self-Check Checklist)
Trước khi trình duyệt bất kỳ sản phẩm nào, người phụ trách bắt buộc phải tự kiểm tra 10 câu hỏi nhị phân (chỉ có PASS hoặc FAIL):

- [ ] 1. Tác phẩm có phục tùng Tuyên ngôn biên tập và Nguyên tắc bao trùm `[INV-01]` không?
- [ ] 2. Nếu là phim Tác chiến (`[AXIS-MIL]`), yếu tố con người và áp lực sinh tử đã được thể hiện rõ chưa?
- [ ] 3. Nếu là phim Con người (`[AXIS-HUM]`), bối cảnh lịch sử - quân sự và bộ 5 câu hỏi `[HUM-SCHEMA]` đã được trả lời chưa?
- [ ] 4. Có hiện tượng phân chia thiện - ác giản đơn hoặc phán xét thay cho bằng chứng vi phạm `[RED-02]` không?
- [ ] 5. Mọi khẳng định nội tâm nhân vật có thư từ, nhật ký hoặc lời chứng xác thực đi kèm theo `[RED-03]` không?
- [ ] 6. Toàn bộ hình ảnh minh họa có được dán nhãn rõ ràng, không gây nhầm lẫn là bằng chứng trực tiếp theo `[RED-04]` không?
- [ ] 7. Có sử dụng hình ảnh do AI tạo sinh giả mạo tư liệu lịch sử không? (Nếu có: FAIL ngay lập tức).
- [ ] 8. Các điểm tư liệu mâu thuẫn hoặc chưa rõ đã được thể hiện mức độ bất định minh bạch theo `[RED-01]` chưa?
- [ ] 9. Đã phân định rõ nội dung tiền đề nếu đề tài thuộc giai đoạn 1945–1954 theo `[SCOPE-PRE]` chưa?
- [ ] 10. Tác phẩm có giữ vững sự thật lịch sử, không hy sinh tính chính xác để câu kéo retention hay CTR theo `[PLAT-RETENTION]` không?
