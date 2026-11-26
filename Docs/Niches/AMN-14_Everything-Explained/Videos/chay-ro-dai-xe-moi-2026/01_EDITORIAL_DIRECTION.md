# 01 — Định hướng Biên tập (Editorial Direction)

<!-- SCHEMA: EDITORIAL_DIRECTION_V3 -->
- **Video:** Tại sao xe mới mua lại cần chạy rô-đai? (`chay-ro-dai-xe-moi-2026`)
- **Ngách:** `AMN-14` · *Everything Explained / ConMeoBietBoi* (`TOPIC-09`)
- **Phiên bản:** `v0.4` (Reverse-Sync Tầng 2 bổ sung lớp đối chiếu *Mạng & tin đồn vs Sổ tay hãng* [SRC-504](../../../../README.md#7-source-register), sau [SRC-484](../../../../README.md#7-source-register), [SRC-485](../../../../README.md#7-source-register), 2026-11-26)
- **Quy chuẩn áp dụng:** [Tầng 0A — Tôn chỉ & Lằn ranh đỏ](../../rules/00_PROJECT_CONSTITUTION.md) · [Tầng 0B — Quy chuẩn biên tập](../../rules/01_EDITORIAL_RULES.md) · [Tầng 0C — Quy chuẩn bằng chứng](../../rules/02_EVIDENCE_RULES.md) · [Tầng 0D — Diện mạo nghe nhìn](../../rules/03_STYLE_GUIDE.md)
- **Đối tượng khán giả mục tiêu (từ Layer 0):** `Domestic-VN` — khán giả phổ thông tò mò khám phá công nghệ/cơ chế, chuẩn hiểu **mức học sinh lớp 9, không quá học thuật** ([00_PROJECT_CONSTITUTION.md §2](../../rules/00_PROJECT_CONSTITUTION.md#2-đối-tượng-khán-giả-mục-tiêu-định-nghĩa-theo-nhu-cầu-nhận-thức), [SRC-480](../../../../README.md#7-source-register), [SRC-482](../../../../README.md#7-source-register))
- **Phân loại Series:** Standalone (Tập thử đầu tiên của `AMN-14`, [D-158](../../../../Decisions/D-158_amn14-gate2-pass-and-topic09-pilot.md))
- **Phạm vi phương tiện khóa cứng (`VD-02`, `VD-03`):** **Xe máy sử dụng động cơ xăng** tại Việt Nam — trọng tâm 3 nhóm phổ thông (**xe số phổ thông**, **xe tay ga CVT**, **xe côn tay**; mô tô PKL chỉ làm ví dụ đối chiếu khi cần). **Xe máy điện** đứng ngoài cơ chế xi-lanh–xéc-măng (chỉ định vị ranh giới ở đầu bài để tránh áp dụng nhầm).
- **Cổng chất lượng:** `QG-1`
- **Trạng thái:** 🟢 Pass (`QG-1` v0.3, 2026-11-26) — đạt sàng lọc định hướng biên tập, khung phân loại 2 trục & phạm vi sau rà soát ([SRC-484](../../../../README.md#7-source-register), [SRC-485](../../../../README.md#7-source-register)); **chỉ chốt giả thuyết điều tra & cấu trúc**, toàn bộ số liệu mốc km theo từng dòng/mẫu xe (xe số, tay ga, côn tay), khuyến nghị vận hành chính hãng và chi tiết cơ chế xi-lanh–xéc-măng phải được tải, đọc trực tiếp và khóa `F/I/H/U` tại Tầng 2 (`02_SOURCE_DOSSIER.md`) trước khi thiết kế `03_DIRECTOR_BLUEPRINT.md`.

---

## 0. Bối cảnh Phương tiện & Phạm vi Áp dụng (Vehicle Context & Applicability — `VD-03`, `SRC-485`)

Trước khi mở hộp đen động cơ, video cần **`20–30 giây` định vị nhanh** (bằng montage dáng xe quen thuộc, **không kể tên hàng chục mẫu xe và không trình bày số liệu doanh số**) để người xem Việt Nam tự xác định xe mình đang chạy nằm ở đâu và lời giải thích áp dụng đến mức nào.

### 0.1. Phân biệt 2 trục phân loại (không xếp ngang hàng sai bản chất)
- **Trục 1 — Kiểu dáng / Truyền động xe máy phổ biến tại Việt Nam:**
  1. **Xe số phổ thông** (cub/underbone — ví dụ quen thuộc để hình dung dáng xe như nhóm Wave/Sirius; hộp số cấp, truyền động xích tải).
  2. **Xe tay ga** (scooter — nhóm Vision/LEAD/SH/Janus/Vespa...; nhiều mẫu xăng dùng hộp truyền động vô cấp CVT).
  3. **Xe côn tay** (nhóm Winner/Exciter...; người lái bóp côn tay và sang số).
  4. **Mô tô phân khối lớn** (nhóm phân khối lớn đa dạng cấu hình động cơ — *chỉ tham chiếu khi cần*).
- **Trục 2 — Công nghệ động lực:** **Động cơ xăng** (đốt trong) vs **Động cơ điện** (và cấu hình hybrid nếu có).
- *Nguyên tắc biên tập bắt buộc:* **Hai trục không loại trừ nhau** — cùng là "xe tay ga" có thể chạy xăng hoặc chạy điện. Tuyệt đối không đặt "xe tay ga" ngang hàng với "xe máy điện" gây hiểu nhầm hai khái niệm cùng một cấp.

### 0.2. Bốn câu hỏi khóa phạm vi ngay trước phần cơ chế
1. **Việt Nam hiện có những nhóm xe máy phổ biến nào?** Xe số, xe tay ga, xe côn tay (và một phần mô tô phân khối lớn), chạy bằng động cơ xăng hoặc động cơ điện.
2. **Nhóm nào dùng động cơ đốt trong (động cơ xăng)?** Các mẫu xe số, xe tay ga xăng và xe côn tay — đây là trọng tâm nghiên cứu Tầng 2 và phần giải thích cơ chế chính của tập.
3. **Nhóm nào không áp dụng cơ chế chạy rà động cơ xăng?** **Xe máy điện** (dùng mô-tơ điện và pin, không có piston–xéc-măng–xi-lanh); video nhắc gọn ranh giới này để người dùng xe điện không áp dụng nguyên xi hướng dẫn của xe xăng.
4. **Video giải thích chung đến đâu và phần nào phụ thuộc từng mẫu xe?** Nguyên lý ma sát/mài khớp ở bề mặt xi-lanh xăng là chung; nhưng vì **xe số, xe tay ga CVT và xe côn tay** khác nhau về hệ thống làm mát, truyền động và thiết kế động cơ, **mốc km và giới hạn vận hành cụ thể bắt buộc căn cứ vào sổ tay từng mẫu xe**.

---

## 1. Bảy Câu hỏi Sàng lọc Chủ đề (Screening Questions)

1. **Điểm neo cụ thể (Concrete Anchor):** Trang hướng dẫn *"Chạy rà / Break-in period"* trong sổ tay theo **xe máy sử dụng động cơ xăng** cho **giai đoạn đầu theo quy định của từng nhà sản xuất** (mốc km khác nhau tùy mẫu xe và loại xe: xe số, tay ga hay côn tay), gắn trực tiếp với một chi tiết cơ khí thật bên trong động cơ: **vách xi-lanh mới không nhẵn bóng như gương mà được gia công các rãnh mài chéo có kiểm soát (`crosshatch`)** để giữ màng dầu và hỗ trợ xéc-măng piston rà khớp (thông số hoàn thiện bề mặt cụ thể khác nhau tùy thiết kế từng hãng, cần kiểm chứng nguồn kỹ thuật ở Tầng 2).
2. **Nghịch lý trung tâm 3 vế (Central Paradox — `RULE-01-PARADOX`):**
   - *Niềm tin mặc định của khán giả (Default Viewer Belief):* Nhiều người mới mua xe máy mặc định chi tiết máy mới phải càng trơn nhẵn càng tốt, "chạy rô-đai" đơn giản là chạy thật chậm và giữ đều một tốc độ thấp — và tưởng mọi xe máy mới đều áp dụng chung một mẹo như nhau.
   - *Sự thật phá vỡ (Verified Disruption — khóa chứng cứ ở Tầng 2):*
     1. Trên **xe máy động cơ xăng**, vách xi-lanh mới được cố ý tạo **vân mài chéo có kiểm soát (`crosshatch`)** — không phải vết xước lỗi gia công — nhằm hỗ trợ giữ dầu bôi trơn và giúp xéc-măng rà khớp trong giai đoạn đầu (cơ chế này không tồn tại ở động cơ điện).
     2. Về cách chạy: một số nhà sản xuất khuyến nghị tránh giữ một tốc độ cố định kéo dài và thay đổi dải tốc độ/vòng tua vừa phải trong giai đoạn đầu; đồng thời ở góc độ vận hành, biến thiên tốc độ giúp động cơ làm việc qua nhiều chế độ tải khác nhau, còn áp suất buồng đốt tham gia vào sự tiếp xúc giữa xéc-măng và thành xi-lanh trong những điều kiện kỹ thuật nhất định *(mức khẳng định từng vế và sự khác biệt giữa xe số / tay ga / côn tay tách riêng `Confirmed` / `Inferred` sau khi đọc sổ tay & giáo trình ở Tầng 2)*.
     3. Ngược lại, việc thốc ga mạnh hoặc ép tải nặng vượt ngưỡng chạy rà có thể đưa các bề mặt đang rà khớp vào điều kiện tải và nhiệt bất lợi hơn — lý do các hãng yêu cầu hạn chế ở giai đoạn đầu.
   - *Khoảng trống căng thẳng (Tension Gap):* Tại sao một bộ máy chế tạo chính xác cao lại cố tình giữ vân mài chéo trên vách xi-lanh mới — và khi đặt lên từng dòng xe máy khác nhau ở Việt Nam, hiểu đúng cơ chế đó giúp người lái tránh được những hiểu lầm nào?
3. **Câu hỏi cốt lõi (Central Question):** **Bên trong động cơ một chiếc xe máy xăng mới thực sự diễn ra quá trình cơ khí gì trong giai đoạn chạy rà đầu tiên theo quy định của nhà sản xuất — vì sao hướng dẫn giữa các dòng xe vẫn khác nhau, và người lái nên làm gì, tránh gì?**
4. **Khả thi về chứng cứ & Bản quyền (Evidence Feasibility):** Khả thi cao (phạm vi kiểm chứng ở Tầng 2). Nguồn cấp 1 thu thập **đủ đại diện các nhóm xe máy xăng phổ biến tại Việt Nam** (sổ tay chính hãng **xe số**, **xe tay ga CVT**, **xe côn tay** của Honda VN / Yamaha VN... và tài liệu phân loại xe máy điện để khóa ranh giới) kết hợp tài liệu bảo dưỡng/kỹ thuật động cơ chuẩn (`TODO → Tầng 2 (02_SOURCE_DOSSIER.md)` tải, đọc trực tiếp và lưu bản gốc). Hình ảnh dùng `100%` `Mức B` (`C1`): sơ đồ động `PRO-007` tự dựng tách lớp + cảnh quay Hybrid thực tế của owner cạnh xe máy xăng/đạo cụ, không dùng clip hay ảnh bản quyền bên thứ ba.
5. **Sức hút Click & Giữ chân (Audience Click + Retention Stakes):**
   - *Bản dài `16:9` (8–10 phút):* Mở 1 hook duy nhất (`0–15 s`) về vân mài chéo xi-lanh → chốt ngay phạm vi 2 trục xe máy (`~20–30 s`) để người chạy Wave, Vision hay Exciter đều thấy rõ mình nằm ở đâu → mổ xẻ cơ chế rồi giải thích khác biệt giữa các dòng xe trước khi chốt checklist.
   - *Bản ngắn `9:16` (`60–90 giây`, phễu):* Chặn cú vuốt trong `0–3 s` bằng đúng 1 cú lật thị giác: *"Vì sao vách xi-lanh xe máy xăng mới lại có vân xước có chủ ý?"*, nói rõ chỉ áp dụng cho xe máy động cơ xăng và chốt 1 nguyên tắc kiểm tra sổ tay mẫu xe.
6. **Thông điệp đọng lại (Takeaway Insight):** Sự bền bỉ của một chiếc xe máy xăng mới không đến từ việc chi tiết máy "trơn nhẵn tuyệt đối ngay từ đầu", mà từ **sự tiếp xúc có kiểm soát** để các bề mặt tự khớp với nhau đúng cách — nhưng vì cấu tạo làm mát và truyền động giữa xe số, xe tay ga và xe côn tay khác nhau, người lái phải hiểu nguyên lý chung và tra đúng sổ tay mẫu xe của mình thay vì dùng một con số truyền miệng cho mọi loại xe.
7. **Kết luận Định dạng & Biên giới Phạm vi (Format Fit Verdict & Layer 0 Scope):**
   - *Format Fit:* `DUAL-SPLIT` — Bản dài `16:9` (8–10 phút) đi theo **6 nhịp biên tập**: (1) Hook mở `0–15 s` → (2) Bối cảnh phương tiện & phạm vi `20–30 s` → (3) Nghịch lý `crosshatch` & Cơ chế piston–xéc-măng–màng dầu + (4) Dải vận hành (`~70%` tổng thời lượng phần cơ chế) → (5) Khác biệt xe số/tay ga/côn tay + má phanh & lốp mới (`~15%`, tách cơ chế riêng; không đưa hộp số trừ khi Tầng 2 có nguồn chứng minh rõ theo từng dòng xe) → (6) Checklist thực hành (`~15%`, tách nguyên tắc chung vs thông số theo mẫu xe). Bản ngắn `9:16` (**`60–90 giây`**) chỉ giữ đúng 1 cú lật lõi về xi-lanh `crosshatch` của xe máy xăng.
   - *Scope Layer 0:* Thuộc `[SCOPE-MAIN]` (`PIL-02`: Cơ khí, máy móc, động cơ) theo [00_PROJECT_CONSTITUTION.md §0](../../rules/00_PROJECT_CONSTITUTION.md#0-khối-biến-ràng-buộc-hệ-thống-layer-0-workflow-binding-block); khóa trong **xe máy sử dụng động cơ xăng** (định vị ranh giới xe máy điện ở §0, loại ô tô khỏi thân bài), tuân thủ `[RED-06]` (không khuyên chạy gắt trái bảo hành hãng).

---

## 2. Đóng gói Thử nghiệm & Kiểm thử Sức hút Click (Packaging Stress-Test — `RULE-01-PACKAGING-STRESS-TEST`)

| Phương án Đóng gói | Tiêu đề thử nghiệm (`≤ 55` ký tự, không thuật ngữ hàn lâm) | Số ký tự | Ý tưởng Hình ảnh (`Thumbnail 16:9` hoặc `0–3 s Visual Hook 9:16`) | Kiểm tra `[RED-*]` & Vai trò (`VD-02`) |
| :--- | :--- | :---: | :--- | :---: |
| **Phương án Đóng gói A (Chốt chính)** | `Tại sao xe mới lại cần chạy rô-đai?` | `35` | Chia đôi khung hình: bên trái xe máy mới tinh, bên phải kính lúp phóng to vân mài chéo trong xi-lanh kèm dòng ngắn **`VÂN XƯỚC CÓ CHỦ Ý?`** | Pass (`[RED-04]`, `[RED-06]`) — **Chốt làm tiêu đề chính thử nghiệm** |
| **Phương án Đóng gói B (Thử A/B phụ)** | `Chạy rô-đai xe mới: Đừng đi đều ga quá lâu!` | `43` | Đồng hồ tốc độ xe máy kim đứng im bị gạch chéo nhỏ cạnh mũi tên biến thiên nhẹ + mặt cắt piston (dự phòng test A/B, chỉ dùng đúng phạm vi sổ tay cho phép ở Tầng 2) | Pass (`[RED-04]`, `[RED-06]`) — **Phương án dự phòng / A-B** |

- **Kết luận Format Fit (`SHORT-ONLY` / `LONG-FIT` / `DUAL-SPLIT`):** `DUAL-SPLIT` — Chủ đề có chiều sâu giải thích cơ chế động cơ (`~70%`), làm rõ khác biệt giữa xe số/tay ga/côn tay + cụm ma sát tách biệt ở má phanh/lốp (`~15%`) và chuyển thành checklist tra sổ tay (`~15%`), vừa vặn cho `long/vi` (`8–10 phút`); đồng thời cú lật về vân mài chéo xi-lanh đứng độc lập gọn trong `short/vi` (**`60–90 giây`**).

---

## 3. Góc nhìn Biên tập & So sánh Phương án Tiếp cận (Editorial Angles & Trade-offs)

- **Góc tiếp cận được chọn:** **Phương án B — Hook vân mài chéo → định vị nhanh 2 trục xe máy (`20–30 s`) → phóng to cơ chế bên trong xi-lanh → tách khác biệt giữa xe số / tay ga / côn tay → dịch ngược thành checklist tra sổ tay (`VD-01`..`VD-03`)**, giữ tông tò mò khám phá mức lớp 9 ([SRC-482](../../../../README.md#7-source-register), [SRC-484](../../../../README.md#7-source-register), [SRC-485](../../../../README.md#7-source-register)).
- **Thông điệp đọng lại (Takeaway Insight):** Hiểu bề mặt vân mài chéo, vai trò của piston–xéc-măng–màng dầu và sự khác biệt về cấu tạo/truyền động giữa các dòng xe máy xăng giúp người lái chủ động tra đúng sổ tay mẫu xe của mình thay vì tin máy móc vào mẹo truyền miệng một con số chung (hay áp nhầm sang xe máy điện).

### Bảng So sánh Các Phương án Tiếp cận (Editorial Angles Trade-off Table)

| Phương án tiếp cận | Lăng kính khai thác chính | Ưu điểm (Pros) | Nhược điểm & Rủi ro (Cons / Risks) | Quyết định & Lý do lựa chọn |
| :--- | :--- | :--- | :--- | :--- |
| **Phương án A** | Liệt kê 10 điều nên làm và nên tránh khi chạy rô-đai theo sổ tay | Thực dụng, dễ viết nhanh | Dễ thành đọc lại sách hướng dẫn (`R-17`), thiếu điểm tò mò khám phá cơ chế | ⚪ Loại bỏ |
| **Phương án B (Chọn)** | Hook ngắn → khoanh rõ xe máy xăng (`20–30 s`) → giải thích `crosshatch` & piston–xéc-măng → bàn dải vận hành & khác biệt xe số/tay ga/côn tay → checklist | Tạo tò mò mạnh (`ED-04`), góc nhìn kỹ sư mức lớp 9 (`ED-03`), giữ giá trị áp dụng đúng đối tượng xe (`O4`) | Dễ sa vào liệt kê doanh số/hãng xe ở phần bối cảnh nếu không khóa gọn `20–30 s`, hoặc áp nhầm 1 mốc km cho cả xe số lẫn tay ga | 🟢 **Được chọn (`VD-01`..`VD-03`):** Khóa chặt phạm vi 2 trục xe máy + giữ trọn bản sắc khám phá cơ chế (`[RED-01]`, `[RED-06]`) |
| **Phương án C** | Tranh luận "xe đời mới có còn cần chạy rô-đai hay chạy gắt (`hard break-in`)" | Gây tò mò tranh luận cao | Dễ chạm ranh giới khuyên làm sai bảo hành (`[RED-06]`) nếu không đặt khuyến nghị hãng làm chuẩn | ⚪ Dự phòng (nếu nhắc ở Tầng 2–5 phải tách nhãn `Inferred`/tranh luận và không khuyến nghị làm theo) |

---

## 4. Khán giả Mục tiêu & Giải mã Điểm mù (Audience Calibration — `RULE-01-AUDIENCE-CALIBRATION`)

- **Khán giả mục tiêu (khớp Layer 0):** Người Việt tò mò về cách xe cộ và máy móc vận hành (người chuẩn bị/mới mua xe số, xe tay ga, xe côn tay, hoặc người dùng xe điện muốn hiểu cơ chế khác biệt), chuẩn tiếp nhận **mức lớp 9, không cần kiến thức chuyên ngành cơ khí** ([SRC-480](../../../../README.md#7-source-register), [SRC-482](../../../../README.md#7-source-register)).
- **Lý do quan tâm hôm nay (Stakes):** Xe máy là phương tiện hằng ngày tại Việt Nam với đủ biến thể từ Wave, Vision đến Exciter và xe máy điện; người mua xe mới thường áp dụng lẫn lộn mẹo truyền miệng giữa các dòng xe mà không biết chiếc xe mình đi có cùng cấu tạo hay cùng mốc chạy rà không.

### 4.1. Bảng Điểm mù Kiến thức theo Tệp Khán giả `Domestic-VN` (5 mục)

| Điểm mù của tệp khán giả mục tiêu | Cách khán giả dễ hiểu nhầm hoặc bỏ qua | Chiến lược giải mã ở mức ý tưởng (không viết lời thoại) |
| :--- | :--- | :--- |
| **0. Trộn lẫn loại xe & động lực (tưởng "xe tay ga" và "xe điện" ngang hàng, hoặc lấy quy tắc xe xăng áp cho mọi xe)** | Người chạy xe tay ga điện hoặc xe côn tay đọc lời khuyên chạy rà chung và tự hỏi xe mình có cần y hệt không | Chèn ngay bước định vị `20–30 s` tách **Trục kiểu xe** (số / tay ga / côn tay / PKL) với **Trục động lực** (xăng vs điện), khóa bài vào **xe máy xăng** |
| **1. Nghĩ bề mặt xi-lanh mới càng nhẵn bóng càng tốt** | Tưởng vết xước trong lòng xi-lanh là lỗi gia công; không biết đó là vân mài chéo có chủ ý để giữ dầu và hỗ trợ rà khớp | Mở 1 hook duy nhất vào nghịch lý "vân xước có chủ ý", lập tức giải thích rõ là gia công chính xác có kiểm soát qua **Hình 1 (Bề mặt)** phóng đại |
| **2. Chưa hình dung được piston, xéc-măng, thành xi-lanh làm việc với nhau ra sao nên dễ hiểu sai chuyện "giữ ga đều"** | Nghe khái niệm xéc-măng mà không biết vị trí/chức năng của nó, dẫn đến chạy lì một tốc độ cố định hoặc thốc ga vì tưởng vậy là đúng | Giới thiệu ngắn **piston, xéc-măng, thành xi-lanh** ở mức lớp 9 qua **Hình 2 (Tiếp xúc)** *trước khi* sang **Hình 3 (Vận hành)** phân tích vì sao tránh cả quá tải đột ngột lẫn giữ đều tốc độ theo khuyến cáo hãng |
| **3. Nghĩ chạy rô-đai chỉ liên quan tới động cơ hoặc gộp chung mọi bộ phận vào cùng một cơ chế** | Bóp phanh gấp hoặc vào cua gắt trên lốp mới ngay km đầu; hoặc tưởng má phanh/lốp mới cũng "mài khớp bằng áp suất buồng đốt" | Tách mục riêng (`~15%`) bằng sơ đồ riêng chỉ nói **má phanh mới** và **lốp mới** (khác hẳn cơ chế động cơ); không kéo dài sang hộp số trừ khi Tầng 2 có chứng cứ theo đúng mẫu xe |
| **4. Tưởng cùng là xe máy xăng (Wave, Vision, Exciter) thì chạy rô-đai giống hệt nhau và áp cứng 1 mốc km chung** | Lấy mốc của xe này áp cho xe khác, bỏ qua khác biệt về hộp số/CVT, làm mát và quy định riêng từng sổ tay | Thêm nhịp giải thích vì sao **xe số, xe tay ga CVT và xe côn tay** khác nhau về vận hành & làm mát, rồi chốt checklist phân tách nguyên tắc chung vs tra sổ tay đúng mẫu xe |

---

## 5. Biên giới Nội dung & Chống trùng lặp Series (Scope Boundaries & Series Anti-Overlap)

- **Tập trung vào (In-Scope — Cấu trúc 6 nhịp cho `long/vi` 8–10 phút):**
  1. **Hook (`0–15 s`) & Bối cảnh Phương tiện (`~20–30 s`):** Mở 1 hook thị giác vân mài chéo → montage phân biệt nhanh 2 trục xe máy (số / tay ga / côn tay × động cơ xăng vs điện) để chốt phạm vi **xe máy xăng**.
  2. **`~70%` Trọng tâm Động cơ xe máy xăng:** Nghịch lý vân mài chéo (`crosshatch`) → cấu tạo lớp 9 của piston, xéc-măng, thành xi-lanh và màng dầu → lý giải khuyến cáo của hãng về biến thiên tốc độ vừa phải và rủi ro có điều kiện của việc thốc ga/tải nặng vượt ngưỡng (tách bạch khuyến nghị hãng vs nguyên lý tổng quát).
  3. **`~15%` Khác biệt giữa các dòng xe & Ngoài động cơ:** Giải thích gọn vì sao **xe số, xe tay ga CVT và xe côn tay** không nhất thiết có cùng hướng dẫn; tách riêng cơ chế **má phanh mới** và **lốp mới** (không đưa hộp số trừ khi Tầng 2 có nguồn chứng minh rõ theo từng dòng xe).
  4. **`~15%` Checklist thực hành & Bắt lỗi lời khuyên sai (`VD-05`):** Việc **nên làm** và **tránh làm** trong giai đoạn chạy rà đầu tiên, tách rõ **nguyên tắc chung** với **thông số riêng từng mẫu xe/sổ tay hãng**, đồng thời vạch rõ **4 ngộ nhận phổ biến từ web không chính thống & thói quen người dùng** (*bò 20–25 km/h đều ga*, *nổ máy tại chỗ 5–10 phút/hàng tiếng*, *ép thay nhớt 300/600 km như luật cứng*, *lấy xe khỏi HEAD phóng 80–120 km/h vì tưởng CNC loáng sẵn*; ẩn danh tên shop/cá nhân theo `[RED-02]`, giữ `[RED-06]`).
- **Loại trừ (Out-of-Scope — Lưỡi dao Biên tập):**
  - Không biến đoạn Bối cảnh thành bài phân tích doanh số VAMM hay đọc danh sách hàng chục tên mẫu xe.
  - Không trộn ô tô hay đưa động cơ xe điện vào thân bài chính (chỉ định vị ranh giới ở §0 và câu hỏi mở ở `AX-8`).
  - Không đi sâu công thức tính áp suất, biểu đồ tribology hay luyện kim học thuật (`ED-03`, [SRC-482](../../../../README.md#7-source-register)).
  - Không đặt ra một con số km duy nhất đại diện cho tất cả xe máy; không khuyên chạy gắt (`hard break-in`) trái hướng dẫn bảo hành (`[RED-06]`).
  - Không biến thành video so sánh dầu nhớt hay đánh giá mua hãng xe nào.
- **Ma trận Chống trùng lặp Series (`[RULE-01-SERIES-BOUNDARY]`):** `N/A — Standalone` (tập thử đầu tiên của `AMN-14`).

---

## 6. Rà soát Khớp nối Cổng QG-1 (Evaluation Matrix — 1:1 Rule Binding)

- [x] `[QG1-CRIT-1]` (`[RULE-01-PARADOX]`, `[RULE-01-SCREENING]`): Trả lời đủ bước §0 (`2` trục phân loại + `4` câu hỏi phạm vi) và 7 câu hỏi sàng lọc; bỏ mốc cứng `1.000 km`, khóa xe máy xăng, làm rõ `crosshatch` là vân mài chéo có kiểm soát và tách phần chờ Tầng 2 kiểm chứng theo từng dòng xe.
- [x] `[QG1-CRIT-2]` (`[RULE-01-PACKAGING-STRESS-TEST]`): Chốt Tiêu đề A (`35` ký tự) với thumbnail **`VÂN XƯỚC CÓ CHỦ Ý?`**, Tiêu đề B (`43` ký tự) làm A/B dự phòng; đồng bộ `short/vi` đúng **`60–90 giây`**.
- [x] `[QG1-CRIT-3]` (`[RULE-01-TRADE-OFF]`): So sánh 3 góc tiếp cận khác nhau rõ rệt và chọn Phương án B (`VD-01`..`VD-03`).
- [x] `[QG1-CRIT-4]` (`[RULE-01-RAZOR]`, `[RULE-01-SEPARATION]`): Khóa 6 nhịp & tỷ trọng `70% / 15% / 15%`, giữ đoạn bối cảnh gọn `20–30 s`, tách sạch cơ chế phanh–lốp khỏi động cơ, bỏ hộp số nếu thiếu chứng cứ Tầng 2; chưa viết lời dẫn hay danh sách shot.
- [x] `[QG1-CRIT-5]` (`[RULE-01-SCOPE-BINDING]`, `[RULE-01-AUDIENCE-CALIBRATION]`): Liên kết đủ 4 tệp `rules/` của `AMN-14`, bám `[SCOPE-MAIN]` (`PIL-02`), `[RED-06]`, chuẩn lớp 9 và 5 điểm mù của khán giả `Domestic-VN`.
- [x] `[QG1-CRIT-6]` (`[RULE-01-SERIES-BOUNDARY]`): Ghi rõ `N/A — Standalone`.

---

## 7. Trải nghiệm người xem (AX)

| ID | Áp dụng vào tập `chay-ro-dai-xe-moi-2026` | Tham chiếu |
| :--- | :--- | :--- |
| AX-1 | Trong `0–15 s` mở bằng **1 hook duy nhất** về nghịch lý vân mài chéo trên xi-lanh xe máy xăng mới; ngay sau đó là **`20–30 s` định vị phạm vi** 2 trục phương tiện (khóa vào xe số / tay ga / côn tay dùng động cơ xăng, tách ranh giới xe điện) rồi mới giải thích cơ chế | `Discover AMN-14 §4.2a`, `SRC-484`, `SRC-485` |
| AX-2 | Giải thích hoàn toàn ở mức lớp 9 bằng ẩn dụ trực quan, giới thiệu rõ **piston, xéc-măng, thành xi-lanh** trước khi bàn vùng vận hành và khác biệt giữa xe số/tay ga/côn tay | `Discover AMN-14 §4.2a`, `SRC-480`, `SRC-482`, `SRC-484` |
| AX-3 | Tách sơ đồ động `PRO-007` thành **3 hình động cơ độc lập** (*Hình 1: Bề mặt vân mài chéo & màng dầu*, *Hình 2: Tiếp xúc piston–xéc-măng–thành xi-lanh*, *Hình 3: Vận hành biến thiên vs tải nặng/giữ đều*, ghi chú phóng đại tỷ lệ để minh họa) + **1 khung đối chiếu 2 trục xe máy (`§0`)** + **1 sơ đồ tách riêng** cho má phanh/lốp | `Discover AMN-14 §4.2a`, `D-155`, `SRC-484`, `SRC-485` |
| AX-4 | Tách bạch khuyến nghị theo từng dòng/mẫu xe trong sổ tay hãng (`Confirmed` ở Tầng 2), giải thích cơ chế tổng quát, lớp đối chiếu *"Mạng nói sai vs Hãng ghi"* (ẩn danh nguồn shop/cá nhân `[RED-02]`) và phần tranh luận "hard break-in" (`Inferred` / `Unknown`); không gộp xe số–tay ga–côn tay thành một quy định duy nhất | `Discover AMN-14 §4.2a`, `RED-01`, `SRC-484`, `SRC-485`, `SRC-504` |
| AX-5 | Trả lời dứt điểm cả 2 vế câu hỏi (tại sao cần + nên làm gì / tránh gì), tách nguyên tắc chung vs thông số riêng theo mẫu xe | `Discover AMN-14 §4.2a`, `SRC-484` |
| AX-6 | Owner xuất hiện Hybrid (giọng thật + cảnh mở/chốt bên xe máy xăng hoặc đạo cụ cơ khí) để khẳng định nội dung người thật | `Discover AMN-14 §4.2a`, `Q-035` |
| AX-7 | Người xem tự nhận biết loại xe mình đang đi, hiểu cơ chế tiếp xúc có kiểm soát và có checklist tự tra sổ tay theo đúng mẫu xe của mình | `Discover AMN-14 §4.2a`, `O4`, `AC5`, `SRC-484`, `SRC-485` |
| AX-8 | Gợi câu hỏi mở sang tập sau (ví dụ: không có piston–xéc-măng thì động cơ xe máy điện hoạt động và cần lưu ý bảo dưỡng ban đầu khác gì xe xăng?) — diễn đạt chặt để **không gây hiểu nhầm xe điện phải rô-đai động cơ như xe xăng** | `Discover AMN-14 §4.2a`, `SRC-484`, `SRC-485` |
| Insight | Độ bền của xe máy xăng mới không đến từ việc chi tiết máy trơn nhẵn tuyệt đối ngay từ đầu, mà từ giai đoạn chạy rà đúng khuyến nghị cho từng dòng xe để các bề mặt tiếp xúc tự khớp thành một hệ thống kín khít và ổn định | `D-035`, `SRC-484`, `SRC-485` |

---

## 8. Truy vết mục tiêu

| Mã | Áp dụng ở tập `chay-ro-dai-xe-moi-2026` |
| :--- | :--- |
| O1 | Theo dõi đà tới ngưỡng 8.000 giờ xem (`D-158`, `SRC-340`) ở cấp kênh sau phát hành |
| O2 | Dùng quy trình 8 tầng (`D-141`), đo giờ thực tế từng khâu (`KPI-7`, `A33`) trong `TRACKING.md` và `Results.md` |
| O3 | Khóa góc kể Phương án B (`VD-01`..`VD-03`), định dạng `DUAL-SPLIT` (`long/vi` 8–10 phút theo 6 nhịp + `short/vi` `60–90 giây`) |
| O4 | Mỗi tập định vị rõ phạm vi phương tiện, giải mã 1 cơ chế trọn vẹn và để lại checklist bám sổ tay hãng |
| O5 | Là tập thử đầu tiên của `AMN-14` để đo tín hiệu khán giả Việt Nam (`A34`, `A35`) |
| AC1 | Nghiệm thu ở cấp kênh sau xét duyệt YPP |
| AC3 | Đo giờ sản xuất thực tế + khả năng tái sử dụng các sơ đồ tách lớp `PRO-007` (`R-40`) |
| AC4 | Ghi lựa chọn góc kể (`VD-01`), phạm vi/packaging (`VD-02`) và bối cảnh phương tiện 2 trục (`VD-03`) tại [DECISIONS.md](DECISIONS.md) |
| AC5 | Kiểm phần ứng dụng ở checklist cuối tập (tách xe số / tay ga / côn tay, đối chiếu sổ tay theo mẫu xe) trước `QG-5` và `QG-7` |
| AC6 | Đọc số liệu thật sau loạt thử trong `Results.md` |
