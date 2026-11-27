# 05 — Kịch bản Hoàn chỉnh (Full Script · English)

<!-- SCHEMA: FULL_SCRIPT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, LANG_ROLE, NICHE_NAME, DATE, STATUS -->
- **Video:** Tập 3 · *Who Controlled the Village?* (`who-controlled-the-village`)
- **Định dạng:** Bản dài `16:9` <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Giọng kể & Nhịp độ Khóa theo Định dạng (`ACTIVE_SCRIPT_PROFILE`):** `Profile B: Long 16:9 (0–30s xác nhận Title/Thumbnail <=80 từ · Conversational Tension ~80% + Climax ~20% · Re-hook mở câu hỏi mới ở mỗi điểm chuyển Sequence · tương phản nhịp sóng S/M/L trần 25 từ · thoát nhanh SEQ-05 <=35–50s)`
- **Ngôn ngữ:** Tiếng Anh <!-- ENUM: "Tiếng Anh", "Tiếng Việt" -->
- **Vai trò ngôn ngữ:** Ngôn ngữ nguồn (Source Language) <!-- ENUM: "Ngôn ngữ nguồn (Source Language)", "Ngôn ngữ chuyển thể theo D-127" -->
- **Ngách:** AMN-13 · Where They Stood: Vietnam War
- **Ngày lập:** 2026-11-27 <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-5`
- **Trạng thái:** 🟢 Pass (QG-5 — sẵn sàng cho phúc kiểm QG-7 & Owner duyệt lại HG-2) <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-5)" -->
- **Căn cứ:** [Thiết kế Đạo diễn đã duyệt HG-1](../03_DIRECTOR_BLUEPRINT.md) (`VD-04`) · [Cấu trúc 16 nhịp QG-4](../04_STORY_ARCHITECTURE.md) · [Sổ Bằng chứng QG-2](../../02_SOURCE_DOSSIER.md)

---

## 1. Nhật ký Các Lượt Viết & Sàng lọc Nhịp câu (Pass Log & `check_narration.py` Vector)

<!-- REQUIRED: THREE_PASS_LOG_TABLE -->
<!-- RULES: Pass A (Structure, Open Loops & Evidence) -> Pass B (Conversational Tension & Spoken Aliases <=5 words) -> Pass C (Compression & S/M/L Rhythm Contrast). -->

| Lượt viết (Pass) | Mục tiêu trọng tâm | Số từ thực tế | Tốc độ WPM ước tính | Ngày hoàn thành | Ghi chú thay đổi & Kiểm định |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Pass A: Structure, Loops & Evidence** | Khớp 100% 16 nhịp (`B01–B16`), thực thi đủ `[OPEN-Q1]`, `[RE-HOOK-1/2]`, `[PAYOFF-Q1/Q3]`, gán đủ mã `[F/I/H/U]` và tách `Spoken Number Diet (≤ 5)` | `1,310` | — | 2026-11-26 | Đặt đủ 3 chân kiềng Mỹ–VNCH–Việt Nam và cầu nối Long An `1963` → Bến Tượng `1964`. |
| **Pass B: Conversational Tension** | Chuyển ~80% sang giọng kể trực diện sắc gọn (*smart-friend tone*), cài 6 `SF-n` và rút gọn toàn bộ `[I-n]` dùng `Spoken Alias ≤ 5 từ` | `1,225` | — | 2026-11-26 | Bỏ toàn bộ mệnh đề dẫn kiểu Wikipedia, chuyển câu hỏi mở giữa bài sang câu chốt căng thẳng trần thuật (`NR-7 ≤ 2` dấu `?`), loại sáo ngữ mở đầu. |
| **Pass C: Compression & `S/M/L` Rhythm** | Nén trần `≤ 25` từ/câu, phá chuỗi `> 3` câu `M`/`L` bằng câu đấm `S (≤ 7 từ)`, soát bằng `check_narration.py` và `strip_voice_tags.py` | `1,254` | `148–150 WPM` (`Chuck Miller`) | 2026-11-26 | Xác minh `0` chuỗi `> 3` `M`/`L`, `0` mục `REVIEW` trên `check_narration.py`, giữ đuôi `SEQ-05` ≤ `50 s`. |
| **Pass D: Retention Review Fixes** | Tách 2 nghịch lý, bỏ câu lặp ở `B04` & `B07`, nối nhân quả `B07→B08→B09`, nối thẳng `B11→B12→B13`, cụ thể hóa kết `B15` & playlist 3 câu hỏi | `1,183` | `148–150 WPM` (`Chuck Miller`) | 2026-11-26 | Giữ nguyên 100% mã `[F/I/H/U]`, hạ ngôn ngữ hành chính, kiểm lại `check_narration.py`. |
| **Pass E: Historiographical Neutrality** | Làm mềm `"held"` ở `B01`, thêm giả thuyết đo lường (`FRUS IV/360`), cân bằng vùng giữ vững (`An Giang` / miền Trung `I-06`), gắn nhãn khảo sát chiến tranh ở `B11` | `1,238` | `148–150 WPM` (`Chuck Miller`) | 2026-11-26 | Xác minh khớp `Evidence/`, giữ `0` lỗi `check_narration.py`. |
| **Pass F: International Audience, Source Entailment & ESL Listening Audit (`D-160`)** | Xử lý triệt để 17 phát hiện phản biện độc lập: (1) bỏ sự kiện giả định *"rechecked after dark"* (`B01`), cấp đủ *First-Mention Context* (`1963`, `U.S.-backed South Vietnam`, `Viet Cong`, `Diệm & Nhu`, `Pentagon Papers`, `American aid mission`, chức danh Hilsman & giải nghĩa `"little Dienbienphus"`); (2) dời `77 → 27 hamlets attacked` (`6 → 11/1963`) xuống `B05`, nén `SEQ-01` còn `79` từ (`≤ 80` từ); (3) nêu đủ 2 nguyên nhân cứu viện ở `B03`; (4) sửa diễn giải biểu đồ `VA-35` đúng mốc lập `11/5/1963` của JCS (bỏ suy diễn ô lưới trống); (5) trình bày đủ 3 nhóm an ninh khảo sát USIA ở `B11`, sửa nhân quả ngày `9/3` vs `14/3/1964` ở `B12`, chuẩn hóa chủ thể Bến Tượng `B13` (`1` thiếu tướng), thêm `"fatally flawed"` ở `B14`, viết lại kết `B15` trả lời thẳng tiêu đề; (6) thay toàn bộ thành ngữ/tiếng lóng khó nghe bằng tiếng Anh nói trong sáng | `1,239` | `148–150 WPM` (`Chuck Miller`) | 2026-11-27 | Lập bảng `§2b AA-01..AA-12` (`0` lỗi `High` còn mở), xác minh `check_narration.py` `0 REVIEW` (`88` câu) và `SEQ-01` = `79` từ (`~33.5 s` cả khoảng lặng). |

- **Tổng số từ bản hoàn thiện:** `1,239` từ *(trên `88` câu `B01–B15` Opening A theo bộ đếm `check_narration.py`; riêng `SEQ-01` = `79` từ `≤ 80` từ; không tính thẻ `Selected Sources` `10 s` + `End Screen` `10 s` hay Opening B đối chứng).*
- **Thời lượng đọc dự kiến (`words ÷ WPM + khoảng lặng + nhịp giữ hình`):** Ở tốc độ thực tế `~148–150 WPM` của giọng *Chuck Miller* (`AMN-13 EN`), `1,239 ÷ 148 = 8:22` lời đọc thuần + `7.3 s` khoảng lặng (`1.5 + 1.8 + 2.0 + 2.0 s`) + `~10 s` nhịp giữ đồ họa/bản đồ + `20 s` thẻ kết (`B16`) = **`8:59`** (thời lượng tự nhiên ở nháp hiện tại — không bị ép trần/sàn phút theo [D-163](../../../../../../Decisions/D-163_remove-long-form-duration-cap-natural-runtime.md)); `SEQ-01` = **`~33.5 s`**, và đuôi `SEQ-05` = **`~43.9 s` (`≤ 50 s`)**.
- **Tốc độ đọc tham chiếu (WPM):** `148–150 WPM` (mốc đo thực tế ElevenLabs *Chuck Miller*, trong dải `130–155 WPM` của `Profile B`).
- **Vector độ dài câu từ `check_narration.py` (`Sentence lengths:`):** `16 14 13 19 6 11 5 22 14 11 15 5 21 10 14 5 16 15 5 21 10 20 7 16 15 7 19 14 18 5 21 19 6 15 14 16 7 19 21 5 23 22 7 11 23 5 19 10 22 6 21 17 7 17 5 18 20 6 14 21 6 23 9 18 6 15 15 8 5 24 13 21 22 12 7 23 6 20 6 20 20 7 25 23 14 19 6 20` (`88` câu, **`0` mục `REVIEW`**, `0` chuỗi `> 3` câu `M`/`L` liên tiếp; khớp `100%` với `15,797` ký tự trong `05b`).

### Hai Phương án Mở đầu cho Beat `B01` (`[RULE-05-ALTERNATIVES]`)

| Phương án Mở đầu `B01` | Cách vào đề & Nối Packaging | Đánh đổi Giữ chân | Khuyến nghị |
| :--- | :--- | :--- | :---: |
| **Opening A *(Đề xuất — Nối thẳng Packaging B: Ngày vs. Đêm + Đủ bối cảnh người mới)*** | Mở ngay vào năm `1963` tại tỉnh Long An phía Nam Sài Gòn: ban ngày chính quyền miền Nam Việt Nam (được Mỹ hậu thuẫn) kiểm soát cổng làng với `219` ấp báo cáo hoàn thành tháng `9`, nhưng hai tháng sau ước tính chỉ còn `~45` ấp đạt chuẩn — dẫn thẳng tới câu hỏi *ai thực sự kiểm soát các làng này sau khi trời tối?* trong `79` từ (`~33.5 s`). | Xác nhận 100% lời hứa Title/Thumbnail (`Saigon Controlled the Day. Not the Night.`) trong `~33 s`, cấp đủ bối cảnh độc lập cho khán giả quốc tế chưa xem Tập 1–2 mà không bịa sự kiện kiểm tra đêm hay nhồi kép hai bộ thống kê. | 🟢 **Khuyến nghị** |
| **Opening B *(Dự phòng — Vào từ Biểu đồ Tháng 5/1963 của Lầu Năm Góc)*** | Mở bằng biểu đồ tháng `5/1963` của Bộ Quốc phòng Mỹ (`VA-35`: `~6.000` ấp hoàn thành tháng `4`, dự phóng `8.500` tháng `7`) làm bằng chứng lạc quan ở Washington, rồi kéo ngược về thực tế Long An `219 → ~45` cuối năm đó. | Tạo đối lập giấy tờ vs. thực địa sớm, nhưng làm lộ đinh thị giác `VA-35` của `SEQ-02/03` ngay từ đầu và chậm xác nhận hình ảnh *Ngày vs. Đêm* trên Thumbnail Packaging B. | ⚪ Dự phòng |

- **Lời Opening B để đối chứng (không tính vào tổng từ lời đọc chính):**
  > In May nineteen sixty-three, a Pentagon chart showed six thousand fortified villages completed across South Vietnam and projected eight thousand five hundred by July. [F-02] Officials pointed to those rising totals as proof rural pacification was succeeding. [F-02] Yet just south of Saigon in Long An province, an assessment late that year estimated only about forty-five of two hundred nineteen reported hamlets still met standards. [F-03]

---

## 2. Kịch bản Chi tiết từng Cảnh (Scene-by-Scene Script — Opening A)

<!-- REQUIRED: SCENE_SCRIPT_BLOCKS -->
<!-- RULE: Mọi câu khẳng định dữ kiện mang mã [F-n], [I-n], [H-n], [U-n] khớp 02_SOURCE_DOSSIER.md. Cấm bịa tâm lý [RED-03] & cấm Synthetic Event. Dùng <= 5-word Spoken Attribution Aliases cho [I-n]. SEQ-01 <= 80 từ. -->

### `SEQ-01` · Click-Promise Hook & Standalone Context · Day vs. Night (`0:00 – 0:33.5` · `79` từ `≤ 80`)

#### Beat `B01` (0:00 - 0:17.5) — Daytime Gates, Shrinking Standards
- **Tín hiệu hình ảnh (Visual Cue):** `VA-25k` `[T1-ARCHIVE]` (lồng khung `EP03_va25k_framed.png`, trạm gác cổng Long An ban ngày, nhãn `Long An · Feb 1963`) → `VA-24b` `[T2-ILLUSTRATIVE]` (cổng ấp & chòi canh + tựa `WHERE THEY STOOD · EPISODE III · WHO CONTROLLED THE VILLAGE?`) → đồ họa thanh tỷ lệ `EP03_gfx01` (`219 REPORTED` cuối tháng `9/1963` vs `~45 MET STANDARD` ước tính `30/11/1963`, không gán cảnh đi kiểm tra đêm).
- **Tín hiệu âm thanh (Audio Cue):** Tiếng điểm trầm nhẹ ở tựa tập (`SFX-12`), BGM dây trầm điềm tĩnh (`BGM-22`, `-24 dB`).
- **Lời dẫn (Narration):**
  > [thoughtfully]
  > In late nineteen sixty-three, South Vietnam's government still appeared to hold Long An province by day. [F-01][F-03]
  > Just south of Saigon, officials reported two hundred nineteen fortified villages completed by September. [F-01][F-03]
  > Two months later, a new estimate found only about forty-five still met standards. [F-03]

#### Beat `B02` (0:17.5 - 0:33.5) — Standalone Context & Central Question *(gồm `1.5 s` Khoảng lặng 1)*
- **Tín hiệu hình ảnh (Visual Cue):** `VA-04_MAP_CH12` `[T4-EXPLANATORY]` (bản đồ 3 cấp hạ xuống hành lang lúa gạo Sài Gòn – Long An) → `VA-17h` `[T2-ILLUSTRATIVE]` (dây thép gai qua đồng lúa, thẻ mục tiêu chương trình) → `VA-17e` `[T2-ILLUSTRATIVE]` (chòi canh chạng vạng phủ `FX-26` Night Grade giữ trong `1.5 s` khoảng lặng).
- **Tín hiệu âm thanh (Audio Cue):** Giọng đọc và nhạc ngắt sạch ở cuối câu hỏi, nhường **`1.5 s` Khoảng lặng 1 (`SFX-25` Room Tone `-36 dB`)**.
- **Lời dẫn (Narration):**
  > Backed by the United States, Saigon fortified villages to protect farmers and separate them from communist Viet Cong guerrillas. [F-01][I-09]
  > Long An guarded Saigon's food supply. [F-03]
  > If flags flew at noon, who controlled these villages after dark? [F-03][F-04][I-08]
- **Ghi chú dựng (`video-retime`):** Ngắt giọng và nhạc, giữ `1.5 s` Room Tone `-36 dB` (`SFX-25`) ngay sau câu hỏi này trên `VA-17e`.

---

### `SEQ-02` · Investigation & First Turn · Who Held the Night (`0:33.5 – 2:55`)

#### Beat `B03` (0:33.5 - 1:10) — Stretched Troops & the After-Dark Order
- **Tín hiệu hình ảnh (Visual Cue):** `VA-04_MAP_CH12` `[T4-EXPLANATORY]` (`Vùng 1: Long An`, đánh giá tháng `12/1963` của USOM · MAAG · Major Dao) → `VA-24a` `[T2-ILLUSTRATIVE]` (hào đất và chông tre) → `EP03_gfx03` (nêu đủ 2 rào cản trong `FRUS IV/352` tr. 688: quân chủ lực mỏng + lệnh cấm điều quân sau khi trời tối) → `VA-29` `[T2-ILLUSTRATIVE]` (phục kích đêm phủ `FX-26`).
- **Tín hiệu âm thanh (Audio Cue):** Tiếng điện tín ngắn (`SFX-27`) khi mở bức điện mật `7/12/1963`; BGM điều tra nhịp đều (`BGM-22`, `-22 dB`).
- **Lời dẫn (Narration):**
  > The answer begins at sundown. [F-04]
  > In December nineteen sixty-three, Earl Young of the American aid mission assessed Long An alongside military advisers and its new province chief. [F-03]
  > On paper, ditches, bamboo stakes, and watchtowers protected each settlement until regular soldiers arrived. [F-01][F-04]
  > In reality, Young identified two fatal gaps in that rescue plan. [F-04]
  > Regular forces were stretched too thin guarding bases and district towns to relieve attacked villages. [F-04]
  > Night orders locked them inside. [F-04]
  > Official policy prohibited regular troops from moving out to rescue a hamlet after dark, so help usually arrived the next morning. [F-04][I-01][SF-02]

#### Beat `B04` (1:10 - 1:47) — Ten to Twelve Farmers With Shotguns
- **Tín hiệu hình ảnh (Visual Cue):** `VA-24i` `[T2-ILLUSTRATIVE]` (`00:00–00:09`, dân vệ tập hợp trong ấp) → `VA-17e` `[T2-ILLUSTRATIVE]` (tháp canh cô độc lúc sẩm tối phủ `FX-26`) → `VA-18f` `[T2-ILLUSTRATIVE]` (hàng rào và vọng gác đồng trống) → `EP03_va25k_left.png` (`50 / 219` ấp còn giữ vũ khí, hơn `160` ấp nộp súng hoặc đào ngũ).
- **Tín hiệu âm thanh (Audio Cue):** Giữ nền dây trầm lắng (`BGM-22`, `-22 dB` đến `-24 dB`) dưới giọng kể điềm tĩnh.
- **Lời dẫn (Narration):**
  > For villagers inside the wire, that overnight gap changed everything. [F-04][I-01]
  > Typical hamlets relied on just ten to twelve poorly trained farmers armed with shotguns. [I-01][U-01]
  > No reinforcements came before dawn. [F-04][I-01]
  > Young reported that once word spread across Long An, local militia lost the will to resist. [I-01][SF-02]
  > In his account, just three or four guerrillas could demand entry and walk in unopposed. [I-01][SF-02]
  > The human cost was severe. [I-01]
  > Guerrillas killed hamlet chiefs and burned relocated homes, while defenders in over one hundred sixty hamlets turned in weapons or deserted. [F-03][I-01]

#### Beat `B05` (1:47 - 2:23) — Three Degrees of Breakdown & the `77 → 27` Reveal
- **Tín hiệu hình ảnh (Visual Cue):** `EP03_gfx04` `[T4-EXPLANATORY]` (sơ đồ 3 cấp độ làm tan rã ấp của Mặt trận Dân tộc Giải phóng: *Level 1: Phá lỏng · Level 2: Phá banh · Level 3: Phá dứt điểm*) → `VA-18c` `[T2-ILLUSTRATIVE]` (cổng tre phủ `FX-26`) → `VA-18a` `[T2-ILLUSTRATIVE]` (chông rào) → `EP03_gfx02` `[T4-EXPLANATORY]` (đối chiếu **`77` ấp bị đánh tháng `6/1963` vs. `27` ấp bị đánh tháng `11/1963`**, khoanh đỏ `27` theo giải thích của Earl Young).
- **Tín hiệu âm thanh (Audio Cue):** Giữ nhịp điều tra rành mạch (`BGM-22`, `-22 dB`).
- **Lời dẫn (Narration):**
  > Across southern Vietnam, that pressure followed an organized guerrilla strategy. [I-08]
  > Vietnamese historical studies describe how insurgents combined outside raids with political organizing inside the fences and persuasion aimed at guards. [I-08]
  > Weakened settlements broke down in three degrees. [I-08]
  > In some, guerrillas pushed aside local officials at night while Saigon's flag still flew by day. [I-08]
  > Elsewhere, residents and cadres tore down fences—or converted the earthworks into insurgent-held fighting villages. [I-08]
  > Long An's attack numbers hid that shift. [F-03][I-01]
  > Hamlets attacked fell from seventy-seven in June to twenty-seven in November—because, Young argued, only twenty-seven remained worth attacking. [F-03][I-01][SF-01]

#### Beat `B06` (2:23 - 2:55) — Re-Hook #1: The May 1963 Pentagon Curve *(gồm `1.8 s` Khoảng lặng 2)*
- **Tín hiệu hình ảnh (Visual Cue):** `VA-35` `[T1-ARCHIVE]` (biểu đồ `TABLE 2` tháng `5/1963` của JCS trong *Pentagon Papers* PDF tr. 47: zoom đường liền đạt `~6.000` ấp tháng `4/1963`, trượt lên nét đứt dự phóng `8.500` ấp vào `1/7/1963`, kèm thẻ trích nhận định JCS `<0.2% overrun` ngày `11/5/1963` — **tuyệt đối không gắn nhãn ngừng báo cáo lên lưới trống**) → `VA-17e` (chòi canh sẩm tối kèm câu hỏi mở `FX-09`) → giữ cận trang `VA-35` trong `1.8 s` khoảng lặng.
- **Tín hiệu âm thanh (Audio Cue):** Tiếng lật giấy nhẹ (`SFX-28`) khi mở `VA-35`; `BGM-22` rút hết nhường **`1.8 s` Khoảng lặng 2 (`SFX-25` `-36 dB`)**.
- **Lời dẫn (Narration):**
  > Yet earlier that year, briefings in Washington had painted a picture of rapid success. [F-02]
  > A secret Defense Department study—later known as the Pentagon Papers—preserved a May nineteen sixty-three military chart. [F-02]
  > Its solid line climbed fast. [F-02]
  > Reported completions reached roughly six thousand fortified hamlets by April, with a dashed line projecting eight thousand five hundred by July. [F-02][SF-05]
  > Because fewer than one percent had been overrun in battle, American military chiefs suggested villagers were finding peace inside. [F-02]
  > Long An exposed a deeper question. [F-03][H-01]
  > If night security could unravel so quickly, what were those rising completion counts actually measuring? [F-02][H-01]
- **Ghi chú dựng (`video-retime`):** Giữ `1.8 s` Room Tone `-36 dB` (`SFX-25`) trên trang biểu đồ `VA-35` trước khi sang `SEQ-03`.

---

### `SEQ-03` · Escalation, System & Cost · Paper Incentives to Broken Command (`2:55 – 5:45`)

#### Beat `B07` (2:55 - 3:38) — Three Competing Explanations & Forced Labor
- **Tín hiệu hình ảnh (Visual Cue):** `EP03_s25_ground-vs-tally.png` (đối chiếu cổng Long An `VA-25k` với bảng công vụ `VA-25f` trên nền `#0F1216`) → `EP03_va25g_framed.png` (vạch sáng dòng `Long An` cạnh thẻ cơ chế phân bổ ngân sách `FRUS IV/360`) → `VA-17c` `[T2-ILLUSTRATIVE]` (dân làng đào đắp công sự dưới nắng bên lời Tướng Trần Văn Đôn) → `EP03_gfx05` (3 khả năng song song của `H-01`) → `VA-18f` `[T2-ILLUSTRATIVE]`.
- **Tín hiệu âm thanh (Audio Cue):** Đổi màu nhạc sang **`BGM-19` take 2** (`-24 dB`), chấm nhẹ tiếng lật giấy (`SFX-28`).
- **Lời dẫn (Narration):**
  > By December, officials in Washington and Saigon debated three explanations for Long An's collapse. [H-01]
  > Earl Young's report pointed to real villages losing protection and falling under guerrilla control at night. [H-01][I-01]
  > White House staff added two other factors. [I-03][H-01]
  > Provinces received more funding when they reported more completed hamlets, giving local chiefs a financial reason to inflate totals. [I-03]
  > South Vietnamese General Trần Văn Đôn told American diplomats that corrupt officials forced villagers to build useless hamlets for budget money. [I-02]
  > Measurement may have shifted too. [I-03][H-01]
  > White House adviser Michael Forrestal noted the alarming drop might partly reflect a new government taking a harder look at an old program. [I-03][H-01]

