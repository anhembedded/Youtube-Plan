# 01 — Định hướng Biên tập (Editorial Direction)

<!-- SCHEMA: EDITORIAL_DIRECTION_V4 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, NICHE_NAME, DATE, STATUS -->
- **Video:** Ấp chiến lược: Có thể ép buộc con người trở nên tự do? (`strategic-hamlets-loyalty-by-fence`)
- **Ngách:** AMN-13 · Where They Stood: Vietnam War (Channel-vi)
- **Ngày lập:** 2026-12-02 <!-- FORMAT: YYYY-MM-DD -->
- **Quy chuẩn áp dụng:** [Luật ngách (Tầng 0)](../../rules/) · [Hồ sơ `Channel-vi/`](../../Channel-vi/README.md) · [Đề xuất ngoại lệ `[PREC-02]` (`D-197`)](../../../../Decisions/D-197_amn13-vi-philosophical-history-essay-strategic-hamlets.md).
- **Phân loại Series:** Standalone trên `Channel-vi/` *(đề tài độc lập theo thể loại **Philosophical History Essay**, khai thác kho dữ kiện đa phương của 3 tập Ấp Chiến lược `Track EN` theo một câu hỏi triết học chính trị hoàn toàn khác)*
- **Quản lý phiên bản & Phụ thuộc (`Versioning`):**
  - `ARTIFACT_VERSION:` `1.0`
  - `UPSTREAM_DEPENDENCIES:` `AMN-13 Layer 0 rules, Channel-vi/ Visual-Style-and-Workflow v2.0 (CED-01), Owner directive (SRC-540), D-197`
  - `UPSTREAM_VERSIONS:` `rules/00..02 v2026-11-25, Channel-vi v2.0 (2026-11-29)`
  - `LAST_VALIDATED:` `2026-12-02`
  - `GATE_STATUS:` 🟢 PASS (QG-1) <!-- ENUM: "🟡 Draft", "🟢 PASS (QG-1)", "🟡 CONDITIONAL PASS (QG-1)", "🟠 REVISE (QG-1)", "⏸️ HOLD (QG-1)", "🔄 PIVOT (QG-1)", "🔴 REJECT (QG-1)" -->
  - `PACKAGING_STATUS:` `PACKAGING-CANDIDATE`
  - `INVALIDATED_BY:` `None`
  - `REVALIDATION_REQUIRED:` `No`

---

## 1. Hợp đồng Khán giả & Bảy Câu hỏi Sàng lọc (`RULE-01-AUDIENCE-CONTRACT`, `RULE-01-NARRATIVE-ENGINE`)

### 1.1. Hợp đồng Khán giả (`Audience Contract` — truyền xuống Tầng 3, 4, 5)
<!-- REQUIRED: AUDIENCE_CONTRACT -->
| Trường (`Field`) | Khai báo cụ thể cho tập này |
| :--- | :--- |
| **`Target Audience` (từ Layer 0)** | `Track VI (Channel-vi/)` · `Domestic-VN` ([`00_PROJECT_CONSTITUTION.md`](../../rules/00_PROJECT_CONSTITUTION.md) §0, [D-153](../../../../Decisions/D-153_amn13-separate-vietnamese-comic-channel.md)) |
| **`Primary Viewer`** | Khán giả Việt Nam yêu thích lịch sử tư tưởng, tiểu luận triết học chính trị và phân tích cơ chế nhà nước – xã hội (tệp người xem video essay chiều sâu 12–15 phút trên YouTube VN) |
| **`Channel Familiarity`** | `New viewer` *(chạm kênh `Hồ Sơ Bằng Tranh` lần đầu qua Home/Browse/Suggested nhờ câu hỏi triết học phổ quát)* |
| **`Subject Familiarity`** | `General knowledge / Mixed` *(khán giả Việt Nam đã nghe khái niệm "Ấp Chiến lược" từ phổ thông, nhưng ít khi tiếp cận văn kiện nội bộ về chủ nghĩa Nhân vị của Ngô Đình Nhu hay đối chiếu qua lăng kính Hobbes – Scott – Arendt cùng khảo sát thực địa)* |
| **`Language Accessibility`** | `Native speaker (Vietnamese)` · Giữ đúng `[ED-PRIN-06]` cho `Track VI`: **không** giải thích thừa địa danh/tập quán Việt Nam phổ thông (lúa, ghe xuồng, mồ mả tổ tiên); giải nghĩa sắc gọn các thuật ngữ triết học (*Chủ nghĩa Nhân vị*, *khế ước xã hội*, *legibility / tính khả đọc*, *chính danh*) ngay trong ngữ cảnh thực tế |
| **`Discovery Context`** | `Browse` / `Suggested` (chủ lực qua câu hỏi nghịch lý phổ quát) · `Search` phụ trợ (`"Ấp chiến lược"`, `"Ngô Đình Nhu Nhân vị"`) |
| **`Viewer Intent`** | Muốn đi xuyên qua lớp sương mù tuyên truyền/sự kiện quen thuộc để hiểu bản chất triết học và bi kịch thiết kế xã hội đằng sau hàng rào Ấp Chiến lược |
| **`Prior Knowledge Floor & Ceiling`** | **Tối thiểu được phép giả định:** Biết Ấp Chiến lược là chính sách gom dân lập hàng rào của chính quyền Ngô Đình Diệm đầu thập niên 1960. · **Trần chuyên sâu phù hợp:** Triết học chính trị nhập môn đến trung cấp (Hobbes, Scott, Arendt, Nhân vị) nhưng **mọi khái niệm trừu tượng phải neo vào chi tiết vật chất, văn kiện và thân phận người nông dân có thật** |
| **`Cultural Sensitivity / Perspective`** | Tuân thủ `[RED-02]`, `[RED-03]` và [D-197](../../../../Decisions/D-197_amn13-vi-philosophical-history-essay-strategic-hamlets.md): không tuyên truyền một chiều, không biến người nông dân miền Nam thành con rối minh họa triết học, tách rạch ròi ý đồ nhà nước vs thực tế thực địa vs lăng kính triết học do tác giả chọn sau này |
| **`Standalone Requirement`** | `Standalone` — tự đứng độc lập hoàn toàn, không yêu cầu khán giả đã xem 3 tập `Track EN` |
| **`Assumption Status`** | `Verified` đối với các tài liệu nền đã đọc trực tiếp (`PRE-SRC-01..07` + kho Tập 1–3) |

