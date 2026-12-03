# 05 — Kịch bản Hoàn chỉnh (Full Script · Tiếng Anh · Bản ngắn 9:16)

<!-- SCHEMA: FULL_SCRIPT_V2 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, LANG_ROLE, NICHE_NAME, DATE, STATUS -->
- **Video:** Dao găm Tlingit (Gwálaa): Hơn cả một lưỡi dao (`tlingit-warrior-dagger-2026`)
- **Định dạng:** Bản ngắn 9:16 (~`120 giây`, hồ sơ thử nghiệm `VD-04`) <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Ngôn ngữ:** Tiếng Anh (English) <!-- ENUM: "Tiếng Anh", "Tiếng Việt" -->
- **Vai trò ngôn ngữ:** Ngôn ngữ nguồn (Source Language — `VD-04`) <!-- ENUM: "Ngôn ngữ nguồn (Source Language)", "Ngôn ngữ chuyển thể theo D-127" -->
- **Ngách:** AMN-8 — Museum Object Stories (*Thử nghiệm ngoài phạm vi châu Á, `VD-02`*)
- **Ngày lập:** 2026-11-25 <!-- FORMAT: YYYY-MM-DD -->
- **Quy chuẩn áp dụng:** [Luật ngách (Tầng 0)](../../../../rules/00_PROJECT_CONSTITUTION.md), [Quy chuẩn biên tập](../../../../rules/01_EDITORIAL_RULES.md), [Cấu trúc chuyện kể `QG-4`](../04_STORY_ARCHITECTURE.md), [WORKFLOW_05](../../../../../../Documentary-System/common/workflows/P2_directing-and-creation/WORKFLOW_05_SCRIPTWRITING.md).
- **Cổng chất lượng:** `QG-5`
- **Trạng thái:** 🟢 Pass (QG-5) <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-5)" -->

---

## 1. Nhật ký các Lượt Viết (Pass Log; ba lượt A, B, C)

<!-- REQUIRED: THREE_PASS_LOG_TABLE -->
<!-- RULES: Pass A (Structure & Evidence) -> Pass B (Cinematic Voice) -> Pass C (Compression & Spoken Rhythm). -->

| Lượt viết (Pass) | Mục tiêu trọng tâm | Số từ thực tế | Tốc độ WPM ước tính | Ngày hoàn thành | Ghi chú & Đánh giá chất lượng |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Pass A: Structural Pass** | Dựng khung lời kể cho 10 beat (`B01`–`B10`) theo `04_STORY_ARCHITECTURE.md`, gắn 100% thẻ `[F-n]`..`[U-n]` | `323` | — | 2026-11-25 | Đủ toàn bộ `F-01`..`F-06`, `I-01`..`I-02`, `H-01`, `U-01`; quá dài cho mốc 120s. |
| **Pass B: Narrative Pass** | Chỉnh giọng kể điềm tĩnh, tách câu trên 25 từ đạt `0` REVIEW ở `check_narration.py`, giữ ranh giới `H-01`/`U-01` | `292` | — | 2026-11-25 | Bỏ chữ *"forged"* chưa chứng minh ở `1916.720`; sửa câu dây da không gán lịch sử đeo cho chủ nhân vô danh. |
| **Pass C: Compression Pass** | Nén từ về ngân sách Shorts 2 phút (`D-114`: `220–260 từ`), khớp cửa sổ từng beat ở nhịp `130–145 WPM`, chốt Phương án 1 `VD-10` & sửa sau `QG-7` (`VD-11`) | `244` | `~136 WPM` | 2026-11-25 | Bản `0.4` (`VD-10`) `243 từ`; bản `0.5` (`VD-11`, sửa sau `QG-7`) đổi *"Pacific shell"* $\rightarrow$ *"blue-green shell"* theo quan sát trực tiếp ảnh `VA-01` (`F-02`) = **`244 từ`** ÷ `~108s` thoại thực tế = `~136 WPM` (cộng `0,8s` + `1,5s` khoảng lặng + `~6,7s` nhịp thở + `3s` thẻ `end-card` = **`120s`**). |

