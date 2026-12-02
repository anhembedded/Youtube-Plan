# 03 — Bản Thiết kế Đạo diễn (Director Blueprint)

<!-- SCHEMA: DIRECTORS_BLUEPRINT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** Ấp chiến lược: Có thể ép buộc con người trở nên tự do? (`strategic-hamlets-loyalty-by-fence`)
- **Định dạng:** Bản dài tài liệu (16:9) <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Đạo diễn (`ACTIVE_DIRECTING_PROFILE`):** `Profile B: Long 16:9` (`0:00–0:30` xác nhận lời hứa nghịch lý, tiến triển mỗi `~2–3 phút`, khoảng lặng `1.0–2.5 s` giữ Room Tone `-36 dB`, thời lượng tự nhiên `~12–15 phút` theo [D-163](../../../../../Decisions/D-163_remove-long-form-duration-cap-natural-runtime.md))
- **Hồ sơ Hiện thực hóa (`REALIZATION_PROFILE`):** `CED-01 v1.0` (`1920×1080 @ 24 fps`, limited animation `L0–L4`, `CED-MOTION-001` cấm rigging, Hybrid `vidkit` + Remotion theo [D-175](../../../../../Decisions/D-175_amn13-vi-hybrid-vidkit-remotion-motion-comic.md) & [D-181](../../../../../Decisions/D-181_ced01-cinematic-editorial-2d-and-pilot-target.md)) · Tách `Evidence Layer (T1/T2/T4)` khỏi `Visual Layer (T8 CED-01)`
- **Ngách:** AMN-13 · Where They Stood: Vietnam War (`Channel-vi/`, *Hồ Sơ Bằng Tranh: Chiến Tranh Việt Nam*, `Track VI Domestic-VN`)
- **Ngày lập:** 2026-12-02 <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-3` / 🔴 `HG-1`
- **Trạng thái:** 🟡 Chờ Owner duyệt (HG-1) [`🟡 Draft` / `REVISE` / `HOLD` / `PIVOT` / `BLOCKED` / `🟡 Chờ Owner duyệt (HG-1)` / `🟢 Owner đã duyệt (HG-1)`]

---

## 1. Tuyên ngôn Đạo diễn & Tính khả thi

- **Trải nghiệm chủ đạo:** Dựng một tập *Philosophical History Essay* dài `~12–15 phút` theo hướng **Va đập giữa Kiến trúc sư Chính sách và Thực địa Nông thôn** (Phương án `1A`): mở thẳng bằng nghịch lý xây cộng đồng tự nguyện bằng hàng rào cưỡng chế (`0:00–0:40`), dành Chặng 2 để dựng trọn vẹn **lý lẽ sắc lạnh của chính Ngô Đình Nhu từ Dinh Gia Long** (`F-01`, `F-03`, `F-08`: *"tự do tự giành lấy quý hơn tự do ông già Noel ban phát"*, *"hai dòng điện"*, *"khế ước xã hội"*), rồi đưa bản thiết kế ấy đi qua `3` cú va chạm thực địa nơi **Thomas Hobbes (`I-11`), James C. Scott (`I-12`) và Hannah Arendt (`I-13`)** lần lượt đóng vai **"dao mổ khái niệm"** — đối chiếu trực tiếp với khảo sát nông dân Củ Chi (`I-02`), Long An (`F-05`, `I-05`), Đồng bằng (`I-04`) và phong trào phá ấp Bến Tượng (`I-06`, `I-07`), khép lại bằng bi kịch khoảng cách giữa lý tưởng và bộ máy thực thi (`F-03`, `F-07`) cùng câu hỏi mở phổ quát.
- **Điều kiện đầu vào:**
  - `01_EDITORIAL_DIRECTION.md` `v1.0` (`🟢 PASS QG-1`), `02_SOURCE_DOSSIER.md` `v1.1` (`🟢 PASS QG-2` — đã bổ sung `F-08` cho phát biểu nguyên văn của Nhu trong `SRC-535`).
  - Ngoại lệ thể loại `[PREC-02]` tại [D-197](../../../../../Decisions/D-197_amn13-vi-philosophical-history-essay-strategic-hamlets.md) (`🔵 Proposed` — tách bạch 4 tầng nhận thức, neo thực địa từng chặng, đối chứng đa phương, Hybrid `CED-01` + `T1/T4`): **trình Owner ký đồng thời với `🔴 HG-1`**.
- **Ràng buộc định dạng & ngách:** Khóa `Track VI Domestic-VN` (`00_PROJECT_CONSTITUTION.md` §0, `Channel-vi/Visual-Style-and-Workflow.md` v2.0); `0` `T7` ảnh AI giả tư liệu; nhãn cố định `"Minh họa tái hiện"` (`0.0s -> end`, `panel: false`) cho mọi cảnh `T8 CED-01`; không bịa tâm lý cá nhân (`[RED-03]`).
- **Phụ thuộc trọng yếu:** Toàn bộ tài sản `Evidence Layer` (`VA-01..VA-07`, `VA-09`) đều `🟢 CLEARED`. Điểm phụ thuộc sản xuất tại Tầng 6–8 là bộ khung hình `CED-01` (`VA-08`, `T8`) phải bảo đảm độ phân giải đầu vào **`>= 1920×1080` native** trước `HG-2` (bài học từ `TASK-019`). Không phát sinh `[TECH-REQUEST]` mới cho `vidkit`.

---

## 2. Trục Nội dung & Điểm tựa

| Trục áp dụng (dẫn Layer 0 `00_PROJECT_CONSTITUTION.md` §3) | Điểm tựa cụ thể | Quan hệ với câu chuyện và mã bằng chứng |
| :--- | :--- | :--- |
| **Trục Vĩ mô (`[AXIS-MIL]` — Chính sách, Quyền lực Nhà nước & Chiến sự)** | **Kiến trúc sư & Bộ máy (`Ngô Đình Nhu` · `Phủ Tổng thống / Các tỉnh VNCH` · `Mặt trận Dân tộc Giải phóng`)** | Làm rõ bài toán sinh tồn chiến tranh lật đổ dẫn tới chủ nghĩa Nhân vị, *"hai dòng điện"* và *"khế ước xã hội"* của Nhu (`F-01`, `F-02`, `F-03`, `F-08`), cuộc đua số lượng ở các tỉnh (`F-04`, `I-10`), lệnh cấm hành quân đêm (`F-05`) và chiến dịch phá ấp *"ba mũi giáp công"* (`I-07`). |
| **Trục Vi mô (`[AXIS-HUM]` — Con người & Không gian Sống)** | **Điểm tựa tập thể xác thực (`Collective Human Anchor` cho `U-01`):** *(a)* Nông dân Củ Chi mất mùa thuốc lá & lứa tre `3` năm; *(b)* `1.250` hộ dân Long An trong khảo sát `USIA`; *(c)* Cộng đồng `201` hộ Bến Tượng & cư dân Đồng bằng | Neo mọi khái niệm triết học vào thân phận thật: mất sinh kế (`I-02`), xáo trộn làng "mở" & bô lão (`I-03`, `I-04`), thái độ `75%` quay lưng / `25%` im lặng (`I-05`), và hành động đòi *"đi sớm về tối, đi khỏi thưa về khỏi trình"* năm `1964` (`I-06`). |

**`[HUM-SCHEMA]` (Điểm tựa Tập thể `Collective Human Anchor` cho `U-01` + Vị thế Người hoạch định `Ngô Đình Nhu`):**
- *Phạm vi áp dụng (`[RULE-03-HUMAN-SCHEMA]`):* Vì `U-01` ghi nhận hồ sơ hiện có chưa có hồi ký cá nhân có tên tuổi riêng của một nông dân trong ấp, áp dụng chế độ **Điểm tựa tập thể xác thực** (Củ Chi, Long An, Bến Tượng) để tuyệt đối không bịa tên nhân vật hay nội tâm (`[RED-03]`). Riêng **Ngô Đình Nhu** là nhân vật có tên trung tâm về mặt tư tưởng: mọi chiều đều neo chặt 100% vào văn bản công khai & biên bản ngoại giao (`F-01`, `F-03`, `F-08`), không suy đoán tâm lý ngoài nguồn.
1. **Circumstance & Role:** Nông dân miền Nam (`1962–1963`) sống trong vùng tranh chấp vừa chịu sức ép du kích vừa chịu lệnh gom dân/xây rào cấp tốc (`I-02`, `I-08`); ở đầu bên kia, Cố vấn Ngô Đình Nhu đối diện bài toán `87%` dân nông thôn chưa được tổ chức trước chiến tranh du kích (`F-08`).
2. **Lived Event & Choice:** Nông dân đối mặt `45–90` ngày xâu, mất tre và vụ thuốc lá (`I-02`), hoặc rời ruộng vào ấp dưới quyền Thanh niên Cộng hòa (`I-04`); trong `1.250` hộ Long An, đa số chọn giữ khoảng cách với cả hai bên (`I-05`), trong khi ở vùng an ninh ổn định đầu `1962` có hộ từng đón nhận sự đi lại thuận lợi hơn (`I-08`).
3. **Agency & Action:** Cư dân không thụ động: nhiều nơi ở Đồng bằng tự tháo dỡ, đốt ấp quay về đất cũ (`I-04`); tại Bến Tượng (`5–9/1964`), cộng đồng rải truyền đơn đòi tự do đi lại và dùng xe bò kéo mái tôn về xóm cũ (`I-06`); cùng lúc lực lượng cách mạng triển khai *"ba mũi giáp công"* (`I-07`).
4. **Cost & Consequence:** Nông dân vùng hẹp biên độ sinh tồn rơi vào nợ nần nhiều năm sau mất mùa (`I-02`), mất hàng rào tre dự phòng (`I-02`), và đối diện giao tranh/pháo kích; còn bản thân chương trình của Nhu tan rã trong chính biên bản tự kiểm của Sài Gòn ngày `16/11/1963` (`F-07`).
5. **Direct Voice & Memory:** Bảo tồn qua phỏng vấn thực địa `RAND` (`SF-04`), khẩu hiệu truyền đơn Bến Tượng (`SF-06`), khảo sát `USIA` (`SF-05`), và nguyên văn lời Nhu tại Dinh Gia Long (`SF-01`) cùng ấn phẩm Sài Gòn `2/1963` (`SF-02`).

---

## 3. Sáu Module Đạo diễn

### Module 1 — Hướng Sáng tạo, Narrative Engine & Lời hứa Người xem

- **Hướng sáng tạo của video:** Kế thừa bản sắc **`Channel-vi/` (*Hồ Sơ Bằng Tranh*, `CED-01`)** và **`AMN-13`** (`00_PROJECT_CONSTITUTION.md` §0–§2, `01_EDITORIAL_RULES.md` §1, `03_STYLE_GUIDE.md` §1): giọng kể điều tra điềm tĩnh, sắc gọn, tôn trọng sự thật và phẩm giá con người (`VOICE_PERSONA: Restrained, Grounded & Dignified`), đặt hình ảnh đối chứng thật (thẻ Polaroid `T1/T4`) song hành cùng tranh minh họa `CED-01` (`T8`). Áp dụng ngoại lệ có điều kiện **[D-197](../../../../../Decisions/D-197_amn13-vi-philosophical-history-essay-strategic-hamlets.md)**: giữ hình thức **Philosophical History Essay** (~12–15 phút) với kỷ luật tách rạch ròi `4` tầng nhận thức và neo từng khái niệm triết học vào thực địa nông thôn Việt Nam.
- **Trình tự khám phá (`Discovery Architecture` vs. `Knowledge Architecture` — `D-190`):** Thay vì đổ hết kết luận *"chương trình thất bại vì cưỡng chế"* ngay đầu phim, phim dẫn người xem đi theo **4 lần lật lớp nhận thức**: *(1)* Đặt nghịch lý hàng rào $\rightarrow$ *(2)* Bước vào logic tự biện rất thuyết phục của chính Ngô Đình Nhu để hiểu vì sao ông tin mình đang "giải phóng dân" $\rightarrow$ *(3)* Đưa lần lượt 3 bài kiểm tra thực tế (An toàn Hobbes $\rightarrow$ Không gian sống Scott $\rightarrow$ Chính danh Arendt) để thấy từng khớp nối của bản thiết kế gãy như thế nào ngoài đồng ruộng $\rightarrow$ *(4)* Lật lớp cuối cùng: chính Nhu đã thấy trước nguy cơ nhổ rễ dân nhưng vẫn bị bộ máy chỉ tiêu bẻ cong.
- **Narrative Engine & câu hỏi trung tâm:** **`Hybrid: Cognitive Contradiction × Hidden Mechanism × Consequence & Stakes`**. Câu hỏi trung tâm: *Liệu một nhà nước có thể ép buộc con người trở thành những công dân tự nguyện bằng hàng rào và thiết kế từ trên xuống hay không — và điều gì bộc lộ khi ý tưởng "cách mạng Nhân vị" đi qua bộ máy thực thi vào nông thôn miền Nam (`1962–1963`)?*
- **Hai engine & payoff thưởng thức (`D-190`):**
  - *Knowledge Engine:* Giúp người xem nắm vững `4` lớp phân biệt: *(i)* dữ kiện lưu trữ (`F-n`), *(ii)* ý thức hệ Nhân vị và bài toán tổ chức của Nhu (`F-01..03`, `F-08`), *(iii)* trải nghiệm vật chất của nông dân & sức ép chiến tranh (`I-02..08`), và *(iv)* `3` khung khái niệm Hobbes – Scott – Arendt (`I-11..13`).
  - *Entertainment Engine:* Niềm vui trí tuệ từ **"lật ngược định kiến hai lần"**: lần 1 lật định kiến *"Ấp Chiến lược chỉ là rào dây thép quân sự"* bằng lý thuyết Nhân vị sắc bén của Nhu; lần 2 lật lý thuyết ấy bằng chính vật chứng thực địa (trang `13` sách Sài Gòn, lệnh cấm đi đêm, cây tre `3` năm, vụ thuốc lá `1/10`, bảng khảo sát `75%/25%`).
- **Kết quả nhận thức (`Supported Payoff / Final Understanding`):** Người xem hiểu rằng lòng trung thành và tính chính danh (Arendt, `I-13`) không thể được đếm bằng số ấp hoàn thành (`F-04`, `I-10`); khi một nhà nước vừa không bảo đảm được an toàn ban đêm (Hobbes, `F-05`, `I-11`) vừa cắt đứt không gian sinh kế – cộng đồng làng xã (Scott, `I-02..04`, `I-12`), chính hàng rào bảo vệ sẽ biến thành vật chứng của sự áp đặt (`F-02`, `F-07`).
- **Hướng đề xuất & đánh đổi (`RULE-03-ALTERNATIVES`):**

| Phương án | Cách tổ chức mạch Essay | Trải nghiệm & Độ khớp `AMN-13` | Đánh đổi | Khuyến nghị |
| :--- | :--- | :--- | :--- | :---: |
| **Phương án 1A** *(Essay qua Va đập Chủ thể: Kiến trúc sư vs. Thực địa)* | Mở bằng nghịch lý $\rightarrow$ Dựng trọn lý lẽ nội tại của Ngô Đình Nhu từ hồ sơ gốc (`F-08`) $\rightarrow$ Cho thiết kế va đập vào `3` điểm gãy thực địa (Hobbes, Scott, Arendt dùng làm **dao mổ khái niệm** tại điểm gãy) $\rightarrow$ Đối chiếu lý tưởng `22/6/1962` với kết cục `16/11/1963` | Giữ trọn chiều sâu triết học phổ quát của Owner **mà vẫn tôn trọng `Where They Stood`**: cả Nhu lẫn nông dân và phía cách mạng đều có tiếng nói thực chất; không biến lịch sử thành giáo trình triết học | Đòi hỏi Tầng 4–5 viết chuyển ý khéo để tên triết gia bật ra tự nhiên từ tình huống lịch sử chứ không giống mở bài mới | 🟢 **Khuyến nghị** |
| **Phương án 1B** *(Essay 5 chương theo tên Triết gia đúng sườn prompt gốc)* | Đi tuần tự 5 chương đặt tên theo *Nhu $\rightarrow$ Hobbes $\rightarrow$ Scott $\rightarrow$ Arendt $\rightarrow$ Bi kịch cải tạo xã hội* | Cấu trúc tiểu luận cực kỳ rành mạch, quen thuộc với tệp thích video triết học | Nhu dễ bị co thành "mở bài" ở Chương 1 và lịch sử dễ bị cảm giác chọn lọc ví dụ minh họa cho khung lý thuyết có sẵn | ⚪ Dự phòng |

- **Dấu ấn & biến thể (`RULE-03-NOVELTY`):** So với 3 tập `Track EN` đã dựng (`VP-014`, `VP-016`, `VP-021`, kể sự kiện/hồ sơ theo trục tác chiến hoặc sinh hoạt), đây là **tác phẩm dài đầu tiên trên `Channel-vi/` kết hợp ngôn ngữ `CED-01` (`L0–L4`) + thẻ Polaroid `T1/T4` cho thể loại *Philosophical History Essay***, biến các hình tượng vật chất (dòng điện âm–dương, cánh cổng hai chiều, bản đồ ô vuông vs. đường làng kinh rạch) thành motif thị giác xuyên suốt.

---

### Module 2 — Trải nghiệm, Packaging-to-Opening Bridge & Nhịp

- **Packaging và cửa mở (`PACKAGING-EVIDENCE-COMPATIBLE` $\rightarrow$ chờ Owner khóa `PACKAGING-LOCKED` ở `HG-1`):**
  - *Tiêu đề khuyến nghị (Phương án A từ Tầng 1):* **`Ấp chiến lược: Có thể ép buộc con người trở nên tự do?`** (`51` ký tự) — *Phương án B đối chứng:* `Ấp chiến lược: Khi nhà nước xây lòng trung thành bằng rào` (`57` ký tự).
  - *Thumbnail `16:9` (`CED-01` + `T4`):* Chia đôi khung hình bằng một hàng rào tre/kẽm gai chéo: nửa trái là bản đồ hành chính/ô vuông sạch sẽ nhìn từ trên cao; nửa phải là mái nhà lá và người nông dân nhìn qua khe rào hướng ra ruộng lúa.
  - *Xác nhận `0:00–0:40` (Click-Promise Validation):* Mở ngay bằng nghịch lý ba vế gắn vào chính hình tượng hàng rào của Thumbnail (muốn tạo sự tự nguyện bằng cưỡng chế, xây tự do bằng giới hạn tự do, tạo cảm giác thuộc về bằng cách nhổ rễ nơi họ từng thuộc về) — chốt câu hỏi trung tâm và đặt cột mốc `1962` tại miền Nam Việt Nam để người xem thấy lời hứa tiêu đề được giải mã ngay lập tức.
- **Nhịp & cầu nối độc lập (`Profile B: Long 16:9` · `~12–15 phút`):**
  - Mở bằng nhịp chậm sâu, giàu sức gợi (`0:00–0:40`), chuyển sang nhịp phân tích sắc bén ở Chặng 2 (Dinh Gia Long), rồi kéo nhịp về đời sống đồng ruộng ở Chặng 3–4, đẩy cao trào xung đột hành chính & phá ấp ở Chặng 5, trước khi lắng chậm lại ở Chặng 6 (`~1:30–2:00` cuối).
  - *Standalone:* Cung cấp đủ bối cảnh chiến tranh du kích đầu thập niên `1960` và mục tiêu thành lập ấp (`F-01`, `F-08`), hoàn toàn độc lập với 3 tập `Track EN`.
- **Kết & hành động sau câu chuyện (`03_STYLE_GUIDE.md` §1.3):**
  - Không đọc lời kêu gọi *"đăng ký kênh"* bằng giọng nói. Khép mạch triết học bằng câu hỏi phổ quát về quyền quyết định thay người khác và sự khác biệt giữa *"nơi con người được đặt vào"* với *"nơi con người muốn thuộc về"*.
  - Sau câu kết, giữ bảng `Selected Sources` (`FRUS II/227, II/319, II/323, IV/352, IV/382`; `Viet Nam's Strategic Hamlets 1963`; `RAND RM-3208`; `TTLTQG II via Vietnamese Scholarship`; `Hobbes / Arendt via SEP`; `Scott 1998`) trong `~10 s`, rồi chuyển sang màn hình kết **HỒ SƠ BẰNG TRANH** (`Channel-vi/`) có nút Subscribe và ô xem tập kế tiếp (nếu đã công khai trên kênh VI; không dùng chữ giữ chỗ).

