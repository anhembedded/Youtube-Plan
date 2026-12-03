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
- **Trạng thái:** 🟢 Pass (QG-5) <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-5)" -->
- **Căn cứ:** [Thiết kế Đạo diễn đã duyệt HG-1](../03_DIRECTOR_BLUEPRINT.md) (`VD-04`) · [Cấu trúc 16 nhịp QG-4](../04_STORY_ARCHITECTURE.md) · [Sổ Bằng chứng QG-2](../../02_SOURCE_DOSSIER.md)

---

## 1. Nhật ký Các Lượt Viết & Sàng lọc Nhịp câu (Pass Log & `check_narration.py` Vector)

<!-- REQUIRED: THREE_PASS_LOG_TABLE -->
<!-- RULES: Pass A (Structure, Open Loops & Evidence) -> Pass B (Conversational Tension & Spoken Aliases <=5 words) -> Pass C (Compression & S/M/L Rhythm Contrast). -->

| Lượt viết (Pass) | Mục tiêu trọng tâm | Số từ thực tế | Tốc độ WPM ước tính | Ngày hoàn thành | Ghi chú thay đổi & Kiểm định |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Pass A: Structure, Loops & Evidence** | Khớp 100% 16 nhịp (`B01–B16`), thực thi đủ `[OPEN-Q1]`, `[RE-HOOK-1/2]`, `[PAYOFF-Q1/Q3]`, gán đủ mã `[F/I/H/U]` và tách `Spoken Number Diet (≤ 5)` | `1,310` | — | 2026-11-26 | Đặt đủ 3 chân kiềng Mỹ–VNCH–Việt Nam và cầu nối Long An `1963` → Bến Tượng `1964`. |
| **Pass B: Conversational Tension** | Chuyển ~80% sang giọng kể trực diện sắc gọn (*smart-friend tone*), cài 6 `SF-n` và rút gọn toàn bộ `[I-n]` dùng `Spoken Alias ≤ 5 từ` | `1,225` | — | 2026-11-26 | Bỏ toàn bộ mệnh đề dẫn kiểu Wikipedia, chuyển câu hỏi mở giữa bài sang câu chốt căng thẳng trần thuật (`NR-7 ≤ 2` dấu `?`), loại sáo ngữ mở đầu. |
| **Pass C: Compression & `S/M/L` Rhythm** | Nén trần `≤ 25` từ/câu, phá chuỗi `> 3` câu `M`/`L` bằng câu đấm `S (≤ 7 từ)`, soát bằng `check_narration.py` và `strip_voice_tags.py` | `1,254` | `144.0 WPM` (`Chuck Miller` đo thực tế) | 2026-11-26 | Xác minh `0` chuỗi `> 3` `M`/`L`, `0` mục `REVIEW` trên `check_narration.py`, giữ đuôi `SEQ-05` ≤ `50 s`. |
| **Pass D: Retention Review Fixes** | Tách 2 nghịch lý, bỏ câu lặp ở `B04` & `B07`, nối nhân quả `B07→B08→B09`, nối thẳng `B11→B12→B13`, cụ thể hóa kết `B15` & playlist 3 câu hỏi | `1,183` | `144.0 WPM` (`Chuck Miller`) | 2026-11-26 | Giữ nguyên 100% mã `[F/I/H/U]`, hạ ngôn ngữ hành chính, kiểm lại `check_narration.py`. |
| **Pass E: Historiographical Neutrality** | Làm mềm `"held"` ở `B01`, thêm giả thuyết đo lường (`FRUS IV/360`), cân bằng vùng giữ vững (`An Giang` / miền Trung `I-06`), gắn nhãn khảo sát chiến tranh ở `B11` | `1,238` | `144.0 WPM` (`Chuck Miller`) | 2026-11-26 | Xác minh khớp `Evidence/`, giữ `0` lỗi `check_narration.py`. |
| **Pass F: International Audience & Source Audit (`D-160`)** | Bỏ sự kiện giả định đêm (`B01`), thêm ngữ cảnh đầu bài (`1963`, `South Vietnam`, `Viet Cong`, `Diệm & Nhu`, `Pentagon Papers`), dời `77 → 27` xuống `B05`, sửa ngày lập biểu đồ `11/5/1963` (`VA-35`), tách 3 nhóm khảo sát USIA (`B11`), thêm `"fatally flawed"` (`B14`). | `1,239` | `144.0 WPM` (`Chuck Miller`) | 2026-11-27 | Đạt `0 REVIEW` trên `check_narration.py` (`88` câu). |
| **Pass F+: Final Targeted Polish & Primary-Source Calibration** | Hoàn thiện mục tiêu sau đối chiếu nguồn gốc & *actual audio dry-run*: (1) `B01–B02` khóa phạm vi **Long An (`end of September 1963`: `219 completed strategic hamlets` $\rightarrow$ `~45 met the required standards`)**, gọi tên **Strategic Hamlet Program** (`SEQ-01` = `68` từ `≤ 80`); (2) bảo toàn bất đẳng thức **`fewer than two-tenths of one percent`** (`< 0.2%`, `SRC-450` tr. 46) tại `B06` và Opening B (*"as a sign of progress"*); (3) đồng bộ `B08` (`On November first, nineteen sixty-three...`), `B09` (*"leadership changed several times"*), `B10` (*"He warned that their weapons..."*), `B11` (3 nhóm USIA khớp `FRUS d90`, *"The other twenty-five percent gave no answer"*, giữ `2.0 s` khoảng lặng không suy diễn im lặng), `B13` (*"separate villagers from the insurgency"*), `B14` (phán quyết `"case not proved"` về chiến lược giữ làng và giành ủng hộ dân chúng), giữ nguyên `B15`; (4) hiệu chỉnh thời lượng theo *actual audio dry-run* và mốc đo thực tế `144.0 WPM` (`D-163`). | `1,171` | `144.0 WPM` đo thực tế (`Chuck Miller`) | 2026-11-27 | **`1,171` từ** (`91` câu, `NR-1..NR-10` `PASS` / giải trình `1` dòng `NR-11` chuyển hồi `B10→B11`); `SEQ-01` = **`68` từ (`28.3 s` @144)**; *audio dry-run* = **`515.80 s` (`9:03.1`)**; @144 WPM = **`8:35.2`**; @140 WPM = **`8:49.2`** (`D-163`). |