### 1.2. Bảy Câu hỏi Sàng lọc Chủ đề (`Screening Questions`)
<!-- REQUIRED: SEVEN_SCREENING_QUESTIONS -->
1. **Điểm neo cụ thể (Concrete Anchor):**
   - **Điểm neo tư liệu kép:** *(1)* Biên bản cuộc gặp ngày `1/12/1962` tại Dinh Gia Long (`PRE-SRC-02` / `FRUS II/323`) và bài phát biểu ngày `23/8/1962` trong ấn phẩm chính thức VNCH (`SRC-464`, tr. 21), nơi Ngô Đình Nhu ví **độc tài và dân chủ như hai dòng điện trái dấu** mà Ấp Chiến lược phải dung hòa; đối chiếu với *(2)* cảnh báo nguyên văn ở tr. 13 của chính ấn phẩm VNCH `2/1963` (`SRC-464`): *"strategic hamlets are not designed to imprison people but to protect them. If fortifications were built around the hamlets while injustice prevailed inside, the people would believe that they were imprisoned"* và trải nghiệm cụ thể của nông dân vùng Củ Chi, Bến Tượng, Long An (`SRC-448`, `SRC-465`, `SRC-473`).
2. **Cơ chế Dẫn chuyện & Điểm xuất phát Khán giả (`Narrative Engine` — `RULE-01-NARRATIVE-ENGINE`):**
   - *Cơ chế dẫn chuyện chọn lọc:* **`Hybrid: Cognitive Contradiction × Hidden Mechanism × Consequence & Stakes`**.
   - *Trạng thái điểm xuất phát khán giả (`Audience Starting Point`):* **`EVIDENCE-SUPPORTED`** *(khán giả Việt thường nhìn Ấp Chiến lược thuần túy như một chính sách quân sự thất bại; văn kiện gốc `PRE-SRC-01`, `PRE-SRC-02` và `SRC-464` chứng minh chính người thiết kế chương trình đặt nó làm một cuộc "cách mạng Nhân vị" kết hợp dân chủ cơ sở và quyền lực tập trung)*.
   - *Cấu trúc tò mò:*
     - `Audience Starting Point`: Ấp Chiến lược thường được nhớ như một chiến dịch quân sự dựng rào tre, kẽm gai chống du kích.
     - `Verified Disruption`: Chính Ngô Đình Nhu gọi hiến chương ấp là *"một khế ước xã hội giữa tỉnh và ấp"* (`FRUS II/227`, `PRE-SRC-01`) và ví chuyên quyền–dân chủ như hai dòng điện cần dung hòa (`FRUS II/323`, `PRE-SRC-02`; `SRC-464`), còn ấn phẩm Sài Gòn `2/1963` tự cảnh báo ranh giới mong manh giữa pháo đài bảo vệ và nhà tù (`SRC-464`).
     - `Tension Gap`: **Liệu một nhà nước có thể ép buộc con người trở thành những công dân tự nguyện bằng hàng rào và thiết kế từ trên xuống hay không — và điều gì xảy ra khi lý thuyết cải tạo xã hội ấy chạm vào ngôi làng thật và con người thật?**
   - *Hai engine trong cùng hành trình (`D-190`):*
     - **Knowledge Engine:** Soi chiếu chính sách Ấp Chiến lược qua 4 tầng nhận thức tách bạch (sự kiện & văn kiện → ý thức hệ Nhân vị của Nhu → thực tế nông dân & kháng chiến → 3 lăng kính phân tích Hobbes, Scott, Arendt).
     - **Entertainment Engine:** Niềm vui khám phá triết học qua nghịch lý vật chất ("pháo đài vs. nhà tù", "làng của nông dân vs. bản đồ của nhà nước", "số ấp đếm được vs. niềm tin không đếm được"), dùng tranh `CED-01` tương phản và thẻ Polaroid chứng cứ thật bật ngay trên màn hình để mỗi bước lập luận đều có "vật chứng" lịch sử.
3. **Câu hỏi cốt lõi (`Central Question`):**
   > **Liệu một nhà nước có thể ép buộc con người trở thành những công dân tự nguyện bằng hàng rào và thiết kế từ trên xuống hay không — và khi lý thuyết "cách mạng Nhân vị" của Ngô Đình Nhu chạm vào đời sống nông dân miền Nam (1962–1963), khoảng cách giữa lý tưởng và bộ máy thực thi đã bộc lộ điều gì?**
