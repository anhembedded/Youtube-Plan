# 05 — Kịch bản Hoàn chỉnh (Full Script · Bản dài 16:9 Tiếng Anh)

<!-- SCHEMA: FULL_SCRIPT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, LANG_ROLE, NICHE_NAME, DATE, STATUS -->
- **Video:** How Persian Art Hid Inside Tang China & Nara Japan (`silk-road-persia-tang-nara-2026`)
- **Định dạng:** Bản dài 16:9 (`10:30` = `630 s`) <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Giọng kể & Nhịp độ Khóa theo Định dạng (`ACTIVE_SCRIPT_PROFILE`):** **`Profile B: Long 16:9`** *(0–30s xác nhận Title/Thumbnail · Conversational Tension ~80% + Climax ~20% · Re-hook mở vòng tò mò ở mỗi điểm chuyển Sequence · tương phản nhịp sóng `S/M/L` trần `25` từ · thoát nhanh `SEQ-05 <= 50 s`)*
- **Ngôn ngữ:** Tiếng Anh <!-- ENUM: "Tiếng Anh", "Tiếng Việt" -->
- **Vai trò ngôn ngữ:** Ngôn ngữ nguồn (Source Language) <!-- ENUM: "Ngôn ngữ nguồn (Source Language)", "Ngôn ngữ chuyển thể theo D-127" -->
- **Ngách:** AMN-8 — Museum Object Stories (Objects of Asia)
- **Ngày lập:** 2026-11-26 <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-5`
- **Trạng thái:** 🟢 Pass (QG-5) <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-5)" -->

---

## 1. Nhật ký Ba Lượt Viết & Sàng lọc Nhịp câu (Pass Log & `check_narration.py` Vector)

<!-- REQUIRED: THREE_PASS_LOG_TABLE -->
<!-- RULES: Pass A (Structure, Open Loops & Evidence) -> Pass B (Conversational Tension & Spoken Aliases <=5 words) -> Pass C (Compression & S/M/L Rhythm Contrast). -->

| Lượt viết (Pass) | Mục tiêu trọng tâm | Số từ thực tế | Tốc độ WPM ước tính | Ngày hoàn thành | Ghi chú thay đổi & Kiểm định |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Pass A: Structure, Loops & Evidence** | Khớp 100% `23` beats (`04_STORY_ARCHITECTURE.md`), thực thi `[OPEN-Q1]`, `[RE-HOOK-1..3]`, `[PAYOFF-Q1]` và gắn mã `[F/I/H/U]` | `1,406` | `140` | 2026-11-26 | Dựng đủ 5 phân đoạn (`SEQ-01..05`) với 2 khoảng lặng Blueprint + thẻ kết im lặng `FX-21`. |
| **Pass B: Conversational Tension** | Chỉnh văn tai (`EN-1..EN-9`), khóa *Spoken Alias `<= 5` từ* cho mọi `[I-n]` / `[H-n]`, bảo vệ ràng buộc `DEF-01..04` | `1,338` | `138` | 2026-11-26 | Loại bỏ mở đầu kiểu *"Look closely / Notice"*, sửa nhầm *kugo*, chuyển câu hỏi giữa bài thành tuyên bố mở vòng tò mò (`NR-7`). |
| **Pass C (Rev 2 · `VD-05` + Owner Voice Polish)** | Giảm tải tri thức nền (định nghĩa *gigaku*, *stem cup*, *Sasanian*, *Sogdians*, *Kentōshi*, đưa *kugo* lên `B18`), đồng bộ văn phong biên tập của Owner (`B01–B23`) giữ chuẩn `[RED-01..03]` & khớp hình `VA-20b`/`S40`/`VA-22a` | `1,247` | `135–140` | 2026-11-27 | Đồng bộ `1:1` với `05b_VOICE_PRODUCTION.md`; `check_narration.py` đạt `0 REVIEW`, `SEQ-05` khoảng `~40 s <= 50 s`. | Giảm tải tri thức nền (định nghĩa *gigaku*, *stem cup*, *Sasanian*, *Sogdians*, *Kentōshi*, đưa *kugo* lên `B18`), tinh chỉnh văn tai theo bản biên tập của Owner (`B01–B23`) giữ chuẩn `[RED-01..03]` & khớp hình `VA-20b`/`S40`/`VA-22a` | `1,227` | `135–140` | 2026-11-27 | Đồng bộ `1:1` giữa `05_SCRIPT.md` và `05b_VOICE_PRODUCTION.md`; `check_narration.py` đạt `0 REVIEW`, `SEQ-05` dài `44 s <= 50 s`. |

- **Tổng số từ bản hoàn thiện:** `1,247` từ *(khớp 1:1 Track A `430` + Track B `652` + Track C `165` trong `05b_VOICE_PRODUCTION.md`).*
- **Thời lượng đọc dự kiến (`words ÷ 138 WPM × 60 + khoảng nghỉ`):** `10:30` (`542.2 s` lời nói ở `138` WPM = `9:02.2` + `1.5 s` Khoảng lặng 1 + `2.0 s` Khoảng lặng 2 + `3.5 s` thẻ kết `FX-21` + `80.8 s` nhịp thở chuyển cảnh/bản đồ/đối chứng hình ảnh = **`630.0 s`**; `SEQ-05` `78` từ ~`40.4 s <= 50 s`).
- **Tốc độ đọc tham chiếu (WPM):** `135–140` WPM (giọng Anh bản dài `130–155` WPM).
- **Vector độ dài câu từ `check_narration.py` (`Sentence lengths:`):** `11 14 18 14 7 16 11 16 17 9 16 13 6 13 13 16 13 20 10 6 17 16 17 10 15 14 19 8 18 8 16 7 7 9 11 12 17 16 15 6 14 16 14 14 16 18 18 6 20 17 16 13 16 7 15 6 17 15 17 12 12 16 18 10 19 15 18 7 15 13 16 13 17 9 15 7 11 10 17 22 9 22 7 21 9 19 20 19 5 16 18` *(`91` câu · `0` câu > 25 từ · `0 REVIEW` across `NR-1..NR-11`).*

---

## 1b. Lựa chọn Mở màn (`>= 2` Opening Options — `B01`, `0:00–0:20`)

| Phương án | Nội dung Mở màn (`B01`) | Đánh đổi (`Packaging Bridge` & Tai nghe) | Khuyến nghị |
| :--- | :--- | :--- | :---: |
| **Option A** | **Mở trực diện từ nghịch lý mặt nạ gỗ Nara (`1949.158`) kèm ranh giới vai diễn:** *"Ancient Persia rarely comes to mind inside an eighth-century Japanese gallery. Yet performers in Nara once wore this painted wooden mask over their entire heads. Cleveland Museum curators identify the role as Young Persian Boy, a character who mimes prayers toward the Buddha. The title describes the performer on stage, not the person who carved the mask."* | Khớp trực tiếp Title & Thumbnail ở giây `0–15`, tránh hiểu nhầm rằng đây là chân dung người Ba Tư thật hoặc hiện vật chạm tại Iran (`VD-05`), vẫn gọn trong `20 s`. | 🟢 **Khuyến nghị** |
| **Option B** | **Mở bằng câu khẳng định vĩ mô về Con đường Tơ lụa:** *"Most museum timelines picture the Silk Road carrying Chinese silk toward the West. Yet across Chinese royal tombs and Japanese temple storehouses, Persian art kept reappearing centuries after its homeland fell."* | Rõ luận điểm lớn từ đầu, nhưng chậm lộ mặt nạ `1949.158` trên thumbnail trong 10 giây đầu và mang âm sắc bài giảng hơn dẫn chuyện vật chứng (`CH-6`). | ⚪ Dự phòng |

---

## 2. Kịch bản Chi tiết từng Cảnh (Scene-by-Scene Script — `23` Beats)

### Phân đoạn 1 (`SEQ-01`): Click-Promise Hook & Paradox (`0:00 - 0:38`)

#### Beat `B01` (0:00 - 0:20) — A Persian Role in Nara Wood (`[OPEN-Q1]`)
- **Tín hiệu hình ảnh (Visual Cue):** `VA-01` (`1949.158`) chính diện đẩy cận chậm; dòng nhãn sạch `"Real museum photograph · Cleveland Museum of Art"` ở `0–3 s`.
- **Tín hiệu âm thanh (Audio Cue):** Tiếng gỗ chạm trầm nhẹ (`SFX-01`) đánh thức tai ở `0:00`; nền `BGM-01` vào êm `-24 dB`.
- **Lời dẫn (Narration):**
  > "Ancient Persia rarely comes to mind inside an eighth-century Japanese gallery. [F-01, F-02]
  > Yet performers in Nara once wore this painted wooden mask over their entire heads. [F-01, SF-01]
  > Cleveland Museum curators identify the role as Young Persian Boy, a character who mimes prayers toward the Buddha. [F-02, SF-06]
  > The title describes the performer on stage, not the person who carved the mask." [F-02, U-01]

#### Beat `B02` (0:20 - 0:38) — The Silver Twin & Central Question (`[ESCALATE-Q1]`)
- **Tín hiệu hình ảnh (Visual Cue):** Song khung `FX-06` đặt `VA-01` cạnh chén bạc Đường `VA-02` (`1951.396`), sau đó hé `VA-19a` bản đồ 3 vùng neo (*Sasanian Persia · Chang'an · Nara*).
- **Tín hiệu âm thanh (Audio Cue):** Nhấn nhẹ `SFX-06` khi chén bạc xuất hiện bên khung phải.
- **Lời dẫn (Narration):**
  > "That Nara mask does not stand alone. [F-01, F-03]
  > Place an eighth-century Chinese silver cup beside it, and the same western thread begins to appear. [F-03]
  > None of these objects needs to have been made in Persia. [H-01]
  > Chinese and Japanese workshops adopted foreign subjects, forms, and instruments, then reworked them into local traditions. [F-03, H-01, I-03]
  > How did those western forms take root in Tang China and Nara Japan, and survive centuries afterward?" [F-01, F-03, F-15]

---

### Phân đoạn 2 (`SEQ-02`): Nara Riddle & Tang Silver Mirror (`0:38 - 3:28`)

#### Beat `B03` (0:38 - 1:08) — Function Before Jargon (`[INVESTIGATE-Q1]`)
- **Tín hiệu hình ảnh (Visual Cue):** Song khung `VA-01alt4` (mặt sau khoét rỗng) & `VA-01alt5` (nhìn nghiêng); soi lỗ mắt, mũi, miệng + sơ đồ tỉ lệ `4×` `VA-20a`.
- **Tín hiệu âm thanh (Audio Cue):** Giữ nền `BGM-01` mộc mạc, tăng độ hiện diện phòng bảo tàng `-36 dB`.
- **Lời dẫn (Narration):**
  > "Behind its painted surface, this was no flat ornament. [F-01]
  > Carved hollow from lightweight wood, the twenty-eight-centimeter shell covered an actor's entire head like a helmet. [F-01]
  > Openings at the eyes, nostrils, and mouth allowed performers to see and breathe. [F-01, F-08]
  > It anchored gigaku, a temple dance. [F-08]
  > Some surviving gigaku masks were nearly four times larger than a human head." [F-08, SF-01]

#### Beat `B04` (1:08 - 1:40) — Mimashi & The Chronicle of 612 (`[INVESTIGATE-Q1]`)
- **Tín hiệu hình ảnh (Visual Cue):** `VA-01alt0` (góc 3/4) kết hợp thanh mốc thời gian `VA-21a` (`612 CE` & `720 CE`) và bản đồ `VA-19b`.
- **Tín hiệu âm thanh (Audio Cue):** `SFX-02` nhấn nhẹ khi mốc `612 CE` sáng lên trên dòng thời gian.
- **Lời dẫn (Narration):**
  > "An eighth-century court chronicle, the Nihon shoki, records how the art reached Japan. [F-07]
  > In six twelve, a Korean performer named Mimashi arrived after learning the repertoire in southern China. [F-07]
  > Temple troupes later paraded behind flutes, gongs, and drums while masked players acted." [F-07]

#### Beat `B05` (1:40 - 2:10) — Central Asian Faces & Archival Honesty (`[RE-HOOK-1]` / `[OPEN-Q2]`)
- **Tín hiệu hình ảnh (Visual Cue):** Cận sống mũi cao và hốc mắt sâu (`VA-01alt1`, `VA-01alt2`), thẻ giới hạn nguồn `VA-21b`, sau đó bản đồ `VA-19c` kéo sang Trường An.
- **Tín hiệu âm thanh (Audio Cue):** Hạ nhẹ dây đàn trước câu giới hạn nguồn, chuẩn bị `BGM Cue Reset` ở beat sau.
- **Lời dẫn (Narration):**
  > "Art historians have long noted that this high nose bridge and deeply cut eye sockets recall Persian or Indian figures. [I-01]
  > Those features suggest artistic influence rather than proof of ancestry. [I-01]
  > Even so, surviving evidence stays limited. [H-02, U-01]
  > Scripts are lost, and carvers remain unknown—so our trail turns west toward Tang China's capital, Chang'an." [H-02, U-01]

#### Beat `B06` (2:10 - 2:38) — Nine Centimeters of Tang Silver (`[PAYOFF-Q2a]` / `[ESCALATE-Q2]`)
- **Tín hiệu hình ảnh (Visual Cue):** `VA-02` & `VA-02b` (`1951.396` chính diện + góc nghiêng chân đế), `FX-04` chỉ thước `9 cm`.
- **Tín hiệu âm thanh (Audio Cue):** `BGM Cue Reset #1` chuyển sang `BGM-02` (âm sắc Đường – Trung Á).
- **Lời dẫn (Narration):**
  > "There the story narrows from a giant mask to a silver cup scarcely nine centimeters tall. [F-03, SF-02]
  > Made in early eighth-century Tang China, this stem cup resembles a small wine goblet lined with gold. [F-03]
  > Tang elites used vessels like it for wine and tea. [F-03]
  > Museum records note that goblet-shaped stem cups had flourished earlier in Persia's pre-Islamic Sasanian world." [F-03, SF-02, I-02]