---

### Module 3 — Trình tự Thông tin, Khả năng hiểu & Tiến triển (`6 Chặng`)

| Chặng (`Thời lượng dự kiến`) | Người xem học gì & Thời điểm cấp bối cảnh | Giá trị, Kỳ vọng/Cảm xúc & Lý do đi tiếp | Bằng chứng & Cấp thông tin |
| :--- | :--- | :--- | :--- |
| **Chặng 1: Nghịch lý bên Hàng rào** (`0:00 – ~0:45`) | Tiếp nhận nghịch lý trung tâm: một chính quyền muốn tạo *"công dân tự nguyện"* nhưng lại dựng rào và di dời dân; xác định đây là một thí nghiệm chính trị–xã hội chứ không chỉ là chiến thuật quân sự (`1962`). | **Cú kéo tò mò:** Khẳng định lời hứa tiêu đề ngay từ giây đầu; người xem nhận ra vấn đề không chỉ nằm ở lịch sử Việt Nam mà chạm vào câu hỏi phổ quát về quyền lực nhà nước. | `F-01`, `F-02`, `SF-02` *(Thiết yếu)* |
| **Chặng 2: Trong Dinh Gia Long — Tại sao Nhu muốn làm điều đó?** (`~0:45 – ~3:30`) | Nghe trọn logic nội tại của Ngô Đình Nhu (`1/12/1962` & `23/8/1962`): bài toán `87%` dân nông thôn, thất bại của dân chủ hình thức tại các nước mới độc lập, thuyết Nhân vị *"hai dòng điện"*, câu *"tự do giành lấy quý hơn tự do ông già Noel"* và yêu cầu bầu cử kín như *"khế ước xã hội"* (`22/6/1962`). | **Lật kỳ vọng lần 1:** Phá bỏ định kiến giản đơn; người xem bất ngờ thấy Nhu không ngây thơ mà có hẳn một tham vọng cải tạo xã hội rất sắc sảo $\rightarrow$ *Câu hỏi kéo tiếp:* Nếu thiết kế trên giấy hợp lý như vậy, nó vỡ ở khớp nào khi đi xuống làng? | `F-01`, `F-02`, `F-03`, `F-08`, `SF-01` *(Thiết yếu)* · `I-01` *(Cảnh báo sớm của Phillips)* |
| **Chặng 3: Pháo đài hay Nhà tù? — Phép thử An toàn (Lăng kính Hobbes)** (`~3:30 – ~6:00`) | Dùng khế ước bảo vệ của Hobbes (`I-11` — *được chọn làm lăng kính phân tích*) soi chiếu điều kiện đổi tự do lấy an toàn: công nhận nơi nào thực sự chặn được đe dọa thì dân từng thấy yên ổn hơn (`I-08`), đặt cạnh lời tự cảnh báo của Sài Gòn tr. `13` (`SF-02`), rồi lật phơi thực tế Long An: lệnh cấm quân chủ lực ứng cứu ban đêm (`F-05`, `SF-03`) và số lượng `10–12` dân vệ bỏ chốt. | **Chuyển kỳ vọng từ lý thuyết sang sinh tử:** Nhận ra điều kiện cốt tử của khế ước bảo vệ là *an toàn ban đêm*; khi bên kiểm soát cổng không bảo vệ được người bên trong, ranh giới pháo đài và nhà tù sụp đổ. | `I-11` *(Lăng kính)* · `I-08` *(Phản chứng bắt buộc)* · `F-02`, `F-05`, `SF-02`, `SF-03` *(Thiết yếu)* |
| **Chặng 4: Nhìn từ trên Bản đồ vs. Đứng dưới Bờ ruộng (Lăng kính Scott)** (`~6:00 – ~9:00`) | Dùng khái niệm *legibility* trong *Seeing Like a State* (`I-12`, có nhắc trực tiếp *strategic hamlets* tr. `2`) để giải phẫu hai thế giới nhìn cùng một ngôi làng: quy chuẩn chu vi `2,5 km`, thẻ căn cước, giờ đóng cổng `18h–6h` (`F-06`) vs. làng "mở" kinh rạch Nam Bộ (`I-03`), vụ thuốc lá mất `9/10` và tre `3` năm ở Củ Chi (`I-02`, `SF-04`), và Thanh niên Cộng hòa miền Trung lấn quyền bô lão (`I-04`, `SF-05`). | **Đồng cảm vật chất & bùng nổ nhận thức:** Nhà nước tưởng xếp lại *ngôi nhà* là xếp lại được *quê hương*; những chi tiết cụ thể (mùa thuốc lá, mồ mả, bô lão) khiến khán giả cảm nhận rõ sự đứt gãy đời sống của người nông dân. | `I-12` *(Lăng kính)* · `F-06`, `I-02`, `I-03`, `I-04`, `SF-04`, `SF-05` *(Thiết yếu)* |
| **Chặng 5: Đếm được Số ấp, Sao Không Đếm được Lòng tin? (Lăng kính Arendt)** (`~9:00 – ~12:00`) | Dùng phân biệt *Power* vs. *Violence/Obedience* của Arendt (`I-13`) để tách bộ ba **Kiểm soát – Phục tùng – Chính danh**: đối chiếu biểu đồ `6.000 / 8.500` và đánh giá Taylor `3.353` vs `<= 600` (`F-04`, `VA-04`) cùng cơ chế thổi phồng ngân sách (`I-10`) với thái độ thật của `1.250` hộ Long An (`75%` quay lưng, `25%` im lặng, `I-05`) và phản ứng chủ động từ phía cách mạng & dân làng (*"ba mũi giáp công"*, khẩu hiệu Bến Tượng *"đi sớm về tối..."*, `I-06`, `I-07`, `SF-06`). | **Lật mặt nạ con số:** Giải mã vì sao sự im lặng ban ngày (`25%`) và các bảng báo cáo hàng nghìn ấp lại đánh lừa chính quyền — dẫn tới cao trào chính cư dân tháo dỡ ấp mang về xóm cũ. | `I-13` *(Lăng kính)* · `F-04`, `I-05`, `I-06`, `I-07`, `I-10`, `SF-06` *(Thiết yếu)* |
| **Chặng 6: Bi kịch của Người Cải tạo Xã hội & Hồi kết** (`~12:00 – ~14:00`) | Quay lại chính lời Nhu ngày `22/6/1962` phản đối nhổ rễ dân (`F-03`, `SF-07`), đặt cạnh biên bản `16/11/1963` của Sài Gòn (`F-07`) và hai cách giải thích hậu nghiệm (`H-01` / `I-09` *"case not proved"* vs. sử liệu Việt Nam). Khép ở câu hỏi triết học phổ quát về quyền định đoạt khi nhân danh *"biết điều tốt cho người khác"*. | **Dư âm suy tư (`Takeaway Insight`):** Không kết án đơn giản là "kẻ thiết kế ngu dốt", mà chỉ ra bi kịch hệ thống khi con người vừa là *mục tiêu giải phóng* vừa bị biến thành *nguyên liệu* của bộ máy chỉ tiêu. | `F-03`, `F-07`, `I-09`, `H-01`, `SF-07` *(Thiết yếu)* |

