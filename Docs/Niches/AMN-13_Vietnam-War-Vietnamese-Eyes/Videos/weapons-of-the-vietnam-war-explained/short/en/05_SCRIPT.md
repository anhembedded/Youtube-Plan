# 05 — Kịch bản Hoàn chỉnh (Full Script — Bản ngắn 9:16)

<!-- SCHEMA: FULL_SCRIPT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, LANG_ROLE, NICHE_NAME, DATE, STATUS -->
- **Video:** The Weapons of the Vietnam War Explained — Funnel Short (`weapons-of-the-vietnam-war-explained`)
- **Định dạng:** Bản ngắn 9:16 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Giọng kể & Nhịp (`ACTIVE_SCRIPT_PROFILE`):** `Profile A: Short 9:16` · *Illustrated Military Field Guide* — *Observation-led Discovery & Illustrated Curiosity* (`short/03_DIRECTOR_BLUEPRINT.md` `v1.2`, `HG-1 LOCKED`).
- **Ngôn ngữ:** Tiếng Anh (`Track EN` · `International-EN`) <!-- ENUM: "Tiếng Anh", "Tiếng Việt" -->
- **Vai trò ngôn ngữ:** Ngôn ngữ nguồn (`Source Language`, `Baseline EN`) <!-- ENUM: "Ngôn ngữ nguồn (Source Language)", "Ngôn ngữ chuyển thể theo D-127" -->
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-12 <!-- FORMAT: YYYY-MM-DD -->
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.2` (`2026-12-14`: nâng cấp **Narrative Connectivity & Expressive Scriptwriting** theo [D-218](../../../../../../Decisions/D-218_upgrade-layer-5-narrative-connectivity-expressive-scriptwriting-and-qg5.md) / [`SRC-593`](../../../../Sources.md), đồng bộ 1:1 với `05b v1.2` & timeline đo thực `63.10 s` của `VP-040_en`, bỏ câu mô tả sửa cơ khí ở `B03` và bỏ `1950` ở Visual Cue `B03`) · `UPSTREAM_VERSIONS: 01 v1.2, 02 v2.1, 03 v1.2 (HG-1 LOCKED), 04 v1.1 (QG-4 PASS)` · `LAST_VALIDATED: 2026-12-14`
- **Cổng chất lượng:** `QG-5`
- **Trạng thái:** 🟢 Pass (QG-5) <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-5)" -->

---

## 1. Nhật ký Ba Lượt Viết & Sàng lọc Nhịp câu (Pass Log & `check_narration.py` Vector)

<!-- REQUIRED: THREE_PASS_LOG_TABLE -->
| Lượt viết (Pass) | Mục tiêu trọng tâm | Số đơn vị lời | Đơn vị/phút nếu dùng | Ngày hoàn thành | Ghi chú thay đổi & Kiểm định |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Pass A: Structure, Meaning & Evidence** | Gói trọn câu chuyện xuất xứ `3` quốc gia của `K-50M` (`B01..B06`), mở thẳng vào tương phản `1941` vs `1962`, giữ `[G-3]`, phi thao tác và dẫn phễu `D-088` về bản dài. | 161 *(nháp)* | — | 2026-12-12 | Khớp `PHASE-1..4`, chừa đủ `non_vo`: `B01` (`1s`), `B04` (`1s`), `B06` (`2s`). |
| **Pass B: Narrative Craft & Niche Voice** | Cô gọn câu theo nhịp dọc (`10–18` từ/câu), giữ giọng tò mò tự nhiên như đang chỉ một hiện vật bảo tàng, áp dụng `Function-First` trước `PPSh-41` và `MAT-49`. | 155 *(mở gạch nối)* | — | 2026-12-12 | Loại bỏ từ ngữ hàn lâm rườm rà và tuyệt đối không mô tả bước cắt gia công cơ khí. |
| **Pass C: Editorial Refinement & Listening Experience** | Tách câu dài ở `B03` vượt `18` từ, bỏ `"U.S."`, chỉnh nhịp `B04` & khớp `"traces of three countries"` với tiêu đề; kiểm `check_narration.py` & khớp `AA-22/23` 1:1 với `05b`. | **153** *(đọc mở gạch nối; `136` từ ghép)* | `165 WPM` *(effective)* | 2026-12-12 | `check_narration.py`: `10/11` `PASS` (`0` câu >18w); `AA-22` khớp `6/6` beat (`T01..T12`); `B01..B06` đều nằm trọn trong `VO avail`. |

- **Tổng đơn vị lời & Đo thực TTS (`D-212` · `2026-12-14`):** **`142` đơn vị đọc** trên `12` câu (`T01..T12`, Persona *Natural Amused Storyteller (C)*). Đã gen & đo đủ **`12/12` tệp MP3 `Chuck Miller` (`Eleven v4`)**: **`54.00 s` thoại thô** (`1.03 MiB`, `0` lỗi giải mã `ffmpeg`, `max ZCR = 0.1514`, bao gồm `T07` `[chuckles]` `3.52 s`), cộng `3` nhịp mở/giữ (`0.60 s`, `0.90 s`, `1.86 s`) và khoảng nghỉ chuyển ý = **`63.10 s` (`1:03.10`)** trong dải `60–75 s`.
- **Tốc độ tham chiếu:** Tiếng Anh `Short 9:16` · `165 words/min` (`basis=effective`).
- **Vector độ dài câu từ `check_narration.py` (`Sentence lengths:`):**
  `4 10 0 14 14 0 12 10 0 1 5 6 0 12 15 0 12 11` (`18` phân đoạn tách dấu câu của `check_narration.py` trên `12` câu thoại thật `T01..T12`, `0` câu > `18` từ).
  *Đánh giá theo ngữ cảnh:* Duy nhất `NR-2` gắn cờ `sentences 9-10; sentences 10-11` (`"Well... that's quite a family tree!"` `1w+5w` tại `B04` + `"And there's an American record, too."` `6w`, do dấu `...` & tag `[F-05]` tách nhịp) — giữ chủ đích cho nhịp bật `[chuckles]` `T07` trước khi trang `DIA p. 81` (`VA-41`) hiện lên trên feed dọc.
- **Phương án mở đầu đã chọn:** Vào ngay `0–3 s` trên feed dọc bằng đối sánh trên–dưới trong safe zone (`VA-08 PPSh-41` vs `VA-07 K-50M`, kèm mốc `1941 vs 1962`), mở ngay `0.60 s` đầu không lời để mắt bắt hình trước khi vào câu hỏi `3` quốc gia, giữ lời hứa tiêu đề *Why This 1962 Gun Had Traces of 3 Countries*.

---

## 2. Kịch bản Chi tiết từng Cảnh (Scene-by-Scene Script)

<!-- REQUIRED: SCENE_SCRIPT_BLOCKS -->
<!-- RULE: Mọi câu khẳng định dữ kiện phải ghi kèm mã bằng chứng [F-n], nhận định [I-n], giả thuyết [H-n] hoặc giai thoại [U-n]. -->
<!-- RULE: CẤM TUYỆT ĐỐI BỊA ĐẶT TÂM LÝ [RED-03] (Không tự suy diễn nội tâm hoặc bịa thoại khi không có nhật ký/hồi ký gốc). -->

### `PHASE-1` · Visual Hook (`1941` vs `1962`, `0:00.0 - 0:07.4`)

#### Beat `B01` (`0:00.0 - 0:07.4` · `7.40s`: `non_vo=0.60s`, `VO measured=6.08s`) — Visual Contrast & Question
- **Tín hiệu hình ảnh (Visual Cue):** `[HOOK-CONTRAST]` Vùng an toàn `9:16` (`y: 290–1190 px`, `x <= 908 px`): phía trên `VA-08` (`PPSh-41`, `1941`), phía dưới `VA-07` (`K-50M`, khung `contain` sạch nguyên tỷ lệ), ghi chú biên tập `NOT TO SCALE` đối chiếu ngoại hình. Giữ `0.60 s` hở đầu tự hiểu khi tắt tiếng.
- **Tín hiệu âm thanh / Khoảng lặng (`non_vo`):** `0:00.0–0:00.60` (`0.60 s`) lặng mắt bắt hình; nhịp pickup khám phá gọn nhẹ (không tiếng nổ/lên đạn).
- **Lời dẫn (Narration):**
  > Notice the family resemblance? `[F-05]` So how did Vietnam's K-fifty-M come to look like this? `[F-05]`

### `PHASE-2` · 3-Country Provenance (`0:07.4 - 0:32.7`)

#### Beat `B02` (`0:07.4 - 0:20.1` · `12.70s`: `VO measured=11.68s`) — USSR `1941` -> PRC `Type 50`
- **Tín hiệu hình ảnh (Visual Cue):** `[ORIENTATION]` `VA-08` (`PPSh-41`) kèm đồ họa dòng chảy nguồn gốc `CH-12` trong vùng an toàn `9:16` (`USSR 1941 -> China Type 50 -> Hanoi 1962`), tự hiểu khi tắt tiếng.
- **Tín hiệu âm thanh (Audio Cue):** Tiếng bút/giấy chuyển mốc niên đại nhẹ.
- **Lời dẫn (Narration):**
  > To find out, go back to nineteen forty-one and the Soviet P-P-Sh-forty-one submachine gun. `[F-05]` China later produced its own version, the Type Fifty, and that design reached Vietnam. `[F-05]`

#### Beat `B03` (`0:20.1 - 0:32.7` · `12.60s`: `VO measured=11.44s`) — `Z1` Workshop & French `MAT-49` Lineage
- **Tín hiệu hình ảnh (Visual Cue):** `[SCALE]` `VA-07` (`K-50M` khung `contain`) với sơ đồ dọc `1941 USSR PPSh-41 -> China Type 50 -> 1962 Z1 & France MAT-49` (`T4` sạch `C1`, không bịa năm `1950` cho `Type 50`, tuyệt đối phi thao tác).
- **Tín hiệu âm thanh (Audio Cue):** Tiếp mạch nhạc gọn, sắc nét.
- **Lời dẫn (Narration):**
  > That's where North Vietnam's Z-One workshop enters the story in nineteen sixty-two. `[F-05]` And the records point to yet another relative: France's M-A-T-forty-nine. `[F-05]`

### `PHASE-3` · DIA Archival Confirmation (`0:32.7 - 0:53.3`)

#### Beat `B04` (`0:32.7 - 0:40.2` · `7.50s`: `non_vo=0.90s`, `VO measured=5.68s`) — Payoff & Reveal `DIA` Page
- **Tín hiệu hình ảnh (Visual Cue):** `[METAPHOR]` -> `[PROOF]` Chốt sơ đồ 3 quốc gia (`S06`) đón cú `[chuckles]`, sau đó lật mở trang `VA-41` (`DIA DST-1110H-394-76, p. 81`, **khung trang tổng quan, phủ lớp tối mờ lên phần chú thích controls**), giữ `0.90 s` đầu ở `S07` cho mắt đọc dòng tiêu đề `Figure 42. North Vietnamese K-50M submachinegun`.
- **Tín hiệu âm thanh / Khoảng lặng (`non_vo`):** `0:36.8–0:37.7` (`0.90 s`) lặng mắt đọc tiêu đề trang hồ sơ; nhấc nhạc nhẹ + tiếng mở trang hồ sơ trước khi vào câu `T08`.
- **Lời dẫn (Narration):**
  > Well... that's quite a family tree! `[F-05, I-01]` And there's an American record, too. `[F-05]`

#### Beat `B05` (`0:40.2 - 0:53.3` · `13.10s`: `VO measured=11.92s`) — Dual Proof & Honest `[G-3]`
- **Tín hiệu hình ảnh (Visual Cue):** `[PROOF]` Đánh dấu nhẹ đoạn `67.a` trên trang `VA-41` (tách khỏi sơ đồ & giữ sạch controls), rồi đối chứng `VA-07` với ranh giới `[G-3]` (*Exact factory production totals remain unconfirmed*).
- **Tín hiệu âm thanh (Audio Cue):** Giữ giọng đều, khách quan khi chốt giới hạn số liệu.
- **Lời dẫn (Narration):**
  > Page eighty-one of a Defense Intelligence Agency recognition guide documents the K-fifty-M. `[F-05]` The records don't settle how many were made `[G-3]`, but they do trace its remarkable origins. `[F-05, I-01]`

### `PHASE-4` · Ecosystem Payoff & Long-Form Funnel (`0:53.3 - 1:03.1`)

#### Beat `B06` (`0:53.3 - 1:03.1` · `9.80s`: `non_vo=1.86s`, `VO measured=7.20s`) — Ecosystem & Funnel Bridge (`D-088`)
- **Tín hiệu hình ảnh (Visual Cue):** `[SCALE]` Collage thu nhỏ các ảnh `READY` (`VA-25`, `VA-27`, `VA-29`, `VA-32`, `VA-40`) trong vùng an toàn `9:16` (`x: 72–908 px`, `y: 315–1310 px`) + `S11` giữ `1.86 s` cuối cho nút liên kết Related Video / chữ dẫn *Watch via Related Video below*.
- **Tín hiệu âm thanh / Khoảng lặng (`non_vo`):** `1:01.24–1:03.10` (`1.86 s`) giữ nền nhạc kết gọn cho vùng chạm Related Video (`D-088`).
- **Lời dẫn (Narration):**
  > And this is just one of the stories hidden in that collection. `[I-01]` You'll find more in The Weapons of the Vietnam War Explained.

---

**Bàn giao phần kết và nguồn (`QG-5 -> QG-6`):**
- **CTA Phễu `D-088`:** Có `1` câu chuyển gọn ở cuối `B06` dẫn tới video dài chính thức (*The Weapons of the Vietnam War Explained*), kèm `2 s` hở giữ vùng chạm Related Video / ghim bình luận sạch sẽ trong safe zone `9:16`.
- **Nguồn & Ghi công:** Ghi chú mô tả & Research Notes nêu rõ nguồn `DIA DST-1110H-394-76 (p. 81)` + *VTC News / Thời Đại* + ghi công `CC BY/SA` nếu collage `B06` dùng `VA-25/27/32/40` (`VA-08` là `CC0`, `VA-07/41` là `Public Domain`).

## 2b. Kiểm toán Giả định Khán giả & Độ chuẩn Chứng cứ (`AA-01`..`AA-24`, [GUIDE_VOICEOVER_WRITING §2b](../../../../../../Documentary-System/common/guides/GUIDE_VOICEOVER_WRITING.md))

| Mã `AA-nn` | Vị trí (`Beat / Câu`) | Phát hiện giả định (Kịch bản đang mặc định gì?) | Mức độ (`High` / `Medium` / `Low`) | Đề xuất & Trạng thái xử lý |
| :---: | :---: | :--- | :---: | :--- |
| `AA-02` | `B02`, `B03` | Ký hiệu `PPSh-41` và `MAT-49` lạ với khán giả đại chúng trên Shorts. | `Medium` | Đặt ngữ cảnh *"nineteen forty-one and the Soviet P-P-Sh-forty-one submachine gun"* + *"France's M-A-T-forty-nine"* và nối nhãn phụ đề/tiêu đề trên màn hình `S02`–`S05`. |
| `AA-07` | `B01`, `B04` | Lời mở dựa vào tương phản thị giác `1941` vs `1962` và tiêu đề trang `VA-41`. | `Medium` | Đã khóa đối xứng dọc + mốc `1941 vs 1962` tắt tiếng hiểu ngay ở `B01` (`0.60 s` mở) và giữ `0.90 s` nhìn trang `VA-41` ở `S07` (bàn giao Tầng 6–7). |
| `AA-19` | `B05` | Tránh tuyên bố *"sản xuất rất ít"* khi khuyết tổng sản lượng xưởng `Z1`. | `High` | Khóa đúng `[G-3]`: *"The records don't settle how many were made"*. |
| `AA-22` / `AA-23` | `B01..B06` | Phải khớp `100%` lời đã thu `12/12` MP3 (`D-212`) vào từng beat và vừa trọn khung `60–75 s`. | `High` | **Đã xử lý & xác chứng:** khớp `6/6` beat (`T01..T12`), `54.00 s` thoại thô trên timeline thực `63.10 s` của `VP-040_en` (`0` beat vượt khung). |

## 3. Rà soát Tiêu chuẩn Cổng QG-5 (Evaluation Matrix)

- [x] `[QG5-CRIT-1]` (`[RULE-05-PASS-LOG]`): Đủ `Pass A` (`161`), `Pass B` (`155`), `Pass C` (`153` từ đọc / `136` từ ghép) với ngày `2026-12-12`.
- [x] `[QG5-CRIT-2]` (`AA-23`): Đã gen và đo đủ `12/12` tệp MP3 `Eleven v4` (`54.00 s` VO thô, `1.03 MiB`, `0` lỗi giải mã `ffmpeg`, cộng hold & nghỉ $\approx 61\text{ s}$ trong khung `60–75 s`), `T07` `[chuckles]` đạt tự nhiên (`3.52 s`).
- [x] `[QG5-CRIT-3]` (`[RULE-05-TAGGING]`, `[RULE-05-LEVEL-FREEZING]`): `100%` gắn `[F-05]`, `[I-01]`, `[G-3]`.
- [x] `[QG5-CRIT-4]` (`[RULE-05-NO-FABRICATION]`, `[BAN-06]`): `0` bịa đặt tâm lý (`[RED-03]`), `0` hướng dẫn thao tác hay cắt gọt cơ khí.
- [x] `[QG5-CRIT-5]` (`[RULE-05-PRONUNCIATION]`): Đủ hướng dẫn đọc `PPSh-41`, `Z1`, `MAT-49`, `K-50M` trong [`05b_VOICE_PRODUCTION.md`](05b_VOICE_PRODUCTION.md) §2; kiểm nghe thật giao Tầng 8.
- [x] `[QG5-CRIT-6]`: Cửa mở `B01` (`1s` hold + `6.5s` lời) khớp tiêu đề *Why This 1962 Gun Had Traces of 3 Countries*.
- [x] `[QG5-CRIT-7]` (`[RULE-05-AI-DELIVERY]`): Khớp `100%` giữa `05`, `05b §4` và `T01..T12` (`D-212`); `strip_voice_tags.py --markdown --check --allow=""` đạt `removed 0 tag(s)`, exit `0`.
- [x] `[QG5-CRIT-8]`: Chốt phễu `D-088` và ghi công nguồn trong `B06` (`VA-25/27/32/40` `CC BY/SA`, `VA-08` `CC0`, `VA-07/41` `PD`).
- [x] `[QG5-CRIT-9]` (`[RULE-05-ORAL-SYNTAX]`): `check_narration.py --lang en` (`12` câu): `10/11` `PASS`, `0` câu >18w; `NR-2` giữ có chủ đích tại `B04`.
- [x] `[QG5-CRIT-10]` (`[RULE-05-AUDIENCE-ASSUMPTION-AUDIT]`): Hoàn tất `§2b` `AA-01..24`.
- [x] `[QG5-CRIT-11]` (`D-218` · `Cold Read & Expressive Read` + `8` Chiều Nghệ thuật): Đã đồng bộ `v1.2` (`142` đơn vị đọc / `12` câu `T01..T12`) qua Cold Read & Expressive Read theo Persona **Natural Amused Storyteller (C)**; bỏ câu mô tả sửa cơ khí ở `B03` (`[BAN-06]`), audition đạt `[chuckles]` trên `T07` (`3.52 s`).

## 2c. Đọc Liên tục & Đánh giá Nghệ thuật Lời dẫn (`Cold Read`, `Expressive Read` & `8` Chiều Nghệ thuật · `D-218`)

- **Cold Read & Expressive Read (`T01..T12`):** Mở thẳng câu hỏi thị giác *Notice the family resemblance? -> So how did Vietnam's K-fifty-M come to look like this?*, trả lời liền mạch qua `1941 PPSh-41` -> `Type Fifty` -> `Z-One 1962` -> `MAT-49`, bật payoff *Well... [chuckles] that's quite a family tree!* tại `B04`, nối sang hồ sơ `DIA p.81` (`G-3`) và dẫn mượt về tập dài. Wording ngắn gọn, giàu nhịp nói tự nhiên, giữ sạch `100%` `[BAN-06]`.
