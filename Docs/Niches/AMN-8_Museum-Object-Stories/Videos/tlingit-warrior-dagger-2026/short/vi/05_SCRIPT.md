# 05 — Kịch bản Hoàn chỉnh (Full Script · Tiếng Việt · Bản ngắn 9:16 · Bản 0.3 — V3)

<!-- SCHEMA: FULL_SCRIPT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, LANG_ROLE, NICHE_NAME, DATE, STATUS -->
- **Video:** Dao găm Tlingit (Gwálaa): Hơn cả một lưỡi dao (`tlingit-warrior-dagger-2026`)
- **Định dạng:** Bản ngắn 9:16 (~`120–130 giây`, chuyển thể từ `short/en` theo `VD-13`) <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Giọng kể & Nhịp độ Khóa theo Định dạng (`ACTIVE_SCRIPT_PROFILE`):** `Profile A: Short 9:16 (Trần câu ≤ 22–25 âm tiết VI · cấm thông tin hành chính ở 0–15s / ~45 âm tiết đầu · Synthesis Rule 80% Conversational Tension / 20% Poetic Insight · tương phản độ dài câu S/M/L với 0 chuỗi > 3 câu M hoặc L liên tiếp · Spoken Attribution Alias ≤ 5 từ · 1 Mid-Shift Re-hook ở B05 · 1 khoảng lặng chủ đích 1.5s ở twist cuối B08)`
- **Ngôn ngữ:** Tiếng Việt (Vietnamese) <!-- ENUM: "Tiếng Anh", "Tiếng Việt" -->
- **Vai trò ngôn ngữ:** Ngôn ngữ chuyển thể theo D-127 <!-- ENUM: "Ngôn ngữ nguồn (Source Language)", "Ngôn ngữ chuyển thể theo D-127" -->
- **Ngách:** AMN-8 — Museum Object Stories (*Thử nghiệm nội bộ ngoài phạm vi châu Á, `VD-02`*)
- **Ngày lập:** 2026-11-25 (Tái tạo bản `0.3` theo hệ thống `WORKFLOW_05 V3` & bộ luật ngách `AMN-8 V3`) <!-- FORMAT: YYYY-MM-DD -->
- **Kịch bản nguồn khóa chiếu:** [`../en/05_SCRIPT.md`](../en/05_SCRIPT.md) (`244` từ, `QG-5 PASS`, `VD-10`/`VD-11`), dùng chung [`../../02_SOURCE_DOSSIER.md`](../../02_SOURCE_DOSSIER.md) (`F-01`..`F-06`, `I-01`..`I-02`, `H-01`, `U-01`), [`../03_DIRECTOR_BLUEPRINT.md`](../03_DIRECTOR_BLUEPRINT.md) (`HG-1`), [`../04_STORY_ARCHITECTURE.md`](../04_STORY_ARCHITECTURE.md) (`QG-4`), [`../06_VISUAL_STORYBOARD.md`](../06_VISUAL_STORYBOARD.md) (`QG-6`).
- **Quy chuẩn áp dụng:** [Luật ngách (Tầng 0)](../../../../rules/00_PROJECT_CONSTITUTION.md), [Quy chuẩn biên tập `V3`](../../../../rules/01_EDITORIAL_RULES.md), [Quy chuẩn bằng chứng `V3`](../../../../rules/02_EVIDENCE_RULES.md), [Quy chuẩn phong cách `V3`](../../../../rules/03_STYLE_GUIDE.md), [WORKFLOW_05 `V3`](../../../../../../Documentary-System/common/workflows/P2_directing-and-creation/WORKFLOW_05_SCRIPTWRITING.md), [D-048](../../../../../../Decisions/D-048_amn8-vietnamese-track-tiktok.md), [D-055](../../../../../../Decisions/D-055_amn8-voice-first-narration-and-owner-read-aloud.md), [D-127](../../../../../../Decisions/D-127_harmonize-video-production-process-rules.md), [D-156](../../../../../../Decisions/D-156_amn8-silent-end-card-and-amn13-music-level.md).
- **Cổng chất lượng:** `QG-5`
- **Trạng thái:** 🟢 Pass (QG-5 — Chuẩn `V3`) *(Chờ Owner đọc to theo `D-055`)* <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-5)" -->

---

## 1. Nhật ký Ba Lượt Viết & Sàng lọc Nhịp câu (Pass Log & `check_narration.py` Vector)

<!-- REQUIRED: THREE_PASS_LOG_TABLE -->
<!-- RULES: Pass A (Structure, Open Loops & Evidence) -> Pass B (Conversational Tension & Spoken Aliases <=5 words) -> Pass C (Compression & S/M/L Rhythm Contrast). -->

