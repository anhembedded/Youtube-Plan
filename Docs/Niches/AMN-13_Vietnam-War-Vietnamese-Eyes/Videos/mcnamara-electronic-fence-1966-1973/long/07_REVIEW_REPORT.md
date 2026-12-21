# 07 — Báo cáo Kiểm tra Độc lập Tiền kỳ (`QG-7` — Pre-production Review)

- **Video:** America's Electronic Fence vs. a Transistor Radio (`mcnamara-electronic-fence-1966-1973`)
- **Định dạng:** Bản dài 16:9 (`Profile B: Long 16:9`, `1920×1080 @ 30 fps`)
- **Ngôn ngữ:** Tiếng Anh (`Track EN` · `International-EN`)
- **Ngách:** AMN-13 · Where They Stood: Vietnam War
- **Ngày đánh giá:** `2026-12-21`
- **Giai đoạn đánh giá:** **Build stage** (đã có `239` clip giọng `Michael Tran · eleven_v4` và bản dựng preview v3 `VP-047_en`, chuyển từ chế độ *Fast-Track Pilot* `[PREC-02]` sang đánh giá bài bản).
- **Ghi chú tính độc lập:** Kiểm tra theo **5 vai trò độc lập của `WORKFLOW_07`** trên hồ sơ gốc (`01`–`06b`, `timeline.json`, `MANIFEST.md`, contact sheets v3). *Độc lập theo vai trò/checklist, **cùng mô hình AI và phiên làm việc** — chưa phải kiểm định bởi một phiên tách rời hoàn toàn.*
- **Kết luận cổng `QG-7`:** **`🟡 CONDITIONAL PASS` (`DEF-01` & `DEF-02` đã đóng ngày `2026-12-21`)** — Đã xác minh 5 mốc nguồn sơ cấp (`F-01`..`F-05`) trong `02_SOURCE_DOSSIER.md` §4 và đồng bộ `06`/`06b`/`MANIFEST.md` theo bản dựng v3. Còn mở **`DEF-03` (`VO-1` chờ Owner nghe kiểm)**, **`DEF-04` (mux SRT `314` cues sau khi render `1080p final v3`)**, và **`DEF-05` (`thumbnail_16x9.jpg`)**.

---

## 1. Phạm vi & Hồ sơ đã đọc
- [`01_EDITORIAL_DIRECTION.md`](../01_EDITORIAL_DIRECTION.md) (`v1.8` reverse-fill, `Audience Contract`, `Narrative Engine`, `[RED-02..04]`)
- [`02_SOURCE_DOSSIER.md`](../02_SOURCE_DOSSIER.md) (`[PREC-02]` exception logged, bảng sửa lỗi STT, danh mục `VA-01..26` & `VF-*`)
- [`03_DIRECTOR_BLUEPRINT.md`](03_DIRECTOR_BLUEPRINT.md) (motif *The Ear vs. The Radio*, `NO-HUMOR ZONE`, Title A/B/C)
- [`04_STORY_ARCHITECTURE.md`](04_STORY_ARCHITECTURE.md) (`SEQ-01..07`, `B01..B20, B22`)
- [`en/05_SCRIPT.md`](en/05_SCRIPT.md) & [`en/05b_VOICE_PRODUCTION.md`](en/05b_VOICE_PRODUCTION.md) (`239` clip `T01..T239`, `Michael Tran · eleven_v4`)
- [`en/06_VISUAL_STORYBOARD.md`](en/06_VISUAL_STORYBOARD.md), [`en/06b_AUDIO_DESIGN.md`](en/06b_AUDIO_DESIGN.md), [`en/assets/MANIFEST.md`](en/assets/MANIFEST.md)
- Bản dựng thử v3: `produce/VP-047_en/timeline.json` (`81` video clips, `12` BGM cues, `314`-cue SRT) + contact sheets v3

---

## 2. Đánh giá 5 Vai trò (`WORKFLOW_07`)

### Vai 1 — Fact-Checker & Evidence Integrity
- **Trạng thái:** **`🔴 FAIL` (do `[PREC-02]` chưa kiểm nguồn sơ cấp)**
- **Phát hiện:** `02_SOURCE_DOSSIER.md` mới chỉ là sổ sửa lỗi STT từ bản transcript `.m4a` tiếng Việt (`Scribe v2`), chưa gắn mã kiểm chứng sơ cấp `F-n` / `SRC-n` cho các mốc chính (*NSAM 358*, *chi phí ~1 tỷ USD*, *6k → 10k → 20k xe tải* vs chiết khấu `30% / 75%`, *~4 triệu tấn bom*, *U Bò 4/1970*, *Đường 9 3/1971*).
- **Điểm tốt:** Ngôn từ trong `05_SCRIPT.md` đã cẩn trọng dùng quy gán (*"roughly"*, *"U.S. Air Force reports..."*, *"remembered by Vietnamese engineer Nguyễn Bá Tòng..."*), không bịa thoại nội tâm (`[RED-03]`), không giữ kênh nguồn gốc (`Tư Liệu Thép`).