- **Tổng số từ bản hoàn thiện:** `1,171` từ *(trên `91` câu `B01–B15` Opening A; riêng `SEQ-01` = `68` từ `≤ 80` từ; không tính thẻ `Selected Sources` `10 s` + `End Screen` `10 s` hay Opening B đối chứng).*
- **Thời lượng đọc kiểm chuẩn theo *Actual Audio Dry Run* & Tốc độ đo thực tế (`D-163`):**
  - *Audio dry-run* cục bộ (`System.Speech`, `15` beat `B01–B15`): **`515.80 s`** lời đọc (`136.2 WPM`) + `7.3 s` khoảng lặng (`1.5 + 1.8 + 2.0 + 2.0 s`) + `20 s` thẻ kết = **`9:03.1` (`543.10 s`)**.
  - Theo **tốc độ đo thực tế trung bình `144.0 WPM` của giọng *Chuck Miller* (`SC-1..SC-15.mp3`: `1,238` từ / `515.84 s`)**: `1,171 ÷ 144.0 = 8:07.9` (`487.92 s`) + `7.3 s` khoảng lặng + `20 s` thẻ kết = **`8:35.2` (`515.22 s`)** (`8:49.2` ở chuẩn `@140 WPM` của `storyboard_html.py`); `SEQ-01` (`68` từ) = **`28.3 s`** (`+ 1.5 s` Khoảng lặng 1 $\rightarrow$ `29.8 s`), và `SEQ-05` = **`41.3 s` (`≤ 50 s`)**.
- **Tốc độ đọc tham chiếu (WPM):** `144.0 WPM` đo thực tế từ *Chuck Miller* (`SC-1..SC-15`, dải `131–161 WPM` từng nhịp, nằm trong chuẩn `130–155 WPM` của `Profile B`).
- **Vector độ dài câu từ `check_narration.py` (`Sentence lengths:`):** `22 15 24 7 13 14 6 4 17 12 13 17 11 11 6 13 20 23 12 13 17 11 8 8 24 10 18 15 11 8 17 10 7 22 15 8 13 17 7 17 6 20 5 9 7 17 8 7 13 16 15 8 20 14 11 18 10 9 10 14 6 15 18 15 7 13 12 11 4 16 16 5 9 24 18 14 8 20 12 8 19 12 7 4 17 15 22 21 15 8 7` (`91` câu; **`NR-1..NR-10` đều `PASS`**, riêng **`NR-11`** gắn `REVIEW` tại câu `57–60` (`M x4`) do bản sửa mục tiêu `B10` (*"He warned that their weapons..."*, `10` từ `M`) nối qua điểm ngắt chuyển phân đoạn `SEQ-03 → SEQ-04` sang câu mở `B11` `[quietly]` (`14` từ `M`) — hợp lý theo nhịp chuyển hồi có khoảng nghỉ nên giữ nguyên văn bản của bạn; khớp `100%` với `05b`).

### Hai Phương án Mở đầu cho Beat `B01` (`[RULE-05-ALTERNATIVES]`)

| Phương án Mở đầu `B01` | Cách vào đề & Nối Packaging | Đánh đổi Giữ chân | Khuyến nghị |
| :--- | :--- | :--- | :---: |
| **Opening A *(Đề xuất — Nối thẳng Packaging B có giới hạn địa bàn Long An)*** | Mở trực tiếp vào hai mốc đánh giá cuối tháng `9/1963` (`219 completed strategic hamlets`) và hai tháng sau (`~45 met the required standards`) tại **Long An phía Nam Sài Gòn**, gọi tên chính thức **Strategic Hamlet Program** trong `B02` và đặt câu hỏi *ai thực sự kiểm soát các cộng đồng đó sau khi trời tối?* trong đúng `68` từ (`29.8 s` @144 WPM gồm `1.5 s` khoảng lặng). | Xác nhận lời hứa *Ngày vs. Đêm* ngay `< 30 s` với phạm vi địa lý rõ ràng tại Long An (không ngầm khẳng định toàn miền Nam), cấp đủ bối cảnh độc lập cho khán giả mới. | 🟢 **Khuyến nghị** |
| **Opening B *(Dự phòng — Vào từ Biểu đồ Tháng 5/1963 của Lầu Năm Góc)*** | Mở bằng biểu đồ tháng `5/1963` của Bộ Quốc phòng Mỹ (`VA-35`: `~6.000` ấp báo cáo hoàn thành tháng `4`, dự phóng `8.500` tháng `7`) và nhận định tỷ lệ tràn ngập `< 0,2%` được các chỉ huy quân sự Mỹ viện dẫn như dấu hiệu tiến triển, rồi kéo ngược về thực tế Long An `219 → ~45` cuối năm đó. | Tạo đối lập giấy tờ vs. thực địa sớm, nhưng làm lộ đinh thị giác `VA-35` của `SEQ-02/03` ngay từ đầu và chậm xác nhận hình ảnh *Ngày vs. Đêm* trên Thumbnail Packaging B. | ⚪ Dự phòng |

- **Lời Opening B để đối chứng (không tính vào tổng từ lời đọc chính):**
  > In May nineteen sixty-three, a Pentagon chart showed roughly six thousand fortified villages reported complete across South Vietnam and projected eight thousand five hundred by July. [F-02] American military chiefs cited reports that fewer than two-tenths of one percent had been overrun as a sign of progress. [F-02] Yet by late November in Long An province, just south of Saigon, an assessment estimated that only about forty-five of two hundred nineteen reported hamlets met the required standards. [F-03]

---

## 2. Kịch bản Chi tiết từng Cảnh (Scene-by-Scene Script — Opening A)

<!-- REQUIRED: SCENE_SCRIPT_BLOCKS -->
<!-- RULE: Mọi câu khẳng định dữ kiện mang mã [F-n], [I-n], [H-n], [U-n] khớp 02_SOURCE_DOSSIER.md. Cấm bịa tâm lý [RED-03] & cấm Synthetic Event. Dùng <= 5-word Spoken Attribution Aliases cho [I-n]. SEQ-01 <= 80 từ. -->

### `SEQ-01` · Click-Promise Hook & Standalone Context · Day vs. Night (`0:00.0 – 0:29.8` @144 WPM · `68` từ `≤ 80`)