4. **Sơ bộ Chứng cứ & Bản quyền (`Evidence & Rights Summary`):**
   - *Tình trạng chứng cứ:* Các trụ cột của ý tưởng đều đã được kiểm chứng trực tiếp từ văn bản gốc (`FRUS II/227`, `FRUS II/319`, `FRUS II/323`, `FRUS IV/382`, ấn phẩm VNCH `SRC-464`, `RAND RM-3208` `SRC-448`, `SEP Hobbes` & `SEP Arendt`, `Seeing Like a State` 1998, và các nghiên cứu lưu trữ Việt Nam `SRC-451`, `SRC-452`, `SRC-465..469`). Ghi nhận rõ các điểm giới hạn: hình bìa sách trên link tạm OpenAI (`images.openai.com`) không có quyền sử dụng thương mại; lời kể cá nhân có tên tuổi riêng lẻ của cư dân vẫn là khoảng trống tùy chọn (`U-01`), được bù vững bằng khảo sát định danh tập thể (`1.250` gia đình Long An `SRC-473`, phỏng vấn trực tiếp nông dân Củ Chi `SRC-448`, và hồ sơ Bến Tượng `SRC-465`).
   - *Bản quyền & Kiến trúc Hình ảnh (`Channel-vi/` `CED-01` + `D-197`):* Kết hợp tranh minh họa `T8-ILLUSTRATIVE-RECONSTRUCTION` (`CED-01`, nhãn `"Minh họa tái hiện"`) cho các ẩn dụ triết học và cảnh sinh hoạt, thẻ Polaroid `T1-ARCHIVE` (`SRC-464`, `FRUS`, `Pentagon Papers`, ảnh NARA `VA-07/17/18/24`) cho chứng cứ lịch sử, và sơ đồ `T4-EXPLANATORY` (hai góc nhìn ngôi làng, bộ ba Kiểm soát – Phục tùng – Chính danh). Không dùng `T7`.
5. **Sức hút Đúng Định dạng & Giá trị Người xem (`Format-Matched Pull & Viewer Value`):**
   - *Format `LONG-FIT` (`16:9`, ~12–15 phút):*
     - **0:00–0:45 (Click Confirmation & Hook):** Mở thẳng từ nghịch lý cốt lõi + ảnh/văn kiện gốc: một chính quyền muốn tạo công dân tự nguyện nhưng lại dựng hàng rào và điều dân cư; lật mở phát biểu của chính Ngô Đình Nhu.
     - **Hồi 1–5 (Progression):** Đi theo 5 tầng xoáy sâu từ *Tham vọng dung hòa (Nhân vị)* $\rightarrow$ *Khế ước an toàn vs. giam cầm (Hobbes)* $\rightarrow$ *Bản đồ từ trên cao vs. thế giới nông dân (Scott)* $\rightarrow$ *Kiểm soát/Phục tùng vs. Chính danh (Arendt)* $\rightarrow$ *Khoảng cách giữa người thiết kế (`FRUS II/227`) và bộ máy thực thi* + tiếng nói nông dân & cuộc phá ấp (`SRC-448`, `SRC-465`, `SRC-469`), khép ở câu hỏi triết học phổ quát về quyền định đoạt tương lai người khác.
   - *Giá trị Người xem (`Viewer Value`):*
     - **Click Promise:** Khám phá nghịch lý triết học chính trị ẩn sau một chính sách quen thuộc trong lịch sử Việt Nam.
     - **Viewing Value:** Mỗi khái niệm triết học đều "có da có thịt" nhờ đối chiếu ngay với hồ sơ giải mật Mỹ, văn kiện Sài Gòn và thực tế xóm làng Việt Nam.
     - **Payoff Value:** Phân biệt rành mạch *kiểm soát – phục tùng – chính danh* và hiểu vì sao một dự án cải tạo xã hội từ trên xuống dễ tự làm sụp đổ chính mục tiêu của nó.
     - **Memory Value:** Hình ảnh đối xứng *"Hàng rào pháo đài / Hàng rào nhà tù"* và *"Làng trên bản đồ / Quê hương của người nông dân"*.
     - **Channel Value:** Mở rộng chiều sâu *Philosophical History Essay* cho kênh tiếng Việt `Hồ Sơ Bằng Tranh` (`Channel-vi/`).
6. **Thông điệp đọng lại cụ thể (`Takeaway Insight`):**
   - **Thống kê số ấp đã xây hay hành vi phục tùng bên ngoài không thể đo được lòng trung thành: khi nhà nước tái sắp xếp không gian sống của nông dân từ trên xuống để dễ kiểm soát nhưng không bảo đảm được an ninh thực chất lẫn quyền tự quyết thực sự tại cơ sở, chính hàng rào bảo vệ sẽ biến thành ranh giới cắt đứt tính chính danh của nhà nước.** *(neo trên `SRC-444`, `SRC-464`, `SRC-468`, `SRC-473`, `SRC-534`, `SRC-536`)*
7. **Kết luận Định dạng, Thời lượng Tự nhiên & Phạm vi Layer 0:**
   - *Format Fit:* **`LONG-FIT`** (`16:9`, `1920×1080 @ 24 fps` theo `CED-01`).
   - *`ESTIMATED_NATURAL_RUNTIME` (`Provisional until Layer 4–5`):* **`~12–15 phút`** (đủ nhịp cho 5 chương luận điểm + đối chứng sử liệu Việt–Mỹ, không độn chữ). · *`Padding Risk`:* **`LOW`** (mật độ lập luận và chứng cứ đa phương rất dày).
   - *Scope Layer 0:* `[SCOPE-MAIN]` (`1961–1964`, trọng tâm `1962–1963`); tuân thủ `[RED-01]`..`[RED-07]` và 4 điều kiện ngoại lệ `[PREC-02]` tại [D-197](../../../../Decisions/D-197_amn13-vi-philosophical-history-essay-strategic-hamlets.md).

---

## 2. Sổ Bằng chứng Sơ bộ & Khả thi Thị giác – Sản xuất (`RULE-01-PRELIMINARY-EVIDENCE`, `RULE-01-FORMAT-AND-PRODUCTION`)

