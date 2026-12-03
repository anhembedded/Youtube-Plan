# 03 — Bản Thiết kế Đạo diễn (Director Blueprint)

<!-- SCHEMA: DIRECTORS_BLUEPRINT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** Tập 3 · *Who Controlled the Village?* (`who-controlled-the-village`)
- **Định dạng:** Bản dài `16:9` <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Đạo diễn Khóa theo Định dạng (`ACTIVE_DIRECTING_PROFILE`):** `Profile B: Long 16:9` (`0:00–0:30` xác nhận lời hứa Title/Thumbnail · bản đồ `Open Loop` mỗi `~2–3 phút` · khoảng lặng `1.0–2.5 s` có chọn lọc giữ Room Tone `-36 dB` · thời lượng tự nhiên theo nội dung `D-163`)
- **Track & Giọng điệu Khóa:** `Track EN (Channel/)` · `International-EN` · `VOICE_PERSONA: Restrained, Grounded & Dignified`
- **Ngách:** AMN-13 · Where They Stood: Vietnam War
- **Ngày lập:** 2026-11-26 <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-3` — 🟢 **HUMAN GATE 1 (`PASS`)**
- **Trạng thái:** 🟢 Owner đã duyệt (HG-1) <!-- ENUM: "🟡 Chờ Owner duyệt (HG-1)", "🟢 Owner đã duyệt (HG-1)" -->

---

## 1. Tuyên ngôn Đạo diễn, Tính khả thi Tư liệu & Điểm mới (Director Statement & Feasibility)

<!-- REQUIRED: VISION, CREATIVE_FEASIBILITY, NOVELTY -->
- **Tầm nhìn trải nghiệm người xem:** Khép lại bộ ba *The Strategic Hamlet Program* bằng một cuộc giải phẫu lạnh lùng và công bằng về khoảng cách giữa quyền kiểm soát trên giấy và quyền kiểm soát thực chất ngoài thực địa. Khán giả quốc tế bước vào từ cú sốc số liệu ở Long An (`219` ấp rơi xuống `~45`, số vụ tấn công giảm `77` xuống `27`), đi qua ranh giới giữa ban ngày có quân đội và ban đêm bị cô lập, tự kiểm chứng hai giả thuyết đối lập của chính hồ sơ Mỹ–Việt (`H-01`), đối diện sự im lặng và mệt mỏi của `1.250` gia đình Long An (`I-07`), rồi chứng kiến kết cục năm `1964` tại ấp kiểu mẫu Bến Tượng (`I-11`) và phán quyết thận trọng của *Pentagon Papers* (`I-14`). Mọi nhịp căng thẳng đều rút ra từ hồ sơ đối chiếu theo đúng `VOICE_PERSONA`, không lên gân hay phán xét hậu kiến.
- **Bám sát tư liệu thật & Yêu cầu kỹ thuật (`[RULE-03-CREATIVE-FEASIBILITY]`):**
  - *Tư liệu nền (`T1–T4` từ `02_SOURCE_DOSSIER.md`):* Toàn bộ 5 hồi đều neo trực tiếp vào `36` tư liệu hình/phim sạch `🟢 Open License` (`VA-35..38` mới tải + `VA-16`, `VA-17/18`, `VA-24`, `VA-25c/f/g/h/j/k`, `VA-28..31` kế thừa) cùng bản đồ động `CH-12` và thẻ dữ liệu `T4-EXPLANATORY` (`VA-04_MAP_CH12`), `0` mục `🔴` chờ duyệt quyền, `0` `T7`.
  - *Yêu cầu kỹ thuật mới (`[TECH-REQUEST]` nếu có):* `Không — Dùng năng lực dựng hiện có của vidkit` (bản đồ `map-journey` `CH-12`, thẻ hồ sơ `info-card` `editorial`, giữ nguyên tỷ lệ ``footage-clip` fit: "contain"`, làm nổi đường cong/chú thích trên ảnh tài liệu `VA-35`/`VA-16` theo gói hiệu ứng đã duyệt tại `D-145`).
- **Điểm khác biệt so với 2 video gần nhất của kênh (`[RULE-03-NOVELTY]`):**
  - So với [Tập 1 — *The Strategic Hamlet Program (1962–1963)*](../../strategic-hamlet-program-1962-1963/long/03_DIRECTOR_BLUEPRINT.md) (lấy đường ranh bờ ruộng Củ Chi và phép đếm hai con số trong bản ghi nhớ Taylor làm trục giải thích cơ chế hoạch định) và [Tập 2 — *The Fence Around the Village*](../../the-fence-around-the-village/long/03_DIRECTOR_BLUEPRINT.md) (lấy đồng hồ sinh học từ sáng đến đêm bên trong hàng rào và vòng đời cây tre `3` năm làm xương sống trải nghiệm cư dân), Tập 3 tạo bản sắc khác biệt ở **cấu trúc đối chiếu "Đường cong lạc quan ở Washington vs. Thực địa ban đêm tại làng"**: dùng biểu đồ tháng `5/1963` của JCS trong *Pentagon Papers* (`VA-35`: vọt từ `~6.000` tháng `4` lên dự phóng `8.500` ấp tháng `7/1963` kèm nhận định `<0,2%` bị tràn ngập) làm đinh thị giác trung tâm, kết hợp **bài kiểm chứng song song ba giả thuyết nội bộ (`H-01`: mất kiểm soát ban đêm vs. thổi phồng ngân sách vs. rà soát khắt khe hơn)** và **trục chuyển dịch quyền lực `1963 → 1964`** tại chính ấp kiểu mẫu Bến Tượng (`I-11`) để khóa trọn vòng cung bộ ba.
- **Ranh giới bất biến (`[RULE-03-SEPARATION]`):** Không viết câu thoại lời dẫn hay bảng chia shot chi tiết ở tầng này.

---

## 2. Đan cài Hai Trục Nội dung & Điểm tựa Con người (`RULE-03-DUAL-AXIS` & `RULE-03-HUMAN-SCHEMA`)

<!-- REQUIRED: MACRO_AXIS, MICRO_AXIS, HUMAN_ANCHOR -->
| Trục nội dung (`00_PROJECT_CONSTITUTION.md`) | Nghĩa vụ biên tập bắt buộc | Triển khai cụ thể trong tác phẩm (dẫn mã `F/I/H/U`) |
| :--- | :--- | :--- |
| **Trục Vĩ mô (`[AXIS-MIL]` — Military History & Operations)** | Thể hiện áp lực sinh tử, cân não chỉ huy và thực tế chiến trường, tránh đọc số liệu khô khan | Lệnh cấm hành quân ứng cứu sau khi trời tối biến lực lượng tại chỗ thành thế cô lập tới rạng sáng (`F-04`, `I-01`); cơ chế đánh phá 3 nấc của Mặt trận Dân tộc Giải phóng từ *phá lỏng* ban đêm đến *phá dứt điểm* (`I-08`); xáo trộn chỉ huy với `35/41` tỉnh trưởng bị thay và `6` tỉnh trưởng Long An trong vài tuần (`F-05`); chiến dịch `92` ngày đêm ở Bến Tượng (`I-11`) và không kích–pháo kích tăng gấp nhiều lần thời *Ấp Tân Sinh* `1964` (`F-06`, `I-13`). |
| **Trục Vi mô (`[AXIS-HUM]` — People & Human Experiences)** | Làm rõ bối cảnh lịch sử – quân sự chi phối số phận và lựa chọn của người trong cuộc | `10–12` dân vệ nông dân cầm súng săn đối diện lựa chọn bỏ gác hay giao nộp vũ khí khi không có cứu viện ban đêm (`I-01`, `F-03`); `1.250` hộ dân Long An với `75%` quay lưng với cả hai phía và `25%` im lặng (`I-07`); người dân Vĩnh Long–Cần Thơ–Cà Mau tham gia biểu tình/nổi dậy hoặc gánh bom pháo tái lập ấp (`I-10`, `I-13`); và hơn `85` hộ dân Bến Tượng tự dỡ mái tôn, gỗ quay về làng cũ sau `92` ngày đêm (`I-11`). |

### Hồ sơ Con người (`[HUM-SCHEMA]` — Hợp nhất chuẩn 5 chiều Tầng 0A & Tầng 3)
<!-- SCHEMA: CHARACTER_OR_COLLECTIVE_ANCHOR -->
- **Chế độ áp dụng:** **`Điểm tựa tập thể xác thực (Collective Human Anchor cho U-01)`** — không bịa tên cá nhân hay nội tâm (`[RED-03]`), neo chặt trên 3 nhóm cư dân/lực lượng địa phương có định danh địa điểm và con số kiểm chứng: (a) nhóm `10–12` dân vệ ấp tại Long An cuối `1963`, (b) `1.250` gia đình nông dân Long An trong khảo sát USIA đầu `1964`, và (c) cộng đồng dân cư ấp kiểu mẫu Bến Tượng (`5–9/1964`).
1. **Circumstance & Role (Bối cảnh):** Các đội dân vệ `10–12` người được trang bị súng săn phải giữ một vành đai rộng lớn suốt đêm trong khi quân chủ lực bị cấm di chuyển cứu viện sau khi trời tối (`F-04`, `I-01`); cùng lúc, cư dân tại các tỉnh trọng điểm như Long An và Bến Cát sống giữa hai làn áp lực kiểm soát hành chính ban ngày và hoạt động vũ trang ban đêm (`I-06`, `I-08`, `U-01`).
2. **Lived Event & Choice (Trải nghiệm & Lựa chọn):** Khi tin không có tiếp viện trước bình minh lan khắp tỉnh Long An, các toán dân vệ tại hơn `160` ấp đứng trước lựa chọn giữ chốt đơn độc hoặc nộp súng/rời bỏ vị trí (`F-03`, `I-01`); ở Bình Dương thậm chí lực lượng dân vệ bị giải giáp vì nghi ngờ trung thành (`I-06`); còn cư dân các làng bất ổn ở Long An chọn giữ khoảng cách với cả hai bên (`I-07`).
3. **Agency & Action (Hành động chủ động):** Người trong cuộc không thụ động: một số cộng đồng phối hợp từ bên trong để phá bỏ hàng rào và thiết lập lại làng chiến đấu của phía kháng chiến (`I-08`, `I-10`); tại Bến Tượng giữa năm `1964`, người dân phối hợp phong trào đấu tranh kéo lên quận lỵ đòi bồi hoàn, từ chối ngủ đêm trong ấp và đưa xe bò kéo mái nhà về xóm cũ (`I-11`); tại Long An, đa số hộ dân được hỏi bày tỏ thái độ hoài nghi cả hai phía hoặc từ chối lên tiếng (`I-07`).
4. **Cost & Consequence (Cái giá & Hệ quả):** Nhiều trưởng ấp bị ám sát, nhà cửa của các hộ từng di dời bị phá hủy khi vành đai vỡ (`I-01`), các gia đình ở chiến trường đồng bằng và miền Đông phải chịu mật độ pháo kích và ném bom tăng vọt năm `1964` (`I-13`), trong khi hàng chục tỉnh rơi vào tình trạng chân không quyền lực và mất an ninh kéo dài (`F-05`, `I-06`).
5. **Direct Voice & Memory (Tiếng nói gốc & Ký ức):** Được bảo tồn qua ba chứng cứ nguyên bản: mô tả trong Điện `1122` về phản ứng dây chuyền khi dân vệ biết cứu viện không tới trước rạng sáng (`SF-02`), tỷ lệ `75%` *"a plague on both their houses"* và `25%` im lặng của `1.250` gia đình Long An (`SF-04`), và lời tự thú của chính cấp tỉnh Kiên Giang tháng `11/1963` (`SF-03`) cùng biên bản `16/11/1963` (`I-05`) và số liệu rời ấp ở Bến Tượng (`SF-06`).

---

## 3. Sáu Module Thiết kế Trải nghiệm Đạo diễn

### Module 1: Ý niệm Cốt lõi & Câu hỏi Kịch tính (`>= 2` phương án — `RULE-03-ALTERNATIVES`)
<!-- REQUIRED: CENTRAL_IDEA, DRAMATIC_QUESTION, COGNITIVE_EPIPHANY, MODULE1_ALTERNATIVES -->
| Phương án | Ý niệm trung tâm & Câu hỏi kịch tính | Điểm bùng nổ nhận thức (`Cognitive Epiphany + F/I`) | Đánh đổi (`Trade-off`) | Khuyến nghị |
| :--- | :--- | :--- | :--- | :---: |
| **Phương án 1A** *(Kiểm toán Quyền lực Ngày vs. Đêm & Ảo ảnh Số liệu)* | Đặt câu hỏi: **Khi hàng rào và báo cáo cho thấy chính quyền kiểm soát làng ban ngày, vì sao quyền kiểm soát lại biến mất khi trời tối — và con số ấp hoàn thành thực sự đo điều gì?** | Hai mảnh ghép nổ muộn ở Hồi IV (mốc `85–92%` thời lượng phim): (1) Sắc lệnh đổi tên *Ấp Tân Sinh* (`F-06`) và hỏa lực tăng vọt vẫn không giữ được ngay cả ấp kiểu mẫu Bến Tượng sau `92` ngày đêm (`I-11`, `I-13`); (2) Kết luận *"case not proved"* của *Pentagon Papers* (`I-14`) xác nhận vũ khí và hàng rào không thể thay thế tính chính danh trong lòng `75%` hộ dân Long An (`I-07`). | Giữ cân bằng chặt cả cơ chế quân sự ban đêm (`F-04`), bệnh thành tích hành chính (`I-03`, `I-04`) và lòng dân (`I-07`) mà không bị sa vào kể chuyện đảo chính đơn thuần. | 🟢 **Khuyến nghị** |
| **Phương án 1B** *(Đảo chính `1/11/1963` là điểm gãy duy nhất)* | Đặt câu hỏi: **Phải chăng chương trình Ấp Chiến lược chỉ sụp đổ vì vụ lật đổ Ngô Đình Diệm và Ngô Đình Nhu tạo ra khoảng trống lãnh đạo?** | Chứng minh hệ thống đã rỗng từ bên trong trước tháng `11/1963` qua tỷ lệ khảo sát tháng `11/1963` ở Kiên Giang (`I-04`) và tình trạng báo cáo ảo hưởng ngân sách (`I-02`, `I-03`). | Gây bất ngờ về chính trị Sài Gòn, nhưng thu hẹp câu chuyện thành bài toán thay đổi chế độ ở đô thị, làm yếu vai trò của cư dân nông thôn và cuộc giằng co `1964`. | ⚪ Dự phòng |

### Module 2: Chuyển hóa Khán giả, Cầu nối Đóng gói & Đường cong Nhịp điệu (`Profile B: Long 16:9`)
<!-- REQUIRED: PACKAGING_BRIDGE, AUDIENCE_TRANSFORMATION, ARC_MAPPING, CTA_PLAN -->
- **Cầu nối Đóng gói → Mở đầu (`Packaging-to-Opening Bridge`, `[RULE-03-OPENING-HOOK]`):**
  - *Title / Thumbnail từ Tầng 1 (`VD-03`):* **Phương án B — Khuyến nghị chính (`Saigon Controlled the Day. Not the Night.` · `41` ký tự)** chia đôi khung hình cổng kiểm soát ban ngày tại Long An (`VA-25k`) đối lập hàng rào/chòi canh phủ bóng tối (`VA-24j`/`VA-17e`) kèm nhãn địa bàn **`LONG AN · LATE 1963 · DAY: 219 / NIGHT: ~45`** để không ngầm suy rộng ra toàn miền Nam; **Phương án A (`From 219 Hamlets to 45 in Two Months: Why?` · `42` ký tự)** dùng làm bản thử nghiệm đối chứng A/B.
  - *Xác nhận `0:00–0:30` (Click-Promise Validation, `SEQ-01 ≤ 80` từ):* Trong `~32` giây đầu, xác nhận thẳng lời hứa **Ngày vs. Đêm** kèm đủ ngữ cảnh cho người xem mới (`cuối 1963`, `chính quyền miền Nam Việt Nam do Mỹ hậu thuẫn`, `Long An ngay phía Nam Sài Gòn`, `du kích cộng sản Viet Cong`): ban ngày, cờ và trạm gác cho thấy `219` ấp hoàn thành tháng `9/1963`, nhưng hai tháng sau ước tính chỉ còn `~45` ấp đạt chuẩn (`F-03`); còn con số `77 → 27` ấp bị tấn công (`6 → 11/1963`, `SF-01`) chuyển xuống `Mini-Payoff 1` ở Hồi II để không quá tải số liệu ở đoạn mở bài.
  - *Cầu nối Series độc lập (`Ep = 3 >= 2`):* Chèn gọn ngay trong `B02` (`0:17–0:32`): được Hoa Kỳ hậu thuẫn, chính quyền Sài Gòn xây các làng rào phòng thủ để bảo vệ nông dân, gây dựng sự ủng hộ và tách dân khỏi du kích cộng sản (*Viet Cong*) — giúp khán giả quốc tế mới hiểu trọn vẹn mà không cần xem Tập 1–2 trước.
- **Sự chuyển hóa của người xem (Before → After):**
  - *Trước khi xem (`Default Viewer Belief`):* Nghĩ rằng một pháo đài có hào và dây thép gai hoặc sẽ bị đánh sập bằng trận chiến lớn, hoặc con số `219` ấp hoàn thành và số vụ đánh giảm `77 → 27` là bằng chứng an ninh ổn định.
  - *Sau khi xem (`Takeaway Insight`):* Nhận ra hàng rào và chữ ký hành chính chỉ tạo được sự tuân thủ ban ngày; khi quân chủ lực bị cấm di chuyển ban đêm, ngân sách thưởng theo số lượng ấp trên giấy, và `75%` dân làng mất an ninh quay lưng với cả hai phía, quyền kiểm soát thực sự rỗng từ bên trong trước khi vỏ bọc sụp đổ năm `1964`.
- **Đường cong Nhịp điệu 5 Act (`Profile B: Long 16:9` · mục tiêu `8–10 phút`):**
  1. `Act I (0:00 – ~0:45)`: Xác nhận lời hứa **Ngày vs. Đêm** qua nghịch lý Long An (`219 → ~45` & `77 → 27`), cầu nối series gọn (`≤ 45 s`), mở câu hỏi kiểm soát thật vs. kiểm soát trên giấy.
  2. `Act II (~0:45 – ~3:00)`: Giải phẫu **Tầng 1 — Kiểm soát Địa bàn (`Territorial Control`)**: lệnh cấm hành quân ban đêm (`F-04`), tình thế sinh tử của `10–12` dân vệ cô độc tới sáng (`I-01`, `SF-02`), cơ chế phá ấp từ bên trong lúc trời tối (*phá lỏng / phá banh / phá dứt điểm*, `I-08`) → `Mini-Payoff 1` (vì sao `77 → 27` là dấu hiệu tan rã) + mở `Open Loop 1` ở phút `~2:50`: *nếu quyền kiểm soát ngoài thực địa mỏng manh như vậy, vì sao hồ sơ tới giữa năm `1963` vẫn vẽ một đường cong tiến thẳng lên `8.500` ấp?*
  3. `Act III (~3:00 – ~5:45)`: Giải phẫu **Tầng 2 — Diễn biến Nhân quả: Cơ chế Giấy tờ → Đứt gãy Bộ máy** *(chống sa vào bài giảng liệt kê số liệu — `VD-03`)*: nối biểu đồ tăng vọt bỏ trắng phần sau của *Pentagon Papers* (`VA-35`, `F-02`) thành chuỗi **hệ quả leo thang**: (a) ngân sách phân bổ theo số ấp báo cáo hoàn thành đã thưởng cho vỏ bọc thay vì an ninh thực (`I-02`, `I-03`, `I-04`, `H-01`); (b) đúng lúc hệ thống vốn đã rỗng ở cấp làng ấy bị phơi bày, cuộc đảo chính tháng `11/1963` thay hàng loạt tỉnh trưởng cấp trên (`F-05`), biến một vành đai mong manh thành một bộ máy mất người vận hành → `Mini-Payoff 2` + mở `Open Loop 2` ở phút `~5:40`: *khi hàng rào ban đêm đã thủng và bộ máy cấp tỉnh phía trên vừa gãy, người dân bên trong hàng rào thực sự chọn ai?*
  4. `Act IV (~5:45 – ~8:45)`: Giải phẫu **Tầng 3 — Lòng dân & Phép thử Bản "Sửa lỗi" `1964` (đỉnh cao trào muộn ở mốc `85–92%` thời lượng phim)**:
     - *Nhịp 4A (Lòng dân ở Long An):* Khảo sát USIA trên `1.250` gia đình (`75%` *"a plague on both their houses"* / `25%` im lặng, `I-07`, `SF-04`) cho thấy sự im lặng ban ngày không phải là ủng hộ.
     - *Cầu nối Long An (`1963`) → Bến Tượng (`1964`) bằng 1 câu hỏi xuyên suốt (`VD-03`):* Sài Gòn thừa nhận thất bại, đổi tên chương trình thành *Ấp Tân Sinh* (`F-06`) và tăng vọt hỏa lực không kích–pháo kích (`I-13`). Vậy khi bản "sửa lỗi" năm `1964` ấy gặp một ấp kiểu mẫu thực sự, quyền kiểm soát có quay lại không?
     - *Nhịp 4B (Phép thử thực địa):* Cao trào **`92` ngày đêm tại Bến Tượng (`5–9/1964`)** (`I-11`, `SF-06`) — hơn `85` hộ tự dỡ mái tôn, gỗ quay về xóm cũ — nối trực tiếp vào bức tranh mất kiểm soát rộng khắp năm `1964` trên bản đồ `CH-12` (`I-06`, `I-10`, `I-12`).
  5. `Act V (~8:45 – ~9:30, ≤ 45 s)`: Khép gọn bằng **một kết luận phổ quát sắc gọn** (không tóm tắt lại hàng loạt số liệu đã nói): *làm sao biết một chính quyền thực sự kiểm soát một địa bàn?* + phán quyết *"case not proved"* của *Pentagon Papers* (`I-14`, `H-02`), nối sang thẻ `Selected Sources` (`CH-9`, `~10 s`) và End Screen.
- **Kế hoạch CTA & Màn hình kết (theo `03_STYLE_GUIDE.md` §1.3 & Series §0.6):**
  - Không đọc lời kêu gọi *"like and subscribe"* bằng giọng đọc. Khép lại vòng cung bộ ba bằng **nhịp nối tự nhiên về Series** cho người xem mới (*đây là kết cục của hệ thống; hai tập trước lần lượt giải mã cách hàng rào được thiết kế và đời sống của các gia đình bên trong*), giữ thẻ `Selected Sources` (`FRUS IV/352 & 1964`, `Pentagon Papers IV.B.2`, `TTLTQG II via Vietnamese Scholarship`, `Huỳnh Thị Liêm 2006`) trong `~10 s` rồi sang màn hình kết **WHERE THEY STOOD** đặt nút Subscribe và ô trỏ vào **Playlist *The Strategic Hamlet Program*** (hoặc Tập 1 nếu Playlist chưa công khai; không đặt chữ giữ chỗ *"coming soon"*).

### Module 3: Kiến trúc Phơi bày Thông tin & Bảng Mốc Giữ chân (`Open Loops & Retention Checkpoints`)
<!-- REQUIRED: PLANTING_INFO, DELAYED_REVEAL, RETENTION_CHECKPOINT_TABLE, MODULE3_ALTERNATIVES -->
| Phương án Phơi bày | Trình tự `Plants → Delayed Reveal → Twist` | Đánh đổi giữ chân | Khuyến nghị |
| :--- | :--- | :--- | :---: |
| **Phương án 3A** *(Gieo `219 → 45` & `77 → 27` → Lật dần 3 lớp nguyên nhân → Đỉnh `1964` tại Bến Tượng)* | Gieo `219 → 45` và `77 → 27` (`F-03`) ở `0:00–0:30` → Giải đáp nghịch lý `77 → 27` ở Hồi II bằng lệnh cấm hành quân đêm (`F-04`) → Gieo biểu đồ `6.000/8.500` (`VA-35`) ở Hồi III để lật cơ chế thổi phồng ngân sách (`H-01`) & tê liệt đảo chính (`F-05`) → Đẩy cao trào muộn vào khảo sát `1.250` hộ dân (`I-07`) và `92` ngày đêm Bến Tượng (`I-11`) trước khi khép ở `I-14`. | Duy trì liên tục 3 vòng lặp câu hỏi mới mỗi `~2–3` phút; khán giả vừa hiểu cơ chế quân sự vừa bị kéo tới câu hỏi chính danh và kết cục thực địa. | 🟢 **Khuyến nghị** |
| **Phương án 3B** *(Mở bằng phán quyết `Pentagon Papers` và số liệu `40%` lãnh thổ tháng `3/1964` rồi truy ngược về Long An `1963`)* | Đưa ngay nhận định thất bại toàn cục `1964` (`I-06`, `I-09`) ở `0:00–0:30`, sau đó quay ngược về Long An và Vĩnh Long để chứng minh vì sao lại thua. | Rõ kết luận ngay từ giây đầu, nhưng làm xì hơi toàn bộ yếu tố trinh thám của cặp số liệu `219 → 45` và `77 → 27`, dễ khiến phần thân có cảm giác minh họa một kết án đã chốt sẵn. | ⚪ Dự phòng |

#### Bảng Mốc Giữ chân Bắt buộc (`Profile B: Long 16:9`)
| Mốc thời gian | Cơ chế Giữ chân (`Click-Promise` / `Mini-Payoff + Open Loop`) | Dữ kiện & Tư liệu neo (`F/I/H/U`, `VA-nn`, `SF-nn`) | Câu hỏi mở giữ người xem đi tiếp (không phải câu thoại) |
| :--- | :--- | :---: | :--- |
| `0:00–0:30` (`SEQ-01`) | Click-Promise Validation (**Ngày vs. Đêm**: `219 → ~45`, `77 → 27`) + Standalone Series Bridge (`≤ 45 s`) | `F-01`, `F-03`, `SF-01`, `VA-24b`, `VA-25k` | Vì sao một chính quyền giữ được cổng kiểm soát ban ngày lại mất `4/5` số ấp chỉ trong `60` ngày ngay cả khi số vụ đánh phá giảm mạnh? |
| `~2–3 min` (`Act II→III`) | Đóng giả thuyết bề mặt (`77 → 27` do ít mục tiêu còn đứng vững + cấm hành quân đêm) + mở `Open Loop 1` | `F-04`, `I-01`, `I-08`, `SF-02`, `VA-35`, `VA-17e` | Nếu ngoài thực địa mỏng manh như vậy, vì sao đường cong hồ sơ chính thức vẫn phóng thẳng lên `8.500` ấp? |
| `~5–6 min` (`Act III→IV`) | Đối chiếu cơ chế thưởng theo giấy tờ (`H-01`) + đứt gãy bộ máy tỉnh trưởng sau đảo chính (`F-05`) + mở `Open Loop 2` | `F-02`, `F-05`, `I-02..05`, `H-01`, `SF-03`, `VA-37` | Khi hàng rào ban đêm thủng và bộ máy cấp tỉnh phía trên mất người vận hành, người dân bên trong thực sự đứng về phía nào? |
| `~8–9 min` (`mốc 85–92% thời lượng`) | Khảo sát `1.250` hộ dân Long An (`75%/25%`) → cầu nối *"bản sửa lỗi `1964`"* (*Ấp Tân Sinh* + hỏa lực) → phép thử `92` ngày đêm Bến Tượng + Cognitive Epiphany (`I-14`) | `F-06`, `I-06`, `I-07`, `I-10..14`, `SF-04`, `SF-06`, `VA-36` | Đổi tên chương trình và nhân nhiều lần hỏa lực có giữ nổi một ấp kiểu mẫu, hay kết cục năm `1964` đã trả lời giới hạn của cả chiến lược? |

#### Ngân sách Con số Đọc ra tiếng (`Spoken Number Diet` — `VD-03`, chống quá tải số liệu ở Tầng 4–5)
- **5 mốc số neo đọc qua lời thoại (`≤ 5` cụm số chính cho khán giả ghi nhớ):** (1) `219 → ~45` ấp trong `60` ngày (`F-03`), (2) `77 → 27` vụ tấn công (`F-03`), (3) `10–12` dân vệ giữ chốt qua đêm (`I-01`), (4) `75% / 25%` trong `1.250` gia đình Long An (`I-07`), và (5) `92` ngày đêm ở Bến Tượng (`I-11`).
- **Số liệu phụ đẩy sang đồ họa `info-card` / bản đồ `CH-12` hoặc `Episode-Research-Notes.md` (không đọc dồn thành danh sách trong lời thoại):** `35/41` tỉnh trưởng (diễn đạt bằng hệ quả bộ máy mất người vận hành + hiển thị thẻ đồ họa `info-card`, chỉ chọn tối đa một điểm nhấn cụ thể như *"sáu tỉnh trưởng ở Long An chỉ trong vài tuần"* `F-05`), `37/197` Kiên Giang (`I-04`), `413 → 275` (`I-09`), `405 → 14` (`I-10`), `104` lượt đánh (`I-11`), `~40%` / `90%` diện tích mất kiểm soát (thể hiện bằng lớp tô bản đồ `CH-12` thay vì đọc chuỗi phần trăm liên tiếp).

### Module 4: Ngữ pháp Thị giác & Bảng màu (`>= 2` phương án — `RULE-03-ALTERNATIVES`)
<!-- REQUIRED: PALETTE, CAMERA_GRAMMAR, VISUAL_MOTIFS, ASSET_CLASSES, MODULE4_ALTERNATIVES -->
| Phương án Thị giác | Ngữ pháp khung hình, Bản đồ `CH-12` & Motif chủ đạo | Ánh xạ lớp tư liệu (`T1–T6`) & `FX` | Đánh đổi sản xuất | Khuyến nghị |
| :--- | :--- | :--- | :--- | :---: |
| **Phương án 4A** *(Đối lập Đường cong Biểu đồ & Thực địa Chuyển động)* | Dùng hệ màu *Battlefield Bronze*, lấy tương phản giữa đường cong báo cáo `6.000 → 8.500` (`VA-35` trên nền tối `#0F1216`) với thước phim tuần tra ban ngày/chòi canh lúc chạng vạng (`VA-17/18`, `VA-24` `fit: "contain"`). Dùng bản đồ 3 cấp `CH-12` (`map-journey`, tối đa `3` vùng: Nam Sài Gòn/Long An, Bắc Sài Gòn/Bến Cát, Đồng bằng sông Cửu Long) tự hiểu khi tắt tiếng có mũi tên/vùng sáng chuyển động theo nhịp. Không dùng hộp chữ `info-card` lặp lại lời thoại; chỉ dùng đồ họa thanh tỷ lệ (`219 vs 45`, `77 vs 27`, `75% vs 25%`) đặt trên nền tư liệu hạ sáng. | `T1-ARCHIVE` (`VA-35`, `VA-37`, `VA-16`, `VA-25f..k`, `VA-31`), `T2-ILLUSTRATIVE` (`VA-36`, `VA-38` khung nhỏ `LOW-RES`, `VA-17/18`, `VA-24`, `VA-28..30`), `T4-EXPLANATORY` (`map-journey` `CH-12`, `info-card` `editorial`, `source-tag` góc trên trái). | Đòi hỏi căn khớp chuyển động zoom trên `VA-35` và kiểm kỹ khoảng `In/Out` sạch của `VA-24`, nhưng tạo diện mạo điều tra sắc bén, khác hẳn Tập 1 và Tập 2. | 🟢 **Khuyến nghị** |
| **Phương án 4B** *(Trục Văn kiện & Thẻ Hồ sơ Tối giản)* | Đặt các trang điện tín `FRUS` và bảng thống kê `TTLTQG II` (`info-card`) làm nền chính xuyên suốt, chỉ xen một số ít ảnh tĩnh minh họa (`VA-25k`, `VA-36`). | Chủ yếu `T4-EXPLANATORY` (`info-card`) + `T1-ARCHIVE` (`VA-35`, `VA-16`, `VA-25f/g`). | Ít phải dựng lớp cắt ghép clip phim `4:3`, nhưng dễ rơi vào cảm giác đọc hồ sơ tĩnh quá `7.5 s` (`lint.still_seconds`) và giảm sức nặng hiện trường. | ⚪ Dự phòng |