#### Beat `B07` (2:38 - 3:05) — The Sasanian Silver Mirrors (`[ESCALATE-Q2]`)
- **Tín hiệu hình ảnh (Visual Cue):** Song khung `FX-06` đối chứng bạc Sasanian `400–600 CE` (`VA-06` Hormizd, `VA-07`, `VA-11` săn cừu, `VA-12` ngựa có cánh) kèm nhãn `"Comparative · CMA / The Met"`.
- **Tín hiệu âm thanh (Audio Cue):** Âm `SFX-05` khẽ khi đĩa bạc hoàng gia Sasanian lật vào khung.
- **Lời dẫn (Narration):**
  > "Museums in Cleveland and New York still preserve examples of those earlier Iranian vessels. [F-13]
  > Between four hundred and six hundred, Sasanian workshops produced elaborate silver plates and pouring ewers in raised gilded detail. [F-13]
  > Contacts across Eurasia carried those artistic forms eastward. [I-03]
  > Art historian Toh Sugimura observes that Persian influence reached a high point in China during the Tang period." [I-03]

#### Beat `B08` (3:05 - 3:28) — Borrowed Frame, Local Carving (`[PAYOFF-Q2]` / `[RE-HOOK-2]` / `[OPEN-Q3]`)
- **Tín hiệu hình ảnh (Visual Cue):** Cận hoa văn Đường trên `VA-02` cạnh bình Sasanian `VA-08` · **Khoảng lặng 1 (`1.5 s`, `-36 dB`)** giữa `3:18.5 - 3:20.0` soi cận bề mặt bạc.
- **Tín hiệu âm thanh (Audio Cue):** Dứt nhạc nền sang Room Tone `-36 dB` đúng `1.5 s` (`video-retime`), rồi mở nhịp đàn cho `SEQ-03`.
- **Lời dẫn (Narration):**
  > "Yet Tang silversmiths rarely copied western models unchanged. [F-03, H-01]
  > Curatorial records identify this cup as Chinese work, pairing an Iranian silhouette with Tang floral ornament. [F-03, H-01, I-02]
  > It was neither purely Persian nor Chinese. [F-03, H-01]
  > It was something new where traditions met. [F-03, H-01]
  > Metal cups were only one layer of the exchange. [H-01]
  > Across the same Tang court culture, music reveals a deeper connection." [I-02]

