# 05 — Kịch bản Hoàn chỉnh (Full Script — Bản ngắn 9:16)

<!-- SCHEMA: FULL_SCRIPT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, LANG_ROLE, NICHE_NAME, DATE, STATUS -->
- **Video:** The Tanks and Armored Vehicles of the Vietnam War — Funnel Short (`tanks-and-armored-vehicles-of-vietnam-war`)
- **Định dạng:** Bản ngắn 9:16 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Giọng kể & Nhịp (`ACTIVE_SCRIPT_PROFILE`):** `Profile A: Short 9:16` · *Machines with Character* — *Observation-led Discovery × Natural Amused Storyteller* ([`short/03_DIRECTOR_BLUEPRINT.md`](../03_DIRECTOR_BLUEPRINT.md) `v1.1`, `HG-1 LOCKED` [`SRC-634`](../../../../Sources.md)).
- **Ngôn ngữ:** Tiếng Anh (`Track EN` · `International-EN`) <!-- ENUM: "Tiếng Anh", "Tiếng Việt" -->
- **Vai trò ngôn ngữ:** Ngôn ngữ nguồn (`Source Language`, `Baseline EN`) <!-- ENUM: "Ngôn ngữ nguồn (Source Language)", "Ngôn ngữ chuyển thể theo D-127" -->
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-15 <!-- FORMAT: YYYY-MM-DD -->
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.0` · `UPSTREAM_VERSIONS: 01 v1.1, 02 v1.1, 03 v1.1 (HG-1 LOCKED), 04 v1.1 (QG-4 PASS)` · `LAST_VALIDATED: 2026-12-15`
- **Cổng chất lượng:** `QG-5`
- **Trạng thái:** 🟢 Pass (QG-5) <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-5)" -->

---

## 1. Nhật ký Ba Lượt Viết & Sàng lọc Nhịp câu (Pass Log & `check_narration.py` Vector)

<!-- REQUIRED: THREE_PASS_LOG_TABLE -->
| Lượt viết (Pass) | Mục tiêu trọng tâm | Số đơn vị lời | Đơn vị/phút nếu dùng | Ngày hoàn thành | Ghi chú thay đổi & Kiểm định |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Pass A: Structure, Meaning & Evidence** | Gói trọn câu chuyện `M50 Ontos` qua `4` pha / `5` beat (`B01..B05`), mở thẳng bằng `VF-11` (`DAR 4:3`), tách nhịp trung tính ở `B03` trước Huế `1968` (`B04`), giữ nguyên `[F-09, I-04, U-02]` & phi thao tác `[BAN-06]`. | 124 *(nháp)* | — | 2026-12-15 | Khớp `PHASE-1..4`, loại bỏ từ đầu biệt danh `"The Thing"` & cách gọi `"tiny tank"`. |
| **Pass B: Narrative Craft & Niche Voice** | Dựng đúng mạch phản ứng ngạc nhiên tự nhiên ở `B01`, *light irony* ở `B02`, giải thích chức năng trước thuật ngữ, và sửa lỗi *dangling modifier* ở câu kết `B05`. | 115 | — | 2026-12-15 | Kiểm *Cold Read* liên tục bỏ tag; tách đoạn Huế `[NO-HUMOR ZONE]` khỏi đoạn mở. |
| **Pass C: Editorial Refinement & Listening Experience** | Cô gọn câu theo trần `04 v1.1` (`<= 114` từ đọc, mọi câu `<= 12` từ), sàng lọc qua `check_narration.py`, kiểm đối khớp `1:1` (`AA-22`) với `05b` (`T01..T12`), và đã gen/đo đủ `12/12` take thật `Chuck Miller · eleven_v4`. | **112** *(đơn vị đọc chuẩn TTS)* | `142.1 WPM` *(thực đo `112 / 47.28 s`)* | 2026-12-15 | `0` câu dài >18w; toàn bộ `B01..B05` đều `<= draft` ceiling; tổng `12/12` file TTS thật đạt **`47.28 s`** (`0.93 MiB`, `0` lỗi giải mã, `max_zcr <= 0.4559`). |

- **Tổng đơn vị lời bản cuối:** **`112` đơn vị đọc** trên **`12` câu (`T01..T12`)** (`0` dùng `"tiny tank"` hay `"The Thing"`).
- **Thời lượng (`AA-23` · ĐÃ ĐO TAKE THẬT):** `12/12` file `Chuck Miller · eleven_v4` (`voice_id: HIGUfNOdjuWQwwapnTRW`) đạt **`47.28 s` VO thực đo** (`0.93 MiB`, `44100 Hz mono`, `errors=0`, vượt nhẹ mốc ước tính `40.7 s` do ngữ điệu tự nhiên `~142 WPM` hiệu dụng không gượng đọc). Cộng `~2.45 s` nghỉ giữa câu tự nhiên + `4.60–6.00 s` nhịp hình/lặng (`non_vo`) cho tổng dựng dự kiến **`~54.3–58.5 s`** — nằm gọn trong khung `<= 60.0 s` của `04 v1.1` mà không cần cắt chữ hay ép tốc độ (`0` *retime* giọng).
- **Tốc độ tham chiếu:** Tiếng Anh `Short 9:16` · `165 words/min` (`basis=effective`).
- **Vector độ dài câu từ `check_narration.py`:** `check_narration.py --lang en` (`17` đoạn tách câu, `0` câu `> 18` từ): `Sentence lengths: 1 6 5 0 9 11 8 4 9 0 12 11 10 0 11 10 0` · `Rhythm buckets: S(1) S(6) S(5) S(0) M(9) M(11) M(8) S(4) M(9) S(0) M(12) M(11) M(10) S(0) M(11) M(10) S(0)` · `10/11 PASS`, `1 REVIEW` (`NR-2` tại cặp câu mở `Well...` + `It's called the M-fifty Ontos.` — giữ nguyên theo ngữ cảnh vì nhịp ngắt `"Well..."` có chủ đích trước nhận diện trên `VF-11`).
- **Số liệu kiểm đếm thực tế (`Python` parity `AA-22`):** `112` từ đọc mở gạch nối (`107` token cách trắng), khớp `100%` (`True`) giữa `05`, `05b §3b` (`T01..T12`, `0` tag) và `05b §4` (`strip_voice_tags.py` exit `0`, `0` từ cấm).
- **Phương án mở đầu đã chọn:** Vào ngay `0–3 s` trên `VF-11` (`720×480 DAR 4:3`, gắn nhãn `U.S. DoD 1962 Demo` ở `y: 0.123`) với tựa tối giản `MEET THE ONTOS`, phản ứng ngắn tự nhiên từ ngoại hình (*"Well... that's one way to stand out."*) rồi gọi tên `M50 Ontos` ngay trong `B01` thay vì giấu tên tới giữa bài.