#### Beat `B01` (0:00.0 - 0:15.4) — Daytime Gates, Shrinking Standards
- **Tín hiệu hình ảnh (Visual Cue):** `VA-25k` `[T1-ARCHIVE]` (lồng khung `EP03_va25k_framed.png`, trạm gác cổng Long An ban ngày, nhãn `Long An · Feb 1963`) → `VA-24b` `[T2-ILLUSTRATIVE]` (cổng ấp & chòi canh + tựa `WHERE THEY STOOD · EPISODE III · WHO CONTROLLED THE VILLAGE?`) → đồ họa thanh tỷ lệ `EP03_gfx01` (`219 REPORTED COMPLETED` cuối tháng `9/1963` vs `~45 ESTIMATED MEETING STANDARDS` ngày `30/11/1963`, không gán sự kiện kiểm tra đêm).
- **Tín hiệu âm thanh (Audio Cue):** Tiếng điểm trầm nhẹ ở tựa tập (`SFX-12`), BGM dây trầm điềm tĩnh (`BGM-22`, `-24 dB`).
- **Lời dẫn (Narration):**
  > [thoughtfully]
  > By the end of September nineteen sixty-three, officials in Long An, just south of Saigon, reported two hundred nineteen completed strategic hamlets. [F-01][F-03]
  > Two months later, a new assessment estimated that only about forty-five met the required standards. [F-03]

#### Beat `B02` (0:15.4 - 0:29.8) — The Central Question *(gồm `1.5 s` Khoảng lặng 1)*
- **Tín hiệu hình ảnh (Visual Cue):** `VA-04_MAP_CH12` `[T4-EXPLANATORY]` (bản đồ 3 cấp hạ xuống Long An ngay phía Nam Sài Gòn kèm nhãn `STRATEGIC HAMLET PROGRAM`) → `VA-17h` `[T2-ILLUSTRATIVE]` (dây thép gai qua đồng lúa, thẻ mục tiêu chương trình) → `VA-17e` `[T2-ILLUSTRATIVE]` (chòi canh chạng vạng phủ `night-grade` Night Grade giữ trong `1.5 s` khoảng lặng).
- **Tín hiệu âm thanh (Audio Cue):** Giọng đọc và nhạc ngắt sạch ở cuối câu hỏi, nhường **`1.5 s` Khoảng lặng 1 (`SFX-25` Room Tone `-36 dB`)**.
- **Lời dẫn (Narration):**
  > Backed by the United States, South Vietnam launched the Strategic Hamlet Program to protect rural communities and separate them from communist Viet Cong guerrillas. [F-01][I-09]
  > But who controlled those communities after dark? [F-03][F-04][I-08]
- **Ghi chú dựng (`video-retime`):** Ngắt giọng và nhạc, giữ `1.5 s` Room Tone `-36 dB` (`SFX-25`) ngay sau câu hỏi này trên `VA-17e`.

---

### `SEQ-02` · Investigation & First Turn · Who Held the Night? (`0:29.8 – 2:43.3` @144 WPM)

#### Beat `B03` (0:29.8 - 1:02.8) — The Failure of Reinforcements
- **Tín hiệu hình ảnh (Visual Cue):** `VA-04_MAP_CH12` `[T4-EXPLANATORY]` (`Vùng 1: Long An`, báo cáo tháng `12/1963` của USOM · MAAG · Major Dao) → `VA-24a` `[T2-ILLUSTRATIVE]` (hào đất và chông tre) → `EP03_gfx03` (nêu đủ 2 rào cản trong `FRUS IV/352` tr. 688: quân chủ lực mỏng + lệnh cấm điều quân sau khi trời tối) → `VA-29` `[T2-ILLUSTRATIVE]` (phục kích đêm phủ `night-grade`).
- **Tín hiệu âm thanh (Audio Cue):** Tiếng điện tín ngắn (`SFX-27`) khi mở bức điện mật `7/12/1963`; BGM điều tra nhịp đều (`BGM-22`, `-22 dB`).
- **Lời dẫn (Narration):**
  > In December, American aid official Earl Young reported on conditions in Long An. [F-03]
  > The plan relied on village guards holding out until government troops could reach them. [F-04]
  > But that promise was often broken. [F-04][SF-02]
  > Young identified two problems. [F-04]
  > There were too few troops to defend military bases and district towns while also protecting the hamlets. [F-04]
  > And official orders prevented troops from going to their aid at night. [F-04]
  > For many settlements, help came the next morning, if it came at all. [F-04][SF-02]

#### Beat `B04` (1:02.8 - 1:35.3) — The People Behind the Fences
- **Tín hiệu hình ảnh (Visual Cue):** `VA-24i` `[T2-ILLUSTRATIVE]` (`00:00–00:09`, dân vệ tập hợp trong ấp) → `VA-17e` `[T2-ILLUSTRATIVE]` (tháp canh cô độc lúc sẩm tối phủ `night-grade`) → `VA-18f` `[T2-ILLUSTRATIVE]` (hàng rào và vọng gác đồng trống) → `EP03_va25k_left.png` (`50 of 219` ấp từng có dân vệ vũ trang hồi tháng `9` còn giữ được vũ khí đầu tháng `12`).
- **Tín hiệu âm thanh (Audio Cue):** Giữ nền dây trầm lắng (`BGM-22`, `-22 dB` đến `-24 dB`) dưới giọng kể điềm tĩnh.
- **Lời dẫn (Narration):**
  > Young described village defenses manned by as few as ten or twelve poorly trained farmers with shotguns. [I-01][U-01]
  > As the failure of relief became known, he reported, resistance weakened. [I-01]
  > Even small groups of guerrillas could enter some hamlets without opposition. [I-01][SF-02]
  > The consequences extended beyond the guards. [I-01]
  > Young reported killings of village chiefs and the destruction of relocated families' homes. [I-01]
  > By early December, only fifty of the two hundred nineteen hamlets that had armed defenders in September still had them. [F-03]

#### Beat `B05` (1:35.3 - 2:10.3) — When Fewer Attacks Did Not Mean Greater Security
- **Tín hiệu hình ảnh (Visual Cue):** `EP03_gfx04` `[T4-EXPLANATORY]` (sơ đồ 3 hình thức phá ấp của Mặt trận Dân tộc Giải phóng — *không trình bày thành trình tự bắt buộc*: *Phá lỏng · Phá banh · Phá dứt điểm*) → `VA-18c` `[T2-ILLUSTRATIVE]` (cổng tre phủ `night-grade`) → `VA-18a` `[T2-ILLUSTRATIVE]` (chông rào) → `EP03_gfx02` `[T4-EXPLANATORY]` (đối chiếu **`77` ấp bị đánh tháng `6/1963` vs. `27` ấp bị đánh tháng `11/1963`**, khoanh đỏ `27` theo nhận định của Earl Young).
- **Tín hiệu âm thanh (Audio Cue):** Giữ nhịp điều tra rành mạch (`BGM-22`, `-22 dB`).
- **Lời dẫn (Narration):**
  > Vietnamese historical studies describe how communist forces combined attacks outside the hamlets with political organizing among residents and efforts to persuade local guards. [I-08]
  > Some settlements appeared government-controlled by day while guerrillas gained influence at night. [I-08]
  > In others, residents and communist organizers dismantled fences or took over the defenses. [I-08]
  > In Long An, the number of hamlets attacked fell from seventy-seven in June to twenty-seven in November. [F-03]
  > Young argued that many settlements had already lost their defensive value. [I-01]
  > Fewer attacks did not necessarily mean greater security. [I-01][SF-01]

