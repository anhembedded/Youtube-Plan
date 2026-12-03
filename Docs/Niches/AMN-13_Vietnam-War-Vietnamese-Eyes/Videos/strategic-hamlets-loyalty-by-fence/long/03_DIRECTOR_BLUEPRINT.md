# 03 — Bản Thiết kế Đạo diễn (Director Blueprint)

<!-- SCHEMA: DIRECTORS_BLUEPRINT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** Ấp chiến lược: Có thể ép buộc con người trở nên tự do? (`strategic-hamlets-loyalty-by-fence`)
- **Định dạng:** Bản dài tài liệu (16:9) <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Đạo diễn (`ACTIVE_DIRECTING_PROFILE`):** `Profile B: Long 16:9` (`0:00–0:30` xác nhận lời hứa mở đầu, tiến triển khám phá mỗi `~2–3 phút`, khoảng lặng `1.0–2.5 s` giữ Room Tone `-36 dB`, thời lượng tự nhiên `~14 phút` trong khung `~12–15 phút` theo [D-163](../../../../../Decisions/D-163_remove-long-form-duration-cap-natural-runtime.md))
- **Hồ sơ Hiện thực hóa (`REALIZATION_PROFILE`):** `CED-01 v1.0` (`1920×1080 @ 24 fps`, limited animation `L0–L4`, `CED-MOTION-001` cấm rigging, Hybrid `vidkit` + Remotion theo [D-175](../../../../../Decisions/D-175_amn13-vi-hybrid-vidkit-remotion-motion-comic.md) & [D-181](../../../../../Decisions/D-181_ced01-cinematic-editorial-2d-and-pilot-target.md)) · Tách `Evidence Layer (T1/T2/T4)` khỏi `Visual Layer (T8 CED-01)`
- **Ngách:** AMN-13 · Where They Stood: Vietnam War (`Channel-vi/`, *Hồ Sơ Bằng Tranh: Chiến Tranh Việt Nam*, `Track VI Domestic-VN`)
- **Ngày lập / Sửa đổi:** 2026-12-02 *(v1.1 — chỉnh sửa theo review `HG-1` lần 1 của Owner)* <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-3` / 🔴 `HG-1`
- **Trạng thái:** 🟢 Owner đã duyệt (HG-1) <!-- ENUM: "🟡 Draft" / `REVISE` / `HOLD` / `PIVOT` / `BLOCKED` / `🟡 Chờ Owner duyệt (HG-1)` / `🟢 Owner đã duyệt (HG-1)` -->

---

## 1. Tuyên ngôn Đạo diễn & Tính khả thi

- **Trải nghiệm chủ đạo:** Dựng một *Philosophical History Essay* dài `~14 phút` theo Phương án `1A` (**Khám phá qua Va đập Chủ thể**), mang cảm giác như đang ngồi nghe *một người bạn thông minh, am hiểu lịch sử, giàu óc quan sát và có duyên kể chuyện* cùng đi tìm đáp án cho một câu hỏi khó — **không phải** một bài giảng học thuật hay bản luận tội định sẵn kết quả. Nhịp cảm nhận của khán giả đi qua `4` nấc chuyển biến thực sự:
  1. Ban đầu tưởng đây chỉ là một nghịch lý kỳ quặc về hàng rào (`0:00–0:30`).
  2. Khi bước vào logic của Ngô Đình Nhu, bất ngờ nhận ra đề án này có những lý lẽ đáng suy nghĩ (`0:30–3:10`).
  3. Khi đi qua cánh cổng gác ban đêm, cây tre ba năm, làng kinh rạch, báo cáo thành tích và áp lực chiến tranh, thấy lý lẽ đó chạm vào những vấn đề khó lường cả trong thiết kế lẫn thực thi (`3:10–11:40`).
  4. Cuối cùng, không còn chắc câu hỏi ban đầu đã là câu hỏi đúng nhất — mà bước sang một câu hỏi rộng mở hơn về quyền "dạy" người khác cách tự do (`11:40–14:00`).
- **Điều kiện đầu vào & Trạng thái quy trình:**
  - `01_EDITORIAL_DIRECTION.md` `v1.0` (`🟢 PASS QG-1`), `02_SOURCE_DOSSIER.md` `v1.1` (`🟢 PASS QG-2` — đã có `F-08` từ `SRC-535`).
  - Ngoại lệ thể loại `[PREC-02]` tại [D-198](../../../../../Decisions/D-198_amn13-vi-philosophical-history-essay-strategic-hamlets.md) **đã được Owner phê chuẩn (`Accepted`, `SRC-541`) đồng thời với `🔴 HG-1`** (ngày `2026-12-02`).
  - Các quyết định `APPROVED` ở vòng review `HG-1` lần 1: `Creative Direction 1A`, `Philosophical History Essay`, `CED-01 Hybrid`, `Packaging`; bản `v1.1` đã xử lý các hạng mục `REVISE` và được Owner duyệt tiến hành ở vòng 2 (`"Duyệt, move next"`, `2026-12-02`, `SRC-541`).
- **Ràng buộc định dạng & ngách:** Khóa `Track VI Domestic-VN` (`00_PROJECT_CONSTITUTION.md` §0, `Channel-vi/Visual-Style-and-Workflow.md` v2.0); `0` `T7` ảnh AI giả tư liệu; nhãn cố định `"Minh họa tái hiện"` (`0.0s -> end`, `panel: false`) cho mọi cảnh `T8 CED-01`; không bịa tâm lý cá nhân (`[RED-03]`); không suy diễn vượt phạm vi nguồn.
- **Phụ thuộc trọng yếu:** Toàn bộ tài sản `Evidence Layer` (`VA-01..VA-07`, `VA-09`) đều `🟢 CLEARED`. Điểm phụ thuộc sản xuất tại Tầng 6–8 là bộ khung hình `CED-01` (`VA-08`, `T8`) phải đạt độ phân giải đầu vào **`>= 1920×1080` native** trước `HG-2` (bài học từ `TASK-019`). Không phát sinh `[TECH-REQUEST]` mới cho `vidkit`.

---

## 2. Trục Nội dung & Điểm tựa

| Trục áp dụng (dẫn Layer 0 `00_PROJECT_CONSTITUTION.md` §3) | Điểm tựa cụ thể | Quan hệ với câu chuyện và mã bằng chứng |
| :--- | :--- | :--- |
| **Trục Vĩ mô (`[AXIS-MIL]` — Thiết kế Chính trị, Bộ máy Thực thi & Chiến tranh)** | **Ngô Đình Nhu · Bộ máy Hành chính/Quân sự VNCH · Mặt trận Dân tộc Giải phóng** | Đặt trọn bài toán `87%` nông thôn, thuyết Nhân vị *"hai dòng điện"* và yêu cầu *"khế ước xã hội"* của Nhu (`F-01`, `F-02`, `F-03`, `F-08`); theo dõi cách bộ máy các tỉnh chạy đua số lượng và mệnh lệnh quân sự ban đêm (`F-04`, `F-05`, `F-06`, `I-10`); đồng thời giữ đủ tác nhân đối kháng có tổ chức của phía cách mạng (*"ba mũi giáp công"*, `I-07`). |
| **Trục Vi mô (`[AXIS-HUM]` — Đời sống Vật chất & Con người Nông thôn)** | **Điểm tựa tập thể xác thực (`Collective Human Anchor` cho `U-01`):** *(a)* Nông dân Củ Chi mất tre `3` năm & vụ thuốc lá; *(b)* `1.250` hộ dân Long An trong khảo sát `USIA`; *(c)* Cộng đồng `201` hộ Bến Tượng & cư dân Đồng bằng | Neo mọi suy tư triết học vào vật thể bình thường và kinh nghiệm sống thật: cây tre, vụ thuốc lá, ngày công (`I-02`), cấu trúc làng mở & uy tín bô lão (`I-03`, `I-04`), phân hóa thái độ theo mức độ an ninh (`I-05`, `I-08`), và hành động của cư dân năm `1963` (`I-04`) lẫn phong trào năm `1964` (`I-06`). |

**`[HUM-SCHEMA]` (Điểm tựa Tập thể `Collective Human Anchor` cho `U-01` + Vị thế Người hoạch định `Ngô Đình Nhu`):**
- *Phạm vi áp dụng (`[RULE-03-HUMAN-SCHEMA]`):* Vì `U-01` ghi nhận hồ sơ hiện có chưa có hồi ký cá nhân định danh riêng của một nông dân trong ấp, áp dụng **Điểm tựa tập thể xác thực** (Củ Chi, Long An, Đồng bằng, Bến Tượng) và **cấm** bịa tên cá nhân hay nội tâm (`[RED-03]`). Với **Ngô Đình Nhu**, toàn bộ lập luận dựa 100% vào phát biểu công khai và biên bản ngoại giao (`F-01`, `F-03`, `F-08`), không suy đoán động cơ tâm lý ngoài tài liệu.
1. **Circumstance & Role:** Ở Sài Gòn năm `1962`, Nhu đối diện bài toán một xã hội `87%` dân nông thôn chưa được tổ chức trước chiến tranh du kích (`F-08`); dưới ruộng, người nông dân vùng tranh chấp đứng giữa áp lực chiến sự, yêu cầu của du kích và lệnh dựng rào cấp tốc (`I-02`, `I-08`).
2. **Lived Event & Choice:** Ở một số nơi có mối đe dọa trực tiếp và an ninh ổn định hơn đầu `1962`, người dân từng thấy đường sá dễ đi lại hơn (`I-08`); ngược lại, tại vùng chịu lao động nặng như Củ Chi hay thiếu bảo vệ ban đêm như Long An, gánh nặng `45–90` ngày xâu, mất tre `3` năm, sụt vụ thuốc lá (`I-02`) và lệnh cấm quân chủ lực ứng cứu sau khi trời tối (`F-05`) khiến chi phí vượt xa lợi ích.
3. **Agency & Action:** Cư dân không chỉ chịu đựng thụ động: ở nhiều điểm Đồng bằng cuối `1963` có hộ tự tháo rào quay về đất cũ (`I-04`); riêng tại Bến Tượng giữa năm `1964` (`5–9/1964`, sau khi chính quyền Diệm–Nhu đã đổ), cư dân rải truyền đơn đòi tự do đi lại và dùng xe bò kéo mái tôn về xóm cũ (`I-06`) trong bối cảnh chiến dịch *"ba mũi giáp công"* của Mặt trận Dân tộc Giải phóng (`I-07`).
4. **Cost & Consequence:** Nông dân vùng hẹp biên độ sinh tồn gánh nợ nần sau mất mùa (`I-02`), mất nguồn tre dự phòng (`I-02`) và sống trong giao tranh; còn chương trình của Nhu tan rã vào cuối `1963` — ghi nhận trong chính biên bản ngày `16/11/1963` tại Sài Gòn (`F-07`).
5. **Direct Voice & Memory:** Bảo tồn qua phỏng vấn thực địa `RAND` (`SF-04`), khẩu hiệu truyền đơn Bến Tượng `5/1964` (`SF-06`), khảo sát `USIA` (`SF-05`), văn bản VNCH `2/1963` (`SF-02`), và nguyên văn trao đổi của Nhu tại Dinh Gia Long (`SF-01`, `SF-07`).

---

## 3. Sáu Module Đạo diễn

### Module 1 — Hướng Sáng tạo, Narrative Engine & Lời hứa Người xem

- **Hướng sáng tạo của video:** Kế thừa bản sắc **`Channel-vi/` (*Hồ Sơ Bằng Tranh*, `CED-01`)** và **`AMN-13`** (`00_PROJECT_CONSTITUTION.md` §0–§2, `01_EDITORIAL_RULES.md` §1, `03_STYLE_GUIDE.md` §1): giọng kể điều tra điềm tĩnh, thông minh, giàu sức quan sát (`VOICE_PERSONA: Restrained, Grounded & Dignified`), đặt thẻ tư liệu thật (`T1/T4`) bên cạnh minh họa `CED-01` (`T8`) và sơ đồ khái niệm (`T4`). Định hướng thể loại theo đề xuất [D-198](../../../../../Decisions/D-198_amn13-vi-philosophical-history-essay-strategic-hamlets.md) (`🔵 Proposed`, chờ Owner duyệt).
- **Nguyên tắc Dẫn chuyện Khám phá (`Discovery Architecture` — từ Vật thể/Sự kiện đến Triết học):**
  - *Không giảng bài trước, không tuyên án trước:* Khán giả gặp **cánh cổng, cây tre, tờ báo cáo, con số khảo sát** trước; tên các triết gia (**Hobbes, Scott, Arendt**) chỉ bước vào *sau* như công cụ giúp gọi tên chính xác điều ta vừa tận mắt thấy — tuyệt đối không đóng vai ba vị giảng viên chia ba chương cứng nhắc, và **không dùng lăng kính triết học như bằng chứng lịch sử trực tiếp**.
  - *Mở nhiều cách lý giải lịch sử:* Giữ nguyên sự căng thẳng giữa `3` lời giải thích cho kết cục cuối `1963`: *(1)* bộ máy thực thi chạy theo chỉ tiêu làm biến dạng thiết kế; *(2)* bản thân thiết kế *"dân chủ/tự do trong khuôn khổ cưỡng chế"* mang mâu thuẫn nội tại khó hóa giải; và *(3)* áp lực chiến sự cùng chiến lược đối kháng chủ động của Mặt trận Dân tộc Giải phóng (`I-07`, `I-09`, `H-01`).
- **Narrative Engine & câu hỏi mở đường:** **`Hybrid: Cognitive Contradiction × Hidden Mechanism × Consequence & Stakes`**. Hành trình câu hỏi đi từ *tò mò cụ thể* (*"Ngoài ngăn vào và ngăn ra, một hàng rào còn làm được gì?"*) $\rightarrow$ *hiểu thiết kế* (*"Vì sao một người như Ngô Đình Nhu lại tin hàng rào có thể dạy dân tự do?"*) $\rightarrow$ *va chạm thực địa* $\rightarrow$ *câu hỏi mở ở phút cuối* (*"Khi ai đó nói đang dạy bạn trở nên tự do, bạn có được tự do từ chối bài học ấy không?"*).
- **Nâng cấp `Entertainment Engine` (Thưởng thức Trí tuệ & Duyên kể chuyện):**
  - Không hạ thành hài kịch và **tuyệt đối không hài hước trên nỗi đau của con người**, nhưng tạo sức hút của một người quan sát sắc sảo qua `5` lớp nhịp điệu:
    1. **Wit (Sự dí dỏm tiết chế):** Chỉ ra những trớ trêu của bộ máy hành chính giấy tờ — chẳng hạn lợi thế lớn nhất của việc quản lý ngôi làng trên bản đồ là *những ngôi nhà trên giấy không bao giờ phàn nàn khi bạn dời chỗ chúng; chỉ người sống trong đó mới phàn nàn*.
    2. **Curiosity (Tò mò từ chi tiết nhỏ):** Đặt câu hỏi nhỏ nhưng móc chặt vào mạch lớn (*"Tại sao một cây tre lại làm hỏng cả một kế hoạch quốc gia?"*).
    3. **Visual irony (Trớ trêu thị giác):** Đặt biểu đồ/bảng báo cáo thành tích thẳng tắp cạnh hình ảnh hàng rào hoặc mảnh ruộng thực địa.
    4. **Intellectual surprise (Bất ngờ nhận thức):** Bắt đầu bằng một chi tiết kinh tế/hành chính tưởng nhỏ (như lệnh cấm hành quân đêm hay vụ thuốc lá), rồi mở ra một nguyên lý triết học lớn về khế ước hay *legibility*.
    5. **Emotional contrast (Đối lập cảm xúc):** Chuyển nhịp đúng lúc từ ngôn ngữ trừu tượng trên bàn họp Dinh Gia Long về lại đời sống cụ thể bên bờ kênh, rồi lại lùi ra nhìn toàn cảnh.
- **Hướng đề xuất (`Phương án 1A` — đã `APPROVE` ở `HG-1` lần 1):**
  - Giữ **Phương án `1A` *(Essay qua Va đập Chủ thể)***: lịch sử đặt ra vấn đề, triết học chỉ xuất hiện phía sau để gọi tên vấn đề; bác Phương án `1B` (chia chương theo tên triết gia) vì dễ biến lịch sử thành ví dụ minh họa cho giáo trình triết học.
- **Dấu ấn & biến thể (`RULE-03-NOVELTY`):** Tác phẩm dài đầu tiên trên `Channel-vi/` kết hợp ngôn ngữ `CED-01` (`L0–L4`) + thẻ Polaroid `T1/T4` cho dòng *Philosophical History Essay*, kể những câu chuyện quyền lực lớn thông qua các vật thể bình thường (`cây tre`, `cánh cổng`, `thẻ căn cước`, `mái tôn`).

---

### Module 2 — Trải nghiệm, Packaging-to-Opening Bridge & Nhịp

- **Packaging & Xác nhận `0:00–0:30` (`APPROVE` Packaging, `REVISE` Opening về đúng `30 s`):**
  - *Tiêu đề khuyến nghị (Phương án A từ Tầng 1):* **`Ấp chiến lược: Có thể ép buộc con người trở nên tự do?`** (`51` ký tự) — *Phương án B dự phòng:* `Ấp chiến lược: Khi nhà nước xây lòng trung thành bằng rào` (`57` ký tự).
  - *Thumbnail `16:9` (`CED-01` + `T4`):* Chia đôi khung hình bằng một hàng rào tre/kẽm gai chéo: nửa trái là bản đồ hành chính/ô vuông sạch sẽ nhìn từ trên cao; nửa phải là mái nhà lá và người nông dân nhìn qua khe rào hướng ra ruộng lúa.
  - *Mở đầu tình huống trong đúng `0:00–0:30` (Click-Promise Validation):* Thay thế lối liệt kê 3 nghịch lý bằng **một tình huống thị giác cụ thể**, chưa kết luận chính sách sai mà khiến người xem muốn biết vì sao nó từng được tin là đúng:
    - `0:00–0:08` *(Cận hàng rào bao quanh làng — minh họa định hướng)*: Đặt câu hỏi phổ thông về hai lý do con người dựng hàng rào: *ngăn thứ gì đó đi vào, hoặc ngăn thứ gì đó đi ra*.
    - `0:08–0:18` *(Camera đi từ ngoài hàng rào vào bên trong)*: Quan sát trực giác rằng nhìn từ xa, hai loại hàng rào ấy trông chẳng khác nhau là mấy.
    - `0:18–0:30` *(Chuyển sang hồ sơ `1962` của Ngô Đình Nhu)*: Mở nút bất ngờ — năm `1962` ở miền Nam Việt Nam, có người tin rằng hàng rào còn làm được điều thứ ba: *dạy con người cách trở nên tự do*. *(Lưu ý biên tập: câu chữ trên là gợi ý dẫn chuyện ở Blueprint, không phải trích nguyên văn lời Nhu).*
- **Nhịp & cầu nối độc lập (`Profile B: Long 16:9` · `~14 phút`):**
  - Nhịp đi từ *tò mò nhẹ nhàng* (`0:00–0:30`) $\rightarrow$ *hấp dẫn lý thuyết sắc nét* (`0:30–3:10`) $\rightarrow$ *do dự cân bằng* (`3:10–5:30`) $\rightarrow$ *đồng cảm chi tiết đời thường* (`5:30–8:25`) $\rightarrow$ *trớ trêu hành chính & cao trào xung đột* (`8:25–11:40`) $\rightarrow$ *lắng sâu, bỏ ngỏ câu hỏi* (`11:40–14:00`).
  - *Standalone:* Tự cung cấp đủ bối cảnh chiến tranh du kích đầu thập niên `1960` và mục tiêu `1962` (`F-01`, `F-08`), hoàn toàn độc lập với 3 tập `Track EN`.
- **Kết mở & hành động sau câu chuyện (`03_STYLE_GUIDE.md` §1.3):**
  - Không đọc lời kêu gọi *"đăng ký kênh"* bằng giọng nói; không kết bằng bài học đạo đức hay một chân lý đóng khung.
  - Khép Chặng 6 bằng nhận định cân bằng giữa *khả năng thực thi sai*, *mâu thuẫn tự thân trong thiết kế*, và *bối cảnh chiến tranh*, rồi dừng ở câu hỏi mở (kiểu: *"Khi một người nói với bạn rằng họ đang dạy bạn cách trở nên tự do, liệu bạn có được tự do từ chối bài học ấy không?"*) — **không giải thích thêm**, giữ hình ảnh cánh cổng và khoảng lặng Room Tone.
  - Sau khoảng lặng kết, giữ bảng `Selected Sources` (`FRUS II/227, II/319, II/323, IV/352, IV/382, 1964 I/90`; `Viet Nam's Strategic Hamlets 1963`; `RAND RM-3208`; `Pentagon Papers IV.B.2`; `TTLTQG II via Vietnamese Scholarship`; `Hobbes / Arendt via SEP`; `Scott 1998`) trong `~10 s`, rồi chuyển sang màn hình kết **HỒ SƠ BẰNG TRANH** (`Channel-vi/`) có nút Subscribe và ô xem tập kế tiếp (nếu đã công khai trên kênh VI; không dùng chữ giữ chỗ).