- **Tổng số từ bản hoàn thiện:** `244 từ` (lời thoại tiếng Anh sạch, không tính chỉ dẫn `[…]` và mã `[F-n]`).
- **Thời lượng đọc dự kiến:** `~1:48` (`~108s`) lời thoại thực tế + `0:02.3` hai khoảng lặng + `0:06.7` nhịp thở chuyển cảnh + `0:03` thẻ cuối `end-card` = **`2:00` (`120 giây`)** (khớp mục tiêu `04_STORY_ARCHITECTURE.md`).
- **Tốc độ đọc trung bình (WPM):** `~136 WPM` (nằm gọn trong chuẩn tham khảo tiếng Anh `130–145 WPM` của `WORKFLOW_05` và `03_STYLE_GUIDE.md` §2).

---

## 1a. Hai Phương án Mở đầu (`RULE-05-ALTERNATIVES` & `[RULE-03-OPENING-HOOK]`)

| Phương án | Lời mở đầu `B01` (`0:00 – 0:09`) | Đánh đổi (Trade-off) | Quyết định |
| :--- | :--- | :--- | :---: |
| **Opening A** *(Đã chốt — Tuyên ngôn vật liệu + Vertical Tilt, `VD-10`/`VD-11`)* | `[calm, curious] Ivory, blue-green shell, and nineteen centimeters of steel. [F-02] One object—pulled from two completely different worlds. [F-02, H-01]` | Thả thẳng 3 chất liệu đối lập vào tai người nghe ngay giây `0–3` dựa 100% trên ảnh `VA-01` (không dùng lệnh AI, không suy đoán *"Pacific"* ngoài hồ sơ `F-02`), giữ macro chuôi `0–3s` + tilt dọc `3–9s` (`17 từ`). | 🟢 **Chọn** |
| **Opening B** *(Dự phòng — Material Contrast)* | `[calm, curious] Why set fragile Pacific seashell into the handle of a heavy steel blade? [F-02] One end is nineteen centimeters of ridged metal, while the other catches the light. [F-02]` | Đánh thẳng vào nghịch lý vật liệu trong 1 câu hỏi ngắn `0–3s`; đánh đổi: kém bất ngờ thị giác hơn kiểu lật từ tượng sang lưỡi dao ở `Opening A`. | ⚪ Dự phòng |

---

## 2. Kịch bản Chi tiết từng Cảnh (Scene-by-Scene Script)

<!-- REQUIRED: SCENE_SCRIPT_BLOCKS -->
<!-- RULE: Mọi câu khẳng định dữ kiện phải ghi kèm mã bằng chứng [F-n], nhận định [I-n], giả thuyết [H-n] hoặc giai thoại [U-n]. -->
<!-- RULE: CẤM TUYỆT ĐỐI BỊA ĐẶT TÂM LÝ [RED-03] (Không tự suy diễn nội tâm hoặc bịa thoại khi không có nhật ký/hồi ký gốc). -->

### Phân đoạn 1: Quiet Pattern Interrupt & ID (`0:00 – 0:21`)

#### Beat `B01` (0:00 - 0:09) — Nghịch lý trên khối ngà và lưỡi thép
- **Tín hiệu hình ảnh (Visual Cue):** `0–3s`: Macro cận cảnh đầu gấu bằng ngà khảm vỏ bào ngư xanh biếc trên `VA-01` (chữ nguồn nhỏ: *"Real museum photograph · The Cleveland Museum of Art"*, không hiện nhãn định danh hành chính); `3–9s`: Tilt dọc thẳng xuống lộ toàn bộ lưỡi thép `19,1 cm`.
- **Tín hiệu âm thanh (Audio Cue):** Nhạc ambient dây trầm bảo tàng vào khẽ ở mức −24 dB dưới giọng đọc.
- **Lời dẫn (Narration):**
  > "[calm, curious] Ivory, blue-green shell, and nineteen centimeters of steel. [F-02] One object—pulled from two completely different worlds. [F-02, H-01]"