| Lượt viết (Pass) | Mục tiêu trọng tâm | Số từ thực tế | Tốc độ WPM ước tính | Ngày hoàn thành | Ghi chú thay đổi & Kiểm định |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Pass A: Structure, Loops & Evidence** | Khóa bảng tên riêng & thuật ngữ (§3a), chuyển ý 10 beat (`B01`–`B10`) từ `short/en`, thực thi `[OPEN-Q1]` ở `B01–B02`, `[RE-HOOK]` ở `B05`, `[PAYOFF-Q1]` ở `B08` và gắn 100% `[F-n]`..`[U-n]` | `352` | — | 2026-11-25 | Đủ mọi dữ kiện và rào đón (`H-01` *"có thể là cá hồi"*, `U-01` khuyết danh trước `1916`); chưa tối ưu độ dài câu và nhịp `S/M/L`. |
| **Pass B: Conversational Tension & Spoken Aliases** | Áp dụng `Synthesis Rule` (80% Conversational Tension / 20% Poetic Insight), chuẩn hóa `Spoken Attribution Alias ≤ 5 từ` (*"Theo giám tuyển"*, *"giám tuyển ở Cleveland"*), loại bỏ mệnh đề quan hệ dịch thuật và thông tin hành chính ở `0–15 s` đầu | `332` | — | 2026-11-25 | Đổi câu `B01` sang đối lập vật lý sắc lạnh (*"Một đầu tinh xảo, đầu kia là lưỡi thép lạnh"*); tách câu gán nguồn ở `B05` thành câu độc lập 9 âm tiết dùng alias 3 từ (*"Theo giám tuyển"*). |
| **Pass C: Compression & `S/M/L` Rhythm Contrast (`V3`)** | Phá chuỗi 5 câu `M` liên tiếp ở mở bài (`B01–B03`), kiểm soát trần câu $\le 23$ âm tiết, cân bằng phân bố `S / M / L` đạt `0` cảnh báo `REVIEW` trên `check_narration.py --lang vi` | `314` (`316` âm tiết) | `~155 âm tiết/phút` | 2026-11-25 | **Đạt `0` lỗi / `0` REVIEW trên toàn bộ 11 chỉ số `NR-1`..`NR-11` (`22` câu; chuỗi `M` liên tiếp tối đa = `3`, chuỗi `L` liên tiếp tối đa = `1`).** |

- **Tổng số từ bản hoàn thiện:** `314 từ` (`316 âm tiết` tiếng Việt sạch, không tính chỉ dẫn `[…]` và mã `[F-n]`).
- **Thời lượng đọc dự kiến (`words ÷ WPM + khoảng lặng`):** `~2:02` (`~122 s`) lời thoại thực tế (ở nhịp `~155 âm tiết/phút`, khớp khung Short `150–165 âm tiết/phút` của [`03_STYLE_GUIDE.md` §2.3](../../../../rules/03_STYLE_GUIDE.md)) + `0:00.5` nhịp thở lật mặt `B02` + `0:01.5` khoảng lặng chủ đích `B08` + `0:03.0` thẻ kết im lặng `end-card` = **`~2:07` (`~127 giây`)**; thời lượng thoát sau đỉnh Climax (`PH-5`: `B09` + `B10`) = **`13 giây`** ($\le 14\text{ s}$ theo `Profile A: Short 9:16`).
- **Tốc độ đọc tham chiếu (WPM):** `~155 âm tiết/phút` (chuẩn Short tiếng Việt `150–165 âm tiết/phút`).
- **Vector độ dài câu từ `check_narration.py` (`Sentence lengths:`):**
  - `Sentence lengths: 14 10 18 9 14 21 9 14 14 9 15 16 17 21 7 14 23 9 5 17 16 23`
  - `Rhythm buckets (S/M/L): M(14) M(10) M(18) S(9) M(14) L(21) S(9) M(14) M(14) S(9) M(15) M(16) M(17) L(21) S(7) M(14) L(23) S(9) S(5) M(17) M(16) L(23)`
  - **Kết quả kiểm định máy (`NR-1`..`NR-11`):** **`0` REVIEW (`11/11 PASS`)** — trần câu cao nhất `23` âm tiết ($\le 25$), câu `S` chiếm `6/22` (`27.3%`), không có chuỗi $> 3$ câu `M` hoặc `L` liên tiếp.

---

## 1a. Hai Phương án Mở đầu (`RULE-05-ALTERNATIVES` & `[RULE-03-OPENING-HOOK]`)