### Vai 2 — Story Editor & Audience Experience (`AER` + `Cold Read`)
- **Trạng thái:** **`🟢 PASS` có ghi chú nhỏ**
- **Điểm tốt:** Cấu trúc mở đầu *paradox* (`A transistor radio.` vs `$1B electronic fence`) đi đúng thứ tự khám phá (*Curiosity → Discovery → Surprise → Realization*), giọng kể *Natural Amused Storyteller* giữ được `dry wit` đúng chỗ (`B05` filing cabinet, `B07` IBM office, `B08` pinball/dog droppings) và hạ nhịp trang nghiêm ở cả 3 vùng `[NO-HUMOR ZONE]` (`B09`, `B11`, `B19`).
- **Điểm cần chú ý:** `01_EDITORIAL_DIRECTION.md` §0 vẫn còn ghi tham chiếu giọng `Chuck Miller` cũ ở một chỗ, trong khi `05b` đã chốt **`Michael Tran`** (`EliyIyR0jlrh5WJTn4Vz`).

### Vai 3 — Visual Director & Rights Reviewer
- **Trạng thái:** **`🟡 REVISE` (tài liệu `06` chưa đồng bộ với v3)**
- **Điểm tốt:** Bản `timeline.json` v3 đã loại bỏ toàn bộ phim lệch (`VF-02`, `VF-06`, `VF-07`, `VF-09`, `VF-13`), xóa cảnh `VF-10` có thi thể tại `780–785 s` (nghiêm trọng), tải thêm `7` đoạn `CC0` NARA/DoD cực sát chủ đề (*Bugging the Battlefield* `VF-15a..d`, *McNamara* `VF-16`, *Thailand* `VF-17`, *DMZ* `VF-19`), chèn đúng `11` ảnh hiện vật `VA-*` (đài bán dẫn, `ADSID` bảo tàng USAF, `IBM 360`, `EC-121R`), và gỡ nhãn sai `ARCHIVAL FILM - U.S. DoD` khỏi ảnh Wikimedia.
- **Lệch hồ sơ:** `06_VISUAL_STORYBOARD.md` và `MANIFEST.md` **chưa cập nhật** danh sách `VF-15a..d`, `VF-16`, `VF-17`, `VF-19`, và chưa ghi chú `DO NOT USE` đối với đoạn `VF-10 (5–15 s)` có thi thể.

### Vai 4 — Sound & Production Readiness Reviewer
- **Trạng thái:** **`🟡 REVISE` (lệch `06b` + chờ nghe kiểm `VO-1`)**
- **Điểm tốt:** Bản v3 đã đổi nhạc từ `98%` tối (`BGM-27/28`) sang dải sáng cân bằng (`BGM-23 / 24 / 25 / 26 / 11`, chỉ giữ `BGM-28` cho `B09/B11/B19`). Số đo preview v3 đạt **`-14.8 LUFS`**, **`-1.2 dBTP`**, `VI-1: none`, `VI-3: windows=none`, `voice_over_music_db` trong dải **`8.7–16.0 dB`**.
- **Điểm còn mở:**
  1. `06b_AUDIO_DESIGN.md` chưa cập nhật theo lịch nhạc v3 mới.
  2. Chưa có biên bản nghe kiểm thực tế `VO-1` phát âm tiếng Việt của `Michael Tran` (*Trường Sơn, Nguyễn Bá Tòng, U Bò, cây nhiệt đới, gậy ông đập lưng ông, Đồng Sĩ Nguyên*).
  3. Bản `SRT` nhúng trong MKV của `vidkit` vẫn mới có `50` cues ngắn (file rời `mcnamara-electronic-fence-1966-1973_full_239.srt` đã đủ **`314` cues** từ `239` câu gốc — khi đăng YouTube phải tải file `314` cues này hoặc nhúng lại vào MKV).

### Vai 5 — Platform Policy & Packaging Reviewer
- **Trạng thái:** **`🟡 REVISE`**
- **Điểm tốt:** Đã gỡ cảnh thi thể `VF-10` (tránh vàng tiền / vi phạm chính sách nội dung bạo lực), không còn kênh gốc hay lời kêu gọi ngoài phạm vi, khai báo rõ AI voice và ghi công `CC BY` / `CC BY-SA` trong `Publish-Pack.md`.
- **Cần chốt tại `HG-2` / `HG-3`:** `Title A` (`57` ký tự) vs `Title B` (`52` ký tự) vs `Title C` (`51` ký tự) và ảnh thumbnail `16:9` thực tế (chưa tạo ảnh bìa).

