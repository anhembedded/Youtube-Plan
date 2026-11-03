# Phân tích Tư duy Hệ thống — Ngách AMN-1: Extreme Survival & Uncharted Disasters

| Trường | Giá trị |
| :--- | :--- |
| Version | 2.0 (Mô hình hóa toàn diện hệ thống cụ thể sau quyết định D-002 chốt ngách AMN-1) |
| Phase | Gate 2 — Discover |
| Thuộc Task | [EPIC-001B2](../../../../Tasks/epics/EPIC-001_project-start/completed/EPIC-001B2_system-thinking.md) |
| Quyết định nền tảng | [D-002](../../../Decisions/D-002_select-amn1-extreme-survival-niche.md) (AMN-1: Sinh tồn khắc nghiệt & Thảm họa thám hiểm, Tiếng Anh Global Tier 1) |
| Phương pháp luận | Systems Thinking Framework (15 bước phân tích hệ thống phức tạp) |
| Mục tiêu | Làm rõ cấu trúc nhân quả, động lực hành vi, điểm đòn bẩy và thiết lập thông số kỹ thuật cho bộ công cụ AI (EPIC-001B3) |

---

## 1. Định nghĩa bài toán và Quyết định cần hỗ trợ

Sau khi chủ dự án ban hành quyết định [D-002](../../../Decisions/D-002_select-amn1-extreme-survival-niche.md), dự án chính thức thoát khỏi giai đoạn ý tưởng trừu tượng để bước vào một cấu trúc vận hành chuyên biệt: **Kênh tài liệu điều tra thảm họa thám hiểm và sinh tồn khắc nghiệt (Extreme Survival & Uncharted Disasters)**, xuất bản bằng **Tiếng Anh hướng tới thị trường Global Tier 1 (US, UK, CA, AU)**, định dạng **Long-form Documentary 15–20 phút kết hợp Shorts dẫn phễu**.

```mermaid
flowchart TB
    A["Mỏ dữ liệu thô Trung Quốc<br/>(8264 / Zhihu)"]
        --> B["Trích xuất dữ kiện &<br/>Chống Hallucination<br/>(S1 / S2)"]

    B --> C["Sản xuất Đồ họa 3D,<br/>Bản đồ & Visual AI<br/>(S3)"]

    C --> D["Phân phối YouTube &<br/>Kích hoạt Chú ý của Khán giả<br/>(S7 / S4)"]

    D --> E["Tích lũy 8.000 Giờ xem &<br/>Bật Kiếm tiền YPP AdSense<br/>(S5)"]

    C -.-> F["Giới hạn thời gian<br/>Solo Creator (C3)"]
```