---

## 2. Kịch bản Chi tiết từng Cảnh (Scene-by-Scene Script)

<!-- REQUIRED: SCENE_SCRIPT_BLOCKS -->
<!-- RULE: Mọi câu khẳng định dữ kiện phải ghi kèm mã bằng chứng [F-n], nhận định [I-n], giả thuyết [H-n] hoặc giai thoại [U-n]. -->
<!-- RULE: CẤM TUYỆT ĐỐI BỊA ĐẶT TÂM LÝ [RED-03] (Không tự suy diễn nội tâm hoặc bịa thoại khi không có nhật ký/hồi ký gốc). -->

### `PHASE-1` · Hook Ngoại hình (`0:00 - 0:07`)

#### Beat `B01` (`0:00 - 0:07` · `7s`: `non_vo=1s`, `VO avail=6s` · `13` từ) — Visual Surprise & Identification
- **Tín hiệu hình ảnh (Visual Cue):** `[HOOK-CONTRAST]` Vùng an toàn `9:16` (`y: 260–1320 px`): `VF-11` (`M50 Ontos` lăn xích ngang đồng trống, giữ chuẩn **`DAR 4:3`**, nhãn nguồn `U.S. DoD 1962 Demonstration` ở `y: 0.123`), tựa mở tối giản `MEET THE ONTOS` (`0` logo intro, `0` chữ `"tiny tank"`).
- **Tín hiệu âm thanh / Khoảng lặng (`non_vo`):** `0.5 s` hình mở trước lời + `0.5 s` nhịp phản ứng; motif tò mò nhẹ (`0` tiếng động cơ/súng giả đồng bộ trên clip câm `-an`).
- **Lời dẫn (Narration):**
  > Well... that's one way to stand out. It's called the M-fifty Ontos. `[F-09]`

### `PHASE-2` · Nghịch lý Chống tăng (`0:07 - 0:25`)