#### Beat `B06` (2:10.3 - 2:43.3) — What Washington Saw *(Re-Hook #1 · gồm `1.8 s` Khoảng lặng 2)*
- **Tín hiệu hình ảnh (Visual Cue):** `VA-35` `[T1-ARCHIVE]` (biểu đồ `TABLE 2` ngày `11/5/1963` của JCS trong *Pentagon Papers* PDF tr. 47: zoom đường liền báo cáo `~6,000` ấp tháng `4/1963`, trượt lên nét đứt dự phóng `8,500` ấp vào `1/7/1963`, kèm thẻ trích **`< 0.2% overrun`** — *"fewer than two-tenths of one percent"* — JCS ngày `11/5/1963`) → `VA-17e` (chòi canh tối kèm câu hỏi mở `question-card`) → giữ cận trang `VA-35` trong `1.8 s` khoảng lặng.
- **Tín hiệu âm thanh (Audio Cue):** Tiếng lật giấy nhẹ (`SFX-28`) khi mở `VA-35`; `BGM-22` rút hết nhường **`1.8 s` Khoảng lặng 2 (`SFX-25` `-36 dB`)**.
- **Lời dẫn (Narration):**
  > Earlier that year, Washington had received encouraging reports. [F-02]
  > This chart, later reproduced in the Pentagon Papers, a classified American study of the war, showed around six thousand hamlets reported complete by April. [F-02][SF-05]
  > Its dashed line projected eight thousand five hundred by July. [F-02][SF-05]
  > American military chiefs cited reports that fewer than two-tenths of one percent of the hamlets had been overrun. [F-02]
  > But counting completed defenses could not tell them who controlled the people living behind them. [F-02][H-01]
- **Ghi chú dựng (`video-retime`):** Giữ `1.8 s` Room Tone `-36 dB` (`SFX-25`) trên trang biểu đồ `VA-35` trước khi sang `SEQ-03`.

---

### `SEQ-03` · Escalation, System & Cost · A System Coming Apart (`2:43.3 – 5:19.5` @144 WPM)

#### Beat `B07` (2:43.3 - 3:24.1) — More Than One Explanation
- **Tín hiệu hình ảnh (Visual Cue):** `EP03_s25_ground-vs-tally.png` (đối chiếu trạm Long An `VA-25k` với bảng công vụ `VA-25f` trên nền `#0F1216`) → `EP03_va25g_framed.png` (vạch sáng dòng `Long An` cạnh thẻ cơ chế phân bổ ngân sách `FRUS IV/360`) → `VA-17c` `[T2-ILLUSTRATIVE]` (dân làng đào đắp công sự bên lời Tướng Trần Văn Đôn) → `EP03_gfx05` (3 cách giải thích có thể cùng đúng cùng lúc `H-01`) → `VA-18f` `[T2-ILLUSTRATIVE]`.
- **Tín hiệu âm thanh (Audio Cue):** Đổi màu nhạc sang **`BGM-19` take 2** (`-24 dB`), chấm nhẹ tiếng lật giấy (`SFX-28`).
- **Lời dẫn (Narration):**
  > The collapse in Long An had more than one possible explanation. [H-01]
  > Young described settlements that had lost government protection. [F-03][I-01][H-01]
  > White House adviser Michael Forrestal raised another possibility: some hamlets might never have met the required standards. [I-03][H-01]
  > Provinces received funds according to the number reported as complete. [I-03]
  > That created an incentive to exaggerate progress. [I-03]
  > South Vietnamese General Trần Văn Đôn also reported that officials had used forced labor to build impractical hamlets and obtain government funds. [I-02]
  > Forrestal added that the new administration might simply be examining the old program more closely. [I-03][H-01]
  > These explanations could all be true at once. [H-01]

#### Beat `B08` (3:24.1 - 4:03.3) — The Government's Own Findings
- **Tín hiệu hình ảnh (Visual Cue):** `VA-37` `[T2-ILLUSTRATIVE]` (ảnh đường phố Sài Gòn `1964` kèm thẻ tách riêng `1 NOVEMBER 1963 · COUP IN SAIGON`) → `VA-04_MAP_CH12` (`Vùng 3: ĐBSCL`, hiển thị `Kiên Giang: 37/197 valid` & `Vĩnh Long stalled`) → `VA-24c` `[T2-ILLUSTRATIVE]` (`00:18–00:29.5`, Lương Phú A) → `EP03_va25c_framed.png` (gạch chân `"not designed to imprison people"` đối chiếu kết luận `16/11/1963`).
- **Tín hiệu âm thanh (Audio Cue):** Tiếng gõ phím nhẹ (`SFX-30`) ở mốc đảo chính; giữ nền `BGM-19` (`-24 dB`).
- **Lời dẫn (Narration):**
  > On November first, nineteen sixty-three, South Vietnamese generals overthrew President Ngô Đình Diệm. [F-05][I-09]
  > His brother Ngô Đình Nhu, who had personally directed the hamlet program, was also removed from power. [I-09]
  > The new authorities began reviewing provincial records. [I-04]
  > In the Mekong Delta, officials in Kiên Giang reported that many supposedly completed hamlets lacked adequate defenses. [I-04]
  > They acknowledged having withheld unfavorable information. [I-04][SF-03]
  > A military review in mid-November also identified forced relocation and heavy demands on villagers as reasons for the program's unpopularity. [I-05]
  > Building defenses was one thing. [I-05]
  > Gaining the support of the families inside was another. [I-05]

