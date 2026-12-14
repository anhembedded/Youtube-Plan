# 05 — Kịch bản Hoàn chỉnh (Full Script — Bản dài 16:9)

<!-- SCHEMA: FULL_SCRIPT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, LANG_ROLE, NICHE_NAME, DATE, STATUS -->
- **Video:** The Helicopters of the Vietnam War Explained *(slug thư mục: `every-type-of-vietnam-war-helicopter-explained`)*
- **Định dạng:** Bản dài 16:9 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Giọng kể & Nhịp (`ACTIVE_SCRIPT_PROFILE`):** `Profile B: Long 16:9` · *Historical Aviation Adventure Documentary* (`Curious, observant, respectful, conversational, unhurried` theo [`03_STYLE_GUIDE.md` §4.1](../../../../rules/03_STYLE_GUIDE.md#41-bản-sắc-giọng-đọc-theo-trụ-cột--synthesis-rule) & [`../03_DIRECTOR_BLUEPRINT.md`](../03_DIRECTOR_BLUEPRINT.md) `v1.2`)
- **Ngôn ngữ:** Tiếng Anh (`Track EN` · `International-EN`) <!-- ENUM: "Tiếng Anh", "Tiếng Việt" -->
- **Vai trò ngôn ngữ:** Ngôn ngữ nguồn (`Source Language`, `Baseline EN`) <!-- ENUM: "Ngôn ngữ nguồn (Source Language)", "Ngôn ngữ chuyển thể theo D-127" -->
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-14 <!-- FORMAT: YYYY-MM-DD -->
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.0` · `UPSTREAM_VERSIONS: 01 v1.1, 02 QG-2 PASS (v1.0), long/03 v1.2 (HG-1 LOCKED), long/04 v1.1 (🟢 PASS)` · `LAST_VALIDATED: 2026-12-14`
- **Cổng chất lượng:** `QG-5`
- **Trạng thái:** 🟢 Pass (QG-5) <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-5)" -->

---

## 1. Nhật ký Ba Lượt Viết & Sàng lọc Nhịp câu (Pass Log & `check_narration.py` Vector)

<!-- REQUIRED: THREE_PASS_LOG_TABLE -->
| Lượt viết (Pass) | Mục tiêu trọng tâm | Số đơn vị lời | Đơn vị/phút nếu dùng | Ngày hoàn thành | Ghi chú thay đổi & Kiểm định |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Pass A: Structure, Meaning & Evidence** | Triển khai trọn `7` vùng (`SEQ-00..SEQ-06`) & `17` beat của `long/04 v1.1`, giữ đúng phạm vi `F-01..11`, `I-01`, `U-01` & `[BAN-01/06]`, không đưa số liệu thô dày đặc. | `1,176` | — | `2026-12-14` | Gieo mạch `VNAF` ở `B03/B06` $\rightarrow$ `B14`; đặt `H-01` & tỷ lệ phụ vào `Research Notes`. |
| **Pass B: Narrative Craft & Niche Voice** | Hoàn thiện giọng kể *Historical Aviation Adventure* cho `Chuck Miller`, chuyển các beat dài thành micro-story dễ nghe (`B05` Cao nguyên, `B12` Kelly, `B13` Dunn, `B15` 919th) và callback ở `B16`. | `1,134` | — | `2026-12-14` | Giảm chuỗi mã hiệu/số; tách rạch ròi âm thiết kế vs tư liệu. |
| **Pass C: Editorial Refinement & Listening Experience** | Gỡ toàn bộ `REVIEW` lỗi cấu trúc ở `check_narration.py` (`NR-4`, `NR-5` -> `0`), cân chỉnh khớp ngân sách `long/04 v1.1` (`1,030` từ vs trần `1,281`) và parity `AA-22` `0` sai lệch sang `05b`. | `1,030` | `148 words/min` (`effective`) | `2026-12-14` | `B17` (`25 s`) giữ `VO=N/A`; rà `NR-11` trong ngữ cảnh nhịp kể tự nhiên. |

- **Tổng đơn vị lời bản cuối:** `1,030` từ tiếng Anh thực đọc (`71` câu `T01..T71` thuộc `B01..B16`; `B17` `VO=N/A`; không tính thẻ nội bộ `[F-n]`).
- **Thời lượng tính (`AA-23`):** Tổng mốc tham chiếu `10:40` (`640 s` = `615 s` nội dung `B01..B16` + `25 s` tail `B17`); `non_vo` tách riêng = `96 s` (`B01..B16`) + `25 s` (`B17`) = `121 s`; VO khả dụng = `519 s`; thời lượng lời ước tính = `1,030 × 60 ÷ 148 = 417.6 s` (`< 519 s`, cộng `121 s` hold/tail = `538.6 s` / `~9.0 phút`, chừa độ thoáng tự nhiên trước khi cân bằng moving preview ở Tầng 6/8). Giọng thật chưa tạo/nghe (`pending audio & 1x listening check`).
- **Tốc độ tham chiếu:** Tiếng Anh (`en`, giọng *Chuck Miller*): `148 words/min` (`basis=effective`, đo benchmark thực tế từ `03_STYLE_GUIDE.md` §4.2 trong dải `130–155 WPM`).
- **Vector độ dài câu từ `check_narration.py` (`Sentence lengths:`):** `7 17 17 16 17 10 15 9 16 14 7 16 17 14 15 11 20 8 14 21 16 10 17 15 10 15 12 17 18 18 9 18 14 15 14 9 18 15 7 16 18 14 12 18 18 13 5 19 8 21 11 18 11 15 12 21 13 14 12 13 20 22 6 18 18 23 16 19 6 21 11` (`NR-1..NR-10` đạt **`10/10 PASS`**; chỉ còn `NR-11` chuỗi 4–5 câu cùng nhóm `M/L` ở đoạn liệt kê lịch sử `B01–02`, `B06–07`, `B14–16` — đã rà trong ngữ cảnh từng đoạn thấy trôi chảy, không gây mệt tai vì xen câu ngắn `7w`, `5w`, `6w`).
- **Phương án mở đầu đã chọn:** Vào ngay chuyển động thật của `VF-01` (`UH-1`), đối chiếu trực tiếp dáng cong `VA-01` (`H-21`) và thân rỗng `VA-17` (`CH-54`) trong `30 s` đầu, mở lời hứa khám phá đa dạng hình dáng và những con người phía sau thay vì giảng tổng quan chiến tranh — khớp **`Title B`** (*The Helicopters of the Vietnam War Explained*) & **`Concept A`** (`PACKAGING-LOCKED`).

---

## 2. Kịch bản Chi tiết từng Cảnh (Scene-by-Scene Script)

<!-- REQUIRED: SCENE_SCRIPT_BLOCKS -->
<!-- RULE: Mọi câu khẳng định dữ kiện phải ghi kèm mã bằng chứng [F-n], nhận định [I-n], giả thuyết [H-n] hoặc giai thoại [U-n]. -->
<!-- RULE: CẤM TUYỆT ĐỐI BỊA ĐẶT TÂM LÝ [RED-03]. Evidence tags are internal, never spoken. -->

### Phân đoạn 0 (`SEQ-00`): Opening — Promise of Movement & Shape (`0:00 - 0:30`)

#### Beat `B01` (`0:00 - 0:30` · `30s`: `non_vo=7s`, `VO avail=23s`, `cap=57w`) — Beyond a single silhouette
- **Tín hiệu hình ảnh (Visual Cue):** Mở ngay trên cánh quạt `VF-01` (`1080p`, ghi công NARA `127-R-4819 CC BY 3.0`), nối qua bóng bay `VF-07` và cẩu nặng `VF-04` (`Chinook`, `fit: "contain"`), đan lướt hai hình dáng kỳ lạ `VA-01` (`H-21`, ghi nhãn `1963 NARA`) & `VA-17` (`CH-54`), tựa video lồng tự nhiên vào bố cục khung hình (`PACKAGING-LOCKED: Title B`).
- **Tín hiệu âm thanh (Audio Cue):** Mở bằng pickup nhạc phiêu lưu hàng không ấm rõ trên nhịp `VF-01`; tắt hoàn toàn âm gốc video; chừa khoảng nhìn hình trước khi cắt sang `B02`.
- **Lời dẫn (Narration):**
  > Most Vietnam War photos show the Huey. `[F-03]` Yet the war's skies also carried bent twin-rotor transports, hollow-bodied cranes, and Soviet-built lifters over North Vietnam. `[F-01, F-07, F-10]` Behind every strange shape sat shifting roles, tropical climate limits, and the crews who kept them flying `[I-01]`.

---

### Phân đoạn 1 (`SEQ-01`): Piston Pioneers (`0:30 - 1:50`)

#### Beat `B02` (`0:30 - 1:10` · `40s`: `non_vo=5s`, `VO avail=35s`, `cap=86w`) — Arrival of the Flying Banana
- **Tín hiệu hình ảnh (Visual Cue):** `VA-01` (`T1-ARCHIVE`, gắn nhãn `Feb 1963 · NARA` tách khỏi mốc đến `Dec 1961 · Saigon`; rà thêm `AO-01 LC-47746a` ở Tầng 6), lớp đồ họa `03 Editorial UI` (`D-217`) chỉ gọn biệt danh *"Flying Banana"* và bố cục hai cụm cánh quạt. Không liệt kê thông số tốc độ, tải trọng hay tên đại đội dày đặc.
- **Tín hiệu âm thanh (Audio Cue):** Nhịp nhạc khám phá đầu thập niên `1960` mộc gọn; chừa nhịp nhìn toàn thân máy bay trên đường băng.
- **Lời dẫn (Narration):**
  > Before the Huey ever dominated Vietnam, American helicopter aviation arrived in Saigon in a stranger form. `[F-01]` In December nineteen sixty-one, the transport ship Core unloaded two American Army companies flying the H-twenty-one Shawnee. `[F-01]` Crews quickly nicknamed its curved twin-rotor body the Flying Banana. `[F-01]` Powered by a single piston engine spinning two huge rotors, it looked revolutionary at arrival. `[F-01]` Yet within three years, the Army pulled it out `[F-01]`.

#### Beat `B03` (`1:10 - 1:50` · `40s`: `non_vo=5s`, `VO avail=35s`, `cap=86w`) — Climate limits & Choctaw endurance
- **Tín hiệu hình ảnh (Visual Cue):** `VA-03` (`T1-ARCHIVE`, USMC `UH-34D` `HMM-362`, rà `AO-02 USAF-38641` ở Tầng 6) rồi `VA-02` (`4K` `RVNAF UH-34`, gắn nhãn chuyển giao `VNAF`) kèm bản đồ định vị `Sài Gòn – Sóc Trăng – Phú Bài` (`D-147` / `D-217`). Tách rạch ròi số phận `H-21` với độ bền `7` năm của `UH-34`.
- **Tín hiệu âm thanh (Audio Cue):** Chuyển âm sắc êm, bỏ percussion dồn dập để giải thích gọn lý do vật lý của khí hậu nhiệt đới.
- **Lời dẫn (Narration):**
  > Tropical heat and humidity hit early piston engines hard, draining lifting power in dense lowland air. `[F-02]` By June nineteen sixty-four, the American Army retired the H-twenty-one from combat in Vietnam. `[F-01]` Yet piston aircraft did not fail everywhere. `[F-02]` Marine Corps U-H-thirty-four Choctaws reached Soc Trang in April nineteen sixty-two and served for seven years. `[F-02]` Before long, Marines began handing Choctaws to South Vietnam's Air Force—a shift that would matter later `[F-02, F-09]`.

---

### Phân đoạn 2 (`SEQ-02`): The Familiar Workhorse (`1:50 - 3:30`)

#### Beat `B04` (`1:50 - 2:25` · `35s`: `non_vo=6s`, `VO avail=29s`, `cap=72w`) — The turbine revolution inside the Huey
- **Tín hiệu hình ảnh (Visual Cue):** `VF-01` & `VF-02` (`1080p`, khoang cửa mở rộng, ghi công NARA `127-R-4819`), nối sang `VA-05` (`T6-CONTEMPORARY`, ghi nhãn bảo tàng `Museum specimen`) cùng thẻ đối chiếu nhẹ nhàng Piston vs. Gas Turbine (`03 Editorial UI`, `D-217`, không nhồi tỷ lệ công suất/trọng lượng).
- **Tín hiệu âm thanh (Audio Cue):** Năng lượng nhạc bật sáng rõ hơn khi động cơ tua-bin mở ra kỷ nguyên phổ thông của `UH-1`.
- **Lời dẫn (Narration):**
  > What transformed helicopter flight was hidden beneath the cowling: a compact gas turbine engine. `[F-03]` Compared with bulky piston blocks, the turbine delivered far greater power without heavy iron overhead. `[F-03]` Built around it was the U-H-one Iroquois, universally nicknamed the Huey. `[F-03]` Wide sliding doors and a modular cabin let engineers stretch one basic design into a troop carrier, gunship, and ambulance `[F-03]`.

#### Beat `B05` (`2:25 - 3:05` · `40s`: `non_vo=6s`, `VO avail=34s`, `cap=84w`) — Same outline, very different mountain lift
- **Tín hiệu hình ảnh (Visual Cue):** `VF-03` (`Lai Khê`) & `VF-06` (`Lộc Ninh 1968`, đúng ngữ cảnh Huey chiến trường, không giả làm footage của phép thử `1967`) kèm đồ họa cột lịch sử đối chiếu `UH-1D` vs `UH-1H` (`184 lb` vs `1,063 lb`, ghi rõ ngữ cảnh `1967 Central Highlands tests`, `D-217`). Không cung cấp quy trình tính tải chiến thuật `[BAN-06]`.
- **Tín hiệu âm thanh (Audio Cue):** Nhạc chậm lại nửa nhịp như đang mở một hồ sơ thử nghiệm kỳ lạ, rồi bật nhẹ ở con số thứ hai.
- **Lời dẫn (Narration):**
  > From the outside, stretched Hueys looked nearly identical. `[F-03, F-04]` Yet nineteen sixty-seven Army tests in the hot Central Highlands exposed a dramatic gap. `[F-04]` Hovering out of ground effect at ninety-five degrees, an earlier U-H-one-D could hoist only one hundred eighty-four pounds—barely one soldier. `[F-04]` Replacing its engine created the U-H-one-H, lifting over one thousand sixty pounds in the same trial. `[F-04]` The outer silhouette stayed familiar while its inner capability transformed `[I-01]`.

#### Beat `B06` (`3:05 - 3:30` · `25s`: `non_vo=4s`, `VO avail=21s`, `cap=52w`) — Everywhere across allied fleets
- **Tín hiệu hình ảnh (Visual Cue):** `VF-09` (`1080p`, ghi công `KTV / National Archives of Korea · KOGL Type 1`, lính Hàn lên `UH-1`), `VF-08` (`101st Airborne`), và `VA-06` (`1970` bàn giao `UH-1` cho `VNAF`, ghi nhãn rõ ngữ cảnh). Cấm gán footage Hàn Quốc cho `VNAF`.
- **Tín hiệu âm thanh (Audio Cue):** Nhạc đều nhịp mở rộng không gian địa lý, đặt câu nối sang các dòng chuyên biệt.
- **Lời dẫn (Narration):**
  > Soon Hueys carried American, Australian, and South Korean units, while hundreds transferred to South Vietnam's Air Force. `[F-03, F-09]` Active American Army inventories alone still held over four thousand Hueys near the war's end. `[F-03]` Yet one utility frame could not shoulder every specialized role `[I-01]`.

---

### Phân đoạn 3 (`SEQ-03`): Different Jobs, Different Shapes (`3:30 - 4:50`)

#### Beat `B07` (`3:30 - 4:05` · `35s`: `non_vo=5s`, `VO avail=30s`, `cap=74w`) — The teardrop scout: OH-6A Cayuse
- **Tín hiệu hình ảnh (Visual Cue):** `VA-09` (`OH-6A` tuần tra `1970`) & `VA-10` (màu `1968`; rà thêm `AO-04` ở Tầng 6) trình bày phong cách *Editorial Discovery* sạch trên nền giấy lịch sử (`D-217`), tránh mọi hướng dẫn bay lượn hay tìm mục tiêu `[BAN-06]`.
- **Tín hiệu âm thanh (Audio Cue):** Đổi sang nhịp nhạc nhẹ, gọn, hơi linh hoạt và tò mò để phù hợp thân hình nhỏ nhắn của `Loach`.
- **Lời dẫn (Narration):**
  > For low-altitude reconnaissance, crews moved away from roomy transports toward something built solely to see. `[F-06]` Following earlier glass-bubble scouts came the O-H-six-A Cayuse, widely nicknamed the Loach. `[F-06]` Arriving in nineteen sixty-six, its teardrop fuselage weighed just over one thousand one hundred fifty pounds empty. `[F-06]` Small, nimble, and stripped of troop benches, it opened a chapter where mission dictated every curve of aluminum `[F-06, I-01]`.

#### Beat `B08` (`4:05 - 4:50` · `45s`: `non_vo=7s`, `VO avail=38s`, `cap=94w`) — Slicing the frame in half: AH-1G & AH-1J Cobra
- **Tín hiệu hình ảnh (Visual Cue):** Chia khung hình đối sánh trực diện mũi hẹp `VA-12` (`AH-1G` Cà Mau `1971`) với thân ngang `VA-05` (`T6` Huey, ghi rõ hai bối cảnh/không ép trùng tỷ lệ tuyệt đối) + `VA-11` (`AH-1G` Pleiku `1969`), `0` bảng xếp hạng hỏa lực hay hướng dẫn ngắm bắn `[BAN-06]`.
- **Tín hiệu âm thanh (Audio Cue):** Chừa `1 s` nhìn ảnh trực diện `VA-12` trước khi giải thích cấu trúc buồng lái ngồi dọc `36 inch`.
- **Lời dẫn (Narration):**
  > When commanders needed a dedicated armed escort, designers took the opposite path—and shaved the Huey's width down. `[F-06]` Look straight at the A-H-one-G Cobra from the front. `[F-06]` Instead of seating two pilots side by side, its tandem cockpit narrowed the fuselage to thirty-six inches wide. `[F-06]` Entering combat in nineteen sixty-seven, the Cobra became the war's first purpose-built attack helicopter. `[F-06]` The Marines later tested twin-engine Sea Cobras to reduce single-engine risks over water and jungle `[F-06]`.

---

### Phân đoạn 4 (`SEQ-04`): Machines That Lift (`4:50 - 6:35`)

#### Beat `B09` (`4:50 - 5:25` · `35s`: `non_vo=7s`, `VO avail=28s`, `cap=69w`) — Signature Sequence #2: CH-47 Chinook in motion
- **Tín hiệu hình ảnh (Visual Cue):** Mở bằng chuyển động cẩu nặng thực địa `VF-04` (`Chinook`), nối sang `VF-10` (`1080p`, ghi công `KTV / National Archives of Korea · KOGL Type 1`) và ảnh `VA-14` (`4K`, người lính làm thước tỷ lệ dưới tải treo `CH-47`). Chỉ dùng cho Chinook.
- **Tín hiệu âm thanh (Audio Cue):** Tăng chiều sâu trầm cơ khí nhưng giữ nhịp phiêu lưu thoáng; để hình chuyển động đi trước `1–2 s` trước lời dẫn.
- **Lời dẫn (Narration):**
  > Once helicopters moved people, armies asked them to haul heavy loads across roadless terrain. `[F-07]` Lead heavy-lift duties fell to the twin-rotor C-H-forty-seven Chinook. `[F-07]` Hovering above red clay landing zones, Chinooks carried artillery pieces, fuel bladders, and timber slung beneath their bellies. `[F-07]` Watching them lift turned helicopter operations from light shuttle flights into an airborne supply line `[I-01]`.

#### Beat `B10` (`5:25 - 5:55` · `30s`: `non_vo=4s`, `VO avail=26s`, `cap=64w`) — CH-46 Sea Knight & the 1967 structural strain
- **Tín hiệu hình ảnh (Visual Cue):** `VA-16` (`4K` Marine `CH-46` trên đồi Khe Sanh; rà `AO-03 NPC-47231` ở Tầng 6). **Tuyệt đối không** dùng `VF-05` Chinook minh họa cho `CH-46`.
- **Tín hiệu âm thanh (Audio Cue):** Hạ bớt tầng trầm để câu chuyện sự cố kết cấu năm `1967` nghe khách quan, không bi kịch hóa.
- **Lời dẫn (Narration):**
  > Heavy lifting pushed metal to its limits. `[F-07, I-01]` The Marines' twin-rotor C-H-forty-six Sea Knight carried vital supply runs around northern bases like Khe Sanh. `[F-07]` Yet in nineteen sixty-seven, structural and gearbox cracks cut Marine lift capacity in that corps nearly in half. `[F-07]` While engineers modified three hundred twenty-five aircraft, aging Choctaws returned to bridge the gap `[F-07]`.

#### Beat `B11` (`5:55 - 6:35` · `40s`: `non_vo=8s`, `VO avail=32s`, `cap=79w`) — The hollow giant: CH-54 Skycrane & CH-53
- **Tín hiệu hình ảnh (Visual Cue):** Visual Payoff: mở `VA-17` (`CH-54` cùng người lính đứng bên dưới gầm rỗng) `1.5 s` cho khán giả tự quan sát trước khi gọi tên, kế đến `VA-18` (`T6`, ghi công `Alan Wilson CC BY-SA 2.0` + nhãn bảo tàng) và cuối beat điểm `VA-19` (`CH-53`, cắt sạch viền trắng).
- **Tín hiệu âm thanh (Audio Cue):** Nhịp trống thưa tôn lên cảm giác sững sờ quy mô khi khung xương thép hiện trọn trên màn hình.
- **Lời dẫn (Narration):**
  > And one machine solved oversized cargo by removing the fuselage cabin altogether. `[F-07]` Beside a crewman on a Vietnam runway, the C-H-fifty-four Tarhe—the Skycrane—looks like a flying steel bridge. `[F-07]` Built to hoist more than its own empty weight, it slung heavy artillery, bulldozers, and detachable hospital pods. `[F-07]` Nearby, Marine C-H-fifty-three Sea Stallions hauled downed helicopters back out of remote valleys `[F-07]`.

---

### Phân đoạn 5 (`SEQ-05`): Bringing People Home (`6:35 - 8:15`)

#### Beat `B12` (`6:35 - 7:25` · `50s`: `non_vo=8s`, `VO avail=42s`, `cap=104w`) — Signature Sequence #3: Army Dust Off & Charles Kelly
- **Tín hiệu hình ảnh (Visual Cue):** `VA-07` (`T1-ARCHIVE`, ảnh đặt cáng cứu thương sạch `[BAN-01]`; **loại bỏ `VA-08`**; rà `AO-05` ở Tầng 6) kết hợp thẻ trích dẫn thanh nhã (`03 Editorial UI`, `D-217`) khi đọc nguyên văn bộ đàm ngày `1/7/1964` (`SRC-604` tr. `38`). Không ghép hiệu ứng radio giả âm gốc.
- **Tín hiệu âm thanh (Audio Cue):** Rút nhạc xuống piano/dây mộc giản dị; sau câu trích dẫn `"When I have your wounded."`, giữ một khoảng lặng hữu cơ gọn để lời văn tự có sức nặng.
- **Lời dẫn (Narration):**
  > Saving lives mattered even more. `[I-01]` Starting in nineteen sixty-two, Army Dust Off medical crews carried nearly nine hundred thousand patients over the next decade. `[F-05]` Roughly half were South Vietnamese troops and civilians. `[F-05]` On July first, nineteen sixty-four, near Vinh Long, a ground adviser ordered Major Charles Kelly to pull out under heavy fire `[F-05]`.
  > Over the radio, Kelly answered simply: When I have your wounded `[F-05]`.
  > Moments later, gunfire killed him in the cockpit, sealing Dust Off's reputation for the rest of the war `[F-05]`.

#### Beat `B13` (`7:25 - 8:15` · `50s`: `non_vo=6s`, `VO avail=44s`, `cap=109w`) — USAF Jolly Green & Harry Dunn
- **Tín hiệu hình ảnh (Visual Cue):** `VA-20` (`4K` `HC-130P` nối vòi tiếp dầu cùng lúc `HH-3E & HH-53B`), `VA-21` (`4K` Đà Nẵng AB), `VA-22` (`T6`, cắt bảng bảo tàng; rà `AO-07` ở Tầng 6). Gắn nhãn rõ `VA-20` minh họa năng lực tiếp dầu khi vào phục vụ, không giả làm ảnh thử nghiệm `1965`.
- **Tín hiệu âm thanh (Audio Cue):** Nhạc hồi phục nhẹ mang tính mạo hiểm nhân văn và kỹ thuật; giữ kiềm chế ở câu giới hạn năm `1972`.
- **Lời dẫn (Narration):**
  > Farther north, Air Force rescue teams faced a harder barrier: distance. `[F-08]` Heavy H-H-three-E and H-H-fifty-three crews could wait over hostile ground only until fuel ran low. `[F-08]` Skeptics warned a helicopter could break apart behind a four-engine tanker's wake. `[F-08]` In December nineteen sixty-five, Major Harry Dunn proved it could ride that wake like a boat until the refueling probe locked. `[F-08]` Refueling helped Air Force units rescue over thirty-eight hundred people across Southeast Asia. `[F-08]` Yet over Hanoi and Haiphong's dense defenses in nineteen seventy-two, they recorded zero saves `[F-08]`.

---

### Phân đoạn 6 (`SEQ-06`): Beyond Familiar Archives & 1975 (`8:15 - 10:40`)

#### Beat `B14` (`8:15 - 8:55` · `40s`: `non_vo=5s`, `VO avail=35s`, `cap=86w`) — South Vietnam's Air Force & the paper wall
- **Tín hiệu hình ảnh (Visual Cue):** `VA-06` (`1970` bàn giao `62` chiếc `UH-1` VNAF) & `VA-15` (`CH-47` VNAF), ghép đồ họa thẻ tập tài liệu kỹ thuật `~6,000 pages` (`03 Editorial UI`, `D-217`) hồi đáp mạch `VNAF` đã gieo từ `B03/B06`.
- **Tín hiệu âm thanh (Audio Cue):** Nhạc chuyển sang âm sắc phản tư rõ ràng, nhấn vào nút thắt hệ thống phía sau những tấm ảnh bàn giao.
- **Lời dẫn (Narration):**
  > Receiving aircraft was only half the challenge for South Vietnam's Air Force. `[F-09]` As American units withdrew, Vietnamese crews inherited massive fleets of Hueys and Chinooks. `[F-09]` Yet Air Force reviews record that by May nineteen seventy-one, nearly six thousand pages of helicopter maintenance manuals remained untranslated. `[F-09]` Once spare parts tightened after nineteen seventy-three, half the Huey fleet could sit grounded at times, turning paper bottlenecks into empty skies `[F-09]`.

#### Beat `B15` (`8:55 - 9:40` · `45s`: `non_vo=6s`, `VO avail=39s`, `cap=96w`) — North Vietnam's 919th Regiment & archival gaps
- **Tín hiệu hình ảnh (Visual Cue):** `VA-23`, `VA-24` (cắt dải xe hiện đại dưới mép), `VA-25` (`T6-CONTEMPORARY`, ghi công `kitmasterbloke CC BY 2.0`, gắn nhãn bảo tàng Hà Nội rõ ràng để **không** ngộ nhận là ảnh chiến địa đương thời) + bản đồ phân bố rộng miền Bắc (`D-147` / `D-217`, không vẽ tuyến sơ tán). Đưa `H-01` (*DMZ 1968*) sang `Research Notes`.
- **Tín hiệu âm thanh (Audio Cue):** Giữ nhịp khám phá điềm tĩnh, bình đẳng khi đối chiếu hồ sơ báo chí–quân sử Việt Nam và báo cáo giải mật `CIA`.
- **Lời dẫn (Narration):**
  > North Vietnam's skies saw different work. `[F-10]` Formed at Gia Lam in nineteen fifty-nine, the Nine-Nineteenth Transport Regiment flew Soviet-built Mi-fours and giant Mi-six Hooks. `[F-10]` Vietnamese records and declassified CIA reports confirm fourteen Mi-four crews and seven Mi-six crews in early nineteen sixty-six. `[F-10]` Instead of mass assaults, they hauled radar onto peaks, lifted damaged MiG jets from bombed airfields, and sealed flooded dikes in nineteen seventy-one. `[F-11]` Complete wartime sortie totals remain absent from open archives—these survivors now rest in Hanoi museums `[U-01]`.

#### Beat `B16` (`9:40 - 10:15` · `35s`: `non_vo=7s`, `VO avail=28s`, `cap=69w`) — April 1975 & return to the shapes
- **Tín hiệu hình ảnh (Visual Cue):** `VA-27` (`3K` trực thăng VNAF đẩy xuống biển nhường boong `USS Okinawa`, `4/1975`) & `VA-28` (`HH-53` trên `USS Midway`), nối ngắn qua callback `VA-01` (`H-21`), `VA-17` (`CH-54`) và `VF-01` (`UH-1`). Dùng `VA-26` (`T6 2013`) cực tiết chế hoặc bỏ nếu khung callback đã trọn.
- **Tín hiệu âm thanh (Audio Cue):** Chủ đề âm nhạc ở `Opening` quay lại êm nhẹ, chậm dần và chừa khoảng lặng quan sát cuối câu kết `I-01`.
- **Lời dẫn (Narration):**
  > By April nineteen seventy-five, evacuated South Vietnamese helicopters were pushed off crowded American carrier decks to clear landing space. `[F-09]` No single helicopter shape conquered Vietnam. `[I-01]` From the bent Flying Banana and hollow Skycrane to the Huey and Hanoi's cargo lifters, each aircraft answered a different sky. `[F-01, F-07, F-10, I-01]` As military histories reflect, heat, engineering, and maintenance shaped every flight `[I-01]`.

#### Beat `B17` (`10:15 - 10:40` · `25s`: `VO=N/A`) — Selected Sources & Native End Screen Tail
- **Tín hiệu hình ảnh (Visual Cue):** `~10 s` bảng *Selected Sources* sạch (`U.S. Army CMH 90-4 & 90-28`, `USMC History`, `USAF Rescue History`, `CIA NPIC`, `NXB QĐND`, `NARA / Wikimedia Commons`) chuyển dứt khoát sang `~15 s` *Native End Screen* chuẩn YouTube (`03_STYLE_GUIDE.md` §13), chừa vùng sạch cho thẻ video kế tiếp trong series `D-215` (không đặt chữ/link nội bộ).
- **Tín hiệu âm thanh (Audio Cue):** Nhạc kết êm kéo mượt hết `25 s` và fade sạch về `-inf`.
- **Lời dẫn (Narration):** Không có lời.

---

**Bàn giao phần kết và nguồn (`QG-5 -> QG-6`):** Tách hoàn toàn `10 s` *Selected Sources* trước `15 s` *Native End Screen* (`B17`, không thoại), chuyển toàn bộ chi tiết thứ yếu (*4,209 tồn kho 1973, sự kiện DMZ 6/1968 `H-01`, tỷ lệ cứu nạn USAF theo chiến dịch, Koh Tang 1975, điện tín sai số `SRC-597`*) sang `Episode-Research-Notes.md` công khai (gỡ `100%` mã nội bộ trước khi đăng). Bàn giao đầy đủ chuỗi ghi công (`US National Archives · 127-R-4819 CC BY 3.0`, `KTV / KOGL Type 1`, `Alan Wilson CC BY-SA 2.0`, `kitmasterbloke CC BY 2.0`) cho Tầng 6.

## 2b. Kiểm toán Giả định Khán giả & Độ chuẩn Chứng cứ (`AA-01`..`AA-24`, [GUIDE_VOICEOVER_WRITING §2b](../../../../../../Documentary-System/common/guides/GUIDE_VOICEOVER_WRITING.md))

| Mã `AA-nn` | Vị trí (`Beat / Câu`) | Phát hiện giả định (Kịch bản đang mặc định gì?) | Mức độ (`High` / `Medium` / `Low`) | Đề xuất & Trạng thái xử lý |
| :---: | :---: | :--- | :---: | :--- |
| `AA-01/02` | `B05`, `B12` | Thuật ngữ `"hovering out of ground effect"` (`B05`), `"Dust Off"` (`B12`), `"tandem cockpit"` (`B08`). | `Low` | Đã đặt ngữ cảnh trực quan ngay trong lời (`"at ninety-five degrees... barely one soldier"`, `"medical crews"`, `"seating two pilots side by side"` tương phản `"tandem cockpit"`). |
| `AA-03` | `B03`, `B10`, `B15` | Địa danh `Soc Trang`, `Khe Sanh`, `Gia Lam`, `Vinh Long`. | `Low` | Đã định vị theo tuyến/vùng (`northern bases like Khe Sanh`, `near Vinh Long`) và bàn giao thẻ bản đồ `D-147` ở Tầng 6. |
| `AA-07` | `B02, B05, B08, B13, B15` | Khoảng cách giữa ảnh minh họa cùng thời kỳ (`VA-01` `1963` vs `1961`; `VF-03/06` vs thử nghiệm `1967`; `VA-20` vs thử nghiệm `1965`; `VA-23..25` bảo tàng Hà Nội) và lời kể. | `High` | Đã ghi rõ ranh giới ở *Visual Cue* và kiểm lời dẫn không đồng nhất ảnh minh họa/bảo tàng với sự kiện đơn lẻ (`"these survivors now rest in Hanoi museums"` ở `B15`). Bàn giao Tầng 6 gắn nhãn `source-tag` và `T6` chuẩn mực. |
| `AA-08/18` | `B05, B06, B12, B13, B14` | Phạm vi thống kê (`4,000+` tồn kho cuối chiến tranh, `~900,000` lượt bệnh nhân Army Dust Off, `6,000` trang tài liệu `May 1971`, `14/7` tổ bay `1966`). | `High` | Mỗi con số đều đi kèm đúng đơn vị và lực lượng (`"Active American Army inventories"`, `"Army Dust Off medical crews"`, `"Air Force reviews"`), không ghép chéo lực lượng. |
| `AA-11` | `B01, B16`, `B15` | Nhận định tổng hợp `I-01` và khoảng trống số liệu `VPAF` (`U-01`). | `Medium` | Quy gán rõ `"As military histories reflect"` ở `B16`; nêu minh bạch khoảng trống dữ liệu ở `B15` (`"remain absent from open archives"`). |
| `AA-22/23` | `B01..B17` | Đối khớp `100%` câu đọc `05b §3b` (`T01..T71`) & cửa sổ `10:40` (`long/04 v1.1`). | `High` | Tổng `1,030` từ (`<= 1,128` dự thảo & `<= 1,281` trần), `0` sai lệch giữa `05`, `05b §3b` & `05b §4`; `0` lời tại `B17`; đã kiểm `check_narration.py` & `strip_voice_tags.py`. |

## 3. Rà soát Tiêu chuẩn Cổng QG-5 (Evaluation Matrix)

- [x] `[QG5-CRIT-1]` (`[RULE-05-PASS-LOG]`): Đã ghi đủ 3 Pass A (`1,176`), B (`1,134`), C (`1,030`) ngày `2026-12-14`.
- [x] `[QG5-CRIT-2]` (`AA-23`): Thời lượng lời `417.6 s` @ `148 WPM (effective)` + `121 s` `non_vo` (`96 s` + `25 s` tail) = `538.6 s` nằm gọn trong `10:40` (`640 s`, `VO avail = 519 s`); giữ phụ thuộc đo take thật (`Eleven v4 Chuck Miller`) & nghe `1x` sang Tầng 6/8.
- [x] `[QG5-CRIT-3]` (`[RULE-05-TAGGING]`, `[RULE-05-LEVEL-FREEZING]`): `100%` câu khẳng định gắn thẻ `[F-01..11]`, `[I-01]`, `[U-01]` đúng `02_SOURCE_DOSSIER.md`; giữ `Quant Scope` & quy nguồn `Air Force reviews` / `military histories`.
- [x] `[QG5-CRIT-4]` (`[RULE-05-NO-FABRICATION]`): `0` bịa nội tâm (`[RED-03]`), `0` giả băng radio ở `B12`, giữ nguyên văn câu nói Kelly (`SRC-604`), tách âm thiết kế vs tư liệu.
- [x] `[QG5-CRIT-5]` (`[RULE-05-PRONUNCIATION]`): Đã lập bảng phát âm `/IPA/` đầy đủ ở `05b §2` (`Shawnee`, `Soc Trang`, `Gia Lam`, `Khe Sanh`, `Vinh Long`, `Mi-four`, `U-H-one-D/H`, `C-H-forty-six/seven`, `fifty-three/four`).
- [x] `[QG5-CRIT-6]`: Opening `B01` vào ngay chuyển động thật & sự đa dạng hình dáng trực thăng, đáp ứng đúng lời hứa `Title B`.
- [x] `[QG5-CRIT-7]` (`[RULE-05-AI-DELIVERY]`): Đã xác minh `AA-22` parity `0` sai lệch (`71/71` câu) & `strip_voice_tags.py` trên `long/en/05b_VOICE_PRODUCTION.md`.
- [x] `[QG5-CRIT-8]`: Đã tách `10 s Selected Sources` + `15 s Native End Screen` tại `B17`, lập bản đồ `Research Notes` công khai và ghi công đủ nguồn `CC BY` / `KOGL Type 1`.
- [x] `[QG5-CRIT-9]`: Đã chạy `check_narration.py --lang en` (`NR-1..10 PASS`, `NR-11` đã đánh giá thông suốt trong ngữ cảnh từng chặng).
- [x] `[QG5-CRIT-10]`: Hoàn tất bảng `§2b` (`AA-01..24`), đạt trạng thái **`🟢 Pass (QG-5)`** sẵn sàng mở Tầng 6 (`write-storyboard`).