#### Beat `B02` (`0:07 - 0:25` · `18s`: `non_vo=1s`, `VO avail=17s` · `35` từ) — Six Guns, Few Tanks
- **Tín hiệu hình ảnh (Visual Cue):** `[PROOF]` Cắt sang ảnh màu `VA-10` (`VN 1967`, `PD`) rồi cận dọc cụm 6 nòng trên `VA-12` (`2023 Museum Reference · Schierbecker CC BY-SA 4.0`) trong `1 s` nghỉ quan sát (`0` vỡ pixel, `0` nhắc `"The Thing"` `U-02`).
- **Tín hiệu âm thanh (Audio Cue):** Nhịp nhạc khám phá giữ gọn, hạ nhẹ trước câu hỏi chốt beat.
- **Lời dẫn (Narration):**
  > Marines built anti-tank battalions around this six-gun tracked vehicle. `[F-09]` Only problem: American units in Vietnam rarely ran into enemy tanks. `[F-09, I-04]` By nineteen sixty-seven, those battalions shrank to companies. `[F-09]` So why keep it?

### `PHASE-3` · Nhịp chuyển Trung tính & Huế `1968` (`0:25 - 0:48`)

#### Beat `B03` (`0:25 - 0:31` · `6s`: `non_vo=1s`, `VO avail=5s` · `10` từ) — Neutral Pivot to Hue
- **Tín hiệu hình ảnh (Visual Cue):** `[ORIENTATION]` Bản đồ dọc tối giản `T4` (`CH-12`, định vị `Hue, central Vietnam`, Hoàng Sa/Trường Sa nếu khung bao phủ `D-147`) chuyển tông lạnh/trung tính nối trực tiếp sang ảnh thực địa `VA-11`.
- **Tín hiệu âm thanh / Khoảng lặng (`non_vo`):** `1.0 s` nhịp chuyển trung tính (hạ bớt nhạc nền, khép hẳn tông hóm hỉnh trước khi vào `[NO-HUMOR ZONE]`).
- **Lời dẫn (Narration):**
  > In February nineteen sixty-eight, the answer came in Hue. `[F-09]`

#### Beat `B04` (`0:31 - 0:48` · `17s`: `non_vo=1s`, `VO avail=16s` · `33` từ) — `[NO-HUMOR ZONE]` Urban Infantry Support
- **Tín hiệu hình ảnh (Visual Cue):** `[PROOF]` Ảnh thực địa `VA-11` (`Hue 2/1968`, cắt viền trắng, nhãn `USMC Archives · CC BY 2.0` ở `y: 0.123`), chuyển động dẫn mắt từ tuyến phố vào chiếc `Ontos` đang yểm trợ bộ binh (`0` zoom làm nhòe hạt, `0` mô tả hiệu năng sát thương `[BAN-06]`).
- **Tín hiệu âm thanh (Audio Cue):** Giọng kể trầm tĩnh, tôn trọng hoàn toàn; `1.0 s` khoảng thở sau câu cuối để người xem giữ hình ảnh thực địa.
- **Lời dẫn (Narration):**
  > During intense street fighting across the city, Marine infantry needed close support. `[F-09]` Colonel Stanley Hughes noted the Ontos opened routes through masonry walls. `[F-09]` It proved vital for infantry, even with heavy crew losses. `[F-09]`

### `PHASE-4` · Payoff & Phễu sang Bản dài (`0:48 - 1:00`)

#### Beat `B05` (`0:48 - 1:00` · `12s`: `non_vo=2s`, `VO avail=10s` · `21` từ) — Reshaped by the Ground & Funnel (`D-088`)
- **Tín hiệu hình ảnh (Visual Cue):** `[METAPHOR]` Quay về hình `Ontos` rõ nét (`VA-10` / cuối `VF-11`), chừa sạch đáy `bottom >= 28%` (`y <= 1382 px`) & lề phải `right >= 15%` trong `2 s` cuối cho nút `Related Video` dẫn về bản dài `EP-06` (`0` nhồi 3 ảnh nhỏ khó đọc).
- **Tín hiệu âm thanh / Khoảng lặng (`non_vo`):** Nhạc kết ấm áp (`0` bật cười trở lại sau Huế), giữ `2.0 s` đuôi nhạc sạch cho thao tác bấm `Related Video`.
- **Lời dẫn (Narration):**
  > Designed for tank battles, the Ontos was reshaped by the ground. `[F-09, I-04]` Explore the war's other armored machines in the full episode. `[H-03]`

---