---

### Module 3 — Trình tự Thông tin, Khả năng hiểu & Tiến triển (`6 Chặng` Khám phá)

*Ghi chú trình tự thời gian bắt buộc cho Tầng 4–5:* Giai đoạn trọng tâm của câu chuyện là **`1962 – 11/1963`**; mọi dẫn chứng từ **`1964`** (như khảo sát `USIA` công bố `3/1964` `I-05` hay phong trào tháo ấp ở Bến Tượng `5–9/1964` `I-06`) phải đánh dấu mốc năm rõ ràng để không gây ngộ nhận rằng sự kiện năm `1964` là nguyên nhân làm sụp đổ chương trình tháng `11/1963`.

| Chặng (`Thời lượng dự kiến` · Trạng thái cảm nhận) | Câu hỏi riêng của Chặng & Nhịp khám phá (*Sự kiện/Vật thể trước $\rightarrow$ Triết học sau*) | Giá trị thưởng thức & Phần thưởng nhận thức khiến người xem đi tiếp | Bằng chứng & Phạm vi chặt chẽ |
| :--- | :--- | :--- | :--- |
| **Chặng 1: Một hàng rào có thể làm được những gì?** (`0:00 – 0:30` · *Tò mò*) | *Câu hỏi:* Hàng rào sinh ra để ngăn vào hay ngăn ra — và tại sao lại có người tin nó tạo ra tự do? Dựng tình huống hình ảnh `30 s` giới thiệu bối cảnh `1962`, chưa tuyên bố chính sách đúng hay sai. | **Cú móc tự nhiên:** Xác nhận đúng lời hứa tiêu đề trong `30 s` bằng giọng kể gọn và hóm nhẹ; người xem muốn bước vào để xem tác giả đề án đó thực sự nghĩ gì. | `F-01` *(mốc `1962`)*, `SF-02` *(hình tượng hàng rào)* |
| **Chặng 2: Người đàn ông muốn dạy một quốc gia cách tự do** (`0:30 – 3:10` · *Bất ngờ*) | *Câu hỏi:* Vì sao một người có hệ thống tư tưởng lại tin mình có thể thiết kế nền tự do từ hàng rào? Trình bày trọn vẹn bài toán `87%` nông thôn và `3` vấn đề của nước chậm phát triển theo góc nhìn Nhu (`F-08`), ẩn dụ *"hai dòng điện"* (`F-01`, `F-02`), câu *"tự do tự giành lấy quý hơn tự do ông già Noel"* (`F-08`), và yêu cầu bầu cử kín như *"khế ước xã hội"* (`F-03`). | **Bất ngờ trí tuệ:** Người xem từng nghĩ chính sách này thuần túy vô lý nay thấy nó có hẳn một logic tự biện sắc sảo $\rightarrow$ *Thắc mắc tự bật ra:* Nếu trên giấy chặt chẽ vậy, chuyện gì xảy ra khi bản vẽ này chạm vào đời thực? | `F-01`, `F-02`, `F-03`, `F-08`, `SF-01` · *Cảnh báo sớm từ chính `FRUS`:* `I-01` *(Rufus Phillips)* |
| **Chặng 3: Một lời đề nghị không hẳn vô lý** (`3:10 – 5:30` · *Do dự*) | *Câu hỏi:* Cánh cổng ấy bảo vệ ai — và điều kiện gì khiến một người chấp nhận bước vào sau hàng rào? Công nhận nơi từng bị chiến sự/thu thuế đe dọa đầu `1962` có hộ thấy đi lại yên ổn hơn (`I-08`), nhắc lời tự cảnh báo trên tr. `13` ấn phẩm Sài Gòn (`F-02`: *"the people would believe that they were imprisoned"*), rồi dẫn sự thật ở Long An: lệnh cấm quân chủ lực ứng cứu sau khi trời tối (`F-05`). *Chỉ sau tình huống đó mới giới thiệu **Thomas Hobbes** (`I-11`)* như người từng gọi tên nguyên lý này: nghĩa vụ phục tùng chấm dứt khi sự bảo vệ không còn. | **Sự do dự có chiều sâu:** Không vội chê bai; hiểu rằng đổi tự do lấy an toàn là giao dịch hợp lý — nhưng khi bên giữ cổng vắng mặt ban đêm, câu hỏi *"ai đang bảo vệ ai"* tự mở ra. | `I-08` *(Phản chứng bắt buộc)* · `F-02`, `F-05`, `SF-02`, `SF-03` · `I-11` *(Hobbes — công cụ soi chiếu sau thực địa)* |
| **Chặng 4: Ba năm của một cây tre** (`5:30 – 8:25` · *Đồng cảm & Khám phá*) | *Câu hỏi:* Tại sao một cây tre lại quan trọng với số phận một quốc sách? Đi từ chi tiết đời thường ở Củ Chi (`45–90` ngày công, vụ thuốc lá giảm còn `1/10`, cây tre mất `3` năm mọc lại nhưng hàng rào tạm mục trong `1` năm — `I-02`), nối sang làng "mở" kinh rạch Nam Bộ (`I-03`), quy chuẩn chu vi `2,5 km` & giờ đóng cổng `18h–6h` (`F-06`), và chuyện Thanh niên Cộng hòa miền Trung lấn quyền bô lão (`I-04`). *Từ nghịch lý "một bên thấy vật liệu, một bên thấy ba năm chờ đợi", mới nhắc **James C. Scott** (`I-12`, 1998)* đã gọi tên cơ chế đơn giản hóa từ bản đồ này (*legibility*). | **Wit + Đồng cảm vật chất:** Khán giả bật cười nhẹ trước cảnh quản lý làng trên giấy (*nhà trên bản đồ không có ý kiến*), rồi chùng xuống khi thấy sinh kế, mồ mả và trật tự cộng đồng bị đứt gãy ngoài đồng. | `I-02`, `I-03`, `I-04`, `F-06`, `SF-04`, `SF-05` · `I-12` *(Scott — công cụ soi chiếu sau thực địa)* |
| **Chặng 5: Những con số rất đẹp** (`8:25 – 11:40` · *Trớ trêu & Cao trào*) | *Câu hỏi:* Làm sao biết người dân thực sự ủng hộ mình khi chỉ nhìn vào số ấp hoàn thành? Mở bằng sự đối lập thị giác giữa báo cáo `3.353 / 10.971` điểm với ước tính `<= 600` (`F-04`) và cơ chế chạy đua ngân sách tỉnh (`219` xuống `~45` ở Long An, `37/197` ở Kiên Giang — `I-10`). Đặt cạnh khảo sát `1.250` hộ tại Long An (`I-05`, báo cáo `3/1964`): ở nhóm mất an ninh, **`75%`** coi là *"một tai họa cho cả hai phía"* và **`25%` giữ im lặng** *(giữ đúng phạm vi khảo sát, không suy diễn sự im lặng là đồng thuận hay chống đối)*. Tiếp đó phân tách rõ `3` lực đẩy dẫn tới tan rã: *(1)* tác chiến & chiến dịch *"ba mũi giáp công"* của Mặt trận Dân tộc Giải phóng (`I-07`), *(2)* phản ứng tự thân của cư dân Đồng bằng tháo rào về đất cũ (`1963`, `I-04`), và *(3)* tách mốc chuyển sang **`5–9/1964`** tại Bến Tượng sau khi chính quyền Diệm–Nhu đã sụp đổ (`I-06`: khẩu hiệu *"đi sớm về tối, đi khỏi thưa về khỏi trình"*, kéo mái tôn về xóm cũ). *Sau bức tranh con số và hành động này mới dẫn phân biệt của **Hannah Arendt** (`I-13`)* giữa kiểm soát/phục tùng và quyền lực từ đồng thuận. | **Trớ trêu hành chính & Mở rộng tầm nhìn:** Nhận ra sự khác biệt giữa đếm được số hàng rào với đo được lòng người, đồng thời nhìn thấy bức tranh đủ chủ thể lịch sử chứ không đơn giản hóa thành "chính sách tự vỡ". | `F-04`, `I-10`, `I-05` *(giữ nguyên phạm vi)*, `I-07`, `I-04` (`1963`), `I-06` *(gắn mốc `1964`)*, `SF-06` · `I-13` *(Arendt — công cụ soi chiếu sau thực địa)* |
| **Chặng 6: Nếu người thiết kế cũng đã nhìn thấy vấn đề?** (`11:40 – 14:00` · *Đảo chiều & Suy ngẫm*) | *Câu hỏi:* Vấn đề nằm ở tay người thực thi, ở bản thiết kế, hay ở chính bài toán thời chiến? Quay về mốc **`16/11/1963`** (biên bản họp Sài Gòn tự kiểm vì sao chương trình sụp đổ — `F-07`) đặt cạnh văn bản ngày **`22/6/1962`** cho thấy chính Ngô Đình Nhu từng phản đối nhổ rễ dân (`F-03`, `SF-07`). Đặt song song đánh giá của *Pentagon Papers* (*"fatally flawed in its conception"* & *"case not proved"*, `I-09`) với nhận định sử học Việt Nam (`H-01`), giữ mở cả giả thuyết bộ máy làm sai lẫn giả thuyết mâu thuẫn nằm ngay trong thiết kế tư tưởng. Khép bằng câu hỏi mở về *"quyền được từ chối bài học tự do"* và im lặng trước cánh cổng. | **Thay đổi chính câu hỏi ban đầu:** Không kết án một chiều, không kết bằng chân lý đạo đức sẵn; để lại dư âm sâu về giới hạn của bất kỳ quyền lực nào nhân danh "tạo ra tự do cho người khác". | `F-03`, `F-07`, `I-09`, `H-01`, `SF-07` |