| Phương án | Lời mở đầu `B01` (`0:00 – 0:09`) | Đánh đổi (Trade-off) | Quyết định |
| :--- | :--- | :--- | :---: |
| **Mở đầu A** *(Khuyến nghị — Tương phản vật chất trực diện `V3`)* | `[calm, curious] Ngà chạm khắc, vỏ trai ánh xanh — nằm ngay trên mười chín xăng-ti-mét thép. [F-02] Một đầu tinh xảo, đầu kia là lưỡi thép lạnh. [F-02]` | Giữ đúng nhịp *Quiet Pattern Interrupt* `0–3 s` (`VA-01` cận chuôi ngà + tilt dọc xuống lưỡi thép), đặt hai chất liệu vật lý đối lập nhau ngay từ giây đầu (`SF-01`), không nhồi thông tin hành chính ở `0–15 s`, không gán chiến sự chưa chứng minh (`[RED-03]`, `[RED-06]`), và giữ nhịp `M(14) → M(10)` gọn sắc. | 🟢 **Chọn** |
| **Mở đầu B** *(Dự phòng — Câu hỏi tương phản vật liệu)* | `[calm, curious] Vì sao người thợ lại khảm vỏ trai mỏng manh lên chuôi một lưỡi thép nặng? [F-02] Một đầu là mười chín xăng-ti-mét kim loại có sống gờ, đầu kia lại bắt sáng dưới ánh đèn. [F-02]` | Đánh thẳng vào câu hỏi nghịch lý vật liệu ngay giây đầu; đánh đổi: chậm lộ yếu tố đối lập toàn thân ở nhịp cắt `0–9 s` và làm tổng số câu hỏi trong bài lên 3 câu (chạm ngưỡng `NR-7`). | ⚪ Dự phòng |

---

## 2. Kịch bản Chi tiết từng Cảnh (Scene-by-Scene Script)

<!-- REQUIRED: SCENE_SCRIPT_BLOCKS -->
<!-- RULE: Mọi câu khẳng định dữ kiện phải ghi kèm mã bằng chứng [F-n], nhận định [I-n], giả thuyết [H-n] hoặc giai thoại [U-n]. -->
<!-- RULE: CẤM TUYỆT ĐỐI BỊA ĐẶT TÂM LÝ [RED-03] (Không tự suy diễn nội tâm hoặc bịa thoại khi không có nhật ký/hồi ký gốc). -->

### Phân đoạn 1: Ngắt nhịp & Định danh (`0:00 – 0:21` · `[OPEN-Q1]`)

#### Beat `B01` (`0:00 – 0:09`, khớp `S01`–`S02`) — Nghịch lý trên khối ngà và lưỡi thép
- **Tín hiệu hình ảnh (Visual Cue):** `0–4 s` (`S01`): Macro cận cảnh đầu gấu bằng ngà khảm vỏ trai ánh xanh trên `VA-01` (dòng chữ nguồn nhỏ góc trên trong vùng Safe Zone: *"Ảnh chụp bảo tàng thật · The Cleveland Museum of Art (CC0)"*, không hiện nhãn định danh hành chính); `4–9 s` (`S02`): Tilt dọc thẳng xuống lộ toàn bộ lưỡi thép `19,1 cm`.
- **Tín hiệu âm thanh (Audio Cue):** Sonic Hook `0–2 s` vào ngay cùng nhạc ambient dây trầm `BGM-02` ở mức chuẩn `bed_default_db: 6.0` (`-6 dB` dưới giọng đọc theo [D-156](../../../../../../Decisions/D-156_amn8-silent-end-card-and-amn13-music-level.md)).
- **Lời dẫn (Narration):**
  > "[calm, curious] Ngà chạm khắc, vỏ trai ánh xanh — nằm ngay trên mười chín xăng-ti-mét thép. [F-02] Một đầu tinh xảo, đầu kia là lưỡi thép lạnh. [F-02]"

#### Beat `B02` (`0:09 – 0:21`, khớp `S03`–`S04`) — Định danh gọn & Khóa câu hỏi trung tâm (`[OPEN-Q1]`)
- **Tín hiệu hình ảnh (Visual Cue):** Cắt sạch sang toàn cảnh đứng `1916.720` (`VA-01`) trên nền `#111215`, chữ trơn không hộp bên trái *"Gwálaa (Dao găm) · Tlingit · Đông Nam Alaska · 1916.720"* và thước đo bên phải *"19,1 CM / LƯỠI THÉP"* (`scale-bracket`, `object-caption`, [D-121](../../../../../../Decisions/D-121_amn8-on-screen-text-plain-small-no-boxes.md)); cuối nhịp lật mượt sang mặt sau `VA-01b` qua `crossfade` (`0.45 s`).
- **Tín hiệu âm thanh (Audio Cue):** Giữ giọng điềm tĩnh; đặt `SFX-04` khi hiện thước đo `19,1 CM` và `SFX-01` (`whoosh-soft`) lấp đầy nhịp thở lật mặt `VA-01b` (`0.5–0.8 s`, giữ room tone `SFX-25` `-36 dB`, không tạo Dead Air trên feed dọc).
- **Lời dẫn (Narration):**
  > "[steady, clear] Đây là con dao gwálaa của người Tlingit ở Đông Nam Alaska, hiện nằm trong bảo tàng Cleveland. [F-01] [thoughtfully] Vì sao hai nửa lại khác nhau đến thế? [F-02] [short pause]"