---

### Module 4 — Bản sắc Hình ảnh, Tư liệu & Visual Payoff (`CED-01 v1.0` + `T1/T4`)

- **Ngôn ngữ thị giác:**
  - Tuân thủ nghiêm ngặt **[`CED-01 — Cinematic Editorial 2D`](../../../../../Project-Management/Initiation-phase/Discover/Frameworks/CED-01_Cinematic-Editorial-2D.md)** và [`Channel-vi/Visual-Style-and-Workflow.md`](../../../Channel-vi/Visual-Style-and-Workflow.md): kết hợp `40%` *Ligne Claire* (nét mực sạch `#252C2B`), `30%` *Mid-Century Editorial*, `20%` *Cinematic Illustration*, `10%` *Archival Print Texture*; dùng bảng màu chuẩn `#252C2B..#91B67B`, tuyệt đối không dùng phong cách sơn mài/vàng lá hay skeletal rigging (`CED-MOTION-001`, chỉ dùng `L0–L4`).
  - **Motif xuyên suốt:** *(1)* **Đường chia đôi / Hàng rào** (xuất hiện từ Thumbnail, cổng ấp, bản đồ chia ô vs. đường kinh rạch uốn lượn); *(2)* **Thẻ Polaroid chứng cứ `T1/T4`** ghim băng dính góc lên nền tranh 2D để phân biệt rạch ròi đâu là lời tường thuật minh họa (`T8`, nhãn nhỏ cố định `"Minh họa tái hiện"` `0.0s -> end`) và đâu là văn kiện lịch sử nguyên văn (`T1/T4`).