### 2.1. Sổ Bằng chứng Sơ bộ (`Preliminary Evidence Ledger` — chuyển giao `PRE-SRC-xx -> SRC-nnn` sang Tầng 2)
<!-- REQUIRED: PRELIMINARY_EVIDENCE_LEDGER -->
| Mã nguồn sơ bộ | Đường dẫn / Định danh (`URL / Locator`) | Loại nguồn | Mức tiếp cận (`Access Status`) | Mệnh đề được hỗ trợ (`Supported Claim`) | Độ mạnh (`Direct / Indirect / Contextual`) | Giới hạn đã biết (`Known Limitation`) | Khoảng trống cho Tầng 2 (`Research Gap`) |
| :--- | :--- | :--- | :---: | :--- | :---: | :--- | :--- |
| `PRE-SRC-01` | `FRUS 1961–1963, Vol. II, Doc. 227` (`25/6/1962`, `history.state.gov`) → `SRC-534` | Hồ sơ ngoại giao Mỹ | `Full access` | Nhu gọi hiến chương ấp là *"social contract"*, đòi bầu kín, và phản đối nhổ rễ di dời dân (`22/6/1962`); Phillips cảnh báo cán bộ ép bầu cử | `Direct` | Ghi chép của cố vấn Mỹ về lời Nhu; cần đối chiếu với ấn phẩm công khai của VNCH | Lập hồ sơ `F/I` tách lời Nhu và quan sát thực địa của Phillips |
| `PRE-SRC-02` | `FRUS 1961–1963, Vol. II, Doc. 323` (`1/12/1962`, `history.state.gov`) → `SRC-535` | Biên bản ngoại giao Mỹ | `Full access` | Nhu ví độc tài và dân chủ như hai dòng điện âm–dương tại Dinh Gia Long ngày `1/12/1962` | `Direct` | Bản nháp biên bản tiếng Anh qua phiên dịch | Đối chiếu với bài diễn văn `23/8/1962` trong `SRC-464` (tr. 21) |
| `PRE-SRC-03` | `FRUS 1961–1963, Vol. II, Doc. 319` (`17/11/1962`, `SRC-443`) & `Vol. IV, Doc. 382` (`31/12/1963`) → `SRC-536` | Hồ sơ quân sự & ngoại giao Mỹ | `Full access` | Chạy đua số lượng thiếu chuẩn bị tâm lý–xã hội (`1962`); càn quét gom dân, cán bộ Thanh niên Cộng hòa thay thế bô lão làng (`1963`) | `Direct` | Góc nhìn đánh giá của giới chức Mỹ hậu đảo chính | Đặt song song hồ sơ VNCH (`SRC-468`) & sử liệu Việt Nam (`SRC-451`) |
| `PRE-SRC-04` | Nha Tổng Giám đốc Thông tin VNCH, *Viet Nam's Strategic Hamlets* (`2/1963`, `SRC-464` trong `Evidence/`) | Ấn phẩm công vụ VNCH | `Full access` | Tuyên ngôn "Cách mạng Nhân vị", diễn văn Nhu `23/8/1962`, và cảnh báo *"the people would believe that they were imprisoned"* (tr. 13) | `Direct` | Ấn phẩm tuyên truyền chính thức của Sài Gòn; cần tách ý đồ với thực tế | Kiểm cắt trang ảnh/văn bản làm thẻ Polaroid `T1` (`Reproduction authorized`) |
| `PRE-SRC-05` | `RAND RM-3208` (`SRC-448`), `USIA Long An` (`SRC-473`), nghiên cứu TTLTQG II & kháng chiến (`SRC-451, 452, 465..469`) | Khảo sát thực địa & sử học Việt Nam | `Full access` | Chi phí lao động/mùa thuốc lá của nông dân Củ Chi, thái độ `75%/25%` ở Long An, di dời Bến Tượng, khẩu hiệu phá ấp `5/1964` và đấu tranh của MTGTDT | `Direct` | Phản ánh mẫu địa phương (Củ Chi, Long An, Bến Cát, Vĩnh Long, Đức Phổ); không khái quát hóa cào bằng | Giữ ranh giới địa phương & trích xuất `Storytelling Fuel` đúng chuẩn |
| `PRE-SRC-06` | `SEP`: *Hobbes's Moral and Political Philosophy* (`SRC-537`) & *Hannah Arendt* (`SRC-538`) | Bách khoa triết học học thuật | `Full access` | Khung lý thuyết Hobbes (khế ước đổi tự do lấy bảo vệ; nghĩa vụ chấm dứt khi hết bảo vệ) & Arendt (`power` từ đồng thuận vs `violence` cưỡng chế) | `Contextual` *(Lăng kính phân tích)* | Là khung triết học tổng quát, không phải sử liệu Việt Nam | Khóa nhãn là lăng kính phân tích của người dẫn |
| `PRE-SRC-07` | James C. Scott, *Seeing Like a State* (1998, `SRC-539`) | Chuyên khảo khoa học chính trị | `Full access` *(trích đoạn)* | Khái niệm *legibility* và việc Scott (tr. 2, Chương 7) dẫn trực tiếp *strategic hamlets* làm ví dụ tái định cư cho dễ kiểm soát | `Contextual` *(Lăng kính phân tích)* | Xuất bản `1998`; nhắc Ấp Chiến lược ở cấp độ so sánh tổng quát, không thay thế sử liệu Việt Nam | Phân biệt rõ nhận định lý thuyết của Scott với chứng cứ thực địa `1962–1963` |

- **Phân định trạng thái hiện tại:** `Verified Observations` (toàn bộ `PRE-SRC-01..07` đã đọc nguyên văn từ văn bản lưu cục bộ / web chính thức) · `Provisional Narrative Hypothesis` (sự kết hợp 5 chương triết học giữ được sự chú ý suốt 12–15 phút trên `Channel-vi/`) · `Unknowns` (`U-01`: chưa có bản ghi phỏng vấn nhân chứng cá nhân có tên tuổi riêng ngoài dữ liệu khảo sát tập thể).