---

### Module 4 — Bản sắc Hình ảnh, Tư liệu & Visual Payoff (`CED-01 v1.0` + `T1/T4`)

- **Ngôn ngữ thị giác:**
  - Tuân thủ **[`CED-01 — Cinematic Editorial 2D`](../../../../../Project-Management/Initiation-phase/Discover/Frameworks/CED-01_Cinematic-Editorial-2D.md)** và [`Channel-vi/Visual-Style-and-Workflow.md`](../../../Channel-vi/Visual-Style-and-Workflow.md): kết hợp `40%` *Ligne Claire* (`#252C2B`), `30%` *Mid-Century Editorial*, `20%` *Cinematic Illustration*, `10%` *Archival Print Texture*; bảng màu chuẩn `#252C2B..#91B67B`; không sơn mài/vàng lá, không skeletal rigging (`CED-MOTION-001`, chỉ `L0–L4`).
  - **Motif xuyên suốt:** *(1)* **Hàng rào / Cánh cổng & Đường chia đôi** (từ Thumbnail, `0:00–0:30` đi từ ngoài vào trong cổng, sơ đồ bản đồ ô vuông vs. kênh rạch, đến khung hình tĩnh cánh cổng khép tập); *(2)* **Vật thể nhỏ kể chuyện lớn** (cây tre `3` năm, lá thuốc lá, tấm thẻ căn cước, xe bò chở mái tôn); *(3)* **Thẻ Polaroid `T1/T4`** ghim góc để tách rạch ròi tài liệu gốc khỏi tranh minh họa `T8` (`"Minh họa tái hiện"` `0.0s -> end`).