- **Điểm nhìn thấy được (`Visual Payoff & Asset Readiness`):**

| Khám phá / Chuyển biến | Hình cần thấy, Loại thể hiện (`T1/T2/T4/T8`) & Mã tài sản | Sẵn sàng / Quyền / Nhãn công khai | Tầng phụ trách, Năng lực & Dự phòng |
| :--- | :--- | :--- | :--- |
| **Nghịch lý mở đầu & Hai dòng điện của Nhu** | Tranh `CED-01` (`T8`) Dinh Gia Long / cổng rào + Thẻ Polaroid trích `SRC-464` tr. `21` (`VA-02b`) & thẻ `FRUS II/323` (`VA-06`) | `VA-02b` & `VA-06` `🟢 CLEARED`; tranh `VA-08` `T8` gắn `"Minh họa tái hiện"` | Tầng 6–8 vẽ master frame `>= 1920×1080`; dự phòng dùng trực tiếp ảnh `NARA` `VA-01`/`VA-03` kết hợp thẻ `T4`. |
| **Pháo đài vs. Nhà tù (Hobbes & Long An ban đêm)** | Polaroid nguyên văn tr. `13` sách Sài Gòn (`VA-02a`: *"the people would believe that they were imprisoned"*) + Tranh `CED-01` (`T8`) chốt gác ban đêm cô độc vs. cảnh NARA `VA-03` | `VA-02a`, `VA-03` `🟢 CLEARED`; `VA-08` (`T8`) hợp lệ trên `Channel-vi/` | Tầng 6–8 dựng chuyển động `L1/L2` ánh đèn/bóng tối; dự phòng dùng clip đêm/hàng rào `VA-03` (`contain`). |
| **Hai đôi mắt nhìn ngôi làng (Scott `1998`)** | Sơ đồ `T4-EXPLANATORY` (`VA-07`) chia đôi khung: *Làng trong mắt nông dân* (ruộng, mồ mả, kinh rạch) vs. *Làng trên bản đồ quản lý* (ô số hộ, địa giới, `2,5 km`) + ảnh thật `VA-01` (`Xóm Huế`) & bản đồ `FX-08` (`VA-09`) | `VA-01`, `VA-07`, `VA-09` `🟢 CLEARED`; gắn rõ chú thích *"Minh họa khái niệm"* (`VA-07`); `0` dùng ảnh bìa sách `VA-10` | Tầng 6–8 render sơ đồ qua Remotion / `vidkit` (`1920×1080 @ 24 fps`); dữ liệu Củ Chi (`I-02`) hiện bằng thẻ chữ `T4` (không dùng ảnh quét `VA-11`). |
| **Số ấp phóng đại vs. Im lặng `75%/25%` (Arendt)** | Biểu đồ gốc *Pentagon Papers* (`VA-04`, `6.000 → 8.500`) + Sơ đồ `T4` bộ ba *Kiểm soát – Phục tùng – Chính danh* (`VA-07`) + Thẻ `USIA 1.250 hộ` (`VA-06`) & Tranh `CED-01` dân Bến Tượng tháo rào về xóm cũ (`VA-08`) | `VA-04`, `VA-06`, `VA-07` `🟢 CLEARED`; `VA-08` (`T8`) gắn `"Minh họa tái hiện"` | Tầng 6–8 tách lớp `L1/L2` cho biểu đồ `VA-04` (`BP-01/03`) và sơ đồ `VA-07`. |
| **Bi kịch lý tưởng `22/6/1962` vs. Kết cục `16/11/1963`** | Cặp thẻ văn kiện đối lập `FRUS II/227` (`VA-06`) vs. Biên bản `16/11/1963` (`VA-06`) + Cảnh kết rộng cánh đồng/ngôi làng mở (`VA-08` `T8`) $\rightarrow$ `Selected Sources` | `100%` `🟢 CLEARED` | Tầng 6 giữ thẻ `Selected Sources` đủ `~10 s` cho người xem đọc trên điện thoại. |