### 2.2. Đánh giá Khả thi Hình ảnh Cấp Chiến lược (`Visual Feasibility`)
| Hạng mục | Đánh giá sơ bộ (không viết shot list hay áp đặt animation lên Tầng 3) |
| :--- | :--- |
| **Hero Visual & Availability** | Hình tượng đối xứng **Hàng rào ấp chiến lược** (`CED-01` `T8` kết hợp phim/ảnh NARA `VA-07`, `VA-17`, `VA-24` đã có sẵn trong kho Ep 1–2). |
| **Primary / Comparative / Contextual Visuals** | Đã có sẵn bộ trang PDF `SRC-464` (*Reproduction authorized*), biểu đồ `Pentagon Papers` (`VA-35`), các bản lưu văn kiện `FRUS` (`SRC-534..536`), cùng hơn 30 ảnh/clip NARA làm tư liệu gốc (`T1/T2`) và ảnh tham khảo (`Reference Pack`) cho tranh `CED-01`. |
| **Visual Diversity / Repetition / Resolution Risks** | Nhờ `CED-01` (`L0–L4`) + sơ đồ khái niệm `T4-EXPLANATORY` (hai đôi mắt nhìn ngôi làng, sơ đồ Kiểm soát–Phục tùng–Chính danh) + thẻ Polaroid `T1`, độ đa dạng hình ảnh rất cao, tránh bẫy slideshow đơn điệu. |
| **Rights Risk & Public vs Commercial Distinction** | Ảnh bìa sách *Seeing Like a State* trên URL `images.openai.com` trong đề bài **không được dùng** (`🔴 BLOCKED`); sách xuất bản `1998` còn bản quyền nên dùng sơ đồ khái niệm `T4` tự vẽ thay thế. Ảnh trích từ `SRC-448` (`RAND RM-3208`) bị khóa bởi điều khoản RAND (`🔴 PERMISSION REQUIRED`), chuyển sang trích văn bản/đồ họa `T4`. |
| **Reconstruction / AI Illustration Dependency** | Cao đối với `Visual Layer T8` (`CED-01` — hợp lệ theo quy chuẩn `Channel-vi/`), tách biệt hoàn toàn với `Evidence Layer` (`T1/T4`). |
| **Missing Critical Assets** | Cần vẽ/tạo mới các khung tranh `CED-01` và sơ đồ `T4` ở Tầng 6–8; kho tham khảo & tư liệu gốc `T1/T2` đã đủ. |
| **Visual Feasibility Verdict** | **`VISUAL-RICH`** *(kho tư liệu gốc kế thừa dồi dào + ngôn ngữ `CED-01` và `T4` được phép trên `Channel-vi/`)* |

---

## 3. Đóng gói Thử nghiệm (`PACKAGING-CANDIDATE` — `RULE-01-PACKAGING-AND-VALUE`)

<!-- REQUIRED: PACKAGING_STRESS_TEST -->
- **Trạng thái đóng gói:** `PACKAGING-CANDIDATE` *(Kiểm tương thích ở Tầng 2; khóa ở Tầng 3/`HG-1`)*
- **Độ tin cậy dự báo hiệu quả (`Performance Confidence`):** `Unvalidated` *(mọi đánh giá sức hút đều là `EDITORIAL ESTIMATE` vì kênh `Channel-vi/` chưa có số đo thực tế)*

| Phương án Đóng gói | Tiêu đề ứng viên (ưu tiên `≤ 55` ký tự) | Số ký tự | Lời hứa nội dung thực tế (`Factual Promise`) | Ý tưởng Hình ảnh (`Thumbnail 16:9`) | Kiểm tra `[RED-*]` |
| :--- | :--- | :---: | :--- | :--- | :---: |
| **Phương án A** | `Ấp chiến lược: Có thể ép buộc con người trở nên tự do?` | `51` | Giải thích nghịch lý của chương trình Ấp Chiến lược qua tư tưởng Nhân vị của Nhu, thực tế nông thôn `1962–1963` và 3 lăng kính triết học chính trị | Phong cách `CED-01`: nửa khung là bản đồ ô vuông sạch sẽ từ trên cao, nửa khung là hàng rào tre chia cắt mái nhà lá và ruộng lúa | `Pass` |
| **Phương án B** | `Ấp chiến lược: Khi nhà nước xây lòng trung thành bằng rào` | `57` | Phân tích vì sao hàng rào bảo vệ biến thành rào cản chính danh qua đối chiếu hồ sơ Sài Gòn, Mỹ, nông dân và sử liệu kháng chiến | Cánh cổng ấp chiến lược đóng kín nhìn từ hai phía (cán bộ đứng ngoài cầm sổ đếm vs. người dân bên trong nhìn ra ruộng) | `Pass` |

---

## 4. So sánh Góc Tiếp cận & Độ Phức tạp Sản xuất (`RULE-01-TRADE-OFF`)

<!-- REQUIRED: ANGLE_COMPARISON_TABLE -->
- **Góc tiếp cận được chọn:** **Phương án C — *Philosophical History Essay* có neo thực địa đa phương (`4 tầng nhận thức`)**.
- **Thông điệp đọng lại cụ thể (`Takeaway Insight`):** Lịch sử Ấp Chiến lược (`1962–1963`) cho thấy quyền lực nhà nước có thể đo số ấp dựng lên và kiểm soát hành vi phục tùng bên ngoài, nhưng khi cưỡng chế làm đứt không gian sinh kế – cộng đồng và không bảo đảm được an toàn thực chất, chính công cụ tạo sự tự nguyện lại phá hủy tính chính danh của nhà nước.