### Các quyết định hạ nguồn cần mô hình hệ thống này soi chiếu:
1. **Lựa chọn Tech Stack AI (`EPIC-001B3` / G4):** Lựa chọn công cụ dịch thuật, viết kịch bản, giọng đọc AI và đồ họa dựa trên yêu cầu đặc thù của ngách `AMN-1` (độ chính xác số liệu, bản đồ địa hình 3D, chi phí).
2. **Thiết lập Quy chuẩn Biên tập & Pháp lý (`EPIC-001B4`):** Quy định ranh giới giữa tổng hợp dữ kiện lịch sử với bản quyền hình ảnh báo chí, cơ chế gắn nhãn nội dung AI (*Altered/Synthetic Content* theo SRC-6).
3. **Thiết kế Vòng lặp Sản xuất Thử nghiệm (Gate 3 De-risk):** Bảo đảm quy trình sản xuất một video tài liệu 15–20 phút nằm gọn trong quỹ thời gian của solo creator ([Clarify C3](../Clarify/Clarify.md#51-constraints) $\le 14$ giờ/tuần).

---

## 2. Mục đích, Stakeholders và Ranh giới hệ thống (Boundary)

### 2.1 Mục đích hệ thống
- **Mục đích dự kiến (Stated Goal):** Xây dựng một kênh YouTube tài liệu sinh tồn đạt điều kiện bật kiếm tiền YPP (8.000 giờ xem hợp lệ + 1.000 subscriber theo mốc 2027 của SRC-4) và tạo dòng tiền thụ động ổn định với RPM cao (\$5.00–\$9.50) thông qua quy trình bán tự động có thể lặp lại.
- **Mục tiêu ưu tiên thực tế (System Operational Priority):** Tối ưu hóa **Average View Duration (AVD $\ge 8$–10 phút)** và **Thời lượng phiên xem (Session Watch Time)** của khán giả Âu Mỹ thông qua tính chính xác của dữ kiện thám hiểm và độ kịch tính của cấu trúc kịch bản 3 hồi.

### 2.2 Các bên tham gia và động cơ của họ (Stakeholders, Actors & Motivations)

Mỗi động cơ hoặc tiêu chí thành công có mã `MV-n` để truy vết ở §2.4. Cột "Loại" cho biết đó là động cơ (cái họ muốn) hay tiêu chí loại (cái khiến họ bỏ đi).

| Bên liên quan | ID | Động cơ / Tiêu chí thành công | Loại | Xung đột hệ thống tiềm ẩn |
| :--- | :--- | :--- | :--- | :--- |
| **Solo Owner** (`anhembedded`, SH-1) | MV-1 | Sản xuất trong $\le 14$ giờ/tuần (C3) | Động cơ | Dễ quá tải khi dựng đồ họa 3D phức tạp |
| | MV-2 | Bảo vệ danh tính AdSense | Động cơ | Một lần bị Copyright Strike hoặc từ chối YPP là mất toàn bộ |
| **Khán giả Global Tier 1** (SH-3) | MV-3 | Thỏa mãn tò mò về sinh tồn: chuyện gì đã xảy ra và vì sao | Động cơ | Video đã có 4 bản tiếng Anh về cùng vụ (S-1 v3 §4), nên "tò mò" đã được thỏa bởi video khác |
| | MV-4 | Học bài học kinh nghiệm để áp dụng cho bản thân | Động cơ | Chưa có cơ chế trong thiết kế ngoài đoạn kết của S-2 |
| | MV-5 | Số liệu và sự kiện đúng | Tiêu chí loại | Rời video và bình luận bóc mẽ ngay nếu số liệu sai |
| **Thuật toán YouTube** (SH-2) | MV-6 | Gợi ý nội dung phù hợp và làm người xem hài lòng, có xét uy tín kênh (SRC-7) | Động cơ | Gom cụm chậm trong những tháng đầu (giả định, `§6.6`) |
| **Nhà quảng cáo** | MV-7 | Môi trường an toàn thương hiệu | Tiêu chí loại | Giảm chi tiêu nếu nội dung bị coi là phản cảm |
| **Mỏ dữ liệu gốc Trung Quốc** (SH-4) | MV-8 | Chia sẻ kinh nghiệm dã ngoại phi lợi nhuận | Assumption, chưa có nguồn | Rào cản tiếng Trung; quyền của người đăng bài gốc |

> **Sửa ngày 2026-11-03:** bản trước ghi động cơ của thuật toán là "tối đa hóa thời gian giữ chân". Trang YouTube (SRC-7) nói hệ thống gợi ý nhằm đáp ứng nhu cầu người dùng bằng trải nghiệm xem phù hợp và làm hài lòng, dùng hành vi xem, đánh giá và khảo sát hài lòng, và cân nhắc uy tín kênh; không nói "tối đa hóa thời gian". Các bên còn thiếu trong bảng được liệt kê ở §13.

### 2.3 Ranh giới hệ thống (System Boundary)
- **Nằm trong ranh giới (In-boundary):**
  - Khâu khai thác hồ sơ tai nạn dã ngoại (`8264.com`, `Zhihu`, `Jizhou Studio`).
  - Quy trình trích xuất thông số kỹ thuật (độ cao, tọa độ, nhiệt độ, timeline cứu hộ) và viết kịch bản tiếng Anh.
  - Quy trình sản xuất media: bản đồ địa hình 3D (Google Earth Studio), sơ đồ mặt cắt, ảnh minh họa AI không khí (Midjourney/Flux), voiceover tài liệu (ElevenLabs).
  - Thuật toán phân phối YouTube, tâm lý học giữ chân khán giả, cơ chế tích lũy giờ xem và dòng tiền AdSense.
- **Nằm ngoài ranh giới (Out-of-boundary / Exogenous):**
  - Thay đổi chính sách thuế hoặc chính sách vĩ mo của Google ngoài thẩm quyền.
  - Sự thay đổi hạ tầng truy cập mạng tại Trung Quốc (phải dùng giải pháp VPN ngoại vi).
  - Biến động thị trường quảng cáo toàn cầu ảnh hưởng đến CPM chung của YouTube.

### 2.4 Truy vết động cơ: thiết kế nào đáp ứng, đo bằng gì (rà soát 2026-11-03)

| ID | Đáp ứng bằng gì trong thiết kế hiện tại | Đo bằng gì | Tình trạng |
| :--- | :--- | :--- | :--- |
| MV-1 | Bảng đo giờ ở [S-4](../../../Niches/AMN-1_Extreme-Survival/Videos/baiyin-2021/S4_pilot-assembly-timebox.md); vòng cân bằng B1 | Phút do owner tự bấm | Đang đo: mới có khâu giọng đọc, 17 phút |
| MV-2 | Quy tắc ba nguồn tài nguyên sạch, R-2; kiểm tra ở [S-5](../../../Niches/AMN-1_Extreme-Survival/Videos/baiyin-2021/S5_youtube-studio-audit.md) | Kết quả kiểm tra bản quyền của YouTube Studio | Có quy tắc; chưa có kết quả thật |
| MV-3 | Cold open và cấu trúc "chuỗi cảnh báo bị bỏ qua" của [S-2](../../../Niches/AMN-1_Extreme-Survival/Videos/baiyin-2021/S2_pilot-script-voice.md) | Chỉ số "Intro" (còn xem sau 30 giây) và thời lượng xem trong báo cáo Audience retention (SRC-56) | Có giả thuyết; chưa đo; chưa có ngưỡng có nguồn |
| MV-4 | Chỉ có bốn câu hỏi ở phần kết của S-2 (do trợ lý thêm 2026-11-03). Không có trong Clarify, Approach hay các phân hệ | Chưa có | **Đã thêm vào Clarify 2026-11-03 (P4, O4, AC5, A6); thiết kế cụ thể còn phải viết** |
| MV-5 | Bảng dữ kiện có nguồn ([S-1 v3](../../../Niches/AMN-1_Extreme-Survival/Videos/baiyin-2021/S1_baiyin-fact-freeze.md)), đối chiếu với toàn văn báo cáo | Bình luận sửa số liệu; đối chiếu độc lập (chưa có) | Đã đối chiếu bởi trợ lý, chưa có người độc lập |
| MV-6 | Không có thiết kế riêng cho thuật toán; dựa vào MV-3 và tiêu đề, hình thu nhỏ | CTR, Intro, thời lượng xem trong YouTube Analytics | Chưa đo; tiêu đề và hình thu nhỏ chưa được thiết kế |
| MV-7 | Bảng từ vựng LEX và bộ lọc hình ảnh VCR; kiểm tra ở S-5 | Trạng thái kiếm tiền hiển thị trên video | Chưa kiểm chứng |
| MV-8 | Không có | Không có | Assumption; chưa có cách kiểm tra, chưa hỏi ai |

**Khoảng trống rõ nhất:** MV-4 là một nửa lý do khán giả xem, nhưng không nằm trong bất kỳ tiêu chí nghiệm thu nào của Clarify (AC1 đến AC4 đều nói về kiếm tiền và quy trình). Đã thêm tiêu chí cho nó vào Clarify (AC5) sau khi owner duyệt ngày 2026-11-03; đề xuất ban đầu là: một tiêu chí ngắn kiểu "mỗi video có phần giúp người xem rút ra điều có thể áp dụng, kiểm bằng danh sách kiểm tra khi viết kịch bản". 

---

## 3. Kiến trúc 8 Phân hệ tương hỗ (Subsystems Architecture)

Để tránh hiện tượng sơ đồ quá tải thông tin ("Spaghetti Architecture") và phản ánh đúng chuẩn kiến trúc hệ thống phức tạp, toàn bộ cỗ máy **AMN-1** được cấu trúc theo 2 tầng:
1. **Sơ đồ Điều hành Tổng quan (Executive System Map):** Phản ánh dòng chảy vĩ mô xuyên suốt từ Mỏ dữ liệu (`S0`) đến Doanh thu (`S5`) dưới sự điều tiết của Quản trị (`S6`).
2. **Sơ đồ Chi tiết từng Phân hệ (Subsystem Deep-Dives):** Bóc tách chi tiết các mắt xích, điều kiện biên và luồng dữ liệu nội bộ của từng cụm phân hệ.

---

### 3.1 Sơ đồ Điều hành Tổng quan (Executive System Map)

```mermaid
flowchart LR
    S0["0. Content Reservoir<br/>(8264.com / Zhihu)"]
        --> S1["1. Fact Extraction<br/>& Verification"]

    S1 --> S2["2. Narrative Engine<br/>(3-Act Script & Hook)"]

    S2 --> S3["3. Production Pipeline<br/>(3D Maps, Voice & Visual)"]

    S3 --> S7["7. Audience Retention<br/>(Attention to danger info and lessons)"]

    S7 --> S4["4. Distribution Engine<br/>(YouTube Browse / Suggested)"]

    S4 --> S5["5. Monetization<br/>(8.000 Watch Hours & YPP)"]

    S6["6. Governance & Constraints<br/>(Capacity <= 14h & Policy Shield)"]
        -.-> S3

    S6
        -.-> S4

    S6
        -.-> S5
```

---

### 3.2 Phân hệ 1: Content Intelligence & Narrative Pipeline (S0 → S1 → S2)
Dây chuyền chuyển đổi từ nguồn tư liệu dã ngoại thô sang kịch bản tài liệu tiếng Anh chuẩn xác, kiểm soát triệt để lỗi hallucination thông số kỹ thuật:

```mermaid
flowchart LR
    subgraph S0["0. Upstream Content Reservoir"]
        Raw["Hồ sơ tai nạn dã ngoại thô<br/>(8264.com / Zhihu)"]
        Arb["Lợi thế chênh lệch thông tin<br/>(Information Arbitrage)"]
        Raw --> Arb
    end

    subgraph S1["1. Fact Extraction & Verification"]
        Table["Bảng trích xuất dữ kiện<br/>(Tọa độ, Độ cao, Y khoa)"]
        CrossCheck["Kiểm chứng chéo đa nguồn<br/>chống LLM Hallucination"]
        Arb --> Table --> CrossCheck
    end

    subgraph S2["2. Narrative & Adaptation"]
        ScriptEng["Kịch bản tài liệu tiếng Anh<br/>(Cấu trúc 3 hồi)"]
        HookDesign["Thiết kế Hook 30 giây đầu<br/>(Khoảng trống thông tin)"]
        CrossCheck --> ScriptEng --> HookDesign
    end
```

---

### 3.3 Phân hệ 2: Dây chuyền Sản xuất Đa phương tiện (Production Pipeline — S3)
Quy trình lắp ráp video 15–20 phút từ kịch bản, kết hợp giọng đọc AI, bản đồ 3D và đồ họa minh họa u tối:

```mermaid
flowchart TD
    Hook["Hook & Story Structure (Từ S2)"]

    subgraph S3["3. Multimodal Production Pipeline"]
        VoiceSub["ElevenLabs Voiceover<br/>(Trầm ấm, nghiêm cẩn, -14 LUFS)"]
        Map3D["Google Earth Studio<br/>(Bản đồ 3D & Sơ đồ mặt cắt)"]
        VisualAI["AI Visual Recreation<br/>(Ảnh nghệ thuật không khí)"]
        EditSub["DaVinci Resolve Editing<br/>(Nhịp cắt 12-15 cuts/min, BGM -18dB)"]
    end

    Hook --> VoiceSub
    Hook --> Map3D
    Hook --> VisualAI

    VoiceSub --> EditSub
    Map3D --> EditSub
    VisualAI --> EditSub
```

---

### 3.4 Phân hệ 3: Cơ chế Giữ chân Khán giả và Giá trị cho Khán giả (Audience Retention & Value Engine — S7), viết lại 2026-11-03

Bản trước viết rằng phân hệ này "kích hoạt hệ limbic bằng nỗi sợ và bài học", và nhiều chỗ khác nói khán giả "không bao giờ bị nhờn". Owner yêu cầu đánh giá lại các nhận định đó (không phải tìm nguồn). Dưới đây là đánh giá của người soạn, **dựa trên hiểu biết chung về tâm lý học, chưa tra nguồn trong lần này**; mức tin cậy ghi từng dòng. Tất cả vẫn phải kiểm bằng video thật.

Thang đánh giá: **Có cơ sở** (nhiều bằng chứng và đồng thuận), **Có cơ sở nhưng vừa phải** (có thật, hiệu ứng nhỏ hoặc tùy bối cảnh), **Yếu hoặc gây tranh cãi** (kết quả không nhất quán hoặc hiệu ứng gần bằng 0), **Sai hoặc không suy ra được** (mô hình lỗi thời hoặc lập luận không đứng vững).

**Cập nhật sau khi tìm nguồn (2026-11-03):** mình đã tìm và đọc các bài tổng hợp (meta-analysis) cho từng nhận định; nhiều đánh giá ở bản trước đã đổi. Các nghiên cứu này đo thuyết phục, hành vi sức khỏe hoặc thương cảm, **không đo thời gian xem video**, nên chỉ là cơ sở cho giả thuyết thiết kế (xem TR-13 ở §3.4.2). Nguồn dưới dạng bản lưu trong [Evidence](../../../Evidence/README.md); các nguồn lấy qua kết quả tìm kiếm mà chưa mở được trang gốc được ghi rõ.

| ID | Nhận định trong tài liệu | Đánh giá sau khi tìm nguồn | Dùng trong thiết kế như thế nào |
| :--- | :--- | :--- | :--- |
| PSY-1 | "Hệ limbic" là nơi kích hoạt bản năng sinh tồn | **Sai về mô hình.** Nhà thần kinh học Joseph LeDoux nói ông không còn tin vào ý tưởng một hệ cảm xúc chung như hệ limbic; mạch sợ hãi ông lần ra chỉ có hạch hạnh nhân là vùng "limbic" tham gia (SRC-58). Một số người vẫn bảo vệ thuật ngữ. Hành vi bên dưới (chú ý nhiều hơn đến thông tin nguy hiểm) vẫn có cơ sở (xem PSY-5) | Bỏ chữ "limbic". Viết: người xem chú ý đến thông tin liên quan đến nguy hiểm |
| PSY-2 | Do tiến hóa nên khán giả "không bao giờ nhờn", "Zero Habituation" | **Sai hoặc không suy ra được.** Có bằng chứng ngược: bài tổng hợp 41 nghiên cứu cho thấy số nạn nhân càng nhiều thì ý định và hành vi giúp đỡ càng giảm (compassion fade; SRC-65), nhưng một lần tái lập cho kết quả hỗn hợp và cơ chế còn tranh cãi (chỉ qua tìm kiếm, chưa mở). Tìm kiếm **không thấy** nghiên cứu về việc người xem chán thể loại khi lặp lại, nên đây là khoảng trống bằng chứng, không phải bằng chứng rằng họ không chán | Coi là rủi ro cần đo: so retention giữa video 1, 3, 5. Đổi nhãn "Zero Habituation" thành giả thuyết |
| PSY-3 | Khán giả "đặt mình vào vị trí nạn nhân" | **Có cơ sở nhưng vừa phải.** Có bài tổng hợp về tiền đề và hệ quả của việc bị cuốn vào câu chuyện (narrative transportation, SRC-62), đo thuyết phục và thái độ, không đo thời gian xem | Giữ làm giả thuyết thiết kế; cần quyết định, nhân vật và hậu quả cụ thể |
| PSY-4 | Tò mò làm người xem ở lại | **Có cơ sở lý thuyết.** Lý thuyết khoảng trống thông tin (Loewenstein) được các nghiên cứu về tò mò viện dẫn; tìm kiếm không thấy nghiên cứu tái lập, nên mức bằng chứng chưa rõ | Dùng vòng mở, câu hỏi dẫn dắt, chuỗi cảnh báo. Phải trả lời đúng điều đã hứa |
| PSY-5 | Hút người xem bằng chủ đề cái chết và thảm họa | **Có cơ sở nhưng vừa phải, khác biệt cá nhân lớn.** Nghiên cứu thực nghiệm (Oosterwijk 2017, SRC-63, chỉ qua tìm kiếm) cho thấy người ta thật sự chọn xem hình ảnh tiêu cực khi được chọn; mức hấp dẫn của hình không dự đoán việc chọn, và mỗi người khác nhau rất nhiều. Giả thuyết "chuẩn bị đối phó" được đề xuất | Chỉ coi là lý do một phần khán giả đến; không phô bày; xem vùng xám G-3 |
| PSY-6 | "Học bài học kinh nghiệm" (MV-4) | **Có cơ sở nhưng cần cẩn thận.** (a) Hindsight bias (biết kết cục nên thấy nó hiển nhiên) là hiện tượng đã được ghi nhận rộng và có bài tổng quan (SRC-64); hướng giảm đã đề xuất là "xét điều ngược lại". (b) Về nỗi sợ: bài tổng hợp 158 nghiên cứu nói thông tin về khả năng hành động làm thông điệp gây sợ hiệu quả hơn (Bigsby và Albarracín 2021, SRC-61, chỉ qua tìm kiếm); một tổng quan khác cho rằng thông điệp gây sợ nhìn chung hiệu quả và hiếm khi phản tác dụng (qua nguồn thứ cấp). Vậy nhận định "nỗi sợ không kèm hành động gây né tránh" ở bản trước **quá mạnh**. (c) Đổ lỗi nạn nhân: tác động của niềm tin vào thế giới công bằng ở mức nhỏ (r = 0,08 với việc trừng phạt bên thứ ba, SRC-66) và yếu đi khi có thể quy cho một nguyên nhân cụ thể (qua nguồn thứ cấp) | Bài học gắn dữ kiện, nêu dạng câu hỏi hoặc việc kiểm tra được, đi kèm việc có thể làm; đổ trách nhiệm vào hệ thống như báo cáo đã làm. Có lợi cho thiết kế hiện tại |
| PSY-7 | Hiệu ứng Zeigarnik (AMN-2) | **Phần trí nhớ: không được ủng hộ.** Bài tổng hợp 2025 không thấy ưu thế trí nhớ cho việc bị gián đoạn, nhưng thấy **xu hướng chung muốn quay lại làm tiếp** (hiệu ứng Ovsiankina; SRC-59) | Đừng viện dẫn Zeigarnik. Vòng mở có thể có cơ sở nhờ xu hướng quay lại làm tiếp và PSY-4 |
| PSY-8 | 30 giây đầu phải khớp kỳ vọng từ tiêu đề và hình thu nhỏ | **Có nguồn trực tiếp** (SRC-56: Intro cao khi nội dung khớp kỳ vọng từ tiêu đề và hình) | Thiết kế tiêu đề và hình thu nhỏ cùng với cold open. Không hứa điều video không có |
| PSY-9 | Nỗi sợ là động lực giữ chân | **Có cơ sở nhưng vừa phải** cho việc giữ chú ý (xem PSY-6b); rủi ro với người đang lo âu hoặc có người thân mất vì chuyện tương tự | Không phóng đại; nói đúng độ nặng của dữ kiện; cân nhắc cảnh báo nội dung |
| PSY-10 | "Số phận người thật" (identifiable victim) là nguồn sức hút | **Yếu.** Bài tổng hợp 2016 chỉ thấy hiệu ứng nhỏ (r = 0,05) và đáng tin chủ yếu với một nạn nhân đơn lẻ (SRC-60); một phân tích lại (Maier và cộng sự, chỉ qua tìm kiếm, chưa mở; xem SRC-60) báo cáo hiệu ứng gần 0 sau khi hiệu chỉnh thiên lệch xuất bản | **Xung đột với quy tắc không tên người giảm đáng kể**: cái ta bỏ (tên người) có lẽ không đem nhiều sức hút. Vẫn nên cụ thể hóa bằng vai trò và hành động có nguồn (ví dụ F-36) |

**Hệ quả cho thiết kế:**
1. Mô hình cũ dựa trên PSY-1 và PSY-2, cả hai sai hoặc không suy ra được; không nên xem "tâm lý học tiến hóa" là bảo chứng cho retention.
2. Những phần đứng vững hơn: PSY-3, PSY-4, PSY-5, PSY-6, PSY-7 (xu hướng quay lại làm tiếp), PSY-8; đều là hiệu ứng vừa phải và **tùy cách thực hiện**, và hầu hết nghiên cứu không đo thời gian xem video.
3. Xung đột ở bản trước (ta muốn sức hút từ "người thật" nhưng đã bỏ tên người) **giảm đáng kể** vì bằng chứng cho hiệu ứng nạn nhân xác định là yếu (PSY-10).
4. Thiết kế hiện tại (đổ lỗi vào hệ thống, nêu cảnh báo mức thấp nhất, không tên người) phù hợp với những gì tìm thấy ở PSY-6 và PSY-10.

**Vùng xám cần owner cân nhắc** (đây là câu hỏi về đạo đức và rủi ro, không phải về hiệu quả):

| ID | Vùng xám | Tình trạng hiện tại |
| :--- | :--- | :--- |
| G-1 | Dùng bi kịch của người thật làm nội dung giải trí kiếm tiền | Đã giảm: không tên, không lời nói của người mất, dựa báo cáo chính thức. Gia đình chưa được hỏi; chưa có quy tắc về yêu cầu gỡ nội dung |
| G-2 | Kịch hóa cảm xúc bằng giọng đọc (thẻ như `[sad]`, `[tense]`) | Owner đã chấp nhận `[sad]`, `[tense]` và loại `[sighs]`, `[annoyed]`, `[inhales deeply]`, `[serious]` |
| G-3 | Dùng hậu quả (cái chết) làm hook | Chưa quyết, đang là Q-014 |
| G-4 | Bài học dạng chỉ dẫn an toàn hoặc y tế | Kịch bản chỉ nêu câu hỏi, không chỉ dẫn. Chưa có quy tắc cho video sau |
| G-5 | Làm người xem đổ lỗi cho nạn nhân hoặc tự tin quá mức "tôi sẽ làm tốt hơn" | Kịch bản đã nhấn rằng cảnh báo ở mức thấp nhất và trách nhiệm ở tổ chức |
| G-6 | Khoảng trống thông tin giả để câu xem (clickbait) | Cấm theo chính sách (SRC-22); tiêu đề chưa thiết kế |
| G-7 | Người xem nhạy cảm (mất người thân, lo âu) | Chưa có cảnh báo nội dung |

**Cơ chế cho MV-4 (L-1 đến L-5 được owner duyệt 2026-11-03; số lượng ở L-5 vẫn là lựa chọn thiết kế):** báo cáo điều tra có mục "bài học" và "kiến nghị biện pháp phòng ngừa" nên có thể là nguồn chính thức cho bài học, thay vì để trợ lý tự nghĩ ra. Danh sách kiểm tra mỗi video:

| ID | Mục kiểm tra | Lý do |
| :--- | :--- | :--- |
| L-1 | Mỗi bài học gắn với ít nhất một dòng dữ kiện F-nn và, nếu có, mục bài học của báo cáo | Tránh hindsight bias và bài học tự bịa (PSY-6a) |
| L-2 | Viết dạng câu hỏi hoặc việc có thể kiểm tra, không phải chỉ dẫn y tế hay an toàn | Giữ trong phạm vi nguồn; tránh trách nhiệm (G-4) |
| L-3 | Mỗi nỗi sợ nêu ra đi kèm điều người xem có thể làm | Nỗi sợ không kèm hành động gây né tránh (PSY-6b) |
| L-4 | Không quy lỗi cho người chạy; chỉ ra điểm hệ thống bỏ sót | Tránh đổ lỗi nạn nhân (PSY-6c, G-5) |
| L-5 | Số bài học vừa phải (e.g. 3 đến 4) | Lựa chọn thiết kế, chưa có bằng chứng; chỉnh theo phản hồi |

Kịch bản S-2 hiện có bốn câu hỏi ở đoạn kết do trợ lý nghĩ ra, chưa gắn với mục bài học của báo cáo nên chưa đạt L-1. Chưa sửa kịch bản; chờ owner.

### 3.4.2 Các bẫy cần tránh khi áp dụng tâm lý học vào video (pitfalls)

Tiếp nối các bẫy TR-1 đến TR-11 (Discover). Mỗi bẫy có cách tránh cụ thể.

| ID | Bẫy | Cách tránh |
| :--- | :--- | :--- |
| TR-12 | Lấy lập luận "tiến hóa" làm bảo chứng cho một cơ chế (câu chuyện nghe hợp lý, không đo được) | Mọi cơ chế phải ghi mức tin cậy và cách đo ở pilot; không dùng lập luận tiến hóa như bằng chứng |
| TR-13 | Nhầm bằng chứng từ phòng thí nghiệm (thái độ, hành vi sức khỏe, thương cảm) với thời gian xem video | Gọi đó là giả thuyết thiết kế; kiểm bằng biểu đồ giữ chân của chính kênh (SRC-56) |
| TR-14 | Thiên lệch người sống sót: kênh lớn tồn tại không chứng minh cơ chế họ dùng | Cũng nhìn các kênh cùng thể loại đã chững hoặc bỏ cuộc; đo ở pilot |
| TR-15 | Tin vào con số của blog hay công cụ marketing (ví dụ "trung bình giữ chân 23,7%", "63 hook đã thử") không có kiểm soát | Dùng so sánh "video cùng độ dài" trong báo cáo của YouTube thay vì benchmark ngoài |
| TR-16 | Thiết kế quanh hiệu ứng nhỏ hoặc gần 0 (nạn nhân xác định, niềm tin thế giới công bằng) | Chỉ coi là yếu tố phụ; không đánh đổi đạo đức hay thời gian cho chúng |
| TR-17 | Hook hứa quá mức hoặc khoảng trống thông tin giả (clickbait) | Cold open khớp tiêu đề và hình thu nhỏ; trả lời đúng điều đã hứa (SRC-56, SRC-22) |
| TR-18 | Kịch hóa quá mức hoặc khai thác bi kịch (G-1 đến G-7) | Giữ tiêu chí L-1 đến L-5; owner nghe lại những đoạn có tag cảm xúc; xem lại sau khi có phản hồi |
| TR-19 | Hindsight bias trong kịch bản: để người xem thấy kết cục là hiển nhiên | Nêu thông tin người ta có lúc đó (cảnh báo mức thấp nhất, báo cáo nói không phải thời tiết cực đoan); theo hướng "xét điều ngược lại" |
| TR-20 | Tối ưu giữ chân bằng giật gân rồi bị Đô la vàng hoặc bị coi là khai thác bi kịch | Đo cả retention và trạng thái kiếm tiền (S-5); retention tốt không bù cho vi phạm |
| TR-21 | Kết luận từ một video (n = 1) hoặc đổi nhiều thứ cùng lúc | Đổi một thứ mỗi lần; chỉ kết luận sau vài video |
| TR-22 | Tin vào chính đánh giá này: nguồn nhiều chỗ chỉ qua kết quả tìm kiếm hoặc nguồn thứ cấp, và người đánh giá là một trợ lý | Mở các nguồn chính trước khi dựa vào con số cụ thể; owner kiểm lại các dòng quan trọng |

**Cách kiểm ở pilot (tất cả là số đo từ YouTube Analytics hoặc bình luận):**

| ID | Kiểm |
| :--- | :--- |
| PSY-2 | Retention các video sau so với video đầu |
| PSY-3, PSY-10 | Biểu đồ giữ chân quanh các đoạn có nhân vật theo vai trò so với đoạn số liệu |
| PSY-4, PSY-8 | Chỉ số Intro; bình luận về tiêu đề có đúng lời hứa không |
| PSY-6 | Bình luận nêu bài học hay đổ lỗi; điểm tụt ở đoạn kết |

```mermaid
flowchart LR
    Video["Video hoàn chỉnh<br/>(từ S3)"]
    Attn["Chu y den thong tin nguy hiem<br/>va khoang trong thong tin<br/>(PSY-1, PSY-4, PSY-5)"]
    Stay["Nhan vat theo vai tro,<br/>quyet dinh cu the<br/>(PSY-3, PSY-10)"]
    Value["Bai hoc gan du kien<br/>(PSY-6, L-1 den L-5)"]
    Ret["Giu chan: Intro,<br/>thoi luong xem<br/>(do o pilot)"]

    Video --> Attn --> Stay --> Value --> Ret
```

---

### 3.5 Phân hệ 4: Cỗ máy Thuật toán & Phân phối (Distribution Engine — S4)
Chuyển hóa tín hiệu xem video chất lượng cao thành các đợt bùng nổ hiển thị trên trang chủ và đề xuất:

```mermaid
flowchart LR
    AVD["Audience Retention<br/>(Từ S7)"]

    Pack["Bao bì nội dung<br/>(Title gây tò mò + Thumbnail vệ tinh/AI)"]

    Browse["Thuật toán phân phối YouTube<br/>(Browse Features & Suggested Videos)"]

    AVD --> Pack --> Browse
```

---

### 3.6 Phân hệ 5: Hệ thống Kiếm tiền & Dòng vốn (Monetization System — S5)
Quy trình tích lũy tài sản vô hình và dòng tiền thụ động từ lượt xem chất lượng cao:

```mermaid
flowchart LR
    Browse["Lưu lượng phân phối YouTube<br/>(Từ S4)"]

    YPPReq["Tích lũy 8.000 Giờ xem hợp lệ<br/>(Qualified Watch Hours)"]

    GreenAd["AdSense Green Dollar<br/>(RPM $5.00 - $9.50)"]

    Browse --> YPPReq --> GreenAd
```

---

### 3.7 Phân hệ 6: Quản trị, Rào chắn Pháp lý & Giới hạn Công suất (Governance & Constraints — S6)
Bộ điều tốc và lá chắn bảo vệ hệ thống khỏi kiệt sức vận hành và rủi ro chính sách nền tảng:

```mermaid
flowchart TB
    CapLimit["Giới hạn thời gian Solo Owner<br/>(C3 <= 14h/tuần)"]

    PolicyCheck["Kiểm soát Reused Content (C5 b)<br/>Gắn nhãn Altered AI (C5 d)"]

    Production["Dây chuyền Sản xuất (S3)"]

    Distribution["Thuật toán Phân phối (S4)"]

    Monetization["Hệ thống Kiếm tiền (S5)"]

    CapLimit -. Điều tiết công suất .-> Production

    PolicyCheck -. Compliance .-> Distribution
    PolicyCheck -. Compliance .-> Monetization
```

---

## 4. Các biến số then chốt (Key Variables)

| Tên biến số | Đơn vị / Cách đo | Ý nghĩa hệ thống | Chiều tác động tích cực |
| :--- | :--- | :--- | :--- |
| `Upstream_Raw_Dossiers` | Số lượng hồ sơ | Kho dữ liệu tai nạn thám hiểm tiếng Trung đã thu thập | Càng nhiều càng đảm bảo nguồn cung bền vững (+) |
| `Fact_Extraction_Accuracy` | Tỷ lệ % (0–100%) | Mức độ chính xác của thông số độ cao, tọa độ, bệnh lý | Càng cao càng củng cố uy tín và giữ chân khán giả (+) |
| `Script_Pacing_Index` | Số từ / phút (wpm) | Nhịp điệu kịch bản kể chuyện (chuẩn: 135–150 wpm) | Duy trì căng thẳng, tránh khán giả buồn ngủ (+) |
| `Spatial_Visual_Density` | Tỷ lệ cảnh bản đồ / tổng thời lượng | Thời lượng hiển thị bản đồ 3D và sa bàn độ cao | Giúp khán giả hình dung không gian hiểm trở (+) |
| `Solo_Hours_Per_Video` | Giờ / video | Tổng thời gian owner hoàn thành 1 video tài liệu | Càng thấp càng bền vững, không vượt trần 14h (−) |
| `Hook_Retention_30s` | Tỷ lệ % người xem | Chỉ số "Intro" của YouTube: tỷ lệ còn xem sau 30 giây đầu (SRC-56) | Cao thì tốt; ngưỡng 65% ở bản trước là giả định chưa có nguồn (SRC-7 không nêu); ngưỡng thật phải lấy từ so sánh "similar length" trong báo cáo hoặc từ số đo của kênh |
| `Average_View_Duration (AVD)` | Phút / lượt xem | Thời lượng xem trung bình của video 15–20 phút | Cần đạt 8–10 phút để tối ưu hóa Session Time (+) |
| `Watch_Hour_Accumulation_Rate`| Giờ / tuần | Tốc độ tích lũy giờ xem hướng tới ngưỡng 8.000h | Đo lường tiến độ cán đích tiêu chí AC1 (+) |
| `Monetization_Safety_Score` | Điểm rủi ro (1–10) | Mức độ độc lập với ảnh báo chí và dịch thuật thô | Mục tiêu: toàn bộ đồ họa là 3D/AI và kịch bản gốc (+); chưa đo |
| `Effective_RPM` | USD / 1.000 view | Doanh thu thực nhận sau khi kênh bật kiếm tiền | Đạt \$5.00–\$9.50 nhờ tệp khán giả Âu Mỹ sạch quảng cáo (+) |

---

## 5. Phân tích Tích trữ và Dòng chảy (Stocks and Flows)

Hệ thống của kênh `AMN-1` được điều tiết bởi 5 Stocks cốt lõi:

```mermaid
flowchart LR

    A["Mỏ dữ liệu<br/>8264 / Zhihu"]
    B["Stock 1<br/>Fact Dossiers Backlog"]
    C["Kịch bản hoàn tất"]

    A -- "Inflow: Khai thác" --> B
    B -- "Outflow: Viết kịch bản" --> C

    D["Quy trình sản xuất S3"]
    E["Stock 2<br/>Evergreen Video Catalogue"]
    F["Tích lũy tài sản vĩnh viễn"]

    D -- "Inflow: Đăng video" --> E
    E --> F

    G["Lưu lượng người xem"]
    H["Stock 3<br/>Qualified Watch Hours"]
    I["Bật YPP"]

    G -- "Inflow: View × AVD" --> H
    H -- "Outflow: Quá hạn 365 ngày" --> I

    J["Khán giả mới"]
    K["Stock 4<br/>Subscriber Base"]
    L["Tệp Fan nòng cốt"]

    J -- "Inflow: Chuyển đổi Sub" --> K
    K -- "Outflow: Hủy đăng ký tự nhiên" --> L

    M["Nghỉ ngơi / Hồi phục"]
    N["Stock 5<br/>Owner Weekly Energy"]
    O["Cạn kiệt / Đạt hạn"]

    M -- "Inflow: Năng lượng" --> N
    N -- "Outflow: Dựng 3D / AI / Edit" --> O
```

### Bóc tách các thông số Stocks & Flows:
1. **Stock 1: Fact Dossiers Backlog (Hồ sơ dữ kiện đã thẩm định):**
   - *Inflow:* Tốc độ đọc và trích xuất dữ kiện từ `8264.com` (mục tiêu: 2–3 hồ sơ/tuần).
   - *Outflow:* Tốc độ viết kịch bản (1 hồ sơ/tuần).
   - *Cơ chế điều tiết:* Duy trì lượng tồn kho an toàn $\ge 5$ hồ sơ để tránh tình trạng "đói kịch bản".
2. **Stock 2: Evergreen Video Catalogue (Kho video tài liệu vĩnh cửu):**
   - *Inflow:* 1 video chất lượng cao (15–20 phút) xuất bản mỗi 7–10 ngày.
   - *Outflow:* 0 (Nội dung tài liệu lịch sử không bị lỗi thời, tiếp tục kiếm view sau nhiều năm).
3. **Stock 3: Qualified Watch Hours (Giờ xem hợp lệ tích lũy):**
   - *Inflow:* `Views hàng tuần × AVD (giờ)`. Ví dụ: 5.000 views × 0.15 giờ (9 phút) = 750 giờ/tuần.
   - *Outflow:* Giờ xem bị loại bỏ khi vượt quá cửa sổ trượt 365 ngày ([Clarify C5 a](../Clarify/Clarify.md#51-constraints)).
   - *Điểm tới hạn:* Cần tích lũy đủ 8.000 giờ trước khi outflow của chu kỳ 365 ngày bắt đầu trừ bớt.
4. **Stock 5: Owner Weekly Energy & Time (Quỹ năng lượng & thời gian hàng tuần của Owner):**
   - *Hạn mức cố định:* 12–14 giờ/tuần ([Clarify C3](../Clarify/Clarify.md#51-constraints)).
   - *Cảnh báo nghẽn:* Nếu khâu dựng bản đồ 3D ngốn quá 8 giờ, tổng thời gian sản xuất sẽ vượt 14 giờ $\rightarrow$ Stock bị âm $\rightarrow$ Kiệt sức (Burnout).

---

## 6. Các vòng phản hồi cốt lõi (Feedback Loops) và Độ trễ (Delays)

Thành bại của kênh `AMN-1` được quyết định bởi cuộc chiến giữa **2 Vòng lặp Củng cố (Reinforcing Loops)** và **3 Vòng lặp Cân bằng (Balancing Loops)**:

### 6.1 Vòng lặp Củng cố R1: Tuyết lăn Uy tín Tài liệu (Authority Snowball Loop)
- **Chuỗi nhân quả:** Kịch bản chính xác thông số kỹ thuật (`Fact_Extraction_Accuracy` cao) $\rightarrow$ Khán giả cộng đồng thám hiểm/outdoor Âu Mỹ nể phục, để lại bình luận phân tích chuyên sâu $\rightarrow$ Gia tăng tín hiệu tương tác chất lượng cao (High-value Engagement) $\rightarrow$ Thuật toán YouTube nhận diện video uy tín $\rightarrow$ Mở rộng phân phối trên trang chủ (Browse Features) $\rightarrow$ Tăng lượt xem và người đăng ký mới $\rightarrow$ Thúc đẩy động lực sản xuất nội dung chuẩn xác hơn.
- **Tính chất:** Tạo đà tăng trưởng lũy tiến (Compounding Growth).

### 6.2 Vòng lặp Củng cố R2: Lũy tiến Danh mục Video Cũ (Catalogue Compounding Loop)
- **Chuỗi nhân quả:** Khán giả bị cuốn hút bởi 1 video thảm họa thám hiểm $\rightarrow$ YouTube gợi ý các video thảm họa tương tự trong cùng kênh ở cột bên phải (Suggested Videos) $\rightarrow$ Khán giả xem liền tù tì 2–3 video (Binge-watching) $\rightarrow$ Tăng vọt Session Watch Time toàn kênh $\rightarrow$ Điểm uy tín của kênh (Channel Trust Score) tăng mạnh $\rightarrow$ Thuật toán tăng tần suất hiển thị cho toàn bộ danh mục video cũ $\rightarrow$ Giờ xem tích lũy tăng phi mã.

### 6.3 Vòng lặp Cân bằng B1: Điểm nghẽn Công suất Solo Creator (Solo Bottleneck Loop)
- **Chuỗi nhân quả:** Video càng dài và chi tiết $\rightarrow$ Thời gian làm bản đồ 3D, sơ đồ kỹ thuật và chọn lọc ảnh AI càng tăng $\rightarrow$ `Solo_Hours_Per_Video` tăng vượt trần 14 giờ/tuần $\rightarrow$ Solo creator kiệt sức, giảm tần suất xuất bản video $\rightarrow$ Thuật toán giảm nhịp đề xuất do kênh gián đoạn $\rightarrow$ Tốc độ tăng trưởng bị hãm lại.
- **Giải pháp cân bằng:** Bắt buộc phải chuẩn hóa Template hóa bản đồ Google Earth Studio và quy trình prompt ảnh hàng loạt ở `EPIC-001B3`.

### 6.4 Vòng lặp Cân bằng B2: Án phạt Sai lệch Thông số Kỹ thuật (Technical Hallucination Penalty Loop)
- **Chuỗi nhân quả:** Nôn nóng đẩy nhanh tiến độ $\rightarrow$ Bỏ qua bước kiểm chứng chéo số liệu thảm họa, để AI tự dịch và bịa số liệu $\rightarrow$ Khán giả bản xứ phát hiện sai sót (nhầm độ cao ngọn núi, nhầm triệu chứng hạ thân nhiệt) $\rightarrow$ Tỷ lệ Dislike và bình luận bóc mẽ tiêu cực tăng $\rightarrow$ Khán giả thoát video sớm $\rightarrow$ `AVD` sụt giảm nghiêm trọng $\rightarrow$ Thuật toán cắt đứt đề xuất.

### 6.5 Vòng lặp Cân bằng B3: Bẫy Bản quyền Hình ảnh Báo chí (Copyright Strike Trap Loop)
- **Chuỗi nhân quả:** Cố tìm ảnh chụp hiện trường thực tế để tăng tính chân thật $\rightarrow$ Vô tình tải và dùng ảnh thuộc sở hữu của phóng viên hoặc cơ quan cứu nạn Trung Quốc $\rightarrow$ Video viral thu hút sự chú ý của các agency bản quyền xuyên biên giới $\rightarrow$ Kênh nhận Copyright Strike $\rightarrow$ Đình chỉ kiếm tiền hoặc bị xóa kênh.
- **Giải pháp cân bằng:** Áp dụng kỷ luật thép "Zero Copyrighted Footage" — 100% visual là bản đồ 3D + sơ đồ tự vẽ + ảnh AI minh họa nghệ thuật.

```mermaid
flowchart LR
    subgraph R1["Reinforcing Loop R1 (Authority Snowball)"]
        direction TB
        F1["Chính xác thông số kỹ thuật"] --> E1["Bình luận chuyên sâu từ cộng đồng Outdoor"]
        E1 --> A1["Thuật toán mở rộng đề xuất Browse"]
        A1 --> V1["Tăng View & Watch Hours"]
        V1 --> F1
    end

    subgraph B1["Balancing Loop B1 (Solo Bottleneck)"]
        direction TB
        L1["Video 15-20p nhiều bản đồ 3D"] --> T1["Thời gian sản xuất > 14h/tuần"]
        T1 --> K1["Kiệt sức & Chậm lịch ra video"]
        K1 --> D1["Mất nhịp phân phối thuật toán"]
        D1 -. Giảm áp lực .-> L1
    end
```

### 6.6 Các độ trễ hệ thống cốt tử (Critical System Delays)
1. **Độ trễ Thuật toán Gom cụm Khán giả (Audience Clustering Delay: 4–8 tuần):** Thuật toán cần tối thiểu 8–12 video tài liệu sinh tồn đầu tiên để nhận diện chính xác tập người xem Âu Mỹ ưa thích thể loại này. Trong 30–45 ngày đầu, view có thể lẹt đẹt dưới 500 view/video. Đây là độ trễ tự nhiên, không được sốt ruột đổi chủ đề.
2. **Độ trễ Tích lũy Giờ xem (Watch Hours Accumulation Delay: 3–5 tháng):** 8.000 giờ xem là một khối lượng lớn. Dòng tích lũy này diễn ra rất chậm ở 10 video đầu, nhưng sẽ bùng nổ theo hàm mũ khi đạt điểm uốn (Inflection Point) tại video thứ 15–20.
3. **Độ trễ Thanh toán AdSense (Payment Window Latency: 21–51 ngày):** Doanh thu phát sinh trong tháng N chỉ được Google thanh toán vào ngày 21 tháng N+1 sau khi đã rà soát lưu lượng hợp lệ.

---

## 7. Động lực Cấu trúc & Phân tích Archetypes (System Archetypes)

### 7.1 Archetype 1: Giới hạn của Tăng trưởng (Limits to Growth)
- **Cấu trúc thực tế:** Động cơ tăng trưởng của kênh là chất lượng kịch bản và visual cuốn hút (Vòng lặp R1). Tuy nhiên, giới hạn tự nhiên kìm hãm hệ thống chính là **Năng lực thời gian của Solo Creator (Vòng lặp B1)**.
- **Cảnh báo thất bại:** Nếu cố gắng làm visual hoạt họa điện ảnh phức tạp như kênh lớn có studio 10 người, creator sẽ gục ngã vì kiệt sức trước khi chạm mốc 8.000 giờ xem.
- **Can thiệp đòn bẩy:** Giới hạn công nghệ ở mức **Visual tối giản nhưng giàu tính thông tin (Informative & Atmospheric Minimalist)**: Tập trung vào Bản đồ 3D Google Earth vệ tinh (vốn làm rất nhanh qua keyframe) + sơ đồ mặt cắt trực quan + ảnh AI tĩnh có chuyển động giả (Ken Burns 2.5D), tuyệt đối không làm hoạt họa animation từng cử động.

### 7.2 Archetype 2: Chuyển gánh nặng (Shifting the Burden)
- **Cấu trúc thực tế:** Khi bí hình ảnh minh họa cho các đoạn hiểm trở hiểm hóc:
  - *Giải pháp tình thế (Symptomatic Fix):* Lên Baidu/Weibo tải ảnh chụp thực tế của nạn nhân hoặc báo chí đưa vào video.
  - *Hệ quả phụ (Side Effect):* Tiềm ẩn nguy cơ vi phạm bản quyền hình ảnh báo chí (R-2) và vi phạm chính sách hiển thị thi thể/tai nạn rùng rợn của YouTube (C5).
  - *Giải pháp nền tảng (Fundamental Fix):* Sử dụng Google Earth Studio bay dọc theo đường GPS của nạn nhân, kết hợp mô hình hóa thời tiết tuyết rơi/sương mù bằng hiệu ứng dựng phim và ảnh AI tái hiện bầu không khí nghệ thuật.

---

## 8. Minh bạch Fact, Inference, Hypothesis, Assumption và Unknown

Nhằm tuân thủ nguyên tắc khách quan và loại bỏ thiên kiến nhận thức, các yếu tố của hệ thống `AMN-1` được phân loại minh bạch:

| Phân loại | Nội dung cụ thể | Cơ sở / Bằng chứng kiểm chứng | Mức tin cậy |
| :--- | :--- | :--- | :--- |
| **Fact** | Ngưỡng YPP mới áp dụng từ 2027-02-01: 8.000 watch hours trong 365 ngày | Thông báo chính thức của YouTube (SRC-4), kiểm tra 2026-10-30; chính sách có thể đổi | Cao nhưng cần kiểm tra lại tại mỗi gate |
| **Fact** | Dữ kiện lịch sử, tọa độ địa lý, độ cao, thời tiết thường không thuộc phạm vi bảo hộ bản quyền, còn cách diễn đạt thì được bảo hộ | Cơ quan Bản quyền Hoa Kỳ: "Copyright does not protect facts, ideas, systems, or methods of operation" (SRC-54, kiểm tra 2026-11-03). SRC-8 không nêu điều này | Cao với luật Hoa Kỳ; không phải tư vấn pháp lý, chưa xét luật nước owner ở (Q-005); cách diễn đạt vẫn được bảo hộ |
| **Fact** | Thể loại sinh tồn thám hiểm hướng tới US/UK đạt RPM \$5.00–\$9.50 | Dữ liệu đối thủ thực tế: *Scary Interesting*, *Fatal Breakdown* (SRC-24) | Cao |
| **Fact** | Trữ lượng hồ sơ tai nạn dã ngoại tại Trung Quốc cực kỳ đồ sộ và tự sinh mới | Khảo sát thực địa kho lưu trữ `8264.com` (hàng ngàn hồ sơ chi tiết) | Cao |
| **Inference** | Video 15–20 phút với AVD 8–10 phút giúp đạt 8.000 giờ xem nhanh gấp 3 lần video ngắn | Tính toán toán học: 50.000 views dài = 8.000h vs 160.000 views ngắn | Cao |
| **Hypothesis** | Khán giả phương Tây tò mò về địa danh hiểm trở bí ẩn của Trung Quốc (Ngao Thái, Lop Nor) | Thành công bước đầu của kênh *Dark Asia with Megan* khi làm về châu Á | Trung bình |
| **Assumption** | Bộ công cụ AI hiện nay đủ năng lực hỗ trợ solo creator sản xuất video trong $\le 14$ giờ | Cần kiểm chứng qua benchmark (`EPIC-001B3`) và pilot video (Gate 3) | Đang kiểm chứng |
| **Unknown** | Tốc độ bắt nhịp chính xác của thuật toán YouTube đối với channel mới tạo từ số 0 | Phụ thuộc vào dữ liệu thực tế khi xuất bản video đầu tiên | Chưa rõ |

---

## 9. Các điểm đòn bẩy hệ thống (Leverage Points) theo Donella Meadows

Để hệ thống `AMN-1` vận hành tự động và hiệu quả, solo creator cần tác động vào **3 Điểm đòn bẩy cấp cao nhất**:

### 9.1 Điểm đòn bẩy 1: Cấu trúc Luồng Thông tin (Structure of Information Flows) — Bảng Trích xuất Dữ kiện 2 Bước
- **Vị trí can thiệp:** Nằm ở mắt xích chuyển tiếp giữa `S1` (Hồ sơ thô) và `S2` (Kịch bản).
- **Cơ chế can thiệp:** Thiết lập quy trình bắt buộc: Trước khi viết kịch bản, phải lập **Bảng Trích xuất Dữ kiện (Fact-Extraction Table)** bao gồm: (1) Tọa độ & Độ cao chính xác; (2) Trục mốc thời gian (Timeline); (3) Điều kiện thời tiết & Nhiệt độ; (4) Thuật ngữ y khoa/sinh tồn chuẩn xác (*Hypothermia, Paradoxical Undressing, Pulmonary Edema*).
- **Tác động hệ thống (kỳ vọng, chưa kiểm chứng):** giảm rủi ro LLM hallucination (R-8) nhưng không triệt tiêu; bước đối chiếu với nguồn gốc là bắt buộc (bài học S-1).

### 9.2 Điểm đòn bẩy 2: Quy tắc Hệ thống (System Rules) — Kỷ luật Visual "Zero Press Photo"
- **Vị trí can thiệp:** Nằm ở ranh giới giữa `S3` (Media Pipeline) và `S6` (Bảo vệ Pháp lý).
- **Cơ chế can thiệp:** Đặt ra quy tắc bất di bất dịch: Tuyệt đối không sử dụng ảnh chụp báo chí, ảnh hiện trường có bản quyền. 100% visual của video phải được tạo từ: (1) Google Earth Studio (Bản đồ vệ tinh 3D); (2) Sơ đồ mặt cắt địa hình tự vẽ; (3) Ảnh AI phong cách hội họa không khí u tối (Atmospheric Illustration).
- **Tác động hệ thống:** Bẻ gãy hoàn toàn rủi ro bản quyền hình ảnh (R-2), miễn nhiễm với các agency quét bản quyền tự động, bảo vệ an toàn vĩnh viễn cho tài khoản AdSense.

### 9.3 Điểm đòn bẩy 3: Quản trị Bộ đệm (Buffer Management) — Duy trì 3 Kịch bản Gối đầu
- **Vị trí can thiệp:** Quản lý kho tồn trữ `Stock 1` (Fact Dossiers & Scripts).
- **Cơ chế can thiệp:** Luôn hoàn thành trước 3 kịch bản đã qua kiểm duyệt dữ kiện trước khi bước vào khâu sản xuất video.
- **Tác động hệ thống:** Triệt tiêu áp lực thời gian của solo creator, ngăn chặn đứt gãy lịch đăng video khi có sự cố cá nhân đột xuất, duy trì đà phân phối ổn định của thuật toán YouTube.

---

## 10. Thông số kỹ thuật bắt buộc cho Bộ công cụ AI (`EPIC-001B3`)

Từ mô hình hệ thống cụ thể của `AMN-1`, bộ tiêu chí kỹ thuật chuẩn xác (System Specifications) được xác lập để phục vụ công tác benchmark công cụ tại `EPIC-001B3`:

| Hạng mục công cụ | Yêu cầu kỹ thuật bắt buộc từ Hệ thống AMN-1 | Tiêu chí đánh giá lựa chọn |
| :--- | :--- | :--- |
| **Công cụ Dịch thuật & Trích xuất dữ kiện (S1)** | Khả năng đọc hiểu văn bản tiếng Trung chuyên ngành dã ngoại/cứu hộ; trích xuất bảng biểu thông số kỹ thuật không sai lệch số liệu. | DeepSeek V3 vs Claude 3.5 Sonnet vs Gemini 1.5 Pro. |
| **Công cụ Viết kịch bản tiếng Anh (S2)** | Văn phong tài liệu phương Tây (Documentary tone: nghiêm cẩn, khách quan, giàu kịch tính); thành thạo cấu trúc 3 hồi và cài cắm Hook 30s. | Claude 3.5 Sonnet vs GPT-4o (đánh giá qua Prompt Template chuẩn). |
| **Công cụ Giọng đọc AI / TTS (S3)** | Giọng đọc nam/nữ trầm ấm, truyền cảm, nhịp điệu tự nhiên (pacing 135–150 wpm); xuất âm thanh đạt chuẩn phát thanh quốc tế (-14 LUFS). | ElevenLabs (Voice tài liệu chuyên biệt) vs các giải pháp mã nguồn mở. |
| **Công cụ Bản đồ Địa hình 3D (S3)** | Khả năng dựng chuyển động camera 3D bay dọc theo cung đường thám hiểm hiểm trở, hiển thị rõ độ cao và địa hình vệ tinh chân thực. | Google Earth Studio (Tiêu chuẩn vàng) + After Effects / DaVinci Resolve. |
| **Công cụ Tạo ảnh AI Minh họa (S3)** | Tạo hình ảnh phong cách cinematic u tối, bão tuyết, hang động; kiểm soát độ nhất quán thẩm mỹ mà không cần vẽ chi tiết mặt nhân vật. | Midjourney v6 vs Flux.1 (chạy qua Freepik / SeaArt để tối ưu chi phí). |
| **Phần mềm Dựng phim & Xử lý Âm thanh (S3)** | Hỗ trợ biên tập nhanh, template hóa chuyển động bản đồ 3D, tự động tạo phụ đề và chuẩn hóa âm lượng BGM (-18dB). | DaVinci Resolve (Bản miễn phí / Studio) vs CapCut PC. |

---

## 11. Đánh giá Hệ quả ngoài dự kiến và Cơ chế Theo dõi (Metrics)

### 11.1 Hệ quả ngoài dự kiến (Unintended Consequences) & Phương án xử lý
1. **Bẫy Sa đà vào Bản đồ 3D (Map Perfectionism Trap):** Solo creator có thể mất cả ngày để trau chuốt từng góc cua camera trên Google Earth Studio, làm nổ tung quỹ thời gian 14h.
   - *Phương án xử lý:* Chuẩn hóa sẵn 3 góc máy mẫu (Top-down bay tổng quan, Perspective bay bám theo sườn núi, Zoom cận cảnh điểm tai nạn). Mỗi phân đoạn bản đồ chỉ cho phép làm tối đa trong 45 phút.
2. **Xung đột Thuật toán giữa Long-form và Shorts (Algorithmic Audience Cannibalization):** Nếu đăng Shorts bừa bãi câu view, kênh sẽ thu hút tập khán giả thiếu kiên nhẫn, làm kéo tụt `AVD` khi họ bấm vào video dài.
   - *Phương án xử lý:* Shorts chỉ đóng vai trò là "Teaser Trailer" (45–60s) trích đúng đoạn cao trào nhất và đặt link điều hướng trực tiếp sang video dài; không làm Shorts nội dung độc lập tạp nham.

### 11.2 Bộ chỉ số Cân bằng (Balanced Metrics Dashboard)
- **Chỉ số Kết quả (Outcome Metrics):**
  - Tổng số giờ xem hợp lệ tích lũy (`Qualified_Watch_Hours` $\rightarrow$ Đạt 8.000h).
  - Trạng thái phê duyệt YPP nhóm chia sẻ quảng cáo (AC1).
- **Chỉ số Dẫn dắt (Leading Indicators):**
  - `Hook_Retention_30s`: ngưỡng chưa có nguồn, đặt sau khi có số đo của video thử (Q-014).
  - `Average_View_Duration (AVD)` $\ge 8$–10 phút (tương đương $\ge 50\%$ thời lượng).
  - Tần suất xuất bản: Đều đặn 1 video / 7–10 ngày.
- **Chỉ số Rào chắn Bảo vệ (Guardrail Metrics):**
  - `Solo_Hours_Per_Video` $\le 14$ giờ (không được vượt hạn mức C3).
  - Số gậy bản quyền (Copyright Strikes) = 0.
  - Tỷ lệ nội dung sử dụng ảnh báo chí có bản quyền = 0%.

---

## 12. Kết luận và Bước chuyển tiếp

Phân tích Tư duy Hệ thống chuyên sâu cho ngách **`AMN-1`** gợi ý rằng: Đây là một mô hình có cấu trúc hợp lý trên lý thuyết nhờ **Lợi thế chênh lệch thông tin xuyên biên giới (`S0`)** và **Bản năng sinh tồn tiến hóa của con người (`S7`)**, và theo giả thuyết này sẽ khó cạn nguồn và có RPM cao (\$5.00–\$9.50); cả hai là Assumption, chưa có số đo hay nguồn hợp lệ (SRC-24 ⚠️). 

Điểm nghẽn sống còn duy nhất của toàn bộ cỗ máy nằm ở **Công suất thời gian của Solo Creator (`S6` / C3)** và **Độ chính xác dữ kiện chống Hallucination (`S1`)**.

**Bước chuyển tiếp:**
Mô hình hệ thống này cung cấp toàn bộ thông số đầu vào chuẩn xác để kích hoạt ngay:
1. **`EPIC-001B3`:** Tiến hành benchmark thực nghiệm bộ công cụ AI (DeepSeek vs Claude cho dữ kiện; ElevenLabs cho voice; Google Earth Studio cho bản đồ 3D; Midjourney/Flux cho visual) và tính toán chi phí hàng tháng tối ưu cho owner.
2. **`EPIC-001B4`:** Thiết lập quy chuẩn biên tập, bản quyền visual và quy định gắn nhãn AI trước khi bước vào sản xuất pilot video tại Gate 3 (De-risk).

---

## 13. Rà soát 2026-11-03: hệ thống này có hợp lý không, cần thêm gì

**Kết luận ngắn:** khung hợp lý (từ nguồn tới dòng tiền, có vòng lặp và giới hạn công suất), nhưng đây là một **mô hình định tính chưa có số đo**: hầu hết con số trong đó là giả định chưa có nguồn. Nó chưa dùng bằng chứng của Gate 3 (giờ làm thật, chi phí thật, kết quả quét thật).

**Điểm yếu và việc cần làm:**

| ID | Vấn đề | Việc cần làm |
| :--- | :--- | :--- |
| ST-1 | Tồn kho nguồn "vô tận" (S0) chưa có bằng chứng; vụ Bạch Ngân đã có ít nhất bốn video tiếng Anh, nên kho vụ chưa có tiếng Anh nhỏ hơn mô tả, và đối thủ làm cạn nó | Thêm tồn kho "vụ có tài liệu chính thức mà chưa có video tiếng Anh" và dòng chảy rút bởi đối thủ; đếm thật ở De-risk. `TODO → De-risk phase` |
| ST-2 | Thiếu bên liên quan: gia đình nạn nhân và những người bị nêu tên (rủi ro đạo đức và khiếu nại); kênh đối thủ; bộ phận xét duyệt kiếm tiền (khác thuật toán gợi ý); chủ sở hữu bản quyền của báo cáo và bài viết nguồn | Thêm vào Stakeholders và §2.2 với động cơ MV-n |
| ST-3 | Thiếu biến số: CTR, chất lượng tiêu đề và hình thu nhỏ, nhịp đăng, số subscriber, trạng thái kiếm tiền (xanh hay vàng) | Thêm vào §4 kèm cách đo |
| ST-4 | Thiếu vòng cân bằng: nhàm chán của khán giả sau vài video (câu hỏi phản biện số 2 trong quy trình); cạn nguồn; rủi ro "nội dung lặp theo khuôn mẫu" khi sản xuất hàng loạt bằng AI (R-1); phản ứng của cộng đồng và gia đình | Thêm vào §6 |
| ST-5 | Vòng R1 (số liệu đúng → bình luận chuyên sâu → thuật toán mở rộng) là giả thuyết; SRC-7 nói gợi ý dựa trên hành vi xem, đánh giá, khảo sát hài lòng và uy tín kênh, không nói bình luận | Gắn nhãn Hypothesis, kiểm bằng analytics |
| ST-6 | Các độ trễ (4–8 tuần, 8–12 video, dưới 500 view mỗi video, 3–5 tháng, điểm uốn ở video 15–20) lấy từ SRC-14 ⚠️ chưa kiểm chứng; độ trễ thanh toán ghi 21–51 ngày ở đây nhưng 21–56 ngày ở Discover | Gắn Assumption; thống nhất hoặc bỏ số |
| ST-7 | Phân hệ giữ chân (§3.4) dựa vào lập luận về "hệ limbic" không có nguồn; không có cơ chế cho MV-4 (bài học) | **Đã làm 2026-11-03**: đánh giá lại 10 nhận định (PSY-1 đến PSY-10) và cập nhật sau khi tìm nguồn (SRC-58 đến SRC-66), liệt kê vùng xám (G-1 đến G-7), đề xuất danh sách kiểm tra bài học (L-1 đến L-5), thêm 11 bẫy cần tránh (TR-12 đến TR-22) |
| ST-8 | Mô hình có biến số và ngưỡng (AVD 8–10 phút, Intro $\ge 65\%$, RPM) mà không biết ai đo và khi nào | Mỗi biến số cần người đo, công cụ đo, thời điểm; gắn với S-4, S-5 và Analytics |

Các việc ST-1 đến ST-8 chưa làm; chờ owner quyết định nên làm ngay hay sau pilot.