**Bàn giao phần kết và nguồn (`QG-5 -> QG-6`):**
- **CTA Phễu `D-088`:** Một câu mời duy nhất trỏ sang bản dài (`Related Video` trên Shorts / bình luận ghim trên Reels), không đọc lại cả tiêu đề dài nếu đã hiện nhãn.
- **Nguồn & Ghi công:** Ghi chú mô tả & `Episode-Research-Notes.md` công khai nêu đủ `USMC History 1968` (`SRC-620`), `U.S. DoD 1962 Demo` (`VF-11` `CC0`), `VA-10` (`PD`), `VA-11` (`USMC Archives`, `CC BY 2.0`), và `VA-12` (`Schierbecker`, `CC BY-SA 4.0`).

## 2b. Kiểm toán Giả định Khán giả & Độ chuẩn Chứng cứ (`AA-01`..`AA-24`)

| Mã `AA-nn` | Vị trí (`Beat / Câu`) | Phát hiện giả định (Kịch bản đang mặc định gì?) | Mức độ (`High` / `Medium` / `Low`) | Đề xuất & Trạng thái xử lý |
| :---: | :---: | :--- | :---: | :--- |
| `AA-02` | `B01`, `B02` | Tên `M50 Ontos` xa lạ với người xem lướt feed dọc (`NO PRIOR MODEL`). | `Medium` | Đã đặt giải thích chức năng ngay `B02` (*"anti-tank battalions around this six-gun tracked vehicle"*), không gọi `"tiny tank"`. |
| `AA-07` | `B01`, `B03` | Mở màn `VF-11` là phim tập trận `1962`, không phải chiến trường VN. | `High` | Khóa nhãn `U.S. DoD 1962 Demonstration` ở `y: 0.123` ngay từ `0.0 s` và tách rõ Huế `1968` bằng map `T4` ở `B03` (bàn giao Tầng 6–7). |
| `AA-19` | `B01`, `B02`, `B04` | Tránh khẳng định từ nguyên `"The Thing"` chưa có trong `SRC-620/621` (`U-02`) và tránh mô tả sức phá hủy `[BAN-06]`. | `High` | Đã loại `100%` `"The Thing"`; giữ đánh giá của `Col. Stanley Hughes` ở mức chi viện đô thị mở lối tường gạch. |
| `AA-22` / `AA-23` | `B01..B05` | Đối khớp 1:1 với `05b` (`T01..T12`) và trần `114` từ của `short/04 v1.1`. | `High` | **Đạt parity:** `112` từ đọc trên `12` câu (`05` khớp `1:1` với `05b §3b` & `§4` sau khi bóc tag); cả `5/5` beat nằm gọn trong trần nháp `04 v1.1`. |

## 2c. Đọc Liên tục & Đánh giá Nghệ thuật Lời dẫn (`Cold Read`, `Expressive Read` & `8` Chiều Nghệ thuật · [`D-218`](../../../../../../Decisions/D-218_upgrade-layer-5-narrative-connectivity-expressive-scriptwriting-and-qg5.md))

- **Cold Read (đọc liên tục `05b §3b` `T01..T12`, bỏ qua Audio Tags & mã beat):** Dòng suy nghĩ chảy tự nhiên từ cú bất ngờ thị giác (*"Well... that's one way to stand out. It's called the M-fifty Ontos."*) sang câu đố thực địa (*"Only problem: American units in Vietnam rarely ran into enemy tanks."*), gài gọn câu hỏi *"So why keep it?"*, chuyển thẳng vào `Hue 1968` rồi khép trọn tại `T11–T12`.
- **Expressive Read (chất liệu diễn xuất trước khi gắn Audio Tags):** Câu ngắn đa nhịp (`5–12` từ/câu) tự tạo trọng âm, tương phản *Only problem* rồi hạ nhiệt tự nhiên khi đọc *"In February nineteen sixty-eight, the answer came in Hue."* — không dựa vào tag hay *gimmick* âm thanh.