| Phương án | Lăng kính & Cơ chế dẫn chuyện | Sức hút & Độ sâu (`Audience Appeal / Narrative`) | Tin cậy Bằng chứng & Hình/Quyền (`Evidence / Visual / Rights`) | Độ khó Nghiên cứu, Sản xuất & Rủi ro Sửa lại | Tiềm năng Lâu bền & Hợp kênh | Quyết định |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| **Phương án A** | Kể lại biên niên & cơ chế Ấp Chiến lược thuần túy | Thấp hơn cho khán giả VN vì trùng lặp nội dung với Tập 1–3 (`Track EN`) | Đã có sẵn toàn bộ | Research: `LOW` · Prod: `MED` · Revision: `LOW` | Trùng tập cũ, khó tạo cú hích riêng cho `Channel-vi/` | ⚪ Loại |
| **Phương án B** | Essay triết học chỉ dùng hồ sơ Mỹ (`FRUS`) + 3 triết gia phương Tây (Hobbes, Scott, Arendt) | Sắc bén về lý thuyết nhưng dễ xa rời con người Việt Nam thật | Nguy cơ thiên lệch nguồn, vi phạm `[ED-PRIN-05]` và biến nông dân thành giả định triết học | Research: `LOW` · Prod: `MED` · Revision: `HIGH` *(dễ bị đánh `HOLD` ở Tầng 7)* | Không bền vững về đạo đức sử học `AMN-13` | ⚪ Loại |
| **Phương án C** | **Essay triết học 4 tầng tách bạch:** Neo từng khái niệm (Nhân vị, Hobbes, Scott, Arendt) vào khảo sát nông dân, hồ sơ Sài Gòn, báo cáo Mỹ và sử liệu kháng chiến | Giữ nguyên sức hút nghịch lý phổ quát mà vẫn chạm sâu vào trải nghiệm Việt Nam có chứng cứ | Kết hợp `SRC-534..539` mới xác minh với kho chứng cứ Việt–Mỹ Tập 1–3 + hình `CED-01` + thẻ Polaroid `T1/T4` | Research: `LOW-MED` *(nhờ kho cũ)* · Prod: `HIGH` *(dựng `12–15 phút` `CED-01`)* · Revision: `LOW-MED` | Rất cao (tác phẩm đặc trưng mở tệp triết học–lịch sử cho `Channel-vi/`) | 🟢 **Chọn** |

---

## 5. Phạm vi Biên tập, Bằng chứng Trái chiều & Chống Trùng lặp Series (`RULE-01-RAZOR-AND-COUNTER`, `RULE-01-SERIES-BOUNDARY`)

<!-- REQUIRED: SCOPE_BOUNDARIES -->
- **Trong phạm vi (`In-Scope` — 5 trụ cột):**
  1. Nghịch lý mở đầu: xây cộng đồng tự do/tự nguyện bằng cưỡng chế và di dời (`1962–1963`).
  2. Ý đồ thiết kế của Ngô Đình Nhu & Chủ nghĩa Nhân vị: dung hòa độc tài – dân chủ (`FRUS II/323`, `SRC-464`), hiến chương ấp như "khế ước xã hội" (`FRUS II/227`).
  3. Khế ước bảo vệ vs. giam cầm (lăng kính Hobbes + cảnh báo tr. 13 `SRC-464` + thực tế ứng cứu ban đêm Long An `FRUS IV/352`).
  4. Tính khả đọc từ trên xuống vs. thế giới nông dân (lăng kính Scott `1998` + `RAND RM-3208` Củ Chi/tre/thuốc lá, Tịnh Biên, Bến Tượng, `FRUS IV/382` kỳ lão vs Thanh niên Cộng hòa).
  5. Kiểm soát – Phục tùng – Chính danh (lăng kính Arendt + `FRUS II/319` chạy đua số lượng + khảo sát `1.250` gia đình Long An `SRC-473` + đấu tranh của Mặt trận Dân tộc Giải phóng `SRC-451, 465, 469` + khoảng cách giữa ý tưởng Nhu `22/6/1962` và bộ máy thực thi).
- **Ngoài phạm vi (`Out-of-Scope`):**
  - Chi tiết tác chiến từng trận đánh lớn `1962–1965` (như Ấp Bắc) hoặc diễn biến quân sự chi tiết `92` ngày đêm Bến Tượng.
  - Tiểu sử đầy đủ cuộc đời Ngô Đình Diệm / Ngô Đình Nhu hay lịch sử đảo chính `1/11/1963` vượt quá phần hệ quả trực tiếp đối với chương trình Ấp Chiến lược.
  - So sánh mở rộng sang các chiến dịch ngoài Việt Nam (chỉ nhắc rất gọn khi giải thích bối cảnh khái niệm *legibility* của Scott nếu cần, không sa đà thành tập đa quốc gia `[SCOPE-OUT]`).
- **Bối cảnh Bắt buộc (`Required Context`):** Phải giải thích rõ bối cảnh chiến tranh du kích đầu thập niên `1960` tại miền Nam khiến chính quyền Sài Gòn tìm kiếm một cấu trúc phòng thủ – hành chính tại cấp ấp, và phải nói rõ *Hobbes, Scott, Arendt là lăng kính phân tích do người dẫn lựa chọn*.
- **Bằng chứng Trái chiều Bắt buộc (`Mandatory Counter-Evidence` — cấm bỏ vào Out-of-Scope):**
  1. Ở một số nơi và thời điểm (như một số ấp tại Vĩnh Long, Kiến Hòa đầu `1962` trong `FRUS II/116`, hay các ấp rất an toàn có trường học/giếng nước trong khảo sát `USIA` `SRC-473`), có cư dân ghi nhận cải thiện đi lại hoặc tỏ thái độ ủng hộ chính phủ — cho thấy bức tranh không đồng nhất 100% oán ghét ngay từ ngày đầu.
  2. Chính Ngô Đình Nhu ngày `22/6/1962` (`FRUS II/227`) đã nhận ra sự tốn kém, rắc rối của việc nhổ rễ di dời dân và nhấn mạnh bầu phiếu kín không ép buộc — chứng tỏ vấn đề nằm ở độ vênh cấu trúc giữa lý tưởng thiết kế và bộ máy hành chính–quân sự thực thi, chứ không phải một câu chuyện biếm họa đơn giản.
  3. Sự sụp đổ của hệ thống ấp không chỉ đến từ mâu thuẫn nội tại trừu tượng, mà còn từ chiến lược phá ấp chủ động của Mặt trận Dân tộc Giải phóng (*"ba mũi giáp công"*, *"dân bám đất, cán bộ bám dân"*, `SRC-451`, `SRC-452`, `SRC-465`, `SRC-469`).