#### Beat `B02` (0:09 - 0:21) — Định danh & Câu hỏi hai nửa đối lập
- **Tín hiệu hình ảnh (Visual Cue):** Cắt sạch sang toàn cảnh đứng `1916.720` (`VA-01`) trên nền `#111215`, hiện dòng chữ trơn nhỏ *"Gwálaa · Tlingit · Southeast Alaska · 1916.720"*; ở `0:20.2–0:21.0` lật sang mặt sau `VA-01b` (**Khoảng lặng 1** `0,8s`).
- **Tín hiệu âm thanh (Audio Cue):** Giữ giọng điềm tĩnh; đặt `SFX-04` khi hiện thước đo `19.1 CM` và `SFX-01` (`whoosh-soft`) khi lật mặt `VA-01b`, giữ room tone `SFX-25` −36 dB trong `0,8s`.
- **Lời dẫn (Narration):**
  > "[steady, clear] This is a Tlingit gwálaa from Southeast Alaska, gifted to Cleveland's museum in nineteen sixteen. [F-01, F-04] [thoughtfully] Why do its two halves seem so far apart? [F-02] [short pause]"
- **Ghi chú dựng (`video-retime`):** giữ **Khoảng lặng 1 = `0.8s`** sau câu hỏi trước `B03`.

---

### Phân đoạn 2: Reading the Material Clues (`0:21 – 0:44`)

#### Beat `B03` (0:21 - 0:34) — Manh mối 1: Kết cấu thép & quai dây da
- **Tín hiệu hình ảnh (Visual Cue):** Mặt sau `VA-01b`: soi mặt lưng phẳng của lưỡi thép rồi lật nhẹ về `VA-01` dọc gờ sống giữa, tay cầm quấn dây sẫm màu và quai dây da dài.
- **Tín hiệu âm thanh (Audio Cue):** Giữ nền `BGM-02` êm −24 dB; khi rọi tiêu điểm `spotlight` vào quai dây da (`S06`) chèn hơi thở tiêu điểm tiết chế `SFX-48` (`focus-breath` theo `06b`, thay tiếng kim loại sắc).
- **Lời dẫn (Narration):**
  > "[observant] One side of the steel carries a central ridge; the back lies flat. [F-02] Beside the cord-wrapped grip hangs a leather strap—the kind Tlingit men wore in neck sheaths. [F-02, F-05]"

#### Beat `B04` (0:34 - 0:44) — Manh mối 2: Đốc dao chạm khắc phía trên tay cầm
- **Tín hiệu hình ảnh (Visual Cue):** Zoom thẳng chậm vào phần chuôi ngà `VA-01`, làm rõ đôi mắt hốc sâu của đầu gấu và phần hình người nằm bên dưới ngay phía trên phần tay cầm quấn dây.
- **Tín hiệu âm thanh (Audio Cue):** Giữ nguyên nền ambient, không chèn SFX thừa.
- **Lời dẫn (Narration):**
  > "[thoughtful] Yet the hilt was never left plain. [F-02] Every bit of carving and shell inlay sits right above where a hand would grip. [F-02]"

---

### Phân đoạn 3: Cultural Context & Changing Role (`0:44 – 1:18`)

#### Beat `B05` (0:44 - 1:05) — Hiện vật đối chứng `1916.719`, bản đồ Alaska & *Crest*
- **Tín hiệu hình ảnh (Visual Cue):** Hiện chiếc đối chứng `1916.719` (`VA-02` và cận ánh bào ngư `VA-02b`) kèm nhãn chữ trơn nhỏ *"Companion example: Tlingit Dagger (1916.719) · Cleveland Museum of Art"*; ở giây `0:59` chuyển sang 1 bản đồ duyên hải Đông Nam Alaska (`map-journey`, `VA-03`) đánh dấu Sitka và Klukwan.
- **Tín hiệu âm thanh (Audio Cue):** Chèn `SFX-01` (`whoosh-soft`) khi chuyển sang hiện vật đối chứng `1916.719` và `SFX-04` khi mở bản đồ Alaska (`06b`); nền ambient giữ êm dưới giọng đọc −24 dB.
- **Lời dẫn (Narration):**
  > "[curious, warm] A second dagger in Cleveland shows a different motif—a human face beneath what curators suggest may be a salmon. [F-03, H-01] Along Alaska's southeast coast, bears and salmon were not mere ornament. [F-05, F-06] In Tlingit culture, they link to clan crests—emblems of lineage and shared history. [F-06, I-02]"