---

### Module 5 — Bản sắc Âm thanh & Trải nghiệm Nghe

- **Thiết kế nghe (`03_STYLE_GUIDE.md` §3):**
  - *Giọng đọc:* Giọng tiếng Việt chuẩn của `Channel-vi/` (`VOICE_PERSONA`: điềm tĩnh, gãy gọn, trí thức, có lực khi đọc nghịch lý và chất vấn triết học nhưng không lên gân hay mỉa mai rẻ tiền; nhịp tham khảo `120–145 WPM`). Khi đọc lời trích của Ngô Đình Nhu hoặc nông dân Bến Tượng, giữ giọng kể tách biệt có dẫn nguồn rõ ràng, không nhập vai kịch.
  - *Âm nhạc & Môi trường:* Chọn nhạc nền tối giản mang sắc thái trầm tư – phân tích (dây trầm/piano chậm), chuyển sắc thái rõ giữa các chặng (hơi căng ở Chặng 2 Dinh Gia Long, u tối ở Chặng 3 ban đêm, lắng và mở ở Chặng 6); giữ nhạc nền dưới giọng đọc `12–26 dB` (`D-135`/`D-138`), tổng đầu ra đạt `-14.0 LUFS ±1.0` (`TP ≤ -1.0 dBFS`).
  - *Âm thanh thiết kế:* Tiếng lật hồ sơ, tiếng máy đánh chữ/điện tín nhẹ khi bật thẻ Polaroid `FRUS`, tiếng gió đồng/côn trùng đêm ở cảnh Long An — **ghi chú minh bạch là âm thanh thiết kế hỗ trợ kể chuyện, không giả làm băng ghi âm lịch sử**.