### Ma trận Chống Trùng lặp Series (so với Tập 1–3 `Track EN`)
- **Trạng thái:** Standalone trên `Channel-vi/`, tái sử dụng kho tư liệu lịch sử nhưng **không lặp lại cấu trúc kể chuyện** của Tập 1 (*Cơ chế Củ Chi*), Tập 2 (*Đời sống thường ngày*), Tập 3 (*Kiểm soát Long An*).
- **Ranh giới phân biệt:** Ba tập cũ trả lời *"chuyện gì đã diễn ra với hệ thống, dân làng và quyền kiểm soát"*; tập này trả lời *"nghịch lý triết học chính trị nào nằm sau nỗ lực kiến tạo lòng trung thành bằng hàng rào"*, với khung phân tích Nhân vị – Hobbes – Scott – Arendt hoàn toàn mới và `3` văn kiện `FRUS` mới (`SRC-534`, `SRC-535`, `SRC-536`).

---

## 6. Hợp đồng Bàn giao Nghiên cứu sang Tầng 2 (`Research Handoff Contract`)

| Hạng mục | Khai báo chuyển giao Tầng 1 $\rightarrow$ Tầng 2 |
| :--- | :--- |
| **`Central Question`** | Liệu một nhà nước có thể ép buộc con người trở thành những công dân tự nguyện bằng hàng rào và thiết kế từ trên xuống hay không — và điều gì bộc lộ khi ý tưởng "cách mạng Nhân vị" của Ngô Đình Nhu đi qua bộ máy thực thi vào nông thôn miền Nam (1962–1963)? |
| **`Working Narrative Hypothesis`** | Ý tưởng của Nhu mang tham vọng dung hòa quyền lực tập trung và tự quản cơ sở, nhưng khi triển khai qua bộ máy hành chính–quân sự chạy đua thành tích và bị đặt trước áp lực chiến tranh, chương trình đã đánh mất đồng thời điều kiện bảo vệ (Hobbes), thế giới sống bản địa (Scott) và nguồn gốc chính danh (Arendt). |
| **`Verified Observations`** | Các tài liệu gốc `FRUS II/227`, `II/319`, `II/323`, `IV/382`, `IV/352`, `SRC-464`, `RAND RM-3208`, `USIA 1964`, các nghiên cứu lưu trữ Việt Nam `SRC-451/465..469`, `SEP Hobbes/Arendt`, `Seeing Like a State` đã được tải/đọc trực tiếp. |
| **`Essential Claims` cần khóa ở Tầng 2** | Nhu ví độc tài–dân chủ như hai dòng điện (`SRC-535`, `SRC-464`); Nhu gọi hiến chương ấp là khế ước xã hội & phản đối nhổ rễ dân (`SRC-534`); cảnh báo nhà tù trong `SRC-464`; số liệu/trải nghiệm Củ Chi (`SRC-448`), Long An (`SRC-444`, `SRC-473`), Bến Tượng & Đức Phổ (`SRC-465`, `SRC-466`), thay thế kỳ lão (`SRC-536`); phương thức phá ấp phía cách mạng (`SRC-451`, `SRC-469`); định nghĩa đúng của Hobbes, Scott, Arendt (`SRC-537..539`). |
| **`Open Questions`** | `U-01`: Lời kể cá nhân có định danh riêng của từng nông dân (ngoài khảo sát tập thể `RAND` / `USIA` và khẩu hiệu cộng đồng `Bến Tượng`) có cần tìm thêm từ kho phỏng vấn hoặc giữ khung *Collective Human Anchor*? |
| **`Alternative Explanations`** | Giả thuyết thất bại do chạy đua thi công/đảo chính `11/1963` cản trở hoàn thiện (`Pentagon Papers` *"case not proved"*, `SRC-450`) vs. mâu thuẫn cấu trúc từ thiết kế áp đặt và sức ép chiến tranh nhân dân (`SRC-451`, `SRC-469`). |
| **`Disconfirmation Criteria`** | Nếu bằng chứng sơ cấp cho thấy phát biểu *"hai dòng điện"* hoặc *"social contract"* của Nhu bị dịch sai/bịa đặt, hoặc không tìm thấy bằng chứng thực địa Việt–Mỹ khớp với cơ chế di dời–mất chính danh $\rightarrow$ buộc quay lui Tầng 1 sửa luận điểm. *(Kết quả kiểm sơ bộ: cả hai cụm từ đều đã xác minh nguyên văn trong `FRUS II/323`, `FRUS II/227` và `SRC-464`.)* |
| **`Minimum Visual Requirements`** | Bộ thẻ Polaroid `T1` (`SRC-464`, biểu đồ `VA-35`, ảnh NARA từ kho Tập 1–3) + sơ đồ `T4` (hai đôi mắt nhìn ngôi làng; bộ ba Kiểm soát–Phục tùng–Chính danh) + kế hoạch khung `CED-01` `T8`. |
| **`Rights Requirements`** | Toàn bộ văn kiện `FRUS` & ảnh `NARA`/`SRC-464` ở trạng thái `🟢 CLEARED` / `🟢 CLEARED WITH CONDITIONS`; tuyệt đối loại link ảnh tạm `images.openai.com` và trang quét `RAND` gốc. |
| **`Research Budget` & `Stop Conditions`** | Tối đa `3–4 giờ` kiểm tra chéo & biên soạn Tầng 2 (tận dụng 70% kho `Evidence/` sẵn có của Tập 1–3). Dừng thu thập khi đã khóa đủ mọi mệnh đề cốt lõi + phản chứng bắt buộc và đối chiếu 100% nguồn `FRUS`/`SEP`/`Scott`/Việt Nam. |
| **`Escalation Conditions`** | Phát sinh vi phạm `[RED-*]` mới, hoặc cần chi ngân sách mua bản quyền sách/ảnh ngoài kho mở (thuộc quyền quyết định của Owner), hoặc thay đổi trục nội dung rời khỏi `AMN-13`. |