- **Bảng màu & Tỷ lệ cỡ cảnh:** Hệ màu *Battlefield Bronze* (`#0F1216` nền than, `#D6A84E` vàng đồng nhấn, `#F2EFE6` chữ ngà, `#c0392b` đỏ thẫm nhấn điểm sụp đổ), tỷ lệ cỡ hình dự kiến **`35%` Cận cảnh / Chi tiết đồ thị & tài liệu (`Macro/CU`) · `40%` Trung cảnh (`MS`: dân vệ, cổng gác, trực thăng, biểu tình `VA-37`) · `25%` Toàn cảnh & Bản đồ `CH-12` (`WS`)**. Toàn bộ clip `4:3` (`VA-17/18/24`) bắt buộc `"fit": "contain"`, nhãn xuất xứ `source-tag` góc trên trái ghi rõ địa danh thực của tư liệu (`Tuy Hòa, 9/1962` hoặc `NARA 652988 · location unverified`), `VA-25k` & `VA-38` (`LOW-RES`) đặt trong khung thẻ vừa phải.

### Module 5: Ngữ pháp Âm thanh & Bản đồ Khoảng lặng (`Profile B: Long 16:9`)
<!-- REQUIRED: BGM_CHARACTER, FOLEY_AMBIENCE, SILENCE_MAPPING -->
- **Nhạc nền chủ đạo (BGM Character):** Nền dây trầm và âm hưởng điều tra tiết chế (`12–26 dB` dưới giọng đọc); đổi sắc thái BGM tại mỗi ranh giới Open Loop (`~2:50` từ căng thẳng chiến trường đêm sang nhịp bóc tách cơ chế hồ sơ; `~5:50` sang âm hưởng trầm lắng khi vào khảo sát `1.250` hộ dân và cuộc giằng co `1964`); tách riêng cue nhạc kết (`BGM-11`) cho Hồi V (`~8:45` trở đi).
- **Tiếng động & Không gian nền (SFX & Ambience):** Phim `NARA` là phim câm; dùng không gian nền thiết kế có kiểm soát (`AMB-FIELD` đồng ruộng đêm mỏng, tiếng bước tuần tra tiết chế, tiếng máy đánh chữ/điện tín nhẹ khi mở điện văn `FRUS` — tuyệt đối không để khán giả nhầm là băng ghi âm lịch sử gốc). Duy trì `SFX-25` room tone `~ -36 dB` trong mọi khoảng lặng (`0.00 s` Dead Air).
- **Bản đồ Khoảng lặng (`Silence Mapping` — `1.0–2.5 s` giữ Room Tone `-36 dB` sau các bước ngoặt lớn):**
  - *Khoảng lặng 1 (`~0:40`, sau nghịch lý `77 → 27` ở Hồi I):* `1.5 s` giữ `SFX-25` `-36 dB` trên khung chòi canh/kẽm gai (`VA-24b`) để người xem tiêu hóa câu hỏi vì sao ít tấn công hơn lại là dấu hiệu sụp đổ.
  - *Khoảng lặng 2 (`~2:45`, sau quy định cấm hành quân sau khi trời tối `F-04` & `SF-02`):* `1.8 s` giữ `SFX-25` `-36 dB` trên cận cảnh bờ hào/kẽm gai lúc tối (`VA-17e` / `VA-24j`), tạo sức nặng sinh tử trước khi chuyển sang biểu đồ giấy tờ `VA-35`.
  - *Khoảng lặng 3 (`~6:45`, sau kết quả khảo sát USIA `75%` *"plague on both their houses"* & `25%` im lặng `SF-04`):* `2.0 s` giữ `SFX-25` `-36 dB` trên hình ảnh cư dân sau hàng rào (`VA-24j`), để sự im lặng của `25%` hộ dân vang lên trước khi sang phép thử `1964`.
  - *Khoảng lặng 4 (`~8:45`, sau phán quyết *"case not proved"* của *Pentagon Papers* `I-14`):* `2.0 s` giữ `SFX-25` `-36 dB` trên trang hồ sơ giải mật (`VA-16`) trước khi cue nhạc kết `BGM-11` vào `Selected Sources`.