- **Silence Map (Bản đồ Khoảng lặng có chủ đích):**
  1. `~0:38–0:40` *(cuối Chặng 1, `~1.5 s`, giữ Room Tone `-36 dB`)*: Ngắt ngay sau câu hỏi trung tâm (*"Liệu con người có thể bị ép buộc trở thành những công dân tự nguyện?"*) để người xem tự nghĩ trước khi bước vào Dinh Gia Long.
  2. `~5:50` *(cuối Chặng 3, `~1.5 s`)*: Lắng lại sau hình ảnh hàng rào pháo đài và hàng rào nhà tù giống hệt nhau về mặt vật lý.
  3. `~11:50` *(cuối Chặng 5, `~2.0 s`)*: Dừng trước khi quay về bức điện ngày `22/6/1962` của chính Nhu — tạo nhịp chuyển từ câu chuyện thất bại sang bi kịch sâu hơn về lý tưởng và bộ máy.

---

### Module 6 — Góc nhìn Biên tập, Tiếp cận & Storytelling Fuel

- **Góc nhìn & nguyên liệu (`SF-01..SF-07`):**
  - Thực hiện triệt để kỷ luật **`4` tầng nhận thức của [D-197](../../../../../Decisions/D-197_amn13-vi-philosophical-history-essay-strategic-hamlets.md)**: khi dẫn Hobbes (`I-11`), Scott (`I-12`) hoặc Arendt (`I-13`), lời dẫn phải gọi tên rõ đây là lăng kính phân tích hậu nghiệm; khi dẫn `RAND` (`SF-04`), `USIA` (`SF-05`), `FRUS` (`SF-01`, `SF-03`, `SF-07`), hay truyền đơn Bến Tượng (`SF-06`), giữ nguyên *Spoken Alias* và giới hạn địa phương (`Củ Chi`, `Long An`, `Bến Tượng`).
  - **Không** giấu bằng chứng trái chiều: giữ đầy đủ nhận xét tích cực ban đầu ở một số điểm Vĩnh Long/Kiến Hòa (`I-08`), cảnh báo nội bộ của chính Nhu ngày `22/6/1962` (`F-03`), và vai trò chủ động của Mặt trận Dân tộc Giải phóng (`I-07`).
