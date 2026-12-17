# Tầng 0A — Tôn chỉ Kênh & Lằn ranh Đỏ của Ngách (Niche Charter & Red Lines)

- **Mã ngách:** `AMN-13`
- **Tên ngách:** Where They Stood: Vietnam War (`vietnam-war-vietnamese-eyes`)
- **Ngày ban hành:** 2026-11-19 (Ghi đè đồng bộ chuẩn hệ thống `V3` ngày 2026-11-25, cập nhật `D-189` ngày 2026-11-29, `D-215` & `SRC-586`/`SRC-587`/`SRC-588` ngày 2026-12-12, `D-217` ngày 2026-12-14, `SRC-640`/`SRC-641` ngày 2026-12-17 (cầu nối Short → Long, đọc số đo sớm), căn cứ [D-141](../../../Decisions/D-141_three-process-8-layer-documentary-system.md), [D-142](../../../Decisions/D-142_amn13-two-content-axes-military-and-human-stories.md), [D-151](../../../Decisions/D-151_amn13-editorial-philosophy-option-a-and-dramatic-voice.md), [D-153](../../../Decisions/D-153_amn13-separate-vietnamese-comic-channel.md), [D-215](../../../Decisions/D-215_amn13-four-pillars-entertainment-philosophy-and-10-video-test-series.md), [D-217](../../../Decisions/D-217_amn13-dark-cinematic-baseline-and-anti-container-principles.md))
- **Cơ chế ràng buộc:** Luật tối cao của ngách `AMN-13`; mọi hồ sơ, kịch bản và bản dựng ở `WORKFLOW_01` đến `WORKFLOW_08` phải tuyệt đối tuân thủ.
- **Hồ sơ gốc kênh & Chuẩn thị giác:** [`../Channel/README.md`](../Channel/README.md) (`CH-1` đến `CH-12`, `AX-1` đến `AX-10`) · [`../Channel/Best-Practice-Visuals/README.md`](../Channel/Best-Practice-Visuals/README.md) (`BP-01..BP-05`, chuẩn Dark Cinematic & Anti-Container theo `D-217`) · Kênh Việt: [`../Channel-vi/README.md`](../Channel-vi/README.md)

## 0. Khối Biến Ràng buộc Hệ thống (Layer 0 Workflow Binding Block)
| Biến chuẩn hóa (`Layer 0 Key`) | Giá trị Khai báo cho Ngách `AMN-13` | Tầng Sử dụng Chính |
| :--- | :--- | :--- |
| **`TARGET_AUDIENCE`** | **Bắt buộc khóa đúng 1 Track cho từng biến thể đang sản xuất:**<br>• `Track EN (Channel/)`: `International-EN` (khán giả quốc tế/Mỹ; bắt buộc giải mã tối đa `3` vùng địa lý & 5 cầu nối văn hóa theo `[ED-PRIN-06]`).<br>• `Track VI (Channel-vi/)`: `Domestic-VN` (khán giả Việt Nam; bỏ giải thích địa danh/văn hóa phổ thông trong nước, tập trung góc khuất hồ sơ & số phận con người theo [D-153](../../../Decisions/D-153_amn13-separate-vietnamese-comic-channel.md)). | Tầng 1, 3, 5, 7, 8 (`AUDIENCE-CALIBRATION`) |
| **`VOICE_PERSONA`** | **Áp dụng đúng Persona theo Trụ cột (`D-215`, `SRC-586`):**<br>• *Trụ cột 02–04 (Battle Timeline, Analysis, Memory):* **Restrained, Grounded & Dignified** — điềm tĩnh, dẫn dắt qua hồ sơ thực địa, tôn trọng sự thật, không bi lụy hóa hay lên gân tuyên truyền.<br>• *Trụ cột 01 (Military Encyclopedia):* **Observation-led Discovery & Illustrated Curiosity** — tò mò, am hiểu, tinh mắt, trò chuyện tự nhiên, hóm hỉnh tiết chế trước chi tiết thiết kế/kỹ thuật (tuyệt đối không đùa cợt thương vong/bạo lực). Tách biệt khẩu ngữ đọc với chữ trên màn hình (`03_STYLE_GUIDE.md` §4). | Tầng 3, 5, 7, 8 |
| **`SCOPE_BOUNDARIES`** | `[SCOPE-MAIN]`: `1955–1975` (Chiến tranh Việt Nam); `[SCOPE-PRE]`: `1945–1954` (chỉ làm tiền đề nhân quả trực tiếp); `[SCOPE-POST]`: `Sau 1975` (cho phép dùng cho chiều ký ức hậu chiến `Memory`, đối chiếu/giải mật hồ sơ, cảnh thực địa `T6-CONTEMPORARY`, và trụ cột *Collective Memory, Historical Education & Post-War Lessons* neo trực tiếp vào cuộc chiến `1954–1975` theo [D-189](../../../Decisions/D-189_amn13-memory-scope-and-evidentiary-vs-illustrative-t8.md)); `[SCOPE-OUT]`: ngoài các phạm vi trên (ví dụ đề tài chiến tranh các nước khác, cấm nếu thiếu phê duyệt riêng của Owner). | Tầng 0, 1, 2, 7 (`SCOPE-BINDING`) |
| **`DUAL_AXIS_DEFINITION`** | `Macro Axis` (`[AXIS-MIL]` Military History & Operations) ↔ `Micro Axis` (`[AXIS-HUM]` People & Human Experiences, áp dụng đủ 5 chiều `[HUM-SCHEMA]` hoặc Collective Human Anchor khi khuyết cá nhân `U-n`). | Tầng 3, 4, 7 (`DUAL-AXIS`) |
| **`NICHE_HANDOFF_OVERRIDES`** | • **Dùng chung cốt lõi:** `02_SOURCE_DOSSIER.md` (`F/I/H/U`, `SF-n`), bàn giao bản sao nguồn chính tại `sources/` + `sources/README.md` (`02_EVIDENCE_RULES.md` §3.1), đối xứng nguồn Việt–quốc tế (`[ED-PRIN-05]`).<br>• **Rẽ nhánh theo Track:** `Track EN (Channel/)` mặc định chạy tư liệu `T1–T6` (**cấm `T7`**), chỉ dùng `T8-ILLUSTRATIVE-RECONSTRUCTION` ở hai ngoại lệ đã duyệt: (1) minh họa phi-chứng-cứ thuộc tập [D-189](../../../Decisions/D-189_amn13-memory-scope-and-evidentiary-vs-illustrative-t8.md) (`"Illustrative reconstruction"`), và (2) ảnh màu phục dựng kỹ thuật *Illustrated Field Guide* cho **Trụ cột 01 (*Military Encyclopedia*)** trong series [D-215](../../../Decisions/D-215_amn13-four-pillars-entertainment-philosophy-and-10-video-test-series.md) theo [`Q-044` / `SRC-585`](../Sources.md) (`"Technical reconstruction"`, `D-184`), luôn tách rạch ròi `Evidence Layer` (`T1/T3/T4/T6`) vs. `Visual Layer` (`T8`), thẻ `Selected Sources` + `Episode-Research-Notes.md` công khai và `60–90 s` continuous moving preview tại `QG-6` (bản dài). `Track VI (Channel-vi/)` dùng lại kho dữ kiện/`images/`/`SFX`/`BGM` của bản EN (hoặc mở đề tài VI độc lập từ Tầng 1–3 khi làm riêng), chuyển thể/tinh chỉnh khẩu ngữ `Domestic-VN`, lấy `images/` (`VA-nn`) làm tham chiếu ưu tiên ([D-184](../../../Decisions/D-184_ced01-master-look-disclosure-and-phase2-handoff.md)) và dựng phân cảnh theo `CED-01` (`24 fps` có phạm vi theo [D-183](../../../Decisions/D-183_ced01-t8-profile-and-frame-rate.md)) với `T8-ILLUSTRATIVE-RECONSTRUCTION` + nhãn gọn cố định `"Minh họa tái hiện"` (`panel: false`, `edge: 0.0`). | Tầng 1, 2, 3, 5, 6, 7, 8 (`NICHE-HANDOFF`) |

