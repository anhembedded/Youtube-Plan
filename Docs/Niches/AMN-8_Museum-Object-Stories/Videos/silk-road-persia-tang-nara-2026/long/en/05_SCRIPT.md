# 05 — Kịch bản Hoàn chỉnh (Full Script · Bản dài 16:9 Tiếng Anh · Rev 3)

<!-- SCHEMA: FULL_SCRIPT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, LANG_ROLE, NICHE_NAME, DATE, STATUS -->
- **Video:** How Persian Art Reached Ancient China and Japan (`silk-road-persia-tang-nara-2026`)
- **Định dạng:** Bản dài 16:9 (`8:11` = `491 s` ước tính tự nhiên theo nội dung & bằng chứng dưới [D-163](../../../../../../Decisions/D-163_remove-long-form-duration-cap-natural-runtime.md); khung `8–15 phút` cũ của [D-114](../../../../../../Decisions/D-114_amn8-video-durations-shorts-2min-long-8-to-15min.md) không còn ràng buộc) <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Giọng kể & Nhịp độ Khóa theo Định dạng (`ACTIVE_SCRIPT_PROFILE`):** `Profile B: Long 16:9 (0–29 s xác nhận Title/Thumbnail trong <= 80 từ · Conversational Tension ~80% + Climax ~20% · Re-hook mở câu hỏi mới ở mỗi điểm chuyển Sequence · tương phản nhịp sóng S/M/L trần 25 từ · thoát nhanh SEQ-05 <= 38–50 s)`
- **Ngôn ngữ:** Tiếng Anh <!-- ENUM: "Tiếng Anh", "Tiếng Việt" -->
- **Vai trò ngôn ngữ:** Ngôn ngữ nguồn (Source Language) <!-- ENUM: "Ngôn ngữ nguồn (Source Language)", "Ngôn ngữ chuyển thể theo D-127" -->
- **Ngách:** AMN-8 — Museum Object Stories (Objects of Asia)
- **Ngày lập:** 2026-11-26 *(Cập nhật Rev 3 ngày `2026-11-27` theo [`DECISIONS.md`](../../DECISIONS.md) `VD-06` & [D-160](../../../../../../Decisions/D-160_channel-wide-audience-assumption-audit-aa01-to-aa12.md) `AA-01`..`AA-24`)*
- **Cổng chất lượng:** `QG-5`
- **Trạng thái:** 🟢 Pass (QG-5) <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-5)" -->

---

## 1. Nhật ký Ba Lượt Viết & Sàng lọc Nhịp câu (Pass Log & `check_narration.py` Vector)

<!-- REQUIRED: THREE_PASS_LOG_TABLE -->

| Lượt viết (Pass) | Mục tiêu trọng tâm | Số từ thực tế | Tốc độ WPM ước tính | Ngày hoàn thành | Ghi chú thay đổi & Kiểm định |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Pass A: Structure, Loops & Evidence** | Khớp 100% `23` beats (`04_STORY_ARCHITECTURE.md`), thực thi `[OPEN-Q1]`, `[RE-HOOK-1..3]`, `[PAYOFF-Q1]` và gắn mã `[F/I/H/U]` | `1,406` | `140` | 2026-11-26 | Dựng đủ 5 phân đoạn (`SEQ-01..05`) với 2 khoảng lặng Blueprint + thẻ kết im lặng `end-card`. |
| **Pass B: Conversational Tension** | Chuyển sang văn nói giàu sức căng, cài `Spoken Alias <= 5 từ` cho mọi `[I-n]` / `[H-n]`, bảo vệ `[RED-01..03]` | `1,338` | `138` | 2026-11-26 | Loại bỏ mở đầu kiểu *"Look closely"*, sửa nhầm *kugo*, chuyển câu hỏi giữa bài thành tuyên bố mở vòng tò mò (`NR-7`). |
| **Pass C (Rev 2 · `VD-05`)** | Giảm tải tri thức nền bước 1 (*gigaku*, *stem cup*, *Sasanian*, *kugo* lên `B18`) | `1,204` | `138` | 2026-11-27 | Đồng bộ `05`/`05b`; bị phản biện sâu `ISSUE-01..19` yêu cầu quay lui `VD-06`. |
| **Pass C+ (Rev 3 · `VD-06` + `Critical/Editorial` + `Final Targeted Polish`)** | Từ nền `57` từ Opening (`1,023` từ, `90` câu sau sửa `Critical #1–7` & gỡ rò rỉ audit), tinh chỉnh mục tiêu cuối theo chỉ đạo hoàn thiện: sửa `B01`, `B03`, `B09`, `B10`, `B11`, `B15`, `B19` (cao trào), `B21` (bỏ suy đoán chữ ký, giữ đúng *"craftsmen... remain unknown"* theo hồ sơ), `B22`; gỡ tham chiếu `D-114` (áp dụng `D-163`), sửa `Taikōji` và đồng bộ `VA-20e/f`, `VA-22`, `VA-27b/c` (*Meiji restored replicas*, `1900 PD`) | **`1015`** | **`138`** | 2026-11-27 | Khớp 1:1 `05b` (`324 + 544 + 147 = 1015`); `check_narration.py` đo **`87` câu**, `1 REVIEW` (`NR-11` giữ nguyên câu nguyên văn theo yêu cầu); `SEQ-01` **`58` từ** (`<= 80`), `SEQ-05` `36 s <= 50 s`. |