- **Audience Contract (`Track VI Domestic-VN`):**
  - *Giải mã chức năng khái niệm:* Không giải thích thừa địa danh Việt Nam hay phong tục làng xã quen thuộc (`[ED-PRIN-06]`); ngược lại, mọi khái niệm triết học (*Chủ nghĩa Nhân vị*, *khế ước xã hội*, *tính khả đọc / legibility*, *chính danh vs. phục tùng*) phải được giải nghĩa ngay bằng một hình ảnh/vật chứng cụ thể tại làng quê (`biển số nhà`, `thẻ căn cước`, `giờ đóng cổng 18:00`, `tre 3 năm`).
  - *Bản đồ `FX-08` (`VA-09`):* Hiển thị đúng biên giới đất liền ([D-108](../../../../../Decisions/D-108_amn13-maps-borders-and-zoom-in.md)) và đầy đủ Hoàng Sa, Trường Sa ([D-147](../../../../../Decisions/D-147_amn13-paracel-spratly-allowed-on-maps.md)); tự hiểu khi tắt tiếng.

---

## 4. QG-3 & 🔴 HG-1

Dùng bảng ACCEPTANCE gốc trong `Docs/Documentary-System/common/workflows/P2_directing-and-creation/WORKFLOW_03_DOCUMENTARY_DIRECTING.md`.

