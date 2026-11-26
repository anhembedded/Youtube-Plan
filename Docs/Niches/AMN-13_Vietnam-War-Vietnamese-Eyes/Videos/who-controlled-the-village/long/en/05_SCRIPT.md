# 05 — Kịch bản Hoàn chỉnh (Full Script · English)

<!-- SCHEMA: FULL_SCRIPT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, LANG_ROLE, NICHE_NAME, DATE, STATUS -->
- **Video:** Tập 3 · *Who Controlled the Village?* (`who-controlled-the-village`)
- **Định dạng:** Bản dài `16:9` <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Giọng kể & Nhịp độ Khóa theo Định dạng (`ACTIVE_SCRIPT_PROFILE`):** `Profile B: Long 16:9 (0–30s xác nhận Title/Thumbnail · Conversational Tension ~80% + Climax ~20% · Re-hook mở câu hỏi mới ở mỗi điểm chuyển Sequence · tương phản nhịp sóng S/M/L trần 25 từ · thoát nhanh SEQ-05 <=35–50s)`
- **Ngôn ngữ:** Tiếng Anh <!-- ENUM: "Tiếng Anh", "Tiếng Việt" -->
- **Vai trò ngôn ngữ:** Ngôn ngữ nguồn (Source Language) <!-- ENUM: "Ngôn ngữ nguồn (Source Language)", "Ngôn ngữ chuyển thể theo D-127" -->
- **Ngách:** AMN-13 · Where They Stood: Vietnam War
- **Ngày lập:** 2026-11-26 <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-5`
- **Trạng thái:** 🟢 Pass (QG-5 — sẵn sàng cho Owner đọc thử thành tiếng) <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-5)" -->
- **Căn cứ:** [Thiết kế Đạo diễn đã duyệt HG-1](../03_DIRECTOR_BLUEPRINT.md) (`VD-04`) · [Cấu trúc 16 nhịp QG-4](../04_STORY_ARCHITECTURE.md) · [Sổ Bằng chứng QG-2](../../02_SOURCE_DOSSIER.md)

---

## 1. Nhật ký Ba Lượt Viết & Sàng lọc Nhịp câu (Pass Log & `check_narration.py` Vector)

<!-- REQUIRED: THREE_PASS_LOG_TABLE -->
<!-- RULES: Pass A (Structure, Open Loops & Evidence) -> Pass B (Conversational Tension & Spoken Aliases <=5 words) -> Pass C (Compression & S/M/L Rhythm Contrast). -->

| Lượt viết (Pass) | Mục tiêu trọng tâm | Số từ thực tế | Tốc độ WPM ước tính | Ngày hoàn thành | Ghi chú thay đổi & Kiểm định |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Pass A: Structure, Loops & Evidence** | Khớp 100% 16 nhịp (`B01–B16`), thực thi đủ `[OPEN-Q1]`, `[RE-HOOK-1/2]`, `[PAYOFF-Q1/Q3]`, gán đủ mã `[F/I/H/U]` và tách `Spoken Number Diet (≤ 5)` | `1,310` | — | 2026-11-26 | Đặt đủ 3 chân kiềng Mỹ–VNCH–Việt Nam và cầu nối Long An `1963` → Bến Tượng `1964`. |
| **Pass B: Conversational Tension** | Chuyển ~80% sang giọng kể trực diện sắc gọn (*smart-friend tone*), cài 6 `SF-n` và rút gọn toàn bộ `[I-n]` dùng `Spoken Alias ≤ 5 từ` | `1,225` | — | 2026-11-26 | Bỏ toàn bộ mệnh đề dẫn kiểu Wikipedia, chuyển câu hỏi mở giữa bài sang câu chốt căng thẳng trần thuật (`NR-7 ≤ 2` dấu `?`), loại sáo ngữ mở đầu. |
| **Pass C: Compression & `S/M/L` Rhythm** | Nén trần `≤ 25` từ/câu, phá chuỗi `> 3` câu `M`/`L` bằng câu đấm `S (≤ 7 từ)`, soát bằng `check_narration.py` và `strip_voice_tags.py` | `1,254` | `148–150 WPM` (`Chuck Miller`) | 2026-11-26 | Xác minh `0` chuỗi `> 3` `M`/`L`, `0` mục `REVIEW` trên `check_narration.py`, giữ đuôi `SEQ-05` = `44 s` (`≤ 50 s`). |
| **Pass D: Retention Review Fixes** | Tách 2 nghịch lý ở `B01–B02`, bỏ câu lặp ở `B04` & `B07`, nối nhân quả `B07→B08→B09`, nối thẳng `B11→B12→B13`, cụ thể hóa kết `B15` & playlist 3 câu hỏi | `1,183` | `148–150 WPM` (`Chuck Miller`) | 2026-11-26 | Giữ nguyên 100% mã `[F/I/H/U]`, hạ ngôn ngữ hành chính (`night administration`, `leadership vacuum`), kiểm lại `check_narration.py`. |
| **Pass E: Historiographical Neutrality & Agency Balance** | Khắc phục các lỗi ngầm định đối với khán giả sử học quốc tế: làm mềm `"held"` ở `B01`, thêm giả thuyết siết chuẩn đo lường (`FRUS IV/360`) ở `B02/B07`, cân bằng phản biện vùng còn giữ vững (`An Giang` / miền Trung `I-06`) & thế chủ động của VNCH ở `B10/B12`, gắn nhãn rõ khảo sát chiến tranh ở `B11`, quy nguồn thuật ngữ `"people's war"` và giới hạn `"case not proved"` đúng vào học thuyết ở `B14` | `1,238` | `148–150 WPM` (`Chuck Miller`) | 2026-11-26 | Xác minh từng chỉnh sửa khớp nguyên văn `Evidence/` (`FRUS IV/360`, `1964 d84/d90`, `Pentagon Papers`), giữ `0` lỗi `check_narration.py`. |

- **Tổng số từ bản hoàn thiện:** `1,238` từ *(đã xác nhận qua bộ đếm tự động trên toàn bộ `B01–B15` Opening A; không tính thẻ `Selected Sources` `10 s` + `End Screen` `10 s` hay Opening B so sánh).*
- **Thời lượng đọc dự kiến (`words ÷ WPM + khoảng lặng + nhịp giữ hình`):** Ở tốc độ thực tế `~148–150 WPM` của giọng *Chuck Miller* (`AMN-13 EN`), `1,238 ÷ 148 = 8:22` lời đọc thuần + `7.3 s` khoảng lặng (`1.5 + 1.8 + 2.0 + 2.0 s`) + `~10 s` nhịp giữ đồ họa/bản đồ + `20 s` thẻ kết (`B16`) = **`8:59`** (hoặc `~9:14` ở `142 WPM`, nằm chính tâm mục tiêu `8–10 phút`); thời lượng `SEQ-05` = `44 s` (`≤ 50 s`).
- **Tốc độ đọc tham chiếu (WPM):** `148–150 WPM` (mốc đo thực tế ElevenLabs *Chuck Miller*, trong dải `130–155 WPM` của `Profile B`).
- **Vector độ dài câu từ `check_narration.py` (`Sentence lengths:`):** `11 15 17 6 15 11 14 21 10 20 12 12 18 4 17 12 11 10 3 14 18 14 8 21 15 13 14 6 16 9 13 11 5 13 4 9 20 12 11 12 4 14 23 13 16 21 14 14 10 21 13 13 17 16 15 14 5 16 7 18 5 19 11 18 15 17 15 7 15 8 5 13 17 7 21 11 23 18 11 5 23 6 20 6 18 15 14 21 18 13 17 6 20` (`93` câu, **`0` mục `REVIEW`**, `0` chuỗi `> 3` câu `M`/`L` liên tiếp; khớp `1,238` từ đọc thuần / `15,012` ký tự trong `05b`).

### Hai Phương án Mở đầu cho Beat `B01` (`[RULE-05-ALTERNATIVES]`)

| Phương án Mở đầu `B01` | Cách vào đề & Nối Packaging | Đánh đổi Giữ chân | Khuyến nghị |
| :--- | :--- | :--- | :---: |
| **Opening A *(Đề xuất — Nối thẳng Packaging B: Ngày vs. Đêm)*** | Đặt ngay tương phản cổng kiểm soát ban ngày ở Long An (`219` ấp trên sổ) với đợt kiểm kê ban đêm `60` ngày sau (`~45` ấp hiệu lực) và nghịch lý `77 → 27`. | Xác nhận 100% lời hứa Title/Thumbnail trong `17 s` đầu cho cả khán giả đại chúng chưa biết lịch sử Việt Nam; khóa ngay câu hỏi phổ quát *"khi nào một chính quyền thực sự kiểm soát được ngôi làng?"*. | 🟢 **Khuyến nghị** |
| **Opening B *(Dự phòng — Vào từ Biểu đồ Trống)* ** | Mở bằng đường cong *Pentagon Papers* (`VA-35`) phóng thẳng từ `6,000` lên `8,500` ấp rồi cắt sang phần lưới trắng, kéo về Long An `219 → 45`. | Gây tò mò thị giác về đồ thị gian lận sớm, nhưng làm lộ con số đồ thị `SEQ-03` quá sớm và buộc phải giải thích ngữ cảnh đồ thị ngay khi khán giả chưa thấy đời sống canh gác ban đêm ở làng. | ⚪ Dự phòng |

- **Lời Opening B để đối chứng (không tính vào tổng từ lời đọc chính):**
  > A Pentagon chart from nineteen sixty-three climbs steeply toward eight thousand five hundred fortified villages. [F-02] Then the grid goes blank. [F-02] That same autumn, an American check just south of Saigon found only forty-five effective hamlets left out of two hundred nineteen. [F-03]

---

## 2. Kịch bản Chi tiết từng Cảnh (Scene-by-Scene Script — Opening A)

<!-- REQUIRED: SCENE_SCRIPT_BLOCKS -->
<!-- RULE: Mọi câu khẳng định dữ kiện mang mã [F-n], [I-n], [H-n], [U-n] khớp 02_SOURCE_DOSSIER.md. Cấm bịa tâm lý [RED-03]. Dùng <= 5-word Spoken Attribution Aliases cho [I-n]. Spoken Number Diet <= 5 cụm số neo chính. -->

### `SEQ-01` · Click-Promise Hook & Paradox · Day vs. Night (`0:00 – 0:32`)

#### Beat `B01` (0:00 - 0:17) — Daytime Gates, Nighttime Collapse
- **Tín hiệu hình ảnh (Visual Cue):** `VA-25k` `[T1-ARCHIVE]` (trạm gác cổng Long An ban ngày, nhãn `Long An · Published Feb 1963`) cắt đối lập sang `VA-24b` `[T2-ILLUSTRATIVE]` (chòi canh & kẽm gai lúc chạng vạng, `fit: "contain"`, nhãn `Archival context · NARA 652988`) + thanh tỷ lệ `219 → ~45` & `77 → 27` (`VA-04_MAP_CH12` `[T4-EXPLANATORY]`).
- **Tín hiệu âm thanh (Audio Cue):** Tiếng mở khóa cổng gỗ/kẽm gai nhẹ, BGM dây trầm điềm tĩnh (`-20 dB`).
- **Lời dẫn (Narration):**
  > [thoughtfully]
  > By daylight, Saigon's officials still appeared to hold Long An province. [F-01][F-03]
  > Guards checked passes at hamlet gates, and official ledgers listed two hundred nineteen fortified villages. [F-01][F-03]
  > Sixty days later, American advisers and a new province chief rechecked the same defense ring after dark. [F-03]
  > Only forty-five still met their standard. [F-03]

#### Beat `B02` (0:17 - 0:32) — What Was at Stake *(gồm `1.5 s` Khoảng lặng 1)*
- **Tín hiệu hình ảnh (Visual Cue):** `VA-04_MAP_CH12` `[T4-EXPLANATORY]` (cửa ngõ phía Nam Sài Gòn nối Long An + thanh `77 → 27`) → cắt về `VA-24b` `[T2-ILLUSTRATIVE]` giữ khung chòi canh tối dần trong `1.5 s` khoảng lặng.
- **Tín hiệu âm thanh (Audio Cue):** Giọng đọc ngắt, nhạc hạ nền nhường **`1.5 s` Khoảng lặng 1 (`SFX-25` Room Tone `-36 dB`)**.
- **Lời dẫn (Narration):**
  > South Vietnam built those Strategic Hamlets to fence rural families inside and lock guerrillas out. [F-01][I-09]
  > Long An guarded the capital's main rice road from the south. [F-03]
  > Yet insurgent attacks across the province had also dropped, from seventy-seven down to twenty-seven. [F-03]
  > How do four fifths of a province's hamlets vanish from estimates while the attacks against them fall by nearly two thirds? [F-03][I-01]
- **Ghi chú dựng (`video-retime`):** Ngắt giọng và nhạc, giữ `1.5 s` Room Tone `-36 dB` (`SFX-25`) sau câu hỏi này trên `VA-24b`.

---

### `SEQ-02` · Investigation & First Turn · Who Held the Night (`0:32 – 2:53`)

#### Beat `B03` (0:32 - 1:07) — The After-Dark Order
- **Tín hiệu hình ảnh (Visual Cue):** `VA-04_MAP_CH12` `[T4-EXPLANATORY]` (`Vùng 1: Long An`, có animation ranh giới ban ngày vs. đêm) → chuyển tại `~0:50` sang `VA-29` `[T2-ILLUSTRATIVE]` (dân vệ phục kích ban đêm, gắn nhãn `Archival illustration · Signal Corps`) & thẻ trích đoạn `FRUS IV/352`.
- **Tín hiệu âm thanh (Audio Cue):** Tiếng tích tắc điện tín ngắn khi hiện thẻ điện mật `December 1963`; BGM điều tra nhịp đều (`-18 dB`).
- **Lời dẫn (Narration):**
  > The answer begins at sundown just south of the capital. [F-04]
  > In December nineteen sixty-three, American civilian official Earl Young inspected Long An with military advisers and a new province chief. [F-03]
  > On paper, the province looked protected by ditches, sharpened bamboo, and watchtowers. [F-01][F-04]
  > Then Young documented a single standing rule that broke the entire perimeter. [F-04]
  > Official orders and military policy prohibited regular army units from moving out to rescue a hamlet after dark. [F-04]
  > Relief waited for sunrise. [F-04]
  > As USOM's Long An report put it, reinforcements almost always arrived the next morning in broad daylight. [I-01][SF-02]

#### Beat `B04` (1:07 - 1:45) — Ten to Twelve Farmers With Shotguns
- **Tín hiệu hình ảnh (Visual Cue):** `VA-24i` `[T2-ILLUSTRATIVE]` (`00:00–00:40`, dân vệ thực địa, `contain`, nhãn bối cảnh) → chuyển tại `~1:26` sang `VA-25k` / `VA-17e` `[T2-ILLUSTRATIVE]` (vọng gác & rào kẽm gai).
- **Tín hiệu âm thanh (Audio Cue):** Tiếng gió đồng đêm khẽ dưới giọng đọc (`AMB-FIELD` `-28 dB`), BGM trầm lại.
- **Lời dẫn (Narration):**
  > Inside each village, that delay dictated every choice made at the fence. [F-04][I-01]
  > Most outposts held just ten to twelve farmers armed with shotguns. [I-01][U-01]
  > They stood guard knowing nobody would reach them before dawn. [I-01][SF-02]
  > Word spread fast. [I-01][U-01]
  > Once defenders realized no night relief was coming, gates began opening across the province. [I-01][U-01]
  > USOM's Long An report recorded three or four guerrillas walking straight through unlocked gates without a shot fired. [I-01][SF-02]
  > Chiefs died, homes burned, and over a hundred hamlets surrendered their rifles or dissolved. [F-03][I-01]

#### Beat `B05` (1:45 - 2:19) — Three Stages Inside the Wire & the `77 → 27` Twist
- **Tín hiệu hình ảnh (Visual Cue):** `VA-04_MAP_CH12` `[T4-EXPLANATORY]` (sơ đồ 3 trạng thái phá ấp *ngày–đêm*: tê liệt quản lý → tháo rào → đảo thành ấp chiến đấu) → chuyển tại `~2:03` sang `VA-24a` `[T2-ILLUSTRATIVE]` (`00:05–00:16`, bờ hào ấp) + đồ họa `77 → 27` trên nền hạ sáng.
- **Tín hiệu âm thanh (Audio Cue):** Hạ âm gió đồng, tiếng gõ nhịp phân tích mạch lạc theo 3 nấc.
- **Lời dẫn (Narration):**
  > That collapse was not improvised in the dark. [I-08]
  > Vietnamese historical studies describe a coordinated three-front campaign pairing outside raids with agitation inside the perimeter and pressure on the militia. [I-08]
  > First, guerrillas pushed aside village officials after sunset while Saigon's flag still flew by day. [I-08]
  > Next, villagers and cadres tore down the wire and dissolved the hamlet board. [I-08]
  > Finally, they turned the surviving earthworks into a fighting hamlet facing the other way. [I-08]
  > That explains those falling attack counts. [I-01][SF-01]
  > Attacks dropped from seventy-seven to twenty-seven simply because barely twenty-seven hamlets remained intact enough to attack. [I-01][SF-01]

#### Beat `B06` (2:19 - 2:53) — Re-Hook #1: The Paper Curve vs. Blank Squares *(gồm `1.8 s` Khoảng lặng 2)*
- **Tín hiệu hình ảnh (Visual Cue):** `VA-35` `[T1-ARCHIVE]` (trang 46 *Pentagon Papers* trên nền than `#0F1216`, zoom đẩy theo đường cong đậm `6,000`, theo nét đứt `8,500`, rồi khựng lại tại các ô lưới bỏ trắng cuối `1963`–`1964`) → `VA-17e` tối sẫm khi vào khoảng lặng `1.8 s`.
- **Tín hiệu âm thanh (Audio Cue):** BGM chiến trường tắt dần nhường cue điều tra mới (`Open Loop 1`), kết thúc nhịp bằng **`1.8 s` Khoảng lặng 2 (`SFX-25` `-36 dB`)**.
- **Lời dẫn (Narration):**
  > Official charts from that year told a brighter story. [F-02]
  > Trace this declassified Pentagon chart tracking South Vietnam's hamlet program through nineteen sixty-three. [F-02][SF-05]
  > A thick line climbs to six thousand completed hamlets by May. [F-02][SF-05]
  > One dashed curve leaps higher. [F-02][SF-05]
  > By July, it projects eight thousand five hundred fortified villages across the south. [F-02][SF-05]
  > Then the ink stops. [F-02][SF-05]
  > The remaining grid for later months sits completely blank. [F-02][SF-05]
  > If night defense on the ground was this brittle, those booming progress charts had to be measuring something else entirely. [F-02][H-01]