- **Điểm nhìn thấy được (`Visual Payoff & Asset Readiness`):**

| Khám phá / Chuyển biến | Hình cần thấy, Loại thể hiện (`T1/T2/T4/T8`) & Mã tài sản | Sẵn sàng / Quyền / Nhãn công khai | Tầng phụ trách, Năng lực & Dự phòng |
| :--- | :--- | :--- | :--- |
| **Mở đầu `0:00–0:30`: Hai lý do dựng rào & Điều thứ ba** | Tranh `CED-01` (`T8`) hàng rào làng + camera `L1/L2` xuyên từ ngoài vào trong cổng + Polaroid hồ sơ Nhu `FRUS II/323` (`VA-06`) & `SRC-464` tr. `21` (`VA-02b`) | `VA-02b` & `VA-06` `🟢 CLEARED`; tranh `VA-08` `T8` gắn `"Minh họa tái hiện"` | Tầng 6–8 vẽ master frame `>= 1920×1080`; dự phòng dùng ảnh `NARA` `VA-01`/`VA-03` kết hợp thẻ `T4`. |
| **Chặng 3: Cánh cổng bảo vệ ai? (`F-02`, `F-05`)** | Polaroid nguyên văn tr. `13` sách Sài Gòn (`VA-02a`: *"the people would believe that they were imprisoned"*) + Tranh `CED-01` (`T8`) chốt gác ban đêm cô độc vs. ảnh NARA `VA-03` | `VA-02a`, `VA-03` `🟢 CLEARED`; `VA-08` (`T8`) hợp lệ trên `Channel-vi/` | Tầng 6–8 dựng chuyển động `L1/L2` ánh đèn/bóng tối; dự phòng dùng clip đêm/hàng rào `VA-03` (`contain`). |
| **Chặng 4: Cây tre `3` năm & Hai cách nhìn ngôi làng (`I-02`, `F-06`, `I-12`)** | Tranh/Sơ đồ `T4-EXPLANATORY` (`VA-07`) đối chiếu *ngôi nhà trên bản đồ ô vuông* vs. *làng mở kinh rạch, cây tre `3` năm* + ảnh thật `VA-01` (`Xóm Huế`) & bản đồ `map-journey` (`VA-09`) | `VA-01`, `VA-07`, `VA-09` `🟢 CLEARED`; gắn rõ chú thích *"Minh họa khái niệm"* (`VA-07`); `0` dùng ảnh bìa sách `VA-10` | Tầng 6–8 render sơ đồ qua Remotion / `vidkit` (`1920×1080 @ 24 fps`); dữ liệu Củ Chi (`I-02`) hiện bằng thẻ chữ `T4` (không dùng ảnh quét `VA-11`). |
| **Chặng 5: Những con số đẹp vs. Khảo sát & Ba lực đẩy (`F-04`, `I-05..07`)** | Biểu đồ gốc *Pentagon Papers* (`VA-04`, `6.000 → 8.500`) + Sơ đồ `T4` phân tách `75%` / `25%` (`VA-07`) + Thẻ `USIA 1.250 hộ` (`VA-06`) + Tranh `CED-01` chia nhịp `1963` (Đồng bằng & Mặt trận) sang mốc `1964` (Bến Tượng kéo mái tôn về xóm cũ, `VA-08`) | `VA-04`, `VA-06`, `VA-07` `🟢 CLEARED`; `VA-08` (`T8`) gắn `"Minh họa tái hiện"` | Tầng 6–8 tách lớp `L1/L2` cho biểu đồ `VA-04` (`BP-01/03`) và sơ đồ `VA-07`, gắn nhãn năm `1963` vs. `1964` rõ ràng trên màn hình. |
| **Chặng 6: Đối chiếu `22/6/1962` vs. `16/11/1963` & Cánh cổng mở (`F-03`, `F-07`)** | Cặp thẻ văn kiện đối lập `FRUS II/227` (`VA-06`) vs. Biên bản `16/11/1963` (`VA-06`) + Cảnh kết tĩnh `CED-01` cánh cổng rộng mở sang ruộng đồng (`VA-08` `T8`) $\rightarrow$ `Selected Sources` | `100%` `🟢 CLEARED` | Tầng 6 giữ khoảng lặng sau câu hỏi kết trước khi bật `Selected Sources` đủ `~10 s` cho màn hình điện thoại. |