---

## 1. Cơ chế Ràng buộc & Thứ tự Ưu tiên (Precedence Engine)

| Cấp | Văn bản | Vai trò & Hiệu lực |
| :---: | :--- | :--- |
| **1** | **Hiến pháp kho (`.agents/rules/constitution.md`, `[RED-*]`)** | Luật tối cao của toàn dự án. Không chỉ thị nào được phép vượt quyền. |
| **2** | **Chuẩn dự án (`D-160`, `D-161`, `QUALITY_GATES_QG0_TO_QG8.md`)** | Chuẩn biên tập, bằng chứng và cổng kiểm định thống nhất toàn dự án. |
| **3** | **Tầng 0A — Niche Charter (`00_PROJECT_CONSTITUTION.md`)** | Luật tối cao về bản sắc & phạm vi của ngách `AMN-13`. |
| **4** | **Tầng 0B–0D — Editorial, Evidence & Style Guide** | Quy chuẩn biên tập (`Narrative Engine`), chứng cứ (`F/I/H/U`, `SF-n`, `Spoken Alias`), `T1–T7` và diện mạo nghe nhìn. |
| **5** | **Quy trình tầng hiện tại (`WORKFLOW_01`..`WORKFLOW_08`) & Hồ sơ tác phẩm** | Quy tắc thao tác từng tầng và hồ sơ từng tập/biến thể. |

- `[PREC-01]` **[BẮT BUỘC]** Mọi tài liệu và quyết định sản xuất từ Tầng 1 đến Tầng 8 phải tuân thủ tuyệt đối Tầng 0.
- `[PREC-02]` **[CƠ CHẾ NGOẠI LỆ]** Khi phát sinh xung đột giữa yêu cầu thực tế và quy chuẩn Tầng 0, người phụ trách **bắt buộc lập Decision Record trình Owner phê duyệt**. Nghiêm cấm tự ý phá vỡ hoặc âm thầm hạ chuẩn.

---

## 2. Tuyên ngôn Biên tập & Nguyên tắc Phương pháp luận Bao trùm

### 2.1. Tuyên ngôn Cốt lõi
- **Khẩu hiệu sứ mệnh:**
  > *"The Vietnam War, told from where they stood."*