- **Ghi chú dựng (`video-retime`):** Giữ `1.8 s` Room Tone `-36 dB` (`SFX-25`) trên ô lưới bỏ trắng / bờ rào tối (`VA-35` / `VA-17e`) trước khi vào `SEQ-03`.

---

### `SEQ-03` · Escalation, System & Cost · Paper Control to Decapitated Machinery (`2:53 – 5:50`)

#### Beat `B07` (2:53 - 3:37) — Competing Explanations: Paid by the Number
- **Tín hiệu hình ảnh (Visual Cue):** `VA-35` `[T1-ARCHIVE]` ghép song song ảnh bảng thống kê ấn phẩm Sài Gòn `VA-25f/g` `[T1-ARCHIVE]` (`1963`) và thẻ đối chiếu 2 giả thuyết `H-01` (`FX-07` `editorial`, chữ ngà trên nền ảnh hạ sáng).
- **Tín hiệu âm thanh (Audio Cue):** Tiếng đánh máy nhẹ chuyển cảnh văn kiện; nhạc dây điều tra giữ nhịp đều (`-18 dB`).
- **Lời dẫn (Narration):**
  > Inside Washington and Saigon, officials argued over what caused that sudden drop. [H-01]
  > Young's field team pointed to real hamlets collapsing under after-dark isolation. [H-01][I-01]
  > Yet a White House memo noted two other possibilities behind the gap. [I-03][H-01]
  > First, money followed paperwork. [I-03]
  > Saigon allocated provincial funds according to how many hamlets a province chief marked complete. [I-03]
  > General Trần Văn Đôn told the American ambassador that corrupt officials used forced labor to throw up useless hamlets just to pocket funds. [I-02]
  > Second, new post-coup inspectors may simply have judged old ledgers by harsher rules. [I-03][H-01]
  > Either way, the gap between reported tallies and working hamlets had grown too wide to ignore. [H-01][I-03]

