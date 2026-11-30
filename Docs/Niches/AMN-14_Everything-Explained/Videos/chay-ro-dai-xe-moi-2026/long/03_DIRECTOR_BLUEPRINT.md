# 03 — Bản Thiết kế Đạo diễn (Director Blueprint — Pilot 01 `Level 1 KNOW`)

<!-- SCHEMA: DIRECTORS_BLUEPRINT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** Xe máy mới mua: 3 điều cần biết trong những km đầu (`chay-ro-dai-xe-moi-2026` · **Pilot 01 — Cấp 1 `KNOW`**)
- **Định dạng:** Bản dài 16:9 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Đạo diễn (`ACTIVE_DIRECTING_PROFILE`):** `Profile B: Long 16:9` (thời lượng tự nhiên theo nội dung & bằng chứng theo [D-163](../../../../../Decisions/D-163_remove-long-form-duration-cap-natural-runtime.md); tham chiếu lập kế hoạch tạm thời `~6–8 phút`, mốc mở `~0–30 s` và chuyển chặng `~2–3 phút` chỉ mang tính tham khảo nhịp)
- **Ngách:** `AMN-14_Everything-Explained` (`ConMeoBietBoi` · `TOPIC-09`)
- **Phiên bản:** `v0.5` (2026-11-30, hai engine theo D-190, đầu vào 01 v0.7) · lịch sử `v0.4` *(Thiết kế lại từ đầu cho **Pilot 01 — Cấp 1 `KNOW`** theo [01_EDITORIAL_DIRECTION.md](../01_EDITORIAL_DIRECTION.md) `v0.6`, [02_SOURCE_DOSSIER.md](../02_SOURCE_DOSSIER.md) Revalidated 2026-11-27 & [D-170](../../../../../Decisions/D-170_amn14-two-mode-editorial-and-know-understand-apply-clusters.md))*
- **Ngày lập:** 2026-11-27 <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-3` / 🔴 `HG-1`
- **Trạng thái:** 🟡 Chờ Owner duyệt (HG-1) — v0.5 đạt rà độc lập phạm vi Edutainment (TASK-022, 2026-11-30) <!-- ENUM: "🟡 Draft", "🟡 Chờ Owner duyệt (HG-1)", "🟢 Owner đã duyệt (HG-1)" -->

---

## 1. Tuyên ngôn Đạo diễn & Tính khả thi

- **Trải nghiệm chủ đạo:** Cùng ConMeoBietBoi nhận một chiếc xe mới, nhận ra sự bất tiện của việc chăm cả xe bằng một công thức và khám phá ba hệ thống với ba logic riêng. Kiến thức đưa người xem tới quyết định an toàn; tình huống, hình tự hé lộ điều khác biệt và phản ứng tỉnh của kỹ sư làm hành trình có cá tính. Không đóng vai thầy giảng hay người bắt lỗi khán giả; không diễn hành vi lái nguy hiểm. Giá trị thưởng thức là ý đồ chưa thử, không phải kết quả đo.
- **Điều kiện đầu vào:**
  - `01_EDITORIAL_DIRECTION.md` `v0.7` (`🟢 QG-1 PASS — phạm vi Edutainment đã rà` — Chế độ A Cụm 3 cấp, tập **Pilot 01 Cấp 1 `KNOW`**).
  - `02_SOURCE_DOSSIER.md` (`🟢 QG-2 PASS` Revalidated 2026-11-27 — `18` nguồn `SRC-486..503`, `0` `Tier C`, Bảng khóa biên giới `§1.1` ưu tiên thị trường Việt Nam và giữ phạm vi chặt cho `F-04..F-06`, `F-08`, `F-10`, `F-11`, `I-01..I-06`).
  - Kế thừa Layer 0 của `AMN-14`: [00_PROJECT_CONSTITUTION.md](../../../rules/00_PROJECT_CONSTITUTION.md) (trung thực `Confirmed/Inferred/Unknown`, chuẩn tiếp nhận lớp 9, `[RED-01..09]`), [01_EDITORIAL_RULES.md](../../../rules/01_EDITORIAL_RULES.md) (`§3.2` `D-170`, `§5` Mechanism Modeling, `[ED-07]` cho Cấp 1 không cấm thuật ngữ giả tạo), [02_EVIDENCE_RULES.md](../../../rules/02_EVIDENCE_RULES.md) (`T4/T5` là ngôn ngữ thị giác chính hợp lệ), [03_STYLE_GUIDE.md](../../../rules/03_STYLE_GUIDE.md) (giọng thật + lộ mặt/bàn tay Hybrid `Q-035`, đồ họa `PRO-007` [D-155](../../../../../Decisions/D-155_pro007-html5-svg-gsap-playwright-motion-overlay.md)).
- **Ràng buộc định dạng & ngách:** Khung hình `16:9`, tiếng Việt (`Domestic-VN`), thời lượng tự nhiên theo độ sâu khái niệm Cấp 1 (tham chiếu `~6–8 phút`, `D-163`), `0` dữ kiện phóng đại, không dùng số km phanh ô tô (`VD-08`), không suy diễn động cơ bán hàng (`I-06`), không đối chiếu ngang `500 km` Honda VN với `1.600 km` Exciter Maldives như cùng một giai đoạn (`F-06`), không chèn liên kết chéo sang video Cấp 2/Cấp 3 khi các tập đó chưa phát hành (`D-170`).
- **Phụ thuộc trọng yếu:** **`Không — Dùng năng lực dựng hiện có`** (`vidkit` + engine đồ họa `PRO-007` [D-155] + cảnh quay Hybrid ngoài đời thật trên xe máy và HDSD giấy của owner `VA-21..VA-26`; chưa cần hoạt ảnh vi mô nặng của Cấp 2).

---

## 2. Trục Nội dung & Điểm tựa

| Trục áp dụng (dẫn Layer 0 `00_PROJECT_CONSTITUTION.md`) | Điểm tựa cụ thể | Quan hệ với câu chuyện và mã bằng chứng |
| :--- | :--- | :--- |
| **`Macro Axis` (Hệ thống & Nguyên lý tầng cao)** | **Mô hình 3 hệ thống tách biệt (`MÁY · LỐP · PHANH`)** và **2 lớp quyết định** (*Nguyên tắc an toàn dùng chung* vs *Thông số phụ thuộc mẫu xe*) | Giúp khán giả thấy chiếc xe mới không vận hành theo một cơ chế đồng nhất (`F-01`, `F-04..F-12`, `I-01..I-05`) và biết cách tự phân loại lời khuyên thành 4 nhóm rõ ràng (`I-04`, `I-06`, `F-13`). |
| **`Micro Axis` (Khoảnh khắc nhận xe & Góc nhìn kỹ sư)** | Tình huống thực tế khi **vừa dắt một chiếc xe máy mới nhận về nhà** cùng quyển HDSD giấy và góc quay trực tiếp xe thật (`VA-21..VA-26`) | Neo mọi khái niệm trừu tượng vào chiếc xe người xem đang nhìn và chạm vào (`tay ga`, `lốp xe`, `đĩa phanh`, `đồng hồ ODO`, `sổ tay theo xe`), giữ đúng chất người thật kỹ sư cơ điện tử (`Q-035`, `SRC-480`). |

**`[HUM-SCHEMA]`:** `N/A — Điểm tựa là tình huống phổ thông nhận xe máy mới và góc nhìn kỹ sư hệ thống của chủ kênh` (không sử dụng nhân vật cụ thể hay bịa đặt câu chuyện/tâm lý người mua xe đại diện, tuân thủ `[RULE-03-HUMAN-SCHEMA]` và `[RED-03]`). Các quan điểm diễn đàn (`SRC-501`, `SRC-502`) chỉ được nêu như giả thuyết/thói quen được thảo luận công khai (`U-01`, `U-02`, `H-01`), không mặc định mọi khán giả đều tin sai.

### 2a. Mô hình Hóa Cơ chế Tầng cao (`01_EDITORIAL_RULES.md §5` — Bước `0` + `8` Câu hỏi cho Cấp 1)

| Bước / Câu hỏi (`AMN-14 §5`) | Xác lập ở độ sâu Khái niệm Cấp 1 (`KNOW`) | Ranh giới để dành cho Cấp 2 (`UNDERSTAND`) & Ghi chú bằng chứng |
| :--- | :--- | :--- |
| **0. Đối tượng, biến thể & biên giới** | Phân tách **xe máy xăng** (xe số, tay ga CVT, côn tay — dùng động cơ đốt trong, dầu bôi trơn, làm mát gió hoặc dung dịch `F-01`, `F-09`) vs **xe máy điện** (không piston/dầu động cơ nhưng có yêu cầu điều khiển tay ga, lốp, phanh và lịch kiểm tra riêng của hãng `F-10`). Khóa tách biệt **3 hệ thống: Máy · Lốp · Phanh**. | Không dạy bảo dưỡng chi tiết từng đời xe (thuộc Cấp 3); không gộp cơ chế làm một. |
| **1. Thành phần chính của bài toán km đầu** | 3 cụm độc lập trên xe: **(A) Động cơ & Truyền động** (chính với xe xăng), **(B) Lốp xe**, **(C) Phanh trước/sau**. | Chỉ gọi tên chức năng ở mức đủ hiểu an toàn; không giải phẫu chi tiết vòng xéc-măng khí/dầu. |
| **2. Chức năng & trạng thái ban đầu** | • **Động cơ xăng mới (`F-02`, `F-04`):** các bề mặt kim loại mới cần giai đoạn vận hành kiểm soát để làm việc ổn định cùng dầu bôi trơn.<br>• **Lốp mới (`F-11`):** bề mặt cao su đúc ban đầu còn độ bóng khuôn/chưa ăn nhám mặt đường (và ở một số hãng như Michelin còn lớp tách khuôn).<br>• **Phanh mới (`F-12`):** má phanh và đĩa/trống phanh mới cần tiếp xúc đều dần qua phanh êm. | Chi tiết mặt cắt `crosshatch 30°–60°` và 3 bước `plateau honing` chỉ nhắc tồn tại ở mức khái niệm rút ngắn rà khớp (`F-04`), dành trọn phân tích vi mô cho Cấp 2. |
| **3. Các hệ thống tương tác (và KHÔNG dùng chung cơ chế)** | Động cơ phụ thuộc **dầu + gió/dung dịch làm mát + biến thiên tải/vòng tua** (`F-07..F-09`, `I-01`, `I-02`). Lốp phụ thuộc **ma sát tiếp xúc dần với mặt đường** ở tốc độ/góc nghiêng kiểm soát (`F-11`). Phanh phụ thuộc **lực bóp phanh êm ngắt quãng** tránh quá nhiệt/phanh gấp (`F-12`). Tuyệt đối **không dùng chung** một cơ chế tải–nhiệt cho cả 3 (`I-05`). | Làm rõ xe điện không có quá trình chạy rà động cơ đốt trong nhưng vẫn có bước quen lốp & kiểm soát tay ga/phanh (`F-10`). |
| **4. Chuỗi nguyên nhân – kết quả cốt lõi** | • Chạy biến thiên vừa phải, tránh hết ga/quá tải trên xe xăng (`F-07`, `I-01`, `I-02`) → giữ điều kiện nhiệt/bôi trơn ổn định trong km đầu.<br>• **Nổ máy tại chỗ quá lâu để rô-đai** (`F-08`) → thiếu gió làm mát (nhất là xe làm mát gió) và phần truyền lực không quay, có nguy cơ quá nhiệt gây hư hỏng nếu kéo dài.<br>• Phanh gấp / ôm cua gắt trên lốp & phanh mới (`F-11`, `F-12`) → giảm ổn định khi độ bám & bề mặt tiếp xúc chưa tối ưu. | Giữ đúng ranh giới phạm vi: **nổ ấm máy ngắn (`1–5 phút`)** để bôi trơn/kiểm dầu (`SRC-487 p.81`) ≠ **nổ tại chỗ kéo dài nhiều chục phút để rô-đai** (`F-08`). |
| **5. Điều kiện xuất hiện & Rủi ro thật** | Lợi ích chỉ đạt khi chạy đúng điều kiện thực tế (lái ngoài đường nhẹ nhàng, thay đổi tốc độ); gia công hiện đại như `plateau honing` giúp **rút ngắn** giai đoạn rà động cơ (`F-04`) chứ không xóa bỏ hướng dẫn ban đầu của hãng xe (`F-05`). | Không suy diễn mọi hãng lốp đều dùng cùng một loại chất tách khuôn (`F-11`). |
| **6. Các cách tiếp cận / lời khuyên cạnh tranh** | Phân loại lời khuyên ngoài đời thành **4 nhóm khách quan (`I-04`, `I-06`, `H-01`)**: (1) *Sai tài liệu/cơ chế* (nổ tại chỗ kéo dài để rô-đai); (2) *Đúng theo mẫu/thị trường cụ thể* (mốc km/vòng tua riêng); (3) *Chưa có căn cứ HDSD* (cứng `20–25 km/h` hay ép thay dầu `300 km`); (4) *Mất an toàn ngoài điều kiện* (kéo hết ga ngay trên đường phố khi lốp/phanh mới chưa quen). | Tuyệt đối không kết luận sai chỉ vì khác hãng, không suy diễn động cơ bán hàng (`I-06`). |
| **7. Điều đã biết vs Giới hạn** | Đã xác nhận mốc `500 km` lái cẩn thận & `1.000 km` thay dầu ở 3 mẫu Honda VN (`Wave Alpha`, `Vision`, `Winner X`), ranh giới xe điện `Feliz`, cảnh báo nổ tại chỗ quá lâu `Honda VN`, và nguyên tắc lốp `Michelin`/`VinFast`. Chưa có HDSD VN cho mọi mẫu Yamaha/hãng khác trong kho hiện tại (`§1.1`). | Không lấy số km phanh ô tô (`Ferodo/EBC`) áp cho xe máy (`VD-08`). |
| **8. Hình ảnh ẩn dụ trực quan (Visual Demo)** | Dùng hình ảnh **3 làn tiếp xúc khác nhau** (bánh răng/pít-tông ngâm dầu nóng · mặt cao su bám đường · má kẹp đĩa phanh) kết hợp cảnh thật chỉ trực tiếp lên tay ga, lốp xe, cụm phanh và quyển HDSD của chính chiếc xe ngoài đời. | Dễ hiểu cho học sinh lớp 9 mà không cần cấm bất kỳ từ kỹ thuật thiết yếu nào. |

---

## 3. Sáu Module Đạo diễn

### Module 1 — Hướng Sáng tạo, Narrative Engine & Lời hứa Người xem

- **Hai engine & payoff thưởng thức:** Knowledge Engine giữ bản đồ `MÁY · LỐP · PHANH` và giới hạn dossier. Entertainment Engine dùng tình huống chăm đồ mới, sự thay đổi kỳ vọng khi tách hệ thống, phát hiện bằng hình và một callback cuối. Người dẫn nêu dự đoán như dự đoán, kiểm tra và sửa, không giả trải nghiệm đã xảy ra. Payoff: cùng hình/đạo cụ từ đầu nhưng cách dùng/nhìn nay hợp lý hơn; niềm vui đến từ vỡ lẽ và đồng hành, không cần punchline ở mỗi chặng. Theo `rules/01 §1a`, `rules/03 §2a`.
- **Hướng sáng tạo của video:** Giữ trọn bản sắc `AMN-14`: giọng kể kỹ sư tò mò, gần gũi, dí dỏm với observational humor và dry humor tiết chế (`03_STYLE_GUIDE.md §2`), giải thích mức lớp 9 (`00_PROJECT_CONSTITUTION.md §2`), minh bạch `Confirmed / Inferred / Unknown` (`02_EVIDENCE_RULES.md §1`), tránh giọng giảng bài giáo điều hoặc công thức bắt lỗi giật gân (`[ED-04]`, `[ED-05]`).
- **Narrative Engine & câu hỏi trung tâm:** Khởi phát từ **tình huống thật khi vừa nhận chiếc xe máy mới** (`01_EDITORIAL_DIRECTION.md §1`), đi theo khám phá từ một công thức chung tới ba logic riêng, dùng **Mô hình Tư duy 3 Hệ thống (`Conceptual Mental Model`)** để trả lời câu hỏi trung tâm: *Trong những km đầu sau khi nhận xe mới, điều gì thực sự quan trọng ở phần Máy, Lốp và Phanh — vì sao chúng khác nhau, lợi ích–rủi ro nằm ở đâu, và đâu là nguyên tắc chung vs phần phải tra đúng theo sổ tay xe mình?*
- **Kết quả nhận thức (`Supported Payoff / Final Understanding`):** Khán giả nắm vững bản đồ `MÁY · LỐP · PHANH`, biết tại sao chạy nhẹ nhàng hợp lý vừa bảo vệ động cơ xăng vừa giữ an toàn lốp/phanh (khác hẳn xe điện), hiểu ranh giới làm ấm ngắn vs nổ tại chỗ quá lâu, và tự biết cách dùng 4 lăng kính đối chiếu mọi lời khuyên truyền miệng về quyển HDSD của chiếc xe mình (`F-01`, `F-04`, `F-05`, `F-07..F-12`, `I-01..I-06`).
- **Hướng đề xuất & đánh đổi:**

| Phương án Đạo diễn | Trải nghiệm khán giả | Mức độ khớp Cấp 1 & `D-170` | Công sức `PRO-007` & Khuyến nghị |
| :--- | :--- | :--- | :--- |
| **Phương án A (Sổ tay + Tin đồn)** | Chặt chẽ như bản tổng hợp FAQ & đối chiếu tin đồn | Dễ trượt thành hướng dẫn đọc sổ tay hoặc video bóc phốt mẹo mạng; thiếu khung tư duy tổng quát | ⚪ Không khuyến nghị |
| **Phương án B (Đề xuất — hành trình khám phá, bản đồ `MÁY · LỐP · PHANH`)** | Người xem có bức tranh lớn dễ nhớ ngay từ 3 hệ thống thật trên xe, đi từ nguyên lý → lợi ích/rủi ro → cách tự kiểm chứng lời khuyên | Khớp 100% vai trò **Cấp 1 (`KNOW`)**, tạo nền tự nhiên cho Cấp 2 (`UNDERSTAND`) & Cấp 3 (`APPLY`) mà vẫn đứng độc lập hoàn chỉnh | 🟢 **Khuyến nghị** — Dùng Hybrid cảnh thật `VA-21..26` + `5` đồ họa khái niệm gọn (`VM-K01..K05`), bảo toàn quỹ giờ đo `A33` |

- **Dấu ấn & biến thể:** Tập thử đầu tiên (`Pilot 01`) của `AMN-14` *(không có tác phẩm trước đó trong cùng ngách để so sánh trực tiếp)*. Tạo dấu ấn bằng lối trình bày trực diện bên chiếc xe máy thật ngoài đời kết hợp sơ đồ phân tách 3 hệ thống rõ ràng.

### Module 2 — Trải nghiệm, Packaging-to-Opening Bridge & Nhịp

- **Packaging và cửa mở (`PACKAGING-EVIDENCE-COMPATIBLE` → chờ khóa `PACKAGING-LOCKED` tại `HG-1`):**
  - *Tiêu đề:* `Xe máy mới mua: 3 điều cần biết trong những km đầu` (`51` ký tự) · *Thumbnail:* Owner bên xe mới + 3 thẻ rõ nét **`MÁY · LỐP · PHANH`**.
  - *Cửa mở (`~0–30 s` tham chiếu):* Hình ảnh thật cảnh dắt/đứng cạnh xe máy mới ngoài sân (`VA-21`, `VA-22`) → xác nhận thẳng phạm vi *những ki-lô-mét đầu tiên* (không hứa toàn bộ vòng đời xe) → tình huống chăm đồ mới cho phép người dẫn tự trào nhẹ (tình huống dàn dựng minh họa, không gán hành vi chung cho khán giả) → đặt ngay 3 hệ thống lên màn hình (`MÁY · LỐP · PHANH`) làm la bàn cho cả video. Không dùng câu mở giật gân hay nghịch lý giả tạo.
- **Nhịp & cầu nối độc lập:** Nhịp trò chuyện có biến thiên: quan sát → dự đoán → khám phá → phản ứng tỉnh → giải thích rõ; đoạn an toàn nói trực tiếp, có chuyển cảnh đều giữa người dẫn/xe thật (`T6`) và sơ đồ khái niệm (`T4/T5`), biến chuyển nhịp theo 5 chặng tự nhiên (tham chiếu tổng `~6–8 phút`, không kéo dãn hay cắt xén gượng ép). Độc lập 100%: trả lời đủ nguyên tắc chung và cách tự tra cứu ngay trong tập này.
- **Kết & hành động sau câu chuyện:** Quay lại đạo cụ/tình huống mở với cách nhìn khác (callback hình, không thêm asset bắt buộc), rồi khép bằng **Khung 3 câu tự kiểm độc lập** (*Tôi đang đi xe xăng hay điện? · Tôi đã tách việc giữ máy, giữ lốp và giữ phanh êm chưa? · HDSD mẫu xe mình ghi mốc vận hành & bảo dưỡng nào?*). Gợi mở khái niệm nhẹ rằng cơ chế vi mô bên trong động cơ là câu chuyện thú vị khác của giải phẫu kỹ thuật, **không** gắn link hay hứa hẹn tập Cấp 2/Cấp 3 cụ thể cho tới khi các tập đó được sản xuất (`D-170`). Có thể kết thúc bằng lời mời bình luận gọn mẫu xe khán giả đang đi (*giúp thu thập dữ liệu nhu cầu thực tế cho Cấp 3 sau này*).

### Module 3 — Trình tự Thông tin, Khả năng hiểu & Tiến triển

| Chặng | Người xem học gì và vì sao quan trọng | Giá trị, kỳ vọng/cảm xúc & lý do đi tiếp | Bằng chứng & Cấp thông tin |
| :--- | :--- | :--- | :--- |
| **Chặng 1: Tình huống nhận xe & Bản đồ `MÁY · LỐP · PHANH`** | Định vị phạm vi km đầu; nhận ra xe mới không phải một khối đồng nhất mà là **3 hệ thống có logic thích ứng khác nhau**; định nghĩa gọn ranh giới xe xăng vs xe điện | Nhận ra tình huống chăm đồ mới; sự bất tương xứng nhẹ ở người dẫn tạo gần gũi. Bản đồ tách ba phần đặt câu hỏi điều gì không thể gom chung; khung tư duy tổng thể được giao sớm | `F-01`, `F-10`, `I-05` *(Thiết yếu)* |
| **Chặng 2: Máy & Truyền động — Vì sao cần giai đoạn đầu, Lợi ích & Rủi ro** | Trên xe xăng, giai đoạn chạy rà giúp bề mặt kim loại vận hành ổn định; công nghệ gia công hiện đại (`plateau honing`) **rút ngắn** chứ chưa xóa bỏ quy định hãng (`F-04`); tách biệt **làm ấm máy ngắn (`1–5 phút`)** với **nổ máy tại chỗ quá lâu** thiếu gió/không rà được truyền lực (`F-08`); làm rõ xe điện có yêu cầu tay ga/bảo dưỡng ban đầu riêng (`F-10`) | Sự tiện lợi của một mẹo gặp giới hạn: để hình so sánh có nhãn cho thấy điều khác biệt trước lời, người dẫn phản ứng tiết chế rồi giải thích. Hiểu rõ lợi ích vận hành êm và 2 rủi ro có thật (ép tải/ga sớm & lạm dụng nổ tại chỗ kéo dài); dùng thuật ngữ vừa đủ (có giải thích ngắn bằng chức năng), nhường cơ chế vi mô cho Cấp 2 | `F-02`, `F-04`, `F-07..F-10`, `I-01`, `I-02` *(Thiết yếu)* + `F-03` *(Hỗ trợ nhẹ nếu cần)* |
| **Chặng 3: Lốp mới & Phanh mới — Hai cơ chế hoàn toàn tách biệt** | **Lốp mới:** bề mặt cao su đúc ban đầu còn bóng khuôn, chưa ăn nhám với mặt đường (*và tùy quy trình hãng như Michelin có thêm chất tách khuôn*), nên bám đường ban đầu chưa tối đa (`F-11`). **Phanh mới:** má và đĩa cần bóp phanh êm để ăn khớp bề mặt và tránh quá nhiệt (`F-12`) | Đồ họa bỏ nhánh động cơ piston khi chuyển sang xe điện nhưng giữ lốp/phanh: phát hiện bằng hình, không tạo kết luận xe điện không cần chăm sóc ban đầu. Giải quyết rủi ro an toàn trực tiếp ngoài đường (trượt bánh khi cua/phanh gấp), nhấn mạnh chúng **độc lập với máy xăng** — xe điện cũng cần chú ý | `F-11`, `F-12`, `I-05` *(Thiết yếu)*; tuyệt đối không dùng số km phanh ô tô `VD-08` |
| **Chặng 4: Nguyên tắc chung vs Thông số theo xe & 4 Lăng kính đọc Lời khuyên** | So sánh ngay trên **mẫu xe Việt Nam** (`Wave Alpha`, `Vision`, `Winner X` ghi `500 km` lái cẩn thận + `1.000 km` thay dầu; `VinFast Feliz` kiểm tra từ `1.000 km / tháng 1`) và chỉ ra vì sao HDSD khác nhau chia chặng khác nhau (`F-05`, `F-06` giữ rõ giới hạn `SRC-490`). Giới thiệu **4 nhóm phân loại lời khuyên** (*sai · đúng theo mẫu/điều kiện riêng · chưa có căn cứ HDSD · mất an toàn ngoài điều kiện*, `I-04`, `I-06`, `H-01`) | Người dẫn kiểm một dự đoán và phân loại lại theo tài liệu; cái thú là thấy điều kiện quyết định đáp án, không phải chê người hỏi. Không hứa miễn nhiễm với mọi thông tin sai | `F-05`, `F-06`, `F-13`, `I-03`, `I-04`, `I-06`, `H-01`, `U-01`, `U-02` *(Thiết yếu)* |
| **Chặng 5: Khung tự quyết định Độc lập** | Đúc kết 3 câu hỏi tự kiểm để người xem tự áp dụng ngay trên chiếc xe của mình + lời mời góp ý mẫu xe đang chạy | Trở lại tình huống/đạo cụ đầu với ý nghĩa mới; payoff thưởng thức và hiểu biết gặp nhau. Tự quyết định trong phạm vi tập, không phụ thuộc tập sau | `F-05`, `F-07`, `F-10..F-12`, `I-04` *(Thiết yếu)* |

### Module 4 — Bản sắc Hình ảnh, Tư liệu & Visual Payoff

- **Khám phá bằng hình:** dùng chính VM-K01..05 và đạo cụ Hybrid đã dự kiến; hình thay đổi trước lời giải thích khi cần người xem tự phát hiện, không buộc mọi chặng có twist. Visual comedy là cách người dẫn tương tác với các lựa chọn/đạo cụ; sơ đồ và diễn xuất không chứng minh cơ chế. VA-21..26 chưa được xác minh đã quay; từng asset vẫn cần kiểm tại Tầng 6/8. Nếu thiếu, dùng tay/đạo cụ sẵn có với minh họa phân biệt rõ, giữ phát hiện và callback bằng bố cục, không thêm công cụ.
- **Ngôn ngữ thị giác:** Giao thoa giữa **cảnh quay thực tế chân thực (`T6` Hybrid)** ngoài xe máy thật của owner (`VA-21..VA-26`) và **đồ họa khái niệm tối giản nền tối (`T4/T5 PRO-007`)** (`03_STYLE_GUIDE.md §1`). Mọi sơ đồ khái niệm đều mang nhãn *"Minh họa khái niệm"* rõ ràng (`[RED-04]`). Không dựng ảnh AI hiện trường, không chụp màn hình blog/cửa hàng có bản quyền (`Tier C = 0`).
- **Điểm nhìn thấy được & Kiểm định Sẵn sàng (`[RULE-03-CREATIVE-FEASIBILITY]`):**

| Khám phá / Khái niệm cần thấy | Hình cần thấy, Loại thể hiện & Mã Claim / Asset | Sẵn sàng / Quyền / Nhãn công khai | Tầng phụ trách & Phương án dự phòng (`Fallback`) |
| :--- | :--- | :--- | :--- |
| **1. Bản đồ 3 hệ thống tách biệt (`MÁY · LỐP · PHANH`)** | Cảnh Hybrid đứng cạnh xe thật (`VA-21`) cắt sang thẻ `PRO-007` `VM-K01` `[T4-EXPLANATORY]` tách 3 khối độc lập (kèm nhánh `Xăng vs Điện`) — dựa trên `F-01`, `F-10`, `I-05` | `VA-21` tự quay (`Tier B` 🟢) + `VM-K01` đồ họa dự kiến (`D-155`) · Nhãn *"Minh họa khái niệm"* | Tầng 6 thiết kế storyboard; Tầng 8 render `PRO-007` (`Fallback`: thẻ bảng SVG tĩnh trong `vidkit`) |
| **2. Logic động cơ, làm ấm ngắn vs nổ tại chỗ quá lâu** | `VA-23`/`VA-24` (tay ga, đồng hồ ODO) + `VM-K02` `[T4/T5]` trực quan hóa dòng khí/gió làm mát khi xe chạy vs đứng yên & truyền lực đứng im (`F-04`, `F-07..F-09`) | `VA-23/24` tự quay (`Tier B` 🟢) + `VM-K02` đồ họa dự kiến · Nhãn *"Minh họa cơ chế làm mát"* | Tầng 6/8 render `PRO-007` (`Fallback`: sơ đồ so sánh 2 khung tĩnh trong `vidkit`) |
| **3. Cơ chế riêng của Lốp mới & Phanh mới** | Cận cảnh gai/bề mặt lốp thật (`VA-25`) và cụm đĩa–má phanh thật (`VA-26`) kết hợp `VM-K03` `[T5]` minh họa lớp bề mặt khuôn đúc cao su & tiếp xúc má–đĩa phanh (`F-11`, `F-12`) | `VA-25/26` tự quay (`Tier B` 🟢) + `VM-K03` đồ họa dự kiến · Nhãn *"Minh họa khái niệm"* | Nếu chưa kịp quay cận lốp/phanh mới tinh, `Fallback`: quay lốp/đĩa xe đang dùng kèm nhãn minh họa + `VM-K03` |
| **4. Đối chiếu mẫu xe VN & 4 nhóm phân loại lời khuyên** | Cận lật HDSD giấy (`VA-22`) + thẻ đối chiếu `VM-K04` `[T4]` (*Wave Alpha / Vision / Winner X VN* vs *VinFast Feliz*) + ma trận `VM-K05` `[T4]` **4 lăng kính đánh giá lời khuyên** ẩn danh (`F-05`, `F-10`, `F-13`, `I-04`, `I-06`) | `VA-22` tự quay (`Tier B` 🟢) + `VM-K04/K05` tự dựng (`0` ảnh chụp web `Tier C`) · Ẩn danh `[RED-02]` | Tầng 6/8 render thẻ chữ/bảng chuẩn `vidkit` + `PRO-007` |

*(Ghi chú tài sản cụm `TOPIC-09`: `VA-01` [assets/images/VA-01_faa-piston-fig1-13.jpg] và `VA-02` [assets/images/VA-02_faa-piston-assembly-fig1-14.jpg] cùng các sơ đồ `crosshatch / plateau` vi mô tiếp tục lưu giữ sẵn trong kho để phục vụ trực tiếp **Cấp 2 `UNDERSTAND`** sau Pilot 01; Pilot 01 Cấp 1 không cần đưa hoạt ảnh vi mô nặng vào để giữ nhẹ và đúng trọng tâm khái niệm.)*

### Module 5 — Bản sắc Âm thanh & Trải nghiệm Nghe

- **Thiết kế nghe:**
  - *Giọng kể:* Giọng thật của owner (`Nathan Tran`), âm sắc trò chuyện trực diện, rõ ràng, tốc độ vừa phải của `Profile B` (khoảng `130–145` từ/phút ở bản tiếng Việt). Không dùng giọng đọc AI.
  - *Nhạc nền & Tiếng động:* Nhạc nền tối giản, giữ mức chuẩn theo [D-135](../../../../../Decisions/D-135_all-channels-music-and-sfx-standard-levels.md) & [D-138](../../../../../Decisions/D-138_all-channels-music-range-12-to-26.md) để không lấn lời giải thích; kết hợp âm thanh môi trường thật nhẹ khi quay cảnh mở chìa khóa/lật trang HDSD (`T6` âm thanh thật của owner) và tiếng tick/chuyển thẻ đồ họa sạch (ghi nhận tổng hợp cho hiệu ứng giao diện, không giả làm âm động cơ thật).
- **Timing thưởng thức:** tại điểm hình hé lộ hoặc phản ứng người dẫn, cho phép người xem nhận ra chi tiết trước khi giải nghĩa. Dùng room tone khi hữu ích, không SFX báo cười bắt buộc. Nhịp chính xác và phản ứng có hợp người thật không phải thử ở read-through/preview Tầng 5–6, không suy từ still frame.
- **Silence Map:** Dự kiến đặt `2–3` **khoảng nghỉ ngắn có chủ ý (`~1.0–1.5 s` Room Tone nhẹ tham chiếu)**: (1) sau khi thiết lập bản đồ 3 hệ thống `MÁY · LỐP · PHANH` ở cuối Chặng 1, (2) sau khi tách biệt hoàn toàn Lốp/Phanh khỏi Động cơ ở cuối Chặng 3, giúp người nghe kịp hình dung và ghi nhớ ranh giới trước khi sang phần phân loại lời khuyên. Căn độ dài chính xác và đo LUFS ở Tầng 6 & Tầng 8.

### Module 6 — Góc nhìn Biên tập, Tiếp cận & Storytelling Fuel

- **Góc nhìn & nguyên liệu (`SF-n`):**
  - Áp dụng `SF-04` (ưu tiên cặp đối chiếu Việt Nam *Wave Alpha / Vision / Winner X* vs *VinFast Feliz*, chỉ nhắc `SRC-490` Maldives như ví dụ ngoài thị trường nếu cần làm rõ sự đa dạng chỉ số mà tuyệt đối không gộp giai đoạn), `SF-05` (*FAQ Honda VN 2021* về nổ tại chỗ quá lâu thiếu gió & truyền lực không rơ-đai), và `SF-06` (được tinh chỉnh: chỉ trích nguyên lý bề mặt lốp mới cần chạy tăng dần đều từ `SRC-495`/`SRC-492`, **không** khái quát mọi lốp đều có chất tách khuôn và **không** áp mốc góc nghiêng).
  - *Công khai minh bạch:* Mọi đối chiếu lời khuyên trên mạng giữ ẩn danh tên cá nhân/shop (`[RED-02]`); giữ trung lập không suy đoán động cơ thương mại (`I-06`).
- **Audience Contract (`Handoff Tầng 4–6`):**
  - Giữ chuẩn **học sinh lớp 9** (`SRC-480`): không cấm thuật ngữ kỹ thuật cần thiết (*như hệ thống truyền lực, màng dầu bôi trơn, làm mát bằng gió hay dung dịch, má phanh*), nhưng giải thích bằng chức năng/hình ảnh thực tế ngay khoảnh khắc nhắc tới.
  - Không dồn 3 thông số kỹ thuật vào cùng 1 câu nói; mọi biến thiên tốc độ, làm ấm máy ngắn vs nổ quá lâu, và khác biệt xe điện đều gắn liền một tín hiệu nhìn thấy được trên màn hình (`VA-21..26` hoặc `VM-K01..K05`).

---

## 4. QG-3 & 🔴 HG-1

Dùng bảng ACCEPTANCE gốc trong [WORKFLOW_03_DOCUMENTARY_DIRECTING.md](../../../../../Documentary-System/common/workflows/P2_directing-and-creation/WORKFLOW_03_DOCUMENTARY_DIRECTING.md).

| Mã | Kết quả và bằng chứng tại Blueprint |
| :--- | :--- |
| `[QG3-CRIT-1]` | ✅ Pass thiết kế — Đầu vào 01 v0.7, dossier giữ nguồn; §2a và Module 4 giữ phạm vi/quyền và asset dự kiến; không viết lời/shot. Rà phạm vi sửa: TASK-022. |
| `[QG3-CRIT-2]` | ✅ Pass thiết kế — Module 1 hai engine và persona rules/01 §1a, rules/03 §2a; Module 2 khớp title/thumbnail/cửa mở. Rà phạm vi sửa: TASK-022. |
| `[QG3-CRIT-3]` | ✅ Pass thiết kế — §2 giữ trục hệ thống và xe/HDSD thật; HUM-SCHEMA N/A, không bịa trải nghiệm người dẫn. Rà phạm vi sửa: TASK-022. |
| `[QG3-CRIT-4]` | ✅ Pass thiết kế — Module 5 có ý đồ nghe và timing anticipation/reveal/reaction; không tự ghi hiệu quả đã đo. Rà phạm vi sửa: TASK-022. |
| `[QG3-CRIT-5]` | ✅ Pass thiết kế — Modules 3/6 giữ chuẩn lớp 9, bối cảnh độc lập và giá trị thưởng thức theo chặng. Rà phạm vi sửa: TASK-022. |
| `[QG3-CRIT-6]` | ✅ Pass thiết kế — Module 1 so sánh hai hướng, chọn khám phá với Hybrid/VM đã dự kiến; không quota joke. Rà phạm vi sửa: TASK-022. |
| `[QG3-CRIT-7]` | ✅ Pass thiết kế — Modules 1–4 giao payoff hiểu biết và callback trải nghiệm; asset còn dự kiến, có fallback; chưa kiểm tiếng cười/giữ chân. Rà phạm vi sửa: TASK-022. |
| `[QG3-CRIT-8]` | ⚪ **Pending — chờ quyết định của Owner (`🔴 HG-1`)** |

### Khối Ký duyệt Cổng cứng `🔴 HG-1` (Owner Sign-off)

- **Ngày và lời duyệt:** *Chờ Owner duyệt (`🔴 HG-1`) trước khi mở Tầng 4 (`architect-story`)*
- **REVALIDATION_SCOPE (D-190):** đổi ý đồ trải nghiệm/người dẫn và cách tiến triển ở 01 v0.7, 03 v0.5; giữ câu hỏi, claim, cấp KNOW và nguồn. Tầng 4–8 chưa mở cho bản mới. Owner duyệt D-190 không tính là HG-1 v0.5.
- **Hướng được duyệt, phiên bản và điều kiện:** *Chờ Owner chọn/xác nhận Phương án B (`v0.5` — Pilot 01 Cấp 1 `KNOW`), Tiêu đề & Thumbnail `MÁY · LỐP · PHANH`*
- **Packaging và `REVALIDATION_SCOPE`:** *`PACKAGING-EVIDENCE-COMPATIBLE` (chỉ chuyển sang `PACKAGING-LOCKED` khi Owner ký duyệt `HG-1`)*