### Module 6: Góc nhìn Tác giả, Điểm neo Giác quan (`SF-n`) & Giải mã Khán giả (`RULE-03-AUDIENCE-CALIBRATION`)
<!-- REQUIRED: AUTHORIAL_STANCE, SENSORY_ANCHORS, AUDIENCE_CALIBRATION -->
- **Góc nhìn tác giả (Authorial Stance):** Đúng `VOICE_PERSONA` (*Restrained, Grounded & Dignified*): đặt góc nhìn thực địa về phía người lính dân vệ, người nông dân và các bên trong cuộc (`[ED-PRIN-01]`, `[ED-PRIN-02]`) dựa trên hồ sơ giải mật và sử liệu Việt Nam, công khai giới hạn chứng cứ (`H-01`, `H-02`) mà không phán xét đạo đức thay khán giả (`[RED-02]`).
- **3 Điểm neo Giác quan rút từ `02_SOURCE_DOSSIER.md` §2.1 (`SF-n` — cấm tự bịa chi tiết):**
  1. **Sự trống rỗng của lưới đồ thị `1963–1964` đối lập vạch nét đứt `8.500` ấp** (`SF-05`, `VA-35` — trang 46 *Pentagon Papers*).
  2. **Khoảnh khắc toán dân vệ `10–12` người cầm súng săn chờ cứu viện không tới trước bình minh** (`SF-02`, `FRUS IV/352` tr. 688).
  3. **Sự im lặng của `25%` và cái lắc đầu của `75%` trong `1.250` gia đình Long An** (`SF-04`, `FRUS 1964 d90`) đặt cạnh đoàn xe chở tôn gỗ quay về xóm cũ Bến Tượng sau `92` ngày đêm (`SF-06`, `SRC-465`).