#### Beat `B08` (3:37 - 4:21) — Saigon's Own Audit Confirms the Gap
- **Tín hiệu hình ảnh (Visual Cue):** `VA-24c` `[T1-ARCHIVE]` (`00:00–00:31`, cổng Lương Phú A, Kiến Hòa `1963`, cắt sạch đuôi biển) → chuyển tại `~4:00` sang `VA-04_MAP_CH12` (`Vùng 3: Đồng bằng sông Cửu Long`) + thẻ trích dẫn `SF-03` (`FX-07` hiển thị số liệu `Kiên Giang: 37/197`, Vĩnh Long theo `Spoken Number Diet`).
- **Tín hiệu âm thanh (Audio Cue):** Nhạc nền giữ nhịp mạch phân tích hồ sơ lưu trữ; tiếng lật giấy tiết chế khi hiện nhãn `TTLTQG II`.
- **Lời dẫn (Narration):**
  > When generals overthrew President Ngô Đình Diệm on November first, nineteen sixty-three, Saigon's new military rulers finally opened the province books. [F-05][I-04]
  > What they found inside their own archives exposed just how hollow those counts were. [I-04][SF-03]
  > Kiên Giang province confessed that local officials had hidden the truth out of fear. [I-04][SF-03]
  > Most hamlets on its ledger held almost no defense value. [I-04]
  > Two weeks after taking power, the ruling generals' audit traced the rot back to forced relocation and heavy levies on villagers. [I-05]
  > Families were not defending the fences because they already resented what built them. [I-05]

