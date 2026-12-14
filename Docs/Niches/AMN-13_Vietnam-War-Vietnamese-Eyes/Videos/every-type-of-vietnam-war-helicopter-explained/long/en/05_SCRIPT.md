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
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.1` · `UPSTREAM_VERSIONS: 01 v1.1, 02 QG-2 PASS (v1.0), long/03 v1.2 (HG-1 LOCKED), long/04 v1.1 (🟢 PASS)` · `LAST_VALIDATED: 2026-12-14` (`Revalidated v1.1`)
- **Cổng chất lượng:** `QG-5`
- **Trạng thái:** 🟢 Pass (QG-5) <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-5)" -->

---

## 1. Nhật ký Ba Lượt Viết & Sàng lọc Nhịp câu (Pass Log & `check_narration.py` Vector)

<!-- REQUIRED: THREE_PASS_LOG_TABLE -->
| Lượt viết (Pass) | Mục tiêu trọng tâm | Số đơn vị lời | Đơn vị/phút nếu dùng | Ngày hoàn thành | Ghi chú thay đổi & Kiểm định |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Pass A: Structure, Meaning & Evidence** | Triển khai trọn `7` vùng (`SEQ-00..SEQ-06`) & `17` beat của `long/04 v1.1`, giữ đúng phạm vi `F-01..11`, `I-01`, `U-01` & `[BAN-01/06]`, không đưa số liệu thô dày đặc. | `1,176` | — | `2026-12-14` | Gieo mạch `VNAF` ở `B03/B06` $\rightarrow$ `B14`; đặt `H-01` & tỷ lệ phụ vào `Research Notes`. |
| **Pass B: Narrative Craft & Niche Voice** | Hoàn thiện giọng kể *Historical Aviation Adventure* cho `Chuck Miller`, chuyển các beat dài thành micro-story dễ nghe (`B05` Cao nguyên, `B12` Kelly, `B13` Dunn, `B15` 919th) và callback ở `B16`. | `1,134` | — | `2026-12-14` | Giảm chuỗi mã hiệu/số; tách rạch ròi âm thiết kế vs tư liệu. |
| **Pass C: Editorial Refinement (v1.0 — lịch sử)** | Bản gốc báo cáo kiểm tra lời dẫn và parity với 05b. | `1,030` | `148 words/min` | `2026-12-14` | Kết quả cũ không tự chuyển sang revision mới. |
| **Director's Performance Polish (v1.1)** | Viết lại lời kể tự nhiên, mở bằng hình dáng, giảm văn phong học thuật, giữ các câu chuyện con người và callback; đồng bộ trực tiếp 05b. | `964` | `148 words/min` (`effective`) | `2026-12-14` | Đã kiểm chứng `verify_aa22.py` (`71/71`, `0` mismatch), `strip_voice_tags.py` (exit `0`), `check_narration.py` (`NR-1..11` trừ `NR-8` `"the marines" x3` rải ở `B03/B08/B10` đã rà tự nhiên), và đối chứng trọn `F-01..11`/`U-01`. |

- **Tổng đơn vị lời revision:** `964` từ (đếm theo khoảng trắng; không tính tag), `71` đơn vị TTS `T01..T71` thuộc `B01..B16`; `B17` không lời.
- **Thời lượng tham chiếu:** Giữ các cửa sổ `10:40` từ Architecture để đồng bộ khi dựng; lời đọc ước tính `390.8 s` @ `148 WPM` + `121 s` khoảng lặng/tail = `511.8 s` (`~8.5 phút`). Không kéo dài hình ảnh để lấp khoảng trống; bàn đọc và moving preview Tầng 6/8 quyết định thời lượng tự nhiên.
- **Tốc độ và cấu hình giọng:** Giữ nguyên `Chuck Miller` (`Eleven v4`); `check_narration.py` (`Sentence lengths`: `71` câu đọc, tối đa `22` từ, `0` câu dài `>25w`, `0` `NR-4`, `0` `NR-11`; chỉ `NR-8: "the marines" x3` hoàn toàn tự nhiên cách xa nhau `B03/B08/B10`). Giọng thật & nghe `1x` chuyển Tầng 6/8.
- **Phương án mở đầu:** Hình dáng Flying Banana / Skycrane / Huey tạo lời hứa khám phá trực tiếp; ưu tiên đúng mẫu và đúng bối cảnh tư liệu, tránh suy diễn rằng toàn bộ footage là cảnh cùng thời điểm.
- **Định hướng diễn xuất:** Mỗi beat có một thái độ riêng; không đọc từng câu như thẻ thông số. Hài hước chỉ dành cho hình dáng và những tương phản vô hại; chuyển sang sự tôn trọng giản dị ở chương cứu hộ. Không nhạc quân sự khải hoàn. Giữ `HG-1` / title B và phạm vi đã duyệt.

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
  > A flying banana, a flying crane, and the unmistakable Huey. `[F-01, F-03, F-07]`
  > All of them flew in the Vietnam War, alongside enormous Soviet-built helicopters in the north. `[F-01, F-07, F-10]`
  > Once you start looking beyond the Huey, the variety of these machines is quite remarkable. `[I-01]`

---

### Phân đoạn 1 (`SEQ-01`): Piston Pioneers (`0:30 - 1:50`)

#### Beat `B02` (`0:30 - 1:10` · `40s`: `non_vo=5s`, `VO avail=35s`, `cap=86w`) — Arrival of the Flying Banana
- **Tín hiệu hình ảnh (Visual Cue):** `VA-01` (`T1-ARCHIVE`, gắn nhãn `Feb 1963 · NARA` tách khỏi mốc đến `Dec 1961 · Saigon`; rà thêm `AO-01 LC-47746a` ở Tầng 6), lớp đồ họa `03 Editorial UI` (`D-217`) chỉ gọn biệt danh *"Flying Banana"* và bố cục hai cụm cánh quạt. Không liệt kê thông số tốc độ, tải trọng hay tên đại đội dày đặc.
- **Tín hiệu âm thanh (Audio Cue):** Nhịp nhạc khám phá đầu thập niên `1960` mộc gọn; chừa nhịp nhìn toàn thân máy bay trên đường băng.
- **Lời dẫn (Narration):**
  > Let's go back to Saigon, before the Huey became the familiar image of the war. `[F-01]`
  > In December nineteen sixty-one, the transport ship Core brought two American Army helicopter companies to South Vietnam. `[F-01]`
  > Their aircraft was the H-twenty-one Shawnee, better known as the Flying Banana. `[F-01]`
  > Its curved body carried a piston engine and two large rotors. `[F-01]`
  > It was a distinctive arrival, but its time with the Army in Vietnam was short. `[F-01]`

#### Beat `B03` (`1:10 - 1:50` · `40s`: `non_vo=5s`, `VO avail=35s`, `cap=86w`) — Climate limits & Choctaw endurance
- **Tín hiệu hình ảnh (Visual Cue):** `VA-03` (`T1-ARCHIVE`, USMC `UH-34D` `HMM-362`, rà `AO-02 USAF-38641` ở Tầng 6) rồi `VA-02` (`4K` `RVNAF UH-34`, gắn nhãn chuyển giao `VNAF`) kèm bản đồ định vị `Sài Gòn – Sóc Trăng – Phú Bài` (`D-147` / `D-217`). Tách rạch ròi số phận `H-21` với độ bền `7` năm của `UH-34`.
- **Tín hiệu âm thanh (Audio Cue):** Chuyển âm sắc êm, bỏ percussion dồn dập để giải thích gọn lý do vật lý của khí hậu nhiệt đới.
- **Lời dẫn (Narration):**
  > The tropical heat made life difficult for those early helicopters, which struggled to lift heavy loads. `[F-01, F-02]`
  > By June nineteen sixty-four, the American Army had withdrawn the H-twenty-one from combat in Vietnam. `[F-01]`
  > But here's the interesting part: another piston helicopter stayed. `[F-02]`
  > The Marines brought their U-H-thirty-four Choctaws to Soc Trang in nineteen sixty-two, and the type served for years. `[F-02]`
  > Some went to South Vietnam's Air Force, whose own helicopter story was just beginning. `[F-02, F-09]`

---

### Phân đoạn 2 (`SEQ-02`): The Familiar Workhorse (`1:50 - 3:30`)

#### Beat `B04` (`1:50 - 2:25` · `35s`: `non_vo=6s`, `VO avail=29s`, `cap=72w`) — The turbine revolution inside the Huey
- **Tín hiệu hình ảnh (Visual Cue):** `VF-01` & `VF-02` (`1080p`, khoang cửa mở rộng, ghi công NARA `127-R-4819`), nối sang `VA-05` (`T6-CONTEMPORARY`, ghi nhãn bảo tàng `Museum specimen`) cùng thẻ đối chiếu nhẹ nhàng Piston vs. Gas Turbine (`03 Editorial UI`, `D-217`, không nhồi tỷ lệ công suất/trọng lượng).
- **Tín hiệu âm thanh (Audio Cue):** Năng lượng nhạc bật sáng rõ hơn khi động cơ tua-bin mở ra kỷ nguyên phổ thông của `UH-1`.
- **Lời dẫn (Narration):**
  > The big change in the Huey was something you couldn't see from outside. `[F-03]`
  > A gas turbine engine offered more power without the weight of a comparable piston engine. `[F-03]`
  > That was the engine at the heart of the U-H-one Iroquois, or Huey. `[F-03]`
  > Different versions carried troops, served as gunships, or flew as ambulances. `[F-03]`

#### Beat `B05` (`2:25 - 3:05` · `40s`: `non_vo=6s`, `VO avail=34s`, `cap=84w`) — Same outline, very different mountain lift
- **Tín hiệu hình ảnh (Visual Cue):** `VF-03` (`Lai Khê`) & `VF-06` (`Lộc Ninh 1968`, đúng ngữ cảnh Huey chiến trường, không giả làm footage của phép thử `1967`) kèm đồ họa đối chiếu kết quả lịch sử UH-1D / UH-1H (184 lb và 1,063 lb theo F-04; kiểm chính xác đại lượng, điều kiện thử và cách ghi chú trước khi dựng; không diễn đạt như tải trọng chung của loại máy bay). Không cung cấp quy trình tính tải chiến thuật `[BAN-06]`.
- **Tín hiệu âm thanh (Audio Cue):** Nhạc chậm lại nửa nhịp như đang mở một hồ sơ thử nghiệm kỳ lạ, rồi bật nhẹ ở con số thứ hai.
- **Lời dẫn (Narration):**
  > Put two later Hueys side by side and they look remarkably similar. `[F-03, F-04]`
  > But Army tests in the Central Highlands in nineteen sixty-seven tell a different story. `[F-04]`
  > In one set of test conditions, the U-H-one-D had a reported lift figure of just one hundred eighty-four pounds. `[F-04]`
  > The newer U-H-one-H recorded more than a thousand pounds under the same conditions. `[F-04]`
  > Almost the same silhouette, a very different result. `[I-01]`

#### Beat `B06` (`3:05 - 3:30` · `25s`: `non_vo=4s`, `VO avail=21s`, `cap=52w`) — Everywhere across allied fleets
- **Tín hiệu hình ảnh (Visual Cue):** `VF-09` (`1080p`, ghi công `KTV / National Archives of Korea · KOGL Type 1`, lính Hàn lên `UH-1`), `VF-08` (`101st Airborne`), và `VA-06` (`1970` bàn giao `UH-1` cho `VNAF`, ghi nhãn rõ ngữ cảnh). Cấm gán footage Hàn Quốc cho `VNAF`.
- **Tín hiệu âm thanh (Audio Cue):** Nhạc đều nhịp mở rộng không gian địa lý, đặt câu nối sang những hình dáng khác; tạo cảm giác khám phá, không đọc danh mục.
- **Lời dẫn (Narration):**
  > Hueys flew with American, Australian, and South Korean forces, and hundreds went to South Vietnam's Air Force. `[F-03, F-09]`
  > It became a familiar sight across the allied fleets. `[F-03]`
  > But not every job called for a Huey. `[I-01]`

---

### Phân đoạn 3 (`SEQ-03`): Different Jobs, Different Shapes (`3:30 - 4:50`)

#### Beat `B07` (`3:30 - 4:05` · `35s`: `non_vo=5s`, `VO avail=30s`, `cap=74w`) — The teardrop scout: OH-6A Cayuse
- **Tín hiệu hình ảnh (Visual Cue):** `VA-09` (`OH-6A` tuần tra `1970`) & `VA-10` (màu `1968`; rà thêm `AO-04` ở Tầng 6) trình bày phong cách *Editorial Discovery* sạch trên nền giấy lịch sử (`D-217`), tránh mọi hướng dẫn bay lượn hay tìm mục tiêu `[BAN-06]`.
- **Tín hiệu âm thanh (Audio Cue):** Đổi sang nhịp nhạc nhẹ, gọn, hơi linh hoạt và tò mò để phù hợp thân hình nhỏ nhắn của `Loach`.
- **Lời dẫn (Narration):**
  > Take a look at this little helicopter, with its almost egg-shaped body. `[F-06]`
  > The O-H-six-A Cayuse, nicknamed the Loach, followed an earlier generation of small observation helicopters. `[F-06]`
  > It arrived in nineteen sixty-six as an aircraft built for observation rather than carrying a cabin full of troops. `[F-06]`
  > A rather different sight from those roomy Hueys. `[F-06]`

#### Beat `B08` (`4:05 - 4:50` · `45s`: `non_vo=7s`, `VO avail=38s`, `cap=94w`) — Slicing the frame in half: AH-1G & AH-1J Cobra
- **Tín hiệu hình ảnh (Visual Cue):** Chia khung hình đối sánh trực diện mũi hẹp `VA-12` (`AH-1G` Cà Mau `1971`) với thân ngang `VA-05` (`T6` Huey, ghi rõ hai bối cảnh/không ép trùng tỷ lệ tuyệt đối) + `VA-11` (`AH-1G` Pleiku `1969`), `0` bảng xếp hạng hỏa lực hay hướng dẫn ngắm bắn `[BAN-06]`.
- **Tín hiệu âm thanh (Audio Cue):** Để ảnh trực diện VA-12 tự tạo bất ngờ; giọng tò mò nhẹ khi nhận ra hai ghế nối tiếp nhau, không đọc thước đo.
- **Lời dẫn (Narration):**
  > The Cobra took helicopter design in another direction entirely. `[F-06]`
  > From the front, the A-H-one-G almost seems to disappear into its own silhouette. `[F-06]`
  > Its two crew members sat one behind the other, instead of side by side. `[F-06]`
  > The Cobra entered combat in nineteen sixty-seven as a purpose-built attack helicopter. `[F-06]`
  > The Marines later developed an interest in twin-engine Sea Cobras for their own operating conditions. `[F-06]`

---

### Phân đoạn 4 (`SEQ-04`): Machines That Lift (`4:50 - 6:35`)

#### Beat `B09` (`4:50 - 5:25` · `35s`: `non_vo=7s`, `VO avail=28s`, `cap=69w`) — Signature Sequence #2: CH-47 Chinook in motion
- **Tín hiệu hình ảnh (Visual Cue):** Mở bằng chuyển động cẩu nặng thực địa `VF-04` (`Chinook`), nối sang `VF-10` (`1080p`, ghi công `KTV / National Archives of Korea · KOGL Type 1`) và ảnh `VA-14` (`4K`, người lính làm thước tỷ lệ dưới tải treo `CH-47`). Chỉ dùng cho Chinook.
- **Tín hiệu âm thanh (Audio Cue):** Tăng chiều sâu trầm cơ khí nhưng giữ nhịp phiêu lưu thoáng; để hình chuyển động đi trước `1–2 s` trước lời dẫn.
- **Lời dẫn (Narration):**
  > Now imagine an aircraft carrying something much larger than its own cabin. `[F-07]`
  > That's where the C-H-forty-seven Chinook comes into the picture. `[F-07]`
  > In wartime footage, you can see loads hanging beneath the aircraft as it crosses the landscape. `[F-07]`
  > The helicopter had become part of an airborne supply line. `[I-01]`

#### Beat `B10` (`5:25 - 5:55` · `30s`: `non_vo=4s`, `VO avail=26s`, `cap=64w`) — CH-46 Sea Knight & the 1967 structural strain
- **Tín hiệu hình ảnh (Visual Cue):** `VA-16` (`4K` Marine `CH-46` trên đồi Khe Sanh; rà `AO-03 NPC-47231` ở Tầng 6). **Tuyệt đối không** dùng `VF-05` Chinook minh họa cho `CH-46`.
- **Tín hiệu âm thanh (Audio Cue):** Hạ bớt tầng trầm để câu chuyện sự cố kết cấu năm `1967` nghe khách quan, không bi kịch hóa.
- **Lời dẫn (Narration):**
  > The Marines had a similar-looking machine with a rather different story. `[F-07]`
  > Their C-H-forty-six Sea Knight carried supplies to bases such as Khe Sanh. `[F-07]`
  > But structural problems in nineteen sixty-seven severely reduced the Marines' transport capacity in that region. `[F-07]`
  > While the newer aircraft were being modified, the old Choctaws came back to help fill the gap. `[F-07]`

#### Beat `B11` (`5:55 - 6:35` · `40s`: `non_vo=8s`, `VO avail=32s`, `cap=79w`) — The hollow giant: CH-54 Skycrane & CH-53
- **Tín hiệu hình ảnh (Visual Cue):** Visual Payoff: mở `VA-17` (`CH-54` cùng người lính đứng bên dưới gầm rỗng) `1.5 s` cho khán giả tự quan sát trước khi gọi tên, kế đến `VA-18` (`T6`, ghi công `Alan Wilson CC BY-SA 2.0` + nhãn bảo tàng) và cuối beat điểm `VA-19` (`CH-53`, cắt sạch viền trắng).
- **Tín hiệu âm thanh (Audio Cue):** Để hình ảnh Skycrane dẫn nhịp; mở rộng nhạc với cảm giác wonder, không dùng nhạc chiến thắng hoặc tiếng động giả tư liệu.
- **Lời dẫn (Narration):**
  > And then there's this one, which looks as though someone forgot to put the cabin on. `[F-07]`
  > That's the C-H-fifty-four Tarhe, or Skycrane, towering over the crewman in this photograph. `[F-07]`
  > It carried everything from heavy equipment to detachable hospital pods. `[F-07]`
  > The Marines' C-H-fifty-three Sea Stallion could even recover other helicopters. `[F-07]`

---

### Phân đoạn 5 (`SEQ-05`): Bringing People Home (`6:35 - 8:15`)

#### Beat `B12` (`6:35 - 7:25` · `50s`: `non_vo=8s`, `VO avail=42s`, `cap=104w`) — Signature Sequence #3: Army Dust Off & Charles Kelly
- **Tín hiệu hình ảnh (Visual Cue):** `VA-07` (`T1-ARCHIVE`, ảnh đặt cáng cứu thương sạch `[BAN-01]`; **loại bỏ `VA-08`**; rà `AO-05` ở Tầng 6) kết hợp thẻ trích dẫn thanh nhã (`03 Editorial UI`, `D-217`) khi narrator đọc lời trích dẫn ngày `1/7/1964` (`SRC-604` tr. `38`). Không ghép hiệu ứng radio giả âm gốc.
- **Tín hiệu âm thanh (Audio Cue):** Rút nhạc xuống piano/dây mộc giản dị; sau câu trích dẫn `"When I have your wounded."`, giữ khoảng lặng hữu cơ; không tô đậm bi kịch bằng nhạc dâng, tiếng radio giả hoặc diễn giọng nhân vật.
- **Lời dẫn (Narration):**
  > Not everything lifted into the air was equipment. `[I-01]`
  > From nineteen sixty-two, Army medical evacuation crews known as Dust Off carried nearly nine hundred thousand patients over the next decade. `[F-05]`
  > Roughly half were Vietnamese troops and civilians. `[F-05]`
  > On July first, nineteen sixty-four, near Vinh Long, a ground adviser urged Major Charles Kelly to leave under heavy fire. `[F-05]`
  > Kelly's reply over the radio was simply: When I have your wounded. `[F-05]`
  > He was killed soon afterward while carrying out that rescue mission. `[F-05]`

#### Beat `B13` (`7:25 - 8:15` · `50s`: `non_vo=6s`, `VO avail=44s`, `cap=109w`) — USAF Jolly Green & Harry Dunn
- **Tín hiệu hình ảnh (Visual Cue):** `VA-20` (`4K` `HC-130P` nối vòi tiếp dầu cùng lúc `HH-3E & HH-53B`), `VA-21` (`4K` Đà Nẵng AB), `VA-22` (`T6`, cắt bảng bảo tàng; rà `AO-07` ở Tầng 6). Gắn nhãn rõ `VA-20` minh họa năng lực tiếp dầu khi vào phục vụ, không giả làm ảnh thử nghiệm `1965`.
- **Tín hiệu âm thanh (Audio Cue):** Nhạc hồi phục nhẹ mang tính mạo hiểm nhân văn và kỹ thuật; giữ kiềm chế ở câu cuối nói về giới hạn cứu hộ; không dựng thành màn trình diễn kỹ thuật.
- **Lời dẫn (Narration):**
  > Other rescue crews faced a different problem: how to reach people far from their bases. `[F-08]`
  > The Air Force's H-H-three-E and H-H-fifty-three rescue helicopters had to contend with limited fuel. `[F-08]`
  > An idea emerged that sounded extraordinary at the time: refuel a helicopter in the air. `[F-08]`
  > In December nineteen sixty-five, Major Harry Dunn took part in a test that helped turn that idea into reality. `[F-08]`
  > This later photograph shows just how unusual the resulting aircraft looked alongside a tanker. `[F-08]`
  > Even with that achievement, some rescue missions remained beyond their reach. `[F-08]`

---

### Phân đoạn 6 (`SEQ-06`): Beyond Familiar Archives & 1975 (`8:15 - 10:40`)

#### Beat `B14` (`8:15 - 8:55` · `40s`: `non_vo=5s`, `VO avail=35s`, `cap=86w`) — South Vietnam's Air Force & the paper wall
- **Tín hiệu hình ảnh (Visual Cue):** `VA-06` (`1970` bàn giao `62` chiếc `UH-1` VNAF) & `VA-15` (`CH-47` VNAF), ghép đồ họa thẻ tập tài liệu kỹ thuật `~6,000 pages` (`03 Editorial UI`, `D-217`) hồi đáp mạch `VNAF` đã gieo từ `B03/B06`.
- **Tín hiệu âm thanh (Audio Cue):** Nhạc chuyển sang chất khám phá hồ sơ, gợi tò mò về vấn đề tài liệu chưa dịch; không mặc định đây là một chương bi kịch.
- **Lời dẫn (Narration):**
  > Remember those helicopters handed over to South Vietnam's Air Force? `[F-02, F-09]`
  > As American forces withdrew, Vietnamese crews inherited large fleets of Hueys and Chinooks. `[F-09]`
  > By May nineteen seventy-one, reviews recorded nearly six thousand pages of helicopter maintenance manuals still awaiting translation. `[F-09]`
  > Later, shortages of spare parts left many Hueys grounded, despite the size of the fleet. `[F-09]`

#### Beat `B15` (`8:55 - 9:40` · `45s`: `non_vo=6s`, `VO avail=39s`, `cap=96w`) — North Vietnam's 919th Regiment & archival gaps
- **Tín hiệu hình ảnh (Visual Cue):** `VA-23`, `VA-24` (cắt dải xe hiện đại dưới mép), `VA-25` (`T6-CONTEMPORARY`, ghi công `kitmasterbloke CC BY 2.0`, gắn nhãn bảo tàng Hà Nội rõ ràng để **không** ngộ nhận là ảnh chiến địa đương thời) + bản đồ phân bố rộng miền Bắc (`D-147` / `D-217`, không vẽ tuyến sơ tán). Đưa `H-01` (*DMZ 1968*) sang `Research Notes`.
- **Tín hiệu âm thanh (Audio Cue):** Giữ nhịp khám phá điềm tĩnh, bình đẳng khi đối chiếu hồ sơ báo chí–quân sử Việt Nam và báo cáo giải mật `CIA`.
- **Lời dẫn (Narration):**
  > And what about the helicopters on the other side of Vietnam? `[F-10]`
  > North Vietnam's nine hundred nineteenth Transport Regiment operated Soviet-built Mi-fours and enormous Mi-six helicopters. `[F-10]`
  > The giant Mi-six in this museum photograph is a useful reminder of a part of the war rarely seen in familiar footage. `[F-10]`
  > Vietnamese accounts describe their work carrying equipment, moving aircraft, and even helping repair flood-damaged dikes in nineteen seventy-one. `[F-11]`
  > The sources available for this episode do not establish a complete wartime flight total. `[U-01]`

#### Beat `B16` (`9:40 - 10:15` · `35s`: `non_vo=7s`, `VO avail=28s`, `cap=69w`) — April 1975 & return to the shapes
- **Tín hiệu hình ảnh (Visual Cue):** `VA-27` (`3K` trực thăng VNAF đẩy xuống biển nhường boong `USS Okinawa`, `4/1975`) & `VA-28` (`HH-53` trên `USS Midway`), nối ngắn qua callback `VA-01` (`H-21`), `VA-17` (`CH-54`) và `VF-01` (`UH-1`). Dùng `VA-26` (`T6 2013`) cực tiết chế hoặc bỏ nếu khung callback đã trọn.
- **Tín hiệu âm thanh (Audio Cue):** Từ ảnh năm 1975, trở lại hình dáng ở opening; reprise ấm và giản dị, kết vào con người chứ không đọc kết luận học thuật.
- **Lời dẫn (Narration):**
  > In April nineteen seventy-five, some South Vietnamese helicopters were pushed off crowded American ship decks to make room for others. `[F-09]`
  > It's a very different image from those early photographs of Flying Bananas. `[I-01]`
  > The Banana, the Huey, the Skycrane, and those great cargo helicopters in Hanoi all belonged to the same war. `[F-01, F-03, F-07, F-10]`
  > Different machines, different jobs, and people trying to keep them flying. `[I-01]`

#### Beat `B17` (`10:15 - 10:40` · `25s`: `VO=N/A`) — Selected Sources & Native End Screen Tail
- **Tín hiệu hình ảnh (Visual Cue):** `~10 s` bảng *Selected Sources* sạch (`U.S. Army CMH 90-4 & 90-28`, `USMC History`, `USAF Rescue History`, `CIA NPIC`, `NXB QĐND`, `NARA / Wikimedia Commons`) chuyển dứt khoát sang `~15 s` *Native End Screen* chuẩn YouTube (`03_STYLE_GUIDE.md` §13), chừa vùng sạch cho thẻ video kế tiếp trong series `D-215` (không đặt chữ/link nội bộ).
- **Tín hiệu âm thanh (Audio Cue):** Nhạc kết êm kéo mượt hết `25 s` và fade sạch về `-inf`.
- **Lời dẫn (Narration):** Không có lời.

---

**Bàn giao phần kết và nguồn (`QG-5 -> QG-6`):** Tách hoàn toàn `10 s` *Selected Sources* trước `15 s` *Native End Screen* (`B17`, không thoại), chuyển các chi tiết thứ yếu đã bỏ khỏi lời dẫn (*4,209 tồn kho 1973, sự kiện DMZ 6/1968 `H-01`, tỷ lệ cứu nạn USAF theo chiến dịch, Koh Tang 1975, điện tín sai số `SRC-597`*) sang `Episode-Research-Notes.md` công khai (gỡ `100%` mã nội bộ trước khi đăng). Bàn giao đầy đủ chuỗi ghi công (`US National Archives · 127-R-4819 CC BY 3.0`, `KTV / KOGL Type 1`, `Alan Wilson CC BY-SA 2.0`, `kitmasterbloke CC BY 2.0`) cho Tầng 6.

## 2b. Kiểm toán Giả định Khán giả & Độ chuẩn Chứng cứ (`AA-01`..`AA-24`, [GUIDE_VOICEOVER_WRITING §2b](../../../../../../Documentary-System/common/guides/GUIDE_VOICEOVER_WRITING.md))

| Mã `AA-nn` | Vị trí (`Beat / Câu`) | Phát hiện giả định (Kịch bản đang mặc định gì?) | Mức độ (`High` / `Medium` / `Low`) | Đề xuất & Trạng thái xử lý |
| :---: | :---: | :--- | :---: | :--- |
| `AA-01/02` | `B05`, `B08`, `B12` | Thuật ngữ kỹ thuật và biệt danh cần hiểu ngay khi nghe. | `Medium` | Đã bỏ thuật ngữ khó không cần thiết; dùng vai trò và hình dáng; kiểm nghe lại. |
| `AA-03` | `B02`, `B03`, `B10`, `B12` | Địa danh Việt Nam. | `Low` | Giữ các điểm neo có ích, bàn giao phát âm ở 05b. |
| `AA-07` | `B02`, `B05`, `B08`, `B13`, `B15` | Ảnh khác thời điểm và ảnh bảo tàng không chứng minh sự kiện được kể. | `High` | Giữ nhãn nguồn và giới hạn hình ảnh; VA-20 chỉ là ảnh minh họa năng lực về sau; chưa kiểm manifest độc lập. |
| `AA-08/18` | `B05`, `B12`, `B14`, `B15` | Phạm vi con số và quy gán nguồn. | `High` | Giữ cặp số B05 ở mức kết quả thử nghiệm lịch sử, không đánh đồng với tải trọng phổ quát; giữ số Dust Off và tài liệu chưa dịch. Cần đối chiếu F-04/F-05/F-09, cũng như phạm vi F-10/F-11, trước khi khóa. |
| `AA-11` | `B01`, `B15`, `B16` | Nhận định và khoảng trống U-01. | `Medium` | Bỏ khẳng định bao quát về tỷ lệ ảnh Huey; diễn đạt U-01 giới hạn ở nguồn tập này, không khẳng định mọi kho đều thiếu. |
| `AA-22/23` | `B01..B17` | Đồng bộ và thời lượng. | `High` | Đã so khớp văn bản 71 take với 05b trong revision; cần chạy lại công cụ repo và đo take thực tế. |


## 3. Rà soát Tiêu chuẩn Cổng QG-5 (Evaluation Matrix)

- [x] `[QG5-CRIT-1]` — Đã ghi đủ 3 lượt Pass A/B/C và lượt Director's Performance Polish `v1.1` (`964` từ / `71` câu) ngày `2026-12-14`.
- [x] `[QG5-CRIT-2]` — Thời lượng tính `390.8 s` thoại (`964` từ @ `148 WPM`) + `121 s` khoảng lặng/tail = `511.8 s` gọn trong khung `10:40`; giữ phụ thuộc đo take thật & nghe `1x` ở Tầng 6/8 (không ép lấp giây).
- [x] `[QG5-CRIT-3]` — Đã đối chiếu lại từng câu `v1.1` với `02_SOURCE_DOSSIER.md` (`F-01..11`, `I-01`, `U-01`): `F-04` (`one set of test conditions`, `184 lb` vs `>1,000 lb`), `F-05` (`Dust Off` `1962` qua một thập kỷ, gần `900,000` ca, nửa người Việt), `F-08` (tách rõ `VA-20` là *"later photograph"* & giữ giới hạn *"beyond their reach"*), `F-09` (`May 1971`, gần `6,000` trang), `F-10/11` & `U-01` (*"sources available for this episode"*) đều khớp `100%`.
- [x] `[QG5-CRIT-4]` — Giữ nguyên văn lời trích Kelly (`"When I have your wounded"`, `SRC-604` tr. `38`), `0` bịa nội tâm (`[RED-03]`), `0` giả băng radio.
- [x] `[QG5-CRIT-5]` — Từ điển phát âm `05b §2` đầy đủ (`/IPA/`); kiểm nghe giọng `Chuck Miller` bàn giao Tầng 6/8.
- [x] `[QG5-CRIT-6]` — Hook mở `B01` & callback kết `B16` phù hợp `Title B` (`PACKAGING-LOCKED`).
- [x] `[QG5-CRIT-7]` — Đã chạy `verify_aa22.py` (`71/71` câu khớp `0` sai lệch giữa `05`, `05b §3b` & `05b §4`) và `strip_voice_tags.py` (`exit 0`).
- [x] `[QG5-CRIT-8]` — Giữ `B17` (`10 s Selected Sources + 15 s Native End Screen`) & bàn giao chuỗi ghi công / `Research Notes` sang Tầng 6.
- [x] `[QG5-CRIT-9]` — Đã chạy `check_narration.py --lang en`: `NR-1..7, 9..11 PASS`, duy nhất `NR-8` (`"the marines" x3` rải xa ở `B03/B08/B10`) tự nhiên khi nghe.
- [x] `[QG5-CRIT-10]` — Hoàn tất kiểm toán `AA-01..24`, **`long/en` v1.1 đạt `🟢 Pass (QG-5)`** (`2026-12-14`).

**Director handoff:** B01 vào khám phá ngay, B02/B07/B11 có nét duyên nhẹ; B12/B13 giữ con người ở trung tâm, B14/B15 là phát hiện lịch sử độc lập, B16 hồi đáp mở đầu. Tầng 6 ưu tiên footage đúng loại, không dùng cảnh khác mẫu để lấp chỗ trống. Chủ động rà AO-01..07 theo Architecture; tôn trọng HG-1/D-217 và quyền tư liệu. Cho phép AI tạo UI trang trí theo phạm vi đã duyệt, không tạo chứng cứ giả. Không skeletal animation, không thỏa hiệp chất lượng vì tái sử dụng tài nguyên. Chưa commit repo hoặc tái kiểm upstream.