#### Beat `B08` (3:38 - 4:18) — After the Coup: Saigon's Own Audit & Village Resentment
- **Tín hiệu hình ảnh (Visual Cue):** `VA-37` `[T2-ILLUSTRATIVE]` (biểu tình Sài Gòn `1964` minh họa biến động chính trị kèm thẻ tách riêng `1 NOVEMBER 1963 · COUP IN SAIGON`) → `VA-04_MAP_CH12` (`Vùng 3: Đồng bằng sông Cửu Long`, hiển thị số liệu `Kiên Giang: 37/197 valid` & `Vĩnh Long stalled` theo `Spoken Number Diet`) → `VA-24c` `[T2-ILLUSTRATIVE]` (`00:18–00:29.5`, Lương Phú A) → `EP03_va25c_framed.png` (gạch chân `"not designed to imprison people"` đối chiếu kết luận `16/11/1963`).
- **Tín hiệu âm thanh (Audio Cue):** Tiếng gõ phím nhẹ (`SFX-30`) ở mốc đảo chính; giữ nền `BGM-19` (`-24 dB`).
- **Lời dẫn (Narration):**
  > That new government took power in November nineteen sixty-three, when South Vietnamese generals overthrew President Ngô Đình Diệm and his brother Nhu. [F-05][I-09]
  > Nhu had personally directed the hamlet campaign. [I-09]
  > After the coup, military leaders audited provincial records stored in Saigon. [I-04]
  > In the Mekong Delta, Kiên Giang officials reported that most listed hamlets lacked real defenses—and acknowledged hiding bad news out of fear. [I-04][SF-03]
  > Generals also examined village grievances. [I-05]
  > Their mid-November review concluded that rushed, forced relocation and heavy financial demands had turned rural families against the program. [I-05]