- **Triết lý biên tập mở rộng ([D-215](../../../Decisions/D-215_amn13-four-pillars-entertainment-philosophy-and-10-video-test-series.md)):**
  > **"Military History as Entertainment, Discovery and Understanding."**
  > *(Không bắt buộc mọi video mang luận đề triết học nặng hay nghịch lý; giải trí qua sự đa dạng khí tài, bản đồ diễn biến và khám phá lịch sử có căn cứ đều thuộc bản sắc kênh.)*
- **Tuyên ngôn biên tập gốc ([D-142](../../../Decisions/D-142_amn13-two-content-axes-military-and-human-stories.md)):**
  > *"We tell the story of the war, and the stories of the people who lived through it.*
  > *We examine military operations, decisions, and consequences, while also exploring the lives, choices, and experiences of the people caught within the conflict.*
  > *Both are essential to understanding the war."*

### 2.2. Nguyên tắc Phương pháp luận Bao trùm `[INV-01]` & Lời hứa Người xem `[INV-02]`
- **`[INV-01]`:** *"We do not simplify the war to make it easier to judge. We examine the circumstances, decisions, experiences, and consequences that shaped it — and remain honest about what the evidence can and cannot tell us."*
- **`[INV-02]` ([D-151](../../../Decisions/D-151_amn13-editorial-philosophy-option-a-and-dramatic-voice.md), [D-166](../../../Decisions/D-166_amn13-cinematic-creative-direction.md), [D-215](../../../Decisions/D-215_amn13-four-pillars-entertainment-philosophy-and-10-video-test-series.md)):** Mỗi phim đáp một câu hỏi lịch sử hoặc khơi mở một khám phá có căn cứ, kể bằng ngôn ngữ thị giác và nhịp kể YouTube đúng bản chất trụ cột của *Where They Stood* ([D-167](../../../Decisions/D-167_amn13-investigative-cinematic-identity.md), [CH-7](../Channel/Editorial-and-Trust.md#12-ch-7--lưỡi-dao-biên-tập--hai-hệ-thống-kể-chuyện)): điều tra lịch sử điện ảnh (Trụ cột 02–04) hoặc *Observation-led Discovery / Illustrated Field Guide* (Trụ cột 01), không ép mọi phim vào cùng một nghịch lý hay luận đề triết học.

### 2.3. Ma trận Phân định Chủ thể và Phương pháp Tiếp cận
| Thành tố | Bản chất | Ràng buộc biên tập | Hành vi bị cấm |
| :--- | :--- | :--- | :--- |
| **Vietnamese Eyes**<br>*(Chủ thể kể chuyện)* | Điểm xuất phát từ thực địa Việt Nam; khai thác nguồn tư liệu lưu trữ, nhân chứng và bối cảnh tại chỗ. | Bắt buộc đối chiếu tư liệu thực địa Việt Nam với hồ sơ quốc tế; phục hồi góc nhìn bị truyền thông phương Tây bỏ qua. | **[NGHIÊM CẤM]** Tuyên truyền một chiều hoặc biến kênh thành nơi kể chuyện thiên lệch. |
| **Where They Stood**<br>*(Phương pháp tiếp cận)* | Đặt người xem vào đúng vị trí và hoàn cảnh của người trong cuộc tại thời điểm sự kiện xảy ra. | Tái dựng hoàn cảnh các bên tham gia (Việt Nam, Mỹ, các lực lượng liên quan, cựu binh, dân thường). | **[NGHIÊM CẤM]** Dùng góc nhìn hậu chiến để phán xét người trong cuộc khi họ chưa biết kết cục lịch sử. |

---

## 3. Khung Hai Trục Nội dung & Bốn Trụ cột Triển khai (`D-142`, `D-215`)

Hai trục nội dung (`[AXIS-MIL]` và `[AXIS-HUM]`) được vận hành linh hoạt qua **4 Trụ cột Nội dung** ([D-215](../../../Decisions/D-215_amn13-four-pillars-entertainment-philosophy-and-10-video-test-series.md)): **01 · Military Encyclopedia** (khí tài, quân trang, không quân, xe cộ, quân phục — kéo khán giả mới), **02 · Battle Encyclopedia & Timeline** (diễn biến trận đánh/chiến dịch và bản đồ), **03 · The Art of War / Military Analysis** (chiến lược, hậu cần, học thuyết, quyết định chỉ huy), và **04 · Memory & Philosophy** (ký ức chiến tranh, giáo dục, triết lý — có thể mở `[SCOPE-POST]` theo [D-189](../../../Decisions/D-189_amn13-memory-scope-and-evidentiary-vs-illustrative-t8.md)). Không bắt buộc mọi tập phải ép đủ hai trục theo tỷ lệ cố định nếu tập đó thuộc dạng *Encyclopedia* hoặc *Battle Timeline*, miễn giữ đúng chuẩn chứng cứ `F/I/H/U` và `[RED-01..07]`.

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
| `[AXIS-MIL]` | **Military History & Operations**<br>*(Lịch sử Quân sự & Tác chiến)* | Trận đánh, chiến dịch, khí tài, tình báo, chiến thuật, quyết định chỉ huy, hậu cần và diễn biến chiến trường. | **Bối cảnh con người thực chứng:** Phim chiến dịch/trận đánh làm rõ áp lực sinh tử và cái giá của quyết định chỉ huy. Phim *Military Encyclopedia* (Trụ cột 01) neo khí tài vào bàn tay thiết kế, công binh xưởng, thử nghiệm thực địa và phản hồi có hồ sơ của người lính — **không** ép kịch tính sinh tử cưỡng bức cho từng món trang bị. |
| `[AXIS-HUM]` | **People & Human Experiences**<br>*(Con người & Số phận Chiến tranh)* | Tiểu sử, người lính, dân thường, tù nhân, gia đình, lựa chọn cá nhân, mất mát và ký ức hậu chiến. | **[BẮT BUỘC] Phải làm rõ bối cảnh lịch sử - quân sự:** Số phận cá nhân gắn chặt với cơ chế lịch sử và chiến cuộc đương thời. |

### 3.2. Bộ 5 Câu hỏi Biên tập Trục Human `[HUM-SCHEMA]`
*(Hợp nhất chuẩn Tầng 3 `WORKFLOW_03`)* — Mọi kịch bản trục Con người / Tiểu sử bắt buộc rà soát **đủ cả 5 chiều** sau (chiều nào khuyết tư liệu phải ghi rõ `U-n` thay vì tự suy diễn; nếu khuyết hồ sơ cá nhân xuyên suốt, neo vào một **tập thể cư dân hoặc đơn vị có con số, địa điểm và biến cố định danh thật** thay cho nhân vật hư cấu):
1. `1. Circumstance & Role (Bối cảnh)`: Vị trí, điều kiện và cơ chế lịch sử nào đặt nhân vật/nhóm cư dân vào tình thế đó?
2. `2. Lived Event & Choice (Trải nghiệm & Lựa chọn)`: Biến cố trực tiếp họ đối mặt và những lựa chọn thực tế nằm trong giới hạn nhận thức lúc bấy giờ là gì?
3. `3. Agency & Action (Hành động chủ động)`: Họ đã quyết định và nỗ lực tác động đến hoàn cảnh của mình tới mức độ nào? *(Bắt buộc làm rõ để tránh biến nhân vật thành nạn nhân thụ động).*
4. `4. Cost & Consequence (Cái giá & Hệ quả)`: Lựa chọn và biến cố đó để lại tổn thất hay bước ngoặt gì cho họ và những người xung quanh?
5. `5. Direct Voice & Memory (Tiếng nói gốc & Ký ức)`: Lời chứng nguyên bản (`SF-n`) của họ là gì, và gia đình/cộng đồng/lịch sử nhớ về họ ra sao (kể cả điểm vênh với hồ sơ chính thức)?

- `[RULE-COMPLEX]` **[BẮT BUỘC]** Nhân vật lịch sử không được miêu tả như biểu tượng hoàn hảo hay nạn nhân bất lực; phải phản ánh trung thực mâu thuẫn, giới hạn và bối cảnh đời thường của họ.

---

## 4. Phân kỳ Lịch sử & Phạm vi Kênh (Scope Boundaries)

| Mã phạm vi | Giai đoạn lịch sử | Trạng thái xử lý | Ràng buộc biên tập |
| :--- | :--- | :--- | :--- |
| `[SCOPE-MAIN]` | **1955 – 1975**<br>*(Chiến tranh Việt Nam)* | **Phạm vi trọng tâm chính** | Áp dụng đầy đủ toàn bộ quy chuẩn của Tầng 0. |
| `[SCOPE-PRE]` | **1945 – 1954**<br>*(Kháng chiến chống Pháp & Bối cảnh)* | **Nội dung tiền đề / Cội nguồn** | **[BẮT BUỘC]** Ghi rõ đây là *nội dung tiền đề dẫn tới cuộc chiến*, không để khán giả quốc tế hiểu lầm. |
| `[SCOPE-POST]` | **Sau năm 1975**<br>*(Dư âm, Ký ức & Giáo dục Hậu chiến)* | **Nội dung kết nối / Trụ cột Ký ức (`Memory`)** | Cho phép dùng cho chiều `Direct Voice & Memory` của nhân vật, tiến trình đối chiếu/giải mật hồ sơ, cảnh quay di tích hiện tại (`T6-CONTEMPORARY`), và các tập thuộc trụ cột *Collective Memory, Historical Education & Post-War Lessons* neo trực tiếp vào cuộc chiến `1954–1975` ([D-189](../../../Decisions/D-189_amn13-memory-scope-and-evidentiary-vs-illustrative-t8.md)); tách bạch *Historical facts* vs. *Institutional interpretation* vs. *Individual memory*. Vẫn cấm đề tài kinh tế – xã hội thời bình không gắn với di sản cuộc chiến. |
| `[SCOPE-OUT]` | Ngoài các phạm vi trên *(gồm chiến tranh các nước khác)* | **Ngoài phạm vi** | **[NGHIÊM CẤM]** Không đưa vào sản xuất nếu thiếu quyết định phê duyệt riêng của Owner. |

---

## 5. Đối tượng Khán giả Mục tiêu (Target Audience Profile)

| Nhóm khán giả | Đặc điểm nhận diện | Kỳ vọng trải nghiệm cốt lõi |
| :--- | :--- | :--- |
| **Khán giả cốt lõi** | Người nghiên cứu lịch sử quân sự, cựu binh, độc giả tìm kiếm độ chính xác của tư liệu thực địa. | Đối chiếu tài liệu độc lập, minh bạch nguồn và tọa độ, hiểu rõ cơ chế lịch sử. |
| **Khán giả mở rộng** | Công chúng quốc tế (kênh EN) và trong nước (kênh VI `Channel-vi/`) quan tâm thân phận con người và lịch sử chiến tranh. | Câu chuyện có sức căng tự nhiên, vào đề sắc gọn, giải mã rõ bối cảnh, không bịa đặt tâm lý. |

---

## 6. Bảy Lằn ranh Đỏ Bất biến (The 7 Red Lines)

### `[RED-01]` Sự thật Lịch sử, Bằng chứng & Mức độ Bất định (Evidence & Uncertainty)
- Đối chiếu nguồn dựa trên **tính độc lập, xuất xứ phát sinh, phương pháp thu thập và khả năng kiểm chứng chéo**.
- Giữ nguyên **Level Freezing** (`F-n` / `I-n` / `H-n` / `U-n`): không nâng cấp giả thuyết hay lời kể đơn lẻ thành sự thật. Khi nguồn mâu thuẫn hoặc khuyết dữ kiện, công khai ranh giới bất định thay vì ép một kết luận duy nhất.

### `[RED-02]` Không Tuyên truyền & Không Áp đặt Phán xét Đạo đức Giản đơn
- **[NGHIÊM CẤM]** Biến lịch sử thành tuyên truyền một chiều, chia phe thiện – ác giản đơn, hoặc quy chụp bản chất cho một dân tộc/quân đội.
- Đánh giá quyết định lịch sử chỉ được phép khi có bằng chứng xác thực và bối cảnh đầy đủ.

### `[RED-03]` Tôn trọng Phẩm giá Con người & Cấm Bịa đặt Tâm lý
- **[NGHIÊM CẤM] Khai thác đau thương:** Không dùng cái chết, thương tích hay đau khổ cá nhân làm công cụ giật gân câu view.
- **[NGHIÊM CẤM] Suy diễn nội tâm nhân vật:** Tuyệt đối không tự bịa suy nghĩ hay cảm xúc (*"ông tuyệt vọng"*, *"anh biết mình sẽ chết"*) khi không có nhật ký, thư từ hoặc lời chứng gốc trong `Storytelling Fuel` (`SF-n`).

### `[RED-04]` Chính trực Tư liệu Hình ảnh (`T1`–`T8`, chuẩn V3 + `D-183`/`D-184`/`D-189`/`D-215`)
- **[NGHIÊM CẤM] Tuyệt đối không sử dụng AI tạo sinh** để vẽ giả mạo ảnh tư liệu lịch sử, văn kiện hoặc chân dung nhân vật làm bằng chứng (`T7-AI-SYNTH-PROHIBITED`). *(Nhánh `Channel-vi/` được dùng `T8-ILLUSTRATIVE-RECONSTRUCTION` theo `CED-01` ([D-183](../../../Decisions/D-183_ced01-t8-profile-and-frame-rate.md), [D-184](../../../Decisions/D-184_ced01-master-look-disclosure-and-phase2-handoff.md)), ưu tiên tham chiếu hiện vật `VA-nn` và gắn nhãn gọn `"Minh họa tái hiện"` `0.0s -> end`. Trên `Track EN`, chuẩn mặc định giữ `T1–T6`; hai ngoại lệ đã được Owner phê duyệt gồm: (1) [D-189](../../../Decisions/D-189_amn13-memory-scope-and-evidentiary-vs-illustrative-t8.md) cho tập *Memory* với nhãn `"Illustrative reconstruction"`, và (2) [Q-044 (`Closed 2026-12-12`)](../../../README.md#5-open-question-register) / [`SRC-585`](../Sources.md) cho phép **ảnh màu phục dựng kỹ thuật `T8`** gắn nhãn cố định `"Technical reconstruction"` (`D-184`: không fade, không khung nền lớn che ảnh) tại Trụ cột 01 (*Military Encyclopedia* thuộc series `D-215`), dựa trên hiện vật `VA-nn` và bản vẽ công vụ `DIA` có thật, tách bạch khỏi `Evidence Layer` (`T1/T3/T4/T6`) và tuyệt đối không sao chép ấn phẩm `C1`.)*
- **Ranh giới xử lý hình & phi thao tác (`SRC-586`, `SRC-588`):** Cắt khung (`crop`) hoặc tách nền (`noBG`) chỉ là xử lý trình bày, **không** đổi lớp chứng cứ `T1..T6` và không xóa nghĩa vụ ghi công/ShareAlike; không dùng ảnh bảo tàng hậu chiến, ảnh mẫu khác thế hệ (`M16A1` thay `AR-15`, `Huey` thay `H-21/Cobra`) hoặc tài liệu nhận diện sau chiến tranh (`DIA 1983`) như chứng cứ chiến trường cùng đơn vị/thời điểm; không dùng ảnh tháo rời linh kiện hay phóng to sơ đồ điều khiển/hướng dẫn vận hành vũ khí; **không** dùng *skeletal animation* và **không** hạ chất lượng hình ảnh chỉ để tái sử dụng tài sản hay tiết kiệm chi phí dựng.

| Mã chuẩn V3 | Loại tư liệu | Định nghĩa & Ràng buộc hiển thị | Hành vi bị cấm |
| :---: | :--- | :--- | :--- |
| **`T1-ARCHIVE`** | *Archival Evidence* | Ảnh/phim/văn kiện ghi nhận trực tiếp tại sự kiện và thời điểm đang kể. | Cấm gán nhầm sự kiện, địa bàn hoặc thời điểm. |
| **`T2-ILLUSTRATIVE`** | *Archival Illustration* | Ảnh/phim thật cùng thời kỳ nhưng khác địa điểm/sự kiện. **Bắt buộc ghi rõ nhãn minh họa theo ngôn ngữ phát hành.** | **[NGHIÊM CẤM]** Để người xem hiểu lầm là bằng chứng trực tiếp. |
| **`T3-RESTORED`** | *Restored Material* | Ảnh/phim lưu trữ được khử nhiễu, nâng độ phân giải hoặc tô màu. **Bắt buộc ghi `"Restored"` (EN) / `"Phục chế"` (VI).** | Cấm đánh lừa là bản màu/gốc nguyên thủy hoặc sửa chi tiết sự thật. |
| **`T4-EXPLANATORY`** | *Explanatory Visual & Maps* | Bản đồ (`map-journey`), sơ đồ dữ liệu, trục thời gian, hoặc đồ họa trích dẫn nguyên văn từ tài liệu thật (SGK, nhật ký, văn kiện) dựng từ nguồn đã kiểm chứng. | Cấm bịa đường biên giới, tọa độ hoặc tự bịa lời trích dẫn. |
| **`T5-RECONSTRUCTION`** | *Technical / 2D-3D Reconstruction* | Hoạt họa kỹ thuật 2D/3D tái hiện không gian, cơ chế, tuyến đường (hoặc tranh 2D Comic của `Channel-vi/`). | Cấm phóng đại sai lệch tốc độ/vị trí hoặc ngụy trang thành ảnh chụp thời chiến. |
| **`T6-CONTEMPORARY`** | *Contemporary Footage* | Cảnh quay thực địa di tích, bảo tàng ngày nay. **Bắt buộc ghi `"Contemporary footage"` (EN) / `"Hiện trường ngày nay"` (VI).** | Cấm giả làm tư liệu lịch sử thời chiến. |
| **`T7-AI-SYNTH-PROHIBITED`** | *Synthetic Archival Fake* | **CẤM TUYỆT ĐỐI:** Ảnh/chân dung/video/văn kiện AI tả thực giả dạng tư liệu lịch sử hoặc bằng chứng gốc. | Vi phạm kích hoạt `🔴 BLOCKED` ngay lập tức. |
| **`T8-ILLUSTRATIVE-RECONSTRUCTION`** | *Illustrative Reconstruction (`CED-01` / Field Guide `D-215`, non-evidentiary)* | Dùng ở `Channel-vi/` (`"Minh họa tái hiện"`) và chỉ dùng ở `Track EN` tại hai ngoại lệ đã duyệt: tập `D-189` (*Ligne-Claire*, `"Illustrative reconstruction"`) hoặc Trụ cột 01 `D-215` theo `Q-044`/`SRC-585` (*Field Guide* phục dựng kỹ thuật theo `VA-nn`/`DIA`, `"Technical reconstruction"`): không mang tính bằng chứng, nhãn cố định `0.0s -> end` (`D-184`). | Cấm dùng thay bằng chứng thật (`T1`/`T4`), cấm sao chép `C1` (*DK Books*/*Osprey*), cấm ngụy trang thành ảnh chụp thời chiến (`T7`). |

### `[RED-05]` Đính chính & Trách nhiệm sau Phát hành
- `[ACT-CORRECT]` **[BẮT BUỘC]** Khi phát hiện sai sót sau phát hành, phải đánh giá tác động, đính chính công khai (ghim bình luận, sửa mô tả, biên tập lại nếu nghiêm trọng) và ghi nhận vào `Sources.md` / `Corrections-and-Updates.md` / `DECISIONS.md`.

### `[RED-06]` Quyền Sáng tạo của Đạo diễn, Chất lượng Dựng & Không Mở Lại Cổng Cũ (`SRC-586`)
- Tầng 3 (`03_DIRECTOR_BLUEPRINT.md`) thiết kế trải nghiệm tối ưu mà không tự gò bó vì thiếu công cụ; mọi đề xuất thị giác từ Tầng 3 đến Tầng 8 phải đối chiếu [`../Channel/Best-Practice-Visuals/README.md`](../Channel/Best-Practice-Visuals/README.md) (`BP-01..BP-05`, [D-217](../../../Decisions/D-217_amn13-dark-cinematic-baseline-and-anti-container-principles.md)); các nhu cầu đồ họa mới được gắn cờ `[TECH-REQUEST]` (Tầng 3) và `[Asset Spec mới: <spec> | FALLBACK: <shot>]` (Tầng 6 — khớp parser của `storyboard_html.py` & `WORKFLOW_06`).
- **Tuyệt đối không hạ chuẩn chất lượng vì tái sử dụng tài sản hay chi phí dựng**, không ép giọng đọc/retime giọng vừa timecode thay vì chỉnh nhịp hình/timeline, và không dùng kết quả kiểm định của phiên bản cũ để chứng nhận cho bản sửa mới (`SRC-588`: mọi bản sửa kịch bản có thay đổi cửa sổ hoặc lời phải `DRAFT / REVALIDATE` qua đối chiếu dossier, `reverse-sync` Tầng 4 và bàn đọc `1x` trước khi khóa lại `QG-5`). Sau khi `HG-1` khóa theo phê duyệt của Owner thì đi thẳng quy trình 3 cổng `HG-1/HG-2/HG-3`.

### `[RED-07]` Ba Cổng Phê duyệt của Owner (Human Gates)
| Cổng | Lớp 1: Tiêu chuẩn Chung (Common QC) | Lớp 2A: Tác chiến (*Military*) | Lớp 2B: Con người (*Human*) |
| :--- | :--- | :--- | :--- |
| 🔴 **Gate 1 (`HG-1` · QG-3)** | Narrative Engine và Audience Contract rõ, đặt tò mò sớm, **chốt `1` Thumbnail chính + giữ phương án A/B**, nối `PACKAGING-LOCKED` với cửa mở, đồng bộ danh sách tài sản loại/có điều kiện xuyên mọi module, chọn motif, nhịp, payoff hình và âm theo đề tài, phân biệt bằng chứng và bất định. | Không gian, các bên, thiết kế khí tài (phi thao tác) và áp lực thực địa có căn cứ. | Hoàn cảnh, quyết định và hệ quả con người có căn cứ. |
| 🔴 **Gate 2 (`HG-2` · sau QG-7)** | Đạt phản biện độc lập 5 vai V3 (`0` Critical/Major), bản quyền `100%` thông qua, `preview/Sxx_preview.jpg` đầy đủ, moving preview `60–90 s` đạt (Long). | Chính xác thuật ngữ quân sự, mốc giờ, tọa độ, hải đồ và khí tài. | Chính xác tiểu sử; tâm lý hoàn toàn có căn cứ `SF-n` (không suy diễn). |
| 🔴 **Gate 3 (`HG-3` · QG-8)** | Hoàn tất kiểm probe tự động (`-14 LUFS`, `0` FLAG), `Publish-Pack.md` sạch mã nội bộ và **Owner tự kiểm trên điện thoại thật**. | Tác chiến khúc chiết, bản đồ động tự hiểu khi tắt tiếng, không sai đơn vị/địa danh. | Mạch phim giàu sức gợi, không rơi vào bi kịch hóa rẻ tiền. |

---

## 7. Quy chuẩn Nền tảng & Định dạng Phát hành (Platform & Format Rules)

| Mã quy tắc | Nền tảng / Khía cạnh | Ràng buộc Kỹ thuật & Biên tập (`V3`) | Hành vi bị cấm |
| :--- | :--- | :--- | :--- |
| `[PLAT-YT]` | **YouTube Long-form (Chủ lực)** | `16:9` (`1920×1080`), thời lượng tự nhiên theo nội dung và bằng chứng (`D-163`). Mốc 8.000 giờ xem là KPI nội bộ. Mốc `≥ 8 phút` dùng để xét mid-roll nếu phim tự nhiên đạt. | Cấm độn phim để đủ phút, cắt mất nội dung thiết yếu hoặc dựng slideshow tĩnh. |
| `[PLAT-SHORTS]` | **YouTube Shorts & Facebook Reels** | `9:16` (`1080×1920`), `60–130 s` theo định dạng ngách, vùng an toàn `top >= 12%`, `bottom >= 28%`, `right >= 15%`. Cửa mở cần rõ trên feed. | Cấm giật gân sai sự thật. |
| `[PLAT-ETHICS]` | **Chính sách Bạo lực & Nhạy cảm** | Không quay cận cảnh thi thể, máu me kinh dị; làm mờ đúng chuẩn vết thương chiến tranh. | Cấm vi phạm chính sách an toàn nội dung của nền tảng. |
| `[PLAT-RETENTION]` | **Đạo đức Giữ chân & Packaging** | Tiêu đề (tham khảo `≤ 55` ký tự Short / `< 60` ký tự Long) và Thumbnail phải được cửa mở đáp lại sớm và trung thực. Các mốc giữ chân ở [Tầng 0B §3.2](01_EDITORIAL_RULES.md) là tham khảo. Số đo 28 ngày đầu của kênh (`SRC-640`, [`Channel-Results.md`](../Channel-Results.md)) là tín hiệu sớm: cho tới khi có số ngày `28` của một số video cùng định dạng (`e.g.` `5`) thì mọi cách đóng gói mới chỉ là giả định (`A51`, `A52`; cầu nối là `A53`), đổi một biến mỗi lần, và sửa tiêu đề hoặc Thumbnail sau đăng không được coi là thử A/B ngẫu nhiên ([D-233](../../../Decisions/D-233_audience-first-packaging-system-standard.md)). | Cấm clickbait hoặc hy sinh tính chính xác lịch sử để câu view. |
| `[PLAT-FUNNEL]` | **Cầu nối Short → Long** | Theo bản đọc số liệu chưa đối chiếu ảnh Studio (`SRC-640`), Short mang `96,13 %` lượt xem trong `28` ngày đầu. Với **Short YouTube chưa đăng** mà đã có phim dài **cùng đề tài** công khai (cùng một vật hoặc cùng một sự kiện, không chỉ cùng trụ cột), `Publish-Pack.md` khai báo cầu nối: `Related video` trỏ tới phim dài đó, và một câu dẫn sang phim dài đặt cuối Đoạn 1 của bình luận ghim (Đoạn 1 vẫn kết bằng câu hỏi theo `AX-9`). Cầu nối là bắt buộc ở `AMN-13` (nâng từ mục tùy chọn `Related Video funnel` trong `packaging-and-hooks.md`); mẫu `publish-pack.md` chưa có ô riêng nên rule này được kiểm bằng câu 13 ở §8. Facebook Reels không có `Related video`: ghi `N/A`. Không thêm thời lượng hay lời kêu gọi xem phim dài vào thân Short. Hiệu quả là giả định `A53`. | Cấm hứa trong cầu nối điều phim dài không có; cấm bắt người xem rời Short bằng lời đọc trong thân video; cấm gắn cầu nối vào Short đã đăng khi chưa có owner duyệt (thay đổi công khai; [D-233](../../../Decisions/D-233_audience-first-packaging-system-standard.md) cấm sửa hàng loạt tập đã đăng). |

---

## 8. Bảng Kiểm Định Kỳ Nhị phân (Binary Self-Check Checklist)
Trước khi trình duyệt bất kỳ sản phẩm nào, kiểm tra 13 câu hỏi nhị phân (chỉ có PASS hoặc FAIL):

- [ ] 1. Tác phẩm có tuân thủ `[INV-01]` và `[INV-02]` (`Narrative Engine` rõ ràng, minh bạch phần đã biết vs tranh luận) và giữ đúng `VOICE_PERSONA` phù hợp trụ cột (`Observation-led Discovery` cho Trụ cột 01 hoặc `Restrained, Grounded & Dignified` cho Trụ cột 02–04, không bi lụy hóa / không lên gân tuyên truyền / không đùa cợt thương vong) không?
- [ ] 2. Nếu là phim Tác chiến (`[AXIS-MIL]`), bối cảnh con người thực chứng (áp lực sinh tử ở phim trận đánh, hoặc bàn tay thiết kế/sử dụng thực tế ở *Military Encyclopedia*) đã được thể hiện tự nhiên chưa?
- [ ] 3. Nếu là phim Con người (`[AXIS-HUM]`), đã rà soát đủ 5 chiều `[HUM-SCHEMA]` (gồm rõ `Agency & Action`; khuyết tư liệu ghi `U-n` hoặc neo tập thể định danh thật) chưa?
- [ ] 4. Có hiện tượng chia phe thiện – ác giản đơn hoặc phán xét thay cho bằng chứng vi phạm `[RED-02]` không?
- [ ] 5. Mọi cảm xúc nhân vật có căn cứ nguyên văn từ `Storytelling Fuel` (`SF-n`) theo `[RED-03]` không?
- [ ] 6. Toàn bộ hình ảnh `T1`–`T6` (và `T8-ILLUSTRATIVE-RECONSTRUCTION` nếu thuộc `Channel-vi/`, `D-189` hoặc Trụ cột 01 `D-215`/`Q-044`) có gắn đúng nhãn minh bạch, giữ nguyên tách bạch `noBG`/crop không đổi lớp chứng cứ, `0` vi phạm `T7-AI-SYNTH-PROHIBITED`, `0` *skeletal animation* và đúng ranh giới phi thao tác theo `[RED-04]` không?
- [ ] 7. Các điểm tư liệu mâu thuẫn/bất định có giữ nguyên `Level Freezing` theo `[RED-01]` không?
- [ ] 8. Các chi tiết `1945–1954` (`[SCOPE-PRE]`) và hậu chiến sau `1975` (`[SCOPE-POST]` chỉ cho `Memory`/giải mật/`T6`) có giữ đúng biên giới phạm vi không?
- [ ] 9. Đúng định dạng kỹ thuật và có nhịp hình, lời, khoảng lặng và đoạn kết phù hợp Blueprint đã duyệt?
- [ ] 10. Tiêu đề, Thumbnail và nhịp giữ chân có tuân thủ `[PLAT-RETENTION]`, không đánh đổi sự thật lịch sử để câu view không?
- [ ] 11. Tác phẩm đã khóa đúng **1 Track khán giả** (`Track EN` vs `Track VI Channel-vi/`) cho biến thể đang làm, tránh giải thích thừa cho khán giả Việt hoặc thiếu cầu nối cho khán giả quốc tế chưa?
- [ ] 12. Nếu là tập tiếp theo trong series (`Ep >= 2`), đã có Ma trận Chống trùng lặp (*Anti-Overlap Matrix*) và cầu nối ngữ cảnh đủ rõ cho người xem mới chưa?
- [ ] 13. Nếu là Short YouTube chưa đăng và đã có phim dài cùng đề tài công khai (cùng vật hoặc cùng sự kiện), `Publish-Pack.md` có khai báo cầu nối `Related video` và câu dẫn trong bình luận ghim theo `[PLAT-FUNNEL]` chưa (không có phim dài, hoặc là Reels, thì ghi `N/A`)?