---

### Module 5 — Bản sắc Âm thanh & Trải nghiệm Nghe

- **Thiết kế nghe (`03_STYLE_GUIDE.md` §3):**
  - *Giọng đọc:* Giọng tiếng Việt chuẩn của `Channel-vi/` (`VOICE_PERSONA`: điềm tĩnh, tự nhiên như người kể chuyện có chiều sâu và óc quan sát, có độ sắc khi nhấn các nghịch lý hành chính nhưng **không lên gân giảng đạo, không mỉa mai rẻ tiền trên nỗi đau dân thường**; nhịp tham khảo `120–145 WPM`). Lời trích của Ngô Đình Nhu hoặc khẩu hiệu Bến Tượng luôn được dẫn nguồn rõ bằng giọng kể trung tính, không nhập vai kịch.
  - *Âm nhạc & Môi trường:* Nhạc nền tối giản sắc thái trầm tư – quan sát (dây trầm/piano tiết chế), thay đổi màu âm theo nhịp khám phá: nhẹ tò mò ở Chặng 1–2, trầm lắng ở Chặng 3–4, nhịp dày hơn ở cao trào số liệu & biến động Chặng 5, rồi thu gọn tối đa ở Chặng 6; giữ nhạc nền dưới giọng đọc `12–26 dB` (`D-135`/`D-138`), tổng đầu ra đạt `-14.0 LUFS ±1.0` (`TP ≤ -1.0 dBFS`).
  - *Âm thanh thiết kế:* Tiếng lật hồ sơ, tiếng máy đánh chữ/điện tín nhẹ khi hiện thẻ `FRUS`, tiếng gió đồng/côn trùng đêm ở cảnh Long An — **minh bạch là âm thanh thiết kế hỗ trợ kể chuyện, không giả làm băng ghi âm lịch sử**.