#### Beat `B09` (4:18 - 4:58) — Command Breakdown From Province to Outpost
- **Tín hiệu hình ảnh (Visual Cue):** `VA-16b` `[T1-ARCHIVE]` (*Pentagon Papers* tr. `iv`, khoanh sáng câu `"when they died it died, too"`) → `EP03_gfx06` (`35 / 41` tỉnh trưởng bị thay toàn quốc · `6` tỉnh trưởng Long An trong vài tuần) → `VA-04_MAP_CH12` (sơ đồ đứt gãy chuỗi chỉ huy từ Sài Gòn xuống huyện/ấp) → `VA-31` `[T2-ILLUSTRATIVE]` (nhân viên điện đài ấp Bàu Trai chờ lệnh).
- **Tín hiệu âm thanh (Audio Cue):** Giữ nhịp điều tra trầm (`BGM-19`, `-22 dB` đến `-24 dB`).
- **Lời dẫn (Narration):**
  > Recognizing those failures did not restore security in the countryside. [F-05][I-03]
  > The Pentagon Papers later concluded that because the hamlet program was tied so closely to Diệm and Nhu, it died with them. [I-09]
  > The chain of command broke down. [F-05][I-03]
  > Saigon's new rulers replaced nearly every province chief tied to the old government—putting Long An through six governors in weeks. [F-05]
  > With leadership constantly changing, district officers stopped taking initiative, leaving rural outposts without clear orders or support. [I-03]