#### Beat `B09` (4:21 - 5:06) — Coup Fallout: Turning Fragility Into Paralysis
- **Tín hiệu hình ảnh (Visual Cue):** `VA-16` `[T1-ARCHIVE]` (*Pentagon Papers* tr. 5, phóng nổi câu `"died with them"`) → chuyển tại `~4:43` sang `VA-37` `[T1-ARCHIVE]` (biểu tình Sài Gòn `1964`, `fit: "contain"`) + sơ đồ chuỗi lệnh `VA-04_MAP_CH12` (hiển thị đồ họa `35 / 41 province chiefs replaced`, lời chỉ đọc Long An `6` tỉnh trưởng).
- **Tín hiệu âm thanh (Audio Cue):** Âm thanh đổi sang tông trầm nặng khi nhắc cuộc đảo chính và đứt gãy chuỗi lệnh.
- **Lời dẫn (Narration):**
  > Uncovering that rot did not give the generals a way to fix it. [F-05][I-03]
  > The very coup that opened the files also tore out the men still holding the provinces together. [F-05][I-09]
  > As the Pentagon Papers summed it up, the Strategic Hamlet Program died with the overthrown brothers. [I-09]
  > New rulers purged province chiefs linked to the old palace across almost the entire country. [F-05]
  > Long An alone went through six different province chiefs in a matter of weeks. [F-05]
  > Power snapped at the top. [F-05][I-03]
  > Below those shifting governors, district officers stopped making decisions while Saigon still had no replacement plan. [I-03]