- **Silence Map (Bản đồ Khoảng lặng có chủ đích):**
  1. `~0:28–0:30` *(cuối Chặng 1, `~1.5 s`, giữ Room Tone `-36 dB`)*: Ngắt nhẹ ngay sau câu về *"điều thứ ba: dạy con người cách trở nên tự do"* để người xem tự mỉm cười/tò mò trước khi bước vào Dinh Gia Long.
  2. `~5:25–5:30` *(cuối Chặng 3, `~1.5 s`)*: Lắng lại sau khi nhận ra ranh giới giữa pháo đài và nhà tù phụ thuộc vào chuyện cánh cổng có thực sự bảo vệ được ban đêm hay không.
  3. `~13:50–14:00` *(cuối Chặng 6, `~2.0–2.5 s`, chỉ còn cánh cổng & Room Tone `-36 dB`)*: Dừng hoàn toàn sau câu hỏi kết (*"Liệu bạn có được tự do từ chối bài học ấy không?"*) — **không giải thích thêm**, nhường chỗ cho người xem tự suy ngẫm trước khi hiện `Selected Sources`.

---

### Module 6 — Góc nhìn Biên tập, Tiếp cận & Storytelling Fuel

- **Kỷ luật Biên tập & Nguyên liệu (`SF-01..SF-07`):**
  - *Thứ tự Vật thể/Thực địa $\rightarrow$ Triết học:* Trong lời dẫn ở Chặng 3, 4, 5, các sự kiện và chi tiết đời thực luôn đi trước; **Hobbes (`I-11`), Scott (`I-12`), Arendt (`I-13`)** được giới thiệu sau như những học giả/triết gia giúp gọi tên cơ chế vừa quan sát, **tuyệt đối không gán họ làm bằng chứng lịch sử hay tác nhân trực tiếp ở Sài Gòn**.
  - *Kỷ luật phạm vi bằng chứng (`REVISE` ở `HG-1` lần 1):*
    - **`I-05` (`75%` / `25%`):** Diễn đạt chuẩn xác trên mẫu `1.250` hộ Long An tại nhóm mất an ninh (`75%` xem là *"một tai họa cho cả hai phía"*, `25%` **giữ im lặng**); không suy đoán `25%` im lặng là sợ hãi, chống đối hay ủng hộ, và không suy rộng thành số liệu toàn miền Nam.
    - **Giữ đủ `3` chủ thể tan rã:** Tách rạch ròi *(1)* hành động tự thân của cư dân (`I-04`, `I-06`), *(2)* hoạt động tổ chức – tuyên truyền – vũ trang *"ba mũi giáp công"* của Mặt trận Dân tộc Giải phóng (`I-07`), và *(3)* giao tranh/chiến sự, kèm mốc thời gian rõ giữa **`1962–11/1963`** và **`1964`** (Bến Tượng).
    - **Giữ mở nguyên nhân thất bại:** Không mặc định "Nhu đúng còn cấp dưới làm hỏng"; đặt ngang hàng khả năng lỗi thực thi (`F-04`, `I-10`), mâu thuẫn tự thân của ý tưởng ép buộc tự do (`F-02`, `I-09`), và tác động chiến tranh (`I-07`).
    - **Phản chứng bắt buộc:** Giữ đầy đủ đánh giá tích cực ban đầu ở một số vùng ổn định (`I-08`) và lời phản đối di dời dân ngày `22/6/1962` của chính Nhu (`F-03`).
