# System Thinking — Toàn cảnh kiến trúc hệ thống 2 chiến lược

| Trường | Giá trị |
| :--- | :--- |
| Version | 1.1 (Mở rộng biên giới hệ thống S0 & S7, bổ sung vòng lặp cạn nguồn/nhờn tâm lý & chống Confirmation Bias) |
| Phase | Gate 2 — Discover |
| Thuộc Task | [EPIC-001B2](../../../../Tasks/epics/EPIC-001_project-start/completed/EPIC-001B2_system-thinking.md) |
| Phương pháp luận | Systems Thinking (Tư duy hệ thống 4 trụ cột) |
| Mục tiêu | Mô hình hóa toàn cảnh, phát hiện điểm mù, điểm nghẽn và xác lập tiêu chuẩn kỹ thuật cho công cụ |

---

## 1. Giới thiệu: Tại sao cần Tư duy hệ thống (Systems Thinking)?

Khi lựa chọn chiến lược phát triển kênh YouTube bắt đầu từ số 0, sai lầm phổ biến nhất là **Tối ưu hóa cục bộ (Local Optimization)** và **Tư duy hướng công cụ (Tool-First Thinking)** — tập trung so sánh Midjourney hay Flux, ElevenLabs hay CapCut mà không hiểu cỗ máy tổng thể vận hành ra sao.

Áp dụng mô hình **Systems Thinking** dựa trên 4 trụ cột cốt lõi:
1. **Interconnectedness (Tính tương hỗ):** Các hệ thống con (Subsystems) liên kết và tác động qua lại lẫn nhau như thế nào?
2. **Feedback Loops (Các vòng phản hồi):** Đâu là vòng lặp củng cố tích lũy tài sản (Reinforcing Loop) và đâu là vòng lặp hủy diệt (Death Loop)?
3. **Causality & Delays (Quan hệ nhân quả và Độ trễ):** Các độ trễ phi tuyến (dòng tiền, thuật toán, bản quyền) bẻ gãy các suy luận logic thông thường ra sao?
4. **Stocks and Flows (Tích trữ và Dòng chảy):** Dự án đang tích lũy tài sản vô hình (Asset Stocks) hay chỉ đang khai thác dòng tiền chộp giật (Disposable Flows)?

Tài liệu này đặt 2 chiến lược ứng viên lên bàn cân hệ thống:
- **Strategy 1: Original Remake Asset** (Kịch bản gốc, hình ảnh AI tự tạo, xây dựng tài sản số tích lũy dài hạn).
- **Strategy 2: Disposable Churn & Burn** (Re-up video ngắn Douyin/Kuaishou, lồng tiếng AI cấp tốc, đón sóng browse rồi vứt bỏ kênh).

---

## 2. Trụ cột 1: Interconnectedness (Tính tương hỗ & Biên giới hệ thống toàn diện)

Một lỗ hổng phổ biến khi lập mô hình hệ thống là **Biên giới hệ thống quá hẹp (Narrow System Boundary)** — chỉ nhìn vào dây chuyền sản xuất nội bộ (`S1` đến `S6`) mà quên mất **Mỏ nguyên liệu đầu vào thượng nguồn (`S0`)** và **Tâm lý học tiến hóa của khán giả hạ nguồn (`S7`)**. Một hệ thống kênh YouTube hoàn chỉnh bắt buộc phải bao quát sự tương tác giữa **8 Hệ thống con (Subsystems)**:

```mermaid
flowchart TD
    subgraph S0["0. Upstream Content Reservoir (Mỏ Nguyên liệu & Chênh lệch Ngôn ngữ)"]
        Res["Trữ lượng cốt truyện thô & Tốc độ tái tạo tự nhiên"]
        Arb["Rào cản ngôn ngữ độc quyền (Cross-Border Information Arbitrage)"]
        Res --> Arb
    end

    subgraph S1["1. Sourcing & Trend Intelligence"]
        Src["Khai thác nền tảng gốc (Zhihu / Bilibili / 8264 / Caixin)"]
        Filter["Bộ lọc chủ đề (Real Human Stakes / Survival / Conflict)"]
        Arb --> Src --> Filter
    end

    subgraph S2["2. Transformation & Narrative Engine"]
        Trans["Chuyển ngữ & Thích nghi văn hóa (Western Documentary)"]
        Script["Viết lại kịch bản nguyên bản 100% (Hook 30s)"]
        Filter --> Trans --> Script
    end

    subgraph S3["3. Media Generation Pipeline"]
        Voice["Tạo giọng đọc AI (Pacing, LUFS)"]
        Visual["Sinh visual art đồng nhất (Seed / Atmospheric)"]
        Edit["Dựng video, BGM (-18dB) & Phụ đề"]
        Script --> Voice & Visual --> Edit
    end

    subgraph S7["7. Human Psychology & Evolutionary Demand (Tâm lý học Khán giả)"]
        Limbic["Kích hoạt não bản năng (Sinh tồn, Tội ác, Sự thật, Đồng cảm)"]
        Hab["Độ bền cảm xúc (Chống nhờn cảm xúc / Anti-Habituation)"]
        Edit --> Limbic --> Hab
    end

    subgraph S4["4. Distribution & Algorithm Engine"]
        Thumb["Thumbnail & Title (Search-First & Curiosity Gap)"]
        Algo["Thuật toán YouTube: Retention & APV"]
        Hab --> Thumb --> Algo
    end

    subgraph S5["5. Monetization & Cashflow Subsystem"]
        YPP["Chương trình Đối tác YouTube (YPP)"]
        AdSense["Google AdSense (Đối soát & Giải ngân)"]
        Algo --> YPP --> AdSense
    end

    subgraph S6["6. Governance & Risk Isolation"]
        ID["Danh tính cá nhân (CCCD, Thuế, Bank)"]
        Policy["Chính sách Reused Content (C5 b), Advertiser-Friendly & DMCA"]
        Policy -. Giám sát .-> S4 & S5
        ID -. Bảo vệ .-> S5
    end
```

### Bóc tách các mối liên kết tương hỗ sống còn:
1. **Liên kết Thượng nguồn (`S0` $\rightarrow$ `S1` $\rightarrow$ `S2`):** Nếu mỏ nguyên liệu đầu vào (`S0`) nhỏ hẹp, không tự tái tạo hàng ngày hoặc không có rào cản ngôn ngữ bảo vệ (như việc lấy nguồn SCP/Backrooms tiếng Anh đã bị cày nát), khâu `S1` sẽ cạn kiệt sau 20–30 video. Khi đó, creator buộc phải dùng AI tự bịa chuyện từ con số 0 tại `S2`, sinh ra kịch bản rỗng tuếch ("AI Slop") làm sụp đổ toàn bộ hệ thống.
2. **Liên kết Tâm lý học và Thuật toán (`S3` $\rightarrow$ `S7` $\rightarrow$ `S4`):** Thuật toán YouTube (`S4`) không tự xem video; nó chỉ đo lường phản ứng sinh học của con người (`S7`). Nếu sản phẩm từ `S3` chỉ có hiệu ứng bề nổi (như nhiễu sóng VHS) mà thiếu nhân vật con người thật và số phận thật (`Limbic System`), khán giả sẽ bị nhờn cảm xúc tại `S7`, kéo tụt Retention tại `S4`.
3. **Liên kết giữa Kịch bản (`S2`) và Chính sách (`S6`):** Nếu khâu Transformation (`S2`) chỉ dịch thô hoặc làm nội dung vùng xám (18+, giật gân lừa dối), hệ thống lập tức kích hoạt bộ lọc Reused Content hoặc Đô la vàng tại `S6`, làm tê liệt khâu kiếm tiền (`S5`).
4. **Liên kết giữa Phân phối (`S4`) và Danh tính (`S6`):** Traffic tăng vọt đột biến kéo theo sự chú ý của bot kiểm duyệt tự động và agency bản quyền $\rightarrow$ Nếu vi phạm chính sách, án phạt tại `S6` sẽ thiêu rụi tài khoản danh tính tại `S5`.