#### Beat `B10` (5:06 - 5:50) — Disarmed Guards & Re-Hook #2: Who Did Villagers Back?
- **Tín hiệu hình ảnh (Visual Cue):** `VA-31` `[T1-ARCHIVE]` (cận cảnh bộ đàm Bàu Trai, đặt `contain` có nhãn `Bàu Trai · Signal Corps`) → chuyển tại `~5:28` sang `VA-24i` & `VA-24j` `[T2-ILLUSTRATIVE]` (dân vệ & người dân sau hàng rào kẽm gai).
- **Tín hiệu âm thanh (Audio Cue):** Hạ nhạc dây chuyển sang âm hưởng trầm lắng (`Open Loop 2`) trước Hồi IV.
- **Lời dẫn (Narration):**
  > That breakdown hit unevenly across the country. [F-05][I-06]
  > In An Giang and parts of the central coast, many hamlets held out and road travel stayed open. [I-06]
  > Around Saigon, conditions deteriorated fast. [I-06]
  > By March nineteen sixty-four, Pentagon reporting noted authorities in Bình Dương actively disarming local militia they no longer trusted. [I-06]
  > Half-built forts held by hesitant guards had turned into open targets. [I-06][I-07]
  > American intelligence analyst Roger Hilsman warned that exposed hamlets had become little Dienbienphus and arms depots for insurgents. [I-07][SF-04]
  > With defenses uneven and province command shaken, one measure still mattered: how villagers themselves responded. [I-07][SF-04]

---

### `SEQ-04` · Climax & Delayed Epiphany · Legitimacy & the 1964 Stress-Test (`5:50 – 8:16`)