- **Ghi chú dựng (`video-retime`):** Nhịp thở chuyển mặt `S04` (`0.5–0.8 s` có `SFX-01` `whoosh-soft` đỡ liền mạch; dành khoảng lặng chủ đích duy nhất của bản Short cho đỉnh `B08` theo `Profile A: Short 9:16`).

---

### Phân đoạn 2: Đọc manh mối vật chất (`0:21 – 0:45` · `80% Conversational Tension`)

#### Beat `B03` (`0:21 – 0:35`, khớp `S05`–`S06`) — Manh mối 1: Kết cấu thép & quai dây da
- **Tín hiệu hình ảnh (Visual Cue):** Mặt sau `VA-01b` (`S05`): soi mặt lưng thép phẳng lì kèm minimap `mini-map` góc trên trái; chuyển về `VA-01` (`S06`) bật tiêu điểm `spotlight` vào tay cầm quấn dây sẫm màu và quai dây da dài.
- **Tín hiệu âm thanh (Audio Cue):** Giữ nền `BGM-02` (`-6 dB`); khi rọi tiêu điểm `spotlight` vào quai dây da (`S06`) chèn hơi thở tiêu điểm tiết chế `SFX-48`.
- **Lời dẫn (Narration):**
  > "[observant] Một mặt lưỡi thép có sống nổi ở giữa, còn mặt lưng phẳng lì. [F-02] Cạnh tay cầm quấn dây là quai da dài, giống kiểu dây nam giới Tlingit dùng đeo bao dao trước ngực. [F-02, F-05]"

#### Beat `B04` (`0:35 – 0:45`, khớp `S07`) — Manh mối 2: Đốc dao chạm khắc phía trên tay cầm
- **Tín hiệu hình ảnh (Visual Cue):** Zoom thẳng chậm vào phần chuôi ngà `VA-01` ngay phía trên tay cầm quấn dây, kèm kính lúp `loupe-inset` soi rõ dải vỏ trai ánh xanh và khuôn mặt người nằm ngửa bên dưới đầu gấu.
- **Tín hiệu âm thanh (Audio Cue):** Giữ nguyên nền ambient, không chèn SFX thừa.
- **Lời dẫn (Narration):**
  > "[thoughtfully] Thế nhưng phần đốc dao không hề để trơn. [F-02] Mọi nét chạm và mảnh vỏ trai đều nằm ngay trên chỗ tay cầm. [F-02]"

---

### Phân đoạn 3: Bối cảnh văn hóa & Vai trò thay đổi (`0:45 – 1:23` · `[RE-HOOK]`)

#### Beat `B05` (`0:45 – 1:09`, khớp `S08`–`S10`) — Mid-Shift Re-hook: Hiện vật đối chứng `1916.719`, bản đồ Alaska & gia huy
- **Tín hiệu hình ảnh (Visual Cue):** Hiện chiếc đối chứng `1916.719` (`VA-02` và cận ánh vỏ trai `VA-02b`) kèm nhãn chữ trơn sáng rõ góc trên *"Hiện vật đối chứng: Dao găm Tlingit (1916.719) · Cleveland Museum of Art"*; ở `S10` chuyển sang bản đồ động tự hiểu khi tắt tiếng (`map-journey`, `VA-03`, bật biên giới `dashed` cho tiếng Việt theo `D-084`), tiêu đề *"DUYÊN HẢI ĐÔNG NAM ALASKA"*, phụ đề *"Quê hương Tlingit · Sinh vật duyên hải đi vào nghệ thuật gia huy"*, nhãn vùng *"VÙNG ĐẤT GIA HUY DUYÊN HẢI TLINGIT"*, tuyến `Klukwan → Sitka`, dòng chân *"HÌNH TƯỢNG GIA HUY TLINGIT PHẢN ÁNH ĐỜI SỐNG DUYÊN HẢI & HUYẾT THỐNG"*.
- **Tín hiệu âm thanh (Audio Cue):** Chèn `SFX-01` (`whoosh-soft`) khi mở `1916.719` và `SFX-04` khi mở bản đồ Alaska (`06b`); nền ambient giữ `-6 dB` dưới giọng đọc.
- **Lời dẫn (Narration):**
  > "[curious, warm] Chiếc thứ hai ở Cleveland lại chạm mặt người bên dưới một con cá. [F-03] Theo giám tuyển, đó có thể là cá hồi. [H-01] Dọc bờ biển Đông Nam Alaska, gấu và cá hồi không chỉ để trang trí. [F-05, F-06] Với người Tlingit, đó là gia huy: dấu ấn huyết thống và lịch sử dòng tộc. [F-06, I-02]"