---

## 3. Trụ cột 2: Feedback Loops (Các vòng phản hồi)

Bản chất thành bại của một chiến lược hay một ngách nội dung nằm ở sự tương tác giữa **Vòng lặp củng cố (Reinforcing Loop)** và **3 Vòng lặp cân bằng/hủy diệt (Balancing & Death Loops)**:

### 3.1 Chiến lược 1 (Remake Asset): Vòng lặp củng cố tích lũy tài sản (Reinforcing Loop R1)

```mermaid
flowchart TD
    A["Video kịch bản gốc chất lượng cao (Nguồn S0 dồi dào)"] --> B["Kích hoạt tâm lý bản năng S7: Retention 30s > 65% & APV > 50%"]
    B --> C["YouTube mở rộng phân phối Browse & Search"]
    C --> D["Tăng trưởng Subscriber trung thành"]
    D --> E["Khán giả cày lại danh mục video cũ (Back Catalogue)"]
    E --> F["Tích lũy Watch Hours & Tăng Trust Score của Channel"]
    F --> G["Doanh thu AdSense sạch (Green Dollar) thanh toán đều đặn"]
    G --> H["Tái đầu tư vào công cụ AI & tối ưu quy trình"]
    H --> A

    classDef loop fill:#e1f5fe,stroke:#0288d1,stroke-width:2px;
    class A,B,C,D,E,F,G,H loop;
```

- **Cơ chế vận hành:** Mỗi video mới được xuất bản không chỉ tự kiếm view cho chính nó mà còn kéo view cho toàn bộ thư viện video cũ đã đăng. Channel càng hoạt động lâu, doanh thu thụ động càng dày và rủi ro bị khóa tài khoản tiệm cận về 0.