---

### Phân đoạn 3 (`SEQ-03`): Tang Orchestra, Caravans & Exiles (`3:28 - 6:58`)

#### Beat `B09` (3:28 - 4:02) — Glazed Musician on a Round Stool (`[INVESTIGATE-Q3]`)
- **Tín hiệu hình ảnh (Visual Cue):** `VA-03` & `VA-03b` (`1931.450` nữ nhạc công cao `32.1 cm`) đặt song khung thấy rõ cây đàn hạc góc trên đùi phải.
- **Tín hiệu âm thanh (Audio Cue):** `BGM Cue Reset #2` sang `BGM-03` với âm sắc đàn dây gảy mộc mạc (`-24 dB` dưới VO).
- **Lời dẫn (Narration):**
  > "This thirty-two-centimeter clay figure comes from a mid-eighth-century tomb in northern China. [F-04]
  > Seated on a round stool in a high-waisted robe, she balances a curved harp across one knee. [F-04]
  > Unlike later European harps, her open L-shaped frame lacks any front pillar closing its outer edge. [F-04]
  > Scholars classify it as an angular harp, a form repeatedly depicted in Tang court ensembles." [F-04, I-02]

#### Beat `B10` (4:02 - 4:32) — An Entire Tang Court Ensemble (`[ESCALATE-Q3]`)
- **Tín hiệu hình ảnh (Visual Cue):** Dàn 4 nhạc công The Met (`VA-13b`), tượng đàn hạc sớm (`VA-14`), và đàn tỳ bà (`VA-15`) với nhãn đối chứng.
- **Tín hiệu âm thanh (Audio Cue):** Giữ mạch `BGM-03`, chuyển khung mềm sang dàn nhạc công The Met (`S32–S34`).
- **Lời dẫn (Narration):**
  > "She was not an isolated figure. [F-14]
  > At New York's Metropolitan Museum, four late seventh-century tomb musicians perform together in clay. [F-14]
  > One plucks the same open-framed harp right beside companions carrying a pear-shaped lute and wooden clappers. [F-14]
  > Earlier sixth- and seventh-century figurines show how familiar such ensembles had become in China." [F-14, I-02]