#### Beat `B06` (`1:09 – 1:23`, khớp `S11`–`S12`) — Đồng tự nhiên, thép thương mại và sự dịch chuyển khi súng xuất hiện
- **Tín hiệu hình ảnh (Visual Cue):** Chia đôi dọc `split-compare` đối chiếu lưỡi kim loại `1916.719` và `1916.720` (`S11`), rồi về toàn cảnh `VA-01b` với dây da đeo ngực kèm chữ trơn không hộp *"DUYÊN HẢI TÂY BẮC · CUỐI TK 19 – ĐẦU TK 20"* (`info-card`, [D-121](../../../../../../Decisions/D-121_amn8-on-screen-text-plain-small-no-boxes.md)).
- **Tín hiệu âm thanh (Audio Cue):** Nhịp dây trầm giữ êm dưới giọng đọc.
- **Lời dẫn (Narration):**
  > "[steady, informative] Những lưỡi dao xưa làm từ đồng tự nhiên, trước khi giao thương đưa sắt thép tới. [F-05] Khi súng đạn làm thay đổi cách chiến đấu, giám tuyển ở Cleveland nhận định nhiều con dao đã đổi vai. [I-01] Chúng trở thành biểu tượng địa vị. [I-01]"

---

### Phân đoạn 4: Ranh giới bằng chứng & Cú lật nhận thức (`1:23 – 1:54` · `20% Poetic Insight` & `[PAYOFF-Q1]`)

#### Beat `B07` (`1:23 – 1:35`, khớp `S13`) — Ranh giới trung thực (`U-01`)
- **Tín hiệu hình ảnh (Visual Cue):** Cận cảnh chuôi ngà `VA-01` trên nền làm tối sâu `night-grade`, hiện trục thời gian tối giản `timeline`: *"? · Chưa rõ người thợ, gia tộc & chủ nhân" → "1916 · Quà tặng của J. H. Wade"*.
- **Tín hiệu âm thanh (Audio Cue):** BGM lùi nhẹ nhường không gian cho giọng kể thẳng thắn.
- **Lời dẫn (Narration):**
  > "[quietly, candid] Dù vậy, bảo tàng không khẳng định điều đó cho riêng con dao này. [H-01] Trước năm một nghìn chín trăm mười sáu, không có ghi chép nào về người thợ, gia tộc hay chủ nhân của nó. [F-04, U-01]"

#### Beat `B08` (`1:35 – 1:54`, khớp `S14`–`S16`) — Bùng nổ nhận thức (`[PAYOFF-Q1]`) & Khoảng lặng Chủ đích Duy nhất (`1.5 s`)
- **Tín hiệu hình ảnh (Visual Cue):** Bật sáng tiêu điểm `spotlight` lên đầu gấu và mảnh vỏ trai ánh xanh (`S14`), lùi êm về toàn cảnh `VA-01` (`S15`), giữ khung trôi thật khẽ ở **Khoảng lặng chủ đích (`1,5 s`, `S16`)**.
- **Tín hiệu âm thanh (Audio Cue):** Đổi sang dây cello trầm `BGM-12` (`-6 dB`) giữ nốt dài dịu; ở `1,5 s` cuối hạ giọng và BGM về lớp room tone `-36 dB`.
- **Lời dẫn (Narration):**
  > "[thoughtfully, warm] Nó có thể từng là biểu tượng địa vị. [H-01] Ta không thể biết chắc. [H-01] Dẫu tên riêng đã thất lạc, đường chạm ấy vẫn nói thay cho cộng đồng phía sau. [I-02, U-01] Công dụng của lưỡi thép chưa bao giờ kể hết câu chuyện về một hiện vật. [I-02] [long pause]"
- **Ghi chú dựng (`video-retime`):** Giữ **Khoảng lặng chủ đích = `1.5s`** (`Format Silence Cap` cho Short `9:16`) sau `"…về một hiện vật."` trước `B09`.

---

### Phân đoạn 5: Thoát nhanh — Câu hỏi mở & Thẻ hồ sơ bảo tàng (`1:54 – 2:07`, tổng `13 s` $\le 14\text{ s}$)

#### Beat `B09` (`1:54 – 2:04`, khớp `S17`) — Câu hỏi mở `AX-9` (`10 s`)
- **Tín hiệu hình ảnh (Visual Cue):** Cắt sạch về toàn cảnh `1916.720` (`VA-01`) cân giữa khung hình; tắt phụ đề trùng (`subtitles: false`) và hiển thị câu hỏi mở duy nhất bằng chữ trơn không hộp (`question-card`, `panel: false`, `y=0.78`) trong vùng Safe Box `9:16` sạch khỏi thân dao: *"Điều gì nói lên giá trị của một hiện vật: công dụng ban đầu, hay ý nghĩa con người gửi gắm?"*.
- **Tín hiệu âm thanh (Audio Cue):** Nhạc kết `BGM-12` giữ êm dưới giọng đọc.
- **Lời dẫn (Narration):**
  > "[calm, open] Với bạn, điều gì nói lên giá trị của một hiện vật: công dụng ban đầu, hay ý nghĩa con người gửi gắm?"