#### Beat `B10` (4:58 - 5:45) — Disarmed Militia, "Little Dienbienphus" & Re-Hook #2
- **Tín hiệu hình ảnh (Visual Cue):** `VA-04_MAP_CH12` (bản đồ phân hóa vùng miền tháng `3/1964`: An Giang / Quảng Ngãi còn giữ được vs. vành đai quanh Sài Gòn suy sụp) → `VA-24i` `[T2-ILLUSTRATIVE]` (`00:21.0–00:32.5`, dân vệ Bình Dương bị giải giáp) → `VA-17g` `[T2-ILLUSTRATIVE]` (lô cốt đất & kẽm gai bên cảnh báo Hilsman) → `VA-30` `[T2-ILLUSTRATIVE]` (người dân và trẻ nhỏ trong ấp + thẻ câu hỏi mở `FX-09`).
- **Tín hiệu âm thanh (Audio Cue):** `BGM-19` hạ dần ở 2 giây cuối nhường sang không khí lắng đọng của `SEQ-04`.
- **Lời dẫn (Narration):**
  > Even so, security varied sharply by region. [F-05][I-06]
  > In An Giang and parts of the central coast, many hamlets held firm and roads stayed open. [I-06]
  > Around Saigon, defenses unraveled fast. [I-06]
  > By March nineteen sixty-four, Pentagon reports noted authorities in Bình Dương disarming village guards they no longer trusted. [I-06]
  > American State Department official Roger Hilsman compared these isolated outposts to Dien Bien Phu, where French forces had been surrounded. [I-07][SF-04]
  > Weak forts became guerrilla supply depots. [I-07][SF-04]
  > With defenses failing around Saigon, everything now depended on how rural families themselves responded. [I-07][SF-04]