- **Giải mã Trải nghiệm cho `Track EN` (`International-EN`):**
  - *Xử lý 4 điểm mù từ Tầng 1:* (1) Đặt câu chuyện đảo ngược của `77 → 27` ngay `0:00–0:30` kèm đồ họa thanh so sánh trực quan; (2) Giải thích chức năng của *phá lỏng / phá banh / phá dứt điểm / ấp chiến đấu* bằng đồ họa trạng thái ngày–đêm trước khi nhắc thuật ngữ Việt (`Function-First`); (3) Chèn sơ đồ chuỗi lệnh Sài Gòn → Tỉnh trưởng (`35/41` bị thay, `6` người ở Long An) → Ấp để làm rõ vì sao đảo chính đô thị gây tê liệt nông thôn; (4) Khóa bản đồ `CH-12` đúng `3` vùng quanh trục Sài Gòn (Long An phía Nam, Bến Cát–Bình Dương phía Bắc, và Đồng bằng sông Cửu Long) kèm cầu nối series `≤ 45 s` ở đầu phim.

---

## 4. Rà soát Cổng QG-3 & Phê duyệt của Owner (`🔴 HG-1`)

<!-- REQUIRED: QG3_EVALUATION_CHECKLIST, OWNER_HG1_BLOCK -->
- [x] `[QG3-CRIT-1]` (`[RULE-03-CREATIVE-FEASIBILITY]`, `[RULE-03-FACT-BASED]`, `[RULE-03-SEPARATION]`): Hoàn tất đủ 6 module, mọi bước ngoặt thị giác và kịch tính đều nối về `F-01..06`, `I-01..14`, `H-01..02`, `U-01`, `SF-01..06` và `36` tư liệu sạch `T1–T4` (`[TECH-REQUEST]: Không`), không bịa kịch tính và không lọt câu thoại/shot list.
- [x] `[QG3-CRIT-2]` (`[RULE-03-OPENING-HOOK]`): Cầu nối `Packaging → 0:00–0:30` (xác nhận `219 → 45` và `77 → 27`), cầu nối Series độc lập (`≤ 45 s`) và 4 mốc giữ chân (`0:00–0:30`, `~2–3m`, `~5–6m`, `~8–9m`) tuân thủ `Profile B: Long 16:9`.
- [x] `[QG3-CRIT-3]` (`[RULE-03-DUAL-AXIS]`, `[RULE-03-HUMAN-SCHEMA]`): Đan cài chặt `[AXIS-MIL]` ↔ `[AXIS-HUM]` và rà đủ 5 chiều `[HUM-SCHEMA]` dưới chế độ *Collective Human Anchor* cho `U-01` (`10–12` dân vệ, `1.250` hộ dân Long An, cộng đồng Bến Tượng `92` ngày đêm).
- [x] `[QG3-CRIT-4]` (Module 5 Silence Map): Lập 4 điểm khoảng lặng chuẩn `Profile B` (`1.5 s`, `1.8 s`, `2.0 s`, `2.0 s`, giữ `SFX-25` `-36 dB`) tại 4 bước ngoặt lớn kèm lý do tâm lý.
- [x] `[QG3-CRIT-5]` (`[RULE-03-AUDIENCE-CALIBRATION]`): Đã giải mã thị giác & cấu trúc cho cả 4 điểm mù của `Track EN` (`International-EN`) với bản đồ `3` vùng `CH-12` và *Function-First*.
- [x] `[QG3-CRIT-6]` (`[RULE-03-ALTERNATIVES]`, `[RULE-03-NOVELTY]`): Trình bày 2 phương án thực sự khác biệt cho Module 1 (`1A` vs `1B`), Module 3 (`3A` vs `3B`) và Module 4 (`4A` vs `4B`), đánh dấu khuyến nghị (`1A`, `3A`, `4A`), và nêu rõ điểm khác biệt so với Tập 1 & Tập 2.
- [x] `[QG3-CRIT-7]` (Module 2 CTA Plan): Chốt kế hoạch kết thúc không đọc lời mời Subscribe bằng giọng, đặt `Selected Sources` `~10 s` (`CH-9`) và End Screen **WHERE THEY STOOD** trỏ về Playlist series khi công khai.
- [x] `[QG3-CRIT-8]` (`[RULE-03-HUMAN-GATE]`): Owner đã phê duyệt (`PASS 🔴 HG-1`, `2026-11-26`, `VD-04`) trước khi sang Tầng 4.