#### Beat `B10` (`2:04 – 2:07`, khớp `S18`) — Thẻ hồ sơ bảo tàng 2 lớp im lặng (`FX-21`, `3 s`)
- **Tín hiệu hình ảnh (Visual Cue):** Thẻ hồ sơ bảo tàng 2 lớp `end-card` (`VA-03`): Lớp trên: *Dao găm (Gwálaa) · Tlingit, Đông Nam Alaska · Cuối TK 19 – đầu 20 · Ngà, sợi, da, thép, vỏ trai · Lưỡi: 19,1 cm; Đốc: 3,8 × 4,8 cm · Cleveland Museum of Art · 1916.720 (CC0)*. Đường kẻ ngang tách với lớp dưới: *Nghiên cứu & biên tập: Bản thử nghiệm độc lập · Giọng đọc: AI* ([D-156](../../../../../../Decisions/D-156_amn8-silent-end-card-and-amn13-music-level.md)).
- **Tín hiệu âm thanh (Audio Cue):** Nhạc kết `BGM-12` fade-out êm kèm room tone `SFX-25`, **tuyệt đối không gắn SFX** ([D-156](../../../../../../Decisions/D-156_amn8-silent-end-card-and-amn13-music-level.md)), xuất `c2pa = 0`.
- **Lời dẫn (Narration):** *(Không lời — giữ 3 giây trong khung chuẩn 3–4 s của `CH-9` cho người xem đọc thẻ hồ sơ.)*

---

**Bàn giao phần kết và nguồn (`QG5-CRIT-8`, `[NICHE_HANDOFF_OVERRIDES]`):** Giữ nguyên ranh giới thử nghiệm nội bộ `VD-02` (không nhắc tên kênh `Objects of Asia` và không chèn lời kêu gọi theo dõi); câu hỏi mở `AX-9` đặt ở `B09` (`10 s`), thẻ hồ sơ `end-card` im lặng không SFX đứng riêng `3 s` ở `B10` (tổng đuôi thoát `13 s` $\le 14\text{ s}$), và bản truy vết nguồn công khai nằm trong [`publish/Episode-Research-Notes.md`](publish/Episode-Research-Notes.md).

---

## 3a. Bảng tên riêng, thuật ngữ và `Spoken Attribution Aliases` (`adapt-video-vietnamese` & `WORKFLOW-05 V3`)

| Gốc / Mã bằng chứng | Dạng trong lời đọc (`Spoken Form / Alias ≤ 5 từ`) | Dạng trên hình | Cơ sở & Quy chuẩn | Ghi chú |
| :--- | :--- | :--- | :--- | :--- |
| **Tlingit** | `Tlingit` *(đọc `/ˈklɪŋ.kɪt/` hoặc gần `KLING-kít`)* | `Tlingit` / `NGƯỜI TLINGIT` | Bậc 1 & 4 (`vi-rules` §2): báo chí và từ điển tiếng Việt (`danviet.vn`, `wikipedia.org`, `baomoi.com`, `baophapluat.vn`, tra cứu 2026-11-25) đều giữ nguyên chữ Latin *Tlingit*; không đặt dạng Hán-Việt. | Kiểm âm bằng mẫu thử `20 s` trước khi gen toàn bài (`05b`). |
| **gwálaa** | `gwálaa` *(đọc `/ˈɡwɑːlɑː/`)* | `Gwálaa (Dao găm)` | Bậc 7 (`vi-rules` §2): giữ nguyên bản của Cleveland Museum of Art (`SRC-472`) và giải thích ngay là *"con dao gwálaa"* ở lần xuất hiện đầu (`B02`). | Tuyệt đối không thêm chữ *"chiến binh"* (*Warrior*, `VD-03`, `[RED-03]`). |
| **Southeast Alaska** | `Đông Nam Alaska` | `ĐÔNG NAM ALASKA` | Bậc 4 (`vi-rules` §2): dịch phương hướng sang tiếng Việt, giữ nguyên tên bang Hoa Kỳ *Alaska*. | Dùng kèm bản đồ `map-journey` tại `S10` (`D-084`). |
| **Cleveland Museum of Art Curators (`I-01`, `H-01`)** | `Theo giám tuyển` (`3` từ, `B05`) / `giám tuyển ở Cleveland` (`4` từ, `B06`) / `bảo tàng` (`2` từ, `B07`) | `Cleveland Museum of Art` | `RULE-02-STORYTELLING-FUEL` & `02_EVIDENCE_RULES.md` §1: `Spoken Attribution Alias ≤ 5 từ`, tách khỏi mệnh đề phụ để câu đọc trôi tai 100%. | Thay thế câu nối gạch ngang 22 âm tiết của bản `0.2`. |
| **blue-green shell / shell (`F-02`)** | `vỏ trai ánh xanh` / `mảnh vỏ trai` | `Vỏ trai` | Bậc 6 (`vi-rules` §2) & `VD-11` (`ERR-04`): `SRC-472` của `1916.720` chỉ ghi `"shell"`, không ghi `"abalone"`. | Thẻ `end-card` ghi gọn `Vỏ trai`. |
| **nineteen centimeters / 19.1 cm (`F-02`)** | `mười chín xăng-ti-mét` | `19,1 CM` | `vi-rules` §5: lời đọc làm tròn và viết chữ hoàn toàn (`xăng-ti-mét`); trên hình giữ `19,1 CM` với dấu phẩy thập phân tiếng Việt. | — |
| **nineteen sixteen / 1916 (`F-04`)** | `năm một nghìn chín trăm mười sáu` | `1916` | `vi-rules` §5 & `Anti-Admin Guard`: chỉ đọc ở `B07` khi nói về ranh giới lưu trữ; không đọc ở `0–15 s` đầu (`B01–B02`). | — |
| **clan crests (`F-06`, `I-02`)** | `gia huy` | `Gia huy (Biểu tượng gia tộc)` | Bậc 6 (`vi-rules` §2) & `vi-rules` §3: dùng 1 từ Hán-Việt `gia huy` ở `B05` kèm giải thích ngay trong cùng câu (*"dấu ấn huyết thống và lịch sử dòng tộc"*). | Không nhồi *at.óow* hay *koo.éex'* vào bản ngắn (`VD-04`). |