| Chiều đánh giá | Ghi nhận thực tế & Câu dẫn chứng | Câu / đoạn yếu đã phát hiện & Đề xuất sửa cụ thể | Trạng thái |
| :--- | :--- | :--- | :---: |
| 1. Narrative Connectivity | Chuỗi nhân quả liền mạch `Outliers -> Antitank paradox -> Why keep it? -> Hue 1968 -> Reshaped`. | Nối `T04–T06` tránh câu ghép dài kiểu Wikipedia; cắt bớt thông số `.50 cal` phụ từ `04` xuống `Research Notes`. | [x] |
| 2. Natural Spoken Language | Dùng *that's, it's, Only problem*, câu hỏi trực tiếp `4` từ (`T06`). | Thay `"U.S. forces"` bằng `"American units"` để tránh vấp âm khi đọc `165 WPM`. | [x] |
| 3. Narrator Personality | Người bạn tinh mắt: hóm nhẹ khi thấy dáng `Ontos`, điềm tĩnh ở `Hue`. | Rà `B01` bảo đảm không gọi `"tiny tank"` theo đúng `short/03 v1.1`. | [x] |
| 4. Emotional Range | Chuyển từ *lightly amused* (`T01`) $\rightarrow$ *dryly* (`T04`) $\rightarrow$ *measured/sober* (`T07–T10`) $\rightarrow$ *warm/reflective* (`T11–T12`). | Đã chừa `1s` chuyển tông trung tính tại `B03` trước khi chạm thương vong `T10`. | [x] |
| 5. Entertainment Value | Cú lật ngược vai trò (*chống tăng -> mở tường đô thị*) giữ tò mò tới `0:45`. | Không kéo dài thêm giây rỗng ở `B05`. | [x] |
| 6. Humor & Wit Opportunities | Hài đặt hoàn toàn ở dáng xe & sự trớ trêu mục đích (`T01, T04`), `0` đùa trên thương vong. | Bỏ hẳn mọi đùa cợt từ `B03` trở đi; không giữ câu kết vui. | [x] |
| 7. Setup, Payoff & Callback | *Setup* `So why keep it?` (`T06`) trả trọn bằng `T09–T11` ngay trong Short. | Không biến câu cuối thành *cliffhanger* lừa bấm Long. | [x] |
| 8. Performability | `12` câu `T01..T12` ngắn gọn (`7–12` từ), sửa *dangling modifier* ở câu nháp `T11` (*"Designed for tank battles, the Ontos was reshaped by the ground"*). | Đã kiểm sạch thẻ cấm (`strip_voice_tags.py`) trước khi bàn giao gen TTS. | [x] |

## 3. Rà soát Tiêu chuẩn Cổng QG-5 (Evaluation Matrix)

- [x] `[QG5-CRIT-1]` (`[RULE-05-PASS-LOG]`): Đủ `Pass A` (`124`), `Pass B` (`115`), `Pass C` (`112` từ đọc) ngày `2026-12-15`.
- [x] `[QG5-CRIT-2]` (`AA-23`): `112/114` từ trần nháp (`12/12` file take thật `Chuck Miller · eleven_v4` đo được **`47.28 s`**, tổng dựng dự kiến **`~55–58 s <= 60 s`**; xem chi tiết `05b §5`).
- [x] `[QG5-CRIT-3]` (`[RULE-05-TAGGING]`, `[RULE-05-LEVEL-FREEZING]`): `100%` gắn `[F-09], [I-04], [H-03]`, bỏ `"The Thing"` (`U-02`).
- [x] `[QG5-CRIT-4]` (`[RULE-05-NO-FABRICATION]`, `[BAN-06]`): `0` bịa tâm lý (`[RED-03]`), `0` mô tả cơ chế bắn/sát thương.
- [x] `[QG5-CRIT-5]` (`[RULE-05-PRONUNCIATION]`): Đủ bảng phát âm `/IPA/` (`M-fifty`, `Ontos`, `Hue`, `Hughes`) trong `05b §2`; kiểm nghe thật sau khi gen audio.
- [x] `[QG5-CRIT-6]`: Cửa mở `VF-11` (`DAR 4:3`, `MEET THE ONTOS`) nối thẳng tiêu đề `The Strange Story of the M50 Ontos in Vietnam` (`0` dùng `"tiny tank"`).
- [x] `[QG5-CRIT-7]` (`[RULE-05-AI-DELIVERY]`): Khớp `1:1` giữa `05`, `05b §3b` (`0` tag) và `§4` (`D-212`, chỉ dùng tag hợp lệ trong allowlist `03_STYLE_GUIDE.md` §4.1).
- [x] `[QG5-CRIT-8]`: Chốt phễu `D-088` và ghi công `VA-11` (`CC BY 2.0`), `VA-12` (`CC BY-SA 4.0`).
- [x] `[QG5-CRIT-9]` (`[RULE-05-ORAL-SYNTAX]`): Đã sàng lọc qua `check_narration.py --lang en`.
- [x] `[QG5-CRIT-10]` (`[RULE-05-AUDIENCE-ASSUMPTION-AUDIT]`): Hoàn tất `§2b` `AA-01..24`.
- [x] `[QG5-CRIT-11]` (`Cold/Expressive Read` + `8` Chiều Nghệ thuật · `D-218`): Hoàn tất `§2c`, sửa câu `T11` và giữ ranh giới nghiêm túc Huế `1968`.