---

### `SEQ-04` · Climax & Delayed Epiphany · Civilian Attitudes & the 1964 Stress-Test (`5:45 – 8:05`)

#### Beat `B11` (5:45 - 6:22) — `1,250` Families in Long An: Three Security Tiers *(gồm `2.0 s` Khoảng lặng 3)*
- **Tín hiệu hình ảnh (Visual Cue):** `VA-24j` `[T2-ILLUSTRATIVE]` (`00:21.5–00:32.0`, cư dân và trẻ em bên dãy nhà sau hàng rào) → `EP03_gfx07` `[T4-EXPLANATORY]` (biểu đồ **3 nhóm làng** trong khảo sát USIA `1.250` hộ Long An từ `FRUS 1964 d90`, gắn nhãn nổi bật **`INSECURE VILLAGES ONLY: 75% Opposed Both ("A Plague on Both Their Houses") · 25% Silent`** kèm chú thích điều kiện phỏng vấn thời chiến) → `VA-24j` (`00:01.8–00:10.3`, ánh nhìn qua mắt lưới kẽm gai giữ tĩnh `2.0 s` khoảng lặng).
- **Tín hiệu âm thanh (Audio Cue):** Chuyển sang **`BGM-21b`** (cello & piano thưa `-24 dB`), ngắt hoàn toàn trước **`2.0 s` Khoảng lặng 3 (`SFX-25` `-36 dB`)**.
- **Lời dẫn (Narration):**
  > [quietly]
  > Early in nineteen sixty-four, a wartime United States Information Agency survey interviewed one thousand two hundred fifty families in Long An. [I-07]
  > Attitudes tracked security on the ground. [I-07]
  > In very secure villages that also received schools or wells, respondents voiced strong support for the government, while relatively secure villages split evenly. [I-07]
  > In insecure villages, interviewers heard a starkly different answer. [I-07][SF-04]
  > Seventy-five percent rejected both the government and the Viet Cong—calling them a plague on both their houses. [I-07][SF-04][U-01]
  > The other twenty-five percent stayed silent. [I-07][SF-04][U-01]
- **Ghi chú dựng (`video-retime`):** Tắt giọng và nhạc, giữ `2.0 s` Room Tone `-36 dB` (`SFX-25`) trên `VA-24j` để sức nặng của `25%` im lặng vang lên.

#### Beat `B12` (6:22 - 6:58) — March 1964 Rebranding: New Name, Heavier Firepower
- **Tín hiệu hình ảnh (Visual Cue):** `EP03_gfx08` (Sắc lệnh `103-SL/CT` ngày `9/3/1964` lập *Ấp Tân Sinh* vs. pháo kích tăng `10x` / không kích `3x`) → `VA-36` `[T2-ILLUSTRATIVE]` (phi đội `UH-1B` Vĩnh Long `4/10/1964`, `contain`) → `EP03_va38_framed.png` (`VA-38` `LOW-RES` lồng khung + câu hỏi phép thử `FX-09`).
- **Tín hiệu âm thanh (Audio Cue):** `BGM-22` dâng lực trở lại (`-22 dB`); tiếng máy bay xa thoảng nhẹ có kiểm soát (`SFX-14` `-28 dB`, công khai âm thanh thiết kế).
- **Lời dẫn (Narration):**
  > By March nineteen sixty-four, Saigon had begun reorganizing the faltering program under a new name. [F-06]
  > Decree one hundred three dissolved the old committees and rebranded the effort New Life Hamlets. [F-06]
  > New directives promised minimal relocation and prompt compensation. [I-13]
  > On the ground, fighting intensified. [I-10][I-13]
  > After insurgents overran the pioneer Mekong Delta model hamlet of Phước Ngươn B, South Vietnamese records show artillery and airstrikes surging across contested provinces. [I-10][I-13]
  > One model village north of Saigon soon put that strategy to the test. [F-06][I-11]