---

## 3. Rà soát Tiêu chuẩn Cổng QG-5 (`Evaluation Matrix — V3 1:1`)

<!-- REQUIRED: SCRIPT_EVALUATION_CHECKLIST -->
- [x] `[QG5-CRIT-1]` (`[RULE-05-PASS-LOG]`): Pass Log ghi đầy đủ 3 lượt A, B, C theo chuẩn `V3` (`Structure & Loops` $\rightarrow$ `Conversational Tension & Spoken Aliases` $\rightarrow$ `Compression & S/M/L Rhythm Contrast`) với số từ thực tế (`352` $\rightarrow$ `332` $\rightarrow$ `314 từ` / `316 âm tiết`) và tốc độ `~155 âm tiết/phút`.
- [x] `[QG5-CRIT-2]` (`Format Runtime Fit`): Thời lượng ước tính (`~127 s` tổng, gồm `~122 s` thoại + `2.0 s` nhịp nghỉ + `3.0 s` thẻ `end-card`) khớp biên độ Short ~2 phút ([D-114](../../../../../../Decisions/D-114_amn8-video-durations-shorts-2min-long-8-to-15min.md)), và thời lượng thoát sau đỉnh Climax (`PH-5`: `B09` + `B10`) = `13 s` ($\le 14\text{ s}$).
- [x] `[QG5-CRIT-3]` (`[RULE-05-TAGGING]`, `[RULE-05-LEVEL-FREEZING]`): 100% câu khẳng định dữ kiện gắn thẻ `[F-n]`, `[I-n]`, `[H-n]`, `[U-n]` khớp với `02_SOURCE_DOSSIER.md`; toàn bộ `[I-n]` / `[H-n]` dùng `Spoken Attribution Alias ≤ 5 từ` (*"Theo giám tuyển"*, *"giám tuyển ở Cleveland"*), `0` mệnh đề quan hệ dịch thuật kiểu Wikipedia.
- [x] `[QG5-CRIT-4]` (`[RULE-05-NO-FABRICATION]`): `0` lỗi bịa đặt tâm lý `[RED-03]`, `0` khẳng định chiến đấu chưa chứng minh, `0` chữ *"chiến binh"* hay *"Objects of Asia"* (`VD-02`, `VD-03`).
- [x] `[QG5-CRIT-5]` (`[RULE-05-PRONUNCIATION]`): Đã lập đầy đủ [`05b_VOICE_PRODUCTION.md`](05b_VOICE_PRODUCTION.md) kèm từ điển phát âm IPA và bản sạch gửi TTS.
- [x] `[QG5-CRIT-6]` (`[RULE-05-ALTERNATIVES]`): Đã đưa 2 phương án mở đầu khác biệt (`Mở đầu A` và `Mở đầu B`) kèm phân tích giữ chân và chọn `Mở đầu A` (không vượt ranh giới bằng chứng ở Hook).
- [x] `[QG5-CRIT-7]` (`[RULE-05-AI-DELIVERY]`): Giữ chỉ dẫn diễn xuất hợp lệ Eleven v4/v3 trong từng beat (`strip_voice_tags.py` clean), gỡ sạch mã `[F-n]` khỏi bản TTS trong `05b_VOICE_PRODUCTION.md`, và tách ghi chú `video-retime` tuân thủ đúng `Format Silence Cap`.
- [x] `[QG5-CRIT-8]` (`Step 0 Public Evidence & CTA Handoff`): Đã lập [`publish/Episode-Research-Notes.md`](publish/Episode-Research-Notes.md) và [`publish/Publish-Pack.md`](publish/Publish-Pack.md) khớp ranh giới thử nghiệm `VD-02` và thẻ kết `end-card` không SFX ([D-156](../../../../../../Decisions/D-156_amn8-silent-end-card-and-amn13-music-level.md)).
- [x] `[QG5-CRIT-9]` (`[RULE-05-ORAL-SYNTAX]` & Format Retention Check): Đã chạy `check_narration.py --lang vi` đạt **`11/11 PASS` (`0` REVIEW)**: (a) `0–15 s` đầu không chứa năm tháng dài hay mã số lưu trữ hành chính, (b) 100% câu $\le 23$ âm tiết (dưới trần Short `25` âm tiết) với phân bố `S/M/L` không có chuỗi $> 3$ câu cùng rổ `M` hoặc `L`, và (c) thực thi đầy đủ `[OPEN-Q1]` (`B02`), `[RE-HOOK]` (`B05`), `[PAYOFF-Q1]` (`B08`).