- **Tổng số từ bản hoàn thiện:** **`1015` từ** (`SEQ-01` `58` từ `<= 80` · `SEQ-02` `278` từ · `SEQ-03` `332` từ · `SEQ-04` `276` từ · `SEQ-05` `71` từ)
- **Dự toán thời lượng trước thu âm (`Pre-TTS Budget @ 138 WPM = 2.30 wps`):** Tổng khung phân cảnh **`8:11` (`491.0 s`)** gồm **`441.3 s`** thời lượng đọc tính toán (`1015 ÷ 2.30`) + **`7.0 s`** khoảng lặng & thẻ kết im lặng dự kiến (`1.5 s` + `2.0 s` + `3.5 s`) + **`+42.7 s`** biên độ nhịp thở chưa phân bổ giữa `23` beats *(thời lượng đọc và khoảng lặng đo thực tế chỉ chốt trên file `.wav` ở Tầng 8; theo [D-163](../../../../../../Decisions/D-163_remove-long-form-duration-cap-natural-runtime.md), tổng thời lượng `~8:11` là kết quả tự nhiên theo nội dung, không bị trần/sàn `D-114` ràng buộc)*.
- **Tốc độ đọc tham chiếu (WPM):** **`138` WPM** (`2.30` từ/giây — nằm chuẩn `130–155` WPM EN Long; tốc độ thu thật sẽ đo trên waveform tại Tầng 8)
- **Vector độ dài câu từ `check_narration.py` (`87` câu):** `11 10 10 7 7 13 9 14 7 11 11 19 11 7 15 12 5 12 14 16 11 10 11 18 7 15 7 16 8 12 12 16 16 5 6 13 15 13 12 18 10 18 6 6 14 12 7 12 6 15 14 10 7 18 11 18 13 9 15 13 7 16 9 12 16 8 14 17 7 11 10 7 25 13 8 17 13 6 11 17 4 14 6 15 6 14 16` *(câu dài nhất `25` từ `<= 25`; `1 REVIEW` tại `NR-11` (`36–39` & `57–60` `M×4`) được bảo lưu có chủ ý để giữ nguyên văn câu chỉ định ở `B10`, `B11`, `B15`)*.

---

## 1b. Hai Phương án Mở đầu cho Beat `B01` (`RULE-05-ALTERNATIVES`)

| Phương án | Lời thoại mở đầu (`B01`) | Đánh đổi giữ chân & Độ chuẩn `AA-01..24` | Khuyến nghị |
| :--- | :--- | :--- | :---: |
| **Opening A (Mở bằng nghịch lý vai diễn & địa lý — `18` s / `38` từ)** | *"Japanese carvers hollowed this lacquered wooden mask roughly thirteen centuries ago. [F-01] Its title names a young boy from Persia, today's Iran. [F-02] The mask represents a character in Japanese Buddhist theatrical performances. [F-02] How did Persian artistry reach ancient Japan? [H-03]"* | Khớp trực diện Thumbnail/Title (`1949.158`), định vị ngay Ba Tư ↔ Iran, tách rạch ròi **Character vs. Maker** (`AA-14`), không ngầm định phòng trưng bày `not on view` (`AA-13`), và nén gọn vào `0:00–0:18`. | 🟢 **Khuyến nghị** |
| **Opening B (Mở từ xưởng bạc Trường An trước rồi cắt sang Nhật)** | *"Eighth-century silversmiths in China hammered wine goblets with shapes first popular in Iran. [F-03] Centuries earlier, wooden masks on Japanese temple stages carried Persian boy roles too. [F-02]"* | Nối nhanh tới câu chuyện kim khí Đường, nhưng làm mặt nạ `1949.158` trên Thumbnail không được xác nhận ngay trong `0–10 s` đầu (`AX-1` Click-Promise yếu hơn). | ⚪ Dự phòng |

---

## 2. Kịch bản Chi tiết từng Cảnh (Scene-by-Scene Script)

<!-- REQUIRED: SCENE_SCRIPT_BLOCKS -->
<!-- RULE: Mọi câu khẳng định dữ kiện đều kèm [F-n], [I-n], [H-n] hoặc [U-n]. Không [RED-03]. Sạch từ "western" mơ hồ (AA-20) & câu meta AI (AA-21). -->

---

### Phân đoạn 1 (`SEQ-01`): Click-Promise Hook & Tier Split (0:00 - 0:29)

#### Beat `B01` (0:00 - 0:18, 18 s · `38` từ ≈ `16.5 s`) — Japan, Persia, and the Character Split
- **Tín hiệu hình ảnh (Visual Cue):** [Studio-matched slow push-in on Cleveland gigaku mask `1949.158` (`VA-01`, `Real museum photograph · Cleveland Museum of Art 1949.158`)]
- **Tín hiệu âm thanh (Audio Cue):** [BGM-01 subtle museum drone + SFX-01 soft whoosh (0:00–0:02)]
- **Lời dẫn (Narration):**
  > Japanese carvers hollowed this lacquered wooden mask roughly thirteen centuries ago. [F-01]
  > Its title names a young boy from Persia, today's Iran. [F-02]
  > The mask represents a character in Japanese Buddhist theatrical performances. [F-02]
  > How did Persian artistry reach ancient Japan? [H-03]
#### Beat `B02` (0:18 - 0:29, 11 s · `20` từ ≈ `8.7 s`) — Two Local Objects, Uncertain Trails
- **Tín hiệu hình ảnh (Visual Cue):** [Split `split-compare` mask `1949.158` beside silver cup `1951.396` (`CMA 1951.396`), then full-bleed map `VA-19a` (`Three Cultural Regions · Persia, Tang China, Nara Japan`)]
- **Tín hiệu âm thanh (Audio Cue):** [BGM-01 steady + SFX-06 subtle metallic chime at cup reveal]
- **Lời dẫn (Narration):**
  > Set a Chinese silver cup beside it. [F-03]
  > Local workshops crafted both, yet Iranian artistic echoes appear across uncertain Asian routes. [H-03]
---

### Phân đoạn 2 (`SEQ-02`): Nara Riddle & Tang Silver Mirror (0:29 - 2:43)

#### Beat `B03` (0:29 - 0:52, 23 s · `41` từ ≈ `17.8 s`) — Hollow Helmet & Gigaku Temple Theater
- **Tín hiệu hình ảnh (Visual Cue):** [Hollow back `VA-01alt4`, caliper `28 × 21 × 18.5 cm` `VA-01alt5`, eye/nose/mouth loupe `VA-01alt1`, `VA-20a` (`1949.158` physical specs vs head)]
- **Tín hiệu âm thanh (Audio Cue):** [BGM-01 quiet under VO]
- **Lời dẫn (Narration):**
  > This mask was designed to surround an actor's head. [F-01]
  > Carvers hollowed solid wood into a twenty-eight-centimeter helmet covering an actor's crown and face. [F-01]
  > Small slits let actors see and breathe. [F-01]
  > It belonged to gigaku, an ancient tradition of masked theatrical dance. [F-07]
#### Beat `B04` (0:52 - 1:14, 22 s · `48` từ ≈ `20.9 s`) — Mimashi (612 CE) & Reconstructed Performances
- **Tín hiệu hình ảnh (Visual Cue):** [Timeline `VA-21a` (`612 -> 720 CE` on blurred mask `night-grade`), Baekje–Japan relay map `VA-19b`, Met ensemble `VA-13b`, `VA-01alt0`]
- **Tín hiệu âm thanh (Audio Cue):** [BGM-01 + SFX-02 soft chime at timeline mark]
- **Lời dẫn (Narration):**
  > An eighth-century chronicle, the Nihon shoki, records how gigaku reached Japan. [F-07]
  > In six twelve, a dancer named Mimashi arrived from Baekje on the Korean peninsula after studying in southern China. [F-07]
  > Later accounts suggest troupes paraded behind music before acting short mimes. [F-07]
  > Flutes, gongs, and waist-drums set stage tempo. [F-07]