| Mã | Kết quả và bằng chứng tại Blueprint |
| :--- | :--- |
| `[QG3-CRIT-1]` | **PASS** — Toàn bộ 6 module giữ đúng phạm vi `01`/`02` (`v1.1`), không viết lời thoại hay shot list, `0` tài sản `🔴`, tách rạch ròi `Evidence Layer` (`VA-01..07`, `VA-09`) vs. `Visual Layer` (`VA-08` `T8`), mọi phụ thuộc (`>= 1920×1080` cho `VA-08`) đã khóa phương án. |
| `[QG3-CRIT-2]` | **PASS** — Gắn đúng bản sắc `AMN-13` `Channel-vi/` (`CED-01` + `VOICE_PERSONA`) cùng ngoại lệ `D-197`; nối khớp Packaging (`51` ký tự) với cửa mở `0:00–0:40` và hai engine (`D-190`). |
| `[QG3-CRIT-3]` | **PASS** — Cân bằng đủ `[AXIS-MIL]` và `[AXIS-HUM]` qua `[HUM-SCHEMA]` (*Collective Human Anchor* cho `U-01` + vị thế Ngô Đình Nhu dựa hoàn toàn trên `F-01`, `F-03`, `F-08`). |
| `[QG3-CRIT-4]` | **PASS** — Module 5 bám sát `03_STYLE_GUIDE.md` §3 (`-14 LUFS`, room tone `-36 dB`, tách âm thanh thiết kế khỏi lịch sử) kèm `3` điểm trong Silence Map. |
| `[QG3-CRIT-5]` | **PASS** — Module 3 & Module 6 hiệu chỉnh đúng `Track VI Domestic-VN` (bỏ giải thích thừa bối cảnh Việt Nam, neo thuật ngữ triết học vào chi tiết đời sống làng xã). |
| `[QG3-CRIT-6]` | **PASS** — Đã so sánh `Phương án 1A` (Essay qua Va đập Chủ thể — khuyến nghị) vs. `Phương án 1B` (Essay 5 chương theo tên Triết gia), giải trình rõ dấu ấn và biến thể đầu tiên cho dòng *Philosophical History Essay* trên `Channel-vi/`. |
| `[QG3-CRIT-7]` | **PASS** — Các payoff nhận thức và thị giác đều neo vào bằng chứng `F/I/H` và tài sản `VA-01..09`; kết phim giữ câu hỏi mở + `Selected Sources` + màn hình kết chuẩn §1.3. |
| `[QG3-CRIT-8]` | ⚪ **Pending — chờ quyết định của Owner** *(cần Owner duyệt `03_DIRECTOR_BLUEPRINT.md` kèm xác nhận ngoại lệ `[PREC-02]` trong [D-197](../../../../../Decisions/D-197_amn13-vi-philosophical-history-essay-strategic-hamlets.md) để khóa `PACKAGING-LOCKED` và mở Tầng 4)*. |

### Khối Ký duyệt Cổng cứng `🔴 HG-1` (Owner Sign-off)

- **Ngày và lời duyệt:** [Chờ Owner duyệt Blueprint & xác nhận `D-197`]
- **Hướng được duyệt, phiên bản và điều kiện:** [Chờ Owner chốt `Phương án 1A` vs. `1B` và phiên bản `03_DIRECTOR_BLUEPRINT.md v1.0`]
- **Packaging và `REVALIDATION_SCOPE` (nếu đổi trọng yếu):** [Chờ khóa `PACKAGING-LOCKED` cho `Ấp chiến lược: Có thể ép buộc con người trở nên tự do?`]