---

## 10. Tự kiểm hai lăng kính & Biên tập lời kể (`adapt-video-vietnamese` & `edit-narration` — Bản `0.3 V3`)

- **Đánh giá giọng người kể theo `Synthesis Rule` (80% Conversational Tension / 20% Poetic Insight):**
  - `B01`–`B07` (~80% thời lượng): Kể trực diện bằng chi tiết vật lý sắc nét (*ngà chạm khắc, vỏ trai ánh xanh, mười chín xăng-ti-mét thép, lưỡi thép lạnh, sống nổi ở giữa, mặt lưng phẳng lì, quai da dài, đốc dao trên chỗ tay cầm*) và alias nguồn gọn $\le 4$ từ.
  - `B08`–`B09` (~20% thời lượng): Lắng xuống chiêm nghiệm từ chính vật chứng (*"Dẫu tên riêng đã thất lạc, đường chạm ấy vẫn nói thay cho cộng đồng phía sau. Công dụng của lưỡi thép chưa bao giờ kể hết câu chuyện về một hiện vật."*).
- **Lăng kính 1 (Dữ kiện & Tên riêng):** Đối chiếu 1:1 với `F-01`..`F-06`, `I-01`..`I-02`, `H-01`, `U-01`; `0` câu `"claim changed"`.
- **Lăng kính 2 (Tai nghe & Quy chuẩn tiếng Việt `V3`):** `check_narration.py --lang vi` đạt **`0` REVIEW trên cả 11 chỉ số `NR-1`..`NR-11`**.

### Nhật ký nâng cấp Bản `0.2` $\rightarrow$ Bản `0.3` (`WORKFLOW_05 V3` & `AMN-8 Rules V3`)
| Beat | Trước (`0.2`) | Sau (`0.3 — V3`) | Cơ chế `V3` được áp dụng | Bằng chứng (`claim same/changed`) |
| :---: | :--- | :--- | :--- | :--- |
| `B01` | *"Một đầu tinh xảo, đầu kia lại sinh ra để dùng."* (`11` âm tiết) | *"Một đầu tinh xảo, đầu kia là lưỡi thép lạnh."* (`10` âm tiết) | `Storytelling Fuel (SF-n)` & `Conversational Tension`: thay cụm trừu tượng *"sinh ra để dùng"* bằng tương phản vật lý sắc nét (*"lưỡi thép lạnh"*) mà không gán mục đích chiến đấu chưa chứng minh. | `F-02` (`claim same`) |
| `B02` | *"Vì sao hai nửa của nó lại khác nhau đến vậy?"* (`11` âm tiết — làm chuỗi `M` kéo dài 5 câu liên tiếp `sentences 1–5`) | *"Vì sao hai nửa lại khác nhau đến thế?"* (`9` âm tiết — rổ `S(9)`) | `NR-11 (S/M/L Rhythm Contrast)`: rút từ thừa *"của nó"*, đưa câu hỏi khóa `[OPEN-Q1]` về rổ câu ngắn `S(9)` để phá chuỗi 5 câu `M` liên tiếp ở mở bài. | `F-02` (`claim same`) |
| `B05` | *"Chiếc thứ hai ở Cleveland lại chạm mặt người bên dưới một con cá — giám tuyển cho rằng có thể là cá hồi."* (`22` âm tiết, ghép bằng gạch ngang) | *"Chiếc thứ hai ở Cleveland lại chạm mặt người bên dưới một con cá. Theo giám tuyển, đó có thể là cá hồi."* (`14` + `9` âm tiết — `M(14) → S(9)`) | `Spoken Attribution Alias (≤ 5 từ)` (`02_EVIDENCE_RULES.md` §1) & `NR-11`: tách mệnh đề gán nguồn thành câu ngắn độc lập 9 âm tiết với alias 3 từ *"Theo giám tuyển"*, vừa tự nhiên cho tai nghe vừa chèn nhịp `S(9)` giữa đoạn `B04–B05`. | `F-03`, `H-01` (`claim same`) |