- **Audience Contract (`Track VI Domestic-VN`):**
  - *Giải mã chức năng khái niệm:* Không giải thích thừa địa danh Việt Nam hay cấu trúc làng xã quen thuộc (`[ED-PRIN-06]`); mọi khái niệm lý thuyết (*Nhân vị*, *khế ước*, *legibility*, *chính danh*) được neo ngay vào chi tiết cụ thể (`cây tre 3 năm`, `giờ đóng cổng 18:00`, `thẻ căn cước`, `biên bản 219 ấp`).
  - *Bản đồ `map-journey` (`VA-09`):* Hiển thị đúng biên giới đất liền ([D-108](../../../../../Decisions/D-108_amn13-maps-borders-and-zoom-in.md)) và đầy đủ Hoàng Sa, Trường Sa ([D-147](../../../../../Decisions/D-147_amn13-paracel-spratly-allowed-on-maps.md)); tự hiểu khi tắt tiếng.

---

## 4. QG-3 & 🔴 HG-1

Dùng bảng ACCEPTANCE gốc trong `Docs/Documentary-System/common/workflows/P2_directing-and-creation/WORKFLOW_03_DOCUMENTARY_DIRECTING.md`.

| Mã | Kết quả và bằng chứng tại Blueprint (`v1.1`) |
| :--- | :--- |
| `[QG3-CRIT-1]` | **PASS** — Giữ đúng phạm vi `01`/`02` (`v1.1`), không viết kịch bản hoàn chỉnh, `0` tài sản `🔴`, tách `Evidence Layer` (`VA-01..07`, `VA-09`) vs. `Visual Layer` (`VA-08` `T8`), khóa phụ thuộc `>= 1920×1080` cho `VA-08`. |
| `[QG3-CRIT-2]` | **PASS** — Khớp bản sắc `AMN-13` `Channel-vi/` (`CED-01` + `VOICE_PERSONA`) và giữ [D-198](../../../../../Decisions/D-198_amn13-vi-philosophical-history-essay-strategic-hamlets.md) ở trạng thái `🔵 Proposed` chờ Owner ký; thống nhất cửa mở tình huống `0:00–0:30` gắn `51`-ký tự Packaging (`APPROVE`) và nâng cấp `5` thành phần `Entertainment Engine`. |
| `[QG3-CRIT-3]` | **PASS** — Cân bằng `[AXIS-MIL]` và `[AXIS-HUM]` qua `[HUM-SCHEMA]` (*Collective Human Anchor* cho `U-01` + góc nhìn Ngô Đình Nhu dựa 100% trên `F-01`, `F-03`, `F-08`), giữ mở nhiều cách lý giải và tách rạch ròi `3` chủ thể + mốc `1962–11/1963` vs. `1964`. |
| `[QG3-CRIT-4]` | **PASS** — Module 5 bám sát `03_STYLE_GUIDE.md` §3 (`-14 LUFS`, room tone `-36 dB`, tách âm thanh thiết kế khỏi lịch sử) cùng `3` điểm Silence Map đã khớp sang mốc `0:30` và khoảng lặng kết `13:50–14:00`. |
| `[QG3-CRIT-5]` | **PASS** — Module 3 & Module 6 hiệu chỉnh đúng `Track VI Domestic-VN`, đi từ vật thể/sự kiện sang khái niệm triết học thay vì biến triết gia thành người giảng bài. |
| `[QG3-CRIT-6]` | **PASS** — Giữ `Phương án 1A` (đã `APPROVE` ở vòng review lần 1), loại bỏ kiểu kể chứng minh luận đề có sẵn, giữ nguyên sự căng thẳng giữa thiết kế, thực thi và chiến tranh. |
| `[QG3-CRIT-7]` | **PASS** — Payoff nhận thức chuyển từ kết luận đóng sang câu hỏi mở cuối phim + khoảng lặng trước cánh cổng + `Selected Sources` (`~10 s`) + màn hình kết chuẩn §1.3. |
| `[QG3-CRIT-8]` | **PASS** — Owner đã phê chuẩn `03_DIRECTOR_BLUEPRINT.md v1.1` (`Phương án 1A`, `PACKAGING-LOCKED`) cùng [D-198](../../../../../Decisions/D-198_amn13-vi-philosophical-history-essay-strategic-hamlets.md) tại `🔴 HG-1` ngày `2026-12-02` (`"Duyệt, move next"`, `SRC-541`), mở đường sang Tầng 4 (`architect-story`). *(Lưu ý: nguồn & quy trình sẽ được kiểm toán độc lập ở Tầng 7 trước `HG-2`.)* |