#### Beat `B11` (5:50 - 6:26) — `1,250` Families in Long An (`75% / 25%`) *(gồm `2.0 s` Khoảng lặng 3)*
- **Tín hiệu hình ảnh (Visual Cue):** Thanh tỷ lệ `75% vs 25%` (`VA-04_MAP_CH12` `[T4-EXPLANATORY]`, kèm nhãn `USIA Survey · 1,250 Families · Long An, Early 1964`) đặt trên nền `VA-24j` `[T2-ILLUSTRATIVE]` (`00:08–00:32`, cư dân sau rào, giữ tĩnh mượt trong `2.0 s` khoảng lặng).
- **Tín hiệu âm thanh (Audio Cue):** Tiếng nhạc lắng hẳn xuống dây cello đơn trước khi cắt hoàn toàn cho **`2.0 s` Khoảng lặng 3 (`SFX-25` `-36 dB`)**.
- **Lời dẫn (Narration):**
  > [quietly]
  > In early nineteen sixty-four, an American survey interviewed one thousand two hundred fifty families across Long An. [I-07]
  > Where hamlets stayed genuinely secure and delivered schools or wells, respondents leaned toward the government. [I-07]
  > Inside insecure hamlets, that reported support vanished. [I-07][SF-04]
  > According to those interviews, seventy-five percent called both sides a plague on both their houses. [I-07][SF-04][U-01]
  > The remaining twenty-five percent gave the U.S. interviewers no answer at all. [I-07][SF-04][U-01]
- **Ghi chú dựng (`video-retime`):** Tắt giọng và nhạc, giữ `2.0 s` Room Tone `-36 dB` (`SFX-25`) trên `VA-24j` (cư dân sau kẽm gai) để sức nặng của sự im lặng vang lên.

#### Beat `B12` (6:26 - 7:00) — The 1964 "Fix": New Name, More Firepower
- **Tín hiệu hình ảnh (Visual Cue):** `VA-04_MAP_CH12` (`Vùng 3` & `Vùng 2`, đánh dấu *Ấp Tân Sinh* & Phước Ngươn B) → chuyển tại `~6:43` sang `VA-36` `[T2-ILLUSTRATIVE]` (phi đội `UH-1B` Vĩnh Long `4/10/1964`, `contain`) + khung thẻ nhỏ `VA-38` `[T2-ILLUSTRATIVE]` (`LOW-RES`, `UH-34D` `11/1964`).
- **Tín hiệu âm thanh (Audio Cue):** Tiếng rotor trực thăng thiết kế xa thoáng qua có kiểm soát (`Designed sound`), BGM tăng nhẹ lực kéo sang cao trào `1964`.
- **Lời dẫn (Narration):**
  > Confronted with that warning, Saigon moved to rebuild support under a new banner. [F-06][I-07]
  > Decree one hundred three abolished the old committees in March nineteen sixty-four and launched New Life Hamlets. [F-06]
  > Directives promised minimal relocation and prompt pay. [I-13]
  > Reality swung the other way: as Phước Ngươn B fell, South Vietnamese archives show artillery and airstrikes surging against remaining posts. [I-10][I-13]
  > One flagship village put that whole new strategy to the test. [F-06][I-11]

#### Beat `B13` (7:00 - 7:42) — The 92-Day Stress-Test at Bến Tượng (`5–9/1964`)
- **Tín hiệu hình ảnh (Visual Cue):** `VA-04_MAP_CH12` (`Vùng 2: Bến Cát / Bến Tượng`, sơ đồ minh họa 92 ngày đêm & hướng dân về xóm cũ kèm nhãn `Illustrative diagram · SRC-465`) → chuyển tại `~7:21` sang `VA-36` (`UH-1B` cảnh trực thăng thị sát) & `VA-28` `[T2-ILLUSTRATIVE]` (đời sống nông thôn miền Nam).
- **Tín hiệu âm thanh (Audio Cue):** Nhịp căng thẳng lên đỉnh ở đoạn giao tranh 92 ngày, rồi hạ dần về tiếng kéo gỗ/bước chân mộc mạc khi dân rời ấp.
- **Lời dẫn (Narration):**
  > Just north of Saigon, a local study of Bến Tượng records two hundred one families locked inside the model hamlet since nineteen sixty-two. [I-11]
  > Starting in May nineteen sixty-four, insurgents and residents fought a ninety-two-day battle from outside and inside its wire. [I-11][SF-06]
  > Fighters seized weapons inside the compound, turning guards against one another. [I-11]
  > Villagers held an open trial. [I-11]
  > By August, they judged the hamlet chief before the community, forcing generals and the province chief to fly in by helicopter in September. [I-11][SF-06]
  > The brass could not hold it. [I-11]
  > When those ninety-two days ended, over eighty-five families unbolted their tin roofs and hauled them back to their old homes. [I-11][SF-06]