---

## 7. Đánh giá Cổng QG-1 (`WORKFLOW_01` Groups A/B/C)

| Mã tiêu chí | Nhóm | Trạng thái | Căn cứ & Ghi chú |
| :--- | :---: | :---: | :--- |
| `[QG1-CRIT-01]` | A | `PASS` | Liên kết đủ `rules/00..02`, `Channel-vi/`, khóa `Track VI Domestic-VN`, lập đề xuất ngoại lệ `[PREC-02]` tại [D-197](../../../../Decisions/D-197_amn13-vi-philosophical-history-essay-strategic-hamlets.md). |
| `[QG1-CRIT-02]` | A/B | `PASS` | `Audience Contract` đầy đủ cho khán giả Việt Nam; `Audience Starting Point` là `EVIDENCE-SUPPORTED` (không bịa niềm tin giả). |
| `[QG1-CRIT-03]` | B | `PASS` | `Hybrid: Cognitive Contradiction × Hidden Mechanism × Consequence & Stakes` nối mượt Knowledge Engine và Entertainment Engine. |
| `[QG1-CRIT-04]` | A/C | `PASS` | 100% `PRE-SRC-01..07` đã mở đọc trực tiếp bản gốc (`Full access`); không lấy tóm tắt AI làm `Verified`. |
| `[QG1-CRIT-05]` | B | `PASS` | Đã so sánh 3 góc tiếp cận khác biệt thực chất (`Phương án A/B/C`) với đánh đổi sản xuất & chứng cứ rõ ràng. |
| `[QG1-CRIT-06]` | B/C | `PASS` | 2 phương án packaging (`51` và `57` ký tự), `Performance Confidence: Unvalidated`, `Takeaway Insight` cụ thể neo chứng cứ. |
| `[QG1-CRIT-07]` | B/C | `PASS` | `LONG-FIT` `~12–15 phút` tự nhiên, `Padding Risk: LOW`, `VISUAL-RICH` với kiến trúc Hybrid `CED-01` + `T1/T4`. |
| `[QG1-CRIT-08]` | A/B | `PASS` | Tách rõ `In/Out-of-Scope`, `Required Context`, `Mandatory Counter-Evidence` và ranh giới chống trùng lặp với Tập 1–3. |
| `[QG1-CRIT-09]` | A/C | `PASS` | Không lấn sang lời thoại/shot list Tầng 5–6; `Research Handoff Contract` đầy đủ; ghi rõ điều kiện ký duyệt `D-197` trước khi vượt `HG-1`. |

- **Phán quyết `QG-1`:** **`🟢 PASS (QG-1)`** *(cho phép mở ngay Tầng 2 `02_SOURCE_DOSSIER.md`; lưu ý trước khi vào Tầng 4 / vượt `HG-1` cần Owner xác nhận chính thức ngoại lệ `[PREC-02]` trong [D-197](../../../../Decisions/D-197_amn13-vi-philosophical-history-essay-strategic-hamlets.md)).*

---

## 8. Truy vết mục tiêu

| Mã | Áp dụng ở tập *Ấp chiến lược: Có thể ép buộc con người trở nên tự do?* |
| :--- | :--- |
| O1 | Theo dõi ở cấp kênh `Channel-vi/` sau phát hành. |
| O2 | Dùng chuẩn `D-141` (`01`–`08`) và theo dõi giờ thực tế trong [TRACKING.md](TRACKING.md). |
| O3 | Khóa định dạng `LONG-FIT` (`16:9`, ~12–15 phút, tiếng Việt) trên `Channel-vi/` (`SRC-540`). |
| O4 | Người xem phân biệt được ý đồ Nhân vị của nhà nước, điều kiện khế ước bảo vệ, tính khả đọc từ trên cao và ranh giới kiểm soát–phục tùng–chính danh qua bằng chứng Việt–Mỹ. |
| O5 | Đọc kết quả giữ chân và phản hồi khán giả `Domestic-VN` trong [Results.md](Results.md) sau phát hành. |
| AC1 | Nghiệm thu ở cấp kênh sau xét duyệt kiếm tiền YouTube. |
| AC2 | Đã rút lại trong Clarify. |
| AC3 | Giờ làm và chi phí sản xuất `CED-01` được đo khi thực hiện Tầng 3–8. |
| AC4 | Ghi quyết định từ dữ liệu thực tế ở [DECISIONS.md](DECISIONS.md). |
| AC5 | Kiểm ở hồi kết bằng câu hỏi triết học phổ quát gắn với thực tế quyền lựa chọn của người dân. |
| AC6 | Đo sau khi phát hành đủ 7 ngày và 30 ngày. |