### Tự kiểm (Self-Check WORKFLOW_03)
1. *Đã khóa `Profile B (Long 16:9)` và tuân thủ đúng cấu trúc 5 hồi cùng ngân sách khoảng lặng chưa?* — **Có.**
2. *Module 2 có nối thẳng Working Title & Thumbnail từ Tầng 1 vào `0:00–0:30` không?* — **Có.**
3. *Module 3 có đủ Bảng Mốc Giữ chân (`0:00–0:30`, `~2–3m`, `~5–6m`, `~8–9m`) không?* — **Có.**
4. *Mọi motif thị giác và điểm neo giác quan có bám `02_SOURCE_DOSSIER.md` (`T1–T4`, `SF-01..06`) không?* — **Có.**
5. *Tài liệu có sạch 100% khỏi lời thoại thuyết minh và bảng chia shot từng giây không?* — **Có.**

### Phê duyệt của Owner (`🔴 HG-1`)
- [x] Phê duyệt `03_DIRECTOR_BLUEPRINT.md` để chuyển sang Tầng 4 (`04_STORY_ARCHITECTURE.md`).
- **Phương án đã duyệt (`VD-04`):** **`Packaging B (chính, A làm đối chứng A/B) + 1A + 3A + 4A`**, giữ chuẩn giọng `VOICE_PERSONA: Restrained, Grounded & Dignified` (`Track EN`).
- **Ngày duyệt:** 2026-11-26
- **Người duyệt:** Nathan Tran (`"ok duyet. go next phrase"`)