#### Beat `B09` (4:03.3 - 4:37.9) — Leadership Without Direction
- **Tín hiệu hình ảnh (Visual Cue):** `VA-16b` `[T1-ARCHIVE]` (*Pentagon Papers* tr. `iv`, khoanh sáng câu `"when they died it died, too"`) → `EP03_gfx06` (`35 / 41` tỉnh trưởng bị thay toàn quốc · `6` tỉnh trưởng Long An trong vài tuần) → `VA-04_MAP_CH12` (sơ đồ đứt gãy chuỗi chỉ huy từ Sài Gòn xuống tỉnh/huyện/ấp theo báo cáo Forrestal) → `VA-31` `[T2-ILLUSTRATIVE]` (nhân viên điện đài ấp Bàu Trai).
- **Tín hiệu âm thanh (Audio Cue):** Giữ nhịp điều tra trầm (`BGM-19`, `-22 dB` đến `-24 dB`).
- **Lời dẫn (Narration):**
  > The change of government created further problems. [F-05][I-03]
  > Later, Pentagon Papers analysts traced the program's fate partly to its close association with Diệm and Nhu. [I-09]
  > Many province chiefs were replaced after the coup. [F-05]
  > In some provinces, leadership changed several times. [F-05]
  > Forrestal reported that this uncertainty reached district officials and the villages they administered. [I-03]
  > The new government had criticized the old program but had yet to provide a clear replacement. [I-03]
  > Local officials were left with little direction at a time when rural security was deteriorating. [I-03]

#### Beat `B10` (4:37.9 - 5:19.5) — Different Places, Different Outcomes *(Re-Hook #2)*
- **Tín hiệu hình ảnh (Visual Cue):** `VA-04_MAP_CH12` (bản đồ phân hóa vùng miền tháng `3/1964`: An Giang / duyên hải miền Trung giữ được vs. vành đai quanh Sài Gòn suy sụp) → `VA-24i` `[T2-ILLUSTRATIVE]` (`00:21.0–00:32.5`, dân vệ Bình Dương bị giải giáp) → `VA-17g` `[T2-ILLUSTRATIVE]` (lô cốt đất & kẽm gai bên cảnh báo Hilsman) → `VA-30` `[T2-ILLUSTRATIVE]` (người dân và trẻ nhỏ trong ấp + thẻ câu hỏi mở `question-card`).
- **Tín hiệu âm thanh (Audio Cue):** `BGM-19` hạ dần ở 2 giây cuối nhường sang không khí lắng đọng của `SEQ-04`.
- **Lời dẫn (Narration):**
  > Yet the situation was not the same everywhere. [I-06]
  > American assessments in March nineteen sixty-four still described An Giang as an exception to widespread insecurity in the Mekong Delta. [I-06]
  > In parts of the central coast, hamlets remained under government control despite widespread damage. [I-06]
  > In Bình Dương, however, authorities disarmed village guards suspected of disloyalty. [I-06]
  > American official Roger Hilsman compared vulnerable hamlets to French forces surrounded at Dien Bien Phu in nineteen fifty-four. [I-07][SF-04]
  > He warned that their weapons could fall into communist hands. [I-07][SF-04]
  > But military reports told only part of the story. [I-07]
  > The people living inside the hamlets had their own views. [I-07][U-01]

---

### `SEQ-04` · Climax & Delayed Epiphany · The Villagers' Perspective & 1964 (`5:19.5 – 7:54.0` @144 WPM)

#### Beat `B11` (5:19.5 - 5:52.8) — What the Families Said *(gồm `2.0 s` Khoảng lặng 3)*
- **Tín hiệu hình ảnh (Visual Cue):** `VA-24j` `[T2-ILLUSTRATIVE]` (`00:21.5–00:32.0`, cư dân và trẻ em bên dãy nhà sau hàng rào) → `EP03_gfx07` `[T4-EXPLANATORY]` (biểu đồ **3 nhóm làng** trong khảo sát USIA `1,250` hộ Long An từ `FRUS 1964 d90`, gắn nhãn **`75% OPPOSED BOTH SIDES (HILSMAN SUMMARY) · 25% SILENT / NO ANSWER`** ở nhóm làng mất an ninh) → `VA-24j` (`00:01.8–00:10.3`, giữ tĩnh `2.0 s` khoảng lặng 3, không suy diễn lý do im lặng).
- **Tín hiệu âm thanh (Audio Cue):** Chuyển sang **`BGM-21b`** (cello & piano thưa `-24 dB`), ngắt hoàn toàn trước **`2.0 s` Khoảng lặng 3 (`SFX-25` `-36 dB`)**.
- **Lời dẫn (Narration):**
  > [quietly]
  > A wartime American survey interviewed one thousand two hundred fifty families in Long An. [I-07]
  > Hilsman's March report summarized their answers. [I-07]
  > In the safest villages, which had also received schools or wells, respondents supported the government. [I-07]
  > In relatively secure villages, half expressed mild support for the government, while the other half rejected both sides. [I-07]
  > Among respondents in insecure villages, seventy-five percent opposed both the government and the Viet Cong. [I-07][SF-04]
  > The other twenty-five percent gave no answer. [I-07][SF-04][U-01]
- **Ghi chú dựng (`video-retime`):** Tắt giọng và nhạc, giữ `2.0 s` Room Tone `-36 dB` (`SFX-25`) trên `VA-24j` sau câu kết `no answer` (tuyệt đối không gán thêm suy diễn im lặng là sợ hãi, trung lập hay khuynh hướng chính trị).

#### Beat `B12` (5:52.8 - 6:24.9) — A New Program
- **Tín hiệu hình ảnh (Visual Cue):** `EP03_gfx08` (Sắc lệnh `103-SL/CT` ngày `9/3/1964` lập *Ấp Tân Sinh* vs. số liệu Sóc Trăng–Bạc Liêu pháo kích `10x` / không kích `3x` so với `1963`) → `VA-36` `[T2-ILLUSTRATIVE]` (phi đội `UH-1B` Vĩnh Long `4/10/1964`, `contain`) → `EP03_va38_framed.png` (`VA-38` `LOW-RES` lồng khung + câu hỏi phép thử `question-card`).
- **Tín hiệu âm thanh (Audio Cue):** `BGM-22` dâng lực trở lại (`-22 dB`); tiếng máy bay xa thoảng nhẹ có kiểm soát (`SFX-14` `-28 dB`, công khai âm thanh thiết kế).
- **Lời dẫn (Narration):**
  > By March nineteen sixty-four, the South Vietnamese government had begun reorganizing the program. [F-06]
  > A new decree replaced the old committees and introduced New Life Hamlets. [F-06]
  > The revised guidelines promised to limit relocation and provide compensation promptly. [I-13]
  > But the conflict continued. [I-10][I-13]
  > Vietnamese historical research describes intensified artillery fire and airstrikes in contested parts of the Mekong Delta. [I-13]
  > North of Saigon, a settlement built as a showcase for the original program faced another challenge. [I-11]
  > Its name was Bến Tượng. [I-11]