#### Beat `B06` (1:05 - 1:18) — Đồng, thép thương mại và sự dịch chuyển khi súng xuất hiện
- **Tín hiệu hình ảnh (Visual Cue):** Quay lại `VA-01` & `VA-02` đối chiếu lưỡi kim loại (`split-compare`), rồi chuyển `VA-01b` với dây da đeo ngực kèm chữ trơn không hộp *"Northwest Coast · Late 19th–Early 20th C."* (`info-card`, `D-121`).
- **Tín hiệu âm thanh (Audio Cue):** Nhịp dây trầm nâng nhẹ chiều sâu lịch sử, vẫn giữ dưới giọng đọc −23 dB.
- **Lời dẫn (Narration):**
  > "[steady, informative] Earlier blades used native copper before trade brought iron and steel. [F-05] As firearms reshaped conflict, Cleveland's curators note many daggers shifted toward symbols of rank. [I-01]"

---

### Phân đoạn 4: Evidence Boundary & Epiphany (`1:18 – 1:47`)

#### Beat `B07` (1:18 - 1:29) — Ranh giới trung thực (`U-01`)
- **Tín hiệu hình ảnh (Visual Cue):** Toàn cảnh `1916.720` (`VA-01`) dịu nhẹ độ sáng nền xung quanh để tập trung vào vật thật; không hiện chữ suy diễn.
- **Tín hiệu âm thanh (Audio Cue):** BGM lùi nhẹ xuống −27 dB nhường toàn bộ không gian cho giọng kể thẳng thắn.
- **Lời dẫn (Narration):**
  > "[quietly, candid] Still, the museum stops short of claiming that for this blade. [H-01] No record of its maker, clan, or owner survives before nineteen sixteen. [F-04, U-01]"

#### Beat `B08` (1:29 - 1:47) — Bùng nổ nhận thức & Khoảng lặng 2
- **Tín hiệu hình ảnh (Visual Cue):** Đẩy cận mượt vào ánh xanh vỏ bào ngư trên hàm gấu (`VA-01`); từ `1:45.5–1:47.0` giữ hình êm trong **Khoảng lặng 2 (`1,5s`)**.
- **Tín hiệu âm thanh (Audio Cue):** Dây cello trầm giữ nốt dài dịu; ở `1:45.5–1:47.0` hạ giọng và BGM về lớp room tone −36 dB trong `1,5s`.
- **Lời dẫn (Narration):**
  > "[thoughtfully, warm] It may have become a status symbol—we simply don't know. [H-01] Yet even with the names gone, the carving still speaks for the community behind it. [I-02, U-01] An object is never defined only by what its blade can do. [I-02] [long pause]"
- **Ghi chú dựng (`video-retime`):** giữ **Khoảng lặng 2 = `1.5s`** sau `"what its blade can do."` trước `B09`.

---

### Phân đoạn 5: Return & Profile Card (`1:47 – 2:00`)

#### Beat `B09` (1:47 - 1:57) — Câu hỏi mở `AX-9`
- **Tín hiệu hình ảnh (Visual Cue):** Cắt sạch về toàn cảnh `1916.720` (`VA-01`) cân giữa khung hình; tắt phụ đề trùng (`subtitles: false`) và hiển thị câu hỏi mở duy nhất bằng chữ trơn không hộp (`question-card`, `panel: false`, `y=0.78`) sạch khỏi thân dao.
- **Tín hiệu âm thanh (Audio Cue):** Nhạc kết `BGM-12` giữ nhẹ ở mức −24 dB dưới giọng đọc.
- **Lời dẫn (Narration):**
  > "[calm, open] With an object like this, what says more—what it was made to do, or the meaning people placed on it?"