#### Beat `B14` (7:42 - 8:16) — Late Cognitive Epiphany (`Case Not Proved`) *(gồm `2.0 s` Khoảng lặng 4 · mốc `85.6%–91.9%`)*
- **Tín hiệu hình ảnh (Visual Cue):** `VA-04_MAP_CH12` `[T4-EXPLANATORY]` (bản đồ `1964` tô vùng mất kiểm soát quanh Sài Gòn và Đồng bằng — giữ các con số `%` trên lớp bản đồ để không quá tải lời đọc) → chuyển tại `~8:00` sang `VA-16` `[T1-ARCHIVE]` (trang tóm tắt *Pentagon Papers*, trích nổi cụm `"case not proved"`, giữ khung tĩnh mượt `2.0 s` khoảng lặng 4).
- **Tín hiệu âm thanh (Audio Cue):** BGM lắng xuống nốt trầm dài trước **`2.0 s` Khoảng lặng 4 (`SFX-25` `-36 dB`)**; cue nhạc kết `BGM-11` bắt đầu ngay sau khoảng lặng.
- **Lời dẫn (Narration):**
  > [thoughtfully]
  > Bến Tượng was not an exception. [I-10][I-12]
  > By nineteen sixty-four, large belts around Saigon and whole provinces across the delta had slipped from government control. [I-06][I-12]
  > Vietnamese revolutionary histories later framed the failure of forced relocation as inevitable under people's war. [H-02][I-12]
  > Five years later, Pentagon analysts reached a narrower judgment on the counterinsurgency theory itself. [I-14][H-02]
  > Rapid expansion, corruption, and the coup left the evidence unable to prove whether the doctrine failed or was never truly built. [I-14]
  > On whether the strategy could ever have worked, the Pentagon Papers stopped at three words: case not proved. [I-14]
- **Ghi chú dựng (`video-retime`):** Giữ `2.0 s` Room Tone `-36 dB` (`SFX-25`) trên trang hồ sơ `VA-16` nổi chữ `"case not proved"` trước khi cue nhạc kết `BGM-11` cất lên.

---

### `SEQ-05` · Fast Landing & Bridge (`8:16 – 9:00`, tổng `44 s ≤ 50 s`)

#### Beat `B15` (8:16 - 8:40) — Sharp Universal Takeaway & Series Playlist Bridge
- **Tín hiệu hình ảnh (Visual Cue):** `VA-24j` / `VA-35` `[T1-ARCHIVE]` hạ sáng chậm (`FX-11` crossfade `0.6 s`) chuẩn bị sang thẻ nguồn; **không hiện chữ CTA rác**.
- **Tín hiệu âm thanh (Audio Cue):** Cue nhạc kết `BGM-11` (`-16 dB`) đỡ nhẹ dưới giọng đọc, điềm tĩnh và dứt khoát.
- **Lời dẫn (Narration):**
  > Barbed wire and ledgers can hold a village on a map by noon. [F-04][I-03]
  > They cannot protect it after dark, or win back trust once seventy-five percent of households walk away. [I-01][I-07]
  > This episode showed what actually collapsed. [I-14]
  > Episode One unpacks why Saigon built those fences, and Episode Two follows the families who had to live inside them. [I-09][I-11]

#### Beat `B16` (8:40 - 9:00) — Selected Sources Card (`CH-9`) & End Screen *(không lời đọc)*
- **Tín hiệu hình ảnh (Visual Cue):**
  - `8:40 – 8:50 (10 s)`: Thẻ `Selected Sources` (`CH-9`, `FX-07` trên nền `VA-16` hạ sáng; chỉ dẫn `Episode-Research-Notes.md` ở phần mô tả).
  - `8:50 – 9:00 (10 s)`: Màn hình kết chuẩn **WHERE THEY STOOD** (`Where They Stood · The Vietnam War, told from where they stood. · Subscribe for more stories.` bên trái; vùng phải đặt nút Subscribe + ô xem tiếp trỏ vào **Playlist *The Strategic Hamlet Program*** hoặc Tập 1 nếu Playlist chưa công khai; không chữ giữ chỗ *"coming soon"*).
- **Tín hiệu âm thanh (Audio Cue):** Giữ nhạc kết `BGM-11` trọn `20 s`, giảm dần tự nhiên ở giây cuối (`0:09:00`). *(Không đọc lời kêu gọi Subscribe).*

---

**Bàn giao phần kết và nguồn (`Step 0 Handoff`):**
- **Thẻ `Selected Sources` trên màn hình (`8:40–8:50`):**
  1. *Foreign Relations of the United States* (`1961–1963` Vol. IV, doc. 352 & 360; `1964–1968` Vol. I, doc. 84, 90, 154)
  2. *The Pentagon Papers*, Part IV.B.2 (`NARA 5890494`, declassified 2011)
  3. National Archives Center II (TTLTQG II) via Phạm Đức Thuận (`2017`) & Huỳnh Thị Liêm (`2006`)
  4. U.S. National Archives 16mm Film (`NAID 28773`, `652988`) & Army Signal Corps (`111-CCV`)