#### Beat `B13` (6:24.9 - 7:08.6) — Returning Home
- **Tín hiệu hình ảnh (Visual Cue):** `VA-04_MAP_CH12` (`Vùng 2: Bến Cát · Bến Tượng`, tỉnh Bình Dương phía Bắc Sài Gòn) → `VA-17b` `[T2-ILLUSTRATIVE]` + trục `timeline` `92-DAY CAMPAIGN · MAY – SEPT 1964` → `VA-17f` `[T2-ILLUSTRATIVE]` (đánh chiếm vũ khí bên trong & phiên tòa tháng `8/1964`) → `VA-36` `[T2-ILLUSTRATIVE]` (một thiếu tướng VNCH & tỉnh trưởng bay trực thăng xuống đầu tháng `9/1964`) → `VA-28` `[T2-ILLUSTRATIVE]` (dỡ mái tôn, gỗ về xóm cũ — tạm bỏ số `85/201` trên thẻ cho tới khi đối chứng thêm nguồn `[6]` của `SRC-465`).
- **Tín hiệu âm thanh (Audio Cue):** Căng thẳng đẩy lên đỉnh ở chiến dịch `92` ngày, hạ nhẹ ở cảnh các hộ dân dỡ nhà quay về (`BGM-22`, `-22 dB` → `-24 dB`).
- **Lời dẫn (Narration):**
  > Bến Tượng had housed relocated families since nineteen sixty-two. [I-11]
  > According to a Vietnamese historical study, communist organizers, guerrillas and local residents took part in a ninety-two-day campaign against the hamlet in nineteen sixty-four. [I-11][SF-06]
  > The study describes weapons being seized from guards and a public trial of the hamlet chief in August. [I-11]
  > A South Vietnamese general and the province chief arrived by helicopter in early September. [I-11][SF-06]
  > Their visit did not restore lasting government control. [I-11]
  > By late September, the study recounts, families were taking down their roofs and carrying timber back to their former homes. [I-11][SF-06]
  > The settlement built to separate villagers from the insurgency was coming apart. [I-11]

#### Beat `B14` (7:08.6 - 7:54.0) — The Historical Verdict *(gồm `2.0 s` Khoảng lặng 4 · mốc `83.2%–92.0%`)*
- **Tín hiệu hình ảnh (Visual Cue):** `VA-04_MAP_CH12` (bản đồ kiểm soát lãnh thổ `1964` theo `FRUS I/84`: ghi rõ `~40% South Vietnamese territory` và `90% land area of Long An & Bình Dương` — đúng đơn vị diện tích) → `EP03_gfx09` (đối xứng sử học Việt Nam vs. 3 lớp kết luận *Pentagon Papers*) → `VA-16c` `[T1-ARCHIVE]` (trang `v` giải mật *Pentagon Papers*: đoạn `"fatally flawed in its conception"` rồi `spotlight` Spotlight + `document-highlight` gạch chân đồng đúng 3 chữ `"case not proved"`, giữ tĩnh `2.0 s` khoảng lặng 4).
- **Tín hiệu âm thanh (Audio Cue):** `BGM-22` lắng dần rồi rút sạch trước **`2.0 s` Khoảng lặng 4 (`SFX-25` `-36 dB`)**; cue nhạc kết `BGM-11` bắt đầu ngay sau khoảng lặng.
- **Lời dẫn (Narration):**
  > [thoughtfully]
  > Bến Tượng was part of a wider change. [I-11][I-12]
  > By March nineteen sixty-four, American assessments placed much of the countryside around Saigon under communist control or strong influence. [I-06]
  > Vietnamese official histories emphasized the resistance of rural communities to forced relocation. [H-02][I-12]
  > Pentagon analysts reached a more qualified conclusion. [I-14][H-02]
  > The program had failed. [I-14]
  > The evidence suggested that its very design had alienated many of the people whose support it sought. [I-14]
  > Yet the analysts could not establish whether a better-designed and better-implemented program would have succeeded. [I-14][H-02]
  > On the broader strategy of defeating a guerrilla movement by securing villages and winning public support, their verdict was: case not proved. [I-14]
- **Ghi chú dựng (`video-retime`):** Giữ `2.0 s` Room Tone `-36 dB` (`SFX-25`) trên trang hồ sơ `VA-16c` nổi chữ `"case not proved"` trước khi cue nhạc kết `BGM-11` cất lên.

---

### `SEQ-05` · Fast Landing & Bridge (`7:54.0 – 8:35.2` @144 WPM, tổng `41.3 s ≤ 50 s`)

#### Beat `B15` (7:54.0 - 8:15.2) — Who Controlled the Village?
- **Tín hiệu hình ảnh (Visual Cue):** `VA-24b` `[T2-ILLUSTRATIVE]` (`00:05–00:18`, cổng ấp và chòi canh lúc chiều muộn) → `EP03_gfx10` `[T4-EXPLANATORY]` (thẻ hành trình 3 câu hỏi bộ ba *The Strategic Hamlet Program*, nhấn sự khác biệt giữa *holding a village* và *winning support*).
- **Tín hiệu âm thanh (Audio Cue):** Cue nhạc kết tách riêng **`BGM-11`** (`-24 dB` → `-22 dB`) đỡ nhẹ dưới giọng đọc điềm tĩnh.
- **Lời dẫn (Narration):**
  > In contested parts of Long An, the government's authority could remain visible by day while communist guerrillas gained control at night. [F-03][F-04][I-08]
  > But holding a village and winning the support of its people were two different things. [I-07][I-14][H-02]
  > Episode One explains why the program was created. [I-09]
  > Episode Two explores life inside the wire. [I-11]

#### Beat `B16` (8:15.2 - 8:35.2) — Selected Sources Card (`CH-9`) & End Screen *(không lời đọc)*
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
- **Hồ sơ chi tiết cho khán giả tự kiểm chứng:** Đã đồng bộ [Episode-Research-Notes.md](publish/Episode-Research-Notes.md) lưu đầy đủ số liệu phụ (`35/41` tỉnh trưởng, `37/197` Kiên Giang, `413 → 275` Quảng Ngãi, `405 → 14` Cà Mau, `104` lượt Đông Lợi, `~40% / 90%` lãnh thổ `3/1964`, và ghi chú ngày lập `11/5/1963` của biểu đồ JCS `TABLE 2` với tỷ lệ tràn ngập `< 0.2%`).
- **CTA màn hình kết:** Đã chuyển đúng hướng văn bản + nút Playlist từ `03_DIRECTOR_BLUEPRINT.md` Module 2 (không đọc lời mời Subscribe).

---

## 2b. Kiểm toán Giả định Khán giả & Bằng chứng Gốc (`AA-01`..`AA-12`, `AA-22`..`AA-23` & `§2b.4`, [D-160](../../../../../../Decisions/D-160_channel-wide-audience-assumption-audit-aa01-to-aa12.md))