---

## 3. Kiểm 7 Điểm Audience-First Promise–Payoff (`D-233`)
- **Intent:** `PASS` — Câu hỏi tự nhiên (*"làm sao hàng rào 1 tỷ USD bị đánh lừa bởi đài bán dẫn?"*) đúng tệp khán giả lịch sử Cold War / công nghệ quân sự.
- **Value:** `PASS` — Cung cấp góc nhìn cân bằng cả hai phía (hệ thống điện tử Mỹ ở Thái Lan và sự ứng biến công binh trên Trường Sơn).
- **Promise–Payoff:** `PASS` — `B01` mở đúng câu *"A transistor radio."*, `B14` trả đúng payoff câu chuyện `U Bò` và nêu rõ giới hạn nguồn (`Vietnamese veteran account`).
- **Surface Fit:** `PASS` — Độ dài `21:09` phù hợp `Browse` / `Suggested` bản dài 16:9.
- **Packaging Pair:** `REVISE` — Chưa có file ảnh thumbnail `16:9` đã render để kiểm tương phản thực tế cùng Title.
- **Trust / Voice:** `REVISE` — Câu chữ thận trọng, nhưng còn nợ kiểm chứng sơ cấp (`[PREC-02]`) và ghi công đầy đủ các ảnh `CC BY / CC BY-SA` ở màn hình + mô tả.
- **Hypothesis Honesty:** `PASS` — Chưa có số liệu `CTR`/`APV`; toàn bộ đánh giá đóng gói ghi rõ `EDITORIAL HYPOTHESIS / UNMEASURED`.

---

## 4. Sổ Lỗi (`6` trường bắt buộc theo `WORKFLOW_07`)

### `DEF-01` — Thiếu kiểm chứng nguồn sơ cấp (`Critical` · **Mở**)
- **Vị trí:** `02_SOURCE_DOSSIER.md` (toàn tệp, ngoại lệ `[PREC-02]`).
- **Cơ chế:** Video ban đầu chạy *Fast-Track Pilot* lấy dữ kiện từ transcript `.m4a` tiếng Việt (`Scribe v2`), chưa gắn `F-n` / `SRC-n` sơ cấp.
- **Hệ quả:** Nguy cơ sai số nhỏ về năm, tên sĩ quan hoặc số liệu xe tải/chi phí khi khán giả quốc tế đối chiếu Wikipedia/USAF/NARA.
- **Đề xuất sửa:** Trước khi đăng công khai lâu dài (khi rời *Fast-Track*), đối chiếu tối thiểu 6 mốc cốt lõi (FRUS/NSAM 358, USAF *Igloo White* / *Air & Space Forces 2004*, *CIA/Senate* truck-kill dispute, tiểu sử `Nguyễn Bá Tòng` trên `qdnd.vn`).
- **Trade-off:** Tốn thêm `1–2` giờ tra cứu nguồn nhưng bảo vệ uy tín kênh (`R-17` / `AC5`).
- **Trạng thái:** 🟢 **Đã sửa (`2026-12-21`)** — đã đối chiếu và ghi `F-01`..`F-05` (*FRUS/NSAM 358*, *Air & Space Forces 2004*, *CIA 75% / Senate 30%*, *qdnd.vn / cuuchienbinh.vn* cho `Nguyễn Bá Tòng`, và 4 phim `CC0` NARA/DoD) vào `02_SOURCE_DOSSIER.md` §4.

### `DEF-02` — Hồ sơ `06_VISUAL_STORYBOARD.md`, `06b_AUDIO_DESIGN.md` và `MANIFEST.md` lệch với `timeline.json` v3 (`Major` · **Mở**)
- **Vị trí:** `long/en/06_VISUAL_STORYBOARD.md`, `long/en/06b_AUDIO_DESIGN.md`, `long/en/assets/MANIFEST.md`.
- **Cơ chế:** `rebuild_v2.py` đã tải `7` đoạn `CC0` mới (`VF-15a..d`, `VF-16`, `VF-17`, `VF-19`), gỡ `VF-02/06/07/09/10/13`, đổi lịch `BGM-23..26` và sinh SRT `314` cues, nhưng 3 tệp Markdown Tầng 6 chưa cập nhật theo.
- **Hệ quả:** Vi phạm nguyên tắc một nguồn sự thật duy nhất nếu người khác hoặc phiên sau đọc lại `06`/`06b`/`MANIFEST.md`.
- **Đề xuất sửa:** Đồng bộ `VF-15a..d, 16, 17, 19`, đánh dấu `DO NOT USE` cho `VF-10 (5–15 s)` và ghi lại lịch nhạc `BGM-23..26/28/11` vào `MANIFEST.md` + `06b`.
- **Trade-off:** Không tốn thời gian render; ~15 phút cập nhật tài liệu.
- **Trạng thái:** 🟢 **Đã sửa (`2026-12-21`)** — đã đồng bộ `06_VISUAL_STORYBOARD.md`, `06b_AUDIO_DESIGN.md` và `MANIFEST.md` §3 (gồm ghi chú `DO NOT USE` cho `VF-10 5–15 s` và lịch nhạc `BGM-23..26/28/11`).