#### Beat `B11` (4:32 - 5:02) — Taq-e Bostan & The Twenty-One Strings (`[ESCALATE-Q3]`)
- **Tín hiệu hình ảnh (Visual Cue):** Ảnh lưu trữ phù điêu *Ṭāq-e Bostān* (`VA-23` toàn cảnh săn hoàng gia & `VA-23b` cận thuyền nhạc công đàn hạc, `Met 1977.683.59 CC0`) + sơ đồ giải phẫu `VA-20b` (`~21` dây, đuôi đỡ dài & chốt 2 điểm).
- **Tín hiệu âm thanh (Audio Cue):** `SFX-02` điểm vào hai đường nối cấu tạo trên sơ đồ `VA-20b`.
- **Lời dẫn (Narration):**
  > "To trace that instrument's deeper ancestry, music historian Bo Lawergren looks west toward Iran. [F-09]
  > Angular harps had existed there for nearly two millennia before related forms appeared in Tang art. [F-09]
  > Around six hundred CE, royal reliefs at Taq-e Bostan portrayed musicians playing tall upright harps aboard ceremonial boats. [F-09]
  > Each slender frame fixed at two points beneath the soundbox via a long tailpiece for roughly twenty-one strings." [F-09]

#### Beat `B12` (5:02 - 5:35) — Nearly Eighty Centimeters of Desert Freight (`[ESCALATE-Q3]`)
- **Tín hiệu hình ảnh (Visual Cue):** Tỉ lệ tương phản `VA-20c` (`SF-04`) -> Lạc đà `1967.147` (`VA-04`, `VA-04b`, `79.4 cm`) đặt cạnh lạc đà thồ túi yên The Met (`VA-16b`).
- **Tín hiệu âm thanh (Audio Cue):** `SFX-03` âm chuyển sâu rộng hơn báo hiệu sự phình to của quy mô (`32 cm` -> `79.4 cm`).
- **Lời dẫn (Narration):**
  > "Music, however, did not travel alone. [SF-04]
  > Those same networks carried goods and ideas across Eurasia, jumping here to a glazed two-humped camel nearly eighty centimeters high. [F-05, SF-04]
  > Though Cleveland's catalog leaves its written text blank, a camel figure in New York fills that gap. [F-05, F-14, U-02]
  > Bundled silk cargo across its back echoes the caravans connecting oasis towns with China's great cities." [F-14]

#### Beat `B13` (5:35 - 6:05) — Three-Color Status & Mounted Riders (`[ESCALATE-Q3]`)
- **Tín hiệu hình ảnh (Visual Cue):** Ngựa Tam Thái `1955.295` (`VA-05`, `VA-05b`, `VA-05c`, `76.8 cm`) + cận men xanh/hổ phách/trắng + kỵ sĩ The Met (`VA-17`, `VA-18`).
- **Tín hiệu âm thanh (Audio Cue):** Giữ `BGM-03` đều nhịp, `SFX-06` khi chuyển qua góc cận men *sancai*.
- **Lời dẫn (Narration):**
  > "Beside it stands a seventy-seven-centimeter horse finished in green, amber, and ivory glazes. [F-06, SF-04]
  > Museum curators identify the style as sancai, the celebrated three-color ceramic associated with elite Tang burials. [F-06, I-05]
  > Tomb figures supplied transport for the afterlife. [I-05]
  > Nearby statues of foreign riders reveal how Tang artists pictured travelers arriving from the west." [F-14, I-04]

#### Beat `B14` (6:05 - 6:35) — Silver Coins & Sogdian Settlements (`[PAYOFF-Q3a]`)
- **Tín hiệu hình ảnh (Visual Cue):** Lụa vòng tròn thợ săn Sogdiana `VA-10` (`1959.124`) ghép đường tuyến sa mạc trên bản đồ `VA-19c` (`Dunhuang -> Chang'an -> Luoyang -> Yangzhou`).
- **Tín hiệu âm thanh (Audio Cue):** Âm `SFX-02` đánh dấu các cụm định cư thương nhân *Hu* dọc tuyến đất liền.
- **Lời dẫn (Narration):**
  > "Those western travelers were not imaginary. [F-12]
  > Archaeologists have recovered silver coins from twelve Sasanian kings running east from Xinjiang into Chang'an and Luoyang. [F-12]
  > The most important middlemen were merchants from Sogdiana, an Iranian-speaking crossroads region in Central Asia. [F-12]
  > Chinese records called them Hu merchants, building trading networks from desert oases to river ports like Yangzhou." [F-12, I-04]