| Mã kiểm | Vị trí (`Beat / Câu`) | Phát hiện giả định hoặc trượt bằng chứng (bản nháp cũ) | Mức độ | Trạng thái xử lý cuối trong `Pass F+` & Bàn giao Tầng 6 |
| :---: | :---: | :--- | :---: | :--- |
| `AA-01` / `AA-03` | `B01–B02` | Bản nháp cũ thiếu mốc `1963` ngay từ đầu, chưa giới thiệu rõ miền Nam Việt Nam được Mỹ hậu thuẫn hay phe du kích cộng sản *Viet Cong*, từng nêu thiếu tên **Strategic Hamlet Program** và suy diễn `"guarded Saigon's food supply"`. | `High` | **Đã sửa (`🟢 Pass F+`):** Mở đầu nêu ngay `By the end of September nineteen sixty-three`, `Long An, just south of Saigon`, giới thiệu **Strategic Hamlet Program** do Mỹ hậu thuẫn nhằm bảo vệ cộng đồng nông thôn và tách khỏi `communist Viet Cong guerrillas` trong đúng `68` từ (`≤ 80` từ). |
| `§2b.4` (*Synthetic Event*) | `B01` & `S03` | Viết *"rechecked the same defense ring after dark"* — ghép ước tính `30/11/1963` với lệnh cấm đi đêm thành cuộc kiểm tra ban đêm không có trong `FRUS IV/352`. | `High` | **Đã sửa (`🟢 Pass F+`):** Sửa thành *"Two months later, a new assessment estimated that only about forty-five met the required standards"* và bỏ *"After Sundown"* khỏi đồ họa `EP03_gfx01`. |
| `AA-08` & `§2b.4` (*Unit/Window*) | `B02` & `B05` | Đặt chung `219 → 45` (`9–11/1963`) với `77 → 27` (`6–11/1963`) trong Hook, làm nghẽn `SEQ-01` và viết lệch đơn vị tấn công thành `"barbed wire / barely 27 intact"`. | `High` | **Đã sửa (`🟢 Pass F+`):** Tách `77 → 27` xuống `B05`, ghi chuẩn đơn vị `the number of hamlets attacked fell from seventy-seven in June to twenty-seven in November`, gắn lập luận cho Earl Young (*"lost their defensive value"*) và đồng bộ `EP03_gfx02`. |
| `AA-02` & `§2b.4` (*Causal*) | `B03–B04` | Dùng từ tắt `USOM`, chỉ nêu 1 nguyên nhân cứu viện (`"a single standing rule"`), và dùng các cụm tuyệt đối (*"nobody would reach them"*, *"every choice"*). | `High` | **Đã sửa (`🟢 Pass F+`):** Đổi sang `"American aid official Earl Young"`, nêu đủ hai vấn đề (`too few troops` + `official orders prevented troops`), làm mềm tuyệt đối (*"often broken"*, *"if it came at all"*, *"Young described..."*) và đồng bộ `EP03_gfx03`. |
| `AA-11` | `B05`, `B07`, `B08` | Bản nháp cũ trình bày phương thức phá ấp thành một chuỗi trình tự cứng, chỉ nêu một hướng giải thích cho `219 → 45`, và dùng động từ phán xét (`confessed`, `hollow`, `rot`). | `Medium` | **Đã sửa (`🟢 Pass F+`):** `B05` trình bày các hình thức linh hoạt không gán trình tự cố định (`EP03_gfx04`: `THREE PATTERNS (NOT A FIXED SEQUENCE)`), `B07` đặt các khả năng song song (`These explanations could all be true at once`, `EP03_gfx05`), `B08` dùng động từ trung tính (`reported`, `acknowledged`, `identified`). |
| `AA-07` & `§2b.4` (*Chart Date*) | `B06` & `S22` | Chưa giải thích *Pentagon Papers*, suy diễn phần lưới trống cuối `1963–1964` trên `VA-35`, và bỏ sót bất đẳng thức nguồn gốc (`fewer than two-tenths of one percent`) hoặc viết Opening B thành *"proof rural pacification was succeeding"*. | `High` | **Đã sửa (`🟢 Pass F+`):** Giữ rõ ngày lập biểu đồ `5/1963`, bảo toàn nguyên văn bất đẳng thức **`fewer than two-tenths of one percent`** (`< 0.2%`, `SRC-450` PDF tr. 46) cả trong `B06`, Opening B (*"as a sign of progress"*) lẫn thẻ `S22` / `Episode-Research-Notes.md`. |
| `AA-04` / `AA-06` | `B08–B10` | Chưa giới thiệu rõ vai trò điều hành của Ngô Đình Nhu; đổi lẫn `"governors"` với `"province chiefs"`; câu cảnh báo Hilsman tách rời chủ thể (*"Weapons could fall..."*). | `High` | **Đã sửa (`🟢 Pass F+`):** Mở đầu `B08` bằng `On November first, nineteen sixty-three...`, giới thiệu rõ Diệm & Nhu (`personally directed the hamlet program`), `B09` dùng thống nhất `province chiefs` (`leadership changed several times`) và quy nguồn Forrestal, `B10` giữ rõ `"He warned that their weapons could fall into communist hands"`. |
| `§2b.4` (*Subgroup & Silence*) | `B11`, `B12`, `B13` | `B11` trước đây dễ gán nhãn `75%` là toàn bộ `1,250` hộ hoặc biến `"a plague on both their houses"` thành lời trích nguyên văn; `B12` dùng `"rebranded"`; `B13` dùng số `85` đang vênh nguồn thứ cấp (`>85 hộ` vs `85%`) và `"contain them"`. | `High` | **Đã sửa (`🟢 Pass F+`):** `B11` tách đủ 3 nhóm USIA khớp `FRUS 1964 d90` (`supported the government` / `half expressed mild support... while the other half rejected both sides` / `among respondents in insecure villages, seventy-five percent opposed both` / `the other twenty-five percent gave no answer`), giữ `2.0 s` khoảng lặng không suy diễn im lặng; `B12` dùng `reorganized`; `B13` bỏ số `85`, đổi câu kết sang `separate villagers from the insurgency`. |
| `AA-11` / `AA-12` | `B14`, `B15`, ESL Ear | Cần làm rõ ranh giới câu kết `"case not proved"` của *Pentagon Papers* về chiến lược giữ làng và giành sự ủng hộ của dân chúng, đồng thời giữ thông điệp cuối phân biệt `holding a village` vs `winning the support of its people`. | `High` | **Đã sửa (`🟢 Pass F+`):** Hai câu cuối `B14` khớp nguyên bản nghiên cứu (`better-designed and better-implemented program` / `defeating a guerrilla movement by securing villages and winning public support, their verdict was: case not proved`); giữ nguyên `B15` và thay toàn bộ sáo ngữ/từ lóng bằng văn nói rành mạch dễ nghe cho khán giả quốc tế. |
| `AA-22` / `AA-23` (*Pass F+ Parity & Audio Dry-Run*) | Toàn bài (`B01–B15`) | Đối soát chính xác số từ, tốc độ đo thực tế của giọng *Chuck Miller* (`144.0 WPM` qua `SC-1..15`), kết quả *actual audio dry-run*, và phạm vi địa lý Long An trên Title/Thumbnail Packaging B (`Publish-Pack.md`). | `High` | **Đã sửa (`🟢 Pass F+`):** Cập nhật trọn `05` ↔ `05b` (`1,171` từ, `91` câu), hiệu chỉnh thời lượng theo *actual audio dry-run* (`515.80 s` / `9:03.1`) + mốc `144.0 WPM` (`8:35.2`), và khóa nhãn địa bàn **Long An (`1963`)** trên Thumbnail Packaging B (`Publish-Pack.md` §5). |