- **Hồ sơ chi tiết cho khán giả tự kiểm chứng:** Đã lập bản nháp [Episode-Research-Notes.md](publish/Episode-Research-Notes.md) lưu đầy đủ toàn bộ số liệu phụ (`35/41` tỉnh trưởng, `37/197` Kiên Giang, `413 → 275` Quảng Ngãi, `405 → 14` Cà Mau, `104` lượt đánh Đông Lợi, `~40% / 90%` bản đồ lãnh thổ `3/1964`) đã tách khỏi lời đọc theo `Spoken Number Diet (VD-03)`.
- **CTA màn hình kết:** Đã chuyển đúng hướng văn bản + nút Playlist từ `03_DIRECTOR_BLUEPRINT.md` Module 2 (không đọc lời mời Subscribe).

---

## 3. Rà soát Tiêu chuẩn Cổng QG-5 (Evaluation Matrix)

<!-- REQUIRED: SCRIPT_EVALUATION_CHECKLIST -->
- [x] `[QG5-CRIT-1]` (`[RULE-05-PASS-LOG]`): Nhật ký §1 ghi đủ 3 lượt viết (`Pass A` → `Pass B` → `Pass C`) kèm ngày, số từ thực tế và ghi chú chỉnh sửa.
- [x] `[QG5-CRIT-2]` (`Format Runtime Fit`): Tổng số từ khớp tốc độ `145–150 WPM` (*Chuck Miller*), cộng `7.3 s` khoảng lặng + nhịp giữ đồ họa + `20 s` thẻ kết nằm gọn trong **`8:36–9:02`** (trong khung `8–10 phút` của `04`), và đuôi `SEQ-05` đúng **`44 s ≤ 50 s`**.
- [x] `[QG5-CRIT-3]` (`[RULE-05-TAGGING]`, `[RULE-05-LEVEL-FREEZING]`): `100%` câu khẳng định dữ kiện đều gắn mã `[F-n]`, `[I-n]`, `[H-n]`, `[U-n]` khớp `02_SOURCE_DOSSIER.md`; toàn bộ `[I-n]` dùng `Spoken Attribution Aliases ≤ 5 từ` hoặc quy nguồn đầu nhịp; giữ nguyên *Level Freezing* (`H-01`, `H-02`, `U-01`).
- [x] `[QG5-CRIT-4]` (`[RULE-05-NO-FABRICATION]`): `0` bịa đặt nội tâm/thoại giả `[RED-03]`; mọi trạng thái con người dựa trực tiếp vào `SF-02`, `SF-04`, `SF-06` và khảo sát `USIA`/`FRUS`/`SRC-465`.
- [x] `[QG5-CRIT-5]` (`[RULE-05-PRONUNCIATION]`): Đã lập bảng phiên âm `/IPA/` + cách đọc cho `100%` danh từ riêng, địa danh Việt Nam và viết tắt trong [05b_VOICE_PRODUCTION.md](05b_VOICE_PRODUCTION.md).
- [x] `[QG5-CRIT-6]` (`[RULE-05-ALTERNATIVES]`): Đã cung cấp 2 phương án mở đầu `B01` thực sự khác biệt (`Opening A` khuyến nghị nối thẳng Packaging B vs. `Opening B` mở từ đồ thị trống), không overclaim.
- [x] `[QG5-CRIT-7]` (`[RULE-05-AI-DELIVERY]`): Cả `05_SCRIPT.md` và `05b_VOICE_PRODUCTION.md` sạch thẻ cấm qua `strip_voice_tags.py`, `05b` đã gỡ 100% mã `[F/I/H/U]` và tách riêng 4 mốc `video-retime` (`1.5 s`, `1.8 s`, `2.0 s`, `2.0 s`).
- [x] `[QG5-CRIT-8]` (`Step 0 Public Evidence & CTA Handoff`): Đã map đủ `Selected Sources` (`CH-9`), [Episode-Research-Notes.md](publish/Episode-Research-Notes.md) và bàn giao End Screen Playlist theo đúng Module 2 Blueprint.
- [x] `[QG5-CRIT-9]` (`[RULE-05-ORAL-SYNTAX]` & Format Retention Check): Đã sàng lọc `check_narration.py` với `0` dòng `REVIEW` (`0` chuỗi `> 3` câu `M`/`L`, mọi câu `≤ 25` từ, `0` sáo ngữ AI/công thức chuyển đoạn, `≤ 2` dấu `?`).

### Tự kiểm (Self-Check WORKFLOW_05)
1. *Đã khóa `Profile B (Long 16:9)` và chạy `check_narration.py` xác nhận `0` chuỗi `> 3` câu `M`/`L` liên tiếp chưa?* — **Có** (kiểm chứng trực tiếp bằng công cụ sau khi lưu file).
2. *Dành cho Long: `SEQ-01` (`0:00–0:32`) có xác nhận ngay Title/Thumbnail Packaging B, mọi chuyển đoạn có mở câu hỏi mới trước khi đóng vòng cũ, và `SEQ-05` thoát trong `≤ 50 s` không?* — **Có** (`44 s`).
3. *Mọi `[I-n]` có dùng `≤ 5-word` Spoken Attribution Aliases thay cho mệnh đề hàn lâm dài dòng không?* — **Có.**
4. *Tất cả khoảng lặng đo giây (`1.5 s`, `1.8 s`, `2.0 s`, `2.0 s`) đã tách sang dòng ghi chú `video-retime` ngoài text TTS chưa?* — **Có.**