### 3.2 Ba Vòng lặp Cân bằng Sinh tử (Balancing Loops B1, B2, B3)
Một hệ thống chỉ nhìn vào `R1` mà bỏ qua 3 vòng lặp cân bằng dưới đây sẽ chết bất đắc kỳ tử:
1. **Balancing Loop B1 — Giới hạn Công suất Solo (Solo Capacity Loop):** Quỹ thời gian hàng tuần của owner ([C3](../Clarify/Clarify.md#51-constraints) $\le 14$h/tuần) đóng vai trò bộ điều tốc. Nếu chọn ngách đòi hỏi 15–30h làm visual/video (như hoạt họa *All Tomorrows*), vòng lặp B1 sẽ gây kiệt sức (burnout) và làm đứt gãy lịch đăng video.
2. **Balancing Loop B2 — Vòng lặp Cạn kiệt Nguồn tư liệu (Upstream Source Depletion Loop):** Khi tốc độ xuất bản video hàng tuần lớn hơn tốc độ sinh mới của mỏ tư liệu gốc (`S0`) $\rightarrow$ Sau 20–30 video, các chủ đề hay nhất bị khai thác hết $\rightarrow$ Creator phải vét các chủ đề nhạt nhẽo hoặc dùng AI tự bịa chuyện $\rightarrow$ Chất lượng kịch bản rơi tự do, chặn đứng đà tăng trưởng của kênh.
3. **Balancing Loop B3 — Vòng lặp Nhờn cảm xúc Tâm lý (Psychological Habituation Loop):** Khi nội dung dựa vào mánh khóe thị giác lặp đi lặp lại mà không có câu chuyện số phận con người thật (như Analog Horror VHS thuần túy) $\rightarrow$ Não bộ khán giả quen dần với kích thích sau 2–3 video $\rightarrow$ Sự tò mò biến thành sự nhàm chán $\rightarrow$ Tỷ lệ xem hết video (AVD) suy giảm không phanh.

---

### 3.3 Chiến lược 2 (Churn & Burn): Vòng lặp tự hủy diệt dòng tiền (Death Loop D1)

```mermaid
flowchart TD
    A2["Tải video Douyin & Lồng tiếng AI hàng loạt"] --> B2["Đăng tải 5-10 video/ngày (Bùng nổ view ngắn hạn)"]
    B2 --> C2["Doanh thu ước tính (Estimated) nhảy cao trên Studio"]
    C2 --> D2["Lượng view lớn kích hoạt Bot AI YouTube & Agency MCN"]
    D2 --> E2["Kênh bị gắn cờ Reused Content hoặc 3 gậy DMCA"]
    E2 --> F2["Kênh bị Terminated trước ngày 21 giải ngân"]
    F2 --> G2["Google AdSense áp dụng ToS §5: Withhold 100% tiền, hoàn nhà QC"]
    G2 --> H2["Creator nhận 0 VNĐ nhưng cạn vốn mua kênh BKT và Proxy mới"]
    H2 --> I2["Hệ thống sụp đổ / Cháy tài nguyên & Blacklist danh tính"]

    classDef death fill:#ffebee,stroke:#d32f2f,stroke-width:2px;
    class A2,B2,C2,D2,E2,F2,G2,H2,I2 death;
```

- **Cơ chế vận hành:** Sự thành công về mặt hiển thị view của Churn & Burn lại chính là nguyên nhân kích hoạt sự sụp đổ của nó. Càng viral nhanh bao nhiêu thì thời gian sống sót của kênh càng bị rút ngắn bấy nhiêu.

---

## 4. Trụ cột 3: Causality & Delays (Quan hệ nhân quả và Độ trễ phi tuyến)

Trong các hệ thống số, nguyên nhân và kết quả thường bị ngăn cách bởi các khoảng trễ thời gian (Time Delays). Đánh giá sai độ trễ là nguyên nhân dẫn đến 90% các quyết định đầu tư sai lầm:

```mermaid
sequenceDiagram
    autonumber
    actor Creator as Solo Creator
    participant Studio as YouTube Studio (Views/Stats)
    participant AdSense as Google AdSense Engine
    participant Bank as Tài khoản Ngân hàng
    participant Bot as AI Scanner & MCN Bots

    Note over Creator,Studio: Giai đoạn 1: Tháng N (Ngày 1 - 30)
    Creator->>Studio: Xuất bản video hàng ngày
    Studio->>Studio: View tăng mạnh, hiển thị Doanh thu ước tính (Estimated)
    Note over Studio: Tiền chỉ là con số trên màn hình, CHƯA THỂ RÚT

    Note over Studio,AdSense: Giai đoạn 2: Tháng N+1 (Ngày 7 - 12)
    AdSense->>Studio: Rà soát lưu lượng ảo (Invalid Traffic audit)
    AdSense->>AdSense: Chốt sang số dư chính thức (Finalized Balance)
    Note over AdSense: Vẫn chưa thể rút, chờ cửa sổ thanh toán

    Note over Creator,Bank: Giai đoạn 3: CỬA SỔ TỬ THẦN (Ngày 13 - 21)
    alt Kịch bản Churn & Burn (Bị quét)
        Bot->>Studio: Phát hiện Reused Content / DMCA Strike
        Studio->>AdSense: Kênh bị Terminated / Vô hiệu hóa
        AdSense->>AdSense: Kích hoạt ToS §5: Withhold & Clawback toàn bộ tiền
        AdSense-->>Bank: Không chuyển tiền (Thực nhận = 0 VNĐ)
        Note over Creator: Mất trắng doanh thu tháng N và N+1
    else Kịch bản Remake Asset (Hợp lệ)
        AdSense->>Bank: Phát lệnh chuyển khoản Wire/EFT (Ngày 21 - 26)
        Bank-->>Creator: Tiền về tài khoản an toàn 100%
    end
```

### 3 Độ trễ cốt tử trong hệ thống:
1. **Độ trễ thanh toán AdSense (21 đến 56 ngày):** View phát sinh vào ngày 1 của tháng N phải đợi đến ngày 21 của tháng N+1 mới về ngân hàng (độ trễ 51 ngày). Mô hình Churn & Burn ảo tưởng có thể "hốt tiền trước khi bị ban", nhưng thực tế kênh hầu như luôn bị trảm trong khoảng trễ 21 ngày này.
2. **Độ trễ lập chỉ mục Cold Start (1 đến 3 tháng):** Thuật toán YouTube cần thời gian thử nghiệm phân cụm hiển thị (Impression testing) trên 15–20 video đầu tiên để hiểu tệp khán giả. Đây là độ trễ sinh học tự nhiên của cỗ máy Machine Learning; nôn nóng đổi chủ đề trong giai đoạn này (Trap TR-5) sẽ reset thuật toán về số 0.
3. **Độ trễ quét bản quyền (Copyright Sweep Latency):** Các agency bản quyền (AIPLEX, Collab Asia) không quét kênh khi còn vài chục view. Họ quét theo đợt và nhắm vào các video có lưu lượng lớn. Sự yên bình trong 2–4 tuần đầu của kênh re-up chỉ là do độ trễ của hệ sinh thái bản quyền, không phải vì kênh đã "an toàn".

---

## 5. Trụ cột 4: Stocks and Flows (Tích trữ và Dòng chảy)

Mô hình quản trị tài nguyên thượng nguồn, tâm lý học và tài sản tài chính của hệ thống:

| Thành phần hệ thống | Strategy 1: Original Remake Asset | Strategy 2: Disposable Churn & Burn | Đánh giá hệ thống |
| :--- | :--- | :--- | :--- |
| **Upstream Stock (Mỏ tư liệu S0)** | Mỏ văn bản tiếng Trung khổng lồ, tự tái tạo mỗi ngày | Phụ thuộc clip viral ngắn hạn; không có chiều sâu cốt truyện | Chiến lược 1 đảm bảo nguồn cung vô tận |
| **Psychological Stock (Vốn đồng cảm S7)**| Câu chuyện số phận con người thật (Sinh tồn/Kỳ án), không nhờn | Kích thích thị giác chớp nhoáng, khán giả mau chán | Chiến lược 1 giữ chân khán giả nhiều năm |
| **Asset Stock 1 (Uy tín kênh)** | Tích lũy liên tục; Trust Score tăng dần theo thời gian | Reset về 0 định kỳ sau mỗi đợt quét | Chiến lược 1 tạo giá trị lũy kế |
| **Asset Stock 2 (Thư viện video)** | Evergreen Catalogue: Video cũ tiếp tục kiếm view 24/7 | Bị xóa sổ hoàn toàn khi kênh chết | Chiến lược 1 tạo dòng tiền thụ động |
| **Asset Stock 3 (Danh tính AdSense)** | 100% hợp pháp, sạch, đứng tên chính chủ owner | Bị đưa vào blacklist vĩnh viễn của Google | Chiến lược 1 bảo vệ tài sản pháp lý |
| **Cash Inflow (Dòng tiền vào)** | Dòng tiền thực nhận đều đặn vào ngày 21–26 hàng tháng | Dòng tiền ảo trên màn hình; thực nhận <15% | Chiến lược 1 đảm bảo thanh khoản thật |
| **Capital Outflow (Dòng vốn chi ra)** | Chi phí phần mềm AI thông thường ($30–$60/tháng) | Chi phí mua kênh BKT, mua AdSense, thuê proxy ($600–$1.200) | Chiến lược 1 tiết kiệm vốn cho solo |

---

## 6. Điểm đòn bẩy hệ thống (Leverage Points) cho Solo Creator

Theo lý thuyết Tư duy hệ thống của Donella Meadows, để can thiệp hiệu quả vào một hệ thống phức tạp, solo creator cần tác động vào các **Điểm đòn bẩy cao nhất (Highest Leverage Points)** thay vì tốn sức vào những chi tiết vụn vặt:

1. **Leverage Point 1: Chênh lệch Thông tin Xuyên biên giới & Bản năng Con người (`S0` + `S7`):**
   - *Tác động:* Khai thác mỏ tư liệu có thật về sinh tồn/điều tra đang bị khóa sau rào cản tiếng Trung (`S0`) và đóng gói thành Documentary tiếng Anh đánh trúng bản năng sinh tồn (`S7`). Đây là đòn bẩy gốc rễ giúp kênh vừa không bao giờ cạn nguồn vừa không phải cạnh tranh trực diện trên nguồn tiếng Anh đã bão hòa.
2. **Leverage Point 2: Cấu trúc Hook 30 giây đầu tiên (Nguyên tắc giữ chân tại `S4`):**
   - *Tác động:* Tăng tỷ lệ giữ chân từ 50% lên >65% ở 0:30 sẽ mở khóa đề xuất tự nhiên của YouTube với chi phí bằng **0 VNĐ**.
3. **Leverage Point 3: Gom cụm chủ đề nhất quán (Niche Clustering):**
   - *Tác động:* Xuất bản 15–20 video trong cùng 1 ngách giúp kích hoạt vòng phản hồi củng cố R1, rút ngắn thời gian Cold Start từ 6 tháng xuống còn 3 tháng.
4. **Leverage Point 4: Tách bạch tuyệt đối Kịch bản gốc với Cốt truyện (C1 Transformation tại `S2`):**
   - *Tác động:* Bẻ gãy hoàn toàn rủi ro Reused Content (C5 b) ngay từ khâu đầu vào, vô hiệu hóa mối đe dọa của các đợt quét thuật toán.

---

## 7. Yêu cầu kỹ thuật hệ thống cho bước Benchmark công cụ AI (`EPIC-001B3`)

Từ bản đồ hệ thống trên, chúng ta rút ra bộ thông số kỹ thuật chuẩn xác (System Specifications) để tiến hành benchmark công cụ AI ở task kế tiếp mà không bị lãng phí:

| Mắt xích hệ thống | Yêu cầu kỹ thuật bắt buộc từ System Map | Tiêu chí đánh giá công cụ |
| :--- | :--- | :--- |
| **Translation Engine (S2)** | Khả năng dịch ngữ cảnh giữ được sắc thái Hán-Việt hoặc tiếng Anh tự nhiên; context window đủ lớn cho truyện 2.000–4.000 từ. | Đánh giá Claude 3.5 Sonnet vs Gemini 1.5 Pro vs DeepSeek. |
| **Scripting Engine (S2)** | Khả năng trích xuất cấu trúc 3 hồi, tự động chèn Hook cao trào vào 30s đầu và ngắt cảnh chi tiết `[Scene n]`. | Đánh giá prompt template và độ nhất quán văn phong kể chuyện. |
| **AI Voice / TTS (S3)** | Khả năng kiểm soát tốc độ (140–160 wpm), hỗ trợ chèn dấu câu ngắt thở, âm sắc truyền cảm không đều đều robot. | Đánh giá ElevenLabs vs Edge-TTS vs CapCut TTS (Tiếng Việt & Tiếng Anh). |
| **Visual Art Engine (S3)** | Khả năng giữ nhất quán gương mặt nhân vật hoặc bối cảnh thiên nhiên/điều tra qua Seed / Image Reference; chi phí 25–40 ảnh/video. | Đánh giá Midjourney vs Leonardo AI vs Flux (Freepik / SeaArt). |
| **Editing & Audio (S3)** | Tự động tạo phụ đề karaoke tương phản cao; hỗ trợ chuẩn hóa âm thanh -14 LUFS và sidechaining BGM tự động. | Đánh giá CapCut PC (Free/Pro) vs Premiere Pro. |

---

## 8. Kiểm soát Thiên kiến Nhận thức (Cognitive Bias Safeguards — Chống Confirmation Bias & Narrow Boundary)

Bài học thực tiễn trong quá trình phân tích dự án cho thấy: Ngay cả khi đã áp dụng Systems Thinking, người lập kế hoạch vẫn có thể rơi vào **Confirmation Bias (Thiên kiến xác nhận)** và **Streetlight Effect (Hiệu ứng tìm chìa khóa dưới ánh đèn đường)** nếu biên giới hệ thống bị vẽ thiếu!

### 8.1 Giải phẫu cơ chế phát sinh lỗi Confirmation Bias trong phân tích hệ thống
Khi nảy ra một ý tưởng có vẻ hấp dẫn bề nổi (ví dụ: *"Làm Analog Horror VHS hoặc Sci-Fi Lore bằng tiếng Anh vì dễ dựng visual và RPM cao"*), thiên kiến xác nhận sẽ thao túng quá trình phân tích qua 3 bước:
1. **Thu hẹp biên giới hệ thống (Boundary Truncation):** Vô tình cắt bỏ `S0 (Trữ lượng nguồn tư liệu)` và `S7 (Tâm lý học con người)` khỏi sơ đồ hệ thống, chỉ giữ lại khâu `S3 (Dựng video)` và `S5 (RPM lý thuyết)`.
2. **Thiết kế trọng số thiên vị (Biased Matrix Weighting):** Đặt trọng số cực lớn cho tiêu chí "Tốc độ dựng visual" (35%) và "RPM lý thuyết" (25%) — vốn là 2 điểm mạnh nhất của phương án ưa thích — trong khi trọng số cho "Độ dồi dào nguồn tư liệu" và "Độ bền tâm lý khán giả" bằng **0%**.
3. **Bỏ qua bằng chứng bác bỏ (Ignoring Disconfirming Evidence):** Không đặt câu hỏi tại sao các kênh thành công trong ngách đó phải mất hàng tháng dựng 3D thủ công, hoặc nguồn tư liệu lấy ở đâu sau video thứ 20.

### 8.2 Giao thức Kiểm toán Bắt buộc (Mandatory Falsification & Red-Team Protocol)
Để ngăn chặn vĩnh viễn lỗi Confirmation Bias trong mọi quyết định chọn ngách, chọn công cụ hoặc thiết kế quy trình, mọi Ma trận Quyết định trong dự án bắt buộc phải vượt qua **3 Câu hỏi Bác bỏ (Falsification Questions)**:
1. **Kiểm toán Thượng nguồn (`S0/S1` Upstream Audit):** *"Ở video thứ 50, nguyên liệu thô lấy từ đâu? Mỏ nguyên liệu đó có tự sinh mới hàng ngày không, và tại sao các đối thủ bản xứ lại chưa cày nát nó?"* (Nếu phải dùng AI tự bịa chuyện từ con số 0 $\rightarrow$ Bác bỏ ngay lập tức).
2. **Kiểm toán Tâm lý học Bản năng (`S7` Limbic Audit):** *"Nội dung này đánh vào bản năng tiến hóa nào của con người (Sinh tồn, Tội ác, Sự thật, Công lý)? Có nhân vật con người cụ thể và số phận thật để khán giả đồng cảm không, hay chỉ là hiệu ứng thị giác dễ gây nhờn cảm xúc sau 3 video?"*
3. **Kiểm toán Phản chứng (Pre-Mortem Falsification):** *"Giả sử 6 tháng nữa phương án này thất bại thảm hại, nguyên nhân số 1 giết chết nó là gì? Nguyên nhân đó đã được gắn trọng số bao nhiêu phần trăm trong ma trận đánh giá?"*