#### Beat `B15` (6:35 - 6:58) — Fall of Sasanian Persia & Chang'an Craze (`[PAYOFF-Q3]` / `[RE-HOOK-3]` / `[OPEN-Q4]`)
- **Tín hiệu hình ảnh (Visual Cue):** Thanh mốc thời gian `VA-21c` (`651 CE` Sasanian sụp đổ -> `670s` Pērōz -> `707–709` Narseh) trượt sang tuyến biển Hoa Đông trên `VA-19d`.
- **Tín hiệu âm thanh (Audio Cue):** Giảm dần BGM rồi chuyển sang âm gió/biển rất khẽ (`SFX-03`) ở cuối câu chót.
- **Lời dẫn (Narration):**
  > "The story shifted again after the Sasanian Empire fell in six fifty-one. [F-11]
  > Surviving royal son Peroz sought refuge at the Tang court in Chang'an. [F-11]
  > Historian Edwin Pulleyblank documents a remarkable fascination with Iranian fashions, cuisine, and music across eighth-century Chang'an. [I-04]
  > At roughly the same moment, historian Toh Sugimura argues, western artistic influence reached one of its high points." [I-03, F-16]

---

### Phân đoạn 4 (`SEQ-04`): Kentōshi, Shōsō-in & Delayed Epiphany (`6:58 - 9:45`)

#### Beat `B16` (6:58 - 7:30) — Embassies Across the East China Sea (`[INVESTIGATE-Q4]`)
- **Tín hiệu hình ảnh (Visual Cue):** Bản đồ động `VA-19d` (`FX-08`) chạy mũi tên tàu *Kentōshi* (`630–838 CE`) vượt biển Hoa Đông từ bờ Trung Hoa tới Nara (*Heijō-kyō*) + sơ đồ tiếp biến `VA-20d`.
- **Tín hiệu âm thanh (Audio Cue):** `BGM Cue Reset #3` sang `BGM-04` (âm sắc tĩnh lặng trang nghiêm) + tiếng sóng biển rất khẽ (`SFX-03`).
- **Lời dẫn (Narration):**
  > "The sea did not stop those influences from traveling farther. [F-16]
  > Between six thirty and eight thirty-eight, Japanese missions known as Kentoshi repeatedly crossed the East China Sea toward Chang'an. [F-16]
  > Returning envoys carried Buddhist texts, urban plans, court music, and craft traditions back to Japan. [F-16]
  > Historians trace a long relay: from Iranian and Sogdian networks, through Tang workshops and Korean artists, into Nara." [H-03]

#### Beat `B17` (7:30 - 8:02) — Wear Marks of 752 CE (`[ESCALATE-Q4]`)
- **Tín hiệu hình ảnh (Visual Cue):** Cận lỗ mắt khoét rộng và hàng lỗ viền mép mũ vải trên mặt nạ `VA-01alt0` & `VA-01alt5` (`SF-05`) + thẻ thống kê `VA-21d`.
- **Tín hiệu âm thanh (Audio Cue):** Nhấn nhịp gỗ/tiếng chuông mộc tĩnh (`SFX-08`) khi zoom sát vào mép gỗ từng cọ xát.
- **Lời dẫn (Narration):**
  > "In Nara, those influences left physical traces. [F-08, SF-05]
  > More than two hundred early gigaku masks survive in Japanese temples and museum collections today. [F-08]
  > Many were produced for the Great Buddha ceremony at Todai-ji in seven fifty-two. [F-08]
  > Enlarged eyeholes and stitched rim holes show that performers wore them repeatedly during public temple festivals." [F-08, SF-05]

#### Beat `B18` (8:02 - 8:28) — The 756 Imperial Dedication & *Kugo* Introduction (`[ESCALATE-Q4]`)
- **Tín hiệu hình ảnh (Visual Cue):** Toàn cảnh kiến trúc kho gỗ sàn cao *azekura-zukuri* **`VA-24` (`Shōsō-in`, `CC0`)** -> chuyển mượt sang thanh thời gian `VA-21e` (`756 CE`) đặt trên nền ảnh `VA-24` làm nhòe dịu.
- **Tín hiệu âm thanh (Audio Cue):** Dư âm dây mộc lắng sâu hơn, chuẩn bị khoảng ngân cho cao trào `B19`.
- **Lời dẫn (Narration):**
  > "Four years later, another act of preservation changed the fate of these traditions. [F-15]
  > Forty-nine days after Emperor Shomu died in seven fifty-six, Empress Komyo dedicated hundreds of treasures to Todai-ji. [F-15]
  > The collection entered an elevated storehouse called the Shoso-in. [F-15]
  > Among its glassware, lacquerware, and instruments were wooden angular harps known in Japan as kugo." [F-15, I-06]