### Khối Ký duyệt Cổng cứng `🔴 HG-1` (Owner Sign-off)

- **Vòng 1 (2026-12-02):** Owner đánh giá `8/10` — `APPROVE`: `Creative Direction 1A`, `Philosophical History Essay`, `CED-01 Hybrid`, `Packaging`; `REVISE`: `Discovery Architecture`, `Entertainment Engine`, `Editorial Interpretation` *(lưu ý: `D-198` vẫn `🔵 Proposed`; Owner chưa kiểm tra độc lập Sổ bằng chứng `02_SOURCE_DOSSIER.md`)*.
- **Vòng 2 — Ngày và lời duyệt:** `2026-12-02` — Owner: `"Duyệt, move next"` ([`SRC-541`](../../../../../README.md#7-source-register)).
- **Hướng được duyệt, phiên bản và điều kiện:** **PASS `HG-1`** — Duyệt **`03_DIRECTOR_BLUEPRINT.md v1.1`** (**Phương án `1A` — *Essay qua Va đập Chủ thể***), `CED-01 Hybrid`, cùng ngoại lệ `[PREC-02]` [D-198](../../../../../Decisions/D-198_amn13-vi-philosophical-history-essay-strategic-hamlets.md); nguồn trong `02_SOURCE_DOSSIER.md` giữ nguyên kỷ luật kiểm toán độc lập Tầng 7 trước `HG-2`.
- **Packaging và `REVALIDATION_SCOPE` (nếu đổi trọng yếu):** **`PACKAGING-LOCKED`** — Tiêu đề: **`Ấp chiến lược: Có thể ép buộc con người trở nên tự do?`** (`51` ký tự) & Thumbnail `16:9` chia đôi bằng hàng rào (`CED-01` + `T4`).