#### Beat `B13` (6:58 - 7:43) — The 92-Day Campaign at Bến Tượng (`May–Sept 1964`)
- **Tín hiệu hình ảnh (Visual Cue):** `VA-04_MAP_CH12` (`Vùng 2: Bến Cát · Bến Tượng`, tỉnh Bình Dương phía Bắc Sài Gòn) → `VA-17b` `[T2-ILLUSTRATIVE]` + trục `FX-15` `92-DAY CAMPAIGN · MAY – SEPT 1964` → `VA-17f` `[T2-ILLUSTRATIVE]` (đánh chiếm vũ khí bên trong & phiên tòa tháng `8/1964`) → `VA-36` `[T2-ILLUSTRATIVE]` (một thiếu tướng VNCH & tỉnh trưởng bay trực thăng xuống đầu tháng `9/1964`) → `VA-28` `[T2-ILLUSTRATIVE]` (`>85 / 201` hộ dân dỡ mái tôn, gỗ về xóm cũ).
- **Tín hiệu âm thanh (Audio Cue):** Căng thẳng đẩy lên đỉnh ở chiến dịch `92` ngày, hạ nhẹ ở cảnh các hộ dân dỡ nhà quay về (`BGM-22`, `-22 dB` → `-24 dB`).
- **Lời dẫn (Narration):**
  > In Bình Dương province, two hundred one relocated families had lived inside the showcase hamlet of Bến Tượng since nineteen sixty-two. [I-11]
  > According to a Vietnamese study, local communist cadres, guerrillas, and residents launched a ninety-two-day campaign to dismantle it in May nineteen sixty-four. [I-11][SF-06]
  > Operatives seized guards' weapons inside the fence, fueling distrust within the garrison. [I-11]
  > In August, insurgents convened a public trial. [I-11]
  > After they tried the hamlet chief before residents, a South Vietnamese general and the province chief flew in by helicopter in early September. [I-11][SF-06]
  > Military leaders failed to regain control. [I-11]
  > By late September, more than eighty-five families had dismantled their tin roofs and timber to return to their former homes. [I-11][SF-06]

#### Beat `B14` (7:43 - 8:25) — Late Cognitive Epiphany (`Fatally Flawed` & `Case Not Proved`) *(gồm `2.0 s` Khoảng lặng 4 · mốc `85%–92%`)*
- **Tín hiệu hình ảnh (Visual Cue):** `VA-04_MAP_CH12` (bản đồ kiểm soát lãnh thổ `1964` theo `FRUS I/84`: tách rõ `~40% South Vietnam-wide` và `90% Long An & Bình Dương`) → `EP03_gfx09` (đối xứng sử học Việt Nam vs. 3 lớp kết luận *Pentagon Papers*) → `VA-16c` `[T1-ARCHIVE]` (trang `v` giải mật *Pentagon Papers*: hiển thị đoạn `"fatally flawed in its conception"` rồi `FX-03` Spotlight + `FX-24` gạch chân đồng đúng 3 chữ `"case not proved"`, giữ tĩnh `2.0 s` khoảng lặng 4).
- **Tín hiệu âm thanh (Audio Cue):** `BGM-22` lắng dần rồi rút sạch trước **`2.0 s` Khoảng lặng 4 (`SFX-25` `-36 dB`)**; cue nhạc kết `BGM-11` bắt đầu ngay sau khoảng lặng.
- **Lời dẫn (Narration):**
  > [thoughtfully]
  > Bến Tượng reflected a wider shift. [I-10][I-12]
  > By nineteen sixty-four, wide belts around Saigon and much of the Mekong Delta lay under insurgent control or heavy influence. [I-06][I-12]
  > Vietnamese official histories later argued that forced relocation was bound to fail against a guerrilla movement rooted among rural villagers. [H-02][I-12]
  > Pentagon analysts offered a more layered verdict. [I-14][H-02]
  > Their study found the program failed—and noted strong evidence its design was fatally flawed because resettlement alienated the very villagers it meant to win. [I-14]
  > Yet because rushed building, corruption, and the coup distorted execution, the Pentagon Papers judged broader counterinsurgency doctrine in three words: case not proved. [I-14]
- **Ghi chú dựng (`video-retime`):** Giữ `2.0 s` Room Tone `-36 dB` (`SFX-25`) trên trang hồ sơ `VA-16c` nổi chữ `"case not proved"` trước khi cue nhạc kết `BGM-11` cất lên.

---

### `SEQ-05` · Fast Landing & Bridge (`8:25 – 9:10`, tổng `~45.5 s ≤ 50 s`)

#### Beat `B15` (8:25 - 8:50.5) — Answering the Central Question & Series Bridge
- **Tín hiệu hình ảnh (Visual Cue):** `VA-24b` `[T2-ILLUSTRATIVE]` (`00:05–00:18`, cổng ấp và chòi canh lúc chiều muộn khép vòng Ngày vs. Đêm của `S02`) → `EP03_gfx10` `[T4-EXPLANATORY]` (thẻ hành trình 3 câu hỏi bộ ba *The Strategic Hamlet Program*).
- **Tín hiệu âm thanh (Audio Cue):** Cue nhạc kết tách riêng **`BGM-11`** (`-24 dB` → `-22 dB`) đỡ nhẹ dưới giọng đọc điềm tĩnh.
- **Lời dẫn (Narration):**
  > Saigon could count a village secured at noon without protecting its residents after dark. [F-03][F-04][I-03]
  > Across contested parts of Long An and the delta, communist guerrillas governed the night as government defenses hollowed out. [F-03][I-01][I-06][I-08]
  > Control belonged to whoever could stay. [F-04][I-07]
  > Episode One explores why this fortress strategy was built, and Episode Two follows daily life for families inside the wire. [I-09][I-11]

#### Beat `B16` (8:50.5 - 9:10.5) — Selected Sources Card (`CH-9`) & End Screen *(không lời đọc)*
- **Tín hiệu hình ảnh (Visual Cue):**
  - `10 s` đầu (`S61`): Thẻ `Selected Sources` (`EP03_selected-sources.png`, `CH-9`; chỉ dẫn `Episode-Research-Notes.md` ở phần mô tả).
  - `10 s` cuối (`S62`): Màn hình kết chuẩn **WHERE THEY STOOD** (`EP03_end-screen.png`; vùng phải đặt nút Subscribe + ô xem tiếp trỏ vào **Playlist *The Strategic Hamlet Program***; không chữ giữ chỗ).
- **Tín hiệu âm thanh (Audio Cue):** Giữ nhạc kết `BGM-11` trọn `20 s`, giảm dần tự nhiên ở giây cuối. *(Không đọc lời kêu gọi Subscribe).*

---

**Bàn giao phần kết và nguồn (`Step 0 Handoff`):**
- **Thẻ `Selected Sources` trên màn hình (`S61`, `10 s`):**
  1. *Foreign Relations of the United States* (`1961–1963` Vol. IV, doc. 352 & 360; `1964–1968` Vol. I, doc. 84, 90, 154)
  2. *The Pentagon Papers*, Part IV.B.2 (`NARA 5890494`, declassified 2011)
  3. National Archives Center II (TTLTQG II) via Phạm Đức Thuận (`2017`) & Huỳnh Thị Liêm (`2006`)
  4. U.S. National Archives 16mm Film (`NAID 28773`, `28774`, `652988`) & Army Signal Corps (`111-CCV`)