#### Beat `B05` (1:14 - 1:36, 22 s · `44` từ ≈ `19.1 s`) — Sculptural Features, Open Origins & Crossing to Tang China
- **Tín hiệu hình ảnh (Visual Cue):** [Spotlight `spotlight` nose & eyes `VA-01alt1/alt2`, archive card `VA-21b` (`Unsigned pieces / Lost scripts`), map `VA-19a` crossing sea to `Chang'an`]
- **Tín hiệu âm thanh (Audio Cue):** [BGM-01 fades cleanly before SFX-02 transition cue]
- **Lời dẫn (Narration):**
  > Scholars of Japanese art notice high-bridged noses and deep-set eyes across many surviving gigaku masks. [I-01]
  > Those features suggest possible Central Asian roots before the theater traveled east. [I-01]
  > Original scripts vanished long ago. [H-02]
  > To trace sharper physical parallels, our trail crosses the sea to Chang'an. [H-03]
#### Beat `B06` (1:36 - 1:59, 23 s · `51` từ ≈ `22.2 s`) — The Tang Silver Stem Cup (1951.396)
- **Tín hiệu hình ảnh (Visual Cue):** [Studio reveal `VA-02` (`Tang Silver Stem Cup · early 700s · 9.0 × 7.3 cm · CMA 1951.396`), gilt interior `VA-02b`, loupe `loupe-inset` flared foot]
- **Tín hiệu âm thanh (Audio Cue):** [BGM Cue Reset #1: BGM-02 gentle piano & cello entrance]
- **Lời dẫn (Narration):**
  > In Tang China, scale narrows from giant wooden helmets to nine centimeters of silver. [F-03]
  > Hammered early in the eighth century, this tiny silver goblet gleams with a gilded interior bowl. [F-03]
  > Vessels of this type served tea and wine at elite tables. [F-03]
  > Cleveland curators trace its footed silhouette back to Sasanian Iran. [F-03]
#### Beat `B07` (1:59 - 2:22, 23 s · `51` từ ≈ `22.2 s`) — Sasanian Silver Precedents (400–600 CE)
- **Tín hiệu hình ảnh (Visual Cue):** [Comparative Sasanian silver: Hormizd plate `VA-06` (`CMA 1962.150`), ram plate `VA-11` (`Met 34.33`), split `VA-08` ewer & `VA-12` winged-horse plate (`Met 63.152`)]
- **Tín hiệu âm thanh (Audio Cue):** [BGM-02 steady + SFX-05 soft plate switch]
- **Lời dẫn (Narration):**
  > Museums in Cleveland and New York preserve earlier Iranian silver bowls. [F-13]
  > Between four hundred and six hundred, Sasanian workshops crafted ornate hunting plates and pouring ewers in raised gold. [F-13]
  > Trade networks carried those vessel styles east. [I-03]
  > Art historian Toh Sugimura observes that Iranian artistic influence in China peaked under Tang rule. [I-03]

#### Beat `B08` (2:22 - 2:43, 21 s · `43` từ ≈ `18.7 s` + 1.5 s lặng) — Chinese Workshop, Iranian Silhouette + Pause 1
- **Tín hiệu hình ảnh (Visual Cue):** [Split `split-compare` `VA-08` ewer vs `VA-02` `1951.396`, macro chased rim `VA-02b`, **Pause 1 (1.5 s hold `VA-02` Room Tone -36 dB)**, then Sasanian horse vessel `VA-09`]
- **Tín hiệu âm thanh (Audio Cue):** [BGM-02 drops for 1.5 s Room Tone (-36 dB) Pause 1 -> BGM-03 teaser]
- **Lời dẫn (Narration):**
  > Tang silversmiths, however, adapted Iranian models locally. [H-01]
  > Museum records identify this cup as Chinese work blending a Sasanian silhouette with fine chased decoration. [F-03]
  > Metal cups reveal only part of this exchange. [I-02]
  > Tang palace music figurines preserve an even closer match in painted clay. [I-02]
- **Ghi chú dựng (`vidkit`):** `Khoảng lặng 1`: `1.5 s` giữ Room Tone `-36 dB` sau câu *"...only part of this exchange."* (`video-retime`, tắt VO/SFX khi giữ cận chén bạc `1951.396`)

---

### Phân đoạn 3 (`SEQ-03`): Tang Orchestra, Contextual Trade & Timeline (2:43 - 5:19)

#### Beat `B09` (2:43 - 3:09, 26 s · `49` từ ≈ `21.3 s`) — The Tang Clay Harpist (1931.450)
- **Tín hiệu hình ảnh (Visual Cue):** [Ceramic figure `VA-03` (`Tang Harpist · mid-700s · 32.1 cm · CMA 1931.450`), round base detail, split `split-compare` + `spotlight` open front edge, pull-back `VA-03`]
- **Tín hiệu âm thanh (Audio Cue):** [BGM Cue Reset #2: BGM-03 rhythmic strings & cello + SFX-05 accent]
- **Lời dẫn (Narration):**
  > This thirty-two-centimeter ceramic musician comes from northern China in the mid-eighth century. [F-04]
  > Seated on a round base, she balances a curved harp upright against her shoulder and lap. [F-04]
  > The soundbox and lower rod meet at an angle, leaving the front of the frame open. [F-04]
  > Such harps held court prominence. [I-02]
#### Beat `B10` (3:09 - 3:31, 22 s · `47` từ ≈ `20.4 s`) — Met Musicians Ensemble Confirmation
- **Tín hiệu hình ảnh (Visual Cue):** [Wide pan Met four-musician ensemble `VA-13b` (`The Met 23.180.4–.7`), loupe lute `VA-15` (`23.180.4`), earlier Met harpist `VA-14` (`25.82.4`)]
- **Tín hiệu âm thanh (Audio Cue):** [BGM-03 steady under VO]
- **Lời dẫn (Narration):**
  > She was no rare solo curiosity. [F-14]
  > New York's Metropolitan Museum keeps four late seventh-century musicians performing as one group. [F-14]
  > One plucks that same pillarless harp beside companions carrying a pear-shaped lute and wooden clappers. [F-14]
  > Earlier figurines show that these instruments were already part of China's musical world. [F-14]
#### Beat `B11` (3:31 - 3:59, 28 s · `64` từ ≈ `27.8 s`) — Taq-e Bostan & Four-Part Harp Construction
- **Tín hiệu hình ảnh (Visual Cue):** [Archival photo `VA-23` (`Ṭāq-e Bostān` relief `Met 1977.683.59`), zoom boat harpists `VA-23b`, schematic `VA-20b` (`Soundbox, Lower Rod, Tailpiece & Two-Point Pin`)]
- **Tín hiệu âm thanh (Audio Cue):** [BGM-03 steady + SFX-02 boat relief chime]
- **Lời dẫn (Narration):**
  > Music historian Bo Lawergren traces this particular harp design to ancient Iran. [F-09]
  > Around six hundred CE, royal stone reliefs at Taq-e Bostan carved musicians playing upright harps inside hunting boats. [F-09]
  > Below the upright hollow soundbox runs a thin lower rod. [F-09]
  > A supporting tailpiece drops beneath the box to carry that rod, while a pin locks both parts together. [F-09]
  > That two-point brace became its signature. [F-09]
#### Beat `B12` (3:59 - 4:18, 19 s · `39` từ ≈ `17.0 s`) — Caravan World: Tang Camels (1967.147)
- **Tín hiệu hình ảnh (Visual Cue):** [Scale chart `VA-20c` (`9 -> 79.4 cm`), glazed camel `VA-04` (`CMA 1967.147 · 79.4 cm`), `VA-04b`, Met camel with saddlebags `VA-16b` (`Met 63.175.1`)]
- **Tín hiệu âm thanh (Audio Cue):** [BGM-03 + SFX-03 soft scale cue]
- **Lời dẫn (Narration):**
  > Crafts traveled alongside living caravan traffic. [I-04]
  > Towering nearly eighty centimeters tall, this Tang camel captures the scale of desert trade. [F-05]
  > Across Tang cities, imported styles rode in beside foreign merchants and fashions. [I-04]
  > New York keeps another with packed saddlebags. [F-14]
#### Beat `B13` (4:18 - 4:35, 17 s · `33` từ ≈ `14.3 s`) — Tang Status World: Sancai Horse (1955.295)
- **Tín hiệu hình ảnh (Visual Cue):** [Sancai horse `VA-05` (`CMA 1955.295 · 76.8 cm`), glaze macro `VA-05b`, `VA-05c`, split Met riders `VA-17` & `VA-18` (`Met 54.169 / 51.93`)]
- **Tín hiệu âm thanh (Audio Cue):** [BGM-03 steady + SFX-06 glaze shimmer]
- **Lời dẫn (Narration):**
  > Beside the camel stands a seventy-seven-centimeter horse in bright three-color sancai glaze. [F-06]
  > Three-color tomb statues signaled elite status. [I-05]
  > Glazed companion riders show how Tang artists pictured travelers arriving across Central Asian caravan routes. [I-04]
#### Beat `B14` (4:35 - 4:57, 22 s · `49` từ ≈ `21.3 s`) — Sasanian Coins & Sogdian Middlemen
- **Tín hiệu hình ảnh (Visual Cue):** [Paper map `VA-19c` (`12 Sasanian kings' silver coins -> Xi'an & Luoyang`), Sogdian hubs zoom, Sogdian silk `VA-10` (`CMA 1959.124`) & pearl roundel loupe]
- **Tín hiệu âm thanh (Audio Cue):** [BGM-03 + SFX-02 map waypoint cue]
- **Lời dẫn (Narration):**
  > Silver coins from twelve Sasanian kings trace travel across Xinjiang into Chang'an and Luoyang. [F-12]
  > The key overland traders were Sogdians from Iranian-speaking Central Asia. [F-12]
  > Letters near Dunhuang map their trading networks. [F-12]
  > Later Chinese records trace Sogdian settlements across Tang capitals, while woven Sogdian silk framed archers inside pearl roundels. [I-03]

#### Beat `B15` (4:57 - 5:19, 22 s · `51` từ ≈ `22.2 s`) — From Mimashi (612) to Sasanian Exile (651) & Tang Vogue
- **Tín hiệu hình ảnh (Visual Cue):** [Chronology timeline `VA-21c` (`612 Mimashi -> 618 Tang -> 630 Kentōshi -> 651 Sasanian collapse -> 670s Pērōz`), split `VA-06`/`VA-02`, map `VA-19a` out to East China Sea]
- **Tín hiệu âm thanh (Audio Cue):** [BGM-03 fades into SFX-03 soft ocean waves]
- **Lời dẫn (Narration):**
  > Decades after Mimashi introduced gigaku to Japan, upheaval struck Persia itself. [F-07, F-11]
  > When the Sasanian Empire fell in six fifty-one, exiled royal heir Peroz sought shelter at the Tang court. [F-11]
  > By the early eighth century, Iranian dress, music, and metalwork surged across Chang'an. [I-03, I-04]
  > Japan, meanwhile, maintained its own maritime connections with China. [F-16]
---

### Phân đoạn 4 (`SEQ-04`): Kentōshi, Shōsō-in & Delayed Epiphany (5:19 - 7:35)

#### Beat `B16` (5:19 - 5:42, 23 s · `51` từ ≈ `22.2 s`) — Kentōshi Maritime Missions & Multi-Path Relay
- **Tín hiệu hình ảnh (Visual Cue):** [Paper map `VA-19d` (`Documented Kentōshi missions 630–838 CE` + `Possible transmission paths`), zoom Nara, relay diagram `VA-20d` (`H-03`), split `VA-01alt2` & `VA-03`]
- **Tín hiệu âm thanh (Audio Cue):** [BGM Cue Reset #3: BGM-04 reflective strings + SFX-03 gentle sea ambience]
- **Lời dẫn (Narration):**
  > Between six thirty and eight thirty-eight, Japanese envoys called Kentoshi crossed the East China Sea. [F-16]
  > Returning delegations brought Buddhist texts, city grids, palace music, and craft traditions home. [F-16]
  > Multiple routes overlapped across land and sea. [H-03]
  > Surviving records cannot prove which exact path carried any single motif from Iran to Japanese temples. [H-03]

#### Beat `B17` (5:42 - 6:03, 21 s · `45` từ ≈ `19.6 s`) — Todai-ji, Shoso-in & the 752 CE Masks
- **Tín hiệu hình ảnh (Visual Cue):** [Mask `VA-01alt0` (`Nara Period`), stats `VA-21d` (`>200 masks survive`), `VA-01alt1/alt5` clarifying **752 CE Todai-ji/Shōsō-in masks** wear (`SF-05`) vs `CMA 1949.158`]
- **Tín hiệu âm thanh (Audio Cue):** [BGM-04 steady + SFX-08 subtle temple bell resonance]
- **Lời dẫn (Narration):**
  > Over two hundred early gigaku masks endure in Japan. [F-08]
  > Many belong to Todai-ji, Nara's great Buddhist temple, and its Shoso-in treasury. [F-08, F-15]
  > Masks made for seven fifty-two temple ceremonies bear widened eyeholes and stitched holes from heavy wear. [F-08]
  > Cleveland's mask belongs to that same Nara world. [F-01]
#### Beat `B18` (6:03 - 6:26, 23 s · `49` từ ≈ `21.3 s`) — 756 CE Royal Dedication & Shoso-in Kugo Harps
- **Tín hiệu hình ảnh (Visual Cue):** [CC0 exterior `VA-24` (`Shōsō-in Storehouse, Todai-ji, Nara`), timeline `VA-21e` (`756 CE Empress Kōmyō ~650 treasures`), `VA-27b` (`Shōsō-in Kugo archival plate 1900`)]
- **Tín hiệu âm thanh (Audio Cue):** [BGM-04 deepening gently]
- **Lời dẫn (Narration):**
  > Four years later, Empress Komyo placed an extraordinary gift inside that elevated timber storehouse. [F-15]
  > In seven fifty-six, she dedicated roughly six hundred fifty of Emperor Shomu's possessions to Todai-ji's Great Buddha. [F-15]
  > Imperial seals guarded the collection for centuries. [F-15]
  > Alongside royal gifts, Shoso-in preserved rare wooden angular harps called kugo. [F-15]
#### Beat `B19` (6:26 - 6:57, 31 s · `55` từ ≈ `23.9 s`) — Climax: Iranian Depictions vs. Surviving Shoso-in Wood
- **Tín hiệu hình ảnh (Visual Cue):** [Harp schematic `VA-20b`, contrast plate `VA-20e` (`Depicted in Iran` vs `Surviving 8th-c. kugo fragments`), split `VA-23b` (`Taq-e Bostan`) vs `VA-27c` (`Shōsō-in Kugo Meiji Restored Replica · 1900 Plate, PD`), push-in `VA-27c` fading BGM]
- **Tín hiệu âm thanh (Audio Cue):** [BGM-04 swells gently on Climax then fades completely to zero before Pause 2]
- **Lời dẫn (Narration):**
  > In Iran, ancient reliefs record the shape of these instruments. [F-09]
  > But in Japan, something more tangible survives. [F-10]
  > Lawergren identified the same distinctive construction in eighth-century harps preserved at Nara: a descending support and a pin securing the lower rod at two points. [F-10]
  > A design recorded in Iranian stone can still be recognized in Japanese wood. [F-10]
#### Beat `B20` (6:57 - 7:17, 20 s · `38` từ ≈ `16.5 s` + 2.0 s lặng) — Pause 2 & The Opposite Maritime Current (9th c.)
- **Tín hiệu hình ảnh (Visual Cue):** [**Pause 2 (2.0 s hold `VA-01alt0 + VA-03` Room Tone -36 dB)**, paper map `VA-19e` (westward 9th-c. porcelain route) & split `VA-25` (`CMA 1918.470`) vs `VA-26` (`CMA 1915.304`)]
- **Tín hiệu âm thanh (Audio Cue):** [2.0 s Room Tone (-36 dB) Pause 2 -> BGM-04/SFX-03 sea wave -> BGM Cue Reset #4: BGM-05 outro]
- **Lời dẫn (Narration):**
  > The exchange also moved in the opposite direction. [F-17]
  > By the ninth century, fine Chinese white porcelain sailed westward across sea lanes to Iraq and Iran. [F-17]
  > Local potters answered with bright white tin-glazed ceramic dishes inspired by Chinese wares. [F-17]
- **Ghi chú dựng (`vidkit`):** `Khoảng lặng 2`: `2.0 s` giữ Room Tone `-36 dB` ở đầu `B20` sau cao trào Lawergren trước câu *"The exchange also moved..."* (`video-retime`, tắt VO/SFX)

#### Beat `B21` (7:17 - 7:35, 18 s · `38` từ ≈ `16.5 s`) — Unknown Makers & Unseen Hands
- **Tín hiệu hình ảnh (Visual Cue):** [Five-object grid `VA-20f` (`Five Objects · Craftsmen Unknown`), archive limits `VA-21b` (`Unattributed Museum Pieces / Lost Scripts`)]
- **Tín hiệu âm thanh (Audio Cue):** [BGM-05 calm acoustic outro bed]
- **Lời dẫn (Narration):**
  > Still, history keeps much in shadow. [U-01]
  > The names of the craftsmen behind these five objects remain unknown. [U-01]
  > We cannot trace every workshop or count the hands that reshaped each design before it reached Japan. [H-03]
  > Only the objects speak. [U-01]
---

### Phân đoạn 5 (`SEQ-05`): Fast Landing, End-Screen Window & Silent Card (7:35 - 8:11)

#### Beat `B22` (7:35 - 7:53, 18 s · `41` từ ≈ `17.8 s`) — Takeaway: Objects Outliving Empires
- **Tín hiệu hình ảnh (Visual Cue):** [Split `split-compare` pairing `VA-02b` (`1951.396`) & `VA-01alt1` (`1949.158`), pull-back `VA-20f` five-object grid (`Five Objects · Craftsmen Unknown`)]
- **Tín hiệu âm thanh (Audio Cue):** [BGM-05 steady gentle resolution]
- **Lời dẫn (Narration):**
  > A museum label marks where an object was finished, not every tradition folded inside. [I-06]
  > Chinese silver holds an Iranian silhouette. [F-03]
  > Japanese wood preserves both a Persian theatrical character and traces of an Iranian musical tradition. [F-02, F-10]
  > Empires fell, yet shared designs endured. [I-06]
#### Beat `B23` (7:53 - 8:11, 18 s · `30` từ ≈ `13.0 s` + 3.5 s lặng) — Artifact-Anchored Question & End-Screen Window
- **Tín hiệu hình ảnh (Visual Cue):** [S75 (`VA-04 + VA-05b`), **final `15 s` End-Screen pocket clear**: `S76` left `VA-22a` question card (`Right x=1228..1920 CLEAR`) + `S77` **`3.5 s` SILENT `end-card` `VA-22`** (`0` VO, `0` SFX `D-156`)]
- **Tín hiệu âm thanh (Audio Cue):** [VO ends 3.5 s before fade-out; BGM-05 fades cleanly through SILENT `end-card` End Card (0 VO, 0 SFX per D-156)]
- **Lời dẫn (Narration):**
  > Across deserts, courts, and open sea, shared designs adapted quietly across countless distant workshops. [H-03]
  > Between the Nara mask, the silver cup, and the angular harp, which connection surprised you most? [F-03]
- **Ghi chú dựng (`vidkit`):** `end-card` Im lặng `3.5 s` cuối (`8:07.5–8:11.0`): `0` VO, `0` SFX theo `D-156`; vùng phải `1228..1920 px` trống sạch suốt `15 s` cuối (`7:56–8:11`) cho YouTube End-Screen `AA-24`

---

**Bàn giao phần kết và nguồn:** Kết thúc lời đọc trước giây `8:07.5` trên `S76` (`VA-22a`: câu hỏi mở `CH-12` neo vào 3 vật chứng *Nara mask, silver cup, angular harp*), tiếp bằng `3.5 s` thẻ hồ sơ bảo tàng hai lớp `end-card` (`VA-22`, im lặng hoàn toàn không VO/SFX theo `[D-156]`), toàn bộ `15 s` cuối (`7:56–8:11`) chừa vùng phải sạch cho YouTube End-Screen (`AA-24`), kèm bình luận ghim tóm nguồn sạch ở `Publish-Pack.md`.

---

## 2b. Kiểm toán Giả định Khán giả & Chuẩn chứng cứ (`AA-01`..`AA-24`, [GUIDE_VOICEOVER_WRITING §2b](../../../../../../Documentary-System/common/guides/GUIDE_VOICEOVER_WRITING.md))

| Mã `AA-nn` | Vị trí (`Beat / Câu`) | Kiểm tra & Phát hiện từ góc nhìn khán giả lần đầu / đối chứng nguồn | Mức độ | Xử lý trong Rev 3 & Bàn giao Tầng 6–7 |
| :---: | :---: | :--- | :---: | :--- |
| `AA-01`..`AA-12` | `B01`–`B23` | Khán giả lần đầu cần biết Ba Tư = Iran hiện nay, *gigaku* là kịch mặt nạ lễ chùa, *sancai* là gốm 3 màu, *Kentōshi* là sứ đoàn Nhật sang Đường, và thuật ngữ *kugo* phải có mặt trước cao trào `B19`. | `High` | **Đã xử lý sạch:** Giải thích *Persia, today's Iran* ngay `B01`; *gigaku* ở `B03`; *Sasanian Empire* ở `B06`; *Sogdians* ở `B14`; *Kentōshi* ở `B16`; *kugo* ở `B18` trước `B19`. |
| `AA-13` | `B01` | Bản cũ viết *"inside an eighth-century Japanese gallery"* khiến hiểu nhầm phòng trưng bày có từ thế kỷ VIII dù `CMA 1949.158` hiện `not on view`. | `High` | **Đã xử lý sạch:** Đổi mở đầu thành *"Workers in Japan carved this wooden mask thirteen centuries ago"* — không gán trưng bày gallery. |
| `AA-14` | `B01`, `B05` | Tách *Character* vs *Maker* không lặp lời; bỏ acronym `JAANUS` ở `B05`. | `High` | **Đã xử lý sạch:** `B01` cô đọng 4 câu (`37` từ); `B05` dùng *"Scholars of Japanese art"* và giữ bất định gốc Trung Á. |
| `AA-15` | `B02`, `B06`, `B08` | `B02` không tự khẳng định *distinct routes*; `B06` không quy công dụng cá biệt cho riêng `1951.396`. | `Critical` | **Đã xử lý sạch (`Critical #1, #2`):** `B02` nhấn thợ địa phương chế tác & tuyến truyền còn mở (*uncertain Asian routes*); `B06` dùng *"Vessels of this type served tea and wine at elite tables"*. |
| `AA-16` | `B12`–`B13` | Dùng tượng lạc đà & ngựa kể thế giới giao thương thay vì đọc nhãn phân loại nội bộ ra thành lời. | `High` | **Đã xử lý sạch (`Editorial`):** Xóa câu *"historical context rather than direct proof"* và *"digital text blank"*; kể tự nhiên quy mô thương lộ Đường & bộ yên thồ. |
| `AA-17` | `B04`, `B15`–`B16` | Giữ trình tự `612 → 651` tự nhiên không đọc *"separate clocks"* kiểu kiểm toán. | `Critical` | **Đã xử lý sạch (`Editorial`):** `B15` chuyển sang trình tự lịch sử tự nhiên (*Decades after Mimashi... When the Sasanian Empire fell in six fifty-one...*); bản đồ `VA-19` giữ đa nhánh. |
| `AA-18` | `B03`, `B09`–`B11`, `B17`–`B19` | Bỏ `paulownia` & `4×` mơ hồ ở `B03`; giản lược định nghĩa đàn ở `B09`; phân biệt 4 phần *soundbox, rod, descending support, pin* ở `B11`/`B19`; làm rõ Tōdai-ji & Shōsō-in (`B17–B18`) và trình bày trung thực bản phục chế thời Meiji `1900 PD` của *kugo* (`VA-27b/27c`). | `High` | **Đã xử lý sạch (`Critical #3, #6` & `Final Polish`):** `B09`/`B11`/`B19` dùng mô tả trực quan thống nhất; `B17` tách rõ nhóm `752` với `1949.158`; `S63`/`S66`/`S67` ghi chú rõ bản ảnh `1900` là **Meiji-era restored replicas** dựa trên mảnh gỗ TK 8 tại Shōsō-in (`Public Domain`). |
| `AA-19` | `B19`, `B21`–`B22` | Bỏ tuyệt đối hóa *"never physically survived"* & *"only from stone reliefs"* ở `B19`; bỏ suy đoán *"carries a maker's signature"* ở `B21` (không suy diễn vắng chữ ký vật lý từ việc thiếu dữ liệu danh mục) & bỏ *"without crossing swords"* ở `B22`. | `Critical` | **Đã xử lý sạch (`Final Polish`):** `B19` neo trực diện vào đối chứng phù điêu Iran ↔ đàn gỗ Nara thế kỷ 8 theo Lawergren; `B21` giữ đúng *"The names of the craftsmen behind these five objects remain unknown"* khớp `U-01`; `B22` kết bằng *"Japanese wood preserves both a Persian theatrical character and traces of an Iranian musical tradition."* |
| `AA-20` | Toàn bài | Loại bỏ từ *"western"* / *"the west"* mơ hồ trên kênh tiếng Anh quốc tế. | `Medium` | **Đã kiểm soát:** Dùng *Iranian*, *Persian*, *Central Asian* trong toàn kịch bản. |
| `AA-21` | `B12`, `B15`, `B19`, `B21`–`B22` | Gỡ sạch *audit-to-narration leakage* & câu meta AI cả ở lời đọc lẫn đồ họa `VA-20e/f`, `VA-21b`, `VA-22`. | `High` | **Đã kiểm soát (`P1`):** Giữ giọng quan sát bảo tàng điềm tĩnh của AMN-8, xóa sạch mã nội bộ khỏi màn hình & lời thoại. |
| `AA-22` | §1 & `05b` | Đồng bộ Pass Log (sửa mốc `62` từ sai sang `57` trước polish rồi chốt `58`), đối chiếu `87` câu thống nhất, sửa `Taikōji` và đồng bộ `05b`. | `High` | **Đã đồng bộ:** **`1015` từ** (`324 + 544 + 147`), **`87` câu** (`check_narration.py`), `Taikōji` có mặt ở `05b` & `VA-22`. |
| `AA-23` | §2c bên dưới | Tính lại thời lượng chỉ cho các Beat vừa chỉnh theo tốc độ khóa `138 WPM`, tách rõ thời lượng đọc tính toán, khoảng lặng dự kiến và biên độ nhịp thở chưa phân bổ. | `High` | **Đã đồng bộ:** Bảng `§2c` giữ nguyên khung `491.0 s` (`8:11`, thời lượng tự nhiên theo `D-163`), tách rạch ròi `441.3 s` lời + `7.0 s` lặng dự kiến + `+42.7 s` biên độ chưa phân bổ (`>= +0.2 s/beat`). |
| `AA-24` | `S01..S77` | Hiển thị số hiệu kiểm kê bảo tàng ở lần xuất hiện đầu và mở vùng End-Screen `15 s` cuối (`7:56–8:11`, giữ `3.5 s` `end-card` im lặng). | `High` | **Đã bàn giao Layer 6:** `VA-01..05` & `VA-25..26` giữ mã CMA/Met ở lần đầu xuất hiện; `S75–S77` (`15 s` cuối) chừa sạch vùng phải cho YouTube End-Screen. |

---

## 2c. Bảng Kiểm toán Thời lượng Từng Beat ở Tốc độ Khóa `138 WPM` (`AA-23`, Pre-TTS Estimate)

| Beat | Đoạn | Khung giây (`04`) | Thời lượng khung (`Budget`) | Số từ thực | Thời lượng đọc tính toán (`÷ 2.30`) | Khoảng lặng / Thẻ kết dự kiến | Tổng tính toán (`đọc + lặng`) | Biên độ nhịp chưa phân bổ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `B01` | `SEQ-01` | `0:00 - 0:18` | `18 s` | `38` | `16.5 s` | `0.0 s` | `16.5 s` | `+1.5 s` |
| `B02` | `SEQ-01` | `0:18 - 0:29` | `11 s` | `20` | `8.7 s` | `0.0 s` | `8.7 s` | `+2.3 s` |
| `B03` | `SEQ-02` | `0:29 - 0:52` | `23 s` | `41` | `17.8 s` | `0.0 s` | `17.8 s` | `+5.2 s` |
| `B04` | `SEQ-02` | `0:52 - 1:14` | `22 s` | `48` | `20.9 s` | `0.0 s` | `20.9 s` | `+1.1 s` |
| `B05` | `SEQ-02` | `1:14 - 1:36` | `22 s` | `44` | `19.1 s` | `0.0 s` | `19.1 s` | `+2.9 s` |
| `B06` | `SEQ-02` | `1:36 - 1:59` | `23 s` | `51` | `22.2 s` | `0.0 s` | `22.2 s` | `+0.8 s` |
| `B07` | `SEQ-02` | `1:59 - 2:22` | `23 s` | `51` | `22.2 s` | `0.0 s` | `22.2 s` | `+0.8 s` |
| `B08` | `SEQ-02` | `2:22 - 2:43` | `21 s` | `43` | `18.7 s` | `1.5 s` | `20.2 s` | `+0.8 s` |
| `B09` | `SEQ-03` | `2:43 - 3:09` | `26 s` | `49` | `21.3 s` | `0.0 s` | `21.3 s` | `+4.7 s` |
| `B10` | `SEQ-03` | `3:09 - 3:31` | `22 s` | `47` | `20.4 s` | `0.0 s` | `20.4 s` | `+1.6 s` |
| `B11` | `SEQ-03` | `3:31 - 3:59` | `28 s` | `64` | `27.8 s` | `0.0 s` | `27.8 s` | `+0.2 s` |
| `B12` | `SEQ-03` | `3:59 - 4:18` | `19 s` | `39` | `17.0 s` | `0.0 s` | `17.0 s` | `+2.0 s` |
| `B13` | `SEQ-03` | `4:18 - 4:35` | `17 s` | `33` | `14.3 s` | `0.0 s` | `14.3 s` | `+2.7 s` |
| `B14` | `SEQ-03` | `4:35 - 4:57` | `22 s` | `49` | `21.3 s` | `0.0 s` | `21.3 s` | `+0.7 s` |
| `B15` | `SEQ-03` | `4:57 - 5:19` | `22 s` | `51` | `22.2 s` | `0.0 s` | `22.2 s` | `-0.2 s` |
| `B16` | `SEQ-04` | `5:19 - 5:42` | `23 s` | `51` | `22.2 s` | `0.0 s` | `22.2 s` | `+0.8 s` |
| `B17` | `SEQ-04` | `5:42 - 6:03` | `21 s` | `45` | `19.6 s` | `0.0 s` | `19.6 s` | `+1.4 s` |
| `B18` | `SEQ-04` | `6:03 - 6:26` | `23 s` | `49` | `21.3 s` | `0.0 s` | `21.3 s` | `+1.7 s` |
| `B19` | `SEQ-04` | `6:26 - 6:57` | `31 s` | `55` | `23.9 s` | `0.0 s` | `23.9 s` | `+7.1 s` |
| `B20` | `SEQ-04` | `6:57 - 7:17` | `20 s` | `38` | `16.5 s` | `2.0 s` | `18.5 s` | `+1.5 s` |
| `B21` | `SEQ-04` | `7:17 - 7:35` | `18 s` | `38` | `16.5 s` | `0.0 s` | `16.5 s` | `+1.5 s` |
| `B22` | `SEQ-05` | `7:35 - 7:53` | `18 s` | `41` | `17.8 s` | `0.0 s` | `17.8 s` | `+0.2 s` |
| `B23` | `SEQ-05` | `7:53 - 8:11` | `18 s` | `30` | `13.0 s` | `3.5 s` | `16.5 s` | `+1.5 s` |
| **Tổng** | `5 SEQ` | **`0:00 - 8:11`** | **`491.0 s`** | **`1015`** | **`441.3 s`** | **`7.0 s`** *(dự kiến)* | **`448.3 s`** | **`+42.7 s`** *(~`1.86 s/beat`)* |

---

## 3. Rà soát Tiêu chuẩn Cổng QG-5 (Evaluation Matrix)

<!-- REQUIRED: SCRIPT_EVALUATION_CHECKLIST -->
- [x] `[QG5-CRIT-1]` (`[RULE-05-PASS-LOG]`): Pass Log ghi đủ các lượt viết (`Pass A`, `Pass B`, `Pass C Rev 2`, `Pass C+ Rev 3 + Final Polish`) kèm ngày hoàn thành, số từ chính xác và ghi chú cụ thể, `0` dòng gộp lỗi (`AA-22`).
- [x] `[QG5-CRIT-2]` (`Format Runtime Fit` & `AA-23`): Thời lượng ước tính **`8:11`** (`491.0 s`: `441.3 s` lời tính toán + `7.0 s` lặng dự kiến + `+42.7 s` biên độ chưa phân bổ) là thời lượng tự nhiên theo nội dung & bằng chứng dưới **[D-163](../../../../../../Decisions/D-163_remove-long-form-duration-cap-natural-runtime.md)** (khung `8–15 phút` cũ của `D-114` không còn ràng buộc); `SEQ-01` sửa từ mốc `57` từ trước chỉnh sửa lên **`58` từ `<= 80`**, `SEQ-05` `36 s <= 50 s`. *(Ghi chú: `B15` `51` từ = `22.2 s` vượt `0.2 s` trên khung `22 s` ước tính trước TTS; khi có giọng thật ở Tầng 8 thời lượng khung sẽ co giãn theo độ dài thực của file `.wav`.)*
- [x] `[QG5-CRIT-3]` (`[RULE-05-TAGGING]`, `[RULE-05-LEVEL-FREEZING]`): `100%` mệnh đề gắn mã `[F-n]`, `[I-n]`, `[H-n]`, `[U-n]` khớp `02_SOURCE_DOSSIER.md` (`AA-15..19`); `[I-n]` dùng Spoken Alias `<= 5` từ (*"Scholars of Japanese art"*, *"Art historian Toh Sugimura"*, *"Cleveland Museum curators"* — đã bỏ tham chiếu cũ tới `JAANUS`).
- [x] `[QG5-CRIT-4]` (`[RULE-05-NO-FABRICATION]`): `0` bịa đặt tâm lý `[RED-03]`; giữ rõ giới hạn tư liệu cho mặt nạ `752` Shōsō-in vs `1949.158`, lạc đà `1967.147` (`description: null`), và tên thợ thủ công 5 hiện vật Cleveland chưa rõ trong hồ sơ tra cứu (`U-01`: không suy diễn vắng chữ ký vật lý từ dữ liệu danh mục).
- [x] `[QG5-CRIT-5]` (`[RULE-05-PRONUNCIATION]`): `05b_VOICE_PRODUCTION.md` cấp đủ `/IPA/` cho 100% tên riêng & thuật ngữ (kể cả *Baekje*, ***Taikōji*** `/taɪˈkoʊdʒiː/`, *kugo*, *Taq-e Bostan*, *Sogdian*, đã gỡ bỏ mục `JAANUS` không đọc trong kịch bản).
- [x] `[QG5-CRIT-6]` (`[RULE-05-ALTERNATIVES]`): Có 2 phương án mở đầu thực sự khác biệt cho `B01` tại §1b kèm đánh đổi & phương án khuyến nghị.
- [x] `[QG5-CRIT-7]` (`[RULE-05-AI-DELIVERY]`): `05` và `05b` sạch thẻ cấm (`strip_voice_tags.py` exit `0`), `05b` bỏ sạch `[F-n]` và tách riêng 2 khoảng lặng dự kiến `video-retime` (`1.5 s`, `2.0 s`) + thẻ kết `3.5 s` im lặng (`D-156`).
- [x] `[QG5-CRIT-8]` (`Step 0 Public Evidence & CTA Handoff`): Câu hỏi kết `CH-12` neo vào đúng 3 vật chứng (*Nara mask, silver cup, angular harp*) và bàn giao đầy đủ nguồn cho `Publish-Pack.md`.
- [x] `[QG5-CRIT-9]` (`[RULE-05-ORAL-SYNTAX]` & Format Retention Check): `check_narration.py` đo **`87` câu**, câu dài nhất `25 <= 25` từ, `2 <= 2` câu hỏi, `0` AI cliché, `0` *"western"* mơ hồ; `1 REVIEW` tại `NR-11` (`S36–39` `13/15/13/12` & `S57–60` `13/9/15/13` `M×4`) được bảo lưu có chủ ý để giữ nguyên văn chỉ định ở `B10/B11/B15` và đã có biến thiên độ dài thực tế `9–15` từ.
- [x] `[QG5-CRIT-10]` (`[RULE-05-AUDIENCE-ASSUMPTION-AUDIT]`): Kiểm toán các điểm thực chất đã xác minh ở §2b & §2c (`Critical #1–7`, `Final Targeted Polish`, chống rò rỉ audit, `1015` từ, `87` câu), và bàn giao tư liệu `VA-27b/27c` + đồ họa đồng bộ `Taikōji` / `Craftsmen Unknown` sang Tầng 6. *(Trạng thái giải quyết toàn bộ `AA-01..24` chốt theo kiểm định cuối ở Tầng 7–8.)*