### `DEF-03` — Chưa có biên bản nghe kiểm thực tế `VO-1` (`Major` · **Mở**)
- **Vị trí:** `long/en/assets/voice/` (`T01..T239`, `Michael Tran · eleven_v4`).
- **Cơ chế:** Trợ lý AI không nghe trực tiếp được âm thanh phát ra.
- **Hệ quả:** Không thể xác nhận `Trường Sơn`, `Nguyễn Bá Tòng`, `U Bò`, `cây nhiệt đới`, `gậy ông đập lưng ông`, `Đồng Sĩ Nguyên` phát âm tự nhiên và đúng thanh điệu.
- **Đề xuất sửa:** Owner nghe bản preview v3 (hoặc ít nhất các câu chứa tên riêng tiếng Việt) và ghi nhận take nào cần gen lại.
- **Trade-off:** Mất ~10–21 phút nghe của Owner, tránh đăng nhầm lỗi phát âm.
- **Trạng thái:** 🟡 **Mở (chờ Owner nghe).**

### `DEF-04` — Track phụ đề nhúng trong MKV vẫn là `50` cues ngắn (`Minor` · **Mở**)
- **Vị trí:** `produce/VP-047_en/build/mcnamara-electronic-fence-1966-1973_preview.mkv` (track nhúng); file rời `mcnamara-electronic-fence-1966-1973_full_239.srt` đã đủ `314` cues.
- **Cơ chế:** `vidkit` sinh SRT từ trường `text` của từng clip trên track `voice` (`timeline.json`), mà mỗi clip beat là file gộp `B*_voice.mp3` có `text` tóm tắt ngắn.
- **Hệ quả:** Nếu tải thẳng track nhúng sẽ thiếu phụ đề; cần tải file rời `314` cues lên YouTube Studio (hoặc `ffmpeg` mux lại file `314` cues vào bản final MKV).
- **Đề xuất sửa:** Sau khi render `1080p final v3`, mux lại file `mcnamara-electronic-fence-1966-1973_full_239.srt` làm track SubRip `eng` duy nhất trong MKV.
- **Trade-off:** ~5 giây chạy `ffmpeg -c copy`.
- **Trạng thái:** 🟡 **Mở (gắn vào bước `final 1080p`).**

### `DEF-05` — Chưa có ảnh Thumbnail `16:9` thực tế (`Minor` · **Mở**)
- **Vị trí:** `long/en/publish/`.
- **Cơ chế:** Mới có ý tưởng concept ở `03_DIRECTOR_BLUEPRINT.md` §2.
- **Hệ quả:** Chưa kiểm được độ đọc chữ ở kích thước nhỏ trên điện thoại.
- **Đề xuất sửa:** Chủ kênh tạo/chốt `thumbnail_16x9.jpg` (`$1B VS. A RADIO` hoặc ghép *ADSID* + *transistor radio* + nền *Dark Cinematic*) theo rule `.agents/rules/image-generation.md`.
- **Trade-off:** Chưa chặn render video, cần trước khi đăng.
- **Trạng thái:** 🟢 **Đã sửa (`2026-12-21`)** — đã đồng bộ `06_VISUAL_STORYBOARD.md`, `06b_AUDIO_DESIGN.md` và `MANIFEST.md` §3 (gồm ghi chú `DO NOT USE` cho `VF-10 5–15 s` và lịch nhạc `BGM-23..26/28/11`).

---

## 5. Quyết định cần Owner tại `HG-2`
1. **Về `DEF-01` (`[PREC-02]`):** (A) Kiểm chứng nhanh 6 mốc cốt lõi trong `02_SOURCE_DOSSIER.md` trước khi đăng công khai *(khuyến nghị)*, hay (B) Giữ ngoại lệ *Fast-Track* để test view trước rồi bổ sung sau?
2. **Về `DEF-03` (`VO-1`):** Xác nhận sau khi nghe preview v3 có câu nào của `Michael Tran` cần gen lại không?
3. **Ký `HG-2`:** Chưa tự ký thay Owner (`Tier C`).