- **Hồ sơ chi tiết cho khán giả tự kiểm chứng:** Đã đồng bộ [Episode-Research-Notes.md](publish/Episode-Research-Notes.md) lưu đầy đủ số liệu phụ (`35/41` tỉnh trưởng, `37/197` Kiên Giang, `413 → 275` Quảng Ngãi, `405 → 14` Cà Mau, `104` lượt Đông Lợi, `~40% / 90%` lãnh thổ `3/1964`, và ghi chú ngày lập `11/5/1963` của biểu đồ JCS `TABLE 2`).
- **CTA màn hình kết:** Đã chuyển đúng hướng văn bản + nút Playlist từ `03_DIRECTOR_BLUEPRINT.md` Module 2 (không đọc lời mời Subscribe).

---

## 2b. Kiểm toán Giả định Khán giả & Bằng chứng Gốc (`AA-01`..`AA-12` & `§2b.4`, [D-160](../../../../../../Decisions/D-160_channel-wide-audience-assumption-audit-aa01-to-aa12.md))

| Mã kiểm | Vị trí (`Beat / Câu`) | Phát hiện giả định hoặc trượt bằng chứng (trước `Pass F`) | Mức độ | Hành động xử lý trong `Pass F` & Bàn giao Tầng 6 |
| :---: | :---: | :--- | :---: | :--- |
| `AA-01` / `AA-03` | `B01–B02` | Mở đầu cũ thiếu năm `1963` (mãi `B03` mới đọc), chưa nói Sài Gòn thuộc chính quyền miền Nam Việt Nam do Mỹ hậu thuẫn hay phe đối lập là du kích cộng sản (*Viet Cong*), và giản lược mục tiêu Ấp Chiến lược thành chỉ "nhốt dân". | `High` | **Đã sửa (`🟢`):** Đưa ngay `late nineteen sixty-three`, `South Vietnam's government`, `Just south of Saigon`, `Backed by the United States`, mục tiêu bảo vệ nông dân & tách khỏi `communist Viet Cong guerrillas` vào `B01–B02` trong `79` từ (`≤ 80` từ). |
| `§2b.4` (*Synthetic Event*) | `B01` câu 3 & `S03` | Viết *"rechecked the same defense ring after dark"* — ghép ước tính `30/11/1963` với lệnh cấm đi đêm thành cuộc kiểm tra ban đêm không có trong `FRUS IV/352`. | `High` | **Đã sửa (`🟢`):** Đổi thành *"Two months later, a new estimate found only about forty-five still met standards."* và đổi tiêu đề `EP03_gfx01` bỏ chữ *"After Sundown"*. |
| `AA-08` & `§2b.4` (*Unit/Window*) | `B02` & `B05` | Đặt chung `219 → 45` (`9–11/1963`) với `77 → 27` (`6–11/1963`) trong Hook làm `SEQ-01` vọt lên `110` từ (`52 s` thu thật), và gọi nhầm `hamlets attacked` thành `attacks` / `"barely 27 intact"`. | `High` | **Đã sửa (`🟢`):** Chuyển `77 → 27` xuống `B05`, ghi đúng đơn vị `Hamlets attacked fell from seventy-seven in June to twenty-seven in November—because, Young argued, only twenty-seven remained worth attacking`; cập nhật `EP03_gfx02`. |
| `AA-02` & `§2b.4` (*Causal*) | `B03` câu 2, 4–6 | Dùng từ tắt `USOM` chưa giải nghĩa và viết *"a single standing rule"*, bỏ sót nguyên nhân thứ nhất trong `FRUS IV/352` ¶5 (thiếu quân chủ lực). | `High` | **Đã sửa (`🟢`):** Đổi `USOM` thành *"the U.S. aid mission"*; nêu rõ cả 2 lỗ hổng của Young (quân chủ lực mỏng + lệnh cấm điều quân sau khi trời tối) và đồng bộ `EP03_gfx03`. |
| `AA-11` | `B04`, `B05`, `B08` | Dùng từ tuyệt đối hóa tâm lý tập thể (`each village`, `every choice`, `nobody`), trình bày 3 mức phá ấp như trình tự cố định mọi làng Long An, và dùng từ phán xét (`confessed`, `hollow`, `rot`). | `Medium` | **Đã sửa (`🟢`):** Quy nguồn rõ về Young ở `B04`, đổi sang *"broke down in three degrees"* ở `B05` (`EP03_gfx04`), và dùng động từ trung tính `reported`, `acknowledged`, `concluded` ở `B08`. |
| `AA-07` & `§2b.4` (*Chart Date*) | `B06` & Shot `S22` | Chưa giới thiệu *Pentagon Papers* là gì, đọc lệch tháng `4` thành `5`, và suy diễn phần lưới trống cuối `1963–1964` trên `VA-35` là ngừng báo cáo (thực tế biểu đồ JCS vẽ ngày `11/5/1963`). | `High` | **Đã sửa (`🟢`):** Giới thiệu *"A secret Defense Department study—later known as the Pentagon Papers—preserved a May nineteen sixty-three military chart"*, bỏ hẳn câu *"the ink stops / blank grid"*, và bàn giao Tầng 6 sửa thẻ `S22` sang trích nhận định JCS ngày `11/5/1963` (`<0.2% overrun`). |
| `AA-04` / `AA-06` | `B08–B10` | Nhắc *"the overthrown brothers"* khi chưa giới thiệu Ngô Đình Nhu là người điều hành chương trình; ghi Hilsman là *"intelligence analyst"* và dùng ẩn dụ *"little Dienbienphus"* không giải nghĩa. | `High` | **Đã sửa (`🟢`):** Giới thiệu *"President Ngô Đình Diệm and his brother Nhu. Nhu had personally directed the hamlet campaign"* ở `B08`; ghi *"U.S. State Department official Roger Hilsman"* và giải nghĩa ngay trận Pháp bị bao vây ở Điện Biên Phủ biến đồn yếu thành kho súng cho du kích ở `B10`. |
| `§2b.4` (*Subgroup & Chronology*) | `B11`, `B12`, `B15` | `B11` dùng từ *"vanished"*, thành ngữ *"plague on both their houses"* chưa giải nghĩa; `B12` nối nhân quả ngược từ memo `14/3/1964` sang Sắc lệnh `9/3/1964`; `B15` viết sai *"75% of households walk away"*. | `High` | **Đã sửa (`🟢`):** `B11` nêu đủ 3 nhóm an ninh, giải nghĩa *"rejected both the government and the Viet Cong"* trước thành ngữ, khóa `75%/25%` vào `In insecure villages` (vẽ lại `EP03_gfx07` đủ 3 bậc); `B12` chuyển sang mốc thời gian `By March 1964` và giới thiệu `Phước Ngươn B`; `B15` bỏ câu lỗi `75%`, trả lời thẳng câu hỏi tiêu đề. |
| `AA-11` / `AA-12` | `B13`, `B14` | `B13` viết thiếu vai trò cán bộ huyện/cơ sở (`SRC-465` tr. 161), viết số nhiều `generals` (nguồn chỉ ghi 1 thiếu tướng Năm Thành Cao) và tiếng lóng `"The brass"`; `B14` thiếu vế *"fatally flawed in its conception"* (tr. `v` `VA-16c`) và thuật ngữ `"people's war"` chưa giải nghĩa. | `High` | **Đã sửa (`🟢`):** `B13` quy nguồn *"According to a Vietnamese study"*, nêu rõ cán bộ + du kích + cư dân, sửa thành *"a South Vietnamese general"* (`S52`), thay `"The brass"` bằng *"Military leaders"*; `B14` giải nghĩa `"guerrilla movement rooted among rural villagers"` và bổ sung đủ 3 lớp nhận định của *Pentagon Papers* (`EP03_gfx09`). |
| `AA-12` (*ESL Ear*) | Toàn bài (`B06, B07, B09, B12, B13`) | Các cụm trừu tượng/lóng (`Trace this chart`, `Money followed paperwork`, `Power snapped at the top`, `Reality swung the other way`, `The brass could not hold it`) gây khựng cho khán giả nghe tiếng Anh lần đầu. | `Medium` | **Đã sửa (`🟢`):** Thay toàn bộ bằng câu chủ động, từ vựng tường minh dễ hiểu ngay lần nghe đầu tiên mà vẫn giữ nhịp đấm `S (5–7 từ)`. |