#### Beat `B10` (1:57 - 2:00) — Thẻ hồ sơ bảo tàng 2 lớp (`FX-21`)
- **Tín hiệu hình ảnh (Visual Cue):** Thẻ hồ sơ bảo tàng 2 lớp `end-card` (`VA-03`): Lớp trên: *Dagger (Gwálaa) · Tlingit, Southeast Alaska · Late 19th–Early 20th C. · Ivory, fiber, leather, steel, shell · Blade 19.1 cm · Cleveland Museum of Art · 1916.720 (CC0)*. Đường kẻ ngang tách với lớp dưới: *Research & editorial: Independent experimental draft · Narration: AI voice*.
- **Tín hiệu âm thanh (Audio Cue):** Âm nhấn mở thẻ bảo tàng ấm và dư âm ngân mở khép lại tại `2:00`, xuất `c2pa = 0`.
- **Lời dẫn (Narration):** *(Không lời — giữ 3 giây trong khung chuẩn 3–4s của `CH-9` cho người xem đọc nhanh thẻ hồ sơ.)*

---

**Bàn giao phần kết và nguồn (`QG5-CRIT-8`):** Không đọc tên kênh hay CTA đăng ký trong thoại (`VD-02`, `VD-06`); câu hỏi mở `AX-9` đặt ở `B09` (`1:47–1:57`), thẻ hồ sơ `end-card` đứng riêng `3s` ở `B10` (`1:57–2:00`), và phần truy vết nguồn công khai nằm trong [`publish/Episode-Research-Notes.md`](publish/Episode-Research-Notes.md).

---

## 3. Rà soát Tiêu chuẩn Cổng QG-5 (Evaluation Matrix)

<!-- REQUIRED: SCRIPT_EVALUATION_CHECKLIST -->
- [x] `[QG5-CRIT-1]` Pass Log ghi đầy đủ 3 lượt A, B, C với số từ thực tế (`323` $\rightarrow$ `292` $\rightarrow$ `244`, sau `VD-10` & `VD-11`) và tốc độ `~136 WPM`.
- [x] `[QG5-CRIT-2]` Tổng thời lượng ước tính khớp `2:00` (`120s`: `244 từ` thoại `~108s` + `2,3s` khoảng lặng + `~6,7s` nhịp thở + `3s` thẻ `end-card`).
- [x] `[QG5-CRIT-3]` 100% câu khẳng định dữ kiện gắn thẻ `[F-n]`, `[I-n]`, `[H-n]`, `[U-n]` khớp với `02_SOURCE_DOSSIER.md` (chỉ câu hỏi mở `AX-9` ở `B09` không khẳng định dữ kiện mới).
- [x] `[QG5-CRIT-4]` 0 lỗi bịa đặt tâm lý `[RED-03]`, 0 khẳng định mục đích thực chiến chưa chứng minh cho `1916.720`, 0 nhắc tên kênh `Objects of Asia`.
- [x] `[QG5-CRIT-5]` `05b_VOICE_PRODUCTION.md` có đầy đủ phiên âm IPA/đọc chuẩn cho toàn bộ tên riêng và thuật ngữ (`Tlingit`, `Gwálaa`, `Alaska`, `Cleveland`, `nineteen sixteen`, v.v.).
- [x] `[QG5-CRIT-6]` Đã trình bày 2 phương án mở đầu thực sự khác biệt (`Opening A` & `Opening B`), chọn `Opening A`.
- [x] `[QG5-CRIT-7]` Đã nhúng chỉ dẫn diễn xuất & ngắt nghỉ AI trực tiếp trong từng beat của `05_SCRIPT.md` và chép sạch không thẻ nguồn sang `05b_VOICE_PRODUCTION.md` (`RULE-05-AI-DELIVERY`).
- [x] `[QG5-CRIT-8]` Đã lập [`publish/Episode-Research-Notes.md`](publish/Episode-Research-Notes.md) truy vết các mệnh đề chính về `SRC-472`..`SRC-475`.