#### Beat `B19` (8:28 - 9:05) — **Climax: Vanished in Iran, Preserved in Nara** (`[PAYOFF-Q1]` / `[PAYOFF-Q4]`)
- **Tín hiệu hình ảnh (Visual Cue):** Thẻ đối chiếu `VA-20e` (`0` ở Iran vs. TK 8 ở Nara) -> cận phù điêu `VA-23b` (*Ṭāq-e Bostān* thuyền đàn hạc `Met CC0`) + sơ đồ giải phẫu `VA-20b` + `VA-03`.
- **Tín hiệu âm thanh (Audio Cue):** `BGM-04` lên cao trào ấm áp nhẹ nhàng rồi rút gọn ở câu cuối, nhường sang **Khoảng lặng 2 (`2.0 s`)**.
- **Lời dẫn (Narration):**
  > "There the story delivers its final reversal. [F-10, SF-03]
  > Bo Lawergren's global survey of ancient harps highlights a striking fact. [F-09, F-10]
  > Across modern Iran, no physical ancient angular harp survives today. [F-10, SF-03]
  > Yet eighth-century kugo harps in Nara preserve the two-point brace and long tailpiece carved at Taq-e Bostan. [F-09, F-10, SF-03]
  > While the empire that inspired the harp fell and adopting courts vanished, the instrument endured—not where it began, but in Japan." [F-10, SF-03]

#### Beat `B20` (9:05 - 9:25) — The Return Current (`[CONSOLIDATE]`)
- **Tín hiệu hình ảnh (Visual Cue):** **Khoảng lặng 2 (`2.0 s`, `-36 dB`)** từ `9:05 - 9:07` · Sau đó song khung đối chứng gốm hai chiều **`VA-25` (`CMA 1918.470` sứ trắng Đường `CC0`) vs. `VA-26` (`CMA 1915.304` đĩa men trắng Basra `CC0`)** + bản đồ `VA-19e` (`FIG. 5`).
- **Tín hiệu âm thanh (Audio Cue):** Dứt VO + BGM giữ Room Tone `-36 dB` trọn `2.0 s` (`video-retime`), sau đó nhạc kết nhẹ vào đều.
- **Lời dẫn (Narration):**
  > "Yet cultural exchange never moved in only one direction. [F-17]
  > By the ninth century, Chinese white porcelain reached markets in Iraq and Iran, where potters answered with white-glazed ceramics of their own." [F-17]

#### Beat `B21` (9:25 - 9:45) — Where the Record Falls Quiet (`[CONSOLIDATE]`)
- **Tín hiệu hình ảnh (Visual Cue):** Lưới `VA-20f` đặt cả `5` hiện vật chính (`VA-01..VA-05`) trên nền ảnh cổ vật làm nhòe & xám bảo tàng `[171,171,171]` cân xứng (`D-126`, `VD-04`).
- **Tín hiệu âm thanh (Audio Cue):** Chuyển sang `BGM-05` (cue kết tách riêng, rất tĩnh) `-24 dB`.
- **Lời dẫn (Narration):**
  > "Museums also have to live with uncertainty. [U-01]
  > No surviving record names the Nara mask's carver, no document names the Tang silversmith, and temple performers left no written identities. [U-01]
  > Evidence preserves the objects, not every person behind them. [U-01]
  > Surviving sources cannot always separate what came straight from Iran from what Tang workshops reshaped long before reaching Japan." [H-02, H-03]

---

### Phân đoạn 5 (`SEQ-05`): Fast Landing & Silent End Card (`9:45 - 10:30`)

#### Beat `B22` (9:45 - 10:08) — A New Way of Seeing (`[INSIGHT-LANDING]`)
- **Tín hiệu hình ảnh (Visual Cue):** Bộ ba biểu tượng (`VA-01` mặt nạ · `VA-02` chén bạc · `VA-03` nữ nhạc công) tách ánh sáng vàng đồng ấm `#C5A059`.
- **Tín hiệu âm thanh (Audio Cue):** `BGM-05` giữ ổn định `-22 dB`, ấm và phẳng.
- **Lời dẫn (Narration):**
  > "A museum label tells you where an object was made, found, or preserved, not every influence carried inside its shape. [I-03, I-06]
  > A Persian-inspired cup made in Tang China, an angular harp preserved in Japan, a Persian role danced at Nara. [F-02, F-03, F-10, F-15]
  > Cultures rarely borrow entire worlds. [I-03, I-06]
  > More often they borrow a form, a melody, or an idea, and quietly make it theirs." [I-03, I-06]

#### Beat `B23` (10:08 - 10:30 · bao gồm `3.5 s` thẻ kết im lặng `FX-21`) — Audience Question & Silent Card (`[BRIDGE-OUT]`)
- **Tín hiệu hình ảnh (Visual Cue):** Thẻ câu hỏi trên ảnh cổ vật làm nhòe (`VA-22a` `10:08 - 10:26.5`), chuyển mượt sang thẻ `FX-21` hai lớp (`VA-22`: 5 mã CMA `1949.158 · 1951.396 · 1931.450 · 1967.147 · 1955.295` + minh bạch nghiên cứu/AI + chừa khoảng trống góc End-Screen YouTube) ở **`10:26.5 - 10:30`**.
- **Tín hiệu âm thanh (Audio Cue):** `BGM-05` hạ dần xuống `-30 dB` và fade-out tự nhiên; **`3.5 s` cuối trên thẻ `FX-21` hoàn toàn KHÔNG lời đọc và KHÔNG SFX (`D-156`)**.
- **Lời dẫn (Narration):**
  > "Around where you live, what everyday object, instrument, or custom carries a distant journey from somewhere far away?" [CH-12 · D-054]

---

**Bàn giao phần kết và nguồn:** Không kêu gọi *comment / like / subscribe* (`D-054`), không dùng mẫu *"Next time you see..."* (`D-061`); thẻ `FX-21` hiển thị đủ `5` mã bảo tàng CMA + ghi chú minh bạch AI/tư liệu ảnh `CC0`/`PD` trong `3.5 s` cuối hoàn toàn không VO và không SFX (`D-156`), chừa góc trên phải/trái sạch cho YouTube clickable End-Screen. Chi tiết nguồn (`SRC-379..381`, `SRC-505..511`) đưa vào bình luận ghim khi xuất bản ở Tầng 8 (`publish/`).