---

## 3. Rà soát Tiêu chuẩn Cổng QG-5 (Evaluation Matrix)

<!-- REQUIRED: SCRIPT_EVALUATION_CHECKLIST -->
- [x] `[QG5-CRIT-1]` (`[RULE-05-PASS-LOG]`): Nhật ký §1 ghi đủ các lượt viết từ `Pass A` → `Pass F+` kèm ngày, số từ thực tế và ghi chú chỉnh sửa cụ thể.
- [x] `[QG5-CRIT-2]` (`Format Runtime Fit`): Tổng **`1,171` từ** đối chiếu với *actual audio dry-run* (`515.80 s` / `9:03.1`) và tốc độ đo thực tế `144.0 WPM` (*Chuck Miller* `SC-1..15` $\rightarrow$ **`8:35.2`**, không ép trần phút theo `D-163`), `SEQ-01` đúng **`68` từ (`≤ 80` từ)**, và đuôi `SEQ-05` nằm gọn dưới `≤ 50 s`.
- [x] `[QG5-CRIT-3]` (`[RULE-05-TAGGING]`, `[RULE-05-LEVEL-FREEZING]`): `100%` câu khẳng định dữ kiện gắn mã `[F-n]`, `[I-n]`, `[H-n]`, `[U-n]` khớp `02_SOURCE_DOSSIER.md` với bảo toàn tuyệt đối *Source Entailment* (bảo toàn `< 0.2%` `fewer than two-tenths of one percent`, không diễn giải nguyên nhân im lặng của `25%` ở `B11`, đúng quy gán Hilsman/Forrestal/Young, bỏ số `85` đang vênh nguồn ở `B13`); toàn bộ `[I-n]` quy nguồn gọn tự nhiên.
- [x] `[QG5-CRIT-4]` (`[RULE-05-NO-FABRICATION]`): `0` bịa đặt nội tâm/thoại giả `[RED-03]`; mọi trạng thái con người neo trực tiếp vào `SF-01..SF-06` với quy gán rõ ràng.
- [x] `[QG5-CRIT-5]` (`[RULE-05-PRONUNCIATION]`): Đã lập bảng phiên âm `/IPA/` + cách đọc cho `100%` danh từ riêng, địa danh và thuật ngữ trong [05b_VOICE_PRODUCTION.md](05b_VOICE_PRODUCTION.md).
- [x] `[QG5-CRIT-6]` (`[RULE-05-ALTERNATIVES]`): Đã cung cấp 2 phương án mở đầu `B01` thực sự khác biệt (`Opening A` khuyến nghị có giới hạn Long An vs. `Opening B` dẫn đúng `< 0.2%` như dấu hiệu tiến triển), `0` Hook Overclaim.
- [x] `[QG5-CRIT-7]` (`[RULE-05-AI-DELIVERY]`): Cả `05_SCRIPT.md` và `05b_VOICE_PRODUCTION.md` sạch thẻ cấm, `05b` gỡ 100% mã `[F/I/H/U]` và tách riêng 4 mốc `video-retime` (`1.5 s`, `1.8 s`, `2.0 s`, `2.0 s`).
- [x] `[QG5-CRIT-8]` (`Step 0 Public Evidence & CTA Handoff`): Đã map đủ `Selected Sources` (`CH-9`), [Episode-Research-Notes.md](publish/Episode-Research-Notes.md) và bàn giao End Screen Playlist theo đúng Module 2 Blueprint.
- [x] `[QG5-CRIT-9]` (`[RULE-05-ORAL-SYNTAX]` & Format Retention Check): Đã sàng lọc `check_narration.py` (`NR-1..NR-10` `PASS`, `0` câu `> 25` từ, `0` sáo ngữ AI/công thức chuyển đoạn, `1` dấu `?`, đã giải trình `1` dòng `NR-11 REVIEW` tại điểm chuyển hồi `B10→B11`).
- [x] `[QG5-CRIT-10]` (`[RULE-05-AUDIENCE-ASSUMPTION-AUDIT]`): Đã thực hiện kiểm toán người nghe lần đầu theo `AA-01`..`AA-23` & `§2b.4` trong Mục `2b` theo bản `Pass F+` hoàn thiện và bàn giao yêu cầu thẻ đồ họa sang Tầng 6.

### Tự kiểm (Self-Check WORKFLOW_05)
1. *Đã khóa `Profile B (Long 16:9)` và chạy `check_narration.py` chưa?* — **Có** (`NR-1..NR-10` `PASS`, giải trình `1` dòng `NR-11` chuyển hồi `B10→B11`).
2. *Dành cho Long: `SEQ-01` (`≤ 80` từ) có xác nhận ngay Title/Thumbnail Packaging B kèm phạm vi địa bàn Long An và đủ bối cảnh người xem mới, mọi chuyển đoạn có mở câu hỏi mới, và `SEQ-05` thoát trong `≤ 50 s` không?* — **Có** (`SEQ-01` = `68` từ, `SEQ-05` = `41.3 s ≤ 50 s`).
3. *Mọi `[I-n]` có dùng quy nguồn gọn tự nhiên và bảo toàn 100% ranh giới chứng cứ gốc không?* — **Có.**
4. *Tất cả khoảng lặng đo giây (`1.5 s`, `1.8 s`, `2.0 s`, `2.0 s`) đã tách sang dòng ghi chú `video-retime` ngoài text TTS chưa?* — **Có.**