---

## 3. Rà soát Tiêu chuẩn Cổng QG-5 (Evaluation Matrix)

<!-- REQUIRED: SCRIPT_EVALUATION_CHECKLIST -->
- [x] `[QG5-CRIT-1]` (`[RULE-05-PASS-LOG]`): Nhật ký §1 ghi đủ các lượt viết từ `Pass A` → `Pass F` kèm ngày, số từ thực tế và ghi chú chỉnh sửa cụ thể.
- [x] `[QG5-CRIT-2]` (`Format Runtime Fit`): Tổng `1,239` từ khớp tốc độ `148–150 WPM` (*Chuck Miller*), cộng `7.3 s` khoảng lặng + nhịp giữ đồ họa + `20 s` thẻ kết nằm ở **`~8:59`** (khớp thời lượng tự nhiên hiện tại của `04`, không ép trần phút theo `D-163`), `SEQ-01` đúng **`79` từ (`≤ 80` từ, `~33.5 s`)**, và đuôi `SEQ-05` đúng **`~43.9 s ≤ 50 s`**.
- [x] `[QG5-CRIT-3]` (`[RULE-05-TAGGING]`, `[RULE-05-LEVEL-FREEZING]`): `100%` câu khẳng định dữ kiện gắn mã `[F-n]`, `[I-n]`, `[H-n]`, `[U-n]` khớp `02_SOURCE_DOSSIER.md` với bảo toàn tuyệt đối *Source Entailment* (`0` sự kiện ghép giả định, chuẩn đơn vị `hamlets attacked` & nhóm con `insecure villages`, chuẩn ngày lập biểu đồ `5/1963` và trình tự tháng `3/1964`); toàn bộ `[I-n]` quy nguồn gọn tự nhiên.
- [x] `[QG5-CRIT-4]` (`[RULE-05-NO-FABRICATION]`): `0` bịa đặt nội tâm/thoại giả `[RED-03]`; mọi trạng thái con người neo trực tiếp vào `SF-01..SF-06` với quy gán rõ ràng.
- [x] `[QG5-CRIT-5]` (`[RULE-05-PRONUNCIATION]`): Đã lập bảng phiên âm `/IPA/` + cách đọc cho `100%` danh từ riêng, địa danh và thuật ngữ trong [05b_VOICE_PRODUCTION.md](05b_VOICE_PRODUCTION.md).
- [x] `[QG5-CRIT-6]` (`[RULE-05-ALTERNATIVES]`): Đã cung cấp 2 phương án mở đầu `B01` thực sự khác biệt (`Opening A` khuyến nghị nối thẳng Packaging B vs. `Opening B` mở từ biểu đồ tháng `5/1963`), `0` Hook Overclaim.
- [x] `[QG5-CRIT-7]` (`[RULE-05-AI-DELIVERY]`): Cả `05_SCRIPT.md` và `05b_VOICE_PRODUCTION.md` sạch thẻ cấm qua `strip_voice_tags.py`, `05b` gỡ 100% mã `[F/I/H/U]` và tách riêng 4 mốc `video-retime` (`1.5 s`, `1.8 s`, `2.0 s`, `2.0 s`).
- [x] `[QG5-CRIT-8]` (`Step 0 Public Evidence & CTA Handoff`): Đã map đủ `Selected Sources` (`CH-9`), [Episode-Research-Notes.md](publish/Episode-Research-Notes.md) và bàn giao End Screen Playlist theo đúng Module 2 Blueprint.
- [x] `[QG5-CRIT-9]` (`[RULE-05-ORAL-SYNTAX]` & Format Retention Check): Đã sàng lọc `check_narration.py` với `0` dòng `REVIEW` (`0` chuỗi `> 3` câu `M`/`L`, mọi câu `≤ 25` từ, `0` sáo ngữ AI/công thức chuyển đoạn, `≤ 2` dấu `?`).
- [x] `[QG5-CRIT-10]` (`[RULE-05-AUDIENCE-ASSUMPTION-AUDIT]`): Đã thực hiện kiểm toán người nghe lần đầu theo `AA-01`..`AA-12` & `§2b.4` trong Mục `2b`, đóng `100%` mục `High` & `Medium` và bàn giao yêu cầu thẻ đồ họa `AA-07` sang Tầng 6.

### Tự kiểm (Self-Check WORKFLOW_05)
1. *Đã khóa `Profile B (Long 16:9)` và chạy `check_narration.py` xác nhận `0` chuỗi `> 3` câu `M`/`L` liên tiếp chưa?* — **Có.**
2. *Dành cho Long: `SEQ-01` (`≤ 80` từ) có xác nhận ngay Title/Thumbnail Packaging B kèm đủ bối cảnh người xem mới, mọi chuyển đoạn có mở câu hỏi mới, và `SEQ-05` thoát trong `≤ 50 s` không?* — **Có** (`SEQ-01` = `79` từ, `SEQ-05` = `~43.9 s`).
3. *Mọi `[I-n]` có dùng quy nguồn gọn tự nhiên và bảo toàn 100% ranh giới chứng cứ gốc không?* — **Có.**
4. *Tất cả khoảng lặng đo giây (`1.5 s`, `1.8 s`, `2.0 s`, `2.0 s`) đã tách sang dòng ghi chú `video-retime` ngoài text TTS chưa?* — **Có.**