---

## 2b. Kiểm toán Giả định Khán giả (Audience Assumption Audit — `AA-01`..`AA-12`, [D-160](../../../../../../Decisions/D-160_channel-wide-audience-assumption-audit-aa01-to-aa12.md))

| Mã `AA-nn` | Vị trí (`Beat / Câu`) | Phát hiện giả định ban đầu (Trước Rev 2 `VD-05`) | Mức độ | Xử lý đã thực hiện ở Rev 2 (`VD-05`) |
| :---: | :---: | :--- | :---: | :--- |
| `AA-01` | `B01`, `B02` | Mặc định khán giả phân biệt sẵn nhân vật minh họa trên mặt nạ vs. nơi chế tác hiện vật | `High` | Khẳng định trực tiếp ở `B01` (*"names a role, not a craftsman"*) & `B02` (*"Persia did not manufacture all these objects"*) |
| `AA-02` | `B03`, `B06`, `B09`, `B13`, `B16`, `B18–B19` | Dùng *gigaku*, *stem cup*, *angular harp*, *sancai*, *Kentōshi*, và đặc biệt *kugo* tận cao trào `B19` | `High` | Giải thích tức thì từng thuật ngữ (*masked temple dance*, *wine goblet*, *L-shaped frame*, *three-color ceramic style*, *official missions*) và giới thiệu *kugo* sớm ở `B18` |
| `AA-03` | `B05`, `B06`, `B14`, `B17` | Mặc định biết *Chang'an* là kinh đô Đường, *Sasanian* là đế chế Ba Tư tiền Hồi giáo, *Sogdiana*, *Todai-ji* | `Medium` | Neo địa danh/triều đại ngay khi xuất hiện lần đầu (`China's Tang capital Chang'an`, `Persia's pre-Islamic Sasanian Empire`, `Iranian-speaking crossroads region`) |
| `AA-04` | `B04`, `B05`, `B15`, `B20` | Nhồi tên phụ ít nhân quả (*Prince Shotoku*, *JAANUS*, *Yazdegerd III*, *Narseh*, *Samarra*, *Nishapur*) | `Medium` | Lược bỏ khỏi VO để người xem tập trung vào mắt xích chính (*Mimashi*, *Peroz*, *Iraq & Iran*); giữ nguồn đầy đủ tại ledger & footer hình |
| `AA-05` | `B08→B09`, `B18→B19` | Thiếu cầu nối từ chén bạc sang dàn nhạc và chưa chốt trước *kugo* ở Nara | `High` | Bổ sung cầu nối *"Metal cups were only one layer... palace music told an even sharper story"* và định vị *kugo* ở `B18` |
| `AA-06` | `B14` | Dùng *Hu traders* trước khi giới thiệu người Sogdiana khiến dễ nhầm ý nghĩa tên gọi *Hồ* | `Medium` | Đặt định nghĩa Sogdiana lên trước (`B14`): *"merchants from Sogdiana... Chinese records called them Hu traders"* |
| `AA-07` | `B11`, `B18`, `B19`, `B20` | Chỉ tả bằng lời hoặc slide chữ cho *Ṭāq-e Bostān*, *Shōsō-in* & gốm Đường → Tây Á | `High` | Bổ sung ảnh thật `CC0` tại Tầng 6: `VA-23/23b` (phù điêu thuyền đàn hạc *Ṭāq-e Bostān*), `VA-24` (kho *Shōsō-in*), `VA-25`/`VA-26` (bát Đường ↔ đĩa Basra) |
| `AA-08` | `B03`, `B06`, `B12` | Kích thước đứng một mình dễ trừu tượng (`28 cm`, `9 cm`, `80 cm`) | `Low` | Đã giữ tỷ lệ quy chiếu trực quan (`4× human head` `VA-20a`, `goblet` + nhảy tỷ lệ `VA-20c`) |
| `AA-09` | `B02→B03`, `B05→B06`, `B15→B16` | Chuyển vùng địa lý (Nara → Trường An → Ba Tư → Nara) cần neo bằng bản đồ | `Medium` | Gắn chặt từng chuyển đoạn với bản đồ tràn viền `VA-19a..e` và câu neo hướng địa lý |
| `AA-10` | `B18→B19` | Nhắc lại cấu tạo không cột trước từ `B09/B11` sau 4 phút | `Low` | Tái hiện hình `VA-03b`, `VA-23b` & sơ đồ `VA-20b` ngay trong cao trào `B19` |
| `AA-11` | `B05`, `B13`, `B17`, `B19` | Chưa phân ranh rõ quan sát tạo hình với suy diễn sinh học (*I-01*), giả định *"every day"*, *"prove"*, hay *"fragile wood/conflict"* (`[RED-03]`) | `High` | Siết chặt quy gán tạo hình sân khấu (`B05`), bỏ *"streets every day"* (`B13`), thay `"prove"` thành `"show"` (`B17`) và bỏ suy đoán mất đàn (`B19`) |
| `AA-12` | `B02` | Cụm *"same distant fingerprint"* dễ gây mơ hồ về phạm vi bài chứng minh | `Medium` | Thay bằng cụm tường minh: *"borrowed Persian subjects, shapes, and instruments"* |

---

## 3. Nhật ký Sửa lỗi Kiểm thính & Đánh dấu Cổng QG-5 (Evaluation Matrix)

| Beat / Câu | Trước sửa (`Pass C` cũ) | Sau sửa (`Rev 2 · VD-05`) | Lý do (`EN-1..EN-9` / Khán giả mới / `[RED-01..03]`) | Trạng thái (`claim same/changed`) |
| :--- | :--- | :--- | :--- | :--- |
| `B01–B02` | *"same distant fingerprint emerges"* và chưa tách rõ tên vai kịch vs. xuất xứ chế tác | Khẳng định ngay *"names a role, not a craftsman"* & *"Persia did not manufacture all these objects"* | Tránh hiểu nhầm ngay `30 s` đầu về phương pháp đọc cổ vật (`VD-05`) | `F-01..03, H-01` · `claim same` |
| `B03–B05` | Chứa *"paulownia"*, *"kept air flowing"*, *"Prince Shotoku"*, *"JAANUS"* và câu `I-01` dễ hiểu thành sự thật sinh học | Dùng *"light wood"*, *"see and breathe"*, bỏ *Shōtoku* & *JAANUS* khỏi VO, gán rõ *"stylized traits suggest... rather than literal ancestry"* | Giảm thuật ngữ/tên phụ và giữ thận trọng diễn giải nhân chủng (`[RED-02/03]`) | `F-01, F-07, F-08, I-01` · `claim same` |
| `B06–B14` | Gồm *"fluted bowls, mercury gilding"*, *"ran most"*, *"Chang'an's streets every day"*, gọi `Hu` trước khi giải thích `Sogdians` | Giải nghĩa *stem cup* (`goblet`), *Sasanian*, *angular harp* (`L-shaped frame`), *sancai*, giải thích *Sogdians* trước *Hu*, tiết chế *"show how Tang artists imagined"* | Khán giả lần đầu theo kịp mạch kỹ thuật & xã hội mà không vấp overclaim (`[RED-03]`) | `F-03..14, I-02..05` · `claim same` |
| `B15–B20` | Dồn `Yazdegerd III + Peroz + Narseh`, *kugo* chỉ xuất hiện tận cao trào `B19`, `B17` dùng `"prove"`, `B19` suy đoán *"Time, conflict, fragile wood"*, `B20` nhiều tên gốm/địa danh | Rút gọn `B15` giữ `651 + Peroz + 8th-c craze`; đưa *kugo* vào **`B18`**; `B17` đổi thành `"show"`; `B19` bỏ suy đoán nguyên nhân mất đàn; `B20` rút gọn còn `2` câu súc tích đi kèm ảnh gốm Đường/Basra `VA-25/26` | Khép chặt mạch cao trào `B18→B19` & bảo vệ cân bằng hai chiều `[RED-01]` không suy diễn `[RED-03]` | `F-08..17` · `claim same` |
| `Pass Log` | Lỗi ghi `~558 s` cho `1,249` từ tại `140 WPM` | Khóa đúng phép chia `words ÷ 138 × 60` + khoảng lặng/chuyển cảnh (`10:30`) | Đảm bảo trung thực toán học trong Pass Log | `Log fixed` |

<!-- REQUIRED: SCRIPT_EVALUATION_CHECKLIST -->
- [x] `[QG5-CRIT-1]` (`[RULE-05-PASS-LOG]`): Pass Log records all passes including `VD-05` Rev 2 with exact word count, WPM rate, and audited timing math.
- [x] `[QG5-CRIT-2]` (`Format Runtime Fit`): Word count + `1.5 s` & `2.0 s` pauses + `3.5 s` silent `FX-21` end card + transitions fits `10:30` (`630 s`), with `SEQ-05` ending tail at `45 s <= 50 s`.
- [x] `[QG5-CRIT-3]` (`[RULE-05-TAGGING]`, `[RULE-05-LEVEL-FREEZING]`): 100% of factual, interpretive, hypothetical, and unknown statements carry valid `[F-n]`/`[I-n]`/`[H-n]`/`[U-n]` codes with `<= 5`-word Spoken Aliases and no certainty inflation.
- [x] `[QG5-CRIT-4]` (`[RULE-05-NO-FABRICATION]`): Zero psychological fabrication `[RED-03]`; speculative cause in `B19` and literal street-life overclaim in `B13` removed.
- [x] `[QG5-CRIT-5]` (`[RULE-05-PRONUNCIATION]`): `05b_VOICE_PRODUCTION.md` covers 100% proper nouns, museum/artifact names, and non-English historical terms with `/IPA/`.
- [x] `[QG5-CRIT-6]` (`[RULE-05-ALTERNATIVES]`): 2 genuinely different `B01` opening options compared in §1b with recommended Option A used in `B01`.
- [x] `[QG5-CRIT-7]` (`[RULE-05-AI-DELIVERY]`): `05_SCRIPT.md` and `05b_VOICE_PRODUCTION.md` pass `strip_voice_tags.py` cleanly, strip `[F-n]` & `<break>` from TTS copy, and isolate silences in `video-retime` notes.
- [x] `[QG5-CRIT-8]` (`Step 0 Public Evidence & CTA Handoff`): `FX-21` 5-object CMA card + AI disclosure + `CH-12` question (`D-054`) preserved cleanly without *"Next time you see..."* (`D-061`).
- [x] `[QG5-CRIT-9]` (`[RULE-05-ORAL-SYNTAX]` & Format Retention Check): `check_narration.py` verified below (`0` sentences `> 25` words, `<= 2` questions total, `0` AI clichés, zero `> 3` consecutive same-bucket `M`/`L` runs).
- [x] `[QG5-CRIT-10]` (`[RULE-05-AUDIENCE-ASSUMPTION-AUDIT]`, `D-160`): Audited the full narration from a novice-listener perspective against `AA-01`..`AA-12` (`§2b`), resolved all `High` gaps (`B01–B02`, `B18` *kugo*, `[RED-03]` precision, `VA-23..26` visual evidence), and handed `AA-07` visual checks to Layer 6 (`06_VISUAL_STORYBOARD.md`).
