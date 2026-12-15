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
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.3` · `UPSTREAM_VERSIONS: 01 v1.1, 02 QG-2 PASS (v1.0), long/03 v1.2 (HG-1 LOCKED), long/04 v1.1 (🟢 PASS)` · `LAST_VALIDATED: 2026-12-15` *(v1.3 Modern Wit & Visual Comedy Pass đồng bộ từ `05b_VOICE_PRODUCTION.md v1.3`; `23/71` câu cập nhật)*
- **Cổng chất lượng:** `QG-5`
- **Trạng thái:** 🟡 Draft *(v1.3 đồng bộ `23/71` T-ID từ `05b v1.3` & gen đủ `71/71` MP3 `eleven_v4`; chờ Owner duyệt QC review trước render final)* <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-5)" -->

---

## 1. Nhật ký Ba Lượt Viết & Sàng lọc Nhịp câu (Pass Log & `check_narration.py` Vector)

<!-- REQUIRED: THREE_PASS_LOG_TABLE -->
| Lượt viết (Pass) | Mục tiêu trọng tâm | Số đơn vị lời | Đơn vị/phút nếu dùng | Ngày hoàn thành | Ghi chú thay đổi & Kiểm định |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Pass A: Structure, Meaning & Evidence** | Triển khai trọn `7` vùng (`SEQ-00..SEQ-06`) & `17` beat của `long/04 v1.1`, giữ đúng phạm vi `F-01..11`, `I-01`, `U-01` & `[BAN-01/06]`, không đưa số liệu thô dày đặc. | `1,176` | — | `2026-12-14` | Gieo mạch `VNAF` ở `B03/B06` $\rightarrow$ `B14`; đặt `H-01` & tỷ lệ phụ vào `Research Notes`. |
| **Pass B: Narrative Craft & Niche Voice** | Hoàn thiện giọng kể *Historical Aviation Adventure* cho `Chuck Miller`, chuyển các beat dài thành micro-story dễ nghe (`B05` Cao nguyên, `B12` Kelly, `B13` Dunn, `B15` 919th) và callback ở `B16`. | `1,134` | — | `2026-12-14` | Giảm chuỗi mã hiệu/số; tách rạch ròi âm thiết kế vs tư liệu. |
| **Pass C: Editorial Refinement (v1.0 — lịch sử)** | Bản gốc báo cáo kiểm tra lời dẫn và parity với 05b. | `1,030` | `148 words/min` | `2026-12-14` | Kết quả cũ không tự chuyển sang revision mới. |
| **Director's Performance Polish (v1.1 — lịch sử)** | Viết lại lời kể tự nhiên, mở bằng hình dáng, giảm văn phong học thuật, giữ các câu chuyện con người và callback; đồng bộ trực tiếp 05b. | `964` | `148 words/min` (`effective`) | `2026-12-14` | Đã kiểm chứng `verify_aa22.py` (`71/71`, `0` mismatch), `strip_voice_tags.py` (exit `0`), `check_narration.py` (`NR-1..11` trừ `NR-8` `"the marines" x3` rải ở `B03/B08/B10` đã rà tự nhiên), và đối chứng trọn `F-01..11`/`U-01`. |
| **Pass C bổ sung — Narrative Flow & Expressive Performance (v1.2 — lịch sử)** | Viết lại wording, semantic bridges, phản ứng tự nhiên, dry wit và phương án C; giữ mã T-ID và chứng cứ. | `1044` | `156.1 words/min` (`401.36 s` đo) | `2026-12-14` | Baseline `v1.2` trước vòng sửa `v1.3`. |
| **Pass D — Modern Wit & Visual Comedy Pass (v1.3)** | Gọt `23/71` câu (`T02, T04, T07, T11, T14, T18, T22, T25, T26, T29, T30, T31, T35, T37, T38, T39, T42, T43, T45, T59, T63, T65, T67`) theo nhịp setup → payoff, hiện đại hóa ẩn dụ kỹ thuật, giữ nghiêm trang tuyệt đối ở `B12–B14, B16` và nguyên mọi mã chứng cứ `[F-n]/[I-n]/[U-n]`. | `1013` (bảng §3b `05b`) | `154.0 words/min` (`394.64 s` đo `ffprobe`) | `2026-12-15` | Đã sync `05_SCRIPT v1.3` ↔ `05b v1.3` (`71/71`), gen lại `23/71` MP3 (`Flow oFYloOWSilGLXkXoeYTO`), dựng timeline `Natural Runtime`. |

- **Tổng đơn vị lời revision:** `1013` từ theo bảng đọc sạch `§3b` (`05b v1.3`), `71` đơn vị TTS; `23/71` đơn vị đổi wording so với `v1.2` (`48/71` giữ nguyên). Không tính evidence tags và Performance Cue.
- **Thời lượng đo thực (`AA-23`):** **`394.88 s`** lời đo `ffprobe` trên trọn `71/71` MP3 (`154.0 WPM` đối chiếu `1,013` từ `05b v1.3`), trong `519 s` cửa sổ VO tham chiếu. Không retime giọng, không kéo hình/nhạc để đủ giây.
- **Cấu hình voice:** Giữ Chuck Miller / Eleven v4, các thông số đã duyệt trong 05b và một đơn vị TTS riêng theo D-212. Không thay engine, preset hay phương pháp gen. Câu có ellipsis là một đơn vị diễn xuất, không tự tách T-ID.
- **Narrative direction:** Natural Amused Storyteller / Witty Historical Companion. Lời tự nhiên trước tag; nối câu bằng ý nghĩa, phản ứng, tương phản, callback. Hóm nhẹ từ hình dáng và nickname, không pha trò về nạn nhân, thương vong, cứu hộ hoặc khó khăn con người.
- **Phương án C:** Performance Cue nằm ngoài lời dẫn; thử `[chuckles]` trong audition riêng với cùng wording, so với take không cười. Chỉ dùng tag trong 05b production sau khi được nghe duyệt và allowlist/validator chấp nhận; nếu không, dùng nét amused theo tag hợp lệ. Không nhúng tag vào narration hoặc phụ đề. Không ép quota tiếng cười.
- **Cold read / expressive read:** Đọc liền toàn bộ narration không nhìn mã beat hay evidence; kiểm câu nối, ý dẫn–đáp, khả năng diễn xuất; sau đó nghe nguyên beat khi có take. Không dùng kết quả kỹ thuật thay cho chất lượng kể chuyện.
- **Phạm vi:** Giữ nguyên title đã khóa, HG-1, beat, evidence tags và phạm vi phi thao tác. Chỉ sửa lời dẫn và chỉ đạo diễn xuất; Visual/Audio Cue giữ như bản nguồn và cần đối chiếu lại với Storyboard hiện hành. Không tự mở lại quyết định upstream.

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
  > No, that's not a shopping list: all three flew in the Vietnam War, and the north had enormous Soviet-built helicopters too. `[F-01, F-07, F-10]`
  > So how did such different machines end up in the same war? `[I-01]`
- **Chỉ đạo diễn xuất (Performance Cue — không đọc):** T01 (curious): ba hình dáng, mỗi vế một phát hiện; T02 (lightly amused): mỉm ở “unlikely lineup”; T03 (intrigued): hỏi như thật sự muốn tìm lời giải, không trailer.

---

### Phân đoạn 1 (`SEQ-01`): Piston Pioneers (`0:30 - 1:50`)

#### Beat `B02` (`0:30 - 1:10` · `40s`: `non_vo=5s`, `VO avail=35s`, `cap=86w`) — Arrival of the Flying Banana
- **Tín hiệu hình ảnh (Visual Cue):** `VA-01` (`T1-ARCHIVE`, gắn nhãn `Feb 1963 · NARA` tách khỏi mốc đến `Dec 1961 · Saigon`; rà thêm `AO-01 LC-47746a` ở Tầng 6), lớp đồ họa `03 Editorial UI` (`D-219`) chỉ gọn biệt danh *"Flying Banana"* và bố cục hai cụm cánh quạt. Không liệt kê thông số tốc độ, tải trọng hay tên đại đội dày đặc.
- **Tín hiệu âm thanh (Audio Cue):** Nhịp nhạc khám phá đầu thập niên `1960` mộc gọn; chừa nhịp nhìn toàn thân máy bay trên đường băng.
- **Lời dẫn (Narration):**
  > Before the Huey became so familiar, the Banana was already in Saigon. `[F-01]`
  > In December nineteen sixty-one, the transport ship Core brought two American Army helicopter companies to South Vietnam. `[F-01]`
  > Their aircraft was the H-twenty-one Shawnee, better known as the Flying Banana. `[F-01]`
  > For once, the nickname needs no explanation: curved body, a rotor at each end, and a piston engine inside. `[F-01]`
  > It certainly had a memorable shape, but its time with the Army in Vietnam was short. `[F-01]`
- **Chỉ đạo diễn xuất (Performance Cue — không đọc):** T04–06 (storytelling): liền dòng suy nghĩ; T07 (lightly amused): nhấn “rather explains the nickname”, thử một tiếng cười nhỏ tự nhiên trước “Well” nếu hợp hình; T08 hạ nhẹ để sang giới hạn lịch sử.

#### Beat `B03` (`1:10 - 1:50` · `40s`: `non_vo=5s`, `VO avail=35s`, `cap=86w`) — Climate limits & Choctaw endurance
- **Tín hiệu hình ảnh (Visual Cue):** `VA-03` (`T1-ARCHIVE`, USMC `UH-34D` `HMM-362`, rà `AO-02 USAF-38641` ở Tầng 6) rồi `VA-02` (`4K` `RVNAF UH-34`, gắn nhãn chuyển giao `VNAF`) kèm bản đồ định vị `Sài Gòn – Sóc Trăng – Phú Bài` (`D-147` / `D-219`). Tách rạch ròi số phận `H-21` với độ bền `7` năm của `UH-34`.
- **Tín hiệu âm thanh (Audio Cue):** Chuyển âm sắc êm, bỏ percussion dồn dập để giải thích gọn lý do vật lý của khí hậu nhiệt đới.
- **Lời dẫn (Narration):**
  > The tropical heat didn't help: those early helicopters struggled to lift heavy loads. `[F-01, F-02]`
  > By June nineteen sixty-four, the American Army had withdrawn the H-twenty-one from combat in Vietnam. `[F-01]`
  > But piston-powered helicopters weren't done with Vietnam just yet. `[F-02]`
  > The Marines brought their U-H-thirty-four Choctaws to Soc Trang in nineteen sixty-two, and the type served for years. `[F-02]`
  > Some even went to South Vietnam's Air Force, a story we'll come back to later. `[F-02, F-09]`
- **Chỉ đạo diễn xuất (Performance Cue — không đọc):** T09–10 (matter-of-fact): không đùa về khó khăn hay tác chiến; T11 (curious): đổi kỳ vọng ở “but”; T13 (warmly): gieo callback cho B14.

---

### Phân đoạn 2 (`SEQ-02`): The Familiar Workhorse (`1:50 - 3:30`)

#### Beat `B04` (`1:50 - 2:25` · `35s`: `non_vo=6s`, `VO avail=29s`, `cap=72w`) — The turbine revolution inside the Huey
- **Tín hiệu hình ảnh (Visual Cue):** `VF-01` & `VF-02` (`1080p`, khoang cửa mở rộng, ghi công NARA `127-R-4819`), nối sang `VA-05` (`T6-CONTEMPORARY`, ghi nhãn bảo tàng `Museum specimen`) cùng thẻ đối chiếu nhẹ nhàng Piston vs. Gas Turbine (`03 Editorial UI`, `D-219`, không nhồi tỷ lệ công suất/trọng lượng).
- **Tín hiệu âm thanh (Audio Cue):** Năng lượng nhạc bật sáng rõ hơn khi động cơ tua-bin mở ra kỷ nguyên phổ thông của `UH-1`.
- **Lời dẫn (Narration):**
  > The Huey's big change, though, was hidden under the skin. `[F-03]`
  > A gas turbine gave it more power without the weight of a comparable piston engine. `[F-03]`
  > That was the engine at the heart of the U-H-one Iroquois, or Huey. `[F-03]`
  > Depending on the version, it could carry troops, serve as a gunship, or fly as an ambulance. `[F-03]`
- **Chỉ đạo diễn xuất (Performance Cue — không đọc):** T14–17 (conversational): nhấn “couldn’t see” rồi giải thích bằng văn nói; chuyển nhịp ở danh sách vai trò, không đọc catalogue.

#### Beat `B05` (`2:25 - 3:05` · `40s`: `non_vo=6s`, `VO avail=34s`, `cap=84w`) — Same outline, very different mountain lift
- **Tín hiệu hình ảnh (Visual Cue):** `VF-03` (`Lai Khê`) & `VF-06` (`Lộc Ninh 1968`, đúng ngữ cảnh Huey chiến trường, không giả làm footage của phép thử `1967`) kèm đồ họa đối chiếu kết quả lịch sử UH-1D / UH-1H (184 lb và 1,063 lb theo F-04; kiểm chính xác đại lượng, điều kiện thử và cách ghi chú trước khi dựng; không diễn đạt như tải trọng chung của loại máy bay). Không cung cấp quy trình tính tải chiến thuật `[BAN-06]`.
- **Tín hiệu âm thanh (Audio Cue):** Nhạc chậm lại nửa nhịp như đang mở một hồ sơ thử nghiệm kỳ lạ, rồi bật nhẹ ở con số thứ hai.
- **Lời dẫn (Narration):**
  > Spot the difference between these two later Hueys — and no, that's not the same picture twice. `[F-03, F-04]`
  > They look remarkably similar, but Army tests in the Central Highlands in nineteen sixty-seven tell a different story. `[F-04]`
  > In one set of test conditions, the U-H-one-D had a reported lift figure of just one hundred eighty-four pounds. `[F-04]`
  > Under those same conditions, the newer U-H-one-H recorded more than a thousand pounds. `[F-04]`
  > Same profile picture, very different performance. `[I-01]`
- **Chỉ đạo diễn xuất (Performance Cue — không đọc):** T18 (curious): mời mắt so sánh; T19–21 (measured): con số rõ, cùng điều kiện thử; T22 (dryly): understatement nhẹ, không cười về hỏng hóc hay tổn thất.

#### Beat `B06` (`3:05 - 3:30` · `25s`: `non_vo=4s`, `VO avail=21s`, `cap=52w`) — Everywhere across allied fleets
- **Tín hiệu hình ảnh (Visual Cue):** `VF-09` (`1080p`, ghi công `KTV / National Archives of Korea · KOGL Type 1`, lính Hàn lên `UH-1`), `VF-08` (`101st Airborne`), và `VA-06` (`1970` bàn giao `UH-1` cho `VNAF`, ghi nhãn rõ ngữ cảnh). Cấm gán footage Hàn Quốc cho `VNAF`.
- **Tín hiệu âm thanh (Audio Cue):** Nhạc đều nhịp mở rộng không gian địa lý, đặt câu nối sang những hình dáng khác; tạo cảm giác khám phá, không đọc danh mục.
- **Lời dẫn (Narration):**
  > Hueys flew with American, Australian, and South Korean forces, and hundreds went to South Vietnam's Air Force. `[F-03, F-09]`
  > No wonder that familiar silhouette turns up across the allied fleets. `[F-03]`
  > But a Huey wasn't the answer to every job. `[I-01]`
- **Chỉ đạo diễn xuất (Performance Cue — không đọc):** T23–24 (conversational): nối ý “familiar silhouette”; T25 (intrigued): để câu cuối mở đường cho B07.

---

### Phân đoạn 3 (`SEQ-03`): Different Jobs, Different Shapes (`3:30 - 4:50`)

#### Beat `B07` (`3:30 - 4:05` · `35s`: `non_vo=5s`, `VO avail=30s`, `cap=74w`) — The teardrop scout: OH-6A Cayuse
- **Tín hiệu hình ảnh (Visual Cue):** `VA-09` (`OH-6A` tuần tra `1970`) & `VA-10` (màu `1968`; rà thêm `AO-04` ở Tầng 6) trình bày phong cách *Editorial Discovery* sạch trên nền giấy lịch sử (`D-219`), tránh mọi hướng dẫn bay lượn hay tìm mục tiêu `[BAN-06]`.
- **Tín hiệu âm thanh (Audio Cue):** Đổi sang nhịp nhạc nhẹ, gọn, hơi linh hoạt và tò mò để phù hợp thân hình nhỏ nhắn của `Loach`.
- **Lời dẫn (Narration):**
  > We've had a banana, and now an egg — apparently we're doing breakfast. `[F-06]`
  > The O-H-six-A Cayuse, nicknamed the Loach, followed an earlier generation of small observation helicopters. `[F-06]`
  > It arrived in nineteen sixty-six, built for observation rather than carrying a cabin full of troops. `[F-06]`
  > That little round body is about as far from our next helicopter as you can get. `[F-06]`
- **Chỉ đạo diễn xuất (Performance Cue — không đọc):** T26 (lightly amused): nét vui tự nhiên khi nhìn thân hình quả trứng, không caricature; T27–28 (storytelling); T29 (curious): nối sự đa dạng sang Cobra.

#### Beat `B08` (`4:05 - 4:50` · `45s`: `non_vo=7s`, `VO avail=38s`, `cap=94w`) — Slicing the frame in half: AH-1G & AH-1J Cobra
- **Tín hiệu hình ảnh (Visual Cue):** Chia khung hình đối sánh trực diện mũi hẹp `VA-12` (`AH-1G` Cà Mau `1971`) với thân ngang `VA-05` (`T6` Huey, ghi rõ hai bối cảnh/không ép trùng tỷ lệ tuyệt đối) + `VA-11` (`AH-1G` Pleiku `1969`), `0` bảng xếp hạng hỏa lực hay hướng dẫn ngắm bắn `[BAN-06]`.
- **Tín hiệu âm thanh (Audio Cue):** Để ảnh trực diện VA-12 tự tạo bất ngờ; giọng tò mò nhẹ khi nhận ra hai ghế nối tiếp nhau, không đọc thước đo.
- **Lời dẫn (Narration):**
  > Meet the Cobra, which took helicopter design in the opposite direction. `[F-06]`
  > From the front, the A-H-one-G looks as if someone switched the helicopter to portrait mode. `[F-06]`
  > Instead of sitting side by side, the two crew members sat one behind the other. `[F-06]`
  > It entered combat in nineteen sixty-seven as a purpose-built attack helicopter. `[F-06]`
  > The Marines later took an interest in twin-engine Sea Cobras for their own operating conditions. `[F-06]`
- **Chỉ đạo diễn xuất (Performance Cue — không đọc):** T30–32 (observant): thưởng thức đối chiếu hình dáng; T33–34 (matter-of-fact): chuyển tông nghiêm túc về vai trò chiến tranh, không đùa về hỏa lực.

---

### Phân đoạn 4 (`SEQ-04`): Machines That Lift (`4:50 - 6:35`)

#### Beat `B09` (`4:50 - 5:25` · `35s`: `non_vo=7s`, `VO avail=28s`, `cap=69w`) — Signature Sequence #2: CH-47 Chinook in motion
- **Tín hiệu hình ảnh (Visual Cue):** Mở bằng chuyển động cẩu nặng thực địa `VF-04` (`Chinook`), nối sang `VF-10` (`1080p`, ghi công `KTV / National Archives of Korea · KOGL Type 1`) và ảnh `VA-14` (`4K`, người lính làm thước tỷ lệ dưới tải treo `CH-47`). Chỉ dùng cho Chinook.
- **Tín hiệu âm thanh (Audio Cue):** Tăng chiều sâu trầm cơ khí nhưng giữ nhịp phiêu lưu thoáng; để hình chuyển động đi trước `1–2 s` trước lời dẫn.
- **Lời dẫn (Narration):**
  > Now go from two seats in a row to something that looks like a moving company with rotors. `[F-07]`
  > That's the C-H-forty-seven Chinook, and the wartime footage gives you a sense of its scale. `[F-07]`
  > Look at the cargo hanging underneath — not everything fits in the cabin. `[F-07]`
  > That wasn't just an impressive sight; it was part of an airborne supply line. `[I-01]`
- **Chỉ đạo diễn xuất (Performance Cue — không đọc):** T35–36 (engaging): đổi quy mô bằng hình ảnh; T37 (observant): “Watch” khi clip thật đang hiện; T38 (reflective): nối hình sang hậu cần.

#### Beat `B10` (`5:25 - 5:55` · `30s`: `non_vo=4s`, `VO avail=26s`, `cap=64w`) — CH-46 Sea Knight & the 1967 structural strain
- **Tín hiệu hình ảnh (Visual Cue):** `VA-16` (`4K` Marine `CH-46` trên đồi Khe Sanh; rà `AO-03 NPC-47231` ở Tầng 6). **Tuyệt đối không** dùng `VF-05` Chinook minh họa cho `CH-46`.
- **Tín hiệu âm thanh (Audio Cue):** Hạ bớt tầng trầm để câu chuyện sự cố kết cấu năm `1967` nghe khách quan, không bi kịch hóa.
- **Lời dẫn (Narration):**
  > The Marines had their own similar-looking transport helicopter, but its story took a different turn. `[F-07]`
  > Their C-H-forty-six Sea Knight carried supplies to bases such as Khe Sanh. `[F-07]`
  > But structural problems in nineteen sixty-seven severely reduced the Marines' transport capacity in that region. `[F-07]`
  > Remember those old Choctaws, which came back to help fill the gap while the newer aircraft were being modified? `[F-07]`
- **Chỉ đạo diễn xuất (Performance Cue — không đọc):** T39–41 (measured): giữ tính trung thực với sự cố; T42 (storytelling): callback Choctaw, không cười ở câu nói về thiếu hụt hay tai nạn.

#### Beat `B11` (`5:55 - 6:35` · `40s`: `non_vo=8s`, `VO avail=32s`, `cap=79w`) — The hollow giant: CH-54 Skycrane & CH-53
- **Tín hiệu hình ảnh (Visual Cue):** Visual Payoff: mở `VA-17` (`CH-54` cùng người lính đứng bên dưới gầm rỗng) `1.5 s` cho khán giả tự quan sát trước khi gọi tên, kế đến `VA-18` (`T6`, ghi công `Alan Wilson CC BY-SA 2.0` + nhãn bảo tàng) và cuối beat điểm `VA-19` (`CH-53`, cắt sạch viền trắng).
- **Tín hiệu âm thanh (Audio Cue):** Để hình ảnh Skycrane dẫn nhịp; mở rộng nhạc với cảm giác wonder, không dùng nhạc chiến thắng hoặc tiếng động giả tư liệu.
- **Lời dẫn (Narration):**
  > If you're waiting for the rest of the helicopter... that's it. `[F-07]`
  > That's the C-H-fifty-four Tarhe, or Skycrane, and just look at the crewman standing beneath it. `[F-07]`
  > That unusual design let it carry heavy equipment and even detachable hospital pods. `[F-07]`
  > And the Marines' C-H-fifty-three Sea Stallion could even recover other helicopters. `[F-07]`
- **Chỉ đạo diễn xuất (Performance Cue — không đọc):** T43 (lightly amused): phương án C, một tiếng cười nhỏ sau “this one...” rồi nói “well”; T44 (curious): nhìn người đứng dưới máy; T45–46 (engaging): chuyển từ nét vui sang khám phá, không cười trên hình bệnh viện/cứu hộ.

---

### Phân đoạn 5 (`SEQ-05`): Bringing People Home (`6:35 - 8:15`)

#### Beat `B12` (`6:35 - 7:25` · `50s`: `non_vo=8s`, `VO avail=42s`, `cap=104w`) — Signature Sequence #3: Army Dust Off & Charles Kelly
- **Tín hiệu hình ảnh (Visual Cue):** `VA-07` (`T1-ARCHIVE`, ảnh đặt cáng cứu thương sạch `[BAN-01]`; **loại bỏ `VA-08`**; rà `AO-05` ở Tầng 6) kết hợp thẻ trích dẫn thanh nhã (`03 Editorial UI`, `D-219`) khi narrator đọc lời trích dẫn ngày `1/7/1964` (`SRC-604` tr. `38`). Không ghép hiệu ứng radio giả âm gốc.
- **Tín hiệu âm thanh (Audio Cue):** Rút nhạc xuống piano/dây mộc giản dị; sau câu trích dẫn `"When I have your wounded."`, giữ khoảng lặng hữu cơ; không tô đậm bi kịch bằng nhạc dâng, tiếng radio giả hoặc diễn giọng nhân vật.
- **Lời dẫn (Narration):**
  > But not everything lifted into the air was equipment. `[I-01]`
  > Beginning in nineteen sixty-two, Army medical evacuation crews known as Dust Off carried nearly nine hundred thousand patients over the next decade. `[F-05]`
  > Roughly half were Vietnamese troops and civilians. `[F-05]`
  > On July first, nineteen sixty-four, near Vinh Long, a ground adviser urged Major Charles Kelly to leave under heavy fire. `[F-05]`
  > Kelly's reply over the radio was simply: When I have your wounded. `[F-05]`
  > He was killed soon afterward while carrying out that rescue mission. `[F-05]`
- **Chỉ đạo diễn xuất (Performance Cue — không đọc):** T47 chuyển ngay sang sắc thái nhân văn; T48–50 (sober/measured): không giật gân số liệu; T51 (solemnly) trích nguyên văn giọng narrator, không diễn Kelly; T52 (reflective): giữ giọng rõ, không thì thầm; khoảng lặng sau take theo dựng.

#### Beat `B13` (`7:25 - 8:15` · `50s`: `non_vo=6s`, `VO avail=44s`, `cap=109w`) — USAF Jolly Green & Harry Dunn
- **Tín hiệu hình ảnh (Visual Cue):** `VA-20` (`4K` `HC-130P` nối vòi tiếp dầu cùng lúc `HH-3E & HH-53B`), `VA-21` (`4K` Đà Nẵng AB), `VA-22` (`T6`, cắt bảng bảo tàng; rà `AO-07` ở Tầng 6). Gắn nhãn rõ `VA-20` minh họa năng lực tiếp dầu khi vào phục vụ, không giả làm ảnh thử nghiệm `1965`.
- **Tín hiệu âm thanh (Audio Cue):** Nhạc hồi phục nhẹ mang tính mạo hiểm nhân văn và kỹ thuật; giữ kiềm chế ở câu cuối nói về giới hạn cứu hộ; không dựng thành màn trình diễn kỹ thuật.
- **Lời dẫn (Narration):**
  > For other rescue crews, reaching people far from their bases posed a different problem. `[F-08]`
  > The Air Force's H-H-three-E and H-H-fifty-three rescue helicopters had only so much fuel. `[F-08]`
  > So came an extraordinary idea: what if a helicopter could refuel in the air? `[F-08]`
  > In December nineteen sixty-five, Major Harry Dunn took part in a test that helped make that idea a reality. `[F-08]`
  > And this later photograph gives you a sense of just how unusual those aircraft looked alongside a tanker. `[F-08]`
  > Even then, some rescue missions remained beyond their reach. `[F-08]`
- **Chỉ đạo diễn xuất (Performance Cue — không đọc):** T53–54 (thoughtfully): tiếp nối vấn đề cứu người; T55 (intrigued): câu hỏi thành thật; T56–57 (storytelling): khám phá với tiết chế, không giả lập cảm xúc nhân vật; T58 (reflective): thừa nhận giới hạn.

---

### Phân đoạn 6 (`SEQ-06`): Beyond Familiar Archives & 1975 (`8:15 - 10:40`)

#### Beat `B14` (`8:15 - 8:55` · `40s`: `non_vo=5s`, `VO avail=35s`, `cap=86w`) — South Vietnam's Air Force & the paper wall
- **Tín hiệu hình ảnh (Visual Cue):** `VA-06` (`1970` bàn giao `62` chiếc `UH-1` VNAF) & `VA-15` (`CH-47` VNAF), ghép đồ họa thẻ tập tài liệu kỹ thuật `~6,000 pages` (`03 Editorial UI`, `D-219`) hồi đáp mạch `VNAF` đã gieo từ `B03/B06`.
- **Tín hiệu âm thanh (Audio Cue):** Nhạc chuyển sang chất khám phá hồ sơ, gợi tò mò về vấn đề tài liệu chưa dịch; không mặc định đây là một chương bi kịch.
- **Lời dẫn (Narration):**
  > Remember those Choctaws that went to South Vietnam's Air Force? `[F-02, F-09]`
  > As American forces withdrew, South Vietnamese crews inherited large fleets of Hueys and Chinooks. `[F-09]`
  > But by May nineteen seventy-one, reviews recorded nearly six thousand pages of helicopter maintenance manuals still awaiting translation. `[F-09]`
  > Later, shortages of spare parts left many Hueys grounded, despite the size of the fleet. `[F-09]`
- **Chỉ đạo diễn xuất (Performance Cue — không đọc):** T59 (conversational): hồi đáp B03/B06; T60–61 (observant): nhấn phát hiện gần sáu nghìn trang; T62 (measured): không cười về khó khăn bảo dưỡng.

#### Beat `B15` (`8:55 - 9:40` · `45s`: `non_vo=6s`, `VO avail=39s`, `cap=96w`) — North Vietnam's 919th Regiment & archival gaps
- **Tín hiệu hình ảnh (Visual Cue):** `VA-23`, `VA-24` (cắt dải xe hiện đại dưới mép), `VA-25` (`T6-CONTEMPORARY`, ghi công `kitmasterbloke CC BY 2.0`, gắn nhãn bảo tàng Hà Nội rõ ràng để **không** ngộ nhận là ảnh chiến địa đương thời) + bản đồ phân bố rộng miền Bắc (`D-147` / `D-219`, không vẽ tuyến sơ tán). Đưa `H-01` (*DMZ 1968*) sang `Research Notes`.
- **Tín hiệu âm thanh (Audio Cue):** Giữ nhịp khám phá điềm tĩnh, bình đẳng khi đối chiếu hồ sơ báo chí–quân sử Việt Nam và báo cáo giải mật `CIA`.
- **Lời dẫn (Narration):**
  > There's another fleet we see less often in familiar footage: North Vietnam's. `[F-10]`
  > North Vietnam's nine hundred nineteenth Transport Regiment operated Soviet-built Mi-fours and enormous Mi-six helicopters. `[F-10]`
  > Just look at the Mi-six in this museum photograph — big feels like an understatement. `[F-10]`
  > Vietnamese accounts describe them carrying equipment, moving aircraft, and even helping repair flood-damaged dikes in nineteen seventy-one. `[F-11]`
  > We can document those roles, but not a complete wartime flight total from the sources we have. `[U-01]`
- **Chỉ đạo diễn xuất (Performance Cue — không đọc):** T63–65 (curious): mở góc nhìn khác, tận dụng quy mô hiện vật; T66 (storytelling): nhấn bất ngờ “even”; T67 (matter-of-fact): giới hạn nguồn rõ, không tỏ vẻ biết hết.

#### Beat `B16` (`9:40 - 10:15` · `35s`: `non_vo=7s`, `VO avail=28s`, `cap=69w`) — April 1975 & return to the shapes
- **Tín hiệu hình ảnh (Visual Cue):** `VA-27` (`3K` trực thăng VNAF đẩy xuống biển nhường boong `USS Okinawa`, `4/1975`) & `VA-28` (`HH-53` trên `USS Midway`), nối ngắn qua callback `VA-01` (`H-21`), `VA-17` (`CH-54`) và `VF-01` (`UH-1`). Dùng `VA-26` (`T6 2013`) cực tiết chế hoặc bỏ nếu khung callback đã trọn.
- **Tín hiệu âm thanh (Audio Cue):** Từ ảnh năm 1975, trở lại hình dáng ở opening; reprise ấm và giản dị, kết vào con người chứ không đọc kết luận học thuật.
- **Lời dẫn (Narration):**
  > In April nineteen seventy-five, some South Vietnamese helicopters were pushed off crowded American ship decks to make room for others. `[F-09]`
  > It's a very different image from those early photographs of Flying Bananas. `[I-01]`
  > The Banana, the Huey, the Skycrane, and those great cargo helicopters in Hanoi all belonged to the same war. `[F-01, F-03, F-07, F-10]`
  > Different machines, different jobs, and people trying to keep them flying. `[I-01]`
- **Chỉ đạo diễn xuất (Performance Cue — không đọc):** T68 (sober): tôn trọng bối cảnh 1975; T69–70 (reflective): callback, không lặp nét đùa mở đầu; T71 (warmly): kết trọn một dòng suy nghĩ về con người.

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
| `AA-22/23` | `B01..B17` | Đồng bộ và thời lượng. | `High` | v1.2: giữ 71 T-ID; đã đồng bộ `05b v1.2` + `06 v1.8` + `06b v1.3` và chạy sạch `verify_aa22`/`strip_voice_tags`; chờ gen & đo take thật sau HG-2. |


## 3. Rà soát Tiêu chuẩn Cổng QG-5 (Evaluation Matrix)

- [ ] `[QG5-CRIT-1]` — Ghi lịch sử A/B/C và v1.2; đếm cục bộ `1044` từ / `71` đơn vị, giữ schema.
- [ ] `[QG5-CRIT-2]` — Ước tính `423.2s` @ `148 WPM`; mọi beat nằm trong cap chữ theo tách khoảng trắng. Chờ đo take thật, kể cả tiếng cười và nhịp nghỉ.
- [ ] `[QG5-CRIT-3]` — Giữ mã chứng cứ từng câu theo nguồn v1.1; đối chiếu lại wording và phạm vi với Source Dossier trước nghiệm thu, không tự xác nhận nguồn.
- [ ] `[QG5-CRIT-4]` — Không bịa lời trích, tâm lý, quy trình vận hành hay nguyên nhân thiết kế; kiểm lại ranh giới lịch sử và sắc thái nhân văn.
- [ ] `[QG5-CRIT-5]` — Giữ từ điển phát âm và cấu hình 05b; nghe take thật và tên riêng.
- [ ] `[QG5-CRIT-6]` — Hook–payoff và callback giữ title/HG-1 đã khóa; Owner nghe và duyệt tính tự nhiên, duyên dáng.
- [ ] `[QG5-CRIT-7]` — Đồng bộ `05b §3b/§4` theo đúng `71` T-ID; chạy `verify_aa22.py`, `strip_voice_tags.py`; audition riêng tag mới, không sửa preset.
- [ ] `[QG5-CRIT-8]` — Giữ thẻ nguồn và đuôi không thoại; đối chiếu Storyboard/Audio Design, phụ đề, timing và quyền tài sản hiện hành.
- [ ] `[QG5-CRIT-9]` — Chạy `check_narration.py --lang en`; đọc liền bản sạch và expressive read, review ngắt câu và semantic bridges (không dùng số lượng từ nối làm thước đo).
- [ ] `[QG5-CRIT-10]` — Rà AA-01..24, nghe nguyên beat/sequence sau TTS và revalidate QG-5. Không kế thừa PASS của v1.1 cho revision này.

### 3b. Handoff Narrative Flow & Expressive Performance (v1.2)

| Beat | T-ID (giữ thứ tự) | Đơn vị lời (ước tính) | Cap nguồn | VO ước tính |
| :---: | :---: | ---: | ---: | ---: |
| `B01` | `T01..T03` | 41 | 57 | 16.6 s |
| `B02` | `T04..T08` | 79 | 86 | 32.0 s |
| `B03` | `T09..T13` | 78 | 86 | 31.6 s |
| `B04` | `T14..T17` | 58 | 72 | 23.5 s |
| `B05` | `T18..T22` | 73 | 84 | 29.6 s |
| `B06` | `T23..T25` | 36 | 52 | 14.6 s |
| `B07` | `T26..T29` | 56 | 74 | 22.7 s |
| `B08` | `T30..T34` | 67 | 94 | 27.2 s |
| `B09` | `T35..T38` | 55 | 69 | 22.3 s |
| `B10` | `T39..T42` | 61 | 64 | 24.7 s |
| `B11` | `T43..T46` | 55 | 79 | 22.3 s |
| `B12` | `T47..T52` | 81 | 104 | 32.8 s |
| `B13` | `T53..T58` | 87 | 109 | 35.3 s |
| `B14` | `T59..T62` | 68 | 86 | 27.6 s |
| `B15` | `T63..T67` | 87 | 96 | 35.3 s |
| `B16` | `T68..T71` | 62 | 69 | 25.1 s |

**Tổng:** `71` đơn vị đọc, `1044` từ, `423.2s` ước tính. Kiểm đếm theo khoảng trắng; chưa đo audio và chưa xác nhận toàn bộ điều kiện thời gian thực.

**Audition C ưu tiên — T43 (B11), chỉ copy thử riêng khi Owner audition, không phải narration chính:**

```audition
[lightly amused] If you're waiting for the rest of the helicopter... [chuckles] that's it.
```

Bản production dùng wording y hệt với `[lightly amused]` nếu tag cười chưa được duyệt. Câu T07 có thể thử nét cười nhỏ; T22 dry wit, T42 callback, T47 chuyển tông trước cứu hộ. Không cười trên B12–B13 hoặc sự kiện 1975.

**Bàn giao (`v1.3`):** `v1.3` (*Modern Wit & Visual Comedy Pass*) đã được đồng bộ từ `05b_VOICE_PRODUCTION_AMN13_EP03_Long_v1.3.md` (`23/71` T-ID gen mới qua `Eleven v4`, `48/71` giữ nguyên v1.2, tổng `71/71` tệp `394.64 s` đo `ffprobe` @ `154.0 WPM`) và đồng bộ vào `timeline.json` để render QC review.
